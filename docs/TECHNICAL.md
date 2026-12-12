# Technical summary

## Structure
    index.html
    css/tokens.css      design tokens and fonts
    css/base.css        reset, type utilities, grid
    css/components.css  masthead, actions, switch, transcript, motion
    css/sections.css    one block per section, replaceable independently
    js/main.js          progressive enhancement only
    assets/             img (responsive WebP), video, fonts
    tools/build-assets.py  rebuild assets from the film + case-study deck
    tools/build-html.py    regenerates index.html (optional; skip if you edit the HTML by hand)

## Media
- Stills were taken from the finished film; inverter, battery and end card come from the deck.
- Video: stream copy of the supplied MP4 with the index moved to the front (`+faststart`). Not re-encoded.
- `preload="none"`: the video is not downloaded until the visitor presses play or a timecode.

## Decisions
- No framework: one page of mostly static editorial content.
- Built from scratch: no previous website source was supplied.
- No contact details are added. (The supplied end card and the film contain E-Sam's.)

## Assumptions
- The two visual references named in the addendum were not supplied; its written description was followed.
- Captions in the film are burned in, so no separate caption track is added; a text list of the on-screen captions is provided.
