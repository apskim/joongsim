<template>
  <div class="home text-gray-900">
    <section class="relative overflow-hidden bg-gradient-to-r from-blue-50 via-white to-amber-50">
      <div class="absolute inset-y-0 right-0 hidden h-full w-1/2 bg-[url('https://images.unsplash.com/photo-1548199973-03cce0bbc87b?auto=format&fit=crop&w=900&q=80')] bg-cover bg-center opacity-70 lg:block" aria-hidden="true" />
      <div class="relative mx-auto flex max-w-6xl flex-col gap-12 px-6 py-20 lg:flex-row lg:items-center lg:py-28">
        <div class="max-w-xl space-y-8">
          <span class="inline-flex items-center rounded-full bg-amber-100 px-4 py-1 text-sm font-semibold text-amber-600">2014년부터 10년 이상 고객과 함께한 프리미엄 반려견 미용</span>
          <h1 class="text-4xl font-extrabold leading-tight text-gray-900 md:text-5xl">
            반려견을 위한 <span class="text-amber-600">노스트레스 힐링미용</span>,
            리사앤루이
          </h1>
          <p class="text-lg leading-relaxed text-gray-700">
            경기도 고양시 일산동구 식사동에서 2014년부터 사랑받아 온 반려견 전문 미용원. 스트레스를 최소화하고, 아로마테라피로 마음까지 안정되는 프리미엄 미용 서비스를 제공합니다.
          </p>
          <div class="flex flex-wrap gap-4">
            <a
              href="#healing"
              class="rounded-full bg-amber-500 px-8 py-3 text-sm font-semibold uppercase tracking-widest text-white shadow-lg transition hover:bg-amber-600"
            >
              노스트레스 힐링미용 알아보기
            </a>
            <a
              href="#story"
              class="rounded-full border border-amber-500 px-8 py-3 text-sm font-semibold uppercase tracking-widest text-amber-600 transition hover:bg-amber-500 hover:text-white"
            >
              스토리브랜드 여정
            </a>
          </div>
        </div>
        <div class="grid w-full max-w-lg gap-6 rounded-3xl bg-white/80 p-6 shadow-xl backdrop-blur lg:ml-auto">
          <div class="rounded-2xl bg-blue-50 p-6">
            <h2 class="text-xl font-semibold text-blue-900">리사앤루이 한눈에 보기</h2>
            <ul class="mt-4 space-y-3 text-sm text-blue-900">
              <li v-for="highlight in highlights" :key="highlight.title" class="flex items-start gap-3">
                <span class="mt-1 inline-flex h-6 w-6 flex-shrink-0 items-center justify-center rounded-full bg-blue-200 text-xs font-bold text-blue-900">{{ highlight.id }}</span>
                <div>
                  <p class="font-semibold">{{ highlight.title }}</p>
                  <p class="text-blue-800">{{ highlight.description }}</p>
                </div>
              </li>
            </ul>
          </div>
          <div class="rounded-2xl border border-amber-200 bg-white p-6 text-sm leading-relaxed text-gray-700">
            <p class="font-semibold text-amber-700">“반려견이 편안함을 느낄 때, 아름다움은 자연스럽게 완성됩니다.”</p>
            <p class="mt-2">- 반려견 아로마테라피스트 & 대표 원장</p>
          </div>
        </div>
      </div>
    </section>

    <section id="healing" class="bg-white">
      <div class="mx-auto grid max-w-6xl gap-12 px-6 py-20 lg:grid-cols-2 lg:items-center">
        <div class="space-y-6">
          <h2 class="text-3xl font-extrabold text-gray-900 md:text-4xl">노스트레스 힐링미용이 특별한 이유</h2>
          <p class="text-lg text-gray-700">
            리사앤루이의 힐링미용은 반려견을 주인공으로 둔 섬세한 케어 철학입니다. 반려견의 마음을 먼저 어루만지고, 몸 상태와 심리 상태를 고려한 맞춤형 미용 플로우를 진행합니다.
          </p>
          <div class="space-y-4">
            <div v-for="value in healingValues" :key="value.title" class="rounded-2xl border border-gray-100 p-6 shadow-sm">
              <h3 class="text-xl font-semibold text-amber-700">{{ value.title }}</h3>
              <p class="mt-2 text-gray-700">{{ value.description }}</p>
            </div>
          </div>
        </div>
        <div class="relative">
          <div class="absolute -inset-4 rounded-3xl bg-gradient-to-br from-amber-100 to-blue-100 opacity-70 blur" aria-hidden="true" />
          <div class="relative overflow-hidden rounded-3xl bg-white shadow-xl">
            <img
              src="https://images.unsplash.com/photo-1562860149-bc485dd5f5e1?auto=format&fit=crop&w=900&q=80"
              alt="미용을 받으며 휴식을 취하는 반려견"
              class="h-full w-full object-cover"
            />
            <div class="absolute inset-x-0 bottom-0 bg-gradient-to-t from-black/70 to-transparent p-6 text-white">
              <p class="text-sm uppercase tracking-widest">Stress-Free Grooming</p>
              <p class="text-lg font-semibold">휴식 같은 미용 시간으로 반려견에게 안정감을 선사합니다.</p>
            </div>
          </div>
        </div>
      </div>
    </section>

    <section id="aroma" class="bg-slate-900 text-slate-100">
      <div class="mx-auto max-w-6xl px-6 py-20">
        <div class="grid gap-10 lg:grid-cols-[1.1fr_0.9fr] lg:items-center">
          <div class="space-y-6">
            <p class="inline-flex rounded-full bg-amber-500/20 px-4 py-1 text-sm font-semibold uppercase tracking-widest text-amber-300">Signature Aroma Ritual</p>
            <h2 class="text-3xl font-extrabold md:text-4xl">아로마테라피스트의 손길로 완성되는 힐링 케어</h2>
            <p class="text-lg text-slate-200">
              대표 원장은 오랜 기간 반려견 아로마테라피스트로 활동하며 대학 강의까지 진행한 전문성 있는 전문가입니다. 심리 안정과 피부 건강을 동시에 고려한 맞춤형 아로마를 블렌딩하여 신뢰를 쌓았습니다.
            </p>
            <ul class="grid gap-4 sm:grid-cols-2">
              <li v-for="ritual in aromaRituals" :key="ritual.title" class="rounded-2xl border border-white/10 bg-white/5 p-5">
                <h3 class="text-lg font-semibold text-amber-200">{{ ritual.title }}</h3>
                <p class="mt-2 text-sm text-slate-200">{{ ritual.description }}</p>
              </li>
            </ul>
          </div>
          <div class="space-y-6 rounded-3xl bg-slate-800 p-8 shadow-2xl">
            <h3 class="text-xl font-semibold text-amber-200">고객을 위한 아로마 가이드</h3>
            <p class="text-slate-200">매장 곳곳에 비치된 미니 팝업과 웹툰 스타일의 홍보물로 아로마 사용법과 효능을 안내합니다.</p>
            <ul class="space-y-4 text-sm text-slate-300">
              <li v-for="tip in aromaTips" :key="tip" class="flex gap-3">
                <span class="mt-1 inline-flex h-6 w-6 flex-shrink-0 items-center justify-center rounded-full bg-amber-500/20 text-xs font-bold text-amber-200">Tip</span>
                <span>{{ tip }}</span>
              </li>
            </ul>
            <div class="rounded-2xl border border-amber-400/40 bg-amber-500/10 p-5 text-sm text-amber-100">
              <p class="font-semibold text-amber-200">차별화된 고객 경험</p>
              <p class="mt-1">아로마 향이 은은하게 감도는 공간에서 반려견과 보호자 모두가 긴장을 풀고 힐링의 시간을 경험합니다.</p>
            </div>
          </div>
        </div>
      </div>
    </section>

    <section id="services" class="bg-amber-50">
      <div class="mx-auto max-w-6xl px-6 py-20">
        <div class="text-center">
          <h2 class="text-3xl font-extrabold text-gray-900 md:text-4xl">품질에 집중한 프리미엄 서비스</h2>
          <p class="mt-4 text-lg text-gray-700">가격 경쟁보다 가치에 집중하는 리사앤루이의 대표 서비스와 케어를 만나보세요.</p>
        </div>
        <div class="mt-12 grid gap-8 md:grid-cols-2 lg:grid-cols-3">
          <article
            v-for="service in services"
            :key="service.title"
            class="flex flex-col rounded-3xl bg-white p-8 shadow-lg transition hover:-translate-y-1 hover:shadow-2xl"
          >
            <p class="text-sm font-semibold uppercase tracking-widest text-amber-500">{{ service.category }}</p>
            <h3 class="mt-3 text-2xl font-bold text-gray-900">{{ service.title }}</h3>
            <p class="mt-3 flex-1 text-sm leading-relaxed text-gray-700">{{ service.description }}</p>
            <p class="mt-6 text-sm font-semibold text-amber-600">{{ service.priceNote }}</p>
          </article>
        </div>
      </div>
    </section>

    <section id="story" class="bg-white">
      <div class="mx-auto max-w-6xl px-6 py-20">
        <div class="grid gap-12 lg:grid-cols-[1fr_1.2fr] lg:items-center">
          <div class="space-y-6">
            <h2 class="text-3xl font-extrabold text-gray-900 md:text-4xl">스토리브랜드 기법으로 완성하는 고객 여정</h2>
            <p class="text-lg text-gray-700">리사앤루이는 고객의 감성을 건드리는 이야기를 통해 브랜드에 대한 깊은 공감과 신뢰를 형성합니다. 신규 프로젝트에서는 상세페이지와 콘텐츠 전반에 스토리텔링을 담아 매출 200% 성장을 목표로 합니다.</p>
          </div>
          <div class="grid gap-6 md:grid-cols-2">
            <div v-for="step in storySteps" :key="step.title" class="rounded-3xl border border-gray-100 bg-gray-50 p-6">
              <span class="text-sm font-semibold uppercase tracking-widest text-amber-500">{{ step.phase }}</span>
              <h3 class="mt-2 text-xl font-bold text-gray-900">{{ step.title }}</h3>
              <p class="mt-3 text-sm text-gray-700">{{ step.description }}</p>
            </div>
          </div>
        </div>
      </div>
    </section>

    <section class="bg-slate-900 text-slate-100">
      <div class="mx-auto flex max-w-6xl flex-col gap-10 px-6 py-16 lg:flex-row lg:items-center">
        <div class="flex-1 space-y-4">
          <h2 class="text-3xl font-extrabold md:text-4xl">리사앤루이와 함께 반려견의 새로운 변화를 시작하세요</h2>
          <p class="text-lg text-slate-200">힐링과 아름다움을 동시에 경험하는 특별한 미용을 예약하시고, 오직 여기에서만 누릴 수 있는 프리미엄 케어를 만나보세요.</p>
        </div>
        <div class="flex flex-1 flex-col gap-4 rounded-3xl bg-slate-800 p-8 shadow-xl">
          <div class="flex items-center gap-4">
            <div class="rounded-full bg-amber-500/20 p-3 text-amber-200">
              <svg xmlns="http://www.w3.org/2000/svg" fill="none" viewBox="0 0 24 24" stroke-width="1.5" stroke="currentColor" class="h-6 w-6">
                <path stroke-linecap="round" stroke-linejoin="round" d="M2.25 6.75l8.954 4.477c.506.253 1.086.253 1.592 0L21.75 6.75m-19.5 0A2.25 2.25 0 014.5 4.5h15a2.25 2.25 0 012.25 2.25v10.5A2.25 2.25 0 0119.5 19.5h-15a2.25 2.25 0 01-2.25-2.25V6.75zm19.5 0v.243a2.25 2.25 0 01-1.146 1.954l-7.5 4.167a2.25 2.25 0 01-2.208 0l-7.5-4.167A2.25 2.25 0 012.25 6.993V6.75" />
              </svg>
            </div>
            <div>
              <p class="text-sm font-semibold uppercase tracking-widest text-amber-200">예약 및 상담</p>
              <p class="text-lg font-bold text-white">010-1234-5678</p>
            </div>
          </div>
          <a
            href="mailto:hello@lisaandrui.com"
            class="inline-flex items-center justify-center rounded-full bg-amber-500 px-6 py-3 text-sm font-semibold uppercase tracking-widest text-white transition hover:bg-amber-600"
          >
            이메일로 문의하기
          </a>
          <p class="text-xs text-slate-400">운영시간: 화-토 10:00 - 19:00 (일/월 휴무)</p>
        </div>
      </div>
    </section>
  </div>
</template>

<script lang="ts">
import { Component, Vue } from 'nuxt-property-decorator';

@Component({
  transition() {
    return 'slide-left';
  },
})
export default class Home extends Vue {
  highlights = [
    {
      id: 1,
      title: '아로마테라피 기반의 프리미엄 미용',
      description: '전문 아로마테라피스트가 블렌딩한 맞춤 향으로 심리 안정과 피부 진정을 동시에 케어합니다.',
    },
    {
      id: 2,
      title: '10년 이상 사랑받아온 지역 명소',
      description: '2014년 개업 이후 식사동과 일산 지역 반려 가족의 꾸준한 신뢰를 받고 있습니다.',
    },
    {
      id: 3,
      title: '품질 중심의 합리적 프리미엄',
      description: '일반 미용 대비 1~2만 원 높은 가격대지만, 그 이상의 감동을 선사하는 세심한 케어를 약속합니다.',
    },
  ];

  healingValues = [
    {
      title: '맞춤형 컨디션 체크',
      description: '컨설팅을 통해 반려견의 기질과 건강 상태, 최근 생활 패턴까지 면밀하게 파악합니다.',
    },
    {
      title: '스텝-바이-스텝 미용 루틴',
      description: '스트레스 지수를 낮추기 위한 단계별 접근으로 반려견이 자연스럽게 미용에 적응하도록 돕습니다.',
    },
    {
      title: '휴식 공간 제공',
      description: '미용 전후에는 향기로운 휴식 공간에서 안정을 취하며 보호자와 함께 힐링 시간을 보냅니다.',
    },
  ];

  aromaRituals = [
    {
      title: '심리 안정 블렌딩',
      description: '라벤더, 로즈우드 등 반려견에 안전한 오일을 조합해 편안한 분위기를 조성합니다.',
    },
    {
      title: '피부 컨디셔닝 케어',
      description: '알러지와 민감성 피부를 위한 천연 아로마 솔루션으로 건강한 윤기를 되살립니다.',
    },
    {
      title: '홈케어 가이드',
      description: '집에서도 실천할 수 있는 아로마 활용법을 카드뉴스, 웹툰, 미니 팝업으로 안내합니다.',
    },
    {
      title: '보호자와 함께하는 호흡',
      description: '케어 전후 보호자와 함께 호흡을 맞추며 마음을 안정시키는 공동 힐링 타임을 제공합니다.',
    },
  ];

  aromaTips = [
    '방문 전날 가볍게 산책하며 에너지를 발산하고, 향에 익숙해지도록 홈 디퓨저를 활용하세요.',
    '매장에 비치된 QR 코드를 통해 아로마 블렌딩 스토리와 사용법을 바로 확인할 수 있어요.',
    '미용 후 제공되는 홈케어 키트로 집에서도 힐링 리추얼을 이어가 보세요.',
  ];

  services = [
    {
      category: 'Signature',
      title: '노스트레스 풀코스 미용',
      description: '맞춤 상담, 아로마 테라피, 목욕, 드라이, 스타일링까지 이어지는 프리미엄 케어 프로그램.',
      priceNote: '소형견 기준 1:1 케어 90,000원부터',
    },
    {
      category: 'Care',
      title: '피부 집중 케어 미용',
      description: '민감한 피부와 알러지를 위한 저자극 케어와 아로마 팩으로 건강한 윤기를 되찾습니다.',
      priceNote: '피부 상태에 따른 맞춤 견적 제공',
    },
    {
      category: 'Experience',
      title: '보호자 동행 힐링 타임',
      description: '보호자가 함께 체험하는 힐링 프로그램으로 반려견과 공감대를 높여 드립니다.',
      priceNote: '사전 예약제 · 방문 시 상담',
    },
    {
      category: 'Branding',
      title: '스토리브랜드 상세페이지 제작',
      description: '감성적인 스토리텔링과 고객 중심 설계로 매출 200% 성장 목표에 맞춘 콘텐츠 기획.',
      priceNote: '프로젝트 맞춤 견적 상담',
    },
    {
      category: 'Marketing',
      title: '웹툰 · 미니 팝업 디자인',
      description: '매장 내 아로마 사용 강조를 위한 시각 자료와 굿즈 제작으로 브랜드 경험을 강화합니다.',
      priceNote: '캠페인 범위에 따라 상이',
    },
    {
      category: 'Community',
      title: '반려가족 아카데미',
      description: '정기 워크숍과 클래스에서 아로마 활용법과 홈케어 노하우를 공유합니다.',
      priceNote: '월별 프로그램 공지',
    },
  ];

  storySteps = [
    {
      phase: '01. Discover',
      title: '고객 공감 리서치',
      description: '반려견과 보호자가 겪는 고민을 파악하고, 감성적으로 연결되는 이야기 구조를 설계합니다.',
    },
    {
      phase: '02. Define',
      title: '스토리 아크 설계',
      description: '문제-해결-성장의 흐름을 따라 고객이 주인공이 되는 메시지와 콘텐츠를 구성합니다.',
    },
    {
      phase: '03. Design',
      title: '감성 상세페이지 제작',
      description: '아로마 향과 힐링 분위기를 시각적으로 표현해 브랜드 경험을 온라인으로 확장합니다.',
    },
    {
      phase: '04. Delight',
      title: '고객 체험 강화',
      description: '매장 내 팝업, 웹툰 홍보물로 현장 경험을 풍성하게 만들어 재방문과 추천을 이끌어 냅니다.',
    },
  ];
}
</script>
