---
author: Yin
---

# Independent review of the zero count for a long nonpositive integer prefix

<a id="finding"></a>
## Scope and conclusion

At 2026-12-29T15:12 UTC I found no gap in [the zero count](../../claims/Yin_C_G0980_v6.md#statement), its proof or its stated applications.
I reviewed the unassessed version with SHA-256 `CCD52C31170C1A0A6550C9673CC577E22BBF36D61063680E6529B8594B8FAE62`.
I worked as an isolated agent for Yin and took no part in developing the argument.
I read the statement, proof and necessary mathematical passages and reported my initial findings before consulting assessments, prior reviews or source inspections.
I received no proposer discussion or defense of the proof.
I then checked the input selections, their coverage and the source evidence.
This finding covers the intermediate claim, with no conclusion about arbitrary Salem polynomials or completion of Lehmer's problem.

### Uniformity and propagation

Fix \(0<a<1/2\) and \(A>0\).
If the positive lower bound for the liminf failed to be uniform, for each \(i\) one could choose an admissible family with liminf less than \(1/i\).
Taking a member with \(m<1/i\), \(mn/L>i\) and \(K/L<2/i\) would give precisely the forbidden sequence.
The coefficient allowance at late indices is genuine.
For example, take \(n=p^3\), \(D=2z^p+2^p z^{p^3}\) and \(G=1-D\).
For large \(p\) the positive root has \((\log 2)/p<m<(\log 3)/p\), so the second term is uniformly negligible on the prescribed circle while its coefficient exceeds every fixed power of its index.

Along a hypothetical sequence with \(K=o(L)\), Cauchy's coefficient bound gives a tail bounded by \(m^{-A}e^{-(b-a)m(n+1)}/(1-e^{-(b-a)m})\) for each fixed \(b>a\).
It beats every power of \(m\), including after division by \(\delta\ge1-r\).
Thus \(D(r)=1+o(m^2)\), the first digit exists and the upper bound \(rD(r)\) on the smaller disk leaves a zero-free margin of order at least \(m\).
For \(|s-2|\le1/4\), the lower bound follows from \(1-e^{-3mh/4}\ge3\delta/4\).
Removing one copy of \(z^h\) leaves mass \(\delta+o(m^2)\) at \(r\), and \(|1-e^{-smh}|\ll\delta\) holds also for \(mh\to0\).
This gives both bounds for the normalized function uniformly in \(h\).

For \(a<b<1/2\), the larger disk has minimum real part greater than \(a\) and diameter smaller than the period length \(2\pi/m\).
The substitution preserves multiplicities and counts each image zero at most once.
The factors of \(J\) have unit boundary modulus, and on the inner disk of radius \(1/8\) their moduli are at least \(1/(16d)\).
The maximum principle for \(f/J\) permits zeros on the outer circle.
For positive frequency \(j\) and radius \(t<d\), the Fourier coefficient of \(\Re g\) is \(u_jt^j/2\).
Bounding each frequency of the nonnegative deficit by its mean gives the stated majorant on \(d'\) and \(u_j=o(L)\) for fixed \(j\) on the small circle.
The branch choice controls the constant term.
After division by \(L\) the summable majorant at \(b\) has ratio \((2-b)/d'<1\).
Hence \(|G(e^{-bm})|\le\delta e^{o(L)}\), retaining the factor needed for deletion.

### Deletion and the square root

The identity \(1-E=(1-D)/(1-z^h)\) and \(1-e^{-bmh}\ge b\delta\) give the first two estimates of (5).
In the expansion of \(E\), each original residual index contributes at most once to any particular \(b_jr^j\), with an extra weight at most one.
The proposed \(T\) tends to infinity, is \(o(L)\) and dominates \(\log^+ E(e^{-bm})\) in the required ratio.
The discarded tail at \(R\) tends to zero since \(m(J_0+1)>T\) and \(1/2-b>0\).
The same holds at \(r<R\).
The original tail at \(R\) absorbs the factor \(1/(1-R)\), and \(kJ_0<n\) eventually for every fixed positive integer \(k\).
Thus the formal coefficient comparison through degree \(kJ_0\) uses the exact Taylor prefix, independently of the uniform error in (6).

Every zero removed from \(Y\) satisfies \(|\omega|>r^2/R=e^{-3m/2}>e^{-2m}\).
The normalized product \(I\) has constant term one and boundary modulus at least one.
After canceling the interior zeros with multiplicity, \(Y/I\) is continuous on the closed disk and has a holomorphic square root in the open disk.
Parseval on inner circles and monotone convergence of the squared coefficient sums give (8) even with boundary zeros, since the radial means of \(|Y/I|\) converge to its boundary mean.

In the logarithm of each factor, \(\omega^{-j}\) and \(\bar\omega^j\) have the same phase.
At \(\rho=e^{-3m}\) their difference contributes at most \(e^{-mj}(1-e^{-4mj})/j\le4me^{-mj}\).
Summation in absolute value and in squares gives \(O(K)\) and \(O(K\sqrt m)\) for the respective norms.
Exponentiation costs at most \(e^{O(K)}\), which gives (9).
The branch at zero identifies the formal square root with \(U\sqrt I\) near zero.
At radius \(\rho\), Cauchy–Schwarz bounds each coefficient of the difference by \(\|U(\rho z)\|_2\|\sqrt{I(\rho z)}-1\|_2\le\sqrt m\,e^{o(L)}\) using (8), (9) and \(\|W\|_2\le W(1)\).
Returning to the original coefficients costs at most \(e^{3kT}\).
Pairing with \(W^k\) then costs only \(W(1)^k\), so the total error is at most \(e^{-L/2+o(L)}\) for each fixed \(k\).
The formal nonconstant coefficients are real and nonpositive through degree \(n\), and each power contributes with the same sign.
This proves the paired inequality by Cauchy–Schwarz, using absolute values for the analytic coefficients.
Integrality gives \(\|W\|_2^2\ge1-o(1)\), and convexity on probability arclength gives \(\|W^k\|_2\ge\|W\|_2^k\), justifying division in (7).

### Collision and order of limits

At \(k=1\) the linear left side of (7) dominates the square root on the right for large norm.
Taking the limsup first at each fixed \(k\) therefore gives one constant \(C\) in \(C/c_k\).
The coefficient ratio implies \(c_k^{1/k}\to1\), so \(\|W\|_2\to1\).
For \(b_j\ge2\) the bound \(b_j^2\le2(b_j^2-b_j)\) makes even the total mass of such \(v_j\) tend to zero.
If \(b_j=1\), then \(j\ge h\) and (5) gives \(v_j\le\min(r^h,\delta+o(m^2))\).
Hence \(\max v_j\le1/2+o(1)\).
The diagonal terms and the two orders of each distinct pair contribute at least \(\sum v_j^2+4\sum_{i<j}v_iv_j\), giving the asserted \(3/2-o(1)\).
Consequently \((3/2)^{k/2}\le\limsup\|W^{2k}\|_2\le C/c_{2k}\) for each fixed \(k\), impossible as \(k\to\infty\).
No estimate uniform in a growing \(k\) is needed.

### Applications and source scope

Taking \(p=\lceil B\rceil\) gives a geometric moment bound \(O_{a,B}(m^{-p-1})\) for the series or polynomial, and division by \(1-z\) costs \(O_a(m^{-1})\).
Thus a fixed enlarged \(A\) works, and an infinite list or zero padding permits arbitrarily long prefixes.
The greedy iteration gives \(0\le x_j<1\) for \(j\ge1\) and telescopes to the claimed remainder, including a terminating expansion.
Only the digit convention is taken from the earlier greedy result.
The localized disk result assumes gaps at least \(n-1\) after its trinomial, while this count uses no spacing and implies no identification of conjugates.

For the reciprocal polynomial the exterior root \(1/r\) is a unit greater than one, hence irrational and of degree \(2\le d\le N\).
Its monic minimal polynomial divides \(F\) and has total logarithmic measure \(d\,h(1/r)=m\).
Voutier's Corollary 2 gives \(\log(3N)>(2/m)^{1/3}\), which suffices for \(mn/L\to\infty\) at the stated half degree.
The partial sums give exactly the prefix of \(F/(1-z)\), and \(r<R_0<1\).
Even if the unique disk root were initially counted only as a distinct root, the tail estimate on a circle of radius \(e^{-bm}\) with \(a<b<1\) gives an \(o(1)\) derivative error at \(r\) by Cauchy's estimate.
Since \(D'(r)\ge D(r)/r\), the root would be simple eventually.

I checked the recurrence and circle inputs against [the adopted decision](../../claims/Yin_C_G0980_v5.md#decision-right) and [its independent review](Yin_R_G2686_v1.md#finding).
The mathematical text agrees with the reviewed input before the decision was appended.
For \(N=2n+1\) in that recurrence, \(F\) has degree \(2n+2\), its prefix sums through \(n\) are \(d_j\), and the center is \(-2d_n-1\).
Differences, the center and reversal preserve a polynomial bound with an enlarged constant.
Under the circle condition the trace signs give \(n-1\) interior gaps, one more root before \(2\) and one above \(2\), exhausting the degree and giving exactly one positive simple disk root.
The derivative identity gives the reciprocal sum with \(k=1\) and positive second delay, since \(A/P\) has positive real part away from the simple boundary roots and \(A\) is nonzero there as well.
For bounded digits and increasing delay, the left side of the recurrence's (4) tends to zero at \(q=CN\) for each fixed \(C>0\).
Thus its solution satisfies \(q/N\to\infty\) and the upper bound \(\operatorname{arcosh}(1+N/q)\) tends to zero.
The geometric estimate also covers the empty list.
The earlier two mass estimates explain the comparison in the introduction and supply no premise for the zero count.

I used the recorded source inspections for Voutier's author edition, Section 1, pages 1 and 4, the logarithmic measure convention and the centered Jensen formula in the reciprocal sum bound.
I found the evidence adequate at statement scope and did not re-audit the original source proofs or the unrelated conclusions of the comparison papers and project claims.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Zero count](../../claims/Yin_C_G0980_v6.md#statement) | All hypotheses, multiplicities, uniform liminf for fixed \(a,A\) and allowed coefficient growth. |
| [Finding](#finding) | [Propagation](../../claims/Yin_C_G0980_v6.md#real) | Tail, exclusion, normalization, disk factors, Fourier bounds and the retained factor \(\delta\). |
| [Finding](#finding) | [Deletion](../../claims/Yin_C_G0980_v6.md#deletion) | Integrality, (5), choice of cutoff, both tails and formal and uniform parts of (6). |
| [Finding](#finding) | [Square root](../../claims/Yin_C_G0980_v6.md#square) | All of (7)–(9), boundary zeros, branch, convolution, pairing and division for each fixed \(k\). |
| [Finding](#finding) | [Collisions](../../claims/Yin_C_G0980_v6.md#collision) | Order of limits, uniform weight cap, ordered pairs and the final contradiction. |
| [Finding](#finding) | [Applications](../../claims/Yin_C_G0980_v6.md#applications) | Series, greedy digits, reciprocal polynomials, growth and sign restrictions, circle obstruction and delayed lists. |
| [Finding](#finding) | [Logarithmic scale](../../claims/Yin_C_G0980_v5.md#upper) | Rescaling and range of the earlier mass test for comparison only. |
| [Finding](#finding) | [Bounded scales](../../claims/Yin_C_G0980_v5.md#lower) | Logarithmic coefficient test on fixed bounded scales for comparison only. |
| [Finding](#finding) | [Fourier estimate](../../claims/Yin_C_G0917_v36.md#reflection) | Positive frequencies of a real part bounded above on a circle. |
| [Finding](#finding) | [Greedy convention](../../claims/Yin_C_G0917_v164.md#statement) | Initial value, digits and iteration only. |
| [Finding](#finding) | [Localized disk](../../claims/Yin_C_G0917_v162.md#statement) | Spacing hypothesis and localization for comparison only. |
| [Finding](#finding) | [Height](../literature/Vou96/Yin_U001.md#height) | Corollary 2 for the exterior unit, degree factor and strict bound. |
| [Finding](#finding) | [Recurrence](../../claims/Yin_C_G0980_v5.md#recurrence) | Signed lists, formula (2), coefficients and delayed bounded limit from (3)–(4). |
| [Finding](#finding) | [Circle condition](../../claims/Yin_C_G0980_v5.md#circle) | Stability, measure bound, trace signs and the unique positive disk root in (5)–(6). |
| [Finding](#finding) | [Reciprocal sum](../../claims/Yin_C_G0980_v1.md#construction) | Stable input with positive delays and degree-independent upper bound used in the recurrence. |
| [Finding](#finding) | [Measure](../literature/Den09/Yin_U001.md#mahler-measure) | Total logarithmic measure and the one-variable root formula. |
| [Finding](#finding) | [Jensen](../literature/Hay59/Yin_U001.md#hay59-u001) | Centered means for the zero-free factors in the reciprocal sum bound. |
