<script setup lang="ts">
import { ref, reactive, computed, onMounted, onUnmounted, watch, nextTick } from 'vue'
import { t } from '../i18n'
import { soundManager } from '../utils/sound'
import { X, ZoomIn } from 'lucide-vue-next'
import trustDashboard from '../assets/cases/trustbank/main-hero.png'
import trustAuth from '../assets/cases/trustbank/trust-auth.png'
import multicardAuth from '../assets/cases/multicard(rhmt)/mutlicard-auth.png'
import yslpHome from '../assets/cases/yslp/ylsp-main-banner.png'
import yslpLeadership from '../assets/cases/yslp/yslp-leadership.png'
import yslpNews from '../assets/cases/yslp/yslp-news.png'

type ShotKey = 'dashboard' | 'auth' | 'home' | 'leadership' | 'news'
type Shot = { key: ShotKey; src: string; url: string }
const shotsById: Record<string, Shot[]> = {
  trustbank: [
    { key: 'dashboard', src: trustDashboard, url: 'Trustbank DBO · Dashboard' },
    { key: 'auth', src: trustAuth, url: 'Trustbank DBO · Login' }
  ],
  yslp: [
    { key: 'home', src: yslpHome, url: 'YSLP · Home' },
    { key: 'leadership', src: yslpLeadership, url: 'YSLP · Leadership' },
    { key: 'news', src: yslpNews, url: 'YSLP · News' }
  ],
  multicard: [{ key: 'auth', src: multicardAuth, url: 'Rahmat Hub · Login' }]
}

const items = computed(() => t.value.work.items)
const pad = (n: number) => String(n).padStart(2, '0')

/* ------------------------------------------------------------------
   Desktop: the section pins to the viewport and scrolling down swaps
   the case on the right. Each case owns STEP of the scroll track.
   Mobile: cases are stacked; a sticky strip follows the one in view.
------------------------------------------------------------------- */
const STEP_VH = 70

const activeIndex = ref(0)
const stepProgress = ref(0) // 0..1 inside the active case (desktop)
const direction = ref<'next' | 'prev'>('next')
const active = computed(() => items.value[activeIndex.value] ?? items.value[0])

const trackEl = ref<HTMLElement | null>(null)
const stripEl = ref<HTMLElement | null>(null)
const stripWrap = ref<HTMLElement | null>(null)
const stripStuck = ref(false)
const mobileEls = new Map<string, HTMLElement>()
const setMobileEl = (id: string) => (el: unknown) => {
  if (el instanceof HTMLElement) mobileEls.set(id, el)
  else mobileEls.delete(id)
}

const isDesktop = ref(false)
let mq: MediaQueryList | null = null

const trackRange = () => {
  const el = trackEl.value
  if (!el) return { start: 0, range: 1 }
  const start = el.getBoundingClientRect().top + window.scrollY
  return { start, range: Math.max(1, el.offsetHeight - window.innerHeight) }
}

const trackEndMobile = () => {
  const last = mobileEls.get(items.value[items.value.length - 1]?.id ?? '')
  return last ? last.getBoundingClientRect().bottom : 0
}

let ticking = false
const measure = () => {
  ticking = false
  const n = items.value.length
  if (!n) return

  if (isDesktop.value) {
    const { start, range } = trackRange()
    const p = Math.min(0.9999, Math.max(0, (window.scrollY - start) / range))
    const idx = Math.floor(p * n)
    stepProgress.value = p * n - idx
    if (idx !== activeIndex.value) activeIndex.value = idx
    return
  }

  const wrap = stripWrap.value
  if (wrap) {
    const stickTop = parseFloat(getComputedStyle(wrap).top) || 0
    const sectionEnd = trackEndMobile()
    stripStuck.value = wrap.getBoundingClientRect().top <= stickTop + 1 && sectionEnd > stickTop + wrap.offsetHeight
  }

  const line = window.innerHeight * 0.4
  let idx = 0
  items.value.forEach((item, i) => {
    const el = mobileEls.get(item.id)
    if (el && el.getBoundingClientRect().top <= line) idx = i
  })
  const el = mobileEls.get(items.value[idx].id)
  if (el) {
    const r = el.getBoundingClientRect()
    stepProgress.value = Math.min(1, Math.max(0, (line - r.top) / r.height))
  }
  if (idx !== activeIndex.value) activeIndex.value = idx
}
const onScroll = () => {
  if (ticking) return
  ticking = true
  requestAnimationFrame(measure)
}

watch(activeIndex, async (now, before) => {
  direction.value = now > before ? 'next' : 'prev'
  // keep the active chip visible in the mobile strip (horizontal only)
  await nextTick()
  const strip = stripEl.value
  const chip = strip?.querySelector<HTMLElement>(`[data-chip="${now}"]`)
  if (!strip || !chip || strip.scrollWidth <= strip.clientWidth) return
  strip.scrollTo({ left: chip.offsetLeft - (strip.clientWidth - chip.offsetWidth) / 2, behavior: 'smooth' })
})

const goTo = (i: number) => {
  soundManager.playClick()
  if (isDesktop.value) {
    const { start, range } = trackRange()
    const n = items.value.length
    window.scrollTo({ top: start + ((i + 0.08) / n) * range, behavior: 'smooth' })
  } else {
    const el = mobileEls.get(items.value[i].id)
    if (!el) return
    const offset = parseFloat(getComputedStyle(el).scrollMarginTop) || 0
    window.scrollTo({ top: el.getBoundingClientRect().top + window.scrollY - offset, behavior: 'smooth' })
  }
}

const onMq = () => {
  isDesktop.value = !!mq?.matches
  requestAnimationFrame(measure)
}

onMounted(() => {
  mq = window.matchMedia('(min-width: 1024px)')
  mq.addEventListener('change', onMq)
  isDesktop.value = mq.matches
  window.addEventListener('scroll', onScroll, { passive: true })
  window.addEventListener('resize', onScroll, { passive: true })
  measure()
})
onUnmounted(() => {
  mq?.removeEventListener('change', onMq)
  window.removeEventListener('scroll', onScroll)
  window.removeEventListener('resize', onScroll)
})

/* ---------- Screenshots ---------- */
const activeShot = reactive<Record<string, number>>({})
const shotsFor = (id: string) => shotsById[id] ?? []
const shotFor = (id: string) => shotsFor(id)[activeShot[id] ?? 0] ?? shotsFor(id)[0]
const pickShot = (id: string, i: number) => {
  activeShot[id] = i
  soundManager.playClick()
}

const lightbox = ref<Shot | null>(null)
const onKey = (e: KeyboardEvent) => {
  if (e.key === 'Escape') lightbox.value = null
}
watch(lightbox, (v) => {
  if (v) window.addEventListener('keydown', onKey)
  else window.removeEventListener('keydown', onKey)
})
</script>

<template>
  <section id="work" class="section-wrap">
    <div class="mb-8 max-w-4xl sm:mb-10 lg:mb-8">
      <h2 class="font-display text-[clamp(2.5rem,6.2vw,5rem)] font-bold leading-[0.98] tracking-[-0.04em]">
        {{ t.work.titleMain }} <span class="text-accent">{{ t.work.titleAccent }}</span>
      </h2>
      <p class="mt-6 max-w-2xl text-lg leading-[1.5] text-muted sm:text-xl">{{ t.work.desc }}</p>
    </div>

    <!-- ================= Desktop: pinned, scroll swaps the case ================= -->
    <div
      ref="trackEl"
      class="relative hidden lg:-mt-[88px] lg:block"
      :style="{ height: `calc(${items.length * STEP_VH}vh + 100vh)` }"
    >
      <div class="sticky top-0 flex h-screen flex-col gap-5 pb-6 pt-24">
        <!-- Company switcher (pills) -->
        <div class="flex items-center justify-between gap-6">
          <nav class="flex flex-wrap gap-2" :aria-label="t.work.selectCompany">
            <button
              v-for="(item, idx) in items"
              :key="item.id"
              type="button"
              class="relative h-12 cursor-pointer overflow-hidden rounded-full px-6 text-base font-semibold transition-colors duration-200"
              :class="activeIndex === idx ? 'bg-fg text-bg' : 'bg-surface text-muted ring-1 ring-line hover:text-fg hover:ring-line-strong'"
              @click="goTo(idx)"
            >
              <span class="relative z-10">{{ item.company }}</span>
              <span
                v-if="activeIndex === idx"
                class="absolute inset-x-0 bottom-0 h-[3px] origin-left bg-accent-solid"
                :style="{ transform: `scaleX(${Math.max(0.04, stepProgress)})` }"
              />
            </button>
          </nav>
          <span class="num shrink-0 font-mono text-base text-faint">
            <span class="text-fg">{{ pad(activeIndex + 1) }}</span> / {{ pad(items.length) }}
          </span>
        </div>

        <!-- Case (swaps on scroll) -->
        <div class="relative min-h-0 flex-1">
          <Transition :name="`case-${direction}`">
            <article :key="active.id" class="absolute inset-0 flex flex-col overflow-hidden rounded-2xl border border-line bg-surface">
              <div class="grid min-h-0 flex-1 grid-cols-[minmax(0,1fr)_320px] xl:grid-cols-[minmax(0,1fr)_380px]">
                <!-- Left: story -->
                <div data-native-scroll class="flex min-h-0 flex-col overflow-y-auto px-10 pb-8 pt-9 [scrollbar-width:thin] xl:px-12">
                  <div class="flex flex-wrap items-center gap-3 text-[15px] text-muted">
                    <span class="rounded-full bg-accent-soft px-3.5 py-1 font-semibold text-accent">{{ active.badge }}</span>
                    <span>{{ active.category }}</span>
                  </div>
                  <h3 class="mt-5 font-display text-[clamp(2.75rem,4.6vw,4.25rem)] font-bold leading-[0.95] tracking-[-0.045em]">
                    {{ active.company }}
                  </h3>
                  <p class="mt-3 text-[22px] font-semibold tracking-[-0.01em] text-accent">{{ active.role }}</p>
                  <p class="num mt-2 font-mono text-sm text-faint">{{ active.period }} · {{ active.location }}</p>

                  <ol class="mt-7 space-y-3.5">
                    <li v-for="(bullet, bIdx) in active.description" :key="bIdx" class="flex gap-4">
                      <span class="mt-[11px] h-1.5 w-1.5 shrink-0 rounded-full bg-accent-solid" />
                      <span class="text-lg leading-[1.5] text-fg/85">{{ bullet }}</span>
                    </li>
                  </ol>
                </div>

                <!-- Right: numbers, screens, stack -->
                <aside class="flex min-h-0 flex-col gap-6 overflow-hidden bg-surface-2/60 p-8 xl:p-9">
                  <dl class="grid grid-cols-2 gap-x-6 gap-y-6">
                    <div v-for="metric in active.metrics" :key="metric.label" class="min-w-0">
                      <dd class="num font-display text-[clamp(1.5rem,2vw,2rem)] font-bold leading-[1.05] tracking-[-0.03em] [overflow-wrap:anywhere]">{{ metric.value }}</dd>
                      <dt class="mt-1.5 text-[15px] text-muted">{{ metric.label }}</dt>
                    </div>
                  </dl>

                  <div v-if="shotsFor(active.id).length" class="min-h-0">
                    <div v-if="shotsFor(active.id).length > 1" class="mb-3 inline-flex gap-1 rounded-full bg-surface p-1 ring-1 ring-line">
                      <button
                        v-for="(s, i) in shotsFor(active.id)"
                        :key="s.key"
                        type="button"
                        class="cursor-pointer rounded-full px-4 py-1.5 text-sm font-semibold transition-colors"
                        :class="(activeShot[active.id] ?? 0) === i ? 'bg-fg text-bg' : 'text-muted hover:text-fg'"
                        @click="pickShot(active.id, i)"
                      >
                        {{ t.work.shots[s.key] }}
                      </button>
                    </div>
                    <button
                      type="button"
                      class="group relative block w-full cursor-zoom-in overflow-hidden rounded-xl bg-surface ring-1 ring-line"
                      @click="lightbox = shotFor(active.id)"
                    >
                      <img
                        :key="shotFor(active.id).src"
                        :src="shotFor(active.id).src"
                        :alt="t.work.shots[shotFor(active.id).key]"
                        class="animate-fade-in block aspect-[16/10] w-full object-cover object-top"
                      />
                      <span class="absolute bottom-3 right-3 grid h-10 w-10 place-items-center rounded-full bg-fg text-bg opacity-0 transition-opacity group-hover:opacity-100">
                        <ZoomIn class="h-[18px] w-[18px]" />
                      </span>
                    </button>
                  </div>

                  <div class="mt-auto flex flex-wrap gap-2">
                    <span v-for="tag in active.tags" :key="tag" class="rounded-full border border-line bg-surface px-3 py-1 font-mono text-[13px] text-fg">
                      {{ tag }}
                    </span>
                  </div>
                </aside>
              </div>
            </article>
          </Transition>
        </div>
      </div>
    </div>

    <!-- ================= Mobile / tablet: stacked cases ================= -->
    <div class="lg:hidden">
      <div
        ref="stripWrap"
        class="sticky top-[72px] z-30 -mx-4 mb-6 transition-[background-color,box-shadow] duration-200 sm:-mx-6"
        :class="stripStuck ? 'bg-bg shadow-[0_1px_0_var(--line)] before:pointer-events-none before:absolute before:inset-x-0 before:bottom-full before:h-[72px] before:bg-bg' : ''"
      >
        <nav
          ref="stripEl"
          data-native-scroll
          class="flex gap-2 overflow-x-auto px-4 py-3 [scrollbar-width:none] sm:px-6 [&::-webkit-scrollbar]:hidden"
          :aria-label="t.work.selectCompany"
        >
          <button
            v-for="(item, idx) in items"
            :key="item.id"
            type="button"
            :data-chip="idx"
            class="relative h-11 shrink-0 cursor-pointer overflow-hidden rounded-full px-5 text-[15px] font-semibold transition-colors duration-200"
            :class="activeIndex === idx ? 'bg-fg text-bg' : 'bg-surface text-muted ring-1 ring-line'"
            @click="goTo(idx)"
          >
            {{ item.company }}
            <span
              v-if="activeIndex === idx"
              class="absolute inset-x-0 bottom-0 h-[3px] origin-left bg-accent-solid"
              :style="{ transform: `scaleX(${stepProgress})` }"
            />
          </button>
        </nav>
      </div>

      <div class="space-y-5">
        <article
          v-for="item in items"
          :key="item.id"
          :ref="setMobileEl(item.id)"
          class="scroll-mt-[140px] overflow-hidden rounded-2xl border border-line bg-surface"
        >
          <div class="p-6 sm:p-9">
            <span class="inline-block rounded-full bg-accent-soft px-3.5 py-1 text-sm font-semibold text-accent">{{ item.badge }}</span>
            <h3 class="mt-5 font-display text-[clamp(1.875rem,7.5vw,3rem)] font-bold leading-[1.02] tracking-[-0.035em]">
              {{ item.company }}
            </h3>
            <p class="mt-2.5 text-lg font-semibold text-accent sm:text-xl">{{ item.role }}</p>
            <p class="num mt-2 font-mono text-[13px] text-faint">{{ item.period }} · {{ item.location }}</p>

            <dl class="mt-7 grid grid-cols-2 gap-x-4 gap-y-5">
              <div v-for="metric in item.metrics" :key="metric.label">
                <dd class="num font-display text-[clamp(1.25rem,5.2vw,1.875rem)] font-bold leading-[1.1] tracking-[-0.025em]">{{ metric.value }}</dd>
                <dt class="mt-1.5 text-[15px] text-muted">{{ metric.label }}</dt>
              </div>
            </dl>
          </div>

          <div v-if="shotsFor(item.id).length" class="px-6 sm:px-9">
            <div v-if="shotsFor(item.id).length > 1" class="mb-3 inline-flex gap-1 rounded-full bg-surface-2 p-1">
              <button
                v-for="(s, i) in shotsFor(item.id)"
                :key="s.key"
                type="button"
                class="cursor-pointer rounded-full px-4 py-1.5 text-sm font-semibold transition-colors"
                :class="(activeShot[item.id] ?? 0) === i ? 'bg-fg text-bg' : 'text-muted'"
                @click="pickShot(item.id, i)"
              >
                {{ t.work.shots[s.key] }}
              </button>
            </div>
            <button
              type="button"
              class="block w-full cursor-zoom-in overflow-hidden rounded-xl ring-1 ring-line"
              @click="lightbox = shotFor(item.id)"
            >
              <img :key="shotFor(item.id).src" :src="shotFor(item.id).src" :alt="t.work.shots[shotFor(item.id).key]" loading="lazy" class="block w-full" />
            </button>
          </div>

          <div class="p-6 sm:p-9">
            <ol class="space-y-4">
              <li v-for="(bullet, bIdx) in item.description" :key="bIdx" class="flex gap-3.5">
                <span class="mt-[10px] h-1.5 w-1.5 shrink-0 rounded-full bg-accent-solid" />
                <span class="text-[17px] leading-[1.5] text-fg/85">{{ bullet }}</span>
              </li>
            </ol>
            <div class="mt-8 flex flex-wrap gap-2">
              <span v-for="tag in item.tags" :key="tag" class="rounded-full border border-line bg-surface-2 px-3 py-1 font-mono text-[13px] text-fg">
                {{ tag }}
              </span>
            </div>
          </div>
        </article>
      </div>
    </div>

    <Teleport to="body">
      <div
        v-if="lightbox"
        class="fixed inset-0 z-[100] grid place-items-center bg-black/80 p-4 backdrop-blur-sm"
        @click="lightbox = null"
      >
        <button type="button" class="absolute right-4 top-4 grid h-11 w-11 cursor-pointer place-items-center rounded-full bg-white/10 text-white hover:bg-white/20" aria-label="Close">
          <X class="h-5 w-5" />
        </button>
        <img :src="lightbox.src" :alt="t.work.shots[lightbox.key]" class="max-h-[90vh] max-w-full rounded-2xl shadow-2xl" />
      </div>
    </Teleport>
  </section>
</template>

<style scoped>
.case-next-enter-active,
.case-prev-enter-active {
  transition: opacity 380ms cubic-bezier(0.2, 0.8, 0.2, 1) 140ms, transform 460ms cubic-bezier(0.2, 0.8, 0.2, 1) 140ms;
}
.case-next-leave-active,
.case-prev-leave-active {
  transition: opacity 180ms ease-in, transform 220ms ease-in;
}
.case-next-enter-from { opacity: 0; transform: translateY(48px) scale(0.98); }
.case-next-leave-to { opacity: 0; transform: translateY(-32px) scale(0.98); }
.case-prev-enter-from { opacity: 0; transform: translateY(-48px) scale(0.98); }
.case-prev-leave-to { opacity: 0; transform: translateY(32px) scale(0.98); }

@media (prefers-reduced-motion: reduce) {
  .case-next-enter-active,
  .case-next-leave-active,
  .case-prev-enter-active,
  .case-prev-leave-active { transition: opacity 120ms linear; }
  .case-next-enter-from, .case-next-leave-to, .case-prev-enter-from, .case-prev-leave-to { transform: none; }
}
</style>
