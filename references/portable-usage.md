# Portable Usage

This skill is intentionally filesystem-based. Copy the whole `resume-site-deployer` directory, or make it available at the tool's skill/rules directory. The target AI tool needs file access, a shell, and a way to inspect PDF/DOCX content.

The workflow has a mandatory review gate: generate a local HTML or local preview URL first, wait for the user's confirmation, and only then deploy to CloudBase. If CloudBase information is missing, pause at deployment and resume after the user supplies it.

## Codex

Place the directory under `$CODEX_HOME/skills/` or reference its `SKILL.md` from the project. Invoke it with:

```text
Use $resume-site-deployer to read this resume, update the current portfolio frontend, validate mobile/desktop, and deploy it to CloudBase: /path/to/resume.pdf
```

## Claude Code

Copy it to `.claude/skills/resume-site-deployer/` or the user's skills directory. Reference `SKILL.md` in the task prompt and require the agent to pause for CloudBase authorization or ambiguous resume facts.

## Cursor, Windsurf, and Kiro

Copy the skill directory into the repository, then add a short rule/steering instruction pointing to `skills/resume-site-deployer/SKILL.md`. The rule should trigger on resume-to-website, resume update, and CloudBase deployment requests.

## ChatGPT Projects or tools without filesystem skills

Paste `SKILL.md` into the project's instructions and attach the resume. Also provide the target repository path and CloudBase environment ID. The agent must still use its own file/PDF/shell tools; this document is a workflow contract, not a hosted integration.

## Minimum user input

1. Resume file path or attachment.
2. Target frontend repository path.
3. CloudBase environment ID, or permission to ask for it during setup.
4. Any explicit display-name, visibility, or design constraints.
