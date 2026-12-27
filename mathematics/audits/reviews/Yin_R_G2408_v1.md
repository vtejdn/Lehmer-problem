---
author: Yin
---

# Independent review of the modular measure bound for small doubling

## Finding

At 2026-12-27T22:35 UTC a Codex agent for Sheng Yin independently reviewed the entire working [C948 v3](../../claims/Yin_C_G0948_v3.md#statement) with SHA-256 `E5CC3BBF82ABA2A490BDE2FDA7366FF893E245B72ECF9CC284F2F53EE0F5E29E`.
I found no mathematical gap in (3) or either specialization.
The historical comparison with Chen needs the endpoint qualification below.
This finding covers the intermediate estimate under the detection and growth hypotheses.
It gives no decision on the unrestricted Mahler measure problem.

I worked in a fresh isolated context and took no part in developing the proof.
I formed my first findings from the candidate, the relevant mathematical sections of C948 v2 and the cited original mathematics with assessment histories withheld.
I then compared the applicable source records and the [selected v2 decision](../../claims/Yin_C_G0948_v2.md#decision-indexed-simultaneous-tests) with those checks.
I used no earlier project review as a substitute for checking an argument.

### Level and loss in the parameters

The \(J\) ratios telescope to \(K_{Jq}/K_{2Jq}\ge C^{-1}\), so the largest is at least \(\exp(-\log C/J)\ge1-\eta/4\).
For \(1\le j\le q\), inclusion by padding with zero gives \(K_{T-j}\ge K_{T-q}\), hence a contribution of at least \(3\eta/4\) to each corresponding summand of \(T\Psi_T(\eta)\).
The ceilings satisfy \(J\le 5(1+\log C)/\eta\) and \(q\le 2BU/\eta\).
Thus \(T\le20(1+\log C)BU/\eta^2\).
In \(\log(CkT^r)\), both \(\log k\) and \(\log(1/\eta)\) are bounded by \(U\log p\), and \(\log U\le U\le U\log p/\log 2\).
This gives a bound \(c_{C,r}(1+\log B)U\log p\) with \(c_{C,r}\) independent of \(B\).
Taking \(B/2\ge c_{C,r}(1+\log B)\) once suffices for (6), including \(p=2\).

### Multiplicities and the two ranks

I checked Che26c, Lemma 6.1 on p. 14, for the integral lift even when the allowed endpoints are unused.
Multiplication by the lift modulo \(P\) has reduced rank \(s=d-\deg\gcd(\bar P,A)\) because the kernel modulo \(p\) consists of the multiples of \(\bar P/\gcd(\bar P,A)\).
Integral invertible row operations give \(d-s\) rows divisible by \(p\), so all minors of order \(j\) have valuation at least \((j-s)_+\) by applying the inverse operations as well.
Dividing the exterior power by this power of \(p\) leaves integral eigenvalues at the chosen place.
Triangularization gives the products of \(j\) evaluations at separate root indices even for repeated roots.
Taking all \(j\) indices of depth below one gives a capped sum at least \(d-j+(j-s)_+\ge d-s\), including \(j=0\) and exact zeros of the lift.
This argument counts multiplicities before splitting and permits distinct factors to share roots after reduction.

By Hun74, Lemma III.6.11, clearing denominators to primitive integral factors gives a primitive product.
Primitivity and monicity of \(P\) force the scalar and the positive leading coefficients to be one.
The factors of mean capped depth at least \(\eta\) therefore account with repetitions for \(d_*\ge(\delta-\eta)d/(1-\eta)\ge\delta d/2\).
Each factor of degree \(D\) contributes \(Dh\) by the Den09 and Smy08 conventions.

In the dependent case the rational relation holds at every conjugate.
Applying Chen's contrapositive with \(K=K_T\ge2\) distinct indices and interval length \(L=TN\) gives
\[
 Nh>\frac{1}{1024TK^2}\ge\frac{1}{1024 C^2 k^2 T^{2r+1}}
 \gg_{C,r}\frac{\delta^{4r+2}}{k^2U^{2r+1}}.
\]
This covers \(K>D\) as well.

In the independent case the rational coordinate matrix has rank \(K\), preserved by the invertible embedding matrix of the power basis.
I checked the following features of C948 v2 (2) for the resulting nonzero minor.
The lift has a unit coefficient, and the pivot is the highest exponent \(a_0\) surviving reduction.
In v3 positive gcd degree forces \(1\le a_0=\deg A\le N\), with strict upper inequality possible when the last position is unused.
The general column argument in v2 also permits \(a_0=0\).
The nested sets \(ja_0+(T-j)S\) assign maximal levels \(j_a\) to the columns, with exactly \(K_{T-j}\) columns satisfying \(j_a\ge j\).
The replacement \(X^{a-j_a a_0}A_0^{j_a}\) is supported on \(TS\) and has reduced degree \(a\), so the column determinant is a unit.
For a fraction \(u\) of the chosen rows at depth at least \(t\), every permutation pairs at least \((Ku+K_{T-j}-K)_+\) such rows with levels at least \(j\).
Integrating up to one avoids any problem at infinite depth, with zero cost assigned to level zero.
Averaging the conjugates of the fixed minor samples each root equally, so convexity gives the integral of \(\Psi_T(f_p(t))\) as a lower bound after normalization by \(KT\).
The nonzero integral norm and the original row bounds give the upper cost \(Nh+\log K/(2T)\) after the local integral is weighted by \(\log p\).

On the unit interval \(\int_0^1 f_p(t)\,dt\) is the selected factor's mean capped depth.
Monotonicity and convexity give at least \(\Psi_T(\eta)\) for the integral of the charge.
Subtracting the loss in (6) leaves \(Nh\ge q\eta\log p/(2T)\ge\eta\log p/(4J)\gg_C\delta^2\log p\).
This implies (7) uniformly since \(p\ge2,\ U\ge1,\ \delta\le1\).
Summing \(Dh\) adds the factor \(d_*/N\) to the lower bound for \(Nh\), with nonnegative contributions elsewhere.
The resulting exponent of \(\delta\) is \(4r+3\), and the powers of \(k\) and \(U\) in the denominator are \(2\) and \(2r+1\).

### Rank input and its source boundary

I checked Che26c, Hexagon 2612.04014v1, p. 3 and Lemmas 5.1 and 5.2 on pp. 12–13, including the rendered conjugation and exponents, against the rank section of U001.
For \(D>L\) distinct roots give independence by root counting.
Otherwise suppose \(Lh\le1/(1024K^2)\).
For a positive exponent difference \(b\le L\), write \(s=[\mathbb Q(\alpha^b):\mathbb Q]\), \(\ell=\lceil\log_2(2K)\rceil\) and \(R=128K^2\ell\).
The relative norm \(\gamma\) of \(\alpha\) down to \(\mathbb Q(\alpha^b)\) satisfies \(\gamma^b=(\alpha^b)^{D/s}\).
It is a nonzero nontorsion algebraic integer of degree \(e\le s\) and height \(Dh/s\), so its total measure is at most \(Dh\le Lh\).
Degree one costs at least \(\log 2\).
For \(2\le e\le s<R\), Vou96, Corollary 2 gives a measure greater than \(2/\log^3(3R)\ge1/(864K^2)\).
Indeed \(K\le2^{\ell-1}\) and \(\ell\le2^\ell\) give \(\log(3R)\le(7+3\ell)\log 2\le6\ell\), while \(\ell^3\le2^{2\ell-1}<8K^2\) follows from the base case two and the successive ratio at most \(27/8\).
Hence \(s\ge R\).
I accept Voutier at statement scope after checking the normalization, Theorem and Corollary 2 in arXiv:1211.3110v1, pp. 1, 3–4.
The proof and numerical verification of that source are outside this review.

For the \(s\) distinct conjugates \(y_i\) of \(\alpha^b\), put \(L_i=\max(1,|y_i|)\) and \(w_i=y_i/L_i^2\).
The inequality \(|y_i-y_j|/(L_iL_j)\le|1-\overline w_i w_j|\) follows by squaring inside the circle, inversion outside and equality across the circle.
Smoothing uses \(|1-\rho u|^2-\rho|1-u|^2=(1-\rho)(1-\rho|u|^2)\ge0\) for \(0<\rho<1,\ |u|\le1\).
The logarithm series converges absolutely and its sums over ordered pairs are nonnegative squared moments.
The first term \(\rho|\sum_i w_i|^2\) is bounded above by
\[
 s\log(1/(1-\rho))-\tfrac12s(s-1)\log\rho+2s(s-1)bh
\]
from the diagonal, the nonzero integral discriminant and \(\sum_i\log L_i=sbh\).
At \(\rho=1-1/s\), division by \(\rho s^2\) gives at most \((\log s+1/2)/(s-1)+2bh\), sufficient for (5.1).

Every \(y_i\) occurs \(D/s\) times among the powers of the conjugates \(z_i\) of \(\alpha\).
For columns \(a<a+b\), the reflected term in the normalized Gram average has multiplier \(|z_i|^{2a}\) inside and \(|z_i|^{-2(L-a-b)}\) outside.
The average error is at most \(4Lh\), also on the diagonal relative to one, by \(1-e^{-x}\le x\) for \(x\ge0\) and \(\sum_i|\log|z_i||\le2Dh\) from the nonzero integral norm.
Since \((1+\log s)/s\) decreases, the squared reflected mean is at most \((12/128+4/1024)/K^2<1/(9K^2)\).
Adding the error gives entrywise deviation below \(1/(2K)\) from the identity, proving strict diagonal dominance even at the height threshold.

### The two growth hypotheses

For the box I checked the coupling in C948 v2 with \(1\le s\le t\).
Each level fills the scaled integer box before projection, and the coupled vectors satisfy \(0\le V_i-W_i\le(t-s)b_i\).
A smaller representative of the image of \(W\) would translate by \(V-W\) to a smaller one for \(V\), since the affine offsets cancel within each level.
Comparing the probabilities of being least gives \(K_s/K_t\ge\prod_i\frac{sb_i+1}{tb_i+1}\ge(s/t)^r\), including collisions and zero sides.
The pairs \((1,n)\) and \((n,2n)\) give (2) with \(C=2^r\), and \(r=2\) yields exponents \(11,5\).

For small doubling the minimizing set \(Y\) satisfies the Petridis hypothesis for every nonempty subset of \(Y\).
Inserting a translate with overlap \(Y_0\) already accounts for the translated \(Y_0+S\) in the enlarged union, giving the stated increment also for empty overlap.
Iteration and the difference injection with intermediate set \(-Y\) yield \(|nS-mS|\le H^{n+m}k\).
Thus \(|S-S|\le H^2k\) and \(|3S-S|\le H^4k\).
Disjoint translates of \(S\) give the asserted cover of \(2S-S\) by \(m\le H^4\) translates of \(S-S\).
Starting with \(S\subseteq S-S\), adding \(S\) proves (8), and the first \(m-1\) multiplicities give at most \(n^{m-1}\) choices even at \(n=1\).

For the ratio argument the \(2n\) possible values per multiplicity require \(\lceil2n/q\rceil\le8m+1\) intervals, using \(q\ge n/(4m)\) for \(n\ge4\) and \(q=1\) for \(n=2,3\).
After the fixed translation by \((q-1)\sum_i c_i\), the remainders use \(\sum_i(q-1+u_i)\le2m(q-1)\le n-2\) elements of \(S\).
Padding by zero includes the case \(0S=\{0\}\).
Restoring \(S-S\) from (8) gives translates of \((n-1)S-S\), of size at most \(HK_n\) by the triangle inequality through \(-S\).
Consequently \(r=\lceil H^4\rceil\) and a single \(C\) depending only on \(H\) suffice, including the original ratio at \(n=1\).
I verified the additive attributions against Pet12, Proposition 2.1 and Tao08, Lemmas 3.2 and 3.6 in the cited preprints.

### Scope of the comparison

At fixed positive lower bound \(\delta_0\), \(p\ge k^\epsilon\) gives \(U\le1+(1+\log(2/\delta_0)/\log 2)/\epsilon\).
The factor \(k^{-2}\) remains in (3).
Che26c (6.1)–(6.2) on p. 13 use \(K_0=(T+1)^s\) for the term allowance \(s\), consistent with the comparison of column bounds.
Theorem 3(2) on p. 3 assumes a nonzero constant term of the test and positive test degree.
For the bounded-\(k\) comparison with a uniformly positive detection fraction and \(N=O(d)\), if \(p\mid P(0)\) then \(m(P)\ge\log|P(0)|\ge\log 2\) because \(P(0)\ne0\).
Otherwise removing the initial power of \(X\) from \(A\) preserves the gcd, and positive detection forces the remaining test to have positive degree at most \(N\).
This explains the comparison for unused endpoints.
The proof of (3) uses neither that theorem's numerical optimization nor a universal existence assertion for the tests.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C948 v3 context](../../claims/Yin_C_G0948_v3.md#origin) | I checked the comparison with the column count in Che26c (6.1)–(6.2) and the division into two ranks. |
| [Finding](#finding) | [C948 v3 statement](../../claims/Yin_C_G0948_v3.md#statement) | I checked (1)–(3), unused positions, uniform constants, both specializations and the large prime consequence. |
| [Finding](#finding) | [Choice of level](../../claims/Yin_C_G0948_v3.md#level) | I checked the grid, the retained summands and the uniform choice of the constant in (4)–(6). |
| [Finding](#finding) | [Individual factors](../../claims/Yin_C_G0948_v3.md#factor) | I checked capped depths, selection with repetitions, both rank estimates and summation to (3). |
| [Finding](#finding) | [Images of boxes](../../claims/Yin_C_G0948_v3.md#box) | I checked both uses of the ratio bound on distinct images. |
| [Finding](#finding) | [Small doubling](../../claims/Yin_C_G0948_v3.md#doubling) | I checked the growth iteration, covering, induction, interval count, translations and final ratio at every level. |
| [Finding](#finding) | [Limits](../../claims/Yin_C_G0948_v3.md#limits) | I checked the dependence on growing support, the Voutier boundary and the endpoint qualification for Theorem 3(2). |
| [Finding](#finding) | [C948 v2 finite inequalities](../../claims/Yin_C_G0948_v2.md#statement) | I checked indexed independence, the definition of the charge and (2) at one prime and unit clipping depth. |
| [Finding](#finding) | [C948 v2 determinant](../../claims/Yin_C_G0948_v2.md#determinant) | I checked the nonzero minor, integral norm and averaged row cost for an irreducible factor. |
| [Finding](#finding) | [C948 v2 local estimate](../../claims/Yin_C_G0948_v2.md#local) | I checked the reduced pivot, nested levels, permutation bound and convex averaging used at this prime. |
| [Finding](#finding) | [C948 v2 box count](../../claims/Yin_C_G0948_v2.md#shape) | I checked the uniform vector argument for (6) with collisions. |
| [Finding](#finding) | [Che26c U001](../literature/Che26c/Yin_U001.md#che26c-u001) | I identified the Hexagon edition, Theorem 3 and the scope of the modular comparison. |
| [Finding](#finding) | [Che26c rank](../literature/Che26c/Yin_U001.md#rank) | I checked the proofs of Lemmas 5.1 and 5.2 and the threshold for the distinct exponents in the chosen sumset. |
| [Finding](#finding) | [Che26c multiplicity](../literature/Che26c/Yin_U001.md#multiplicity) | I checked Lemma 6.1 for arbitrary integral lifts and repeated factors without endpoint requirements. |
| [Finding](#finding) | [Che26c columns](../literature/Che26c/Yin_U001.md#columns) | I checked the triangular and norm arguments used in v2 and the change to a pivot chosen after reduction. |
| [Finding](#finding) | [Vou96 height](../literature/Vou96/Yin_U001.md#height) | I checked the statement and application of Corollary 2 to the relative norm of degree at least two. |
| [Finding](#finding) | [Den09 measure](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the total natural logarithm convention with all root multiplicities. |
| [Finding](#finding) | [Smy08 height](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I checked the degree conversion between absolute height and the measure of each minimal polynomial. |
| [Finding](#finding) | [Hun74 primitive products](../literature/Hun74/readme.md#primitive-products) | I checked Lemma III.6.11 and its monic specialization over the integers. |
| [Finding](#finding) | [Pet12 growth](../literature/Pet12/readme.md#edition) | I checked Proposition 2.1 for the minimizing subset with the additional translates on the left. |
| [Finding](#finding) | [Tao08 triangle](../literature/Tao08/readme.md#triangle) | I checked the two negative intermediate sets in the finite additive form of Lemma 3.2. |
| [Finding](#finding) | [Tao08 covering](../literature/Tao08/readme.md#covering) | I checked Lemma 3.6 with translates of the original set indexed by elements of \(2S-S\). |
