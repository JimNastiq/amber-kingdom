import sys
from PIL import Image, ImageFilter
import numpy as np
from collections import deque
src,out,H=sys.argv[1],sys.argv[2],int(sys.argv[3])
im=Image.open(src).convert('RGB');a=np.array(im).astype(int)
h,w,_=a.shape
bg=np.median(np.concatenate([a[0],a[-1],a[:,0],a[:,-1]]),axis=0)
d=np.abs(a-bg).sum(2)
mask=np.zeros((h,w),bool);seen=np.zeros((h,w),bool);q=deque()
for x in range(w):q+=[(0,x),(h-1,x)]
for y in range(h):q+=[(y,0),(y,w-1)]
while q:
  y,x=q.popleft()
  if y<0 or x<0 or y>=h or x>=w or seen[y,x]:continue
  seen[y,x]=1
  if d[y,x]<45:
    mask[y,x]=1;q+=[(y+1,x),(y-1,x),(y,x+1),(y,x-1)]
from scipy import ndimage
lab,n=ndimage.label((d<30)&~mask)
sz=ndimage.sum(np.ones_like(lab),lab,range(1,n+1))
for i,v in enumerate(sz):
  if v>300:mask[lab==i+1]=1
alpha=np.where(mask,0,255).astype(np.uint8)
rgba=np.dstack([a.astype(np.uint8),alpha]);img=Image.fromarray(rgba,'RGBA')
bb=img.getbbox();img=img.crop(bb)
s=H/img.height;img=img.resize((max(1,round(img.width*s)),H),Image.LANCZOS)
A=np.array(img);A[...,3]=np.where(A[...,3]>128,255,0)
rgb=Image.fromarray(A[...,:3]).quantize(32,method=Image.Quantize.MEDIANCUT).convert('RGB')
A[...,:3]=np.array(rgb)
# 1px dark outline
al=A[...,3]>0;pad=np.pad(al,1);nb=pad[:-2,1:-1]|pad[2:,1:-1]|pad[1:-1,:-2]|pad[1:-1,2:]
o=nb&~al
A2=np.pad(A,((1,1),(1,1),(0,0)));o=np.pad(o,1)
pad2=np.pad(np.pad(al,1),1);nb2=pad2[:-2,1:-1]|pad2[2:,1:-1]|pad2[1:-1,:-2]|pad2[1:-1,2:]
A2[nb2&~np.pad(al,1)]=[34,18,24,255]
Image.fromarray(A2,'RGBA').save(out)
print(Image.open(out).size)
