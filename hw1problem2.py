from z3 import *

au, av, aw, ax, ay, az = Bools('au av aw ax ay az')
bu, bv, bw, bx, by, bz = Bools('bu bv bw bx by bz')
cu, cv, cw, cx, cy, cz = Bools('cu cv cw cx cy cz')

s = Solver()

s.add(Or(And(au, av), And(au, aw), And(au, ax), And(au, ay), And(au, az), \
         And(av, aw), And(av, ax), And(av, ay), And(av, az), \
         And(aw, ax), And(aw, ay), And(aw, az), \
         And(ax, ay), And(ax, az), \
         And(ay, az)))

s.add(And(by, bz))
s.add(And(cw, cx))
s.add(Implies(au, Not(bu)))
s.add(Implies(au, Not(cu)))
s.add(Implies(bu, Not(au)))
s.add(Implies(bu, Not(cu)))
s.add(Implies(cu, Not(au)))
s.add(Implies(cu, Not(bu)))
s.add(Implies(av, Not(bv)))
s.add(Implies(av, Not(cv)))
s.add(Implies(bv, Not(av)))
s.add(Implies(bv, Not(cv)))
s.add(Implies(cv, Not(av)))
s.add(Implies(cv, Not(bv)))
s.add(Implies(aw, Not(bw)))
s.add(Implies(aw, Not(cw)))
s.add(Implies(bw, Not(aw)))
s.add(Implies(bw, Not(cw)))
s.add(Implies(cw, Not(aw)))
s.add(Implies(cw, Not(bw)))
s.add(Implies(ax, Not(bx)))
s.add(Implies(ax, Not(cx)))
s.add(Implies(bx, Not(ax)))
s.add(Implies(bx, Not(cx)))
s.add(Implies(cx, Not(ax)))
s.add(Implies(cx, Not(bx)))
s.add(Implies(ay, Not(by)))
s.add(Implies(ay, Not(cy)))
s.add(Implies(by, Not(ay)))
s.add(Implies(by, Not(cy)))
s.add(Implies(cy, Not(ay)))
s.add(Implies(cy, Not(by)))
s.add(Implies(az, Not(bz)))
s.add(Implies(az, Not(cz)))
s.add(Implies(bz, Not(az)))
s.add(Implies(bz, Not(cz)))
s.add(Implies(cz, Not(az)))
s.add(Implies(cz, Not(bz)))
s.add(Not(bu))
s.add(Not(bv))
s.add(Not(bw))
s.add(Not(bx))
s.add(Not(cu))
s.add(Not(cv))
s.add(Not(cy))
s.add(Not(cz))
s.add(Implies(av, Not(ax))) #A
s.add(Implies(bv, Not(bx))) #B
s.add(Implies(cv, Not(cx))) #C

if s.check() == sat:
    m = s.model()
    print("a:", [m.evaluate(au), m.evaluate(av), m.evaluate(aw), m.evaluate(ax), m.evaluate(ay), m.evaluate(az)])
    print("b:", [m.evaluate(bu), m.evaluate(bv), m.evaluate(bw), m.evaluate(bx), m.evaluate(by), m.evaluate(bz)])
    print("c:", [m.evaluate(cu), m.evaluate(cv), m.evaluate(cw), m.evaluate(cx), m.evaluate(cy), m.evaluate(cz)])
else:
    print("No solution found.")