Your name: xver
Read D:\Prog\jazz2_recon\docs\workers\COMMON.md first.

GOAL: a reusable cross-version analysis pipeline over the Win32 game builds and its first results. Builds (PE):
0.98k `assets/Jazz 2 0.98k/jj2/Jazz2w.exe`, `assets/jazzJR2/JAZZ2.EXE` (1997-10), 1.10o, 1.20, 1.23
(`assets/JJ2NET/Jazz2.exe`), HH98, 1.24 (`assets/JAZZ2SF/Jazz2.exe`), 1.24CH. (Another worker handles the DOS
build and JCS; keep your formats generic so they can be added.)

1. `scripts/funcs.py <exe>` -> `funcs/<build>.json`: robust function inventory with capstone: recursive descent from
   the entry point, call targets, address-taken code pointers found in data (jump tables, function pointer tables,
   vtables), plus gap analysis using inter-function padding; for each function: rva, size, callees, callers, string
   refs, global data refs (absolute operands; for builds without .reloc validate operands against section ranges),
   immediate constants, API imports called, a position-independent hash (opcode bytes with absolute
   addresses/rel32 masked) and an exact hash. Report coverage of .text (bytes in functions / padding / unexplained).
2. `scripts/match.py A B` -> `pairs/<A>__<B>.json`: function correspondence between two builds using independent
   evidence channels, each recorded per pair: exact hash, masked hash, unique string refs, unique constant sets,
   import-call signature, call-graph propagation (callers/callees already paired), order-preserving alignment between
   anchored neighbours (functions keep link order between close versions). Give a confidence class and the list of
   channels that agree; never pair on a single weak channel. Also `data_pairs`: global addresses mapped through
   paired functions' operand positions.
3. Run the chain 0.98k -> 1997-10 -> 1.10o -> 1.20 -> 1.23 -> HH98 -> 1.24 -> 1.24CH and directly 1.23 <-> 1.24.
   Produce `chain.json`: for each function of 1.24 and of 1.23 its lineage back through versions, the first version
   where it appears, and whether its masked code is unchanged / changed between each adjacent pair.
4. Change report `CHANGES.md`: per adjacent pair - functions unchanged, changed, added, removed; sections of .text
   that moved as blocks (object-file order evidence); where the compiler switch (linker 5.10 -> 6.00 between 1.23 and
   HH98) changed code generation for otherwise unchanged functions (examples with disassembly).
5. Unit boundary evidence: blocks of consecutive functions that stay consecutive across all builds, padding style
   between functions, and positions where new functions get inserted: propose `units_<build>.json` (ranges) for 1.23
   and 1.24.
Validate the matcher: report precision on a hand-checked random sample of 40 pairs per adjacent build pair and
include negative controls (pairing a build against an unrelated PE such as `UnInst.exe` must give ~0 confident pairs).
Deliver scripts, JSON, `REPORT.md`, `CHANGES.md`.
