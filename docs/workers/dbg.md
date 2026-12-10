Your name: dbg
Read D:\Prog\jazz2_recon\docs\workers\COMMON.md first.

GOAL: an exhaustive survey of surviving debug/development information in EVERY binary of the corpus (all game
builds, all JCS builds, uninstallers, the DOS LE prototype, DLLs; plus anything under build/extract/ that exists
when you get there - re-scan it at the end of your run). Known so far: no PE has a debug directory or COFF symbol
table. Do not stop there.

Look for, per binary, and record in `debuginfo.json` (binary sha256 -> list of {kind, offset/rva, value, confidence}):
- CodeView/COFF/PDB/DBG references, `NB09/NB10/NB11/RSDS` signatures anywhere in the file, misc debug records.
- Watcom debug info / symbol tables appended to or inside `Jazz2d.exe` (LE): check after the LE image end, the
  DOS/4GW stub, `WATCOM` debug signatures, any `.sym`-like tail; parse the LE header fully (objects, pages, fixups,
  entry table, non-resident names, debug info offset/length fields).
- Original source filenames and paths (`.c`, `.cpp`, `.h`, `.asm`, drive paths), `__FILE__` assertion strings and
  the assert function(s) that consume them: for each build list (file, line immediate, RVA of the call site) by
  disassembling references to the string - this recovers compilation-unit membership of functions. This is the
  highest-value item: the partial source uses `ASSERT(...)`; find what ASSERT compiles to in each build.
- Function names and diagnostic/log format strings (`LOG:`, `WIN:`, `VID:`, `SND:`, `NET:`, error tables), with
  referencing code RVAs.
- MSVC RTTI (`.?AV` type descriptors, class hierarchy descriptors, vtables) - especially in JCS (MFC) but check the
  game too; MFC runtime class names and message maps in JCS.
- Compiler/linker identification: Rich header decode (prodid, build, count) for every PE, Watcom/Borland banners,
  CRT version strings, statically linked library banners (Galaxy Music System, zlib `deflate`/`inflate` copyright
  strings with version, DirectX GUIDs, any other third-party copyright).
- Evidence of compilation-unit boundaries: alignment padding patterns between functions (0x90 vs 0xCC runs, 16-byte
  alignment groups), per-object string pooling order in .rdata/.data, sequences of static-initializer tables.
- Development leftovers in data files: `.scc`/`vssver.scc` (Visual SourceSafe), `.mac`, logs, `.lst`.
Distinguish strictly: RECOVERED SYMBOL (original name stored by the toolchain) vs DIAGNOSTIC STRING (a name that
appears in program text) vs INFERRED.
Deliver: `scripts/` that regenerate everything, `debuginfo.json`, `assert_sites.json` (per build), `strings_xref/<build>.json`
(string -> referencing code RVAs), and `REPORT.md` with a per-build verdict table and the list of negative searches.
