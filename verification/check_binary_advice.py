"""How valuable is a partial hint about either of two future matchings?"""
from math import log2, sqrt, hypot

p, s = .75, .5
# The early projector mixture in coordinates u=(1,0), v=(s,sqrt(1-s*s)).
a = p+(1-p)*s*s
d = (1-p)*(1-s*s)
b = (1-p)*s*sqrt(1-s*s)
eigenvalue = (a+d+hypot(a-d, 2*b))/2
gram = (1+sqrt(1-4*p*(1-p)*(1-s*s)))/2
assert abs(eigenvalue-gram) < 1e-12
info = 1+p*log2(p)+(1-p)*log2(1-p)
print("Symmetric hint", eigenvalue, "random full disclosure", info+(1-info)*(1+s)/2)
print("OK")
