# AGENTS.md

Instructions for AI agents working on this repo. To use the skills instead, see `README.md`.

## What this repo is

Seven design skills for AI agents, such as Claude Code, Codex and Grok Build (formerly Cursor). Each skill is a folder of Markdown files, based on established books and frameworks. There's nothing to build, and no application code.

The skills are for the design work before and after the screen: deciding what to build, understanding the people it's for, and checking if it works. The set stays small on purpose. Improve a skill before adding a new one.

People install them in two ways, from the same files:

- **Any agent:** `npx skills add cuellarfr/design-skills`. The [skills CLI](https://github.com/vercel-labs/skills) looks for `SKILL.md` files in the repo.
- **Claude Code plugin:** `/plugin marketplace add cuellarfr/design-skills`, then `/plugin install design-skills@design-skills`.

## The skills

`ux-research`, `ux-strategy`, `journey-mapping`, `interaction-design`, `design-systems`, `design-critique`, `accessibility-audit`

Every skill has the same structure:

```
skills/skill-name/
├── SKILL.md       # Main file, 200 to 350 lines. It has to work alone
├── references/    # More detail, opened when needed
├── templates/     # Deliverables to fill in
└── examples/      # Complete examples
```

- **`name` must be in kebab-case and match the folder.** The skills CLI uses it to name the installed folder.
- **`description` decides when an agent loads the skill.** Say what it does and when to use it. Don't put a colon followed by a space in it: the value has no quotes, so that breaks the YAML.
- **List every file** of the skill in its `SKILL.md`, so agents can find it.

## Writing the skills

- **Use plain words and short sentences.** Put the decision first and the reasons after.
- **Give an answer.** Use specific numbers and limits, not "consider…".
- **Show before and after** where it helps.
- **Say how sure you are.** Agents using a skill must keep apart what they saw, what they worked out and what they're assuming. They must say what they didn't check, and never invent people, quotes or results.
- **Work with any agent.** Don't rely on the tools or commands of one product.
- **Credit the authors by name,** and use your own words. Don't copy their text. Check every number and rule at its source.
- **Use made-up products in examples,** and say that their numbers are invented. Never use a real company's private information.
- **Say it once.** If two skills need the same thing, one explains it and the other names that skill. Write "if it's installed", because people can install only one.

Skills that rate problems share one scale:

| Severity | Meaning |
|---|---|
| 4 | People can't finish, or lose something they can't get back |
| 3 | People struggle, make mistakes or give up |
| 2 | People are slowed down, but manage |
| 1 | People notice it, with no effect |

## Other files

- `README.md`: what each skill does and how to install it. Update it when a skill changes.
- `site/`: the landing page, in plain HTML and CSS, with nothing to build. `site/theme.css` is a copy from [puchero](https://puchero.cuellar.fr), so don't edit it here. `netlify.toml` publishes this folder.
- `index.html`: only sends visitors from the old GitHub Pages address to the new one. Keep it, because old links still use it.
- `.claude-plugin/`: `plugin.json` and `marketplace.json`, and nothing else. `skills/` stays at the root of the repo. When you publish, change `version` in both files, or people won't get the update.
- `scripts/build-directory.py`: builds the smaller copy for Anthropic's plugin directory, which only takes some file types and up to 500 KiB. When you publish a release, a GitHub Action puts it on the `directory` branch with `scripts/publish-directory.sh`. Never edit that branch: change `main`.
- `CHANGELOG.md`: what changed in each version. Add to it when you publish.
- `CLAUDE.md`: only imports this file. Make your changes here.

## Before you finish

```bash
npx skills add . --list      # has to find the seven skills
claude plugin validate .     # has to pass; needs Claude Code
python3 scripts/build-directory.py   # has to say OK
```

Check that the links work, that every file a skill mentions exists, and that code examples run.
