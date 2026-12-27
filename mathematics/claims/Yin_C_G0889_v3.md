---
author: Yin
---

# A uniform Mahler gap for cyclic shifts of integral block diagonal matrices

A cyclic shift can couple arbitrarily many local matrices in an arbitrary order.
Cutting the shift at every block boundary preserves an initial segment of the characteristic polynomial written in reverse order.
Its length is proportional to the dimension when the number of channels and the block lengths are bounded.
For a fixed finite collection of local matrices, this agreement gives a uniform gap for the positive total logarithmic Mahler measures of the complete characteristic polynomials.

<a id="statement"></a>
## The cyclic shift and the gap

Fix a positive integer \(r\) and a nonempty finite collection \(\mathcal B\) of types \(i\), each with an integer \(L_i\ge1\) and a matrix \(B_i\in M_{rL_i}(\mathbb Z)\).
Write \(L=\max_i L_i\).
For a word \(i_1,\ldots,i_b\) of any length \(b\ge1\), put
\[
 g=\sum_{j=1}^b L_{i_j},\qquad d=rg,\qquad
 B=\operatorname{diag}(B_{i_1},\ldots,B_{i_b}).
\]
There are \(r\) coordinates at each of \(g\) successive sites, with the sites in each block ordered from first to last.
Let \(S e_{u,c}=e_{u+1,c}\) on the site and channel basis, with \(u\) taken modulo \(g\) and \(1\le c\le r\).
Set
\[
 A=SB,\qquad P_A(t)=\det(tI_d-A),\qquad F(z)=\det(I_d-zA).
\]

For a nonzero polynomial \(P=a\prod_j(t-\alpha_j)\) use the [total logarithmic Mahler measure](../tasks/Yin_T_G0002_v1.md#contract)
\[
 m(P)=\log|a|+\sum_j\log\max(1,|\alpha_j|),
\]
with natural logarithms and algebraic multiplicities.
This formula gives additivity under multiplication and nonnegativity on nonzero integer polynomials.

**Theorem.**
There is a constant \(\delta>0\) depending only on \(r\) and \(\mathcal B\) such that every word satisfies
\[
                         m(P_A)=0\quad\text{or}\quad m(P_A)\ge\delta .
                                                               \tag{1}
\]
The matrices may be singular, the signs of their entries are unrestricted and no reciprocity assumption is needed.

To compare the two polynomial conventions, let \(\alpha_1,\ldots,\alpha_d\) be the eigenvalues of \(A\).
Then
\[
        F(z)=z^dP_A(1/z)=\prod_{\ell=1}^d(1-\alpha_\ell z),
        \qquad m(F)=m(P_A).
\]
For \(\alpha\ne0\) the leading coefficient of \(1-\alpha z\) has modulus \(|\alpha|\) and its root has modulus \(1/|\alpha|\).
A zero eigenvalue contributes the factor \(1\) to \(F\) and the factor \(t\) to \(P_A\), both of measure zero.

<a id="cut"></a>
## Cutting the shift at block boundaries

On the sites of type \(i\) let \(T_i\) send each basis vector to the next site in its channel and send the vectors at the last site to zero.
Define
\[
 O_i=T_i B_i,\qquad Q_i(z)=\det(I_{rL_i}-zO_i),\qquad
 Q(z)=\prod_{j=1}^b Q_{i_j}(z).
\]
Thus the shift acts after the local matrix, even in a block of length one, where \(O_i=0\).
We claim that
\[
                    F\equiv Q\pmod{z^b},\qquad d\le rLb .          \tag{2}
\]

For \(b=1\) the congruence follows from the constant terms.
Suppose \(b\ge2\) and expand the determinant of \(I_d-zSB\), separating identity entries from entries of \(-zSB\) in each product.
A selected column in block \(j\) uses a row in the same block or the first site of block \(j+1\), cyclically.
Only an entry of \(-zSB\) can make the latter crossing.
Let \(c_j\) count such crossings from block \(j\) in a nonzero term.
Exactly \(rL_{i_j}-c_j\) rows of block \(j\) are occupied from within, including all identity choices there, and \(c_{j-1}\) rows are occupied from the preceding block.
Every row is used once, so \(c_j=c_{j-1}\) for every \(j\).
A term with a crossing therefore has at least \(b\) factors of \(z\).
The terms without crossings give precisely the determinant after replacing \(S\) by \(\operatorname{diag}(T_{i_1},\ldots,T_{i_b})\), which is \(Q\).
The dimension bound follows by summing the block lengths.

<a id="contact"></a>
## Agreement with a polynomial of measure zero

We use the following consequence of two estimates for pairs of polynomials.
Fix \(\lambda>0\) and take positive integers \(D,N\).
Suppose \(U,V\in\mathbb Z[z]\) have constant term one and degrees at most \(D\), with
\[
           U\equiv V\pmod{z^N},\qquad N\ge\lambda D,\qquad m(V)=0 .
\]
Then every positive \(m(U)\) is bounded below by a constant depending only on \(\lambda\).

It suffices to treat \(0<m(U)\le1\).
Take the primitive greatest common divisor \(G\) over the integers and write \(U=GX,\ V=GY\) with \(X,Y\in\mathbb Z[z]\) coprime over \(\mathbb Q\).
Indeed the constant terms make both inputs primitive, and the product of primitive polynomials is primitive by reduction modulo each prime, so clearing denominators in the rational factorizations gives these integral ones up to signs.
Choose \(G(0)=1\), which is possible since \(G(0)\) divides one.
Then \(X(0)=Y(0)=1\), and \(G\) is invertible modulo \(z^N\), so \(X\equiv Y\bmod z^N\).
Additivity and nonnegativity give \(m(G)=m(Y)=0\) and \(m(X)=m(U)\).
In particular \(X\) is nonconstant.

With \(\omega\) the probability arclength measure on the circle, [C345 v953, equation (3)](Yin_C_G0345_v953.md#contact) now gives
\[
 h(X,Y)=\int\log\max(|X|,|Y|)\,d\omega
 \le C_\lambda-\frac{\log|\operatorname{Res}(X,Y)|}{4D}
 \le C_\lambda .
\]
Here the degree upper bound \(D\) still applies after division, \(m(X)+m(Y)\le1\), and the resultant is a nonzero integer, equal to one if \(Y=1\).
By [C345 v953, equation (4)](Yin_C_G0345_v953.md#short) a product \(C\) of cyclotomic polynomials, possibly empty, makes the coefficient one-norm of \(CX\) bounded in terms of \(C_\lambda\) alone.
Every nonzero coefficient is an integer of absolute value at least one, so the number of terms is bounded by an integer \(K_\lambda\) depending only on \(\lambda\).
The [one-variable fixed-support gap of Dobrowolski and Smyth](../audits/literature/DS17/Yin_U001.md#ds17-u001) gives \(m(U)=m(X)=m(CX)\ge\eta_{K_\lambda}>0\), since \(m(C)=0\).
Taking the smaller of this constant and one proves the assertion.

If all the eigenvalues of the \(O_{i_j}\) in the word have modulus at most one, the same factorization used for \(F\) gives \(m(Q)=0\).
Apply the assertion to \(U=F,\ V=Q,\ D=d,\ N=b\) with \(\lambda=1/(rL)\) by (2).
This proves (1) in this case, including \(Q=1\).

<a id="powers"></a>
## Detecting an expanding eigenvalue after cutting

Let \(\beta_1,\ldots,\beta_s\) be the distinct nonzero eigenvalues of all the \(O_i\) in the fixed collection.
Write \(u_j\) for the total algebraic multiplicity of \(\beta_j\) among the blocks in the word, allowing \(u_j=0\).
Suppose that \(u_j>0\) for some \(|\beta_j|>1\), so \(s\ge1\).
Put
\[
                     \rho=\min_{|\beta_j|>1}|\beta_j|>1.
\]
The formal logarithms of \(F\) and \(Q\) agree modulo \(z^b\) by (2), since both series have constant term one before taking logarithms.
Expanding \(\log(1-\alpha z)=-\sum_{k\ge1}\alpha^kz^k/k\) gives
\[
             p_k=\sum_{\ell=1}^d\alpha_\ell^k
                 =\sum_{j=1}^s u_j\beta_j^k
                 \qquad(1\le k<b).                                \tag{3}
\]
No diagonalizability is required.

For \(b>s\) use the last \(s\) powers in (3).
The matrix \(W=(\beta_j^a)_{0\le a<s,\,1\le j\le s}\) is invertible because a polynomial of degree less than \(s\) vanishing at all \(s\) distinct points is zero.
Thus
\[
  (p_{b-s+a})_{0\le a<s}=W(u_j\beta_j^{b-s})_{1\le j\le s}
\]
as column vectors.
Let \(K=\max\{1,\max_j\sum_a |(W^{-1})_{ja}|\}\).
Since \(|\alpha_\ell|\le e^{m(P_A)}\) for each \(\ell\), an index with \(u_j\ge1\) and \(|\beta_j|>1\) gives
\[
 \rho^{b-s}\le u_j|\beta_j|^{b-s}
 \le K\max_{b-s\le k<b}|p_k|
 \le Kd\,e^{(b-1)m(P_A)} .
\]
Consequently
\[
 m(P_A)\ge
 \frac{(b-s)\log\rho-\log(KrLb)}{b-1}.                             \tag{4}
\]
All the quantities \(s,\rho,K\) are fixed by the collection, including when some of its types do not occur in the word.
The right side tends to \(\log\rho>0\), so for all sufficiently large \(b\) it gives at least \(\tfrac12\log\rho\).
There are only finitely many shorter words, hence only finitely many positive measures from them.
Combining their minimum, when present, with the bounds in the two cases proves (1).
If the collection has no expanding eigenvalue after cutting, the preceding case alone proves (1).

<a id="shears"></a>
## Rotating shears with bounded runs of active edges

For the [rotating symplectic matrices of L462 v5](../ledger/Yin_L_G0462_v5.md#rotating-symplectic-law), take \(g\ge3\), cyclically indexed sites and a set \(J\) of active edges from \(j\) to \(j+1\).
Allow arbitrary signs \(\epsilon_j,\eta_j\in\{1,-1\}\) and put
\[
 \begin{aligned}
 D&=\sum_{j\in J}\epsilon_j(e_j-e_{j+1})(e_j-e_{j+1})^{\mathsf T},\\
 E&=\sum_{j\in J}\eta_j(e_j+e_{j+1})(e_j+e_{j+1})^{\mathsf T},\\
 A&=\operatorname{diag}(S_g,S_g)
     \begin{pmatrix}I&D\\0&I\end{pmatrix}
     \begin{pmatrix}I&0\\E&I\end{pmatrix},
 \qquad S_g e_j=e_{j+1}.
 \end{aligned}
\]
For any fixed \(H\ge1\), (1) holds uniformly whenever every cyclic run of active edges has length at most \(H\), counting the full cycle as length \(g\) if every edge is active.

Indeed, in the presence of an inactive edge, start the site order just after such an edge and cut at every inactive edge.
A run of \(h\) active edges occupies \(h+1\) sites, and a site incident to no active edge forms a singleton.
Every summand of \(D\) and \(E\) acts within one of these intervals.
After grouping the two channels at each site, both shear matrices and hence their product are block diagonal on the same intervals.
The shift in this basis is exactly \(S\) with \(r=2\).
There are finitely many local products since \(h\le H\) and each edge has four sign pairs, with the identity product on a singleton.
This proves the assertion by (1), and the fully active cycles with \(g\le H\) add only finitely many possibilities.
In particular any sequence of these shears with positive whole measures tending to zero must have longest active run tending to infinity.

<a id="two-edge"></a>
## An explicit estimate for two-edge clusters

Consider \(n\) two-edge clusters with pairwise disjoint three-site supports and \(g\ge3n\), with all other edges inactive.
For each cluster write \(a,b,c,d\) locally for its two successive \(\epsilon\) signs and two successive \(\eta\) signs, respectively.
The [sign table of C889 v2](Yin_C_G0889_v2.md#sixteen-signs) gives
\[
            \kappa=ac+bd+ad+abcd\in\{4,2,0,-2\}.
\]
Write \(\kappa_j\) for this value on cluster \(j\).
By [C889 v2, equation (15)](Yin_C_G0889_v2.md#cluster-composition), the full reciprocal polynomial \(P_A(z)\) is the sum of
\[
 z^{2g-2n}\prod_{j=1}^n(z^2+\kappa_j),\qquad
 -z^g\,\operatorname{tr}\bigl(N_n(z+z^{-1})\cdots N_1(z+z^{-1})\bigr),
 \qquad \prod_{j=1}^n(1+\kappa_jz^2),
\]
where the [local matrices](Yin_C_G0889_v2.md#statement) have entries of degree at most two in their argument.
The first term has order at least \(2g-2n\) at zero and the trace has Laurent exponents between \(-2n\) and \(2n\).
Thus
\[
  P_A(z)=F(z)\equiv\prod_{j=1}^n(1+\kappa_jz^2)\pmod{z^N},
  \qquad N=g-2n\ge g/3 .                                           \tag{5}
\]
For all \(\kappa_j=0\) the [measure-zero comparison](#contact) applies to \(P_A,1\) with \(D=2g\) and \(\lambda=1/6\).

Suppose some \(\kappa_j\ne0\) and \(q=\lfloor(N-1)/4\rfloor\ge1\).
In the formal logarithm of (5), the coefficient at \(4q\) on the right is \(-\sum_j\kappa_j^{2q}/(2q)\).
Writing \(\alpha_\ell\) for the \(2g\) eigenvalues of \(A\) and using \(4q<N\) gives
\[
  2\cdot 2^{2q}\le 2\sum_{j=1}^n\kappa_j^{2q}
       =\sum_{\ell=1}^{2g}\alpha_\ell^{4q}
       \le 2g\,e^{4q m(P_A)} .
\]
The sum is real and nonnegative by the equality, and the last bound follows by the triangle inequality.
Hence
\[
                 m(P_A)\ge \tfrac12\log 2-\frac{\log g}{4q}.
\]
The lower limit of \(m(P_A)\) is at least \(\tfrac12\log 2\) as \(g\to\infty\) along words having a nonzero \(\kappa_j\), since \(N\ge g/3\).
This estimate uses the complete determinant even when local pivot factors cancel.

<a id="paired"></a>
## The paired-sign word

The [question in D24](../drafts/Yin_D_G0024.md#paired-continuant-interface) concerns even \(n\ge2\) with equal counts of the two signs.
For \(s_j\in\{1,-1\}\), \(g\ge3n\) and \(t=z+z^{-1}\), its polynomial is
\[
 E_s(t)=\begin{pmatrix}t^2-3&s(2-t)\\-s(2+t)&1\end{pmatrix},
 \qquad
 P_{g,\boldsymbol s}(z)=z^{2g}-z^g\operatorname{tr}
                  (E_{s_n}(t)\cdots E_{s_1}(t))+1 .
\]
These are the [two types in C889 v2](Yin_C_G0889_v2.md#remaining-type-control) with sign lists \((s,s,-s,s)\).
Directly, each entry has Laurent exponents between \(-2\) and \(2\), so the trace term after multiplication by \(z^g\) has exponents between \(g-2n\) and \(g+2n\).
Thus \(P_{g,\boldsymbol s}\) is integral of degree \(2g\) and congruent to \(1\) modulo \(z^{g-2n}\).
The [comparison with \(1\)](#contact) gives the same uniform gap with \(\lambda=1/6\), even without a balance or parity condition.

For \(x=z-z^{-1}\) and \(T=\operatorname{diag}(2-t,x)\), multiplication using \((2-t)(2+t)=-x^2\) gives
\[
 T^{-1}E_s(t)T=
 \begin{pmatrix}1+x^2&sx\\sx&1\end{pmatrix}
 =\begin{pmatrix}sx&1\\1&0\end{pmatrix}^{\!2}
 \quad\text{over }\mathbb Q(z).
\]
Write \(H_s=\begin{pmatrix}sx&1\\1&0\end{pmatrix}\) and \(W_{\boldsymbol s}=H_{s_n}^2\cdots H_{s_1}^2\).
The same \(T\) works at every position, so the trace of the original product equals that of \(W_{\boldsymbol s}\).
Since \(\det H_s=-1\), we have \(\det W_{\boldsymbol s}=1\), whence
\[
 P_{g,\boldsymbol s}(z)=\det(z^g I_2-W_{\boldsymbol s}).
\]
The Laurent polynomial identity extends through \(z=\pm1\) without removing any roots.
This argument gives no topological realization of the word.

<a id="origin"></a>
## Origin and scope

I developed this argument as a research delegate for Sheng Yin under the [individual Lehmer contract](../tasks/Yin_T_G0001_v1.md#contract) and the [joint contract](../tasks/Yin_T_G0002_v1.md#contract).
The [earlier two-edge bound](Yin_C_G0889_v2.md#cluster-word-gap) used internal sign balance and [left other mixtures open](Yin_C_G0889_v2.md#return-boundary).
I obtained the initial coefficient comparison and the even power estimate for those mixtures in the strategic comparison on 2026-12-27.
At 2026-12-27T06:34 UTC the coordinating researcher proposed the extension to arbitrary fixed local types, the count of crossings at each interface and the use of consecutive power sums to separate the local eigenvalues, and assigned me the proof development.

The gap concerns the complete polynomial, including the case of arbitrarily many expanding eigenvalues.
It gives no uniform bound for an individual positive factor when the other factors can carry positive measure, or for a varying collection of local matrices.
The unrestricted Lehmer problem remains open.

## Assessment history

### Decision cyclic-blocks

| Field | Value |
| --- | --- |
| date | 2026-12-27T06:53 |
| status | proved |
| reason | I accept the proof after R2274. Row balance forces a crossing at every cut or at none. Consecutive powers separate the expanding local eigenvalues of the fixed collection, and the zero measure comparison allows common factors. I also checked the exact word and complete polynomial against D24. No conclusion for varying local data or individual factors is selected. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C889 v3](#statement) | Uniform gap for the complete characteristic polynomials over all words in a fixed finite collection of integral blocks with a fixed number of channels. |
| argument | [Interfaces](#cut) | The crossing count gives the proportional initial agreement. |
| argument | [Comparison](#contact) | Cancel the gcd and apply the height and support bounds to the measure zero comparison. |
| argument | [Local eigenvalues](#powers) | The final consecutive power sums detect a fixed expanding eigenvalue. |
| argument | [Rotating shears](#shears) | Decomposition into bounded runs gives a finite collection. |
| argument | [Two edges](#two-edge) | An even power gives a direct lower bound when a nonzero parameter occurs. |
| argument | [Paired signs](#paired) | The entire continuant polynomial has a proportional interval of zero coefficients. |
| dependency | [C345 v953](Yin_C_G0345_v953.md#contact) | The height bound with a resultant for coprime polynomials. |
| dependency | [C345 v953](Yin_C_G0345_v953.md#short) | Bounded coefficient norm after cyclotomic multiplication. |
| dependency | [DS17](../audits/literature/DS17/Yin_U001.md#ds17-u001) | The one variable gap for bounded support. |
| dependency | [C889 v2](Yin_C_G0889_v2.md#sixteen-signs) | Sign parameters for two successive active edges. |
| dependency | [C889 v2](Yin_C_G0889_v2.md#cluster-composition) | Full determinant formula for the two-edge clusters. |
| dependency | [C889 v2](Yin_C_G0889_v2.md#statement) | The reciprocal polynomial and the two paired types. |
| support | [L462 v5](../ledger/Yin_L_G0462_v5.md#rotating-symplectic-law) | The application to rotating products. |
| support | [D24](../drafts/Yin_D_G0024.md#paired-continuant-interface) | Original question and rational similarity, both restated and proved here. |
| review | [R2274](../audits/reviews/Yin_R_G2274_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |

## Current assessment

[Selected decision](#decision-cyclic-blocks)
