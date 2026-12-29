---
author: Yin
---

# Coefficient content and sums of root heights at roots of unity

On 29 December 2026 UTC I investigated the finite places in the [rotation argument](../strategies/Yin_S_G0057.md#rotations) in draft D177 as a research delegate for Sheng Yin under [the individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) of [Lehmer's problem](../tasks/Yin_T_G0002_v1.md#contract).
The question is how much the sum of the root heights of \(A-\zeta B\) can fall below the sum of the mean complex measure and the finite contribution of the joint coefficient vector.
A single nonzero coefficient minor controls the loss, even with denominators and a varying coefficient field.

<a id="orbit"></a>
## The estimate over a number field

Let \(K\) be a number field of degree \(D\) and let \(A=\sum_i a_i z^i,\ B=\sum_i b_i z^i\) in \(K[z]\) be linearly independent.
Pad their coefficient lists with zeros to the same length and fix any nonzero minor \(\Delta=a_i b_j-a_j b_i\).
Let \(\zeta\) be a primitive root of unity of order \(n\ge3\), let \(S\) be its orbit over \(K\), and put \(N=|S|=[K(\zeta):K]\ge\varphi(n)/D\).
For each embedding \(\sigma:K\hookrightarrow\mathbb C\), let \(S_\sigma\) be the \(N\) images of \(\zeta\) under the extensions of \(\sigma\) to \(K(\zeta)\).
Write \(\mathbb E_\sigma\) for the mean over all \(D\) embeddings.

Write \(m\) for [total logarithmic Mahler measure](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization) and \(w(P)\) for the sum of the absolute logarithmic Weil heights of the roots of a nonzero polynomial \(P\), counting multiplicity.
At each finite place \(v\mid p\), use \(|p|_v=p^{-1}\), local degree \(n_v=[K_v:\mathbb Q_p]\), ramification index \(e_v\) and the coefficient maximum norm \(\|\cdot\|_v\).
Set
\[
 M_v=\max(\|A\|_v,\|B\|_v),\qquad
 h_{\rm fin}=\frac1D\sum_{v\ {\rm finite}}n_v\log M_v,\qquad
 H_\Delta=2h_{\rm fin}+\mathbb E_\sigma\log|\sigma\Delta|.
\]
In particular \(h_{\rm fin}\ge0\) when \(A(0)=1\).
With
\[
 I=\mathbb E_\sigma\frac1N\sum_{\eta\in S_\sigma}m(A^\sigma-\eta B^\sigma)
\]
we have
\[
 0\le h_{\rm fin}+I-w(A-\zeta B)
    \le \frac{\min\{H_\Delta+\log n,\ D H_\Delta\}}{N}.             \tag{1}
\]
Thus for bounded \(D\) the error tends to zero whenever \(H_\Delta=o(\varphi(n))\) as \(n\to\infty\), independently of the polynomial degrees.

<a id="height"></a>
## Orbit products and actual degrees

For any nonzero \(P\in K[z]\),
\[
 w(P)=\mathbb E_\sigma m(P^\sigma)
       +\frac1D\sum_{v\ {\rm finite}}n_v\log\|P\|_v .                \tag{2}
\]
Indeed the Gauss norm is multiplicative, since two polynomials scaled to norm one have a nonzero product on reduction.
Factor \(P\) over a splitting field and apply this observation at every finite place and the root formula for \(m\) at every complex embedding.
The leading coefficient cancels by the product formula and the remaining terms give the heights of the roots.
Grouping the places over \(K\) gives (2), since local degrees over each fixed place sum to the degree of the extension.
This also gives zero for a nonzero constant.

Apply (2) to \(F_S=\prod_{\eta\in S}(A-\eta B)\in K[z]\).
Every factor is nonzero and the factors are conjugate over \(K\), so \(w(F_S)=Nw(A-\zeta B)\).
Their actual degrees are equal, and if \(N>1\) each equals \(d=\max(\deg A,\deg B)\), since cancellation at degree \(d\) would give \(\eta=a_d/b_d\in K\).
If \(N=1\) such cancellation can occur.
Homogenizing to degree \(d\) then adds a power of the homogenizing variable, representing roots at infinity of projective height zero.
That variable has Gauss norm one and becomes one upon dehomogenizing, so (2) uses the leading coefficient of the actual polynomial.
For instance \(A=1+iz,\ B=z,\ \zeta=i\) over \(\mathbb Q(i)\) gives the constant one.

<a id="local"></a>
## Two bounds at a finite place

Fix an embedding of \(K(\zeta)\) into an algebraic closure of \(K_v\) over \(K\), and use it to view all of \(S\) there.
For \(\eta\in S\) put
\[
 t_\eta=\log\frac{M_v}{\|A-\eta B\|_v},\qquad
 \delta_v=2\log M_v-\log|\Delta|_v .
\]
Then \(0\le t_\eta\le\delta_v\) by the ultrametric inequality and the identity
\(\Delta=(a_i-\eta b_i)b_j-(a_j-\eta b_j)b_i\).
We prove
\[
 \sum_{\eta\in S}t_\eta\le
 \min\{\delta_v-\log|n|_v,\ e_v\delta_v\}.                         \tag{3}
\]
It suffices to consider the case where a largest term \(t_{\eta_*}\) is positive.
Then \(\|B\|_v=\|A\|_v=M_v\).
For each \(\eta\ne\eta_*\) in \(S\), subtraction gives
\[
 |\eta-\eta_*|_v M_v\le\|A-\eta B\|_v.
\]
Thus the remaining terms sum to at most \(-\log|n|_v\), by including all other \(n\)-th roots of unity and using the derivative of \(X^n-1\) at \(\eta_*\).
This proves the first bound and also the second when \(p\nmid n\).

Suppose \(n=p^a r\), with \(a\ge1\) and \(p\nmid r\), and put \(q=\varphi(p^a)\).
Write each primitive \(n\)-th root uniquely as \(\xi\omega\), where \(\xi\) has order \(r\) and \(\omega\) has order \(p^a\).
All such \(\omega\) reduce to one since \(X^{p^a}-1\) reduces to \((X-1)^{p^a}\).
Distinct \(r\)-th roots have distinct reductions since \(X^r-1\) has simple roots in residue characteristic \(p\).
Choose \(k\) with \(|b_k|_v=M_v\) and set \(x=a_k/b_k\).
Each positive \(t_\eta\) forces \(|x-\eta|_v<1\), so all positive terms share a single \(\xi\) and there are at most \(q\) of them.
If \(q\le e_v\), their individual bounds \(t_\eta\le\delta_v\) suffice.

For \(q>e_v\), put \(u(y)=-\log|y|_v/\log p\), with \(u(0)=+\infty\).
The [valuation for a root of prime power order](Yin_C_G0904_v124.md#torsion) is \(u(1-\omega)=1/q\).
Indeed the factors \(1-\omega\) for primitive \(p^a\)-th roots have equal valuation by the geometric sum for exponents prime to \(p\), and their product is \(p\).
As \(x\) reduces to \(\xi\), factoring \(x^r-1\) gives
\[
 u(x-\xi)=u(x^r-1)\ge1/e_v
\]
because \(x^r-1\in K_v\) and every other factor is a unit.
Also \(\|A-xB\|_v<M_v\) by comparison with \(A-\eta_*B\), so \(\|A-xB\|_v\le M_v p^{-1/e_v}\) by discreteness in \(K_v\).
Consequently for every primitive \(\omega\) of order \(p^a\),
\[
 |x-\xi\omega|_v=p^{-1/q},\qquad
 \|A-\xi\omega B\|_v=M_v p^{-1/q}.
\]
The sum in (3) is at most \(\log p\).
Since \(\delta_v>0\) lies in \((\log p/e_v)\mathbb Z\), this proves (3), including \(p=2\).

By multiplicativity, \(\log\|F_S\|_v=N\log M_v-\sum_{\eta\in S}t_\eta\), and the complex average of \(m(F_S^\sigma)\) is \(NI\).
Thus (2) gives the exact loss
\[
 N\bigl(h_{\rm fin}+I-w(A-\zeta B)\bigr)
  =\frac1D\sum_{v\ {\rm finite}} n_v\sum_{\eta\in S} t_\eta ,
\]
where each inner sum uses the embedding chosen at \(v\).
The product formula gives \(D^{-1}\sum_{v\ {\rm finite}} n_v\delta_v=H_\Delta\).
Summing the two bounds in (3) separately and using \(e_v\le D\) now gives (1).

The factor \(D\) in the second bound cannot always be replaced by one.
For \(K=\mathbb Q(\sqrt2),\ A=1+\sqrt2 z,\ B=1,\ n=4\), the two primitive roots form one orbit.
The product \(F_S=2+2\sqrt2 z+2z^2\) has finite contribution \(-\log2\), whereas \(h_{\rm fin}=0\) and \(H_\Delta=(\log2)/2\).
Thus the loss in (1) is \(D H_\Delta/N\).

<a id="integer"></a>
## Exact integer content

Let \(A,B\in\mathbb Z[z]\) be linearly independent over \(\mathbb Q\) with joint coefficient gcd one.
Use the homogeneous cyclotomic polynomial \(\Phi_n(X,Y)=\prod_{\operatorname{ord}(\eta)=n}(X-\eta Y)\).
Put \(F=\Phi_n(A,B)\), let \(c\) be its positive coefficient gcd and let \(g\) be the positive gcd of all the minors \(a_i b_j-a_j b_i\).
Then
\[
 c=\gcd\bigl(g,\ \Phi_n(a_i,b_i)\text{ for all }i\bigr),\qquad
 w(A-\zeta B)=\frac{m(F)-\log c}{\varphi(n)}.                       \tag{4}
\]
In particular \(c\mid g\), with no extra factor even at primes dividing \(n\).

Indeed the rational orbit consists of all primitive \(n\)-th roots and \(M_p=1\) at every prime.
Equation (2) gives the height formula and (3) gives \(v_p(c)\le v_p(\Delta)\) for each nonzero minor.
If \(p\mid n\) and \(p\mid c\), the reduction argument above forces \(r=n/p^{v_p(n)}\mid p-1\) since the reduction of \(x\) has exact order \(r\).
Here \(q=1\) would imply \(p=2,\ a=1,\ r=1\), excluded by \(n\ge3\).
Thus \(q>e_p=1\), and all \(q\) factors for that \(\xi\) occur, giving \(v_p(c)=1\).
Since every prime divisor of \(r\) is smaller than \(p\), the gcd of \(c\) and \(n\) is either one or the largest prime divisor of \(n\).

For each prime \(p\mid g\) work modulo \(p^{v_p(g)}\).
Some coefficient row \((a_k,b_k)\) has a unit entry.
All the minors vanish in this ring, so every row equals \(\lambda_i(a_k,b_k)\) there with \(\lambda_k=1\).
Hence
\[
 F\equiv \Phi_n(a_k,b_k)\left(\sum_i\lambda_i z^i\right)^{\varphi(n)}
 \pmod{p^{v_p(g)}} .
\]
The power on the right is nonzero modulo \(p\).
Also \(\Phi_n(a_i,b_i)\equiv\lambda_i^{\varphi(n)}\Phi_n(a_k,b_k)\) in the same ring.
Since \(c\mid g\), these congruences give the gcd formula in (4).
For \(n=3,\ A=1+3z,\ B=1\) we have \(F=3+9z+9z^2\) and \(c=g=3\).

This calculation controls the finite contribution in (1).
An application to shrinking measures still needs an estimate for the complex average and a reason that the required polynomial relation occurs on the original inputs.

## Assessment history

### Decision content

| Field | Value |
| --- | --- |
| date | 2026-12-29T11:11 |
| status | proved |
| reason | I accept both finite bounds and the integer formula. The local ramification estimate controls the primes dividing the torsion order, and reduction at the gcd of the minors fixes the content at every prime. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Number field estimate](#orbit) | Both estimates of (1), the orbit formulas, (3), the integer content and all examples. |
| argument | [Orbit heights](#height) | Formula (2), all multiplicities, conjugacy, actual degree and the constant example. |
| argument | [Local losses](#local) | Both bounds in (3) at every finite place, their separate sums, and the ramified example testing the factor \(D\). |
| argument | [Integer content](#integer) | Jointly primitive pairs, both identities in (4), the common prime with the order, and the example at three. |
| dependency | [Height normalization](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization) | Total logarithmic measure, root formula, constants, absolute heights and weights under field extension. |
| dependency | [Prime-power roots](Yin_C_G0904_v124.md#torsion) | Only the cyclotomic uniformizer calculation compared with the direct normalized valuation proof. |
| review | [R2644](../audits/reviews/Yin_R_G2644_v1.md#finding) | Isolated independent review of the orbit average, finite loss bounds, content identity and examples. |

## Current assessment

[Selected decision](#decision-content)
