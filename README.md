<p align="center">
  <picture><source media="(max-width: 600px)" srcset="https://github.com/SmurfCat1234/SmurfCat1234/raw/main/assets/phone/header.svg"><img src="./assets/header.svg" width="100%" alt="SmurfCat1234, software engineer: Rust and wgpu rendering, iOS, macOS and Android apps, faster loading and a smoother UI, LifeOS, self-hosted AI agents"></picture>
</p>

## About

- 📊 I built [Model Cost Guide](https://smurfcat1234.github.io/model-cost-guide/) to see when paying for more reasoning improves coding scores across Claude, GPT, and Gemini.
- 🦀 Lately most of my time goes into [Aurora Viewer](https://github.com/Aurora-Viewer/Aurora-Viewer), an open-source 3D virtual-world client in Rust with a wgpu renderer: rendering performance, loading reliability and cross-platform builds.
- 🎥 Building webcam and video motion tracking that turns a person's movement into avatar animation: a local MediaPipe worker, a take editor with trimming and joint repair, and one-step upload as a gesture with its soundtrack.
- 🔎 Built [codecite](https://github.com/SmurfCat1234/codecite), a code search assistant that answers with `file:line` citations and is measured on real bug reports.
- 📱 Also build iOS (Swift), macOS and Android apps and websites.
- 🧪 Review other contributors' pull requests and write the test plans and small QA tools that go with them.

<details>
<summary><b>More about what I work on and how</b></summary>
<br>

**What I work on**

- **Rendering performance**: I profile where GPU and CPU time goes, look for work that is drawn or shaded more often than needed, and make it cheaper without changing what users see.
- **Reliability**: loads that stall, requests that fail after a server handoff, freezes with very large data sets. I find where the state goes wrong and add the retry, the timeout or the missing check.
- **Cross-platform builds**: Windows is my main machine; I also build and test on macOS, Linux, iOS and Android, including Android CI with lint and smoke tests.
- **Fixing at the source**: when a bug comes from a dependency such as [wgpu](https://github.com/gfx-rs/wgpu), or from the older C++ code the project learns from, I report it or send the fix there as well, not only a workaround in the app.
- **Review and QA**: I review other contributors' pull requests, rerun them on my own CI, and write test plans and small QA tools (scripted launchers, sample link catalogs, before/after captures) so a tester can check a change in a few minutes.

**How I work**

I like to start from the user's side: a vague "it freezes sometimes" becomes a short list of steps that anyone can reproduce. From there I find the cause, keep the fix small, and back it with numbers or screenshots, so the result is easy to verify instead of something to take on trust. I write pull requests the same way: what changes for the user, how it was measured, and how to test it.

**Also interested in**: running LLMs and agents locally, 3D content tools (Blender, Unity), and small Python data projects.

</details>

## Stack

<p align="center">
  <img src="https://skillicons.dev/icons?i=rust,cpp,swift,ts,py,react,tailwind,tauri,apple,androidstudio,linux,cmake,githubactions,git,postgres&theme=dark&perline=15" alt="Rust, C++, Swift, TypeScript, Python, React, Tailwind, Tauri, Apple platforms, Android, Linux, CMake, GitHub Actions, Git, PostgreSQL">
</p>
<p align="center">
  <img src="https://img.shields.io/badge/wgpu-2B2B2B?style=flat-square&logo=webgpu&logoColor=white" alt="wgpu"> <img src="https://img.shields.io/badge/Vulkan-AC162C?style=flat-square&logo=vulkan&logoColor=white" alt="Vulkan"> <img src="https://img.shields.io/badge/OpenGL_ES-5586A4?style=flat-square&logo=opengl&logoColor=white" alt="OpenGL ES"> <img src="https://img.shields.io/badge/iOS-1C1C1E?style=flat-square&logo=ios&logoColor=white" alt="iOS"> <img src="https://img.shields.io/badge/Android-3DDC84?style=flat-square&logo=android&logoColor=white" alt="Android"> <img src="https://img.shields.io/badge/egui-3B4A2C?style=flat-square" alt="egui"> <img src="https://img.shields.io/badge/tree--sitter-3B4A2C?style=flat-square" alt="tree--sitter"> <img src="https://img.shields.io/badge/RAG_pipelines-3B4A2C?style=flat-square" alt="RAG pipelines"> <img src="https://img.shields.io/badge/GPU_profiling-3B4A2C?style=flat-square" alt="GPU profiling">
</p>

## Projects

<p align="center">
  <a href="https://smurfcat1234.github.io/model-cost-guide/"><picture><source media="(max-width: 600px)" srcset="https://github.com/SmurfCat1234/SmurfCat1234/raw/main/assets/phone/model-cost-guide.svg"><img src="./assets/model-cost-guide.svg" width="100%" alt="Open Model Cost Guide. Compare FrontierCode 2.0 scores and cost per attempt for Opus, Sonnet, GPT, and Gemini at Medium effort."></picture></a>
</p>

<table>
<tr>
<td colspan="2" valign="top">
<h3>📊 <a href="https://smurfcat1234.github.io/model-cost-guide/">Model Cost Guide</a></h3>
<a href="https://smurfcat1234.github.io/model-cost-guide/"><img src="https://img.shields.io/badge/open_site-b6f23a?style=flat-square" alt="Open site"></a>
<a href="https://github.com/SmurfCat1234/model-cost-guide"><img src="https://img.shields.io/badge/code-13233A?style=flat-square&logo=github&logoColor=white" alt="Source code"></a>
<p><a href="https://smurfcat1234.github.io/model-cost-guide/?test=frontier&amp;view=limit&amp;limit=1#compare">Which models score highest under $1 per attempt?</a> Set a budget, change the reasoning effort, and share a side-by-side comparison.</p>
<sub><a href="https://smurfcat1234.github.io/model-cost-guide/#api">API cost calculator</a> · <a href="https://smurfcat1234.github.io/model-cost-guide/#plans">Monthly plans</a> · <a href="https://smurfcat1234.github.io/model-cost-guide/#usage">Subscription limits</a></sub>
</td>
</tr>
<tr>
<td width="50%" valign="top">
<h3>🔎 <a href="https://github.com/SmurfCat1234/codecite">codecite</a></h3>
<a href="https://github.com/SmurfCat1234/codecite"><img src="https://img.shields.io/badge/code-13233A?style=flat-square&logo=github&logoColor=white" alt="code"></a>
<p>Ask questions about a large codebase (wgpu, 360k lines of Rust) and get answers that cite <code>file:line</code>. Tested on 86 real bug reports fixed after the indexed snapshot: hybrid search puts a file from the real fix in the top 5 for 70 % of them, and the README explains the misses.</p>
<sub>Rust · tree-sitter · tantivy · ONNX · LLMs</sub>
</td>
<td width="50%" valign="top">
<h3>🗂️ <a href="https://github.com/SmurfCat1234/lifeos-showcase">LifeOS</a></h3>
<img src="https://img.shields.io/badge/private-3B4A2C?style=flat-square" alt="private">
<a href="https://github.com/SmurfCat1234/lifeos-showcase"><img src="https://img.shields.io/badge/overview-6FD3A8?style=flat-square" alt="overview"></a>
<p>A local-first desktop planner in Rust and Tauri with an LLM copilot. It plans your day with Codex, Claude, Gemini or a local Ollama model, and proposes typed changes that you review and can undo.</p>
<p><a href="https://github.com/SmurfCat1234/lifeos-showcase">Overview &amp; screenshots</a></p>
<sub>Rust · egui · Tauri 2 · React · Tailwind</sub>
</td>
</tr>
<tr>
<td width="50%" valign="top">
<h3>📱 iOS and macOS apps</h3>

<p>A consumer iOS app written by hand in Swift, built and tested in Xcode and the iOS Simulator. Also helped get a Rust 3D client running on iPhone, iPad and Android.</p>
<sub>Swift · Xcode · Rust</sub>
</td>
<td width="50%" valign="top">
<h3>🛰️ Self-hosted AI agents</h3>

<p>Several agent profiles running on my own machine and a cloud VM, with Discord and Telegram bots, voice output and a web UI I use from my phone.</p>
<sub>Hermes Agent · Linux VM · bot APIs</sub>
</td>
</tr>
</table>

## Open-source contributions

| | Area | Changes | Status |
|:-:|---|---|---|
| ⚡ | **Performance** | [Cut-out grass and foliage up to 75 % cheaper on the GPU, same image](https://github.com/Aurora-Viewer/Aurora-Viewer/pull/5527) · [Inventory window updates in place instead of rebuilding](https://github.com/Aurora-Viewer/Aurora-Viewer/pull/6099) · [Outfit changes stop rescanning a large inventory](https://github.com/Aurora-Viewer/Aurora-Viewer/pull/6147) · [Fewer frame stalls in Places](https://github.com/Aurora-Viewer/Aurora-Viewer/pull/5749) | merged |
| 🧷 | **Reliability** | [No freeze when wearing attachments with a large inventory](https://github.com/Aurora-Viewer/Aurora-Viewer/pull/6080) · [Worn attachments kept while outfit data loads](https://github.com/Aurora-Viewer/Aurora-Viewer/pull/6101) · [Stalled loads recover](https://github.com/Aurora-Viewer/Aurora-Viewer/pull/3888) · [Folder reads retried after a 403](https://github.com/Aurora-Viewer/Aurora-Viewer/pull/5174) | merged |
| 🖥️ | **Rendering** | [Vsync off no longer capped at the screen rate under Streamline](https://github.com/Aurora-Viewer/Aurora-Viewer/pull/5495) | merged |
| 🤖 | **Android** | [World rendering on OpenGL ES 3.0 / 3.1](https://github.com/OliveiraLands/Aurora-Viewer/pull/2) · [CI build, lint and smoke tests](https://github.com/OliveiraLands/Aurora-Viewer/pull/5) | in review |
| 🔍 | **Upstream C++** | [Deduplicate overlapping inventory reads](https://github.com/FirestormViewer/phoenix-firestorm/pull/332) (Firestorm) | in review |

<details>
<summary><b>Also in progress</b></summary>
<br>

- [Webcam and video motion tracking that turns movement into avatar animation](https://github.com/Aurora-Viewer/Aurora-Viewer/pull/5066)
- [Media link previews and inline playback in chat](https://github.com/Aurora-Viewer/Aurora-Viewer/pull/5045)
- Ray tracing that no longer drops to 5 fps while heavy avatars load (avatar rebuilds 12 → 1)
- Built-in video recording, 9:16 portrait mode and GPU-accelerated 4K/8K capture

</details>

## GitHub activity

<p align="center">
  <a href="https://github.com/search?q=is%3Apr+is%3Amerged+author%3ASmurfCat1234+-user%3ASmurfCat1234&type=pullrequests"><picture><source media="(max-width: 600px)" srcset="https://github.com/SmurfCat1234/SmurfCat1234/raw/main/assets/phone/oss.svg"><img src="./assets/oss.svg" width="100%" alt="Open source, live from GitHub: pull requests merged upstream, combined stars of those projects, lines changed, recent pace and pull requests in review"></picture></a>
</p>

<p align="center">
  <a href="https://github.com/search?q=is%3Apr+author%3ASmurfCat1234+-user%3ASmurfCat1234&type=pullrequests&s=created&o=desc"><picture><source media="(max-width: 600px)" srcset="https://github.com/SmurfCat1234/SmurfCat1234/raw/main/assets/phone/pr-activity.svg"><img src="./assets/pr-activity.svg" width="100%" alt="Latest upstream pull requests with size and status, and pull requests per upstream project"></picture></a>
</p>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/snake.svg">
  <source media="(prefers-color-scheme: light)" srcset="./assets/snake-light.svg">
  <img src="./assets/snake.svg" width="100%" alt="Contribution graph animation">
</picture>

<sub>A GitHub Action rebuilds the activity cards daily from public data.</sub>

<p align="center"><img src="./assets/footer.svg" width="100%" alt=""></p>

<!--
## Contact
Add links here when ready, for example:
[![LinkedIn](https://img.shields.io/badge/LinkedIn-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white)](https://www.linkedin.com/in/YOUR-HANDLE)
-->
