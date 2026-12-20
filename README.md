# 📂 claude-workspace

Claude Code와 함께 작업하는 **메인 폴더**입니다.

---

## 폴더 구조

```
claude-workspace/
├── 📘 README.md               ← 지금 보는 파일 (폴더 안내)
├── 🤖 CLAUDE.md               ← Claude Code 지침서 (자동으로 읽힘)
├── 🚨 SECURITY.md             ← 키 노출 비상 매뉴얼
├── 🛡️ .gitignore               ← GitHub에 올리지 않을 파일 목록
├── 🚫 .vercelignore            ← Vercel 배포에서 제외할 목록 (index.html·portfolio/만 공개)
├── 🏠 index.html               ← 배포 사이트 첫 화면 → portfolio로 이동
├── 🌤️ weather.txt              ← 날씨·미세먼지 기록 (weather.py가 덧붙임)
│
├── 📁 docs/                   ← 작업용 자료
│   └── 📊 sample_sales.csv    ← 매출 분석 연습용 데이터
│
├── 📁 portfolio/              ← 포트폴리오 웹페이지
│   ├── 🌐 index.html          ← 더블클릭하면 브라우저로 열림
│   └── ▲ vercel.json          ← Vercel 배포 설정
│
├── 📁 scripts/                ← 자동화 스크립트
│   └── 🐍 weather.py          ← 성동구·영등포구 날씨/미세먼지 저장
│
└── 📁 tasks/                  ← 작업 기록
    ├── ✅ todo.md             ← 할 일 (체크리스트)
    └── 📝 progress.md         ← 한 일 기록 (계속 덧붙이기만)
```

### 내 컴퓨터에만 있는 파일 (GitHub 업로드 ❌)

`.gitignore`로 제외되어 GitHub에는 올라가지 않습니다.

| 파일 | 이유 |
|---|---|
| `.env` (⏳ 예정) | API 키·비밀번호 실제 값 |
| `*.bak` | 백업 파일 (예: `README.md.bak`, `scripts/com.kkangzzoo.weather.plist.bak`) |
| `*.log` | 실행 기록 (예: `scripts/weather.log`) |
| `docs/resume_sample.pdf` | 개인정보 워터마크·저작권 |

폴더 밖에 있는 관련 파일:

```
~/.ssh/
├── 🔐 oracle-server.key  ← 오라클 서버 접속 키 (⏳ 예정)
└── ⚙️ config             ← `oracle-server` 별칭 등록 (⏳ 예정)
```

---

## 파일별 설명

| 파일 | 역할 | 누가 수정? |
|---|---|---|
| `README.md` | 폴더 안내서 | 나 / Claude |
| `CLAUDE.md` | Claude가 지킬 규칙 | 나 |
| `SECURITY.md` | 키가 샜을 때 대처 순서 | 나 / Claude |
| `.gitignore` | GitHub 제외 목록 | 나 / Claude |
| `scripts/weather.py` | 날씨 정보를 `weather.txt`에 저장 (API 키 불필요) | Claude |
| `portfolio/index.html` | 포트폴리오 페이지 (경력·연락처는 예시 값) | 나 / Claude |
| `tasks/todo.md` | 할 일 | 나 / Claude |
| `tasks/progress.md` | 한 일 기록 | Claude가 덧붙임 |

---

## ▲ 포트폴리오 Vercel 배포 방법

> ⚠️ **Root Directory를 반드시 `portfolio`로 지정하세요.**
> 지정하지 않으면 `CLAUDE.md`, `SECURITY.md`, `tasks/` 까지 인터넷에 공개됩니다.

1. [vercel.com](https://vercel.com) 접속 → **Continue with GitHub** 로 로그인
2. **Add New… → Project** 클릭
3. `kkangzzoo/claude-workspace` 옆 **Import** 클릭
   - 레포가 안 보이면 **Adjust GitHub App Permissions** 에서 이 레포 접근 허용
4. 설정 화면에서:
   | 항목 | 값 |
   |---|---|
   | **Root Directory** | **`portfolio`** ← Edit 눌러서 선택 (가장 중요!) |
   | Framework Preset | Other |
   | Build Command | 비워 두기 |
   | Output Directory | 비워 두기 |
5. **Deploy** 클릭 → 1분 안에 `https://<프로젝트명>.vercel.app` 주소 발급
6. **배포 후 확인:** `https://<주소>/CLAUDE.md` 를 열어서 **404(없는 페이지)** 가 나오면 정상
   - 내용이 보이면 Root Directory 설정이 잘못된 것 → 즉시 프로젝트 Settings에서 수정

이후에는 GitHub에 push할 때마다 Vercel이 자동으로 다시 배포합니다.

---

## 하루 작업 흐름

1. **시작** → Claude가 `tasks/todo.md` 확인
2. **큰 작업** → 계획을 `todo.md`에 먼저 적고, 내가 OK 하면 실행
3. **진행** → 한 단계씩 실행하고 결과 확인
4. **끝** → Claude가 `tasks/progress.md`에 한 일 기록

---

## 🚨 비상시

키가 샌 것 같으면 → Claude에게 **"🚨 키 노출 의심"** 이라고 말하거나 [`SECURITY.md`](SECURITY.md)를 여세요.

---

*마지막 수정: 2026-12-20*
