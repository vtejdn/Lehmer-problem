---
author: Yin
---

# Independent review of the degree excess for quadratic interpolation in C904 v321

## Finding

I found no mathematical gap in the existence of the selection (1), the bound (3) under (2) or the polynomial consequence (4).
The implied constants can be absolute, with the starting index depending on the sequence and the rates in (2).
The result supplies a necessary degree bound for the given interpolants.
The proof gives no construction forcing an interpolant below that bound on the hypothetical selected records.
This intermediate review makes no Task assessment.

I conducted this isolated review for Sheng Yin at 2026-12-30T13:27 UTC as a separate agent with no role in developing the proof.
I checked the entire working candidate [C904 v321](../../claims/Yin_C_G0904_v321.md#statement) with SHA-256 `25C8F206752846316E418DB5D7534C657F378E3FFBCC7CCFD731EA0F62C1181E`.
The delegation supplied the Task context and identified the adoptions of v318 and v319, including the reference to R2886.
I formed my initial findings from the candidate and the cited mathematical passages with Claim assessment histories withheld.
I then checked the relevant decisions, earlier findings and source evidence at their actual interfaces.
I used no development dialogue or author defense.

### Selection and the degree estimate before selection

The ceiling supplied by the integer constant two bounds the coefficients in each fixed degree \(j\) by \(2\binom ji\) at position \(j-i\).
Thus the minima are attained and positive in each bounded range.
Failure of the gap gives infinitely many strict drops tending to zero.
Below \(\log 2\) a minimizer at a drop has unit extreme coefficients after excluding a removable zero, and a proper factor of positive measure would contradict strictness.
The strict Smyth threshold then gives reciprocity on the tail.
If the field of a positive power were smaller, all extensions of a given embedding of that field would give the root the same modulus.
The relative norm would have smaller degree and positive total measure at most \(\mu\), again impossible.

When (1) fails beyond a fixed cutoff, the cap at one is inactive there.
Taking the first degree attaining the minimum through half the current degree gives a strict drop or enters the bounded initial range.
The logarithms of the degrees charged along this chain are spaced by at least \(\log 2\).
Consequently the sum of the increases of \(\log M\) is bounded uniformly by a first term and a constant times the convergent integral of \(1/(x(\log x)^2)\).
The initial positive minimum then contradicts shrinking, proving existence of the stated selection.

In v310 the orbit covering and integer order class give (3) before the comparison with the minimum through the square root of the degree.
Here \(q\ge b\ge d^{2/3}\) and \(\exp(12H_0)=(\log d)^{o(1)}\) satisfy both strict size conditions eventually.
The choice \(\epsilon=\kappa/2\) lies in \((0,1/2]\) and (1) gives \(\log(2/\kappa)=O(\log\log d)\).
All three costs in that estimate sum to \(o(\log d)\).
The returned degree is \(d^{o(1)}\), and the measure lies between \(e^{-\kappa/2}\mu>0\) and \(e^{\kappa/2}\mu< M(\lfloor d/2\rfloor)\).
This proves the height test with the new selection.

### Scaling and the two height bounds

A common scalar making \(U\) monic preserves the values of the quotient, \(V_0\) and the radial sum of the denominator.
The inequality \(r>k+1\) leaves \(U^2\) alone at degree \(2r\).
The \(b\) distinct nodes are zeros, giving (5) with \(0\le e\le b\).
At a finite prime division of the pair by a coefficient of maximal modulus leaves a nonzero reduced pair.
Vanishing of the reduced quadratic would force both entries to be nonzero and their ratio and its inverse to be integral over the residue polynomial ring.
Clearing a coprime denominator makes both polynomials, hence constants, contrary to their sum \(T+\bar a\), also in characteristic two.
Multiplicativity and the unit coefficient norm of \(B\) give (6), and triangular recovery from the highest Laurent term preserves each coefficient maximum.
Factoring the monic \(C\) gives \(L-L_\infty=2J_0\).
The \(u\) conjugate blocks partition the inverse pairs, giving mean radial sum \(\mu/u\) and sum at most \(\mu\) at each embedding.

In v315 the signed integral comparison through (1) works at each embedding for arbitrary complex coefficients.
With \(A=Z(t)\), second entry \(V(t)\), coefficient \(D(t)\), power two and exponent bound \(r\), the difference is \(4F(t)\).
The top derivative coefficient is \(2\gamma(2r-2k-2)\ne0\).
Its logarithm enters with negative sign and cancels the leading scalar in \(\bar m(V)\), while \(\bar m(Z)\le T_\infty(Z,V)\) absorbs one copy of the joint integral.
The residual logarithm costs at most \(\log(1/\delta)+O(1)\) since \(r\le b\).
The cost of \(I(D)\) and recovery of \(U\) is \(O(1+h(a))\).
Adding \(J_0\) proves the first bound of (7) for fractional coefficients.

At each embedding the joint integral dominates zero by monicity of \(U\) and dominates \(\log|\sigma\gamma|\) by the root formula for \(V\).
Thus \(I(V)\le I(V_0)+T_\infty(U,V)\), and the product formula gives \(\bar m(V)\ge-J_0\).
Splitting off \(\log|V|\) bounds the mean positive logarithm of the maximum by \(I(V)+T_\infty(U,V)-\bar m(V)\).
The pointwise quadratic bound and (2) now give \(I(F)\ll D_0+L\).
The absolute logarithm costs at most twice this in mean by \(\bar m(F)\ge0\), proving the second bound of (7).

### Coefficients of order equal to the multiplicity

Coprimality implies \(V(v)\ne0\) at every cofactor root.
At \(d_v=0\) differentiation leaves \(-\lambda V(v)^2\ne0\), forcing \(s=1\).
Otherwise the factor with constant \(d_vV(v)\) is a unit of the formal series ring, so its companion vanishes through order \(s-1\).
The coefficient at order \(s\) gives (8) even when \(B(v)=0\), in which case \(F_s(v)=0\).
The coefficient \(C_s(v)=\prod_{h\ne i}(v-v_h)^{s_h}\) always survives.

For \(R_0>1\), integrality of \(a\) gives \(|d_v|_{\mathfrak p}=R_0\) and \(|\lambda|_{\mathfrak p}\le R_0\).
Each numerator term in the recurrence has modulus at most \(R_0^{2-j}\) by induction.
The terms involving \(V_{s-j}\) in (8) therefore cost at most \(p_{\mathfrak p}R_0^{k+1-s}\) each before the outside factor.
The \(U_s\) bound dominates this, since \(r>k+1\).
After multiplication and division by \(B(v)\) the exponent is \(r+k+1-s-b\le r+k-b\).
For \(R_0\le1\) direct translation of \(C\) uses integral binomial coefficients and (6), giving (9) in all cases.

### Boundary logarithms and Green terms

Factoring \(X^mD(t)\) gives (10) with one interior zero per positive depth and zero Green contribution at boundary roots, including double roots over \(\pm2\).
For the radius \(b^{-16}\), the depth changes by at most \(b^{-8}\) by v316 (8).
The other lift of \(v\) has distance at least \(e^R-1\) from the closed disk, giving \(|z'-z|\le b^{-13}\).
This is negligible against \(1-|z|\gg b^{-3}\) in both parts of the Poisson kernel.
Dropping the nonpositive Green terms and extracting the Fourier coefficient on that circle costs \(16j\log b\) in (11).

The product formula bounds the mean negative logarithm of nonzero \(d_v\) by \(h(d_v)\le h(a)+\mathfrak h(v)+O(1)\).
For the series bound the exponent in every product at index \(j\ge2\) is \(2j-2\), and one more power absorbs \(j/|d_v|\) since \(j\le b\).
Taking the maximum over the convolution terms and paying the logarithm of their count keeps the Poisson cost independent of \(s\).
The two degree costs in (8) total at most \((r+k)R\), also covering \(2kR\) at a branch value.
For \(B(v)\ne0\), removing exactly \(s\) singular logarithms in (10) gives the two corrections \(-s\log(1-|z|^2)\) and \(-s\log|1-z^{-2}|\).
The first is nonnegative and the second is at least \(-s(2R+\log 2)\).
Subtracting (13) leaves \((r-k)R\) and both Green losses in (14).

### Sampling on a different list

The quadratic modulus inequality bounds \(g\) by the displayed sum in the candidate almost everywhere.
The scalar terms cost \(O(n(D_0+L))\) by (7), and v319 (1) handles \(|f|\) for the original product.
When \(k=0\), \(V_0=1\).
For \(1\le k\le b\) the auxiliary polynomial has \(b\) distinct integral traces because the \(2b\) roots of \(X^{2b}+1\) form inverse pairs without fixed points.
Its logarithm has mean zero and positive part at most \(\log2\).
Monicity bounds the mean absolute logarithm of \(V_0\) by \(2I(V_0)\).
The weighted sum of its root heights equals \(\bar m(V)\) plus the normalized finite log norms of \(V\), by cancellation of the leading scalar.
This is at most \(T(U,V)\), so the auxiliary \(W\) is \(O(D_0+L)\).

At the same damping \(q\), v319 (8) therefore gives the required weighted energy for \(V_0\), and the original fixed \(J\) retains its unweighted energy bound.
Writing \(S_m\) for the weighted sum of the real parts of the \(m\)-th powers of the denominator representatives, the smoothed logarithm has energy \(2\sum_{m\ge1}q^{2m}S_m^2/m\le E_{V_0}\).
Absolute value contracts this energy by v319 (9).
For each linear factor the original logarithm minus its damped value is at most \(\epsilon/2\) almost everywhere and has mean zero, giving total absolute error at most \(2k\epsilon\).
The kernel maximum \(O(b^3)\) then costs \(O(nb^4\epsilon)\).
Kernel comparison and positivity extend the damped sum to all of \(J\).
Evenness gives a Fourier pairing bounded by \(\sqrt{E_{V_0}E_J}\) for its nonconstant part, with no membership or separation condition between the lists.
Cauchy–Schwarz over embeddings gives exactly \(O(A_*)\) for this term in (15).

### The fixed band and descent

The product formula on the surviving \(C_{s_i}(v_i)\) bounds \((b-r-k)H_{\rm fin}\) by \(2nJ_0\) plus the mean archimedean log of their product, where \(H_{\rm fin}\) is the finite part of \(H\).
This is precisely the upper direction in v319 (2).
The greedy injection of v319 (3) includes every zero-distance pair at the retained depths.
It charges each matched original node once, so the mean cost is at most \(\mu/u+O(nb^{-6})\).
Shallow depths cost \(nb^{-3}\).
For the remaining indices (14) applies, with both Green sums bounded by v319 (2)–(3) and the positive Poisson terms by (15).
The weighted error from (12) and (14) is \(O(p(\Lambda+h(a))+L)\).
Under (16) both degree divisors are at least \(\delta b/2\), and the matched term keeps coefficient one in (17).

If \(L>0\), a maximizing dyadic band chosen before embedding gives \(H>0\), \(L\ll S\Lambda H\) and \(nS\le e\).
Thus \(n(D_0+L)\ll e(D_0+\Lambda H)\).
In \(A_*\), the bounds \(D_0+\Lambda H\le D_0(1+H)\) and \(\Lambda+H\le\Lambda(1+H)\) give the factor \(\Lambda^{3/2}\sqrt{D_0}\) in (18).
With \(eD_0\le b\), the other numerator terms are bounded by \(O(\sqrt{beD_0}(1+H))\), and \(nb^{-3}\) is absorbed in (19).

Condition (20) gives \(e=o(\delta b)\) and \(eD_0\le b\) eventually.
Condition (2) gives \(\delta b\to\infty\), so \(r+k=b+e-\delta b-1<b-2\).
Unequal discriminant classes allow one flip among \(b-1\) nodes, with at most one further flip.
For mixed coherent signs, exchanging two opposite positions and correcting parity on two remaining equal signs gives a positive lift changing exactly two choices.
In either case the cross product of the two presentations is nonzero at a changed node since both denominators survive, and has too many other zeros for its degree.
For a coherent assignment the same comparison on all nodes gives the original quotient or \(w-U/V\).
Reduced pairs are proportional, and numerator monicity forces the two possibilities \((U,V)\) and \((U-wV,-V)\), both preserving \(F\).
Hence \(C\) descends to \(E\), and every whole multiplicity band is invariant over \(E\), including in a tie for the maximum.

The product over the \(u\) embeddings of the band of distinct roots gives a monic rational polynomial of degree \(2un\le 2ue=o(d)\).
Its archimedean measure is \(u\) times the archimedean part of \(H\).
Primitive scaling makes every finite coefficient norm one, so the logarithm of its positive leading coefficient equals \(uH_{\rm fin}\) by multiplicativity on the quadratics and permutation of the primes.
This gives \(m(Q)=uH>0\) even if all the height is finite, preserving coincidences across embeddings.
Writing \(c=C_1\sqrt\eta\le1/5\), (19)–(20) give
\[
  \frac{uH}{\mu}\le\frac{1+c\kappa}{1-c\kappa\mu/u}
      \le 1+\kappa/2 < e^\kappa \le \frac{M(\lfloor d/2\rfloor)}{\mu}.
\]
The middle weak inequality uses \(\mu/u\le1\) and \(0<\kappa\le1\).
This contradicts the earlier minimum uniformly as \(\kappa\) decreases.

### Zero height and the exponents

If \(L=0\), including \(e=0\), every quadratic above a cofactor root has integral roots with all conjugates on the circle.
Bounded integer coefficients for the polynomials of their powers force repetition and hence torsion.
By (6) the finite maxima of \((V^2,F)\) are \(p_{\mathfrak p}^2\).
The archimedean maximum is at most \(2+|w|\) times the square of the old maximum.
Equations (2) and (7) therefore give joint height \(o(\log\log d)\) independently of \(I(V_0)\).
Both roots above each original node are actual poles since \(V(t_j)\ne0\), and all other nonzero poles are torsion.
The height test excludes this case too, proving (3).

For a polynomial of degree at most one the identity \(U(w-U)=1\) is impossible since polynomial units have constant sum.
The nonzero difference would have degree at most two and vanish on the block, also impossible.
Divisibility now gives \(r\ge b/2\), so for \(r\le b\) the constant denominator gives \(\delta\ge1/2-1/b\) and \(D_0=\Lambda\), even after common rescaling.
The bound is immediate at larger degrees, and for \(r<b\) interpolation at the algebraic nodes already gives algebraic coefficients.
Squaring the error factor in (19) explains \(\Lambda^3D_0\) in (3) and hence \(\Lambda^4\) in (4).
Voutier gives the lower bound for \(d h(x)=\mu\) at any record root.
The powers of \(\log d\) in the denominator of \(\mu\kappa/u\) sum to \(3+1+36=40\), and the numerator retains \(3-2=1\) power of \(\log\log d\).
Squaring and using \(\Lambda\le\log d\) yields \(84\) and \(2\) respectively.
Since \(b\ge d^{2/3}\), the stated \(b^{1-o(1)}\) lower bound follows.

### Evidence and limits

I found the source evidence sufficient at the interfaces below.
The mathematical bodies of C933 v35 and C904 v310, v313–v319 through the last prose newline in UTF-8 with LF endings match the digests in their respective selected reviews.
I relied on the unchanged inputs only at the indicated scopes and checked the changes in v321 independently.
I accepted the cited external statements after checking the recorded editions, hypotheses and applications, including the centered formula for circle zeros and the unnumbered theorem of Voutier in the author edition.
The normalization issue recorded for Den09 concerns absolute height, and the total logarithmic measure used here includes the leading coefficient.
I did not re-audit the original external proofs or the entire earlier research chain.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C904 v321 context](../../claims/Yin_C_G0904_v321.md#origin) | I distinguished the two selections and the earlier polynomial comparison. |
| [Finding](#finding) | [C904 v321 statement](../../claims/Yin_C_G0904_v321.md#statement) | I checked the quantifiers, normalization, selection, asymptotic hypothesis and both degree bounds. |
| [Finding](#finding) | [C904 v321 selection](../../claims/Yin_C_G0904_v321.md#comparison) | I checked the summable increases and the preselection estimate with relative log error equal to half the capped gap. |
| [Finding](#finding) | [C904 v321 finite norms](../../claims/Yin_C_G0904_v321.md#local) | I checked monic scaling, reduction in every characteristic, factorization and (5)–(6). |
| [Finding](#finding) | [C904 v321 joint height](../../claims/Yin_C_G0904_v321.md#height) | I checked the leading coefficient cancellation, finite cost and both estimates in (7). |
| [Finding](#finding) | [C904 v321 higher coefficients](../../claims/Yin_C_G0904_v321.md#orders) | I checked (8)–(9) at every multiplicity, including branch values and shared roots. |
| [Finding](#finding) | [C904 v321 disk calculation](../../claims/Yin_C_G0904_v321.md#disk) | I checked (10)–(14), the derivative of the trace map and the signs of both Green losses. |
| [Finding](#finding) | [C904 v321 sampling](../../claims/Yin_C_G0904_v321.md#sample) | I checked (15) for the original product and the separate list of denominator roots. |
| [Finding](#finding) | [C904 v321 height band](../../claims/Yin_C_G0904_v321.md#group) | I checked (16)–(19), the coefficient one and the choice of a fixed whole band. |
| [Finding](#finding) | [C904 v321 degree descent](../../claims/Yin_C_G0904_v321.md#degree) | I checked (20), conjugation of the reduced pair, primitive scaling and the positive measure contradiction. |
| [Finding](#finding) | [C904 v321 poles and exponents](../../claims/Yin_C_G0904_v321.md#poles) | I checked zero height, actual poles, the empty cofactor and the polynomial specialization with both logarithmic powers. |
| [Finding](#finding) | [Individual continuation](../../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) | I identified the cited continuation as context for this review. |
| [Finding](#finding) | [Common contract](../../tasks/Yin_T_G0002_v1.md#contract) | I compared the normalization and unrestricted objective with the scope of the interpolation result. |
| [Finding](#finding) | [C933 v35 strict records](../../claims/Yin_C_G0933_v35.md#records) | I checked attainment, irreducibility, reciprocity and the degree of every positive power. |
| [Finding](#finding) | [C904 v310 pole test](../../claims/Yin_C_G0904_v310.md#statement) | I checked the field, actual poles, uniform hypotheses and conclusion of (3) before selection. |
| [Finding](#finding) | [C904 v310 moving evaluations](../../claims/Yin_C_G0904_v310.md#block) | I checked how the two size conditions give a half block with few exceptions. |
| [Finding](#finding) | [C904 v310 orbit coverage](../../claims/Yin_C_G0904_v310.md#cover) | I checked survival of poles in the phase sum and the dependence on the block count. |
| [Finding](#finding) | [C904 v310 integer degree estimate](../../claims/Yin_C_G0904_v310.md#short) | I checked the single order class and the three costs in the degree bound before imposing the older selection. |
| [Finding](#finding) | [C904 v313 local heights](../../claims/Yin_C_G0904_v313.md#places) | I checked the product formula, invariance under extension and finite multiplicativity. |
| [Finding](#finding) | [C904 v314 trace blocks](../../claims/Yin_C_G0904_v314.md#statement) | I checked the block count, size, action and common integral shift on the tail. |
| [Finding](#finding) | [C904 v314 fields](../../claims/Yin_C_G0904_v314.md#fields) | I checked the block stabilizer, node degree, distinct branches and conjugate product. |
| [Finding](#finding) | [C904 v314 trace substitution](../../claims/Yin_C_G0904_v314.md#height) | I checked finite coefficient recovery and the averaged block measure. |
| [Finding](#finding) | [C904 v314 square classes](../../claims/Yin_C_G0904_v314.md#classes) | I checked the sign changes available on any set of all but one label. |
| [Finding](#finding) | [C904 v314 coherent choices](../../claims/Yin_C_G0904_v314.md#ratios) | I checked equivariant ratios, the simultaneous sign character and positive lifts. |
| [Finding](#finding) | [C904 v314 placements](../../claims/Yin_C_G0904_v314.md#choices) | I checked how parity correction exchanges opposite signs at just two nodes. |
| [Finding](#finding) | [C904 v315 power inequality](../../claims/Yin_C_G0904_v315.md#statement) | I checked the integral hypotheses and the scope of the signed inequality at a single embedding. |
| [Finding](#finding) | [C904 v315 derivatives](../../claims/Yin_C_G0904_v315.md#comparison) | I checked the use of (7)–(8) in (1) before taking an integral norm of an extreme coefficient. |
| [Finding](#finding) | [C904 v316 heights](../../claims/Yin_C_G0904_v316.md#statement) | I checked (1), including finite contributions and the comparison with absolute height. |
| [Finding](#finding) | [C904 v316 radial estimates](../../claims/Yin_C_G0904_v316.md#coefficients) | I checked the square root modulus in (8) and the negative logarithm in (13). |
| [Finding](#finding) | [C904 v317 linear factors](../../claims/Yin_C_G0904_v317.md#poisson) | I checked (9) at interior, exterior and boundary zeros and its use in (10) of v321. |
| [Finding](#finding) | [C904 v318 earlier result](../../claims/Yin_C_G0904_v318.md#statement) | I checked the earlier selection and degree bound as comparison only. |
| [Finding](#finding) | [C904 v318 descent](../../claims/Yin_C_G0904_v318.md#descent) | I checked the square class argument and (7) for a product over a stable set of distinct roots. |
| [Finding](#finding) | [C904 v318 bounded powers](../../claims/Yin_C_G0904_v318.md#selection) | I checked the torsion conclusion for integral roots whose conjugates all lie on the circle. |
| [Finding](#finding) | [C904 v319 sampling estimates](../../claims/Yin_C_G0904_v319.md#statement) | I checked all hypotheses of (1)–(3) for the original product and the applicable bounds for the auxiliary product. |
| [Finding](#finding) | [C904 v319 multiplicities](../../claims/Yin_C_G0904_v319.md#multiplicity) | I checked (4) and the control of squared multiplicities for the auxiliary energy. |
| [Finding](#finding) | [C904 v319 angular energy](../../claims/Yin_C_G0904_v319.md#energy) | I checked distinct and weighted lists, the logarithmic upper bound in (2) and the two uses of (8). |
| [Finding](#finding) | [C904 v319 Fourier pairing](../../claims/Yin_C_G0904_v319.md#sampling) | I checked absolute value contraction, the signed smoothing estimate and the use of a separate evaluation list. |
| [Finding](#finding) | [C904 v319 regularization](../../claims/Yin_C_G0904_v319.md#green) | I checked positivity, repeated points and the directions of the comparisons in (10). |
| [Finding](#finding) | [C904 v319 matching](../../claims/Yin_C_G0904_v319.md#matching) | I checked coincident points, the injective radial cost and the Green bound for unmatched labels in (3). |
| [Finding](#finding) | [Den09 Mahler measure](../literature/Den09/Yin_U001.md#mahler-measure) | I used Section 1 of the first arXiv version, pages 1–2, for the probability integral, leading term and Laurent shifts. |
| [Finding](#finding) | [Den09 height qualification](../literature/Den09/Yin_U001.md#height-normalization-finding) | I checked the distinction between absolute height and the total logarithmic measure. |
| [Finding](#finding) | [Vou96 explicit bound](../literature/Vou96/Yin_U001.md#height) | I checked the author edition arXiv 1211.3110v1, pages 1 and 3, for the unnumbered theorem on a nonzero nontorsion root of degree \(d\). |
| [Finding](#finding) | [Hay59 centered Jensen formula](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the TIFR edition, Part I, Section 1.2, (1.2), including boundary zeros and the recorded display issue. |
| [Finding](#finding) | [Smy71 reciprocity](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | I checked the strict multiplicative threshold on page 169 for the monic irreducible minimizer. |
| [Finding](#finding) | [Smy08 height and torsion](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I checked absolute height and the Kronecker qualification on page 322 for products with repeated roots. |
| [Finding](#finding) | [BGH21 prime valuations](../literature/BGH21/Yin_U001.md#normalization) | I checked the ideal exponents and absolute norm in Section 2, page 4, used in the finite logarithms. |
| [Finding](#finding) | [Mil22 Galois action](../literature/Mil22/readme.md#finite-splitting-field) | I checked the characteristic zero fixed field and orbit facts in Chapters 2 and 3 used in descending coefficients. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | I checked the earlier coverage of C933 v35 on strict records and the relative norm. |
| [Finding](#finding) | [R2866](Yin_R_G2866_v1.md#finding) | I checked the earlier coverage of v310 on the degree estimate before selection. |
| [Finding](#finding) | [R2875](Yin_R_G2875_v1.md#finding) | I checked the earlier coverage of v313 on local weights, products and extension. |
| [Finding](#finding) | [R2878](Yin_R_G2878_v1.md#finding) | I checked the earlier coverage of v314 on block fields and the two sign cases. |
| [Finding](#finding) | [R2879](Yin_R_G2879_v1.md#finding) | I checked the earlier coverage of v315 on the signed derivative comparison. |
| [Finding](#finding) | [R2880](Yin_R_G2880_v1.md#finding) | I checked the earlier coverage of v316 on radial variation and the discriminant height. |
| [Finding](#finding) | [R2883](Yin_R_G2883_v1.md#finding) | I checked the earlier coverage of v317 on the linear Poisson integral. |
| [Finding](#finding) | [R2885](Yin_R_G2885_v1.md#finding) | I checked the earlier coverage of v318 on the primitive product and torsion argument. |
| [Finding](#finding) | [R2886](Yin_R_G2886_v1.md#finding) | I checked the earlier coverage of v319 on the three sampling and matching estimates. |
