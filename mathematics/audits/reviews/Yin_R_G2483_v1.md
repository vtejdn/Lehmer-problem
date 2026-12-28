---
author: Yin
---

# Independent review of the loss in a reciprocal sum

<a id="finding"></a>
## Majorant, sharpness and arithmetic consequences

At 2026-12-28T10:25 UTC I found the [majorant and its consequences](../../claims/Yin_C_G0961_v4.md#statement) valid at their stated quantifiers.
I reviewed the whole mathematical argument as an isolated Codex reviewer for Yin, with no role in its development.
The supplied revision had SHA-256 `A2B9EF394C7B87A70EC8998654D416B9ACC2F7432955B1FE4DBDDC161EE66056`.
I formed and reported my initial findings from this text and its mathematical inputs before consulting prior assessments or reviews.
I checked the signed count and the sharpness example directly, then checked the existing evidence for the meromorphic theorem and the source comparisons.
This review covers an intermediate result and leaves the unrestricted measure gap open.

### Multiplicities and signs

The monic circle factor has a conjugation-invariant root multiset stable under inversion, so its reversal differs by its constant term of modulus one.
Division preserves the delay, the quotient and both logarithmic measures.
The reduced \(D\) is monic of degree \(N=n+\deg Q\) with constant term \(\epsilon\), even if \(Q(0)=0\).
In particular \(W\) has a zero at zero and cannot be constant.
Its winding is \(N-2k\) because common interior zeros contribute equally to both counts.
Near a circle zero of \(D\), the order of the real argument increment is the multiplicity \(m_\xi\) since the denominator is nonzero there.
The leading derivative gives one crossing of sign \(s_\xi\) for odd order and either none or two of opposite signs for even order at a nearby regular value.
Compactness excludes further preimages outside these neighborhoods.
Subtracting this signed sum from \(N-2r\) gives \(2(k-r)\), so including all \(r\) disk roots with multiplicity gives exactly \(k\) nodes.

All interior poles except possibly zero cancel, even when some nodes had already cancelled in \(Q/D\).
Nonnegativity forces every circle zero of \(H\) to have even order and positive leading coefficient in the angle.
The only way to leave a circle pole is \(s_\xi=1\) and order \(m_\xi-1\) for \(H\).
Then \(1+W\sim-ic_\xi x^{m_\xi}\) and \(1-z/\xi\sim-ix\), giving the principal part \(-u/(c_\xi(1-z/\xi))\) with \(u/c_\xi>0\).
This includes a simple positive crossing with \(H(\xi)>0\).

### The two logarithmic means

The least possible exponent in \(z^nH\) is \(1-t\).
Terms of \(Q/D\) starting at degree \(t\) therefore miss both the negative and constant projections.
Parseval applied to the truncated product bounds their combined squared norm by \(B_t^2\) since \(|H|\le1\).
On the circle \(U^\dagger=\overline U\), so the correction preserves the real part and leaves the constant coefficient unchanged.
Subtracting the positive kernels from \(a-V\) removes all boundary poles exactly and leaves real part at least \(a-1/2\) on the boundary.
The minimum principle and positivity of the kernels give the same bound inside.
The rational root formula now gives the mean \(\log|a-V(0)|\), since neither zeros nor poles occur in the open disk and boundary factors have integrable logarithms.

On the circle the difference \(|a-V|^2-|V|^2=a(a-H)\) is nonnegative.
For \(t=0,1\) the negative part vanishes, and \(V(0)=0\) for \(t=0\).
For arbitrary \(t\) the correction costs at most \(2|U|\) pointwise.
With \(a=1+B_t\) the extra factor has mean at most \(1+(1+2B_t)/(1/2+B_t)=3\), and \(|a-V(0)|\le1+2B_t\).
Concavity gives the claimed constant since \(3(1+2B_t)\le10(1+B_t)\).
Dividing by \(H\) costs \(J(H)\) for the logarithm and at most that for its positive part.

### Uniformity and the endpoint

For \(0<k<L\) the chosen \(p\) satisfies \(p\ge L/k\) and \(k(p-1)<L\).
The paired geometric sums at the node give the denominator exactly, which is at least \(p^2\) by Cauchy–Schwarz.
Each nonconstant factor is therefore nonnegative on the circle, with at least double vanishing at a circle node.
Repeated factors preserve the required orders.
On \(|x|\le\pi/p\) the chord estimate gives a lower bound \((p^2-1)x^2/(3\pi^2)\) for the complement, so the change of variable \(y=px\) bounds the logarithmic cost by an absolute constant divided by \(p\).
Outside this arc the squared normalized sum is at most \(1/2\) and its full mean is \(1/p\).
Adding costs gives \(O(k^2/L)\) uniformly in the radii and angles, with zero cost for \(k=0\).
At \(p=2\) the worst complement is \(|1-e^{ix}|^2/4\), giving cost \(\log4\) per node.
At \(k=n\) one may use \(t=1\) since \(B_1=|Q(0)|\).

For \(n=k+1\) the displayed coefficients in the rational example are precisely the upper half of the binomial expansion giving \(z^nq-q^*=(z-1)^{2k+1}\).
The alternating partial sum gives \(q(1)=(-1)^k\binom{2k}{k}\ne0\), so no circle root cancels.
Writing \(K\) for the exterior count of \(q\), the single crossing has sign \(+1\) because its signed sum \(2k+1-2K\) is positive for \(K\le k=\deg q\).
Thus \(K=k\) and the loss equals the logarithm of \(|q(0)|=\binom{2k+1}{k}\).
This largest entry is at least \(2^{2k+1}/(2k+2)\), establishing sharpness of the linear coefficient.
The introductory reference to unbounded coefficients applies to fixed output.
For \(n>k\) the elementary symmetric sums give \(|[z^j]Q|\le\binom{d}{j}4^k e^{m(D)}\) with \(k\le d=\deg Q<\deg D\).
At \(n=k\), \(Q=z^k+A\) with \(A>1\) and the minus sign gives the fixed output \(z^{2k}-1\) and loss \(\log A\).
With freely varying output there is no general coefficient bound even for \(n>k\).

### The arithmetic hypothesis

Write \(C\) for an upper bound in (3).
The original quotient multiplied by \(b\) has integral Taylor coefficients because the original denominator has constant term \(\pm1\).
The visible pole makes the reduced disk pole sum positive, and the original reciprocal denominator bounds it by \(m(D_{\rm in})\).
The radial logarithms converge in \(L^1\) factor by factor, since off-circle factors are bounded away from zero near the circle and the squared distance at a circle root dominates half the squared boundary distance for \(r\ge1/2\).
The positive part preserves this convergence.
The resulting boundary mean is at most \(C+\log10\).
When \(m(D_{\rm in})\le1\), one can therefore use \(C+\log10+2\) in the meromorphic estimate on sufficiently large radii for each quotient.
The choice of radii need not be uniform.
I checked the theorem's hypotheses and used its [independent review](Yin_R_G1477_v1.md#finding) for the underlying proof, including the uniformity in the pole count.
The current proof credits the denominator normalization identified there.

A bounded subsequence of \(k^2/L\) with \(k<L\) would give bounded costs by (2), contradicting shrinking measure when \(b,B_t\) are bounded.
Indices with \(k\ge L\) have \(k^2/L\ge L\), which suffices under the alternative \(L\to\infty\).
Both integral half-degree seeds give \((z+1)P\) by coefficient comparison and have constant term of modulus one.
Reciprocity and positive measure give a disk root of \(P\), and irreducibility with \(n+1<2n\) excludes cancellation by either seed.
Bounded degree and bounded measure would leave finitely many integral inputs by the elementary symmetric coefficient bounds.
Thus \(n\to\infty\) and the conclusion for each count follows with \(L=n+1\).

### Sources and limits

I verified the total logarithmic normalization in the Deninger source unit and the exterior mass comparison in the concentric circle estimate.
I checked [Yu, Theorem 1, page 1](../../literature/pdf/Yu26--zenodo-24700553.pdf#page=1) in the edition dated 30 November 2026.
It states the absolute error \(\pi^2k^2/(2(n-k))\) for monic integral seeds, either sign and \(n>k\).
Neither comparison is a premise of the majorant.
I found no missing source for the substantive inputs used here.
I did not re-audit Yu's proof, the foundational results behind the meromorphic theorem, other constructions in the cited claims or the development history.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Motivation](../../claims/Yin_C_G0961_v4.md#origin) | Comparisons, real seeds and the threshold for unbounded loss at fixed output. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0961_v4.md#statement) | Both signs, all real monic seeds, circle cancellation, full node count and both ranges of (1). |
| [Finding](#finding) | [Majorant](../../claims/Yin_C_G0961_v4.md#majorant) | Pole signs and orders, Laurent projections, disk positivity, logarithmic means and constants. |
| [Finding](#finding) | [Uniform costs](../../claims/Yin_C_G0961_v4.md#universal) | All \(k<L\), repeated nodes, (2), both delay endpoints and sharp linear coefficient. |
| [Finding](#finding) | [Arithmetic application](../../claims/Yin_C_G0961_v4.md#arithmetic) | Visibility, uniform lower bound under (3), both sequence alternatives and both half-degree seeds. |
| [Finding](#finding) | [Signed crossings](../../claims/Yin_C_G0961_v1.md#crossings) | Local oriented counts and multiplicities, checked anew for arbitrary disk count. |
| [Finding](#finding) | [Exact loss](../../claims/Yin_C_G0961_v3.md#pade) | Direct verification of the seed, crossing, exterior count and loss at \(n=k+1\). |
| [Finding](#finding) | [Concentric circles](../../claims/Yin_C_G0345_v3.md#statement) | Comparison with the truncated exterior logarithmic sum. |
| [Finding](#finding) | [Half-degree encoding](../../claims/Yin_C_G0345_v1.md#universal-half-degree-delay-encoding) | Equations (9)–(10), integrality, degrees, constant terms and the irreducible factor. |
| [Finding](#finding) | [Meromorphic gap](../../claims/Yin_C_G0147_v201.md#poles) | Application of (2)–(3) to the integral Taylor germ with a positive disk pole sum. |
| [Finding](#finding) | [Meromorphic proof review](Yin_R_G1477_v1.md#finding) | Existing coverage of the uniform gap and the normalization attribution. |
| [Finding](#finding) | [Mahler measure](../literature/Den09/Yin_U001.md#mahler-measure) | Probability measure, natural logarithm, root formula and boundary singularities. |
| [Finding](#finding) | [Yu edition](../literature/Yu26/readme.md#edition) | Page 1, Theorem 1, absolute error comparison only. |
