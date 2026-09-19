# Evoheim Design System

The house look as plain HTML and CSS: no build step, no dependencies, no
JavaScript. It belongs to Evoheim, not to any one product — Orkestrr is its
first consumer and runs on Vue 3, but nothing else in the ecosystem has to.

```
evoheim.css       the whole system: tokens, then components. One <link>.
index.html        the catalogue: every component, its variants, copyable markup
PRINCIPLES.md     why the system looks like this, and what must not change
check-classes.mjs guards the catalogue against the stylesheet
```

Every product ships `evoheim.css` unchanged. The look is shared, not themed
per app.

**The catalogue is the documentation:** <https://cafadev.github.io/evoheim-design-system/>

## Use it

Straight from the CDN — no install, no build, no package manager:

```html
<link rel="stylesheet" href="https://cdn.jsdelivr.net/gh/cafadev/evoheim-design-system@v1.0.0/evoheim.css">

<body class="evh-base">
  <button class="evh-btn evh-btn--primary">Create task</button>
</body>
```

Pin the tag. `@main` always serves the latest commit, which means a change here
can move a product's UI without that product doing anything — fine while you are
trying it out, wrong for anything live.

Vendoring works too: copy `evoheim.css` into the project. It is one file with no
dependencies, so there is nothing to keep in sync but the file itself.

```bash
curl -o public/evoheim.css \
  https://raw.githubusercontent.com/cafadev/evoheim-design-system/v1.0.0/evoheim.css
```

`.evh-base` adopts the canvas — background, text colour, font, the mode-specific
texture. It is optional; every component stands on its own inside an app that
already owns its page background.

Inter is expected but not bundled:

```html
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;900&display=swap">
```

## Theme it

Dark applies when `<html>` carries `data-theme="dark"` or the class `dark`, and
by default when the OS asks for dark. Force light with `data-theme="light"`.

```html
<html data-theme="dark">
```

See [PRINCIPLES.md](PRINCIPLES.md) for the five principles behind the look and
the full do/avoid checklist.

## The accent is not a per-product setting

Amber is the ecosystem's accent. Every app built on this sheet uses the same
one — do not fork it per product.

It still lives behind a single variable, for a different reason: no component
rule carries a literal amber. Every translucent accent surface derives from
`--evh-accent` with `color-mix()`:

```css
background: var(--evh-accent-bg);          /* accent at 15% */
border-color: var(--evh-accent-border);    /* accent at 30% */
```

So if the ecosystem ever retunes its amber, it retunes in one line — in the
tokens block at the top of `evoheim.css`, once, for everyone. Not in each app.

What a product *may* change is nothing about colour: fonts stay, surfaces stay,
radii stay. If a new product genuinely needs a different visual identity, that is
a conversation about the identity, not a variable to override in its stylesheet.

## Behaviour is yours

The library styles state, it does not manage it. Every interactive component
reads a state class, so any framework can drive it:

| Class | On | Means |
| --- | --- | --- |
| `.is-open` | `.evh-dropdown` or `.evh-popover` | the panel is visible |
| `.is-selected` | `.evh-option` | the row is chosen |
| `.is-loading` / `.is-done` | `.evh-activity-dot` | a fetch is running / just finished |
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
the browser's job — `.evh-modal` styles it and `::backdrop`. Popovers also
accept the native `popover` attribute, in which case the browser handles
open/close and CSS anchor positioning keeps the panel under its trigger.

## Provenance

The catalogue was ported from Orkestrr's 37 `Base*.vue` components, faithfully,
with three deliberate divergences — each fixing a bug rather than copying it:

1. `BaseText`, `BaseMuted`, `BaseSubtitle` and `BaseLabel` hardcode dark-mode
   greys and are near-invisible in light mode. Here they use tokens.
2. The glass popover recipe is copy-pasted three times in the Vue source — its
   own comment says so. Here it is one `.evh-popover`.
3. `BaseUnsavedChangesDialog` hardcodes `#171717` / `#262626`. Here it uses the
   surface tokens.

## Check

```bash
node check-classes.mjs
```

Fails if `index.html` uses an `evh-` class that `evoheim.css` does not define.
Run it after editing either file.

Serve the catalogue locally while you work on it:

```bash
python3 -m http.server 4321
```

## Browser support

`color-mix()`, `:has()`-free selectors, `backdrop-filter`, `<dialog>` — all
baseline in Chrome, Safari and Firefox since 2023. CSS anchor positioning
(Chrome 125+) is only used for the optional native-`popover` path; the
class-driven path works everywhere.
