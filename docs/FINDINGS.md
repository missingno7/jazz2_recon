# Findings (integrator-maintained; evidence-tagged)

## Corpus at a glance (PROVEN, `python -I tools/survey/pe_triage.py assets`, 2026-12-10)
| path under assets/ | format | link time (UTC) | linker | notes |
|---|---|---|---|---|
| `Jazz 2 0.98k/jj2/Jazz2d.exe` | MZ+LE (DOS/4GW) | - | Watcom C/C++32 runtime (c) 1988-1995 | prototype, DOS; Galaxy v3.00b4 string; log says GRADE build |
| `Jazz 2 0.98k/jj2/Jazz2w.exe` | PE | 1997-06-11 | 4.20, has .reloc/.idata, no Rich | prototype, Windows; log "GRADE (Build 97-142W) ... 0.98k Beta" |
| `jazzJR2/JAZZ2.EXE` | PE | 1997-10-06 | 5.02, no Rich | pre-release/OEM? version to be determined |
| `Jazz2 V1.10o/Jazz2 o/Jazz2.exe` | PE | 1998-02-09 | 5.10 Rich | 1.10o (dir name) |
| `Jazz2 1.20/Jazz2.exe` | PE | 1998-04-09 | 5.10 Rich | 1.20 (dir name) |
| `Jazz2 V.1.25/Jazz2.exe`, `JJ2NET/Jazz2.exe` | PE | 1998-08-11 | 5.10 Rich | same code sections (.text 0xc39fc), differ in .rsrc/size: at least one is modified (ips patches present) |
| `Jazz2HH98/Jazz2.exe` | PE | 1998-11-05 | 6.00 Rich | Holiday Hare 98 |
| `JAZZ2SF/Jazz2.exe` | PE | 1999-06-18 | 6.00 Rich | The Secret Files; log "GRADE (Build 98-194W) ... version 1.24" |
| `Jazz2 V.1.24CH/Jazz2.exe` | PE | 1999-11-23 | 6.00 Rich | Christmas Chronicles |
| JCS: 1.10o 1998-02-04, 1.20 1998-04-09, 1.23-era 1998-08-10 (linker 5.10); TSF 1999-01-20, CH 1999-11-12 (6.00) | PE, MFC-style imports (oledlg, winspool) | | | |
| Installers: `Jazz2 V1.00h SETUP/SETUP/SETUP.EXE`, `other/Setup (1).exe`, `other/Jazz2dem.exe`, `other/tsfdemo.exe`, `Jazz 2 0.98k/Jazz2 Setup/install.dat`, `jazz2_macos/*.dmg` | stub + overlay | | | not yet unpacked; pristine originals expected inside |

- PROVEN: no PE in the corpus has a debug directory or a COFF symbol table (pe_triage: `debug=[]`, `nsym=0`).
- PROVEN: partial source = 10 C files (`G_*.c`, ~26.4k lines: object AI, bullets, collision, hit, boxes, objects),
  including headers by name (`G_Objects.h`, `Globals.h`, `Grade.h`, `N_Main.h`, `E_*.h`, `M_SaveLoad.h` ...) that are
  NOT present. File prefix convention: `G_` game, `E_` engine, `N_` net, `M_` menu.
- The engine calls itself **GRADE**; sound is **Galaxy Music System** (v3.00b4 in 0.98k DOS, v5.0a in 1.24).

## External references (web research agent, 2026-12-10; full report build/ref/EXTERNAL.md)
- STRONG: the partial source is the public "dollop of sauce.zip" leak (jj2.plus, announced 2020-09-29), said to be
  "for 1.22 or 1.23"; no headers are public; an 11th fragment `labrat.c` exists (github awildergoose/jazz2, not fetched).
- PROVEN (files in build/ref/galaxy, URLs+SHA-256 in `_SOURCES.txt`; proprietary, reference only, not in Git):
  Galaxy Music System v5.00b `GALAXY.H` + release `GALAXY.LIB` + DEBUG `GALAXY.LIB` with CodeView `.debug$S/$T`
  (source layout `C:\Dev\Galaxy\Galaxy.c`, `Loaders.c`, `Glx-*.c`, asm objects); v3.00b4 `Galaxy-S.lib` (COFF, 184
  publics, old API `glxInitSound`...). To do: match members against each game build (worker `galaxy`).
- Jazz2 Resurrection (GPL-3), Project Carrot (MIT), OpenJazz: independent reimplementations - semantics/formats only.
- Mustafa1177 Ghidra project: ~60-70 invented names, targets a THIRD 1.24 build (PE time 1999-02-22, sha256
  d2ed97cb...abd7e4) that we do not have locally. JJ2+ is closed source and patches full 1.23 and 1.24 only.
- Versions per community: 1.23 = last patch of the base game; 1.24 = The Secret Files; CC = 1.24-based; "1.25" is
  an unofficial fan patch; "JJ2NET" undocumented. HYPOTHESIS until the inventory worker confirms from bytes.
- NEGATIVE: no public debug/symbol build of the Windows game found (web + GitHub search; not proof of absence).
- NOTE: tcrf.net/Jazz_Jackrabbit_2 served text addressed to automated agents (prompt injection); ignored, not used.
