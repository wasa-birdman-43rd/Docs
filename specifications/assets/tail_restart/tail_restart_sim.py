"""Tailが飛行中に再起動したときの、トリムの扱い方の比較計算。

前提と結果の読み方は specifications/tail_restart_analysis.md を参照。
実行：python3 tail_restart_sim.py [出力先のフォルダ]（numpyとpandasが必要。数分かかる）
機体の諸元とパイロットの操作は仮定であり、43代の機体の値ではない。
"""
import sys

import numpy as np
import pandas as pd

g = 9.81
rho = 1.18


# 仮定した諸元の範囲から、n通りの組を作る
def draws(n,seed=1):
    r=np.random.default_rng(seed); U=lambda a,b:r.uniform(a,b,n)
    p=dict(m=U(90,108),S=U(23,28),c=U(.78,.9),b=U(27,33),V0=U(7.5,8.8),St=U(1.5,2.0),lt=U(4.5,5.5),
           SM=U(.08,.40),Iyy=U(100,280),ma_f=U(.6,1.0),cd0=U(.014,.022),at=U(3.8,4.8),CLmax=U(1.30,1.5),
           G=U(.12,.35),tau_p=U(.25,.5),kth=U(.5,1.2),kh=U(.03,.09),sig=U(.05,.3),
           Tout=U(.5,3.6),d_norm=U(0,.1),tau_s=U(.04,.12))
    return p


# 巡航中の再起動。trimは、巡航に必要なトリム（範囲±1300目盛りに対する割合）
def sim(p,trim,mode,d,Tw=.3,Tend=20.,t0=5.,dt=.01,seed=7,rate=1700/.3,reboot=True,keep=False,held=True):
    """trim: fraction of +-1300 counts needed in cruise. command in servo counts (+ = nose up)"""
    n=len(p['m']); P=p; q0=.5*rho*P['V0']**2; W=P['m']*g; CL0=W/(q0*P['S'])
    AR=P['b']**2/P['S']; a=2*np.pi*AR/(AR+2); VH=P['St']*P['lt']/(P['S']*P['c'])
    ma=P['ma_f']*rho*np.pi/4*P['c']**2*P['b']
    k=1/(np.pi*AR*.9); D0=q0*P['S']*(P['cd0']+k*CL0**2); Pw=D0*P['V0']
    c2r=np.deg2rad(.03375)*P['G']                      # counts -> surface rad
    KS=400.; need=trim*1300.                           # stick full, trim needed
    V=P['V0'].copy(); gam=np.zeros(n); th=np.zeros(n); qq=np.zeros(n); h=np.zeros(n); wg=np.zeros(n)
    rg=np.random.default_rng(seed); nt=int(Tend/dt); nb=int(.8/dt)
    buf=np.zeros((nb,n)); dl=(P['tau_p']/dt).astype(int); idx=np.arange(n)
    srv=np.full(n,need); cmd=np.full(n,need); hold=srv.copy(); est=np.zeros(n); caught=np.zeros(n,bool); est_set=np.zeros(n,bool)
    tb=t0+P['Tout']; tr=tb+d; hmin=np.zeros(n); hmax=np.zeros(n); amax=np.zeros(n); amin=np.zeros(n); H=[]
    trimmed=np.zeros(n,bool)
    # elevator effectiveness in pitch accel per rad, used to scale the pilot gain (pilot is adapted to the aircraft)
    Md=q0*P['S']*P['c']*P['at']*VH/P['Iyy']
    Ka=q0*P['S']*P['c']*a*P['SM']/P['Iyy']
    for i in range(nt):
        t=i*dt
        wg+= -wg*dt/2.0+P['sig']*np.sqrt(2*dt/2.0)*rg.standard_normal(n)
        hd=V*np.sin(gam)
        thc=np.clip(-P['kh']*h-1.2*P['kh']*hd,-.12,.12)
        want=(P['kth']*(1.0*(thc-th)*np.maximum(Ka,1.0)-1.0*qq))/Md/c2r    # counts
        buf[i%nb]=np.clip(want,-KS,KS)
        stick=buf[(i-dl)%nb,idx] if i>nb else np.zeros(n)
        full=need+stick
        if not reboot: cmd=full
        else:
            pre=t<t0; out=(t>=t0)&(t<tb); post=t>=tb; got=t>=tr
            if mode=='ideal': tgt=full
            elif mode=='zero': tgt=np.where(got,full,stick)
            elif mode=='wait': tgt=np.where(got,full,srv)
            elif mode=='wait_zero': tgt=np.where(got,full,np.where(t<tb+Tw,srv,stick))
            elif mode=='wait_est':
                new=post&~est_set; est=np.where(new,srv-stick,est); est_set|=new
                tgt=np.where(got,full,np.where(t<tb+Tw,srv,est+stick))
            newtrim=got&~trimmed&post; caught&=~newtrim; trimmed|=newtrim
            if mode in('wait_zero','wait_est'):
                sw=post&~got&(np.abs(t-(tb+Tw))<dt/2+1e-9); caught&=~sw
            step=np.clip(tgt-cmd,-rate*dt,rate*dt)
            nc=np.where(caught,tgt,cmd+step)
            caught|=post&(np.abs(tgt-nc)<1)
            cmd=np.where(pre,full,np.where(out,cmd,nc))
        sv=np.clip((cmd-srv)/P['tau_s'],-8000,8000); srv=srv+sv*dt
        dd=(srv-need)*c2r
        al=th-gam+wg/V                                # deviation from cruise alpha
        CL=CL0+a*al+P['at']*P['St']/P['S']*(-dd)      # tail up-elevator reduces lift
        stall=np.maximum(CL-P['CLmax'],0); CLe=np.minimum(CL,P['CLmax']);
        q=.5*rho*V**2; L=q*P['S']*CLe; D=q*P['S']*(P['cd0']+k*CLe**2+.6*stall)
        T=Pw/np.maximum(V,4)
        Vd=(T-D)/P['m']-g*np.sin(gam); gd=(L-W*np.cos(gam))/((P['m']+ma)*V)
        Mq=-q*P['S']*P['c']*P['at']*VH*P['lt']/V*1.15
        M=q*P['S']*P['c']*(-a*P['SM']*al+P['at']*VH*dd)+Mq*qq
        V=V+Vd*dt; gam=gam+gd*dt; th=th+qq*dt; qq=qq+M/P['Iyy']*dt; h=h+V*np.sin(gam)*dt
        V=np.clip(V,3,25); gam=np.clip(gam,-1,1); th=np.clip(th,-1.2,1.2)
        if t>=t0:
            hmin=np.minimum(hmin,h); hmax=np.maximum(hmax,h); amax=np.maximum(amax,CL/P['CLmax']); amin=np.minimum(amin,CL)
        if keep: H.append((t,h.copy(),srv.copy()))
    return dict(hmin=hmin,hmax=hmax,cl=amax,H=H)


# 高さ10 mのプラットホームから発進した直後の再起動。t0は再起動が始まる時刻
def launch(P,trim,mode,delay,t0,reboot=True,Tout=None,Tw=.3,Tend=16.,dt=.01,rate=1700/.3,seed=11,keep=False,lim=None,nogo=False):
    n=len(P['m']); q0=.5*rho*P['V0']**2; W=P['m']*g; CL0=W/(q0*P['S']); AR=P['b']**2/P['S']; a=2*np.pi*AR/(AR+2); VH=P['St']*P['lt']/(P['S']*P['c'])
    ma=P['ma_f']*rho*np.pi/4*P['c']**2*P['b']; k=1/(np.pi*AR*.9); Pw=q0*P['S']*(P['cd0']+k*CL0**2)*P['V0']; c2r=np.deg2rad(.03375)*P['G']; need=trim*1300.
    r=np.random.default_rng(5); V=P['V0']*r.uniform(.65,.9,n); gam=np.full(n,np.deg2rad(-3.5)); th=np.deg2rad(r.uniform(-4,1,n)); qq=np.zeros(n); h=np.zeros(n); wg=np.zeros(n)
    TO=P['Tout'] if Tout is None else np.full(n,Tout); tb=t0+TO; tr=tb+delay; rg=np.random.default_rng(seed); nb=int(.8/dt); buf=np.zeros((nb,n)); dl=(P['tau_p']/dt).astype(int); idx=np.arange(n)
    srv=np.full(n,need); cmd=srv.copy(); est=np.zeros(n); eset=np.zeros(n,bool); caught=np.zeros(n,bool); trd=np.zeros(n,bool); hit=np.full(n,np.nan); O=[]; ee=np.zeros(n)
    Md=q0*P['S']*P['c']*P['at']*VH/P['Iyy']; Ka=q0*P['S']*P['c']*a*P['SM']/P['Iyy']; amar=(P['CLmax']-CL0)/a; HT=-5.0; HW=-8.5
    for i in range(int(Tend/dt)):
        t=i*dt; wg+=-wg*dt/2+P['sig']*np.sqrt(dt)*rg.standard_normal(n); sp=V/P['V0']-1
        gs=np.clip(1.0*sp,-.22,0); gf=-(h-HT)/(V*1.3); gn=np.clip(-(h-HT)/(V*4)+.5*np.maximum(sp-.05,0),-.04,.10)
        gc=np.where(sp<-.02,np.clip(np.maximum(gs,gf),-.35,.10),gn)
        an=np.clip(CL0*((P['V0']/V)**2-1)/a,-.06,.75*amar); thc=gc+an+.8*np.clip(gc-gam,-.1,.1)
        want=(P['kth']*((thc-th)*np.maximum(Ka,1.)-qq)+Ka*an*.8)/Md/c2r*np.minimum(q0/(.5*rho*V**2),2)
        buf[i%nb]=np.clip(want,-400,400); stick=np.where(i>dl,buf[(i-dl)%nb,idx],0.)
        full=need+stick
        if not reboot: cmd=full
        else:
            pre=t<t0; out=(t>=t0)&(t<tb); post=t>=tb; got=t>=tr
            if mode=='ideal': tgt=full
            elif mode=='zero': tgt=np.where(got,full,stick)
            elif mode=='wait': tgt=np.where(got,full,srv)
            else:
                new=post&~eset; e0=srv-stick
                if lim is not None: e0=np.clip(e0,lim[0],lim[1])
                ee=np.where(new,e0-need,ee); est=np.where(new,e0,est); eset|=new; tgt=np.where(got,full,np.where(t<tb+Tw,srv,est+stick))
                sw=post&~got&(np.abs(t-(tb+Tw))<dt/2+1e-9); caught&=~sw
            nt=got&~trd&post; caught&=~nt; trd|=nt
            nc=np.where(caught,tgt,cmd+np.clip(tgt-cmd,-rate*dt,rate*dt)); caught|=post&(np.abs(tgt-nc)<1); cmd=np.where(pre,full,np.where(out,cmd,nc))
        srv=srv+np.clip((cmd-srv)/P['tau_s'],-8000,8000)*dt; dd=(srv-need)*c2r; al=th-gam+wg/V
        CL=CL0+a*al-P['at']*P['St']/P['S']*dd; s=np.maximum(CL-P['CLmax'],0); C=np.minimum(CL,P['CLmax']); q=.5*rho*V**2; L=q*P['S']*C; D=q*P['S']*(P['cd0']+k*C**2+.6*s)
        Vd=(Pw/np.maximum(V,4)-D)/P['m']-g*np.sin(gam); gd=(L-W*np.cos(gam))/((P['m']+ma)*V); M=q*P['S']*P['c']*(-a*P['SM']*al+P['at']*VH*dd)-q*P['S']*P['c']*P['at']*VH*P['lt']/V*1.15*qq
        V=np.clip(V+Vd*dt,3,25); gam=np.clip(gam+gd*dt,-1,1); th=np.clip(th+qq*dt,-1.2,1.2); qq=qq+M/P['Iyy']*dt; h=h+V*np.sin(gam)*dt
        hit=np.where(np.isnan(hit)&(h<HW),t,hit)
        if keep and i%10==0: O.append((t,h.copy(),V.copy(),np.degrees(th),stick.copy(),CL/P['CLmax']))
    return dict(hit=hit,ee=ee,O=O)


def cruise(out):
    p = draws(2000)
    n = 2000
    delays = {"0-0.1 s": p["d_norm"], "0.1-0.2 s": p["d_norm"] + .1, "1 s": np.full(n, 1.), "3 s": np.full(n, 3.), "never": np.full(n, 99.)}
    rows = []
    for trim in [.05, .1, .2, .3, .5, -.05, -.1, -.2, -.3, -.5]:
        for name, d in delays.items():
            for mode in ["ideal", "zero", "wait", "wait_est"]:
                r = sim(p, trim, mode, d)
                bad = (-r["hmin"] > 2) | (r["hmax"] > 3) | (r["cl"] > 1)
                rows.append(dict(trim=trim, delay=name, mode=mode, loss95_m=round(np.percentile(-r["hmin"], 95), 2), danger_pct=round(100 * bad.mean(), 2)))
    pd.DataFrame(rows).to_csv(f"{out}/tail_restart_cruise.csv", index=False)


def takeoff(out):
    p = draws(2000)
    ok = np.isnan(launch(p, 0, "ideal", 0, 99, reboot=False)["hit"])  # 再起動が無くても着水する条件を除く
    rate = lambda r: round(100 * np.mean(~np.isnan(r["hit"][ok])), 1)
    rows = []
    for t0 in [0., 1., 2., 3., 5., 8.]:
        for trim in [-.3, -.1, .1, .3]:
            need = trim * 1300
            row = dict(start_s=t0, trim=trim, ideal=rate(launch(p, trim, "ideal", 0, t0)))
            for lab, d in [("norm", p["d_norm"]), ("20ms", np.random.default_rng(3).uniform(0, .02, 2000)), ("3s", 3.)]:
                for mode in ["zero", "wait", "est"]:
                    row[f"{mode}_{lab}"] = rate(launch(p, trim, mode, d, t0))
                row[f"est100_{lab}"] = rate(launch(p, trim, "est", d, t0, lim=(need - 100, need + 100)))
            for T in [.5, 1., 2., 3.]:
                row[f"outage_{T:g}s"] = rate(launch(p, trim, "ideal", 0, t0, Tout=T))
            rows.append(row)
    pd.DataFrame(rows).to_csv(f"{out}/tail_restart_takeoff.csv", index=False)


if __name__ == "__main__":
    folder = sys.argv[1] if len(sys.argv) > 1 else "."
    cruise(folder)
    takeoff(folder)
