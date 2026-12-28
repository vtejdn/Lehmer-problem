---
author: Yin
---

# Sign changes after cyclotomic completion

<a id="finding"></a>
## Independent review of the bounds, mesh defect and example

At 2026-12-28T07:12 UTC I found no mathematical gap in [C956 v2](../../claims/Yin_C_G0956_v2.md#statement), including (1)–(17), the two classes of completions and the example.
The first bound is uniform for each fixed \(0<\epsilon<1\) over all allowed products, prefixes, marks and partition origins, with \(1\le T\le\min(g,H)\).
The determinant bound needs shrinking strict records and a fixed linear bound on the number of distinct surviving cyclotomic zeros.
Neither conclusion supplies an upper construction or resolves the unrestricted problem.

Sheng Yin is the human record author.
I worked in a separate Codex context and took no part in developing the proof.
I received the assigned scope, startup information and undecided 22,014-byte candidate with SHA-256 *56D44B71B2E60217B874CB2914798AF025F9C3F72752FBE8C192BD38E7E3DC06*.
I formed and reported my initial findings from the candidate and the necessary mathematical passages before consulting assessment histories and prior review findings.
I then checked the input decisions, relevant reviews and source evidence.
I saw no development dialogue, draft or author defense.

### Pole intervals and the two measures

Reflection of the rational function across the circle gives \(R(\infty)=-1\), hence equal reduced degrees.
A constant with value one at zero cannot meet the boundary condition, so at least one pole survives.
At a pole the leading term along the circle is \(ic_\zeta/t\) for the signed angular increment \(t\), forcing real \(c_\zeta\).
On the grid the derivative of \(1-z^N\) gives \(c_\zeta=P(\zeta)C(\zeta)/N\) at each nonzero sample.
The two limits within a pole interval have opposite imaginary signs exactly when its endpoint coefficients have equal signs, also when a single pole is viewed from its two sides.

With \(p\) poles, the matching uses \(p-2s\) distinct numerator occurrences and one mark on each of the remaining \(2s\) intervals.
The unmatched numerator degree is \(2s\).
Integrating \(e^{-in\theta}\) over the disjoint intervals gives the endpoint difference divided by \(-2\pi i n\) with probability arclength.
The squared norm of the indicator is at most one, giving (4).
The Poisson probability at \(\bar w\) has coefficient \(w^n\) for \(n>0\), with the point mass giving the same rule on the boundary.
Subtracting the mark masses removes precisely the artificial endpoints in (5).
This argument allows arbitrary positions within the designated open intervals.

The signed power sums are unchanged by canceling common factors.
Only the exterior bases of \(P\) contribute to the difference between ordinary and folded sums, with \(1/\bar\gamma\) replacing \(\gamma\).
The series of \(R\) is integral at zero since \(D(0)=1\).
Removing successive factors \(1-z^n\) to integral powers yields (3) by the formal logarithm, with reciprocal divisor kernels by Möbius inversion.

### Uniform control at the first crossing

Reciprocity and the root formula give total exterior depth \(\mu\), and every distinct exterior base has positive total weight.
Conjugation invariance includes multiplicities.
In C917 v104 the rational generating function therefore has an interior pole, and the pointwise estimate before crossing gives \(O(\mu+\sqrt{\mu K})=O(\mu^{a/2})\) through \(H\).
This controls the overshoot in (6).
The first half contributes at most \(HK/2\) in the weighted sum, leaving squared norm at least \(K/2\) on the last half.
The direct bound \(2\mu e^{n\mu}\) gives \(B_m\ll\log(1/\mu)=o(K)\) through \(\log(1/\mu)/(2\mu)\).

For divisors in \((A,2A]\), the corresponding distinct indices are at least \(n/(2A)\) and at most \(n/A\).
The weighted prefix estimate divided by \(n/(2A)\) therefore gives \(O(K)\) for their unweighted squared norm, also after truncation.
The dyadic tail costs \(O(\sqrt{K/Y})\) and the shorter divisors cost \(O(\mu^{a/2}(1+\log Y))\), both vanishing for \(Y=\mu^{-2}\) independently of \(H\).
For \(M\le g\) the terms removed below \(M\) cancel in \(x+r\).
Thus the error in recovering each integer exponent is less than \(1/2\) eventually, giving (8) even at zero entries.

### Weighted divisor operators and angular counts

Conjugating a dilation by the weights gives a bound \(l^{\sigma-1}\le l^{-1/2-a}\).
Taking the transpose after this conjugation turns a row restriction into a column restriction.
Multiplication by the Euler product and its conjugate, followed by projection, gives respectively the dominating dilation matrix and its transpose.
For fixed \(q=\lceil 1/a\rceil\) the local moment beyond its constant term is \(O_q(p^{-1-2a})\), since the binomial coefficients grow polynomially in the summation index and the geometric ratio is at most \(1/2\).
The product is bounded uniformly in \(H\).
Interpolating the monomial sum between its second and supremum norms costs \(t^{1/(2q)}\) at exponent \(2q/(q-1)\), proving (9).

Both integer pieces in (10) retain the original exponents on their respective supports.
Each use of the restricted operator costs at most \(O_a(t^{a/2})\), and the unweighted norm of a nonempty piece is at least \(\sqrt t\).
Hence the piece controlled by the indicator has bounded support and bounded image norm.
For the other piece, the Fejér majorant in (11) applies to general finite measures by finite Fourier expansion and positivity.
At cyclic distance \(h\ge2\) the kernel is \(O(M^2/(L(h-1)^2))\), sufficient since \(L\ge M\).
The shifts have summable bounds including the diagonal and adjacent bins.
Division by \(n^2\) on each dyadic block leaves ratio \(2^{2\sigma-1}\le 2^{-2a}\) in (12).

Consequently \(t^{1-a}\ll_a A_M\) for the second support, including the empty case.
On the terminal half the weights are bounded below, and for \(M\le H/2\) all those indices survive.
The diverging \(\sqrt K\) forces \(A_M\ge1\) eventually.
After squaring and absorbing the constant term one obtains \(K\ll_a A_M^{(1+a)/(1-a)}(M/H)^{1-2a}\), giving (13).

For \(2\le M\le G\) the kernel with \(k=\lfloor M/2\rfloor\) is bounded below by a constant times \(M\) for every pair of points in the same bin, including \(k=1\).
Equal total masses handle frequency zero, and reality of the measures gives the negative frequencies without any symmetry of the marks.
The frequencies \(0<n<k\) satisfy \(n<g\), and their squared error after multiplication by \(n\) is \(O(M^2(K+1))\) by (4) and the prefix energy.
Thus (14) bounds \(A_M\) by \(O(Q_M+K+1)\).

At \(M=\max(1,\lfloor TK^{-4a}\rfloor)\) we have \(M\le H/2\) eventually.
For \(M\ge2\), (13) gives \(A_M/K\gg_a K^{2a-16a^2}\to\infty\), so the error in (14) is absorbed uniformly.
At \(M=1\) the mass identity gives \(A_1=2Q_1\) directly.
Cauchy–Schwarz over intersecting bins loses at most \(2(T/M)(T/M+2)\) in passing from \(Q_T\) to \(Q_M\), independently of the origins.
Since \(T/M\le2K^{4a}\), the resulting exponents satisfy \((1-a)(1-10a)\ge1-20a\) and \(1-4a\ge1-20a\).
This proves (1), and \(Q_1=4s^2\) and \(Q_g\le2sb/g\) give the stated consequences in their respective ranges.
The earlier sign restrictions in C956 v1 retain their own hypotheses and full prefix length.

### Strict records and the degree budget

A proper factor of positive measure and smaller degree in a minimizing polynomial contradicts strict decrease, and the same holds upon removing a zero root.
The unit leading and constant coefficients follow below \(\log 2\), and Smyth's strict threshold gives reciprocity eventually.
If \(L=\mathbb Q(\alpha^j)\) were a proper subfield of \(\mathbb Q(\alpha)\), all extensions of an embedding of \(L\) would have equal modulus on \(\alpha\).
The relative norm \(\beta\) would therefore have positive measure \(\mu/[L:\mathbb Q(\beta)]\le\mu\) in smaller degree.
This verifies the power hypothesis for every positive integer \(j\).
There are no torsion roots, and the determinant normalization with \(d\) shifts gives \(\Gamma\to\infty\) and \(\Gamma\ll\log(2d)\).

After reducing \(C/D\), no further cancellation with \(P\) occurs.
At most one copy at each distinct zero of \(C_0\) can be matched, so \(\deg C_0\le Ad+2s\).
For \(s\le d\), the absolute degree budget is \(d+2\deg C_0\le(2A+5)d\).
For \(s>d\), the upper estimate on \(\Gamma\) already suffices.
Using denominator multiplicities minus numerator multiplicities in C933 v192 gives \(u_n(s)=nx_n\) in its folded notation, with no other comparators, unit auxiliaries and no deletion.
Its cutoff \(\lceil C_A d/\Gamma\rceil\) lies between two and \(d\) eventually.
The first lower estimate there is \(d\Gamma\ll_A\sum_{n<N}n|x_n|^2\).
The indicator term costs \(O(N)\) by (4), and the bound \(|\widehat\nu(n)|\le4s\) gives a harmonic sum of size \(O(s^2\log(2d))\) for the other term.
Since \(N/(d\Gamma)\to0\), this proves (15).

The inverse factors in the explicit completion have numerator exponents \(n(\lfloor k/n\rfloor+1)\le2k\).
The extra reversed factor \(1-z^g\) preserves the prefix and corrects the sign when required.
All orders are at most \(2g\), giving \(O(g^2)\) distinct roots even before cancellation.
In any minimum before sign correction, a column more expensive than \(k\) times its number of nonzero coordinates could be replaced strictly more cheaply.
Thus each order satisfies \(m\le k4^{\omega(m)}\), where \(\omega\) counts distinct primes.
The elementary bound \(4^{\omega(m)}\ll_\eta m^\eta\) gives the claimed \(O_\rho(k^{1+\rho})\) for any fixed \(\rho>0\).
Choosing \(\rho\) as in the candidate gives \(O_\delta(d)\) distinct roots after sign correction.
The empty completion covers \(g=1\).

### Mesh parity, example and limits

Each odd arc accounts for one circle root beyond its pairs, giving the equality in (16).
At each canceled vertex \(P\) has no zero, so merging arcs decreases its odd count by either zero or two.
The remaining \(c-u\) linear factors from \(C\) each toggle one parity even when their zeros occur at deleted vertices.
At least \(d\) poles remain.
The imaginary part changes sign in a pole interval exactly when the total multiplicity there is odd, so the final odd count equals the number of poles minus \(2s\).
The two extreme changes give \(0\le2s-(d-J_N(P))\le2c\).
This gives the equivalence for \(c=o(B)\).
Taking \(C=(1+z)^c\) in (15) with \(A=1\) gives a uniform lower bound \(s\ge c_* B\) on every such mesh, including \(c=0\).
Then \(d-J_{d+c}(P)\ge2c_*B-2c\) proves (17).

In the example the autocorrelation has strictly positive triangular coefficients through distances \(n-g\), disjoint from the outer terms since \(g\ge2\).
The two cosine terms together are at most four, giving the asserted negative sign and modulus at least two on the circle.
Multiplication by \((1-z)(1-z^{-1})\) bounds the outer contribution by forty and the autocorrelation by four, yielding the integral bounds.
The prefix \(1-z\) forces the multiplier to agree with the geometric sum through \(g-1\).
Its last prescribed coefficient is one, proving uniqueness at minimum degree, also after reversal.
No circle zero comes from \(P\).
For \(g\mid n\), coprimality with \(2n+g-1\) leaves all \(g-1\) multiplier zeros off the grid and their spacing exceeds a grid interval.
Thus exactly \(g-1\) arcs are odd and \(2s=2n=d\).
For example \(n=g^3\) permits \(g\to\infty\) with \(g=o(\sqrt d)\), still with measure bounded away from zero.

For either indicated completion on shrinking records, (15) gives \(s/g\gg_\delta d^\delta\sqrt{\Gamma/\log(2d)}\) through \(g\le d^{1/2-\delta}\), excluding \(s<g\) eventually.
At \(g\asymp\sqrt d\) the explicit choice gives \(s^2/g\gg\sqrt d\,\Gamma/\log(2d)\to\infty\).
To contradict (15) one would need \(s^2=o(d\Gamma/\log(2d))\) for some choice with \(O(d)\) distinct surviving cyclotomic zeros along a subsequence of every shrinking record sequence.
Equation (1) does not test finer partitions than \(H\) when \(g>H\).

### Source evidence and scope

I found the source evidence adequate for these uses.
I checked the retained total logarithm and root formula, Jensen convention at circle zeros, Smyth threshold and cyclotomic factorization.
I used C909 v7, C917 v88 and C933 v195 for the indicated methods and checked the arguments in v2 directly, including the changed weight exponent and the two measures.
The mathematical bodies preceding the assessment histories in C956 v1, C917 v104 and C933 v192, with LF endings and a single final newline, match the candidate digests in R2443, R1686 and R2323 respectively.
I relied on the prior coverage of the earlier sign restrictions and the determinant comparison at the indicated interfaces.
I did not repeat all transitive proofs, reread the external originals, verify the draft history or review Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C956 v2 statement](../../claims/Yin_C_G0956_v2.md#statement) | All input hypotheses, arbitrary products and marks, uniformity, (1)–(2) and the local count consequence. |
| [Finding](#finding) | [Matching](../../claims/Yin_C_G0956_v2.md#matching) | Formal and folded coefficients, matching, probability measures and (3)–(5). |
| [Finding](#finding) | [Energy](../../claims/Yin_C_G0956_v2.md#energy) | Crossing, lower bound on H, dyadic tail and integer absorption in (6)–(8). |
| [Finding](#finding) | [Divisors](../../claims/Yin_C_G0956_v2.md#divisors) | Weighted restricted norms, both directions, product moments and support split in (9)–(10). |
| [Finding](#finding) | [Bin counts](../../claims/Yin_C_G0956_v2.md#bins) | Both kernel bounds, (11)–(14), coarsening, independent partition origins and exponents in (1). |
| [Finding](#finding) | [Records](../../claims/Yin_C_G0956_v2.md#records) | Statement and proof of (15), determinant cutoff, distinct roots, both completion ranges and sign convention. |
| [Finding](#finding) | [Mesh defect](../../claims/Yin_C_G0956_v2.md#defect) | All hypotheses and both inequalities in (16), multiplicities, equivalence and uniform (17). |
| [Finding](#finding) | [Example](../../claims/Yin_C_G0956_v2.md#example) | Density, measure, prescribed coefficients, uniqueness, sign count and equality subsequence. |
| [Finding](#finding) | [Limits](../../claims/Yin_C_G0956_v2.md#limits) | Growth, comparison with the earlier weight estimate, subsequences and the unresolved upper construction. |
| [Finding](#finding) | [Individual continuation](../../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) | Context of the individual work only. |
| [Finding](#finding) | [Common problem](../../tasks/Yin_T_G0002_v1.md#contract) | Unrestricted polynomial domain, total measure and scope of the open question. |
| [Finding](#finding) | [Den09](../literature/Den09/Yin_U001.md#mahler-measure) | Preprint v1, Section 1, total logarithm, normalized arclength and root formula. |
| [Finding](#finding) | [Hay59](../literature/Hay59/Yin_U001.md#hay59-u001) | TIFR electronic edition, Part I, (1.2) with circle zeros. |
| [Finding](#finding) | [Smy71](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Published page 169, strict multiplicative threshold in the record reduction. |
| [Finding](#finding) | [Bel17](../literature/Bel17/Yin_U001.md#bel17-u001) | Primitive orbits, degree, integrality, irreducibility and divisor product on pages 3 and 6–7. |
| [Finding](#finding) | [C956 v1 signs](../../claims/Yin_C_G0956_v1.md#signs) | Principal coefficients, grid normalization and surviving sign convention. |
| [Finding](#finding) | [C956 v1 matching](../../claims/Yin_C_G0956_v1.md#bounded) | Equal degrees and the choice of one zero on each interval with equal signs. |
| [Finding](#finding) | [C956 v1 limits](../../claims/Yin_C_G0956_v1.md#limits) | Full prefix in the sign constraints for integral pairs under their stated hypotheses. |
| [Finding](#finding) | [C956 v1 completion](../../claims/Yin_C_G0956_v1.md#records) | Arbitrary prefix by reversal, correction of the sign and resulting reciprocal grid. |
| [Finding](#finding) | [C956 v1 weight](../../claims/Yin_C_G0956_v1.md#weight) | Strict restriction on the number of changes for (3). |
| [Finding](#finding) | [C917 v104 scale](../../claims/Yin_C_G0917_v104.md#scale) | Unsigned depths, unit weights, survival, crossing and the first line of (2). |
| [Finding](#finding) | [C917 v104 multiplier](../../claims/Yin_C_G0917_v104.md#multiplier) | Coefficient estimate (4) for the exterior list. |
| [Finding](#finding) | [C917 v104 crossing](../../claims/Yin_C_G0917_v104.md#threshold) | Interior pole, earlier prefix bound and overshoot. |
| [Finding](#finding) | [C909 v7](../../claims/Yin_C_G0909_v7.md#integers) | Integral Euler exponents and assignment to the larger transformed entry. |
| [Finding](#finding) | [C917 v88](../../claims/Yin_C_G0917_v88.md#rows) | Multiplicative torus, transpose and Hölder method for comparison. |
| [Finding](#finding) | [C933 v195](../../claims/Yin_C_G0933_v195.md#arcs) | Fejér majorant, cyclic shifts and inverse square decay for comparison. |
| [Finding](#finding) | [C933 v35](../../claims/Yin_C_G0933_v35.md#records) | Strict minima over all degrees up to a bound, reciprocity and the degree of every positive power. |
| [Finding](#finding) | [C933 v186](../../claims/Yin_C_G0933_v186.md#statement) | Determinant normalization and both bounds in (1). |
| [Finding](#finding) | [C933 v192](../../claims/Yin_C_G0933_v192.md#statement) | Signed cyclotomic weights, absolute degree budget, unit auxiliaries and first folded inequality of (4). |
| [Finding](#finding) | [C933 v192 folded sums](../../claims/Yin_C_G0933_v192.md#fourier) | Positive Fourier coefficient, conjugation, weight and cutoff error in (19). |
| [Finding](#finding) | [C933 v192 interval](../../claims/Yin_C_G0933_v192.md#cutoff) | Uniform constants and ceiling at the first allowable index. |
| [Finding](#finding) | [C923 v1](../../claims/Yin_C_G0923_v1.md#completion) | Reversal, signs, positive factors and precise short geometric sums. |
| [Finding](#finding) | [C923 v2](../../claims/Yin_C_G0923_v2.md#dual) | Strict replacement for any integral minimum and near-linear bound on each order. |
| [Finding](#finding) | [R2443](Yin_R_G2443_v1.md#finding) | Earlier independent coverage of the sign constraints and completion. |
| [Finding](#finding) | [R1686](Yin_R_G1686_v1.md#finding) | Independent coverage of the pointwise estimate and first crossing. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | Strict minima and norm descent only. |
| [Finding](#finding) | [R2323](Yin_R_G2323_v1.md#finding) | Independent coverage of the determinant scale and signed folded comparison. |
| [Finding](#finding) | [R1197](Yin_R_G1197_v1.md#finding) | Integral finite completion at the prescribed depth. |
| [Finding](#finding) | [R1201](Yin_R_G1201_v1.md#finding) | Unit replacement, strict descent and order restriction. |
