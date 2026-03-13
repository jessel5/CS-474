
from z3 import *

w = [Bool(f'w{i}') for i in range(8)]
g = [Bool(f'g{i}') for i in range(8)]
c = [Bool(f'c{i}') for i in range(8)]

s = Solver()

s.add(g[1])

s.add(And(w[0], g[0], c[0]))
s.add(And(Not(w[7]), Not(g[7]), Not(c[7])))

s.add(Implies(w[1], Not(g[1])))
s.add(Implies(g[1], Not(c[1])))
s.add(Implies(w[3], Not(g[3])))
s.add(Implies(g[3], Not(c[3])))
s.add(Implies(w[5], Not(g[5])))
s.add(Implies(g[5], Not(c[5])))
s.add(Implies(Not(w[2]), g[2]))
s.add(Implies(Not(g[2]), c[2]))
s.add(Implies(Not(w[4]), g[4]))
s.add(Implies(Not(g[4]), c[4]))
s.add(Implies(Not(w[6]), g[6]))
s.add(Implies(Not(g[6]), c[6]))

"""
(wi ∧ gi ∧ ci) ⇒ ((¬wj ∧ gj ∧ cj) ∨ (wj ∧ ¬gj ∧ cj) ∨ (wj ∧ gj ∧ ¬cj) ∨ (wj ∧ gj ∧ cj)), 
(¬wi ∧ gi ∧ ci) ⇒ ((¬wj ∧ gj ∧ cj) ∨ (¬wj ∧ ¬gj ∧ cj) ∨ (¬wj ∧ gj ∧ ¬cj)),
(wi ∧ ¬gi ∧ ci) ⇒ ((¬wj ∧ ¬gj ∧ cj) ∨ (wj ∧ ¬gj ∧ cj) ∨ (wj ∧ ¬gj ∧ ¬cj)), 
(wi ∧ gi ∧ ¬ci) ⇒ ((¬wj ∧ gj ∧ ¬cj) ∨ (wj ∧ ¬gj ∧ ¬cj) ∨ (wj ∧ gj ∧ ¬cj)), 
(¬wi ∧ ¬gi ∧ ci) ⇒ ((¬wj ∧ ¬gj ∧ cj) ∨ (¬wj ∧ ¬gj ∧ ¬cj)), 
(¬wi ∧ gi ∧ ¬ci) ⇒ ((¬wj ∧ gj ∧ ¬cj) ∨ (¬wj ∧ ¬gj ∧ ¬cj)), 
(wi ∧ ¬gi ∧ ¬ci) ⇒ ((wj ∧ ¬gj ∧ ¬cj) ∨ (¬wj ∧ ¬gj ∧ ¬cj)), 
(¬wi ∧ ¬gi ∧ ¬ci) ⇒ (¬wj ∧ ¬gj ∧ ¬cj) for all i ∈ {0, 2, 4, 6} and j = i + 1, 
"""

for i in range(0, 8, 2):
    s.add(Implies(And(w[i], g[i], c[i]), Or(And(Not(w[i+1]), g[i+1], c[i+1]), And(w[i+1], Not(g[i+1]), c[i+1]), And(w[i+1], g[i+1], Not(c[i+1])), And(w[i+1], g[i+1], c[i+1]))))
    s.add(Implies(And(Not(w[i]), g[i], c[i]), Or(And(Not(w[i+1]), g[i+1], c[i+1]), And(Not(w[i+1]), Not(g[i+1]), c[i+1]), And(Not(w[i+1]), g[i+1], Not(c[i+1])))))
    s.add(Implies(And(w[i], Not(g[i]), c[i]), Or(And(Not(w[i+1]), Not(g[i+1]), c[i+1]), And(w[i+1], Not(g[i+1]), c[i+1]), And(w[i+1], Not(g[i+1]), Not(c[i+1])))))
    s.add(Implies(And(w[i], g[i], Not(c[i])), Or(And(Not(w[i+1]), g[i+1], Not(c[i+1])), And(w[i+1], Not(g[i+1]), Not(c[i+1])), And(w[i+1], g[i+1], Not(c[i+1])))))
    s.add(Implies(And(Not(w[i]), Not(g[i]), c[i]), Or(And(Not(w[i+1]), Not(g[i+1]), c[i+1]), And(Not(w[i+1]), Not(g[i+1]), Not(c[i+1])))))
    s.add(Implies(And(Not(w[i]), g[i], Not(c[i])), Or(And(Not(w[i+1]), g[i+1], Not(c[i+1])), And(Not(w[i+1]), Not(g[i+1]), Not(c[i+1])))))
    s.add(Implies(And(w[i], Not(g[i]), Not(c[i])), Or(And(w[i+1], Not(g[i+1]), Not(c[i+1])), And(Not(w[i+1]), Not(g[i+1]), Not(c[i+1])))))
    s.add(Implies(And(Not(w[i]), Not(g[i]), Not(c[i])), And(Not(w[i+1]), Not(g[i+1]), Not(c[i+1]))))

"""
(wk ∧ gk ∧ ck) ⇒ (wl ∧ gl ∧ cl), 
(¬wk ∧ gk ∧ ck) ⇒ ((wl ∧ gl ∧ cl) ∨ (¬wl ∧ gl ∧ cl)),
(wk ∧ ¬gk ∧ ck) ⇒ ((wl ∧ gl ∧ cl) ∨ (wl ∧ ¬gl ∧ cl)),
(wk ∧ gk ∧ ¬ck) ⇒ ((wl ∧ gl ∧ cl) ∨ (wl ∧ gl ∧ ¬cl)),
(¬wk ∧ ¬gk ∧ ck) ⇒ ((¬wl ∧ gl ∧ cl) ∨ (wl ∧ ¬gl ∧ cl) ∨ (¬wl ∧ ¬gl ∧ cl)),
(¬wk ∧ gk ∧ ¬ck) ⇒ ((¬wl ∧ gl ∧ cl) ∨ (wl ∧ gl ∧ ¬cl) ∨ (¬wl ∧ gl ∧ ¬cl)),
(wk ∧ ¬gk ∧ ¬ck) ⇒ ((wl ∧ ¬gl ∧ cl) ∨ (wl ∧ gl ∧ ¬cl) ∨ (wl ∧ ¬gl ∧ ¬cl)),
(¬wk ∧ ¬gk ∧ ¬ck) ⇒ ((¬wl ∧ ¬gl ∧ cl) ∨ (¬wl ∧ gl ∧ ¬cl) ∨ (wl ∧ ¬gl ∧ ¬cl) ∨ (¬wl ∧ ¬gl ∧ ¬cl)) for all k ∈ {1, 3, 5} and l = k + 1
"""
for k in range(1, 6, 2):
    s.add(Implies(And(w[k], g[k], c[k]), And(w[k+1], g[k+1], c[k+1])))
    s.add(Implies(And(Not(w[k]), g[k], c[k]), Or(And(w[k+1], g[k+1], c[k+1]), And(Not(w[k+1]), g[k+1], c[k+1]))))
    s.add(Implies(And(w[k], Not(g[k]), c[k]), Or(And(w[k+1], g[k+1], c[k+1]), And(w[k+1], Not(g[k+1]), c[k+1]))))
    s.add(Implies(And(w[k], g[k], Not(c[k])), Or(And(w[k+1], g[k+1], c[k+1]), And(w[k+1], g[k+1], Not(c[k+1])))))
    s.add(Implies(And(Not(w[k]), Not(g[k]), c[k]), Or(And(Not(w[k+1]), g[k+1], c[k+1]), And(w[k+1], Not(g[k+1]), c[k+1]), And(Not(w[k+1]), Not(g[k+1]), c[k+1]))))
    s.add(Implies(And(Not(w[k]), g[k], Not(c[k])), Or(And(Not(w[k+1]), g[k+1], c[k+1]), And(w[k+1], g[k+1], Not(c[k+1])), And(Not(w[k+1]), g[k+1], Not(c[k+1])))))
    s.add(Implies(And(w[k], Not(g[k]), Not(c[k])), Or(And(w[k+1], Not(g[k+1]), c[k+1]), And(w[k+1], g[k+1], Not(c[k+1])), And(w[k+1], Not(g[k+1]), Not(c[k+1])))))
    s.add(Implies(And(Not(w[k]), Not(g[k]), Not(c[k])), Or(And(Not(w[k+1]), Not(g[k+1]), c[k+1]), And(Not(w[k+1]), g[k+1], Not(c[k+1])), And(w[k+1], Not(g[k+1]), Not(c[k+1])), And(Not(w[k+1]), Not(g[k+1]), Not(c[k+1])))))

if s.check() == sat:
    print("Success! Solution found:")
    m = s.model()
    print("Step | Wolf  | Goat  | Cabbage")
    print("------------------------------")
    
    for i in range(8):
        wolf = "L" if is_true(m[w[i]]) else "R"
        goat = "L" if is_true(m[g[i]]) else "R"
        cabb = "L" if is_true(m[c[i]]) else "R"
        
        print(f" {i}   |   {wolf}   |   {goat}   |   {cabb}")
else:
    print("No solution found. Check your constraints for contradictions!")