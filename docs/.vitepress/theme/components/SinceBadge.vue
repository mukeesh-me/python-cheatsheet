<script setup lang="ts">
// "3.x+" badge for a feature added in Python 3.8 or later (SPEC 8.1, 11).
// Usage: <SinceBadge v="3.12" />
defineProps<{ v: string }>()
</script>

<template>
  <span class="since-badge" :title="`Added in Python ${v}`">{{ v }}+</span>
</template>

<style scoped>
.since-badge {
  display: inline-block;
  margin: 0 0 4px;
  padding: 0 8px;
  border: 1px solid var(--vp-c-brand-1);
  border-radius: 10px;
  font-family: var(--vp-font-family-mono);
  font-size: 12px;
  font-weight: 600;
  line-height: 20px;
  color: var(--vp-c-brand-1);
}
</style>
