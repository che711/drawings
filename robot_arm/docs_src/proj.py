# Projects points of the arm (mm) onto the renders in img/, so that labels land on the right place.
# The cameras are the ones the renders were made with, see cameras.json.
import numpy as np, math
def cam(eye,tgt,up,W,H,k):
    e,t=np.array(eye,float),np.array(tgt,float); f=t-e; D=np.linalg.norm(f); f/=D; r=np.cross(f,up); r/=np.linalg.norm(r); u=np.cross(r,f); s=H/(k*D)
    return lambda p:np.array([W/2+s*np.dot(np.array(p,float)-t,r),H/2-s*np.dot(np.array(p,float)-t,u)])
K=.8   # visible height of the picture / distance of the camera, orthographic view
hero=cam((355,-465,443),(10,-30,166),(0,0,1),1500,1500,K)
left=cam((-406,-408,426),(10,-30,166),(0,0,1),1500,1500,K)
side=cam((640,-40,230),(0,-40,230),(0,0,1),1200,1200,K)
front=cam((0,-680,230),(0,-40,230),(0,0,1),1200,1200,K)
top=cam((0,0,390),(0,0,60),(0,1,0),1300,1200,K)
rear=cam((-242,510,285),(0,10,60),(0,0,1),1300,1300,K)
back_r=cam((397,523,391),(10,-40,215),(0,0,1),1500,1500,K)
back_l=cam((-377,523,391),(10,-40,215),(0,0,1),1500,1500,K)
def rx(a):
    c,s=math.cos(math.radians(a)),math.sin(math.radians(a)); return np.array([[1,0,0],[0,c,-s],[0,s,c]])
DZ=63.9
J2=np.array([0,0,210.]); J3=np.array([0,-24.9702,263.5755+DZ]); WC=np.array([0,-138.7538,355.4324+DZ]); R3=rx(72); R6=rx(180); RA=rx(12)
def ua(p): return RA@np.array(p,float)+J2   # upper arm model frame -> arm frame
def nat(p): return R3@np.array(p,float)+WC
def tool(p): return R6@np.array(p,float)+WC
def st(p): return np.array([p[1],-p[0],p[2]],float)   # stand model frame -> arm frame
win={'J1':np.array([0,15,23.]),'slot':np.array([0,30,79.]),'tie1':np.array([0,26,106.5]),'J2':np.array([0,26,114.5]),'tie2':np.array([0,26,122.5]),'S2':np.array([-19,2,157.]),
 'LW':ua((63,13.78,-22.05)),'UW':ua((69.1,24.4,52)),'UT':ua((69.1,25.4,64)),'S3':ua((97,0,105.1)),
 'J3':np.array([104,J3[1]+.20791*15,J3[2]-.97815*15]),
 'J4+':nat((20,-12.25,-140.1)),'J4-':nat((-20,-12.25,-140.1)),'J5a':nat((-70.8,20,-12.25)),'J5b':nat((-70.8,-20,-12.25)),
 'J6a':tool((-12.25,20,-3.5)),'J6b':tool((-12.25,-20,-3.5)),'flange':tool((0,0,33.8)),'grip':np.array([-9.25,-148.75,368.8]),'board':np.array([-52,0,45.])}
if __name__=='__main__':
    d=lambda a,b:round(float(np.linalg.norm(win[a]-win[b])),1)
    for a,b in [('board','J1'),('J1','slot'),('slot','tie1'),('tie2','LW'),('UT','J4+'),('J4-','J5a'),('J5b','J6b'),('J6a','flange')]: print(a,b,d(a,b))
    import figs
    for n,p in figs.SEG: 
        q=np.array(figs.spline(p)); print(n,round(float(np.linalg.norm(np.diff(q,axis=0),axis=1).sum()),1))
