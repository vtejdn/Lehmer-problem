---
author: Yin
---

# Review of precision and boundary estimates at an individual power

On 2026-12-10T15:20 UTC a reviewer outside the development of the new argument independently inspected the five prepared sections of G0917 physical version 7, including the final density assertion.
The review used the candidate and the directly cited results below.
The reviewer had previously inspected the first-coefficient boundary inequality used here.
No development notes, author explanations or previous review conclusions about the present proof were consulted.

<a id="finding"></a>
## Exact signed precision yields the stated individual and simultaneous bounds

The coefficientwise valuation, the inequality for the specified exponent, its dyadic consequence, the correction-independent positive-window exponent and the two density limits follow under the stated hypotheses.
Full root lists and net signed cyclotomic multiplicities suffice throughout.

For \(p\nmid M\), the normalized product over primitive roots has \(\log A_M=-\sum_{b\ge1}c_M(b)z^b/b\).
In \(p\log A_M(z)-\log A_M(z^p)\) the indices divisible by \(p\) disappear because \(c_M(pb)=c_M(b)\).
At conductor \(M\) the primitive roots are permuted.
At conductor \(pM\) the pushed factor is \(A_M^{p-1}\), and the original factor is \(A_M(z^p)/A_M(z)\); their ratio is \(H_M\).
At conductor \(p^aM\), \(a\ge2\), the pushed factor is the \(p\)-th power of the factor of order \(p^{a-1}M\).
Writing the two factors as shifted quotients of \(A_M\) gives the ratio \(H_M(z^{p^{a-1}})/H_M(z^{p^{a-2}})\), with opposite signs in adjacent rows.
The computation includes \(M=1\) with \(A_1=1-z\).
Signed powers cause no additional terms after taking formal logarithms.

The row at valuation \(j\) consequently has differences \(b_{p^{j+1}M}-b_{p^{j+2}M}\).
Their minimum valuation equals the minimum valuation of the nonzero multiplicities with \(p\mid h\): divisibility propagates from multiplicities to differences, and summing a finite tail gives the converse.
Choose a row attaining the finite minimum and divide by that common power of \(p\).
For distinct \(M\) in this row the primitive residue sets are disjoint, separable and nonzero because \(p\nmid M\).
The complex primitive power sum reduces to the sum on this residue set, as follows by reduction of the power-sum symmetric polynomial for the separable \(\Phi_M\).
Vanishing at every \(b\) prime to \(p\) would imply vanishing at every positive \(b\) by the permutation under Frobenius.
For \(r\) distinct residues, the matrix of powers \(1\) through \(r\) has determinant equal up to sign to their product times the Vandermonde product.
It is invertible even when \(p\mid r\).
At least one row weight is nonzero, so some prime-to-\(p\) index gives the claimed minimum, with its denominator \(b\) invertible.
If all columns are zero at positive levels the ratio is one.

For a zero-constant formal series, only finitely many powers contribute to each coefficient of its exponential or logarithm.
The elementary inequalities \(v_p(j)\le j-1\) and \(v_p(j!)\le j-1\) prove both divisibility implications at each precision \(u\ge1\).
In particular the argument at \(p=2,u=1\) needs no pointwise analytic convergence of the exponential.
Applying both implications at the exact logarithmic precision and at the next precision proves exactness for the series itself.

Reversal preserves the established congruence for full integral power polynomials, with \(1+v_p(n)\) digits independently of repeated roots.
Multiplication by a unit series of constant coefficient one preserves divisibility, giving at least the smaller of the two available precisions for \(G_{[p]}-G\).
The different positive means \(pn\mu,n\mu\) force a nonzero series difference.
A common normalized cyclotomic denominator turns both functions into polynomials with constant coefficient one and equal degree, since powering preserves the difference of numerator and denominator degrees.
It also preserves the first differing coefficient, the two logarithmic means and the boundary difference almost everywhere.
The earlier first-coefficient estimate therefore applies with \(M=(p+1)n\mu\) and \(4H-2M=2\int|\log|G_{[p]}|-\log|G||\).
For each normalized factor the product over the \(p\) preimages of \(z\) is \(1-\alpha^p z\).
Taking logs, adding signed multiplicities and using the contractivity of averaging on the Haar circle bounds that last absolute-difference integral by \((p+1)\int|\log|G||\).
The isolated zeros and poles have integrable logarithms.
This proves the precise factor in (1) at the specified power.

For dyadic \(n\), \(K=1\) gives precision \(2n\).
Writing \(I\) for the positive logarithmic integral gives \(\int|\log|F_n||=2I-n\mu\).
The cutoff \(n\mu\le1\) yields a linear bound on \(I\) at all large \(n\).
For bounded \(n\), if \(n\mu\le(\log 2)/6\) the right side of (1) is at least \(\sqrt 2-1\); above that cutoff Jensen gives \(I\ge n\mu\).
These estimates give the same absolute linear lower bound after reducing its constant.
The inequality \(2I\le\log(1+\|F_n\|_2^2)\) follows by the arithmetic-geometric mean inequality for \(1+|F_n|^2\); the two endpoint coefficients give \(\|F_n\|_2\ge\sqrt2\) for the finitely many small \(n\).
Jensen gives the asserted additional bound \(n\mu\) at every exponent.

For \(p\in[Y,2Y]\), \(j_p\log p=O_v(Y)\) including the ceiling.
The ordinary prime number theorem gives \(O(Y/\log Y)\) primes, so \(\log A=O_v(Y^2/\log Y)<L/2\) for a sufficiently small fixed \(\delta\) and large \(L\).
The interval for \(n\) has length \((v-u)e^L>A\); an interior multiple can be chosen before \(K\).
If \(t_p(K)\ge j_p\), the right side of (1) is at least \(p^{1+j_p}e^{-(p+1)v}-1\), strictly larger than \(2(p+1)e^Y\) by the choice of ceiling.
This applies to every listed prime at that single \(n\).
If several primes are supplied by the same conductor, their distinct totient factors \(p-1\ge2\) have product at least their sum (also for a singleton), and that product divides \(\varphi(h)\).
Consequently their expenses can be summed without counting the same conductor degree more than once.
The prime number theorem gives the two lower orders \(Y/\log Y\) and \(Y^2/\log Y\), respectively \(\gg\sqrt{L/\log L}\) and \(\gg L\) for fixed \(\delta>0\).

Finally fix a level and a target exceptional proportion.
Choose a finite set of primes sufficiently large for \((p^2/e-1)/(4(p+1))\) to beat the level and with the product of \(1-1/p\) below the target, using divergence of the reciprocal-prime sum even after a finite deletion.
Only after fixing that set use \(k\mu\to0\) to put \((p+1)n\mu\le1\) simultaneously for every member and every \(n\le k\).
At a multiple of any chosen prime (1) yields the displayed lower bound, since \(p^{1+v_p(n)}\ge p^2\) and \(I\ge\tfrac12\int|\log|F_n||\).
The complementary periodic set has limiting density equal to the product by the Chinese remainder theorem as \(k\to\infty\).
This proves vanishing exceptional proportion without any uniform prime-counting assertion for a moving modulus.
Using the level \(\tfrac12\log(1+e^{2A})\) in the integral result proves the claim for \(\log\|F_n\|_2\le A\).

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Individual power](../../claims/Yin_C_G0917_v7.md#one-power) | Single-power constants, signed corrections, dyadic integral and norm. |
| [Finding](#finding) | [Exact precision](../../claims/Yin_C_G0917_v7.md#precision) | All conductor layers, Vandermonde detection, formal logarithm and exponential at every prime. |
| [Finding](#finding) | [Transfer](../../claims/Yin_C_G0917_v7.md#transfer) | First unequal coefficient, rational clearing, Haar averaging and the small dyadic exponents. |
| [Finding](#finding) | [Positive window](../../claims/Yin_C_G0917_v7.md#many-primes) | One exponent for every correction, congruence thresholds and joint degree expense. |
| [Finding](#finding) | [Density](../../claims/Yin_C_G0917_v7.md#density) | Finite prime set chosen before the limit, counting multiples and the two exceptional proportions. |
| [Finding](#finding) | [Powered polynomial digits](../../claims/Yin_C_G0911_v1.md#digits) | Coefficientwise modulus for full lists and reversal. |
| [Finding](#finding) | [First coefficient](../../claims/Yin_C_G0917_v5.md#coefficient) | Equal-degree constant-one estimate involving the difference of boundary logs. |
| [Finding](#finding) | [Prime count](../literature/Ked07/Yin_U001.md#ked07-u001) | Fixed modulus one suffices for dyadic prime counts and the reciprocal-prime divergence. |
