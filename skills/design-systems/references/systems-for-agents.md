# Design Systems for AI Agents

How to prepare a system so AI agents use it, and how to find out if they do. The tools change every few months. The questions don't.

## What Goes Wrong

| What the agent does | Usually because |
|---|---|
| Builds a new button | It didn't find yours, or didn't look |
| Uses the right component in the wrong way | The docs show options, not when to use them |
| Writes `#1f6b3a`, or picks a token by its color | Nothing told it that tokens exist, or their names don't say what they're for |
| Makes something generic | The rules about the look are only in people's heads |
| Mixes the old and the new | Both are in the code, and nothing says which one is right |

Most of these also happen to a new person on the team. Fixing them helps both.

## Four Layers

Start at the top. Each one covers what the previous can't.

| Layer | Good for | Limits |
|---|---|---|
| **1. The code** | One clear place for components, with types and good names | Doesn't say when to use them |
| **2. Project instructions** | Where things are, and rules that always apply | Read every time, so keep it short |
| **3. Docs on demand** | Details of each component, when they're needed | Someone has to keep them right |
| **4. Checks** | Rules a machine can test | Can't judge if it's the right component |

### 1. The Code

- One folder with the shared components, and one way to import them
- Options that explain themselves: `variant="primary"`, not `type={2}`
- Types that don't allow wrong combinations
- **Remove or mark old versions.** Agents copy what they find, and what's most common wins

### 2. Project Instructions

`AGENTS.md` is read by many agents. Some use their own file, such as `CLAUDE.md`. Keep one with the content, and make the others point to it.

```markdown
## Interface

- Components: `src/components/ui`. Look there first, and import them
- Tokens: `src/styles/tokens.css`. Never write a color, size or space directly
- Docs: each component has a `.stories.tsx` file next to it, with when to use it
- If no component fits, stop. Say what's missing and suggest: use another, extend one, or make a new one
- Don't change files in `src/components/ui` unless the task is about them
- Before you finish: `npm run lint`, then look at the page in light, dark and at 320px
```

- **Only what they can't find out alone.** They can read the props. They can't guess that green is only for actions
- **Show one correct example.** It works better than ten rules
- **When an agent makes a mistake twice,** add a line. When a line hasn't helped in months, remove it

### 3. Docs on Demand

- **Say when to use it, and when not,** at the top of each component's docs
- **Storybook** can give agents its list of components, their docs and their tests, through [skills or an MCP server](https://storybook.js.org/docs/ai/mcp/overview)
- **Figma** has [its own MCP server](https://help.figma.com/hc/en-us/articles/32132100833559), which reads the components and variables of a design. It works best when names are the same in Figma and in code
- **A skill** is useful when there's a process, such as "add a component to the system"

### 4. Checks

A written rule is followed most of the time. A check is followed always. With Stylelint, and no plugins:

```json
{
  "rules": {
    "color-no-hex": true,
    "color-named": "never",
    "function-disallowed-list": ["rgb", "rgba", "hsl", "hsla"],
    "declaration-property-value-disallowed-list": {
      "/^(margin|padding|gap|font-size|border-radius)/": ["/[1-9][0-9]*px/"]
    }
  },
  "overrides": [
    { "files": ["**/tokens.css"], "rules": { "color-no-hex": null } }
  ]
}
```

**Write messages that say what to do.** "Use a token from `src/styles/tokens.css`" helps an agent fix it alone. "Unexpected hex color" doesn't.

## DESIGN.md

[`DESIGN.md`](https://raw.githubusercontent.com/google-labs-code/design.md/main/docs/spec.md) is an open format from Google Labs. It describes the look of a product in one file: tokens at the top, then the reasons and rules in plain text. The format is still in alpha, so it will change.

| Use it for | Don't count on it for |
|---|---|
| Prototypes in tools that can't see your code | Choosing the right component in a real project |
| Explaining the look: feeling, rules, what not to do | Being the source of your tokens |
| Giving other people something to start from | Large systems. It's all read at once |

Atlassian [compared it](https://www.atlassian.com/blog/how-we-build/atlassians-design-md-is-here-what-we-learned-testing-portable-design-context-in-practice) with its own MCP server and skills. For prototypes it worked well. In a real codebase, agents used about 92% more tokens (the kind AI models count) and tended to build components again. Atlassian says its test isn't conclusive. But the reason makes sense: a description of a button invites you to make a button.

**So, if you have components,** write it in the first section: "The code comes first. Import the components from here."

**To make one:**

1. Take the values from your tokens. Don't write them twice by hand
2. Spend your time on the text: what each color is for, and what never to do
3. Keep the sections in the order of the specification
4. Check it: `npx @google/design.md lint DESIGN.md`
5. When the tokens change, make it again

See `examples/design-md-example.md`. The check gives it no errors. It does warn about tokens that no component in the file uses, which is fine in a short file.

## Does It Work?

Try it. Don't assume that agents read what you wrote.

1. **Choose three real tasks:** one with components that exist, one that needs something missing, and one that changes a page with old code
2. **Give each to an agent,** in a new session, with a normal request. Don't mention the design system
3. **Look at the result:**

| Question | How to check |
|---|---|
| Did it use the components? | Read the imports. Look for new ones that do the same |
| Did it use the tokens? | Run the checks. Look for tokens used for the wrong job |
| Did it ask when something was missing? | Read what it said |
| Does it look like your product? | Put it next to a real screen |
| Does it work? | Use it. See `design-qa.md` |

4. **Fix the cause,** in the first layer that can solve it
5. **Repeat the same tasks.** Results vary, so run each one more than once before you decide

Keep these tasks. Run them again when you change the instructions, or the model.

## For the Agent Reading This

- Search before you build: component folder, stories, docs, then similar screens
- If two components could work, say which one you chose and why
- If nothing fits, propose. Don't add one silently
- When you finish, say which components and tokens you used, what you made new, and what you didn't check
