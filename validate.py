"""Run with Python 3, Playwright and Chromium. Tests equations, not physical performance."""
from collections import Counter
from itertools import combinations_with_replacement
from math import exp, pi, hypot, isclose, prod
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
    assert page.input_value('#width')==page.input_value('#height')=='3000'
    setup(width=900,height=800)
    page.click('#reset')
    assert page.input_value('#width')==page.input_value('#height')=='3000'
    def wait_search():
        page.wait_for_selector('#search[data-state=done]',timeout=120000)
        assert page.is_enabled('#step')
        result=page.evaluate("""()=>{
            const scores=Array.from(document.querySelectorAll('#search td:last-child'),el=>parseFloat(el.textContent)||0)
            const active=parseFloat(document.querySelector('#search tr.active td:last-child').textContent)
            const actual=byPeak()?+analysis.peak.cp.toFixed(5):parseFloat(document.querySelector('#electric span').textContent)
            return [scores[0],Math.max(...scores),active,actual]
        }""")
        assert result[2]>=result[0] and result[2]==result[1]==result[3],result
        return result
    print('Peak objective',wait_search())
    assert page.evaluate("selected.code===code && analysis.L===selected.L && analysis.op.bad===0 && extent<=275.00001")
    assert page.evaluate("Math.abs(gearbox.stages.reduce((p,s)=>p*s.teeth/20,1)-gearbox.ratio)<1e-10")
    assert page.evaluate("gearbox.stages.every(s=>Math.abs(s.output-s.input-(s.teeth+20)/2)<1e-8)")
    original=page.locator('#gearView').screenshot()
    page.click('#gearExplode')
    assert page.locator('#gearView').screenshot()!=original
    page.click('#gearFront')
    front=page.locator('#gearView').screenshot()
    page.locator('#turn').press('ArrowRight')
    assert page.locator('#gearView').screenshot()!=front
    page.click('#gearIso')
    suggestion=page.evaluate('analysis.suggestion')
    if suggestion:
        page.click('#applyLoad')
        wait_search()
        close(float(page.input_value('#load')),suggestion['load'])
        assert page.evaluate('Math.abs(analysis.op.tsr-analysis.peak.tsr)<.02')
        print('Matched load',page.inner_text('.comparison')[:260])
    page.click('#reset')
    page.fill('#wind','8')
    wait_search()
    assert 'Generator limited' in page.inner_text('.comparison')
    assert page.evaluate('gearbox.rpm*gearbox.ratio<=5000 && analysis.op.cp<analysis.peak.cp')
    print('8 m/s',page.inner_text('.comparison')[:350])
    page.fill('#wind','')
    assert page.is_disabled('#step') and not page.locator('#gearView').count()
    page.click('#reset')
    page.select_option('#goal','load')
    print('Electrical objective',wait_search())
    page.select_option('#setup','open')
    assert page.is_disabled('#step')
    page.select_option('#setup','closed')
    page.evaluate("document.getElementById('wind').value=4.5; calculate()")
    print('Changed wind watts',wait_search())
    assert page.evaluate("analysis.V===4.5")
    page.uncheck('#optimize')
    assert page.evaluate("selected.code==='4408' && analysis.L===4")
    setup(wind=5)
    # Independent axial and tangential momentum plus load checks.
    op=page.evaluate("""()=>{
      const {op,flow,V,L,N,power}=analysis
      const best=match(0,N,analysis).filter(Boolean).sort((a,b)=>b.rpm-a.rpm)[0]
      const fine=solveRotor(flow,V,L,N,64,12).run(op.tsr)
      return {op,best,power,R,hub,fine}
    }""")
    point=op['op']
    assert point['bad']==point['limited']==point['outside']==0
    assert abs(point['shaft']/op['fine']['shaft']-1)<.02
    print('BEM shaft watts, normal and doubled resolution',point['shaft'],op['fine']['shaft'])
    rotor=op['R']/1000
    omega=point['tsr']*5/rotor
    dr=(op['R']-op['hub'])/32000
    axial=torque=0
    for r,v,re,alpha,cl,cd,a,b,F,q,*_ in point['local']:
        r/=1000
        ct=4*F*a*(1-a) if a<=.4 else 8/9+(4*F-40/9)*a+(50/9-4*F)*a*a
        axial+=pi*1.225*r*v*v*ct*dr/6
        torque+=4*pi*1.225*r**3*v*omega*F*b*(1-a)*dr/6
    assert abs(torque/point['torque']-1)<.001
    assert abs(axial/point['thrust']-1)<.001
    best=op['best']
    assert abs(best['shaft']/point['shaft']-1)<.005
    close(best['shaft']*.92**len(best['teeth']),best['watts']+2*best['I']**2)
    for key in ['curveExport','polarExport','cellExport']:
        with page.expect_download() as download:
            page.click('#'+key)
        assert len(download.value.path().read_text().splitlines())==dict(curveExport=48,polarExport=673,cellExport=193)[key]
    setup(offset=3)
    assert abs(page.evaluate('analysis.run(3.25).cp')-point['cp'])>.001
    setup(offset=0,diam=300,setup='closed')
    closed=page.evaluate('analysis.power')
    setup(setup='open')
    opened=page.evaluate('analysis.power')
    assert not isclose(closed,opened)
    area=pi*(page.evaluate('R')/1000)**2
    analytic=.5*1.225*125*3**2/3*(1-exp(-3*area/3**2))
    assert abs(opened/analytic-1)<1e-6
    print('300 mm wind watts, closed and open',closed,opened)
    page.click('#reset')
    manual=setup(model="basic",shape='Manual',mount=False,diam=550.82,block=30)
    assert abs(manual['R']-275)<.01
    close(manual['rows'][round(.675*(len(manual['rows'])-1))][1],33)
    page.click('#reset')
    data=setup(model="basic")
    close(data['rows'][0][0],45)
    close(page.evaluate('socket().base'),25)
    close(page.evaluate('socket().shoulder[0][2]'),33)
    close(page.evaluate('socket().rings.at(-1)[0][2]'),45)
    assert '3.268 W' in page.inner_text('#electric')
    setup(load=15)
    assert '3.268 W' not in page.inner_text('#electric')
    page.click('#reset')
    from tempfile import TemporaryDirectory
    with TemporaryDirectory() as folder:
        for mode in ['Auto','Manual']:
            setup(shape=mode)
            if mode=='Auto':
                wait_search()
            with page.expect_download() as download:
                page.click('#step')
            path=Path(folder)/(mode+'.step')
            download.value.save_as(path)
            assert 'MANIFOLD_SOLID_BREP' in path.read_text()
            assert 'NACA '+page.evaluate('code') in path.read_text()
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
            from OCP.TopExp import TopExp_Explorer
            from OCP.TopAbs import TopAbs_FACE
            from OCP.TopoDS import TopoDS
            from OCP.BRepAdaptor import BRepAdaptor_Surface
            from OCP.GeomAbs import GeomAbs_Cylinder
            faces=TopExp_Explorer(solid,TopAbs_FACE)
            cylinders=0
            while faces.More():
                surface=BRepAdaptor_Surface(TopoDS.Face_s(faces.Current()))
                if surface.GetType()==GeomAbs_Cylinder:
                    cylinders+=1
                    close(surface.Cylinder().Radius(),3)
                    close(surface.LastVParameter()-surface.FirstVParameter(),6)
                    close(surface.Value(surface.FirstUParameter(),surface.FirstVParameter()).Z(),25)
                faces.Next()
            assert cylinders==2
            props=GProp_GProps()
            BRepGProp.VolumeProperties_s(solid,props,1e-6)
            assert props.Mass()>0
            print(mode,'STEP volume (mm³)',props.Mass())
    page.click('#reset')
    setup(optimize=False)
    close(data['extent'],275)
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
            r=45+(data['R']-45)*i/intervals
            U=20*r/data['R']
            W=hypot(U,10/3)
            ideal=4*pi*r*25*2/9/(3*.5*W*U*.8)
            return ((.22*data['R'])**-12+(1.5*r)**-12+ideal**-12)**(-1/12)
        return max(abs(section(i+.5)-(section(i)+section(i+1))/2) for i in range(intervals))
    print('Chord midpoint errors (mm)',[(i,deviation(i)) for i in [40,80,160,320,640]])
    assert deviation(n)<=.005 and (n==80 or deviation(n//2)>.005)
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
    assert len(pts)==(240*(len(data['rows'])-1)+16318)*3 and all(count==edges[b,a]==1 for (a,b),count in edges.items())
    close(max(hypot(x,z) for x,y,z in pts),data['extent'])
    page.select_option('#units','si')
    close(float(page.input_value('#flow')),86053*.0004719474432)
    # Linear wall ramps of 100 mm each give 0.4 m effective width.
    result=setup(width=500,height=500,flow=.8,block=100)
    close(result['extent'],140)
    assert setup(flow=2) is None and page.is_disabled('#stl') and page.is_disabled('#step')
    close(setup(units='unknown',mapped=True,band=120)['extent'],120)
    assert setup(band=230) is None
    close(setup(setup='open',mapped=False,units='si',flow=5*pi*.15**2)['extent'],110)
    close(setup(units='unknown')['extent'],190)
    page.click('#reset')
    assert setup(limit=1) and 'No supported' in page.inner_text('#drive')
    page.click('#reset')
    page.set_viewport_size({'width':375,'height':800})
    assert page.evaluate('document.documentElement.scrollWidth')<=375
    assert not errors,errors
    print('Passed geometry, flow, gearing, energy, mesh, limits and mobile checks.')
    print('Default RPM and watts',[(round(v['rpm']),round(v['watts'],3)) if v else None for v in results])
    browser.close()
