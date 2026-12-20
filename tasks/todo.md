# 오늘 할 일 — 작업 환경 구축 (2026-12-20)

> 상태: 🔄 진행 중 — 1단계 완료

## 1단계: 작업 기록 파일 ✅
- [x] `tasks/todo.md` 만들기 (이 파일)
- [x] `tasks/progress.md` 만들기 — 한 일을 날짜별로 계속 덧붙이는 기록장

## 2단계: 비밀 키 보관함
- [ ] `.env` 만들기 — 키 이름만 적고 값은 비워둠 (OPENROUTER_API_KEY, WORDPRESS_* 등)
- [ ] `.env` 권한을 600으로 설정 — 내 계정만 읽고 쓸 수 있게
- [ ] `.env.example` 만들기 — 값 없는 견본 (공유해도 안전)
- ※ 실제 키 값은 사용자가 직접 입력 (Claude는 키 값을 보거나 쓰지 않음)

## 3단계: Git 보호막
- [ ] `.gitignore` 만들기 — `.env`, `*.key`, `*.pem`, `id_rsa`, `credentials*`, `*.bak` 제외
- [ ] (선택) `git init` — 변경 이력 관리 시작. 원할 때만

## 4단계: 비상 매뉴얼 ✅
- [x] `SECURITY.md` 만들기 — 키 노출 시 폐기 → 재발급 → 교체 → 사용 이력 확인 순서
  - OpenRouter / Oracle SSH 키 / WordPress 각각

## 4-1단계: 폴더 안내 ✅ (추가 요청)
- [x] `README.md` 만들기 — 폴더 구조와 파일별 역할

## 5단계: 오라클 서버 SSH 연결 (사용자 정보 필요)
- [ ] 키 파일 `~/.ssh/oracle-server.key` 준비 — 사용자가 가진 키 파일을 옮김
- [ ] 키 권한을 600으로 설정
- [ ] `~/.ssh/config`에 `oracle-server` 별칭 등록 — 서버 IP와 사용자 이름 필요
- [ ] `ssh oracle-server` 접속 테스트

## 6단계: 마무리
- [ ] 전체 점검 (파일 존재 여부, 권한, .gitignore 동작)
- [ ] `tasks/progress.md`에 오늘 한 일 기록

---

# 다운로드/test 폴더 정리 (2026-12-20)

> 상태: ✅ 완료
> 대상: `~/Downloads/test` (※ 다운로드 폴더 전체 → test 폴더로 대상 변경됨)

- [x] `~/Downloads/test` 안에 `images/`, `docs/`, `misc/` 폴더 만들기
- [x] 이미지 → `images/` (현재 0개 — 빈 폴더만 생성)
- [x] 문서 → `docs/` : pdf 3개 + docx 1개 = 4개
- [x] 나머지 → `misc/` : dmg 3개, zip 1개, m4a 1개 = 5개
- [x] 이동 규칙: `mv -n` (같은 이름 있으면 덮어쓰지 않고 건너뜀) + 이동 기록(`_move_log.txt`) 남기기
- [x] 결과 확인 후 progress.md 기록
- 건드리지 않음: 하위 폴더 2개(gitops-lab, TalkFile_연구보고서_양식), 숨김파일(.DS_Store)

---

# 매일 아침 날씨·미세먼지 자동 저장 (2026-12-20)

> 상태: ✅ 완료

**데이터 출처:** Open-Meteo (API 키 불필요, 무료)
- 날씨: api.open-meteo.com / 미세먼지: air-quality-api.open-meteo.com
- 위치: 성동구(37.5634, 127.0369), 영등포구(37.5264, 126.8962)
- ※ 미세먼지는 측정소 실측값이 아니라 위성·모델 기반 추정값

- [x] 1. `scripts/weather.py` 만들기 — 두 지역 기온·날씨·강수확률·PM10·PM2.5 조회
- [x] 2. 수동 실행 테스트 → `weather.txt` 내용 확인
- [x] 3. macOS 예약 실행(launchd) 등록 — 매일 09:00
- [x] 4. 예약이 실제로 도는지 즉시 실행으로 확인
- [x] 5. progress.md 기록

---

# 포트폴리오 웹페이지 만들기 (2026-12-20)

> 상태: ✅ 완료

- [x] 1. `portfolio/index.html` 새로 만들기 (HTML+CSS 한 파일, 외부 라이브러리 없음)
  - 이름: kkangzzoo / 직업: 기획자 (CLAUDE.md 기준)
  - 자기소개: CLAUDE.md 정보 바탕으로 짧게 작성
  - 경력 3개: 임의 예시 (예시임을 표시 → 나중에 교체)
  - 연락처: 예시 값(이메일·링크) — 실제 개인정보는 넣지 않음
- [x] 2. 반응형 확인 — 넓은 화면/휴대폰 너비 각각 화면 캡처로 확인
- [x] 3. 브라우저에서 열기 (`open portfolio/index.html`)
- [x] 4. progress.md 기록

---

# claude-workspace GitHub 업로드 (2026-12-20)

> 상태: ✅ 완료
> 계정: kkangzzoo (로그인 확인됨) / 레포: `claude-workspace` (private)

- [x] 1. `.gitignore` 만들기 — .env·키·인증서·credentials·*.bak·로그·.DS_Store·docs/resume_sample.pdf 제외
- [x] 2. `README.md` 폴더 구조 갱신 (기존 파일은 `README.md.bak`으로 백업 → .bak은 업로드 제외)
- [x] 3. `git init` → `git add` → **올라갈 파일 목록을 보여주고 확인**
- [x] 4. 첫 커밋 "Initial setup"
- [x] 5. `gh repo create claude-workspace --private` 로 만들고 push
- [x] 6. GitHub에서 private 여부·파일 목록 확인 → progress.md 기록

---

# 포트폴리오 Vercel 배포 준비 (2026-12-20)

> 상태: ✅ 완료
> 배포(Vercel 연결·Deploy 클릭)는 사용자가 직접

- [x] 1. `portfolio/vercel.json` 새로 만들기 — 빌드 없음(정적 사이트), 보안 헤더, 깔끔한 주소
- [x] 2. `portfolio/index.html`에 공유용 정보 추가 — 설명(description), 링크 미리보기(Open Graph), 파비콘(이모지)
- [x] 3. 로컬에서 페이지 다시 열어 깨짐 없는지 확인
- [x] 4. `README.md`에 "Vercel 배포 방법" 섹션 추가 (Root Directory = portfolio 강조)
- [x] 5. 커밋 후 GitHub에 push → Vercel이 가져갈 수 있게

---

# 루트 첫 화면 + 작업 파일 공개 차단 (2026-12-20)

> 상태: ✅ 완료 (배포 주소: claude-workspace-chi-dusky.vercel.app)

- [x] 1. 루트 `index.html` (첫 화면) 만들기
- [x] 2. `.vercelignore` — index.html, portfolio/ 만 배포
- [x] 3. 로컬 캡처·링크 확인
- [x] 4. 커밋·push
- [x] 5. 배포 주소 재확인 (/ 200, 작업 파일 404)
- [x] 6. progress.md 기록

---

# 다크모드 토글 버튼 (2026-12-20)

> 상태: ✅ 완료

- [x] 1. 첫 화면·포트폴리오 두 페이지에 🌙/☀️ 토글 버튼
- [x] 2. 첫 방문은 기기 설정 따라가기, 선택은 저장(localStorage)
- [x] 3. 화면 그리기 전 적용(번쩍임 방지)
- [x] 4. 밝은/다크/휴대폰 너비 캡처 + 클릭 동작 테스트
- [x] 5. 커밋·push → 배포 확인
