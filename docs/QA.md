# QA record (12 December 2026)

## Run
- Headless Chromium at 1440×900, 1280×800, 1024×768, 768×1024, 390×844, 360×740:
  no horizontal overflow or clipped headings, no console errors or warnings, no failed requests,
  visible links/buttons/summaries at least 43px tall.
- Screenshots reviewed visually; faults found were fixed (mobile headline breaks and cover edge,
  reveal crop on mobile, repeated poster image, covered caption, header bleed-through, tablet product crops).
- axe-core (WCAG 2.0/2.1 A, AA, best practice) at 390 and 1440: 0 violations.
  It left colour-contrast (text over images), link-in-text-block and video-caption for manual review.
- Token contrast pairs calculated: 6.9:1 to 18.3:1.
- Keyboard: Contents opens, tabs into the list, Esc closes and returns focus.
- Timecode link seeks and plays (1920×1080, 69.8s). Grid switch auto-cuts once and toggles.
- Reduced motion: nothing hidden, no auto-cut. JavaScript off: content visible, native video controls.
- 45 local asset references resolve; in-page anchors resolve; one h1; all images have alt text.
- First load at 390px: about 470 KB in 14 requests; video not fetched.

## Not tested
- Safari, Firefox, Edge, real phones or tablets, screen readers, Lighthouse, a live host.
- The film's audio was not listened to. The caption list reflects on-screen text only, so it may not
  cover all spoken or sound content (WCAG 1.2 needs a listen-through).

## Observed in the supplied film (not altered)
- About 1:07 to 1:10 is blank white.
- Green block over the E-Sam wordmark around 0:43 and 1:01.
- From about 0:43 to 1:01 the brand appears twice (logo top left, wordmark top right).
- Captions write the name as "E-sam" and "E Sam", and use "neighbors".
