---
author: Yin
---

# Dyadic congruences for arbitrary sets of exponents

<a id="origin"></a>
## Which congruences can a nonconsecutive choice satisfy?

I developed this construction in draft D131 for Sheng Yin as a research delegate on 29 December 2026 UTC in [S50](../strategies/Yin_S_G0050.md#tests) under [the individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) of [Lehmer's problem](../tasks/Yin_T_G0002_v1.md#contract).
The main agent proposed replacing the consecutive exponents of [the trace construction](Yin_C_G0964_v1.md#statement) by a nonempty set \(J\subseteq[1,B_0]\) with \(B_0=o(q)\).
The question is whether such sets can pass [the dyadic resultant congruences](Yin_C_G0964_v3.md#linear) simultaneously through precision \(a+2\) at every \(1\le a<r\), as well as [the test at one](Yin_C_G0964_v2.md#statement) through any fixed precision.
Both tests admit a common choice, even at a precision growing linearly in \(r\) at one.

<a id="statement"></a>
## Simultaneous congruences

Take \(q=2^r\) and \(n=\lfloor r/22\rfloor\ge32\).
There exists a set
\[
 J\subseteq[1,2^{19n}],\qquad |J|=8n\,2^{12n},\qquad
 v_2(j)=2n\quad(j\in J)
\]
with the following property for every even \(k\ge4\).
Put \(D=q^k-1\), \(B(U)=\prod_{j\in J}(1-2U^j)\) and \(F(X)=X^DB(X^{-q})+B(X^q)\).
Use the [trace selection and lift](Yin_C_G0964_v1.md#lift) to define \(Q\).
Then
\[
 \operatorname{Res}(Q,1+X^{2^b})\equiv1\pmod{2^{2b+2}}
      \quad(1\le b<r+2n),\qquad
 Q(1)\equiv1\pmod{2^{2n+1}}.                                         \tag{1}
\]
In particular \(2^{19n}=o(q)\).
The lift and [conditional measure bounds](Yin_C_G0964_v1.md#statement) apply with \(s=\sum_{j\in J}j\) and with the number of factors replaced by \(|J|\).
Indeed \(4s\le4\cdot 2^{38n}<q^{k-1}-2\), and the [torsion count](Yin_C_G0964_v1.md#torsion) uses the same period \(D\) and two polynomials of degree \(2s\).
In the [upper bound](Yin_C_G0964_v1.md#upper) each factor of either reciprocal product is bounded in absolute value at \(z\) by \(3\max(1,|z|)^j\), and the two products still have disjoint zero sets.
Rational descent would still imply \(0<m(Q)<2|J|\log(3)/q\).
All the resultants in (1) would equal one if \(Q\) descended.
Indeed \(2^{r+2n}\) divides \(qj\) for each index, and \(r+2n<rk\), so at a root \(\zeta\) of \(1+X^{2^b}\) the parent takes the value \((-1)^{|J|}(1+\zeta^{-1})\).
The [resultant argument of C964 v3](Yin_C_G0964_v3.md#statement) then gives the necessity also for the extra levels.
The congruences do not establish the exact equalities needed for descent.

<a id="digits"></a>
## All available linear precisions

Write
\[
 K=12n,\quad L=K+1,\quad A=15n,\quad H=2n,\quad m=19n,\quad B_0=2^m.
\]
For \(b\ge0\) define
\[
 \epsilon_b(u)=\lfloor u/2^b\rfloor\bmod 2\ \in\{0,1\},\qquad
 c_\ell=\frac{2^{\ell-1}}{\ell},\qquad
 f_b(j)=\sum_{\ell\ge1} c_\ell\epsilon_b(\ell j),\qquad
 S_b=\sum_{j\in J}f_b(j).
\]
All series converge in \(\mathbb Z_2\).
We have
\[
 \sum_{\ell\ge1} c_\ell=-\tfrac12\log(-1)=0,\qquad
 v_2(c_\ell)\ge r\quad(\ell\ge 2L).                                    \tag{2}
\]
Indeed \(\ell-1-\log_2\ell\) increases for \(\ell\ge2\) and at \(2L\) exceeds \(22n+21\) for \(n\ge32\).

Write \(R_b=\operatorname{Res}(Q,1+X^{2^b})\).
The [linear calculation of C964 v3](Yin_C_G0964_v3.md#linear) yields
\[
             \frac{\log R_b}{2^b(q-1)}\equiv-4S_b\pmod{2^{b+2}}
                    \quad(1\le b<r+H).                                \tag{3}
\]
Here the logarithm is 2-adic.
To include the extra levels, write \(q'=q2^H\), \(J'=\{j/2^H:j\in J\}\) and \(\widetilde B(U)=\prod_{i\in J'}(1-2U^i)\).
Then \(B(U^q)=\widetilde B(U^{q'})\).
Use the lifts \(-u_t\) and trace set \(T\) of C964 v3.
Since \(u_t^{q^k}\equiv t\bmod 2^{rk+1}\) and \(u_t^{q'}\equiv t^{q'}\bmod 2^{r+H+1}\), we have
\[
          u_t/t\equiv\widetilde B(t^{-q'})/\widetilde B(t^{q'})
                                      \pmod{2^{r+H+2}}.
\]
The logarithm and paired error estimates through (4) of C964 v3 now apply with \(P=q'/2^b\) even and with the period \(M=q-1\) unchanged.

The [power sum proof](Yin_C_G0964_v3.md#moments) gives a useful extension.
For \(1\le p\le r(k-1)\) and \(|e|2^{p-1}<q^2-1\),
\[
       \sum_{t\in T}t^e-\sum_{t\in\mu_M\setminus\{1\}}t^e
                         \equiv -q\pmod{2^p}.
\]
Indeed for \(e>0\) the lifted logarithmic derivative there gives \(M\mathbf1_{M\mid e}-(q+1)\), whereas the second sum is \(M\mathbf1_{M\mid e}-1\).
The squaring argument uses only the displayed exponent bound.
Inversion handles \(e<0\), and at zero the difference is \(q^{k-1}-q\).
Thus for Laurent polynomials vanishing at one the discrepancy cancels, even when \(p>r\).

For each \(\ell\) with \(v_2(2c_\ell)<b+2\) put \(p=b+2-v_2(2c_\ell)\), so \(1\le p\le b+1\le r+H\le r(k-1)\).
Since \(\ell\le 2^{v_2(2c_\ell)}\) by \(\ell^2\le2^\ell\) for \(\ell\ge4\) and direct checking below four, the exponents satisfy
\[
 |e|2^{p-1}\le P\ell (B_0/2^H)\,2^{p-1}
                       \le 2q B_0<q^2-1 .
\]
The Laurent polynomial \(\frac{z}{1+z}(z^{-P\ell i}-z^{P\ell i})\) for \(i=j/2^H\) vanishes at one, as required.
Only \(\ell<3L\) can be retained, since \(\ell-1-\log_2\ell\ge r+H\) for \(\ell\ge3L\).
Thus \(\ell j<3L B_0<q-1\), and \(P\ell i=q\ell j/2^b\).
Consequently \(\lfloor q\ell j/(2^b(q-1))\rfloor=\lfloor \ell j/2^b\rfloor\), since the extra term is smaller than \(2^{-b}\).
The difference of the sign from one in (5) of C964 v3 is \(-2\epsilon_b(\ell j)\), proving (3).
In particular it suffices to obtain
\[
                           S_b\equiv0\pmod{2^b}\qquad(1\le b<r+H).     \tag{4}
\]
Indeed the product for \(R_b\) in C964 v3 gives \(R_b\equiv1\bmod4\), so the logarithm preserves the valuation of \(R_b-1\).

<a id="pairs"></a>
## Pairs on either side of one threshold

For each \(A<a\le m\) write \(x_a=2^a/L\).
For \(a<m\) take the least odd integer \(P_a\ge 2x_a/2^A\).
Take \(P_m\) least subject to the same lower bound and
\[
                       \sum_{a=A+1}^m P_a\equiv0\pmod{2^{A-K}}.         \tag{5}
\]
It is odd since \(m-A=4n\) is even and the preceding \(4n-1\) integers are odd.
Set \(y_a=2^AP_a-x_a\).
Thus \(x_a\le y_a<x_a+2^{A+1}\) for \(a<m\) and \(x_m\le y_m<x_m+2^{2A-K}\).

The \(2(m-A)\) centers \(x_a,y_a\) are distinct multiples of \(2^A/L\).
The \(x_a\) have even numerators in this scale and the \(y_a\) have odd numerators.
If \(y_a=y_d\) for \(a<d\), then \(x_d-x_a=2^A(P_d-P_a)\ge2^{A+1}\), impossible since \(y_a<x_a+2^{A+1}\) and \(y_d\ge x_d\).

Let \(\Delta=2^{K+H+1}=2^{14n+1}\).
For each \(a\), choose \(2^K\) pairs of the form
\[
                     (j,2^AP_a-j),\qquad v_2(j)=H,                    \tag{6}
\]
with the first component in \((x_a-\Delta,x_a)\).
There are exactly \(2^K\) admissible first components there and as many in \((x_a,x_a+\Delta)\), because the spacing is \(2^{H+1}\) and \(x_a\) is nonintegral.
Match these two lists bijectively.
A move replaces one pair by the pair at its matched point on the right, keeping the pair sum fixed.
The second component always has valuation \(H\) and lies within \(\Delta\) of \(y_a\).
The set \(J\) consists of both entries of all current pairs.

Here are bounds valid for all moves.
Since \(4L^2<2^n\) for \(n\ge32\), we have \(2L\Delta<2^A/L\).
The neighborhoods of the centers are disjoint and positive.
In particular all entries are distinct, even when some pairs have moved.
Also
\[
        j<x_m+2^{18n+1}<\frac{2^{m+1}}{2L-1}<B_0\qquad(j\in J).
\]
The middle inequality follows from \(2L(2L-1)<2^n\), and the first uses \(2A-K=18n\).
Thus for every \(b>m\) and \(\ell<2L\) the digit \(\epsilon_b(\ell j)\) is zero.
By (2), \(S_b\equiv0\bmod 2^r\) for every \(b>m\).
For \(b\ge r\), all digits with \(\ell<3L\) vanish because \(3LB_0<q\), giving \(S_b\equiv0\bmod 2^{r+H}\).

<a id="moves"></a>
## The triangular system

For \(b\ge A\), a digit \(\epsilon_b(\ell j)\) with \(1\le\ell<2L\) is constant on either side of each center in its neighborhood.
In fact \(\ell x_a,\ell y_a\) and every multiple of \(2^b\) are multiples of \(2^A/L\), while \(\ell\Delta<2^A/L\).
Hence a change can occur only if the product at the center is itself a multiple of \(2^b\).
Since \(L\) is odd, both \(2^{a-A}\) and \(LP_a-2^{a-A}\) are coprime to \(L\).
Only \(\ell=L\) can give a change.
For this multiplier
\[
                  Lx_a=2^a,\qquad Ly_a=2^A(LP_a-2^{a-A}),
\]
and the latter has valuation exactly \(A\).
Thus for \(b>A\) no movement of the second component changes any retained digit.
Moving the first across \(x_a\) takes the floor at level \(b=a\) from zero to one, and at \(A<b<a\) from \(2^{a-b}-1\) to \(2^{a-b}\).
For \(b>a\) the floor stays zero.
One move in group \(a\) therefore changes \(S_b\) modulo \(2^r\) by
\[
       \begin{cases}
            0,& b>a,\\
            2^K/L,& b=a,\\
           -2^K/L,& A<b<a .
       \end{cases}                                                     \tag{7}
\]

Before any moves each group has \(2^K\) pairs giving identical retained digits for each component at every \(b>A\).
Thus initially \(2^K\mid S_b\) for every \(b>A\), and (7) preserves this divisibility.
Process \(a=m,m-1,\ldots,A+1\) in that order.
Choose the number of moves in group \(a\) to be the least nonnegative residue of \(-L S_a/2^K\) modulo \(2^{a-K}\).
This is possible since \(2^{a-K}\le 2^{7n}<2^K\).
Each group is used once.
Equation (7) proves (4) at that level without changing any already solved congruence.

<a id="lower"></a>
## The lower digits and the remaining level

For \(0\le b<A\), each pair (6) multiplied by \(\ell\) has opposite residues modulo \(2^{b+1}\).
Put \(v=H+v_2(\ell)\).
The sum of their two digits at \(b\) is one if \(v<b\), two if \(v=b\), and zero if \(v>b\).
In particular all pairs make the same contribution to \(S_b\), which is therefore divisible by \(2^K\).
This proves (4) when \(b\le K\).
For \(K<b<A\), every \(\ell<2L\) gives \(v<b\), so the contribution per pair is zero modulo \(2^r\) by (2).
This proves (4) below \(A\).

Weighting these digit sums by \(2^b\) from \(b=0\) through \(A-1\) gives \(2^A\) if \(v<A\) and zero otherwise, by adding the two least nonnegative residues modulo \(2^A\).
For \(\ell<2L\) we always have \(v<A\), so (2) gives
\[
                       \sum_{b<A}2^b S_b\equiv0\pmod{2^{2A}}.
\]
Here the omitted coefficients are divisible by \(2^r\) and the extra \(2^A\) suffices since \(r>A\).
On the other hand
\[
 \sum_{b\ge0}2^b S_b
     =\sum_{j\in J}\sum_{\ell\ge1}c_\ell\ell j
     =-\sum_{j\in J}j=-2^{A+K}\sum_{a=A+1}^mP_a\equiv0\pmod{2^{2A}}
\]
by (5), using \(\sum_{\ell\ge1}2^{\ell-1}=-1\) in \(\mathbb Z_2\).
The double sum may be rearranged since \(b+v_2(c_\ell)\) tends to infinity outside finite sets of indices.
For \(b>A\), (4) already gives \(2^{2A}\mid 2^b S_b\) if \(b<r+H\), and for \(b\ge r+H\) we have \(2^{r+H}\mid S_b\).
Consequently \(2^A S_A\equiv0\bmod 2^{2A}\), as needed.
This proves the resultant congruences.

<a id="one"></a>
## The value at one

Use the [constant term calculation of C964 v2](Yin_C_G0964_v2.md#moments) with \(h=H+1\).
Its proof applies to a subset of \([1,B_0]\) because only the bound \(B_0\) on each index is needed to estimate the exponents at each weight.
Here \(h\le r\) and \(2^{h-1}B_0q=2^{21n}q<q^2-1\).
With
\[
 V(t)=\frac{B(t)+t B(t^{-1})}{1+t},\qquad
 H_u(t)=\frac{t^u+t^{1-u}}{1+t},
\]
we get \(\log Q(1)\equiv-[t^0]\log V(t)\bmod 2^{H+1}\).
Each nonempty \(I\subseteq J\) contributes \((-2)^{|I|}H_{\sum_{j\in I}j}(t)\) to \(V(t)-1\).

Take \(s\ge1\) factors \(H_{u_i}\) with \(u_i>0\) divisible by \(2^H\).
Put \(d=s-1\) and \(w=\lfloor\log_2\max(1,d)\rfloor\).
Then
\[
                 [t^0]\prod_{i=1}^s H_{u_i}(t)
                               \equiv-1\pmod{2^{H-w}}                 \tag{8}
\]
when \(w\le H\), with the corresponding valuation bound automatic if \(w>H\).
To see this, expand \((1+t)^{-s}\) at zero.
Choose \(t^{1-u_i}\) at indices \(i\in I\) and \(t^{u_i}\) elsewhere.
Put \(N=\sum_{i\in I}u_i-\sum_{i\notin I}u_i-|I|\).
Only choices with \(N\ge0\) contribute, and their terms are \((-1)^N\binom{N+d}{d}\).
We may replace \(N\) by \(-|I|\) in these terms modulo \(2^{H-w}\).
Indeed the parity agrees, and in the binomial addition formula the terms with positive lower index \(e\le d\) in \(\binom{N+|I|}{e}\) have valuation at least \(H-v_2(e)\), by multiplying by \(e\).
The empty choice has \(N<0\).
For \(1\le |I|\le d\) the new binomial coefficient vanishes, and the full choice has \(N\ge0\) and gives \((-1)^s\binom{-1}{d}=-1\).
This proves (8).

In the term \((-1)^{s-1}(V-1)^s/s\) of the logarithm the coefficient of each such product has valuation at least \(s-v_2(s)\).
Since \(s-v_2(s)-w\ge1\), (8) replaces every constant term by \(-1\) modulo the required precision after multiplication.
The inequality follows by checking \(s\le5\) and using \(s(s-1)\le2^{s-1}\) for \(s\ge6\).
As \(H_u(1)=1\), we conclude
\[
             [t^0]\log V(t)\equiv-\log V(1)
                         =-\log((-1)^{|J|})=0\pmod{2^{H+1}}.
\]
The [logarithm criterion of C964 v2](Yin_C_G0964_v2.md#roots) gives \(Q(1)\equiv\pm1\bmod 2^{H+1}\).
To determine the sign, the root product there gives
\[
 Q(1)\equiv 1-2\sum_{t\in T}\sum_{j\in J}
                          \bigl(H_{qj}(t)-t^{qj}\bigr)\pmod4 .
\]
The inner Laurent polynomials vanish at one and their exponents have absolute value at most \(qB_0<q^2-1\).
We may therefore sum on \(\mu_M\) instead modulo two.
There \(H_{qj}(t)-t^{qj}=H_j(t)-t^j\), whose only exponent divisible by \(M\) is zero, with coefficient \((-1)^{j-1}=-1\).
As \(|J|\) is even, \(Q(1)\equiv1\bmod4\), proving (1).

Thus any obstruction from these resultants must use information beyond (3) on the constructed sets, or a further test for rational descent.

## Assessment history

### Decision simultaneous

| Field | Value |
| --- | --- |
| date | 2026-12-29T03:20 |
| status | proved |
| reason | I accept the construction because the corrections at the upper levels preserve the pair sums, yielding the last congruence, and the constant term estimate treats the same set. These congruences leave the exact resultant identities to be tested. |

| Relation | Target | Scope |
| --- | --- | --- |
| support | [Question](#origin) | Simultaneous congruences for an index set without the initial interval restriction. |
| statement | [Congruences](#statement) | Existence of one set at each indicated exponent for every even extension degree, all precisions in (1), and the conditional measure bounds. |
| argument | [Weighted digits](#digits) | The extended power sum comparison, lift precision and formula (3) at all stated levels. |
| argument | [Pairs](#pairs) | Counts, separation, index range and upper digits. |
| argument | [Moves](#moves) | The triangular correction including the supply of pairs and independence of earlier solved levels. |
| argument | [Lower digits](#lower) | Complementary residues, weighted sum and the last necessary congruence. |
| argument | [Value at one](#one) | Reduction to a constant term, product congruence, denominators and sign. |
| dependency | [Construction](Yin_C_G0964_v1.md#statement) | Parameters and conditional conclusion for the corresponding product. |
| dependency | [Trace](Yin_C_G0964_v1.md#lift) | Unchanged selection and lift. |
| dependency | [Torsion](Yin_C_G0964_v1.md#torsion) | Period estimate and roots of unity after changing the support. |
| dependency | [Norm](Yin_C_G0964_v1.md#upper) | Product bound after changing the number and degrees of the binomials. |
| support | [Fixed precision](Yin_C_G0964_v2.md#statement) | Earlier question at one. |
| dependency | [Individual lifts](Yin_C_G0964_v2.md#roots) | Product at one, logarithm and choice of sign. |
| dependency | [Reduction](Yin_C_G0964_v2.md#moments) | Dependence on the largest index at each weight. |
| dependency | [Necessity](Yin_C_G0964_v3.md#statement) | Integer norms at the indicated primitive roots of unity. |
| dependency | [Power sums](Yin_C_G0964_v3.md#moments) | Retaining the extra multiple of the field size in the lifted comparison. |
| dependency | [Linear terms](Yin_C_G0964_v3.md#linear) | Paired error and finite sign calculation with the enlarged power of two. |
| review | [R2566](../audits/reviews/Yin_R_G2566_v1.md#finding) | Isolated independent review of the common set, all levels including the extra powers, the sign at one and the conditional estimates. |

## Current assessment

[Selected decision](#decision-simultaneous)
