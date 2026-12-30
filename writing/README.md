# Writing

This is a static GitHub Pages site. Generated HTML is committed; deployment needs no build service, dependencies, or JavaScript to read the essays.

## Editing and adding essays

1. Edit `writing/<slug>/essay.md`. The first title, subtitle, byline, and horizontal rule are the source header. Prose begins after that rule. Keep the supplied source intact; image directives are replaced during rendering.
2. Keep title, subtitle, author, display month, and actual publication day in `writing/essays.json`. Add future essays here in newest-first order and create their Markdown files.
3. Run `python3 scripts/build_writing.py` from the repository root. This updates the essay pages, `/writing/` index, and the marked Writing block on the homepage. Reading time is estimated at 230 words/minute, excluding references and image directives.
4. Preview with `python3 -m http.server 8000` and open `http://localhost:8000/writing/`.

The small renderer supports the Markdown used by this essay: paragraphs, second-level headings, italics, a literary blockquote, and numbered footnotes. It deliberately does not require a Markdown package. Add new image directives and verified credits to `IMAGES` in the build script. Shared editorial styling and progressive enhancements live in `assets/writing.css` and `assets/writing.js`. Linked artwork files remain accessible without JavaScript; with JavaScript they open in a native modal dialog supporting Escape, keyboard focus containment, and focus restoration.

The existing homepage retains Cormorant Garamond and DM Mono. Essay body copy uses Source Serif 4 in genuine regular and italic faces via the same Google Fonts mechanism already used by the portfolio. No runtime packages were added. Desktop text is 21px in a 680px column; mobile text is 19px, with wider uncropped painting reproductions.

See [image sources and permissions](IMAGE_SOURCES.md). Preview screenshots are review artifacts in `/previews/`, not page assets.

## Review performed

Reviewed rendered Chrome screenshots at 1440px desktop, 820px tablet, 390px mobile and 320px mobile. Confirmed no horizontal overflow, correct font loading, all local links and image files, footnote navigation and return links, keyboard mobile navigation, native modal opening/closing and focus restoration. Verified the rendered prose and headings against the Markdown source after removing only directives and formatting. Automated axe WCAG 2 A/AA and 2.1 AA checks found no violations on the Writing index and essay at desktop and mobile widths; this is an automated check, not a claim of complete accessibility certification.

`.nojekyll` tells GitHub Pages to serve these committed files directly. Publication is through the existing `main` branch/root configuration.

The Writing index and homepage use square, clickable essay covers with captions and metadata below. The shelf grows from one to three columns with the viewport. On the homepage, Writing follows About, followed by Experience and then Technical Skills. Existing biography, experience, research, education, publications and quotations are preserved.
