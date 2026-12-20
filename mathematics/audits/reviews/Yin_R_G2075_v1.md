---
author: Yin
---

# Independent review of the prime and unit resultants and the fixed comparison loss in C147 v253

## Finding

At 2026-12-20T20:08 UTC I found the full mathematical argument of [C147 v253](../../claims/Yin_C_G0147_v253.md#statement) supported, including (1)–(5) and the incorporated construction from v251.
I found no remaining mathematical gap or unresolved source dependency at this scope.
A fixed comparison gives the limit \(A_Q/w(Q)\), and a requested score \(\delta<B\) admits a comparison with limit strictly above \(\delta\).
The strict loss for every fixed comparison when \(F\) has a circle root is consistent with the supremum in (3).

I reviewed for Sheng Yin as a separate Codex agent in an isolated context and took no part in development or repair.
I received the fixed input, Task requirements and review instructions without proposer discussion or defenses.
I checked the entire working file v253 through line 177 before any later decision, SHA-256 `7CC10D78D9B1FB28D35AEDF317C3C38FE77383305464F05651E4792D1A895631`, and the text of v251 through line 401, SHA-256 `60208FA87F7EDD714DA587FAE4BA7167FC59F26F407B139B10352153C92C96AD`.
I first examined the statements, proofs and necessary mathematical inputs, independently checking all the incorporated segments of v251.
Only after forming initial findings did I read the provenance notes, [R2070](Yin_R_G2070_v1.md#finding) and the earlier review conclusions.
I then checked the source and assessment records at the scopes below.
This is a key-step review and makes no adoption or completion decision.

### Which comparison supplies a given score

The degree charge gives \(B\ge\lambda>0\), and taking \(G=F\) gives finiteness.
An expanding monic integral \(Q\) has \(q\ge2\) and \(m(Q)=\log q\), including repeated factors.
Thus (1) gives \(w(W)=k w(Q)+O(\log k)\) and a score within \(O((\log k)/k)\) of the stated limit for fixed data.
This distinguishes both strict sides of the limit without settling equality at the threshold.

I verified the earlier objection on \(F=X^2-3X+1,\ J=1,\ M_0=1,\ Q=X-2,\ \lambda=4\).
The larger root \(r=(3+\sqrt5)/2\) and its inverse give the product of maxima \((2r-1)(2-1/r)=r^2\).
The resulting limit \(2\log r/(1+\tfrac12\log2)\) is below \(3< B\).
The reading of v251 line 61 that transfers every such threshold to every fixed comparison therefore fails.
In v253 the fixed count guarantees every threshold strictly below its own limit, and the proof chooses \(Q\) after \(\delta\) for the other count.

### The arithmetic construction in v251

Inversion has no fixed point among the roots of \(F\) by irreducibility and \(d\ge2\), so \(d\) is even and \(F(0)=1\).
Each factor of \(J\) has constant term of modulus one, and adjoining monic reversals to a list of other unit minima cannot introduce the reciprocal \(F\).
The power bases and rational coprimality give the finite index \(I\) for the simultaneous evaluation image \(O'\), hence \(I\prod_i O_i\subseteq O'\).
This also works for the empty list.

In the maximal order of \(K_0\), the class representative \(-\alpha_0+m_1 l\) is locally a unit at the modulus and is positive at all real places for sufficiently large \(l\).
The ray field is fixed and abelian, so the count for the specified class of a group of order \(h\) in the open interval is asymptotic to \(T/(h\log T)\) by subtraction, with at most \(2d\) endpoint ideals.
The degree sum bounds both the loss to higher residue degrees by \(d\sqrt{2T}\) and the multiplicity over any rational prime by \(d\).
An integral prime ideal of this class has a totally positive generator \(z\) with \(z+\alpha_0\in m_1\mathcal O_{K_0}\) by the local ray conditions and integrality.
The index in \(m_1\) sends this difference into \(M O_0\).
For a degree-one prime the norm is therefore \(p>0\), with \(p\equiv N_{K_0/\mathbb Q}(-\alpha_0)=1\bmod M\) by the multiplication determinant.
This checks the change from the scalar residue in v238.

The positive units congruent to one preserve the required norms and residues.
For \(N\equiv1\bmod s_0\) the desired vector minus the evaluations of \(X^N+2X+2U\) is congruent to \((-4\alpha_i)_i\) modulo \(M\prod_i O_i\).
Both \((-4\alpha_i)_i\) and the modulus subgroup lie in \(4O'\), so the correction by four times a representative of degree below \(m\) preserves the monic term and gives \(W_0(0)\equiv2U(0)\equiv2\bmod4\).

### Balancing and interpolation

No unit minimum can divide \(Q\) or \(Q^*\), since the moduli of all its conjugates would then have product strictly above or below one.
For each disk factor with zero \(w\) the squared modulus difference \(|x-w|^2-|1-\bar w x|^2=(|x|^2-1)(1-|w|^2)\) gives the claimed comparison, with multiplicities.
Thus \(A_i\ge0\) by the nonzero integral resultant, and \(A_0=A_Q>0\) since \(m(F)>0\) supplies an exterior root.
The increment at the next permitted \(k\) is \(4s_0A_Q+12d\log(1+4s_0/k)\).
Consequently \(k\to\infty\) uniformly as \(T\to\infty\), and the scalar \(L\) of v251 satisfies \(12\log k\le\log L\le12\log k+O(1)\).

The target logarithms for \(F\) sum to \(kA_Q+d\log L+(b-2D-1)m(F)+r\log\delta_0=\log p\), where \(r\) counts exterior roots.
Those for each other factor sum to zero.
After subtracting the starting logarithms, the displacements lie in the respective unit hyperplanes, counting a complex pair twice.
Each power order is full and the sign and residue restrictions have finite index, so rounding in its logarithmic unit lattice has bounded error independent of \(p,b,\delta_0\), also in rank zero.
This proves the two-sided bounds in (6) and the upper bound in (7) of v251, including \(A_i=0\).

The evenness of \(k\) and \(N-2D-1\), positivity at real places and the square \(J^2\) give positive values at all real interpolation nodes.
At a circle node \(D_B(1/x)=1\), so the second contribution to \(D_A(x)\) costs just \(\delta_0\) against a uniform positive lower bound.
The fixed factor from the interior roots is positive on the real segment and zero-free on the disk, and its zeros include every exterior root by conjugation and inversion.
After division by that factor the fixed nodes, including zero, admit bounded conjugate logarithms.
For a logarithmic interpolant bounded by \(H\), the exponential tail times one plus the sum of the Lagrange basis norms can be made less than \(e^{-H}/2\) at one fixed truncation order.
Restoring the factor preserves uniform degree and coefficient bounds and a positive minimum modulus.
This allows the one-tenth inequality first and then the choice of \(b\) in its progression without dependence on the eventual generator.

In (8) the unwanted summand vanishes at each off-circle root of \(F\), and at circle roots the subtraction cancels the reflected term.
The value at each root of \(J\) is zero.
The degree choices remove negative powers, put the reflected term through \(N-1\) and leave only the last term at degree \(N\), with coefficient one.

### Integral rounding and the two root counts

The Lagrange correction on the full simple root set of \(U\) has degree at most \(kn+m-1<N\), respects conjugation and has bounded multipliers by (7).
After subtracting \(W_0\) and dividing by \(4U\) the degree is at most \(kn+b-m-1\).
Successive reduction modulo \(Q\) and cancellation give \(n(k+1)\) independent terms with \(j<n\), since \(Q^*\) is invertible modulo \(Q\) even when \(Q\) has repeated roots.
The shifts fill the remaining degrees.
Rounding preserves every evaluation and both congruences, so monic Eisenstein at two gives irreducibility and the norm products give the signed prime and the absolute unit resultant.
The constant coefficient has modulus at least two, excluding proportional reversal and, by irreducibility and conjugation, circle roots.

There are \(O(k)\) error terms with bounded multipliers of degree at most \(b\) after the correction and rounding.
Grade-\(N\) reversal swaps the powers of \(Q,Q^*\) and reverses the multipliers through \(b\).
For \(T(z)=Q^*(z)/Q(z)\) the powers through \(k\) are bounded on the unit disk and stay bounded out to \(\exp(C_0/k)\) by a bounded logarithmic radial derivative near the circle.
Division by \(L\) gives both \(O_{C_0}(k^{-11})\) bounds in (9), including the continued reverse at zero.

Reversing (8) and using \(J^*(z)^2=J(z)^2\) leaves \(\delta_0 zD_B(z)\) and \(L^{-1}F(z)T(z)^k\) in the indicated parentheses of (10).
The normalized functions are holomorphic on neighborhoods of the closed comparison disks for large \(k\).
Differentiating each disk factor gives angular derivative \((1-|w|^2)/|z-w|^2\) on the circle, hence logarithmic radial derivative \(n\rho_Q\) for the product by the Cauchy–Riemann equations.
It has fixed positive lower and finite upper bounds \(a_0,a_1\) in a sufficiently narrow annulus.
Uniform bounds on the interpolants and their derivatives preserve the positive minimum moduli on a common slightly enlarged disk.

At radius \(\exp(c/k)\) the reflected contribution relative to \(D_A\) is bounded by \(\tfrac1{10}e^{a_1c}(1+o(1))\).
At radius \(\exp(-C/k)\) the competing term relative to \(\delta_0 z D_B\) is \(O(e^{-a_0 C}/\delta_0)\).
Small \(c\) and large \(C\) leave strict margins at least of order \(k^{-2}\) after multiplication by \(J^2\), by separation and simplicity.
The terms of orders \(L^{-1}\) and \(k^{-11}\) are smaller.
Rouché's theorem counts \(2(D_i+D_c)\) zeros of \(W\) in the first disk and \(2D_i+1\) of \(W^*\) in the second.

On the small circles of radii \(c'k^{-3}\) the squared factor has size comparable to \(k^{-6}\).
The ratio powers are exponentially small near an interior node and bounded by \(1+o(1)\) near a circle node.
This gives two zeros of \(W\) per interior or circle node and two of \(W^*\) per interior node, all interior nodes being nonzero.
Inversion has bounded derivative there, so small enough \(c'\) puts the latter pairs within \(k^{-3}\) of the exterior nodes.
The disjoint neighborhoods exhaust the corresponding parts of the global counts.

A fixed sufficiently small disk about zero excludes the nodes and has \(\sup|T|<1\), giving one remaining zero \(z_0\to0\) of \(W^*\), real by uniqueness.
The normalized reverse has constant term \(1/(Lq^k)\) by parity, linear coefficient \(\delta_0+o(1)\) by the fixed-circle estimate and remainder \(O(|z_0|^2)\) at the zero.
Thus \(z_0\sim-1/(\delta_0 Lq^k)\), proving the sign and size of its inverse.
Since \(2D_i+D_c=D\), exactly \(N-2D-1\) roots remain in the stated annulus.
Their contribution is at most \(NC/k=O(1)\), and the pairs near \(J\) also cost \(O(1)\) in total.
This proves the measure estimate and the closed-disk restriction, including expansion for \(J=1\).

### Angular gaps and the degree tails

On the wider strip in v251 the separation \(|J|\gg1/k\) makes \(E_k=O(k^{-9})\).
Disks of radius a small fixed multiple of \(1/k\) give \(E_k'=O(k^{-8})\) on the original strip, and \(D_A+E_k\) stays away from zero.
In logarithmic coordinates the radial derivative of \(\log|T|\) differs from its circle value by \(O(1/k)\) and its angular derivative is \(O(1/k)\) because the boundary modulus is constant.
All other contributions to the derivatives of the log modulus and local argument of \(\mathcal B\) are bounded.
The same small \(c\) and sufficiently large \(C\) give opposite boundary signs for \(\log|\mathcal B|\), using the lower bound \(e^{a_0 C}\) for \(|T|^k\) on the outer circle.
The strictly positive radial derivative of order \(k\) gives a unique periodic graph with \(u'=O(1/k)\).
Along it the lifted argument has derivative \(kn\rho_Q(e^{iv})+O(1)\).
Every successive crossing of an odd multiple of \(\pi\) gives a root and conversely, also across the angular origin.
The phase increment \(2\pi\) gives gaps \(O(1/k)\), so uniform continuity and the positive minimum of \(\rho_Q\) permit evaluation at the left endpoint.
Replacing \(kn\) by \(N-2D-1=kn+O(1)\) proves (2) uniformly.

I checked the expanding degree limit of v229 for the same \(F,\lambda\).
On each fixed list upward rounding increases the degree charge and logarithmic circle supremum by at most \(O(1)\), with at most \(O(\log k)\) more for logarithmic length.
In the finite truncated moment problem the isolated degree point forces the separating normal to have positive objective coordinate, and weak convergence followed by removal of fixed truncations preserves every lower test.
For the resulting optimizer of mass \(a\) at that point, the Poisson and radial losses per degree are bounded by \(\epsilon=((1-a)|\log r|+s\|w_r\|_\infty)/2\) in the notation of v229.
The radial derivative uses a signed Poisson kernel off the crossing and the integrable limit through it.
The outer mass \(t\) satisfies \(t\log R=a\lambda/d+\epsilon\), offsetting the deficit for all integer tests with \(1-a+t>0\) even at the endpoints.

The compact union of circles is conjugation invariant and has transfinite diameter at least \(R>1\).
The recorded realization theorem supplies distinct complete orbits with eventual containment in neighborhoods, which permits closed bands outside the unit circle avoiding the zeros of \(F\).
Bounded roots and distinctness force growing degrees, and the two logarithms are continuous on those bands.
After the orbit limit, taking \(s\downarrow0\) before \(r\uparrow1\) gives a lower bound \(B/(1+a/b)\) for the degree tail in the notation of v229.
Letting \(b\) approach the band parameter from below and then letting that parameter grow gives the required comparison since \(A_Q\ge\log|\operatorname{Res}(F,Q)|\).
For this \(Q\) the strict margin and uniform estimates persist past each fixed degree threshold for all sufficiently large prime intervals.

Every output belongs to the nonreciprocal class in v229, including when some of its roots are interior.
The reflected probability is common to \(W,W^*\), with a coprime choice available for each irreducible test factor.
The mass \(a=d\,m(W)/(\lambda N+d\,m(W))\) satisfies \((1-a)m(W)/N=a\lambda/d\), giving the individual upper bound \(B\).
Thus the lower and upper estimates apply to both degree tails in (3).

Earlier minima in the specified tower are distinct by \(m(P_i)=2^i m(P_0)>0\) and coprime to every cyclotomic factor.
The empty earlier product is allowed.
By integrality each factor of a product with absolute resultant one has absolute resultant one, giving a unimodular multiplication matrix on each power order.
Taking distinct factors suffices also for overlapping periods since each \(X^m-1\) for \(m\ge1\) is squarefree.
This fixes the list before the degree limit and allows interior roots near interior nodes.

I also checked the closing conditional observation of v251 at unit price.
On shrinking strict records, bounded-degree finiteness, the endpoint bounds, additivity and Smyth's strict threshold give reciprocal irreducible units eventually.
A power degree drop would give a lower-degree relative norm with positive total measure at most the record value because extensions over each embedding have equal moduli.
At the first dyadic crossing \(1\le m(F)<2\), the tower bound of v225 uses the signed differences of multiplicities after powering and the degree sum and height bounds \(3adD\) and \(2aH\) on the cancelled rows.
For the triple \(G,1\) with multiplicity \(a\), in the notation of v225, \(D=\deg G/(ad)\) and \(1\le H\le\log\ell(G)/a\).
Hence \((6+\log 2)DH\ge D(6H+\log 2)\ge(j+1)\log 2\), giving v229 (8) and the corresponding lower bound on \(B_1(F)^2\).
This use is conditional and supplies no uniformity across records.

### The loss estimate in v253

The reflected roots \(1/\bar\gamma\) of an expanding \(Q\) give the same list as the roots of \(Q^*\) by conjugation.
The mean Poisson kernel is a continuous probability density with strictly positive minimum \(\mu_Q\).
In v242 (18), for each root \(x\) of \(F\) on or inside the circle, the reflected logarithms with one copy of \(m(Q)\) sum to \(\log|Q(x)|\).
Outside the circle the inversion adds \(n\log|x|\) to \(\log|Q(1/x)|\), giving \(\log|Q^*(x)|\).
This proves \(A_Q=n I_Q(F)+d\,m(Q)\) directly at the required scope, independent of the competitor exclusions in v242.

For each monic irreducible factor \(Y\) of \(Q\), the calculation in v226 (3)–(4) needs only strict exteriority here.
The normalized root distance is at most \(|1-\bar u_\beta u_\gamma|\), with equality across the circle and a difference of squares equal to \((1-|u_\beta|^2)(1-|u_\gamma|^2)\) on the same side.
For each primitive irreducible factor of \(H\), at least one of \(Y,Y^*\) gives a nonzero integer resultant.
Both have the same reflected probability and measure, including the leading coefficient of \(Y^*\).
Adding with multiplicities, with nonnegative contribution from content, gives \(n I_Q(H)\ge-(\deg H)m(Q)\) even for a constant or a cofactor sharing factors with both rows.
The degree-weighted densities add exactly, with no bound on the width of an annulus needed.
This proves the first inequality of (5).
Integration of the nonnegative function \(\log\ell(G)-\log|G|\) against \(\rho_Q\ge\mu_Q\) gives the second with the stated minus sign.

For a boundary root the inequality \(|1-rz|^2\ge r|1-z|^2\) on the circle and the upper bound \(\log 2\) give the radial \(L^1\) limit.
This also justifies integration against each fixed bounded Poisson kernel.
A zero root contributes zero to every positive frequency.
The coefficient of \(\log|G|\) at frequency \(j>0\) is \(-\sum_\beta\bar u_\beta^j/(2j)\).
Its modulus is bounded by \(D_G\) since the nonnegative function \(\log\ell(G)-\log|G|\) has integral \(D_G\) and the opposite coefficient.
On the boundary the kernel is the squared modulus of the geometric sum divided by \(L\), so its harmonic extension is nonnegative.
All \(a\) copies of the roots of \(F\) can therefore be retained in the lower sum.
Writing \(S=\sum_{F(\beta)=0}\mathcal K_L(\bar z u_\beta)\), I obtain
\[
  \frac{D_G}{a}\ \ge\ \frac{3}{2(L^2-1)}
                 \left(S-\frac{\deg G}{a}\right)_+,
  \qquad
  4\sum_{j=1}^{L-1} j(1-j/L)=\frac{2}{3}(L^2-1).
\]
For a pair of cost \(b_G\), the two charges give \(\deg G/a\le d b_G/\lambda\) and \((n\log\ell(G)+(\deg G)m(Q))/a\le w(Q)b_G\).
Inserting these bounds in (5) and taking \(b_G\to B\) gives precisely (4), with factor \(n\mu_Q/w(Q)\) and no requirement that \(a\to\infty\).
At a circle root \(z\) one summand is \(L\), so any integer \(L>dB/\lambda\) gives strict loss.
There is no uniform positive loss as \(Q\) varies since the requested scores can approach \(B\).

### Source support and limits

I found adequate recorded source identifications and applicability checks at the uses below.
I checked the relevant earlier decisions, review relationships and bindings against the mathematical inputs.
With LF endings and a single final newline the texts preceding the decisions in C147 v225, v226, v229, v232, v236, v238, v242 and C933 v35 match the respective review digests.
For C933 v67 the digest in R2011 matches after omitting the later discriminant attribution on line 605, outside the degree and norm passages.
The degree sum uses maximal-order ideals and requires no residue-field action on a higher prime-power quotient.
The argument uses neither the torsion-fiber theorem of v232 nor the prime-element estimate of v236.
I used the recorded external inspections at statement and applicability depth without a new audit of the original proofs.
The historical claim about the absence of other references at revision time was outside the fixed mathematical review.
I performed no formal verification or full-chain review of either alternative for all nonzero integer polynomials.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Individual contract](../../tasks/Yin_T_G0001_v1.md#contract) | Unrestricted total logarithm, alternatives and separate key-step review. |
| [Finding](#finding) | [Resumption](../../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) | Active individual assignment concerning records, powers and multiples. |
| [Finding](#finding) | [Common contract](../../tasks/Yin_T_G0002_v1.md#contract) | All nonzero integer polynomials, with leading coefficient and multiplicities, without completion review. |
| [Finding](#finding) | [v253 scope](../../claims/Yin_C_G0147_v253.md#origin) | Opening claims, reason for distinguishing the quantifiers and extent of incorporation. |
| [Finding](#finding) | [v253 statement](../../claims/Yin_C_G0147_v253.md#statement) | All hypotheses, normalizations, output conditions, prime count, root list, uniformity, both orders of choice, (1)–(3), tower and periods. |
| [Finding](#finding) | [v253 loss](../../claims/Yin_C_G0147_v253.md#loss) | Every \(L,z,Q\) in (4), the positive part, strict circle-root consequence and lack of uniform loss. |
| [Finding](#finding) | [v253 construction](../../claims/Yin_C_G0147_v253.md#proof) | All incorporated arguments, score limit, comparison selection, individual upper bound and both tails. |
| [Finding](#finding) | [v253 loss proof](../../claims/Yin_C_G0147_v253.md#fixed) | Poisson identity, cofactor tests, both inequalities in (5), Fourier coefficients, kernel sum, constants and infimum limit. |
| [Finding](#finding) | [R2070](Yin_R_G2070_v1.md#finding) | Earlier independent finding on the exact v251 text, including the counterexample to the universal threshold reading, consulted after the fresh check. |
| [Finding](#finding) | [v251 origin](../../claims/Yin_C_G0147_v251.md#origin) | Scope of the two earlier comparisons as motivation only. |
| [Finding](#finding) | [v251 hypotheses](../../claims/Yin_C_G0147_v251.md#statement) | Normalizations, finite lists, signed prime and unit conditions, degree tails and the requested-score reading of (1)–(2). |
| [Finding](#finding) | [v251 locations](../../claims/Yin_C_G0147_v251.md#locations) | Fixed comparison asymptotics (3)–(4) and the precise limit on line 61 imposed by the counterexample. |
| [Finding](#finding) | [v251 prime norms](../../claims/Yin_C_G0147_v251.md#proof) | Full order construction, indices, signs, prime count, norm congruences, (5) and integral lift. |
| [Finding](#finding) | [v251 balance](../../claims/Yin_C_G0147_v251.md#balance) | All maxima, progression, \(k,L\), unit lattices, products and uniformity in (6)–(7). |
| [Finding](#finding) | [v251 interpolants](../../claims/Yin_C_G0147_v251.md#interpolation) | Both real prescriptions, signs, exterior zeros, degree and modulus bounds, choices and all evaluations of (8). |
| [Finding](#finding) | [v251 rounding](../../claims/Yin_C_G0147_v251.md#rounding) | Correction at every other node, real span, residues, irreducibility, resultants and both bounds in (9). |
| [Finding](#finding) | [v251 zeros](../../claims/Yin_C_G0147_v251.md#zeros) | Both identities in (10), holomorphy, global and local disk counts, inversion, negative root and total measure. |
| [Finding](#finding) | [v251 gaps](../../claims/Yin_C_G0147_v251.md#gaps) | Strip estimates, nonvanishing, all derivatives in (11)–(12), periodic graph, lifted phase and cyclic normalization. |
| [Finding](#finding) | [v251 cost](../../claims/Yin_C_G0147_v251.md#cost) | Upper and lower comparisons and the prime count with \(Q\) selected for the score. |
| [Finding](#finding) | [v251 tower](../../claims/Yin_C_G0147_v251.md#tower) | Earlier power orders, overlapping periods, conditional record test, dependence on the fixed list and interior roots. |
| [Finding](#finding) | [Mahler measure](../literature/Den09/Yin_U001.md#mahler-measure) | Probability arclength, total logarithm, multiplicities and leading coefficient in both versions. |
| [Finding](#finding) | [Resultants](../literature/JT26/Yin_U001.md#polynomial-conventions) | Ordered root product, signs, leading factors and coefficient length. |
| [Finding](#finding) | [Earlier prime comparison](../../claims/Yin_C_G0147_v236.md#tests) | Expanding single-prime test as background for v251 only. |
| [Finding](#finding) | [Earlier congruence](../../claims/Yin_C_G0147_v242.md#tower) | Preceding minimum and restriction at two as background only. |
| [Finding](#finding) | [Prime generators](../../claims/Yin_C_G0147_v238.md#prime) | Fixed ray class, ideal count and index descent, with the new nonscalar residue checked here. |
| [Finding](#finding) | [Ray quotient](../literature/Mil96/Yin_U003.md#mil96-u003) | Version 4.03, Chapter V, pp. 148–149, 156 and 158, marked signs, local conditions and Artin isomorphism at statement depth. |
| [Finding](#finding) | [Prime ideal density](../literature/KW22/Yin_U001.md#kw22-u001) | Kadiri and Wong v2, Section 1, first display, fixed finite Galois extension and one class at statement depth. |
| [Finding](#finding) | [Degree and norm](../../claims/Yin_C_G0933_v67.md#sources) | Sutherland, Lectures 5–6, degree sum with ramification, residue and principal norms in the maximal order. |
| [Finding](#finding) | [Disk factors](../../claims/Yin_C_G0147_v236.md#proof) | Reversal and strict off-circle comparison, checked with arbitrary multiplicities. |
| [Finding](#finding) | [Order units](../literature/Con26/Yin_U002.md#con26-u002) | Conrad, Theorem 1.1 and Section 3, full orders, doubled complex logarithms and rank zero. |
| [Finding](#finding) | [Interpolation method](../../claims/Yin_C_G0147_v238.md#interpolation) | Fixed factor, bounded logarithms, exponential truncation and exact correction only. |
| [Finding](#finding) | [Real span](../../claims/Yin_C_G0147_v242.md#proof) | List (10) with upper shift \(b-m-1\) and coprimality independent of simplicity. |
| [Finding](#finding) | [Eisenstein](../literature/Con26d/Yin_U001.md#con26d-u001) | Conrad, Theorem 4.1, monic polynomial at two only. |
| [Finding](#finding) | [Angular derivative](../../claims/Yin_C_G0147_v232.md#fibers) | Derivative of each disk factor and normalization of the sum only. |
| [Finding](#finding) | [Rouché](../literature/Sha23/Yin_U001.md#rouche-disk) | Corollary 7.44, strict boundary domination and open-disk counts with multiplicity. |
| [Finding](#finding) | [Cost and comparison](../../claims/Yin_C_G0147_v229.md#statement) | Exact price and denominator, nonreciprocal class and expanding degree limit in (1)–(2). |
| [Finding](#finding) | [Duality](../../claims/Yin_C_G0147_v229.md#dual) | Cofactor test, upward rounding, finite separation, truncations and attainment in (3). |
| [Finding](#finding) | [Upper bound](../../claims/Yin_C_G0147_v229.md#upper) | Individual estimate (6) for nonreciprocal outputs, including mixed root locations. |
| [Finding](#finding) | [Two circles](../../claims/Yin_C_G0147_v229.md#source) | Smoothing, radial losses, endpoint masses, complete orbits, degree growth, forbidden moduli and order of limits. |
| [Finding](#finding) | [Realization](../literature/OS23/readme.md#realization) | Orloski and Sardari v2, pp. 1–3 via v229 and R2046, diameter, Definition 1.1, condition (3) and Theorem 1.2 at statement depth only. |
| [Finding](#finding) | [Separation](../literature/BV04/Yin_U001.md#bv04-u001) | Section 2.5.1, point and closed convex set in the finite truncated problem only. |
| [Finding](#finding) | [Radial derivative](../../claims/Yin_C_G0147_v226.md#realization) | Signed Poisson formula in (7) with the bounded density of v229 and continuity at crossings. |
| [Finding](#finding) | [Tower](../../claims/Yin_C_G0147_v225.md#tower) | Degree-preserving powers of a nontorsion unit and the dyadic bound (2). |
| [Finding](#finding) | [Tower argument](../../claims/Yin_C_G0147_v225.md#proof) | Powered lists, distinctness, congruences, surviving multiplicities and the two resultant bounds for the conditional observation. |
| [Finding](#finding) | [Triple](../../claims/Yin_C_G0147_v225.md#cost) | Degree and pair-height normalizations for \(G,1\). |
| [Finding](#finding) | [Record bound](../../claims/Yin_C_G0147_v229.md#records) | Inequality (8) and the squared cost at unit price only. |
| [Finding](#finding) | [Strict records](../../claims/Yin_C_G0933_v35.md#records) | Conditional strict decreases, integrality, reciprocity and relative norm descent. |
| [Finding](#finding) | [Smyth](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Printed p. 169, strict multiplicative threshold on late monic irreducibles excluding zero and one. |
| [Finding](#finding) | [First crossing](../../claims/Yin_C_G0147_v226.md#records) | Dyadic exponent, degree and measure interval without the later sufficient hypothesis. |
| [Finding](#finding) | [Maximum convention](../../claims/Yin_C_G0147_v242.md#competitors) | Definition of the sum of maxima, including \(P=F\), separate from the simultaneous competitor inequality. |
| [Finding](#finding) | [Maximum identity](../../claims/Yin_C_G0147_v242.md#all-tests) | Formula (18) for \(P=F\) and fixed expanding \(Q\), rechecked without the later window or competitor assumptions. |
| [Finding](#finding) | [Reversal notation](../../claims/Yin_C_G0147_v226.md#statement) | Poisson normalization and distinction from the narrower annular class. |
| [Finding](#finding) | [Reversed tests](../../claims/Yin_C_G0147_v226.md#proof) | (3)–(4) for each irreducible factor of an arbitrary expanding comparison and every cofactor, with content and multiplicities. |
| [Finding](#finding) | [Fourier conventions](../../claims/Yin_C_G0147_v225.md#statement) | Natural logarithm, probability measure and positive index convention. |
| [Finding](#finding) | [Root expansion](../../claims/Yin_C_G0147_v225.md#smoothing) | Formula (17) for every root type, including zero and arbitrary multiplicities. |
| [Finding](#finding) | [Boundary limit](../../claims/Yin_C_G0147_v225.md#energy) | Log series and \(L^1\) convergence preceding (14), also against a fixed bounded kernel. |
| [Finding](#finding) | [Jensen](../literature/Hay59/Yin_U001.md#hay59-u001) | Part I, Section 1.2, (1.2), integrability at circle roots after ignoring monomial factors. |
| [Finding](#finding) | [Poisson](../literature/ABR01/readme.md#selected-poisson-attribution) | Disk kernel, mass and continuous harmonic reproduction on pp. 12–15, with the singular limit checked separately. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | Independent coverage of C933 v35 on strict records and degree preservation. |
| [Finding](#finding) | [R2011](Yin_R_G2011_v1.md#finding) | Independent check of the C933 v67 degree and norm sources and the qualification on the quotient in Lecture 5. |
| [Finding](#finding) | [R2033](Yin_R_G2033_v1.md#finding) | Independent v225 coverage of the tower, radial limit and reflected expansion. |
| [Finding](#finding) | [R2040](Yin_R_G2040_v1.md#finding) | Independent v226 reversal calculation, crossing estimates and first dyadic entry at their original scope. |
| [Finding](#finding) | [R2046](Yin_R_G2046_v1.md#finding) | Independent v229 duality, upper bound, two-circle realization with the primary OS23 v2 statement and conditional record bound. |
| [Finding](#finding) | [R2050](Yin_R_G2050_v1.md#finding) | Independent v232 angular derivative check only, excluding the pullback argument. |
| [Finding](#finding) | [R2055](Yin_R_G2055_v1.md#finding) | Independent v236 disk comparison and scope of the earlier prime test, excluding the analytic prime-element proof. |
| [Finding](#finding) | [R2058](Yin_R_G2058_v1.md#finding) | Independent v238 interpolation and prime-generator checks, including the primary ray class and density statements. |
| [Finding](#finding) | [R2061](Yin_R_G2061_v1.md#finding) | Independent v242 spanning argument, maximum identity (18) and scope of the preceding-minimum comparison. |
