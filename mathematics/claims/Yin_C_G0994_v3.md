---
author: Yin
---

# Roots forced by reduction at two after cancellation in a determinant

<a id="origin"></a>
## What remains after the mixed factors cancel?

I developed this argument on 30 December 2026 UTC for Sheng Yin under [the individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) of the [common contract](../tasks/Yin_T_G0002_v1.md#contract).
The question arises in the [pencil construction](../strategies/Yin_S_G0068.md#mechanism).
A research delegate obtained a determinant from the tensor square of the companion action.
The reduced quotient satisfies (1) below at products of two roots, even though the mixed factors have cancelled in the three reduced lines.
The delegate asked whether the reduced numerators must contain many new roots and left the effect of arbitrary radical substitutions open.

I use the factor two in this interpolation to force zeros after reduction.
A short interval of Frobenius powers gives many products separated by ratios of large order.
The count concerns classes modulo all roots of unity and permits unbounded cyclotomic coefficient fields.
I then consider polynomials with coefficients in a field of bounded absolute degree.
In that case a large prime divisor of a residue degree can also exclude every low cost orbit in the solvable extension of the block field.

<a id="statement"></a>
## A count of distinct classes and two tests of the possible supports

Use the [total logarithmic Mahler measure](../audits/literature/Den09/Yin_U001.md#mahler-measure) with natural logarithms and the [absolute logarithmic height](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization) \(h\) including finite places.
Write
\[
 m(F)=\log|c|+\sum_i\log\max(1,|x_i|),\qquad F=c\prod_i(X-x_i)\ne0
\]
with multiplicities.
Take a monic polynomial \(P\in\mathbb Z[X]\) of degree \(d\) with \(|P(0)|=1\) and distinct roots forming a set \(R\).
Take polynomials \(U,V\) with algebraic integer coefficients satisfying
\[
 \begin{gathered}
  V(0)=1,\qquad \deg V\le d^2,\qquad 1\le q\le d,\quad q\in\mathbb Z,\\
  2U((ab)^{-1})=(a^q+b^q)V((ab)^{-1})
           \qquad(a,b\in R,\ a\ne b,\ ab\ne1).                       \tag{1}
 \end{gathered}
\]
There are no restrictions on where \(U,V\) have a common zero.
Use (1) on the actual polynomials being tested, including after any division.

For an arbitrary root \(\alpha\) of the reduction of \(P\) in \(\overline{\mathbb F}_2\), let
\[
 N=\operatorname{ord}(\alpha),\qquad
 t=[\mathbb F_2(\alpha):\mathbb F_2]\le d,\qquad
 L=\max(0,\lfloor\log_2(N/d^{20})\rfloor),\qquad
 J=\binom L2 .
\]
The order \(N\) is odd and \(\log_2\) uses base two.
Two nonzero algebraic numbers are equivalent if their quotient is a root of unity.
For a set \(S\) of nonzero numbers let \(n_S(V)\) count the distinct equivalence classes represented by roots of \(V\) belonging to \(S\).
Write \(\mu_\infty\) for the group of all roots of unity.
For all sufficiently large \(d\),
\[
 \boxed{\qquad n_{\overline{\mathbb Q}^{\,\times}\setminus\mu_\infty}(V)
                     \ge J .\qquad}                                   \tag{2}
\]
In particular the degree remaining after removal of all roots of unity, with or without multiplicities, is at least \(J\).
This bound holds over arbitrary number fields, with no hypothesis on \(m(P)\).
It holds separately for each root of the reduction and does not require that reduction to be squarefree.

For the next two tests take any shrinking sequence of monic strict records \(P\), so
\[
             \mu=m(P)>0,\qquad \mu\to0,
\]
and \(\mu\) is the least positive measure among nonzero integer polynomials of degree at most \(d\), strictly below the minimum through \(d-1\).
Use the tail on which these are irreducible reciprocal units and powers preserve the degree, by [C933 v35](Yin_C_G0933_v35.md#records).
Put
\[
 E=\mathbb Q(\mu_\infty),\quad K=E(\text{coefficients of }V),\qquad
 H=\overline m(V)=\mathbb E_\sigma m(V^\sigma),\qquad
 \ell=\log(3d).
\]
Here the average is over all complex embeddings of a finite field of definition over \(\mathbb Q\), counting both members of a complex pair.
Let \(L_P\) be the rational splitting field of \(P\), and define
\[
 \begin{split}
 \mathcal L&=\{x\ne0:x^j=\xi a^i\text{ for some }
       \xi\in\mu_\infty,\ a\in R,\ i\in\mathbb Z,\ j\in\mathbb Z_{>0}\},\\
 \mathcal D&=\{x\ne0:x^j=\xi\prod_{a\in R}a^{i_a}\text{ for some }
       \xi\in\mu_\infty,\ i_a\in\mathbb Z,\ j\in\mathbb Z_{>0}\},\\
 \mathcal A_K&=(K L_P)^{\mathrm{sol}}.
 \end{split}
\]
As in [C995 v1](Yin_C_G0995_v1.md#statement), the superscript denotes the compositum of the finite solvable Galois extensions of the indicated field.
All these sets of nonzero numbers, taking nonzero elements in the field case, are closed under inversion and multiplication by roots of unity.

**Bounded relative degree.**
If \([K:E]\le D\) for a fixed integer \(D\ge1\), then
\[
 \boxed{\quad n_{\overline{\mathbb Q}^{\,\times}\setminus\mathcal L}(V)
             \ \ge J-O_D(d H\ell^4).\quad}                            \tag{3}
\]
If also \(H=O(1)\), the same estimate holds with \(\mathcal D\) in place of \(\mathcal L\) eventually.
Thus if \((\log N)^2/(d\ell^4)\to\infty\) and \(H\) stays bounded, the number of classes outside \(\mathcal D\) is at least \((1-o(1))J\).
In particular restricting the nonzero factors to arbitrary rational powers of products of the original roots, even up to torsion, cannot give bounded measure in this range.

**Bounded absolute coefficient degree.**
Suppose the degree over \(\mathbb Q\) of the coefficient field of \(V\) is at most a fixed \(D_0\).
Use the [number of blocks \(u\)](Yin_C_G0995_v1.md#actions) of inverse pairs.
Let \(p_0\) be a prime divisor of \(t\) satisfying
\[
               p_0>\max(u,\ell^5).
\]
Define
\[
 L_0=\max(0,\lfloor\log_2(N/d^{20})-t/p_0\rfloor),\qquad
 J_0=\binom{L_0}2 .
\]
For \(H\le c_{D_0}\) with a sufficiently small positive constant and all sufficiently late records,
\[
 \boxed{\quad n_{\overline{\mathbb Q}^{\,\times}\setminus\mathcal A_E}(V)
          \ \ge J_0-O_{D_0}(d H\ell^4).\quad}                         \tag{4}
\]
In particular if \(H=o(1)\) and \(J_0\gg d\ell^4\), almost the entire indicated lower count of classes must come from outside the solvable extension of \(E L_P\).
The hypotheses on orders and residue degrees in these consequences are tests on the actual reduction of \(P\).

<a id="separation"></a>
## Reduction at a product of two distinct roots

Write
\[
                          V(X)=\prod_{j=1}^m(1-z_j X).
\]
Here \(m=\deg V\), and every \(z_j\) is a nonzero algebraic integer by the monic reversed polynomial.
Use a [finite Galois field](../audits/literature/Mil22/readme.md#finite-splitting-field) containing the roots, coefficients and \(z_j\).
Fix a prime over two and embed its residue field in \(\overline{\mathbb F}_2\).
A bar on an element will denote this reduction.
The reductions of the roots of \(P\) exhaust the roots of its reduction, with multiplicities, since \(P\) is monic.
All these reductions are nonzero.

Assume \(L\ge2\), as otherwise (2) is immediate.
By [the Frobenius description in finite fields](../audits/literature/Mil22/readme.md#finite-fields) one has \(N\mid 2^t-1\).
Each \(\alpha^{2^i}\), \(0\le i<L\), is the reduction of some \(a_i\in R\).
They are distinct because \(2^L<N\).
Set
\[
            Z=\{\alpha^{2^i+2^j}:0\le i<j<L\}.
\]
All exponents are positive and less than \(2^L\), and binary expansion makes them distinct.
Thus \(|Z|=J\).
Each member of \(Z\) and each ratio of two different members has order greater than \(N/2^L\ge d^{20}\), since any corresponding nonzero exponent has absolute value less than \(2^L\).
In particular \(a_i a_j\ne1\) for \(i<j\).
Also \(0<q|2^i-2^j|<N\), so \(\bar a_i^q+\bar a_j^q\ne0\).

For every automorphism \(\sigma\) over \(\mathbb Q\), the same relations (1) hold with \(U,V\) replaced by \(U^\sigma,V^\sigma\) because the set of tested ordered pairs is invariant.
Reduction in characteristic two now gives
\[
       V^\sigma(z^{-1})=0\ \text{after reduction for every }z\in Z,
       \qquad
       Z\subseteq\{\overline{\sigma z_j}:1\le j\le m\}.                \tag{5}
\]
In the first expression it is the coefficients of \(V^\sigma\) that are reduced before evaluation.
One may fix the prime throughout.

<a id="torsion"></a>
## One conjugate distinguishing all the classes

Adjoin \(z_0=1\) to the list for the following comparison.
Consider every ratio \(\xi=z_i/z_j\) in the extended list that is a root of unity.
If its order is \(2^h v\) with \(v\) odd, reduction of any conjugate has order \(v\).
Indeed the power of two part reduces to one, and the factorization of \(X^v-1\) remains separable in characteristic two.
The conjugates of the odd order part are uniform on the \(\varphi(v)\) primitive roots of that order for a uniform \(\sigma\), by [Mil22, Theorem 5.10](../audits/literature/Mil22/Yin_U001.md#cyclotomic-degree).
They remain distinct after reduction.
For odd \(v\), \(\varphi(v)\ge\sqrt v\) by multiplying \(p^{j-1}(p-1)\ge p^{j/2}\) for odd prime powers \(p^j\).
Thus for any fixed \(y\in Z\) or any ratio \(y\) of two different elements of \(Z\), we have
\[
                      \Pr_\sigma(\overline{\sigma\xi}=y)<d^{-10}.
\]
If its order differs from \(v\) the probability is zero.

There are at most \((d^2+1)^2\) tested ratios from the extended list and at most \(J^2+J\) tested values \(y\), with \(J\le d^2\).
The union bound is less than one for sufficiently large \(d\).
Fix an automorphism for which none of the equalities holds.
By (5), distinct members of \(Z\) must then lift to distinct classes of the original \(z_j\) with each \(z_j\) nontorsion.
This uses \(z_0\) to exclude individual torsion entries.
Taking inverses preserves distinctness of the classes, proving (2).
Merely fixing a conjugate at the outset could have left a large number of torsion entries matching the prescribed residues.

<a id="orbits"></a>
## Cost of the orbits contained in individual lines

For any \(x\ne0\) put \(\lambda_K(x)=[K(x):K]h(x)\).
With the convention on \(V(0)\), [C995 v1, (14)](Yin_C_G0995_v1.md#cost) gives
\[
                               H=\sum_{j=1}^m h(z_j).                \tag{6}
\]
Indeed \(z_j\) is integral and \(\log^+|\sigma z_j|\) is the measure of the corresponding linear factor.
Each \(K\)-orbit appears with constant multiplicity and contributes at least \(\lambda_K(z_j)\).
For a nontorsion entry its relative degree is at most \(d^2\), so
\[
                             \lambda_K(z_j)\gg_D \ell^{-4} .        \tag{7}
\]
This uses [C995 v1, (9)](Yin_C_G0995_v1.md#heights) at the scope of the [AD07 inspection](../audits/literature/AD07/Yin_U001.md#rational-base), including the use of a fixed quadratic base.
Thus at most \(O_D(H\ell^4)\) distinct nontorsion \(K\)-orbits occur.
If a member of such an orbit satisfies \(x^j=\xi a^i\), all the orbit members satisfy the same relation with the same exponents and some root of \(P\).
For a given root, the solutions are all equivalent.
Consequently these orbits contribute at most \(O_D(dH\ell^4)\) distinct classes in \(\mathcal L\).
Subtracting in (2) proves (3).
At bounded \(H\), [C995 v1, (1)–(2)](Yin_C_G0995_v1.md#statement) exclude any entry in \(\mathcal D\setminus\mathcal L\), since \(d/(\mu\ell^{69984})\to\infty\).
This proves the assertion on \(\mathcal D\).

<a id="field"></a>
## Restricting the residue degrees coming from the block field

Now use the bound \(D_0\) on the coefficient field over \(\mathbb Q\).
Take any nontorsion \(x=z_j\) and its full rational orbit of size \(r\).
Every image lies in a reversed polynomial from one of at most \(D_0\) conjugates of \(V\).
By (6) each list of inverse roots of such a conjugate has the same height sum \(H\).
Since the absolute height is invariant,
\[
               r\le D_0d^2,\qquad rh(x)\le D_0 H.
\]
Use \(E\) as base, and put \(j_0=[E(x):E]\).
The orbits over \(E\) inside the rational orbit are permuted transitively since \(E/\mathbb Q\) is Galois.
Their sizes all equal \(j_0\), so their number \(a=r/j_0\) satisfies
\[
              a\ll_{D_0} H\ell^4,\qquad
              \lambda_E(x)\le D_0 H.                               \tag{8}
\]
Indeed (7) for the base \(E\) applies with the harmless degree bound \(D_0d^2\), and \(a\lambda_E(x)=rh(x)\).

Let \(B\) be the fixed field in \(L_P\) of the kernel of the action on the \(u\) blocks.
It is Galois over \(\mathbb Q\) and its group embeds into the symmetric group on \(u\) labels by [the block action](Yin_C_G0995_v1.md#actions).
Set \(\mathcal S_E=(EB)^{\mathrm{sol}}\).
Suppose \(x\in\mathcal A_E\setminus\mathcal L\).
For \(H\le c_{D_0}\) on the tail, (8) and [C995 v1, (1)](Yin_C_G0995_v1.md#statement) give \(x\in\mathcal S_E\).
Decreasing \(c_{D_0}\) if necessary, the assertion following (3) of the same result gives
\[
       1\le f\le j_0,\qquad [EB(x^f):EB]\le2,                        \tag{9}
\]
where \(f\) counts the \(E\)-conjugates of \(x\) with torsion quotient by \(x\).

Put \(M=\operatorname{lcm}(1,\ldots,u)\).
For every automorphism \(\rho\) of \(\overline{\mathbb Q}\) over \(\mathbb Q\) we claim
\[
                              \rho^{2aM}(x^f)=x^f.                  \tag{10}
\]
First \(\rho^a\) stabilizes the \(E\)-orbit of \(x\).
Indeed the action on the \(a\) orbits factors through the abelian group of \(E/\mathbb Q\), so a permutation in its transitive image has cycles of the same length.
To see this directly, each group element carrying one point to another commutes with the permutation and hence carries its entire cycle to the other cycle.
The common length divides \(a\).
Choose an automorphism \(h_0\) fixing \(E\) with \(h_0(x)=\rho^a(x)\).
Then \(\tau=h_0^{-1}\rho^a\) fixes \(x\) and restricts to \(\rho^a\) on \(E\).
Both \(\tau^M\) and \(\rho^{aM}\) are trivial on \(B\) since all cycle lengths there divide \(M\).
Their restrictions to \(EB\) agree.
Consequently \(\rho^{aM}\tau^{-M}\) fixes \(EB\), so \(\rho^{aM}\) carries \(x^f\) to a member of its \(EB\)-orbit.
As \(EB\) is Galois over \(\mathbb Q\), this means that the entire orbit is preserved.
It has at most two members by (9), proving (10).

<a id="residue"></a>
## Excluding these entries from the separated list

At the fixed prime over two in the finite Galois field choose an automorphism inducing the squaring map on the residue field and extend it to \(\overline{\mathbb Q}\).
For completeness, the existence of the lift also in the ramified case can be seen as follows.
Take an algebraic integer \(\theta\) reducing to a multiplicative generator of this residue field and to zero at every other prime over two.
The generator exists by [cyclicity for a finite field](../audits/literature/Mil22/readme.md#finite-fields).
The distinct prime ideals are pairwise comaximal, so one can combine the prescriptions by forming for each desired component a product of elements that are one in that component and zero in a respective other component.
The minimal polynomial of \(\theta\) splits in the field and reduces to a polynomial over \(\mathbb F_2\) having \(\bar\theta^2\) as a root.
Some conjugate of \(\theta\) therefore reduces to this nonzero value.
The automorphism giving the conjugate preserves the prime by its nonvanishing there and induces squaring on the generator, hence on the residue field.
Here and in the orbit argument one may extend the given embedding to the algebraic closure directly.
Enumerate the algebraic numbers, which is possible by listing the integer polynomials and their finite sets of roots.
Adjoin each successive number to the current domain and map it to a root of its minimal polynomial with coefficients carried by the current embedding.
This extends the embedding by the description of a simple extension as a polynomial quotient.
The union is an embedding of \(\overline{\mathbb Q}\) into itself fixing \(\mathbb Q\).
It permutes every finite set of roots of a rational polynomial by injectivity, so it is surjective.

Apply (10) to such a lift, also for every conjugate of \(x\).
The latter follows by conjugating the automorphism in (10), with the same \(a,M,f\).
If \(z=\overline{\sigma x}\ne0\), then
\[
                   \operatorname{ord}(z)\mid f(2^{2aM}-1).
\]
If also \(z\) lies in the list (5), its order divides \(2^t-1\).
Thus
\[
 \operatorname{ord}(z)
       \le f\big(2^{\gcd(t,2aM)}-1\big)
       \le D_0d^2\,2^{t/p_0}.                                       \tag{11}
\]
The first bound uses \(\gcd(l,fn)\le f\gcd(l,n)\) and the Euclidean algorithm for the exponents of two.
The second holds since \(p_0\) divides \(t\), exceeds \(a\) eventually by (8), and exceeds \(u\) and two.
Thus \(p_0\) does not divide \(2aM\).

Use only the first \(L_0\) exponents in the list giving \(Z\).
If \(L_0\ge2\), each of the \(J_0\) products has order greater than \(N/2^{L_0}\ge d^{20}2^{t/p_0}\), contradicting (11) for such an \(x\).
Use the same avoiding automorphism as in the proof of (2).
It gives \(J_0\) distinct nontorsion classes, none supplied by \(\mathcal A_E\setminus\mathcal L\).
At most \(O_{D_0}(d H\ell^4)\) classes can come from \(\mathcal L\) by the orbit argument for (3), since \([K:E]\le D_0\).
Inversion preserves the classifications, giving (4), also trivial for \(L_0<2\).

<a id="limits"></a>
## Dependence on reduction and on the source of the roots

For example if \(t=2p_0\) for a prime \(p_0\) comparable to \(d\), and \(\log N\gg d\), then \(u\ll\ell^{36}\) gives the condition on \(p_0\) eventually and \(J_0\gg d^2\).
A bound on the absolute coefficient degree and \(H=o(1)\) would force at least a constant times \(d^2\) distinct classes outside \(\mathcal A_E\).
The coefficients need not be real.

Neither a reduction of sufficiently large order nor a large prime divisor of \(t\) has been forced for the shrinking records.
At small order (2) can be empty, and (4) makes no assertion without its additional prime.
The argument limits the use of particular supports in (1).
It gives no positive lower bound for the measures of arbitrary factors outside the stated fields and supplies no upper bound for the cost of the reduced lines.

## Assessment history

### Decision dyadic-support

| Field | Value |
| --- | --- |
| date | 2026-12-30T14:45 |
| status | proved |
| reason | I adopt (1)–(11) after R2898 and its addendum. I replaced the reference to extension of automorphisms by a direct proof since the inspected passage on finite splitting fields has narrower scope. I checked the order thresholds for all the ratios, the single avoiding automorphism, and the return of a powered inverse root to an orbit of size at most two. The last conclusion needs a bound on the absolute coefficient degree and a large prime divisor of the residue degree. The interpolation identity is an input to all the tests. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C994 v3](#statement) | A lower bound for the number of root classes up to torsion from reduction at two, with restrictions on supports formed by radicals and by solvable extensions. |
| argument | [Separated products](#separation) | Forced values in characteristic two for every conjugate. |
| argument | [Uniform conjugation](#torsion) | Different classes even with arbitrary cyclotomic coefficients. |
| argument | [Charges to the measure](#orbits) | Classes on rational powers of a single original root. |
| argument | [Block action](#field) | Return time for the powered roots in the solvable extension. |
| argument | [Residue degrees](#residue) | Frobenius at a ramified or unramified prime and the degree restriction. |
| argument | [Scope](#limits) | Dependence on the original reduction and on the coefficient field. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#mahler-measure) | Total logarithmic measure. |
| dependency | [Smy08](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization) | Absolute logarithmic height. |
| dependency | [C933 v35](Yin_C_G0933_v35.md#records) | Strict records. |
| dependency | [C995 v1](Yin_C_G0995_v1.md#statement) | Relative cost, the classification of mixed radicals and the exception over the block field. |
| dependency | [C995 v1](Yin_C_G0995_v1.md#actions) | Number and action of the blocks. |
| dependency | [Mil22](../audits/literature/Mil22/readme.md#finite-splitting-field) | Finite splitting fields and rational orbits. |
| dependency | [Mil22](../audits/literature/Mil22/readme.md#finite-fields) | Generators and powers in finite fields. |
| dependency | [Mil22](../audits/literature/Mil22/Yin_U001.md#cyclotomic-degree) | Conjugates of a primitive root of unity. |
| dependency | [C995 v1](Yin_C_G0995_v1.md#cost) | Height sum of the inverse roots. |
| dependency | [C995 v1](Yin_C_G0995_v1.md#heights) | Relative height bound for each orbit. |
| dependency | [AD07](../audits/literature/AD07/Yin_U001.md#rational-base) | Scope of the fixed quadratic base argument. |
| support | [R2840](../audits/reviews/Yin_R_G2840_v1.md#finding) | Scope of the relative height and solvable extension results. |
| review | [R2898](../audits/reviews/Yin_R_G2898_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |

## Current assessment

[Selected decision](#decision-dyadic-support)
