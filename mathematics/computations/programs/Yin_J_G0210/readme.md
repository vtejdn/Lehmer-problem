---
author: Yin
---

# Two exact computations of the shifted resultants for a reciprocal quartic

<a id="scope"></a>
## Question and scope

This is a finite project computation for Yin by the S8 delegate who developed the [proof draft in C917 v190](../../../claims/Yin_C_G0917_v190.md#statement) for [G0001](../../../tasks/Yin_T_G0001_v1.md#decision-resume-adjacent-and-trace) and its [joint contract](../../../tasks/Yin_T_G0002_v1.md#contract).
The question is whether every shift up to sign can have a nonempty set of primes above the sampling cutoff with no rational prime in common between distinct sets.
We test the actual [powered pair and shifts of C917 v187](../../../claims/Yin_C_G0917_v187.md#statement) for the single input
\[
 P=X^4-5X^3+7X^2-5X+1,\qquad j=n=16,\qquad A=F_{16},\quad B=F_8.
\]
Use the complete list of powered roots in \(F_e\).
For \(k=1,3,\ldots,31\) compute
\[
 G_k(X)=A(X)^4-X^kB(X)^4,\qquad
 R_k(z)=\operatorname{Res}_X(X^{16}+1,G_k(X)+z)
\]
through the coefficient of \(z\).
The derivative is in the scalar \(z\).
The [finite argument](../../../claims/Yin_C_G0917_v190.md#certificate-argument) explains why these data control the number of grid points at a prime and how the [quartic](../../../claims/Yin_C_G0917_v190.md#quartic) fits the hypotheses.

<a id="program"></a>
## Files

| File | Role |
| --- | --- |
| [verify.py](verify.py) | Generates the two powered polynomials and computes all sixteen norm and derivative pairs in two ways, then checks the integer certificate below. |

The program contains the input, range and comparison values.
The full integers are inexpensive to regenerate in memory.
No external data, previous outputs or temporary files are required.

<a id="run"></a>
## Reproduction

From the repository root run

```text
python -B mathematics/computations/programs/Yin_J_G0210/verify.py
```

Add `--full` to print the complete \(R_k(0),R'_k(0)\) for every orientation.
Both forms perform the same checks.
Use Python 3.8 or later with the standard library.
All calculations use integers with no rounding, tolerance or random input.
The program prints to standard output and raises an exception on any failed mathematical check.

<a id="methods"></a>
### Two ways to compute the same integers

The first calculation uses the [preimage product of C917 v188](../../../claims/Yin_C_G0917_v188.md#products).
Write \(f(X)=E(X^2)+XO(X^2)\).
Then \(f(X)f(-X)=E(X^2)^2-X^2O(X^2)^2\).
Starting at \(P\), the map \(f\mapsto E^2-XO^2\) gives the next polynomial on squaring every root.
Three iterations give \(B\) and a fourth gives \(A\).

Starting instead at \(G_k+z\), the same map pairs opposite grid points and halves the grid size.
The program keeps the constant and linear terms modulo \(z^2\), using \(2(E\dot E-XO\dot O)\) for the derivative of one step.
After four steps it evaluates at \(-1\).
This gives the product over the original grid and its scalar derivative.

The second calculation starts with the trace polynomial \(T^2-5T+5\).
For a trace polynomial \(T^2-sT+b\), replacing its two roots \(t\) by \(t^2-2\) sends
\[
 (s,b)\longmapsto (s^2-2b-4,(b+2)^2-2s^2).
\]
Use the two polynomials \(U,V\) obtained after four and three steps respectively, so \(A=X^2U(T),\ B=X^2V(T)\) for \(T=X+X^{-1}\).
Write \(C_0=2,\ C_1=T,\ C_{h+1}=TC_h-C_{h-1}\), giving \(C_h(T)=X^h+X^{-h}\).
The eight inverse pairs on the grid have the eight distinct traces satisfying
\[
 C_8(T)=T^8-8T^6+20T^4-16T^2+2=0.
\]
Multiplying the two factors \(G_k+z\) for each inverse pair gives \(D+zH+z^2\), where
\[
 D=U^8+V^8-C_kU^4V^4,\qquad H=C_8U^4-C_{8+k}V^4.
\]
In the quotient by \(C_8\) the program forms the multiplication matrices for \(D,H\) in the basis \(1,T,\ldots,T^7\).
Evaluation at the eight traces diagonalizes multiplication, so the determinant for \(D\) gives \(R_k(0)\).
Replacing one column at a time by the corresponding column for \(H\) and summing gives \(R'_k(0)\) by multilinearity.
The implementation expands determinants along columns, caching minors by their remaining row sets.

The two calculations share integer polynomial addition and multiplication.
They compare the actual coefficients of \(A,B\), all the norms and derivatives, and the nonzero integer \(W=\operatorname{Res}_X(X^{16}+1,AB)\).
For the trace computation of \(W\) one squares the determinant for \(UV\), since the two monomial factors in \(AB\) at inverse points cancel.
On the grid \(G_{32-k}(X^{-1})=X^{-16}G_k(X)=-G_k(X)\).
The program also checks \(R_{32-k}(0)=R_k(0)\) and \(R'_{32-k}(0)=-R'_k(0)\).

<a id="certificate"></a>
## Results and limits

The authoring delegate ran the command above on 2026-12-15T11:24 UTC with Python 3.13.15 and inspected the results.
The two calculations agreed for every orientation and gave
\[
 \begin{aligned}
 A&=X^4-214242719X^3+400896961X^2-214242719X+1,\\
 B&=X^4-14639X^3+28801X^2-14639X+1 .
 \end{aligned}
\]
Write \(\mathcal K=\{1,3,\ldots,15\}\), \(d_k=R_k(0)/2\) and
\[
 g_k=\gcd\left(d_k,\ R'_k(0)\,W
     \prod_{\ell\in\mathcal K\setminus\{k\}}d_\ell
     \prod_{i=1}^{32}(128i+1)\right).
\]
Each \(d_k\) was a positive odd integer with 536 decimal digits.

| \(k\) | \(v_2(R_k(0))\) | \(g_k\) | \(d_k\bmod 5233\) | \(d_k\bmod 512\) |
| --- | --- | --- | --- | --- |
| 1 | 1 | 1 | 532 | 1 |
| 3 | 1 | 1 | 2064 | 1 |
| 5 | 1 | 1 | 3822 | 1 |
| 7 | 1 | 1 | 5128 | 1 |
| 9 | 1 | 1 | 2379 | 1 |
| 11 | 1 | 1 | 1727 | 1 |
| 13 | 1 | 1 | 4891 | 1 |
| 15 | 1 | 1 | 2315 | 1 |

Trial division through \(\lfloor\sqrt{5233}\rfloor\) verified primality.
Enumerating \(a^2\bmod 5233\) for \(0\le a<5233\) excluded every listed residue.
The congruence modulo 512 is a separate check of the [norm consequence](../../../claims/Yin_C_G0917_v190.md#norm-congruence) at \(r=4\).
The proof uses the gcd and nonsquare results without assuming a factorization of the \(d_k\).

The two implementations supply a computational cross-check by the same delegate.
The computation does not establish valuation one at every odd prime, check any other polynomial or grid, or produce a sequence satisfying the [shrinking-measure hypothesis](../../../claims/Yin_C_G0917_v190.md#application).
