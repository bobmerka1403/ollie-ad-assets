from score import *
T=eval(open('takes.txt').read());O=orig();best={}
for p,i0,n in T:
    for k,z in split(p,i0,n).items():
        j=judge(z,k,O);best.setdefault(k,[]).append((total(j),p.split('/')[-1][:-4],j,z))
for k in range(len(M)):
    print(f'{M[k][0]:5.1f} {M[k][1][:34]:34}',' || '.join(f"{p} s{s:+.2f} vorm{j['cor']:+.2f} hoog{j['dm']:+.0f} ber{j['rng']:.0f}/{j['orng']:.0f} duur{j['d']:.2f}/{j['room']:.2f}" for s,p,j,z in sorted(best.get(k,[]),key=lambda q:-q[0])[:3]))
pickle.dump(best,open('aud/best.pkl','wb'))
