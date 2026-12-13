---
author: Yin
---

# Independent whole-proof review of near-antipodal pairs for the rotated dyadic determinant

<a id="finding"></a>
## Whole-proof finding

**I recommend acceptance of [C0917 v51](../../claims/Yin_C_G0917_v51.md#statement) for (A), (B) and the intermediate assertion under (8), with the qualifications below.**
I found no missing mathematical premise or loss in the stated constant.
The result gives a necessary condition under bounded normalized cost and a sufficient test for divergence.
In particular, the comparison of limiting pole orders with negative lifts is valid strictly above the transition depth, and the argument treats the possible atom on that line separately.
The argument supplies neither an opposing determinant upper bound nor a general exclusion of the remaining distributions.
It leaves open the [unrestricted question](../../tasks/Yin_T_G0002_v1.md#contract) adopted by [G0001](../../tasks/Yin_T_G0001_v1.md#contract).
This finding makes no Claim assessment or Task decision.

At 2026-12-13T00:12 UTC I completed this review as a separate Codex reviewer for Yin, the human record author.
I took no part in proposing, developing or repairing the proof and received no proposer discussion, defense or earlier verdict on v51.
I read the initial v51 text, tested the direct mathematical premises including estimates inside earlier proofs, and formed my first findings before consulting the corresponding R findings.
References to selected reviews in the mathematical inputs identified earlier evidence.
I checked the underlying arguments and source interfaces further during comparison.
The review assignment was updated with the closing digest during that comparison.
I reread the entire closing text, checked the changes and their consequences, and bind all line references and findings below to **47,931 bytes, lines 1–779, SHA-256 `F270877ED24413B6DA24412A440A14AC624713CF4538481A46CCB93F48D8F1BF`**.

For comparison only, the initial 47,267 bytes had SHA-256 `947C060E8662E74970411A923959728BC5686B2B5A758F52CCE937A921CB10EE`.
Reversing the observed differences in memory reproduced that digest.
Lines 36, 192–193 and 632 adjust mathematical typesetting.
Lines 68, 230, 261, 266, 269, 294, 307 and 309 specify approximate doubling, a common exponent, the two distance estimates and the uniform constants.
Line 506 takes a nonzero test so its degree is defined.
Lines 545–549 give continuity, measurability and local finiteness explicitly.
The two conclusions and the constant are unchanged.

### Scope, labels and tightness (lines 10–132)

The degree of a power counts the distinct images of all embeddings under that power.
A collision at some positive integer is exactly a root-of-unity quotient of distinct conjugates.
With house \(H_P>1\), equality up to torsion across powers \(a,2a\) would give equal conjugacy orbits after another power \(r\), with houses \(H_P^{ar}\) and \(H_P^{2ar}\).
Within a power the opposite sign would give a collision after squaring.
Thus the largest \(2a\)-bases survive all allowed torsion corrections.
In particular \(X-Y\) is a nonzero integer polynomial and its measure is nonnegative, even with its zero at the origin.
Choosing within one of each infimum gives one finite \(C_0\) since \(a\ge1\).

For \(a=2^r\) the full characteristic-polynomial congruence at \(2^{r+1}\) gives \(F_a/F_{2a}\in1+2az\mathbb Z[[z]]\) after reversal and division.
I checked the [trace argument](../../claims/Yin_C_G0345_v206.md#congruence) on the exterior powers of the integral companion matrix.
Walks other than repetitions have full period, giving the modulus on every coefficient.
In [v22](../../claims/Yin_C_G0917_v22.md#power), \(2^m\prod_{0\le\ell<m}(1-\ell a)/m!\) is integral at two and the root recursion divides by a unit at odd primes.
If the root is \(G_a\), the required root is \((A/B)G_a(-z)/G_a(z)\).
Successive removal of binomials and taking the formal logarithm give exactly the integral exponents and the divisor sum in lines 115–121.
Finite support would contradict the surviving divisor.

The signs are \(+,-\) at \(Z,-Z\) and \(-,+\) at \(W,-W\).
The two upper points have depth \(u_\beta\) and the two lower ones have depth \(u_\beta/2\).
Hence \(\sum_\beta u_\beta=2a\mu\) over exterior labels, \(\sum_l v_l=6a\mu\) and there are \(4k\) occurrences.
Circle roots and common torsion factors add no depth.
Here \(k\ge1\) counts the original exterior embeddings, without any restriction on the other embeddings or the correction degrees.

In (8) the tail is bounded by the supremum in (7) divided by \(L\).
The masses are at most \(M_0/3\).
Extract their scalar limit and use compactness on the normalized probabilities if that limit is positive.
A zero limit gives the zero measure directly.
Continuous upper-tail cutoffs remove any atom at infinity under (8).
**Qualification at line 98.**
I read “Mass at zero is allowed” as dispensing with a hypothesis at zero.
In fact \(\eta_i([0,t])\le k_i(t/k_i)=t\).
Testing by a continuous cutoff equal to one at zero and supported in \([0,t]\), then sending \(t\downarrow0\), gives \(\eta(\{0\})=0\) even without (8).
An assertion that a positive atom there can occur would be false.
No step needs such an atom or divides by its location.

### Fixed ranks and interpolation (lines 134–201)

I checked [v29 (A)](../../claims/Yin_C_G0917_v29.md#bounds) with \(b=a\), the corrected \(X,Y\), their full signed list and \(\Lambda=e^{M_0}\).
The product \(B_S\) of v29 has constant one and is admissible since its boundary modulus is \(e^{M_S}\le\Lambda\).
The mass bound through \(n_T-C_TJ_T\) excludes the \((k_0+1)\)-st occupied index there.
It implies nonemptiness at \(T=k_0+1\), \(N\ge\log a/(10M_0)\), and \(n_T-N<C_T J_T\) for each fixed \(T>k_0\).
Indeed \(J_T\le10M_0 n_T/\log a\), whence \(n_T\le2N\) eventually and \(J_T\le\min(4k,20M_0D)\).
This proves (1) with a single \(k_0\).
Since \(M_0<1/10\), eventually \(R\ge1\), \(N/R\ge\log a\), \(h/R\ge\sqrt{\log a}-1/R\) and \(h/N\le1/\sqrt{\log a}\).

The uniformity in this application comes from the following earlier estimates.

* The Euler exponents of \(X/Y\) are \(ae_n\), so its occupancy through \(n_T\) is \(T\).
  [v24 (1)](../../claims/Yin_C_G0917_v24.md#statement) bounds the radial log maximum divided by \(a\) by \(O(C_0+(1+M_0)(1+T)^2/a)\).
  The charge for \(X-Y\) away from zero is at most \(m(X-Y)\) by its nonzero integral initial coefficient.
  The spherical area comparison counts the common zeros separately, and substitution of \(z^l\) preserves the Euler occupancy at the scaled endpoint.
  In the gaps, the common analytic denominator and Schwarz estimate give exponential decay away from the exceptional centers.
  The binomial model error costs \(O(W_j/\sqrt B)\) from its logarithmic square sum.
  The [first discrepancy estimate](../../claims/Yin_C_G0917_v5.md#coefficient) survives padding by zero bases, giving the recursion in [v24](../../claims/Yin_C_G0917_v24.md#conclusion).
  Thus the log maximum bound can be uniform in \(T\) after a rank-dependent threshold, while the initial exponent mass \(W_T\) may depend on \(T\).
* In [v29's smoothing](../../claims/Yin_C_G0917_v29.md#smoothing) the shallow scales telescope separately per occurrence.
  At \(L=(\log a)/10\) their cost is \(O(M_0(1+L)^2 e^L/a)\).
  The deep scales pay \(\sum_m J_m/m\le2M_0/L\).
  The derivative identity removes the poles before the band cutoff, and the commutator is controlled by a weak maximal bound times a sum of \(L^1\) norm \(O(M_0/L)\).
  For fixed \(T\) this gives convergence in measure, enough since the smoothed full logarithm has \(L^2\) norm \(O(W_T)\).
  On the first quarter [v25 (7)](../../claims/Yin_C_G0917_v25.md#interpolation) therefore gives an absolute mass bound depending only on the common input bounds.
  For the remainder the first three harmonics cost at most \(2W_T\).
  The Fejér approximation in [v29](../../claims/Yin_C_G0917_v29.md#spacing) recovers orders through \(n_T-d\) with coefficient error at most \(2W_T\|p\|_\infty\sqrt{J_T/(d+1)}\).
  Taking \(d=C_TJ_T\) reaches the fixed tolerance of [v25 (9)](../../claims/Yin_C_G0917_v25.md#approximation), also for \(J_T=0\).
  This is why the mass cutoff can precede the choice of \(T\).
* The finite interpolation argument has no small-measure premise.
  I checked [v25's finite inputs](../../claims/Yin_C_G0917_v25.md#finite) through [C0147 v210](../../claims/Yin_C_G0147_v210.md#occupancy) and [v211](../../claims/Yin_C_G0147_v211.md#inputs).
  At \(t=\lfloor e^{L/32}\rfloor\) in that argument, divisor inversion up to \(t^4\) leaves a tail at most \(2\max|a_n|/t\).
  The earlier harmonic columns cost \(O(\max|a_n|\sqrt{t_{m/2}}L)\) on an octave, including the zero negative spectrum.
  The nonpositive damping spectrum and block ratio \(\lceil L^{12}\rceil\) then give the six-halving bound.
  The divisibility witnesses use full prime powers in the tested integer, giving the errors \(O(HL/t^2+H^3L^{11}/Z)\) at both sieve cutoffs.
  These estimates concern the same smoothed polynomial.
  The [energy argument](../../claims/Yin_C_G0147_v208.md#energy) gives doubling \(O(K^{20})\) from the \(O(K^9t)\) difference count there.
  For \(X_0=L^{1/4}\) and \(M'=C H\log L\ll X_0/(\log L)^2\), the logarithmic covering cost \(O(X_0^2+(M')^4\log^5 L+X_0(M')^3\log^3 L)\) is \(o(L)\).
  The small lifts allow the gcd path inside the rounding interval and leave \(J\ge e^{L/40}\).
  In [the recovery](../../claims/Yin_C_G0147_v211.md#ramanujan) all dilation indices divisible by \(d\) are grouped before truncation, and splitting the others modulo the dilation index retains progression step \(h\) even at common divisors.
  The fiber entropy bound removes at most \(L^{11}\) primes.
  The remaining reciprocal sum \(\gg X_0/\log L\) contradicts the \(O(M')\) integral bound since \(e^{4X_0}/J=o(1)\).
  For v25 (9) the finite-set kernel preserves the first \(D\) harmonics to the chosen tolerance and the reflected residual costs less than one in variation by Parseval.
  Thus neither a growing-rank estimate nor the asymptotic determinant lower bound of v25 is assumed.

At \(N=n_{k_0+1}\) the count condition of [v28](../../claims/Yin_C_G0917_v28.md#statement) holds eventually since \(a/\log(2+\log(2+a))\to\infty\).
The radial estimate [v27 (4)](../../claims/Yin_C_G0917_v27.md#statement) uses just this count.
The comparison degrees in its slab sum are bounded by the sum of occupied orders so far, independently of multiplicities.
Indeed the binomial logarithmic derivatives need each denominator only once, and \(\sum_{a'\le1/n}\sqrt{a'n}=O(1)\) over dyadic slab widths \(a'\).
The height term in the logarithm is absorbed after division by the number of intervals.
There is no degree restriction on \(X,Y\).

In [v26 (2)–(4)](../../claims/Yin_C_G0917_v26.md#reflection) the rescaling correction has total integration length at most \(2M_0\) and upper endpoint at most \(1/N\), including crossings.
The even cutoff through \(2N\) thus costs \(O(1)\) after normalization.
The signed weights \(\epsilon_l/a\), mass bound and one real measure meet [C0147 v213 (1)](../../claims/Yin_C_G0147_v213.md#statement).
Its [coefficient recursion](../../claims/Yin_C_G0147_v213.md#pair) gives the required bounded sum through the fixed rank without controlling occupancy through \(2N\).
This verifies both uses of v28, including its internal (6).

The [column](../../claims/Yin_C_G0147_v130.md#coordinates) of index \(d\) has density \(-2\log|1-e(dx)|\), of bounded square norm and coefficient \(1/j\) at \(jd\).
Using columns through \(N\) and subtracting the measure gives \(r_n\) through \(N\).
For \(F_*\) one instead subtracts only columns strictly below \(N\) from the logarithm.
No second harmonic survives below \(N+h\).
For \(m=N+h\), the [two Poisson modulations](../../claims/Yin_C_G0917_v26.md#test) cost at most \(2\sum_{l\notin S}(e^{mv_l}-1)/(am)\le2M_0a^{\alpha_0(1+h/N)-1}=o(1)\).
Conjugation preserves signs and the cutoff, giving real Taylor coefficients.

Since \(D_l=-\gamma_l^{-1}(1-\gamma_l z)/(1-z/\bar\gamma_l)\), the negative logarithmic derivative in \(U_S\) has precisely the required sign and multiplier \(n/N\).
After division by \(z^N\) the multiplier becomes \(1+j/N\) at order \(j\), including the nonzero constant.
The kernel of \(t_+\chi_0(t)\) is bounded by \(O(\min(N,1/(N\|x\|^2)))\) by two differences, so its \(L^1\) norm is uniformly bounded.
Each boundary logarithmic derivative contributes one before scaling.
The Blaschke product clears every pole and has modulus one on the boundary and \(e^{-\sum_S v_l}\) at zero.
It has at most \(\min(4k,M_0D/\alpha_0)\) factors.
These facts give all of (2) for the original witnesses, with \(K,N,h\) unchanged by the cutoff.

### Contours, paths and small scales (lines 203–366)

For \(\mathcal W\) the shallow interpolation costs at most \(2M_0/\sqrt a\) at \(N\).
Here \(V\) is subtracted from \(U_S\) and the coefficients agree through \(N\).
The boundary norm of \(B_*\mathcal W\) and the atomic mass are bounded.
The disjoint-arc covering argument gives the weak maximal estimate, and summing \(1/A_j\) under doubling gives (3).
Only [the construction](../../claims/Yin_C_G0917_v34.md#meromorphic) and [local estimates](../../claims/Yin_C_G0917_v34.md#contour) are used.
Raising a negative upper base of maximal modulus to any power at least two gives modulus greater than every positive base modulus.
Neither the global angular conclusion of v34 nor [the powered-list conclusion of v41](../../claims/Yin_C_G0917_v41.md#statement) can be invoked on that premise.

Fix \(C,\epsilon,A\) first.
At a reached center the nearby retained atoms each weigh \(\gg u\) in an arc of length \(O(u)\) about \(x_j\), using the whole circle when necessary.
There are \(O(A_j)\) of them.
Adjacent depths have ratio bounded by \((1+2e^{M_0}r_j)/(1-2e^{M_0}r_j)\) in either direction.
Before a first exit a simple path uses only those nearby centers, and even the last segment has length \(O(r_j u)\).
Since \(A_jr_j=Aa^{-2\delta}(3/8)^j\), neither the centers nor their disks can escape.
Summing the circumferences controls every boundary component.

The radii can avoid the finitely many tangencies and triple intersections at each choice.
Every boundary point lies outside every open disk of the retained list.
For the centers within \(4\rho_0u\), distance at least \(r_jv_l\) and \(1-|z|^2=O(u)\) give \(|D_l|\gg r_j\).
The other centers are at distance at least \(2\rho_0u\), giving \(|D_l|\gg1\).
The Poisson bounds follow by summing \(u/(u^2+\|x_j-y\|^2)\) over doubled annuli against the maximal-function measure.
They bound both the analytic product and \(\sum(1-|D_l|^2)\) by \(O(A_j)\).
For the far factors \(-\log|D_l|\ll1-|D_l|^2\), yielding the displayed bound on \(\mathcal W\).

The counterclockwise outer and clockwise inner contours have total index one on the component and zero in holes, even with another component inside.
In \(-aNz^{N-1}\mathcal W\) the term \(aNV/z\) is regular and each \(D_l'/D_l\) contributes residue one with its assigned sign.
Boundary length and \(|z|^{N-1}\ll\exp(-y+O(A_jr_j y))\) give (4), even with an extra \(r_j\) available in front.
In particular
\[
 \frac{A_j\log(2/r_j)}{y}
 \le A(3/4)^j\left(2\delta+\frac{(2j+1)\log2}{\log a}\right).
\]
Thus \(C_4=2\) suffices in line 294.
One small fixed \(\delta\) makes the term proportional to it cost at most \(\kappa y/4\).
The remaining positive errors together cost at most another \(\kappa y/4\) eventually, uniformly in \(j\).
Using \(\log a-y\le-\kappa y\) leaves a polynomial in \(y\) times \(e^{-\kappa y/2}\), uniformly vanishing.
The integer count is zero.

At a stop \(C_5 A_jr_j\le a^{-\delta}\) eventually and \(2|Z_\beta|\ge2e^{-M_0}\) excludes the same label.
The charged endpoint is the current positive upper label.
Otherwise squaring the matched \(W_{\beta'}\) gives the next \(Z_{\beta'}\).
Doubling increases circular distance by a factor of at most two, so \(c_{j+1}\le(c_j+d_j)/(1-d_j)\).
The summable \(d_j\) give the product bounds in line 320, preserving \(c_j\le2C+2\), the depth threshold and, by \(G_A\), the maximal bound.
The growing lower depth bound forces termination and yields (5) uniformly.

At each step the same component bijection is used for all starts.
Distinct continuing upper labels therefore have distinct lower occurrences and distinct next upper labels.
Induction gives injectivity within each stopping step.
A repeated endpoint at different steps costs the geometric factor \(2\) for \(p=1\) or \(4/3\) for \(p=2\), as in (6).
A starting depth at least \(b_0\) gives terminal depth at least \(b_0/2\) uniformly, including moving thresholds.

A lift at scale \(S'\) forces \(S'v_l\ge v_-\) and angular distance at most \(T_0/(2\pi S')\).
For \(Z,-Z\) the observing angles are \(x,x+1/2\) respectively.
For either lower sign use \(2x\), since the depth doubles too.
Once the starting depth threshold holds, the event outside the three bad sets lies in the union of preimages of arcs about starts in the deterministic set \(I\).
Each map preserves probability, so this part of the event has probability at most \(6C\) times the sum of those starting depths.
There is no inference from small angular length to a small number of labels.
For \(1\le S'=o(R)\), both \(D/S'\) and \(k/S'\) diverge.
The first ensures the starting threshold, and the second sends the terminal cutoff \(k v_-/(2S')\) in the variable \(k u_\beta\) to infinity.
Apply eventual inclusion at the fixed \(\delta\), (8), then let \(A\to\infty\).
This gives \(\mathcal P(R)\) on every required subsequence, vacuously on bounded ones.

### From finite agreement to a nonconstant denominator (lines 368–443)

All extractions can follow the prescribed weak limit of \(\eta_i\).
In [v40 (2)](../../claims/Yin_C_G0917_v40.md#statement) substitute \(D_i=R_i,\ m_i=h_i\), retaining \(N_i\).
I checked why this only uses the smaller-scale pole hypothesis.
The common analytic normalization preserves the quotient and real coefficients and gives \(|B_i(0)|\ge c>0\) uniformly in v40 (5).
The [entropy collision](../../claims/Yin_C_G0147_v199.md#collision) uses real coefficient energy at most two.
With threshold \(c/2\) the rounding mesh is \(c/8\) and restoring the discarded tails costs less than \(c/4\).
The common shifts occupy at most a fixed number of positions and the output entropy is strictly smaller than the input entropy by (5) there.
After removing a common monomial the small coefficient at zero forces \(Q_i(0)K_i(0)=P_i(0)\) and \(Q_i(0)\ne0\).

A first discrepancy at \(j_i<\lfloor C R_i\rfloor\) has \(j_i/N_i\to0\) and \(\mathcal P(j)\).
The [finite conclusion of v39](../../claims/Yin_C_G0917_v39.md#finite) through \(j_i-1\) suffices because \(\partial Q_i\) has zero constant.
The error through \(j_i\) in v40 (7) has quadratic norm \(O(j_i/N_i)\) after truncating differentiated polynomials, irrespective of higher degrees.
Regularizing the bounded number of binomials first makes the quadratic division loss at most \(c/8\), and then the error costs at most \(c/8\).
The leading integer discrepancy would force a coefficient of modulus at least \(3c/4\).
Thus the length bound precedes the choice of \(C\).
Successive integer multiples give \(l_i\le h_i\), \(l_i/R_i\to\infty\), with no demand for one threshold valid at every multiple.

Stabilizing the finite lists and discarding terms whose exponents divided by \(R_i\) diverge preserves both constants and the congruence strictly below the first discarded order within the original horizon.
The shortened \(l_i/R_i\) still diverges.
Eventual signs define a translation-invariant order modulo eventual equality, hence a torsion-free finitely generated group.
Evaluation on representatives of a basis is additive and eventually respects every required finite identity.
Normalized images converge on a generating set and hence on the group.
The integral Laurent gcd includes common content.
Least exponents add, so the normalized gcd has nonzero specialized constant and cancels in \(\mathbb Q[[z]]\).
The reduced pair has nonnegative ordered supports, eventually distinct specialized terms within each support and degrees \(O(R_i)\).
Coprimality is required in the Laurent ring, without a corresponding assumption on the specialized pair.

For [v39 (6)](../../claims/Yin_C_G0917_v39.md#zero-face), \(R_i=o(l_i)\), \(l_i/N_i\to0\) and \(\mathcal P(R)\) hold.
I checked the underlying distinction between its three assertions.
A finite weight truncation has a strict positive margin to the next discarded weight.
Subtracting the already localized predecessors and shifting by \(d_i\) changes the derivative parameter to \(N_i+d_i\) and introduces no interior pole.
The squared binomial denominator clears the derivative, with bounded norm since the subtracted degrees are \(O(R_i)\).
On an unbounded scale tending to infinity the available interval at a fixed weight has length comparable to that scale and all kernel shifts are smaller in order.
On a bounded scale the kernel is trivial by eventual nonzero integer images and a single coefficient suffices.
The complete case descends in rank at a largest basis scale using v37 exclusion and [v36 part 1](../../claims/Yin_C_G0917_v36.md#half-plane).
The finite case retains the horizon in the group and descends on the last unfinished weight.
The prescribed-scale assertion uses the already proved complete case on each coefficient, even for zero limiting map.
In [v38](../../claims/Yin_C_G0917_v38.md#coprime) independent parameters preserve coprimality after grading and prevent cancellation of the unit coefficient at a prime outside the allowed binomials.
Reduction of the scaled Bézout identity in the residue power series domain forces the constant to be a unit there.
This yields divisibility of \(Q'_0\) with multiplicities and initial scalar \(\pm1\), without imposing binomial divisibility on all of \(Q'\).
The binomials have zero mean logarithm and the integral cofactor has nonnegative measure by extremal Jensen, so \(m(Q'_0)=0\).

For [v37](../../claims/Yin_C_G0917_v37.md#statement) both \(l_i/R_i,N_i/R_i\to\infty\), and \(\partial\) preserves the order of the congruence.
Here the witnesses are the original ones in (2).
The pole sum is at most \(M_0\), so v37 (2) gives \(m(Q')\le m(Q'_0)+M_0=M_0\).
For the boundary integral, \(O(R_i)\) Blaschke factors of unit boundary modulus give \(\mathbb E(1-|b_i^*(v)|)\ll v\) by the single-factor Jensen formula.
The bounded quotient test in [v37 (3)](../../claims/Yin_C_G0917_v37.md#blaschke) passes first to the character law, then to \(v=0\), then to the unbounded quotient, giving \(\int|P'/Q'|\le H\).
For exclusion below \(\rho>0\), a separate fixed cutoff above \(v_+/\rho\) leaves all retained depths strictly beyond each chosen rectangle with the same Taylor data.
A countable cover suffices.
The region is empty for \(\rho=0\).

If \(Q'\) were constant it would be \(\pm1\).
Every coefficient of \(P'\) then has modulus at most \(H\).
For \(t\) nonzero terms the integer-frequency inequality gives \(26H\ge\sum_{j=1}^t1/(j+1)\ge\log((t+2)/2)\), since the specialized absolute integrals converge by character convergence.
Consequently \(Ht\le2(1+H)e^{26H}\).
Choose one fixed \(T>k_0+2(1+H)e^{26H}\).
All \(T-k_0\) occupied entries from \(N_i\) through \(n_T\) lie strictly within the agreement interval by (1), contradicting that length bound.
This uses the calculation of [v40](../../claims/Yin_C_G0917_v40.md#length) without its one-line hypothesis or conclusion (4).

For every finite set of strictly positive differences, \(\nu_i\) is eventually positive on the whole set.
The [reciprocity argument](../../claims/Yin_C_G0917_v36.md#reciprocity) uses the upper limit from continuous truncation of the logarithm.
Since \(e^{M_0}<2^{1/8}<5/4<\theta\), with \(\theta^3-\theta-1=0\), the leading integer coefficient must eventually be a unit.
Each monic irreducible factor has measure below \(\theta\) in the multiplicative convention.
Zero is excluded, \(z-1\) accounts for the exception at one, and Smyth gives reciprocity of the other factors.
Injectivity on the support and its reflection lifts the identity up to sign.

The [coprimality argument](../../claims/Yin_C_G0917_v36.md#coprime) separates supports in one primitive coordinate, giving monomial end coefficients and a nonzero resultant also after complexification.
Choose the other coordinates in a complex neighborhood so the resultant is nonzero at flow parameter zero.
Its zeros along the flow are countable, and each excludes only finitely many last coordinates.
On disks with zero-free denominator boundary the product of numerator values at denominator zeros is holomorphic by the residue sums and Newton recurrence.
It cannot vanish identically on any parameter neighborhood by the preceding choice.
Its torus zero set is null by the identity theorem and Fubini.
Countably many disks and neighborhoods give the required whole-plane conclusion, including exclusion of identically zero restrictions almost surely.
Haar translation and the absolute integral then preclude an imaginary-axis pole on any bounded interval almost surely.
A normalized irreducible factor of width zero divides \(Q'_0\), hence some binomial.
In its primitive coordinate a root of unity would give a nonintegrable pole on almost every circle fiber by complex coprimality.
Thus \(w>0\).
These arguments use no assumption confining positive zeros to a line.

### The pole order strictly above the line (lines 445–522)

For the stated convergent sequences the finite sums converge locally uniformly.
On a circle avoiding both limiting zero sets the residual divided by \(b_i^*q_i^2\) tends uniformly to zero, giving the asserted quotient convergence there.
A disk centered at \(s_0\) can have radius less than both \(\pi/2\) and \((\Re s_0-\rho)/3\), and be shrunk to avoid all other relevant zeros.
Rouché on the disk and on smaller concentric disks fixes the total number of lifts and forces them all to approach \(s_0\).
The exponential substitution has nonzero derivative and period \(2\pi\mathrm i R_i\), so the small disk preserves orders and cannot contain two copies of one occurrence.
These are zeros of \(b_i^*\) before any cancellation.

Set \(\rho_i=R_i/D_i\).
Then \(a_i=e^{t_i\rho_i}\), and \(-z_iD_l'/D_l=R_i\partial_s\log D_l(z_i(s))\).
The original factor \(1/(a_iN_i)\) therefore becomes \(1/(a_it_i)\) in (9), with the indicated sign.
Removing the logarithmic derivatives of the lifted linear factors leaves a holomorphic remainder.
The boundary bound after multiplying by the inverse exponential and \(s^n\) gives signed power sums of size \(O_n(t_i e^{-t_i(v_--\rho_i)})=O_n(\Delta_i)\).
At \(n=0\) the integer count difference vanishes eventually.
The fixed sum of the counts is thus \(2m\).

For monic coefficients \(c_j\) in descending order and power sums \(S_j\), \(j c_j=-\sum_{r=1}^j c_{j-r}S_r\), \(c_0=1\).
Bounded roots and fixed \(m\) give coefficient differences \(O(\Delta_i)\) by induction.
The polynomial \(C_i^-\) stays separated from zero on the circle, so \(H_i,H_i'=O(\Delta_i)\) there.
Replacing \(H_i'/(1+H_i)\) by \(H_i'\) costs at most a constant times
\[
 \frac{e^{t_i v_+}}{a_it_i}\Delta_i^2
   =t_i e^{t_i(\rho_i+v_+-2v_-)}\longrightarrow0.
\]
Both exponent margins are strict.
This argument gives no such estimate at \(\Re s_0=\rho\).

The linear term is \(L_i'/t_i-L_i\).
The finite alternating derivative sum satisfies \(g_i+g_i'/t_i=C_i^- f\) by telescoping and converges uniformly to \((s-s_0)^m f\).
Integration by parts on the circle therefore leaves the integral of \(-C_i^- f L_i\), which vanishes because its denominator has been cleared.
The holomorphic error pairs to zero and the boundary error pairs to \(o(1)\).
A limiting pole of order \(k>m\) would give a nonzero residue with \(f=(s-s_0)^{k-m-1}\), also when \(m=0\).
Hence at least the limiting order is available among the negative lifts alone.
Equal sign counts by themselves would not imply this bound.

### The measure of zero depths and the arithmetic second moment (lines 524–616)

Separation of the finite support in one integer direction bounds the degree in that circle variable.
On bounded real intervals the coefficient length is bounded and the constant monomial still gives a coefficient of modulus one even after shifting to ordinary exponents.
Jensen and the degree bound control the mean below, and each centered linear-factor logarithm has uniformly bounded square integral by comparison near zero with \(1+|\log|y||\).
Thus the square estimate of [v37](../../claims/Yin_C_G0917_v37.md#means) extends across zero.
Truncation gives continuity there and Fubini applies on the test support.
At a zero of order \(k\) the logarithmic singularity gives \(2\pi k\) in the plane Laplacian.
Averaging with \(\psi\) of integral one eliminates \(\psi''\) by Haar translation and leaves exactly \(2\pi\int X_f\,d\chi\).

The closing lines 545–549 are valid.
Positive continuous compact tests give lower semicontinuous counts by persistence on disjoint disks, with value zero on identically zero restrictions.
Increasing such tests gives measurability on open depth sets.
On bounded intervals the weighted counting measures are finite for each character and a smooth majorant bounds the average.
Differences of nested sets and increasing unions then give Borel measurability there, and exhaustion covers the line.
The resulting locally finite positive measure represents \(U''\), so the continuous \(U\) is convex.
The imaginary-axis exclusion removes its atom at zero and the rectangle exclusion removes \((0,\rho)\).

The zero-weight face has logarithmic Mahler measure zero and \(U(+\infty)=0\).
Reciprocity gives \(U(-v)=wv+U(v)\), so the slopes at the two ends are \(-w,0\).
Symmetry and the absence of an atom at zero give \(b_0=w/2\).
Integrating the tail \(-U'_+(v)=\omega((v,\infty))\) for \(v\ge0\) gives the kernel \((x-v)_+\).
At zero and after integration in \(v\) this gives respectively \(\int v\,d\omega=m(Q')\) and \(2\int_0^\infty U=\int v^2\,d\omega\), with no finiteness required in the second identity.

Order preservation gives \(d_i/R_i\to w\).
A positive averaged count gives a right-half-plane disk with a zero and zero-free boundary for a nonidentically zero restriction.
For sufficiently small simultaneous perturbations of phases and normalized exponents the boundary change is less than this disk's positive minimum boundary modulus.
Every fixed nontrivial character has eventually zero mean under the phase law, so trigonometric approximation gives weak convergence to Haar.
The open neighborhood of phases is consequently hit for every sufficiently large \(i\), also for bounded \(R_i\).
This gives a root of \(Q'_i\) strictly inside the circle.

For \(f_i\), continuous truncation from below gives \(\limsup_i f_i(v)\le U(v)\) at each fixed \(v\).
For the half-line estimate the fixed cofactor has initial exponent zero and eventually specializes to an ordinary polynomial of bounded length.
All specialized binomial orders are positive, so the specialized face has circle roots only and radial log mean zero.
The single-factor case \(m_0=1\) requires \(p<1\), and for \(m_0>1\) Hölder with \(m_0\) equal exponents reduces the estimate to \(pm_0<1\).
The circle integral for each factor is independent of its integer order and uniformly bounded up to radius one by the stated linear lower bound near angle zero.
For the empty product the face is a unit.
All other normalized exponents stay above a common \(c>0\) eventually.
Division by the face away from its null set and \(\log(1+x)\ll_p x^p\) give \(0\le f_i(v)\ll e^{-cpv}\), the lower bound by Jensen at the unit constant.
Fatou on the majorant minus \(f_i\) gives the required upper limit of integrals.
Weak convergence alone would not justify this direction.

Both end coefficients of the specialized polynomial are units, so a monic irreducible factor with an off-circle root is the minimum of a nontorsion algebraic unit.
For its **own** degree \(d\), [C0855 v2 (SC17)–(SC20)](../../claims/Yin_C_G0855_v2.md#raw-p-two-norm-descent) give \(d\sum\log^2|\alpha_j|\ge1/10\), counting all embeddings.
I checked the reciprocal endpoint of that bound.
The disk with one slit has capacity \(r\cosh^2(v/2)\) by the interval image under the Joukowski map.
Comparison of the Green functions on the common exterior bounds the logarithmic increment by the sum of the increments.
The contour formula for the shifted Hankel determinants gives exponent \(h(h-1)\) on the transfinite diameter bound.
At a fixed input the remaining contour constants are of order \(O(h)\) in the upper logarithmic cost, and exterior level curves decrease to the required capacity.
The congruence modulo four gives the integral square root of the product at powers two and four.
At the power-stable endpoint the branch points are simple and disjoint, so nonrationality gives infinitely many nonzero integral shifted determinants.
Writing \(d_*\) for this endpoint's degree, pairing the two signs of each radial logarithm in (SC14) at \(s=1,\ t=1/d_*\) gives \(0\le10E_2-1/(2d_*)\).
The sum of squared logs over the endpoint's embeddings is \(2E_2\), giving the squared floor \(1/10\) there.
In each ordinary norm descent the embedding sum changes by \(e/f\) and degree by \(1/(ef)\), so the squared norm is multiplied by \(1/f^2\le1\).
The nonreciprocal endpoint has norm at least \(2\log\theta>1/\sqrt{10}\).
Thus the specialized factor needs no power-stability hypothesis, no degree restriction from the original minimum and no assumption on a Mahler operator.

Enlarging both nonnegative factors to the whole \(Q'_i\) preserves the floor, including repeated irreducibles.
Jensen contributes \(R_i\log^2|p|/2\) after integration for each inside root.
Reversal pairs these roots with outside roots and circle roots contribute zero.
Consequently
\[
 \frac1{10}\le d_i\sum_p\log^2|p|
   =4\frac{d_i}{R_i}\int_0^\infty f_i
   \quad\Longrightarrow\quad
 \frac1{10}\le4w\int_0^\infty U
   =4b_0\int v^2\,d\omega .
\]
This verifies (11) with \(1/40\).

### Transfer and the original normalization (lines 618–779)

Enclose the product test strictly inside \(J\) with \(v_->\rho\).
Choose \(0<\epsilon\le1\) so \(v_->(1+\epsilon)\rho_i\) eventually.
Every lift into \(J\) then satisfies the initial threshold, and the half-turn and doubling calculation puts the underlying label of each negative lift into \(I_i\) at the retained angles.
Membership in \(I_i\) is existential over observing angles.
The set and its matching are fixed before averaging \(Y_{i,f}^I\) over **all** angles.

For clarity, clearing the Taylor congruence gives
\[
 (Q'_i)^2 A_{*,i}-B_{*,i}\big(P'_iQ'_i+
  (Q'_i\partial P'_i-P'_i\partial Q'_i)/N_i\big)=z^{l_i}V_i .
\]
Here primes label the reduced polynomials.
The degree and length bounds make the derivative term \(O(R_i/N_i)\) on the disk.
The holomorphic quotient \(V_i\) has bounded \(H^1\) norm by radial means.
At depth \(v>0\) the expected absolute residual is \(O(e^{-v l_i/R_i}+R_i/N_i)\).
Disk averaging in a slightly larger compact set gives the expected supremum bound on \(J\).
Discarding a vanishing probability therefore ensures uniform convergence of the residual there.
Jensen at radius \(e^{-1/R_i}\) gives \(\mathbb E[-\log|b_i^*(1)|]\le M_0\), hence the stated additional loss for \(\xi\).
The bounded denominators have locally uniformly convergent subsequences by Cauchy estimates and diagonal extraction, and the limit has modulus at least \(\xi\) at one.

For a good limiting character with \(X_f>u\), the finitely many positive-weight zeros have disjoint disks whose test minima times orders sum to more than \(u\).
The pole order calculation forces \(Y_{i,f}^I>u\) on the extraction.
Failure of a neighborhood with an eventual threshold would produce retained angles converging in phase with the opposite inequality, contradicting that extraction.
This also covers a character with no approximating retained sequence.
The increasing open unions in line 674 allow the open-set lower bound for the unconditioned phase laws and subtraction of the discarded probabilities.
Letting \(\xi\downarrow0\) and applying Fatou to the tail probabilities over \(0\le u\le L\) leaves \(O(L/A)\).
There is no independence assumption on the good angles and no expectation estimate on the discarded counts.

The imaginary coordinates are \(R_i(\theta-\alpha+2\pi n)\).
Their intervals tile the real line as \(\theta\) ranges over one period, giving \(1/(2\pi R_i)\) after averaging \(\psi\).
The plane Laplacian cancels the \(2\pi\), giving one term per label at \(R_i u_\beta\) and one at \(R_i u_\beta/2\), with prefactor \(1/R_i\).
This includes bounded scales and all periodic copies.

Write \(g(v)=\phi(v)+\phi(v/2)\).
For a stop at step \(j\), a nonzero test or its perturbed counterpart requires terminal depth \(\gg_g 2^j/R_i\).
There are \(O_g(2^{-j}R_i)\) such endpoints by the exterior mass bound.
Injectivity within that step and (5) thus give a vanishing normalized error for each fixed \(j\) by uniform continuity and a summable \(O_g(2^{-j})\) bound for the full contribution.
For the chosen \(A,C,\epsilon\), one fixed \(\delta\) works, so eventual inclusion in \(E_i^*\) suffices.
Since \(x=k_i u_\beta\) and \(\tau_i=R_i/k_i\), the integrand \(g(2^{-j}\tau_i x)/(\tau_i x)\) against \(\eta_i\) gives exactly the normalized endpoint sum.
For \(\tau>0\) the supports for fixed \(j\) stay jointly away from zero and infinity, giving uniform convergence.
For \(\tau=0\) the quotient is bounded and the support escapes to infinity, where (8) applies.
The tail bound allows summation after these limits.
The upper bound is independent of \(A\), so first let \(A\to\infty\) at fixed \(L\), then \(L\to\infty\).
The dilated measures have summable first moments because \(\int v\,d\sigma\le M_0/3\).
They are locally finite in sum on the open positive axis.
Positive smooth tests therefore give (12) on Borel sets strictly above \(\rho\).

If \(\tau=0\), only the point \(\rho\) could carry positive depth mass.
For \(\rho=0\) this contradicts \(b_0>0\), and otherwise the product in (11) would equal \(m(Q')^2\le M_0^2<1/40\).
Thus \(\tau>0\).
For the unrestricted positive-depth count I checked [v37 (6)–(7)](../../claims/Yin_C_G0917_v37.md#transfer) separately.
Take a small disk around an isolated zero of \(q_\chi\) of order \(k\) with \(p_\chi\) zero-free and \(q_\chi,b^*\) nonvanishing on the boundary.
If \(b^*\) has \(\ell\) zeros there, the residual gives \(q_i^2 a_i^*\to b^*p_\chi q_\chi\) on the boundary.
Rouché gives the eventual counts \(\ell,k,\ell+k\) for \(b_i^*,q_i,q_i^2 a_i^*\), respectively.
The numerator \(a_i^*\) has \(\ell-k\) zeros there, so at least \(k\) poles remain after cancellation.
The lift equality in (7) holds also for compact \(0\le\phi\le1\), by rescaling to \(\phi\le v\) on the support and canceling the scalar.
Using the count bound \(4k_i\) in that equality and exhausting the positive axis gives \(b_0\le4/\tau\).
Only the full count is justified on the transition line.

Both \(b_0\rho\) and \(\rho\,\omega(\{\rho\})\) are at most \(m(Q')\) when \(\rho>0\).
For \(\rho=0\) the line contributes zero.
Above it the second-moment multiplier in (12) is \((1+1/4)/(1-1/4)=5/3\), and \(\int v^2\,d\sigma=\tau\int x\,d\eta\).
Hence
\[
 \frac1{40}\le b_0\int v^2\,d\omega
 \le M_0^2+\frac4{\tau}\frac53\,\tau\int x\,d\eta .
\]
This proves (13) for the originally prescribed limit.
No convergence of first moments is needed.
The continuous tests \(\min(x,L)\), valued \(L\) at infinity, give the lower semicontinuity bound with \(k_i\sum_{E_i^*}u_\beta^2\), using the original \(k_i\) and counting each exceptional upper label once.

The threshold \(c(M_0)=3(1/40-M_0^2)/20\) is strictly positive.
The exceptional sets increase as \(\delta\downarrow0\).
If (A) fails, take \(c'\) strictly between its outer limit and \(c(M_0)\).
Each corresponding lower limit is less than \(c'\), so for any \(\delta_j\downarrow0\) one can choose strictly increasing \(i_j\) with \(k_{i_j}\sum_{\beta\in E_{i_j}(\delta_j)}u_\beta^2<c'\).
This gives (7) on that subsequence and eventual inclusion for every fixed \(\delta>0\).
Every further extraction still has the upper bound \(c'\), contradicting (13).
Failure of divergence in (B) gives a subsequence of bounded normalized cost, whose lower limits in (A) are bounded above by the original upper limits.
At the first dyadic crossing, \(u\le a_i\mu_i<2u\) eventually on a shrinking sequence, giving \(6a_i\mu_i<12u<(\log2)/8\).
The window assertion concerns this tail.
Lines 774–779 describe the limits of the method.
In particular the argument gives no estimate excluding the required normalized exceptional mass and proves no realization of an infinite limiting moment by arithmetic inputs.

### Sources and limits of reliance

I found adequate support for the substantive inputs at the scopes used.
The following source checks supplement the locators in v51, in particular for compactness and Newton's identities.
I accept the established statements at the indicated hypothesis and application depth.
I did not re-audit entire external proofs or undertake a proof-assistant verification.

* I checked the retained [JKS24 v2, Theorem 1.1(i), pp. 3–4](../../literature/pdf/JKS24.pdf#page=3), including the single-period equality, and [Smy71, p. 169](../../literature/pdf/Smy71.pdf#page=1) for the strict product threshold and exclusions.
  I checked [PR04b, §2, p. 482, (1)](../../literature/pdf/PR04b.pdf#page=2) for the angular normalization only.
  Both v51 and the current v37 use the correct section.
  The distributional step follows from the local logarithm calculation in v37.
* For zero counts I checked [Sha23, 14 May 2023, Corollary 7.26, p. 73](../../literature/pdf/Sha23.pdf#page=73), [Theorem 7.43, p. 81](../../literature/pdf/Sha23.pdf#page=81) and [Corollary 7.44, pp. 83–84](../../literature/pdf/Sha23.pdf#page=83).
  The disk applications have strict domination on the boundary.
  The component count sums the simple contour formulas with their respective orientations.
  I verified [Mas12, Problem 7(a), p. 2](../literature/Mas12/readme.md#newton-identity-selected-attribution) in the original for the general Newton recurrence over \(\mathbb C\), before the modular exercise.
* I checked [Wal18, §7.2, Proposition 7.2.4, pp. 64–65](../literature/Wal18/Yin_U001.md#wal18-u001) in the January 2018 text for probabilities on compact metric spaces.
  In [Keh25, May 2025, pp. 36–40](../../literature/pdf/Keh25.pdf#page=36) I checked Theorem 3.45, Lemma 3.50 and Proposition 3.57(1) for nonnegative monotone limits, Fatou and Hölder.
  For the product integrals I use the first equality of Remark 3.54 on the sigma-finite spaces here, also with factors exchanged.
  Its last outer differential on p. 39 prints \(d\mu_1(y)\) where the variable in the second space requires \(d\mu_2(y)\).
  The tests here use the respective measures on their own factors.
* I compared the actual power, radial and interpolation arguments with [R1522](Yin_R_G1522_v1.md#finding), [R1543](Yin_R_G1543_v1.md#finding), [R1544](Yin_R_G1544_v1.md#finding), [R1545](Yin_R_G1545_v1.md#finding), [R1547](Yin_R_G1547_v1.md#finding), [R1546](Yin_R_G1546_v1.md#finding) and [R1553](Yin_R_G1553_v1.md#finding).
  I reused the Ahlfors disk estimate at [v20 (6)–(7)](../../claims/Yin_C_G0917_v20.md#ahlfors), with normalized area and distinct preimages.
  Enlargement by a factor strictly between one and two suffices inside the doubled disk.
  The finite argument uses [Ked07 at modulus one](../literature/Ked07/Yin_U001.md#siegel-walfisz) and [San20 v5](../literature/San20/Yin_U001.md#local-regularity) at the finite-group scope and source qualifications of [R1544](Yin_R_G1544_v1.md#source-completeness-earlier-findings-and-limits).
  I checked the local one-sided phase convention, the two identical smoothing parameters \(1/(128M')\) and translated estimates against [R1526](Yin_R_G1526_v1.md#finding) and [R1527](Yin_R_G1527_v1.md#finding).
* I compared [R1548](Yin_R_G1548_v1.md#finding), [R1557](Yin_R_G1557_v1.md#finding) and [R1563](Yin_R_G1563_v1.md#finding) for the rank estimate, retained-list geometry and witnesses.
  The current derivative attribution and the restriction to retained atoms are in place.
  For the harmonic column, scaled first coefficient and common area normalization I also compared [R1383](Yin_R_G1383_v1.md#finding), [R1162](Yin_R_G1162_v1.md#finding) and [R1514](Yin_R_G1514_v1.md#finding).
  I checked [R1558](Yin_R_G1558_v1.md#finding), [R1559](Yin_R_G1559_v1.md#finding), [R1560](Yin_R_G1560_v1.md#finding), [R1561](Yin_R_G1561_v1.md#finding) and [R1562](Yin_R_G1562_v1.md#finding) at the torus, localization and derivative interfaces.
  The attribution in v38 distinguishes the local Bézout argument from the one-variable conclusion.
  I compared [R1473](Yin_R_G1473_v1.md#finding) at its rounding and collision scope.
  I used the actual collision calculation in C0147 v199 through line 119, before the exactness step, as in R1553.
  I compared [R1086](Yin_R_G1086_v1.md#raw-p2-whole) for the unit bound, including its Dim19 capacity and BNZ22 shifted Hankel inputs at their recorded scopes.
  These comparisons concern the mathematical passages inspected and do not assume byte identity of every historical input or extend an earlier review to the rotated matching.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0917_v51.md#statement) | Closing digest above, all degree and product hypotheses, exceptional labels, (A), (B), constants and first crossing. |
| [Finding](#finding) | [Intermediate assertion](../../claims/Yin_C_G0917_v51.md#tightness) | All choices of exceptional supersets, (7)–(8), compactification, qualification at zero and further extraction for each prescribed limit. |
| [Finding](#finding) | [Orders and scales](../../claims/Yin_C_G0917_v51.md#scales) | Integral root, divisor survival, signs, multiplicities, (1) and horizon limits including bounded scales. |
| [Finding](#finding) | [Analytic witnesses](../../claims/Yin_C_G0917_v51.md#witness) | Both interpolations, regularity, sign, cutoff range, norms, degree, reality, pole mass in (2) and maximal bound. |
| [Finding](#finding) | [Components](../../claims/Yin_C_G0917_v51.md#matching) | (3)–(4), common radii, geometry, all oriented boundaries and uniform choice of the exponent. |
| [Finding](#finding) | [Paths](../../claims/Yin_C_G0917_v51.md#iteration) | Both partner cases, angle and depth recursion, uniform termination estimates, per-step injectivity, (5)–(6) and moving threshold. |
| [Finding](#finding) | [Smaller scales](../../claims/Yin_C_G0917_v51.md#smaller) | Conversion to upper starts for all four signs, arc probabilities, tightness and every subsequence. |
| [Finding](#finding) | [Laurent denominator](../../claims/Yin_C_G0917_v51.md#denominator) | Fixed length, degree truncation, ordered group, reduction, zero face, all analytic hypotheses, nonconstancy, reciprocity and almost-sure properties. |
| [Finding](#finding) | [Pole orders](../../claims/Yin_C_G0917_v51.md#multiplicity) | Original normalization, (9), signed powers, uniform errors, polynomial testing and the restriction to depths above the line. |
| [Finding](#finding) | [Depth moments](../../claims/Yin_C_G0917_v51.md#moments) | Averaged zero counts on the whole line, (10)–(11), off-circle specializations, tail majorant, all degrees and factors. |
| [Finding](#finding) | [Measure inequality](../../claims/Yin_C_G0917_v51.md#transfer) | Definition of the dilated measures, both possible limits of the scale ratio and exact domain of (12). |
| [Finding](#finding) | [Rectangle tests](../../claims/Yin_C_G0917_v51.md#probability) | Residual and Jensen losses, phase neighborhoods, compactness, multiplicity, truncation and order of limits. |
| [Finding](#finding) | [Lift counts](../../claims/Yin_C_G0917_v51.md#charges) | All periods, deterministic starts, injection at a fixed step, geometric tail, weak limits and Borel domination. |
| [Finding](#finding) | [Quantitative conclusion](../../claims/Yin_C_G0917_v51.md#conclusion) | Positive scale ratio, full count, line contribution, (13), lower semicontinuity, diagonal selection and subsequence argument. |
| [Finding](#finding) | [Limitations](../../claims/Yin_C_G0917_v51.md#scope) | Original exterior count, exceptional mass only, tightness and the unresolved unrestricted problem. |
| [Finding](#finding) | [v22 power](../../claims/Yin_C_G0917_v22.md#power) | Dyadic congruence, integral extraction and orientation after rotating the ratio. |
| [Finding](#finding) | [v22 exponents](../../claims/Yin_C_G0917_v22.md#euler) | Integral recursion, uniqueness and powers. |
| [Finding](#finding) | [v25 (14)](../../claims/Yin_C_G0917_v25.md#dyadic) | Both corrected powers, total measure and surviving divisor only. |
| [Finding](#finding) | [v25 kernels and (7)](../../claims/Yin_C_G0917_v25.md#interpolation) | Even and one-sided kernels, exact finite interpolation used in the deletion. |
| [Finding](#finding) | [v25 (9)](../../claims/Yin_C_G0917_v25.md#approximation) | Rank-independent tolerance and correction to exact interpolation. |
| [Finding](#finding) | [v26 reflection](../../claims/Yin_C_G0917_v26.md#reflection) | Signed powers and variation through twice the endpoint, including crossings. |
| [Finding](#finding) | [v26 (8)](../../claims/Yin_C_G0917_v26.md#test) | Poisson modulations and cost on both intervals. |
| [Finding](#finding) | [v28 hypotheses](../../claims/Yin_C_G0917_v28.md#statement) | Count condition and exponent sum in (3) at fixed rank. |
| [Finding](#finding) | [v28 (6)](../../claims/Yin_C_G0917_v28.md#reflection) | One real even interpolant and the longer interval. |
| [Finding](#finding) | [v29 (A)](../../claims/Yin_C_G0917_v29.md#bounds) | First inequality, admissibility, fixed common deletion, positive count and rank-dependent thresholds. |
| [Finding](#finding) | [v29 derivative](../../claims/Yin_C_G0917_v29.md#derivative) | Logarithmic derivative, scaling, Poisson kernel and variation. |
| [Finding](#finding) | [v29 coefficient recovery](../../claims/Yin_C_G0917_v29.md#spacing) | Fejér tail, final interval and common mass bound. |
| [Finding](#finding) | [v29 (18)](../../claims/Yin_C_G0917_v29.md#ranks) | Fixed-rank ratios and comparison with the first retained rank. |
| [Finding](#finding) | [v34 (3)–(4)](../../claims/Yin_C_G0917_v34.md#meromorphic) | Shallow removal, analytic product and the single-factor residues without a power hypothesis. |
| [Finding](#finding) | [v34 (5)–(8)](../../claims/Yin_C_G0917_v34.md#contour) | Maximal estimate, local logarithm, retained atoms and Poisson bounds. |
| [Finding](#finding) | [v41 starting order](../../claims/Yin_C_G0917_v41.md#indices) | Harmonic columns and fixed-rank interpolation only. |
| [Finding](#finding) | [v41 (7)–(9)](../../claims/Yin_C_G0917_v41.md#witness) | Translated coefficients, removal of earlier terms and analytic bounds independently of powering. |
| [Finding](#finding) | [v40 (2)](../../claims/Yin_C_G0917_v40.md#statement) | Common length for each fixed multiple under the smaller-scale condition only. |
| [Finding](#finding) | [v40 collision](../../claims/Yin_C_G0917_v40.md#entropy) | Normalization, bounded coefficients, real energy and nonzero denominator constant. |
| [Finding](#finding) | [v40 discrepancy](../../claims/Yin_C_G0917_v40.md#error) | Horizon up to the first mismatch and derivative error independent of full degrees. |
| [Finding](#finding) | [v40 division](../../claims/Yin_C_G0917_v40.md#inverse) | Bounded binomial count and ordered choices for the inverse estimate. |
| [Finding](#finding) | [v40 specialization](../../claims/Yin_C_G0917_v40.md#limit) | Shortening, ordered group and gcd, excluding the one-line conclusion. |
| [Finding](#finding) | [v40 length](../../claims/Yin_C_G0917_v40.md#length) | Conditional calculation for constant reduced denominator and explicit exponential constant. |
| [Finding](#finding) | [v39 hypotheses](../../claims/Yin_C_G0917_v39.md#statement) | Pole probabilities on all smaller scales and the scopes of (5)–(7). |
| [Finding](#finding) | [v39 (6)](../../claims/Yin_C_G0917_v39.md#zero-face) | Exact prescribed scale, integral divisibility and scalar including a zero limit map. |
| [Finding](#finding) | [v39 finite interval](../../claims/Yin_C_G0917_v39.md#finite) | Eventual sign stabilization and finite congruence used in v40. |
| [Finding](#finding) | [v36 common zeros](../../claims/Yin_C_G0917_v36.md#coprime) | Rational and complex coprimality and the whole-plane exceptional set. |
| [Finding](#finding) | [v36 logarithms](../../claims/Yin_C_G0917_v36.md#means) | Extremal coefficient bound, divisibility and Haar mean of the face. |
| [Finding](#finding) | [v36 (3)](../../claims/Yin_C_G0917_v36.md#reciprocity) | Upper approximation, Smyth and reflection of coefficients. |
| [Finding](#finding) | [v36 zero width](../../claims/Yin_C_G0917_v36.md#factors) | Normalized irreducible factors, binomials and circle integrability. |
| [Finding](#finding) | [v37 hypotheses](../../claims/Yin_C_G0917_v37.md#statement) | All three conclusions at the original or rectangle-specific cutoff as indicated. |
| [Finding](#finding) | [v37 phase law](../../claims/Yin_C_G0917_v37.md#coprime) | Eventual nonzero images, convergence on compact sets and open-set lower bounds. |
| [Finding](#finding) | [v37 (4)–(5)](../../claims/Yin_C_G0917_v37.md#residual) | Degree, Taylor clearing, mean and expected compact supremum, Jensen probability loss. |
| [Finding](#finding) | [v37 (6)](../../claims/Yin_C_G0917_v37.md#transfer) | Persistence, actual orders after cancellation, probability comparison and unconstrained compact tests. |
| [Finding](#finding) | [v37 exclusion](../../claims/Yin_C_G0917_v37.md#exclusion) | Different cutoffs for rectangles below the line. |
| [Finding](#finding) | [v37 square estimate](../../claims/Yin_C_G0917_v37.md#means) | One separated coordinate, uniform integrability of logarithms, finite parameters and the endpoint. |
| [Finding](#finding) | [v37 (7)](../../claims/Yin_C_G0917_v37.md#lifts) | Equality for all periodic copies and test normalization, separate from the first moment bound. |
| [Finding](#finding) | [v37 (8)–(9)](../../claims/Yin_C_G0917_v37.md#mass) | Laplacian constant, projected measure and logarithmic first moment. |
| [Finding](#finding) | [v37 (3)](../../claims/Yin_C_G0917_v37.md#blaschke) | Number of factors, radial means and ordered limits for the boundary integral. |
| [Finding](#finding) | [C0855 v2 A](../../claims/Yin_C_G0855_v2.md#statement) | Raw bound for all nontorsion algebraic units at their actual degrees. |
| [Finding](#finding) | [C0855 v2 reciprocal estimate](../../claims/Yin_C_G0855_v2.md#argument) | Slit comparison and shifted determinant at the unrotated endpoint through (SC15). |
| [Finding](#finding) | [C0855 v2 (SC17)–(SC20)](../../claims/Yin_C_G0855_v2.md#raw-p-two-norm-descent) | Embedding multiplicities, descent and both endpoints for the selected irreducible factor. |
| [Finding](#finding) | [v24 radial bound](../../claims/Yin_C_G0917_v24.md#statement) | Height at each fixed occupied rank with the nonzero integer discrepancy. |
| [Finding](#finding) | [v24 recursion](../../claims/Yin_C_G0917_v24.md#conclusion) | Successive coefficient bound and absorption of multiplicities. |
| [Finding](#finding) | [v25 finite argument](../../claims/Yin_C_G0917_v25.md#finite) | Damping, sieves, periods and the finite contradiction feeding (7). |
| [Finding](#finding) | [v27 (4)](../../claims/Yin_C_G0917_v27.md#statement) | Logarithmic derivative comparison at the occupancy used in v28. |
| [Finding](#finding) | [v29 smoothing](../../claims/Yin_C_G0917_v29.md#smoothing) | Scale sum, commutator and interior bound necessary for uniform deletion. |
| [Finding](#finding) | [v38 criterion](../../claims/Yin_C_G0917_v38.md#statement) | Role of content, integral localization and initial scalar. |
| [Finding](#finding) | [v38 reduction](../../claims/Yin_C_G0917_v38.md#coprime) | Coprimality with separate parameters and reduction over the valuation ring. |
| [Finding](#finding) | [v39 translation](../../claims/Yin_C_G0917_v39.md#translation) | Parameter change, truncated expansion and retention of pole conditions. |
| [Finding](#finding) | [v39 (5)](../../claims/Yin_C_G0917_v39.md#complete) | Complete localization used on lower-order coefficients only. |
| [Finding](#finding) | [v36 part 1](../../claims/Yin_C_G0917_v36.md#half-plane) | Zero-free restrictions in the complete case of v39. |
| [Finding](#finding) | [C0147 v199 entropy](../../claims/Yin_C_G0147_v199.md#entropy) | Real digits and both moment bounds for rounding. |
| [Finding](#finding) | [C0147 v199 shifts](../../claims/Yin_C_G0147_v199.md#supports) | Small sumsets, energy bands and discarded tails. |
| [Finding](#finding) | [C0147 v199 collision](../../claims/Yin_C_G0147_v199.md#collision) | Only through the restoration bound at line 119. |
| [Finding](#finding) | [C0147 v213 recursion](../../claims/Yin_C_G0147_v213.md#pair) | Previous columns, uniform analytic estimates and initial mass. |
| [Finding](#finding) | [C0147 v130 Fourier convention](../../claims/Yin_C_G0147_v130.md#coordinates) | Harmonic columns, square norm and divisor inversion. |
| [Finding](#finding) | [C0345 v206 full powers](../../claims/Yin_C_G0345_v206.md#congruence) | Characteristic coefficients at powers of two before reversal. |
| [Finding](#finding) | [Den09](../literature/Den09/Yin_U001.md#mahler-measure) | Total logarithmic measure with probability arclength and polynomial Jensen. |
| [Finding](#finding) | [Hay59](../literature/Hay59/Yin_U001.md#hay59-u001) | Centered Jensen with possible boundary zeros. |
| [Finding](#finding) | [GMR18](../literature/GMR18/Yin_U001.md#gmr18-u001) | Section 7, boundary derivative unaffected by constant scaling. |
| [Finding](#finding) | [ABR01](../literature/ABR01/readme.md#selected-poisson-attribution) | Disk Poisson representation for the analytic product. |
| [Finding](#finding) | [Hun74](../literature/Hun74/Yin_U005.md#hun74-u005) | Finite free lattice and torsion-free quotient at the group construction. |
| [Finding](#finding) | [JKS24](../literature/JKS24/Yin_U001.md#jks24-u001) | Theorem 1.1(i) in v2 with distinct integer frequencies and one period. |
| [Finding](#finding) | [Smy71](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Threshold, reciprocal convention and irreducible exclusions. |
| [Finding](#finding) | [Sha23](../literature/Sha23/Yin_U001.md#rouche-disk) | Strict disk comparison with multiplicities for witnesses and phases. |
| [Finding](#finding) | [Mas12](../literature/Mas12/readme.md#newton-identity-selected-attribution) | Power sums through the common degree and the coefficient recurrence. |
| [Finding](#finding) | [PR04b](../literature/PR04b/readme.md#ronkin) | Section 2, formula (1) at logarithmic radii in direction minus lambda. |
| [Finding](#finding) | [Wal18](../literature/Wal18/Yin_U001.md#wal18-u001) | Proposition 7.2.4 after normalizing bounded masses. |
| [Finding](#finding) | [Keh25](../../literature/pdf/Keh25.pdf#page=36) | Pages 36–40, positive limits, Fatou, product measures with the stated qualification and Hölder. |
| [Finding](#finding) | [Individual question](../../tasks/Yin_T_G0001_v1.md#contract) | Scope comparison only, without completion review. |
| [Finding](#finding) | [Common question](../../tasks/Yin_T_G0002_v1.md#contract) | Unrestricted quantifiers for comparison only. |
