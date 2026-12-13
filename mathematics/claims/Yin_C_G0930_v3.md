---
author: Yin
---

# Divisibility on root neighborhoods and the depths of Frobenius matches

<a id="statement"></a>
## A bound for a single selected polynomial

This proof draft was developed by a research delegate for Yin on 2026-12-13 UTC for the [unrestricted Lehmer problem](../tasks/Yin_T_G0002_v1.md#contract).
Here a determinant can be selected before passing to the local comparisons.
The bound concerns divisibility that persists throughout specified neighborhoods of the input.
It is independent of the common-minor estimate in [C930 v1](Yin_C_G0930_v1.md#statement).

<a id="jets"></a>
**Definition (local Taylor coefficients and depth).**
Let \(P\) be the monic minimum of a reciprocal nontorsion algebraic unit of degree \(d=2g\) and [total logarithmic measure](../tasks/Yin_T_G0002_v1.md#contract) \(\mu\).
Write its roots as \(x_i,x_i^{-1}\), \(1\le i\le g\), in the splitting field \(L\).
Assume a partition of the \(g\) labels into \(u\) blocks of size \(b\) permuted by \(G=\operatorname{Gal}(L/\mathbb Q)\), with \(A=\prod_B A_b\) acting by pure permutations of the selected \(x_i\) in \(G\).
These assumptions hold eventually with \(u\ll(\log(3d))^{212}\) on shrinking [strict records](Yin_C_G0901_v163.md#rows), by [C345 v270](Yin_C_G0345_v270.md#statement) and [C345 v274](Yin_C_G0345_v274.md#cycles).
In the oriented case take the canonical halves.
In the inversion case the fourth power of a lift of a supported three-cycle fixes the other roots and has even signs on the triple, removable by double flips.

Fix a rational prime \(p\).
Use the [normalized places](../audits/literature/Xia24/Yin_U001.md#almost) \(w_v=[L_v:\mathbb Q_p]/[L:\mathbb Q]\), \(\nu_v(p)=1\) for \(v\mid p\), with \(\nu_v(0)=+\infty\).
Let \(0\ne F\in\mathbb Z[X_1^{\pm1},\ldots,X_g^{\pm1}]\), with largest exponent minus smallest exponent at most \(D\) in each variable over its collected support.
Write \(c_p(F)\) for the minimum coefficient valuation.
Shift by a monomial so that every exponent lies in \([0,D]\) and use the shifted polynomial in
\[
 J_{v,\mathbf t}(F,x)=
    \min_{\alpha}\left(\nu_v([Z^\alpha]F(x+Z))
                 +\sum_B t_B\sum_{i\in B}\alpha_i\right),             \tag{1}
\]
where \(t_B>0\) is the precision on block \(B\).
Use \(J_{v,t}\) when all \(t_B=t\).
No factorial division in a residue field is involved.

For a tuple \(y\) of roots with one representative from each pair, in any block order, put
\[
 s_B(y,t)=\max_{i\in B}\sum_{j\in B}\min(t,\nu_v(y_i-y_j)),\qquad
 D_B(y)=\sum_{i\ne j\in B}\nu_v(y_i-y_j),\qquad
 D_p=v_p(\operatorname{disc}P).
\]
The term \(j=i\) contributes \(t\), and \(\sum_B D_B(y)\le D_p\).

**Claim.**
For every \(t>0\),
\[
 \boxed{\quad
 \sum_{v\mid p}w_v J_{v,t}(F,x)
       \le c_p(F)+2D\big(ut+\sqrt{utD_p}\big).
 \quad}                                                               \tag{2}
\]
When \(P\bmod p\) is squarefree the square root vanishes.
The [blockwise form](#average) below allows unequal depths.
The right side bounds the normalized average of the minima in (1).
At a given place that minimum can be strictly smaller than \(\nu_v(F(x))\) at the exact tuple.
The result for actual matching depths is stated [separately](#depth).

<a id="balls"></a>
## Root balls and the elementary symmetric map

Work first at a fixed place and with rational depths, extending the normalized valuation to an algebraic closure of the local field.
After scaling each increment by an element of valuation \(t_B\), (1) is the minimum coefficient valuation.
This valuation is additive on products, since one can normalize each factor to have nonzero reduction and multiply in a polynomial domain.
Some evaluation on the product of closed balls \(\nu_v(Z_i)\ge t_B\) over a finite extension attains this minimum valuation.
Indeed the residue field of the algebraic closure is infinite, so the normalized reduction is nonzero at some tuple, which can be lifted in a finite extension.
These facts prove independence of the monomial shift because all coordinates stay units.
They also specify the field extensions required when deducing a bound on (1) from a uniform congruence.
Rational depths suffice for the proofs, with arbitrary positive real depths following by continuity of the finite minima.

In one block write \(f(X)=\prod_i(X-y_i)\), with elementary coefficient vector \(e(y)\) in unsigned coordinates.
Use \(s=s_B(y,t)\).
Every monic polynomial obtained by changing its nonleading coefficients by elements of valuation strictly greater than \(s\) has its roots orderable so that the new \(i\)-th root is in the ball about \(y_i\) of depth \(t\).
To prove this choose \(\eta\) of valuation \(t\).
The minimum coefficient valuation of \(f(y_i+\eta Z)\) equals
\[
                     \sum_j\min(t,\nu_v(y_i-y_j))\le s.
\]
After scaling to valuation zero the reduction has degree exactly the number of roots in this ball.
This follows by factoring, since each factor for a root in the ball has linear reduction after scaling, and each other factor has nonzero constant reduction.
The coefficient perturbations leave the normalized reduction unchanged.
Factor the perturbed polynomial in the algebraic closure to count its roots in the same way.
Equal balls may be grouped, and distinct balls at this depth are disjoint, proving the ordering assertion even in the presence of multiple residue roots.

<a id="symmetric"></a>
## Symmetrization of one block

Let \(f_0\) be a nonzero polynomial in one block with individual degrees at most \(D\), allowing coefficients in a finite extension of the local field.
Denote its minimum coefficient valuation by \(c\).
Form
\[
     H(X)=\prod_{\pi\in S_b} f_0(\pi X)=Q(e_1(X),\ldots,e_b(X)).
\]
Here \(\deg Q\le b!D\) in ordinary total degree and \(Q\) has minimum coefficient valuation \(b!c\).
For the degree assertion, the lexicographically leading exponent tuple of a symmetric polynomial is weakly decreasing, say \(a_1\ge\cdots\ge a_b\).
Subtract its leading coefficient times \(\prod_j e_j^{a_j-a_{j+1}}\), with \(a_{b+1}=0\).
The leading coefficient of that product is one, its degree in the \(e_j\) is \(a_1\), and no individual \(X\)-degree exceeds \(a_1\).
Repeat within the finite box.
This also preserves the lower bound on coefficient valuations, with equality since expansion cannot lower it and the product has minimum valuation \(b!c\).
Integral translation by \(e(y)\) preserves the minimum valuation by the inverse translation.

Take any rational \(s'>s_B(y,t)\).
By the root-ball calculation the depth-\(s'\) coefficient ball is contained in the image of the depth-\(t\) root balls.
The minimum valuation on the latter is therefore at most \(b!c+b!D s'\), by translating \(Q\) and using its degree.
By multiplicativity it is the sum of the \(J_{v,t}(f_0,\pi y)\).
Letting \(s'\) decrease gives
\[
  \mathbb E_{\pi\in S_b}J_{v,t}(f_0,\pi y)\le c+D s_B(y,t).
\]
Every summand is at least \(c\).
Averaging over the even half thus costs at most \(2D s_B(y,t)\) above \(c\), also valid in the trivial one-letter case.

<a id="average"></a>
## Several blocks and the normalized sum over places

At one fixed place the estimate is
\[
 \mathbb E_{\pi\in A}J_{v,\mathbf t}(F,\pi y)
       \le c_p(F)+2D\sum_B s_B(y,t_B).                                 \tag{3}
\]
Here \(A\) permutes the positions within the specified blocks and the depths are fixed during this average.
For the induction, expand in increments at the fixed centers in all blocks except the first.
Choose a coefficient polynomial in the first block minimizing its coefficient valuation plus the weight of the increment multi-index.
Keeping that term bounds the full minimum from above after averaging the first block.
The one-block estimate adds at most \(2D s_1\) to the chosen minimum.
That minimum equals the minimum of the remaining-block Taylor valuations of the coefficient polynomials in the expansion in ordinary first-block monomials, by interchanging two finite minima.
Bound it above by taking a fixed one of these polynomials with original minimum coefficient valuation \(c_p(F)\).
Induction gives (3) without multiplying the loss by the number of parity patterns.

For the maximizing \(i\) of a block write \(a_j=\min(t_B,\nu_v(y_i-y_j))\).
For \(j\ne k\), \(a_j a_k\le t_B\min(a_j,a_k)\le t_B\nu_v(y_j-y_k)\), and \(a_j^2\le t_Ba_j\).
Hence
\[
 s_B^2\le t_Bs_B+t_B D_B(y),\qquad
 \sum_B s_B\le T+\sqrt{T D_p},\qquad T=\sum_B t_B.                       \tag{4}
\]
Fix a place \(v_0\mid p\).
The left side of (2) is the uniform \(G\)-average of \(J_{v_0,t}(F,\tau x)\), since all coefficients are rational and conjugate places have equal local degrees.
Partition \(G\) into left cosets \(\tau A\), first varying the factor on the right.
The tuple \(\tau\pi x\) is obtained from \(\tau x\) by the same permutation of positions \(\pi\).
Apply (3)–(4) on each such coset with \(T=ut\), proving (2).
More generally, for this \(G\)-average the depths may depend on the coset \(\tau A\) provided each position block has one common depth throughout that coset.
In that case average the bound in (4) with those choices.
This last assertion concerns the specified \(G\)-average and does not identify arbitrary unrelated choices at conjugate places.

<a id="minors"></a>
## Application to selected determinants

Take a fixed \(K\ge2\) and an \(r\)-rowed minor of the monomial evaluations with exponents \(0,\ldots,K-1\) per slot.
Suppose each row uses each of the \(g\) labels once with either orientation and powers \(1\) or \(p\), allowing all choices to vary between rows.
Replace every representative by its own indeterminate and collect the determinant as \(F\).
If \(F(x)\ne0\) then \(F\ne0\), and every determinant term has exponents between \(-rp(K-1)\) and \(rp(K-1)\) in each label.
Thus \(D=2rp(K-1)\) suffices.
The ordinary Vandermonde row bound gives
\[
             D_p\log p\le d\log d+2(d-1)\mu .
\]
For each fixed prime \(p\) and fixed \(t>0\), (2) implies along shrinking strict records
\[
 \frac{\log p}{r}\left(\sum_{v\mid p}w_vJ_{v,t}(F,x)-c_p(F)\right)
                   \ll_{p,K,t} u+\sqrt{ud\log d}=o(d).                 \tag{5}
\]
This holds for any selected rows and columns over the same original labels.
The coefficient content precedes evaluation and is charged separately.
A local lower bound valid throughout the balls over all finite extensions is bounded by the left side of (2) after averaging.
A lower bound only at the given tuple need not satisfy this conclusion.

<a id="matching"></a>
## What Frobenius supplies

At \(v\mid p\) take any lift \(\sigma\) of residue Frobenius in the decomposition group, as permitted by [The26b, Stacks Project, Tags 09EC and 09ED](../audits/literature/The26b/Yin_U001.md#the26b-u001).
For \(\sigma x_i=x_{\pi(i)}^{\epsilon_i}\), \(\epsilon_i\in\{1,-1\}\), one has
\[
       x_i^p\equiv x_{\pi(i)}^{\epsilon_i}\pmod{\mathfrak p_v}.
\]
This ensures depth at least \(1/e_v\) with \(\nu_v(p)=1\).
In particular these congruences persist under arbitrary unit perturbations of the representatives at depth one, keeping inverse coordinates paired.
A formal divisibility deduction using only these inequalities, still valid for those perturbations over all finite extensions, is subject to (5).
Additional identities imposed by the exact characteristic-zero values need separate treatment.

One lift acts on the entire list.
In a reduction with distinct root residues, replacing just the coordinates in a set \(S\) by \(p\)-th powers keeps the list of inverse-pair labels bijective exactly when \(\pi(S)=S\).
Even then a prescribed sign pattern or a permutation in a particular subgroup needs its own justification.
In squarefree reduction the matching is unique on roots, and [C904 v244, local valuation calculation](Yin_C_G0904_v244.md#local) identifies each depth with that of the corresponding Teichmüller approximation.
At bad reduction we work with a specified lift and count the original labels.

<a id="depth"></a>
## Actual depths along one lift

**Definition (individual and block depths).**
For one lift at one place put \(t_i=\nu_v(x_i^p-\sigma x_i)\), \(T_B=\max_{i\in B} t_i\).
The depths are finite because the absolute heights on the two sides are \(p\mu/d\) and \(\mu/d\).
Inversion preserves each depth since both arguments are units.
The lift preserves the valuation, so \(t_i\) is constant on each cycle of its action on labels and \(T_B\) is constant on each cycle of blocks.

**Claim.**
At fixed \(p\), uniformly in the place and lift on shrinking strict records,
\[
           \sum_i t_i=o(d\log d),\qquad \max_i t_i=o(d).                \tag{6}
\]
If the longest cycle on blocks has length \(L_p\), then for large \(d\)
\[
 \sum_B T_B\le u d^{3/4}
          +\frac{8L_p\log p}{\log d}\sum_i t_i .                       \tag{7}
\]
In particular bounded \(L_p\) implies \(\sum_B T_B=o(d)\).

To prove the first bound of (6), use the union of the conjugate lists of the powers \(p^j\), \(0\le j<k\), for \(k\ge2\).
Every list has degree \(d\) by [C904 v82](Yin_C_G0904_v82.md#records), and different lists are disjoint by height.
The union is the zero set of a separable monic integer polynomial of degree \(kd\) and measure logarithm \(\mu\sum_{j<k}p^j\).
For \(a<b'<k\), match \(x_i^{p^{b'}}\) with \((\sigma^{b'-a}x_i)^{p^a}\).
The valuation of the difference is at least \(t_i\).
Indeed consecutive terms \((\sigma^j x_i)^{p^{b'-j}}\), \(0\le j\le b'-a\), differ by applying the same positive integral power to the two sides of the \(j\)-th conjugate of the original congruence.
The difference of equal positive powers of two integral elements is divisible by their difference, and \(\sigma\) preserves the valuation.
The inverse roots supply the same depths.
These are different pairs of nodes for every layer pair, and the discriminant counts both orders.
Consequently
\[
 4\binom{k}{2}\sum_i t_i\log p
   \le kd\log(kd)+2(kd-1)\mu\sum_{j<k}p^j .                            \tag{8}
\]
Take \(k=\lfloor\log_p(1/\mu)\rfloor\) eventually.
Then \(k\to\infty\), \(\mu p^k\le1\) and \(\log(kd)/k=o(\log d)\), proving the assertion.

If a label cycle has length \(f\), then \(\sigma^f x_i=x_i^\epsilon\) for some sign \(\epsilon\), whence
\[
                    \nu_v(x_i^{p^f-\epsilon}-1)\ge t_i.
\]
When \(f\le(\log d)/(8\log p)\) we have \(n=p^f-\epsilon\le d^{1/4}\) for large \(d\).
The monic integer polynomial \(P_{[n]}(X)=\prod_{P(y)=0}(X-y^n)\) is separable, has degree \(d\) and total logarithmic measure \(n\mu\).
Its value at one is a nonzero integer, and \(t_i\log p\le\log|P_{[n]}(1)|\) because all other factors have nonnegative valuation.
Using [C345 v73, confluent determinant](Yin_C_G0345_v73.md#determinant) with multiplicity \(\lceil d^{5/8}\rceil\) bounds this logarithm by \(O(d^{5/8}\log d)=o(d^{3/4})\).
Thus every label of depth greater than \(d^{3/4}\) belongs to a cycle longer than \((\log d)/(8\log p)\).
Dividing the first bound of (6) by this length proves the maximum bound.
For each block cycle of such high maximum choose one maximizing label and its entire label cycle.
The chosen label cycle has the same depth at every position, visits every block of that cycle and is disjoint from the choices for other block cycles.
The remaining blocks contribute at most \(u d^{3/4}\).
This gives (7).

<a id="controls"></a>
## Precision and cyclotomic controls

Under the extra conditions of squarefree reduction and bounded \(L_p\), (3)–(4) at the actual block maxima of (7) still give \(o(d)\) excess per rank for the selected determinants above.
Indeed fix a lift at \(v_0\), transport the matching to the tuple \(\tau x\), and take its block maxima.
They are constant as choices of radii on each \(\tau A\) because the right action only permutes positions inside the blocks.
The block maxima preserve every individual congruence through its actual depth under the independent perturbations, since matched blocks have equal maxima.
Squarefree reduction gives \(D_p=0\).
The conclusion controls divisibility throughout these smaller balls and leaves the valuation at the exact tuple open.
For general block cycles (7) can lose the factor \(L_p\).
For ramified or other nonsquarefree reductions (4) also charges clustering.

For \(P=\Phi_q\) at an odd prime \(q\ne p\), powering permutes the primitive roots already in characteristic zero.
The full permutation evaluation gains no rank from adjoining that layer.
For \(q=5,p=2\), changing only the first entry of \((\zeta,\zeta^2,\zeta^3,\zeta^4)\) to its square duplicates the second entry.
The disjointness and finite-depth arguments of (6) use nontorsion and fail on these controls.
No assertion of alternating Galois actions on cyclotomic lists is required.

The outstanding comparison for this approach is to control the sum of the block maxima when the block cycles grow, with the actual cluster costs if reductions collide, or to exploit arithmetic cancellation specific to the exact tuple.
Neither (5) nor (6) establishes a positive Mahler gap.

## Assessment history

### Decision root-balls-and-depths

| Field | Value |
| --- | --- |
| date | 2026-12-13T08:29 |
| status | proved |
| reason | The local Taylor estimate bounds divisibility that persists under all the stated perturbations. The discriminant of the union and the short cycle comparison also bound the actual matching depths at a fixed prime. The sum of block maxima is sublinear here under the stated cycle restriction. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Divisibility and depths](#statement) | (1)–(8), prime, averages, exact hypotheses and interpretation for perturbations. |
| argument | [Taylor convention](#jets) | Normalization, representative choices and local content. |
| argument | [Root balls](#balls) | Lifting coefficient perturbations with fixed multiplicities. |
| argument | [One block](#symmetric) | Symmetric functions, degree, content and alternating action. |
| argument | [Averaging](#average) | Successive selection of coefficients, clusters, conjugations and unequal depths. |
| argument | [Minor application](#minors) | Width and exponents at fixed precision. |
| argument | [Frobenius](#matching) | Actual simultaneous action, stability under perturbation and residue distinction. |
| argument | [Actual depths](#depth) | All lifts, union of powered lists, individual bound and cycle restriction. |
| argument | [Controls](#controls) | Squarefree assumptions, cyclotomic comparison and limitations. |
| dependency | [Strict records](Yin_C_G0901_v163.md#rows) | Reciprocal reduction. |
| dependency | [Blocks](Yin_C_G0345_v270.md#statement) | Number and independent actions. |
| dependency | [Lifts](Yin_C_G0345_v274.md#cycles) | Orientations and supported permutations. |
| dependency | [Residue lift](../audits/literature/The26b/Yin_U001.md#the26b-u001) | Frobenius lifts at finite primes. |
| dependency | [Squarefree case](Yin_C_G0904_v244.md#local) | Identification of individual depths only at that reduction. |
| dependency | [Powered lists](Yin_C_G0904_v82.md#records) | Degree preservation for all positive powers. |
| dependency | [Confluent estimate](Yin_C_G0345_v73.md#determinant) | Bound at one and short multiplicative orders. |
| support | [Classical attributions in R1698](../audits/reviews/Yin_R_G1698_v1.md#finding) | Symmetric functions, discriminants and normalized values. |
| review | [R1698](../audits/reviews/Yin_R_G1698_v1.md#finding) | Independent whole proof and exact-tuple limitations. |

## Current assessment

[Selected decision](#decision-root-balls-and-depths)
