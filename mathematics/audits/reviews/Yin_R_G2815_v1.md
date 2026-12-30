---
author: Yin
---

# Independent review of equal sums using almost every power

<a id="finding"></a>
## The finite bound and the count at one size

At 2026-12-30T02:33 UTC I independently checked the full statement and argument of [C990 v11](../../claims/Yin_C_G0990_v11.md#statement) for Sheng Yin.
The reviewed file had SHA-256 `026A0715558E9011FD2180201FFA89CA5EAAFBC1E5D3A6D2DE69091BF4002D13`.
I was an isolated agent with no role in developing the proof.
I formed and reported my first findings from the fixed text before consulting the input assessments or prior findings, then checked the cited arguments, comparison and source evidence.
I found no gap in (1)–(6) or their stated consequences.
The conclusion gives one common size for each sufficiently advanced member of every sequence satisfying (1).
It leaves the exact size undetermined and does not settle the existence of a sequence of Salem numbers tending to one or the full Lehmer problem.

### Controlling the real value

The sign twist is invertible and makes evaluation at either sign of the real root the same Horner recurrence with positive multiplier \(\beta\).
In a full block the probability of constancy is \(2^{1-b}\), so the expected count is \(J/2\).
The fraction exceeding \(J>0\) is at most one half, and \(J=0\) means there are no full blocks.
One change per constant block suffices because \(b\ge2\).
Any partial block can be completed with both signs, and each interval of length \(2b\) in the extended suffix contains a full block.
This construction also works for \(n=p\).

The restriction on \(b\) implies \(1<\beta<2\).
The overlap in the prefix induction follows from \(R_k+1-\beta^k=(2-\beta)R_k\ge0\), and \(\beta^p\ge2\) puts \(c_p\) in the covered interval.
The absolutely convergent tail satisfies \(\beta c_{i-1}=c_i-\sigma_i\).
Hence following \(\sigma_i\) multiplies the error by \(\beta\), and a reversal subtracts two in the direction of the error.
At the first threshold crossing the proposed magnitude is strictly below \(2\beta\).
Until \(\sigma_i\) has the sign of the error, the error keeps its sign, so there are at most \(2b-1\) further multiplications.
The proposed magnitude is then below \(2\beta^{2b}\), even if the word stops during this wait.
After subtraction the magnitude is in \([0,2(\beta^{2b}-1))\subset[0,2)\).
Zero error persists, and otherwise another reversal after \(k\) steps requires \(\beta^k(\beta^{2b}-1)>1\).
Thus at most \(1+n/D\) reversals occur, giving \(F\) after including the prefix and block changes.
The bound in (5) follows from \(\beta-1\ge\lambda\), \(n\lambda\ge\log2\) and \(\beta^{2b}<2\).

### Counting words and polynomials

All values at \(\alpha\) are algebraic integers in one degree \(d\) field.
In a common cell of side \(1/2\) all real differences have modulus below one and each complex difference has modulus at most \(\sqrt{2}/2\).
A nonzero difference would have absolute norm strictly between zero and one.
Counting each complex radius twice, the product of \(8R\) over real coordinates is at most \(6(8n)^d e^{n\nu}\le(48n)^d e^{n\nu}\).
The single exceptional radius is \(6n\) at \(\gamma\), and unit circle conjugates cost no exponential factor.
Including \(L_u(1)\) gives the claimed cardinality bound, so the largest fiber of original words has measure at least \(e^{-a}\) even when several words yield the same \(u\).

For \(f=d_H(\cdot,S)\) with mean \(m\), each conditional increment on revealing one of the \(n\) independent signs has range of length at most one by coupling the remaining signs.
The centered exponential estimate iterates to \(\mathbb E e^{t(m-f)}\le e^{nt^2/8}\) for \(t>0\).
The contribution on \(S\) is at least \(e^{-a+tm}\), giving \(m\le\sqrt{na/2}\) by optimization.
Negation preserves the uniform law, so the sum of the two distances has mean at most \(\sqrt{2na}\).
At least half the cube has sum at most twice this bound, without any independence between \(z\) and \(-z\).
Choosing nearest words separately and adding the two costs \(F\) gives (6).

Monic irreducibility makes vanishing at any root equivalent to divisibility over the integers.
Vanishing at one forces equal numbers of positive and negative coefficients, so \(n-h\) is even and the ordered subsets correspond bijectively to the ternary polynomials, including zero when \(h=n\).
At a zero coefficient either original sign costs one in (6), regardless of the common output sign.
At each occupied position the coefficient and fixed twist determine both output signs, and precisely one choice of original sign costs two.
Thus the total cost is \(h+2j\), with at most \(2^h\binom{n-h}{j}\) original words at that cost per polynomial.
Taking the union over all possible polynomials proves (4), also when \(E\ge n\).

### Uniformity and scope of the inputs

Write \(L=\log(1/\lambda)\).
Condition (1) gives \(n\rho^2\to\infty\), \(a=o(n\rho^2)\) and \(\nu=o(\lambda)\).
Since \(p\rho=O(1/L)\), eventually \(n\ge p\) and \(p=o(n\rho)\).
For \(b=\lceil3L\rceil\), \(J/(n\rho)=O(\lambda^{3\log2-1})=o(1)\) and \(D=(L-\log(2b)+o(1))/\lambda\).
It follows that \(E=(2+o(1))n\rho\).
Among at most \(n+1\) summands in (4) one has logarithm at least \(n\log2-\log(2(n+1))\).
Weighting its binomial terms by \(\rho^j\ge\rho^{(E-h)/2}\) gives the stated upper bound on the multiplicity.
Uniformly for \(0\le h\le E\), replacing \(\log(1/\rho)\) by \(L\) costs \(O(n\rho\log L)=o(n\lambda)\), and \(EL/2=n\lambda+o(n\lambda)\).
The other losses are \(O(\log(2n)+n\rho)=o(n\lambda)\), giving (2) with the same \(h\) and \(h=o(n\mu)\).
For \(\nu=0\), putting \(A=d\rho^{-2}\) bounds \(d\log(2n)/(n\rho^2)\) throughout the stated range by \(\log(2wA\log(2A))/(w\log(2A))=o(1)\) by monotonicity.
Salem numbers satisfy this conjugate condition, and all roots are nonzero, so translation preserves equality of the two sums.

For the comparison in v10 with \(r=2\), \(m\le s\) basis vectors and \(n-m\ge s\) zero weights give \(2^m\) size-\(s\) sums.
Disjoint equal sums must omit every basis vector, so choosing \(m\) of order \(n\mu\) incurs the indicated loss for arbitrary weights.
Only this example enters the comparison.
The [decision for v37](../../claims/Yin_C_G0933_v37.md#decision-integer-walsh-arrays) and the [decision for v88](../../claims/Yin_C_G0933_v88.md#decision-parameter-count-and-joint-colorings) cover the two proof inputs from C933.
The arguments used here require neither a special cube dimension nor a reciprocal polynomial.
I verified the conditional exponential estimate using the recorded Hoeffding endpoint argument, whose scaled log second derivative is at most \(1/4\).
I reused R1663 for Zhao's attribution of bounded differences and the recorded source inspection for Hoeffding, without a new inspection of the original publications.
I found no unresolved source premise at this scope.
I did not review the other conclusions of those materials, the surrounding strategy, development history or Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Origin](../../claims/Yin_C_G0990_v11.md#origin) | Opening summary, arbitrary weights comparison and the role of the real embedding. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0990_v11.md#statement) | All roots and sequences, normalization, counting conventions, (1)–(2), Salem specialization and interval lengths. |
| [Finding](#finding) | [Finite estimate](../../claims/Yin_C_G0990_v11.md#finite) | All allowed finite parameters, constants, parity and endpoints of (3)–(4). |
| [Finding](#finding) | [Control](../../claims/Yin_C_G0990_v11.md#control) | Sign twist, prefix cover, block completion, recurrence, timing, zero error and (5). |
| [Finding](#finding) | [Opposite words](../../claims/Yin_C_G0990_v11.md#opposite) | Embeddings, common fiber, distances, (6), divisibility, multiplicity and (4). |
| [Finding](#finding) | [Scale](../../claims/Yin_C_G0990_v11.md#scale) | Choice of block length, simultaneous bounds at one size and uniform losses through (2). |
| [Finding](#finding) | [Total measure](../../tasks/Yin_T_G0002_v1.md#contract) | Logarithm of the full product for monic polynomials. |
| [Finding](#finding) | [General weights](../../claims/Yin_C_G0990_v10.md#statement) | Definitions of size, number of sums and unused positions for two sets. |
| [Finding](#finding) | [Basis vectors](../../claims/Yin_C_G0990_v10.md#limits) | Necessity of omitting all exceptional positions and the number of sums, for comparison only. |
| [Finding](#finding) | [Cell count](../../claims/Yin_C_G0933_v88.md#cells) | Integer norm separation and the count per coordinate with unequal radii. |
| [Finding](#finding) | [Norm argument](../../claims/Yin_C_G0281_v1.md#norm-grid-support-bound) | Separation of distinct algebraic integers using all real and complex places. |
| [Finding](#finding) | [Cube estimate](../../claims/Yin_C_G0933_v37.md#sparsity) | Equation (13) and proof for \(n\) independent bits and distance to a nonempty set. |
| [Finding](#finding) | [Conditional ranges](../../claims/Yin_C_G0910_v14.md#pairs) | Coupling the unrevealed variables and iterating the conditional estimate only. |
| [Finding](#finding) | [Exponential moment](../literature/Hoe63/Yin_U001.md#independent-sum) | Printed p. 22, (4.11)–(4.16), applied separately to each conditional distribution. |
| [Finding](#finding) | [Source checks](Yin_R_G1663_v1.md#finding) | Zhao, §9.1, Theorem 9.1.1, p. 129 for unit changes and Hoeffding's conditional endpoint estimate. |
