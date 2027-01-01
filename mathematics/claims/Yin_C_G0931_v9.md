---
author: Yin
---

# Reconstruction from prime-by-prime tests of signed cyclic determinants

<a id="origin"></a>
## Which local information must be shared

On 1 January 2027 UTC I developed this test for Sheng Yin under [the individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) of the [common problem](../tasks/Yin_T_G0002_v1.md#contract).
The starting point is [the rational placement](../strategies/Yin_S_G0018.md#rational-grid) in the investigation of the arithmetic tensor curve.
Its [finite contribution](Yin_C_G0931_v6.md#statement) for a primitive polynomial on the negative grid is the normalized log of a determinant, under the stated price hypotheses.
A strategy delegate asked whether one could also match the unit residues of the putative determinants across the primes.
Here I use consecutive lengths and an amount of congruence information linear in the length.
The result below is independent of every price hypothesis.

I use the consecutive determinant method of [Hillar and Levine](../audits/literature/HL04/readme.md#recurrence) and adapt the group algebra argument of [Hillar](../audits/literature/Hil05/readme.md#factors).
The signed grid here gives positive multiplicities of subset products.
The proofs below keep collisions and allow odd-order roots of unity.
For comparison, I located [Perelli and Zannier on recurrences modulo primes, pp. 135–137](https://gdz.sub.uni-goettingen.de/download/pdf/PPN243919689_0348/PPN243919689_0348.pdf#page=140) in a search for growth criteria from modular recurrences.
I use no theorem from that work.
The local tests below may first become available at lengths depending on the prime.

<a id="statement"></a>
## Growth below the congruence threshold

Fix an integer \(d\ge1\).
For each rational prime \(p\) let \(x_{p,1},\ldots,x_{p,d}\) be a multiset in \(\overline{\mathbb F}_p^\times\) stable under inversion and Frobenius.
It need not be the reduction of one global multiset.
Write
\[
                 b_p(m)=\prod_{i=1}^d(1+x_{p,i}^{\,m})\in\mathbb F_p,
                  \qquad m\ge1.
\]
Let \(B_m\) be ordinary integers, nonzero for every sufficiently large \(m\), and set
\[
                       \gamma=\limsup_{m\to\infty}
                                      \frac{\log|B_m|}{m}.
\]
Suppose finite sets of primes \(\mathcal P_m\) are given such that
\[
                 B_m\equiv b_p(m)\pmod p\qquad (p\in\mathcal P_m).      \tag{1}
\]
For some real \(\sigma>\gamma\) assume for every fixed positive integer \(j\) that
\[
       \liminf_{m\to\infty}\frac1m
       \sum_{p\in\mathcal P_m\cap\cdots\cap\mathcal P_{m+j-1}}\log p
                              \ \ge\ \sigma .                         \tag{2}
\]
In particular it suffices to take every prime \(p\le\sigma m\) for each sufficiently large \(m\).
The starting length, the local data and all implied constants can depend on \(d\).
All logarithms are natural.

Then the tail of \(B_m\) is a sum of powers of distinct algebraic units with positive integer multiplicities of total \(2^d\).
There is a monic reciprocal polynomial \(P\in\mathbb Z[X]\) with constant term one, degree at most \(d\) and no root of unity, possibly \(P=1\), such that for every sufficiently large \(m\)
\[
 \boxed{\qquad
       B_m=2^{t(m)}\prod_{P(\alpha)=0}(1+\alpha^m),\qquad
       m(P)=\gamma .\qquad}                                           \tag{3}
\]
Here \(t(m)\) is the number of entries dividing \(m\) in a fixed multiset of \(d-\deg P\) positive odd integers, counted with multiplicity.
The roots in (3) are also counted with multiplicity.
The polynomial and this multiset are unique.
In particular growth of exponent zero forces an eventually periodic sequence of powers of two.
If the sequence is odd on a tail, the extra factor is identically one.

There is also a local obstruction.
If (1) holds for each sufficiently large prime at all sufficiently large lengths for that prime, in addition to (2), there is a fixed finite Galois extension of \(\mathbb Q\) such that at every sufficiently large prime splitting completely in it one has
\[
                        x_{p,i}\in\mathbb F_p^\times
                             \quad (1\le i\le d).                       \tag{4}
\]
Such primes have positive density for fixed data.
For \(x_{p,i}=y_{p,i}^h\) with fixed \(h\) this gives
\(\operatorname{ord}(y_{p,i})\mid h(p-1)\) at those primes.

The strict inequality \(\gamma<\sigma\) is sharp for (1)–(2) alone, already for \(d=2\) and \(\mathcal P_m=\{p:p\le\sigma m\}\).
For every \(\sigma>0\) there are such tests with \(\gamma=\sigma\) for which (4) and even eventual rational linear recurrence fail.
The construction at equality makes no prescription of the full prime factorization of \(B_m\).

<a id="rank"></a>
## Determinants at consecutive lengths

Put \(D=2^d\), and for \(r\ge1\) set
\[
                 H_r(m)=\det(B_{m+i+j})_{0\le i,j<r},
                 \qquad H_0(m)=1.
\]
Fix a real \(\beta\) with \(\gamma<\beta<\sigma\).
For fixed \(r\) on a tail, expansion by permutations gives
\[
           \log |H_r(m)|\le \log(r!)+\beta(rm+r(r-1))                 \tag{5}
\]
whenever the determinant is nonzero.
For every prime common to the \(2r-1\) lengths in this determinant, its matrix has rank at most \(D\) modulo that prime.
Indeed expansion of the local product gives \(D\) terms
\[
             b_p(l)=\sum_{S\subseteq\{1,\ldots,d\}} x_{p,S}^{\,l},
             \qquad x_{p,S}=\prod_{i\in S}x_{p,i}.
\]
Each gives a matrix of rank at most one over the algebraic closure, and extension preserves rank.
This is the positive-sign version of [Hillar and Levine, (4.1), p. 9](../literature/pdf/HL04--arxiv-v4.pdf#page=9).

For \(r>D\) it follows that \(p^{r-D}\mid H_r(m)\).
For example permute a basis of the reduced rows to the front and subtract integral lifts of their linear combinations from the other rows.
Each remaining row has every entry divisible by \(p\).
Thus the lower limit of \(m^{-1}\log|H_r(m)|\) along nonzero determinants is at least \((r-D)\sigma\) if there are infinitely many, by (2).
Choose \(r\) so large that \((r-D)\sigma>r\beta\).
This contradicts (5).
Consequently \(H_r(m)=0\) for all sufficiently large \(m\).
Taking a large multiple of the local rank in this argument avoids any factor \(2^d\) in the required ratio of congruence mass to growth.

For the special choice \(p\le\sigma m\), the common set contains all primes through \(\sigma m\).
We use \(\sum_{p\le x}\log p\sim x\).
Indeed the [counting theorem in KW22](../audits/literature/KW22/Yin_U001.md#kw22-u001) in the trivial extension gives \(\pi(x)\sim x/\log x\) by the elementary asymptotic for the logarithmic integral.
Bounding the sum above by \(\pi(x)\log x\) and below by the primes in \([x^{1-\varepsilon},x]\) times \((1-\varepsilon)\log x\), then taking \(\varepsilon\) to zero proves this form.

<a id="recurrence"></a>
## Integral recurrence on a tail

I give the tail argument explicitly in the convention of [Hillar and Levine, Theorem 1.8 and (2.8)](../audits/literature/HL04/readme.md#recurrence).
Choose the least \(l\ge1\) with \(H_{l+1}\) eventually zero, using that \(H_1(m)=B_m\) is eventually nonzero.
The identity
\[
 H_{l+1}(m)H_{l-1}(m+2)
       =H_l(m)H_l(m+2)-H_l(m+1)^2                                  \tag{6}
\]
follows by eliminating the middle \(l-1\) rows and columns when the middle square is invertible.
Indeed each bordering minor is the middle determinant times the corresponding entry of the two by two Schur complement, with sign \((-1)^{l-1}\) on each off-diagonal border from reordering.
The identity in the singular case follows by adding a variable times the identity on the middle square, proving the polynomial identity there and setting the variable to zero.
For \(l=1\) it is the ordinary two by two formula.
By (6) a zero \(H_l(m)\) on that tail would force zeros at all later positions, contrary to minimality.
Hence \(H_l(m)\ne0\) throughout a tail.

For each such \(m\), solve for the last column of the order \(l+1\) square as a combination of the preceding \(l\) columns, using its first \(l\) rows.
The determinant zero gives the same relation on the last row as well.
The shared \(l\) rows with the next square have determinant \(H_l(m+1)\ne0\) on those columns.
Thus the coefficients are constant, giving a monic rational recurrence of order \(l\).
Its constant term is nonzero since the last \(l\) columns on the first \(l\) rows are also independent.

Set \(v_m=(B_m,\ldots,B_{m+l-1})^{\mathsf T}\).
The rational companion map sending \(v_m\) to \(v_{m+1}\) preserves the subgroup of \(\mathbb Z^l\) generated by the \(v_m\) on this tail.
The subgroup has full rank by the determinants.
It has an integral basis, as one sees inductively by choosing a generator for the image in the first coordinate, lifting it and adjoining a basis for the kernel there.
The companion map in this basis is integral.
Hence its monic characteristic polynomial \(f\), the degree \(l\) recurrence polynomial, has integer coefficients.

<a id="lifting"></a>
## Lifting one common system of subset products

Fix \(m_0\) at the start of a tail where the recurrence holds and \(H_l(m_0)\ne0\).
Consider primes \(p>D\) avoiding \(f(0)H_l(m_0)\) and for which there is a common block of at least \(l+D\) consecutive tests starting at some \(m\ge m_0\).
There are infinitely many such primes by (2) at this one length of block.
The argument below applies to each of them.

Over \(\overline{\mathbb F}_p\) let \(z_1,\ldots,z_e\) be the distinct subset products of the given \(x_{p,i}\).
All are nonzero and their multiplicities are positive integers at most \(D<p\).
The polynomial \(f_p^*(X)=\prod_{j=1}^e(X-z_j)\) annihilates the local sequence under forward shift.
The difference of the two sequences modulo \(p\) is annihilated on the tail by \(f f_p^*\), of degree at most \(l+D\) with nonzero constant term modulo \(p\).
The block of zeros therefore propagates both forward and back to \(m_0\).
In particular \(e\ge l\), since a sum of \(e\) powers has Hankel rank at most \(e\), whereas \(H_l(m_0)\) is a unit.
Also \(f\) annihilates the local sequence.
Applying it and taking the first \(e\) equations from \(m_0\) on gives a Vandermonde system for the multiplicities times \(z_j^{m_0}f(z_j)\).
The determinant is nonzero and hence every \(f(z_j)\) vanishes modulo \(p\).
We have proved
\[
                        e=l,\qquad f\bmod p=f_p^*.                    \tag{7}
\]
In particular \(f\) is squarefree in characteristic zero and \(l\le D\).
For instance a repeated factor would make the discriminant identically zero, contrary to (7).

Let \(K\) be a splitting field of \(f\), and write its roots as \(\xi_1,\ldots,\xi_l\).
They are algebraic integers.
For each prime just considered reduce at any prime of \(\mathcal O_K\) above it and embed the residue field in \(\overline{\mathbb F}_p\), using [lying over](../audits/literature/The26b/Yin_U002.md#the26b-u002).
By (7) the reductions of the \(\xi_j\) are distinct and are precisely the \(z_j\).
Label each subset \(S\) of \(\{1,\ldots,d\}\) by the unique index \(j(S)\) whose \(\xi_j\) reduces to \(x_{p,S}\).
This map of subsets is onto.
Also choose a permutation pairing the list of \(x_{p,i}\) with the list of their inverses.
Pass to an infinite set of distinct primes with the same map \(j\) and the same permutation.

Put \(y_i=\xi_{j(\{i\})}\).
The identities
\[
             \prod_{i\in S}y_i=\xi_{j(S)},\qquad
             \{y_i:1\le i\le d\}=\{y_i^{-1}:1\le i\le d\}              \tag{8}
\]
hold in \(K\), the second as multisets.
Indeed for the second take the chosen permutation and clear inverses by multiplication.
Each difference of algebraic integers vanishes modulo primes above infinitely many rational primes.
A nonzero algebraic integer cannot do so, since its minimal polynomial has nonzero integer constant coefficient, which would then be divisible by all those primes.
In particular the \(y_i\) and thus all the \(\xi_j\) are units.
For each fixed \(m\ge m_0\) the same reasoning, using the propagation back to \(m_0\), gives
\[
        B_m=\prod_i(1+y_i^m)=\sum_{j=1}^l a_j\xi_j^m,\qquad
        a_j=\#\{S:j(S)=j\}>0,\quad\sum a_j=D .                        \tag{9}
\]
The same infinite set of primes works for each \(m\).
Since \(B_m\ne0\) eventually, no \(y_i\) can be a root of unity of even order.

For (4) take this field \(K\).
At every sufficiently large prime splitting completely in \(K\) for which the stated tail tests hold, (7) forces every subset product, including every singleton, to lie in the prime field.
The positive density follows from [KW22](../audits/literature/KW22/Yin_U001.md#kw22-u001) applied to the identity class in this fixed field.
There is no uniform bound here for the first such prime as the data vary.

<a id="rigidity"></a>
## Positive binomials and odd torsion

We show that the non-torsion part of the list in (9) is determined as a multiset by the tail.
Consider any two inverse-stable lists with the same tail of products, having nonzero entries and no torsion of even order.
Each gives a finite sum of powers.
Subtract these sums and group equal bases.
Taking consecutive equations beginning anywhere on their common tail gives an invertible Vandermonde system on the distinct nonzero bases.
Thus the two multisets of subset products agree, with multiplicity.

Let \(\Gamma\) be the multiplicative group generated by both lists and write \([x]\) for its basis symbols in \(\mathbb Q[\Gamma]\), with \([x][y]=[xy]\).
The equality just proved says that the products of \(1+[y_i]\) agree in this group algebra.
Following the grading in [Hillar, Lemmas 2.6–2.8](../literature/pdf/Hil05--author.pdf#page=8), take a homomorphism \(\lambda:\Gamma\to\mathbb Z\) nonzero on every non-torsion entry of either list.
Indeed present the finitely generated group as a quotient of a finite-rank free abelian group.
In the rational vector space quotient by the span of the relations, precisely the torsion classes map to zero, by clearing denominators.
Choose a rational linear functional nonzero on the finitely many nonzero images and clear denominators on the generators.
Such a functional exists by testing the coefficient vectors \(1,t,t^2,\ldots\) in a basis at an integer \(t\) outside finitely many polynomial zero sets.
If both lists consist entirely of torsion this part is empty.

Each factor for a torsion element of odd order \(r\) is invertible, since
\[
                (1+[y])\sum_{j=0}^{r-1}(-[y])^j=2 .
\]
For a factor of negative degree replace \(1+[y]\) by \([y]\,(1+[y^{-1}])\).
After replacement the entire term of lowest degree in the product is the product of the torsion factors times the extracted monomial.
It is invertible in the group algebra and is uniquely read off from the product.
Divide it out.
All remaining binomials have positive degree in their nonconstant term.
Their smallest positive degree component records exactly the elements at that degree, with multiplicities, since two positive terms have strictly larger total degree than the minimum.
The corresponding common factors can be canceled.
Indeed multiplication by \(1+[y]\) with \(\lambda(y)>0\) preserves the lowest homogeneous component of any nonzero finite sum.
It therefore has zero kernel.
Induction recovers the full list after orientation by positive degree.
Inversion stability implies that each positive representative occurs there twice as often as it did in the original list, with the same original multiplicity for its inverse.
This proves the assertion without division by a possible zero divisor of even torsion.

Apply this conclusion to the list (8) and each Galois conjugate.
Their products agree in (9) since \(B_m\) is rational.
The non-torsion entries therefore form a Galois-stable multiset.
Their monic polynomial \(P\) has rational algebraic integer coefficients and hence belongs to \(\mathbb Z[X]\).
It is a product of reciprocal pairs with constant term one, proving the required normalization.
It has no root of unity.

<a id="growth"></a>
## The remaining factor and the growth exponent

For sufficiently large \(m\) divide (9) by the product over \(P\).
The remaining product over torsion entries is rational.
Each entry with \(y_i^m=1\) contributes two.
If \(z=y_i^m\) has odd order \(r>1\), then \(1+z\) is an algebraic unit.
Indeed for \(a=(r+1)/2\) one has \(z^{2a}=z\), so
\((1+z)\sum_{j=0}^{a-1}z^{2j}=1\).
The remaining product of units is a positive rational unit by inversion symmetry, hence one.
This gives \(2^{t(m)}\) in (3).

For uniqueness even among arbitrary decompositions of the form (3), a positive periodic multiplier need not first be exhibited as a product of torsion binomials.
For a common period \(a\) it is a linear combination of the sequences \(\zeta^{jm}\), \(0\le j<a\), for \(\zeta\) a primitive \(a\)-th root.
This follows by inverting the Vandermonde matrix on one period.
Work in the complex group algebra adjoining this root to the group generated by the two lists.
The corresponding group algebra element has degree zero for the grading above and is invertible, since the reciprocal periodic function has the same type of expansion and multiplication corresponds to pointwise multiplication of the sequences.
Equality of the two tail expressions implies equality of their group algebra expressions by the same Vandermonde test.
Division by the lowest homogeneous component therefore removes these periodic factors as well, proving uniqueness of the non-torsion polynomial.
The multiplicity of each order is determined by the resulting periodic count.
To see this for two proposed multisets, use a common multiple of their periods to extend the equality from the tail to all positive integers.
At each successive integer subtract the already known counts for its proper divisors.
This proves uniqueness.

Finally, (9) gives
\[
        \gamma=\log\max_j|\xi_j|
               =\sum_i\log\max(1,|y_i|)=m(P).                         \tag{10}
\]
For the first equality the upper bound follows by the triangle inequality.
For the reverse use the fixed inverse Vandermonde matrix on \(\xi_1,\ldots,\xi_l\).
Each \(a_j\xi_j^m\) is a fixed linear combination of \(B_m,\ldots,B_{m+l-1}\), proving the reverse exponential bound.
The second equality follows because every subset product occurs, so one can take precisely the factors of modulus greater than one.
The last equality uses the [one-variable formula](../audits/literature/Den09/Yin_U001.md#root-formula-scope) with [Hay59 at the boundary](../audits/literature/Hay59/Yin_U001.md#hay59-u001), in the [probability integral convention](../audits/literature/Den09/Yin_U001.md#mahler-measure).
If \(\gamma=0\) all \(y_i\) have modulus one by inversion.
Then (9) is bounded and the integral recurrence with nonzero constant term is eventually periodic, since there are finitely many states.
Comparing (9) with its translate by a period and using the same Vandermonde argument shows that every \(\xi_j\) is a root of unity.
Thus \(P=1\).

<a id="threshold"></a>
## A test at equality

For each odd \(p\) take the two entries \(x_p,x_p^{-1}\) with \(x_p^{p+1}=1\) and \(x_p\notin\mathbb F_p\).
There are \(p+1\) distinct roots in the algebraic closure, of which at most two are in the prime field since there \(x_p^p=x_p\).
Frobenius exchanges the two chosen entries.
At two take both entries one.
Use \(\mathcal P_m=\{p:p\le\sigma m\}\) and put \(M_m=\prod_{p\in\mathcal P_m}p\).
The Chinese remainder theorem gives exactly one integer \(B_m\in[M_m,2M_m)\) with (1).
The empty product is one.
Thus \(\gamma=\sigma\) by the prime sum estimate, and (4) fails.

In fact if a nontrivial rational linear recurrence held on a tail, clear its denominators and take a splitting field of its nonzero characteristic polynomial.
For any sufficiently large completely split prime, that polynomial reduces to a nonzero polynomial splitting into linear factors over \(\mathbb F_p\).
This follows by excluding the prime divisors of the leading coefficient and of denominators of the roots.
Such primes exist by the same fixed-field density theorem.
At this prime, (1) holds on a tail.
The Vandermonde test of (7) now forces the reduced polynomial to vanish at each subset product, because all multiplicities are at most \(4<p\).
This includes the entry \(x_p\), a contradiction.
This example tests local congruences, allowing extra prime factors and arbitrary multiplicities in the chosen integers.
It is not a family of actual cyclic resultants.

<a id="application"></a>
## Consequences for the original problem

In a formal test using the negative grids of lengths \(hm\) for a fixed \(h\) and all sufficiently large \(m\), take local reciprocal degree \(d\) polynomials with nonzero constant term.
Use their reduced roots \(y_{p,i}\) with multiplicity.
Then \(x_{p,i}=y_{p,i}^{h}\) gives the local determinants \(\prod_i(1+y_{p,i}^{hm})\).
If \(h\) is even and the roots come from an actual monic reciprocal integer polynomial without torsion roots, the resulting integer is positive.
Real roots contribute positive factors, and conjugate nonreal factors give positive squared moduli.
For these inputs the absolute determinant in [C931 v6, (3)](Yin_C_G0931_v6.md#statement) agrees with the signed product when \(hm>d\).
For \(h=1\) a possible sign on odd lengths must be retained for (1).

Suppose the formal positive integers on this progression satisfy
\(\log B_m\le\lambda hm+o(m)\) for some \(\lambda<c\), and the actual congruences (1) are imposed through every prime \(p\le c h m\), with \(c>0\) fixed.
Then (2) holds with \(\sigma=ch\).
The conclusion reconstructs the non-torsion polynomial for the powered labels, with total logarithmic measure at most \(h\lambda\).
It does not undo the \(h\)-th power in the field of definition.
In particular a prescription requiring at every sufficiently large prime some \(y_{p,i}\) of order greater than \(h(p-1)\) cannot pass those joint tests.
This distinguishes a full progression from testing only powers of two.
The latter does not supply the consecutive lengths in (2).

The following formulation has exactly the force of the unrestricted task.
Allow all finite \(d\) and all data above with \(\mathcal P_m\) containing all primes through \(m\) for large \(m\).
There is an absolute gap above zero for the exponents \(\gamma\) if and only if there is an absolute gap above zero for total logarithmic Mahler measure of nonzero integer polynomials.
Indeed any sequence of positive exponents tending to zero eventually satisfies (2) with \(\sigma=1\), so (3) gives actual monic reciprocal polynomials of positive total measure tending to zero.
Conversely take the [strict records of C933 v35](Yin_C_G0933_v35.md#records) supplied by failure of the original gap.
They are eventually monic reciprocal units without torsion roots, of total measure decreasing to zero.
At every prime use the reductions of their roots, and at every length use the actual integer product with the positive sign in each factor.
It is nonzero and integral by symmetry, and reduction gives (1).
The expansion and Vandermonde argument of (9)–(10) give the original measure as growth exponent.
One can also use only positive integers \(B_m\) in this equivalence by squaring every root first, which doubles the exponent and keeps it positive and tending to zero.
These two directions retain the unrestricted degree and the original leading coefficient issue through the strict record reduction.

This theorem enforces global integrality in the indicated congruence regime.
It does not bound the positive measures of the reconstructed polynomials away from zero.
It gives no existence of subcritical data of small positive exponent except through an actual construction or the conditional direction just proved.

## Assessment history

### Decision consecutive-congruence-reconstruction

| Field | Value |
| --- | --- |
| date | 2027-01-01T05:41 |
| status | proved |
| reason | I accept (1) through (10), the endpoint counterexample and the gap equivalence after R3181 and R3182. The rank defect contributes its full multiplicity to divisibility of a large determinant. This forces an exact integral recurrence and permits lifting from the same infinite set of primes. The positive factor argument separates the non-torsion sublist despite collisions. As R3182 observes, the conditional remark about an odd tail is vacuous for positive list size because the reduced units at two have finite order and all return to one at common multiples. The theorem supplies a common integral object without a lower bound for its positive growth. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C931 v9](#statement) | Global reconstruction from sufficiently many prime congruences on common consecutive lengths, with sharp failure at equality. |
| argument | [Large determinants](#rank) | The required common prime mass and rank deficiency at every tested prime. |
| argument | [Tail recurrence](#recurrence) | Consecutive minors and an integral companion on the subgroup of states. |
| argument | [Power sums](#lifting) | Propagation at a prime and simultaneous lifting of the subset identities. |
| argument | [Group algebra](#rigidity) | Recovery of the inverse-stable non-torsion sublist by a grading. |
| argument | [Growth and uniqueness](#growth) | Odd torsion, positive periodic factors and the total logarithmic measure. |
| argument | [Failure at equality](#threshold) | A positive integer sequence with no rational recurrence on a tail. |
| argument | [Original degree scope](#application) | Fixed-power limitations and both implications for the full task. |
| dependency | [KW22](../audits/literature/KW22/Yin_U001.md#kw22-u001) | The trivial field prime estimate and splitting in a fixed Galois field. |
| dependency | [The26b U002](../audits/literature/The26b/Yin_U002.md#the26b-u002) | Reduction at a prime over each given rational prime. |
| dependency | [C933 v35](Yin_C_G0933_v35.md#records) | Strict record reduction including the original leading coefficient. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#mahler-measure) | The integral normalization. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#root-formula-scope) | The one-variable root formula. |
| dependency | [Hay59](../audits/literature/Hay59/Yin_U001.md#hay59-u001) | The centered formula and boundary term. |
| support | [HL04](../audits/literature/HL04/readme.md#recurrence) | Consecutive determinants and expansion into subset products. |
| support | [Hil05](../audits/literature/Hil05/readme.md#factors) | The grading and binomial argument adapted to positive signs and odd torsion. |
| support | [C931 v6](Yin_C_G0931_v6.md#statement) | Interpretation of the determinant in the signed grid test. |
| review | [R3181](../audits/reviews/Yin_R_G3181_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |
| review | [R3182](../audits/reviews/Yin_R_G3182_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |

## Current assessment

[Selected decision](#decision-consecutive-congruence-reconstruction)
