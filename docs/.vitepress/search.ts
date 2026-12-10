// Local search settings. Used by config.ts and by search.test.ts.
//
// The default MiniSearch tokenizer drops punctuation, so a search for ":=", "**" or "->"
// finds nothing. This tokenizer keeps Python operator tokens as search terms.
//
// VitePress sends these functions to the browser as source text (serializeFunctions), so
// each function must be self-contained: no imports and no references to outer variables.

export function tokenize(text: string): string[] {
  // Longest first. Python operators and delimiters that a reader can type in the search box.
  const OPS = [
    '**=', '//=', '>>=', '<<=', '...', '->', ':=', '**', '//', '>>', '<<', '<=', '>=', '==', '!=',
    '+=', '-=', '*=', '/=', '%=', '@=', '&=', '|=', '^=',
    '+', '-', '*', '/', '%', '@', '&', '|', '^', '~', '<', '>', '=', '!', ':', ';',
  ]
  const decoded = text
    .replace(/&lt;/g, '<')
    .replace(/&gt;/g, '>')
    .replace(/&quot;/g, '"')
    .replace(/&#0?39;|&#x27;/g, "'")
    .replace(/&amp;/g, '&')
  const tokens: string[] = []
  for (const chunk of decoded.split(/[\s\p{Z}]+/u)) {
    if (!chunk) continue
    // Words. Keep identifiers whole ("__init__", "match_args") and also their parts.
    for (const word of chunk.split(/[^\p{L}\p{N}_]+/u)) {
      if (!word) continue
      tokens.push(word)
      if (word.includes('_')) for (const part of word.split('_')) if (part) tokens.push(part)
    }
    // Operator tokens inside each run of symbol characters, longest match first.
    for (const run of chunk.match(/[^\p{L}\p{N}_]+/gu) ?? []) {
      let i = 0
      while (i < run.length) {
        const op = OPS.find((o) => run.startsWith(o, i))
        if (op) tokens.push(op)
        i += op ? op.length : 1
      }
    }
    // A keyword with a star, for example "except*".
    const star = chunk.match(/^[`'"(]*([a-z]+\*)[`'"),.:;]*$/)
    if (star) tokens.push(star[1])
  }
  return tokens
}

// Fuzzy and prefix matching help with words, but a symbol must match exactly:
// a search for "*" must not also return every "**" and "*=".
export function fuzzy(term: string): number | false {
  return /^[\p{L}\p{N}_]+$/u.test(term) ? 0.2 : false
}

export function prefix(term: string): boolean {
  return /^[\p{L}\p{N}_]+$/u.test(term)
}

export const miniSearchOptions = { tokenize }

export const searchOptions = {
  fuzzy,
  prefix,
  boost: { title: 4, text: 2, titles: 1 },
}
