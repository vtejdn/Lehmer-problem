---
author: Yin
---

# Independent review of selected pullback factors and fixed Salem orbits

<a id="finding"></a>
## Whole-proof finding

At 2026-12-13T02:37 UTC I found the [fixed candidate C0345 v920](../../claims/Yin_C_G0345_v920.md#statement) mathematically sound and recommend acceptance at its stated scope.
The reviewed file had SHA-256 `1DDB4005AA614164EEF62F5C585BCAE8930599F7AB775C2C38FE41713FB9E678`.
The four assertions, the quartic example and both final comparisons hold.
Only the asymptotic lower bound for the complement uses the full cost theorem of v919.
I checked the required inequality in that proof separately below.

I was the independent reviewing agent for Yin and took no part in developing or repairing the proof.
I received the fixed input and checking instructions without proposer discussion, defenses or prior verdicts on v920.
I formed my initial findings from the proofs and applicable source passages before comparing the earlier dependency findings.
I used the original external results at statement and applicability depth, checking the calculations described below without auditing entire external proofs.
I found no unresolved source or mathematical premise for these uses.
This is a mathematical review without adoption or proof-assistant verification.

### The selected orbit and the strict record

I checked [Smy08, v2](../literature/Smy08/Yin_U001.md#smy08-height-normalization), pp. 322–323, (1)–(5), and [§8.1, p. 335](../literature/Smy08/Yin_U003.md#smy08-salem-number).
The primitive integer minimum contributes its leading coefficient, including the finite-place cost for a nonintegral root.
Its total logarithmic measure is degree times absolute logarithmic height.
Taking an integral power multiplies height by the absolute exponent, by the local formula and the product formula for inversion.
Multiplication by a root of unity preserves height at every place.

In the [pullback](../../claims/Yin_C_G0345_v919.md#pullback), irrationality of each image and coprimality rule out losing the top or constant coefficient of a fiber polynomial and rule out poles at its roots.
Every selected factor has a root above the prescribed \(x\) because an embedding sending an initial image to \(x\) extends to the root field.
Now \(K\subseteq H=K(y)\).
For **each** embedding of \(K\), the transported minimum of \(y\) over \(K\) has exactly \(e\) distinct roots by separability, so there are \(ed\) distinct images of \(y\), even in a ramified pullback.
The nonzero polynomial \(U-xV\) gives \(e\le\deg R\).
The larger modulus of the two integer endpoint coefficients of the selected factor is at most \(\exp m(y)\).
Both endpoints are nonzero, proving the unit test with its strict cutoff.

Some positive power identifies two distinct conjugates if and only if their quotient is torsion.
For a torsion-quotient class of size \(f\), its product is a torsion twist of the \(f\)-th power of any member.
Equal products up to torsion would identify the classes, so the products have degree \(d/f\) and height \(fh(x)\).
First attainment excludes \(f>1\).
The minimum property separately excludes \(x=\eta v^j\) in the unit group of \(K\) for \(j>1\), since \(v\) would have positive measure at most \(m(x)/j\) in degree at most \(d\).
Thus \([x]\) is primitive in the free quotient.
For freeness I checked [Conrad, Dirichlet's Unit Theorem](../../literature/pdf/Con26.pdf#page=1), Theorem 1.1 and §3, pp. 4–7, for the maximal order with arbitrary signature.
The proof counts each pair of complex embeddings once with weight two, resolving the wording on p. 1.
Only freeness modulo roots of unity is needed.

### The uniform arithmetic input

I checked [Amoroso and David, Theorem 1.6](../literature/AD99/Yin_U001.md#ad99-u001) directly in the published pp. 145–148.
The bound uses the product of individual heights and the absolute joint degree \(D\).
At rank two its logarithmic exponent is \(2(3(3!)^2-2)=212\) and its positive constant is absolute.
For the [block argument](../../claims/Yin_C_G0345_v264.md#block) two different labels give independent roots, since equal positive heights force equal absolute exponents in any dependence.
At compressed degree \(d\), two such roots from a block of size \(q\ge2\) have \(D\le\min(2dq,d^2)\), since fixing the first image leaves at most \(2q\) choices for the second.
Thus \(q\gg_M d/\log^{212}(3d)\).
For the reciprocal record the labels are exactly the \(d/2\) inverse pairs.
Thus the block count \(u\ll_M\log^{212}(3d)\) permits \(q>u+2\) and \(q\ge9\) uniformly.

I traced the [independent alternating actions](../../claims/Yin_C_G0345_v270.md#partition) through v264 and v266–v269 for both input and output, including nonunit outputs after torsion compression.
The finite lattice action injects modulo three, so its order lies between \(q\) and \(3^{r^2}\) for rank \(r\).
This forces \(r\gg\sqrt{\log d}\).
For \(j\le r\) independent roots over one block, the relative degree over \(\mathbb Q^{\rm ab}\) is at most \(2^j u\) times the induced block group order.
In [Delsinne, Theorem 1.6](../literature/Del09/Yin_U001.md#del09-u001), pp. 981–984, independence excludes every proper torsion translate.
With \(A_j=2(j+1)^2(j+1)!\), the denominator has logarithmic exponent \(3jA_j^j\) and \(\log c_2(j)=j\log(2j^2)+64j^2j!A_j^{2j}\).
Both are at most \(\exp(O(j^2\log(2j)))\).
For \(j\) a sufficiently small positive constant times \(\sqrt{\log\log(16d)/\log(2+\log\log(16d))}\) rounded down, each is at most \((\log d)^{1/3}\).
An induced order at most \(d^{j/2}\) would then give \(j\log(d/M)\le(3j/4)\log d+o(\log d)\), impossible.
For the compressed output the same argument uses its own degree and the ceiling \(N\).

The ordinary line in [v266](../../claims/Yin_C_G0345_v266.md#ordinary) gives a single pair with all remaining pointwise orbits large by the triple height bound.
I checked Kelly's planar argument in [Cox48, pp. 26–28](../literature/Cox48/readme.md) and the projection preserving the finitely many noncollinear triples.
In the binary affine case translation permutes all triples of the chosen parallelogram transitively.
The fourth projected point is therefore distinct from the chosen two, so ordinariness after projection gives four independent roots at joint degree at most \(8d^3\).
These estimates exclude affine radicals and the short orbits in Cartesian and subset actions.
The minimal normal subgroup analysis in [v268](../../claims/Yin_C_G0345_v268.md#normal) excludes linked diagonal and regular cases using sparse graphs or polynomial group order.
For equal partitions the transposition graph has valency at most quadratic in the ground size and the degree is at least exponential in that size.

I checked [GK00, pp. 744–745](../literature/GK00/Yin_U001.md#two-generators) for two-generation and [LS99, §1.1 and Theorem 1.3](../literature/LS99/Yin_U001.md#almost-simple) for the primitive alternatives.
For [v269](../../claims/Yin_C_G0345_v269.md#degrees), [LS99, pp. 501 and 508](../literature/LS99/Yin_U001.md#least-degree) and [Byo15, Tables 1–2](../literature/Byo15/Yin_U001.md#classical-outer) give degree at least \(Q^{n/4}\) outside finite exceptions and outer index \(O(n\log(2Q))\) for natural module field size \(Q\).
Superpolynomial order forces \(n\to\infty\), making even the outer index times \(Q^2+Q+1\) subpolynomial in the block size.
I checked the single spaces, both linear pair configurations and quadratic refinements.
The translation argument gives independent triples or quartets with one fewer free label, contradicting the corresponding height product bound.
The large subspaces treated by counting graphs instead give bounded order exponent.
[Taylor, April 2021 corrections](../literature/Tay92/Yin_U001.md#witt-extension), Theorem 7.4, pp. 69, 116 and 138, Theorem 11.9 and Corollary 11.42 support the extension, index and reflection steps.
The extensions use zero ambient polar radical and commutators to reach the simple action.
The odd orthogonal model in characteristic two uses the symplectic quotient and its refinements.

Finally, two distinct minimal block systems would give \(qq'\le d/2\) for the record, contradicting the block bound.
In the kernel on blocks the projection index is at most \(u!<q!/2\).
The derived group therefore projects onto each natural \(A_q\).
The triple-support calculation for \(q\ge9\) identifies point stabilizers under any coordinate automorphism.
Diagonal linkage would yield a block of equal stabilizers of size between two and \(u\), again impossible.
The independent product is minimal normal by transitivity and has trivial centralizer, hence is the unique minimal normal subgroup.
I compared these inputs with [R0562 v269](Yin_R_G0562_v269.md#finding) and [R0562 v270](Yin_R_G0562_v270.md#finding) at their respective classical and permutation scopes.

### Matching the chosen roots

In [C0901 v106, (1)](../../claims/Yin_C_G0901_v106.md#statement) take the external field to be \(\mathbb Q\) and the family to be \(\{x\}\).
Then \(A=B_x\), \(C=L_x\) and the unique index survives since \(\operatorname{Gal}(P_x/B_x)\) contains the alternating product.
The compositum \(B_x^{\rm sol}\) is normal over \(\mathbb Q\) by conjugating its defining extensions.
Each finite Galois subextension over \(B_x\) has solvable group by containment in a finite compositum and passage to a quotient.
Membership of \(x\) would therefore put \(L_x\) and \(P_x\) there, a contradiction.
Membership of \(y\) would imply membership of \(R(y)=x\).

I checked the [output argument](../../claims/Yin_C_G0901_v106.md#output) including the quantifier over all \(y\).
The kernel from the splitting field to the label field is solvable even in small degrees by adjoining roots of unity and radicals of class products and allowing exchanges within labels.
Let \(T_y\) be the field fixed by the solvable radical of the rational splitting group of \(y\).
For compressed output degree \(d_y\), \(T_y\subseteq P_y\) has degree at most \(d_y!\).
If \(y\in L_x^{\rm sol}\), normality includes every conjugate and \(L_xL_y/L_x\) is finite Galois and solvable.
Since \(L_x/P_x\) is also solvable, restriction over \(P_x\) gives a solvable normal subgroup in the radical-free group of \(T_y/\mathbb Q\).
It is trivial, forcing \(T_y\subseteq P_x\).
A trivial image of the alternating product then puts \(T_y\) in \(B_x\) by the abelian block parities and trivial solvable radical.
This would give \(y\in B_x^{\rm sol}\).
Choose a common output and comparison threshold \(d_0(M,N)\), then require \(q>d_0\).
For \(d_y\le d_0\) each simple factor would have trivial image by \(q!/2>d_y!\).
Otherwise \(T_y=P_y\), and survival forces \(P_y=P_x\) by uniqueness of the minimal normal subgroup.
The [two-field comparison](../../claims/Yin_C_G0345_v278.md#letters) applies since \(L_xL_y\) is rationally normal and solvable over \(L_x\).
Matching point stabilizers give joint degree at most \(w_xw_y v\) for compressed roots over \(v\) common labels, with \(w_x,w_y\le2\).
Independence would force \(MN\gg v/\log^{212}(3v)\) as \(v=d/2\) grows.
This verifies the match without restricting \(e\), the solvable degree, the derived length or \(\deg R\).
The [earlier v106 review](Yin_R_G0562_v1166.md#finding) covers this implication.

Moving the matched conjugate of \(y\) to \(y\) by one automorphism moves the other side to a power of some \(x'\), up to torsion.
Dividing by the gcd retains a root of unity since its power is torsion.
Put \(t=\operatorname{ord}(\xi)\) and \(K'=\mathbb Q(x')\).
Over \(K'\) the polynomial \(Z^{bt}-(x')^{nt}\) splits after a cyclotomic step and one radical, also for negative \(n\).
The resulting solvable Galois extension contains \(x=R(y)\) and thus every \(K'\)-conjugate of \(x\).
Consequently the image on that orbit is solvable.

If the two labels differ, there remain at least \(q-1\ge8\) labels in the block of \(x\) after excluding the label of \(x'\) if necessary.
For each supported three-cycle, the fourth power of any lift induces the same cycle on labels and kills every exchange over a fixed label.
This part of [v274](../../claims/Yin_C_G0345_v274.md#cycles) needs no uniqueness or orientation assumption.
These powers fix \(x'\), and the orbit of \(x\) under their subgroup projects equivariantly onto the remaining labels.
The subgroup image on this orbit therefore surjects onto their nonsolvable alternating group, impossible for a restriction of a subgroup of the preceding solvable image.
This proves \(x'=x^{\pm1}\), which suffices after changing the sign of \(n\).

### Degree, measure and interior count

In (1), \(\xi=y^b/x^n\in H\) and raising to \(t\) removes it before taking the norm.
Integrality of both \(y\) and \(y^{-1}\) follows by taking powers.
For \(v=N_{H/K}y\), cancellation of \(t\) in the free quotient gives \(b[v]=ne[x]\).
A coordinate sending \([x]\) to one yields \(b\mid ne\), hence \(b\mid e\) by coprimality.
Multiplying \(bh(y)=|n|h(x)\) by \(ed/b\) gives \(m(y)=(e/b)|n|m(x)\).
Degree preservation for \(y\) gives \(H=\mathbb Q(y^{bt})=\mathbb Q(x^{nt})=K\), so \(e=b=1\).
Conversely the \(t\)-th power of every positive power of an internal twist generates \(K\).
One real embedding restricts its phase to \(\pm1\).

Since neither element is torsion, any dependence reduces to (1).
Failure of (1) therefore gives independence and, by part 1, \(y\notin L_x^{\rm sol}\).
The joint degree is \(D=[\mathbb Q(x,y):\mathbb Q]=ed\), so the height product is \(m(x)m(y)/(ed^2)\).
Multiplication of the AD99 inequality by \(ed^2\) gives (2) with numerator \(d\).
Taking the \(212\)-th root and using \(e\le\deg R\) gives exactly the displayed logarithmic bound.
This also checks [v77](../../claims/Yin_C_G0345_v77.md#independent) with input degree \(ed\) and image degree \(d\).
Signed powers cannot occur in this independent case.

I checked the [Smy71 products](../literature/Smy71/Yin_U001.md#smy71-inner-products), pp. 171–172, and GMR18 v2, (3.1)–(3.5), pp. 4–5.
Reflection and strict disk mapping give the three fiber types also with zeros at zero.
Positive measure and the unit product imply \(l>0\).
Exactly \(el\) distinct images of \(y\) are interior, so taking moduli gives \(n>0\).
Every embedding preserves the exact order \(t\), giving at most \(\varphi(t)\) equations.
On the unit circle \(|r\eta R(z)^n|=r<1=|z^b|\) for \(0<r<1\).
By [Shapiro, Theorem 7.43 and Corollary 7.44](../literature/Sha23/Yin_U001.md#rouche-disk), pp. 81 and 83–84, each perturbed equation has \(b\) zeros counted with multiplicity.
At the limit, an identity would require a monomial with rational unimodular coefficient and positive exponent.
Its exclusion allows disjoint small disks around any finite selection of interior zeros, with strict boundary comparison there for \(r\) near one.
This proves \(el\le b\varphi(t)\) without assuming a zero-free unit circle for the limiting difference.
This count alone requires neither minimality nor a solvable extension.
With \(e=b=1\) and \(t=1\) or \(2\) it gives \(l=1\).
Reciprocity and conjugation force the sole exterior root to be real, and the remaining \(d-2\) neutral roots give a Salem number after choosing the sign for \(d\ge4\).

### Interpolation for every Salem number

For \(d\ge4\), the set \(E\) of \(d-2\) distinct boundary points is stable under conjugation.
The kernel at \(u\) has residue \(-2u\), positive real part in the disk and imaginary boundary values off \(u\).
The sum \(H_E\) has real coefficients by conjugation symmetry and a finite limit at infinity.
Consequently its degree is \(d-2\).
The Cayley transform preserves degree, has no poles on the closed disk and takes value one at the former poles.
Removing its interior factors and applying the maximum principle to the remaining function and its inverse justifies the factorization.
I also checked GMR18 v2, Lemma 3.11 and Corollary 4.2, pp. 6–7.
There is no cancellation with \(\phi_s\) since zeros and poles lie on opposite sides of the circle.
Postcomposition preserves degree \(k=d-1\).
The resulting map fixes \(s\) and \(E\), hence \(x\) by reflection, and \(B(0)=(d-3)/(d-1)\) gives the stated strictly positive \(R_0(0)\).

Conjugation preserves the multiset of disk zeros defining the denominator product, which therefore has real coefficients, nonzero \(g_k\) and \(g_0=1\).
The remaining unimodular constant is real.
Divisibility in (4) makes the left side \(-g_kP\), so its constant term forces \(\delta=-1\).
The kernel of the rational remainder matrix has a rational basis over \(\mathbb R\).
Approximating the coordinates within this kernel with coefficient error sum less than \(\min_{|z|\le1}|g(z)|\) preserves the absence of zeros there.
One can also keep both endpoint coefficients nonzero.
Primitive scaling preserves \(G^*+zG=G_kP\), and disjoint zeros of \(G,G^*\) prevent cancellation or a pole on the orbit, including at the exterior root.
Thus \(-G^*/G\) has the claimed degree, fixed points and nonzero value at zero.
For every nonidentity rational function fixing \(x\), divisibility of \(U-zV\ne0\) gives \(d\le1+\deg R\).
This direct argument covers the quartic and signed powers other than the identity, beyond the hypotheses of [C0901 v44](../../claims/Yin_C_G0901_v44.md#maps).

I checked [Guichard and Verger-Gaugry, v2, Theorem 1.1, p. 3](https://arxiv.org/pdf/1402.6681#page=3).
Here \(P\) is simple with no roots at \(\pm1\), so their degree-\(d\) expansive \(A\) gives \(zA-A^*=(z-1)P\) and fixes the extra point \(1\) under \(A^*/A\).
This is a comparison, as is the positive kernel in [C0147 v155](../../claims/Yin_C_G0147_v155.md#measure).
In the constructed map the fixed-point equation is exactly a nonzero multiple of \(P\).
For \(u\in E\), [GMR18, (7.2)–(7.4), p. 14](../literature/GMR18/Yin_U001.md#gmr18-u001) gives the positive Poisson sum since \((1-\bar a u)(u-a)=u|u-a|^2\).
Repeated zeros contribute repeatedly.
The pullback derivative at \(u\) is \(G(u)^d P'(u)R'(u)\ne0\).
One such root suffices to prove multiplicity one after removing content.
Transitivity and uniqueness of the exterior modulus force all torsion-quotient classes to be singletons.

### Exact quartic arithmetic

The trace values \((1\pm\sqrt{13})/2\) have the stated locations.
The negative image of \(t^2-4\) excludes a square in the trace field, giving degree four and the Salem signature.
I get \(G^*=-4z^3-z^2+2z+2\) and \(G^*+zG=2P\).
The comparison term \(-2z(2z^2-1)\) has three interior zeros and twice the boundary modulus of \(2-z^2\), which never vanishes on the circle.
Thus the pair is coprime, jointly primitive and fixes all four roots with \(R(0)=1/2\).

The endpoint values are \(256P(1/2)=16P(2)=48\).
Reduction gives \(U=-V\) modulo three with \(P(-1)=3\), and \((U,V)=(z^2,z)\) modulo two with \(T\equiv z^4P(z)\ne0\).
The content divides \(48\), is odd and is divisible by three, hence equals three.
As a direct check, expanding \(U^4-U^3V-U^2V^2-UV^3+V^4=3PQ\) gives the coefficients of \(Q\) in ascending order
\[
 (16,-40,-116,42,195,42,-116,-40,16).
\]
Its remainder modulo \(P\) is \(75-9z-141z^2-207z^3\), confirming simplicity, and its leading term gives \(m(Q)\ge\log16\).

### The complement and the comparison of powers

I checked [v919, (1)](../../claims/Yin_C_G0345_v919.md#statement) for the Salem inputs and maps used here, at SHA-256 `85D9AB883E2750790A9121B3E6B533FAAA1DD35CBF23DCA944EF3B514BC29019`.
That input had no selected assessment.
The following check uses its argument through (12) and takes no position on adoption of v919 as a whole.
I used [Den09, §1](../literature/Den09/Yin_U001.md#mahler-measure) only for the probability integral, observing its [height correction](../literature/Den09/Yin_U001.md#height-normalization-finding), and [Hay59, (1.2), p. 4](../literature/Hay59/Yin_U001.md#hay59-u001) for radial Jensen means.

In the notation of v919, both rows have nonzero constant term and \(|G_0|>|G_k|\ge1\) by expansiveness.
Thus \(J=b\), the first determinant index, and \(H(s)\ge\log|G_0|\ge\log2>\log\theta\) for the real root \(\theta>1\) of \(X^3-X-1\).
Neither the exceptional discrepancy scale nor the centered coefficient bound is needed in this application.
For the content, minimum coefficient valuations add by nonzero reduction after scaling, and each is bounded by the determinant valuation.
A positive depth forces some denominator coefficient to be a local unit by joint primitivity.
Pairwise minimum depths therefore charge ordered differences in the monic discriminant.
Integrating the counts and applying Cauchy–Schwarz gives (2), including zero total depth when \(|\Delta|=1\).
The determinant polynomial has radial mean at least \(\log|\Delta|-bs\) and at most \(2H(s)+\log2\).
Hadamard gives \(\log|\operatorname{disc}P|\le d\log d+2(d-1)M\), yielding (5) for \(bs\le1\).

The reflected discriminant energy is \(O_M(d\log(2d))\) after damping by \(e^{-1/d}\).
Cauchy–Schwarz at \(1-d^{-1/2}\) and phase replacement costing at most \(2M\sqrt d\) give (7).
The triangular count with half-width \(2\pi d^{-1/4}\) excludes \(O_M(d^{3/4})\) close phases in addition to at most \(2M\sqrt d\) radial exceptions.
A fixed antipodal arc supplies a partner at distance at least \(1/2\) for each root.
For retained terms the relative loss is \(O(d^{-1/4})\) each, and each discarded smoothed logarithm is at most \(\log2\), giving (8).

The nonzero integer constant of the full pullback makes \(\sum h_i\ge0\), so \(B_*-h_i\le dB_*\).
Both the absolute boundary logarithm integral and the Jensen mass of zeros and poles of each selected ratio are bounded by \(2dB_*\).
In the [annular calculation](../../claims/Yin_C_G0345_v901.md#annulus), the differentiated kernel costs \(O(1/s)\).
Near a factor singularity the inverse distance integrates to \(O(s)\) over the rectangle of side lengths \(O(s)\).
The reflected denominator and radial normalization each cost \(O(1/s)\), leaving \(O((1-|a|/r_0)/s)\) per zero or pole.
Summing the \(d\) ratios before logarithmic concavity gives the \(d^2\) in (9).
I checked the [CGHR23, §4](https://www.cambridge.org/core/journals/journal-of-the-australian-mathematical-society/article/description-of-growth-and-oscillation-of-solutions-of-complex-ldes/001EF5A09364963489B5ED7360612587) attribution for differentiated Poisson–Jensen.
The uniform estimate comes from the local calculation.

The Wronskian starts with \(b\Delta z^b\), so \(\log J-m_r(W)\le1\).
The partner identity thus bounds the mean loss in (11) by \(O_M(1+H_r+D(r))\).
Averaging and dividing by \(d\) gives (12) with \(\delta_d=O_M(d^{-1/4})\).
Iteration adds \(j\log4\) at step \(j\), summable with geometric weights, and the remainder tends to zero for each fixed map since \(H(0)<\infty\).
At \(s=1/(dJ)\) the error is \(O_M(d^{-1/4}\log(2d))\) uniformly.
The finite nonzero value at zero and positive degree exclude signed powers.
Subtracting \(m(P)\le M\) therefore leaves the claimed \((\log\theta-o(1))d\) lower bound for all other factors together.

Returning to the sign case in part 1, \(H=K\) and reciprocity let one reindex the full list by inversion when \(n<0\).
Thus \(F_j^y(z)=F_{|n|j}^x(\xi^j z)\).
For odd \(p\) both indices \(a,pa\) are odd, and for \(p=2\) both are even since \(k\ge1\).
Substitution by the common sign preserves probability arclength and permutes the constant-one cyclotomic products since it preserves integrality, constant terms and torsion roots and is its own inverse.
Thus even with repeated factors or the empty product one has
\[
 \inf_{A,B} m(A^a F^y_{pa}-B^a F^y_a)
 =\inf_{A,B}m(A^a F^x_{|n|pa}-B^a F^x_{|n|a}).
\]
The correction power remains \(a\), and the full lists together cost \((p+1)a|n|m(x)\).
The starting exponent \(|n|a\) need not be a prime power.
No divergence theorem at a new exponent or outside the measure window of [C0917 v41](../../claims/Yin_C_G0917_v41.md#statement) is invoked.
Inequality (2) allows arbitrarily large relative degrees, and the matching conclusion has no application outside the solvable closure.
There is no upper bound for the optimized difference here and no completion of [Yin's unrestricted Lehmer problem](../../tasks/Yin_T_G0001_v1.md#contract).

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [v920 statement](../../claims/Yin_C_G0345_v920.md#statement) | All four assertions with their respective quantifiers, (1)–(3), thresholds and exceptions. |
| [Finding](#finding) | [v920 selection](../../claims/Yin_C_G0345_v920.md#selection) | Primitive irreducible orbit, choice of root, separable counts, ramification, degree and unit test. |
| [Finding](#finding) | [v920 matching](../../claims/Yin_C_G0345_v920.md#solvable) | Record hypotheses, block fields, solvable composita, simultaneous conjugation and the prescribed inverse pair. |
| [Finding](#finding) | [v920 powers](../../claims/Yin_C_G0345_v920.md#powers) | Norm, divisibility, exact cost, degree preservation in both directions, phases, independence and logarithmic bound. |
| [Finding](#finding) | [v920 disk count](../../claims/Yin_C_G0345_v920.md#disk) | Fiber types, sign of the exponent, phases, perturbed and limiting zero counts and Salem implication. |
| [Finding](#finding) | [v920 interpolation](../../claims/Yin_C_G0345_v920.md#salem) | All degrees from four, real map, rational approximation, sign, minimality, simplicity and power stability. |
| [Finding](#finding) | [v920 quartic](../../claims/Yin_C_G0345_v920.md#quartic) | Irreducibility, cubic disk map, integer expansion, reductions, content, multiplicity and complementary measure. |
| [Finding](#finding) | [v920 consequences](../../claims/Yin_C_G0345_v920.md#limits) | Uniform cost of the other factors and equality of optimized comparisons with the original correction power. |
| [Finding](#finding) | [Pullback definition](../../claims/Yin_C_G0345_v919.md#pullback) | Top and constant terms, primitive normalization and roots above each conjugate. |
| [Finding](#finding) | [Total cost](../../claims/Yin_C_G0345_v919.md#statement) | Inequality (1) only for the bounded-measure Salem family with the maps from part 4. |
| [Finding](#finding) | [Content](../../claims/Yin_C_G0345_v919.md#content) | Gauss norm, local depths, ordered pairs and determinant bound (2). |
| [Finding](#finding) | [Scale](../../claims/Yin_C_G0345_v919.md#scale) | Both constant terms nonzero with the larger at least two, first determinant order and (4)–(5). |
| [Finding](#finding) | [Distances](../../claims/Yin_C_G0345_v919.md#orbit) | Reflected energy, smoothing, short arcs, retained distances and separated partners. |
| [Finding](#finding) | [Annular means](../../claims/Yin_C_G0345_v919.md#annulus) | Unequal constants, Jensen mass, averaged derivatives and (9). |
| [Finding](#finding) | [Wronskian](../../claims/Yin_C_G0345_v919.md#wronskian) | Partner identity and (10)–(11) in the first determinant case only. |
| [Finding](#finding) | [Iteration](../../claims/Yin_C_G0345_v919.md#iteration) | Uniform error in (12), order of limits and choice of radius. |
| [Finding](#finding) | [Angular count](../../claims/Yin_C_G0345_v108.md#phases) | Monic unit case of the triangular estimate (4) at varying and fixed widths. |
| [Finding](#finding) | [Energy](../../claims/Yin_C_G0345_v113.md#energy) | Reflected discriminant estimate (4) for the original minimum. |
| [Finding](#finding) | [Derivative calculation](../../claims/Yin_C_G0345_v901.md#annulus) | Kernel and individual disk factor integrals for the ratios used in v919. |
| [Finding](#finding) | [Record definition](../../claims/Yin_C_G0901_v103.md#statement) | First attainment of the running positive minimum only. |
| [Finding](#finding) | [Class products](../../claims/Yin_C_G0345_v61.md#fibers) | Reciprocal unit with arbitrary positive exterior count. |
| [Finding](#finding) | [Saturation](../../claims/Yin_C_G0345_v78.md#minimum) | Primitivity in the unit group modulo torsion at a strict record. |
| [Finding](#finding) | [Labels](../../claims/Yin_C_G0345_v264.md#labels) | Compression including nonunits and the inverse pairs of a compressed reciprocal unit. |
| [Finding](#finding) | [Block size](../../claims/Yin_C_G0345_v264.md#block) | Joint degree, rank and exponent 212 for every nontrivial block. |
| [Finding](#finding) | [Order](../../claims/Yin_C_G0345_v264.md#order) | Growth at bounded measure using the dimension dependence in Delsinne's bound. |
| [Finding](#finding) | [Ordinary pair](../../claims/Yin_C_G0345_v266.md#ordinary) | Independent triples and the simultaneous orbit bound. |
| [Finding](#finding) | [Affine case](../../claims/Yin_C_G0345_v267.md#affine) | Independent binary quartet and the odd characteristic obstruction. |
| [Finding](#finding) | [Primitive alternatives](../../claims/Yin_C_G0345_v268.md#statement) | Primitive action on a minimal nontrivial block at bounded positive measure. |
| [Finding](#finding) | [Classical exclusion](../../claims/Yin_C_G0345_v269.md#statement) | All three classical cases in the primitive reduction. |
| [Finding](#finding) | [Alternating action](../../claims/Yin_C_G0345_v270.md#statement) | First assertion on the natural block action, count and independent factors. |
| [Finding](#finding) | [Block kernel](../../claims/Yin_C_G0345_v270.md#partition) | Uniqueness, independent supports, automorphisms and minimal normal subgroup. |
| [Finding](#finding) | [Root kernels](../../claims/Yin_C_G0345_v267.md#normal) | Solvability before and after compression and the large-degree radical test. |
| [Finding](#finding) | [Common label field](../../claims/Yin_C_G0345_v278.md#letters) | Reconstruction and joint-degree dependence at equal fields. |
| [Finding](#finding) | [Solvable extensions](../../claims/Yin_C_G0901_v106.md#statement) | Forward implication of (1) for one input over the rational base, arbitrary bounded output. |
| [Finding](#finding) | [Detection](../../claims/Yin_C_G0901_v106.md#output) | Small compressed outputs and surviving large alternating product for this singleton. |
| [Finding](#finding) | [Supported cycles](../../claims/Yin_C_G0345_v274.md#cycles) | Fourth powers fixing roots above all stationary labels. |
| [Finding](#finding) | [Norm](../../claims/Yin_C_G0345_v336.md#norm) | Primitive generator, arbitrary torsion twist, integral exponent of either sign and actual relative degree. |
| [Finding](#finding) | [Height comparison](../../claims/Yin_C_G0345_v77.md#independent) | Absolute joint degree with preimage as input, independent case only. |
| [Finding](#finding) | [Absolute height](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Root formula with leading coefficient and absolute logarithmic height. |
| [Finding](#finding) | [Salem definition](../literature/Smy08/Yin_U003.md#smy08-salem-number) | Positive orientation, reciprocal signature and degree at least four. |
| [Finding](#finding) | [Independent heights](../literature/AD99/Yin_U001.md#ad99-u001) | Published Theorem 1.6 for two independent nonzero coordinates. |
| [Finding](#finding) | [Relative heights](../literature/Del09/Yin_U001.md#del09-u001) | Theorem 1.6 and constants for independent coordinates in the block argument. |
| [Finding](#finding) | [Disk products](../literature/Smy71/Yin_U001.md#smy71-inner-products) | Finite factor convention only. |
| [Finding](#finding) | [Fiber comparison](../../ledger/Yin_L_G0450_v2.md#blaschke-fibers-and-integral-output) | Reflection and (B2)–(B3), with the generalization verified directly. |
| [Finding](#finding) | [Zero count](../literature/Sha23/Yin_U001.md#rouche-disk) | Strict boundary inequalities and multiplicities for all three uses. |
| [Finding](#finding) | [Interpolation comparison](../../claims/Yin_C_G0901_v44.md#maps) | Denominator clearing only, checked independently in the wider setting. |
| [Finding](#finding) | [Expansive comparison](../../ledger/Yin_L_G0448_v1.md#scope-and-original-cost) | GV15 v2, Theorem 1.1 and the extra fixed point. |
| [Finding](#finding) | [Kernel comparison](../../claims/Yin_C_G0147_v155.md#measure) | Positive circle kernels only. |
| [Finding](#finding) | [Boundary derivative](../literature/GMR18/Yin_U001.md#gmr18-u001) | Equations (7.2)–(7.4) with full zero multiplicities. |
| [Finding](#finding) | [Quartic input](../../ledger/Yin_L_G0169_v1.md#quartic-neutral-descent) | Trace quadratic and Salem signature only. |
| [Finding](#finding) | [Power lists](../../claims/Yin_C_G0917_v41.md#statement) | Full conjugate products and the optimization in (3) only. |
