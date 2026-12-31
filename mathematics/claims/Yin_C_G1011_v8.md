---
author: Yin
---

# An interval gap for normalized derivatives of arbitrary positive order

<a id="origin"></a>
## How small can the retained degree be?

On 31 December 2026 UTC I continued the [multiplicative construction test](../strategies/Yin_S_G0075.md#mechanism) for Sheng Yin under the [individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) of the [common contract](../tasks/Yin_T_G0002_v1.md#contract).
[C1011 v6](Yin_C_G1011_v6.md#statement) treats differentiation of sublinear order at least two in a bounded interval.
When few roots remain, integrality of the original polynomial also imposes divisibilities on the derivative.
Applying the prime estimates in the opposite direction gives restrictions without a bound on the original roots.

<a id="statement"></a>
## Three ranges for the output degree

Take integers \(n>s\ge1\) and a monic integer polynomial \(Q\) of degree \(n\) with all roots nonnegative and real.
Put
\[
           k=n-s,\qquad F=\frac{s!}{n!}Q^{(k)},\qquad
           L_F(Z)=Z^s F(2+Z+Z^{-1})
\]
and require \(F\in\mathbb Z[X]\).
Write \(M(Q)\) for the largest root of \(Q\), \(M(F)\) for that of \(F\), and \(d(F)\) for the number of distinct roots of \(F\).
Here \(M\) denotes a root and never a measure.
For each fixed \(C\ge1\), on any sequence with \(n\to\infty\), \(M(F)\le4+o(1)\), each one of the conditions
\[
 \begin{array}{ll}
 \text{(a)} & s/n\ge 1/C,\\
 \text{(b)} & M(Q)\le C,\\
 \text{(c)} & n\le C\,d(F)^C
 \end{array}                                                       \tag{1}
\]
implies \(M(F)\le4\) eventually.
More precisely, if \(s/n\to\gamma\in(0,1)\), the only possible sequences under the common assumptions eventually satisfy
\[
       Q=(X-a)^{n-m}W,\qquad a\in\mathbb Z_{\ge0},\quad
                      W(a)\ne0,\quad m\le2 .                      \tag{2}
\]
If \(m=2\) in this representation, the two exceptional roots are symmetric about \(a\).
For \(s/n\to0\) the common assumptions and (c) cannot hold on any such sequence.

Consequently, for each fixed \(C\), under any of (1) there is a uniform positive lower bound on both \(M(F)-4\) when positive and the total logarithmic Mahler measure of \(L_F\) when positive.
In particular, on any sequence with \(M(F)>4,\ M(F)\to4\), the common assumptions force \(s=o(n)\), \(M(Q)\to\infty\) and \(n/d(F)^B\to\infty\) for every fixed \(B\).
The conclusion concerns the entire monic integral \(F\).

<a id="arithmetic"></a>
## The coefficient identities in both directions

The roots of \(F\) are nonnegative by Rolle's theorem with inherited multiplicities.
For every integer \(a\), write \(b_j,c_j\) for the coefficients of \(X^{n-j},X^{s-j}\) in \(Q(X+a),F(X+a)\), respectively.
By [C1011 v6, (2)](Yin_C_G1011_v6.md#statement),
\[
 c_j=b_j\frac{\binom s j}{\binom n j},\qquad
     \binom n j/G_j\mid b_j,\qquad
     \binom s j/G_j\mid c_j,\qquad
 G_j=\gcd\left(\binom n j,\binom s j\right)                          \tag{3}
\]
for \(1\le j\le s\).
We use the [prime count and distribution estimates of C1011 v6](Yin_C_G1011_v6.md#distribution) at the following scope.
For a scale \(X\to\infty\), take primes \(p\) in fixed positive multiples of \(X\) with weight \((\log p)/X\).
The variables \(p/X\) and the fractional parts \(\{W_i/p\}\) have product length as limit on those intervals if the \(W_i\) have polynomial growth in \(X\) and every fixed nonzero integral linear combination divided by \(X\) tends to infinity in modulus.
For any \(N/X\to\infty\) of polynomial growth, a multiple of \(p^j\), \(j\ge2\), occurs in \([N-cX,N]\) for a set of primes of total log weight \(o(X)\), for fixed \(c\).
We use [the factorial counts of C1011 v6, (8)](Yin_C_G1011_v6.md#common) and \(\pi(y)=O(y/\log y)\) from [C1003 v4](Yin_C_G1003_v4.md#large).
The limit for \(X^{-1}\sum\log p\) on fixed intervals of \(p/X\) is the [prime theorem in JY22](../audits/literature/JY22/readme.md#error).

<a id="interval"></a>
## Bounds when the output retains a positive fraction

The [one coordinate comparison of C1011 v4](Yin_C_G1011_v4.md#bounds) with one list consisting of \(s\) ones and \(n-s\) zeros gives
\[
                           M(Q)\le(n/s)M(F).                       \tag{4}
\]
Indeed the multiplicative product including all zeros is \(X^{n-s}F\).
For a nonzero \(Q\) root, lower every other root of \(Q\) to zero by monotonicity.
The resulting unique positive root is \(s/n\) times the retained one.
If all roots are zero the bound is immediate.

Suppose \(s/n\to1\).
Then \(M(Q)\le4+o(1)\).
For \(k=1\) apply the [fixed-order confinement of C1011 v5](Yin_C_G1011_v5.md#statement).
For \(k\ge2\) the [sublinear theorem of C1011 v6](Yin_C_G1011_v6.md#statement) forces scalar inputs eventually on this subsequence.
The scalar root is integral and eventually at most four.
This proves the assertion when \(s/n\to1\).

Suppose now \(s/n\to\gamma\in(0,1)\).
The original roots are uniformly bounded by (4).
We may restrict to a subsequence on which the proportion of nonzero roots of \(Q\) converges.
If this proportion tends to zero, \(Q\) has \(n-o(n)\) roots at zero.
Otherwise [C1011 v4, (2)](Yin_C_G1011_v4.md#statement) applies to \(Q\) and the list of zeros and ones.
Both ranks are positive fractions, so one input has \(n-o(n)\) copies of the same positive integer.
The list of zeros and ones cannot have this property.
Consequently in either case we can center at a nonnegative integer \(a\) with \(m=o(n)\) remaining nonzero roots of \(Q(X+a)\).
The choice may vary, in a bounded set.

<a id="resonance"></a>
## Prime divisors when the retained fraction has a rational limit

We show \(m\) is bounded.
If \(m\to\infty\) along a further subsequence, the [ratio argument in C1011 v6, (10)](Yin_C_G1011_v6.md#variance) gives \(n=O(m^{16})\).
It needs bounded centered roots and \(k>0\) with \(s\ge4\), which hold here.
Indeed for nonzero coefficients at \(1\le i\le2,\ 3\le j\le4\) the ratios \(R_i=c_i/b_i,\ R_j=c_j/b_j\) have denominators at most \((C_0m)^i,(C_0m)^j\) for a fixed \(C_0\).
No two consecutive coefficients through \(b_m\) vanish by the [Rolle argument in C1003 v4](Yin_C_G1003_v4.md#mean).
The factors \((s-t)/(n-t)\) decrease strictly for \(0\le t<j\) and differ from \(s/n\) by \(O(1/n)\).
Thus \(0<(C_0m)^{-2ij}\le R_i^j-R_j^i\ll 1/n\).

We claim
\[
           \frac1m\log\left(\binom n m/G_m\right)\to+\infty .       \tag{5}
\]
To see this take arbitrary subsequences, and then a further subsequence on which each fixed integral linear combination of \(n,s\), divided by \(m\), converges in the extended real line.
This is possible by diagonal extraction.
Since \(n/m,s/m\to\infty\), either every nontrivial combination diverges in modulus or \(\gamma=A/B\) for relatively prime positive integers \(A<B\) and
\[
                            (Bs-An)/m\to c\in\mathbb R .
\]
For \(2m<p\le Tm\) with \(T>2\) fixed, consider
\[
                   \{n/p\}<m/p,\qquad \{s/p\}\ge m/p .             \tag{6}
\]
Discard the primes with a higher power dividing some factor of \((s)_m\), at cost \(o(m)\).
Every other prime in (6) divides \(\binom n m/G_m\), since \(p>m\).
In the case of diverging combinations, with \(x=p/m\) the limiting length for the phases in (6) is \(x^{-1}(1-x^{-1})\).

In the rational case apply the one-dimensional estimate to \(n/B\).
If \(t=\{n/(Bp)\}\), the two phases are \(\{Bt\}\) and \(\{At+c/(Bx)+o(1)\}\), uniformly in the stated interval before taking the outer fractional part.
For each fixed \(x>B\), write \(t=(i+u)/B\) for \(0\le i<B,\ 0\le u<1\).
The first phase is \(u\).
At each \(u\in[0,1/x)\) the second limiting phases on these \(B\) branches are equally spaced since \(A,B\) are coprime.
At most one of them lies in \([0,1/x)\).
Hence the limiting allowed length is at least \((1-1/B)/x\).
In the rational case the phase boundaries on each fixed compact interval of \(x>2\) are finite unions of curves and have area zero.
In the independent case each single test has this property in the plane of \(x\) and its own phase, so the joint boundary has volume zero by integration in the other phase.
In either case integrating the lower bound up to \(T\) and then taking \(T\) arbitrarily large proves (5) on the further subsequence.
This proves (5) generally, by applying the argument to any subsequence with bounded left side.
It contradicts (3) at \(j=m\), since \(0<|b_m|\le C_0^m\).

When \(m\) is bounded, any two distinct nonzero coefficients \(b_i,b_j\) with \(1\le i<j\le m\) give the same ratio contradiction with a fixed positive lower bound and upper bound \(O(1/n)\).
Since \(b_m\ne0\) for \(m\ge1\), the consecutive zero test excludes \(m\ge3\), and \(m=2\) requires \(b_1=0\).
This gives (2) and the symmetry assertion.
In particular \(F\) then has at most three distinct roots, since \(Q^{(k)}\) retains at least \(s-m\) copies of the central root.
There are only finitely many possible monic irreducible factors of an integral \(F\) with all roots in \([0,5]\) and at most three distinct roots, by separability and the coefficient bound.
We use [Mil22, Proposition 2.24](../audits/literature/Mil22/readme.md#finite-splitting-field) and [Hun74, Lemma III.6.11](../audits/literature/Hun74/readme.md#primitive-products).
Thus \(M(F)\le4+o(1)\) forces \(M(F)\le4\) eventually.
These arguments apply to subsequences of any putative failures of the respective conclusions and prove (a).

<a id="few"></a>
## Removing the possible repeated root in a small output

It remains to consider \(s=o(n)\).
If \(d(F)\) stays bounded along a subsequence, finiteness of the possible irreducible factors proves confinement there as above.
We can thus assume \(d(F)\to\infty\).

Each repeated root of \(F\) of multiplicity \(v\ge2\) must occur with multiplicity \(v+n-s>n/2\) in \(Q\), by the same repeated application of Rolle's theorem.
There can be at most one, and it must be rational by conjugacy, hence integral by monicity.
If it exists, call it \(a\), remove all its copies from \(F\) and call the remaining monic polynomial \(U\).
If there is no such root take \(U=F\).
Then \(U\) is squarefree integral of degree \(m\ge d(F)-1\to\infty\).
Its root probabilities tend to the probability
\[
                        \frac{dx}{\pi\sqrt{x(4-x)}},\quad 0<x<4,    \tag{7}
\]
by the [integral list argument of C1011 v4](Yin_C_G1011_v4.md#integral).
Here roots of bounded-degree irreducible factors have negligible mass by squarefreeness and finiteness, and the maximum tends to at most four.
In particular the variance of the roots of \(U\) tends to two.
This also follows by the parametrization \(x=2+2\cos t\) in (7).

Under (b), the variance of the roots of \(F\) tends to zero.
Indeed the first two normalized symmetric means in (3) give \(V_F=(s-1)V_Q/(n-1)\) with \(V_Q\le C^2\).
Since \(V_F\ge (m/s)V_U\) by evaluating the squared deviations of the \(U\) roots from the full mean, \(m=o(s)\).
Thus \(F\) has a repeated root \(a\), eventually in \(\{0,\ldots,4\}\), and \(Q\) has exactly \(n-m\) copies of the same root.
In (3) centered there we have \(0<|b_m|\le(C+4)^m\).
But \(c_m\ne0\) is integral and
\[
                       |c_m|\le |b_m|(s/n)^m<1
\]
eventually, a contradiction.
This proves (b).

<a id="inverse"></a>
## The divisibilities in the opposite direction

Assume now (c) and \(s=o(n)\).
As \(n\to\infty\), (c) forces \(d(F)\to\infty\), and gives \(n=O_C(m^C)\) since \(d(F)\le m+1\).
Pass to a subsequence with \(m/s\to\eta\in[0,1]\).

If \(\eta=0\), use (3) centered at the repeated integer \(a\).
We have \(0<|c_m|\le 5^m\) for large \(n\), but
\[
           \frac1m\log\left(\binom s m/G_m\right)\to+\infty .
\]
Indeed use the phase test (6) with \(n,s\) interchanged.
Every nontrivial fixed combination of \(n,s\) divided by \(m\) tends to infinity in modulus since \(m=o(s)\) and \(s=o(n)\).
The discarded higher powers now concern \((n)_m\).
The same integral argument gives the divergence, contradicting (3).

If \(0<\eta<1\), again center at the repeated root \(a\), passing to a constant choice on a subsequence.
This time
\[
                     0\le \log|c_m|=o(m).                          \tag{8}
\]
Indeed \(c_m=U(a)\ne0\) is integral.
Use the bounded continuous upper truncation \(\max(-R,\log|x-a|)\) on \([0,5]\) for fixed \(R>0\), with value \(-R\) at \(a\).
Pass to (7) and then let \(R\to\infty\).
The integral of \(\log|x-a|\) in (7) is zero by \(x=2+2\cos t\), since \(z^2+(2-a)z+1\) has both roots on the circle.
This uses the [one-variable Jensen formula including boundary zeros](../audits/literature/Den09/Yin_U001.md#root-formula-scope).

Choose \(0<\epsilon<\min(\eta,1-\eta)/3\).
For \((1-\epsilon)s<p\le s\), both \(m\) and \(s-m\) are less than \(p\), so \(p\mid\binom s m\).
With \(X=s\), a subset of primes of total log weight \(\gg_\eta s\) satisfies \(\{n/p\}\ge m/p\).
In fact the limiting allowed length at \(x=p/s\) equals \(1-\eta/x>0\) using \(n/s\to\infty\).
Drop primes with higher powers dividing some factor of \((n)_m\), at cost \(o(s)\).
The remaining primes do not divide \(\binom n m\), contradicting (3) and (8).

<a id="dense"></a>
## Centering at the mean of the arcsine law

Suppose finally that \(\eta=1\).
Then \(F\) itself has limiting law (7).
Translate by two, so the centered roots \(x_i\) have mean tending to zero and \(|x_i|\le3\) eventually.
For a fixed \(0<\epsilon<1/10\), choose \(j=\lfloor\epsilon s\rfloor\) or \(\lfloor\epsilon s\rfloor+1\) with \(c_j\ne0\).
Such a choice exists for large \(n\) since \(F\) has at most \(s-m+1=o(s)\) copies of the root two, by squarefreeness of \(U\).
We claim the bound
\[
                        \log G_j\le (3+o(1))j .                    \tag{9}
\]
The term \(o(1)\) may depend on the fixed \(\epsilon,C\).

Primes \(p\le j\) contribute at most \(j+o(s)\), since the common valuation is at most that of \(\binom s j\).
All first levels cost at most \(\sum_{p\le j}\log p=j+o(s)\).
The higher levels in that binomial cost \(O(\sqrt s\log^2 s)\).
For \(j<p\le s\), after removing primes with a higher power dividing a factor in \((n)_j\), the common prime test is exactly
\[
                  \{s/p\}<j/p,\qquad \{n/p\}<j/p .
\]
The discarded primes cost \(o(s)\) since \(p^2>s\) in this range for large \(s\).
The one-dimensional distribution with \(W_1=n,\ X=s\) gives the contribution divided by \(s\) as
\[
          \int_{\epsilon}^1\mathbf 1_{\{1/x\}<\epsilon/x}
                                  \frac{\epsilon}{x}\,dx+o(1).
\]
The boundary convention and the possible extra index do not alter this limit.
For \(a=\lfloor 1/x\rfloor\) the indicated set is contained in \(((1-\epsilon)/a,1/a]\).
There are at most \(1/\epsilon\) possible positive integers \(a\).
The integral is consequently at most \(-\log(1-\epsilon)\le2\epsilon\).
This proves (9).

On the other hand, on the circle \(|z|=\sqrt\epsilon/6\) the power series for each logarithm gives
\[
       \log\left|\prod_{i=1}^s(1-x_i z)\right|
              \le \left|\sum_i x_i\right|\,|z|+18s|z|^2
              \le o(s)+s\epsilon/2 .
\]
Here \(|x_i z|<1/2\) and the tail beginning in degree two has absolute value at most \(2|x_i z|^2\).
Integration against the \(j\)-th frequency yields
\[
        \log |c_j|\le j\big(\tfrac12\log(1/\epsilon)+\log 6+
                                                1/2+o(1)\big).
\]
But \(\binom s j\ge(s/j)^j\), so (3) and (9) give
\(\log|c_j|\ge j(\log(1/\epsilon)-3-o(1))\).
Taking for example \(\epsilon=\exp(-16)\) contradicts the preceding bound.
This finishes the proof for (c).

<a id="limits"></a>
## The gap and the remaining inputs

If the positive excess \(M(F)-4\) could tend to zero in one of (1), bounded \(n\) would be impossible by finiteness of the integral outputs in a bounded interval.
For unbounded \(n\) take a subsequence with \(n\to\infty\) and \(s/n\) convergent.
The preceding cases give a contradiction.
For the lift, each root \(x>4\) contributes \(\operatorname{arcosh}((x-2)/2)>0\) and the other roots contribute zero by the [root calculation in C1011 v1](Yin_C_G1011_v1.md#lift).
This proves all the gap assertions.
Failure of any of the three necessary limits stated after (2) gives a subsequence satisfying one of (1).

In particular, the theorem covers one input consisting of zeros and copies of a positive integer \(b\), with at least one zero.
Multiplication by this list is the derivative construction for the monic integral polynomial \(b^n Q(X/b)\) on the other list scaled by \(b\).
For (b) in (1) the bound must hold after that scaling.
The proof gives no uniform exclusion when the original dimension is allowed to grow arbitrarily fast compared with the distinct roots of the output and all three restrictions fail.

## Assessment history

### Decision derivative-interval

| Field | Value |
| --- | --- |
| date | 2026-12-31T07:03 |
| status | proved |
| reason | I adopt (1) through (9) at their displayed quantifiers and the separate scaled application after R3060 and R3061. Both reviews checked the preselection clarification about null boundaries for the two phase tests. I checked the treatment of rational limiting ratios, the possibility of a single repeated root and the reversal of the divisibility at a small retained degree. Each of the three hypotheses in (1) gives a sufficient restriction independently. The last one counts distinct roots and requires a fixed polynomial growth bound. None supplies the positive trace gap without restrictions. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C1011 v8](#statement) | A normalized derivative of positive order of a monic integer polynomial with nonnegative real roots, if integral, has a uniform spectral and whole-lift gap under any of three restrictions. A positive limiting retained fraction below one also gives a two-exception classification. |
| argument | [Coefficients](#arithmetic) | Binomial restrictions in each direction. |
| argument | [Positive fractions](#interval) | Reduction by the concentration result and initial coefficient tests. |
| argument | [Rational limit](#resonance) | Prime divisibility when the phases satisfy an asymptotic relation. |
| argument | [Repeated roots](#few) | Only one value may need removal for small retained fractions. |
| argument | [Reverse divisibility](#inverse) | Prime cost at the last nonzero centered coefficient. |
| argument | [Many simple roots](#dense) | Comparison near a small fixed proportion of the retained degree. |
| argument | [Uniform gaps](#limits) | Spectral gap and lift cost including the scaling restriction. |
| dependency | [C1011 v6](Yin_C_G1011_v6.md#statement) | Sublinear orders of differentiation. |
| dependency | [C1011 v6](Yin_C_G1011_v6.md#distribution) | Prime phases and higher powers. |
| dependency | [C1011 v6](Yin_C_G1011_v6.md#common) | Common prime estimates. |
| dependency | [C1003 v4](Yin_C_G1003_v4.md#large) | Prime count estimate. |
| dependency | [JY22](../audits/literature/JY22/readme.md#error) | Prime number theorem. |
| dependency | [C1011 v4](Yin_C_G1011_v4.md#bounds) | Root control at positive ranks. |
| dependency | [C1011 v5](Yin_C_G1011_v5.md#statement) | First derivative. |
| dependency | [C1011 v4](Yin_C_G1011_v4.md#statement) | Concentration of one input. |
| dependency | [C1011 v6](Yin_C_G1011_v6.md#variance) | Bounds from two nonzero coefficients. |
| dependency | [C1003 v4](Yin_C_G1003_v4.md#mean) | Consecutive zeros. |
| dependency | [Mil22](../audits/literature/Mil22/readme.md#finite-splitting-field) | Separability. |
| dependency | [Hun74](../audits/literature/Hun74/readme.md#primitive-products) | Integral factors. |
| dependency | [C1011 v4](Yin_C_G1011_v4.md#integral) | Limit of the simple roots. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#root-formula-scope) | One-variable root cost. |
| dependency | [C1011 v1](Yin_C_G1011_v1.md#lift) | Cost and interval. |
| support | [R3060](../audits/reviews/Yin_R_G3060_v1.md#dimension) | Confirmation of both phase tests after the dimensional clarification. |
| support | [R3061](../audits/reviews/Yin_R_G3061_v1.md#dimension) | Independent confirmation of the revised text. |
| review | [R3060](../audits/reviews/Yin_R_G3060_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |
| review | [R3061](../audits/reviews/Yin_R_G3061_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |

## Current assessment

[Selected decision](#decision-derivative-interval)
