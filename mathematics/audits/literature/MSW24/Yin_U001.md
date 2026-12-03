---
author: Yin
---

<a id="msw24-u001"></a>
# Character sums of rational functions on a finite-field subspace

<a id="characters"></a>
## Fields, characters and evaluation at poles

Write \(q=p^m\), \(K=\mathbb F_{q^r}\), and let \(\overline{\mathbb F}_q\) be an algebraic closure.
The ambient field has absolute degree \(mr\) over its prime field.
An additive character is a homomorphism from \((K,+)\) to the complex unit circle.
The characters are \(x\mapsto\exp(2\pi i\operatorname{Tr}_{K/\mathbb F_p}(b x)/p)\) for \(b\in K\), using representatives modulo \(p\) in the exponent.
The principal additive character is obtained with \(b=0\).
A multiplicative character is a homomorphism from \(K^\times\) to the complex unit circle, extended here by \(\chi(0)=0\).
Its order is the least \(e\ge1\) for which \(\chi^e\) is identically one on \(K^\times\).
Rational functions have coprime numerator and denominator, and the summation omits all poles of the character arguments. [RICAM report, printed pp. 2–3](../../../literature/pdf/MSW24--ricam-2022-33.pdf#page=3)

<a id="subspaces"></a>
## Lemma 3.2 and a characteristic-two specialization

Let \(V\) be any \(k\)-dimensional \(\mathbb F_q\)-linear subspace of \(K\), and let \(g_i\in K(X)\) have degrees \(D_i\).
A basis of \(V\) extends to a basis of \(K\) over \(\mathbb F_q\), giving the coordinate description in (3.1).
For a multiplicative character \(\chi\) and an additive character \(\psi\) of \(K\), Lemma 3.2 gives
\[
 \left|\sum_{x\in V}\chi(g_1(x))\psi(g_2(x))\right|
 \le 2\bigl(D_1+\max\{D_2,2\}\bigr)\sqrt{|K|}.
\]
Either of two conditions suffices.
The multiplicative condition is \(e=\operatorname{ord}(\chi)>1\) with \(g_1\) outside the \(e\)-th powers in \(\overline{\mathbb F}_q(X)\).
The additive condition requires nonprincipal \(\psi\) and excludes every representation \(g_2=\alpha(h^p-h)+\beta X\) with \(h\in\overline{\mathbb F}_q(X)\) and \(\alpha,\beta\in\overline{\mathbb F}_q\). [RICAM report, printed pp. 8–9](../../../literature/pdf/MSW24--ricam-2022-33.pdf#page=9)

For \(K=\mathbb F_{2^r}\), take \(q=2\), \(g_1=(X+1)/X\), \(g_2=1\), and \(\psi=1\).
The zero at \(1\) and the pole at \(0\) each have multiplicity one, so no \(e>1\) can divide every valuation of \(g_1\).
The lemma as stated gives \(6\sqrt{|K|}\).
Its last proof display gives \(4\sqrt{|K|}\) since \(D_1=1\).
Thus for every \(\mathbb F_2\)-linear \(V\subseteq K\) and every nonprincipal \(\chi\) on \(K^\times\),
\[
  \left|\sum_{x\in V\setminus\{0,1\}}\chi((x+1)/x)\right|\le 4\,2^{r/2}.
\]
Here \(x\) runs over field elements, the pole \(0\) is omitted, and a term at \(1\) contributes zero.
The bound uses the ambient absolute degree and holds uniformly in the basis, \(\dim V\), and character order.
The principal multiplicative character instead counts \(|V\setminus\{0,1\}|\) exactly. [RICAM report, printed p. 9](../../../literature/pdf/MSW24--ricam-2022-33.pdf#page=10)

I checked both alternatives in the lemma and the proof's completion step for principal \(\psi\).
Orthogonality writes the subspace sum as an average of complete sums twisted by the additive characters trivial on \(V\).
For a nontrivial twist its linear argument has degree one, and the multiplicative condition gives the bound \(2(1+1)\sqrt{|K|}\) by Lemma 3.1.
For the trivial twist the sum is exactly \(-1\), since \(x\mapsto(x+1)/x\) bijects \(K^\times\) with \(K\setminus\{1\}\) and the complete sum of a nonprincipal multiplicative character is zero.
The complete-sum estimate in Lemma 3.1 is used at statement level. [RICAM report, printed pp. 8–9](../../../literature/pdf/MSW24--ricam-2022-33.pdf#page=9)
