---
author: Yin
---

# Simultaneous modular tests with the actual rank of the powers

<a id="origin"></a>
## Accounting for the missing columns

I developed this argument on 27 December 2026 UTC for Sheng Yin under the [individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns), the [common contract](../tasks/Yin_T_G0002_v1.md#contract) and [S19](../strategies/Yin_S_G0019.md#pullbacks).
The [full rank estimate](Yin_C_G0948_v2.md#statement) uses a square minor with every power column.
For a deficient rank the triangular replacement of [Chen](../audits/literature/Che26c/Yin_U001.md#columns) still controls every minor of maximal size after expanding the inverse change of columns.
The number of lost columns can be estimated from the sum of the squares of all entries of the error in the Gram matrix.
This permits averaging the loss over the factors of one polynomial before using the primes.

<a id="statement"></a>
## All primes and all factors

Use natural logarithms and [total logarithmic Mahler measure](../audits/literature/Den09/Yin_U001.md#mahler-measure) \(m\).
Let \(P\in\mathbb Z[X]\) be monic of degree \(d>0\) with no zero or torsion root.
Use the full list of roots \(\alpha_1,\ldots,\alpha_d\) with multiplicity.
Let \(S\subset[0,N]\cap\mathbb Z\) have size \(k\ge2\) and contain \(0,N\).
Write
\[
  M=\frac{N m(P)}d,\qquad K_j=|jS|,\quad 0S=\{0\},\qquad
  K=K_T,\qquad
  \Psi_T(u)=\frac1T\sum_{j=1}^T\left(u-1+\frac{K_{T-j}}K\right)_+ ,
\]
where \(jS\) consists of all sums of \(j\) members with repetition, \(T\ge1\) is any integer, and \(u_+=\max(u,0)\).
This definition of \(\Psi_T\) applies on the whole real line.

At each prime \(p\) independently choose an embedding of the splitting field into \(\overline{\mathbb Q}_p\) with valuation \(v_p(p)=1\) and set \(v_p(0)=+\infty\).
Let \(A_p\) be any polynomial supported in \(S\) with coefficients in the valuation ring of \(\overline{\mathbb Q}_p\), at least one a unit.
Put
\[
  f_p(t)=d^{-1}\#\{i:v_p(A_p(\alpha_i))\ge t\}\quad(t>0),\qquad
  \Delta_p=\frac1d
   \max_{\substack{0\ne A\in\mathbb F_p[X]\\\operatorname{supp} A\subseteq S}}
                        \deg\gcd(\overline P,A) .
\]
There is an absolute \(B>0\) such that, with \(\epsilon=BKT M\),
\[
 \boxed{
 \begin{aligned}
  \sum_p(\log p)\int_0^\infty\Psi_T(f_p(t)-\epsilon)\,dt
                         &\le M+\frac{\log K}{2T},\\
  \sum_p(\log p)\Psi_T(\Delta_p-\epsilon)
                         &\le M+\frac{\log K}{2T}.
 \end{aligned}}                                                       \tag{1}
\]
The two tests can use different choices of polynomials.
There is no independence hypothesis and no restriction on the factorization or the powers of irreducibles in \(P\).

Suppose now that for fixed \(C\ge1\) and an integer \(r\ge1\),
\[
             K_j\le C k j^r,\qquad K_{2j}\le C K_j
                               \qquad(j\ge1).                           \tag{2}
\]
Let \(0<\delta\le1\) and let \(\mathcal P\) be any nonempty finite set of primes with \(\Delta_p\ge\delta\).
Write
\[
       \Lambda=\sum_{p\in\mathcal P}\log p,\qquad
       U=1+\frac{\log(2k/\delta)}{\Lambda}.
\]
Then
\[
       \boxed{\quad m(P)\gg_{C,r}\frac dN
                  \frac{\delta^{2r+3}}{k\,U^{r+1}}.\quad}               \tag{3}
\]
For a single prime this improves the dependence on \(k,\delta,U\) in [C948 v3, (3)](Yin_C_G0948_v3.md#statement).
For example at fixed positive detection proportion and \(\Lambda\ge c\log k\) with fixed \(c>0\), the bound has order at least a constant times \(d/(Nk)\).
As there, (2) holds for the entire integral affine image of a box in \(r\) dimensions with \(C=2^r\) and, with parameters depending only on \(H\), whenever \(|S+S|\le H k\).

Finally, suppose that a nonzero polynomial in \(\mathbb Q[X]\) supported in \(S\) vanishes at every root of \(P\).
For any finite nonempty \(E\subset\mathbb Z\), writing \(w=\max E-\min E\), one has without (2)
\[
 \boxed{\qquad
       m(P)\gg\frac{d}{N+w}\,\frac{|E|}{|S+E|^2}.
       \qquad}                                                         \tag{4}
\]
In particular \(E=S\) gives \(m(P)\gg d/(NH^2k)\) under the single assumption \(|S+S|\le Hk\) on the support growth.
The constants in (4) are absolute.

<a id="rank"></a>
## Fractional loss in the Gram matrix

Let \(\alpha\) be a nonzero nontorsion algebraic integer of degree \(e\), [absolute logarithmic Weil height](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization) \(h\) and conjugates \(z_i\).
Take any list of \(K\) distinct integer exponents in \([0,L]\) for an integer \(L\ge1\).
Let \(R\) be the rank of the \(e\) by \(K\) matrix \((z_i^a)_{i,a}\).
We claim
\[
                        1-R/K\le B K Lh                              \tag{5}
\]
with an absolute constant.
For \(L<e\), a nonzero polynomial of degree at most \(L\) cannot vanish at all \(e\) distinct conjugates.
For \(Lh\ge1\) the bound is immediate with \(B\ge1\).
Suppose \(L\ge e\) and \(Lh<1\).

For each \(1\le b\le L\), let \(y_i\) run over the \(r_b\) distinct conjugates of \(\beta=\alpha^b\) and put \(w(y)=y/\max(1,|y|)^2\).
Use the [discriminant estimate inspected in Che26c, Lemma 5.1](../audits/literature/Che26c/Yin_U001.md#rank).
For \(r_b\ge2\) it gives
\[
       \left|\frac1{r_b}\sum_i w(y_i)\right|^2
                 \le 2(1+\log r_b)/r_b+4b h .
\]
The right side is \(O(Lh)\).
Indeed the relative norm \(\gamma\) of \(\alpha\) down to \(\mathbb Q(\beta)\) is a nontorsion algebraic integer and \(\gamma^b=\beta^{e/r_b}\), so \(h(\gamma)=eh/r_b\).
For \(q=\deg\gamma\le r_b\) we have
\[
              eh\ge q h(\gamma)\gg 1/\log^3(3r_b)
\]
by [Voutier's Corollary 2](../audits/literature/Vou96/Yin_U001.md#height) when \(q\ge2\), and by \(\log 2\) when \(q=1\).
Use \((1+\log r_b)/r_b\ll1/\log^3(3r_b)\), since the ratio is bounded on \([1,\infty)\).
For \(r_b=1\), \(eh\ge\log2\) and the squared average is at most one, so the same \(O(Lh)\) estimate holds.

Divide row \(i\) of the matrix by \(\max(1,|z_i|)^L\) and take its column Gram matrix \(G\) divided by \(e\).
At exponents \(a<a+b\) the summand in the average for the corresponding entry is \(w(z_i^b)\) times
\[
       \exp(-2t_i|\log|z_i||),\qquad
       t_i=\begin{cases}
              a,& |z_i|\le1,\\
              L-a-b,& |z_i|>1 .
            \end{cases}
\]
Each conjugate of \(\beta\) occurs equally often.
The error on dropping this factor is at most \(4Lh\) since
\(\sum_i|\log|z_i||\le2eh\) by integrality of the nonzero norm.
The same error bound applies on the diagonal relative to one.
Thus every entry of \(G-I\) has squared modulus \(O(Lh)\).
Computing the sum of squares in an orthonormal basis containing a basis of the kernel gives
\[
                   K-R\le\sum_{a,a'} |(G-I)_{a,a'}|^2\ll K^2 Lh .
\]
This proves (5) at all ranks, with no estimate of the smallest nonzero eigenvalue.

<a id="minors"></a>
## A minor that works for every prime

For now work with this one orbit, the exponents \(TS\), \(K=K_T,\ L=TN\), and \(a_*=1-R/K\).
Choose one nonzero minor \(D_0\) of size \(R\) in the original evaluation matrix.
If the orbit comes from a factor of \(P\), use the splitting field of \(P\) and its full Galois group \(\mathcal G\).
As in [C948 v2, (5)](Yin_C_G0948_v2.md#determinant), the norm of the algebraic integer \(D_0\) gives
\[
 \sum_p(\log p)\frac1{|\mathcal G|}
                \sum_{\sigma\in\mathcal G}v_p(\sigma D_0)
    =\frac1{|\mathcal G|}\sum_{\sigma\in\mathcal G}\log|\sigma D_0|
    \le R\left(\tfrac12\log R+TN h\right).                            \tag{6}
\]
Indeed each of the chosen rows visits the entire orbit uniformly, and its Euclidean length is at most \(\sqrt R\max(1,|z_i|)^{TN}\) on reaching \(z_i\).

At \(p\) apply the [triangular replacement](Yin_C_G0948_v2.md#local) to all \(K\) columns on the \(R\) rows of \(\sigma D_0\), holding \(A_p\) fixed.
More precisely let \(a_0\) be its highest exponent with a unit coefficient, and for \(a\in TS\) set
\[
  j_a=\max\{j:0\le j\le T,\ a\in ja_0+(T-j)S\}.
\]
Replace the full set of monomials by \(X^{a-j_a a_0}A_p^{j_a}\).
All exponents still belong to \(TS\).
After reduction each new polynomial has highest exponent \(a\) with nonzero coefficient.
The inverse change of columns therefore has integral entries in the valuation ring.
Expanding the selected original minor through this inverse writes it as a sum of new minors of size \(R\) with integral multipliers.
This uses multilinearity and the vanishing of terms with repeated columns.
The selected columns need not stay fixed under the replacement.

The full set has exactly \(K_{T-j}\) columns with \(j_a\ge j\), by nesting.
Every choice of \(R\) columns retains at least \(K_{T-j}-(K-R)\) of them.
Write \(u_\sigma(t)\) for the fraction of these \(R\) rows with \(v_p(A_p(z_i))\ge t\), referring to the conjugates on the permuted rows.
Each permutation in each new minor pairs at least
\[
       (R u_\sigma(t)-(K-K_{T-j}))_+
          \ \ge\ R\left(u_\sigma(t)-a_*-1+K_{T-j}/K\right)_+            \tag{7}
\]
of those columns with such rows.
Indeed for \(b=1-K_{T-j}/K\), \(r_0=R/K\), one has \(b/r_0\le b+1-r_0\) when \(b\le r_0\).
For \(b>r_0\) the right side is zero since \(u_\sigma(t)\le1\).

Each entry has valuation at least \(j_a v_p(A_p(z_i))\), interpreted as zero on the right when \(j_a=0\).
Integrate (7) for \(0<t\le M_0\) with any finite cutoff and sum over \(1\le j\le T\).
The resulting lower bound for each permutation term holds for the new minors and hence for \(\sigma D_0\).
Averaging over the group, the mean of \(u_\sigma(t)\) is the fraction \(f_{p,\alpha}(t)\) on the full orbit of size \(e\).
Convexity of \(\Psi_T\), (6), and increasing the finite prime sets and cutoff give
\[
   \sum_p(\log p)\int_0^\infty \Psi_T(f_{p,\alpha}(t)-a_*)\,dt
                      \le Nh+\frac{\log K}{2T}.                        \tag{8}
\]

<a id="average"></a>
## Averaging the rank losses before using the threshold

Factor \(P\) into monic irreducible integer polynomials, with repetitions, by [Gauss's lemma](../audits/literature/Hun74/readme.md#primitive-products).
For each factor use (8), keeping \(A_p\) the same on every orbit at a given prime.
Weight the orbits by \(e/d\), including all copies.
The average of \(Nh\) is \(M\), the average of \(f_{p,\alpha}(t)\) is \(f_p(t)\), and by (5) the average of \(a_*\) is at most \(B K T M\).
Convexity and monotonicity on the full real line give the first bound of (1).

For the second bound choose integral lifts \(A_p\) of maximizing tests.
By [Che26c, Lemma 6.1](../audits/literature/Che26c/Yin_U001.md#multiplicity), with the repeated roots included,
\[
                 \int_0^1 f_p(t)\,dt
                  =d^{-1}\sum_{i=1}^d\min(1,v_p(A_p(\alpha_i)))
                  \ge\Delta_p .
\]
Apply convexity and monotonicity again to the first estimate on this unit interval.
This proves (1).

<a id="choice"></a>
## The dependence on the number of positions

Under (2) put
\[
  J=\left\lceil \frac{8(1+\log C)}{\delta}\right\rceil,\qquad
  q=\left\lceil A U/\delta\right\rceil ,
\]
where \(A\ge1\) will depend only on \(C,r\).
As in [the selection of a level in C948 v3](Yin_C_G0948_v3.md#level), the product of the ratios \(K_{(i-1)q}/K_{iq}\) for \(J<i\le2J\) is at least \(1/C\).
Choose \(T=iq\) from this range with
\[
            \frac{K_{T-q}}{K_T}\ge C^{-1/J}\ge1-\delta/8 .
\]
We have \(T\ll_C A U/\delta^2\) and may take \(A\) large enough for
\[
                         \log K\le q\delta\Lambda/4 .                  \tag{9}
\]
Indeed \(\log K\le\log(Ck)+r\log T\ll_{C,r}(1+\log A)U\Lambda\) since
\(\Lambda\ge\log2\), \(U\Lambda\ge\log(2k/\delta)\) and \(\log U\le U\).
Now \(q\delta\Lambda\ge A U\Lambda\), giving (9).

If \(B K T M>\delta/4\), then
\[
            M\gg_{C,r}\frac{\delta}{kT^{r+1}}
                  \gg_{C,r}\frac{\delta^{2r+3}}{k\,U^{r+1}} .
\]
Otherwise for each \(p\in\mathcal P\) the first \(q\) summands defining \(T\Psi_T(\Delta_p-\epsilon)\) are at least \(\delta/2\), by \(0\in S\) and the displayed ratio.
By (1) and (9),
\[
         M\ge\frac{q\delta\Lambda}{2T}-\frac{\log K}{2T}
                     \ge\frac{3q\delta\Lambda}{8T}\gg_C\delta^2 .
\]
This proves (3).
The [box count](Yin_C_G0948_v3.md#box) and the [iterated covering for small doubling](Yin_C_G0948_v3.md#doubling) yield exactly the two stated instances of (2).

<a id="offsets"></a>
## A family of exact rational relations

Translate \(E\) so its minimum is zero.
Write \(F\) for the nonzero rational polynomial in (4).
For each orbit separately form the matrix on \(S+E\) with \(K'=|S+E|\) columns in the interval \([0,N+w]\).
Its kernel contains the coefficient vectors of \(X^j F\) for all \(j\in E\).
They are linearly independent since multiplication by \(F\) is injective.
Hence (5) at this new size gives
\[
              |E|/K'\le 1-R/K'\le B K'(N+w)h
\]
on every orbit, with \(R\) now its rank at these exponents.
Averaging by degree proves (4), including when a factor occurs repeatedly without requiring the same multiplicity in \(F\).

<a id="limits"></a>
## What the estimates detect

The [Gram estimate](../audits/literature/Che26c/Yin_U001.md#rank) retains the statement-level verification of Voutier's corollary.
In (1) a fraction below the shifted thresholds pays no cost.
In (3) a large sum of prime logarithms removes a logarithmic loss, while the number of positions still enters the denominator.
Neither (3) nor (4) supplies the indicated tests for arbitrary polynomials of small positive measure.

## Assessment history

### Decision keeping-the-actual-rank

| Field | Value |
| --- | --- |
| date | 2026-12-27T23:04 |
| status | proved |
| reason | I accept (1) through (5) after R2416. I checked the absolute entry bounds using the degree of the relative norm and the trace of the squared Gram error on the kernel. Expanding the inverse change on the full list of columns keeps the original minor for every prime. The convex estimate averages the loss on the separate factors before charging a common threshold. Repeated factors are allowed. The offset bound uses the whole family of translates of one exact relation. The degree estimate of Voutier retains its statement-level scope. These estimates quantify detection and give no automatic choice of the tests. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C948 v4](#statement) | Simultaneous depth and modular tests with an explicit rank loss, a bound with one power of the support size in the denominator under controlled growth and a bound from an exact relation with arbitrary offsets. |
| argument | [Gram error](#rank) | Fractional rank loss for any interval of exponents. |
| argument | [Maximal minor](#minors) | Inverse column change and the missing columns in every permutation. |
| argument | [Orbits](#average) | Averaging repeated factors at all depths and a common factor counted with multiplicity. |
| argument | [Selection](#choice) | Control of both error terms by the sum of prime logarithms. |
| argument | [Translates](#offsets) | Nullity supplied by the rational relation on each orbit. |
| argument | [Thresholds](#limits) | Remaining losses and source scope. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#mahler-measure) | Additivity of total measure. |
| dependency | [Smy08](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization) | Degree and absolute height. |
| dependency | [Che26c](../audits/literature/Che26c/Yin_U001.md#rank) | Discriminant bound for a single reflected average. |
| dependency | [Vou96](../audits/literature/Vou96/Yin_U001.md#height) | Lower bound at the degree of the norm. |
| dependency | [C948 v2](Yin_C_G0948_v2.md#determinant) | Average of the size of one minor over the orbit. |
| dependency | [C948 v2](Yin_C_G0948_v2.md#local) | Nested supports in the triangular substitution. |
| dependency | [Che26c](../audits/literature/Che26c/Yin_U001.md#multiplicity) | Multiplicity via capped valuations. |
| dependency | [C948 v3](Yin_C_G0948_v3.md#level) | Choosing a level using a doubling bound. |
| dependency | [C948 v3](Yin_C_G0948_v3.md#box) | Growth of boxes with collisions. |
| dependency | [C948 v3](Yin_C_G0948_v3.md#doubling) | Iterated covering under small doubling. |
| support | [Hun74](../audits/literature/Hun74/readme.md#primitive-products) | Primitive products for monic factors. |
| support | [C948 v2](Yin_C_G0948_v2.md#statement) | Earlier full rank estimate. |
| support | [C948 v3](Yin_C_G0948_v3.md#statement) | Comparison with the previous single prime bound. |
| support | [Che26c](../audits/literature/Che26c/Yin_U001.md#columns) | Origin of the triangular test. |
| review | [R2416](../audits/reviews/Yin_R_G2416_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |

## Current assessment

[Selected decision](#decision-keeping-the-actual-rank)
