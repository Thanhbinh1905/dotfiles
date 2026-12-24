---
name: design-ui
description: The user's own UI taste, design process, quality checklist and style library. Use first, before impeccable or any other design skill, whenever you design, build or restyle an interface for this user - a new app or page, a change to a screen, a redesign or new look, a component, a banner, a logo or icon. An independent reviewer uses ui-review instead.
---

# design-ui

How to make interfaces that fit the user's general preferences. [taste.md](taste.md) says what they like; [styles/](styles/README.md) holds the looks they have approved; [checklist.md](checklist.md) is the floor every screen must clear. The craft itself (layout, type, motion, copy) comes from the `impeccable` skill: this skill decides *what* to build and *when it is done*.

The user judges two things: does it fit the product, and is it slop. Never ask them about fonts, colors or spacing; show rendered options instead.

## Size the work

- **Correction:** one local defect, intended look known. Fix it and pair the same crop before and after.
- **Interaction:** behavior is wrong, or new work follows an existing pattern. Run the affected path and its States.
- **Redesign:** hierarchy, workflow or look is open, even on one screen. Do every step.
- **Banner, logo or icon:** steps 1-5 without the States and the journey.

After the user rejects the same screen twice, treat it as a Redesign and reopen the composition.

## Steps

1. **Read** [taste.md](taste.md), the index in [styles/README.md](styles/README.md) and [checklist.md](checklist.md). Open the running app, the sources and prior screenshots. Pick the [Viewports](#viewports). If an essential source is missing, ask; never fill a gap with a scaffold or invented requirements.

2. **Find the direction.**
   - The project already has a look (a `DESIGN.md`, a style named in its docs, or a shipped UI the user kept): keep it and go to step 4.
   - A new surface, or the user asks for a new look: make three **variants** of the same populated view, each a distinct direction, at the primary viewport. Take at most one from the library and at least one from the untested directions in taste.md. Show them side by side with a one-line name each, your pick and one reason, and ask "A, B or C? Slop or fits?". Outside Posse draw them in a design canvas (call the `claude-artifacts` `guide` tool with intent `design`); a Posse Worker sends them with `posse signal ask --findings <file>`.
   - Take the pick whole; never blend. If all are rejected, change the composition, not the colors.
   - Done when the user has named the variant they want.

3. **Record the pick** as [Learn](#learn) says.

4. **Build.** For a library style, copy its `tokens.css` into the project and read its `STYLE.md`. For a new variant, first write the project's `tokens.css` from the chosen mockup (same token names as the library styles). Then invoke `impeccable` with the style as the brief: its tokens and rules win over impeccable's defaults. Build one slice first with real content (the product's language, long values, 1,000 rows, failure data), clear the checklist on it, then scale.

5. **Verify.** Start the app the way its README says (or with the `run` skill) and open it with `chrome-devtools-axi` at each [viewport](#viewports) (phones as `--viewport "390x844x3,mobile,touch"`). Screenshot and check every item of [checklist.md](checklist.md); for app screens, trigger each of its States and screenshot it. Then run the `ui-review` passes on your own work and fix what they find before anyone else looks. Recheck each fix with a crop. Score before and after out of 10 on hierarchy and legibility, alignment and spacing, consistency, density, interactions, and states and recovery; justify each deduction with a crop. Done when every item passes and the console is clean.

6. **Learn** whenever the user picks, rejects or corrects something.

## Viewports

Choose by who uses the product and on what. Product-specific requirements win over these defaults.

- **Phone app:** 390x844 primary, 320 wide for reflow, 1280x800 when also used on a computer.
- **Desktop console or dashboard:** 1366x768 primary, then 1920x1080, 1280x800 and 1024x768; phones only for reflow at 390 and 320 wide, without the Touch section.
- **Banner, logo or icon:** the sizes where it ships.

## Learn

Keep general preferences in this skill's own files (they live in the user's dotfiles, `home/.agents/skills/design-ui/`). Keep project-specific reactions, evidence, and lessons in the project where they happened.

- **Record project-specific reactions** in the project where they happened. Keep only preferences that hold across projects in this skill's files.
- **A correction that can recur becomes a rule**, written so a screenshot passes or fails it ("no how-to sentence on everyday screens"), never a mood ("they didn't like the text"). A rule a screenshot can check goes in checklist.md; a direction or preference goes in taste.md only when it holds across projects.
- **A review miss** (the user calls slop something the checklist and `ui-review` passed) adds the missing tell to checklist.md's Slop list, or a check to `ui-review`, with the date and screen.
- **A new rule that contradicts an old one replaces it.** Keep the old rule's evidence in the project where it happened; delete the old rule.
- **A chosen new look the user wants to keep** joins the library as [styles/README.md](styles/README.md) describes.

## In Posse

- **Lead:** puts the user's words verbatim in the Brief and names the class. Send later changes as dated deltas with `posse send`; a delta replaces only what it contradicts. For a Redesign, name the sources (spec, running app, best prior head and screenshots), the capabilities that must survive, and one journey: the main task on populated data, the failure or interruption the screen meets, and a result you can check. Treat `done` as ready to inspect: run the journey yourself, and start an independent Review with `ui-review` when the composition changed. Workers cannot write this skill's files, so the Lead does the [Learn](#learn) step after the user reacts.
- **Worker:** follows the Steps. Ask the user only for a new look (step 2). Report the head, how to run a preview, the before/after score, screenshots of the journey and each forced state (paired with the baseline when one exists), each must-survive capability as kept, changed or lost, what is unverified, and any user reaction for the Lead to record. A Change attaches the images with `posse publish --proof-file`.
