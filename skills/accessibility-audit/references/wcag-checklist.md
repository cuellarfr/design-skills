# WCAG 2.2 Checklist

All 55 criteria for level AA, grouped by what you're testing. The wording is a summary. Before you report a failure, read the criterion and its exceptions at [w3.org](https://www.w3.org/TR/WCAG22/).

**New** marks the criteria added in 2.2. **How** says where to start: **S** scan, **K** keyboard, **T** accessibility tree, **L** look, **P** a person has to judge.

## Text and Color

| Criterion | Level | Check | How |
|---|---|---|---|
| 1.4.3 Contrast (Minimum) | AA | Text has 4.5:1, or 3:1 if it's at least 24px, or 18.66px bold. Placeholders count. Disabled controls and logos don't | S L |
| 1.4.11 Non-text Contrast | AA | What people need to recognize a control, its state or a graphic has 3:1 | L |
| 1.4.1 Use of Color | A | Color isn't the only way to tell things apart: errors, links in text, charts, selected items | L |
| 1.4.4 Resize Text | AA | Text can grow to 200% and everything still works | L |
| 1.4.10 Reflow | AA | At 320px wide, nothing scrolls in two directions, except maps, tables, diagrams and similar | L |
| 1.4.12 Text Spacing | AA | Nothing is lost with line height 1.5, paragraphs 2, letters 0.12 and words 0.16 times the font size | L |
| 1.4.5 Images of Text | AA | Text is real text, except logos | L |

## Images, Sound and Video

| Criterion | Level | Check | How |
|---|---|---|---|
| 1.1.1 Non-text Content | A | Images say what they mean in their context. Decorative ones have `alt=""` | S P |
| 1.2.1 Audio-only and Video-only | A | Recorded audio has a transcript. Silent video has a transcript or an audio track | P |
| 1.2.2 Captions (Prerecorded) | A | Recorded video with sound has accurate captions. Check automatic ones | P |
| 1.2.3 Audio Description or Media Alternative | A | Important things that are only seen are described, or written in a full alternative | P |
| 1.2.4 Captions (Live) | AA | Live video with sound has captions | P |
| 1.2.5 Audio Description | AA | Important things that are only seen are described in the audio | P |
| 1.4.2 Audio Control | A | Sound that starts alone and lasts over 3 seconds can be stopped, or its volume changed | L |

## Structure

| Criterion | Level | Check | How |
|---|---|---|---|
| 1.3.1 Info and Relationships | A | What looks like a heading, list, table, group or label is one in the code | S T |
| 1.3.2 Meaningful Sequence | A | The order in the code makes sense | T |
| 1.3.3 Sensory Characteristics | A | Instructions don't depend only on shape, color, size, place or sound: "the round button on the right" | P |
| 1.3.4 Orientation | AA | It works in portrait and landscape, unless one is essential | L |
| 2.4.1 Bypass Blocks | A | People can jump past repeated content. A skip link, headings or landmarks all count | K T |
| 2.4.2 Page Titled | A | The title says what the page is, and changes in single-page apps | S P |
| 2.4.6 Headings and Labels | AA | The headings and labels that exist describe their topic or purpose | P |
| 3.1.1 Language of Page | A | `<html lang>` is there, and correct | S |
| 3.1.2 Language of Parts | AA | Passages in another language have their own `lang` | P |

## Keyboard and Focus

| Criterion | Level | Check | How |
|---|---|---|---|
| 2.1.1 Keyboard | A | Everything works with a keyboard, except what depends on the path of a movement, such as drawing | K |
| 2.1.2 No Keyboard Trap | A | People can always leave a component with the keyboard | K |
| 2.1.4 Character Key Shortcuts | A | Shortcuts with a single letter, number or symbol can be turned off, changed, or only work on focus | K |
| 2.4.3 Focus Order | A | The order keeps the meaning and lets people work | K |
| 2.4.7 Focus Visible | AA | People can see where the focus is | K L |
| 2.4.11 Focus Not Obscured (Minimum) **New** | AA | Headers, banners and chat windows don't cover the focused element completely | K L |
| 3.2.1 On Focus | A | Focus alone doesn't open or submit anything unexpected | K |

## Mouse and Touch

| Criterion | Level | Check | How |
|---|---|---|---|
| 1.4.13 Content on Hover or Focus | AA | It can be closed without moving away, the pointer can move onto it, and it stays until people are done | L K |
| 2.5.1 Pointer Gestures | A | Pinching, or swiping along a path, has a way that needs one simple tap or click | L |
| 2.5.2 Pointer Cancellation | A | Actions happen when people let go, or can be canceled or undone | L |
| 2.5.4 Motion Actuation | A | Shaking or tilting has another way, and can be turned off | P |
| 2.5.7 Dragging Movements **New** | AA | Anything done by dragging can also be done with single taps or clicks | L |
| 2.5.8 Target Size (Minimum) **New** | AA | Targets are 24 × 24px. Smaller ones pass if a 24px circle on each doesn't touch another target. Links in a sentence and default browser controls are exempt | L |

**Dragging has two requirements.** Arrow keys solve 2.1.1, but not 2.5.7, because some people use a mouse and can't drag. Add buttons.

## Forms

| Criterion | Level | Check | How |
|---|---|---|---|
| 1.3.5 Identify Input Purpose | AA | Fields about the person have the right `autocomplete` | S |
| 3.3.1 Error Identification | A | When an error is detected, text says which field and what's wrong | L T |
| 3.3.2 Labels or Instructions | A | People can see what to enter, and the format if it matters | L P |
| 3.3.3 Error Suggestion | AA | If you know how to fix it, say so | P |
| 3.3.4 Error Prevention (Legal, Financial, Data) | AA | Contracts, payments, tests and deleting data can be undone, checked or confirmed | L |
| 3.3.7 Redundant Entry **New** | A | In one process, people don't have to type the same thing again | L |
| 3.3.8 Accessible Authentication (Minimum) **New** | AA | Signing in doesn't depend on remembering or retyping. Let people paste and use a password manager | L K |
| 3.2.2 On Input | A | Choosing an option doesn't change the page without warning | K |

**CAPTCHAs:** 3.3.8 allows recognizing objects, such as "choose the bicycles". Typing distorted letters or solving a puzzle needs another way. An image challenge also needs an alternative for another sense, under 1.1.1. Avoid both if you can.

## Names, States and Messages

| Criterion | Level | Check | How |
|---|---|---|---|
| 4.1.2 Name, Role, Value | A | Every control has a name and the right role, and its state is updated | S T |
| 2.5.3 Label in Name | A | The name includes the visible words, so people can say them to voice control | T |
| 2.4.4 Link Purpose (In Context) | A | The link and its context say where it goes | T P |
| 4.1.3 Status Messages | AA | Messages that don't take focus are in a live region | T P |

## Across Pages

| Criterion | Level | Check | How |
|---|---|---|---|
| 2.4.5 Multiple Ways | AA | There are two ways to find a page, such as navigation and search. Steps in a process are exempt | L |
| 3.2.3 Consistent Navigation | AA | Repeated navigation keeps the same order | L |
| 3.2.4 Consistent Identification | AA | The same function has the same name | L T |
| 3.2.6 Consistent Help **New** | A | If there's help, it's in the same place in the order of each page. WCAG doesn't require having help | L |

## Time and Movement

| Criterion | Level | Check | How |
|---|---|---|---|
| 2.2.1 Timing Adjustable | A | Time limits can be turned off, adjusted or extended, with a few exceptions | L P |
| 2.2.2 Pause, Stop, Hide | A | What moves alone for over 5 seconds, or updates by itself, can be paused | L |
| 2.3.1 Three Flashes or Below Threshold | A | Nothing flashes more than three times in a second, unless it's below the limits | L |

---

## AAA Worth Considering

| Criterion | What it adds |
|---|---|
| 1.4.6 Contrast (Enhanced) | 7:1 for text, or 4.5:1 for large text |
| 1.4.8 Visual Presentation | Lines up to 80 characters, no justified text, more space between lines |
| 2.2.6 Timeouts | Say how long people have before their data is lost |
| 2.3.3 Animation from Interactions | Movement caused by an interaction can be turned off |
| 2.4.9 Link Purpose (Link Only) | Links make sense without the text around them |
| 2.4.12 Focus Not Obscured (Enhanced) | Nothing covers any part of the focused element |
| 2.4.13 Focus Appearance | A focus indicator as large as a 2px outline, with 3:1 between focused and not |
| 2.5.5 Target Size (Enhanced) | 44 × 44px |
| 3.1.5 Reading Level | A simpler version, if the text needs more than about nine years of school |
| 3.3.9 Accessible Authentication (Enhanced) | No recognizing objects or your own pictures either |

---

## What Isn't a Failure

These are good practice. Put them in a separate list, unless they cause a real failure.

| People report | What WCAG says |
|---|---|
| "There's more than one `<h1>`" | No criterion limits them |
| "A heading level is skipped" | Not a failure by itself. If the levels misrepresent the structure, it's 1.3.1 |
| "There's no skip link" | Headings or landmarks can meet 2.4.1. A skip link still helps people who use a keyboard without a screen reader |
| "There's no `<footer>` or `<main>`" | Landmarks help, but no criterion requires a specific one |
| "Two links with the same text go to different places" | It passes 2.4.4 if the context makes the difference clear |
| "Targets are smaller than 44px" | That's 2.5.5, level AAA. AA asks for 24px or enough space |
| "The dialog doesn't keep focus inside" | It isn't a trap under 2.1.2. If people reach what's behind it, look at 2.4.3 |
| "Animations ignore reduced motion" | That's 2.3.3, level AAA. Check 2.2.2 for what moves by itself |
| "The text is too hard" | That's 3.1.5, level AAA |
| "The focus ring has low contrast" | It can fail 1.4.11 if it's your own style. An unchanged browser style is exempt |
| "It uses `aria-label`" | It's allowed. Visible text is better, because everyone gets it and it's translated |
