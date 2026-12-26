#!/usr/bin/env node
/**
 * Guards the catalogue against the stylesheet.
 *
 *   node check-classes.mjs
 *
 * Fails when index.html or example.html uses an `evh-` class that evoheim.css never defines —
 * a typo in the markup, or a class renamed on one side only. Also lists classes
 * the stylesheet defines but the catalogue never shows, which is the other half
 * of the drift: a component nobody can see is a component nobody maintains.
 * That half is a warning, not a failure: a modifier can legitimately be there
 * for consumers without earning its own demo.
 */

import { readFileSync } from 'node:fs'
import { fileURLToPath } from 'node:url'
import { dirname, join } from 'node:path'

const here = dirname(fileURLToPath(import.meta.url))
const html = ['index.html', 'example.html'].map((f) => readFileSync(join(here, f), 'utf8')).join('\n')
const css = readFileSync(join(here, 'evoheim.css'), 'utf8')

// Classes the markup asks for
const used = new Set()
for (const [, value] of html.matchAll(/\bclass="([^"]*)"/g)) {
  for (const name of value.split(/\s+/)) {
    if (name.startsWith('evh-')) used.add(name)
  }
}

// Classes the stylesheet defines. Comments are stripped first: this file
// documents class names in prose, and a name that only appears in a comment is
// exactly the drift we are looking for.
const defined = new Set()
const rules = css.replace(/\/\*[\s\S]*?\*\//g, '')
for (const [, name] of rules.matchAll(/\.(evh-[a-z0-9_-]+)/g)) defined.add(name)

const missing = [...used].filter((c) => !defined.has(c)).sort()
const unused = [...defined].filter((c) => !used.has(c)).sort()

if (unused.length) {
  console.warn(`⚠ ${unused.length} classes without a demo:`)
  console.warn('  ' + unused.join(' '))
}

if (missing.length) {
  console.error(`\n✗ ${missing.length} classes used in the pages without a rule in evoheim.css:`)
  console.error('  ' + missing.join(' '))
  process.exit(1)
}

console.log(`\n✓ ${used.size} classes used in the pages exist in evoheim.css`)
