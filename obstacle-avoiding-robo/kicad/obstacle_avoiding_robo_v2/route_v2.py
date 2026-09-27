#!/usr/bin/env python3
"""Deterministic two-layer draft router; run with KiCad bundled Python.

Uses conservative raster clearance and final KiCad DRC as the authority.
Replaces only v2 routing and copper pours, preserving the placement project.
"""
from pathlib import Path
import heapq, math, time, json
import pcbnew as p
from build_v2 import HERE, NAME, hash_v1, v

STEP=.2
NX,NY=401,326
N=NX*NY
CLEAR=.30 # Above 0.20 mm board minimum, plus raster rounding allowance.
B=p.LoadBoard(str(HERE/(NAME+'.kicad_pcb')))
PADS=[(fp.GetReference(),pad) for fp in B.GetFootprints() for pad in fp.Pads()]
TRACKS=[]

def mm(x):return p.ToMM(x)
def pos(pad):return mm(pad.GetPosition().x),mm(pad.GetPosition().y)
def idx(x,y):return round(y/STEP)*NX+round(x/STEP)
def point(i):return (i%N%NX)*STEP,(i%N//NX)*STEP

def stamp_rect(grid,x1,y1,x2,y2):
    a=max(0,math.floor(x1/STEP));z=min(NX-1,math.ceil(x2/STEP))
    for y in range(max(0,math.floor(y1/STEP)),min(NY-1,math.ceil(y2/STEP))+1):
        grid[y*NX+a:y*NX+z+1]=b'\1'*(z-a+1)

def stamp_line(grid,a,b,r):
    x1,y1=a;x2,y2=b;dx=x2-x1;dy=y2-y1;d=dx*dx+dy*dy
    for y in range(max(0,math.floor((min(y1,y2)-r)/STEP)),min(NY-1,math.ceil((max(y1,y2)+r)/STEP))+1):
        yy=y*STEP
        for x in range(max(0,math.floor((min(x1,x2)-r)/STEP)),min(NX-1,math.ceil((max(x1,x2)+r)/STEP))+1):
            xx=x*STEP;t=max(0,min(1,((xx-x1)*dx+(yy-y1)*dy)/d)) if d else 0
            if (xx-x1-t*dx)**2+(yy-y1-t*dy)**2<=r*r:grid[y*NX+x]=1

def obstacles(net,width):
    g=[bytearray(N),bytearray(N)];r=width/2+CLEAR+.15
    for grid in g:
        stamp_rect(grid,0,0,80,r+.25);stamp_rect(grid,0,65-r-.25,80,65)
        stamp_rect(grid,0,0,r+.25,65);stamp_rect(grid,80-r-.25,0,80,65)
        stamp_rect(grid,14.5-r,12.5-r,28.5+r,22.5+r)
        stamp_line(grid,(40,32.5),(40,32.5),4+width/2+.15)
    for ref,pad in PADS:
        if ref=='H1' or pad.GetNetname()==net:continue
        x,y=pos(pad); sx,sy=mm(pad.GetSize().x),mm(pad.GetSize().y)
        if abs(pad.GetOrientationDegrees())%180==90:sx,sy=sy,sx
        # Conservative bounding rectangles also cover rounded, oval and circular pads.
        for grid in g:stamp_rect(grid,x-sx/2-r,y-sy/2-r,x+sx/2+r,y+sy/2+r)
    for tn,a,b,w,layer in TRACKS:
        if tn==net:continue
        for lay in ([0,1] if layer==2 else [layer]):stamp_line(g[lay],a,b,(w+width)/2+CLEAR+.15)
    return g

MOVES=[(-1,0,10),(1,0,10),(0,-1,10),(0,1,10),(-1,-1,14),(1,-1,14),(-1,1,14),(1,1,14)]
def route(a,b,net,width):
    g=obstacles(net,width);start=idx(*a);target=idx(*b)
    tx,ty=target%NX,target//NX
    def h(i):
        x,y=i%N%NX,i%N//NX;dx,dy=abs(x-tx),abs(y-ty)
        return 10*max(dx,dy)+4*min(dx,dy)
    # Both endpoints are plated through holes.
    costs={start:0,start+N:0};parents={};q=[(h(start),0,start),(h(start),0,start+N)]
    seen=set();end=None
    while q:
        _,cost,u=heapq.heappop(q)
        if u in seen:continue
        seen.add(u)
        lay=u//N;j=u%N;x=j%NX;y=j//NX
        if j==target:end=u;break
        for dx,dy,dc in MOVES:
            xx,yy=x+dx,y+dy
            if not (0<=xx<NX and 0<=yy<NY):continue
            k=j+dx+dy*NX
            if g[lay][k]:continue
            if dx and dy and (g[lay][j+dx] or g[lay][j+dy*NX]):continue
            vv=k+lay*N;nc=cost+dc
            if nc<costs.get(vv,10**12):costs[vv]=nc;parents[vv]=u;heapq.heappush(q,(nc+h(vv),nc,vv))
        # Via diameter 0.8 mm; wide tracks already impose a larger envelope.
        other=1-lay;vv=j+other*N
        if not g[other][j] and not g[lay][j]:
            # Require local neighborhood clear for the via when signal is narrow.
            rad=math.ceil(max(0,(.8-width)/2)/STEP)
            if all(0<=x+dx<NX and 0<=y+dy<NY and not g[l][j+dx+dy*NX]
                   for l in (0,1) for dx in range(-rad,rad+1) for dy in range(-rad,rad+1)):
                nc=cost+300
                if nc<costs.get(vv,10**12):costs[vv]=nc;parents[vv]=u;heapq.heappush(q,(nc+h(vv),nc,vv))
    if end is None:raise RuntimeError(f'No route {net} {a} -> {b}; visited {len(seen)}')
    path=[end]
    while path[-1] in parents:path.append(parents[path[-1]])
    path.reverse()
    # Collapse collinear grid segments; retain all layer changes.
    pts=[(a,path[0]//N)]
    for n,u in enumerate(path):
        if n==0 or n==len(path)-1 or u//N!=path[n-1]//N or u//N!=path[n+1]//N or u-path[n-1]!=path[n+1]-u:
            pts.append((point(u),u//N))
    pts.append((b,path[-1]//N))
    for (aa,la),(bb,lb) in zip(pts,pts[1:]):
        if la!=lb:
            via=p.PCB_VIA(B);via.SetPosition(v(*aa));via.SetWidth(p.FromMM(.8));via.SetDrill(p.FromMM(.4));via.SetViaType(p.VIATYPE_THROUGH);via.SetLayerPair(p.F_Cu,p.B_Cu);via.SetNet(B.FindNet(net));B.Add(via)
            TRACKS.append((net,aa,aa,.8,2))
        elif math.dist(aa,bb)>.001:
            t=p.PCB_TRACK(B);t.SetStart(v(*aa));t.SetEnd(v(*bb));t.SetWidth(p.FromMM(width));t.SetLayer(p.F_Cu if la==0 else p.B_Cu);t.SetNet(B.FindNet(net));B.Add(t)
            TRACKS.append((net,aa,bb,width,la))
    print(net,a,b,'width',width,'nodes',len(seen),'vias',sum(la!=lb for (_,la),(_,lb) in zip(pts,pts[1:])),flush=True)

if __name__=='__main__':
    before=hash_v1()
    for t in list(B.GetTracks()):B.Delete(t)
    for z in list(B.Zones()):
        if not z.GetIsRuleArea():B.Delete(z)
    nets={}
    for ref,pad in PADS:
        net=pad.GetNetname()
        if net and not net.startswith('unconnected-'):nets.setdefault(net,[]).append(pos(pad))
    order=['/GPIO16_TRIG','/GPIO17_ECHO','/VBAT_RAW','/VBAT_SW','/AO1_LEFT_MOTOR','/AO2_LEFT_MOTOR','/BO1_RIGHT_MOTOR','/BO2_RIGHT_MOTOR','/3V3']
    order += sorted(n for n in nets if n.startswith('/GPIO') and n not in order)
    # Ground is joined with solid planes after signal and supply routing.
    for net in order:
        pads=nets.get(net,[])
        if len(pads)<2:continue
        connected=[pads[0]];todo=pads[1:]
        while todo:
            a,b=min(((a,b) for a in connected for b in todo),key=lambda ab:math.dist(*ab))
            width=2.0 if net.startswith('/VBAT') else 1.2 if 'MOTOR' in net else .6 if net=='/3V3' else .3
            if net=='/VBAT_SW' and (a[0]==12.61 or b[0]==12.61):width=1.0
            if (net=='/VBAT_SW' and b[0]==12.61) or (net=='/3V3' and b[0]==12.61):
                # Short low-current neck through the Pico's right socket row.
                # Exact half-pitch crossing leaves >=0.27 mm to adjacent pads.
                yy=59.32 if net=='/VBAT_SW' else 51.70
                right,left=(32.4,yy),(28.4,yy)
                route(a,right,net,width)
                t=p.PCB_TRACK(B);t.SetStart(v(*right));t.SetEnd(v(*left));t.SetWidth(p.FromMM(.3));t.SetLayer(p.B_Cu);t.SetNet(B.FindNet(net));B.Add(t)
                TRACKS.append((net,right,left,.3,1))
                # The waypoint endpoints aren't plated pads: explicitly join layers.
                for pt in [right,left]:
                    via=p.PCB_VIA(B);via.SetPosition(v(*pt));via.SetWidth(p.FromMM(.8));via.SetDrill(p.FromMM(.4));via.SetViaType(p.VIATYPE_THROUGH);via.SetLayerPair(p.F_Cu,p.B_Cu);via.SetNet(B.FindNet(net));B.Add(via)
                    TRACKS.append((net,pt,pt,.8,2))
                route(left,b,net,width)
            else:route(a,b,net,width)
            connected.append(b);todo.remove(b)
    # Distributed ground stitching joins regions separated by signal routing.
    g=obstacles('/GND',.8)
    for x in range(6,77,10):
        for y in range(8,63,9):
            j=idx(x,y)
            if any(grid[j] for grid in g):continue
            if any(math.dist((x,y),pos(pad))<1.8 for _,pad in PADS):continue
            via=p.PCB_VIA(B);via.SetPosition(v(x,y));via.SetWidth(p.FromMM(.8));via.SetDrill(p.FromMM(.4))
            via.SetViaType(p.VIATYPE_THROUGH);via.SetLayerPair(p.F_Cu,p.B_Cu);via.SetNet(B.FindNet('/GND'));B.Add(via)
    for layer in [p.F_Cu,p.B_Cu]:
        z=p.ZONE(B);z.SetLayer(layer);z.SetNet(B.FindNet('/GND'));z.SetLocalClearance(p.FromMM(.3));z.SetThermalReliefGap(p.FromMM(.3));z.SetThermalReliefSpokeWidth(p.FromMM(.6));z.SetPadConnection(p.ZONE_CONNECTION_FULL);z.SetIslandRemovalMode(p.ISLAND_REMOVAL_MODE_ALWAYS)
        poly=p.VECTOR_VECTOR2I()
        for x,y in [(.5,.5),(79.5,.5),(79.5,64.5),(.5,64.5)]:poly.append(v(x,y))
        z.AddPolygon(poly);B.Add(z)
    for drawing in B.GetDrawings():
        if isinstance(drawing,p.PCB_TEXT):
            drawing.SetText(drawing.GetText().replace('ASSEMBLY STUDY - UNRELEASED / UNROUTED - print at 100% scale','ROUTED PROTOTYPE - BENCH TESTS PENDING - print at 100% scale'))
    B.GetTitleBlock().SetTitle('V2 routed prototype - bench validation pending')
    filler=p.ZONE_FILLER(B);filler.Fill(B.Zones())
    p.SaveBoard(str(HERE/(NAME+'.kicad_pcb')),B)
    assert before==hash_v1()
    print('Routing and ground fills saved; DRC required.',flush=True)
