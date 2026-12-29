---
author: Yin
---

# Independent review of additive generation by large Hankel determinants

<a id="finding"></a>
## Scope and conclusion

At 2026-12-29T18:52 UTC I found the full statement and argument of [C986 v10](../../claims/Yin_C_G0986_v10.md#statement) valid at SHA-256 9B48BE2E64485270C6614DFD5A985DC10E0643498D9E46E79C904C82B4CDF57D.
I worked for Yin as an isolated reviewing agent with no role in developing the proof.
I reported my first findings from the supplied text and necessary mathematical inputs before consulting prior assessments, reviews or source inspections.
I then checked the decisions, earlier evidence and applicability of the inputs below.

Along every sequence satisfying the stated hypotheses, each permitted prime set eventually admits one set of distinct summands that works for all targets in \(\mathcal B\) at once.
The determinant error is uniform over the chosen summands, and the order \(d\log d\) is necessary for the subset assertion.
The intermediate sampling assertion allows the qualifying points to depend on the polynomial, translate, scale and restrictions.

## Sampling after translation and two exclusions

The unit end coefficients give integral continuation from the first \(d\) entries, and reciprocity makes the numerator vanish in degrees at least \(d\).
Its lower coefficients depend on those entries by a unit triangular map since \(P(0)=1\).
At each prime the chosen distinct factors have total degree at most \(d\), so polynomial remaindering followed by integer remaindering across primes gives every tuple of field values.
The shift multiplies each image by \(z^{-1}\), hence preserves the kernel, with equality by unimodularity.
This keeps the hypotheses of the slope estimates on every kernel of index \(m\).
In particular \(b=\exp(h_N+\rho_N)\le d^{1/2+o(1)}\) since the Gram estimate gives \(h_N\le(1/2+o(1))\log d\) and \(\rho_N\le dh_N/(N-d)=o(\log d)\).
The lower cube count therefore gives \(\log\#\mathcal B\ge(3/2-o(1))d\log d\) without requiring bounded \(\mu\).

Write \(A=1.05\), \(\tau=1/(A\log d)\) and \(b_i\) for the number of distinct forbidden values in field \(i\).
The sums of \(b_i/q_i\) and \(b_i q_i^{-1+\tau}\) are at most \((2\log A+o(1))d\) and \((2e\log A+o(1))d\) by the degree split in v9.
In particular the large linear factors above \(d^A\log d\) contribute at most \(2d^{A+1}(d^A\log d)^{-1+\tau}=o(d)\), even for arbitrarily large primes.
The square sum is \(o(d)\) and \(b_i/q_i\le2/3\), so \(\nu=\prod_i(1-b_i/q_i)\ge\exp(-(2\log A+o(1))d)\).
The empty list gives \(\nu=1\).

One can take \(c_0=0.40\) and \(c_1=0.43\) since \(2(e+1)A\log A<0.391\) and \(c_1<0.45\).
The independent boundary mass divided by \(\nu\) is at most \(\exp(d(2(e+1)\log A-c_0/A+o(1)))\), exponentially small.
Each stopped branch adds one field to a retained branch.
Counting each choice of values separately gives at most \(2d^{A+1}d^{c_0d}\prod_i(1+b_i/q_i)\) boundary cosets, since the weight \(1/m\) of each retained coset exceeds \(d^{-c_0d}\).
The intersections at a fixed subset of fields are disjoint over the different choices there.

Subtracting \(w\) translates each coset within \(V\) and leaves the dual of its kernel unchanged.
After normalizing \(F(w+\cdot)\) on \(aK\), the real interpolation square and the Gaussian absorption in v9 use \(s/(aU)\le1/\sqrt d\).
The dual shift only introduces a phase of modulus one, and differentiation still gives the complex displacement \(-\mathrm i s^2\omega\) of the moment argument.
For \(m\le d^{c_1d}\), \(s/(m^{1/d}b)\ge d^{0.52-o(1)}\) uniformly because \(a\ge1/4\) and \(t\ge d^{-0.05}\).
Thus the nonzero frequencies give the error in (6) of v9, summable over these cosets with extra factor at most \(\prod_i(1+b_i/q_i)=e^{O(d)}\).
For larger \(m\), (7) of v9 gives at most \(d^{-c_1d+o(d)}\) per coset, leaving \(d^{-(c_1-c_0)d+o(d)}\) even after summing and dividing by \(\nu\).
Nonnegativity of the squared polynomial permits the stopped expansion for both moments.

The averaged square has degree at most \(2k\) in \(t\) and value one at zero.
The squared nodes of v9 give a common \(t\in[\eta,1]\) with average at least \(e^{-18k\sqrt\eta}\) for \(\eta=d^{-0.05}\).
The margin \(taU/2\) costs \(\pi L_0^2 d/16\) in a quarter of the Gaussian exponent outside \(aK\), so a fixed large \(L_0\) suffices.
For \(k\ge1\) the threshold leaves the factor \(1-e^{-42k\sqrt\eta}\gg d^{-0.025}\), while the constant case uses the restricted mass directly.
Summing over the full lattice of centers uses width \(2s_0/a\), whose ratio to \(s\) is \(2/(ta)\).
Dividing the qualifying mass \(e^{-O(d)}\) by the upper bound \(2(2/(ta))^d/\#\mathcal B\) on each weight gives at least \(d^{(1.45-o(1))d}\) points, sufficient for (1).

## The product estimate and prescribed sums

The Vandermonde factorization gives \(D\) as a fixed nonzero constant times the product of the linear forms, also on the complexification.
In the partial fractions the denominators have product of modulus \(\lvert\operatorname{disc}P\rvert\), and inversion permutes the roots.
Thus \(H\) is the absolute resultant without any hypothesis on powers.
The numerator one gives \(M>0\) after rescaling, so no factor vanishes at \(x_*\).

The signed sums in polarization lie in \(dK\), giving the bound \(Md^d/d!\) on the real multilinear form.
Expansion on the two real vectors \(w/\epsilon,x_*\) then bounds the monic quotient on the complex circle of radius \(r=\sqrt\epsilon\) by \(e^d(\epsilon+r)^d\).
Applying the root formula to the quotient at \(rz\) subtracts \(d\log r\) from the logarithmic mean to give the sum of the positive root logarithms at scale \(r\).
Each exceptional root contributes at least \(\tfrac14\log(1/\epsilon)\), proving the stated count.
The interval of length \(h\) lies in \((0,1-\epsilon]\) eventually, and its intersection with either disk of radius \(e^{-v}\) has length at most \(2e^{-v}\).
Integration bounds the expectation of each exceptional negative part by \(\log(2/h)+1\), including a possible zero on the interval.
The other factors cost \(O(h+\epsilon^{1/4})\) each.
The total expected loss is \(o(d)\) uniformly, so the two real determinants have product at least \(M^2e^{-o(d)}\) somewhere in the required translate.

For nonzero integral \(y\), irreducibility gives \(H(y)>0\).
Eventually the Hankel entries lie in the given window, so for \(y\in\mathcal B\) the row volume bound yields at most \((5/2)d\log_2 d\) distinct prime divisors, leaving room to add them and 2.
Multiplication by the numerator is invertible modulo \(P\bmod p\) exactly when its image is nonzero at every distinct factor, including in the case of repeated factors.
Avoiding \(0,Q_y\) therefore works for both summands.
The sole possible field of order two comes from \(z+1\), where the values coincide by the kernel condition.
When present, the parity functional is onto by the numerator one, and every odd determinant has nonzero parity.

For a prescribed \(0\ne y\in\Lambda_0\) with \(\|y\|_\infty\le\epsilon U\), the translate \(y/2+(1-\epsilon)K\) and its reflection under \(u\mapsto y-u\) lie in \(K\).
The product test has degree \(2d\), so the loss in (1) is \(o(d)\) in logarithms.
Bounding either determinant above by \(M\) proves the individual lower bounds for every qualifying ordered pair.
Distinct sampled \(u\) give distinct ordered pairs \((u,y-u)\), preserving the full count in (1).
In the free initial coordinates the \(d\) shifts of a nonzero integral solution have index \(H\).
The joint subgroup contains the shifts of both \(u\) and \(y\), and their indices are coprime by (2).
This proves generation without bounding the shifts or requiring coprimality between the two summands.
For a free sum the same prime count allows exclusion of all factors of the first determinant when choosing the second.

## A single set for all targets

The finite covering estimate (6) of v7 applies to the full lattice at index one without its later asymptotic restrictions.
The bound on \(b\) gives radius \(d^{3/4+o(1)}\), so the radius for \(\Lambda_0\supseteq2\Lambda\) is \(o(W)\).
Rounding a segment of steps at most \(W/2\) costs at most twice that radius per step.
This proves generation by the short vectors and the bound \(\lceil4U/W\rceil\) on their number for targets in \(\Lambda_0\cap2K\).

Replacing a column of a maximum volume tuple multiplies its volume by the modulus of the corresponding coordinate.
Thus the short vectors have coordinates at most one in modulus, and the integral minors of a lattice basis give \(m\le(\sqrt N W)^d\).
Each cyclic quotient of order \(n_j\) needs at most \(1+\log_2 n_j\) binary classes, whose lifts can be centered by subtracting integer combinations of the tuple.
Descending the chain uses each class occurrence at most once and costs at most \(\log_2 m\) in each coordinate, also for the empty chain at \(m=1\).
The residual integer coordinates are \(O(d\log d)\).
Since \(2^{\lfloor\log_2 d\rfloor}>d/2\), the top digit needs only \(O(\log d)\) copies of either sign per coordinate.
Every list entry has norm at most \(dW\le U/\log d\).

If needed, one odd determinant supplies the other parity class and subtraction leaves a target in \(2K\).
For each fixed list occurrence, each previous summand excludes at most two ordered pairs and the diagonal excludes at most one.
The supply in (2) exceeds this loss uniformly throughout the list.
Using both members of each selected pair preserves every required subset sum, including zero by the empty subset.
The same segment argument generates \(\Lambda\) from \(\mathcal B\), and \(2^{\#\mathcal A}\ge\#\mathcal B\) proves the lower bound.

## Evidence and limits

The mathematical texts of C986 v5, v6, v7 and v9 before assessment match the digests in [R2723](Yin_R_G2723_v1.md#finding), [R2724](Yin_R_G2724_v1.md#finding), [R2725](Yin_R_G2725_v1.md#finding) and [R2727](Yin_R_G2727_v1.md#finding).
Their selected decisions cover the inputs used here.
I checked the underlying recurrence, slope and Gaussian interfaces at the scopes below and found no unresolved premise.
The recorded prime count at modulus one gives both the reciprocal prime estimate by partial summation and \(\pi(d^{1.05})<d^{1.05}/2\) eventually.
The recorded one-variable formula permits roots on the circle, and the interpolation formula permits evaluation outside the real grid.
I found the source evidence adequate for these uses without rereading the original publications, auditing their proofs or repeating the entire reviews of earlier Claims.
This review covers the intermediate Claim only.
It gives no unit determinant in the bounded set, no bound on partial sums, and no resolution of the length criterion or Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Generation](../../claims/Yin_C_G0986_v10.md#statement) | All stated sequences, arbitrary prime sizes, uniform determinant error, one set for all targets, lattice generation and optimal order. |
| [Finding](#finding) | [Sampling](../../claims/Yin_C_G0986_v10.md#sampling) | Every translate and allowed scale, up to two exclusions, all degrees through \(2d\), constants and count in (1). |
| [Finding](#finding) | [Pairs](../../claims/Yin_C_G0986_v10.md#pairs) | Parity, nonzero small sums, prime budget, all parts of (2), shift indices and free sums. |
| [Finding](#finding) | [Product](../../claims/Yin_C_G0986_v10.md#product) | Complex circle bound, exceptional roots, two signs, integration and uniform loss. |
| [Finding](#finding) | [Digits](../../claims/Yin_C_G0986_v10.md#digits) | Covering, short basis of a sublattice, finite quotient, centered lifts, integer residuals and list size. |
| [Finding](#finding) | [Assembly](../../claims/Yin_C_G0986_v10.md#assembly) | Both parity cases, distinctness, subset sums, generation, counting lower bound and limits. |
| [Finding](#finding) | [Sampling input](../../claims/Yin_C_G0986_v9.md#statement) | Recurrences, hypotheses (1), sampling inequality (3) and lower count at \(U=d^2\). |
| [Finding](#finding) | [Invariant kernels](../../claims/Yin_C_G0986_v9.md#lattice) | Growth (4), joint surjectivity, shift and slopes (5). |
| [Finding](#finding) | [Moments](../../claims/Yin_C_G0986_v9.md#moment) | Normalization, polynomial absorption, translated dual expansion and both index ranges in (6) and (7). |
| [Finding](#finding) | [Density](../../claims/Yin_C_G0986_v9.md#density) | Ordinary, tilted and square sums at \(A=1.05\). |
| [Finding](#finding) | [Truncation](../../claims/Yin_C_G0986_v9.md#sieve) | Stopped branches, independent mass, relative and additive errors in (9) and (10). |
| [Finding](#finding) | [Interpolation](../../claims/Yin_C_G0986_v9.md#interpolation) | Squared nodes, extrapolation and common scale in (11) and (12). |
| [Finding](#finding) | [Counting](../../claims/Yin_C_G0986_v9.md#cube) | Tail, threshold, degree zero and the bound on each point's weight. |
| [Finding](#finding) | [Lattice setting](../../claims/Yin_C_G0986_v7.md#setting) | Initial coordinates, shift, parameters and finite scope of (1). |
| [Finding](#finding) | [Translated masses](../../claims/Yin_C_G0986_v7.md#gaussian) | Equation (4) at index one and \(r=1\) for covering. |
| [Finding](#finding) | [Covering](../../claims/Yin_C_G0986_v7.md#covering) | Equation (6) and subdivision with lattice endpoints. |
| [Finding](#finding) | [Prime test](../../claims/Yin_C_G0986_v7.md#primes) | Multiplication criterion for every prime, independent of the range in (8). |
| [Finding](#finding) | [Linear factors](../../claims/Yin_C_G0986_v6.md#covariance) | Factorization with no prescribed zeros and complex linear extension. |
| [Finding](#finding) | [Polarization](../../claims/Yin_C_G0986_v6.md#polarization) | Signed identity at zero for the degree \(d\) determinant. |
| [Finding](#finding) | [Length criterion](../../claims/Yin_C_G0986_v5.md#statement) | Comparison with the open upper bound (1) only. |
| [Finding](#finding) | [Cube count](../../claims/Yin_C_G0986_v5.md#cube) | Lower bound (4) with no prescribed zeros. |
| [Finding](#finding) | [Recurrence](../../claims/Yin_C_G0986_v1.md#count) | Integral continuation and free initial entries. |
| [Finding](#finding) | [Hankel matrix](../../claims/Yin_C_G0986_v4.md#identity) | Ordinary Vandermonde factorization only. |
| [Finding](#finding) | [Partial fractions](../../claims/Yin_C_G0986_v4.md#example) | Numerators of degree below \(d\) and absolute resultant. |
| [Finding](#finding) | [Volume](../../claims/Yin_C_G0986_v2.md#growth) | Upper estimate, decreasing increments and expansion of the shift. |
| [Finding](#finding) | [Slope spread](../../claims/Yin_C_G0986_v2.md#spread) | Irreducibility on an invariant finite-index lattice. |
| [Finding](#finding) | [Duality of slopes](../../claims/Yin_C_G0986_v2.md#restriction) | Reversal and negation of the extreme slopes. |
| [Finding](#finding) | [Jumps](../../claims/Yin_C_G0926_v1.md#statement) | Equation (1) without a normality hypothesis. |
| [Finding](#finding) | [Gaussian duality](../../claims/Yin_C_G0926_v5.md#duality) | Periodization, translation, differentiation and centered maximum. |
| [Finding](#finding) | [Gaussian determinant](../../claims/Yin_C_G0926_v8.md#determinant) | Bound (B) for the positive scalar shapes on the kernel and its dual. |
| [Finding](#finding) | [Interpolation formula](../literature/Nat26/readme.md#lagrange-interpolation-attribution-20261012) | DLMF 1.2.8, (3.3.1) and (3.3.2), distinct nodes in v9. |
| [Finding](#finding) | [Prime count](../literature/Ked07/Yin_U001.md#siegel-walfisz) | Spring 2007, Theorem 4, p. 3, at modulus one for the density and optional full prime interval. |
| [Finding](#finding) | [Root formula](../literature/Den09/Yin_U001.md#mahler-measure) | arXiv:0905.0604v1, Section 1, total logarithmic mean of a scaled univariate polynomial including circle zeros. |
