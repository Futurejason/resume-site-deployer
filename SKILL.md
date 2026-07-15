---
name: resume-site-deployer
description: Read a user-provided resume, map verified resume facts into an existing portfolio frontend, preserve its visual system, validate responsive rendering, and deploy the static site to Tencent CloudBase. Use when a user asks to turn a PDF, DOCX, Markdown, or text resume into a personal website, update an existing resume site, or publish the result.
---

# Resume Site Deployer

Use this skill for the complete workflow: resume analysis, content mapping, frontend implementation, local HTML preview, user confirmation, browser verification, and CloudBase deployment. Treat the repository as the source of truth and keep the implementation reusable for later resume updates.

## Workflow

1. **Identify inputs and boundaries**
   - Require the resume path and target project path. Infer the framework from `package.json`; do not scaffold a new app unless the user approves it.
   - Read project rules, `README`, deployment docs, current config, routes, and the existing home/about/header components before editing.
   - Preserve user changes. Do not read or modify unrelated directories. Never depend on UEE content unless the user explicitly provides it as the resume source.

2. **Extract and normalize the resume**
   - PDF: use the available PDF runtime or `scripts/extract_resume.py`; render pages when text order or visual layout is ambiguous.
   - DOCX: use the available document runtime or the helper script. Markdown/text: read directly.
   - Build a compact fact map: display name, headline, contact, summary, skills, work history, projects, education, achievements, dates, links, and languages.
   - Separate explicit facts from inferred copy. Do not invent employers, metrics, dates, links, or credentials. Preserve the user's explicitly requested display name even if the source filename differs.
   - If facts conflict or a required section is missing, stop at that decision point and ask the user; do not silently guess.

3. **Reuse the current product and visual system**
   - Map the fact map into existing data/config and page components first. Keep the project's existing routing, markdown model, typography direction, color tokens, and interaction patterns.
   - Always load `references/design-system.md` when generating a site. It is the executable contract for the reference project's route structure, section order, shell geometry, colors, typography, responsive rules, scroll behavior, and animation timings. Do not reduce it to a generic “minimal portfolio” description.
   - Refine layout only where the new content causes overflow or hierarchy problems. Maintain a restrained, high-quality portfolio presentation: clear hierarchy, readable line length, stable cards, responsive mobile layout, and complete content.
   - Check all user-facing states: loading, empty, error, long text, mobile navigation, post/detail routes, and external links.
   - Before local preview, run the design-system acceptance checklist and fix structural or motion mismatches before asking the user to review.

4. **Generate a local preview before deployment**
   - Finish the page implementation and production build before touching CloudBase.
   - Produce a locally openable HTML preview. Prefer the built `dist/index.html`; if the app needs client-side routing or asset serving, start the project's local static server and provide its local URL. Do not claim that a `file://` preview works when the app requires module loading, routing, or asset requests.
   - Show or provide the local preview to the user and wait for confirmation. The user may request content or layout changes at this stage; apply them, rebuild, and show the preview again.
   - Treat this as a hard gate: do not deploy until the user confirms the local result, unless the user explicitly asks to skip review and deploy immediately.

5. **Configure deployment once the preview is accepted**
   - Prefer the repository's deployment helper. For this project use `packages/frontend/scripts/deploy-static.sh` and a local ignored `packages/frontend/deploy.config.sh`.
   - Required CloudBase parameters are `CLOUDBASE_ENV_ID`, `BUILD_COMMAND`, `DIST_DIR`, and `SPA_ROUTES`. Keep credentials out of source control.
   - For a generic static frontend, build first, ensure `dist/index.html` exists, prepare `index.html` fallbacks for client routes, then run `tcb hosting deploy <dist> -e <env-id>`.
   - If any CloudBase information is missing, ask only for the missing value or authorization at this point. Preserve the generated local result and resume deployment after the user supplies it; do not restart resume analysis or page generation.

6. **Validate before and after publishing**
   - Run the project's build command and fail on missing `dist/index.html` or build errors.
   - Inspect the rendered page at desktop and mobile widths. Verify the name, summary, contact, work history, and main navigation; check overflow, broken assets, deep links, and browser console errors.
   - After deployment, request `/`, every SPA route, and a representative asset. Confirm successful responses and report the public URL.
   - Retry a fix at most three times for the same failure. Then report the exact blocker and the command or authorization needed.

## Authorization and User Checkpoints

Ask the user to interact only when the next action cannot be completed safely:

- Resume ambiguity: conflicting identity, dates, or sensitive information.
- Material design decision: a new layout or content change outside the current visual system.
- CloudBase authorization: `tcb login`, environment selection, missing permissions, expired session, or a paid/custom-domain requirement.
- Local preview acceptance: always wait for confirmation before deployment unless the user explicitly opts out.
- CloudBase information: ask for a missing environment ID, login, permission, visibility, or domain value only after the local preview is ready.
- Final acceptance: if deployment succeeds but the user requested a private/public choice that is not explicit.

Do not switch to another hosting provider to bypass a CloudBase blocker. State the blocker, preserve local work, and resume after authorization.

## Project-Specific Fast Path

For the current project:

```bash
cd /Users/liuyang/Desktop/ai/my-ali/packages/frontend
cp deploy.config.example.sh deploy.config.sh  # only on first setup
# Set CLOUDBASE_ENV_ID and SPA_ROUTES in deploy.config.sh.
./scripts/deploy-static.sh
```

The helper builds the Vite app, prepares deep-link fallbacks, uploads to CloudBase, and prints the public URL. The normal sequence is: build -> local preview -> user confirmation -> configure missing CloudBase values -> deploy. Consult `references/cloudbase.md` for generic projects and `references/portable-usage.md` for other AI tools.

For the visual target and responsive rules that other projects must follow, consult `references/design-system.md` before writing page components.

## Completion Report

Return: source resume, project path, extracted sections, changed files, build result, browser checks, CloudBase environment/public URL, and any remaining limitation. Keep the report factual and concise.
