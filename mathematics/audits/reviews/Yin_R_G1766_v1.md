---
author: Yin
---

# Second differences of translated integer minimizers in C0927 v5

<a id="finding"></a>
## Independent whole-proof finding

**The fixed proof supports all three bounds in (2), the assertion for \(\mathbf D\) and the message and array list bounds, including the first-step loss.**
With the input fixed and \(N\) tending to infinity before \(m\), the proof gives lower bounds of \(2\nu\) without side information, \(\nu\) given \(Z\) and \(\nu-2\sigma\) given \(Z,D_1\) for the normalized entropy of \(\mathbf C\).
I found no unresolved mathematical premise or blocking source issue.
The success probabilities with side information average over the inputs.
For example, at the single direction \(Z=0\) the common rule makes all \(w_i=0\), so a bound uniform in the value of \(Z\) would be false.

At 2026-12-13T13:14 UTC I reviewed [Yin_C_G0927_v5](../../claims/Yin_C_G0927_v5.md#statement) for Sheng Yin as a separate Codex reviewer with no role in proof development and no proposer discussion or defense.
The working-file SHA-256 was `54BCD82B168BFD623C105A260A541B8051BAEF0493421749CA5B8F38ABF76B4C`.
I formed my findings from the statement, the complete argument through the final limitations, the mathematical premises and the necessary source interfaces before comparing previous project reviews.
This finding supplies evidence for the fixed version only and makes no adoption or Task decision.

### Recurrences and the actual minimizers

Full degree makes each powered conjugate list complete and simple.
After any further positive power \(r\), the minima have distinct total logarithmic measures \(ar\mu\) for \(a\in A\cup\{b\}\) and zero for the root one.
This gives the stated \(\sigma,\nu\), squarefreeness, separation under every power and coprimality of \(P,H\) over \(\mathbb Q\).
For \(X_U\) the two unit endpoints give a unique bilateral sequence from any \(\deg U\) consecutive coordinates.
The free coordinates have product Haar law, the shift is unimodular and a polynomial character is trivial precisely when its remainder is zero.
In particular \(r_i\in X_Q\), and the input cancels in the second difference so \(w_i\in X_H\).

Write \(y\) for a lifted window.
The admissible real residuals are exactly the solutions of \(Tz=Ty+n\) for integral \(n\), since the congruences extend the correction to \(X_H\).
The last \(N-D\) columns of \(T\) are triangular with diagonal one, so \(G\) is positive definite.
The minimum squared norm at this \(n\) is \((Ty+n)^tG^{-1}(Ty+n)\), attained only at \(L(Ty+n)\), since this solution is orthogonal to \(\ker T\).
The lattice objective is coercive and changing any representative of \(z\) by an integer vector stays in the union of the solution sets.
Thus the lattice minimum divided by \(N\) equals the circle minimum and every centered representative at any optimal correction is already the least-norm solution for its induced \(n\).
A coordinate tie would give two such vectors differing by a signed coordinate vector, impossible since both have sum zero by \(H(1)=0\).
Different optimal corrections can still tie.
On a fixed measurable section the first minimizer in a countable enumeration is measurable by countable comparisons, and recurrence extension preserves measurability.
For \(N\le D\) any observation can be cancelled.

The equalities \(LG=T^t\) and \(TL=I\) give a well-defined map from \(\Gamma_N\) into the recurrence windows.
Integrality of \(Lv\) forces integrality of \(G^{-1}v\) by the same triangular block, giving injectivity.
Subtracting the projected solutions yields \(r_i-r_0=iLT\widetilde Z+\iota_N(D_i)\) modulo one and \(w_i=\iota_N(C_i)\) on the window.
Changing the separate lifts by \(u,v\) changes \(n_i\) by \(-Tu-iTv\), hence translates \(D_i\) by \(-i[Tv]\) and leaves \(C_i\) unchanged.
The translation is known given \(Z\).
These arguments use the lattice portion of v4 alone and require no prime-power fiber restriction.

### Saving and the spanning positions

The [v2 subdivision](../../claims/Yin_C_G0927_v2.md#distortion) uses only stationarity and restriction to smaller windows.
For \(N=aB+r\) it gives \(N\Delta_N\ge aB\Delta_B\), hence convergence to the supremum.
Two integrations by parts give mean \(1/12\) and cosine coefficients \((-1)^\ell/(\pi^2\ell^2)\).
Absolute convergence and the mass-one kernels in v2 give equality everywhere, with absolute coefficient sum \(1/6\) by evaluation at \(1/2\).
A common shift with density \(1+\cos(2\pi u)\) therefore subtracts the real first harmonic divided by \(2\pi^2\) from \(1/12\).

For general \(A\), positive \(\sigma\) gives the exterior root.
Even when \(|\lambda|^a=2\), the finite geometric sum of earlier magnitudes is strictly less than the last magnitude.
Every nonempty signed choice on \(I\) has zero character integral, so the nonnegative product has mass one.
After insertion at \(j\), the zero polynomial contributes \(t/2\) exactly on \(I\).
For a nonzero survivor the coefficient sum is zero, so the number of selected factors is odd, and one factor would give a difference of distinct powers vanishing at \(\lambda\).
This also handles overlap at \(j\).
At unit parameter and zero phases the surviving weights are positive and sum to at most one by the integral triangle inequality.
Thus the other terms cost at most \(t^3\) per coordinate.
Since \(\#I=\lceil N/a\rceil\), one can take \(t=1/(2\sqrt a)\) and \(\delta=1/(16\pi^2 a^{3/2})\) for every \(N\).

I checked the separate choice \(\delta=c_*\sigma\) under exactly the [v3 schedule](../../claims/Yin_C_G0927_v3.md#statement).
In [v1's density argument](../../claims/Yin_C_G0927_v1.md#density) the last coefficient detects every nonzero representative after a shift before reduction.
The contracting powers decay exponentially, so the sum of squared readings defines a metric whose shift defect has rank one.
The unit norm gives determinant modulus \(e^{-\sigma}\) on this contracting space, hence one singular value \(e^{-\sigma}\) and all others one.
For its matrix \(B_0\) the covariance increments \(B_0^{i-1}(I-B_0B_0^t)(B_0^{i-1})^t\) are positive semidefinite.
For the independent fair digits of v1, the vector series and all its partial sums are bounded at fixed input and the scales are invertible.
Splitting off the independent rescaled tail cancels the scale-one gain, and a finite mixture dominates each component times its mass, bounding the remaining gain by prefix entropy.
Keeping digit \(i-1\) in each increment and rescaling gives the lower bound \(f(e^\sigma u)-f(u)\) in the contracting left singular direction.
Here \(f(u)=h(u\xi+G_1)\) in nats for one fair bit and independent standard real Gaussian.
The common residue determines the prefix vector because the product annihilates \(B_0\).

Noise comparison makes \(f\) nondecreasing for \(u>0\), and strict concavity and matching variance give \(0<f(u)-h(G_1)\le\frac12\log(1+u^2/4)\).
Telescoping from one down to zero gives a first dyadic \(u=2^{-j}\), \(j\ge1\), with \(\gamma=f(2u)-f(u)>0\).
For \(\sigma\ge1\) we have \(e^\sigma>2\), giving at least \(\exp(M\gamma)\) residues in length \(M\).
The union and intersection of last-bit sections count disjoint classes of shattered sets, giving at least the family size by induction.
A collision on a shattered set contradicts lexicographic minimality.
The binomial bound with binary entropy at \(2c_0\) below \(\gamma\) then forces a dissociated set of size greater than \(2c_0 M\).
Below one the first dyadic \(q'\) with \(q'\sigma\ge1\) satisfies \(q'\sigma<2\).
A collision on dilated indices would vanish at every \(\alpha^{q'a}\) before dilation, contradicting dissociation for the powered product.
Restriction and invertible shifting make the limiting maximal fraction its infimum, giving at least \(c_0\sigma N\) positions modulo \(H\) at every length here.

For \(A=\{1,\ldots,k\}\), equal power sums through \(k\) identify two lists of length at most \(k\) by the truncated logarithms, even with repetitions.
Balance and disjoint supports thus force coefficient norm at least \(2k+2\) for any nonzero multiple of \(H\).
At least \(2k+1\) factors are needed after insertion.
For \(k\ge2\) the dyadic inequalities give \(1/(32k^2)<\sigma\le3/16\).
With v3's \(t=\min(1/2,(c_0/512)^{1/4})\), the successive ratio for \(k^2t^{2k}\) is at most \(9/16\), so \(t^{2k}\le4t^4/k^2\le c_0/(128k^2)<c_0\sigma/4\).
The harmonic gain is at least \(c_0t\sigma/4\), giving exactly \(c_*=c_0t/(8\pi^2)\) after the common shift.

For \(b_N\) bad full blocks the total cost satisfies
\[
 N\Delta_N\ge B\lfloor N/B\rfloor\Delta_B+B b_N\delta/2
\]
since \(\Delta_B\le\Delta\le1/12-\delta\).
This gives the claimed limiting bad fraction even with a remainder.
With at most \(K_Q\) qualifying positions the saving on a good block is at most \(\delta/8+\eta+K_Q/B<\delta/2\) for large \(B\), a contradiction.

I checked [v2's spanning proof](../../claims/Yin_C_G0927_v2.md#span) for the present arbitrary \(Q=HP\).
Let \(r\) be the order of the invertible multiplication matrix modulo three.
On the progression \(a+rn\), evaluation of the first \(s\) columns at the roots gives a Vandermonde matrix on their \(r\)-th powers scaled by nonzero row factors.
For a primitive integral annihilator, the adjugate forces one of the first \(s\) values on class \(a\) to have valuation at most the determinant valuation \(s_a\).
The binomial interpolation converges on \(\mathbb Z_3\) because \(i-v_3(i!)\ge i/2\), giving valuation at least \(\ell/2\) in degree \(\ell\).
Thus the last coefficient of maximal 3-adic absolute value has index at most \(2s_a\).
At a root the quotient series in v2 lowers this index by one by strict dominance over the tail, and index zero precludes a root.
The resulting \(K_Q=\sum_a2s_a\) suffices for linear hyperplanes through zero.
No simple reduction modulo three or small measure is needed.
The \(s\) offsets giving independent columns and one qualifying harmonic at each can therefore be fixed from the law.

### Recovery from approximate data

The two-input map for distinct \(i,i'\) has determinant \((i'-i)^d\) in the free coordinates, hence is onto and sends Haar to product Haar.
Applying the same measurable rule preserves pairwise independence and identical laws.
The diagonal variance is \(1-|c|^2\) and every off-diagonal covariance vanishes, proving (3).
Multiplication of the error by \(e(-a_0)\) preserves its modulus in the observation from \(Z,\mathbf D\).
There is no use of conditional independence given \(Z\).

Summing second differences with weights \(i-1-t\) gives \(a_i-a_0-i\theta\) exactly on the circle, with empty sums for \(i=0,1\).
The chord error is at most \(2\pi l_0 m^{-3}i(i-1)/2\le\pi l_0/m\).
Since \(M\ge m\), grid orthogonality leaves just the diagonal and \(\sum_v|F(v)|^2=M/m\).
At threshold \(\eta/2\) the count is at most \(4M/(m\eta^2)\le4(16\pi/\eta+1)/\eta^2\le J\) by the ceiling in \(M\).
The nearest point to \(\theta\) incurs at most \(2\pi m/M\le\eta/8\), and the approximation eventually costs at most another \(\eta/8\).
An empirical error at most \(\eta/4\) thus ensures survival.

For \(u=\lfloor\sqrt m\rfloor\) the grid error \(2\pi u/M\) tends to zero.
Division by \(c\) costs at most \(1/\eta\) and recovers \(e(-a_0)\) up to the displayed error in v5.
Projection to the unit circle at most doubles the error, and chord length is at least four times circle distance.
For any fixed threshold \(\xi>0\) on the shorter average, the probability that either true mean fails its threshold is at most
\[
 \frac{16}{m\eta^2}+\frac{1}{u\xi^2}.
\]
Choosing \(\xi\) sufficiently small for the required accuracy gives one event valid for every admissible approximation, uniformly in \(N\) and the chosen reading.
No union over the submitted arrays enters this probability.

### Block reconstruction and word probabilities

The rows of \(U\) are the chosen remainder vectors transposed and scaled, so they read the two initial blocks of \(r_0,r_1-r_0\) in exactly the stated order.
At fixed \(B\ge s\) there are finitely many possible matrices, all nonsingular after selection.
Their common determinant multiple makes \(L_BU^{-1}\) integral and recovers the multiple without any division ambiguity on the torus.
Extension by \(Q\) and application of \(H(S)\) use only the block for the first \(B-D\) outputs.
The corrections vanish, giving (4).
The maximum absolute row sum of the finitely many composite matrices controls circle error.
The list therefore costs at most \(J^s\) per block, and a union bound over the \(s\) readings controls the expected lost fraction without independence across blocks.

On the free coordinates of \(X_P\), \(H(S)\) is integral with nonzero determinant since \(H\) vanishes at no root of \(P\).
Both this map and multiplication by \(L_B\) are onto.
The two images are independent Haar points and the first stays Haar given \(Z\).
No estimate on the size of \(L_B\) is needed.

In a nonempty word cell subtract a fixed member using representatives in each specified half-open interval.
This is volume preserving on the free initial coordinates.
Every recurrence value of the differences is integral and has modulus at most \(\sum_j|p_j|/q<1\), hence is zero over the reals.
The initial vector and its shift by \(N-d\) have norms at most \(\sqrt d/q\).
Since \(P\) is squarefree, its companion shift splits over the reals into scalar blocks and rotations times dilations.
The two bounds confine each initial component in these coordinates to radius \(O_{P,q}(1)\max(1,|\beta|)^{-(N-d)}\).
Complex pairs contribute two dimensions, neutral roots give no loss and the fixed change of coordinates costs a constant.
Thus the volume is at most \(O_{P,q}(1)e^{-(N-d)\nu}\), giving \(Ke^{-N\nu}\) even at \(N=d\) after enlarging \(K\).
The [v1 packing estimate](../../claims/Yin_C_G0927_v1.md#weights) has the other volume direction and is only a comparison.

For \(h=2\) multiply the two word bounds.
For \(h=1\) fix \(Z\) and count words of the first image only.
Given the allowed information, each listed array generates at most
\[
 \exp\left(N\left[s\log J/B+\mathcal H_2(\rho)+h\rho\log q\right]\right)
\]
words including arbitrary fixed fillings and errors.
Each flag pattern of weight at most \(\rho N\) has Bernoulli probability at least \(\exp(-N\mathcal H_2(\rho))\), and changing one position costs at most \(q^h\).
Choose \(\rho\in(0,1/2)\) small and \(B\) large so the bracket is below \(\tau/2\).
Summing over the allowed list gives at most \(K^h e^{-\tau N/2}\), also for a decoder depending on \(Z\) in the second case.

Endpoint neighborhoods cost at most \(2hq\epsilon\) in expected fraction by Haar marginals.
Together with the bad blocks, failed readings, remainder and \(D\) discarded positions per block, the first moment bound gives the iterated upper bound
\[
 \rho^{-1}\big(2(\Delta-\Delta_B)/\delta+D/B+2hq\epsilon\big)
\]
for excessive errors, averaged over both inputs.
At fixed \(\rho\), take \(B\) sufficiently large and \(\epsilon\) sufficiently small for any desired bound before taking \(N\) and then \(m\) to infinity.
The tolerance for the shorter average may depend on these choices, whereas \(J\) does not.
This proves uniformity over lists, including message lists by decoding their entries.
A negative allowed size exponent forces an empty list.

### Entropy, determinant and cost of the first step

For each value of the allowed side information the atoms of mass at least \(e^{-(h\nu-\tau)N}\) form a measurable list of the allowed size.
Outside it the information is at least \((h\nu-\tau)N\) when \(0<\tau<h\nu\).
Averaging and using the upper limit on success therefore bounds the lower limit of normalized entropy by \(h\nu-\tau\) after \(m\to\infty\).
Let \(\tau\downarrow0\) and use the exact decoder from \(\mathbf C\).
The prefixes are nested for the same rule at each \(N\), including with \(D_1\) given.
Monotonicity survives the lower limit, and \(\mathbf D\) determines \(\mathbf C\), proving the supremum assertion as well.

For [C0209](../../claims/Yin_C_G0209_v1.md#argument) take \(p=H\), degree \(D\) and \(k=N-D\).
The kernel columns are precisely \(T^t\) by monic division.
For the remainder matrix \([I\ B']\), the standard kernel basis \(\binom{-B'}{I}\) differs by a unimodular change from these columns.
Taking the two Schur complements of the block matrix with identity diagonal and off-diagonal blocks \(B',-B'^t\) gives the finite Gram determinant equality.
Thus \(\#\Gamma_N=\det G=D_k\) by lattice index, where \(D_k\) here denotes C0209's determinant.
The entries of \(G\) are the autocorrelations of the coefficients of \(H\).
The symbol \(|H|^2\) is bounded, nonnegative and positive except at finitely many points.
Its logarithmic singularities are integrable and its mean log is \(2\sigma\) by the [one-variable formula](../literature/Den09/Yin_U001.md#mahler-measure).
The nonnegative-symbol limit therefore gives \(k^{-1}\log\det G\to2\sigma\) and \(k/N\to1\).

Since \(D_0=0\), the recursion \(D_{i+2}=C_i+2D_{i+1}-D_i\) is reversible given \(D_1\) in any abelian group.
Factoring the joint conditional atom probabilities gives
\[
 \mathcal H(\mathbf C\mid Z,D_1)
 =\mathcal H(\mathbf D\mid Z)-\mathcal H(D_1\mid Z)
 \ge \mathcal H(\mathbf C\mid Z)-\log\#\Gamma_N.
\]
For lists using both data, decode separately for every possible \(D_1\) and take the union given \(Z\).
Its size is at most \(\exp((\nu-\tau+o(1))N)\), so the preceding result with slack \(\tau/2\) applies.
The last entropy lower bound is vacuous when \(\nu\le2\sigma\).

### Direct finite control

I also checked the definitions at \(\alpha=(1+\sqrt5)/2,\ A=\{1\},\ b=3,\ N=4,\ m=3\).
The conjugates have different moduli at every positive power, \(H=X^3-2X^2+1\), \(P=X^2-4X-1\), \(T=(1,0,-2,1)\) and \(G=(6)\).
For initial coordinates \(y_0,y_1\), the recurrence gives \(Ty=3y_0+9y_1\) modulo one.
Thus \(u=T\widetilde Y,\ v=T\widetilde Z\) can be chosen independently uniform on the centered unit interval by changing lifts in coordinate zero.
For an admissible real residual \(z\), Cauchy–Schwarz gives \(6\|z\|_2^2\ge |u+iv+n|^2\) at translate index \(i\).
Equality is feasible with the nearest choice \(n_i=-\lfloor u+iv+1/2\rfloor\) and \(z=(u+iv+n_i)T^t/6\), which is centered and extends after subtracting the input.
Ties have probability zero.
At \(u=0,v=2/5\) the integers are \(0,0,-1\), hence \(w_0=-T^t/6\bmod1\).

For \(v\ge0\), cutting the uniform \(u\) interval at \(1/2-2v,1/2-v\) gives \((D_1,C_0)=(0,0),(0,-1),(-1,1)\) with probabilities \(1-2v,v,v\).
Negative \(v\) reverses the signs with weights computed at \(|v|\).
Thus \(C_0\) has masses \(1/2,1/4,1/4\), and given \(Z\) it determines \(D_1\) almost surely.
Since \(2|v|\) is uniform and \(\int_0^1\mathcal H_2(t)\,dt=1/2\), the three unnormalized entropies in (2) are respectively
\[
 \tfrac32\log2,\qquad \tfrac12+\tfrac12\log2,\qquad \tfrac12\log2.
\]
Indeed the middle entropy averages \(\mathcal H_2(2|v|)+2|v|\log2\), and the last subtracts the mean of \(\mathcal H_2(|v|)\).
The shift matrix for \(P\) is symmetric with eigenvalues \(2\pm\sqrt5\), so for \(q>6\) the two endpoint bounds alone give area at most \(8q^{-2}(2+\sqrt5)^{-(N-2)}\) for any length \(N\ge2\).
These finite checks test the signs, conditioning and volume exponent.
They supply no asymptotic inference.

### Source completeness and limits

I checked Deninger, arXiv:0905.0604v1, [Theorem 2, pp. 3–4](../literature/Den09/Yin_U002.md#finite-section-determinant), and accept the stated determinant limit including circle zeros.
Theorem 1 alone would exclude the root one.
I checked Breuillard and Varjú, arXiv:1510.04043v4, [Lemma 9(ii)–(iv), pp. 7–8](../literature/BV20/Yin_U001.md#bv20-gaussian-scale-entropy), using the covariance order and multiplying entropies in bits by \(\log 2\).
I accept these comparisons for the bounded independent summands at nonsingular scales above.
For the [F1–F2 qualifications](../literature/BV20/Yin_U001.md#bv20-u001-findings), the gain from adding an independent bounded variable to a Gaussian-smoothed law is the average relative entropy of its translates against their mixture.
Convolving both densities with independent noise averages the likelihood ratio against the denominator weights, so convexity of \(x\log x\) decreases that gain.
Taking the starting law Gaussian gives subadditivity and decrease with noise, and including the other summands gives increase of the fine-minus-coarse difference, even with singular additional covariance.
This avoids joint truncation and the disputed majorant.
I used no numerical Gaussian estimate and did not re-audit the full external proofs.

I compared the independent findings [R1506](Yin_R_G1506_v1.md#finding), [R1507](Yin_R_G1507_v1.md#finding), [R1518](Yin_R_G1518_v1.md#finding) and [R1519](Yin_R_G1519_v1.md#finding) and the [R0502 self-review](Yin_R_G0502_v1.md#orbit-gram-current-finding) at the interfaces checked above.
The current v1 and v2 hashes match the inputs identified in R1518.
Removing only the assessment suffix and separating blank line in memory recovers the v3 and v4 candidate hashes in R1518 and R1519.
The earlier reviews supply no verdict on v5.

For attribution I used the [local zero count](../literature/PS91/Yin_U001.md#ps91-u001), [Newton identities](../literature/Mas12/readme.md#newton-identity-selected-attribution) and the source checks in R1507 and R1518 for subdivision, Fourier kernels, van Handel's Theorem 7.19 and Fan, Schmidt and Verbitskiy §§4.1 and 5.
The finite product here uses factor one for every unused index and sums all representations, so the printed zero-exponent issue identified in R1518 does not enter.
The [translation question](../../strategies/Yin_S_G0006.md#translated-minimizers) and the cited A455 analogy supply context only.
I found no missing substantive attribution within this scope.
The proof gives no translate count uniform over inputs and settles neither alternative of the [unrestricted problem](../../tasks/Yin_T_G0002_v1.md#contract) in [G0001](../../tasks/Yin_T_G0001_v1.md#contract).

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [v5 statement](../../claims/Yin_C_G0927_v5.md#statement) | All admissible inputs and measurable rules, (1)–(2), prefixes, first differences, message and array lists and the two ordered limits. |
| [Finding](#finding) | [v5 Gram classes](../../claims/Yin_C_G0927_v5.md#gram) | All optimal corrections, ties, measurable selection, coherent lifts, injection and both observation identities. |
| [Finding](#finding) | [v5 Fourier coefficients](../../claims/Yin_C_G0927_v5.md#bias) | Both savings, bad fraction, Fourier thresholds and independent columns for arbitrary allowed powers. |
| [Finding](#finding) | [v5 phase recovery](../../claims/Yin_C_G0927_v5.md#recovery) | Pair law, (3), first differences given the direction, second summation, both averages, precision and uniform list constant. |
| [Finding](#finding) | [v5 blocks](../../claims/Yin_C_G0927_v5.md#blocks) | Integer reconstruction of (4), fixed tolerances, all losses, joint Haar and conditional first image. |
| [Finding](#finding) | [v5 word volume](../../claims/Yin_C_G0927_v5.md#volume) | Real recurrence, endpoint volumes, error patterns, both list exponents and averaged success in the specified order. |
| [Finding](#finding) | [v5 entropy](../../claims/Yin_C_G0927_v5.md#entropy) | Conditional atoms, determinant rate, reversible recursion, first-step entropy and list losses and final limitations. |
| [Finding](#finding) | [v4 setting](../../claims/Yin_C_G0927_v4.md#statement) | General unit, powers, recurrences and cost only. |
| [Finding](#finding) | [v4 separation](../../claims/Yin_C_G0927_v4.md#orders) | Simplicity under all positive powers. |
| [Finding](#finding) | [v4 lifts](../../claims/Yin_C_G0927_v4.md#gram) | Minimizer correspondence, lift changes and integral triangular block. |
| [Finding](#finding) | [v1 tori](../../claims/Yin_C_G0927_v1.md#torus) | Bilateral extension, shift, free coordinates, characters and constant phases. |
| [Finding](#finding) | [v1 density](../../claims/Yin_C_G0927_v1.md#density) | Contracting product, Gaussian scales, entropy gain, shattering, dilation and finite infimum used for v3 (A). |
| [Finding](#finding) | [v1 observation volume](../../claims/Yin_C_G0927_v1.md#weights) | Direction of the packing comparison only. |
| [Finding](#finding) | [v2 distortion](../../claims/Yin_C_G0927_v2.md#distortion) | Superadditivity and squared-distance series at the general v5 scope. |
| [Finding](#finding) | [v2 minimization](../../claims/Yin_C_G0927_v2.md#lifting) | Integer least squares, short windows and Haar image for coprime factors. |
| [Finding](#finding) | [v2 spanning](../../claims/Yin_C_G0927_v2.md#span) | Complete linear hyperplane bound for the v5 product. |
| [Finding](#finding) | [v3 schedule](../../claims/Yin_C_G0927_v3.md#statement) | Exact small-measure hypotheses and (A) only. |
| [Finding](#finding) | [v3 correction](../../claims/Yin_C_G0927_v3.md#correction) | Absolute constants, balanced support, product, multiplicities and common shift. |
| [Finding](#finding) | [C0209 statement](../../claims/Yin_C_G0209_v1.md#statement) | Parts A and B only for the Gram identity and fixed-polynomial exponential rate. |
| [Finding](#finding) | [C0209 argument](../../claims/Yin_C_G0209_v1.md#argument) | Saturated kernel, dual determinant and Toeplitz section with symbol given by the squared modulus of H. |
| [Finding](#finding) | [C0209 limit](../../claims/Yin_C_G0209_v1.md#fixed-input-limiting-consequence) | Passage from section length to window length for fixed H. |
| [Finding](#finding) | [Den09](../literature/Den09/Yin_U002.md#finite-section-determinant) | Theorem 2 at nonnegative symbols with isolated zeros. |
| [Finding](#finding) | [BV20](../literature/BV20/Yin_U001.md#bv20-gaussian-scale-entropy) | Lemma 9(ii)–(iv) with ordered covariances, bounded independent summands and invertible scales. |
| [Finding](#finding) | [PS91](../literature/PS91/Yin_U001.md#ps91-u001) | Lemma 1 normalization of the locally proved last-index bound. |
| [Finding](#finding) | [Measure convention](../../tasks/Yin_T_G0002_v1.md#contract) | Total logarithmic measure and comparison of scope only. |
