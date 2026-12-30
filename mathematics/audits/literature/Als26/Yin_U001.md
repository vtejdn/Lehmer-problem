---
author: Yin
---

<a id="als26-u001"></a>
# The analytic and integer difference estimates used by the shorter inverse theorem

I read the [24 December 2026 version](readme.md#edition) for Sheng Yin on 30 December 2026 UTC.
The purpose was to check the four inputs to [§1 of Als26b](../Als26b/Yin_U001.md#auxiliary).
In particular its last input must allow arbitrary integer values and bounds on the point probabilities of independent shifts.
I used the natural-language paper, including rendered formulas on pp. 7 and 12.
The older inverse theorem in [§3.3, p. 28](../../../literature/pdf/Als26.pdf#page=28) concerns indicators.

<a id="conventions"></a>
## Fourier conventions and progression sums

Use [pp. 4–5](../../../literature/pdf/Als26.pdf#page=4), [Definition 2.1](../../../literature/pdf/Als26.pdf#page=5) and [Definition 2.15](../../../literature/pdf/Als26.pdf#page=10).
Write \(\mathbb T=\mathbb R/\mathbb Z\) with probability Lebesgue measure and \(e(x)=\exp(2\pi i x)\).
For \(f\in L^2(\mathbb T)\) and \(a\in\ell^1(\mathbb Z)\) the source takes
\[
           \widehat f(n)=\int f(x)e(-nx)\,dx,\qquad
           \widehat a(x)=\sum_n a(n)e(-nx).
\]
For \(s>0\), \(H_f(s)=s\int\log(1+|f|^2/s^2)\).
The initial interval \(I(m)\) is all integers at most \(m\), and \(\delta_h a(n)=a(n)-a(n-h)\).
A progression sum is \(\sum_{j=1}^k\epsilon_j1_{P_j}\) on \(\mathbb Z\) for any finite list of finite arithmetic progressions with positive integer steps and \(\epsilon_j=\pm1\).
The terms may repeat, a singleton may have any positive step and the empty list gives zero.

<a id="outer"></a>
## The one-sided estimate

I checked [Proposition 2.3 on p. 6](../../../literature/pdf/Als26.pdf#page=6) and [Definition 2.6 and Propositions 2.7–2.8 on p. 7](../../../literature/pdf/Als26.pdf#page=7).
Integration in \(ds/s\) of \(H_f(s)\) gives \(\pi\|f\|_1\) by nonnegative integration, scaling by \(|f|\) and integration by parts.
The outer function has no negative frequencies, squared modulus \((1+|f|^2/s^2)^{-1}\) and constant \(c_s=\exp(-H_f(s)/(2s))\).
The source uses the usual almost everywhere boundary theorem for bounded holomorphic functions.
For this application one can also take trigonometric polynomial approximations to \(f\) in \(L^2\).
For a polynomial the logarithm in Definition 2.6 is smooth with absolutely summable Fourier series by twice integrating by parts.
The defining exponential therefore has the stated modulus, constant coefficient and frequency restriction by expansion.
The estimates used in Proposition 2.8 pass to general \(f\) by applying the polynomial conclusion with the squared coefficient error allowed to increase by a quantity tending to zero.
Here Parseval controls the initial half-line, and both the \(L^1\) norm and each \(H_f(s)\) are continuous in \(L^2\), the logarithmic integrand after multiplication by \(s\) being Lipschitz with constant one.

Specifically, for integer \(b\) on \(\mathbb Z\) and \(\|(\widehat f-b)1_{I(m)}\|_2^2\le\alpha\), the required conclusion is
\[
        \|b1_{I(m)}\|_2^2\le64(1+\alpha)\exp(64\pi\|f\|_1).
\]
The support of this restricted integer sequence is finite.
For a trigonometric polynomial, test \(64(1+\alpha)\le s\le\|b1_{I(m)}\|_2^2\) and suppose \(H_f(s)<1/64\).
Stop at the first partial squared norm of \(b\) reaching \(s\).
Before that index the corresponding norm of the coefficients of \(f\) is at most \(\sqrt s+\sqrt\alpha\).
The squared norm of the outer function minus its constant is at most \(1-c_s^2\le H_f(s)/s\).
Thus its positive frequencies in the convolution with \(\widehat f\) cost less than \(1/4\) pointwise through the stopping index.
On the nonzero integer entries \(c_s>1/2\) leaves a norm at least \(\sqrt s/4-\sqrt\alpha\ge\sqrt s/8\) in the product.
But the squared norm of the product is at most \(sH_f(s)\), a contradiction.
In particular when \(f\) has integer Fourier coefficients and \(m\) is at or above their support, \(H_f(s)\ge1/64\) throughout \(64\le s\le\|f\|_2^2\).
Integration over the indicated range gives the displayed norm bound.
The actual outer function in [Als26b](../Als26b/Yin_U001.md#auxiliary) is used only for a trigonometric polynomial.

<a id="intervals"></a>
## Bounds for the lengths and the number of differences

I checked [Propositions 2.16–2.18 on pp. 10–11](../../../literature/pdf/Als26.pdf#page=10).
A sum of \(k\) signed progressions with support of size \(n\) can be rewritten with \(O_k(1)\) terms of length \(O_k(n+1)\).
The selection starts from a least step \(q\) and maximizes a set of additional steps whose least common multiple with \(q\) is at most \(q\) times \((4k)\) to the number selected.
The resulting step \(Q\) has bounded ratio to \(q\).
Each omitted progression occupies at most \(\ell/(4k)+1\) of any \(\ell\) consecutive points of a class modulo \(Q\).
Thus each nonzero constant interval of the selected sum has length \(O_k(n+1)\) by counting the points that survive.
The number of such intervals is bounded by the number of classes met times the number of changes on a class.
The induction removes at least one original term and enlarges the permitted support bound by only a factor depending on \(k\).
The separate rounding in Proposition 2.17 uses inclusion and exclusion on supports of the terms.
Intersections have step the least common multiple, with a choice of that step allowed at a singleton.

I checked [Lemma 2.19 on pp. 11–12](../../../literature/pdf/Als26.pdf#page=11) for both sizes of support.
If \(|S|\ge ct\) and \(\|\delta_s v\|_2^2\le\Lambda t\) on \(S\) for a finitely supported integer sequence \(v\), a support of size \(m\gg_{c,\Lambda}t\) with sufficiently large constant forces \(S\) into an arithmetic progression of \(O_{c,\Lambda}(t)\) points.
Every multiple of its step with multiplier of absolute value at most \(t\) is a bounded signed sum from \(S\).
Indeed the support changes on at most \(\Lambda t\) points at each shift.
For \(b=\lfloor m/(4\Lambda t)\rfloor\) the overlaps on \(b(S-S)\) are at least \(m/2\), so there are at most \(2m\) such sums by counting ordered pairs.
After translating and dividing by the gcd, reduce modulo the diameter.
Each residue represented by \(j\) differences has at least \(b-j+1\) lifts among the \(b\)-fold sums by adding the diameter.
For odd \(j>128\Lambda/c\) and \(m>8j\Lambda t\) the resulting bound is below \(32\Lambda t\).
If some residue required more than \(j\) differences, translating the reduced set by even partial sums of a shortest representation up to length \(j-1\) would give disjoint copies within the \(j\)-fold sums, exceeding this bound.
The diameter is therefore \(O(t)\) and at least \(ct/2\), sufficient to lift the short signed representations.
For \(m\le\alpha t\) a bounded sum of shifts gives more than \(2m\) distinct shifts.
The sum of absolute autocorrelations is at most \(m\|v\|_2^2\), so one difference has squared norm at least \(\|v\|_2^2\).
The triangle inequality then gives \(\|v\|_2^2\ll_{\alpha,c,\Lambda}t\).
The case of empty support is immediate.

<a id="random"></a>
## Independent random translations

In [Lemma 2.20 on p. 12](../../../literature/pdf/Als26.pdf#page=12) the deterministic hypothesis is a bound \(\Lambda t\) on the squared two-norm of all iterated differences at the steps \(p_j q_j\), \(0\le p_j\le ct\), for a fixed number of positive integers \(q_j\).
I checked the induction, in particular the two rounding errors.
At the least step \(q\), decomposing the differences by induction and averaging the translates gives a smoothed sequence, a bounded sum of averaged progression terms and an error of squared norm \(O(t)\).
The change of the smoothed sequence over \(j\) steps is \(O((j+\sqrt{jt})/\lfloor ct\rfloor)\) by telescoping the average and Cauchy–Schwarz on the last error.
Grouping the other terms by their steps \(d\) bounds the sum of the one-norms of their \(d\)-differences, since each progression has only two ends.
For these groups I read the mesh in the rounding argument as \(1/(64(1+\#\text{groups}))\).
A common uniform translation of this mesh bounds the expected number of changes, keeping the total uniform error below \(1/64\).
The selected steps divide a common \(Q=O(q)\), and omitted terms cover at most an eighth of a long block in one residue class modulo \(Q\), plus the bounded number of terms.
Off the \(O(t)\) exceptional error sites of threshold \(1/32\) the resulting pointwise error is at most \(3/64\).
Only boundedly many blocks of sufficiently small fixed length proportional to \(t\) can be half exceptional or contain a change of the selected sum.
In each remaining block there is a good point with zero omitted contribution.
Variation at most \(1/32\) across two neighboring such blocks forces the same nearest integer.
Extension from the left over the exceptional blocks costs a bounded pointwise change there by (2.4).
Consequently the integer part and the rounded omitted part have bounded progression complexity and the final squared error is \(O(t)\).
The constants depend only on the number of differences, \(c,\Lambda\).

For [Lemma 2.21 on p. 13](../../../literature/pdf/Als26.pdf#page=13), let \(a\) be a finitely supported integer sequence and \(h_1,\ldots,h_n\) independent integer shifts with each point probability at most \(L/t\).
If the squared two-norm of \(\delta_{h_1}\cdots\delta_{h_n}a\) is at most \(\Lambda t\) with probability at least \(r>0\), the conclusion for all sufficiently large \(t\) is a progression sum \(P\) of boundedly many terms with \(\|a-P\|_2^2=O(t)\).
Here \(n,L,\Lambda,r\) are fixed.
The stronger induction also keeps all the deterministic shifts of Lemma 2.20.
For a positive fraction of the choices of the other random shifts, the successful first shifts have mass at least \(r/2\), hence cardinality at least \(rt/(2L)\).
In the small support case Lemma 2.19(ii) removes the first shift simultaneously for every deterministic choice.
In the other case one large support supplies the progression in Lemma 2.19(i), and the signed representations work on every deterministic choice.
Condition on this case and use two independent draws of the other shifts.
The expected first-shift mass of their intersection is at least \(r^2/4\) by Cauchy–Schwarz.
Fixing one draw leaves a positive fraction with intersection of size \(\gg t\).
The two progressions have intersection of step their least common multiple, so both ratios of that multiple to the two steps are bounded.
A single step therefore works for a positive fraction of the draws.
This adds one deterministic family and removes one random shift, reaching Lemma 2.20.

I accept the four inputs at the scopes above for the [integer inverse theorem](../Als26b/Yin_U001.md#inverse).
I did not review the original long reduction in §§3.1–3.2, the proof of the strong comparison in §4, or proof assistant code.
