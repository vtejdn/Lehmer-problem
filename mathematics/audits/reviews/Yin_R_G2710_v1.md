---
author: Yin
---

# Independent review of simultaneous cyclotomic norm bounds on one rational orbit

<a id="finding"></a>
## Scope and conclusion

At 2026-12-29T17:16 UTC an isolated agent for Yin reviewed the full statement and argument of [G0984 v5](../../claims/Yin_C_G0984_v5.md#statement), working outside proof development.
The SHA-256 of the reviewed file before assessment was `C7B9BBAA24C6F6C69BE0DB7954FF6D6D6849FA576ADD2898C584513AEBA43CD2`.
The reviewer formed and reported initial findings from this text and the mathematics of the two preceding inputs before checking their assessment status, the other direct inputs and the source records.
No prior verdict on this proof, development discussion or author defense was supplied.

The argument establishes the stated conclusion conditional on the [clustered list](../../claims/Yin_C_G0984_v3.md#statement) and [uniform monomial estimate](../../claims/Yin_C_G0984_v4.md#statement).
Neither input had a selected assessment at inspection.
Their precise interfaces are checked here and both still require resolution for unconditional adoption.
For each fixed prime \(p\), \(0<s<1\) and \(B\ge1\), one polynomial at each sufficiently large admissible \(n\) serves all the integer indices simultaneously.
The thresholds can depend on these fixed parameters.
Taking \(s\) to zero is a diagonal choice of degrees.
This review covers the intermediate claim and does not establish a bound for Lehmer's problem.

### Approximation and Galois action

For two distinct circle labels the quotient and product distances are each at least \(d^{-20}\) by the list's separation estimate.
For one label the square gives \(\lvert 1-x^2\rvert\ge(2d)^{-10}\), so each distance to \(1\) or \(-1\) is at least half that amount.
The trace identity and the fixed gap of \(2\cosh s\) give the asserted \(d^{-60}\) trace gaps.
The prime interval estimate at \(4b\) supplies four eligible primes of order \(b\).
The union of the first \(k-1\) Frobenius fixed sets has size at most \(\sum_{i=1}^{k-1}q^i<q^k\) in the field of size \(q^k\).
This gives the required nonlinear factors, while the two discriminant counts follow by pairing the nonzero elements other than \(\pm1\) under inversion and excluding the two branch traces.

The rounding modulus is at most \(p\prod q=O_p(b^4)\), since the denominator is invertible at all four primes.
The constant numerator condition makes the trace polynomial after clearing denominators nonzero modulo \(p\).
Its highest surviving trace degree gives a unique highest power in the reduction after substitution.
Thus \(p^J P\) is primitive since its leading coefficient is \(p^J\).
At each endpoint of radius \(e^{-d^7}\) the logarithmic loss from the other trace factors is \(O(d\log d)\), dominated by the \(d^9\log p\) precision even after evaluation on the bounded interval.
The sign changes account for all \(b\) roots.
The inverse trace derivative is \(O(d^{30})\) on the circle intervals and bounded in terms of \(s\) at the exterior trace.
The resulting \(e^{-d^6}\) errors are negligible even at the finest scale \(3^{-h}/n\), preserving the covers and the stated distance to each original cell.

At every chosen prime the roots are locally integral and reduction separates all \(2b\) roots.
The residue Frobenius lift in the splitting field consequently realizes the indicated permutations.
Transitivity and the long cycle fixing one label give double transitivity on labels, so the transposition generates all transpositions by conjugation.
The last prime gives a pure single inversion whose conjugates generate the kernel of the signed action on labels.
The full action is transitive on roots, proving irreducibility.
Dividing a torsion relation by its image under a single inversion would make a nonzero power of a conjugate of \(e^\sigma\) torsion.
This excludes coincidences of distinct powered roots and also handles the two inverses of one label.

### Uniformity and normalization

The change in a frequency sum is \(O(d^{1001}e^{-d^6})\).
For \(A\le e^{d^4}\) the logarithm of \(2\pi r A e^{-d^6}(dA)^{10r}\) is at most \(-d^6+O(d^5)\) uniformly for \(r\le d\).
This leaves the margin from exponent \(10r\) to \(12r\) in the required separation.
Above that range the principal logarithms with the correction by \(\log(-1)\) give a nonzero form with at most \(b\) arguments and coefficients \(O(dA)\).
All arguments are algebraic and different from zero and one.
The absolute height of a root is \((J\log p+\sigma)/d\), and the argument field lies in the splitting field, whose degree is \(2^b b!\le d!\).
The Baker–Wüstholz constant multiplied by the product of modified argument heights is at most \(\exp(O_p(d^2\log d))\), even with growing support.
The coefficient height costs \(O(\log(dA))\), and the chord bound on \([-\pi,\pi]\) leaves room for the factor \(\exp(d^3)\).

Equal multiplicities of restrictions of automorphisms to \(\mathbb Q(Y)\) identify the normalized log norm with the signed permutation mean even when the stabilizer is nontrivial.
The monomial estimate applies with \(s/2\le\sigma<2s\) for support at least three or \(m\|a\|_\infty>d^{40}\).
The single-root sum multiplies that mean by \(d\).
The distinct-label sum multiplies it by \(4b(b-1)/d=d-2\), because the second modulus in the homogeneous expression cancels under inversion.
Thus its large-range main term is \((1-1/b)\sigma(u+v)\varphi(m)\).
The divisor estimates give \(\log(2Mm)=o(M\varphi(m))\) uniformly as \(Mm\) grows, leaving the claimed additive margins.

For \(Mm\le d^{40}\), including equality, every circle divisor term has support at most two and nonzero exponent vector of maximum norm at most \(d^{40}\).
The original distance is at least \(d^{-820}\), so a change of \(O(d^{40}e^{-d^6})\) gives exponentially small logarithmic error.
For a real root against a circle root or a rotation the normalized radius is at most \(e^{-s/2}\), uniformly away from the singularity.
Summing polynomially many errors preserves the stronger \(s/2\) coefficient of the list taken with margin \(B+1\).
For two occupied coordinates the resulting lower bound includes \(sM\varphi(m)/(2(d-2))\), which dominates \(\sigma(u+v)\varphi(m)/(8d)\) since \(u+v\le2M\) and \(\sigma<2s\).

For \(w\ge1\) the preimages of primitive \(m\)-th roots are simple and exhaust the indicated orders with total totient \(w\varphi(m)\).
Summing the single-root estimates and dividing by \(d\) yields the support-one bound by \(\sigma<2s\).
Inversion preserves this sum for negative powers.
The two same-label assignments give exponents \(u+v\) and \(u-v\) after summing out the second modulus.
Only the latter can vanish, in which case the diagonal is omitted at \(m=1\) and otherwise gives the log absolute value of a nonzero integer.
This verifies the full products as well as their distinct-label restriction.

### Comparisons and sources

The earlier single-prime construction supplies the stated comparison concerning initial data and polynomial denominator size.
The averaged example has logarithmically many ternary offsets per main cell at the indicated scales.
Only these scales are compared here.
At \(m=1\) the ordered off-diagonal convention counts the discriminant of the powered list, and unequal powers give the full resultant, each in log absolute value divided by \(d\).
For powers \(q^i,q^j\) of any prime \(q\) with \(i<j\), the logarithmic margin alone exceeds \((i+1)\log q\).
The numerical comparison uses no congruence for the rational polynomial.
Indeed, choose a prime \(m\ne p\) avoiding the finitely many orders of nonzero roots of the nonzero reduction of \(p^J P\) modulo \(p\).
Every root of \(\Phi_m\) in characteristic \(p\) has order \(m\), so the resultant with the cleared polynomial is a unit at \(p\), whereas the monic resultant has valuation \(-J\varphi(m)\).
The primitive measure \(J\log p+\sigma\) likewise retains the full denominator cost.

The recorded Stacks Project tags 09EC and 09ED apply over \(\mathbb Z_{(q)}\) to a finite Galois splitting field with finite separable residue extension.
The height convention in Smy08 includes the leading coefficient, and Wüstholz's 2002 statement in §5, pp. 5–6 allows \(-1\), arbitrary finite argument lists and the indicated modified heights.
The direct source identifications and applicability checks suffice at these recorded scopes.
The reviewer used the existing source inspections without a new reading of the originals or an audit of the 1993 proof, and did not independently certify the full proof chains of the inputs or the comparison results.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Rational orbit](../../claims/Yin_C_G0984_v5.md#statement) | All parameters, admissible degrees, clustering, group, simultaneous bounds, uniform ranges, comparisons and measures. |
| [Finding](#finding) | [Approximation](../../claims/Yin_C_G0984_v5.md#approximation) | Trace gaps, four finite specifications, rounding, exact denominator, root locations and perturbation scales. |
| [Finding](#finding) | [Group](../../claims/Yin_C_G0984_v5.md#group) | Reduction, Frobenius lifts, signed action, irreducibility, torsion and power degrees. |
| [Finding](#finding) | [Separation](../../claims/Yin_C_G0984_v5.md#separation) | Angular sums, both exponent ranges, field degree and heights with growing support. |
| [Finding](#finding) | [Norms](../../claims/Yin_C_G0984_v5.md#norms) | Embedding multiplicities, asymptotic means, ordered-pair normalization and large ranges. |
| [Finding](#finding) | [Transfer](../../claims/Yin_C_G0984_v5.md#transfer) | Finite ranges, singular terms, order factorization, diagonal cases and support one and two. |
| [Finding](#finding) | [Clustered list](../../claims/Yin_C_G0984_v3.md#statement) | Conditional input at \(s,B+1\), degrees, separation, moments, covers and both inequalities in (3). |
| [Finding](#finding) | [Monomial estimate](../../claims/Yin_C_G0984_v4.md#statement) | Conditional input with both hypotheses verified on the perturbed list and all ranges of (3) used. |
| [Finding](#finding) | [Single prime](../../claims/Yin_C_G0910_v15.md#statement) | Initial integral conditions and polynomial denominator comparison. |
| [Finding](#finding) | [Trace method](../../claims/Yin_C_G0910_v15.md#mesh) | Trace substitution and coefficient approximation method only. |
| [Finding](#finding) | [Two-coordinate method](../../claims/Yin_C_G0910_v15.md#large) | Principal angle correction and chord conversion only. |
| [Finding](#finding) | [Averaged example](../../claims/Yin_C_G0983_v3.md#statement) | Expectation scope of the comparison. |
| [Finding](#finding) | [Ternary offsets](../../claims/Yin_C_G0983_v3.md#law) | Angular scales and size of the main cells. |
| [Finding](#finding) | [Cyclotomic products](../../claims/Yin_C_G0975_v2.md#integer) | Homogeneous convention and specialization only. |
| [Finding](#finding) | [Complete products](../../claims/Yin_C_G0910_v14.md#products) | Ordered pairs, diagonal convention and log resultant normalization. |
| [Finding](#finding) | [Prime powers](../../claims/Yin_C_G0147_v225.md#proof) | Numerical comparison with (9) after division by degree. |
| [Finding](#finding) | [Prime intervals](../../claims/Yin_C_G0219_v9.md#selection) | Elementary interval count at \(4b\). |
| [Finding](#finding) | [Divisor estimates](../../claims/Yin_C_G0910_v13.md#identities) | Uniform growth of the totient relative to the logarithmic margin. |
| [Finding](#finding) | [Circle kernels](../../claims/Yin_C_G0910_v13.md#notation) | Möbius inversion away from all divisor zeros. |
| [Finding](#finding) | [Height](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Primitive integer measure and absolute height. |
| [Finding](#finding) | [Frobenius](../literature/The26b/Yin_U001.md#the26b-u001) | Recorded decomposition group surjectivity at the four primes. |
| [Finding](#finding) | [Logarithmic forms](../literature/Wus02/Yin_U001.md#logarithmic-form) | Recorded quantitative theorem, nonvanishing, arguments, modified heights and dimension dependence. |
