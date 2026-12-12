# Design system — "The house that stays lit"

## Positioning
- Type: independent creative case study (portfolio), not an E-Sam corporate site.
- Audience: business owners, marketing and brand leads, agencies, renewable-energy firms.
- Intended impression: a studio that can direct a story, not only generate footage.
- Visual thesis: a night-time publication. Dark pages, one warm light; the site turns on the film's own light-versus-dark contrast.

## Colour roles (css/tokens.css; working values, not official E-Sam standards)
| Role | Value | Used for |
|---|---|---|
| Ink / page | #07090C / #0C0F13 | cinematic and publication surfaces |
| Paper | #F3F6F5 | reading surfaces (opportunity, craft) |
| Forest | #122F25 | studio voice: product, closing, headings on paper |
| Navy | #07194A | E-Sam brand context: future directions |
| Royal | #16449B | emphasis and focus ring on paper |
| Cyan | #39C6D8 | editorial frame, numbering, progress |
| Green | #69C943 | energy emphasis, dark surfaces only |
| Gold | #F2A51A | "the light is on": the boy's question, the switch, focus on dark |

## Type
- Display: League Gothic (condensed, uppercase). Scale tokens `--t-hero`, `--t-xl`, `--t-l`, `--t-m`.
- Reading: Manrope 300–800, 16px body, 1.65 line height, measure about 34rem.
- Metadata: IBM Plex Mono 12px, uppercase tracking for folios, labels and timecodes.
- All self-hosted, SIL OFL (licences beside the font files).

## Grid, spacing, shape
- 12 columns from 900px, 4 below. Gutter `--gutter`, page margin `--margin`, max width 90rem.
- 4px spacing base. Section rhythm `--section-y`.
- Square edges and hairlines. No rounded cards.
- Breakpoints: 600, 900, 1100px (plus 1600px for the closing wordmark).

## Images
- Film frames at native ratio (16:9) unless cropped to remove burned-in captions or logo overlays.
- Full colour throughout: warmth is the story, so no global filter. No image is stretched or regenerated.
- Continuity plates are square, same subject in three separate shots, labelled with timecode.

## Composition: one idea per section
Cover (full bleed) · Opportunity (offset photo, bleed) · Film (single stage) · Story (cyan-framed spread, varied image scale) · Product (capture → convert → store) · Craft (ledger and continuity plates) · Directions (typographic index) · Closing (signature).

## Components and states
| Component | States |
|---|---|
| Button, text link, timecode cue | default, hover, focus-visible |
| Contents menu | closed, open, current chapter; Esc closes and returns focus |
| Grid switch | on / off (`aria-pressed`); hidden without JS, both frames then shown |
| Transcript | closed / open (native `details`) |
| Video | native controls; fallback download link |

## Motion
One reveal (rise and fade, 900ms), slight cover drift, one automatic "grid cut" (1.4s after first view). No scroll hijacking, no loops, no autoplaying media. `prefers-reduced-motion` removes all of it.

## Anti-patterns
Rounded card grids, icon rows, glass effects, gradient decoration, badges, invented statistics or endorsements.
