Your name: tcwin
Read D:\Prog\jazz2_recon\docs\workers\COMMON.md first.

GOAL: identify the exact original compiler, linker, runtime library and flags of the retail Windows game builds,
with reproducible probes, concentrating on the two candidate matching targets:
`assets/JJ2NET/Jazz2.exe` / `assets/Jazz2 V.1.25/Jazz2.exe` (link time 1998-08-11, linker 5.10; "1.23") and
`assets/JAZZ2SF/Jazz2.exe` (1999-06-18, linker 6.00; "1.24 The Secret Files"); then, more briefly, 1.24CH, HH98,
1.20, 1.10o and `jazzJR2/JAZZ2.EXE` (1997-10-06, linker 5.02).

1. Rich header: decode every (prodid, build, count) record for each build; map to tool releases (VC5 RTM/SP1-3, VC6
   RTM/SP1-5, MASM, imports libs). Compare with the cl/link/lib binaries under `C:\tools\msvc5_*` and `msvc6_rtm`
   (read their version resources). State which installed toolchain, if any, has exactly the needed builds, and what
   is missing (e.g. VC6 SP3 if the Rich build number says 8447 etc.).
2. CRT identification: the game links the static CRT (no msvcrt import). Extract members of `LIBC.LIB` / `LIBCMT.LIB`
   (and `LIBCP`, `OLDNAMES`) from each candidate toolchain, and match whole members including relocation masks
   against the EXE's .text. Deliver `crt_map_<build>.json`: every matched library function with RVA, size, lib,
   member, symbol; which variant (single/multi-thread) and which release matches best; the contiguous RVA range(s)
   occupied by library code. Reuse/adapt library scanners from sibling projects (`D:\Prog\blupi_recon`,
   `D:\Prog\blood2_recon`, `D:\Prog\hercules_recon`, `D:\Prog\cyberstorm_recon`, `D:\Prog\ke4_recon\tools\libscan.py`).
3. Other static libraries: look for DirectX import/static libs (`dxguid.lib`, GUID data), zlib (which version?
   compiled by whom?), Galaxy Music System (likely a third-party static lib, possibly assembly), and any MASM-built
   objects (Rich prodid for MASM; hand-assembly idioms). Give RVA ranges and the evidence.
4. Compiler flags of game code: from 20+ representative game functions infer optimisation class (/O2 vs /O1 vs /Ox,
   /G5 vs /G6, frame pointer omission, /Gr or /Gz default calling convention, /Zp packing, intrinsic use, string
   pooling /Gf, function-level linking /Gy - check COMDAT-style ordering and padding). Then VERIFY with controlled
   compile experiments using the candidate `cl.exe` under `C:\tools` (wrap it in `scripts/cl_run.py`: sets INCLUDE/LIB,
   runs in an isolated scratch dir): write small C functions that should reproduce specific short game functions and
   show byte-identical output for at least 3 real game functions per target if you can (pick small leaf functions;
   compare ignoring nothing but relocation targets). Record every probe (flags -> result) in `probes.jsonl`.
5. Linker facts: section layout and alignment, merge of .idata into .rdata (5.10+), base address, /OPT flags
   (identical COMDAT folding only exists in link 5+/6 - look for folded duplicates), order of objects (CRT at end?),
   import table ordering (reveals library/object order on the link line), version resource.
Deliver `REPORT.md` with a per-build toolchain verdict (PROVEN / STRONG / HYPOTHESIS), `toolchain_profiles.json`
(candidate hash-pinned profile per build: tool directory, SHA-256 of cl/c1/c2/link, flags), probes, scripts.
Do not download anything (no network); list exactly what would need to be acquired if a needed release is missing.
