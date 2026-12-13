---
author: Yin
---

# Independent whole-proof review of pole counts and height under completed agreement

<a id="finding"></a>
## Whole-proof finding

At 2026-12-13T01:49 UTC I found **no mathematical gap in assertions 1–3 of [Yin_C_G0917_v74](../../claims/Yin_C_G0917_v74.md#statement)**, working text lines 1–486, SHA-256 `0F531C56BE8352B5C9E3986341F6E86C16BDBABEB6B7608409EC836A78BD61F6`.
I recommend acceptance of (3)–(5), including (7)–(10) and the extensions of (4), with the distinct hypotheses and quantifiers below.
This finding makes no adoption or [G0001 completion](../../tasks/Yin_T_G0001_v1.md#contract) decision.

I reviewed for Yin as a separate Codex agent outside proposal, development and repair, with the fixed text, requested checks, rules and mathematical inputs.
There was no proposer discussion or defense.
I checked the proof and the required arguments of its dependencies before comparing their selected project findings.
I inspected the source units and selected original statements at the scopes given below.
This is a review of the entire written argument without proof-assistant verification.

### Agreement, scales and the analytic identity

Eventual positivity on fixed positive elements gives eventual strict signs on every finite list of nonzero differences.
Thus supports survive, the two degrees are \(o(j_i)\), and \(Q_i(0)=q_0\ne0\) eventually.
Neither \(P_i(0)\ne0\) nor integrality of \(K_i\) is needed in assertions 1 and 2.
In [v40](../../claims/Yin_C_G0917_v40.md#entropy) the positive Poisson average of the modulus of the dilated numerator dominates its modulus inside by harmonic reproduction and the triangle inequality.
The reciprocal \(1/(1+g_r)\) and its product with that dilation have modulus at most one.
Symmetry preserves reality and compact convergence as \(r\uparrow1\) preserves the bounds.
For original bounds \(H=\sup_i\|A_i\|_{H^1}\), \(D=\max(1,\sup_i\|B_i\|_\infty)\), \(b_*=\inf_i|B_i(0)|>0\), common multiplication and division by \(D\) permit \(c=b_*/((1+H)D)\).
The quotient and its true poles persist, and (4) concerns the normalized witnesses when this reduction is used.

On each nonzero subgroup the maximum basis scale is eventually at least one and \(o(j_i)\).
The limiting vector has maximum absolute coordinate one.
The kernel splits by lifting a basis of the finitely generated torsion-free image, so bases extend through the chain and the rank drops.
Each next scale satisfies \(R_{i,l+1}=o(R_{i,l})\), even if the last scale stays bounded.
A positive exponent first removed at an earlier stage has positive weight there and ratio tending to infinity at the present stage.
This proves the compact convergence on the open half-plane, with phases required only on the current subgroup.
Each nontrivial character has eventually zero angular average, so uniform trigonometric approximation as in [v37](../../claims/Yin_C_G0917_v37.md#coprime) gives weak convergence to Haar probability.

The Euler derivative preserves the ideal \((z^{j_i})\).
Clearing the two congruences gives the stated \(G_i\), with
\[
 \|H_i\|_\infty\le \ell(Q)^2+
 \ell(P)\ell(Q)\left(1+\frac{\deg P_i+\deg Q_i}{N_i}\right)
\]
for late indices, using the coefficient sums of the fixed group polynomials.
Indeed the derivative numerator before division by \(N_i\) has norm at most \(\ell(P)\ell(Q)(\deg P_i+\deg Q_i)\).
For each \(i\) divide by the monomial on circles of radius tending to one.
The change of variable gives \(\partial=-R_i\,d/ds\), hence the minus sign in (6).
Here \(u_i=j_i/R_i\to\infty\) and \(\epsilon_i=R_i/N_i>0\) satisfy \(u_i\epsilon_i=j_i/N_i\to0\).

### The full Laurent pair at a smaller face

A single retained term is \(q_0\) and has no zero.
Otherwise a primitive row separating the denominator face exists off finitely many rational hyperplanes.
Choose its splitting on \(\Gamma_l\) and then extend the basis, with \(Y\) the distinguished monomial and \(D\) the subgroup on the other basis vectors.
Localization of the full factorial ring at the nonzero base elements leaves coprime images in \(\operatorname{Frac}(\mathbb Q[D])[Y^{\pm1}]\), since a prime survives as prime or becomes a unit.
Removing powers of \(Y\) there reduces Bézout to the polynomial ring over a field.
Clearing just the base denominators gives \(UP+VQ=L\ne0\) with \(L\) supported in \(D\).
No multivariable Bézout identity with right side one is assumed.

The least exponent \(\alpha\) of \(L\) belongs to \(D\), so \(L_*=X^{-\alpha}L\) retains a nonzero constant on every face and remains independent of \(Y\).
In \(\mathbb C[\Gamma_l]\) a divisor of \(L_*^{(l)}\) has \(Y\)-width zero by additivity of widths.
After a monomial shift a common divisor would divide every coefficient of \(Q^{(l)}\), including a unit from an extreme exponent.
Thus the **complex** assertion of [v36](../../claims/Yin_C_G0917_v36.md#coprime) applies for this additive weight even with a kernel.
I checked its simultaneous exceptional set.
Monomials give the assertion immediately.
Otherwise a separating coordinate gives unit extreme coefficients and coprimality over the base field of fractions gives a nonzero resultant.
In each complex parameter neighborhood one can choose base coordinates with resultant nonzero at \(s=0\), leaving countably many possible common-zero times and finitely many excluded last coordinates at each time.
On a disk with zero-free denominator boundary the contour power sums and Newton identities make the product of numerator values at all denominator zeros holomorphic in the parameters.
It is nontrivial by the preceding choice.
Its zero set on the phase arcs is null by the one-variable identity theorem and Fubini.
Countably many disks and neighborhoods suffice, with identically zero restrictions excluded by evaluation at zero.

Consequently, for almost every limiting character and **every** sequence approaching it, \(L_*(z_i(s))\) is eventually bounded away from zero on a sufficiently small closed disk around each limiting zero.
Terms outside the subgroup decay there after the initial monomial has been removed.
For any of the finitely many exponents in \(U\) or that monomial, the absolute logarithm of its modulus divided by \(u_i\) is \(|\nu_i(\gamma)|\Re s/j_i=o(1)\) uniformly there.
At a specialized denominator zero, \(U p_i=L\), so a lower bound for \(|L|\) and an upper bound for \(|U|\) give (7) simultaneously for all these zeros.
This reasoning tolerates a common factor of the two truncated faces and even a vanishing numerator face.

### Arbitrarily split zeros and poles after cancellation

Fix a good character and a sequence with \(b_i\to b\not\equiv0\) as in [the local assertion](../../claims/Yin_C_G0917_v74.md#clusters).
On a sufficiently small fixed disk, strict boundary comparison gives \(k\) denominator zeros and \(l_0\) zeros of \(b_i\), all tending to the center.
Boundary division by their monic products gives upper and positive lower bounds for the holomorphic units on the whole disk by maximum modulus applied also to their inverses.
Their logarithmic derivatives are bounded on an inner disk.
The same inner disk gives a uniform derivative bound for \(p_i\) by its fixed coefficient length.

On an arbitrary failing subsequence label the zeros with repetitions.
There are finitely many distance sequences, including \(\epsilon_i\), so their scaled negative logarithms have simultaneous subsequential limits in \([0,\infty]\).
Take \(0<\alpha<v_-/(k+l_0)\) strictly below every positive finite limit.
For \(\delta_i=e^{-\alpha u_i}\) each distance is either \(o(\delta_i)\), including coincidences, or \(e^{-o(u_i)}\gg\delta_i\) with ratio tending to infinity.
The former relation is transitive.
One circle per group meeting the \(q_i\)-zeros thus encloses exactly its own group, and the disks are disjoint.
In particular \(\epsilon_i/\delta_i\) tends to zero or infinity.

On a group circle centered at a \(q_i\)-zero \(\rho_i\), the \(k'\) internal logarithmic derivative terms each equal \((1+o(1))/(s-\rho_i)\) uniformly.
External terms and the unit contribute \(o(1/\delta_i)\).
The internal distances are \((1+o(1))\delta_i\) and the external ones cost only \(o(u_i)\) in logarithms, also for the \(l'\) local zeros of \(b_i\).
By (7) the \(O(\delta_i)\) variation of \(p_i\) is negligible relative to its central modulus.
Hence \(p_i\) is zero-free throughout the small disk, \(|p_i'/p_i|\le e^{o(u_i)}=o(1/\delta_i)\) and the residual divided by \(|b_i p_i q_i|\) on the circle has modulus at most
\[
 O(1)\exp\big(-[v_--(k'+l')\alpha]u_i+o(u_i)\big)=o(1).
\]
The strict margin holds also for \(l_0=0\).

If \(\epsilon_i/\delta_i\to0\), both logarithmic derivatives multiplied by \(\epsilon_i\) tend uniformly to zero on the circle.
Rouché comparison with \(b_i p_i q_i\) counts \(l'+k'\) zeros of \(q_i^2 a_i\).
If the ratio tends to infinity, \(\epsilon_i b_i p_i q_i'\) dominates, since \(|q_i'/q_i|\sim k'/\delta_i\).
The comparison of \(q_i'\) with \(k'q_i/(s-\rho_i)\) is strict and the latter is holomorphic with exactly \(k'-1\) zeros, including when \(k'=1\).
Thus the second count is \(l'+k'-1\).
Subtracting \(2k'\) leaves \(l'-k'\) or \(l'-k'-1\) zeros of \(a_i\), so a negative count rules out the corresponding configuration.
The sum of positive parts of the pointwise order differences for \(b_i\) minus \(a_i\) dominates their signed sum.
This gives at least \(k'\) actual poles in either case, even with cancellations.
Summation proves the local claim and \(l_0\ge k\) on the original convergent sequence by contradiction.
The claim requires the specified good phases and nonzero limiting clearing function.

### Averaging, depth and the height constant

I checked [v37's logarithmic estimate](../../claims/Yin_C_G0917_v37.md#means) on each retained face.
After separating the support in one coordinate, every circle slice retains a coefficient of modulus \(|q_0|\).
If its degree span is at most \(d\), expansion in roots bounds the mean below by \(\log|q_0|-d\log2\), and the coefficient length bounds it above by \(\log\ell(Q)\).
The centered logarithm is a sum of at most \(d\) rotations or reflections of \(\log|1-r e^{it}|\), \(0\le r\le1\).
For \(r\le1/2\) the modulus is at least \(1/2\) and for \(r\ge1/2\) its square is at least \(2t^2/\pi^2\) on \([-\pi,\pi]\).
This gives a uniform square bound and uniform integrability at both ends.
The endpoint means are \(m(Q^{(l)})\) and \(m(Q^{(l+1)})\), since restriction to the next summand pushes Haar probability to Haar probability.

Around a zero of order \(k\) the logarithm has singular part \(k\log|s-s_0|\), contributing \(+2\pi k\) in the distributional Laplacian.
The square bound justifies averaging against \(\Delta f\).
Translation in the imaginary direction and \(\int\psi=1,\ \int\psi''=0\) give \(\int\phi\,d\omega_l=2\pi\mathbb E X_f\), with local finiteness by smooth majorants.
The increasing tests of [v37](../../claims/Yin_C_G0917_v37.md#mass) have second derivatives on two transition intervals of integrals \(+1,-1\) and bounded absolute integrals by rescaling.
The two endpoint limits give (8) without an endpoint derivative assumption.

The zero counts against continuous nonnegative tests are lower semicontinuous by disjoint disk persistence, with value zero on the null exceptional set of identically vanishing restrictions.
The lifts of a pole \(a\) have real coordinate \(R_i v(a)\) and imaginary coordinates \(R_i(\theta-\arg a+2\pi n)\).
Their orders are preserved since \(z_i'\ne0\).
Summing over \(n\in\mathbb Z\) and integrating over one angular period gives \(\phi(R_i v(a))/(2\pi R_i)\) per order, even for bounded \(R_i\).
This gives measurability and the factor in (9) for arbitrary nonnegative compact tests.

Centered Jensen at radius \(e^{-1/R_i}\) bounds the mean of \(-\log|b_i(1)|\) by \(\log(1/c)\).
Discarding \(|b_i(1)|<\eta\) therefore costs at most \(\log(1/c)/\log(1/\eta)\).
On retained sequences compact extraction gives \(|b(1)|\ge\eta\).
For \(X_f>w\) the finitely many contributing disks can be chosen with weighted minima still above \(w\).
A sequence violating the corresponding eventual neighborhood assertion would admit this extraction and contradict the local count after shrinking the disks.
The open unions by starting index cover the event up to a Haar null set.
Weak convergence, subtraction of the discarded probability, increase of the unions and then \(\eta\downarrow0\) prove the tail inequality without any independence assumption.
Integration and Fatou prove the mean inequality and hence (9).

For fixed tests \(0\le\phi_l(t)\le t\), the finitely many original depth ranges \([a_l/R_{i,l},b_l/R_{i,l}]\) with \(0<a_l<b_l<\infty\) are eventually disjoint.
The sum of their lower limits is bounded by the lower limit of their sum, at most \(\liminf M_i\) on that chain.
Increasing the tests to \(t\) telescopes to \(m(Q)-\log|q_0|\).
Starting with a subsequence realizing the original lower limit proves (3) for the full sequence.
Jensen on increasing radii bounds even the sum of depths of all zeros of \(B_i\) by \(\log(1/c)\).

For fixed \(v>0\) at radius \(e^{-v/S_i}\), let \(e_i\) be the uniform error in lines 315–317.
The residual bound gives \(e_i=o(1)\), and \(|B_i|T_L\le1+Le_i\) follows by division by \(|Q_i|^2+L^{-1}\).
Together with \(|B_i|\le1\), this permits taking logs with error at most \(\log(1+Le_i)\).
The circular mean of \(\log|B_i|\) is \(\log|B_i(0)|\) **plus** the sum of \((v(a)-v/S_i)_+\) over its zeros by order.
Logarithmic singularities at circle zeros are integrable, and those zeros contribute zero to the sum.
Keeping just the orders required by actual poles gives the minus sign in (10).

With the tests fixed and \(0<v<\sigma\) below their supports, every contributing depth \(t\) is at least \(\sigma/R_{i,l}\ge\sigma/S_i\).
Thus \(t-v/S_i\ge(1-v/\sigma)t\), enough to charge the disjoint tests once.
Take the limit of the left side in \(i\) using continuous bounded truncations and the full phase law, and the lower limit of the subtracted sum using (9).
Let \(v\downarrow0\) before expanding the tests, then let \(L\uparrow\infty\).
The truncations increase off \(Q=0\), and \(\log\max(|P|,|Q|)=\log|Q|+\log^+|P/Q|\) almost everywhere with integrable terms.
This gives exactly \(h(P,Q)\le\log(1/c)+\log|q_0|\).
In rank zero the test sum is empty and \(S_i=1\) works.
At \(c=1\) Jensen leaves zero budget.
Already \(P=1,Q=2,K_i=F_i=1/2,B_i=1\) requires the scalar correction in both bounds.

### First discrepancy and unreduced data

Through order \(j_i\), with \(D_i=\partial/N_i\), the product rule gives
\[
 G_i\equiv B_i\{Q_i(1+D_i)Z_i-(D_iQ_i)Z_i\},
 \qquad Z_i=Q_iK_i-P_i.
\]
Only the derivative agreement needs the extra order.
Since \(Z_i\) vanishes below \(j_i\) and \((D_iQ_i)(0)=0\), this gives \(H_i(0)=B_i(0)q_0(1+j_i/N_i)d_i\) even if \(d_i=0\).
This uses just [v69's residual](../../claims/Yin_C_G0917_v69.md#residual).
On the stated circle \(r_i^{-j_i}\le e^{1/i}\), \(r_i^{|\nu_i(\gamma)|}\to1\), and the change in \(Q_i\) is bounded by \(\ell(Q)\deg Q_i/(i(1+j_i))\).
The error in [v68 (1)](../../claims/Yin_C_G0917_v68.md#statement) is
\[
 z^{-j_i} B_i(z)\left((Q_i(e^{\mathrm i\theta})-Q_i(z))E_i(z)
              + B_i(z)(Q_iD_iP_i-P_iD_iQ_i)(z)\right)=o(1)
\]
uniformly.
Given any locally convergent subsequence of \(B_iH_i\) in the scaled coordinates, extract further so that both bounded factors converge.
If \(b\equiv0\) the product is zero.
Otherwise the order bound for \(b\) removes all denominator zeros on the half-plane, for almost every character at every stage.
This proves the full subsequence premise of v68.

I checked the mean theorem itself.
Diagonal character tests give bounded limiting functions on each subgroup torus by the Haar \(L^1\) test bound and Hilbert representation.
The limiting analytic numerator has vanishing Fourier coefficients at negative group elements, and the circle error gives the initial product identity.
The square-summable coefficients with nonnegative weights give analytic versions by the disk mean bound on compact suprema of tails.
For each rational disk, testing off the phases with denominator boundary zeros bounds the reciprocal uniformly on the compact test support.
The decreasing closed tails of phases violating a contour bound have null intersection by compact extraction and the assumed removability.
Weak convergence then forces the averaged contour moments to vanish, removing the entire principal part by countably many disks and powers.
Write \(u_\chi\) for the extended quotient and \(f\) for the limiting circle data at this stage.
Imaginary translation makes the average of \(\log^+(|u_\chi(s)|/\max(1,\|f\|_\infty))\) a function of \(\Re s\).
The logarithmic square bound above gives boundedness and continuity, including limit zero at the boundary by \(L^2\) convergence of the numerator and the product identity.
The disk mean inequality gives convexity by smoothing.
This nonnegative bounded convex function must vanish.
The resulting bounded holomorphic Fourier integrals are multiples of \(e^{-\lambda_l(\gamma)s}\), hence vanish at negative weights.
Testing at kernel indices passes the identity to the next face and finally to the constants.

The mean of \(z^{-j_i}B_i E_i\) is precisely the desired Taylor coefficient since the radial powers cancel.
Dividing \(B_i(0)H_i(0)\) by \(q_0\) leaves the complex square \(B_i(0)^2\) in (4).
Every subsequence permits a further chain proving convergence, which suffices for the original sequence.
For \((TP,TQ)\), the derivative of \(T_i\) cancels and the residual acquires \(T_i^2\).
A further extraction as above gives the local quotient multiplied by the entire retained \(T\)-face, nonidentically zero almost surely by evaluation at zero.
This also handles coincident zeros.
Reapplying v68 divides by \(T_i(0)q_0\) and leaves exactly one \(T_i(0)\), as in the unreduced discrepancy.
Simply multiplying the reduced coefficient identity would have ignored lower coefficients.
For example take \(P=Q=1,\ T=1-2X,\ A_i=B_i=K_i=1\) on \(\Gamma=\mathbb Z\) with the identity specialization and \(c=1\).
The unreduced mass difference and height difference would both be \(\log 2\) against zero budgets, so (3) cannot be transferred in this manner.

For bounded-length moving integer pairs, stabilize the lists and signs of all integral combinations of the support exponents alone.
Including the horizon as a generator would spoil (1).
The quotient by eventual equality is ordered and torsion-free, and basis representatives recover the finite lists eventually with every fixed image \(o(j_i)\).
An integral Laurent gcd normalized to least exponent zero preserves nonnegative supports of both quotients and specializes with nonzero constant.
This proves the extension by further extraction.
If a zero numerator is allowed on a subsequence, \(K_i\) then vanishes below \(j_i\) and direct coefficient extraction gives (4) exactly there.

### Integrality and uniform length

The scalar proof uses the integral prefix and the first congruence alone with the small-shift condition.
In rank zero integrality at zero and integer coprimality suffice.
At positive rank the [v38 expansion](../../claims/Yin_C_G0917_v38.md#statement) is locally finite even for a dense weight group, because the positive generators in the denominator form a finite list.
With none present there is no geometric tail.
The [v39 truncation](../../claims/Yin_C_G0917_v39.md#orders) first takes a finite geometric sum and clears only denominators with nonzero specialized constants.
All discarded numerator weights are strictly above the chosen \(v\), leaving the fixed positive margin \(\eta_v\) after specialization.
The initial exponent difference of a kernel fraction is independent of its presentation by cross multiplication.
The shifts are eventually nonnegative, including weight zero, and strictly increase on each fixed finite list.

Induct over the weights with nonzero coefficients, each having finitely many predecessors and with weight zero included if present.
For preceding coefficients localized at polynomials of unit initial scalar, removing the initial monomials gives integral Taylor expansions by ordinary recursion.
Subtracting the full preceding groups leaves zeros below \(e_{i,v}\) and integral coefficients up to the available horizon.
On an extraction \(R_i\to\infty\), \(e_{i,v}/R_i\to v\) puts the next \(\lfloor\eta_v R_i/2\rfloor\) coefficients within the margin and below \(j_i\).
Every fixed kernel shift divided by this shorter horizon tends to zero.
Rank induction on the reduced normalized kernel fraction puts the coefficient in the enlarged localization.
On a bounded extraction the kernel is zero since integral images tending to zero cannot have eventual strict sign.
The coefficient at \(e_{i,v}\) itself is then integral.
The resulting membership is a fixed algebraic fact at each weight.

For an irreducible \(\pi\) dividing no permitted denominator, every expansion coefficient has nonnegative valuation.
If every weight coefficient of \(Q\) were divisible by \(\pi\), the finite coefficient identities for \(P\) would give a common divisor, including for integer primes.
In [v38's grading](../../claims/Yin_C_G0917_v38.md#specialization) a rational approximation and clearing give strictly positive integral grades for the finitely many positive support weights.
Independent parameters preserve the unit coefficient at collisions of grades.
The minimum coefficient valuation extends multiplicatively because the reductions after scaling have nonzero product.
The Laurent substitution \(t_j\mapsto t_j z^{w_j}\) is invertible before localization.
After localization ordinary polynomial coprimality follows since \(Q^*(0)=Q^{(1)}\ne0\).
A scaled Bézout identity and the integral series give \(Q^* W=\pi^h\).
The residue power series ring is a domain and \(Q^*\) has nonzero reduction.
As long as the right side is divisible by \(\pi\), reduction shows that every coefficient of \(W\) is divisible by \(\pi\), allowing one division and repetition.
The integral reciprocal forces \(v_\pi(Q^{(1)})=0\).
Taking enough permitted multiples for all prime factors shows \(Q^{(1)}\) divides an element of the enlarged multiplicative set.
Initial scalars multiply in the integer ring, hence \(|q_0|=1\).
This step uses neither the binomial conclusion of v38 nor the pole exclusions of v39.

The continuous majorants \(\max(-L,\log\max(|P|,|Q|))\) give the asserted upper limit of specialized heights by weak convergence and integrability, including common zeros.
Consequently \(H=\log(1/c)+1\) works eventually.
I checked [C0147 v199 (2)](../../claims/Yin_C_G0147_v199.md#height) for both nonzero integer polynomials without primitivity, degree or coprimality restrictions.
The exponential of the analytic Poisson integral of the even log maximum has constant \(e^{h}\).
Root reflection and the integrable circle logarithms give two bounded analytic entries with real Taylor coefficients and combined coefficient energy at most two.
The first surviving integer coefficient gives separation \(c_*=e^{-H}\).

In that proof the mesh is \(q=c_*/4\).
For weight energy \(x\) the centered digit sum has second and fourth moments at most \(M^2x\) and \(3M^4x^2\).
Comparison of rounded probabilities with Gaussian weights at \(M^{-2}\) and \(\log(1+1/x)\) gives respectively \(\log M+C_q\) for \(x\le2\) and \(C_{q,M}x\), using \(x\log(1+1/x)\le1\) and treating zero separately.
The coefficient \(3/2<2\) permits first \(M\) large and then the band energy \(\epsilon\) small for strict entropy loss.
The sumset growth bound follows since \((3/2)^k>(k+1)^D\) eventually for fixed \(D\).
More than \(2/\epsilon\) disjoint bands ensure a suitable one, with thresholds fixed before the input.
Outside the enlarged shift set the output energies sum to at most \(|S|\epsilon\).
Subadditivity gives a collision, and restoring tails costs \(4M|S|t_{j+1}<c_*/2\) per coefficient in addition to the mesh.
Separation forces an exact relation with both entries nonzero and each length at most \(L_{\rm pair}(H)=2M\max_{j<J_0}N(D_j)\).
Removing \(z^{\operatorname{ord}_0 V_i}\) from both is legal by regularity at zero and preserves lengths.
Thus \(L(c)=2L_{\rm pair}(\log(1/c)+1)\) works for the sum in (5), and multiplication of the first congruence gives the required prefix.
The index from which this bound works may depend on the pair and sequence.

### Comparison and limits

I compared the signed hypotheses of [v70](../../claims/Yin_C_G0917_v70.md#statement) and [v71 (1)–(3)](../../claims/Yin_C_G0917_v71.md#statement) with the actual proof of v71.
There a possibly zero first weight at \(D_i\) is allowed, and a fixed pair is obtained on a subsequence.
The full occurrence list is charged first and negative occurrences alone at later scales.
The resultant gives an angular loss estimate, and a local primitive and quotient determinant test the signs.
Here the completed pair is given, all nonterminal maps are nonzero and (7) holds along every approach to a good limiting phase.
The argument uses the simultaneous depth accounting of [v71](../../claims/Yin_C_G0917_v71.md#averaging) with actual pole orders throughout.
It needs neither the nontorsion intersection theorem nor the finite-prime resultant argument of v71.
In the signed setting a net simple pole need not record the number of occurrences or their sign.
The new estimates alone give no sign classification, nonconstancy, reciprocity or strict positivity of \(m(Q)\).
The absolute integral estimate in [v37 (3)](../../claims/Yin_C_G0917_v37.md#statement) uses a separate Blaschke degree condition.

For the comparison in line 483 I checked [v73](../../claims/Yin_C_G0917_v73.md#statement) at \(r=1,\ n=2\).
There \(j=6d,\ m/j\to13/12\) and the term \(-2z^{2d}\) in \(q-x^2\) survives since the corrections carry additional growing powers.
At the split zeros, \(y/h\to1\), \(X\to\pm\sqrt2\) and \(p=y^3 W\) with \(W\to X+1\ne0\).
The loss at scale one is \(3d\log a+O(1)\), of order \(j\).
The [coefficient comparison](../../claims/Yin_C_G0917_v73.md#comparison) gives limit zero against \(4c^2\).
This is a finite-margin comparison only, outside (1).
I compared [R1603](Yin_R_G1603_v1.md#finding) at this scope.
Removing the appended assessment and reversing only the clarification naming \(A_0/b=A/B\) at line 435 in memory reproduced its reviewed digest.
I make no separate whole-proof finding on v73.
Neither the existence of completed agreements in general nor a uniform positive Lehmer gap follows.

### Dependency evidence and source completeness

After the direct checks I compared [R1558](Yin_R_G1558_v1.md#finding) for complex restrictions, [R1559](Yin_R_G1559_v1.md#finding) for phase laws, means and lifts, [R1560](Yin_R_G1560_v1.md#finding) and [R1561](Yin_R_G1561_v1.md#finding) for grading and finite truncation, [R1562](Yin_R_G1562_v1.md#finding) for normalization and [R1473](Yin_R_G1473_v1.md#finding) for the pair estimate.
I also compared [R1597](Yin_R_G1597_v1.md#finding), [R1598](Yin_R_G1598_v1.md#finding) and [R1600](Yin_R_G1600_v1.md#finding) at the mean, residual and averaging interfaces.
The pending v68 premise mentioned in R1598 has a [selected proved decision](../../claims/Yin_C_G0917_v68.md#decision-successive-analytic-division) with R1597, and the proof is applicable here.
The current v37 Ronkin locator gives [PR04b, §2, (1), p. 482](../../literature/pdf/PR04b.pdf#page=2), and v38 distinguishes the earlier local proof from the classical normalization.
Earlier reviews supply no verdict on the new face estimate, cluster comparisons, height subtraction or enlarged localization.

I found the source support adequate and accept the following established inputs at statement and applicability depth.
I checked the indicated passages of the retained editions without re-auditing their full proofs.

* [Hun74, IV.6.1 and IV.6.5](../literature/Hun74/Yin_U005.md#main-proof-chain), pp. 218–219 and 221, apply to subgroups and finitely generated torsion-free groups over \(\mathbb Z\).
  For the algebra implicit in lines 159–169 and 446–457 I checked [III.6.11 and III.6.14, pp. 162–164](../../literature/pdf/Hun74.pdf#page=188) before Laurent localization and [III.6.4, p. 159](../../literature/pdf/Hun74.pdf#page=185) with [III.3.9 and III.3.11, pp. 139–140](../literature/Hun74/Yin_U007.md#hun74-principal-ideals) for the one-variable field steps.
* [Den09, arXiv:0905.0604v1, §1, pp. 1–2](../../literature/pdf/Den09.pdf#page=1) gives total measure with Haar probability and the integrability statement.
  The normalized Weil height sentence is unused.
  [Hay59, TIFR electronic edition, §1.2, (1.2), p. 4](../../literature/pdf/Hay59--tifr17.pdf#page=8) applies at a nonzero center with circle zeros allowed, independently of the malformed general display.
  [Section 1.5, Lemma 1, p. 13](../../literature/pdf/Hay59--tifr17.pdf#page=17) gives the root-factor mean.
* In Sha23, 14 May 2023, [Theorems 6.22 and 6.26, pp. 46 and 50](../../literature/pdf/Sha23.pdf#page=46) apply on interior circles, and [Corollary 7.52, p. 88](../../literature/pdf/Sha23.pdf#page=88) on connected disks, with constants immediate.
  I checked [Theorem 7.43 and Corollary 7.44, pp. 81, 83–84](../../literature/pdf/Sha23.pdf#page=81) for multiplicity and strict comparison, and the local orders and contour formulas on [pp. 69–73](../../literature/pdf/Sha23.pdf#page=69).
  [Mas12, Problem 7(a), p. 2](../../literature/pdf/Mas12.pdf#page=2) gives the Newton recurrence over the variables used in v36.
  [ABR01, 1.15–1.16 and 1.20–1.21, pp. 12–15](../literature/ABR01/readme.md#selected-poisson-attribution) gives positivity, mass and reproduction for the dilations.
* [Keh25, May 2025, Theorem 3.45, Lemma 3.50 and Theorem 3.51, pp. 36–38](../../literature/pdf/Keh25.pdf#page=36) apply to nonnegative tests and tails and to bounded truncations on probability spaces, respectively.
  In Remark 3.54, p. 39, the last differential is misprinted as \(d\mu_1(y)\).
  The second variable takes \(d\mu_2(y)\) by exchanging the factors in the first equality, as in v68.
  For the coefficient limits of v68 I checked Theorem 3.58, p. 40, and [Theorem 5.17 and Lemmas 5.26–5.27, pp. 53–56](../../literature/pdf/Keh25.pdf#page=53), with the first inner-product argument conjugate-linear.
  For the CE11 attribution only I used [R1523's recorded check](Yin_R_G1523_v1.md#source-completeness-and-limits-of-reliance) of arXiv:math/0607743v2, §3, pp. 4–5.
  I checked the factor \(2\pi\) by the local calculation above.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [v74 statement](../../claims/Yin_C_G0917_v74.md#statement) | All hypotheses and assertions 1–3, (1)–(5), normalization, scope of extensions and quantifiers. |
| [Finding](#finding) | [v74 scales](../../claims/Yin_C_G0917_v74.md#scales) | Whole chain, phase laws, convergence, clearing, bounds and (6). |
| [Finding](#finding) | [v74 Bézout estimate](../../claims/Yin_C_G0917_v74.md#bezout) | Full localized identity, face coprimality, exceptional characters and uniform (7). |
| [Finding](#finding) | [v74 clusters](../../claims/Yin_C_G0917_v74.md#clusters) | Extraction, arbitrary distances, both derivative regimes, multiplicities and actual pole orders. |
| [Finding](#finding) | [v74 mass](../../claims/Yin_C_G0917_v74.md#mass) | (8)–(9), measurability, exceptional angles, normalization, simultaneous depths and full lower limit. |
| [Finding](#finding) | [v74 height](../../claims/Yin_C_G0917_v74.md#height) | Truncation, (10), same-pole subtraction, all limits and the scalar in (3). |
| [Finding](#finding) | [v74 coefficient](../../claims/Yin_C_G0917_v74.md#coefficient) | (4), extra order, mean recovery, all local limits, fixed unreduced and moving bounded-length pairs. |
| [Finding](#finding) | [v74 initial scalar](../../claims/Yin_C_G0917_v74.md#initial) | Both inductions, bounded scales, enlarged localization, valuation descent and initial unit. |
| [Finding](#finding) | [v74 short presentation](../../claims/Yin_C_G0917_v74.md#short) | Upper limit, (5), uniform constant, regularity, comparison and limits. |
| [Finding](#finding) | [v36 restrictions](../../claims/Yin_C_G0917_v36.md#coprime) | Complex coprime pair, common-zero and null-set arguments for arbitrary additive weights. |
| [Finding](#finding) | [v37 phases](../../claims/Yin_C_G0917_v37.md#coprime) | Character tests and weak convergence on each subgroup. |
| [Finding](#finding) | [v37 clearing](../../claims/Yin_C_G0917_v37.md#residual) | Euler numerator and centered Jensen loss, here with supremum bounds. |
| [Finding](#finding) | [v37 transfer](../../claims/Yin_C_G0917_v37.md#transfer) | Compact extraction, neighborhoods, probabilities and means. |
| [Finding](#finding) | [v37 logarithms](../../claims/Yin_C_G0917_v37.md#means) | Uniform square bound, imaginary shifts and endpoint means. |
| [Finding](#finding) | [v37 lifts](../../claims/Yin_C_G0917_v37.md#lifts) | Full periodization, order and angular constant. |
| [Finding](#finding) | [v37 moment](../../claims/Yin_C_G0917_v37.md#mass) | Projected Laplacian and cutoffs for each face separately. |
| [Finding](#finding) | [v37 boundary](../../claims/Yin_C_G0917_v37.md#blaschke) | Truncation and distinct hypotheses of the absolute integral estimate. |
| [Finding](#finding) | [v38 expansion](../../claims/Yin_C_G0917_v38.md#statement) | Ordered ring, initial scalar and (1). |
| [Finding](#finding) | [v38 grading](../../claims/Yin_C_G0917_v38.md#specialization) | Finite contributions, parameters and valuation for the changed multiplicative set. |
| [Finding](#finding) | [v38 reduction](../../claims/Yin_C_G0917_v38.md#coprime) | Coprimality, scaled identity and integral reciprocal. |
| [Finding](#finding) | [v39 orders](../../claims/Yin_C_G0917_v39.md#orders) | Normalized shifts, (8)–(9) and exact finite margin. |
| [Finding](#finding) | [v39 extraction](../../claims/Yin_C_G0917_v39.md#finite) | Stabilizing exponent comparisons, here omitting the horizon. |
| [Finding](#finding) | [v40 normalization](../../claims/Yin_C_G0917_v40.md#entropy) | Common analytic multiplier, reality and lower bound in (5) only. |
| [Finding](#finding) | [v68 theorem](../../claims/Yin_C_G0917_v68.md#statement) | (1)–(2) and supporting proof through Fourier support, including the zero-rank case and both applications. |
| [Finding](#finding) | [v69 residual](../../claims/Yin_C_G0917_v69.md#residual) | Product rule, disk and circle bounds, no splitting premise. |
| [Finding](#finding) | [v70 signed lists](../../claims/Yin_C_G0917_v70.md#statement) | Hypotheses for comparison only. |
| [Finding](#finding) | [v71 statement](../../claims/Yin_C_G0917_v71.md#statement) | Fixed-pair extraction, signed versus actual counts and distinct conclusions, for comparison. |
| [Finding](#finding) | [v71 local method](../../claims/Yin_C_G0917_v71.md#local) | Resultant loss and signed primitive with determinant, for comparison only. |
| [Finding](#finding) | [v71 averaging](../../claims/Yin_C_G0917_v71.md#averaging) | Adapted disjoint tests and telescoping, with arbitrary terminal scalar. |
| [Finding](#finding) | [v73 example](../../claims/Yin_C_G0917_v73.md#statement) | Finite margin and comparison with (4) at power one only. |
| [Finding](#finding) | [C0147 v199](../../claims/Yin_C_G0147_v199.md#height) | (1)–(2) and proof through the exact collision, including dependence on height alone. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | Haar logarithms, integrability and polynomial convention. |
| [Finding](#finding) | [Hun74 U005](../literature/Hun74/Yin_U005.md#main-proof-chain) | Kernel and image freeness, and ordered group from sequences. |
| [Finding](#finding) | [Hun74 U007](../literature/Hun74/Yin_U007.md#hun74-principal-ideals) | Univariate Bézout coefficients over the respective fields. |
| [Finding](#finding) | [Hun74 polynomial rings](../../literature/pdf/Hun74.pdf#page=190) | III.6.14, factoriality before localization. |
| [Finding](#finding) | [Sha23 U001](../literature/Sha23/Yin_U001.md#rouche-disk) | Strict disk comparisons counting orders. |
| [Finding](#finding) | [Sha23 Cauchy](../../literature/pdf/Sha23.pdf#page=50) | Theorem 6.26 for local derivative bounds and compactness. |
| [Finding](#finding) | [Sha23 maximum](../../literature/pdf/Sha23.pdf#page=88) | Corollary 7.52 on connected disks. |
| [Finding](#finding) | [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) | Centered Jensen, boundary zeros, radial contributions and signs. |
| [Finding](#finding) | [Keh25 convergence](../../literature/pdf/Keh25.pdf#page=36) | Theorem 3.45 and Lemma 3.50 for increasing tests and nonnegative tails. |
| [Finding](#finding) | [Keh25 domination](../../literature/pdf/Keh25.pdf#page=38) | Theorem 3.51 for bounded truncations on probability spaces. |
