---
author: Yin
---

# Independent review of Fourier concentration and convolution on a prime cycle

## Finding

At 2026-12-27T05:12 UTC I found no mathematical gap in the full [C933 v158 candidate](../../claims/Yin_C_G0933_v158.md#statement).
I checked the 12,388-byte working file with SHA-256 `06542BD3E6E976469EF3C24AFB10FA7EA61CE819629EC15D1A6371DC132F000D`.
Fourier concentration alone does not ensure that convolution with a kernel of the stated norm meets both error requirements.
The constructed point satisfies \(\log |H_x|\gg n\), so the example lies outside the additional small-group hypothesis.

I reviewed the proof for Sheng Yin in a fresh isolated agent context and took no part in its development.
The assignment identified the adoption of v157 and the interfaces to check.
I formed my first findings from the candidate and the cited mathematical passages with assessment histories withheld, before consulting the relevant decisions, earlier findings and source inspection reports.
I received no proof development discussion or author defense.
This intermediate review covers the specified candidate and gives no Task verdict on the unrestricted gap in positive total logarithmic Mahler measure.

### Choice of the two sets and the rational lift

Uniformly for \(n\ge B^2\), the relative floor errors in \(r,q\) are at most \(B/n,\sqrt B/n\), respectively.
Thus \(r\sim n/B\), \(q\sim n/\sqrt B\), and \(r\le\lfloor rL\rfloor\le q<n/2\) eventually since \(L/\sqrt B\to0\).
For either \(m\), monotonicity of \((\log n)/n\) gives \(\log n/m\le4L/B\) with no upper bound on \(n\).

The logarithmic moment estimate follows termwise from \(\log(1+p(e^s-1))-ps\le p(e-2)s^2\) for \(|s|\le1\).
With \(s=tb_k\) and \(pq=m\), the logarithmic moment of the sum is at most \(mt^2\) for \(|t|\le1\).
Both choices \(t=\pm D/(2m)\) are admissible since \(D/(2m)=2\sqrt{\log n/m}=o(1)\).
The probability of any failed bound among all coordinates is at most \(2n\exp(-D^2/(4m))=2n^{-3}<1\).
The zero coordinate counts the selected indices, so at most \(D\) additions or removals suffice and change any sum by at most \(D\).
The final error is at most \(2D/m\), as in (4).
The two choices of \(m\) can be made separately since they use the same deterministic \(g\) and require no relation between their sets.

The \(2q\) signed frequencies are distinct and nonzero.
Each cosine therefore contributes squared norm \(n/2\), and the \(r\) common positive frequencies give \(\langle f,g\rangle=n/(2q)\).
This proves (5) with \(h_0=0\) and zero mean.
Since \(\sum_j Qh_j=0\), the sum \(d\) of the fractional parts is an integer.
When positive, it is strictly smaller than the number of positive parts, all of which occur away from zero.
Incrementing \(d\) such floors preserves the zero coordinate and restores the exact sum, also allowing \(d=0\) with no change.
For every integer \(Q\ge\sqrt n\) the resulting error satisfies \(\|b\|_\infty\le1/B\) and \(\|b\|_2\le1\).
Consequently \(\|u\|_2^2=B/2+O(\sqrt B)\) and \(L\|u\|_\infty=O(L^{3/2}/\sqrt B)=o(1)\).
The centered lift has positive energy and zero mean, so its reduction is nonconstant.
The multiplier of \(S-I\) has modulus at most \(2\pi q/n\) on the support of \(h\) in frequency space and at most two everywhere.
Thus \(\|\Delta u\|_2\le(2\pi q/n)\|h\|_2+2\|b\|_2=O(1)\) without a spectral restriction on the rounding error.

### Concentration and the value at zero

On the \(2r\) frequencies of \(P\) the ratio of the coefficients of \(g\) to those of \(f\) is \(r/q\).
The omitted part of \(h\) has squared norm \(2(q-r)n/(4q^2)=O(\sqrt B)\).
This order persists for \(u\) by the bound on \(b\), and for \(v\) since the Taylor remainder has squared norm at most \(4\pi^4\|u\|_\infty^2\|u\|_2^2=O(L)\).
For \(K\ge2\) the retained count is at least \(2r\), including at the floor boundary, and ranking maximizes retained energy even with ties.
For \(K\ge B\) the tail vanishes, and for \(2\le K<B\) one has \(\sqrt B\log(2K)=o(B)\) uniformly.

For the threshold in v156, \(B_v=4\pi^2B\) bounds the phase energy by the pointwise Lipschitz estimate.
The frequencies below or at the threshold inside \(P\) contribute at most \(2r B_v^2/(nK)=O(B/K)\) in counting energy.
Adding the omitted energy suffices through \(K=B^2\) since \(\log(2K)=O(L)\) there and \(\log(2K)/K\) is bounded.
Above \(B^2\) the whole threshold sum divided by \(n\) is at most \(B_v^2/K\), which gives the same logarithmic bound by monotonicity of \(\log(2K)/K\).
This verifies concentration directly without assuming the order bound used to deduce it in v156.

### Quantifiers and the two approximation classes

Fix the constructed \(u\) before choosing any real kernel and write \(\epsilon=B^{1/4}\|a\|_2\).
The stipulated condition is precisely \(\epsilon=o(1)\) along the sequence.
Convolution commutes with the cyclic difference, giving \(\|\Delta(w-u)\|_\infty\le\|a\|_2\|\Delta u\|_2+2\|u\|_\infty=o(1)\).
Whenever the maximum error bound holds, adjacent nearest integers to \(w-u\) differ by at most \(\|\Delta(w-u)\|_\infty+1/(16L)<1\) eventually.
Their common value has modulus at most \(1/(32L)\) by the zero means of \(u,w\), so it vanishes.
This identifies every circle error with the absolute real error and gives \(|w_0|\le1/(32L)\).

Inversion and Parseval give the norm \(\sqrt{2r/n}\) for evaluation at zero after \(P\).
In particular \((Pu)_0=1-r/q+O(\sqrt{2r/n})\).
The convolution multiplier commutes with \(I-P\), so \(|((I-P)w)_0|\le\|a\|_2\|(I-P)u\|_2=O(\epsilon)\).
Subtracting these estimates gives \(|(P(u-w))_0|\ge 1-1/(32L)-O(B^{-1/2}+\epsilon)\), whose right side is eventually positive.
The evaluation bound then gives
\[
 \sum_j\rho_j^2=\|u-w\|_2^2
 \ \ge\ \frac{n}{2r}\left(1-\frac1{32L}-O(B^{-1/2}+\epsilon)\right)^2.
\]
All constants are independent of \(n,Q\) and the kernel, with the rate depending on the sequence through \(\epsilon\).
This proves (2) even along a subsequence on which the maximum bound holds.
For \(F=-F\) the inverse transform of its indicator is real with squared norm \(|F|/n\), giving the asserted range \(|F|=o(n/\sqrt B)\).

For free coefficients, \(m=\lfloor rL\rfloor\sim nL/B\) makes the real difference \(f-f^{(m)}\) supported on at most \(2(r+m)\) frequencies, regardless of overlap.
This is eventually below \(n/B^{1-\delta}\) for each fixed \(\delta>0\).
The remaining error is \(f^{(m)}-g+b\), with maximum \(O(\sqrt{\log n/m}+1/B)=o(1/L)\) and squared norm at most \(n/m-n/q+2=O(B/L)\).
These are simultaneous estimates for the same \(u\).
By (2), any sequence of real kernels producing these approximants must violate the stated norm condition.

### The group of the first difference

Since \(\|\Delta u\|_\infty=o(1)\), the unique centered lift of \(y=Sx-x\) is the rational vector \(\Delta u\).
A constant \(y\) would make this lift constant and hence zero by cyclic summation, contradicting nonconstancy of \(u\).
Take a fixed \(B_0\ge1\) dominating \(\|\Delta u\|_2^2\) by (6).
In v152 the cyclic matrix of this lift has row energy at most \(B_0\) and its integer image modulo one is \(H_y\).
The matrix sends each root vector to the inverse root vector times the corresponding Fourier coefficient.
Vanishing at a nontrivial root for prime \(n\) would make the rational polynomial of degree less than \(n\) a scalar multiple of \(1+X+\cdots+X^{n-1}\), impossible for this lift.
Only the constant mode vanishes, giving real rank \(n-1\) since complexification preserves rank.

I checked the finite image estimate underlying v152 (9).
For the columns with a large entry, the conditional probability of including a second column is \((b-1)/(s-1)\) when \(s>1\), in the notation of v152.
The noise variance and half-separation bound give average error at most \(s/(32(s-1))\le1/16\), with zero noise when \(s=1\).
Fixing a subset before the entropy calculation loses at most \(b h(1/16)\) by conditional subadditivity and concavity.
For the small independent columns, the invertible minor lets the modular observation and the rounded integers recover all input bits.
With \(L_0=\log(2B_0)\), the moment exponent is bounded by \(L_0\) at both signs of \(64L_0\).
The integer tail at level \(l\ge1\) is therefore at most \(2e^{-31L_0 l}\).
The weighted entropy bound gives a cost at most \((2+62L_0)/(e^{31L_0}-1)\le2^{-24}/B_0\) per selected row against input entropy at least \(2^{-12}/B_0\) per bit.
The two bounds concern the same image, so their maximum dominates half their sum over the split basis.
This yields \(\log |H_y|\ge c(n-1)/(B_0\log^2(2B_0))\).
Since \(F(S)y=F(S)(S-I)x\), every element of \(H_y\) belongs to \(H_x\), with no requirement on the exact order of \(x\) or on common factors of \(n,Q\).

### Comparison and source evidence

The real test in v157 allows fixed \(M>0\) and \(A>0\).
The comparison in v158 takes \(M\ge1\), so \(\lambda/4\le1/32\) and the permitted kernel sequences all satisfy (2) of v158.
The constructed lift meets both size bounds eventually for each such \(A\), and any lift satisfying the maximum size bound must then equal this centered lift.
With maximum error at most \(1/(32L)\), the lower bound in (2) exceeds \(B/(1024M)\) eventually.
The free approximation meets both error tolerances for every fixed \(M\) eventually.
The example leaves the two-kernel phase test untreated.
Here \(B\log |H_x|/n\to\infty\), consistent with the conditional conclusion of v157 and excluding the bounded ratio assumed in its separate projection argument.
The v156 and v157 statements supply comparison parameters only.

I checked the input selections and relevant scopes of [R2252](Yin_R_G2252_v1.md#finding), [R2259](Yin_R_G2259_v1.md#finding) and [R2260](Yin_R_G2260_v1.md#finding).
The mathematical bodies of v152, v156 and v157 through their last sentence with one final line feed match the respective candidate hashes in those findings.
The shift and group formulas from v113 extend directly to the full torus without a recurrence.
For v152 I checked the finite entropy formulas in v76 (15) and the following paragraph by concavity and factorization of joint probabilities.
Li26, arXiv version 2, page 1 supplies the Shannon entropy convention in nats only.
I accept cyclotomic irreducibility over the rationals from the Mil22 unit for Milne's Kea Books edition, Chapter 5, Lemma 5.9 and Theorem 5.10, pages 83–84.
Characteristic zero meets the field condition, and the unit records inspection of the statements and first proof.
I found the local source evidence adequate for these uses and did not independently inspect the original publications.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Question](../../claims/Yin_C_G0933_v158.md#origin) | I checked which concentration and real prediction properties the example compares. |
| [Finding](#finding) | [C933 v158 statement](../../claims/Yin_C_G0933_v158.md#statement) | I checked all quantifiers, both vectors in (1), the implication (2), the simultaneous estimates (3) and the group claims. |
| [Finding](#finding) | [Cosine sets](../../claims/Yin_C_G0933_v158.md#sampling) | I checked the two sample sizes, signed moment estimates, union bound and exact cardinality for unbounded lengths. |
| [Finding](#finding) | [Rational lifts](../../claims/Yin_C_G0933_v158.md#rounding) | I checked (5), the fractional parts at zero and elsewhere, both rounding norms, centering and (6). |
| [Finding](#finding) | [Fourier concentration](../../claims/Yin_C_G0933_v158.md#spectrum) | I checked the projection and point evaluation, the nonlinear remainder, all cutoffs in (1) and the phase threshold. |
| [Finding](#finding) | [Convolution](../../claims/Yin_C_G0933_v158.md#obstruction) | I checked the common integer, its mean, the residual at zero, the squared error and exact projections for arbitrary allowed sequences. |
| [Finding](#finding) | [Free coefficients](../../claims/Yin_C_G0933_v158.md#sparse) | I checked the size of the support and both error estimates for the same rounded lift. |
| [Finding](#finding) | [Difference group](../../claims/Yin_C_G0933_v158.md#group) | I checked nonconstancy, the centered energy, the prime rank estimate and subgroup inclusion. |
| [Finding](#finding) | [Consequences](../../claims/Yin_C_G0933_v158.md#scope) | I checked the comparison for fixed parameters and the separate restrictions on the group size and the phase test. |
| [Finding](#finding) | [C933 v152 cyclic span](../../claims/Yin_C_G0933_v152.md#statement) | I checked the shift convention, the full rational torus, the fixed lift and the admissible energy bound. |
| [Finding](#finding) | [Finite image](../../claims/Yin_C_G0933_v152.md#image) | I checked the row hypothesis and the entropy bounds on translated projections. |
| [Finding](#finding) | [Larger entries](../../claims/Yin_C_G0933_v152.md#decoding) | I checked the average decoding error and conditional entropy loss in (4). |
| [Finding](#finding) | [Small entries](../../claims/Yin_C_G0933_v152.md#rounding) | I checked reconstruction by an invertible minor and the entropy cost in (5)–(8). |
| [Finding](#finding) | [Column basis](../../claims/Yin_C_G0933_v152.md#combination) | I checked the common image in the basis split and the cyclic rank application. |
| [Finding](#finding) | [Primitive roots](../../claims/Yin_C_G0933_v152.md#primitive) | I checked the rank identity and (9) with an absolute energy bound for the difference. |
| [Finding](#finding) | [Prime specialization](../../claims/Yin_C_G0933_v152.md#prime) | I checked the degree obstruction to a vanishing nonconstant mode for a rational lift. |
| [Finding](#finding) | [C933 v156 threshold](../../claims/Yin_C_G0933_v156.md#statement) | I compared the counting normalization, phase energy parameter, weak coefficient set and order hypothesis in (2). |
| [Finding](#finding) | [C933 v157 tests](../../claims/Yin_C_G0933_v157.md#statement) | I compared the lift assumptions, kernel exponent, both error tolerances and the separate phase case. |
| [Finding](#finding) | [C933 v157 projection](../../claims/Yin_C_G0933_v157.md#residual) | I checked where the additional order bound enters the comparison with the projection estimate. |
| [Finding](#finding) | [C933 v113 conventions](../../claims/Yin_C_G0933_v113.md#statement) | I checked the shift direction and the polynomial orbit used in v152. |
| [Finding](#finding) | [C933 v76 entropy](../../claims/Yin_C_G0933_v76.md#masked) | I checked (15) and the finite conditioning rules used in v152. |
| [Finding](#finding) | [Li26 entropy](../literature/Li26/Yin_U001.md#li26-positive-order-comparison) | I checked the definition of finite Shannon entropy with natural logarithms. |
| [Finding](#finding) | [Mil22 cyclotomic degree](../literature/Mil22/Yin_U001.md#cyclotomic-degree) | I checked the recorded edition and the rational irreducibility input for the prime rank argument. |
