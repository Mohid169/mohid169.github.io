# Maintaining the approved website

The site is plain static HTML and publishes directly through GitHub Pages from `main` at the repository root. No build service or runtime packages are needed. `.nojekyll` keeps the committed HTML as the source of truth.

The current design comes from `mohid-khan-design-handoff.zip`. Edit the homepage in `index.html` and the essay in `writing/the-maturation-of-ambition/index.html`. Keep all essay prose identical to `writing/the-maturation-of-ambition/essay.md`, which remains the editorial reference. The old generator is disabled so it cannot overwrite the approved design.

The homepage uses Besley headings, Libre Franklin body copy, and Amiri Arabic with the handoff's green, cream, and gold palette. The essay uses Source Serif 4 with Besley headings. All three artwork reproductions retain their existing source and permission records in `IMAGE_SOURCES.md`. The trophy photograph uses Getty's official Embed viewer; its provider response is retained in `imran-embed.json`.

The portrait is the same original grey-blazer photograph recovered from the user's Desktop, copied unchanged into `assets/mohid-original.jpg` at 697 × 697 pixels. CSS crops it in the existing portrait frame. No AI enhancement or face generation is used.

The essay's artwork links work without JavaScript. `assets/writing.js` progressively opens them in a native dialog, supporting keyboard focus, Escape, and focus restoration. The retired `assets/writing.css` and original unused images are retained pending cleanup authorization; the new pages do not load the old stylesheet.

To add an essay, create `writing/<slug>/index.html`, link it from the homepage's Writing list, and replace the temporary single-essay redirect at `writing/index.html` with an index when there is more than one essay. Do not run the old generator.

Preview with `python3 -m http.server 8000`, then visit `http://localhost:8000/`. Review artifacts belong in the ignored `previews/` directory.

## Release verification

Checked desktop and mobile renderings against the handoff screenshots at 1440px and 390px; the full homepage dimensions match both references. Also checked 320px, 768px and 1024px for overflow and a one-line name. Confirmed exact essay prose preservation, all local resources and anchors, email construction, footnotes and return links, native artwork enlargement and focus restoration, and the responsive Getty viewer. Automated axe checks for WCAG 2 A/AA and 2.1 AA found no violations on homepage or essay at desktop and mobile widths. External editorial and academic links retain the approved URLs; some external providers block automated verification.
