## Hi there 👋

I’m an independent backend developer who enjoys building systems and problem solving.

Most of my work revolves around:
- 🤖 Discord application development
- 🖥️ Server management (Linux, deployment, performance tuning)
- 🎮 Game modding
- 🕹️ Building small indie-style games and experimental systems

## Projects

[Field Tracks](./field-tracks) is an offline wildlife-tracking quest. Inspect two signs before rainfall, then use the field guide to identify the animal.

[Marsh Crossing](./marsh-crossing) is a playable Fenrunner migration design study. Choose between a tidal shortcut and a stamina-intensive ridge route across four starting tides.

For mods running inside existing games, start with **Supply Watch** for RimWorld, **Trail Ledger** for Project Zomboid, or **Roads and Reserves** for Crusader Kings III. **Fenrunner Creature Pack** covers the model-to-animation-to-engine workflow, **Mod Workbench** shows Python/SQL/C++ tooling, and **Creature Combat Sandbox** shows gameplay implementation. The projects document current limitations; sample balance/playtest data is fictional.

| Project | Status | What to inspect |
| --- | --- | --- |
| [Habitat Forge](https://github.com/TheRevda/habitat-forge) | Terrain toolkit + offline 3D demo | [Download](https://github.com/TheRevda/habitat-forge/releases/tag/v0.1.0) · [Exports and scale](https://github.com/TheRevda/habitat-forge/blob/main/docs/exports.md) |
| [Supply Watch](https://github.com/TheRevda/rimworld-supply-watch) | Installable RimWorld 1.6 mod | [Download](https://github.com/TheRevda/rimworld-supply-watch/releases/tag/v0.2.0) · [In-game validation](https://github.com/TheRevda/rimworld-supply-watch/blob/main/docs/validation.md) |
| [Trail Ledger](https://github.com/TheRevda/pz-trail-ledger) | Native Project Zomboid 42.22.2 mod | [Download](https://github.com/TheRevda/pz-trail-ledger/releases/tag/v0.1.0) · [Native inventory checks](https://github.com/TheRevda/pz-trail-ledger/blob/main/docs/validation.md) |
| [Roads and Reserves](https://github.com/TheRevda/ck3-roads-and-reserves) | Native CK3 1.21 decision/event mod | [Download](https://github.com/TheRevda/ck3-roads-and-reserves/releases/tag/v0.1.0) · [Native script checks](https://github.com/TheRevda/ck3-roads-and-reserves/blob/main/docs/validation.md) |
| [Fenrunner Creature Pack](https://github.com/TheRevda/fenrunner-creature-pack) | Original content + Windows showcase | [Source/downloads](https://github.com/TheRevda/fenrunner-creature-pack/releases/tag/v0.4.0) · [Import workflow](https://github.com/TheRevda/fenrunner-creature-pack/blob/main/docs/workflow.md) |
| [Creature Combat Sandbox](https://github.com/TheRevda/creature-combat-sandbox) | Playable Windows preview 0.2.0 | [Download](https://github.com/TheRevda/creature-combat-sandbox/releases/tag/v0.2.0) · [Development breakdown](https://github.com/TheRevda/creature-combat-sandbox/blob/main/docs/development.md) |
| [Mod Workbench](https://github.com/TheRevda/mod-workbench) | Working local tool | Validation → SQLite revisions → C++ simulation |
| [Mod Packager](https://github.com/TheRevda/mod-packager) | Working local tool | Dependency checks and repeatable archives |
| [Playtest Ledger](https://github.com/TheRevda/playtest-ledger) | Working local tool | SQL metrics, fictional sample report, and sample-size limits |
| [Spatial Query Lab](https://github.com/TheRevda/spatial-query-lab) | C++ experiment | Reference comparisons and benchmark assumptions |
| [Effect Stack](https://github.com/TheRevda/effect-stack) | C++ experiment | Explicit stacking and expiration contracts |

### [Habitat Forge](https://github.com/TheRevda/habitat-forge)

A **C++17 / Python / SQLite** environment-authoring toolkit with seeded marsh and highland terrain, thermal erosion, habitat placement constraints, and an offline WebGL2 inspector. It exports 16-bit heightmaps, centimeter-scale OBJ meshes, placement JSON, and checksum manifests, while recording build configuration and artifacts in SQLite.

[![Generated terrain in the actual Habitat Forge browser preview](https://raw.githubusercontent.com/TheRevda/habitat-forge/main/docs/images/preview.png)](https://github.com/TheRevda/habitat-forge)

Seven native contracts and eight integration tests run on Windows and Linux. The demo includes two prebuilt terrains and a Windows executable for generating more. Heightmap encoding and geometry are tested; in-engine Unreal Landscape import remains unverified. [Download](https://github.com/TheRevda/habitat-forge/releases/tag/v0.1.0) · [Design notes](https://github.com/TheRevda/habitat-forge/blob/main/docs/design.md)

### [Supply Watch](https://github.com/TheRevda/rimworld-supply-watch)

A **C# / XML RimWorld 1.6 mod** with a native colony dashboard, reserve targets, shortage alerts, stack navigation and stock history saved per map. It integrates with the game's item lists, update loop, UI and Scribe save system without Harmony. English and Brazilian Portuguese text are included.

[![Supply Watch dashboard from an actual reloaded RimWorld colony](https://raw.githubusercontent.com/TheRevda/rimworld-supply-watch/main/docs/images/dashboard.png)](https://github.com/TheRevda/rimworld-supply-watch)

Nineteen in-game integration assertions pass, including a Core-only run without DLC; 17 portable C# assertions and 13 Python checks cover policy and package contracts. Target edits and sampled history also survived a full save/load through the game UI. [Download the mod, Windows demo and Blender source](https://github.com/TheRevda/rimworld-supply-watch/releases/tag/v0.2.0) or [read the design notes](https://github.com/TheRevda/rimworld-supply-watch/blob/main/docs/design.md). This is an independent mod; RimWorld 1.7 support has not been claimed.

Version 0.2.0 adds an **offline Windows reserve-management demo** with editable targets, deliveries, history and JSON save/load. Its medical field case is an original UV-mapped Blender model with custom contour meshes, detailed latches, hinges and a curved handle. Editable `.blend` and self-contained `.glb` exports are included. The demo uses twelve pre-rendered views of that model; it does not render 3D in real time.

[![Actual offline demo with the original field case](https://raw.githubusercontent.com/TheRevda/rimworld-supply-watch/main/docs/images/demo.png)](https://github.com/TheRevda/rimworld-supply-watch/releases/tag/v0.2.0)

### [Trail Ledger](https://github.com/TheRevda/pz-trail-ledger)

A **Lua Project Zomboid Build 42** mod that scans carried supplies and nested bags against reserve targets saved on the survivor. It uses the native game UI and inventory APIs, includes English and Brazilian Portuguese, and leaves inventory unchanged. Ten native assertions passed on 42.22.2, including a target restored after a full quit/reload and items inside a real bag. Five portable test cases include thirteen Lua 5.1 policy assertions. Single-player only; counts mean inventory entries rather than charge or crafting uses.

[![Trail Ledger running inside Project Zomboid](https://raw.githubusercontent.com/TheRevda/pz-trail-ledger/main/docs/images/panel.png)](https://github.com/TheRevda/pz-trail-ledger/releases/tag/v0.1.0)

### [Roads and Reserves](https://github.com/TheRevda/ck3-roads-and-reserves)

A **Crusader Kings III 1.21** decision and event chain with three spending choices, temporary county/character modifiers, a five-year cooldown and English/Spanish localization. The actual decision and event were checked in-game; five native assertions verify costs and applied modifiers, alongside six portable script checks. Validation notes identify the untested delayed follow-up UI and long-campaign limits. It uses installed game artwork by reference and distributes original scripts and text.

[![Roads and Reserves event in Crusader Kings III](https://raw.githubusercontent.com/TheRevda/ck3-roads-and-reserves/main/docs/images/event.png)](https://github.com/TheRevda/ck3-roads-and-reserves/releases/tag/v0.1.0)

### [Fenrunner Creature Pack](https://github.com/TheRevda/fenrunner-creature-pack)

An original **Blender / Unreal** creature project with two distinct models: a 34,712-triangle amphibian and **Mireclaw**, a 25,632-triangle six-legged arthropod with its own 19-bone rig and pincer/death animations. Version 0.3.0 adds planted stance/swing locomotion, webbed digits, softer skin coloration and an actual enemy that patrols, detects, pursues, searches, attacks and can be defeated.

[![Fenrunner amphibian rendered from the editable Blender source](https://raw.githubusercontent.com/TheRevda/fenrunner-creature-pack/main/docs/images/fenrunner-marsh.png)](https://github.com/TheRevda/fenrunner-creature-pack/releases/tag/v0.4.0)

[Watch the new walk/run animations](https://github.com/TheRevda/fenrunner-creature-pack/blob/main/docs/videos/Fenrunner-AnimationReview.mp4) · [Watch the recorded AI encounter](https://github.com/TheRevda/fenrunner-creature-pack/blob/main/docs/videos/Fenrunner-AIEncounter.mp4) · [Inspect Mireclaw's model](https://github.com/TheRevda/fenrunner-creature-pack/blob/main/docs/images/mireclaw.png) · [Download Windows preview and source](https://github.com/TheRevda/fenrunner-creature-pack/releases/tag/v0.4.0)

The encounter video comes from the packaged build at 720p / 30 fps and labels its automated player inputs; the enemy runs its autonomous C++ AI. Fifty-two native assertions and ten portable checks pass. The [validation record](https://github.com/TheRevda/fenrunner-creature-pack/blob/main/docs/validation.md) documents independent FBX contact checks, collision steering and remaining prototype limits.

Version 0.4 adds an **illustrated skill selector**, two active slots, two passive traits, three cosmetic skins with live preview, and a local saved loadout. Skill images are original AI-generated illustrations with prompts and provenance included. Actual UI checks verified selection, cancel and restoring the build after restarting the game.

[![Actual packaged illustrated loadout screen and Slate Rain skin preview](https://raw.githubusercontent.com/TheRevda/fenrunner-creature-pack/main/docs/images/nest-adaptations.png)](https://github.com/TheRevda/fenrunner-creature-pack/releases/tag/v0.4.0)

### [Creature Combat Sandbox](https://github.com/TheRevda/creature-combat-sandbox)

An **Unreal Engine 5.7 C++** encounter prototype with stamina, two abilities, a telegraphed enemy attack, and an extraction objective. Version 0.2.0 adds cover-aware attacks, contact-based lunges and collision-aware routes around pillars. Twenty-four packaged integration assertions pass; portable resource and pathfinding tests run on Windows and Linux in CI. A complete encounter through extraction has been checked with user-assisted movement. Gameplay captures, implementation notes and remaining limits are included.

[![Actual packaged encounter showing the attack warning](https://raw.githubusercontent.com/TheRevda/creature-combat-sandbox/main/docs/images/arena.png)](https://github.com/TheRevda/creature-combat-sandbox/releases/tag/v0.2.0)

[Download the Windows preview](https://github.com/TheRevda/creature-combat-sandbox/releases/tag/v0.2.0) · [See the animated gameplay capture](https://github.com/TheRevda/creature-combat-sandbox#creature-combat-sandbox)

### [Mod Workbench](https://github.com/TheRevda/mod-workbench)

A small set of game-development tools built with **Python, SQL and C++**. It checks creature data before import, keeps balance releases in SQLite, and simulates how stamina changes damage over a combat window.

The repository includes sample data, a runnable demo, tests, and notes about the decisions and tradeoffs. It is an independent tool; it does not depend on a private game SDK.

- [Run the demo](https://github.com/TheRevda/mod-workbench#try-the-python-and-sql-parts)
- [Read the design notes](https://github.com/TheRevda/mod-workbench/blob/main/docs/design.md)
- [See the checks](https://github.com/TheRevda/mod-workbench/actions)

### [Mod Packager](https://github.com/TheRevda/mod-packager)

A **Python** release tool for small mod asset sets. It catches missing files and broken dependencies, checks JSON and audio data, and builds repeatable ZIP archives with a verifiable file index. The tests cover things like altered archives, path traversal and names that collide on Windows.

### [Spatial Query Lab](https://github.com/TheRevda/spatial-query-lab)

A **C++17** spatial hash grid for finding nearby entities. It supports moving and removing entities, checks its answers against a simple reference scan, and includes a benchmark with the workload and limitations documented. This is an engine-independent experiment aimed at the kinds of queries used by game AI and proximity systems.

### [Playtest Ledger](https://github.com/TheRevda/playtest-ledger)

A **Python and SQL** tool for reviewing playtest encounters by build, map and creature. It imports complete session snapshots, avoids double-counting repeat imports, and produces build comparisons and local HTML reports. The example data is fictional, with sample sizes and metric assumptions shown alongside the results.

### [Effect Stack](https://github.com/TheRevda/effect-stack)

A small **C++17** gameplay-modifier library for temporary buffs and debuffs. It defines refresh, capped stacking and replacement rules, keeps base stats unchanged, and uses explicit simulation time for expiration. A CSV demo and contract tests make the behavior easy to inspect.

## 🌐 Socials:
[![Discord](https://img.shields.io/badge/Discord-%237289DA.svg?logo=discord&logoColor=white)](https://discord.gg/dCEZDQUE2R) [![Instagram](https://img.shields.io/badge/Instagram-%23E4405F.svg?logo=Instagram&logoColor=white)](https://instagram.com/piettromraimo) 

# 💻 Tech Stack:
![Lua](https://img.shields.io/badge/lua-%232C2D72.svg?style=for-the-badge&logo=lua&logoColor=white) ![PHP](https://img.shields.io/badge/php-%23777BB4.svg?style=for-the-badge&logo=php&logoColor=white) ![Python](https://img.shields.io/badge/python-3670A0?style=for-the-badge&logo=python&logoColor=ffdd54) ![JavaScript](https://img.shields.io/badge/javascript-%23323330.svg?style=for-the-badge&logo=javascript&logoColor=%23F7DF1E) ![HTML5](https://img.shields.io/badge/html5-%23E34F26.svg?style=for-the-badge&logo=html5&logoColor=white) ![PowerShell](https://img.shields.io/badge/PowerShell-%235391FE.svg?style=for-the-badge&logo=powershell&logoColor=white) ![TypeScript](https://img.shields.io/badge/typescript-%23007ACC.svg?style=for-the-badge&logo=typescript&logoColor=white) ![C#](https://img.shields.io/badge/c%23-%23239120.svg?style=for-the-badge&logo=csharp&logoColor=white) ![Cloudflare](https://img.shields.io/badge/Cloudflare-F38020?style=for-the-badge&logo=Cloudflare&logoColor=white) ![DigitalOcean](https://img.shields.io/badge/DigitalOcean-%230167ff.svg?style=for-the-badge&logo=digitalOcean&logoColor=white) ![Render](https://img.shields.io/badge/Render-%46E3B7.svg?style=for-the-badge&logo=render&logoColor=white) ![NodeJS](https://img.shields.io/badge/node.js-6DA55F?style=for-the-badge&logo=node.js&logoColor=white) ![Express.js](https://img.shields.io/badge/express.js-%23404d59.svg?style=for-the-badge&logo=express&logoColor=%2361DAFB) ![FastAPI](https://img.shields.io/badge/FastAPI-005571?style=for-the-badge&logo=fastapi) ![Nginx](https://img.shields.io/badge/nginx-%23009639.svg?style=for-the-badge&logo=nginx&logoColor=white) ![MongoDB](https://img.shields.io/badge/MongoDB-%234ea94b.svg?style=for-the-badge&logo=mongodb&logoColor=white) ![MySQL](https://img.shields.io/badge/mysql-4479A1.svg?style=for-the-badge&logo=mysql&logoColor=white) ![Redis](https://img.shields.io/badge/redis-%23DD0031.svg?style=for-the-badge&logo=redis&logoColor=white) ![Adobe Illustrator](https://img.shields.io/badge/adobe%20illustrator-%23FF9A00.svg?style=for-the-badge&logo=adobe%20illustrator&logoColor=white) ![Adobe Lightroom](https://img.shields.io/badge/Adobe%20Lightroom-31A8FF.svg?style=for-the-badge&logo=Adobe%20Lightroom&logoColor=white) ![Adobe InDesign](https://img.shields.io/badge/Adobe%20InDesign-49021F?style=for-the-badge&logo=adobeindesign&logoColor=FF3366) ![Adobe Photoshop](https://img.shields.io/badge/adobe%20photoshop-%2331A8FF.svg?style=for-the-badge&logo=adobe%20photoshop&logoColor=white) ![Adobe After Effects](https://img.shields.io/badge/Adobe%20After%20Effects-9999FF.svg?style=for-the-badge&logo=Adobe%20After%20Effects&logoColor=white) ![Adobe Premiere Pro](https://img.shields.io/badge/Adobe%20Premiere%20Pro-9999FF.svg?style=for-the-badge&logo=Adobe%20Premiere%20Pro&logoColor=white) ![Jest](https://img.shields.io/badge/-jest-%23C21325?style=for-the-badge&logo=jest&logoColor=white) ![Docker](https://img.shields.io/badge/docker-%230db7ed.svg?style=for-the-badge&logo=docker&logoColor=white) ![Postman](https://img.shields.io/badge/Postman-FF6C37?style=for-the-badge&logo=postman&logoColor=white) ![Grafana](https://img.shields.io/badge/grafana-%23F46800.svg?style=for-the-badge&logo=grafana&logoColor=white) ![Prometheus](https://img.shields.io/badge/Prometheus-E6522C?style=for-the-badge&logo=Prometheus&logoColor=white) ![Notion](https://img.shields.io/badge/Notion-%23000000.svg?style=for-the-badge&logo=notion&logoColor=white)

<!-- Proudly created with GPRM ( https://gprm.itsvg.in ) -->
