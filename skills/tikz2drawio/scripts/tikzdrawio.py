#!/usr/bin/env python3
"""tikzdrawio -- lossless TikZ <-> draw.io round-trip converter.

Subcommands
  tikz2drawio IN.tex OUT.drawio   [--main MAIN.tex | --preamble PRE.tex] [--scale 2]
  drawio2tikz IN.drawio OUT.tex   [--regen-all]
  verify      A.tex B.tex         [--main MAIN.tex | --preamble PRE.tex]   (PDF identity check)
  render      IN.drawio OUT.png|OUT.svg  (approximate draw.io preview via headless Chromium)

Design
  * The TikZ picture is split into top-level statements (\\draw ...; \\node ...; \\foreach ...).
  * An instrumented copy is compiled once ("probe"): TeX hooks log the exact soft path of every
    \\pgfusepath and the anchors of every node; markers in the (uncompressed) PDF stream give the
    resolved colours / widths / dashes / arrow tips.  Geometry is therefore exact, not guessed.
  * Every path and every node becomes its own draw.io cell (movable / editable).
  * The original source of each statement and a snapshot of every exported cell are stored in the
    diagram (root-cell data).  On import, statements whose cells are untouched are emitted
    verbatim, so an unedited round trip reproduces the .tex byte for byte (=> identical PDF).
    Statements that were only translated are wrapped in a shift scope (otherwise identical);
    edited cells are regenerated from draw.io geometry + original TikZ options.
"""
import argparse, base64, hashlib, html, json, math, os, re, shutil, subprocess, sys, tempfile, zlib
import urllib.parse
import xml.etree.ElementTree as ET
from html.parser import HTMLParser

PT_PER_BP = 72.27 / 72.0
VERSION = 1

# ============================================================================ TeX source parsing

CS_RE = re.compile(r'\\([A-Za-z@]+|.)')


def skip_comment(s, i):
    j = s.find('\n', i)
    return len(s) if j < 0 else j + 1


def skip_group(s, i):
    """s[i] in '{[(' ; return index after the matching closer (braces nest inside [ and ()."""
    opener = s[i]
    closer = {'{': '}', '[': ']', '(': ')'}[opener]
    depth = 0
    n = len(s)
    while i < n:
        c = s[i]
        if c == '\\':
            i += 2
            continue
        if c == '%':
            i = skip_comment(s, i)
            continue
        if opener != '{' and c == '{':
            i = skip_group(s, i)
            continue
        if c == opener:
            depth += 1
        elif c == closer:
            depth -= 1
            if depth == 0:
                return i + 1
        i += 1
    raise ValueError('unbalanced %s at %d' % (opener, i))


def skip_ws(s, i, comments=True):
    n = len(s)
    while i < n:
        if s[i] in ' \t\r\n':
            i += 1
        elif comments and s[i] == '%':
            i = skip_comment(s, i)
        else:
            break
    return i


def read_cs(s, i):
    m = CS_RE.match(s, i)
    return m.group(1), m.end()


PATH_CMDS = {'draw', 'path', 'fill', 'filldraw', 'node', 'coordinate', 'shade', 'shadedraw', 'clip',
             'pic', 'matrix', 'pattern', 'useasboundingbox', 'graph', 'datavisualization', 'calendar'}


def scan_to_semicolon(s, i):
    n = len(s)
    while i < n:
        c = s[i]
        if c == '\\':
            i += 2
            continue
        if c == '%':
            i = skip_comment(s, i)
            continue
        if c in '{[':
            i = skip_group(s, i)
            continue
        if c == ';':
            return i + 1
        i += 1
    raise ValueError('statement without terminating ;')


FOREACH_RE = re.compile(r'\\foreach\s*((?:\\[A-Za-z@]+\s*/?\s*)+)\s*(\[)?')


def parse_foreach(s, i):
    m = FOREACH_RE.match(s, i)
    if not m:
        raise ValueError('cannot parse \\foreach at %d' % i)
    vars_ = re.findall(r'\\([A-Za-z@]+)', m.group(1))
    j = m.end(1)
    j = skip_ws(s, j)
    opts = None
    if s[j] == '[':
        e = skip_group(s, j)
        opts = s[j + 1:e - 1]
        j = skip_ws(s, e)
    if not s.startswith('in', j):
        raise ValueError('\\foreach without in')
    j = skip_ws(s, j + 2)
    if s[j] == '{':
        e = skip_group(s, j)
        lst = s[j + 1:e - 1]
        j = e
    else:  # \foreach \x in \list
        name, e = read_cs(s, j)
        lst = None
        j = e
    j = skip_ws(s, j)
    body_start = j
    if s[j] == '{':
        e = skip_group(s, j)
        body, braced = s[j + 1:e - 1], True
    elif s.startswith('\\foreach', j):
        e, _ = parse_foreach(s, j)
        body, braced = s[j:e], False
    else:
        e = scan_to_semicolon(s, j)
        body, braced = s[j:e], False
    return e, dict(vars=vars_, opts=opts, list=lst, body=body, braced=braced, body_start=body_start)


def statement_end(s, j):
    """Return (end, kind, extra) for the statement starting at s[j]."""
    if s[j] == '\\':
        name, k = read_cs(s, j)
        if name == 'foreach':
            e, fe = parse_foreach(s, j)
            return e, 'foreach', fe
        if name in PATH_CMDS:
            return scan_to_semicolon(s, k), 'path', name
        if name == 'scoped':
            k2 = skip_ws(s, k)
            if k2 < len(s) and s[k2] == '[':
                k2 = skip_ws(s, skip_group(s, k2))
            if k2 < len(s) and s[k2] == '{':
                return skip_group(s, k2), 'other', name
            return scan_to_semicolon(s, k), 'path', name
        if name in ('begin', 'end'):
            k2 = skip_ws(s, k)
            e = skip_group(s, k2)
            env = s[k2 + 1:e - 1].strip()
            while True:
                k3 = skip_ws(s, e, comments=False)
                if k3 < len(s) and s[k3] in '[{' and not (k3 > e and '\n\n' in s[e:k3]):
                    if name == 'end':
                        break
                    e = skip_group(s, k3)
                else:
                    break
            kind = 'scope_begin' if name == 'begin' else 'scope_end'
            return e, kind, env
        # generic macro: greedily take following {..} / [..] groups
        e = k
        while True:
            k3 = e
            while k3 < len(s) and s[k3] in ' \t':
                k3 += 1
            if k3 < len(s) and s[k3] == '\n':
                k4 = k3 + 1
                while k4 < len(s) and s[k4] in ' \t':
                    k4 += 1
                if k4 < len(s) and s[k4] in '{[':
                    k3 = k4
            if k3 < len(s) and s[k3] in '{[':
                e = skip_group(s, k3)
            else:
                break
        return e, 'other', name
    if s[j] == '{':
        return skip_group(s, j), 'other', None
    # unknown text: until end of line
    e = s.find('\n', j)
    return (len(s) if e < 0 else e), 'other', None


def split_statements(body):
    stmts = []
    i, n = 0, len(body)
    while True:
        j = skip_ws(body, i)
        if j >= n:
            return stmts, body[i:]
        e, kind, extra = statement_end(body, j)
        stmts.append(dict(lead=body[i:j], code=body[j:e], kind=kind, extra=extra))
        i = e


def split_top(s, sep):
    out, cur, i, n = [], [], 0, len(s)
    start = 0
    while i < n:
        c = s[i]
        if c == '\\':
            i += 2
            continue
        if c in '{[(':
            i = skip_group(s, i)
            continue
        if c == sep:
            out.append(s[start:i])
            start = i + 1
        i += 1
    out.append(s[start:])
    return out


def strip_braces(v):
    v = v.strip()
    if v.startswith('{') and v.endswith('}') and skip_group(v, 0) == len(v):
        return v[1:-1]
    return v


def expand_list(lst):
    items = [x.strip() for x in split_top(lst, ',')]
    items = [x for x in items if x != '']
    if '...' not in items:
        return items
    out = []
    for idx, it in enumerate(items):
        if it != '...':
            out.append(it)
            continue
        a = float(out[-1])
        step = float(out[-1]) - float(out[-2]) if len(out) >= 2 and items[idx - 2] != '...' else 1.0
        b = float(items[idx + 1])
        x = a + step
        isint = all(re.fullmatch(r'-?\d+', t) for t in (out[-1], items[idx + 1]))
        while (step > 0 and x < b - 1e-9) or (step < 0 and x > b + 1e-9):
            out.append(str(int(round(x))) if isint else ('%g' % x))
            x += step
    return out


def substitute(body, assign):
    for var, val in assign.items():
        body = re.sub(r'\\' + re.escape(var) + r'(?![A-Za-z@])\s?', lambda m: val, body)
    return body


def unroll_foreach(fe):
    if fe['list'] is None:
        return None
    opts = fe['opts']
    count_var = None
    if opts:
        m = re.fullmatch(r'\s*count\s*=\s*\\([A-Za-z@]+)\s*', opts)
        if not m:
            return None
        count_var = m.group(1)
    try:
        items = expand_list(fe['list'])
    except Exception:
        return None
    iters = []
    for k, it in enumerate(items):
        vals = [strip_braces(v) for v in split_top(it, '/')]
        assign = {}
        for vi, var in enumerate(fe['vars']):
            assign[var] = vals[vi] if vi < len(vals) else vals[-1]
        if count_var:
            assign[count_var] = str(k + 1)
        iters.append(substitute(fe['body'], assign))
    return iters


def build_tree(body, prefix_id, unroll=True):
    stmts, tail = split_statements(body)
    out = []
    for k, st in enumerate(stmts):
        sid = '%s%d' % (prefix_id, k + 1)
        node = dict(id=sid, lead=st['lead'], code=st['code'], kind=st['kind'])
        if st['kind'] == 'path':
            node['cmd'] = st['extra']
        if st['kind'] in ('scope_begin', 'scope_end'):
            node['env'] = st['extra']
        if st['kind'] == 'foreach' and unroll:
            iters = unroll_foreach(st['extra'])
            if iters is not None:
                node['iters'] = []
                for ii, itbody in enumerate(iters):
                    sub, _ = build_tree(itbody, '%s.%d.' % (sid, ii + 1), unroll)
                    node['iters'].append(sub)
        out.append(node)
    return out, tail


def split_document(src):
    b = src.find('\\begin{tikzpicture}')
    if b < 0:
        raise ValueError('no tikzpicture found')
    if src.find('\\begin{tikzpicture}', b + 1) >= 0:
        sys.stderr.write('warning: several tikzpictures; only the first is converted\n')
    k = b + len('\\begin{tikzpicture}')
    k2 = skip_ws(src, k, comments=False)
    popts = ''
    if k2 < len(src) and src[k2] == '[':
        e = skip_group(src, k2)
        popts = src[k:e]
        k = e
    end = src.find('\\end{tikzpicture}', k)
    return dict(prefix=src[:b + len('\\begin{tikzpicture}')], popts=popts, body=src[k:end],
                suffix=src[end:])


def iter_leaves(tree):
    """Yield (leaf_stmt, top_stmt) for statements that are emitted to the probe individually."""
    for st in tree:
        if st['kind'] == 'foreach' and st.get('iters') is not None:
            for it in st['iters']:
                for leaf, _ in iter_leaves(it):
                    yield leaf, st
        else:
            yield st, st


# ---------------------------------------------------------------- tikz option lists / styles

def parse_kv(s):
    out = []
    for item in split_top(s, ','):
        it = item.strip()
        if not it:
            continue
        if '=' in it and not it.startswith('{'):
            # split at first top-level '='
            i, n, depth = 0, len(it), 0
            pos = -1
            while i < n:
                c = it[i]
                if c == '\\':
                    i += 2
                    continue
                if c in '{[(':
                    i = skip_group(it, i)
                    continue
                if c == '=':
                    pos = i
                    break
                i += 1
            if pos >= 0:
                out.append((it[:pos].strip(), it[pos + 1:].strip()))
                continue
        out.append((it, None))
    return out


def collect_styles(text, styles):
    for k, v in parse_kv(text):
        if v is None:
            continue
        m = re.fullmatch(r'(.+?)/\.(style|append style|prefix style)', k)
        if m:
            name = m.group(1).strip()
            body = strip_braces(v)
            if m.group(2) == 'style':
                styles[name] = body
            elif m.group(2) == 'append style':
                styles[name] = styles.get(name, '') + ',' + body
            else:
                styles[name] = body + ',' + styles.get(name, '')
    return styles


def expand_opts(text, styles, depth=0):
    """Flatten an option list through user styles -> list of (key, value)."""
    out = []
    if depth > 20:
        return out
    for k, v in parse_kv(text):
        if re.search(r'/\.(style|append style|prefix style|code)$', k):
            continue
        if v is None and k in styles:
            out.extend(expand_opts(styles[k], styles, depth + 1))
        else:
            out.append((k, v))
    return out


def last_value(kvs, key):
    val = None
    for k, v in kvs:
        if k == key:
            val = v
    return val


def parse_font(spec):
    """\\fontsize{a}{b}\\selectfont\\bfseries -> dict(size_pt, bold, italic)."""
    f = dict(size=None, bold=False, italic=False)
    if not spec:
        return f
    m = re.search(r'\\fontsize\s*\{([\d.]+)(pt)?\}', spec)
    if m:
        f['size'] = float(m.group(1))
    named = {'tiny': 5, 'scriptsize': 7, 'footnotesize': 8, 'small': 9, 'normalsize': 10,
             'large': 12, 'Large': 14.4, 'LARGE': 17.28, 'huge': 20.74, 'Huge': 24.88}
    for nm, sz in named.items():
        if re.search(r'\\' + nm + r'(?![A-Za-z])', spec):
            f['size_named'] = nm
    if re.search(r'\\(bfseries|bf)(?![A-Za-z])', spec):
        f['bold'] = True
    if re.search(r'\\(itshape|slshape|em|it|sl)(?![A-Za-z])', spec):
        f['italic'] = True
    return f


# ---------------------------------------------------------------- path statement parsing

def parse_path_stmt(code):
    """Return dict(cmd, opts(list of raw option strings), nodes=[dict(kind,opts,name,at,text)])."""
    name, i = read_cs(code, 0)
    res = dict(cmd=name, opts=[], nodes=[])
    n = len(code)
    cur = None
    if name in ('node', 'coordinate'):
        cur = dict(kind=name, opts=[], name=None, at=None, text=None)
        res['nodes'].append(cur)
    expect_at = False
    while i < n:
        c = code[i]
        if c in ' \t\r\n':
            i += 1
            continue
        if c == '%':
            i = skip_comment(code, i)
            continue
        if c == '\\':
            _, i = read_cs(code, i)
            continue
        if c == '[':
            e = skip_group(code, i)
            (cur['opts'] if cur is not None else res['opts']).append(code[i + 1:e - 1])
            i = e
            continue
        if c == '(':
            e = skip_group(code, i)
            if cur is not None:
                if expect_at:
                    cur['at'] = code[i + 1:e - 1]
                    expect_at = False
                elif cur['name'] is None and cur['at'] is None and cur['text'] is None:
                    cur['name'] = code[i + 1:e - 1].strip()
                else:
                    if cur['kind'] == 'coordinate':
                        cur = None
            i = e
            continue
        if c == '{':
            e = skip_group(code, i)
            if cur is not None and cur['kind'] == 'node':
                cur['text'] = code[i + 1:e - 1]
                cur = None
            i = e
            continue
        if c == ';':
            break
        m = re.match(r'[A-Za-z]+', code[i:])
        if m:
            w = m.group(0)
            if w in ('node', 'coordinate'):
                cur = dict(kind=w, opts=[], name=None, at=None, text=None)
                res['nodes'].append(cur)
            elif w == 'at' and cur is not None:
                expect_at = True
            elif cur is not None and cur['kind'] == 'coordinate':
                cur = None
            i += len(w)
            continue
        if cur is not None and cur['kind'] == 'coordinate':
            cur = None
        i += 1
    return res


POS_KEYS = {'above', 'below', 'left', 'right', 'above left', 'above right', 'below left',
            'below right', 'anchor', 'at', 'pos', 'midway', 'near start', 'near end',
            'very near start', 'very near end', 'at start', 'at end', 'sloped', 'auto', 'swap',
            "'", 'xshift', 'yshift', 'shift', 'rotate', 'allow upside down'}


def strip_node_pos(opts_text):
    keep = []
    for item in split_top(opts_text, ','):
        it = item.strip()
        if not it:
            continue
        key = it.split('=', 1)[0].strip()
        if key in POS_KEYS:
            continue
        keep.append(it)
    return keep


# ============================================================================ probe (instrumented build)

PROBE_STY = r"""\makeatletter
\pdfcompresslevel=0 \pdfobjcompresslevel=0
\newwrite\td@out \immediate\openout\td@out=\jobname.tdlog
\newcount\td@pc \newcount\td@nc
\gdef\td@stmt{0}\gdef\td@innode{-}
\def\tdS#1{\gdef\td@stmt{#1}}
\def\tdOrigin{\pgfsys@invoke{/TDO MP}}
\let\td@usepath\pgfusepath
\def\pgfusepath#1{%
  \global\advance\td@pc1
  \pgfsyssoftpath@getcurrentpath\td@sp
  \immediate\write\td@out{P \the\td@pc\space\td@stmt\space\td@innode\space{#1} \the\pgf@shorten@start@additional\space\the\pgf@shorten@end@additional\space\the\pgflinewidth}%
  \immediate\write\td@out{S \meaning\td@sp}%
  \pgfsys@invoke{/TDP\the\td@pc\space MP}%
  \td@usepath{#1}%
  \pgfsys@invoke{/TDE MP}}%
\let\td@pmn\pgfmultipartnode
\def\pgfmultipartnode#1#2#3#4{%
  \global\advance\td@nc1
  \edef\td@nm{#3}\ifx\td@nm\pgfutil@empty\edef\td@nm{td@n\the\td@nc}\fi
  \edef\td@prev{\td@innode}\xdef\td@innode{\the\td@nc}%
  \pgfsys@invoke{/TDN\the\td@nc\space MP}%
  \td@pmn{#1}{#2}{\td@nm}{#4}%
  \pgfsys@invoke{/TDX MP}%
  \xdef\td@innode{\td@prev}%
  {\pgftransformreset
   \def\td@a##1{\pgfpointanchor{\td@nm}{##1}\edef\td@r{\td@r\space\pgf@sys@tonumber\pgf@x\space\pgf@sys@tonumber\pgf@y}}%
   \def\td@r{}\td@a{center}\td@a{east}\td@a{north}\td@a{west}\td@a{south}%
   \immediate\write\td@out{N \the\td@nc\space\td@stmt\space{\td@nm} #1\td@r}}}%
\makeatother
"""


def _inputs_closure(main):
    """Absolute paths of all files reachable from main via \\input / \\include / \\subfile."""
    root = os.path.dirname(os.path.abspath(main))
    seen, todo = set(), [os.path.abspath(main)]
    while todo:
        f = todo.pop()
        if f in seen or not os.path.exists(f):
            continue
        seen.add(f)
        try:
            t = open(f, encoding='utf-8', errors='replace').read()
        except OSError:
            continue
        t = re.sub(r'(?<!\\)%.*', '', t)
        for m in re.finditer(r'\\(?:input|include|subfile)\s*\{([^}]+)\}', t):
            name = m.group(1).strip()
            for cand in (name, name + '.tex'):
                pth = os.path.abspath(os.path.join(root, cand))
                if os.path.isfile(pth):
                    todo.append(pth)
                    break
    return seen


def find_main_tex(texpath):
    """Find the main document (with \\documentclass) that inputs this file, or a sibling of it."""
    target = os.path.abspath(texpath)
    d0 = os.path.dirname(target)
    d = d0
    cands = []
    for _ in range(4):
        for fn in sorted(os.listdir(d)):
            if fn.endswith('.tex'):
                p = os.path.join(d, fn)
                try:
                    head = open(p, encoding='utf-8', errors='replace').read(20000)
                except OSError:
                    continue
                if re.search(r'^\s*\\documentclass', head, re.M):
                    cands.append(p)
        d = os.path.dirname(d)
    sibling_hit = None
    for p in cands:
        clo = _inputs_closure(p)
        if target in clo:
            return p
        if sibling_hit is None and any(os.path.dirname(f) == d0 for f in clo if f != os.path.abspath(p)):
            sibling_hit = p
    return sibling_hit


def get_preamble(texsrc, texpath, main=None, preamble=None):
    """Return (preamble_text, base_dir_for_TEXINPUTS, standalone_flag)."""
    if '\\documentclass' in texsrc:
        return None, os.path.dirname(os.path.abspath(texpath)), True
    if preamble:
        return open(preamble).read(), os.path.dirname(os.path.abspath(preamble)), False
    if main is None:
        main = find_main_tex(texpath)
    if main is None:
        sys.stderr.write('warning: no main document found; using a minimal article preamble\n')
        return ('\\documentclass{article}\n\\usepackage{tikz}\n\\usetikzlibrary{arrows.meta,positioning,'
                'fit,backgrounds,calc,shapes}\n'), os.path.dirname(os.path.abspath(texpath)), False
    t = open(main, encoding='utf-8', errors='replace').read()
    return t[:t.find('\\begin{document}')], os.path.dirname(os.path.abspath(main)), False


def build_doc(fragment, pre, standalone, extra_pre=''):
    if standalone:
        k = fragment.find('\\begin{document}')
        return fragment[:k] + extra_pre + fragment[k:]
    return (pre + extra_pre + '\\begin{document}\n\\pagestyle{empty}\\thispagestyle{empty}\n'
            '\\noindent\n' + fragment + '\n\\end{document}\n')


def run_latex(doctext, workdir, jobname, texinputs, engine='pdflatex'):
    os.makedirs(workdir, exist_ok=True)
    tex = os.path.join(workdir, jobname + '.tex')
    open(tex, 'w').write(doctext)
    env = dict(os.environ)
    env['TEXINPUTS'] = '.:' + ':'.join(texinputs) + ':'
    env['SOURCE_DATE_EPOCH'] = '0'
    env['FORCE_SOURCE_DATE'] = '1'
    r = subprocess.run([engine, '-interaction=nonstopmode', '-halt-on-error', jobname + '.tex'],
                       cwd=workdir, env=env, stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    pdf = os.path.join(workdir, jobname + '.pdf')
    if r.returncode != 0 or not os.path.exists(pdf):
        log = r.stdout.decode('latin1')
        errs = [l for l in log.splitlines() if l.startswith('!')]
        raise RuntimeError('LaTeX failed (%s): %s\n...%s' % (jobname, errs[:3], log[-1500:]))
    return pdf


# ---------------------------------------------------------------- probe log parsing

SP_TOK = re.compile(r'\\pgfsyssoftpath@(\w+?)token \{([-\d.]+)pt\}\{([-\d.]+)pt\}')


def parse_softpath(s):
    """-> list of raw tokens (kind, x, y)."""
    return [(m.group(1), float(m.group(2)), float(m.group(3))) for m in SP_TOK.finditer(s)]


def parse_tdlog(path):
    paths, nodes = {}, {}
    lines = open(path, encoding='latin1').read().split('\n')
    i = 0
    while i < len(lines):
        l = lines[i]
        if l.startswith('P '):
            m = re.match(r'P (\d+) (\S+) (\S+) \{(.*)\} ([-\d.]+)pt ([-\d.]+)pt ([-\d.]+)pt', l)
            k = int(m.group(1))
            sp = lines[i + 1][2:] if i + 1 < len(lines) and lines[i + 1].startswith('S ') else ''
            j = i + 2
            while j < len(lines) and not (lines[j].startswith('P ') or lines[j].startswith('N ')) and lines[j]:
                sp += lines[j]
                j += 1
            usage = [u for u in m.group(4).split(',') if u]
            paths[k] = dict(k=k, stmt=m.group(2), node=None if m.group(3) == '-' else int(m.group(3)),
                            usage=usage, sh_start=float(m.group(5)), sh_end=float(m.group(6)),
                            lw=float(m.group(7)), tokens=parse_softpath(sp))
            i = j
            continue
        if l.startswith('N '):
            m = re.match(r'N (\d+) (\S+) \{(.*?)\} (\S+) (.*)', l)
            nums = [float(x) for x in m.group(5).split()]
            k = int(m.group(1))
            nodes[k] = dict(k=k, stmt=m.group(2), name=m.group(3), shape=m.group(4),
                            center=nums[0:2], east=nums[2:4], north=nums[4:6], west=nums[6:8],
                            south=nums[8:10])
        i += 1
    return paths, nodes


# ---------------------------------------------------------------- PDF content-stream interpreter

def pdf_objects(data):
    objs = {}
    for m in re.finditer(rb'(\d+) 0 obj', data):
        objs.setdefault(int(m.group(1)), m.end())
    return objs


def pdf_obj_text(data, objs, num):
    start = objs[num]
    end = data.find(b'endobj', start)
    return data[start:end]


def pdf_stream(data, objs, num):
    t = pdf_obj_text(data, objs, num)
    s = t.find(b'stream')
    head = t[:s]
    body_start = objs[num] + s + len(b'stream')
    if data[body_start:body_start + 2] == b'\r\n':
        body_start += 2
    elif data[body_start:body_start + 1] == b'\n':
        body_start += 1
    m = re.search(rb'/Length\s+(\d+)(\s+0\s+R)?', head)
    if m and not m.group(2):
        length = int(m.group(1))
    elif m:
        length = int(re.search(rb'\d+', pdf_obj_text(data, objs, int(m.group(1)))).group(0))
    else:
        length = data.find(b'endstream', body_start) - body_start
    raw = data[body_start:body_start + length]
    if b'/FlateDecode' in head:
        raw = zlib.decompress(raw)
    return raw


def pdf_page_contents(data):
    objs = pdf_objects(data)
    for num in sorted(objs):
        t = pdf_obj_text(data, objs, num)
        if re.search(rb'/Type\s*/Page(?![s])', t):
            m = re.search(rb'/Contents\s*(\[[^\]]*\]|\d+\s+0\s+R)', t)
            refs = [int(x) for x in re.findall(rb'(\d+)\s+0\s+R', m.group(1))]
            fonts = {}
            for fm in re.finditer(rb'/(F\d+)\s+(\d+)\s+0\s+R', data):
                ft = pdf_obj_text(data, objs, int(fm.group(2)))
                bm = re.search(rb'/BaseFont\s*/([^\s/]+)', ft)
                if bm:
                    fonts[fm.group(1).decode()] = bm.group(1).decode()
            return b'\n'.join(pdf_stream(data, objs, r) for r in refs), fonts
    raise ValueError('no page in pdf')


TOKEN_RE = re.compile(rb'\s*(?:(%[^\r\n]*)|(/[^\s/\[\]()<>{}%]*)|([-+]?(?:\d+\.?\d*|\.\d+))|(\()|(<<|>>|\[|\]|\{|\})|(<[0-9A-Fa-f\s]*>)|([A-Za-z\'"*]+[A-Za-z0-9*]*))')


def pdf_tokens(stream):
    i, n = 0, len(stream)
    while i < n:
        m = TOKEN_RE.match(stream, i)
        if not m or m.end() == i:
            i += 1
            continue
        if m.group(1):
            i = m.end()
            continue
        if m.group(4):  # string
            j, depth = m.end(), 1
            while j < n and depth:
                c = stream[j:j + 1]
                if c == b'\\':
                    j += 2
                    continue
                if c == b'(':
                    depth += 1
                elif c == b')':
                    depth -= 1
                j += 1
            yield ('str', None)
            i = j
            continue
        i = m.end()
        if m.group(2) is not None:
            yield ('name', m.group(2)[1:].decode('latin1'))
        elif m.group(3):
            yield ('num', float(m.group(3)))
        elif m.group(5):
            yield ('punct', m.group(5).decode())
        elif m.group(6):
            yield ('str', None)
        elif m.group(7):
            yield ('op', m.group(7).decode('latin1'))


def mat_mul(a, b):
    # PDF matrices [a b c d e f]; result = a x b (apply a first, then b)
    return [a[0] * b[0] + a[1] * b[2], a[0] * b[1] + a[1] * b[3],
            a[2] * b[0] + a[3] * b[2], a[2] * b[1] + a[3] * b[3],
            a[4] * b[0] + a[5] * b[2] + b[4], a[4] * b[1] + a[5] * b[3] + b[5]]


def mat_apply(m, x, y):
    return (m[0] * x + m[2] * y + m[4], m[1] * x + m[3] * y + m[5])


def mat_inv(m):
    det = m[0] * m[3] - m[1] * m[2]
    a, b, c, d = m[3] / det, -m[1] / det, -m[2] / det, m[0] / det
    return [a, b, c, d, -(m[4] * a + m[5] * c), -(m[4] * b + m[5] * d)]


def cmyk2rgb(c, m, y, k):
    return ((1 - c) * (1 - k), (1 - m) * (1 - k), (1 - y) * (1 - k))


def interpret_pdf(stream, fonts):
    gs = dict(ctm=[1, 0, 0, 1, 0, 0], stroke=(0, 0, 0), fill=(0, 0, 0), lw=1.0, dash=([], 0),
              CA=1.0, ca=1.0, cap=0, join=0)
    stack = []
    operands = []
    path = []  # list of subpaths: list of (op, pts...)
    origin = None
    paths = {}
    nodes = {}
    cur_path = None
    cur_node = []
    text = dict(font=None, size=None, tm=[1, 0, 0, 1, 0, 0])
    in_text = False
    order = []
    arr = None
    for kind, val in pdf_tokens(stream):
        if kind == 'punct':
            if val == '[':
                arr = []
            elif val == ']':
                operands.append(arr)
                arr = None
            continue
        if kind != 'op':
            if arr is not None:
                arr.append(val)
            else:
                operands.append(val)
            continue
        op = val
        o = operands
        operands = []
        if op == 'q':
            stack.append(dict(gs, ctm=list(gs['ctm'])))
        elif op == 'Q':
            gs = stack.pop()
        elif op == 'cm':
            gs['ctm'] = mat_mul(o[-6:], gs['ctm'])
        elif op == 'w':
            gs['lw'] = o[-1]
        elif op == 'J':
            gs['cap'] = int(o[-1])
        elif op == 'j':
            gs['join'] = int(o[-1])
        elif op == 'd':
            gs['dash'] = (list(o[-2]) if isinstance(o[-2], list) else [], o[-1])
        elif op == 'gs':
            nm = o[-1]
            mm = re.match(r'pgf@(CA|ca)([\d.]+)', nm or '')
            if mm:
                gs[mm.group(1)] = float(mm.group(2))
        elif op in ('g', 'G', 'rg', 'RG', 'k', 'K', 'sc', 'SC', 'scn', 'SCN'):
            nums = [x for x in o if isinstance(x, float)]
            if op in ('g', 'G') or len(nums) == 1:
                col = (nums[-1],) * 3
            elif op in ('k', 'K') or len(nums) == 4:
                col = cmyk2rgb(*nums[-4:])
            else:
                col = tuple(nums[-3:])
            if op in ('g', 'rg', 'k', 'sc', 'scn'):
                gs['fill'] = col
            else:
                gs['stroke'] = col
        elif op == 'm':
            path.append([('M', mat_apply(gs['ctm'], o[-2], o[-1]))])
        elif op == 'l':
            if not path:
                path.append([])
            path[-1].append(('L', mat_apply(gs['ctm'], o[-2], o[-1])))
        elif op in ('c', 'v', 'y'):
            pts = o[-6:] if op == 'c' else o[-4:]
            P = [mat_apply(gs['ctm'], pts[i], pts[i + 1]) for i in range(0, len(pts), 2)]
            last = path[-1][-1][-1] if path and path[-1] else None
            if op == 'v':
                P = [last] + P
            elif op == 'y':
                P = P + [P[-1]]
            path[-1].append(('C', P[0], P[1], P[2]))
        elif op == 'h':
            if path:
                path[-1].append(('Z',))
        elif op == 're':
            x, y, w, h = o[-4:]
            pts = [mat_apply(gs['ctm'], *p) for p in ((x, y), (x + w, y), (x + w, y + h), (x, y + h))]
            path.append([('M', pts[0]), ('L', pts[1]), ('L', pts[2]), ('L', pts[3]), ('Z',)])
        elif op in ('S', 's', 'f', 'F', 'f*', 'B', 'B*', 'b', 'b*', 'n'):
            if op != 'n' and cur_path is not None:
                sc = math.sqrt(abs(gs['ctm'][0] * gs['ctm'][3] - gs['ctm'][1] * gs['ctm'][2]))
                paints = paths.setdefault(cur_path, [])
                paints.append(dict(op=op, sub=path, stroke=gs['stroke'], fill=gs['fill'],
                                   lw=gs['lw'] * sc, dash=([x * sc for x in gs['dash'][0]], gs['dash'][1] * sc),
                                   CA=gs['CA'], ca=gs['ca'], cap=gs['cap'], join=gs['join'],
                                   stroked=op in ('S', 's', 'B', 'B*', 'b', 'b*'),
                                   filled=op in ('f', 'F', 'f*', 'B', 'B*', 'b', 'b*')))
            path = []
        elif op == 'MP':
            nm = o[-1]
            if nm == 'TDO':
                origin = list(gs['ctm'])
            elif nm.startswith('TDP'):
                cur_path = int(nm[3:])
                order.append(('P', cur_path))
            elif nm == 'TDE':
                cur_path = None
            elif nm.startswith('TDN'):
                cur_node.append(int(nm[3:]))
                nodes.setdefault(int(nm[3:]), {})
                order.append(('N', int(nm[3:])))
            elif nm == 'TDX':
                if cur_node:
                    cur_node.pop()
        elif op == 'BT':
            in_text = True
            text['tm'] = [1, 0, 0, 1, 0, 0]
        elif op == 'ET':
            in_text = False
        elif op == 'Tf':
            text['font'], text['size'] = o[-2], o[-1]
        elif op == 'Tm':
            text['tm'] = o[-6:]
        elif op in ('Tj', 'TJ', "'", '"'):
            if cur_node:
                rec = nodes[cur_node[-1]]
                if 'text_color' not in rec:
                    m = mat_mul(text['tm'], gs['ctm'])
                    sc = math.sqrt(abs(m[0] * m[3] - m[1] * m[2]))
                    rec['text_color'] = gs['fill']
                    rec['font'] = fonts.get(text['font'], text['font'])
                    rec['font_size'] = (text['size'] or 0) * sc
                    rec['text_alpha'] = gs['ca']
    if origin is None:
        raise ValueError('origin marker not found in PDF')
    inv = mat_inv(origin)

    def to_canvas(p):
        x, y = mat_apply(inv, p[0], p[1])
        return (x * PT_PER_BP, y * PT_PER_BP)
    scale = math.sqrt(abs(origin[0] * origin[3] - origin[1] * origin[2]))
    for k, paints in paths.items():
        for pt in paints:
            pt['sub'] = [[(seg[0],) + tuple(to_canvas(p) for p in seg[1:]) for seg in sp] for sp in pt['sub']]
            pt['lw'] = pt['lw'] / scale * PT_PER_BP
            pt['dash'] = ([x / scale * PT_PER_BP for x in pt['dash'][0]], pt['dash'][1] / scale * PT_PER_BP)
    for k, rec in nodes.items():
        if 'font_size' in rec:
            rec['font_size'] = rec['font_size'] / scale  # bp
    return dict(paths=paths, nodes=nodes, order=order)


# ============================================================================ geometry classification

def tokens_to_subpaths(tokens):
    """Raw TeX soft path tokens -> list of subpaths: dict(segs=[('M',p),('L',p,r),('C',c1,c2,p),('Z',)])"""
    subs = []
    cur = None
    pending_round = None
    i = 0
    while i < len(tokens):
        kind, x, y = tokens[i]
        if kind == 'moveto':
            if cur is not None and len(cur) == 1 and cur[0][0] == 'M':
                cur[0] = ('M', (x, y))
            else:
                cur = [('M', (x, y))]
                subs.append(cur)
        elif kind == 'lineto':
            if cur is None:
                cur = [('M', (x, y))]
                subs.append(cur)
            cur.append(('L', (x, y), pending_round))
            pending_round = None
        elif kind == 'curvetosupporta':
            c1 = (x, y)
            _, x2, y2 = tokens[i + 1]
            _, x3, y3 = tokens[i + 2]
            cur.append(('C', c1, (x2, y2), (x3, y3)))
            i += 2
        elif kind == 'closepath':
            cur.append(('Z', pending_round))
            pending_round = None
        elif kind == 'rectcorner':
            _, w, h = tokens[i + 1]
            cur = [('R', (x, y), (w, h))]
            subs.append(cur)
            i += 1
        elif kind == 'specialround':
            pending_round = (x, y)
        i += 1
    return [s for s in subs if not (len(s) == 1 and s[0][0] == 'M')]


def classify_subpath(sp):
    """-> dict(type='rect'|'ellipse'|'poly'|'generic', ...) in pt canvas coordinates."""
    if sp[0][0] == 'R':
        (x, y), (w, h) = sp[0][1], sp[0][2]
        return dict(type='rect', x1=min(x, x + w), y1=min(y, y + h), x2=max(x, x + w), y2=max(y, y + h), r=0,
                    ax=x <= x + w, ay=y <= y + h, vfirst=False, re=True)
    kinds = [s[0] for s in sp]
    closed = kinds[-1] == 'Z'
    body = sp[:-1] if closed else sp
    if all(k in ('M', 'L') for k in (s[0] for s in body)):
        pts = [s[1] for s in body]
        rounds = [s[2] for s in body[1:]] + ([sp[-1][1]] if closed else [])
        if closed and len(pts) >= 2 and abs(pts[0][0] - pts[-1][0]) < 1e-3 and abs(pts[0][1] - pts[-1][1]) < 1e-3:
            pts = pts[:-1]
        if closed and len(pts) == 4:
            xs = sorted(set(round(p[0], 3) for p in pts))
            ys = sorted(set(round(p[1], 3) for p in pts))
            if len(xs) == 2 and len(ys) == 2:
                xs = [min(p[0] for p in pts), max(p[0] for p in pts)]
                ys = [min(p[1] for p in pts), max(p[1] for p in pts)]
            axis = all(abs(pts[i][0] - pts[(i + 1) % 4][0]) < 1e-3 or abs(pts[i][1] - pts[(i + 1) % 4][1]) < 1e-3
                       for i in range(4))
            if len(xs) == 2 and len(ys) == 2 and axis:
                rr = [r for r in rounds if r]
                r = rr[0][0] if rr and len(rr) >= 3 and all(abs(q[0] - rr[0][0]) < 1e-6 for q in rr) else 0
                if rr and r == 0:
                    return dict(type='generic', sub=sp)
                vfirst = abs(pts[1][0] - pts[0][0]) < 1e-3
                return dict(type='rect', x1=xs[0], y1=ys[0], x2=xs[1], y2=ys[1], r=r,
                            ax=abs(pts[0][0] - xs[0]) < 1e-3, ay=abs(pts[0][1] - ys[0]) < 1e-3, vfirst=vfirst,
                            re=False)
        rr = [r for r in rounds if r]
        r = rr[0][0] if rr else 0
        if rr and not all(abs(q[0] - r) < 1e-6 for q in rr):
            return dict(type='generic', sub=sp)
        return dict(type='poly', pts=pts, closed=closed, r=r)
    if closed and kinds.count('C') == 4 and kinds.count('L') == 0:
        ends = [sp[0][1]] + [s[3] for s in sp if s[0] == 'C']
        xs = [p[0] for p in ends[:4]]
        ys = [p[1] for p in ends[:4]]
        cx, cy = (max(xs) + min(xs)) / 2, (max(ys) + min(ys)) / 2
        rx, ry = (max(xs) - min(xs)) / 2, (max(ys) - min(ys)) / 2
        ok = all(abs(p[0] - cx) < 1e-3 or abs(p[1] - cy) < 1e-3 for p in ends[:4])
        if ok and rx > 0 and ry > 0:
            return dict(type='ellipse', cx=cx, cy=cy, rx=rx, ry=ry)
    return dict(type='generic', sub=sp)


def sub_bbox(sp):
    pts = []
    for s in sp:
        if s[0] == 'R':
            (x, y), (w, h) = s[1], s[2]
            pts += [(x, y), (x + w, y + h)]
        elif s[0] == 'Z':
            continue
        elif s[0] == 'C':
            pts += [s[1], s[2], s[3]]
        else:
            pts.append(s[1])
    xs = [p[0] for p in pts]
    ys = [p[1] for p in pts]
    return min(xs), min(ys), max(xs), max(ys)


# ============================================================================ colours / text

def hexcol(c):
    return '#%02X%02X%02X' % tuple(max(0, min(255, int(round(v * 255)))) for v in c)


def rgb_tikz(hexs):
    h = hexs.lstrip('#')
    r, g, b = int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16)
    return '{rgb,255:red,%d;green,%d;blue,%d}' % (r, g, b)


SYMBOLS = {'quad': '\u2003', 'qquad': '\u2003\u2003', ',': '\u2009', ';': '\u2005', ':': '\u2005',
           ' ': ' ', '&': '&amp;', '%': '%', '$': '$', '#': '#', '_': '_', '{': '{', '}': '}',
           'ldots': '\u2026', 'dots': '\u2026', 'textendash': '\u2013', 'textemdash': '\u2014',
           'S': '\u00a7', 'textbullet': '\u2022', 'checkmark': '\u2713', 'times': '\u00d7',
           'Rightarrow': '\u21d2', 'rightarrow': '\u2192', 'leftarrow': '\u2190', 'enspace': '\u2002',
           'thinspace': '\u2009', 'newline': '<br>', 'par': '<br>', 'hfill': ' ', 'noindent': '',
           'selectfont': '', 'centering': '', 'raggedright': '', 'raggedleft': '', 'strut': '',
           'normalfont': '', 'relax': ''}
SWITCHES = {'bfseries': ('<b>', '</b>'), 'itshape': ('<i>', '</i>'), 'em': ('<i>', '</i>'),
            'slshape': ('<i>', '</i>'), 'ttfamily': ('<span style="font-family:monospace">', '</span>'),
            'sffamily': ('<span style="font-family:sans-serif">', '</span>'), 'bf': ('<b>', '</b>'),
            'it': ('<i>', '</i>')}
WRAPS = {'textbf': ('<b>', '</b>'), 'textit': ('<i>', '</i>'), 'emph': ('<i>', '</i>'),
         'textsl': ('<i>', '</i>'), 'underline': ('<u>', '</u>'),
         'texttt': ('<span style="font-family:monospace">', '</span>'),
         'textsf': ('<span style="font-family:sans-serif">', '</span>'),
         'textsc': ('<span style="font-variant:small-caps">', '</span>'), 'textrm': ('', ''),
         'textup': ('', ''), 'textnormal': ('', ''), 'mbox': ('', ''), 'text': ('', ''), 'hbox': ('', ''),
         'textsuperscript': ('<sup>', '</sup>'), 'textsubscript': ('<sub>', '</sub>')}
SIZES = {'tiny': 5, 'scriptsize': 7, 'footnotesize': 8, 'small': 9, 'normalsize': 10, 'large': 12,
         'Large': 14.4, 'LARGE': 17.28, 'huge': 20.74, 'Huge': 24.88}


class TexToHtml:
    def __init__(self, macros, labels, px_per_pt):
        self.macros, self.labels, self.k = macros, labels, px_per_pt

    def conv(self, s, depth=0):
        out = []
        stack = [[]]  # closing tags per group
        i, n = 0, len(s)
        while i < n:
            c = s[i]
            if c == '$':
                j = i + 1
                while j < n and not (s[j] == '$' and s[j - 1] != '\\'):
                    j += 1
                math_ = s[i + 1:j]
                out.append('\\(' + html.escape(math_, quote=False) + '\\)')
                i = j + 1
                continue
            if c == '\\':
                name, j = read_cs(s, i)
                if name == '\\':
                    j2 = j
                    if j2 < n and s[j2] == '*':
                        j2 += 1
                    if j2 < n and s[j2] == '[':
                        j2 = skip_group(s, j2)
                    out.append('<br>')
                    i = j2
                    continue
                if name == '(':  # inline math \( .. \)
                    e = s.find('\\)', j)
                    out.append('\\(' + html.escape(s[j:e], quote=False) + '\\)')
                    i = e + 2
                    continue
                if name in WRAPS and j < n:
                    j2 = skip_ws(s, j)
                    if j2 < n and s[j2] == '{':
                        e = skip_group(s, j2)
                        a, b = WRAPS[name]
                        out.append(a + self.conv(s[j2 + 1:e - 1], depth + 1) + b)
                        i = e
                        continue
                if name in SWITCHES:
                    a, b = SWITCHES[name]
                    out.append(a)
                    stack[-1].append(b)
                    i = j
                    continue
                if name == 'fontsize':
                    j2 = skip_ws(s, j)
                    e1 = skip_group(s, j2)
                    size = float(re.sub(r'[a-z]+', '', s[j2 + 1:e1 - 1]))
                    j3 = skip_ws(s, e1)
                    if j3 < n and s[j3] == '{':
                        e1 = skip_group(s, j3)
                    out.append('<span style="font-size:%.2fpx">' % (size * self.k))
                    stack[-1].append('</span>')
                    i = e1
                    continue
                if name in SIZES:
                    out.append('<span style="font-size:%.2fpx">' % (SIZES[name] * self.k))
                    stack[-1].append('</span>')
                    i = j
                    continue
                if name in ('ref', 'cref', 'Cref', 'autoref', 'eqref', 'pageref'):
                    j2 = skip_ws(s, j)
                    e = skip_group(s, j2)
                    lab = s[j2 + 1:e - 1]
                    txt = self.labels.get(lab, '??')
                    out.append(('(%s)' % txt) if name == 'eqref' else txt)
                    i = e
                    continue
                if name in ('color', 'textcolor', 'label', 'hspace', 'vspace', 'phantom', 'hphantom',
                            'vphantom', 'rule', 'kern'):
                    j2 = skip_ws(s, j)
                    if j2 < n and s[j2] == '{':
                        e = skip_group(s, j2)
                        if name == 'textcolor':
                            j3 = skip_ws(s, e)
                            e2 = skip_group(s, j3)
                            out.append(self.conv(s[j3 + 1:e2 - 1], depth + 1))
                            e = e2
                        elif name == 'rule':
                            j3 = skip_ws(s, e)
                            if j3 < n and s[j3] == '{':
                                e = skip_group(s, j3)
                        i = e
                        continue
                if name in SYMBOLS:
                    out.append(SYMBOLS[name])
                    i = j
                    if name.isalpha():
                        while i < n and s[i] == ' ':
                            i += 1
                    continue
                if name in self.macros and depth < 10:
                    out.append(self.conv(self.macros[name], depth + 1))
                    i = j
                    if name.isalpha() and i < n and s[i] == ' ':
                        out.append('')
                    continue
                # unknown command: drop the name, keep arguments
                i = j
                if name.isalpha():
                    while i < n and s[i] == ' ':
                        i += 1
                continue
            if c == '{':
                stack.append([])
                i += 1
                continue
            if c == '}':
                if len(stack) > 1:
                    out.extend(reversed(stack.pop()))
                i += 1
                continue
            if c == '%':
                i = skip_comment(s, i)
                continue
            if c == '~':
                out.append('\u00a0')
                i += 1
                continue
            if s.startswith('---', i):
                out.append('\u2014')
                i += 3
                continue
            if s.startswith('--', i):
                out.append('\u2013')
                i += 2
                continue
            if s.startswith('``', i):
                out.append('\u201c')
                i += 2
                continue
            if s.startswith("''", i):
                out.append('\u201d')
                i += 2
                continue
            if c in ' \t\r\n':
                if out and not out[-1].endswith(' ') and not out[-1].endswith('<br>'):
                    out.append(' ')
                i += 1
                while i < n and s[i] in ' \t\r\n':
                    i += 1
                continue
            out.append(html.escape(c, quote=False))
            i += 1
        while stack:
            out.extend(reversed(stack.pop()))
        res = ''.join(out).strip()
        return res


class HtmlToTex(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.out = []

    def handle_starttag(self, tag, attrs):
        if tag in ('b', 'strong'):
            self.out.append('\\textbf{')
        elif tag in ('i', 'em'):
            self.out.append('\\textit{')
        elif tag == 'u':
            self.out.append('\\underline{')
        elif tag == 'br':
            self.out.append('\\\\')
        elif tag in ('div', 'p') and self.out:
            self.out.append('\\\\')

    def handle_endtag(self, tag):
        if tag in ('b', 'strong', 'i', 'em', 'u'):
            self.out.append('}')

    def handle_data(self, data):
        self.out.append(data)

    @staticmethod
    def convert(h):
        p = HtmlToTex()
        p.feed(h or '')
        s = ''.join(p.out)
        # protect math \( .. \)
        parts = re.split(r'(\\\(.*?\\\))', s)
        res = []
        for part in parts:
            if part.startswith('\\(') and part.endswith('\\)'):
                res.append('$' + part[2:-2] + '$')
            else:
                t = part
                if not re.search(r'\\(textbf|textit|underline)\{|\\\\', t):
                    t = re.sub(r'([&%#_])', r'\\\1', t)
                else:
                    t = re.sub(r'(?<!\\)([&%#_])', r'\\\1', t)
                t = (t.replace('\u2003', '\\quad ').replace('\u00a0', '~').replace('\u2009', '\\,')
                     .replace('\u2013', '--').replace('\u2014', '---').replace('\u21d2', '$\\Rightarrow$'))
                res.append(t)
        return ''.join(res).strip()


def read_macros(pre_text):
    macros = {}
    if not pre_text:
        return macros
    for m in re.finditer(r'\\(?:re)?newcommand\*?\s*\{?\\([A-Za-z@]+)\}?\s*\{', pre_text):
        e = skip_group(pre_text, m.end() - 1)
        macros[m.group(1)] = pre_text[m.end():e - 1]
    for m in re.finditer(r'\\def\\([A-Za-z@]+)\s*\{', pre_text):
        e = skip_group(pre_text, m.end() - 1)
        macros.setdefault(m.group(1), pre_text[m.end():e - 1])
    return macros


def read_labels(aux):
    labels = {}
    if aux and os.path.exists(aux):
        for m in re.finditer(r'\\newlabel\{([^}]*)\}\{\{([^}]*)\}', open(aux, encoding='latin1').read()):
            labels[m.group(1)] = m.group(2)
    return labels


# ============================================================================ draw.io XML helpers

def style_str(d):
    parts = []
    for k, v in d.items():
        parts.append(k if v is None else '%s=%s' % (k, v))
    return ';'.join(parts) + ';'


def style_dict(s):
    d = {}
    for part in (s or '').split(';'):
        if not part:
            continue
        if '=' in part:
            k, v = part.split('=', 1)
            d[k] = v
        else:
            d[part] = None
    return d


def fnum(x):
    s = ('%.6f' % x).rstrip('0').rstrip('.')
    return '0' if s in ('-0', '') else s


def encode_stencil(xml):
    data = urllib.parse.quote(xml, safe="~()*!.'")
    co = zlib.compressobj(9, zlib.DEFLATED, -15)
    raw = co.compress(data.encode()) + co.flush()
    return base64.b64encode(raw).decode()


def pack(obj):
    return base64.b64encode(zlib.compress(json.dumps(obj, separators=(',', ':')).encode(), 9)).decode()


def unpack(s):
    return json.loads(zlib.decompress(base64.b64decode(s)).decode())


def decompress_diagram(text):
    data = base64.b64decode(text)
    raw = zlib.decompress(data, -15)
    return urllib.parse.unquote(raw.decode())


# ============================================================================ tikz -> drawio

class Exporter:
    def __init__(self, texpath, main=None, preamble=None, scale=2.0, aux=None, keep=None):
        self.texpath = texpath
        self.src = open(texpath, encoding='utf-8').read()
        self.scale = scale
        self.k = scale / PT_PER_BP  # px per pt  (1 px == 1 bp at scale 1)
        self.pre, self.basedir, self.standalone = get_preamble(self.src, texpath, main, preamble)
        if aux is None and main is None and not self.standalone:
            mt = find_main_tex(texpath)
            if mt:
                aux = os.path.splitext(mt)[0] + '.aux'
        elif aux is None and main:
            aux = os.path.splitext(main)[0] + '.aux'
        self.labels = read_labels(aux)
        self.macros = read_macros((self.pre or '') + self.src[:self.src.find('\\begin{tikzpicture}')])
        self.keep = keep
        self.check = True

    # ------------------------------------------------------------------ probe
    def probe(self):
        """Instrumented build.  Loops are unrolled so every iteration is addressable; if that is not
        rendering-equivalent (or fails), fall back to treating each loop as one statement."""
        self.doc = split_document(self.src)
        work = self.keep or tempfile.mkdtemp(prefix='tikzdrawio_')
        os.makedirs(work, exist_ok=True)
        try:
            ref = None
            for unroll in (True, False):
                try:
                    self._probe(work, unroll)
                except RuntimeError as e:
                    if not unroll:
                        raise
                    sys.stderr.write('note: probe with unrolled loops failed; retrying with atomic loops\n')
                    continue
                if not self.check:
                    break
                if ref is None:
                    texdir = os.path.dirname(os.path.abspath(self.texpath))
                    doc = build_doc(self.src, self.pre, self.standalone, '')
                    ref = run_latex(doc, os.path.join(work, 'ref'), 'ref', [texdir, self.basedir])
                same = render_equal(ref, os.path.join(work, 'probe.pdf'))
                if same:
                    break
                if unroll:
                    sys.stderr.write('note: unrolled loops render differently; retrying with atomic loops\n')
                else:
                    sys.stderr.write('warning: instrumented build differs from the original rendering\n')
        finally:
            if not self.keep:
                shutil.rmtree(work, ignore_errors=True)

    def _probe(self, work, unroll):
        doc = self.doc
        tree, tail = build_tree(doc['body'], 'S', unroll)
        self.tree, self.tail = tree, tail
        marked = ('path', 'foreach')
        parts = [doc['prefix'], doc['popts'], '\\tdOrigin']
        for st in tree:
            if st['kind'] == 'foreach' and st.get('iters') is not None:
                parts.append(st['lead'])
                for leaf, _ in iter_leaves([st]):
                    lead = leaf['lead'] if leaf['lead'].strip() else ' '
                    if leaf['kind'] in marked:
                        parts.append('%s\\tdS{%s}%s\\tdS{0}' % (lead, leaf['id'], leaf['code']))
                    else:
                        parts.append(lead + leaf['code'])
            elif st['kind'] in marked:
                parts.append(st['lead'] + '\\tdS{%s}' % st['id'] + st['code'] + '\\tdS{0}')
            else:
                parts.append(st['lead'] + st['code'])
        parts.append(tail)
        parts.append(doc['suffix'])
        probe_src = ''.join(parts)
        open(os.path.join(work, 'tdprobe.sty'), 'w').write(PROBE_STY)
        texdir = os.path.dirname(os.path.abspath(self.texpath))
        doctext = build_doc(probe_src, self.pre, self.standalone, '\\usepackage{tdprobe}\n')
        pdf = run_latex(doctext, work, 'probe', [texdir, self.basedir])
        self.tdpaths, self.tdnodes = parse_tdlog(os.path.join(work, 'probe.tdlog'))
        stream, fonts = pdf_page_contents(open(pdf, 'rb').read())
        self.pdf = interpret_pdf(stream, fonts)

    # ------------------------------------------------------------------ context: styles, fonts
    def setup_styles(self):
        self.styles = {}
        pre_tik = (self.pre or '') + self.doc['prefix']
        for m in re.finditer(r'\\tikzset\s*\{', pre_tik):
            e = skip_group(pre_tik, m.end() - 1)
            collect_styles(pre_tik[m.end():e - 1], self.styles)
        popts = self.doc['popts'].strip()
        if popts.startswith('['):
            popts = popts[1:-1]
        collect_styles(popts, self.styles)
        self.pic_kv = expand_opts(popts, self.styles)

    def font_for(self, ctx_kvs):
        spec = None
        for k, v in self.pic_kv + ctx_kvs:
            if k == 'font':
                spec = strip_braces(v or '')
            elif k == 'node font':
                spec = strip_braces(v or '')
        return parse_font(spec)

    # ------------------------------------------------------------------ build cells
    def build(self):
        self.setup_styles()
        stmt_info = {}
        for leaf, top in iter_leaves(self.tree):
            info = dict(top=top['id'], leaf=leaf['id'], kind=leaf['kind'], code=leaf['code'])
            if leaf['kind'] == 'path':
                info['parsed'] = parse_path_stmt(leaf['code'])
            stmt_info[leaf['id']] = info
        self.stmt_info = stmt_info
        # nodes per statement, matched to parsed node specs
        by_stmt_nodes = {}
        for k in sorted(self.tdnodes):
            by_stmt_nodes.setdefault(self.tdnodes[k]['stmt'], []).append(self.tdnodes[k])
        node_spec = {}
        for sid, lst in by_stmt_nodes.items():
            info = stmt_info.get(sid)
            specs = list(info['parsed']['nodes']) if info and 'parsed' in info else []
            si = 0
            for tn in lst:
                spec = None
                if si < len(specs):
                    spec = specs[si]
                    if spec['name'] and spec['name'] != tn['name'] and not tn['name'].startswith('td@n'):
                        # try to find by name
                        cand = [s for s in specs if s['name'] == tn['name']]
                        spec = cand[0] if cand else spec
                    si += 1
                node_spec[tn['k']] = spec
        self.node_spec = node_spec

        cells = []
        prims = {}
        for kind, k in self.pdf['order']:
            if kind == 'N':
                tn = self.tdnodes.get(k)
                if tn is None or tn['shape'] == 'coordinate':
                    continue
                c = self.node_cell(tn)
                if c:
                    cells.append(c)
            else:
                tp = self.tdpaths.get(k)
                if tp is None or tp['node'] is not None or not tp['usage'] or not tp['tokens']:
                    continue
                if tp['usage'] == ['clip'] or tp['usage'] == ['use as bounding box']:
                    continue
                cells.extend(self.path_cells(tp))
        self.cells = cells

    # .............................................................. nodes
    def node_cell(self, tn):
        spec = self.node_spec.get(tn['k'])
        info = self.stmt_info.get(tn['stmt'])
        pinfo = self.pdf['nodes'].get(tn['k'], {})
        cx, cy = tn['center']
        ex, ey = tn['east']
        nx, ny = tn['north']
        ang = math.degrees(math.atan2(ey - cy, ex - cx))
        if abs(ang) < 1e-4:
            ang = 0.0
        hw = math.hypot(ex - cx, ey - cy)
        hh = math.hypot(nx - cx, ny - cy)
        # background path of the node
        bg = None
        for p in self.tdpaths.values():
            if p['node'] == tn['k'] and p['usage'] and p['tokens']:
                bg = p
        style = {}
        shape = 'text'
        if bg is not None:
            subs = tokens_to_subpaths(bg['tokens'])
            paints = self.pdf['paths'].get(bg['k'], [])
            paint = paints[0] if paints else None
            cl = classify_subpath(subs[0]) if subs else dict(type='generic')
            if cl['type'] == 'rect' and ang == 0:
                # keep the exact anchor centre; take the extent from the drawn border
                hw = max(abs(cl['x2'] - cx), abs(cx - cl['x1']))
                hh = max(abs(cl['y2'] - cy), abs(cy - cl['y1']))
                shape = 'rect'
                if cl['r'] > 0:
                    style.update(rounded='1', absoluteArcSize='1', arcSize=fnum(2 * cl['r'] * self.k))
                else:
                    style['rounded'] = '0'
            elif cl['type'] == 'ellipse' and ang == 0:
                hw, hh = cl['rx'], cl['ry']
                shape = 'ellipse'
            elif cl['type'] == 'poly' and cl['closed'] and len(cl['pts']) == 4:
                pts = cl['pts']
                hw = math.hypot(pts[1][0] - pts[0][0], pts[1][1] - pts[0][1]) / 2
                hh = math.hypot(pts[2][0] - pts[1][0], pts[2][1] - pts[1][1]) / 2
                if abs(ang) % 180 > 45 and abs(ang) % 180 < 135:
                    hw, hh = hh, hw
                shape = 'rect'
                style['rounded'] = '0'
            else:
                shape = 'rect'
                style['rounded'] = '0'
            if paint:
                style['fillColor'] = hexcol(paint['fill']) if paint['filled'] else 'none'
                style['strokeColor'] = hexcol(paint['stroke']) if paint['stroked'] else 'none'
                style['strokeWidth'] = fnum(paint['lw'] * self.k)
                self.dash_style(style, paint)
                if paint['filled'] and paint['ca'] < 1:
                    style['fillOpacity'] = fnum(paint['ca'] * 100)
                if paint['stroked'] and paint['CA'] < 1:
                    style['strokeOpacity'] = fnum(paint['CA'] * 100)
            else:
                style['fillColor'] = 'none'
                style['strokeColor'] = 'none'
        if shape == 'text':
            style = {'text': None, 'strokeColor': 'none', 'fillColor': 'none'}
        elif shape == 'ellipse':
            style = dict([('ellipse', None)] + list(style.items()))
        # text / font
        ctx = []
        if info and 'parsed' in info:
            for o in info['parsed']['opts']:
                ctx += [(kk, vv) for kk, vv in expand_opts(o, self.styles) if kk in ('font', 'node font')]
        nkv = []
        if spec:
            for o in spec['opts']:
                nkv += expand_opts(o, self.styles)
        f = self.font_for(ctx + nkv)
        size_pt = f['size']
        if size_pt is None and pinfo.get('font_size'):
            size_pt = pinfo['font_size'] * PT_PER_BP
        if size_pt is None:
            size_pt = 10.0
        align = last_value(nkv, 'align') or 'center'
        align = {'flush left': 'left', 'flush right': 'right', 'flush center': 'center', 'justify': 'left'}.get(align, align)
        conv = TexToHtml(self.macros, self.labels, self.k)
        tex = (spec or {}).get('text') or ''
        value = conv.conv(tex) if tex.strip() else ''
        fs = 0
        if f['bold']:
            fs |= 1
        if f['italic']:
            fs |= 2
        tcol = hexcol(pinfo.get('text_color', (0, 0, 0)))
        style.update(html='1', whiteSpace='nowrap', overflow='visible', spacing='0',
                     fontFamily=self.font_family(pinfo.get('font')), fontSize=fnum(size_pt * self.k),
                     fontColor=tcol, align=align if align in ('left', 'right', 'center') else 'center',
                     verticalAlign='middle')
        if fs:
            style['fontStyle'] = str(fs)
        if ang:
            style['rotation'] = fnum(-ang)
        x, y = self.X(cx - hw), self.Y(cy + hh)
        cell = dict(kind='vertex', style=style, value=value, x=x, y=y, w=2 * hw * self.k, h=2 * hh * self.k,
                    prim=dict(type='node', stmt=tn['stmt'], name=tn['name'], shape=tn['shape'],
                              center=[cx, cy], angle=ang, hw=hw, hh=hh, tex=tex,
                              spec=spec, k=tn['k']))
        return cell

    def font_family(self, base):
        base = base or ''
        if 'Libertin' in base:
            return 'Linux Libertine O'
        if 'Times' in base or base.startswith('t1') or 'txr' in base:
            return 'Times New Roman'
        if 'Helvetica' in base or 'Arial' in base:
            return 'Helvetica'
        return 'Latin Modern Roman'

    def dash_style(self, style, paint):
        if paint['stroked'] and paint['dash'][0]:
            style['dashed'] = '1'
            style['fixDash'] = '1'
            style['dashPattern'] = ' '.join(fnum(x * self.k) for x in paint['dash'][0])

    # .............................................................. paths
    def path_cells(self, tp):
        subs = tokens_to_subpaths(tp['tokens'])
        paints = self.pdf['paths'].get(tp['k'], [])
        if not paints:
            return []
        main = paints[0]
        tips = paints[1:]
        base = {}
        base['fillColor'] = hexcol(main['fill']) if main['filled'] else 'none'
        base['strokeColor'] = hexcol(main['stroke']) if main['stroked'] else 'none'
        base['strokeWidth'] = fnum(main['lw'] * self.k)
        self.dash_style(base, main)
        if main['filled'] and main['ca'] < 1:
            base['fillOpacity'] = fnum(main['ca'] * 100)
        if main['stroked'] and main['CA'] < 1:
            base['strokeOpacity'] = fnum(main['CA'] * 100)
        cls = [classify_subpath(sp) for sp in subs]
        filled = main['filled']
        cells = []
        if len(subs) > 1 and filled:
            # filled multi-subpath: keep as one generic shape
            cls = [dict(type='generic', sub=[seg for sp in subs for seg in sp], multi=True)]
            subs = [cls[0]['sub']]
        for si, (sp, cl) in enumerate(zip(subs, cls)):
            prim = dict(type='path', stmt=tp['stmt'], k=tp['k'], sub=si, nsub=len(subs), cls=cl,
                        sh_start=tp['sh_start'], sh_end=tp['sh_end'], usage=tp['usage'])
            st = dict(base)
            if cl['type'] == 'rect':
                if cl['r'] > 0:
                    st = dict([('rounded', '1'), ('absoluteArcSize', '1'), ('arcSize', fnum(2 * cl['r'] * self.k))] + list(st.items()))
                else:
                    st = dict([('rounded', '0')] + list(st.items()))
                st['html'] = '1'
                cells.append(dict(kind='vertex', style=st, value='', x=self.X(cl['x1']), y=self.Y(cl['y2']),
                                  w=(cl['x2'] - cl['x1']) * self.k, h=(cl['y2'] - cl['y1']) * self.k, prim=prim))
            elif cl['type'] == 'ellipse':
                st = dict([('ellipse', None)] + list(st.items()))
                st['html'] = '1'
                cells.append(dict(kind='vertex', style=st, value='', x=self.X(cl['cx'] - cl['rx']),
                                  y=self.Y(cl['cy'] + cl['ry']), w=2 * cl['rx'] * self.k, h=2 * cl['ry'] * self.k,
                                  prim=prim))
            elif cl['type'] == 'poly' and not cl['closed'] and len(cl['pts']) >= 2:
                pts = [list(p) for p in cl['pts']]
                # visible end points: apply shortening
                pts = self.shorten(pts, tp['sh_start'], tp['sh_end'])
                st = dict(endArrow='none', startArrow='none', html='1')
                st['rounded'] = '1' if cl['r'] > 0 else '0'
                if cl['r'] > 0:
                    st['arcSize'] = fnum(2 * cl['r'] * self.k)
                st.update(dict((k2, v2) for k2, v2 in base.items() if k2 != 'fillColor'))
                st['endFill'] = '1'
                self.apply_tips(st, pts, tips)
                prim['vis'] = pts
                cells.append(dict(kind='edge', style=st, value='', pts=[(self.X(p[0]), self.Y(p[1])) for p in pts],
                                  prim=prim))
            else:
                x1, y1, x2, y2 = sub_bbox(sp if cl['type'] != 'poly' else [('M', p) for p in cl['pts']])
                if x2 - x1 < 1e-3:
                    x2 = x1 + 1e-3
                if y2 - y1 < 1e-3:
                    y2 = y1 + 1e-3
                w, h = x2 - x1, y2 - y1
                if cl['type'] == 'poly':
                    segs = [('M', cl['pts'][0])] + [('L', p) for p in cl['pts'][1:]] + ([('Z',)] if cl['closed'] else [])
                    cl = dict(type='generic', sub=segs, r=cl.get('r', 0))
                    prim['cls'] = cl
                xml = self.stencil_xml(cl['sub'], x1, y1, w, h, filled, main['stroked'], tips)
                st = dict(shape='stencil(%s)' % encode_stencil(xml))
                st.update(base)
                st['html'] = '1'
                st['aspect'] = 'fixed' if False else 'variable'
                prim['bbox'] = [x1, y1, x2, y2]
                cells.append(dict(kind='vertex', style=st, value='', x=self.X(x1), y=self.Y(y2), w=w * self.k,
                                  h=h * self.k, prim=prim))
                tips = []  # drawn into the stencil
        return cells

    def shorten(self, pts, s0, s1):
        pts = [list(p) for p in pts]
        for end, d in ((0, s0), (-1, s1)):
            if abs(d) < 1e-9:
                continue
            a = pts[end]
            b = pts[1] if end == 0 else pts[-2]
            L = math.hypot(b[0] - a[0], b[1] - a[1])
            if L > 0:
                a[0] += (b[0] - a[0]) / L * d
                a[1] += (b[1] - a[1]) / L * d
        return pts

    def apply_tips(self, st, pts, tips):
        for tip in tips:
            allp = [seg[-1] for sp in tip['sub'] for seg in sp if seg[0] != 'Z']
            if not allp:
                continue
            ds = [math.hypot(p[0] - pts[0][0], p[1] - pts[0][1]) for p in allp]
            de = [math.hypot(p[0] - pts[-1][0], p[1] - pts[-1][1]) for p in allp]
            at_start = min(ds) < min(de)
            ref = pts[0] if at_start else pts[-1]
            length = max(ds if at_start else de)
            nseg = len(allp)
            if tip['filled']:
                kind = 'block' if nseg <= 4 and not any(seg[0] == 'C' for sp in tip['sub'] for seg in sp) and nseg == 3 else 'classic'
            else:
                kind = 'open'
            pre = 'start' if at_start else 'end'
            st[pre + 'Arrow'] = kind
            st[pre + 'Fill'] = '1' if tip['filled'] else '0'
            st[pre + 'Size'] = fnum(length * self.k)

    def stencil_xml(self, segs, x1, y1, w, h, filled, stroked, tips):
        W, H = w * self.k, h * self.k

        def P(p):
            return fnum((p[0] - x1) * self.k), fnum((y1 + h - p[1]) * self.k)
        out = ['<shape w="%s" h="%s" aspect="variable" strokewidth="inherit"><foreground><path>' % (fnum(W), fnum(H))]
        for s in segs:
            if s[0] == 'M':
                out.append('<move x="%s" y="%s"/>' % P(s[1]))
            elif s[0] == 'L':
                out.append('<line x="%s" y="%s"/>' % P(s[1]))
            elif s[0] == 'C':
                a, b, c = P(s[1]), P(s[2]), P(s[3])
                out.append('<curve x1="%s" y1="%s" x2="%s" y2="%s" x3="%s" y3="%s"/>' % (a + b + c))
            elif s[0] == 'R':
                (x, y), (ww, hh) = s[1], s[2]
                pts = [(x, y), (x + ww, y), (x + ww, y + hh), (x, y + hh)]
                out.append('<move x="%s" y="%s"/>' % P(pts[0]))
                for p in pts[1:]:
                    out.append('<line x="%s" y="%s"/>' % P(p))
                out.append('<close/>')
            elif s[0] == 'Z':
                out.append('<close/>')
        out.append('</path>')
        out.append('<fillstroke/>' if filled and stroked else ('<fill/>' if filled else '<stroke/>'))
        out.append('</foreground></shape>')
        return ''.join(out)

    # .............................................................. coordinates
    def compute_frame(self):
        xs, ys = [], []
        for c in self.cells:
            p = c['prim']
            if p['type'] == 'node':
                xs += [p['center'][0] - p['hw'], p['center'][0] + p['hw']]
                ys += [p['center'][1] - p['hh'], p['center'][1] + p['hh']]
        for tp in self.tdpaths.values():
            for kind, x, y in tp['tokens']:
                if kind in ('moveto', 'lineto', 'curvetosupporta', 'curvetosupportb', 'curveto', 'rectcorner'):
                    xs.append(x)
                    ys.append(y)
        self.minx, self.maxy = min(xs), max(ys)
        self.margin = 20.0

    def X(self, x):
        return (x - self.minx) * self.k + self.margin

    def Y(self, y):
        return (self.maxy - y) * self.k + self.margin

    # .............................................................. write
    def write(self, out):
        self.probe()
        self.setup_styles()
        # frame needs node extents; compute from raw data first
        self.cells = []
        self.minx = self.maxy = 0
        self.margin = 0
        self.build()
        self.compute_frame()
        self.build()  # rebuild with final frame
        mxfile = ET.Element('mxfile', host='tikzdrawio', version=str(VERSION))
        diagram = ET.SubElement(mxfile, 'diagram', id='tikz', name=os.path.splitext(os.path.basename(self.texpath))[0])
        maxx = max([c.get('x', 0) + c.get('w', 0) for c in self.cells] + [0]) + self.margin
        maxyy = max([c.get('y', 0) + c.get('h', 0) for c in self.cells] + [0]) + self.margin
        model = ET.SubElement(diagram, 'mxGraphModel', dx='1200', dy='800', grid='0', gridSize='10', guides='1',
                              tooltips='1', connect='0', arrows='1', fold='1', page='1', pageScale='1',
                              pageWidth=str(int(maxx + 1)), pageHeight=str(int(maxyy + 1)), math='1', shadow='0')
        root = ET.SubElement(model, 'root')
        snapshot = {}
        prims = {}
        cell_xml = []
        for idx, c in enumerate(self.cells):
            cid = 'td%d' % (idx + 1)
            c['id'] = cid
            prims[cid] = self.prim_record(c)
            snapshot[cid] = self.snap(c)
        data = dict(version=VERSION, src_name=os.path.basename(self.texpath), prefix=self.doc['prefix'],
                    popts=self.doc['popts'], tail=self.tail, suffix=self.doc['suffix'],
                    tree=self.tree, k=self.k, minx=self.minx, maxy=self.maxy, margin=self.margin,
                    prims=prims, snap=snapshot, styles=self.styles, macros=self.macros)
        r0 = ET.SubElement(root, 'object', label='', id='0', tikzdrawio='1', tdData=pack(data))
        ET.SubElement(r0, 'mxCell')
        ET.SubElement(root, 'mxCell', id='1', parent='0')
        for c in self.cells:
            obj = ET.SubElement(root, 'object', label=c['value'], id=c['id'], tdStmt=c['prim']['stmt'])
            if c['kind'] == 'vertex':
                mc = ET.SubElement(obj, 'mxCell', style=style_str(c['style']), vertex='1', parent='1')
                ET.SubElement(mc, 'mxGeometry', x=fnum(c['x']), y=fnum(c['y']), width=fnum(c['w']),
                              height=fnum(c['h']), **{'as': 'geometry'})
            else:
                mc = ET.SubElement(obj, 'mxCell', style=style_str(c['style']), edge='1', parent='1')
                g = ET.SubElement(mc, 'mxGeometry', relative='1', **{'as': 'geometry'})
                p0, p1 = c['pts'][0], c['pts'][-1]
                ET.SubElement(g, 'mxPoint', x=fnum(p0[0]), y=fnum(p0[1]), **{'as': 'sourcePoint'})
                ET.SubElement(g, 'mxPoint', x=fnum(p1[0]), y=fnum(p1[1]), **{'as': 'targetPoint'})
                if len(c['pts']) > 2:
                    arr = ET.SubElement(g, 'Array', **{'as': 'points'})
                    for p in c['pts'][1:-1]:
                        ET.SubElement(arr, 'mxPoint', x=fnum(p[0]), y=fnum(p[1]))
        ET.indent(mxfile, space='  ')
        ET.ElementTree(mxfile).write(out, encoding='utf-8', xml_declaration=False)
        return len(self.cells)

    def prim_record(self, c):
        p = dict(c['prim'])
        if p['type'] == 'node' and p.get('spec') is not None:
            p['spec'] = dict(p['spec'])
        return p

    def snap(self, c):
        """Canonical, rounded snapshot of what was exported (used for change detection)."""
        c2 = dict(id=c['id'], kind=c['kind'], style=style_str(c['style']), value=c['value'])
        c2['geo'] = canon_geo(c)
        return c2


def canon_geo(c):
    """Geometry exactly as serialized -> floats."""
    if c['kind'] == 'vertex':
        return [float(fnum(c['x'])), float(fnum(c['y'])), float(fnum(c['w'])), float(fnum(c['h']))]
    return [[float(fnum(p[0])), float(fnum(p[1]))] for p in c['pts']]


TOL = 0.01


def geo_close(a, b):
    if len(a) != len(b):
        return False
    for x, y in zip(a, b):
        if isinstance(x, list):
            if not geo_close(x, y):
                return False
        elif abs(x - y) > TOL:
            return False
    return True


# ============================================================================ drawio -> tikz

def load_drawio(path, page=0):
    text = open(path, encoding='utf-8').read()
    root = ET.fromstring(text)
    if root.tag == 'mxfile':
        diagrams = root.findall('diagram')
        d = diagrams[page]
        model = d.find('mxGraphModel')
        if model is None:
            model = ET.fromstring(decompress_diagram(d.text.strip()))
    elif root.tag == 'mxGraphModel':
        model = root
    else:
        raise ValueError('not a draw.io file')
    cells = []
    for el in model.find('root'):
        if el.tag in ('object', 'UserObject'):
            mc = el.find('mxCell')
            attrs = dict(el.attrib)
            c = dict(attrs=attrs, id=attrs.get('id'), value=attrs.get('label', ''))
        else:
            mc = el
            c = dict(attrs={}, id=el.get('id'), value=el.get('value', ''))
        c['style'] = mc.get('style', '') if mc is not None else ''
        c['parent'] = mc.get('parent') if mc is not None else None
        c['vertex'] = mc is not None and mc.get('vertex') == '1'
        c['edge'] = mc is not None and mc.get('edge') == '1'
        c['source'] = mc.get('source') if mc is not None else None
        c['target'] = mc.get('target') if mc is not None else None
        g = mc.find('mxGeometry') if mc is not None else None
        c['geo'] = g
        cells.append(c)
    return cells


def cell_abs_offset(cell, byid):
    """Sum of parent (group/container) offsets."""
    dx = dy = 0.0
    p = cell['parent']
    while p and p in byid and byid[p]['geo'] is not None and byid[p]['vertex']:
        g = byid[p]['geo']
        dx += float(g.get('x', 0))
        dy += float(g.get('y', 0))
        p = byid[p]['parent']
    return dx, dy


def cell_geom(cell, byid):
    g = cell['geo']
    dx, dy = cell_abs_offset(cell, byid)
    if cell['vertex']:
        return dict(kind='vertex', x=float(g.get('x', 0)) + dx, y=float(g.get('y', 0)) + dy,
                    w=float(g.get('width', 0)), h=float(g.get('height', 0)))
    pts = []
    sp = tp = None
    arr = []
    if g is not None:
        for el in g:
            if el.tag == 'mxPoint' and el.get('as') == 'sourcePoint':
                sp = (float(el.get('x', 0)) + dx, float(el.get('y', 0)) + dy)
            elif el.tag == 'mxPoint' and el.get('as') == 'targetPoint':
                tp = (float(el.get('x', 0)) + dx, float(el.get('y', 0)) + dy)
            elif el.tag == 'Array' and el.get('as') == 'points':
                arr = [(float(p.get('x', 0)) + dx, float(p.get('y', 0)) + dy) for p in el]
    # attached terminals
    if cell['source'] and cell['source'] in byid:
        sp = terminal_point(byid[cell['source']], byid, arr[0] if arr else tp)
    if cell['target'] and cell['target'] in byid:
        tp = terminal_point(byid[cell['target']], byid, arr[-1] if arr else sp)
    pts = [sp] + arr + [tp]
    return dict(kind='edge', pts=[p for p in pts if p is not None])


def terminal_point(tc, byid, toward):
    g = cell_geom(tc, byid)
    cx, cy = g['x'] + g['w'] / 2, g['y'] + g['h'] / 2
    if toward is None:
        return (cx, cy)
    dx, dy = toward[0] - cx, toward[1] - cy
    if dx == 0 and dy == 0:
        return (cx, cy)
    sx = (g['w'] / 2) / abs(dx) if dx else float('inf')
    sy = (g['h'] / 2) / abs(dy) if dy else float('inf')
    s = min(sx, sy)
    return (cx + dx * s, cy + dy * s)


def tnum(x):
    s = ('%.6f' % x).rstrip('0').rstrip('.')
    return '0' if s in ('-0', '') else s


class Importer:
    def __init__(self, path, regen_all=False, page=0):
        self.cells = load_drawio(path, page)
        self.byid = {c['id']: c for c in self.cells}
        root = self.byid.get('0')
        if root is None or 'tdData' not in root['attrs']:
            self.data = None
        else:
            self.data = unpack(root['attrs']['tdData'])
        self.regen_all = regen_all
        self.notes = []
        self.tree_kind = {}
        if self.data:
            def walk(t):
                for st in t:
                    self.tree_kind[st['id']] = st['kind']
                    for it in st.get('iters') or []:
                        walk(it)
            walk(self.data['tree'])

    # coordinate conversion px -> pt
    def ptx(self, X):
        d = self.data
        return (X - d['margin']) / d['k'] + d['minx']

    def pty(self, Y):
        d = self.data
        return d['maxy'] - (Y - d['margin']) / d['k']

    def P(self, X, Y):
        return '(%spt,%spt)' % (tnum(self.ptx(X)), tnum(self.pty(Y)))

    def run(self):
        if self.data is None:
            return self.generic_picture()
        d = self.data
        snap, prims = d['snap'], d['prims']
        # gather current cells by original id
        draw_cells = [c for c in self.cells if c['id'] not in ('0', '1') and (c['vertex'] or c['edge'])]
        seen = {}
        leaf_cells = {}   # leaf stmt id -> list of (cell, status, delta)
        new_cells = []
        order_index = {}
        for pos, c in enumerate(draw_cells):
            cid = c['id']
            if cid in snap and cid not in seen and c['attrs'].get('tdStmt') == prims[cid]['stmt']:
                seen[cid] = c
                status, delta = self.compare(c, snap[cid])
                if self.regen_all:
                    status = 'changed'
                leaf_cells.setdefault(prims[cid]['stmt'], []).append((c, status, delta))
            else:
                new_cells.append((pos, c))
            order_index[cid] = pos
        # whole diagram dragged in draw.io: a global translation is not an edit
        allc = [x for v in leaf_cells.values() for x in v]
        if allc and all(st_ == 'moved' for _, st_, _ in allc):
            d0 = allc[0][2]
            if all(abs(dl[0] - d0[0]) <= 2 * TOL and abs(dl[1] - d0[1]) <= 2 * TOL for _, _, dl in allc):
                for sid in leaf_cells:
                    leaf_cells[sid] = [(c, 'same', None) for c, _, _ in leaf_cells[sid]]
                self.notes.append('whole diagram translated in draw.io: ignored')
        self.leaf_cells = leaf_cells
        # per leaf statement decision
        expected = {}
        for cid, p in prims.items():
            expected.setdefault(p['stmt'], []).append(cid)
        decisions = {}
        for sid, cids in expected.items():
            got = leaf_cells.get(sid, [])
            statuses = [s for _, s, _ in got]
            if len(got) == len(cids) and all(s == 'same' for s in statuses):
                decisions[sid] = ('verbatim', None)
            elif len(got) == len(cids) and all(s in ('moved', 'same') for s in statuses) and \
                    all(s == 'moved' for s in statuses) and \
                    all(abs(dl[0] - got[0][2][0]) <= 2 * TOL and abs(dl[1] - got[0][2][1]) <= 2 * TOL for _, _, dl in got):
                decisions[sid] = ('shift', got[0][2])
            else:
                decisions[sid] = ('regen', None)
        # WYSIWYG: statements that reference a named node whose statement is no longer verbatim
        # would silently follow it in TikZ; pin them to their exported geometry instead.
        defined = {}
        for cid, p in prims.items():
            nm = p.get('name')
            if p['type'] == 'node' and nm and not nm.startswith('td@n'):
                defined[nm] = p['stmt']
        moved_names = {nm for nm, sid in defined.items() if decisions.get(sid, ('verbatim',))[0] != 'verbatim'}
        if moved_names:
            for leaf, _ in iter_leaves(d['tree']):
                sid = leaf['id']
                if decisions.get(sid, ('x',))[0] != 'verbatim':
                    continue
                refs = set(re.findall(r'\(\s*([A-Za-z][\w@ -]*?)\s*(?:\.[^)]*)?\)', leaf['code']))
                if refs & moved_names:
                    decisions[sid] = ('regen', None)
                    self.notes.append('%s references moved node(s) %s: pinned to its drawn geometry' % (
                        sid, ', '.join(sorted(refs & moved_names))))
        self.decisions = decisions
        # emit tree
        out = [d['prefix'], d['popts']]
        body = self.emit_tree(d['tree'], scope_transform=[])
        # statement order according to drawio z-order
        body = self.reorder(body, order_index)
        # new cells: appended at the position of the preceding known cell's statement
        news = self.emit_new_cells(new_cells, draw_cells)
        for item in body:
            out.append(item['text'])
            for nt in news.get(item['id'], []):
                out.append(nt)
        for nt in news.get(None, []):
            out.append(nt)
        out.append(d['tail'])
        out.append(d['suffix'])
        return ''.join(out)

    def compare(self, c, s):
        g = cell_geom(c, self.byid)
        cur_geo = canon_geo(dict(kind=g['kind'], x=g.get('x'), y=g.get('y'), w=g.get('w'), h=g.get('h'), pts=g.get('pts')))
        same_style = style_dict(c['style']) == style_dict(s['style'])
        same_val = (c['value'] or '') == (s['value'] or '')
        if not (same_style and same_val):
            return 'changed', None
        if geo_close(cur_geo, s['geo']):
            return 'same', None
        if g['kind'] == 'vertex':
            if abs(cur_geo[2] - s['geo'][2]) <= TOL and abs(cur_geo[3] - s['geo'][3]) <= TOL:
                return 'moved', (cur_geo[0] - s['geo'][0], cur_geo[1] - s['geo'][1])
            return 'changed', None
        if len(cur_geo) == len(s['geo']):
            d0 = (cur_geo[0][0] - s['geo'][0][0], cur_geo[0][1] - s['geo'][0][1])
            if all(abs(a[0] - b[0] - d0[0]) <= 2 * TOL and abs(a[1] - b[1] - d0[1]) <= 2 * TOL
                   for a, b in zip(cur_geo, s['geo'])):
                return 'moved', d0
        return 'changed', None

    # ------------------------------------------------------------------ emission
    def emit_tree(self, tree, scope_transform):
        items = []
        for st in tree:
            if st['kind'] == 'foreach' and st.get('iters') is not None:
                leaves = [leaf for leaf, _ in iter_leaves([st])]
                if all(self.decisions.get(l['id'], ('verbatim',))[0] == 'verbatim' for l in leaves):
                    items.append(dict(id=st['id'], text=st['lead'] + st['code'], leaves=[l['id'] for l in leaves]))
                else:
                    parts = [st['lead']]
                    indent = re.search(r'[ \t]*$', st['lead']).group(0)
                    first = True
                    st_tf = list(scope_transform)
                    for l in leaves:
                        if l['kind'] == 'scope_begin':
                            st_tf.append(l['code'])
                        elif l['kind'] == 'scope_end' and st_tf:
                            st_tf.pop()
                        t = self.emit_leaf(l, st_tf)
                        if t is None:
                            continue
                        if '%' in l['lead']:
                            parts.append(('' if first else '\n') + l['lead'].strip('\n') + '\n' + indent + t)
                        else:
                            parts.append(('' if first else '\n' + indent) + t)
                        first = False
                    items.append(dict(id=st['id'], text=''.join(parts), leaves=[l['id'] for l in leaves]))
                continue
            if st['kind'] == 'scope_begin':
                scope_transform = scope_transform + [st['code']]
            elif st['kind'] == 'scope_end' and scope_transform:
                scope_transform = scope_transform[:-1]
            t = self.emit_leaf(st, scope_transform)
            if t is None:
                items.append(dict(id=st['id'], text=self.lead_comments(st['lead']), leaves=[st['id']]))
            else:
                items.append(dict(id=st['id'], text=st['lead'] + t, leaves=[st['id']]))
        return items

    def lead_comments(self, lead):
        # when a statement is deleted keep its comments (they may describe neighbours)
        return lead if '%' in lead else ''

    def emit_leaf(self, st, scope_transform):
        dec = self.decisions.get(st['id'])
        if dec is None:
            return st['code']  # non-visual statement
        kind, delta = dec
        if kind == 'verbatim':
            return st['code']
        if kind == 'shift':
            dx = delta[0] / self.data['k']
            dy = -delta[1] / self.data['k']
            return '\\begin{scope}[shift={(%spt,%spt)}]%s\\end{scope}' % (tnum(dx), tnum(dy), st['code'])
        # regenerate from cells
        cells = self.leaf_cells.get(st['id'], [])
        if not cells:
            return None
        lines = []
        for c, status, delta in cells:
            lines.append(self.regen_cell(c, status, st))
        txt = '\n'.join(l for l in lines if l)
        if any(re.search(r'(shift|scale|rotate|cm|x=|y=)', t) for t in scope_transform):
            txt = '\\begin{scope}[reset cm]\n' + txt + '\n\\end{scope}'
        return txt

    def reorder(self, items, order_index):
        """Follow z-order changes made in draw.io (bring to front / send to back)."""
        export_order = list(self.data['snap'].keys())
        present = [cid for cid in export_order if cid in order_index]
        if [cid for cid in sorted(present, key=lambda c: order_index[c])] == present:
            return items  # relative order unchanged
        rank = {}
        for it in items:
            rs = [order_index[c['id']] for l in it['leaves'] for c, _, _ in self.leaf_cells.get(l, [])]
            if rs:
                rank[it['id']] = min(rs)
        if any(it.get('scope') for it in items) or any(
                self.tree_kind.get(it['id']) in ('scope_begin', 'scope_end') for it in items):
            self.notes.append('z-order change ignored: picture uses scopes/layers (reorder manually)')
            return items
        seq, pend = [], []
        for it in items:
            if it['id'] in rank:
                seq.append((rank[it['id']], pend + [it]))
                pend = []
            else:
                pend.append(it)
        seq.sort(key=lambda x: x[0])
        res = [x for _, grp in seq for x in grp] + pend
        # never move a statement before the definition of a node it references
        defined_at = {}
        for i, it in enumerate(res):
            for m in re.finditer(r'\(([A-Za-z][\w@-]*)\)\s*(?:at|\{|$)|\\coordinate\s*\(([A-Za-z][\w@-]*)\)|node\s*(?:\[[^\]]*\])?\s*\(([A-Za-z][\w@-]*)\)', it['text']):
                nm = m.group(1) or m.group(2) or m.group(3)
                defined_at.setdefault(nm, i)
        for i, it in enumerate(res):
            for nm in re.findall(r'\(\s*([A-Za-z][\w@-]*)\s*(?:\.[^)]*)?\)', it['text']):
                if nm in defined_at and defined_at[nm] > i:
                    self.notes.append('z-order change ignored: it would reference node (%s) before it is defined' % nm)
                    return items
        self.notes.append('z-order changed in draw.io: statements reordered')
        return res

    # ------------------------------------------------------------------ regeneration of one cell
    def style_overrides(self, c, s, prim):
        new, old = style_dict(c['style']), style_dict(s['style'])
        ov = []

        def changed(key):
            return new.get(key) != old.get(key)
        if changed('strokeColor'):
            v = new.get('strokeColor')
            ov.append('draw=none' if v in (None, 'none') else 'draw=' + rgb_tikz(v))
        if changed('fillColor') and c['vertex']:
            v = new.get('fillColor')
            ov.append('fill=none' if v in (None, 'none') else 'fill=' + rgb_tikz(v))
        if changed('strokeWidth'):
            ov.append('line width=%spt' % tnum(float(new.get('strokeWidth', 1)) / self.data['k']))
        if changed('dashed') or changed('dashPattern'):
            if new.get('dashed') == '1':
                pat = (new.get('dashPattern') or '3 3').split()
                fix = new.get('fixDash') == '1'
                sw = float(new.get('strokeWidth', 1))
                vals = [float(x) * (1 if fix else sw) / self.data['k'] for x in pat]
                segs = ' '.join(('on %spt' if i % 2 == 0 else 'off %spt') % tnum(v) for i, v in enumerate(vals))
                ov.append('dash pattern=' + segs)
            else:
                ov.append('solid')
        if changed('opacity'):
            ov.append('opacity=%s' % tnum(float(new.get('opacity', 100)) / 100))
        if changed('fillOpacity'):
            ov.append('fill opacity=%s' % tnum(float(new.get('fillOpacity', 100)) / 100))
        if changed('strokeOpacity'):
            ov.append('draw opacity=%s' % tnum(float(new.get('strokeOpacity', 100)) / 100))
        if changed('arcSize') or changed('rounded'):
            if new.get('rounded') == '1':
                r = float(new.get('arcSize', 20)) / 2 / self.data['k']
                ov.append('rounded corners=%spt' % tnum(r))
            else:
                ov.append('sharp corners')
        if c['edge'] and any(changed(k) for k in ('startArrow', 'endArrow', 'startSize', 'endSize', 'startFill', 'endFill')):
            ov.append('arrows={%s-%s}' % (self.tikz_tip(new, 'start'), self.tikz_tip(new, 'end')))
        if changed('fontColor'):
            ov.append('text=' + rgb_tikz(new['fontColor']))
        if changed('fontSize'):
            sz = float(new['fontSize']) / self.data['k']
            ov.append('font=\\fontsize{%s}{%s}\\selectfont' % (tnum(sz), tnum(sz * 1.2)))
        return ov

    def tikz_tip(self, st, which):
        a = st.get(which + 'Arrow', 'none' if which == 'start' else 'classic')
        if a in (None, 'none', ''):
            return ''
        size = float(st.get(which + 'Size', 6)) / self.data['k']
        nm = {'classic': 'Stealth', 'classicThin': 'Stealth', 'block': 'Triangle', 'blockThin': 'Triangle',
              'open': 'To', 'openThin': 'To', 'oval': 'Circle', 'diamond': 'Diamond', 'diamondThin': 'Diamond'}.get(a, 'Stealth')
        fill = st.get(which + 'Fill', '1')
        o = 'length=%spt' % tnum(size)
        if fill == '0' and nm in ('Stealth', 'Triangle', 'Circle', 'Diamond'):
            o += ',open'
        return '%s[%s]' % (nm, o)

    def regen_cell(self, c, status, st):
        d = self.data
        prim = d['prims'][c['id']]
        s = d['snap'][c['id']]
        parsed = parse_path_stmt(st['code']) if st['kind'] == 'path' else dict(cmd='draw', opts=[], nodes=[])
        if prim['type'] == 'node':
            return self.regen_node(c, status, prim, s, parsed)
        return self.regen_path(c, status, prim, s, parsed)

    @staticmethod
    def rect_geometry(cl, x1, y1, x2, y2):
        """Emit a rectangle starting at the same corner / winding as the original (dash phase!)."""
        ax, ay = cl.get('ax', True), cl.get('ay', True)
        a = (x1 if ax else x2, y1 if ay else y2)
        b = (x2 if ax else x1, y2 if ay else y1)
        if cl.get('re', True) or cl.get('vfirst', True):
            # pgf 'rectangle': (a) -> (a.x,b.y) -> (b) -> (b.x,a.y) when rounded; plain uses PDF re
            return '(%spt,%spt) rectangle (%spt,%spt)' % (tnum(a[0]), tnum(a[1]), tnum(b[0]), tnum(b[1]))
        return '(%spt,%spt) -- (%spt,%spt) -- (%spt,%spt) -- (%spt,%spt) -- cycle' % (
            tnum(a[0]), tnum(a[1]), tnum(b[0]), tnum(a[1]), tnum(b[0]), tnum(b[1]), tnum(a[0]), tnum(b[1]))

    def raw_geometry(self, cl):
        t = cl['type']
        if t == 'rect':
            return self.rect_geometry(cl, cl['x1'], cl['y1'], cl['x2'], cl['y2'])
        if t == 'ellipse':
            return '(%spt,%spt) ellipse [x radius=%spt, y radius=%spt]' % (tnum(cl['cx']), tnum(cl['cy']), tnum(cl['rx']), tnum(cl['ry']))
        if t == 'poly':
            s = ' -- '.join('(%spt,%spt)' % (tnum(p[0]), tnum(p[1])) for p in cl['pts'])
            return s + (' -- cycle' if cl['closed'] else '')
        return self.segs_geometry(cl['sub'], lambda p: p)

    def segs_geometry(self, segs, f):
        out = []
        for sgm in segs:
            if sgm[0] == 'M':
                p = f(sgm[1])
                out.append('(%spt,%spt)' % (tnum(p[0]), tnum(p[1])))
            elif sgm[0] == 'L':
                p = f(sgm[1])
                out.append('-- (%spt,%spt)' % (tnum(p[0]), tnum(p[1])))
            elif sgm[0] == 'C':
                a, b, cc = f(sgm[1]), f(sgm[2]), f(sgm[3])
                out.append('.. controls (%spt,%spt) and (%spt,%spt) .. (%spt,%spt)' % tuple(
                    tnum(v) for v in (a[0], a[1], b[0], b[1], cc[0], cc[1])))
            elif sgm[0] == 'Z':
                out.append('-- cycle')
            elif sgm[0] == 'R':
                (x, y), (w, h) = sgm[1], sgm[2]
                p, q = f((x, y)), f((x + w, y + h))
                out.append('(%spt,%spt) rectangle (%spt,%spt)' % (tnum(p[0]), tnum(p[1]), tnum(q[0]), tnum(q[1])))
        return ' '.join(out)

    def regen_path(self, c, status, prim, s, parsed):
        cmd = parsed['cmd'] if parsed['cmd'] in ('draw', 'fill', 'filldraw', 'path', 'shade', 'shadedraw', 'pattern') else 'draw'
        opts = [o for o in parsed['opts']]
        cl = prim['cls']
        if status == 'same':
            o = ('[%s]' % ','.join(opts)) if opts else ''
            return '\\%s%s %s;' % (cmd, o, self.raw_geometry(cl))
        g = cell_geom(c, self.byid)
        ov = self.style_overrides(c, s, prim)
        if c['vertex'] and cl['type'] in ('rect', 'ellipse') or (c['vertex'] and 'stencil' not in c['style'] and cl['type'] != 'generic'):
            x1, x2 = self.ptx(g['x']), self.ptx(g['x'] + g['w'])
            y2, y1 = self.pty(g['y']), self.pty(g['y'] + g['h'])
            sd = style_dict(c['style'])
            rot = float(sd.get('rotation', 0) or 0)
            if 'ellipse' in sd or cl['type'] == 'ellipse':
                geom = '(%spt,%spt) ellipse [x radius=%spt, y radius=%spt]' % (
                    tnum((x1 + x2) / 2), tnum((y1 + y2) / 2), tnum((x2 - x1) / 2), tnum((y2 - y1) / 2))
            else:
                geom = self.rect_geometry(cl if cl['type'] == 'rect' else {}, x1, y1, x2, y2)
            if rot:
                ov.append('rotate around={%s:(%spt,%spt)}' % (tnum(-rot), tnum((x1 + x2) / 2), tnum((y1 + y2) / 2)))
        elif c['vertex']:
            # stencil / generic: map old bbox -> new bbox
            bx1, by1, bx2, by2 = prim['bbox']
            nx1, nx2 = self.ptx(g['x']), self.ptx(g['x'] + g['w'])
            ny2, ny1 = self.pty(g['y']), self.pty(g['y'] + g['h'])
            sx = (nx2 - nx1) / (bx2 - bx1) if bx2 > bx1 else 1
            sy = (ny2 - ny1) / (by2 - by1) if by2 > by1 else 1

            def f(p):
                return (nx1 + (p[0] - bx1) * sx, ny1 + (p[1] - by1) * sy)
            geom = self.segs_geometry(cl['sub'], f)
            sd = style_dict(c['style'])
            rot = float(sd.get('rotation', 0) or 0)
            if rot:
                ov.append('rotate around={%s:(%spt,%spt)}' % (tnum(-rot), tnum((nx1 + nx2) / 2), tnum((ny1 + ny2) / 2)))
        else:
            # draw.io shows the visible (shortened) ends; undo the shortening so the original
            # 'shorten <' / 'shorten >' options reproduce exactly what draw.io displays.
            pts = [[self.ptx(p[0]), self.pty(p[1])] for p in g['pts']]
            pts = Exporter.shorten(None, pts, -prim.get('sh_start', 0), -prim.get('sh_end', 0))
            geom = ' -- '.join('(%spt,%spt)' % (tnum(p[0]), tnum(p[1])) for p in pts)
        allopts = opts + ov
        o = ('[%s]' % ','.join(allopts)) if allopts else ''
        return '\\%s%s %s;' % (cmd, o, geom)

    def regen_node(self, c, status, prim, s, parsed):
        spec = prim.get('spec') or dict(kind='node', opts=[], name=None, text='')
        nopts = []
        for o in spec.get('opts', []):
            nopts += strip_node_pos(o)
        # inherit text-relevant options of the enclosing path
        inh = []
        if parsed['cmd'] not in ('node', 'coordinate'):
            styles = self.data.get('styles', {})
            for o in parsed['opts']:
                for k, v in expand_opts(o, styles):
                    if k in ('font', 'node font', 'text', 'color', 'align', 'text width', 'inner sep', 'opacity', 'text opacity'):
                        inh.append(k if v is None else '%s=%s' % (k, v))
        ang = prim.get('angle', 0) or 0
        cx, cy = prim['center']
        tex = prim.get('tex') or ''
        ov = []
        if status != 'same':
            g = cell_geom(c, self.byid)
            cx = self.ptx(g['x'] + g['w'] / 2)
            cy = self.pty(g['y'] + g['h'] / 2)
            sd_new, sd_old = style_dict(c['style']), style_dict(s['style'])
            r_new = float(sd_new.get('rotation', 0) or 0)
            r_old = float(sd_old.get('rotation', 0) or 0)
            ang = ang - (r_new - r_old)
            if (c['value'] or '') != (s['value'] or ''):
                tex = HtmlToTex.convert(c['value'])
            ov = self.style_overrides(c, s, prim)
            if abs(g['w'] - s['geo'][2]) > 0.02 or abs(g['h'] - s['geo'][3]) > 0.02:
                if prim['shape'] != 'coordinate':
                    ov.append('minimum width=%spt' % tnum(g['w'] / self.data['k']))
                    ov.append('minimum height=%spt' % tnum(g['h'] / self.data['k']))
                    ov.append('inner sep=0pt')
        allopts = inh + nopts + ov + ['anchor=center']
        if abs(ang) > 1e-4:
            allopts.append('rotate=%s' % tnum(ang))
        name = prim.get('name') or ''
        nm = '' if (not name or name.startswith('td@n')) else ' (%s)' % name
        return '\\node[%s]%s at (%spt,%spt) {%s};' % (','.join(allopts), nm, tnum(cx), tnum(cy), tex)

    # ------------------------------------------------------------------ cells added in draw.io
    def emit_new_cells(self, new_cells, draw_cells):
        res = {}
        if not new_cells:
            return res
        prims = self.data['prims']
        # map original stmt id -> top statement id
        leaf_to_top = {}
        for leaf, top in iter_leaves(self.data['tree']):
            leaf_to_top[leaf['id']] = top['id']
        for pos, c in new_cells:
            anchor = None
            for q in range(pos - 1, -1, -1):
                pc = draw_cells[q]
                if pc['id'] in prims:
                    anchor = leaf_to_top.get(prims[pc['id']]['stmt'])
                    break
            t = self.generic_cell(c)
            if t:
                res.setdefault(anchor, []).append('\n' + t)
        return res

    def generic_cell(self, c, k=None, P=None):
        k = k or self.data['k']
        P = P or self.P
        sd = style_dict(c['style'])
        g = cell_geom(c, self.byid)
        opts = []

        def col(key, tikzkey, default=None):
            v = sd.get(key, default)
            if v and v != 'none' and v.startswith('#'):
                opts.append('%s=%s' % (tikzkey, rgb_tikz(v)))
                return True
            return False
        sw = float(sd.get('strokeWidth', 1))
        if c['edge']:
            col('strokeColor', 'draw', '#000000')
            if not any(o.startswith('draw=') for o in opts) and sd.get('strokeColor') != 'none':
                opts.append('draw=black')
            opts.append('line width=%spt' % tnum(sw / k))
            a = '%s-%s' % (self.tikz_tip(sd, 'start') if self.data else '', self.tikz_tip(sd, 'end') if self.data else '')
            if a != '-':
                opts.append('arrows={%s}' % a)
            if sd.get('dashed') == '1':
                opts.append('dashed')
            if sd.get('rounded') == '1':
                opts.append('rounded corners=%spt' % tnum(float(sd.get('arcSize', 20)) / 2 / k))
            geom = ' -- '.join(P(*p) for p in g['pts'])
            lab = ''
            if c['value']:
                lab = ' node[midway,fill=white,inner sep=1pt] {%s}' % HtmlToTex.convert(c['value'])
            if len(g['pts']) >= 2:
                first, rest = geom.split(' -- ', 1)
                geom = first + ' --' + lab + ' ' + rest if lab else geom
            return '\\path[%s] %s;' % (','.join(opts), geom)
        # vertex
        x1, y2 = g['x'], g['y']
        cx, cy = g['x'] + g['w'] / 2, g['y'] + g['h'] / 2
        is_text = 'text' in sd or (sd.get('strokeColor') == 'none' and sd.get('fillColor') in (None, 'none'))
        if not is_text:
            if sd.get('strokeColor') != 'none':
                if not col('strokeColor', 'draw'):
                    opts.append('draw')
                opts.append('line width=%spt' % tnum(sw / k))
            if sd.get('fillColor', '#FFFFFF') != 'none':
                if not col('fillColor', 'fill', '#FFFFFF'):
                    opts.append('fill=white')
            if 'ellipse' in sd:
                # ellipse outline as a path (no extra library), label as a plain node on top
                eo = [o for o in opts]
                if sd.get('dashed') == '1':
                    eo.append('dashed')
                cmd = '\\path[%s] %s ellipse [x radius=%spt, y radius=%spt];' % (
                    ','.join(eo), P(cx, cy), tnum(g['w'] / 2 / k), tnum(g['h'] / 2 / k))
                if not c['value']:
                    return cmd
                c2 = dict(c, style=c['style'] + 'text;')
                return cmd + '\n' + self.generic_cell(c2, k, P)
            if sd.get('rounded') == '1':
                if sd.get('absoluteArcSize') == '1':
                    r = float(sd.get('arcSize', 20)) / 2 / k
                else:
                    r = min(g['w'], g['h']) * float(sd.get('arcSize', 20)) / 100 / k
                opts.append('rounded corners=%spt' % tnum(r))
            if sd.get('dashed') == '1':
                opts.append('dashed')
            opts += ['minimum width=%spt' % tnum(g['w'] / k), 'minimum height=%spt' % tnum(g['h'] / k), 'inner sep=0pt']
        else:
            opts.append('inner sep=0pt')
        if c['value']:
            fs = float(sd.get('fontSize', 11)) / k
            opts.append('font=\\fontsize{%s}{%s}\\selectfont' % (tnum(fs), tnum(fs * 1.2)))
            col('fontColor', 'text')
            st = int(sd.get('fontStyle', 0) or 0)
            if st & 1:
                opts[-1] += '\\bfseries'
            if st & 2:
                opts[-1 if not col else -1] += ''
            opts.append('align=%s' % sd.get('align', 'center'))
        rot = float(sd.get('rotation', 0) or 0)
        if rot:
            opts.append('rotate=%s' % tnum(-rot))
        return '\\node[%s] at %s {%s};' % (','.join(opts), P(cx, cy), HtmlToTex.convert(c['value']))

    def generic_picture(self):
        """Plain draw.io diagram (not produced by tikz2drawio): convert every cell generically."""
        k = 1.0 / PT_PER_BP  # 1px = 1bp

        def P(X, Y):
            return '(%spt,%spt)' % (tnum(X / k), tnum(-Y / k))
        self.data = None
        lines = ['\\begin{tikzpicture}']
        for c in self.cells:
            if c['id'] in ('0', '1') or not (c['vertex'] or c['edge']):
                continue
            if c['vertex'] and any(cc['parent'] == c['id'] for cc in self.cells) and 'group' in c['style']:
                continue
            lines.append(self.generic_cell(c, k=k, P=P))
        lines.append('\\end{tikzpicture}\n')
        return '\n'.join(lines)


# ============================================================================ verification

def render_equal(pdf_a, pdf_b, dpi=150):
    try:
        import numpy as np
        from PIL import Image
    except ImportError:
        return True
    tmp = tempfile.mkdtemp(prefix='tdeq_')
    try:
        ims = []
        for nm, p in (('a', pdf_a), ('b', pdf_b)):
            subprocess.run(['pdftoppm', '-r', str(dpi), '-png', '-gray', '-f', '1', '-l', '1', '-singlefile', p,
                            os.path.join(tmp, nm)], check=True)
            ims.append(np.asarray(Image.open(os.path.join(tmp, nm + '.png')).convert('L'), dtype=np.int16))
        return ims[0].shape == ims[1].shape and int(np.abs(ims[0] - ims[1]).max()) == 0
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


def pdf_identity(pdf_a, pdf_b, dpi=600):
    a, b = open(pdf_a, 'rb').read(), open(pdf_b, 'rb').read()

    def norm(x):
        x = re.sub(rb'/ID\s*\[<[0-9A-Fa-f]+>\s*<[0-9A-Fa-f]+>\]', b'', x)
        x = re.sub(rb'/(CreationDate|ModDate)\s*\([^)]*\)', b'', x)
        return x
    res = dict(bytes_identical=(a == b), normalized_identical=(norm(a) == norm(b)))
    try:
        import numpy as np
        from PIL import Image
        tmp = tempfile.mkdtemp(prefix='tdcmp_')
        for nm, p in (('a', pdf_a), ('b', pdf_b)):
            subprocess.run(['pdftoppm', '-r', str(dpi), '-png', '-gray', p, os.path.join(tmp, nm)], check=True)
        fa = sorted(f for f in os.listdir(tmp) if f.startswith('a'))
        fb = sorted(f for f in os.listdir(tmp) if f.startswith('b'))
        diff = 0
        total = 0
        maxd = 0
        for x, y in zip(fa, fb):
            A = np.asarray(Image.open(os.path.join(tmp, x)), dtype=np.int16)
            B = np.asarray(Image.open(os.path.join(tmp, y)), dtype=np.int16)
            if A.shape != B.shape:
                diff = -1
                break
            D = np.abs(A - B)
            diff += int((D > 0).sum())
            maxd = max(maxd, int(D.max()))
            total += A.size
        res.update(pixel_diff=diff, pixel_total=total, max_delta=maxd, pages=(len(fa), len(fb)), dpi=dpi)
        shutil.rmtree(tmp, ignore_errors=True)
    except ImportError:
        pass
    return res


def compile_fragment(texpath, outdir, jobname, main=None, preamble=None):
    src = open(texpath, encoding='utf-8').read()
    pre, basedir, standalone = get_preamble(src, texpath, main, preamble)
    doc = build_doc(src, pre, standalone, '\\pdfinfoomitdate=1 \\pdftrailerid{}\n')
    return run_latex(doc, outdir, jobname, [os.path.dirname(os.path.abspath(texpath)), basedir])


# ============================================================================ rendering (visual check)

def _find_chrome():
    import glob
    for nm in ('chromium', 'google-chrome', 'chromium-browser', 'chrome'):
        if shutil.which(nm):
            return shutil.which(nm)
    c = sorted(glob.glob(os.path.expanduser('~/.cache/ms-playwright/chromium-*/chrome-linux/chrome')))
    return c[-1] if c else None


def _decode_stencil(b64):
    raw = zlib.decompress(base64.b64decode(b64), -15)
    return urllib.parse.unquote(raw.decode())


def preview_svg(path, page=0):
    """Approximate draw.io rendering (same style semantics as draw.io: absolute arc sizes,
    fixDash, rotation, floating edges, stencil(...) shapes, HTML labels).  MathJax is not
    available offline, so math is shown as plain italic text."""
    cells = load_drawio(path, page)
    byid = {c['id']: c for c in cells}
    W = H = 0
    out = []

    def col(v, default):
        if v is None:
            return default
        return 'none' if v == 'none' else v
    defs = []
    for c in cells:
        if c['id'] in ('0', '1') or not (c['vertex'] or c['edge']):
            continue
        sd = style_dict(c['style'])
        g = cell_geom(c, byid)
        stroke = col(sd.get('strokeColor'), '#000000')
        sw = float(sd.get('strokeWidth', 1))
        dash = ''
        if sd.get('dashed') == '1':
            pat = (sd.get('dashPattern') or '3 3').split()
            f = 1 if sd.get('fixDash') == '1' else sw
            dash = ' stroke-dasharray="%s"' % ' '.join(fnum(float(x) * f) for x in pat)
        sop = ' stroke-opacity="%s"' % (float(sd['strokeOpacity']) / 100) if 'strokeOpacity' in sd else ''
        fop = ' fill-opacity="%s"' % (float(sd['fillOpacity']) / 100) if 'fillOpacity' in sd else ''
        if c['edge']:
            pts = g['pts']
            if len(pts) < 2:
                continue
            for p in pts:
                W, H = max(W, p[0]), max(H, p[1])
            d = 'M' + ' L'.join('%s %s' % (fnum(p[0]), fnum(p[1])) for p in pts)
            out.append('<path d="%s" fill="none" stroke="%s" stroke-width="%s"%s%s stroke-linejoin="round"/>' % (d, stroke, sw, dash, sop))
            for which, (tip, prev) in (('end', (pts[-1], pts[-2])), ('start', (pts[0], pts[1]))):
                a = sd.get(which + 'Arrow', 'classic' if which == 'end' else 'none')
                if a in ('none', None, ''):
                    continue
                L = float(sd.get(which + 'Size', 6))
                dx, dy = tip[0] - prev[0], tip[1] - prev[1]
                n = math.hypot(dx, dy) or 1
                ux, uy = dx / n, dy / n
                wv = L * 0.45
                bx, by = tip[0] - ux * L, tip[1] - uy * L
                p1 = (bx - uy * wv, by + ux * wv)
                p2 = (bx + uy * wv, by - ux * wv)
                if a.startswith('classic'):
                    nb = (tip[0] - ux * L * 0.7, tip[1] - uy * L * 0.7)
                    poly = [tip, p1, nb, p2]
                else:
                    poly = [tip, p1, p2]
                fill = stroke if sd.get(which + 'Fill', '1') != '0' else 'white'
                out.append('<path d="M%s Z" fill="%s" stroke="%s" stroke-width="%s"/>' % (
                    ' L'.join('%s %s' % (fnum(p[0]), fnum(p[1])) for p in poly), fill, stroke, sw * 0.5))
            continue
        x, y, w, h = g['x'], g['y'], g['w'], g['h']
        W, H = max(W, x + w), max(H, y + h)
        rot = float(sd.get('rotation', 0) or 0)
        tr = ' transform="rotate(%s %s %s)"' % (fnum(rot), fnum(x + w / 2), fnum(y + h / 2)) if rot else ''
        fill = col(sd.get('fillColor'), '#FFFFFF')
        if 'text' in sd:
            fill, stroke = 'none', 'none'
        common = 'fill="%s" stroke="%s" stroke-width="%s"%s%s%s%s' % (fill, stroke, sw, dash, sop, fop, tr)
        shape = sd.get('shape', '')
        if shape.startswith('stencil('):
            xml = _decode_stencil(shape[8:-1])
            st = ET.fromstring(xml)
            sx, sy = w / float(st.get('w')), h / float(st.get('h'))
            dparts = []
            for el in st.iter():
                if el.tag == 'move':
                    dparts.append('M%s %s' % (x + float(el.get('x')) * sx, y + float(el.get('y')) * sy))
                elif el.tag == 'line':
                    dparts.append('L%s %s' % (x + float(el.get('x')) * sx, y + float(el.get('y')) * sy))
                elif el.tag == 'curve':
                    dparts.append('C%s %s %s %s %s %s' % tuple(
                        (x + float(el.get(k)) * sx) if k[0] == 'x' else (y + float(el.get(k)) * sy)
                        for k in ('x1', 'y1', 'x2', 'y2', 'x3', 'y3')))
                elif el.tag == 'close':
                    dparts.append('Z')
            filled = st.find('.//fill') is not None or st.find('.//fillstroke') is not None
            stroked = st.find('.//stroke') is not None or st.find('.//fillstroke') is not None
            out.append('<path d="%s" fill="%s" stroke="%s" stroke-width="%s"%s%s%s/>' % (
                ' '.join(dparts), fill if filled else 'none', stroke if stroked else 'none', sw, dash, fop, tr))
        elif 'ellipse' in sd:
            out.append('<ellipse cx="%s" cy="%s" rx="%s" ry="%s" %s/>' % (x + w / 2, y + h / 2, w / 2, h / 2, common))
        elif not ('text' in sd):
            r = 0
            if sd.get('rounded') == '1':
                arc = float(sd.get('arcSize', 20 if sd.get('absoluteArcSize') == '1' else 15))
                r = min(w / 2, h / 2, arc / 2) if sd.get('absoluteArcSize') == '1' else min(w, h) * arc / 100
            out.append('<rect x="%s" y="%s" width="%s" height="%s" rx="%s" %s/>' % (x, y, w, h, r, common))
        if c['value']:
            val = re.sub(r'\\\((.*?)\\\)', lambda m: '<i>' + m.group(1) + '</i>', c['value'])
            fs = sd.get('fontSize', '11')
            fst = int(sd.get('fontStyle', 0) or 0)
            css = ('display:flex;align-items:center;justify-content:%s;text-align:%s;width:%spx;height:%spx;'
                   'font-family:\'%s\';font-size:%spx;color:%s;white-space:nowrap;line-height:1.2;%s%s') % (
                {'left': 'flex-start', 'right': 'flex-end'}.get(sd.get('align'), 'center'), sd.get('align', 'center'),
                fnum(w), fnum(h), sd.get('fontFamily', 'Helvetica'), fs, sd.get('fontColor', '#000'),
                'font-weight:bold;' if fst & 1 else '', 'font-style:italic;' if fst & 2 else '')
            out.append('<foreignObject x="%s" y="%s" width="%s" height="%s" overflow="visible"%s>'
                       '<div xmlns="http://www.w3.org/1999/xhtml" style="%s"><div>%s</div></div></foreignObject>' % (
                           fnum(x), fnum(y), fnum(w), fnum(h), tr, css, val))
    W, H = int(W + 20), int(H + 20)
    svg = ('<svg xmlns="http://www.w3.org/2000/svg" width="%d" height="%d" viewBox="0 0 %d %d">'
           '<rect width="100%%" height="100%%" fill="white"/>%s</svg>' % (W, H, W, H, ''.join(out)))
    return svg, W, H


def render_drawio(path, out_png, viewer=None, zoom=1.0):
    svg, W, H = preview_svg(path)
    tmp = tempfile.mkdtemp(prefix='tdrender_')
    page = os.path.join(tmp, 'page.html')
    open(page, 'w', encoding='utf-8').write(
        '<!doctype html><html><head><meta charset="utf-8"><style>body{margin:0}</style></head><body>%s</body></html>' % svg)
    if out_png.endswith('.svg'):
        open(out_png, 'w', encoding='utf-8').write(svg)
        return out_png
    chrome = _find_chrome()
    if not chrome:
        raise RuntimeError('no chromium found; write .svg instead')
    subprocess.run([chrome, '--headless=new', '--no-sandbox', '--disable-gpu', '--hide-scrollbars',
                    '--force-device-scale-factor=%s' % zoom, '--window-size=%d,%d' % (W, H + 200),
                    '--screenshot=%s' % os.path.abspath(out_png), 'file://' + page], check=True,
                   stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=120)
    try:
        from PIL import Image
        im = Image.open(out_png)
        im.crop((0, 0, min(im.size[0], int(W * zoom)), min(im.size[1], int(H * zoom)))).save(out_png)
    except ImportError:
        pass
    shutil.rmtree(tmp, ignore_errors=True)
    return out_png


# ============================================================================ CLI

def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest='cmd', required=True)
    a = sub.add_parser('tikz2drawio')
    a.add_argument('tex')
    a.add_argument('out')
    a.add_argument('--main')
    a.add_argument('--preamble')
    a.add_argument('--aux')
    a.add_argument('--scale', type=float, default=2.0)
    a.add_argument('--keep', help='keep probe build directory here')
    b = sub.add_parser('drawio2tikz')
    b.add_argument('drawio')
    b.add_argument('out')
    b.add_argument('--regen-all', action='store_true', help='regenerate every statement from draw.io geometry (fidelity test)')
    b.add_argument('--page', type=int, default=0)
    c = sub.add_parser('verify')
    c.add_argument('a')
    c.add_argument('b')
    c.add_argument('--main')
    c.add_argument('--preamble')
    c.add_argument('--dpi', type=int, default=600)
    c.add_argument('--keep')
    r = sub.add_parser('render')
    r.add_argument('drawio')
    r.add_argument('out')
    r.add_argument('--zoom', type=float, default=1.0)
    args = ap.parse_args(argv)
    if args.cmd == 'tikz2drawio':
        ex = Exporter(args.tex, main=args.main, preamble=args.preamble, scale=args.scale, aux=args.aux, keep=args.keep)
        n = ex.write(args.out)
        print('wrote %s: %d editable cells from %d statements' % (args.out, n, len(ex.tree)))
    elif args.cmd == 'drawio2tikz':
        im = Importer(args.drawio, regen_all=args.regen_all, page=args.page)
        txt = im.run()
        open(args.out, 'w', encoding='utf-8').write(txt)
        if im.data is not None:
            dec = im.decisions
            cnt = {}
            for v in dec.values():
                cnt[v[0]] = cnt.get(v[0], 0) + 1
            print('wrote %s: statements %s' % (args.out, ', '.join('%s=%d' % kv for kv in sorted(cnt.items()))))
            for sid, (kind, _) in sorted(dec.items()):
                if kind != 'verbatim':
                    print('  %s: %s' % (sid, kind))
        else:
            print('wrote %s (generic conversion: drawio file was not produced by tikz2drawio)' % args.out)
        for n_ in im.notes:
            print('note:', n_)
    elif args.cmd == 'verify':
        work = args.keep or tempfile.mkdtemp(prefix='tdverify_')
        pa = compile_fragment(args.a, os.path.join(work, 'a'), 'cmp', args.main, args.preamble)
        pb = compile_fragment(args.b, os.path.join(work, 'b'), 'cmp', args.main, args.preamble)
        res = pdf_identity(pa, pb, args.dpi)
        print(json.dumps(res, indent=1))
        ok = res['normalized_identical'] or res.get('pixel_diff') == 0
        print('IDENTICAL' if res['normalized_identical'] else ('PIXEL-IDENTICAL' if ok else 'DIFFERENT'))
        if not args.keep:
            shutil.rmtree(work, ignore_errors=True)
        return 0 if ok else 1
    elif args.cmd == 'render':
        render_drawio(args.drawio, args.out, zoom=args.zoom)
        print('wrote', args.out)
    return 0


if __name__ == '__main__':
    sys.exit(main())
