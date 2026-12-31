# Look and Feel

How to decide and document principles, color, type, space, motion and voice. Kholmatova calls these **perceptual patterns**: what makes a product feel like itself.

For each one: decide its job, collect what's used now, choose the few values you need, name them, and write the rules.

## Principles

Two to four sentences that help people choose when two good things compete.

| Weak | Strong | What it decides |
|---|---|---|
| "Simple and intuitive" | "Fast before beautiful" | No large images at the top |
| "User-centered" | "The farm comes first, the shop second" | Farm names are bigger than our logo |
| "Consistent" | "Calm: one thing asks for attention" | One main button on each screen |

**Test each one:** would another good product choose the opposite? Has it settled a real discussion? If not, leave it out.

Put them in order. When two disagree, the first one wins.

## Color

1. **List the jobs:** backgrounds, text, borders, actions, feedback. Few products need more
2. **Choose the colors** for each job, in each theme
3. **Measure the pairs.** See `design-tokens.md`
4. **Say what each color is never for**

- **Keep one color for what people can press.** If headings use it too, people will press them
- **Grays do most of the work.** Give each one a job: text, muted text, the edge of a control, lines. Most products need fewer than ten
- **The lightest gray for text is where 4.5:1 ends.** On white, that's about `#767676`. Hints inside fields count too
- **Never only color.** Add a word, an icon or a shape
- **Charts need their own colors,** with labels. Feedback colors already mean something

## Type

- **As few sizes as you can.** Start with three or four for an app: small, body, title, and a larger one if you need it. Ratios such as 1.25 help to choose them, but nobody notices if a size isn't exactly on the scale
- **Name styles, not sizes:** `title` has its size, weight and line height together
- **Body text at 16px** is a safe start for reading. Dense tools often use 14px. Use `rem`, so it grows when people choose larger text
- **Line height** of about 1.5 for text, less for large titles
- **Lines of 45 to 75 characters** for reading
- **Numbers in columns** need digits of the same width: `font-variant-numeric: tabular-nums`

**To make something stand out,** use weight or position before you add a size.

## Space

- **One scale,** usually steps of 4px or 8px
- **Closer means related.** The space inside a group is smaller than the space around it
- **Give common spaces a rule:** "2 inside a component, 4 between components, 8 between sections"
- **Decide how dense the product is,** and say why. A tool used all day can be denser than a shop

## Shape, Depth and Icons

- **Corners:** one or two values, and what each is for
- **Depth:** choose how you show that something is on top: a border, a shadow or a lighter surface. Use it only for that
- **Icons:** one set, one line width, and sizes that go with the text. Add words, unless everyone knows the icon

## Motion

Document it as part of the system, as Val Head recommends: what motion is for in this product, a few durations and curves with names, and which animations are reused. With less motion requested, say what happens in place of each one.

To design it, use the `interaction-design` skill if it's installed.

## Voice

The words are part of the look. Write one page:

| Decide | Example |
|---|---|
| **Three words, and their limits** | "Practical, not cold" |
| **The name of each thing** | "Farm", never "supplier" |
| **Buttons** | What they do: "Add to basket" |
| **Errors** | What happened, and what to do now |
| **Capitals, dates and numbers** | "Sentence case", "3 May" |

The tone changes with the moment. After a failed payment, nobody wants a joke.

## What Makes It Yours

Kholmatova suggests looking for the few patterns that people recognize you by. To find them, cover the logo and ask what's still yours. It could be a way to use one color, a shape, the way you write or one moment that people remember.

Write them down, and say who can change them. Otherwise the next clean-up will remove them.

## Document Each Rule

**Before:** "Use color consistently to support the brand."
**After:** "Green is for what you can press. Not for headings, icons or decoration. Exception: the logo."

A rule needs what to do, what not to do, and the exceptions you already know.
