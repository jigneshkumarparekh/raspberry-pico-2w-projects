#!/usr/bin/env python3
"""Package freshly exported and checked v2 files for switch-only prototype PCBA.

Run export_review.py first, then this script with KiCad's bundled Python.
No upload, order, or payment is performed.
"""
from pathlib import Path
import csv
from datetime import datetime, timezone
import hashlib
import json
import shutil
import subprocess
import sys
import zipfile
import pcbnew as p

HERE = Path(__file__).resolve().parent
NAME = 'obstacle_avoiding_robo_v2'
OUT = HERE / 'jlcpcb_prototype'


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def csv_file(name, rows):
    with (OUT/name).open('w', newline='') as f:
        csv.writer(f, lineterminator='\n').writerows(rows)


if __name__ == '__main__':
    subprocess.run([sys.executable, str(HERE/'verify_v2.py')], check=True,
                   stdout=subprocess.DEVNULL)
    log=json.loads((HERE/'reports/export-log.json').read_text())
    assert log and all(r['exit_code']==0 for r in log), 'Fresh clean exports required'
    drc=json.loads((HERE/'reports/drc.json').read_text())
    assert all(not drc[k] for k in ('violations','unconnected_items','schematic_parity'))
    assert 'Errors 0  Warnings 0' in (HERE/'reports/erc.rpt').read_text()
    sources=[HERE/(NAME+ext) for ext in ('.kicad_pcb','.kicad_sch','.kicad_pro')]
    artifacts=list((HERE/'review_outputs/gerbers').glob('*'))
    artifacts += list((HERE/'review_outputs/drill').glob('*.drl'))
    assert len(artifacts)==10, 'Expected 7 Gerbers, job file and 2 drill files'
    assert min(f.stat().st_mtime for f in artifacts)>max(f.stat().st_mtime for f in sources), 'Exports stale'
    b=p.LoadBoard(str(sources[0]));sw=b.FindFootprintByReference('SW1')
    assert sw.GetValue()=='K3-1391A-51' and sw.GetLayer()==p.F_Cu
    assert abs(sw.GetOrientationDegrees())<.001
    x,y=p.ToMM(sw.GetPosition().x),p.ToMM(sw.GetPosition().y)
    assert abs(x-51)<.001 and abs(y-59)<.001
    for n,xx in [('1',46.3),('2',51),('3',55.7)]:
        pad=sw.FindPadByNumber(n)
        assert abs(p.ToMM(pad.GetPosition().x)-xx)<.001
        assert abs(p.ToMM(pad.GetPosition().y)-59)<.001
    OUT.mkdir(exist_ok=True)
    csv_file('BOM_SW1.csv',[
        ['Comment','Designator','Footprint','LCSC Part #'],
        ['K3-1391A-51','SW1','SW_Hroparts_K3-1391A-51','C92655']])
    # Same origin as Gerber and Excellon: upper-left; physical down is negative Y.
    csv_file('CPL_SW1.csv',[
        ['Designator','Mid X','Mid Y','Layer','Rotation'],
        ['SW1',f'{x:.3f}mm',f'{-y:.3f}mm','Top','0']])
    fabrication=OUT/(NAME+'-gerbers.zip')
    with zipfile.ZipFile(fabrication,'w',zipfile.ZIP_DEFLATED) as z:
        for f in sorted(artifacts): z.write(f,f.name)
    with zipfile.ZipFile(fabrication) as z:
        assert z.testzip() is None and len(z.namelist())==10
        for f in artifacts: assert z.read(f.name)==f.read_bytes()
    for src,dest in [
        ('review_outputs/assembly-1to1.pdf','assembly-1to1.pdf'),
        ('review_outputs/copper-review.pdf','copper-review.pdf'),
        ('sources/C92655.pdf','C92655-datasheet.pdf'),
        ('reports/erc.rpt','erc.rpt'),('reports/drc.json','drc.json'),
        ('reports/verification.json','verification.json')]:
        shutil.copyfile(HERE/src,OUT/dest)
    bom=list(csv.DictReader((OUT/'BOM_SW1.csv').open()))
    cpl=list(csv.DictReader((OUT/'CPL_SW1.csv').open()))
    assert len(bom)==len(cpl)==1 and bom[0]['Designator']==cpl[0]['Designator']=='SW1'
    assert bom[0]['LCSC Part #']=='C92655'
    manifest={'purpose':'SW1-only prototype quotation and assembly review',
              'generated_at_utc':datetime.now(timezone.utc).isoformat(),
              'source_sha256':{f.name:sha(f) for f in sources},
              'erc_errors':0,'erc_warnings':0,'drc_violations':0,'unconnected_items':0,
              'schematic_parity_issues':0,'assembled_designators':['SW1'],
              'placement_mm':{'x':x,'y':-y,'side':'Top','rotation_degrees':0},
              'physical_fit':'User confirmed updated physical fit on 2026-10-02',
              'vendor_preview_and_stock':'Not verified in a submitted JLCPCB quote',
              'order_submitted':False,
              'files_sha256':{f.name:sha(f) for f in sorted(OUT.iterdir())
                              if f.is_file() and f.name not in ('manifest.json','complete-package.zip')}}
    (OUT/'manifest.json').write_text(json.dumps(manifest,indent=2)+'\n')
    with zipfile.ZipFile(OUT/'complete-package.zip','w',zipfile.ZIP_DEFLATED) as z:
        for f in sorted(OUT.iterdir()):
            if f.is_file() and f.name!='complete-package.zip': z.write(f,f.name)
    with zipfile.ZipFile(OUT/'complete-package.zip') as z: assert z.testzip() is None
    print('Verified prototype package:',OUT)
