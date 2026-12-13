---
author: Yin
---

# Independent review of the height obstruction for signed products of full powers

<a id="finding"></a>
## The lower bounds hold after arbitrary cancellation

At 2026-12-12T16:16 UTC I found the entire argument of [G0147 v206](../../claims/Yin_C_G0147_v206.md#powers) mathematically valid, including (1)–(5) and the applications through the final paragraph.
The inspected SHA-256 was `2ECF32690091A835EC1C61EBD17E9AB1962CA0DD452808DC2C7DD3C15A49A514`.
The estimates apply after arbitrary cancellation for the full multisets in the statement.
They give a sufficient condition for the [unrestricted gap](../../tasks/Yin_T_G0001_v1.md#contract).
The needed upper bound remains open.
This finding makes no adoption or completion decision.

I was the separate reviewing agent for Yin, with no role in developing or repairing the proof.
I received the fixed input and scope without proposer discussion, defenses or prior verdicts on v206.
I formed my findings from the candidate and the necessary mathematical arguments before consulting the project reviews of those arguments.
The comparisons below use their fixed scopes only.
The numerical choices below check the margins in the given proof and make no claim of optimality.

### Reduction, survival and compression

A monic integer polynomial with unit constant term has only algebraic units as roots.
Removing cyclotomic factors preserves the positive total measure and leaves a nonempty multiset.
By [Kronecker's criterion for measure one](../literature/MV226/Yin_U001.md#mv226-kronecker-algorithm), applied to individual minima, every remaining height is positive.
Indeed a zero-height unit would have all its conjugates in the closed disk, with all iterated squarings in a fixed finite box of monic integral polynomials, forcing repetition and torsion.
Each powered list is Galois invariant with integral entries, so its monic polynomial is integral.
No power introduces a zero or torsion root.

With the [Weil normalization](../literature/Smy08/Yin_U001.md#smy08-height-normalization), the conjugates of a power occur with a common fiber size given by the relative degree.
Thus heights scale by the exponent, and summing heights over complete monic factors with repetitions gives total logarithmic measure.
The [pair identity](../../claims/Yin_C_G0147_v199.md#height) follows by integrating twice the maximum of the two logarithms as their sum plus their absolute difference.
The means are the two Mahler measures by [Jensen's formula](../literature/Hay59/Yin_U001.md#hay59-u001), with zero roots removed when necessary and integrable logarithmic singularities even at common circle zeros.

If required, swap both pairs and negate the sequence \((c_e)\) to have \(c_a>0\).
At index \(a\) every copy of \(G_{[a]}\) has the same sign, and all its roots have height \(a\eta\).
Every contribution at \(e>a\) has height at least \(e\eta>a\eta\).
Therefore the full factor survives, even when distinct original factors contribute to the same powered orbit.
This proves \(D\ge1\), \(d\eta\le\mu\) and
\[
 D a\eta\le(\deg A+\deg B)a\eta\le m(A)+m(B)\le2H.
\]
There is no use of a lower bound for the fraction of the original degree that survives.

For \(BU=AV\), each connected component of the closed intervals in [v158](../../claims/Yin_C_G0147_v158.md#linear) gives a separate identity by disjointness of the possible output exponents.
A nonempty component contains both sides since multiplication by either nonzero polynomial is injective.
Translation to minimum exponent zero preserves the ratio and integrality, and each successive gap is at most \(D\).
Thus the new pair has degrees at most \((2K-1)D\) and lengths at most \(K\), also for real \(K\ge2\).
Coprimality and monic division give \(A\mid U,\ B\mid V\) integrally for this pair.
Only the compression argument is needed, including when one reduced member is one.

### Width at the actual degree

I checked [G0345 v186 (1)](../../claims/Yin_C_G0345_v186.md#statement) for the rational annihilator used here.
Write \(N=\deg x,\ m_x=N h_{\rm W}(x)\), let \(W\) be the width after removal of a monomial and put \(L=W h_{\rm W}(x)\).
All conjugates are zeros, so \(W\ge N\).
For \(L\le1\) and \(1\le r\le W\), the distinct conjugates of \(x^r\) have degree \(\delta\) and height \(s=r h_{\rm W}(x)\le L\).
In [G0345 v108 (3)](../../claims/Yin_C_G0345_v108.md#phases) the nonzero integer discriminant is taken on this distinct list.
Writing \(u(v)=v/\max(1,|v|)^2\), reflection gives \(|v-w|\le\max(1,|v|)\max(1,|w|)|1-\overline{u(v)}u(w)|\).
Smoothing costs \(1/\delta\) in the logarithm per ordered unequal pair, and the diagonal costs at most \(\log(1+\delta/2)\) per point since \(1/(1-e^{-2/\delta})\le1+\delta/2\).
Keeping the first squared Fourier sum gives for the reflected mean \(\bar u\)
\[
 e^{-2/\delta}|\bar u|^2
 \le 2s+\frac{1+\log(1+\delta/2)}{\delta}
 \le 2s+2/\sqrt\delta.
\]
Here \(\log(1+\delta/2)\le\sqrt\delta\) follows by differentiation.
Replacing reflected points by phases costs at most \(2s\) in the mean, and restoring the uniform repetitions leaves it unchanged.

For \(\gamma=\operatorname{Norm}_{\mathbb Q(x)/\mathbb Q(x^r)}x\), one has \(\gamma^r=(x^r)^{N/\delta}\).
It is a nontorsion unit of degree \(b'\le\delta\) and measure \(b'm_x/\delta\le m_x\), also for the identity norm.
By [G0855 v2 A](../../claims/Yin_C_G0855_v2.md#statement),
\[
 1/10\le b'\sum_\sigma\log^2|\sigma\gamma|
 \le 4b'm(\gamma)^2\le4\delta m_x^2.
\]
Hence \(\delta^{-1/2}\le\sqrt{40}\,m_x\le\sqrt{40}\,L\).
The absolute phase mean at harmonic \(r\) is at most
\((\mathrm e\sqrt{2+2\sqrt{40}}+2)\sqrt L\le16\sqrt L\).

For the shifted annihilator \(F\) let \(b_0=\sum |c_j(F)|^2\) and \(\rho=\ell(F)^2/b_0\).
Its squared boundary modulus has constant coefficient \(b_0\) and sum of absolute Fourier coefficients at most \(\rho b_0\).
The average of \(|F|^2\) at the conjugate phases is at least \(b_0(1-16(\rho-1)\sqrt L)\).
In the other direction Cauchy's estimate at radius \(1/W\) about each disk point bounds the derivative by \(\mathrm e W\sup_{\mathbb T}|F|\), using polynomial reversal outside the disk.
For an exterior zero use the reversed polynomial at the inverse point and the conjugate phase.
At each conjugate \(x_i\) the radial segment has length \(1-e^{-|\log|x_i||}\) in the chosen orientation.
Bounding by the circle supremum as well gives \(|F(x_i/|x_i|)|^2\le\mathrm e W|\log|x_i||\sup_{\mathbb T}|F|^2\), since \(\min(1,y)^2\le y\) for \(y\ge0\).
Averaging gives at most \(2\mathrm e L\rho b_0\).
Thus \(1\le22\rho\sqrt L\), giving \(L\ge 2^{-9}/\rho^2\), also immediate for \(L>1\).
Since \(\rho\le\#\operatorname{supp} F\le K\) and \(W\le2KD\), (4) holds with \(c_0=2^{-10}\).
In particular it applies at \(\alpha^a\) and at every common root of the compressed pair that is a nontorsion unit.

The quadratic floor here concerns the actual unit degree, without a total-measure gap assumption.
I checked the unconditional part of [the capacity argument](../../claims/Yin_C_G0855_v2.md#argument) and [norm descent](../../claims/Yin_C_G0855_v2.md#raw-p-two-norm-descent).
For power field \(E\) of relative index \(e\) in the original field and \(f=[E:\mathbb Q(\gamma)]\), equal moduli in the [relative norm fibers](../../claims/Yin_C_G0231_v1.md#all-positive-power-existence-descent) multiply the sum of squared radial logarithms by \(e/f\).
The degree is divided by \(ef\), so the squared raw norm is divided by \(f^2\) and each necessary descent strictly lowers degree.
At a nonreciprocal endpoint the raw norm is at least \(2m\ge2\log\theta_0>1/\sqrt{10}\) by [Smyth](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions).
At a reciprocal power-stable endpoint the [modulo-four congruence](../../claims/Yin_C_G0860_v2.md#statement) and the integral coefficients of \(\sqrt{1+4X}\) give an integral germ \(\sqrt{P_2P_4}\).
Simplicity within the two lists and distinct heights across them give nonrationality, so the [shifted Hankel criterion](../../claims/Yin_C_G0858_v1.md#all-place-hankel-budget) supplies infinitely many nonzero integer determinants.
The disk with radial slits contains every branch endpoint and has simply connected exterior on the sphere.
Joukowski gives a single-slit capacity ratio \(\cosh^2(v/2)\), and comparison of the Green function differences on the common exterior bounds the logarithm of the ratio for the union by the sum.
The squared Vandermonde in the coefficient integral on an enclosing level curve gives exponent \(h(h-1)\) for determinant size \(h\), with the contour fixed until after division by \(h^2\) and passage to the limit.
Letting the curves decrease to the hull gives \(0\le\Phi_1(t)\).
Pairing the opposite radial logarithms in (SC14) at \(t=1/N'\) for endpoint degree \(N'\) gives \(10E_2\ge1/(2N')\), hence \(2N'E_2\ge1/10\).
No conditional finite-place gain or concentration hypothesis enters.

### Prime powers and the remaining degree

Let \(p^t\Vert a\).
When \(p^t>T=8H_*K^3/c_0\), the first \(q=p^j>T\) has \(1\le j\le t\) and \(p^{j-1}\le T\).
At \(x=\alpha^{a/q}\), the upper bound \(D h_{\rm W}(x)\le2H/q<c_0/K^3\) excludes a zero of \(U\) by (4).
This uses the compressed presentation, whose extraneous factors need not be known.

The [powering map](../../claims/Yin_C_G0904_v244.md#digits) has integral coordinate polynomials of the form \(u_i^p+pR_i(u)\) by symmetric functions modulo \(p\).
It fixes integer vectors modulo \(p\) and raises precision \(p^k\) to \(p^{k+1}\) for \(k\ge1\) by the binomial expansion, also at two.
Starting at the prime-to-\(p\) part of each exponent proves [G0911 (3)](../../claims/Yin_C_G0911_v1.md#digits) with repetitions.
From \(a/q\) to \(a\) the successive precision exponents are \(t-j+1,\ldots,t\).
As \(G_{[a/q]}(x)=0\) and \(G_{[a]}\mid U\), this gives \(0\ne U(x)\in p^{t-j+1}\mathcal O_{\mathbb Q(x)}\).
For \(n_x=[\mathbb Q(x):\mathbb Q]\) its norm has absolute value at least \(p^{(t-j+1)n_x}\).
At each embedding the upper bound is \(K\max(1,|\sigma x|)^{2KD}\), so
\[
 (t-j+1)\log p\le\log K+4KH/q<\log K+c_0/(2K^2)\le\log K+1.
\]
Multiplication by the bound on \(p^{j-1}\) gives \(p^t\le(8\mathrm e/c_0)H_*K^4\le 2^{15}H_*K^4\), also for \(p^t\le T\).
There is no loss depending on \(p\), \(n_x\) or the number of primes.

For a concrete check take \(G=z^4-5z^2+1\).
It has no rational root, and a monic quadratic factorization would require equal constant terms \(\pm1\) and an integer square equal to \(3\) or \(7\).
Its roots are nontorsion and \(G_{[2]}=(z^2-5z+1)^2\).
For \(P_0=\prod_{i=0}^{k-1}G_{[2^i]}\), \(k\ge2\), and only \(c_2=1,\ c_4=-1\) active, all intermediate factors cancel, leaving \(G_{[2]}/G_{[2^{k+1}]}\) with disjoint heights.
Multiplying both members by \(G\) makes evaluation at \(\alpha^{a/2}=\alpha\) vanish on both sides.
This illustrates the need to exclude such zeros before taking norms.

At a nonzero root of order at least the number of terms \(s\), the first \(s\) Euler derivatives starting at order zero give an invertible Vandermonde matrix on the exponents times a vector of nonzero term values, an impossibility.
Thus each reduced multiplicity is \(<K\) by divisibility.
For every real \(Y\ge1\) the roots of height at most \(Y\eta\) come from at most \(\lfloor Y\rfloor\) indices and give at most \(d\lfloor Y\rfloor\) distinct values across the coprime pair.
The remaining multiplicity is at most \(2H/(Y\eta)\) by (3).
Hence \(D\le KdY+2H/(Y\eta)\).
Multiplication by \(\eta\), (4) at \(\alpha^a\) and \(d\eta\le\mu\) give both sides of (5).
For \(Y=4H_*K^3a/c_0\) the high part contributes at most \(c_0/(2K^3a)\) to the bound on \(D\eta\).
Therefore
\[
 \mu\ge\frac{c_0^2}{8H_*K^7a^2}=\frac{2^{-23}}{H_*K^7a^2}.
\]
This never estimates the cancelled mass or the coefficients \(c_e\) from above.

### Uniform presentation length and the three exponentials

I checked [v203](../../claims/Yin_C_G0147_v203.md#estimate) at normalized arclength for arbitrary nonzero integral pairs.
For the [common denominator](../../claims/Yin_C_G0147_v199.md#separation), the maximum of the boundary logarithms is even and integrable.
Reflection of inside roots and the radial \(L^2\) logarithm series for boundary roots give the Poisson majorant.
Exponentiating the analytic extension yields a zero-free function with real coefficients and constant \(e^H\).
The two divided series have combined squared coefficient mass at most two by disk boundedness and Parseval.
If \(AX+BY\ne0\) for integer polynomials \(X,Y\), its first nonzero coefficient is an integer of modulus at least one, so division gives separation \(e^{-H}\).

In [the box construction](../../claims/Yin_C_G0147_v203.md#shifts), put \(D_0=\lceil2/\epsilon\rceil,\ J_0=2D_0+2\).
Covering each doubled coordinate interval by two translates bounds total growth by \(2^{D_0}<(3/2)^{J_0}\), even with collisions in the image.
An offending translate \(x-S\) misses the current inner box since adding \(S\) to that box lands in the exceptional set.
Adjoining \(x\) and enlarging the coordinate bound by a factor of \(2J_0+1\) retain the new set and all old ones.
Each addition costs disjoint mass \(>\epsilon\), so there are at most \(D_0\) additions.
The final bound is \(\log|S|\le2D_0^2\log(11D_0)\), and a common translation permits nonnegative shifts.

For [rounding](../../claims/Yin_C_G0147_v203.md#rounding) use \(q'=e^{-H}/4,\ M=\lceil e^{64H_*}\rceil,\ R=M/q'\) and \(\epsilon=2^{-20}R^{-8}\).
The [digit moments](../../claims/Yin_C_G0147_v199.md#entropy) follow by independence and centering, with fourth moment at most \(3M^4v^2\) for squared weight sum \(v\).
On a nonzero rounded value the unscaled modulus is at least \(q'/2\), so the rounded second moment is at most both \(4R^2v\) and \(48R^4v^2\).
Comparison with normalized masses proportional to \(e^{-t j^2}\) at \(t=R^{-2}\) and \(t=\log(1+v^{-2})\) bounds entropy by both \(\log R+10\) and \(256R^4v^{3/2}\).
Indeed the sums of comparison weights are at most \(1+\sqrt\pi R\) and \(1+2v^2\), and \(\sqrt v\log(1+v^{-2})\le3\) for \(0<v\le2\).
Zero mass gives zero entropy.

There are only finitely many inputs and the coefficients for each tend to zero, so the union of rounded supports is finite.
The coordinate masses sum to at most \(2|S|\).
Outside the exceptional set each is at most \(\epsilon\), giving total entropy cost at most \(|S|/2\) there.
By subadditivity the joint entropy per shift is at most
\(\tfrac32(\log R+10)+1/2<2\log(2M+1)\).
A collision gives a difference of the two series combinations with coefficient moduli at most \(q'<e^{-H}\), hence an exact relation with both entries nonzero.
For digit differences \(X',Y'\) the relation \(AX'+BY'=0\) gives the pair \((-Y',X')\).
The presentation lengths are at most \(2M|S|\).
Since \(\log R\le67H_*\) and \(\log(1/\epsilon)\le550H_*\),
\[
 \log(2M|S|)\le66H_*+18e^{1100H_*}(\log33+550H_*)\le e^{1120H_*}.
\]
This uses neither a degree cutoff nor the second-moment conclusion about the logarithm in v203.

Take \(K=\exp(\exp(1120H_*))\), \(B_0=\log K\) and \(J=\lceil2^{15}H_*K^4\rceil\).
Each exact prime power of \(a\) occurs as a factor of \(J!\), and the powers for different primes are coprime.
Thus \(a\mid J!\), including \(a=1\).
Since \(\log J\le5B_0\), (2) gives
\[
 \log\max(a,1/\mu)
 \le23\log2+\log H_*+7B_0+2J\log J
 \le20B_0 e^{5B_0}\le e^{6B_0}\le\exp(\exp(1200H_*)).
\]
This verifies (1) with an absolute constant.

Divergence is uniform over the choices of coefficients.
For fixed \(P\) even the minimum exists.
If \(b\) is the last active exponent and \(\xi\) the largest original root height, a root of height \(b\xi\) survives by the reversed height comparison, so \(b\xi\le2H\).
On a bounded height sublevel only finitely many powered roots can occur and \(D\le2H/\eta\).
There are therefore finitely many reduced pairs there, and \(c_1=1\) alone supplies a nonempty sublevel.

### Corrections, centering and single powers

The [removal result](../../claims/Yin_C_G0147_v200.md#removal) applies because \(A,B\) are coprime monic polynomials without zero or torsion roots, allowing either to be one.
The corrected pair may share arbitrary cyclotomic factors.
I checked the qualitative presentation argument in v199 as well.
Its sumset growth bound follows from polynomial growth in the number of additions for a fixed number of generators.
Fixing the digit size first, then the small energy allowance and successive thresholds, gives a band of that small energy by disjointness.
The linear entropy bound off the enlarged shift set leaves a strict deficit.
The discarded tail costs at most \(4M|S|t_{j+1}<e^{-H}/2\) per coefficient in that argument, so the rounded collision is exact.
Here \(H\) in the presentation argument is the supplied bound on the corrected height.

In [the common-factor descent](../../claims/Yin_C_G0147_v154.md#descent) bounded integral length permits only finitely many starting coefficient lists.
Coprime multivariate residuals have no common geometric hypersurface, since the product of the distinct normalized conjugates of such a factor would divide both over the rationals.
A shared nontorsion root after specialization therefore gives a point on a component over \(\overline{\mathbb Q}\) of codimension at least two.
I checked and accept [Bombieri–Masser–Zannier, Theorem 4.1, pp. 20–21](../../literature/pdf/BMZ07.pdf#page=20) at statement and applicability depth.
With all twists one, its bounded character gives an integral relation on the exponents by infinite order.
Passing both original forms through the quotient by the primitive relation preserves their nonzero specializations.
Rank drops with finite branching, and in rank one a Laurent Bézout identity survives substitution.
Thus the terminal residuals have uniformly bounded length and no common nontorsion root.
At each nontorsion point their orders have minimum zero and prescribed difference, hence equal those of \(A,B\).
Removing monomials and dividing by the nonzero integer leading coefficients gives monic cyclotomic multiples of \(A,B\) without increasing length.

For the [whole torsion divisor](../../claims/Yin_C_G0147_v126.md#torsion) only the rational case is needed.
In [the minimal-relation proof](../../claims/Yin_C_G0262_v2.md#minimal-vanishing-order), grouping a minimal block by prime-power residues rules out a squared prime in the ratio order by degree \(p\) independence.
For a remaining prime, degree \(p-1\) forces all \(p\) groups to be occupied, so \(p\) is at most the block size.
Thus only boundedly many partitions and ratios occur for fixed support.
Each consistent system of power equations has solution set a translate of the group of roots of unity of order dividing the gcd of the nonzero differences.
Intersections for successive Euler derivatives detect multiplicity layers through order \(s-1\) for \(s\) terms, and inclusion–exclusion gives a bounded signed binomial count, also for the empty divisor.
Monic normalization changes no modulus.
All rotated binomials have the same finite logarithmic \(L^1\) norm.
For either short multiple \(T\), nonnegative measure gives \(\|\log|T|\|_1\le 2\log\ell(T)\).
Subtracting the signed binomial logarithms bounds the two uncorrected norms separately.
Their sum bounds \(H\).
This gives qualitative control without substituting corrected height into (1).
The powered torsion part of the full \(P\) remains a product of complete cyclotomic orbits with multiplicities.

For \(f=\log|AC_+/(BC_-)|\) one has
\[
 |w|\le |m(A)-m(B)|+\|f-w\|_1,\qquad
 2h(AC_+,BC_-)=m(A)+m(B)+\|f\|_1.
\]
Thus the centering implication uses the stated bound on the sum of measures.
For \(F=P_{0,[b]}\), take \(A=F,\ B=1,\ a=b\).
Then \(m(F)=b\mu\) and \(H=\int\log^+|F|\,d\nu\) diverges as \(b\to\infty\) by (1).
If the corrected centered infima had a bounded subsequence, choices within one of each infimum and bounded \(b\mu\) would bound \(H\) there, a contradiction.

For [sampling](../../claims/Yin_C_G0147_v202.md#grid), \(F\) still has degree \(d\) and has no grid zero.
The upper estimate follows by averaging the root-product inequality for \(F+y\) over circle \(y\), using Jensen and subtracting the logarithm from a common upper bound before interchanging integrals.
For the reverse direction, let \(g=2\pi/n\) and \(\Delta\) be the angular distance to a root direction.
The positive interpolation error of a linear-factor logarithm is bounded by \(\log(1+\pi g/\Delta)\) for \(0<\Delta\le2g\).
Farther away the second derivative on the cell is bounded by \(6\pi^2/\Delta^2\), with interpolation error at most \(g^2/8\) times that bound.
The two integrated errors total at most
\[
 \frac g\pi\int_0^2\log(1+\pi/u)\,du+\frac{3\pi g}{8}<20/n
\]
per root, uniformly up to the circle.
For \(\log|F|\) the opposite positive error adds \(m(F)-V_n(F)\) to the first integrated positive error.
Taking the maximum with zero uses convexity at the endpoints, and \(V_n(F)\ge0\) by the nonzero integral resultant.
For dyadic \(n\), \(z^n+1=\Phi_{2n}\), so all grid points form one orbit.
The value is integral and all conjugates occur equally often, including a possible degree drop.
Thus [the orbit identity](../../claims/Yin_C_G0147_v202.md#equivalence) gives
\[
 H-b\mu-20d/n\le h_{\rm W}(F(\zeta_{2n}))\le H+(d/n)\log2 .
\]
This proves uniform divergence for every such \(n\ge d\).
For irreducible \(P\), heights \(e\mu/d\) separate the indices, so \(m(A)+m(B)=\mu\sum_e e|c_e|\).
This sum of measures is at most twice the corrected height, and removal followed by (1) bounds \(1/\mu\).
The resulting weight bound uses irreducibility.

### Scope of the unrestricted implication

If the gap fails, take nonzero integer polynomials with \(m(P)\to0^+\), eventually satisfying \(0<m(P)<\log2\).
After removal of zero roots the scalar content and each primitive factor's absolute leading and constant coefficients are bounded by \(M(P)<2\).
They must all have modulus one.
Some irreducible factor has positive measure at most \(m(P)\), giving the required sequence of monic nontorsion unit minima after sign normalization.
No reciprocity or degree-preserving descent is required here.
On every such sequence (1) forces \(\log\log\log(1/\mu)\le1200(1+H)\) eventually.
The proposed condition on every such sequence would give a subsequence contradicting this inequality, since \(\log\log\log(1/\mu)\to\infty\).
The bounded corrected alternative suffices by removal.
A gap precludes the sequences entirely.
The proof supplies neither the required choices with small height nor a sequence disproving the gap.

### Sources and prior coverage

The normalization agrees with [Smy08, pp. 322–323, (1)–(5)](../literature/Smy08/Yin_U001.md#smy08-height-normalization) and [Haar probability](../literature/Den09/Yin_U001.md#mahler-measure).
I checked the retained [Dim19, Lemma 2.1, Proposition 2.2 and §§3–4](../../literature/pdf/Dim19.pdf#page=3), pp. 3–4 and 12–15, for the reversed congruence, square root, capacity normalization and determinant comparison.
I also checked [BNZ22, Corollary 2.3](../../literature/pdf/BNZ22.pdf#page=5), pp. 5–6, on \((F-F(0))/x\) for the integral germ above, and [Smy71, p. 169](../../literature/pdf/Smy71.pdf#page=1) for the nonreciprocal endpoint.
I accept these established inputs at the indicated statements and applications.
I did not re-audit entire external proofs or perform proof-assistant verification.

There is one attribution to carry forward.
The v206 link through G0911 and G0904 proves the congruence locally but omits the identification already recorded in [G0345 v206](../../claims/Yin_C_G0345_v206.md#congruence).
I checked [Mazur and Petrenko, Theorem 1.1(i)–(ii), pp. 184–187](../../literature/pdf/MP10.pdf#page=2), including Theorem 2.5 and Proposition 2.6.
For \(k=p^u k_0\) with \(p\nmid k_0\), use the integral companion matrix of \(G_{[k_0]}\) and their exponent parameter \(u+1\).
This gives exactly \(G_{[pk]}\equiv G_{[k]}\pmod{p^{u+1}}\).
The rational torsion ratio bound is Mann's Theorem 1 as stated [before Lemma 1 by Evertse](../../literature/pdf/Eve99.pdf#page=3), with the [local attribution](../../claims/Yin_C_G0345_v204.md#orders) and the separate local proof above.
I did not inspect Mann's original article.
These identifications supply attribution without adding an unresolved proof premise.

I compared the binding rows and relevant reasoning in [R1473](Yin_R_G1473_v1.md#finding) and [R1480](Yin_R_G1480_v1.md#finding) for the pair estimates, [R1412](Yin_R_G1412_v1.md#finding) for compression, [R562 v186](Yin_R_G0562_v186.md#quadratic-divisor) and [R1086](Yin_R_G1086_v1.md#raw-p2-whole) for width and the raw floor, and [R1126](Yin_R_G1126_v1.md#finding) for powering and unit extraction.
The arclength restriction in R1480 is explicit here.
For removal and sampling I compared [R1474](Yin_R_G1474_v1.md#finding), [R1408](Yin_R_G1408_v1.md#finding), [R1379](Yin_R_G1379_v1.md#finding) and [R1478](Yin_R_G1478_v1.md#finding).
These checks concern only the invoked parts of the fixed arguments.
I found no cycle or missing mathematical input.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Reduced quotient](../../claims/Yin_C_G0147_v206.md#powers) | Entire statement, full multisets, arbitrary cancellation, all quantifiers and absolute constants of (1) and (2), and uniform divergence of the minimum. |
| [Finding](#finding) | [Least height](../../claims/Yin_C_G0147_v206.md#least) | Complete proof of survival, (3), compression, divisibility and (4) for either compressed member. |
| [Finding](#finding) | [Backward evaluation](../../claims/Yin_C_G0147_v206.md#backwards) | All primes, threshold choice, nonvanishing despite common factors, precision, norm and first bound in (2). |
| [Finding](#finding) | [Remaining degrees](../../claims/Yin_C_G0147_v206.md#counts) | Multiplicities, both height ranges for real cutoffs, (5), second bound in (2), factorial argument and (1). |
| [Finding](#finding) | [Corrections and powers](../../claims/Yin_C_G0147_v206.md#corrections) | Entire statement and proof for arbitrary cyclotomic products, full input, real centers, infima, single powers, every specified grid and the irreducible weight. |
| [Finding](#finding) | [Unrestricted implication](../../claims/Yin_C_G0147_v206.md#alternative) | Both sufficient subsequence conditions, integer-polynomial reduction, converse exclusion and missing upper bound. |
| [Finding](#finding) | [Height](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Total measure, absolute height of integral values and embedding multiplicities. |
| [Finding](#finding) | [Kronecker](../literature/MV226/Yin_U001.md#mv226-kronecker-algorithm) | Positive height for every remaining unit orbit. |
| [Finding](#finding) | [Pair estimate](../../claims/Yin_C_G0147_v199.md#height) | Identity (1) and qualitative presentation (2) for the corrected pair. |
| [Finding](#finding) | [Analytic denominator](../../claims/Yin_C_G0147_v199.md#separation) | Haar majorization, reality, energy and integer separation. |
| [Finding](#finding) | [Digits](../../claims/Yin_C_G0147_v199.md#entropy) | Moment and entropy bounds in the two presentation arguments. |
| [Finding](#finding) | [Band](../../claims/Yin_C_G0147_v199.md#supports) | Degree-independent shifts and threshold order for removal. |
| [Finding](#finding) | [Exact relation](../../claims/Yin_C_G0147_v199.md#collision) | Joint entropy and tail restoration for removal. |
| [Finding](#finding) | [Compression](../../claims/Yin_C_G0147_v158.md#linear) | Component restriction and translation alone, including constant reduced members. |
| [Finding](#finding) | [Width](../../claims/Yin_C_G0345_v186.md#statement) | Equation (1) for rational annihilators of any nontorsion algebraic unit. |
| [Finding](#finding) | [Powered phases](../../claims/Yin_C_G0345_v186.md#primitive-phase) | Distinct degrees, ordinary norms, diagonal cost and repetitions. |
| [Finding](#finding) | [Radial comparison](../../claims/Yin_C_G0345_v186.md#radial) | Scalar derivative, exterior reversal and clipped squared average. |
| [Finding](#finding) | [Fourier bound](../../claims/Yin_C_G0345_v186.md#comparison) | Autocorrelation normalization through the scalar width bound. |
| [Finding](#finding) | [Energy](../../claims/Yin_C_G0345_v108.md#phases) | Inequality (3) at the first harmonic on the distinct powered conjugates. |
| [Finding](#finding) | [Norm](../../claims/Yin_C_G0231_v1.md#all-positive-power-existence-descent) | Ordinary norm, equal fibers, smaller degree and measure. |
| [Finding](#finding) | [Quadratic floor](../../claims/Yin_C_G0855_v2.md#statement) | Part A for nontorsion units at their actual degrees. |
| [Finding](#finding) | [Reciprocal endpoint](../../claims/Yin_C_G0855_v2.md#argument) | Unconditional integral germ, capacity comparison and (SC15) only. |
| [Finding](#finding) | [Descent](../../claims/Yin_C_G0855_v2.md#raw-p-two-norm-descent) | Unit descent and both endpoints through (SC20). |
| [Finding](#finding) | [Full powers](../../claims/Yin_C_G0911_v1.md#digits) | Congruence (3) for general monic integral input and reduction below log two through unit extraction only. |
| [Finding](#finding) | [Contraction](../../claims/Yin_C_G0904_v244.md#digits) | Universal coefficient congruence and iteration at every prime. |
| [Finding](#finding) | [Known congruence](../../claims/Yin_C_G0345_v206.md#congruence) | Attribution to Mazur and Petrenko for companion matrices. |
| [Finding](#finding) | [Quantitative estimate](../../claims/Yin_C_G0147_v203.md#estimate) | Length bound in (1) with normalized arclength. |
| [Finding](#finding) | [Translates](../../claims/Yin_C_G0147_v203.md#shifts) | Box covering, disjoint mass and cardinalities. |
| [Finding](#finding) | [Rounding](../../claims/Yin_C_G0147_v203.md#rounding) | Full output, entropy deficit and double exponential length. |
| [Finding](#finding) | [Removal](../../claims/Yin_C_G0147_v200.md#removal) | Both logarithmic norms for the reduced nontorsion parts with unrestricted corrections. |
| [Finding](#finding) | [Residual pair](../../claims/Yin_C_G0147_v154.md#descent) | Through the short specialized pair without common nontorsion zeros. |
| [Finding](#finding) | [Bounded character](../../claims/Yin_C_G0345_v236.md#source) | BMZ07 Theorem 4.1 on geometric components with trivial twists. |
| [Finding](#finding) | [Torsion divisor](../../claims/Yin_C_G0147_v126.md#torsion) | Rational sparse input, complete multiplicities and signed binomial count. |
| [Finding](#finding) | [Rational blocks](../../claims/Yin_C_G0262_v2.md#minimal-vanishing-order) | Ratio orders for minimal rational relations. |
| [Finding](#finding) | [Grid](../../claims/Yin_C_G0147_v202.md#grid) | Both inequalities of (1) with second polynomial one and nonzero integral resultant. |
| [Finding](#finding) | [Interpolation](../../claims/Yin_C_G0147_v202.md#interpolation) | Uniform one-sided error, sign change and taking the positive part. |
| [Finding](#finding) | [Single orbit](../../claims/Yin_C_G0147_v202.md#equivalence) | Height identity for every dyadic grid of the stated size. |
| [Finding](#finding) | [Primitive mean](../../claims/Yin_C_G0147_v21.md#spectrum) | Equation (1) for the integral evaluation at a primitive root. |
