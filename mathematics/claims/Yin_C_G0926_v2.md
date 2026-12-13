---
author: Yin
---

# A lower bound for the cost of lifting Frobenius on the original order

<a id="statement"></a>
## The precision bound

Let \(\alpha\) be a nontorsion algebraic unit of degree \(d\), \(K=\mathbb Q(\alpha)\), \(L=\mathbb Z[\alpha]\), \(P\) its monic minimum and \(\mu=m(P)\) its [total logarithmic Mahler measure](../tasks/Yin_T_G0002_v1.md#contract).
Write \(m_z\) for multiplication by \(z\in K\) and \(T=m_\alpha\).
Give the source and target copies of \(L\) any Euclidean metrics of covolume one making \(T\) normal, possibly different on the two copies.
**Definition.** For a rational linear map \(B\) between the rational spans of two Euclidean lattices \(L_s,L_t\) of covolume one, define
\[
 \begin{split}
 D_B&=\{x\in L_s:Bx\in L_t\},\qquad I_B=[L_s:D_B],\\
 h(B)&=\log I_B+E(B),\qquad E(B)=\sum_{s_i(B)>1}\log s_i(B),
 \end{split}                                                       \tag{1}
\]
where \(s_i(B)\) are the singular values.
The index is finite since clearing denominators puts a nonzero integer multiple of the source lattice in the domain \(D_B\).
For a rational isomorphism \(A\) of the two copies of \(K\), the [graph formula](Yin_C_G0926_v1.md#graph) gives
\[
             \frac{h(A)}d\le H_g(A)\le\frac{h(A)}d+\tfrac12\log2    \tag{2}
\]
by bounding \(\sqrt{1+s^2}/\max(1,s)\) between one and \(\sqrt2\).

Let \(p\) be a prime with \(P\) squarefree modulo \(p\).
For an integer \(j\ge0\) put \(a=p^j\), \(q=p^{j+1}\).
Suppose \(A\) is invertible over \(\mathbb Z_p\) on \(L_p=L\otimes\mathbb Z_p\) and
\[
                          A T^a\equiv T^{pa} A\pmod q               \tag{3}
\]
as maps on \(L_p\).
For every such \(A\), if
\[
          \frac{p(p+1)\mu}{d}<\frac74\log p-\log 2,                \tag{4}
\]
then
\[
 \boxed{\displaystyle
                  \frac{h(A)}d\ge\frac{\log q-\log2-257\mu}{32}.}   \tag{5}
\]
Denominators away from \(p\) are allowed, and their full index enters (1).
The right side uses the original measure \(\mu\), even for arbitrarily large \(a\mu\).
In particular, at fixed \(p\) on families of bounded \(\mu\), growing \(d\) and \(j\to\infty\) with squarefree reduction, neither \(h(A)/d\) nor \(H_g(A)\) can be \(o(\log q)\).
The proof uses the [simultaneous lattice inequality](Yin_C_G0926_v1.md#statement) for the original action and a finite sequence of translates of a rational subspace.

<a id="window"></a>
## An almost invariant subspace on a finite interval

Let \(U\) be an invertible linear map on a space of dimension \(2d\) over a field, \(d\ge1\).
Let \(G\) have dimension \(d\) and put \(N=8d\).
Suppose that
\[
           d-\dim(G\cap U^n G)\le r<d/8\qquad(0\le n<N).            \tag{6}
\]
For a subspace \(W\) put
\[
          f(W)=\sum_{n=0}^{N-1}\dim(W\cap U^nG),\qquad
          F_c(W)=f(W)-c\dim W.
\]
There are an integer \(c\) with \(4d<c\le6d+1\) and a proper nonzero \(U\)-invariant subspace \(W\) such that
\[
                    F_c(W)=\max_Z F_c(Z)\ge F_c(G)>0.             \tag{7}
\]
In particular, if \(\dim W=d\), then \(\dim(W\cap G)\ge d-r\), since all \(N\) intersections in \(f(W)\) have the same dimension.

The motivation is the full-orbit problem of David Kazhdan and Alexander Polishchuk, [KP23, *Almost invariant subspaces and operators*](https://par.nsf.gov/servlets/purl/10521213), *Pure and Applied Mathematics Quarterly* 19 (2023), pp. 1975–1983, Theorem A on p. 1975 and the operator application in Theorem B on p. 1976.
The greatest minimizer in Alexander Polishchuk and Jack Ryan, [PR26, *Almost Invariant Elements in Modular Lattices and Subspaces*](https://arxiv.org/pdf/2612.00906v1#page=6), Theorem 3.1, pp. 6–7, minimizes a sum of symmetric rank distances over a finite orbit.
For our list the sum of these distances from \(W\) is \(N\dim W+Nd-2f(W)\), so the corresponding minimization amounts to maximizing \(F_{N/2}\).
Here the list can change under \(U\).
We vary the coefficient \(c\) to absorb the change at its endpoints.
Neither full-orbit theorem is required in the argument.

For each fixed subspace \(H\), the function \(g_H(Z)=\dim(Z\cap H)\) satisfies
\[
       g_H(X+Y)+g_H(X\cap Y)\ge g_H(X)+g_H(Y),
\]
since \((X\cap H)+(Y\cap H)\subseteq(X+Y)\cap H\).
Thus the same inequality holds for \(F_c\), since dimension is additive in this identity.
The maximum exists because the two integer quantities \(f(Z),\dim Z\) take finitely many values.
The maximizers are closed under sums and intersections.
A maximizer of largest dimension therefore contains all the others.
Denote it by \(W_c\).

For \(c<c'\), let \(X=W_c\), \(Y=W_{c'}\).
Then
\[
  0\ge F_c(X+Y)-F_c(X)\ge F_c(Y)-F_c(X\cap Y)
       \ge(c'-c)\big(\dim Y-\dim(X\cap Y)\big),
\]
where the last inequality uses maximality of \(Y\) for \(F_{c'}\).
Thus \(W_{c'}\subseteq W_c\).
Let \(\widetilde F_c\) use the shifted list \(UG,\ldots,U^NG\), so its greatest maximizer is \(UW_c\).
For \(X\subseteq Z\) we have
\[
       \widetilde F_c(Z)-\widetilde F_c(X)
                \le F_{c-1}(Z)-F_{c-1}(X).
\]
Indeed \(g_G\) is removed and has nonnegative increment, while the added \(g_{U^NG}\) has increment at most \(\dim Z-\dim X\) by injection of the quotient into \(Z/X\).
Taking \(X=W_{c-1}\), \(Y=UW_c\) gives
\[
 \begin{split}
  0&\ge F_{c-1}(X+Y)-F_{c-1}(X)\\
   &\ge\widetilde F_c(X+Y)-\widetilde F_c(X)\\
   &\ge\widetilde F_c(Y)-\widetilde F_c(X\cap Y)\ge0 .
 \end{split}
\]
Consequently \(X+Y\) also maximizes \(F_{c-1}\), so \(UW_c\subseteq W_{c-1}\).

Among the \(2d+1\) integer steps \(c=4d+1,\ldots,6d+1\), one has \(W_c=W_{c-1}\), since there can be at most \(2d\) strict drops.
Then \(UW_c=W_c\) by invertibility.
By (6),
\[
         F_c(G)\ge N(d-r)-cd>(7d-c)d\ge0.
\]
The zero and whole subspaces have values \(0\) and \((N-2c)d<0\), respectively.
This proves (7).

<a id="graphs"></a>
## Two uses of the finite interval on graphs

Use rational subspaces of \(K\oplus K\).
Let \(B\) be an invertible rational map on \(K\), \(Z\) an invertible rational operator on the second copy, and \(G\) the graph of \(B\).
With \(U=T\oplus Z\),
\[
                 d-\dim(G\cap U^nG)=\operatorname{rank}(Z^nB-BT^n).
                                                                    \tag{8}
\]
Indeed points of \(U^nG\) are \((T^nx,Z^nBx)\) with first coordinate parametrized bijectively by \(x\).
Assume the ranks in (8) are at most \(r<d/8\) through \(0\le n<N\).

First take \(Z=T\).
A \(U\)-invariant rational subspace is closed under the diagonal action of \(\mathbb Q[T]=K\).
Hence the proper nonzero \(W\) in (7) is a \(K\)-line, of rational dimension \(d\).
It has intersection of dimension at least \(d-r\) with the graph, so it cannot be either coordinate line.
It is the graph of multiplication by some nonzero \(z\in K\).
Consequently
\[
                        \operatorname{rank}(B-m_z)\le r.           \tag{9}
\]

Second, take \(Z=m_z\) for any \(z\ne0\) in \(K\).
Under the same rank hypothesis (8), \(z\) must be conjugate to \(\alpha\).
If its minimal polynomial differs from \(P\), the two minimal polynomials are coprime.
Polynomial expressions in \(U\) then give both coordinate projections, and every invariant \(W\) splits as \(W_1\oplus W_2\).
By irreducibility \(W_1=0\) or \(K\).
When \(W_1=0\) the graph has zero intersection with \(W\), giving \(F_c(W)\le0\) by invariance.
When \(W_1=K\), write \(s=\dim_{\mathbb Q}W_2\).
Now the intersection has dimension \(s\) by invertibility of \(B\), and
\[
                  F_c(W)=Ns-c(d+s)\le(N-2c)d<0
\]
since \(s\le d\) and \(c<N\).
Both alternatives contradict (7).

Once \(z\) is conjugate to \(\alpha\) in \(K\), let \(\sigma\) be the field automorphism with \(\sigma(\alpha)=z\).
The map \((x,y)\mapsto(x,\sigma^{-1}y)\) transforms \(U\) into \(T\oplus T\).
Applying (9) to the transformed graph gives \(\operatorname{rank}(B-m_b\sigma)\le r\) for some \(b\in K^\times\), by composing the approximating multiplication on the left with \(\sigma\).

<a id="height"></a>
## Ranks of rational maps with local divisibility

For rational maps between the given Euclidean lattices one has
\[
 \begin{split}
 h(BC)&\le h(B)+h(C),\\
 h(B+C)&\le h(B)+h(C)+s\log2,\qquad s=\operatorname{rank}(B+C),\\
 h(B^{-1})&=h(B)\qquad\text{for an isomorphism}.
 \end{split}                                                       \tag{10}
\]
For the product, first restrict to \(D_C\), then take the kernel of \(x\mapsto Cx\bmod D_B\) there.
The index of the resulting domain is at most \(I_C I_B\).
For a sum take \(D_B\cap D_C\), of index at most \(I_B I_C\).
For a product use \(\wedge^k(BC)=(\wedge^k B)(\wedge^k C)\) and the [exterior norm formula](Yin_C_G0926_v1.md#statement).
For sums, factor through the diagonal map into two copies, \(B\oplus C\) and addition.
The first and last maps have norm \(\sqrt2\), so their exterior norms together cost at most \(2^k\) at degree \(k\le s\), and \(E(B\oplus C)=E(B)+E(C)\).
For the inverse, \(D_{B^{-1}}=BD_B\), so \(I_{B^{-1}}=|\det B| I_B\) in covolume-one metrics.
Inverting the singular values gives \(E(B^{-1})=E(B)-\log|\det B|\).
This proves (10).

Suppose now that \(C\) is a rational endomorphism of the target copy of \(K\) of rank \(s\) and \(C L_p\subseteq q L_p\).
Then
\[
                         h(C)\ge s(\log q-\mu).                    \tag{11}
\]
The case \(s=0\) is immediate.
For \(s>0\), let \(J=L\cap\ker C\) and \(W=L\cap\operatorname{im} C\).
For \(x\in D_C\), the vector \(Cx\) belongs to \(L\cap qL_p=qL\), the equality following in any lattice basis since \(q\) is a power of \(p\).
Also \(Cx/q\) belongs to the rational image of \(C\).
Thus \(CD_C\subseteq qW\).
Writing \(\lambda_{\min},\lambda_{\max}\) for the extreme slopes of the target lattice, the [sublattice and quotient bounds](Yin_C_G0926_v1.md#filtration) give
\[
              \log\operatorname{vol}(CD_C)\ge s\log q+s\lambda_{\min}.
\]
In \(L/J\) the image \((D_C+J)/J\) has index at most \(I_C\), and \(C\) induces an isomorphism from this image onto \(CD_C\).
With the quotient metric on the source, its real volume factor is the product of the \(s\) nonzero singular values of \(C\).
Therefore
\[
              \log\operatorname{vol}(CD_C)
                       \le \log I_C+s\lambda_{\max}+E(C).
\]
Since \(T\) on this copy is normal with irreducible characteristic polynomial \(P\), [the slope range bound](Yin_C_G0926_v1.md#statement) gives \(\lambda_{\max}-\lambda_{\min}\le\mu\).
Subtracting proves (11).

<a id="local"></a>
## What the congruence implies on the original order

The ring \(L/pL=\mathbb F_p[t]/(\overline P)\) is a product of finite fields by squarefreeness.
The \(p\)-power map is an automorphism on each factor, being an injective endomorphism of a finite field.
Consequently \(1,\alpha^a,\ldots,(\alpha^a)^{d-1}\) and likewise the list for \(\alpha^{pa}\) are bases modulo \(p\).
Both are bases of \(L_p\) since their determinants in the original power basis are units at \(p\).
In particular both powers still have degree \(d\).
The rational map identifying these two lists is an example of a lift as in (3).
Indeed it is invertible at \(p\), and the companion matrices in these lists agree modulo \(q\) by the [coefficient congruence](Yin_C_G0911_v1.md#digits).
The argument here applies to the [finite étale setting](Yin_C_G0241_v1.md#direct-etale-frobenius-lift) and uses only the bases modulo \(q\).
The assertion (5) covers arbitrary lifts satisfying (3).

For \(0\le i<N\) put \(B_i=AT^iA^{-1}\) on the target.
There is an integral polynomial \(f_i\) with \(T^i\equiv f_i(T^a)\bmod q\), by expressing \(\alpha^i\) in the first of the \(p\)-adic bases and lifting the coefficients modulo \(q\).
Thus
\[
 B_i\equiv f_i(T^{pa})\pmod q,\qquad
 B_i\equiv f_i(T^a)^p\equiv T^{ip}\pmod p.                          \tag{12}
\]
For the second congruence use the characteristic-\(p\) identity on the reduction of the polynomial.
In particular \(C_{ik}=T^kB_i-B_iT^k\) sends \(L_p\) into \(qL_p\) for all \(0\le i,k<N\).
These congruences require no assertion that local Frobenius acts globally on \(K\).

We will also use the fact that every algebraic integer \(z\in K\) belongs to \(L_p\) under \(K\to K\otimes\mathbb Q_p\).
Indeed the trace matrix \((\operatorname{Tr}_{K/\mathbb Q}(\alpha^{u+v}))_{0\le u,v<d}\) has determinant \(\operatorname{disc}P\) by the Vandermonde formula.
This determinant is prime to \(p\) because the roots of \(\overline P\) are distinct.
The traces \(\operatorname{Tr}_{K/\mathbb Q}(z\alpha^u)\) are rational algebraic integers and hence integers.
Solving this trace system for the power-basis coordinates of \(z\) proves the assertion.

<a id="precision"></a>
## The precision estimate

Let \(r_{ik}=\operatorname{rank}C_{ik}\).
The map \(T^\ell\) on either copy is a lattice automorphism with \(h(T^\ell)=\ell\mu\) for \(\ell\ge0\), by normality.
By (10), \(h(B_i)\le 2h(A)+i\mu\).
Apply (10) to the difference defining \(C_{ik}\), then (11) to that difference using (12).
This gives
\[
        r_{ik}(\log q-\mu-\log2)\le 4h(A)+2(i+k)\mu
                                      \le 4h(A)+32d\mu .           \tag{13}
\]
If (5) fails, then
\[
 4h(A)+32d\mu
 <\frac d8(\log q-\log2-257\mu)+32d\mu
 =\frac d8(\log q-\mu-\log2).
\]
In particular the parenthesis is positive and \(r=\max_{i,k<N}r_{ik}<d/8\), with indices starting at zero.

For every \(i<N\) use (8)–(9) with \(B=B_i\), \(Z=T\), and the translate exponent \(k\).
This gives \(z_i\in K^\times\) with \(\operatorname{rank}(B_i-m_{z_i})\le r\).
We have \(z_0=1\), since \(B_0\) is the identity and every nonzero multiplication on \(K\) has rank \(d\).
For \(i,k\ge0\) with \(i+k<N\), write
\[
 B_iB_k-m_{z_i z_k}=(B_i-m_{z_i})B_k+m_{z_i}(B_k-m_{z_k}).
\]
The rank is at most \(2r\).
Since \(B_iB_k=B_{i+k}\), the rank of \(m_{z_{i+k}-z_i z_k}\) is at most \(3r<d\), so \(z_{i+k}=z_i z_k\).
It follows that \(z_i=z^i\) with \(z=z_1\).
Thus \(\operatorname{rank}(m_z^i A-AT^i)\le r\) for the same \(0\le i<N\), by multiplying \(m_{z_i}-B_i\) by \(A\).
The second use of (8), now for \(B=A\) and \(Z=m_z\), proves that \(z\) is conjugate to \(\alpha\).
It also bounds the rank distance from \(A\) to \(m_b\sigma\) by \(r\) for some \(b\ne0\) and \(\sigma(\alpha)=z\).
Only the conjugacy and the rank estimate for \(B_1\) are needed below.

By the trace system above, \(m_z\) acts integrally on \(L_p\).
Since \(B_1\equiv T^p\bmod p\) by (12), multiplication by \(\Delta=z-\alpha^p\) on \(L/pL\) has rank at most \(r\).
Indeed all minors of size \(r+1\) of the \(p\)-integral matrix \(m_z-B_1\) vanish before reduction.
Factor
\[
 z^p-\alpha^{p^2}=\Delta\,\Xi,\qquad
 \Xi=\sum_{\ell=0}^{p-1}z^{p-1-\ell}(\alpha^p)^\ell .
\]
In characteristic \(p\) the polynomial \(\sum_{\ell=0}^{p-1}X^{p-1-\ell}Y^\ell\) equals \((X-Y)^{p-1}\), so multiplication by \(\Xi\) also has rank at most \(r\) modulo \(p\).
This polynomial identity allows \(\Delta\) to be a zero divisor modulo \(p\).

Each multiplication determinant is divisible by \(p^{d-r}\) over \(\mathbb Z_p\).
Indeed row operations invertible modulo \(p\) can be lifted to invertible operations over \(\mathbb Z_p\) leaving at least \(d-r\) rows divisible by \(p\).
Both determinants are rational integer norms because \(\Delta,\Xi\) are algebraic integers.
Here \(\mu>0\) by [Kronecker's theorem](../audits/literature/MV226/Yin_U001.md#mv226-kronecker-algorithm).
Their product is nonzero, since over the \(d\) embeddings of \(K\) the sums of positive logarithms for \(z^p,\alpha^{p^2}\) are \(p\mu,p^2\mu\), respectively.
At each embedding bound the absolute difference by twice the product of the two moduli truncated from below at one.
We obtain
\[
  \frac74 d\log p<2(d-r)\log p
     \le\log|N_{K/\mathbb Q}(z^p-\alpha^{p^2})|
     \le d\log2+p(p+1)\mu .
\]
This contradicts (4) and proves (5), including \(p=2\).

<a id="salem"></a>
## A growing family of Salem minima

For a positive integer \(h\) put
\[
 P_h(Z)=\frac{Z^{60h+2}(Z^3-Z-1)-(1-Z^2-Z^3)}{Z^5-1}.
\]
These [irreducible Salem minima](Yin_C_G0345_v286.md#statement) have degree \(d_h=60h\) and exterior roots \(\beta_h\) increasing to the plastic number \(\theta<2\).
They are [squarefree at two and three](Yin_C_G0345_v287.md#small-primes) for every \(h\).
For either prime, \(\mu_h=\log\beta_h\) satisfies
\[
       p(p+1)\mu_h/d_h<\tfrac15\log2
                <\tfrac74\log p-\log2 .
\]
On each original order \(\mathbb Z[\beta_h]\) the lifts in (3) exist for every \(j\), and for all of them
\[
       H_g(A)\ \ge\ \frac{(j+1)\log p-\log2-257\log\theta}{32}.
\]
In particular this obstruction holds uniformly even if \(h\) and \(j\) tend to infinity together.
The measures here converge to \(\log\theta>0\).
The family disproves a general \(o(\log q)\) lifting bound under bounded original measure and squarefree reduction.

<a id="small-degree"></a>
## A boundary case for the numerical hypothesis

One cannot omit (4) in (5) without a replacement.
Take \(\alpha=(3+\sqrt5)/2\), \(P(Z)=Z^2-3Z+1\), \(p=2\) and let \(A\) be field conjugation.
The reduction is squarefree and \(A(\alpha)=3-\alpha\equiv\alpha^2\bmod 2L\).
Squaring a congruence modulo \(2^s\), \(s\ge1\), raises the guaranteed precision to \(2^{s+1}\) by factoring the difference of the squares.
This proves (3) for every \(j\), since conjugation preserves \(L\).
Give both copies the same Euclidean metric from the two real embeddings, rescaled to covolume one.
Then \(T\) is diagonal and \(A\) permutes the coordinates.
Thus \(h(A)=0\) and \(H_g(A)=\tfrac12\log2\) for all \(j\), whereas the right side of (5) tends to infinity.
Here \(p(p+1)\mu/d=3\log\alpha>\tfrac34\log2\), so (4) fails.

<a id="scope"></a>
## Scope and inputs

This project deduction for Yin's [unrestricted problem](../tasks/Yin_T_G0001_v1.md#contract) was proposed and developed by the strategy delegate on 2026-12-12 UTC.
The finite-window argument adapts the minimization idea cited above and proves the needed rank statements directly.
The lattice bounds in (11) use the [filtration and slope argument](Yin_C_G0926_v1.md#crossings).
The power congruence supplies existence of lifts, while the two Salem results supply the explicit input test.
The estimate is on the original order with squarefree reduction.
It leaves open the behavior of other lattices, repeated reduction and the interval between the coefficient in (5) and the [coefficient \(1/2\) in the graph test](Yin_C_G0926_v1.md#powers).

## Assessment history

### Decision precision-cost

| Field | Value |
| --- | --- |
| date | 2026-12-12T17:56 |
| status | proved |
| reason | Local divisibility controls the ranks of commutators after charging the full denominator index. Twice applying the finite-interval argument would turn uniformly small ranks into a field conjugate, contradicting the original norm bound under (4). |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Cost](#statement) | The graph comparison and (5) for arbitrary rational lifts on the original order in the stated metrics. Almost invariant subspaces in a space of twice the given dimension. Both primes, every indicated delay and all lifts in the given class. Failure on removing the numerical condition entirely. |
| argument | [Finite interval](#window) | Greatest maximizer, nesting, endpoint loss, number of drops and exclusion of the endpoints. |
| argument | [Graph applications](#graphs) | Approximation by multiplication and recovery of a conjugate. |
| argument | [Rational maps](#height) | Product, sum, inverse, domain indices and full image divisibility. |
| argument | [Local statement](#local) | Both local bases, existence of lifts, commutation and trace duality. |
| argument | [Norm contradiction](#precision) | Rank propagation, compatibility, conjugacy and the two factors modulo the prime. |
| argument | [Growing family](#salem) | Squarefreeness, measure and numerical condition. |
| argument | [Boundary case](#small-degree) | Quadratic conjugation and each step of the lift. |
| dependency | [Expansion](Yin_C_G0926_v1.md#statement) | Singular values and the normal irreducible slope range. |
| dependency | [Subquotients](Yin_C_G0926_v1.md#filtration) | Both extreme slopes for a lattice and its primitive quotients. |
| dependency | [Exterior argument](Yin_C_G0926_v1.md#crossings) | Simultaneous estimate with the original automorphism. |
| dependency | [Graph height](Yin_C_G0926_v1.md#graph) | Formula (4) only. |
| dependency | [Companions](Yin_C_G0911_v1.md#digits) | Coefficient congruence on the two powered bases. |
| dependency | [Salem minima](Yin_C_G0345_v286.md#statement) | Irreducibility, degree and upper measure bound. |
| dependency | [Reduction](Yin_C_G0345_v287.md#small-primes) | Squarefreeness at two and three. |
| review | [Independent review](../audits/reviews/Yin_R_G1492_v1.md#finding) | Whole proof, both examples and the required v1 interfaces; the use of Kronecker is now explicit. |

## Current assessment

[Selected decision](#decision-precision-cost)
