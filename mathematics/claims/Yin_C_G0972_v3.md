---
author: Yin
---

# Sparse Taylor presentations over varying number fields

On 29 December 2026 UTC I developed this argument in draft D174 as a research delegate for Sheng Yin.
The main researcher proposed comparing embeddings at their first disagreement and using traces over the full field.
In the [rotation argument](../strategies/Yin_S_G0057.md#rotations) for [Lehmer's problem](../tasks/Yin_T_G0002_v1.md#contract), the coefficient field of the relation may vary.
Under the [individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns), I investigate whether the [integral presentation of a Taylor segment](Yin_C_G0147_v319.md#local) extends uniformly to fields of bounded degree.
The starting assumptions are a denominator with constant term one and a common bound for the joint logarithmic height at each embedding.

<a id="statement"></a>
## The field and a presentation of the segment

Fix integers \(D,N\ge1\) and a real \(H\ge0\).
Let \(K\subset\overline{\mathbb Q}\subset\mathbb C\) be any number field of degree \(d\le D\).
Take \(A,B\in\mathcal O_K[z]\) with \(A(0)=1\) and write
\[
   f=B/A=\sum_{j\ge0}c_jz^j,\qquad
   F=\mathbb Q(c_0,\ldots,c_N),\qquad r=e^{-1/N}.
\]
The series is formal and all its coefficients belong to \(\mathcal O_K\) by division at zero.
For each embedding \(\sigma\) of \(K\) into \(\mathbb C\), assume
\[
   H_\sigma=\int_{|z|=1}\log M_\sigma(z)\,d\nu(z)\le H,\qquad
   M_\sigma(z)=\max\{|A^\sigma(rz)|,|B^\sigma(rz)|\},                   \tag{1}
\]
where \(\nu\) is probability arclength, logarithms are natural and the embedding acts on coefficients.
The polynomials may have common zeros, and there is no degree restriction on them.

The fields \(F\) belong to a finite set depending only on \(D,H\).
There are polynomials \(P\in\mathcal O_F[z]\) and \(Q\in\mathbb Z[z]\) of degrees at most \(N\), allowing \(P=0\), with
\[
   Q(0)\ne0,\qquad BQ-AP\equiv0\pmod{z^{N+1}}.                        \tag{2}
\]
The number of nonzero terms of each polynomial is bounded in terms of \(D,H\) alone, and all their coefficients belong to a finite set of algebraic integers depending only on \(D,H\).
These conclusions concern the segment through exponent \(N\), inclusive.
For example, \(A=1,\ B=0\) allows arbitrary ambient fields of degree at most \(D\) while \(F=\mathbb Q\).

<a id="field"></a>
## Integral generators from the first unequal coefficients

Suppose \(\sigma,\tau\) first differ on the coefficients at index \(j\le N\).
The polynomial \(W=B^\sigma A^\tau-B^\tau A^\sigma=A^\sigma A^\tau(f^\sigma-f^\tau)\) starts with \((\sigma c_j-\tau c_j)z^j\).
Apply [Jensen's formula](../audits/literature/Hay59/Yin_U001.md#hay59-u001) to \(W(z)/z^j\) on the disk of radius \(r\), including the possibility of zeros on the circle.
The bound \(|W(rz)|\le2M_\sigma(z)M_\tau(z)\) gives
\[
    \log|\sigma c_j-\tau c_j|
        \le \log 2+H_\sigma+H_\tau+j/N\le \log 2+2H+1 .                \tag{3}
\]
This also applies at \(j=0\).

Set \(F_{-1}=\mathbb Q\) and \(F_j=F_{j-1}(c_j)\).
At each strict extension let
\[
    m_j=[F_j:F_{j-1}],\qquad
    x_j=m_j c_j-\operatorname{Tr}_{F_j/F_{j-1}}(c_j).
\]
Then \(F_j=F_{j-1}(x_j)\), and \(x_j\) is an algebraic integer.
We use the [characteristic-zero trace formula](Yin_C_G0944_v15.md#valuation), in which the images under all extending embeddings are counted once each.
For any embedding \(\rho\) of \(F_j\), the image \(\rho x_j\) is the sum of \(\rho c_j-\rho'c_j\) over the \(m_j\) embeddings \(\rho'\) agreeing with \(\rho\) on \(F_{j-1}\).
The summand for \(\rho'=\rho\) vanishes.
All others have first disagreement at \(j\), since \(c_j\) generates the extension and the earlier coefficients belong to \(F_{j-1}\).
Extending both embeddings to \(K\) gives (3) for every such pair.
Consequently all conjugates of \(x_j\) have modulus at most
\[
                       X=2D e^{2H+1}.
\]
Each \(x_j\) has degree at most \(D\), so there are at most \(\exp(O_D(1+H))\) possible values by [bounded-degree finiteness](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization).
Indeed, if its monic minimal polynomial has degree \(a\le D\), the integer coefficient of \(z^{a-k}\) is bounded in modulus by \(\binom ak X^k\).

The product of the strict extension degrees is \(s=[F:\mathbb Q]\le D\).
Thus at most \(\lfloor\log_2 D\rfloor\) such generators occur, and their ordered list determines \(F\).
The monomials \(\prod_j x_j^{u_j}\) with \(0\le u_j<m_j\) over the strict steps give a rational basis \(b_1,\ldots,b_s\) by successively taking power bases.
The empty list gives the basis \(1\).
Since \(\sum_j(m_j-1)\le\prod_j m_j-1\), every basis element has all conjugates of modulus at most \(X^{D-1}\).
The field and ordered basis together therefore admit at most \(\exp(O_D(1+H))\) choices, using a fixed order on these monomials.

<a id="trace"></a>
## Integer quotients from traces over the ambient field

The coefficients after index \(N\) may lie outside \(F\).
Take the trace on \(K\) and put
\[
    U=\prod_\sigma A^\sigma,\qquad
    V_i=\sum_\sigma \sigma(b_i)B^\sigma\prod_{\tau\ne\sigma}A^\tau,
    \qquad T_i=V_i/U .
\]
The polynomials \(U,V_i\) have integer coefficients since their algebraic integer coefficients are fixed by every automorphism of a normal closure of \(K\) over \(\mathbb Q\).
Here \(U(0)=1\) and \([z^j]T_i=\operatorname{Tr}_{K/\mathbb Q}(b_i c_j)\) for every \(j\ge0\).
On the rescaled circle we have
\[
   \max\{|U(rz)|,|V_i(rz)|\}\le D X^{D-1}\prod_\sigma M_\sigma(z).
\]
Thus the joint logarithmic height of each integer pair is at most
\[
          H_* = DH+\log D+(D-1)\log X .
\]

Apply [the local estimate (2) of C147 v319](Yin_C_G0147_v319.md#local) to the numerator \(V_i\) and denominator \(U\) at order \(N\).
The [review of the finite presentation](../audits/reviews/Yin_R_G2604_v1.md#finding) covers a nonzero denominator constant, common zeros and truncation at this radius.
For \(V_i=0\) take \(P_i=0,\ Q_i=1\) directly.
We obtain \(P_i,Q_i\in\mathbb Z[z]\) of degrees at most \(N\) with \(Q_i(0)\ne0\) and
\[
   T_i\equiv P_i/Q_i\pmod{z^{N+1}},\qquad
   |[z^j]P_i|,\ |[z^j]Q_i|\ll e^{H_*}.
\]
Each pair has its support in a set
\[
   \{g_i\cdot u : u\in\mathbb Z^{n_i},\ \|u\|_\infty\le R_i\},
   \qquad g_i\in\mathbb Z^{n_i},\qquad
   n_i,\log(2R_i)\ll e^{4H_*}.                                      \tag{4}
\]
Only exponents from \(0\) to \(N\) are used.

Let \(G=(\operatorname{Tr}_{K/\mathbb Q}(b_i b_k))_{i,k}\) and \(\Delta=\det G\).
This integer matrix is \([K:F]\) times the trace matrix on \(F\).
It is nonsingular because any \(0\ne y\in F\) pairs with \(y^{-1}\in F\) to give \(d\ne0\).
Set \(w_i=\sum_k b_k(\operatorname{adj}G)_{ki}\in\mathcal O_F\).
For \(c\in F\), multiplication by \(G\) sends its basis coordinates to the column of traces \(\operatorname{Tr}_{K/\mathbb Q}(b_i c)\).
It follows that \(\sum_i w_i T_i\equiv\Delta f\bmod z^{N+1}\).
The basis and the integer \([K:F]\le D\) determine all \(w_i,\Delta\).

Write \([\,\cdot\,]_{\le N}\) for truncation to degrees at most \(N\) and take
\[
   P=\left[\sum_i w_i P_i\prod_{k\ne i}Q_k\right]_{\le N},
   \qquad Q=\left[\Delta\prod_i Q_i\right]_{\le N}.
\]
This proves (2), since \(Q(0)=\Delta\prod_iQ_i(0)\ne0\).
The union of the supports of \(P,Q\) lies in the image of the product of the boxes in (4) under \((u_1,\ldots,u_s)\mapsto\sum_i g_i\cdot u_i\).
Each box in (4) has at most \(\exp(O(e^{8H_*}))\) vectors.
Each product uses at most \(D\) polynomial factors and the sum uses at most \(D\) products, so the number of terms in either polynomial is at most \(\exp(O_D(e^{8H_*}))\).
Even when exponents coincide, every coefficient is a sum of at most this many products of entries from finite lists of algebraic integers determined by \(D,H\).
Truncation preserves both bounds.

<a id="scale"></a>
## What remains variable at order \(LN\)

For fixed \(D,H\), all the Taylor segments in (1) can be specified by one choice from a finite list and at most \(O_D(e^{4H_*})\) integers in \(\{0,\ldots,N\}\).
The list is independent of \(N\).
To see this, use the [count of positions in C147 v319](Yin_C_G0147_v319.md#positions) for each trace pair.
Pad the boxes in (4) to a common dimension \(\lceil C e^{4H_*}\rceil\) and radius \(\lceil\exp(C e^{4H_*})\rceil\) for an absolute \(C\).
For each occupied exponent label one representing vector by the two integer coefficients and set all unused labels to zero.
The labels determine a rational basis of the span of the occupied vectors by taking the first independent vectors in a fixed order.
The values of the exponent map on this basis determine all occupied exponents by linearity.
Each value is in \(\{0,\ldots,N\}\).
The labels, the chosen field and its basis, and \([K:F]\) form the finite list of choices.
Given this choice, the value of \(N\) and the recorded exponents determine the segment by (2).
The box size and the bound on integer labels give at most
\[
        \exp\!\big(\exp(O_D(e^{8H_*}))\big)\,
                         (1+N)^{O_D(e^{4H_*})}                       \tag{5}
\]
distinct segments, including all choices of \(K\).

Now fix \(D,C_0\) and let \(L\ge1\) be an integer.
Replace \(N\) throughout by \(LN\), so the radius is \(e^{-1/(LN)}\), and assume \(H\le C_0\log(2L)\).
Then \(H_*\ll_{D,C_0}\log(2L)\).
For a constant \(a\) depending only on \(D,C_0\), the fields, bases, trace multipliers and integer labels above have at most \(\exp(\exp((2L)^a))\) joint choices.
At most \((2L)^a\) positions in \(\{0,\ldots,LN\}\) specify the rest.
In particular (2) uses at most \(\exp((2L)^a)\) terms in each polynomial, with a finite coefficient set depending only on \(L\) once \(D,C_0\) are fixed.
The positions cannot be omitted from this description, since \(A=1,\ B=z^m\) for \(0\le m\le LN\) gives \(LN+1\) distinct segments even at height zero.
The estimate requires (1) at the stated radius and supplies no relation among rotations of an arbitrary input.

## Assessment history

### Decision traces

| Field | Value |
| --- | --- |
| date | 2026-12-29T10:26 |
| status | proved |
| reason | I accept the sparse presentation and both counts. Centering at the first discrepancy gives finitely many field generators, and traces over the full field retain the prescribed Taylor segment. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All quantifiers, (1) and (2), varying fields, degrees, coefficient sets and the zero numerator. |
| argument | [Field](#field) | First discrepancy, (3), relative traces, integral generators, basis bounds and counts. |
| argument | [Trace](#trace) | Full-field traces, joint height, (4), adjugate reconstruction, truncation and collisions. |
| argument | [Scale](#scale) | Labels, positions, (5), bounds at order \(LN\), new radius and monomial example. |
| dependency | [Jensen](../audits/literature/Hay59/Yin_U001.md#hay59-u001) | Part I, §1.2, centered formula (1.2), sign and boundary zeros. |
| dependency | [Finiteness](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization) | Fixed-degree coefficient bound for comparison with the direct monic count. |
| dependency | [Trace formula](Yin_C_G0944_v15.md#valuation) | Characteristic-zero embedding extensions, multiplicities and nondegeneracy. |
| dependency | [Local presentation](Yin_C_G0147_v319.md#local) | Estimate (2) for the nonzero integer trace numerators at order \(N\) with denominator \(U\). |
| dependency | [Positions](Yin_C_G0147_v319.md#positions) | Padding, joint labels, rational span and encoding without generator bounds. |
| review | [R2635](../audits/reviews/Yin_R_G2635_v1.md#finding) | Isolated independent review of the field bound, integer presentations, simultaneous recovery and position counts. |

## Current assessment

[Selected decision](#decision-traces)
