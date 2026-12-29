---
author: Yin
---

# Counting real traces and bounding spectral projections on signed integer paths

<a id="origin"></a>
## The construction question

On 29 December 2026 UTC I proposed the [signed paths of S65](../strategies/Yin_S_G0065.md#inertia) as a strategy delegate for Sheng Yin under [the individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) of [Lehmer's problem](../tasks/Yin_T_G0002_v1.md#contract).
I used a symmetric pencil to count real traces, found a block with alternating signs and obtained path representations of the three examples below.
After selecting this construction, the coordinating researcher asked me to continue as a research delegate and test the positive lattice obstruction and the bounds on integral quotients.
The [weighted paths of S21](../strategies/Yin_S_G0021.md#construction) start with a positive inner product.
Here the form can be indefinite, so a count of the real crossings can leave room for nonreal traces.

<a id="statement"></a>
## The path and the three tests

Let \(J\) be tridiagonal of size \(n\ge1\) with
\[
 J_{ii}=a_i\in\mathbb Z,\qquad J_{i,i+1}=1,\qquad
 J_{i+1,i}=b_i\in\{-1,1\}.
\]
Put \(s_1=1,\ s_{i+1}=s_ib_i\) and \(S=\operatorname{diag}(s_1,\ldots,s_n)\), so \(J^\top S=SJ\).
The leading principal determinants of \(tI-J\) satisfy
\[
 Q_0=1,\qquad Q_1=t-a_1,\qquad
 Q_j=(t-a_j)Q_{j-1}-b_{j-1}Q_{j-2}\quad(2\le j\le n)
\]
by expansion in the last row.
Write \(Q=Q_n\) and call its roots the traces of the reciprocal polynomial
\[
 P(z)=z^nQ(z+z^{-1})=\prod_{Q(\lambda)=0}(z^2-\lambda z+1).
\]
Thus \(P\) is monic integral of degree \(2n\) with constant term one.
Use [total logarithmic Mahler measure](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization) \(\mu=m(P)\) with natural logarithms and \(M(P)=e^\mu\).

A trace in \([-2,2]\) contributes zero to \(\mu\), including either endpoint with its double lift.
Every other trace contributes the logarithm of the modulus of the unique exterior root of its quadratic.
Indeed the two roots are reciprocal, and the traces of points on the unit circle are exactly \([-2,2]\).
For a real trace of absolute value above two this logarithm is \(\operatorname{arcosh}(|\lambda|/2)\).
These contributions count multiplicity, including both members of a nonreal conjugate pair.

**Counting real traces.**
For real \(t\) with \(Q(t)\ne0\) let \(\nu(t)\) count the negative eigenvalues of \(S(tI-J)\) with multiplicity.
Take any mesh \(-2\le t_0<\cdots<t_k\le2\) of nonroots.
Then
\[
 V=\sum_{j=1}^k|\nu(t_j)-\nu(t_{j-1})|
 \ \le\ \#\{\text{distinct roots of odd multiplicity of }Q
                        \text{ in }(t_0,t_k)\}.                     \tag{1}
\]
If \(V\ge n-1\) and \(Q(2)<0<Q(2+\delta)\) for some \(\delta>0\), there are \(n-1\) simple interior traces and one simple trace in \((2,2+\delta)\).
In particular \(0<\mu<\operatorname{arcosh}(1+\delta/2)\).

**Cost of spectral projections.**
Suppose \(Q\) has simple roots and \(0<\mu\le1/2\).
Let \(\Pi_\lambda\) project onto the \(\lambda\)-eigenspace of \(J\) along the other eigenspaces over \(\mathbb C\).
For \(u,v\in\mathbb Z^n\) put \(r_\lambda=u^\top\Pi_\lambda v\).
If \(r_\lambda\ne0\) for some \(\lambda\notin[-2,2]\), then with an absolute implied constant
\[
 \sum_{Q(\lambda)=0}|r_\lambda|
 \ \gg\ L(\mu),\qquad
 L(\mu)=\mu^{-1/12}\log^{1/4}(2+1/\mu).                             \tag{2}
\]
This holds for either endpoint paired with itself and for the two endpoints paired together.
In particular \(\sum_\lambda 1/|Q'(\lambda)|\gg L(\mu)\).
If \(Q\) is irreducible over \(\mathbb Q\), every two nonzero integral vectors qualify.
No reality assumption on the spectrum is needed in (2).

**A polynomial controlling the signs.**
Suppose all traces are simple and real and \(|a_i|\le A\).
Take real eigenvectors \(x_\lambda\ne0\) and suppose \(g(t)=\sum_j g_jt^j\in\mathbb Z[t]\) satisfies
\[
          g(\lambda)x_\lambda^\top Sx_\lambda>0
                    \qquad\text{for every trace }\lambda .
\]
Then \(H=Sg(J)\) is positive definite, and with \(B=\sum_j|g_j|(A+2)^j\) we have
\[
 \begin{aligned}
 \mu>0&\ \Longrightarrow\ \mu\ge2^{-11}\exp(-8\pi B),\\
 0<\mu\le1/2&\ \Longrightarrow\ B\ge H_{11}\gg L(\mu).
 \end{aligned}                                                       \tag{3}
\]
In particular a fixed finite set of rational cuts avoiding the traces and separating the two signs, together with a fixed bound on the diagonal, precludes \(\mu\downarrow0\) through positive values.

<a id="inertia"></a>
## Changes of the negative index

The matrix \(K(t)=S(tI-J)\) is real symmetric.
By [finite symmetric spectral decomposition](../audits/literature/Bin22/Yin_U001.md#bin22-u001), its negative index is the largest dimension of a subspace on which its quadratic form is negative definite.
Indeed every larger subspace meets the nonnegative spectral subspace.
The index is therefore invariant under real invertible congruence and locally constant at nonsingular matrices, since both definite spectral subspaces retain their strict signs under sufficiently small perturbations.

For any eigenvalue, the first coordinate of an eigenvector determines all the others by the row equations, and the same holds from the last coordinate.
At a real root \(\lambda\) the kernel of \(K(\lambda)\) thus has dimension one.
In an orthonormal basis starting with a real unit kernel vector \(x\), write
\[
 K(t)=\begin{pmatrix}a(t)&w(t)^\top\\w(t)&D(t)\end{pmatrix}.
\]
Here \(a(\lambda)=0,\ w(\lambda)=0\), and \(D(\lambda)\) is invertible.
Near \(\lambda\), completing the square gives the direct sum of \(D(t)\) and the scalar
\[
 h(t)=a(t)-w(t)^\top D(t)^{-1}w(t).
\]
For \(n=1\) only the scalar \(a(t)\) occurs.
Since \(h(t)\det D(t)=\det(S)Q(t)\), the scalar changes sign precisely at a root of odd multiplicity.
The resulting jump of the index has absolute value one in that case and zero otherwise.
At a simple root \(h'(\lambda)=x^\top Sx\ne0\), so
\[
 \nu(\lambda+)-\nu(\lambda-)=-\operatorname{sgn}(x^\top Sx).
\]
Summing the jumps within each mesh interval proves (1).

The strict signs at \(2\) and \(2+\delta\) give an additional root by continuity.
Together with \(V\ge n-1\) this exhausts the degree and proves simplicity and the stated bound on \(\mu\).
Equality in (1) then forces all jumps in any one interval to have the same sign.
Conversely, for \(n-1\) simple traces in \((-2,2)\) and one in \((2,2+\delta)\), separating the interior traces by mesh points and taking endpoints \(-2,2\) gives \(V=n-1\).
The exterior signs follow from monicity and the root locations.

<a id="projections"></a>
## From the resolvent to a quotient with simple poles

For simple spectrum, let \(R(t)=u^\top(tI-J)^{-1}v\).
Then \(R=\sum_\lambda r_\lambda/(t-\lambda)\) and \(\sum_\lambda r_\lambda=u^\top v\).
Write \(\alpha_\lambda,\alpha_\lambda^{-1}\) for the roots of \(z^2-\lambda z+1\).
Logarithmic differentiation of \(z+z^{-1}-\lambda=(z-\alpha_\lambda)(z-\alpha_\lambda^{-1})/z\) gives
\[
 \begin{aligned}
 Y(z)&=(1-z^{-2})R(z+z^{-1})+\frac{u^\top v}{z}\\
 &=\sum_\lambda r_\lambda
       \left(\frac1{z-\alpha_\lambda}
                     +\frac1{z-\alpha_\lambda^{-1}}\right).
 \end{aligned}                                                       \tag{4}
\]
The adjugate formula for \(R\) gives \(Y=F/P\) with \(F\in\mathbb Z[z,z^{-1}]\).
Distinct traces have disjoint lifts.
At \(\lambda=\pm2\) the two fractions combine into a single simple pole when \(r_\lambda\ne0\).
Thus the sum of absolute residues is \(T=2\sum_\lambda|r_\lambda|\), and a nonzero weight outside \([-2,2]\) supplies a nonzero nontorsion pole.

Use the [partial fraction estimate in C986 v41, (7)](Yin_C_G0986_v41.md#scale) with probability arclength \(\sigma\).
Its proof applies to (4) because it only requires a sum of simple fractions with complex coefficients.
In fact for \(|\beta|\ge1\) the term \(c/(z-\beta)\) is \((-c/\beta)/(1-z/\beta)\), and for \(|\beta|<1\) it is \(z^{-1}c/(1-\beta z^{-1})\).
These are the two groups in that estimate, and the sum of the absolute values of their coefficients is at most \(T\).
It follows that \(\int |Y|^{1/2}\,d\sigma\ll\sqrt T\).
For \(W=(1+|Y|/T)^{-2}\) off the poles this gives
\[
 \Delta=\int-\log W\,d\sigma\ll1,\qquad
 \int W|Y|^2\,d\sigma\le T^2
\]
by \(\log(1+x)\ll\sqrt x\) for \(x\ge0\).
Since \(0<m(P)=\mu\le1/2\) and a nontorsion pole survives, [C986 v32, (5)](Yin_C_G0986_v32.md#individual) bounds the same energy below by an absolute positive multiple of \(L(\mu)^2e^{-2\Delta}\).
This proves (2) even for a reducible lift having roots of unity.

To check the endpoint assertions, use the complex bilinear form with matrix \(S\).
Eigenvectors \(x_\lambda\) for distinct traces are pairwise orthogonal for this form by \(J^\top S=SJ\).
They form a basis, so nondegeneracy gives \(x_\lambda^\top Sx_\lambda\ne0\) and
\[
            \Pi_\lambda=\frac{x_\lambda x_\lambda^\top S}
                                      {x_\lambda^\top Sx_\lambda}.
\]
Both endpoint coordinates are nonzero by the row equations.
Also \(((tI-J)^{-1})_{1n}=1/Q(t)\), since the cofactor deletes row \(n\) and column one and its sign cancels the \(n-1\) factors \(-1\) on the resulting triangular diagonal.
The residues in that entry are therefore \(1/Q'(\lambda)\).

If \(Q\) is irreducible, the rational span of \(v,Jv,J^2v,\ldots\) for \(v\ne0\) is the whole space.
Otherwise the restriction to this nonzero invariant subspace gives a proper factor of the characteristic polynomial over \(\mathbb Q\).
For \(u\ne0\) some \(u^\top J^jv\) is then nonzero, so the expansion at infinity shows that \(R\) is nonzero.
Its adjugate numerator has degree less than \(n\) and cannot vanish at any root of \(Q\).
Thus every trace has a nonzero weight, as required.

<a id="cuts"></a>
## Recovering a positive integral form

Under the real spectrum and sign assumptions of (3), the eigenbasis above is real and diagonalizes \(H=Sg(J)\) by congruence with positive diagonal entries \(g(\lambda)x_\lambda^\top Sx_\lambda\).
The matrix \(H\) is integral and symmetric, and \(J^\top H=HJ\).
The maximum absolute row sum of \(J\) is at most \(A+2\), so every diagonal entry of \(H\) is at most \(B\).
Thus \(J\) maps the integral lattice \(\mathbb Z^n\) with inner product \(u^\top Hv\) into itself, and the coordinate vectors span with squared lengths at most \(B\).
If \(\mu>0\), the operator norm in that inner product is \(\max_\lambda|\lambda|>2\).
By [C917 v221, (2) and its spanning consequence](Yin_C_G0917_v221.md#operator),
\[
 \mu\ge\operatorname{arcosh}\bigl(\max_\lambda|\lambda|/2\bigr)
                  \ge 2^{-11}e^{-8\pi B}.
\]
For \(0<\mu\le1/2\) use (2) here with \(u=Se_1\) and \(v=g(J)e_1\).
Each weight is positive because
\[
 r_\lambda=g(\lambda)
       \frac{(e_1^\top Sx_\lambda)^2}{x_\lambda^\top Sx_\lambda}>0.
\]
Their sum is \(H_{11}\), proving the second bound of (3).

Suppose a fixed finite set \(D\subset\mathbb Q\) avoids the traces and the sign of \(x_\lambda^\top Sx_\lambda\) is constant among the traces in each component of \(\mathbb R\setminus D\).
Assign either sign to empty components, write \(c=p_c/q_c\) in lowest terms with \(q_c>0\), and retain the cuts \(D'\subseteq D\) across which the assigned sign changes.
Choosing the overall sign to agree on the rightmost component gives
\[
 g(t)=\pm\prod_{c\in D'}(q_ct-p_c),\qquad
 B\le\prod_{c\in D}\bigl(q_c(A+2)+|p_c|\bigr).
\]
This covers the successful count (1) with a fixed rational mesh and the exterior sign test, by using all mesh points and \(2\) as cuts.
Indeed each occupied mesh interval has just one jump direction, and the sole exterior trace lies beyond the last cut.
More generally (3) allows any separators with bounded integral polynomial coefficients and bounded degree for bounded \(A\).
A bound on the number of cuts alone gives no such estimate on the coefficients in this construction.

<a id="block"></a>
## An alternating block with all traces in the interval

For \(m\ge2\) take \(s_i=(-1)^{i-1}\), \(b_i=-1\), and \(a_i=s_i d_i\) where \(d_1=d_m=1\) and all internal \(d_i=2\).
The trace polynomial is
\[
             Q_m(t)=t\,U_{m-1}(t/2),                                 \tag{5}
\]
where \(U_j\) is the Chebyshev polynomial of the second kind.
In fact let \(E\) have columns \(e_i-e_{i+1}\) for \(1\le i<m\).
Then \(SEE^\top\) has the prescribed diagonal and upper and lower entries \(-s_i,-s_{i+1}\) on edge \(i\).
Conjugate by diagonal signs starting with one and having consecutive ratios \(-s_i\) to obtain the prescribed \(J\).
For \(t\ne0\), eliminating either diagonal block in
\[
             \begin{pmatrix}tI_m&SE\\ E^\top&I_{m-1}\end{pmatrix}
\]
gives \(\det(tI_m-SEE^\top)=t\det(tI_{m-1}-E^\top SE)\), hence the identity holds as a polynomial.
The matrix \(E^\top SE\) is symmetric tridiagonal with zero diagonal and superdiagonal entries \(-s_{i+1}\) on edges \(i\).
The leading determinants of \(tI_{m-1}-E^\top SE\) start at \(1,t\) and satisfy \(C_{j+1}=tC_j-C_{j-1}\).
These are \(U_j(t/2)\), with \(C_j(2\cos\theta)=\sin((j+1)\theta)/\sin\theta\) for \(0<\theta<\pi\) by the same recurrence.
Thus the roots in (5) are zero and the \(m-1\) distinct values \(2\cos(k\pi/m)\), \(1\le k<m\).
Every such block has a lift of measure \(\mu=0\).
For even \(m\) zero has multiplicity two, so a construction using these blocks must check simplicity again after joining them to apply (2).

<a id="examples"></a>
## Three path representations

The following three lifts have respectively one, two and three exterior roots.
The last two illustrate why counting only real traces beyond the endpoints can underestimate the measure.

<a id="lehmer"></a>
### Degree ten

Take
\[
 a=(-1,1,-2,2,-1),\qquad b=(-1,1,-1,1),\qquad
 S=\operatorname{diag}(1,-1,-1,1,1).
\]
The recurrence gives
\[
 \begin{aligned}
 Q_1&=t+1,\qquad Q_2=t^2,\qquad Q_3=t^3+2t^2-t-1,\\
 Q_4&=t^4-4t^2+t+2,\qquad Q_5=t^5+t^4-5t^3-5t^2+4t+3.
 \end{aligned}
\]
The lift is the [degree-ten Lehmer polynomial in C147 v72](Yin_C_G0147_v72.md#lehmer),
\[
 z^{10}+z^9-z^7-z^6-z^5-z^4-z^3+z+1.
\]
At points where the preceding leading determinants are nonzero, successive completion of squares on \(K(t)\) gives pivots \(s_iQ_i(t)/Q_{i-1}(t)\), by taking ratios of leading determinants.
Substituting the displayed polynomials gives
\[
 \begin{array}{c|c|c|c}
 t&Q_5(t)&\text{pivot signs}&\nu(t)\\ \hline
 -2&-1&-,+,-,\ 2\times2\text{ block}&3\\
 -3/2&3/32&-,+,-,-,-&4\\
 -1/2&13/32&+,-,+,-,+&2\\
 2&-1&+,-,-,+,-&3\\
 203/100&1432699343/10^{10}&+,-,-,+,+&2
 \end{array}
\]
At \(-2\) one has \(Q_4=0\) and the remaining symmetric block after the first three pivots has determinant \(s_4s_5Q_5/Q_3=-1\), hence one negative eigenvalue.
The first four rows give \(V=1+2+1=4\), and the last row gives the exterior sign with \(\delta=3/100\).
All traces are therefore real, with precisely one above two.
In particular \(1<M(P)<6/5\) since \(203/100<6/5+5/6\).

<a id="nonreal"></a>
### Degrees eighteen and twenty-two

For degree eighteen take
\[
 a=(1,-2,2,-2,1,-1,0,1,-1),\qquad
 b=(-1,-1,-1,-1,1,1,1,1).
\]
The first five vertices give the alternating block (5).
Applying the recurrence through the last four vertices yields
\[
 Q_9=t^9+t^8-8t^7-8t^6+20t^5+19t^4-16t^3-13t^2+2t+1.
\]
This is the [degree-eighteen input from Mossinghoff's table](../ledger/Yin_L_G0462_v1.md#complex-trace-cells), also realized by [positive residues](../ledger/Yin_L_G0462_v2.md#seed).
The [trace certificate in C901 v55](Yin_C_G0901_v55.md#certificate) for precisely this \(Q_9\) uses the [rational brackets and disk in J144](../computations/programs/Yin_J_G0144/readme.md) to give seven simple traces in \((-2,2)\), a nonreal conjugate pair and
\[
                         1.2013475236<M(P)<1.20143521 .
\]
Both exterior lift roots come from the nonreal pair.

For degree twenty-two take
\[
 \begin{aligned}
 a&=(0,1,-2,1,1,-1,1,-2,1,1,-2),\\
 b&=(1,-1,1,1,-1,1,-1,1,1,-1).
 \end{aligned}
\]
The recurrence now gives
\[
 Q_{11}=t^{11}+t^{10}-11t^9-11t^8+43t^7+43t^6
             -69t^5-70t^4+35t^3+40t^2+4t-1.
\]
This is the trace in (9) of the [degree-twenty-two example of L39](../ledger/Yin_L_G0039_v1.md#degree22-small-core-counterexample).
By [C249 v1, (9)–(10) and the ensuing root count](Yin_C_G0249_v1.md#argument), there are eight simple traces in \((-2,2)\), one above two and a nonreal conjugate pair, with \(1<M(P)<13/10\).
Thus the single real trace above two accounts for only one of the three exterior lift roots.

The examples give finite realizations.
The alternating block and the counting test leave open whether any sequence of joins can keep all but one trace inside the interval while moving the exceptional trace down to two.

## Assessment history

### Decision paths

| Field | Value |
| --- | --- |
| date | 2026-12-29T22:35 |
| status | proved |
| reason | I accept the argument and R2773. The one-dimensional kernel gives the jump count even at multiple traces. The resolvent lifts to a sum of simple fractions with the required nontorsion pole. The integral form under the sign condition and all three examples also check out. |

| Relation | Target | Scope |
| --- | --- | --- |
| argument | [Question](#origin) | Signed versus positive paths and the stated construction problem. |
| statement | [Three tests](#statement) | All dimensions, multiplicities, mesh quantifiers, weight hypotheses, constants, conclusions of (1)–(3), the alternating block (5) and the three finite representations. |
| argument | [Inertia](#inertia) | Congruence, nullity, odd jumps, equality, converse and strict exterior signs. |
| argument | [Projections](#projections) | Identity (4), double lifts, integral quotient, loss, energy, endpoint and irreducibility assertions. |
| argument | [Positive form](#cuts) | Both lattice and projection bounds in (3), fixed rational cuts and uniformity. |
| argument | [Alternating block](#block) | Every size in (5), polynomial identity, root locations and multiplicity at zero. |
| argument | [Three lifts](#examples) | One, two and three exterior roots with all factors counted. |
| argument | [Degree ten](#lehmer) | Recurrence, lift, all rational pivots and block, variation and strict bound. |
| argument | [Higher degrees](#nonreal) | Both continuants, real and nonreal traces, full measures and the limitation on joins. |
| support | [Weighted paths](../strategies/Yin_S_G0021.md#construction) | Comparison with the positive weighted path setting. |
| support | [Symmetric path](Yin_C_G0917_v209.md#statement) | Real symmetric matrix with positive edge weights for that comparison. |
| dependency | [Smy08](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization) | Total logarithmic measure, multiplicity and roots on the circle. |
| dependency | [Bin22](../audits/literature/Bin22/Yin_U001.md#bin22-u001) | Finite orthonormal spectral decomposition of a real symmetric matrix. |
| dependency | [C986 v41](Yin_C_G0986_v41.md#scale) | Proof of (7) for simple fractions with arbitrary complex coefficients. |
| dependency | [C986 v32](Yin_C_G0986_v32.md#individual) | Equation (5) with finite loss and a surviving nontorsion pole. |
| dependency | [C917 v221](Yin_C_G0917_v221.md#operator) | Equation (2) and the real spanning consequence. |
| support | [C147 v72](Yin_C_G0147_v72.md#lehmer) | Identification of the degree-ten polynomial and trace only. |
| support | [L462 v1](../ledger/Yin_L_G0462_v1.md#complex-trace-cells) | Degree-eighteen coefficient vector, source, disk and ellipse interpretation. |
| support | [L462 v2](../ledger/Yin_L_G0462_v2.md#seed) | Identity and signs for the eight positive residues. |
| support | [Mos26](../audits/literature/Mos26/readme.md) | Dated source table and reciprocal leading half in the row with two exterior roots. |
| dependency | [C901 v55](Yin_C_G0901_v55.md#statement) | Exact degree-nine trace coefficients. |
| dependency | [Trace certificate](Yin_C_G0901_v55.md#certificate) | Seven real traces, a conjugate pair and strict product bounds only. |
| dependency | [J144](../computations/programs/Yin_J_G0144/readme.md) | The trace_control.py input, exact arithmetic, reproduction and finite scope. |
| support | [L39](../ledger/Yin_L_G0039_v1.md#degree22-small-core-counterexample) | The degree-twenty-two polynomial and its cyclotomic completion. |
| support | [L39 trace](../ledger/Yin_L_G0039_v1.md#exact-irreducibility-and-perron-properties) | Exact trace identity (9). |
| dependency | [C249 v1](Yin_C_G0249_v1.md#argument) | Equations (7), (9)–(10), Sturm counts, three exterior roots and strict upper bound. |
| dependency | [J3](../computations/programs/Yin_J_G0003/readme.md#results-and-limits) | Comparison with the specified Sturm data for the single input. |
| review | [R2773](../audits/reviews/Yin_R_G2773_v1.md#finding) | Independent review of the three tests, the alternating block, the exact examples and the applicable input bounds. |

## Current assessment

[Selected decision](#decision-paths)
