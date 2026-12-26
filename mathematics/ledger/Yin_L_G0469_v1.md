---
author: Yin
---

# Can a field extension supply the missing residue concentration?

<a id="question"></a>
## The test on the lifted unit

A strategy delegate and the coordinating researcher compared the following constructions for Sheng Yin on 2026-12-26 UTC in [G0001](../tasks/Yin_T_G0001_v1.md#contract).
The delegate suggested the height product and the splitting field tests.
I checked the reductions against [the multiplicity criterion](../claims/Yin_C_G0147_v284.md#statement).
This is an exploration record without independent review of the synthesis.

Let \(\alpha\) run over [strict records](../claims/Yin_C_G0933_v35.md#records) of degree \(d\to\infty\), with total logarithmic measure \(\mu\to0\).
Let \(Y\) be a unit of degree \(D\ge d\) and \(0<m(Y)\le C\mu\) for a fixed \(C\).
At a bounded prime \(p\) require all powers \(Y^{p^k}\) to have degree \(D\).
Write \(F_Y(T)\) for the fraction of the \(D\) conjugates that reduce to residues of multiplicity at least \(T\) in the geometric reduction of the minimal polynomial.
A construction giving \(F_Y(c\log D)\ge c>0\) on a subsequence of every such record sequence would suffice for the gap.

Indeed the two consecutive powers used in [C147 v284 (9)–(10)](../claims/Yin_C_G0147_v284.md#lower) work directly with \(Y\) as base and \(r=1\).
The only needed orbits are the full \(p\)-powers at these two levels.
Their roots are simple by hypothesis and their measures are distinct.
The local bound is exactly [C147 v252 (2), (7)](../claims/Yin_C_G0147_v252.md#proof).
The [kernel bound](../claims/Yin_C_G0147_v272.md#proof) uses only the full root lists.
Thus neither primitivity nor preservation at other powers is needed for this implication.

<a id="overlap"></a>
## A large overlap of the two fields

Suppose \(D\le d^A\) and \(J=[\mathbb Q(\alpha,Y):\mathbb Q]\le d^{-\kappa}dD\) for fixed \(A,\kappa>0\).
This includes \(\mathbb Q(\alpha)\subseteq\mathbb Q(Y)\).
For multiplicatively independent inputs [Amoroso and David, Theorem 1.6](../audits/literature/AD99/Yin_U001.md#ad99-u001), at the inspected statement and applicability scope for rank two, would give
\[
  \mu m(Y)\gg \frac{dD}{J\log^{212}(3J)}
                \gg_A\frac{d^\kappa}{\log^{212}(3d)}.
\]
The right side diverges.
Thus eventually, after inversion if needed,
\(Y^b=\zeta\alpha^u\) with \(b,u\ge1\) coprime and \(\zeta\) torsion.
By [C345 v336](../claims/Yin_C_G0345_v336.md#statement), \(D=dbj\) and \(m(Y)=uj\mu\), so \(uj\le C\).
The same reasoning applies to a match with a conjugate, after choosing that conjugate as base.
Inversion preserves \(F_Y\).

No two conjugates over the same base have equal reduction.
Their quotient would be torsion reducing to one, hence of \(p\)-power order, excluded by degree preservation.
Here injectivity on roots of unity of order prime to \(p\) follows from the simple reduction of the corresponding binomial.
With \(t=\operatorname{ord}\zeta,\ q=ut,\ B=u\varphi(t)\), the comparison with the original residues is
\[
 F_Y(T)\le\min\left(F_{\alpha^q}(T),\,2F_\alpha(T/(2B))\right).
\]
In each residue of \(Y\) the distinct bases have a common \(q\)-th power modulo the prime and occupy at most \(B\) residues by the defining equation.
The small base residues can supply fewer than \(T/2\) points to a residue of size at least \(T\).
Sum using the \(bj\) points per base, as in [C147 v284](../claims/Yin_C_G0147_v284.md#example).
This projection argument allows \(p\mid bt\).

The field of \(Y\) contains \(\zeta\), so by [C345 v726 (2)](../claims/Yin_C_G0345_v726.md#statement) for \(m(Y)\le1\),
\[
 \varphi(q)\le B\ll_{C,A}\mu(\log d/\log\log d)^3 .
\]
Here the cyclotomic subfield has degree \(\varphi(t)\), and \(1/g(D/\varphi(t))\ll_A(\log d/\log\log d)^3\) in that estimate since \(1\le D/\varphi(t)\le d^A\).
With bounded abelian intersection for the original field, [C345 v336 (2)](../claims/Yin_C_G0345_v336.md#finite) even bounds \(B\) uniformly.
In general, a large fraction after powering the bases alone does not ensure the compatible phases needed before projection.

<a id="solvable"></a>
## Starting with the entire splitting field

For \(Y\) obtained in the solvable closure of the splitting field of \(\alpha\), [C901 v106](../claims/Yin_C_G0901_v106.md#factors) with one input, rational ground field and both measure bounds one gives another restriction.
If there is no match, the number \(r\) of classes of conjugates of \(Y\) modulo torsion is at most \((\log d)^{O(1)}\).
Indeed the input has compressed degree \(d\).
For a large compressed target degree \(r\), the displayed bound there gives \(r^{1/212}\ll\log(3d)\log(3r)\), which suffices by \(\log(3r)\ll r^{1/424}\).
A bounded \(r\) already satisfies the restriction.

Choose \(a\) divisible by the orders of the torsion quotients of conjugates of \(Y\), so \(\deg Y^a=r\).
By [C345 v775 (3)](../claims/Yin_C_G0345_v775.md#compression) there is a power \(Y_0=Y^s\) with \(m(Y_0)=m(Y)\) and degree \(n\) equal to the product of the abelian subfield degree and the degree of \(Y^a\) over the abelian closure.
The latter is at most \(r\).
The cubic estimate there bounds the first factor by \(O((1+\log(3r))^3)\).
Thus \(n=(\log d)^{O(1)}\), with no initial upper bound on \(D\).
Since \(D=sn\), the minimum of \(Y\) is \(P_{Y_0}(X^s)\).
The degree condition forces \(p\nmid s\).
Each geometric residue of the smaller polynomial has \(s\) distinct preimages with unchanged multiplicity, so \(F_Y=F_{Y_0}\).
When \(C=1\), this lower-degree input is impossible by strict minimality.
When \(C>1\), minimality alone does not exclude it.

In the latter case the proposed large fraction at \(c\log D\) would already contradict the two-power test on this much smaller input.
Indeed \(Y_0\) preserves the degree at \(p\)-powers since each \(Y^{p^k}\) has degree \(D\) and degree at most \(s\) over \(Y_0^{p^k}\).
Take \(p^v\) between \(c\log D/p\) and \(c\log D\).
On residues of multiplicity \(m\ge c\log D\) one has \(m h_v(m)=p^v\) in [C147 v284 (4)](../claims/Yin_C_G0147_v284.md#comparison).
The lower bound per degree for the log resultant is at least \(cp^v\log p\).
The kernel calculation of (6) on these two full lists, at \(d=n,\ \lambda=1/(n(1+p)p^v)\), bounds it by \(\log n+O_p(1+p^v m(Y_0))=o(\log D)\).
The contradiction requires the concentration hypothesis, whose construction remains open.

<a id="outcome"></a>
## Allocation

Extracting more branches over a fixed base does not by itself create the required collisions.
In the matched case one would need a reason for concentration already among distinct original embeddings and a simultaneous choice of phases.
In the unmatched solvable case the smaller input still needs to be constructed.
These tests leave independent auxiliary fields with small overlap open.
