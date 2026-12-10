---
author: Yin
---

# Heights at torsion points of Salem polynomials obtained from sparse completions

<a id="sparse-values"></a>
## A height bound outside the cyclotomic roots

Let \(F\in\mathbb Z[X]\) be monic, irreducible and of positive logarithmic Mahler measure \(\mu=m(F)\).
Suppose a nonzero rational Laurent polynomial with at most \(s\) terms has \(F^e\), \(e\ge1\), as its complete monic noncyclotomic part after removing monomials.
After normalizing by a scalar and a monomial the sparse polynomial is \(T=CF^e\), with \(C\) its full monic cyclotomic part.
Let \(E\) be the finite set of distinct roots of \(C\).
There is a constant \(N_s\) depending only on \(s\) such that every root of unity \(\xi\notin E\) satisfies
\[
              h(F(\xi))\le K:=\mu+\frac{s-1+N_s}{e}\log 2,             \tag{1}
\]
where \(h\) is the absolute logarithmic Weil height.
The degrees, conductors and coefficients of the original completion may vary.

Indeed the [torsion cosets](Yin_C_G0345_v330.md#cosets) and their [multiplicity layers](Yin_C_G0345_v330.md#multiplicity) give an identity of monic rational functions over \(\overline{\mathbb Q}\),
\[
                   C(X)=\prod_{i=1}^{N}(X^{g_i}-\omega_i)^{\epsilon_i},
      \qquad N\le N_s,\quad \epsilon_i\in\{-1,1\},
\]
with \(g_i\ge1\) and roots of unity \(\omega_i\).
In fact each layer is a union of a bounded number of binomial root sets.
Inclusion–exclusion on the root multiplicities of that union gives the displayed rational identity for the layer, since each nonempty intersection is again a binomial root set and monicity fixes the scalar.
Multiplying the layers gives the identity with the bound on \(N\) in the cited calculation.
Every binomial in this representation has its whole zero set in \(E\), including those from intersections.
At \(\xi\notin E\) all factors thus have well-defined nonzero values of height at most \(\log 2\), by integrality and the bound two at every complex embedding.
It follows that \(h(C(\xi))\le N_s\log2\).
The normalized \(T=CF^e\) is integral, and the [indexed sparse coefficient bound](Yin_C_G0912_v2.md#centered-logs) gives \(\|T\|_1\le2^{s-1}\exp(e\mu)\) for the sum of its absolute coefficients.
Hence \(h(T(\xi))\le e\mu+(s-1)\log2\).
The height inequality for the quotient \(F(\xi)^e=T(\xi)/C(\xi)\) proves (1).

<a id="sampling"></a>
## Which orders can have large quotients under powering

For a positive integer \(a\), put \(F_a=F_{[a]}\), using the full powered root list, and for a root of unity \(\zeta\) put
\[
                     B_a(\zeta)=\prod_{\substack{\xi\in E\\\xi^a=\zeta}}F(\xi).
\]
These products are nonzero since \(F\) has no torsion root.
At every order, for every prime \(p\), one has
\[
 \left|h\big(F_{ap}(\zeta)/F_a(\zeta)\big)
         -h\big(B_{ap}(\zeta)/B_a(\zeta)\big)\right|\le a(p+1)K .      \tag{2}
\]
Indeed \(F_a(\zeta)\) is up to sign the product of \(F(\xi)\) over all \(a\)-th roots of \(\zeta\).
After separating \(B_a\), every other factor satisfies (1).
The same holds at \(ap\), and \(|h(xy)-h(x)|\le h(y)\) proves (2).
Thus the possible excess over this bound is determined by the values of \(F\) on \(E\).

Outside \(E^a\cup E^{ap}\), where \(E^b=\{\xi^b:\xi\in E\}\), the quotient height is at most \(a(p+1)K\).
The excluded set is Galois invariant and has cardinality at most \(2\deg C\), so the sum of \(\varphi(q)\) over its distinct orders is at most \(2\deg C\), also when an entire orbit collapses to a single point under powering.
In particular the remaining orders prime to \(p\) up to \(Y=O_p(\sqrt{d+\deg C+1})\), with \(d=\deg F\), can be chosen to have total totient weight greater than \(3d\), by the [coprime totient estimate](Yin_C_G0911_v10.md#single-order).
Here one chooses a sufficiently large constant in \(Y\) to make the total weight exceed \(3d+2\deg C\).
If no degree bound on \(C\) is available, excluding its finite set of orders still leaves infinite totient weight.

For a family with fixed \(s\) and bounded positive \(\mu\), formula (2) at \(a=1\) supplies the upper hypothesis of the [prescribed-interval criterion](Yin_C_G0911_v10.md#interval-test) on every eligible member of that family.
It also does so for all degree-preserving powers with \(a\mu<v\), with a bound depending only on \(s,p,v\).
Indeed a nonzero root of an \(s\)-term polynomial has multiplicity at most \(s-1\) by the Vandermonde calculation for the multiplicity layers, and the [bounded-support Mahler gap](../audits/literature/DS17/Yin_U001.md#ds17-u001) gives \(e\mu=m(T)\ge\eta_s>0\).
Thus \(a\le v(s-1)/\eta_s\).
These assertions include bounded-support Salem–Boyd completions with variable seeds and the [three interlacing classes](Yin_C_G0914_v3.md#interlacing-boundary) at bounded output measure, by their sparse complete multiples.
An extension by this argument to unrestricted type IV witnesses would require sparse complete multiples with a uniform term bound.

When \(F\) is reciprocal and \(p\equiv 1\) or \(-1\) modulo the order of every \(\xi\in E\), the quotient bound \(a(p+1)K\) holds at every order.
The choice of sign may depend on the order.
Indeed \(\xi\mapsto\xi^p\) permutes \(E\), identifies the fibers defining \(B_{ap}\) and \(B_a\), and changes each value of \(F\) only by a root of unity since \(F(\xi^{-1})=\xi^{-d}F(\xi)\).
For example the [two-stage Salem sequence tending to the golden ratio](Yin_C_G0911_v3.md#critical-salem) has a moving seed with \((X^2-1)F=T\), \(\|T\|_1\le8\), and unbounded degrees.
Away from \(E=\{1,-1\}\) one may take \(K=\log16\) directly from \(F(\xi)=T(\xi)/(\xi^2-1)\).
The action on \(E\) is the identity for every odd prime, proving an all-order height bound \(a(p+1)\log16\) on this family.
The exponents \(a\) are uniformly bounded in each bounded positive measure window since the base measures have a positive infimum.

<a id="plastic-orders"></a>
## Classification at the exceptional orders of a subplastic family

Take the [subplastic Salem minima](Yin_C_G0918_v1.md#salem-grid)
\[
 F_d(X)=1+X^2f(X)\frac{X^d-1}{X^5-1},\qquad f=X^3-X-1,
\]
with \(d\) sufficiently large and divisible by \(60\).
Their exterior roots increase to the plastic number and all powers preserve degree.
Here \((X^5-1)F_d=X^{d+2}f-f^*\) has coefficient one-norm at most six.
Thus, directly at every root of unity outside \(E=\mu_5\), \(h(F_d(\xi))\le\log12\).
For \(a=1\), (2) gives \(h(F_{d,[p]}(\zeta)/F_d(\zeta))\le(p+1)\log12\) at every order other than \(1,5\), for every \(d\) in this family.
At the remaining orders the full classification, with \(p\) fixed and \(d\to\infty\), is as follows.

* If \(p\equiv\pm1\bmod5\), the same bound holds at every order.
* If \(p\equiv\pm2\bmod5\), the bound holds at order \(1\), and the height at each primitive fifth root is \(\log d+O_p(1)\).
* If \(p=5\), the height at \(1\) is \(4\log d+O(1)\) and the height at each primitive fifth root is \(\log d+O(1)\).
  Only order \(1\) of these two lies in the prime-to-\(p\) test in this case.

For the proof set \(N=d/5\).
At \(\xi\in\mu_5\) the exact value is \(F_d(\xi)=1+N\xi^2f(\xi)\).
At a primitive fifth root, \(u=\xi^2f(\xi)=1-\xi^2-\xi^{-2}\) is one of the two conjugate units \(u,u'=(3\pm\sqrt5)/2\).
For \(p\ne5\), the sole exceptional factor over \(1\) cancels.
Over a primitive fifth root, \(\xi\mapsto\xi^p\) preserves the value if \(p\equiv\pm1\bmod5\) and exchanges the conjugate units if \(p\equiv\pm2\bmod5\).
In the latter case the exceptional quotient is \(x/y\) or its inverse with \(x=1+Nu\) and \(y=1+Nu'\).
In \(\mathbb Q(\sqrt5)\) the ideal generated by \(x,y\) divides \((u'-u)\), since \(u'x-uy=u'-u\).
Its norm is therefore at most five, while the maximum of the two absolute values at each real embedding is comparable to \(N\).
The projective height formula gives \(h(x/y)=\log d+O(1)\), and (2) bounds the contribution of all other preimages.

For \(p=5\), the four exceptional factors different from \(F_d(1)\) remain at order \(1\) after cancellation.
Their product is the positive integer \((N^2+3N+1)^2\).
At a primitive fifth root the numerator has no exceptional preimage, while the exceptional denominator \(1+Nu\) has height \(\log d+O(1)\) since both real conjugates grow comparably to \(d\).
This proves the stated bounds.
Thus even on an irreducible subplastic family the all-order condition can fail at a prime-to-\(p\) order, while the weighted order condition holds throughout the family.

## Assessment history

### Decision sparse-torsion-quotients

| Field | Value |
| --- | --- |
| date | 2026-12-10T11:05 |
| status | proved |
| reason | Independent review confirms the term-count hypothesis on the complete multiple, every exceptional fiber and the separate fifth-order height asymptotics. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Height away from the cyclotomic roots](#sparse-values) | Height away from the cyclotomic roots. |
| argument | [Powered fibers and total exceptional weight](#sampling) | Powered fibers and total exceptional weight. |
| argument | [All prime classes on the subplastic family](#plastic-orders) | All prime classes on the subplastic family. |
| dependency | [Sparse torsion cosets](Yin_C_G0345_v330.md#cosets) | Sparse torsion cosets. |
| dependency | [Layers and intersections](Yin_C_G0345_v330.md#multiplicity) | Layers and intersections. |
| dependency | [Sparse coefficient bound](Yin_C_G0912_v2.md#centered-logs) | Sparse coefficient bound. |
| dependency | [Totient weight in a coprime range](Yin_C_G0911_v10.md#single-order) | Totient weight in a coprime range. |
| dependency | [Low-height interval condition](Yin_C_G0911_v10.md#interval-test) | Low-height interval condition. |
| support | [Bounded support gap](../audits/literature/DS17/Yin_U001.md#ds17-u001) | Bounded support gap. |
| dependency | [Covered interlacing constructions](Yin_C_G0914_v3.md#interlacing-boundary) | Covered interlacing constructions. |
| dependency | [Golden ratio example](Yin_C_G0911_v3.md#critical-salem) | Golden ratio example. |
| dependency | [Subplastic minimum and its five exceptional values](Yin_C_G0918_v1.md#salem-grid) | Subplastic minimum and its five exceptional values. |
| review | [Independent review](../audits/reviews/Yin_R_G1151_v1.md#finding) | Verification of the fixed statement and the indicated arguments. |

## Current assessment

[Selected decision](#decision-sparse-torsion-quotients)
