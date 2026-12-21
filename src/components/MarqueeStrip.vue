<script setup lang="ts">
import { computed } from 'vue'
import { t } from '../i18n'

const items = computed(() => t.value.ticker)
</script>

<template>
  <div class="relative z-10 overflow-x-clip py-6" aria-hidden="true">
    <div class="marquee-pause brand-field w-full select-none py-4 sm:py-5 -rotate-[1.5deg] scale-x-[1.03]">
      <div class="animate-marquee items-center whitespace-nowrap">
        <div v-for="loop in 2" :key="loop" class="flex items-center">
          <div v-for="(item, idx) in items" :key="idx" class="flex items-center">
            <span class="px-6 font-display text-base font-bold tracking-[-0.01em] sm:text-lg">{{ item }}</span>
            <span class="h-1.5 w-1.5 rounded-full bg-on-accent/60" />
          </div>
        </div>
      </div>
    </div>
  </div>
</template>
