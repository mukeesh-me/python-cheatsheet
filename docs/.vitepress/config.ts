import { existsSync } from 'node:fs'
import { fileURLToPath } from 'node:url'
import { defineConfig, type DefaultTheme } from 'vitepress'
import { miniSearchOptions, searchOptions } from './search.ts'

const docsDir = fileURLToPath(new URL('..', import.meta.url))

type Page = [text: string, link: string]
type Group = { text: string; pages?: Page[]; groups?: { text: string; pages: Page[] }[] }

// Every page of the site. A page appears in the sidebar and on the home grid
// only when its Markdown file exists, so the navigation never has dead links.
const NAV: Group[] = [
  {
    text: 'Syntax',
    groups: [
      {
        text: 'Basics',
        pages: [
          ['Program structure', '/syntax/program-structure'],
          ['Names and keywords', '/syntax/names-and-keywords'],
          ['Literals', '/syntax/literals'],
          ['Assignment', '/syntax/assignment'],
          ['Other statements', '/syntax/other-statements'],
        ],
      },
      {
        text: 'Strings',
        pages: [
          ['f-strings and template strings', '/syntax/f-strings'],
          ['Format specification mini-language', '/syntax/format-spec'],
          ['Other string formatting', '/syntax/string-formatting'],
        ],
      },
      {
        text: 'Expressions',
        pages: [
          ['Operators', '/syntax/operators'],
          ['Indexing and slicing', '/syntax/indexing-and-slicing'],
          ['Comprehensions and generator expressions', '/syntax/comprehensions'],
        ],
      },
      {
        text: 'Control flow',
        pages: [
          ['Conditionals', '/syntax/conditionals'],
          ['Loops', '/syntax/loops'],
          ['Pattern matching', '/syntax/pattern-matching'],
          ['Exceptions', '/syntax/exceptions'],
          ['Context managers', '/syntax/context-managers'],
        ],
      },
      {
        text: 'Functions',
        pages: [
          ['Functions: definition', '/syntax/functions-definition'],
          ['Functions: calls', '/syntax/functions-calls'],
          ['Functions: other forms', '/syntax/functions-other'],
          ['Decorators', '/syntax/decorators'],
          ['Generators and iterators', '/syntax/generators'],
          ['Async syntax', '/syntax/async'],
        ],
      },
      {
        text: 'Classes',
        pages: [
          ['Classes', '/syntax/classes'],
          ['Special methods', '/syntax/special-methods'],
        ],
      },
      {
        text: 'Modules and types',
        pages: [
          ['Imports', '/syntax/imports'],
          ['Type hint syntax', '/syntax/type-hints'],
        ],
      },
    ],
  },
  {
    text: 'Core types',
    pages: [
      ['Numbers', '/types/numbers'],
      ['str', '/types/str'],
      ['list', '/types/list'],
      ['tuple', '/types/tuple'],
      ['dict', '/types/dict'],
      ['set and frozenset', '/types/set'],
      ['range', '/types/range'],
      ['bytes, bytearray, memoryview', '/types/bytes'],
      ['Truth values and comparisons', '/types/truth-values'],
      ['Copy and mutability', '/types/copy-and-mutability'],
    ],
  },
  {
    text: 'Built-in functions',
    pages: [
      ['Numbers and math', '/builtins/numbers-and-math'],
      ['Type constructors and conversion', '/builtins/constructors'],
      ['Iteration', '/builtins/iteration'],
      ['Objects, attributes, and types', '/builtins/objects-and-types'],
      ['Input and output', '/builtins/input-output'],
      ['Code execution and scope', '/builtins/code-execution'],
      ['Built-in constants', '/builtins/constants'],
      ['Built-in exceptions', '/builtins/exceptions'],
      ['A to Z', '/builtins/a-to-z'],
    ],
  },
  {
    text: 'Reference',
    pages: [
      ['Standard library index', '/stdlib'],
      ['Symbol and keyword index', '/symbols'],
      ['Coverage report', '/coverage'],
    ],
  },
]

const exists = ([, link]: Page) => existsSync(`${docsDir}${link.slice(1)}.md`)
const items = (pages: Page[] = []): DefaultTheme.SidebarItem[] =>
  pages.filter(exists).map(([text, link]) => ({ text, link }))

function sidebar(): DefaultTheme.SidebarItem[] {
  return NAV.map((group) => ({
    text: group.text,
    collapsed: false,
    items: [
      ...items(group.pages),
      ...(group.groups ?? [])
        .map((sub) => ({ text: sub.text, collapsed: false, items: items(sub.pages) }))
        .filter((sub) => sub.items.length > 0),
    ],
  })).filter((group) => group.items.length > 0)
}

export default defineConfig({
  title: 'Python Core Reference',
  description: 'Every syntax form, built-in, and core type of Python 3.15 on dense lookup pages.',
  lang: 'en',
  // Project site: /<repository-name>/. User site or custom domain: /. Set by deploy.yml.
  base: process.env.VITEPRESS_BASE || '/',
  cleanUrls: true,
  lastUpdated: false,
  // The default dead-link check stays on. Do not set ignoreDeadLinks.

  markdown: {
    // Shiki has no "pycon" grammar. Highlight it as Python; the copy handler still sees
    // the "language-pycon" class and removes prompts and output.
    languageAlias: { pycon: 'python' },
    // High-contrast themes: the token colors of github-light and github-dark (comments, strings,
    // the red >>> prompt) are below WCAG AA on the code block background (see ui.test.ts).
    theme: { light: 'github-light-high-contrast', dark: 'github-dark-high-contrast' },
    // Inline code such as `{{` or `{x:{w}}` must not be read as a Vue interpolation.
    // VitePress marks code blocks v-pre; do the same for inline code.
    config(md) {
      const render = md.renderer.rules.code_inline!
      md.renderer.rules.code_inline = (...args) => render(...args).replace(/^<code/, '<code v-pre')
    },
  },

  themeConfig: {
    sidebar: sidebar(),
    outline: { level: 2, label: 'On this page' },
    search: {
      provider: 'local',
      options: {
        detailedView: true,
        // Custom tokenizer keeps operators such as := and ** searchable.
        miniSearch: { options: miniSearchOptions, searchOptions },
      },
    },
    docFooter: { prev: false, next: false },
    notFound: {
      title: 'Page not found',
      quote: 'Search for the construct below.',
      linkText: 'Go to the home page',
    },
  },
})
