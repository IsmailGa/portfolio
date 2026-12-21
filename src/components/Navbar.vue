<script setup lang="ts">
import { ref, computed, watch, onMounted, onUnmounted } from 'vue'
import { t } from '../i18n'
import LangSwitch from './LangSwitch.vue'
import { soundManager } from '../utils/sound'
import { theme, toggleTheme } from '../utils/theme'
import { Volume2, VolumeX, Menu, X, FileDown, Send, ArrowUpRight, Sun, Moon } from 'lucide-vue-next'

const isMuted = ref(false)
const isScrolled = ref(false)
const mobileMenuOpen = ref(false)
const activeSection = ref('hero')

const navLinks = computed(() => [
  { name: t.value.nav.work, href: '#work', id: 'work' },
  { name: t.value.nav.capabilities, href: '#capabilities', id: 'capabilities' },
  { name: t.value.nav.about, href: '#about', id: 'about' },
  { name: t.value.nav.education, href: '#education', id: 'education' },
  { name: t.value.nav.contact, href: '#contact', id: 'contact' }
])

const toggleSound = () => {
  isMuted.value = soundManager.toggleMute()
}

const onToggleTheme = () => {
  toggleTheme()
  soundManager.playClick()
}

const handleLinkClick = (href?: string) => {
  soundManager.playClick()
  mobileMenuOpen.value = false
  if (href) activeSection.value = href.replace('#', '')
}

watch(mobileMenuOpen, (isOpen) => {
  document.body.style.overflow = isOpen ? 'hidden' : ''
})

const sectionIds = ['hero', 'work', 'capabilities', 'about', 'education', 'contact']
let observer: IntersectionObserver | null = null
let ticking = false

const onScroll = () => {
  if (ticking) return
  ticking = true
  requestAnimationFrame(() => {
    const scrolled = window.scrollY > 20
    if (scrolled !== isScrolled.value) isScrolled.value = scrolled
    ticking = false
  })
}

onMounted(() => {
  window.addEventListener('scroll', onScroll, { passive: true })
  onScroll()

  // Active section = the one crossing the upper third of the viewport
  observer = new IntersectionObserver(
    (entries) => {
      for (const e of entries) if (e.isIntersecting) activeSection.value = e.target.id
    },
    { rootMargin: '-30% 0px -60% 0px' }
  )
  sectionIds.forEach((id) => {
    const el = document.getElementById(id)
    if (el) observer!.observe(el)
  })
})

onUnmounted(() => {
  window.removeEventListener('scroll', onScroll)
  observer?.disconnect()
  document.body.style.overflow = ''
})
</script>

<template>
  <header
    class="fixed top-0 inset-x-0 z-40 transition-all duration-300"
    :class="isScrolled ? 'py-2.5' : 'py-4 sm:py-5'"
  >
    <div
      class="mx-auto flex max-w-[calc(70rem+2.5rem)] items-center justify-between gap-3 px-3 transition-all duration-300 sm:max-w-[calc(70rem+3rem)] sm:px-4"
    >
      <div
        class="flex w-full items-center justify-between gap-3 rounded-2xl px-3 py-2 sm:px-4 transition-all duration-300"
        :class="isScrolled ? 'bg-surface/90 backdrop-blur-xl border border-line' : 'border border-transparent'"
      >
        <!-- Brand -->
        <a href="#hero" class="flex items-center gap-2.5 shrink-0" @click="handleLinkClick('#hero')">
          <span class="grid h-9 w-9 place-items-center rounded-xl bg-accent-solid text-on-accent font-display font-bold text-sm">
            IG
          </span>
          <span class="font-display font-semibold text-[15px] tracking-tight hidden xs:inline">Ismail Gayratov</span>
        </a>

        <!-- Desktop nav -->
        <nav class="hidden lg:flex items-center gap-1" aria-label="Primary">
          <a
            v-for="link in navLinks"
            :key="link.id"
            :href="link.href"
            class="relative whitespace-nowrap px-3 py-2 rounded-lg text-sm font-medium transition-colors"
            :class="activeSection === link.id ? 'text-fg' : 'text-muted hover:text-fg'"
            @click="handleLinkClick(link.href)"
          >
            {{ link.name }}
            <span
              class="absolute left-3.5 right-3.5 -bottom-0.5 h-0.5 rounded-full bg-accent-solid transition-transform duration-300 origin-left"
              :class="activeSection === link.id ? 'scale-x-100' : 'scale-x-0'"
            />
          </a>
        </nav>

        <!-- Actions -->
        <div class="flex items-center gap-2 shrink-0">
          <LangSwitch class="hidden sm:inline-grid" />

          <button
            type="button"
            class="icon-btn"
            :aria-label="theme === 'dark' ? 'Switch to light theme' : 'Switch to dark theme'"
            @click="onToggleTheme"
          >
            <Transition name="icon-swap" mode="out-in">
              <Sun v-if="theme === 'dark'" key="sun" class="h-4 w-4" />
              <Moon v-else key="moon" class="h-4 w-4" />
            </Transition>
          </button>

          <button
            type="button"
            class="icon-btn hidden sm:grid"
            :aria-label="isMuted ? 'Unmute interface sounds' : 'Mute interface sounds'"
            @click="toggleSound"
          >
            <Transition name="icon-swap" mode="out-in">
              <VolumeX v-if="isMuted" key="off" class="h-4 w-4" />
              <Volume2 v-else key="on" class="h-4 w-4" />
            </Transition>
          </button>

          <a
            href="/Ismail_Gayratov_Resume.pdf"
            download="Ismail_Gayratov_Resume.pdf"
            class="btn-primary group hidden xl:inline-flex h-10 items-center gap-2 px-5 text-sm font-semibold"
            @click="soundManager.playChime()"
          >
            <FileDown class="h-4 w-4 transition-transform group-hover:translate-y-0.5" />
            <span>{{ t.nav.resume }}</span>
          </a>

          <button
            type="button"
            class="icon-btn lg:hidden text-fg"
            aria-label="Open navigation menu"
            @click="mobileMenuOpen = true; soundManager.playClick()"
          >
            <Menu class="h-5 w-5" />
          </button>
        </div>
      </div>
    </div>
  </header>

  <!-- Mobile drawer -->
  <Teleport to="body">
    <transition
      enter-active-class="transition duration-250 ease-out"
      enter-from-class="opacity-0 -translate-y-3"
      enter-to-class="opacity-100 translate-y-0"
      leave-active-class="transition duration-150 ease-in"
      leave-from-class="opacity-100 translate-y-0"
      leave-to-class="opacity-0 -translate-y-3"
    >
      <div
        v-if="mobileMenuOpen"
        class="fixed inset-0 z-[999] flex flex-col bg-bg text-fg lg:hidden"
        role="dialog"
        aria-modal="true"
      >
        <div class="flex items-center justify-between px-4 py-4 border-b border-line">
          <div class="flex items-center gap-2.5">
            <span class="grid h-9 w-9 place-items-center rounded-xl bg-accent-solid text-on-accent font-display font-bold text-sm">IG</span>
            <span class="font-display font-semibold">Ismail Gayratov</span>
          </div>
          <div class="flex items-center gap-2">
            <button
              type="button"
              class="icon-btn"
              :aria-label="theme === 'dark' ? 'Switch to light theme' : 'Switch to dark theme'"
              @click="onToggleTheme"
            >
              <Transition name="icon-swap" mode="out-in">
                <Sun v-if="theme === 'dark'" key="sun" class="h-4 w-4" />
                <Moon v-else key="moon" class="h-4 w-4" />
              </Transition>
            </button>
            <button
              type="button"
              class="icon-btn text-fg"
              aria-label="Close navigation menu"
              @click="mobileMenuOpen = false; soundManager.playClick()"
            >
              <X class="h-5 w-5" />
            </button>
          </div>
        </div>

        <div class="flex-1 overflow-y-auto px-5 py-6">
          <LangSwitch size="lg" class="mb-6" />

          <a
            v-for="(link, idx) in navLinks"
            :key="link.id"
            :href="link.href"
            class="flex items-center justify-between border-b border-line py-4 active:opacity-70"
            @click="handleLinkClick(link.href)"
          >
            <div class="flex items-baseline gap-4">
              <span class="font-mono text-xs text-accent">0{{ idx + 1 }}</span>
              <span class="font-display text-2xl font-semibold" :class="activeSection === link.id ? 'text-accent' : ''">
                {{ link.name }}
              </span>
            </div>
            <ArrowUpRight class="h-5 w-5 text-faint" />
          </a>
        </div>

        <div class="space-y-2.5 border-t border-line p-5">
          <a
            href="/Ismail_Gayratov_Resume.pdf"
            download="Ismail_Gayratov_Resume.pdf"
            class="btn-primary flex h-13 w-full items-center justify-center gap-2 text-base font-semibold"
            @click="soundManager.playChime(); mobileMenuOpen = false"
          >
            <FileDown class="h-4 w-4" />
            <span>{{ t.nav.downloadPdf }}</span>
          </a>
          <a
            href="https://t.me/theiiisssaaa"
            target="_blank"
            rel="noopener"
            class="btn-ghost flex h-13 w-full items-center justify-center gap-2 text-base font-semibold"
            @click="mobileMenuOpen = false"
          >
            <Send class="h-4 w-4 text-accent" />
            <span>@theiiisssaaa</span>
            <ArrowUpRight class="h-4 w-4 text-faint" />
          </a>
        </div>
      </div>
    </transition>
  </Teleport>
</template>
