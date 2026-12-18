# AI Engineering Skills

Five skills for Codex and Claude Code that help you define a change, protect existing work, challenge tests, verify repairs, and audit a repository.

**Credit** · The 12 practices come from Kantan Coding’s YouTube video [The Senior Engineer’s 12 Laws of AI Coding](https://www.youtube.com/watch?v=ij3yt5rBbyM). This collection is an independent implementation of those ideas. The chapter links below point to the original explanations.

## Start with an audit

In Codex, try this prompt from the project you want to review.

```text
$engineering-audit Review all 12 practices. Start with the most consequential finding, cite the files, and leave the project unchanged.
```

In Claude Code, use the same prompt with `/engineering-audit`. The audit defaults to static inspection. To see whether the tests would catch a particular bug, explicitly request a controlled fault in a disposable copy.

## Choose a skill

| Skill | When to use it | Video chapters |
| --- | --- | --- |
| [Engineering Guardrails](skills/engineering-guardrails/SKILL.md) | Find existing work and reusable code before starting a change. Check which paths and commands the agent needs. | [1 · Permissions](https://www.youtube.com/watch?v=ij3yt5rBbyM&t=76s), [2 · Duplication](https://www.youtube.com/watch?v=ij3yt5rBbyM&t=117s), [3 · Boundaries](https://www.youtube.com/watch?v=ij3yt5rBbyM&t=232s), [4 · Git](https://www.youtube.com/watch?v=ij3yt5rBbyM&t=331s) |
| [Spec-Driven Development](skills/spec-driven-development/SKILL.md) | Turn approved decisions into acceptance tests. Keep unresolved policy out of the implementation and preserve fixes through regeneration. | [5 · Interfaces](https://www.youtube.com/watch?v=ij3yt5rBbyM&t=407s), [6 · Regeneration](https://www.youtube.com/watch?v=ij3yt5rBbyM&t=532s), [8 · Requirements](https://www.youtube.com/watch?v=ij3yt5rBbyM&t=903s), [9 · Instructions](https://www.youtube.com/watch?v=ij3yt5rBbyM&t=1017s) |
| [Test Integrity](skills/test-integrity/SKILL.md) | Investigate which defects could slip through a passing suite. Check how expected values are calculated and which paths the tests exercise. | [7 · Testing](https://www.youtube.com/watch?v=ij3yt5rBbyM&t=648s) |
| [Verification Loop](skills/verification-loop/SKILL.md) | Run relevant checks, investigate misleading passes, and fix failures when requested. The default budget is three repair attempts across the task. | [10 · Type checking](https://www.youtube.com/watch?v=ij3yt5rBbyM&t=1081s), [11 · Verification](https://www.youtube.com/watch?v=ij3yt5rBbyM&t=1196s), [12 · Retry limits](https://www.youtube.com/watch?v=ij3yt5rBbyM&t=1321s) |
| [Engineering Audit](skills/engineering-audit/SKILL.md) | Combine the four reviews into one assessment with evidence, priorities, and ways to verify the proposed fixes. | [All 12 practices](https://www.youtube.com/watch?v=ij3yt5rBbyM) |

## What runs locally

Use any skill on its own. For the full audit install all five. No external AI skills are needed. The instructions work without the optional utilities. For executable checks, use Python 3.10+ on macOS or Linux and inspect project commands before running them.

| Tool | What it checks |
| --- | --- |
| [Preflight](skills/engineering-guardrails/SKILL.md) | Overlapping Git paths, protected destinations, static Python imports and structurally similar functions |
| [Fault probe](skills/test-integrity/probe.md) | Whether an independently observed fault is detected between passing controls |
| [Verification runner](skills/verification-loop/runner.md) | Explicit commands, output conditions, input fingerprints and a bounded repair budget |

Run the tools only in a trusted environment. They do not provide a sandbox. Repair is opt-in. The audit supports quick, standard and deep reviews. A deep review requires explicit permission to execute checks.

See the [design and baseline](docs/architecture.md), [validation guide](docs/validation.md), [release changes](CHANGELOG.md) and [credits](CREDITS.md).

## Install for your account

On macOS or Linux, clone the repository to a permanent location. With GitHub CLI, run the following commands.

```sh
gh repo clone Austin-Almighty/ai-engineering-skills
cd ai-engineering-skills
```

From the repository root, run the following in Bash or Zsh. This links all five skills for both tools and skips existing destinations. To install for just one tool, keep only its directory in the first line.

```sh
for dest in "$HOME/.agents/skills" "$HOME/.claude/skills"; do
  mkdir -p "$dest" || break
  for source_dir in "$PWD"/skills/*; do
    target="$dest/${source_dir##*/}"
    if [ -e "$target" ] || [ -L "$target" ]; then
      printf 'Already present, skipped %s\n' "$target"
      continue
    fi
    ln -s "$source_dir" "$target" || break 2
  done
done
```

Keep the clone in place. New links follow updates to this checkout. Existing installations that were skipped remain independent. Each skill uses `SKILL.md` for shared instructions and `agents/openai.yaml` for Codex display metadata.

## Try a focused review

```text
$engineering-guardrails Preflight a change to checkout. Find existing payment logic and identify overlapping edits.
$spec-driven-development Draft acceptance criteria for retrying a payment after a timeout. Flag open decisions.
$test-integrity In an isolated copy, check whether the existing tests catch a duplicate charge.
$verification-loop Verify the change and repair in-scope failures with at most two attempts.
```

To run the repository’s regression checks from a local checkout:

```sh
python3 -B -m unittest discover -s tests -v
```

These skills guide the coding assistant. Installing them does not enable Git hooks, enforce permissions, or run continuous integration. Review consequential changes and verify controls in the environment where they run.
