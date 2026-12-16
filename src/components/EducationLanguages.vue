<script setup lang="ts">
import { computed } from 'vue'
import { t } from '../i18n'
import { GraduationCap, Languages, Award } from 'lucide-vue-next'

const education = computed(() => t.value.education.items)
const languages = computed(() => t.value.education.languagesList)
</script>

<template>
  <section id="education" class="section-wrap">
    <div class="mb-10 max-w-4xl sm:mb-12">
      <h2 class="font-display text-[clamp(2.5rem,6.2vw,5rem)] font-bold leading-[0.98] tracking-[-0.04em]">
        {{ t.education.titleMain }} <span class="text-accent">{{ t.education.titleAccent }}</span>
      </h2>
    </div>

    <div class="grid grid-cols-1 items-start gap-8 lg:grid-cols-12">
      <div class="space-y-4 lg:col-span-7">
        <div class="mb-2 flex items-center gap-2.5">
          <span class="grid h-9 w-9 place-items-center rounded-lg bg-accent-soft text-accent">
            <GraduationCap class="h-4 w-4" />
          </span>
          <h3 class="font-display text-2xl font-bold tracking-[-0.02em]">{{ t.education.degreesTitle }}</h3>
        </div>

        <div v-for="(edu, idx) in education" :key="idx" class="card card-hover p-6 sm:p-7">
          <div class="mb-2 flex flex-wrap items-start justify-between gap-3">
            <h4 class="font-display text-xl font-bold leading-tight tracking-[-0.02em] sm:text-2xl">{{ edu.degree }}</h4>
            <span class="shrink-0 rounded-full bg-accent-soft px-3 py-1 text-xs font-semibold text-accent">{{ edu.status }}</span>
          </div>
          <div class="text-base font-medium text-accent">{{ edu.institution }}</div>
          <div class="mt-1 text-base text-muted">{{ edu.department }}</div>
          <div class="mt-4 border-t border-line pt-3 font-mono text-sm text-faint">{{ edu.period }}</div>
        </div>
      </div>

      <div class="space-y-4 lg:col-span-5">
        <div class="mb-2 flex items-center gap-2.5">
          <span class="grid h-9 w-9 place-items-center rounded-lg bg-accent-soft text-accent">
            <Languages class="h-4 w-4" />
          </span>
          <h3 class="font-display text-2xl font-bold tracking-[-0.02em]">{{ t.education.languagesTitle }}</h3>
        </div>

        <div class="card space-y-6 p-6 sm:p-7">
          <div v-for="lang in languages" :key="lang.name">
            <div class="mb-2 flex items-center justify-between gap-2">
              <span class="font-display text-lg font-bold">{{ lang.name }}</span>
              <span class="text-sm font-semibold text-accent">{{ lang.level }}</span>
            </div>
            <div
              class="h-2 w-full overflow-hidden rounded-full bg-surface-2"
              role="progressbar"
              :aria-valuenow="lang.percentage"
              aria-valuemin="0"
              aria-valuemax="100"
              :aria-label="lang.name"
            >
              <div
                class="h-full rounded-full bg-gradient-to-r from-accent-solid to-accent-hover transition-all duration-1000"
                :style="{ width: `${lang.percentage}%` }"
              />
            </div>
            <div class="mt-2 flex justify-between gap-3 text-sm text-muted">
              <span>{{ lang.description }}</span>
              <span class="font-mono">{{ lang.percentage }}%</span>
            </div>
          </div>

          <div class="flex items-start gap-3 rounded-xl bg-surface-2 p-4">
            <Award class="mt-0.5 h-5 w-5 shrink-0 text-accent" />
            <div class="text-base leading-[1.5] text-muted">
              <strong class="text-fg">{{ t.education.internationalBadge }}</strong> {{ t.education.internationalDesc }}
            </div>
          </div>
        </div>
      </div>
    </div>
  </section>
</template>
