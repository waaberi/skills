# skills

The agent skills I use across projects. Each folder in [skills](skills) contains a skill and any scripts or metadata it needs.

## Engineering

| Skill | Purpose |
| --- | --- |
| [engineering-principles](skills/engineering-principles) | Trace a bug to its cause and weigh fixes |
| [architecture](skills/architecture) | Decide where state and responsibilities belong |
| [code-smells](skills/code-smells) | Catch recurring design problems in a diff or recent history |
| [codebase-cleanup](skills/codebase-cleanup) | Remove redundant code while preserving behavior |
| [automate-corrections](skills/automate-corrections) | Prevent a recurring mistake with a test, type or API change |
| [verification](skills/verification) | Check whether a change actually works |
| [typescript-best-practices](skills/typescript-best-practices) | Review types and validation at system boundaries |
| [react-best-practices](skills/react-best-practices) | Review rendering, state ownership and async behavior |

## Pull requests and reviews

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
| [sol-loop](skills/sol-loop) | Iterate on a review with GPT-6.3 Astra by default |
| [takeover](skills/takeover) | Finish existing work and preserve contributor credit |

## Writing and teaching

| Skill | Purpose |
| --- | --- |
| [humanizer](skills/humanizer) | Edit prose while keeping the writer’s voice |
| [create-exam](skills/create-exam) | Make a printable LaTeX practice exam from past papers |

## Use

Copy the folders you want from `skills/` into `~/.codex/skills/` or `~/.claude/skills/`. Some PR workflows call other skills. Include `code-smells` with `full-send`, `full-stop` and `sol-loop`. Check their dependencies and permissions before running them.

## Credits

- Engineering guidance draws on Lauren Tan’s [pstack](https://github.com/poteto/plugins/tree/main/pstack) ([MIT](licenses/pstack-MIT.txt)).
- PR and review skills come from Theo Browne’s [tstack](https://github.com/t3dotgg/tstack#skills) ([MIT](licenses/tstack-MIT.txt)).
- [Humanizer](https://github.com/blader/humanizer) is by Siqi Chen and contributors ([MIT](skills/humanizer/LICENSE)).
