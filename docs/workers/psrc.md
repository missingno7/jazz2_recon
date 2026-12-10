Your name: psrc
Read D:\Prog\jazz2_recon\docs\workers\COMMON.md first.

GOAL: extract every piece of original semantic information from the leaked partial original source
`assets/partial_source/*.c` (10 files, ~26k lines; licensing unclear - do NOT copy function bodies into your
outputs; names, signatures, types, constants, offsets and short identifying excerpts are fine) and determine which
executable version it corresponds to.

1. Catalogue into `source_catalog.json`:
   - every function defined: file, line, name, return type, parameters, static/global, calling convention notes;
   - every external function called but not defined here (name, argument count/kinds as used, inferred header);
   - every global variable defined and every external global referenced (inferred type from usage);
   - every struct/union type and field referenced (`Tgameobj` etc.): field name, usage-inferred type, and for each
     the set of functions that touch it; every enum/constant family (`s*` states, `o*` object type flags, `a*`
     event/area ids, `m*`, sound ids `sfx*`, animation ids), every macro used (`ASSERT`, fixed-point idioms);
   - every included header and what must have been declared in it (reconstruct the header skeletons as a
     HYPOTHESIS into `headers_hypothesis/*.h`, clearly marked, with names only from evidence);
   - object/event id tables: the big switch/table that maps event ids to init functions/behaviours (`g_aisetup.c`).
   Use a real C parser if available (pycparser after a fake-header preprocessing pass) or a careful hand-written
   scanner; verify counts against `grep`.
2. Version dating: find evidence inside the source (comments, dates, feature flags, `#ifdef` names, object ids that
   exist only from some version, strings) and then compare against the binaries: for each game build (0.98k w/d,
   1997-10-06 `jazzJR2`, 1.10o, 1.20, 1.23 `JJ2NET`, HH98, 1.24 `JAZZ2SF`, 1.24CH) locate several distinctive
   functions from the source in the binary (via unique constants, string literals, call structure) and check
   statement-level agreement (number of calls, constants, branch structure). Output a table: function x build ->
   present / differs (how) / absent. Conclude which build(s) the source snapshot sits between.
3. Structure layouts: for `Tgameobj` and other structs, recover actual field offsets and sizes from a binary by
   pairing source statements with the disassembly of the located function (e.g. `obj->justhit--` in `CheckObject`).
   Deliver `types.json` with offset, size, name, evidence (function, RVA, build) per field; note where layouts
   differ between builds.
4. Bind names: `symbols_<build>.json` for the best-matching build AND for 1.23 (`assets/JJ2NET/Jazz2.exe`) and 1.24
   (`assets/JAZZ2SF/Jazz2.exe`): every function and global from the partial source you can locate, with RVA,
   confidence and the evidence. Check whether the functions of each source file are contiguous and in source order
   in the binary (compilation-unit evidence) and report the unit ranges.
5. Compile check (informational): say what blocks compiling these files with MSVC 5/6 (`C:\tools\msvc5_sp3`,
   `msvc6_rtm`) - i.e. the list of missing declarations. If with your hypothesised headers one small file
   (`g_objects.c`) compiles, compare the object code of 2-3 functions with the binary and report how close it is and
   with which flags (this is the first real toolchain probe on original source; record exact flags and results).
Deliver scripts, the JSON databases, `REPORT.md`.
