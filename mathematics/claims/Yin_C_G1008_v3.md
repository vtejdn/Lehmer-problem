---
author: Yin
---

# Simultaneous large Smith orders of signed monomial matrices

<a id="origin"></a>
## The multiplicity question

On 31 December 2026 UTC I developed this project deduction as a delegate for Sheng Yin under the [individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) of the [common Lehmer contract](../tasks/Yin_T_G0002_v1.md#contract).
The [signed determinant proposal in C1008 v1](Yin_C_G1008_v1.md#limits) compares the order of a nontorsion zero with the upper bound \(n\log n/2\) for the total logarithmic Mahler measure.
The [second test in S73](../strategies/Yin_S_G0073.md#first) asks how many local invariant factors can have large order together.
The earlier exploratory argument for that test considered the bound \(Cn/q\) for the number of orders at least \(q\).
The construction below makes a positive fraction of the orders grow at the same fixed zero.
A corner minor limits the total order obtainable by the exact translated Vandermonde construction.

<a id="statement"></a>
## The proposed bound and the size of the counterexamples

Let \(n\ge2\) and let
\[
 M(z)=(\epsilon_{uv}z^{a_u b_v})_{u,v=1}^n,\qquad
 \epsilon_{uv}\in\{-1,1\},\qquad a_u,b_v\in\mathbb Z_{\ge0},
 \qquad D(z)=\det M(z)\ne0 .
\]
The exponents in either list may repeat.
At a zero \(\alpha\in\mathbb C^\times\) of \(D\) of infinite multiplicative order, let \(\nu_1\le\cdots\le\nu_n\) be the exponents of \(t=z-\alpha\) in the Smith form over \(\mathbb C[[t]]\).
Write
\[
 N_q(\alpha)=\#\{j\mid \nu_j\ge q\},\qquad
 r_\alpha=\operatorname{ord}_\alpha D=\sum_{j=1}^n\nu_j
          =\sum_{q\ge1}N_q(\alpha).
\]
There is no absolute \(C\) such that \(N_q(\alpha)\le Cn/q\) for every such matrix and every integer \(q\ge1\), even for \(\alpha=2\).

More precisely, for every integer \(s\ge1\) put \(K=8^{s^2}\) and \(n=(s+1)K\).
There are \(K\)-by-\(K\) sign matrices \(C_{ij}\) for which
\[
 M(z)=(z^{ij}C_{ij})_{0\le i,j\le s},\qquad
 N_q(2)=K\max\{s+1-q,0\},\qquad r_2=\frac{ns}{2}.                 \tag{1}
\]
Every order from \(0\) through \(s\) occurs \(K\) times.
For each \(1\le q\le s\), both the space of constant columns \(c\) with \(M(z)c\) divisible by \((z-2)^q\) and the space of constant rows \(d\) with \(dM(z)\) divisible by \((z-2)^q\) have dimension \(N_q(2)\).

For the upper bound let \(s,K\) be arbitrary positive integers, \(n=(s+1)K\), and retain the block pattern \(M(z)=(z^{ij}C_{ij})_{0\le i,j\le s}\) with sign entries in every \(C_{ij}\).
Put \(V_s(x)=(x^{ij})_{0\le i,j\le s}\).
Assume an exact identity
\[
 M(z)=L\big(V_s(z/\gamma)\otimes I_K\big)T,\qquad
 L,T\in\operatorname{GL}_n(\mathbb C),                              \tag{2}
\]
where the two basis matrices are constant and \(\gamma\in\mathbb C^\times\) has infinite multiplicative order.
Then \(\gamma=u/v\) for coprime integers \(u,v\) with \(v>0\), and
\[
 s^2\log\max\{|u|,v\}\le\log(2K),\qquad
 \max_{\alpha\ne0}\operatorname{ord}_\alpha D
 =r_\gamma=\frac{ns}{2}\le\frac n2\sqrt{\frac{\log(2K)}{\log 2}}.   \tag{3}
\]
All logarithms are natural.
The examples in (1) satisfy (2) and attain order \(\Theta(n\sqrt{\log n})\).

<a id="signs"></a>
## Two sign matrices whose quotient squares to twice the identity

Set
\[
 H=\begin{pmatrix}1&1\\1&-1\end{pmatrix},\qquad
 F=H\otimes H,\qquad S=H\otimes F,\qquad
 p=(1,-1,1,1)^{\mathsf t},\qquad
 w=Fp/2=(1,1,-1,1)^{\mathsf t}.
\]
Write \(P=pp^{\mathsf t}\) and \(W=ww^{\mathsf t}\).
Since \(F\) is symmetric with \(F^2=4I_4\), we have \(Fw=2p\).
Also \(p^{\mathsf t}w=0\), so \(PW=0\) and \(FW=PF=2pw^{\mathsf t}\).
Define
\[
 G=\begin{pmatrix}F&-P\\P&F\end{pmatrix},\qquad
 J=\begin{pmatrix}F&W\\-W&F\end{pmatrix}.
\]
In \(GJ\) the diagonal blocks equal \(F^2+PW\) and the off-diagonal blocks are \(\pm(FW-PF)\).
Thus \(GJ=4I_8\).
Using \(FWF=4P\) gives
\[
 SJS=\begin{pmatrix}2F^3&-2FWF\\2FWF&2F^3\end{pmatrix}=8G .
\]
Consequently
\[
 R=G^{-1}S=JS/4,\qquad R^2=J(SJS)/16=2I_8.                         \tag{4}
\]
Both \(G\) and \(GR=S\) have entries in \(\{-1,1\}\).

<a id="grid"></a>
## Encoding the products of the exponents

Index \(s^2\) tensor factors in a fixed order by the cells of \(\{1,\ldots,s\}^2\).
For a subset \(U\) of cells let \(R_U\) have tensor factor \(R\) on \(U\) and \(I_8\) elsewhere.
Set \(G_*=G^{\otimes s^2}\).
Let \(U_i\) be the union of the first \(i\) grid rows and \(\mathcal V_j\) the union of the first \(j\) grid columns, with the empty set at index zero.
Equation (4) gives
\[
 R_{U_i}R_{\mathcal V_j}=2^{|U_i\cap \mathcal V_j|}R_{U_i\triangle \mathcal V_j}
                =2^{ij}R_{U_i\triangle \mathcal V_j} .
\]
Choose
\[
 C_{ij}=G_*R_{U_i\triangle \mathcal V_j}
       =2^{-ij}(G_*R_{U_i})R_{\mathcal V_j} .                              \tag{5}
\]
Every tensor factor in the first expression is either \(G\) or \(GR\), so all entries are signs.
Give every row in block \(i\) exponent \(i\) and every column in block \(j\) exponent \(j\).
Then (5) gives (2) with
\[
 \gamma=2,\qquad L=\operatorname{diag}_i(G_*R_{U_i}),\qquad
 T=\operatorname{diag}_j(R_{\mathcal V_j}).
\]
All factors in these two constant matrices are invertible.

<a id="orders"></a>
## Local diagonalization and repeated zeros

Write \(x=z/\gamma\) in (2).
Permuting the tensor basis exhibits \(K\) copies of \(V_s(x)\).
Transposing the Vandermonde matrix in [Kra99, arXiv v3, p. 5, (2.1)](../literature/pdf/Kra99--arxiv-v3.pdf#page=5) and taking the nodes \(1,x,\ldots,x^s\) gives
\[
 D(z)=\det(L)\det(T)
       \prod_{0\le i<j\le s}(x^j-x^i)^K .                          \tag{6}
\]
The polynomial identity follows by extracting the differences of nodes from the alternating determinant and comparing the coefficient of the product of successive powers of the nodes.
In particular \(D\) is nonzero.
For \(\alpha\ne0\) each difference vanishes at \(\alpha\) precisely when \((\alpha/\gamma)^{j-i}=1\).
The zero of \(x^{j-i}-1\) there is simple and \(x^i\) is a unit.
Counting every coincident factor in (6) gives
\[
 \operatorname{ord}_\alpha D=
 K\sum_{\substack{1\le h\le s\\(\alpha/\gamma)^h=1}}(s+1-h)
 \le K\frac{s(s+1)}2 ,
\]
with equality at \(\gamma\).

For the Smith orders we use the convention of [Sta16b, arXiv v2, pp. 1–2, Theorem 2.1 (4) and (5)](../literature/pdf/Sta16b--arxiv-v2.pdf#page=2).
Over \(\mathbb C[[t]]\) every nonzero series is a power of \(t\) times a unit, so every nonzero ideal is generated by a power of least order in it.
Here one can obtain the diagonal form directly by moving an entry of least order into the first position and multiplying by a unit to make it a power of \(t\).
It divides every entry, so clearing its column and row leaves a smaller matrix whose entries are still divisible by that power.
Iteration gives nondecreasing exponents, all finite for a nonzero determinant.
The nullity over \(\mathbb C\) of the map induced by \(M\) on \((\mathbb C[[t]]/(t^q))^n\) is \(\sum_j\min(q,\nu_j)\), since this holds on the diagonal and the basis changes remain invertible modulo \(t^q\).
Successive differences recover \(N_q\) uniquely, taking nullity zero for \(q=0\).
Taking determinants gives \(\operatorname{ord}_\alpha D=\sum_j\nu_j\), and counting each \(j\) once for every \(1\le q\le\nu_j\) gives the sum of the \(N_q\).

At \(\alpha=\gamma\), change the polynomial row basis of \(V_s(x)\) from \(Y^i\) to \((Y-1)^i\) by a constant triangular matrix with diagonal entries one.
The result is
\[
 \big((x^j-1)^i\big)_{i,j=0}^s
  =\operatorname{diag}_{i=0}^s((x-1)^i)
   \big([j]_x^i\big)_{i,j=0}^s,\qquad
 [0]_x=0,\qquad [j]_x=\sum_{k=0}^{j-1}x^k\quad(j\ge1).
\]
The row with \(i=0\) consists of ones.
The last matrix at \(x=1\) has nodes \(0,1,\ldots,s\), so its determinant is nonzero and the matrix is invertible over the local ring.
Since \(x-1=(z-\gamma)/\gamma\), the exponents are \(0,\ldots,s\), each repeated \(K\) times.
This proves (1) for the construction in (5).
For \(q=\lfloor(s+1)/2\rfloor\) we get
\[
 \frac{qN_q(2)}n=\frac{q(s+1-q)}{s+1}\longrightarrow\infty .
\]
Moreover \(\log n=s^2\log 8+\log(s+1)\), which gives the asserted growth of \(r_2\).

<a id="moments"></a>
## The column and row conditions under differentiation

For the original signed monomial matrix set \(A=\operatorname{diag}(a_u)\), \(B=\operatorname{diag}(b_v)\) and \(\theta=z\,d/dz\).
Differentiating each entry gives
\[
 \theta M=AMB,\qquad \theta^h M=A^hMB^h\quad(h\ge0).
\]
At a nonzero \(\alpha\), vanishing through order \(q-1\) for the operators \(\theta^h\) is equivalent to ordinary vanishing to order at least \(q\).
Indeed the coefficient of the ordinary derivative of order \(h\) in \(\theta^h\) is \(z^h\), with all remaining derivatives of smaller order.
Thus the conditions on a constant column \(c\) and a constant row \(d\), respectively, are
\[
 A^h M(\alpha)B^h c=0,\qquad
 d A^h M(\alpha)B^h=0\qquad(0\le h<q).                              \tag{7}
\]

In (5) the matrix \(L\) commutes with \(A=\operatorname{diag}_i(iI_K)\) and \(T\) commutes with \(B=\operatorname{diag}_j(jI_K)\).
Write \(Tc=(y_j)_{j=0}^s\) in column blocks and \(dL=(w_i)_{i=0}^s\) in row blocks.
At \(z=2\) every block of the middle matrix in (2) is \(I_K\).
After removing the invertible outside factors, the column condition in block \(i\) and the row condition in block \(j\) become
\[
 i^h\sum_{j=0}^s j^h y_j=0,\qquad
 j^h\sum_{i=0}^s i^h w_i=0.
\]
At \(h=0\) all scalar powers here equal one.
Taking \(i=1\) and \(j=1\) respectively shows that the two conditions are exactly
\[
 \sum_{j=0}^s j^h y_j=0,\qquad
 \sum_{i=0}^s i^h w_i=0\qquad(0\le h<q).                            \tag{8}
\]
This step allows singular \(A\) and \(B\).
For \(1\le q\le s+1\) the first \(q\) nodes give an invertible Vandermonde matrix in either system, so each space has dimension \((s+1-q)K\).
Let \(E_q\) and \(F_q\) denote these spaces in the original column and row coordinates.
Shifting the moment indices in (8) gives
\[
 B^hE_q\subseteq E_{q-h}\subseteq E_1,\qquad
 F_q A^h\subseteq F_{q-h}\subseteq F_1\qquad(0\le h<q).
\]
All the indicated translates on either side together span at most \(sK\) dimensions on that side.
For \(q=\lfloor(s+1)/2\rfloor\) their common ambient dimension \(sK\) is \(o(q\dim E_q)\).
Thus (7) permits the extensive overlap that prevents counting \(q\) independent copies of either space.

<a id="corner"></a>
## Rationality of the translation and the corner minor

We now allow the arbitrary constant exterior matrices in (2).
At \(z=\gamma\) the matrix \(M(\gamma)\) has rank \(K\), since \(V_s(1)\) has rank one.
The first block column is constant in \(z\) and its \(K\) columns are independent because \(D\ne0\).
The same reasoning applies to the first block row.
Thus the first \(K\) columns span the column space at \(\gamma\), and their restrictions to the first \(K\) rows span \(\mathbb C^K\) by the row independence.
It follows that \(C_{00}\) is invertible.
Expanding each block column in the first block column and determining the coefficients from its first block gives
\[
 \gamma^{ij}C_{ij}=C_{i0}C_{00}^{-1}C_{0j}.                        \tag{9}
\]
If any \(C_{i0}\) were singular, a nonzero row annihilating it on the left would annihilate every block in row \(i\) for all \(z\).
Likewise a right kernel of \(C_{0j}\) would give a right kernel of the full matrix for all \(z\).
Both contradict \(D\ne0\).

In particular (9) recovers a factorization \(C_{ij}=\gamma^{-ij}L_iT_j\) with \(L_i=C_{i0}\) and \(T_j=C_{00}^{-1}C_{0j}\).
For any such invertible complex factors the order of multiplication gives
\[
 \begin{aligned}
 C_{10}^{-1}C_{11}C_{01}^{-1}C_{00}
 &=T_0^{-1}L_1^{-1}(\gamma^{-1}L_1T_1)T_1^{-1}L_0^{-1}L_0T_0\\
 &=\gamma^{-1}I_K .
 \end{aligned}
\]
The left side has rational entries since the blocks are invertible sign matrices.
Hence \(\gamma=u/v\) in the stated lowest terms, and \(\max\{|u|,v\}\ge2\) by infinite order.

Let \(e=s^2\) and let \(Q(z)\) be the determinant on block rows and columns \(0,s\).
Factoring out \(L_0,L_s\) on the left and \(T_0,T_s\) on the right leaves blocks \(I_K,I_K\) in the first row and \(I_K,(z/\gamma)^e I_K\) in the second.
Subtracting the first block row from the second yields
\[
 Q(z)=\det(L_0)\det(L_s)\det(T_0)\det(T_s)
       \big((z/\gamma)^e-1\big)^K
     =c\big(v^e z^e-u^e\big)^K .                                   \tag{10}
\]
Here \(Q\) is a nonzero integral polynomial and comparison of leading coefficients gives \(c\in\mathbb Q^\times\).
The leading and constant coefficients of \((v^e z^e-u^e)^K\) are \(v^{eK}\) and \((-u^e)^K\), which are coprime.
The denominator of \(c\) in lowest terms divides both, so \(c\) is a nonzero integer and \(|c|\) is the content of \(Q\).

Use [total logarithmic Mahler measure as in C1008 v1](Yin_C_G1008_v1.md#statement), with the [integral normalization of Den09, arXiv v1, §1, pp. 1–2](../audits/literature/Den09/Yin_U001.md#mahler-measure).
The [root formula](../audits/literature/Den09/Yin_U001.md#root-formula-scope) follows by the centered Jensen formula cited below.
The \(e\) distinct roots of the binomial in (10) all have modulus \(|u|/v\) and occur in \(Q\) with multiplicity \(K\).
Including the leading coefficient gives
\[
 m(Q)=\log|c|+eK\log v+eK\log\max\{1,|u|/v\}
     =\log|c|+eK\log\max\{|u|,v\}.                                  \tag{11}
\]

Let \(P_0\ne0\) be the determinant of any \(p\)-by-\(p\) submatrix of a signed monomial matrix.
On the unit circle every row of this submatrix has Euclidean norm \(\sqrt p\).
For independent rows the row Gram matrix is positive definite with diagonal entries \(p\) and determinant \(|P_0|^2\).
[Hadamard's inequality in Nay18, arXiv v2, pp. 1–2, Theorem 1.1](../audits/literature/Nay18/readme.md#edition) with singleton blocks gives \(|P_0|^2\le p^p\), also true when the rows are dependent.
Integrating the logarithm against probability arclength gives \(m(P_0)\le(p/2)\log p\).
Here one removes any power of \(z\) before applying [Hay59, TIFR electronic edition, Part I, §1.2, (1.2)](../audits/literature/Hay59/Yin_U001.md#hay59-u001) to the remaining polynomial at radius one.
It is analytic on a neighborhood of the closed disk and nonzero at the center, and any boundary zeros have integrable logarithms.
For \(p=2K\), (11) gives \(Ks^2\log\max\{|u|,v\}\le K\log(2K)\).
Together with (6) this proves (3).

The independent reviewer also observed a sharper estimate directly from (10).
The extreme coefficients of \(Q\) are, up to sign, the products \(\det C_{00}\det C_{ss}\) and \(\det C_{0s}\det C_{s0}\), by selecting all or none of the last \(K\) entries from the last block of columns in the bottom block row.
Hadamard's inequality for the individual sign blocks bounds both absolute values by \(K^K\).
Their larger modulus is \(|c|\max(|u|,v)^{eK}\).
Consequently \(s^2\log\max(|u|,v)\le\log K\).

<a id="limits"></a>
## Scope and an open test with disjoint minors

The bound in (3) uses both the specified block exponents and the exact identity (2).
The example in (1) violates the proposed bound on \(N_q\) while \(r_2/(n\log n)\to0\).
The uniform estimate \(r_\alpha=O(n\log n)\) for unrestricted signed monomial matrices remains open here.

For a general \(M\) as in the [question on local orders](#statement), let \(\mathcal H(M)\) be the maximum of \(\sum_\ell m(P_\ell)\) over families of nonzero square minors with pairwise disjoint row sets and pairwise disjoint column sets.
A single minor is allowed, including \(D\).
If their sizes are \(p_\ell\), then \(\sum_\ell p_\ell\le n\), so the [minor estimate](#corner) gives
\[
 \mathcal H(M)\le \frac12\sum_\ell p_\ell\log n\le\frac n2\log n
\]
for a maximizing family.
Does an absolute \(C\) give \(r_\alpha\le C(n+\mathcal H(M))\) for every such \(M\) and every nontorsion zero \(\alpha\)?
In (2) the single corner already gives \(\mathcal H(M)\ge Ks^2\log 2\ge r_\gamma\log 2\).
An affirmative answer in general would exclude sequences with \(r_\alpha/(n\log n)\to\infty\) in the [S73 multiplicity test](../strategies/Yin_S_G0073.md#mechanism).

<a id="sources"></a>
## Scope of the source checks

I checked the Smith statements in Sta16b and the Vandermonde identity and its factor argument in Kra99 in the local editions cited [above](#orders).
These citations supply attribution for the elementary reductions given there.
I checked the singleton comparison in Nay18 and use it for the positive definite Gram matrices in the [minor estimate](#corner).
For the Mahler normalization and the logarithmic mean I used the cited Den09 and Hay59 inspection records at the scope of C1008 v1.
I did not audit the original proofs of the Smith, Hadamard or Jensen statements.

## Assessment history

### Decision simultaneous-orders

| Field | Value |
| --- | --- |
| date | 2026-12-31T04:46 |
| status | proved |
| reason | I adopt (1) through (3) and the stronger endpoint bound after R3030 and R3036. The second review independently covers the endpoint improvement suggested in R3030. I checked the row and column transformations, the dimensions for constant vectors, and the corner identity even when the displayed basis matrices initially mix the coordinates. The tail bound fails at a rational point. The order achieved is below the sufficient threshold for the construction. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C1008 v3](#statement) | A family at two has each Smith order through s with the same large multiplicity. For the indicated exact translated Vandermonde identity the translation is rational and the block size limits the order. |
| argument | [Sign matrices](#signs) | The basic constant block pair. |
| argument | [Exponent products](#grid) | Overlapping row and column sets. |
| argument | [Invariant factors](#orders) | Orders and the tail count. |
| argument | [Constant vectors](#moments) | Exact dimensions on both sides. |
| argument | [Corner determinant](#corner) | Rationality and the sharper bound from the endpoints. |
| argument | [Scope](#limits) | The unrestricted order is open. |
| argument | [Sources](#sources) | Normalizations for determinant estimates. |
| dependency | [C1008 v1](Yin_C_G1008_v1.md#limits) | Multiplicity threshold. |
| dependency | [C1008 v1](Yin_C_G1008_v1.md#statement) | Normalization of total measure. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#mahler-measure) | Integral normalization. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#root-formula-scope) | The root formula via Jensen. |
| dependency | [Hay59](../audits/literature/Hay59/Yin_U001.md#hay59-u001) | Classical centered mean formula. |
| dependency | [Nay18](../audits/literature/Nay18/readme.md#edition) | The Gram determinant bound. |
| support | [R3030](../audits/reviews/Yin_R_G3030_v1.md#confirmation-of-the-two-revisions) | Confirmation of the revisions and scope of the contribution. |
| review | [R3030](../audits/reviews/Yin_R_G3030_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |
| review | [R3036](../audits/reviews/Yin_R_G3036_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |

## Current assessment

[Selected decision](#decision-simultaneous-orders)
