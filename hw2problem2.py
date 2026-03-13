from z3 import *

s = Solver()

l1, l2, u1, u2, w, z = Reals('l1 l2 u1 u2 w z')
f1 = ForAll(z, 
            Implies(And(l1 < z, z < u1, l2 < z, z < u2), 
                    Exists(w, And(l1 < w, w < u1, l2 < w, w < u2, w != z))))

f2 = True

s.add(f1 != f2)
if s.check() != sat:
    print("The two formulas are equivalent")
