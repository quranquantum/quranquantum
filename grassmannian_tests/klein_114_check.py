# Finite check of the 114 fibre twist: build the mapping torus of rho on the ring Z/114
# as a square complex and compute its Euler characteristic and orientability.
N = 114
rho = lambda i: (N + 1 - i)            # positions 1..114
pos = range(1, N + 1)
def nxt(i): return i % N + 1           # ring neighbour i -> i+1 (114 -> 1)

# rho is an involution without fixed point and reverses ring order
assert all(rho(rho(i)) == i for i in pos)
assert all(rho(i) != i for i in pos)
assert all(rho(nxt(i)) == (rho(i) - 2) % N + 1 for i in pos)    # neighbours stay neighbours, direction reversed

def mapping_torus(rot):
    """vertices (i,0)~(i,1) glued by (x,1) ~ (rot(x),0): vertices are the 114 positions at level 0"""
    V = N
    E_ring = N                          # one ring of edges at level 0
    E_vert = N                          # one vertical edge from (i,0) to (i,1)~(rot(i),0)
    # a square for each ring edge (i,i+1): bottom (i,i+1) at level 0, top (rot i, rot i+1) at level 1=level 0
    F = N
    # every square must have top edge = a ring edge: check
    for i in pos:
        a, b = rot(i), rot(nxt(i))
        assert b == nxt(a) or a == nxt(b), (i, a, b)
    return V - (E_ring + E_vert) + F

chi_rho = mapping_torus(rho)
rot57 = lambda i: (i + 57 - 1) % N + 1
chi_rot = mapping_torus(rot57)

# orientation character: carry the ring direction once round the base
def direction_after(rot):
    # +1 if ring direction preserved (nxt maps to nxt), -1 if reversed
    d = {1 if rot(nxt(i)) == nxt(rot(i)) else -1 for i in pos}
    assert len(d) == 1
    return d.pop()
print("rho: chi =", chi_rho, "direction factor =", direction_after(rho), "rho^2 factor =", direction_after(lambda i: rho(rho(i))))
print("rotation by 57: chi =", chi_rot, "direction factor =", direction_after(rot57))
print("S->D:", sorted(rho(i) for i in range(1, 16)) == list(range(100, 115)), " C->C:", sorted(rho(i) for i in range(16, 100)) == list(range(16, 100)))
print("middle pair:", rho(57))
