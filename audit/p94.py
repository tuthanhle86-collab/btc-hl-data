# P94: OCO đánh hai đầu biên 24 giờ khi ngày giảm (bán đỉnh 24h − 0.1 ATR1H, mua đáy 24h + 0.1 ATR1H; SL ngoài cực trị + 0.3 ATR1H; TP1 1R 50% → BE; TP2 = đầu biên đối diện ≥ 1.5R; chờ 24h; giữ 48h)
exec(open('p65.py').read().split('out={}')[0])
def sim(side,e,sl,tp2,f):
    R=abs(sl-e); tp1=e+side*R; half=False; res=0
    for j in range(f,min(n,f+193)):
        if (H[j]>=sl if side<0 else L[j]<=sl): return res+(0 if half else -1),R
        if not half and (L[j]<=tp1 if side<0 else H[j]>=tp1): half=True; res=0.5; sl=e
        if half and (L[j]<=tp2 if side<0 else H[j]>=tp2): return res+0.5*abs(tp2-e)/R,R
    return res+(0.5 if half else 1)*side*(C[min(n-1,f+192)]-e)/R*(-1 if side<0 else 1)*(-1 if side<0 else 1),R
out={'S':[],'L':[]};last=-10**9;deep=[]
for kk in range(30,len(k4)-12):
    i=h4[k4[kk]][-1]
    if i+300>=n or i-last<16 or i<100: continue
    dk=T[i]//86400000-1
    if dk not in idd or not cd[idd[dk]]<ed[idd[dk]]: continue
    a1=atr[i1[T[i]//3600000]]; hi=max(H[i-95:i+1]); lo=min(L[i-95:i+1])
    if hi-lo<3*a1: continue
    if not lo+0.35*(hi-lo)<C[i]<hi-0.35*(hi-lo): continue   # chỉ khi giá ở giữa biên (như hiện tại)
    se=hi-0.1*a1; ssl=hi+0.3*a1; be=lo+0.1*a1; bsl=lo-0.3*a1
    f=None;side=0
    for j in range(i+1,min(n,i+97)):
        if H[j]>=se+10: f=j;side=-1;break
        if L[j]<=be-10: f=j;side=1;break
    last=i
    if f is None: continue
    if side<0:
        tp2=min(be, se-1.5*(ssl-se)); r,R=sim(-1,se,ssl,tp2,f); out['S'].append(r-0.001*se/R)
    else:
        tp2=max(se, be+1.5*(be-bsl)); r,R=sim(1,be,bsl,tp2,f); out['L'].append(r-0.001*be/R)
for s,v in out.items():
    h=len(v)//2; print(s,'n',len(v),'TB',round(st.mean(v),3),'±',round(st.pstdev(v)/math.sqrt(len(v)),3),'nửa',round(st.mean(v[:h]),3),round(st.mean(v[h:]),3))
a=out['S']+out['L'];print('tất cả n',len(a),'TB',round(st.mean(a),3))
