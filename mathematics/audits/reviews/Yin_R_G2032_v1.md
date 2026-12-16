---
author: Yin
---

# Independent review of the finite interval and Fourier estimates in C933 v85

<a id="finding"></a>
## Whole-proof finding

At 2026-12-16T03:18 UTC I found the full [C933 v85 statement](../../claims/Yin_C_G0933_v85.md#statement) mathematically supported, including (3)–(6), the estimates through (17) and the conditional consequences of (18).
The finite entropy estimates in (4) are one-sided.
The bound in (5) controls the upper limiting logarithmic rate along unbounded admissible periods at fixed input and power.
The limit identity in (18) uses the additional hypotheses of v76 and retains the small-measure and exterior-count restrictions of v85.
I found one source attribution to add for the real interval argument below.

Sheng Yin is the human record author.
I worked as a separate Codex reviewer outside proof development and repair, without collaborator dialogue or a proposer defense.
I received the fixed path and digest, Task and allocation context and questions for scrutiny.
Before inspecting the claim I verified working-file SHA-256 `71B75EFB05A4B00F2B0C8C814238F72BFD1A661D5BEF6E142B0F292FD90F334E`.
This covers the 25,902 bytes on lines 1–417 before any decision append.
I read the applicable rules and Task materials, the complete v85 text and the needed mathematical statements and arguments first.
I treated mentions of reviews in these materials as pointers and formed my own findings before consulting prior verdicts.
I then compared the applicable decisions, negative and positive review evidence, relationships, bindings and source inspections with the uses here.
I found no current local erratum or pending objection affecting the inputs.
This is a mathematical review without proof-assistant verification, adoption or Task completion.

### Shifts and intervals

On the complexification, isolating a root by the factors for all other roots leaves an invertible triangular action on its polynomial coefficients.
The same separation on the past uses the distinct reciprocal roots, and a polynomial vanishing at all past indices is zero.
Thus (2) gives \(m\) real dimensions after conjugate pairing, and exponential decay times a polynomial makes each past norm finite and definite.
The time-\(n\) norm is the initial norm after \(n\) forward shifts.
Each shift has absolute real determinant \(\prod_\beta|\beta|=e^\mu\), including every multiplicity, so the normalized volume of a radius \(s\) ball at time \(n\) is \(s^m e^{-n\mu}\).

The weighted left shift is triangular with diagonal \(e^{-a}/\beta\) repeated at the indicated orders.
Losing the initial coordinate gives a rank-one defect of \(T_a^*T_a\) from the identity.
The exceptional singular value of \(T_a\) is \(e^{-\mu-ma}\), which gives (7) for the full space and for each restricted span with its own parameters.
For \(a=\mu/m\) the polar unitary differs by at most \(2\mu\) in norm.
The simultaneous box count gives \(1\le q\le Q^m\) with \(\mu q\le1/Q\) since \(Q^{m+1}\le1/\mu\).
The three errors \(e^{aq}-1,2\mu q,2\pi/Q\) sum to less than \(12/Q\) for large \(Q\).
All diagonals of the difference operator are \(1-\beta^{-q}\ne0\).
The norm ratios in (9) follow from \(U_{i-1}^a=e^aT_a U_i^a\) and lie in \([e^{-a},e^{2\mu-a}]\) for nonzero states.
No monotonicity of the weighted norms is used.

I checked the interval inequalities of C798 v4 directly.
Its localized forcing theorem has stricter hypotheses than (10).
Here the weighted identities hold for polynomial multiples of the modes, and choosing centered residues supplies every required integer discrepancy.
Either representative at a half-integer works for the sine-square and distance inequalities.
The strict cutoff in the small-difference case is on the enlarged difference itself.

In (1), \(X\ge D/(1+D/(10\log D))\to\infty\), so \(\log Q\sim X\) uniformly.
For all orders in use, values of \(A_k\) at times at most zero are bounded by \(2\sqrt\mu<Q^{-1/4}\), whereas \(A_K(n)\ge1\) forces \(A_k(n)\ge1\).
The first crossing and last lower exit put the inner interval in the prescribed band.
The backward extension loses at most \(e^{2/\sqrt Q}\) in the lower bound starting from \(5v/4\).
Thus the enlarged interval lies in \([1,n]\), and the factor four and \(2(12/Q)Q^{-1/8}<Q^{-1/4}\) separate all levels and orders.
After division by \(v^2\), the discounted squared norm difference is at least
\[
  (49/16)e^{-4\mu}-\max\{25/16,(49/64)e^{2a}\}>1
\]
eventually, including the floor in the length cutoff.
This proves the stated mass by \(p\le4\mu\).
The same length cutoff keeps the weights on \(I\) at least \(1/2\) in the past at \(t\), avoiding the failed growth inference in C798 v3 identified by R2009.

For the large indices, the leading coefficient times \(k!\) has modulus in \([Q^{-3/8},2Q^{-1/8}]\).
In C798 v4 (15)–(17), the translation error after squaring is at most \(4D_0W/J\), and the diagonal weight is \(1/D_0\).
After \(k-1\) differences the slope lies in modulus between \(Q^{-3/(8k)}\) and \((2D_0)^{k-1}|\lambda|^{1/k}<1/2\), including \(k=1\).
The geometric series bound for the normalized exponential sum is \(1/(2J b_1)\le Q^{-1/(8k)}\) with \(b_1\) the absolute slope.
The roundings give \(D_0W/J\le4Q^{-7/(64k)}\) and \(1/D_0\le2Q^{-1/(64k^2)}\).
The repeated square roots still give \(o(1)\) because \(\log Q/(k^2 2^k)\to\infty\) uniformly.
The binomial remainder is \(O(v)=o(1)\) since \(J^{k+1}\le Q\).
Mass at least \(v^2/(8\mu)\) requires at least \(1/(32\mu)\) such starting points.
Each translated point occurs at most \(J\) times, so the sine-square average in (18) of v4 gives \(1/(512\pi^2\mu)\) on \(B\).

In the complementary case the unrounded stride multiplier is at least \(Q^{3/(16k)}\), so rounding down retains at least half after taking the \(k\)-th power.
We have \(kh\le\sqrt Q\) and \(Q^{1/16}/2\le h^kv\le Q^{1/16}\).
The commuting average of the shift powers in v4 gives relative operator error at most \(e^{12kh/Q}-1=O(Q^{-1/2})\).
It puts the enlarged difference strictly inside the centered interval on the small indices.
At the single time \(t\) the weight bound gives error \(o(h^kv/\sqrt\mu)\) in the norm on \(I\), independently of its length.
The enlarged difference therefore has norm at least \(Q^{1/16}/(8\sqrt\mu)\) on the small indices.
Integral differencing costs at most \(2^k\) in bringing this back to the centered residues on \(B\).
Since \(2^k\le\sqrt{\log Q}\), this suffices for the same charge.
Summing over at least \(\log Q/(8\log4)\) levels and \(\log\log Q/(4\log2)\) orders gives (10) with an absolute constant.

### Slow modes and the first exit

The \(m+1\) half-open intervals are disjoint, and the empty one separates entire root blocks without splitting a conjugate pair.
At least one exponent is at least \(\mu/m>\mu^2\).
The slow group may be empty or either component of the state may vanish.
For \(j\le m\), \(\log L=2DG^j\), \(K=O(\log D)\), \(\log G\le2\log D\) eventually and \(G^m\le e^{D/5}\).
Thus \(m(\log5+8ADG^m)\le e^{D/2}\) uniformly, which bounds both \(m\log(1+4R)\) and \(m\log(5R)\).

For the first group the numerator in the proof of (12) has degree below the order of the recurrence, including repeated factors.
Multiplication by the denominator and truncation cost at most \(2^m\) in the sum of absolute coefficients, and its reciprocal costs at most \((2L)^m\) by the geometric series.
Thus the norm of the entire past is at most \((4L)^m\sqrt m\le C_L\) times the Euclidean norm of its first \(m\) entries.
For the slow part, (7) at zero weight and monotonicity of the unweighted past give the pointwise factor \(\sqrt{2m}L^{-G/2}\).
Inserting the first \(m\) entries of \(f=y-s\) into (12) gives a coefficient \(C_L\sqrt2\,m L^{-G/2}\) on \(|s|_i\) that tends uniformly to zero since \(C_L\le L^{2(m+1)}\) and \(G=100A\).
This gives \(|s|_i\le4C_L|y|_i\) even under cancellation.

At the first exit the unweighted shift gives \(|y|_i\le e^\mu R\).
Consequently (13) bounds every slow entry through time \(i\) by \(L^{-30A}\).
For the positive indices the distance triangle inequality gives \(|s_j|=\|s_j\|_{\mathbb T}\le\|y_j\|_{\mathbb T}+|f_j|\).
Together with \(|s|_0\le4C_L\) this gives (14), since \(4C_L+\sqrt{b_*\Omega}=o(R)\) by \(L\ge\mu^{-2}\) and \(X\le D\).
In particular a long interval of tiny entries cannot by itself account for the exit.

Each first-group diagonal factor of \(I-T_0^q\) has modulus at least \(1-e^{-1/L}\ge1/(2L)\).
The remaining singular values are at most two, giving the minimum bound \((4L)^{-m}\) without conditioning an eigenbasis.
Applying (12) after \(K\) differences and keeping the first \(m\) weights gives (15).
The exponent left in its lower bound is \(4A-2(m+1)-2mK=2A+2K\).
The slow contribution is at most \(\sqrt{Dm/\mu}\,L^{-30A}=o(1)\).
Even after multiplication by \(\sqrt p\ge\sqrt{2\mu}\) the resulting lower bound diverges uniformly.
Applying (10) up to this exit contradicts the small total cost.
This proves (11) without a lower bound on any single radial exponent or angular separation.

### Counting and integration

For each fixed set of marks, segment endpoints agree for every trajectory being compared.
Overshoot is at most \(1/4\), and cancellation of the common offsets bounds the difference cost by \(4(T_*+1/4)<b_*\Omega\).
Thus (11) applies after shifting the origin whenever the starting diameter is at most one.
An empty terminal segment preserves that diameter.
The first-crossing conditions are measurable finite inequalities.
Packing radius \(1/4\) balls gives at most \(5^m\) initial sets of diameter one and at most \(B_*=(1+4R)^m\) further sets per predecessor at each mark.
Any nonempty final set of diameter at most \(R\) fits in a radius \(R\) ball about one member.
With \(j\) marks there are at most \(\binom nj\) time choices, weight at most \(e^{-rjT_*}\) and final volume at most \(5^m B_*^j R^m e^{-n\mu}\) per choice.
This gives (16) also for zero marks and a mark at \(n\).
Since \(\log B_*\le\mu^{-1/2}\le T_*/2\), the logarithmic error per step is at most \(e^{-rT_*/2}\) for every \(r\ge1\).
One can take \(c=b_*/16\) in (3), decreasing it throughout if necessary.
In particular \(X\log X\to\infty\) gives the claimed comparison with every fixed \(e^{-C/\mu}\) for \(C>0\).

### Polynomial residues and periodic characters

Monic division gives the integral power basis even with zero or repeated roots.
On each term of (2) the forward shift minus \(\beta\) times the identity lowers the polynomial degree, so the corresponding factor of \(P\) with its multiplicity annihilates that term.
Thus translating \(x\) by \((y_1,\ldots,y_d)\) adds exactly \(y_{j+1}\) to the observation \(v_j^{\mathsf T}x\) modulo one.
Haar probability is invariant under each translation, the initial ball has volume one and the integrand is bounded and continuous.
Interchanging the two averages gives (17) without any change of variables from the ball onto the torus.

For \(n>d\), \(v_d=(-P_0,\ldots,-P_{d-1})^{\mathsf T}\) records every nonleading coefficient.
On the reciprocal perturbations in degree \(2g\) it retains the \(g\) free entries at positions \(1,\ldots,g\), hence has rank \(g\).
For \(n\le d\) the displayed integral uses only initial basis columns.
The rank statement concerns the full recurrence, which also enters at arbitrarily large replicated lengths.
It implies no recovery of \(P\) from a short residue law or from the numerical upper bound.

Fourier inversion bounds each atom by the integral of the modulus with power \(k\).
The independent difference gives exactly the integral with power \(2k\) for the collision probability.
The centered cosine bound follows by integrating \(\tan t\ge t\) and extends to the zero at a half-integer.
Using \(r=k,2k\) in (17) is valid after weakening the factor four.
At length \(bn\), independent occurrences of the same maximizing value, or collisions within all paired blocks, force the corresponding event for the whole sum.
Thus each longer probability is at least the \(b\)-th power of the shorter one.
Dividing by \(bn\) and sending \(b\to\infty\) removes \(\mu^{-1/2}/(bn)\) without any inverse to multiplication by \(T^n\).
This gives (4) for all positive integers \(n,k\).

At each fixed order in \([0,\infty]\), independent pairs have additive entropy and deterministic merging cannot increase it, including at the support, Shannon and maximum-mass endpoints.
The bounded remainder in a division into equal blocks therefore gives convergence to the infimum of the quotients.
The Taylor map of v66 is invertible by divisibility and handles a zero root by the single nonzero entry at \(j=h\) for order \(h\).
The squared row estimates give \(|\det T_{\rm Taylor}|^2D_n\le n^{\sum_\beta m_\beta^2}e^{2n\mu}\) for \(n\ge d\), with all distinct roots included.
Packing unit cubes in the support ellipsoid costs a further factor \(\operatorname{vol}(B_d)(\sqrt n+\sqrt d/2)^d\) times \(\sqrt{D_n}\).
This gives upper rate \(\mu\) at fixed \(P\).
The finite-law bounds between \(H_\infty\) and \(H_0\) now give the asserted errors for \(Y_n\).

Coprimality makes \(P(S)\) invertible over the reals by the cyclic eigenbasis, so \(K_n\) is finite.
For \(n\ge d\) the first \(d\) observations determine each character.
In an overlap of the translated ellipsoids the periodic lift of the coordinate differences has entries smaller than \(2\rho_0\) in modulus.
Its image by \(P(S)\) is integral with entries of modulus below one, including across the cyclic boundary.
This forces the lift to vanish.
Averaging the two opposite translations cancels the cross term in the geometric mean and costs at most \(e^{4r\rho_0^2}\) in the upper bound.
The reciprocal volume contributes \(\sqrt{D_n}/(\rho_0^d\operatorname{vol}(B_d))\).
Using (17) at \(4r\) cancels \(n\mu\) against the determinant bound, leaving \(n e^{-4cr\Omega}\) and \(O_P(r+\log(2n))\).
The finite set of shorter admissible periods is covered by the cardinalities since the weights are at most one.
This proves (5) with the stated dependence on \(r\), without an assumption that all periods are admissible.
The earlier fixed-power remainder for arbitrary masks in v66 is unnecessary here.

### Real interval mass

For the single root the past norm is \(|u|/s\), so normalized volume is \(du/(2s)\) on \([-s,s]\).
The difference of the two uniform variables has density \((s-|u|)/s^2\) there.
Its characteristic function in turns is a nonnegative squared modulus and is at least \(\cos(\pi/4)>1/2\) on \([-1/8,1/8]\).
Independence gives the product of absolute cosines after taking a modulus, and the density bound \(1/s\) gives the factor four with (3).
Reversing the first \(n\) bits of \(\beta^n W\) leaves the independent tail with law \(W\).
Conditioning on it is legitimate since the bound is uniform in the center.
With \(a_0=1-\mu^{-1}e^{-c\Omega}\in(0,1)\) for small \(\mu\), the stated floor gives \(n\ge1\) and \(1/(8\beta)<\beta^n\rho\le1/8\) in its range.
Thus \(e^{-n\mu a_0}\le(8\beta\rho)^{a_0}\), and the trivial bound one covers larger radii with the enlarged \(C_\mu\).
Changing to signs scales by two and translates by a fixed convergent series.
No uniform prefactor in \(\mu\) or algebraicity is required.

### The two coordinates and the proposed lower bound

For the monic irreducible reciprocal nontorsion inputs of v76 in the range of v85, evaluation identifies the residue ring with \(\mathbb Z[\alpha]\).
In v76 the absolute norm of \(\alpha^n-1\) has logarithm \(n\mu+O_P(\log(2n))\).
The expanding conjugates supply \(n\mu+O_P(1)\), the contracting ones contribute bounded logarithms, and for each nontorsion neutral conjugate \(\xi\) the Wus02 estimate bounds \(|1-\xi^n|\) below by a fixed inverse power of \(2n\).
The index is this absolute norm in either order.
In the original order, a nonzero difference in a period ideal of index \(B\) has absolute norm at least \(B\).
The half-open cells of v76 (11) would give strictly less than \(B\) for two distinct values in the same cell and fiber, counting both embeddings at complex places.
Hence each fiber has polynomially many values at fixed \(P,k\).
Merging changes the collision probability by at most that factor.
Finite character orthogonality then gives the full-period logarithmic rate \(\mu-h_{k,2}(P)\) at power \(2k\).

In the reciprocal case of C899 v5 the absolute norm of \(\Phi_p(\alpha)\) is the square of the absolute trace resultant.
The norm estimate above applies after dividing by the fixed nonzero \(|P(1)|\).
The local maxima are simultaneous by the Chinese remainder theorem.
At large prime orders the finitely many bad characteristics disappear, and a unique largest valuation is fixed by Frobenius and attained at least to that depth by an integer approximation.
In a tie twice the sum of pairwise minima covers the total.
For independent representatives of inverse pairs, CZ05 bounds the normalized logarithmic ideal gcd by an arbitrarily small multiple of \(p\mu/d\) outside finitely many pairs in the fixed field.
For dependent representatives equal positive heights give a nontrivial torsion twist, so the common ideal contains \(\zeta^p-1\) of bounded nonzero norm eventually.
This gives \(2\log M_p=(p-1)\mu+o_P(p)\) without a uniform onset in \(P\).

The two-coordinate ring has \(M_p^2\) elements by monic quadratic division, also for composite modulus.
The images of \(P\) and \(\Phi_p\) vanish there, so \(1,z\) give the surjection and separate its dual characters.
The kernel size \(|R_p|/M_p^2\) bounds the collision amplification by merging.
Thus \(1\le U_p(k)\le Z_p(2k)\le (|R_p|/M_p^2)U_p(k)\) with sublinear logarithmic loss.
In v76 the weight \(e^{-kE_p}\) equals the absolute cosine product to power \(2k\), including zero factors.
This gives precisely (18) by (4)–(5) for any maximizing representatives.
The limit in \(p\) is taken at fixed \(P,k\) before the degree varies.

For \(k=\lceil\mu\log d/\sqrt X\rceil\), \(k\Omega\ge\sqrt X\log X\log d\), including when the ceiling gives one.
Hence \(d^B\Delta_k(P)\to0\) for every fixed \(B>0\) on the specified shrinking sequences.
For \(m=1\), \(X=D/2\) gives the stated scale \(D\log D/\mu\).
Strict positive records below the Smy71 threshold are irreducible reciprocal units by the degree minimum, multiplicativity and the strict nonreciprocal bound.
The coefficient bound at \(M\le2\) ensures attainment in bounded degree.
Failure of the full gap would supply shrinking records, with no assurance of (1).

For a fixed small-measure cutoff in the theorem, consider the proposed bound \(\Delta_{k(P)}(P)\ge d^{-B}\) for some \(B>0,d_0\ge2\) and every eligible record in range with \(d\ge d_0\).
Its exact negation requires, for every \(B>0\) and integer \(d_0\ge2\), some such record of degree \(d\ge d_0\) with \(\Delta_{k(P)}(P)<d^{-B}\).
This imposes no convergence of the measures to zero.
For a test requiring \(p^{-1}\log U_p(k(P))\ge d^{-B}\) at arbitrarily large primes for some maximizing choice at each such prime, failure at a given record means strict shortfall for every choice at all sufficiently large primes.
Such eventual shortfall can allow equality in the limit.
The conditional exclusion in v85 concerns shrinking records satisfying (1) only.
Neither failure of the proposed lower bound nor the upper estimates resolve G0001.

### Source completeness and prior evidence

I verified the pre-decision prefixes of C798 v4 and C933 v76 against the digests in R2012 and R2020.
For v66, restoring only the earlier nonnegativity wording at line 171 in memory reproduced the R2008 digest through line 472.
The present Tonelli attribution matches the recorded check of Tao11, Theorem 1.7.15.
I used these reviews at the unchanged scopes bound below, checking the extensions to the present inputs directly.
The selected arguments require neither the placement criterion of C798 nor the mask iteration of v66 nor the entropy obstruction of v76 to establish the new integral estimate.

I accept the recorded Wus02 logarithmic form, CZ05 Proposition 2 and Smy71 theorem at the indicated fixed-field and strict-threshold uses.
I reused the identified primary-source inspections without a new audit of their proofs.
The conventions for total measure, entropy and the determinant and subadditivity attributions agree with the inspected records.
EPF26 p. 8 and Tao08b Lemma 1, (3) and its proof identify the approximation and differencing methods.
I used the recorded check of the June article, excluding the differently dated local lecture.
I also checked BV20, arXiv v4, Proposition 13, pp. 14–16 directly.
In its alternative construction the contraction has one singular value below one in the metric of the quadratic form for distinct contracting conjugates.
No numerical entropy estimate or assertion about repeated eigenvalues is imported from it.

The Fourier majorization for (6) is an instance of the method of Esséen's concentration inequality.
For attribution I checked the statement in Mark Rudelson and Roman Vershynin, [The Littlewood-Offord Problem and Invertibility of Random Matrices, arXiv:math/0703503v2, §4.2, Lemma 4.2, p. 21](../../literature/pdf/RV08--arxiv-v2.pdf#page=21).
For a real law with characteristic function \(\phi(t)=\mathbb E e^{itS}\), their bound uses \(C\int_{-\pi/2}^{\pi/2}|\phi(t/\varepsilon)|\,dt\) at radius \(\varepsilon>0\).
Taking \(\varepsilon=1/(4s)\ge1/8\) and \(u=t/(2\pi\varepsilon)\) gives the same frequency interval and a constant times \(1/s\).
This is a secondary statement for attribution only.
The explicit factor in v85 follows from its own calculation.
The current bibliography lacks this work and v85 lacks this attribution.
I recommend registering RV08 and citing the indicated statement at the real interval argument.
This source follow-up leaves no unresolved mathematical premise.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C933 v85 statement](../../claims/Yin_C_G0933_v85.md#statement) | Full domain and normalization of (1)–(3), all offsets, centers, lengths and powers, and both applications below. |
| [Finding](#finding) | [Question](../../claims/Yin_C_G0933_v85.md#origin) | Opening comparison, route from the packet problem to the whole integral and role of slow directions. |
| [Finding](#finding) | [Polynomial applications](../../claims/Yin_C_G0933_v85.md#applications) | All of (4)–(5), limiting entropy orders, admissibility, remainders and mask qualification. |
| [Finding](#finding) | [Real application](../../claims/Yin_C_G0933_v85.md#real) | All centers and radii, exponent, parameter range and dependence of the constant in (6). |
| [Finding](#finding) | [Past norms](../../claims/Yin_C_G0933_v85.md#past) | Dimension, independence, determinants, volume, subspaces, common shift and (7)–(9) for repeated modes. |
| [Finding](#finding) | [Interval estimate](../../claims/Yin_C_G0933_v85.md#interval) | Every step of (10), finite endpoints, levels, both differences, ties and uniform summation. |
| [Finding](#finding) | [Slow directions](../../claims/Yin_C_G0933_v85.md#separation) | Full (11)–(15), missing exponent interval, cancellation, first exit and uniform growth of constants. |
| [Finding](#finding) | [Time choices](../../claims/Yin_C_G0933_v85.md#integration) | Thresholds, pairing, translation, all covers, mark count, volume, (16) and absolute constants. |
| [Finding](#finding) | [Full recurrence](../../claims/Yin_C_G0933_v85.md#torus) | Translation, (17), Fourier powers, replication, all rates and periodic estimates at every admissible length. |
| [Finding](#finding) | [Interval mass](../../claims/Yin_C_G0933_v85.md#interval-mass) | Triangular density, normalization, conditioning, scaling, rounding and signs. |
| [Finding](#finding) | [Consequences](../../claims/Yin_C_G0933_v85.md#consequences) | Intersection of domains in (18), order of limits, growing power, one exterior root and conditional record exclusion. |
| [Finding](#finding) | [Source uses](../../claims/Yin_C_G0933_v85.md#sources) | Version scope, attributions, arithmetic observation and unresolved global question. |
| [Finding](#finding) | [C798 v4 domain](../../claims/Yin_C_G0798_v4.md#statement) | Forcing, distinct roots and strict centering distinguished from the interval inequalities. |
| [Finding](#finding) | [C798 weighted shift](../../claims/Yin_C_G0798_v4.md#proof) | Congruence (6) and weighted evaluation (8)–(9) at the original scope. |
| [Finding](#finding) | [C798 time intervals](../../claims/Yin_C_G0798_v4.md#intervals) | Polar shift and first-crossing construction (10)–(14), including the cutoff and all translates. |
| [Finding](#finding) | [C798 large differences](../../claims/Yin_C_G0798_v4.md#oscillation) | Uniform (15)–(19), arbitrary lower coefficients, phase error and counting multiplicities. |
| [Finding](#finding) | [C798 small differences](../../claims/Yin_C_G0798_v4.md#small) | Rounding, operator error, weighted comparison and integer differences in (20)–(23) with zero residue error. |
| [Finding](#finding) | [C798 summation](../../claims/Yin_C_G0798_v4.md#summation) | Level and order counts only, excluding the separate large-error extension. |
| [Finding](#finding) | [C798 limits](../../claims/Yin_C_G0798_v4.md#limits) | Method attribution and the distinction from a bound on the full deficit. |
| [Finding](#finding) | [C798 selection](../../claims/Yin_C_G0798_v4.md#decision-first-crossing-for-packet-costs) | Adoption of v4 and R2012 for the corrected interval estimates. |
| [Finding](#finding) | [C927 shifts](../../claims/Yin_C_G0927_v4.md#differences) | Translation boundary loss, Cauchy–Schwarz and correlation weights only. |
| [Finding](#finding) | [C927 selection](../../claims/Yin_C_G0927_v4.md#decision-fixed-input-lifting) | Scope of the earlier argument and its review. |
| [Finding](#finding) | [C933 v66 theorem](../../claims/Yin_C_G0933_v66.md#statement) | Monic domain, entropy and mask conventions, (3)–(6) for comparison. |
| [Finding](#finding) | [Cosine bound](../../claims/Yin_C_G0933_v66.md#proof) | Centered estimate (7), with the half-integer endpoint. |
| [Finding](#finding) | [Omitted index](../../claims/Yin_C_G0933_v66.md#omissions) | Attribution change at line 171 only, outside the new integral proof. |
| [Finding](#finding) | [Remainders](../../claims/Yin_C_G0933_v66.md#gram) | Power basis, coefficient column, positive definite Gram matrix and determinant notation. |
| [Finding](#finding) | [Taylor rows](../../claims/Yin_C_G0933_v66.md#taylor) | Invertibility, zero roots, multiplicities and the upper bound (13). |
| [Finding](#finding) | [Mask integral](../../claims/Yin_C_G0933_v66.md#iteration) | Comparison with (14) at fixed power only. |
| [Finding](#finding) | [Block repetitions](../../claims/Yin_C_G0933_v66.md#masks) | Fourier inversion and replication of maximal and collision events. |
| [Finding](#finding) | [Entropy rates](../../claims/Yin_C_G0933_v66.md#rates) | All orders, support ellipsoid, merging and subadditive limit. |
| [Finding](#finding) | [Periodic centers](../../claims/Yin_C_G0933_v66.md#periodic) | Dual orientation, finiteness, character averaging, recurrence and disjointness. |
| [Finding](#finding) | [Symmetric translates](../../claims/Yin_C_G0933_v66.md#integration) | Both inequalities in (16), the exact volume and dependence on the power. |
| [Finding](#finding) | [Earlier input scope](../../claims/Yin_C_G0933_v66.md#inputs) | Attributions, fixed-input qualifications and comparison with BV20. |
| [Finding](#finding) | [C933 v66 selection](../../claims/Yin_C_G0933_v66.md#decision-exponential-error-for-every-finite-mask) | Adoption of R2008 and the later product integration attribution. |
| [Finding](#finding) | [C933 v76 theorem](../../claims/Yin_C_G0933_v76.md#statement) | Definitions and (1)–(4) for fixed irreducible reciprocal inputs and all maximizing choices. |
| [Finding](#finding) | [Collision reduction](../../claims/Yin_C_G0933_v76.md#proof) | Original order, existence, (10)–(12), norms, fibers and character powers. |
| [Finding](#finding) | [Trace quotient](../../claims/Yin_C_G0933_v76.md#modulus) | Trace degree, (13), surjection, kernel size and equality of the two limiting rates. |
| [Finding](#finding) | [Eligible records](../../claims/Yin_C_G0933_v76.md#records) | Strict positive minimum, reciprocal input and order of limits, distinguishing the earlier power choice. |
| [Finding](#finding) | [Reduction inputs](../../claims/Yin_C_G0933_v76.md#inputs) | Selected arithmetic estimates and their source limits. |
| [Finding](#finding) | [C933 v76 selection](../../claims/Yin_C_G0933_v76.md#decision-two-coordinates-and-entropy-growth) | Adoption of the collision and prime-period comparison in Theorem 1. |
| [Finding](#finding) | [C910 domain](../../claims/Yin_C_G0910_v16.md#statement) | Even degree and scope of the denominator obstruction. |
| [Finding](#finding) | [Observation space](../../claims/Yin_C_G0910_v16.md#observations) | Rational perturbations and rank of the full coefficient column. |
| [Finding](#finding) | [C910 selection](../../claims/Yin_C_G0910_v16.md#decision-rank-at-an-integral-minimum) | Scope of the observation criterion only. |
| [Finding](#finding) | [C345 v578 domain](../../claims/Yin_C_G0345_v578.md#statement) | Nontorsion units in the maximal order. |
| [Finding](#finding) | [Period norm](../../claims/Yin_C_G0345_v578.md#quotient) | Growth of the absolute norm at the three types of embeddings. |
| [Finding](#finding) | [C345 selection](../../claims/Yin_C_G0345_v578.md#decision-conductor-density-reviewed) | Norm estimate and adopted logarithmic form. |
| [Finding](#finding) | [C899 v5 theorem](../../claims/Yin_C_G0899_v5.md#statement) | Reciprocal case of (1) at all large prime orders for each fixed input. |
| [Finding](#finding) | [Local roots](../../claims/Yin_C_G0899_v5.md#local) | Trace resultant, simultaneous maximum, Frobenius and weighted valuation loss. |
| [Finding](#finding) | [Overlap](../../claims/Yin_C_G0899_v5.md#overlap) | Independent pairs in a fixed field and the nontrivial torsion twist. |
| [Finding](#finding) | [C899 selection](../../claims/Yin_C_G0899_v5.md#decision-common-root-modulus-reviewed) | Adopted common modulus estimate without the optional screening criterion. |
| [Finding](#finding) | [Signed resultants](../../ledger/Yin_L_G0462_v42.md#substitution) | Fixed polynomial, positive sign and prime exponent in (2), also checked via the period norm. |
| [Finding](#finding) | [C933 v35 minima](../../claims/Yin_C_G0933_v35.md#records) | Equation (9), attainment, strict decreases and reduction to irreducible reciprocal units. |
| [Finding](#finding) | [C933 v35 selection](../../claims/Yin_C_G0933_v35.md#decision-dyadic-code-transfer) | Adoption of the strict minimum argument alone. |
| [Finding](#finding) | [R2012](Yin_R_G2012_v1.md#finding) | Independent v4 evidence for the weighted shift, disjoint intervals, both difference estimates and source checks. |
| [Finding](#finding) | [R2009](Yin_R_G2009_v1.md#finding) | Earlier v3 growth objection and its effect on mass and weight comparison. |
| [Finding](#finding) | [R1519](Yin_R_G1519_v1.md#finding) | Earlier independent check of the shifted-average method in C927 v4. |
| [Finding](#finding) | [R2008](Yin_R_G2008_v1.md#finding) | Independent v66 checks of the cosine, determinants, powers, rates, periodic integration and attribution. |
| [Finding](#finding) | [R2020](Yin_R_G2020_v1.md#finding) | Independent v76 checks of the original order, two-coordinate reduction, sources and record quantifiers. |
| [Finding](#finding) | [R562 v715](Yin_R_G0562_v715.md#finding) | Independent check of the fixed-input norm growth in C345 v578. |
| [Finding](#finding) | [R1114 v80](Yin_R_G1114_v80.md#common-root-modulus-review) | Independent local-root and overlap checks for the reciprocal rate. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | Independent reduction of strict records in v35, excluding code estimates. |
| [Finding](#finding) | [R1668](Yin_R_G1668_v1.md#finding) | Independent scope of the original reciprocal observation rank. |
| [Finding](#finding) | [EPF26](../literature/EPF26/readme.md#dirichlet-simultaneous-selected-attribution) | Integer box method and the common denominator on PDF p. 8. |
| [Finding](#finding) | [Tao08b](../literature/Tao08b/readme.md#edition) | June 2008 article, Lemma 1, (3) and proof, including the local copy limitation. |
| [Finding](#finding) | [BV20 edition](../literature/BV20/readme.md) | Identification of the retained preprint and limits of its inspection. |
| [Finding](#finding) | [BV20 inspection](../literature/BV20/Yin_U001.md#reusable-theorem-and-checked-proof-structure) | Cyclic quadratic form in the contracting case as comparison. |
| [Finding](#finding) | [BV20 scope](../literature/BV20/Yin_U001.md#bv20-u001-findings) | Limits on the separate analytic and numerical claims. |
| [Finding](#finding) | [BV20 original](../../literature/pdf/BV20.pdf#page=14) | ArXiv:1510.04043v4, Proposition 13, pp. 14–16, especially the alternative construction. |
| [Finding](#finding) | [RV08 statement](../../literature/pdf/RV08--arxiv-v2.pdf#page=21) | ArXiv:math/0703503v2, §4.2, Lemma 4.2, characteristic function convention and rescaling for attribution. |
| [Finding](#finding) | [NV11 edition](../literature/NV11/Yin_U001.md#nv11-u001) | Identification of the author PDF for the smoothing comparison. |
| [Finding](#finding) | [NV11 comparison](../../literature/pdf/NV11.pdf#page=15) | Lemma 6.1 uses Gaussian smoothing over the whole frequency space and supplies no premise. |
| [Finding](#finding) | [Smy08](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Total logarithm, root multiplicity and absolute height in the fixed field. |
| [Finding](#finding) | [Li26](../literature/Li26/Yin_U001.md#li26-positive-order-comparison) | Finite-law Rényi conventions and endpoints in nats. |
| [Finding](#finding) | [Nay18](../literature/Nay18/readme.md#edition) | Singleton-block determinant comparison for the Taylor Gram matrix. |
| [Finding](#finding) | [DGB16](../literature/DGB16/Yin_U001.md#entropy-trajectory) | Subadditivity method for nonnegative sequences, with the entropy applications checked locally. |
| [Finding](#finding) | [Tao11](../literature/Tao11/Yin_U001.md#fubini) | Theorem 1.7.15 for the product integral and both orders of nonnegative integration. |
| [Finding](#finding) | [Wus02 edition](../literature/Wus02/readme.md#cambridge-2002) | Location of the quantitative logarithmic form on printed pp. 5–6. |
| [Finding](#finding) | [Wus02 theorem](../literature/Wus02/Yin_U001.md#wus02-u001) | Statement, coefficient height and nonvanishing of the logarithmic form. |
| [Finding](#finding) | [Wus02 powers](../literature/Wus02/Yin_U001.md#unit-circle) | Each fixed nontorsion neutral conjugate at all positive powers. |
| [Finding](#finding) | [CZ05 edition](../literature/CZ05/readme.md#arxiv-v2) | Preprint numbering for Proposition 2. |
| [Finding](#finding) | [CZ05 unit](../literature/CZ05/Yin_U001.md#cz05-u001) | Scope of primary inspection and acceptance of the fixed-field statement. |
| [Finding](#finding) | [CZ05 gcd](../literature/CZ05/Yin_U001.md#s-unit-gcd) | Proposition 2, (2.8), finite exceptions and normalized finite-place conversion. |
| [Finding](#finding) | [Smy71 inspection](../literature/Smy71/Yin_U001.md#smy71-u001) | Checked original edition and proof scope. |
| [Finding](#finding) | [Smy71 theorem](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Strict multiplicative threshold on printed p. 169. |
| [Finding](#finding) | [Smy71 scope](../literature/Smy71/Yin_U001.md#smy71-assessment-and-use) | Nonzero constant and endpoint qualification. |
| [Finding](#finding) | [Bibliography](../../literature/references.bib) | Identities of the cited works and missing RV08 entry. |
| [Finding](#finding) | [Individual decision](../../tasks/Yin_T_G0001_v1.md#decision-resume-adjacent-and-trace) | Selected active objective. |
| [Finding](#finding) | [Individual contract](../../tasks/Yin_T_G0001_v1.md#contract) | Positive total logarithmic measure and scope of completion. |
| [Finding](#finding) | [Common decision](../../tasks/Yin_T_G0002_v1.md#decision-initial) | Scope of the joint assignment. |
| [Finding](#finding) | [Joint contract](../../tasks/Yin_T_G0002_v1.md#contract) | All integer polynomials and the two unrestricted alternatives. |
| [Finding](#finding) | [Allocation](../../strategies/Yin_S_G0001.md#adaptive-allocation) | 16 December 2026 UTC inquiry on slow directions, the full trajectory, time choices and arithmetic observations. |
