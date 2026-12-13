---
author: Yin
---

# Hilbert functions for boxes on ordinary and even signed permutation orbits

<a id="statement"></a>
## Ranks at bounded individual degree

This proof draft was developed by a research delegate for Yin on 2026-12-13 UTC for the [unrestricted Lehmer problem](../tasks/Yin_T_G0002_v1.md#contract).
The question is how much new rank can remain after evaluating all the low individual degree monomials on one block orbit.
We give integral column bases as well as characteristic-zero ranks, since a rational change of columns with uncontrolled denominators could change the finite-place comparison.

<a id="orbits"></a>
**Definition (orbits and box Hilbert functions).**
Let \(b\ge4\), \(K\ge1\) be integers, \(j=K-1\), and \(y=(y_1,\ldots,y_b)\) a tuple of distinct nonzero elements of a field of characteristic zero.
In the ordinary case use all positional permutations \(S_b\).
In the signed case require also that all \(2b\) entries \(y_i,y_i^{-1}\) be distinct and use the even signed permutation group \(W(D_b)\), consisting of all permutations with an even number of coordinate inversions.
The underlying permutation may be odd.
Use \(W\) for the group in either case.
Write \(H_b^W(K)\) for the rank of the rows \((\prod_i z_i^{a_i})_{0\le a_i\le j}\) for \(z\in Wy\), with one column for each exponent vector.
This rank as a function of \(K\) is the box Hilbert function.
Put \(S_b(z)=\sum_{j\ge0}(j+1)^b z^j\) in the following formal power series only, writing \(S_b\) without argument for the group.

**Claim.**
The ranks are
\[
 \begin{aligned}
 H_b^{\rm ord}(K)
  &=[z^{K-1}](1-z)^b S_b(z)
    =\sum_{i=0}^{\min(b,K-1)}(-1)^i\binom bi(K-i)^b,\\
 H_b^{D}(K)
  &=[z^{K-1}](1-z)(1-z^2)^{b-1} S_b(z).
 \end{aligned}                                                        \tag{1}
\]
Restricting the underlying permutations to \(A_b\) in either case gives the same rank for \(b>K^2\).
Before restriction, either formula counts the basis elements of [cost](#chambers) at most \(K-1\).
In particular
\[
 \begin{array}{ll}
 H_b^{\rm ord}(2)=2^b-b, & H_b^D(2)=2^b-1,\\
 H_b^{\rm ord}(3)=3^b-b2^b+\binom b2,&
 H_b^D(3)=3^b-2^b-b+1 .
 \end{array}
\]
At fixed \(h\ge1\), the number of basis elements of cost exactly \(h\) in either case is
\((h+1)^b+O_h((b+1)^h h^b)\), by expanding the fixed coefficient of the series below.
At cost zero the number is one.
Ranks multiply for independent products of blocks by the tensor product of the evaluation matrices.

<a id="sources"></a>
## Basis attribution and the additional filtration

The ordinary basis is the Garsia–Stanton descent basis with elementary symmetric factors.
See [Ron M. Adin, Francesco Brenti and Yuval Roichman, *Descent Representations and Multivariate Statistics*, arXiv:math/0112073v2, §§3.1–3.4, pp. 14–19](https://arxiv.org/pdf/math/0112073v2#page=14), especially Claim 3.1, Corollary 3.4 and Lemma 3.5 for the exponent partition and integral straightening.
For the related complex Segre construction and the distinction between descent and major index gradings see [Balázs Szendrői, *The projective coinvariant algebra, Young invariants and bigraded coordinate rings of Segre embeddings*, arXiv:2602.15017v1, Theorem 3.2 and Example 5.6, pp. 6–7 and 16–17](https://arxiv.org/pdf/2602.15017v1#page=6).
That deformation uses a particular orbit in its general fiber.

The signed monomials below are the Pittie–Steinberg basis for the weight lattice of type \(D_b\), with the indexing element inverted relative to [Arun Ram, *Affine Hecke algebras and generalized standard Young tableaux*, arXiv:math/0401329v2, Theorem 1.17, p. 7](https://arxiv.org/pdf/math/0401329v2#page=7).
The theorem there describes freeness over the invariants.
The references identify the bases and related constructions.
For the present evaluation, parity and integral filtration we give the triangular argument directly.
We use no general character formula or freeness theorem as an unproved premise.

<a id="chambers"></a>
## The chambers and the cost of a monomial

**Definition (weights, mandatory descents and cost).**
Use the standard coordinate vectors \(e_i\) of \(\mathbb R^b\) and a fixed vector \(\rho\) with \(\rho_1>\cdots>\rho_b>0\).
Let \(W\) act on exponents by permutations or even signed permutations, respectively.
In the ordinary case take exponent vectors in \(\mathbb Z_{\ge0}^b\), dominant when
\(\lambda_1\ge\cdots\ge\lambda_b\ge0\), with weights
\[
             \omega_i=e_1+\cdots+e_i\quad(1\le i\le b).
\]
The coordinates \(m_i\) of a dominant vector in this basis are consecutive differences and the last entry.
In the signed case take the lattice
\(\Lambda=\mathbb Z^b\cup(\mathbb Z+\tfrac12)^b\), dominant when
\(\lambda_1\ge\cdots\ge\lambda_{b-1}\ge|\lambda_b|\), with weights
\[
 \omega_i=e_1+\cdots+e_i\ (i\le b-2),\qquad
 \omega_\pm=(e_1+\cdots+e_{b-1}\pm e_b)/2 .
\]
Then \(m_i=\lambda_i-\lambda_{i+1}\) for \(i\le b-2\) and
\(m_\pm=\lambda_{b-1}\pm\lambda_b\).
The coordinates in either dominant cone are precisely nonnegative integers for the specified exponents.

For \(w\in W\) write \(\delta_i(w)=1\) when the corresponding coordinate functional \(m_i\) is negative at \(w^{-1}\rho\), and zero otherwise.
In the ordinary case \(\delta_b=0\) and the other ones are the ordinary descents of \(w\), using \(w e_i=e_{w(i)}\).
Set
\[
  d_w=\sum_i\delta_i(w)\omega_i,\qquad B_w=X^{w d_w},\qquad
  h(w)=\sum_i c_i\delta_i(w).
\]
In the ordinary case every \(c_i=1\).
In the signed case \(c_i=2\) for \(i\le b-2\) and \(c_\pm=1\).
These costs measure the largest entry in the ordinary cone and twice the largest absolute entry in the signed cone.
For each weight put \(A_i=\sum_{\gamma\in W\omega_i}X^\gamma\), once per distinct orbit point.

Every exponent vector \(\lambda\) in the specified set has a unique expression
\[
                  \lambda=w\left(d_w+\sum_i n_i\omega_i\right),
                  \qquad n_i\in\mathbb Z_{\ge0}.                       \tag{2}
\]
Indeed perturb by \(\epsilon\rho\) for sufficiently small \(\epsilon>0\) and take \(w\) carrying the open dominant chamber to that of \(\lambda+\epsilon\rho\).
In the signed case sort the absolute values, choose the first \(b-1\) signs positive, and use the last sign to give an even signed permutation.
The perturbation separates equal absolute values and avoids zeros.
In the ordinary case sort the entries, which remain nonnegative.
Passing to the limit gives a dominant \(w^{-1}\lambda\), whose coordinate must be at least one exactly where the perturbation would forbid zero, with zero allowed elsewhere.
Conversely these lower bounds put the perturbed vector in the specified chamber for small positive \(\epsilon\), proving uniqueness.

<a id="basis"></a>
## Integral triangular expansion inside a box

The polynomial associated with (2) is
\[
                             B_w\prod_i A_i^{n_i}.                     \tag{3}
\]
Its greatest exponent, ordered by squared Euclidean norm then scalar product with \(\rho\), is \(\lambda\), with coefficient one.
For verification, a dominant vector has maximal scalar product with a given weight orbit at the displayed dominant weight.
For ordinary weights choose the largest entries.
For signed weights \(\omega_i\) with \(i\le b-2\) choose the largest absolute entries with matching signs.
For a half-spin weight choose all matching signs if allowed by the prescribed parity, and otherwise reverse a smallest absolute entry.
This gives the displayed dominant weight for each orbit, uniquely at a strictly dominant vector with distinct nonzero absolute entries.
The same maximizing property without uniqueness applies to weakly dominant vectors by continuity.

In an expanded term of (3) compare the squared norm after adding \(\epsilon\rho\).
Each cross term with \(w d_w+\epsilon\rho\) is uniquely maximized by taking the factor \(w\omega_i\), since \(w^{-1}(w d_w+\epsilon\rho)\) is strictly dominant for sufficiently small \(\epsilon>0\).
Every pairwise scalar product of two orbit choices is at most that of their dominant weights, by moving one to its dominant representative and using the same maximizing property.
Thus the unique greatest term takes all the indicated factors.
Letting \(\epsilon\) decrease yields the asserted order, with arbitrary refinement of residual ties.
This argument includes repeated orbit factors, each with a unique maximizing summand.

In the ordinary box \(0\le a_i\le j\), condition (2) is
\(h(w)+\sum_i n_i\le j\).
All terms of (3) stay in the box by the coordinate bounds.
In the signed case center the box by subtracting \((j/2,\ldots,j/2)\).
Its exponents are exactly \(\lambda\in\Lambda\) with \(2\|\lambda\|_\infty\le j\) and \(2\lambda_1\equiv j\bmod2\).
Condition (2) becomes
\[
          h(w)+\sum_i c_i n_i\le j,\qquad
          h(w)+\sum_i c_i n_i\equiv j\pmod2.                           \tag{4}
\]
All terms of (3) have this required integer or half-integer parity and remain in the centered box by the triangle inequality.
Shifting back gives ordinary integral polynomials.
In both cases (3) therefore gives a triangular basis with integral inverse and diagonal one in the original monomial coordinates.

<a id="evaluation"></a>
## Evaluation on one orbit and the parity of the unused width

For signed evaluation choose square roots \(r_i^2=y_i\) in an extension.
Evaluate \(X^\lambda\) by \(\prod_i r_i^{2\lambda_i}\).
On the orbit use the same signed permutation of the \(r_i\) as of the \(y_i\), inverting \(r_i\) when \(y_i\) is inverted.
This is a coherent lift for evaluation and needs no lift of a field automorphism to specified square roots.
Centering multiplies each row by \(\prod_i r_i^{-j}\) at that row.
For algebraic units these multipliers are units in the ring of integers of the extension.
In the ordinary case there is no centering.

The \(A_i\) are constant on the lifted orbit.
The evaluations of all \(B_w\), without a cost restriction, are independent there.
Indeed by (2)–(3) they span the evaluations of all ordinary nonnegative monomials, which include interpolants at the distinct ordered tuples.
In the signed case use the centered boxes of even \(j\) large enough to contain any specified nonnegative exponents.
An interpolant separating a tuple is obtained by taking, for each other tuple, one differing coordinate and a linear factor in that coordinate vanishing there and equal to one at the desired tuple.
There are exactly \(|W|\) tuples by the distinctness assumptions and \(|W|\) monomials \(B_w\), proving independence.

For ordinary evaluation every \(w\) of cost at most \(j\) occurs with \(n_i=0\).
For signed evaluation, if \(j-h(w)\) is odd, one must insert at least one half-spin factor.
Writing \(S_\pm=A_\pm(y)\), one has
\[
                  S_++S_-=\prod_i(r_i+r_i^{-1}),\qquad
                  S_+-S_-=\prod_i(r_i-r_i^{-1}).
\]
Both products are nonzero since \(y_i\ne\pm1\), so at least one spin factor has nonzero value.
Inserting that factor is allowed whenever \(j-h(w)\) is odd and positive.
For even difference no factor is required.
Thus the rank is the cumulative number of \(w\)'s with \(h(w)\le j\) in both cases.

Write \(A_W(z)=\sum_w z^{h(w)}\).
Counting the bases of boxes of dimension \((j+1)^b\) for all \(j\) gives
\[
 S_b(z)=
 \begin{cases}
 A_W(z)/(1-z)^{b+1} &\text{ordinary},\\
 A_W(z)/\big((1-z)^2(1-z^2)^{b-1}\big)&\text{even signed}.
 \end{cases}                                                          \tag{5}
\]
In the signed case the \(b-2\) integer weights contribute factors of \((1-z^2)^{-1}\), the two spin weights contribute \((1-z)^{-2}\), and the unused width in (4) contributes a further \((1-z^2)^{-1}\).
Ordinary unused width is unrestricted.
Taking coefficients of \(A_W(z)/(1-z)\) proves (1).

<a id="restriction"></a>
## Restrictions and choice of invariant coordinates

For \(b>K^2\) the [paired-color cancellation of C930 v1](Yin_C_G0930_v1.md#parity) shows that the span of the ordinary evaluation rows is unchanged by passing to even permutations.
In the signed case first fix the subset of input entries inverted, of even size.
All permutations of that tuple give the same span as its even permutations by the same argument.
Take the sum over subsets.
For number fields one can work after complex embedding, and the rank statement over characteristic zero also follows by the rational operator relation there.
At a prime dividing the denominator of that relation a separate argument would be needed for equality after reduction.

<a id="invariants"></a>
**Definition (invariant factors used for arithmetic evaluation).**
In the ordinary case use the elementary symmetric polynomials \(A_i=e_i(X)\).
In the signed case write \(T_i=X_i+X_i^{-1}\).
The integer orbit sums \(A_i=e_i(T)\) for \(1\le i\le b-2\) can be replaced in (3) by
\[
  C_i=[Z^i]\prod_{a=1}^b(1+X_a Z)(1+X_a^{-1}Z)
      =\sum_{0\le r\le i,\ i-r\ {\rm even}}
                   \binom{b-r}{(i-r)/2}e_r(T),\qquad e_0(T)=1 .
\]
Indeed the unused positions in the weight \(\omega_i\) allow the parity of the sign mask to be corrected without changing any of the \(i\) nonzero entries, giving the full elementary sum \(e_i(T)\).
For the coefficient formula choose \(r\) linear terms and \((i-r)/2\) quadratic terms from the factors \(1+T_a Z+Z^2\).
This gives an integral triangular substitution with leading coefficient one.
Its inverse replaces each factor by a sum of single factors of the same cost and possibly a constant of cost zero.
It preserves the cost bound and the parity condition, also on products.
Keep \(A_+,A_-\) as the spin factors.

<a id="checks"></a>
## Finite controls and scope

The [exact computation in J207](../computations/programs/Yin_J_G0207/readme.md#results-and-limits) checks the chamber counts and the ordinary, signed and restricted signed matrices for five pairs \((b,K)\) over each of two prime fields.
It includes a failure of equality for the restricted signed rank at \(b=4,K=4\), outside the sufficient range.
It also records the correction to the preliminary signed count from the unused-width parity.
These calculations are controls only.
The signed group here has even inversions, whereas a single oriented half carries only the ordinary action in the [orientation alternative](Yin_C_G0345_v274.md#statement).
Extra cosets in a full Galois orbit must be included as additional layers when present.
No assertion about a positive Mahler gap follows from the count.

## Assessment history

### Decision box-ranks-and-constraints

| Field | Value |
| --- | --- |
| date | 2026-12-13T08:39 |
| status | proved |
| reason | The integral leading terms exhaust each box with the indicated parity of the unused width. Orbit evaluation and the even-permutation relation give the stated characteristic-zero ranks. Both prime-field replays agree with the reported correction. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Orbit ranks](#statement) | Both series, examples, exact cost counts, restriction range, field and block products. |
| argument | [Orbits](#orbits) | Distinctness and inversion masks. |
| support | [Basis sources](#sources) | Previously known bases and comparison only, including the source limits recorded by the reviewer. |
| argument | [Chambers](#chambers) | Order and costs in both lattices. |
| argument | [Integral expansion](#basis) | Triangularity and unimodularity. |
| argument | [Evaluation](#evaluation) | Lifts, independence, spin factors, parity and dimensions. |
| argument | [Restriction](#restriction) | Even permutations in characteristic zero. |
| argument | [Invariant coordinates](#invariants) | Paired coefficient substitution. |
| argument | [Checks](#checks) | Finite control, orientation and limitations. |
| dependency | [Parity identity](Yin_C_G0930_v1.md#parity) | Equality of spans beyond the stated width threshold. |
| support | [Orientation](Yin_C_G0345_v274.md#statement) | Actual Galois alternatives for comparison only. |
| support | [J207](../computations/programs/Yin_J_G0207/readme.md#results-and-limits) | Two primes and five sizes per prime, including the restriction loss. |
| support | [J207 program](../computations/programs/Yin_J_G0207/verify.py) | Replayed chamber counts and ten triples of ranks. |
| review | [R1699](../audits/reviews/Yin_R_G1699_v1.md#finding) | Independent whole proof, source qualifications and full finite replay. |

## Current assessment

[Selected decision](#decision-box-ranks-and-constraints)
