# Feature Spec: [Feature Name]

How a feature behaves, in enough detail to build it without guessing. Use it for a screen or a flow with several interactions. For one small interaction, use `microinteraction-spec-template.md`. For a new reusable component, write a component spec instead.

Delete the sections that don't apply. Spec what's ambiguous and skip what the design system already decides.

**Status:** [Draft / Ready to build / Built]
**Design:** [Link]
**Last updated:** [Date]

## Goal

**Who and what:** [Who uses this, and what they're trying to do]
**Today:** [What they do now, and what it costs them]
**Done means:** [One result you can observe]
**Out of scope:** [What this doesn't cover]

## Flow

```
[Entry point] → [Screen or state] → [Action] → [End state]
                       ↳ [Error] → [Recovery] → [Where they resume]
```

| Question | Answer |
|----------|--------|
| Where can people enter? | [Links, notifications, direct URL] |
| Where can they leave? | [Exits, and where each one goes] |
| What is kept if they go back? | [Data] |
| What happens if they stop halfway? | [Draft saved, discarded, or a warning] |

## Elements

Repeat for each interactive element.

### [Element name]

**Component:** [Design system component and variant, or "new"]
**Pointer:** [What click or tap does]
**Keyboard:** [How to open, move, confirm and cancel]
**Saves:** [On what event, and whether the interface waits for the server]

| State | What people see | Trigger |
|-------|----------------|---------|
| Default | [Description] | — |
| Hover | [Description] | [Trigger] |
| Focus | [Description] | [Trigger] |
| Loading or saving | [Description] | [Trigger] |
| Success | [Description] | [Trigger] |
| Error | [Exact message, and how to recover] | [Trigger] |
| Disabled | [Description, and how people learn why] | [Trigger] |

## Screen States

| State | What shows | What people can do |
|-------|-----------|-------------------|
| First use | [Description] | [Action] |
| Loading | [Description] | [Action] |
| Empty | [Description] | [Action] |
| No results | [Description] | [Action] |
| Failed to load | [Description] | [Action] |
| Offline | [Description] | [Action] |
| No permission | [Description] | [Action] |

## Content

| Text | Copy | Limit | If it's too long |
|------|------|-------|-----------------|
| [Label] | [Final copy, no placeholder text] | [Characters] | [Wrap, truncate, or block] |

**From the server:** [Which text is dynamic]
**Plurals:** [0, 1 and many]
**Translation:** [Allow about 30% more length than the English]

## Edge Cases

Answer each one, or write "can't happen" and why.

| Case | What happens |
|------|-------------|
| Someone else changes the same thing | [Behavior] |
| The action is repeated while it's still running | [Behavior] |
| The request fails | [Behavior. Is their input kept?] |
| The session expires | [Behavior] |
| The item was deleted | [Behavior] |
| The longest realistic content | [Behavior] |
| No content, or only spaces | [Behavior] |

## Layout

| Width | What changes |
|-------|-------------|
| 320px | [What stacks, hides or moves] |
| [Project breakpoint] | [Change] |
| [Project breakpoint] | [Change] |

## Keyboard and Screen Reader

**Tab order:** [Element] → [Element] → [Element]

| After | Focus goes to |
|-------|--------------|
| Opening [dialog, menu, editor] | [Element] |
| Saving | [Element] |
| Canceling | [Element] |
| Deleting | [Element] |

| Moment | Announcement |
|--------|-------------|
| [Saved] | [Exact words] |
| [Failed] | [Exact words] |

## Acceptance Criteria

Write each one so that someone else could test it.

- [ ] [When X, then Y]
- [ ] Every state above can be reached and matches this spec
- [ ] Everything works with only a keyboard
- [ ] Nothing scrolls sideways at 320px
- [ ] No input is lost when a request fails

## Open Questions

| Question | Who decides | Blocks the build? |
|----------|------------|------------------|
| [Question] | [Person] | [Yes / No] |
