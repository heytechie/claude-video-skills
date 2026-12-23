# SCRIPT.md: format (the handoff contract with motion-director)

Keep the headings and the beat-table columns exactly as below: `lint_script.py` and motion-director parse them.

````markdown
# SCRIPT: [Product] [Feature] [type]
Status: DRAFT            <!-- DRAFT | APPROVED -->
Total: 18.0 s
FPS: 60
Formats: 16:9 master; 1:1, 9:16 cutdowns
Audio: music + sfx       <!-- music + sfx | vo + music | silent -->
Music: ~110 BPM, minimal electronic, drop at 13.0 s
Archetype: S1 Story engine
First product shot: 2.0 s

## Brief
Product: …
Feature: …
Audience: …
Awareness: problem-aware   <!-- unaware | problem-aware | solution-aware | product-aware | most-aware -->
Platform: …
Goal / CTA: …
Insight: [the true, slightly surprising thing this feature exposes]
Want / obstacle / stakes: [who wants what by when] / [what visibly blocks it] / [what's lost]
Five-second moment: [the moment of change the film builds to]
Send sentence: "Did you see the one where …?"
The one thing: You can now …
Takeaway (viewer's words): …
Spine: [one character] does [one real thing] with [concrete data], seen by [the viewer]
Tone: …
Brand: colors #…, #…; fonts …; logo path …
UI source: …

## Concepts
| # | Concept (shape) | Hook | Send sentence | Stop | Send | Clear | True | Build | Brand-tied |
|---|---|---|---|---|---|---|---|---|---|
| 1 | **Chosen:** … (S1) | "…" | "…" | 5 | 4 | 5 | 5 | 5 | 5 |
| 2 | … | | | | | | | | |
- Killed: … (obvious / untrue / unbuildable / not brand-tied)

## Claims ledger
| ID | Claim | Source |
|---|---|---|
| C1 | … | product page /features/x |

## Hooks
- **Chosen:** [pattern] Visual: … / Text: "…" / VO: …
- Variant B: [pattern] …
- Variant C: [pattern] …
- Rejected: … (why)

## Beats
| # | Beat | Start | End | On-screen | VO | Visual | Sound |
|---|---|---|---|---|---|---|---|
| 1 | hook | 0.0 | 2.0 | "…" | | … | … |

## Assets needed
- [ ] Screen: … (per beat)

## Cutdowns
- 15 s: beats …
- 9:16: …

## Checks
- [x] lint_script.py: 0 errors
- [x] Five reads: "and then" · muted · blind · send · competitor
- [x] Review checklist: 29/32 (misses: …)
````

Present to the user as the concept (title + send sentence) and a compact table (their review format), not the full beat table:

| Time | On-screen copy | VO | What happens |
|---|---|---|---|
| **0–4s** | **11:48 PM. Your accountant needs 1,126 payouts.** | — | Payouts page with **1,126** visible. Vikram's message arrives: "Last 90 days of payouts? Need it by tomorrow 🙏" |

Column rules:
- **Beat** ∈ `hook | problem | turn | proof | payoff | cta`.
- **Start/End** in seconds, contiguous; the last End equals `Total`.
- **On-screen**: exact text in quotes; several cards in one beat separated by ` / `. Empty if the UI carries it. UI text the camera reads goes in Visual as `[UI: "…"]` (not counted as card text).
- **VO**: exact line or empty.
- **Visual**: what the real product does; reference ledger IDs for claims (`C2`).
- **Sound**: music event or SFX on a visible action.

---

## Filled example (illustrative product "Ledgerly", feature "Auto-reconcile")

```markdown
# SCRIPT: Ledgerly Auto-reconcile feature video
Status: DRAFT
Total: 18.0 s
FPS: 60
Formats: 16:9 master; 1:1, 9:16 cutdowns
Audio: music + sfx
Music: ~110 BPM minimal electronic, drop at 13.0 s
Archetype: F2 Before → after
First product shot: 2.0 s

## Hooks
- **Chosen:** [Relatable moment] Visual: clock 23:47 over a wall of bank-statement rows / Text: "Month-end. 412 unmatched rows."
- Variant B: [Old vs new] Text: "Reconciling: 2 days → 1 click"
- Variant C: [Self-check] Text: "Still matching rows by hand?"

## Beats
| # | Beat | Start | End | On-screen | VO | Visual | Sound |
|---|---|---|---|---|---|---|---|
| 1 | hook | 0.0 | 2.5 | "Month-end. 412 unmatched rows." | | clock 23:47, rows scroll endlessly (C1 count) | low pulse, clock tick |
| 2 | problem | 2.5 | 5.5 | "Copy. Search. Match. Repeat." | | cursor ping-pongs between statement and ledger, hesitates | soft clicks on each match |
| 3 | turn | 5.5 | 7.5 | "Now: Auto-reconcile" | | cursor clicks [UI: "Auto-reconcile"]; press, camera punch-in 125 % | click on press |
| 4 | proof | 7.5 | 13.0 | "Matched as you watch" | | rows pair up and turn green in a cascade; counter 412 → 0 (C1) | rising riser into drop |
| 5 | payoff | 13.0 | 15.5 | "0 left" | | clean ledger, camera pulls back to full app | drop hits on "0" |
| 6 | cta | 15.5 | 18.0 | "Live on all plans" | | logo carried in by the last matched row; ledgerly.com/reconcile | final hit, music tail |
```

Lint arithmetic for this example: card 1 = 4 words → min hold 1.7 s ≤ 2.5 ✓; card 2 = 4 words → 1.7 ≤ 3.0 ✓; CTA 4 words, holds 2.5 s ✓; total 18.0 ✓; first product shot 2.0 s ≤ 5 ✓.

---

## Filled example 2 (the bar for chore/deadline features): ReferRush Exports, hook chain, 40 s (written by the user, 2026-10-28)

This is the bar for hook-chain films (a chore with a countable answer). Every line is a stake, a promise, a numbered step, the mechanic, a proof, a bonus, a loop-closer, breadth, a callback or the tagline/CTA.

| Time | On-screen copy | What happens |
|---|---|---|
| 0–4s | 11:48 PM. Your accountant needs 1,126 payouts. | Payouts page with 1,126 visible. Vikram's message arrives: "Last 90 days of payouts? Need it by tomorrow 🙏" |
| 4–6s | Here's the file. In 3 clicks. | Message moves aside. Cursor heads toward Export. |
| 6–11s | 1 · Open export → 2 · Last 90 days → 3 · Export | Show each real action. Counter increments only when the click happens. Match labels to the actual UI. |
| 11–15s | Over 30 days? We email it when it's ready. | Hold on the real confirmation toast. Brief laptop-close transition. |
| 15–19s | Ready in your inbox. | Open "Your payouts export is ready." Highlight Rows: 1,126. |
| 19–23s | All 1,126 payouts. One CSV. | Download and open the file. Show its column headers and populated rows. |
| 23–27s | Total included: ₹2,48,600 | Jump to the final row, with enough surrounding context to show it belongs to the file. |
| 27–30s | Sent. Before tomorrow. | File sent to Vikram. Reply: "Perfect, thank you! 🙌" |
| 30–34s | Export your other lists, too. | Four quick, clearly labelled shots: Referrers · Affiliates · Orders · Free products. Show the export control in each. |
| 34–37s | 1,126 payouts → 3 clicks. | Return to the opening payout count beside the completed counter. |
| 37–40s | Less admin. More referrals. | ReferRush logo. "Referral & affiliate programs for Shopify." Get started at referrush.com |

In SCRIPT.md, each line becomes its own beat or card, so lint can check the holds. Two-part lines ("11:48 PM." + the stake; "Over 30 days?" + the answer) build as two cards. Steps 1–3 become three beats of ~1.6 s.

What the earlier drafts got wrong, and this fixes: tutorial captions ("Click Export, pick the payouts"), a UI-mechanic stake ("57 pages"), a puzzle instead of a promise ("Count the clicks"), a caption about a state the viewer never saw ("Already set: last 90 days"), a feature-list ending, and 53 s of runtime.

---

## Filled example 3 (story engine): ReferRush "Every buyer becomes a referrer", rewritten

The first version of this film (2026-11-02, 65 s) was approved, built, and then called
"pathetic" by the founder: it opened on a company fact ("Aura sells skincare on Shopify…"),
explained the mechanism before showing it, narrated the UI ("His code, his link, and a button
to share them."), toured settings, and had no want, obstacle or turn
(`research/00-diagnosis.md`). This is the same feature and the same ledger, rebuilt with the
story engine. Illustrative; numbers come from that film's ledger.

```markdown
Archetype: S1 Story engine
Total: 46.0 s
Awareness: solution-aware (founders know refer-and-earn pages; most get few signups)
Insight: The best ad a D2C brand gets runs in group chats it can't see, from customers it never asked.
Want / obstacle / stakes: Aura wants customers to bring friends / nobody signs up to a referral program / every recommendation in a chat is a sale Aura doesn't get credit for
Five-second moment: Aashta orders with Vikram's code, and now she has a code of her own.
Send sentence: "Did you see the one where the customer's referral code just shows up on WhatsApp with the order, no signup?"

## Concepts
| # | Concept (shape) | Hook | Send sentence | Stop | Send | Clear | True | Build | Brand-tied |
|---|---|---|---|---|---|---|---|---|---|
| 1 | **Chosen:** The chat Aura can't see (S1) | "Aura's best ad runs here." | "…code just shows up with the order" | 4 | 4 | 5 | 5 | 5 | 5 |
| 2 | Please share na (S2 ritual pain) | founder's unread "please tell your friends" messages | "…the founder begging customers to refer" | 5 | 5 | 4 | 4 | 4 | 4 |
| 3 | 256 members (S6 exaggeration) | "Your best marketing channel has 256 members." | "…one forward turns into the whole family" | 5 | 4 | 3 | 3 | 4 | 4 |
- Killed: "Aura sells skincare…" context opener (explainer); settings tour (not a story); "every buyer becomes a referrer" as the hook (a claim, not a moment).

## Beats
| # | Beat | Start | End | On-screen | VO | Visual | Sound |
|---|---|---|---|---|---|---|---|
| 1 | hook | 0.0 | 3.0 | "Aura's best ad runs here." | "Aura's best ad is running right now." | WhatsApp group "Cousins 🌸" mid-scroll: "which serum is this?? your skin 😍" → Vikram: "Aura. The Vitamin C one." | message pop |
| 2 | problem | 3.0 | 8.5 | "Aura can't see it." / "Or reward it." | "In a group chat Aura can't see, from a customer it never thanked." | camera eases back; more replies stack up ("link pls", "is it worth it?"); Aura is nowhere in the chat | soft pops |
| 3 | problem | 8.5 | 13.5 | "Referral forms get skipped." | "The usual fix: a form. Nobody signs up to recommend a serum." | a generic "Join our referral program" form, cursor blinking in an empty Name field; it greys out (illustrative) | (none) |
| 4 | turn | 13.5 | 19.5 | "Order #1012." / "His code is already here." | "So ReferRush doesn't ask. Vikram's code came with his order confirmation." | Vikram's phone: Aura order confirmation #1012 → WhatsApp from Aura: "Your code: RRVIKRAM", his link, "Share with friends" (C1, C2, C4, C5) | notification, held beat |
| 5 | proof | 19.5 | 25.5 | "₹200 off for Aashta." | "He was answering the question anyway. Now his answer comes with two hundred off." | tap Share → message pre-filled (C6) → sent into "Cousins 🌸"; Aashta: "₹200 off?? ordering" | tap, message-out |
| 6 | proof | 25.5 | 30.5 | "Aashta orders." / "₹150 for Vikram." | "She orders. He earns a hundred and fifty. Nobody filled anything in." | Aashta's checkout: RRVIKRAM applied, ₹1,099; cut to Aura's dashboard, Referrers: Vikram · 1 referral (C8, C11) | click, tick |
| 7 | payoff | 30.5 | 35.0 | "Now Aashta has her own code." | "Which means Aashta now has a code of her own." | hold: a new row lands under Vikram's: Aashta · RRAASHTA · 0 (C1, C8) | tick, then silence |
| 8 | payoff | 35.0 | 39.5 | "Every order ships with a salesperson." | "Aura still isn't in this chat. It doesn't need to be." | back to "Cousins 🌸", the opening frame, changed: "used Vikram's code 🙌", "Aashta send me yours" | message pop |
| 9 | payoff | 39.5 | 42.5 | "India recommends. ReferRush pays." | "ReferRush. India recommends. ReferRush pays." | chat softens; lockup with the end line | chime on the mark |
| 10 | cta | 42.5 | 46.0 | "Get started at referrush.com" | "Get started at referrush dot com." | Get Started button + referrush.com, held | pop |
```

What changed and why:
- The hook is a moment (a recommendation happening), not a company profile; context ("Aura is a
  brand, its customers recommend it") is carried by the scene itself.
- Want/obstacle/stakes in beats 2–3, in the founder's terms; the product enters at 13.5 s as
  the turn ("So ReferRush doesn't ask"), and "no signup" is shown, not announced.
- The VO never describes the UI; it gives motive ("He was answering the question anyway"),
  consequence ("Nobody filled anything in") and the callback.
- Escalation ends on a five-second moment (Aashta becomes a referrer too), then the callback to
  the opening chat. The settings tour (timing, channels) is cut: one mechanism per film.
- 46 s instead of 65 s, because every joint is a "but" or "so".
