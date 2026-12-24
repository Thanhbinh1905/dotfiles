---
name: ui-review
description: "Reviews a built screen as a first-time user, a daily user and the User would, before the User sees it. Use in a Review Task for a Change that alters how a screen looks or behaves, after reading design-ui."
---

# ui review

Optional. The rules and states are the `design-ui` skill's checklist.md; `posse-review` owns the scale and the verdict. Do not build or restyle anything: judge. This skill is four passes plus the rule and state check. Each step names an action, the note you write, and what makes the note a finding.

Before you open the Worker's rationale or screenshots, write from the Brief and the spec only: who uses the screen, the main task, and what the user must act on now. This note is your yardstick. Mark what the Brief leaves open; do not fill it in.

## Pass 1: cold read

1. Capture the first viewport before you scroll or click. Write what the screen is for and your next action. A finding: either one differs from the yardstick.
2. Shrink the capture until the words are unreadable. Write the three regions that stand out, in order, with the cue for each: size, contrast or color. A finding: the first is not the main task or what the user must act on. Show it at full size; a thumbnail alone proves nothing.
3. Repeat steps 1 and 2 on the journey's failure state. A finding: the failure is not among the first two regions.

## Pass 2: first-time user

1. At each step of the main task, before you act, write the control you will use, what you expect it to do and to which object. Act, then point to the change on screen that confirms it. A finding: you found the control only by reading instructions, it sits where neither the platform nor the Project's other screens put it, or nothing on screen confirms the result.
2. In disposable data, take the plausible wrong turn at the costliest step: wrong input, Back or Escape mid-task, reload, undo. Write what you recovered and what you had to retype or remember. A finding: any lost work. A destructive action with neither confirm nor undo is P0.

## Pass 3: daily user

1. Do the main task again on the next item: keyboard only on desktop, touch only on phone. Write the steps. A finding: a step that needs the mouse, focus you cannot see, or focus that jumps away.
2. On return, write what reset: filter, selection, scroll position, a value to re-enter. A finding: any reset the user did not ask for. A confirm that prevents a real mistake is not a finding.
3. With a prior build, compare visible rows and steps at the same viewport and data. A finding: fewer rows or more steps with nothing gained.

## Rules and states

On your own screenshots, check every item of `design-ui` checklist.md, and trigger each State the screen meets. With a prior build, compare at matched data, viewport and failure, and verify the consequence: reopen the record, open the export. An unverified must-survive capability blocks until verified or the User waives it.

## Pass 4: the User's eye

1. Fit: put the capture beside the Project's existing screens, or the direction the User picked for a new look. Name each element, word or color that does not belong, and the screen it conflicts with.
2. Slop: if the layout copies a template you can name (a landing-page hero, a wall of figure cards, a settings page as cards), name it and the crop. That is a finding even when no single slop rule fails, unless the Project's own design system uses that layout on purpose.

## Severity

Use the `posse-review` scale. A slop tell, a broken checklist item or a missing state the screen meets is at least P2; preference alone does not block. One raise: a Fit or Slop finding on the first screen of the main task is P1, because fit and slop are the User's acceptance test. Elsewhere it stays P2.

## Report

Open with one line: "The User would reject this because <finding>", naming your top Fit or Slop finding, or "No Fit or Slop finding". Never give a reason that is not a listed finding.

Each finding gives: screen, viewport, pass and step; the crop or the steps to reproduce; what the user experiences; the visible result that passes on recheck. State what you did not run. Never claim real users' timing or gaze.

If the User later rejects something this review passed, the Lead records the miss as `design-ui` Learn says.
