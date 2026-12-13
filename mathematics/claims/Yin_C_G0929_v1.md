---
author: Yin
---

# Field degrees of sparse rational functions of Frobenius matching products

<a id="statement"></a>
## A degree obstruction on shrinking strict records

The product of differences matched by a lift of Frobenius singles out one permutation of the conjugates.
Can a small number of additions, with arbitrary integral powers of such products, give a point of bounded degree?
We give a lower bound for the degree even when the rational coefficients are chosen after seeing all the conjugates.
The bound counts the terms after expansion as Laurent polynomials.

This proof draft is a project deduction developed by a research delegate for Yin on 2026-12-13 UTC for the [unrestricted Lehmer problem](../tasks/Yin_T_G0002_v1.md#contract) and the [rational projections in S12](../strategies/Yin_S_G0012.md#mechanism-and-obstacle).
The [class products in C477 v1](Yin_C_G0477_v1.md#all-local-lifts-symmetrization) account for multiplicities when one takes norms of a whole set of lifts.
Here we keep one lift per prime and study the stabilizer of the actual value before symmetrization.
No tensor inequality, conjectural height inequality or assertion of the existence of shrinking records is used.

<a id="matching-products"></a>
**Definition (products and rational functions used here).**
Let \(P\) be the monic minimum of a reciprocal nontorsion algebraic unit of degree \(d=2g\).
Use the [total logarithmic Mahler measure](../tasks/Yin_T_G0001_v1.md#contract) \(\mu=m(P)=\sum_{P(x)=0}\log^+|x|\), with natural logarithms.
Write \(L\) for the splitting field and \(G=\operatorname{Gal}(L/\mathbb Q)\).
Fix a nonempty finite set \(S\) of rational primes.
For each \(p\in S\), choose a place of \(L\) above \(p\) and a lift \(\sigma_p\) of the residue automorphism \(z\mapsto z^p\) in its decomposition group.
This is possible also at ramified primes by [The26b, Stacks Project, Tags 09EC and 09ED](../audits/literature/The26b/Yin_U001.md#the26b-u001), at the definition and lemma scope checked there.
No uniqueness of the lift is required.

Take a finite nonempty set \(I\) of **distinct pairs** \((p,n)\) with \(p\in S\) and \(n\ge1\) integral.
Use the same lift at every exponent for a given prime and put
\[
 Z_{p,n}=\prod_{P(x)=0}\big(x^{pn}-(\sigma_p x)^n\big),
 \qquad Z=(Z_{p,n})_{(p,n)\in I},\qquad
 r=|I|,\quad N=\max_{(p,n)\in I}pn,\quad
 \delta=\frac{1+N\mu}{d}.
 \tag{1}
\]
The product includes every original root once.
No factor vanishes, since its two terms have different [absolute logarithmic Weil heights](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization) \(pn\mu/d\) and \(n\mu/d\).
In particular all integral powers, including negative powers, are defined.
Let \(R=F/H\) be formally nonconstant, with \(F,H\) nonzero rational-coefficient Laurent polynomials in the \(r\) distinct variables \(T_{p,n}\).
Put \(s=|\operatorname{supp}F|+|\operatorname{supp}H|\), collecting identical monomials separately in each polynomial.
Repeated uses of the same pair give the same variable.

<a id="degree-theorem"></a>
**Claim.**
Fix \(S\) first.
Take any sequence of [strict degree records](Yin_C_G0901_v80.md#statement) of the above form with \(d\to\infty\) and \(\mu\to0^+\).
Thus \(\mu\) minimizes the positive total logarithmic measures of integer polynomials of degree at most \(d\), and no smaller degree attains it.
At each input the places, lifts, set \(I\) and rational expression may all vary, subject to
\[
             r\log(2r)\,\delta^{1/3}\longrightarrow0,
                 \qquad s=o(\sqrt d).
 \tag{2}
\]
Then \(F(Z)H(Z)\ne0\) eventually and
\[
 \boxed{\quad \log [\mathbb Q(R(Z)):\mathbb Q]
                         =(1+o(1))\,g\log g .\quad}
 \tag{3}
\]
In particular this holds for a single product or any nonzero integral power of it.
The exponent vectors of \(F,H\) and the heights of their coefficients have no bounds.
Rational functions chosen using the full powered coefficient vectors are allowed.
A scalar extracted from those vectors alone, viewed as a constant rational function of the matching products, is outside the claim.

The conclusion holds along every joint sequence satisfying (2).
It includes a bounded number of pairs with \(n\le Cd\) for any fixed \(C>0\).
It also includes the entire set of pairs with \(p\in S\) and \(1\le n\le C/\mu\).
Indeed in the latter case \(\delta=O_{C,S}(1/d)\) and \(r=O_{C,S}(\log^3(3d))\) by [Vou96, Corollary 2, author manuscript p. 4](../audits/literature/Vou96/Yin_U001.md#height), which gives \(\mu>2/\log^3(3d)\) on these nontorsion inputs.
Only this application to a particular range uses that external statement, with the original proof outside the cited inspection.
The estimates below apply simultaneously at each input before any auxiliary prime for a subsequent reduction could be chosen.

<a id="blocks"></a>
## Signed permutations, block actions and residue cycles

At a strict record, the [equal-measure descent in C904 v82](Yin_C_G0904_v82.md#records) excludes a torsion quotient of distinct conjugates.
In particular all positive powers preserve degree.
Write the roots as \(x_i,x_i^{-1}\), \(1\le i\le g\).
The inverse pairs are disjoint since no root is torsion.
Each \(\sigma_p\) has a permutation \(\pi_p\) of the \(g\) labels and signs \(\epsilon_{p,i}\in\{1,-1\}\) defined by
\[
                 \sigma_p x_i=x_{\pi_p(i)}^{\epsilon_{p,i}}.
\]
Use \(B(y)=(1-y)(1-y^{-1})=2-y-y^{-1}\).
Multiplying the two original factors at \(x_i,x_i^{-1}\) gives exactly
\[
 Z_{p,n}=\prod_{i=1}^g B\big(x_i^{pn}x_{\pi_p(i)}^{-\epsilon_{p,i}n}\big).
 \tag{4}
\]
Indeed \((a-b)(a^{-1}-b^{-1})=B(a/b)\).
The term of a fixed label of \(\pi_p\) has argument \(x_i^{(p-\epsilon_{p,i})n}\), which is nontorsion for either sign.

Use [C345 v270, partition and rank](Yin_C_G0345_v270.md#statement) and [C345 v274, action on actual roots](Yin_C_G0345_v274.md#cycles) as in the [record modules of C901 v84](Yin_C_G0901_v84.md#modules).
Their bounded-measure hypotheses hold eventually with bound one and the class compression leaves the degree unchanged.
The labels split into \(u\) blocks of size \(b=g/u\), with \(u\ll(\log(3d))^{212}\).
Any selection omitting at least one label in each block is multiplicatively independent modulo torsion.
There is a choice of representatives such that
\[
           A=\prod_{\text{blocks }D} \operatorname{Alt}(D)
                    \ \subseteq\ G
 \tag{5}
\]
acts by pure permutations of those representatives, preserving their orientations.
In the oriented case take the indicated half of each block.
In the independent inversion case lift a supported three-cycle and take its fourth power.
This fixes all roots outside the three pairs and has order three, since the cube of the lift acts by signs.
The signs on the three pairs have product one and can be removed by the available even flips there.
These pure three-cycles generate the indicated subgroup.
The action on roots is faithful, so the pure lifts give the actual direct product.
For \(\lambda\in A\), the conjugate \(\lambda Z\) uses \(\pi'_p=\lambda\pi_p\lambda^{-1}\) with sign \(\epsilon'_{p,i}=\epsilon_{p,\lambda^{-1}i}\).
No cancellation of the signs in (4) is assumed.

Write \(c_p\) for the number of cycles of \(\pi_p\), including fixed labels, and \(c_*=\max_{p\in S}c_p\).
For \(l\ge1\), put \(K_l=\sum_{j=1}^l(p^{2j}-1)\) at the prime in question.
If a label is in a cycle of length \(j\le l\), then \(\sigma_p^{2j}\) fixes both roots of its pair.
Their nonzero reductions belong to \(\mathbb F_{p^{2j}}\).
Use [C147 v132, (1)](Yin_C_G0147_v132.md#pullback) at the single power one with the union of these sets of nonzero residues.
The fraction of labels in short cycles equals the fraction of original roots in those pairs, even when reductions coincide.
Counting every longer cycle with at least \(l+1\) labels gives
\[
 \frac{c_p}{g}\le \frac{1}{l+1}+\frac{2\mu}{\log p}
           +2\sqrt{p(1+\log d/\log p)K_l/d}.
 \tag{6}
\]
For \(l=\lfloor\log d/(4\log p)\rfloor\) and large \(d\), \(K_l\le (1-p^{-2})^{-1}\sqrt d\).
Thus \(c_*/g=O_S(\mu+1/\log d)=o(1)\), uniformly in the places and lifts.
This uses the original residues regardless of the later \(n\)'s.

<a id="local"></a>
## Multiplicative independence of a short list of binomial factors

**Definition (test vectors).**
For an integral vector \(v\in\mathbb Z^g\) put \(y_v=\prod_i x_i^{v_i}\).
Use as test vectors all nonzero \(v\) with at most two nonzero coordinates and \(\|v\|_1\le 2N\).
Identify \(v\) with \(-v\) when indexing \(B(y_v)\), using the sign for which the first nonzero coordinate is positive.
All arguments in (4) satisfy these bounds.

**Local estimate.**
For \(t\ge1\) distinct such vectors up to sign, a multiplicative relation
\(\prod_v B(y_v)^{a_v}\in\mu_\infty\), with nonzero integer weights \(a_v\) and \(\mu_\infty\) the roots of unity, implies
\[
                        1\ll t\log(2t)\,\delta^{1/3}.
 \tag{7}
\]
The constant is uniform once the block bounds above hold at sufficiently large degree and \(0<\delta\le1\).
In particular, for any fixed \(C_0>0\), every list of at most \(C_0r\) distinct vectors is free of such relations eventually under (2).
There is no bound on the weights.

To prove this, use the uniform average \(\mathbb E\) over the complex embeddings of \(L\), writing the embedding implicitly in moduli and phases.
Let \(\chi_v=y_v/|y_v|\) at that embedding.
For any nonzero integral \(w\) supported on at most four coordinates, \(y_w\) is nontorsion by the block independence above.
It has degree at least \(b-3\).
Indeed leave all but one nonzero coordinate fixed and move its label through the remaining positions of its own block by even permutations.
There are at least \(b-3\) choices for large \(b\), since the stabilizer contains all even permutations on the unpinned labels there.
The values are distinct by absence of torsion quotients.
The height bound \(h(y_w)\le\|w\|_1\mu/d\) follows from the individual heights and subadditivity.
By [C345 v114, (6)](Yin_C_G0345_v114.md#discriminant), with the equal repetition of each conjugate in \(L\),
\[
       |\mathbb E\chi_w|\ll
           \sqrt{\|w\|_1\mu/d}+\sqrt{\log(3b)/b}.
 \tag{8}
\]
For \(h(y_w)\le1\) the linear height term of that bound is absorbed by its square root, and for larger height use the trivial bound one.

<a id="smoothing"></a>
### Testing the logarithm by a phase

Put \(K=\delta^{-1/3}\ge1\), \(\rho=e^{-1/K}\), \(L_v=\log|1-y_v|\) and \(L_{v,\rho}=\log|1-\rho\chi_v|\).
We show, for any two test vectors \(v,w\) with the chosen signs, that
\[
 \mathbb E\left(\log|B(y_v)|\,\overline{\chi_w}\right)
              =-\sum_{\substack{k\ge1\\kv=w}}\frac1k+O(K^{-1}).
 \tag{9}
\]
The series \(2L_{v,\rho}=-\sum_{k\ge1}\rho^k(\chi_{kv}+\chi_{-kv})/k\) is absolutely convergent.
With or without the factor \(\overline{\chi_w}\), the vectors \(\pm kv-w\) or \(\pm kv\), respectively, have norm at most \(2N(k+1)\) on at most four positions.
By (8) the sum of the absolute values of the averaged terms with **nonzero** vector is
\[
 \ll\sqrt{\delta}\sum_{k\ge1}\frac{e^{-k/K}\sqrt{k+1}}{k}
       +\sqrt{\log(3b)/b}\sum_{k\ge1}\frac{e^{-k/K}}{k}
 \ll \sqrt{K\delta}+\sqrt{\log(3b)/b}\log(2K)
 \ll K^{-1}.
\]
The first series is bounded by comparison with the integral of \(e^{-x/K}/\sqrt{x}\), the second by the logarithmic series.
Here \(K\le d^{1/3}\) and \(b\gg d/(\log(3d))^{212}\), so the second term is \(o(d^{-1/3})\).
Without the extra character this proves \(|\mathbb E L_{v,\rho}|\ll K^{-1}\).
With it the only possible zero vector comes from \(kv=w\), as both first nonzero coordinates are positive.
Replacing \(\rho^k/k\) there by \(1/k\) costs at most \(1/K\).

For the undamped logarithm, \(\mathbb E L_v\ge0\) since \(1-y_v\) is a nonzero algebraic integer.
For \(y\ne0\), \(\chi=y/|y|\), put \(a=|\log|y||\).
Then
\[
 \frac{|1-y|}{\max(1,|y|)}
 =|1-e^{-a}\chi|
 \le |1-\chi|+a,\qquad
 |1-\rho\chi|\ge\max\{\sqrt\rho\,|1-\chi|,1-\rho\}.
\]
The equality uses complex conjugation inside the modulus when \(|y|>1\).
Taking the ratio and then its logarithm gives
\[
 (L_v-L_{v,\rho})_+\le \log^+|y_v|+\frac1{2K}
                            +\frac{|\log|y_v||}{1-\rho}.
\]
Since \(y_v\) is a unit, \(\mathbb E\log^+|y_v|=h(y_v)\le 2\delta\) and \(\mathbb E|\log|y_v||=2h(y_v)\).
Thus the mean positive part is \(O(K^{-1}+K\delta)=O(K^{-1})\).
The identity \(|a|=2a_+-a\) and the two mean estimates give \(\mathbb E|L_v-L_{v,\rho}|\ll K^{-1}\).
Finally \(\log|B(y_v)|=2L_v-\log|y_v|\), with the last term of mean absolute value at most \(4\delta\).
This proves (9) without interchanging an unbounded logarithm with a limiting distribution.

<a id="inversion"></a>
### Recovering the integer weights

Extend \(a_v\) by zero away from the list, including at nonintegral vectors.
A relation as in (7) has logarithm of absolute value zero at every embedding.
Applying (9) to this relation gives
\[
  \left|b_w\right|\ll K^{-1}\sum_v|a_v|,
                  \qquad b_w=\sum_{k\ge1}a_{w/k}/k
 \tag{10}
\]
for every test vector \(w\), including those outside the list.
In particular \(w/m\) is an admissible test whenever \(m\) divides every coordinate of \(w\).
Write this divisibility as \(m\mid w\).

Use the truncated divisor inversion of [C147 v209](Yin_C_G0147_v209.md#sizes) along each ray, with the following explicit tail bound.
Choose \(w\) with \(|a_w|=A_0=\max_v|a_v|\), put \(J=64t^2\), and let \(\mu_{\rm M}\) denote the Möbius function.
Then
\[
 \sum_{\substack{m\mid w\\m\le J}}\frac{\mu_{\rm M}(m)}m b_{w/m}
   =a_w+\sum_{\substack{k\mid w\\k>J}}\frac{a_{w/k}}k
                          \sum_{\substack{m\mid k\\m\le J}}\mu_{\rm M}(m).
\]
For \(1<k\le J\) the full inner divisor sum vanishes by inclusion and exclusion.
The remaining sum has modulus at most \(2tA_0/\sqrt J=A_0/4\) by pairing the divisors of \(k\) about \(\sqrt k\).
The left side has modulus \(O(K^{-1}t A_0\log(2t))\) by (10).
This proves (7).

<a id="separation"></a>
## Separation of two collections of matchings

For permutations of the labels write \(d_H\) for the number of labels at which their images differ.
Let
\[
       D_0=1+(4|S|)^2,\qquad
       J_0=2c_*+D_0(6s^2+2u).
 \tag{11}
\]
Consider \(\lambda\in A\) and set \(Z'=\lambda Z\), with the permutations and signs described after (5).
Suppose
\[
           d_H(\pi_p,\pi'_p)>J_0
                        \quad\text{for every prime occurring in }I .
 \tag{12}
\]
For all sufficiently late inputs we claim that **any** collection of at most \(2s^2\) distinct formal Laurent monomials in the two lists of variables has linearly independent values over \(\mathbb Q\) at \((Z,Z')\).
Here and below the same estimates apply to all \(\lambda\) satisfying (12).

Assume a relation \(\sum_{j=0}^{m-1}a_j V_j=0\) with all \(a_j\in\mathbb Q^\times\), where \(V_j\) are the values of the distinct monomials and \(m\le2s^2\).
They are nonzero by (1).
Keep \(V_0\) and for each \(j>0\) choose a variable on which the exponents of \(V_j\) and \(V_0\) differ.
This specifies a pair \((p,n)\) and one of the two collections of matchings.

<a id="triples"></a>
### Three-cycles with disjoint neighborhoods

Form the simple undirected graph on the labels using all edges of \(\pi_p,\pi'_p\) for the primes in \(I\), omitting loops and merging parallel edges **only for this graph**.
Its maximum degree is at most \(4|S|\), so a ball of radius two has size at most \(D_0\).
For a chosen prime \(p\) use the labels \(i\) with
\[
          \pi_p(i)\ne\pi'_p(i),\qquad \pi_p(i)\ne i,\quad \pi'_p(i)\ne i .
\]
At most \(2c_*\) discrepancies are discarded by the last two conditions.
By (11)–(12) there are more than \(D_0(6s^2+2u)\) eligible labels.

Choose a triple for each \(j>0\) in succession.
Require its three labels to be eligible for that \(j\)'s prime, to lie in one block and to be at graph distance greater than two from one another and from every previously chosen label.
Fewer than \(6s^2\) labels have already been chosen, so deleting their radius-two balls leaves more than \(2uD_0\) eligible labels.
Greedily choosing labels and deleting their radius-two balls gives at least \(2u+1\) mutually separated ones.
Three must lie in the same block.
Keep just those three and use a pure three-cycle \(\tau_j\in A\) on them.
The closed radius-one neighborhoods of all chosen labels are pairwise disjoint.

<a id="edge"></a>
### A factor whose exponent changes

For a fixed \(j>0\) write \(\tau=\tau_j\), \(T=\operatorname{supp}\tau\), \(V=V_j/V_0\).
For either collection and any pair in \(I\), only the directed edges with source or target in \(T\) can change under \(\tau\).
There are at most six such edges in that permutation.
Consequently \(\tau V/V\) is a product of at most \(24r\) distinct factors \(B(y_v)\) after collecting the factors from both collections and both sides of the quotient, with arbitrary integer exponents.
Every argument still has at most two labels and norm of its exponent vector at most \(2N\).

Take a source \(i\in T\) and let \(k\) be its target in the chosen variable's permutation before applying \(\tau\).
This is an off-diagonal edge with \(k\notin T\).
Its vector, up to overall sign, has absolute entries \(pn\) at \(i\) and \(n\) at \(k\).
The larger entry identifies the source, the smaller one identifies \(n\), their ratio identifies \(p\), and their relative sign identifies the sign of the edge in (4).
Thus an equality such as \(pn=p'n'\) alone cannot identify two factors.
A reversed edge has its larger entry at the other label.
A loop has only one entry and cannot contribute here, even if several loops give identical powers.

At this same \((p,n)\) the other collection has a different target from \(i\).
After applying \(\tau\), an edge from \(i\) to \(k\) would require an original edge from \(\tau^{-1}i\) to \(k\) in one of the two collections, since \(\tau\) fixes \(k\).
This would put two chosen labels at distance at most two through \(k\).
It follows that the exponent of the displayed factor in \(\tau V/V\) is the negative of the chosen nonzero exponent difference in \(V\).
After all other repetitions have been collected the product is nonempty.
By (7) and (2) it cannot be one.
The argument gives the same conclusion for either choice of collection and both signs, regardless of the signs on any other edges.

<a id="elimination"></a>
### Eliminating competing terms

Put \(q_{jk}=\tau_j V_k/V_k\) for \(j>0\).
We have \(q_{j0}\ne q_{jj}\).
The quotient defining \(q_{jk}\) uses only roots in the closed radius-one neighborhood of the \(j\)-th triple, by the changed-edge description.
Thus every \(\tau_l\) with \(l>0\) and \(l\ne j\) fixes \(q_{jk}\).
On \(L\) apply successively the rational linear maps \(z\mapsto\tau_j z-q_{jj}z\) for \(1\le j<m\).
At step \(j\) each surviving summand on \(V_k\) acquires the factor \(q_{jk}-q_{jj}\), since all earlier factors are fixed by \(\tau_j\).
This kills the \(j\)-th term.
The resulting equality
\[
                a_0 V_0\prod_{1\le j<m}(q_{j0}-q_{jj})=0
\]
is impossible, including for the empty product.
This proves the separation assertion.

<a id="degree"></a>
## Counting conjugates of the value of the rational function

For a permutation \(\pi_p\) with \(c_p\) cycles, a permutation commuting with it is determined by the image of one label per cycle.
Its centralizer in the symmetric group therefore has size at most \(g^{c_p}\).
The number of permutations at distance at most \(J_0\) from \(\pi_p\) is at most
\(\sum_{j\le\min(J_0,g)}\binom gj j!\le 2g^{J_0}\) for \(g\ge2\).
For any prescribed image under conjugation the fiber in \(A\) is empty or a coset of the centralizer in \(A\).
A union bound shows that the number of \(\lambda\in A\) failing (12) is at most
\[
                       2|S|g^{J_0+c_*}.                              \tag{13}
\]
By (2), (6) and \(u\ll(\log(3d))^{212}\), we have \(J_0+c_*=o(g)\).
On the other hand
\[
     \log|A|=u\log(b!/2)=g\log b+O(g)=(1+o(1))g\log g ,
\]
using integral comparison for \(\sum_{j\le b}\log j\) and \(\log u=O(\log\log(3d))\).
Hence there exists a \(\lambda\) satisfying (12) at every sufficiently late input.
Separation applied to polynomials in the first list alone gives \(F(Z)H(Z)\ne0\).

If \(\lambda\) fixes \(R(Z)\), then
\[
                F(Z)H(Z')-H(Z)F(Z')=0 .
\]
The corresponding Laurent polynomial in two independent lists is formally nonzero.
Otherwise comparison of coefficients would give \(f_a h_b=h_a f_b\) for every two exponent vectors, forcing proportional coefficient lists and a constant rational function.
It has at most \(2s^2\) terms after collection.
By separation such a \(\lambda\) must fail (12).
Therefore the stabilizer in \(A\) has size at most (13).
The orbit in \(A\) gives the lower bound and the faithful signed permutation action of \(G\) gives the upper bound
\[
 \frac{(b!/2)^u}{2|S|g^{J_0+c_*}}
 \ \le\ [\mathbb Q(R(Z)):\mathbb Q]\ \le\ 2^g g! .                    \tag{14}
\]
Taking logarithms proves (3).
All estimates were for a single record with the specified choices, with the asymptotic conditions used to make (7) exclude relations of length at most \(24r\) and to make (13) small relative to \(|A|\).

<a id="limits"></a>
## Consequences and limits for rational witnesses

If the infimum of positive total logarithmic measures in the [Lehmer question](../tasks/Yin_T_G0002_v1.md#contract) were zero, one could pass to strict records by [C901 v80](Yin_C_G0901_v80.md#records).
Small records are unit minima by integer factorization and the leading and constant terms, and reciprocal by [Smy08, §5.1, (15), reporting Smyth's bound](../audits/literature/Smy08/Yin_U002.md#smy08-u002).
This is the reason for testing the route on these inputs.
At every fixed degree cap, (3) excludes the use of a nonconstant coordinate of the indicated form in the bounded-degree inequality of [Ope26m, 11 December 2026 preprint, Theorem A, pp. 2–4](../audits/literature/Ope26m/Yin_U001.md#ope26m-u001).
That comparison uses only the stated degree restriction.
Neither the proof of that preprint nor an exceptional-set assertion is an input.

The block action and the phase bound concern integral strict records.
The [one-denominator comparisons](Yin_C_G0910_v16.md#filters) need not have the height \(\mu/d\) used in (8) when \(\mu\) denotes their monic archimedean contribution.
Adding a nonempty cyclotomic product loses the record hypothesis.
For instance for a torsion root of order prime to \(p\), a Frobenius lift sends that root to its \(p\)-th power, so the corresponding product in (1) vanishes.
Indeed the quotient of the two roots of unity reduces to one and has order prime to \(p\), forcing equality by the geometric sum.
There is no assertion of nonvanishing for such padded inputs.

The argument does not cover multiple independently chosen lifts for the same prime, an unbounded prime set, unrestricted sums, or rational norms formed by full symmetrization.
In particular it leaves open a construction using the complete resultant or the rational coefficients themselves.
It supplies neither alternative of the unrestricted problem.

## Assessment history

### Decision field-degree-of-matchings

| Field | Value |
| --- | --- |
| date | 2026-12-13T08:12 |
| status | proved |
| reason | A local independence estimate separates the factors changed by disjoint oriented cycles. The resulting bound on the stabilizer gives the claimed logarithmic degree for rational functions in the stated sparsity range. This rules out a bounded degree over a fixed base field for these particular projections. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Matching products](#statement) | (1)–(3), true rational functions after collecting terms, asymptotic parameters, nonvanishing, matching convention and applications. |
| argument | [Coordinates](#matching-products) | One lift per prime, distinct pairs and arbitrary rational coefficients. |
| argument | [Scope](#degree-theorem) | Degree and total measure conventions, joint asymptotics, power and prime windows. |
| argument | [Blocks](#blocks) | Actual Galois action, orientations, signed representatives and residue cycles. |
| argument | [Local factors](#local) | Test vectors and dependence on powers. |
| argument | [Smoothing](#smoothing) | Phase moments and logarithmic error with the full set of embeddings. |
| argument | [Inversion](#inversion) | Truncated divisor sum and small-support independence. |
| argument | [Separation](#separation) | Distinct supports after cross multiplication. |
| argument | [Cycles](#triples) | Availability and disjoint neighborhoods. |
| argument | [Edge](#edge) | Moving a distinguished exponent, loops and collision exclusions. |
| argument | [Elimination](#elimination) | Commuting actions on disjoint factors and surviving monomial. |
| argument | [Degree](#degree) | Hamming exceptions, centralizer size and orbit count. |
| argument | [Limits](#limits) | Fixed base field, ordinary reduction and exclusions. |
| dependency | [Strict records](Yin_C_G0901_v80.md#records) | Conditional selection of unit minima. |
| dependency | [Descent](Yin_C_G0904_v82.md#records) | No torsion quotient on the original input. |
| dependency | [Alternating factors](Yin_C_G0345_v270.md#statement) | Independent actions and relations after omissions. |
| dependency | [Lifts](Yin_C_G0345_v274.md#cycles) | Oriented or even-sign alternatives on actual conjugates. |
| dependency | [Actual modules](Yin_C_G0901_v84.md#modules) | Oriented permutations in the strict-record setting. |
| dependency | [Residue cycles](Yin_C_G0147_v132.md#pullback) | Local-degree fraction at the fixed primes. |
| dependency | [Phase bound](Yin_C_G0345_v114.md#discriminant) | (6) at the degree of the tested character. |
| dependency | [Frobenius](../audits/literature/The26b/Yin_U001.md#the26b-u001) | Existence of a lift also at ramified primes. |
| dependency | [Voutier](../audits/literature/Vou96/Yin_U001.md#height) | Corollary 2 for the inverse-measure range only. |
| dependency | [Smyth](../audits/literature/Smy08/Yin_U002.md#smy08-u002) | Nonreciprocal gap in the application to records. |
| support | [Prior inversion](Yin_C_G0147_v209.md#sizes) | Ray transform and truncation method with the present errors derived here. |
| review | [R1687](../audits/reviews/Yin_R_G1687_v1.md#finding) | Independent whole proof, control inputs, asymptotics and precise comparison to fixed-base bounds. |

## Current assessment

[Selected decision](#decision-field-degree-of-matchings)
