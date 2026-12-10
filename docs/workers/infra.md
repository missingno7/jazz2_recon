Your name: infra
Read D:\Prog\jazz2_recon\docs\workers\COMMON.md first.

GOAL: the strict matching infrastructure for jazz2_recon, ported and simplified from our proven sibling projects,
delivered as a ready-to-promote tree in `build/workers/infra/tree/` that mirrors the repo root (`tools/`, `config/`,
`tests/`, `toolchain/`, `docs/`). The integrator will copy it to the root, so paths inside must be root-relative.

Study first (read-only): `D:\Prog\ke4_recon` (AGENTS.md, docs/workers/COMMON.md, tools/{match,verify,integrate,
status,gate,brief,pe,config,inventory,both,dosmatch,dosrun,le,omf,libscan}.py, toolchain/install.py, config/*.json,
tests/) - this is the model for process and for the dual Win32 + DOS/Watcom oracle; and the MSVC COFF side from
`D:\Prog\cyberstorm_recon\tools` (cc.py, compare.py, pe.py, promote.py, gate.py, test_gate.py, funcmap.py,
libscan.py, tucheck.py) and `D:\Prog\blupi_recon\tools` (msvc.py, cmpfunc.py, verify.py). Take lessons, not bulk:
target <= ~2,500 lines total, no queues/databases/dashboards.

The primary target is a Win32 PE built with Microsoft Visual C++ (5.0 or 6.0 - final choice pending; candidates
`assets/JJ2NET/Jazz2.exe` "1.23" linker 5.10 and `assets/JAZZ2SF/Jazz2.exe` "1.24" linker 6.00). These EXEs have NO
.reloc section and no symbols. Secondary oracles later: 0.98k Win32 PE (linker 4.20, has .reloc) and 0.98k DOS LE
(Watcom). Everything must be driven by config so the choice is one edit:

- `config/oracles.json`: named oracles {path, size, sha256, format, role: primary|secondary|reference, toolchain}.
  `tools/config.py` refuses to run when a pinned file's hash differs.
- `toolchain/toolchain.json` + `toolchain/install.py --verify`: hash-pinned installs under `C:\tools` (cl.exe,
  c1.dll, c1xx.dll, c2.exe, link.exe, lib.exe + version strings), e.g. `vc5sp3`, `vc6rtm`; `config/profiles.json`:
  named flag sets with status hypothesis|proven and evidence.
- `tools/cl.py`: the only way to run the compiler: isolated env (INCLUDE/LIB/PATH/TMP, cleared CL/_CL_), isolated
  scratch dir, deterministic, returns the COFF object. Cap parallelism with a machine-wide lock (max 4).
- `tools/coff.py`: COFF object reader (sections incl. COMDAT, symbols, relocations, section-definition aux).
- `tools/pe.py`: PE reader for the oracle (sections, imports with IAT slots, rva<->offset, bytes at rva).
- `tools/match.py SRC.c FUNC 0xRVA [--oracle NAME] [--profile P] [--symbols overlay.json]`: compile, take the
  function's COMDAT/extent, compare with the oracle bytes at the RVA. Verdicts: STRICT (all bytes equal AND every
  relocation site's oracle value resolves to the bound target of the candidate's symbol: rel32 -> target RVA,
  dir32 -> image_base + RVA (+addend); imports proven through the IAT slot; string/const literals by content
  equality at the oracle address), UNRESOLVED (bytes equal outside relocation fields but some target is unbound or
  placeholder), CODE_BYTES_MATCH is NOT used as success, DIFF (with first difference, n_diff and a side-by-side
  capstone listing). Because the oracle has no .reloc, absolute operands in the oracle are only known through the
  candidate's relocation sites - that is fine for comparison but say so.
- `config/symbols.json`: name -> {rva, kind func|data|import|string, size?, source: debug|rtti|partial_source|
  string|external:<x>|inferred, evidence}. Collisions (two names one RVA, one name two RVAs) are refused.
- `config/units.json` (the only status ledger): units (source file, code ranges) and functions with status
  STRICT | UNRESOLVED | DIFF | LIBRARY (identified lib member: lib, member, symbol) | UNKNOWN, plus `secondary`
  match status per secondary oracle. Written only by `tools/integrate.py` and `tools/verify.py --accept`.
- `tools/verify.py`: fresh rebuild of every accepted function (no cached objects), re-prove all, exit non-zero on
  any regression. `tools/status.py`: machine-readable + text progress (bytes and functions per status, library
  coverage reported separately, never counting non-STRICT as matched). `tools/gate.py`: toolchain verify + tests +
  verify. `tools/integrate.py build/workers/NAME`: fail-closed landing of a worker delivery (deliver.json contract as
  in ke4_recon docs/workers/COMMON.md), rollback on any regression, commit only its files.
- `tests/`: verifier self-tests and NEGATIVE CONTROLS: a one-byte code change must give DIFF; a wrong symbol binding
  with equal bytes must NOT give STRICT; a swapped relocation target must be caught; a placeholder name must block
  STRICT; a pin mismatch must stop every tool; masked-equal-but-different-immediate must be DIFF.
- `docs/workers/MATCH_COMMON.md`: the matching-worker contract adapted from ke4_recon (worker dir, overlay symbols,
  LEDGER.jsonl, deliver.json, minimum effort, quality notes).
- A stub for secondary oracles: `tools/secmatch.py` that searches a compiled function (with its profile for that
  oracle) in a secondary image and reports FOUND once / ABSENT / AMBIGUOUS - implement for the 0.98k Win32 PE now if
  a suitable compiler exists locally, leave the Watcom/LE side as a documented TODO with the ke4_recon tools named.

PROVE IT WORKS: (1) all tests pass (`python -m pytest tests` or unittest); (2) end-to-end demo on a synthetic
oracle: compile+link a tiny program with the pinned toolchain, treat it as the oracle, and show STRICT on its
functions and DIFF/UNRESOLVED on perturbed ones; (3) attempt real matches: pick 5-10 tiny functions in
`assets/JAZZ2SF/Jazz2.exe` and/or `assets/JJ2NET/Jazz2.exe` (leaf getters/setters, small arithmetic helpers,
CRT-free) and write C that matches STRICT with a VC5/VC6 profile; report which toolchain/flags matched. Other workers
are identifying the toolchain in parallel (`build/workers/tcwin/` may have results by the time you need them -
read, do not write there).
Deliver the tree, `REPORT.md` (design, what was reused from where, test output, real-match attempts), and a list of
open design questions for the integrator.
