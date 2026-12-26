"""python3 cover.py <кадрлар> out.jpg"""
import sys,film,numpy as np,cv2
from film import *
i=int(8.0*FPS); im=cv2.imread(SRC[i])[...,::-1]; F=cv2.resize(im,None,fx=1.08,fy=1.08,interpolation=cv2.INTER_CUBIC)[80:80+H,0:W].astype(np.float32)
F*=1-.5*np.exp(-((yG-1310)/260)**2)[...,None]
for sp,y in ((text([('Тас',WHITE)],170,'Black'),1030),(text([('сөйлейтін',GOLD)],160,'Black'),1190),(text([('жер',WHITE)],170,'Black'),1345)): put(F,sp,540-sp[1].shape[1]/2,y)
Image.fromarray(np.clip(F,0,255).astype(np.uint8)).save(sys.argv[2],quality=95)
