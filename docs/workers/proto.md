Your name: proto
Read D:\Prog\jazz2_recon\docs\workers\COMMON.md first.

GOAL: establish the exact relationship between the two 0.98k prototype builds, `assets/Jazz 2 0.98k/jj2/Jazz2d.exe`
(DOS, MZ+LE under DOS/4GW, Watcom C/C++32 runtime) and `Jazz2w.exe` (Win32 PE, linker 4.20, link time 1997-06-11,
has a .reloc section), identify their toolchains, and build the tooling that lets them serve as evidence for later
builds.

1. LE reader: write `scripts/le.py` (start from `D:\Prog\ke4_recon\tools\le.py`) to load the LE image: objects,
   page map, fixups applied/enumerated, entry point; dump flat object images. PE reader for Jazz2w (relocations give
   every absolute address reference - use them).
2. Toolchain: exact Watcom release for the DOS build (runtime banner says (c) 1988-1995; compare C runtime library
   members from `C:\tools\watcom-10.0`, `-10.0a`, `-10.5`, `-10.6`, `-11.0` `lib386\dos\clib3r.lib`/`clib3s.lib`
   against the image - register vs stack calling convention, which release matches most members exactly; reuse
   `D:\Prog\ke4_recon\tools\omf.py` / `libscan.py`). For Jazz2w: linker 4.20 = Visual C++ 4.2 era; identify the CRT
   (static LIBC? match against whatever MSVC libs exist under C:\tools and state what is missing - VC 4.x is probably
   not installed), compiler idioms, flags class. Identify the Galaxy Music System code region in both (banner
   "GALAXY Music System v3.00b4"), and other library/assembly regions (e.g. hand-written blitters).
3. Same source revision? Compare: build/version strings, the full set of game strings (present in one, absent in
   the other), log strings, level/chunk version constants, tables (sine tables, object/event tables: find them
   byte-identical in both images and list offsets), sizes of obviously shared structures.
4. Function inventory for both (function start RVAs/offsets, sizes, call graph), then a correspondence
   `pairs.json`: DOS function <-> Win function with the evidence class for each pair (unique string xref, unique
   constant set, call-graph propagation from anchored neighbours, table reference). Report how many pairs at each
   confidence and the coverage of game code in each build. Identify platform-specific code on each side (VESA/DPMI/
   IPX vs DirectDraw/WinSock/DirectSound).
5. Order evidence: does the order of matched functions agree between the two images (object file link order /
   compilation-unit boundaries)? Produce a proposed compilation-unit segmentation for the DOS image and for the
   Windows image where order blocks coincide, naming units from the partial-source conventions (`G_*.c`, `E_*.c`,
   `N_*.c`, `M_*.c`) only where evidence supports it (see `assets/partial_source/*.c` for 10 real files: check
   whether functions of e.g. `g_objects.c` `CheckObject, DoObjects, KillObject...` are contiguous and in source order).
Deliver scripts, `functions_dos.json`, `functions_win.json`, `pairs.json`, `units_proposal.json`, `REPORT.md`.
