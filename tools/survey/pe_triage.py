"""Quick triage of every executable-like file under assets/ (read-only). Usage: python -I tools/survey/pe_triage.py [root]"""
import sys, os, hashlib, struct, datetime, json
import site; site.addsitedir(site.getusersitepackages())
import pefile
root = sys.argv[1] if len(sys.argv) > 1 else 'assets'
out = []
for d, _, fs in os.walk(root):
    for f in fs:
        p = os.path.join(d, f)
        with open(p, 'rb') as fh: b = fh.read()
        if b[:2] != b'MZ': continue
        r = {'path': os.path.relpath(p, root).replace('\\', '/'), 'size': len(b), 'sha256': hashlib.sha256(b).hexdigest()}
        lfanew = struct.unpack_from('<I', b, 0x3c)[0] if len(b) > 0x40 else 0
        sig = b[lfanew:lfanew+2] if lfanew and lfanew < len(b) else b''
        r['fmt'] = {b'PE': 'PE', b'NE': 'NE', b'LE': 'LE', b'LX': 'LX'}.get(sig, 'MZ')
        if r['fmt'] == 'PE':
            try:
                pe = pefile.PE(data=b, fast_load=True)
                pe.parse_data_directories(directories=[pefile.DIRECTORY_ENTRY[k] for k in ('IMAGE_DIRECTORY_ENTRY_IMPORT','IMAGE_DIRECTORY_ENTRY_EXPORT','IMAGE_DIRECTORY_ENTRY_DEBUG','IMAGE_DIRECTORY_ENTRY_RESOURCE')])
                fhd, oh = pe.FILE_HEADER, pe.OPTIONAL_HEADER
                r.update(ts=datetime.datetime.utcfromtimestamp(fhd.TimeDateStamp).strftime('%Y-%m-%d %H:%M:%S'), tsraw=fhd.TimeDateStamp,
                         machine=hex(fhd.Machine), chars=hex(fhd.Characteristics), nsym=fhd.NumberOfSymbols, symptr=fhd.PointerToSymbolTable,
                         linker='%d.%02d' % (oh.MajorLinkerVersion, oh.MinorLinkerVersion), base=hex(oh.ImageBase), entry=hex(oh.AddressOfEntryPoint),
                         subsys=oh.Subsystem, checksum=hex(oh.CheckSum), calc_checksum=hex(pe.generate_checksum()),
                         sections=[(s.Name.rstrip(b'\0').decode('latin1'), hex(s.VirtualAddress), hex(s.Misc_VirtualSize), hex(s.SizeOfRawData), hex(s.Characteristics), hashlib.sha256(s.get_data()).hexdigest()[:16]) for s in pe.sections],
                         imports=sorted({e.dll.decode().lower() for e in getattr(pe, 'DIRECTORY_ENTRY_IMPORT', [])}),
                         nexports=len(pe.DIRECTORY_ENTRY_EXPORT.symbols) if hasattr(pe, 'DIRECTORY_ENTRY_EXPORT') else 0,
                         debug=[(pefile.DEBUG_TYPE.get(x.struct.Type, x.struct.Type), x.struct.SizeOfData, hex(x.struct.PointerToRawData)) for x in getattr(pe, 'DIRECTORY_ENTRY_DEBUG', [])],
                         relocs=hex(oh.DATA_DIRECTORY[5].Size), overlay=len(b) - (pe.get_overlay_data_start_offset() or len(b)))
                i = b.find(b'Rich'); r['rich'] = i > 0 and i < lfanew
            except Exception as e: r['err'] = repr(e)
        out.append(r)
out.sort(key=lambda r: r['path'])
json.dump(out, sys.stdout, indent=1)
