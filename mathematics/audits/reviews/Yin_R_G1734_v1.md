---
author: Yin
---

# Independent whole-proof review of the projected recurrence in G0917 v138

<a id="finding"></a>
## Whole-proof finding

**I recommend acceptance of [v138](../../claims/Yin_C_G0917_v138.md#statement) under (1), including (2), both bounds in (3), the unit consequence and the stated orbit application.**
I found no mathematical gap, incorrect quantitative constant or unresolved necessary premise at this scope.
The proof leaves open whether the invariant denominator can occur under (1).
This finding makes no Claim assessment or Task decision.

I reached this finding at 2026-12-13T11:12 UTC as a separate Codex reviewer for Yin, the human record author.
I took no part in developing or repairing the proof and received no proposer discussion or defense.
I read the assignment, rules, fixed text and necessary mathematical inputs, formed my own findings on the proof and its premises, then compared the earlier project findings at the scopes given below.
I reviewed the entire working [candidate](../../claims/Yin_C_G0917_v138.md), lines 1–604, 46,693 bytes, SHA-256 `4EB1A25003928DDF8248C26D90AA9E2AA9CE1CB308874776EED1245C2A7905A9`.
The supplied integrated base is `8196dd7cdcf9fcaafd216f5902d4206947414ea6`.
The digest identifies the reviewed text independently of that base.
This is a mathematical proof review without proof-assistant verification.

### What the hypotheses supply (lines 7–59)

Use the finite lists of v136 through the integer horizon \(H\), arbitrary repetitions, probability arclength and natural logarithms.
The projection prescribes zero at deleted indices.
The two signs for each exterior occurrence have total unsigned depth \((p+1)\log|\beta|\).
All estimates below allow this sum over the list to stay bounded away from zero.
There is no assumption \(J_H=o(p)\).

I checked [v136](../../claims/Yin_C_G0917_v136.md#crossings) through (7) directly.
The needed input from [v105](../../claims/Yin_C_G0917_v105.md#statement) is the implication from \(W_h(Je)\) to bounded octave mass for **signed integers**, with a separate complex measure at every cutoff, and its analytic extension (3).
In that extension the pieces at \(T_j=m2^{-j}\) have cost proportional to \(\lfloor T_j\rfloor/m\), sum geometrically and telescope on \(1\le n\le m\).
Only the top piece can use unspecified higher frequencies.
Real data permit conjugation averaging.

I checked the larger band loss in this input against the supporting argument of v90.
With \(A\) the maximal mass, \(L=\log(2+A)\), inversion through \(A^6\) leaves \(O(A^{-2})\) by the divisor bound and dyadic summation.
The column bound after removing indices through \(T/A^4\) gives the error \(O_C(L^2\sqrt{1+s_1})\) in the one-sided test, where \(s_1\) counts the remaining earlier occupied indices.
The nonpositive spectra in C0147 v210 see no unknown higher coefficient.
The block ratio \(\lceil L^{12}\rceil\) absorbs both this error and the \(O_C(L)\) entry bound, giving an earlier octave with \(s\ge A/L^{O_C(1)}\) occupied indices.
The \(O_C(L^2)\) band norm gives \(O_C(L^{10})\) witnesses by v89 (6) at exponent two.
The prime factors of a maximal pairwise coprime subfamily of the contributing divisors form a set of size \(O_C(L^{11})\).
Hence the two sieve errors are \(O_C(A^{-3}+L^{13}/Z)\) at \(Z=L^{100},e^{100X}\), \(X=L^{1/20}\).

For the wider band, \(M_{\rm band}=O_C(X^2\log(2L))\) still gives polynomial losses in \(L\) in the energy extraction and logarithmic covering cost \(O_C(X^8\log^9(2L))=o(L)\).
Thus the shifts number at least \(\exp(L-o(L))\).
The probability \(4^{-\lceil500X\rceil}\) is smaller than the guaranteed density.
The gcd path stays in the enlarged positive interval and shifting progressions costs at most \(600/(10^6B^2)\), \(B=e^{10000X^2}\).
Here \(J_0\ge\exp(L-o(L))\) dominates every fixed product of powers of \(B,e^X\).
In v90 (17) the \(d\mid k\) dilations give exactly \(D_d u/d\), and for \(d\nmid k\) the complete mean against a primitive character vanishes.
The incomplete periods and the tilted tail with \(B^{-1/\log Y}=e^{-100X}\), \(Y=e^{100X}\), cost \(o(1/d)\) uniformly up to \(d=e^X\).
After excluding at most \(L^{11}\) exceptional primes, each remaining projection at \(p\mid h,\ p>L^{100}\) satisfies \(\|P_p\alpha\|_2^2\ll L^{-4}\|\alpha\|_2^2\) in the notation of v90.
The remaining reciprocal sum is \(\gg X/\log L\), whereas the separated kernels on the final fixed band cost \(O_C((1+e^{4X}/J_0)\log(2L))\).
This contradiction still proves the required prefix implication.
I use [R1689](Yin_R_G1689_v1.md#finding) for unchanged upstream coverage, including the finite-group estimates and their source qualifications.

In v136 the column at \(i\le T\) has norm \(O(\sqrt{i/T})\) in \(I_T\) even after deletion.
At the first crossing \(N_B\) the earlier columns therefore give \(O(B)\) in weighted quadratic norm by two geometric sums.
An integer endpoint suffices since \(I_T\subseteq I_{\lfloor T\rfloor}\).
The new index has \(e_{N_B}\ne0\) and \(p\nmid N_B\).
The clearing product before normalization has constant one, so averaging the new coefficient \((1-\omega^{N_B})e_{N_B}\) in v136 (5) bounds it by \(O_{C,M_0}(1+B)\).
This gives (6) there for the entire required prefix.

The squared moduli of the Taylor coefficients of the normalized product, weighted by degree, sum to \(2J_m\), by the integral of the change of argument on the circle.
The Fejér error in quadratic norm is consequently at most \(e^{b_m}\sqrt{2J_m/(d+1)}\), where \(b_m=2\sum_{S_m}u_j\).
The correction in v136 lines 131–138 restores the coefficients through \(m-d\), since the conjugate polynomial can lower frequency by at most \(d\).
With \(d_m=2\lceil(1+B)^2\rceil J_m\) the norm is bounded independently of \(B\), including \(J_m=0\).
For each fixed \(B\), \(J_m\le10M_0m/\log p\) gives \(d_m\le m/2\) uniformly eventually.
Taking \(m=\min(2t,N_B)\) through \(t=N_B-d_{N_B}\) costs at most two on rescaling and the rotation mean recovers the weighted \(Y\).
Lifting to all \(p\)-th roots with factor \(p\lfloor t/p\rfloor/t\) contracts \(W\), so inversion of \(I-D_p/p\) costs at most \((1-1/p)^{-1}\le2\).
This is exactly the v105 input for \(Je\).

The resulting \(K_0\) is independent of \(B\).
For fixed \(B>K_0\) we get \(N_B-d_{N_B}<N\le N_B\), forcing \(J_{N_B}\ge1\), \(N_B/N\to1\) and \(N_B-N=O_B(D)\).
If \(M_0=0\) this is impossible.
Otherwise \(N_B/\log p\ge1/(10M_0)>1\), hence eventually \(D\ge1\).
The part of \(I_{N_B}\) below \(N\) has mass at most \(K_0\), giving the strict lower bound in line 58 with \(C_B\) enlarged to include the endpoint.
Since \(N\le\sigma H\), the chosen \(m_i\) fits in \(H-N\), with \(m_i/D\sim\sqrt{\log p}\) and \(m_i/N\sim1/\sqrt{\log p}\).

For the orbit clause I checked v116 (4)–(5) and v137 lines 66–71 and 88–99.
The Euler exponents \(f_j\) are integral by successive constant-one binomial division.
For \(p\nmid n\), subtracting the two trace divisor sums leaves
\[
  \frac{\sum_\beta(\beta^{pn}-\beta^n)}{pn}
     =\sum_{l\mid n} f_{pn/l}/l
\]
over the **full** orbit.
Reflection subtracts exactly the exterior \(r_n\), and \(Jc-K_pJc=D_pJc/p\) disappears under projection.
This gives \(e=R_p(f_{p\cdot}+c)\) for either correction, also at deleted indices because all surviving cofactors there are divisible by \(p\).
Degree preservation at all powers excludes collisions with another rotated maximum.
At \(\beta_0^p\) the surviving coefficient before division by \(n\) is \((1-1/p)/p\), so the series for \(n(R_pr)_n\) has a pole of residue \(-\beta_0^{-p}(1-1/p)/p\) inside the disk.
The reflected entries are bounded for each input.
A uniform octave bound \(B_*\) for that input would give \(|Y_n|\le 2B_*\) by dyadic grouping of \(l\), which contradicts the pole.
Thus an octave of mass exceeding \(i\) can be selected before choosing \(H\) at input \(i\).
No quantitative horizon, shrinking-depth estimate of v116 or determinant estimate of v137 is required.

### The two copies and the short relation (lines 55–137)

For \(m=N+m_i-1<2N\) the earlier columns have weighted quadratic norm \(O(K_0)\) after scaling by \(m/N\le2\).
The construction of \(V_0\) in v136 lines 226–234 uses just those columns and the extension for \(X\).
For each omitted term the two Poisson translates in v95 (3) cost at most \(2u_j e^{mu_j}/p\).
The truncated positive part has bounded kernel norm by two differences, including the corner at zero.
After weighting, the total cost is \(O((m/N)M_0p^{\alpha m/N-1})=o(1)\) for each fixed \(1/2\le\alpha<1\).
The retained logarithmic derivative has boundary norm at most \(\#S/(pN)\le M_0/(\alpha p\log p)\) by the Poisson formula.

Taking the rotation difference **before** dividing by \(z^N\) removes all the missing terms, however many there are.
Below \(N\) the remaining coefficients vanish, and below \(2N\) each new column contributes just its first harmonic.
Thus the multiplier on the translated coefficient at \(j\) is \((1+j/N)(1-\omega^{N+j})\).
The two scaled products have joint boundary modulus one, constant at least \(e^{-2M_0}\) and at most \(2M_0D/\alpha\le4M_0D\) zeros.
This proves (5) with uniform \(C_1\).
The numerator is analytic past the closed disk after clearing.
The two principal parts have the stated opposite signs at \(a_j,\omega^{-1}a_j\).
Both occurrences remain in the clearing product even for \(\omega=1\).
Each copy costs at most \(p\mu\) in upper depth and \(\mu\) in lower depth, with \(2\mu\le2M_0/(p+1)\).

The real part of the analytic integral with boundary real part \(|A_\omega|\) majorizes \(|A_\omega|\) in the disk by Poisson reproduction and the triangle inequality.
The reciprocal of one plus that integral has no zeros.
One may take the common normalized constant \(c=e^{-2M_0}/(1+C_1)\) by scaling down, preserving both supremum bounds of one.
The choice of real value at zero and conjugate symmetry of the original data make the inverse cyclic Fourier coefficients real even though an individual rotation need not have real Taylor data.

For \(BA,B^2\), normalized Parseval gives combined squared mass at most two.
I checked the collision of C0147 v199 from lines 47–119.
For digit size \(M'\) and mesh \(c^2/4\) the variance and fourth moment before rounding are bounded by \((M')^2v,3(M')^4v^2\) for squared weight \(v\).
The Gaussian comparison gives the two entropy bounds in (4) there, also for zero variance.
Growth of iterated sums is bounded by the number of multiplicity vectors, even with torsion.
Distinct shifts give distinct input sites at each output, so the total variance weight outside the enlarged support is at most \(\epsilon\) times the number of shifts.
The \(3/2\) growth factor leaves strict entropy room against two digits per shift by choosing \(M'\) large, then \(\epsilon\) small.
The intermediate band can be fixed before restoring either tail, with \(4M'\#S_{\rm shifts}\,t_{j+1}<c^2/4\).
Together with the mesh this gives the strict inequality (6) and bounded total length independent of the prime.

Removing the common initial \(z\)-power shifts the coefficients in (6).
At zero the common \(c^2\) multiplies an integral cyclic vector, forcing that vector to vanish.
If \(q_{0,i}=0\) both initial vectors would then vanish.
If \(\mathcal P_i(0,w)=0\), the nonzero \(q_{0,i}\) is invariant under translation by \(N\), impossible since this generates \(C_p\) and the support is bounded.

### First disagreement with cyclic coefficients (lines 138–201)

A failure for a fixed \(C_2\) has \(1\le j<\lfloor C_2 D\rfloor<m_i\) eventually.
Truncation through \(j\) preserves the coefficient tested in (6) and the discrepancy.
The cyclic support of \(d_i\) is at most \(2\ell(\mathcal Q_i)+\ell(\mathcal P_i)\), irrespective of the sizes of the \(e_n\).
At a rotation write \(Z=QL_i-P\) for the discrepancy series and \(D'=\partial/N\).
Through degree \(j\) the numerator defining \(z^jU_i\) is
\[
 B\{Q(1+D')Z-(D'Q)Z\}.
\]
Thus \(U_i(0)=c q_{0,i}(\omega)(1+j/N)d_i(\omega)\) even at a zero of \(q_{0,i}\).
The supremum before division is bounded by the lengths and \(j/N=o(1)\), and division preserves the bound.
This proves control of \(q_{0,i}d_i\) on **all** rotations.

For \(|q_{0,i}(\omega)|\ge\delta>0\), take an arbitrary sequence and stabilize the bounded term lists, coefficient limits and comparisons, including \(j\).
Every fixed group image is \(O_\gamma(j)\).
The basis scales work even if \(j\) remains bounded.
A term whose limiting coefficient vanishes costs \(o(1)\) on the circle and in the disk.
The limiting denominator has constant \(q_0\) of modulus at least \(\delta\).
At \(r_i=\exp(-1/(i(1+j)))\) the circle data \(z^{-j}BE_i\) are bounded and \(r_i^{|\nu_i(\gamma)|}\to1\).
Replacing the denominator by the fixed limit on the unit circle costs \(O(1/i)+o(1)\), and the actual derivative term costs \(O(j/N)\).
These are the v68 comparison hypotheses for \(S_i=BU_i\).
No replacement is made in the exact residual or in counting zeros of the varying denominator.

For every phase sequence in the removability test extract local limits of the bounded analytic entries.
A zero limit for \(B\) makes the product limit zero.
If \(j/R\) stays bounded, \(z_i^{-j}\) stays locally bounded and the residual gives divisibility of the limit of \(U_i\) by the limiting \(q\).
Otherwise take \(R=o(j)\), so \(R=o(D)\), \(t=N/R\to\infty\) and \(\log p/t\to0\).
On a small disk of extreme real parts \(0<v_-<v_+<2v_-\), the signed calculation below gives the v70 primitive with error \(O(e^{-c't})\).
A zero of \(q\) of order \(m\) gives \(m\) zeros of the actual \(q_i\) with repetition, by strict boundary comparison.
For \(k=\operatorname{ord}_{s_0}b\), the two signs have a common count \(e\) with \(2e\le k\).

In the notation of v70 (8), translation changes the operator to \(1+j/N-t^{-1}d/ds\) since \((z_i^{-j})'=(j/R)z_i^{-j}\).
Its error is bounded by \(O(\exp(-c't+(j/R)v_+))=o(1)\).
Let \(T_i\) be monic on all the \(q_i\)-zeros there.
For each fixed polynomial \(f\) solve
\[
 (1+j/N)g_i+t^{-1}g_i'=C_i^-T_i f
\]
by finite differentiation.
Then \(g_i\to(s-s_0)^{e+m}f\).
Integration by parts kills the translated primitive and fraction because \(C_i^-T_i\) clears both.
Consequently all polynomial moments of \((s-s_0)^{e+m}U/(bq^2)\) vanish on that circle.
This removes every principal coefficient, giving \(\operatorname{ord}_{s_0}U\ge k+m-e\ge m\) unless \(U\) is identically zero.
The argument permits all \(m\) roots to be distinct and allows complex coefficients at the chosen rotation.

I checked the passage to the mean in [v68](../../claims/Yin_C_G0917_v68.md#statement).
On each successive torus the limiting Fourier coefficients represent bounded functions by the uniform test bound and Haar convergence.
Nonnegative support of the analytic numerator gives locally uniform analytic representatives almost everywhere by the square-tail disk estimate.
On rational disks with denominator bounded away from zero on the boundary, contour testing passes removability to the averaged numerator.
Indeed the decreasing closed tails of exceptional phases meet only the null exceptional set by compactness, so their probabilities tend to zero.
The uniform logarithmic square bound with nonzero constant gives uniform integrability of the positive log excess of the quotient over the circle bound.
Its mean is convex in real depth by imaginary translation and subharmonicity, bounded above and zero in the limit at zero.
It therefore vanishes.
The bounded holomorphic Fourier coefficients of the quotient vary as \(e^{-\lambda(\gamma)s}\), forcing vanishing at negative weights.
Testing at kernel indices now passes the identity to the next face and finally to the mean.
These checks explain why possible unit-circle zeros and small values of the varying denominator require no uniform inverse.

The mean of the data is exactly \([z^j]BE_i\).
Dividing \(S_i(0)\) by \(q_0\) in v68 changes the proposed right side of (8) by \(o(1)\) since \(q_{0,i}(\omega)\to q_0\) and \(d_i(\omega)\) is bounded here.
Extraction from every putative failing sequence gives uniformity for fixed \(\delta\).

For the remaining rotations, eventual congruences give a torsion-free finitely generated group since each fixed nonzero integer is invertible modulo \(p\) eventually.
The stabilized nonzero \(q_0\) has Haar-null zero set, and character orthogonality gives weak convergence.
The closed sublevels \(\le\delta\) therefore give arbitrarily small upper limiting discarded probability.
For a fixed support bound \(s\) and normalized rotation norms take a first cutoff \(\delta_0\) with discarded probability below \(1/(2s)\).
If \(\|q_{0,i}d_i\|_\infty\le C'\), then
\[
 \|d_i\|_2^2\le (C'/\delta_0)^2+\frac{\|d_i\|_\infty^2}{2s}
             \le (C'/\delta_0)^2+\tfrac12\|d_i\|_2^2 .
\]
This bounds both norms independently of subsequent smaller cutoffs.
The other side of (8) is uniformly bounded by the analytic norms and lengths.
Thus the mean absolute error tends to zero, first at retained rotations and then as the cutoff decreases.
Each inverse Fourier coefficient costs at most this error, including a moving nonzero index of \(d_i\).
Such an integer coefficient forces modulus at least \(c^2-o(1)\), contrary to (6).
This proves (7) for the same pairs at every fixed multiple.

### Independence of the variables, cancellation and integrality (lines 203–292)

By (7) the first disagreement divided by \(D\) tends to infinity, counting no disagreement as infinity and using \(D\ge1\) to absorb the floor.
Taking the minimum with \(m_i\) and then the first dropped degree preserves this property, since the number of terms is bounded and every dropped ratio tends to infinity.
The retained degrees are \(O(D)\).
Both initial vectors survive.
Diagonal stabilization gives the ordered \(\Gamma\) and the separate \(\Lambda\) of cyclic sequences.
Lifting bases gives homomorphisms, with \(\rho_i\varphi=\nu_i\bmod p\) eventually on the entire group by checking finitely many basis elements.
In particular \(a\ne0\) because \(p\nmid N\).

I checked (9) in the ring with **two independent copies** of \(\Lambda\).
Under specialization the second summand uses
\[
 v^N L_i(vz,w/v)=v^N K_i(vz)-w^N K_i(wz).
\]
Its first term cancels the last term of \(L_i(z,v)\).
Clear the three unreduced denominators before substituting the congruences.
The resulting polynomial vanishes modulo \(z^{h_i}\) and has degree \(O(D)\), eventually below \(h_i\).
A fixed finite set of triples \((\gamma,b,c)\) separates under \((\nu_i,\rho_i,\rho_i)\) because the two cyclic coordinates stay separate in \(C_p\times C_p\).
Thus the cleared polynomial is zero in the free Laurent ring.
This step would not follow from setting the two rotations equal.

Least ordinary exponents add over the domain of Laurent coefficients, so the common divisor and both quotients admit the stated normalization.
Over the rational Laurent ring a prime factor of the left denominator stays prime on adjoining \(V\) and cannot divide its numerator.
It must divide one right denominator.
In the first case additivity of widths makes it independent of \(W\) up to a unit.
In the second, the invertible change \(Z'=WZ,\ V'=V/W\) makes the last denominator \(Q(V'Z',1/V')\), independent of \(W\).
The left factor already has no \(V'\) dependence, so it depends only on \(Z'\) up to a unit.
In particular there is no nonunit rotation-only factor.
After removing a common rotation monomial the initial coefficient of \(Q\) is a nonzero integer, so \(Q(Z,1)\ne0\).
Evaluation at \(V=W\) now gives \(R(WZ,1)=0\), hence \(R(Z,1)=0\).
Evaluation at \(W=1\) gives the sign and factor \(-V^a\) in the involution.
Uniqueness of the reduced denominator pairs the multiplicities.
For normalized \(H\) an association of \(H(Z)\) and \(H(WZ)\) forces the unit to be one by their initial terms, exactly the support condition \(\varphi=0\).

Cancellation after specialization requires a separate check.
The initial vector of the common divisor is nonzero and has bounded support by separation.
For prime \(p\) a rational cyclic vector vanishing at a nonidentity rotation is constant on all \(p\) sites, by the irreducibility of \(\Phi_p\).
Indeed \(\Phi_p(1+x)=((1+x)^p-1)/x\) has constant \(p\), all other nonleading coefficients divisible by \(p\), and leading coefficient one.
The reduction and constant-term argument in lines 264–266 therefore applies.
At each nonidentity rotation the common divisor has invertible constant over \(\mathbb C\), giving the reduced congruence there.
Uniformly at every ordinary degree below \(h_i\), the difference in (10) has support at most \(2\ell(Q)+\ell(P)\) in the cyclic coordinate.
The same primitive-root argument forces the entire vector to vanish.
This recovers the identity rotation too, without canceling a zero divisor in \(\mathbb Z[C_p]\).

A content prime of \(Q\) would now divide every coefficient of \(P\) by separation and \(\deg_z\widetilde P_i<h_i\).
For a primitive irreducible \(H(Z)\) choose a nonzero \(P_b\) not divisible by \(H\).
Extracting \(\rho_i(b)\) isolates exactly \(P_{b,i}\) on the right, and \(H_i\) comes out of the coefficient on the left since it is independent of \(w\).
The quotient \((Q/H)L_i\) specializes with integral coefficients and nonnegative ordinary powers.
Thus the coprime \(P_b/H\) has an integral prefix through \(h_i-1\), and every fixed shift is \(O_\gamma(D)=o(h_i)\).

I checked the purely algebraic part of [v74](../../claims/Yin_C_G0917_v74.md#initial) with this horizon.
In the basis-scale expansion the weights in each bounded interval are finite because the positive denominator generators form a finite list with positive minimum when nonempty.
The finite geometric truncation of v39 (9) gives a strict margin beyond each retained weight.
After subtracting earlier integral Taylor groups, a kernel quotient has an integral prefix of length \(\lfloor\eta_v R_i/2\rfloor\) on an unbounded scale tending to infinity, with kernel shifts \(o(R_i)\).
On a bounded scale the kernel is zero by integrality and eventual strict comparisons.
Rank induction therefore puts each coefficient in the localization at polynomials of unit initial scalar.

For an irreducible \(\pi\) dividing no permitted denominator, all expansion coefficients have nonnegative valuation.
Some weight coefficient of \(H\) must be a unit at \(\pi\), since otherwise the product with the series would make \(\pi\) divide \(P_b\) as well.
The independent parameters in v38 (3) preserve that coefficient even when grades coincide.
The parameter twist is a Laurent automorphism before localization and the nonzero constant excludes a common power of the grading variable afterwards.
For the graded denominator \(H^*\) the scaled Bézout identity gives \(H^*W=\pi^h\) with integral series \(W\) and nonzero reduction of \(H^*\).
Reduction in the residue series domain and successive division by \(\pi\) give an integral reciprocal.
Thus no such prime divides the weight-zero coefficient.
Hence the weight-zero coefficient divides a product of permitted denominators, proving unit initial scalar by multiplicativity.
This applies without an analytic witness for \(P_b/H\) or any claim of coprimality after specialization.
Pairing gives the same unit for each twisted factor, and a common sign makes the initial scalar one.

If \(Q=1\), taking the cyclic coefficient at zero in (10) bounds the mass below \(h_i\) by \(\ell(P)\), since the eliminated entries of \(e\) already vanish.
Choosing the integer \(B>K_0+\ell(P)\) before using its fixed \(C_B\) contradicts line 58.
Thus \(Q\) is nonconstant.

### Phase limits and numerator loss (lines 294–368)

The initial scale \(D\) may give \(\lambda_0=0\).
Only this step can repeat the group.
Thereafter the largest absolute basis image gives a nonzero limiting map after extraction, and the kernel splits since the image is finitely generated and torsion-free.
Each next basis has images little-oh of the preceding scale, with maximum at least one eventually.
The finite chain ends at zero.
Order makes the weights on retained supports nonnegative, so taking faces respects products and the terminal face is one.
Earlier discarded exponents have ratios tending to positive infinity at the current scale.

For the common angle and any fixed number of independent uniform rotations, the expectation of a character factors into the continuous average at \(\nu_i(\gamma)\) and the separate cyclic averages at \(\rho_i(b_r)\).
Each fixed nontrivial character eventually has average zero.
This proves product Haar convergence even with the reduction relation between the two lattices.
At converging phases the face sums converge locally uniformly in the open right half-plane.
Cyclic variables have weight zero and introduce no derivative term.

Clearing the two congruences gives a bounded analytic difference divisible by \(z^{h_i}\), since both polynomial lengths are bounded and \(D/N=1/\log p\).
The change of derivative is \(\partial/N=-t_i^{-1}d/ds\).
Division by the monomial proves (11), with \(u_i=h_i/R_i\to\infty\) and \(u_i/t_i=h_i/N\to0\).
For (12) one must return to the original pair.
Division preserves its Hardy bound by taking circular means to the boundary at each fixed input.
Writing \(E=q_i^2a_i-b_i p_iq_i\) for this pair at \(v>0\), the conditional mean of \(|E|\) at scale \(D\) is \(O(e^{-v h_i/D}+D/N)\).
Each Blaschke factor costs at most \(v/D\) in mean negative log modulus, giving \(\mathbb E(1-|b_i|)\le4M_0v\).
For the truncation \(T_L\) in line 337, \(|b_i|T_L\le |a_i|+L|E|\).
Consequently the loss is at most \(4LM_0v+o_L(1)\) for fixed \(v,L\).
Pass first to the phase limit, then to \(v=0\) by bounded continuity and finally to the absolute quotient by monotone convergence off the Haar-null zero set.
This proves (12) with the original \(C_1\).

For (13) use a primitive separating coordinate on the face in \(\Gamma_j\oplus\Lambda\) and extend a split basis.
Localize the **full** coprime pair in the complementary variables.
Clearing a one-variable Bézout identity gives \(UP+VQ=L\ne0\) with \(L\) independent of the separating variable.
Divide \(L\) by the monomial of one term at the least ordinary exponent, including its cyclic part.
This monomial also has separating coordinate zero.
The resulting face is nonzero even with several terms at the least ordinary exponent, by distinctness in the joint lattice.
It remains independent of the separating variable and is coprime to \(Q^{(j)}\) since the latter's extreme coefficients in that variable are units.
A single-term face needs no estimate.

The generic coprimality lemma in v36 applies for arbitrary real additive directions.
Its separating resultant is nonzero also after scalar extension.
In a product neighborhood one can choose complementary parameters making that resultant nonzero at zero, leaving only countably many possible common-zero times and finitely many forbidden last parameters at each.
On disks with zero-free denominator boundary the product of numerator values at all denominator zeros is holomorphic in parameters by contour power sums.
It is thus nontrivial and vanishes on a Haar-null subset of the local arcs.
Countable disks and neighborhoods give the simultaneous conclusion.
Applied to the normalized right side and the denominator face, this gives a uniform positive lower bound near each limiting zero.
Restoring the monomial and bounding \(U\) cost \(O(1+D/R_i)=o(u_i)\) in logarithms, even with negative powers.
At any nearby zero \(x\) of the actual \(q_i\), the identity \(U p_i=L\) gives (13).
No coprimality of the two separately truncated faces was presumed.

### Local counts, including cancellations (lines 341–419)

Fix a generic limit, a zero of order \(k\) of \(q\), and a local limit \(b\not\equiv0\) with order \(l\) there.
On a small fixed disk Rouché gives exactly \(k,l\) zeros of \(q_i,b_i\), respectively.
Dividing by their monic local products leaves units bounded above and below by the boundary estimates, with bounded logarithmic derivatives on a smaller disk.
Include all pairwise distances and \(\eta_i\) in the extraction of logarithmic rates, using infinity for coincidence.
Choose \(\tau\) strictly below all positive finite limits, with \((k+l)\tau<v_-\).
At radius \(d_i=e^{-\tau u_i}\) the within-group distances are \(o(d_i)\), and outside distances are \(\exp(-o(u_i))\).
The groups are disjoint by the triangle inequality.

For a group with \(k'\ge1\) denominator zeros and \(l'\) clearing zeros, center at a denominator zero \(x\).
On its small circle,
\[
 |b_i p_i q_i|\ge \exp(-(k'+l')\tau u_i-o(u_i)),\qquad
 \frac{q_i'}{q_i}=\frac{k'+o(1)}{s-x}.
\]
Indeed (13) and bounded \(p_i'\) give nonvanishing throughout this small disk and \(|p_i'/p_i|\le\exp(o(u_i))\).
The error in (11) is negligible.
For \(\eta_i/d_i\to0\) both derivative terms are negligible.
For \(\eta_i/d_i\to\infty\) the \(q_i'\) term dominates and comparison with \(k'q_i/(s-x)\) gives \(k'-1\) zeros of \(q_i'\).
The choice of rate excludes a third case.
Thus \(q_i^2a_i\) has \(l'+k'\) or \(l'+k'-1\) zeros, leaving at most \(l'-k'\) zeros of \(a_i\).
Even after cancellation the quotient has at least \(k'\) poles there.
Summing and applying the extraction to any failing subsequence proves the first local claim, including the transition line.

For the stronger signed claim the threshold is exactly \(\rho=\lim R_i/D\), equal to one initially and zero later.
For \(\Re s_0>\rho\) shrink so \(v_->\rho\) and \(2v_--v_+>\rho\), with radius below \(\pi/2\).
Every signed lift contributes to the clearing zeros, with order preserved by \(z_i'=-z_i/R_i\).
The normalizing multiplier has no zeros.
Modulo holomorphic terms the sign in line 394 is positive since \(z_i/(z_i-a)\) has residue \(-R_i\) at a lift.
Multiplication by \(pt_i z_i^N s^n\) and integration gives power-sum differences \(O_n(\Delta_i)\), \(\Delta_i=pt_i e^{-t_i v_-}\to0\).
The boundary quotient is bounded there.
At \(n=0\) the degree difference is integral, hence zero eventually.
After extraction the two degrees are \(e\) with \(2e\le l\).
Newton's identities through \(e\) give coefficient differences \(O(\Delta_i)\) since degrees and roots are bounded.
For \(J_i=C_i^+/C_i^- -1\), both \(J_i,J_i'\) have this bound on the boundary.
Replacing \(J_i'/(1+J_i)\) by \(J_i'\) costs
\[
 O\left(\frac{e^{t_i v_+}}{pt_i}\Delta_i^2\right)
   =O\left(pt_i e^{t_i(v_+-2v_-)}\right)=O(e^{-c't_i}).
\]
The strict disk inequality supplies the exponential margin even when \(\rho=1\).
Since \((z_i^{-N})'=t_i z_i^{-N}\), the linear term is exactly \(-(1-\eta_i d/ds)L_i^*\).
Here \(C_i^-L_i^*\) is holomorphic on the disk.
Equation (11) divided on the boundary and \(u_i=o(t_i)\) give the stated error \(O(e^{-c''u_i})\) for the combined comparison.

If \(e<k\), the finite inverse of \(1+\eta_i d/ds\) on \(C_i^-f\) has bounded coefficients for each fixed polynomial \(f\).
Integration by parts removes the primitive and gives the exponentially small moments in line 412.
In the remainder integral of v71 the kernel \((T_i(s)-T_i(y))/(s-y)\) has bounded coefficients of degree below \(k\) in either variable.
With \(U_i=q_i/T_i\) a bounded unit, the moments therefore bound the whole column for \(C_i^-\) in multiplication by \(p_i/U_i\) modulo \(T_i\).
The other columns are bounded on the same fixed circle.
Replacing \(s^e\) by the monic \(C_i^-\) has determinant one, also when \(e=0\).
In the local power bases the diagonal values are \(p_i(x)/U_i(x)\) repeated by multiplicity.
Their product has modulus at least \(\exp(-o(u_i))\) by (13), contradicting the exponentially small determinant.
Thus \(e\ge k\) for **each** sign, with no separation requirement on the roots.

The caution in line 11 concerns the principal parts.
For example at the local level with \(\theta=0\), take lifts \(x>\rho\) real and \(y=x+p e^{-t_i x}\) of opposite signs.
The residues \(e^{t_i x}/(pt_i)\) and \(-e^{t_i y}/(pt_i)\) sum to \(-1+o(1)\), while the second residue times \(y-x\) tends to zero.
Their simple principal parts together tend off the center to \(-1/(s-x)\).
This checks why balancing alone cannot remove the limiting pole.
It asserts no realization of (1) by such a list.

### From local counts to total measure (lines 421–459)

The lift of a point with argument \(\alpha\) has imaginary coordinates \(R_i(\theta-\alpha+2\pi n)\).
Integrating all copies gives \(1/(2\pi R_i)\) for a vertical test of integral one, conditionally on the rotation and also at bounded scales.
This proves (14).
A test strictly positive on any fixed compact set bounds the probability of a lower lift there by \(O(\mu)=o(1)\).
The same holds for any fixed finite number of copies.

Centered Jensen for the normalized \(B_\omega\) at radius \(e^{-1/R_i}\) gives the loss \(\log(1/c)/\log(1/\delta)\), uniform in \(\omega\).
For finitely many rotations a union bound suffices.
At retained angles compactness gives simultaneous locally uniform limits nonzero at one.
For a strict threshold the disjoint disks can be shrunk after this extraction without decreasing the minima of the test.
A violating sequence approaching a generic phase is therefore impossible.
Open unions with increasing common starting index, weak convergence, then \(\delta\downarrow0\) give the tail inequality.
Integrating in the threshold uses Fatou in the lower-limit direction and needs no uniform bound on the number of poles.
In the strict range only the unrotated upper list and the rotated lower list have positive sign.
For each compact test in \(0<\Re s<1\) at stage zero one can instead choose \(\alpha\) above the test, still below one.
The same prefix and (10) work for this witness, which has no lifts there since \(Du_j\ge\alpha\) for retained terms.
A countable exhaustion excludes the strip.

On the joint torus a separating integral coordinate gives a polynomial of bounded degree on each fiber with one coefficient of modulus one and bounded sum of moduli.
Jensen bounds its mean below by minus the degree times \(\log 2\).
Each centered root logarithm has uniformly bounded square integral by comparison near the possible singularity with \(1+|\log|t||\).
This gives uniform integrability at both ends, including the zero-weight face with the cyclic coordinates unchanged.
The identity \(\Delta\log|q|=2\pi\sum_x\operatorname{ord}_x(q)\delta_x\) follows by integrating around the isolated zeros.
Haar translation removes imaginary dependence of the mean and \(\int\psi''=0\), giving \(2\pi\mathbb E X_f=\int\phi\,dU_j''\).
The increasing tests of v37 have second derivatives of bounded absolute integral with signed masses \(1,-1\) near zero and infinity.
They give the difference of the two endpoint means, including zero difference for \(\lambda_0=0\).

For fixed tests the contributing depth intervals are contained in \([a_j/R_{i,j},b_j/R_{i,j}]\) with \(0<a_j<b_j<\infty\).
They are eventually disjoint.
The sum of the finitely many lower limits is at most the lower limit of the sum.
Since \(\phi(v)\le v\), the combined list costs at most \(2(p+1)\mu\le2M_0\) across all stages together.
Only now increase the tests to \(v\).
The telescoping endpoint difference is \(m(Q)\) since the terminal polynomial is one.

### Excluding a factor moved by rotation (lines 461–538)

The two nonassociate factors \(H(Z),H(WZ)\) have the same measure by Haar translation.
The other integral factors have nonnegative measure by Jensen in an order-separating coordinate.
Hence \(m(H)\le M_0\).
The reciprocity step of v36 uses the unit initial coefficient, finite order separation and the strict Smyth bound.
For the order-preserving substitutions the truncated logarithms give the required upper limit, so eventually the leading coefficient is a unit and each irreducible has multiplicative measure below \(\theta_0\).
The exceptional factor \(z-1\) contributes only a sign under reversal.
Separation on the support and its reflection lifts the identity.
No binomial divisibility of a weight-zero face is used.

For each normalized complex irreducible of \(H\), an integral specialization separating the union of the supports preserves its coefficients.
Reversal makes it a monic factor of a monic integral polynomial, so all coefficients are algebraic integers.
Uniqueness after normalization makes Galois permute these factors.
Distinct orbit products are rational, and rational irreducibility forces a single orbit with multiplicity one.
Their supports agree, so each has a support exponent of nonzero reduction if \(H\) moves.
At the first positive weight of the last exponent, every earlier face has kept the entire factor by order.
All its complex factors have the same positive width, and \(H(WZ)\) divides the current face.

Take a fixed number \(n\) of independent uniform rotations with one common angle.
Each complex irreducible factor in copy \(r\) has positive width in a coordinate of \(W_r\) and remains irreducible under the Laurent change of variables.
Another copy has zero width there.
Thus their restricted zeros are disjoint almost surely by the joint coprimality lemma.
Use disjoint disks across **all** the copies in the strict region.
There the signed local count supplies at least the required multiplicities from the same unrotated upper list once the finitely many rotated lower lists are excluded at probability \(o(1)\).
A single lift belongs to at most one of the disjoint disks.
Different periods of the same occurrence give separate lifts already included in (14).
Each twisted restriction has the untwisted marginal law.
The preceding tail argument gives
\[
 2\pi n\,\mathbb E X_f(H)\le\liminf_i p\mu\le M_0 .
\]
Taking \(n\) arbitrarily large after this limit excludes every strict-region zero almost surely by countable tests.
No independence of the pole counts conditional on the common angle is needed.

Extend the stage direction to the full lattice by a splitting, zero on \(\Lambda\).
Equation (12), Haar translation and Fubini give integrability along every bounded imaginary interval for almost every full phase by using integer endpoints.
Full coprimality excludes common zeros on these restrictions.
A pole would have a nonintegrable absolute value, so projection gives absence of axis zeros for \(H\) in its own stage.
This uses the full pair even when the faces have common divisors.
Real reciprocity reflects zeros across this axis for the same phase.
Positive width guarantees a zero almost surely because both extreme weight sums are generically nonzero.
A zero-free exponential sum would have an entire logarithm with real part bounded above by \(C+w|s|\).
Its circle coefficients force all terms of degree at least two to vanish, inconsistent with the two different slopes at real infinity.
Thus \(j>0\) is impossible.

At \(j=0\) only the lines \(\Re s=\pm1\) remain.
For each normalized absolute factor of width \(w>0\) one sign \(a_0\) occurs with positive probability.
Reflection across that line gives an irreducible with common restricted zeros on a positive-measure set, hence an associate.
For last coefficient \(b\) the two extreme equations are \(c'=\bar b e^{-2a_0w}\) and \(c'b=1\), so \(|b|=e^{a_0w}\).
Every conjugate has modulus \(e^{\pm w}\), and at least one lies outside by the nonzero integral norm.
Selecting one distinct factor occurrence for each conjugate and using both end coefficients bounds the minimal polynomial's total logarithmic measure by \(m(H)\).
Smyth gives reciprocity since \(2^{1/8}<5/4<\theta_0\).
With no neutral conjugates the degree \(d\) is even and at least two, with exactly \(d/2\) exterior conjugates.
Dimitrov gives \(w\ge(\log 2)/(4d)\), so the total measure is \(dw/2\ge(\log 2)/8>M_0\).
This contradiction exhausts the moving factors.

Consequently \(Q=Q(Z)\) is supported on \(\ker\varphi\).
Taking the cyclic coefficient at zero in (10) now gives the entire recurrence in (2), with \(P_i=[w^0]\widetilde P_i\).
Explicitly, writing \(Q_i=1+\sum_{d\ge1}q_{i,d}z^{pd}\), the coefficient identity is
\[
 e_{N+j}=[z^j]P_i-\sum_{1\le d\le j/p}q_{i,d}e_{N+j-pd}
 \qquad(0\le j<h_i).
\]
In particular \(P_i(0)=e_N\ne0\), and the recurrence is homogeneous once \(j>\deg P_i\) within this interval.
Strict comparisons and the reduction identity ensure that every nonconstant term of \(Q_i\) has positive exponent divisible by \(p\).
Thus \(p\le\deg Q_i=O(D)\).
Both lengths are bounded by the fixed lengths, the degrees are \(O(D)\), and \(h_i\le m_i\le H-N\) with \(h_i/D\to\infty\), \(h_i/N\to0\).
The inverse series has only exponents in \(p\mathbb N_0\), so at most the support size of \(P_i\) residue classes occur, shifted by \(N\).
This is a conclusion through \(h_i-1\).

Separation identifies \(P_i\) with the specialization of \(P_0=[W^0]P\).
Using \(Q_i(wz)=Q_i(z)\) in both translated terms proves the identity of line 533 modulo \(z^{h_i}\).
The degree bound and joint separation lift it to \(P=P_0-W^aP_0(WZ)\).
A factor common to \(P_0,Q\) would supply an invariant irreducible dividing both terms and hence \(P\).
Therefore the fixed ordinary pair is reduced.
Averaging (12) in the cyclic character gives \(\int|P_0/Q|\le C_1\) by the triangle inequality.
No such reduction of each specialized pair is required.

### The transition and the residual case (lines 540–604)

For \(Q_*=\prod_r H_r^{d_r}\), \(d_r=\lceil k_r/2\rceil\), face multiplicativity gives \(Q_*^{(j)}\mid Q^{(j)}\).
At \(j>0\) the signed count applies on the entire positive half-plane, including coincidences of face zeros by additivity of orders.
At \(j=0\) a zero-width factor is a nonzero constant in \(s\) almost surely.
For a positive-width factor its distinct complex factors have positive width by the Galois argument.
The directional derivative removes all terms of weight zero and is nonzero with strictly smaller width.
Hence it is coprime to that irreducible.
Generic coprimality gives simple zeros for the restriction of each \(H_r\) and disjointness for different \(r\).

For fixed \(E\Subset U\) as in lines 556–560, the zero event is measurable by minimizing the modulus on \(E\), including identically zero restrictions.
It uses the actual character with the limiting direction.
It is exactly invariant under the rotation shift eventually since each support exponent specializes to a multiple of \(p\).
The unrotated count at \(\theta+\arg\omega\) equals the rotated count at \(\theta\), including all periods.
For the indicator of \(B_i^*\), averaging over the cyclic orbit is an orthogonal projection preserving its mean.
Thus the joint probability in (15) is the mean square of the orbit average, at least the square of the original probability.

A double failure allows at most \(2(d_r-1)\) upper lifts in \(U\).
This is \(k_r-2\) for even \(k_r\) and \(k_r-1\) for odd \(k_r\), strictly below \(k_r\) also for \(k_r=1\).
Exclude lower lifts on \(\overline U\) and small \(|b_i(1)|\) at the previously bounded costs.
Any retained failures approaching a generic phase yield a zero in \(E\) by compactness, of multiplicity at least \(k_r\) in the limiting denominator.
After extracting \(b_i\) the unsigned count forces at least \(k_r\) actual poles in \(U\), impossible with so few clearing zeros.
Increasing open unions of neighborhoods free of retained failures cover almost every phase, so the upper limit of the joint failure probability vanishes as \(\delta\downarrow0\).
Equation (15) gives \(\Pr(B_i^*)\to0\).
This avoids extending the signed estimate to equality.

For a strict threshold on the sum for \(Q_*\), finitely many disjoint outer disks with rational data and inner disks containing the respective zeros can be chosen with weighted minima still above the threshold.
Rouché on the inner boundaries makes each certificate persist on an open set.
For finitely many certificates the probability of any needed failure tends to zero by the preceding estimate.
Exhaust the countable choices by finite unions, using weak convergence for each open union before integrating the tail inequality.
This gives a **simultaneous** comparison for \(Q_*\) against one upper list, including the line \(\Re s=1\).
The disjoint intervals and endpoint calculation now give
\[
 \sum_r d_r\,m(H_r)=m(Q_*)\le\liminf_i p\mu\le M_0
\]
on the extracted sequence.
Every \(m(H_r)\) is nonnegative, so each is at most \(M_0\).

For each \(H_r\), multiplication by the bounded \(Q/H_r\) gives \(\int|P_0/H_r|<\infty\).
The fixed rational pair is coprime, the denominator has at least two terms and the rank is positive.
I checked the fixed-denominator part of [v58](../../claims/Yin_C_G0917_v58.md#statement).
For an irreducible \(H\) not associated to \(H^\iota(X)=H(X^{-1})\), its torus zeros lie in \(V(H,H^\iota)\).
For a reciprocal one, a smooth torus zero away from the numerator would make the reciprocal of a real local coordinate nonintegrable after the phase twist.
The common and singular sets have codimension at least two by coprimality and a nonzero lower-degree partial derivative after clearing the least coordinate power.
Thus all torus zeros lie in a fixed algebraic set of codimension at least two, empty in rank one.
Measure zero would force a cyclotomic monomial factor whose torus fiber is Zariski dense in a codimension-one translate, impossible.
Hence \(m(H_r)>0\) and \(m(Q)>0\).

For auxiliary rows \((1,k,\ldots,k^{r'-1})\) in rank \(r'\), each fixed nonzero integral relation fails eventually by the polynomial root bound.
There are finitely many relations of any bounded norm.
The bounded-character theorem applied to the finitely many fixed components with trivial torsion twists therefore excludes nontorsion circle roots eventually.
In rank one the row is \((1)\) and the circle is already zero-free.
Lawton convergence gives a positive total logarithmic measure eventually below both \(\log\theta_0\) and any prescribed \(W>M_0\).
The two end coefficients are then units by Jensen in both directions.
Removing all cyclotomic factors leaves at least one monic irreducible with unit constant and no circle roots, of measure at most this total.
Its roots give the claimed nontorsion units.
No strict bound below \(M_0\) at equality, or degree bound uniform in the fixed Laurent pairs, follows.

The comparison with [v139](../../claims/Yin_C_G0917_v139.md#expansion) concerns its special expansion (4)–(5).
The quadratic term there has coefficients \(\frac p2(l+1)\sum_{a\in E}a^{l-2L}\) at \(2+pl\) before the stated error.
Its derivation uses the specific \(Z_a\), beyond the translated prefix proved here.
Neither this model nor the local caution about v51 supplies a premise.
The argument leaves the invariant case open as an obstruction to bounding \(W_H\) and makes no decision about the [unrestricted gap](../../tasks/Yin_T_G0001_v1.md#contract).

### Dependency evidence and source completeness

I found adequate evidence for the actual inputs.
I accept the established external results below at statement and applicability depth.
I did not re-audit the complete external proofs.
The calculations extending them to the cyclic setting were checked here.

* I compared the relevant bindings in [R1638](Yin_R_G1638_v1.md#finding), [R1689](Yin_R_G1689_v1.md#finding) and [R1705](Yin_R_G1705_v1.md#finding) after checking the estimates.
  The current v105 lines 1–238 and v116 lines 1–267 reproduce the latter two reviewed digests.
  I use the [Sanders v5 estimates](../literature/San20/Yin_U001.md#local-regularity), Propositions 7.1 and 8.1 and Lemmas 2.4, 3.5, 3.7, 3.8 and 4.2, with [R1689's source checks](Yin_R_G1689_v1.md#source-completeness-and-prior-coverage) for the covering parameters, internal qualifications, prime products and reversed damping convention.
  In particular the \(1/(128M_{\rm band})\) choices give oscillation at most \(1/64\) and translated error at most \(1/32\).
  The [fixed modulus product](../literature/Wil74/Yin_U001.md#prime-product) is used at modulus one.
  I subsequently compared [R1732](Yin_R_G1732_v1.md#finding) on the same v136 body, SHA-256 `C09F174EA02CA5CDF9B5A85A99474C59DCE025A80BA7726B33B2FAB8284E2A19`.
  Only its unrestricted crossing calculation and the specified multiplier and column estimates enter.
  I checked the v137 identity directly on lines 66–71 and 88–99 of SHA-256 `EDE41D93F01E43CA1E6814BBB10EF00254863E0680AC721515B67AB6D493CC38`.
  I subsequently compared [R1733](Yin_R_G1733_v1.md#finding) for that identity on the same input.
* For the collision I compared [R1473](Yin_R_G1473_v1.md#finding) and [R1562](Yin_R_G1562_v1.md#finding) at the estimates preceding their respective exactness steps.
  I checked the [v69 residual](../../claims/Yin_C_G0917_v69.md#residual) against [R1598](Yin_R_G1598_v1.md#finding).
  Its historical condition on v68 is covered by [R1597](Yin_R_G1597_v1.md#finding) and the [selected decision](../../claims/Yin_C_G0917_v68.md#decision-successive-analytic-division).
  I compared [R1599](Yin_R_G1599_v1.md#finding) on the shifted test, [R1600](Yin_R_G1600_v1.md#finding) on the determinant and [R1604](Yin_R_G1604_v1.md#finding) on the local estimates and valuation argument, including the grading and truncation covered by [R1560](Yin_R_G1560_v1.md#finding) and [R1561](Yin_R_G1561_v1.md#finding).
  In memory I reproduced the original digests from the v68, v70, v71 and v74 proof bodies by omitting the added v68 subsequence clarification and source section, undoing the Newton link in v70, using v71 lines 1–291 unchanged and omitting the definition label in v74.
  These checks leave the cyclic coefficient argument and its uniformity to the present review.
* I compared [R1558](Yin_R_G1558_v1.md#finding) and [R1559](Yin_R_G1559_v1.md#finding) on the restrictions, means and normalization, [R1572](Yin_R_G1572_v1.md#finding) on balanced clusters, [R1580](Yin_R_G1580_v1.md#finding) on simplicity, [R1601](Yin_R_G1601_v1.md#finding) on full factors and [R1582](Yin_R_G1582_v1.md#finding) on the fixed-denominator implication independently of its v51 application.
  The v36 definition label and the two corrected v58 locators account for their pre-assessment body differences from R1558 and R1582 by direct digest comparison.
  The current v37 line 208 and [PR04b note](../literature/PR04b/readme.md#ronkin) give §2, (1), p. 482.
  I checked the current v37 argument at the indicated passages without assuming byte identity with R1559.
  I found no dependency cycle at these interfaces.
* For the analytic inputs I used [ABR01, pp. 12–15](../literature/ABR01/readme.md#selected-poisson-attribution) on the harmonic components and [GMR18 v2, §7, p. 14](../literature/GMR18/Yin_U001.md#gmr18-u001) for the finite-product derivative.
  [Hay59, Part I, §1.2, (1.2), p. 4](../literature/Hay59/Yin_U001.md#hay59-u001) applies at nonzero centers with integrable circle zeros.
  [Sha23, Theorem 7.43 and Corollary 7.44, pp. 81–84](../literature/Sha23/Yin_U001.md#rouche-disk) apply on disks with strict boundary domination and count multiplicities.
  [Mas12, Problem 7(a), p. 2](../literature/Mas12/readme.md#newton-identity-selected-attribution) identifies the power-sum recurrence for repeated roots over \(\mathbb C\).
  I use the [v68 source conventions](../../claims/Yin_C_G0917_v68.md#sources) and [R1604's passage checks](Yin_R_G1604_v1.md#dependency-evidence-and-source-completeness) for Cauchy estimates, residues, Hilbert representation and the integration theorems, with the measure belonging to each variable in Keh25 Remark 3.54.
  I checked the \(2\pi\) normalization directly as in v37.
* For the algebra in lines 212–285 I used [Hun74, IV.6.1 and IV.6.5](../literature/Hun74/Yin_U005.md#main-proof-chain) over \(\mathbb Z\).
  I checked [Hun74, III.6.11–15, pp. 162–165](../../literature/pdf/Hun74.pdf#page=188) directly for Gauss's lemma, polynomial factoriality before Laurent localization and the Eisenstein argument for the translated prime cyclotomic polynomial.
  This supplies the precise identification for line 266.
  [Bel17, pp. 3, 6–7](../literature/Bel17/Yin_U001.md#bel17-u001) gives the general cyclotomic minimum used in removing torsion.
  For the algebraic-set dimension and scalar-extension facts I used [R1582's recorded checks](Yin_R_G1582_v1.md#source-completeness-and-prior-coverage).
* I checked the original [Smy71, p. 169](../../literature/pdf/Smy71.pdf#page=1) and [Dim19, arXiv:1912.12545v1, Theorem 1, p. 1](../../literature/pdf/Dim19.pdf#page=1).
  The first has a strict product threshold and excludes zero and one.
  The second requires a monic irreducible noncyclotomic polynomial of degree greater than one.
  The [Den09 convention](../literature/Den09/Yin_U001.md#mahler-measure) here is total logarithmic measure with probability Haar measure, without the height conversion.
  For v58 I directly checked [Boy81, §5, p. 459](../../literature/pdf/Boy81--published.pdf#page=7), [BMZ07, Theorem 4.1, pp. 20–21](../../literature/pdf/BMZ07.pdf#page=20) and [Den09 v1, Theorem 14, p. 12](../../literature/pdf/Den09.pdf#page=12).
  The BMZ bound depends only on the fixed component, with no primitivity assumption on the integer row.
  I also checked [BGMP24, §§2.2–2.3, p. 1414](../../literature/pdf/BGMP24.pdf#page=9) and [Theorem 3.1, p. 1416](../../literature/pdf/BGMP24.pdf#page=11) for the logarithmic specialization limit with one row and shortest relation tending to infinity, including zeros on the torus.
  Weak convergence alone would not justify that last limit.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Fixed v138](../../claims/Yin_C_G0917_v138.md) | Complete working candidate, exact digest above, lines 1–604 including the opening comparison and final limitations. |
| [Finding](#finding) | [v138 statement](../../claims/Yin_C_G0917_v138.md#statement) | All hypotheses, (1)–(3), subsequence quantifiers, length, degree and residue bounds, unit and orbit implications. |
| [Finding](#finding) | [v138 witnesses](../../claims/Yin_C_G0917_v138.md#witness) | Crossing mass, horizon, (4)–(5), signs, rotations, normalization, omitted terms, principal parts and depth budgets. |
| [Finding](#finding) | [v138 collision](../../claims/Yin_C_G0917_v138.md#entropy) | Conjugacy, common constant, real cyclic coefficients, entropy, strict (6), shifting and both initial vectors. |
| [Finding](#finding) | [v138 exactness](../../claims/Yin_C_G0917_v138.md#discrepancy) | All of (7)–(8), truncation, varying complex coefficients, residual, every scale, split roots, exceptional rotations and inverse Fourier coefficients. |
| [Finding](#finding) | [v138 rational identity](../../claims/Yin_C_G0917_v138.md#groups) | Single long prefix, groups, specialization, independent evaluation in (9), prime divisors, involution and multiplicities. |
| [Finding](#finding) | [v138 integrality](../../claims/Yin_C_G0917_v138.md#initial) | Cancellation at primitive roots, recovery at identity, (10), contents, coefficient extraction, unit initial scalar and nonconstancy. |
| [Finding](#finding) | [v138 limits](../../claims/Yin_C_G0917_v138.md#scales) | All scales including zero first direction, joint phase laws, face convergence, normalized (11) and original Hardy bound (12). |
| [Finding](#finding) | [v138 local counts](../../claims/Yin_C_G0917_v138.md#local) | Full Bézout estimate (13), both cluster regimes, canceled poles, strict signed comparison, errors and determinant with repetitions. |
| [Finding](#finding) | [v138 mass](../../claims/Yin_C_G0917_v138.md#mass) | All periods in (14), simultaneous comparisons, exceptional sets, strip, endpoints, disjoint intervals and total measure bound. |
| [Finding](#finding) | [v138 moving factors](../../claims/Yin_C_G0917_v138.md#invariance) | Full argument for independent rotations, common upper list, axis, both width cases, arithmetic threshold, (2) and fixed ordinary pair. |
| [Finding](#finding) | [v138 invariant factors](../../claims/Yin_C_G0917_v138.md#factor) | Generic simplicity, (15), simultaneous disks, half multiplicities rounded up, (3), positivity and the strict unit consequence. |
| [Finding](#finding) | [v138 scope](../../claims/Yin_C_G0917_v138.md#limits) | Remaining invariant case, dependence on the pair, horizon and the role of v139. |
| [Finding](#finding) | [v136 data](../../claims/Yin_C_G0917_v136.md#statement) | Lines 17–44, exterior pairs, depth, cutoffs, projection, divisor operators and local norm only. |
| [Finding](#finding) | [v136 multipliers](../../claims/Yin_C_G0917_v136.md#multipliers) | (4)–(5), derivative and boundary estimates for both copies and arbitrary fixed cutoff below one. |
| [Finding](#finding) | [v136 crossings](../../claims/Yin_C_G0917_v136.md#crossings) | Whole proof of (6)–(7) with no small-count hypothesis, including corrected Fejér density and uniform shortened prefix. |
| [Finding](#finding) | [v136 translation](../../claims/Yin_C_G0917_v136.md#translation) | Lines 226–237 only, previous columns, real extension and shallow cost for the new horizon. |
| [Finding](#finding) | [v105 octave implication](../../claims/Yin_C_G0917_v105.md#statement) | Forward (2) for independent complex measures and signed integer lists on the shortened prefix. |
| [Finding](#finding) | [v105 norm](../../claims/Yin_C_G0917_v105.md#measure) | Fourier sign, probability arclength, independent infima and all prefix weights. |
| [Finding](#finding) | [v105 extension](../../claims/Yin_C_G0917_v105.md#bands) | (3) and supporting band estimates, analytic extension with real data, unconstrained higher terms. |
| [Finding](#finding) | [v105 columns](../../claims/Yin_C_G0917_v105.md#indices) | Column norm, old-index tail, inversion and extraction of an earlier occupied octave. |
| [Finding](#finding) | [v105 sieve costs](../../claims/Yin_C_G0917_v105.md#sieves) | Private witness and prime counts and the enlarged losses in (7). |
| [Finding](#finding) | [v105 finite group](../../claims/Yin_C_G0917_v105.md#larger-band) | Parameter substitutions in (8), covering and dimension costs for the smoothing step. |
| [Finding](#finding) | [v105 period argument](../../claims/Yin_C_G0917_v105.md#finish) | Period, primitive characters, projections and final contradiction through line 230 using v90. |
| [Finding](#finding) | [v90 occupation](../../claims/Yin_C_G0917_v90.md#interior) | One-sided block estimates with the new endpoint polynomial. |
| [Finding](#finding) | [v90 sieve](../../claims/Yin_C_G0917_v90.md#sieve) | Prime dilation identities, maximal coprime cover and both thresholds. |
| [Finding](#finding) | [v90 regularity](../../claims/Yin_C_G0917_v90.md#smoothing) | Interval intersection, density, oscillation and shift count with the v105 band norm. |
| [Finding](#finding) | [v90 period](../../claims/Yin_C_G0917_v90.md#period) | Positive interval, rounding, integer path and progression errors in (14)–(16). |
| [Finding](#finding) | [v90 primitive characters](../../claims/Yin_C_G0917_v90.md#recovery) | Shifted progressions, tilted tail and complete and incomplete means in (17). |
| [Finding](#finding) | [v90 final pairing](../../claims/Yin_C_G0917_v90.md#contradiction) | Projection losses, reciprocal sum and separated kernels on the fixed band. |
| [Finding](#finding) | [v89 divisibility](../../claims/Yin_C_G0917_v89.md#witnesses) | Private-witness estimate (6) at exponent two in the v105 sieve. |
| [Finding](#finding) | [C0147 v208 extraction](../../claims/Yin_C_G0147_v208.md#energy) | Hölder, popular sums, walks and growth bound through (3). |
| [Finding](#finding) | [C0147 v210 damping](../../claims/Yin_C_G0147_v210.md#occupancy) | Nonpositive spectrum, damping error and uniform bound after (12). |
| [Finding](#finding) | [C0147 v211 smoothing](../../claims/Yin_C_G0147_v211.md#smoothing) | Interval system and covering estimates used by v90. |
| [Finding](#finding) | [C0147 v211 fibers](../../claims/Yin_C_G0147_v211.md#fibers) | Conditional entropy and commuting projection estimates (16)–(17). |
| [Finding](#finding) | [v25 kernels](../../claims/Yin_C_G0917_v25.md#interpolation) | Second-difference estimate after (7) for a continuous compactly supported symbol with corner. |
| [Finding](#finding) | [v95 shallow terms](../../claims/Yin_C_G0917_v95.md#cutoff) | Poisson translations in (3), boundary derivative and clearing. |
| [Finding](#finding) | [v95 Fejér estimate](../../claims/Yin_C_G0917_v95.md#spacing) | Main-product portion of (9) with both rotated copies counted. |
| [Finding](#finding) | [v106 derivative](../../claims/Yin_C_G0917_v106.md#bounds) | Positive-part cutoff and omitted-term construction in (2) only. |
| [Finding](#finding) | [v106 removal](../../claims/Yin_C_G0917_v106.md#removal) | Conjugate density and shortened frequency agreement in (4). |
| [Finding](#finding) | [v116 orbit](../../claims/Yin_C_G0917_v116.md#statement) | Full-power degree hypothesis, unit, reflected bases and total measure. |
| [Finding](#finding) | [v116 projection](../../claims/Yin_C_G0917_v116.md#projection) | Correction and projection formulas (1) at the repeated prime. |
| [Finding](#finding) | [v116 pole](../../claims/Yin_C_G0917_v116.md#pole) | (4)–(5), residue, individual divergence and octave existence for deletion of p. |
| [Finding](#finding) | [v137 corrections](../../claims/Yin_C_G0917_v137.md#cutoff) | Independent corrected list at lines 66–71 only. |
| [Finding](#finding) | [v137 identity](../../claims/Yin_C_G0917_v137.md#arithmetic) | Projected Euler and reflection identities through line 99 only. |
| [Finding](#finding) | [v111 Euler identity](../../claims/Yin_C_G0917_v111.md#identity) | Trace divisor calculation in (7) at \(j=b=p\). |
| [Finding](#finding) | [v22 Euler exponents](../../claims/Yin_C_G0917_v22.md#euler) | Successive removal through line 179. |
| [Finding](#finding) | [v26 reflection](../../claims/Yin_C_G0917_v26.md#reflection) | Positive Fourier coefficients and exterior correction in (2). |
| [Finding](#finding) | [C0147 v130 coordinates](../../claims/Yin_C_G0147_v130.md#coordinates) | Finite binomial coordinates and positive Fourier formula (2). |
| [Finding](#finding) | [v40 normalization](../../claims/Yin_C_G0917_v40.md#entropy) | Common Poisson multiplier in (5), individual supremum bounds and pre-exactness collision. |
| [Finding](#finding) | [C0147 v199 entropy](../../claims/Yin_C_G0147_v199.md#entropy) | Rounding, both moment bounds, zero variance and parameter order in (4)–(5). |
| [Finding](#finding) | [C0147 v199 shifts](../../claims/Yin_C_G0147_v199.md#supports) | Growth and thresholds (6)–(7) with constants independent of the sites. |
| [Finding](#finding) | [C0147 v199 collision](../../claims/Yin_C_G0147_v199.md#collision) | Finite rounding and tail restoration through line 119, before exactness. |
| [Finding](#finding) | [v69 residual](../../claims/Yin_C_G0917_v69.md#residual) | Product rule through the first disagreement, bounds and circle comparison in (2). |
| [Finding](#finding) | [v68 mean theorem](../../claims/Yin_C_G0917_v68.md#statement) | Entire implication (1)–(2) for complex coefficients and all subsequences of the strict basis chain. |
| [Finding](#finding) | [v68 limiting coefficients](../../claims/Yin_C_G0917_v68.md#limits) | Haar tests, bounded representatives and kernel induction. |
| [Finding](#finding) | [v68 analytic representatives](../../claims/Yin_C_G0917_v68.md#analytic) | Square tails, compact limits, radial convergence and identity (5). |
| [Finding](#finding) | [v68 removability](../../claims/Yin_C_G0917_v68.md#division) | Rational disks, closed exceptional tails and testing all principal parts. |
| [Finding](#finding) | [v68 quotient bound](../../claims/Yin_C_G0917_v68.md#bound) | Uniform logarithmic integrability, boundary values, convexity and simultaneous boundedness. |
| [Finding](#finding) | [v68 Fourier support](../../claims/Yin_C_G0917_v68.md#support) | Holomorphic Fourier integrals, vanishing at negative weights and descent to the mean. |
| [Finding](#finding) | [v70 signed data](../../claims/Yin_C_G0917_v70.md#statement) | Principal parts (2), repetitions and clearing convention only. |
| [Finding](#finding) | [v70 primitive](../../claims/Yin_C_G0917_v70.md#balance) | Sign, equal counts, Newton recurrence and exponential remainder in (4)–(5). |
| [Finding](#finding) | [v70 extraction](../../claims/Yin_C_G0917_v70.md#collision) | Stabilization, scales, inclusive truncation and the circle comparison in (7). |
| [Finding](#finding) | [v70 shifted test](../../claims/Yin_C_G0917_v70.md#removability) | Both scale cases, conjugation of the derivative in (8), polynomial adjoint and orders at split roots. |
| [Finding](#finding) | [v74 fixed pair](../../claims/Yin_C_G0917_v74.md#coefficient) | Stabilization and normalization at lines 409–415 before the separate cyclic cancellation check. |
| [Finding](#finding) | [v74 initial scalar](../../claims/Yin_C_G0917_v74.md#initial) | Purely algebraic argument, finite Taylor windows, rank induction, localization and valuation descent. |
| [Finding](#finding) | [v38 expansion](../../claims/Yin_C_G0917_v38.md#statement) | Ordered ring, splitting and local finiteness of (1). |
| [Finding](#finding) | [v38 grading](../../claims/Yin_C_G0917_v38.md#specialization) | Positive integral grading, independent variables and valuation at coincident grades. |
| [Finding](#finding) | [v38 reduction](../../claims/Yin_C_G0917_v38.md#coprime) | Automorphism, coprimality after localization, scaled Bézout identity and integral reciprocal. |
| [Finding](#finding) | [v39 shifts](../../claims/Yin_C_G0917_v39.md#orders) | Finite truncation, nonnegative shifts and margins (8)–(9). |
| [Finding](#finding) | [v74 scales](../../claims/Yin_C_G0917_v74.md#scales) | Splittings, escape of discarded terms, convergence and residual (6) with a separate initial scale. |
| [Finding](#finding) | [v74 numerator loss](../../claims/Yin_C_G0917_v74.md#bezout) | Auxiliary variable and full-pair identity with zero-weight rotation variables. |
| [Finding](#finding) | [v74 small circles](../../claims/Yin_C_G0917_v74.md#clusters) | All distances, derivative regimes and poles after cancellation. |
| [Finding](#finding) | [v74 joint depth bound](../../claims/Yin_C_G0917_v74.md#mass) | Open unions, lower limits and disjoint intervals before exhausting the tests. |
| [Finding](#finding) | [v71 local determinant](../../claims/Yin_C_G0917_v71.md#determinant) | Adjoint, moments (7), quotient remainders, basis change and product over repeated roots. |
| [Finding](#finding) | [v37 phase laws](../../claims/Yin_C_G0917_v37.md#coprime) | Character convergence extended to independent finite rotations. |
| [Finding](#finding) | [v37 Hardy residual](../../claims/Yin_C_G0917_v37.md#residual) | Division, mean error (4) and Jensen loss (5) for the respective pairs. |
| [Finding](#finding) | [v37 transfer](../../claims/Yin_C_G0917_v37.md#transfer) | Disks, measurability, retained sequences and tail integration for (6). |
| [Finding](#finding) | [v37 logarithms](../../claims/Yin_C_G0917_v37.md#means) | Separating coordinate and uniform square bound up to the two endpoints. |
| [Finding](#finding) | [v37 periodic copies](../../claims/Yin_C_G0917_v37.md#lifts) | Formula (7), multiplicities, all periods and probability normalization. |
| [Finding](#finding) | [v37 first moment](../../claims/Yin_C_G0917_v37.md#mass) | (8)–(9), factor \(2\pi\), endpoint cutoffs and first moment. |
| [Finding](#finding) | [v37 boundary integral](../../claims/Yin_C_G0917_v37.md#blaschke) | Original degree budget, bounded truncations and order of limits. |
| [Finding](#finding) | [v36 conventions](../../claims/Yin_C_G0917_v36.md#statement) | Ordered group, real direction, characters and total logarithmic measure. |
| [Finding](#finding) | [v36 coprimality](../../claims/Yin_C_G0917_v36.md#coprime) | Rational and complex pairs, arbitrary additive directions, simultaneous absence of common zeros and null sets. |
| [Finding](#finding) | [v36 extremes](../../claims/Yin_C_G0917_v36.md#means) | Order separation, additivity and the bounds at both extreme coefficients. |
| [Finding](#finding) | [v36 small measure](../../claims/Yin_C_G0917_v36.md#reciprocity) | Upper approximation, strict Smyth bound, sign and lifting (3). |
| [Finding](#finding) | [v36 two lines](../../claims/Yin_C_G0917_v36.md#reflection) | Positive-width zero existence and association giving (5). |
| [Finding](#finding) | [v36 arithmetic](../../claims/Yin_C_G0917_v36.md#arithmetic) | Reversal, integrality, Galois permutation, (6), minimal degree and the house constant. |
| [Finding](#finding) | [v72 full factors](../../claims/Yin_C_G0917_v72.md#factors) | First positive width, full-pair integrability and projection of the axis exclusion only. |
| [Finding](#finding) | [v56 simple zeros](../../claims/Yin_C_G0917_v56.md#variation) | Directional derivative and generic simplicity through line 117. |
| [Finding](#finding) | [v58 fixed denominator](../../claims/Yin_C_G0917_v58.md#statement) | Positivity, eventual torsion-only circle zeros and unit conclusion including (1). |
| [Finding](#finding) | [v58 algebraic set](../../claims/Yin_C_G0917_v58.md#torus) | Coprimality, smooth and singular torus zeros and codimension. |
| [Finding](#finding) | [v58 substitution](../../claims/Yin_C_G0917_v58.md#specializations) | Fixed-component bounded relations, support separation and rank-one case. |
| [Finding](#finding) | [v58 remaining factors](../../claims/Yin_C_G0917_v58.md#units) | Measure-one classification, specialization through zeros, signed units, strict upper bound and cyclotomic removal. |
| [Finding](#finding) | [C0345 v236 source](../../claims/Yin_C_G0345_v236.md#source) | Bounded character relation of BMZ07 Theorem 4.1 with trivial twists only. |
| [Finding](#finding) | [v51 comparison](../../claims/Yin_C_G0917_v51.md#multiplicity) | Balanced cluster calculation and its upper bound only, as motivation. |
| [Finding](#finding) | [v139 model](../../claims/Yin_C_G0917_v139.md#statement) | Specific polynomial and two horizons as comparison only. |
| [Finding](#finding) | [v139 later terms](../../claims/Yin_C_G0917_v139.md#expansion) | Origin of the second progression in (4)–(5), without adopting the model or its conclusions. |
| [Finding](#finding) | [v139 scope](../../claims/Yin_C_G0917_v139.md#limits) | Line 308 onward, limits of that comparison only. |
| [Finding](#finding) | [G0001](../../tasks/Yin_T_G0001_v1.md#contract) | Comparison with the unrestricted question only, without completion review. |
| [Finding](#finding) | [G0001 context](../../tasks/Yin_T_G0001_v1.md#decision-resume-adjacent-and-trace) | Task reference in line 7 only, with no change of status or authority. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | Normalized Haar logarithm and one-variable convention, excluding the height sentence. |
| [Finding](#finding) | [Smy71](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Theorem on p. 169, exact reversal and exclusions for both uses. |
| [Finding](#finding) | [Dim19 via Smy08](../literature/Smy08/Yin_U001.md#smy08-house) | Dim19 v1 Theorem 1, p. 1, at the noncyclotomic minimal polynomial of degree greater than one. |
| [Finding](#finding) | [Den09 U002](../literature/Den09/Yin_U002.md#specializations-and-remaining-source-reports) | Theorem 14, p. 12, full Laurent limit for the auxiliary rows. |
| [Finding](#finding) | [Hun74 modules](../literature/Hun74/Yin_U005.md#main-proof-chain) | IV.6.1 and IV.6.5 for finite-rank subgroups and finitely generated torsion-free images. |
| [Finding](#finding) | [Bel17](../literature/Bel17/Yin_U001.md#bel17-u001) | Cyclotomic minimum and binomial factorization only. |
| [Finding](#finding) | [Hay59](../literature/Hay59/Yin_U001.md#hay59-u001) | Centered Jensen formula with nonzero center and possible circle zeros. |
| [Finding](#finding) | [Sha23](../literature/Sha23/Yin_U001.md#rouche-disk) | Rouché on the indicated closed disks with strict boundary inequality and multiplicity. |
| [Finding](#finding) | [GMR18](../literature/GMR18/Yin_U001.md#gmr18-u001) | Finite Blaschke boundary derivative with repeated zeros. |
| [Finding](#finding) | [San20](../literature/San20/Yin_U001.md#local-regularity) | Earlier finite-group inputs at the v105 parameters with R1689 qualifications. |
| [Finding](#finding) | [R1689](Yin_R_G1689_v1.md#finding) | Reused coverage for the v105 prefix proof, including the v90 substitutions and source qualifications. |
| [Finding](#finding) | [R1732](Yin_R_G1732_v1.md#finding) | Subsequent comparison for unrestricted crossings and the earlier-column and multiplier estimates only. |
| [Finding](#finding) | [R1733](Yin_R_G1733_v1.md#finding) | Subsequent comparison for the independent correction and projected identity only. |
| [Finding](#finding) | [R1705](Yin_R_G1705_v1.md#finding) | Comparison on the projected Euler list, survival at a maximum and octave existence. |
| [Finding](#finding) | [R1597](Yin_R_G1597_v1.md#finding) | Checked scope of the constant-term theorem and analytic source statements. |
| [Finding](#finding) | [R1599](Yin_R_G1599_v1.md#finding) | Comparison on the univariate collision, signed local primitive and shifted test. |
| [Finding](#finding) | [R1604](Yin_R_G1604_v1.md#finding) | Comparison on integral prefixes, Bézout estimate, small circles, simultaneous depths and source checks. |
| [Finding](#finding) | [R1600](Yin_R_G1600_v1.md#finding) | Comparison on the quotient determinant and repeated-root calculation. |
| [Finding](#finding) | [R1558](Yin_R_G1558_v1.md#finding) | Comparison on joint coprimality, positive widths and arithmetic. |
| [Finding](#finding) | [R1559](Yin_R_G1559_v1.md#finding) | Comparison on phase laws, absolute integral, first moment and the corrected Ronkin locator. |
| [Finding](#finding) | [R1582](Yin_R_G1582_v1.md#finding) | Comparison on the fixed-denominator implication and geometric source premises only. |
