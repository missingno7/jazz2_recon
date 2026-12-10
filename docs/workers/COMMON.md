# Common context for research-phase workers
Project root `D:\Prog\jazz2_recon` (AGENTS.md applies). Read `docs/FINDINGS.md` and `build/pe_triage.json` (per-PE
headers, sections, imports, hashes) first. Originals: `assets/` (read-only). Unpacked installer content, when it
exists: `build/extract/<installer>/` (written only by worker `inv`). Historical toolchains: `C:\tools`
(`C:\tools\CATALOG.md`; MSVC: `msvc5_rtm`, `msvc5_sp2`, `msvc5_sp3`, `msvc5_cc_*`, `msvc5_link_*`, `msvc6_rtm`;
Watcom: `watcom-10.0` .. `watcom-11.0`; DirectX SDKs `dx5sdk`..`dx7sdk`; Ghidra `ghidra_12.1_PUBLIC`; capstone,
objdiff). Sibling matching projects to borrow tooling from (read-only): `D:\Prog\ke4_recon` (Win32 Borland + DOS
Watcom dual oracle; closest methodology), `D:\Prog\blupi_recon`, `D:\Prog\blood2_recon`, `D:\Prog\hercules_recon`,
`D:\Prog\cyberstorm_recon` (MSVC5/6 Win32 targets), `D:\Prog\pop2_recon`, `D:\Prog\pre2_recon`.
Python 3.11 with pefile and capstone (user site). You have no network access unless your brief says so.
Write only in `build/workers/<YOUR NAME>/`. Put scripts in `scripts/`, databases as JSON, and `REPORT.md`.
Tag every claim PROVEN / STRONG / HYPOTHESIS / NEGATIVE with the command or offset that shows it. Work
autonomously to completion; never wait for input; report undecidable choices as blockers.
Final answer: first line `STATUS: done | partial | blocked | failed`, then <= 15 lines.
