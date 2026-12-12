# skills

The agent skills I use across projects. Each folder in [skills](skills) contains a skill and any scripts or metadata it needs.

## Engineering

I wrote these with Codex, drawing on [Lauren Tan (@poteto)](https://github.com/poteto)'s [pstack](https://github.com/poteto/plugins/tree/74dd2291e8e37b12fd6dc49b2acbd655c6bdaf12/pstack). The links in the last column point to related guidance. The wording and scope are my own.

| Skill | When I use it | Inspiration |
| --- | --- | --- |
| [engineering-principles](skills/engineering-principles) | Trace a bug to its cause and weigh fixes | [Fix root causes][root] |
| [architecture](skills/architecture) | Decide where state and responsibilities belong | [Architect][architect] |
| [codebase-cleanup](skills/codebase-cleanup) | Remove redundant code while preserving behavior | [Migrate callers and delete legacy APIs][migrate] |
| [automate-corrections](skills/automate-corrections) | Prevent a recurring mistake with a test, type or API change | [Encode lessons in structure][lessons] |
| [verification](skills/verification) | Check whether a change actually works | [Prove it works][prove] |
| [typescript-best-practices](skills/typescript-best-practices) | Review types and validation at system boundaries | [pstack TypeScript][ts] and [typescript-eslint](https://typescript-eslint.io/) |
| [react-best-practices](skills/react-best-practices) | Review rendering, state ownership and async behavior | [React team’s guidance on effects](https://react.dev/learn/you-might-not-need-an-effect) |

[pstack license](licenses/pstack-MIT.txt)

## Pull requests and reviews

These ten skills are by [Theo Browne (@t3dotgg)](https://github.com/t3dotgg), from [tstack at 1b7c50e](https://github.com/t3dotgg/tstack/tree/1b7c50ecfdd85154180fa0282a75a7f635ea451e/skills). See the [original MIT license](licenses/tstack-MIT.txt).

| Skill | Purpose |
| --- | --- |
| [babysit-pr](skills/babysit-pr) | Follow CI and review feedback |
| [catch-up](skills/catch-up) | Review an old thread and resume or close out its work |
| [council](skills/council) | Get independent reviews from multiple models |
| [file-pr](skills/file-pr) | Open a pull request |
| [full-send](skills/full-send) | Take a change through review and merge |
| [full-stop](skills/full-stop) | Prepare a PR and leave the merge to me |
| [leaving-pr-comments](skills/leaving-pr-comments) | Identify agent-authored GitHub comments |
| [modernize](skills/modernize) | Reassess an older PR against the current codebase |
| [sol-loop](skills/sol-loop) | Iterate on a review with GPT Sol |
| [takeover](skills/takeover) | Finish existing work and preserve contributor credit |

## Writing and teaching

| Skill | Purpose | Credit |
| --- | --- | --- |
| [humanizer](skills/humanizer) | Edit prose while keeping the writer’s voice | [Siqi Chen (@blader) and contributors](https://github.com/blader/humanizer/tree/a32f24407364c74c812b43c15926d638bee1e072) · [MIT license](skills/humanizer/LICENSE) |
| [create-exam](skills/create-exam) | Make a printable LaTeX practice exam from past papers | [Waaberi Ibrahim](https://github.com/waaberi), developed with Codex |

## Use

Copy the skill folders you want into your agent’s skills directory. Keep the folder names intact. Some PR skills call others, so check [tstack’s dependency list](https://github.com/t3dotgg/tstack/tree/1b7c50ecfdd85154180fa0282a75a7f635ea451e#skills) before installing them individually. Review the permissions in full-send and full-stop before invoking them.

[root]: https://github.com/poteto/plugins/tree/74dd2291e8e37b12fd6dc49b2acbd655c6bdaf12/pstack/skills/principle-fix-root-causes
[architect]: https://github.com/poteto/plugins/tree/74dd2291e8e37b12fd6dc49b2acbd655c6bdaf12/pstack/skills/architect
[migrate]: https://github.com/poteto/plugins/tree/74dd2291e8e37b12fd6dc49b2acbd655c6bdaf12/pstack/skills/principle-migrate-callers-then-delete-legacy-apis
[lessons]: https://github.com/poteto/plugins/tree/74dd2291e8e37b12fd6dc49b2acbd655c6bdaf12/pstack/skills/principle-encode-lessons-in-structure
[prove]: https://github.com/poteto/plugins/tree/74dd2291e8e37b12fd6dc49b2acbd655c6bdaf12/pstack/skills/principle-prove-it-works
[ts]: https://github.com/poteto/plugins/tree/74dd2291e8e37b12fd6dc49b2acbd655c6bdaf12/pstack/skills/typescript-best-practices
