Your name: inv
Read D:\Prog\jazz2_recon\docs\workers\COMMON.md first.

GOAL: a complete, reproducible inventory of every reference asset, including the content of nested installers.
You additionally own `build/extract/` (create it).

1. Unpack every nested container WITHOUT executing it, each into its own `build/extract/<name>/`:
   `assets/Jazz 2 0.98k/Jazz2 Setup/install.exe + install.dat`, `assets/Jazz2 V1.00h SETUP/SETUP/SETUP.EXE` (49 MB
   overlay), `assets/other/Setup (1).exe`, `assets/other/Jazz2dem.exe`, `assets/other/tsfdemo.exe`,
   `assets/jazz2_macos/*.dmg` (Mac OS X port: look for the Mach-O/PEF/CFM binary and any symbols). Identify each
   installer format from its stub (strings, overlay header); try 7z (`C:\Program Files (x86)\Universal Extractor\bin\7z.exe`,
   `C:\msys64\usr\bin\7za`), `C:\tools\unar-windows\unar.exe`, other extractors under Universal Extractor; if it is a
   custom format, reverse the overlay layout and write a Python extractor. Verify extraction (sizes/CRCs from the
   archive directory where available). The pristine game EXEs inside installers are the most important output:
   the installed copies in assets/ may be cracked or patched.
2. Write `scripts/inventory.py` producing `inventory.json`: for EVERY file under assets/ and build/extract/: path,
   size, SHA-256, type; for every executable (MZ/NE/LE/PE/Mach-O/PEF): format, architecture, link timestamp, linker
   version, sections (name, sizes, SHA-256), imports, exports, relocations presence, entry point, debug directory,
   version resource strings, Rich header (decoded prodid/build/count list), overlay size, embedded game version
   string (e.g. "1.24", "0.98k" - find how each build stores it).
3. Duplicate analysis: exact duplicates by hash; near-duplicates among game EXEs and JCS: per-section hash equality
   and, where sections have equal size, the exact list of differing byte ranges (offset, old, new, disassembled
   context) so that cracks/no-CD/community patches are told apart from recompiles. Apply/inspect the `.ips` files in
   `assets/Jazz2 V.1.25/` (parse the IPS records; say what they patch and which base file they expect).
4. Classify every game/JCS executable: version, edition (prototype, shareware/demo, retail, OEM, Holiday Hare,
   Secret Files, Christmas Chronicles, community-modified), ORIGINAL vs MODIFIED with the byte evidence, and which
   copy is the best-provenance specimen of each distinct build. `assets/jazzJR2/JAZZ2.EXE` (1997-10-06) and
   `assets/JJ2NET` / `assets/Jazz2 V.1.25` need particular care.
5. Deliver `INVENTORY.md` (human tables: builds in chronological order, duplicates, modified copies, JCS versions,
   installers and what they contain, non-executable dev artifacts such as `.scc`, `.mac`, logs, `.lst`).
Do not copy binaries out of build/extract or assets. Disk budget for build/extract: 3 GB.
