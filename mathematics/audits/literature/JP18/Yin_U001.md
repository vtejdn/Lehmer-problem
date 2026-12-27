---
author: Yin
---

<a id="jp18-u001"></a>
# Capelli's criterion for every binomial exponent

For a number field \(K\), a nonzero \(a\in K\) and \(n\ge2\), Theorem 2.2 gives the equivalence
\[
 X^n-a\ \text{is reducible in }K[X]
 \quad\Longleftrightarrow\quad
 a\in\bigcup_{\substack{p\mid n\\p\ {\rm prime}}}K^p
 \ \text{ or }\ (4\mid n\ \text{and }a\in-4K^4).
\]
Thus the list of prime divisors of \(n\) suffices together with one fourth-power test when \(4\mid n\).
The authors state the result over fields and attribute the characteristic-zero criterion to Capelli in Remark 2.3. [Theorem 2.2 and Remark 2.3](../../../literature/pdf/JP18--published.pdf#page=2)

On the same page Theorem 2.1 states that, for irreducible \(P\in K[X]\) with root \(\alpha\), reducibility of \(P(h(X))\) over \(K\) is equivalent to reducibility of \(h(X)-\alpha\) over \(K(\alpha)\).
The paper quotes these results as preliminaries to its dihedral calculation.
The inspection covers their statements and application to number fields. [Theorem 2.1](../../../literature/pdf/JP18--published.pdf#page=2) [Inspected edition](readme.md#edition)

<a id="scalar"></a>
## The coefficient in the additional norm formula

On 27 December 2026 UTC the reviewer of [the last section of ND26](../../reviews/Yin_R_G2341_v1.md#finding) identified the following problem in the statement of [Theorem 2.1, printed p. 48, PDF p. 2](../../../literature/pdf/JP18--published.pdf#page=2).
I checked the displayed formula in the rendered journal page and the example for Sheng Yin.
In the assertion after the reducibility equivalence, the norms of the indicated factors are monic but the scalar \(c_2\) is asserted to be rational for general \(K\).
Take \(K=\mathbb Q(\sqrt2)\), \(g(X)=\sqrt2(X-1)\) and \(h(X)=X^2\).
Then \(g\) is irreducible over \(K\) and its root \(1\) already belongs to \(K\).
The factors \(X-1,X+1\) of \(h(X)-1\) are their own norms.
Their monic product requires \(c_2=\sqrt2\) to give \(g(h(X))\).
In general with nonconstant \(h\) the leading coefficient forces \(c_2=\operatorname{lc}(g)\operatorname{lc}(h)^{\deg g}\in K^\times\).
This example concerns only the stated field of that scalar.

The [descent inspection](../ND26/Yin_U005.md#nd26-u005-capelli) and the existing uses in C901 v22, v161, v164, v166 and v444 need the binomial test or the first equivalence for nonconstant substitutions.
I checked the corresponding uses and found no reliance on rationality of the additional scalar.
The criterion for the binomial can also be checked against [Capelli's numbered tests](../Cap01/readme.md#edition).
