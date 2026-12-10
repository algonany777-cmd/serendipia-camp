세렌디피아 어반피크닉 양평 홈페이지 - 수정 방법

1. index.html 을 메모장(또는 VS Code)으로 엽니다.
2. 우주선 글램핑 대수 바꾸기:
   Ctrl+F 로 "podCount" 를 찾아 숫자만 바꿉니다.
   예) const SITE = { podCount: 5 };  →  const SITE = { podCount: 6 };
   사이트 안의 "우주선 N대" 문구가 한꺼번에 바뀝니다.
3. 그 밖의 문구(요금, 시간 등)는 Ctrl+F 로 해당 글자를 찾아 직접 고치면 됩니다.
4. 사진 바꾸기: img 폴더 안의 같은 이름 파일을 새 사진으로 덮어쓰세요.
   pool.jpg(수영장·첫 화면) sled.jpg(튜브 썰매장) rabbit-feed.jpg(토끼 먹이주기) airbounce.jpg(에어바운스)
   indoor.jpg(실내놀이터) trampoline.jpg(트램펄린) sand.jpg(모래놀이터) sauna.jpg(찜질방) store.jpg(매점)
   pod-village.jpg(우주선 글램핑 대표·예상 이미지) pod1.jpg(실제 객실) map.jpg(배치도) rabbit.jpg(아기 토끼) magic-market.jpg(마술쇼·어린이 장터) rabbit2.jpg(토끼장 실제 사진)
  편의시설 실제 사진: f-shower(샤워실) f-powder(파우더룸) f-locker(탈의실) f-building(화장실·샤워장 건물) f-sink(야외 개수대) f-sink2(실내 개수대) f-power(사이트 전기함) f-table(피크닉 테이블)
   zone-a.jpg zone-b.jpg zone-c.jpg zone-d.jpg zone-k.jpg(캠핑 구역별 사진) ger.jpg(W존 게르 글램핑 예상 이미지)
   pod-g1~pod-g8.jpg(우주선 객실 미리 보기, 제조사 예시 사진) woozoo.jpg(마스코트 우주)
5. 저장한 뒤 GitHub 저장소에 파일을 다시 올리면(아래 [GitHub Pages 게시] 3번) 1~2분 뒤 반영됩니다.


[캠핏 예약 버튼]
index.html 아래쪽 SITE 설정의 camfitUrl 에 캠핏 예약 페이지 주소를 따옴표 안에 넣으면
우측 상단과 휴대폰 하단 바의 "캠핑, 글램핑 예약" 버튼이 그 주소로 연결됩니다. 비워 두면 "온라인 예약 연결 준비 중" 안내 창이 뜹니다.


[대기명단·문의 폼 받기 - Formspree, 무료]
1. https://formspree.io 에 가입합니다 (무료 플랜: 한 달 50건).
2. "+ New Form" 을 누르고 이름(예: 세렌디피아)과 받을 이메일(algonany@naver.com)을 넣습니다.
3. 만들어진 폼 주소 https://formspree.io/f/xxxxxxxx 에서 맨 끝 xxxxxxxx 를 복사합니다.
4. index.html 에서 Ctrl+F 로 "formspreeId" 를 찾아 따옴표 안에 붙여 넣습니다.
   예) formspreeId: 'xxxxxxxx'
5. 첫 접수가 오면 Formspree 가 확인 메일을 보내니 한 번 승인해 주세요. 이후 접수 내용이 이메일로 옵니다.
   (대기명단과 문의는 메일 제목의 [세렌디피아] 글램핑 대기명단 / 문의 로 구분됩니다.)
비워 두면 폼을 보내도 "010-6557-9600으로 전화나 문자 주세요" 안내가 나옵니다.

[GitHub Pages 게시]
1. github.com 에서 새 저장소(Repository)를 만듭니다. 이름 예: serendipia-camp, Public 선택.
2. zip 을 푼 뒤, 안의 파일과 폴더(index.html, img 폴더, CNAME, README.txt)를
   저장소 화면의 "Add file → Upload files" 에 통째로 끌어다 놓고 "Commit changes".
   (index.html 이 저장소 맨 위에 있어야 합니다. 폴더째 한 단계 더 들어가면 안 돼요.)
3. 수정할 때도 같은 방법으로 바뀐 파일을 다시 올리면 덮어써집니다.
4. 저장소의 Settings → Pages → Source 를 "Deploy from a branch", Branch 를 main / (root) 로 저장합니다.
5. 도메인 연결: CNAME 파일에 serendipia-camp.com 이 이미 들어 있어요.
   도메인 구입처(가비아 등) DNS 설정에서 Netlify 를 가리키던 값을 지우고 아래로 바꿉니다.
   - A 레코드(@) 4개: 185.199.108.153 / 185.199.109.153 / 185.199.110.153 / 185.199.111.153
   - CNAME 레코드(www): 본인GitHub아이디.github.io
   DNS 가 바뀐 뒤 Settings → Pages 에서 "Enforce HTTPS" 를 켜 주세요. (반영까지 몇 시간 걸릴 수 있어요.)
6. 모두 옮긴 뒤 Netlify 사이트는 삭제해도 됩니다.
