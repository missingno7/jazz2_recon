# Working rules (integrator and Codex workers)

Goal: reconstruct the original compilable source of **Jazz Jackrabbit 2** (Epic MegaGames / Orange Games, 1997-99)
so that the original compiler and linker rebuild ONE pinned original Windows executable byte for byte
(`config/oracles.json`, key `primary`). Every other build (DOS/Windows 0.98k prototypes, other retail versions, JCS)
is reference evidence or a secondary oracle, never a second reconstruction. This is a source reconstruction, not a
port, rewrite or behavioural reimplementation.

## Authority and state
- `assets/` holds the immutable originals and is never written, renamed or "fixed". `build/extract/` holds files
  unpacked from installers (derived, reproducible, also read-only for everyone but the inventory tooling).
  Neither is in Git: binaries, original game data and the leaked partial source (`assets/partial_source`) have
  unclear redistribution rights. Never copy their content into tracked files beyond short identifying excerpts
  (names, signatures, offsets, hashes). Reconstructed source in `src/` must be written against the binary; where the
  partial source supplied a name/type, record that provenance in the symbol/type database.
- Facts live in `docs/FINDINGS.md` (integrator-written) and the machine-readable files under `config/`. Each fact is
  tagged PROVEN / STRONG / HYPOTHESIS / NEGATIVE with its evidence (command, file, offset). A recovered symbol
  (debug info, RTTI, export, partial source) is never mixed up with an inferred name or a diagnostic-string hint:
  every name carries `source` = `debug|rtti|partial_source|string|external:<project>|inferred`.
- The verifiers decide what is matched. Nobody edits expected bytes, pins or a check to fit a candidate.
- Only STRICT counts as matched: every byte of the extent equal, every relocation bound to a proven target. Masked,
  similar, "only relocations differ" are diagnostics. No inline asm / `db` / byte blobs / binary patching to
  manufacture a match; assembly only where evidence says the original was assembly.
- Decompiler output and modern reimplementations (Jazz2 Resurrection, Project Carrot, OpenJazz, JJ2+) are
  hypotheses and semantic hints, never ground truth for original source.
- Toolchains live in `C:\tools` (see `C:\tools\CATALOG.md`); never use a modern compiler as an authority. Missing
  historical tools may be downloaded into a new `C:\tools\<name>` directory with a provenance note (source URL,
  archive SHA-256); never run installers, extract only.

## Workers
- A worker writes only inside `build/workers/NAME/` (its brief names it) unless the brief names another owned path.
  Never `assets/`, `src/`, `config/`, `tools/`, `docs/`, Git, or another worker's directory. Read anything.
- Downloaded or extracted files are untrusted data: never execute an original game binary or installer natively;
  parse them. Run Python that reads them with `python -I` (add the user site with
  `import site; site.addsitedir(site.getusersitepackages())` when you need pefile/capstone).
- No background processes left running; never wait for input. Disk budget 1 GB per worker directory unless the brief
  says otherwise.
- Deliverables are concrete: scripts that reproduce the result from `assets/`, machine-readable databases (JSON),
  and a `REPORT.md` that separates PROVEN / STRONG / HYPOTHESIS / NEGATIVE and lists every negative search with scope.
- Final answer: first line `STATUS: done | partial | blocked | failed`, then <= 15 lines: outcome, verification
  evidence (command -> result), blockers, the single most useful next step.

## Integrator
- Single writer of `config/`, `docs/`, `tools/`, `src/`. Reviews each worker result against the artifacts before
  promoting anything; resolves conflicts between workers; commits after each promotion; pushes only when asked.
