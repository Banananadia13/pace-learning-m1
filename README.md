# PACE Learning · Module 1 trial

Internal trial of PACE Health's Module 1, **Client-Centred Care**: the PACE Learning hub and its six interactive workshops.

**Open it:** https://banananadia13.github.io/pace-learning-m1/

## For trial participants

1. Open the link and press **Get started**. Type your name and choose your role.
2. **My journey** shows your next step. Press **Start** or **Continue** to open a workshop.
3. Each workshop takes about an hour. Use **My journey** at the top left to go back at any time; you can stop and come back.
4. A workshop is marked complete when you pass its end-of-session check (80% for Sessions 1–4; two or more stars on the Session 5 check; choosing your clinic action in Session 6).
5. When all six are complete, your Module 1 certificate preview appears.

Your name and progress are saved **in this browser on this device only**. Nothing is sent anywhere, so use the same browser each time. If you share a computer, use **Edit name → Start fresh on this device** when you finish.

All clients in the workshops are fictional. Please do not type real client details into any free-text box.

## What's here

| Path | What |
| --- | --- |
| `/` | PACE Learning hub: welcome, My journey, Module 1 page, workshop pages, certificate |
| `/s1-bps/` | Session 1 · Biopsychosocial care |
| `/s2-pain/` | Session 2 · Explaining pain |
| `/s3-symptoms/` | Session 3 · Symptom modification |
| `/s4-mi/` | Session 4 · Motivational interviewing |
| `/s5-exercise/` | Session 5 · Building capacity |
| `/s6-together/` | Session 6 · Putting it together |

The Understanding Pain app is linked from Sessions 2 and 5 and lives at its own address. It is not part of this repository.

## Brand

Styled to the Pace Health Digital Guidelines 2025: Navy, Light Blue, Ecru and the supporting palette; Satoshi Bold and Medium; the Pace Health wordmark in the header; the brand's gestural figures on the welcome page. Satoshi is © Indian Type Foundry (Fontshare licence) and is embedded in each page. `tools/brand/` holds the brand layer and the script that applies it.

Two functional exceptions to the palette, for safety and accessibility: a red for "stop / refer" states, and darker ink tints of peach and bright blue wherever text must meet 4.5:1 contrast.

## Notes for the build

- Static files only: no build step, no server, no tracking. Fonts load from Google Fonts.
- Each workshop has a small script (`window.PACE_WORKSHOP` + bridge) that records "opened" and "complete" in `localStorage` under `pace-learning-progress-v1`. The hub reads that key. This is a stand-in for PACE's backend; see `docs/HANDOVER.md` in the platform plan.
- Owner: Aidan (program lead), PACE Health.
