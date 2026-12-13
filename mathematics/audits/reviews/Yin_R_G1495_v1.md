---
author: Yin
---

# Independent review of the finite precision window for Frobenius graphs

<a id="finding"></a>
## Whole-proof finding for G0926 v3

**The complete proof supports adoption of [Yin C G0926 v3](../../claims/Yin_C_G0926_v3.md#statement) at its stated scope.**
I found no gap in (1)–(7), (16), the two interval specializations or the Salem counterexample.
Fix \(p\) and \(M_0>0\), and assume squarefree reduction at \(p\), \(0<\mu\le M_0\) and \(d\ge d_0(p,M_0)\).
In the stated covolume-one embedding metric, (1) guarantees a rational lift of \(\sigma\) saving a fraction asymptotic to \(1/(2d)\) of the log precision at some \(d^2<k\le d^3\).
The additive saving is unbounded on the indicated Salem orders.
The proof gives neither a fixed positive fraction as \(d\to\infty\) nor a contradiction on a shrinking sequence at bounded \(a\mu\).

At 2026-12-12T18:45 UTC I reached this finding as an independent Codex reviewer for Sheng Yin on the working file with SHA-256 `646DB243FEC0B8A182F643E873F8EBF07C97857F50B18C53661724EE88A40D0C`.
I had no role in proof development and received no proposer discussion, defense or development account.
I worked from the fixed text, the review request, the contracts and the mathematical and source inputs, forming my findings on the proof and its premises before comparing the project reviews below.
This is a mathematical review of that revision only, with no assessment selection, Task completion or proof-assistant verification.

### Metric, local order and indices

Let \(V\) be the matrix of all \(d\) embeddings of the power basis.
Conjugate rows pair off, so \(V^*V\) is real and the Gram determinant is \(\det(\Delta^{-1/d}V^*V)=\Delta^{-1}|\det V|^2=1\).
Thus the complex pairs already carry both weights.
The scaled embedding map is unitary on complexification and diagonalizes \(T\).
The unit constant term of \(P\) gives \(T^{-1}L=L\), and \(\mathbb Q[T]=K\) acts simply on \(K\).
Hence the expansion is \(\sum_\tau\log^+|\tau\alpha|=\mu\), with no division by \(d\).
For \(A\) rational, clearing denominators gives \(D_A\) full rank and volume \([L:D_A]\).
The graph map has Gram operator \(\mathrm{Id}+A^*A\), giving the stated Jacobian and the single index contribution to \(dH_g\).

In the finite free complete algebra \(L_p=\mathbb Z_p[t]/(P)\), the residue of \(\alpha^p\) is a root with invertible derivative in every field factor.
Newton correction squares the error ideal and the difference quotient of two lifts in that residue is a unit.
Thus substitution of the unique lifted root defines \(\sigma\), invertible since its reduction is bijective.
This verifies precisely the part of [C0241](../../claims/Yin_C_G0241_v1.md#direct-etale-frobenius-lift) needed here.
For a difference divisible by \(p^s\) with \(s\ge1\), the intermediate binomial terms in the difference of \(p\)-th powers contain \(p^{s+1}\) and the last contains \(p^{ps}\), with \(ps\ge s+1\) even at \(p=2,s=1\).
Starting at precision one and iterating \(k-1\) times proves the power congruence, including \(k=1\).
Consequently \(A\equiv\sigma\bmod q\) gives a local isomorphism satisfying \(AT^a\equiv T^{pa}A\bmod q\), with no global field automorphism assumed.

### Ranks at successive precisions

Varying \(y\in L\) gives all of \(L_p/p^kL_p\), hence \(\operatorname{vol}\Gamma_k=p^{kd}\) and mean slope \(k\ell/2\).
Every \(x\in L\) admits a matching \(y\), so the image in \(B/pB\) for \(k\ge1\) is the entire graph of \(\bar\sigma\), of dimension \(d\).
For \(J_j=\Gamma_j\cap W\), the kernel of reduction on \(J_k\) is exactly \(pJ_{k-1}\), since \(W\) is rational and division by \(p\) removes one digit.
Its index in \(J_k\) is \(p^r\exp(l_{k-1}(W)-l_k(W))\), proving (2), also at the endpoints and with \(\Gamma_0=B\).

Write \(P_j(r)=rj\ell/2-B_j(r)\) for the polygon ordinate.
At a current vertex \(W=W_{k,r}\), (2) reads
\[
 \ell(\rho_k(W)-r/2)=B_k(r)-B_{k-1}(r)+l_{k-1}(W)-P_{k-1}(r).
\]
The last difference is nonnegative, regardless of the previous vertex ranks.
In a forward comparison the error would be \(-[l_{k+1}(W)-P_{k+1}(r)]\) for \(\rho_{k+1}\), which can drop by inclusion.
Indeed for an integral matrix \(A_0\equiv\sigma+p^k\mathrm{Id}\bmod p^{k+1}\) its rational graph has residue ranks \(d,0\) at \(k,k+1\), since the extra digit forces \(x\equiv0\bmod pL\).
This illustrates the rank change for a fixed plane without claiming it is a vertex.
Weighting the backward comparison by the nonnegative gaps and summing by parts gives \(\sum_i b_{k,i}(b_{k,i}-b_{k-1,i})\), since both centered sums end at zero.
Polarization gives the positive squared increment and the factor \(1/2\) in (3).
Zero gaps contribute nothing, including for a single segment.

### Both sides of the graph comparison

At fixed rank, bounded integral exterior vectors give attained volume minima after saturation.
Orthogonal projection off one plane contracts the quotient of another by the intersection, and saturating the sum can only lower its volume.
This proves submodularity of log volume.
Subtracting a multiple of rank with coefficient between the adjacent slopes singles out the vertex rank.
Sum and intersection of minimizers remain minimizers, giving uniqueness, and comparison at two increasing coefficients gives nesting by testing the intersection at the first and the sum at the second.
The preimage of a sublattice of a graded piece contains the preceding vertex lattice.
Subtracting that vertex's ordinate from the polygon bound on the preimage gives the semistability bound in the quotient metric.
For the vertex chain in v3, put \(z_i=\rho_i-r_i/2\).
Since \(z_0=z_t=0\), summing \(\lambda_i(z_i-z_{i-1})\) gives \(-F_k\).
Half the total rise is \(dk\ell/2\), so the weighted sum of the residue increments is \(dk\ell/2-F_k\).

The intersections of an admissible graph with the vertices are intersections of rational spaces with \(B\), hence primitive in \(B\).
Their ranks \(h_i\) survive modulo \(pB\) and satisfy \(h_i\le\rho_i\), with equality at the endpoints.
On each graph quotient, projection perpendicular to the preceding vertex has trivial kernel since the graph lattice in that vertex has already been divided out.
This map contracts volume because the space projected off contains the real span of that kernel before division.
Its image is a sublattice of the graded piece, so the original quotient has log volume at least \(\lambda_i(h_i-h_{i-1})\), also for a zero increment.
The quotient volumes multiply, and each interior cumulative rank has coefficient \(\lambda_i-\lambda_{i+1}<0\).
Replacing \(h_i\) by \(\rho_i\) thus cannot increase the bound, giving \(D_k\le F_k/d\).

In the reverse direction each successive shortest vector is primitive.
The inverse image of the primitive kernel at each stage stays primitive, and the iterated orthogonal quotient is the quotient by that full kernel.
In a semistable block of slope \(\lambda_i\), subtracting the lower bound on the kernel's log volume gives residual covolume at most \(e^{u\lambda_i}\) in rank \(u>0\).
Integrating the translate count of the cube of side \(e^{\lambda_i}+\varepsilon\) over a fundamental domain gives mean greater than one.
The shortest length is consequently at most \(\sqrt u\,e^{\lambda_i}\) on taking the limit.
No semistability of the successive residual quotients is required.

The lifted block bases give a full integral basis with the required prefixes.
Reverse subtraction of earlier basis vectors reduces each Gram–Schmidt coefficient to absolute value at most \(1/2\) without disturbing later coefficients or any prefix lattice.
The earlier orthogonal lengths are bounded by \(\sqrt n\,e^{\lambda_i}\) by the slope ordering.
The squared norm bound is \(n(1+(n-1)/4)e^{2\lambda_i}\le n^2e^{2\lambda_i}\).
Greedy selection modulo \(pB\) therefore retains \(\rho_i-\rho_{i-1}\) vectors from each block.
The final \(d\) images form a basis of the residue graph, so both projection matrices \(X,Y\) have unit determinant at \(p\).
Thus \(A=YX^{-1}\) is a rational isomorphism and \((Y-\sigma X)X^{-1}\) has entries in \(q\mathbb Z_p\).
The retained lattice has index \([D_A:X\mathbb Z^d]\) in \(G_A\) in these coordinates.
Saturation divides its volume by this index, preserving the original graph cost including \([L:D_A]\).
The product of lengths before saturation costs at most \(d\log n+dk\ell/2-F_k\) in logarithms.
This proves the lower side of (4) for a specific graph at every \(k\), without assuming attainment of a supremum.

### The extreme slopes and the window

The trace on \(L_p\) is integral and invariant under \(\sigma\) by conjugacy of multiplication matrices.
Thus \(f(\Gamma_k)\subseteq p^k\mathbb Z\), and this image is nonzero since \(f(0,p^k)=dp^k\).
In the unscaled metric the trace vector is the all-ones vector in the real embedding space with conjugate pairs.
Scaling lengths by \(\Delta^{-1/(2d)}\) scales dual lengths reciprocally.
The norm of \((1,1)\) and the dual norm of \(f\) therefore multiply to \(2d\).
The first vector gives an upper bound on the first slope, and the quotient by the primitive kernel of \(f\) has length at least \(p^k/\|f\|_*\) and log length at most the last slope.
Surjectivity onto \(p^k\mathbb Z\) is unnecessary, even for \(p\mid d\).
The spread is at least \((k\ell-c)_+\) for \(c=\log(2d)\).
Thus \(2V_k\ge 2(b_{k,1}^2+b_{k,n}^2)\ge(b_{k,1}-b_{k,n})^2=(s_{k,n}-s_{k,1})^2\), proving (5).

I checked the [simultaneous expansion argument](../../claims/Yin_C_G0926_v1.md#crossings) used for both (6) and (16).
Complements in the intersections of the flag and its inverse image split each rectangle as a direct sum since the preceding rectangles meet in the preceding diagonal rectangle.
The upward positions across each cut count the rank of the map from its plane to the quotient by that plane.
The sum of positive weight increases is therefore \(\sum_r g_r u_r\).
At exterior degree equal to their count the unique maximizing selection takes every positive position.
Neither triangular factor can increase weight, and equality preserves each block, even with coincident total weights.
Consequently the extreme component is rank one with decomposable block factors and is integral in adapted lattice lifts.
The tensor of primitive generators of the rational factor lines is primitive by basis extension, so its scalar has absolute value at least one.
Orthogonal lifts change no diagonal block and preserve this component.
Semistability bounds the primal wedge factors below by \(e^{j\lambda}\) in degree \(j\) and the dual factors by \(e^{-j\lambda}\) using the primitive annihilator quotient.
The component's norm is therefore at least \(e^{\sum_r g_ru_r}\) and at most the exterior norm by orthogonal compression.
The empty selection costs zero in logarithms.

For irreducible \(T\) all proper vertex cuts cross, giving spread at most \(\mu\) on \(L\).
The mean is zero, so the sublattice and primitive quotient bounds give minimum slopes at least \(-\mu\) on \(L\) and \(L^*\).
Projection on one summand and division by its kernel give the same lower bound on both orthogonal sums.
Now \(\Gamma_m\subseteq B\) and \(\Gamma_m^*\subseteq p^{-m}B^*\).
Dualizing the final graded quotient gives \(-s_{m,n}\ge-m\ell-\mu\), and the first slope is at least \(-\mu\).
Each centered entry has absolute value at most \(m\ell/2+\mu\), giving exactly \(2d(m\ell/2+\mu)^2\) in (6), also at \(m=0\).

For the constructed savings \(S_k=k\ell/2-H_g(A_k)\), dropping the nonnegative squared increments leaves
\[
 \sum_{m<k\le N}S_k\ \ge\
 \frac{(N\ell-c)_+^2-d(m\ell+2\mu)^2}{4d\ell}-(N-m)c .
\]
Dividing by \(\sum_{m<k\le N}k\ell=\ell[N(N+1)-m(m+1)]/2>0\) gives precisely (7) for the maximum of \(S_k/(k\ell)\), hence also for the stated maximum with \(D_k\).
There is a strictly positive guarantee from this formula exactly when
\[
 N\ell>c+\sqrt{d(m\ell+2\mu)^2+4d\ell(N-m)c}.
\]
Failure of this test gives no converse about actual savings.

At \(m=d^2,\ N=d^3\), the numerator in (7) divided by \(d^6\ell^2\) is, for large \(d\),
\[
 1-\frac1d-\frac{4c}{d^2\ell}+\frac{2c-4\mu}{d^3\ell}
    -\frac{4\mu^2}{d^5\ell^2}+\frac{c^2}{d^6\ell^2}.
\]
The denominator divided by \(2d^7\ell^2\) is \(1-d^{-2}+d^{-3}-d^{-4}\).
Thus the guaranteed ratio is \((1-1/d+O_{p,M_0}(c/d^2))/(2d)\), so even \(C=2\) works after increasing \(d_0(p,M_0)\).
For \(m=0,\ N=d^2\), division of the sum by \(d^2\) gives the displayed unweighted bound in v3.
For large \(d\) it expands to \(d\ell/4-c-c/(2d)+c^2/(4d^3\ell)-\mu^2/(d^2\ell)\).
The two existence statements concern separate windows, with no designated endpoint.

### Salem inputs and the coefficient one half

For \(f_0=Z^3-Z-1\), the discriminant is \(-23\), the real root lies in \((1,4/3)\), and the nonreal pair has modulus \(\theta^{-1/2}\).
For \(j\ge8\), put \(R_j(Z)=Z^j f_0(Z)-f_0^*(Z)\).
On the unit circle \(|t f_0^*|<|Z^j f_0|\) for \(0<t<1\).
The [disk theorem with multiplicities](../literature/Sha23/Yin_U001.md#rouche-disk) gives \(j+2\) interior roots, leaving at most one exterior root by continuity at \(t=1\).
The equalities \(R_j(1)=0,\ R_j'(1)=7-j<0\) and positivity at \(\theta\) force one simple exterior root \(\gamma_j\).
Anti-reciprocity gives its sole interior partner.
Each monic irreducible factor has constant term of modulus one, so the two roots belong to one factor and all other factors are cyclotomic by Kronecker.
At \(\gamma_j\) the next numerator equals \((\gamma_j-1)\gamma_j^j f_0(\gamma_j)<0\).
The roots increase and \(f_0(\gamma_j)=\gamma_j^{-j}f_0^*(\gamma_j)\to0\), giving limit \(\theta\).

I multiplied out the three [even-delay eliminants](../../claims/Yin_C_G0345_v131.md#torsion) and checked the cyclotomic remainders by exact polynomial arithmetic.
The substitutions \(\zeta^2,-\zeta,-\zeta^2\) preserve primitivity in the odd, divisible-by-four and twice-odd cases respectively.
Their factors leave just orders \(1,3,5,12,30\), with unique delay classes \(1,2,4,6\) for the last four since \(f_0(\zeta)\ne0\).
Only one and five remain at \(j=60h+2\).
Writing \(Q=Z^5-1,\ b=Z^2f_0,\ B_h=(Z^{60h}-1)/Q\), the quotient \(1+bB_h\) takes the nonzero values \(1-12h\) and \(1+12h(3\pm\sqrt5)/2\) there.
Thus division removes exactly the cyclotomic part and leaves a monic irreducible Salem unit polynomial of degree \(60h\).
Any collision under a positive power transports by transitivity to one involving its unique largest-modulus root, which is impossible.

Differentiation gives \(QP_h'=B_h(b'Q-bQ')+60h\,bZ^{60h-1}\).
At two and three, the origin and the zeros of \(Q\) are excluded by \(P_h=1\) there, and any repeated root must kill \(b'Q-bQ'\) since \(bB_h=-1\).
I get \(Z^2(Z^2+Z+1)^2\) and \(2Z(Z+1)^6\) respectively.
The remaining candidates have order three or two respectively, forcing \(B_h=0\) since their orders divide \(60h\).
This works for every \(h\ge1\) without imposing \(p\mid h\).

For either fixed prime, \(p(p+1)\le12,\ d\ge60\) and \(0<\mu_h=\log\beta_h<\log\theta<\log2\).
Thus the numerical left side in v2 is strictly below \((\log2)/5\), and its threshold is at least \(3(\log2)/4\).
With \(M_0=\log2\), (1) gives saving strictly greater than \((1-C/d)d\ell/2\) for large \(h\).
This diverges while \(1+\mu_h\) remains bounded, disproving the proposed uniform additive loss separately at each prime.
The same graph has \(h(A)/d\le H_g(A)\) because \(\max(1,s)\le\sqrt{1+s^2}\) for each singular value and both costs include the same index.
The [v2 lower bound](../../claims/Yin_C_G0926_v2.md#statement) applies with \(j=k-1\), giving \(h(A)/d\ge(k\ell-\log2-257\mu_h)/32\).
Its coefficient \(1/32\) is compatible with (1), whose resulting upper bound for the graph height has coefficient tending to \(1/2\).
That lower bound serves only for comparison.
The measures converge to \(\log\theta>0\).

### What the smaller powers allow

The powers \(T^a,T^{pa}\) preserve the original order bijectively and the congruence gives \(S\Gamma_k\subseteq\Gamma_k\), hence equality by unimodularity.
Iterated Frobenius on the reduced algebra transports the power basis to each powered list.
Both determinants are \(p\)-units, so both powered elements have degree \(d\) over \(\mathbb Q\).
No assertion about every positive power of a general input is needed.
The characteristic polynomials are irreducible and distinct since their total logarithmic measures are \(a\mu\) and \(pa\mu\).
Bézout gives the two projections as polynomials in \(S\), so simplicity leaves only the axes as proper nonzero invariant rational spaces.
Their intersections with \(\Gamma_k\) are the copies of \(qL\), each of slope \(k\ell\).
A proper vertex has strictly smaller initial average than \(k\ell/2\), so every crossing rank there is at least one.
It follows directly that
\[
 F_k/d\le\tfrac12\sum_r g_{k,r}
       \le\tfrac12\sum_r g_{k,r}u_r
       \le E(S)/2=(p+1)p^{k-1}\mu/2,
\]
using \(\rho_k(W_{k,r})\le\min(r,d)\) and normality on both summands.
This proves (16) without any basis loss or presumption that \(F_k\) is nonnegative.

Put \(U=\log(1/\mu)\).
At \(a\le\mu^{-1/2}<pa\) we have \(U/2<k\ell\le U/2+\ell\), and the upper bound on \(F_k/d\) is at most \((p+1)\sqrt\mu/2\).
A uniform positive lower bound on \(F_k/d\) at these precisions along a shrinking subsequence would contradict (16).
At first entry into \([u,pu)\) for \(a\mu\), \(U+\log u+\ell\le k\ell<U+\log u+2\ell\) eventually.
The graph bound gives saving at most \((p+1)a\mu/2<p(p+1)u/2\).

The [discriminant estimate](../../claims/Yin_C_G0219_v10.md#bound) is needed here for the original minimum, allowing degree drops at other primes.
For \(D=d/\Delta^{1/d}\), \(L'=\max(2,\log D)\) and \(\rho=2\log2/3\), it gives \(U\le\sqrt{\rho L'}-\tfrac14\log L'+O(1)\).
Since \(\Delta\ge1\), this forces \(\log d\gg U^2\) along any shrinking sequence.
Thus the lower bound in (5) is zero in both smaller regimes and (7) cannot guarantee positivity for a window ending there.
Indeed \(a\mu\to\infty\) throughout the window of (1) as \(d\to\infty\), since \(a\ge p^{d^2}\) and \(L'\le\max(2,\log d)\).

I checked the general degree case of this input against the [shifted argument](../../claims/Yin_C_G0219_v10.md#overshoot), including its use of [the joint inequality](../../claims/Yin_C_G0219_v9.md#joint).
Here \(p\) denotes an auxiliary prime and \(h_p=[\mathbb Q(y):\mathbb Q(y^p)]\) for the unit \(y\) under consideration.
For \(1<h_p<p\), the mean label of the affine orbit is fixed, so the unit is a nontrivial \(p\)-th root of unity times a root in the power field.
The occupied labels over different embeddings of its intersection with the cyclotomic field lie in disjoint cosets, with \(j=(p-1)/h_p\) cosets.
For each other group, subtracting its polynomial from the one vanishing at the chosen root gives a valuation sum of at least \(1/j\) for the omitted copies with that label.
Truncating the nonnegative valuations at \(1/(p-1)\le1/j\) leaves at least \(1/(p-1)\) in total.
Thus the other omitted labels add at least \((p-h_p-1)/(p-1)\), giving a lower bound of one per other group.
A positive-valuation difference stays between distinct fibres for a squarefree product \(m\) containing \(p\), since a nontrivial \((m/p)\)-th root cannot reduce to one.
Thus those charges coexist in the complementary integer, with the negative sign in the upper bound on \(\log D_{y^m}\).
Full fibres cost no measure and each maximal partial step removes \(\zeta_p\) permanently, so clearing costs \(e^{O(1/x)}\).
With \(s=\sqrt{\rho L'}\) and \(x=s-\tfrac12\log s\), the ordered crossing at \(L'+x\) costs at most \(s+\tfrac12\log s+O(1)\) in logarithms, since the first large \(j\) absorbs the overshoot and bounded \(j\) costs \(O(1)\).
The lower bound \(\log D_{y^m}\ge-2\mu_{y^m}\) then forces \(\mu_{y^m}\ge x/2\).
Otherwise only \(O(x)\) partial primes remain, and the finite determinant with \(t=\lceil2L'/x\rceil\) and \(t^2\) distinct degree-preserving primes gives numerator at least \((2+o(1))t^2L'\) and denominator \(O(e^x t^4)\).
Both give \(\mu\gg s^{1/2}e^{-s}\), since \(L'/t^2\to\rho/4\).
The [bounded-parameter gap](../../claims/Yin_C_G0219_v2.md#gap) excludes bounded \(L'\) even when a prime initially lowers degree.

Finally, below \(\log2\), multiplicativity after removing zero roots forces any positive contribution to come from a monic unit factor up to sign.
At a degree drop over the power field of relative index \(e>1\), the norm is a unit with measure \(\mu/f\) in logarithms and degree \(d/(ef)\), where \(f\) is the degree of the power field over the norm field.
The \(e\) extensions of each embedding have equal modulus on the unit, proving this formula with its multiplicities.
Degree descent terminates at a unit all of whose positive powers have full degree, preserving positivity.
[Smyth's theorem](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) gives reciprocity at the endpoint below \(\log\theta\).
This gives the required existence reduction if the unrestricted gap fails.
It supplies no fixed prime of squarefree reduction on a subsequence.
The separate powered-order test uses the full coefficient map \(c_i\mapsto c_i^p+pH_i(c)\) by elementary symmetry, gaining a digit on congruent inputs even with repeated residue roots.
That companion comparison needs no invertible residue Frobenius.
A nonzero nilpotent rules out such an automorphism since some iterate of Frobenius kills it.
The contradiction would require a sufficient rank lower bound with controlled primes on a subsequence of every hypothetical shrinking family, or coverage of the exceptions by another argument.

### Source completeness and prior evidence

I found no unresolved source premise or attribution issue for the uses in v3.
I checked the [retained Grayson scan](../literature/Gra84/readme.md#edition), §1, pp. 605–610, including quotient volumes, slope sign, projection, the lower polygon, unique vertices and semistable layers.
Lemma 1.15 on p. 608 uses finite fibres of the exterior lattice assignment.
Observation 1.22 concerns isometries.
I checked [Taylor, April 2021 edition](../literature/Tay92/readme.md), pp. 28–31, Theorem 5.2 on p. 30, for the common basis after refinement of the two flags.
The quantitative crossing estimate is proved locally.
The cube argument is the strict-volume case of Blichfeldt's principle, with the [Fuk19 attribution](../literature/Fuk19/readme.md#edition), §1.3, Theorems 1.3.1–1.3.2, reached through [the lattice application](../../claims/Yin_C_G0147_v205.md#application).
A linear basis change divides volume by the covolume to reduce to the unit lattice.
I used the existing source check for this attribution and verified the integration argument directly.

I checked [MV226, version 1.0, §3](../literature/MV226/readme.md#edition-1-0-25cfec7) against the retained text.
A monic minimum of measure one with nonzero constant term has its root-squaring iterates in a finite coefficient box, and a repeated multiset makes each nonzero root torsion.
I also checked Smy71, p. 169, and Mat96, pp. 416–417, (5)–(7), against the retained originals.
The [finite determinant interface](../literature/Mat96/Yin_U001.md#mat96-finite-multiprime-formula) extends to the selected primes because nontorsion separates exponent blocks, full degree separates each block internally, and the discriminant and resultant divisibilities occur in separate factors.
I accept the classical statements at their indicated hypotheses and recorded source depth, without a new audit of complete external proofs or a novelty claim.

After my direct checks I compared [R1491](Yin_R_G1491_v1.md#finding) with its [source correction](Yin_R_G1491_v1.md#source-recheck), [R1492](Yin_R_G1492_v1.md#finding) and [R1482](Yin_R_G1482_v1.md#finding).
The current G0926 v1 and v2 file hashes differ from the candidate hashes in those earlier G0926 reviews.
I checked the actual cited sections directly and use those earlier findings only for comparison.
For the Salem inputs I compared the [negative completions](Yin_R_G0562_v131.md#quadratic-chains-to-lehmer), [exact factor](Yin_R_G0562_v286.md#salem-prescribed-finite-tests) and [small primes](Yin_R_G0562_v287.md#salem-unramified-prime-windows).
I checked the [digits](Yin_R_G0562_v1967.md#finding) and [reduction](Yin_R_G1126_v1.md#finding) findings and the [bounded](Yin_R_G1438_v1.md#finding), [general](Yin_R_G1457_v1.md#finding) and [shifted](Yin_R_G1463_v1.md#finding) discriminant findings at the uses above.
The earlier [local Frobenius](Yin_R_G0519_v1.md#current-prime-repetition-finding) and [norm descent](Yin_R_G0515_v1.md#current-arithmetic-norm-finding) findings are self-reviews.
No prior verdict substitutes for an interface check or extends this finding to other revisions.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0926_v3.md#statement) | All hypotheses and conclusions, metric and order, rational domain, power congruence, (1) and uniformity. |
| [Finding](#finding) | [Filtration](../../claims/Yin_C_G0926_v3.md#filtration) | All definitions, index, residue image, (2)–(3), changing ranks, directions and endpoints. |
| [Finding](#finding) | [Graphs](../../claims/Yin_C_G0926_v3.md#graphs) | Both sides of (4), quotient contraction, short adapted basis, residue selection, local precision, saturation and actual saving. |
| [Finding](#finding) | [Extremes](../../claims/Yin_C_G0926_v3.md#extremes) | Trace and dual norm, spread, both variance estimates (5)–(6) including precision zero in (6). |
| [Finding](#finding) | [Window](../../claims/Yin_C_G0926_v3.md#window) | Telescoping, (7), strict positivity test, weighted and unweighted windows, error terms and existence range. |
| [Finding](#finding) | [Salem orders](../../claims/Yin_C_G0926_v3.md#salem) | Actual minima, all powers, both primes, size condition, both costs and divergence of the additive saving. |
| [Finding](#finding) | [Smaller powers](../../claims/Yin_C_G0926_v3.md#instability) | Invariance, crossing ranks, (16), both precision ranges, reduction, missing prime and rank estimates. |
| [Finding](#finding) | [Scope](../../claims/Yin_C_G0926_v3.md#scope) | Mathematical provenance, coefficient question, limits on fractional saving and unrestricted implications. |
| [Finding](#finding) | [Local lift](../../claims/Yin_C_G0241_v1.md#direct-etale-frobenius-lift) | Simple-root lift, integral automorphism on the original local order, including two. |
| [Finding](#finding) | [Expansion](../../claims/Yin_C_G0926_v1.md#statement) | Exterior norms, normality, total expansion and irreducible spread. |
| [Finding](#finding) | [Polygon](../../claims/Yin_C_G0926_v1.md#filtration) | Attained primitive vertices, submodularity, chain, semistability, sublattices, quotients and duals. |
| [Finding](#finding) | [Crossings](../../claims/Yin_C_G0926_v1.md#crossings) | Simultaneous bound, maximal exterior component, integrality and orthogonal splitting. |
| [Finding](#finding) | [Graph height](../../claims/Yin_C_G0926_v1.md#graph) | Formula (4) and bound (5) with the two powers on the original order. |
| [Finding](#finding) | [Powered orders](../../claims/Yin_C_G0926_v1.md#powers) | First-entry quantifiers and companion comparison with repeated reduction. |
| [Finding](#finding) | [Cube](../../claims/Yin_C_G0926_v1.md#ranks) | Strict cube argument only, rescaled to a graded quotient. |
| [Finding](#finding) | [Volume attribution](../../claims/Yin_C_G0147_v205.md#application) | Blichfeldt and Minkowski attribution and strict translate argument only. |
| [Finding](#finding) | [Other cost](../../claims/Yin_C_G0926_v2.md#statement) | Index, singular values, normalized costs, numerical condition and comparison with coefficient 1/32. |
| [Finding](#finding) | [Local bases](../../claims/Yin_C_G0926_v2.md#local) | Both powered bases at the fixed prime and their rational degrees. |
| [Finding](#finding) | [Earlier controls](../../claims/Yin_C_G0926_v2.md#salem) | Same polynomial, orders, measure bound, primes and range of comparison. |
| [Finding](#finding) | [Family](../../claims/Yin_C_G0345_v286.md#statement) | Formula (1), degree, irreducibility, signature and monotone limit only. |
| [Finding](#finding) | [Exact factor](../../claims/Yin_C_G0345_v286.md#salem) | Geometric sum and complete cyclotomic removal with multiplicities. |
| [Finding](#finding) | [Cubic](../../claims/Yin_C_G0222_v1.md#sparse-salem-delay-family) | Pisot seed and location of its real root only. |
| [Finding](#finding) | [Exterior roots](../../claims/Yin_C_G0345_v131.md#minus) | Root count, cyclotomic complement, strict increase and convergence. |
| [Finding](#finding) | [Torsion](../../claims/Yin_C_G0345_v131.md#torsion) | Three eliminants, exhaustive orders and four residue classes for even delays. |
| [Finding](#finding) | [Derivative](../../claims/Yin_C_G0345_v287.md#derivative) | Polynomial identity (5) and repeated-root test. |
| [Finding](#finding) | [Small primes](../../claims/Yin_C_G0345_v287.md#small-primes) | Squarefreeness at two and three for every positive index. |
| [Finding](#finding) | [Discriminant bound](../../claims/Yin_C_G0219_v10.md#bound) | Original minimum, unrestricted degree behavior at other primes, growth of log degree only. |
| [Finding](#finding) | [Shifted argument](../../claims/Yin_C_G0219_v10.md#overshoot) | Bounded parameters and both large-parameter branches for the estimate used. |
| [Finding](#finding) | [Bounded range](../../claims/Yin_C_G0219_v2.md#gap) | Positive gap for bounded normalized discriminant. |
| [Finding](#finding) | [Local charge](../../claims/Yin_C_G0219_v9.md#local) | Cosets, other group valuations and omitted labels. |
| [Finding](#finding) | [Joint charge](../../claims/Yin_C_G0219_v9.md#joint) | Squarefree products and the discriminant and measure bounds. |
| [Finding](#finding) | [Prime selection](../../claims/Yin_C_G0219_v9.md#selection) | Prime interval, clearing, ordering and surplus for the shifted application. |
| [Finding](#finding) | [Determinant](../../claims/Yin_C_G0219_v9.md#determinant) | Selected full-degree primes and finite estimate at the shifted scale. |
| [Finding](#finding) | [Polynomial reduction](../../claims/Yin_C_G0911_v1.md#digits) | Unit selection, descent, reciprocal endpoint and coefficient congruence only. |
| [Finding](#finding) | [Norm descent](../../claims/Yin_C_G0231_v1.md#all-positive-power-existence-descent) | Degree, unit and positive measure throughout the existence reduction. |
| [Finding](#finding) | [Coefficient powers](../../claims/Yin_C_G0904_v244.md#digits) | Full power lists and digit gain including repeated reductions. |
| [Finding](#finding) | [Grayson](../literature/Gra84/Yin_U001.md#gra84-u001) | Euclidean quotient convention, log covolume, polygon and semistable filtration. |
| [Finding](#finding) | [Kronecker](../literature/MV226/Yin_U001.md#mv226-kronecker-algorithm) | Monic nonzero constant term, measure one, positivity and residual factors. |
| [Finding](#finding) | [Rouché](../literature/Sha23/Yin_U001.md#rouche-disk) | Strict disk comparison counting multiplicities. |
| [Finding](#finding) | [Smyth](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Strict threshold for the descended nontorsion unit. |
| [Finding](#finding) | [Finite formula](../literature/Mat96/Yin_U001.md#mat96-finite-multiprime-formula) | Nonzero nontorsion input, distinct full-degree primes, normalization and constants. |
| [Finding](#finding) | [Common problem](../../tasks/Yin_T_G0002_v1.md#contract) | Total logarithmic measure and comparison with the unrestricted quantifiers only. |
| [Finding](#finding) | [Individual problem](../../tasks/Yin_T_G0001_v1.md#contract) | Original question and limits of this result only. |
