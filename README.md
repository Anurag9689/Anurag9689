## Anurag Pandey (`@feignbird`)

**AI/ML & 3D Computer Vision Engineer · Backend Systems**  
Delhi, India · B.Tech in AI & ML (USAR, GGSIPU)

[![Portfolio](https://img.shields.io/badge/Portfolio-anurag9689.github.io-111827?style=flat-square)](https://anurag9689.github.io/)
[![Resume](https://img.shields.io/badge/Resume-1--Page%20PDF-1d4ed8?style=flat-square)](https://anurag9689.github.io/Anurag_Pandey_Resume.pdf)
[![LinkedIn](https://img.shields.io/badge/LinkedIn--anurag--pandey---0a66c2?style=flat-square)](https://www.linkedin.com/in/-anurag-pandey-/)
[![Email](https://img.shields.io/badge/Email-anuragpandey9689%40gmail.com-374151?style=flat-square)](mailto:anuragpandey9689@gmail.com)

---

I build closed-loop **3D perception & robotic calibration pipelines**, **edge AI inference services**, and **real-time backend systems**. Most recently at **Terafac Technologies**, I worked across 3D vision (`vision-301`), the PNC platform backend (`api-103`), and 6D pose estimation (`vision-106`) deployed across **4 industrial robotic welding sites**.

```text
perception (RealSense RGB-D, FoundationPose, SAM 2/3, STag PnP)
    └── calibration (Kabsch/SVD, N-way 3D/2D Solvers & Modifiers, MoveT close-touch)
            └── execution & cloud (api-103, Flask/Socket.IO, Go WebSockets, Jetson Orin NX, AWS/GCP)
```

---

### Engineering Highlights

* **Vision–Tactile 6D Pose Calibration (`vision-301`)** — Fused RealSense RGB-D, FoundationPose, Kabsch/SVD plane fitting, and sub-pixel STag fiducial PnP drift compensation, cutting weld seam error by **85–90% (`4.5 mm → 0.3 mm`)** in 18–22s.
* **JSON-Configured Path Planning & Solvers/Modifiers** — Built declarative manual path alignment using pluggable N-way 3D plane / 2D line intersection Solvers and arc-length seam-shift Modifiers with near-weld close-touch probing, cutting calibration cycle time from **`~282s → ~90–100s`**.
* **Edge AI & PNC Platform (`api-103`, `vision-106`, `obj_maker`)** — Architected and made `api-103` locally deployable for Terafac's PNC platform, optimized **FoundationPose** to run on **Jetson Orin NX**, and built a parametric 3D [**Object Generator**](https://obj-generator.vercel.app/) to synthesize random weldable assemblies.
* **Backend & AI Systems (`AttentionVerse` — Contract)** — Built `thecoder-backend` / `thecoder-ai` (Django, Celery, Redis, OpenAI) for dynamic REST API & schema generation, `thecoder-search-2` (Python `ast` + LangChain + ChromaDB), and the **IIT Mandi iHUB Health API** (PostgreSQL + OpenCV OCR + Firebase alerts).

---

### Selected Public Projects & Benchmarks

| Project | Focus | Highlights |
| :--- | :--- | :--- |
| [**Object Generator**](https://obj-generator.vercel.app/) | 3D CAD / Geometry | Parametric generator synthesizing random weldable 3D assemblies |
| [**Chess Stream**](https://github.com/Anurag9689/chess_stream) | Go · Flutter · WebRTC | 1v1 matchmaking & live chess/video streaming over WebRTC Data Channels |
| [**SyncHub**](https://github.com/Anurag9689/SyncHub) | Flask · AWS S3 | Offline-first LAN object store with automatic delta sync to AWS S3 |
| [**Quizzer-Backend**](https://github.com/Anurag9689/Quizzer-Backend) | Go · WebSockets | Concurrent Go WebSocket server with channels & mutex-guarded room hubs |
| **DexGraspVLA MuJoCo Bridge** | MuJoCo · PyTorch | 7-DoF Panda + 18-DoF Shadow Hand, SAM 2 + Cutie tracking & DINOv2 heatmaps |
| **ML Competitions** | PyTorch · ViT · LightGBM | FOOD-101 (**84.24% Top-1**) · I2V (**86.80% F1**) · Amazon ML multimodal pricing |

---

### Technical Stack

| Area | Technologies |
| :--- | :--- |
| **Languages** | `Python` · `C++` · `JavaScript / TypeScript` · `Java` · `Go` · `Dart` |
| **AI & 3D Vision** | `PyTorch` · `Open3D` · `OpenCV` · `MuJoCo` |
| **Worked With** | `FoundationPose` · `SAM 2 / 3` · `DINOv2` · `ViT` |
| **Backend & Cloud** | `FastAPI` · `Flask` · `Django / DRF` · `Go WebSockets` · `React` · `Flutter` · `WebRTC` · `PostgreSQL` · `Redis` · `AWS (EC2, S3)` · `GCP (VM, Buckets)` · `Docker` · `Nginx` · `Linux` |

---

### Background

* **Terafac Technologies Pvt. Ltd.** — Jr. Software Engineer (`Jul 2026 – Sep 2026`) ← Intern (`Jan 2026 – Jul 2026`) ← Contract (`Jun 2024 – Dec 2025`)
* **AttentionVerse (TheCoder)** — Software Engineer, Contract (`Jan 2022 – Apr 2024`)
* **Samsung Display Noida** — Assistant Engineer, Manufacturing / OLB Core (`Apr 2021 – Jan 2022`)
* **USAR, GGSIPU** — B.Tech in AI & ML (`Aug 2023 – Aug 2026`, 8th-Sem Project: `36/40`, 1st in Batch) · Cloud Computing Team Lead, AWS Cloud Club GGSIPU
