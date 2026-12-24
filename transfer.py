import math
def transfer(mu,r1,r2):
    """Return (dv1,dv2,total,time) in SI units; assumes two-body circular endpoints."""
    if not all(math.isfinite(v) and v>0 for v in (mu,r1,r2)): raise ValueError("mu and radii must be finite and positive")
    if r1==r2:return 0.,0.,0.,0.
    a=(r1+r2)/2; v1=math.sqrt(mu/r1);v2=math.sqrt(mu/r2)
    vt1=math.sqrt(mu*(2/r1-1/a));vt2=math.sqrt(mu*(2/r2-1/a))
    dv1=abs(vt1-v1);dv2=abs(v2-vt2);tof=math.pi*math.sqrt(a**3/mu)
    return dv1,dv2,dv1+dv2,tof
