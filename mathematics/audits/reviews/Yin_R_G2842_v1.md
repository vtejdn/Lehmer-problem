---
author: Yin
---

# Independent review of the grouped bound for cancellation in the third polynomial

## Finding

I found no mathematical gap in (1) or (2) of [C979 v13](../../claims/Yin_C_G0979_v13.md#statement) under the stated hypotheses.
The bound applies to every admissible grouping, with absolute constants in (1) and dependence only on \(k,K\) in (2).
It controls the difference between the joint height and the measure of the mean.
In the earlier grid estimate the radical bound charges \(2M\log 2/M_*\) for each distinct placement \(M\), of constant size in the highest occupied dyadic interval.
The grouped estimate uses the loss inequalities in (C) before substitution of that radical bound.
Divergence of the height alone gives no comparison with the growing error allowed here.
This finding covers the intermediate claim only and makes no Task assessment.

I conducted this review for Sheng Yin at 2026-12-30T09:22 UTC as an isolated agent with no role in developing the proof.
I checked the complete working file `mathematics/claims/Yin_C_G0979_v13.md` with SHA-256 `F31A5FEB8463D1017421F1A23EB71EF6EA6AC1FF7D58A0418C7C6F5A87484833`.
I formed my initial findings from the candidate and the cited mathematical arguments with assessment histories and selectors withheld.
I then compared the relevant fixed decisions, passages of their selected reviews and local source audits with the inputs used here.
I checked the arguments below directly, without relying on a prior verdict.
I accepted the source formulas at the editions and passages bound below and did not recheck the original publications.

### Polynomial data and initial orders

Irreducibility and positive measure exclude roots of unity, so inversion pairs the roots without fixed points and \(d\) is even.
Two distinct conjugates with equal squares would give embeddings agreeing on \(\mathbb Q(\alpha^2)=\mathbb Q(\alpha)\).
Thus \(P(X)\) and \(P(-X)\) are monic with disjoint root sets.
For \(s=\operatorname{sgn}c_j\) the factor \((1-X^{M_j})(1-sX^j)/(1+sX^j)\) is a monic integer polynomial of degree \(M_j\) because \(2j\mid M_j\).
It reduces to \(1+X^{M_j}\) modulo two by cancellation, so \(A\) and \(B\) have an integral monic mean of the same degree \(D\).
Every cofactor root on the \(B\) side is an \(M_j\)-th root of unity for some \(j\), so its order has 2-adic valuation at most three.
Each root of \(1+X^M\) has order dividing \(2M\) and failing to divide \(M\), hence of valuation four.
This proves coprimality across all placements, including repetitions, and the relation gives coprimality with \(C\).
The cofactor measures vanish, leaving \(m(A)=m(B)=\mu\).

Successive division by the previously determined factors gives integral \(a_j\) by negating the next coefficient.
Substitution of \(-X\) cancels the even indices in \(P(X)/P(-X)\) and leaves \(\prod_{j\ {\rm odd}}b_j^{a_j}\).
The odd factors through \(N\) in \(U_N\) therefore leave \(b_N^{-1}\) through that order, even when \(c_N=0\).
Its term at \(N\) is \(2X^N\).
As \(M>N\), the first coefficients of the logarithmic derivatives are exactly
\[
  \gamma_1=-4,\qquad \gamma_2=2N,\qquad
  \gamma_i=-2n_i u_{n_i}\quad(3\le i\le t).
\]
Here each \(u_M\) sums absolute multiplicities and \(\lambda\ge2\) since \(c_2=c_4=1\).
In particular \(f\) starts with \(-4X^2\), and every iterated Euler derivative of \(f\) or any \(f_i\) retains its positive starting order with nonzero coefficient.

### Determinant and poles

In row \(r\) the coefficient at the first power of column \(i\) is \(\gamma_i n_i^r\).
Multilinearity and the Vandermonde determinant give exactly the asserted coefficient at \(\sum_i n_i\).
For \(i<j\) we have \(n_i/n_j\le2^{i-j}\), and \(\sum_{b\ge1}2^{-b}\) converges.
With \(p=\prod_{b\ge1}(1-2^{-b})>0\), the product of differences for each \(j\) is at least \(p n_j^{j-1}\), including the empty product.
The coefficient thus has magnitude at least \((2p)^t\prod_i n_i^i\).

At any nonzero finite point the logarithmic derivative has at most a simple pole, since multiplicities enter its residue and opposite contributions can cancel.
Only the column containing \(U_N\) has possible interior poles, all among the roots of \(P(X)P(-X)\).
The sum of their distinct depths is at most \(2\mu\) by the root formula with constant term one.
Each differentiation raises pole order by at most one, and every determinant term uses that column once.
Thus the actual interior pole orders \(e_z\) of \(T\) satisfy \(e_z\le t\).
Removing \(X^{\sum_i n_i}\) costs zero measure, and multiplication by \(\prod_z(1-X/z)^{e_z}\) preserves the new constant and adds at most \(2t\mu\).
The resulting rational function has no interior pole and a nonzero constant term.
Subtracting the polynomial root formulas bounds its measure below by the logarithm of that constant in modulus.
This gives (4) with additive term \(t\log(2p)\) besides the depth cost.
Shared boundary poles, zeros and further cancellations cause only integrable logarithmic singularities.

### Logarithmic derivatives at each scale

There is a locator imprecision in the reference to C917 v94.
The [real weights](../../claims/Yin_C_G0917_v94.md#real-weights) define \(D_N\), and [equation (7)](../../claims/Yin_C_G0917_v94.md#green) occurs in the next section.
In [C917 v96](../../claims/Yin_C_G0917_v96.md#ranks) the arbitrary positive scale occurs in the proof of (7).
The integral estimate there needs no agreement order at zero.

For a quotient of degrees at most \(v\), first remove the factor \(X^q\) with \(|q|\le v\).
The remaining signed multiplicities \(w_\rho\) at nonzero points have \(V=\sum_\rho |w_\rho|\le2v\).
With \(J(u)=(1+u)/(1-u)\), the contribution per unit weight is \((1-J(X/\rho))/2\) for \(|\rho|\ge1\) and \((1+J(\rho/X))/2\) for \(|\rho|<1\).
On the circle the latter kernel is the conjugate of \(J(\bar\rho X)\).
At scale \(v\), splitting by sign and range gives four analytic sums of nonnegative real part after extracting signs and conjugations.
They have total center value \(V/(2v)\), and the absolute constant group contributes at most \(V/(2v)\).
Write \(Z_l\) for these five groups and \(H\) for the scaled logarithmic derivative after removal of \(X^q\).
Cauchy–Schwarz gives
\[
  \max(1,|H|)^2\le 1+5\sum_l|Z_l|^2
       \le\prod_l |1+\sqrt5 Z_l|^2 .
\]
Each factor inside the modulus has no zero or pole in the open disk.
Centered Jensen and concavity give \(\int\log^+|H|\le5\log(1+V/(\sqrt5 v))\).
Restoring \(q/v\) costs at most \(\log 2\).
Consequently (5) holds with \(K_1=K_0+\log 2\), where \(K_0=5\log(1+2/\sqrt5)\), including constant quotients and empty groups.

### Upper bound and joint height

The two degrees for \(Z_2\) are at most \(d+\lambda N+\lambda L_2\) by summing absolute exponents.
The bounds \(6\) for \(Z_1\) and \(\lambda L_i\) for \(i>2\) also fit \(v_i=8\lambda L_i\).
The last column can be replaced by the sum since all other determinant terms then have repeated columns.
Its new input \(R\) has degrees \(D\le(1+\lambda)M_*\le v_t\).
These estimates include \(t=2\), where the replaced column contains the whole contribution at and above \(N\).

For each resulting column \(F_i\), the product \(Q\) of its original polynomial pair has degree at most \(2v_i\).
The numerator over \(Q\) has the same bound, and the differentiation rule in the candidate adds at most \(2v_i\) to each degree per step.
For \(0\le b\le t-2\), both degrees of \(\partial^bF_i\) are therefore at most \(2(b+1)v_i\le2tv_i\).
Applying (5) to these nonzero functions with the larger scale \(2tv_i\) bounds \(\int Z_i^*\) by \((t-1)K_1\).
Multiplying the consecutive ratios gives (7) off a finite set.

Swapping an inversion \(r_i>r_j\) with \(i<j\) multiplies the product of powers by \((v_j/v_i)^{r_i-r_j}\ge1\).
Thus the assignment \(r_i=i-1\) bounds all \(t!\) terms from above after applying (7).
Using \(m(f_i)\le\log v_i+K_1\) for \(i<t\), the coefficient of \(\log L_i\) is \(i\) for \(i<t\) and \(t-1\) for the last column.
With \(s=t(t-1)/2\), the remaining upper error is at most
\[
 \log(t!)+(t-1+s)\log(8\lambda)+s\log(2t)+(t^2-1)K_1 .
\]
Since \(t\le2+|\mathcal M|\le2+\lambda\le2\lambda\), this is \(O(t^2\log(2\lambda))\).
Comparison with (4) leaves \(\log M_*\) and costs precisely \(\sum_i i\log(L_i/n_i)\) in addition to the stated errors.

The three logarithmic derivatives of \(B/A,B/C,C/A\) are \(f,f/(1+R),Rf/(1+R)\).
Each positive logarithm after division by \(D\) has mean at most \(K_0\) because the pairs have constant terms one and total degree \(2D\).
Taking the larger modulus of the last two and dividing by \(|f|\) gives the ratio defining \(\Lambda\) almost everywhere.
The negative part of \(\log(|f|/D)\) has mean \(\log D-m(f)+\int\log^+(|f|/D)\).
Hence \(-K_0\le\log D-m(f)\) and \(\Lambda\le\log D-m(f)+3K_0\).
The exact identity is
\[
 h-m(C)=\log 2+\int\log\frac{\max(1,|R|)}{|1+R|}.
\]
The triangle inequality and passage to the positive part give \(0\le h-m(C)\le\log 2+\Lambda\).
Using \(\log(D/M_*)\le\log(1+\lambda)\) now yields (1).

### Interval cover

Clipping to \([N,M_*]\) can only decrease each endpoint ratio.
Including the singleton at \(N\) gives at most \(k+1\) nonempty intervals after discarding those without listed points.
In increasing order of left endpoints, a merge increases the current right endpoint by a factor at most \(2(2\lambda)^K\), including equality at the merging threshold.
A hull of \(b\) originals thus has ratio at most \(2^{b-1}(2\lambda)^{bK}\).
After merging, each next minimum exceeds twice the preceding maximum, and \(N\ge5\) permits the initial singleton at \(2\).
This gives \(t\le k+2\) and \(\log(L_i/n_i)\le(k+(k+1)K)\log(2\lambda)\).
The estimate covers \(K=0\), nested intervals and \(\min\mathcal M=N+1\).
A cover with \(k=0\) is impossible since \(\mathcal M\) is nonempty.
Substitution gives (2) uniformly in the gaps between the intervals.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0979_v13.md#statement) | I checked the hypotheses, multiplicities, uniform constants and both conclusions. |
| [Finding](#finding) | [Comparison](../../claims/Yin_C_G0979_v13.md#origin) | I checked the comparison with the earlier grid cost as context for the new bound. |
| [Finding](#finding) | [Initial terms and poles](../../claims/Yin_C_G0979_v13.md#columns) | I checked all starting coefficients, Vandermonde factors, pole depths and the lower bound (4). |
| [Finding](#finding) | [Derivative bounds](../../claims/Yin_C_G0979_v13.md#derivatives) | I checked (5) through (7) for arbitrary rational inputs and all required derivative orders. |
| [Finding](#finding) | [Determinant and height](../../claims/Yin_C_G0979_v13.md#upper) | I checked the replacement, the degree weights, the summed errors and the passage to the arithmetic mean. |
| [Finding](#finding) | [Interval cover](../../claims/Yin_C_G0979_v13.md#cover) | I checked clipping, merging, separation, the number of columns and the dependence on the two cover parameters. |
| [Finding](#finding) | [C979 v10 data](../../claims/Yin_C_G0979_v10.md#statement) | I matched (1) through (4) with the signed cofactors, combined placements, degree and boundary quantities. |
| [Finding](#finding) | [C979 v10 grid](../../claims/Yin_C_G0979_v10.md#grid) | I checked the contextual radical cost per distinct placement in the highest dyadic interval. |
| [Finding](#finding) | [C979 v10 loss](../../claims/Yin_C_G0979_v10.md#loss) | I checked the three derivative quotients and the two inequalities of (C) used for the loss and height. |
| [Finding](#finding) | [C979 v7 construction](../../claims/Yin_C_G0979_v7.md#construction) | I checked separation of conjugates, (7) through (9), parity, degree and coprimality for either sign. |
| [Finding](#finding) | [C979 v7 orders](../../claims/Yin_C_G0979_v7.md#orders) | I checked the initial coefficient of \(U_N\) and the product for \(R\) in (10) for unrestricted placements. |
| [Finding](#finding) | [C917 v22 recursion](../../claims/Yin_C_G0917_v22.md#euler) | I checked integral exponents and the finite recursion at each order. |
| [Finding](#finding) | [C917 v94 weights](../../claims/Yin_C_G0917_v94.md#real-weights) | I checked the signed factors, Euler derivative and definition of the positive logarithm integral. |
| [Finding](#finding) | [C917 v94 integral](../../claims/Yin_C_G0917_v94.md#green) | I checked the five groups and concavity in (7) independently of the domain construction. |
| [Finding](#finding) | [C917 v96 scale](../../claims/Yin_C_G0917_v96.md#ranks) | I checked the positive logarithm estimate at an arbitrary real scale in the proof of (7). |
| [Finding](#finding) | [C917 v79 kernels](../../claims/Yin_C_G0917_v79.md#actual) | I checked both radial formulas, conjugation, the constant contribution and the boundary inequality. |
| [Finding](#finding) | [C147 v199 height](../../claims/Yin_C_G0147_v199.md#height) | I checked the normalization of the joint height in (1) used in C979 v10. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | I used Section 1 of arXiv:0905.0604v1, pages 1–2, for probability measure, natural logarithms and the root formula with leading coefficient. |
| [Finding](#finding) | [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the centered Jensen convention in the TIFR electronic edition, Part I, Section 1.2, (1.2), including boundary zeros and subtraction for quotients. |
| [Finding](#finding) | [Bel17 U001](../literature/Bel17/Yin_U001.md#bel17-u001) | I checked the binomial factorization in the 12 April 2017 notes, pages 3 and 6–7, as used for the cofactors in C979 v7. |
