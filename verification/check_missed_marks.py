#!/usr/bin/env python3
"""Independent finite checks; the asymptotic theorem is proved analytically."""
import itertools
import math
import random


def L(k, x):
    return x if k == 0 else -math.expm1(-2*k*x)/(2*k)


def D(k, x):
    if k == 0:
        return x*x
    if abs(k*x) < 1e-5:
        z = 2*k*x
        return x*x*(1-z/3+z*z/12-z**3/60)
    return x/k + math.expm1(-2*k*x)/(2*k*k)


def objective(w, kap, x):
    return sum(wi*wi*D(ki, xi) for wi,ki,xi in zip(w,kap,x)) + 2*sum(
        w[i]*w[j]*L(kap[i],x[i])*L(kap[j],x[j])
        for i in range(len(w)) for j in range(i)
    )


def cell_kernel(k, m):
    # exact integrals of exp(-2*k*|u-v|), constant values on m cells
    h=1/m
    return [[D(k,h) if i == j else math.exp(-2*k*(abs(i-j)-1)*h)*L(k,h)**2
             for j in range(m)] for i in range(m)]


def cell_L(k,m):
    h=1/m
    return [math.exp(-2*k*i*h)*L(k,h) for i in range(m)]


def quadratic(p, mat):
    return sum(x*y*mat[i][j] for i,x in enumerate(p) for j,y in enumerate(p))


def dot(x,y):
    return sum(a*b for a,b in zip(x,y))


def check_density():
    tested=0
    rng=random.Random(271)
    m=6
    profiles=list(itertools.product((-1.,0.,1.),repeat=m))
    profiles += [[rng.uniform(-1,1) for _ in range(m)] for _ in range(1000)]
    for k in [0.,0.01,0.5,3.,10.]:
        mat=cell_kernel(k,m)
        lin=cell_L(k,m)
        for p in profiles:
            mass=sum(abs(x) for x in p)/m
            assert quadratic(p,mat) <= D(k,mass)+1e-12
            assert abs(dot(p,lin)) <= L(k,mass)+1e-12
            tested+=1
        for j in range(m+1):
            p=[float(i<j) for i in range(m)]
            assert abs(quadratic(p,mat)-D(k,j/m))<1e-12
            assert abs(dot(p,lin)-L(k,j/m))<1e-12
    # Mixed signs, cross sensor kernel factorizes.
    w=(1.,3.)
    k=(0.2,3.)
    mats=[cell_kernel(kv,m) for kv in k]
    lins=[cell_L(kv,m) for kv in k]
    for _ in range(2000):
        p=[[rng.uniform(-1,1) for _ in range(m)] for _ in range(2)]
        actual=sum(w[i]**2*quadratic(p[i],mats[i]) for i in range(2))
        actual+=2*w[0]*w[1]*dot(p[0],lins[0])*dot(p[1],lins[1])
        upper=objective(w,k,[sum(abs(z) for z in pi)/m for pi in p])
        assert actual<=upper+1e-12
        tested+=1
    return tested


def check_finite():
    # Scheduled perfect-report corrections on [0,tau], not clipped.
    # Hidden/report signs yield exact kernels; suffix and cross terms use gamma.
    # Poisson clipping probability (Chernoff), and terminal-grid proxy MSE
    # are upper bounds rather than an assertion of exact finite cap optimum.
    gam=1.; kap=2.; b=0.75
    alpha=min(1,b/gam)
    target=D(kap,alpha)
    print("one-sensor exact critical-limit target:",target)
    for T in [100.,1000.,10000.,1000000.,100000000.]:
        mu=kap/T; lam=gam-mu
        a=max(0.,alpha-T**(-0.25))
        tau=a*T
        moment=D(mu,tau)+D(gam,T-tau)+2*L(mu,tau)*L(gam,T-tau)
        B=math.floor(b*T)
        mean=lam*tau
        # P(Poisson(mean)> B) <= exp(- [k log(k/mean) -k + mean]).
        k=B+1
        clip=math.exp(-k*math.log(k/mean)+k-mean) if 0<mean<k else (0 if mean==0 else 1)
        h=math.sqrt(T/gam)
        proxy=4*h*h*(kap+kap*kap)/(T*T)
        print(f"T={T:g}: unclipped F/T²={moment/T**2:.9f}, "
              f"clip bound {clip:.3g}, normalized grid MSE bound {proxy:.3g}")
    assert abs(moment/T**2-target)<0.01
    # Perfect monitoring, fixed misses and vanishing-action limiting cases.
    assert abs(D(0,alpha)-alpha**2)<1e-14
    assert D(10,1)<0.1
    assert D(1/1000,0)==0
    assert abs(objective((1,3),(0,0),(0.8,0.1))-(0.8+3*0.1)**2)<1e-12


def cnot(bits,control,target):
    out=list(bits);out[target] ^= out[control]
    return tuple(out)


def swap(bits,i,j):
    out=list(bits);out[i],out[j]=out[j],out[i]
    return tuple(out)


def check_circuit():
    # bits are (reference,sensor,scratch).
    for j,e in itertools.product((0,1),repeat=2):
        x=(j,j^e,0)
        # coherent parity logging leaves sensor unchanged and is branch blind.
        y=cnot(cnot(x,1,2),0,2)
        assert y==(j,j^e,e)
        # original charged refresh: restore sensor, retain syndrome.
        z=cnot(swap(cnot(x,0,1),1,2),0,1)
        assert z==(j,j,e)
    # On unrestricted computational basis, refresh output sensor = a xor c;
    # hence conjugation of physical Z_s = Z_a Z_c, at action norm 1.
    for a,s,c in itertools.product((0,1),repeat=3):
        assert cnot(swap(cnot((a,s,c),0,1),1,2),0,1)[1]==a^c


def check_refresh():
    # Integral of a telegraph sign: solve the characteristic function via
    # second-order ODE phi''_time+2*gamma*phi'_time+omega^2*phi=0,
    # phi(0)=1, phi'_time(0)=i*omega.
    import cmath
    gam,h=1.,1.
    def phi(omega):
        d=cmath.sqrt(gam*gam-omega*omega)
        return math.exp(-gam*h)*(cmath.cosh(h*d)+(gam+1j*omega)*cmath.sinh(h*d)/d)
    for n in (1,3,20):
        eps=1e-7
        slope=((phi(eps)**n-phi(-eps)**n)/(2*eps)).imag
        assert abs(slope - n*L(gam,h)) < 1e-9
    c=(L(gam,h)/h)**2
    print("refresh at b=gamma=1:",c, "; sign at kappa=10:",D(10,1))
    assert c>D(10,1)


def check_terminal_record_readout():
    # Actual five-qubit state-vector readout with two sensors and one grid
    # syndrome per sensor. All sample paths have identical grid and final
    # syndromes but different hidden timestamps. Not a Poisson sampling claim.
    import cmath
    w=(0.8,1.3)
    paths=[(0.1,0.7),(0.4,0.9)]
    exposures=[sum(wi*(2*t-1) for wi,t in zip(w,path)) for path in paths]
    def permute(state, transform):
        out=[0j]*len(state)
        for i,v in enumerate(state):
            out[transform(i)]=v
        return out
    def run(path,omega):
        state=[0j]*32; state[0]=state[7]=1/math.sqrt(2)
        events=sorted([(path[0],1),(path[1],2),(.5,0)])
        previous=0.
        for time,sensor in events+[(1.,-1)]:
            dt=time-previous;previous=time
            for i in range(32):
                signal=sum(wi*(-1)**((i>>(j+1))&1) for j,wi in enumerate(w))
                state[i]*=cmath.exp(-.5j*omega*dt*signal)
            if sensor>0:
                state=permute(state,lambda i: i^(1<<sensor))
            if sensor==0:
                for j in (1,2):
                    state=permute(state,lambda i: i^((((i>>j)^i)&1)<<(j+2)))
        # Intermediate record is (1,0), final syndrome (1,1); neither
        # distinguishes logical branch. The terminal parity Y_ref X_s1 X_s2
        # flips the first three bits and has phase set by the reference bit.
        for i,v in enumerate(state):
            if abs(v)>1e-13:
                assert ((i>>3)&3)==1
                assert (((i>>1)^i)&1)==1 and (((i>>2)^i)&1)==1
        parity=sum(state[i^7].conjugate()*(1j if i&1==0 else -1j)*v
                   for i,v in enumerate(state))
        assert abs(parity.imag)<1e-12
        return parity.real
    for omega in (-.3,0.,.2):
        for path,A in zip(paths,exposures):
            assert abs(run(path,omega)-math.sin(omega*A))<1e-12
    eps=1e-6
    observed_slope=sum(run(p,eps)-run(p,-eps) for p in paths)/(4*eps)
    wanted=sum(exposures)/2
    assert abs(observed_slope-wanted)<1e-9
    assert wanted*wanted<sum(a*a for a in exposures)/2
    print("terminal-record circuit:",len(paths),"indistinguishable syndrome paths;",
          "score slope",wanted,", conditional FI",wanted*wanted)



def main():
    print("exact integrated-kernel profiles checked:",check_density())
    w=(1.,3.);kap=(0.,3.)
    old=objective(w,kap,(0.,.5)); split=objective(w,kap,(.8,.1))
    print("two-sensor old schedule",old,"versus feasible split",split,
          "and pure site-1",1.)
    assert split > old and split>1.
    check_finite()
    check_circuit()
    check_refresh()
    check_terminal_record_readout()
    print("PASS; tested finite kernels, crossover and circuit, not exhaustive novelty or a finite-cap optimum")

if __name__ == "__main__":
    main()
