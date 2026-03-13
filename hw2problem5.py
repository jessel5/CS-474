from z3 import *

s1 = Solver()
p1 = Bool('p1')
q1 = Bool('q1')
r1 = Bool('r1')
#(q ∨ ¬r) ∧ (¬p ∨ r) ∧ (¬q ∨ r ∨ p) ∧ (p ∨ q ∨ ¬q) ∧ (¬r ∨ q)
f1 = And(Or(q1, Not(r1)), 
           Or(Not(p1), r1), 
           Or(Not(q1), r1, p1), 
           Or(p1, q1, Not(q1)), 
           Or(Not(r1), q1))
s1.add(f1)
if s1.check() == sat:
    print("The original formula is satisfiable")
    
#(q ∨ ¬r) ∧ (¬p ∨ r) ∧ (q ∨ ¬p) ∧ (¬q ∨ r)
f2 = And(Or(q1, Not(r1)), 
           Or(Not(p1), r1), 
           Or(q1, Not(p1)), 
           Or(Not(q1), r1))

s = Solver()
s.add(f1 != f2)
if s.check() != sat:
    print("The two formulas are equivalent")