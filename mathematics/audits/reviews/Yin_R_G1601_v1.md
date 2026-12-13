---
author: Yin
---

# Independent review of the rotated difference and the exclusion of neutral conjugates

<a id="finding"></a>
## Whole-proof finding

**I recommend acceptance of [C0917 v72](../../claims/Yin_C_G0917_v72.md#statement) for parts 1–3, (2)–(6) and both divergence implications under their stated hypotheses.**
I found no mathematical gap or outstanding independent dependency condition at this scope.
Part 1 permits every \(W>M_0\).
The conclusion at \(M_0\) in part 2 uses the failure of arc domination for the prescribed limit, and (2) charges only logs strictly above the transition.

At 2026-12-13T01:42 UTC I reached this finding for Yin, the human record author, as a separate Codex reviewer outside proof development and repair.
I received the fixed candidate, review instructions and applicable rules without proposer discussion or defense.
I read the proof and its mathematical inputs and formed my findings on the proof and dependency premises before consulting the corresponding project reviews.
My target is the complete 18,840-byte working text, lines 1–256, SHA-256 `954F13A4E0A4E8334C29D40AFCACA176C023F560489331921C381F6076F07E77`.
This finding makes no Claim or Task decision.

### Status of the single-denominator input

The [v71 proof](../../claims/Yin_C_G0917_v71.md#statement) initially had no assessment.
I checked the subsequent [R1600 finding](Yin_R_G1600_v1.md#finding), its independent relationship and bindings, and the [selected v71 decision](../../claims/Yin_C_G0917_v71.md#decision-one-denominator-all-faces) dated 2026-12-13T01:41 UTC recording proved status.
The first 18,572 bytes of the assessed file, lines 1–291, reproduce the SHA-256 `9956E6523E557524A8D27CB3D107B9D1273BD6FACDB33702166BC2FD59178CDD` of the input I checked and of R1600.
Its proof, including the sequential local count, is unchanged.
The [v70 decision](../../claims/Yin_C_G0917_v70.md#decision-signed-principal-part-presentation) selects [R1599](Yin_R_G1599_v1.md#finding).
I recovered R1599's original digest from lines 1–234 after undoing only the added Newton citation in memory.
The earlier condition in [R1598](Yin_R_G1598_v1.md#finding) concerning [v68](../../claims/Yin_C_G0917_v68.md#decision-successive-analytic-division) has independent coverage in [R1597](Yin_R_G1597_v1.md#finding) and a proved decision.
The [v69 residual](../../claims/Yin_C_G0917_v69.md#residual) is used before its splitting assumption would be needed.
A weaker input giving only separate denominators, or only averaged unsigned counts, would leave the argument below unsupported.

### From the two corrections to one pair

Fix the subsequence defining \(\Xi\) before any further extraction.
The input unit has a conjugate of modulus greater than one by [Kronecker's characterization](../literature/Smy08/Yin_U001.md#smy08-u001) and the unit norm.
At power \(2a\) the largest modulus exceeds the one at \(a\), and opposite bases at \(2a\) would collide at \(4a\).
Cyclotomic corrections cannot remove this divisor.
Thus \(X-Y\) in [v51](../../claims/Yin_C_G0917_v51.md#statement) is nonzero for every choice, its measure is nonnegative, and taking both products equal to one gives finite cost.
Choose corrections with \(m(X-Y)<\mathcal D_a(P)+1\), giving \(m(X-Y)\le C_0a\) uniformly.
We have \(m(X)+m(Y)=6a\mu\), and the sum of all exterior \(u_\beta\) is \(2a\mu\le M_0/3\), also bounding the mass of each \(\Xi_i\).

By the [dyadic root calculation](../../claims/Yin_C_G0917_v22.md#power), \(F_a/F_{2a}=G_a^a\) with integral constant-one germ, so the required root is \((A/B)G_a(-z)/G_a(z)\).
Its integral Euler expansion has infinitely many occupied indices since a finite one gives only torsion divisors.
At \(N=n_{k_0+1}\) the [rank estimate](../../claims/Yin_C_G0917_v29.md#bounds) with \(\Lambda=e^{M_0}\) forces at least one depth \(v_l\) with \(Nv_l\ge(\log a)/10\).
Hence \(D\ge1/(10M_0)>1\), \(N\to\infty\), \(K(0)\ne0\), \(m_i/D_i\sim\sqrt{\log a_i}\) and \(m_i/N_i\sim1/\sqrt{\log a_i}\).
For each fixed \(T>k_0\), eventually \(n_T\le2N\) and the qualifying list there has at most \(20M_0D\) entries.
The bounded prefix in v29 (A) gives \(n_T-N=O_T(D)\).
After fixing the numerator bound \(H\) at cutoff \(1/2\), take an integer \(T>k_0+2(1+H)e^{26H}\).
For a sufficiently large fixed \(C\ge1\), the interval \(0\le j<CD\) then contains at least \(T-k_0\) occupied translated orders, giving the strict v71 (1).
The rank never has to grow with \(i\).

For [v51 (2)](../../claims/Yin_C_G0917_v51.md#witness), the fixed rank meets [v28 (2)](../../claims/Yin_C_G0917_v28.md#statement) eventually.
The bounded earlier exponent mass and reflection through \(2N\) permit subtraction of the columns below \(N\).
No higher harmonic from an index at least \(N\) enters below \(N+m_i\).
At every fixed cutoff \(0<\alpha_0<1\) the omitted cost is at most \(2M_0a^{\alpha_0(1+m_i/N)-1}=o(1)\).
The multiplier \(n/N\) therefore gives exactly \(1+\partial/N\) after shifting.
The analytic interpolation has bounded boundary integral and the logarithmic derivatives cost at most \(|S|/(aN)\) for the retained list \(S\).
Conjugation symmetry gives real Taylor coefficients.
The positive centers \(Z_\beta,-W_\beta\) and negative centers \(-Z_\beta,W_\beta\) have depths \(u_\beta,u_\beta/2\) in each list.
The polar term per occurrence is
\[
 -\frac{\epsilon_l z^{-N}}{aN}\frac{z}{z-z_l},
\]
since the remaining logarithmic derivative of the Blaschke factor is regular.
The product clears every occurrence, even before cancellation, and has modulus at least \(e^{-M_0}\) at zero.
At cutoff \(1/2\) it has at most \(2M_0D\) factors and the total retained depth is at most \(M_0\).
These verify the signed input with \(b_i=a_i\), including the original Hardy bound.
No tightness or powering of the entire negative list enters.

### What the extraction supplies

I checked the following steps against v71 and use R1600 for its independent proof coverage.
The same bounded-length pair in [v70 (3)](../../claims/Yin_C_G0917_v70.md#statement) works at every fixed multiple of \(D_i\).
Capping at \(m_i\), then at the first discarded exponent of divergent ratio to \(D_i\), leaves \(h_i/D_i\to\infty\).
The constant terms survive.
Stabilizing all integral comparisons gives the ordered lattice, and cancellation of the normalized common factor is valid in the formal series ring over the rationals because its specialized constant is nonzero.
The reduced supports eventually retain their order.
Their degrees are \(O(D_i)\).

For the reduced pair the [bounded-relation theorem](../../claims/Yin_C_G0345_v236.md#source) applies to the fixed geometric common locus of codimension at least two by [v36](../../claims/Yin_C_G0917_v36.md#coprime).
In ranks below two that locus is empty.
Every fixed nonzero relation is eventually avoided, so the specialized denominator with cyclotomics removed gives a nonzero integer resultant with the numerator.
Its log modulus plus the sum of the negative log parts of numerator evaluations is \(O(D_i)\) by the degree and fixed length bounds.
If a prime divided the initial scalar \(q_0\), primitivity at this prime follows from integral agreement past the numerator degree and reduction of the pair.
The product of the small root norms is \(|q_0|_p\), since the Gauss norm is one and removed factors have unit constant.
The congruence at those roots and the leading coefficient cancellation at large roots bound the resultant norm by \(|q_0|_p^{h_i}\), contradicting the archimedean bound.
Thus \(q_0=\pm1\).

The original Blaschke degree bound gives [v37 (3)](../../claims/Yin_C_G0917_v37.md#blaschke) for the full quotient.
A constant denominator would give numerator length at most \(2(1+H)e^{26H}\) by [v40](../../claims/Yin_C_G0917_v40.md#length), contradicting the occupied orders.
Hence \(Q'\) has at least two terms.
The unconditional positivity in [v58](../../claims/Yin_C_G0917_v58.md#units) applies already here.
The successive kernels are direct summands, with smaller rank after every nonzero map and \(R_{i,j+1}/R_{i,j}\to0\) even if \(\lambda_0=0\) repeats the original group once.
At each stage \(U_j(0)=m(Q^{(j)})\) and \(U_j(+\infty)=m(Q^{(j+1)})\) by the uniform logarithmic square estimate and convergence to the terms of weight zero.
Thus \(\int_{(0,\infty)} v\,d\omega_j=m(Q^{(j)})-m(Q^{(j+1)})\) by the cutoff argument of v37.
These moments telescope to \(m(Q')\) since the final face is the unit scalar.
Compact depth tests below \(v\) use disjoint original depth ranges before exhaustion, giving \(m(Q')\le M_0\) and the same bound on each face.
The initial scalar and [v36 (3)](../../claims/Yin_C_G0917_v36.md#reciprocity) therefore give reciprocity up to sign on every face.

For part 1 use [v58 (1)](../../claims/Yin_C_G0917_v58.md#statement) with its bound equal to \(M_0<(\log 2)/8<\log\theta_{\rm pl}\), where \(\theta_{\rm pl}>5/4\) solves \(x^3-x-1=0\).
The specialization vectors escape every fixed nonzero relation, including in rank one.
The [fixed algebraic set containing the torus zeros](../../claims/Yin_C_G0917_v58.md#torus) has codimension at least two, so the same bounded-relation test excludes nontorsion circle roots eventually.
The measures converge to \(m(Q')>0\).
After cyclotomic removal the nonempty product of monic reciprocal irreducibles with unit constant has total measure strictly below the requested \(W>M_0\) eventually.
Each factor has positive measure and no circle roots, so any root suffices.
Convergence alone gives no strict bound at \(W=M_0\).

### Signed local counts and the simultaneous inequality

At scale \(D_i\), changing to a fixed cutoff between the largest real part of a compact rectangle in \(0<\Re s<1\) and one excludes every pole there.
The same \(K_i,N_i,m_i\) and \(h_i\le m_i\) still give [v37 (1)](../../claims/Yin_C_G0917_v37.md#statement) by applying the diagonal Taylor multiplier to the agreement.
The estimates may depend on the rectangle.
Part 1 of v37 and countable exhaustion give \(\omega_0((0,1))=0\).
If \(\lambda_0=0\), the nonidentically zero restrictions are constant.

The original-scale inequality of v71 counts **both signs**.
For compact tests strictly above one, v37 instead gives expected compact supremum of the cleared residual tending to zero, from \(O(e^{-v h_i/D_i}+D_i/N_i)\) and disk averaging.
Discard an \(o(1)\) set to get uniform convergence there and require the clearing value at \(s=1\) to have modulus at least \(\delta\).
On convergent phases satisfying full-pair coprimality, extract a nonzero limiting clearing function.
On small circles avoiding its zeros and those of the limiting denominator, the original meromorphic functions converge uniformly to the limiting quotient.
A denominator zero of order \(k\) is a pole of that order.
For a disk centered there, choose \(v_->1\) and \(v_+-1<2(v_--1)\).
In [v51 (9)](../../claims/Yin_C_G0917_v51.md#multiplicity), the two minus signs from the polar term and \(z_i'=-z_i/D_i\) give \(+z_i^{-N_i}/(a_i t_i)\) times the signed logarithmic derivative, with \(t_i=\log a_i\).
The clearing zeros bound the total number of lifts.
Power-sum differences are \(O(t_i a_i^{1-v_-})\), so the degrees agree by integrality and Newton's identities give coefficient errors of the same order.
The linearization costs \(O(t_i a_i^{1+v_+-2v_-})=o(1)\).
If the common degree is \(e\), the adjoint polynomial test \(g_i+g_i'/t_i=C_i^- f\) annihilates the primitive under contour integration because the polynomial on the negative lifts clears its poles.
All polynomial moments of the limiting quotient times \((s-s_0)^e\) vanish on that circle.
Thus \(e\ge k\).
This margin gives no such count at depth one.

At \(j>0\) the [v71 local comparison](../../claims/Yin_C_G0917_v71.md#local) applies because \(1\le R_i=o(D_i)\), \(h_i/R_i\to\infty\) and \(\log a_i/(N_i/R_i)\to0\).
A bounded final scale is allowed.
The expected negative log loss over the lifted interior roots in the rectangle is \(O(D_i/R_i)\) by the resultant and periodization.
The threshold \(\sqrt{h_iD_i}/R_i=o(h_i/R_i)\) therefore costs \(O(\sqrt{D_i/h_i})\) in probability.
With the normalized clearing function bounded below at \(s=1\), extract its nonzero limit.
Terms lost at earlier stages tend to zero uniformly on compact subsets of the right half-plane.
For a zero of order \(k\), fewer than \(k\) negative lifts would give a monic polynomial \(C_i^-\) of degree \(e<k\) on a further extraction.
In the [local quotient](../../claims/Yin_C_G0917_v71.md#determinant) by the monic degree \(k\) polynomial on the specialized zeros, replacing \(s^e\) by \(C_i^-\) has determinant one.
The contour tests make that image column \(O(e^{-c h_i/R_i})\) with all others bounded.
The determinant multiplies numerator values with all repetitions, up to bounded invertible factors, contradicting their product lower bound \(\exp(-\sqrt{h_iD_i}/R_i)\).
This is a count on retained sequences before matching, without assuming separation, simple specialized roots or coprimality of the two faces.

For either comparison the Jensen loss is \(O(1/\log(1/\delta))\).
For a rectangle of minimum real part \(v_->\rho_j\) every lifted depth \(v_l\) has \(N_iv_l/\log a_i\ge v_- D_i/R_i\ge1+\epsilon\) eventually for some fixed \(0<\epsilon\le1\).
Choose aperture at least \(\max(1,\sup|\Im s|/(2\pi v_-))\).
The angles \(x,x+1/2,2x\) are simultaneously good outside probability \(O(1/A)\).
For \(-Z_\beta\) use the half-turn, and for \(W_\beta\) squaring doubles the depth and at most doubles the circular distance.
Thus the underlying upper labels belong to the deterministic starting set \(I_i\).
In [v51's matching](../../claims/Yin_C_G0917_v51.md#matching) the increasing bounds \(A(3/2)^k\) have summable reciprocal, and their products with the radii \(a^{-2\delta_*}4^{-k}\) are summable with sum \(O_A(a^{-2\delta_*})\).
The contour loss divided by \(Nu\) is controlled by a constant times \(A(3/4)^k(\delta_*+(1+k)/\log a)\) besides the vanishing radius error.
Fixing \(\delta_*>0\) small after the aperture, \(\epsilon,A\) makes the integer imbalance zero uniformly.
The same bijection for all paths in each component yields injectivity at each fixed stopping step.
The depths increase until termination, and the endpoint lies in \(E_i^*\) eventually for this fixed exponent.
Its depth is \(2^k u_{\rm start}(1+O_A(a^{-2\delta_*}))\) uniformly in \(k\).
Injectivity across different stopping steps is unnecessary.

At a limiting character satisfying the required almost-sure conditions, for any \(0\le u<X_f(\chi)\) disjoint disks about contributing zeros retain a sum of orders times minimum weights greater than \(u\).
Failure of an eventual neighborhood for \(Y_{i,f}^I>u\) would give a converging sequence of retained phases contradicting the preceding counts on further extraction.
The phase laws converge to Haar probability on the character torus of each subgroup by eventual nonvanishing of every fixed nonzero frequency.
Apply the open-set lower bound to increasing unions by starting index, subtract the exceptional probabilities, then let \(\delta\downarrow0\).
Integration up to \(L\) and Fatou give the claimed truncated inequality with loss \(O(L/A)\).
There is no bound required on the discarded counts.

All periods of each lift integrate to \(1/(2\pi R_i)\) against the imaginary weight.
Thus \(2\pi\mathbb E Y_{i,f}^I=R_i^{-1}\sum_{I_i} g(R_i u_\beta)\), with \(g(v)=\phi(v)+\phi(v/2)\).
For each fixed \(k\) there are \(O_\phi(2^{-k}R_i)\) possible contributing endpoints by their total depth.
Uniform continuity on the enlarged support makes the relative error negligible after division by \(R_i\).
The same count bounds the whole tail by a summable geometric series.
The fixed integrand \(g(2^{-k}v)/v\) vanishes near both endpoints of \([0,\infty]\), so weak convergence sees only \(\eta_j^\circ\).
Send \(A\to\infty\) at fixed \(L\), then \(L\to\infty\).
The zero-count identity \(\int\phi\,d\omega_j=2\pi\int X_f\,d\chi\) cancels the periodization constant.
Writing \(T_b(v)=bv\) and \(d\sigma_j(v)=v^{-1}d\eta_j^\circ(v)\), the resulting comparison is
\[
 {\bf1}_{(\rho_j,\infty)}\,\omega_j
 \le\sum_{k\ge0}\big((T_{2^{-k}})_*\sigma_j+(T_{2^{-k-1}})_*\sigma_j\big).
\]
The dilated measures have summable first moments, hence their sum is locally finite at positive depths.
Weighting by depth and applying \(\pi\) gives the coefficient \(\sum_{k\ge0}(2^{-k}+2^{-k-1})=3\).

Since the chain is finite, take all limits \(r_j=\lim_i\pi(R_{i,j})\) and \(\eta_j=\lim_i\eta_{i,j}\) on the same further subsequence giving the prescribed \(\Xi\).
For a nonnegative continuous circle test \(F\) and cutoffs \(0\le c_j\le1\) compactly supported in positive depths, the prelimit sum after translation by \(-\pi(R_{i,j})\) is
\[
  \sum_{\beta\in E_i^*}u_\beta F(\pi(u_\beta))
                     \sum_{j<J}c_j(R_{i,j}u_\beta)
       \le \int F\,d\Xi_i .
\]
Indeed the original intervals \([a_j/R_{i,j},b_j/R_{i,j}]\) for fixed \(0<a_j<b_j<\infty\) enclosing the supports after rescaling are eventually disjoint.
The translated tests converge uniformly with the cutoffs in place.
Pass to the limits before increasing the cutoffs to one.
This proves the simultaneous bound (6) even if some limits charge zero or infinity.
It never projects either endpoint.

### First positive width of a full factor

Normalize all absolute irreducible factors of the full \(Q'\) to least exponent zero and initial coefficient one.
For any such \(H\), its greatest exponent \(\gamma_H>0\) must leave the chain since \(\Gamma_J=0\).
Each map is nondecreasing on its group by eventual order preservation.
At stages where \(\gamma_H\) has weight zero every intervening exponent does too, so \(H\) remains whole until the first \(j\) with \(w=\lambda_j(\gamma_H)>0\).
Taking the zero-weight terms multiplies the corresponding faces, as every weight is nonnegative and their product is nonzero.
Thus \(H\) divides \(Q^{(j)}\) there with at least its original multiplicity.
Nonunits in the smaller Laurent ring remain nonunits in the larger one since units are scalar monomials.
A late specialization preserves the finite union of the ordered supports of \(Q'\) and its normalized factors.
Reversing gives monic factors of a monic integral polynomial after adjusting the overall sign.
All their coefficients are algebraic integers.
Galois permutes the normalized factors by uniqueness, preserving support and therefore the same stage and width for every conjugate.

Extend \(\lambda_j\) to \(\Gamma\) using the direct summands.
The [coprimality lemma](../../claims/Yin_C_G0917_v36.md#coprime) allows any such real additive map, even without monotonicity on the full group.
For almost every full character the restrictions have no common zero anywhere.
Haar translation and Fubini give finite integral of the absolute quotient on every bounded imaginary interval simultaneously by taking integer endpoints.
An imaginary-axis zero would be a pole of order at least one, contradicting local integrability.
A zero of the restriction of \(H\) would persist in the product for every extending character.
Restriction pushes Haar probability onto subgroup Haar probability, so this excludes axis zeros almost surely for each surviving full factor, including every conjugate.
This reasoning gives no integrability assertion for a quotient of faces.

On bounded real intervals the separating-coordinate argument of [v37](../../claims/Yin_C_G0917_v37.md#means) still has a coefficient of fixed modulus one and uniformly bounded other coefficients.
The uniform square bound on the logarithm justifies averaging the Laplacian through zero as in [v51](../../claims/Yin_C_G0917_v51.md#moments).
The normalization is \(2\pi\) per simple zero with \(\int\psi=1\) and \(\int\psi''=0\).
Compact majorants and monotone approximation give the Borel measure identity.
Inversion of the reciprocal face changes the mean by a linear term under \(v\mapsto-v\), so \(U_j''\) is symmetric.
Factor contributions are nonnegative by the same zero-count identity.

The two extreme weight sums of \(H\) are nonzero almost surely.
A zero-free restriction would have an entire logarithm with real part bounded above by \(C+w|s|\), forcing an affine logarithm by the circle Fourier estimates of [v36](../../claims/Yin_C_G0917_v36.md#reflection).
The slopes at the two real ends disagree.
The weighted derivative has the same greatest exponent but larger least exponent, so it is nonzero and coprime to \(H\) by irreducibility and additivity of exponent spans.
Consequently almost surely zeros exist and all are simple.
A varying real part on a simple branch would give a phase box where its sign is fixed and one partial derivative has absolute value bounded above and away from zero.
As in [v56](../../claims/Yin_C_G0917_v56.md#variation), choose the imaginary weight positive on the disk.
Change of variables in this coordinate on a common subinterval and integration in the others give domination of length, using symmetry for negative real parts.
Since \(\omega_j((0,\rho_j))=0\), a smaller interval lies strictly above \(\rho_j\).
There \(v\) is bounded below and \(\pi\) can be made injective with bounded derivative.
Even the single summand in (6) would then force arc domination by \(\Xi\).

Every such branch therefore has constant real part \(c\), nonzero by the open box and the full-factor exclusion.
Reflection across this line gives common restriction zeros on a positive-measure set.
By [v52](../../claims/Yin_C_G0917_v52.md#reflection) the reflected irreducible equals \(d X^{-\gamma_H}H\) with \(d=\bar b e^{-2cw}\) and \(db=1\).
Thus \(c=\log|b|/w\) for every branch.
The mean for this factor has second derivative supported at \(c\) and extreme slopes \(-w,0\), by the two extreme coefficient lower bounds and the finite sum upper bounds.
Its contribution is exactly \(w\delta_c\), without a further \(2\pi\).
The same reasoning for each conjugate gives no neutral conjugates of \(b\).

The nonzero integral norm forces at least one exterior conjugate.
One full factor occurrence for each distinct last coefficient \(x\) gives \(0<m(b)=\sum_x\log^+|x|\le m(Q')\le M_0\) by [v36 (1)](../../claims/Yin_C_G0917_v36.md#means), with nonnegative remaining measures.
The absolute norm is an integer in \([1,e^{M_0}]\subset[1,2)\), so \(b\) is a unit and [Smyth's theorem](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) gives reciprocity.
Every positive log \(u_x\) contributes at \(u_x/w\ge\rho_j\).
If all equal \(t=w\rho_j\), they occupy one rational class, impossible by [C0345 v916 (3)](../../claims/Yin_C_G0345_v916.md#statement) since \(1/\sqrt{128}>(\log 2)/8\).
For \(u_x>t\), weighting gives \(w(u_x/w)=u_x\) at \(\pi(u_x)-\pi(w)-r_j\) in (6).
Translation by \(r_j+\pi(w)\) gives exactly (2), counting all distinct conjugates even at coincident projections.

### Arithmetic thresholds, masses and divergence

For the strict constant in v916 I checked the application before torsion compression.
Write \(d=\deg b\) before compression and consider a class of \(\ell\) exterior conjugates.
Clear denominators to write \(u_x=h w_x\) with positive integers \(w_x\).
Pair \(x\) with \(\bar x\), giving powers of the nontorsion algebraic unit \(\exp(2h)\), with both lists injective even for real roots.
The [quadratic bound](../../claims/Yin_C_G0855_v2.md#raw-p-two-norm-descent) is \(D\sum v^2\ge1/10\) for the generator at its own degree \(D\) and again at degree \(d\) for the input.
Writing \(S=\sum w_x,\ H_1=\sum w_x^{-1},\ W_1=\max w_x,\ \mu=m(b)\), the two generator estimates give \(D\ge\sqrt{d S W_1}/(\sqrt{80}\mu)\).
The house of each product determines its exponent \(w_x\), and at most \(w_x\) conjugates of the generator give that product.
The reciprocal weights thus bound the matrix entries above by one and the row sum \(D H_1/d\) below by \(\ell^{3/2}/(\sqrt{80d}\mu)\).
The [row estimate](../../claims/Yin_C_G0345_v916.md#rows) yields \(1/10\le2z^2(2+\sqrt{80}z)\) with \(z=\mu\sqrt{d/\ell}\).
At \(z=1/8\) the right side is \((2+\sqrt5/2)/32<1/10\), giving \(\ell<64d\mu^2\).
Exactly half the roots are exterior.

Each charged log belongs to \(a_r2^{\mathbb Z}A_*\) by (2).
Changing representatives multiplies individual generators by integral powers of two.
A common scale cancels from ratios, and multiplication by that scale gives a linear isomorphism over \(\overline{\mathbb Q}\) onto the scaled span even for a transcendental scale.
Baker applies to the actual logs since \(|x|=\sqrt{x\bar x}\) is positive algebraic.
Algebraically proportional positive logs are therefore rationally proportional, and every rationally independent list of these logs remains linearly independent over \(\overline{\mathbb Q}\).
The possible extra value \(t\) costs at most one class and one dimension.
The preceding strict bound on class size gives \(M_0\ge\mu>1/\sqrt{128(s+1)}\), including the vacuous no-atom case already excluded by (2).

The [torsion classes](../../claims/Yin_C_G0345_v61.md#fibers) have common size \(f\) and equal moduli within each class.
A common power killing the torsion quotients shows that two different class products cannot have torsion quotient.
The products form a single reciprocal orbit without neutral roots, of degree \(2n\), with exterior logs \(u_i\) equal to \(f\) times the respective original logs and \(\sum_i u_i=\mu\).
Bounded-degree coefficient finiteness forces \(2n\to\infty\) uniformly as \(M_0\downarrow0\).
The [multiplicative labels](../../claims/Yin_C_G0345_v264.md#labels) are inverse pairs with exactly one exterior representative each.
Taking the fixed measure bound one, [v270](../../claims/Yin_C_G0345_v270.md#rank) permits one omission in each of \(O((\log(6n))^{212})\) blocks.
Group the exterior roots into real singletons and nonreal conjugate pairs, leaving at least \(n/2\) groups before discarding those hit by omissions.
Twice a log comes from the square of a real root or the product of a conjugate pair.
A rational relation among the surviving logs would give a multiplicative relation on disjoint groups of independent roots.
This proves the stated lower rank, while Baker bounds it above by \(1+\dim_{\overline{\mathbb Q}}\operatorname{span}_{\overline{\mathbb Q}}A_*\) for finite dimension.

For \(y=\log(2n)>e\), [Voutier's theorem](../literature/Vou96/Yin_U001.md#height) gives \(M_0\ge\mu>\tfrac14(\log y/y)^3\).
Thus \(y>A\log y>A\) for \(A=(4M_0)^{-1/3}\), and
\[
 y>A\log A=\frac{M_0^{-1/3}}{3\sqrt[3]{4}}
                         \big(\log(1/M_0)-\log4\big).
\]
The block loss is \(o(n)\).
Both \(n\) and the finite dimension are consequently bounded below by a fixed positive multiple of \(e^y\) for small enough \(M_0\).
This gives both strict bounds for every fixed \(\theta\) in the stated open range, with infinite dimension immediate for (4).

Every block has more than four labels eventually at this fixed measure bound.
Omitting an unused label in each block makes any chosen set of at most four exterior roots independent.
The same square or pair products exclude a rational ratio between logs of distinct groups.
Each rational class thus has at most two compressed indices.
At most two can be at \(ft\), none there if \(t=0\).
All \(f\) original logs in any charged class are counted in (2), so their sum \(u_i\) is at most three times the corresponding atom mass.
Coincident locations require ratios in \(2^{\mathbb Z}\) because the same \(f\) occurs throughout.
Thus at most two indices use an atom.
For \(n>2\) discard two indices including any at the transition.
Bounding each discarded log by \(M_0\) and sorting the others gives
\[
 \prod_{i=1}^n u_i\le M_0^2 3^{n-2}
                       \prod_{j=1}^{n-2}B_{\lceil j/2\rceil}.
\]
This uses neither tightness nor the binomial classification in v57.

For \(d=2n\), pair each exterior \(x_i\) with \(1/\bar x_i\).
These exhaust the roots, and the Vandermonde has modulus at least one by the nonzero integer discriminant.
Subtracting the interior row leaves entries \(e^{ju_i}-e^{-ju_i}\) in absolute value, bounded by \(2d u_i e^{du_i}\) for \(0\le j<d\).
The interior rows have norms at most \(\sqrt d\).
Hadamard gives
\[
 1\le d^{d/2}(2d)^n e^{d\mu}\prod_i u_i
       =(8n^2)^n e^{2n\mu}\prod_i u_i .
\]
Combining yields (5) for this same \(n\).
The proposed bound \(B_j\le C/j^2\) makes the mass product at most \((4C)^{n-2}/((n-2)!)^2\).
Taking \(n\)-th roots and multiplying by \(n^2\) gives
\[
 \frac{e^{-2M_0}}8
 \le M_0^{2/n}(12C)^{1-2/n}\frac{n^2}{((n-2)!)^{2/n}} .
\]
Along hypothetical examples with \(M_0\downarrow0\), the first factor on the right is at most one and the last tends to \(e^2\) by integrating \(\log x\) between successive integers.
Thus \(1/8\le12Ce^2\), impossible for \(C<1/(96e^2)\).
Fixing one admissible \(\theta\) suffices for a threshold depending only on \(C\).
The argument gives no assertion at equality in the upper thresholds for \(\theta\) or \(C\).

Failure of divergence gives a subsequence of bounded normalized costs.
The [compactness argument](../literature/Wal18/Yin_U001.md#wal18-u001) applies on the circle and on \([0,\infty]\) by extracting convergent total masses and normalizing at a positive limit, with zero limit immediate.
The eventual inclusion for each fixed exponent passes to subsequences.
If every weak limit fails arc domination and violates an applicable necessary bound, the extracted limit contradicts parts 2–3.
Separately, given a positive gap \(g\) for nontorsion units without neutral conjugates and \(M_0<\min(g,(\log 2)/8)\), choose \(M_0<W<g\) in part 1.
This contradicts the gap without any distributional condition.
Neither the gap, universal failure of arc domination nor a matching upper bound on the differences is established.
The [unrestricted Lehmer contract](../../tasks/Yin_T_G0001_v1.md#contract) remains outside this finding.

### Prior evidence and source completeness

I found adequate identification and support for the substantive inputs at their actual uses.
I compared [R1572](Yin_R_G1572_v1.md#finding) and [R1589](Yin_R_G1589_v1.md#finding) for the witnesses, sign balance, paths and passage to the compactification, including the fixed-rank and contour inputs of [R1548](Yin_R_G1548_v1.md#finding), [R1553](Yin_R_G1553_v1.md#finding), [R1557](Yin_R_G1557_v1.md#finding) and [R1563](Yin_R_G1563_v1.md#finding).
Only the indicated calculations enter from v60, independently of its translated alternative.
I compared [R1558](Yin_R_G1558_v1.md#finding), [R1559](Yin_R_G1559_v1.md#finding), [R1562](Yin_R_G1562_v1.md#finding) and [R1582](Yin_R_G1582_v1.md#finding) for common zeros, the disk estimates, the length constant and the fixed-pair theorem.
The present v37 and v58 source links identify the corrected passages.
I used [R1575](Yin_R_G1575_v1.md#finding), [R1580](Yin_R_G1580_v1.md#finding) and [R1581](Yin_R_G1581_v1.md#finding) for the unchanged reflection, variation and arithmetic arguments only.
The simultaneous comparison and use of the full quotient in a direction extending a later stage are checked above.

The two actual-degree applications in [R1579](Yin_R_G1579_v1.md#finding) use the unit part of [R1086](Yin_R_G1086_v1.md#raw-p2-whole).
The compression in [R0562 v61](Yin_R_G0562_v61.md#four-exterior-radii) covers arbitrary positive exterior counts.
[R0562 v270](Yin_R_G0562_v270.md#finding) covers the global omission conclusion and explicitly leaves the classical subspace exclusion to separate review.
I checked the [v269 decision](../../claims/Yin_C_G0345_v269.md#decision-classical-subspaces-reviewed) and the scope of [R0562 v269](Yin_R_G0562_v269.md#finding) covering all three cases.

I checked the typeset [Wal21, §5.2, Theorem 5.3, p. 29](../../literature/pdf/Wal21.pdf#page=29) in the 26 April 2021 edition.
Its independence over the algebraic numbers even with \(1\) adjoined suffices.
I used the recorded [Den09 normalization](../literature/Den09/Yin_U001.md#mahler-measure), [Lawton specialization](../literature/Den09/Yin_U002.md#specializations-and-remaining-source-reports), [Smy71, p. 169](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions), [Vou96, Theorem](../literature/Vou96/Yin_U001.md#height) and [JKS24, Theorem 1.1(i)](../literature/JKS24/Yin_U001.md#jks24-u001) at statement and applicability depth.
For the analytic steps I used [Hay59 (1.2)](../literature/Hay59/Yin_U001.md#hay59-u001), [Sha23, Corollary 7.44](../literature/Sha23/Yin_U001.md#rouche-disk), [Mas12, Problem 7(a)](../literature/Mas12/readme.md#newton-identity-selected-attribution) and the [R1572 source checks](Yin_R_G1572_v1.md#sources-and-limits-of-reliance) for integration, taking each measure on its own variable.
The [discriminant convention](../literature/Smy08/Yin_U003.md#smy08-discriminant-separation) and [positive-real Stirling estimate](../../ledger/Yin_L_G0449_v1.md#uniform-volume-and-lattice-obstruction) agree with the direct bounds above.
I did not re-audit the external proofs or every transitive project proof, and performed no proof-assistant verification.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [v72 statement](../../claims/Yin_C_G0917_v72.md#statement) | All hypotheses and definitions, (1)–(5), strict and non-strict bounds, uniform quantifiers, both divergence implications and limits. |
| [Finding](#finding) | [v72 full pair](../../claims/Yin_C_G0917_v72.md#one-pair) | Corrected quotient, fixed ranks, signed witnesses, complete v71 interface, specialization and part 1 for every larger window. |
| [Finding](#finding) | [v72 simultaneous depths](../../claims/Yin_C_G0917_v72.md#depths) | Entire proof of (6), changed cutoffs, both signed counts, good angles, truncation, all lifts, stopping steps, endpoints and joint summation. |
| [Finding](#finding) | [v72 full factors](../../claims/Yin_C_G0917_v72.md#factors) | First width, face divisibility, full integrability in the extended direction, axis exclusion, branches, slopes, conjugates, transition and translation in (2). |
| [Finding](#finding) | [v72 arithmetic](../../claims/Yin_C_G0917_v72.md#arithmetic) | Complete class, rank and mass arguments, (3)–(5), uniform degree, multiplicities and strict decay threshold. |
| [Finding](#finding) | [v72 scope](../../claims/Yin_C_G0917_v72.md#scope) | Subsequence arguments, the separate gap premise and the unresolved general question. |
| [Finding](#finding) | [v72 whole candidate](../../claims/Yin_C_G0917_v72.md) | Entire fixed working proof, lines 1–256 at the recorded digest. |
| [Finding](#finding) | [v60 statement](../../claims/Yin_C_G0917_v60.md#statement) | Arithmetic hypotheses, exceptional labels, logarithmic circle and projection before any limit. |
| [Finding](#finding) | [v60 choice](../../claims/Yin_C_G0917_v60.md#choice) | Fixed-rank construction through line 87, independent of the alternative in v59. |
| [Finding](#finding) | [v60 transfer](../../claims/Yin_C_G0917_v60.md#transfer) | Compactification, starting labels, summable stopping steps and single-scale projection. |
| [Finding](#finding) | [v60 factor mean](../../claims/Yin_C_G0917_v60.md#arithmetic) | Extreme slopes, derivative mass and transition with a separately verified axis exclusion. |
| [Finding](#finding) | [v51 orders](../../claims/Yin_C_G0917_v51.md#scales) | Integral germ, survival, four signed centers, rank and spacing with the upper bound by D. |
| [Finding](#finding) | [v51 witnesses](../../claims/Yin_C_G0917_v51.md#witness) | Both interpolations, real Taylor data, (2) at every fixed cutoff, signs, Hardy and degree bounds. |
| [Finding](#finding) | [v51 matching](../../claims/Yin_C_G0917_v51.md#matching) | Common components, maximal estimate, aperture, uniform imbalance and a single closeness exponent. |
| [Finding](#finding) | [v51 paths](../../claims/Yin_C_G0917_v51.md#iteration) | Terminal inclusion, termination, per-step injection and uniform relative error in (5). |
| [Finding](#finding) | [v51 pole order](../../claims/Yin_C_G0917_v51.md#multiplicity) | Balanced primitive and polynomial test at the original scale strictly above one. |
| [Finding](#finding) | [v51 zero counts](../../claims/Yin_C_G0917_v51.md#moments) | Full-line Borel identity and symmetry mechanism only, with no axis assertion for arbitrary faces. |
| [Finding](#finding) | [v51 probability](../../claims/Yin_C_G0917_v51.md#probability) | Deterministic upper starts, angular transforms and loss after truncation. |
| [Finding](#finding) | [v51 lift counts](../../claims/Yin_C_G0917_v51.md#charges) | Periodization, uniform endpoint count and geometric tail through line 711. |
| [Finding](#finding) | [v70 signed list](../../claims/Yin_C_G0917_v70.md#statement) | Full clearing orders, normalized residues, Taylor hypotheses and the simultaneous bounded-length pair. |
| [Finding](#finding) | [v70 primitive](../../claims/Yin_C_G0917_v70.md#balance) | Sign, balanced powers, holomorphic clearing and exponential error at later scales. |
| [Finding](#finding) | [v71 statement](../../claims/Yin_C_G0917_v71.md#statement) | Full input including strict (1), common pair and horizon, ordered chain, reciprocity, (2)–(3) with the actual sign restrictions. |
| [Finding](#finding) | [v71 extraction](../../claims/Yin_C_G0917_v71.md#extraction) | Simultaneous horizon, gcd, basis images, resultant and losses at nontorsion roots. |
| [Finding](#finding) | [v71 initial coefficient](../../claims/Yin_C_G0917_v71.md#initial) | Primitivity and small-root valuation bound forcing a unit scalar. |
| [Finding](#finding) | [v71 original scale](../../claims/Yin_C_G0917_v71.md#original) | Integral on the full torus, full-list count, length exclusion and strict positivity. |
| [Finding](#finding) | [v71 local estimates](../../claims/Yin_C_G0917_v71.md#local) | Every later stage, thresholds, exceptional probabilities, retained subsequences, (5)–(6) and convergence to the denominator face. |
| [Finding](#finding) | [v71 determinant](../../claims/Yin_C_G0917_v71.md#determinant) | Negative-lift count with multiplicities, allowing shared face zeros and collisions. |
| [Finding](#finding) | [v71 averaging](../../claims/Yin_C_G0917_v71.md#averaging) | Open neighborhoods, arbitrary tests, moment telescoping, disjoint scales and measures of all faces. |
| [Finding](#finding) | [v58 fixed quotient](../../claims/Yin_C_G0917_v58.md#statement) | Fixed coprime pair and escaping vectors, threshold, cyclotomic removal, nonempty factors without circle roots and (1). |
| [Finding](#finding) | [v58 specializations](../../claims/Yin_C_G0917_v58.md#specializations) | Bounded relations for the fixed torus zero locus. |
| [Finding](#finding) | [v58 units](../../claims/Yin_C_G0917_v58.md#units) | Positivity, convergence at torus zeros and the strict larger window. |
| [Finding](#finding) | [v37 statement](../../claims/Yin_C_G0917_v37.md#statement) | Changing witnesses for exclusion, full-pair hypotheses, bounded scales and boundary integral. |
| [Finding](#finding) | [v37 residual](../../claims/Yin_C_G0917_v37.md#residual) | Expected compact error and Jensen loss at the clearing value. |
| [Finding](#finding) | [v37 zero formula](../../claims/Yin_C_G0917_v37.md#mass) | Logarithmic Laplacian, Haar averaging and first moment. |
| [Finding](#finding) | [v36 coprimality](../../claims/Yin_C_G0917_v36.md#coprime) | Rational and complex versions, arbitrary additive extensions, common zeros anywhere in the plane. |
| [Finding](#finding) | [v36 means](../../claims/Yin_C_G0917_v36.md#means) | Both endpoint coefficients, integrability of logarithms and additivity. |
| [Finding](#finding) | [v52 reflection](../../claims/Yin_C_G0917_v52.md#reflection) | Positive probability on a fixed line, association and both extreme equations. |
| [Finding](#finding) | [v52 arithmetic](../../claims/Yin_C_G0917_v52.md#arithmetic) | Monic reversal, integral coefficients, same-support Galois orbit and occurrence count. |
| [Finding](#finding) | [v56 arc condition](../../claims/Yin_C_G0917_v56.md#statement) | Definition on all Borel subsets of a positive-length open arc only. |
| [Finding](#finding) | [v56 variation](../../claims/Yin_C_G0917_v56.md#variation) | Existence, simplicity, real analytic branch and interval domination in each sign. |
| [Finding](#finding) | [v56 rank](../../claims/Yin_C_G0917_v56.md#rank) | Baker and Wal21, common scaling, rational rank, omission loss and Voutier inversion. |
| [Finding](#finding) | [C0345 v916](../../claims/Yin_C_G0345_v916.md#statement) | Strict (3) for one class and for at most \(s+1\) classes before compression, permitting torsion quotients. |
| [Finding](#finding) | [C0345 v61](../../claims/Yin_C_G0345_v61.md#fibers) | Common class size, collision-free reciprocal orbit, exact total measure and rescaling of every log. |
| [Finding](#finding) | [C0345 v270](../../claims/Yin_C_G0345_v270.md#statement) | Fixed bound one, block count and size, arbitrary omissions and independent sets of at most four exterior roots. |
| [Finding](#finding) | [C0345 v270 rank](../../claims/Yin_C_G0345_v270.md#rank) | Global relations and independence with arbitrary retained representatives. |
| [Finding](#finding) | [v57 independence](../../claims/Yin_C_G0917_v57.md#independence) | Rational classes after compression and the uniform two-index bound. |
| [Finding](#finding) | [v57 masses](../../claims/Yin_C_G0917_v57.md#masses) | Individual charges supplied here by (2), sorting after two omissions and (22) only. |
| [Finding](#finding) | [v57 discriminant](../../claims/Yin_C_G0917_v57.md#discriminant) | Reciprocal pairing, determinant bounds, factorial estimate and strict constant. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | Haar probability, natural logarithms and total root measure. |
| [Finding](#finding) | [Smy71 U001](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Strict multiplicative threshold and exclusions for reciprocity. |
| [Finding](#finding) | [Vou96 U001](../literature/Vou96/Yin_U001.md#height) | Unnumbered theorem for the compressed degree with total logarithmic measure. |
| [Finding](#finding) | [Wal18 U001](../literature/Wal18/Yin_U001.md#wal18-u001) | Weak sequential compactness after extraction of total masses. |
