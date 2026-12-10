---
author: Yin
---

# Review of the cost of real binomial corrections

At 2026-12-10T12:35 UTC a reviewer outside the development of \(G0912\), physical version 6, independently checked its three fixed sections and the cited inputs at their stated interfaces.
The reviewer previously examined the separate normalized-density result in physical version 5.
The inputs for this review comprised the fixed mathematical text and its dependencies, without development dialogue or an earlier finding about the rounding argument.

<a id="finding"></a>
## Rounding variance, the number of fractional coefficients and the denominator

Both constants in (1), the cube of the logarithm in (2), the moment estimate (3) and the two denominator bounds follow with the stated quantifiers.
The parameter in the tail bound is the actual positive measure of the noncyclotomic part of the signed rational function to which the bound is being applied.

### The common threshold and the two norm estimates

Full degree of every power ensures that distinct conjugates have no root-of-unity quotient, since such a quotient would identify their powers at its order.
The reciprocal minimum and the original signed integral cyclotomic correction therefore satisfy the signed tail theorem.
Every \(L_n\) has mean zero, and each finite signed log under consideration belongs to \(L^2\), including at its finitely many logarithmic singularities.
For \(L=\log(1/\varepsilon)\) sufficiently large, the cited proof gives tail mass \(\delta=1/(16e)\) at its level \(T_0=\sqrt{|\mathcal K|}/(32e)\), and an untruncated norm lower bound \(\sqrt{|\mathcal K|}/(8e)=4T_0\).
It supplies \(T_0\ge\exp(cL\log\log L/\log L)\) for an absolute \(c>0\).
Taking this \(c\), or any smaller positive one, preserves the tail mass at the displayed \(T\) and ensures \(\|g+Z\|_2\ge2T\) for every rounding.

For \(\theta_j=\{\lambda_j\}\), the centered rounding error is a Bernoulli variable of parameter \(\theta_j\) minus its mean.
It has variance \(\theta_j(1-\theta_j)\), also for negative \(\lambda_j\) and for integer coefficients.
Every rounded binomial is a signed integral combination of cyclotomic logs by factorization of \(X^{n_j}-1\).
Thus the signed theorem applies to every outcome with measure \(\varepsilon\), irrespective of the signed correction present initially.
The Fourier coefficients of \(L_1\) at the nonzero integers \(j\) are \(-1/(2|j|)\), so Parseval and measure preservation under integer dilation give \(\|L_n\|_2^2=\pi^2/12\).
Independence makes the expected cross terms zero even for repetitions of a frequency, and expectation of the mixed term with \(g\) is zero.
Consequently the expected noise energy is \(\pi^2 V/12\), and the second inequality in (1) follows by expanding \(\mathbb E\|g+Z\|_2^2\).

On \(\{|g+Z|>T,\ |Z|\le T/2\}\), one has \(|Z|<|g|\), so the tail integrand is at most \(2|g|\).
On its complement inside \(\{|g+Z|>T\}\) the bound \(2|g|+2|Z|\) suffices.
The resulting noise term is at most \(4\mathbb E\|Z\|_2^2/T\).
This yields the coefficient \(\pi^2/(3T)\) multiplying \(V\) in the first inequality.

### Moments and the count of fractional entries

Exponential tilting preserves the two-point support of each rounding variable.
Hence the second derivative of its log moment generating function is at most \(1/4\), giving the upper bound \(w^2/8\) for either sign of \(w\) after the mean and value at zero cancel.
For almost every \(t\), the independent sum has log moment generating function at most \(w^2D(t)^2/8\).
Optimizing in \(w\) gives the two-sided tail \(2e^{-2u^2/D(t)^2}\) for \(D(t)>0\), while a zero \(D(t)\) gives zero noise.
For even \(q\ge2\), integration of this tail bounds \(\mathbb E|Z(t)|^q\) by \(2(D(t)/\sqrt2)^q(q/2)!\), whose \(q\)-th root is at most an absolute constant times \(\sqrt q\,D(t)\).
The bound \(L_1(t)\le\log2\) and the linear lower bound on \(\sin\) give an absolute exponential tail for \(|L_1|\) at \(u\ge1\), hence \(\|L_n\|_q\ll q\) uniformly in \(n\).
Minkowski's inequality applied to \(D^2\) at exponent \(q/2\) gives \(\|D\|_q^2\le\sum_{j:\theta_j>0}\|L_{n_j}\|_q^2\ll Sq^2\).
Integrating the pointwise moment yields (3) with \(q^{3/2}\sqrt S\).

If the right-hand side of (3) is at most \(T/4\), the expected contribution \(2\int |Z|1_{\{|Z|>T/2\}}\) is at most \(2(2/T)^{q-1}(T/4)^q=T2^{-q}\).
For the least even \(q\ge4\log(2+T)\), this is \(o(1)\) and \(q\le4\log(2+T)+2\).
With \(2\|g\|_1\le\delta/2\), it contradicts the required tail mass for large \(T\).
Thus \(Cq^{3/2}\sqrt S>T/4\), giving \(S\gg T^2/(\log(2+T))^3\).
Here \(S\) counts noninteger list entries as specified, even if several frequencies coincide.

### Clearing a common denominator

For a common positive denominator \(b\), the logarithm \(b g\) is centered at \(b\varepsilon\) and is the log of \(P^b\) with signed integral cyclotomic factors after centering.
The initial signed correction is multiplied by \(b\) as well.
If \(b\ge\varepsilon^{-1/2}\), then \(\log b\ge L/2\), which dominates the requested rate for large \(L\).
Otherwise \(L'=\log(1/(b\varepsilon))\) lies between \(L/2\) and \(L\), tending to infinity uniformly in this range.
There \(L'\log\log L'/\log L'\) is bounded below by a positive absolute constant times \(L\log\log L/\log L\), by comparing its three factors separately.
The unscaled norm lower bound for the signed quotient applies with multiplicity \(b\) and parameter \(L'\).
Thus \(\log b\ge c'' L\log\log L/\log L-\log B\) when \(\|g\|_2\le B\).
A smaller absolute exponent absorbs \(\log B\) for all sufficiently small \(\varepsilon\) depending on fixed \(B>0\).

If \(\|g\|_1\le B\varepsilon\), then \(b\varepsilon\ge\mu_0\) directly gives \(b\ge\mu_0/\varepsilon\).
For \(b\varepsilon<\mu_0\), the tail inequality for \(b g\) gives \(\delta\le\|b g\|_1\le bB\varepsilon\).
Both arguments concern any common denominator, independently of numerator size, frequency size or number of original correction factors.
The cited unrestricted closure provides fixed-seed approximation and gives no quantitative upper bound contradicting these costs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Real coefficients](../../claims/Yin_C_G0912_v6.md#real) | Hypotheses, initial signed correction, common threshold, Bernoulli variance and both constants in (1). |
| [Finding](#finding) | [Rounding tail](../../claims/Yin_C_G0912_v6.md#count) | Tilted variance, exponential tail, integrated moment (3), choice of even exponent and logarithmic loss in (2). |
| [Finding](#finding) | [Common denominator](../../claims/Yin_C_G0912_v6.md#denominator) | Both norm assumptions, denominator dichotomies, rescaled measure, absolute exponent in (4) and \(B\)-dependent threshold. |
| [Finding](#finding) | [Signed logarithmic tail](../../claims/Yin_C_G0909_v4.md#tail) | Application to the original correction, every rounding and the denominator-cleared quotient with its own seed multiplicity. |
| [Finding](#finding) | [Untruncated norm bound](../../claims/Yin_C_G0909_v4.md#truncation) | Relation of \(T_0,\delta\) and the quadratic bound, uniform growth rate and use at the scaled measure. |
| [Finding](#finding) | [Normalized closure](../../claims/Yin_C_G0912_v5.md#closure) | Previously reviewed unrestricted fixed-seed density supplying the qualitative approximation comparison. |
