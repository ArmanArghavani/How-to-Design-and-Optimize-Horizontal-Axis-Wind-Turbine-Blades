"""Rebuild the embedded polar table with neuralfoil==0.4.10 and NumPy. Output is polar.json."""
import neuralfoil as nf, numpy as np, json
print(nf.__version__)
res=[5000,7500,10000,15000,20000,30000,40000,60000,100000,200000,400000,800000]
a=np.arange(-25,31)
t=np.linspace(0,2*np.pi,241)
x=(1+np.cos(t))/2
tables={}
for code in ['4408','4412','2408','6409']:
    camber=int(code[0])/100
    thickness=int(code[2:])/100
    y=camber*(.8*x-x*x+np.where(x<.4,0,.2))/np.where(x<.4,.16,.36)
    theta=np.arctan(2*camber*(.4-x)/np.where(x<.4,.16,.36))
    d=np.sign(np.sin(t))*5*thickness*(.2969*np.sqrt(x)-.126*x-.3516*x*x+.2843*x**3-.1036*x**4)
    coords=np.stack([x-d*np.sin(theta),y+d*np.cos(theta)],axis=1)
    p=nf.get_aero_from_coordinates(coordinates=coords,alpha=np.tile(a,len(res)),Re=np.repeat(res,len(a)),n_crit=9,model_size='xlarge')
    table=np.array([p[k] for k in ('CL','CD','analysis_confidence')]).T.reshape(len(res),len(a),3).round(5)
    print(table[:,30,:])
    tables[code]=table.tolist()
open('polar.json','w').write(json.dumps([res,tables],separators=(',',':')))
