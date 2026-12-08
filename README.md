<p align="center">
  <img src="./assets/header.svg" width="100%" alt="SmurfCat1234: Rust and wgpu/Vulkan rendering, performance work and bug fixes in a Second Life viewer">
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Rust-B7410E?style=for-the-badge&logo=rust&logoColor=white" alt="Rust">
  <img src="https://img.shields.io/badge/C%2B%2B-00599C?style=for-the-badge&logo=cplusplus&logoColor=white" alt="C++">
  <img src="https://img.shields.io/badge/Python-3670A0?style=for-the-badge&logo=python&logoColor=ffdd54" alt="Python">
  <img src="https://img.shields.io/badge/TypeScript-3178C6?style=for-the-badge&logo=typescript&logoColor=white" alt="TypeScript">
  <img src="https://img.shields.io/badge/SQL-2B625F?style=for-the-badge&logo=postgresql&logoColor=white" alt="SQL">
  <br>
  <img src="https://img.shields.io/badge/Vulkan-AC162C?style=for-the-badge&logo=vulkan&logoColor=white" alt="Vulkan">
  <img src="https://img.shields.io/badge/wgpu-2B2B2B?style=for-the-badge&logo=webgpu&logoColor=white" alt="wgpu">
  <img src="https://img.shields.io/badge/OpenGL_ES-5586A4?style=for-the-badge&logo=opengl&logoColor=white" alt="OpenGL ES">
  <img src="https://img.shields.io/badge/CMake-064F8C?style=for-the-badge&logo=cmake&logoColor=white" alt="CMake">
  <img src="https://img.shields.io/badge/GitHub_Actions-2088FF?style=for-the-badge&logo=githubactions&logoColor=white" alt="GitHub Actions">
  <img src="https://img.shields.io/badge/Git-F05032?style=for-the-badge&logo=git&logoColor=white" alt="Git">
</p>

## About

I work mostly on desktop software, and most of my time goes into [Aurora Viewer](https://github.com/Aurora-Viewer/Aurora-Viewer), a Second Life viewer written in Rust with a wgpu / Vulkan renderer. I care about the parts users feel: frame time, long stalls, inventory that never finishes loading, and small UI bugs that make an app feel broken.

How I usually work: turn a vague report into steps someone else can reproduce, find the cause, fix it, then measure the result and write down how to test it. When the bug is shared with other viewers, I compare against the C++ code it came from ([Firestorm](https://github.com/FirestormViewer/phoenix-firestorm), the [official viewer](https://github.com/secondlife/viewer)) and send the fix there too.

## Selected work

| | Contribution | Where |
|:-:|---|---|
| ⚡ | [Cut-out grass and foliage up to 75 % cheaper on the GPU, up to +52 % FPS, same image](https://github.com/Aurora-Viewer/Aurora-Viewer/pull/5527) | Aurora Viewer · merged |
| 🧩 | [Query Vulkan 1.2 descriptor-indexing features on devices that lack the extension name (Android emulator)](https://github.com/gfx-rs/wgpu/pull/11227) | gfx-rs/wgpu · merged |
| 📦 | [Recover stalled inventory loads and restore late login attachments](https://github.com/Aurora-Viewer/Aurora-Viewer/pull/3888) | Aurora Viewer · merged |
| 🔁 | [Retry inventory folder reads after a previous region returns 403](https://github.com/Aurora-Viewer/Aurora-Viewer/pull/5174) | Aurora Viewer · merged |
| 🧭 | [Bring your teleport history with you](https://github.com/Aurora-Viewer/Aurora-Viewer/pull/4448) | Aurora Viewer · merged |
| 🔍 | [Deduplicate overlapping AIS inventory reads](https://github.com/FirestormViewer/phoenix-firestorm/pull/332) · [same fix for the official viewer](https://github.com/secondlife/viewer/pull/6757) | Firestorm · Second Life · in review |

<details>
<summary><b>Also in progress</b></summary>
<br>

- Ray tracing that no longer drops to 5 fps while heavy avatars load (avatar rebuilds 12 → 1)
- Built-in video recording, 9:16 portrait mode and GPU-accelerated 4K/8K capture
- Android build: OpenGL ES 3.0/3.1 rendering, CI build, lint and smoke tests
- Interface translations for 20 languages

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
