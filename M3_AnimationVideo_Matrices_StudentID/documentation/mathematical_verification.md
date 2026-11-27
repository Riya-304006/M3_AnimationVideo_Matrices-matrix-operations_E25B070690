# Mathematical Verification

Every number shown in the video was worked out by hand (below) **and** checked by a program:

```bash
python tools/verify_math.py        # prints each check, ends with "ALL CHECKS PASSED"
```

The script also checks that the matrices hard-coded in `scenes/common.py` match the verified values. The interactive demo (`interactive_demo/script.js`) computes everything live and runs its own self-test in the browser console.

---

## The canteen data

|            | Rice | Paneer | Veg |
|------------|-----:|-------:|----:|
| Cost (₹)   | 20   | 60     | 30  |
| Calories   | 200  | 250    | 80  |
| Protein (g)| 4    | 18     | 3   |

$$A=\begin{bmatrix}20&60&30\\200&250&80\\4&18&3\end{bmatrix}\quad(3\times3:\ \text{properties}\times\text{ingredients})$$

Recipe book (columns are dishes, rows are ingredients):

| | D1 Rice-Veg Bowl | D2 Mixed Bowl | D3 Paneer-Veg Bowl |
|---|---:|---:|---:|
| Rice | 1 | 1 | 0 |
| Paneer | 0 | 1 | 2 |
| Veg | 1 | 1 | 1 |

$$B=\begin{bmatrix}1&1&0\\0&1&2\\1&1&1\end{bmatrix}\quad(3\times3:\ \text{ingredients}\times\text{dishes})$$

## 1. Matrix addition (Scene 3)

$$\begin{bmatrix}1&2\\3&4\end{bmatrix}+\begin{bmatrix}5&1\\2&3\end{bmatrix}=\begin{bmatrix}1+5&2+1\\3+2&4+3\end{bmatrix}=\begin{bmatrix}6&3\\5&7\end{bmatrix}$$ ✔

Both matrices are 2 × 2, so they can be added. A 2 × 2 plus a 2 × 3 cannot be added, because the third column has no partner (shown in red in the video).

## 2. Scalar multiplication (Scene 3)

$$2\begin{bmatrix}1&2\\3&4\end{bmatrix}=\begin{bmatrix}2&4\\6&8\end{bmatrix}$$ ✔ (every entry is multiplied by 2)

## 3. Dimensions and entries (Scene 2)

- A has 3 rows and 3 columns, so A is 3 × 3.
- a₂₃ is row 2 (Calories), column 3 (Veg): **80**. a₁₂ is row 1 (Cost), column 2 (Paneer): **60**. ✔

## 4. Traditional row-column method (Scene 4A, example from lecture sheet p. 3)

$$\begin{bmatrix}1&2\\2&5\end{bmatrix}\begin{bmatrix}3&1\\2&0\end{bmatrix}$$

| Entry | Calculation | Value |
|---|---|---|
| (1,1) | 1·3 + 2·2 = 3 + 4 | **7** |
| (1,2) | 1·1 + 2·0 = 1 + 0 | **1** |
| (2,1) | 2·3 + 5·2 = 6 + 10 | **16** |
| (2,2) | 2·1 + 5·0 = 2 + 0 | **2** |

Result: [[7, 1], [16, 2]] ✔

## 5. Column Multiplication: one recipe (Scene 4B)

v = [1, 0, 1]ᵀ (1 rice, 0 paneer, 1 veg). v has 3 entries because A has 3 columns.

$$Av = 1\begin{bmatrix}20\\200\\4\end{bmatrix}+0\begin{bmatrix}60\\250\\18\end{bmatrix}+1\begin{bmatrix}30\\80\\3\end{bmatrix}=\begin{bmatrix}20\\200\\4\end{bmatrix}+\begin{bmatrix}0\\0\\0\end{bmatrix}+\begin{bmatrix}30\\80\\3\end{bmatrix}=\begin{bmatrix}50\\280\\7\end{bmatrix}$$

Row by row: 20+0+30 = 50, 200+0+80 = 280, 4+0+3 = 7 ✔
Meaning: the Rice-Veg Bowl costs ₹50 and has 280 kcal and 7 g protein.

## 6. A matrix on the right is a recipe book (Scene 4C), column by column

| Column | Recipe | Combination of columns of A | Result |
|---|---|---|---|
| 1 | [1,0,1] | 1·C₁ + 0·C₂ + 1·C₃ = [20,200,4] + [0,0,0] + [30,80,3] | **[50, 280, 7]** |
| 2 | [1,1,1] | 1·C₁ + 1·C₂ + 1·C₃ = [20,200,4] + [60,250,18] + [30,80,3] | **[110, 530, 25]** |
| 3 | [0,2,1] | 0·C₁ + 2·C₂ + 1·C₃ = [0,0,0] + [120,500,36] + [30,80,3] | **[150, 580, 39]** |

$$AB=\begin{bmatrix}A\,r_1 & A\,r_2 & A\,r_3\end{bmatrix}=\begin{bmatrix}50&110&150\\280&530&580\\7&25&39\end{bmatrix}$$ ✔

## 7. Row Multiplication (Scene 4D), row by row

Row i of AB = (row i of A) · B = a weighted combination of the **rows of B**.

| Row of A | Combination of rows of B | Result |
|---|---|---|
| Cost [20, 60, 30] | 20·[1,1,0] + 60·[0,1,2] + 30·[1,1,1] = [20,20,0] + [0,60,120] + [30,30,30] | **[50, 110, 150]** |
| Calories [200, 250, 80] | 200·[1,1,0] + 250·[0,1,2] + 80·[1,1,1] = [200,200,0] + [0,250,500] + [80,80,80] | **[280, 530, 580]** |
| Protein [4, 18, 3] | 4·[1,1,0] + 18·[0,1,2] + 3·[1,1,1] = [4,4,0] + [0,18,36] + [3,3,3] | **[7, 25, 39]** |

**The row method and the column method give exactly the same AB.** ✔

## 8. Meaning of rows and columns of AB

- **Column j of AB** = A × (recipe j) = one complete finished dish (cost, calories, protein).
- **Row i of AB** = (row i of A) × B = one property (cost, calories or protein) across every dish.

## 9. Dimensions (Scene 5)

- (m × n)(n × p) = (m × p). For the canteen: (3 × 3)(3 × 3) = 3 × 3 ✔
- With meanings: (properties × ingredients)(ingredients × dishes) = (properties × dishes).
- A (3 × 3) times a 2 × 3 recipe book is **undefined**: 3 ≠ 2, so there is no amount for vegetables ✔ (the program confirms it raises an error).

## 10. Order matters (Scene 5)

$$BA=\begin{bmatrix}1&1&0\\0&1&2\\1&1&1\end{bmatrix}\begin{bmatrix}20&60&30\\200&250&80\\4&18&3\end{bmatrix}=\begin{bmatrix}220&310&110\\208&286&86\\224&328&113\end{bmatrix}\neq AB$$ ✔

Check one entry: (BA)₁₁ = 1·20 + 1·200 + 0·4 = 220.

## 11. Binary image shift (Scene 5, idea from lecture sheet p. 11–12)

$$X_0=\begin{bmatrix}0&0&0&0\\0&1&1&0\\0&1&1&0\\0&0&0&0\end{bmatrix},\quad U=\begin{bmatrix}0&1&0&0\\0&0&1&0\\0&0&0&1\\0&0&0&0\end{bmatrix},\quad UX_0=\begin{bmatrix}0&1&1&0\\0&1&1&0\\0&0&0&0\\0&0&0&0\end{bmatrix}$$

Row i of UX₀ is row i+1 of X₀ (ordinary real-number multiplication), so the block moves up one row ✔.
Left multiplication rearranges complete rows.

## 12. Statements checked for accuracy

- The column and row methods are **not** claimed to be always faster. The video says each viewpoint answers a different question (one entry / one dish / one property).
- The row method is stated correctly: a row vector on the left combines the **rows of the right-hand matrix** (B).
- "AB and BA need not be equal" is shown with a concrete counter-example rather than claimed in general.
