"""Independent verification of every number shown in the video.
Run:  python tools/verify_math.py   (pure Python, no numpy needed)."""

def matmul(X, Y):
    assert len(X[0]) == len(Y), f"incompatible: {len(X)}x{len(X[0])} times {len(Y)}x{len(Y[0])}"
    return [[sum(X[i][k] * Y[k][j] for k in range(len(Y))) for j in range(len(Y[0]))] for i in range(len(X))]

def col(M, j): return [r[j] for r in M]

A  = [[20, 60, 30], [200, 250, 80], [4, 18, 3]]
B  = [[1, 1, 0], [0, 1, 2], [1, 1, 1]]
AB_expected = [[50, 110, 150], [280, 530, 580], [7, 25, 39]]

# 1. addition and scalar multiplication
P = [[1, 2], [3, 4]]; Q = [[5, 1], [2, 3]]
S = [[P[i][j] + Q[i][j] for j in range(2)] for i in range(2)]
assert S == [[6, 3], [5, 7]], S
assert [[2 * x for x in r] for r in P] == [[2, 4], [6, 8]]
print("Addition  A+B =", S, "OK")
print("Scalar    2A  =", [[2 * x for x in r] for r in P], "OK")

# 2. traditional row-column: entry (1,1) of AB
e11 = sum(A[0][k] * B[k][0] for k in range(3))
print("Row1(A).Col1(B) = 20*1 + 60*0 + 30*1 =", e11); assert e11 == 50

# 3. column method, recipe v = (1,0,1)
v = [1, 0, 1]
Av = [sum(v[k] * col(A, k)[i] for k in range(3)) for i in range(3)]
print("Av = 1*C1 + 0*C2 + 1*C3 =", Av); assert Av == [50, 280, 7]

# 4. column method for every column of B
cols = []
for j in range(3):
    r = col(B, j)
    c = [sum(r[k] * col(A, k)[i] for k in range(3)) for i in range(3)]
    print(f"A * recipe{j+1} {r} =", c, f"  ({' + '.join(f'{r[k]}*C{k+1}' for k in range(3))})")
    cols.append(c)
AB_cols = [[cols[j][i] for j in range(3)] for i in range(3)]

# 5. row method for every row of A
AB_rows = []
for i in range(3):
    row = [sum(A[i][k] * B[k][j] for k in range(3)) for j in range(3)]
    print(f"row{i+1}(A) {A[i]} * B =", row, f"  ({' + '.join(f'{A[i][k]}*R{k+1}(B)' for k in range(3))})")
    AB_rows.append(row)

AB = matmul(A, B)
assert AB == AB_cols == AB_rows == AB_expected
print("AB (entry / column / row methods all agree) =", AB)

# 6. dimensions & non-commutativity
print("dims: A 3x3, B 3x3, AB", f"{len(AB)}x{len(AB[0])}")
BA = matmul(B, A)
print("BA =", BA, "-> AB == BA ?", AB == BA)
assert AB != BA

# 7. incompatible example used in scene 5: (3x3)(2x3) has no meaning
try:
    matmul(A, [[1, 1, 0], [0, 1, 2]]); raise SystemExit("should have failed")
except AssertionError as e:
    print("Incompatible example correctly rejected:", e)

# 8. scene 4A warm-up example (from the lecture sheet): [[1,2],[2,5]] [[3,1],[2,0]]
P2 = matmul([[1, 2], [2, 5]], [[3, 1], [2, 0]])
print("Scene 4A example:", P2, " (1*3+2*2=7, 1*1+2*0=1, 2*3+5*2=16, 2*1+5*0=2)")
assert P2 == [[7, 1], [16, 2]]

# 9. BA shown in scene 5
assert BA == [[220, 310, 110], [208, 286, 86], [224, 328, 113]]

# 10. binary image shift in scene 5: U X0 moves every row up by one
X0 = [[0, 0, 0, 0], [0, 1, 1, 0], [0, 1, 1, 0], [0, 0, 0, 0]]
U = [[0, 1, 0, 0], [0, 0, 1, 0], [0, 0, 0, 1], [0, 0, 0, 0]]
UX0 = matmul(U, X0)
print("U X0 =", UX0)
assert UX0 == [[0, 1, 1, 0], [0, 1, 1, 0], [0, 0, 0, 0], [0, 0, 0, 0]]

# 11. the numbers hard-coded in the scene files match these checks
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
try:
    from scenes.common import A_DATA, B_DATA, AB_DATA
    assert A_DATA == A and B_DATA == B and AB_DATA == AB_expected
    print("scenes/common.py data matches the verified values")
except ImportError:
    print("(manim not importable here; skipped scene-data cross-check)")

print("\nALL CHECKS PASSED")
