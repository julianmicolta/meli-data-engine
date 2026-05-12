---
name: github-uploader
description: Uploads local codebase to a GitHub repository, initializing git if necessary, creating the remote repo, and pushing the code.
---

# GitHub Uploader

## When to use this skill
Trigger this skill whenever the user explicitly asks to "upload code to GitHub", "push this project to GitHub", "create a GitHub repo for this local code", or any variation of wanting their local workspace synced/uploaded to a new or existing GitHub repository.

## How to use it
When triggered, follow these steps systematically:

1. **Information Gathering**:
   - Ask the user for the desired **repository name** (if not provided).
   - Ask if the repository should be **private or public** (default to private if unsure).
   - Ask for a **commit message** (default to "Initial commit" if not provided).
   - Ask if they want to push to an existing repository or create a new one.

2. **Git Initialization (Local)**:
   - Check if the workspace is already a Git repository (e.g., look for a `.git` folder or run `git status`).
   - If it is NOT a Git repository, use the `run_command` tool to execute: `git init`.
   - Optionally, ensure a `.gitignore` file exists for the project type before adding all files to avoid committing unnecessary artifacts.

3. **Remote Repository Creation**:
   - If a new repository is needed, use the `mcp_github-mcp-server_create_repository` tool to create the repository on GitHub.
   - Note the resulting repository SSH or HTTPS URL. (e.g., `https://github.com/<owner>/<repo>.git`).

4. **Commit and Push**:
   - Use `run_command` to add files: `git add .`
   - Use `run_command` to commit: `git commit -m "<Commit Message>"`
   - If setting up a new remote, rename branch to main (if necessary): `git branch -M main`
   - Use `run_command` to add the remote: `git remote add origin <Repository URL>`
   - Use `run_command` to push the code: `git push -u origin main`

## Constraints
- **Always confirm** the repository visibility (public/private) and the organization/username where it will be created before executing the creation tool to avoid accidental public exposure of private code.
- Ensure the user has the required GitHub authentication set up for command-line pushes (e.g., GitHub CLI or SSH keys). If `git push` fails due to auth, inform the user they might need to configure their Git credentials locally.
- Use `git` through the `run_command` tool instead of MCP tools for local repository manipulation, since MCP file creation won't add files to the local git tree easily.
