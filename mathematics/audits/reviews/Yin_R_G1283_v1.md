---
author: Yin
---

# Review of jumps on dyadic conductor chains

On 2026-12-10T20:25 UTC I independently reviewed the three sections of the completed G0147 version 31 candidate.
While studying graphs with prime-ratio edges I separately noticed the preimage observation when \(p\mid m\), and mentioned it to the coordinator.
I did not take part in developing the reviewed candidate or communicate a derivation to its author.
In particular the primitive rotation quotient for \(p\nmid m\), the packing result and the interval application were first presented to me in the completed mathematical text.

<a id="finding"></a>
## The rotation quotient removes intermediate levels and the exceptional count allows a growing jump

For a root \(\alpha\) of \(Q\), multiplying \(X-\omega^{-1}\alpha\) over all \(p^j\)-th roots of unity gives \(X^{p^j}-\alpha^{p^j}\).
Taking the product over the original multiset gives the monic full-power identity even if some powers coincide.
Removing the factors indexed by \(p^{j-1}\)-th roots leaves the product over primitive rotations in \(E_j\), with normalization \(\omega^{-d}\) in each factor.
Its coefficients are algebraic integers fixed by the cyclotomic Galois group, hence rational integers.
The identity \(E_j Q_{j-1}(X^{p^{j-1}})=Q_j(X^{p^j})\) proves \(p^k\mid D_j\) directly on replacing each of \(Q_{j-1},Q_j\) by \(Q\) modulo \(p^k\).
No division by a nonunit in the coefficient residue ring is required.
The two terms of \(D_j\) have the same degree \(dp^j\) and are monic.
Their logarithmic measures differ by \(\varphi(p^j)a\mu>0\), using boundary invariance of the rotation and composition measures and additivity on products.
Thus \(D_j\) is nonzero of degree at most \(dp^j-1\).

When \(p\nmid m\), both power substitutions permute the primitive \(m\)-orbit.
Multiplication is a bijection from the pair of primitive orbits of orders \(p^j,m\) to the primitive orbit of order \(p^jm\).
In the averaged bound for \(\log|D_j|\), the positive parts of the two nonrotated terms each contribute \(H_m^+\), and the sum over rotations contributes \(\varphi(p^j)H_{p^j m}^+\).
At nonexceptional orders the mean log norm of \(D_j/p^k\) is nonnegative.
The triangle inequality incurs \(\log 2\) only once.
When \(p\mid m\), an order \(r\) satisfying \(r/(r,p^j)=m\) necessarily equals \(p^jm\), by comparing the \(p\)-adic valuation and the part prime to \(p\).
The uniform preimages now contribute \(p^j H_{p^j m}^+\), while \(Q_j-Q\) supplies \(H_m^+\), the same coefficient congruence and a difference of degree at most \(d-1\).
Distinct cyclotomic divisors consume their degrees in the appropriate nonzero difference.
The sum of both exceptional totient weights is at most \((dp^j-1)+(d-1)\), as required in (1).

For \(p=2\) the sums of the positive coefficients in the two lines are \(2+2^{j-1}\) and \(1+2^j\), both bounded by \(1+2^J\) whenever \(1\le j\le J\).
Summing the exceptional totient weights over these \(j\) gives \(O(2^Jd)\), since \(\sum_{j=1}^J(2^j+1)\ll 2^J\) with an absolute constant.
Applying the cardinality estimate to the union once gives \(O(\sqrt{2^Jd})\) exceptional lower endpoints.
After removing those endpoints from the low set, every forbidden pair would have a nonexceptional lower endpoint, so two retained lows cannot have ratio \(2^j\) in this range.
On each dyadic chain a block of \(J+1\) consecutive depths contains at most one retained low.
The number of nonempty blocks is \(\sum_{h\ge0}\#\{b\le M/2^{h(J+1)}:\ b\text{ odd}\}\), with only thresholds at least one contributing.
Replacing each odd count by half its threshold costs \(O(1)\) per nonempty term, and extending the geometric main term to infinity costs \(O(1)\).
The result is \(2^J M/(2^{J+1}-1)+O(\log(2M))\) uniformly in \(J\).
The levels congruent to zero modulo \(J+1\) realize one low in every nonempty block without a forbidden pair, proving sharpness of the combinatorial count.
Even for all integral ratios at least two, every two distinct elements of \((M/2,M]\) have ratio strictly smaller than two.

The chosen powers \(a_i\) depend only on the seed and the target \(t\).
The rounding leaves \(0\le t-a_i\mu_i<t/u_i\) and gives \((1+v_2(a_i))\log2\ge u_i-\log u_i+O_t(1)\).
Full power degree on the seed gives the claimed reciprocal minimum and fixes its own conductor cutoff at the original degree scale.
For each prescribed \(h_i\to\infty\) with \(h_i=o(u_i)\), both \(u_i/h_i\) and \(\log(2d_i)\) tend to infinity.
One can therefore choose \(2^{J_i}\to\infty\) subject to both strict little-oh restrictions in the proof.
The normalized exceptional count is \(O_L(\sqrt{2^{J_i}/\log(2d_i)})+o(1)\), and the threshold exceeds \(2h_i\) eventually.
The bounded powered measure gives \(V_m\le h_i\) outside \(o(M_i)\) orders, yielding the asserted bound for both signs on the same conductors.
Only \(J_i\) and the retained sets need depend on \(h_i\).
For fixed \(J\), using \(\sqrt{u_i}\) in the signed estimate gives the claimed coefficient of \(u_i\), including density \(3/7\) and coefficient \(1/5\) at \(J=2\).
At a fixed \(t\) interior to the proposed interval, the high set must intersect any set of relative size \(1/2+\eta\) once its growing threshold exceeds \(C\).
I found no gap in the three sections.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Primitive conductor jumps](../../claims/Yin_C_G0147_v31.md#jumps) | Rotation quotient, coefficient congruence, both normalized primitive orbits, multiplicities and combined exceptional degree. |
| [Finding](#finding) | [Dyadic packing](../../claims/Yin_C_G0147_v31.md#packing) | Summed exceptional weights, count for varying jump, sharp depth blocks and the all-ratios obstruction. |
| [Finding](#finding) | [Prescribed interval](../../claims/Yin_C_G0147_v31.md#interval) | Actual minima, quantitative fixed-jump cases and order of quantifiers for arbitrary sublinear thresholds. |
| [Finding](#finding) | [Successive Frobenius congruences](../../claims/Yin_C_G0911_v7.md#difference) | Uniform common divisibility for all later powers of the full original multiset. |
| [Finding](#finding) | [Adjacent-conductor inequality](../../claims/Yin_C_G0147_v23.md#edge) | First jump, primitive preimages and the two coefficient sums. |
| [Finding](#finding) | [Exceptional counts and signed means](../../claims/Yin_C_G0147_v23.md#density) | Natural count from totient weight and vanishing exception fraction for signed means under a bounded powered measure. |
| [Finding](#finding) | [Full-degree unit descent](../../claims/Yin_C_G0911_v1.md#digits) | Reciprocal seeds preserving all positive power degrees under failure of the gap. |
| [Finding](#finding) | [Power choice in a positive interval](../../claims/Yin_C_G0147_v23.md#interval) | Quantitative placement at the prescribed positive limiting measure. |
