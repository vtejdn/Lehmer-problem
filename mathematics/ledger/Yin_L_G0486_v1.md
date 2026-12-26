---
author: Yin
---

# The loss from clustered Taylor orders in a Wronskian estimate

<a id="question"></a>
## What does Jensen's formula give for a single minor?

On 2026-12-26 UTC I tested this approach as agent-S for Sheng Yin under the [individual decision](../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns), the [common Lehmer contract](../tasks/Yin_T_G0002_v1.md#contract) and the [initial coefficient strategy](../strategies/Yin_S_G0025.md#mechanism).
I recorded the calculation at 2026-12-26T14:19 UTC as an unreviewed exploratory attempt.
The Wronskian avoids the dependence on the order of the root incurred by the [product over rotations](../claims/Yin_C_G0917_v100.md#rotations).
Estimating each minor separately loses a factor when the orders at which the rank increases are close together.
In the [example below](#clustering) the minor has absolute value one and the loss in its logarithmic upper bound is \(3\log m+O(1)\).

Use the [setting of C917 v100](../claims/Yin_C_G0917_v100.md#statement) with natural logarithms, probability arclength \(\nu\) on the unit circle and total logarithmic Mahler measure \(m(P)\).
For \(X,Y\in\mathbb Z[z]\) of constant term one and positive integers \(b,N\), put
\[
 G=(X/Y)^{1/b},\quad G(0)=1,\qquad
 M=m(X)+m(Y),\quad V=(\deg X+\deg Y)/b,\quad
 T=\frac1b\int\big|\log|X/Y|\big|\,d\nu .
\]
Assume that \(M\le C\), \(V\le CN\) and the coefficients of the germ \(G\) below order \(N\) are integers.
Suppose \(H\in\mathbb C[z,w]\) has at most \(S\) terms, degree at most \(r\) in \(w\), \(H(0,w)\not\equiv0\) and \(H(z,G)=O(z^N)\).
The aim was to obtain \(T\ll_{C,r,S}1\) by finding an integral equation on the same support, in the spirit of the [linear elimination in v97](../claims/Yin_C_G0917_v97.md#span).

<a id="minor"></a>
## Extracting a minor from logarithmic derivatives

Discard the terms of \(H\) of \(z\)-degree at least \(N\).
For each remaining monomial \(z^a w^j\) take the column of coefficients of \(z^aG^j\) in orders \(0,\ldots,N-1\).
Let \(0=k_1<\cdots<k_t<N\) be the successive row indices at which the rank increases.
The first row is nonzero because an unshifted monomial remains.
Put \(n=\max(1,k_t)\), \(q=t(t-1)/2\) and \(D(x_1,\ldots,x_t)=\prod_{i<j}(x_j-x_i)\).

Choose any \(t\) columns \(f_i=z^{a_i}G^{j_i}\) for which \(\Delta=\det([z^{k_h}]f_i)_{h,i=1}^t\ne0\).
Each \(a_i\le k_t\), since a larger shift would give a zero column on these rows.
With \(\theta=z\,d/dz\), form
\[
 A=\det(\theta^p f_i)_{0\le p<t,\,1\le i\le t},
 \qquad W=\frac{A}{\prod_i f_i}.
\]
In the Taylor expansion of \(A\), the contribution from increasing indices \(\ell_1<\cdots<\ell_t\) is
\[
 z^{\sum_h\ell_h}D(\ell_1,\ldots,\ell_t)
                   \det([z^{\ell_h}]f_i)_{h,i=1}^t .
\]
Indeed, expanding by multilinearity and grouping all permutations of the indices gives the determinant of their powers, with coincident indices contributing zero.
A nonzero minor requires \(\ell_h\ge k_h\) for each \(h\), since the rows before \(k_h\) have rank at most \(h-1\).
Thus the unique least sum comes from the chosen rows and
\[
 W=\Delta D(k_1,\ldots,k_t) z^e+O(z^{e+1}),
 \qquad e=\sum_h k_h-\sum_i a_i .
\]
Here \(0\le e\le tn\), since a nonzero determinant term pairs every column with a row of index at least its shift.

Write \(R=\theta\log G=(\theta X/X-\theta Y/Y)/b\).
For \(F_{p,i}=\theta^p f_i/f_i\) one has
\[
 F_{0,i}=1,\qquad F_{p+1,i}=\theta F_{p,i}+(a_i+j_iR)F_{p,i}.
\]
Consequently \(W=\det(F_{p,i})\) is rational even when the germ \(G\) has no global branch.
Each row \(p\) has poles of order at most \(p\) at zeros of \(XY\) and no other finite poles.
The total contribution of poles to Jensen's formula on any circle of radius at most one is at most \(qM\), since \(X(0)=Y(0)=1\).

<a id="estimate"></a>
## The dependence on the distances between indices

Set \(\lambda=e^{-1/n}\).
For \(1\le h<t\) the [dilation argument of v100](../claims/Yin_C_G0917_v100.md#dilation) gives
\[
 \int\log^+\left|\frac{(\theta^h\log G)(\lambda z)}{n^h}\right|\,d\nu(z)
       \ll_h 1+M+\log(1+T).
\]
Here the higher derivatives are those of a local logarithm, independent of its additive constant.
For detail, the [reflected logarithm](../claims/Yin_C_G0917_v86.md#outer) has real part the Poisson extension of \(b^{-1}\log|X/Y|\).
The \(h\)-th Euler derivative of its analytic kernel \((\zeta+z)/(\zeta-z)\) on \(|z|=\lambda\), \(|\zeta|=1\), is bounded by \(C_h|\zeta-z|^{-h-1}\).
The angular integral of this bound is \(O_h((1-\lambda)^{-h})\) by comparison with the integral of \(((1-\lambda)^2+s^2)^{-(h+1)/2}\) over \(|s|\le\pi\).
Thus the reflected term has mean absolute value \(O_h(n^h T)\) before normalization.
For either finite Blaschke product \(B\) removed from \(X,Y\), Cauchy's estimate on disks of radius \((1-\lambda)/2\) gives \(|\theta^j B|\ll_j n^j\) on the comparison circle.
The quotient rule then gives \(|\theta^h\log B|/n^h\ll_h |B|^{-h}\).
The two means of \(-\log|B|\) sum to at most \(M\) by [Jensen's formula](../audits/literature/Hay59/Yin_U001.md#hay59-u001), and the multipliers \(1/b\) have modulus at most one.
These estimates and concavity of \(\log(1+x)\) give the asserted bound.

The recurrence expresses \(F_{p,i}/n^p\) as a fixed polynomial in \(a_i/n,j_i\) and \(\theta^h\log G/n^h\) for \(1\le h\le p\).
Each differentiation followed by division by \(n\) raises the derivative index and its normalizing exponent together.
Since \(a_i/n\le1\) and \(j_i\le r\), expanding the determinant gives
\[
 \int\log^+|W(\lambda z)/n^q|\,d\nu(z)
       \ll_{r,S}1+M+\log(1+T).
\]
Apply Jensen's formula to \(W/z^e\), dropping the contributions of its zeros and using \(e\log(1/\lambda)\le t\).
It follows that
\[
 \log|\Delta|
 \le O_{r,S}\big(1+M+\log(1+T)\big)
      +\sum_{i<j}\log\frac{n}{k_j-k_i}.                         \tag{1}
\]

An unshifted column with nonzero coefficient in \(H\) lies in the span of the other columns.
Choose a basis among those others and express this column in that basis on the rows \(k_h\), which span the row space.
Clearing the determinant in Cramer's rule gives an integral relation with a nonzero unshifted coefficient, since all the entries used are integers.
Its coefficient length is at most \((t+1)\max|\Delta|\) over the minors in (1).
Applying [v99, (1)](../claims/Yin_C_G0917_v99.md#statement) to this relation and absorbing the term \(O_{C,r,S}(\log(1+T))\) into \(T/2+O_{C,r,S}(1)\) leaves
\[
 T\ll_{C,r,S}1+\sum_{i<j}\log\frac{n}{k_j-k_i}
 \ll_{C,r,S}1+\log N .
\]
The first bound is uniform in \(b,N\) if the distances are bounded below by a fixed positive multiple of \(n\), with the constant then depending also on that multiple.

<a id="clustering"></a>
## A minor of absolute value one with a logarithmic loss

Take an integer \(m>2\), any positive integer \(b\), and
\[
 G=(1+z)(1+z^m)(1+z^{2m}),\quad X=G^b,\quad Y=1,\quad N=m+1 .
\]
All roots have modulus one, so \(M=0\), and \(V=3m+1<3N\).
The triangle inequality and invariance of probability arclength under powers give \(T\le3\int|\log|1+z||\,d\nu(z)\).
Since \(G\equiv1+z+z^m\bmod z^{m+1}\), the polynomial
\[
 H=w^2-w-z-z^2-z^m
\]
gives the required contact.
Only the rows \(0,1,2,m\) can be nonzero.
Omitting the column \(z\) gives the matrix on these rows in the order \(G^2,G,z^2,z^m\),
\[
 \begin{pmatrix}
 1&1&0&0\\
 2&1&0&0\\
 1&0&1&0\\
 2&1&0&1
 \end{pmatrix},
 \qquad \Delta=-1 .
\]
Hence these are exactly the rank increases, \(n=m\), \(q=6\), and
\[
 W=\frac{A}{z^{m+2}G^3}
   =-2m(m-1)(m-2)z+O(z^2).
\]
The four polynomials are monic with distinct degrees \(d=(6m+2,3m+1,2,m)\).
Selecting the leading term in every column gives \(\deg A=10m+5\) and leading coefficient \(D(d)\) of absolute value comparable to \(m^6\), since all six differences are comparable to \(m\).

On \(|z|=\lambda=e^{-1/m}\), the mean of \(\log|G|\) is zero.
The circle formula applied to each linear factor of \(A\) bounds its mean logarithm below by \(\log|D(d)|+(10m+5)\log\lambda\).
Thus
\[
 \int\log|W(\lambda z)|\,d\nu(z)
 \ge \log|D(d)|+(9m+3)\log\lambda
 =6\log m+O(1).
\]
The [upper estimate for the normalized determinant](#estimate) gives the matching upper bound since \(q=6\) and \(T\) stays bounded.
The first coefficient gives \(\log|\lambda[z^1]W|=3\log m+O(1)\).
Even using the exact boundary mean, dropping the zeros of \(W/z\) in Jensen's formula therefore loses \(3\log m+O(1)\) in the upper bound for \(\log|\Delta|\).

This example locates the loss in the estimate of one minor.
It gives no obstruction to a uniform bound for \(T\) or to a method that retains the zeros or compares several minors together.
For comparison, [C917 v236, (3)](../claims/Yin_C_G0917_v236.md#statement) obtains the uniform bound by a different argument even without Taylor integrality.
That result is independent of the calculation here.
The test supplies no sparse equation on arbitrary shrinking inputs to the original Lehmer problem.
