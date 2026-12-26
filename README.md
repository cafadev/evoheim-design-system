# Evoheim Design System

The house look as plain HTML and CSS: no build step, no dependencies, no
JavaScript. Every Evoheim product ships `evoheim.css` unchanged.

```
evoheim.css         the whole system: tokens, layout, components
example.html        a whole screen to copy into a new project
index.html          the catalogue: every component with copyable markup
PRINCIPLES.md       why it looks like this, and what must not change
build-catalogue.py  writes index.html and example.html
check-classes.mjs   checks that the pages only use classes that exist
```

**The catalogue is the documentation:** <https://cafadev.github.io/evoheim-design-system/>

## Use it

```html
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600&family=Montserrat:wght@600&display=swap">
<link rel="stylesheet" href="https://cdn.jsdelivr.net/gh/cafadev/evoheim-design-system@v2.0.0/evoheim.css">

<body class="evh-base">
  <button class="evh-btn evh-btn--primary">New project</button>
</body>
```

Pin the tag. `@main` serves the latest commit, so a change here would move a live
product. Copying `evoheim.css` into the project works too: it is one file.

Fonts are not bundled. Inter needs weight 300, which titles use. Montserrat is
only for the EVOHEIM wordmark.

For a new screen, start from [example.html](example.html). It has the navigation,
the page header, metrics, a chart, a list and a table, and it works on a phone.

## Theme it

The theme follows the system. Force it on `<html>` with `data-theme="light"` or
`data-theme="dark"`. The class `dark` works too.

## Tokens

Write your own CSS with the tokens, never with a raw color:

| Token | For |
| --- | --- |
| `--evh-page` | the page |
| `--evh-tint` | a component on the page |
| `--evh-track` | the empty part of a bar |
| `--evh-surface` | what floats: menus and dialogs |
| `--evh-text-heading`, `-body`, `-subtle` | ink, from strong to quiet |
| `--evh-border`, `--evh-border-strong` | a line between rows, the outline of a control |
| `--evh-success`, `-error`, `-info`, `-warning` | fill of a dot or a bar |
| the same with `-ink` | text in that color |
| `--evh-gap`, `--evh-pad` | space between components, and inside one |

The gold accent belongs to Evoheim, not to a product. No app redefines
`--evh-accent` or any other token.

## Behaviour is yours

The library styles state, it does not manage it. Every interactive component
reads a state class, so any framework can drive it:

| Class | On | Means |
| --- | --- | --- |
| `.is-open` | `.evh-dropdown` or `.evh-popover` | the panel is visible |
| `.is-selected` | `.evh-option` | the row is chosen |
| `.is-loading` / `.is-done` | `.evh-activity-dot` | a fetch is running / just finished |
| `.is-active` | `.evh-tab`, `.evh-nav__item`, `.evh-steps li` | the current one; tabs and navigation also read `aria-current` |
| `.is-disabled` | `.evh-btn` | same as the `disabled` attribute, for non-buttons |

### HTMX

```html
<div class="evh-dropdown" _="on click toggle .is-open on me">
  <button class="evh-dropdown-btn">Menu</button>
  <div class="evh-popover">…</div>
</div>
```

Or without hyperscript, let the server own it: `hx-get` the panel into place and
render it with `.is-open` already applied.

### Svelte

```svelte
<div class="evh-dropdown" class:is-open={open}>
  <button class="evh-dropdown-btn" on:click={() => open = !open}>Menu</button>
  <div class="evh-popover">…</div>
</div>
```

### Vue

```vue
<div class="evh-dropdown" :class="{ 'is-open': open }">
```

### Native primitives

Dialogs are `<dialog>`, so the backdrop, the top layer and the Escape key are
the browser's job. `.evh-modal` styles it and `::backdrop`. Popovers also
accept the native `popover` attribute, in which case the browser handles
open/close and CSS anchor positioning keeps the panel under its trigger.

## Move from 1.0

Every class and token of 1.0 still exists, so changing the version in the link is
enough to get the new look. Then check these, because their look changed:

1. `.evh-btn` alone is now an outline. Mark the main action with `--primary`, one
   per view. `--solid` looks the same as `--primary`.
2. `.evh-btn--danger` is an outline with red text. For the last step of a
   destructive dialog, use `--danger --solid`.
3. `.evh-tag` has no fill and no pill.
4. Labels and titles are no longer uppercase. Remove uppercase from your own CSS.
5. Load Inter 300. Weights 700 and 900 are no longer used.
6. Tokens such as `--evh-glass-bg` and `--evh-card-shadow` stay as aliases of the
   flat values. Do not use them in new code.

## Check

```bash
python3 build-catalogue.py
node check-classes.mjs
python3 -m http.server 4321
```

Edit the markup in `build-catalogue.py`, not in the pages. The check fails if a
page uses an `evh-` class that `evoheim.css` does not define.

## Browser support

Chrome 123, Safari 17.5 and Firefox 120. The limit is `light-dark()`: an older
browser loses the colors. Native popovers use CSS anchor positioning to sit under
their button; without it they open in the center of the screen. Popovers that open
with `.is-open` do not need it.
