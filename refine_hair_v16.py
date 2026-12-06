"""One-shot scalp-atlas microtexture refinement; preserves the existing facial UVs and geometry.
Run from an untouched v15 scalp atlas. The texture is baked into the active GLB and JS.
"""
from pathlib import Path
import base64, json, re, struct
import cv2
import numpy as np
from PIL import Image
R=Path(__file__).parent
p=R/'assets/character-skin.jpg'
base=np.asarray(Image.open(p).convert('RGB'),np.float32)
H,W=base.shape[:2]; yy,xx=np.mgrid[:H,:W]; theta=(2*xx/(W-1)-1)*np.pi;y=-.315+(1-yy/(H-1))*.696
line=np.interp(abs(theta),[0,.36,.66,.9,1.14,1.43,1.72,2.1,2.55,np.pi],[.276,.282,.290,.270,.193,.085,.045,-.025,-.065,-.095])
q=(y-line)/(.381-line); smooth=lambda v: np.clip(v,0,1)**2*(3-2*np.clip(v,0,1))
mask=smooth(q/.19);side=smooth((abs(theta)-.55)/.6)
rng=np.random.default_rng(216)
# Short oriented strokes: the scalp atlas is periodic in longitude. Preserve the existing front hairline.
stubble=np.zeros((H,W),np.float32)
for i in range(125000):
 x=int(rng.integers(W)); z=int(rng.integers(H)); coverage=mask[z,x]
 if rng.random()>coverage*.92:continue
 length=1+int(rng.random()*(2.5+3.0*coverage)); direction=(x/(W-1)-.5)*.8
 dx=int(round(length*direction+rng.normal(0,.5)));dy=-length
 val=float(rng.choice([-19,-12,9,16],p=[.30,.26,.24,.20]));
 cv2.line(stubble,(x,z),(x+dx,z+dy),val,1,cv2.LINE_AA)
# Directional high frequency and irregular density at the lower fade. Do not modify the face.
noise=rng.normal(0,1,(H,W)).astype(np.float32)
medium=cv2.GaussianBlur(noise,(0,0),2.1,4.0);medium/=max(.001,medium.std())
detail=cv2.GaussianBlur(stubble,(3,3),.40)+medium*2.7
weight=mask*(.40+.60*side)
result=base+detail[...,None]*weight[...,None]*np.array([1.,.92,.82])
# Fade keeps the previous photographed front shape; no invented razor line.
Image.fromarray(np.uint8(np.clip(result,0,255))).save(p,quality=97,subsampling=0)
# Retain the exact old GLB mesh, animation and skin; update only the used image buffer view.
glb=R/'modelos/personaje-cabeza-estudio.glb'; raw=glb.read_bytes();n=struct.unpack_from('<I',raw,12)[0];g=json.loads(raw[20:20+n]);b=bytearray(raw[28+n:]);b+=b'\0'*(-len(b)%4);off=len(b);img=p.read_bytes();b+=img;b+=b'\0'*(-len(b)%4)
g['bufferViews'].append({'buffer':0,'byteOffset':off,'byteLength':len(img)});g['images'][0]['bufferView']=len(g['bufferViews'])-1;g['buffers'][0]['byteLength']=len(b)
j=json.dumps(g,separators=(',',':')).encode();j+=b' '*(-len(j)%4);out=struct.pack('<4sII',b'glTF',2,28+len(j)+len(b))+struct.pack('<I4s',len(j),b'JSON')+j+struct.pack('<I4s',len(b),b'BIN\0')+b;glb.write_bytes(out)
js=R/'src/character-head.js';js.write_text(re.sub(r"atob\('[A-Za-z0-9+/=]+'\)","atob('"+base64.b64encode(out).decode()+"')",js.read_text(),count=1))
print('Scalp atlas refined, GLB and JS synchronized; no head vertex changes.')
