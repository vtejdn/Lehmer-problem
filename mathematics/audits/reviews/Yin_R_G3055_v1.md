---
author: Yin
---

# Independent review of integral normalized derivatives of sublinear order

## Finding

At 2026-12-31T06:06 UTC I found no substantive gap in the full argument of C1011 v6, including (3) and (4).
For monic integer polynomials with all roots real in intervals of uniformly bounded length and \(2\le k=o(n)\), integrality of the normalized derivative forces \(Q=(X-a)^n\) with \(a\in\mathbb Z\) eventually.
One phrase about \(j!\) in the proof of (3) needs the factorwise reading explained below.
This finding covers the working file `Yin_C_G1011_v6.md` with whole-file SHA-256 `FC601285D9000639AC606DE11D8EE2E5CA5A563479407899B87620ECA5B96A26`.

I performed this initial review as a separate agent for Sheng Yin in a fresh isolated context and took no part in developing the proof.
I received the fixed input, the review instructions and the main agent's coordination context.
I formed my findings from the candidate and the cited mathematical passages with assessment histories withheld.
I then checked the relevant C1003 v4 selection, R2966 coverage and recorded source inspections.
I used no proposer dialogue, author defense or prior verdict on C1011.
This is an intermediate proof review and makes no Task determination.

### Normalization and the two ranges of prime sums

Differentiating the term of index \(j\le n-k\) gives the multiplier \((n-j)_k/(n)_k=(n-k)_j/(n)_j\).
In MSS15 the two signed inputs at dimension \(n\) have entries \((-1)^j b_j\) and \(\binom{n-k}{j}\).
The output sign cancels the first sign and all entries beyond \(n-k\) vanish, giving \(X^kF\) without a root sign restriction.
Reducing this rational multiplier shows that \(\binom nj/G_j\) divides \(b_j\) under (1) for \(1\le j\le n-k\).

In (5) the monotone first differences stay on one side of zero, so integrating the reciprocal denominator's derivative costs \(O(\delta^{-1})\).
For \(T\le Y^{3/4}\) the derivative has size comparable to \(T/Y\) and is eventually below \(1/2\) in modulus.
For the other range put \(d=j_0\).
The ceiling gives \(1/4\le v/d\le1/2\), including just after each jump, and \(d\) is bounded for fixed \(K\).
The translated square has a diagonal cost \(O(H^{-1})\) after normalization by \(Y^2\), since \(H\le Y\).
Squaring and averaging over the earlier shifts preserves this error up to a constant at each step.
The surviving support is the interval where all translates in the difference lie in the original interval.
On this interval the derivative of the final phase is an integral of \(f^{(d+1)}\) over the shift box, so it has constant sign and is monotone.
Outside a fraction \(O_K(Y^{-1/(4d)})\) of tuples, the derivative has upper scale \(Y^{v-1/2}(H/Y)^d\asymp Y^{-1/2}\) and lower scale smaller by at most a factor \(Y^{1/4}\).
Thus the last normalized sums cost \(O(Y^{-1/4})\), and the \(2^d\)-th root still gives a fixed power saving.

Write \(l=\log X\).
For \(T\le l^{500}\), the JY22 interval error after partial summation is \(O(Xl^{-10})\), since the total variation costs \(O(T)\).
Integration by parts costs \(O(X/T)\) including the endpoints, which suffices even for arbitrarily slow divergence of \(T\).
For \(T>l^{500}\), higher prime powers cost \(O(\sqrt X\,l^2)\).
Expanding \(\mu_0*\mathbf 1*\Lambda\) with the two cutoffs gives exactly the signs and the residual \(\Lambda_{\le Z}\) in the displayed Vaughan identity.
The residual vanishes since \(AX>Z\) eventually.
For \(m\le Z^2\) the length scale is at least \(AX^{4/5}\), and the phase scale at \(AX/m\) is \(A^{-a_0}T\).
A fixed enlargement of the exponent in (5) suffices, and the outer coefficient, logarithmic weight and harmonic sum cost at most three powers of \(l\) against \(l^{-200}\).

For the bilinear sum the least common multiple \(guv\) gives three harmonic sums in the divisor second moment.
Cauchy–Schwarz removes the \(m\)-coefficients before expanding the square.
The product restrictions for \(j,j'\) leave one interval in \(m\).
The near pairs number \(O(N^2l^{-150}+N)\), including the diagonal.
For the other pairs the scale is comparable to \(T|j-j'|/N\), hence at least a constant times \(l^{350}\) and polynomially bounded in \(M\) since \(M\ge X^{1/10}\).
Dividing the squared box estimate by \((MN)^2\) gives \(O(l^{-145}+l^5/N)\).
Its square root times \(O(l^2)\) tends to zero since \(N\ge X^{1/10}\).

### Prime distributions and the two binomial estimates

The zero character on each fixed subinterval gives its length, and (6) gives a vanishing average for every fixed nonzero character under the stated growth and separation hypotheses.
The product kernels have mass one and vanishing mass off each fixed neighborhood of zero.
Approximation on boxes therefore works with total mass tending to \(B-A\).
Fixed neighborhoods of the discontinuities and limiting boundaries can be shrunk after taking the limit, so no estimate for a growing frequency is needed.

For \(p\asymp X\) only boundedly many powers can occur since \(N\) is polynomially bounded and \(N-cX>0\) eventually.
For each exponent \(a\ge2\), a zero subsequential limit of \(N/X^a\) rules out a positive multiple.
A finite positive limit restricts \(p/X\) to neighborhoods of finitely many level points on \([A,B]\).
An infinite limit permits (6) with \(W=hN\) and exponent \(a\), so a distance \(O(X^{1-a})\) to an integer has vanishing normalized weight.
These alternatives exhaust subsequences and give the required \(o(X)\) loss.

In (8) the difference of factorial floors at level \(p^a\) equals the indicated borrow in subtraction of \(j\) from \(N\).
This bounds each prime's logarithmic contribution by \(\log n\).
The dyadic prime count in C1003 v4 gives a normalized loss \(O_C(\epsilon)\) below \(\epsilon k\) in the limit for fixed \(\epsilon\).
Above \(2k+1\) there is room for only one multiple in the combined span, and only \(j=k+1\) allows a shared factor at \(n-k\), costing at most \(\log n\) altogether.
In the middle range the exceptional higher powers cost \(o_\epsilon(k)\) because \(\log n/\log p\) stays bounded.

The sentence about \(j!\) in this range means that no individual factor contains \(p^2\), since \(p^2>j\) eventually.
A literal assertion \(p^2\nmid j!\) would fail even among retained primes.
For example, take a large prime \(p\), \(\epsilon=1/3\), \(k=2p\), \(j=k+1\) and \(n=4p^2+6p\).
The union of the two blocks lies strictly between \(4p^2\) and \(5p^2\), and \(v_p(j!)=2\) from the factors \(p,2p\).
Each block contains three multiples of \(p\), so both binomial valuations are one as predicted.
Equation (8) already subtracts all multiples at the first level, and the factorwise statement suffices at every higher level.

With \(c=\{1/x\}\), on \(0\le t<c\) the other residue is \(1+t-c\), so the intersection has length \((2c-1)_+\).
For \(j=k+1\) the threshold shifts by \(1/p\) modulo one, with wrapping confined to shrinking neighborhoods of finitely many cuts for fixed \(\epsilon\).
The omitted integral near zero is at most \(\epsilon\).
After inversion the interval from \(1/2\) to \(1\) contributes \(2\log 2-1\).
The remaining contribution is at most \(\tfrac14\sum_{a\ge1}(a+1/2)^{-2}\le1/4\) by the midpoint bound for \(x^{-2}\).
This gives a strict margin of at least \(3/4-\log 2>0\) below \(\log 2\).

For (4) a fixed nonzero character has numerator \((h_1+h_2)n-h_2k\), whose absolute value divided by \(m\) diverges even when \(h_1+h_2=0\).
For \(p>m\) the first residue condition gives a numerator multiple, and the second excludes every multiple in the other block, including at equality of the residue with \(m\).
The higher power deletion is harmless here.
The limiting weight for fixed \(B\) is \(\int_1^B x^{-1}(1-x^{-1})\,dx=\log B-1+1/B\).
Letting \(B\) grow after the lower limit proves divergence without uniformity in \(B\).

### Centering, sparse coefficients and the final exclusion

An integer shift commutes with normalized differentiation, and the interval bound controls every centered root even at a nearest-integer tie.
The coefficients of index one in \(Q,F\) give \(k\xi\in\mathbb Z\), and twice the coefficients of index two give the two integral multiples of \(A\).
Subtracting the multiple for \(Q\) from the one for \(F\) and multiplying by \(k-1+2n\) gives \(k(k^2-1)A-4kn(n-1)A\), so \(k(k^2-1)A\) is integral.
Thus the quantity in (9) equals \((k^2-1)(k\xi)^2-k^2(k^2-1)A\) and is integral.
Nonscalar real roots give \(0<V\le C_0^2\), so for \(k\ge2\) this forces \(n-1\le C_0^2 k^2(k^2-1)\) and rules out any bounded-order subsequence.

With \(m\) nonzero roots, \(b_m\) is their signed product.
On a bounded-\(m\) subsequence the nonzero integer \(b_m(1-R_m)\) would tend to zero.
Consecutive vanishing at \(i,i+1\) would erase the linear and constant terms of \(Q^{(n-i-1)}\).
The inherited roots and one simple root in each open gap exhaust the derivative degree at every step.
The resulting multiplicity at zero in \(Q\) would be at least \(n-i+1>n-m\).
Thus even with alternating zeros the required two indices in the first four exist eventually.

For \(i<j\) the positive factors \(1-k/(n-t)\) decrease strictly, so their initial geometric means give \(R_i^j>R_j^i\).
For \(t\le3\) their deviations from \(1-k/n\) are \(kt/(n(n-t))=O(1/n)\).
Both powers differ from \((1-k/n)^{ij}\) by \(O(1/n)\).
By integrality of the scaled coefficients and the elementary symmetric sum bound on the \(m\) nonzero roots, the two reduced denominators have product at most \(|b_i|^j|b_j|^i\le(C_0m)^{2ij}\), proving (10) and the uniform exponent \(16\).

If \(m\ge k\), the nonzero index can be chosen at \(k\) or \(k+1\), using \(b_m\) when \(m=k\).
Both indices are eventually within \(n-k\).
On the circle of radius \(2j/n\) the sum of the linear terms in the log modulus is at most \(j\) and the total quadratic error is \(O(j^2/n)=o(j)\).
Extracting the coefficient of the product and using the factorial estimates gives \(\log\binom nj-\log|b_j|\ge j\log 2-o(j)\).
Since \(j/k\to1\), (11) would force a limiting loss in (3) of at least \(\log 2\).

If \(ck\le m<k\) for any fixed \(c>0\), the disjoint blocks have combined span below \(2k\).
The prime count and (9) give \(\log G_m=O_c(m)\), and \(\frac1m\log\binom nm\ge\log(n/m)\to\infty\).
For \(m=o(k)\), (9) and (10) give both polynomial bounds required for (4).
Either case contradicts \(0<|b_m|\le C_0^m\) through (11).
These subsequence tests also exclude oscillation between the ranges.

The scalar root is rational by the first coefficient and integral by monicity.
For the excluded order \(k=1\), the nonscalar example \(Q=(X^2-1)^s\) has \(F=X(X^2-1)^{s-1}\).
The conclusion requires integrality of the whole normalized derivative and gives no exclusion for an individual factor after clearing denominators.

### Evidence and limits

I checked the cited local source records at their stated editions and passages.
I accept JY22 Theorem 1.1 at statement and applicability depth, including the passage from \(\psi\) to prime weights by removing prime powers.
I did not inspect the original external proofs or numerical inputs.
The candidate supplies the convolution identity for \(\Lambda\), the growing-shift estimate and the weighted character argument locally.
The polynomial range for higher powers is established in v6 itself.
The C1003 v4 text before its assessment history with one final line feed reproduces the input digest in R2966.
I checked the elementary prime count and the real-rooted coefficient test directly.

### Verified clarifications

At 2026-12-31T06:11 UTC I verified the four clarifications in [C1011 v6](../../claims/Yin_C_G1011_v6.md#statement) with whole-file SHA-256 `B346B2F79C6A73738A8EAE368B72BCB8A9D9FF29C2C4278DAAE05335AAC623EF`.
Each replacement occurred exactly once.
Reversing the four substitutions in memory reproduced the original whole-file SHA-256 `FC601285D9000639AC606DE11D8EE2E5CA5A563479407899B87620ECA5B96A26` covered by the [initial finding](#finding).

In the [adjacent blocks](../../claims/Yin_C_G1011_v6.md#common), \(p\ge\epsilon k\) gives \(p^2\ge\epsilon^2 k^2>k+1\ge j\) eventually for fixed \(\epsilon>0\).
The first level of (8) counts all \(\lfloor j/p\rfloor\) multiples in the factorial, and every higher level contributes zero from that factorial.
This resolves the wording concern above.
The [coefficient comparison](../../claims/Yin_C_G1011_v6.md#finish) now restricts (11) to the defined range \(1\le j\le n-k\), which contains every index used in the proof.

I checked only the [first two coefficients in C1011 v5](../../claims/Yin_C_G1011_v5.md#variance) for the comparison with the [variance calculation in v6](../../claims/Yin_C_G1011_v6.md#variance).
For \(2\le k\le n-2\), subtracting \(k(2n+k-1)(W-U)+4k^2U\) from \((k^2-1)b^2\) there gives \(k^2(k^2-1)V/(n-1)\) since \(b=k\mu\) and \(A=\mu^2-V/(n-1)\).
This is the integer in (9), positive for nonscalar real roots.
The v5 passage serves solely as a parallel comparison and v6 proves (9) independently.

I checked the [reciprocal sum attribution](../../claims/Yin_C_G1011_v6.md#sums) against the [local statement of Ari20, Lemma 1, p. 1](../literature/Ari20/readme.md#increments).
After negating the phase if needed, the mean value theorem gives monotone increments in \([\delta,1/2]\subseteq[\delta,1-\delta]\) for \(0<\delta\le1/2\).
For decreasing positive increments, negating the reversed list makes the increments nondecreasing and preserves the modulus of the exponential sum.
The recorded bound \(2/\sin(\pi\delta)\le1/\delta\) therefore applies, and v6 retains its direct proof.
All four clarifications preserve the affirmative finding at its original mathematical scope.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Construction](../../claims/Yin_C_G1011_v6.md#origin) | I checked how the zeros and ones give the derivative input. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G1011_v6.md#statement) | I checked the quantifiers, normalization, convolution and both arithmetic estimates. |
| [Finding](#finding) | [Reciprocal sums](../../claims/Yin_C_G1011_v6.md#sums) | I checked uniformity in the subinterval, scale and shift count in (5). |
| [Finding](#finding) | [Prime sums](../../claims/Yin_C_G1011_v6.md#primes) | I checked both ranges of (6), the cutoffs, pair separation and total error. |
| [Finding](#finding) | [Distributions](../../claims/Yin_C_G1011_v6.md#distribution) | I checked the product measure, moving cuts and all higher power regimes. |
| [Finding](#finding) | [Adjacent blocks](../../claims/Yin_C_G1011_v6.md#common) | I checked the valuation levels, overlap, limiting integral and strict margin in (3). |
| [Finding](#finding) | [Separated blocks](../../claims/Yin_C_G1011_v6.md#separated) | I checked character separation, divisibility and the order of limits in (4). |
| [Finding](#finding) | [Initial coefficients](../../claims/Yin_C_G1011_v6.md#variance) | I checked (9), root multiplicities and the two rational powers in (10). |
| [Finding](#finding) | [Final comparison](../../claims/Yin_C_G1011_v6.md#finish) | I checked (11), the circle estimate and all subsequences of the nonzero root count. |
| [Finding](#finding) | [Scope](../../claims/Yin_C_G1011_v6.md#limits) | I checked the scalar case and the restriction to the entire normalized derivative. |
| [Finding](#finding) | [Prime count](../../claims/Yin_C_G1003_v4.md#large) | I checked the dyadic central binomial argument used at small primes and for comparable blocks. |
| [Finding](#finding) | [Earlier power estimate](../../claims/Yin_C_G1003_v4.md#powers) | I checked the range of the comparison with the earlier fourth-power bound. |
| [Finding](#finding) | [Real roots](../../claims/Yin_C_G1003_v4.md#mean) | I checked the backward multiplicity argument and the coefficient bound after centering. |
| [Finding](#finding) | [C1003 v4 selection](../../claims/Yin_C_G1003_v4.md#decision-growing-exceptional-count) | I checked the selection of the cited arguments and review after my initial findings. |
| [Finding](#finding) | [R2966](Yin_R_G2966_v1.md#finding) | I compared the input digest and the coverage of the prime count, power comparison and nonzero index test. |
| [Finding](#finding) | [MSS15](../literature/MSS15/Yin_U001.md#finite-free-definitions) | I checked the signs and binomial normalization in arXiv 1504.00350v2, Definition 1.4, equation (4). |
| [Finding](#finding) | [Tao10](../literature/Tao10/Yin_U001.md#tao10-u001) | I checked the comparison with Section 1, Corollary 5 for fixed shifts and Proposition 1 for characters. |
| [Finding](#finding) | [JY22](../literature/JY22/readme.md#error) | I checked arXiv 2204.01980v2, Theorem 1.1, equation (1.3), for the interval error with exponent 510 and limiting masses. |
| [Finding](#finding) | [Hel12](../literature/Hel12/readme.md#identity) | I checked arXiv 1205.5252v4, Section 2.5, equations (2.20)–(2.21), for the coefficient identity with equal cutoffs. |
