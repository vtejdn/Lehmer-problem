---
author: Yin
---

# Independent review of the height bound for sums of radicals of Salem conjugates

## Finding

At 2026-12-26T15:48 UTC I found no mathematical gap in the entire [working candidate](../../claims/Yin_C_G0904_v273.md#statement) for Sheng Yin.
The reviewed bytes of Yin_C_G0904_v273.md have SHA-256 `CCEBFF634BE7ECE5D89DF815F5562EDDBA830B9D85E192A2E2A2825C14994667`.
The lower bound \(d\log\beta/128\), its strict-record specialization, the growth assertion and the counterexample to replacing \(\log\beta\) by \(\log\alpha\) are supported at the stated scopes.
The result concerns one Salem number at a time and supplies no verdict on the unrestricted Lehmer problem.

I was the Codex reviewer in a fresh isolated context and took no part in developing the proof.
Sheng Yin is the human record author.
I first formed findings from the fixed text, the mathematical portions of its cited inputs and the stated human requirements.
Only then did I compare the relevant decisions, source inspection evidence and earlier findings at the interfaces below.
I used no development discussion, author defense, drafts or alternative research routes.
The earlier reviews concern the inputs and supply no verdict on this candidate.

### Power index and irreducibility

I accept Smy15, Lemma 2 and Proposition 3, pp. 2–4, at the fixed-field scope recorded in the cited unit.
For clarity, the embedding count behind this application works already in degree four.
If \(\tau\) sends \(\alpha\) to \(\alpha^{-1}\), each nonreal embedding \(\sigma\) satisfies \(\sigma\tau=\bar\sigma\) on the generator, hence on \(K\).
A Salem element of \(K\) cannot be fixed by \(\tau\), since then all its images would be real.
Consequently none of the nonreal embeddings sends it to a real number, and only the identity sends it to itself.
For a Salem element \(z\) the number of embeddings fixing it is \([K:\mathbb Q(z)]\), so it has full degree and the other real image is its inverse.
The quotient of a larger Salem element by a smaller one is a unit with one expanding image, one contracting image and all remaining images on the circle, so is again Salem.
Bounded degree and bounded measure give only finitely many minimal polynomials by the coefficient bounds in C933 v35.
Repeated division by the least Salem element must reach that element after finitely many steps, giving \(\alpha=\beta^k\).
Every positive power has full degree by uniqueness of the expanding embedding.
The radical description is closed under products by taking common exponents, under inversion by negating exponents and under taking roots by multiplying the exponent on the left.
Any divisible subgroup containing the given generators and all torsion contains every such root, since the choices differ by torsion.
The conjugate bijection gives \(\Gamma_\alpha\subseteq\Gamma_\beta\), and raising the defining equations for \(\Gamma_\beta\) to the \(k\)-th power gives the reverse inclusion.
For a strict record, the same-degree competitor \(P_\beta\) rules out \(k>1\).

If \(v=\beta^{1/b}>1\) lies in \(K\), it generates \(K\) and both \(v\) and its inverse are integral.
The involution sends \(\beta\) to \(\beta^{-1}\), so \(v\tau(v)\) is torsion.
At any nonreal embedding its image is \(|\sigma(v)|^2>0\), forcing \(v\tau(v)=1\).
Such an embedding exists even for \(d=4\).
Hence \(b>1\) would give a smaller Salem element.
For any \(y^n=\beta\), the absolute value of the relative norm is \(\beta^{e/n}\) with \(e=[K(y):K]\le n\).
It belongs to the chosen real field even for a negative norm.
If \(e<n\), combining this value with \(\beta\) by Bézout gives the excluded root of order \(n/\gcd(e,n)>1\).
Thus the absolute degree of \(y\) is \(dn\).
This verifies (2) for the untwisted polynomial without imposing the hypotheses of the more general norm or unit results on \(\alpha\).
Indeed \(P_\beta\) divides \(P_\alpha(X^k)\) properly for \(k>1\).

### Integer sums, heights and separation of the radicals

For either sign of \(N\ne0\), the added entries contribute \(-N\) to both sums and zero height.
For \(N=0\) no change is needed.
Repetitions remain separate, and an empty or entirely torsion list cannot violate inversion since complex conjugation fixes \(N\).
A common even multiple \(n\) of the root orders works for arbitrary mixed products, since the quotient in (3) has torsion \(n\)-th power and hence is torsion.

Every \(u_j\) is a unit, so every finite local height vanishes.
In the finite normal field \(L\) each embedding of \(\mathbb Q(u_j)\) occurs \([L:\mathbb Q(u_j)]\) times on restricting the Galois group.
The uniform mean of \(\log^+|\sigma(u_j)|\) therefore equals \(m(P_{u_j})/\deg P_{u_j}\), counting both complex embeddings.
At each \(\sigma\) exactly one inverse pair goes to the real pair.
For each fixed \(i\) the events \(\sigma(x_i)=\beta\) and \(\sigma(x_i)=\beta^{-1}\) each have probability \(1/d\).
Only the first contributes for \(a_{ji}>0\), only the second for \(a_{ji}<0\), and zero exponents cost nothing.
Since \(\log|\sigma(y_i)|=\log|\sigma(x_i)|/n\), this gives \(h(u_j)=\lambda\sum_i|a_{ji}|/(dn)\) in (4) for all torsion twists, without any independence assumption on the images.

For every \(i\), (2) and normality allow both prescribed images of \(y_i\) in the same \(L\).
All other \(y_\ell\) then have images of modulus one, so each \(c_{i,s}\) inverts those radicals exactly.
It inverts every root of unity in \(L\) because conjugation inverts its image under \(\sigma_{i,s}\).
On \(y_i\) the multiplier is \(\sigma_{i,s}^{-1}(\omega^{-2s})\).
Thus \(R_i\) fixes the other radicals and all torsion, including its own multiplier \(\rho_i\).
The order of \(\rho_i\) is \(m=n/2\) since an automorphism preserves the order of \(\omega^{-2}\).
Consequently \(R_i^s(u_j)=\rho_i^{s a_{ji}}u_j\) for every \(s\ge0\).
The geometric average retains the chosen residue, so successive averages give zero subsums for the simultaneous classes.
This uses only the action on the terms and requires no commutation on the rest of \(L\).
When \(m=1\) the sole projection is the identity.

At least one class has nonzero reciprocal sum by additivity.
Removing its common monomial scales the two sums by mutually inverse nonzero factors, preserving (5).
Any representative with \(|r_i|\le m/2\), including either choice at a tie, gives \(|a_{ji}|\ge m-|r_i|\ge n/4\) when \(b_{ji}\ne0\).
The cost is charged to the original terms, even if the common monomial has positive height.

### Vanishing and both cases of the support estimate

For \(i\ne\ell\), the product \(c_i c_\ell\) inverts exactly \(t_i,t_\ell\) among the \(t\)'s and fixes the torsion coefficients.
Pairing the elements of any even subset gives all required zero values of \(f\).
Applying \(c_i\) to the reciprocal sum changes \(\zeta_j^{-1}\) to \(\zeta_j\) and leaves only coordinate \(i\) with exponent \(-b_{ji}\), so \(f(e_i)\ne0\).
Since \(t_i^2=x_i\) is nontorsion, the ratios \(x_i^{-b_{ji}}\) are one precisely for zero exponents and neither a ratio nor the quotient of two ratios in one coordinate can be \(-1\).

For \(p=1,2\), nonconstancy costs at least one support coordinate.
For \(p\ge3\), \(\chi F=\pm F\) pairs nonzero Walsh coefficients at complementary sets.
A nonzero coefficient at a set of size at least \(p/2\) must receive a contribution from a term depending on every coordinate of that set, by averaging over any missing bit.
Take this term as \(M\).

* In a nonzero difference (8) the equal parity of the two settings preserves a vanishing parity class on the remaining cube.
  The quotient of the restrictions of \(M\) is a nonzero scalar, so \(M\) cancels and each other term gives at most one product with unchanged remaining ratios.
  The two exclusions on ratios persist after zero terms are discarded.
  The original support sum is at least \(p/2+(p-2)^2/8=p^2/8+1/2\).
* If all differences vanish, both setting pairs are available for each pair of coordinates.
  Two-bit flips connect each parity class, so \(F/M\) has exactly two constant values, one zero and the other nonzero.
  Hence \(F/M=A_0+B_0\chi\) with \(B_0\ne0\), which puts \(\chi M=(F-A_0M)/B_0\) in the span of the given terms.
  Differencing on \(t=\lceil p/2\rceil\) chosen coordinates retains only products supported on all of them and multiplies the target by the nonzero factor \(\prod_{i\in T}(-q_i-1)\).
  With at most \(p-t\) survivors, assign a distinct remaining coordinate to each and apply evaluation at one minus \(q_{ji}\) times evaluation at zero there.
  Evaluation at zero in each unused coordinate preserves the target coefficient.
  Each survivor is killed while the target retains nonzero factors \(-q_i-q_{ji}\), contradicting the span inclusion even if some products coincide.
  Thus the support sum is at least \(t(p-t+1)\ge p^2/8\).

With \(p=g\), (4), (6) and (7) give \(\lambda g^2/(32d)=d\lambda/128\).
The base case covers \(g=2\), and dropping other classes uses only nonnegativity of height.

### Growth, comparison and the quartic example

C345 v726 (1) applies to the nontorsion algebraic integer \(\beta\) with \(F=\mathbb Q\), \(s=B=1\), and total logarithmic measure \(\lambda\).
Its selected proof and R562 v866 cover this unconditional branch, including the normalization \(d h(\beta)=\lambda\).
Multiplying the minimum by \(d\) gives two quantities tending to infinity, since \(d/(\log(2d))^3\to\infty\).
The implication for bounded summed height is uniform in \(k\) and in list length.
For \(O(d)\) individual twists the cost is \(O(\mu\max |a|)=o(1)\) under the specified hypothesis.
A shrinking sequence leaves every bounded degree by the coefficient bound \(2\binom ji\) at measure at most two.

For the quartic, the reduction modulo two has no linear factor and its remainder modulo \(X^2+X+1\) is \(X+1\).
The traces \((1\pm\sqrt{13})/2\) give exactly one real reciprocal pair and one circle pair.
Thus \(W^2=Q(2)Q(-2)=(-1)\cdot3=-3\), and the two primitive cube roots give the two choices of sign.
The four signed products sum to \(W\) before and after inversion, while the two torsion terms change from \(-W\) to \(W\).
The sum vanishes and its reciprocal sum is \(2W\ne0\).
Each of the four products has height \(2\log x/4\).
For \(\alpha=x^a\) the \(a\)-th powers of the products are signed products of conjugates, and Smy15 preserves degree four.
The total \(2\log x\) equals \(d\mu/128\) at \(a=64\) and falls below it for every \(a>64\).
This test needs no identification of \(x\) with the least Salem element and gives no sequence of measures tending to zero.

### Source coverage

I found the recorded source evidence sufficient for the uses here.
I used the cited Smy08 conventions and the Smy15 inspection of the retained author rendering, including its full-degree and smallest-element statements.
BZ97, pp. 103 and 105, gives the same height normalization and Corollary 2.1 for general integral sums, including zero, with constant \(\tfrac12\log((1+\sqrt5)/2)\).
CM10, Proposition 2.3, pp. 4–5 of the accepted manuscript, concerns the signs on Salem pairs.
These last two citations serve comparison and attribution respectively.
The action on arbitrary radicals and torsion is proved locally.
I relied on the linked inspection records for the editions and passages, without reopening original PDFs or auditing the external proofs anew.
The selected project findings below were checked only for the indicated interfaces.
This review makes no adoption decision, novelty claim or formal verification claim.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Scope](../../claims/Yin_C_G0904_v273.md#origin) | Single Salem input and comparison with the unrestricted question. |
| [Finding](#finding) | [Proposition (1)](../../claims/Yin_C_G0904_v273.md#statement) | All degrees from four, power index, divisible group, repetitions, arbitrary integral sums and strict records. |
| [Finding](#finding) | [Irreducibility (2)](../../claims/Yin_C_G0904_v273.md#radicals) | Conjugate bijection, positive roots, real norm and exclusion of a proper degree drop. |
| [Finding](#finding) | [Height (3)–(4)](../../claims/Yin_C_G0904_v273.md#height) | Common exponent, torsion, finite places and signed contributions to absolute height. |
| [Finding](#finding) | [Residue separation (5)–(6)](../../claims/Yin_C_G0904_v273.md#rotations) | Every pair, both conjugations, torsion action, successive projections, common factor and exponent cost. |
| [Finding](#finding) | [Cube values](../../claims/Yin_C_G0904_v273.md#cube) | Even flips, nonzero singleton values and exclusions on ratios. |
| [Finding](#finding) | [Support lemma (7)–(8)](../../claims/Yin_C_G0904_v273.md#parity) | Both base cases, Walsh pairing, restriction differences and the span contradiction. |
| [Finding](#finding) | [Return to heights](../../claims/Yin_C_G0904_v273.md#bound) | Support charge, zero-cost additions and the factor 128. |
| [Finding](#finding) | [Comparison and growth](../../claims/Yin_C_G0904_v273.md#comparison) | Absolute normalization, uniform divergence, small powers and limits for Lehmer. |
| [Finding](#finding) | [Counterexample](../../claims/Yin_C_G0904_v273.md#quartic) | Quartic data, signs, membership for each power, heights and threshold. |
| [Finding](#finding) | [Original contract](../../tasks/Yin_T_G0002_v1.md#contract) | Unrestricted total logarithmic measure, for scope comparison only. |
| [Finding](#finding) | [Smy08 height](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Primitive integer minimal polynomial, local weights and passage to a larger field. |
| [Finding](#finding) | [Smy08 U001](../literature/Smy08/Yin_U001.md#smy08-u001) | Edition and inspection scope for the height conventions. |
| [Finding](#finding) | [Smy08 Salem definition](../literature/Smy08/Yin_U003.md#smy08-salem-number) | Degree floor, inverse pairs and unique expanding conjugate. |
| [Finding](#finding) | [Smy08 U003](../literature/Smy08/Yin_U003.md#smy08-u003) | Edition and inspection scope for the Salem definition. |
| [Finding](#finding) | [Smy15, Lemma 2 and Proposition 3](../literature/Smy15/Yin_U001.md#smy15-u001) | Fixed real field, least Salem element, positive powers and unchanged degree in both applications. |
| [Finding](#finding) | [BZ97 normalization](../literature/BZ97/readme.md#overview) | Local degree weights on printed p. 103. |
| [Finding](#finding) | [BZ97, Corollary 2.1](../literature/BZ97/readme.md#sum) | Integral sum, reciprocal condition and constant on p. 105, for comparison. |
| [Finding](#finding) | [CM10, Proposition 2.3](../literature/CM10/readme.md#cm10-salem-kernel-attribution) | Manuscript edition and recorded inspection of the sign kernel. |
| [Finding](#finding) | [CM10 sign action](../literature/CM10/readme.md#exact-use-and-limits) | Even sign subgroup on the original pairs only. |
| [Finding](#finding) | [C933 v35, (9)](../../claims/Yin_C_G0933_v35.md#records) | Coefficient finiteness, strict minimum over all competitors and same-degree powers. |
| [Finding](#finding) | [C933 v35 decision](../../claims/Yin_C_G0933_v35.md#decision-dyadic-code-transfer) | Selection of the records argument and its review. |
| [Finding](#finding) | [C345 v336 hypotheses](../../claims/Yin_C_G0345_v336.md#statement) | Primitive unit and noncollision assumptions of the cited model. |
| [Finding](#finding) | [C345 v336 norm](../../claims/Yin_C_G0345_v336.md#norm) | Relative norm and degree comparison, checked directly in the untwisted case here. |
| [Finding](#finding) | [C345 v336 decision](../../claims/Yin_C_G0345_v336.md#decision-cyclotomic-radical-compression-reviewed) | Scope of the selected norm calculation. |
| [Finding](#finding) | [C901 v44 hypotheses](../../claims/Yin_C_G0901_v44.md#statement) | Degree restriction on the earlier field result. |
| [Finding](#finding) | [C901 v44 positivity](../../claims/Yin_C_G0901_v44.md#units) | Squared modulus at a trace place becoming complex. |
| [Finding](#finding) | [C901 v44 decision](../../claims/Yin_C_G0901_v44.md#decision-salem-field-below-two) | Scope of the earlier unit argument. |
| [Finding](#finding) | [C901 v51 hypotheses](../../claims/Yin_C_G0901_v51.md#statement) | Primitive inputs and the distinction between absolute height and total measure. |
| [Finding](#finding) | [C901 v51, (4)](../../claims/Yin_C_G0901_v51.md#orthogonality) | Disjoint supports and the equality for a single input. |
| [Finding](#finding) | [C901 v51 decision](../../claims/Yin_C_G0901_v51.md#decision-saturation-of-all-salem-conjugates) | Selection of the height calculation. |
| [Finding](#finding) | [L162 v1, (4)–(5)](../../ledger/Yin_L_G0162_v1.md#salem-kernel-class-population) | Conjugates of complex conjugation and their pairwise sums. |
| [Finding](#finding) | [C901 v49 hypotheses](../../claims/Yin_C_G0901_v49.md#statement) | Additional assumptions of the joint field theorem. |
| [Finding](#finding) | [C901 v49 inversions](../../claims/Yin_C_G0901_v49.md#inversions) | Two-label commutator on the original roots and abelian constants. |
| [Finding](#finding) | [C901 v49 decision](../../claims/Yin_C_G0901_v49.md#decision-joint-salem-splitting-fields) | Scope of the comparison with the joint result. |
| [Finding](#finding) | [C345 v726, (1)](../../claims/Yin_C_G0345_v726.md#statement) | Unconditional total measure bound specialized to the rational base. |
| [Finding](#finding) | [C345 v726 exceptional primes](../../claims/Yin_C_G0345_v726.md#primes) | The rational base is unramified and positive powers here retain degree. |
| [Finding](#finding) | [C345 v726 determinant](../../claims/Yin_C_G0345_v726.md#weighted) | Weight one and conversion from absolute height to total measure. |
| [Finding](#finding) | [C345 v726 estimates](../../claims/Yin_C_G0345_v726.md#range) | Absolute constant and both branches of the minimum. |
| [Finding](#finding) | [C345 v726 decision](../../claims/Yin_C_G0345_v726.md#decision-frobenius-subfield-cubic-reviewed) | Selected proof and independent finding for (1). |
| [Finding](#finding) | [C213 v2 quartic](../../claims/Yin_C_G0213_v2.md#quartic-projection-obstruction) | Polynomial, root pattern and explicit traces at the start of Section 4. |
| [Finding](#finding) | [C213 v2 decision](../../claims/Yin_C_G0213_v2.md#decision-isolated-whole-review-20261023-m04) | Exact source of the quartic data in C206 v1 and pertinent reviews. |
| [Finding](#finding) | [C206 v1, Section 6](../../claims/Yin_C_G0206_v1.md#argument) | Irreducibility modulo two, trace polynomial and root locations only. |
| [Finding](#finding) | [C206 v1 decision](../../claims/Yin_C_G0206_v1.md#decision-isolated-whole-review-20261023-m04) | Selected argument and independent coverage of the quartic input. |
| [Finding](#finding) | [R1890 v1](Yin_R_G1890_v1.md#finding) | Bounded-degree attainment and record exclusion of repowering. |
| [Finding](#finding) | [R562 v336](Yin_R_G0562_v336.md#cyclotomic-radical-compression-review) | Relative norm under the earlier seed hypotheses. |
| [Finding](#finding) | [R562 v1101](Yin_R_G0562_v1101.md#finding) | Positivity of the torsion norm in C901 v44. |
| [Finding](#finding) | [R562 v1108](Yin_R_G0562_v1108.md#finding) | Single-input logarithmic supports, integrality and height convention. |
| [Finding](#finding) | [R562 v1106](Yin_R_G0562_v1106.md#finding) | Two-label inversions and action on abelian constants in C901 v49. |
| [Finding](#finding) | [R562 v866](Yin_R_G0562_v866.md#finding) | Coverage of the unconditional bound, normalized determinant and parameter range in C345 v726. |
| [Finding](#finding) | [R505 v1](Yin_R_G0505_v1.md#current-complete-domination-finding) | Self-review of the quartic trace data in C213 v2. |
| [Finding](#finding) | [R800 v1 on C213](Yin_R_G0800_v1.md#fresh-c213v2-whole) | Independent coverage of the trace calculation. |
| [Finding](#finding) | [R800 v1 on C206](Yin_R_G0800_v1.md#fresh-c206-whole) | Independent coverage of the quartic irreducibility and root pattern. |
