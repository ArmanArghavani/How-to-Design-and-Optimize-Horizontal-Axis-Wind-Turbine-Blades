"""Run with Python 3, Playwright and Chromium. Tests equations, not physical performance."""
from collections import Counter
from itertools import combinations_with_replacement
from math import pi, hypot, isclose, prod
from pathlib import Path
from shutil import which
from playwright.sync_api import sync_playwright

def close(a,b):
    assert isclose(a,b,rel_tol=1e-8,abs_tol=1e-8), (a,b)

with sync_playwright() as pw:
    browser=pw.chromium.launch(executable_path=which('chromium'))
    page=browser.new_page()
    errors=[]
    page.on('pageerror',lambda e: errors.append(str(e)))
    page.set_content(Path(__file__).with_name('blade-lab.html').read_text())
    def setup(**changes):
        return page.evaluate("""changes=>{
          for(const [id,v] of Object.entries(changes)){
            $(id)[typeof v==='boolean'?'checked':'value']=v
          }
          calculate()
          return valid?{R,extent,rows:rows.map(({r,c,W,re,phi,beta})=>[r,c,W,re,phi,beta])}:null
        }""",changes)
    manual=setup(shape='Manual',diam=550.82,block=30)
    assert abs(manual['R']-275)<.01
    close(manual['rows'][round(.675*(len(manual['rows'])-1))][1],33)
    page.click('#reset')
    data=setup()
    assert '1.213 W' in page.inner_text('#electric')
    setup(load=15)
    assert '1.213 W' not in page.inner_text('#electric')
    page.click('#reset')
    from tempfile import TemporaryDirectory
    with TemporaryDirectory() as folder:
        for mode in ['Auto','Manual']:
            setup(shape=mode)
            with page.expect_download() as download:
                page.click('#step')
            path=Path(folder)/(mode+'.step')
            download.value.save_as(path)
            assert 'MANIFOLD_SOLID_BREP' in path.read_text()
            try:
                from OCP.STEPControl import STEPControl_Reader
            except ImportError:
                print('Install cadquery-ocp for optional solid validation')
                continue
            from OCP.BRepCheck import BRepCheck_Analyzer
            from OCP.TopAbs import TopAbs_SOLID
            from OCP.BRepGProp import BRepGProp
            from OCP.GProp import GProp_GProps
            reader=STEPControl_Reader()
            reader.ReadFile(str(path))
            assert reader.TransferRoots()==1
            solid=reader.OneShape()
            assert solid.ShapeType()==TopAbs_SOLID and BRepCheck_Analyzer(solid).IsValid()
            props=GProp_GProps()
            BRepGProp.VolumeProperties_s(solid,props,1e-6)
            assert props.Mass()>0
            print(mode,'STEP volume (mm³)',props.Mass())
    page.click('#reset')
    close(data['extent'],914.4*(.1/pi)**.5)
    radius=data['R']/1000
    for r,c,W,re,phi,beta in data['rows']:
        close(W,hypot(10/3,20*r/data['R']))
        close(phi-beta,pi/36)
        assert re==round(1.225*W*c/.018)
        ideal=4*pi*r*25*2/9/(3*.5*W**2*.8*(20*r/data['R']/W))
        close(c,((.22*data['R'])**-12+(1.5*r)**-12+ideal**-12)**(-1/12))
    n=len(data['rows'])-1
    assert n>=80
    def deviation(intervals):
        def section(i):
            r=25+(data['R']-25)*i/intervals
            U=20*r/data['R']
            W=hypot(U,10/3)
            ideal=4*pi*r*25*2/9/(3*.5*W*U*.8)
            return ((.22*data['R'])**-12+(1.5*r)**-12+ideal**-12)**(-1/12)
        return max(abs(section(i+.5)-(section(i)+section(i+1))/2) for i in range(intervals))
    print('Chord midpoint errors (mm)',[(i,deviation(i)) for i in [40,80,160,320,640]])
    assert deviation(n)<=.005 and deviation(n//2)>.005
    P=.25*.5*1.225*pi*radius**2*125
    N=60*20/(2*pi*radius)
    results=page.evaluate('([P,N])=>match(P,N)',[P,N])
    # Independent solution in generator RPM using shaft torque and motor torque.
    for j,result in enumerate(results):
        best=0
        for teeth in combinations_with_replacement(range(21,81),j):
            g=prod(teeth)/20**j
            # Divide shaft power by rotor RPM, cancel angular conversion.
            n=(2*P/N)/(P/N**2+g**2/(500**2*12*.92**j))
            rpm=n*g
            if rpm<=5000 and rpm/6000<=1:
                best=max(best,rpm)
        close(result['rpm'] if result else 0,best)
        if result:
            close(result['shaft']*.92**j,result['watts']+2*result['I']**2)
    text=page.evaluate('mesh()')
    pts=[tuple(map(float,line.split()[1:])) for line in text.splitlines() if line.startswith('vertex')]
    edges=Counter()
    for a,b,c in zip(pts[::3],pts[1::3],pts[2::3]):
        edges.update([(a,b),(b,c),(c,a)])
    assert len(pts)==(240*(len(data['rows'])-1)+236)*3 and all(count==edges[b,a]==1 for (a,b),count in edges.items())
    close(max(hypot(x,z) for x,y,z in pts),data['extent'])
    page.select_option('#units','si')
    close(float(page.input_value('#flow')),7995*.0004719474432)
    # Linear wall ramps of 100 mm each give 0.4 m effective width.
    result=setup(width=500,height=500,flow=.8,block=100)
    close(result['extent'],140)
    assert setup(flow=2) is None and page.is_disabled('#stl') and page.is_disabled('#step')
    close(setup(units='unknown',mapped=True,band=120)['extent'],120)
    assert setup(band=230) is None
    close(setup(setup='open',mapped=False,units='si',flow=5*pi*.15**2)['extent'],110)
    close(setup(units='unknown')['extent'],190)
    page.click('#reset')
    assert setup(limit=1) and 'No tested' in page.inner_text('#drive')
    page.click('#reset')
    page.set_viewport_size({'width':375,'height':800})
    assert page.evaluate('document.documentElement.scrollWidth')<=375
    assert not errors,errors
    print('Passed geometry, flow, gearing, energy, mesh, limits and mobile checks.')
    print('Default RPM and watts',[(round(v['rpm']),round(v['watts'],3)) if v else None for v in results])
    browser.close()
