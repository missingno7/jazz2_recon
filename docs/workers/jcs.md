Your name: jcs
Read D:\Prog\jazz2_recon\docs\workers\COMMON.md first.

GOAL: assess Jazz Creation Station (JCS) as a reference for the game reconstruction. JCS builds: `assets/Jazz2
V1.10o/Jazz2 o/JCS.exe` (1998-02-04), `assets/Jazz2 1.20/JCS.exe` (1998-04-09), `assets/JJ2NET/JCS.exe` (=
`assets/Jazz2 V.1.25/Jcs.exe`, 1998-08-10), `assets/JAZZ2SF/Jcs.exe` (1999-01-20), `assets/Jazz2 V.1.24CH/Jcs.exe`
(1999-11-12). Game builds of the same dates sit beside them. We are NOT reconstructing JCS.

1. Characterise each JCS: MFC version (static MFC42? strings, `CRuntimeClass` records), RTTI presence, Rich header,
   CRT. Recover all class names (RTTI `.?AV...`, MFC `CRuntimeClass` names, message maps with handler RVAs), document
   template strings, resource names (dialogs, menus), registry keys - genuine recovered names, list them in
   `jcs_classes.json` with RVAs.
2. Identify MFC/CRT library code ranges vs editor-specific code ranges (library ranges need no analysis).
3. Shared code with the game of the same date (e.g. JCS 1.23-era vs `assets/JJ2NET/Jazz2.exe`; JCS TSF vs
   `assets/JAZZ2SF/Jazz2.exe`): function inventory with masked hashes on both sides; find functions identical or
   near-identical in both (zlib inflate/deflate, CRC, level `.j2l` / tileset `.j2t` loaders and savers, chunk
   handling, RLE/sprite code, palette code, event tables, "GRADE" engine utilities). Output `shared.json`: JCS RVA <->
   game RVA, size, similarity, evidence. Also shared DATA: tables and strings present in both (event name tables
   come from `JCS.ini` - parse it: it lists every event id with its name and parameter bit layout; emit
   `events.json` per JCS.ini version, and diff the versions).
4. File-format knowledge recoverable from JCS that the game shares: `.j2l` header and stream layout, `.j2t`, version
   constants, checksum/password handling; give the functions (RVA in JCS and in the game) that implement them.
5. Say concretely what JCS gives us that the game binary does not (names? unoptimised or differently compiled
   variants of shared routines? source-file names?) and rank its usefulness.
Deliver scripts, `jcs_classes.json`, `shared.json`, `events.json`, `REPORT.md`.
