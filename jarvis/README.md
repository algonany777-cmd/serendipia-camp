# Jarvis

Claude API(Claude Opus 5.5)로 대화하는 터미널 비서입니다.

## 설치

```bash
cd jarvis
pip install -r requirements.txt
```

## 인증 (둘 중 하나)

```bash
ant auth login                       # 브라우저 로그인 (권장, Claude Console 계정)
export ANTHROPIC_API_KEY=sk-ant-...  # 또는 API 키
```

## 실행

```bash
python jarvis.py
```

| 명령어 | 동작 |
|---|---|
| `/reset` | 대화 기록 초기화 |
| `/save` | 대화를 `history/` 폴더에 JSON으로 저장 |
| `/exit` | 종료 (Ctrl+C로 응답 중단) |

## 설정 (환경 변수)

- `JARVIS_MODEL` — 기본 `claude-opus-5-5`. 더 저렴하게: `claude-sonnet-5-5`, `claude-haiku-5-5`
- `JARVIS_EFFORT` — `low` / `medium`(기본) / `high` / `xhigh` / `max`. 일상 대화는 `low`도 충분합니다.

## 동작 방식

- 응답을 스트리밍으로 실시간 출력
- 전체 대화 기록을 유지해 맥락을 기억 (프롬프트 캐싱으로 비용 절감)
- 안전 정책으로 거절되면 서버가 다른 모델로 자동 재시도 (`fallbacks: "default"`, 베타)
- 성격·말투는 `jarvis.py`의 `SYSTEM_PROMPT`에서 수정
