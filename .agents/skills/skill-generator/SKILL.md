---
name: skill-generator
description: Generates new skills for the Antigravity agent based on user requirements. Use when the user asks to create a new skill, add a new persistent capability, or scaffold a skill.
---

# Skill Generator

## When to use this skill
Trigger this skill whenever the user explicitly asks to "create a new skill", "build a skill", "add a new capability", or requests that you learn how to do something permanently by scaffolding a skill.

## How to use it
When generating a new skill, follow these steps exactly:

1. **Understand the Requirement**: Clearly identify what the new skill should accomplish, the triggers for when it should be used, and the constraints it must follow. Ask clarifying questions if the request is ambiguous.
2. **Create the Directory**: Create a new directory for the skill under `.agents/skills/<skill-name>/` in the current workspace. The `<skill-name>` should be lowercase, using hyphens for spaces (kebab-case).
3. **Create the `SKILL.md` File**: Inside the new directory, create the core `SKILL.md` file.
4. **Write the Content**: The `SKILL.md` must contain the following:
   - **YAML Frontmatter**: This is mandatory.
     ```yaml
     ---
     name: <skill-name>
     description: <A concise 1-2 sentence description>
     ---
     ```
   - **Title**: `# <Skill Name>`
   - **When to use this skill**: A section clearly describing the conditions or user prompts that should trigger the skill.
   - **How to use it**: A step-by-step guide on what actions the agent should perform.
   - **Constraints**: Critical rules or limitations the agent must strictly adhere to.
5. **Auxiliary Files (Optional)**: If the skill requires custom scripts (Python, Node, bash) or templates, create them alongside the `SKILL.md` in the skill's folder and reference them in the "How to use it" section.

## Constraints
- **NEVER** omit the YAML frontmatter in the generated `SKILL.md` file. It is required for the framework to recognize the skill.
- The `name` in the YAML frontmatter must perfectly match the name of the folder containing the `SKILL.md`.
- Ensure all created skills are placed under `.agents/skills/` in the active workspace.
