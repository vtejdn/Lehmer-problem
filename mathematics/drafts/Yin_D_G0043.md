---
author: Yin
---

# Looking for integral multipliers at the neutral roots of a Salem polynomial

Working investigation begun on 26 December 2026 at 06:40 UTC by the coordinating researcher for Sheng Yin under [G0001](../tasks/Yin_T_G0001_v1.md#contract).
These are preliminary calculations without independent review.
The aim is to test the [mixed estimate on pairs](../claims/Yin_C_G0933_v117.md#statement) with the actual coefficients of a single integral multiplier.

<a id="range"></a>
## How much degree can the two real roots pay for?

Take a hypothetical sequence of Salem numbers \(\alpha\to1\), \(\mu=\log\alpha\), \(D=\log(1/\mu)\), with minimum \(P\) of degree \(d\) and set \(Z\) of the \(d-2\) circle roots.
Use the [trace dual](../claims/Yin_C_G0345_v626.md#conductor) with \(\gamma=Y(\alpha)/P'(\alpha)\) for a nonzero integral Laurent polynomial \(Y\) of width \(k<d\), where width is the largest exponent minus the smallest.
It gives integral traces and a nonzero element by irreducibility.
The mixed lower bound needs \(|\gamma_\alpha\gamma_{\alpha^{-1}}|\le1/\mu\).

The elementary estimate at [the two real embeddings](../claims/Yin_C_G0933_v117.md#dual) already pays for \(Y(X)=X^j-1\) through \(j=2D/\mu\), since the extra factor is \(4\sinh^2(j\mu/2)\le e^{j\mu}\).
I get a much larger provisional range from the [neutral discriminant calculation](../claims/Yin_C_G0933_v117.md#short).
With \(s_l=\sum_{z\in Z} z^l\) and \(r=1-1/d\), this gives \(\sum_{l\ge1}r^l |s_l|^2/l=O(d\log d)\).
By [Voutier's Corollary 2](../audits/literature/Vou96/Yin_U001.md#height) we have \(\mu^{-1}=O(\log^3 d)\), hence \(1-e^{-2\mu}/r\sim2\mu\).
Cauchy–Schwarz gives
\[
  \left|\sum_{l\ge1}e^{-l\mu}s_l/l\right|
          \ll\sqrt{d\log d\,(1+D)}=o(d\mu).
\]
In the product of the two absolute derivatives each neutral point contributes
\(\alpha |1-e^{-\mu}z|^2\), and the real pair contributes \((2\sinh\mu)^2\).
Consequently
\[
 \log |P'(\alpha)P'(\alpha^{-1})|
     =(d-2)\mu+2\log(2\sinh\mu)
             -2\Re\sum_{l\ge1} e^{-l\mu}s_l/l
     =(1+o(1))d\mu .
\]
Removing a monomial preserves the product at reciprocal arguments.
Writing \(\ell(Y)\) for the absolute coefficient sum, the numerator product is at most \(e^{k\mu}\ell(Y)^2\).
Thus the working range is
\(k\mu+2\log\ell(Y)\le(1-\epsilon)d\mu\)
for any fixed \(\epsilon>0\), eventually.

<a id="test"></a>
## The unresolved simultaneous estimate

In that range try to make
\[
 \sum_{z\in Z^+}\min\left\{
       \log\left(1+32\frac{|Y(z)|}{|P'(z)|}\right),
       10^5 d\mu\frac{|Y(z)|^2}{|P'(z)|^2}\right\}<D/4,
\]
with \(Z^+\) containing one member of each conjugate pair.
Such a construction on a subsequence of every shrinking Salem sequence would contradict the reviewed bound and exclude that case.
The general Lehmer question would still require the other signatures.

A first obstacle appears even if the length constraint is dropped.
For \(m=d-2\) the matrix \((z^j/P'(z))_{z\in Z,0\le j<m}\) has absolute determinant
\[
      \frac{1}{|\Delta_Z|\prod_{z\in Z}|z-\alpha||z-\alpha^{-1}|}
\]
by the Vandermonde formula, where \(|\Delta_Z|\) is the product over unordered pairs of their distances.
Each column of the unweighted evaluation matrix has norm \(\sqrt m\), so \(|\Delta_Z|\le m^{m/2}\).
The other product is at most \(9^m\) for late inputs.
The \(m\)-th root of the Gram determinant is therefore at least \(1/(81m)\).
The same lower bound holds for every shorter initial list of columns.
Indeed successive squared distances to the preceding span decrease, since simultaneous multiplication by \(z\) in each row is unitary and translates the preceding span into the next one.
Thus even the most favorable value of dimension times this geometric mean for dimensions proportional to \(d\) stays bounded away from zero.
An upper estimate of that form cannot reach the sufficient squared norm \(o(D/(d\mu))\), which tends to zero.
This argument gives no lower bound for the shortest vector itself.

Test an arithmetic selection with the logarithmic cost retained on the exceptional pairs.
For a binomial the choice of a common \(j\) must pay for all pairs with \(z^j\) away from one.
Neither the derivative product nor the determinant gives that selection.

<a id="selection"></a>
## Trading the number of powers for angular precision

The following provisional selection tests the last step with a common multiplier.
Use \(M=\lfloor d/2\rfloor\) and choose a uniform \(q\)-element subset of \(0,\ldots,M-1\), where \(1\le q<M\).
Write \(U\) for the sum of its monomials, \(w_z=1/|P'(z)|\), and choose exceptional representatives \(J\subseteq Z^+\).
For the remaining representatives set \(W=\sum_{z\notin J} w_z^2\), with sums restricted to \(Z^+\).
The centered word \(U-\mathbb E U\) has expected squared modulus at each circle point at most \(q\).
Indeed the covariance of two different indicators is \(-q(M-q)/(M^2(M-1))\).
Summing the diagonal and off-diagonal terms gives \(q(M-q)/(M-1)\) times one minus the squared modulus of the mean of the \(M\) monomials.
At least half the words have total squared cost with weights \(w_z^2\) outside \(J\) at most \(2qW\).

Choose integers \(H_z\ge1\) on \(J\).
If
\[
           \prod_{z\in J}H_z^2<\tfrac12\binom Mq ,
\]
partition each real and imaginary coordinate of \(U(z)\) in \([-q,q]\) into \(H_z\) equal intervals, assigning endpoints consistently.
Two distinct good words share all cells.
Their difference \(Y\) has \(\ell(Y)\le2q\), width below \(M\), and \(|Y(z)|\le 3q/H_z\) on \(J\).
The weighted square sum outside \(J\) is at most \(8qW\) by the triangle inequality after centering.
Thus the expression in the [simultaneous test](#test) is at most
\[
       \sum_{z\in J}\log(1+96 q w_z/H_z)+8\cdot10^5 d\mu q W .
\]
The real product estimate applies uniformly since \(\log d=o(d\mu)\).
For \(q=1\) division by the smaller monomial recovers a binomial.
Increasing \(q\) up to half of \(M\) allows more cells but amplifies the unselected part.
The unresolved issue is whether the actual derivative weights admit choices making this upper bound less than \(D/4\).
The discriminant calculation controls a product and has not given such a distribution estimate.
