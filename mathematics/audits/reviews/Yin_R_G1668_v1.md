---
author: Yin
---

# Independent whole-proof review of denominator detection in reciprocal degree \(2g\)

<a id="finding"></a>
## Whole-proof finding

At 2026-12-13T05:55 UTC I found the full argument of [Yin_C_G0910_v16](../../claims/Yin_C_G0910_v16.md#statement) mathematically sound at its stated scope.
The reviewed candidate has SHA-256 `EFAC40E55829585AD436A370C9C97320833E9AB6637F95664D0638C818610CA9`.
The proof supports the exact rank threshold, both constructions and the conditional limitations on tests using the specified data.
This finding makes no adoption or Task decision.

I reviewed the proof for Yin as a separate agent with no role in its development and no proposer discussion.
I received the fixed candidate and requested checks, worked through the mathematics and the relevant input statements, and formed my findings before consulting the earlier project reviews linked below.
I checked the interfaces directly and used no earlier verdict to establish this proof.

### A fixed prime and an arbitrary monic integral center

Write \(s=d-\deg W\) for the \(k\) of the line argument, to distinguish it from the trace count.
For each prime, the least indices attaining the two minima for monic factors give equality in the coefficient bound at their sum.
Any other pair there has a smaller index in at least one factor, hence strictly greater total weight.
Since the index sum is fixed, this is strict also for the valuation, ruling out cancellation.
Thus the functions add even at ties.
At zero each function is nonpositive and its negative is the exponent in the least denominator.
This proves integrality of both factors away from \(q\).

At \(q\), write \(a=v_q(\operatorname{lc}W)\), possibly positive.
For \(j>a\) the term at \(s\) has valuation exactly \(a-j\) because \(q\nmid B\) and the center is integral.
For \(i>s\) the excess over its line is at least \((i-s)x-a>0\) on \(x>a+1\), while indices below \(s\) have minimum zero there.
Consequently \(j>a+s(a+1)\) puts the sole drop on this interval at \(x_0=(j-a)/s\), with size \(s\).
The progression \(j=a+1+hs\) for large integers \(h\) suffices.
Whenever \(\gcd(j-a,s)=1\), two active lines meeting at \(x_0\) have index difference divisible by \(s\).
Concavity precludes compensating drops, so exactly one of two nonconstant monic factors takes that entire drop.
For the other factor \(A\), the function \(g_{A,q}\) has no drop on that interval and is eventually zero, hence vanishes throughout it.
Its slopes lie in \([0,d]\), giving \(g_{A,q}(0)\ge-d(a+1)\) and denominator dividing \(q^{d(a+1)}\).

For fixed \(P,W,B,q\) the monic polynomials have bounded coefficients, hence bounded roots, so the elementary symmetric sums in any subset of at most \(d\) roots are bounded.
The denominator bound therefore leaves a finite set.
A common factor at two distinct parameters would divide their difference and hence both \(W\) and \(P\), contrary to coprimality.
This proves the asserted tail for every permitted residue class, including \(s=1\), constant primitive \(W\) with \(s=d\), and \(q=2\) when allowed.
There is no uniform bound here on the last exceptional \(j\).
The argument requires neither simplicity nor irreducibility of the center for this conclusion alone.

### Original degree, roots and measure

The \(g\) disjoint coefficient positions or pairs give a rational basis of \(\mathcal V_g\).
Even for a combined collection, the coordinate functionals span a subspace of its finite-dimensional dual.
Rank below \(g\) leaves a nonzero rational kernel vector for the linear part, and clearing denominators and content preserves that kernel.
The resulting \(W\) is coprime to the irreducible center and has a coefficient prime to \(q\).
Thus the least denominator is exactly \(q^j\), with both end coefficients unchanged and all prescribed congruences modulo divisors of \(B\) preserved in \(\mathbb Z[1/q]\).
The leading coefficient of \(q^jP_j\) is \(q^j\) and some coefficient is a \(q\)-unit, proving primitivity.
At rank \(g\) injectivity recovers the full polynomial and hence its denominator.

On small disjoint circles about simple roots the perturbation tends uniformly to zero while the center has a positive minimum modulus.
The zero count stays one in each disk.
Conjugation fixes the branch near each real root, and reciprocal conjugation sends a branch approaching a circle root to one approaching that same root.
Uniqueness therefore keeps the latter branch on the circle.
Separation preserves the other locations, including the sign of a nonzero real root.
Every fixed open neighborhood of the center eventually contains the perturbations.

For two nonzero roots of a rational degree-\(d\) polynomial the compositum has degree at most \(d^2\).
A torsion ratio thus has an integral monic minimum of bounded degree with coefficients bounded by the corresponding binomial coefficients.
Only finitely many ratios need exclusion.
The distinct power images of an irreducible orbit are exactly the conjugates of the power, so the hypotheses exclude all these collisions at the center.
Continuity excludes them simultaneously on a tail, and irreducibility then gives degree \(d\) for every positive power.

The root formula gives convergence of the monic measures, including at the circle.
The primitive integral measure is \(j\log q+m(P_j)\), with no division by the degree.
An open measure window persists, whereas exact measure is additional information.
For example, equality of monic measures in the Salem case would fix the unique positive exterior root and force the two monic irreducible polynomials to coincide.

### Exact rank and the integral coordinates

For \(P(z)=\prod_\alpha(1-\alpha z)\), reciprocity gives
\[
 -zP'(z)/P(z)=\sum_{n\ge1}T_n z^n,\qquad T_n=\sum_\alpha\alpha^n .
\]
Writing \(c_i=[z^i]P\) and multiplying by \(P\) gives \(T_n=-nc_n-\sum_{i=1}^{n-1}c_i T_{n-i}\) for \(1\le n\le g\).
In characteristic zero the two prefixes therefore determine one another up to saturation.
Reciprocity identifies the polynomial prefix with the corresponding coefficients just below the leading term.
Thus equality of the nonlinear prefix can be tested linearly, and \(k\ge g\) already suffices.

For \(k<g\) the trace substitution has a unit triangular matrix over \(\mathbb Z\) because \(z^g(z+z^{-1})^i\) has top term \(z^{g+i}\) with coefficient one, including \(i=0\).
The prefix kernel consists of \(z^gJ(z+z^{-1})\) with \(\deg J<g-k\), including zero.
The factor \(z^g\) is a unit at every selected point.
The trace difference factors as \((z-\zeta)(z-\zeta^{-1})/z\), with simple zeros except for double zeros at \(1,-1\).
Equality of derivatives of orders \(0,\ldots,m_n-1\) thus costs one condition per trace multiplicity, giving
\[
 \ell=\lceil m_1/2\rceil+\lceil m_2/2\rceil+
       \sum_{n\ge3}\varphi(n)m_n/2.
\]
Distinct inverse pairs have distinct traces and the entire weighted set is Galois invariant with integral elements.
Its monic polynomial \(V_0\) lies in \(\mathbb Z[t]\).
The rational kernel consists of multiples of \(V_0\) in the indicated degree range and has dimension \(\max(0,g-k-\ell)\).
The rank is therefore \(\min(g,k+\ell)\) as in (2), counting all rational coordinates.
This covers empty data, \(g=1\), equality at saturation and excess derivatives.
Below saturation the proposed \(W\) has extreme exponents \(g\pm\ell\) and leading coefficient one, also when \(V_0=1\).

The jets determine the joint remainder because equal jets are equivalent to divisibility of the trace difference polynomial by \(V_0\).
For \(\ell\le g\) the monic quotient of \(F\) has degree \(g-\ell\).
Each successive nonleading quotient coefficient uses only the corresponding prefix of \(F\), earlier quotient coefficients and integral coefficients of \(V_0\).
At full rank with \(k<g\) the prefix suffices, including quotient one for \(\ell=g\).
For \(\ell>g\) the remainder is \(F\).
Reconstruction and monic division give both directions of the stated integrality test in the joint coordinates.
Integrality of the individual power sums alone does not enter this inference.

### The two controls

For values without derivatives choose a common multiple \(D>k\) large enough for \(k+\ell<g+D\).
The \(2D\) roots of \(C_D\) are simple since the two primitive sixth roots are distinct and nonzero and \(z^D\) is unramified above them.
They are torsion, disjoint from \(P\), and all map to one under the \(6D\)-th power.
The factor has logarithmic measure zero, initial expansion \(1\bmod z^{k+1}\) and value one at each selected point.
Thus \(P_0\) retains the seed's positive measure, prefix and values.

Put \(G=g+D\).
The direction \(W_0\) in (3) has leading coefficient one at degree \(G+\ell\), and every root other than zero is a selected point where \(P_0\) is nonzero.
Also \(P_0(0)=1\).
The line proof applies with \(s=G-\ell\) and \(a=0\), and simplicity gives the same root and measure conclusions as before.
The rank calculation preserves the data regardless of reducibility.

At degree \(2G\) a recurring collision would give one fixed torsion ratio \(\xi\ne1\) for infinitely many parameters.
Each root \(x\) involved determines \(t=-P_0(x)/W_0(x)\), so there are infinitely many such \(x\), with \(W_0(x)W_0(\xi x)\ne0\) by coprimality.
The rational functions \(P_0/W_0\) at \(z\) and at \(\xi z\) would agree identically.
Multiplication by \(\xi\) would then preserve the zero set of \(P_0\) and carry any nontorsion root of \(P\) to another distinct nontorsion root of \(P\), contradicting the original power hypothesis.
This excludes collisions on the tail even though the center has them.
The common degree \(2G\) and congruences compare \(P_0\) with \(P_{0,j}\).
The seed has degree \(2g\), and the padding makes no derivative preservation claim.

### Measurements and the four strategies

The prefix guarantee covers expressions whose trace indices all lie in the prefix, including \(p^e n\) in a divided Frobenius difference.
The coefficient of degree \(i\le k\) in \(P(z^p)-P(z)^p\) uses only coefficients through \(i\), and evaluation is preserved when the values of \(P\) at both \(\zeta\) and \(\zeta^p\) are fixed.
Division by a common nonzero integer preserves the equalities.
For a positive power \(r\), the log coefficient at \(n\) of \(F_r\) is \(-T_{rn}/n\), so exponentiation preserves the prefix through \(\lfloor k/r\rfloor\).
Multiplying \(1-\alpha\xi\) over \(\xi^r=\zeta\) gives \(1-\alpha^r\zeta\), proving the value identity with no scalar or sign loss.
All required points must be included when checking the rank budget.

For an adaptive finite computation, fix the joint observations on the original path and apply (1) when their aggregate rank is below \(g\).
Equality of each preceding answer forces the same next query and termination for a rule using only those answers and common parameters.
Any subsequent function of these data is identical.
Small output dimension alone gives no such factorization.
For example, a norm of the coefficient vector is unbounded along every nonconstant rational line, and a trace beyond the prefix can use a new coefficient.

* [S12](../../strategies/Yin_S_G0012.md#calibration-gates) can use (1) to test detection of a denominator at the original degree and (3) to compare a reducible integral control with an irreducible rational one.
  Neither supplies two integral inputs of opposite reducibility at that common degree.
  Exact \(\mu\)-dependent choices need separate justification, and no ambient-degree scaling estimate follows.
* [S13](../../strategies/Yin_S_G0013.md#inputs-and-obstructions) needs an odd denominator in an actual entry for its dyadic distance argument.
  For integers \(b\ge0\), \(u\ge1\) and odd prime \(q\), an entry of reduced denominator \(q^u\) has distance at least \(1/(2^b q^u)\) from \(2^{-b}\mathbb Z\) by clearing both denominators.
  The input denominator forces no such entry in an unchanged trace tensor.
  A full companion multiplication tensor need not use only these data.
* In [S14](../../strategies/Yin_S_G0014.md#target-and-mechanism), identical rational entries in \(X_m,E_v,Y_v\) give identical norms also at every \(v\mid q\) over \(\mathbb Q(i)\).
  Even outside the chosen prime menu, a new pole or a change of the height sum cannot follow automatically from the input denominator for such probes.
  A construction using further coefficients or a separately chosen decomposition needs its own analysis.
* For [S15](../../strategies/Yin_S_G0015.md#target-and-mechanism), the same fixed matrices and tuples have the same reductions wherever defined for every subsequently chosen certificate prime.
  This leaves open probes with additional inputs, including Type IV data, and gives no bound on Witt variables or spectral functionals.

These are restrictions on what the observed data distinguish.
They assume an admissible center in the chosen window and do not produce integral centers of arbitrarily small positive measure or reproduce the additional estimates of [C910 v6](../../claims/Yin_C_G0910_v6.md#range) or [C916 v5](../../claims/Yin_C_G0916_v5.md#model).
Neither a uniform positive gap nor a sequence resolving the other alternative of [G0001](../../tasks/Yin_T_G0001_v1.md#contract) and [G0002](../../tasks/Yin_T_G0002_v1.md#contract) follows.

### Dependencies and source completeness

The degree bound in [C345 v421](../../claims/Yin_C_G0345_v421.md#norm) follows directly by adjoining the two roots successively.
No norm descent or larger claim from that version is needed.
[C910 v5](../../claims/Yin_C_G0910_v5.md#arithmetic) indeed chooses the trace constant after the other coefficients.
It serves only for comparison.
I checked [the earlier norm finding](Yin_R_G0562_v541.md#finding) and [the earlier approximation finding](Yin_R_G1237_v1.md#finding) at those interfaces only.
No tensor theorem is a premise.

I accept the [Den09 v1 root formula](../literature/Den09/Yin_U001.md#mahler-measure), Section 1, pp. 1–2, at the stated total normalization.
The following source locators supplement the candidate's attribution.
The disk comparison matches [Sha23, Corollary 7.44](../literature/Sha23/Yin_U001.md#rouche-disk) with holomorphic polynomial summands and strict boundary inequality.
Positivity at the integral seed follows from [Kronecker's criterion](../literature/MV226/Yin_U001.md#mv226-kronecker-algorithm), Section 3, since its constant is one and it has a nontorsion root.
The prefix calculation derives [Newton's identities](../literature/Mas12/readme.md#newton-identity-selected-attribution), Problem 7(a), locally up to the needed \(k\le g\).
For the valuation calculation I also inspected [Rumely's 2012 manuscript](../../literature/pdf/Rum13--arxiv-v1.pdf), Chapter 3, §11, printed pp. 94–95 (PDF 116–117), especially the polynomial correspondence before Proposition 3.36.
For the reversed polynomial the drop at \(x\) is the horizontal length at slope \(-x\), additive because root multisets combine.
This identifies the classical Newton polygon rule underlying the direct coefficient proof.
I found no unresolved mathematical input.
I used the recorded source inspections for the other references and did not re-audit the underlying external proofs or perform proof-assistant verification.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0910_v16.md#statement) | Full hypotheses, simultaneous conclusions of (1), rank threshold and scope of (2) and (3). |
| [Finding](#finding) | [Observations](../../claims/Yin_C_G0910_v16.md#observations) | Rational affine maps, combined rank, field coordinates and the common kernel. |
| [Finding](#finding) | [Line argument](../../claims/Yin_C_G0910_v16.md#irreducibility) | Arbitrary monic integral center, coprimality, fixed prime, slope and denominator bounds, finite exceptions. |
| [Finding](#finding) | [Power degrees](../../claims/Yin_C_G0910_v16.md#powers) | Kernel direction, signature, torsion exclusion, congruences, exact denominator and both measure normalizations. |
| [Finding](#finding) | [Rank](../../claims/Yin_C_G0910_v16.md#rank) | Prefix equivalence, all cyclotomic multiplicities, saturation, primitive direction and joint integrality test. |
| [Finding](#finding) | [Padding](../../claims/Yin_C_G0910_v16.md#padding) | Value-only controls, degree change, coprimality and all-power separation at a reducible center. |
| [Finding](#finding) | [Tests](../../claims/Yin_C_G0910_v16.md#filters) | Frobenius and powered data, adaptive and nonlinear use, local norms, reductions and limits for S12–15. |
| [Finding](#finding) | [Mahler convention](../literature/Den09/Yin_U001.md#mahler-measure) | One-variable root formula, circle zeros and leading scalar. |
| [Finding](#finding) | [Disk comparison](../literature/Sha23/Yin_U001.md#rouche-disk) | Strict boundary comparison at the simple roots of both centers. |
| [Finding](#finding) | [Kronecker criterion](../literature/MV226/Yin_U001.md#mv226-kronecker-algorithm) | Positive logarithmic measure for the integral nontorsion seed. |
| [Finding](#finding) | [Ratio degree](../../claims/Yin_C_G0345_v421.md#norm) | Compositum degree bound only. |
| [Finding](#finding) | [Earlier construction](../../claims/Yin_C_G0910_v5.md#arithmetic) | Comparison only with the freely chosen final trace coefficient. |
