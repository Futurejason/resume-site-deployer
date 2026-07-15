# CloudBase Deployment Reference

## Required configuration

| Parameter | Meaning | Example |
|---|---|---|
| `CLOUDBASE_ENV_ID` | CloudBase environment ID | `my-bk-xxxxxxxx` |
| `BUILD_COMMAND` | Production build command | `npm run build` |
| `DIST_DIR` | Generated static directory | `dist` |
| `SPA_ROUTES` | Client routes needing fallback files | `archive about post/example` |

Use a local ignored config file for these values. Never commit CloudBase secrets or tokens.

## Generic command

```bash
npm run build
test -f dist/index.html
tcb login
tcb hosting deploy dist -e "$CLOUDBASE_ENV_ID"
```

If `tcb` is not installed, use the project's approved package-manager invocation for `@cloudbase/cli`. A logged-in session is required. If login or permission fails, ask the user to authorize it and stop deployment.

## SPA deep links

Static hosting must serve the app entry document for client-side routes. Before upload, copy the built root `index.html` into each route directory, or configure the host's history fallback if the environment supports it. Verify both `/` and every route directly after upload.

## Safety

Do not change CloudBase environments, visibility, domains, billing settings, or access policies without explicit user approval. Treat a 401/403 as an authorization checkpoint, not as a frontend bug.

