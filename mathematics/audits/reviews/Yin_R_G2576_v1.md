---
author: Yin
---

# Independent review of cyclotomic factors in a change of parity parts

<a id="finding"></a>
## Scope and conclusion

At 2026-12-29T04:11 UTC an isolated agent for Sheng Yin reviewed the entire [third version of the claim](../../claims/Yin_C_G0965_v3.md#question), with SHA-256 `F1FFEB18D6CC83115999DE961977071CEFB66455F423065FBB9C11E00169B1F5` before assessment.
The reviewer had no part in developing the proof and formed and reported initial findings from this text and the relevant mathematical passages before consulting the input decisions and further source evidence.
No prior verdict on this proof, development discussion or author defense was supplied.
The arguments establish the stated restrictions, including the exclusion of a single rational formula for each fixed \(H\).
This review covers an intermediate claim and makes no decision on the general Lehmer problem.

### Cancellation and the degree restriction

The lift respects multiplication, sends the dagger to substitution of \(-z\) and has constant term one, including for the empty product.
Each trace root of \(H\) is real since the solutions of \(z+z^{-1}=t\) above it are roots of unity.
The monic gcd \(K\) is fixed by the dagger, which preserves products and interchanges its two inputs.
At each root of \(K\) the first nonzero terms of the two squares with positive weights cannot cancel, so both output parts have at least the multiplicity in \(K\), even at zero.
Monic division and multiplicativity of the dagger give cancellation and its converse at the same weight.

For a nontrivial output, \(O'^2=O^2\) is impossible because monicity would then give \(E'=E\).
Thus a coefficient determines the rational weight \(a/b\).
Modulo any prime dividing \(a+b\), the cleared equation gives equality of the products with the dagger.
When exactly one of \(a,b\) has valuation one at two and the other is odd, injectivity of squaring over \(\mathbb F_2[t]\) first identifies one pair of parts.
The difference of their squares is divisible by four, identifying the other pair modulo two.
The lifted polynomials have even degree, so multiplying at \(z,-z\) gives the squared-root polynomial at \(z^2\) with positive sign.

Squaring primitive \(m\)-th roots has uniform fibers over the primitive roots of order \(m/\gcd(m,2)\) by surjectivity of reduction on units.
The stated cyclotomic quotient in characteristic \(p\) retains uniform multiplicities even when \(p\) divides the index.
Thus \(\nu_{Q_{[2]}}-\nu_{P_{[2]}}\) is constant on roots of each given order and is nonnegative if \(P_{[2]}\) misses one of them.
In (3) reciprocity and Frobenius account for all \(d\) roots of \(P_{[2]}\) while omitting some primitive roots.
One surviving output root requires either degree at least \(d\) for a reciprocal factor or degree at least \(d/2\) for each of two distinct reciprocal partners, since inversion at most doubles a Frobenius orbit.
For a trivial output the same congruence holds identically.

Every positive factor of degree at most \(d\) costs at least \(\mu\) on a strict record.
After the forced factor or pair, at most \(2h\) degrees remain, counting multiplicity.
Under the extra hypotheses the pair alone costs more than \(2\mu\) and each additional positive factor costs at least \(2\mu\).
For a single forced factor and \(k\ge2\) the total exceeds \(2(k-1)\mu\), leaving only \(k=1\) and degree greater than \(d\) for a strict improvement.
This also excludes improvement when \(h=0\), and positivity of the fixed-degree minimum justifies the eventual bound for fixed \(h\).
I checked that the two binary polynomials divide \(X^{17}-1\) and \(X^{31}-1\), respectively, by reduction of the powers, and both take value one at one.
The orders are prime and odd, with signed doubling orbits of sizes eight and ten, strictly short of sixteen and thirty.

### The two traces

For the unpadded quartic the two nodes force \(W\) constant and \(\deg(E'+E)=4\) excludes a nonzero difference proportional to \(t^2\).
For the unpadded quintic the sign at zero and the congruences at one and four determine the whole quadratic \(W\).
After cancellation the only remaining linear choices have \(c=\pm1,\pm2\).
In both expansions equality in the bound at a positive root of an irreducible quadratic \(B\) forces \(B\mid W\) and \(B^2\mid V\mp A\), since \(A\) is nonzero there.
Degree at most three and monicity then imply triviality.

For the padded quartic subtracting \(B\) from \(cV\) gives the asserted congruences.
For \(c=-1,1,2\), the two node distances to \(c^2\) sum to the separation, forcing saturation at \(|q|=1\).
For \(c=-2\) the separation is \(\sqrt{33}/2\) and the distance sum is \(9/2\), so odd \(q\) has absolute value one and the even remainder must equal \(-4q\).
The only unsaturated case gives \(q=r=0\) and \(c=\pm1\).
At the larger zero of \(A\) the weight must exceed two, making \(1+2/(c\lambda)\) impossible as an integral square.

For the padded quintic at \(c=-1\), the sign changes and rational root test give an irreducible cubic with three positive roots.
The unit resultant test leaves \(W=\pm1\) or zero, and zero contradicts the degree of \(V+A\).
For \(c=-2,1,2\), the quadratic discriminants are positive nonsquares and the leading coefficient in each resultant contributes \(|c+1|^3\).
The product for \(A\) has absolute value one since \(J(c^2)=0\).
Vanishing for \(V\) contradicts monicity by primitivity for \(c=1,2\), and contradicts \(V(0)=\pm6\) modulo five for \(c=-2\).
Every nonzero resultant forces saturation.

### A single rational formula

Specializing off the zeros of the contents, leading coefficient and resultant preserves a putative nonconstant denominator coprime to its numerator.
The cleared Bezout identity bounds all its nonzero integral values, a contradiction.
Monic division by \(K\) preserves polynomial dependence, and vanishing of the remainder on the full integer grid makes the reduction global.
The last two parameter coefficients give precisely the parity gcd \(t^\delta\), including when the residual \(H=1\) and one of its parts vanishes.

For a nonlinear part, growth on each integral ray with nonvanishing leading form forces the other part to be affine and bounds its linear form on a dense set of directions.
Kernel containment gives proportionality and the input vanishing at \(\pm s\) fixes its constant term.
Infinitely many evaluations force the polynomial minors to vanish, and the common parity factor on both sides removes any possible denominator in the proportionality ratio.
The degree bounds then make it constant.
In the remaining odd-index case a nontrivial output gives a nonzero coefficient ratio by the grid identity.
The primitive affine polynomial \(B=O/t^\delta\) is prime and independent of \(E\) in the sense that their parameter coefficient vectors have a nonzero minor.
Its positive \(t\)-degree prevents cancellation against a parameter denominator.
Thus its square divides a single signed factor, impossible since \(2(N-1-\delta)>N-2\) even at \(N=4\), and the sum has constant leading coefficient whereas \(B\) does not.

For affine outputs the integral multiples of \(t^2-s^2\) with monic quotient span the full simultaneous vanishing subspace.
Positivity at each input therefore makes both evaluations factor through the two input values.
Two distinct positive integers outside the finite exceptional set give four independent affine coordinates already for \(g=4\).
The rational weight belongs to both fields generated by the disjoint coordinate pairs, whose intersection is \(\mathbb Q\).
Specialization with nonzero denominator gives positivity.
For \(\rho=i\sqrt{\lambda}\) the last two coefficients of \(E+\rho O\) have no common nonzero root, and the first is nonzero at zero since \(H(0)\ne0\) and \(\rho\) is nonzero and imaginary.
Primitivity, affine linearity and monicity force the output factor of degree \(N\) to be one of the conjugate input factors.
This gives one global choice of sign, allowing the original weights to vary arbitrarily.
The argument leaves input-dependent choices of \(H\), rules restricted to records and the general availability of (3) open.

### Source verification and limits

I found the cited evidence sufficient for the uses above.
I accepted [Smy08, p. 322](../literature/Smy08/Yin_U001.md#smy08-height-normalization) with the recorded multiplicity qualification for Kronecker's characterization.
The constant term one excludes powers of the variable, and total logarithmic measure is additive without division by degree.
I accepted [Smyth's theorem, printed p. 169](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) by the retained inspection, since each positive nonreciprocal factor is monic irreducible with roots other than zero and one.
The contrapositive gives the non-strict lower bound \(\log\theta_0\), sufficient because \(\mu\) is strictly smaller.
I checked the cited project interfaces and their uses without repeating the original literature proofs, the catalogue exhaustion, or unrelated results in the input claims.
The two explicit calculations require no catalogue assumption.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Question](../../claims/Yin_C_G0965_v3.md#question) | Full setting, positive real weights, trace lift, measure and conditional record comparison. |
| [Finding](#finding) | [Cancellation](../../claims/Yin_C_G0965_v3.md#cancellation) | Both directions, repeated roots and zero. |
| [Finding](#finding) | [Degree](../../claims/Yin_C_G0965_v3.md#degree) | Every indicated prime, signed orbit, all multiplicities, strict record hypotheses and both examples. |
| [Finding](#finding) | [Linear factors](../../claims/Yin_C_G0965_v3.md#linear) | Both specified traces, residual degree at most one and every positive weight. |
| [Finding](#finding) | [Rational formula](../../claims/Yin_C_G0965_v3.md#formula) | Every fixed admissible factor and degree at least four on the entire integer grid, including variable weights. |
| [Finding](#finding) | [Limits](../../claims/Yin_C_G0965_v3.md#limit) | Scope of all three restrictions and the remaining existence question. |
| [Finding](#finding) | [Original exchange](../../claims/Yin_C_G0965_v1.md#exchange) | Parity convention, dagger and relation to the earlier construction. |
| [Finding](#finding) | [Measure comparison](../../claims/Yin_C_G0965_v1.md#comparison) | Per-factor cost with the degree condition restored after multiplication. |
| [Finding](#finding) | [Nodes](../../claims/Yin_C_G0965_v1.md#nodes) | Positive evaluations and interchange of the two parts. |
| [Finding](#finding) | [Unit resultant](../../claims/Yin_C_G0965_v1.md#units) | Equality, square divisibility and the irreducible cubic case. |
| [Finding](#finding) | [Weights](../../claims/Yin_C_G0965_v1.md#weights) | Coefficient ratio and the unpadded quartic degree test only. |
| [Finding](#finding) | [Examples](../../claims/Yin_C_G0965_v1.md#examples) | The two trace identities and exclusions before multiplication. |
| [Finding](#finding) | [Trace coordinates](../../claims/Yin_C_G0933_v8.md#statement) | Integral lift convention only. |
| [Finding](#finding) | [Strict records](../../claims/Yin_C_G0933_v35.md#records) | Degree minima, fixed-degree positivity and competitors of equal degree. |
| [Finding](#finding) | [Cyclotomic powers](../../claims/Yin_C_G0910_v1.md#smooth-resultants) | Uniform fibers for the squared roots of each full orbit. |
| [Finding](#finding) | [Polynomials](../../claims/Yin_C_G0901_v377.md#statement) | Coefficients and signs of both lifts. |
| [Finding](#finding) | [Catalogue comparison](../../claims/Yin_C_G0901_v377.md#records) | Scope of the record labels only. |
| [Finding](#finding) | [Order 17](../../claims/Yin_C_G0904_v11.md#degree-eight) | Binary binomial divisibility and exclusion of one. |
| [Finding](#finding) | [Order 31](../../claims/Yin_C_G0904_v54.md#periods) | Occupied quintics and missing primitive roots. |
| [Finding](#finding) | [Binary factorization](../../claims/Yin_C_G0904_v50.md#half) | Two reciprocal quintics in the degree-ten example only. |
| [Finding](#finding) | [Survey inspection](../literature/Smy08/Yin_U001.md#smy08-u001) | Edition and recorded inspection scope. |
| [Finding](#finding) | [Measure one](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Total logarithmic normalization and cyclotomic products with multiplicities. |
| [Finding](#finding) | [Article inspection](../literature/Smy71/Yin_U001.md#smy71-u001) | Recorded inspection of the published 1971 article. |
| [Finding](#finding) | [Nonreciprocal bound](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Exact hypothesis, strict threshold, contrapositive and logarithm. |
