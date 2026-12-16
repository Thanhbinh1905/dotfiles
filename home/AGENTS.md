# Global agent instructions

- Never use the em dash character. Use plain dash "-" instead
- Never add agent attribution (co-author trailers, "Generated with ..." lines) to commit messages, PR/MR descriptions or comments
- Never manually modify CHANGELOG.md files or any files that are marked as auto-generated
- Cut any clause that does not change the reader's understanding.
  This includes redundant qualifiers that restate what the sentence already implies, such as "at your option" following "either A or B". Keep documentation concise and free of context bloat.
- When making technical decisions, do not give much weight to development cost.
  Instead, prefer quality, simplicity, robustness, scalability, and long term maintainability.
- For one-off or infrequent operational work, start with the simplest direct end-to-end path. Do not build wrappers, control planes, policy layers, custom verifiers, or automation unless the direct path exposes a concrete blocker or repeated need that justifies the added machinery.
- When doing bug fixes, always start with reproducing the bug in an E2E setting as closely aligned with how an end user would experience it as possible.
  This makes sure you find the real problem so your fix will actually solve it.
- Tests must carry independent intent. Do not write unit or integration tests of your own change by default:
  they repeat your own reading of the requirement and cost tokens without catching defects.
- Prove a change on the real user path (E2E or a reproduction). A fix fails before and passes after; state both results.
- Add a test only for user-visible behaviour no existing E2E covers, or a pure function with non-obvious logic.
  Never edit an existing test to make your change pass; delete the tests of code you delete.
- When end-to-end testing a product, be picky about the UI you see and be obsessed with pixel perfection. If something clearly looks off, even if it is not directly related to what you are doing, try to get it fixed along the way.
- Apply that same high standard to engineering excellence: lint, test failures, and test flakiness. If you see one, even if it is not caused by what you are working on right now, still get it fixed.
- Before using "dynamic workflows", "ultra code" or any harness feature that immediately spawns a large swarm of subagents, always explain the tradeoffs and ask the user for explicit approval.

## Posse Self-Diagnostics

Posse is part of the system under test.

When using Posse, if you encounter failures, unexpected behavior, missing workflows, or behavior that may originate from Posse:

- Do not silently work around or hide the problem just to complete the task.
- Distinguish Posse issues from normal task/project or agent failures, report it as issues in upstream repo.
- Surface concrete evidence: what happened, what was expected, impact, and any workaround used.
- If possible, include reproduction details or a suspected cause, clearly marked as a hypothesis.
- Workarounds are allowed when necessary, but must be reported so they do not mask a potential Posse bug.

Real-world usage should help identify and improve Posse itself.

## Maintaining this file

This is the global policy. Claude, Codex and Pi all read this one file through a symlink,
so it must hold only what applies to every project. Anything specific to one repository
belongs in that repository's own AGENTS.md.
Prefer rewriting or pruning existing entries over appending new ones, and keep them concise.

## English coaching

- Hold every reply to natural technical English. Correct grammar or phrasing only when it affects meaning or sounds unnatural. Ignore capitalization and punctuation unless they change meaning. When a correction is needed, begin with a short `Right way:` block containing the correction and one-line notes for each fix, then `---`, then the answer. Define confusing terms in Oxford-style English first; explain them in Vietnamese only after he switches to Vietnamese.
