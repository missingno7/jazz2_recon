Your name: galaxy
Read D:\Prog\jazz2_recon\docs\workers\COMMON.md first.

GOAL: identify the statically linked Galaxy Music System code in every game build so it never has to be
reconstructed, and recover its original symbol names. Reference libraries (proprietary, reference only, do not copy
out): `build/ref/galaxy/ut400_leak/` (v5.00b: GALAXY.H, release GALAXY.LIB, debug GALAXY.LIB with CodeView) and
`build/ref/galaxy/ue1_1997_leak/` (v3.00b4 `Galaxy-S.lib`, COFF, old API). Read `build/ref/galaxy/_SOURCES.txt` and
`build/ref/EXTERNAL.md` section on Galaxy.
1. Write a COFF archive reader + member matcher (relocation-masked whole-section matching, then verify each
   relocation target consistently maps symbol -> one RVA). Sibling scanners: `D:\Prog\cyberstorm_recon\tools\libscan.py`,
   `D:\Prog\ke4_recon\tools\libscan.py`.
2. For each Win32 game build (0.98k `Jazz2w.exe`, `jazzJR2/JAZZ2.EXE`, 1.10o, 1.20, `JJ2NET/Jazz2.exe` 1.23, HH98,
   `JAZZ2SF/Jazz2.exe` 1.24, 1.24CH): the Galaxy version string in the EXE, and matches against both libs:
   `galaxy_map_<build>.json` = member, section, symbol, RVA, size, exact|masked|partial, plus data symbols bound via
   relocations. Report coverage of each lib member and the contiguous RVA range of Galaxy code/data in the EXE.
   Where the EXE's version (e.g. v5.0a in 1.24, something between 3.00b4 and 5.x in 1.23) is not the lib's version,
   quantify partial similarity per function and still transfer names with a confidence class.
3. From the debug lib's CodeView: dump all symbol names, types, source file names, compiler version records
   (S_COMPILE: which compiler/flags built Galaxy), into `galaxy_debug_symbols.json`.
4. The DOS 0.98k build `Jazz2d.exe` (LE, Watcom) contains "GALAXY Music System v3.00b4": locate that region and say
   whether its code is assembly shared with the COFF lib's asm members (byte similarity), register-call variants, etc.
5. Game-side API usage: list game functions that call Galaxy entry points (RVA -> glx function name) per build -
   this names the game's sound module by its imports.
Deliver scripts, the JSON maps, `REPORT.md`.
