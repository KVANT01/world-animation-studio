# Security and Publishing Rules

This repository is public. Every committed file is publicly readable and may be copied.

## Source and data protection
- Keep proprietary application source code, private assets, internal documentation, build artifacts, and production data outside this public repository unless the owner explicitly approves a specific file for publication.
- Do not assume minified, bundled, or generated files are safe to publish.
- Never commit API keys, tokens, passwords, private keys, cookies, session data, environment files, or personal/production data.
- Keep credentials in local environment files or an approved secret manager. Commit only redacted examples such as `.env.example`.
- Before every commit or push, inspect the complete changed-file list and the diff. Do not use blind `git add .`; stage only explicitly approved files.
- If a secret or private data is exposed, stop and notify the owner. Deleting it later does not undo the exposure.

## Project scope and permissions
- Work only on WORLD ANIMATION STUDIO and this repository: `KVANT01/world-animation-studio`.
- Do not access or modify other projects or repositories as part of this task.
- Do not change repository visibility, permissions, branch protections, secrets, billing, or deployment settings.
- Do not run GitHub Actions or other CI workflows; preserve the available free minutes.
- Do not merge, publish, or deploy without the owner's explicit approval.
- Do not delete files, rewrite shared history, or force-push without explicit approval.
- If unsure whether a file is safe to publish, do not commit or push it. Keep it local and ask the owner.
