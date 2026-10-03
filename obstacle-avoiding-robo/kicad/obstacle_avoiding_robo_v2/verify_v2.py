#!/usr/bin/env python3
"""Check the draft's fixed geometry, schematic nets, drill data and v1 hashes.

Passing these invariants does NOT waive ERC/DRC or physical release checks.
"""
from pathlib import Path
import collections
import hashlib
import json
import math
import re
import xml.etree.ElementTree as ET
import pcbnew as p
from build_v2 import HERE, V1, NAME, HOLES, hash_v1


def mm(v):
    return p.ToMM(v)


def near(a,b):
    assert abs(a-b)<.002, (a,b)


def xy(pad):
    return (mm(pad.GetPosition().x),mm(pad.GetPosition().y))


if __name__ == '__main__':
    before = json.loads((HERE/'reports/v1-sha256-before.json').read_text())
    after = hash_v1()
    assert before==after, 'Original v1 files changed'
    b = p.LoadBoard(str(HERE/(NAME+'.kicad_pcb')))
    project=(HERE/(NAME+'.kicad_pro')).read_text()
    assert '"obstacle_avoiding_robo.kicad_sch"' not in project
    corners={(mm(pt.x),mm(pt.y)) for item in b.GetDrawings() if item.GetLayer()==p.Edge_Cuts
             for pt in (item.GetStart(),item.GetEnd())}
    assert corners=={(0,0),(80,0),(80,65),(0,65),(14.5,12.5),(28.5,12.5),(28.5,22.5),(14.5,22.5)},corners
    holes=[]
    for ref,center in HOLES.items():
        fp=b.FindFootprintByReference(ref)
        assert fp is not None
        pad=list(fp.Pads())[0]
        assert pad.GetAttribute()==p.PAD_ATTRIB_NPTH
        assert not pad.GetNetname()
        near(mm(pad.GetDrillSize().x),3.2); near(mm(pad.GetDrillSize().y),3.2)
        for a,c in zip(xy(pad),center): near(a,c)
        # Any electrical pad must stay outside the screw disk, including its radius.
        for other in b.GetFootprints():
            if other.GetReference().startswith('H'): continue
            for op in other.Pads():
                near_distance=math.dist(center,xy(op))-max(mm(op.GetSize().x),mm(op.GetSize().y))/2
                assert near_distance>=4, (ref,other.GetReference(),op.GetNumber(),near_distance)
        holes.append({'reference':ref,'center_mm':center,'drill_mm':3.2,'plated':False,'clearance_diameter_mm':8})
    # Check module bodies (not just socket courtyards) against screw heads.
    envelopes={'Pico':(11,13.5,32,64.5),'driver':(48.96,18.73,69.28,39.05),
               'sensor_projected_allowance':(20,-15,60,5), 'SW1':(41.2,55.7,60.8,62.3)}
    for label,(x1,y1,x2,y2) in envelopes.items():
        for ref,(x,y) in HOLES.items():
            distance=math.hypot(max(x1-x,0,x-x2),max(y1-y,0,y-y2))
            assert distance>=4, (label,ref,distance)
    # Matched physical pin rows: first pin of one socket aligns with last of the other.
    for a,c,count,spacing in [('J1','J2',20,17.78),('J3','J4',8,15.24)]:
        fa,fc=b.FindFootprintByReference(a),b.FindFootprintByReference(c)
        pa,pb=xy(fa.FindPadByNumber('1')),xy(fc.FindPadByNumber(str(count) if count==20 else '1'))
        near(abs(pa[0]-pb[0]),spacing); near(pa[1],pb[1])
    # Physical pin numbering must agree with the wired socket orientation,
    # not merely with another copy of the silkscreen coordinates.
    labels={}
    for item in b.GetDrawings():
        if isinstance(item,p.PCB_TEXT): labels.setdefault(item.GetText(),[]).append(item)
    for name,ref,n in [('P1','J1','1'),('P20','J1','20'),('P21','J2','1'),('P40','J2','20')]:
        assert len(labels.get(name,[]))==1, name
        mark=labels[name][0];pad=b.FindFootprintByReference(ref).FindPadByNumber(n)
        near(xy(mark)[1],xy(pad)[1])
        assert mark.GetLayer()==p.F_SilkS
        assert (xy(mark)[0]>xy(pad)[0]) if ref=='J1' else (xy(mark)[0]<xy(pad)[0])
    assert len(labels.get('Pico 2W USB end',[]))==1
    assert xy(labels['Pico 2W USB end'][0])[1]>xy(labels['P1'][0])[1]
    assert 'PICO FRONT END' not in labels
    sw=b.FindFootprintByReference('SW1')
    assert sw.GetFPIDAsString()=='V2:SW_Hroparts_K3-1391A-51'
    for n,x in [('1',46.3),('2',51),('3',55.7)]:
        pad=sw.FindPadByNumber(n); near(xy(pad)[0],x); near(xy(pad)[1],59)
        near(mm(pad.GetDrillSize().x),1.2); near(mm(pad.GetDrillSize().y),2.4)
    assert {fp.GetReference() for fp in b.GetFootprints() if fp.GetReference().startswith('H')}=={'H1'}
    j8=b.FindFootprintByReference('J8')
    near(sum(xy(pad)[0] for pad in j8.Pads())/4,40)
    near(xy(j8.FindPadByNumber('1'))[0],43.81)
    near(xy(j8.FindPadByNumber('4'))[0],36.19)
    assert 'PinSocket_1x04' in j8.GetFPIDAsString()
    nets=ET.parse(HERE/'reports/netlist.xml').getroot().findall('./nets/net')
    mapping={net.attrib['name']:{(n.attrib['ref'],n.attrib['pin']) for n in net.findall('node')} for net in nets}
    expected={'/VBAT_RAW':{('J7','1'),('SW1','2')},
              '/VBAT_SW':{('SW1','1'),('J3','1'),('J2','19')},
              '/3V3':{('J2','16'),('J3','2'),('J8','1')},
              '/GPIO16_TRIG':{('J2','1'),('J8','2')},
              '/GPIO17_ECHO':{('J2','2'),('J8','3')},
              '/GPIO12_STBY':{('J1','16'),('J4','4')},
              '/GPIO13_AIN2':{('J1','17'),('J4','2')},
              '/GPIO14_AIN1':{('J1','19'),('J4','3')},
              '/GPIO15_PWMA':{('J1','20'),('J4','1')},
              '/GPIO6_BIN2':{('J1','9'),('J4','6')},
              '/GPIO7_BIN1':{('J1','10'),('J4','5')},
              '/GPIO8_PWMB':{('J1','11'),('J4','7')}}
    assert b.FindFootprintByReference('D1') is None
    assert '/PICO_VSYS' not in mapping
    assert all(ref != 'D1' for nodes in mapping.values() for ref,pin in nodes)
    for name,nodes in expected.items(): assert mapping[name]==nodes,(name,mapping[name])
    for name,nodes in mapping.items():
        for ref,pin in nodes:
            assert b.FindFootprintByReference(ref).FindPadByNumber(pin).GetNetname()==name,(ref,pin,name)
    npth=(HERE/'review_outputs/drill'/f'{NAME}-NPTH.drl').read_text()
    assert 'FileFunction,NonPlated' in npth and 'T1C3.200' in npth
    drill_points={(float(x),-float(y)) for x,y in re.findall(r'^X([-\d.]+)Y([-\d.]+)$',npth,re.M)}
    assert drill_points==set(HOLES.values()),drill_points
    pth=(HERE/'review_outputs/drill'/f'{NAME}-PTH.drl').read_text()
    assert 'FileFunction,Plated' in pth and 'C3.200' not in pth
    assert 'T3C1.200' in pth
    slots=re.findall(r'^X([-\d.]+)Y([-\d.]+)G85X([-\d.]+)Y([-\d.]+)$',pth,re.M)
    assert len(slots)==3, slots
    for (x1,y1,x2,y2),x in zip(slots,[46.3,51,55.7]):
        near(float(x1),x); near(float(x2),x)
        near(float(y1),-58.4); near(float(y2),-59.6)
    drc=json.loads((HERE/'reports/drc.json').read_text())
    summary={key:dict(collections.Counter(item['type'] for item in drc[key]))
             for key in ['violations','unconnected_items','schematic_parity']}
    assert not drc['violations'], summary
    assert not drc['unconnected_items'], summary
    assert not drc['schematic_parity'], summary
    report={'status':'DRAFT - NOT RELEASED','fixed_invariants':'PASS',
            'v1_files_unchanged':len(after),'board_dimensions_mm':[80,65],
            'holes':holes,'mounting_center_mm':[40,32.5],
            'paired_socket_spacing_mm':{'Pico':17.78,'TB6612FNG':15.24},
            'power_topology_and_firmware_gpio_map':'PASS',
            'sensor':'Adafruit 4007 RCWL-1601 on Pico 3V3, forward-facing vertical socket',
            'schematic_pcb_pad_nets':'PASS for every populated footprint',
            'drc':summary,'physical_fit':'User confirmed updated physical fit on 2026-10-02; detailed measurements not recorded',
            'bench_tests':'NOT PERFORMED',
            'power_topology':'No D1; VBAT_SW directly joins Pico VSYS and motor VM',
            'usb_programming':'Unplug battery; USB energizes VM even with SW1 OFF; disconnect motors',
            'release_blockers':['SW1 DC motor-load validation and current-qualified routing review pending',
                               'Separate battery-only and USB-only power, thermal and firmware tests not performed']}
    (HERE/'reports/verification.json').write_text(json.dumps(report,indent=2)+'\n')
    (HERE/'reports/v1-sha256-after.json').write_text(json.dumps(after,indent=2)+'\n')
    print(json.dumps(report,indent=2))
