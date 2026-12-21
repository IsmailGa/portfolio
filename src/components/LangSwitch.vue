<script setup lang="ts">
import { computed } from 'vue'
import { currentLang, setLanguage, type Language } from '../i18n'
import { soundManager } from '../utils/sound'

withDefaults(defineProps<{ size?: 'md' | 'lg' }>(), { size: 'md' })

const languages: Language[] = ['RU', 'EN', 'UZ']
const activeIdx = computed(() => Math.max(0, languages.indexOf(currentLang.value)))

const pick = (code: Language) => {
  if (currentLang.value === code) return
  setLanguage(code)
  soundManager.playClick()
}
</script>

<template>
  <div
    class="seg"
    :class="size === 'lg' ? 'seg--lg' : ''"
    :style="{ '--seg-count': languages.length, '--seg-idx': activeIdx }"
    role="group"
    aria-label="Language"
  >
    <span class="seg-thumb" aria-hidden="true" />
    <button
      v-for="lang in languages"
      :key="lang"
      type="button"
      class="seg-item"
      :class="{ 'is-active': currentLang === lang }"
      :aria-pressed="currentLang === lang"
      @click="pick(lang)"
    >
      {{ lang }}
    </button>
  </div>
</template>
