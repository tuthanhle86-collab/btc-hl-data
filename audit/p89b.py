# P89b: bán chờ tại EMA20 1H so với EMA20 4H khi ngày + 4H giảm; quản lý hệ E (TP1 1R 50% → BE, TP2 2.5R, giữ 48h, chờ 24h)
exec(open('p65.py').read().split('out={}')[0])
def run(mode,deep=None):
    out=[]; last=-10**9
    for kk in range(30,len(k4)-12):
        k=k4[kk]; i=h4[k][-1]
        if i+300>=n or i-last<16 or i<100: continue
        dk=T[i]//86400000-1
        if dk not in idd or not cd[idd[dk]]<ed[idd[dk]]: continue
        if deep is not None and not cd[idd[dk]]<ed[idd[dk]]*(1-deep): continue
        A=a4[kk]; em=e4[kk]
        if not C[i]<em-0.3*A: continue
        kh=T[i]//3600000
        lvl=em if mode=='4h' else e1[i1[kh]]
        if mode=='1h' and lvl<=C[i]+10: continue
        f=None
        for j in range(i+1,min(n,i+97)):
            if H[j]>=lvl+10: f=j;break
        if f is None: continue
        last=i; e=lvl; R=0.5*A; sl=e+R; tp1=e-R; tp2=e-2.5*R; half=False; res=0; r=None
        for j in range(f,min(n,f+193)):
            if H[j]>=sl: r=res+(0 if half else -1); break
            if not half and L[j]<=tp1: half=True; res=0.5; sl=e
            if half and L[j]<=tp2: r=res+0.5*2.5; break
        if r is None: r=res+(0.5 if half else 1)*(e-C[min(n-1,f+192)])/R
        out.append(r-0.001*e/R)
    if not out: return 0
    h=len(out)//2
    return len(out),round(st.mean(out),3),round(st.pstdev(out)/math.sqrt(len(out)),3),round(st.mean(out[:h]),3),round(st.mean(out[h:]),3)
for m in ['1h','4h']:
    print(m,'tất cả',run(m),'| giá ngày < EMA20 ngày −15%',run(m,0.15))
