---
author: Yin
---

# Independent review of simultaneous modular tests with deficient rank

## Finding

I found no mathematical gap in (1)–(4) of [C948 v4](../../claims/Yin_C_G0948_v4.md#statement), including the fractional rank bound (5) and the use of an arbitrary nonzero maximal minor.
The conclusions have the stated hypotheses on \(P\), the tests, the support growth in (3) and the rational relation in (4).
The existence of suitable tests or relations for arbitrary polynomials of small positive measure remains open here.
This finding covers the intermediate Claim only and makes no Task determination.

At 2026-12-27T23:03 UTC I completed this review as an isolated Codex reviewer for Sheng Yin, with no role in developing the proof.
I checked the whole working text of C948 v4 at SHA-256 `C7B2BDF04A59362F1398DBA47A7F43EB3ECD4BFF5D5BB06D0A31BFC4C1FF5C26`.
I formed my initial findings from the candidate and the cited mathematical sections of C948 v2 and v3 with assessment histories withheld.
I then checked the applicable input decisions, source records and cited original passages.
I used no development dialogue, author defense or earlier review verdict to establish a step.

### The rank loss

The total measure in Den09 and the height in Smy08 give \(m(P)=\sum e h\) over the monic irreducible factors with repetitions.
Here \(h\) is the absolute logarithmic height of a root of a degree \(e\) factor.
After clearing denominators, the product of the primitive factors with positive leading coefficients is primitive by Gauss's lemma.
The rational scalar relating this product to the primitive monic \(P\) must equal one.
All the factors are therefore monic and integral.

For \(L<e\), a nontrivial complex linear dependence would give a nonzero polynomial of degree at most \(L\) vanishing on \(e\) distinct points, which is impossible.
For \(Lh\ge1\) the fractional loss is at most one.
In the remaining case \(e\le L\) and \(Lh<1\), fix \(1\le b\le L\) and put \(s=r_b\) for the degree of \(\beta=\alpha^b\).
The \(e/s\) extensions of each embedding give equal fibre sizes and the norm identity \(\gamma^b=\beta^{e/s}\).
This makes \(\gamma\) nonzero and nontorsion, and the norm is integral.
Taking heights gives \(h(\gamma)=eh/s\).
For \(q=\deg\gamma\le s\), Voutier gives \(eh\ge qh(\gamma)>2/\log^3(3q)\) when \(q\ge2\).
A rational \(\gamma\) has absolute value at least two, so \(eh\ge\log 2\) for \(q=1\), including \(s=1\).

I checked Chen's Lemma 5.1 using the reflected points \(w_i=w(y_i)\).
The off-diagonal comparison with \(\lvert1-\overline{w_i}w_j\rvert\) follows by squaring on the same side of the circle and gives equality on opposite sides.
The sum of the ordered log distances is the log absolute discriminant and is nonnegative.
For \(s\ge2\) the logarithmic series at \(\rho=1-1/s\) converges absolutely and its summed terms are \(\rho^n\lvert\sum_i w_i^n\rvert^2/n\).
Keeping the first term and dividing by \(\rho s^2\) bounds the squared mean by
\[
  \frac{\log s+1/2}{s-1}+2bh
  \le \frac{2(1+\log s)}s+4bh .
\]
Here the diagonal costs at most \(s\log s\) and the change of radius costs at most \(s/2\) before division.
Since \((1+\log s)\log^3(3s)/s\) is bounded and \(b,e\le L\), the squared mean is \(O(Lh)\) with an absolute constant.
For \(s=1\) the bound follows from \(\lvert w_1\rvert\le1\) and \(Lh\ge\log 2\).

In the scaled Gram entry at \(a,a+b\) the factors multiplying \(w(z_i^b)\) are \(\lvert z_i\rvert^{2a}\) inside the circle and \(\lvert z_i\rvert^{-2(L-a-b)}\) outside.
Both factors equal one on the circle.
The positive log radii sum to \(eh\) and the signed sum is nonnegative by the integral norm.
Thus \(1-\exp(-x)\le x\) for \(x\ge0\) gives mean error at most \(4Lh\), including the diagonal with \(b=0\).
Its square is \(O(Lh)\) in this case.
The nonzero row scalings preserve rank, and the normalized Gram matrix has the same kernel as the scaled matrix.
Each of \(K-R\) orthonormal kernel vectors contributes one to the squared Frobenius norm of \(G-I\).
The entrywise bounds give \(K-R\ll K^2Lh\), with no dependence on the nonzero singular values.

### The minor and the shift

On one orbit \(1\le R\le\min(e,K)\), since the constant column is present.
A fixed nonzero \(R\)-minor is integral and every conjugate remains nonzero.
The product over the full splitting group is a nonzero rational integer, giving (6) at all primes with the indicated normalizations.
Hadamard's inequality uses only the \(R\) selected columns at infinity.
Every selected row visits each conjugate equally often, so its mean logarithmic cost is at most \(\tfrac12\log R+TN h\).

For a fixed prime and conjugate minor let \(X\) be the original \(R\) by \(K\) array on its rows, and let \(Y=XD\) denote all the new columns.
The \(K\) by \(K\) coefficient matrix \(D\) is integral because \(a-j_a a_0\in(T-j_a)S\) and the coefficients of \(A_p\) are integral.
Reduction makes the column at \(a\) have top degree \(a\) and nonzero leading coefficient, including \(j_a=0\) and the pivot \(a_0=0\).
The determinant is therefore a unit and the adjugate formula puts every entry of \(D^{-1}\) in the valuation ring even when higher coefficients disappear on reduction.
Writing subscripts on \(X,Y\) for column selections, I obtain for the original column set \(I\) of size \(R\)
\[
 \det X_I=\sum_{\substack{J\subseteq TS\\ \lvert J\rvert=R}}
                    \det Y_J\,\det (D^{-1})_{J,I}.
\]
Thus a uniform valuation bound for every new minor passes to the original one.
This argument needs invertibility only of the full coefficient matrix.

The nesting gives exactly \(K_{T-j}\) columns at level at least \(j\), so any choice of \(R\) columns has at most \(K-K_{T-j}\) below it.
Writing \(u=u_\sigma(t)\), \(b=1-K_{T-j}/K\) and \(v=R/K\), the count divided by \(R\) is at least \((u-b/v)_+\).
For \(b\le v\), \(b/v-b=b(1-v)/v\le1-v\).
For \(b>v\), \(u-(1-v)-b\le0\).
These cases prove (7) with the loss \(a_*=1-v\) inside each positive part, including \(v=1\), \(R=1\) and \(j=T\).

With finite cutoff \(M_0\), summing the integrated pair counts gives the sum of \(j_a\min(M_0,v_p(A_p(z_i)))\) over the matched entries of a permutation.
The monomial factors have nonnegative valuations, and zero powers give zero cost even at exact zeros.
The ultrametric inequality passes the lower bound \(RT\int_0^{M_0}\Psi_T(u_\sigma(t)-a_*)\,dt\) through both determinant expansions.

### Averaging and multiplicity

At a given \(p,t\) only the roots move under the group action on the rows, with \(A_p\) held fixed.
Each selected row has indicator mean \(f_{p,\alpha}(t)\), so the mean of \(u_\sigma(t)\) is the same by linearity.
Covariances between different rows or copies of a factor never enter this calculation.
Convexity, division of (6) by \(RT\) and \(\log R\le\log K\) give (8) first for finite sets of primes and finite cutoff.
Monotone convergence applies to the nonnegative integrands, including infinite depths.

Assign weight \(e/d\) to each copy of each orbit.
These weights sum to one, and their means of \(Nh\), \(f_{p,\alpha}(t)\) and \(a_*\) are \(M\), \(f_p(t)\) and some \(\bar a\le BKT M\) by (5) with \(L=TN\).
For these weights the mean of \(\Psi_T(f_{p,\alpha}(t)-a_*)\) is at least \(\Psi_T(f_p(t)-\bar a)\), which dominates \(\Psi_T(f_p(t)-\epsilon)\).
This uses convexity and monotonicity on all of \(\mathbb R\), so negative arguments and \(\epsilon\ge1\) cause no exception.

The finite family of nonzero tests over \(\mathbb F_p\) contains the constant one, and any maximizer admits an integer lift on the same support.
In Chen's Lemma 6.1, multiplication by the lift modulo \(P\) has reduced nullity \(d-r_0=\deg\gcd(\bar P,\bar A_p)\) by division by the gcd.
Lifting invertible row operations leaves \(d-r_0\) rows divisible by \(p\), so all \(j\)-minors have valuation at least \((j-r_0)_+\), also before the operations by the inverse expansion.
Triangularizing the companion matrix gives the eigenvalues on the exterior power as products at distinct indices, allowing equal roots.
Take \(j\) to be the number of valuations below one.
Dividing that exterior power by \(p^{(j-r_0)_+}\) leaves an integral matrix, so the sum of those valuations is at least \((j-r_0)_+\).
Capping gives at least \(d-j+(j-r_0)_+\ge d-r_0\), including \(j=0,d\).
This proof needs no endpoint coefficient or separability condition.
Consequently \(\int_0^1 f_p(t)\,dt\ge\Delta_p\) for these lifts, and Jensen's inequality on the unit interval with the same shift proves the second half of (1).

### Parameters and support growth

The \(J\) adjacent ratios telescope to \(K_{Jq}/K_{2Jq}\ge1/C\).
Since \(\log C/J\le\delta/8\), a selected \(T=iq\) gives the claimed ratio even at \(C=1\).
The ceilings give \(J\le(9+8\log C)/\delta\), \(q\le2AU/\delta\) and \(T\le2Jq\).
Then \(\log K\le\log(Ck)+r\log T\ll_{C,r}(1+\log A)U\Lambda\) because \(\Lambda\ge\log2\), \(U\Lambda\ge\log(2k/\delta)\) and \(\log U\le U\).
Since \(q\delta\Lambda\ge AU\Lambda\), choosing \(A\) so that \(A/(1+\log A)\) exceeds four times the implied constant gives (9) uniformly.

For \(\epsilon>\delta/4\) the bound \(M>\delta/(4BKT)\) gives \(\delta/(kT^{r+1})\) up to constants and hence the exponents \(2r+3\) and \(r+1\) of (3).
For \(\epsilon\le\delta/4\), monotonicity of the sumsets makes each of the first \(q\) terms at least \(5\delta/8\) at every selected prime.
Using \(\delta/2\) and subtracting the cost in (9) leaves \(3q\delta\Lambda/(8T)\ge3\delta\Lambda/(16J)\gg_C\delta^2\).
This suffices since \(k\ge2\), \(r\ge1\), \(U\ge1\) and \(0<\delta\le1\).
Rescaling by \(d/N\) gives (3).
At one prime the displayed lower-bound expression improves over v3 by the factor \(kU^r/\delta^{2r}\) before implicit constants.
For fixed positive \(\delta\) and \(\Lambda\ge c\log k\), \(U\) stays bounded.

I checked both growth arguments in v3.
For the box at levels \(s\le t\), the coupled uniform integer vectors differ coordinatewise by an amount between zero and \((t-s)b_i\).
If the level \(t\) vector is lexicographically least for its image, a smaller representative at level \(s\) would translate by this difference to a smaller one at level \(t\).
Counting least representatives thus gives \(K_s/K_t\ge\prod_i\frac{sb_i+1}{tb_i+1}\ge(s/t)^r\), including collisions and zero sides.
The pairs \((1,n)\) and \((n,2n)\) give \(C=2^r\).

For small doubling, the overlap of a new translate of the minimizing \(Y\) with earlier translates contributes its entire sum with \(S\) to the old union after addition.
Minimality therefore bounds each new increment by \(a\) times the original increment, also for empty overlap.
Iteration and the difference injection with intermediate set \(-Y\) give \(\lvert nS-mS\rvert\le H^{n+m}k\).
A maximal disjoint family of translates of \(S\) by members of \(2S-S\) in \(3S-S\) gives a covering of \(2S-S\) by \(X+S-S\) with \(m=\lvert X\rvert\le H^4\).
Induction gives \(nS\subseteq(n-1)X+S-S\), hence \(K_n\le n^{m-1}H^2k\) by counting the first \(m-1\) multiplicities.
For the ratio, the interval length \(q=1+\lfloor(n-2)/(2m)\rfloor\) equals one for \(n=2,3\) and is at least \(n/(4m)\) for \(n\ge4\).
There are at most \(8m+1\) intervals per coordinate.
For \(x_i=a_i+b_i-c_i\) and residual multiplicities \(0\le u_i<q\), adding the fixed \((q-1)\sum_i c_i\) gives \(\sum_i(u_i a_i+u_i b_i+(q-1-u_i)c_i)\).
This uses at most \(2m(q-1)\le n-2\) elements of \(S\), with zero available for padding.
The remaining \(S-S\) yields translates of \((n-1)S-S\), of size at most \(HK_n\) by the triangle inequality with intermediate set \(-S\).
The original assumption covers \(n=1\), so the constants depend only on \(H\).

### Exact offsets

Translating the offsets preserves both cardinalities and puts \(S+E\) in \([0,N+w]\), also for a singleton \(E\).
On each orbit the vectors of \(X^jF\) lie in the kernel since \(F\) vanishes there.
A complex linear relation would give \(F\sum_{j\in E}c_jX^j=0\) in \(\mathbb C[X]\), forcing every \(c_j=0\).
Thus (5) gives \(h\ge\lvert E\rvert/(B(N+w)\lvert S+E\rvert^2)\).
Summing with degrees counts each copy of a factor without imposing higher vanishing on \(F\).
For \(E=S\), \(w=N\) and \(\lvert S+S\rvert\le Hk\) give \(m(P)\ge d/(2BNH^2k)\).

### Source scope

I checked the cited local passages against Chen's Hexagon 2612.04014v1, pp. 12–15, through (6.4) for the column argument.
Chen uses the norm and triangular column operations when all power columns are independent.
The rectangular expansion and fractional loss were checked directly in v4.
I accept Voutier's Corollary 2 at statement scope from arXiv 1211.3110v1, pp. 1, 3–4.
Its proof and numerical verification remain outside this review.
I checked the measure definition in Den09, p. 1, and the degree normalization in Smy08, (1)–(5).
The distinction between total measure and absolute height is essential in the factor average.
I also checked Hungerford's Lemma III.6.11, Petridis's Proposition 2.1 and the finite additive specializations of Tao's Lemmas 3.2 and 3.6 in the passages listed below.
I found no unresolved source issue for these uses.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C948 v4 statement](../../claims/Yin_C_G0948_v4.md#statement) | I checked both prime sums, the growth hypotheses, the quantitative conclusions and the exact relation with all multiplicities. |
| [Finding](#finding) | [C948 v4 context](../../claims/Yin_C_G0948_v4.md#origin) | I checked the distinction between the earlier full rank hypothesis and the new deficient rank argument. |
| [Finding](#finding) | [Fractional loss](../../claims/Yin_C_G0948_v4.md#rank) | I checked (5) for every degree and length, including degree loss under powers, the norm and the kernel dimension. |
| [Finding](#finding) | [Maximal minors](../../claims/Yin_C_G0948_v4.md#minors) | I checked (6)–(8), the inverse expansion, all threshold cases, infinite depths and averaging over embeddings. |
| [Finding](#finding) | [Factor average](../../claims/Yin_C_G0948_v4.md#average) | I checked both applications of Jensen's inequality, repeated factors, integral lifts and the shift in (1). |
| [Finding](#finding) | [Choice of level](../../claims/Yin_C_G0948_v4.md#choice) | I checked (9), both branches of (3), the powers of all parameters and both applications of (2). |
| [Finding](#finding) | [Offset relations](../../claims/Yin_C_G0948_v4.md#offsets) | I checked translation, complex independence, degree weights and the specialization of (4) to the original support. |
| [Finding](#finding) | [Detection limits](../../claims/Yin_C_G0948_v4.md#limits) | I checked the threshold and source qualifications and the conditional scope of the tests. |
| [Finding](#finding) | [C948 v2 statement](../../claims/Yin_C_G0948_v2.md#statement) | I checked the indexed independence assumption and the original domain of the threshold function. |
| [Finding](#finding) | [C948 v2 determinant](../../claims/Yin_C_G0948_v2.md#determinant) | I checked how the norm and archimedean row estimate apply to a chosen minor of smaller size. |
| [Finding](#finding) | [C948 v2 columns](../../claims/Yin_C_G0948_v2.md#local) | I checked the pivot after reduction, nested sets and permutation counts under the change in rank. |
| [Finding](#finding) | [C948 v2 box count](../../claims/Yin_C_G0948_v2.md#shape) | I checked the coupled representative proof of (6) used in the box case. |
| [Finding](#finding) | [C948 v3 statement](../../claims/Yin_C_G0948_v3.md#statement) | I compared (3) at a single prime under the same growth assumptions and normalization. |
| [Finding](#finding) | [C948 v3 level selection](../../claims/Yin_C_G0948_v3.md#level) | I checked the ratio argument and the replacement of the single prime weight by the sum of logarithms. |
| [Finding](#finding) | [C948 v3 boxes](../../claims/Yin_C_G0948_v3.md#box) | I checked both growth inequalities for distinct images of the entire box. |
| [Finding](#finding) | [C948 v3 small doubling](../../claims/Yin_C_G0948_v3.md#doubling) | I checked minimality, both triangle inequalities, covering and the multiplicity partition at every scale. |
| [Finding](#finding) | [Che26c U001 rank](../literature/Che26c/Yin_U001.md#rank) | I checked Lemma 5.1 and the norm and scaled Gram computations on pages 12–13 at the scope used in (5). |
| [Finding](#finding) | [Che26c U001 columns](../literature/Che26c/Yin_U001.md#columns) | I checked the full rank triangular change and the norm estimate through (6.4) on pages 14–15. |
| [Finding](#finding) | [Che26c U001 multiplicity](../literature/Che26c/Yin_U001.md#multiplicity) | I checked Lemma 6.1 on page 14 for arbitrary integral lifts and repeated root indices. |
| [Finding](#finding) | [Vou96 U001 height](../literature/Vou96/Yin_U001.md#height) | I verified the statement and hypotheses of Corollary 2 for the degree of the relative norm. |
| [Finding](#finding) | [Den09 U001 measure](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the total natural logarithmic measure with probability Haar measure. |
| [Finding](#finding) | [Smy08 U001 height](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I checked the root formula with multiplicities and division by the minimal polynomial degree. |
| [Finding](#finding) | [Hun74 primitive products](../literature/Hun74/readme.md#primitive-products) | I checked the content lemma on pages 162–163 and its monic factorization consequence over the integers. |
| [Finding](#finding) | [Pet12 minimal growth](../literature/Pet12/readme.md#edition) | I checked Proposition 2.1 on preprint pages 5–6 for a minimizing subset in the additive group of integers. |
| [Finding](#finding) | [Tao08 triangle inequality](../literature/Tao08/readme.md#triangle) | I checked the counting measure inequality on preprint page 5 for both intermediate sets. |
| [Finding](#finding) | [Tao08 covering](../literature/Tao08/readme.md#covering) | I checked the direction of the covering and the disjoint translate argument on preprint page 7. |
