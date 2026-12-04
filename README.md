# ATC website prototype

Static HTML/CSS prototype of the Adamas Tech homepage, built from Figma
"ATC Website Revamp" (file `IldSD5373EYodtZ2XH17uk`, frame `9293:4`, 1567px artboard).

## Run

```bash
python3 -m http.server 4173 --directory /Users/work/code/atc-website
```

Open http://localhost:4173. After editing any section, rebuild `index.html`:

```bash
python3 build.py
```

## Folds

Each fold is a self-contained file in `sections/` (its own `<style>` + markup, class names prefixed per fold).
`build.py` concatenates them in filename order into `index.html`. Shared tokens and buttons live in `base.css`.

| # | Fold | File | Anchor | Figma node |
|---|------|------|--------|------------|
| 01 | Hero and navigation | `01-hero.html` | `#top` | 9293:744 |
| 02 | Latest stories (featured + 3) | `02-latest-stories.html` | `#stories` | 9294:19 |
| 03 | Partners & certifications (compact strip, not a full-screen fold) | `03-partners.html` | `#partners` | 9368:26 |
| 04 | Our services (tabbed product panel) | `04-services.html` | `#services` | 9392:26 |
| 05 | Industries (track list + featured and next-industry cards) | `05-industries.html` | `#industries` | 9391:26 |
| 06 | Products & solutions | `06-solutions.html` | `#solutions` | 9471:2821 |
| 07 | Case studies (client outcomes) | `07-outcomes.html` | `#case-studies` | 9471:2801 |
| 08 | Why organisations choose Adamas (About + Why merged: bento) | `08-about.html` | `#about`, `#why-adamas` | 9471:2848 |
| 09 | Tech excellence (accordion) | `09-excellence.html` | `#excellence` | 9471:2883 |
| 10 | Contact (gradient panel + glass cards + form) | `10-contact.html` | `#contact` | 9471:3277 |
| 11 | Footer | `11-footer.html` | `#footer` | 9530:4237 |

Removed in review: "Latest perspectives" (Figma 9294:28) — its articles now sit in fold 02; and "Events & insights" (9294:27), removed in the Figma revamp (9367:26). Both files are kept in `sections/_removed/`. Global presence (map + offices) was removed from the Figma frame on Dec 4 and is kept in `sections/_removed/10-presence.html`.
Fold order follows the Figma wrapper "Adamas Tech — v2 prototype (1440)" (9367:26).
Files are numbered in page order; to reorder folds, renumber the files and rebuild.

## Design language v2 (review: modelled on bdemerson.com, font kept as Inter)

- Folds alternate **light** (white) and **dark** panels: add `is-dark` to a `section.fold` and base.css draws a rounded
  near-black panel inset from the window edge. Dark: hero, 04 Services, 06 Outcomes, 09 Why Adamas, 11 Presence, footer.
- Centred section headers: `.sec-head` > `.sec-title` + `.sec-sub` (Industries and About stay left-aligned, as in the reference).
- Buttons: `.cta` (blue gradient in a soft ring + white square with the `#pix` pixel arrow), `.cta--light`, `.cta--soft`.
- Cards: `.card` (white, white→blue gradient border, layered shadow) on light folds; `.card-dark` (glass) on dark folds.
- Nav: fixed dark-glass bar with a white logo; hides while scrolling down, returns on scroll up.
- Deliberately not used (earlier review decisions): chips above headings, grid-line patterns, grey/gradient page backgrounds.
- The previous version is kept in `_versions/v1-before-redesign/` (copy its `base.css`, `app.js` and `sections/` back to restore).

## Layout rules (agreed in review)

- **One fold = one screen.** Every fold except the footer is exactly the viewport height (`.fold` in `base.css`),
  content centred, sizes scaling with `vh` so it fits from 1280×720 up to 1920×1080.
- **One page width.** Every fold uses `.container` (max 1307px = Figma nav width), so left/right edges line up.

## Images

- Figma's photo layers only held a low-res screenshot of the page (`assets/figma-atlas.png`), so:
  - Hero, Events (10) and Client outcomes (06) use the HD hero photos; the footer uses the HD logo.
  - 17 slots use **AI-generated** images (`assets/ai-*.jpg`, made with Figma AI in the Adamas Tech team file
    "ATC website — AI image drafts"). They're placeholders for real photography; they show no real people, offices or product UI.
  - The world map (12) has HTML city pins on top of the generated map.
- **Still low-res, waiting on the client:** partner badges (fold 03: AWS Partner Network, Cloudera, SAP Partner Open
  Ecosystem, Google Developers Agency Program) and ISO 9001 / ISO 27001 / CMMI Level 3 marks (fold 11). These are issued to
  Adamas by each programme, so they must come from the client's partner portals / certificates.

## Known gaps

- Desktop/laptop only (1280px wide and up). No tablet or mobile layout yet.
- Hover states are not in the Figma file. They were added for the prototype.

## Design system v3 (UI review, Dec 2026)
See the "DESIGN SYSTEM v3" block in base.css. One background rule (white page; `.is-dark` dark panel or `.is-panel` light-grey panel),
one section title (`.sec-title`, sentence case), three button tiers (`.cta` primary, `.cta--soft` secondary, `.tlink` tertiary),
two cards (`.card` light, `.card-dark` dark, radius 16). About and Why were merged into one fold; Partners is a compact strip;
the footer no longer repeats the office addresses (they live in the Presence fold). Removed folds are kept in `sections/_removed/`.
Partner logos are still cropped from the low-res Figma atlas — replace with HD/SVG files from the client when available.
