---
author: Yin
---

# The differential of a local coordinate and its spectral derivative

<a id="jt26b-u001"></a>
## Valuation of a differential

On 1 January 2027 UTC I inspected [Jha and Thangadurai, arXiv:2612.33963v1](readme.md#overview) for Sheng Yin.
The [definitions and Lemmas 3.1 through 3.3 on p. 7](../../../literature/pdf/JT26b--arxiv-v1.pdf#page=7) use a finite extension \(M/\mathbb Q_p\), its maximal unramified subfield \(M_0\) and a uniformizer \(\pi\) with Eisenstein polynomial \(g\) over \(M_0\).
The additive valuation satisfies \(\nu(p)=\log p,\ \nu(0)=+\infty\).
For \(t=f(\pi)\), \(f\in\mathcal O_{M_0}[T]\), the quantity is
\[
 j(t)=\nu(\operatorname{Ann}_{\mathcal O_M}(dt))
     =\big(\nu(g'(\pi))-\nu(f'(\pi))\big)_+ ,
 \qquad dt\in\Omega^1_{\mathcal O_M/\mathbb Z_p}.
\]
The valuation of an ideal in this formula is the valuation of a generator.
Here \(u_+=\max(u,0)\), with value zero also at \(-\infty\).
The module of Kähler differentials represents derivations over \(\mathbb Z_p\).
For the calculation one can take the symbols \(dx\) subject to additivity, the product rule and vanishing on \(\mathbb Z_p\).

I checked the calculation using the [local basis and different](../../../claims/Yin_C_G1022_v8.md#local).
The generator of the unramified ring in that argument has a defining monic polynomial with derivative a unit.
Differentiating its relation therefore kills its differential.
The only remaining generator is \(d\pi\), with relation \(g'(\pi)d\pi=0\).
There is no other constraint because \(f(\pi)\mapsto f'(\pi)\bmod g'(\pi)\) respects the defining polynomial and gives a derivation sending \(\pi\) to one in the quotient.
This proves the displayed formula, including the case of the zero differential.
Multiplication of a differential by an integral scalar subtracts the valuation of the scalar from its charge, with truncation at zero.
This verifies the rules for integral polynomials, inverses of units and positive powers in Lemma 3.3.

In Lemma 3.2 the authors use lengths in the exact sequence of differentials and transitivity of the different to prove invariance under finite extension.
I read that argument without checking the cited reference for transitivity.
The comparison below also gives invariance directly by working in a common \(\mathbb C_p\).

<a id="comparison"></a>
## The unit in the first-order comparison

I checked [Lemma 4.2 on p. 9](../../../literature/pdf/JT26b--arxiv-v1.pdf#page=9) in the conventions of [Ope26w, pp. 8 and 10](../Ope26w/Yin_U001.md#first-order-ring).
Write \(A=A_{\rm inf}\), with \(\theta:A\to\mathcal O_{\mathbb C_p}\), kernel \(\xi A\) and \(\xi=p-\langle p\rangle\).
Thus \(A/pA=\mathcal O_{\mathbb C_p^\flat}\), whose valuation of the image of a bracket \(\langle w\rangle\) is \(\nu(w)\).
The algebraic lift to \(H=A[1/p]/(\xi^2)\) is denoted by a tilde.
For integral algebraic \(t\), let
\[
           \partial t=\theta((\widetilde t-\langle t\rangle)/\xi).
\]
Changing the bracket to any other representative in \(A\) changes the result by an integral element.
The identity in the lemma is \(j(t)=(-\nu(\partial t))_+\).

Here are details of the unit assertion in the printed proof.
One can lift the unramified coefficients into \(A\).
Indeed the nonzero elements of the residue field of \(M_0\) form a cyclic group of order \(q-1\), where \(q\) is the field size.
Lift a generator to a root \(\zeta\) of \(X^{q-1}-1\) by simple-root lifting.
Its residue generates the field, so the powers of \(\zeta\) span \(\mathcal O_{M_0}\) over \(\mathbb Z_p\) by successive approximation.
Choose its compatible \(p\)-power roots inside this same group of roots of unity and use the Teichmüller lift of the resulting system.
It is a root of \(X^{q-1}-1\) in \(A\).
In the factorization by the minimal polynomial of \(\zeta\) over \(\mathbb Q_p\) the complementary factor evaluates at \(\zeta\) to a unit, since the derivative of the product is a unit.
Both factors are monic integral by their roots.
The unit criterion in \(A\) now shows that the lift satisfies the minimal polynomial there.
It induces the required ring map on \(\mathbb Z_p[\zeta]\), agreeing in \(H\) with the algebraic lift by uniqueness.
This includes \(q=2\).

Use these lifts in \(g\) and form \(U=g(\langle\pi\rangle)/\xi\in A\).
With \(e=[M:M_0]\), the reduction of the numerator modulo \(p\) is the \(e\)-th power of the reduction of \(\langle\pi\rangle\).
Its tilt valuation is \(e\nu(\pi)=\log p\), equal to that of the reduction of \(\xi\).
The quotient therefore reduces to a unit, so \(\theta(U)\) is a unit.
Expanding \(g(\widetilde\pi)\) in the square-zero ideal gives \(0=\theta(U)+g'(\pi)\partial\pi\).
Using \(f(\langle\pi\rangle)\) as the integral representative for \(t\) then yields
\[
              \partial t\equiv f'(\pi)\partial\pi
                               \pmod{\mathcal O_{\mathbb C_p}}.
\]
Taking the negative part of the valuation proves Lemma 4.2, including \(e=1\).
The right side of the lemma depends only on the point in the fixed algebraic closure, and the formula with the local derivative is preserved by isomorphisms of valued extensions.
The calculation uses the structural facts on the period ring at the scope of the cited inspection.

<a id="global"></a>
## Global normalization and limits of this check

The [sum in §3.2, p. 8](../../../literature/pdf/JT26b--arxiv-v1.pdf#page=8) for a nonzero number \(x\) in a number field \(K\) uses the local coordinate \(x\) if \(|x|_v\le1\) and \(1/x\) otherwise.
Its local term is multiplied by \([K_v:\mathbb Q_p]/[K:\mathbb Q]\).
The sum \(J(x)\) is independent of \(K\) by the local comparison and the sum of local degrees above a fixed place.
The local equations show that only ramified places can contribute.
I checked the truncation in Proposition 3.4 on p. 8 directly from the power rule.
The upper bound there replaces \(j(t)\) by the valuation of the whole different, which may enlarge it.

This inspection covers the local identification and the stated global conventions.
It does not establish the external spectral comparison used in §4, the numerical optimization in that section or any later global height assertion of JT26b.
The [earlier reading of the conditional statement](readme.md#critical) and the [scope of the Ope26w inspection](../Ope26w/Yin_U001.md#audit-scope) identify the relevant limitations.
