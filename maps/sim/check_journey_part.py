import sys, numpy as np
import mesh as M, data as D, mantle
from crust import Crust, earth_markers
mode = sys.argv[1]; SP = float(sys.argv[2]); R0 = 2000.0
mesh = M.Mesh(SP)
k = earth_markers(mesh); n = len(k["h"]); ctr = D.unit(0, 0)
cont = np.arccos(np.clip(k["pos"] @ ctr, -1, 1))*D.R_KM < R0
k.update(h=np.where(cont,35e3,7e3), h0=np.where(cont,35e3,7e3), z0=np.where(cont,300.,-5300.),
         s0=np.where(cont,0.0,-0.2), cont=cont, age=np.where(cont,0.,60.))
pole = D.unit(0, 90)
if mode == "part":
    k["z0"] = np.where(cont,150.,-5300.); k["s0"] = np.full(n,-0.2)
flow = mantle.rotation(pole, 10) if mode == "rigid" else mantle.cap((0,0), pole, 10, 2800, 4200) if mode=="cap" else mantle.cap((-12,8), pole, 10, 800, 2600)
c = Crust(mesh, k, flow)
v0 = c.cont_volume(); a0 = k["area"][cont].sum()
def report():
    k = c.k; cn = k["cont"]; X = k["src"][cn]; Y = k["pos"][cn]; w = k["area"][cn]*k["h"][cn]
    U,_,Vt = np.linalg.svd((X*w[:,None]).T @ Y); d = np.sign(np.linalg.det(U@Vt)); Q = U@np.diag([1,1,d])@Vt
    miss = np.linalg.norm(Y - X@Q, axis=1)*D.R_KM
    cy = (Y*w[:,None]).sum(0); cy /= np.linalg.norm(cy)
    trav = np.degrees(np.arctan2(cy[1], cy[0])) % 360 * np.pi/180*D.R_KM
    back = mesh.p @ Q.T
    r = np.arccos(np.clip(back @ ctr, -1, 1))*D.R_KM
    f = c.fields(); z = c.node_elevation(); inner = r < R0-400; outer = r > R0+400
    h = k["h"][cn]/1e3
    o = np.argsort(h); cw = np.cumsum(k["area"][cn][o])/k["area"][cn].sum()
    q = [h[o][min(np.searchsorted(cw,x), len(h)-1)] for x in (0.02,0.5,0.98)]
    print("t=%3.0f travel %5.0f km (current %5.0f) shape rms %4.0f p99 %4.0f km | cont area %.2fx vol %.3f%% broken %.2f%% | h 2/50/98 %.0f %.0f %.0f | interior nodes sea %d/%d (fc<.5 %d) | outside-outline cont nodes %d" % (
      c.t, trav, 0.1*c.t*1000, np.sqrt((miss**2).mean()), np.percentile(miss,99), k["area"][cn].sum()/a0,
      ((c.cont_volume()+c.broken)/v0-1)*100, c.broken/v0*100, *q, (z[inner]<0).sum(), inner.sum(), (f["fc"][inner]<0.5).sum(), (f["fc"][outer]>0.5).sum()), flush=True)
def extra():
    k=c.k; cn=k["cont"]; el=c.marker_elevation()[cn]; a=k["area"][cn]; cov=mesh.deposit(k["area"],c.where)/mesh.area
    print("   cont markers below sea %.1f%%, cover 1/99 %.2f %.2f, markers %d" % (100*a[el<0].sum()/a.sum(), *np.percentile(cov,[1,99]), len(k["h"])), flush=True)
_r=report
def report():
    _r(); extra()
report()
for t in (10,30,60,100,140):
    c.run(t); report()
