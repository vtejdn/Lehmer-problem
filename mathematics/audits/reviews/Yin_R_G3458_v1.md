---
author: Yin
---

# Independent review of integral moments near the spectral interval in C1039 v4

## Finding

At 2027-01-01T21:03 UTC I found no mathematical gap in the full statement and proof of [C1039 v4](../../claims/Yin_C_G1039_v4.md#statement), including (1)–(12), the exclusions and the total measure bound under the stated matrix hypotheses.
I reviewed the working file of 1 January 2027 with SHA-256 `741710B8D4E21A04E6F7315EC7C945CEB9D13C13FD11F13C388F665240A09930`.
Sheng Yin is the record author.
I was the delegated Codex reviewer in a fresh isolated context and took no part in developing the proof.
I formed my initial findings from the candidate and the cited mathematical arguments with assessment histories withheld.
Only then did I check the fixed input decisions, relevant prior review passages and local source evidence.
The earlier findings concern the inputs and supply no verdict on v4.
I used no proposer dialogue or defense.
This finding covers the intermediate claim alone and gives no Task verdict.

### Finite values with varying fields

A zero image of the variance forces the algebraic element to vanish, so failure of (2) gives strictly positive variance at every embedding.
At an expanding embedding the law is nonconstant, and for \(k\ge1\) every value \(Q_k(x)^2\) with \(x>2\) has just one preimage in the allowed interval.
Indeed the recurrence gives \(Q_k(2\cos\theta)=2\cos(k\theta)\) and \(Q_k(2\cosh u)=2\cosh(ku)\), with strict increase for \(u>0\) and \(k\ge1\).
Thus both variances used in the proof are nonzero algebraic integers, since integration of any integer polynomial gives the corresponding image of an integral linear combination of moments.

For \(1\le k\le g^{-1/2}\) one has \(Q_k^2\le4+\eta\) uniformly, with \(\eta=4\sinh^2(\sqrt g)\).
If \(h=0\), the common second moment of \(Q_k\) is four, and \(Q_k^4\le(4+\eta)Q_k^2\) bounds the variance of the square by \(4\eta\) everywhere.
Likewise \(b_k=\pm2\) bounds the variance of \(Q_k\) by \(\eta\) everywhere.
Either contradicts the integer norm for all sufficiently late stages.

I checked the growing-degree input in C1039 v1 for both uses here.
If every conjugate of the algebraic integer \(t=z+z^{-1}\) lies in \([-2-\epsilon,2+\epsilon]\) with \(\epsilon\to0^+\), both lifts are integral units and \(\bigl|\log|\sigma z|\bigr|\le\operatorname{arcosh}(1+\epsilon/2)\to0\).
As \(\deg(t)\to\infty\), each \(z^j\) for \(j=\pm1,\pm2\) has degree at least \(\deg(t)/|j|\) and height tending to zero.
In C904 v271 (3) over \(\mathbb Q\), the differences of distinct conjugates of these units have nonzero integer norm.
After normalizing distances, the ordered off-diagonal sum in (4) therefore costs at most \(2d(d-1)h(z^j)\) for \(d=\deg(z^j)\).
Reflection into the disk preserves the required lower bound on the kernel by the disk identity, including pairs on opposite sides.
At parameter \(1-1/d\) the diagonal and dilation terms after division by this parameter total at most \((2\log d+1)/d\) for \(d\ge2\).
The height term is \(2h(z^j)\), and replacing the reflected mean by the phase mean in squared modulus costs at most \(4h(z^j)\) by the unit norm.
Hence the phase means vanish in the limit, as do the power means by uniform closeness.
Expansion of \(t\) and \(t^2\) yields limits zero and two.
Counting both embeddings of a complex pair and extending each embedding with equal multiplicity preserves these averages.

Unbounded degrees among the allowed \(b_k\) would give a subsequence with \(\deg(b_k^2-2)\ge\deg(b_k)/2\) tending to infinity, since each stage has finitely many indices.
All conjugates of \(x-2=b_k^2-2\) lie in \([-2,2+\eta]\).
The means of \(\sigma y\) and \(|\sigma h|\) are each at least one and sum to at most \(4-\mathbb E\sigma x+2\eta=2+o(1)\).
On \((0,5]\) the second derivative of \(v-1-\log v\) is at least \(1/25\), which gives the factor 50.
The nonnegative mean logarithms force both variables to tend to one in mean square.
Replacing \(|\sigma h|\) by \(\sigma h\) costs at most \(2\eta\), contradicting the second moment limit for \(x-2\).
Bounded degree and bounded conjugates now bound all integer coefficients of the monic minimal polynomials, giving a single finite set along the tail.

### Limits, atoms and growing intervals

After realizing the fields in a common algebraic closure, diagonal selection fixes each positive index eventually because the cutoff tends to infinity.
Over \(KF\) each restriction to \(F\) occurs, and a repeated restriction to \(K\) simply repeats its probability.
The lift keeps total mass one even at the endpoints, and the correction in (5) lies between zero and \(2(\cosh(kg)-1)\).
This gives uniform convergence for each fixed frequency at fixed \(\tau\).
For any sequence of these probabilities the quantile pushes Lebesgue probability to the lifted law by its sublevel lengths.
Rational diagonal selection and monotonicity squeeze the quantiles at every continuity point of the left supremum, with only countably many exceptions.
Bounded convergence after mapping back to the circle gives a probability limit.
The kernels in the proof have mass one by orthogonality and are bounded by \(4/(N|1-z|^2)\) away from one.
They give uniform approximation by trigonometric polynomials, so (6), conjugation and total mass determine every continuous integral.
A violating sequence of embeddings of a given type would therefore have a converging subsequence contradicting the violation.

For (7) the starting index contributes only a factor of modulus one to the geometric sum.
Splitting at distance \(h\) gives both stated terms, with the diagonal counted at full mass.
For a fixed atomless measure, compactness of the centers rules out masses bounded below by a positive constant in shrinking balls.
For a finite tuple of atoms let \(B\) bound the finitely many center exponents in the return argument.
Every sufficiently late block of \(B+1\) indices contains a return, by subtracting a center exponent from the final index.
Each forbidden shifted coefficient set has density zero by (7), so deleting finitely many such sets leaves arbitrarily large returns.
Exhausting the countably many atoms and shifts across the finitely many types gives one sequence for all of them.

For each fixed \(k\ge0\), truncating the atomic sums costs at most their omitted mass before the factor two.
The entire tuple \((\tau b_{n_j+k}^*)_\tau\) lies in the finite image of \(\mathcal E\) under the joint embedding map, so its limit is attained by one \(a_k\).
The joint image argument needs no closure of the finite set under conjugacy.
All images of \(a_0-1\) are in \([-1,1]\), so unless it vanishes they have modulus one by the norm.
An image of \(a_0\) equal to zero or two fixes that rational value globally, and two is excluded.
Thus (8) holds simultaneously.
For \(w=1/2\) the exact identities for all \(a_k\) are available before evaluating at \(k=n_j\).
The resulting tuples tend to the all-ones tuple by the returns alone and must eventually equal it.
Equality of real parts forces \(z^l=1\) at every atom for a single fixed positive \(l\).

The power map has finite fibers, so the remaining limiting measures are atomless.
Fixed closed arcs around one with null boundary have uniformly converging masses by continuous upper and lower bounds.
A slow diagonal choice works for every type, giving \(\kappa_\sigma\) of mass \(w+o(1)\) supported at distances \(o(1)\) from one.
Testing continuous functions there gives the asserted convergence of the complements.
If (9) failed for any growing lengths \(M\), (7) with \(h=M^{-1/2}\) would force a fixed positive mass in shrinking balls.
A subsequence has one type and convergent centers, and continuous cutoffs around the limiting center would give an atom.
This proves uniformity even for moving intervals and embeddings.

### The first crossing

In (10) the power map gives \(\widehat\omega_\sigma(n)=\widehat\nu_\sigma(l n)\), and at zero the two circle masses contribute two in total.
Symmetry makes all terms real.
The bound \(|z^{n+1}-z^n|=|z-1|\) controls the increments of \(A_\sigma\) at arbitrary frequencies.
Differentiation on each bounded time interval is justified by \(0<u\le g\).
The inequalities \(\sinh v\le\cosh v\) for \(v\ge0\) and \(\cosh(2v)-1=2(\cosh v-1)(\cosh v+1)\) give (11).
Each stage has positive mass on some \(u\ge a>0\) by countable exhaustion at an expanding embedding.
The value of \(a\) and this mass may both tend to zero.
Thus \(N\) exists, and \(F_\sigma(t)\le2(\cosh(lgt)-1)\) forces \(N\to\infty\).
At the crossing every \(F_\sigma(N)+2\) is at most \((21/10)e^{lg}\), so the maximum overshoot and all increments up to \(N\) are \(o(1)\).

If \(s\) is the largest absolute increment of any \(f_\sigma\) through \(N\), then \(M=\lfloor(s+1/N)^{-1/2}\rfloor\) eventually works since \(Ms\to0\) and \(M\le N\).
An interval of this length inside \([0,N]\) can contain either endpoint.
Writing \(q\) for the supremum in (9), averaging over such an interval gives an index \(k\) with the designated squared coefficient plus the embedding average of the squared coefficients at most \(2q\).
The index may depend on the designated embedding and the point being tested.
The bound is independent of both choices and of the number of embeddings.

The maximum of \(|X^3-X|\) on \([-1,11/10]\) is \(2/(3\sqrt3)\), since the right endpoint gives \(231/1000\).
The arguments \(\sigma b_{lk}\) have modulus at most \(2+F_\sigma(k)<3\) eventually.
The derivative bound 26 on \([-3,3]\), (10) and Cauchy–Schwarz bound the mean modulus of \(D(\sigma b_{lk})\) by \(2/(3\sqrt3)+o(1)+52\sqrt{2q}<1\).
The integer norm forces \(b_{lk}\in\{-1,0,1\}\) without any degree bound at this frequency.
The designated coefficient bound and \(Ms=o(1)\) then give uniform proximity of \(f_\sigma(n)\) to this set.
The three shrinking neighborhoods are separated by gaps tending to one, so small increments keep each sequence in the neighborhood selected by \(f_\sigma(0)=2w+o(1)\).
This proves (12).

Choose the maximizing embedding anew at \(N\) at each stage and keep it for the comparison at \(k=\lfloor N/2\rfloor\) and \(2k\).
For \(w=0\) the arc term vanishes uniformly in the limit, contradicting the crossing.
For \(w=1/2\), the possible lost step costs \(o(1)\), so \(F(2k)=1/10+o(1)\) and \(F(k)\le1/40+o(1)\).
Consequently \(A(2k)=9/10+o(1)\) and \(A(k)\ge39/40-o(1)\).
Under the normalized arc law the mean of \(\Re z^k\) is \(A(k)/A(0)\), with \(A(0)=1+o(1)>0\).
Nonnegative variance and the double angle identity give \(A(2k)\ge2A(k)^2/A(0)-A(0)\ge721/800-o(1)\).
The gap over \(720/800\) survives all errors and proves the absolute one-sided assertion.

### Spectra, deletions and total measure

Taking \(0<\delta'\le\sqrt{4+\delta}-2\) sends the symmetric interval into the required interval under \(x^2-2\), preserves all integral moment identities and sends either exterior side above two.
Realification of a Hermitian matrix gives a symmetric operator with the same norm, and its real eigenspaces are stable under multiplication by \(i\), giving the complex orthogonal projections.
The spectral weights at \(e_i\) sum to one and give the embedded diagonal moments.
The variance of the squared eigenvalue is exactly the squared norm of \((A^2-(A^2)_{ii}I)e_i\) at that embedding.
This proves (3) at a single visible coordinate.
The diagonal cofactor quotient has the claimed expansion at infinity by the geometric series, and inversion of the reversed monic denominator with constant term one preserves integrality of all coefficients.

At an expanding embedding a visible coordinate gives \(\sigma r>4\).
The vector \((\sigma A)e_i\) lies in the same eigenspace of \((\sigma A)^2\) and has a nonzero component at each neighbor.
Thus each such coordinate sees at least one sign of \(\sqrt{\sigma r}\), and (3) fixes its squared eigenvalue to \(\sigma r\) by that projection.
Injectivity and connectedness give \(A^2=rI\).
The second moment gives integrality of \(r\), and every image is a positive squared row norm.

In a sequence of putative splittings with \(R(A)\downarrow2\), the maximum conjugate of \(r\) tends to four from above.
Bounded conjugates and finiteness at each bounded degree force degrees tending to infinity.
The moment input applies to \(r-2\), so the mean of \(r\) tends to two while the mean square of its difference from two tends to two.
Two totally positive integral summands bounded by five would each have mean tending to one by the norm and would each converge to one in mean square by the same logarithmic inequality.
This contradiction gives a uniform \(\delta_0\le\delta'\).

A nonzero diagonal entry would split \(r\) into its integral square and the integral remainder, positive everywhere because the vertex has a neighbor.
Trace zero then gives equal multiplicities of the two opposite nonzero eigenvalues, proving all of (4).
For connected \(n\ge3\) the multiplicities are at least two, and each edge has an endpoint with another neighbor.
At that endpoint an integral \(a_{ij}a_{ji}\) also gives a forbidden splitting since every embedding preserves the Hermitian relation.
In the alternating sum of the four second coefficients only the principal pair containing both deleted indices survives, with positive sign.
Its determinant is \(a_{ii}a_{jj}-a_{ij}a_{ji}\), with the smaller matrices contributing zero in sizes below two.
This proves the adjacent-pair exclusion in the stated range.
At order two the other neighbor need not exist, so the adjacent-pair argument requires \(n\ge3\).

For the measure conclusion I retain the connected matrix and moment hypotheses, integrality of \(\chi_A\) and exclusion of the exceptional structure.
Every embedding of either the entry field or the chosen coefficient extension extends to their compositum.
Thus all roots of the conjugate characteristic polynomials are real and their largest absolute value is exactly \(R(A)\).
The normal closure permutes the factors of the full product, whose coefficients are therefore rational algebraic integers.
Each quadratic \(z^2-\lambda z+1\) is monic reciprocal with constant term one and contributes zero for \(|\lambda|\le2\), including the repeated endpoint roots.
Otherwise the exterior modulus is \((|\lambda|+\sqrt{\lambda^2-4})/2\).
The leading term contributes \(\log 1=0\), and every multiplicity counts.
The total measure vanishes exactly for \(R(A)\le2\).
Under the exclusion, \(R(A)>2\) implies \(R(A)>2+\delta_0\), so one factor alone contributes at least \(\operatorname{arcosh}(1+\delta_0/2)\) without division by degree.
In the cited example of order \(2n\) the symmetric reflection squares to the identity, the block square is \(rI\), and the resolvent diagonal is \(X/(X^2-r)\).
With \(t=r-2\) each pair gives \(z^4-tz^2+1\), hence the full norm is \(P_t(z^2)^n\) with cost \(n\,m(P_t)\).
A supply of traces of arbitrarily small positive cost remains conditional.
The proof gives no general representation of integer polynomials by these measures.

### Source scope

I checked the cited editions and applications through the local records bound below.
I accepted the finite real spectral theorem and the centered Jensen formula at the recorded scope and did not independently audit the original external proofs.
The height in the phase estimate uses the primitive minimal polynomial and division by its degree.
The total root formula follows from Jensen with probability arclength, including integrable boundary zeros.
The height warning in Den09 and the resultant warning in Smy08 do not affect these uses.
I verified the compactness argument, approximation by Fejér kernels and the atomless mean-square estimate directly.
Separate bibliographic attribution of those classical facts remains unchecked within the supplied sources.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Motivation](../../claims/Yin_C_G1039_v4.md#origin) | I distinguished the rational trace comparison and the example from the premises used in v4. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G1039_v4.md#statement) | I checked all quantifiers, both intervals, the matrix hypotheses, exclusions and measure conclusion. |
| [Finding](#finding) | [Finite values](../../claims/Yin_C_G1039_v4.md#short) | I checked both strict variances, the two small norm contradictions and uniform finiteness for moving indices. |
| [Finding](#finding) | [Circle limits](../../claims/Yin_C_G1039_v4.md#limit) | I checked the compositum, the lift, quantile compactness and uniformity for each restriction. |
| [Finding](#finding) | [Atoms](../../claims/Yin_C_G1039_v4.md#atoms) | I checked (7), simultaneous returns, the common mass and one exponent for all atoms. |
| [Finding](#finding) | [Growing intervals](../../claims/Yin_C_G1039_v4.md#windows) | I checked uniform arc selection, the complementary measures and (9)–(11) for arbitrary starting indices. |
| [Finding](#finding) | [First crossing](../../claims/Yin_C_G1039_v4.md#crossing) | I checked existence, overshoot, simultaneous coefficient control, norm rigidity, (12) and both final contradictions. |
| [Finding](#finding) | [Visible coordinate](../../claims/Yin_C_G1039_v4.md#coordinate) | I checked the polynomial pushforward, projection weights, formal division and propagation. |
| [Finding](#finding) | [Integral splittings](../../claims/Yin_C_G1039_v4.md#split) | I checked the absolute threshold, multiplicities and the diagonal, edge and pair tests. |
| [Finding](#finding) | [Measure and exception](../../claims/Yin_C_G1039_v4.md#limits) | I checked the full product, reciprocal factors, conditional example and limits of the reduction. |
| [Finding](#finding) | [C1039 v1 statement](../../claims/Yin_C_G1039_v1.md#statement) | I checked the definitions of the norm and total measure used in v4. |
| [Finding](#finding) | [C1039 v1 norm](../../claims/Yin_C_G1039_v1.md#norm) | I checked extension counts, realification and the spectral calculation with coefficient integrality supplied directly. |
| [Finding](#finding) | [C1039 v1 means](../../claims/Yin_C_G1039_v1.md#means) | I checked (4) for the shifted square of the integral moment and for the shifted squared row norm. |
| [Finding](#finding) | [C1039 v1 rows](../../claims/Yin_C_G1039_v1.md#rows) | I checked the signed remainder estimate and the logarithmic inequality on the interval ending at five. |
| [Finding](#finding) | [C1039 v1 field](../../claims/Yin_C_G1039_v1.md#field) | I checked that the motivating trace vector has squared norm equal to the field degree. |
| [Finding](#finding) | [C1039 v1 deletions](../../claims/Yin_C_G1039_v1.md#deletions) | I checked the cofactor identity, reflection example and repeated power substitution. |
| [Finding](#finding) | [C1039 v1 decision](../../claims/Yin_C_G1039_v1.md#decision-connected-hermitian-matrices-over-varying-fields) | I checked the selection of the moment, norm and example arguments at v1. |
| [Finding](#finding) | [C917 v221 operator](../../claims/Yin_C_G0917_v221.md#operator) | I checked the rational moment and visible projection hypotheses of the comparison in the introduction. |
| [Finding](#finding) | [C917 v221 recurrence](../../claims/Yin_C_G0917_v221.md#spectral) | I checked the factor two, initial values and the Laurent identity for all nonnegative indices. |
| [Finding](#finding) | [C917 v221 decision](../../claims/Yin_C_G0917_v221.md#decision-positive-moments) | I checked the selected spectral argument and the sources of the recurrence. |
| [Finding](#finding) | [C904 v271 phases](../../claims/Yin_C_G0904_v271.md#phases) | I checked (3) and (4) over the rational base for the required powers of algebraic units. |
| [Finding](#finding) | [C904 v271 decision](../../claims/Yin_C_G0904_v271.md#decision-rank-over-the-coefficient-field) | I checked the selection of the relative phase estimate used by C1039 v1. |
| [Finding](#finding) | [C917 v209 recurrence](../../claims/Yin_C_G0917_v209.md#moments) | I checked the trace polynomial initialization and induction cited by v221. |
| [Finding](#finding) | [C933 v4 heights](../../claims/Yin_C_G0933_v4.md#weights) | I checked the embedding weights and inverse height convention for units in the phase estimate. |
| [Finding](#finding) | [C43 v2 attribution](../../claims/Yin_C_G0043_v2.md#chebyshev-damping-reuse-and-source-scope) | I checked the recorded NIST DLMF 18.5.1 normalization for the first-kind identity. |
| [Finding](#finding) | [R3442](Yin_R_G3442_v1.md#finding) | I checked the prior scope for the conjugate averages, norm, spectral facts and deletion formulas of C1039 v1. |
| [Finding](#finding) | [R3443](Yin_R_G3443_v1.md#finding) | I checked the prior scope for the unit powers, row inequality and spectral consequences of C1039 v1. |
| [Finding](#finding) | [R2177](Yin_R_G2177_v1.md#finding) | I checked the prior coverage of extension weights, reflection and constants in C904 v271. |
| [Finding](#finding) | [R1927](Yin_R_G1927_v1.md#finding) | I checked the prior coverage of the trace recurrence and orthogonal weights in C917 v221. |
| [Finding](#finding) | [Bin22 U001](../literature/Bin22/Yin_U001.md#bin22-u001) | I checked the recorded real spectral theorem in the 27 October 2022 lecture, sections 1–2, pages 1 and 3–4. |
| [Finding](#finding) | [Mil22 finite splitting fields](../literature/Mil22/readme.md#finite-splitting-field) | I checked separability, fixed fields and conjugacy in the book edition, pages 37, 42 and 44–46. |
| [Finding](#finding) | [Smy08 U001](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I checked the absolute logarithmic height convention in arXiv v2, sections 1–4, pages 322–327. |
| [Finding](#finding) | [Den09 U001 integral](../literature/Den09/Yin_U001.md#mahler-measure) | I checked natural logarithms and Haar probability in arXiv v1, section 1, pages 1–2. |
| [Finding](#finding) | [Den09 U001 root sum](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the local Jensen deduction with leading coefficient and multiplicities. |
| [Finding](#finding) | [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the centered formula (1.2) and boundary zeros in the TIFR electronic edition, Part I, section 1.2, pages 3–4. |
