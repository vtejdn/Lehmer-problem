---
author: Yin
---

# Angular displacement on divisible powers of a reciprocal unit

<a id="displacement"></a>
## Distance from every rotated regular polygon after deleting roots

Let \(\alpha\) be a reciprocal nontorsion algebraic unit of degree \(d\ge4\) whose positive powers all have degree \(d\).
Write \(P_a\) for the minimal polynomial of \(\alpha^a\), \(m_a=\log M(P_a)=a\log M(P_1)\), and fix a prime \(p\).
Set
\[
 \lambda_a=\frac{(v_p(a)+1)\log p}{(1+\sqrt p)^2},\qquad
 \kappa=\int_0^1\log^+|e^{2\pi i x}-1|\,dx .
\]
Delete any \(0\le q<d\) projected conjugate angles, counting multiplicities, and order the remaining \(s=d-q\) angles in turns as \(0\le x_1\le\cdots\le x_s<1\).
Then the mean squared displacement in units of the regular polygon spacing satisfies
\[
 V=s\min_{b\in\mathbb R}\sum_{j=1}^s(x_j-j/s-b)^2
 \ \ge\ \frac4{\pi^2}\bigl(\lambda_a-m_a-\tfrac12\log5-q\kappa\bigr)_+^2-\frac1{12}.       \tag{1}
\]
In a fixed bounded interval of positive total measures, the root-mean-square displacement is therefore \(\gg_p J\) grid spacings at every \(p^J\mid a\) as \(J\to\infty\), even after any \(q=o(J)\) deletions.
The [regular polygon identity](Yin_C_G0904_v240.md#polygon) previously gives a fixed positive excess on a sequence with shrinking total measure.
Here the dependence on \(v_p(a)\) comes from the positive boundary logarithm of the powered minimum.

<a id="projection"></a>
## The cost of projecting all roots onto the circle

Use normalized Lebesgue measure \(dx\) in turns, and let \(A(F)=\int_0^1\log^+|F(e^{2\pi ix})|\,dx\).
For a monic polynomial \(P\) with \(|P(0)|=1\), replace each root \(z=e^t\omega\) by \(\omega=z/|z|\), obtaining \(P^\circ\).
For \(|w|=1\), the identity
\[
 |w-e^t\omega|^2=e^t\bigl(|w-\omega|^2+4\sinh^2(t/2)\bigr)
\]
and \(\sum t=0\) imply \(R=\log|P|-\log|P^\circ|\ge0\) almost everywhere on the circle.
Jensen's formula gives \(\int R=\log M(P)\).
In particular \(A(PC)\le\log M(P)+A(P^\circ C)\) for every nonzero polynomial \(C\).

For a multiset \(U\) on the unit circle put \(g_U(x)=\sum_{\omega\in U}\log|e^{2\pi ix}-\omega|\).
Each summand has mean zero, with positive and negative parts both of integral \(\kappa\).
For two multisets \(U,W\), the Fourier series of \(\log|1-e^{2\pi ix}|\) gives
\[
 \|g_U-g_W\|_2^2=\frac12\sum_{n\ge1}
 \frac{\left|\sum_{\omega\in U}\omega^n-\sum_{\xi\in W}\xi^n\right|^2}{n^2}.
 \tag{2}
\]
Indeed its Fourier coefficients at \(\pm n\) are \(-1/(2n)\), obtained from the expansion at radius \(r<1\) by convergence in \(L^2\) as \(r\uparrow1\).
For any real mean-zero \(g\), \(\int g^+=\|g\|_1/2\le\|g\|_2/2\).
If \(U\) is the retained set in (1), the [positive boundary estimate](Yin_C_G0911_v6.md#powers) now yields
\[
 \lambda_a-\tfrac12\log5\le A(P_a)
 \le m_a+q\kappa+\tfrac12\|g_U\|_2.
\]
The [polygon identity](Yin_C_G0904_v240.md#polygon) evaluates the sum in (2) for \(W=\varnothing\) as \(\pi^2/6+2\pi^2V\).
Its ordered-angle calculation applies to any list of \(s\ge1\) angles including repetitions.
Substitution proves (1).

<a id="integer-models"></a>
## Comparison with integer traces of periodic models

Let \(B=\prod_{i=1}^r(X^{L_i}-1)\) for positive integers \(L_i\), with repetitions allowed, and take any monic integer divisor \(H\) of \(B\).
Its complete sequence of power sums consists of integers, equivalently the traces of powers of its integral companion matrix for \(\deg H>0\).
The complementary polynomial \(C=B/H\) is a monic cyclotomic product.
From the projected roots of \(P_a\) and the roots of \(H\) delete a total of \(q\) entries, divided arbitrarily between the two lists, leaving \(U\) and \(W\).
Define \(E(U,W)\) as the square root of the sum on the right of (2) before the factor \(1/2\), and put
\[
 G=\min\left\{r\kappa,\ \frac{\pi}{4\sqrt3}
             \left(\sum_{i,j=1}^r\frac{\gcd(L_i,L_j)^2}{L_iL_j}\right)^{1/2}\right\}.
\]
For every such choice, including one made after observing the powered orbit, one has
\[
 \lambda_a\le
 \left(1+\frac{\deg C+2}{d}\right)
 \left(m_a+\log4+\tfrac12\log5+G+q\kappa+\frac{E(U,W)}{2\sqrt2}\right).             \tag{3}
\]
Indeed \(\log|P_a^\circ C|\) is \(\log|B|+g_U-g_W\) plus one signed logarithm for each discarded entry.
Each discarded entry costs at most \(\kappa\) in the positive integral, for either sign.
Each complete grid contributes at most \(\kappa\) by the invariance of circle measure under powering.
Alternatively the inner product of the logarithms of the two grid factors of lengths \(L_i,L_j\) is \(\pi^2\gcd(L_i,L_j)^2/(12L_iL_j)\), by summing their Fourier products on multiples of \(\operatorname{lcm}(L_i,L_j)\).
Thus \(A(B)\le G\).
Adding the radial cost and applying the [bound for every cyclotomic multiplier](Yin_C_G0911_v6.md#powers) proves (3).
For distinct prime \(L_i\), the sum defining \(G\) is at most \(r+(\sum_i1/L_i)^2=O(r)\), since the ordered primes are at least \(i+1\).
With \(m_a\) bounded and \(\deg C=O(d)\), any such comparison using \(r=o(J^2)\) distinct prime periods and \(q=o(J)\) exceptional entries therefore requires \(E(U,W)\gg_p J\) at every \(p^J\mid a\), with the implicit constant also depending on the degree bound.

For equally long retained lists, pair their entries and choose an oriented circular arc for each move from \(W\) to \(U\).
If the total length in turns is \(\ell\) and the maximum number of covering arcs almost everywhere is \(R\), then \(E(U,W)/(2\sqrt2)\le(\pi/2)\sqrt{R\ell}\).
Indeed the sum of the signed arc indicators has, up to sign, distributional derivative equal to the difference of the two point measures.
Its variance is \(E(U,W)^2/(2\pi^2)\) by Parseval, and its second moment is at most \(R\ell\).
For instance, let \(H\mid X^L-1\) have degree \(d\) and \(L\le Kd\), and pair all its roots with the projected conjugates of \(P_a\).
If all but \(b\) pairs move a distance at most \(D/d\) turns, deleting both entries of those \(b\) pairs gives \(q=2b\), \(\ell\le D\) and \(R\le 2KD+2\) by the spacing \(1/L\) of the grid.
For fixed \(K,D,v,p\), (3) consequently forces \(b\gg_{K,D,v,p}J\) whenever \(p^J\mid a\), \(m_a<v\) and \(J\) is sufficiently large.
This applies to arbitrary bijections and to integer factors with any selection of grid orbits.

<a id="exceptional-exponents"></a>
## Allowing exceptions in the exponent interval

Fix \(0<u<v<\infty\) and take \(N\) consecutive positive integers with \(u<m_a<v\).
If any \(e<N\) exponents are excluded, some remaining \(a\) has \((v_p(a)+1)\log p>\log(N/(e+1))\).
In fact \(J=\lfloor\log_p(N/(e+1))\rfloor\) gives at least \(e+1\) multiples of \(p^J\) in the interval.
At this \(a\), (1) and (3) hold for every choice of the exceptional roots and model.
In particular a uniform bound for the right side of (3) attainable outside \(o(N)\) exceptional exponents on every sufficiently long such window in one fixed positive measure interval would give an unrestricted positive Mahler gap.
Indeed it would bound \(\log(N/(e+1))\), whereas the [prescribed-interval reduction](Yin_C_G0911_v1.md#window) supplies arbitrarily long windows of degree-preserving reciprocal units if the gap fails.
The existence of models satisfying that uniform bound remains open.

## Assessment history

### Decision angular-displacement

| Field | Value |
| --- | --- |
| date | 2026-12-10T10:16 |
| status | proved |
| reason | The normalized displacement, periodic-factor comparison and permitted exceptional exponents have been checked with arbitrary deletions. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Displacement after deleting angles](#displacement) | Displacement after deleting angles. |
| argument | [Projection and Fourier constants](#projection) | Projection and Fourier constants. |
| argument | [Periodic integer comparison models](#integer-models) | Periodic integer comparison models. |
| argument | [Exceptional indices on measure windows](#exceptional-exponents) | Exceptional indices on measure windows. |
| dependency | [Centered regular polygon identity](Yin_C_G0904_v240.md#polygon) | Centered regular polygon identity. |
| dependency | [Boundary lower bound for cyclotomic multiples](Yin_C_G0911_v6.md#powers) | Boundary lower bound for cyclotomic multiples. |
| dependency | [Positive interval reduction](Yin_C_G0911_v1.md#window) | Positive interval reduction. |
| review | [Independent review](../audits/reviews/Yin_R_G1142_v1.md#finding) | Verification of the fixed statement and the indicated arguments. |

## Current assessment

[Selected decision](#decision-angular-displacement)
