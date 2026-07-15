# Current Project Design System

When building a resume site in another project, reproduce this direction unless the user gives a different brief. This is a practical visual contract, not a reason to copy unrelated code.

## Product character

The site is a quiet, editorial portfolio for an AI product professional. It should feel credible, focused, and easy to scan. Prioritize the resume and notes themselves over decorative marketing sections.

## Layout

- Use a persistent, slim top navigation with the display name and role on the left, primary links in the center or right, and one clear notes action.
- Use a centered content column with a generous maximum width, plus a wider two-column layout only where the sidebar adds real value.
- Keep sections as open page bands or restrained bordered panels. Do not nest cards inside cards or turn every paragraph into a floating card.
- Use a strong first viewport: name, role, concise positioning, and the most useful action should be visible without an oversized hero.
- Separate resume sections with rhythm, whitespace, and small rules rather than heavy decoration.

## Visual language

- Base: warm white or near-white canvas, ink-black headings, cool gray body text, and very light gray borders.
- Accent: one restrained teal or blue-green accent for links, active tabs, focus states, and small highlights. Avoid purple gradients, neon effects, glossy glassmorphism, and large decorative blobs.
- Borders should be subtle, typically 1px. Cards use a small radius, generally 8px or less, with a light shadow only when elevation improves grouping.
- Use one clear display scale for the name and section headings, then a compact body scale with comfortable line height. Do not use viewport-scaled font sizes or negative letter spacing.
- Prefer system sans-serif or the existing project font stack. Keep Chinese and Latin text aligned and readable.

## Content hierarchy

- Name and role: highest visual priority.
- Summary: two to four short paragraphs or a compact lead, with concrete capabilities and domains.
- Skills: compact tags or grouped lists; keep them scannable and avoid a wall of pills.
- Experience: organization, role, date range, and evidence-led description. Long descriptions should wrap naturally without squeezing the date column.
- Notes: latest three on the home page; archive with category tabs and progressive loading; detail pages use GitHub-like Markdown reading styles.

## Markdown detail pages

- Use a readable article width, visible title/date/category metadata, and a clear back action at the top.
- Match GitHub Markdown conventions: strong heading hierarchy, thin heading rules where appropriate, readable paragraphs, lists with visible markers, tables with borders, inline code with a light background, and fenced code blocks with a dark high-contrast surface.
- Code blocks must use a monospace font, preserve whitespace, scroll horizontally on narrow screens, and keep syntax text legible. Never render dark code text on a dark background.
- Links, blockquotes, images, and long URLs must wrap or scroll without causing page-width overflow.

## Responsive rules

- Mobile is a first-class layout, not a scaled desktop. Collapse columns, let navigation wrap or use a compact menu, and keep buttons at least finger-friendly.
- Experience date ranges may move above the company/role on narrow screens. Never force long Chinese or English labels into clipped fixed-width columns.
- The article, tables, and code blocks must remain readable at a narrow viewport. Use `max-width: 100%`, `overflow-x: auto` where appropriate, and stable spacing.
- Verify at a desktop viewport and at a narrow mobile viewport after every substantial content change.

## Avoid

Huge hero banners, stock imagery, loud gradients, excessive rounded pills, dense dashboard chrome, nested cards, decorative orbs, tiny gray text, clipped dates, and invented resume achievements.

