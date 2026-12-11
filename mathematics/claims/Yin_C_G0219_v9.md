---
author: Yin
---

# Cyclotomic ramification in the discriminant of a power

<a id="bound"></a>
## An unrestricted discriminant bound

Let \(\alpha\) be a nonzero nontorsion algebraic integer of degree \(d\), with monic minimum \(P\), logarithmic Mahler measure \(\mu=\log M(\alpha)\) and \(D=d/|\operatorname{disc}P|^{1/d}\).
Put \(L=\max(2,\log D)\) and \(\rho=2\log 2/3\).
There is an absolute, effectively computable \(c>0\) such that
\[
                 \mu\ge c\exp(-\sqrt{\rho L}).
                                                                            \tag{1}
\]
In particular every sequence with \(\mu\to0\) satisfies
\[
               \liminf\frac{\log D}{\log^2(1/\mu)}
                               \ge \frac{3}{2\log2}.                         \tag{2}
\]
An arithmetic factor from the omitted roots in each partial prime fibre improves the coefficient \(\sqrt{2\log2}\) in the [shifted-prime estimate](Yin_C_G0219_v8.md#bound) by a factor of \(\sqrt3\).
The proof uses primes in an ordinary interval and gives effectivity without computing a numerical value for \(c\).

<a id="local"></a>
## The omitted roots at a partial prime fibre

For a nonzero algebraic unit \(y\) of degree \(n\) and a prime \(p\), write \(h=[\mathbb Q(y):\mathbb Q(y^p)]\).
Suppose \(1<h<p\).
The [partial-fibre twist](Yin_C_G0219_v7.md#torsion) gives \(F=\mathbb Q(y^p)=\mathbb Q(\gamma)\) for a root \(\gamma\in F\) with \(\gamma^p=y^p\), and \(K=\mathbb Q(y)=F(\zeta_p)\).
Indeed \(\gamma\) is the fixed root in the affine action over \(F\), and its \(p\)-th power already generates \(F\).
Fix a primitive \(\zeta_p\) and put \(E=F\cap\mathbb Q(\zeta_p)\).
The subgroup of \(\mathbb F_p^\times\) corresponding to \(\operatorname{Gal}(K/F)\) has order \(h\), so \(j=[E:\mathbb Q]=(p-1)/h\).
The roots of the minimum of \(y\) over a fixed value \(g^p\), with \(g\) a conjugate of \(\gamma\), are \(g\zeta_p^a\) with \(a\) in one coset of that subgroup.
In fact \(y/\gamma\) is a nonidentity \(p\)-th root of unity and the embedding on \(E\) specifies the allowable extensions to \(\mathbb Q(\zeta_p)\), a coset of the subgroup.
Different embeddings of \(E\) give disjoint cosets.
Distinct conjugates of \(\gamma\) have distinct \(p\)-th powers since \(\mathbb Q(\gamma)=\mathbb Q(\gamma^p)\).

Use any \(p\)-adic valuation \(v\) on a common normal closure, normalized by \(v(p)=1\).
The polynomial \(((1+X)^p-1)/X\) is Eisenstein at \(p\).
Thus \(p\) is totally ramified in \(\mathbb Q(\zeta_p)\) and in its subfield \(E\), with residue field \(\mathbb F_p\).
Distinct \(p\)-th roots of unity have differences of valuation \(\delta=1/(p-1)\).
The values of nonzero elements of \(E\) lie in \(j^{-1}\mathbb Z\).
Fix a root \(g\zeta_p^a\) of the original minimum.
The conjugates of \(\gamma\) split into \(j\) groups according to the embedding of \(E\).
The monic polynomials on these groups are the conjugate factors in \(\mathcal O_E[X]\) of the rational minimum of \(\gamma\), since \(E\subseteq\mathbb Q(\gamma)\) and \(E/\mathbb Q\) is Galois.
All these factors have identical reductions at the unique prime of \(E\) over \(p\), because the Galois group of \(E\) acts trivially on its residue field.
For every group \(G'\) belonging to another embedding of \(E\), evaluating its group polynomial at \(g\) therefore gives
\[
                   \sum_{g'\in G'}v(g-g')\ \ge\ 1/j.                        \tag{3}
\]
Indeed one can subtract the factor vanishing at \(g\) before evaluating, and every coefficient of the difference has valuation at least \(1/j\), while \(g\) is integral.

For every \(g'\in G'\), exactly \(p-h\) of the \(p\)-th roots of \((g')^p\) are absent from the original orbit.
The omitted root \(g'\zeta_p^a\) with the same label as the fixed root contributes exactly \(v(g-g')\) to the valuation of the product of their differences.
Every other omitted root \(g'\zeta_p^b\) contributes at least \(\min(v(g-g'),\delta)\), by writing the difference as \((g-g')\zeta_p^a+g'(\zeta_p^a-\zeta_p^b)\).
Nonnegativity and (3) give \(\sum_{g'\in G'}\min(v(g-g'),\delta)\ge\delta\), since \(1/j\ge\delta\).
Consequently the total contribution from this one other embedding is at least
\[
                  \frac1j+(p-h-1)\delta=1.                                 \tag{4}
\]
Summing over the \(j-1\) other groups and all \(n\) original roots gives at least \(n(j-1)\).

<a id="joint"></a>
## Simultaneous divisibility at distinct primes

For a positive squarefree integer \(m\), write \(I_m\) for the following [complementary product](Yin_C_G0219_v2.md#fibres).
For each original root \(u\) of the minimum of \(y\) and each root \(b'\ne u^m\) of the minimum of \(y^m\), take the product of \(u-u'\) over the \(m\)-th roots \(u'\) of \(b'\) absent from the original orbit, and multiply over \(u,b'\).
This is a nonzero rational integer by integrality and Galois invariance.
If \(p\mid m\) and \(1<h_p=[\mathbb Q(y):\mathbb Q(y^p)]<p\), then
\[
                  v_p(I_m)\ \ge\ n(j_p-1),\qquad j_p=(p-1)/h_p.             \tag{5}
\]
In fact every factor with positive \(p\)-adic valuation counted in (4) also occurs in \(I_m\).
Suppose \(u=g\zeta_p^a\) and \(u'=g'\zeta_p^b\) give such a factor.
Their distinct \(p\)-th powers satisfy \(v(u^p-(u')^p)>0\).
If their \(m\)-th powers were equal, the ratio of the \(p\)-th powers would be a nonidentity root of unity of order dividing \(m/p\).
Its difference from one is a \(p\)-adic unit since roots of unity of order prime to \(p\) reduce injectively, by separability of \(X^{m/p}-1\) modulo \(p\).
As \(u,u'\) are units this contradicts the positive valuation.
Thus \((u')^m\ne u^m\), and \((u')^m\) is a conjugate of \(y^m\) since \((u')^p\) is a conjugate of \(y^p\).
For fixed \(u,p\) all the omitted roots used here are distinct.
This proves (5), including \(m=p\).
It yields the integer divisibility \(\prod_{p\mid m,\ 1<h_p<p}p^{n(j_p-1)}\mid I_m\).

Write \(D_y=\deg(y)/|\operatorname{disc}(\min y)|^{1/\deg(y)}\), \(\mu_y=\log M(y)\), and define
\[
 \gamma_p=\frac{h_p-1}{p-1},\quad a_p=\log(p/h_p),\quad
 b_p=\log h_p-\gamma_p\log p+
 \begin{cases}(j_p-1)\log p,&1<h_p<p,\\0,&h_p=1\ \text{or}\ h_p=p.\end{cases}
\]
Then
\[
    \log D_{y^m}\le\log D_y-\sum_{p\mid m}b_p,\qquad
    \mu_{y^m}\le\mu_y\exp\!\left(\sum_{p\mid m}a_p\right),\qquad
    \log D_{y^m}\ge-2\mu_{y^m}.                                            \tag{6}
\]
Indeed the [squarefree-fibre product](Yin_C_G0219_v6.md#joint) gives \(H=[\mathbb Q(y):\mathbb Q(y^m)]\ge\prod h_p\) and the exact absolute within-fibre discriminant contribution \(\prod p^{n\gamma_p}\).
The between-fibre product is \(|\operatorname{disc}(\min y^m)|^H/|I_m|\) by the complementary-product identity.
Taking normalized logarithms gives \(\log D_{y^m}=\log D_y+\sum\gamma_p\log p-\log H-n^{-1}\log|I_m|\).
Now use (5).
The measure bound follows from \(\mu_{y^m}=m\mu_y/H\), and the last inequality is the power-basis Hadamard estimate in the same squarefree-fibre argument.

<a id="selection"></a>
## Selecting the squarefree power

There are effective absolute constants \(Q>1,\ c_1>0\) for which \((Y,QY]\) contains at least \(c_1Y/\log Y\) primes for all sufficiently large \(Y\), with effective threshold.
For completeness, the binomial coefficient \(\binom{2N}{N}\ge4^N/(2N+1)\) has each prime-power contribution at most \(2N\), since each floor difference in its valuation is zero or one.
This gives an effective lower bound \(\pi(v)\gg v/\log v\) on taking \(N=\lfloor v/2\rfloor\).
The product of primes in \((N,2N]\) divides the same binomial coefficient, which is at most \(4^N\).
Summing this upper bound on the logarithmic prime product over dyadic intervals with endpoints powers of two gives \(\sum_{p\le v}\log p\ll v\).
The primes up to \(\sqrt v\) contribute at most \(\sqrt v\) to the count, and all larger primes have logarithm at least \(\tfrac12\log v\), giving an effective upper bound \(\pi(v)\ll v/\log v\).
Choosing \(Q\) sufficiently large in terms of these effective constants proves the assertion.

For a unit \(\alpha\) and large \(L\), put \(x=\sqrt{\rho L}\) and \(Y=e^x\).
As in the [prime clearing argument](Yin_C_G0219_v8.md#clearing), successively take an actual \(p\)-th power whenever \(Y<p\le QY\) and the current \(h_p\) is \(p\) or \(p-1\).
The degree decreases at every step.
A full fibre preserves \(\mu\), and a step with \(h_p=p-1\) multiplies it by \(p/(p-1)\) and removes \(\zeta_p\) permanently from the field by the partial-prime twist.
Actual powers of units do not increase \(D\).
Therefore the final unit \(y\) satisfies \(\mu_y\le e^{O(1/x)}\mu\), \(\log D_y\le L\), and \(h_p\notin\{p,p-1\}\) throughout the interval.
Here the cost follows from \(\sum_{Y<p\le QY}\log(p/(p-1))\ll_Q1/x\).

At each remaining partial prime let \(j=j_p\ge2\) and \(q_j=j-1/j\).
Straight substitution gives
\[
 \begin{split}
      b_p&=q_j\log p-\log j+\log(1-1/p)+\log p/(p-1)
                     \ \ge\ q_j x-\log j,\\
      a_p&=\log j-\log(1-1/p)\ \le\ (1+4/Y)\log j .
 \end{split}                                                               \tag{7}
\]
Here \(\log(1-1/p)\ge-1/(p-1)\).
The ratio \(\log j/q_j\) decreases for \(j\ge2\), since on writing \(s=\log j>0\) it equals \(s/(2\sinh s)\), whose derivative is negative.
Its largest value is \(\rho\).
For \(x>\rho\), set \(r_x=\rho(1+4/Y)/(x-\rho)\).
Thus \(b_p\ge q_j(x-\rho)\) and \(a_p\le r_x b_p\) for every such prime.

If the sum of all these \(b_p\) reaches \(L+1\), choose the primes in decreasing order of \(j_p\), stopping at the first crossing.
The selected primes satisfy
\[
                         \sum a_p\le x+O(1).                                 \tag{8}
\]
To see this, if the first prime crosses, its cost is at most \(\log(QY)=x+O(1)\).
Otherwise the terms strictly before the crossing have total \(b_p<L+1\).
Choose a fixed integer \(J\) so large that \(\rho q_j\ge4\log j\) for every \(j\ge J\).
When the first index \(j_1\ge J\), the surplus \(r_x b_{p_1}-a_{p_1}\) is at least \((1+4/Y)(\rho q_{j_1}-\log j_1)\) and hence covers the entire cost of the crossing prime by the chosen ordering.
When \(j_1<J\), every individual cost is bounded by an absolute constant.
The total cost in both cases is at most \(r_x(L+1)+O(1)=x+O(1)\), since \(x^2=\rho L\).
For the product \(m\) of these primes, (6) gives \(-2\mu_{y^m}\le\log D_{y^m}\le-1\) and \(\mu_{y^m}\le e^{x+O(1)}\mu_y\).
This proves (1) in the crossing case.

<a id="determinant"></a>
## The full-degree primes in the remaining case

If the partial primes have total \(b_p<L+1\), then at most \(O(L/x)=O(x)\) of them occur by (7).
All other primes in the interval have full degree at \(y^p\).
Put \(k=\lceil2L/x\rceil\) and choose \(k^2\) distinct full-degree primes there, possible for large \(L\) by the prime count above.
The [finite discriminant determinant](../audits/literature/Mat96/Yin_U001.md#mat96-finite-multiprime-formula), with \(f\) the sum of their logarithms and \(g\) their sum, gives
\[
    2(k+k^2)(k+g)\mu_y\ \ge\
       2kf-2k^2\log((k+k^2)D_y)
       \ \ge\ (2+o(1))k^2 L .
\]
Indeed \(f\ge k^2x\), \(kx=2L+O(x)\) and \(\log(k+k^2)=O(\log L)\).
Also \(g\le QY k^2\) and \(L/k^2\to\rho/4\), so \(\mu_y\gg1/Y\) and (1) follows.
The [explicit gap at bounded parameter](Yin_C_G0219_v2.md#gap) covers all smaller \(L\), and every nonunit has \(\mu\ge\log2\).
All interval counts, inequalities and choices of thresholds in this proof use effective elementary estimates.
Taking logarithms in (1) gives (2).

<a id="sharp"></a>
## Exact local valuation for fibres of half the available phases

For every prime \(p\equiv3\bmod4\) with \(p\ge7\), put \(s=\sqrt{-p}\), choose \(\gamma\) with \(\gamma+\gamma^{-1}=s\), and take \(y=\gamma\zeta_p\).
Then \(y\) is a nontorsion algebraic unit.
Indeed \(\gamma\) solves the monic unit polynomial \(X^2-sX+1\) over the algebraic integers and cannot lie on the unit circle since \(s\) is nonreal.
The field \(F=\mathbb Q(\gamma)=\mathbb Q(\sqrt{-p},\sqrt{-(p+4)})\) is biquadratic, as the two negative radicands have distinct square classes by the valuation at \(p\).
The four conjugates \(\gamma,-\gamma,\gamma^{-1},-\gamma^{-1}\) still have distinct \(p\)-th powers since \(p\) is odd and \(\gamma\) is nontorsion.
Thus \(\mathbb Q(y^p)=F\).
The unique quadratic subfield of \(\mathbb Q(\zeta_p)\) is \(\mathbb Q(\sqrt{-p})\) for these primes.
Indeed the sum \(G=\sum_{a=1}^{p-1}\chi(a)\zeta_p^a\), for the quadratic character \(\chi\), transforms by \(\chi\), satisfies \(\overline G=-G\), and has \(G\overline G=p\) by writing \(a=tb\) in the double sum and summing \(\sum_{b\ne0}\zeta_p^{(t-1)b}\).
The relative degrees over this quadratic field are \(2\) in \(F\) and \((p-1)/2\) in \(\mathbb Q(\zeta_p)\), which are coprime.
Hence the intersection is exactly this quadratic field and \(h_p=(p-1)/2,\ j_p=2\), since \(F(y)=F(\zeta_p)\).

For a fixed conjugate \(g\) of \(\gamma\), only \(g'=-g^{-1}\) among the other conjugates is congruent to \(g\) at \(p\).
Indeed \(g^2\equiv-1\bmod\mathfrak p\), and \(g-g'=\pm s\) in the indicated pair has valuation \(1/2\).
This \(g'\) belongs to the other quadratic embedding because \(g'+(g')^{-1}=-(g+g^{-1})\).
For a fixed original root \(g\zeta_p^a\), the omitted root over \((g')^p\) with label \(a\) contributes \(1/2\).
Every other omitted label over this same value contributes exactly \(1/(p-1)<1/2\) by the ultrametric inequality with unequal valuations, and all factors over the remaining different \(p\)-th powers have valuation zero.
The sum at this original root is \(1/2+(p-h_p-1)/(p-1)=1\).
It follows that \(v_p(I_p)=\deg y\), giving equality in (5) for this entire family.
This establishes sharpness of the half-fibre divisibility at \(p\).
The size of other prime factors of \(I_p\) can also affect the global bound.

## Assessment history

### Decision ramified-complementary-products

| Field | Value |
| --- | --- |
| date | 2026-12-11T13:07 |
| status | proved |
| reason | Cyclotomic ramification forces a separate prime-power divisor of the joint complementary product at every partial fibre, giving an effective unrestricted discriminant bound and a family attaining the local valuation. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Unrestricted bound](#bound) | Effective absolute constant, comparison of exponents, and the liminf for shrinking logarithmic Mahler measure. |
| argument | [Partial prime fibre](#local) | Fixed root, field equalities, label cosets, congruent group polynomials and the valuation sum at each other embedding. |
| argument | [Simultaneous divisibility](#joint) | Preservation and multiplicity of positive contributions, squarefree divisibility, discriminant identity, degree and measure estimates. |
| argument | [Prime selection](#selection) | Effective primes in the interval, removal of full and maximal partial fibres, ordered crossing and additive cost. |
| argument | [Degree-preserving primes](#determinant) | Prime counts, determinant hypotheses and constants, effectivity, the bounded range, and nonunits. |
| argument | [Exact local valuation](#sharp) | Biquadratic unit construction, cyclotomic intersection, unique collision and exact valuation at \(p\). |
| dependency | [Affine twist](Yin_C_G0219_v7.md#torsion) | Fixed root over the field of the \(p\)-th power and its cyclotomic extension. |
| dependency | [Squarefree discriminants](Yin_C_G0219_v6.md#joint) | Coordinate count, exact within-fibre charge, measure and Hadamard bound. |
| dependency | [Complementary product](Yin_C_G0219_v2.md#fibres) | Between-fibre identity, integrality, and monotonicity of the discriminant parameter for units. |
| dependency | [Bounded-parameter gap](Yin_C_G0219_v2.md#gap) | Explicit uniform lower bound for bounded original discriminant parameter. |
| dependency | [Clearing primes](Yin_C_G0219_v8.md#clearing) | Termination, measure cost, and permanent removal of a primitive \(p\)-th root after a maximal partial step. |
| dependency | [Shifted-prime bound](Yin_C_G0219_v8.md#bound) | Earlier coefficient of \(\sqrt L\) in the comparison. |
| dependency | [Finite determinant](../audits/literature/Mat96/Yin_U001.md#mat96-u001) | Arbitrary distinct degree-preserving primes for a nonzero nontorsion algebraic unit and the exact finite inequality. |
| review | [Independent review of the estimates and their scope](../audits/reviews/Yin_R_G1457_v1.md#finding) | The stated proof and its dependency interfaces. |

## Current assessment

[Selected decision](#decision-ramified-complementary-products)
