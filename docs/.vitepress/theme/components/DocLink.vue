<script setup lang="ts">
// Link to the exact section of the official documentation (SPEC 8.1).
// Usage: <DocLink href="https://docs.python.org/3.15/reference/expressions.html#slicings" />
// scripts/check_entries.py confirms that the anchor exists in data/objects-3.15.inv.
import { computed } from 'vue'

const props = defineProps<{ href: string; label?: string }>()

const text = computed(() => {
  if (props.label) return props.label
  const path = props.href.replace(/^https:\/\/docs\.python\.org\/[\d.]+\//, '')
  return path.replace(/\.html/, '')
})
</script>

<template>
  <p class="doc-link">
    <span class="doc-link-label">Official docs:</span>
    <a :href="href" target="_blank" rel="noreferrer">{{ text }}</a>
  </p>
</template>

<style scoped>
.doc-link {
  margin: 8px 0 0;
  font-size: 13px;
  color: var(--vp-c-text-2);
}
.doc-link-label {
  margin-right: 6px;
}
.doc-link a {
  font-family: var(--vp-font-family-mono);
}
</style>
