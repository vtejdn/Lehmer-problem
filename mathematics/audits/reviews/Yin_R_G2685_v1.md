---
author: Yin
---

# Independent review of the derivative recurrence and its residual mass

<a id="finding"></a>
## A false root interval and the conclusions that survive

At 2026-12-29T15:01 UTC I completed an independent review for Sheng Yin of the statements and arguments in [the fourth version](../../claims/Yin_C_G0980_v4.md#recurrence), including (1)–(12).
The file before assessment had SHA-256 `9D978AE743F07A4500B35E6DE97C9FB1188AE91F3B48935330966138C079A753`.
I worked in isolation outside proof development, with the fixed text and its necessary mathematical inputs.
I reported my initial findings before consulting the assessments of the inputs, prior reviews or source records.

The root interval asserted just after (6) is false.
Consequently I cannot endorse all the statements of this revision.
The same signs give the asserted unique disk root, which suffices for the endpoint and residual mass conclusions.
I found no further gap in those conclusions or in the recurrence, bound and example.
This review covers an intermediate construction and gives no existence result for an unbounded sequence satisfying the circle condition.

Write \(x_1<\cdots<x_n\) for the roots of the monic \(V\) in \((-2,2)\).
Differentiating \(P=(1-z)z^n V(z+z^{-1})\) gives (6), including the positive factor \((4-x^2)/q\) on \(V'\) in the open interval.
The signs of \(T(-2)\) and \(T(x_1)\) are \((-1)^{n+1}\) and \((-1)^{n-1}\), which agree.
At \(x_i\) the sign is \((-1)^{n-i}\), and \(T(x_n)>0>T(2)\).
The \(n-1\) successive gaps between roots of \(V\), the interval \((x_n,2)\) and the interval \((2,\infty)\) each contain a root by these signs and monicity.
These \(n+1\) roots exhaust the degree, so all are simple and there is **no** root in \((-2,x_1)\).
For instance \(n=1\) and \(d=(1,0)\) give \(q=(5+\sqrt{73})/2\), \(V=x+1+3/(q+1)\) with its root in \((-2,2)\), and \(T=x^2-x-3\).
In every degree the \(n\) interior traces give simple circle pairs, and the remaining trace gives a positive reciprocal pair with the only disk root \(e^{-m(F)}\).

## Arithmetic, stability and the finite example

The recurrence gives \(q r_{j+1}=q r_j+(N-2j)p_j\).
Subtracting adjacent coefficient equations gives the stated differences, and the center is \(-2(d_n+r_{n+1})\).
Reversal supplies the other half, including the leading one.
Iterating the affine update and canceling consecutive products yields (3).
For any fixed signed list the normalized sum tends to one at zero after division by \(w_0\), while the unnormalized sum tends to zero at infinity.
For \(d_j\ge0\) the strict decrease of all weights gives uniqueness, and each weight is at least \((N-2j)/(q+n)\).
For \(d_j=-a_j\le0\) at positive indices, the inverse weight in (4) increases strictly and the factors in each ratio increase since \(i\le n-1\).
At \(q=CN\), uniformly through the first half of the indices, the ratio factors stay below a fixed number less than one and the product factors of \(w_0\) exceed a fixed number greater than one.
The remaining ratio factors are below one, giving the stated geometric estimate even when \(h=n+1\).
For every fixed \(C>0\) and fixed digit bound, the left side tends to zero there as \(n,h\to\infty\), so the solution eventually exceeds \(CN\).

The simple circle roots give the stated average for \(A/P\) by logarithmic differentiation.
Its real part is at least \(1/2\) wherever defined on the closed disk, and at each root \(\xi\) simplicity gives \(A(\xi)=-\xi P'(\xi)/N\ne0\).
The coefficient of degree \(N-1\) in \(A\) is \(-p_1/N\), and reversal gives \(z^l A^*=-zP'/N\) even if the degree drops further.
Substitution with \(k=1\) recovers (2) exactly.
In the reciprocal sum estimate the two disk functions vanish at zero and have unit boundary modulus, so the two factors with scalar \(e^{-\tau}<1\) and the stable \(A\) all have mean log modulus zero.
This verifies the bound for the total measure in (5).
The factor \(1-z\) in \(P\) supplies one simple root precisely when \(V(2)\ne0\), and the trace map pairs the other simple circle roots away from both endpoints.

For \(n=6\) exact substitution at 32 and 33 gives \(2r_7-1=6431/143412\) and \(-47393/1398267\), respectively.
The terminal equation gives \(p_6\), and equal successive digits give the backward ratios in the example.
Those ratios and \(-p_6\) increase while \(p_1,p_2\) decrease, giving the displayed component bounds.
For each point I multiplied the bounds for \(100p_j\) by \(B_{6-j}(x)\), reversing their order for a negative multiplier, and summed with \(100B_6(x)\).
In the stated order the resulting exact intervals for \(100V(x)\) are
\[
 [99,108],\quad [-1117/16,-505/8],\quad [22,27],\quad
 [-151/2,-1093/16],\quad [1621/16,111],\quad [-170,-157],\quad [1600,1659].
\]
The six sign changes exhaust the degree.
Summing the consecutive signed terms in \((1-z)P_d\) gives the displayed \(F\), and the first moment is \(13-7-5-3-1=-3\).

## The endpoint and the two scales

Since \(T(2)=-1\), the logarithmic derivative at two gives the displayed first moment with the stated signs.
Each interior trace contributes a reciprocal greater than \(1/4\), so a nonnegative moment implies \(m^2\le\Delta<4/n\).
The exterior root is a unit greater than one, hence irrational and of degree at most \(2n+2\).
Its monic minimal polynomial divides \(F\) and contains the only exterior root, so its total logarithmic measure is exactly \(m\).
Thus (7) applies and eventually contradicts that upper bound.

For fixed \(B\) and any successful signed sequence with \(m\to0\), (7) gives \(nm\gg n/\log^3 n\) and \(L=O(\log\log n)\).
In (9) all reversed terms start at degree \(n+1\), and the pole factor is bounded by \(1/(1-e^{-m/2})\) on the indicated disk.
The error therefore stays smaller than every fixed power of \(m\) even after division by \(\delta\ge1-e^{-m}\).
At \(e^{-m}\) this proves the residual mass tends to one.

For fixed \(R\ge0\), the tilted tail beyond \(3L\) in \(t_j\) is \(O_{B,R}(m^2/\delta)=o(1)\).
The measures restricted to \([0,3]\) therefore have subsequential probability limits there, with the omitted transforms negligible uniformly on \(|s|\le R\).
The first term in (10) differs from one by \(O_R(1/L)\) by the displayed bounded quotient, and compactness gives uniform convergence of the retained transforms on each such disk.
For a limit with mass away from zero, \(f'(0)=\int u\,d\nu>0\) and \(f(+\infty)=1-\nu(\{0\})>0\).
If zero were the only zero, the entire logarithm of \(f(s)/s\) would have real part bounded above by \(C+3|s|\), including near the removable point.
The positive Fourier modes of the deficit on a circle of radius \(r\) bound each Taylor coefficient of order \(k\ge2\) by \(O((1+r)/r^k)\).
An affine logarithm cannot have real part \(-\log s+O(1)\) along the positive ray.
Around a second zero take a closed disk avoiding zero with no boundary zeros.
Uniform convergence gives the strict Rouché inequality there, while the substitution maps the disk inside the unit circle and the nonzero preimages of \(e^{-m}\) have modulus at least \(2\pi L/m\).
This contradicts uniqueness and proves the tail conclusion for every fixed \(c>0\).
The least occupied residual index has \(t_j=o(L)\) by that conclusion and the total mass.
Its mass is at least \(e^{-t_j}/\delta\), giving \(\log(1/\delta)=o(L)\) and \(\delta\le mh\le t_j=o(L)\), hence \(\log h=L+o(L)\).

At \(R=e^{-m/2}\), the root identity bounds \(\sum a_j^2 e^{-t_j}\) by \(B(1+o(1))\).
Orthogonality and (9) bound the mean square of \(G\), hence the positive part of its logarithm in mean.
Jensen at \(G(0)=1\) bounds the negative part by the positive part.
The factor \((1-z)/(1-z/R^2)\) removes the simple root at \(R^2\) and has boundary modulus \(R\).
For \(j\ge1\) the analytic logarithm of the resulting zero-free function has its \(j\)-th Taylor coefficient times \(R^j\) bounded uniformly by twice the mean absolute value of its real part.
Expanding the factor gives the subtraction in (12), and the original coefficients of \(-\log G\) through degree \(n\) are the stated nonnegative sums.

For each fixed \(T>0\), integrality bounds the occupied indices up to \(T/m\) by \(s=\lceil2e^T\rceil\).
In a fixed power \(k\), the multiplicities of those indices give at most \((k+1)^s\) sums of indices.
Under a fixed excess \(\epsilon>0\) one weighted coefficient of the logarithm is therefore at least \((1+\epsilon)^k/(k(k+1)^s)\).
All candidate degrees lie below \(n\) eventually and the reflected term is \(O_{k,T}(m)\).
Taking the limit in \(n\) first leaves a bound independent of \(k\), contradicting exponential growth and proving (11).
If \(\delta\to0\), one residual copy at any index \(j\le T/m\) would already contribute at least \(e^{-T}/\delta\).
When \(\delta\) is bounded below and \(mh\le T\), removal of the first copy in (11) gives the upper bound \(u/(1+u)+o(1)\le1/2+o(1)\) with \(u=e^{-mh/2}\).
For \(mh>T\) there is no such mass, so the subsequence cases exhaust the limsup.

## Source scope

I checked the cited project passages and their selected findings at the scopes below.
The inverse problem and the reference to Cohn in Lalín and Smyth, pp. 85–86, supply comparisons only.
For the latter I used the recorded source inspection in [the derivative review](Yin_R_G1945_v1.md#finding).
I found the recorded source statements sufficient for the uses here, including Voutier's Corollary 2 in the author edition, p. 4, Shapiro's Corollary 7.44, p. 83, and Hayman's centered formula (1.2) with the display caveat in the source unit.
I used Deninger's one-variable measure convention and Voutier's degree factor for height.
I did not re-audit the original external proofs, the unrelated parts of the earlier claims or a Task completion argument.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Recurrence](../../claims/Yin_C_G0980_v4.md#recurrence) | Integer list, scalar closure, (1)–(4), sign choices and uniform delay limit. |
| [Finding](#finding) | [Circle](../../claims/Yin_C_G0980_v4.md#circle) | Stability, (5)–(6), false leftmost interval and the valid count of disk roots. |
| [Finding](#finding) | [Example](../../claims/Yin_C_G0980_v4.md#example) | Rational bounds, all seven signs, polynomial and coupling at degree fourteen. |
| [Finding](#finding) | [Endpoint](../../claims/Yin_C_G0980_v4.md#endpoint) | Trace signs, first moment, (7) and eventual exclusion. |
| [Finding](#finding) | [Mass](../../claims/Yin_C_G0980_v4.md#mass) | Fixed digit bound, vanishing measure, (8)–(9), normalization and size of the first index. |
| [Finding](#finding) | [Upper scale](../../claims/Yin_C_G0980_v4.md#upper) | Tilted tails, (10), second zero, disk substitution and all fixed positive fractions. |
| [Finding](#finding) | [Bounded scale](../../claims/Yin_C_G0980_v4.md#lower) | (11)–(12), reflected logarithm, power argument, limit order and all fixed positive cutoffs. |
| [Finding](#finding) | [Reciprocal sum](../../claims/Yin_C_G0980_v1.md#construction) | Stable input, positive delays and total measure bound. |
| [Finding](#finding) | [Inverse problem](../../claims/Yin_C_G0980_v2.md#minimum) | Prescribed monic reciprocal polynomial as the starting data only. |
| [Finding](#finding) | [Derivative comparison](../../claims/Yin_C_G0934_v8.md#proof) | Cohn attribution in Lalín and Smyth only. |
| [Finding](#finding) | [Entire logarithm](../../claims/Yin_C_G0917_v36.md#reflection) | Linear upper bound on the real part and the Fourier coefficient estimate only. |
| [Finding](#finding) | [Measure](../literature/Den09/Yin_U001.md#mahler-measure) | Natural logarithm and one-variable root formula including circle roots. |
| [Finding](#finding) | [Height](../literature/Vou96/Yin_U001.md#height) | Corollary 2 for the degree and total measure of the exterior unit. |
| [Finding](#finding) | [Rouché](../literature/Sha23/Yin_U001.md#rouche-disk) | Strict comparison on the boundary of the disk about a second zero. |
| [Finding](#finding) | [Jensen](../literature/Hay59/Yin_U001.md#hay59-u001) | Centered means for the stable factors and for the analytic function with one disk zero. |
| [Finding](#finding) | [Reciprocal sum review](Yin_R_G2682_v1.md#finding) | Coverage of the original estimate and logarithmic conventions. |
| [Finding](#finding) | [Minimum review](Yin_R_G2683_v1.md#finding) | Scope of the input comparison only. |
| [Finding](#finding) | [Derivative review](Yin_R_G1945_v1.md#finding) | Recorded source check of Cohn's criterion only. |
| [Finding](#finding) | [Reflection review](Yin_R_G1558_v1.md#finding) | Scope of the coefficient estimate for an entire logarithm. |
