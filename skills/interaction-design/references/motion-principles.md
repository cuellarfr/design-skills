# Motion

When to animate, how fast, and how to respect people who don't want it. It draws on Val Head's Designing Interface Animation and on Ryan McLeod's Animation Handbook. Several ideas go back to the principles of Disney's animators, described by Frank Thomas and Ollie Johnston.

## Give It a Job

| Job | Example |
|---|---|
| **Answer** | The button gets darker when pressed |
| **Show where something went** | The deleted row closes, and the ones below move up |
| **Connect two states** | The photo grows from its place in the grid |
| **Point to one thing** | The total changes, and only the total moves |
| **Preview** | The other cards make room before you drop yours |

**"It looks nice" isn't a job.** If you can't name it, remove it. Personality can come from how you do the ones that have a job.

## Don't Get in the Way

- **People can act before it ends.** If they press again halfway, it turns back from where it is
- **The more often it happens, the shorter it is.** A menu someone opens fifty times a day needs almost nothing
- **One thing moves at a time.** If several do, they move together, with one leading
- **Nothing important exists only in the motion.** Someone may have looked away

**Before:** the menu slides in for 600 ms, and clicks don't work until it ends.
**After:** 150 ms, and the first item can be pressed at once.

## How Fast

Most interface animations take [100 to 500 ms](https://www.nngroup.com/articles/animation-duration/). The larger the thing or the distance, the longer. These are good places to start:

| What | Time |
|---|---|
| Pressing, hovering, a switch | 100 ms |
| A menu, a tooltip, a small change | 150–200 ms |
| A dialog, a panel | 200–300 ms |
| A large part of the screen | 300–400 ms |

- **Leaving is faster than arriving.** People have already decided
- For a series of items, start each one 20 to 50 ms after the last, and stop after five or six. The tenth shouldn't have to wait

## How It Moves

| Moving | Curve | Material 3's version |
|---|---|---|
| **In** | Starts fast, ends slowly | `cubic-bezier(0, 0, 0, 1)` |
| **Out** | Starts slowly, ends fast | `cubic-bezier(0.3, 0, 1, 1)` |
| **From one place to another** | Slow at both ends | `cubic-bezier(0.2, 0, 0, 1)` |
| **Only color or transparency** | Even | `linear` |

- **Going a little too far and settling** feels playful. Leave it out of serious tools
- **Come from where it belongs.** If the panel enters from the right, it leaves to the right
- **Animate `transform` and `opacity`.** Animating `width`, `height` or `top` makes the browser recalculate the page, and may not be smooth
- If the product has motion tokens, use them. If it doesn't, three times and three curves are enough

## Reduced Motion

Large movements, zooming and parallax can make people with vestibular disorders dizzy or sick. They can ask for less in their system settings. Respect it.

| Normally | With reduced motion |
|---|---|
| Slides, grows, bounces | Appears, or fades quickly |
| Parallax, and backgrounds that move | Still |
| Plays by itself | Waits for people to press play |
| A spinner | A slow fade, or the word "Loading" |

**Start without motion, and add it:**

```css
.panel { opacity: 1; }

@media (prefers-reduced-motion: no-preference) {
  .panel { transition: transform 200ms cubic-bezier(0, 0, 0, 1); }
}
```

Test it with the setting on. The feedback still has to be there: remove the movement, not the message.

**For everyone:** anything that moves by itself for more than five seconds next to other content needs a way to pause it (WCAG 2.2.2).

## Specify It

> **Card opens:** grows from its place to the full width, 250 ms, `cubic-bezier(0.2, 0, 0, 1)`. Closing takes 200 ms. Pressing `Escape` halfway turns it back. With reduced motion, it fades in 100 ms.

Try it at the real speed, twenty times in a row. In slow motion, everything looks good.
