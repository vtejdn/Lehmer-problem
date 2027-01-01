---
author: Yin
---

# Independent review of the simultaneous cyclotomic inequalities in C1038 v1

## Finding

I find the construction and all inequalities (1)–(3) valid for the same real reciprocal polynomial at every positive integer order and pair of powers.
The final comparison for irreducible integer polynomials establishes pairwise multiplicative independence across inverse pairs.
A joint reading of that comparison would be false, as the example below shows.
The random construction itself gives joint independence modulo torsion.
This review makes no decision on the integer Mahler measure problem.

I conducted this isolated review for Sheng Yin at `2027-01-01T18:56` UTC as a separate agent with no role in developing the proof.
I checked the entire working file [C1038 v1](../../claims/Yin_C_G1038_v1.md#statement) with SHA-256 `09D3C6D8E5379EF998D8B4D9D682D63417FECE71B74001437E1E3FB0A3603ED2`.
I formed my initial findings from the candidate and the necessary mathematical passages with assessment histories withheld.
I then checked the relevant input decisions, review bindings and local source evidence.
I received no proof-development discussion or author defense and used no earlier verdict to establish a step.

### Choice of parameters and frequencies

Fix \(0<\mu<1/10\).
The prime power estimates for \(\tau\) give \(\tau(j)\ll j^{1/100}\) with a finite absolute constant, and \(j/\varphi(j)\le 2^{\omega(j)}\le\tau(j)\), where \(\omega\) counts distinct primes.
Thus (4) holds also at \(j=1\).
One can fix \(Q,B,\delta\) first, then shrink \(\eta\) for all the inversion conditions and for \(8/\eta>2Q^2 BQ^\eta\).
For a fixed reduced pair an index \(i\) occurs only at \(t=i/u\) or \(t=i/v\).
The total assigned mass at \(i\) is therefore strictly below the prescribed mass, so the single-index remainder is positive.
Summing at \(i=kj\) gives the diagonal of (11), and \(t=lj\) is necessary and sufficient on the mixed side for the reduced ratio in (10).
The unsigned truncation errors are bounded by \(A+B\).
After division by \(M^{3/4}\) this controls the tail independently of \(T\), leaving finitely many convergent series for the choice of \(T\).
The absolute constant in (16) can be chosen before \(C_2,R\), so all instructions and low indices can be fixed before increasing \(d\).

The central binomial coefficient bound in C1036 v3 gives \(\vartheta(8P_0)\ge(8\log 2-o(1))P_0\) after removing higher prime powers at cost \(O(\sqrt{P_0}\log^2 P_0)\).
The dyadic upper bound in v10 gives \(\vartheta(P_0)\le4P_0\log 2\).
Consequently the number available divided by \(H\) grows at least as fast as a positive constant times \(d^{1/24}/\log d\), enough for every fixed list.
Each pair contributes zero to \(\sum u_p/p\) and \(2\lambda/H\) to \(d\sum u_p^2/p\).
All positions are distinct since each large prime exceeds the fixed indices, and the maximum amplitude is \(O_\mu(d^{-23/48})\).
The independent signs act on whole prime pairs, with at most four cosines per sign.
The squared multipliers sum to \(O_\mu(d^{-1/3})\), so pairing the 24 positions gives moment \(O_\mu(d^{-4})\).
The grid failure bound is \(O_\mu(d^2 d\,d^{-4})\), and the derivative is \(O_\mu(d^{39/48})\).
Interpolation and the finite \(O_\mu(d^{-1})\) low coefficients give uniform convergence to the constant density one, with each resulting density even and eventually between \(1/2\) and \(3/2\).

For \(M<P_0/(2R+2T)\) a different large prime or a low position opposite a large one would leave a large prime in the reduced ratio.
For a common prime the harmonic is \(pi/k\) on the diagonal with \(k\mid i\), and \(pj'\) off it with indices \(rj',sj'\) in the required order.
Equation (12) then gives \(k\lambda/i\) and \(-\lambda/j'\), respectively, counting each ordered term once.
Low positions alone cost \(O_\mu(d^{-1})\) in \(dT_{rs}\).
In the complementary range \(M>\max(R,T)\) eventually, so \(D_{rs}=0\) and any \(M\mid pi\) forces the unique large prime dividing \(M\).
This leaves at most two terms, even if the other position uses a different prime.
The resulting \(O_\mu(d^{1/24})\) is \(o(M^{3/4})\) uniformly.
For a single multiplier \(k<P_0\), divisibility reduces to \(k\mid i\) and the weights \(k/(pi)\) give exact cancellation within each instruction.
For \(k\ge P_0\) the scaled linear error divided by \(k^{17/20}\) is \(O_\mu(d^{25/48-17/30})=o(1)\).
This verifies both (13) and (14) for growing indices.

### Sampling and the linear constraints

Each interval has length between \(1/(3n)\) and \(1/n\), uniformly asymptotic to \(1/(2n)\), with conditional density at most \(3n\).
The real pair forces exponent zero in a torsion relation by absolute values.
For the remaining angles, conditioning on a coordinate with nonzero integer coefficient excludes each relation modulo a rational turn.
The union is countable and changing representatives only changes signs.
This excludes torsion and collisions for every power, including coincidences across unequal powers of a root or its inverse.
Strict monotonicity of the cosine gives an atomless trace by the same conditioning, so the trace can avoid the countable set of algebraic numbers.
The inverse pairs give a real monic reciprocal polynomial and the one exterior root contributes exactly \(\mu\) to its total logarithmic measure.

The radial logarithm for \(1/2\le\rho\le1\) is dominated in absolute value by a constant plus \(\lvert\log\|t\|\rvert\), using the squared chord identity of C1036 v9.
Smaller radii give a bounded logarithm.
Integer multiplication and translation preserve the circle integral, and the majorant has finite fourth moment.
The radial limit, symmetrization and cosine orthogonality therefore give the factor \(-(d-2)\) in the mean of \(N_k\) and the factors \(-2\) in both formulas for \(J_{rs}\) and its mean in (19).

For \(k\ge n\) the average density bounds the sum of the second and fourth moments by \(O(n)\).
For \(k<n\) only \(O(k)\) intervals meet the \(2/n\) neighborhoods of the grid.
On each, shifting by \(\log(k/n)\) leaves a bounded upper tail and a lower tail \(O(e^{-v})\) at depth \(v\), since the scaled density is \(O(n/k)\) and the chord is at least four times the circular distance.
In each remaining distance band of width \(1/n\) there are \(O(k)\) intervals with oscillation \(O(1/l)\) at distance at least \(l/n\).
Summing squares and fourth powers and expanding the independent centered sum proves (15).
The summable failure bound \(CK^{-4}\sum k^{-6/5}\) gives (16) with a universal \(K\).

In (17) the contribution to the mean from the low coefficients is \(\sum_{m\le R/k}(T_{km}/m)\sum_{l\mid m}\mu_{\rm M}(l)=T_k\), with both sides zero above \(R\).
The two real roots contribute \(k\mu+2\log(1-e^{-k\mu})\).
With (14) this gives (18) with the stated \(C_3\) independent of \(C_2,R\) once \(d\) is sufficiently large.
For \(j\le R\) inversion of the complete divisor sum gives \(C_2j^{9/10}\), dominating the \(O(C_3j^{86/100})\) error for a fixed sufficiently large \(C_2\).
For \(j>R\) the truncated sum costs at most \(C_2\tau(j)^2j^{9/10}\ll C_2j^{92/100}\), absorbed together with the other error by \(\mu\varphi(j)\gg\mu j^{99/100}\) for large \(R\).
The bound \(0\le T_k\le C_2 k^{9/10}\tau(k)\) together with (18) gives the stated error for \(W(k)\).
This proves (5) on one event of probability at least \(3/4\).

### Ordered products and the correction on one interval

The four circle signs for \(i\ne j\) contribute \(2K_{rs}\).
Completing the product of the average laws gives \(-4n^2T_{rs}\) before normalization and requires subtracting two copies of the independent same-interval kernel per index.
The actual same-index terms always include \(2U((r+s)t_i)\) and include \(2U((r-s)t_i)\) exactly when \(r\ne s\).
Their averages in expectation are \(o(1)\) uniformly by the zero mean, the uniform absolute integral bound and \(\|w-1\|_\infty=o(1)\).
The real pair against the circle gives \(2n(r+s)\mu\) with the same control of the averaged radial remainders.
For \(r>s\) the four real interactions have leading exponents \(r,r,s,-s\), and for \(r=s\) the two retained exponents are both \(r\).
Symmetry gives \(2M\mu+O_\mu(1)\) throughout since any nonzero exponent difference has magnitude at least one.
Division of the combined leading terms by \(d=2n+2\) gives exactly \(g_d(r,s)\mu\).

For an independent copy in the same interval, multiplication by \(M\) gives density at most \(3n(1+M/n)/M\) modulo one.
For \(M\ge n\) this suffices for the \(O(u)\) small-distance bound.
For \(M<n\) and \(r\pm s\ne0\) the other coordinate must land within \(u+M/n\) of an integer after multiplication by \(r\pm s\).
The averaged probability bound is \(O((u+M/n)\min(1,un/M))=O(u)\).
This gives uniform integrability of the logarithms.
At fixed powers lower truncation permits identifying the two sample points in the limit, giving the zero mean on the half circle for either nonzero multiplier.

For the equal-power difference the scaled chord has a bounded logarithmic mean after division by \(k/n\) for \(k<n\), by the same density and tail estimates.
For \(k\ge n\) the unscaled logarithmic mean is bounded.
At fixed \(k\), extracting \(\log(\pi k/n)\) integrates this constant exactly against two probability densities.
The rescaled densities converge uniformly to one and the remaining integral tends to \(2\int_0^1(1-v)\log v\,dv=-3/2\).
The subtraction therefore contributes \(\log n-\log k+3/2-\log\pi+o(1)\).
Replacing \(2n/d\) by one on the truncated logarithm costs \(O(\log(2n)/d)\).
Extending it past \(k=n\) costs at most \(\log M\).
The error in (20) tends to zero on every finite set of pairs and is \(O_\mu(1+\log M)\) globally, which proves the weighted supremum limit.

### Deviations and simultaneous choice

The two projections use \(h_j^{rs}\) and \(h_i^{sr}\) since \(K_{rs}(t,u)=K_{sr}(u,t)\).
The residual has zero conditional mean at either endpoint.
Jensen's inequality and the bounded product average density give \(\sum_{i\ne j}\mathbb E|R_{ij}|^4=O(n^2)\).
A singleton in the fourth-power expansion vanishes by conditioning.
At most four different indices remain, so fixing one factor leaves \(O(n^2)\) choices and the arithmetic mean bound on products gives \(O(n^4)\).
At fixed powers continuous lower truncation has vanishing oscillation on all rectangles.
The averaged squared truncation error is bounded by a constant times the squared circle \(L^2\) error, also after centering.
Thus the sum of residual second moments is \(o(n^2)\), and only identical and reversed edges can contribute to the variance.
Cauchy–Schwarz bounds the latter by the same sum.

For each sample the two projection terms sum to \(n(J_{rs}+J_{sr})-h_i^{rs}-h_i^{sr}\), up to centering and the common factor two from the four signs.
Each \(h_i\) is \(O(\log(2n))\) by integrating the tail bounded by \(\min(1,Cne^{-v})\) for large \(v\).
For \(s<P_0\) the high harmonics in \(J_{rs}\) have \(j=pi/s\ge P_0\), since \(s\mid i\).
Their total bound is \(O_\mu(Hd^{-23/48}/P_0)=O_\mu(d^{-25/48})\), in addition to the smaller low part.
For \(s\ge P_0\) at most two terms give \(O_\mu(d^{-23/48})\).
Interchanging the roles handles the second projection.
At fixed powers the divided variance is \(O_\mu(nd^{-50/48}+n^{-1}\log^2(2n))=o(1)\).
The divided fourth moments are bounded by constants times \(n^2d^{-100/48}\) or \(n^2d^{-92/48}\), respectively, plus \(O(n^{-2}\log^4(2n))\).
The other one-coordinate terms have total fourth moment sum \(O_\mu(n)\) by the average density and hence centered sum fourth moment \(O_\mu(n^2)\).
These estimates give (21) and (22) without assuming independence between the residual and projection sums.

At threshold \(cM^{3/4}\) the \(2M-1\) pairs at level \(M\) cost \(O_{\mu,c}(M^{-2})\) below \(P_0\) and \(O_{\mu,c}(d^{1/12}M^{-2})\) at or above it.
The upper tail is \(O_{\mu,c}(d^{-7/12})\).
The middle tail above a fixed cutoff is bounded by a constant divided by that cutoff, and (21) handles the finite remainder before the cutoff increases.
In the weighted supremum, (13) and bounded \(D_{rs}\) allow the factor \(4n^2/d^2\) to tend to one.
With \(\delta/4\) each for truncation and deviations, the two vanishing errors in the adjusted quadratic term and (20) fit inside the remaining \(\delta/2\).
The probability of (6) tends to one at each fixed \(\mu\), so its intersection with (16) and the probability-one conditions has positive probability for every sufficiently large \(n\).

### Inversion and all orders

At every order the inverted error from (6) is bounded by \(\delta \tau(j)(jM)^{3/4}\le \mu M\varphi(j)/16\).
The leading term inverts to \(g_d(r,s)\mu\varphi(j)\), with \(g_d\ge15(r+s)/16\) once \(d\ge16\).
The mixed ratio is invariant under common scaling, and the gcd scales linearly.
For \(j>1\) the magnitude of \(L_\eta(j)\) is a product of factors \(1-p^{-\eta}\) and \(p^{-(b-1)\eta}\) for \(p^b\) exactly dividing \(j\).
Using one factor \(1-p^{-\eta}\le\eta\log p\) controls the mixed loss and using two controls the diagonal loss for distinct prime divisors by \(8\eta\log^2 j\).
Both fit the stated margins by (4).
For \(j=1\) the mixed bonus is nonnegative, and for \(M\le Q\) it is at least \(B/2\).
For \(M>Q\) use \(\log M\le\mu M/2\), which together with (7) verifies (8).

The divisor transform of \(\log a\) is supported on prime powers since summing \(\log p\) over all prime powers dividing \(j\) recovers \(\log j\).
At \(j=p^b\) the diagonal loss is at most \(\log p\), admissible if \(\log p\le\mu k\varphi(j)/2\).
The exceptions satisfy \(k j^{99/100}\ll_\mu\log j\) and are finite.
For each, the combined term tends to \(7\log p\) as \(\eta\downarrow0\).
At \(j=1\) the bounded supremum of \(\log k-\mu k/2\) lets \(\log n\) absorb it and \(A\) uniformly.
Thus the diagonal lower bound \(k\mu\varphi(j)\) holds at every order.

The factorization of \(\Phi_j(X^r)\) uses precisely the orders \(l\) with \(l/\gcd(l,r)=j\), including \(rj\), each once by simplicity.
This gives strict positivity from (5).
For the pair products, the ordered inverse partners contribute \(W(a(r+s))\) and identical indices contribute \(W(a|r-s|)\) when \(r\ne s\), since all extracted powers have total log modulus zero.
The discriminant already excludes identical indices, so \(W(0)=0\) in (9) is solely a convention.
The two removed sets are disjoint by nontorsion.
Homogeneous cyclotomic factorization on all remaining pairs gives (9) with precisely one division by \(d\).
The removed leading term is \(2M\mu\varphi(j)/d\), and the rest is \(O_\mu(\tau(j)(2Mj)^{91/100}/d)\).
Here \(M^{91/100}\le M\) and \(j^{92/100}\ll\varphi(j)\).
The whole correction is therefore smaller than \(\mu M\varphi(j)/4\) for sufficiently large \(d\), simultaneously even when \(j,r,s\) grow.
This preserves (1) including the mixed bound at order one.
Multiplication by \(d\) recovers (2) and the complete primitive inequalities (3) and their mixed counterparts.
Summing the increments over divisors of a common power gives strict increase beyond the original exponent.
One can now decrease \(\mu\) along a sequence and choose increasing degrees, with no uniform threshold in \(\mu\) required.

### Source scope and the arithmetic comparison

I found adequate local source evidence for the stated uses.
I checked the recorded editions, statements and their applicability without undertaking new audits of the original publications.
Den09 v1 supplies Haar probability and the natural logarithm.
The root sum, including \(\log|a|\) and multiplicities, follows from Hay59, Part I, (1.2), with integrable boundary zeros and removal of any monomial at zero.
This uses the centered formula and boundary argument identified in the audit and avoids the defective electronic display.
The monic formulas in Smy08 v2 and the JT26 v1 convention as made explicit in the audit give ordered distinct pairs for the absolute discriminant and all cross pairs for the absolute resultant.
Bel17 supplies the primitive-root definition, divisor factorization and integrality, which persist on homogenizing.
The comparison with C983 v3 concerns expectations, and C1036 v10 states both complete comparisons and \(0<|P(1)|<1\).

For the prime tower of C147 v225 the unit has full degree at every indicated power.
The coefficient congruences lift one digit at a time since the root-power map on coefficients is an integral polynomial map reducing to coordinatewise Frobenius modulo \(p\).
This follows by expressing the elementary symmetric functions of the powered roots in the original elementary symmetric functions and reducing modulo \(p\).
Telescoping gives the modulus \(p^{i+1}\) from level \(i\) to \(h>i\).
The distinct minimal polynomials have different positive measures and taking the norm gives the lower bound \(d(i+1)\log p\).
For \(r=p^i,s=p^h\) the model gives a lower bound of \(dh\log p\ge d(i+1)\log p\) for the complete logarithmic resultant.
No congruence for the real model follows.

For the integer comparison, full algebraic degree under powering excludes collisions of conjugates and thus torsion quotients.
Smy08 gives the common positive absolute height \(m(P)/d\) of the conjugate units.
A torsion relation \(x^r y^s\) forces \(|r|=|s|\) by taking heights of \(x^r\) and \(y^{-s}\), since inversion preserves unit height and torsion factors have local modulus one.
Raising a nontrivial relation to the order of its torsion value would therefore identify equal positive powers of \(x\) and either \(y\) or \(y^{-1}\).
The two complete products \(\exp W_j(r)\) and \(\exp(dB_j(r,s))\) are absolute values of nonzero algebraic integers before taking logarithms.
Indeed their underlying products are invariant under every automorphism of the splitting field because the polynomial \(\Phi_j\) is integral and the inverse exclusions are invariant.
Mil22 gives the fixed field \(\mathbb Q\), so the products have absolute value at least one.
This proves nonnegativity in the integer comparison, with no strictness supplied by integrality alone.

The distinction between pairwise and joint independence in the last section is essential.
For example \(f(X)=X^3-6X^2+7X-1\) has signs \(-,+,-,+\) at \(0,1,2,6\), has no rational root, and has discriminant \(257\).
Its three positive roots \(a,b,c\) are units with \(abc=1\).
The Vandermonde product has square \(257\), so it is irrational and some automorphism changes its sign.
The transitive permutation group therefore contains an odd permutation and is \(S_3\).
Equality of two distinct ordered ratios would either identify two positive roots or imply that a middle root cubed equals \(abc=1\).
Thus all six ratios are distinct and form one orbit closed under inversion.
Their polynomial is monic, reciprocal and irreducible over the integers, and every positive power still has degree six by positivity and distinctness.
Yet \(a/b,b/c,c/a\) represent three different inverse pairs and multiply to one.
Thus the two-root argument in the final comparison has exactly the pairwise scope needed for the products.
This qualification leaves the joint conclusion for the sampled lists and all stated numerical inequalities intact.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Earlier comparisons](../../claims/Yin_C_G1038_v1.md#origin) | I checked the expectation quantifier and failure of the older complete model at one. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G1038_v1.md#statement) | I checked the root conditions, normalizations, all three inequalities, primitive increments and trace. |
| [Finding](#finding) | [Parameters](../../claims/Yin_C_G1038_v1.md#plan) | I checked (4)–(6) and the order of the fixed choices and limits. |
| [Finding](#finding) | [Primitive orders](../../claims/Yin_C_G1038_v1.md#inversion) | I checked (7)–(9), the prime power exceptions and both removed sets for all indices. |
| [Finding](#finding) | [Quadratic terms](../../claims/Yin_C_G1038_v1.md#profiles) | I checked the positive remainders, reduced ratios and uniform truncation in (10)–(11). |
| [Finding](#finding) | [Frequencies](../../claims/Yin_C_G1038_v1.md#density) | I checked the disjoint assignments, sign bound, linear cancellation and quadratic estimates (12)–(14). |
| [Finding](#finding) | [Samples](../../claims/Yin_C_G1038_v1.md#sampling) | I checked the laws, independence modulo torsion, trace and logarithmic mean. |
| [Finding](#finding) | [Single products](../../claims/Yin_C_G1038_v1.md#linear) | I checked the uniform moments, low coefficients and both order ranges in (15)–(18). |
| [Finding](#finding) | [Means](../../claims/Yin_C_G1038_v1.md#means) | I checked (19)–(20), the ordered counts, independent copies, constant and weighted errors. |
| [Finding](#finding) | [Deviations](../../claims/Yin_C_G1038_v1.md#deviations) | I checked both projections, conditional centering and the fixed and uniform estimates (21)–(22). |
| [Finding](#finding) | [One choice](../../claims/Yin_C_G1038_v1.md#simultaneous) | I checked the infinite union, intersection of events and diagonal sequence. |
| [Finding](#finding) | [Integer scope](../../claims/Yin_C_G1038_v1.md#limits) | I checked the two-root argument, its limit for three roots and the complete integer products. |
| [Finding](#finding) | [C983 v3](../../claims/Yin_C_G0983_v3.md#statement) | I compared the expected product bounds in (1) only. |
| [Finding](#finding) | [C1036 v9](../../claims/Yin_C_G1036_v9.md#statement) | I checked the total measure convention for a polynomial with circle zeros. |
| [Finding](#finding) | [C1036 v9](../../claims/Yin_C_G1036_v9.md#average) | I checked the radial majorant, zero mean and logarithmic tails. |
| [Finding](#finding) | [C1036 v9](../../claims/Yin_C_G1036_v9.md#moments) | I checked the residual moment counting used through v10. |
| [Finding](#finding) | [C1036 v10](../../claims/Yin_C_G1036_v10.md#statement) | I checked the distance conventions and the comparison with (1) and (4). |
| [Finding](#finding) | [C1036 v10](../../claims/Yin_C_G1036_v10.md#frequencies) | I checked the prime interval estimate at the new scale. |
| [Finding](#finding) | [C1036 v3](../../claims/Yin_C_G1036_v3.md#primes) | I checked the binomial estimates for the lower and dyadic upper bounds. |
| [Finding](#finding) | [C1036 v10](../../claims/Yin_C_G1036_v10.md#means) | I checked the counts and (12) with interval scale \(n\) and no exceptional intervals. |
| [Finding](#finding) | [C1036 v10](../../claims/Yin_C_G1036_v10.md#large) | I checked the asymmetric conditional means and fourth moment count. |
| [Finding](#finding) | [C147 v225](../../claims/Yin_C_G0147_v225.md#tower) | I checked the unit and degree assumptions for the comparison. |
| [Finding](#finding) | [C147 v225](../../claims/Yin_C_G0147_v225.md#proof) | I checked the modulus and normalized numerical threshold in (9). |
| [Finding](#finding) | [C911 v1](../../claims/Yin_C_G0911_v1.md#digits) | I checked the coefficient iteration in (3) used for that threshold. |
| [Finding](#finding) | [C345 v206](../../claims/Yin_C_G0345_v206.md#congruence) | I checked the adjacent matrix congruence by the rotation count and exterior powers. |
| [Finding](#finding) | [Bel17 U001](../literature/Bel17/Yin_U001.md#bel17-u001) | I checked the audit of the 2017 notes on pages 3 and 6–7 for the primitive factors and Theorem 7. |
| [Finding](#finding) | [Smy08 U001](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I checked the v2 absolute height, positivity for nontorsion units and the degree factor. |
| [Finding](#finding) | [Mil22](../literature/Mil22/readme.md#finite-splitting-field) | I checked the recorded 2022 book statements on splitting fields, fixed fields and conjugate orbits on pages 31, 37 and 42–46. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the preprint v1 integral convention in Section 1. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the local deduction of the root sum and the attribution boundary. |
| [Finding](#finding) | [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the recorded TIFR centered formula (1.2) and treatment of boundary zeros on pages 3–4. |
| [Finding](#finding) | [Smy08 U003](../literature/Smy08/Yin_U003.md#smy08-discriminant-separation) | I checked the discriminant convention in Section 9 of v2. |
| [Finding](#finding) | [JT26 U001](../literature/JT26/Yin_U001.md#polynomial-conventions) | I checked the monic specialization of the resultant convention in the v1 audit. |
