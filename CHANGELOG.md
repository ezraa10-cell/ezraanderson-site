# Changelog: ezraanderson.org

## 2026-12-02: Pay details come off the site
Pay is explained only on the call. The Pay section, the related FAQ, the disclaimer page and footer link, and the booking-form question about how the role is paid are removed. Nav no longer has a Pay item. The H1 is unchanged. The word-gate now also blocks the two pay-structure terms.

## 2026-12-02: Cleanup pass (less is more)
Removed reassurance lines and a few extra labels and duplicate buttons, per Ezra. The call button and core wording stay. The word-gate now also blocks the dropped reassurance phrases. See the Site Builder report for the full list of extra cuts.

## 2026-12-02: Full visual reset (copy locked)
Built from `reset-brief.md` on top of 23e7c27 (pre-reset tag `pre-reset-2026-12-02`). Ezra approved rebuilding and publishing this site and confirmed the two copy cuts below.

**Look:** paper #FFF8EE, navy #0F172A, blue #2B3FE0, butter #FFC83D, peach #FFE3C2, orange #FF6A2B on the call button only. Bricolage Grotesque for headlines and Inter for text (self-hosted). Sections alternate paper, navy strip, peach, paper, navy, paper, blue, navy footer. The call button shows above the fold on phones.

**Ezra's rules:** the site is about sales, plain and simple. A banned-terms gate (`node scripts/check-banned-words.js`) fails the build on the old field-sales phrase, the name of the internet product, and a few close variants, in text, alt text, meta tags and file names. The job-description section is removed. The call button, its Calendly link and the `/book/` then `/booked/` flow are unchanged.

### Copy edits (the complete list; everything else is verbatim from 23e7c27)
| # | Where | Edit |
|---|---|---|
| 1 | title | removed the product word |
| 2 | meta description, OG, Twitter, JSON-LD | now: "I'm Ezra. I'm building a sales team for summer 2027, Book a 10-minute call and we'll see if it's a fit." |
| 3 | H1 | "Sell this summer. Get paid on what you sell." |
| 4 | hero lead | now "I'm building a sales team for summer 2027"; the partner company name is removed |
| 5 | proof strip | the third-party-company item is removed; two items remain |
| 6 | About H2 | "I've done the work. Now I lead a team." (Ezra confirmed) |
| 7 | About body | removed the field-sales qualifier before "pest control" |
| 8 | FAQ 1 answer | "Ask me anything on the call." |
| 9 | FAQ "Do you only sell ..." | deleted (Ezra confirmed). This also drops the pest control, B2B and insurance mention |
| 10 | "The job" section | deleted |
| 11 | alt text, file names | neutral |
Also: 404 page line now says "sales team".

### Hidden slots (built, off in `site.config.json`, render nothing)
Pay numbers, rep quotes, team stats, team photos, new portrait, welcome video, city/region, start dates, third-party reviews, contact email/phone/socials.

### Still waiting on Ezra
confirm the pest control / B2B / insurance mention can stay gone (D3), "I've done the work." wording (D4, confirmed), city and dates, pay details (compliance review first), contact details and socials, real photos and quotes, legal text, Calendly redirect to `/booked/` and reminders, phone required in Calendly, GA4 or Plausible ID.

### Editing
Copy: `scripts/build.py`. Values and flags: `site.config.json`. Styles: `assets/css/site.css` (inlined at build). Then: `python3 scripts/build.py && node scripts/check-placeholders.js && node scripts/check-banned-words.js`, commit, push.

## Earlier today
See git history: rebuild with the 2-question booking flow (f764028), punch list (7c9cdaf), polish (23e7c27).
