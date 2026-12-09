<p align="center">
  <img src="./assets/header.svg" width="100%" alt="SmurfCat1234: Rust and wgpu rendering, iOS, macOS and Android app development, faster loading and a smoother UI, LifeOS, self-hosted AI agents">
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Rust-B7410E?style=for-the-badge&logo=rust&logoColor=white" alt="Rust">
  <img src="https://img.shields.io/badge/C%2B%2B-00599C?style=for-the-badge&logo=cplusplus&logoColor=white" alt="C++">
  <img src="https://img.shields.io/badge/Swift-F05138?style=for-the-badge&logo=swift&logoColor=white" alt="Swift">
  <img src="https://img.shields.io/badge/TypeScript-3178C6?style=for-the-badge&logo=typescript&logoColor=white" alt="TypeScript">
  <img src="https://img.shields.io/badge/Python-3670A0?style=for-the-badge&logo=python&logoColor=ffdd54" alt="Python">
  <img src="https://img.shields.io/badge/SQL-2B625F?style=for-the-badge&logo=postgresql&logoColor=white" alt="SQL">
  <br>
  <img src="https://img.shields.io/badge/Vulkan-AC162C?style=for-the-badge&logo=vulkan&logoColor=white" alt="Vulkan">
  <img src="https://img.shields.io/badge/wgpu-2B2B2B?style=for-the-badge&logo=webgpu&logoColor=white" alt="wgpu">
  <img src="https://img.shields.io/badge/OpenGL_ES-5586A4?style=for-the-badge&logo=opengl&logoColor=white" alt="OpenGL ES">
  <img src="https://img.shields.io/badge/macOS-000000?style=for-the-badge&logo=macos&logoColor=white" alt="macOS">
  <img src="https://img.shields.io/badge/iOS-1C1C1E?style=for-the-badge&logo=ios&logoColor=white" alt="iOS">
  <img src="https://img.shields.io/badge/Android-3DDC84?style=for-the-badge&logo=android&logoColor=black" alt="Android">
  <br>
  <img src="https://img.shields.io/badge/Tauri-24C8D8?style=for-the-badge&logo=tauri&logoColor=black" alt="Tauri">
  <img src="https://img.shields.io/badge/React-20232A?style=for-the-badge&logo=react&logoColor=61DAFB" alt="React">
  <img src="https://img.shields.io/badge/Tailwind_CSS-0F172A?style=for-the-badge&logo=tailwindcss&logoColor=38BDF8" alt="Tailwind CSS">
  <img src="https://img.shields.io/badge/CMake-064F8C?style=for-the-badge&logo=cmake&logoColor=white" alt="CMake">
  <img src="https://img.shields.io/badge/GitHub_Actions-2088FF?style=for-the-badge&logo=githubactions&logoColor=white" alt="GitHub Actions">
  <img src="https://img.shields.io/badge/Git-F05032?style=for-the-badge&logo=git&logoColor=white" alt="Git">
</p>

## About

Lately most of my time goes into [Aurora Viewer](https://github.com/Aurora-Viewer/Aurora-Viewer), an open-source 3D virtual-world client written in Rust with a wgpu renderer (Vulkan, OpenGL ES). I work on the parts users feel: frame time, long stalls, data that never finishes loading, and small UI details that make an app feel unfinished. Outside of that I build iOS, macOS and Android apps and websites.

**What I work on**

- **Rendering performance**: alpha-masked (cut-out) grass and foliage were shaded once for every overlapping layer. I added a depth prepass so each pixel is shaded only once: grass got 75 % cheaper on the GPU and FPS went up by as much as 52 %, with a pixel-for-pixel identical image and a test that keeps it that way.
- **Reliability**: loads that stall, requests that fail after a server handoff, freezes with very large data sets. I find where the state goes wrong and add the retry, the timeout or the missing check.
- **Cross-platform builds**: Windows is my main machine; I also build and test on macOS, Linux, iOS and Android, including Android CI with lint and smoke tests.
- **Fixing at the source**: when a bug comes from a dependency such as [wgpu](https://github.com/gfx-rs/wgpu), or from the older C++ code the project learns from, I report it or send the fix there as well, not only a workaround in the app.
- **Review and QA**: I review other contributors' pull requests, rerun them on my own CI, and write test plans and small QA tools (scripted launchers, sample link catalogs, before/after captures) so a tester can check a change in a few minutes.

**How I work**

I like to start from the user's side: a vague "it freezes sometimes" becomes a short list of steps that anyone can reproduce. From there I find the cause, keep the fix small, and back it with numbers or screenshots, so the result is easy to verify instead of something to take on trust. I write pull requests the same way: what changes for the user, how it was measured, and how to test it.

**Also interested in**: running LLMs and agents locally, 3D content tools (Blender, Unity), and small Python data projects.

## Selected work

| | Contribution | Where |
|:-:|---|---|
| ⚡ | [Cut-out grass and foliage up to 75 % cheaper on the GPU, up to +52 % FPS, same image](https://github.com/Aurora-Viewer/Aurora-Viewer/pull/5527) | Aurora Viewer · merged |
| 📦 | [Recover stalled loads and restore late login attachments](https://github.com/Aurora-Viewer/Aurora-Viewer/pull/3888) | Aurora Viewer · merged |
| 🔁 | [Retry folder reads after a previous server returns 403](https://github.com/Aurora-Viewer/Aurora-Viewer/pull/5174) | Aurora Viewer · merged |
| 🤖 | [Android: fix world rendering on OpenGL ES 3.0 / 3.1](https://github.com/OliveiraLands/Aurora-Viewer/pull/2) · [CI build, lint and smoke tests](https://github.com/OliveiraLands/Aurora-Viewer/pull/5) | Android build · in review |
| 🔍 | [Deduplicate overlapping inventory reads](https://github.com/FirestormViewer/phoenix-firestorm/pull/332) in the upstream C++ code | Firestorm · in review |

## Side projects

| | Project | Stack |
|:-:|---|---|
| 🔎 | **[codecite](https://github.com/SmurfCat1234/codecite)**: ask questions about a large codebase (wgpu, 360k lines of Rust) and get answers that cite `file:line`. Tested on 86 real bug reports fixed after the indexed snapshot: hybrid search puts a file from the real fix in the top 5 for 70 % of them, and the README breaks down the ones it misses | Rust · tree-sitter · tantivy · ONNX · LLMs |
| 🗂️ | **LifeOS** (private): a personal planning app that treats goals, habits and tasks like a Git repository, with one shared Rust core and two front ends | Rust · egui · Tauri 2 · React · Tailwind |
| 📱 | **iOS and macOS apps**: a consumer iOS app written by hand in Swift, built and tested in Xcode and the iOS Simulator; also helped get a Rust 3D client running on iPhone, iPad and Android | Swift · Xcode · Rust |
| 🌐 | **Websites**: hand-written sites and web front ends, from landing pages to app dashboards | TypeScript · React · HTML / CSS |
| 🛰️ | **Self-hosted AI agents**: I set up and run several agent profiles on my own machine and a cloud VM, with Discord and Telegram bots, voice output and a web UI for my phone | Hermes Agent · Linux VM · bot APIs |

<details>
<summary><b>Also in progress</b></summary>
<br>

- Ray tracing that no longer drops to 5 fps while heavy avatars load (avatar rebuilds 12 → 1)
- Built-in video recording, 9:16 portrait mode and GPU-accelerated 4K/8K capture
- Chat improvements: link previews, inline media and per-site trust controls

</details>

## GitHub activity

<p align="center">
  <img src="./assets/activity.svg" width="49%" alt="Open-source activity: pull requests merged upstream, in review, issues and contributions">
  <img src="./assets/repos.svg" width="49%" alt="Pull requests per upstream repository">
</p>

<p align="center">
  <img src="./assets/snake.svg" width="100%" alt="Contribution graph animation">
</p>

<sub>The cards are rebuilt every day by a GitHub Action in this repository from public data.</sub>

<!--
## Contact
Add links here when ready, for example:
[![LinkedIn](https://img.shields.io/badge/LinkedIn-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white)](https://www.linkedin.com/in/YOUR-HANDLE)
-->
