"""Integrate the short buzzcut with the actual scalp and smooth the lateral cranial surface.
Uses the existing personal texture atlas; no photograph is displayed as a plane.
Run once after refine_head.py."""
from pathlib import Path
import struct,json,base64,re,numpy as np,cv2
from PIL import Image
from scipy.interpolate import PchipInterpolator
R=Path(__file__).parent
p=R/'modelos/personaje-cabeza-estudio.glb';raw=p.read_bytes();n=struct.unpack_from('<I',raw,12)[0];g=json.loads(raw[20:20+n]);b=bytearray(raw[28+n:]);
def arr(i):
 a=g['accessors'][i];v=g['bufferViews'][a['bufferView']];return np.ndarray((a['count'],{'VEC3':3,'SCALAR':1,'VEC2':2}[a['type']]),dtype='<f4' if a['componentType']==5126 else '<u2',buffer=b,offset=v.get('byteOffset',0)+a.get('byteOffset',0))
pr=g['meshes'][0]['primitives'][0];a=pr['attributes'];p0=arr(a['POSITION']);old=p0.copy().reshape(101,129,3);theta=np.linspace(-np.pi,np.pi,129);co=np.cos(theta)[None,:];si=np.sin(theta)[None,:];# blend across the lateral head, rather than abruptly changing front/back profiles at the temples
front=old[:,64,2][:,None];back=old[:,0,2][:,None];ell=(front+back)*.5+(front-back)*.5*co;w=np.clip((.65-co)/.60,0,1);w=w*w*(3-2*w);w*=.70
# The eye, nose and lip geometry on the front are preserved; smooth the rest of the cranial shell.
new=old.copy();new[:,:,2]=old[:,:,2]*(1-w)+ell*w
# Round the superior cranial dome; forward shift at the crown rather than a rearward-pointing cap.
y=new[:,:,1];shift=.040*np.clip((y-.17)/.17,0,1)**2;new[:,:,2]+=shift
# Make normals continuous across the UV seam using parametric derivatives. Keep end caps stable.
p0[:]=new.reshape(-1,3);norm=arr(a['NORMAL']);N=np.zeros_like(new)
for i in range(129):
 k=i%128;du=new[:,(k+1)%128]-new[:,(k-1)%128];dv=np.gradient(new[:,i],axis=0);q=np.cross(du,dv);length=np.linalg.norm(q,axis=1,keepdims=True);N[:,i]=q/np.maximum(length,1e-8)
# The poles have a well-defined vertical normal even though all longitude vertices coincide.
N[0]=[0,-1,0];N[-1]=[0,1,0];norm[:]=N.reshape(-1,3);g['accessors'][a['POSITION']].update(min=p0.min(0).tolist(),max=p0.max(0).tolist())
# Bake short hair into the continuous curved scalp. Gradual fade avoids the separate helmet edge.
skin=np.array(Image.open(R/'assets/character-skin.jpg').convert('RGB'),np.float32);hair=np.array(Image.open(R/'assets/character-hair.jpg').convert('RGB'),np.float32);H,W=skin.shape[:2];yy,xx=np.mgrid[0:H,0:W];u=xx/(W-1);v=1-yy/(H-1);theta=(2*u-1)*np.pi;y=-.315+v*.696;line=np.interp(abs(theta),[0,.36,.66,.9,1.14,1.43,1.72,2.1,2.55,np.pi],[.276,.282,.290,.270,.193,.085,.045,-.025,-.065,-.095]);q=(y-line)/(.381-line);sample=cv2.remap(hair,(u*(hair.shape[1]-1)).astype('float32'),((1-np.clip(q,0,1))*(hair.shape[0]-1)).astype('float32'),cv2.INTER_LINEAR);fade=np.clip(q/.16,0,1);fade=fade*fade*(3-2*fade);out=skin*(1-fade[...,None])+sample*fade[...,None];Image.fromarray(np.uint8(np.clip(out,0,255))).save(R/'assets/character-skin.jpg',quality=96)
# Remove the redundant cap from the scene and runtime meshes, remapping animation node indices.
g['meshes'].pop(1);g['nodes'].pop(3);g['nodes'][0]['children']=[1,2,3,4,5,6];
for nd in g['nodes']:
 if nd.get('mesh',-1)>1:nd['mesh']-=1
for ch in g['animations'][0]['channels']:
 if ch['target']['node']>3:ch['target']['node']-=1
# Replace the embedded scalp texture without changing the existing UVs.
img=(R/'assets/character-skin.jpg').read_bytes();b+=b'\0'*(-len(b)%4);off=len(b);b+=img;b+=b'\0'*(-len(b)%4);g['bufferViews'].append({'buffer':0,'byteOffset':off,'byteLength':len(img)});g['images'][0]['bufferView']=len(g['bufferViews'])-1;g['buffers'][0]['byteLength']=len(b)
del p0,norm
j=json.dumps(g,separators=(',',':')).encode();j+=b' '*(-len(j)%4);out=struct.pack('<4sII',b'glTF',2,28+len(j)+len(b))+struct.pack('<I4s',len(j),b'JSON')+j+struct.pack('<I4s',len(b),b'BIN\0')+b;p.write_bytes(out);js=R/'src/character-head.js';js.write_text(re.sub(r"atob\('[A-Za-z0-9+/=]+'\)","atob('"+base64.b64encode(out).decode()+"')",js.read_text(),count=1));print('Updated scalp, continuous buzzcut,',len(g['meshes']),'meshes')
