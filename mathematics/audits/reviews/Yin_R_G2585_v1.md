---
author: Yin
---

# Independent review of the two theta quotients and the first disagreement

<a id="finding"></a>
## Finding on the full argument

At 2026-12-29T05:06 UTC I found the full [C965 v13 statement and argument](../../claims/Yin_C_G0965_v13.md#statement) mathematically valid at their stated scope.
I reviewed the candidate before assessment, SHA-256 2F397A52837EDFE753498414125892BC6B7CCBDD9C6E62F5BC212216F46A15BD.
I was an isolated Codex reviewer for Sheng Yin and took no part in developing the proof.
I read the fixed candidate and the necessary mathematical passages and reported my initial finding before consulting earlier assessments, reviews and source checks.

Both quotients omit the required values, and the exclusion of nonconstant odd rational maps with integral Taylor coefficients holds unconditionally.
For either fixed set, \(R<\varphi=(1+\sqrt5)/2\) suffices to exclude (2) without a relation between its two rates.
The uniform positive lower bound for all the indicated pencils also assumes uniqueness of the normalized odd integral map.

### Products and omissions

I obtained the periodic exponents by canceling the factors at multiples of six and eight in \(x=z^2\), respectively.
The remaining residue classes are \(1,5\) against \(2,4\) modulo six with multiplicity two, and \(1,7\) against \(3,5\) modulo eight with multiplicity one.
All denominators are zero-free on the punctured disk, and the products have constant term one and converge locally uniformly in the disk.
The logarithmic derivative gives the stated recurrence.
I also multiplied the factors through \(x^{14}\) using exact integer arithmetic, with geometric series for inverse factors, and obtained both displayed rows in full.

In the first case, inversion and translation by \(p\) send \(G\) to \(G\) and \(1/G\), respectively.
Modulo \(P^{\mathbb Z}\) the only zero and pole are double at \(1,p\).
The right side of (3) is periodic and has zeros at \(v,1/v\) with both counted when they coincide.
In that case \(v^2\) is a period and differentiation at the fixed point of \(u\mapsto v^2/u\) forces \(G'(v)=0\).
The ratio thus has no pole, and both sides at \(1\) equal \(-G(v)\ne0\).
The classes of \(-1\) and \(z^2\) avoid those of \(\pm z^3\) and their inverses by absolute values, giving the required exclusions of \(\pm1\).

In the doubling quotient the inverse images of \(r,1/r\) are the distinct double points \(-1,-p\) by (3).
At \(p\) the remaining growth is of order two and \(G(u^2)\) has a double zero.
At every pole of \(G(u^2)\), \(pu\) represents \(1/u\), so the squared factor cancels the pole.
At \(1\) the quotient tends to four since \((u^2-1)/(u-1)\to2\) and \(r(1/r)=1\).
Constancy on a fundamental annulus now gives the quartic in (4) by \(G(z^4)=1/F\).
Expanding \((1-3sF)(1+sF)^3\) adds \(-8sF^3\) to \(1-6F^2-3F^4\), giving the stated nonzero right side.
In (5) the signs follow from \(\theta(s/z)=-s z^{-1}\theta(sz)\) and \(\theta(-s/z^3)=s z^{-3}\theta(-s z^3)\).

In the second case the even and odd indices give powers \(8j^2-2j\) and \(8j^2-6j+1\), respectively, with sign \((-1)^j\) after the indicated divisions.
Here \(v_0^2T=z\) and \(\lambda=e^{-2i\arctan(1/y)}\) runs through precisely the odd eighth roots.
The ratio \((1+\lambda)/(1-\lambda)=y/i\) gives the first equality of (6), and C345 v913 (4) gives the second even on \(|v_0|=1\).
The modulus-one factor \(\lambda\ne1\) avoids every integral power of the base for \(0<|z|<1\).
At zero both models have a simple zero and derivative one.

### Rational maps

The coefficient equations for a fixed degree bound and normalized denominator have finite row rank over \(\mathbb Q\), including the constant column.
After rational descent the primitive-denominator argument of C147 v201 applies.
In fact Bézout gives \(c/A_*\) integral as a series for some nonzero integer \(c\).
Primitivity allows cancellation of one prime factor of \(c\) at a time by reduction modulo that prime.
This yields \(A_*(0)=\pm1\) before sign normalization.
Uniqueness gives the indicated parity.
Each \(P_y\) has a nonzero odd part, and a common root of any two would annihilate both reduced polynomials.
The two displayed products have integer coefficients, constant term one and no disk zero.
Their monic reversals have no zero at zero, so Kronecker applies to every root.

For rational \(y\), an order divisible by four would put a root and its negative in the same factor, contrary to pairwise coprimality.
The surviving cyclotomic products have leading coefficients \(\pm1\) by their constant terms.
Their common nonconstant reduction modulo two detects the odd parts of the orders because \(z^m-1\) is separable for odd \(m\).
This includes \(m=1\), where the two possible factors still suffice for at most two coprime forms.
For the quadratic parameters, when \(8\nmid n\) the prescribed residues agree modulo \(\gcd(n,8)\) and define a unit modulo the least common multiple.
They fix the root and change the parameter.
When \(8\mid n\), \(1+n/2\) is odd and prime to every odd divisor of \(n\).
It negates the root and preserves the rational part of the parameter, contradicting the vanishing already forced for \(-y\).
Finally, the rotated denominator product is invariant and so is its product with \(F(vz^b)\).
Rationality would descend to the variable \(z^b\), proving finiteness of the first disagreement for either sign.

### Heights and transfer

For \(1-3sF\), (4) expresses its factors through \(F^3,(r+s)^2,r^{-1},(1+sF)^{-3}\).
Each has theta exponents summing to zero by (1), (5) and the displayed formula for \(r\).
The two theta factors in (6) also have opposite exponents despite their different bases.
In the modular reduction the sine bound follows from
\[
 |\sin\pi Z'|^2=\sin^2(\pi\Re Z')+\sinh^2(\pi\Im Z')\gg |Z'|^2
\]
on the reduced rectangle, including the real axis.
The distance from the lattice is positive since \(0<a<d\) or \(a=0\) and \(c_2\notin\mathbb Z\).
The correction to the modular logarithm is \(-\tfrac14\log\epsilon+O(1)\) for every fixed base, so the common divergence cancels.

Uniform angle is preserved under \(z\mapsto vz^b\).
For \(Y_*>U\ge2\) the index \(m=0\) is excluded eventually and there are at most \(2/\sqrt{y_0U}\) possible nonzero \(m\), with cost at most \(2\sqrt{y_0/U}\) each.
For \(\delta_*<s<1\) there are at most \(1+2s/\sqrt{y_0}\) candidates.
The real frequency vanishes only at \(a=m=0\), where the fixed positive distance of \(c_2\) from the integers excludes the event for all late inputs.
Each remaining cost is at most \(2s\sqrt{y_0}\).
The opposite pair gives mean square \(1+|y|^2|w|^2\), and one such pair has \(|y|\ge1\).
The logarithmic range estimate and finite union bound therefore give an exponentially decaying upper tail for \(\log H_X\) without independence.

I checked the following uses of C345 v915 directly in its argument.
They depend on the indicated local estimates and geometric properties of the targets.

* Jensen counts common interior roots separately for each form and charges boundary roots zero.
  On the complement of the interior roots the ratios of forms give Möbius coordinates of \(h\) even at poles.
  If there are no interior roots, the lift is a contraction and the stated radial factor costs \(O(1/N)\).
  Otherwise the centered slit factors \(4\delta/(1+\delta)^2\) give the squared distance deficit away from a removed point.
  The two radial costs in (7) of v915 integrate to \(O(d_a)\) by scaling \(t=d_a u\) in the far part and integrating \(1/|z-a|\) on a disk of radius \(O(d_a)\) in the near part.
* On the source cover the two based lifts preserve the contact order.
  Successive common centerings and divisions give the factor \(|w|^N\) in (8) of v915, while the length estimate gives \(N(1-|w|)\gg e^{-\Delta_\theta}\).
  Projection thus costs \(O(1+\Delta_\theta)\).
  The infinite-order loop in C345 v905 excludes an elliptic deck transformation by freeness and a hyperbolic one by removable extension to a nonzero annulus coordinate.
  The lifted inclusion in the parabolic quotient coordinate has a simple zero by winding, giving density comparable to \(1/(d\log(1/d))\) for each fixed puncture.
  This proves both differential bounds, including the Lipschitz bound for the maximum by local estimates.
  The ratios have finite nonzero limits at infinity.
  Since \(\|\Delta_\theta\|_1\to0\), uniform integrability transfers to the actual height.
* Each relative ratio is \(1+O(z^N)\), and multiplication by \(\mathcal B\) removes all simple logarithmic poles.
  The embedded disk gives \(|\mathcal B|\lambda_\Omega\le\lambda_{\mathbb D}\) even with repetitions.
  At \(r_N\), \(\lambda_{\mathbb D}/N\) and \(r_N^{1-N}\) stay bounded.
  Uniform integrability therefore supplies one excess measure of mass \(o(1)\) for all pairs, and the holomorphic quotients by \(z^{N-1}\) give (9) by Poisson majorization.
* Shallow cuts cost at most \(T_*\sigma\) after multiplication by \(N\).
  For deeper marked points, disjoint base intervals assigned to a selected enlarged interval at scale \(2^l\) have squared radii summing to \(O(2^l d_a^2)\).
  The mass lower bound proportional to \(\eta N2^{3l/2}d_a^2\) makes the costs summable in \(l\).
  The expanded arcs have uniformly positive Poisson mass at the corresponding interior boundaries, giving \(-\log\rho\ll\sum_i s_i^2\).
  The reverse marking test controls the Poisson extension and the far part of \(V\).
  The \(O(\eta Nd_a)\) nearby terms have bounded mean logarithmic cost on the separating radii.
  Choosing \(\eta\) first gives the two bounds \(Nd_a/1000\), below the radial term on the separating circle for late inputs.
* For \(d=d_a\) with \(Nd>T_*\), the contour bound \(V\le3+0.015Nd\) survives the stated neighborhood enlargement with \(V\le0.03Nd\) by the \(O(1/d)\) Blaschke derivative.
  In (9) the exponent after division by \(\mathcal B\) is at most \(-2(N-1)d/3+M+0.031Nd\le-Nd/2\) eventually.
  Packing the connected contour at spacing \(d e^{-Nd/20}\) costs \(O(e^{0.1Nd})\) centers.
  The resulting \(O(Nd e^{-0.4Nd})\) error tends to zero uniformly and involves no sum over contours.
* For collapsing model loops a ratio nonzero and finite at the limit forces spherical collapse of the actual loops along a subsequence.
  Winding zero suffices in the one punctured disk that contains a loop approaching a puncture.
  For model loops of diameter bounded below, connectedness supplies two distinct regular limiting values.
  A vanishing coordinate at one actual limit would force the same puncture at both, contradicting separation of the model limits by a ratio regular there.
  The resulting invertible diagonal map preserves the line through the two points and fixes its four distinct coordinate intersections.
  It is scalar by evaluation at a regular point, so all normalized relative ratios converge uniformly to one.
  The segment homotopy in a puncture chart therefore avoids every finite puncture.
  Filling all boundary collars in the original disk before restricting to the cut domain provides a single continuous based lift, also when a cut splits a filled set.
* On a transition layer, the mean bound for \(V\) and \(V\gg Nt\) give area \(O(\sigma/N)\).
  The concave truncation and integration by parts bound the energy of \(V\) on this band by \(O(Nt\cdot t^{-2}\cdot t\sigma)=O(N\sigma)\).
  The radial term obeys the same energy bound.
  Conformal invariance and preimage area \(O(t)\) give the claimed \(L^1\) gradient estimate.
  The cutoff has zero derivative at the joining levels and vanishes on a neighborhood of \(K\), so no derivative of a merely continuous lift enters.
  The integer exponent satisfies \(300m_0-N-1\ge2N-301\), and Schwarz gives the common weight \(e^{-Nt}\) for either sign of the index.
  The dyadic sum of \(\sqrt{Nt}\,e^{-Nt}\) is bounded independently of the starting scale.
  The outer annular integral gives \(e^{j/N^2}\widehat f_N(j)\), with inner integral zero for \(j<0\).
  This proves (8) for one bounded function, including the empty transition case, without a restriction on \(N\sigma\).

### Compression and the conditional gap

The fixed lift has square-summable coefficients, so the coefficient at \(N\) after substitution is zero or tends to zero along \(N/b\to\infty\).
Subordination for a self-map fixing zero and multiplication by an analytic contraction give a row norm at most one.
Since \(1-\rho^j\le N(1-\rho)\) for \(0\le j\le N\), the off-diagonal row norm is uniformly \(o(1)\).
This justifies applying the estimate to the moving model lift at \(j=N\).
The actual lift enters only by its germ.
The integer difference is nonzero and its multiplier is exactly \(D(0)\rho^N/R\), so the modulus bound requires no upper bound for that integer.

The four Fourier differences in row order are \(b,2b-N,N,b\).
The second is negative eventually and all lie in the tested interval.
For the triangular matrix \(M\), \(M^*M\) has trace \(2|a|^2+|c|^2\) and determinant \(|a|^4\), giving the stated largest singular value.
Its lower limit is at least \(\varphi/R>1\), whereas the entrywise error costs \(o(1)\) in this fixed dimension.

For the last implication C965 v9 applies with \(q=4\), constant distinct parameters and \(h_b=[z^b]B\).
Its sign conclusion holds eventually and its single extracted map is odd since \(X=-X\) and \(2(R-1/R)<2\).
Under uniqueness this is \(F\).
For each fixed integer \(k\) the resulting agreement gives \(N>kb\) eventually on the same subsequence, exactly the required divergence.
All the means are nonnegative by Jensen, so failure of a uniform positive lower bound would give the excluded sequence.

### Source scope and limits

I checked [DLMF 17.8.1](https://dlmf.nist.gov/17.8#E1) with [17.2.4–6](https://dlmf.nist.gov/17.2#E4) for the bilateral product and [20.5.1](https://dlmf.nist.gov/20.5#E1) for the sine product.
The bilateral base has modulus strictly between zero and one off the origin and equals the square of the Jacobi nome.
[DLMF 20.7.6–10](https://dlmf.nist.gov/20.7#E6) gives the related additive identities, which I also checked in the [retained 1.2.8 edition](../../literature/pdf/Nat26/section-20-7-20261103.html#E6).
The two multiplicative identities here have complete local proofs.

The pre-assessment texts of C965 v9 and C345 v915 match the hashes in R2582 and R1532 respectively.
I used R2582 for the established extraction theorem and checked the application, including the common subsequence and oddness.
I used R1532 for the cited theta transformations, disk geometry, lifting, Poisson, Green and change-of-variables inputs at their recorded scope.
The changes to the model, punctures and final compression were checked here.
I also checked the relevant bindings and source passages of R1477, R1504, R1505, R1512, R1529 and R1531.
C147 v201 now gives the BR10 attribution identified by R1477, and the normalization is proved locally.
I accept the classical inputs at statement and applicability depth, including the four source units below.
I found no unresolved source dependency or attribution issue for these arguments.

I did not re-audit the original external proofs, unrelated portions of earlier Claims, earlier computational certificates or the history of the supplied initial coefficients.
The finite coefficient check establishes the two displayed lists independently of their discovery.
This finding establishes neither a numerical bound for \(R\) nor uniqueness for either set.
It makes no assessment for moving parameters in (2) or for completion of Lehmer's problem.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0965_v13.md#statement) | Both fixed sets, the two quotients, rational exclusion, (2) and the additional hypotheses for the uniform gap. |
| [Finding](#finding) | [Products](../../claims/Yin_C_G0965_v13.md#products) | Period blocks, logarithmic recurrence and both integer lists through degree 29. |
| [Finding](#finding) | [First quotient](../../claims/Yin_C_G0965_v13.md#first) | Divisors, inversion, coincident classes, doubling, all signs in (3)–(5) and the four omissions. |
| [Finding](#finding) | [Second quotient](../../claims/Yin_C_G0965_v13.md#second) | Even and odd series, Cayley parameters and zero-free factors in (6). |
| [Finding](#finding) | [Rational obstruction](../../claims/Yin_C_G0965_v13.md#rational) | Rational descent, parity, reversal, both torsion arguments and finite disagreement under substitution. |
| [Finding](#finding) | [Heights](../../claims/Yin_C_G0965_v13.md#height) | Zero sums of exponents, differing bases, real arguments, lattice tails and uniform integrability. |
| [Finding](#finding) | [Coefficient transfer](../../claims/Yin_C_G0965_v13.md#transfer) | All steps of (8)–(9), repeated and boundary zeros, estimates, both loop cases, continuous lift, cutoff and Fourier errors. |
| [Finding](#finding) | [Final compression](../../claims/Yin_C_G0965_v13.md#corner) | Fixed lift, moving indices, integer coefficient, negative index and strict norm contradiction. |
| [Finding](#finding) | [Integral series criterion](../../claims/Yin_C_G0965_v9.md#statement) | Fixed distinct parameters, unit sign, joint subsequence for all fixed orders and symmetry. |
| [Finding](#finding) | [Original indices](../../claims/Yin_C_G0965_v9.md#compression) | Leading sign and bounded prefixes on multiples of the leading order. |
| [Finding](#finding) | [Single map](../../claims/Yin_C_G0965_v9.md#series) | Diagonal extraction, signs and continuation through the disk cover. |
| [Finding](#finding) | [Oddness](../../claims/Yin_C_G0965_v9.md#uniqueness) | First difference estimate (11) applied to reflection in a symmetric target. |
| [Finding](#finding) | [Theta series](../../claims/Yin_C_G0345_v913.md#theta) | Bilateral convention and (3)–(4) specialized at the eighth root and the indicated disk variable. |
| [Finding](#finding) | [Fatou normalization](../../claims/Yin_C_G0147_v201.md#poles) | Only the primitive reduced denominator paragraph for an already rational integral series. |
| [Finding](#finding) | [Rotation comparison](../../claims/Yin_C_G0345_v912.md#product) | Negation of roots of order divisible by four as a comparison only. |
| [Finding](#finding) | [Puncture coordinate](../../claims/Yin_C_G0345_v905.md#cover) | Deck group of a puncture, logarithmic coordinate and resulting density, independently of symmetry. |
| [Finding](#finding) | [Subordination](../../claims/Yin_C_G0345_v914.md#compression) | Hardy contraction and coefficient row estimate for composition fixing zero. |
| [Finding](#finding) | [Transfer setup](../../claims/Yin_C_G0345_v915.md#goal) | Based germ, required circle approximation, multiplicities and normalization. |
| [Finding](#finding) | [Modular bound](../../claims/Yin_C_G0345_v915.md#height) | Sine product, reduced lattice and bound (5) with the real-axis extension checked here. |
| [Finding](#finding) | [Source metric](../../claims/Yin_C_G0345_v915.md#metric) | Successive slit derivative, embedded radius and integrated excess (6)–(7). |
| [Finding](#finding) | [Lift comparison](../../claims/Yin_C_G0345_v915.md#distance) | High-order contact, radial path and cusp bounds (8)–(10) for the new target. |
| [Finding](#finding) | [Analytic majorant](../../claims/Yin_C_G0345_v915.md#derivatives) | Blaschke compensation, common truncation and Poisson estimate (11). |
| [Finding](#finding) | [Boundary cuts](../../claims/Yin_C_G0345_v915.md#caps) | Both selections, cost of (12) and normalized conformal radius. |
| [Finding](#finding) | [Separation](../../claims/Yin_C_G0345_v915.md#separation) | Reverse marking estimate, averaging and component closures in (13)–(15). |
| [Finding](#finding) | [Contours](../../claims/Yin_C_G0345_v915.md#loops) | Regular level, neighborhood estimates and uniform relative error (16)–(17). |
| [Finding](#finding) | [Topological extension](../../claims/Yin_C_G0345_v915.md#topology) | Two diameter cases, coordinate hyperplanes, null-homotopies and collars before cuts. |
| [Finding](#finding) | [Transition layers](../../claims/Yin_C_G0345_v915.md#energy) | Circular mean, truncated energy and conformal preimage bound (18)–(20). |
| [Finding](#finding) | [Fourier test](../../claims/Yin_C_G0345_v915.md#coefficients) | Smooth cutoff, power 300, uniform summation (21) and Green formula for both signs. |
| [Finding](#finding) | [Den09](../literature/Den09/Yin_U001.md#mahler-measure) | Total natural logarithmic measure with probability arclength. |
| [Finding](#finding) | [MV226](../literature/MV226/Yin_U001.md#mv226-kronecker-algorithm) | Kronecker for a monic integer reversal with nonzero constant term and roots in the closed disk. |
| [Finding](#finding) | [Bel17](../literature/Bel17/Yin_U001.md#bel17-u001) | Cyclotomic factorization and irreducibility over the rationals, giving the unit-exponent automorphisms. |
| [Finding](#finding) | [Hay59](../literature/Hay59/Yin_U001.md#hay59-u001) | Centered Jensen formula with multiplicities and circle zeros. |
| [Finding](#finding) | [Integral germ review](Yin_R_G2582_v1.md#finding) | Independent coverage of the v9 extraction, fixed-order quantifiers and oddness. |
| [Finding](#finding) | [Transfer review](Yin_R_G1532_v1.md#finding) | Modular identities and classical analytic sources for the adapted portions of v915. |
| [Finding](#finding) | [Normalization review](Yin_R_G1477_v1.md#finding) | BR10 Chapter 7, Corollary 1.2 and the local normalization in C147 v201. |
| [Finding](#finding) | [Cover review](Yin_R_G1504_v1.md#finding) | Scope of the local puncture argument in C345 v905. |
| [Finding](#finding) | [Covering sources](Yin_R_G1505_v1.md#finding) | Uniformization, lifting and metric source locators for spherical domains. |
| [Finding](#finding) | [Rotation review](Yin_R_G1512_v1.md#finding) | Separation and cyclotomic inputs in the earlier torsion comparison. |
| [Finding](#finding) | [Product review](Yin_R_G1529_v1.md#finding) | Theta product convention and boundary specializations in C345 v913. |
| [Finding](#finding) | [Composition review](Yin_R_G1531_v1.md#finding) | Littlewood subordination for an analytic disk map fixing zero. |
| [Finding](#finding) | [Nat26 edition](../literature/Nat26/readme.md#retained-selected-pages) | Section 20.7 of the retained edition, formulas (20.7.6)–(20.7.10) for comparison only. |
