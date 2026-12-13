---
author: Yin
---

# Independent whole-proof review of the local denominator tests in C0917 v149

## Finding

At 2026-12-13T11:58 UTC I reviewed the entire [fixed candidate](../../claims/Yin_C_G0917_v149.md#data), lines 5–239, for Yin as a separate reviewing agent.
Its SHA-256 was `F5C165F0895947501819FAED0FE048E521E6CC4CB57EDDBE0B504E4DF84C6A5D`.
I took no part in development or repair and received no proposer discussion.
I checked the statements, proofs and required dependency premises before consulting prior project findings.

**Verdict**

I support (1)–(2) as stated and the entire example, including (3)–(6), with \(A\) a positive modulus.
This is the reading of line 99 in which \(A\) and \(B\) are polygon lengths.
The only qualification concerns the domain of \(A\).
If congruence is defined by divisibility for signed moduli, evenness and the stated divisibilities alone do not suffice.
For \(H=2,\ A=-2,\ m=3\), one has \(A\mid m-1\) and \(B=8\), but (3) contains \(-z^{-2}\) and \(-z^8\).
I reject a reading that admits such parameters.
Any selection of the family must retain \(A>0\).
No further proof gap was found at that scope.
This finding makes no adoption or Task decision.

### Local tests and normalization

Reciprocity with constant term one preserves the root multiset under inversion, and \(\prod_i\beta_i=1\).
Thus \(F_b\) is both the reversal of the full monic powered polynomial and that polynomial itself.
This accounts for the orientation of the coefficient maps even with collisions.
The raw series in [v146](../../claims/Yin_C_G0917_v146.md#forms) is indeed \(Q/P=F_j/F_k\) for the indicated pair and \(U=1\).
Its divided Hankel matrix uses positive indices starting at one.
The local proof uses neither the simplicity and coprimality hypotheses nor the conclusions about orders.

A negative root valuation would make the leading term uniquely minimal in a monic integral equation.
Conversely all elementary symmetric sums are integral if all roots are.
Inversion therefore gives \(u\ge0\), equivalence of \(u=0\) with local integrality, and \(1\le s\le m\) when \(u>0\).
At \(u=0\) the inverse of \(F_k\) is integral by its unit constant term, so all coefficients and determinants are integral.
The reciprocal example in [C910 v7](../../claims/Yin_C_G0910_v7.md#cutoff) shows how the multiplicity delays detection by traces.
For the roots of \(X^r-\ell^{-1}\) and their inverses, the trace at \(hr\) for \(h\ge1\) is \(r(\ell^{-h}+\ell^h)\) with valuation \(v_\ell(r)-h\), while other positive indices give zero.

For \(u>0\) each degree-\(n\) numerator product has valuation at least \(-jnu\).
At \(s\) exactly one subset of labels gives equality, including when several labels carry the same root.
Above \(s\) the inequality is strict, including zero coefficients beyond the degree.
The degree-\(l\) coefficient of \(U/F_k\) has valuation at least \(-klu\) by geometric expansion.
Every \(l>0\) in the convolution raises the lower bound by \((j-k)lu>0\), and the \(l=0\) term has multiplier one.
Thus \(v_\ell(a_s)=-jsu\) and all the strict and weak bounds in (1) hold.

The index sum for a permutation \(\sigma\) is \(2\sum_{i=0}^{r-1} i+r=r^2\).
At size \(s\), keeping every index at most \(s\) forces every index to equal \(s\), hence \(\sigma(i)=s-1-i\).
Only this term, \((-1)^{s(s-1)/2}a_s^s\), has valuation \(-js^2u\).
All sizes have lower bound \(-jr^2u\).
This gives both maxima in (2), with the outer zero covering \(u=0\) and zero entries contributing \(-\infty\) to the inner maxima.
The largest entry index at size \(m\) is \(2m-1\).
The constant-one inverse recursion \(b_n=-\sum_{h=1}^n a_h b_{n-h}\), \(b_0=1\), works in both directions for prefix integrality.
The unique-subset proof uses the larger power in the numerator.
For a common integral \(U\), the series coefficients and minors are rational, so these equivalences identify the exact set of denominator primes.

Division subtracts \(v_\ell(q)\) per entry and \(r v_\ell(q)\) per determinant, including the claimed loss at \(s\).
Multiplication back always preserves integrality.
For the forward implication with \(j=q=p^a\), I checked [C911 (3)](../../claims/Yin_C_G0911_v1.md#digits) at its exponent \(p^{a-1}\), including [C904 v244](../../claims/Yin_C_G0904_v244.md#digits).
The universal coefficient map for powering by \(p\) has components \(c_i^p+pH_i(c)\) with integral \(H_i\), by symmetry and reduction in the formal roots, also at two.
It fixes \(\mathbb Z_p\) vectors modulo \(p\).
A change by \(p^h\) for \(h\ge1\) changes each component by a multiple of \(p^{h+1}\) by binomial expansion.
The first digit and \(a-1\) iterations give \(F_j\equiv F_k\bmod j\) without separability.
Approximation modulo \(p^a\) is equally valid for these integral maps.
Since \(F_k(0)=1\), the stated congruence on \(U\) gives divisibility by \(j\) at every positive index, and at \(\ell\ne p\) the divisor is a unit.
An arbitrary multiplier need not work after division, as \(P=(1-z)^2,\ U=1+z,\ j=q=2,\ k=1\) gives \(a_1=1\).

### The rational family and all powers

For \(A>0\), \(A<m<B\), so the central coefficient is exactly \(-1/\ell\) and the other four terms give both monicity and reciprocity.
The congruence forces \(m\) odd, \(m\ge3\), and \(\gcd(A,B)=\gcd(A,2m)=2\).
The seed has \(2m-4\) simple circle roots away from its double roots at \(\pm1\).
The real function on the circle has the displayed factor \(-4\) from the two sine factors.
Disjoint intervals of strict sign change persist around the simple zeros for small positive \(\delta\).
At \(\pi+t\) the sign is \(-(-1)^m=1\), giving \(ABt^2+O_{A,m}(t^4)-\delta\) and one further zero on each side.
On the positive axis the two hyperbolic sines give the factor \(4\) and a strictly increasing product from zero to infinity for \(g>0\).
Its unique solution tends to zero at fixed lengths.
The inverse root completes the count of \(2m\) distinct roots, proving simplicity and excluding any other off-circle root.
At \(1,-1\) the values are \(-\delta,\delta\).

At valuation zero only the middle term has negative valuation.
At a positive valuation \(v\), only \(mv-1=0\) permits cancellation of the constant term.
Inversion gives exactly \(m\) labels of each valuation \(\pm1/m\).
In a nonzero rational annihilating polynomial at least two terms attain the minimum valuation.
Their exponents differ by a nonzero multiple of \(m\) because their coefficient valuations are integers.
Thus a proper factorization over \(\mathbb Q\) would consist of two degree-\(m\) irreducibles.
Each contains a circle root and its conjugate inverse, so it shares a root with its reciprocal and is reciprocal up to a scalar.
An inversion-stable set of odd size requires \(1\) or \(-1\), both excluded.
Irreducibility and separability now give transitivity on the roots.
For each positive power the action bijects any two fibers over attained values.
The unique exterior root has a singleton fiber by modulus, so the powered conjugates are all distinct and the degree remains \(2m\).
This checks the fiber argument cited from [v118](../../claims/Yin_C_G0917_v118.md#perturbation).

### First discrepancy and linked correction

Reciprocity gives \(P(t)=\prod_i(1-\beta_i t)\), hence the product of rotations is \(F_b(t^b)\) with no scalar or sign.
For \(1\le b\le H\), \(b\mid A\) and \(\gcd(b,m)=1\), so \(\omega=\zeta^m\) runs through the full polygon and \(\zeta^B=\omega^2\).
Factoring \(1-t^A\) from each rotation gives (5).
The two linear factors with sum of bases \(\lambda\) and product \(-\gamma\) yield \((1-u_1^b)(1-u_2^b)\).
In the formal logarithm the only contribution to \(\lambda^{b-2h}\gamma^h z^b\) uses \(b-h\) factors, \(h\) quadratic.
Multiplying by \(b\) gives \(b\binom{b-h}{h}/(b-h)\).

Subtracting the seed removes all terms independent of \(\lambda\), including the even endpoint.
The remaining summands have a minus sign, factor \(\delta^{b-2h}(1-t^A)^{2h}\) and initial exponent
\[
 m(b-2h)+Bh=bm-Ah.
\]
These exponents are multiples of \(b\) and decrease strictly with \(h\).
Reading the first exponent in \(t^b\) therefore gives \(n_b=m-(A/b)\lfloor(b-1)/2\rfloor\).
At \(b=2r+1\) the last surviving \(h=r\) has multiplier \(b\).
At \(b=2r\) it is \(h=r-1\) with multiplier \(2r\binom{r+1}{2}/(r+1)=r^2\).
This verifies (6) even at \(b=1,2\).

In the quotient difference the numerator is
\((F_j-F_j^0)F_k^0-F_j^0(F_k-F_k^0)\) and the denominator has constant term one.
For odd \(j\) the index is \(m-A/2+A/(2j)\), strictly earlier than at \(k\), including \(k=1\).
For \(j=2^a\ge4\) it is \(m-A/2+A/j\), earlier than at the even \(k\).
At \(j=2\) both indices equal \(m\), giving \(\delta-\delta^2=(\ell-1)/\ell^2\).
The respective leading valuations are \(-1,-2,-2\) since \(\ell>H\).
Adding the integral seed quotient preserves these valuations and integrality at every earlier index.

Powering a polygon of length \(N\) gives \(\gcd(b,N)\) copies of the polygon of length \(N/\gcd(b,N)\).
For \(B\) this multiplicity is \(\gcd(b,2)\).
It agrees at \(j,k\) except at \(j=2\), where the extra quotient is \((1-z^B)/(1-z^{B/2})^2\).
Thus the seed inverse quotient is exactly \(D(z^p)^k/D(z)^j\), with both factors of \(D\) required at two.
Each \(1-z^N\) is a constant-one cyclotomic product in the sign convention of [v111 (3)](../../claims/Yin_C_G0917_v111.md#statement).
Taking its pair \((1,D)\) gives precisely this multiplier, separately for each \(j\).
The limiting theorem of v111 for integral minimal polynomials is never applied to \(P\).
The multiplier is integral and congruent to one modulo \(j\) by the full-list congruence on \(P_0\).
It takes the integral seed quotient to one and leaves the first discrepancy unchanged.
This proves the claimed vanishing through \(n_j-1\).
Taking \(A\) a positive common multiple, \(m=1+tA\) with \(t\to\infty\), and then \(\ell\) sufficiently large at each stage works simultaneously for the finite power range.
All \(n_j>m-A/2\), and \((m-A/2)/(2m)=1/2-A/(4m)\to1/2\).

### Sharpness and the index defect

At \(j=2\) the raw coefficient test first fails at \(m\).
After correction all smaller leading matrices have zero first column, and the size-\(m\) determinant is \((-1)^{m(m-1)/2}(\delta-\delta^2)^m\), of valuation \(-2m\) as in (1).
The multiplier matters.
For \(A=2,\ H=2,\ m=3\) the seed quotient is \((1-z)^2/(1+z^2)\).
The raw \(\Delta_2=-2(2+\delta-\delta^2)\) already has valuation \(-2\) at odd \(\ell\).
Thus the signature-preserving example warrants sharpness in size with the specified correction.
These examples attain the cutoff in unbounded odd half-degrees and make no claim of separate optimality at every even \(m\).

In the uncorrected comparison the quadratic in \(z^m\) has two distinct conjugate roots of modulus one since \(0<\delta<2\).
For \(m>1\), taking the \(m\)-th powers leaves only these two values.
For odd \(m\) the rotation product is \((1+z^{2m})^2-\delta^2 z^{2m}\).
In the squared variable the quotient first changes at \(m\) by \(2-\delta-\delta^2=(2\ell^2-\ell-1)/\ell^2\), again of valuation \(-2\).
The same zero column and reversal arguments verify all its determinant claims.

Returning to (3), \(P_0\) is even and \(m\) odd.
At each root \(x\), \(P(-x)=2\delta x^m\), hence differentiation gives \(F_2'(x^2)=\delta x^{m-1}P'(x)\).
The squares are distinct and \(\prod x=1\).
Taking the products of derivatives cancels the equal discriminant signs and gives \(\delta^{2m}=\ell^{-2m}\).
For an integral generator of full powered degree the power-coordinate matrix in [C231 (3)](../../claims/Yin_C_G0231_v1.md#powered-order-index) is integral by monic reduction.
Evaluation at the conjugates gives the Vandermonde quotient as its determinant, whose absolute value is the positive lattice index.
Here its absolute value would be \(\ell^{-m}\).
The rational generator has a nonintegral monic minimal polynomial, so no such order interpretation applies.

At fixed \(A,m\) the limiting seed and its square power share \(1\), so the mixed resultant tends to zero by polynomial continuity.
The seed also has repeated roots.
The simultaneous bounds of v118 (3) are unavailable in this limit.
The degree-based prefix does not prescribe the [v131](../../claims/Yin_C_G0917_v131.md#prefix) unmodified prefix at order \(\lfloor\kappa\log^2(1/g)/g\rfloor\), which diverges even with \(m\) fixed here.
Only \(e^g\) contributes to the monic total logarithmic measure.
The central coefficient of \(\ell P\) is \(-1\), so this integer polynomial is primitive and its measure is \(\log\ell+g\).
Even for \(P=z^2-Tz+1\) with integral \(T\ge3\), \(U=1,\ j=2,\ k=1\), all local tests pass while \(\Delta_1=T+2-T^2\) is unbounded in magnitude.
The tests alone give no uniform archimedean upper bound and leave the [unrestricted contract](../../tasks/Yin_T_G0002_v1.md#contract) open.

### Source completeness and review limits

I found adequate support at the scopes used.
I checked the following passages and their hypotheses, without a recursive audit of the external proofs.

* In the retained Kea Books 2022 edition of Milne's *Fields and Galois Theory*, [Theorem 5.36 and Remark 5.37(b), pp. 100–101](../../literature/pdf/Mil22.pdf#page=110) give integral symmetric representation and uniqueness over the residue field, as needed for the universal maps.
  [Proposition 4.5, pp. 59–60](../../literature/pdf/Mil22.pdf#page=69) applies after separability and irreducibility over \(\mathbb Q\).
  [Propositions 4.35–4.36, pp. 72–73](../../literature/pdf/Mil22.pdf#page=82) agree with the resultant product and monic derivative normalization.
* [Bell, 12 April 2017, Lemma 1, p. 3](../../literature/pdf/Bel17--author-2017.pdf#page=3) gives the divisor factorization for \(N\ge1\), replacing \(z-1\) by \(1-z\) to normalize the constant.
  For attribution, the quadratic logarithm is the homogeneous form of [NIST DLMF 1.2.8, (18.12.9)](../literature/Nat26/Yin_U002.md#retained-original-check).
  Setting \(\lambda=2rx,\ \gamma=-r^2\) gives the generating identity at \(x\in[-1,1]\), \(|rz|<1\).
  The formal binomial calculation above establishes the coefficients directly, without invoking an analytic expansion outside that domain.
* [Den09 v1, §1, pp. 1–2](../literature/Den09/Yin_U001.md#mahler-measure) fixes Haar probability and the total logarithm.
  [Hay59, Part I, §1.2, (1.2), p. 4](../literature/Hay59/Yin_U001.md#hay59-u001) applies at radius one since the center values are nonzero.
  The sole interior zero \(e^{-g}\) contributes \(g\) and boundary zeros contribute zero.
  The normalized-height sentence in Den09 is unused.

After forming my findings I compared the digit arguments with [R1126](Yin_R_G1126_v1.md#finding) and [R562 v1967](Yin_R_G0562_v1967.md#finding).
I also compared the relevant portions of [R1244](Yin_R_G1244_v1.md#finding), [R1693](Yin_R_G1693_v1.md#finding), [R1707](Yin_R_G1707_v1.md#finding), [R1729](Yin_R_G1729_v1.md#finding) and the [C231 self-review](Yin_R_G0515_v1.md#current-arithmetic-norm-finding).
No prior verdict was extended to this candidate.
The argument above supplies the checks independently of any finite trials.
This is a mathematical review at the fixed version, with no proof-assistant verification, priority claim or completion review.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [v149 local data](../../claims/Yin_C_G0917_v149.md#data) | Preamble, monicity, reciprocity, multiplicities, orientation and local field. |
| [Finding](#finding) | [v149 definitions](../../claims/Yin_C_G0917_v149.md#determinants) | Full lists, arbitrary integral multiplier, coefficient indexing and leading minors. |
| [Finding](#finding) | [v149 statement](../../claims/Yin_C_G0917_v149.md#statement) | All of (1)–(2), both tests, inverse prefix, global primes, division and prime-power conditions. |
| [Finding](#finding) | [v149 noncancellation](../../claims/Yin_C_G0917_v149.md#unique) | Local equivalence, bounds, unique witnesses, scaling and both directions after division. |
| [Finding](#finding) | [v149 family](../../claims/Yin_C_G0917_v149.md#family) | (3)–(4) with positive A only, quantifiers, signature, degree, denominator, simultaneous prefixes and sharpness. |
| [Finding](#finding) | [v149 roots](../../claims/Yin_C_G0917_v149.md#signature) | Sign changes, count, local slopes, exclusion of a proper factor and every power fiber. |
| [Finding](#finding) | [v149 discrepancy](../../claims/Yin_C_G0917_v149.md#prefix) | (5)–(6), exact constants, seed subtraction and the tie at two. |
| [Finding](#finding) | [v149 correction](../../claims/Yin_C_G0917_v149.md#correction) | Polygon multiplicities, both substitutions, congruence, smaller minors and the uncorrected circle comparison. |
| [Finding](#finding) | [v149 discriminants](../../claims/Yin_C_G0917_v149.md#index) | Derivative products, integral index obstruction, mixed resultant, depth and primitive normalization. |
| [Finding](#finding) | [C911 v1](../../claims/Yin_C_G0911_v1.md#digits) | (3) for the full power lists at exponent k, with local extension and repeated seed roots. |
| [Finding](#finding) | [C904 v244](../../claims/Yin_C_G0904_v244.md#digits) | Coefficient contraction and its iteration only. |
| [Finding](#finding) | [C910 v7 local criterion](../../claims/Yin_C_G0910_v7.md#local) | Monic criterion, proved again locally. |
| [Finding](#finding) | [C910 v7 trace comparison](../../claims/Yin_C_G0910_v7.md#cutoff) | Loss from multiplicity in the reciprocal binomial example. |
| [Finding](#finding) | [C917 v111](../../claims/Yin_C_G0917_v111.md#statement) | Full power convention and permitted linked pair in (3) only. |
| [Finding](#finding) | [C917 v146](../../claims/Yin_C_G0917_v146.md#forms) | Conditional identification of the raw coefficients and divided entries only. |
| [Finding](#finding) | [C917 v118 power fibers](../../claims/Yin_C_G0917_v118.md#perturbation) | Equal fibers under transitivity and singleton exterior fiber. |
| [Finding](#finding) | [C917 v118 comparison](../../claims/Yin_C_G0917_v118.md#statement) | Distinction from the simultaneous strict inequalities in (3). |
| [Finding](#finding) | [C917 v131 comparison](../../claims/Yin_C_G0917_v131.md#prefix) | Depth scale and unmodified vanishing requirement only. |
| [Finding](#finding) | [C231 v1](../../claims/Yin_C_G0231_v1.md#powered-order-index) | Full powered degree and integral order hypotheses in (1)–(3). |
| [Finding](#finding) | [Den09](../literature/Den09/Yin_U001.md#mahler-measure) | Total logarithmic measure including the leading scalar. |
| [Finding](#finding) | [Hay59](../literature/Hay59/Yin_U001.md#hay59-u001) | Centered Jensen formula with boundary zeros. |
| [Finding](#finding) | [Bell](../literature/Bel17/Yin_U001.md#bel17-u001) | Positive polygon lengths and cyclotomic factorization. |
| [Finding](#finding) | [NIST](../literature/Nat26/Yin_U002.md#retained-original-check) | Logarithmic generating identity for attribution alone. |
| [Finding](#finding) | [Milne on symmetry](../../literature/pdf/Mil22.pdf#page=110) | Theorem 5.36 and Remark 5.37(b) over the integers and prime fields. |
| [Finding](#finding) | [Milne on transitivity](../../literature/pdf/Mil22.pdf#page=69) | Proposition 4.5 for the irreducible separable polynomial. |
| [Finding](#finding) | [Milne on discriminants](../../literature/pdf/Mil22.pdf#page=82) | Propositions 4.35–4.36 for the two monic polynomials. |
