---
author: Yin
---

# The real precision of a fixed-prime quartic and the number of copies required by a powered observation

<a id="tradeoff"></a>
## A lower bound at every precision exponent

Fix \(p\), an integer \(s\ge1\), and an irreducible reciprocal monic integer unit \(L(z)=z^g S(T)\) of degree \(2g>2\) and positive measure, with \(T=2+z+z^{-1}\).
Use the [quartic with unit linear coefficient](Yin_C_G0922_v7.md#criterion), \(a=qT^2+uT+v\), \(q=p^e\), \(p\nmid u\), \(P=z^2a(T)/q\), \(X=a(T)/q\).
Take a sequence of increasing \(e\), with one simple trace root in \((0,4)\), the other at \(4+\delta>4\), and \(m(P)=O(q^{-\beta})\) for a fixed \(0\le\beta\le1/2\).
At \(\beta=0\) only a bounded monic measure is required.
For the single observation \(X^s\) the cleared numerators are \(C=q^s U+a^s V\), \(U,V\in\mathbb Z[T]\), \(V\ne0\), and the [unrestricted affine minimum](Yin_C_G0922_v2.md#cost) is \(-s\log q\).
Let \(h_e^{(s)}\) be the smallest degree of a nonzero such \(C\) with \(m_T(C)=0\), allowing \(+\infty\) if none exists.
Assume \(h_e^{(s)}\to\infty\).

Suppose at every depth in the sequence there is a cleared numerator whose centered pullback is, up to sign, the product of \(j\) copies \(L(\pm z^{M_i})\), \(M_i\ge1\), and an arbitrary monic cyclotomic product.
Assume its total degree is bounded independently of \(e\).
The signs, exponents and cyclotomic product may all vary.
Then \(S\) has a root in \(\mathbb Z_p\), \(j\ge s\), and
\[
                    \frac{s}{j-s+1}\le 2-2\beta .                         \tag{1}
\]
In particular bounded monic measure already forces \(j\ge s-1+\lceil s/2\rceil\).
At the optimal real rate \(m(P)=O(q^{-1/2})\) it forces \(j\ge2s-1\).
The latter bound is attained for every locally eligible seed by a single quartic at every sufficiently large depth.
The assertion bounds the number of copies among the stated dilations and corrections at bounded numerator degree.

<a id="jets"></a>
## Multiplicity and depth at one non-torsion trace

There is a unique \(p\)-adic root \(\gamma_e\in\mathbb Z_p\) of \(a\) reducing to \(-v/u\bmod p\), by Hensel's lemma since \(a'=2qT+u\) is a unit on \(\mathbb Z_p\).
It satisfies
\[
           a(T)=(T-\gamma_e)\bigl(u+2q\gamma_e+q(T-\gamma_e)\bigr).
\]
The second factor is a polynomial unit modulo \(q^s\), with inverse obtained by truncating its geometric expansion after \(s\) terms.
The [single-observation Hasse criterion](Yin_C_G0922_v5.md#jets) therefore gives, at this precision,
\[
  C\in(q^s,a^s)\quad\Longleftrightarrow\quad
        C^{[i]}(\gamma_e)=0\bmod q^s\quad(0\le i<s),\qquad
        C^{[i]}(t)=[Y^i]C(t+Y).
\]
Here coefficients modulo \(q^s\) lift to integers, and a monic numerator in the ideal needs \(V\ne0\) by reduction modulo \(p\).

Bounded degree allows passage to a subsequence on which all dilations and the cyclotomic product are fixed, since only finitely many conductors have bounded totient.
Centering gives
\[
 C(T)=\pm K(T)\prod_{i=1}^j S\bigl(2+\epsilon_i D_{M_i}(T-2)\bigr),
       \qquad \epsilon_i=\pm1,\quad D_M(w+w^{-1})=w^M+w^{-M},
\]
where \(K\) is an integral monic trace polynomial of measure zero after normalizing sign, as in the [dilation argument](Yin_C_G0922_v7.md#obstruction).
Choose a further subsequence with \(\gamma_e\to\sigma\in\mathbb Z_p\).
The Hasse congruences imply that \(\sigma\) is a root of \(C\) of multiplicity at least \(s\).

If \(\sigma\) is a torsion trace, all the dilated seed factors are nonzero there, since any signed power of a root of unity is again torsion.
Their valuations at \(\gamma_e\) are then bounded, giving \(v_p K(\gamma_e)\ge se-O(1)\) by the zeroth congruence.
In each Hasse derivative of \(K^{2s}\) of order at most \(s-1\), every summand still contains at least \(s+1\) undifferentiated factors \(K(\gamma_e)\), with all other factors integral.
Thus \(K^{2s}\) is a feasible monic zero-measure numerator at all sufficiently large depths in the subsequence.
Its degree is fixed, contradicting the escaping first zero degree.

Consequently \(\sigma\) is a root of at least one of the seed factors, and \(2+\epsilon_iD_{M_i}(\sigma-2)\) gives a root of \(S\) in \(\mathbb Z_p\).
In particular \(\sigma\) is irrational, since \(S\) has no rational root.
Each vanishing factor has a simple root at \(\sigma\).
Indeed \(S\) is separable, and after choosing \(w+w^{-1}=\sigma-2\) we have \(w\ne\pm1\) and \(w^{2M_i}\ne1\) by nontorsion.
The derivative of \(D_{M_i}\) there equals \(M_i(w^{M_i}-w^{-M_i})/(w-w^{-1})\ne0\).
Writing \(t\) for the multiplicity of \(C\) at \(\sigma\), we obtain \(s\le t\le j\).

The polynomial \(C^{[s-1]}(T)\) has multiplicity exactly \(t-s+1\) at \(\sigma\), since the leading local coefficient is that of \(C\) multiplied by the nonzero integer \(\binom{t}{s-1}\).
Also \(a(\sigma)\ne0\).
Indeed \(\sigma\) is an algebraic integer because it is a root of a monic trace numerator up to sign.
If its degree is two, an equality \(a(\sigma)=0\) would make \(a\) equal to \(q\) times its integral monic minimum, contrary to \(p\nmid u\), and larger degree excludes equality immediately.
The linear factorization of \(a\) gives \(v_p a(\sigma)=v_p(\sigma-\gamma_e)\).
The highest required Hasse congruence and convergence to \(\sigma\) give
\[
            v_p a(\sigma)\ge \frac{se}{t-s+1}-O(1).                      \tag{2}
\]
The bounded term comes from the remaining polynomial factor of \(C^{[s-1]}\), whose value at \(\sigma\) is nonzero.

<a id="subspace"></a>
## An archimedean endpoint and a fixed \(p\)-adic linear form

The real root pattern gives \(\delta=2(\cosh m(P)-1)=O(q^{-2\beta})\), with the bounded-measure interpretation at \(\beta=0\).
Consequently \(|u|+|v|=O(q)\) and \(0<|a(4)|=q(4-x)\delta=O(q^{1-2\beta})\) for the interior trace root \(x\).
Use the rational integral vector \({\bf x}_e=(q,u,v)\), whose coordinates are primitive since \(q\) is a power of \(p\) and \(u\) is a \(p\)-adic unit.
Its projective height is \(\log q+O(1)\).
Use at infinity the three forms with values \(q,u,16q+4u+v\), and at \(p\) the three with values \(q,u,\sigma^2q+\sigma u+v\).
Each system is independent, with determinant one in the given coordinates.

To apply the [number-field Subspace Theorem](../audits/literature/Xia24/Yin_U001.md#subspace-and-unit-equations), take a normal number field containing all conjugates of \(\sigma\) and all places over infinity and \(p\).
At each place over \(p\) choose the conjugate whose image in the local algebraic closure is the chosen element \(\sigma\in\mathbb Q_p\).
Such a choice exists because the field is normal, and its image under any embedding into \(\overline{\mathbb Q}_p\) contains all the roots of the minimal polynomial.
At all archimedean places use the same rational forms.
On the rational vectors the local weight exponents sum to one over each rational place, so the normalized product of the six sets of evaluations, grouped over those two rational places, is at most
\[
           O\!\left(q^{\,2-2\beta-s/(t-s+1)}\right).
\]
Indeed the archimedean product is \(O(q^{3-2\beta})\) and the \(p\)-adic one is at most \(O(q^{-1-s/(t-s+1)})\) by (2).
All other finite places have vector norm one, as does each place over \(p\).
Thus if the displayed exponent is strictly negative, the sum of normalized logarithmic proximities exceeds three times the projective height by a fixed positive proportion for all large \(e\).
The Subspace Theorem puts this infinite sequence in finitely many proper hyperplanes.
Each intersects the rational vectors in a proper rational linear subspace, by expanding its coefficients in a rational basis of the number field.

Pass to an infinite subsequence satisfying \(Aq+Bu+Cv=0\) for one nonzero rational triple \((A,B,C)\).
After a further subsequence \(u\to u_*\in\mathbb Z_p^\times\), and \(a(\gamma_e)=0\) gives \(v\to-\sigma u_*\).
Taking the \(p\)-adic limit yields \(B-C\sigma=0\).
The irrationality of \(\sigma\) gives \(B=C=0\), and then \(Aq=0\) forces \(A=0\), a contradiction.
Hence \(s/(t-s+1)\le2-2\beta\), which implies (1) since \(t\le j\).
This use of the Subspace Theorem gives no effective threshold in \(e\).

<a id="sharp"></a>
## Attainment with \(2s-1\) copies at optimal real precision

For any \(\sigma_0\in\mathbb Z_p\) with \(S(\sigma_0)=0\), use the [fixed-prime quartics](Yin_C_G0922_v7.md#quartic) with \(a(\sigma_0)\in q\mathbb Z_p\), \(m(P)\asymp q^{-1/2}\), irreducibility and full degree at every power.
The exact affine realization \(S=aW+qE\) has \(\deg W=g-1\), \(\deg E=g+1\).
Expand the product of \(2s-1\) copies.
Every term having at least \(s\) factors \(a\) is divisible by \(a^s\), and every other term is divisible by \(q^s\).
This gives \(S^{2s-1}=q^sU+a^sV\) of deficit \((2s-1)m(L)\).
Both multipliers have degree bounded by \((2s-1)(g+1)\), independently of \(e\), and \(V\ne0\) since \(S\) is monic.

Any zero-measure cleared numerator \(K=q^sU+a^s V\), made monic by a sign if necessary, has \(K(\sigma_0)\in q^s\mathbb Z_p\).
The [trace resultant bound](Yin_C_G0922_v7.md#cutoff) gives \(\deg K\ge s\log q/(d\log 2+m(L))\), with \(d=2g\).
The first zero degree thus escapes as required, and the constructed tests occupy a vanishing fraction of it.
This proves the exact copy count at \(\beta=1/2\) for every locally eligible seed and every \(s\).
Intermediate values of \(\beta\) give the necessary bound (1), with no assertion that equality can always be attained there.

## Assessment history

### Decision precision-copy-count

| Field | Value |
| --- | --- |
| date | 2026-12-10T15:53 |
| status | proved |
| reason | The two-place estimate gives the necessary copy count and the endpoint construction attains it at optimal real precision. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Copy count](#tradeoff) | Copy count. |
| argument | [Local Hasse jets](#jets) | Local Hasse jets. |
| argument | [Two-place product](#subspace) | Two-place product. |
| argument | [Sharp endpoint](#sharp) | Sharp endpoint. |
| dependency | [Prime-power signed model](Yin_C_G0922_v7.md#criterion) | Prime-power signed model. |
| dependency | [Affine minimum](Yin_C_G0922_v2.md#cost) | Affine minimum. |
| dependency | [Hasse criterion](Yin_C_G0922_v5.md#jets) | Hasse criterion. |
| dependency | [Centered dilations](Yin_C_G0922_v7.md#obstruction) | Centered dilations. |
| dependency | [Number-field Subspace Theorem](../audits/literature/Xia24/Yin_U001.md#xia24-u001) | Number-field Subspace Theorem. |
| dependency | [Locally eligible quartics](Yin_C_G0922_v7.md#quartic) | Locally eligible quartics. |
| dependency | [Trace resultant](Yin_C_G0922_v7.md#cutoff) | Trace resultant. |
| review | [Independent review of precision and local multiplicity](../audits/reviews/Yin_R_G1221_v1.md#finding) | Independent review of precision and local multiplicity. |

## Current assessment

[Selected decision](#decision-precision-copy-count)
