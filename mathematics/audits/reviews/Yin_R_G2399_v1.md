---
author: Yin
---

# The reciprocal logarithmic slope with a torsion character value

## Finding

I found no gap in [C944 v21, (1)](../../claims/Yin_C_G0944_v21.md#statement) or its prescribed divisor consequence at the stated verification depth for Nguyen-Dang's Theorem 2.1.
The different in (1) is that of \(K\), and the factor multiplying \(Lq^{C_*/(C_*+1)}/d\) is \(m t(1+\log t)\).
This review concerns the entire intermediate estimate.
A lower bound at these scales, the content at prescribed primes and the unrestricted gap question for total logarithmic Mahler measure remain outside this finding.

I completed this review for Sheng Yin at 2026-12-27T21:53 UTC as an isolated Codex reviewer with no role in proof development.
I checked the working file `mathematics/claims/Yin_C_G0944_v21.md` at SHA-256 `30340EA688FA1AD2794D478E858203FAAC3683CBF120E276BD87D3ADAB18CEC8`.
I first read the candidate and the cited mathematical arguments with assessment histories excluded.
The candidate identifies earlier work and describes the limits of its external evidence.
I formed my initial findings before opening the input decisions, earlier findings and source audits.
I then checked the applicable decisions and the evidence for the inputs below.
R2393 concerns the untwisted generator case, and I checked the branch argument anew for the present hypotheses.

### Projection and simultaneous specialization

The normalized geometric factors of \(F\) form a single orbit without repetition because the product over one distinct orbit and its quotient in \(F\) are rational.
If one factor had support in a line, all would have that same support and their Minkowski sum would lie in a parallel line, contradicting full rank of \(F\).
On each component \(G\), the common cofactor cancels from the logarithmic slope and both partials of \(G\) are nonzero in its function field by degree and characteristic zero.
A constant slope \(Z=c\) would make \(jXG_X+(q-c)YG_Y\) a scalar multiple of \(G\) by divisibility and total degree.
Constancy of \(ji+(q-c)l\) on its exponents \((i,l)\) contradicts full rank and \(j>0\).

For indeterminate \(Z\), the two Sylvester maps for \(F,D-ZA\) have zero kernel by coprimality over the respective fraction fields.
Their adjugates put the nonzero determinants in the elimination ideals.
Choosing a factor vanishing in the function field of the curve over \(\mathbb Q\) and clearing powers of \(A\) gives the two identities at the point since \(A(x,y)\ne0\).
The coordinates and \(Z\) are nonconstant, so each irreducible equation involves both variables and has coprime coefficients in the coordinate variable over \(\mathbb Q[Z]\).
The bounded determinants have logarithmic coefficient size \(O(L)\) since \(j<q\).
Gauss's lemma gives integral cofactors, and substituting \(Z=t^{b_1},U=t\) with \(b_1\) above the determinant's coordinate degree separates all coefficients.
Multiplicativity of measure, the lower bound one for the cofactor and the binomial coefficient bound in bounded degree give the same size estimate for each factor.

As \(A(x,y)D(x,y)\ne0\), the actual \(z\) lies in \(k^\times\).
Neither coordinate equation specializes to the zero polynomial, so adjoining \(x,y\) to \(\mathbb Q(z)\) costs degree at most \(m_Xm_Y\).
Thus the degree of \(z\) is at least \(d/(m m_Xm_Y)\), which diverges even for the allowed growing \(m\).
This replaces the generator argument of v17 and excludes all exceptional zeros and poles of bounded degree over \(\mathbb Q\) simultaneously.

### Series and uniform radii

For either equation of coordinate degree \(b\) and leading coefficient \(a_b\), scaling the root by \(a_b\) gives the monic integral equation \(a_b^{b-1}P(Z,V/a_b)=0\) with nonzero discriminant.
On a punctured disk avoiding other exceptional values the simple roots are locally holomorphic by the separating circle integrals.
In the logarithm half-plane a finite subdivision of each straight segment preserves the matches for nearby endpoints, so the resulting labels are holomorphic.
Translation by \(2\pi i\) gives a fixed permutation for each list, killed by the common \(M=(\max(m_X,m_Y))!\).
After \(Z=w^M\) the monic roots extend through zero by boundedness.
Division by the leading coefficient and the reversed equation bound the pole and zero orders of the coordinates.
A constant root would give a common algebraic constant zero of all coefficients in \(Z\), contrary to irreducibility and positive \(Z\)-degree.
For a finite nonzero center \(a\), the nonzero polynomial \(P(w^M,a)\) bounds the order of departure from \(a\) by divisibility.

The discriminant order bounds twice the sum of pairwise separation orders, with empty sum in degree one.
Truncate beyond that bound at \(b_0\).
After substitution of the known lower coefficients and \(w^k U\), the first nonzero polynomial coefficient in \(w\) vanishes at the next coefficient of the root.
The bounded degrees, local root bound after division by the actual leading coefficient and bounded number of steps give heights \(O(L)\) and a common field \(E\) of bounded degree.
Removing \(w^{b_0+d_i}\), where \(d_i\) sums separations from the other roots, leaves a nonzero linear initial polynomial because only the chosen factor still involves \(U\) at that order.
Translation and division give the recursion \(U_i=w\Phi_i(w,U_i)\) over \(E\).
Induction uses the maximum at finite places and a sum of absolute coefficients weighted by \((2m'R')^{-k}\) at infinity, bounded by one since the outer \(w\) contributes at most \(1/(2m'R')\) for \(m'\) terms of coefficient modulus at most \(R'\).

For each of \(F,D-ZA\), separate symmetry expresses the product in v21 over all pairs by coefficient ratios of bounded degree over \(\mathbb Q\).
After convergence, all formal zeros persist by clearing denominators.
An extra zero would kill the lowest nonzero coefficient at the specialized slope, excluded by (2) along with vanishing of the leading coefficients and discriminants.
Thus a pair satisfying both equations belongs to both formal zero sets for the same \(w\) and the same embedding of \(E\).

On a retained pair, nonconstant \(X(w)\) is transcendental over \(\overline{\mathbb Q}\), and the irreducible equation of \(Y\) over \(\overline{\mathbb Q}(X)\) gives an embedding of the component function field.
Thus \(d\log S=w^M d\log X\) holds on the series even at a singular center.
The residue gives \(q\operatorname{ord}X=j\operatorname{ord}Y\), hence \(q\mid\operatorname{ord}Y\) by coprimality.
Bounded orders and \(q\to\infty\) force both to vanish.
For \(X/a=1+cw^r+\cdots\) the identity gives \(h_\alpha=M+r\) and leading coefficient \(rc/(M+r)\) for \(H_\alpha\).
These coefficients and both nonzero centers use boundedly many operations on the finite data, so have bounded degrees and heights \(O(L)\).

For each nonzero datum the leading and constant coefficients of its primitive minimal polynomial control both signs of its finite valuations by the polynomial and its reverse.
Their absolute product has logarithm at most twice the degree times the height.
Including the finite data of v17 and enlarging their product to dominate \(2,q\) and the archimedean sizes and inverse sizes costs \(O(L)\) in \(\log W_0\).
Geometric inversion after extracting the initial monomial preserves exponential bounds by counting compositions at infinity and taking maxima elsewhere.
The expansions with exponents \(q,-j\) have integral binomial coefficients of absolute values at most \(q^l,j^l\) respectively at index \(l\), the latter by counting multisets.
This yields v17 (6) without including \(s_\alpha\) or any phase in \(W_0\).
For \(h=h_\alpha\le h_*\), the choice \(C_1\ge C(h_*+3)+h_*+6\) bounds each archimedean relative tail term including \(\binom{h+l}{h}\) by \(2^{-5l}\) for \(l\ge1\).
The finite relative tail has maximum below one, including \(R_p=1\) where \(|w|_p<1\) and the leading coefficient is a unit.
The leading modulus is at most \(R_v^C |w|_v^h\), so \(h>M\) and the chosen radius give both strict bounds (3).
All degree bounds can be taken from \(F\), so \(N=W_0^{MC_1}\) depends only on \(F,j,q\) and has \(\log N=O(L)\).
The contributing thresholds put every \(M\)-th root inside the open disks even at \(B=JN\).

### Phases, embeddings and the original different

The identity \(S(x,y)=\omega\) follows by cancellation of the powers of \(\beta\).
Each conjugate of \(\omega\) generates the same cyclotomic field, so the images of \(\Omega\) under a single embedding of \(E(\omega)\) exhaust the possible \(\tau\omega\).
Matching uses the rational coordinate equations and requires no agreement of \(\tau\) with that embedding on \(K\cap E\).
The assigned \(\xi\) satisfies \(1+H_\alpha=\iota_v(\xi/s_\alpha)\).
The modulus of \(1+H_\alpha\) is one at a finite place and exceeds \(3/4\) at infinity.
Consequently (3) gives (4), excluding \(s_\alpha=\xi\).

For fixed \(\alpha,\xi,v\), the order \(h\) divided difference annihilates the constant target at \(h+1\) distinct parameters.
On \(w^{h+l}\) it gives the complete homogeneous polynomial of degree \(l\) by expanding the divided difference of \(1/(1-tw)\).
The finite linear combination of evaluations passes through the convergent series.
The preceding tail estimates at the largest parameter modulus prevent cancellation of the leading coefficient.
Each of at most \(h\) parameters fixes both coordinates, hence an embedding of \(k\), with exactly \(m\) extensions by separability of \(K/k\).
Choosing once per contributing embedding gives multiplicity at most \(mh\) at every rational place, including the two members of a complex pair.

At a finite place the height summand in units of \(\log p\) is \((v_p(B)+v_p(z_\tau)-v_p(J))_+\).
Subtracting \(v_p(B)\) gives at most \((v_p(z_\tau)-v_p(J))_+\) for every sign, and all subtractions sum to \(d\log B\).
For a positive term with \(v_p(z_\tau)<1\) we have \(p\nmid J\) and \(0<v_p(z_\tau)\le(e-1)/e\) in the completion of \(K\).
In C901 v618 the unramified lift has unimodular trace pairing and distinct valuations modulo one give the integral power basis of the uniformizer over it.
Interpolation identifies the trace dual with the basis scaled by \(1/f'(\pi)\), and differentiation of the Eisenstein equation gives \(b_{\mathfrak P}\ge e-1\), also in wild ramification.
The \(ef\) embeddings inducing this prime cost at most \(f b_{\mathfrak P}\log p\).
Summing once in \(K\) gives \(d(\delta_K-\delta_{p\mid J}(K))\) by the norm of the different, without a multiplicity factor from the branches.
An auxiliary order one has normalized valuation at most one, so (4) puts every such contribution in this range.

### Orbit sums and the exponent

The field \(P_\alpha=E_\alpha(\omega)\) is the splitting field of \(U^{\operatorname{ord}\omega}-1\) over \(E_\alpha\).
Its group over \(E_\alpha\) acts freely on \(\Omega\) since any \(\xi\) generates that extension.
Thus \(g_\alpha\mid t\) and the \(t/g_\alpha\) representatives have total field degree \(e_\alpha t\).
For one representative the embeddings \(\iota_v|_{P_\alpha}\circ\sigma\) are distinct and fix the chosen images of the centers.
They realize the entire orbit of ratios with those centers, even if \(\sigma\) has no extension fixing \(E\).
A ratio equal to one excludes its whole orbit.

For each remaining positive finite term, including all those above \(p\mid J\), (4) gives \(k'/e'>v_p(z_\tau)\ge1\).
At most \(e'f'\) orbit embeddings induce the prime, so at most \(mh e'f'\) assignments there cost in total at most \(mh k'\log\mathrm N\mathfrak p\).
Here \(k'\ge2\) gives \(k'\le2(k'-1)\).
At infinity (4) and \(J/B\le1\) give \(\log^+(J/(B|z_\tau|))\le\log^-|\sigma'(u)-1|\) for the corresponding orbit embedding.
The selected embeddings form a subset of all complex embeddings, and summing the nonnegative contributions requires no conjugation invariance of this subset.
The height of \(1/(u-1)\) counts the positive finite orders with their norm weights and exactly these archimedean distances over all embeddings.
Removing one copy per finite zero gives (6) and hence (8), also for \(t=1\) with the full factor \(m\).

The successive power bases for the two centers and \(\omega\) multiply to a rational basis of \(P_\alpha\).
The integral span has finite index in the fractional ideal generated by this basis, whose norm accounts for the finite maxima in C944 v1 (3).
Hadamard's inequality for the embedding rows therefore applies even for nonintegral centers.
The phase powers have modulus one everywhere and both coordinate exponents are at most \(e_\alpha-1\).
Thus \(\delta_{P_\alpha}\le\log(e_\alpha g_\alpha)+2(e_\alpha-1)(h(a_\alpha)+h(b_\alpha))\).
For \(u=s_\alpha/\xi\ne1\) we have \(h(u)\ll qL\), and every prime supporting \(u\) supports at least one center.
The sum of absolute finite orders weighted by log norms and divided by field degree is at most twice the corresponding height, giving \(\rho_{P_\alpha}(u)\ll L\).

Here \(t\le d\) since \(\omega\in k\), and \(t\le T\) since \(\omega^T=1\).
Eventually \(\log d\le2\log q\), so the discriminant bound is \(O(L)\) with the stated uniformity.
For \(W=1+\log t\) and \(Q=q^{1/(C_*+1)}\), we have \(Q/W\to\infty\) and \(1+\log n_{P_\alpha}\ll W\).
The integer \(R=\lceil Q/W\rceil\) eventually satisfies \(4\le R\le2Q/W\).
The three terms of (2.1) are bounded respectively by constant multiples of \(LWQ^{C_*}\), \(LQ^3\) and \(Q^{C_*}(1+L/W^{C_*})\), since \(q=Q^{C_*+1}\).
As \(C_*=32^{18}>3\), (8) and the bounded branch data give exactly (1) after division by \(d\).
The error divided by \(L\) is \(d^{-1/(C_*+1)+o(1)}\) since \(m,T=d^{o(1)}\).
No effective starting index is inferred.
For \(\log J_0=O(L)\), \(J=J_0N\) and \(B=JN+1\) have the required size, divisibility and coprimality.
The relation \(jh(\beta)=o(L)\) follows from \(qh(\beta)=O(L)\) and \(j/q\to0\).
The upper bound uses neither this height restriction nor integrality of \(\beta\).

### Source evidence

I accept the stated input from Nguyen-Dang, *Schinzel's factorization conjecture*, Hexagon 2612.05226v1, Theorem 2.1 on p. 6 with the exponent on p. 10, at the scope of ND26 U001 and R2337.
I checked the cited local source records and the fixed reviews, including the correspondence of their bindings to these uses.
The two U001 files for ND26 and Ser26 and R2334 v1 match the SHA-256 values recorded in R2337.
The estimate applies to every number field and every \(u\ne0,1\) in it, with one prime weight per finite zero of \(u-1\) and with \(R^{C_*}\) multiplying the discriminant term.
In particular it allows height zero and growing ramification.
The small-height range follows from \(\mathcal E_P(u)\le h(u)+\log 2\).
Above the field threshold the auxiliary height bound allows \(H=Rh(u)\) for sufficiently large absolute \(R\).
The two mean estimates then give \(\mathcal E_P(u)<6h(u)/R+40R^3(1+\rho_P(u))\), with the constant part absorbed in the field term.
R2337 checks a sufficient covering bound directly and leaves the original sharper citation in ND26 unchecked.

The Ser26 specialization at `6b1a33c1a32933e35fb9584b09ac00f74f4eea16` uses depth two, two rounds, width \(27\le32\), size \(R^{32}\) and threshold \(R^{32^{18}}((1+\log n_P)^{32^{18}}+\delta_P)\).
One Witt point and the valuation sets precede all tests, so the first decay bounds hold simultaneously for the elimination argument and the second test uses the constant one.
I rely on R2334's comparison of the two intermediate declarations and selected exported expressions, the reported external build and kernel checks, their trusted foundations, export fidelity and correspondence with the pinned release.
The reported axioms are `propext`, `Quot.sound` and `Classical.choice` with the quotient primitives.
Both declarations lie outside the direct challenge targets.
J218 records reference paths and supplies no type check.
I used the existing source inspections without reopening original holdings, reproving Witt vanishing, rebuilding Lean, rerunning the traversal or independently checking the export or kernels.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C944 v21 context](../../claims/Yin_C_G0944_v21.md#origin) | I distinguished the untwisted estimate and the earlier orbit count from the present assertion. |
| [Finding](#finding) | [C944 v21 statement](../../claims/Yin_C_G0944_v21.md#statement) | I checked the hypotheses, uniform bound (1), error and prescribed divisor. |
| [Finding](#finding) | [C944 v21 projection](../../claims/Yin_C_G0944_v21.md#projection) | I checked both eliminations and the degree lower bound (2) over the coordinate field. |
| [Finding](#finding) | [C944 v21 branches](../../claims/Yin_C_G0944_v21.md#branches) | I checked the common parameter, matching, singular orders, radii (3) and independence of the cutoff. |
| [Finding](#finding) | [C944 v21 phase](../../claims/Yin_C_G0944_v21.md#phase) | I checked (4), the constant target and all extensions of a coordinate embedding. |
| [Finding](#finding) | [C944 v21 different](../../claims/Yin_C_G0944_v21.md#different) | I checked (5) and the original field contribution away from the prescribed primes. |
| [Finding](#finding) | [C944 v21 orbits](../../claims/Yin_C_G0944_v21.md#orbits) | I checked (6)–(8), including stabilizers, local degrees and complex multiplicities. |
| [Finding](#finding) | [C944 v21 height](../../claims/Yin_C_G0944_v21.md#height) | I checked the tower basis, support, discriminant, variable parameter and final exponent. |
| [Finding](#finding) | [C944 v21 scope](../../claims/Yin_C_G0944_v21.md#scope) | I checked the stated external reliance, untwisted limit and remaining obligations. |
| [Finding](#finding) | [C944 v17 hypotheses](../../claims/Yin_C_G0944_v17.md#statement) | I identified the generator and phase restrictions of this earlier statement. |
| [Finding](#finding) | [C944 v17 components](../../claims/Yin_C_G0944_v17.md#components) | I checked the Galois orbit and nonconstancy on every factor. |
| [Finding](#finding) | [C944 v17 orders](../../claims/Yin_C_G0944_v17.md#orders) | I checked (2)–(4) in the function field before imposing a character value. |
| [Finding](#finding) | [C944 v17 projection](../../claims/Yin_C_G0944_v17.md#projection) | I checked the integral equations, coefficient sizes and specialization at a nonzero denominator. |
| [Finding](#finding) | [C944 v17 parameter](../../claims/Yin_C_G0944_v17.md#branches) | I checked the monic scaling, simultaneous permutation exponent and Laurent orders. |
| [Finding](#finding) | [C944 v17 recursion](../../claims/Yin_C_G0944_v17.md#series) | I checked separation, heights, the common coefficient field and (5). |
| [Finding](#finding) | [C944 v17 pairing](../../claims/Yin_C_G0944_v17.md#pairing) | I checked simultaneous specialization by the two symmetric products. |
| [Finding](#finding) | [C944 v17 radii](../../claims/Yin_C_G0944_v17.md#cutoff) | I checked (6)–(8) and the choice of scales before evaluating the character. |
| [Finding](#finding) | [C944 v17 count](../../claims/Yin_C_G0944_v17.md#count) | I checked the divided difference and tail estimate for an arbitrary constant target. |
| [Finding](#finding) | [C944 v17 local terms](../../claims/Yin_C_G0944_v17.md#different) | I checked the subtraction in (10) and the original field valuation bound. |
| [Finding](#finding) | [C944 v17 excess](../../claims/Yin_C_G0944_v17.md#excess) | I checked the inverse height identity in the larger phase fields. |
| [Finding](#finding) | [C944 v17 inequality](../../claims/Yin_C_G0944_v17.md#asymmetric) | I checked the normalized estimate before the choice of parameter for bounded fields. |
| [Finding](#finding) | [C944 v17 limits](../../claims/Yin_C_G0944_v17.md#limits) | I checked the scope inherited for the external input. |
| [Finding](#finding) | [C944 v17 decision](../../claims/Yin_C_G0944_v17.md#decision-upper-on-a-plane-curve) | I checked the selected argument sections and their original hypotheses. |
| [Finding](#finding) | [C944 v1 places](../../claims/Yin_C_G0944_v1.md#line) | I checked the local orders, product formula and embedding counts in lines 136–142. |
| [Finding](#finding) | [C944 v1 basis](../../claims/Yin_C_G0944_v1.md#fields) | I checked the fractional ideal and determinant proof of (3) in lines 326–342. |
| [Finding](#finding) | [C901 v618 different](../../claims/Yin_C_G0901_v618.md#basis) | I checked (3) through the unramified lift and the trace dual. |
| [Finding](#finding) | [C901 v621 orbit comparison](../../claims/Yin_C_G0901_v621.md#finite) | I identified the labeled orbit precedent in lines 377–385 and checked the new count directly. |
| [Finding](#finding) | [C901 v622 factor orbit](../../claims/Yin_C_G0901_v622.md#cuts) | I checked the normalized product argument in lines 234–239. |
| [Finding](#finding) | [C944 v8 eliminant](../../claims/Yin_C_G0944_v8.md#kernel) | I checked the Sylvester map and adjugate in lines 150–155. |
| [Finding](#finding) | [C944 v11 continuation](../../claims/Yin_C_G0944_v11.md#branches) | I checked the local integrals and segment matching used for the two lists. |
| [Finding](#finding) | [C901 v624 root heights](../../claims/Yin_C_G0901_v624.md#fields) | I checked normalization by the actual leading coefficient in lines 208–211. |
| [Finding](#finding) | [C901 v624 denominators](../../claims/Yin_C_G0901_v624.md#cutoffs) | I checked finite valuations and archimedean enlargement for bounded data. |
| [Finding](#finding) | [C901 v624 identity](../../claims/Yin_C_G0901_v624.md#excess) | I checked (7) and the field dependence of the inequality following it. |
| [Finding](#finding) | [Smy08 height](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I checked the absolute height, field extension weights, primitive polynomial measure and coefficient bound. |
| [Finding](#finding) | [Hun74 Gauss lemma](../literature/Hun74/readme.md#primitive-products) | I checked the content argument for the integral cofactors. |
| [Finding](#finding) | [Con26g norm](../literature/Con26g/Yin_U001.md#con26g-u001) | I checked the trace convention, Theorem 4.8 and the residue degree weights in the discriminant. |
| [Finding](#finding) | [ND26 local degrees](../literature/ND26/Yin_U002.md#nd26-u002-base-change) | I checked the lifting and degree conventions used for the unramified subfield. |
| [Finding](#finding) | [ND26 trace dual](../literature/ND26/Yin_U002.md#nd26-u002-different) | I checked the lower bound and normalization at each prime. |
| [Finding](#finding) | [ND26 edition](../literature/ND26/readme.md#edition) | I matched the Hexagon version and printed page numbering to the cited evidence. |
| [Finding](#finding) | [ND26 Theorem 2.1](../literature/ND26/Yin_U001.md#nd26-u001) | I matched (2.1) on p. 6 and the exponent on p. 10 to the two normalized sums. |
| [Finding](#finding) | [ND26 local estimates](../literature/ND26/Yin_U001.md#charts) | I checked the single finite step and the mean lower bound. |
| [Finding](#finding) | [ND26 auxiliary height](../literature/ND26/Yin_U001.md#approximation) | I checked the dependence on height, degree and discriminant in the recorded construction. |
| [Finding](#finding) | [ND26 Witt input](../literature/ND26/Yin_U001.md#witt) | I checked the range, width, simultaneous tests and contradiction. |
| [Finding](#finding) | [ND26 elimination](../literature/ND26/Yin_U001.md#auxiliary) | I checked the weight bounds and elimination used in the two tests. |
| [Finding](#finding) | [ND26 uniformity](../literature/ND26/Yin_U001.md#conclusion) | I checked the small and large height cases and the stated evidence limit. |
| [Finding](#finding) | [Ser26 release](../literature/Ser26/readme.md#edition) | I identified the pinned release and both declaration names from the source record. |
| [Finding](#finding) | [Ser26 specialization](../literature/Ser26/Yin_U001.md#ser26-u001) | I checked the scope of the transcription used in ND26. |
| [Finding](#finding) | [Ser26 parameters](../literature/Ser26/Yin_U001.md#parameters) | I checked the degree and discriminant terms for arbitrary fields. |
| [Finding](#finding) | [Ser26 charts](../literature/Ser26/Yin_U001.md#charts) | I checked width, sizes and placewise conditions in the transcription. |
| [Finding](#finding) | [Ser26 tests](../literature/Ser26/Yin_U001.md#chain) | I checked the quantifier order, weights, decay and evaluation at one. |
| [Finding](#finding) | [Ser26 verification](../literature/Ser26/Yin_U001.md#verification) | I checked the scope of the reported external evidence and trusted inputs. |
| [Finding](#finding) | [R2393 prior scope](Yin_R_G2393_v1.md#finding) | I checked only the earlier review's identification of the untwisted estimate. |
| [Finding](#finding) | [R2337 source finding](Yin_R_G2337_v1.md#finding) | I matched its input hashes for both U001 records and R2334. |
| [Finding](#finding) | [R2337 normalizations](Yin_R_G2337_v1.md#statement-and-local-choices) | I checked the finite prime weights and the first mean estimate. |
| [Finding](#finding) | [R2337 covering](Yin_R_G2337_v1.md#simultaneous-approximation-and-the-covering-constant) | I checked the recorded direct bound and the uniform auxiliary height. |
| [Finding](#finding) | [R2337 criterion](Yin_R_G2337_v1.md#the-two-step-input-and-the-polynomial-criterion) | I checked the specialization and simultaneous use of both tests. |
| [Finding](#finding) | [R2337 construction](Yin_R_G2337_v1.md#construction-for-every-sufficiently-large-prime) | I checked the weight budget and use of an arbitrarily large prime. |
| [Finding](#finding) | [R2337 uniformity](Yin_R_G2337_v1.md#uniformity-and-evidence-limits) | I checked the field threshold, absolute constants and scope of reliance. |
| [Finding](#finding) | [R2337 bindings](Yin_R_G2337_v1.md#review-bindings) | I checked which source passages and earlier finding the review binds to (2.1). |
| [Finding](#finding) | [R2334 specialization](Yin_R_G2334_v1.md#finding) | I matched the edition and the hash of the Ser26 record. |
| [Finding](#finding) | [R2334 range](Yin_R_G2334_v1.md#range-and-input-point) | I checked the general number field instance and the input bounds. |
| [Finding](#finding) | [R2334 charts](Yin_R_G2334_v1.md#size-charts-and-local-choices) | I checked the interpretation of size and local norms. |
| [Finding](#finding) | [R2334 tests](Yin_R_G2334_v1.md#the-two-tests) | I checked the point and valuation sets fixed before the polynomial tests. |
| [Finding](#finding) | [R2334 evidence](Yin_R_G2334_v1.md#evidence-for-the-external-theorems) | I checked the reported export comparisons, indirect targets and trust limits. |
| [Finding](#finding) | [R2334 bindings](Yin_R_G2334_v1.md#review-bindings) | I checked the declared scope of the selected source and export comparisons. |
| [Finding](#finding) | [J218 results](../../computations/programs/Yin_J_G0218/readme.md#results) | I compared the two reference paths, identifiers and stated limits with R2334. |
