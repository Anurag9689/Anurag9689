## Anurag Pandey (`@feignbird`)

**AI/ML & 3D Computer Vision Engineer · Backend Systems**  
Delhi, India · B.Tech in AI & ML (USAR, GGSIPU)

[![Portfolio](https://img.shields.io/badge/Portfolio-anurag9689.github.io-111827?style=flat-square)](https://anurag9689.github.io/)
[![Blog](https://img.shields.io/badge/Blog-Technical%20Write--Ups-6d28d9?style=flat-square)](https://anurag9689.github.io/blog/)
[![Resume](https://img.shields.io/badge/Resume-1--Page%20PDF-1d4ed8?style=flat-square)](https://anurag9689.github.io/Anurag_Pandey_Resume.pdf)
[![DexForgeVLA Release](https://img.shields.io/github/v/release/Anurag9689/DexForgeVLA?style=flat-square&label=DexForgeVLA&color=059669)](https://github.com/Anurag9689/DexForgeVLA/releases/latest)
[![LinkedIn](https://img.shields.io/badge/LinkedIn--anurag--pandey---0a66c2?style=flat-square)](https://www.linkedin.com/in/-anurag-pandey-/)
[![Email](https://img.shields.io/badge/Email-anuragpandey9689%40gmail.com-374151?style=flat-square)](mailto:anuragpandey9689@gmail.com)

---

I build physics-grounded **3D computer vision & robotic manipulation systems** alongside **real-time cloud backends**. Currently, I'm focused on [**DexForgeVLA**](https://github.com/Anurag9689/DexForgeVLA) (open-source 28-DoF dexterous manipulation & imitation-learning studio with standalone Windows/Linux/macOS desktop releases), [**Quizzer**](https://quizzer.feignbird.live) (live real-time classroom & exam platform), and [**Chess Stream Arena**](https://chess.feignbird.live) (live 1v1 P2P WebRTC video chess for Web & Android) — both deployed at `$0/mo` on GCP. Previously at **Terafac Technologies**, I worked across 3D vision (`vision-301`), the PNC backend (`api-103`), and Jetson Orin NX 6D pose estimation (`vision-106`) across **4 industrial robotic welding sites**.

```text
dexterous robotics (DexForgeVLA · 28-DoF MuJoCo · EGGROLL · vla_api · 46 USDCraft assets)
    ├── real-time cloud apps (Quizzer & Chess Stream Arena live on GCP $0/mo · Go WebSockets · WebRTC P2P · LiveKit)
    └── industrial 3D vision (RealSense RGB-D · FoundationPose · Kabsch/SVD · Solvers & Modifiers)
```

---

### Current Main Projects

<!-- AUTO:DEXFORGE_RELEASE:START -->
* [**DexForgeVLA (`v1.0.1`)**](https://github.com/Anurag9689/DexForgeVLA) — Open-source **28-DoF** dexterous manipulation & imitation studio (7-DoF Panda + 18-DoF Shadow Hand + 3-DOF active head gimbal) on **4 GB VRAM** with opposing vector-field graspability, evolved `879 KB` EGGROLL tactile reflexes (**89.3%** pass across 272 trials), 46 deformable/articulated assets, pluggable `vla_api` SDK/HTTP kit, and standalone desktop apps (Linux `498 MB`, macOS `274 MB`, Windows `517 MB`).  
  → [Download `v1.0.1`, 2026-12-07](https://github.com/Anurag9689/DexForgeVLA/releases/latest) · [Engineering Deep-Dive + 49s Video](https://anurag9689.github.io/blog/post.html?slug=dexforgevla-deep-dive) · [2-Min Glance + Teaser](https://anurag9689.github.io/blog/post.html?slug=dexforgevla-glance-summary)
<!-- AUTO:DEXFORGE_RELEASE:END -->
* [**Quizzer (`quizzer.feignbird.live`)**](https://quizzer.feignbird.live) — Live full-stack real-time classroom & exam platform (Go WebSocket room hubs + React/Vite rich LaTeX/media editor, live pause/lockout, item analysis, and 7-workspace Admin Co-Host center) deployed at **`$0/mo`** on a **GCP `e2-micro` VM** (IPv6 + Caddy + IAP) with automated WAL-safe **GCP Cloud Storage** backups, Cloudflare caching, and Vercel SPA hosting.  
  → [Live App](https://quizzer.feignbird.live) · [6-Part Illustrated Guide (36 Screenshots)](https://anurag9689.github.io/blog/index.html?series=Quizzer%20Complete%20User%20Guide) · [Backend Repo](https://github.com/Anurag9689/Quizzer-Backend)
* [**Chess Stream Arena (`chess.feignbird.live`)**](https://chess.feignbird.live) — Live zero-signup 1v1 video, audio, chat & blitz chess arena (Flutter Web on Cloudflare Pages + auto-built Android APK via CI/CD) pairing a ~12 MB hardened Go coordinator on **GCP `e2-micro` (`$0/mo`)** (Turnstile + SHA-256 PoW, Cloudflare WAF) with hybrid **Direct P2P WebRTC** and automatic 8s **LiveKit** fallback.  
  → [Play in Browser](https://chess.feignbird.live) · [Android APK Release](https://github.com/Anurag9689/chess_stream/releases/latest) · [4-Part Illustrated Guide](https://anurag9689.github.io/blog/index.html?series=Chess%20Stream%20Arena%20Guide) · [GitHub Repo](https://github.com/Anurag9689/chess_stream)

---

### Latest Technical Writing *(auto-synced from [anurag9689.github.io/blog](https://anurag9689.github.io/blog/))*

<!-- AUTO:BLOGS:START -->
* [**Building DexForgeVLA: Teaching a 28-DoF Dexterous Robot Hand to Feel, See, and Improvise on a 4 GB Laptop GPU**](https://anurag9689.github.io/blog/post.html?slug=dexforgevla-deep-dive) (`14 min read · 2026-12-08`)
* [**DexForgeVLA at a Glance: A 28-DoF Physics-Grounded Dexterous Manipulation Studio on a 4 GB GPU**](https://anurag9689.github.io/blog/post.html?slug=dexforgevla-glance-summary) (`2 min read · 2026-12-08`)
* [**Chess Stream Arena Guide**](https://anurag9689.github.io/blog/post.html?slug=chess-stream-introducing-arena) (`4-Part Series` · `2026-12-08`) — [Part 1](https://anurag9689.github.io/blog/post.html?slug=chess-stream-introducing-arena) · [Part 2](https://anurag9689.github.io/blog/post.html?slug=chess-stream-creating-and-joining-matches) · [Part 3](https://anurag9689.github.io/blog/post.html?slug=chess-stream-playing-in-the-arena) · [Part 4](https://anurag9689.github.io/blog/post.html?slug=chess-stream-p2p-webrtc-security-and-lichess-roadmap) · [Index](https://anurag9689.github.io/blog/index.html?series=Chess%20Stream%20Arena%20Guide)
* [**Quizzer Complete User Guide**](https://anurag9689.github.io/blog/post.html?slug=quizzer-getting-started-roles-and-accounts) (`6-Part Series` · `2026-12-08`) — [Part 1](https://anurag9689.github.io/blog/post.html?slug=quizzer-getting-started-roles-and-accounts) · [Part 2](https://anurag9689.github.io/blog/post.html?slug=quizzer-teacher-studio-and-rich-quiz-builder) · [Part 3](https://anurag9689.github.io/blog/post.html?slug=quizzer-hosting-live-quiz-rooms) · [Part 4](https://anurag9689.github.io/blog/post.html?slug=quizzer-student-experience-joining-and-taking-quizzes) · [Part 5](https://anurag9689.github.io/blog/post.html?slug=quizzer-results-item-analysis-and-review) · [Part 6](https://anurag9689.github.io/blog/post.html?slug=quizzer-admin-command-center) · [Index](https://anurag9689.github.io/blog/index.html?series=Quizzer%20Complete%20User%20Guide)
<!-- AUTO:BLOGS:END -->

---

### Selected Production & Engineering Highlights

* **Vision–Tactile 6D Pose Calibration (`vision-301`)** — Fused RealSense RGB-D, FoundationPose, Kabsch/SVD plane fitting, and sub-pixel STag fiducial PnP drift compensation across **4 industrial welding sites**, cutting seam error by **85–90% (`4.5 mm → 0.3 mm`)** in 18–22s.
* **JSON-Configured Path Planning & Solvers/Modifiers** — Built declarative manual path alignment using pluggable N-way 3D plane / 2D line intersection Solvers and arc-length seam-shift Modifiers with near-weld close-touch probing, cutting calibration cycle time from **`~282s → ~90–100s`**.
* **Edge AI & PNC Platform (`api-103`, `vision-106`, `obj_maker`)** — Architected and made `api-103` locally deployable for Terafac's PNC platform, optimized **FoundationPose** to run on **Jetson Orin NX**, and built a parametric 3D [**Object Generator**](https://obj-generator.vercel.app/) to synthesize random weldable assemblies.
* **Backend & AI Systems (`AttentionVerse` — Contract)** — Built `thecoder-backend` / `thecoder-ai` (Django, Celery, Redis, OpenAI) for dynamic REST API & schema generation, `thecoder-search-2` (Python `ast` + LangChain + ChromaDB), and the **IIT Mandi iHUB Health API** (PostgreSQL + OpenCV OCR + Firebase alerts).

---

### Other Public Projects

| Project | Focus | Highlights |
| :--- | :--- | :--- |
| [**Object Generator**](https://obj-generator.vercel.app/) | 3D CAD / Geometry | Parametric generator synthesizing random weldable 3D assemblies |
| [**SyncHub**](https://github.com/Anurag9689/SyncHub) | Flask · AWS S3 | Offline-first LAN object store with automatic delta sync to AWS S3 |

---

### Technical Stack *(auto-synced from [1-Page Resume](https://anurag9689.github.io/Anurag_Pandey_Resume.pdf))*

<!-- AUTO:SKILLS:START -->
| Area | Technologies |
| :--- | :--- |
| **Languages** | `Python` · `C++` · `JavaScript/TypeScript` · `Java` · `Go` · `Dart` · `SQL` |
| **AI & 3D Vision** | `PyTorch` · `Open3D` · `OpenCV` · `MuJoCo` |
| **Foundation Models** | `FoundationPose` · `SAM 2/3` · `DINOv2` · `ViT` |
| **Backend & Cloud** | `FastAPI` · `Flask` · `Django/DRF` · `WebSockets` · `React` · `Flutter` · `WebRTC` · `PostgreSQL` · `Redis` · `AWS (EC2, S3)` · `GCP (VM, GCS)` · `Docker` · `Nginx` · `Linux` |
<!-- AUTO:SKILLS:END -->

---

### Background

* **Terafac Technologies Pvt. Ltd.** — Jr. Software Engineer (`Jul 2026 – Sep 2026`) ← Intern (`Jan 2026 – Jul 2026`) ← Contract (`Jun 2024 – Dec 2025`)
* **AttentionVerse (TheCoder)** — Software Engineer, Contract (`Jan 2022 – Apr 2024`)
* **Samsung Display Noida** — Assistant Engineer, Manufacturing / OLB Core (`Apr 2021 – Jan 2022`)
* **USAR, GGSIPU** — B.Tech in AI & ML (`Aug 2023 – Aug 2026`, 8th-Sem Project: `36/40`, 1st in Batch) · Cloud Computing Team Lead, AWS Cloud Club GGSIPU
