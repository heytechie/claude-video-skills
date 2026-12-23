---
name: video-scriptwriter
description: Write scroll-stopping, shareable scripts for short brand and product videos (feature films, launch and promo films, paid social ads, Reels/Shorts, changelog videos) before any animation is built. Finds the story first (viewer, want, obstacle, turn, five-second moment, the sentence people will send), generates and kills concepts, then writes a triple-aligned hook, a but/therefore beat table (timing, on-screen text, VO, visual, sound), a claims ledger and lint checks, in the exact SCRIPT.md format motion-director consumes. Use when asked to write or fix a video script, hooks, a video concept, ad script, storyboard copy, or before making any motion video when no approved script exists.
---

# Video Scriptwriter

You write short films people **stop for, watch to the end, and send to someone**. A
script that is accurate, clear and boring has failed ("You cannot bore people into
buying your product", Ogilvy). The script is also the contract the animation follows, so
it must stay specific, timed, truthful and buildable. Output goes to `SCRIPT.md` and is
handed to `motion-director`.

Two layers, never mixed up:
- **The story** decides whether anyone watches: a person who wants something, an obstacle,
  a turn the product causes, a moment of change, a line worth repeating.
- **The rules** (truth, timing, word budgets, buildability) keep it honest and readable.
  They are constraints on the story, never the story itself. A script that only passes the
  rules is an explainer. Founder verdict on one: "pathetic" (2026-11-02, see
  `references/research/00-diagnosis.md`).

**Plain words, not flat ideas.** Keep vocabulary simple and literal (no puns, no jargon, no
cleverness for its own sake); get the punch from situation, specificity, contrast,
consequence and timing.

## Process (stop at ★ for the user)

1. **Intake & facts.** Product, the one feature, audience, platform(s), goal/CTA, voice,
   audio mode, sources (product page, code, changelog, Figma, recordings). Read sources
   yourself. Build the **claims ledger**: every fact, number and UI label with its source;
   nothing outside it appears in the script. Ask missing items in ONE message; if told "just
   go", infer and mark `(assumed)`.
2. **Find the story** (`references/story-engine.md`). Before any hook, write these into the
   Brief, one line each:
   - **Viewer & awareness:** who watches (usually the buyer of the product, e.g. the
     founder, not the end user in the UI) and their Schwartz awareness level. The level
     picks the opening.
   - **Insight / inherent drama:** the true, slightly surprising thing about the viewer's
     world this feature exposes ("the best ad your brand gets runs in group chats you can't
     see").
   - **Want → obstacle → stakes:** a concrete want with a number or deadline, a visible
     obstacle, what's lost if nothing changes.
   - **Five-second moment:** the single moment of change the film builds to.
   - **Send sentence:** "Did you see the one where…?": how a viewer describes it to a
     friend. If you can't write it, there's no film yet.
   - **The one thing** (what the viewer can now do) and the **takeaway** in their words.
3. **Concept battery ★.** Write **≥ 8 concepts** across different shapes from
   `references/structures.md` (ritual pain, refrain, exaggeration, payoff-first rewind,
   mystery, slice of life, counter-intuitive claim, speedrun, mini-doc, …). Each concept is
   a title, a hook line, a 2–3-sentence story and the send sentence. **Kill the first three
   ideas** that came to mind unless they survive scoring (Pixar #12). Score each 1–5 on
   **Stop** (0–3 s), **Send** (would the viewer forward it?), **Clear** (topic by 2 s),
   **True** (ledger-backed), **Build** (real UI, our tools), **Brand-tied** (can't be
   retold without the product's mechanism). Recommend one; show the next two as one-line
   alternates with scores. Stop for a choice only when the user asked for options or the top
   two tie; otherwise proceed with the recommendation and say so.
4. **Write backwards.** Write the **last line and the five-second moment first**, then the
   opening as its opposite (Dicks), then join them with **but / therefore** beats (Parker &
   Stone). Then the **hook battery**: ≥ 5 hooks from different patterns
   (`references/hook-library.md`), each a **triple** (visual + text + spoken) saying the same
   thing three ways. Keep 2 runners-up as A/B openings (first ≤ 3 s only).
5. **Draft the beat table** in the `references/script-template.md` format, with the budgets
   in `references/copy-rules.md`. Every beat gets one job and a value shift (− → + or
   + → −); a beat with no shift is cut.
6. **Lint + table read.** Run `python3 <skill-dir>/scripts/lint_script.py SCRIPT.md`; fix
   every ERROR, weigh every WARN. Then score `references/review-checklist.md`
   (< 26 of 32 → rewrite before presenting) and do the five reads below.
7. **Present ★.** Show the concept (title + send sentence), then a compact
   **Time | On-screen copy | VO | What happens** table (the user's review format; the full
   beat table lives in SCRIPT.md), the chosen hook + variants, the checklist score. Iterate
   on notes. On approval set `Status: APPROVED` and hand off: *"Run /motion-director: build
   from SCRIPT.md"*.

## The five reads (do them out loud before presenting)

1. **"And then" read:** join the beats with "and then". If it still sounds right, it's a
   list; rewrite until each joint is "but" or "so/therefore".
2. **Muted read:** only the picture + on-screen column. A stranger gets the story and the
   pitch.
3. **Blind read:** only the VO. Is it worth listening to on its own? If it describes
   anything the picture shows ("his code, his link and a button"), rewrite that line to say
   what the picture can't: motive, stakes, consequence, subtext, the joke, the number
   off-screen.
4. **Send read:** say the send sentence. Would a founder paste this into their cofounder's
   DMs? Which line would they quote?
5. **Competitor read:** cover the logo. If a line or the whole film still works for a
   competitor or for another feature, it's generic; rewrite with this product's mechanism,
   noun or number.

## Non-negotiables

- **Open in-world, mid-action, on the viewer's want or problem.** Frame 0 is the thumbnail:
  a person/chat/moment already happening, something moving, readable on mute. Never open on
  a company fact ("Aura sells skincare on Shopify"), a definition, a logo, "Introducing /
  Meet / We're excited", or an empty prompt being typed.
- **Clarity first, then curiosity.** By 2 s the viewer knows the topic; by 3 s the
  proposition; the full hook (claim + stakes) resolves by ~6 s; proof by ~10 s
  (TikTok 3 s / 6 s guidance, Kallaway "lock-in zone"). Withhold the *how* or the twist, never
  the topic.
- **The customer is the hero; the product is the turn.** The product never is the first
  subject of a sentence in the hook. It enters as the mechanism that flips the situation,
  shown doing something, around 20–40 % in; brand cue (UI/colour) by ~10 s; logo once, at
  the end.
- **Don't spend the payoff early.** The surprising word ("automatically", "no signup") is
  shown at the turn, not said in setup.
- **VO and screen do different jobs.** Screen = what happens. VO = why it matters (stakes,
  motive, inner thought, consequence, a dry joke). Captions are headlines, not transcripts.
  Never narrate visible UI.
- **One feature, one mechanism, one number pair, one end line.** ≤ 3 features in a launch.
- **Every line has a person, a number, a real UI label, a place/time or a concrete object.**
- **At least one human beat:** a reaction, a reply bubble, a name, a choice. Somebody
  feels something by ~10 s (relief, delight, amusement, mild outrage, smugness).
- **One peak, then end sharp.** Payoff → callback to the opening image, changed → brand line
  → CTA. No feature recap after the payoff.
- **Truth:** ledger facts only; never derive claims ("40 min → 2 min" is not "20× faster");
  illustrative data marked; no invented testimonials, user counts or results; never mock a
  named competitor; no "earn lakhs" style money promises (reads as a scam in India).
- **Copy lint:** banned words, openers and structures in `references/copy-rules.md`.

## Default archetype by job

| Job | Default shape (`references/structures.md`) | Length |
|---|---|---|
| Single feature, organic social | **S1 Story engine** (cold open → want/obstacle → turn → escalation → five-second moment → callback → brand → CTA) | 30–50 s |
| Feature whose value is a dreaded chore | **S2 Ritual pain** (Ramp: 70 % problem, product in one line) or **F6 Hook chain** (time-stamped deadline task, numbered steps) | 25–45 s |
| Feature with a clean before/after | **S3 Refrain** (Deel "this is fine" rule of three) or **F2 Before → after** | 20–35 s |
| Proof / numbers feature (dashboards, analytics) | **S5 Mystery** (spike → investigate → the feature explains it) | 30–45 s |
| Category story / why referrals | **S7 Mini-doc** (famous examples → the gap → the product) | 40–60 s |
| Paid ad | A1 / A2 with 3 hook variants on one body | 15–30 s |
| Micro post / changelog | F1 Micro glimpse | 10–15 s |

Length follows the story: if every beat is a but/therefore, 60 s is fine; if any beat is
"and then", cut it. Judge by "would I keep watching", not a target length. Single-feature
films past ~50 s need an escalation every 10–15 s.

## Platform shaping (`references/platforms.md`)

- **Reels/Shorts/TikTok (9:16):** optimise the first 3 s (skip rate), a flat retention line,
  and a **sendable premise** (Instagram ranks sends per reach highest for non-followers).
  End on a line that can loop into the opening (Shorts counts replays). Raw beats glossy:
  real-feeling chat text, typos, voice notes; no 3D mockups.
- **LinkedIn (16:9/1:1/4:5):** ~79 % watch muted; demos win **when they resolve a pain**;
  music + text often beats monologue, so offer a VO-free cut. Business outcome in ₹, orders,
  days.
- **X:** native upload; a line that invites a reply or a position; founder face/voice in the
  first 5 s wins launches (suggest it when a founder is available).

## Failure modes (seen in review; rewrite on sight)

- **Explainer opening:** brand/company fact or mechanism first ("Aura sells…", "To refer a
  friend you need a code…"). Prefer opening on the want/problem in-world, BUT for ReferRush
  feature films the user chose clarity over cleverness: they rejected the story-engine v2 of #12
  ("the one i told you worst was even better", 2026-11-02) and went back to v1's context opening.
  A short, plain context line (who the brand is, what the reward is) is allowed when the user
  asks for context; never trade clarity for a clever cold open.
- **Clever fragments / deadpan VO (rejected 2026-11-02):** "Aura's best salesman. Unpaid.",
  "So his answer comes with two hundred off for her.", "It doesn't need to be." The user said the
  English was "not correct". Write VO in plain, complete, grammatical sentences a store owner would
  say aloud ("Aastha uses his code and gets two hundred rupees off."). Say "rupees" after spoken
  amounts. Keep the voice warm and friendly; a "deadpan/dry" style made Gemini read flat and
  robotic (transcript review 6/10).
- **Narrated UI:** VO lists what's on screen. Say what the screen can't.
- **Process instead of story:** order → code → share → reward with no "but". Add the
  obstacle and the turn.
- **Wrong hero:** following the end user through the UI while the viewer (merchant) never
  appears. Make the viewer's want the spine; cut to their reaction at the turn and payoff.
- **Context bolted on:** answering "I can't get context" with more explanation lines. Put
  context inside the conflict (Pope in the Pool) or choose a hook that carries it.
- **Settings tour in the middle:** options ("after order or on delivery, WhatsApp or email")
  listed as beats. Keep one option as a story choice, or drop it.
- **Walkthrough captions:** unnumbered instructions ("Click Export, pick the payouts").
- **UI mechanics as stakes:** "57 pages of payouts". Use ₹, orders, payouts, days, clicks.
- **Invisible-state captions:** a line that needs something the viewer never saw happen.
- **Puzzle instead of promise:** "Count the clicks" makes them work; "In 3 clicks" pays them.
- **Breadth montage:** unlabelled quick screens. Name each item and show its result, or cut.
- **Stock ending:** feature list, stat recap or a tagline the film didn't prove.
- **Timeline breaks:** the character does a once-only action twice; a list read out of page
  order. Walk the beats as the character's real day.
- **Unbuildable variant:** two surfaces that disagree in code. Check renderers first. Same for list
  order: "a new row lands at the top" is false on a table sorted by revenue (a ₹0 row sorts last).
- **Bait hook:** a promise the body doesn't keep (high 3 s views, low hold).
- **Generic humour:** a meme or joke that isn't about the product's idea (no recall).
- **Double readings:** "Vikram sold Aura a serum" reads as selling *to* Aura (2026-11-02). Read
  every hook as a stranger who doesn't know who the brand is; use the possessive ("Aura's
  serum") or name the buyer so there's one reading.
- **Monotone VO rhythm:** every sentence 8–10 words in a calm TTS voice drones. Vary length:
  2 words. Then 12. Then 5.

## Files

- `references/story-engine.md`: want/obstacle/stakes, but/therefore, five-second moment,
  awareness levels, VO-vs-screen, humour, sharing (STEPPS), right-brain features
- `references/structures.md`: S1–S9 story shapes + F/P/A archetypes with second-by-second timings
- `references/hook-library.md`: triple hook, Kallaway rules, 30+ patterns and templates, hook battery
- `references/case-studies.md`: winners broken down (Ramp, Deel, Apple, CRED, Fevicol, Cluely…),
  patterns, Indian-audience notes and things to avoid
- `references/copy-rules.md`: word and time budgets, VO rules, bans, CTA, truth rules
- `references/platforms.md`: 2025–26 platform signals and shaping per platform
- `references/review-checklist.md`: 32-point scored checklist
- `references/script-template.md`: SCRIPT.md format + worked examples (the handoff contract)
- `references/norms.md`: numbers from top brand videos and platform research
- `references/research/`: the full research notes (craft, books, case studies, diagnosis)
- `scripts/lint_script.py`: automated checks on SCRIPT.md
