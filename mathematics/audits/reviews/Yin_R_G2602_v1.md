---
author: Yin
---

# Distinct cyclotomic orders in a relation at a reciprocal unit

<a id="finding"></a>
## Independent review of C933 v222

At 2026-12-29T06:58 UTC I found the full [statement and argument of C933 v222](../../claims/Yin_C_G0933_v222.md#statement) supported, including the two restrictions on reductions and the stated comparison for signed monomials.
Sheng Yin is the human record author.
I worked as an isolated Codex reviewer outside proof development and repair.
I verified the supplied SHA-256 `7A08C74A8727C1451FEB50E51931BCA2221907672EC64A7388AAE35D98441DDD` before reading the candidate, which had no assessment appended.
I first read the fixed proof and relevant mathematical inputs and reported my initial findings before consulting dependency decisions, prior findings or source inspections.
I received no proposer discussion or author defense.
This review covers the intermediate result only.

### The orbit and its signed mean

Each root of \(P\) is an algebraic unit because \(P\) is monic and reciprocal.
Irreducibility and positive measure exclude every torsion root, so \(d\ge2\).
The scalar is rational, so all embeddings preserve (1).
Divisor inversion gives \(a_j=\sum_{n\in T,\ j\mid n}b_n\mu_{\rm Mob}(n/j)\), with \(\mu_{\rm Mob}\) the Möbius function.
At \(j=\max T\) only the top exponent contributes, so \(L>0\) even after all cancellations.
The sign change from \(X^j-1\) affects only the scalar.

Writing \(x=\log|\gamma|\), the original and inverse logarithms equal \(\log|1-v(\gamma)^j|\) plus \(j\max(x,0)\) and \(j\max(-x,0)\), respectively.
This verifies (3), including \(x=0\), with no dependence on \(u\).
The difference of squares \(|1-tw|^2-t|1-w|^2=(1-t)(1-t|w|^2)\) is nonnegative in the required disk.
Thus the sum over roots of the negative parts of \(\delta_j\) is at most \(j/2\).
By the nonzero integer resultant, the signed sum of \(\delta_j\) is at most \(\sum_\gamma f_j(\gamma)+j\mu\).
Adding twice the negative part gives the asserted absolute error.
The radial term costs another \(j\mu\) since \(\sum_\gamma |x|=2\mu\), proving (4) with \((2\mu+1)LW\) and a single signed sum of \(G\).

### Compact tests and recovery of all coefficients

For \(W\le d\), the distinct positive indices give \(|S|^2\le2W\).
At each fixed \(d\), \(r<1\) gives absolute convergence of the disk series and its derivative up to the boundary.
For its analytic coefficients \(c_n\) the real part has disk energy \(\pi\sum n|c_n|^2\).
Applying Cauchy–Schwarz to the divisors of \(n\) and putting \(n=jm\) leaves the weight \(j/m\) per divisor before the factor \(\tau(jm)\).
For \(0<\sigma<1\), the decreasing integral bound is
\[
 j^\sigma\sum_{m\ge1}m^{\sigma-1}e^{-2jm/d}
 \le j^\sigma\Gamma(\sigma)(d/(2j))^\sigma.
\]
This gives \(O_\sigma(L^2Wd^\sigma)\) uniformly over the coefficients.
Inversion doubles the disk energy when the exterior is included, and the absolute value contracts the gradient almost everywhere.
The derivative bound \(j/(e^{j/d}-1)\le d\) and continuity along segments give the global Lipschitz bound before cutoff.
Subtracting \(|c|\) bounds the supremum norm of the second test by \(O(L|S|\log(2d))\) for arbitrarily large or small nonzero scalars.
The cutoff preserves both means since all roots have modulus at most \(e^\mu\).
Its derivative adds a squared norm \(O_M(L^2W\log^2(2d))\), and the cross term is bounded by the two squared norms.

The two compact real tests therefore meet the accepted Lipschitz hypotheses of Pritsker's (4.16).
For simple zeros of this monic integral polynomial the discriminant term is nonpositive.
At radius \(d^{-4}\) the remaining radicand is at most \(2\mu/d+4\log(d)/d+4d^{-4}\), and the modulus costs \(O_M(L|S|d^{-3})\).
Taking a sufficiently small energy exponent absorbs the logarithms for every requested \(\sigma>0\) in (5).
The circle mean of \(G\) vanishes termwise.
Applying (5) twice to (4) then bounds \(\int |F|\,d\nu\) as claimed, since the constant cancels and \(W/d\le\sqrt{W/d}\).

At each positive \(k\le d\), taking the real part accounts for the factor \(1/2\) in the Fourier coefficient.
Thus \(\left|\sum_{j\mid k}j a_j\right|\le 2ek\int |F|\,d\nu\).
Divisor inversion and division by \(j\) cost at most \(\sum_{q\mid j}1/q\le1+\log d\), giving \(W\gg_{M,\sigma}d^{1-2\sigma}/(1+\log d)^2\) after cancellation of \(L\).
The case \(W>d\) already satisfies this lower bound.
Since \(n/\varphi(n)\le\tau(n)\), one \(n>d\) suffices for (2) by the divisor bound with exponent less than \(\min(1,\varepsilon)\).
Otherwise the sum of divisors of \(n\) is at most \(\varphi(n)\tau(n)^2\).
Bounding \(\tau(n)^2\ll_\sigma d^\sigma\) and choosing \(3\sigma<\varepsilon\) leaves room for the squared logarithm.
This establishes (2) uniformly in the finite support, the nonzero signed exponents, the monomial and the rational scalar.
Summing \(\varphi(n)\le n\) through \(\max T\) proves the stated lower bound for that order.

### Reduction at all primes

Pairwise coprimality leaves every order in \(BC\) on exactly one side.
An empty support would give \(\alpha^{2u}=1\) by reciprocity and then \(u=0\), \(\lambda=1\) and \(A=0\).
At a primitive \(n\)-th root \(\xi\), the term on the other side is nonzero and agrees with \(A(\xi)\) up to sign.
For \(m\ne n\), any unit class carrying one primitive \(n\)-th root to another lifts to a unit modulo \(mn\) by avoiding the additional primes of \(m\).
It permutes the primitive \(m\)-th roots.
The two geometric sums for the power and its inverse modulo the order preserve the valuation of \(1-\omega\) for each ratio \(\omega\ne1\).
Hence all the other factors have constant valuation as \(\xi\) varies at one fixed place, including the integer multipliers and monomials.
Dividing out the positive exponent \(e\) proves constancy for \(P(\xi)\).
An additional nontorsion factor of \(A\) would leave only a sum of valuations controlled.

Writing \(n=p^a s\), the \(p\)-part reduces to one and the \(s\)-th roots remain distinct by separability.
Every primitive \(s\)-th root is reached by combining its lift with a primitive \(p^a\)-th root, also when either part has order one.
The common valuation is nonnegative and its positivity detects vanishing.
This gives (6) even for repeated roots of \(\overline P\), since \(\overline{\Phi_s}\) is squarefree.
Any positive value forces \(p\) to divide the nonzero resultant by the product formula over the primitive roots.
At a prime of residue order \(n\), the residue characteristic is prime to \(n\), and \(\Phi_n(\alpha)\) vanishes modulo that prime.
No other active order can contribute if \(n\) is maximal under divisibility, since such a contribution would require \(n\mid m\).
The nonzero \(b_n\) then forces a nonzero valuation of \(\lambda\), proving the restriction on its numerator and denominator and the exclusion for either sign.

### Comparison and source scope

Suppose \(P\) divides a nonzero difference of two coprime products of cyclotomic polynomials and signed monomials.
The same empty-support argument excludes two bare monomials, and the multiplier at \(\alpha\) is a unit.
The lower bound forces \(N=\max T\to\infty\) with \(d\), and for each fixed \(\kappa>0\) the largest-index argument of v3 excludes \(N\ge d^{1+\kappa}\) eventually.
The required simple prime has order \(N\), so its valuation on the product is the surviving exponent, independently of lower multiplicities.
This upper estimate uses the accepted equal-field theorem through v2 and v3.
The general lower estimate and (6) are independent of it.
Strict records of measures tending to zero eventually satisfy the hypotheses by additivity, strict degree minimality and Smyth's strict threshold in v35.
These necessary conditions leave open the existence of enough admissible orders on such records.

I found the source identifications and applicability sufficient at the scopes below.
I reproduced the pre-assessment digests of v2 and v3 from their first 10,986 and 8,083 bytes, respectively, and reused R1812 and R1813 for the primitive-divisor input and its external evidence.
In particular the three-coordinate inequality has no exceptional equation, the relative ramification charge is zero and the constant is uniform in the varying base field.
I used the recorded source inspections without a new audit of external proofs, a local Lean replay or a review of the unrelated aligned products and code estimates.
I made no Task completion assessment.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C933 v222](../../claims/Yin_C_G0933_v222.md#statement) | All hypotheses and quantifiers in (1)–(2), both largest-order comparisons and the strict-record specialization. |
| [Finding](#finding) | [Logarithms](../../claims/Yin_C_G0933_v222.md#logarithms) | Divisor support, reciprocal pairing, resultant, negative parts and (3)–(4) for arbitrary scalar and exponents. |
| [Finding](#finding) | [Energy](../../claims/Yin_C_G0933_v222.md#energy) | Both tests, disk and exterior integrals, cutoff, continuity cost and uniform (5). |
| [Finding](#finding) | [Inversion](../../claims/Yin_C_G0933_v222.md#inversion) | Haar means, Fourier normalization, divisor inversion, losses and both ranges of the largest order. |
| [Finding](#finding) | [Reduction](../../claims/Yin_C_G0933_v222.md#reduction) | Nonempty support, valuation constancy, (6) for every order and prime, resultant restriction, maximal orders and limits. |
| [Finding](#finding) | [Smy08](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Total logarithmic measure, product over the entire orbit and additivity. |
| [Finding](#finding) | [Strict records](../../claims/Yin_C_G0933_v35.md#records) | Equation (9), strict degree minimality, irreducibility and eventual reciprocity only. |
| [Finding](#finding) | [Smy71](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Printed p. 169, strict multiplicative threshold for the monic minimum of a nonzero algebraic integer other than one. |
| [Finding](#finding) | [Factorization](../literature/Bel17/Yin_U001.md#bel17-u001) | Pages 3 and 6–7, primitive roots, degree, integrality, irreducibility and the divisor product. |
| [Finding](#finding) | [Reflected energy comparison](../../claims/Yin_C_G0147_v45.md#energy) | Elementary disk inequality in the proof of (2) only, rederived above. |
| [Finding](#finding) | [Divisor estimates](../../claims/Yin_C_G0933_v2.md#size) | Elementary bounds on the divisor function and the ratio of an integer to its totient for arbitrary positive exponents. |
| [Finding](#finding) | [Pritsker](../literature/Pri11/Yin_U002.md#pri11-u002) | arXiv 1307.5734v1, p. 15, Theorem 4.2 (4.16), compact Lipschitz domain, planar energy and probability arclength. |
| [Finding](#finding) | [Unit relation](../../claims/Yin_C_G0933_v3.md#statement) | Uniform unit conclusion at a fixed positive degree exponent and its signed monomial specialization. |
| [Finding](#finding) | [Largest index](../../claims/Yin_C_G0933_v3.md#maximal) | Positive simple weight at the top order, vanishing of all lower valuations and the degree threshold. |
| [Finding](#finding) | [Primitive weight](../../claims/Yin_C_G0933_v2.md#statement) | Uniform positivity in (1) for the upper comparison only. |
| [Finding](#finding) | [Exact residue order](../../claims/Yin_C_G0933_v2.md#simple) | Separability and exact valuation at simple primitive primes. |
| [Finding](#finding) | [R1812](Yin_R_G1812_v1.md#finding) | Independent coverage of v2 (1), including varying fields and the external inequality. |
| [Finding](#finding) | [R1813](Yin_R_G1813_v1.md#finding) | Independent coverage of v3 at its largest-order and unit interfaces. |
| [Finding](#finding) | [Ope26u edition](../literature/Ope26u/readme.md#edition) | Family 383, relative Theorem B at revision 0a7d702ba75db81ba09de7600adeefcd637588c1. |
| [Finding](#finding) | [Equal fields](../literature/Ope26u/Yin_U001.md#equal-field) | Relative degree one, triples, no exceptional equation and uniform base-field cost. |
| [Finding](#finding) | [Triple convention](../literature/Ope26u/Yin_U001.md#normalization) | Unit specialization and single degree normalization of height and distinct prime weights. |
| [Finding](#finding) | [External scope](../literature/Ope26u/Yin_U001.md#evidence) | Accepted source statement and recorded comparison evidence used only through the upper comparison. |
