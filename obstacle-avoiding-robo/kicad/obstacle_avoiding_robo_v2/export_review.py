#!/usr/bin/env python3
"""Export review artifacts only; never packages a fabrication release.

Run with KiCad's bundled Python after build_v2.py. Nonzero ERC/DRC findings
are recorded, not suppressed. verify_v2.py separately checks design invariants.
"""
from pathlib import Path
import json
import subprocess
import tempfile
import pcbnew as p

HERE = Path(__file__).resolve().parent
NAME = 'obstacle_avoiding_robo_v2'
CLI = '/Applications/KiCad/KiCad.app/Contents/MacOS/kicad-cli'
PCB = str(HERE/(NAME+'.kicad_pcb'))
SCH = str(HERE/(NAME+'.kicad_sch'))
OUT = HERE/'review_outputs'
REPORT = HERE/'reports'
results = []


def run(args, findings=False):
    result = subprocess.run([CLI]+args, capture_output=True, text=True)
    results.append({'command':[CLI]+args, 'exit_code':result.returncode,
                    'stdout':result.stdout, 'stderr':result.stderr})
    (REPORT/'export-log.json').write_text(json.dumps(results,indent=2)+'\n')
    if result.returncode not in ((0,5) if findings else (0,)):
        raise RuntimeError(result.stderr or result.stdout or str(args))
    print(' '.join(args[:3]), 'exit', result.returncode, flush=True)


if __name__ == '__main__':
    for folder in [OUT/'gerbers',OUT/'drill',REPORT]:
        folder.mkdir(parents=True,exist_ok=True)
    run(['sch','erc','--severity-all','--exit-code-violations','-o',str(REPORT/'erc.rpt'),SCH],True)
    run(['pcb','drc','--schematic-parity','--severity-all','--exit-code-violations',
         '--format','json','-o',str(REPORT/'drc.json'),PCB],True)
    run(['sch','export','netlist','--format','kicadxml','-o',str(REPORT/'netlist.xml'),SCH])
    run(['sch','export','pdf','--black-and-white','-o',str(OUT/'schematic.pdf'),SCH])
    run(['pcb','export','gerbers','-l','F.Cu,B.Cu,F.Mask,B.Mask,F.Silkscreen,B.Silkscreen,Edge.Cuts',
         '-o',str(OUT/'gerbers')+'/',PCB])
    run(['pcb','export','drill','--excellon-separate-th','--generate-map','--generate-report',
         '--map-format','pdf','-o',str(OUT/'drill')+'/',PCB])
    # Manufacturing origin stays upper-left (0,0). Translate only a temporary
    # print copy, so negative front dimensions and all notes fit the A4 page.
    with tempfile.TemporaryDirectory(prefix='robo-v2-print-') as temp:
        b = p.LoadBoard(PCB)
        offset = p.VECTOR2I(p.FromMM(85),p.FromMM(65))
        for item in list(b.GetFootprints())+list(b.GetTracks())+list(b.Zones())+list(b.GetDrawings()):
            item.Move(offset)
        print_board = str(Path(temp)/'assembly.kicad_pcb')
        p.SaveBoard(print_board,b)
        run(['pcb','export','pdf','--mode-single','--scale','1',
             '-l','F.Fab,F.Silkscreen,Dwgs.User,Edge.Cuts,F.CrtYd','--sketch-pads-on-fab-layers','--exclude-value','--black-and-white',
             '--bg-color','#ffffff','-o',str(OUT/'assembly-1to1.pdf'),print_board])
        run(['pcb','export','pdf','--mode-multipage','--scale','1',
             '-l','F.Cu,B.Cu','--cl','Edge.Cuts','--bg-color','#ffffff',
             '-o',str(OUT/'copper-review.pdf'),print_board])
    run(['pcb','render','--width','1400','--height','1100','--side','top','--rotate','30,0,0',
         '--background','opaque','-o',str(OUT/'carrier-3d.png'),PCB])
    print('Review exports refreshed. This is NOT a fabrication release.')
