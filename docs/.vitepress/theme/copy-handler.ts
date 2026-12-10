// Copy handler for pycon blocks (SPEC 8.4).
//
// VitePress copies the text of a code block as it is. For a pycon block, the reader wants
// code that runs: no ">>> " and "... " prompts and no output lines. This handler listens in
// the capture phase, so it runs before the default VitePress handler and stops it.

/** Convert the lines of an interactive session to runnable code. */
export function pyconToCode(text: string): string {
  const out: string[] = []
  let inCode = false
  for (const line of text.replace(/\n$/, '').split('\n')) {
    if (line === '>>>' || line.startsWith('>>> ')) {
      out.push(line.slice(4))
      inCode = true
    } else if (inCode && (line === '...' || line.startsWith('... '))) {
      out.push(line.slice(4))
    } else {
      inCode = false // an output line
    }
  }
  // Remove blank continuation lines at the end of a block (they only close the block).
  while (out.length && out[out.length - 1].trim() === '') out.pop()
  return out.join('\n') + '\n'
}

async function writeClipboard(text: string): Promise<void> {
  try {
    await navigator.clipboard.writeText(text)
  } catch {
    const el = document.createElement('textarea')
    el.value = text
    el.setAttribute('readonly', '')
    el.style.position = 'absolute'
    el.style.left = '-9999px'
    document.body.appendChild(el)
    el.select()
    document.execCommand('copy')
    el.remove()
  }
}

const timers = new WeakMap<Element, ReturnType<typeof setTimeout>>()

export function installPyconCopyHandler(): void {
  window.addEventListener(
    'click',
    (event) => {
      const button = event.target as HTMLElement | null
      if (!button?.matches?.('div.language-pycon > button.copy')) return
      const pre = button.parentElement?.querySelector('pre')
      if (!pre) return
      event.stopImmediatePropagation()
      event.stopPropagation()
      const lines = [...pre.querySelectorAll('span.line')].map((l) => l.textContent ?? '')
      writeClipboard(pyconToCode(lines.join('\n'))).then(() => {
        button.classList.add('copied')
        clearTimeout(timers.get(button))
        timers.set(
          button,
          setTimeout(() => {
            button.classList.remove('copied')
            button.blur()
          }, 2000),
        )
      })
    },
    { capture: true },
  )
}
