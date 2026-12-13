---
author: Yin
---

# Independent review of the distinct zero and pole bounds in C917 v79

<a id="finding"></a>
## Whole-proof finding

**I recommend acceptance of (1)–(9) at their stated scopes.**
I found no mathematical gap or unresolved proof premise in the [fixed candidate](../../claims/Yin_C_G0917_v79.md#statement), lines 1–218, SHA-256 `A3C5911A60B446982B7B597ADF71FCED31391E7F9970AB201D4294B584CBB59A`.
The count is of poles of \(\partial\log H\), hence of distinct finite zeros **and** poles of \(H\) together.
The source attribution for lines 121–125 needs the qualification below.
This finding makes no adoption decision and gives no completion verdict on [G0001](../../tasks/Yin_T_G0001_v1.md#contract).

At 2026-12-13T02:30 UTC I completed this review as a separate Codex agent for Yin, the human record author.
I took no part in development or repair and received the fixed input and scope without proposer discussion or defense.
I checked the argument and the necessary premises and formed my findings before consulting the earlier project reviews.
The bindings below identify the actual arguments checked, independently of prior verdicts.

### The two volume bounds have different ranges

I checked [v77](../../claims/Yin_C_G0917_v77.md#statement) as read here, SHA-256 `A03EBC05B0CAE63DB2E6B419E3FE6F7756AED7BFF254C1865CF555E2B195FE4D`.
For a coprime pair \(P,Q\) of maximum degree \(r>0\), a relation between its Sylvester columns would be a multiple of \((Q,-P)\) with both degrees below \(r\), hence zero.
Set \(s=n-2r\ge0\).
The last \(r\) rows of each half of \(C_n(P,Q)\) vanish on the first \(s\) columns.
In the remaining square block the entry from \(P\) is \(P_{r+i-j}=P_{(2r-1-j)-(r-1-i)}\), with \(0\le i<r,\ 0\le j<2r\), and likewise for \(Q\).
Transposition and the two index reversals give the padded determinant in modulus.

Each choice of \(s\) other rows contributes this determinant times a full column minor of untruncated multiplication \(f\mapsto(Pf,Qf)\), \(\deg f<s\), up to sign.
Both outputs have degree below \(n-r\).
Cauchy–Binet thus retains the entire squared volume of that multiplication times the squared determinant modulus.
The distance at shift \(j\) is the infimum of the output norm over monic polynomials \(f\) of degree \(j\).
By orthogonality and the geometric mean bound every such output has norm at least \(\exp(m(f)+h_2(P,Q))\ge\exp h_2(P,Q)\), since \(f\) is monic.
Multiplying the distances gives the lower exponent \(s\), also for the empty product.

For integral data congruent to a common scalar series times a jointly primitive pair, each maximal minor scales by the \(n\)-th power of the scalar's constant term.
If that term has reduced denominator \(v\), the corresponding integral minors force \(v^n\) to divide every model minor.
Modulo each prime at least one polynomial survives and full multiplication by it remains injective, even after a degree drop.
Some supplementary minor is therefore a unit at that prime.
The block factorization gives \(v^n\mid\mathcal S_r(P,Q)\) with no loss.

For the **upper** bound there is no degree restriction on \(n\ge1\).
In [C345 v366](../../claims/Yin_C_G0345_v366.md#factor) at power one, the Laurent polynomial with boundary values \(|P|^2+|Q|^2\) is strictly positive.
For extreme orders \(\pm\ell\) with \(\ell>0\), clearing the pole gives \(2\ell\) nonzero roots paired by reciprocal conjugation.
Taking the exterior half with multiplicities leaves a positive constant quotient by the resulting modulus square.
For constant boundary data take the positive square root directly.
The normalized factor \(L\) is zero-free on the closed disk and \(\log|L(0)|=h_2(P,Q)\).
Parseval and truncation make \(C_n(P/L,Q/L)\) a contraction.
Right multiplication by \(T_n(L)\) costs \(|L(0)|^n\) in volume.
This proves the bound for the actual pair even when its degree exceeds \(n\), as specified in [v77 after (8)](../../claims/Yin_C_G0917_v77.md#corner).
The pair \((0,1)\) has volume one directly.

### Actual height and arbitrary complex roots

The constant-one branch of the \(b\)-th root exists locally since \(X/Y\) is regular and nonzero there, and coefficient recursion identifies it with \(G\).
With \(\partial=z\,d/dz\), logarithmic differentiation of the germ gives \(F=(\partial\log G)/t=(\partial\log X-\partial\log Y)/(bt)\).
Each root \(\rho\ne0\) contributes \(z/(z-\rho)\) before signs, multiplicity and scaling.
A nonzero net multiplicity gives a simple pole, so using one normalized factor per surviving pole gives a coprime pair with \(B(0)=1\).
The sum of interior depths is at most \(M\), since for constant-one polynomials \(m\) counts these depths with multiplicity.
This also proves \(M\ge0\) and permits cancellation with both parameters recomputed.

The two kernel formulas follow by expanding \(J\), with \(J(\rho/z)=\overline{J(\bar\rho z)}\) on the circle.
The arguments \(z/\rho\) for \(|\rho|\ge1\) and \(\bar\rho z\) for \(|\rho|<1\) map the open disk into itself, where \(\Re J(w)=(1-|w|^2)/|1-w|^2>0\).
The four unsigned sums have total value \((\deg X+\deg Y)/(2bt)\) at zero, and the absolute constant adds \(|\deg X-\deg Y|/(2bt)\).
Their total is at most \(V/t\).
For \(q\) groups, Cauchy–Schwarz and nonnegative real parts give almost everywhere
\[
  1+|F|^2\le 1+q\sum_i |Z_i|^2
       \le\prod_i(1+q|Z_i|^2)\le\prod_i|1+\sqrt q\,Z_i|^2 .
\]
Each \(1+\sqrt q\,Z_i\) has no open-disk zero or pole.
Subtracting the numerator and denominator Jensen formulas gives mean log modulus \(\log(1+\sqrt q\,Z_i(0))\le\sqrt q\,Z_i(0)\).
Circle singularities are logarithmically integrable and have zero depth.
Factoring \(|B|\) out of the Euclidean norm gives (4) with \(q=5\).
For equal degrees the constant disappears, \(q=4\) and the remaining sum at zero is \(V/(2t)\), giving \(M+V/t\).
The zero derivative uses \((0,1)\).

### Descent, primitivity and the determinant

Write \(G-H=c z^n+O(z^{n+1})\) with \(c\ne0\).
The same leading term occurs in \(G/H-1\), so \(D=\partial\log G\) and \(\partial\log H\) differ first by \(nc z^n\).
The inverse of \(G\) is integral by recursion, so \(D\) is integral.
For \(r>0\), \(\partial\log H=\sum_x m_x z/(z-x)\) has exactly \(r\) distinct simple poles, is bounded at infinity and has reduced maximum degree \(r\).

For \(n>2r\) take unknown polynomials \(P,Q\) of degrees at most \(r\) and impose all \(n\) coefficient equations \(P-DQ\equiv0\bmod z^n\).
The cross determinant with the given reduced complex solution has order at least \(n\) and degree at most \(2r\), hence vanishes.
Coprimality forces polynomial proportionality, and the denominator attaining \(r\) forces scalar proportionality.
The rational coefficient matrix has the same rank over either field by its minors.
Its kernel therefore supplies a rational generator, even though no rationality of \(H\) was assumed.

Choose the denominator primitive integral and call it \(B_0\).
For a rational numerator \(U\), \(U(x)/(xB_0'(x))=m_x\in\mathbb Z\), so every conjugate has the same order.
Writing \(B_0=\pm\prod_f f\) over distinct primitive irreducible factors gives
\[
  H=\prod_f(f/f(0))^{m_f},\qquad
  U=\sum_f m_f z f'(B_0/f).
\]
The first equality follows from the finite divisors and the constant at zero.
The second gives an integral numerator without rescaling \(B_0\), with no cancellation at any \(x\).
Products of primitive factors remain primitive by reduction modulo each prime.
This establishes (5) with \(B_0\) itself primitive.

Put \(u=|B_0(0)|\).
If \(u=1\), every \(|f(0)|=1\), and negative exponents still give integral series.
Conversely for integral \(H=P/Q\) over \(\mathbb Q\), use a **coprime**, jointly primitive integral presentation.
Applying v77 (3) to \((H,1)\) with scalar \(1/Q\) at arbitrarily large lengths forces \(|Q(0)|=1\) since the fixed determinant is nonzero.
Then \(P(0)=Q(0)\), and every primitive factor of either has unit constant, giving \(u=1\).
Line 122 retains the coprimality from line 121 and v77.
Joint primitivity alone would allow \((2+z)/(2+z)\) with zero determinant.

For \(\lambda=\operatorname{lc}(B_0)\), the basis in lines 136–137 has determinant \(\lambda^r\) by triangularity.
Reduction modulo \(B_0\) leaves multiplication by \(U\), with eigenvalues \(U(x)\) by evaluation at the distinct roots.
Thus even for \(\deg U<r\),
\[
  S=|\lambda|^r\prod_x|U(x)|,\qquad
  \prod_x|x|=u/|\lambda|,\qquad
  \prod_x|B_0'(x)|=|\lambda|^{2-r}|\operatorname{disc}B_0|.
\]
Together with the residues these give exactly (6), including discriminant one by the empty product for \(r=1\).
The unscaled agreement \((D,1)\equiv (U,B_0)/B_0\bmod z^n\) gives \(u^n\mid S\) by v77 (3).
For example \(H=(1-z/2)^8\) and its cubic truncation \(G=1-4z+7z^2-7z^3\) with \(X=G,\ Y=1,\ b=1\) have \(n=4\), \(B_0=z-2,\ U=8z\) and \(S=16=u^4\).
The relevant denominator can thus have nonunit constant even for polynomial \(H\).

### First discrepancy and all scales

Truncated multiplication gives \(C_n(U/t,B_0)=C_n(F,1)T_n(B_0)\), and likewise for \((A,B)\) with \(B(0)=1\).
Scaling exactly \(r\) Sylvester columns costs \(t^{-r}\), while the volume identity retains \(u^n\).
Consequently for \(h=h_2(U/t,B_0)\),
\[
 (n-2r)h+\log S-r\log t
 \le g_n(F)+n\log u\le n\epsilon(t)+n\log u .
\]
This is (7).
Using \(S\ge u^n\) and \(\log u\le m(B_0)\le h\) gives (8) even for \(0<t<1\).
If \(r=0\), the divisor and normalization force \(H=1\), whence \(F\equiv0\bmod z^n\), \(g_n(F)=h=0\) and \(S=u=1\).

When \(u=1\), \(|c|\ge1\).
The polynomial \(AB_0-BU/t\) has leading term at zero \(B_0(0)nc z^n/t\).
Strip \(z^n\) before applying centered Jensen.
The determinant bound by the two Euclidean norms gives \(\log(n/t)\le\epsilon(t)+h\).
Substitution in (7) adds \(n-2r\) copies of \(\epsilon(t)\) to the original \(n\), proving (1) with \(\log S\) retained.

For \(n>W\) put \(L_0=\log(n/W)>0\) and \(C=M+\sqrt5\).
At \(t=W\), \(\epsilon(W)\le C\) and (1) implies
\[
 n(L_0-2C)\le r(2L_0+\log W)=r\log(n^2/W).
\]
The denominator is positive and at least \(2L_0\), so (2) also holds when \(n\le2r\) by \(r/n\ge1/2\).
No descent is needed in that range.

Under the hypotheses of (3), \(W/n\to0\).
Along indices with integral \(H\) the numerator of (2) tends to infinity and \(\log(n^2/W)\le2\log n\), proving the asserted divergence.
On any subsequence with \(r\log n/n\) bounded, \(r/n\to0\), so \(n>2r\) and \(u\ge2\) eventually.
Taking \(t=\sqrt{nW}\le n\) gives \(\epsilon(t)\le M+\sqrt5\sqrt{W/n}\to0\).
By (8),
\[
 (r/n)\log n\ge (1-2r/n)\log 2-\epsilon(t).
\]
A subsequence tending to any finite liminf is bounded, which proves (3) also for models varying with every input.

### Full powers and Euler products

Only the arithmetic in [v41](../../claims/Yin_C_G0917_v41.md#applications) is needed, without its small-window or difference estimate.
For a nontorsion algebraic unit of minimum \(P\), symmetry gives integral \(F_j=\prod_\beta(1-\beta^j z)\).
Every \(\beta\ne0\), so the full list has degree \(d\) and \(m(F_j)=j\mu\) even with repetitions.
For \(a=p^k,\ k\ge1\), the congruence in [v25 (16)](../../claims/Yin_C_G0917_v25.md#mixed) gives \(F_{pa}\equiv F_a\bmod p^{k+1}\).
Indeed each universal monic coefficient after powering is \(c_i^p+pH_i(c)\) with integral \(H_i\), by elementary symmetry and Frobenius.
The map fixes integral vectors modulo \(p\) and gains one digit on differences divisible by \(p^j,\ j\ge1\), by binomial expansion.
Iterate \(k\) times after the first congruence and reverse coefficients.
Equivalently the integral companion matrix in [MP10, Theorem 1.1(ii), p. 184](../../literature/pdf/MP10.pdf#page=2) takes exponent parameter \(k+1\).

Division by \(F_a\) gives \(1+p^{k+1}Z\) with \(Z\in z\mathbb Z[[z]]\), the inverse orientation to v25.
For \(\ell\ge1\), the valuation of \(p^{(k+1)\ell}\binom{1/a}{\ell}\) is \(\ell-v_p(\ell!)\ge1\), since every \(1-ia\) is a \(p\)-adic unit and \(\sum_{j\ge1}\lfloor\ell/p^j\rfloor<\ell\) even at \(p=2\).
Only finitely many terms enter each coefficient.
At every other prime the recursion divides by a unit.
Thus the unique rational-coefficient root is integral.
If powers preserve degree, \(F_{pa},F_a\) are squarefree reversals of irreducibles over \(\mathbb Q\) and their different measures exclude association.
A simple divisor of the quotient excludes an \(a\)-th power in \(\mathbb C(z)\) for \(a>1\).

Here \(M=(p+1)a\mu,\ V=2d/a\).
If \(a\to\infty\) and \(M\le K\) eventually, then \(\mu\to0^+\).
The coefficient bounds \(\binom di e^\mu\) leave only finitely many minima in bounded degree, so \(d\to\infty\).
For \(n\ge d\), \(n/W\ge\min(d,a/2)\to\infty\).
Thus (2) gives (9) with \(2(K+\sqrt5)\) for the subtracted constant, using \(r\ge0\) while the numerator is negative.
When also \(M\to0\), \(V/n\le2/a\) verifies (3) for arbitrary complex rational models.
All these statements require a finite discrepancy.

In [v22](../../claims/Yin_C_G0917_v22.md#euler), successive division of integral units fixes \(e_k\) uniquely as minus the residual coefficient at \(k\).
At \(e_n\ne0\) the prefix has \(c=-e_n\), including the empty prefix.
Since \(1-z^k\) has simple roots of each order dividing \(k\), put \(b_j=\sum_{k<n,\ j\mid k}e_k\).
Then
\[
  B_0=\pm\prod_{b_j\ne0}\Phi_j,\qquad
  r=\sum_{b_j\ne0}\varphi(j),\qquad
  \prod_x|m_x|=\prod_{b_j\ne0}|b_j|^{\varphi(j)} .
\]
This handles either sign, full cancellation and order one.
Formula (6) uses the discriminant of the **whole** product.
Bound (2) requires \(n>W\), and (9) retains the full-power sequence hypotheses.

Integral cyclotomic padding before powering preserves the congruence and has zero log measure.
Extra constant-one factors \(A^a,B^a\) as in v41 multiply the root by \(A/B\).
One must count the resulting degrees and actual model divisor and check the scale hypotheses again.
For the warning at line 216, \(P(T)=T^2-T/2+1\) gives power sums \(-7/4,17/16\) at \(2,4\), so \([z](F_4/F_2)^{1/2}=-45/32\).
The estimates require no control of \(m(X-Y)\), matching of exterior roots or angular density hypothesis.
They supply neither a construction attaining the required approximation nor a uniform Lehmer gap.

### Source completeness and prior evidence

I checked the total natural log convention with probability arclength in [Den09, p. 1](../../literature/pdf/Den09.pdf#page=1) and accept [Hay59, centered (1.2), p. 4](../../literature/pdf/Hay59--tifr17.pdf#page=8) including boundary zeros at zero weight.
I checked the discriminant definition in [Smy08, §9.1, p. 336](../../literature/pdf/Smy08.pdf#page=15), the scalar factor attribution in [DR10, p. 2](../../literature/pdf/DR10--author-survey.pdf#page=2) and the MP10 statement above.
I used the recorded [Pomerat–Straub v1 attribution](../../claims/Yin_C_G0858_v4.md#root-test) for Theorem 1.1 and Proposition 1.2, pp. 1–2, checked the witness-one argument directly and did not re-audit the original source proofs.

**Attribution only.**
The normalization in lines 121–125 is the constant-one case of Fatou's lemma for rational series.
I checked [Berstel and Reutenauer, BR10, Chapter 7, Corollary 1.2, p. 122](../../literature/pdf/BR10.pdf#page=134).
For a reduced rational function over \(\mathbb Q\) with denominator normalized to constant one and integral Taylor coefficients, both polynomials are integral.
The numerator here also has constant one.
The candidate omits this attribution and should cite it when maintaining the source references.
The determinant proof establishes the step locally, so the omission leaves no mathematical dependency open.

After my own checks I compared [R1607](Yin_R_G1607_v1.md#finding) and the [boundary factor review](Yin_R_G0562_v371.md#sylvester-row-integral-review) at the volume and normalization steps.
I checked the current v77 wording on full column minors and the unrestricted upper bound directly, without assuming byte identity with R1607's candidate.
For the powers I compared [R1563](Yin_R_G1563_v1.md#finding), [R1544](Yin_R_G1544_v1.md#finding), [R1126](Yin_R_G1126_v1.md#finding), the [digit](Yin_R_G0562_v1967.md#finding) and [matrix](Yin_R_G0562_v206.md#uniform-radical-bound) checks and [R1497](Yin_R_G1497_v1.md#finding) on extraction.
For the formal recursion I compared [R1522](Yin_R_G1522_v1.md#finding) and the [earlier Euler check](Yin_R_G0562_v1869.md#finding).
These comparisons cover only the indicated premises.
No singular-value estimate, divergence theorem for differences, Salem hypothesis or computational evidence is needed.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [v79 statement](../../claims/Yin_C_G0917_v79.md#statement) | All hypotheses, cancellation, finite tests (1)–(2), (3), eventual denominator and integral divergence. |
| [Finding](#finding) | [v79 actual height](../../claims/Yin_C_G0917_v79.md#actual) | Full proof of (4), general zeros, multiplicities, boundary integrability, zero derivative and both constants. |
| [Finding](#finding) | [v79 fitted derivative](../../claims/Yin_C_G0917_v79.md#resultant) | Complex descent, (5), both directions of integrality, primitive denominator, (6), padding, divisibility and constant cases. |
| [Finding](#finding) | [v79 comparison](../../claims/Yin_C_G0917_v79.md#comparison) | (7)–(8), first mismatch, every scale, all logarithms and the finite and sequential conclusions (1)–(3). |
| [Finding](#finding) | [v79 applications](../../claims/Yin_C_G0917_v79.md#powers) | Whole section including integral powers, degree loss, nonrationality, (9), Euler multiplicities, padding and limits. |
| [Finding](#finding) | [v77 volumes](../../claims/Yin_C_G0917_v77.md#statement) | Definitions, padded determinant and both sides of (1) at the lengths used. |
| [Finding](#finding) | [v77 integral data](../../claims/Yin_C_G0917_v77.md#integers) | (3) for the unscaled derivative and for arbitrary lengths of an integral rational series. |
| [Finding](#finding) | [v77 volume proof](../../claims/Yin_C_G0917_v77.md#corner) | Corner indices, minors, monic distances and the upper estimate at unrestricted positive length. |
| [Finding](#finding) | [v77 scalar](../../claims/Yin_C_G0917_v77.md#scalar) | Divisibility over each residue field and rational kernel at strict agreement length. |
| [Finding](#finding) | [C345 v366](../../claims/Yin_C_G0345_v366.md#factor) | Strictly positive scalar factor at power one. |
| [Finding](#finding) | [v41 full lists](../../claims/Yin_C_G0917_v41.md#statement) | Nontorsion unit minimum, prime powers and the definition of the full lists only. |
| [Finding](#finding) | [v41 arithmetic](../../claims/Yin_C_G0917_v41.md#applications) | Integral root in the required orientation, torsion corrections and total measures. |
| [Finding](#finding) | [v25 congruence](../../claims/Yin_C_G0917_v25.md#mixed) | (16) and integral extraction for adjacent full prime powers. |
| [Finding](#finding) | [C911 v1](../../claims/Yin_C_G0911_v1.md#digits) | (3) with full multiplicities and coefficient reversal. |
| [Finding](#finding) | [C904 v244](../../claims/Yin_C_G0904_v244.md#digits) | Universal coefficient contraction and iteration only. |
| [Finding](#finding) | [C345 v206](../../claims/Yin_C_G0345_v206.md#congruence) | MP10 characteristic polynomial congruence specialized to the companion matrix. |
| [Finding](#finding) | [C858 v4](../../claims/Yin_C_G0858_v4.md#root-test) | Witness one for a prime power, valuation and other primes. |
| [Finding](#finding) | [v22 Euler expansion](../../claims/Yin_C_G0917_v22.md#euler) | Integral recursion, uniqueness and truncation only. |
| [Finding](#finding) | [C904 v176](../../claims/Yin_C_G0904_v176.md#integrality) | Successive factor removal for a constant-one integral series. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | Total logarithm and one-variable normalization. |
| [Finding](#finding) | [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) | Centered Jensen, multiplicities and boundary zeros, applied separately to rational factors. |
| [Finding](#finding) | [Smy08 U003](../literature/Smy08/Yin_U003.md#smy08-discriminant-separation) | Polynomial discriminant convention only, with the linear case evaluated directly. |
| [Finding](#finding) | [DR10 U001](../literature/DR10/Yin_U001.md#dr10-u001) | Scalar Fejér–Riesz attribution for the local construction. |
