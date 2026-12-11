---
author: Yin
---

# Discriminants of actual powers and a Mahler bound on the original orbit

<a id="gap"></a>
## A gap at bounded normalized discriminant

Let \(\alpha\) be a nontorsion algebraic unit, let \(P\) be its monic minimum, and write \(d=\deg P,\ \Delta_P=|\operatorname{disc}P|,\ D=d/\Delta_P^{1/d}\) and \(\mu=\log M(P)>0\).
Then, with \(B=\max(1,D)\),
\[
                  \mu>\frac{\log2}{8B(8B+1)}.                              \tag{1}
\]
In particular bounded \(D\) alone gives an effective gap, with arbitrary coincidences among powered roots and with no restriction on the number of expanding conjugates.
For every sequence of these units with \(\mu\to0\) one has
\[
                    \liminf \mu D^2\ \ge\ \frac{\log2}{4}.                  \tag{2}
\]
The same conclusions hold for nonzero nontorsion algebraic integers, since every nonunit has measure at least two and the right side of (1) is smaller than \(\log2\).
Here the discriminant is that of the minimal polynomial in the power basis.
The proof uses the [finite-prime discriminant estimate](Yin_C_G0219_v1.md#finite-prime-discriminant-gap) at a power of the original unit, with a discriminant comparison that holds before any choice of prime.
The [integer residue transport](Yin_C_G0904_v205.md#transport) previously controlled the powered parameter using the absolute sum of supplied integer-moment weights.
The present bound uses only the original discriminant.

<a id="fibres"></a>
## Discriminants of two power bases

More generally, let \(\alpha\) be any nonzero algebraic integer, let \(k\ge1\), and let \(Q\) be the monic minimum of \(\alpha^k\).
Write \(n=\deg Q,\ h=d/n,\ D_Q=n/|\operatorname{disc}Q|^{1/n}\), and set the discriminant of a linear monic polynomial equal to one.
The roots of \(P\) above each root \(\beta\) of \(Q\) form a set \(A_\beta\) of exactly \(h\) distinct \(k\)-th roots of \(\beta\), by transitivity.
Write \(A_\beta=a_\beta E_\beta\), where \(a_\beta\in A_\beta\) and \(E_\beta\) consists of \(h\) distinct \(k\)-th roots of unity.
Let \(V(E)\) denote the ordinary Vandermonde determinant on \(E\), using exponents from zero to \(h-1\).
Then
\[
             D_P:=d/\Delta_P^{1/d}
             \ \ge\ |\operatorname{Norm}(\alpha)|^{-(h-1)/d}D_Q.           \tag{3}
\]
In particular \(D_{\alpha^k}\le D_\alpha\) for all actual powers of a unit.

To see the divisibility behind (3), for each \(\beta\) divide \(X^k-\beta\) by \(\prod_{y\in A_\beta}(X-y)\) in a splitting field containing the roots of all these polynomials.
The quotient is monic with algebraic-integer coefficients because its roots are the remaining \(k\)-th roots of \(\beta\).
Evaluate it at each root lying above every other \(\beta'\), and let \(I\) be the product of all these values.
Empty products equal one.
This nonzero algebraic integer is fixed by Galois and hence is a nonzero rational integer.
The product over all ordered distinct blocks of their powered differences is \(|\operatorname{disc}Q|^h\) in absolute value, since each powered difference occurs once per lift of its first argument.
Thus the absolute product of the original differences between distinct blocks equals \(|\operatorname{disc}Q|^h/|I|\).
The within-block contribution to \(\Delta_P\) is exactly
\[
         |\operatorname{Norm}(\alpha)|^{h-1}\prod_{\beta}|V(E_\beta)|^2.
\]
Each column of this latter Vandermonde has norm \(\sqrt h\), so \(|V(E_\beta)|^2\le h^h\).
Multiplication of the two contributions gives (3).

For units, equality in (3) holds precisely when \(h\mid k\), \(P(X)=H(X^h)\) for a monic integer polynomial \(H\), and \(\mathbb Z[\alpha^h]=\mathbb Z[\alpha^k]\).
Indeed equality forces every \(V(E_\beta)\) to attain its Hadamard bound.
For \(h>1\), orthogonality of the rows of the Vandermonde says that the ratio of every two distinct nodes is a nonidentity \(h\)-th root of unity.
Thus each block is a full regular \(h\)-gon, which implies \(h\mid k\) and invariance of the full root set under multiplication by every \(h\)-th root of unity.
These conclusions also hold for \(h=1\).
Monicity and this invariance give \(P(X)=H(X^h)\), where the \(n\) roots of \(H\) are the distinct \(h\)-th powers and give the full orbit of \(\alpha^h\).
At this full radical step (3) is an equality by the product identity above with \(I=1\).
The remaining step from \(\alpha^h\) to \(\alpha^k\) preserves degree and field, and the discriminants of the power bases differ by the square of \([\mathbb Z[\alpha^h]:\mathbb Z[\alpha^k]]\).
This proves both necessity and sufficiency, including equal-degree powering.

<a id="partial"></a>
## The exact within-fibre charge at one prime

For \(k=p\) prime and \(h=[\mathbb Q(\alpha):\mathbb Q(\alpha^p)]>1\), the Galois action on ordered pairs of distinct roots in the same block permutes their ratios, which are nontrivial \(p\)-th roots of unity.
It sends any one such ratio to each of its \(p-1\) conjugates.
Every nonidentity \(p\)-th root therefore occurs the same number \(d(h-1)/(p-1)\) of times.
Taking the product of \(|1-y/x|\) over these pairs gives precisely \(p^{d(h-1)/(p-1)}\) by the cyclotomic value at one.
For a unit the omitted factors \(|x|\) have product one.
For \(h=1\) the empty product has the same expression.
Consequently for units
\[
          D_P=h\,p^{-(h-1)/(p-1)}\,|I|^{1/d} D_Q.                          \tag{4}
\]
The explicit coefficient is at least one by concavity of the logarithm between 1 and \(p\).
For the full drop \(h=p\) every quotient polynomial in the preceding section is one, so \(D_P=D_Q\).

Fix any odd prime \(p>2D_P\).
Remove full drops by repeatedly taking actual \(p\)-th powers while the relative degree is \(p\).
Each such drop reduces the degree and preserves both the parameter and the logarithmic measure, by (4) and the common fibre multiplicity.
At the resulting element \(x\), either \(p\) preserves its degree, or the next relative degree is some \(2\le h<p\).
In the latter case the [two-layer lemma](Yin_C_G0904_v205.md#layers) shows that \(p\) preserves the degree of \(x^p\).
A nontorsion unit and its positive powers always have degree at least two.
Applying the finite-prime estimate in the two cases gives, respectively,
\[
 \mu\ \ge\ \frac{\log(p/(2D_P))}{2(p+1)}
 \quad\text{or}\quad
 \mu\ \ge\ \frac{h}{2p(p+1)}
               \log\frac{p\,h\,p^{-(h-1)/(p-1)}}{2D_P}.                   \tag{5}
\]
Here \(\log M(x^p)=(p/h)\mu\), and the increase of the ordinary measure is charged before returning to the original \(x\).
The [source degree reductions](../audits/literature/Mat96/Yin_U001.md#reductions) take a root-of-unity twist in the partial case.
Equations (3)–(5) compare the actual powers only and assert no monotonicity under that twist.

By [Bertrand's postulate](../audits/literature/Erd32/Yin_U001.md#erd32-u001), with \(N=\lfloor4B\rfloor\), one can take \(N<p<2N\), giving \(4B<p<8B\).
Indeed \(p\) is an integer exceeding \(\lfloor4B\rfloor\).
The coefficient in (4) is at least one, so either case of (5) gives \(\mu>\log2/[p(p+1)]\), proving (1).

For (2), along a shrinking sequence (1) implies \(D_P\to\infty\).
Fix \(\eta>0\) and take \(p\sim2(1+\eta)D_P\) by the [prime number theorem](../audits/literature/Ked07/Yin_U001.md#siegel-walfisz) at modulus one, for example by taking the least prime above this target.
In the first case of (5), \(\mu D_P^2\to\infty\).
In the second, along a subsequence with \(h\to\infty\) the same conclusion follows using (4)'s coefficient at least one.
For bounded \(h\), pass to a constant \(h\ge2\).
The coefficient tends to \(h\), and (5) yields
\[
 \liminf \mu D_P^2\ \ge\
       \frac{h\log(h(1+\eta))}{8(1+\eta)^2}
       \ \ge\ \frac{\log(2(1+\eta))}{4(1+\eta)^2}.
\]
These cases exhaust subsequences realizing a finite lower limit.
Letting \(\eta\) decrease to zero proves (2).

<a id="padding"></a>
## Why the minimal polynomial matters

For any fixed nontorsion unit minimum \(P\), write \(F_k=(X^k-1)P\).
This is a squarefree monic integral polynomial with \(M(F_k)=M(P)\).
Along an unbounded sequence of integers \(k\),
\[
        \frac{\deg F_k}{|\operatorname{disc}F_k|^{1/\deg F_k}}
                 \longrightarrow M(P)^{-2}.                              \tag{6}
\]
Indeed for each of the finitely many unit-circle roots \(z\) of \(P\) we can simultaneously arrange \(z^k\to z\) with \(k\to\infty\).
For instance take an increasing subsequence of the tuples of positive powers converging in the compact torus, choose its successive indices with gaps tending to infinity, and then take \(k\) equal to each gap plus one.
Since none of these roots is one, their factors \(|1-z^k|\) stay bounded away from zero on this sequence.
Interior roots contribute \(o(1)\) to the logarithm of the resultant and each exterior root contributes \(k\log|z|+o(1)\).
Therefore \(k^{-1}\log|\operatorname{Res}(X^k-1,P)|\to\mu\).
Substitution in \(|\operatorname{disc}F_k|=k^k\Delta_P|\operatorname{Res}(X^k-1,P)|^2\) gives (6).
In particular every Mahler value arising from such a \(P\) also arises on squarefree monic inputs with normalized discriminant smaller than one.
Consequently a degree-independent gap for all such reducible inputs, even restricted to parameters below one, would already exclude every hypothetical sequence of units with positive logarithmic measure tending to zero.
Equations (1) and (2) apply to the irreducible minimum and give no uniform upper bound for its normalized discriminant.

## Assessment history

### Decision discriminant-under-powers

| Field | Value |
| --- | --- |
| date | 2026-12-11T11:05 |
| status | proved |
| reason | The normalized discriminant of an algebraic unit decreases weakly under every actual power, with an exact prime-fibre charge, yielding a degree-free Mahler gap on every original orbit with bounded normalized discriminant. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Bound on the original orbit](#gap) | Effective and asymptotic bounds, minimal-polynomial convention, and the extension to nonunits. |
| argument | [Power-basis discriminants](#fibres) | Cardinalities, integral complementary product, every power in the discriminant formula, nonunit norm, both directions of unit equality and the order index. |
| argument | [Prime fibers and constants](#partial) | Ratio multiplicities, full and partial steps, normalized discriminant and measure factors, explicit prime endpoints and every limiting branch. |
| argument | [Cyclotomic padding](#padding) | Squarefreeness, simultaneous return for the circle roots, degree and resultant limit, and the implication for reducible inputs. |
| dependency | [Finite-prime determinant](Yin_C_G0219_v1.md#finite-prime-discriminant-gap) | Nonzero integral nontorsion input of degree at least two, degree preservation, resultant and discriminant factors, and the single-prime constant. |
| dependency | [Successive actual powers](Yin_C_G0904_v205.md#layers) | Both cases of the affine argument over the ring modulo the square of an odd prime, applied after the last complete degree drop. |
| dependency | [Bertrand interval](../audits/literature/Erd32/Yin_U001.md#erd32-u001) | Strict endpoints for the integer argument at least four. |
| dependency | [Prime counts](../audits/literature/Ked07/Yin_U001.md#ked07-u001) | Modulus one and logarithmic error exponent two give the ordinary prime number theorem, sufficient for a prime asymptotic to each prescribed growing target from above. |
| dependency | [Integer-moment transport](Yin_C_G0904_v205.md#transport) | Historical comparison with the estimate using the sum of absolute weights at the original nodes. |
| dependency | [The source reduction](../audits/literature/Mat96/Yin_U001.md#mat96-u001) | Historical comparison with the twist used at a partial drop in the inspected source passage. |
| review | [Independent review of the estimates and their scope](../audits/reviews/Yin_R_G1438_v1.md#finding) | The stated proof and its dependency interfaces. |

## Current assessment

[Selected decision](#decision-discriminant-under-powers)
