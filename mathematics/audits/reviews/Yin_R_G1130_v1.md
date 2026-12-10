---
author: Yin
---

# Review of truncated Frobenius resultant averages on power orbits

<a id="finding"></a>
## The critical lower moment and its conditional gap criterion

At 2026-12-10T08:54 UTC, an agent outside the proof development independently checked the seven sections of the [fixed power-orbit argument](../../claims/Yin_C_G0911_v3.md#critical-window) for Yin.
The reviewer received the fixed argument and review scope and consulted its cited mathematical inputs.
No development dialogue, supplementary explanation by its authors or earlier review conclusions on this argument were supplied or consulted.
The proof establishes (A1)–(A9) with the stated quantifiers.
In particular the equivalence in (A3) leaves open the uniform upper estimate on arbitrarily long windows.

**Counts and deletion.**
Preservation of degree gives the full list of powered conjugates, hence \(m(\alpha^a)=a m(\alpha)\).
The coefficient congruence for \(p\)-th powering gains one digit on inputs already congruent modulo \(p\).
Applied \(v_p(a)\) times after the initial congruence, it makes each factor in the reversed resultant divisible by \(p^{v_p(a)+1}\) in the algebraic integers.
The quotient of the product by \(p^{d(v_p(a)+1)}\) is a rational integer, and equality of a \(p\)-th power with a conjugate would contradict positive absolute height.
For \(t\ge1\), the integer inequality \(v_p(a)+1>\lambda_p\log_p t\) includes equality \(v_p(a)=\lfloor\lambda_p\log_p t\rfloor\) even at an integral threshold.
Thus the strict tail of \(W\) counts multiples of \(Q(t)\), and summing the weighted logarithms gives \(t/P_S<Q(t)\le t\).
The count of multiples in any \(N\) consecutive integers differs from \(N/Q(t)\) by at most one.
Removing \(j\) terms costs at most \(j/N\) in the tail, and below one the tail is exactly \((N-j)/N\).
Integrating up to \(H\le N/(j+1)\) gives (A2), whose value at \(H=N/(j+1)\) is \(\log H+1/N\), including \(j=N-1\).

**Gap and quantifiers.**
Below \(\log 2\), removing scalar content, monomial factors and zero-measure factors leaves a positive-measure unit factor of no larger measure.
The norm descent lowers the degree at each replacement and preserves positivity while weakly decreasing total measure.
Smyth's bound below \(\log\theta\) gives reciprocity at the endpoint.
The open-interval count gives \((v-u)/m-1\le N\).
For \(N>0\), (A1) and the upper estimate imply \(N\le e^K\), while for \(N=0\) the count already gives \(m\ge v-u\).
Conversely, a positive gap bounds \(N\), which bounds every capped term.
With at most \(j(N)\) deletions the lower bound in (A2) is at least \(\log H+1/N\) throughout the stated range, so either proposed upper estimate contradicts a sequence with \(N\to\infty\) and \(H(N)\to\infty\).
The untruncated all-starting-units hypothesis also bounds the individual term at exponent one because a unit already in the window has \(N\le\lceil v/u\rceil\).

**Optimal weights and moments.**
Integrating the two-sided counting discrepancy contributes at most \((N-1)/N\) in (A4).
In logarithmic time the integrand is the weighted geometric mean of the functions \(P_S^{\{\lambda_p y/\log p\}}\) with weights \(\log p/\log P_S\).
Each function has time mean \((P_S-1)/\log P_S\) and a bounded incomplete-period integral for fixed weights.
This bounds the upper logarithmic coefficient without any independence assumption on the periods.
Choosing \(\lambda_p=\log p/\log P_S\) makes the functions identical, attains that coefficient and gives (A6) for every interval position.
The geometric mean with weights \(\lambda_p\) of the quantities defining \(W\) bounds \(W(a)\) above by \(P_S a\).
For \(\max I\le CN\), integrating \(r t^{r-1}(P_S/t+1/N)\) to \(P_SCN\) gives the three upper orders in (A7).
The lower orders follow respectively from \(W>1\), the critical truncated estimate, and at least one term exceeding \(N/2\) for \(N\ge2\).
The window length bound permits \(C=2v/(v-u)\).
With equal weights the proxy is the \(s\)-th root of \(W\), and the upper tail bound permits deletion of any fixed positive proportion as stated.
These sharpness conclusions concern \(W\) alone.

**Transfer and indices.**
At each powered input, the reflected-sum transfer contributes \(d\log 2/J_p(d)\le(\log 2)/c_p\) before division by \(\lambda_p\).
Selecting a prime maximizing \(T_{p,J_p(d)}/\lambda_p\) gives \(X\le e^{C_0}Y\), and the same comparison survives the cap since \(e^{C_0}\ge1\).
In the \(2d\)-row Vandermonde matrix the two internal discriminants multiply to \(\lvert\operatorname{disc}P_a\rvert^2 I_p(\alpha^a)^2\) and the squared cross factor is \(\lvert D_p\rvert^2\).
Hadamard's bound followed by a \(2d\)-th root leaves \(2d/\lvert\operatorname{disc}P_a\rvert^{1/d}\), \(I_p(\alpha^a)^{-1/d}\) and the exponential in the stated inequality.
The chain of monogenic orders gives \(I_{ap}=I_a I_p(\alpha^a)\), so \(\delta(P_{ap})=\delta(P_a)/I_p(\alpha^a)^{2/d}\), verifying all three expressions in (A8).
Since \(C_{p,v}\ge1\), capping \(X\le C_{p,v}B_p\le C_{p,v}\delta(P_a)\) transfers the lower bound divided by \(C_{p,v}\) to either first moment.
On \(W>t\) one has \(B_p>t/C_{p,v}\), giving precisely the strict inequality for the index product and its claimed frequency.

**Salem family and source scope.**
The cited cofactor identity gives a Salem minimal polynomial multiplied by \(X^2-1\), and the four terms of \(H\) give \(\|X^nH-H^*\|_1\le8\).
Galois transitivity carries a collision of powered conjugates to one involving the unique conjugate of maximal modulus, which is impossible.
Factoring each \(z^{ap}-w^a\) over the \(a\)-th roots of unity introduces exactly \(a\) evaluations per \(z\) after multiplication over \(w\).
The product of the extra cofactor values is invariant under Galois and is an algebraic integer.
It cannot vanish since that would force a conjugate to be torsion.
The coefficient bound therefore gives \(8^{ad}M(\alpha)^{ap(d+2)}\) as an upper bound for the absolute resultant, yielding (A9).
Convergence of the positive starting measures to \(\log\varphi>0\) bounds \(a\) uniformly on each fixed window and hence bounds every fixed positive moment there, even as \(d\) grows.
The cited inputs support their uses, including the retained Smyth bound and the stated Salem construction.
This review used those established external theorems at statement and applicability level.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Critical moments](../../claims/Yin_C_G0911_v3.md#critical-window) | Exact hypotheses, weights, cap and statement of (A1). |
| [Finding](#finding) | [Strict tail](../../claims/Yin_C_G0911_v3.md#critical-tail) | Floor endpoints, interval counts, arbitrary deletions and (A2). |
| [Finding](#finding) | [Gap criterion](../../claims/Yin_C_G0911_v3.md#critical-gap) | Both directions, explicit constant, empty windows, growing caps and exponent-one quantifier. |
| [Finding](#finding) | [Sharpness](../../claims/Yin_C_G0911_v3.md#critical-sharpness) | Error in (A4), periodic integration, optimal coefficient and proxy moment threshold. |
| [Finding](#finding) | [Fourier test](../../claims/Yin_C_G0911_v3.md#critical-fourier) | Weighted maximum, bandwidth constant and cap comparison. |
| [Finding](#finding) | [Index test](../../claims/Yin_C_G0911_v3.md#critical-index) | Determinant normalization, paired indices, capped means and index tail. |
| [Finding](#finding) | [Salem orbits](../../claims/Yin_C_G0911_v3.md#critical-salem) | Resultant factorization, cofactor norm, (A9) and bounded window lengths. |
| [Finding](#finding) | [Digit bound](../../claims/Yin_C_G0911_v1.md#digits) | Full powered conjugates, integer divisibility and nonvanishing. |
| [Finding](#finding) | [Earlier pointwise test](../../claims/Yin_C_G0911_v1.md#window) | Applicability to exponent one under the all-unit untruncated hypothesis. |
| [Finding](#finding) | [Degree descent](../../claims/Yin_C_G0231_v1.md#all-positive-power-existence-descent) | Unit norm, measure and strict degree drop. |
| [Finding](#finding) | [Smyth bound](../literature/Smy08/Yin_U002.md#smy08-u002) | Statement-level use below the plastic constant. |
| [Finding](#finding) | [Reflected sums](../../claims/Yin_C_G0909_v1.md#transfer) | Pre-floor transfer with the degree normalization. |
| [Finding](#finding) | [Two-block determinant](../../claims/Yin_C_G0219_v1.md#finite-prime-discriminant-gap) | Hadamard bound before replacement of the mixed resultant. |
| [Finding](#finding) | [Powered order indices](../../claims/Yin_C_G0231_v1.md#powered-order-index) | Equality of ranks, discriminant ratio and tower identity. |
| [Finding](#finding) | [Salem sequence](../../claims/Yin_C_G0345_v132.md#statement) | Increasing degrees and convergence of the Salem numbers. |
| [Finding](#finding) | [Salem cofactors](../../claims/Yin_C_G0345_v132.md#cofactor) | Sparse numerator and exact factor \(X^2-1\) along the selected sequence. |
