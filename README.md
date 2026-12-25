<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/hero-dark-v2.svg">
  <source media="(prefers-color-scheme: light)" srcset="./assets/hero-light-v2.svg">
  <img alt="Kirtan (@ThatKJ) — Open-source contributor building static-analysis fixes, developer tools, ML & quant research." src="./assets/hero-light-v2.svg" width="100%">
</picture>

<p align="left">
  <a href="https://thatkirtan.tech"><img alt="Portfolio" src="https://img.shields.io/badge/Portfolio-thatkirtan.tech-18181B?style=flat-square&logo=googlechrome&logoColor=FAFAFA"/></a>
  <a href="https://www.linkedin.com/in/kirtan-joshi-cse/"><img alt="LinkedIn" src="https://img.shields.io/badge/LinkedIn-kirtan--joshi--cse-27272A?style=flat-square&logo=linkedin&logoColor=FAFAFA"/></a>
  <a href="mailto:kirtan120007@gmail.com"><img alt="Email" src="https://img.shields.io/badge/Email-kirtan120007%40gmail.com-18181B?style=flat-square&logo=gmail&logoColor=FAFAFA"/></a>
  <a href="https://github.com/pulls?q=is%3Apr+is%3Amerged+author%3AThatKJ+-user%3AThatKJ"><img alt="Merged PRs" src="https://img.shields.io/badge/Merged%20PRs-52%20across%2015%20repos-27272A?style=flat-square&logo=git&logoColor=FAFAFA"/></a>
  <a href="#quantitative-research"><img alt="WorldQuant BRAIN" src="https://img.shields.io/badge/WQ%20BRAIN-94%20active%20alphas-18181B?style=flat-square&logo=chartdotjs&logoColor=FAFAFA"/></a>
</p>

CS student in **India** shipping production pull requests in **Python**, **Java**, **C++**, and **TypeScript**. I focus on correctness bugs, reproducible ML benchmarks, and local-first developer tools.

---

### Open-Source Impact

| Repository | Merged PRs | What I Shipped |
|---|---:|---|
| **[checkstyle/checkstyle](https://github.com/checkstyle/checkstyle/pulls?q=is%3Apr+is%3Amerged+author%3AThatKJ)** | **[16](https://github.com/checkstyle/checkstyle/pulls?q=is%3Apr+is%3Amerged+author%3AThatKJ)** | Website dark mode (`#22794`), `XmlMeta` test coverage, CI/shellcheck fixes, AST check fixes, and peer PR reviews |
| **[ML4SCI/DeepLense-AI-Scientist](https://github.com/ML4SCI/DeepLense-AI-Scientist/pulls?q=is%3Apr+is%3Amerged+author%3AThatKJ)** | **[8](https://github.com/ML4SCI/DeepLense-AI-Scientist/pulls?q=is%3Apr+is%3Amerged+author%3AThatKJ)** | End-to-end Model I distribution-shift benchmark: paired controls (`#437`), eval pipeline (`#509`), noise/PSF shifts (`#624`), cross-architecture eval (`#833`), holdout seed namespaces (`#896`) |
| **[openvinotoolkit/openvino](https://github.com/openvinotoolkit/openvino/pulls?q=is%3Apr+is%3Amerged+author%3AThatKJ)** | **[3](https://github.com/openvinotoolkit/openvino/pulls?q=is%3Apr+is%3Amerged+author%3AThatKJ)** | Core shape inference & validation fixes: `CumSum` (`#39175`), `Col2Im` (`#39842`), `ReverseSequence` (`#39852`) |
| **[sympy/sympy](https://github.com/sympy/sympy/pulls?q=is%3Apr+is%3Amerged+author%3AThatKJ)** | **[2](https://github.com/sympy/sympy/pulls?q=is%3Apr+is%3Amerged+author%3AThatKJ)** | Code printers: `SymPyPrinter` spacing (`#31203`) and JS `NaN` codegen (`#31195`) |
| **[zulip/zulip](https://github.com/zulip/zulip/pulls?q=is%3Apr+is%3Amerged+author%3AThatKJ)** | **[1](https://github.com/zulip/zulip/pulls?q=is%3Apr+is%3Amerged+author%3AThatKJ)** | Test suite cleanup (`#40707`) |

---

### Quantitative Research

| Platform | Active Alphas | Completed Simulations | Regions |
|---|---:|---:|---|
| **WorldQuant BRAIN** | **94** | **56,386** | `ASI` 44 · `CHN` 33 · `USA` 15 · `IND` 2 |

<sub>Aggregate counts only — synced weekly via live API check. No formulas, alpha IDs, or proprietary metrics are stored publicly.</sub>

---

### Selected Work

<table>
  <tr>
    <td width="50%" valign="top">
      <strong><a href="https://github.com/ThatKJ/deeplense-robustness-research">DeepLense Robustness Research</a></strong><br/>
      <sub>External benchmark reports, figures, and checksum-verified checkpoint archives for gravitational-lensing distribution-shift experiments.</sub><br/><br/>
      <code>PyTorch</code> <code>Reproducibility</code> <code>Science ML</code><br/>
      <a href="https://github.com/ThatKJ/deeplense-robustness-research">Report</a> · <a href="https://github.com/ThatKJ/deeplense-robustness-research/releases/tag/v1.0.0-checkpoints">Checkpoints (v1.0.0)</a>
    </td>
    <td width="50%" valign="top">
      <strong><a href="https://github.com/ThatKJ/sieve">Sieve</a></strong><br/>
      <sub>Evidence-based intake gate for open-source pull requests, powered by a local open-weight model so triage stays private and auditable.</sub><br/><br/>
      <code>Python</code> <code>Local LLMs</code> <code>DevTools</code><br/>
      <a href="https://github.com/ThatKJ/sieve">Source</a> · <a href="https://web-ten-mauve-54.vercel.app">Live Demo</a>
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <strong><a href="https://github.com/ThatKJ/blastgate-graphhacks-2026">BlastGate</a></strong><br/>
      <sub>Graph-powered pre-merge change-impact analysis built with FalkorDB to surface downstream risk before code lands.</sub><br/><br/>
      <code>Python</code> <code>FalkorDB</code> <code>Graph Analysis</code><br/>
      <a href="https://github.com/ThatKJ/blastgate-graphhacks-2026">Source</a> · <a href="https://blastgate.vercel.app">Live Demo</a>
    </td>
    <td width="50%" valign="top">
      <strong><a href="https://github.com/ThatKJ/errata">Errata</a></strong><br/>
      <sub>Flags previously sent customer answers invalidated by changed product facts, with memory provenance and human approval — runs fully local.</sub><br/><br/>
      <code>Python</code> <code>Provenance</code> <code>Local-First</code><br/>
      <a href="https://github.com/ThatKJ/errata">Source</a>
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <strong><a href="https://github.com/ThatKJ/VEIL">VEIL</a></strong><br/>
      <sub>Protects patient identities in noisy, multilingual hospital records while preserving clinically relevant context.</sub><br/><br/>
      <code>Python</code> <code>NLP</code> <code>Privacy</code><br/>
      <a href="https://github.com/ThatKJ/VEIL">Source</a>
    </td>
    <td width="50%" valign="top">
      <strong><a href="https://github.com/ThatKJ/FSOC">FSOC Virtual Tracker</a></strong><br/>
      <sub>Virtual camera tracking system for coarse alignment of mobile free-space optical communication terminals (SIH26169).</sub><br/><br/>
      <code>C++</code> <code>Computer Vision</code><br/>
      <a href="https://github.com/ThatKJ/FSOC">Source</a> · <a href="https://fsoc-iota.vercel.app">Live Demo</a>
    </td>
  </tr>
</table>

---

### Core Stack

| Area | Technologies |
|---|---|
| **Languages** | `Python` · `Java` · `C++` · `TypeScript` · `SQL` |
| **ML & Analysis** | `PyTorch` · `NumPy` · `pytest` · `JUnit / Maven` · `OpenVINO` · `AST / Static Analysis` |
| **Systems & Web** | `Git` · `GitHub Actions` · `Docker` · `Linux / macOS` · `React` · `FalkorDB` |

---

### Currently

- Running **Phase 4 cross-architecture robustness evaluation** on gravitational-lensing shifts ([ML4SCI `#731`](https://github.com/ML4SCI/DeepLense-AI-Scientist/issues/731)) — protocol & holdout manifest frozen before training.
- Shipping bug fixes, docs, and peer PR reviews in **Checkstyle** ahead of `14.6.0`.
- Open to **GSoC 2027** & **software / ML engineering internships** — reach me via **[LinkedIn](https://www.linkedin.com/in/kirtan-joshi-cse/)**, **[kirtan120007@gmail.com](mailto:kirtan120007@gmail.com)**, or **[thatkirtan.tech](https://thatkirtan.tech)**.
