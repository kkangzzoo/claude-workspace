# 작업 기록 (progress)

> 한 일을 날짜별로 **아래에 계속 덧붙이는** 기록장입니다. 기존 내용은 지우거나 고치지 않습니다.

---

## 2026-12-20

### 작업 환경 구축 — 1단계: 작업 기록 파일
1. `tasks/` 폴더 생성
2. `tasks/todo.md` 생성 — 작업 환경 구축 계획(1~6단계) 작성
3. `tasks/progress.md` 생성 — 이 파일

### 작업 환경 구축 — SECURITY.md 비상 매뉴얼
1. `SECURITY.md` 생성 — 키 노출 시 폐기 → 재발급 → 교체 → 이력 확인 순서
2. 서비스별 절차 정리: OpenRouter / Oracle SSH 키 / WordPress (+ GitHub 유출 시, 예방 습관)

### 작업 환경 구축 — README.md 폴더 안내
1. `README.md` 생성 — 폴더 구조도, 파일별 역할·공유 가능 여부, 하루 작업 흐름, 비상시 안내

## 2026-12-20 — 다운로드/test 폴더 정리
- `~/Downloads/test` 에 images/ docs/ misc/ 생성
- docs/ 4개(pdf 3, docx 1), misc/ 5개(dmg 3, zip 1, m4a 1), images/ 0개
- 이름 중복으로 건너뛴 파일 없음, 덮어쓰기 없음 (`mv -n`)
- 하위 폴더(gitops-lab, TalkFile_연구보고서_양식)는 그대로 둠
- 이동 기록: `~/Downloads/test/_move_log.txt`

## 2026-12-20 — 날씨·미세먼지 자동 저장
- `scripts/weather.py` 생성 — Open-Meteo(키 없음)로 성동구·영등포구 날씨/PM10/PM2.5 조회, `weather.txt`에 이어쓰기
- launchd 예약 등록: `~/Library/LaunchAgents/com.kkangzzoo.weather.plist` (매일 09:00)
- 수동 실행 + 예약 즉시 실행(kickstart) 모두 성공(exit 0), 로그: `scripts/weather.log`
- 같은 날: 사용자 요청으로 예약 해제(bootout), plist는 `scripts/com.kkangzzoo.weather.plist.bak`으로 이동 보관 (재로그인 시 재등록 방지)

## 2026-12-20 — 포트폴리오 웹페이지
- `portfolio/index.html` 생성 (HTML+CSS 한 파일, 반응형, 외부 라이브러리 없음)
- 이름 kkangzzoo / 직업 기획자 (CLAUDE.md), 경력 3개·연락처는 예시 값(페이지에 '예시' 표기)
- 1280px·375px 너비 화면 캡처로 레이아웃 확인 후 기본 브라우저로 열어줌

## 2026-12-20 — GitHub 업로드
- `.gitignore` 생성 (키·인증서·credentials·*.bak·*.log·.DS_Store·docs/resume_sample.pdf 제외)
- `README.md` 폴더 구조 갱신 (이전 버전은 `README.md.bak`, 업로드 제외)
- git 작성자: 이 폴더에만 kkangzzoo + GitHub noreply 이메일 설정
- 커밋 "Initial setup" → private 레포 kkangzzoo/claude-workspace 에 push, 파일 10개·민감 파일 없음 확인

## 2026-12-20 — 포트폴리오 Vercel 배포 준비
- `portfolio/vercel.json` 생성 (정적 사이트, 보안 헤더, cleanUrls)
- `portfolio/index.html`에 description·Open Graph·파비콘 추가, 캡처로 화면 확인
- `README.md`에 Vercel 배포 방법 추가 (Root Directory = portfolio 필수)
- 커밋 후 GitHub push — 실제 Vercel 배포는 사용자가 직접

## 2026-12-20 — 루트 첫 화면 + 작업 파일 공개 차단
- 루트 `index.html`(첫 화면) + `.vercelignore`(index.html·portfolio/만 배포) 추가
- 배포 주소 claude-workspace-chi-dusky.vercel.app 확인: `/`·`/portfolio/` 200, 작업 파일 11개 모두 404
- (이전 주소 -k9ng 는 DEPLOYMENT_NOT_FOUND — 사용자가 프로젝트 재생성/배포 삭제로 추정)

## 2026-12-20 — 다크모드 토글
- 두 페이지에 🌙/☀️ 버튼, 기기 설정 기본값 + 선택 기억, 번쩍임 방지
- 캡처(밝은/다크/375px)와 자동 클릭 테스트로 확인
