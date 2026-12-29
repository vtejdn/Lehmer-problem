---
author: Yin
---

# Rational parameters at one ordinary endpoint of a cyclic trace

<a id="statement"></a>
## An exact test with prescribed exceptional parameter

On 29 December 2026 UTC I investigated [the trace construction](../strategies/Yin_S_G0061.md#cycle) for Sheng Yin under [the individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) of [Lehmer's problem](../tasks/Yin_T_G0002_v1.md#contract).
The [inversion with strict bounds](Yin_C_G0985_v4.md#statement) introduces a field extension.
We can keep all the parameters rational by placing one of the ordinary parameters at an endpoint.
A sign test then distinguishes the presence of disk roots, even for targets with positive value at one.

Use the [trace](Yin_C_G0985_v1.md#product)
\[
                 P=\operatorname{tr}\prod_{i=0}^{n-1} L(a_i,z),
            \qquad L(a,z)=\begin{pmatrix}1&az\\a&z\end{pmatrix}
\]
in increasing order, with \(n\ge2\) of either parity.
Fix \(1\le d<n\), \(a_0=t\) real with \(|t|>1\), \(a_{n-d}=e\in\{-1,1\}\) and all remaining parameters real with \(|a_i|<1\).
Let \(R_j U=z^jU(1/z)\).
Use the [total Mahler measure](../audits/literature/Den09/Yin_U001.md#mahler-measure) \(M\), its natural logarithm \(m\), and call a real polynomial stable when it has no zero on the closed unit disk.

The lists at these fixed \(n,d,t,e\) are in bijection with pairs of stable polynomials \(A,B\) with constant terms one and \(\deg A<n-d,\ \deg B<d\), preserving the generated field over \(\mathbb Q(t)\).
The trace is
\[
           P=Q+R_n Q,\qquad Q=A(B+etR_d B).                          \tag{1}
\]
Every such trace is monic reciprocal of degree \(n\), with at most \(d\) open disk roots counted with multiplicities and
\[
               M(Q)=|t|,\qquad m(P)\le\operatorname{arcosh}|t|.
\]
It has exactly \(d\) such roots if and only if
\[
                  -Q(\xi)/(\xi P'(\xi))>0
                \quad\text{at every circle root }\xi\text{ of }P,     \tag{2}
\]
requiring those roots to be simple.
When the trace has at least one circle root the measure inequality is strict.

Conversely, let \(P\) be any monic real reciprocal polynomial of degree \(n\) with exactly \(d\ge1\) open disk roots and at least one circle root, all its circle roots simple.
For any prescribed \(t\) the necessary and sufficient conditions for such a list with this \(d\) and fixed \(e\) are
\[
            |t|>\cosh m(P),\qquad \operatorname{sgn}(et)=\operatorname{sgn}P(1).
                                                                         \tag{3}
\]
For \(P,t\) over a subfield \(K\subset\mathbb R\), lists over \(K\) are dense among these lists with this same \(P,t,d,e\).

<a id="split"></a>
## Cutting the product at the endpoint

For \(\ell\ge0\), every stable polynomial \(D_\ell\) of degree at most \(\ell\) with \(D_\ell(0)=1\) has a unique representation by the recursion
\[
          D_0=1,\qquad D_j=D_{j-1}+e u_j R_j D_{j-1},\qquad |u_j|<1 .
                                                                         \tag{4}
\]
Indeed the forward step preserves stability by the bound \(|R_j D_{j-1}/D_{j-1}|\le1\) on the disk from its boundary values.
For the reverse step \(b=[z^j]D_j=e u_j\) has modulus below one, either by degree drop or by the product of the moduli of the roots.
Then
\[
                    D_{j-1}=(D_j-bR_jD_j)/(1-b^2)
\]
has degree at most \(j-1\), constant term one and is stable by the same boundary argument.
Thus both directions are continuous and use only field operations.

The factor \(L(e,z)\) splits as a column \((1,e)^\top\) times a row \((1,ez)\).
For the column, applying \(L(u_j,z)\) on the left carries
\[
                (D_{j-1},eR_{j-1}D_{j-1})^\top
                      \longmapsto (D_j,eR_jD_j)^\top .
\]
For the row, right multiplication carries
\[
                (D_{j-1},eR_jD_{j-1})
                     \longmapsto (D_j,eR_{j+1}D_j).
\]
Reading the parameters \(a_{n-d-1},\ldots,a_1\) into the column and \(a_{n-d+1},\ldots,a_{n-1}\) into the row therefore gives
\[
            \prod_{i=1}^{n-1}L(a_i,z)
                  =\binom{A}{e R_{n-d-1}A}\begin{pmatrix}B&eR_d B\end{pmatrix}.
\]
Taking the trace after multiplication by \(L(t,z)\) proves (1).

The polynomial \(H=B+etR_d B\) has degree \(d\), constant term one and leading coefficient \(et\).
Its reversal \(R_d B+et B\) is stable by the strict inequality \(|t|>1\).
Thus all \(d\) roots of \(H\) are in the open disk and \(Q\) has no circle root.
This gives \(M(Q)=|t|\).
The [minimum for a summand](Yin_C_G0980_v2.md#minimum) gives the bound on \(m(P)\).
For \(m(P)>0\) the [unique minimizer](Yin_C_G0980_v2.md#equality) contains every circle root of \(P\), so here equality is impossible if any such root occurs.
For \(m(P)=0\) strict inequality is automatic.
The [signed count](Yin_C_G0980_v2.md#crossing) gives the root bound and (2).
Finally
\[
                         P(1)=2(1+et)A(1)B(1),
\]
where both stable polynomials are positive at one by continuity from zero.
This proves necessity in (3).

<a id="density"></a>
## Prescribing a target with simple circle roots

The [prescribed measure representation](Yin_C_G0980_v2.md#rational) constructs \(A,B\) in (1) at \(\lambda=|t|\) and \(-\sigma\lambda=et\), the sign being forced by (3).
It proves existence over the reals.
To see the density assertion explicitly, start at any such pair and use the onto linear map of that argument
\[
             A\longmapsto HA+(R_d H)(R_{n-d}A),\qquad \deg A<n-d .
\]
It is onto the space fixed by \(R_n\) since \(H,R_d H\) are coprime and \(n-2d\ge1\).
Keep a full rank minor nonzero and approximate the intermediate coefficients of \(H\) and the free coordinates of \(A\) over \(K\).
Always keep \(H(0)=1\) and the leading coefficient \(et\).
Solving for the remaining entries keeps the image equal to \(P\) and forces \(A(0)=1\).
The strict root conditions persist in a sufficiently small neighborhood.
Recover
\[
                     B=\frac{H-etR_d H}{1-t^2}
\]
over \(K\), still stable by continuity and of degree less than \(d\).
The continuous reconstruction (4) proves the density.

<a id="test"></a>
## A rational formulation of the full question

The [infimum for Lehmer's problem](../tasks/Yin_T_G0002_v1.md#contract) is one if and only if for every integer \(s\ge1\) such a list exists with
\[
          t=-1-1/s,\quad a_i\in\mathbb Q,\quad n\ge2d+3,\quad
          P\in\mathbb Z[z],\qquad\text{condition (2)}.                \tag{5}
\]
One may additionally require \(n\) to be an odd prime.
The sign \(e\) is free.
The implication from (5) follows from the root count and the measure bound, since \(d\ge1\).
In the other direction the [reduction to a reciprocal target](Yin_C_G0980_v2.md#gap) gives a monic reciprocal \(P_1\) in \(\mathbb Z[z]\) with simple circle roots, no roots of unity and
\[
                     0<m(P_1)<\operatorname{arcosh}|t| .
\]
Choose any odd prime \(n\ge\deg P_1+3\) and set \(P(z)=P_1(z)(1+z+\cdots+z^{n-\deg P_1})\).
The new roots are simple roots of unity, disjoint from those of \(P_1\).
The measure and number \(d\) of disk roots are unchanged, and (3) after choice of sign gives (5) over \(\mathbb Q\).

Here the product of the reduced denominators of the individual parameters is always a multiple of \(s\) and clears \(Q\), by multiaffinity of (4) and (1).
The least denominator of \(Q\) itself is a multiple of \(s\) by [the primitive product argument](Yin_C_G0980_v2.md#gap) applied to \(A,H\).
The reformulation does not impose coprimality of the denominators or integrality of separate sums over the dihedral group.
It leaves the existence question in (5) open.

## Assessment history

### Decision cut

| Field | Value |
| --- | --- |
| date | 2026-12-29T17:35 |
| status | proved |
| reason | I accept the representation over the target field, with the endpoint and the test for the full count of disk roots. The prime length can be supplied by simple cyclotomic padding. The equivalence does not require separate orbit sums to be integral. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All lengths and positions, both signs, ordered lists, field equality, (1)–(3), strictness density and the equivalence in (5) with its denominator assertions. |
| argument | [Split](#split) | Both directions of (4), trace, measure, multiplicities and sign necessity. |
| argument | [Density](#density) | Existence and approximation at every solution with the data fixed over a real subfield. |
| argument | [Test](#test) | Both implications for every positive integer, optional odd prime length and both denominator assertions. |
| support | [Product](Yin_C_G0985_v1.md#product) | Ordered trace convention only. |
| support | [Congruences](Yin_C_G0985_v1.md#reflection) | Comparison with coprimality and integrality of individual dihedral sums. |
| support | [Prime obstruction](Yin_C_G0985_v1.md#prime) | Additional hypotheses absent from (5). |
| support | [Grouped sums](Yin_C_G0985_v1.md#remaining) | Distinction between integral trace and separate orbit conditions. |
| support | [Strict inversion](Yin_C_G0985_v4.md#statement) | Comparison with the parameter range and extension bound. |
| support | [Field](Yin_C_G0985_v4.md#field) | Meaning of the possible extension and base field criterion. |
| dependency | [Minimum](Yin_C_G0980_v2.md#minimum) | Real monic reciprocal targets and shorter real summands. |
| dependency | [Measure bound](Yin_C_G0980_v2.md#bound) | Stable factors, boundary identity and logarithmic comparison. |
| dependency | [Equality](Yin_C_G0980_v2.md#equality) | Positive measure minimizer and its circle zeros with multiplicity. |
| dependency | [Crossing](Yin_C_G0980_v2.md#crossing) | Signed count and equality criterion (5)–(7) for arbitrary contacts. |
| dependency | [Representation](Yin_C_G0980_v2.md#rational) | Ray, sign and rank for any prescribed value above the minimum with simple nonempty circle set. |
| dependency | [Reduction](Yin_C_G0980_v2.md#gap) | Small positive measure, reciprocal pairing and primitive denominator product. |
| dependency | [Local signs](Yin_C_G0961_v1.md#crossings) | Local odd and even contact counts only. |
| support | [Den09](../audits/literature/Den09/Yin_U001.md#mahler-measure) | Total root product and natural logarithm including circle zeros. |
| support | [Hay59](../audits/literature/Hay59/Yin_U001.md#hay59-u001) | Centered Jensen formula and boundary integrability in the summand bound. |
| review | [R2714](../audits/reviews/Yin_R_G2714_v1.md#finding) | Independent check of the split, strict signs, density, coefficient fields, reduction and both implications of (5). |

## Current assessment

[Selected decision](#decision-cut)
