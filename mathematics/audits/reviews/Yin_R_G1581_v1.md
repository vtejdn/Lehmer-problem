---
author: Yin
---

# Factorization and ordered projected atom masses for a rotated limit

<a id="finding"></a>
## Independent whole-proof finding

**I recommend acceptance of [C0917 v57](../../claims/Yin_C_G0917_v57.md#statement) for the full classification, (20), the exclusion of (21) and the stated divergence test.**
I found no mathematical gap or unresolved external theorem at this scope.
The [selected v56 decision](../../claims/Yin_C_G0917_v56.md#decision-depth-arc-or-independent-atoms) now records the input as proved with [R1580](Yin_R_G1580_v1.md#finding), so there is no outstanding condition on its adoption.
This finding makes no Claim or Task decision.

At 2026-12-13T00:50 UTC I completed this mathematical review as a separate Codex reviewer for Yin, the human record author.
I took no part in proof development or repair and received no proposer discussion, defense or earlier verdict on v57.
I checked the fixed candidate, its hypotheses, the required mathematical passages and the source statements, forming my findings before consulting the corresponding project review findings and bindings.
The target is the complete 12,702-byte text of v57, lines 1–199, SHA-256 `38D7400237328059C6B40AD636B917635CD8A481C30C960711498A3F4C28BAF3`.
The initial v56 input was the 14,313-byte proof text, lines 1–208, SHA-256 `A17645497A056C3326AEC6A8FB2A7F3277B4B13F22FA65FE3A05997F5DEBF8ED`.
After the separate adoption I recovered this digest in memory by omitting the appended assessment and restoring only the former heading on line 203.
The heading change resolves the duplicate scope locator without changing any mathematics.

### The prescribed limit and the factorwise premise

I use the full [v56 hypotheses](../../claims/Yin_C_G0917_v56.md#statement), including positive-power degree preservation, both independent cyclotomic corrections, dyadic \(a_i\to\infty\), \(6a_i m(P_i)\le M_0<(\log 2)/8\), eventual inclusion for each fixed \(\delta>0\) and tightness (8).
The weights \(u_\beta=2a_i\log|\beta|\) occur once per selected exterior label at \(k_i u_\beta\).
Thus the total mass is at most \(M_0/3\), and at most \(k_i\) terms of weight at most \(t/k_i\) give \(\eta_i([0,t])\le t\).
Continuous cutoffs at zero and in the tight tails exclude both endpoint atoms.
Only the resulting limit is projected.
Each fiber is a countable dyadic orbit, so its mass is exactly the sum in lines 17–18, including when a diffuse part is present.
Finiteness leaves only finitely many atoms above each positive threshold, giving the asserted ordering with ties and zero padding, including the empty list.

The [intermediate assertion of v51](../../claims/Yin_C_G0917_v51.md#tightness) applies on the bounded-cost subsequence with this very limit retained through further extraction.
It supplies a nonconstant integral \(Q'\), initial term \(\pm1\), on an ordered finite-rank free abelian group with nondecreasing \(\lambda\).
The late maps \(\nu_i\) preserve any prescribed finite set of strict comparisons.
The zero face has the required integral binomial divisibility.
Reciprocity up to sign, \(m(Q')\le M_0\), almost-sure absence of axis zeros and positive width of every absolute factor hold for this denominator.
The weighted zero counts give symmetric \(U''\) with no atom at zero and \(\omega=U''|_{(0,\infty)}\) vanishes on \((0,\rho)\).
The [comparison (12)](../../claims/Yin_C_G0917_v51.md#transfer) is only above \(\rho\).
If \(\tau=0\), all positive depth mass would have to lie at \(\rho\), impossible at zero by positivity of the total mass and otherwise by (11) since \(m(Q')^2\le M_0^2<1/40\).
For \(0<\tau\le1\), weighting a dilation of \(\sigma\) by \(v\) multiplies the dilation of \(v\,d\sigma=(T_\tau)_*\eta\) by the dilation factor.
The factors \(2^{-j},2^{-j-1}\) sum over \(j\ge0\) to \(2+1=3\), with no effect on \(\pi\).
This gives [v56 (19)](../../claims/Yin_C_G0917_v56.md#projection) with translation by \(+\log_2\tau\), even for infinite first moment of \(\eta\).

I checked why the no-arc hypothesis supplies the line for **every** normalized absolute factor \(H\).
Its derivative in the restriction is \(-(D_\lambda H)_\chi\).
The polynomial \(D_\lambda H\) keeps the last exponent and loses the first, so irreducibility and addition of ordered ranges give coprimality.
The [whole-plane lemma](../../claims/Yin_C_G0917_v36.md#coprime) therefore gives simplicity almost surely.
The two extreme weight sums survive almost surely, and a zero-free restriction would have an affine entire logarithm by the linear real-part upper bound, incompatible with slopes \(0,-w\).
A simple zero persists analytically on an open phase box.
If its real part varies, one can fix its sign and bound the absolute derivative of that real part above and away from zero in one coordinate on a smaller box.
A common interval in the slice ranges then gives a positive lower bound by length from (18), by inverse change of variables, a weight positive throughout the imaginary projection of the disk and symmetry for the negative sign.
Some subinterval lies strictly above \(\rho\).
On a smaller interval bounded away from zero, weighting by \(v\) and applying the injective projection with bounded derivative preserve a positive length lower bound.
Equation (19) would give the forbidden arc.

Consequently each such branch supplies a line of positive probability, with nonzero real part since \(U''(\{0\})=0\).
The association in [v52](../../claims/Yin_C_G0917_v52.md#reflection) uses just this event.
It determines the same real part for all branches of the factor.
A single order-preserving specialization on the finite supports retains the coefficients, and reversing the normalized factors gives monic divisors of a monic integral polynomial after sign normalization.
Thus every coefficient is an algebraic integer.
Galois permutes normalized factors with multiplicities and preserves their supports under conjugation.
Applying the line argument separately to each image gives \(c_g=\log|gb|/w\ne0\) simultaneously off a finite union of null sets.
Neither a finite list of rational classes nor a Galois action on real weights is assumed.

The nonzero integral norm and absence of neutral conjugates give an expanding image of \(b\).
One distinct occurrence per distinct conjugate and the [two-end Jensen bound](../../claims/Yin_C_G0917_v36.md#means) on all factors give \(0<\mu_b\le m(Q')\), with total natural logarithms.
The integral constant term of the minimum is a unit since \(e^{M_0}<2\).
Also \(e^{M_0}<2^{1/8}<5/4\), below the real root of \(X^3-X-1\).
Thus [Smyth's theorem](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) at the expanding image gives reciprocity of the minimum of \(b\).

### Compressed degree, independence and uniformity

The [class products](../../claims/Yin_C_G0345_v61.md#fibers) apply at any positive exterior count, including \(f=1\).
Transitivity gives the common class size \(f\).
Each product is a representative to the power \(f\) times a root of unity, so a torsion quotient of two products would identify their classes.
They form one inverse-stable orbit of units without neutral roots.
Its degree is \(d=[\mathbb Q(b):\mathbb Q]/f=2n\), and its exterior log moduli \(u_i\) sum to \(\mu_b\).
Every original class contributing to \(u_i\) has \(f\) distinct members of log modulus \(u_i/f\).

At bounded degree the monic integral coefficients are bounded by \(e\) times the corresponding binomial coefficients for logarithmic measure at most one.
Finiteness and positivity force \(d\to\infty\) uniformly over all chosen factors as \(M_0\downarrow0\).
The [Voutier bound](../literature/Vou96/Yin_U001.md#height) applies to the nontorsion compressed unit at its own degree.
With \(y=\log d>e\) and \(A=(4M_0)^{-1/3}\), the strict bound \(M_0\ge\mu_b>\tfrac14(\log y/y)^3\) gives \(y>A\log y>A\).
Hence
\[
 \log n>A\log A-\log 2
 =\frac{M_0^{-1/3}}{3\sqrt[3]{4}}\big(\log(1/M_0)-\log4\big)-\log2 .
\]
This gives exactly the strict lower bound required for every indicated \(\theta\) at a threshold depending only on \(\theta\).

In [C0345 v270](../../claims/Yin_C_G0345_v270.md#statement) take the fixed bound \(M=1\).
The [labels](../../claims/Yin_C_G0345_v264.md#labels) are ordinary inverse pairs because a torsion product with a different partner would give a torsion quotient with the inverse.
There are \(d/2\) labels, each with a unique exterior representative.
For a block of size \(l\ge2\) the two independent representatives have joint degree at most \(2dl\).
The [two-height inequality](../literature/AD99/Yin_U001.md#ad99-u001) at height \(\mu_b/d\) has exponent \(2(3(3!)^2-2)=212\).
This gives \(l\gg d/(\log(3d))^{212}\) and at most \(O((\log(3d))^{212})\) blocks in the minimal partition.

I checked the global omission conclusion of [v270](../../claims/Yin_C_G0345_v270.md#rank).
The primitive alternatives and classical exclusion apply to the same compressed labels.
The commutator of the block kernel projects onto each alternating factor by the factorial index bound.
Diagonal links would give equal-stabilizer blocks of size between two and the number of blocks, contradicting the size bound.
Within a block the transitive actions on subsets make all basis-size subsets independent.
An intermediate rank from \(2\) through \(l-2\) would give a projective frame in the smaller of the configuration and its dual fixed pointwise by a three-cycle moving another point.
Thus the internal relation space has dimension at most one.
The perfect lift for a single alternating factor fixes all roots outside its block.
In a global relation the contribution of the chosen block is the negative of the sum outside it, hence invariant under this lift.
Averaging lifts invariants through the quotient by internal relations.
Any internal relation line is fixed pointwise by perfection, so in either case the restricted coefficients form a signed invariant vector.
Their absolute values are constant within the block, making one omission per block sufficient even for relations crossing blocks.

There are at least \(d/4\) groups of exterior roots under complex conjugation.
Discarding every group hit by one omission per block loses at most the number of blocks.
Twice a log is the log of a positive square for a real root or of the conjugate product for a nonreal pair.
Clearing denominators therefore turns a rational dependence into a multiplicative relation on disjoint groups of the remaining representatives.
The rational rank is therefore at least \(d/4-O((\log(3d))^{212})\).
Dividing by \(f\) supplies three independent \(\log|gb|\) for all sufficiently small \(M_0\).
For any two different groups one can instead omit a label outside their union in every block, since each block eventually has more than four labels.
The same argument excludes any rational ratio between the two positive logs.
Each rational class thus has at most two indices, including repetitions from conjugate pairs.
All these thresholds are uniform at the fixed bound one.

### Reflection, six exponentials and the norm

For \(F=gH\) the reflected polynomial on the line \(c_g\) equals \((gb)^{-1}X^{-\gamma_H}F\).
The scalar follows by comparing coefficients at exponent zero, where the reflected coefficient is one.
Comparing at \(-\gamma\) gives
\[
 g(a_{\gamma_H-\gamma})=(gb)\overline{g(a_\gamma)}
                  e^{-2c_g\lambda(\gamma)} .
\]
In particular the complementary coefficient is nonzero.
Conjugation is taken after the embedding.
For \(L_g=\log|gb|\) and \(t=\lambda(\gamma)/w\), both \(e^{L_g}=\sqrt{(gb)\overline{gb}}\) and
\[
 e^{2tL_g}=\frac{(gb)\overline{g(a_\gamma)}}{g(a_{\gamma_H-\gamma})}
\]
are algebraic.
The positive sign in the second exponent comes from dividing by the reflected coefficient.

I resolved the selected private source and checked containment before inspecting the title page and [Wal92, Theorem 1.7, printed p. 1-7, PDF p. 10](../../literature/pdf/Wal92--2016.pdf#page=10).
The file is dated 29 August 2016 and identifies Waldschmidt's IMSc Report 116 (1992).
Its two lists of complex numbers must each be rationally linearly independent and satisfy \(d_{\rm list}\ell>d_{\rm list}+\ell\).
It asserts transcendence of at least one exponential of a cross product.
Use three independent \(L_g\) and the two numbers \(1,2t\).
Irrational \(t\) makes the latter independent, and \(6>5\), contradicting the six algebraic values above.
There is no joint independence requirement and no use of the four exponentials conjecture.
This proves rationality for every support exponent, with endpoints \(0,1\) already rational.

For \(N\) clearing the support denominators, both \(h\) and \(h^{-1}\) are integral by \(h^N=b\) and the unit property.
The integer powers on the support extend as a complex character scaling on the entire lattice via any fixed logarithm of \(h\).
This automorphism preserves absolute irreducibility.
On applying an embedding, the support powers remain integers, so the restriction equals \(F_\chi(s+N\log(gh)/w)\) for any logarithm of \(gh\).
The added real part is \(N\log|gh|/w=c_g\), moving the zeros to real part zero for either sign of \(c_g\).

In the common finite Galois field take the full product \(T\), including repetitions.
Invariance and integrality give integer coefficients, with initial term one.
All weights in the normalized factors are nonnegative, so zero faces multiply and the scaling fixes them.
Writing \(Q'=H C_H\) with the sign and all other occurrences in \(C_H\) gives
\[
 (Q'_0)^D=T_0\prod_g g((C_H)_0).
\]
The second factor is again integral and invariant.
Thus the binomial divisibility of \(Q'_0\) passes to \(T_0\), allowing repetitions.
Almost every character works simultaneously for the finitely many restrictions on the entire right half-plane.
[C0917 v36, assertion 1](../../claims/Yin_C_G0917_v36.md#statement) applies with coprime numerator one.
It needs no boundary integral or small-measure hypothesis on \(T\).
The mean is affine on the open half-plane, nonnegative and tending to zero, hence zero also at the boundary by continuity.
[Boyd, §5, p. 459](../../literature/pdf/Boy81--published.pdf#page=7) then gives the measure-one classification after clearing Laurent monomials, hence binomial divisibility with a possibly new list.

### The actual orbit in the denominator

Writing \(\beta=m\nu>0\) with \(\nu\) primitive gives the factors \(1-\zeta X^\nu\), \(\zeta^m=1\).
They are prime in a basis starting with \(\nu\).
Ordered least exponent zero and initial coefficient one remove both possible Laurent unit ambiguities.
In fact the scaled last coefficient is \(bh^{-N}=1\), forcing \(\zeta=-1\) for the factor equal to \(\widetilde H\).
Thus \(H=1+bX^\nu\), with \(\nu=\gamma_H\) primitive positive.
The proof works for every absolute factor of \(Q'\).

At fixed \(\nu\), distinct factors in this orbit correspond exactly to distinct conjugates of \(b\).
They occur with a common multiplicity.
For \(z=X^\nu\), \(r=[\mathbb Q(b):\mathbb Q]=fd\) and \(p\) the monic minimum of \(-b\), one copy of this orbit gives
\[
 \prod_{b'\in\operatorname{Orb}(b)}(1+b'z)=z^r p(1/z)=p(z),
\]
where the product uses each distinct conjugate of \(b\) over \(\mathbb Q\) once.
Negation commutes with inversion, so the roots of \(p\) form distinct inverse pairs with no neutral root.
This gives even degree, constant one and exact reciprocity.
The polynomial is irreducible over \(\mathbb Q\) and integral, and the primitive change of basis preserves irreducibility over the rational Laurent ring.
Taking all orbits with their multiplicities leaves only the original sign.
The mass calculation must count these \(fd\) distinct factors once each, regardless of stabilizer size in the group of order \(D\).

### Projected mass and the two discarded indices

Haar evaluation at \(\nu\) is uniform on the circle.
For each actual orbit member Jensen gives \((\log|b'|-wv)_+\), also when the circle contains the zero.
The slope jumps from \(-w\) to zero there, so the second derivative contributes \(w\delta_{\log|b'|/w}\) without another \(2\pi\) factor.
All other occurrences contribute nonnegatively.
One copy of the orbit therefore gives at least \(fw\) per exterior class at \(v_i=u_i/(fw)\), also when several classes coincide in depth.
Weighting by \(v_i\) gives exactly \(u_i\) for that class.

All \(v_i>0\) satisfy \(v_i\ge\rho\).
At most two equal \(\rho\), and none do if \(\rho=0\).
For \(v_i>\rho\), (19) on the singleton gives \(u_i\le3\xi(\{\pi(v_i)-\log_2\tau\})\), with the inverse translation on the right.
Equal projected locations force \(u_i/u_k\in 2^{\mathbb Z}\) because the same \(fw\) occurs throughout this orbit.
Hence each atom serves at most two indices.
For small \(M_0\) we have \(n>2\), so discard exactly two, including all transition indices, and bound each by \(\sum_i u_i=\mu_b\le M_0\).
The remaining masses in descending order are bounded termwise by the list with each \(B_j\) repeated twice.
This proves (22), with factor \(M_0^2 3^{n-2}\), even for a finite list or extra diffuse mass.
In particular a shortage of positive atoms would already contradict positivity of the left side.

### Discriminant, constants and divergence

The [earlier paired estimate](../../claims/Yin_C_G0345_v133.md#pair), reviewed in [R0562 v133](Yin_R_G0562_v133.md#strict-descent-galois-obstruction), supplies the method only.
No distinguished positive root, Salem input or solvable group is required here.
In the compressed minimum the map \(x_i\mapsto y_i=1/\bar x_i\) is a bijection from exterior to interior roots by reality, reciprocity and the absence of neutral roots.
It preserves the argument also for negative real roots.
The monic integral separable polynomial has nonzero integer discriminant, so the ordinary Vandermonde has modulus at least one.
All row differences use distinct unchanged interior rows and preserve the determinant.
For \(0\le j<d\),
\[
 |x_i^j-y_i^j|=e^{ju_i}(1-e^{-2ju_i})
       \le 2ju_i e^{ju_i}\le 2du_i e^{du_i},
\]
including zero at \(j=0\).
The interior and difference rows have norms at most \(\sqrt d\) and \(\sqrt d\,2du_i e^{du_i}\), respectively.
Hadamard's inequality follows here by orthogonalizing the complex rows, which preserves the absolute determinant and can only shorten the rows.
It gives
\[
 1\le d^{d/2}(2d)^n e^{d\mu_b}\prod_i u_i
    =(8n^2)^n e^{2n\mu_b}\prod_i u_i .
\]
Thus \(\prod_i u_i\ge(e^{-2M_0}/(8n^2))^n\).
Division by the positive prefactor in (22) gives exactly (20).

Under (21), \(\lceil j/2\rceil\ge j/2\) bounds the mass product by \((4C)^{n-2}/((n-2)!)^2\) for either parity.
Combining the bounds yields
\[
 \frac{e^{-2M_0}}8
 \le M_0^{2/n}(12C)^{1-2/n}
            \frac{n^2}{((n-2)!)^{2/n}} .
\]
For \(q=n-2\), integrating the increasing logarithm bounds \(\log(q!)\) between \(q\log q-q+1\) and that quantity plus \(\log q\).
This also checks the [Stirling estimate](../../ledger/Yin_L_G0449_v1.md#uniform-volume-and-lattice-obstruction) used here, with the last quotient tending to \(e^2\).
Along any putative examples with \(M_0\downarrow0\), \(n\to\infty\) uniformly and \(M_0^{2/n}\le1\) eventually.
Hence \(1/8\le12Ce^2\), impossible for \(0<C<1/(96e^2)\).
Fixing any one admissible \(\theta\) suffices for the threshold depending only on \(C\).
Neither endpoint of the stated strict parameter ranges is needed.

Failure of divergence gives a bounded subsequence since the normalized costs are finite and nonnegative.
Indeed the largest exterior modulus at power \(2a\) exceeds that at \(a\), opposite bases would collide at \(4a\), and cyclotomic corrections cannot remove that disparity.
The differences are nonzero and integral, and choosing both corrections equal to one gives finiteness.
Bounded mass on the compactification gives a further weak limit by [probability compactness](../literature/Wal18/Yin_U001.md#wal18-u001) after extracting the masses and normalizing if their limit is positive.
A zero limiting mass gives the zero measure.
The inherited hypotheses persist and the proposed conditions on every limit contradict the exclusion just proved.
The example \(B_j=cj^{-3/2}\) with \(c>0\) has finite sum but unbounded \(j^2B_j=c\sqrt j\).
It asserts no arithmetic realization.
The test assumes neither finite atom count nor finite span.
It establishes no general decay, tightness or failure of arc domination and does not settle [G0001](../../tasks/Yin_T_G0001_v1.md#contract).

### Evidence and limits

I found adequate source support at the scopes used.
I accept Wal92 Theorem 1.7, the unnumbered theorem of [Vou96 v1, pp. 1 and 3](../../literature/pdf/Vou96--arxiv-v1.pdf#page=3), [Smy71, p. 169](../../literature/pdf/Smy71.pdf#page=1) and Boy81 §5 at statement and application depth after direct inspection.
I used [Den09](../literature/Den09/Yin_U001.md#mahler-measure) and [Smy08](../literature/Smy08/Yin_U001.md#smy08-height-normalization) for Haar probability, Jensen and total measure, and the existing [discriminant convention](../literature/Smy08/Yin_U003.md#smy08-discriminant-separation).
The factorial input agrees with the recorded positive-real DLMF 5.11.1 check in L0449.
I used the prior reviews below for unchanged upstream arguments at their actual scopes, including the separate classical exclusion required by R0562 v270.
I checked the current zero-endpoint clarifications in v51 and v52 and the actual reflection, projection and rank interfaces.
The rational rank lower bound used here is independent of the comparison with algebraic span in v56.
Neither Baker's theorem nor the numerical conclusions (16) and (17) supply the three independent logarithms.
I did not re-audit the original external proofs, repeat every transitive project proof or use a proof assistant.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C0917 v57 statement](../../claims/Yin_C_G0917_v57.md#statement) | Entire fixed statement, inherited conditions, ordering, classification of every factor, quantifiers, (20), exclusion of (21) and divergence. |
| [Finding](#finding) | [v57 independence](../../claims/Yin_C_G0917_v57.md#independence) | Each conjugated factor, torsion classes, rank, uniform degree threshold and at most two indices per rational class. |
| [Finding](#finding) | [v57 rescaling](../../claims/Yin_C_G0917_v57.md#rescaling) | Reflection coefficients, algebraicity, both lists, signs, denominator clearing, irreducibility and translation of zeros. |
| [Finding](#finding) | [v57 factorization](../../claims/Yin_C_G0917_v57.md#factorization) | Integral norm, complementary zero faces, v36 assertion 1, primitive binomials and all actual orbits with multiplicities and sign. |
| [Finding](#finding) | [v57 masses](../../claims/Yin_C_G0917_v57.md#masses) | Jensen, actual conjugate count, slope jumps, depths, inverse translation, transition, repetitions and (22). |
| [Finding](#finding) | [v57 discriminant](../../claims/Yin_C_G0917_v57.md#discriminant) | All pairs and powers, determinant, norms, (20), factorial comparison, limiting constants and strict cutoff. |
| [Finding](#finding) | [v57 limits](../../claims/Yin_C_G0917_v57.md#scope) | Subsequence contradiction and scope of the summable example. |
| [Finding](#finding) | [v56 decision](../../claims/Yin_C_G0917_v56.md#decision-depth-arc-or-independent-atoms) | Selected assessment, R1580 and the unchanged proof after heading maintenance. |
| [Finding](#finding) | [v56 statement](../../claims/Yin_C_G0917_v56.md#statement) | Rotated cost, corrections, window, admissible measures, projection and arc hypothesis. |
| [Finding](#finding) | [v56 projection](../../claims/Yin_C_G0917_v56.md#projection) | Same limit and denominator, (18), (19), open range, factor three and translation. |
| [Finding](#finding) | [v56 variation](../../claims/Yin_C_G0917_v56.md#variation) | Almost-sure simplicity and existence, local branches and the length lower bound. |
| [Finding](#finding) | [v56 fixed lines](../../claims/Yin_C_G0917_v56.md#fixed) | Every normalized absolute factor and every image, common width, nonzero signed line, integrality, measure, unit and reciprocity. |
| [Finding](#finding) | [v56 rank](../../claims/Yin_C_G0917_v56.md#rank) | Compression, lower rational rank and inversion of the degree estimate only. |
| [Finding](#finding) | [v51 data](../../claims/Yin_C_G0917_v51.md#statement) | Full conjugate products, signs, allowed corrections and exterior labels. |
| [Finding](#finding) | [v51 tightness](../../claims/Yin_C_G0917_v51.md#tightness) | Exceptional supersets, bounded masses, compactification, endpoints and prescribed limit under (8). |
| [Finding](#finding) | [v51 denominator](../../claims/Yin_C_G0917_v51.md#denominator) | Ordered group, late maps, nonconstant normalized denominator, zero face, measure, widths, reciprocity and axis exclusion. |
| [Finding](#finding) | [v51 depth measure](../../claims/Yin_C_G0917_v51.md#moments) | Symmetric Borel zero counts, positive mass, exclusion below the transition and (10)–(11) for positivity of the scale. |
| [Finding](#finding) | [v51 comparison](../../claims/Yin_C_G0917_v51.md#transfer) | Both dilations in (12), weighting and strict transition boundary. |
| [Finding](#finding) | [v51 transition](../../claims/Yin_C_G0917_v51.md#conclusion) | Exclusion of zero scale ratio. |
| [Finding](#finding) | [v52 reflection](../../claims/Yin_C_G0917_v52.md#reflection) | Positive-probability event onward, irreducible associates and coefficient normalization. |
| [Finding](#finding) | [v52 arithmetic](../../claims/Yin_C_G0917_v52.md#arithmetic) | Specialization and conjugate occurrences through the reciprocal unit conclusion. |
| [Finding](#finding) | [v36 assertion 1](../../claims/Yin_C_G0917_v36.md#statement) | All ordered lattice and ring hypotheses with numerator one and denominator the full norm. |
| [Finding](#finding) | [v36 coprimality](../../claims/Yin_C_G0917_v36.md#coprime) | Whole-plane simultaneous exclusion for fixed complex pairs. |
| [Finding](#finding) | [v36 zero existence](../../claims/Yin_C_G0917_v36.md#reflection) | Extreme weight sums and the entire logarithm argument only. |
| [Finding](#finding) | [v36 means](../../claims/Yin_C_G0917_v36.md#means) | Two-end bound, additivity and limit at the zero face. |
| [Finding](#finding) | [v36 half-plane](../../claims/Yin_C_G0917_v36.md#half-plane) | Zero-free right half-plane, harmonic mean and integral binomial divisibility. |
| [Finding](#finding) | [C0345 v61](../../claims/Yin_C_G0345_v61.md#fibers) | General class products, exact degree, measure and absence of torsion collisions. |
| [Finding](#finding) | [v264 labels](../../claims/Yin_C_G0345_v264.md#labels) | Inverse pairs after compression and one exterior choice each. |
| [Finding](#finding) | [v264 blocks](../../claims/Yin_C_G0345_v264.md#block) | Pair degree, two heights and exponent 212. |
| [Finding](#finding) | [v270 statement](../../claims/Yin_C_G0345_v270.md#statement) | Fixed measure bound one, block count and independent choices on remaining labels. |
| [Finding](#finding) | [v270 partition](../../claims/Yin_C_G0345_v270.md#partition) | Independent alternating factors on the same compressed partition. |
| [Finding](#finding) | [v270 rank](../../claims/Yin_C_G0345_v270.md#rank) | Global relations, arbitrary omissions and applicability to both rank and four-root tests. |
| [Finding](#finding) | [v133 pairing](../../claims/Yin_C_G0345_v133.md#pair) | Provenance of simultaneous row differences only. |
| [Finding](#finding) | [Wal92](../../literature/pdf/Wal92--2016.pdf#page=10) | Theorem 1.7, printed p. 1-7, 2016 file, strict dimensional condition and actual three-by-two application. |
| [Finding](#finding) | [Vou96](../literature/Vou96/Yin_U001.md#height) | Positive logarithmic measure at compressed degree and strict factor one quarter. |
| [Finding](#finding) | [Smy71](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Strict product threshold for the algebraic integer and exact reciprocity. |
| [Finding](#finding) | [Boy81](../../literature/pdf/Boy81--published.pdf#page=7) | Section 5, printed p. 459, integral measure-one classification in v36. |
| [Finding](#finding) | [Den09](../literature/Den09/Yin_U001.md#mahler-measure) | Natural logs and normalized Jensen including a circle zero. |
| [Finding](#finding) | [Smy08](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Total measure and degree normalization. |
| [Finding](#finding) | [AD99](../literature/AD99/Yin_U001.md#ad99-u001) | Theorem 1.6 at two independent representatives in the block estimate. |
| [Finding](#finding) | [Wal18](../literature/Wal18/Yin_U001.md#wal18-u001) | Probability compactness in Proposition 7.2.4. |
| [Finding](#finding) | [R1580](Yin_R_G1580_v1.md#finding) | Separate independent evidence for the stated v56 input at its exact proof digest. |
| [Finding](#finding) | [R1572](Yin_R_G1572_v1.md#finding) | Earlier v51 coverage of (8), extraction, zero counts, (11), (12) and the transition. |
| [Finding](#finding) | [R1575](Yin_R_G1575_v1.md#finding) | v52 reflection and coefficient argument at their intermediate scope. |
| [Finding](#finding) | [R1558](Yin_R_G1558_v1.md#finding) | v36 coprimality, extreme coefficients, existence of zeros and assertion 1. |
| [Finding](#finding) | [R0562 v61](Yin_R_G0562_v61.md#four-exterior-radii) | General compression at arbitrary positive exterior count. |
| [Finding](#finding) | [R0562 v264](Yin_R_G0562_v264.md#finding) | Labels and uniform two-coordinate bound. |
| [Finding](#finding) | [R0562 v268](Yin_R_G0562_v268.md#finding) | Primitive alternatives and subdirect decomposition underlying v270. |
| [Finding](#finding) | [R0562 v269](Yin_R_G0562_v269.md#finding) | Separate exclusion of all three classical subspace types used in v270. |
| [Finding](#finding) | [R0562 v270](Yin_R_G0562_v270.md#finding) | Partition, signed action and global omission conclusion. |
