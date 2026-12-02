# Changelog: ezraanderson.org


## 2026-12-02: Optional polish after the 77/100 pass

- Mobile sticky bar background is solid `#0d1410` instead of a translucent rgba.
- Hero portrait crop starts 160px higher so the cap has room under the rounded corner.

## 2026-12-02: Recheck punch list (72/100, no blockers)

Applied the critique bot's exact tweaks from `/workspace/audits/ezraanderson/recheck-changes.md`:

1. Final CTA is one link: "Not ready yet? Get a short overview →" (no nested anchors, no leftover rarr;).
2. Hero gold line uses non-breaking spaces so "what you sell." stays together.
3. Sticky bar padding is 16 px on the sides; `body.has-sticky` bottom padding is `112px + safe-area`. Hide-on-final-band logic is unchanged.
4. `/book/` hides "Loading times…" as soon as the Calendly iframe appears (MutationObserver), not only on the postMessage. Track `calendar_loaded` once. 8-second fallback stays.
5. Text links (`.small`, `.legal`, `.disclaimer`, `.sub-link`, `.consent`, `.card`, `.lead`) have a 44 px min-height.
6. In-page anchors `#how`, `#pay`, `#process`, `#about`, `#faq`, `#top` have `scroll-margin-top: 88px`.
7. On viewports under 700 px the proof strip is a centered column with no leftover left rules.
8. `site.config.json` uses empty strings for missing values (no placeholder token syntax). `robots.txt` disallows `/site.config.json`.
9. Optional: hero portrait `object-position: 50% 20%` for a little more headroom. `/404.html` already has `noindex,follow`.

## 2026-12-02: Rebuild as a fiber sales recruiting site (launch mode)
Built from the Website Audit brief (`/workspace/audits/ezraanderson/site-builder-brief.md`, audit score 38/100). Ezra approved the rebuild and publish on Dec 2, 2026.
The previous site is saved as the tag and branch `backup-pre-rebuild-2026-12-02`.

### (a) Changes mapped to audit findings
| Audit finding | Fix |
|---|---|
| 1. No way to book: every CTA went to a 14-field Jotform in a new tab | All CTAs go to `/book/` in the same tab: 2 questions, then the Calendly "Intro Call" embed, then confirmation. The Jotform is no longer linked anywhere |
| 2. No employer or product named; fiber was 1 of 4 paths | Page leads with C Spire fiber, summer 2027, commission pay. Other paths are one FAQ line (`showOtherPaths`) |
| 3. Vague hero, photo 1,300 px below the fold | New H1/subhead/CTA; portrait beside the copy on desktop. CTA bottom at y=668 of 900 on desktop, y=517 of 844 on a 390 px phone |
| 4. No pay, hours, training or proof | "The job, honestly" cards, "How you get paid" statement, 3-step process, FAQ. Items with no real content yet are left out (see below) |
| 5. "Explore the team" opened a ChatGPT login (401) | Removed, with the "W" emblem block |
| 6. No favicon, OG, canonical, robots, sitemap, 404 | All added (`favicon.svg/.ico`, `apple-touch-icon.png`, `og-image.png` 1200x630, canonical + OG + Twitter on every page, `robots.txt`, `sitemap.xml`, `404.html`) |
| 7. 10 to 14 px text | Minimum 13 px anywhere; nav 15 px; all tap targets 44 px or more |
| 8. Georgia + Impact + Google Fonts @import | Only Oswald 600 and DM Sans (variable 400 to 700), self-hosted woff2 with fallback metrics. Homepage makes zero third-party requests |
| 9. CLS 0.113 mobile | Explicit image sizes, fixed-height calendar box, metric-matched fallback fonts |
| 10. 545 KB portrait | Removed. Hero is a 4:5 crop: 71 KB (800w WebP), 111 KB (1200w WebP), 105 KB JPEG fallback; About photo 38 KB WebP |

### Launch mode: what is hidden until Ezra sends real content
Flags in `site.config.json` are all off for proof strip stats, team, reviews, pay numbers, welcome video and day-in-the-life. Also left out because the facts are missing: city/region in the eyebrow, hours, territory, training detail, pay table rows, contact email/phone/socials, the C Spire footer disclosure, and the "stay in touch" form. `scripts/build.py` drops any part whose config value is empty; `node scripts/check-placeholders.js` fails if a placeholder token reaches any public file (run it before every push; GitHub Pages here deploys straight from `main`, so there is no workflow step). Missing values in `site.config.json` are empty strings, not token marks.

### (b) Ezra action items (Appendix A)
- Confirm the Calendly link and event (Intro Call, 10 min). Account timezone is America/Denver; check availability hours.
- In Calendly: set confirmation to redirect to `https://ezraanderson.org/booked/` with "pass event details" (if the plan allows); add 24 h and 2 h reminder emails and a no-show follow-up (Workflows); rename the custom question to "Anything you want me to know before we talk? (optional)". The site prefills it with the screening answers.
- Exact relationship to C Spire, permission to use the name, and footer disclosure wording.
- City/region of hiring, start and training dates.
- Phone number you call from, contact email, Instagram/TikTok URLs.
- Pay structure (commission per sale, bonuses, draw, payout timing, costs reps cover); typical results only with compliance sign-off.
- Hours/days, territory and lead process, training length/format, requirements (car, license, background check).
- 4+ real photos (training, field, close, team) and another portrait if available.
- Rep quotes with consent, any real third-party reviews, substantiated team stats.
- Optional 60 to 90 s welcome video for `/booked/`.
- Privacy policy, call/text terms and earnings disclaimer text from counsel (current pages are short factual interim notices).
- Keep or drop the pest control / B2B / insurance line (D2).
- Overview text for not-ready visitors and a Jotform "Stay in touch" form (Email + optional mobile).
- GA4 ID or approval for Plausible. Until then, events go to `window.dataLayer` only.

### (c) [CONFIRM] copy for Ezra's sign-off
- Hero subhead: "I'm Ezra. I'm building a team to sell C Spire fiber for summer 2027, with training and commission pay. Book a 10-minute call and we'll see if it's a fit."
- Proof line: "Selling C Spire fiber internet" (relationship wording).
- "The reality" card: "Expect a lot of 'no.' You'll deal with weather, long days on your feet, and a ramp-up period before sales come steady."
- Filter line: "This probably isn't for you if you need a guaranteed paycheck every week, or you don't want to talk to strangers."
- About H2 "I've worked the doors. Now I lead a team." and the second About paragraph.
- FAQ "Do I need experience?" (based on the old form's "No sales experience required") and "What do I need to start?" (18+, transportation asked on the call).
- FAQ "Do you only sell fiber?"
- Process steps 2 and 3 bodies: "If we both want to keep going, we set it up on the call." / "You learn the job before you're on your own."
- Consent line on `/book/` and `/sms-terms/` (based on the old form's "I agree to be contacted by call or text about this opportunity"): needs counsel review.
- Interim `/privacy/` and `/earnings-disclaimer/` text.

### (d) Testimonial request template (not on the site)
"Hey {name}, can I quote you on a few sentences about how you got started, your first month, and what surprised you? I'll only show your first name and last initial, and your photo if you say yes."

### Editing
Change copy in `scripts/build.py`, values and flags in `site.config.json`, styles in `assets/css/site.css` (inlined at build). Then run `python3 scripts/build.py && node scripts/check-placeholders.js` and commit.
