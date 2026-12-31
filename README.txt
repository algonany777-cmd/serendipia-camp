세렌디피아 어반피크닉 양평 홈페이지 - 수정 방법

[1. 기본]
index.html 을 메모장(또는 VS Code)으로 열어 고친 뒤 저장하고,
GitHub 저장소에 다시 올리면(아래 [GitHub Pages 게시] 3번) 1~2분 뒤 반영됩니다.

[2. 숫자 설정 한곳에서 바꾸기]
index.html 아래쪽 <script> 안에 있는 "const SITE = {" 부분을 찾으세요 (Ctrl+F 로 "const SITE").
지금은 이렇게 되어 있어요.

  const SITE = {
    podCount: 0,   // 우주선 글램핑 대수 (0이면 표기 안 함)
    gerCount: 4,   // 카라반 대수 (W존)
    camfitUrl: '',
    formspreeId: 'xoewjqpr'
  };

- podCount: 0이면 우주선 대수를 표기하지 않아요. 지금 디자인에는 대수를 넣는 자리가 없어서, 다시 표기하려면 문구 수정이 필요해요.
- gerCount: 숫자만 바꾸면 사이트 전체의 "카라반 N대" 문구가 함께 바뀝니다. (예전 게르 계획 때 이름을 그대로 씀)
- camfitUrl: 캠핏 예약 페이지 주소를 따옴표 안에 넣으면 "예약 문의" 버튼
  (오른쪽 위, 휴대폰 하단 고정 바)이 "캠핑, 글램핑 예약"으로 바뀌고 그 주소로 연결됩니다.
  비워 두면 "예약 문의" 버튼이 문의 폼으로 연결됩니다.
- formspreeId: 대기명단·문의 폼 접수용 ID 입니다. 지우거나 바꾸지 마세요.
  (지우면 폼 접수가 메일로 오지 않고 문자 안내만 나옵니다.)

[3. 그 밖의 문구]
요금, 시간, 메뉴 가격 등은 Ctrl+F 로 해당 글자를 찾아 직접 고치면 됩니다.
"문자 예약" 버튼과 전화번호를 누르면 번호 안내 창이 뜹니다(휴대폰에서는 바로 문자 보내기 버튼도 보여요).

[4. 사진 바꾸기]
img 폴더 안의 같은 이름 파일을 새 사진으로 덮어쓰세요.
  pool.jpg(수영장·첫 화면) sled.jpg(튜브 썰매장) rabbit-feed.jpg(토끼 먹이주기) airbounce.jpg(에어바운스)
  indoor.jpg(실내놀이터) trampoline.jpg(트램펄린) sand.jpg(모래놀이터) sauna.jpg(찜질방) store.jpg(매점)
  magic-market.jpg(마술쇼·어린이 장터) rabbit.jpg(아기 토끼) rabbit2.jpg(토끼장 실제 사진)
  map-v2.jpg(배치도) woozoo.jpg(마스코트 우주 매니저 포스터)
  zone-a.jpg zone-b.jpg zone-c.jpg zone-d.jpg zone-k.jpg(캠핑 구역별 사진)
  pod-village.jpg(우주선 글램핑 대표·예상 이미지) pod1.jpg(설치 중인 실제 우주선)
  pod-g1~pod-g8.jpg(우주선 객실 미리 보기, 제조사 예시 사진)
  case-1~case-5.jpg(같은 모델 시공 사례 · 전남 고흥. 우리 완공 사진이 생기면 교체)
  caravan-w.jpg(W존 카라반 예상 이미지)
  편의시설 실제 사진: f-shower(샤워실) f-powder(파우더룸) f-locker(탈의실) f-building(화장실·샤워장 건물)
                      f-sink(야외 개수대) f-sink2(실내 개수대) f-power(사이트 전기함) f-table(피크닉 테이블)

[대기명단·문의 폼 - Formspree]
이미 연결되어 있어요(formspreeId: 'xoewjqpr'). 접수 내용은 Formspree 에 등록한 이메일로 옵니다.
메일 제목의 [세렌디피아] 글램핑 대기명단 / 문의 로 구분됩니다.
무료 플랜은 한 달 50건까지입니다.
intakeUrl: 같은 내용을 구글 시트 '세렌디피아 양평 예약·문의 접수함'에 적고 알림을 보내는 Make 자동화 주소입니다. 지우거나 바꾸지 마세요.

[GitHub Pages 게시]
1. github.com 저장소에 zip 을 푼 파일과 폴더(index.html, img 폴더, CNAME, README.txt)를 올립니다.
   index.html 이 저장소 맨 위에 있어야 합니다.
2. 저장소 Settings → Pages → Source 를 "Deploy from a branch", Branch 를 main / (root) 로 저장합니다.
3. 수정할 때는 바뀐 파일만 "Add file → Upload files" 로 다시 올리면 덮어써집니다.
4. 도메인: CNAME 파일에 serendipia-camp.com 이 들어 있어요. 도메인 DNS 는
   A 레코드(@) 185.199.108.153 / 185.199.109.153 / 185.199.110.153 / 185.199.111.153,
   CNAME 레코드(www) 본인GitHub아이디.github.io 로 설정하고, Settings → Pages 에서 "Enforce HTTPS" 를 켭니다.

[근처 관광지 목록 고치기]
index.html 에서 Ctrl+F 로 "const NEARBY" 를 찾으세요. 장소마다 { } 한 줄입니다.
  cat: 'fish'(낚시터) / 'kid'(아이 체험) / 'nature'(관광·자연)
  낚시터(fish)는 '아빠는 출조 중' 아래에, 나머지는 '가족 관광지'에 자동으로 들어갑니다.
  name(이름) area(주소) dist(차로 걸리는 시간) season(운영) desc(설명) tip(한 줄 팁, 없어도 됨) tel(전화번호, 없어도 됨) q(지도 검색어)
줄을 복사해 붙여 넣고 내용만 바꾸면 카드가 하나 늘어납니다. 종류 이름은 바로 아래 NCAT 에서 바꿉니다.

[검색 노출 - 메뉴별 페이지]
고칠 파일은 언제나 맨 위 index.html 하나입니다.
camping, glamping, play, nearby, group, guide, contact 폴더와 sitemap.xml 은 index.html 로 자동 생성되니 직접 고치지 마세요.
GitHub 에 index.html 을 올리면 1~3분 안에 자동으로 다시 만들어집니다 (Actions 의 build-pages).
메뉴별 검색 제목·설명은 tools/build_pages.py 의 PAGES 에서 고칩니다. 첫 화면 제목·설명은 index.html 맨 위에 있습니다.
네이버·구글 소유 확인 태그는 index.html 맨 위 "소유 확인 태그" 안내 줄 아래에 붙여 넣습니다.
