# Current Project Design System

When building a resume site in another project, reproduce this structure, visual language, and motion behavior unless the user gives a different brief. This is a visual and interaction contract, not a loose moodboard. Content may change; page roles, hierarchy, spacing rhythm, and animation behavior should remain recognizably the same.

## Fidelity mode

If the user supplies the reference URL `https://my-bk-d8gon4ny6cf9d3cdb-1316867316.tcloudbaseapp.com/` or says “match the current project”, enter fidelity mode:

- Implement all route roles and section order below before adding custom sections.
- Reuse the same shell geometry, dark hero treatment, card density, teal accent, and transition timings.
- Do not replace the structure with a generic resume template, a dashboard, a marketing landing page, or a full-screen hero.
- If the resume has fewer items, keep the section and show only the available content; do not invent filler content.
- Compare the result at desktop and mobile widths against this contract before presenting the local preview.

## Page architecture

The site uses one shared app shell:

```text
App shell
├── sticky Header, 64px minimum height
├── animated main route surface
└── Footer
```

The required public routes are:

```text
/                 Home
/archive          Notes archive
/post/:slug       Note detail
/about            About / resume
*                 Not found
```

### Home (`/`)

Keep this order:

1. **Dark personal hero**: a restrained near-black panel with a thin border, small teal status dot and uppercase capability line, large display name, two-line positioning summary, up to eight skill chips, and one primary `阅读笔记` action.
2. **Three capability columns**: a horizontal three-column section separated from the next section by a thin rule. Each item has a teal numbered index (`01`, `02`, `03`), a concise title, and a short description with a teal left rule.
3. **Latest notes**: heading `最新笔记`, supporting line, `查看全部 →` link, then exactly the newest three note cards in a three-column grid on desktop and a single column on mobile.

The hero is the first viewport signal, but it is compact: do not make it a full-screen landing page or add an image-led marketing hero.

### About (`/about`)

Use a two-column layout at large widths, `1fr + 320px`:

- Main column: one bordered surface containing an `About` eyebrow, page title, lead paragraph, then `个人介绍` and `工作经历` sections.
- Experience items are small bordered rows with organization and role on the left, date range aligned right on desktop, and natural wrapping on mobile.
- Sidebar: three separate compact surfaces for `核心能力`, `关注方向`, and `联系方式`; sidebar sticks below the header on desktop and becomes a normal vertical flow on mobile.

### Archive (`/archive`)

Use a centered content column with maximum width around 1024px:

1. `Notes` eyebrow in a light teal label.
2. `笔记库` title and one-line explanation.
3. Horizontally scrollable category tabs with `全部` first; active tab is solid teal with white text, inactive tabs are neutral and bordered on hover.
4. Vertical list of bordered note cards. Each card shows category, date, reading time, title, and two-line description.
5. Bottom status text: `继续向下滚动加载更多` or `已展示全部笔记`.

Load 10 items initially and 10 more near the bottom. Preserve the selected category and list scroll position when returning from a note.

### Post (`/post/:slug`)

Use a centered article column with maximum width around 896px:

1. A compact bordered `← 返回` button above the article.
2. One bordered article surface with metadata row, title, description, and Markdown body.
3. Entering a detail route always starts at the top instantly.
4. Returning with browser back or the detail back action restores the exact prior archive/home scroll position instantly, without a visible scroll animation.

## Shell geometry

- Main container: `width: 100%`, maximum width around `1152px`, horizontal padding `20px` on mobile and `32px` from the small breakpoint upward.
- Header: sticky at the top, `z-index` above content, minimum height `64px`, thin bottom border, translucent background with backdrop blur.
- Header left: a 36px square monogram tile, display name, and a small role line hidden on very narrow screens.
- Header center/right: `首页`, `笔记`, `关于`; a separate compact `笔记` action remains visible on the right.
- Main vertical rhythm: home `32px` mobile / `56px` desktop; sections use `36px` to `48px` vertical padding.
- Surface radius: approximately `8px`; borders are 1px and low contrast. Do not use oversized rounded panels.
- Body background: near-white with a very subtle 40px horizontal grid and a fixed white-to-cool-gray overlay. It must remain quiet behind content.

## Color and typography tokens

- `background`: warm white / cool near-white, approximately `#f8fafc`.
- `text`: ink black, approximately `#18181b`.
- `muted`: cool gray, approximately `#71717a`.
- `border`: light gray, approximately `#e4e4e7`.
- `accent`: teal, approximately `#0f766e`; light accent surface approximately `#f0fdfa`.
- Hero surface: near-black, approximately `#09090b`; hero body text uses `#d4d4d8`.
- Sans text uses the existing system stack or Inter-compatible sans. Code uses Fira Code or another readable monospace.
- Headings are semibold with tight but non-negative tracking. Body text is 15px to 16px with 1.65 to 2.0 line height.
- Never make the entire interface teal, purple, dark slate, beige, or gradient-heavy.

## Motion contract

Use motion to clarify route changes and interaction, not as decoration:

- Route surface: `opacity 0 -> 1` and `translateY(8px) -> 0`, `320ms`, cubic-bezier approximately `(0.16, 1, 0.3, 1)`, transform origin at the top center.
- Header links: background/text color transition around `200ms`; underline scales from `0` to `1` in `180ms` from the center.
- Cards and primary actions: on hover move upward only `1px` to `4px`, transition around `300ms`; border and shadow strengthen slightly. No large zoom or bounce.
- Header monogram and buttons may move `-2px` on hover; keep their dimensions stable.
- Scroll restoration: disable native history restoration, write positions by history key, and call an instant `window.scrollTo` before the new route paints.
- Respect `prefers-reduced-motion: reduce` by disabling route and hover animations and leaving content fully visible.

## Responsive contract

- At widths below `640px`, stack the hero content, capability columns, note cards, About layout, and experience rows.
- Keep the header readable: hide the secondary role line if necessary; never allow the name or navigation to overlap.
- Allow category tabs and long code blocks to scroll horizontally, but never let the page itself gain accidental horizontal overflow.
- Keep note cards and surfaces at stable widths; long Chinese/Latin text must wrap naturally.
- Use the same content order on mobile as desktop. Do not hide resume sections merely to make the screenshot shorter.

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

## Acceptance checklist

- [ ] Shared sticky header and footer are present on every public route.
- [ ] Home follows hero -> three capabilities -> latest three notes.
- [ ] About follows main resume surface + 320px sidebar surfaces.
- [ ] Archive has Notes eyebrow, category tabs, 10-item progressive loading, and terminal status.
- [ ] Post has top back action, bordered article surface, GitHub-like Markdown, and readable dark code blocks.
- [ ] New routes start at scroll top; browser back restores the previous position instantly.
- [ ] Route animation is a restrained 320ms fade/8px rise and reduced-motion is supported.
- [ ] Desktop and mobile screenshots show no clipping, overlap, or accidental horizontal page scroll.
