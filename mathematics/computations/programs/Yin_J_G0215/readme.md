---
author: Yin
---

# Exact determinants for columns chosen by quadratic residues

<a id="statement"></a>
## Question and scope

For the [mixed matrix in C917 v198](../../../claims/Yin_C_G0917_v198.md#columns), can both integer circulants be unimodular while their selected Gram columns give a determinant greater than one?
This calculation supplies [two finite witnesses](../../../claims/Yin_C_G0917_v198.md#witnesses) and checks one instance of the [squarefree construction](../../../claims/Yin_C_G0917_v198.md#family).
The research delegate who developed the proof draft for Yin prepared these certificates on 2026-12-15 UTC for [G0001](../../../tasks/Yin_T_G0001_v1.md#decision-resume-adjacent-and-trace) under the [joint contract](../../../tasks/Yin_T_G0002_v1.md#contract).

Throughout, coefficients are in ascending order, rows and columns are numbered from zero, and \(S e_c=e_{c+1\bmod q}\).
Use \(B=P(S)\), \(A=F_j(S)\) and the [full powers of C917 v152](../../../claims/Yin_C_G0917_v152.md#transfer).
The \(c\)-th column of \(M\) comes from \(A^\top A\) exactly when \(c\) is a nonzero square modulo \(q\), and from \(B^\top B\) otherwise.
The [determinant comparison](../../../claims/Yin_C_G0917_v198.md#statement) uses \(\Delta=\det M\) with no normalization of matrix entries.

<a id="programs"></a>
## Files

[certificate.py](certificate.py) contains the inputs, the matrix construction, the exact determinant calculations and the checks.
It needs no stored matrix or output file.
The two inputs at \(j=2\) are
\[
 \begin{array}{c|l|l}
 q&P&F_2\\ \hline
 11&1-z^2+z^4&1-2z+3z^2-2z^3+z^4\\
 37&1+z-z^3-z^4-z^5-z^6-z^7+z^9+z^{10}
   &1-z-z^3+z^4-z^5+z^6-z^7-z^9+z^{10}.
 \end{array}
\]
The second input is [Lehmer's polynomial](../../../claims/Yin_C_G0226_v1.md#lehmer-joint-prime-control).
At \(j=5,q=101\) take \(P_0=1-3z+z^2\), \(v=\Phi_{42}=\Phi_6(z^7)/\Phi_6(z)\) and \(\Phi_6=1-z+z^2\).
The script forms \(P=P_0 v(z^5)/v(z)=P_0\Phi_{210}\) by exact monic division and \(F_5=(1-123z+z^2)v^4\).
This uses \(r=2,s=3,\ell_1=7,t=1\) in the family.

### Checking the full powers and matrix entries

The routine `verify_power` evaluates the determinant of multiplication by \(P(w)\) modulo \(w^j-h\) in the power basis for each integer \(1\le h\le d+1\), where \(d=\deg P\).
It expands this determinant by permutations of the \(j\) columns.
Evaluation at the distinct complex roots of \(w^j=h\) diagonalizes multiplication, so reciprocity gives
\[
          \prod_{w^j=h}P(w)
       =  \prod_{\beta}\prod_{w^j=h}(1-\beta w)
       =  \prod_\beta(1-\beta^j h)=F_j(h).
\]
Agreement at \(d+1\) arguments checks the complete proposed polynomial of degree \(d\).
The script also checks monicity, reciprocity, the two primes by trial division and \(q>2d\).

The script builds the circulants by modular indexing and checks their columns against rotations of the zero-extended coefficient lists.
It forms the selected Gram columns by integer dot products.
For a second construction, a reciprocal polynomial \(g\) contributes the cyclic shift of \(z^{-d}g(z)^2\) by the column index.
The script multiplies coefficients directly, pads to length \(q\), rotates by \(-d\) and checks all entries against the first construction.
It tests the square condition both with the full nonzero list and with representatives \(1,\ldots,(q-1)/2\) modulo sign.

### Exact determinant arithmetic

For each of \(B,A,M\), the routine `determinant` swaps a nonzero pivot into position and changes each row needing elimination by \(R\gets(pR-aR_{\rm pivot})/g\).
Here \(p\) is the pivot, \(a\) is the entry being cleared and \(g\) is the positive gcd of the new tail before division.
All preceding entries are zero in that row after clearing.
The routine multiplies its correction factor by \(g/p\) and changes its sign at every swap.
A zero tail or a missing pivot gives determinant zero.
Otherwise the corrected product of the diagonal entries gives the original determinant and is checked for integrality.

The routine `rational_determinant` uses exact fractions, selecting a largest absolute first entry in the remaining column.
Moving the selected row from position \(i\) to the top costs sign \((-1)^i\).
Row additions clear the column and expansion along it reduces the dimension by one.
Both results must agree on every matrix, with nonzero endpoints and positive \(\Delta\).

## Reproduction

Run from the repository root with Python 3.9 or later and its standard library.

```text
python -B mathematics/computations/programs/Yin_J_G0215/certificate.py
```

All arithmetic is integral or rational, with no numerical tolerances or random choices.
The command reconstructs all three triples and prints their full signed values only after every check succeeds.
It writes no files and needs no prerequisite run.
Checks raise exceptions even when assertions are disabled.

<a id="outcome"></a>
## Results and limits

The delegate ran the command with Python 3.13.15 on 2026-12-15T15:25 UTC.
Both determinant calculations agreed for all nine matrices, and all polynomial and column checks succeeded.

| \(P\) | \(j\) | \(q\) | \(\det B\) | \(\det A\) | \(\Delta\) |
| --- | ---: | ---: | ---: | ---: | ---: |
| \(\Phi_{12}\) | 2 | 11 | 1 | 1 | 542945 |
| \(P_L\) | 2 | 37 | −1 | −1 | 45913993702060581183681 |
| \(P_0\Phi_{210}\) | 5 | 101 | \(2-T_{101}\) | \(2-T_{505}\) | 473 digits, residue 276215454 modulo 1000000007 |

In the last row \(T_0=2,\ T_1=3,\ T_n=3T_{n-1}-T_{n-2}\), so \(T_n=\lambda^n+\lambda^{-n}\) for \(\lambda=(3+\sqrt5)/2\).
Both endpoint values were compared in full with this recurrence.
The digit count and residue summarize the third mixed determinant after exact equality of the two calculations.
The first two rows agree with the same delegate's earlier in-memory calculations.
The run also verified \(10^{10}P_L(11/10)=-10741979489\).

In separate in-memory controls with assertions disabled, changing the middle coefficient of the first \(F_2\) to \(4\) failed the power identity at \(h=1\).
Replacing \(q=11\) by \(7\) failed the degree condition, and replacing it by \(15\) failed primality.
These checks cover the stated finite inputs.
The [general family estimate](../../../claims/Yin_C_G0917_v198.md#family) has a separate proof, and the [upper estimate on shrinking irreducible inputs](../../../claims/Yin_C_G0917_v198.md#criterion) remains unresolved.
