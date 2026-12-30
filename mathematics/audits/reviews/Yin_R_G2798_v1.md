---
author: Yin
---

# Independent review of disjoint equal sums on arbitrary sets of exponents

<a id="finding"></a>
## Counting, density and the obstruction from a real root

At 2026-12-30T00:34 UTC I independently checked the entire statement and argument of [C990 v2](../../claims/Yin_C_G0990_v2.md#statement) for Sheng Yin.
The reviewed text through the real-root argument had SHA-256 `46A3BA9DA161246C4336EE32702DC048AFEEDB1D670417A40BD9741B6D9AD553` before assessment.
I worked in a separate context without participating in development or receiving the proposing agents' discussion.
I reported initial findings from the fixed text before consulting the cited inputs, their assessments and earlier reviews.
The arguments prove (1)–(5), the full-mask exclusion and both equivalences with the unrestricted gap under the stated hypotheses.
All necessary mathematical inputs have applicable support.
This finding leaves the truth of the gap open.

### The two word counts

The sum over all letters is fixed in the abelian group, so at most \(K^{r-1}\) tuples occur even with torsion.
Each nonzero matrix entry has square one and specifies uniquely which positions advance from each letter.
Equality of the class sums says that all outgoing sums coincide, including their cardinality components.
Off the diagonal at least one outgoing set is nonempty, hence all are.
An ordered configuration fixes both words on the union and leaves one common letter free at each other position, also for \(r=2\).
Consequently the sum of squared entries over the diagonal blocks is \(r^s+\sum_{\ell\ge1}N_\ell(S)r^{s-r\ell}\).

The cyclic difference has rank \(r-1\), so every block has rank at most \((r-1)^s\).
The orthogonal projection onto the column space of a block has squared Frobenius norm equal to its rank and Frobenius inner product with the block equal to the trace.
Cauchy–Schwarz thus applies to these potentially nonsymmetric blocks.
Summing and bounding the sum of squared part sizes below by \(r^{2s}/K^{r-1}\) gives the claimed count at \(p=1\) with \(B=\log K\).
Thinning decreases \(K\) weakly, so its power \(1-r\) can be bounded below by the original value.
The expectation of \((r/(r-1))^{|S'|}\) on the retained mask \(S'\) is \((1+p/(r-1))^s\), and each union survives with probability \(p^{r\ell}\).
This includes \(p=0\) and the empty mask.
On the slice containing \(t\) occurrences of letter one, each off-diagonal pair counted above uses at most \(t\) advances per letter.
In their absence each block is an identity, giving the stated rank bound on the slice of size \(\binom st(r-1)^{s-t}\) and the strict threshold in (2).

### Residues and the order of the limits

At cardinality \(u\ge1\) and degree bound \(n-1\), the scaled divided derivatives are integral and equal jets force equal residues by separability, nonvanishing of the unit and monicity.
Half-unit boxes separate distinct integral coordinates by the norm, including complex pairs counted twice.
The bound is \((8u)^{dk}n^{dk(k-1)/2}\exp(k(n-1)\mu)\) for each feasible \(u\).
Using \(u\le n\) and including the empty sum gives \(K\le e^B\), sufficient in both inequalities without any collision assumption.

For (3), \(a=nk\mu\to\infty\), \(s/a\to\infty\) and \(s\le n\) give \(n\to\infty\) and eventually \(L\le\log n\).
The hypothesis \(dk^2\log(2n)=o(a)\) gives both \(L=o(a)\) and \(B/a\to1\).
Thus the rounded \(t\) tends to infinity, \(t/s\to0\), and \(\log(s/((r-1)t))=L+\log L+O_{r,\varepsilon}(1)\).
The product lower bound on the binomial coefficient beats \((r-1)B\) after subtracting \(t\log(r-1)\) for every fixed \(\varepsilon>0\) eventually.
Taking the upper limit for the least feasible size gives (3) at fixed \(r\).

For (4), a configuration after translation back would give one on the original interval by multiplication by a monomial.
The block estimate gives the upper limit at most \(\inf_h s_h/h\), which also bounds the lower limit from below.
At fixed \(P,k,r\), \(B/n\to k\mu\), including \(\mu=0\).
Every mask with distinct binary subset sums excludes the required disjoint nonempty sets for every \(r\ge2\).
The adopted density estimate therefore gives the same absolute lower constant, independently of \(r\).
Its argument uses the qualitative Gaussian entropy gain at \(k\mu\ge1\), shattering and transfer through the first dyadic power crossing this threshold, with the field index accounted for.
The rank-one defect there also explains the comparison in the real-root proof.

At bounded degree, the coefficient bounds for measure at most two and the constant competitor two ensure attainment of the positive logarithmic minima.
Failure of the unrestricted gap forces infinitely many strict drops with positive minima tending to zero.
Below \(\log 2\), removing zero roots, bounding the leading and constant coefficients and using additivity exclude all but irreducible unit minima up to sign.
Thus the upper estimate tends to zero even on strict records for each fixed pair \(r,k\).
A positive gap gives a uniform lower bound by (4) on all the units of positive measure, hence on these records as well.

### The real-root endpoint

On the weighted polynomial space the shift is triangular with diagonal \(b\), and removing the first term of the squared norm gives the claimed evaluation defect by polarization.
Its determinant identity gives \(\|e\|^2=1-b^{2q}>0\), so the normalized vector has first entry one and squared norm \(1/(1-b^{2q})\).
The ceiling in \(h\) gives \(b^{2q}\le(r-1)/r\).
For \(q=\lceil k/2\rceil\), the squared polynomial has degree at most \(2q-2<k\), including \(k=1\).
Euler derivatives of every difference vanish through that order at \(\beta\), so the weighted sums coincide.
Disjointness and the maximal exponent force total weight at least \(r\), while a finite union omits infinitely many strictly positive terms of (6).
This strict inequality works even at equality in the ceiling estimate.
The multiples of \(h\) have density \(1/h\), and \(h=1\) gives exclusion on every finite part of the full mask.
For the sole root outside the unit disk, monicity gives \(\mu=\log\beta\).

### Sources and limits

The [strategy introduction](../../strategies/Yin_S_G0067.md#disjoint) and the sunflower comparison explain the motivation.
Removing a common core preserves equality of sizes and sums, and distinct equal-sized petals after removal are nonempty.
No theorem on lines or sunflowers enters the count.
I found no missing source input for this proof.
I checked the applicable earlier findings and the retained Gaussian source inspection, without repeating the original literature audits, verifying unrelated parts of the record theorem or assessing priority.
This review covers the intermediate result only.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Origin](../../claims/Yin_C_G0990_v2.md#origin) | Motivation, distinction between a directed pair and a line, and role of the sunflower comparison. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0990_v2.md#statement) | Ordered configurations, all parameter ranges, (1)–(5), full mask and both fixed-pair equivalences. |
| [Finding](#finding) | [Cycle](../../claims/Yin_C_G0990_v2.md#cycle) | Arbitrary abelian group, rank and trace, ordered counting, thinning and the fixed slice. |
| [Finding](#finding) | [Powers](../../claims/Yin_C_G0990_v2.md#powers) | Jet costs, asymptotic size, existence of density, upper and lower bounds and record reduction. |
| [Finding](#finding) | [Real root](../../claims/Yin_C_G0990_v2.md#real) | Weighted polynomial space, (6), multiplicity, strict finite inequality and density. |
| [Finding](#finding) | [Unrestricted question](../../tasks/Yin_T_G0002_v1.md#contract) | Total logarithmic measure and scope of the gap used for comparison. |
| [Finding](#finding) | [Continuation](../../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) | Context of the inquiry only. |
| [Finding](#finding) | [Sunflowers](../literature/Ope26ad/readme.md#overview) | Definition and deletion of a common core only. |
| [Finding](#finding) | [Fixed weight](../../claims/Yin_C_G0345_v560.md#statement) | Degree bound \(n-1\), permissible weights and exponent in the count. |
| [Finding](#finding) | [Jet count](../../claims/Yin_C_G0345_v560.md#count) | Integral coordinates, boxes and divisibility at arbitrary multiplicity. |
| [Finding](#finding) | [Distinct sums](../../claims/Yin_C_G0345_v570.md#statement) | Lower density for the same unit, power and quotient with an absolute constant. |
| [Finding](#finding) | [Contraction](../../claims/Yin_C_G0345_v570.md#matrix) | Rank-one defect comparison and entropy input for the earlier density result. |
| [Finding](#finding) | [Shattering](../../claims/Yin_C_G0345_v570.md#shattering) | Passage from exponentially many residues to a positive density of positions. |
| [Finding](#finding) | [Power transfer](../../claims/Yin_C_G0345_v570.md#powers) | Field index and first crossing for small positive measure. |
| [Finding](#finding) | [Residue classes](../../claims/Yin_C_G0345_v567.md#period) | Splitting through order \(k\) in the power transfer. |
| [Finding](#finding) | [Strict records](../../claims/Yin_C_G0933_v35.md#records) | Attainment, strict drops below \(\log 2\) and irreducible unit minima. |
| [Finding](#finding) | [Gaussian scales](../literature/BV20/Yin_U001.md#bv20-gaussian-scale-entropy) | Recorded covariance order and independent convolution at invertible scales. |
| [Finding](#finding) | [Gaussian gain](../literature/BV20/Yin_U001.md#bv20-u001) | Recorded qualitative positivity for fair digits in arXiv v4. |
| [Finding](#finding) | [Jet review](Yin_R_G0562_v697.md#finding) | Independent coverage of the fixed-weight count. |
| [Finding](#finding) | [Density review](Yin_R_G0562_v707.md#finding) | Independent coverage of the uniform density argument and its inputs. |
| [Finding](#finding) | [Record review](Yin_R_G1890_v1.md#finding) | Independent coverage of attainment and descent to strict unit records. |
