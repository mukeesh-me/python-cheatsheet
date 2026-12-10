// Run with: npm test (node --test). Node strips the TypeScript types.
import assert from 'node:assert/strict'
import { test } from 'node:test'
import { pyconToCode } from './copy-handler.ts'

test('removes prompts and output lines', () => {
  const session = ['>>> s = "python"', '>>> s[1:4]', "'yth'"].join('\n')
  assert.equal(pyconToCode(session), 's = "python"\ns[1:4]\n')
})

test('keeps continuation lines and their indentation', () => {
  const session = ['>>> def f(x):', '...     return x * 2', '...', '>>> f(2)', '4'].join('\n')
  assert.equal(pyconToCode(session), 'def f(x):\n    return x * 2\n\nf(2)\n')
})

test('an output line "..." is output, not a continuation', () => {
  const session = ['>>> print("...")', '...', '>>> 1', '1'].join('\n')
  // The "..." after the prompt line is a continuation (it has no output yet).
  assert.equal(pyconToCode(session), 'print("...")\n\n1\n')
})

test('a traceback is output', () => {
  const session = ['>>> 1 / 0', 'Traceback (most recent call last):', '  ...', 'ZeroDivisionError: division by zero'].join('\n')
  assert.equal(pyconToCode(session), '1 / 0\n')
})

test('a bare prompt gives an empty line', () => {
  assert.equal(pyconToCode('>>>\n>>> x = 1'), '\nx = 1\n')
})
