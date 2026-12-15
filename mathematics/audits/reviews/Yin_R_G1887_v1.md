---
author: Yin
---

# Independent review of conditional spectral gaps for exact ternary multiples

<a id="finding"></a>
## Finding on C917 v191

At 2026-12-15T13:58 UTC I found the full [conditional assertion](../../claims/Yin_C_G0917_v191.md#statement), the simultaneous sharpness result (9) and the implication following (10) supported at their stated scopes.
Both laws weight relations by ordered binary pairs, and the exponent \(-\delta\log2\) is sharp for the full words under the full mask.
The hypothesis requires the same open gap for every subsequential limit at the selected centers.
The result supplies neither an exceptional relation satisfying the proposed upper estimate nor a resolution of the unrestricted Mahler gap.

Yin is the human record author.
I worked in a separate Codex context outside proof development and repair, with the fixed input, scope questions and applicable instructions, without collaborator dialogue, proposer defenses or a prior verdict on v191.
Before inspection I verified the working file of 274 lines and 18,542 bytes against SHA-256 `FCF339F8E731312175C09B712FBD6F5F2AC59FE60DDF5A6EED38045EBCCE193E`.
I read the statement, proof, necessary mathematical inputs and source passages and formed my first findings before consulting the earlier project review findings.
I then compared the selected dependency evidence at the scopes below.
No project erratum file was present.
This finding covers the inspected text before any later decision append and makes no Claim or Task decision.

### Conditioning and the active coordinates

On the prescribed mask the digits have masses \(1/4,1/2,1/4\) at \(-1,0,1\), independently, and all other digits vanish.
The collision of two evaluations at \(\alpha\) is equivalent to integral divisibility by the monic minimum.
The mask only restricts the binary sums in C281.
In the uncentered count used here the axis counts are at most \(2r+1\) and \(2\sqrt2 r+1\), both at most \(4r\) for \(r\ge1\).
Half-open cells give strict modulus less than one for each conjugate of a difference in the same cell.
The integer norm excludes a nonzero such difference, and the two axes at each complex place count its two conjugates.
The sum of squared atom masses is at least the reciprocal of the support size, hence at least \(e^{-E_n}\).
Translation preserves the event because \(P(0)=1\), and the empty interval contributes probability one.

Here \(N\to\infty\) and \(E_N/N\le\mu+d\log(4N)/N\to0\).
Consequently \(-\log p_N=o(N)\) and \(2^{-|S|}/p_N\le\exp(-\eta N\log2+o(N))\).
This gives eventual positive probability for nonzero returns.
For any family, removing zero from the numerator can only decrease it, so \(Q_N^*(\mathcal B_N)\le Q_N(\mathcal B_N)/(1-Q_N(R=0))\).

All \(d/2\) reciprocal coefficients are available and the actual polynomial enters both the full powered products and division.
Symmetry gives integral \(F_e\), and each factor contributes \(e\log^+|\beta|\), including every multiplicity.
The unequal measures give \(D_j\ne0\).
Removing its initial monomial gives a polynomial \(H_j\) with nonzero constant and degree at most \(d\).
The product \(H_j\cdot(R/P)\) on a return has degree at most \(\deg R\) for \(R\ne0\) and vanishes for \(R=0\).

On the original digit space the first \(N\) formal coefficients have diagonal \(H_j(0)/P(0)\ne0\), or one for \(R\).
In a row with largest supported index \(i\), only the \(y_i\) term contains \(R_i\), with nonzero coefficient.
Disjoint supports give distinct pivots.
After discarding rows with inactive pivots and fixing all other digits, increasing pivot order forces at most one assignment of the \(r\) active digits.
This costs at most \(2^{-r}\) even for complex rows, independently of coefficient sizes.
The argument applies to either Laurent part in either order, disjoint concatenation and signed or weighted folds.
If the upper weight vanishes the lower index is the pivot, and the optional central letter uses its own index.
Empty parts supply no centers.
Intersecting with the return event and dividing by \(p_N\) gives the factor at most \(e^{E_N}\) in (6).
The formal product agrees there with the padded coefficients through \(N-1\), even at indices forced to vanish on returns.
No rank on the return space, independence after conditioning or extra pivots beyond \(N-1\) are used.

### The common arc and adaptive choices

The summable \(C^2\) Fourier bound makes each test continuous on the compact alphabet product, so the gap class is closed.
Translation by \(b\) replaces the test by \(e^{-ibu}f\) and preserves its support.
The two geometric expansions converge with two derivatives in \(u\) locally uniformly off the circle.
The exterior expansion has a minus sign and uses precisely \(k<0\).
For \(z\) off the circle the removed part is a smooth test supported inside \(I\).
On the retained support the denominator stays separated from zero near the crossing, giving holomorphic continuation in the \(C^2\) norm.
The disk and exterior both meet the crossing neighborhood, so equality on the exterior determines the interior and all future coefficients.

If no finite past sufficed, compactness of pairs and discreteness at zero would give equal infinite pasts with unequal next letters.
The resulting successor on occurring blocks is surjective because every block occurs with a predecessor.
It is a permutation of a finite set, so a block at one location determines the sequence in both directions.
This counts phases as well as periods and needs no symmetry of \(I\) or reality of \(A\).
If the class is empty, infinitely many nonempty families would already contradict diagonal extraction at one selected center per input.

Fix \(L\) before taking limits.
A marked cell, including a short last cell, lies in the alphabet neighborhood of any of its selected centers eventually.
A failure of simultaneous occurrence would give a subsequence of offending members and centers with fixed cell length and offset.
Diagonal extraction on the expanding neighborhoods and the universal quantifier in (2) give a limit in the class.
The whole fixed cell eventually agrees with it by finiteness of the alphabet.
This proves the required uniformity over the selections without any bound on distant letters or a rate of convergence to the limiting class.

Each entry admits at most \((1+B)^{\lceil N/L\rceil}\) records since translation absorbs the offsets and unmarked cells cost one option.
In a retained record the prescribed cells contain at least \(\lceil\delta N\rceil\) distinct active pivots even though the centers themselves are unspecified.
Thus (6) applies separately to each fixed record, with no union factor for subsets inside cells.
The menu was fixed before sampling, and \(j\le 2M_0/(3\mu)\le M_0N\) allows all dyadic stages and cuts with boundedly many prescriptions per pair.
Since \(\log|\mathcal W_N|+E_N=o(N)\), the union bound gives normalized upper limit at most \(-\delta\log2+\log(1+B)/L\) for either law.
Letting \(L\) grow proves (3), including empty events and arbitrary adaptive choices from the menu.
The denominator in the density is \(N\) even for short words.
The proof gives no such rate for arbitrary nonlinear words, exponentially many prescriptions or a varying alphabet or gap.

### The simultaneous lower bound

Under the full mask the original cost of the middle zeros is \(2^{-\ell_N}\).
The two outside blocks are independent of these digits and each other.
Separate divisibility costs at most \(E_{n_1}+E_{n_2}=o(N)\) in negative log probability since each nonempty side has \(E_{n_i}\le N\mu+d\log(4N)\).
This includes endpoint intervals and sides shorter than the degree.
Each translated divisible piece stays within its own interval under every \(H_j/P\), by polynomial division before translation and the degree bound.
One event therefore enforces all the middle zeros simultaneously.

The ratio of \(2^{-N}\) to the lower bound \(2^{-\ell_N}\exp(-E_{n_1}-E_{n_2})\) is at most \(\exp(-(1-\delta)N\log2+o(N))\), which vanishes.
This justifies subtraction for nonzero returns even if one side is empty.
If both lengths are bounded below by a fixed positive fraction of \(N\), each \(2^{-n_i}e^{E_{n_i}}\) vanishes separately and both pieces can be required nonzero.
The upper bound follows from the middle zeros in \(R\) alone.
Both conditioning denominators have logarithm \(o(N)\), proving (9).
The proposed enlarged interval fits eventually since \(\delta<1\), and trimming \(h_N=\lfloor\sqrt N\rfloor\) on each side leaves \(\lceil\delta N\rceil\) centers with zero neighborhoods.
This attains (3) for the full words with alphabet \(\{0\}\), without asserting sharpness for every menu or mask.

### Exceptional relations and the original question

For \(R\ne0\) on a return, \(P Y_j=H_jR\ne0\).
Additivity of total log measure and invariance under the monomial give the equality in (10).
On probability arclength the squared modulus of \(Y_j\) divided by its squared coefficient norm has mean one.
Its logarithm is integrable even with circle zeros, so integrating \(\log x\le x-1\) and dividing by two gives exactly the stated inequality.
The sign of the subtracted \(m(R)\) and the absence of a degree factor are important.

I checked the difference assertion of C917 v111 at \(p=2\) with trivial corrections.
Its full lists are exactly \(F_j,F_{j/2}\).
In its fixed-prime proof \(b=j/2\to\infty\), \(\mathcal Q=\{2\}\) and \(\mathcal L=\varnothing\).
The unweighted exterior depth is \((j+j/2)\mu\le M_0\), each negative base squares to the corresponding positive one and the strictly positive signed depth leaves an uncancelled pole.
The compressed Euler list is integral, with no omitted harmonics, and the actual exponents are \(b\) times this list.
At its \(T\)-th occupied index \(s\), v24 (1) and v26 (2)–(3) give a real even interpolant through \(2s\) at cost \(O(m(D_j)/b+(1+M_0)(1+T)^2/b)\).
A bounded ratio \(m(D_j)/j\) would give one eventual cost bound for each fixed \(T\), with the same bound independent of \(T\).
In v110 (2) choose \(T>K\) for this bound, then take \(b\) large enough for that rank and \(\log b\ge2A\).
The trimmed endpoint includes \(s\), contradicting integer mass at least \(T\).
Thus the divergence applies with denominator \(j=2b\).
The earlier-mass qualification in R1693 is explicit in the present overview of v111 and the missing term is identically zero here.
The SHA-256 of lines 1–283 matches the digest recorded by R1763, `9F207159C0D0FCF2885609EE69DA08D4621DBA2F8347F1A27D39F0EF7D2A56F1`.
That review covers the fixed prime including trivial corrections.

If the gap fails, sufficiently small positive measures yield positive-measure unit factors after removing content and zero roots.
Nontrivial content or an irreducible factor whose leading or constant coefficient has absolute value at least two costs at least \(\log2\).
In the norm descent of C231, the equal moduli in each embedding fiber give \(m(\gamma)=m(\alpha)/f>0\) with \(f\ge1\), and every replacement lowers degree and preserves units.
At the endpoint Smyth's bound gives reciprocity below \(\log\theta\).
Inversion pairs the roots without fixed points since torsion is excluded, giving even degree and the positive reciprocal sign.
This checks the reduction of C911 without assuming its proposed window bound.
Lengths can be taken arbitrarily large at each input since \(d\log(4N)/N\to0\) with \(d\) fixed.

The proposed exceptional choice with \(j\in\mathcal J_N\) tending to infinity along a subsequence would imply \(m(D_j)/j\le C+\mu/j\) for a fixed \(C\), contradicting the divergence.
On a given hypothetical shrinking sequence, failure to admit such a subsequence means that for every finite \(C\) some cutoff \(J\) and some tail exclude the estimate for every admissible \(j\ge J\) and every nonzero exact relation there.
The negation of the universal supply condition is the existence of a shrinking input sequence with this exclusion.
The probability estimate alone excludes a common gap for families of mass \(\exp(-o(N))\).
It allows exponentially rare selections, and the zero intervals control neither the remaining coefficients nor the cost in (10).
An obstruction to this selection method alone produces no shrinking sequence and gives no refutation of G0001.

### Source checks and review limits

I checked the cited pages of Costello, Tao and Vu, arXiv:math/0505156v1, and Breuer and Simon, arXiv:1002.0823v2, directly for attribution.
CTV06 Lemma 3.1 uses real subspace coordinates and the proof of Lemma 6.6 allows an exceptional coordinate.
The strict inequality printed in Lemma 6.6 can fail.
For \(n=3,d=1,\rho=1/2\), two independent fair bits followed by a deterministic zero lie on the first coordinate axis with probability \(1/2=\rho^{n-d-1}\).
The proof in v191 uses only its own non-strict estimate with controlled pivots.
BS11b (1.5)–(1.7), Theorem 2.2 and §5 give the stated precedents for the signs, determination and finite alphabets for a single series.
The passage to varying words and arbitrarily selected centers is proved in v191.

I checked and accept Sha23, Spring 2023, Corollary 7.18 at the connected open domain above.
In the preceding proof on p. 70 continuity alone gives a zero at an interior limit point of open zero sets, without by itself proving local vanishing.
The local power-series isolation argument on p. 69 applies at any such accumulation point in the domain.
This source qualification leaves the standard identity theorem used here intact.
I accept the one-variable formula at the Den09 U001 scope and the nonreciprocal bound at the Smy08 and Smy71 statement scopes.
I reused the earlier reviews below for the specified unchanged inputs and checked the adaptations directly.
The C281 and C231 findings identified as self-reviews retain that relationship.
I found no unresolved mathematical premise or missing attribution for the uses in v191.
I did not re-audit entire external works or the deeper proofs behind the reviewed interpolation estimates.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Conditional law](../../claims/Yin_C_G0917_v191.md#statement) | Full shrinking sequence, length and mask, pair weights, (1), all powered occurrences and the two laws. |
| [Finding](#finding) | [Word choices](../../claims/Yin_C_G0917_v191.md#words) | Fixed menu, support and pivot conventions, Laurent parts, signed folds, orders and central letter. |
| [Finding](#finding) | [Selected centers](../../claims/Yin_C_G0917_v191.md#centers) | Alphabet, common arc, neighborhoods, all subsequential limits, density and both bounds in (3). |
| [Finding](#finding) | [Return probability](../../claims/Yin_C_G0917_v191.md#proof) | Every mask and translated length, grid constants, collision cost (4), zero and eventual nonzero returns. |
| [Finding](#finding) | [Prescriptions](../../claims/Yin_C_G0917_v191.md#rank) | Full polynomial, degree, ambient map (5), complex pivots, conditional bound (6) and actual padding. |
| [Finding](#finding) | [Limit class](../../claims/Yin_C_G0917_v191.md#periods) | Compactness, Fourier signs, continuation (7), finite memory, permutation and all phases. |
| [Finding](#finding) | [Marked cells](../../claims/Yin_C_G0917_v191.md#masks) | Moving centers, last cell, uniformity at fixed length, active ranks, union bound (8) and ordered limits. |
| [Finding](#finding) | [Zero intervals](../../claims/Yin_C_G0917_v191.md#sharpness) | Both bounds in (9), all stages at once, empty and short sides, nonzero relations, two nonzero pieces and trimming. |
| [Finding](#finding) | [Exceptional cost](../../claims/Yin_C_G0917_v191.md#upper) | Identity and inequality (10), dyadic contradiction, degree reduction, quantifiers and limits of the method. |
| [Finding](#finding) | [Input roles](../../claims/Yin_C_G0917_v191.md#provenance) | Attribution, arithmetic scope and separation of the conditional application from the probability theorem. |
| [Finding](#finding) | [Individual decision](../../tasks/Yin_T_G0001_v1.md#decision-resume-adjacent-and-trace) | Scope of the active unrestricted question only. |
| [Finding](#finding) | [Individual contract](../../tasks/Yin_T_G0001_v1.md#contract) | Primitive reduction and full completion criteria for comparison only. |
| [Finding](#finding) | [Joint contract](../../tasks/Yin_T_G0002_v1.md#contract) | Total logarithmic normalization, unrestricted domain and both alternatives for comparison only. |
| [Finding](#finding) | [Allocation of 15 December 2026](../../strategies/Yin_S_G0001.md#adaptive-allocation) | Full arithmetic observation and scope of the upper estimate, as route context only. |
| [Finding](#finding) | [C910 v16](../../claims/Yin_C_G0910_v16.md#observations) | Dimension and coordinates of reciprocal perturbations, distinct from digit rank. |
| [Finding](#finding) | [C281 v1](../../claims/Yin_C_G0281_v1.md#norm-grid-support-bound) | Finite support bound for unrestricted binary sums, with the masked count checked directly. |
| [Finding](#finding) | [C345 v683](../../claims/Yin_C_G0345_v683.md#cost) | Endpoint collision calculation only, extended directly to the given mask and length. |
| [Finding](#finding) | [C345 v939 gap](../../claims/Yin_C_G0345_v939.md#arc) | Test functions, sign and summability in the distributional definition. |
| [Finding](#finding) | [C345 v939 determination](../../claims/Yin_C_G0345_v939.md#prediction) | Kernel, past uniqueness and finite memory, with surjectivity checked here for arbitrary arcs. |
| [Finding](#finding) | [C345 v939 finite words](../../claims/Yin_C_G0345_v939.md#finite) | Eventual fixed-block occurrence under moving centers only. |
| [Finding](#finding) | [C345 v940](../../claims/Yin_C_G0345_v940.md#bounds) | Laurent splitting and the reflected coefficient pair in (3) as motivation only. |
| [Finding](#finding) | [C917 v111](../../claims/Yin_C_G0917_v111.md#statement) | Complete lists and first divergence in (2) at the fixed prime two under (1), also covered by (3) with trivial corrections. |
| [Finding](#finding) | [C917 v111 products](../../claims/Yin_C_G0917_v111.md#data) | First part of (5) with one prime, empty selected subset and the uncorrected pair. |
| [Finding](#finding) | [C917 v111 integral list](../../claims/Yin_C_G0917_v111.md#identity) | Integrality, signed exterior depth, corresponding squares and surviving pole in (7). |
| [Finding](#finding) | [C917 v111 harmonics](../../claims/Yin_C_G0917_v111.md#missing) | Empty selected subset and zero omission in (8). |
| [Finding](#finding) | [C917 v111 difference](../../claims/Yin_C_G0917_v111.md#radial) | Rank before threshold, uniform variation and contradiction with bounded normalized difference. |
| [Finding](#finding) | [C917 v111 fixed prime](../../claims/Yin_C_G0917_v111.md#prime) | Return from half the exponent to the full exponent. |
| [Finding](#finding) | [C917 v111 evidence](../../claims/Yin_C_G0917_v111.md#decision-full-prime-normalization) | Selected difference proof and clarification of the earlier-mass hypothesis. |
| [Finding](#finding) | [C917 v22](../../claims/Yin_C_G0917_v22.md#euler) | Integral Euler recursion for constant-one series in the fixed-prime input. |
| [Finding](#finding) | [C917 v24](../../claims/Yin_C_G0917_v24.md#statement) | Integer radial estimate (1) at the occupied index of the actual pair. |
| [Finding](#finding) | [C917 v26](../../claims/Yin_C_G0917_v26.md#reflection) | Reflection with signed multiplicities and single even interpolant in (2)–(3). |
| [Finding](#finding) | [C917 v110 list](../../claims/Yin_C_G0917_v110.md#statement) | Conjugate labels, signed weights and unweighted depth for the difference proof. |
| [Finding](#finding) | [C917 v110 prime choices](../../claims/Yin_C_G0917_v110.md#powers) | Singleton prime budget and power correspondence in (1). |
| [Finding](#finding) | [C917 v110 single measure](../../claims/Yin_C_G0917_v110.md#single) | Uniform constants and trimmed endpoint in (2) with no additional list. |
| [Finding](#finding) | [C911 v1](../../claims/Yin_C_G0911_v1.md#digits) | Only the reduction to shrinking reciprocal units preserving degree under all powers. |
| [Finding](#finding) | [C231 v1](../../claims/Yin_C_G0231_v1.md#all-positive-power-existence-descent) | Norm descent (17)–(19), positivity, unit preservation and degree drop. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | Section 1, pp. 1–2 of the retained preprint, normalized circle mean, integrability and one-variable root formula. |
| [Finding](#finding) | [Smy08 U002](../literature/Smy08/Yin_U002.md#smy08-u002) | Edition, survey scope and limits of the input cited by C911. |
| [Finding](#finding) | [Smy08 convention](../literature/Smy08/Yin_U002.md#smy08-reciprocal-number) | Section 5.1, (15), threshold for a nonzero nonreciprocal algebraic integer. |
| [Finding](#finding) | [Smy71 theorem](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Primary statement on p. 169 and reciprocal sign below the strict bound. |
| [Finding](#finding) | [Sha23 uniqueness](../../literature/pdf/Sha23.pdf#page=70) | Corollary 7.18 on a connected open domain, with the preceding closure step qualified above. |
| [Finding](#finding) | [Sha23 local argument](../../literature/pdf/Sha23.pdf#page=69) | Theorem 7.16, local power-series isolation at an accumulation point. |
| [Finding](#finding) | [CTV06 Lemma 3.1](../../literature/pdf/CTV06--arxiv-v1.pdf#page=5) | Preprint v1, pp. 5–6, real coordinate parametrization for binary vectors, for attribution. |
| [Finding](#finding) | [CTV06 Lemma 6.6](../../literature/pdf/CTV06--arxiv-v1.pdf#page=14) | Preprint v1, proof with one exceptional coordinate and limitation of the printed strict bound. |
| [Finding](#finding) | [BS11b series](../../literature/pdf/BS11b--arxiv-v2.pdf#page=3) | Preprint v2, (1.5)–(1.7), right limits and exterior sign. |
| [Finding](#finding) | [BS11b determination](../../literature/pdf/BS11b--arxiv-v2.pdf#page=9) | Theorem 2.2, common bound and fixed arc for the two-sided sequences. |
| [Finding](#finding) | [BS11b finite alphabet](../../literature/pdf/BS11b--arxiv-v2.pdf#page=13) | Section 5, pp. 13–14, single-series precedent only. |
| [Finding](#finding) | [R1668](Yin_R_G1668_v1.md#finding) | Comparison of the reciprocal observation space in C910 v16 only. |
| [Finding](#finding) | [R535](Yin_R_G0535_v1.md#current-effective-height-one-finding) | Self-review of the C281 grid count, including both complex axes. |
| [Finding](#finding) | [R562 v820](Yin_R_G0562_v820.md#finding) | Independent coverage of the original binary collision and support calculations. |
| [Finding](#finding) | [R1882](Yin_R_G1882_v1.md#finding) | Independent coverage of the sign alphabet, moving centers and analytic determination in C345 v939. |
| [Finding](#finding) | [R1883](Yin_R_G1883_v1.md#finding) | Comparison with the reflected pair in C345 v940 and the scope of the symmetric-arc precedent. |
| [Finding](#finding) | [R1693](Yin_R_G1693_v1.md#finding) | Earlier v111 proof, fixed-prime specialization, earlier-mass qualification and selected v110 input. |
| [Finding](#finding) | [R1763](Yin_R_G1763_v1.md#finding) | Matching v111 proof digest and independent check of both prime regimes of (3), used only at two with trivial corrections. |
| [Finding](#finding) | [R1522](Yin_R_G1522_v1.md#finding) | Independent comparison of the finite Euler recursion in v22. |
| [Finding](#finding) | [R1543](Yin_R_G1543_v1.md#finding) | Reviewed absolute radial bound for the integer pair at arbitrary endpoints. |
| [Finding](#finding) | [R1545](Yin_R_G1545_v1.md#finding) | Reviewed signs and cost of even interpolation through twice the endpoint. |
| [Finding](#finding) | [R1692](Yin_R_G1692_v1.md#finding) | Independent coverage of v110 (2) only, unaffected by the clarification for separate measures. |
| [Finding](#finding) | [R1126](Yin_R_G1126_v1.md#finding) | Independent check of the C911 reduction with the original factor and degree quantifiers. |
| [Finding](#finding) | [R515](Yin_R_G0515_v1.md#current-arithmetic-norm-finding) | Self-review of the equal-modulus norm computation and existence descent in C231. |
