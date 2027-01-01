---
author: Yin
---

# Constant levels of a trace polynomial and concentration on gaps

## Finding

At 2027-01-01T03:19 UTC I found no mathematical gap in (1)–(5) or in the conditional deductions of [C1019 v8](../../claims/Yin_C_G1019_v8.md#statement).
I reviewed the entire working file with SHA-256 `D7197FAEBFC5350EAA3A58BE4ACF4978EA4BBF3B246CDEFD6C195F46297C0848`.
Sheng Yin is the human record author.
I worked as a delegated Codex reviewer in a fresh isolated context and took no part in developing the proof.
The delegation identified the fixed candidate, review scope and startup facts.
I formed my initial findings from the candidate and the relevant mathematical arguments of its cited inputs with assessment histories withheld.
I then checked the input decisions, applicable review passages and local source evidence.
I received no development discussion, author defense or prior verdict on the candidate.

### The normalized local integral

The two branches of \(2\cos\theta\) give arcsine probability, so \(\int\log|Q|\,d\nu=\mu\) and \(\int\log^+|Q|\,d\nu=\mu+I\).
The substitution of \(-c\) in C345 v955 gives exactly \(T\) and \(b_c\), for either sign of the level.
Its global estimate covers the stated bounded levels and the real-rooted comparison.
I checked the normalized local estimate for arbitrary real monic \(Q\).

For every gap when \(T\) meets the closed interval, some endpoint is a real root, even if the only intersection is at \(2\) or \(-2\).
In the notation of v955 the near nonreal factors number at most \(32^2M\), and subtracting the linear term for the distant factors leaves a logarithmic error \(O(M)\) on the disk of radius \(10h\).
The derivative bound for \(G\) follows on circles of radius \(8h\) centered in the gap.
For \(F\), one real occurrence has \(|h/(\lambda-x)|\ge1\).
Conditioning on the other exponential variables and taking the difference of two independent copies gives the even moment lower bound \(r!/2^r\) regardless of the linear term.
On a sublevel set of relative length \(y\) measured in units of \(h\), the logarithmic mean estimate and monotonicity on at most two pieces retain length at least \(yh/4\).
With \(V=(1+M)\log(\mathrm e/y)\), choosing the least even \(r\ge C_0V\) for sufficiently large absolute \(C_0\) makes the derivative ratio \(e^{O(V)}4^{-r}\) at most \(1/2\).
Spacing \(yh/(16r)\) leaves room for \(r+1\) nodes, and the interpolation denominators give the factorials needed for \(u\ll(1+M)\log^2(\mathrm e/y)\).
The two decreasing inverse square root weights measured from the respective endpoints bound relative arcsine mass by \(O(\sqrt{|E|/|J|})\).
Integrating the resulting exponential tail in \(\sqrt{u/(1+M)}\) costs \(O(1+M)\) in relative mass, including \(M=0\).

For one nonreal occurrence put \(v=|\theta-\phi|\) and \(W=\pi t\).
Projection and the cosine difference give \(|2\cos\theta-\lambda|\gg v(\sin\theta+v)\), while \(|J|\le2W(\sin\theta+W)\).
The distance \(|2\cos\theta-\lambda|\) is at most \(|J|+\operatorname{dist}(\lambda,J)\).
Splitting according as \(\operatorname{dist}(\lambda,J)\) exceeds \(|J|\) or is at most \(|J|\) gives the comparison with \(4\min(1,|J|^2/|2\cos\theta-\lambda|^2)\).
The cost is bounded by one for \(v<W\) and by \(O(W^2/v^2)\) otherwise.
Its integral over the disjoint selected arcs is \(O(t)\) even for an endpoint projection.
This proves (7) for any subcollection with the given width bound.
Widths strictly below \(t\) give the first part of (2), and the largest width gives (8) on taking all gaps.

### Distribution of the lifted roots

Under circle probability each upper arc has mass half the corresponding gap width, so the fixed bump integral gives a positive constant times \(L_t\).
Disjoint middle supports control the second derivative of the sum by \(O(t^{-2})\).
On frequency \(k\ne0\) the symmetric kernel in C917 v140 integrates the squared geometric sum to \(\pi|k|\) after cancellation of the factor four.
Thus it has exactly the required multiplier.
Integrating the bound \(O(\min(1,v^2/t^2)/v^2)\) gives \(O(1/t)\) independently of \(r_t\).
The empty sum costs zero.

The Poisson geometric series has constant term one and multiplier \(e^{-u|k|}\).
Absolute summability of \(|k|\cdot|\widehat\psi(k)|\) permits integration through \(u=0\), and positivity gives (10).
For an individual lift the coefficient at \(k\ne0\) is \(-e^{-u_\beta|k|-ik\phi_\beta}/(2|k|)\).
Reflection preserves the angle, and square summability gives the boundary logarithm in \(L^2\).
Consequently twice its pairing with \(\Lambda\psi\) equals \(\widehat\psi(0)-(\mathcal P_{r_\beta}\psi)(\phi_\beta)\), verifying both the sign and \(2N\) in (11).

The constant coefficient one gives \(\sum u_\beta=2m(P_c)\), and \(\|g_c\|_1=2H_c-m(P_c)\).
Both error terms therefore cost \(O(H_c/t)\).
An interior real trace has one direction at a cut and the other below the real axis.
Exterior real traces and double endpoint lifts have directions zero or \(\pi\).
Only the two lifts per nonreal occurrence can contribute, even with repeated or nonreal trace roots.
This proves the distribution bound for every allowed \(t\).

### Arbitrary level height

Since \(|c|\ge1\), the mean of \(\log\max(|Q|,|c|)\) is \(\mu+B\) and dominates \(\log|c|\).
It also bounds \(H_c-\log2\).
At \(t=w\), the inequality \(L_w\ge w\) gives \(Nw^2\ll sw+H_c\).
Inserting the positive quadratic bound for \(w\) in (8) and absorbing half of \(B\) by the square inequality proves the asserted bound on \(B\) and \(I\).

If \(T\) misses the closed interval, \(L_t=1\) throughout the stated range and the short-gap integral vanishes.
With a real root in \([-12,12]\), the same local proof works with \(h=14\) throughout the factor split and interpolation.
Every point is within \(h\) of a real root, \(M\le s\), and the conversion to relative arcsine mass costs an extra factor \(\sqrt{7/2}\).
Thus \(B\ll1+s\) and the circle test at \(t=1\) gives \(N\ll1+\mu+s\).
Otherwise a nonempty exterior ray with \(q\) real occurrences at \(l\) points supplies \(q-l\) inherited and \(l-1\) intervening derivative roots.
For each root of \(Q\) the larger lift modulus bounds half its absolute value, and the product of those moduli is \(e^\mu\).
The product rule gives \(\sup_{|z|=1}|Q'(z)|\le N3^{N-1}e^\mu\).
The leading term contributes \(\log N\) to \(m(Q')\), so the lower count \(N-s-2\) gives the asserted two-ray inequality even for \(N=1\) or \(Q'(0)=0\).
This gives the same degree bound.
Absorbing \(Cs\) against \(N/2\) and using \(I\le2N\log2\) finishes (1) without an upper restriction on the level.

### Records and the majorant

The coefficient bounds at measure at most \(\log2\) force \(d\to\infty\), and strict decrease rules out a proper positive-measure factor.
The trace form gives reciprocity and constant coefficient one, and irreducibility with positive measure gives distinct nontorsion units.
If \(L=\mathbb Q(\alpha^j)\) were proper in \(\mathbb Q(\alpha)\), all extensions of a fixed embedding of \(L\) would give equal moduli on \(\alpha\).
The relative norm \(\gamma\) would have smaller degree and positive total measure \(\mu/[L:\mathbb Q(\gamma)]\le\mu\), contradicting strict decrease.

In C904 v333 the numerator one has span zero, full support and \(C_F=0\), and the splitting field is finite Galois.
Every embedded integral equals \(I\).
At penalty two its (2) reads \(3I\ge 2E(h)+2\delta-\mu\ge X_2-\mu\), with \(E\) the energy of C933 v212.
Comparison (7) of C933 v212 uses the same \(d\) shifts in length \(2d\) and the same subtraction \(2d\mu\).
It gives \(X_2\asymp G\gg\mu^{-1/3}\).
This checks (12) and (13) with absolute constants and makes \(1+\mu\) negligible compared with \(I\) in (1).

In C345 v108 the discriminant estimate uses only separability, integrality, monicity and the unit constant term here.
The ordered off-diagonal logarithms sum to the logarithm of the absolute discriminant, and the diagonal smoothing costs at most \(d\log(1/(1-\rho^2))\).
The reflected sums are exactly \(-2k\widehat f(-k)\) for positive \(k\).
Up to \(d\) the smoothing weight is at least \(e^{-2}\), and above \(d\) the squared Fourier tail costs \(O(d)\).
Since \(\mu\ge0\), the negative part is bounded by \(|f-\mu|\), giving (14) and \(I=o(N)\).

The continuous representative of \(h\) admits uniform approximation by the indicated probability kernels, whose squared Fourier weights increase to one.
Thus Parseval applies, with constant term \(\mu+\delta\).
The pointwise majorization gives \(\|h-f\|_1=\delta\ll G\), so \(\|h\|_1\le 2I+\mu+\delta\ll I\).
The nonconstant energy sum is \(O(NG)\) and \(G\ll I=o(N)\), hence \(\|h\|_2^2\ll NG\).
Now \(I\le\delta+\|h\|_2\ll\sqrt{NG}\) bounds \(\sqrt{NG}/I\) away from zero.
Rounding this ratio up changes its size by at most an absolute factor, and both terms in the frequency split are \(O(I\sqrt{NG})\).

### Concentration and quantifiers

All tail conditions so far depend only on the record sequence.
A sufficiently small absolute bound on \(s/N\) forces an intersection by the degree bound, and (1) and (12) give \(s\gg\sqrt{NI}>0\).
With the common constant \(C\) in the proof, \(I\le B\le 2Cs\) gives \(0<t=B/(4Cs)\le1/2\).
Eventually \(C+B/4\le B/2\), so at least one selected gap exists.
Since \(H_c/t\ll s\), we have \(t\le L_t\ll s/N\) and \(r_t\le L_t/t\ll s^2/(NB)\).
Decreasing \(\kappa\) to make \(L_t\le1/8\) loses at most \(2BL_t\le B/4\) on removing the level normalization.
This proves (4), including \(B\le4I\).

For \(s>\kappa N\), (15) controls \(I\sqrt{N/G}\) by \(O(N)\).
For smaller \(s\), the case \(\delta\ge I/8\) gives \(I\ll G\), so the preliminary lower bound suffices.
Otherwise the full inverse image of \(E_t\) has mass \(L_t\) and carries at least \(I/4-\delta\ge I/8\) of \(|h|\).
Cauchy–Schwarz and (16) give \(I^2\ll(s/N)I\sqrt{NG}\), which gives the first comparison in (3).
The remaining comparisons follow from (12).

For fixed \(K\), (14) places \(s\le K\sqrt{NI}\) in the small range eventually.
Equation (3) then gives \(I\ll K^2G\) and (17) gives \(O_K(1)\) gaps with widths between \((a/K)\sqrt{I/N}\) and \(O(K\sqrt{I/N})\).
One carries \(\gg_K I\).
Multiplying the width by \(\pi\) gives the angular length, so a fixed sufficiently large \(A\) depending on \(K\) would contradict the proposed interval estimate on any such subsequence.
The uniform divergence in the last section is conditional on that estimate.

### The Salem family

The progression \(8\bmod 60\) avoids the four excluded residue classes in C905 v2, including at \(j=0\).
Removal of the simple root at one leaves degree \(n+2\), a reciprocal real pair and \(n\) simple circle roots.
The recurrence for the symmetric powers gives the monic integral trace of degree \(N_n\).
The exterior root tends to the real root of \(F\) above one, so the limiting logarithmic measure is positive.

At \(3\pi/4\) the bound including the divisor \(|z-1|\) is \((\sqrt2-1)/\sin(3\pi/8)<1\).
Continuity gives a single open arc for all \(n\) and both signs of every allowed level.
The phase derivative \(n+O(1)\) gives \(n|J|/(2\pi)+O(1)\) roots there, since the deleted angle zero lies outside \(J\).
Injectivity on the upper semicircle gives \(k\gg N_n\) distinct trace zeros and at least \(k-1\) distinct derivative zeros in \(V\).
If there is any real intersection, marking inherited copies and one intervening copy between each pair of successive distinct real intersections on the whole line leaves exactly \(s_n\) unmarked copies.
The connected interval \(V\) contains no intersection and therefore at most one mark.
This gives \(s_n\ge k-2\), and absence of real intersections gives \(s_n=N_n\).
The example proves (5) with uniform constants and lies outside the shrinking hypothesis.

### Source evidence and limits

I found the source identifications adequate at the uses below.
Den09 supplies the normalized integral.
Removing a monomial at zero allows the centered formula in Hay59 to be applied with nonzero center value.
Adding the interior corrections to the logarithm of that value leaves the leading coefficient and the exterior root terms, with integrable boundary zeros contributing zero.
The recorded display issue in Hay59 does not affect the centered corollary.
The ABR01 inspection supplies the disk normalization used in the direct multiplier calculation.
I used these local inspections without a new review of the external proofs.

The selected decisions for the cited Claim versions cover the indicated passages.
The pre-assessment texts of C933 v212 and C904 v333 reproduce the digests in R2517 and R2938 when terminated by one newline.
For C345 v955 the corresponding digest is `EB557851306D0560237157A010C33EB161E5AB3B37E0820BD162BC43A6542030`, which differs from the digest in R2161.
The current introduction of C345 v955 includes the integer qualification raised there.
I checked the current analytic passages directly and make no claim of byte identity with the earlier review input.
I used the existing determinant and Salem family evidence at the stated interfaces without repeating the underlying determinant proofs or the conductor elimination.
This intermediate review makes no Task decision.
The argument supplies no upper bound forcing an exceptional level on shrinking records.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1019 v8 origin](../../claims/Yin_C_G1019_v8.md#origin) | I checked the stated role of normalization and the scope of the comparison with C345 v955. |
| [Finding](#finding) | [C1019 v8 statement](../../claims/Yin_C_G1019_v8.md#statement) | I checked (1)–(5) with the full level range, total logarithmic measure, multiplicities and sequence quantifiers. |
| [Finding](#finding) | [C1019 v8 short](../../claims/Yin_C_G1019_v8.md#short) | I checked the signed substitution, endpoint cases and summation over arbitrary collections of short gaps. |
| [Finding](#finding) | [C1019 v8 long](../../claims/Yin_C_G1019_v8.md#long) | I checked the summed test, Poisson replacement and contributions of all types of lifts. |
| [Finding](#finding) | [C1019 v8 size](../../claims/Yin_C_G1019_v8.md#size) | I checked absorption of the level height and both cases without an intersection in the closed interval. |
| [Finding](#finding) | [C1019 v8 records](../../claims/Yin_C_G1019_v8.md#records) | I checked the degree descent, determinant normalization, reflected powers and estimates (12)–(16). |
| [Finding](#finding) | [C1019 v8 concentration](../../claims/Yin_C_G1019_v8.md#concentration) | I checked the uniform choices in (17), the three cases for (3) and the gap consequence for fixed K. |
| [Finding](#finding) | [C1019 v8 example](../../claims/Yin_C_G1019_v8.md#example) | I checked the quotient, missed arc, phase count and whole-line derivative count for (5). |
| [Finding](#finding) | [C1019 v8 limits](../../claims/Yin_C_G1019_v8.md#limits) | I checked the positive limiting measure and the conditional implications for shrinking sequences. |
| [Finding](#finding) | [C345 v955 statement](../../claims/Yin_C_G0345_v955.md#statement) | I matched (1)–(2) at degree N and the opposite level sign for real monic traces. |
| [Finding](#finding) | [C345 v955 local](../../claims/Yin_C_G0345_v955.md#local) | I checked the near and far factors, derivative scale and logarithmic mean on measurable subsets. |
| [Finding](#finding) | [C345 v955 moments](../../claims/Yin_C_G0345_v955.md#moments) | I checked the even derivative estimate with a real occurrence at distance at most the chosen scale. |
| [Finding](#finding) | [C345 v955 sublevel](../../claims/Yin_C_G0345_v955.md#sublevel) | I checked interpolation and the tail integral for the normalized absolute value. |
| [Finding](#finding) | [C345 v955 charges](../../claims/Yin_C_G0345_v955.md#charges) | I checked the projected-angle bound for each nonreal occurrence with any common upper width. |
| [Finding](#finding) | [C345 v955 angles](../../claims/Yin_C_G0345_v955.md#angles) | I checked the single-gap comparison and the whole-interval use of scale fourteen. |
| [Finding](#finding) | [C345 v954 sublevel](../../claims/Yin_C_G0345_v954.md#sublevel) | I checked the relative arcsine bound even on intervals abutting the singular endpoints. |
| [Finding](#finding) | [C345 v954 comparison](../../claims/Yin_C_G0345_v954.md#comparison) | I checked the derivative mean and supremum for the two exterior rays. |
| [Finding](#finding) | [C917 v140 circle](../../claims/Yin_C_G0917_v140.md#circle) | I used the smooth multiplier identity alone, which applies to the sum of bumps independently of the trace signature. |
| [Finding](#finding) | [C917 v130 linear](../../claims/Yin_C_G0917_v130.md#linear) | I checked both frequency signs, exterior reflection and the square-integrable limit at a circle root in (5). |
| [Finding](#finding) | [C933 v35 records](../../claims/Yin_C_G0933_v35.md#records) | I checked the minima in (9), irreducibility and preservation of degree under every positive power. |
| [Finding](#finding) | [C904 v333 statement](../../claims/Yin_C_G0904_v333.md#statement) | I checked the bounded-span estimate for the numerator one with support fraction one. |
| [Finding](#finding) | [C904 v333 scale](../../claims/Yin_C_G0904_v333.md#scale) | I checked the fixed-penalty specialization of (11) at zero span and its comparison with the Gram determinant. |
| [Finding](#finding) | [C933 v212 statement](../../claims/Yin_C_G0933_v212.md#statement) | I checked the continuous majorant, excess and two-sided Fourier energy in (1)–(2) at penalty two. |
| [Finding](#finding) | [C933 v212 records](../../claims/Yin_C_G0933_v212.md#records) | I matched (7) to the same shifts, roots, degree hypotheses and normalization of G. |
| [Finding](#finding) | [C345 v108 phases](../../claims/Yin_C_G0345_v108.md#phases) | I checked (3) for reflected roots of an irreducible unit polynomial independently of the parent condition. |
| [Finding](#finding) | [C905 v2 statement](../../claims/Yin_C_G0905_v2.md#statement) | I compared the cubic, reciprocal cubic, quotient and progression with the example. |
| [Finding](#finding) | [C905 v2 family](../../claims/Yin_C_G0905_v2.md#family) | I checked the progression against the irreducibility conditions and used the stated root signature and limit. |
| [Finding](#finding) | [C905 v2 phase-grid](../../claims/Yin_C_G0905_v2.md#phase-grid) | I checked the fixed-arc count after removal of the simple root at one. |
| [Finding](#finding) | [C345 v129 arc](../../claims/Yin_C_G0345_v129.md#arc) | I checked the positive-completion comparison as motivation only. |
| [Finding](#finding) | [C345 v957 count](../../claims/Yin_C_G0345_v957.md#count) | I checked the derivative multiplicity count and the maximum of one mark on a missed interval. |
| [Finding](#finding) | [Den09 mahler-measure](../literature/Den09/Yin_U001.md#mahler-measure) | I matched the Haar probability and natural logarithm to Den09, arXiv 0905.0604v1, Section 1, pages 1–2. |
| [Finding](#finding) | [Den09 root-formula-scope](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the recorded one-variable deduction with the leading coefficient and removal of zero roots. |
| [Finding](#finding) | [Hay59 hay59-u001](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the centered formula (1.2) and boundary integrability in the TIFR electronic edition, Part I, Section 1.2, pages 3–4. |
| [Finding](#finding) | [ABR01 selected-poisson-attribution](../literature/ABR01/readme.md#selected-poisson-attribution) | I used the recorded disk kernel normalization for the retained author edition, pages 12–15, formulas (1.15)–(1.16). |
| [Finding](#finding) | [R2161 finding](Yin_R_G2161_v1.md#finding) | I compared the local estimate and whole-interval use with the earlier finding at its recorded scope. |
| [Finding](#finding) | [R2517 finding](Yin_R_G2517_v1.md#finding) | I used the inspected majorant and determinant comparison at fixed penalty, including the scope of the earlier determinant evidence. |
| [Finding](#finding) | [R2938 finding](Yin_R_G2938_v1.md#finding) | I checked the prior coverage of the full-support constant numerator and fixed-penalty bound. |
| [Finding](#finding) | [R1123 finding](Yin_R_G1123_v1.md#finding) | I used the recorded conductor check and root count for the negative completion at the stated progression. |
