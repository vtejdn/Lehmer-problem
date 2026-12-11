---
author: Yin
---

<a id="ama25-u001"></a>
# Amara's Salem endpoint argument in arXiv version 2

<a id="endpoint"></a>
## The endpoint and the Mahler measures in the construction

Write \(S\) for the Pisot numbers and \(T\) for the Salem numbers of degree at least four.
Lemma 3.1 fixes \(\theta\in S\) and varies the delay \(m\) to obtain Salem numbers tending to \(\theta>1\).
In the reverse direction, (3.2) starts with one Salem number \(\tau\) and represents a multiple of its minimal polynomial by \(Q+\eta z^mP\).
The supplementary factor has its roots on the unit circle, so that the full polynomial still has exterior root \(\tau\), interior root \(1/\tau\) and Mahler measure \(\tau\).
Changing the representation of this fixed \(\tau\) preserves its measure. [Equations (3.1) and (3.2), pp. 20–22](../../../literature/pdf/Ama25.pdf#page=20) [Boyd's fixed-input theorem as stated by McKee and Smyth](../MS12b/Yin_U001.md#ms12b-u001)

At the endpoint, (3.8) and (3.9) display \(Q+zA=1-z^s\) and \(Q+zP=1-z^{s+1}\) for \(s\ge2\).
The same right sides appear in Section 3.2.3.
For every such \(s\), both polynomials are products of cyclotomic polynomials up to sign, both have \(1\) as a root, and both have Mahler measure exactly \(1\).
From this common root the text excludes \(1\) as an accumulation point of \(T\), first in each proposed class and then through Lemma 3.5 for all \(T\).
Exclusion would require ruling out every sequence of distinct Salem numbers \(\tau_j\to1\), including sequences represented by other polynomials.
In the opposite direction, a counterexample to the classical Lehmer gap would require integral polynomials with \(1<M(F_j)\to1\).
Neither endpoint implication follows from the displayed right sides. [Sections 3.2.2–3.2.4 and Lemma 3.5, pp. 29–30](../../../literature/pdf/Ama25.pdf#page=29)

Section 4 claims relative closedness of \(S\cup T\) in \((1,\infty)\), a least element equal to Lehmer's Salem number and rejection of Lehmer's conjecture.
The set \(\{1+1/n:n\ge1\}\) is closed in that open half-line and accumulates at \(1\) in \(\mathbb R\).
Even relative closedness together with exclusion of \(1\) as an ambient limit would leave the value of the least element to determine.
Page 20 identifies the smallest member of a particular Salem sequence and calls it the smallest known Salem number.
A positive uniform lower bound for all Salem numbers, even if proved, would only settle the Salem case of the classical lower-bound question for noncyclotomic integer polynomials.
Version 2 establishes neither a counterexample to that question nor a universal bound. [Specific sequence, p. 20](../../../literature/pdf/Ama25.pdf#page=20) [Conclusion, p. 31](../../../literature/pdf/Ama25.pdf#page=31)

<a id="class"></a>
## The class used in Theorem 3.4

Page 24 uses \(S'(u_0,v_0)\) for a Pisot accumulation point \(\theta\in S'\cap(u_0,u_0+1)\) admitting a representing pair with \(A(0)=u_0\) and \(1\le P(0)=v_0\le u_0-1\).
Here \(P\) is the signed minimal polynomial with positive constant term, \(Q=\varepsilon z^sP(1/z)\) is normalized by \(Q(0)=1\), and \(s=\deg P,\ h=\deg A\).
The cited criterion for \(S'\) requires an integer polynomial \(A\) with \(|A|\le |P|\) on the unit circle and equality at only finitely many points.
The strict inequality away from those points gives an infinite-rank representation in the terminology of the paper. [Criterion and conventions, pp. 2–3](../../../literature/pdf/Ama25.pdf#page=2) [Class definition, p. 24](../../../literature/pdf/Ama25.pdf#page=24)

Theorem 3.4(2)(i) treats \(s=h,\ u_0\ge2,\ 1\le v_0\le u_0-1\) and describes a polynomial with all roots on the circle, including the point denoted by \(\tau'=1\).
It singles out the quadratic \(Q=1-(u_0+1)z+v_0z^2\) for this alternative.
The last sentence of the proof on page 28 asserts without a sequence hypothesis that only the least element of the class has a polynomial \(Q+\eta z^m A\) with all its roots on the circle.
The next example contradicts that sentence and the corresponding polynomial reading of (2)(i).
If \(\tau'=1\) in the theorem statement requires a limit of an actual sequence of distinct Salem numbers, the example tests the polynomial condition alone. [Theorem 3.4(2), p. 26](../../../literature/pdf/Ama25.pdf#page=26) [End of the proof, p. 28](../../../literature/pdf/Ama25.pdf#page=28)

<a id="quartic"></a>
## A quartic member of \(S'(2,1)\) with an all-circle return

Set
\[
 Q=1-3z+z^2-2z^3+z^4,\qquad
 A=2-z+2z^2-2z^3+z^4,\qquad
 P=z^4Q(1/z)=1-2z+z^2-3z^3+z^4 .
\]
Multiplication gives \(Q+zA=(1-z)^2(1+z)(1+z^2)\).
On \(|z|=1\), substitution of \(1/z\) for \(\bar z\) gives \(|Q|^2-|A|^2=|1-z^4|^2\).
Any circle zero of \(Q\) would thus be a fourth root of unity.
The four values \(Q(1)=-2,\ Q(-1)=8,\ Q(i)=1-i,\ Q(-i)=1+i\) exclude this and also exclude any common root of \(A,Q\), since such a root would annul \(Q+zA\).

Put \(L=(1+z)(1+z^2)\) and
\[
 K=\tfrac12+2\frac{1-z}{1+z}+\frac{1-z^2}{2(1+z^2)} .
\]
Direct expansion gives \(Q=L(1-z-zK)\), and \(\Re K>0\) throughout the open disk by the Cayley transform.
Thus disk zeros of \(Q\) are precisely fixed points of \(g=1/(1+K)\).
This holomorphic disk self-map has image in the right half-plane and hence is not an automorphism.
Since \(Q(1/3)=4/81>0\) and \(Q(1/2)=-7/16<0\), there is a real fixed point \(r\in(1/3,1/2)\).
Conjugating this fixed point to zero and applying Schwarz's lemma gives uniqueness in the disk and \(|g'(r)|<1\), so the zero is simple.
The reciprocal polynomial \(P\) has one exterior root \(\theta=1/r\in(2,3)\), and all remaining roots lie strictly inside the circle.
A monic integral factor missing this simple root would have nonzero integer constant term of modulus strictly below one.
Hence \(P\) is irreducible and \(\theta\) is Pisot.
The circle inequality supplies the criterion for \(\theta\in S'\), since \(|P|=|Q|\) there and equality with \(|A|\) occurs only at the fourth roots of unity.
With \(s=h=4,\ A(0)=2,\ P(0)=1\), this proves membership in the source's \(S'(2,1)\).

For \(m=1,\eta=+1\) every root of \(Q+zA\) is on the circle, including \(1\).
The quadratic singled out by Theorem 3.4 has \(P=Q=1-3z+z^2\) for these parameters, whereas the quartic is irreducible of degree four.
In the notation of the proof on pp. 27–28, the quartic has \(A-P=U_1=(1+z)(1+z^2)\) and \(Q+zA=(1-z)^2U_1\).
The family tested after the quadratic on page 28 uses \(U_1=1+z^{s-1}\), which omits this \(U_1\).
These checks furnish a counterexample to the polynomial exclusion used there and give no Salem sequence approaching \(1\). [Calculation and claimed exclusion, pp. 27–28](../../../literature/pdf/Ama25.pdf#page=27)

<a id="representations"></a>
## What a bounded Salem sequence controls in a given representation

Just before (3.3) the text associates to any bounded Salem sequence, for the fixed constant \(u_0\) and \(m=1,\eta=+1\), a sequence of Pisot seeds with \(u_0<\theta_\nu<u_0+1\).
An arbitrary association satisfying the polynomial identity can violate this interval even if \(\tau_\nu<u_0+1\).
For \(n\ge4\), take \(f_n=z^n-3z^{n-1}-1\).
Rouché's theorem applied to \(-3z^{n-1}\) on the circle gives \(n-1\) interior roots, since \(|z^n-1|\le2\).
The remaining root \(\theta_n>3\) satisfies \(\theta_n-3=\theta_n^{1-n}\), and tends to \(3\).
The same integer constant-term argument gives irreducibility and the Pisot property.
With \(P_n=-f_n,\ Q_n=z^nf_n(1/z)\), the parameters are \(u_0=1,\ m=1,\eta=+1\) and the return is
\[
 H_n=Q_n+zP_n=1-2z+z^n(2-z),\qquad z^{n+1}H_n(1/z)=-H_n(z).
\]
On the circle \(|2-z|=|1-2z|\), so Rouché gives one disk zero of \(1-2z+t z^n(2-z)\) for \(0<t<1\).
As \(t\uparrow1\), \(H_n\) can have at most one disk zero counted with multiplicity.
The signs \(H_n(1/2)>0,\ H_n(1)=0,\ H'_n(1)=n-3>0\) locate that zero at \(r_n\in(1/2,1)\).
Antireciprocity supplies exactly one exterior root \(\tau_n=1/r_n\in(1,2)\).
The monic irreducible factor of \(-H_n\) containing \(\tau_n\) must contain \(r_n\), since otherwise its absolute constant term would be \(\tau_n\), strictly between one and two.
A quadratic factor containing this pair would have integral trace \(\tau_n+\tau_n^{-1}\in(2,5/2)\).
The factor therefore has other conjugates on the unit circle, necessarily in nonreal pairs by irreducibility, and \(\tau_n\) is Salem.
The remaining monic factors are cyclotomic by Kronecker's theorem.
Since \(H_{n+1}(r_n)<H_n(r_n)=0\), uniqueness implies \(r_{n+1}<r_n\).
For each fixed \(x\in(1/2,1)\), the limit \(H_n(x)\to1-2x<0\) eventually gives \(r_n<x\).
Thus \(\tau_n\uparrow2\), with all \(\tau_n<2\) and all \(\theta_n>3\).
For these associated polynomials the asserted seed window fails.
The existence of a different, specially selected association satisfying the window for every input sequence would require its own proof. [Range before (3.3), pp. 23–24](../../../literature/pdf/Ama25.pdf#page=23)

Convergence in (3.3) is on the open disk away from poles, whereas \(1/\tau_\nu\to1\) approaches its boundary.
Even normalized holomorphic functions \(b_n(z)=(a_n-z)/(a_n(1-a_nz))\), \(a_n=1-1/n,\ n\ge2\), converge to \(1\) locally uniformly there and have zeros at \(a_n\to1\).
Such convergence alone gives no endpoint zero in the limit and no uniform separation of approximating roots from the endpoint. [Equation (3.3), p. 24](../../../literature/pdf/Ama25.pdf#page=24)

<a id="prior"></a>
## Scope of the cited earlier classification

Page 24 of version 2 credits Amara's 1966 paper with the composition of \(S'(1)\) and then introduces the problem for \(S'(u_0,v_0)\).
The earlier Theorem 3.1 classifies the elements of \(S'_1\) below \(2\).
Its neighboring Theorem 3.2 uses the earlier classes \(S'_q\) and an explicit upper cutoff.
Neither statement gives the all-circle uniqueness tested above for every class \(S'(u_0,v_0)\).
Version 2 describes its transfer in Theorem 3.4(1) as heuristic and gives a separate argument for the equal-degree case in (2).
This inspection concerns the cited scopes and the endpoint deductions in version 2. [Earlier theorems, printed p. 260](../../../literature/pdf/Ama66.pdf#page=47) [Attribution, p. 24](../../../literature/pdf/Ama25.pdf#page=24) [Transfer and equal-degree argument, p. 26](../../../literature/pdf/Ama25.pdf#page=26)
