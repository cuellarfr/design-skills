# Changelog

## 2.0.0 (December 31, 2026)

Every skill has been rewritten, and there are seven instead of ten.

### New

- **Rules for agents** in every skill: show the evidence, say what wasn't checked, and never invent people, quotes or results
- **interaction-design** covers AI features, filters, tables, and pages that update by themselves
- **design-systems** explains how to prepare a system for AI agents, and includes design QA
- **accessibility-audit** has a checkout page to practice on, broken and fixed
- **journey-mapping** makes maps as web pages you can share or print
- **ux-research** has better surveys, and ways to test an idea before building it

### Changed

- The skills are shorter and use plain words. Repeated parts are merged, and errors are fixed
- The authors behind each method are credited by name
- Problems use one severity scale, from 1 to 4, where 4 is the worst

### Removed

| Skill | Use this instead |
|---|---|
| `design-elevation` | [frontend-design](https://github.com/anthropics/skills/tree/main/skills/frontend-design), by Anthropic, to make interfaces look better |
| `design-ops` | `design-systems` for design QA, and `interaction-design` for specs. The design sprint guide is gone |
| `ux-writing` | The original [UX Writing Skill](https://github.com/content-designer/ux-writing-skill), by content-designer |

### How to update

Update your skills, and remove the three old ones if you had them:

```bash
npx skills update
npx skills remove design-elevation design-ops ux-writing
```

If you use the Claude Code plugin, update it from `/plugin`. The old skills go away by themselves.
