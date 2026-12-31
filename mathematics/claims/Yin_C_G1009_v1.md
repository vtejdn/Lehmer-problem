---
author: Yin
---

# A strict saving for two excluded prime divisors in observations of a recurrence

<a id="origin"></a>
## Comparing several choices of the two characters

I developed this argument on 31 December 2026 UTC for Sheng Yin under [the continued individual Task](../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) and [the common contract](../tasks/Yin_T_G0002_v1.md#contract).
The [cyclotomic test in S71](../strategies/Yin_S_G0071.md#counterexamples) led me to ask how many values of a recurrence on integers coprime to a product of primes force its vanishing on that set.
The [translation argument](Yin_C_G1004_v31.md#translations) uses the rank bound from multiplying by a product of character differences.
For two primes it costs a factor of four.
In the present problem all choices of the two nontrivial characters are available at the same time.
Near a loss of four, the numerators left after the common zero at the origin have small degrees.
I use the identities among these numerators to obtain incompatible quadratic field extensions.

<a id="statement"></a>
## A uniform constant below four

Let \(U\) be a bilateral complex sequence of rank \(r\), the dimension of the complex span of its translates on \(\mathbb Z\).
There are absolute constants \(\eta>0\) and \(P_0\) with the following property.
Let \(p,q\) be distinct primes with \(p\ge P_0\) and \(q\ge 11\).
If \(N\ge1\) is an integer and
\[
           U_j=0\qquad (1\le j\le N,\ (j,pq)=1),
\]
where parentheses denote the gcd, then
\[
 \boxed{\quad N\le (4-\eta)r
        \qquad\text{or}\qquad
          U_j=0\quad(j\in\mathbb Z,\ (j,pq)=1).\quad}                  \tag{1}
\]
The rank is finite and we impose no bound on the sizes, multiplicities or arithmetic nature of the frequencies.
The proof gives existence of the two constants.
For a further squarefree factor \(L\) coprime to \(pq\) the same argument gives the coefficient \((4-\eta)2^{\omega(L)}\) in place of \(4-\eta\) for observations coprime to \(pqL\), where \(\omega\) counts distinct primes.
This last estimate saves one fixed factor.

<a id="rectangles"></a>
## Rational functions on rectangles of rotations

Suppose (1) fails for every choice of constants.
Take a sequence of counterexamples with \(p\to\infty\), \(q\ge11\), \(N/r>4-o(1)\), and a nonzero value somewhere on the indicated coprime set.
We suppress the sequence index.
Each example has \(r\ge1\).
By the [translate argument](Yin_C_G1004_v31.md#rank),
\[
                \sum_{j\ge1}U_j z^{j-1}=g(z)/f(z),\qquad
                f(0)=1,\quad \deg f=r,\quad\deg g<r .                 \tag{2}
\]
Indeed the first dependence of successive translates starting at the identity has length \(r+1\) and nonzero endpoint coefficients.
Use the reverse of its monic polynomial for \(f\).
A recurrence valid on a whole half line for the sequence propagates as a relation to the entire line since the difference has finite rank.
In particular, the degree \(r\) cannot be lowered by cancellation in (2).

Let \(\xi,\lambda\) be primitive roots of unity of orders \(p,q\), respectively.
Use rows \(0\le i<p\) and nine columns \(1\le a\le9\), and set
\[
 f_{ia}(z)=f(\xi^i\lambda^a z),\qquad
 B_{ia}(z)=\xi^i\lambda^a\,g(\xi^i\lambda^a z)/f_{ia}(z).
\]
For \(a\ne b\) abbreviate
\[
           F_i^{ab}=f_{ia}f_{ib}.
\]
For \(i\ne l\),
\[
 B_{ia}-B_{ib}-B_{la}+B_{lb}
         =\frac{z^N H_{il}^{ab}}{F_i^{ab}F_l^{ab}},
               \qquad 0\ne H_{il}^{ab}\in\mathbb C[z],\qquad
               \deg H_{il}^{ab}\le4r-1-N .                           \tag{3}
\]
The coefficient at \(j-1\) on the left is
\((\xi^{ij}-\xi^{lj})(\lambda^{aj}-\lambda^{bj})U_j\).
This vanishes through \(j=N\), and cannot vanish for every positive \(j\) since the bilateral product has finite rank and a nonzero term.
In particular \(N<4r\), so \(r\to\infty\), \(N/r\to4\), and all the degrees on the right after removing \(z^N\) from the numerator are \(o(r)\).

For any two distinct cells the gcd of their polynomials \(f_{ia}\) has degree \(o(r)\).
Choose a rectangle containing the two cells, also when they lie in one row or column.
In clearing the denominator on the left of (3), every term retains at least one of the two factors, so the gcd divides \(H_{il}^{ab}\) since it is prime to \(z\).
This reasoning includes arbitrary multiplicities.

For fixed \(a,b\) and \(i\ge2\), add the differences of three rows in (3).
The result is
\[
      H_{0i}^{ab}F_1^{ab}-H_{1i}^{ab}F_0^{ab}
                           =H_{01}^{ab}F_i^{ab}.                     \tag{4}
\]
We will use arbitrarily many fixed rows as \(p\to\infty\).

<a id="small"></a>
## A field of coefficients of small degree

Here and below the degree of a rational function in \(z\) is the maximum of the two degrees in reduced form.
We explain how to use identities with coefficients of degree \(o(r)\).
Consider the countable collection of sequences of polynomials \(H_{il}^{ab},f_{ia}\) for all fixed indices, defining unused initial entries arbitrarily.
Pass to a subsequence so that for every polynomial expression in these sequences with rational number coefficients, its value as a polynomial in \(z\) is either zero eventually or nonzero eventually.
For this take successive infinite subsets deciding each zero test and then a diagonal subsequence.
The ring of expressions modulo eventual equality is an integral domain.
Its field of fractions \(\mathcal F\) consists of sequences of rational functions up to eventual equality, with every nonzero denominator defined and nonzero on a tail.
Let \(k\) be the subfield generated over \(\mathbb Q\) by the \(H_{il}^{ab}\).
Every fixed element of \(k\) has degree \(o(r)\), using (3) and the elementary degree bounds for sums, products and reciprocals.
All assertions with fixed indices or expressions concern their tails.

Put
\[
 R_a=f_{1a}/f_{0a},\qquad U_{ab}=R_a R_b=F_1^{ab}/F_0^{ab}\quad(a\ne b),
 \qquad c_i^{ab}=H_{1i}^{ab}/H_{0i}^{ab}\in k\quad (i\ge2).
\]
The symbols \(U_{ab}\) have two column indices and denote rational functions, while \(U_j\) is the input sequence.
Every \(U_{ab}\), and every \(R_a/R_b\) for \(a\ne b\), has degree \(2r-o(r)\) since different cells have small gcd.

We need the following degree observation.
If \(X\in\mathcal F\) has degree \(2r-o(r)\), it is transcendental over \(k\).
For \(C\in k(t)\) of positive degree \(l\) as a rational function of the indeterminate \(t\), one has
\[
                      \deg_z C(X)=2lr+o(r).                          \tag{5}
\]
For transcendence, clear the coefficients of a proposed relation to polynomials in \(z\) of degrees \(o(r)\) with nonzero constant and highest coefficients in the indeterminate, removing powers of that indeterminate.
Writing \(X=A/B\) in reduced form, the polynomial \(A\) divides the constant coefficient and \(B\) divides the highest one.
This is impossible.
For (5), take two coprime homogeneous binary forms of degree \(l\) over \(k\) representing \(C\).
Some power \(s\ge l\) of each of the two coordinates is a homogeneous polynomial combination of these forms with multipliers of degree \(s-l\).
Indeed dehomogenize on each of the two coordinate charts, use the Euclidean algorithm in one variable, and homogenize to a common sufficiently large degree.
Clear all coefficients by one nonzero polynomial in \(z\) of degree \(o(r)\), so the identities express a common such scalar times each coordinate power using forms and multipliers with polynomial coefficients of degrees \(o(r)\).
This can be done by clearing the forms and then clearing the coefficients of the multipliers in the identities for the cleared forms.
Specialize at \(A,B\).
The gcd of the two output forms has degree \(o(r)\) since it divides this scalar times both \(A^s\) and \(B^s\).
Their larger degree is at most \(l\deg X+o(r)\), and is at least \(l\deg X-o(r)\) by the identity for the larger input coordinate.
This proves (5).

<a id="evaluation"></a>
## Evaluations on one family of cells

For each column \(a\) consider the ring
\[
           \mathcal A_a=k[U_{ab}: b\ne a]\subset\mathcal F,\qquad
           K_a=\operatorname{Frac}(\mathcal A_a).
\]
For \(i\ge2\) substitution \(U_{ab}\mapsto c_i^{ab}\) defines a homomorphism
\(\pi_{ia}:\mathcal A_a\to k\).
Here are details that also give a degree count used below.

Given a polynomial expression \(V\) in these generators, write it as \(A/B'\) by taking common denominators, with \(A,B'\) polynomials in \(z\).
The denominator \(B'\) can be taken to be a product of the \(F_0^{ab}\) to fixed powers times a nonzero polynomial of degree \(o(r)\).
It has gcd of degree \(o(r)\) with any \(f_{ic}\) for fixed \(i\ge2\).
Let \(v\in k\) be the value of the expression on replacing its generators by \(c_i^{ab}\).
By (4), after clearing the small degree denominators, there is a nonzero polynomial \(D'\) of degree \(o(r)\) such that
\[
                         f_{ia}\mid D'(A-v B') .                      \tag{6}
\]
Indeed each generator satisfies this comparison with denominators \(F_0^{ab}\) and \(H_{0i}^{ab}\), since \(f_{ia}\mid F_i^{ab}\).
The numerator of a sum or product with these common denominators retains the same comparison, with the corresponding small factors cleared.
If \(A=0\) in \(\mathcal F\), then \(v=0\) since any nonzero value has numerator and denominator of degree \(o(r)\), while \(\deg f_{ia}=r\).
This proves that substitution respects relations, without dividing by the large denominators modulo \(f_{ia}\).

For fixed \(a,b\), the values \(c_i^{ab}\) at different rows \(i\ge2\) are distinct elements of \(k\).
Indeed if two were equal, \(F_1^{ab}-c_i^{ab}F_0^{ab}\), after clearing small denominators, would vanish modulo all four cells in the two rows and columns, up to factors of degree \(o(r)\), by (4).
It is nonzero by transcendence and has degree at most \(2r+o(r)\).
Its degree would have to be at least \(4r-o(r)\).
In this and subsequent counts a finite list of distinct cells has lcm of degree at least the sum of its degrees minus the sum of the degrees of the pairwise gcds, by counting multiplicities at every root.
Allowing fixed factors of degree \(o(r)\) in (6) changes that lower bound by at most \(o(r)\).

<a id="quadratic"></a>
## A quadratic extension for every pair

For each \(a\ne b\) one has
\[
                         [K_a:k(U_{ab})]=2 .                          \tag{7}
\]
To see the upper bound, write \(X=U_{ab}\).
If the dimension is at least three, there are three elements \(1,S,T\) of \(\mathcal A_a\) independent over \(k(X)\) with \(S,T\) monomials of total degree at most two in the generators.
Indeed the span over \(k(X)\) of the monomials through degree one must have dimension at least two.
If this dimension is two and does not increase at degree two, the span is closed under multiplication by the generators.
It is then a finite dimensional domain over \(k(X)\) and hence a field, since multiplication by any nonzero element is injective and therefore surjective.
This contradicts the assumed dimension.

The 123 elements
\[
                      X^s,\ X^s S,\ X^s T\qquad (0\le s\le40)
\]
are linearly independent over \(k\) by transcendence and the choice of \(S,T\).
There is a nonzero linear combination vanishing under \(\pi_{ia}\) for \(2\le i\le101\), since these are 100 linear conditions over \(k\).
Use the fortieth power of the denominator of \(X\) in its displayed form and the product of the denominators of \(S,T\).
After clearing the coefficients, the numerator has degree at most \((40+2+2)2r+o(r)\).
By (6) it must have degree at least \(100r-o(r)\), a contradiction.

For the other direction take \(c\) different from \(a,b\).
If \(U_{ac}\in k(U_{ab})\), then by (5) it is a fractional linear function of \(U_{ab}\) with nonzero determinant.
This cannot hold for these two functions.
In their displayed forms both numerators contain \(f_{1a}\).
Writing the fractional linear relation as
\[
                 U_{ac}(\gamma U_{ab}+\delta)
                                      =\alpha U_{ab}+\beta
\]
and clearing denominators shows \(\beta=0\), since the denominator factors have gcd of degree \(o(r)\) with \(f_{1a}\).
The common pole factor \(f_{0a}\) likewise gives \(\gamma=0\) after clearing, from the term with both numerators.
But \(U_{ac}/U_{ab}=R_c/R_b\) has degree \(2r-o(r)\), whereas every element of \(k\) has degree \(o(r)\).
This proves (7).
The same reasoning applies to two quotients \(R_c/R_l,R_c/R_m\) with distinct \(c,l,m\).
They have common zero and pole factors \(f_{1c},f_{0c}\) and their quotient has degree \(2r-o(r)\), so they cannot be related by a fractional linear map over \(k\).

In fact all nine fields \(K_a\) are the same field \(\mathcal K\).
For \(a\ne b\), if \(K_a\ne K_b\) then their intersection is \(k(U_{ab})\) by (7) for both.
For any distinct \(c,l\) outside \(\{a,b\}\), however,
\[
                 R_c/R_l=U_{ac}/U_{al}=U_{bc}/U_{bl}
\]
belongs to the intersection.
Fix \(c\) and choose two different \(l,m\) there.
By (5) both quotients must be fractional linear functions of \(U_{ab}\), hence of one another, contradicting the preceding paragraph.

<a id="embeddings"></a>
## Nine different maps on the same field

Let \(\mathcal B\) be the ring of sequences of elements of \(k\) indexed by \(i\ge2\) up to eventual equality in this row index.
This is a new sequence index.
In particular the elements of \(k\) in each fixed row have already been defined using the sequence of counterexamples.
The maps \((\pi_{ia})_i\) extend to a unital embedding
\[
                            \pi_a:\mathcal K\longrightarrow\mathcal B .
\]
Indeed every nonzero element \(S\in\mathcal A_a\) has a multiple in \(\mathcal A_a\) equal to a nonzero polynomial in \(U_{ab}\) with coefficients in \(k\), for any fixed \(b\ne a\).
Use a polynomial equation of \(S\) over \(k(U_{ab})\) with nonzero constant coefficient, clearing the denominators.
By distinctness of \(c_i^{ab}\), the polynomial in \(U_{ab}\) evaluates to a nonzero value outside finitely many rows.
Thus \(S\) maps to a unit in \(\mathcal B\).
All fractions are defined and the field map is injective.

For \(a\ne b\) the two maps agree on \(k(U_{ab})\), since the quotients \(c_i^{ab}=c_i^{ba}\) are unchanged on reversing columns.
Take \(c\) different from \(a,b\) and \(W=U_{ac}\).
The values of \(\pi_a(W)\) and \(\pi_b(W)\) differ at every sufficiently large row.
To prove this, write \(W=S/T\) with \(S,T\in\mathcal A_b\) and \(T\ne0\).
For any fixed row \(i\ge2\) with \(\pi_{ib}(T)\ne0\), the identity \(TW=S\) and (6) give, with a nonzero polynomial \(D_i\) of degree \(o(r)\),
\[
      f_{ib}\ \bigm|\ D_i
            \left(F_1^{ac}-\frac{\pi_{ib}(S)}{\pi_{ib}(T)}F_0^{ac}\right).      \tag{8}
\]
For clarity, take the same common denominator \(B'\) for \(S,T\).
Their two numerators satisfy the cleared identity after multiplying by \(F_0^{ac},F_1^{ac}\), respectively.
Substituting (6) for both numerators gives (8) with an extra \(B'\).
Removing it costs only its gcd with \(f_{ib}\), of degree \(o(r)\), which can be included in \(D_i\).
The nonzero scalar \(\pi_{ib}(T)\) and its inverse have degree \(o(r)\) as well.
If the ratio in (8) were \(c_i^{ac}\), then (4) would give vanishing also at cells \(ia,ic\), forcing degree at least \(3r-o(r)\) in a nonzero cleared polynomial of degree at most \(2r+o(r)\).
This proves the claimed difference, which is a unit of \(\mathcal B\).

Let \(\sigma_{ab}\) be the nonidentity automorphism of the quadratic extension \(\mathcal K/k(U_{ab})\).
This automorphism exists since the characteristic is zero, by interchanging the two roots of the quadratic equation of a generator.
Then
\[
                          \pi_b=\pi_a\circ\sigma_{ab}.                \tag{9}
\]
Indeed \(W\) generates by (7) and the lower bound argument.
The polynomial of \(W\) over \(k(U_{ab})\), taken monic, factors into the two linear factors with roots \(W,\sigma_{ab}(W)\).
Applying \(\pi_a\) to its coefficients agrees with applying \(\pi_b\) there.
Substitute \(\pi_b(W)\) in the factorization and cancel the unit \(\pi_b(W)-\pi_a(W)\).
This establishes (9) even though \(\mathcal B\) has zero divisors.

<a id="involutions"></a>
## The bound on commuting involutions

Put \(\tau_1=1\) and \(\tau_a=\sigma_{1a}\) for \(a\ne1\).
By (9) the nine \(\tau_a\) are distinct since the maps \(\pi_a\) are pairwise distinct.
Also for each \(a\ne b\), \(\tau_a^{-1}\tau_b=\sigma_{ab}\) by injectivity of \(\pi_1\).
Since each \(\tau_a\) is its own inverse, the product of any two is its own inverse and they commute.
They generate a group of exponent two with at least nine elements.

Every such automorphism commutes with \(\tau_2\), so preserves its fixed field \(k(U_{12})\).
The fixed field assertion follows from (7), since any element outside the displayed subfield generates the extension.
The kernel of restriction has order at most two, by the two possibilities in the quadratic extension.
The restricted group acts by fractional linear maps over \(k\) on the indeterminate \(U_{12}\).
Indeed a rational substitution with rational inverse has degree one by multiplicativity of degrees, which follows by composing coprime homogeneous pairs and observing that their composition still has no common projective zero over an algebraic closure.

A commuting group of fractional linear maps of exponent dividing two over a characteristic zero field has at most four elements.
If it has a nonidentity member, over an algebraic closure place that member in the form \(t\mapsto-t\).
A nonscalar representing matrix has square a nonzero scalar, so has two distinct eigenvalues, opposite to each other.
Every commuting map must preserve its set of two fixed points.
The maps fixing both have the form \(t\mapsto c t\) and satisfy \(c^2=1\), and the permutation of the two points has at most two possibilities.
This proves the bound, hence the original group has size at most eight.
The contradiction proves (1).

<a id="further"></a>
## Additional excluded primes

For the additional factor \(L\) in the statement, multiply \(U_j\) by
\[
                        \prod_{\ell\mid L,\ \ell\ {\rm prime}}
                           (1-\exp(2\pi i j/\ell)).
\]
This vanishes exactly on the additional excluded indices and has at most \(2^{\omega(L)}\) exponential terms.
The rank of the product sequence is at most \(2^{\omega(L)}r\) by the translate argument.
Applying (1) gives the asserted coefficient.

An estimate for two primes does not by itself give a saving for each pair in a longer product.
The passage to the other primes here uses the full rank bound for their multiplier.
A second limitation is that no general input of shrinking positive Mahler measure has been shown to give observations satisfying the hypotheses.

## Assessment history

### Decision two-prime-saving

| Field | Value |
| --- | --- |
| date | 2026-12-31T03:16 |
| status | proved |
| reason | I adopt (1) and the additional factor estimate after R3022 and R3023, including their checks of the explicit integer observation length. I checked the small gcd bound with multiplicities, diagonal selection of a coefficient field, simultaneous specialization on the shifted factors, degree two over each rational field and the unit needed to cancel in the sequence ring. The contradiction gives a strict uniform saving for two primes without an explicit numerical value. The argument for additional primes uses that saving only once. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C1009 v1](#statement) | A sufficiently long initial observation on indices coprime to two large distinct primes forces vanishing there for all indices, with a uniform threshold strictly below four times the translate rank. |
| argument | [Rotation identities](#rectangles) | Small remainders for all rectangles at once. |
| argument | [Coefficient field](#small) | Diagonal selection and degrees of rational substitutions. |
| argument | [Specialization](#evaluation) | Many maps at one column with distinct values. |
| argument | [Quadratic fields](#quadratic) | Dimension count and equality of the nine fields. |
| argument | [Nine evaluations](#embeddings) | Extensions to fractions and the conjugate maps. |
| argument | [Automorphisms](#involutions) | Bound on a group of commuting involutions. |
| argument | [Additional primes](#further) | Scope of the single saving. |
| dependency | [C1004 v31](Yin_C_G1004_v31.md#translations) | Product of character differences. |
| dependency | [C1004 v31](Yin_C_G1004_v31.md#rank) | Finite translate rank and consecutive zeros. |
| support | [R3022](../audits/reviews/Yin_R_G3022_v1.md#coverage-after-the-integer-clarification) | Verification of the final wording. |
| support | [R3023](../audits/reviews/Yin_R_G3023_v1.md#coverage-after-the-integer-clarification) | Second verification of the final wording. |
| review | [R3022](../audits/reviews/Yin_R_G3022_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |
| review | [R3023](../audits/reviews/Yin_R_G3023_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |

## Current assessment

[Selected decision](#decision-two-prime-saving)
