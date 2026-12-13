---
author: Yin
---

# Interpolation on ordered distinct block labels

<a id="statement"></a>
## Independent block parities and the first missing tensor degree

This proof draft is a project deduction developed by a research delegate for Yin on 2026-12-13 UTC for the [unrestricted Lehmer problem](../tasks/Yin_T_G0002_v1.md#contract).
The [weighted estimate](Yin_C_G0930_v6.md#statement) can be used even when the number of old block assignments is factorial.
The main step is to describe the entire annihilator at the first positive stratum, since one separating column alone need not account for all its new rank.

Use the [two full orbits](Yin_C_G0930_v6.md#data) in the independent inversion case and the [group \(P\) on the \(u\) blocks and parity kernel \(D\)](Yin_C_G0930_v6.md#characters).
Write \(D_{\rm ev}=\{e\in\mathbb F_2^u:\sum_i e_i=0\}\).
Use \(a_i,v_i(q),v'_i(q),r_q\) for the [paired coefficient vectors, tensor powers and ranks](Yin_C_G0930_v7.md#statement), allowing \(v_i(0)=1\) and \(r_0=1\).

**Claim.**
The full quotient satisfies \(\mathcal D_+/r=o(d)\) whenever \(r>0\) in each of the following ranges.

* \(P\supseteq A_u,\ D=\mathbb F_2^u,\ |m|>1\), with arbitrary fixed \(K\ge2\).
* \(P\supseteq A_u\) and \(r_1\) bounded, with arbitrary \(D\), fixed \(K\ge2\) and \(1\le |m|\le M\).
* \(K=2,\ D\supseteq D_{\rm ev}\), with arbitrary \(P\) and \(1\le |m|\le M\).

The argument for bounded rank also gives the conclusion at \(K=2\) for arbitrary \(D\) when \(P\supseteq A_u\).
When \(u\) is bounded the [small group bound](Yin_C_G0930_v6.md#characters) suffices throughout, so in the arguments requiring large \(u\) we may work along subsequences with \(u\to\infty\).

<a id="signed"></a>
## A presentation by paired coefficients and the two spin products

Use \(U_i,V_i\) from [C930 v7, paired coefficients](Yin_C_G0930_v7.md#coordinates) in a fixed orientation and with chosen square roots.
Both are nonzero.
Let \(w_{t,e}(i)\) denote the local row in the character \(e=0,1\) at unused width \(t\), using the following presentation.
\[
\begin{array}{c|cc}
 t & e=0 & e=1\\ \hline
 0&1&\text{absent}\\
 2q,\ q\ge1 &v_i(q)&U_iV_i\,v_i(q-1)\\
 2q+1,\ q\ge0&U_i\,v_i(q)&V_i\,v_i(q)
\end{array}                                                        \tag{1}
\]
Use primes for the same columns on powered data, starting with the tuple \(x^m\).
Transporting by an inversion of odd parity negates just the second part, up to a common sign.
Every column in (1) is obtained from the invariant columns by expansion, using the endpoint equations to recover missing paired coefficients and clearing a common power of four per width.
Conversely expand \(S_\pm=(U\pm V)/2\), extract the indicated factors according to parity and replace every remaining \(U^2,V^2\) by its linear form on \(a_i\).
Pad by the leading coefficient one.
These are identities of invariant polynomials in the centered box, so the two substitutions give the same span before evaluation, including all columns for repeated symmetric tensor entries.
They cost at most \(O_K(\log(3b))\) in log column sum per block.
In (1) we suppress the common clearing factor, which can be restored throughout as in the [integral presentation rule](Yin_C_G0930_v6.md#presentation).

At \(K=2\) there is one coordinate per mask on the blocks of positive unused width.
If \(D\supseteq D_{\rm ev}\), a character class contains at most two masks since the only vectors orthogonal to the even masks are zero and the all-one vector.
Thus the [refined old rank](Yin_C_G0930_v6.md#characters) is at most \(2k_{\mathbf t}\) in each pattern, proving the third assertion.
In particular, for a Salem record complex conjugation flips all inverse pairs except one.
The [conjugate masks of C383](Yin_C_G0383_v1.md#salem-kernel-class-population) generate all even masks on the \(g\) pairs, which map onto \(D_{\rm ev}\) by taking the parity in each block.
This use requires no large permutation action on the blocks.

<a id="lifts"></a>
## Pure alternating permutations of the blocks

Suppose \(P\supseteq A_u\) and \(u\ge9\).
If \(D\) contains a nonconstant vector, subtract its image under a suitable three-cycle to get a double flip and conjugate to obtain \(D_{\rm ev}\).
The fourth power of a lift of a three-cycle still projects to that cycle and acts trivially outside its support.
Its order is three, so the product of its signs on the triple is \(+1\).
Correct these signs by an even mask.
This realizes pure \(A_u\) in the block and parity image.

Otherwise \(D\) consists of constant vectors.
The [supported-cycle proof of C345 v274](Yin_C_G0345_v274.md#cycles) applies to these \(u\) signed letters.
Indeed the fourth-power lift is unique on its triple, since the difference of two supported lifts is a constant mask supported on three positions.
For triples \((1\,2\,i),(1\,2\,l)\) with \(i\ne l\), the square of the product of their supported lifts is a constant mask supported on four positions and hence trivial.
Following the image of \(1\) in this square shows that the signs on \(1\to2\) agree for all these lifts.
Orient \(2\) by that transport from \(1\), and each \(i\) by transport from \(2\).
Every generating cycle now has positive signs, since each has order three.
The required orientation change on the block parities can be made by reversing one representative in each affected block.
In the original box this reverses the order of the \(K\) columns at that coordinate and scales each row by a unit, in both full orbits.
It preserves the quotient ideal.

<a id="gram"></a>
## Small integral columns for bounded local ranks

At each unused width let \(l_t\) be the dimension of the span of all local old rows, allowing both parities in (1).
It is bounded in terms of \(K,r_1\) by tensoring the space of the \(a_i\) and using the direct sum in (1).
For \(K=2\) it is at most two without any assumption on \(r_1\).
Suppose the \(l_t\) are bounded.

Select \(l_t\) coordinates giving an isomorphism on this local row span, the same selection for every position of the same width.
Each omitted coordinate is expressed on that span by Cramer's rule using \(l_t\) independent local rows.
After clearing its determinant this gives an integral local annihilator with mean log sup norm \(d^{1/2+o(1)}\) by [C930 v6, old heights](Yin_C_G0930_v6.md#heights).
Use these annihilators in one position and arbitrary coordinate columns elsewhere.
Modulo their field span each column reduces to a combination of the selected tensor coordinates, by successive substitution.
It remains to span the kernel on those coordinates.

Take a normal number field and fix a complex embedding to define adjoints.
Keep one compressed integral row for each realized block permutation and sign mask.
All other lifts differ at most by common signs in the fixed pattern.
By [pure lifts](#lifts), permuting positions by any even permutation preserving the widths takes each row into the old span.
Replace each retained row by the list of all its translates under these permutations, including the identity once and retaining multiplicities.
Let \(G\) be the sum of the row Gram matrices \(z^*z\) in the resulting list.
The list has length at most \(2^u(u!)^2\).
The matrix is positive semidefinite at the chosen embedding, with kernel exactly the compressed old kernel, and commutes with the even permutations preserving widths.

An operator commuting with this permutation action is constant on the orbits of ordered pairs of coordinate words.
There are at most \(2(u+1)^{\sum_t l_t^2}\) such orbits, by counting pairs of letters of each width and allowing the index two restriction.
Consequently the powers of \(G\), including the identity, are linearly dependent by that degree, so there are at most that many distinct eigenvalues.
Take
\[
                        Q(X)=\prod_{\lambda\ne0}(X-\lambda)
\]
over the distinct nonzero eigenvalues, enlarging the field if needed.
All entries of \(Q(G)\) are integral because the eigenvalues are algebraic integers.
Its columns span the desired kernel by diagonalization at the chosen embedding, with \(Q(0)\ne0\).

At every embedding the absolute values of the conjugate eigenvalues are at most the maximum absolute row sum of the conjugate matrix, by the eigenvector equation.
The mean log of this norm with a lower cutoff of one is at most \(d^{1/2+o(1)}\).
Indeed the compressed dimension and the row list have logarithms \(O(u\log(3u))\) for the fixed width and local rank bound, and the old maximum estimate applies both to \(z\) and to its complex conjugate by reindexing embeddings.
Positivity at the other embeddings is unnecessary.
At each embedding the maximum absolute row sum of each conjugate factor \(G-\lambda I\) is at most twice that of the conjugate of \(G\).
Submultiplicativity gives the same order of height bound for \(Q(G)\), since its degree is polynomial in \(u\).
Lift the columns by inserting zeros in the omitted coordinates and include the local annihilators.
This proves the [small-column condition of C930 v6](Yin_C_G0930_v6.md#statement) for every stratum and gives the bounded-rank assertion.

<a id="interpolation"></a>
## The first annihilator on ordered distinct labels

Let \(v_1,\ldots,v_u\) span a space \(W\) of dimension \(R\ge2\) in characteristic zero and suppose every \(R\) of the vectors are independent.
For \(s\le u-R+1\), the tensors \(v_{i_1}\otimes\cdots\otimes v_{i_s}\) with distinct indices span \(W^{\otimes s}\).
In fact after fixing any \(s-1\) distinct indices the remaining vectors span \(W\), and one can fill the last position and continue inductively.
The same reasoning works for different lists on the same labels at different positions if, in the chosen order, the list at position \(l\) has rank \(R_l\le u-l+1\) and any \(R_l\) of its vectors are independent.
The empty tensor has dimension one.

At \(s=u-R+2\), for each set \(H\) of \(R-1\) labels let \(\ell_H\) be a nonzero form on \(W\) killing their span.
The full annihilator of the ordered distinct tensors in \((W^*)^{\otimes s}\) is
\[
                 \operatorname{span}\{\ell_H^{\otimes s}:|H|=R-1\}.       \tag{2}
\]
Indeed each such power vanishes since its nonzero support has size \(s-1\).
Conversely fix \(s-2\) distinct labels in all but two slots of an annihilator.
The remaining \(R\) vectors form a basis, and the bilinear form on them vanishes off the diagonal, so is symmetric.
The fixed tensors of length \(s-2\) span, proving symmetry in the chosen two slots and thus in all slots.
On any \(s-1\) distinct labels the last-slot form must be a multiple of \(\ell_H\) for the complementary set \(H\).
Only the power for that \(H\) has a nonzero such contraction, and its multiple is nonzero.
Subtract multiples of the powers to cancel all these contractions.
The length-\((s-1)\) spanning assertion makes the remainder zero.

For comparison, the powers of the hyperplane forms have the exponents of the external zonotopal generators in [Gleb Nenashev, *Classification of external Zonotopal algebras*, Electronic Journal of Combinatorics 26(1) (2019), P1.32, p. 2](https://www.combinatorics.org/ojs/index.php/eljc/article/download/v6i1p32/pdf/#page=2).
There the matrix is real and the exponent is the support size plus one.
The argument above supplies (2) directly for ordered tensors over the present field.

For the lists \(v_i(q)\) in (1), the required independence holds when \(P\supseteq A_u\) and \(u\ge3\).
A nonzero minor on some \(r_q\) labels is carried by field automorphisms to one on every set of that size, by subset transitivity.
The same reasoning applies to lists of projective rows transported by the block group.
To realize (2) integrally in the ambient coordinates, select \(R\) coordinates as in [the compression argument](#gram), now allowing \(R\le u\).
Use the local annihilators for omitted coordinates and take the signed maximal minors of the \((R-1)\)-by-\(R\) matrices on the labels \(H\) as coefficients of \(\ell_H\).
These minors have height at most \(d^{1/2+o(1)}\) by the old maximum bound and \(R\le u\).
Taking the \(s\)-fold tensor power costs a factor at most \(u\) in logarithmic height.
This gives integral spanning columns of height \(d^{1/2+o(1)}\) for the full old annihilator in the ambient tensor space.

<a id="thresholds"></a>
## Comparing mixed degrees with the pure thresholds

It remains to prove the first assertion for \(K\ge3\).
For \(K=2\) it already follows from the character count.
We may take \(r_1\ge5\), since [bounded local ranks](#gram) cover the other inputs.
Write \(Q_0=\lfloor j/2\rfloor\).
If \(v'_i(q)\) leaves the span of the \(v_i(q)\) for any \(1\le q\le Q_0\), use the [one-block test](Yin_C_G0930_v7.md#statement).
Assume henceforth all these local inclusions.
Since contraction with the leading coefficient removes a tensor factor, \(r_q\ge r_1\) for \(q\ge1\).
Set
\[
               s_q=u-r_q+2\le u-3,\qquad
               C_q=s_q c_{2q},\qquad c_t=\log(K/(K-t)).
\]
Each pure pattern with \(s_q\) active positions of width \(2q\) and the other widths zero has positive rank.
Indeed the [hyperplane argument of C930 v7](Yin_C_G0930_v7.md#flats) uses \(h+1=s_q\) since any \(r_q\) old vectors are independent, and the positions can be chosen arbitrarily by extending an injection to an even permutation using two spare positions.

First discard patterns with at least \(u-2\) widths of size at least two.
Their cost is at least \(C_1+c_2\), so the [exponential comparison of C930 v6](Yin_C_G0930_v6.md#first) applies.
The remaining patterns have at least three positions of width zero or one.

Assume each mask is a separate character on the active positions.
This holds for \(D=\mathbb F_2^u\) and also for \(D\supseteq D_{\rm ev}\) if any width is zero.
In a fixed mask the effective degree at a position is the tensor exponent in (1).
All other factors are nonzero scalars and can be dropped for field span calculations.
After omitting the effective degree zero positions, the assignments run through every ordered injection, again by the spare positions.
If the mixed spanning criterion in [the interpolation argument](#interpolation) holds in order of decreasing rank, the powered span is contained in the old one by the local inclusions.

Otherwise let \(l\) be a failing position, so the first \(l\) ranks are all at least \(u-l+2\).
Take the smallest effective degree \(q\) among those positions.
Its rank is at least \(u-l+2\), hence \(l\ge s_q\), and every one of those \(l\) widths is at least \(2q\).
The full pattern therefore costs at least \(C_q\).
Unless it has exactly \(s_q\) widths \(2q\) and every other width zero, its cost exceeds \(C_q\) by at least
\[
                   \eta_K=\min_{1\le t\le j}(c_t-c_{t-1})>0 .
\]
In the equality case every one of those effective degrees equals \(q\).
The annihilator is covered by (2), including its ambient local relations.

Thus for each pattern with positive rank, either a cheaper positive pattern gives a fixed saving or all its positive character components have integral spanning columns as in (2).
For the latter use columns supported on each component separately, since the old and powered row spans both split.
Together their evaluations span the kernel image even if other components have zero gain.
Equation (1) of [C930 v6](Yin_C_G0930_v6.md#statement) now gives the claimed sublinear bound for full \(D\).
The same reasoning bounds the contribution of the patterns with a zero width for \(D\supseteq D_{\rm ev}\).
With only even masks and all widths positive, two complementary masks can share a character.
Their relative scalar can affect the quotient, so separate spanning assertions for those masks alone do not settle that case.

## Assessment history

### Decision ordered-block-interpolation

| Field | Value |
| --- | --- |
| date | 2026-12-13T11:01 |
| status | proved |
| reason | Adopt the full quotient bounds at positive new rank in the three stated ranges and the additional width two case. The annihilator calculation controls the entire first positive stratum. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Ordered block labels](#statement) | Conditional full quotient bounds for the stated actions, widths, powers and ranks. |
| argument | [Coordinates](#signed) | Paired rows with both parities. |
| argument | [Lifts](#lifts) | Supported pure permutations. |
| argument | [Bounded ranks](#gram) | Simultaneous compression and integral columns. |
| argument | [Annihilator](#interpolation) | Ordered injections and the first missing degree, including the comparison to Nen19. |
| argument | [Thresholds](#thresholds) | Mixed degrees and weight allocation. |
| dependency | [Full old orbit](Yin_C_G0930_v6.md#statement) | Weighted estimate and small columns. |
| dependency | [Character ranks](Yin_C_G0930_v6.md#characters) | Small groups and parity classes. |
| dependency | [Dominant patterns](Yin_C_G0930_v6.md#first) | Exponential cost comparison. |
| dependency | [One block](Yin_C_G0930_v7.md#statement) | Paired coordinates and detection of a missing local direction. |
| dependency | [Local flats](Yin_C_G0930_v7.md#flats) | Hyperplanes containing selected labels. |
| dependency | [Cycles](Yin_C_G0345_v274.md#cycles) | Supported lifts in the stated action. |
| support | [Kernel masks](Yin_C_G0383_v1.md#salem-kernel-class-population) | Comparison with the conjugate-mask construction. |
| review | [R1717](../audits/reviews/Yin_R_G1717_v1.md#finding) | Independent whole proof, dependencies and range of applicability. |

## Current assessment

[Selected decision](#decision-ordered-block-interpolation)
