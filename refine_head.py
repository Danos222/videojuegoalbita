"""Refine the existing embedded glTF head, preserving UVs, face details and blink morphs.
Run on the unmodified head asset (one-time migration)."""
from pathlib import Path
import struct,json,base64,re,numpy as np
R=Path(__file__).parent
p=R/'modelos/personaje-cabeza-estudio.glb';raw=p.read_bytes();n=struct.unpack_from('<I',raw,12)[0];g=json.loads(raw[20:20+n]);b=bytearray(raw[28+n:]);
def arr(i):
 a=g['accessors'][i];v=g['bufferViews'][a['bufferView']];return np.ndarray((a['count'],{'VEC3':3,'SCALAR':1,'VEC2':2}[a['type']]),dtype='<f4' if a['componentType']==5126 else '<u2',buffer=b,offset=v.get('byteOffset',0)+a.get('byteOffset',0))
def warp(p):
 x,y,z=p.T; jaw=np.exp(-((y+.20)/.105)**2); temple=np.exp(-((y-.20)/.14)**2); back=np.clip((-z+.025)/.23,0,1); q=p.copy();q[:,0]=x*(1+.11*jaw-.035*temple);q[:,1]=y*.945-.018*back*np.exp(-((y+.15)/.15)**2);q[:,2]=z*(1-.055*np.clip(z/.22,0,1))-.013*back*np.exp(-((y-.03)/.24)**2);return q
for mesh in g['meshes']:
 pr=mesh['primitives'][0];a=pr['attributes'];pos=arr(a['POSITION']);old=pos.copy();new=warp(old);norm=arr(a['NORMAL']);# inverse transpose Jacobian via finite differences
 J=np.stack([(warp(old+np.eye(3)[i]*1e-4)-new)/1e-4 for i in range(3)],axis=2);nn=np.linalg.solve(J.transpose(0,2,1),norm[...,None])[...,0];norm[:]=nn/np.maximum(np.linalg.norm(nn,axis=1,keepdims=True),1e-8);pos[:]=new
 g['accessors'][a['POSITION']].update(min=new.min(0).tolist(),max=new.max(0).tolist())
 for t in pr.get('targets',[]):
  delta=arr(t['POSITION']);delta[:]=warp(old+delta)-new
j=json.dumps(g,separators=(',',':')).encode();j+=b' '*(-len(j)%4);out=struct.pack('<4sII',b'glTF',2,28+len(j)+len(b))+struct.pack('<I4s',len(j),b'JSON')+j+struct.pack('<I4s',len(b),b'BIN\0')+b;p.write_bytes(out);js=R/'src/character-head.js';js.write_text(re.sub(r"atob\('[A-Za-z0-9+/=]+'\)","atob('"+base64.b64encode(out).decode()+"')",js.read_text(),count=1));print('Updated',len(g['meshes']),'meshes')
