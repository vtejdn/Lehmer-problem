---
author: Yin
---

# Independent review of phase corrections on prime-power torsion fibers

<a id="finding"></a>
## Whole-proof finding

**The fixed v4 argument supports (F), (G) and all the stated consequences at their respective scopes.**
I found no blocking mathematical defect or unresolved proof input.
The count concerns distinct inputs for one scaled output, with arbitrary witnesses.
The lower bound for the number of outputs of exact minimizers also needs a pointwise saving.
The proof gives that saving for consecutive powers through \(k\ge2\).
Even when (A) supplies an absolute coefficient, the counting constants can depend on the unit.
This finding makes no Claim or Task decision.

At 2026-12-12T20:31 UTC I completed the review for Sheng Yin as a separate Codex reviewer with no role in developing the proof and no proposer discussion or defense.
I examined the [whole v4 candidate](../../claims/Yin_C_G0927_v4.md#statement), working-file SHA-256 `6D3C88D95EBD001ED5E372D6D4DEC9C69712CBAAE7F7546DC94C0BF799B1B85D`, including all sections through [the limitations](../../claims/Yin_C_G0927_v4.md#scope).
I worked through the required premises in their mathematical texts before consulting earlier project review findings.
I then compared [R1506](Yin_R_G1506_v1.md#finding), [R1507](Yin_R_G1507_v1.md#finding) and [R1518](Yin_R_G1518_v1.md#finding) on the interfaces below.
The first two concern earlier file contents, so I checked the present v1 and v2 interfaces directly.
The [congruence review](Yin_R_G1126_v1.md#finding) and [coefficient review](Yin_R_G0562_v1967.md#finding) agree on the digit gain used here.
For v3 I inspected (A) and its proof at SHA-256 `45A17687B4D71AEBCFB1D70B42F2D26777C1521666F4F91EDEDD2B801DD0D3D6`, matching R1518.
After the [v3 decision](../../claims/Yin_C_G0927_v3.md#decision-finite-phase-correction) was appended, removing the assessment and its separating blank line in memory recovered that digest.
No other v3 estimate is needed.

### Recurrences and loss of order

Full degree makes each powered conjugate list complete without repetitions.
After raising the roots to any positive power \(r\), the respective irreducible polynomials have distinct total logarithmic measures \(ar\mu\) for \(a\in A\cup\{b\}\), and zero for the root one.
This gives separation across factors as well, excludes torsion roots of \(Q_0\) and gives \(\sigma=\mu\sum_{a\in A}a\).
The unit endpoints allow unique extension in both directions, so initial coordinates identify each group with its full torus and the shift with an integral automorphism.
The observation at \(j\ge0\) pairs these coordinates with \(X^j\) reduced modulo the recurrence polynomial.
In particular the source multiplication map is onto with fiber size \(p^{sd}\), including size one at \(s=0\).

A common multiple \(L\) of the three orders modulo \(p^2\) works even with repeated residue roots.
For \(B=S^L\), the identity \(Q_0(X)(X^L-1)\in(Q)\) puts \(w=(B-I)z\) in \(X_{Q_0}\).
Only \(w\) needs to have \(p\)-power order.
In the binomial expansion of \(\sum_{i<m} B^i\) on this latter torus the coefficient of \((B-I)^j\) is \(\binom m{j+1}\).
Division by \(m\) over \(\mathbb Q_p\) gives constant term one and valuation at least \(2j-v_p(j+1)\ge j\) for each matrix term with \(j\ge1\).
Thus the normalized sum is invertible over \(\mathbb Z_p\), including at two.
Reducing the resulting identity on finite torsion proves (1), the exact exponent \((t-v_p(m))_+\) and periodicity with period \(Lp^t\) even with an irrational constant component.

On \(X_{Q_0}\) no eigenvalue of \(B\) equals one.
On \(X_{P_b}\) both \(B-I\) and \(H(S)\) are nonsingular on real initial coordinates.
For such an integral matrix the adjugate bounds the drop in order exponent by the valuation of its determinant.
Applying this first to \(z'=(B^m-I)z\in X_{Q_0}\) under \(B-I\) gives (2), allowing \(z'=0\).
For a sum as in (3), \(H(S)w=H(S)(B-I)y\) has order dividing that of \(w\) and exponent at least \(r-\kappa_b\).
The sum is killed by \(p^s\), proving (3) without any assumption of an integral direct sum of the two kernels.

### Spanning, complete periods and differencing

I checked [v2's spanning proof](../../claims/Yin_C_G0927_v2.md#span) for the full v4 range of \(A,b,\mu\).
For the matrix \(C\) of multiplication by \(X\) modulo \(Q\), take \(r\) with \(C^r\equiv I\bmod 3\).
For each \(0\le a<r\), evaluation of the first \(m_Q\) columns at indices \(a+rn\) gives a Vandermonde matrix in the powered roots times nonzero row factors.
Write \(s_a\) for the finite 3-adic valuation of the original integer determinant.
For a primitive integral normal row some scalar reading on these columns has valuation at most \(s_a\) by the adjugate.
In the binomial interpolation the \(i\)-th summand has coefficient valuations at least \(i-v_3(i!)\ge i/2\).
Consequently the series converges on the closed disk and the last coefficient of maximal absolute value has index at most \(2s_a\).
Dividing by a linear factor at a root lowers that index by one since the former last maximal coefficient strictly dominates its tail in the preceding quotient position.
Index zero permits no root.
This gives \(K_Q=\sum_{a<r}2s_a\) for homogeneous hyperplanes, which suffice for spanning.
The auxiliary prime three is independent of the prime of the fiber.

For \(p^t\le\sqrt N\) put \(h=\lceil t/2\rceil\).
The increment \(w'\) has exponent \(t-h\le h\), and \(B^{p^h}-I\) on \(X_{Q_0}\) is divisible by \(p^h\) by the same matrix sum.
Thus \(w'\) is fixed by the translating shift.
Averaging a full period over its \(p^{t-h}\) translates leaves only indices with \(w'_j=0\), by the geometric sum.
If a window of fixed length \(W>K_Q\) has more than \(K_Q\) zeros, their offset columns contain a nonsingular square submatrix.
Any real lift of the shifted initial row pairs integrally with each of its columns.
The shifted point in \(X_Q\) still has order \(p^{t-h}\), so the adjugate forces \(t-h\le a_W\).
The maximum defining \(a_W\) is over a finite nonempty set.
Once \(t-h>a_W\), cyclic averaging over window starts and discarding the final incomplete period bound the modulus by
\[
                     K_Q/W+2Lp^t/N\le K_Q/W+2L/\sqrt N.
\]
Choosing \(W\) before the thresholds on \(t,N\) suffices.

The induction covers the whole remaining range \(T/2<t\le aT\), \(T=\log_p N\), whether or not a period fits.
For fixed \(R\) the boundary cost is at most \(2R L N^{-3/4}\).
Cauchy–Schwarz after averaging the shifts gives the diagonal \(1/R\) and twice the unordered off-diagonal sum divided by \(R^2\).
For \(1\le i'-i<R\), the order exponent of the shifted difference is unchanged by the initial shift.
By (2) it exceeds \(T/4-\log_p R-\kappa_0\) and is at most \((a-1/4)T+1\le(a-1/8)T\) for \(T\ge8\).
The lower bound diverges and the upper bound puts every difference in the preceding uniform range.
The limsup of the squared modulus is at most \(1/R\) before sending \(R\) to infinity.
Finitely many such steps cover each fixed \(A_0\).
A fixed positive harmonic costs only \(v_p(\ell)\) in the exponent, truncated at zero.
This establishes (G) with both thresholds and no dependence on the constant component.

### Counting inputs and conditioning

Two integrations by parts on the centered unit interval give the mean \(1/12\) and cosine coefficients \((-1)^\ell/(\pi^2\ell^2)\).
Absolute summability and the mass-one kernels in [v2](../../claims/Yin_C_G0927_v2.md#distortion) give equality everywhere by uniform continuity.
Indeed outside distance \(\epsilon\in(0,1/2)\) of zero the kernel of order \(n\) is at most \(1/(n\sin^2(\pi\epsilon))\).
Evaluation at \(1/2\) gives the absolute coefficient sum \(1/6\).
The event is empty for \(\delta>1/6\).
Otherwise \(m=\lceil2/(\pi^2\delta)\rceil\) leaves tail at most \(1/(\pi^2m)\le\delta/2\), so some signed real harmonic average is at least \(\lambda=3\delta\).

Choose one witness and one signed harmonic per successful input.
Within a group the two differences are killed by \(p^s\) because both scaled values coincide.
For a source difference of order \(p^r\), (3) gives
\[
 r-\kappa_b-v_p(\ell)\le t\big(\ell(y-y'+x-x')\big)\le s .
\]
Thus (G) at tolerance \(\lambda^2/2\) gives common \(N_0,R_0\) for the finitely many harmonics whenever \(r>R_0\).
Representatives of different \(X_{P_b}[p^{R_0}]\) cosets satisfy this condition.
The inner products of the normalized phase vectors are the averages in (G) for these harmonic differences.
Projecting the sum of \(q\) such vectors on the signed constant unit vector and applying the pairwise bound give
\[
 q^2\lambda^2\le q+q(q-1)\lambda^2/2,\qquad
 q\le 2/\lambda^2-1\quad(q>0).
\]
Each coset contributes at most \(p^{dR_0}\) distinct inputs even if \(s\le R_0\).
The stated \(K=2m\lceil2/\lambda^2\rceil p^{dR_0}\) works uniformly in \(u,v,s,N\) in (F).
The count allows arbitrarily many witnesses for a single input.

A union bound over the list for each \(u\) gives at most \(KB_0\) exceptional inputs.
Under Haar measure the \(p^s\) inverse branches in each initial coordinate are conditionally uniform and independent, as they are on the grid of denominator \(p^r\) for \(r\ge s\) above any point in its image.
This proves (4) for measurable selections with bound \(KB_0p^{-sd}\).
For \(s\to\infty\), \(p^s\le N^{A_0}\) and \(B_0=o(p^{sd})\), the bound tends to zero at every fixed tolerance, giving convergence in probability and by boundedness in \(L^1\).
With common denominator \(p^r\), equality after scaling is equality of initial numerators modulo \(p^{r-s}\).
Integral polynomials preserve these congruences, and \(s=\min(r,\lfloor\log_p N\rfloor)\) uses \(A_0=1\) even for faster growing \(r\).
Taking \(\delta\) equal to a fixed positive saving valid for every input forces at least \(p^{sd}/K\) distinct values of \(p^sx\) on every fiber for any selection attaining that saving, without a measurability requirement.

### Verification of the saving

I checked [v1's density argument](../../claims/Yin_C_G0927_v1.md#density) through to every finite length.
The contracting roots have product of moduli \(e^{-\sigma}\) by the unit norm.
In their real quotient, the last coefficient detects every nonzero representative after shifting its leading term to that position.
The sum of squared readings converges by exponential decay and defines a positive definite form.
Subtracting the shifted form leaves one square, hence the matrix \(B_0\) in this metric has one singular value \(e^{-\sigma}\) and all others one, including the case of just one dimension.

I accept [BV20, arXiv v4, Lemma 9(ii)–(iv), p. 8](https://arxiv.org/pdf/1510.04043v4#page=8) for independent bounded vectors and invertible scales ordered by covariance, converting bits to nats.
I checked the statement, the method on pp. 14–16 and the [analytical qualifications](../literature/BV20/Yin_U001.md#bv20-u001-findings).
Let \(W\) be the sum of a bounded vector and an independent nonsingular Gaussian, and let \(U\) be a further independent bounded summand.
The gain \(h(W+U)-h(W)\) is the mean relative entropy of the conditional translates against their mixture.
Convolving both densities by independent noise averages the likelihood ratio with weights given by the denominator density, so convexity of \(x\log x\) decreases this gain.
Taking \(W\) Gaussian and adding bounded or Gaussian noise gives subadditivity or decrease with scale.
Starting with the other bounded summands already in \(W\) gives increase of the fine-minus-coarse difference under convolution.
This includes singular additional covariance and avoids the truncation and majorant issues F1–F2.

For \(M\) digits the independent rescaled tail contributes exactly the scale-one gain after change of variables.
The prefix gain is bounded by the discrete prefix entropy since the mixture dominates each component times its mass.
The covariance increments \(B_0^{i-1}(I-B_0B_0^t)(B_0^{i-1})^t\) are positive semidefinite.
Keeping digit \(i-1\) and changing coordinates by \(B_0^{1-i}\) bounds each increment below by \(f(e^\sigma u)-f(u)\) in the contracting left singular direction.
The common binary residue determines the prefix vector because \(F(B_0)=0\), so its log count is at least \(M\) times that difference.
Noise comparison gives monotonicity of \(f\), and strict concavity and the matching Gaussian variance give \(0<f(u)-h(G_1)\le\frac12\log(1+u^2/4)\) for \(u>0\).
Thus some dyadic doubling below or up to one has positive gain \(\gamma\), valid as a lower bound for \(\sigma\ge1\) since \(e^\sigma>2\).

The last-bit union and intersection count disjoint classes of shattered sets and give at least as many such sets as lexicographically minimal representatives.
A collision on a shattered set would improve one representative with unchanged complement.
For \(\sigma\ge1\) the binomial bound with binary entropy below \(\gamma\) forces a shattered set of size greater than \(2c_0 M\) with exactly v3's dyadic choice of \(2c_0\).
For \(0<\sigma<1\) the first dyadic \(q\) crossing one has \(q\sigma<2\).
A forbidden word \(R(X^q)\) on dilated indices would give \(R(\alpha^{qa})=0\) for each \(a\in A\), contradicting dissociation modulo \(F_{qA}\).
Passing along lengths \(qM\) gives density at least \(2c_0/q>c_0\sigma\).
Subadditivity by restriction and invertible shifting makes the limiting fraction an infimum, and divisibility by \(H\) implies divisibility by \(F\).
Hence \(\eta=c_0\min(1,\sigma)\) is available at every \(N\).

For consecutive powers through \(k\), a nonzero multiple of \(H\) has balanced coefficient lists with matching first \(k\) power sums.
Lengths at most \(k\) would identify their products by formal logarithms through degree \(k\), impossible for disjoint supports of distinct nonzero powers, even with repetitions.
The coefficient norm is therefore at least \(2k+2\).
Dissociation gives the nonnegative finite product mass one.
After insertion at \(j\) the zero polynomial contributes \(t/2\) exactly on the chosen set.
Every other survivor uses at least \(2k+1\) factors by the norm bound, including overlap at \(j\).
Their unsigned weights at parameter one sum to at most one by integrating at zero phases against a unit character.
Thus the real first harmonic gains at least \(t(\eta/2-t^{2k})\).

For (A), \((2k)^{-4}<\mu\le k^{-4}\) gives \(1/(32k^2)<\sigma\le(k+1)/(2k^3)\le3/16\).
With \(t=\min(1/2,(c_0/512)^{1/4})\), successive \(k^2t^{2k}\) have ratio at most \(9/16\).
Hence \(t^{2k}\le4t^4/k^2\le c_0/(128k^2)<c_0\sigma/4\).
For arbitrary fixed consecutive powers with \(k\ge2\), v4's \(t=\min(1/2,(\eta/4)^{1/(2k)})\) gives \(t^{2k}\le\eta/4\) directly.
The common shift of density \(1+\cos(2\pi u)\) belongs to the constant subgroup and retains half the first cosine coefficient.
The resulting lower bound for the saving is \(\eta t/(8\pi^2)\), which equals \(c_*\sigma\) with the first choice.
Compactness gives minimizers and the bound holds for every observation and every minimizer.
Neither the proof nor the general extension needs the distribution of \(y\).

### Integer minimization and the two limits

For \(N>D\), the last \(N-D\) columns of \(T\) are lower triangular with diagonal one.
Thus \(G\) is positive definite, the quotient by \(G\mathbb Z^{N-D}\) has order \(\det G\), and \(T^tv\) is integral precisely for integral \(v\).
The unit endpoints extend the finite congruences uniquely.
For fixed \(n\), \(z=T^tG^{-1}(T\widetilde y+n)\) solves the equation and is orthogonal to its kernel.
Minimizing over \(n\) allows all integer changes of the residual lift, so the coercive lattice minimum divided by \(N\) equals the circle minimum.
Every minimizing integer gives a minimizing correction.
Conversely any centered lift at any minimizing correction already has least norm for its induced \(n\), since a strict reduction would lower even the circle cost.
This also handles ties at half-integers.

On a common fiber the vector in (5) is integral.
The changes \(\widetilde y\mapsto\widetilde y+m,\ n\mapsto n-Tm\) cancel, and changing the common lift of \(u\) translates all classes equally.
For the actual representatives,
\[
 p^s(z-z')=T^tG^{-1}(a-a').
\]
The scaled input difference is integral, and the window determines the correction.
Consequently equality of scaled corrections is equivalent first to integrality of this display and then to \(a-a'\in G\mathbb Z^{N-D}\).
Thus the class count inherits exactly the preceding bound under the saving, window and precision hypotheses.

For fixed \(r\) a common period gives simultaneous convergence for all pairs on the two grids and therefore also for each minimum.
Applying (F) with \(u=v=0,s=r\) to a minimizing witness gives, for \(N\ge N_0\) and \(p^r\le N^{A_0}\),
\[
                 |D_{N,r}-1/12|\le\delta+Kp^{-rd}/6 .
\]
This passes to the inner limit at fixed \(r\) with \(A_0=1\), then to \(r\to\infty\) before \(\delta\downarrow0\).
It also proves the stated joint limit for polynomially bounded moduli.
For fixed \(N\), compactness gives uniform continuity on the two initial tori.
Approximating a continuous minimizer on the correction grid costs uniformly \(o_r(1)\) over inputs, and the source Riemann sums converge for the continuous minimum.
The shift preserves the Haar law and separate block minima can only lower the total cost, giving superadditivity after multiplication by length.
For \(N=an+j\), nonnegativity bounds the total below by \(an\) times the expected length-\(n\) average minimum.
This gives the supremum limit \(\Delta\), strictly below \(1/12\) by the checked pointwise saving and at most \(1/12-c_*\sigma\) for the v3 schedule.
The argument includes \(N\le D\) in the limit calculation and requires no uniform approximation in \(N\).

### Dyadic precision and exact examples

In (6) testing the zeroth observation on all initial coordinate generators tests divisibility of every coefficient of \(U\bmod P_b\).
Shift invariance gives all observations, and the power basis identifies the condition in \(\mathbb Z[\beta]\) without enlarging the order.
The coefficient transformation for squaring roots is coordinatewise squaring plus twice an integral polynomial vector, since for \(P(X)=E(X^2)+XO(X^2)\) the new polynomial is \((-1)^{\deg P}(E(X)^2-XO(X)^2)\).
It fixes integer inputs modulo two and gains a digit on congruences starting at any positive depth.
Thus [G0911 (3)](../../claims/Yin_C_G0911_v1.md#digits) applies even at repeated residues.
Telescoping to \(3l\) gives \(P_{2^j}(\beta)\in2^{j+1}\mathbb Z[\beta]\) for each \(0\le j\le l\).
Their product contributes at least \((l+1)(l+2)/2\) digits before taking norms, and all other factors are integral.
The nonzero remainder for each of \(F,H\) has finite coefficient depth.
Throughout the guaranteed range \(x=-y\) works already in \(X_F[2^s]\).
Indeed for \(p=2,\delta\le1/12\), (F) on the zero fiber must allow all \(2^{sd}\) inputs at such a fixed precision once \(N\) is large enough.

The quadratic discriminant is five and the two conjugate moduli stay distinct under powering.
The trace iteration gives \(7,47,2207\).
The two remainders are \(2204\beta,2200\beta\) of depths two and three.
Multiplication by the unit \(\beta^2\) preserves divisibility, and \(\beta-1\) is primitive in this basis, giving depth five for both products.

For the quartic, the traces \((1\pm\sqrt{13})/2\) give the asserted locations.
The negative conjugate of the quadratic discriminant over the real trace field rules out a square.
The unique exterior conjugate precludes any power degree drop since every embedding of a proper power subfield would repeat equally often.
Both examples have exterior root greater than \(3/2\), so lie outside \(\mu\le1/16\).
Squaring via \(P(X)P(-X)\) gives \((-3,1),(-7,-15),(-79,129)\) and the displayed remainders.
The nonidentity fifth roots modulo two have degree four since two has order four modulo five.
Thus the three indicated reductions after division by \(2,4,1\) are nonzero in the residue field and the common depths are exactly three.

As an arithmetic check, the rows for \(X^j H\bmod P_8\) divided by eight and reduced modulo two, in increasing degree for \(0\le j<5\), are
\[
                   0111,\quad1100,\quad0110,\quad0011,\quad1110 .
\]
The first four form a basis by multiplication by the nonzero residue of \(H(\beta)/8\).
The recurrence forces even weight on every five positions and hence period dividing five.
Nonzero parity is exactly order sixteen and yields every nonzero even word once per parity class.
I also enumerated the \(16^4\) initial tuples in memory, extending by \(P_8\) modulo sixteen and applying \(H\) on two successive five-site blocks.
Both blocks agreed and the counts for weights \(0,2,4\) were \(4096,40960,20480\), respectively.
Dividing by \(8^4\) gives \(1,10,5\) classes.
Every nonzero defect persists under adding any \(X_H\) correction, ruling out whole-orbit cancellation.
The finite check supplements the power-basis proof.

### Source completeness and limits

I found no unresolved attribution affecting this proof.
I checked the following sources at the indicated passages, without auditing entire external works or investigating priority.

- [Mérai and Shparlinski, Theorem 1.1, pp. 3–4](https://arxiv.org/pdf/2302.03964v1#page=3) require nondegeneracy, simple reduction and a proper pair giving full recurrence length modulo \(p\).
  [Bhakta and Shparlinski, §§2.2 and 3.2, Lemma 3.3](https://londmathsoc.onlinelibrary.wiley.com/doi/10.1112/blms.70300) invoke the split prime of §1.2 with distinct residue eigenvalues and estimate a complete period.
  These comparisons supply no estimate here.
  The root one and possible coincident reductions are allowed in v4.
- [PS91, Lemma 1, pp. 217–218](../literature/PS91/Yin_U001.md#ps91-u001) gives the last-unit index bound after normalization, as checked against the journal text.
  [Tao, Lemma 1, (3) and proof](https://terrytao.wordpress.com/2008/06/14/the-van-der-corputs-trick-and-equidistribution-on-nilmanifolds/) uses consecutive shifts.
  Both the zero count and the growing-stride adaptation are established locally.
- [Van Handel, Theorem 7.19, p. 215](https://web.math.princeton.edu/~rvan/APC550.pdf#page=221) and [Mas12, Problem 7(a), p. 2](../literature/Mas12/readme.md#newton-identity-selected-attribution) match the shattering inequality and Newton identities used in the local derivations.
  [Fan, Schmidt and Verbitskiy, arXiv v4, §4.1 and §5](https://arxiv.org/pdf/2103.04767#page=9) supply the product method with stronger dissociation.
  As also noted in R1518, the zero-exponent factor below (4.2) must be one for an unused index.
  The finite expansion here uses one and sums all representations, independently of the printed formula.

The [earlier affine restriction](../../claims/Yin_C_G0927_v2.md#affine) concerns prescribed families.
The present obstruction allows nonlinear choices but leaves rules using sufficiently many scaled outputs undecided.
In particular the thresholds depend on the input through the shift periods, determinants, valuation losses and the chosen saving.
There is no comparison placing the varying [v3 test window](../../claims/Yin_C_G0927_v3.md#grids) beyond them and no resolution of the unrestricted Lehmer contract.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0927_v4.md#statement) | Full unit and degree assumptions, all finite nonempty power sets, outside exponent, cost, quantifiers of (F), fiber size and simultaneous witnesses. |
| [Finding](#finding) | [Orders](../../claims/Yin_C_G0927_v4.md#orders) | Powered roots, common shift, (1)–(3), both determinant losses, zero increment and arbitrary constant component. |
| [Finding](#finding) | [Exponential sums](../../claims/Yin_C_G0927_v4.md#separation) | Uniform two-threshold conclusion (G), fixed harmonics and external comparisons. |
| [Finding](#finding) | [Complete periods](../../claims/Yin_C_G0927_v4.md#period) | Geometric cancellation, shifted zero counts, fixed minors, cyclic averaging and remainder. |
| [Finding](#finding) | [Differences](../../claims/Yin_C_G0927_v4.md#differences) | All induction exponents, rounding, stride, correlations, order bounds and order of limits. |
| [Finding](#finding) | [Fiber bound](../../claims/Yin_C_G0927_v4.md#count) | Fourier tail, sign, projection, coset count, constants and exceptional tolerances. |
| [Finding](#finding) | [Selection](../../claims/Yin_C_G0927_v4.md#selection) | Lists, Haar and finite fibers, (4), convergence, reduction rules and both optimizer savings. |
| [Finding](#finding) | [Gram quotient](../../claims/Yin_C_G0927_v4.md#gram) | All minimizing lifts, representative changes, exact equivalence (5) and resulting lower bound. |
| [Finding](#finding) | [Limits](../../claims/Yin_C_G0927_v4.md#limits) | Both iterated limits, polynomial joint regime, continuous limit and strict saving. |
| [Finding](#finding) | [Dyadic torsion](../../claims/Yin_C_G0927_v4.md#dyadic) | Both directions of (6), congruences, product depth, finiteness and exact cancellation. |
| [Finding](#finding) | [Examples](../../claims/Yin_C_G0927_v4.md#examples) | Common schedule and applicability outside the small-measure range. |
| [Finding](#finding) | [Quadratic](../../claims/Yin_C_G0927_v4.md#quadratic) | Irreducibility, degree preservation, traces and both exact exponents. |
| [Finding](#finding) | [Quartic](../../claims/Yin_C_G0927_v4.md#quartic) | Salem and degree conditions, powers, depths, first failed precision, bit map, counts and whole-orbit obstruction. |
| [Finding](#finding) | [Limitations](../../claims/Yin_C_G0927_v4.md#scope) | Dependence on the recurrence and tolerance, varying windows and remaining alternatives. |
| [Finding](#finding) | [Recurrences](../../claims/Yin_C_G0927_v1.md#torus) | Initial coordinates, shift, characters and Haar orthogonality. |
| [Finding](#finding) | [Dissociation](../../claims/Yin_C_G0927_v1.md#density) | Full product, Gaussian scales, entropy gain, shattering, dilation and every finite length. |
| [Finding](#finding) | [Power sums](../../claims/Yin_C_G0927_v1.md#separation) | Dyadic schedule and balanced support argument used in (A). |
| [Finding](#finding) | [Earlier schedule](../../claims/Yin_C_G0927_v2.md#statement) | Inclusion of the small-measure powers only. |
| [Finding](#finding) | [Spanning](../../claims/Yin_C_G0927_v2.md#span) | Full proof rechecked under the more general v4 root and unit conditions. |
| [Finding](#finding) | [Series and limit](../../claims/Yin_C_G0927_v2.md#distortion) | Squared-distance Fourier series and superadditivity only, independent of the small-measure schedule. |
| [Finding](#finding) | [Lifting](../../claims/Yin_C_G0927_v2.md#lifting) | Integer minimization and recurrence extension for the v4 polynomial. |
| [Finding](#finding) | [Affine comparison](../../claims/Yin_C_G0927_v2.md#affine) | Scope of the earlier prescribed-family statement only. |
| [Finding](#finding) | [Saving (A)](../../claims/Yin_C_G0927_v3.md#statement) | Hypotheses, normalization, arbitrary observations and all lengths for (A) only. |
| [Finding](#finding) | [Correction](../../claims/Yin_C_G0927_v3.md#correction) | Entire proof of (A), absolute constants, repeated terms, all surviving weights and common shift. |
| [Finding](#finding) | [Test window](../../claims/Yin_C_G0927_v3.md#grids) | Identification of the varying finite window for the scope comparison only. |
| [Finding](#finding) | [Power congruence](../../claims/Yin_C_G0911_v1.md#digits) | Equation (3) at two for full lists and telescoping under degree preservation. |
| [Finding](#finding) | [Digit gain](../../claims/Yin_C_G0904_v244.md#digits) | Integral coefficient contraction including repeated residues. |
| [Finding](#finding) | [Resultant comparison](../../claims/Yin_C_G0147_v121.md#square) | Identification of the same individual congruences before taking norms only. |
| [Finding](#finding) | [Quartic origin](../../claims/Yin_C_G0901_v208.md#example) | First trace equation and polynomial only. |
| [Finding](#finding) | [Gaussian comparison](../literature/BV20/Yin_U001.md#bv20-gaussian-scale-entropy) | Lemma 9(ii)–(iv) with bounded independent variables and nonsingular scales. |
| [Finding](#finding) | [Gaussian qualifications](../literature/BV20/Yin_U001.md#bv20-u001-findings) | F1 and F2 and their avoidance at the needed scales. |
| [Finding](#finding) | [Local zeros](../literature/PS91/Yin_U001.md#ps91-u001) | Lemma 1 and normalization of the locally proved zero count. |
| [Finding](#finding) | [Common contract](../../tasks/Yin_T_G0002_v1.md#contract) | Total logarithmic normalization and unrestricted scope only. |
| [Finding](#finding) | [Individual contract](../../tasks/Yin_T_G0001_v1.md#contract) | Comparison with the unrestricted objective only. |
