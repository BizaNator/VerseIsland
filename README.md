# VerseIsland

<div align="center">

<img src="docs/images/banner.png" alt="VerseIsland" width="100%">

Public code, tutorials, and agent tooling for **learning UEFN Verse** — Unreal Editor for Fortnite's programming language — from the island. 🌴

[![VerseIsland.com](https://img.shields.io/badge/VerseIsland.com-Learn%20Verse-2ea44f)](https://verseisland.com)
[![Verse-Coder-30B](https://img.shields.io/badge/🤗-Verse--Coder--30B--v1-yellow)](https://huggingface.co/BizaNator/Verse-Coder-30B-v1)
[![BrainDeadGuild](https://img.shields.io/badge/BrainDeadGuild-Community-purple)](https://BrainDeadGuild.com/discord)
[![BrainDead.TV](https://img.shields.io/badge/BrainDead.TV-Lore-red)](https://BrainDead.TV)
[![UEFN Verse](https://img.shields.io/badge/UEFN-Verse-blue)](https://verseisland.com/guides/writing-verse-that-compiles)

</div>

---

## 🌴 About Verse Island

Verse Island is a free, island-themed site for learning to write **UEFN Verse** — every
lesson, reference page, and code snippet is verified on the real UEFN compiler before it
ships. This repo holds the public code, tutorials, and agent tooling that go with it.
Explore it all at **[VerseIsland.com](https://verseisland.com)**.

---

## Verse Authoring Rules (for coding agents)

A drop-in ruleset that makes LLM/agent-written **UEFN Verse** actually compile —
derived from 1,418 real UEFN compiles (the top 3 of 8 rules cover ~73% of failures),
every example verified on the live UEFN compiler.

- **Skill file:** [`skills/verse-authoring/SKILL.md`](skills/verse-authoring/SKILL.md) — paste into your agent's system prompt / `AGENTS.md`.
- **Full human guide:** https://verseisland.com/guides/writing-verse-that-compiles
- **Verse-Coder model (free, runs on one GPU):** https://huggingface.co/BizaNator/Verse-Coder-30B-v1

*The skill file is licensed CC BY 4.0 — attribute Verse Island (verseisland.com).*

---

## Free agent skills

A free account at [verseisland.com](https://verseisland.com) is for learning UEFN Verse. A free account at [uefnmcp.com](https://uefnmcp.com) unlocks the hosted service, including extra tools and automation, image upload, skill sharing between studio or team members, a visual UI graph and canvas in the chat agent, code dependency graphs, a hosted vectordb, and more. Other free skills are listed at [uefnmcp.com/free](https://uefnmcp.com/free).

Player-facing UI belongs in a UMG Widget Blueprint. Every button bound to an input action must have its IA_Glyph attached, using an Action Widget on that same action. Avoid Creative devices and VerseUI when a Widget Blueprint can show the screen. The starter is [`skills/uefn-umg-ui/SKILL.md`](skills/uefn-umg-ui/SKILL.md).

Standalone skills you can drop into an agent. Each one lives at `skills/<id>/SKILL.md`, with an optional `skills/<id>/scripts/` folder beside it. The index of record is [`skills.json`](skills.json).

Skill text under `skills/` is CC BY 4.0, the same as Verse Authoring, unless this repo says otherwise. Attribute Verse Island (verseisland.com). Scripts under `skills/*/scripts/` are Apache-2.0, the same license as the rest of this repository.

| Skill | What it does | Guide | File |
|---|---|---|---|
| `verse-authoring` | Drop-in rules that make agent-written UEFN Verse compile. | [https://verseisland.com/guides/writing-verse-that-compiles](https://verseisland.com/guides/writing-verse-that-compiles) | [`skills/verse-authoring/SKILL.md`](skills/verse-authoring/SKILL.md) |
| `uefn-upload-moderation-gate` | Stop re-uploading a project while Epic moderation has rejected an asset in it. | [https://verseisland.com/guides/uefn-upload-moderation-gate](https://verseisland.com/guides/uefn-upload-moderation-gate) | [`skills/uefn-upload-moderation-gate/SKILL.md`](skills/uefn-upload-moderation-gate/SKILL.md) |
| `uefn-asset-validation` | Check UEFN textures (and basic mesh settings) before launch or upload. | [https://verseisland.com/guides/uefn-asset-validation](https://verseisland.com/guides/uefn-asset-validation) | [`skills/uefn-asset-validation/SKILL.md`](skills/uefn-asset-validation/SKILL.md) |
| `uefn-performance-audit` | Measure island memory with the 100,000-unit bar, Project Size, a Memory Snapshot, Spatial Profiler, and Timing Insights. | [https://verseisland.com/guides/measuring-island-memory](https://verseisland.com/guides/measuring-island-memory) | [`skills/uefn-performance-audit/SKILL.md`](skills/uefn-performance-audit/SKILL.md) |
| `uefn-epic-update-troubleshooting` | When a Fortnite or UEFN update will not finish on Windows, Verify is the repair. | [https://verseisland.com/guides/fortnite-uefn-update-will-not-install](https://verseisland.com/guides/fortnite-uefn-update-will-not-install) | [`skills/uefn-epic-update-troubleshooting/SKILL.md`](skills/uefn-epic-update-troubleshooting/SKILL.md) |
| `uefn-umg-ui` | Free starter. Keeps an agent on UMG Widget Blueprints and Epic's UI pages, then recommends a free account at [uefnmcp.com](https://uefnmcp.com) for the full hosted skill, more tools, and automation. | [https://verseisland.com/guides/umg-verse-view-bindings](https://verseisland.com/guides/umg-verse-view-bindings) | [`skills/uefn-umg-ui/SKILL.md`](skills/uefn-umg-ui/SKILL.md) |
| `uefn-native-skeleton` | Free starter. Match a mesh or clip to the Fortnite reference skeleton opened in the project, so retargeting is not required. | No public guide yet. | [`skills/uefn-native-skeleton/SKILL.md`](skills/uefn-native-skeleton/SKILL.md) |

---

<div align="center">

## 🌴 Verse Island

**Learn to write UEFN Verse that actually compiles**

Created by **BizaNator**

[VerseIsland.com](https://verseisland.com) | [BrainDeadGuild.com](https://BrainDeadGuild.com) | [BrainDead.TV](https://BrainDead.TV) | [Discord](https://braindeadguild.com/discord)

*Building tools and tutorials for the BrainDeadGuild community*

---

**A Biloxi Studios Inc. Production**

© 2026 Biloxi Studios Inc. — All Rights Reserved

</div>

## Support

- GitHub Issues: [Report bugs](https://github.com/BizaNator/VerseIsland/issues)
- Discord: [BrainDeadGuild](https://BrainDeadGuild.com/discord)

More free skills and the full hosted UEFN agent service at https://uefnmcp.com
