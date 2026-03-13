from z3 import *

#∃l1, l2, l3, l4, u1, u2, u3, u4 ((l1 < u1) ∧ (l2 < u2) ∧ (l3 < u3) ∧ (l4 < u4) ∧ ((u1 < l3) ∨ (u3 < l1)) ∧ ((u2 < l4) ∨ (u4 < l2)) ∧ ¬((u1 < l2) ∨ (u2 < l1)) ∧ ¬((u1 < l4) ∨ (u4 < l1)) ∧ ¬((u2 < l3) ∨ (u3 < l2)) ∧ ¬((u3 < l4) ∨ (u4 < l3)))
s = Solver()
l1,l2,l3,l4,u1,u2,u3,u4 = Reals('l1 l2 l3 l4 u1 u2 u3 u4')
f1 = Exists([l1, l2, l3, l4, u1, u2, u3, u4], And(l1 < u1, l2 < u2, l3 < u3, l4 < u4, Or(u1 < l3, u3 < l1), Or(u2 < l4, u4 < l2), Not(Or(u1 < l2, u2 < l1)), Not(Or(u1 < l4, u4 < l1)), Not(Or(u2 < l3, u3 < l2)), Not(Or(u3 < l4, u4 < l3))))
s.add(f1)
if s.check() == sat:
    print("This is an interval graph")
else:
    print("This is not an interval graph")