---
author: Yin
---

# Prime divisors of the numerator of a periodic trace in a power order

<a id="question"></a>
## Can the trace dual of a power order supply a periodic point?

As agent-S for Sheng Yin I recorded this exploration at 2026-12-26T11:30 UTC under the [G0001 decision](../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) and the [periodic construction in S1](../strategies/Yin_S_G0001.md#adaptive-allocation).
This exploratory argument has had no independent review.

For \(u=\alpha^n\) with monic minimal polynomial \(F\), the choice \(\gamma=1/F'(u)\) makes \(\operatorname{Tr}(\gamma\alpha^j)\) integral at every multiple of \(n\).
Can we use this choice, or replace \(1\) by a numerator whose prime divisors have small total logarithmic weight, to obtain period \(n\) modulo one at all indices?
The calculation below rules out any fixed multiple of \(h(u)\) as a bound for the normalized weight, even with unrestricted multiplicities.

Take a hypothetical sequence of [strict records](../claims/Yin_C_G0933_v35.md#records) \(P\in\mathbb Z[X]\) of degrees \(d\to\infty\).
Thus \(P\) is monic and its [total logarithmic Mahler measure](../tasks/Yin_T_G0002_v1.md#contract) satisfies
\[
 \mu=m(P)=\sum_{P(\beta)=0}\log^+|\beta|
          =\mathfrak m_d<\mathfrak m_{d-1},\qquad \mu\to0^+,
\]
where \(\mathfrak m_j\) is the minimum positive logarithmic Mahler measure among all nonzero integer polynomials of degree at most \(j\).
Here \(\log^+t=\max(0,\log t)\) for \(t>0\), and all logarithms are natural.
Discarding finitely many terms puts us in [C933 v58, (13)](../claims/Yin_C_G0933_v58.md#records).
In particular \(P\) is irreducible and reciprocal, its roots are nontorsion units forming \(d/2\) inverse pairs, and every positive power of a root \(\alpha\) generates \(K=\mathbb Q(\alpha)\).
Consequently \(F(X)=\prod_{P(\beta)=0}(X-\beta^n)\) has degree \(d\) and simple roots.

Fix \(\kappa>0\) and take any integers \(n\ge d^{1+\kappa}\).
For the absolute logarithmic height \(h\) put \(H=h(u)=n\mu/d\), since \(\alpha\) is a unit with \(h(\alpha)=\mu/d\).
Use \(A=\mathbb Z[\alpha]\), \(B=\mathbb Z[u]\) and \(\operatorname{Tr}=\operatorname{Tr}_{K/\mathbb Q}\).
For any \(\gamma\in K^\times\) write
\[
 b=F'(u)\gamma,\qquad
 x_j=\operatorname{Tr}(\gamma\alpha^j)\bmod1\quad(j\in\mathbb Z).
\]
If \(x_{j+n}=x_j\) for every \(j\), we obtain
\[
 \boxed{\quad
   \frac{R_K^+(b)}{H}
    =\frac{1}{n\mu}\sum_{\mathfrak p:\ v_{\mathfrak p}(b)>0}
                         \log N\mathfrak p\ \longrightarrow\ \infty .
 \quad}                                                               \tag{1}
\]
The sum is over nonzero prime ideals of the full ring of integers \(\mathcal O_K\).
The period need not be least or prime.
We allow \(x=0\) and even fractional \(b\), counting only its positive orders.

<a id="periodicity"></a>
## The exact condition on the numerator

For the order \(C=\mathbb Z[\theta]\) of a generator of \(K\) with monic integral minimal polynomial \(G\), its [trace dual](../claims/Yin_C_G0345_v626.md#conductor) is
\[
 C^\vee=\{z\in K:\operatorname{Tr}(zC)\subseteq\mathbb Z\}
          =G'(\theta)^{-1}C .
\]
Indeed Lagrange interpolation gives \(\operatorname{Tr}(\theta^i/G'(\theta))=0\) for \(0\le i<d-1\) and \(1\) for \(i=d-1\).
The coefficient of \(X^{d-1}\) in the interpolant of \(X^i\) at the roots of \(G\) is the stated trace.
Monic reduction gives integral traces for all higher powers, so the matrix pairing the power basis with its multiples by \(1/G'(\theta)\) has determinant \(\pm1\) by its antidiagonal.
This proves the formula for both orders, which contain the inverses of their respective generators because the two minimal polynomials have constant term \(\pm1\).

The condition \(b\in B\) is equivalent to integrality of all the traces at multiples of \(n\), since the powers of \(u\) span \(B\).
Taking differences at distance \(n\) and using that the powers of \(\alpha\) span \(A\) gives
\[
 \begin{aligned}
 x_{j+n}=x_j\ \text{for all }j
 &\ \Longleftrightarrow\ (u-1)\gamma\in A^\vee\\
 &\ \Longleftrightarrow\ (u-1)b=c\,a\quad\text{for some }a\in A,\qquad
                c=\frac{F'(u)}{P'(\alpha)} .
 \end{aligned}                                                        \tag{2}
\]
Here \(a\ne0\) since \(u\ne1\) and \(\gamma\ne0\).
For a periodic trace, \(b\in B\) therefore amounts to \(x_0=0\).
The ideal \(cA\) is the [conductor of \(B\) in \(A\), C147 v227, (17)](../claims/Yin_C_G0147_v227.md#conductor).
We will use its individual factors
\[
 c=\prod_{\substack{P(\beta)=0\\\beta\ne\alpha}}c_\beta,\qquad
 c_\beta=\frac{u-\beta^n}{\alpha-\beta}
         =\sum_{k=0}^{n-1}\alpha^{n-1-k}\beta^k.                     \tag{3}
\]
The equality follows by differentiating the two root products at their simple roots.
Every \(c_\beta\) is a nonzero algebraic integer.

<a id="weights"></a>
## Prime ideal weights and the input for powers

For a number field \(E\) of degree \(D\) and \(z\in E^\times\), write \(v_{\mathfrak q}\) for the integer order at a nonzero prime ideal of \(\mathcal O_E\), and set
\[
 \ell_{\mathfrak q}=\frac{\log N\mathfrak q}{D},\qquad
 L_E(z)=\frac{\log|N_{E/\mathbb Q}z|}{D}
       =\sum_{\mathfrak q}v_{\mathfrak q}(z)\ell_{\mathfrak q},
 \qquad
 R_E^+(z)=\sum_{v_{\mathfrak q}(z)>0}\ell_{\mathfrak q}.
\]
Here \(L_E\) uses signed orders on fractional elements.
For algebraic integers \(z\ne0\) we have \(R_E^+(z)\le L_E(z)\le h(z)\).
In the [absolute height convention](../audits/literature/Ope26u/Yin_U001.md#normalization), \(h(z)\) for such \(z\) averages \(\log^+|\sigma z|\) over all \(D\) embeddings, including both members of each complex pair.

If \(E\subseteq E'\), then for \(z\in E^\times\)
\[
 L_{E'}(z)=L_E(z),\qquad R_{E'}^+(z)\le R_E^+(z).                    \tag{4}
\]
For each prime \(\mathfrak Q\) over \(\mathfrak q\) with relative ramification index \(e\) and residue degree \(f\), the [extension formulas](../claims/Yin_C_G0933_v45.md#proof) give \(v_{\mathfrak Q}(z)=e\,v_{\mathfrak q}(z)\) and \(\log N\mathfrak Q=f\log N\mathfrak q\).
Summing over the primes above \(\mathfrak q\) gives \(\sum ef=[E':E]\) and \(\sum f\le [E':E]\), which proves both assertions after division by \([E':\mathbb Q]\).

We use [C933 v58, (B) and (C)](../claims/Yin_C_G0933_v58.md#statement) with [the substitution for separate powers in (17)](../claims/Yin_C_G0933_v58.md#powered).
For any fixed integer \(s\ge1\) take roots \(\xi_1,\ldots,\xi_s\) from distinct inverse pairs, \(E=\mathbb Q(\xi_1,\ldots,\xi_s)\) and \(y_i=\xi_i^n\).
The \(y_i\) are units of height \(H\).
Writing \(\delta_E=D^{-1}\log|\operatorname{disc}E|\), the bounds there give
\[
 D\le d^s,\qquad \delta_E\le s\log d+2s\mu,\qquad
 H>\frac{2d^\kappa}{\log^3(3d)} .
\]
Thus \(D^{\kappa/(2s)}(1+\delta_E)=o(H)\).
For \(0\ne k\in\mathbb Z^s\), (17) gives
\[
 h(y^k)\ge\frac{b_0-s}{b_0-1}\|k\|_\infty H ,
\]
where the [block size](../claims/Yin_C_G0933_v58.md#galois) \(b_0=d^{1-o(1)}\) tends to infinity.
This verifies hypothesis (A) of that result.
The polynomials to which we apply (B) and (C) have fixed support and coefficients \(\pm1\), so their terms have common order zero at every finite prime.
For such a polynomial \(G\) with support \(\mathcal S\), (B) gives
\[
 L_E(G(y))=h([y^\nu]_{\nu\in\mathcal S})+o(H).
\]
For squarefree \(G\), (C) gives the same formula for \(R_E^+(G(y))\).
The height on the right averages \(\log\max_{\nu\in\mathcal S}|\sigma(y^\nu)|\) because all monomials are units.

The [independent review R1999](../audits/reviews/Yin_R_G1999_v1.md#finding) covers these inputs.
Their use of the [relative Jacobian inequality (J) in Ope26u-U001](../audits/literature/Ope26u/Yin_U001.md#jacobian) retains its [acceptance at statement and applicability depth](../audits/literature/Ope26u/Yin_U001.md#jacobian-evidence).
The scalar higher \(abc\) inequality alone does not supply (J).
I have not rechecked its transitive proof or run a proof assistant.

<a id="multiplicity"></a>
## What the norm already gives with multiplicity

By (2) and the [order index identity](../claims/Yin_C_G0147_v227.md#conductor),
\[
 L_K(b)=L_K(c)+L_K(a)-L_K(u-1)
 \ \ge\ \frac{2}{d}\log[A:B]-H-\log2.                                \tag{5}
\]
Indeed \(|N_{K/\mathbb Q}c|=[A:B]^2\), \(a\) is a nonzero algebraic integer and \(|\sigma u-1|\le2\max(1,|\sigma u|)\).
To estimate this index as \(d\) varies, it suffices to control the norms of the individual differences in (3).

For each \(\beta\ne\alpha^{\pm1}\), take \(E_\beta=\mathbb Q(\alpha,\beta)\) and apply (B) with \(s=2\) to \(X_1-X_2\).
Then
\[
 L_{E_\beta}(u-\beta^n)
   = h(u/\beta^n)+o(H)\ge (1-o(1))H
\]
by (17) with \(k=(1,-1)\).
This estimate is uniform over the allowed choices of \(\beta\), since a sequence of worst choices still satisfies the two-root hypotheses.
Also
\[
 0\le L_{E_\beta}(\alpha-\beta)
       \le\log2+h(\alpha)+h(\beta)=\log2+2\mu/d                       \tag{6}
\]
by the triangle inequality at every embedding.
Use (4) to add the norm logarithms in (3) in a common splitting field.
The inverse partner gives a nonnegative contribution because \(c_{\alpha^{-1}}\) is a nonzero algebraic integer.
The other \(d-2\) contributions and (5) give
\[
 L_K(c)\ge (d-2)(1-o(1))H,\qquad
 \sum_{\mathfrak p}\max(v_{\mathfrak p}(b),0)\ell_{\mathfrak p}
              \ge L_K(b)\ge(1-o(1))dH .                              \tag{7}
\]
The norm estimate (B) here involves only the two-root fields.
Thus the version with multiplicities follows from the norm and the two-root estimate without any control of repeated primes.

<a id="radical"></a>
## Distinct prime ideals in the same numerator

Fix an arbitrary integer \(r\ge1\) before taking the limit.
Once \(d/2\ge r+1\), choose roots \(\beta_1,\ldots,\beta_r\) from different inverse pairs, all outside \(\{\alpha,\alpha^{-1}\}\).
Use \(s=r+1\) and \(E=\mathbb Q(\alpha,\beta_1,\ldots,\beta_r)\).
At \(y=(u,\beta_1^n,\ldots,\beta_r^n)\) consider
\[
 G(X_0,\ldots,X_r)=\prod_{i=1}^r(X_0-X_i).
\]
Its linear factors are pairwise nonassociate primes in the Laurent ring, since setting \(X_i=X_0\) leaves a Laurent ring on the remaining variables and the other factors stay nonzero.
Each subset of \(\{1,\ldots,r\}\) selects the indices at which to take \(-X_i\) and gives a different monomial.
The maximum monomial modulus at each embedding is therefore
\(\prod_{i=1}^r\max(|\sigma u|,|\sigma\beta_i^n|)\).
For each factor, division by \(|\sigma\beta_i^n|\) changes the average logarithm by zero since \(\beta_i^n\) is a unit.
Consequently (C) and (17) give
\[
 R_E^+(G(y))=\sum_{i=1}^r h(u/\beta_i^n)+o(H)
                         \ge (r-o(1))H .                             \tag{8}
\]
Applying (C) to the product counts each prime only once even if it divides several differences.

Put \(C_r=\prod_{i=1}^r c_{\beta_i}\) and \(D_r=\prod_{i=1}^r(\alpha-\beta_i)\).
Both belong to \(\mathcal O_E\), and \(G(y)=C_r D_r\).
Moreover \(c/C_r\) lies in \(E\) and is integral by its expression in (3) as the product of the remaining algebraic integers.
Thus (2) implies that every prime of \(E\) dividing \(G(y)\) either divides \(D_r\), divides \(u-1\), or has positive order on \(b\).
Indeed if it avoids \(D_r\) its order on \(c\) is positive, and if it also avoids \(u-1\) this positive order survives in \(b\) since \(a\) is integral.
Using (4), (6) and (8) gives
\[
 \begin{aligned}
 R_K^+(b)&\ge R_E^+(b)\\
         &\ge R_E^+(G(y))-L_E(D_r)-L_E(u-1)\\
         &\ge (r-o(1))H-r(\log2+2\mu/d)-H-\log2 .
 \end{aligned}
\]
Hence \(\liminf R_K^+(b)/H\ge r-1\) for every fixed \(r\), proving (1).
The argument gives no lower bound proportional to \(dH\) for distinct primes because the error in (8) need not be uniform in \(r\).
In particular \(b=1\) gives \(R_K^+(b)=0\), so \(1/F'(u)\) eventually fails the periodicity test along every such sequence.
Already (7) excludes that choice.
Equation (1) also rules out all numerators whose positive orders are supported on prime ideals of total normalized logarithmic weight \(O(H)\), regardless of those orders.

<a id="cost"></a>
## The remaining cost of a periodic point

Solving (2) for \(\gamma\) brings the original derivative back into the trace.
For the same \(a\in A\setminus\{0\}\) the squared distance cost is exactly
\[
 E(x)=\sum_{j=0}^{n-1}
       \left\|\operatorname{Tr}\!\left(
          \frac{a\alpha^j}{(u-1)P'(\alpha)}
       \right)\right\|_{\mathbb R/\mathbb Z}^{\,2},
 \qquad \|t\|_{\mathbb R/\mathbb Z}=\min_{k\in\mathbb Z}|t-k|.
\]
For the cyclic shift \((Sx)_j=x_{j+1\bmod n}\), \(P(S)x=0\) since \(P(\alpha)=0\).
As in the [index calculation for Salem traces](../claims/Yin_C_G0933_v118.md#index), the map \(z=f(\alpha)\mapsto f(S)x\) from \(A\) onto \(H_x=\mathbb Z[S]x\) is well defined by this recurrence.
Its output is zero exactly when \(\operatorname{Tr}(\gamma z\alpha^j)\) is integral for every \(j\), equivalently \(\gamma z\in A^\vee\).
Thus its kernel is \(\{z\in A:az\in(u-1)A\}\) for every signature.
This is also the kernel of multiplication by \(a\) from \(A\) into \(A/(u-1)A\).
The latter map has image \(((u-1)A+aA)/(u-1)A\), giving
\[
 x\ne0\ \Longleftrightarrow\ a\notin(u-1)A,\qquad
 |H_x|=\frac{|N_{K/\mathbb Q}(u-1)|}{[A:(u-1)A+aA]} .
\]
Here the numerator is the absolute determinant of multiplication by \(u-1\) on \(A\).
The logarithm of this norm is \(n\mu+o(n\mu)\) by [C933 v81, (15)](../claims/Yin_C_G0933_v81.md#cost).
Also \(d\log(2n)=o(n\mu)\) by \(\mu>2/\log^3(3d)\) from the same reference and the decrease of \(\log(2n)/n\) for \(n\ge2\).

For the [periodic inequality](../claims/Yin_C_G0933_v113.md#statement) with the [pressure estimate of C933 v136](../claims/Yin_C_G0933_v136.md#scope), a proof of the gap would follow if on a subsequence of every shrinking sequence of records we could choose \(n\) in the stated range and a single \(a\) per input satisfying
\[
 \log[A:(u-1)A+aA]=o(n\mu),\qquad \mu E(x)=O(1).
\]
Indeed the first condition gives \(\log|H_x|\sim n\mu\) while the second bounds \(\mu\sum_{j=0}^{n-1}(1-\cos(2\pi x_j))\) by \(2\pi^2\mu E(x)\), contradicting that inequality.
At [prime periods with \(\mu\log n/(d\log(2d))\to\infty\)](../claims/Yin_C_G0933_v116.md#statement), one can replace the index condition by \(x\ne0\) and keep the same energy requirement.
The bound (1) on distinct prime ideals applies even to traces that reduce to zero.
It gives no upper estimate for \(E(x)\) on a nonzero class and leaves the [unrestricted question](../tasks/Yin_T_G0002_v1.md#contract) open.
