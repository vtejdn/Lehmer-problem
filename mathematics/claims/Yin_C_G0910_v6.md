---
author: Yin
---

# Simultaneous resultants throughout growing power ranges with one denominator prime

<a id="range"></a>
## A vanishing archimedean measure with large resultants for every pair of distinct powers

Fix a prime \(q\), positive integers \(h_j\), and positive real numbers \(B_j\) tending to infinity.
There are monic reciprocal irreducible polynomials \(P_j\in\mathbb Z[1/q][z]\), of unbounded degree \(d_j\), with exactly one exterior root \(\lambda_j>1\), its inverse, and their remaining roots on the unit circle.
Every positive power of \(\lambda_j\) has degree \(d_j\).
Write \(\mu_j=\log\lambda_j\) and \(P_{j,[a]}(z)=\prod_{P_j(\alpha)=0}(z-\alpha^a)\).
Then \(\mu_j\to0\), the power sums of \(P_j\) equal the integer two at every index \(1\le k\le h_j\), and
\[
 \begin{split}
  d_j^{-1}\log|\operatorname{Res}(P_{j,[a]},P_{j,[b]})|
       &>B_j+\log(2/\mu_j^2)
        &&(1\le a<b\le\mu_j^{-2}),\\
  |\operatorname{disc}(P_{j,[a]})|&>1
        &&(1\le a\le\mu_j^{-2}).
 \end{split}                                                        \tag{1}
\]
All the powers in these inequalities belong to the same original polynomial.
The prescribed prime is a genuine denominator prime for its monic minimum.
Clearing denominators consequently adds at least \(\log q\) to its logarithmic Mahler measure.

In particular suppose a proof uses an interval \(0<u<v\), allows any fixed finite set of primes \(p\), and tests the pairs \((a,pa)\) for all exponents in \(u<a\mu_j<v\).
All these pairs eventually occur in (1).
At \(p\ne q\) the [Frobenius coefficient congruences](Yin_C_G0911_v1.md#digits) still hold in \(\mathbb Z_{(p)}\), since the coefficients are integral there and the residue field is \(\mathbb F_p\).
For \(b=pa\), the number \((1+v_p(a))\log p\) is at most \(\log b\).
Thus the excess over this number still diverges throughout these windows.
The [signed angular count inequality](Yin_C_G0911_v16.md#counts) and the [trace-quotient correction inequality](Yin_C_G0911_v15.md#correction) force respectively unbounded root-mean-square signed arc counts and unbounded integrated logarithmic error for every fixed linear degree budget on these window comparisons.
Indeed the two measures there are bounded by \(v\) and \(pv\).
These examples identify where a proof based on such windows needs arithmetic information beyond integrality at the primes used in the comparison.

<a id="frequency"></a>
## Positive logarithmic interaction between all distinct powers in a finite list

Fix an integer \(H\ge2\).
For each pair \(1\le a<b\le H\) choose a different prime \(r_{a,b}>H\).
Use the even probability density on \(\mathbb R/\mathbb Z\)
\[
 w(t)=1+\epsilon\sum_{1\le a<b\le H}
 \bigl(\cos(2\pi ar_{a,b}t)-\cos(2\pi br_{a,b}t)\bigr),
\]
where \(\epsilon>0\) is small enough that \(1/2\le w\le3/2\).
Each positive frequency in the support is divisible by exactly one of the chosen primes and belongs to its unique two-frequency block.
Write \(e(t)=\exp(2\pi it)\).
For independent \(t,s\) of density \(w\), the [Fourier calculation for the circle logarithm](Yin_C_G0910_v5.md#energy) gives, for each \(a<b\le H\),
\[
 \mathbb E\log|e(at)-e(bs)|
   =-\sum_{k\ge1}\widehat w(ak)\widehat w(bk)/k
   \ \ge\ \epsilon^2/(4r_{a,b})>0.                                  \tag{2}
\]
Indeed if both coefficients in a summand are nonzero, the chosen prime dividing \(ak\) divides \(k\), hence also \(bk\).
The two frequencies are distinct members of that prime's block, so their coefficients have opposite signs.
The summand with \(k=r_{a,b}\) gives the indicated contribution.

<a id="amplification"></a>
## Amplifying a fixed list while preserving a prescribed rational trace prefix

Let \(Q\in\mathbb Z[1/q][z]\) be fixed, monic, irreducible and reciprocal, with exactly one exterior root \(\tau>1\) and all other roots except \(\tau^{-1}\) on the unit circle.
Assume it has at least one root strictly on the upper semicircle.
Given fixed \(H\ge2\), \(T>0\) and a prefix length \(h\), there are such \(P\) of arbitrarily large degree \(d\) agreeing with \(Q\) in their first \(h\) power sums, with \(|m(P)-\log\tau|<1/d\), and with every normalized logarithmic resultant for the distinct powers \(1,\ldots,H\) greater than \(T\).
All their corresponding powered discriminants have absolute value greater than one.

Here are the details needed to extend the [two-block construction](Yin_C_G0910_v5.md#blocks) to the full list.
For \(m\) independent samples \(t_i\) from the density in (2), take \(F(y)=\prod_i(y-e(t_i))(y-e(-t_i))\).
The four sign choices from different indices have the same positive expectation in every mixed comparison.
The kernels have bounded second moments since their angular input densities are bounded and the squared logarithm is integrable.
Only \(O_H(m^3)\) pairs of terms sharing indices can have nonzero covariance.
The same-index mixed terms involve \(a\pm b\ne0\), and the distinct same-index discriminant terms involve \(2a\ne0\), so their absolute logarithms total \(o(m^2)\) in probability.
Consequently with probability tending to one, all mixed log resultants of the powered lists of \(F\) exceed \(c_Hm^2\), and all their log absolute discriminants exceed \(-C_Hm^2\).
The constants may depend arbitrarily on \(H\).

Take large primes \(L>H\), \(m=\lfloor\eta\log L\rfloor\) with \(C_H\eta<1\), and \(n=1+Lm H!\).
Put \(V=F(z^L)\), \(U=(z^n-e(\phi))(z^n-e(-\phi))\), and use the comparison polynomial \(QUV\).
The independent phase \(\phi\) is uniform on a small fixed interval avoiding the finitely many solutions of \(e(a\phi)=e(\pm b\phi)\) for distinct powers and \(e(2a\phi)=1\) for single powers.
Every power under consideration is coprime to both \(n\) and \(L\).
The mixed log resultants within \(V\) are \(L\) times those of the respective powered lists of \(F\), while its log discriminants are \(2Lm\log L+L\log|\operatorname{disc}F_{[a]}|\).
Within \(U\) the corresponding lower bounds are \(-O_H(n)\) and \(2n\log n-O_H(n)\).
The [coprime binomial identity and negative-part estimate](Yin_C_G0910_v5.md#blocks) give a total expected negative part \(O_{Q,H}(m+1)\) for comparisons between different blocks.
In particular, comparing a powered polygon from \(U\) to one from \(V\) gives a single circle difference since \(\gcd(n,L)=1\).
One of its arguments contains a nonzero integer multiple of \(t_i\), whose density is uniformly bounded.
For the fixed block \(Q\), all powers have full degree by the uniqueness of the largest modulus.
Their minima for distinct powers are distinct by their different largest moduli, so the fixed self-comparisons are nonzero.
With probability tending to one the cross losses are at most \(Lm\), and all required inequalities and simplicity conditions hold together.
As \(d=\deg Q+2n+2Lm\asymp_H Lm\), the normalized mixed log resultants exceed \(c'_H m\) for all sufficiently large \(L\), and the powered discriminants grow.

The first \(L-1\) coefficients after the constant of \(QUV\) agree with the Taylor coefficients of \(Q\), since \(n>L\).
By reciprocity these are also the leading coefficients after the monic one, and they determine the first \(L-1\) power sums.
In the trace polynomial for \(QUV\), fix the corresponding \(L-1\) leading coefficients after the monic one, which lie in \(\mathbb Z[1/q]\) by the triangular change of coefficients.
Choose \(L>h\) and make the [one-prime rational perturbation](Yin_C_G0910_v5.md#arithmetic) in the remaining real coefficients, passing to the constant coefficient last with negative \(q\)-adic valuation coprime to the trace degree.
The single-slope argument there allows the fixed coefficients to have any finite denominators supported at \(q\).
It proves trace irreducibility, and a compact real embedding makes the quadratic lift irreducible.
The open conditions on the roots, resultants, discriminants and measure persist.
This proves the fixed-list assertion with arbitrarily large \(d\).

<a id="seed"></a>
## Choosing a small initial measure before specifying the range of powers

Let \(C_\ell\) be the monic integer polynomial defined for \(\ell\ge1\) by \(C_\ell(z+z^{-1})=z^\ell+z^{-\ell}\).
For stage \(j\) choose \(\ell>\max(1,h_j)\) and consider the monic trace polynomial
\[
         (x-2)C_\ell(x)-q^{-J}.
\]
Before the perturbation its roots are \(2\) and \(\ell\) distinct points strictly between \(-2\) and \(2\).
The derivative at 2 is \(C_\ell(2)=2\).
For sufficiently large \(J\) its roots are simple and real, one just above two and all others strictly inside the interval.
Choose \(J\) coprime to \(\ell+1\).
The constant has valuation \(-J\) and the other coefficients are integers, so the same valuation and real-embedding arguments give an irreducible reciprocal lift \(Q\).
Its logarithmic measure \(\mu_0>0\) can be made smaller than \(1/j\).
The unperturbed lift is \((z-1)^2(z^{2\ell}+1)\), and the perturbation subtracts \(q^{-J}z^{\ell+1}\).
Hence at the first \(h_j\) indices the power sums of \(Q\) equal two.

Now freeze \(H=\lceil4/\mu_0^2\rceil\) and \(T=B_j+\log(2H)\).
Apply the preceding fixed-list assertion to \(Q,H,T,h_j\), making \(1/d<\mu_0/2\) and \(d>j\).
It follows that \(\mu_0/2<\mu_j<3\mu_0/2\) and \(\mu_j^{-2}<H\).
These choices prove (1) with the final, actual measure on its right and in its exponent range.
All powers retain degree by the unique largest modulus, and the irreducible minimum has a genuine \(q\)-denominator by the negative valuation in its trace polynomial.

## Assessment history

### Decision near-zero-power-resultants

| Field | Value |
| --- | --- |
| date | 2026-12-10T17:30 |
| status | proved |
| reason | The fixed-list amplification from small trace seeds proves the simultaneous inequalities on all powers in the range determined by the final measure with a single genuine denominator prime. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Power ranges at the final measure](#range) | Power ranges at the final measure. |
| argument | [Frequency blocks](#frequency) | Frequency blocks. |
| argument | [Simultaneous amplification](#amplification) | Simultaneous amplification. |
| argument | [Small trace seed](#seed) | Small trace seed. |
| dependency | [Circle logarithm and sampling](Yin_C_G0910_v5.md#energy) | Circle logarithm and sampling. |
| dependency | [Polygon blocks](Yin_C_G0910_v5.md#blocks) | Polygon blocks. |
| dependency | [One-prime perturbation](Yin_C_G0910_v5.md#arithmetic) | One-prime perturbation. |
| dependency | [Signed arc inequality](Yin_C_G0911_v16.md#counts) | Signed arc inequality. |
| dependency | [Correction inequality](Yin_C_G0911_v15.md#correction) | Correction inequality. |
| dependency | [Local coefficient congruence](Yin_C_G0911_v1.md#digits) | Local coefficient congruence. |
| review | [Independent review of simultaneous power ranges](../audits/reviews/Yin_R_G1241_v1.md#finding) | Independent review of simultaneous power ranges. |

## Current assessment

[Selected decision](#decision-near-zero-power-resultants)
