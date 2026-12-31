---
version: alpha
name: Greenstall
description: Calm and practical, like a good market stall. Green only for what you can press.
colors:
  primary: "#1f6b3a"
  light:
    background-page: "#f6f7f4"
    background-card: "#ffffff"
    text-default: "#171a15"
    text-muted: "#5a6253"
    text-on-action: "#ffffff"
    action-default: "#1f6b3a"
    action-hover: "#175029"
    border-divider: "#d9ddd3"
    border-control: "#7c8574"
    feedback-error: "#a32a1c"
  dark:
    background-page: "#171a15"
    background-card: "#2a2f26"
    text-default: "#f6f7f4"
    text-muted: "#a3ab9b"
    text-on-action: "#171a15"
    action-default: "#6dbb86"
    action-hover: "#8fcfa3"
    border-divider: "#5a6253"
    border-control: "#a3ab9b"
    feedback-error: "#f2a79b"
typography:
  title:
    fontFamily: system-ui
    fontSize: 1.25rem
    fontWeight: 700
    lineHeight: 1.25
  body:
    fontFamily: system-ui
    fontSize: 1rem
    fontWeight: 400
    lineHeight: 1.5
  small:
    fontFamily: system-ui
    fontSize: 0.875rem
    fontWeight: 400
    lineHeight: 1.5
rounded:
  control: 4px
  card: 8px
spacing:
  "1": 4px
  "2": 8px
  "3": 12px
  "4": 16px
  "6": 24px
  "8": 32px
motion:
  state-change:
    duration: 150ms
    timingFunction: ease-out
components:
  button-primary:
    backgroundColor: "{colors.light.action-default}"
    textColor: "{colors.light.text-on-action}"
    typography: "{typography.body}"
    rounded: "{rounded.control}"
    height: 44px
  button-primary-hover:
    backgroundColor: "{colors.light.action-hover}"
  card:
    backgroundColor: "{colors.light.background-card}"
    textColor: "{colors.light.text-default}"
    rounded: "{rounded.card}"
    padding: "{spacing.4}"
---

# Greenstall

An example of a `DESIGN.md` file, for a made-up shop that sells food from local farms. In a real project the file is called `DESIGN.md` and sits in the main folder.

## Overview

Greenstall helps people buy food from farms near them. It should feel calm, practical and honest. People come once a week, often on a phone, and want to finish quickly.

**The code comes first.** The components are in `src/components`. Import them. Don't build them again from this file.

## Colors

Use the name for the job, never the raw value. Each name has a light and a dark value.

- **Green** (`action-default`) is only for what people can press. Never for decoration or headings
- **Gray text** (`text-muted`) is for less important text. Nothing is lighter than this
- **`border-divider`** separates things. It's too light to be the edge of a field: use `border-control`
- **Red** (`feedback-error`) is for errors, always next to words

## Typography

Three sizes: `title`, `body` and `small`. To make something stand out, make it bold or move it. Don't add a size.

## Layout

Every space is one of the `spacing` values. Use 2 inside a component, 4 between components, and 8 between sections. Lists of cards fill the width, with cards at least 260px wide.

## Elevation & Depth

No shadows. Cards have a thin border.

## Shapes

`rounded.control` for buttons and fields, `rounded.card` for cards and dialogs. Nothing else is rounded.

## Motion

Only colors and borders change, with `state-change`. Nothing moves. Without animation if people ask for less motion.

## Voice & Content Strategy

- Sentence case everywhere. No exclamation marks
- Buttons say what they do: "Add to basket", not "OK"
- Say "farm", never "supplier" or "vendor"
- Errors say what happened and what to do now

## Components

- **Button:** one `primary` on each screen. The rest are `secondary`
- **Card:** for things people open, such as a product or a farm. The title is the link. Not for numbers, messages or forms
- **Field:** the label is always visible above it. Help and errors go below

## Do's and Don'ts

- Do look for an existing component first. If none fits, say so before you make one
- Do check every screen in light, dark and at 320px
- Don't put a card inside a card
- Don't use a color, size or space that isn't in this file. If you need one, ask
