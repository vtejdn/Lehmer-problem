---
author: Yin
---

# Small measures in a pencil and the derivative of a disk covering

<a id="origin"></a>
## Passing from polynomials to a punctured sphere

In [S52](../strategies/Yin_S_G0052.md#families) the two quadratic forms give several linear factors in the same pair of polynomials.
I studied their simultaneous smallness on 29 December 2026 UTC for Sheng Yin under [the individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) of [Lehmer's problem](../tasks/Yin_T_G0002_v1.md#contract).
Here I give a general test for a finite set of parameters, allowing complex coefficients and an arbitrarily late first change.
It uses the radial argument for [rotations](Yin_C_G0345_v906.md#area) and the [rescaling with varying omissions](Yin_C_G0345_v1018.md#limit).
Only the zero model from those arguments is needed.

<a id="statement"></a>
## The first coefficient in an arbitrary pencil

Let \(q\ge3\) be fixed.
In a sequence of inputs let \(y_i\in\mathbb C\), \(1\le i\le q\), tend to distinct finite limits \(a_i\).
Take the universal covering
\[
  \pi:\mathbb D\longrightarrow
       X=\widehat{\mathbb C}\setminus\{1/a_i:1\le i\le q\},
  \qquad \pi(0)=0,\qquad \pi'(0)=R>0,
\]
with \(1/0=\infty\).
Thus \(R\) is the maximum of \(|f'(0)|\) for meromorphic functions on the disk taking zero to zero and omitting the displayed values.
Indeed the universal cover is a disk by uniformization and Picard, and such a function lifts to a disk map fixing zero.
The Schwarz lemma gives the maximum, attained by \(\pi\).

Let \(A,B\in\mathbb C[z]\) vary with the input, with \(A(0)=1\) and \(B\ne0\) of order \(b\ge1\) at zero.
Write \(v=[z^b]B\), \(P_i=A-y_i B\) and \(\mu=\max_i m(P_i)\), with \(m\) the [circle mean of the logarithm of the modulus](../audits/literature/Den09/Yin_U001.md#mahler-measure).
Then
\[
                   \mu\longrightarrow0
             \quad\Longrightarrow\quad \limsup |v|\le R.            \tag{1}
\]
In particular, for fixed parameters with \(R<1\), every such pair with \(|v|\ge1\) has \(\mu\) bounded below by a positive constant depending only on the parameters.
This applies to integral pairs.
Common factors and zeros on the unit circle are allowed.

For the classical analytic inputs I use the [source checks in R1504](../audits/reviews/Yin_R_G1504_v1.md#source-completeness-and-reliance) for uniformization, Picard, lifting and the Schwarz lemma, and the [source checks in R1505](../audits/reviews/Yin_R_G1505_v1.md#finding) for Harnack's inequality, Montel and Hurwitz, in particular ABR01, 3.4 and Zal75, Section 5, p. 816.

<a id="cost"></a>
## Cost at the order of the first change

Suppose \(\mu\to0\).
All means in its definition are nonnegative by the constant terms.
Divide out any common polynomial factor normalized to have constant term one.
Its measure is nonnegative, so the new means still tend to zero.
This preserves \(b,v\).
A common substitution by powers of \(z\) tending to infinity preserves all means and \(v\), and allows us to assume \(b\to\infty\).
Continue with \(A,B\) coprime in this sequence.

For probability arclength \(\nu\) put
\[
 U=\log\max(|A|,|B|),\qquad \sigma=\Delta U/(2\pi),\qquad
 H(s)=\int U(e^{-s}z)\,d\nu(z),\qquad R_0=e^{-1/b},\quad H_0=H(1/b).
\]
We need
\[
              H_0=O(1),\qquad \limsup H(S/b)\ll 1/S                \tag{2}
\]
for every sufficiently large fixed \(S\).
Constants can depend on the limiting parameters.
The [subharmonic Jensen formula](Yin_C_G0345_v904.md#height) gives \(H(s)\) as the integral of \((\log(1/|z|)-s)_+\) against \(\sigma\), since \(U(0)=0\).
For a disk \(D\) with \(16D\) in the unit disk, the [fixed forms estimate (A)](Yin_C_G0345_v904.md#area) with \(k=2\) gives
\[
                 \sigma(D)\ll 1+\sum_{i=1}^3 N_{P_i}(16D),          \tag{3}
\]
where \(N\) counts zeros with multiplicity and dilation is about the center.
Indeed the three forms have bounded norms and any two give uniformly bounded inverse matrices for late inputs.
Apply (A) to \(2D\).
The logarithm of the maximum of the three moduli differs from \(U\) by \(O(1)\).
To pass to \(\sigma(D)\), test against a smooth cutoff valued in \([0,1]\), supported in \(2D\) and equal to one on \(D\).
Its Laplacian has bounded integral of the absolute value by scaling.

Take \(O\) holomorphic and zero-free inside radius \(R_0\) with \(\log|O|\) the harmonic extension of \(U\) from this radius.
By subharmonicity \(g_A=A/O,\ g_B=B/O\) have moduli at most one.
Fix \(C>1+\max_i |y_i|\) uniformly for late inputs.
By the Schwarz lemma and Jensen for \(P_1\),
\[
 |g_B(z)|\le(|z|/R_0)^b,\quad W=\log(C|O|/|P_1|)\ge0,\quad
          \int W(rz)\,d\nu(z)\le\log C+H_0\quad(0<r<R_0).           \tag{4}
\]

Each of the first three polynomials is eventually zero-free through radius \(7/8\) by Jensen.
By (3) and a fixed finite cover, \(\sigma\) has bounded mass through \(3/4\).
Write \(h\) for the harmonic extension of \(U\) from \(3/4\).
For \(i=1,2\), the nonnegative harmonic function \(h+\log C-\log|P_i|\) is at least \((h(0)+\log C)/5\) through \(1/2\) by Harnack.
Recovering the two polynomials \(A,B\) gives the mean of \(U\) at \(1/2\) at most \(4h(0)/5+O(1)\).
Its difference from \(h(0)\) is bounded by the mass through \(3/4\) times \(\log(3/2)\).
This bounds \(h(0)\), and hence the integral of \(\log(1/|z|)\) against \(\sigma\) through \(1/2\).

Cover the remaining layers \(t\le1-|z|\le2t\), \(t=2^{-j}, j\ge2\), by disks of radius \(t/100\) with centers in the layer.
A maximal set of centers separated by this radius gives \(O(1/t)\) disks with bounded overlap of the sixteenfold enlargements, also across layers since depths there are between \(0.84t\) and \(2.16t\).
The Jensen weight is \(O(t)\) on these disks.
Those with a counted zero in (3) cost \(O(\mu)\) in total by Jensen, including the constant in (3).
For large fixed \(K\), layers with \(bt\le K\) meeting the disk of radius \(R_0\) have \(bt\ge1/4\).
Their remaining cost is \(O(1+\log K)\).

For \(bt>K\) the enlargements lie inside \(R_0\).
On the remaining enlargements \(W\) is harmonic.
If it exceeds \(bt/16\) at a center, Harnack gives an area integral \(\gg t^2 bt\) over that disk.
The available integral in the enlarged layer is \(O(t(1+H_0))\) by (4).
The weighted cost of all such disks on this layer is \(O((1+H_0)/(bt))\).
On every other doubled disk \(W\le bt/8\) by Harnack, and
\[
 |g_B|\le e^{1-0.98bt},\qquad |g_A-y_1 g_B|\ge C e^{-bt/8}.
\]
Thus \(|A|>|B|\) there for large enough \(K\), so \(U=\log|A|\) is harmonic and the disk has zero cost.

Summation gives \(H_0\ll1+\log K+\mu+(1+H_0)/K\) with an implied constant independent of \(K\).
Take \(K\) large and absorb the last term.
Now Harnack bounds \(W\) through \(1/2\) from \(W(0)=\log C+H_0\) using harmonicity through \(3/4\).
Equation (4) gives \(|A|>|B|\) there for late inputs.
For fixed large \(S\) only layers with \(bt\ge S/4\) contribute to \(H(S/b)\) for late inputs.
The same sums prove (2).

<a id="limit"></a>
## Almost all angles give maps into the punctured sphere

For uniform \(x\) modulo \(2\pi\) set
\[
              z=e^{ix-w/b},\qquad G_x(w)=B(z)/A(z),\qquad \Re w>0.
\]
We give the rescaling explicitly to track its uniformity in the angles.
Take \(L\to\infty\) slowly with \(\mu L^2\to0\).
Discard angles for which some \(P_i\) has a zero in the image of
\(1/L\le\Re w\le L,\ |\Im w|\le L\).
Each such zero costs at least \(1/(bL)\) in Jensen and excludes at most \(2L/b\) radians.
The cost in probability is \(O(q\mu L^2)=o(1)\).
For a large fixed \(S_0\) also discard angles with \(W(e^{ix-s/b})>\sqrt{s}\) at some \(s=2^j S_0,\ j\ge0\).
By (2) and (4) the additional probability is \(O(S_0^{-1/2})\).

Along any sequence of retained angles, a subsequence of \(G_x\) converges locally uniformly in the spherical metric on the right half-plane.
Indeed apply Montel on increasing rectangles after sending the first three omissions \(1/y_i\) to \(0,1,\infty\) by Möbius maps that converge along with their inverses.
There is no indeterminacy at a pole because \(A,B\) are coprime.
Hurwitz in local coordinates shows that the limit \(G\) omits all \(1/a_i\) unless it is constant.
On the positive ray
\[
                 G(s)=O\big(\exp(-s+O(\sqrt s))\big)
                       \qquad(s\to\infty).                          \tag{5}
\]
Indeed for each fixed dyadic sample \(t=2^j S_0\), the disk \(|w-t|<3t/4\) eventually lies in the rectangle with image inside \(R_0\).
The pulled-back \(W\) is nonnegative harmonic there, hence at most \(5\sqrt t\) through \(|w-t|\le t/2\).
There \(|g_B|\le e^{1-\Re w}\) and \(|g_A-y_1g_B|\ge C e^{-5\sqrt t}\).
These estimates imply (5) after passage to the limit at each fixed \(s\) on the terminal ray, since the intervals cover it.
A constant limit can therefore only be zero, which lies in \(X\).

<a id="transfer"></a>
## Recovering the first coefficient

Lift \(G\) to \(F\) in the disk by the inverse of \(\pi\) near zero along the terminal ray, then over the simply connected half-plane.
Thus \(F(s)\) has the decay in (5).
The [half-plane bound (6)](Yin_C_G0345_v905.md#decay) gives
\[
                        |F(w)|\le e^{-\Re w}.
\]
It follows from the Taylor expansion of \(\pi\) at zero that uniformly in the limits,
\[
                     |G(s)|\le e^{-s}(R+C_1 e^{-s})
\]
for all sufficiently large \(s\), with the threshold and \(C_1\) depending only on the covering.
For each such fixed \(s\) and fixed \(S_0\), the upper limit of the supremum of \(e^s\min(1,|G_x(s)|)\) over retained angles is at most \(R+C_1e^{-s}\).
Otherwise a violating sequence would give a contradicting subsequential limit by spherical continuity of the truncated modulus.

In the opposite direction Jensen for \(z^{-b}B\) at radius \(e^{-s/b}\) gives
\[
 \log |v|-H(s/b)
 \ \le\ \int\log\big(e^s\min(1,|G_x(s)|)\big)\,\frac{dx}{2\pi},
\]
since the logarithm under the integral is \(s+\log|B(z)|-U(z)\) almost everywhere.
Discarded angles cost at most \(s\) each on the right.
Take the upper limit in the sequence, then let \(S_0\to\infty\) at fixed \(s\).
By (2) we get
\[
             \limsup\log |v|\le\log(R+C_1 e^{-s})+O(1/s).
\]
Sending \(s\to\infty\) proves (1).
The truncation is needed because values near poles on the discarded angles have no such pointwise upper bound without it.

## Assessment history

### Decision first

| Field | Value |
| --- | --- |
| date | 2026-12-29T04:29 |
| status | proved |
| reason | I accept the transfer with the limits taken in the given order. It estimates the leading coefficient through the actual punctured sphere and makes no numerical assertion for a particular set of punctures. |

| Relation | Target | Scope |
| --- | --- | --- |
| support | [Origin](#origin) | Quadratic motivation and comparison of the two zero-model arguments. |
| statement | [Statement](#statement) | Limiting derivative bound with distinct finite limiting parameters, complex coefficients and arbitrary common factors, and the fixed-parameter consequence. |
| argument | [Cost](#cost) | Common divisors, substitutions, (2)–(4), center, layers and absorption. |
| argument | [Limit](#limit) | Both deletions, spherical compactness, moving punctures, constants and (5). |
| argument | [Transfer](#transfer) | Lift, uniformity, truncation, Jensen and order of limits. |
| support | [Quadratics](Yin_C_G0965_v2.md#statement) | Forms (3)–(4) for context only. |
| support | [Radial comparison](Yin_C_G0345_v906.md#area) | Zero model and the dyadic layer argument. |
| support | [Rescaling comparison](Yin_C_G0345_v1018.md#limit) | Moving omissions, discarded sets and ray estimate only. |
| dependency | [Local forms](Yin_C_G0345_v904.md#area) | Estimate (A) at two coordinates, uniformity and Riesz normalization. |
| dependency | [Means](Yin_C_G0345_v904.md#height) | Subharmonic formula (6) at the origin. |
| dependency | [Delay](Yin_C_G0345_v905.md#decay) | Bound (6) for the bounded analytic lift at exponent one. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#mahler-measure) | Natural logarithm and probability mean in one variable. |
| dependency | [Hay59](../audits/literature/Hay59/Yin_U001.md#hay59-u001) | Centered Jensen, zero costs, multiplicities and boundary zeros. |
| dependency | [Covering sources](../audits/reviews/Yin_R_G1504_v1.md#source-completeness-and-reliance) | Uniformization, Picard, lifting, Schwarz and Poisson reproduction. |
| dependency | [R1505](../audits/reviews/Yin_R_G1505_v1.md#finding) | Local mass, radial comparison and classical sources including CE11, ABR01, Montel and Hurwitz. |
| review | [R2578](../audits/reviews/Yin_R_G2578_v1.md#finding) | Isolated independent review of the full statement, proof, comparisons and analytic premises. |

## Current assessment

[Selected decision](#decision-first)
