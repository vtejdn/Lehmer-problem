---
author: Yin
---

# Independent review of finite Fourier symmetry and Gaussian affinity on cyclotomic orders

<a id="finding"></a>
## Whole-proof finding for G0926 v11

At 2026-12-13T03:06 UTC I reviewed for Yin the [fixed candidate](../../claims/Yin_C_G0926_v11.md#statement), lines 1–367, SHA256 `59C002BB1BB4440D581F9650F77645B289AE7958E02C8F2AFF85E8869106E01E`.
I was the independent reviewing agent and took no part in developing the argument.
I received the fixed input and the review remit without proposer discussion or defense.
I formed my initial findings from the candidate and the mathematical inputs, including the Borcherds formulas and Bell's cyclotomic statements, before consulting project reviews of the dependencies.
I then compared the relevant findings and completed the source checks below.

**I recommend adoption of the whole argument at its stated scope.**
I found no failed implication, missing mathematical premise, circular dependence or error in (1)–(7).
The cyclotomic example separates two choices of identification on the same pair of lattices.
The mixed-sign assertion bounds every compatible intertwiner for the fixed pair under its hypotheses.
Existence of such a mixed-sign unit at \(q=1024\) is outside the assertion.
This finding makes no adoption decision and gives no completion verdict for Lehmer's problem.

### Forms, powers and Fourier normalization

The real span has dimension \(d\), with a complex pair contributing \(2\operatorname{Re}(|a_i|x_i\overline{y_i})\) to \(g_v\).
Each \(a_i\ne0\) by separability and the unit hypothesis.
On this span conjugating the coordinate and multiplying by \(\overline{a_i}/|a_i|\) respects the coordinate relations, preserves lengths and squares to the identity.
In \(g_v(x,J_vy)\) the resulting coefficient of \(x_i y_i\) is \(a_i\).
The adjoint of multiplication by the generator acts by \(\overline{\beta_i}\), giving normality and the asserted isometry criterion.

Interpolation of the degree-\(<d\) remainder gives the top coefficient by summing its values divided by \(P'(\beta_i)\).
For \(v=1\) reversing the columns of the pairing matrix gives a triangular integral matrix with diagonal one, including in degree one.
Multiplication by \(v\) has an integral inverse, so \(B_v\) still identifies the order with its integral linear dual.
The metric representative of this dual is exactly \(J_v O\), proving isoduality and positive covolume equal to its reciprocal.

For [v7's powered orders](../../claims/Yin_C_G0926_v7.md#powers), full degree gives the irreducible power polynomials with measures \(a\mu\) and \(pa\mu\) in the total logarithmic convention.
I checked [C911 v1 (3)](../../claims/Yin_C_G0911_v1.md#digits) and the [coefficient calculation](../../claims/Yin_C_G0904_v244.md#digits).
The universal coefficient after powering by \(p\) is \(c_i^p+pH_i(c)\) with integral \(H_i\), by symmetric polynomials and Frobenius.
The first comparison gives one digit and the binomial expansion gains one digit on each further comparison, including for \(p=2\).
Thus \(a=p^j\) gives congruence modulo \(q=p^{j+1}\) regardless of residue multiplicities.
Monic division in the common presentation preserves the top coefficient of products modulo \(q\), as needed for \(v=1\).
This gives both the generator intertwining and the bilinear compatibility.

For any integer \(q\ge2\), the unimodular matrix stays invertible modulo \(q\).
The kernel is independent of lifts and the character sum is \(q^d\) at zero and zero elsewhere.
This gives unitarity for counting measure and \(\mathcal F_v^2 f(c)=f(-c)\).
The dual of \(qO\) is \(q^{-1}J_v O\).
Its frequencies \(J_v y/q\) have squared length \(\|y\|^2/q^2\).
Unfolding the Gaussian on a fundamental cell gives the factor \(t^d/q^d\) and the positive phase \(2\pi i B_v(c,y)/q\).
The negative Fourier phase therefore selects \(y\equiv\xi\bmod qO\), with net factor \(q^{-d/2}q^d t^d/q^d=(t/\sqrt q)^d\).
The new width is \(q/t\), and applying (1) twice gives the original even mass function.
Polynomial lattice counting and Gaussian decay justify all sums at every positive width.

Write \(A^*h=h\circ A\).
Changing variables by \(A\) gives \(\mathcal F^{(1)} A^*=A^*\mathcal F^{(2)}\) for the two indicated pairings.
The difference map onto the second quotient gives index \(q^d\) and rank \(2d\).
On scaling the graph by \(q^{-1/2}\), volume becomes one and the difference pairing acquires the divisor \(q\) on original vectors.
Compatibility gives integrality, so \(J^{(1)}\oplus(-J^{(2)})\) sends the scaled graph into its dual and equality follows from the volumes.
Partitioning the unscaled graph gives the inner product of the two real mass functions after pullback.
Unitarity and (1) contribute two factors \((t/\sqrt q)^d\), proving (2).
At \(t=\sqrt q\) this equality is tautological and involves products of masses, whereas the affinity uses their square roots.

### Even modulus and quadratic phases

The change in the diagonal under \(x\mapsto x+qy\) is divisible by \(2q\) since \(q\) is even and multiplication by \(b\) is self-adjoint for the trace pairing.
Polarization gives the positive phase with \(2\pi i B_v(bx,y)/q\).
The multiplier of a phase is read modulo \(2qO\), even though \(m_b\) only sees \(b\bmod qO\).

I checked [v10 (6)](../../claims/Yin_C_G0926_v10.md#trace) directly for the monic orders in use.
The \(z^{-1}\) coefficient of \(fg/P\) at infinity is unchanged by polynomial division and becomes \([t^{d-1}]\widehat f\widehat g/P^\star\) under \(t=1/z\).
Taking the \(Q\) diagonal minus the \(R\) diagonal and dividing by \(q\) gives the coefficient with numerator \(\widehat f^2\Delta\) and denominator \(Q^\star R^\star\).
Both series denominators have constant term one and coincide modulo two.
The reverse difference has the same parity.
For even \(d\), testing \(\widehat f=t^j\) for \(0\le j<d/2\) detects precisely the odd indices \(d-1-2j\) of \(\Delta/(Q^\star)^2\).
Multiplication or division by the even-power unit \((Q^\star)^2\bmod 2\) preserves vanishing at all those indices.
Since all squares have only even powers modulo two, this proves both directions of (3)'s criterion.
At \(q=4\), the polynomials \(Q=z^2+1\) and \(R=z^2+4z+1\) are irreducible over \(\mathbb Q\) and give compatible pairings but opposite phases at \(b=1,\ f=z\) from top coefficients \(0,-4\).
Congruence modulo \(2q\) suffices for every common polynomial multiplier by reducing the whole product \(bf^2\).

On identical presentations an additive intertwiner sends \(f(\beta)\) to \(f(\beta)u\) with \(u=A(1)\), and a preimage of one makes \(u\) a unit.
In the direction from \(B_1\) to \(B_w\), the pulled-back multiplier is \(wu^2\).
Testing \(x=1\) against all \(y\), or testing the phases at \(x=1\) against all \(b\), gives the two necessary congruences in (4) by unimodularity.
Each suffices by substitution, and changing a lift by \(qz\) changes its square by a multiple of \(2q\).
A lift remains a unit modulo \(2qO\) because the kernel of reduction onto \(O/qO\) has square zero.
The reverse identification uses \(u^{-1}\) and the equivalent congruence \(u^{-2}\equiv w\) at the respective precision.
Commutation with every \(m_b\) uses only commutativity, even for nonunits.

### The mass estimate and its inputs

I checked [v5's duality](../../claims/Yin_C_G0926_v5.md#duality) and [optimization](../../claims/Yin_C_G0926_v5.md#optimization) for arbitrary positive covolume.
The one-dimensional transform at inverse squared width \(s^{-2}\) is \(s e^{-\pi s^2 y^2}\), by differentiation and integration by parts.
Products and unfolding divide the resulting transform by the covolume.
The zero frequency at a centered coset gives \(\Theta_s(O_i)\ge s^d\).

For the upper estimate, bounded trace gives a summable Gaussian majorant and the variational inverse quadratic form gives upper semicontinuity of weights even at a support change.
As trace \(r\) tends to zero the nonzero mass is exponentially small in \(1/r\) by the shortest length.
As \(r\) tends to infinity duality bounds the log mass by \(O_L(1+\log r)\).
Thus the positive maximum of log mass divided by trace is attained.
For a maximizing matrix \(H\) with image \(E\), let \(\Sigma\) be the covariance of the normalized Gaussian on \(L\cap E\) with parameter \(H\).
Two-sided first variation on \(E\) gives \(\pi H^+\Sigma H^+=\Phi I_E\) there, so \(L\cap E\) spans \(E\).
Differentiation on this fixed support is justified by polynomial multiples of summable Gaussians.
The sum and difference bijection onto pairs congruent modulo twice the lattice, followed by Cauchy–Schwarz and the log Hessian at equality, gives shifted covariance at least the centered covariance.
The change by \(H^{-1/2}\) on \(E\) gives the matrix version.
The density in v5 integrates to one by summing its translates on a cell of \(L\cap E\).
Its negative log Hessian is at least \(4\pi\Phi I_E\) and its gradient vanishes at zero by evenness.
In dimension \(k=\dim E>0\) the value at zero is at most \(e^{-k\lambda(L)}\).
Integration against the resulting Gaussian envelope gives \(1\le e^{-k\lambda(L)}(2\Phi)^{-k/2}\).
This verifies the upper constant \(1/2\) in v5 (2) and the mass part of (3) by a scalar matrix test.

Semistability gives \(\lambda(\Gamma_A)=\log(q^d)/(2d)=\tfrac12\log q\).
With \(n=2d,\ \gamma=\sqrt q\) and width \(\sqrt2 s\), v5 (3) gives \(n(2s^2)/(2q)=2ds^2/q\) as the upper bound on log mass.
On each matched pair of cosets, the \(\ell^2\) norm of the weights at that width equals the square root of the product of masses at width \(s\).
The \(\ell^1\) norm dominates it, and summing counts every graph vector once.
Only this pointwise step of [v7 (12)](../../claims/Yin_C_G0926_v7.md#gluing) is used, so neither prime-power modulus nor distinct characteristic polynomials are needed here.
Division by the denominator of at least \(s^d\) and taking the \(d\)-th root give (5).
The bound need not improve on one at arbitrary parameters.
Its minimum occurs at \(s=\sqrt q/2\), giving \(\sqrt e/16\) at \(q=1024\), strictly below \(1/9\) since \(e<3<256/81\).
As a check with the lattices and modulus fixed, both residue laws tend to the point mass at zero as \(s\downarrow0\) by dominated convergence.
As \(s\to\infty\) the zero frequency dominates the periodization on each coset by Gaussian decay, so both laws tend to the uniform law.
The affinity tends to one in both limits.

### The isometric example and its controls

For \(q=2^k,\ k\ge2\), every prime dividing \(q^2+1\) is odd and \(q\) has order four modulo that prime.
Thus \(-1\) is a square there, \(4\mid p-1\), and \(G_p\) is real.
The frequency-zero sum vanishes and the nonzero frequencies are \(\chi(u)G_p\) since \(\chi(u^{-1})=\chi(u)\).
Unnormalized Parseval gives \((p-1)|G_p|^2=p(p-1)\).
Extracting the square part leaves a nonempty product of distinct primes by the two consecutive squares in v11.
Each \(\zeta_N^{N/p}\) has order \(p\), so the product of sums times the integer square root of that part supplies the required root up to sign in \(O\).
The Chinese remainder prescription at distinct primes gives a class prime to \(N\) even when prime powers divide \(N\).
Its power automorphism flips exactly one contributing sign.

Consequently \(\sigma(t)=2q-t\) and \(t^{-1}=t-2q\), giving \(t^2=1+2qt\).
Odd \(N\) makes the derivative of \(z^N-1\) coprime to it over \(\mathbb F_2\), so the quotient by its monic factor \(\Phi_N\) is reduced.
This converts \((t-1)^2=0\bmod 2O\) into \(t\equiv1\bmod 2O\).
Equation (4) now applies with \(w=1,\ u=\bar t\).
It gives every phase and Fourier compatibility, while multiplication by \(t\) is linear over the common residue ring and commutes with complex conjugation since \(t\) is real.

For \(y=tx+qz\), the half-sum \(v=(x+y)/2\) and half-difference \(w=(x-y)/2\) are integral.
The expressions for \(2(t-1)v\) and \(2(t+1)w\) have respective \(x\)-coefficients \(2qt,-2qt\) and \(z\)-coefficients \(q(t-1),-q(t+1)\), all in \(2qO\).
Cancellation in the free order gives \(v\in I_+\) and \(w\in I_-\).
Conversely \(y-tx=(1-t)v-(1+t)w\) lies in \(qO\).
Equal metrics make the rotation orthogonal, with factors \(\sqrt2\) on both ideals.
Since \(\sigma(t\mp1)=2q-(t\pm1)\) and \(\sigma(qO)=qO\), it sends each ideal onto the other, giving equal indices without metric invariance.
Their product times \(2^d\) is \(q^d\), hence each index is \((q/2)^{d/2}>1\) and each scaled volume is \(q^{d/2}\).
This proves nonunitality since \(A(1)=1\) would give \(I_+=O\).
At the excluded \(q=2\) the reduction would be the identity.

I verified the [v1 filtration](../../claims/Yin_C_G0926_v1.md#filtration) underlying both uses of semistability.
Bounded integral basis wedges leave finitely many rational spans and saturation gives attained minimum volumes at each rank.
Projection from one space perpendicular to another contracts quotient volume, and saturating the sum can only lower volume.
This gives submodularity of log volume.
Subtracting a supporting slope times rank preserves submodularity.
For a slope strictly between adjacent slopes all minimizers have the vertex rank, so closure under sums forces uniqueness.
Every lattice isometry therefore fixes each vertex subspace.
Instability would give a nonzero proper vertex with initial average strictly below the mean.

Each ideal contains \(qO\) and is stable under \(\zeta_N^{\pm1}\).
On each scaled summand the action is rationally irreducible since its rational module is a copy of \(K\), and is isometric since all conjugates have modulus one.
Thus v1 (2) bounds the slope range by zero.
Equivalently, a proper vertex would be invariant by uniqueness, contradicting irreducibility.
The mean slopes agree.
For any sublattice of the sum the kernel of projection to the second factor is primitive because the image is torsion-free.
The image is a sublattice there and its volume is at most the quotient volume by contraction.
Multiplying the two lower volume bounds, with volume one for rank zero, gives the required slope for the full graph.

With both canonical realizations the identity pairs equal coset masses, giving affinity one at all scales.
With \(g_{t^2}\) on the second copy, multiplication by \(t\) goes from that copy to the canonical one since \(g_1(tx,ty)=g_{t^2}(x,y)\).
The unit property sends coset \(c\) onto \(Ac\), so the second coset mass at \(c\) equals the canonical mass at \(Ac\).
It preserves total mass and pulls \(B_1\) back to \(B_{t^2}\).
The new identity therefore satisfies (5) and preserves all phases since \(t^2\equiv1\bmod 2qO\).
This changes the characteristic-zero multiplier.
For odd \(N\), take \(512e\equiv1\bmod N\), giving \(1024e\equiv2\bmod N\).
The substitution \(\zeta_N\mapsto\zeta_N^2\) permutes the embeddings with their derivative weights between the two canonical presentations.
The unital power-basis map then gives affinity one again.
Multiplying \(q^2+1\) by a new odd prime \(\ell\) multiplies the degree by \(\ell-1\), so at \(q=1024,\ s=16\) the bound for the other identification decays exponentially along unbounded degrees.

### Every compatible intertwiner in the mixed-sign case

Here \(N>2\) is arbitrary and \(q\ge2\) is even.
The inverse of a square root of \(w\) in the unit group modulo \(qO\) supplies one compatible intertwiner.
A square root modulo \(2qO\) allows inversion there and reduction modulo \(qO\), giving all phases as well.
There is no assertion that every compatible map preserves every phase.
If \(w=b^2\) in \(K\), reality gives \(\bar b=\pm b\) in the field.
Every embedding commutes with conjugation by the power description, so the same sign holds everywhere and the nonzero squares cannot have mixed signs.

Fix **any** compatible intertwiner.
It makes the graph invariant under simultaneous multiplication by \(\zeta_N\) and its inverse, an isometry for both metrics.
Compatibility makes the difference pairing divided by \(q\) integral on the unscaled graph.
Its operator is \((J_1\oplus(-J_w))/q\) of norm \(1/q\).
The graph has finite index in \(O^2\), so its rational span is \(K^2\).
A rational invariant space is closed under \(\mathbb Q[\zeta_N]=K\).
The nonzero proper ones are exactly the vertical axis and the lines \(y=bx\) with \(b\in K\), including \(b=0\).
The respective multipliers in the restricted trace are \(-w\) and \(1-wb^2\), since the trace is bilinear without conjugation.
They are nonzero by the unit and nonsquare properties.
Multiplication by either is invertible over \(K\), so nondegeneracy follows from that of \(B_1\), also for nonintegral \(b\).

The intersection \(J\) spans each such rational space by clearing denominators and has rank \(h=d\).
In an integral basis the restricted determinant is a nonzero integer.
In an orthonormal basis the operator is an orthogonal compression with all singular values at most \(1/q\), whether or not the involution preserves the line.
Changing to the integral basis multiplies the absolute determinant by \(\operatorname{vol}(J)^2\).
Thus \(1\le q^{-h}\operatorname{vol}(J)^2\), excluding every possible destabilizing vertex by the uniqueness argument above.
This proves (5) for the whole class without reducedness modulo two, oddness of \(N\) or any lift to a characteristic-zero isometry.

An isometry from the first lattice to the second commuting with the generator would be multiplication by a unit \(b\) from its value at one.
Even a distance isometry would fix zero since the target generator has no nonzero fixed vector, and inner products against a basis then give linearity.
Equality of the metrics on each embedding plane requires \(|w_i||b_i|^2=1\).
Thus \(wb\bar b\) has images equal to the signs of \(w_i\).
Even one image equal to \(1\) or \(-1\) forces the element to equal that rational number by injectivity, contradicting the two signs.
This leaves isometry without the intertwining condition undecided.

### Sources and limits of reliance

I verified the [publication details for Borcherds](https://doi.org/10.1007/s002220050232) and read the conventions on pp. 5–6 and the operator formulas and Theorem 4.1 in [arXiv:alg-geom/9609022v2, §4, pp. 13–14](https://arxiv.org/pdf/alg-geom/9609022v2#page=13).
For the even integral lattice \(M=(O,qB_v)\), the bilinear dual is \(q^{-1}O\) by unimodularity.
Under \(x\mapsto x/q\bmod O\) the discriminant group has order \(q^d\), bilinear value \(B_v(x,y)/q\) and quadratic value \(B_v(x,x)/(2q)\) modulo one.
With \(e(r)=\exp(2\pi i r)\), the group-ring basis formulas give \(T=\chi_{v,1}\) acting diagonally and \(S=(\sqrt i)^{b^- - b^+}\mathcal F_v\) for signature \((b^+,b^-)\).
The negative kernel is symmetric, so the column action gives the stated transform on coefficients.
The theorem states the vector-valued transformation law.
I verified this comparison only, without invoking or auditing the full theta transformation proof or attributing the general \(b\) phases to it.

I compared [Bel17-U001](../literature/Bel17/Yin_U001.md#bel17-u001) with Jordan Bell's [12 April 2017 notes](../../literature/pdf/Bel17--author-2017.pdf#page=6), p. 3 and pp. 6–7.
Lemma 1 and Theorem 7 give factorization and integrality by monic division.
I accept the stated irreducibility and degree \(\varphi(N)\) for all positive \(N\) without re-auditing the original irreducibility proof.
These suffice for the power basis of the specified order and all primitive power substitutions.
No maximal-order theorem or squarefree-conductor restriction is needed.
The comparisons to C345 concern only the quadratic period calculation.
For the classical magnitude I also checked [Soundararajan, Winter 2007, p. 15](../../literature/pdf/Sou07--author-notes.pdf#page=15).
For an odd prime the count of square roots of \(j\) is \(1+\chi(j)\), so the source sum is the character sum for the standard primitive root after the constant part sums to zero.
Changing the primitive root multiplies it by a character sign.
The local calculation needs no choice of the sign of a Gauss sum.

After checking the proofs I compared [R1491](Yin_R_G1491_v1.md#finding) with its [finite-fibre correction](Yin_R_G1491_v1.md#source-recheck), [R1584](Yin_R_G1584_v1.md#finding), [R1587](Yin_R_G1587_v1.md#finding) and [R1126](Yin_R_G1126_v1.md#finding) at the interfaces below.
I reuse the recorded Grayson, RS17 and LRR26 source inspections at those scopes.
The local v5 optimization supplies the bound for arbitrary covolume.
The reversal identity in v10 is independently checked here without relying on any estimate for its rational graph.
I found no outstanding source issue affecting v11.

The [v7 test](../../claims/Yin_C_G0926_v7.md#threshold) asks for \(9^{-d}\).
At its fixed powers \(M_0=1536\mu\) and its upper bound \(\exp(e^{3072\mu}/2)/16\) on the \(d\)-th root tends to \(\sqrt e/16\) as \(\mu\downarrow0\).
The example excludes forcing that lower bound for a specified identification from the stated finite compatibilities alone.
Since \(\sqrt e/16>1/10\), (5) alone does not exclude the [v8 threshold](../../claims/Yin_C_G0926_v8.md#threshold) of \(10^{-d}\).
Both cyclotomic actions have the same minimum and zero total logarithmic measure.
The examples leave open the existential choice of realizations and identification along a subsequence of every shrinking family of degree-preserving reciprocal nontorsion units.
They resolve neither alternative of the [common contract](../../tasks/Yin_T_G0002_v1.md#contract).
This mathematical review covers the identified text and its stated uses only, without a provenance investigation of the division of work or a proof-assistant verification.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0926_v11.md#statement) | All hypotheses and conclusions, including the two identifications, numerical bound, conditional quantifiers and limitations developed below. |
| [Finding](#finding) | [Trace forms](../../claims/Yin_C_G0926_v11.md#isodual) | Interpolation, unimodularity, dual lattice, covolume and action. |
| [Finding](#finding) | [Paired metric](../../claims/Yin_C_G0926_v11.md#paired-metric) | All embeddings, real bilinearity, phases of the involution and the unit twist. |
| [Finding](#finding) | [Fourier transform and graph](../../claims/Yin_C_G0926_v11.md#fourier) | Complete derivation of (1) and (2) for the stated moduli and widths. |
| [Finding](#finding) | [Residue transform](../../claims/Yin_C_G0926_v11.md#residue-transform) | Lifts, unitarity, frequency sign, perfect pairing, scaling and convergence. |
| [Finding](#finding) | [Compatibility](../../claims/Yin_C_G0926_v11.md#compatibility) | Pullback, common ring, graph index, scaled duality, theta product and affinity conventions. |
| [Finding](#finding) | [Quadratic operators](../../claims/Yin_C_G0926_v11.md#quadratic) | Entire even-modulus argument, (3), (4) and the Borcherds comparison. |
| [Finding](#finding) | [Phases](../../claims/Yin_C_G0926_v11.md#phases) | Polarization and lift independence, discriminant form, precise diagonal parity criterion and all common polynomial multipliers. |
| [Finding](#finding) | [Multipliers](../../claims/Yin_C_G0926_v11.md#multipliers) | Classification of additive intertwiners, both equivalences, lifts and multiplication operators. |
| [Finding](#finding) | [Mass](../../claims/Yin_C_G0926_v11.md#mass) | Semistability implication (5), paired cosets, normalization, all positive scales and numerical specialization. |
| [Finding](#finding) | [Cyclotomic example](../../claims/Yin_C_G0926_v11.md#torsion) | Complete example for every indicated power of two and odd multiple, including affinity one. |
| [Finding](#finding) | [Unit](../../claims/Yin_C_G0926_v11.md#unit) | Character sums, sign automorphism, (6), reduction at two, conjugation and all finite operators. |
| [Finding](#finding) | [Rotation](../../claims/Yin_C_G0926_v11.md#rotation) | Both inclusions in (7), indices, nonunitality, irreducible actions, projection and semistability. |
| [Finding](#finding) | [Unital control](../../claims/Yin_C_G0926_v11.md#unital) | Direction of the metric isometry, pullback of mass, canonical power presentations, powers 512 and 1024 and unbounded degrees. |
| [Finding](#finding) | [Mixed signs](../../claims/Yin_C_G0926_v11.md#mixed) | All stated conductors and even moduli, both existence assertions, nonsquareness and the universal conditional bound. |
| [Finding](#finding) | [Invariant lines](../../claims/Yin_C_G0926_v11.md#lines) | All invariant rational spaces, both axes, restricted coefficients, integrality, compression, determinant and exclusion of instability. |
| [Finding](#finding) | [Limits](../../claims/Yin_C_G0926_v11.md#scope) | Exclusion of generator-preserving isometry, remaining unmarked question, actual dependencies and limits of the obstruction. |
| [Finding](#finding) | [v10 conventions](../../claims/Yin_C_G0926_v10.md#metrics) | Real embedding space, conjugate multiplicities and canonical metric only. |
| [Finding](#finding) | [v10 reversal](../../claims/Yin_C_G0926_v10.md#lift) | Polynomial reversals and common residue presentation only. |
| [Finding](#finding) | [v10 coefficient](../../claims/Yin_C_G0926_v10.md#trace) | Full coefficient identity (6) for the monic orders used in v11, independently derived. |
| [Finding](#finding) | [v7 statement](../../claims/Yin_C_G0926_v7.md#statement) | Graph and Hellinger definitions and the first inequality in (12). |
| [Finding](#finding) | [v7 gluing](../../claims/Yin_C_G0926_v7.md#gluing) | Index and matched-coset inequality without the distinct-action slope argument. |
| [Finding](#finding) | [v7 powers](../../claims/Yin_C_G0926_v7.md#powers) | Powered minima, precision, common ring and intertwining. |
| [Finding](#finding) | [v7 threshold](../../claims/Yin_C_G0926_v7.md#threshold) | Numerical parameters, limiting upper constant and quantifiers of the proposed lower bound. |
| [Finding](#finding) | [Power congruence](../../claims/Yin_C_G0911_v1.md#digits) | Equation (3) at the exponents in v7. |
| [Finding](#finding) | [Digit gain](../../claims/Yin_C_G0904_v244.md#digits) | Universal coefficient contraction including repeated residues. |
| [Finding](#finding) | [v5 Gaussian sums](../../claims/Yin_C_G0926_v5.md#gaussians) | Weights, dual and scale conventions. |
| [Finding](#finding) | [v5 least slope](../../claims/Yin_C_G0926_v5.md#slope) | Least slope, upper bound in (2) and first inequality of (3) at arbitrary covolume. |
| [Finding](#finding) | [v5 periodization](../../claims/Yin_C_G0926_v5.md#duality) | Fourier coefficients, centered lower bound and shifted covariance on a fixed support. |
| [Finding](#finding) | [v5 optimization](../../claims/Yin_C_G0926_v5.md#optimization) | Attainment, support, variation, density and integration giving the mass bound. |
| [Finding](#finding) | [Gaussian transform](../../claims/Yin_C_G0589_v1.md#primitive-reciprocal-singular-model) | One-dimensional transform and its scaling only. |
| [Finding](#finding) | [Unfolding](../../claims/Yin_C_G0914_v26.md#uniform) | Fundamental cell and Fourier normalization only. |
| [Finding](#finding) | [v1 slopes](../../claims/Yin_C_G0926_v1.md#statement) | Volume convention and (2) for irreducible isometries. |
| [Finding](#finding) | [v1 filtration](../../claims/Yin_C_G0926_v1.md#filtration) | Primitive minima, projection, submodularity, vertex uniqueness and slope comparison. |
| [Finding](#finding) | [v1 crossings](../../claims/Yin_C_G0926_v1.md#crossings) | Implication of (1) for zero expansion and irreducibility, also verified directly by uniqueness. |
| [Finding](#finding) | [Bell](../literature/Bel17/Yin_U001.md#bel17-u001) | Cyclotomic factorization, integrality, irreducibility, degree and power basis for the order. |
| [Finding](#finding) | [Prime periods](../../claims/Yin_C_G0345_v259.md#ideals) | Quadratic Gauss sum and exponent action as comparison only. |
| [Finding](#finding) | [Quadratic periods](../../claims/Yin_C_G0345_v249.md#orbits) | Finite Fourier and character comparison only. |
| [Finding](#finding) | [v8 threshold](../../claims/Yin_C_G0926_v8.md#threshold) | Distinction of the two proposed numerical tests only. |
| [Finding](#finding) | [Common problem](../../tasks/Yin_T_G0002_v1.md#contract) | Total measure and scope comparison only. |
