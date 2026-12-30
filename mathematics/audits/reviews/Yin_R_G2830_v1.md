---
author: Yin
---

# Independent review of the bounds for symmetric trace representatives

## Finding

At 2026-12-30T07:58 UTC I found no mathematical gap in the [statement and proof of C992 v2](../../claims/Yin_C_G0992_v2.md#statement), including the uniform estimates (2) and (3).
I reviewed the entire working candidate with SHA-256 `9A93F46CBE1DD192A123D80B05896FB9B620B9C2AA261E2BB778797411BF2143`.
Sheng Yin is the human record author.
I worked as a separate Codex reviewer in an isolated context and took no part in developing the proof.
I formed my initial findings from the candidate and the cited mathematical arguments before consulting input decisions, earlier findings and source inspections.
I received no development dialogue or defense.
This review concerns the intermediate claim alone.

### Integral polynomials and the period

Inversion preserves the multiset of nonzero roots of \(P\), so its constant term gives \(P(X)=\prod_\alpha(1-\alpha X)\).
The series of \(\partial P/P\) therefore has coefficients \(-t_j\) for \(j>0\) and belongs to \(\mathbb Z[[X]]\).
Together with \(t_0=d\) and inversion this gives integrality in both directions.
The trace recurrence advances a block of \(d\) terms bijectively modulo \(D\) because both end coefficients are one.
Finiteness gives periodicity throughout the sequence, and inversion makes each orbit's congruence consistent, including \(T/2\) for even \(T\).

In \(Y/H\) the constant is \(-g\) and every positive multiple of \(T\) has coefficient \(-2g=-r_0\).
The remaining coefficients are \(-r_j\) by periodicity.
Subtracting this series from \(W/P\) and dividing by \(D\) gives the claimed integral series with zero constant for \(L/A\).
Multiplication by \(A\) proves integrality, and the degree \(n\) coefficients of \(HW\) and \(PY\) are both \(-g\) and cancel.
Thus the three rows \(A,B_+,B_-\) have constant one and leading coefficient \(-1\).
Complex conjugation interchanges the latter two and preserves their measures.

Irreducibility and positive measure exclude torsion roots, and characteristic zero gives simplicity.
Consequently (4) makes \(L\) nonzero and preserves each root of \(P\) as a simple pole of \(L/A\).
All other finite poles lie on the grid.
The quotient is nonconstant, so \(\mathcal J=A^2\partial(L/A)\) is a nonzero integer polynomial of degree at most \(2n\).
The multiplication matrix for \(L\) modulo the monic \(P\) has integer entries and determinant \(\prod_\alpha L(\alpha)\) by evaluation at the distinct roots.
In absolute value this determinant is at least one.
Multiplying (4) uses \(\prod_\alpha|\alpha|=1\), \(\prod_\alpha|P'(\alpha)|=\Delta\) and \(\prod_\alpha|1-\alpha^T|\le 2^d e^{T\mu}\).
It follows that
\[
 \frac{T\mu}{d}\ge\log\frac{D}{2d}+\log d-\frac{\log\Delta}{d}.
\]
The first term is positive and C933 v233 (1) applies to this monic irreducible unit with no condition on degrees of powers.
Thus \(T/d\gg\mu^{-4/3}x\) uniformly as \(\mu\) decreases to zero.
In particular \(T\ge8\) and \(n\le2T\) hold after one absolute restriction on \(\mu\).

### The complex quotients

The joint logarithm is bounded above and dominates the integrable \(\log|A|\).
In C147 v304 (2) the two rows are \(L,A\), the matrix is the identity and the denominator has \(m(A)=\mu\) since \(m(H)=0\).
The full polynomial of simple nontorsion poles is \(P\), even if the rows have common grid factors.
Taking this one class and \(\mu\le1\) gives \(\mu\gg e^{-24h}\), hence \(x/24\le h+O(1)\).

For (5) I checked the estimate directly for complex coefficients.
Each root contributes with its row sign and multiplicity, so unreduced common factors cancel and the two lists together have at most \(2n\) entries.
On the circle away from the finite singular set, the inner contribution \(z/(z-\gamma)\) is the conjugate of \(1/(1-\bar\gamma z)\), including when \(|\gamma|=1\).
The exterior contribution is \(1-1/(1-z/\gamma)\).
Each kernel \(1/(1-az)\) with \(|a|\le1\) has positive real part in the open disk.
Grouping by sign and range allows conjugation of an entire inner sum when taking its modulus.
The absolute exterior constant and the four kernel sums after division by \(n\) have center values in \([0,2]\).
For each such function \(Z_j\), nonnegative real part gives \(1+|Z_j|\le 2|1+Z_j|\) almost everywhere on the boundary.
The reduced numerator and denominator of \(1+Z_j\) are both nonvanishing in the open disk.
Centered Jensen applied separately to them gives mean log modulus \(\log(1+Z_j(0))\) for the quotient, including integrable boundary poles.
Since \(1+\sum_j|Z_j|\le\prod_j(1+|Z_j|)\), the integral in (5) is at most \(5\log 6\).

With \(R=B_+/A\) one has \(B_-/A=2-R\) and \(\partial R=i\mathcal J/A^2\).
The three derivatives in the candidate follow by division and subtraction, and all are nonzero rational functions.
Almost everywhere,
\[
 \max(|A|,|L|)\le 2|B_-|\frac{\max(1,|R|)}{|2-R|},
 \qquad
 \frac{\max(1,|R|)}{|2-R|}
 =\frac{\max(|f_1|/2,|f_2|)}{|f|}.
\]
Scaling all three derivatives by \(n\) gives the stated positive and negative logarithms.
The integral of the negative part for \(f/n\) equals that of the positive part plus \(\log n-m(f)\).
All these logarithms are integrable, since the nonzero rational functions have only finitely many zeros and poles of finite order.
The factor \(i\) has modulus one, so \(m(f)=m(\mathcal J)-\mu-b\) even after cancellation.
Using (5) three times and absorbing \(\mu\le1\) proves (6) with an absolute constant.

### Grid multiplicities and the loss in (2)

At every grid point \(\partial A(\xi)=-TP(\xi)\ne0\), so \(\mathcal J(\xi)=TP(\xi)L(\xi)\) vanishes exactly when \(Y(\xi)=0\).
A common linear factor of \(A,L\) comes out squared in their alternating derivative by cancellation of the terms differentiating that factor.
This gives \(2t\le Q\le2n\), allowing orders larger than two.
Cyclotomic irreducibility over \(\mathbb Q\) makes the entire multiplicity constant on each primitive order.
Monic division by \(S\) therefore gives an integral \(J_0\) with the same measure and no remaining grid zeros.

Evaluation determinants on the active classes give absolute products at least one for \(P\) and \(L\) separately, so the active product for \(\mathcal J\) is at least \(T^{T-t}\).
For one inactive class \(E\), the derivative of \(X^T-1\) gives the product \(T^{|E|}\) of distances to all other grid points, taken over \(\xi\in E\).
The internal distances over ordered distinct pairs give an absolute discriminant at least one, also for singleton classes by the empty product.
The distances to each other inactive class give an absolute nonzero integral resultant by the same evaluation determinant.
Removing these groups bounds the remaining product above by \(T^{|E|}\).
Raising each bound to its own multiplicity before multiplication accounts for all repeated factors and gives the active product bound \(T^Q\) for \(S\).
The inactive product for \(J_0\) is at least one by integrality and nonvanishing.
These product arguments also hold for empty sets.

Each root of \(J_0\) contributes \(|1-\gamma^T|\le 2\max(1,|\gamma|)^T\) over the full grid, and the absolute leading coefficient occurs to the power \(T\).
Thus
\[
 m(\mathcal J)\ge \left(1-\frac{t+Q}{T}\right)\log T-\frac{2n}{T}\log 2.
\]
In (6) the residual terms \(\log(n/T)+(2n/T)\log 2\) are at most \(5\log 2\).
This gives (2) uniformly and yields \(b\ge x/48-C/2\) when \(t=Q=0\).

### Reciprocal Taylor data

The free symmetric coefficients span the fixed space of \(Z\mapsto X^TZ(1/X)\) on polynomials of degree at most \(T-1\) with zero constant.
It has dimension \(\lfloor T/2\rfloor\), including the single central coefficient when \(T\) is even.
Since \(A\) is fixed, the order inequalities on \(\mathcal J\) are affine equations with variation \(-A^2\partial(Z/H)/D\).
At a grid point a simple pole of \(Z/H\) gives a double pole after differentiation because \(\xi\ne0\), leaving order zero after multiplication by \(A^2\).
In the analytic case a variation of order at least \(q\ge2\) requires exactly the vanishing of coefficients \(1,\ldots,q-2\) in \(Z/H\).
For \(q=2\) the list is empty.
Multiplication by the simple zero of \(H\) gives (7) in both directions.

The truncation respects inversion since each primitive class does.
The first positive order on an orbit costs at most four units of capacity, and every later increment costs at most two.
If the next increment fails, at most three units remain and \(Q'\ge T-4\ge T/2\).
Otherwise \(Q'=Q\), including the empty list.
Before imposing symmetry, the kernel of the Taylor map consists of the multiples of \(X\prod_\xi(X-\xi)^{q'_\xi}\) of degree at most \(T-1\).
Its dimension is \(T-1-Q'\), even at full capacity.
Surjectivity follows, and averaging a lift with its reciprocal gives surjectivity on fixed data since the kernel is invariant.

Only orbits with \(q'\ge2\) contribute to the truncated data.
At a distinct inverse pair one arbitrary list determines its partner, giving \(q'\) fixed dimensions.
Since \(X^TH(1/X)=-H(X)\), the two multiples of \(H\) must have opposite constants, leaving one dimension.
The cost \(q'-1\) is at least one quarter of the pair's total order \(2q'\).
At \(1\) for every \(T\) and at \(-1\) for even \(T\), the factor \(X^T\) equals one at the point and inversion has derivative \(-1\).
The triangular involution thus has diagonal \((-1)^j\) and fixed dimension \(\lceil q'/2\rceil\).
The nonzero class of \(H\) is anti-invariant for \(q'\ge2\), so no nonzero allowed multiple is fixed there.
These independent costs on fixed lists sum to at least \(Q'/4\), giving rank at least \(\min(Q,T)/8\) for the original system.

### Uniform fraction in (3)

Take \(C\ge0\) in (2) and \(x\ge96C\) in the small measure range.
If \(b\le x/96\), then
\[
 \frac{3Q}{2T}\log T\ge \frac{x}{48}-C\ge\frac{x}{96}.
\]
Thus \(Q\ge Tx/(144\log T)\), and \(Q\le4T\) gives rank \(r\ge Q/32\ge Tx/(4608\log T)\).
For a fixed realized list, an invertible minor of size \(r\) determines at most one tuple of values in its columns for every assignment outside them.
The fraction is at most the reciprocal of the product of those \(r\) set sizes, hence at most \(2^{-r}\) for arbitrary finite sets as specified.
Requiring the orders to be exact can only decrease this count.

With at most \(2n+1\) choices per divisor, the logarithm of the number of lists is bounded by \(2\sqrt T\log(4T+1)\) by divisor pairing.
Dividing by \(Tx/\log T\) gives \(O((\log T)^2/(x\sqrt T))\), tending uniformly to zero since \(T\) tends uniformly to infinity and \(x\to\infty\).
For example \(c=(\log 2)/9216\) works after shrinking the absolute measure threshold.
The argument uses no bound on representative sizes, no upper bound on \(T\) and no factorization of \(D\).
It includes the three distinct representatives obtained by breaking a nearest tie once per orbit and taking both neighbors.
The estimate permits individual exceptions and leaves the minimum over the choices and the unrestricted gap question open.

### Input evidence and limits

I checked the selected proved decisions and the applicable independent findings for C933 v233 (1) and C147 v304 (2).
Their mathematical bodies before assessment history, with LF endings and one final newline, match the hashes in R2817 and R2547 respectively.
I used these bounds at the stated interfaces without reauditing their upstream proofs.
C992 v1 and C979 v10 supply only the pencil notation and the method of comparing three logarithmic derivatives.
The grouping in C917 v94 (7) agrees with the method used here.
Its present pre-assessment body with one final LF has 17,655 bytes and differs from the 17,626-byte input recorded in R1647.
I used that earlier finding only for comparison and verified (5) in full above.

I found the source evidence adequate for these uses.
Den09, arXiv v1, Section 1, pages 1–2, supplies the total logarithmic measure with probability arclength, multiplicities and the leading coefficient.
The calculation uses no division by the degree in this definition.
I accepted the centered formula in Hay59, TIFR electronic edition, Part I, Section 1.2, (1.2), with boundary zeros, and Mil22, Kea Books edition, Chapter 5, Theorem 5.10, for each positive divisor of \(T\) in characteristic zero.
I used the cited local source inspections and checked the hypotheses and applications without reopening the original source proofs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Origin](../../claims/Yin_C_G0992_v2.md#origin) | I checked the mathematical motivation and the distinction between the pencil construction and its new estimates. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0992_v2.md#statement) | I checked the hypotheses, normalization, all choices, the polynomial assertions, (2), its zero-free case and (3). |
| [Finding](#finding) | [Period](../../claims/Yin_C_G0992_v2.md#period) | I checked the trace recurrence, series, integrality, surviving poles, determinant and uniform lower bound for the period. |
| [Finding](#finding) | [Derivative](../../claims/Yin_C_G0992_v2.md#loss) | I checked the joint height, all three complex quotients, the boundary logarithms and the constants in (5) and (6). |
| [Finding](#finding) | [Grid](../../claims/Yin_C_G0992_v2.md#grid) | I checked all grid orders, removal of repeated factors, both complementary products and the deduction of (2). |
| [Finding](#finding) | [Taylor conditions](../../claims/Yin_C_G0992_v2.md#rank) | I checked (7), truncation, interpolation, averaging, inverse pairs, both possible fixed points and the rank bound. |
| [Finding](#finding) | [Counting](../../claims/Yin_C_G0992_v2.md#count) | I checked the variable set sizes, count of order lists, uniform absorption in (3) and the scope of the example. |
| [Finding](#finding) | [C933 v233](../../claims/Yin_C_G0933_v233.md#statement) | I used (1) for the absolute discriminant deficit of a monic irreducible unit. |
| [Finding](#finding) | [C147 v304](../../claims/Yin_C_G0147_v304.md#models) | I used (2) for the whole simple nontorsion pole class of the given integral presentation. |
| [Finding](#finding) | [C917 v94](../../claims/Yin_C_G0917_v94.md#green) | I checked the grouping in (7) and verified its use for two complex rows directly. |
| [Finding](#finding) | [Den09](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the logarithmic convention, integrability and one-variable root formula. |
| [Finding](#finding) | [Hay59](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked centered Jensen for each reduced numerator and denominator with possible boundary zeros. |
| [Finding](#finding) | [Mil22](../literature/Mil22/Yin_U001.md#cyclotomic-degree) | I checked irreducibility over the rationals for constancy of multiplicity on each primitive order. |
| [Finding](#finding) | [C933 decision](../../claims/Yin_C_G0933_v233.md#decision-descent) | I checked the selected status and coverage of the uniform estimate in (1). |
| [Finding](#finding) | [R2817](Yin_R_G2817_v1.md#finding) | I checked the coverage of arbitrary power degrees and the absolute constants in the induction. |
| [Finding](#finding) | [C147 decision](../../claims/Yin_C_G0147_v304.md#decision-bounded-pole-models) | I checked the selected status and scope of (2) in the pole model. |
| [Finding](#finding) | [R2547](Yin_R_G2547_v1.md#finding) | I checked coverage of common factors, complete order classes and the exponent 24. |
| [Finding](#finding) | [C917 decision](../../claims/Yin_C_G0917_v94.md#decision-original-germ) | I checked which evidence the decision selects for the derivative estimate. |
| [Finding](#finding) | [R1647](Yin_R_G1647_v1.md#finding) | I compared the grouping and Jensen step at the recorded historical scope only. |
| [Finding](#finding) | [C992 v1](../../claims/Yin_C_G0992_v1.md#statement) | I compared the trace representatives and pencil notation only. |
| [Finding](#finding) | [C979 v10](../../claims/Yin_C_G0979_v10.md#loss) | I identified the earlier three-quotient comparison as provenance only. |
| [Finding](#finding) | [Individual continuation](../../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) | I checked the stated context for studying the pencil. |
| [Finding](#finding) | [Common contract](../../tasks/Yin_T_G0002_v1.md#contract) | I checked the unrestricted objective and normalization solely to delimit this intermediate result. |
