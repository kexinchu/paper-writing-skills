# Paper writing skills

Claude Code skills for writing and revising systems and database papers (VLDB, SIGMOD, OSDI, SOSP, EuroSys, NSDI, ATC, MLSys), plus two skills for editing TikZ figures in draw.io.

| Skill | Use for |
|---|---|
| `academic-writing` | Minimum necessary revisions, independent Writer–Reviewer iteration, six-dimensional quality gate (each applicable score >=8), mandatory insight/argument/lexical checks, evidence-bounded research storyline and independent reader reconstruction, bilingual sentence-level plans, claim-evidence and correctness audits, LaTeX safety, revision stability. Shared workflow and standing rules: `skills/academic-writing/references/shared-workflow.md` |
| `systems-paper-abstract` | Abstract and the problem paragraph of the introduction |
| `systems-paper-intro` | Rest of the introduction: prior work, observations, design paragraph, contributions |
| `systems-paper-analysis` | Background, measurement study, observations, problem statement and challenges |
| `systems-paper-design` | Design overview, mechanisms, equations, terminology, architecture figures |
| `systems-paper-evaluation` | Evaluation section and its appendix: setups, ablations, tables, consistency of numbers |
| `systems-paper-security` | Threat model, security analysis, attack evaluation, how guarantees are stated |
| `acl-paper-writing` | ACL-family papers (ARR): storyline, question chains, readability, novelty, page budget, result headings, abstract, limitations; based on the ARR rules, two ACL 2026 best papers read in detail, and counts over 30 award-winning papers |
| `tikz2drawio` | Convert a TikZ figure into an editable draw.io diagram that converts back to identical TikZ |
| `drawio2tikz` | Convert an edited draw.io diagram back into TikZ, regenerating only the changed statements |

Each section skill handles its own section and defers sentence-level wording to `academic-writing`. The two figure skills share `scripts/tikzdrawio.py` (Python 3).

## Install (Claude Code)

```bash
git clone git@github.com:kexinchu/paper-writing-skills.git
cd paper-writing-skills
./install.sh            # symlinks skills/* into ~/.claude/skills
```

Optionally append `CLAUDE.writing.md` to `~/.claude/CLAUDE.md`; it routes each paper section to its skill and states the global writing rules.

## Other tools and models

Each skill is plain Markdown: `SKILL.md` plus `references/` and `examples.md`. For a tool without skill support, give the model `SKILL.md` of the section you are working on together with `skills/academic-writing/references/shared-workflow.md`, and load other reference files when `SKILL.md` points to them.

## Keeping copies in sync

- Installed with `install.sh`: edits go straight into the repo; commit and push them.
- Installed by copying: run `./sync-from-local.sh`, then commit.
