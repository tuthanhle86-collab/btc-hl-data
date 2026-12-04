# P92: lệnh bán chờ tại EMA20 4H (ngày + 4H giảm) — tỷ lệ khớp trong 24 giờ theo khoảng cách (ATR 1H) và kết quả nhóm xa
exec(open('p65.py').read().split('out={}')[0])
from collections import defaultdict
g=defaultdict(lambda:[0,0,[]]); last=-10**9
for kk in range(30,len(k4)-12):
    k=k4[kk]; i=h4[k][-1]
    if i+300>=n or i-last<16 or i<100: continue
    dk=T[i]//86400000-1
    if dk not in idd or not cd[idd[dk]]<ed[idd[dk]]: continue
    A=a4[kk]; em=e4[kk]
    if not C[i]<em-0.3*A: continue
    a1=atr[i1[T[i]//3600000]]; dist=(em-C[i])/a1
    b='<2' if dist<2 else '2-3' if dist<3 else '3-4.5' if dist<4.5 else '>=4.5'
    f=None
    for j in range(i+1,min(n,i+97)):
        if H[j]>=em+10: f=j;break
    last=i; g[b][0]+=1
    if f is None: continue
    g[b][1]+=1; e=em; R=0.5*A; sl=e+R; tp1=e-R; tp2=e-2.5*R; half=False; res=0; r=None
    for j in range(f,min(n,f+193)):
        if H[j]>=sl: r=res+(0 if half else -1); break
        if not half and L[j]<=tp1: half=True; res=0.5; sl=e
        if half and L[j]<=tp2: r=res+1.25; break
    if r is None: r=res+(0.5 if half else 1)*(e-C[min(n-1,f+192)])/R
    g[b][2].append(r-0.001*e/R)
for b in ['<2','2-3','3-4.5','>=4.5']:
    s,fl,rs=g[b]; print(b,'ATR1H: tín hiệu',s,'khớp 24h',fl,f'{fl/max(s,1):.0%}','TB',round(st.mean(rs),3) if rs else None)
