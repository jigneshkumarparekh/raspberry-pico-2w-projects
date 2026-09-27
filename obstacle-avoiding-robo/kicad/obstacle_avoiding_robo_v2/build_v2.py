#!/usr/bin/env python3
"""Rebuild the explicitly UNRELEASED v2 placement study with KiCad's Python.

Reads v1; writes only this directory. Does not select unverified hardware or route
an unverified load. See README.md for the remaining fabrication release gates.
"""
from pathlib import Path
import csv
import hashlib
import json
import math
import re
import uuid
import pcbnew as p

HERE = Path(__file__).resolve().parent
V1 = HERE.parent / 'obstacle_avoiding_robo'
NAME = 'obstacle_avoiding_robo_v2'
OLD = 'obstacle_avoiding_robo'
LIB = Path('/Applications/KiCad/KiCad.app/Contents/SharedSupport')
ROOT_UUID = '6b8f7a3a-ffce-4f02-8f8b-2f4f8fe35c70'
HOLES = {'H1': (40, 32.5)}


def uid(name):
    return str(uuid.uuid5(uuid.NAMESPACE_URL, NAME + '/' + name))


def block(text, start):
    depth, quoted, escaped = 0, False, False
    for i in range(start, len(text)):
        c = text[i]
        if escaped:
            escaped = False
        elif c == '\\' and quoted:
            escaped = True
        elif c == '"':
            quoted = not quoted
        elif not quoted:
            if c == '(':
                depth += 1
            elif c == ')':
                depth -= 1
                if depth == 0:
                    return text[start:i+1]
    raise ValueError('Unbalanced S-expression')


def symbol(lib, name):
    text = (LIB / 'symbols' / (lib + '.kicad_sym')).read_text()
    return block(text, text.index('(symbol "' + name + '"'))


def instance(name, ref, value, x, y, footprint='', pins=(), angle=0):
    props = ''.join(f'(property "{k}" "{v}" (at {x} {yy} 0) '
                    f'(effects (font (size 1.0 1.0)){hide}))' for k, v, yy, hide in (
                        ('Reference', ref, y-4, ''), ('Value', value, y+4, ''),
                        ('Footprint', footprint, y, ' (hide yes)'),
                        ('Datasheet', '', y, ' (hide yes)')))
    pintext = ''.join(f'(pin "{n}" (uuid "{uid(ref+"/"+n)}"))' for n in pins)
    return (f'(symbol (lib_id "V2:{name}") (at {x} {y} {angle}) (unit 1) '
            f'(exclude_from_sim no) (in_bom {"no" if ref.startswith("H") else "yes"}) '
            f'(on_board yes) (dnp no) (uuid "{uid(ref)}") {props} {pintext} '
            f'(instances (project "{NAME}" (path "/{ROOT_UUID}" '
            f'(reference "{ref}") (unit 1)))))')


def label(name, x, y, align='left'):
    return (f'(label "{name}" (at {x} {y} 0) (effects (font (size 1 1)) '
            f'(justify {align} bottom)) (uuid "{uid(name+str(x)+str(y))}"))')


def sch_note(text, x, y):
    return (f'(text "{text}" (at {x} {y} 0) (effects (font (size 1 1)) '
            f'(justify left bottom)) (uuid "{uid(text)}"))')


def make_schematic(fpmap):
    sch = (V1 / (OLD + '.kicad_sch')).read_text()
    sch = sch.replace('(project "' + OLD + '"', '(project "' + NAME + '"')
    sch = sch.replace('Obstacle-Avoiding Robo Car - Carrier Board Schematic', 'Robot carrier V2 - UNRELEASED')
    sch = sch.replace('(date "2026-06-28")', '(date "2026-09-25")').replace('(rev "2")', '(rev "V2-DRAFT")')
    sch = sch.replace('PCB-ready connector schematic; layout/gerbers not included',
                      'Unrouted placement study; SW1 K3-1391A-51; RCWL-1601 on Pico 3V3')
    for pos, name in [('88.90 71.12', 'VBAT_SW'), ('149.86 43.18', 'VBAT_SW'), ('129.54 129.54', 'VBAT_RAW')]:
        sch = sch.replace(f'(label "VSYS_VM_3xAA" (at {pos}', f'(label "{name}" (at {pos}')
    sch = sch.replace('Battery positive feeds Pico VSYS and TB6612FNG VM. Pico 3V3 feeds TB6612FNG VCC and ultrasonic VCC.',
                      'Battery + -> SW1 -> VBAT_SW -> both motor VM and Pico VSYS. No external diode.')
    sch = sch.replace('Use a 3.3 V-safe ultrasonic sensor, or level-shift/divide ECHO before GPIO17 if the sensor is powered from 5 V.',
                      'Adafruit 4007 RCWL-1601: supply 3V3, 2.2mA typical, 3-5.5V range; direct 3V3 GPIO.')
    lib_start = sch.index('(lib_symbols')
    lib_block = block(sch, lib_start)
    definitions = []
    for name in ['Conn_01x02', 'Conn_01x04', 'Conn_01x08', 'Conn_01x20']:
        src = block(lib_block, lib_block.index('(symbol "Connector_Generic:' + name + '"'))
        definitions.append(src.replace('Connector_Generic:' + name, name, 1)
                           .replace('Connector*:*_1x??_*', 'V2:*_1x??_*'))
    for lib, name in [('Switch', 'SW_SPDT'), ('Mechanical', 'MountingHole')]:
        definitions.append(symbol(lib, name))
    local = '(kicad_symbol_lib (version 20250114) (generator "kicad_symbol_editor")\n' + '\n'.join(definitions) + '\n)\n'
    (HERE / (NAME + '.kicad_sym')).write_text(local)
    embedded = []
    for definition in definitions:
        embedded.append(re.sub(r'^\(symbol "([^"]+)"', r'(symbol "V2:\1"', definition, count=1))
    sch = sch[:lib_start] + '(lib_symbols\n' + '\n'.join(embedded) + '\n)' + sch[lib_start+len(lib_block):]
    sch = sch.replace('(lib_id "Connector_Generic:', '(lib_id "V2:')
    for oldfp, newfp in fpmap.items():
        sch = sch.replace('"' + oldfp + '"', '"' + newfp + '"')
    sch = sch.replace('Ultrasonic Sensor Header', 'RCWL-1601 vertical socket / 3V3')
    extra = [instance('SW_SPDT', 'SW1', 'K3-1391A-51', 220.98, 43.18,
                      'V2:SW_Hroparts_K3-1391A-51', pins=('1', '2', '3')),
             label('VBAT_RAW', 215.90, 43.18, 'right'), label('VBAT_SW', 226.06, 40.64),
             f'(no_connect (at 226.06 45.72) (uuid "{uid("SW1/NC")}"))',
             sch_note('SW1: prototype selection; DC load validation pending.', 198.12, 30.48),
             sch_note('Unplug battery before USB programming; no supply isolation.', 198.12, 76.20),
             sch_note('USB also powers motor VM, even with SW1 OFF.', 198.12, 81.28),
             sch_note('Disconnect motors for USB programming.', 198.12, 86.36)]
    for i, ref in enumerate(HOLES):
        extra.append(instance('MountingHole', ref, '3.2mm NPTH / M3 / 8mm keepout', 245.11, 104.14+i*15.24,
                              'V2:MountingHole_3.2mm_M3'))
    sch = sch.rstrip()[:-1] + '\n' + '\n'.join(extra) + '\n)\n'
    sch = re.sub(r'\(label "[^\n]+', lambda m:m.group(0).replace('(size 1.27 1.27)', '(size 1 1)'), sch)
    (HERE / (NAME + '.kicad_sch')).write_text(sch)
    (HERE / 'sym-lib-table').write_text('(sym_lib_table (version 7) (lib (name "V2") (type "KiCad") '
                                      f'(uri "${{KIPRJMOD}}/{NAME}.kicad_sym") (options "") (descr "V2 local symbols")))\n')


def v(x, y):
    return p.VECTOR2I(p.FromMM(x), p.FromMM(y))


def line(b, x1, y1, x2, y2, layer=p.Edge_Cuts):
    obj = p.PCB_SHAPE(b)
    obj.SetShape(p.SHAPE_T_SEGMENT)
    obj.SetStart(v(x1, y1)); obj.SetEnd(v(x2, y2))
    obj.SetLayer(layer); obj.SetWidth(p.FromMM(.1))
    b.Add(obj)


def rect(b, x1, y1, x2, y2, layer=p.Dwgs_User):
    for a, c in [((x1,y1),(x2,y1)), ((x2,y1),(x2,y2)), ((x2,y2),(x1,y2)), ((x1,y2),(x1,y1))]:
        line(b, *a, *c, layer)


def text(b, content, x, y, size=.8, layer=p.F_SilkS):
    if layer == p.F_SilkS:
        size = max(size, .8)
    obj = p.PCB_TEXT(b)
    obj.SetText(content); obj.SetPosition(v(x,y)); obj.SetTextSize(v(size,size))
    obj.SetTextThickness(p.FromMM(.12)); obj.SetLayer(layer)
    b.Add(obj)


def keepout(b, points, name, footprints=True):
    z = p.ZONE(b)
    z.SetLayerSet(p.LSET.AllCuMask())
    z.SetIsRuleArea(True); z.SetZoneName(name)
    z.SetDoNotAllowTracks(True); z.SetDoNotAllowVias(True)
    z.SetDoNotAllowPads(True); z.SetDoNotAllowZoneFills(True)
    z.SetDoNotAllowFootprints(footprints)
    polygon = p.VECTOR_VECTOR2I()
    for x,y in points:
        polygon.append(v(x,y))
    z.AddPolygon(polygon); b.Add(z)
    return z


def make_board():
    b = p.LoadBoard(str(V1 / (OLD + '.kicad_pcb')))
    for obj in list(b.GetTracks()) + list(b.GetDrawings()) + list(b.Zones()):
        b.Delete(obj)
    for name in ['/VBAT_RAW', '/VBAT_SW']:
        b.Add(p.NETINFO_ITEM(b,name))
    for ref, pin, name in [('J7','1','/VBAT_RAW'),('J3','1','/VBAT_SW'),('J2','19','/VBAT_SW')]:
        b.FindFootprintByReference(ref).FindPadByNumber(pin).SetNet(b.FindNet(name))
    placements = {'J1':(30.39,63.13,180), 'J2':(12.61,14.87,0),
                  'J3':(66.74,37.78,180), 'J4':(51.50,37.78,180),
                  'J5':(76,26,0), 'J6':(76,36,0), 'J7':(66,57,0),
                  # Rear view: GND on left, VCC on right. Right-angle sensor pins point down.
                  'J8':(43.81,4,-90)}
    fpmap = {}
    libdir = HERE / 'V2.pretty'; libdir.mkdir(exist_ok=True)
    for fp in b.GetFootprints():
        oldfp = fp.GetFPIDAsString()
        lib, name = oldfp.split(':')
        if fp.GetReference() == 'J8':
            lib, name = 'Connector_PinSocket_2.54mm', 'PinSocket_1x04_P2.54mm_Vertical'
        src = (LIB / 'footprints' / (lib + '.pretty') / (name + '.kicad_mod')).read_text()
        # Copy model assets too, keeping the local library self-contained.
        def model(match):
            original = match.group(1)
            path = Path(re.sub(r'\$\{KICAD\d+_3DMODEL_DIR\}', str(LIB/'3dmodels'), original))
            if not path.exists():
                raise FileNotFoundError(path)
            dest = HERE / '3dmodels' / path.name
            dest.parent.mkdir(exist_ok=True); dest.write_bytes(path.read_bytes())
            return '(model "${KIPRJMOD}/3dmodels/' + path.name + '"'
        src = re.sub(r'\(model "([^"]+)"', model, src)
        (libdir / (name + '.kicad_mod')).write_text(src)
        # Replace embedded instances so their 3D model paths are local as well.
        new = p.FootprintLoad(str(libdir), name)
        new.SetReference(fp.GetReference()); new.SetValue(fp.GetValue()); new.SetPath(fp.GetPath())
        new.SetSheetfile(NAME + '.kicad_sch'); new.SetSheetname(fp.GetSheetname())
        for pad in new.Pads():
            pad.SetNet(fp.FindPadByNumber(pad.GetNumber()).GetNet())
            if not pad.GetNetname():
                nc = f'unconnected-({fp.GetReference()}-Pin_{pad.GetNumber()}-Pad{pad.GetNumber()})'
                if not b.FindNet(nc):
                    b.Add(p.NETINFO_ITEM(b,nc))
                pad.SetNet(b.FindNet(nc))
        new.GetField('Description').SetText(new.GetValue())
        new.SetFPIDAsString('V2:' + name)
        b.Delete(fp); b.Add(new)
        fpmap[oldfp] = 'V2:' + name
    for ref, (x,y,a) in placements.items():
        fp = b.FindFootprintByReference(ref)
        fp.SetPosition(v(x,y)); fp.SetOrientationDegrees(a)
        fp.Reference().SetTextAngleDegrees(0)
        fp.Reference().SetPosition(v(x-3 if ref not in ('J8',) else 40,y-2.5))
        fp.Reference().SetTextSize(v(.8,.8))
        fp.Reference().SetTextThickness(p.FromMM(.12))
    b.FindFootprintByReference('J8').SetValue('RCWL-1601 vertical socket / 3V3')
    b.FindFootprintByReference('J8').GetField('Description').SetText('RCWL-1601 vertical socket / 3V3')
    for ref,(x,y) in {'J1':(34,60), 'J2':(9,16), 'J5':(72,28), 'J6':(72,38), 'J8':(48,4)}.items():
        b.FindFootprintByReference(ref).Reference().SetPosition(v(x,y))
    # Custom footprint from the user-supplied C92655 drawing. Blade terminals
    # use plated slots with 0.2 mm nominal clearance per side.
    swname = 'SW_Hroparts_K3-1391A-51'
    parts = [f'(footprint "{swname}" (version 20241229) (generator "pcbnew") (layer "F.Cu") (attr through_hole)',
             '(property "Reference" "SW1" (at 0 -4.5) (layer "F.SilkS") (effects (font (size 0.8 0.8) (thickness 0.12))))',
             '(property "Value" "K3-1391A-51" (at 0 4.5) (layer "F.Fab") (effects (font (size 0.8 0.8) (thickness 0.12))))']
    for layer, x, y in [('F.Fab',9.8,3.3),('F.SilkS',9.95,3.45),('F.CrtYd',10.3,3.8)]:
        parts.append(f'(fp_rect (start {-x} {-y}) (end {x} {y}) (stroke (width 0.1) (type default)) (fill none) (layer "{layer}"))')
    for n,x in [('1',-4.7),('2',0),('3',4.7)]:
        parts.append(f'(pad "{n}" thru_hole oval (at {x} 0) (size 2.2 3.4) (drill oval 1.2 2.4) (layers "*.Cu" "*.Mask"))')
    parts.append(')')
    (libdir/(swname+'.kicad_mod')).write_text('\n'.join(parts))
    sw = p.FootprintLoad(str(libdir),swname)
    sw.SetReference('SW1'); sw.SetValue('K3-1391A-51')
    sw.SetFPIDAsString('V2:'+swname); sw.SetPosition(v(51,59))
    path=p.KIID_PATH(); path.push_back(p.KIID(ROOT_UUID)); path.push_back(p.KIID(uid('SW1')))
    sw.SetPath(path); sw.SetSheetfile(NAME+'.kicad_sch')
    nc='unconnected-(SW1-C-Pad3)'; b.Add(p.NETINFO_ITEM(b,nc))
    for n,net in [('1','/VBAT_SW'),('2','/VBAT_RAW'),('3',nc)]:
        sw.FindPadByNumber(n).SetNet(b.FindNet(net))
    b.Add(sw)
    hole_src = (LIB/'footprints/MountingHole.pretty/MountingHole_3.2mm_M3.kicad_mod').read_text()
    hole_src = hole_src.replace('(end 3.45 0)', '(end 4 0)')
    # Both sides have a visible screw-head courtyard, and an all-copper-layer rule area.
    circle_start = hole_src.index('(fp_circle', hole_src.index('(fp_circle')+1)
    circle = block(hole_src, circle_start)
    hole_src = hole_src.rstrip()[:-1] + '\n' + circle.replace('F.CrtYd','B.CrtYd') + '\n)\n'
    (libdir/'MountingHole_3.2mm_M3.kicad_mod').write_text(hole_src)
    for ref,(x,y) in HOLES.items():
        fp = p.FootprintLoad(str(libdir),'MountingHole_3.2mm_M3')
        fp.SetReference(ref); fp.SetValue('3.2mm NPTH / M3 / 8mm keepout')
        fp.SetFPIDAsString('V2:MountingHole_3.2mm_M3'); fp.SetPosition(v(x,y))
        path = p.KIID_PATH(); path.push_back(p.KIID(ROOT_UUID)); path.push_back(p.KIID(uid(ref)))
        fp.SetPath(path); fp.SetSheetfile(NAME+'.kicad_sch')
        fp.Reference().SetPosition(v(x, y+5 if y==5 else y-5))
        b.Add(fp)
        # Circumscribed polygon guarantees at least 4.000 mm radial clearance.
        r = 4/math.cos(math.pi/96)
        z = keepout(b, [(x+r*math.cos(i*2*math.pi/96), y+r*math.sin(i*2*math.pi/96)) for i in range(96)],
                ref+' M3 8mm screw clearance', footprints=False)
        # Exempt only the physical NPTH bore; normal hole clearance still bans
        # copper there. Everything outside that bore up to radius 4 stays banned.
        z.NewHole()
        for i in range(96):
            z.AppendCorner(v(x+1.61*math.cos(-i*2*math.pi/96), y+1.61*math.sin(-i*2*math.pi/96)), 0)
        # Footprints are enforced with both courtyards; disallowing footprints here
        # would also ban the intended mounting-hole footprint itself.
    rect(b,0,0,80,65,p.Edge_Cuts)
    rect(b,14.5,12.5,28.5,22.5,p.Edge_Cuts)
    keepout(b,[(14.5,12.5),(28.5,12.5),(28.5,22.5),(14.5,22.5)], 'Pico antenna cutout')
    rect(b,11,13.5,32,64.5)
    rect(b,48.96,18.73,69.28,39.05)
    # RCWL-1601 is 40x18mm; depth/height allowance remains a physical-fit check.
    rect(b,20,-15,60,5)
    text(b,'FRONT',40,10,1.2)
    text(b,'V2 DRAFT - NOT FOR FABRICATION',45,48,.8)
    text(b,'PICO USB / BOOTSEL: REAR',21.5,68,.8,p.Dwgs_User)
    text(b,'ANTENNA CUTOUT',21.5,11,.65,p.Dwgs_User)
    text(b,'PICO 2 W / USB v',21.5,39,.8)
    text(b,'PIN 1',33.3,63.6,.65)
    text(b,'PIN 40',8.5,63.2,.65)
    text(b,'TB6612FNG',59,41,.8)
    text(b,'VM',69.8,37.8,.65)
    text(b,'PWMA',48,37.8,.65)
    text(b,'LEFT',75,23.5,.75); text(b,'RIGHT',75,33.5,.75)
    text(b,'BAT +',65.8,54.5,.8); text(b,'GND',66,62,.7)
    text(b,'RCWL-1601 / 3V3',40,7,.7)
    for x,s in zip([45,41.27,38.73,35],['3V3','T','E','GND']):
        text(b,s,x,1.6,.5)
    text(b,'ON: 1-2 / OFF: 2-3',51,64,.8)
    text(b,'SW1: verify slider direction by continuity before labeling chassis',40,102,1,p.Dwgs_User)
    text(b,'RCWL-1601 FRONT / DEPTH ALLOWANCE TO VERIFY',40,-15,.75,p.Dwgs_User)
    for x1,y1,x2,y2,height in [(0,0,80,0,-26),(0,32.5,40,32.5,-9),
                              (80,0,80,65,-8),(40,0,40,32.5,5)]:
        d = p.PCB_DIM_ALIGNED(b)
        d.SetStart(v(x1,y1)); d.SetEnd(v(x2,y2)); d.SetHeight(p.FromMM(height))
        d.SetLayer(p.Dwgs_User); d.SetUnitsMode(p.DIM_UNITS_MODE_MM)
        d.SetTextSize(v(1,1)); d.SetTextThickness(p.FromMM(.12)); d.SetPrecision(1)
        d.Update(); b.Add(d)
    for i, note in enumerate([
        'ASSEMBLY STUDY - UNRELEASED / UNROUTED - print at 100% scale',
        'H1 at (40,32.5) mm from upper-left corner; single central mount.',
        '1 x 3.2 mm NPTH; 8 mm screw clearance BOTH sides; chassis must prevent rotation.',
        'Pico envelope 21 x 51 mm; rows 17.78 mm; USB exits REAR.',
        'Driver envelope 20.32 mm square; paired rows 15.24 mm.',
        'Sensor 40 x 18 mm, upright facing FRONT; centered at x = 40 mm.',
        'Sensor depth allowance and mating height require physical verification.',
        'SW1 K3-1391A-51: ON joins 1-2; OFF joins 2-3 (unused).',
        'Check underside solder tails, standoffs, antenna, BOOTSEL and USB cable.',
    ]):
        text(b,note,40,74+i*3,1,p.Dwgs_User)
    b.GetTitleBlock().SetTitle('V2 UNRELEASED placement study')
    b.GetTitleBlock().SetRevision('V2-DRAFT')
    p.SaveBoard(str(HERE/(NAME+'.kicad_pcb')),b)
    (HERE/'fp-lib-table').write_text('(fp_lib_table (version 7) (lib (name "V2") (type "KiCad") '
                                   '(uri "${KIPRJMOD}/V2.pretty") (options "") (descr "V2 local footprints")))\n')
    return fpmap


def make_project():
    data = json.loads((V1/(OLD+'.kicad_pro')).read_text())
    audit = {}
    for section, key, exclusions in [('board','design_settings','drc_exclusions'),('erc',None,'erc_exclusions')]:
        settings = data[section][key] if key else data[section]
        severity = settings.get('rule_severities',{})
        audit[section] = {'original_exclusions': settings.get(exclusions,[]),
                          'original_ignored_checks':[k for k,v in severity.items() if v=='ignore']}
        for k,vv in severity.items():
            if vv == 'ignore':
                severity[k] = 'warning'
        settings[exclusions] = []
    data['meta']['filename'] = NAME+'.kicad_pro'
    assignments = data['net_settings']['netclass_assignments'] = {}
    assignments.update({'/3V3':'Power','/GND':'Power', '/AO1_LEFT_MOTOR':'Motor', '/AO2_LEFT_MOTOR':'Motor', '/BO1_RIGHT_MOTOR':'Motor', '/BO2_RIGHT_MOTOR':'Motor'})
    for name in ['/VBAT_RAW','/VBAT_SW']:
        assignments[name] = 'Power'
    data['net_settings']['netclass_patterns'] = [{'netclass': cls, 'pattern': net} for net, cls in assignments.items()]
    # Existing widths are retained as editor defaults only, not load-qualified routing.
    project = json.dumps(data,indent=2).replace('"'+OLD+'.kicad_sch"', '"'+NAME+'.kicad_sch"')
    project = project.replace('"'+OLD+'"', '"'+NAME+'"')
    (HERE/(NAME+'.kicad_pro')).write_text(project+'\n')
    (HERE/'reports/inherited-check-audit.json').write_text(json.dumps(audit,indent=2)+'\n')


def hash_v1():
    return {str(f.relative_to(V1)):hashlib.sha256(f.read_bytes()).hexdigest()
            for f in sorted(V1.rglob('*')) if f.is_file()}


if __name__ == '__main__':
    before = json.loads((HERE/'reports/v1-sha256-before.json').read_text())
    assert hash_v1() == before, 'v1 differs from recorded baseline; stop before rebuilding'
    fpmap = make_board()
    make_schematic(fpmap)
    make_project()
    assert hash_v1() == before, 'v1 was changed'
    print('Created UNRELEASED v2 placement and schematic. v1 hashes unchanged.')
