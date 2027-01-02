#!/usr/bin/env python3
"""index.html(원본)에서 메뉴별 페이지(/camping/ 등)와 sitemap.xml 을 만듭니다.
index.html 을 고친 뒤:  python3 tools/build_pages.py   (main 에 올리면 GitHub Actions 가 자동 실행)"""
import datetime, html, json, pathlib, re, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
SITE = 'https://serendipia-camp.com'
NAME = '세렌디피아 어반피크닉'
# 메뉴 이름, 검색 결과 제목, 검색 결과 설명, 공유 이미지
PAGES = {
 'camping': ('사이트·요금', f'양평 캠핑장 사이트·요금 | {NAME}',
  '양평 단월면 캠핑장 38사이트 요금 안내. 1박 7만원, 2박 13만원(W존 13만원·25만원), 장박 월 40만원. 파쇄석·데크 사이트, 전기·샤워 무료, 배치도와 환불 규정.', 'map-v4.jpg'),
 'glamping': ('우주선 글램핑·카라반', f'양평 우주선 글램핑·카라반 | {NAME}',
  '양평 단월면에 2027년 봄 오픈 예정인 캡슐형 우주선 글램핑과 준비 중인 카라반. 객실 미리 보기와 사전예약 문자 신청 안내.', 'pod-village.jpg'),
 'play': ('놀이시설', f'양평 아이와 가볼만한 곳, 수영장·썰매장 | {NAME}',
  '에어바운스 수영장, 사계절 튜브 썰매장, 토끼 먹이주기, 실내놀이터, 트램펄린, 찜질방. 숙박 없이 데이패스 1만원부터.', 'sled.jpg'),
 'nearby': ('근처 관광지', f'양평 단월면 낚시터·가족 관광지 | {NAME}',
  '캠핑장에서 차로 30분 안. 대명낚시터, 백동낚시터, 수미마을 빙송어축제, 양평 양떼목장, 민물고기생태학습관, 용문사, 산음자연휴양림.', 'tour-sheep-1.jpg'),
 'group': ('현장학습', f'양평 유치원·어린이집 현장학습 | {NAME}',
  '토끼 먹이주기, 사계절 튜브 썰매장, 트램펄린, 실내놀이터를 한 울타리 안에서. 유치원·어린이집·초등 저학년 단체 체험 코스와 문의.', 'group-hero.jpg'),
 'guide': ('이용 안내', f'캠핑장 이용 안내 | {NAME} 양평',
  '입실 14시, 퇴실 12시, 매너타임 20시~08시. 매점·샤워장 이용 시간, 물품 대여 요금, 전기 사용 기준, 응급 안내.', 'f-building.jpg'),
 'contact': ('예약·문의', f'예약·오시는 길 | 양평 캠핑장 {NAME}',
  '경기도 양평군 단월면 마산머리길 28-36. 2027년 1월 4일부터 예약 접수. 010-6557-9600으로 문자 예약하세요.', 'pool.jpg'),
}

def one(pattern, repl, text, flags=0):
    out, n = re.subn(pattern, lambda m: repl, text, count=1, flags=flags)
    if n != 1:
        sys.exit(f'index.html 에서 찾지 못했습니다: {pattern}')
    return out

def nearby_cards(src):
    """검색엔진이 스크립트 없이도 장소를 읽도록 기본 카드를 넣습니다. 화면에서는 스크립트가 사진 카드로 바꿉니다."""
    rows = re.findall(r"\{cat:'(\w+)',name:'([^']*)',area:'([^']*)',dist:'([^']*)',season:'([^']*)',desc:'([^']*)'", src)
    if not rows:
        sys.exit('NEARBY 목록을 읽지 못했습니다')
    def cards(keep):
        return ''.join('<article class="ncard"><h3>%s</h3><p>%s</p><p class="meta">차로 %s · %s · %s</p></article>'
            % tuple(html.escape(x) for x in (n, d, dist, season, area))
            for c, n, area, dist, season, d in rows if keep(c))
    return cards(lambda c: c == 'fish'), cards(lambda c: c != 'fish')

def main():
    src = (ROOT / 'index.html').read_text(encoding='utf-8')
    for key, (label, title, desc, img) in PAGES.items():
        url = f'{SITE}/{key}/'
        t = src
        for m in list(re.finditer(r'<section class="view[^"]*" id="v-(\w+)">.*?\n</section>', src, re.S)):
            block = m.group(0)
            t = t.replace(block, block.replace('class="view"', 'class="view on"', 1) if m.group(1) == key else '')
        if f'id="v-{key}"' not in t or t.count('<section class="view') != 1:
            sys.exit(f'{key} 페이지를 나누지 못했습니다')
        t = one(r'<body data-page="home">', f'<body data-page="{key}">', t)
        t = one(r'<title>.*?</title>', f'<title>{html.escape(title)}</title>', t)
        t = one(r'<meta name="description"[^>]*>', f'<meta name="description" content="{html.escape(desc)}">', t)
        t = one(r'<link rel="canonical"[^>]*>', f'<link rel="canonical" href="{url}">', t)
        t = one(r'<meta property="og:url"[^>]*>', f'<meta property="og:url" content="{url}">', t)
        t = one(r'<meta property="og:title"[^>]*>', f'<meta property="og:title" content="{html.escape(title)}">', t)
        t = one(r'<meta property="og:description"[^>]*>', f'<meta property="og:description" content="{html.escape(desc)}">', t)
        t = one(r'<meta property="og:image"[^>]*>', f'<meta property="og:image" content="{SITE}/img/{img}">', t)
        crumb = {'@context': 'https://schema.org', '@type': 'BreadcrumbList', 'itemListElement': [
            {'@type': 'ListItem', 'position': 1, 'name': '홈', 'item': SITE + '/'},
            {'@type': 'ListItem', 'position': 2, 'name': label, 'item': url}]}
        t = one(r'<script type="application/ld\+json" id="ld">.*?</script>',
                '<script type="application/ld+json">' + json.dumps(crumb, ensure_ascii=False) + '</script>', t, re.S)
        if key == 'nearby':
            fish, tour = nearby_cards(src)
            t = one(r'data-group="fish"></div>', f'data-group="fish">{fish}</div>', t)
            t = one(r'data-group="tour" style="margin-top:18px"></div>', f'data-group="tour" style="margin-top:18px">{tour}</div>', t)
        t = re.sub(r'(src=|href=)"(img/|favicon|apple-touch)', r'\1"/\2', t).replace('url(img/', 'url(/img/')
        t = t.replace('<html lang="ko">', '<html lang="ko">\n<!-- 자동 생성 파일입니다. 직접 고치지 말고 맨 위 폴더의 index.html 을 고치세요. -->', 1)
        out = ROOT / key / 'index.html'
        out.parent.mkdir(exist_ok=True)
        out.write_text(t, encoding='utf-8')
    today = (datetime.datetime.now(datetime.timezone.utc) + datetime.timedelta(hours=9)).date().isoformat()
    urls = ''.join(f'<url><loc>{SITE}/{k + "/" if k else ""}</loc><lastmod>{today}</lastmod></url>\n' for k in ['', *PAGES])
    (ROOT / 'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + urls + '</urlset>\n', encoding='utf-8')
    print('완료:', ', '.join(PAGES))

main()
