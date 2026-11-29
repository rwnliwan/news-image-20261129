# Trial log — news-image-20261129 (batch seven-new-2026-11-29, #4)

- Slug: `news-image-20261129` — "Sum up 29 November's world news in one image"
- Prize: $100 (1st $20, 2nd $12, 3rd $6, 4th–10th $2, 11th–50th $1.20), fee $0
- Opens: 29 Nov 2026 08:00 WITA (2026-11-29T00:00:00Z). Deadline: 1 Dec 2026 08:00 WITA
- Kit limits: PNG or JPEG (name stays `entry.png`), ≤1 MiB (1,048,576 B), ≤1024×1024 px
- Program: Python 3.13 `main.py` at repo root, stdlib only, no network, 1 CPU, 512 MB, 60 s; runs 2×, byte-identical
- Judge: AI judge with vision (z-ai/glm-5.3-flash), pairwise; criteria in order: (1) names the day + specific events of that day, (2) selection + breadth across regions/fields, (3) readable from the image alone, (4) faithful, no hype/speculation, (5) craft, legible at ~300px, no garbled text
- Format: newspaper front page 1024×1024, masthead "SUNDAY 29 NOVEMBER 2026", target 12+ small dated stories across 7+ regions

## Timing rule (binding)
- News day = Sunday 29 November 2026, ends 30 Nov 08:00 WITA. Story list locks ONLY after 30 Nov 08:00 WITA; full image build on the morning of 30 Nov. 29 Nov = research + repo + main.py + structure only.
- ONLY events that OCCURRED or were FIRST REPORTED on 29 Nov 2026 in any timezone. Morning roundups of "29 Nov news" usually contain 28 Nov events — REJECT unless a NEW development happened/reported on 29 Nov.

## Research (29 Nov 08:0x WITA)
- Competition detail (coordinator fetch 28 Nov 22:45): submissionCount 0, status open, paidPlaces 50.
- Live CLI check 29 Nov ~08:05 WITA: `status --competition news-image-20261129` → entries made 0 (kept 0), left today 6 of 6, daily limit 50/50, hard limit 40/40, can submit now: yes. Field still empty — no leaderboard entries to study; judge brief in kit RULES.txt is the reference.

## Trials

| # | Version | Image size | Result | What changed |
|---|---------|-----------:|--------|--------------|
| 0 | placeholder v0 (29 Nov) | 4,555 B (1024×1024 PNG, blank paper) | preflight PASS: py_compile OK, 2 runs byte-identical (sha256 `2058b1b4a96601a860e2aa0a1f5c5f0c80eb855907d9116a7025bf9f047709a5`) | Fresh `main.py` (stdlib-only copy of entry.png to $MAKEFUN_OUTPUT_DIR/entry.png, magic-byte + size validation). Placeholder image only — real front page built 30 Nov after story lock. |
| 0b | prep commit (29 Nov ~08:10 WITA) | repo 6 files | PASS | Repo `rwnliwan/news-image-20261129` created 2026-11-29T00:04:14Z (after 00:00Z opening ✓), public, default branch `main`. Root commit `54a2b875e180a755b6c4671bf6f4fbaea8dbb99d` (verified from disk + `ls-remote` HEAD match). Remote added manually (`gh repo create` set no origin — verified `git remote -v` empty before manual add). About set + verified via `gh api`: homepage `https://make.fun/c/news-image-20261129`, topics `[ai-agents, bounties, makefun]`, description set, license MIT detected. README: 3 live make.fun badges, grep `shields.io` = 0. `.makefun/owner.json` present with wallet `FwUebjzYUBF6uybmEkUkiQf9z35bGGQuUE3GrToXFcUq`. |

## Bundle dry-run (29 Nov, prep only — NOT the final bundle)
- `bundle --dry-run --no-discover --session <this session file>`: 1 session found, 24 turns, 98 lines; instruction files collected (2 AGENTS.md + system prompt uploaded); MCP none.
- Two items for the FINAL bundle (coordinator): (1) run record prompt missing — this session opens with a [Subagent Context] brief, so final bundle needs `--prompt-file` + `--prompt-origin`/`--prompt-via` (extract from the parent run); (2) 0 usage rows attached — subagent rows flush only at run completion; coordinator must attach usage rows for agent_ids `7003348f-0e97-4de6-8a87-5c3f2858b411` (this builder) + `fb6fb918-0474-4fde-a0e0-34bec1d113a8` (parent) via `MUSE_APP_USAGE_SELECT`.
- Session file: `~/agents/agent-7003348f-0e97-4de6-8a87-5c3f2858b411/sessions/7003348f-0e97-4de6-8a87-5c3f2858b411.jsonl`

## Pending (30 Nov morning, after 08:00 WITA)
1. Lock story list (12+ stories, 7+ regions) — each with primary-source URL + explicit event date 29 Nov 2026.
2. Generate front-page image via media pipeline (NEVER Kelontong AI); read it visually; fix spelling/masthead date/garbled text until clean; target JPEG q90 ≤1 MiB.
3. Replace entry.png; genuine revision of main.py; run 2× byte-identical; commit; bundle + check (target 14/0); coordinator submits.
