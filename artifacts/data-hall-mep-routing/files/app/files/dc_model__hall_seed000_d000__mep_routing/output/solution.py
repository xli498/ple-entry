import sys, os, math, json, itertools, uuid, re
import ifcopenshell

OUT = sys.argv[1] if len(sys.argv) > 1 else "output/model.ifc"
f = ifcopenshell.file(schema="IFC4")
ids = itertools.count()
def guid():
    return ifcopenshell.guid.compress(uuid.uuid5(uuid.NAMESPACE_URL, "dcm-r2:%d" % next(ids)).hex)
def ent(t, **kw):
    return f.create_entity(t, **kw)
org = ent('IfcOrganization', Identification='DCM', Name='Data Hall Coordination')
person = ent('IfcPerson', Identification='DCM-COORD', FamilyName='Coordinator')
pa = ent('IfcPersonAndOrganization', ThePerson=person, TheOrganization=org)
app = ent('IfcApplication', ApplicationDeveloper=org, Version='1.0', ApplicationFullName='DCM route builder', ApplicationIdentifier='DCM')
own = ent('IfcOwnerHistory', OwningUser=pa, OwningApplication=app, ChangeAction='NOTDEFINED', CreationDate=1)

def lp(x=0, y=0, z=0):
    return ent('IfcAxis2Placement3D', Location=ent('IfcCartesianPoint', Coordinates=(float(x), float(y), float(z))))
def placement():
    return ent('IfcLocalPlacement', RelativePlacement=lp())
def poly(points):
    pts = [ent('IfcCartesianPoint', Coordinates=(float(x), float(y))) for x, y in points]
    pts.append(pts[0])
    return ent('IfcPolyline', Points=pts)
def shape_box(x, y, z, w, d, h):
    prof = ent('IfcArbitraryClosedProfileDef', ProfileType='AREA', OuterCurve=poly([(x,y),(x+w,y),(x+w,y+d),(x,y+d)]))
    solid = ent('IfcExtrudedAreaSolid', SweptArea=prof, Position=lp(0,0,z),
                ExtrudedDirection=ent('IfcDirection', DirectionRatios=(0.,0.,1.)), Depth=float(h))
    rep = ent('IfcShapeRepresentation', ContextOfItems=body, RepresentationIdentifier='Body',
              RepresentationType='SweptSolid', Items=[solid])
    return ent('IfcProductDefinitionShape', Representations=[rep])
def shape_cyl(x, y, z, r, h):
    prof = ent('IfcCircleProfileDef', ProfileType='AREA', Radius=float(r),
               Position=ent('IfcAxis2Placement2D', Location=ent('IfcCartesianPoint', Coordinates=(float(x), float(y)))))
    solid = ent('IfcExtrudedAreaSolid', SweptArea=prof, Position=lp(0,0,z),
                ExtrudedDirection=ent('IfcDirection', DirectionRatios=(0.,0.,1.)), Depth=float(h))
    rep = ent('IfcShapeRepresentation', ContextOfItems=body, RepresentationIdentifier='Body',
              RepresentationType='SweptSolid', Items=[solid])
    return ent('IfcProductDefinitionShape', Representations=[rep])
def pset(o, vals, name=None):
    if name is None:
        name = 'Pset_DCM_' + ('Service' if ('Service' in (o.Name or '') or o.is_a('IfcPipeSegment') or o.is_a('IfcCableCarrierSegment')) else 'Element')
    props=[]
    for k,v in vals.items():
        typ = 'IfcBoolean' if isinstance(v,bool) else 'IfcReal' if isinstance(v,float) else 'IfcInteger' if isinstance(v,int) else 'IfcLabel'
        props.append(ent('IfcPropertySingleValue', Name=k, NominalValue=ent(typ, wrappedValue=v)))
    ps=ent('IfcPropertySet', GlobalId=guid(), OwnerHistory=own, Name=name, HasProperties=props)
    ent('IfcRelDefinesByProperties', GlobalId=guid(), OwnerHistory=own, RelatedObjects=[o], RelatingPropertyDefinition=ps)
    return ps
def obj(t, name, x, y, z, w, d, h, otype=None, props=None):
    o=ent(t, GlobalId=guid(), OwnerHistory=own, Name=name, ObjectType=otype,
          ObjectPlacement=placement(), Representation=shape_box(x,y,z,w,d,h))
    if props: pset(o, props)
    return o

ctx=ent('IfcGeometricRepresentationContext', ContextIdentifier='Body', ContextType='Model',
        CoordinateSpaceDimension=3, Precision=1e-5, WorldCoordinateSystem=lp())
body=ent('IfcGeometricRepresentationSubContext', ContextIdentifier='Body', ContextType='Model',
         ParentContext=ctx, TargetView='MODEL_VIEW')
units=ent('IfcUnitAssignment', Units=[ent('IfcSIUnit', UnitType='LENGTHUNIT', Prefix='MILLI', Name='METRE')])
project=ent('IfcProject', GlobalId=guid(), OwnerHistory=own, Name='DCM Data Hall',
            RepresentationContexts=[ctx], UnitsInContext=units)
site=ent('IfcSite', GlobalId=guid(), OwnerHistory=own, Name='Data Hall Site', ObjectPlacement=placement(), CompositionType='ELEMENT')
bld=ent('IfcBuilding', GlobalId=guid(), OwnerHistory=own, Name='Hall 000', ObjectPlacement=placement(), CompositionType='ELEMENT')
storey=ent('IfcBuildingStorey', GlobalId=guid(), OwnerHistory=own, Name='Finished Floor / Plenum',
           ObjectPlacement=placement(), CompositionType='ELEMENT', Elevation=0.)
for a,b in ((project,site),(site,bld),(bld,storey)):
    ent('IfcRelAggregates', GlobalId=guid(), OwnerHistory=own, RelatingObject=a, RelatedObjects=[b])
W,D=27000,21000
hall=ent('IfcSpace', GlobalId=guid(), OwnerHistory=own, Name='Data Hall 1', ObjectPlacement=placement(),
         Representation=shape_box(0,0,0,W,D,3600), CompositionType='ELEMENT')
ent('IfcRelAggregates', GlobalId=guid(), OwnerHistory=own, RelatingObject=storey, RelatedObjects=[hall])
def add(o, pre=None):
    if pre is not None: o.PredefinedType=pre
    ent('IfcRelContainedInSpatialStructure', GlobalId=guid(), OwnerHistory=own, RelatedElements=[o], RelatingStructure=hall)
    return o
def box(cls, name, x, y, z, w, d, h, ot, pre=None, prop=None, ps=None):
    o=add(obj(cls,name,x,y,z,w,d,h,ot), pre)
    if prop: pset(o,prop,ps)
    return o
def standing(cls, name, x, y, w, d, h, facing, ot, pre=None, prop=None, ps=None):
    # local footprint is centred, so the drawing's facing rotation is about its centre
    o=box(cls,name,-w/2,-d/2,0,w,d,h,ot,pre,prop,ps)
    at=lp(x+w/2,y+d/2,0)
    at.Axis=ent('IfcDirection', DirectionRatios=(0.,0.,1.))
    at.RefDirection=ent('IfcDirection', DirectionRatios=(1. if facing=='NORTH' else -1.,0.,0.))
    o.ObjectPlacement.RelativePlacement=at
    return o

# Reconciled drawing literals: 27,000 x 21,000 hall, FFL 0, 35 mm floor panel,
# structural slab top -900, soffit +3600 and ceiling deflectors +3574.6.
box('IfcCovering','Raised access floor',0,0,-35,W,D,35,'RaisedFloor','FLOORING',
    {'TilePitch':600,'PanelThickness':35.},'Pset_DCM_RaisedFloor')
for i,(x,y) in enumerate(itertools.product([8400,16800,25200],[8400,16800]),1):
    box('IfcColumn','Column-%02d'%i,x-300,y-300,0,600,600,3600,'StructuralColumn','COLUMN')

# A-601 mixed bay sequences, with CRAH positions embedded in the bay runs.
bays=(
 '4C1 CU 3C1 N1 3C1 CU CA 6C1 SP CU 5C1',
 '4C1 CU 5C1 2N1 CU CA 7C1 SP CU 5C1',
 '3C1 CU 6C1 2O CU CA N1 4C1 CU SP C1 2O 3C1',
 '4C1 CU 3C1 2N1 2C1 CU CA 7C1 SP CU 5C1',
 '4C1 CU 5C1 N1 C1 CU CA 6C1 SP CU 5C1',
 '4C1 CU 5C1 2O CU CA 2N1 5C1 SP O CU 4C1')
rows={}; units_xy=[]
for rid,y,n,seq in zip('ABCDEF',[3000,6000,8400,11400,13800,16800],[22,23,18,23,22,20],bays):
    x=1800; xwest=1800; nr=nc=0; west_end=None
    face='SOUTH' if rid in 'ACE' else 'NORTH'
    for token in seq.split():
        if token=='CA':
            west_end=x; assert 1000 <= 11400-x <= 2300, (rid,x)
            x=11400; continue
        m=re.fullmatch(r'([0-9]*)(C1|N1|CU|SP|O)',token)
        count=int(m.group(1) or '1'); k=m.group(2); w=800 if k=='N1' else 600
        for _ in range(count):
            if k in ('C1','N1'):
                nr+=1
                standing('IfcFurniture',f'RACK-{rid}{nr:02d}',x,y-600,w,1200,2000,face,'Rack','USERDEFINED',
                         {'RowId':rid,'FacingDirection':face,'NominalWidth':w,'NominalDepth':1200,'RackUnits':42,
                          'Width':w,'Depth':1200,'Height':2000,'CabinetType':k},'Pset_DCM_Rack')
            elif k=='CU':
                nc+=1; name=f'CRAH-{rid}{nc:02d}'
                standing('IfcUnitaryEquipment',name,x,y-600,w,1200,2000,face,'CRAH','AIRHANDLER',
                         {'CoolingCapacityKw':50,'RowId':rid,'FacingDirection':face},'Pset_DCM_CRAH')
                units_xy.append((name,x+w/2,y))
            x+=w
    assert (nr,nc)==(n,3),(rid,nr,nc,n)
    rows[rid]=(y,xwest,west_end,x)
# Four perimeter CRAHs from M-101
for i,(x,y) in enumerate([(600,450),(9000,450),(16800,450),(25200,450)],1):
    name=f'CRAH-{i:02d}'
    standing('IfcUnitaryEquipment',name,x,0,1200,900,2000,'NORTH','CRAH','AIRHANDLER',
             {'CoolingCapacityKw':100,'FacingDirection':'NORTH'},'Pset_DCM_CRAH')
    units_xy.append((name,x+600,450))
# E-101 PDU blocks, front face at the served rack row.
for i,(x,y,rid) in enumerate(zip([21000,21600,21000,21600,21000,22200],[3000,6000,8400,11400,13800,16800],'ABCDEF'),1):
    face='SOUTH' if rid in 'ACE' else 'NORTH'
    base=y-600 if face=='SOUTH' else y+600-813
    standing('IfcElectricDistributionBoard',f'PDU-{i:02d}',x,base,762,813,1959,face,'PDU','DISTRIBUTIONBOARD',
             {'ServedRow':rid,'RatedKVA':225,'FacingDirection':face},'Pset_DCM_PDU')
# A-602 containment roofs and doors, four panels and their actual footprints.
kit_spans={}
for tag,(r1,r2,y) in {'BC':('B','C',7200),'DE':('D','E',12600)}.items():
    starts=(1800,11400); ends=(10200,19800); kit_spans[tag]=list(zip(starts,ends))
    for j,(a,b) in enumerate(kit_spans[tag],1):
        box('IfcCovering',f'CAC-{tag}-Roof-{j}',a,y-700,2000,b-a,1400,55.5,'ContainmentRoof','CEILING',
            {'Kit':tag,'RoofWidth':1400.,'Underside':2000.},'Pset_DCM_Containment')
        for end,x in (('West',a-60),('East',b)):
            box('IfcBuildingElementProxy',f'CAC-{tag}-{j}-{end}-Door',x,y-600,0,60,1200,2055.5,'ContainmentDoor',
                prop={'Kit':tag,'PanelThickness':60},ps='Pset_DCM_Containment')

# F-101: 63 ceiling heads plus 16 contained-aisle heads; deflector is at the low face.
def head(name,x,y,z):
    h=ent('IfcFireSuppressionTerminal',GlobalId=guid(),OwnerHistory=own,Name=name,ObjectType='SprinklerHead',
          ObjectPlacement=placement(),Representation=shape_cyl(x,y,z,42,25.4 if z>3000 else 110),PredefinedType='SPRINKLER')
    pset(h,{'DeflectorElevation':z,'RequiredClearBelow':460.},'Pset_DCM_Sprinkler')
    return add(h)
for y in range(1500,19501,3000):
    for x in range(1500,25501,3000):
        dx,dy={(16500,16500):(-75,0),(25500,16500):(0,-75)}.get((x,y),(0,0))
        head(f'Sprinkler-Ceil-{x}-{y}',x+dx,y+dy,3574.6)
for y,tag in ((7200,'BC'),(12600,'DE')):
    for x in (2300,4750,7225,9680,11900,14380,16850,19300):
        head(f'Sprinkler-Aisle-{tag}-{x}',x,y,1890)

# Services. Electrical is in the permitted under-floor plenum, with 318 mm
# tier separation. CHW uses two separate insulated DN100 coordination envelopes.
def route(kind,label,x,y,w,d):
    z,h={'TRAY':(-195.,127.),'BUSWAY':(-660.,147.),'CHW':(2635.,168.3)}[kind]
    cls='IfcPipeSegment' if kind=='CHW' else 'IfcCableCarrierSegment'
    pre={'TRAY':'CABLETRAYSEGMENT','BUSWAY':'CABLELADDERSEGMENT','CHW':'RIGIDSEGMENT'}[kind]
    props={'Service':kind,'Length':float(max(w,d)),'Elevation':float(z+h/2)}
    if kind=='CHW': props.update({'OutsideInsulatedDiameter':168.3,'InsulationThickness':25.4})
    return box(cls,f'{kind}-{label}',x,y,z,w,d,h,kind,pre,props,'Pset_DCM_Service')
def tree(kind,xc,width,legs):
    half=width/2.; ys=[y for _,y,_ in legs]
    a,b=min(ys+[9900.])-half,max(ys+[9900.])+half
    route(kind,'Spine',xc-half,a,width,b-a)
    route(kind,'Drawing-Entry',0,9900-half,xc-half,width)
    for name,y,end in legs:
        route(kind,name,xc+half,y-half,end-(xc+half),width)
# The three row corridors run longitudinally across each rack band's mixed sequence.
tree('TRAY',1450.,683.,[(n,y,20000.) for n,y in (('Rows-AB',4500.),('Rows-CD',9900.),('Rows-EF',15300.))])
tree('BUSWAY',1450.,128.,[(f'Rows-{n}',y,end) for n,y,end in (('AB',4500.,22100.),('CD',9900.,22100.),('EF',15300.,22700.))])
# Separate supply/return plan legs at +2635..+2803.3, below the ceiling heads.
h=84.15; xS=1675.; yS=9790.; ysupply=[('CRAH-Gallery',450.,26000.)]
for rid,(y,_,_,xe) in rows.items(): ysupply.append((f'Row-{rid}',y-740.,xe))
route('CHW','Supply-Entry',0.,yS-h,xS-h,2*h)
route('CHW','Supply-Spine',xS-h,450.-h,2*h,ysupply[-1][1]-450.+2*h)
for rid,y,xe in ysupply: route('CHW',f'Supply-{rid}',xS+h,y-h,xe-xS-h,2*h)
xR=20450.; xlead=315.; yR=10010.; yN=17540.
return_branches=[('CRAH-Gallery',1250.,1800.)]
for rid,(y,_,_,_) in rows.items():
    if rid=='F': continue
    starts=[x for name,x,_ in units_xy if name.startswith('CRAH-'+rid)]
    return_branches.append((f'Row-{rid}',y+740.,min(starts)))
route('CHW','Return-Entry',0.,yR-h,xlead-h,2*h)
route('CHW','Return-West-Bypass',xlead-h,yR-h,2*h,yN-yR+2*h)
route('CHW','Return-North-Crossing',xlead+h,yN-h,xR-xlead-2*h,2*h)
route('CHW','Return-Spine',xR-h,1250.-h,2*h,yN-1250.+2*h)
for rid,y,xe in return_branches: route('CHW',f'Return-{rid}',xe,y-h,xR-h-xe,2*h)
route('CHW','Return-CRAH-04-Spur',xR+h,1250.-h,25900.-xR-h,2*h)

# Diagnostic data is attached to every route element; no geometry is dependent on this log.
for o in [x for x in f.by_type('IfcPipeSegment')+f.by_type('IfcCableCarrierSegment') if x.Name.startswith(('TRAY-','BUSWAY-','CHW-'))]:
    service = 'CHW' if o.is_a('IfcPipeSegment') else ('TRAY' if o.Name.startswith('TRAY-') else 'BUSWAY')
    length = float(next((p.NominalValue.wrappedValue for ps in o.IsDefinedBy if ps.is_a('IfcRelDefinesByProperties') for p in ps.RelatingPropertyDefinition.HasProperties if p.Name=='Length'),0.))
    under = length if service in ('TRAY','BUSWAY') else 0.
    over = length if service == 'CHW' else 0.
    pset(o,{'RouteService':service,'AboveFinishedFloor':service=='CHW','ClearHeightBand':False,
            'UnderFloorLength':under,'OverheadLength':over,'TierElevation':float(-131.5 if service=='TRAY' else (-586.5 if service=='BUSWAY' else 2719.15))},
         'Pset_DCM_RouteDiagnostics')

# Freeze deterministic file metadata and the optional drawing reconciliation receipt.
os.makedirs(os.path.dirname(os.path.abspath(OUT)),exist_ok=True)
f.header.file_name.name='Data-Hall-1-R2.ifc'; f.header.file_name.time_stamp='2026-12-01T00:00:00'
try:
    with open(os.path.join(os.path.dirname(os.path.abspath(OUT)),'reconciliation.json'),'w') as q:
        json.dump({'units':'millimetres','hall':[27000,21000],
                   'sourceSheets':['A-101','A-301','A-601','A-602','M-101','E-101','F-101'],
                   'applied':{'floor_panel':35.,'structural_slab_top':-900.,'soffit':3600.,'deflector':3574.6,
                              'headroom':2600.,'sprinkler_clearance':460.,'tray_envelope':[683.,127.],
                              'busway_envelope':[128.,147.],'chw_coordination_od':168.3,
                              'chw_insulation':25.4,'service_entries':{'west_wall_y':9900.},
                              'tiers':{'TRAY':[-195.,-68.],'BUSWAY':[-660.,-513.],'CHW':[2635.,2803.3]}}},q,indent=2)
except OSError: pass
f.write(OUT)
