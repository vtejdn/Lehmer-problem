---
author: Yin
---

<a id="als26b-u001"></a>
# Inverse Littlewood theorem for arbitrary integer coefficients

On 30 December 2026 UTC I read [arXiv:2612.39753v1](readme.md#edition) for Sheng Yin.
The [weighted question on translated exponents](../../../claims/Yin_C_G0979_v12.md#limits) asks about a supremum of dilated Fourier sums.
If its mean were at most a constant times the logarithm of the total weight, the same would hold for the undilated sum.
The useful inverse result must tolerate integer multiplicities.

<a id="search"></a>
## Identification

I checked the local references and source notes on the inverse Littlewood conjecture and searched for the recent strong and inverse results, Fourier norms and progressions.
The [first preprint](../Als26/readme.md#edition) led from its footnote 8 on [p. 22](../../../literature/pdf/Als26.pdf#page=22) and reference 2 on [p. 44](../../../literature/pdf/Als26.pdf#page=44) to this second paper.
I used the two versioned arXiv originals, including the rendered formulas on pp. 2–5 of the sequel.
I stopped the source search for the inverse statement here because Theorem 2.2 includes arbitrary finitely supported integer functions.
The exact norm comparison in §3 and the older result for indicators are not needed.

<a id="inverse"></a>
## Statement used from Theorem 2.2

In the [conventions of Als26](../Als26/Yin_U001.md#conventions), let \(a:\mathbb Z\to\mathbb Z\) have finite nonempty support and \(N=\sum_n|a(n)|^2\).
Use \(F(x)=\sum_n a(n)e(nx)\), so \(F=\overline{\widehat a}\) and \(\widehat F=a\).
The [proof on p. 2](../../../literature/pdf/Als26b.pdf#page=2) prints \(F=\overline{\widehat a}\), with a conjugation bar above the hat, and \(\widehat F=a\).
For these real coefficients the conjugate is the reflection of the series in the circle variable.
Hence \(|F|=|\widehat a|\), and multiplication of \(F\) by \(1-e(hx)\) effects exactly \(\delta_h\) on the coefficients.
I verified the overbar in an enlarged rendering after [R2846](../../reviews/Yin_R_G2846_v1.md#finding) identified its omission in my earlier transcription.
The convention used throughout the argument agrees with the printed one.
For fixed \(K>0,\ 0<\eta\le1\), if
\[
                        \int_{\mathbb T}|F|\le K\log N ,
\]
then there is a progression sum \(P\) of at most \(m(K,\eta)\) terms of length at most \(N\) each such that
\[
                         \sum_n|a(n)-P(n)|^2\le N^\eta .
\]
This is [Theorem 2.2 on p. 5](../../../literature/pdf/Als26b.pdf#page=5).
It allows overlapping progressions and terms of either sign.
The support of the error has cardinality at most the squared error since it is integral.

<a id="auxiliary"></a>
## The preliminary estimates and choice of scale

I checked the proof through the end of Theorem 2.2, including the following applications.
The [four preliminary lemmas on p. 2](../../../literature/pdf/Als26b.pdf#page=2) use [the outer function and the one-sided integer estimate](../Als26/Yin_U001.md#outer), [length reduction](../Als26/Yin_U001.md#intervals) and [the random difference lemma](../Als26/Yin_U001.md#random).
Dividing the outer function by its value at zero gives exactly the exponential normalization in Lemma 1.1.
Only a trigonometric polynomial needs that multiplier.
Lemma 1.2 uses the squared error on the whole initial half-line, with no restriction on the support of the comparison beyond it.

Theorem 2.1 gives a number \(\nu\ge2\) depending only on \(B\ge1\).
Its hypotheses are a scale \(t_0\ge\nu\), an approximant \(f\) with \(\|\widehat a-f\|_2^2\le t_0/\nu\) and
\(\int_{t_0/\nu}^{\nu t_0}H_f(s)\,ds/s\le B\log\nu\).
It gives at most \(\nu\) progressions of lengths at most \(N\) with squared error at most \(\nu t_0\).
For Theorem 2.2 use \(f=\widehat a\) and \(B=1+10\pi K/\eta\).
When \(N\ge\nu^{3/\eta}\), disjoint interiors of intervals of ratio \(\nu^2\) inside \([1,N^\eta]\) allow at least \(\eta\log N/(4\log\nu)\) such intervals.
The total integral over them is at most \(\pi K\log N\), giving one admissible scale with \(\nu t_0\le N^\eta\).
For smaller \(N\) the one-norm of the integer coefficients is at most \(N\), so singletons suffice.

In the proof of Theorem 2.1 take the counterexamples as \(\nu\to\infty\).
The comparison \(H_F(x)\le 2H_f(x)+2t_0/(\nu x)\) uses \(|F|=|\widehat a|\), the squared triangle inequality and \(\log(1+u)\le u\).
The extra term costs at most two on the scale interval.
Fix a sufficiently large integer \(l\) in terms of \(B\).
Inside \([t_0/\sqrt\nu,\sqrt\nu t_0]\) a subinterval \([l^{-3}t,l^3t]\) has integral \(O_B(\log l)\) by disjoint packing.
In particular \(t\to\infty,\ t\le\sqrt\nu t_0\).
Choose \(r\in[l^{-3}t,l^{-2}t]\) and \(s\in[l^2t,l^3t]\) with both \(H_F\) values bounded by a constant depending only on \(B\).

For [p. 3](../../../literature/pdf/Als26b.pdf#page=3), let \(u\) be the multiplier at \(s\) and \(Y=uF1_{\{|F|\ge r\}}\), \(y=\widehat Y\).
Then \(\|u-1\|_2^2\ll_B1/s\) from its constant one and squared norm at most \(\exp(H_F(s)/s)\).
The integral of \(\min(|F|,x)^2\) is at most \(2x H_F(x)\), and \(|Y|\le2\min(|F|,s)\).
These give \(\|Y\|_2^2\ll_B l^3t\) and \(L=\|Y\|_1\ll_B\log l\) by integrating the distribution function between \(r,s\).
For a bounded product of differences \(\Pi\) and \(w=\Pi a\), take the first index at which the partial squared norm of \(w\) exceeds \(t\), when it exists.
Before that index the sum of absolute values is at most \(t\) by integrality.
The convolution with the coefficients of \(u-1\) uses only those earlier terms on the initial half-line.
Its two-norm costs at most \(t\|u-1\|_2\), and the cutoff costs \(O_B(\sqrt r)\) times two to the number of differences.
This proves (2.1) with dependence on that number.
In its use below the number is bounded in terms of \(B\) alone.

<a id="classes"></a>
## Separation of the classes of frequencies

For \(E=\{n:|y(n)|\ge1/l\}\) Parseval gives \(|E|=O_{B,l}(t)\).
For a subset \(S\) of more than \(t/l^4\) elements, test against the sum of characters with coefficients \(\overline{y(n)}/|y(n)|\).
Hölder and expansion of the fourth power bound \(|S|/l\) above by
\[
           (L\|Y\|_2)^{1/2}\|1_S*1_S\|_2^{1/2}.
\]
Thus the squared convolution norm is at least a constant times \(t^3\) for fixed \(B,l\).
The source uses the Balog–Szemerédi–Gowers and Freiman theorems here to obtain a symmetric progression of bounded rank and size \(O_{B,l}(t)\) containing \(\gg_{B,l}t\) of these points.

For this use I checked the needed covering properties directly with [Tao08, revised preprint, Theorem 5.4(i) to (iv)](../Tao08/Yin_U001.md#energy).
Apply it to \(S,S\) with counting measure in \(\mathbb Z\), since the ratio of the energy to \(|S|^3\) is bounded below.
I also checked [Definition 3.8 on p. 7](../../../literature/pdf/Tao08--arxiv-v3.pdf#page=7) and [the alternatives on pp. 17–18](../../../literature/pdf/Tao08--arxiv-v3.pdf#page=17).
The symmetry in that definition by itself does not impose membership of zero.
Adjoin zero to \(H\) and to its bounded set \(X\) of covering translates.
The inclusion \(H+H\subset X+H\) persists, since the extra sums belong to the enlarged \(H\).
The translate \(x+H\) is contained in the symmetric set \(V=H+\{0,x,-x\}\) containing zero.
For \(H+H\subset X+H\) with \(|X|=O_{B,l}(1)\), \(nH\subset(n-1)X+H\).
Counting multiplicities in sums of \(X\) bounds \(|nV|/t\) by a polynomial in \(n\) with bounded constants and degree.
This supplies every needed property of the covering sets without a rank estimate.
The family used for the minimum count may simply consist of symmetric sets containing zero with these polynomial growth bounds and \(\gg_{B,l}t\) points of \(E\).
In a merger of two of them with \(|V_i+V_j|\ll_{B,l}t\), polynomial growth relative to this size follows by retaining their two approximate group descriptions.
Indeed the sum is a translate union of \(H_i+H_j\), which satisfies the same inclusion with \(X_i+X_j\), contains zero, and has size at most \(|V_i+V_j|\).
Here the translate set is the sum of the two bounded symmetric translate sets, still bounded and containing zero.
One may minimize over covers with these descriptions, allowing any fixed bounds along a subsequence.
This verifies the application with the earlier source inspection, without checking the full proofs of the general additive structure theorems.

Removing \(\gg_{B,l}t\) points at a time gives a bounded cover except for at most \(t/l^4\) points.
Choose the smallest possible number \(k\) along a subsequence with uniform bounds for fixed \(B,l\).
Polynomial growth supplies \(m_j=O_{B,l}(1)\) with \(|(m_j+1)V_j|\le4|m_jV_j|\) by iteration.
Put \(V_j'=(2m_j+1)V_j\).
If \(V_i'\) overlapped a translate of \(V_j'\) in \(\gg_{B,l}t\) points, taking that intersection as the middle set in [Ruzsa's triangle inequality](../Tao08/readme.md#triangle) gives \(|V_i+V_j|\ll_{B,l}t\).
Indeed the two differences with the intersection are contained in fixed sums of the corresponding sets, up to translation.
The merger would reduce \(k\), proving the uniform \(o(t)\) assertion (2.2).

On [pp. 3–4](../../../literature/pdf/Als26b.pdf#page=3), \(\chi_j\) is the convolution of the two indicated set indicators divided by \(|m_jV_j|\).
It is one on \(V_j\), between zero and one and supported in \(V_j'\).
The Fourier norm bound two follows by Cauchy–Schwarz and the choice of \(m_j\).
Thus the multiplier \(K_j\) has norm at most two on \(L^1,L^\infty\), and is a self-adjoint contraction on \(L^2\).
For \(Z_j=(K_jY)1_{\{|K_jY|>\gamma t\}}\) the squared cutoff error is at most \(2L\gamma t\).
Choose \(\gamma>0\) small in terms of \(B,l\), independent of \(t\), as permitted by the lower bound on \(|E\cap V_j|/t\).
One Fourier coefficient of \(Z_j\) on this intersection must have modulus at least \(1/(2l)\).
If \(k=0\) no such selections are needed.

For the phase \(\varphi_j\) of \(Z_j\), zero where \(Z_j=0\), put \(\psi_j=K_j\varphi_j\).
Then \(\|\psi_j\|_\infty\le2,\ \|\psi_j\|_2^2\le2L/(\gamma t)\), and \(\langle Y,\psi_j\rangle=\|Z_j\|_1\) since the phase is supported on the cutoff.
Each convolution for the product of two different \(\psi_j\) uses \(o(t)\) terms by (2.2), so Cauchy–Schwarz and Parseval give squared product norm \(o(1/t)\).
The pointwise sum of their absolute values is at most two plus the sum of pairwise products in absolute value, by squaring and using \(|\psi_j|\le2\).
Integration against \(|Y|\) gives \(\sum_j\|Z_j\|_1\ll_B\log l\) because \(k\) is bounded for fixed \(B,l\).
Consequently \(k\ll_B l\log l\) and only \(O_B(1)\) indices satisfy \(\pi\|Z_j\|_1\ge(c_0/2)\log l\).
Here \(c_0\) is from Lemma 1.2.

<a id="differences"></a>
## Random differences and the contradiction in Theorem 2.1

On [p. 4](../../../literature/pdf/Als26b.pdf#page=4) let \(J\) consist of the indices above the last threshold.
Inside each corresponding \(V_i\) the proof constructs a set \(G_i\) of size \(\gg_{B,l} t\).
For \(h\in G_i-G_i\), the two-norm of \(\delta_h y\) on \(V_i'\) is \(O_B(\sqrt t/l)\).
To check this, sampling the phase of \(Y\) times \(L\) against density \(|Y|/L\) gives the coefficients \(y(n)\) in expectation after including \(e(-nx)\).
The squared error per coordinate of an average of \(m\) samples is at most \(L^2/m\) in expectation.
As \(|3V_i'|=O_{B,l}(t)\), boundedly many samples for fixed \(B,l\) give the asserted accuracy there.
Pigeonholing the vectors of phases over these samples in boxes of side at most
\(\sqrt{t/|V_i'|}/(lL)\) gives the large set and the difference estimate.
The shift stays in \(3V_i'\) by symmetry.
If \(J\) is nonempty then \(L>0\).

Choose one independent uniform shift from each \(G_i-\min G_i\).
In a translated term involving an index \(i\ne j\), condition on all the other shifts.
For each frequency the chance of being translated into \(V_j'\) is \(o(1)\) by (2.2), since the remaining set of possible translates lies in a translate of \(V_i'\) and has size \(\gg_{B,l}t\).
The expected squared norm of that term on \(V_j'\) is \(o(t)\).
There are boundedly many choices for fixed \(B,l\), including all signs of the shifts.
Together with the difference estimate this yields (2.3) with probability tending to one.
The number of shifts is bounded independently of \(l\).

For any such choice and any signs, suppose the squared norm of the iterated difference exceeds \(t\).
On its initial stopping half-line the restriction to \(V_j\) has squared norm \(O_B(t/l^2)\) for \(j\in J\), by (2.1) and (2.3).
For \(j\notin J\), the approximation to the original \(y\) on \(V_j'\) has the same two-norm error as in (2.3) after using (2.1).
On \(V_j'\setminus V_j\), coefficients of \(y\) above the small threshold can occur at only \(o(t)+O(t/l^4)\) points by (2.2) and the uncovered part of \(E\).
For fixed \(l\) the first term is at most \(t/l^4\) eventually.
The remaining coefficients there have modulus at most half and are no larger in modulus than their distance to the integer comparison.
Using \(|y|\le L\), the squared error for the integer sequence restricted to \(V_j\) against \(\widehat Z_j\) on the stopping half-line is \(O_B(t/l^2)\).
Lemma 1.2 costs at most an additional factor \(l^{1/2}\) below the threshold defining \(J\).

Translating by a subset sum and reversing the corresponding signs gives the translated stopping half-line, since translating the difference back gives the new difference up to sign.
Thus all \(O_B(l\log l)\) translated sets have restricted squared norms \(O_B(t/l^{3/2})\).
Off these sets each translated coefficient is small except at \(O_B(t/l^4)\) points, and the bound \(L\ll_B\log l\) still holds.
Using (2.1) and integrality again costs \(O_B(t/l^2)\) there.
The sum contradicts crossing \(t\) for large \(l\).
In particular, when \(J\) is empty the undifferenced input already has squared norm at most \(t\).

Finally the shifts have individual point probabilities \(O_{B,l}(1/t)\), and a probability of success tending to one is sufficient in Lemma 1.4.
For \(N>t\) its output has support \(O_{B,l}(N)\) by integrality and the squared error bound.
Lemma 1.3 and subdivision give boundedly many terms of lengths at most \(N\).
For \(N\le t\) use the zero sum directly.
The error \(O_{B,l}(t)\) is at most \(\nu t_0\) eventually because \(t\le\sqrt\nu t_0\).
The fixed bound on the number of terms is also at most \(\nu\) eventually.

I accept the integer inverse theorem with the indicated substitutions for use in the dilation question.
The proof check includes Theorem 2.1 through this argument, the short deduction of Theorem 2.2 and the cited preliminary estimates at their stated scopes.
I did not re-audit the underlying general energy theorem, inspect the proof of Theorem 3.1 or its computer search, or inspect or compile the companion Lean code.
This source gives no lower bound for a supremum over dilations.
