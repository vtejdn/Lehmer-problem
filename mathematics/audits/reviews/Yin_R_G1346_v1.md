---
author: Yin
---

# Review of bounded paired rates and short prediction for Salem minima approaching two

<a id="finding"></a>
## The negative completion, its full powers and the degree of a bounded predictor

On 11 December 2026 at 01:53 UTC an independent agent for Yin inspected the three sections of the candidate for G0147 v93 and the cited mathematical inputs.
The reviewer took no part in developing the result and received the candidate and its dependencies without development discussions or earlier findings about it.
At 01:54 UTC the reviewer verified the final restrictions to fixed \(a\) and \(q\to\infty\) in the two consequences about energy divergence and necessary degree.

### The Salem minimal polynomial

Direct multiplication gives all three identities in (1), with the reversal of \(f_m\) taken at degree \(m\).
The numerator in the first identity has degree \(d+m\) and is anti-reciprocal, giving a reciprocal quotient after division by \(X^m-1\).
The quotient is monic of degree \(d\) and has constant one.
For \(0<s<1\), the comparison on the circle is strict because the multinacci seed has no circle zero and \(|X^df_m|=|f_m^*|\) there.
The \(d\) zero roots and the \(m-1\) interior seed roots give the stated count for the perturbed numerator.
Persistence of each strict exterior root in sufficiently small exterior disks gives the upper count one at \(s=1\), including multiplicities.
The quotient changes sign from \(q+2-d<0\) at one to a positive value at two, so it has one positive exterior root, necessarily simple.
For any fixed \(1<x<2\), the scaled intermediate terms of \(F(x)/x^d\) are bounded by \(x^{-m}/(1-x^{-m})\), and the remaining geometric correction is \(O_x(x^{-d})\).
This puts the limiting root at two from below uniformly in the allowed \(q\).

On the unit circle the equation \(y^{q+1}+y=2\) forces \(y=1\), where \(D_q\) takes the positive value \(q+2\).
Thus the denominator in \(x=N_q(y)/D_q(y)\) cannot vanish for a torsion root.
Since \(y=x^m\), the two cyclotomic fields agree.
For \(t\mid s\), equality of their totients forbids either an increase in the exponent of a prime already dividing \(t\) or a new odd prime, leaving only \(s=t\) and \(s=2t\) with \(t\) odd.
In the former case \(t\) is also odd because \(m\) is even and there is no loss of order.
In the second case the exponent \(t+2\) is coprime to \(2t\), sends \(y\) to \(y^2\) and sends \(x\) to \(-x^2\).
Clearing either conjugate equation gives degree at most \(4q\), and \(1/2\ne\pm(1/2)^2\) at zero prevents an identically zero equation.
The elementary product estimate for \(\varphi(t)\) then gives \(s\le64q^2\).
Consequently the imposed divisibility forces \(y=1\), hence \(x=1\), although \(F(1)\ne0\).
The reciprocal off-circle pair must lie in one factor, because every monic irreducible factor has unit constant, and the remaining roots all have modulus one.
Kronecker's theorem and torsion exclusion give the stated Salem minimum.
Its uniquely dominant root makes the conjugate fiber over every positive power of that root a singleton, proving preservation of the field and of the degree.

### Joint rates, angles and the exponent window

The six numerator coefficients in (1) have absolute sum eight, and each removed binomial has positive logarithmic mean part at most \(\log2\) and full logarithmic mean zero.
The quotient thus satisfies \(\int\log^+|F|\le\log8+2\log2=\log32\), including the integrable singularities of the separate factors.
Taking the positive part of the sum of logs over the complete fibers and averaging over Haar measure gives \(\int\log^+|F_r|\le r\log32\).
The maximum of the two positive parts is bounded by their sum, yielding the asserted rate upper bound.
The arithmetic-geometric mean inequality gives \(L_a\ge(m(F_a)+m(F_{2a}))/2\ge0\).

The sector estimate applies to the numerator with its actual degree \(d+m+1\), nonzero constant and at most six terms, counting all roots with multiplicity.
Using the complementary arc gives the lower discrepancy bound as well.
The two removed root grids have degrees \(m\) and one, each with half-open arc discrepancy at most one.
Their exact subtraction gives \(O(1)\) discrepancy around mean density \(d\).
The preimages of an arc under the two respective power maps consist of \(a\) and \(2a\) arcs whose lengths in each list sum to the original length, so the signed difference is \(O(a)\).
The oscillation of its step primitive is therefore \(O(a)\), and subtracting its mean bounds the supremum norm and every fixed ordinary moment for fixed \(a\).
For \(m(F)>1/2\), the window forces \(a<2v\), whereas \(A_Q\le1/[2(1+Wv)]\) follows from the exact squarefree coefficient in the optimized certificate.
The part of \(a\) supported on \(Q\) is at most \(a\), so the product is below one uniformly in \(Q\) for \(W\ge1\).
This proves that the maximum with one in that certificate is exactly one and that every exponent in the window has bounded joint rate and angular discrepancy.

### Prediction with complex constant-one multipliers

For \(r\mid m\) and \(w^r=z\), the common value of \(w^m\) is \(z^{m/r}\).
The sign in the product giving \(F_r(z)\) is \((-1)^{(r-1)d}=1\), while the signs from \(\prod(w-1)\) and from \(\prod(wD_q-N_q)\) cancel.
This yields (3) as a polynomial identity.
For \(r=a\), blocks in \((1-z)F_aV\) can involve powers from \(jm/a\) through \(jm/a+N+1\), disjoint even at the stated upper endpoint \(N=m/a-2\).
Their first coefficients \(n_j\) are unchanged for every complex predictor with constant one.
Parseval, the circle bound two for \(|1-z|\), and Cauchy–Schwarz over exactly \(aq+1\) positions give (2).

With \(2a\mid m\), the same bound for \(r=2a\) gives an energy lower bound of order \(q^{4a-1}\) through \(N=m/(2a)-2\).
For every \(N\ge1\), choosing \(V=1-z\) costs at most \(O_r(q^{r-1/2})\) in each component's coefficient norm, since \(\ell(N_q)=\ell(D_q)=q+2\) and their squared coefficient norms are \(q+4\).
Squaring and summing for \(r=a,2a\) gives the upper bound in (4).
At degree zero, \((N_q-D_q)/(1-y)=-(1+\cdots+y^{q-1})\), so every term in \(T\) has the same sign.
Its coefficient length is exactly \(qr(q+2)^{r-1}\) and its degree is at most \(qr-1\).
Cauchy–Schwarz gives the lower squared-norm order \(q^{2r-1}\), and convolution with the geometric sum gives the same upper order.
Of the \(h=m/r\) residue classes, exactly \(h-1\) contribute \(\|T\|_2^2\) each and the remaining one contributes \(\|D+T\|_2^2\).
This proves the exact degree-zero identity and both estimates in (4), with constants depending only on \(a\).
As a separate coefficient check, at \(q=2,m=12,a=1\) the algebraic product and its full square give \(E_0=368\) and \(E_1=2839/23\) by the two-by-two Gram matrix.
This numerical check concerns the polynomial identities, which apply without the large divisibility condition used for irreducibility.

The explicit long predictor has constant one and degree \(1+3ah=1+3m/2\) with \(h=m/(2a)\).
At \(r=a\) the factor \((1-z^{2h})^a\) clears \(a\) geometric sums and the remaining factor has supremum norm at most \(2^a\).
At \(r=2a\), the identity \((1-z^{2h})^a=(1-z^h)^a(1+z^h)^a\) supplies all \(2a\) clearing factors.
The two cleared base polynomials have coefficient lengths four, giving exactly the two upper bounds in the candidate.
For fixed \(a\), degree one reduces the energy by a factor comparable to \(m\), and divergence of the residual energy follows when \(q\to\infty\).
The order-\(m\) lower bound on a degree giving bounded energy applies in this diverging-\(q\) regime.
At fixed \(q,a\), (4) bounds \(E_1(a)\) independently of \(m\).

For each increasing \(q\) there are arbitrarily large admissible multiples \(m\), and \(b(d)\to\infty\) suffices even without monotonicity of \(b\).
The conditions \(b(qm)>2q^2\) and \(m\ge4q\) imply \(d/b(d)<m/(2q)\le m/a-2\) for \(1\le a\le q\), and each such \(2a\) divides \(m\).
All nonempty windows under discussion eventually use a fixed finite set of possible exponents, so their lower bounds diverge uniformly there.
The specific window \((1/2,1)\) eventually contains the single exponent one.
Finally \(F_a,F_{2a}\) are coprime reciprocal minima of the same degree and unit constant, since their positive measures differ.
Their nonzero integer resultant allows the linear-section bound of v84 at each fixed positive degree ratio.
The sublinear obstruction here concerns the actual Haar-space minimum over all complex constant-one predictors and boundedness of its absolute energy.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Negative completion](../../claims/Yin_C_G0147_v93.md#family) | Three identities, root count, uniform limit, torsion denominator, order restriction, Salem irreducibility and preservation of all power degrees. |
| [Finding](#finding) | [Paired powers and windows](../../claims/Yin_C_G0147_v93.md#powers) | Haar bounds, two-sided arc discrepancy, centered moments, finite exponent windows and the optimized arithmetic certificate. |
| [Finding](#finding) | [Prediction](../../claims/Yin_C_G0147_v93.md#prediction) | Full-fiber identity, complex predictors, disjoint blocks, two-sided energy estimates, bounded predictor degree, growing-parameter conditions and all prescribed sublinear budgets. |
| [Finding](#finding) | [Multinacci roots](../../claims/Yin_C_G0021_v1.md#multinacci-local-roots-irreducibility-and-measure) | Unique simple exterior root and absence of circle roots at every seed degree used. |
| [Finding](#finding) | [Fixed Pisot completion](../../claims/Yin_C_G0147_v26.md#seed) | Boundary comparison for the chosen sign and the elementary method of bounding cyclotomic orders. |
| [Finding](#finding) | [Kronecker's theorem](../literature/Smy08/Yin_U001.md#smy08-u001) | Monic integral unit factors with only unit-circle roots are cyclotomic. |
| [Finding](#finding) | [Sparse complete parent](../../claims/Yin_C_G0147_v33.md#sparse) | Factoring out the complete cyclotomic part and controlling positive Haar logarithms. |
| [Finding](#finding) | [Full power product](../../claims/Yin_C_G0917_v7.md#transfer) | Sum of circle logarithms over full power fibers and invariance of Haar measure. |
| [Finding](#finding) | [Sector estimate](../../claims/Yin_C_G0879_v1.md#angular-count) | Degree main term, uniform error depending on the number of terms, multiplicities and boundary convention. |
| [Finding](#finding) | [Centered angular primitive](../../claims/Yin_C_G0147_v47.md#centered) | Signed jump measure, centering by the Haar mean and bounds from arc oscillation. |
| [Finding](#finding) | [Optimized valuation certificate](../../claims/Yin_C_G0147_v92.md#optimum) | Exact squarefree coefficient, prime-supported part and the maximum with one. |
| [Finding](#finding) | [Linear prediction](../../claims/Yin_C_G0147_v84.md#section) | Bounded absolute energy for bounded joint rate at every fixed positive degree ratio under the integral resultant hypothesis. |
| [Finding](#finding) | [Relative predictor error](../../claims/Yin_C_G0147_v84.md#salem) | Scope of the earlier obstruction to relative convergence. |
| [Finding](#finding) | [Negacyclic test](../../claims/Yin_C_G0147_v57.md#necessity) | Finite-orbit and radical-lift scope of the earlier sublinear example. |
| [Finding](#finding) | [Positive completion](../../claims/Yin_C_G0147_v64.md#salem) | Opposite sign and different cyclotomic division in the earlier family. |
| [Finding](#finding) | [Cyclic coefficient blocks](../../claims/Yin_C_G0147_v64.md#blocks) | Integer multiplier, reduced finite-grid setting of the earlier coefficient comparison. |
