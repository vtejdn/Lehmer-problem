---
author: Yin
---

# Primary components and successive information in C0927 v6

<a id="finding"></a>
## Independent whole-proof finding

**The argument supports (1)–(5), the fixed-cover bound and the stated arithmetic consequences within their specified quantifiers.**
I found no blocking mathematical defect.
The rates concern the law of the translated minimizers with the input fixed, first taking the window length \(N\) to infinity and then the translate count \(m\) to infinity.
The prime removal holds on a density-one set for each prescribed sequence of prime sets.
Neither an arbitrary coupling of the two Haar inputs nor a simultaneous limit in the input, \(N\) and \(m\) is justified.

At 2026-12-13T13:20 UTC I reviewed the [complete v6 candidate](../../claims/Yin_C_G0927_v6.md#statement) for Sheng Yin as a separate Codex reviewer with no involvement in proof development and no proposer discussion or defense.
The working-file SHA-256 was `CCE789C15D918E1B23B972F3E6BDBE00BC2424A44ABE6F41A7B2C99B8DCBBDAC`.
I checked the statement, all proof sections through [the limitations](../../claims/Yin_C_G0927_v6.md#limits) and the necessary premises before consulting prior project review findings.
In particular I read the [v5 argument](../../claims/Yin_C_G0927_v5.md#statement) directly at SHA-256 `54BCD82B168BFD623C105A260A541B8051BAEF0493421749CA5B8F38ABF76B4C`.
I subsequently compared [R1766](Yin_R_G1766_v1.md#finding), which covers those same v5 bytes.
After the [v5 decision](../../claims/Yin_C_G0927_v5.md#decision-second-difference-information) appeared, removing only the assessment suffix and its separating blank line in memory recovered the reviewed digest.
This finding supplies evidence for the specified v6 only and makes no adoption or completion decision.

### Which integer minimizers give the observations

Degree preservation under all positive powers gives complete simple conjugate lists and total logarithmic measures \(a\mu\) for \(P_a\).
After any further positive power \(t\), the measures \(ta\mu\) still distinguish the minima for \(a\in A\cup\{b\}\) and separate them from the root one.
Thus \(P,H\) are coprime, \(HP\) is squarefree with unit endpoints and \(\sigma,\nu>0\).
The initial coordinates parametrize each recurrence torus in both directions.
The map \(H(S)\) on \(X_P\) is onto by real inversion of its integral matrix, since multiplication by \(H\) modulo \(P\) is nonsingular.

For \(N\le D\) the free initial coordinates allow zero cost.
For every \(N>D\), the triangular last block of \(T\) has determinant one.
The feasible real residuals for a lifted window \(y\) are exactly the solutions of \(Tz=Ty+n\) for integral \(n\), since the congruence extends the correction by the recurrence.
For each \(n\) the unique least-norm vector is \(L(Ty+n)\), where \(L=T^tG^{-1}\), with squared norm \((Ty+n)^tG^{-1}(Ty+n)\).
Integer changes of the residual stay in the union of the solution sets.
This gives the circle minimum after division by \(N\), with attainment by coercivity and measurable choice by countable comparison on a fixed section.
Every centered lift at any optimum already minimizes for its induced integer.
A half-integer tie would give two such residuals differing by a coordinate vector, impossible since both are orthogonal to the constants in \(\ker T\).
This does not require uniqueness among optimal corrections.

The map \([n]\mapsto Ln\bmod1\) is well defined by \(LG=T^t\) and injective by the triangular block.
Its image extends to \(X_H\) since \(TL=I\).
For independent Haar \(Y,Z\) on \(X_P\) and \(y_i=Y+iZ\), taking second differences kills the lifted affine input and gives exactly \(w_i=\iota_N(C_i)\) on the window.
Changing the separate lifts by integer vectors \(u,v\) changes \(n_i\) by \(-Tu-iTv\), fixes \(C_i\) and translates \(D_1\) by \(-[Tv]\), known given \(Z\).
These claims use the same measurable correction as a function of each point at a given \(N\).
No consistency between different window lengths is needed.
The argument supplies no extension to unrelated tie choices made jointly after seeing the whole progression.

### The two presentations and the exponential rate

The columns of \(V_N^t\) generate \(\ker_{\mathbb Z} T\) freely because their initial block is the identity and the recurrence is monic.
Monic division gives \(\ker_{\mathbb Z}V_N=T^t\mathbb Z^{N-D}\).
Thus for \(Tu=n\) the choice of \(u\) changes \(V_Nu\) by \(W_N\mathbb Z^D\), while \(n\mapsto n+Ga\) permits \(u\mapsto u+T^ta\) with unchanged image.
If \(V_Nu=W_Nz\), then \(u-V_N^tz=T^ta\), giving \(n=Ga\).
Every target is attained using the initial identity columns of \(V_N\) and taking \(n=Tu\).
This proves (2) over the integers, and the lattice indices give \(g_N=\det G=\det W_N\).

For [C0209 A–B](../../claims/Yin_C_G0209_v1.md#statement) the polynomial is \(H\) and the section length is \(N-D\).
The entries of \(G\) are the coefficient autocorrelations, with symbol \(|H|^2\).
This bounded nonnegative function is positive away from finitely many zeros and has integrable logarithm of mean \(2\sigma\).
Hence the nonnegative-symbol determinant limit and \((N-D)/N\to1\) give \(\log g_N=2\sigma N+o(N)\).
In particular no strictly positive lower bound for \(|H|\) on the circle is needed.

Projecting the \(D\) generators in (2) and reducing modulo \(p\) bounds the number of cyclic primary factors at \(p\) by \(D\), since each nontrivial one contributes one dimension.
For \(u\) distinct prime divisors, ordering them gives \(u!\le g_N\).
If \(u\) were at least a fixed positive multiple of \(N\) infinitely often, the last \(\lfloor u/2\rfloor\) factors would contradict \(\log g_N=O_H(N)\).
Thus even the product split into cyclic primary factors has \(o(N)\) factors.
I use a fixed direct product decomposition of \(\Gamma_N\), with no double counting of a primary group and its factors.
Unused factors can have empty observation sets.

### The recovery premise from v5

I checked the list estimate for approximate arrays as well as the entropy rates.
The proof of superadditivity for \(N\Delta_N\) uses only restriction to adjacent blocks and shift invariance.
The supremum limit follows by repeating a fixed length and dropping the nonnegative remainder.
For the general saving in v5, a largest power at stride \(a\) with \(|\lambda|^a\ge2\) strictly dominates all preceding terms of any finite signed sum.
This gives product mass one by character orthogonality.
After insertion of a character, the zero polynomial contributes \(t/2\) on the selected positions.
Balance forces an odd number of chosen factors and a single noncancelling factor cannot survive at the exterior root.
The other weights sum in modulus to at most \(t^3\) by comparison at parameter one and zero phases.
Thus the mean first harmonic gains at least \(t/(2a)-t^3>0\) for small fixed \(t\), and the common shift converts this into a saving divided by \(2\pi^2\).
This suffices at every fixed input without a smallness hypothesis.

The separate choice \(\delta=c_*\sigma\) in v5 uses only the v3 schedule.
I checked the [v1 density calculation](../../claims/Yin_C_G0927_v1.md#density) and [v3 product](../../claims/Yin_C_G0927_v3.md#correction) at this use.
The rank-one defect of the contracting metric and the determinant modulus \(e^{-\sigma}\) give the one contracted singular direction.
At the ordered Gaussian scales the independent tail cancels after rescaling, and retaining one digit in each difference gives the stated doubling gain when \(\sigma\ge1\).
Shattering the least representatives excludes a collision by lexicographic replacement.
Dilation by the first dyadic \(q\) crossing \(q\sigma\ge1\) costs \(q<2/\sigma\) below one, and subadditivity gives the finite fraction \(c_0\sigma\) in the small range.
Balance and equality of power sums through \(k\) force coefficient norm at least \(2k+2\) for a nonzero multiple of \(H\), including repeated terms.
For the v3 parameter, \(k^2t^{2k}\le4t^4\le c_0/128\) and \(\sigma>1/(32k^2)\).
The error \(t^{2k+1}\) therefore leaves a harmonic gain of at least \(c_0t\sigma/4\), giving \(c_*=c_0t/(8\pi^2)\).

Each bad full block has mean cost at least \(\delta/2\) above \(\Delta_B\), giving an upper bound on the limiting bad fraction of \(2(\Delta-\Delta_B)/\delta\).
The cosine coefficients of squared distance are \((-1)^\ell/(\pi^2\ell^2)\) with absolute sum \(1/6\).
The tail, subthreshold readings and at most \(K_Q\) exceptional positions would save at most \(\delta/8+\eta+K_Q/B<\delta/2\) for \(\eta=\delta/8\) and large \(B\).
The linear spanning proof of v2 applies since evaluation on each progression gives a Vandermonde matrix on distinct powered roots of \(Q\).
The local zero argument below bounds the hits of a homogeneous annihilator on each progression.
Thus \(s\) linearly independent rows and their harmonics can be chosen from the law.

For distinct \(i,i'\) the pair of translates is product Haar by the surjective torus map of determinant \((i'-i)^d\).
The common rule gives identical residual laws and pairwise independence, hence variance \((1-|c|^2)/u\) for a mean of length \(u\).
This calculation is unconditional.
Twice summing the errors \(m^{-3}\) costs at most \(\pi l_0/m\) in chord length by the weight sum \(i(i-1)/2\).
For \(M=\lceil16\pi m/\eta\rceil\), grid orthogonality gives total squared amplitude \(M/m\), hence at most \(4M/(m\eta^2)\le J\) survivors.
At the nearest point the grid error is at most \(\eta/8\), as is the approximation error eventually, so mean error at most \(\eta/4\) ensures survival.
At \(u=\lfloor\sqrt m\rfloor\) the grid error tends to zero, and division by \(c\) costs at most \(1/\eta\).
Both true means succeed with probability tending to one uniformly in the chosen reading, on the same event for all accurate arrays.

At fixed \(B\) the common determinant multiple makes each inverse integral after scaling.
The finitely many block maps therefore propagate a sufficiently small fixed tolerance to any prescribed error \(\epsilon'\) in the first \(B-D\) outputs.
Applying \(H(S)\) kills the corrections, leaving the same multiple of \(H(S)Y,H(S)Z\), with at most \(J^s\) pairs per block.
These outputs are independent Haar points of \(X_P\), the first still Haar given \(Z\).

For resolution \(q>\max(2,\sum_j|p_j|)\), differences within one word satisfy the real recurrence since each integral reading has modulus less than one.
Bounding the initial and final \(d\) coordinates confines a root block to radius \(O_{P,q}(1)\max(1,|\beta|)^{-(N-d)}\).
Complex pairs count twice, giving word probability at most \(K e^{-\nu N}\).
For \(h=2\) use the product and for \(h=1\) count just the first word given \(Z\).
Allowing \(\rho N\) errors costs at most \(\mathcal H_2(\rho)+h\rho\log q\) per coordinate by the Bernoulli flag count.
Choosing \(\rho\) small and \(B\) large puts this plus \(s\log J/B\) below half the strict list margin.
Hence a list of size at most \(e^{(h\nu-\tau)N}\) accounts for probability at most \(K^h e^{-\tau N/2}\) on the event of at most \(\rho N\) errors.
The probability of excess errors has iterated upper bound
\[
 \rho^{-1}\big(2(\Delta-\Delta_B)/\delta+D/B+2hq\epsilon'\big)
\]
by the expected lost fraction, including interval boundaries.
It can be made arbitrarily small at fixed \(\rho\) before the limits.
This verifies the uniform list bound used in v6.
The high-probability atom argument gives the two entropy rates, and enumerating \(D_1\) costs at most \(g_N\) in list size.
The corresponding first-step entropy loss is at most \(\log g_N\) by the reversible recursion from \(D_0=0,D_1,\mathbf C\).

### Congruences and entire primary groups

Multiplication by \(X\) modulo \(H\) is unimodular.
The affine update sends the sum of the first \(N\) outer products to that of powers \(1\) through \(N\), then restores the zeroth term.
On augmented coordinates its inverse sends \((W,c)\) to \((A_H^{-1}(W-ce_0e_0^t)(A_H^{-1})^t,c)\), an integral map.
The \(D\)-fold tensor has an integral determinant row by expansion and remains unimodular.
The determinant is positive from \(N=D\), including the auxiliary origin \(W_D=I\).

The reduction of \(U\) modulo three has finite order \(h\).
For \(B=U^h\) and each origin \(D\le a<D+h\), injectivity gives \(BE=E\) on the finite-dimensional rational orbit span.
The first dependence closes the preceding span, so the first \(l\) columns give a basis and some projection \(\rho\) has \(\Delta_a\ne0\).
If a set of projected columns fails to span, take a primitive integral annihilator \(w\).
In the binomial interpolation the \(j\)-th summand has coefficient valuations at least \(j-\sum_{i\ge1}\lfloor j/3^i\rfloor\ge j/2\).
This permits collecting coefficients on the closed disk and gives the degree-\(i\) bound \(i/2\).
At nonnegative integers the sum terminates and equals the required reading.
If all first \(l\) values were divisible by \(3^{v_3(\Delta_a)+1}\), the adjugate would make \(w\) divisible by three.
Hence the last maximal coefficient index is at most \(2v_3(\Delta_a)\).
At a root \(u\) the quotient coefficients \(\sum_{j>i}c_j u^{j-i-1}\) tend to zero and recover the series on multiplication by \(x-u\).
Strict dominance over the tail lowers the last maximum by one, and index zero precludes a root.
This verifies the spanning threshold even for repeated tensor frequencies.

For more hits than that threshold the offsets themselves supply \(l\) independent columns.
The vector \(B^{-t_0}z_a\) is integral and in \(E\).
By the adjugate and injectivity of \(\rho|_E\), the scaled vector \(\Delta' B^{-t_0}z_a\) is an integral combination of those offset columns, where \(\Delta'\ne0\) is their projected determinant.
Applying \(\lambda B^{t_0}\) gives divisibility of \(\Delta'\det W_a\) by the full modulus \(q\).
No cancellation modulo \(q\) or bound on the size of \(B^{-t_0}\) is used.
The fixed matrix norm bounds the nonzero product by \(e^{c_H L}\) for \(L\ge1\) uniformly over the finitely many origins.
Taking \(L=\lfloor\log q/(2c_H)\rfloor\) makes this at most \(\sqrt q<q\) for large \(q\).
Across the progressions there are \(O_H(M/L+1)\) pieces including the last partial pieces, giving (3) after enlarging the constant for bounded \(q\).

For \(q=p^j\), weighting by \(\log p\) gives \(O_H(1/j+\log p/M)\).
The cutoff \(C_H M/\log p\) makes the second sum bounded even for large primes and the first \(O_H(\log(2M))\), also allowing an empty sum.
Summing over \(o(M/\log M)\) prescribed primes gives \(\theta_M=\mathbb E b_N/M=o(1)\).
When positive, at most \(M\sqrt{\theta_M}\) lengths have \(b_N>M\sqrt{\theta_M}\), and when zero every length works.
For a counting endpoint in \([M,2M)\) the entire last interval contributes only \(o(M)\) exceptions, and the earlier dyadic bounds sum to \(o(M)\) by the geometric series.
The envelope \(2M/(\log M)^2\) covers the length-dependent cutoff and has at most that many primes.
The retained set may depend on the input and the prescribed sequence.
The argument gives no common exceptional set for arbitrary choices made after seeing \(N\).

### Information budget and conditioning

For fixed \(m\), \(F_m\) takes at most \(e^{(m-2)b_N}\) values on the removed factors.
Union over these values costs \(o(N)\) in log size on the retained lengths, even if they correlate with every other entry.
For \(S_0\) empty, \(Z\) or \((Z,D_1)\), take \(a_0=2\nu,\nu,\nu-2\sigma\), respectively.
Starting with exponent \(a_0-\tau\) and also enumerating \(D_1\) when needed leaves at least \(\tau/2\) of the original strict margin for large \(N\).
The success bound averages over the actual side information.
In particular it need not hold on a prescribed fiber such as \(Z=0\).

For each \(S_*\) the conditional atoms of the discrete description of mass at least \(e^{-(a_0-\tau)N}\) give at most \(e^{(a_0-\tau)N}\) decoded arrays.
This works for countably many possible descriptions since the selected list is finite.
On a successful decoding the true array is approximated by a listed array whenever the description is in that list.
For exact class recovery use the map \(\iota_N\).
Consequently the total probability of these atoms is at most the failure probability plus the list success probability.
Off these atoms the information is at least \((a_0-\tau)N\).
Averaging, taking the ordered lower limits and sending \(\tau\downarrow0\) gives the required entropy lower bound for \(a_0>0\).
For \(a_0\le0\) nonnegativity suffices.

For \(J_N\) remaining components the index sets cost at most \(J_N(m-2)\log2=o(N)\) for fixed \(m\).
Given the sets, even with arbitrary dependence on the inputs, the number of ordered value strings is at most \(\prod_j |B_j|^{R_j}\).
Factoring conditional probabilities and using the log cardinality bound for each realization of the sets gives
\[
 \mathcal H(\text{description}\mid S_*)\le
 \mathcal H(E\mid S_*)+\mathbb E\sum_j R_j\log |B_j|+o(N).
\]
Together the two bounds give (4).
Any further necessary selection data are charged to \(E\).
For \(R_j\le R\) the weighted term is at most \(R\log g_N\).
With \(\limsup_m\limsup_N\mathcal H(E\mid S_*)/N\le\epsilon\) this gives \(2\sigma R+\epsilon\ge a_0\), including (1).
The bounds remain valid on subsequences of retained lengths for each fixed \(m\) under the corresponding recovery assumption.
They do not require independent components or a product law for the encoder's choices.

### Successive responses

Given \(Z\), translation of \(Y\) by \(tZ\) preserves Haar law.
The new starting lift differs from \(\widetilde Y+t\widetilde Z\) by a single integer vector, so all shifted minimizing integers change by the same vector.
This gives conditional stationarity of \((B'_i,C_i)\).
For \(S_0=(Z,D_1)\) the relation \(B'_1=D_1+C_0\) gives
\[
 h_{r+1,N}\le
 \mathcal H(C_{r+1}\mid Z,B'_1,C_1,\ldots,C_r)=h_{r,N},
\]
including \(r=0\) with empty shifted past.
Dropping \(C_0\) works directly with \(Z\) alone or no side information.
An extension to all couplings of the Haar marginals would fail even for the rate given \(Z\).
For example \(Y=Z\) makes every \(C_i\) determined by \(Z\) although each \(Y+iZ\) is Haar.

In the chain rule for length \(L\), the first \(r\) terms cost at most \(r\log g_N\), and the rest at most \((L-r)h_{r,N}\).
The v5 lower limit at \(m=L+2\) exceeds \((a_0+2\sigma r)/2\) for some fixed \(L>r\) when \(2\sigma r<a_0\).
Subtracting and dividing gives the positive lower bound \((a_0-2\sigma r)/(2(L-r))\) for the liminf in (5) over all lengths.
Only then add \(F_m\), at a cost bounded by \((m-2)b_N=o(N)\) for each fixed \(m\ge r+3\) along the retained lengths.
Stationarity conditional on \(F_m\) is unnecessary.

The removed projections of \(C_r\) are now known.
Expand the remaining product in any fixed order, choosing \(c>0\) strictly below the positive lower bound.
Terms below \(c\log |B_j|/(6\sigma)\) contribute at most \(cN/2\) since the total log order is eventually at most \(3\sigma N\).
The others therefore contribute at least \(cN/2\) and have at least that aggregate log order.
This identifies a collection for each eligible step and order.
It gives no prescribed collection, particular large prime or assertion of positive entropy for every large component.

### Fixed accuracy and exact projections

The cover estimate within [v1](../../claims/Yin_C_G0927_v1.md#weights) holds for every squarefree monic unit polynomial, independently of the small-measure restriction on the nearby weighted estimates.
Using real root blocks and two-dimensional conjugate blocks of radii proportional to \(m^{-3}\max(1,|\beta|)^{-N}\) gives a half-radius ball of mass at least \(c_H m^{-3D}e^{-\sigma N}\).
Disjoint such balls at a maximal separated set give the stated cover since \(m^{-3}<1/4\).
For the first acceptable center in a fixed cover of that size, at most \(R\) labels cost at most \(R(\sigma N+\log K_{H,m})\) beyond \(O_m(1)\) index data.
The same list argument yields \(\sigma R+\epsilon\ge a_0\).
This uses the stated size bound on the cover and a decoder from its labels.
An arbitrary refinement need not meet that size bound.

As a check of the distinction, take the larger root of \(X^2-20X+1\), \(A=\{1\}, b=2, N=4, m=3\).
The discriminant \(396\) is nonsquare and the conjugate moduli stay distinct.
Here \(T=(-1,21,-21,1)\) and \(G=(884)\).
Choose separate lifts with \(u=T\widetilde Y,v=T\widetilde Z\) centered, possible by the unit last entry.
These readings are independent uniform by surjectivity of \(H(S)\).
For \(0<v<1/4\) and \(-1/2<u<1/2-v\), nearest-integer minimization gives \(n_0=n_1=0\) and \(n_2=0,-1\) on the two open intervals cut by \(1/2-2v\).
Both have positive length for fixed such \(Z\).
Even with \(D_1=0\), the two classes differ in every nontrivial primary projection while both \(w_0\) have distance at most \(21/884<1/27\) from zero.
A cover starting at zero gives the same first label.
This finite check concerns the distinction between observations only.

### Simultaneous powers and arithmetic limits

For \(A=\{1,\ldots,k\}\) and \(b=k^3\) we have \(2\sigma=k(k+1)\mu\) and \(\nu=k^3\mu\).
With \(Z,D_1\) supplied, the sufficient condition in (5) becomes \(r+1<k^2/(k+1)=k-1+1/(k+1)\).
At \(r=k-2\), even for \(k=2,r=0\), the numerator is \(\nu-2\sigma(k-1)=k\mu\).
The rate bound still divides this by \(2(L-r)\) with input-dependent \(L\).
At zero extra rate \(R\ge k-2+1/(k+1)\) rounds up to \(k-1\).
An \(o(\nu)\) allowance loses \(o(k)\) after division by \(2\sigma\).

Below \(\log 2\) a positive total logarithmic measure permits selection of an irreducible unit factor of positive measure no larger, by multiplicativity and the bounds on content and endpoints after removing zero roots.
For a degree drop to \(K=\mathbb Q(\xi^n)\), all extensions of a given embedding of \(K\) have the same modulus on \(\xi\).
The relative norm \(\gamma\) remains a unit of strictly smaller degree and satisfies \([K:\mathbb Q(\gamma)]m(\gamma)=m(\xi)\).
Iteration preserves positivity and produces all-power degree preservation in existence scope.
Thus a shrinking family would give such inputs with the prescribed dyadic \(k\to\infty\), since \((2k)^{-4}<\mu\le k^{-4}\).
A construction on a subsequence of every such family with \(R=o(k)\), extra rate \(o(\nu)\) and the stated recovery limits would contradict (1).

For the larger root of \(X^2-3X+1\), the discriminant is five and the two moduli remain distinct at all positive powers.
Here \(k=2^\ell\) can grow independently of the fixed positive \(\mu\).
Squaring roots acts on integral coefficients by coordinatewise squaring plus twice integral polynomials, gaining one digit on each congruence of positive depth.
Thus \(P_{2^j}\equiv P_{k^3}\bmod 2^{j+1}\) for \(0\le j\le\ell\), including the common \(2k\)-torsion at \(j=\ell\).
This example has the dyadic relation and the same rate obstruction while lying outside the shrinking schedule.
It rules out deducing the proposed compression from these properties alone.
The argument supplies no uniform length or translate count, no compression under shrinking measure and no answer to the [full Lehmer question](../../tasks/Yin_T_G0002_v1.md#contract) in [G0001](../../tasks/Yin_T_G0001_v1.md#contract).

### Source completeness and prior evidence

I checked [van der Poorten and Schlickewei, Lemma 1, pp. 217–218](../literature/PS91/Yin_U001.md#ps91-u001) in the journal text.
Dividing by a maximal coefficient gives exactly the last-unit index in that lemma.
The zero count is proved locally.
The nondegenerate recurrence statement on p. 216 does not supply the tensor extension.
I accept [Deninger, arXiv:0905.0604v1, Theorem 2, p. 3](../literature/Den09/Yin_U002.md#finite-section-determinant) with the [total integral normalization](../literature/Den09/Yin_U001.md#mahler-measure).
Theorem 1 alone would exclude the root one.
For the optional v3 saving I checked [Breuillard and Varjú, arXiv:1510.04043v4, Lemma 9(ii)–(iv), p. 8](../literature/BV20/Yin_U001.md#bv20-gaussian-scale-entropy) for independent bounded summands and invertible scales ordered by covariance, converting bits to nats.
The gain from adding an independent summand is the mean relative entropy of the conditional translates against their mixture.
Convolution with further independent noise decreases this quantity by convexity of \(x\log x\) applied to the averaged likelihood ratio.
This gives the needed comparisons without the [truncation and majorant issues](../literature/BV20/Yin_U001.md#bv20-u001-findings).
These checks concern the stated source interfaces only.
I did not re-audit the full external proofs.

After inspecting the premises I compared [R1506](Yin_R_G1506_v1.md#finding), [R1507](Yin_R_G1507_v1.md#finding), [R1518](Yin_R_G1518_v1.md#finding) and [R1519](Yin_R_G1519_v1.md#finding) on the recurrence, covering, product, Fourier and lifting arguments.
I used their attribution checks for the earlier elementary and finite-product methods, including the unused factor one in the product expansion.
I also compared [R1475](Yin_R_G1475_v1.md#finding) on interpolation, [R1126](Yin_R_G1126_v1.md#finding) and [the coefficient review](Yin_R_G0562_v1967.md#finding) on powering, and the self-reviews of [C0209](Yin_R_G0502_v1.md#orbit-gram-current-finding) and [C0231](Yin_R_G0515_v1.md#current-arithmetic-norm-finding).
The checks above concern the actual linked mathematical sections even where earlier reviews used different file bytes.
The strategy and A455 analogy are provenance only.
I found no missing substantive attribution or unresolved premise at this scope.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [v6 statement](../../claims/Yin_C_G0927_v6.md#statement) | All inputs, fixed decompositions, three information regimes, (1), successive lower bounds and prime removal. |
| [Finding](#finding) | [Integral presentation](../../claims/Yin_C_G0927_v6.md#presentation) | Both integer kernels, quotient map (2), surjectivity, order, asymptotic rate and number of factors. |
| [Finding](#finding) | [Determinant congruences](../../claims/Yin_C_G0927_v6.md#congruences) | Tensor update, span within each progression, interpolation, offset determinants and (3) for all moduli. |
| [Finding](#finding) | [Free primary responses](../../claims/Yin_C_G0927_v6.md#large-primes) | Full valuations, dyadic exceptions, cutoff, entropy and uniform list loss for fixed translate count. |
| [Finding](#finding) | [Observation budget](../../claims/Yin_C_G0927_v6.md#budget) | Adaptive sets and values, extra information, (4), exact and approximate recovery, (1) and subsequences. |
| [Finding](#finding) | [Successive information](../../claims/Yin_C_G0927_v6.md#innovation) | Stationarity, all three cases of (5), extra conditioning and the aggregate conditional entropy constants. |
| [Finding](#finding) | [Fixed cover](../../claims/Yin_C_G0927_v6.md#coarse) | Center count, costs and observation restrictions at the stated accuracy. |
| [Finding](#finding) | [Power consequences](../../claims/Yin_C_G0927_v6.md#limits) | Both rate allowances, endpoint margin, conditional contradiction and fixed quadratic control. |
| [Finding](#finding) | [v5 model and rates](../../claims/Yin_C_G0927_v5.md#statement) | Common measurable optimizer, separate lifts, (1)–(2), accuracy, lists and order of limits. |
| [Finding](#finding) | [v5 observations](../../claims/Yin_C_G0927_v5.md#gram) | Integer and circle minimizers, lift changes, injection and the exact response map. |
| [Finding](#finding) | [v5 block coefficients](../../claims/Yin_C_G0927_v5.md#bias) | Fixed-input saving, optional small-measure constant, block loss, harmonics and spanning. |
| [Finding](#finding) | [v5 phase lists](../../claims/Yin_C_G0927_v5.md#recovery) | Unconditional pair law, two averages, accumulated error, grid spacing and list size. |
| [Finding](#finding) | [v5 common multiple](../../claims/Yin_C_G0927_v5.md#blocks) | Integral reconstruction, discarded positions and joint and conditional Haar laws. |
| [Finding](#finding) | [v5 word estimates](../../claims/Yin_C_G0927_v5.md#volume) | Real recurrence volume, list count, failure fractions and uniformity for approximate arrays. |
| [Finding](#finding) | [v5 first step](../../claims/Yin_C_G0927_v5.md#entropy) | Conditional atoms, reversible recursion and the first-step loss in entropy and list size. |
| [Finding](#finding) | [C0209 A and B](../../claims/Yin_C_G0209_v1.md#statement) | Gram equality and asymptotic exponential rate for fixed H only. |
| [Finding](#finding) | [C0209 proof](../../claims/Yin_C_G0209_v1.md#argument) | Monic integral division, shift basis, autocorrelations and Toeplitz determinant. |
| [Finding](#finding) | [C0209 limit](../../claims/Yin_C_G0209_v1.md#fixed-input-limiting-consequence) | Normalization from section length to window length. |
| [Finding](#finding) | [C0924 interpolation](../../claims/Yin_C_G0924_v1.md#congruences) | Local division and the short-interval method used for the determinant extension. |
| [Finding](#finding) | [v1 reduction](../../claims/Yin_C_G0927_v1.md#statement) | Unit selection and descent to all-power degree preservation. |
| [Finding](#finding) | [v1 tori](../../claims/Yin_C_G0927_v1.md#torus) | Free coordinates, recurrence extension, characters and constant shifts. |
| [Finding](#finding) | [v1 cover](../../claims/Yin_C_G0927_v1.md#weights) | Observation ball volume and packing for arbitrary squarefree unit polynomials. |
| [Finding](#finding) | [v1 dissociation](../../claims/Yin_C_G0927_v1.md#density) | Finite density for the optional v3 saving, including the scale comparison and dilation. |
| [Finding](#finding) | [v2 schedule](../../claims/Yin_C_G0927_v2.md#statement) | Dyadic choice in the small-measure regime. |
| [Finding](#finding) | [v2 distortion](../../claims/Yin_C_G0927_v2.md#distortion) | Superadditivity and squared-distance coefficients only. |
| [Finding](#finding) | [v2 minimization](../../claims/Yin_C_G0927_v2.md#lifting) | Least squares and surjectivity on the coprime recurrence torus. |
| [Finding](#finding) | [v2 spanning](../../claims/Yin_C_G0927_v2.md#span) | Homogeneous annihilators for the v5 product and the local interpolation calculation for v6. |
| [Finding](#finding) | [v3 hypotheses](../../claims/Yin_C_G0927_v3.md#statement) | Small-measure range for (A) only. |
| [Finding](#finding) | [v3 saving](../../claims/Yin_C_G0927_v3.md#correction) | Product constants, balanced multiplicities and common shift. |
| [Finding](#finding) | [v4 inputs](../../claims/Yin_C_G0927_v4.md#statement) | General degree-preserving unit, powers and cost. |
| [Finding](#finding) | [v4 roots](../../claims/Yin_C_G0927_v4.md#orders) | Separation after all positive powers. |
| [Finding](#finding) | [v4 integer classes](../../claims/Yin_C_G0927_v4.md#gram) | Correspondence of minimizers and the triangular integrality test. |
| [Finding](#finding) | [v4 common torsion](../../claims/Yin_C_G0927_v4.md#dyadic) | Power congruences at the fixed quadratic input for growing dyadic k. |
| [Finding](#finding) | [v4 quadratic](../../claims/Yin_C_G0927_v4.md#quadratic) | Unit, distinct powered moduli and fixed positive measure. |
| [Finding](#finding) | [C0231 norm descent](../../claims/Yin_C_G0231_v1.md#all-positive-power-existence-descent) | Degree decrease, unit preservation and exact total measure under the norm. |
| [Finding](#finding) | [C0911 powering](../../claims/Yin_C_G0911_v1.md#digits) | Equation (3) for powers of two. |
| [Finding](#finding) | [C0904 coefficients](../../claims/Yin_C_G0904_v244.md#digits) | One-digit gain under squaring. |
| [Finding](#finding) | [PS91](../literature/PS91/Yin_U001.md#ps91-u001) | Lemma 1 and the normalization of the locally proved zero bound. |
| [Finding](#finding) | [Den09 measure](../literature/Den09/Yin_U001.md#mahler-measure) | One-variable total logarithmic measure including circle zeros. |
| [Finding](#finding) | [Den09 limit](../literature/Den09/Yin_U002.md#finite-section-determinant) | Theorem 2 for the nonnegative autocorrelation symbol. |
| [Finding](#finding) | [BV20 scales](../literature/BV20/Yin_U001.md#bv20-gaussian-scale-entropy) | Lemma 9(ii)–(iv) at the nonsingular Gaussian scales used in the optional saving. |
| [Finding](#finding) | [BV20 qualifications](../literature/BV20/Yin_U001.md#bv20-u001-findings) | Scope of F1 and F2 for that comparison. |
| [Finding](#finding) | [Common contract](../../tasks/Yin_T_G0002_v1.md#contract) | Measure convention and comparison with the unrestricted question only. |
