<div align="center">

<a href="https://github.com/Daronely"><img src="./assets/banner.svg" width="100%" alt="iTz-AmiR — Daronely. Software developer and independent builder. Backend, systems, Linux, open source. Building in public at jx3.ir" /></a>

<br/>

<img src="https://readme-typing-svg.herokuapp.com?font=JetBrains+Mono&size=17&pause=1400&color=F59E0B&background=00000000&center=true&vCenter=true&width=740&lines=I+hunt+real+bugs+and+ship+reviewed+fixes+upstream;40%2B+pull+requests+merged+into+AWS%2C+Hiddify%2C+RocketMQ+%26+more;building+the+Jarvix+ecosystem+%E2%86%92+jx3.ir" alt="typing" width="740" />

<br/>

<a href="https://github.com/Daronely"><img src="./assets/btn-github.svg" height="48" alt="GitHub — Daronely" /></a>&nbsp;
<a href="https://jx3.ir"><img src="./assets/btn-website.svg" height="48" alt="Website — jx3.ir" /></a>&nbsp;
<a href="mailto:daronely.dev@gmail.com"><img src="./assets/btn-email.svg" height="48" alt="E-mail — daronely.dev@gmail.com" /></a>&nbsp;
<a href="https://instagram.com/daronelydev"><img src="./assets/btn-instagram.svg" height="48" alt="Instagram — daronelydev" /></a>

</div>

<br/>

<a href="https://jx3.ir"><img src="./assets/bounty.svg" width="100%" alt="Status — building the Jarvix ecosystem on jx3.ir. Open for collaboration. Contact: daronely.dev@gmail.com" /></a>

<br/>

> **iTz-AmiR** — software developer & independent builder from Iran. I live somewhere between a Linux terminal, a backend codebase and other people's issue trackers: I build my own products (the [Jarvix ecosystem](https://jx3.ir)) **and** ship reviewed fixes upstream — including two merged pull requests inside **AWS**'s own repositories.
>
> *ساخته‌شده در ایران، مرج‌شده در آمازون.* — built in Iran, merged at Amazon.

<br/>

<img src="./assets/title-merged.svg" width="100%" alt="Section — Merged upstream" />

<div align="center">
  <img src="./assets/merged-stats.svg" width="100%" alt="Merged stats — 43 pull requests merged upstream into 27 open-source projects during one 4-day sprint, with 25 more currently in review" />
</div>

### 🛰️ Landed in the giants

| Upstream | What landed |
| --- | --- |
| [![AWS](https://img.shields.io/badge/AWS-jsii--compiler-FF9900?style=flat-square&logo=amazonwebservices&logoColor=white)](https://github.com/aws/jsii-compiler) | **2 merged PRs** in the compiler that powers **AWS CDK** — [#3451](https://github.com/aws/jsii-compiler/pull/3451) makes an unresolvable `implements` type fail as a proper **JSII3004** diagnostic instead of an internal `JSII9997` crash, and [#3454](https://github.com/aws/jsii-compiler/pull/3454) fixes JSDoc parsing when a lone `@` starts no tag. Both were flagged for backport to the **v5.9 maintenance branch**. |
| [![Hiddify](https://img.shields.io/badge/Hiddify-hiddify--app-2AA889?style=flat-square&logo=flutter&logoColor=white)](https://github.com/hiddify/hiddify-app) | [#2814](https://github.com/hiddify/hiddify-app/pull/2814) — Settings kill-switch row: icon & text realignment (Flutter) in the **34.9k★** multi-platform proxy client used by millions. |
| [![RocketMQ](https://img.shields.io/badge/Apache_RocketMQ-rocketmq--rust-DE5627?style=flat-square&logo=rust&logoColor=white)](https://github.com/mxsm/rocketmq-rust) | [#13901](https://github.com/mxsm/rocketmq-rust/pull/13901) — documented the full `ROCKETMQ_HOME` resolution order in the controller config of the **1.5k★** Rust rewrite of Apache RocketMQ. |
| [![Stellar](https://img.shields.io/badge/Stellar-agent--wallet-7B2FF7?style=flat-square&logo=stellar&logoColor=white)](https://github.com/Soneso/stellar-agent-wallet) | [#1055](https://github.com/Soneso/stellar-agent-wallet/pull/1055) — **security hardening**: SEP-10 / SEP-45 challenge answers capped at 64 KiB, so a hostile server can no longer grow client memory without bound. |
| [![Matrix](https://img.shields.io/badge/Matrix-matrixpy-0DBD8B?style=flat-square&logo=matrix&logoColor=white)](https://github.com/Code-Society-Lab/matrixpy) | [#147](https://github.com/Code-Society-Lab/matrixpy/pull/147) — shipped `Room.set_name()` and `Room.set_topic()` for the Python Matrix client, with tests on every path. |

**In review right now — 25 more open PRs**, including [PrivateBin](https://github.com/PrivateBin/PrivateBin/pull/2169), [NetBird](https://github.com/netbirdio/ansible-netbird/pull/137), [UNICEF adt-studio](https://github.com/unicef/adt-studio/pull/1320), [icalendar](https://github.com/PyCalendar/icalendar/pull/2237) and [crucible](https://github.com/benelabs/crucible/pull/1511).

<details>
<summary><b>📋 All 43 merged pull requests — the full receipts</b></summary>

<br/>

<!-- jar-honors:start -->
## 🏆 Merged upstream

**43 pull requests merged** into **27 open-source projects** by [@Daronely](https://github.com/Daronely) — every one of them a real bug fix or a small, reviewed feature.

| Project | Pull request | Merged |
| --- | --- | --- |
| `Podiom/Podiom` | [test(config): cover profileNodeEqual's reject paths](https://github.com/Podiom/Podiom/pull/465) | 2026-12-09 |
| `wheelgap/wheelgap` | [docs(agents): a GitHub Copilot coding agent section](https://github.com/wheelgap/wheelgap/pull/1002) | 2026-12-08 |
| `vshulcz/deja-vu` | [fix(delete): refuse a blank --sessions-from value like forget does (#6397)](https://github.com/vshulcz/deja-vu/pull/6412) | 2026-12-08 |
| `mxsm/rocketmq-rust` | [[ISSUE #13880] Document the RocketMQ home lookup order in ControllerConfig](https://github.com/mxsm/rocketmq-rust/pull/13901) | 2026-12-08 |
| `vshulcz/deja-vu` | [fix(completion): offer --json and --seed on bare deja bench (#6400)](https://github.com/vshulcz/deja-vu/pull/6408) | 2026-12-08 |
| `vshulcz/deja-vu` | [fix(cli): name a mistyped repo subcommand as a subcommand (#6395)](https://github.com/vshulcz/deja-vu/pull/6407) | 2026-12-08 |
| `rcgiri-physics/physverify` | [feat(pvbench): add a missing-length seeded bug to the pendulum mass matrix](https://github.com/rcgiri-physics/physverify/pull/205) | 2026-12-08 |
| `rcgiri-physics/physverify` | [Benchmark: an insulated-wall seeded bug for the 1D heat solver (#159)](https://github.com/rcgiri-physics/physverify/pull/204) | 2026-12-08 |
| `rcgiri-physics/physverify` | [feat(pvbench): add missing pressure term in momentum flux seeded bug to Sod](https://github.com/rcgiri-physics/physverify/pull/202) | 2026-12-08 |
| `vshulcz/deja-vu` | [fix(completion): scope deja sync completions to each sub-action (#6402)](https://github.com/vshulcz/deja-vu/pull/6410) | 2026-12-08 |
| `vshulcz/deja-vu` | [fix(completion): complete a file path after deja stats --html and --card (#6401)](https://github.com/vshulcz/deja-vu/pull/6409) | 2026-12-08 |
| `vshulcz/deja-vu` | [fix(cli): name a mistyped rules subcommand as a subcommand (#6394)](https://github.com/vshulcz/deja-vu/pull/6406) | 2026-12-08 |
| `baipix/baipix` | [Add npm run verify: every CI check except E2E, in one command](https://github.com/baipix/baipix/pull/961) | 2026-12-08 |
| `baipix/baipix` | [Autosave: one workspace save at a time](https://github.com/baipix/baipix/pull/960) | 2026-12-08 |
| `aws/jsii-compiler` | [fix(docs): keep a lone @ that starts no tag in the text](https://github.com/aws/jsii-compiler/pull/3454) | 2026-12-08 |
| `loophalt/loophalt` | [fix(html): escape control characters in finding snippets, as JUnit already does](https://github.com/loophalt/loophalt/pull/804) | 2026-12-08 |
| `farena-ai/noetrel` | [Keep gallery card columns wide enough for two long tags](https://github.com/farena-ai/noetrel/pull/30) | 2026-12-08 |
| `aws/jsii-compiler` | [fix: report an unresolved implements type as JSII3004 instead of JSII9997](https://github.com/aws/jsii-compiler/pull/3451) | 2026-12-08 |
| `Under-Research-Labs/SNAGLINE` | [fix(security_audit): detect audit log tail truncation via a manifest witness (#780)](https://github.com/Under-Research-Labs/SNAGLINE/pull/961) | 2026-12-08 |
| `Code-Society-Lab/matrixpy` | [feat(room): add set_name and set_topic](https://github.com/Code-Society-Lab/matrixpy/pull/147) | 2026-12-08 |
| `NikKurkov/sitewatcher` | [fix: parse TLS notAfter independently of the host locale](https://github.com/NikKurkov/sitewatcher/pull/41) | 2026-12-07 |
| `wheelgap/wheelgap` | [--dockerfile-inputs: refuse old-setuptools and plugin requires for pip install . (#988)](https://github.com/wheelgap/wheelgap/pull/993) | 2026-12-07 |
| `NycolazSec/tcpcat` | [feat(ai): add Japanese (ja) translation](https://github.com/NycolazSec/tcpcat/pull/162) | 2026-12-07 |
| `wheelgap/wheelgap` | [#958: narrow a PyTorch index line's unknown rows to the names the index serves](https://github.com/wheelgap/wheelgap/pull/990) | 2026-12-07 |
| `canblmz1/prefix-safe-json` | [docs: document four stream diagnostics as a first contribution](https://github.com/canblmz1/prefix-safe-json/pull/171) | 2026-12-07 |
| `rcgiri-physics/physverify` | [Reference: viscous Burgers travelling wave (#185)](https://github.com/rcgiri-physics/physverify/pull/199) | 2026-12-07 |
| `wheelgap/tracker` | [Python 3.15 page: link each waiting package's upstream 3.15 issue](https://github.com/wheelgap/tracker/pull/337) | 2026-12-07 |
| `wheelgap/wheelgap` | [Read exclude-newer timestamps the way uv reads them](https://github.com/wheelgap/wheelgap/pull/980) | 2026-12-07 |
| `VirusHacks/parkinson-disease` | [fix(inference): resolve the LLM config in main(), not at import time](https://github.com/VirusHacks/parkinson-disease/pull/296) | 2026-12-07 |
| `hiddify/hiddify-app` | [fix(settings): align the kill switch icon and text with the other rows](https://github.com/hiddify/hiddify-app/pull/2814) | 2026-12-07 |
| `brekkylab/backlot` | [hubspot: reads asked for associations carry an ids-and-types member](https://github.com/brekkylab/backlot/pull/1780) | 2026-12-07 |
| `nikhilb2/simple-invoicing-free-gst-billing-software` | [fix(frontend): start the ledger Create invoice window at the customer's last place of supply (#1524)](https://github.com/nikhilb2/simple-invoicing-free-gst-billing-software/pull/1529) | 2026-12-07 |
| `nikhilb2/simple-invoicing-free-gst-billing-software` | [fix(frontend): refuse an all-zero HSN/SAC code at the field, not after saving (#1525)](https://github.com/nikhilb2/simple-invoicing-free-gst-billing-software/pull/1526) | 2026-12-07 |
| `shuxiachai/academic-commercialization-agent` | [Make the New analysis shortcut close an open phone menu (#652)](https://github.com/shuxiachai/academic-commercialization-agent/pull/809) | 2026-12-07 |
| `omen-mali/RPI4-Wi-Fi-Spectrum-Analyzer` | [Fix the pedantic variadic-macro and unused DFS table warnings](https://github.com/omen-mali/RPI4-Wi-Fi-Spectrum-Analyzer/pull/24) | 2026-12-07 |
| `Soneso/stellar-agent-wallet` | [Cap SEP-10 and SEP-45 answers at 64 KiB](https://github.com/Soneso/stellar-agent-wallet/pull/1055) | 2026-12-06 |
| `karemdm/continuous-learning` | [Import boxes: read a YOLO-seg polygon as the box around it, and stop the dead end (#825)](https://github.com/karemdm/continuous-learning/pull/840) | 2026-12-06 |
| `karemdm/continuous-learning` | [Export: also export the boxes kept to measure (#692)](https://github.com/karemdm/continuous-learning/pull/839) | 2026-12-06 |
| `monchorox/mcp-trace` | [feat(replay): add --timeout &lt;ms&gt; flag](https://github.com/monchorox/mcp-trace/pull/5) | 2026-12-06 |
| `reillywalter/win-dev-doctor` | [feat(check): add bottom (btm) availability check (#260)](https://github.com/reillywalter/win-dev-doctor/pull/269) | 2026-12-06 |
| `reillywalter/win-dev-doctor` | [feat(check): add xh availability check (#262)](https://github.com/reillywalter/win-dev-doctor/pull/268) | 2026-12-06 |
| `mrinaalr/CaseLinker` | [Read sentencing stats assertions on one connection](https://github.com/mrinaalr/CaseLinker/pull/151) | 2026-12-06 |
| `Rateur/sumi` | [fix: the volume's percentage follows the island's language](https://github.com/Rateur/sumi/pull/131) | 2026-12-06 |

<sub>Generated by [jar-bug-hunter](https://github.com/Daronely/jar-bug-hunter).</sub>
<!-- jar-honors:end -->

</details>

<br/>

<img src="./assets/title-projects.svg" width="100%" alt="Section — Projects" />

<p align="center">
  <a href="https://github.com/Daronely/metora-tempmail"><img src="./assets/project-01.svg" width="49%" alt="Metora TempMail — disposable email service with real send and receive, attachments and auto-reset. Persian-first UI, runs on plain cPanel hosting. 53 stars" /></a>
  <a href="https://github.com/Daronely/JarBrowser"><img src="./assets/project-02.svg" width="49%" alt="JarBrowser — one exe, one browser. Rust launcher that clones itself into isolated browsers with their own cookies, sessions and passwords. 8 stars" /></a>
</p>

<p align="center">
  <a href="https://github.com/Daronely/JarOS"><img src="./assets/project-03.svg" width="49%" alt="JarOS — a tiny x86-64 operating system in an open jar. Custom UEFI and BIOS bootloader, bare-metal kernel, live shell. No GRUB, no Linux" /></a>
  <a href="https://github.com/Daronely/linuxora-ultimate-edition"><img src="./assets/project-04.svg" width="49%" alt="Linuxora Ultimate Edition — Linux command encyclopedia. 212 commands, 377 real examples, 21 concept guides. Zero dependencies" /></a>
</p>

<p align="center">
  <a href="https://github.com/Daronely/resux"><img src="./assets/project-05.svg" width="49%" alt="Resux — free Persian and English resume builder with vector PDF export, online portfolio and ATS-friendly templates" /></a>
  <a href="https://github.com/Daronely/Mpin"><img src="./assets/project-06.svg" width="49%" alt="Mpin — interactive community mapping and polling platform. Ask the world, watch it appear. PHP, MySQL, Leaflet" /></a>
</p>

<br/>

<img src="./assets/title-stack.svg" width="100%" alt="Section — Stack" />

<p align="center">
  <img src="./assets/radar.svg" width="100%" alt="Stack radar — core: Python, PHP, Django, Flask, Laravel, C, MySQL, SQLite, Bash, Linux. Exploring: Rust, Go, OSDev" />
</p>

<p align="center">
  <img src="https://skillicons.dev/icons?i=python,php,js,ts,c,html,css" alt="Python, PHP, JavaScript, TypeScript, C, HTML, CSS" />
  <br/>
  <img src="https://skillicons.dev/icons?i=django,flask,laravel,dotnet,bootstrap" alt="Django, Flask, Laravel, .NET, Bootstrap" />
  <br/>
  <img src="https://skillicons.dev/icons?i=linux,bash,apache,mysql,sqlite" alt="Linux, Bash, Apache, MySQL, SQLite" />
  <br/>
  <img src="https://skillicons.dev/icons?i=git,github,gitlab,vscode,visualstudio" alt="Git, GitHub, GitLab, VS Code, Visual Studio" />
  <br/>
  <img src="https://skillicons.dev/icons?i=rust,go" alt="Currently exploring: Rust and Go" />
</p>

<br/>

<img src="./assets/title-signal.svg" width="100%" alt="Section — Signal" />

<p align="center">
  <img src="./assets/signal.svg" width="100%" alt="Live signal — 448 contributions in the last 365 days, current streak 9 days, longest streak 9 days, busiest day 133 contributions on Dec 7, 2026" />
</p>

<p align="center">
  <img src="https://github-readme-stats.vercel.app/api?username=Daronely&show_icons=true&hide_border=true&count_private=true&include_all_commits=true&bg_color=0D1117&title_color=F59E0B&text_color=E6EDF3&icon_color=F59E0B&border_color=30363D" width="49%" alt="GitHub stats" />
  <img src="https://github-readme-stats.vercel.app/api/top-langs/?username=Daronely&layout=compact&hide_border=true&langs_count=8&bg_color=0D1117&title_color=F59E0B&text_color=E6EDF3&icon_color=F59E0B&border_color=30363D" width="49%" alt="Top languages" />
</p>

<p align="center">
  <img src="https://streak-stats.demolab.com?user=Daronely&hide_border=true&background=0D1117&border=30363D&stroke=30363D&ring=F59E0B&fire=F59E0B&currStreakNum=E6EDF3&sideNums=8B949E&currStreakLabel=F59E0B&sideLabels=8B949E&dates=8B949E" width="68%" alt="Streak stats" />
</p>

<p align="center">
  <img src="https://github-readme-activity-graph.vercel.app/graph?username=Daronely&bg_color=0D1117&color=8B949E&line=F59E0B&point=FDE68A&area_color=F59E0B&area=true&title_color=E6EDF3&hide_border=true&custom_title=Contribution+Activity" width="100%" alt="Contribution activity graph" />
</p>

<p align="center">
  <img src="./assets/snake.svg" width="100%" alt="A honey-coloured snake sweeping the whole contribution year and eating every dot — animated, jar theme" />
</p>

<br/>

<div align="center">

<img src="https://komarev.com/iphp?username=Daronely&label=PROFILE+VIEWS&color=F59E0B&style=for-the-badge" alt="Profile views" />

</div>

<br/>

<img src="./assets/footer.svg" width="100%" alt="Stay curious, build in public. See you in the commit history" />

<!-- assets/signal.svg is regenerated by tools/build_assets.py · assets/snake.svg by tools/build_snake.py -->
