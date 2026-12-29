---
author: Yin
---

# Rank and cost of arbitrary finite sets of rotations

<a id="statement"></a>
## Many independent rotations after common padding

I developed this argument for Sheng Yin in draft D191 on 29 December 2026 UTC in [the rotation test](../strategies/Yin_S_G0057.md#cyclotomic) under [the individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) of [Lehmer's problem](../tasks/Yin_T_G0002_v1.md#contract).
It uses [the extension to composite moduli](Yin_C_G0979_v1.md#statement).
The proof combines this input with a grouping of terms in a determinant over a cyclotomic field.

Write \(\mu_\infty\) for the roots of unity and \(\mu_j\) for the \(j\)-th roots of unity.
For a finite nonempty set \(A\subset\mu_\infty\) and a nonzero polynomial \(F\), put
\[
 A^j=\{\zeta^j:\zeta\in A\},\qquad
 \rho_A(F)=\dim_{\mathbb C}\operatorname{span}_{\mathbb C}
                             \{F(\zeta z):\zeta\in A\}.
\]
Assume the multiset of nonzero nontorsion roots of \(F\) is nonempty.
Its stabilizer under multiplication by roots of unity has order \(t=t(F)\).
It is finite since the image of one such root determines the rotation, and equals \(\mu_t\).
Use [total logarithmic Mahler measure](../audits/literature/Den09/Yin_U001.md#mahler-measure) with probability arclength and natural logarithms.

For each fixed integer \(r\ge1\) there exist an integer \(B_r\ge1\) and a real \(\epsilon_r>0\) such that for every such \(F\in\mathbb Z[z]\) and every \(A\),
\[
 m(F)<\epsilon_r,\qquad \rho_A(F)\le r
 \quad\Longrightarrow\quad
     |A^{B_r t}|\le 2^{r-1},\qquad |A|\le 2^{r-1} B_r t .                \tag{1}
\]
For each prime \(p\) the set of \(p\)-primary components of elements of \(A^{B_r t}\) has at most \(r\) elements in this range.
Here the \(p\)-primary component of a root of unity is the unique factor of \(p\)-power order in its decomposition into factors of pairwise coprime prime power orders.
More precisely, in any minimal linear dependence of at most \(r+1\) rotated polynomials, each such component after powering occurs at least twice.
The multiplicities in this assertion count columns of the dependence, even if some powers agree.

For a monic integer polynomial \(P\) of positive degree with nonzero nontorsion roots and no ratio of two distinct roots a root of unity, put \(\mu=m(P)\).
The hypotheses hold on a tail of any shrinking sequence of [strict degree records](Yin_C_G0901_v163.md#rows).
If \(F\) is \(P\) times a sign, a monomial and any cyclotomic product, then \(t=1\) and \(m(F)=\mu\).
Thus whenever \(\mu\to0\) and \(|A|\to\infty\), the rank tends to infinity uniformly over this padding.
For each fixed \(r\), if \(\mu<\epsilon_r\) and for some prime \(p\) the map sending \(\zeta\in A\) to the \(p\)-primary component of \(\zeta^{B_r}\) is injective, every subset of at most \(r+1\) rotations is independent.

<a id="minor"></a>
## A minimal dependence forces a concentration of exponents

Take a minimally dependent list of \(s\) columns, \(2\le s\le r+1\), corresponding to \(\zeta_1,\ldots,\zeta_s\).
After dividing each nonzero coefficient row by the corresponding coefficient of \(F\), the entries are \(\zeta_j^n\) for \(n\in\operatorname{supp}F\).
Fix a prime \(p\) and suppose that for each \(j<s\) the \(p\)-part of the order of \(\zeta_s/\zeta_j\) is at least \(p^b\) for some \(b\ge1\).
We claim that the support of \(F\) occupies at most \((s!)^2\) classes modulo
\[
 Q=\begin{cases}
        p^b & p>s!,\\
        p^{b-1} & p\le s!.
    \end{cases}                                                       \tag{2}
\]

Write \(\zeta_j=\eta_j\omega^{u_j}\), with \(\omega\) primitive of order \(p^a\), \(a\ge b\), and each \(\eta_j\) of order dividing a common integer \(m\) prime to \(p\).
Then \(v_p(u_s-u_j)\le a-b\) for \(j<s\).
The polynomial \(\Phi_{p^a}\) remains irreducible over \(K=\mathbb Q(\mu_m)\).
Indeed \(K(\omega)=\mathbb Q(\mu_{mp^a})\) and [the cyclotomic degree formula](../audits/literature/Mil22/Yin_U001.md#cyclotomic-degree) gives relative degree \(\varphi(p^a)\).

Select \(s-1\) fixed exponents from the support on which the first \(s-1\) columns have a nonzero determinant.
Append an arbitrary exponent \(n\) in the support as last row of the full \(s\)-column matrix, allowing a repeated row.
The full determinant vanishes by dependence.
After expansion, each term is an element of \(K^\times\) times
\[
                         \omega^{u_j n+c_\pi},
\]
where \(j\) is the column paired with the last row in the permutation \(\pi\), and \(c_\pi\) depends only on the fixed rows and the permutation.
Replace each power of \(\omega\) by the same power of a variable \(X\) reduced modulo \(p^a\) in the exponent.
The resulting polynomial of degree less than \(p^a\) over \(K\) vanishes at \(\omega\).
It is a multiple of \(1+X^{p^{a-1}}+\cdots+X^{(p-1)p^{a-1}}\) with quotient of degree less than \(p^{a-1}\), allowing the zero polynomial.
Consequently, terms grouped by exponent modulo \(p^{a-1}\) sum to zero at \(\omega\) in each group separately.
When \(p>s!\) the polynomial is zero since any nonzero such multiple in this degree range has at least \(p\) monomials.
In that case group instead modulo \(p^a\).

The terms pairing the last row with the last column sum to the fixed nonzero minor times \(\zeta_s^n\).
At least one group contains a nonzero contribution from these terms, so also contains a term pairing that row with a different column \(j\).
For a pair of permutations \(\pi,\pi'\) this gives
\[
       (u_s-u_j)n\equiv c_{\pi'}-c_\pi\pmod{p^{a-e}},
       \qquad e=\mathbf1_{p\le s!}.
\]
Each pair determines at most one class modulo \(p^{b-e}\) by the valuation bound, also when the modulus is one.
At most \((s!)^2\) pairs are possible independently of \(n\).
This proves (2).

<a id="rank"></a>
## Counting the different powers

Take \(K_r=((r+1)!)^2\), use \(H=H_{K_r}\) and \(\epsilon_r=\delta_{K_r}\) from [the factorization with bounded index](Yin_C_G0979_v1.md#statement), and set
\[
               B_r=\operatorname{lcm}(1,\ldots,(r+1)!)\operatorname{lcm}(1,\ldots,H).
\]
Assume \(m(F)<\epsilon_r\).
In (2) we obtain \(d\mid Q\) with \(Q/d\le H\) such that the nonzero nontorsion root multiset is invariant under \(\mu_d\).
Thus \(d\mid t\) and \(Q\mid t\operatorname{lcm}(1,\ldots,H)\).
The possible loss of one \(p\) in (2) occurs only for \(p\le s!\), where \(p\) divides the first least common multiple in \(B_r\).
Therefore \(p^b\mid B_r t\).
If the \(p\)-primary component of \(\zeta_s^{B_r t}\) differed from all the others, the hypothesis at (2) would hold for \(b=v_p(B_r t)+1\), a contradiction.
Relabeling proves the multiplicity assertion for any minimal dependence of the stated size.

Now let \(\rho_A(F)\le r\).
For any prime \(p\), selecting one column for each distinct \(p\)-primary component after powering gives an independent list.
Otherwise a minimal dependence in it would have at most \(r+1\) columns, violating the multiplicity assertion.
This proves the component count.

Select one column for each distinct value in \(A^{B_r t}\).
We show that every nonempty sublist of rank \(u\le r\) has at most \(2^{u-1}\) columns.
If there is more than one column, some prime splits the list into \(v\ge2\) nonempty classes by the corresponding component after powering.
Each class has rank at most \(u-v+1\).
Indeed a basis of its columns together with one column from each other class is independent, since a minimal dependence would have to contain a singleton from one of the other classes.
In particular \(u\ge v\), which also proves the rank-one base case.
Induction now bounds the size by \(v 2^{u-v}\le 2^{u-1}\).
This proves the first inequality of (1), and the second follows since a power has at most \(B_r t\) preimages.

<a id="cost"></a>
## The cost of lowering the rank

For \(A\) and \(P\) as above, put
\[
 g_j(A)=\min\{a\in\mathbb Z_{\ge1}:|A^a|\le j\},\qquad
 I_r(A,P)=\inf\{m(F):0\ne F\in P\mathbb Z[z],\ \rho_A(F)\le r\}.
\]
These sets are nonempty, as the construction below shows.
One has
\[
 \min\left(\epsilon_r,\ \frac{g_{2^{r-1}}(A)}{B_r}\mu\right)
     \le I_r(A,P)\le g_r(A)\mu .                                      \tag{3}
\]
In particular every admissible multiple of measure less than \(\epsilon_r\) costs at least \(|A|\mu/(2^{r-1}B_r)\).
If \(A\) is contained in a coset of the roots of \(p\)-power order for a prime \(p\nmid B_r\), the lower bound in (3) improves to \(\min(\epsilon_r,g_r(A)\mu)\).
Hence \(g_r(A)\mu\le\epsilon_r\) gives the exact attained value for these sets, even when the orders are higher prime powers.

Indeed the [completion polynomial](Yin_C_G0972_v8.md#cost)
\[
                     L_a(z)=\prod_{P(\alpha)=0}(z^a-\alpha^a)
\]
uses the prescribed multiplicities, belongs to \(\mathbb Z[z^a]\), contains \(P\) and has measure \(a\mu\).
Since \(\rho_A(L_a)\le |A^a|\), taking \(a=g_r(A)\) proves the upper bound.
For any admissible \(F\), invariance of its nonzero nontorsion roots under \(\mu_t\) forces \(L_t\mid F\) with full multiplicities, since distinct roots of \(P\) have distinct \(t\)-th powers.
Monic division and nonnegativity on the integers give \(m(F)\ge t\mu\).
If \(m(F)<\epsilon_r\), (1) gives \(B_r t\ge g_{2^{r-1}}(A)\ge |A|/2^{r-1}\).
In the specified coset the \(p\)-primary component distinguishes all different powered values, since their ratios have \(p\)-power order.
The component bound gives \(|A^{B_r t}|\le r\), and \(p\nmid B_r\) gives \(|A^t|=|A^{B_r t}|\), so \(t\ge g_r(A)\).
This proves (3) and its sharpening.

For the full set \(A=\mu_q\) at any modulus with \(q\ge r\), (3) gives a lower bound proportional to \(q\mu\) in the small-measure range, and \(L_q\) gives cost \(q\mu\) even at rank one.
The argument permits arbitrary common padding before rotation, or an extra nonzero common factor multiplying the whole list afterwards since that preserves rank.
It gives no assertion for different independently chosen factors on each column.
It also leaves unresolved how to force a bounded rank on general shrinking records.

## Assessment history

### Decision rotations

| Field | Value |
| --- | --- |
| date | 2026-12-29T13:11 |
| status | proved |
| reason | I accept the bounds for arbitrary finite sets and the exact costs in the indicated prime power cosets. R2669 verifies the classification of columns by components after powering and the orbit divisibility with multiplicities. The bounded index input has been accepted in C979 v1. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All rank and cost claims, stabilizer, quantifiers of (1), components, multiplicities, strict records, padding and injectivity. |
| argument | [Minor](#minor) | Fixed rows, cyclotomic extension, both groupings, valuation loss and uniform count in (2). |
| argument | [Rank](#rank) | Constants, normalization, divisibility, minimal dependence, component representatives, induction and fibers. |
| argument | [Cost](#cost) | Nonemptiness, orbit multiplicity, (3), threshold endpoints, cosets, full groups and common factors. |
| dependency | [Bounded index](Yin_C_G0979_v1.md#statement) | Fixed class count, arbitrary modulus, unit normalization and nonzero nontorsion root orbits. |
| dependency | [Records](Yin_C_G0901_v163.md#rows) | Strict improvements, irreducible unit minima and simultaneous separation under powers. |
| dependency | [Completion](Yin_C_G0972_v8.md#cost) | Construction, integrality, divisibility, multiplicity and measure of the orbit product. |
| dependency | [Measure](../audits/literature/Den09/Yin_U001.md#mahler-measure) | Natural logarithm, probability arclength, monomials and root formula. |
| dependency | [Degree](../audits/literature/Mil22/Yin_U001.md#cyclotomic-degree) | Rational cyclotomic degrees at the coprime product and its prime-to-\(p\) part. |
| review | [R2669](../audits/reviews/Yin_R_G2669_v1.md#finding) | Independent review including the determinant grouping and both inequalities for the cost. |

## Current assessment

[Selected decision](#decision-rotations)
