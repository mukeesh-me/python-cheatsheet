// Search test. Run after a build: npm run build && npm run test:search
//
// Loads the local search index from the build output with the same options as the site,
// runs each query, and requires an expected entry in the first three results.
import assert from 'node:assert/strict'
import { readdirSync } from 'node:fs'
import { test } from 'node:test'
import { fileURLToPath, pathToFileURL } from 'node:url'
import MiniSearch from 'minisearch'
import { miniSearchOptions, searchOptions } from './search.ts'

const TOP = 3

// Query -> accepted entries ("/page#id"). Any one of them in the top three passes.
// Later phases add pages (for example types/dict, builtins/iteration); add them here too.
const QUERIES: Record<string, string[]> = {
  walrus: ['/syntax/operators#assignment-expression'],
  ':=': ['/syntax/operators#assignment-expression'],
  slice: ['/syntax/indexing-and-slicing#slicing', '/builtins/constructors#slice'],
  'star unpacking': ['/syntax/assignment#starred', '/syntax/functions-calls#star-unpacking'],
  'keyword-only': ['/syntax/functions-definition#keyword-only'],
  'positional-only': ['/syntax/functions-definition#positional-only'],
  'f-string': ['/syntax/f-strings#f-string'],
  'format spec': ['/syntax/format-spec#overview'],
  'except*': ['/syntax/exceptions#except-star'],
  match: ['/syntax/pattern-matching#match'],
  'yield from': ['/syntax/generators#yield-from'],
  nonlocal: ['/syntax/functions-other#nonlocal', '/syntax/other-statements#nonlocal'],
  lambda: ['/syntax/functions-other#lambda'],
  decorator: ['/syntax/decorators#function-decorators'],
  'dict merge': ['/syntax/operators#set-dict-operators', '/types/dict#merge'],
  ternary: ['/syntax/operators#conditional-expression', '/syntax/conditionals#conditional-expression'],
  zip: ['/syntax/loops#zip', '/builtins/iteration#zip'],
  enumerate: ['/syntax/loops#enumerate', '/builtins/iteration#enumerate'],
  'type statement': ['/syntax/type-hints#type-statement'],
  'async with': ['/syntax/async#async-with', '/syntax/context-managers#async-with'],
}

const dist = fileURLToPath(new URL('./dist/assets/chunks/', import.meta.url))
const base = (process.env.VITEPRESS_BASE || '/').replace(/\/$/, '')

async function loadIndex(): Promise<MiniSearch> {
  const file = readdirSync(dist).find((f) => f.startsWith('@localSearchIndexroot.'))
  assert.ok(file, 'no search index in the build output; run npm run build first')
  const json: string = (await import(pathToFileURL(dist + file).href)).default
  return MiniSearch.loadJSON(json, {
    fields: ['title', 'titles', 'text'],
    storeFields: ['title', 'titles'],
    searchOptions,
    ...miniSearchOptions,
  })
}

const index = await loadIndex()

for (const [query, accepted] of Object.entries(QUERIES)) {
  test(`search "${query}"`, () => {
    const top = index
      .search(query)
      .slice(0, TOP)
      .map((r) => String(r.id).slice(base.length))
    assert.ok(
      top.some((id) => accepted.includes(id)),
      `expected one of ${accepted.join(', ')} in the first ${TOP} results, got: ${top.join(', ') || '(none)'}`,
    )
  })
}
