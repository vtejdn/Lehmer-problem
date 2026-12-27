---
author: Yin
---

# Periodic cyclotomic integers with bounded Fourier norm at every embedding

<a id="origin"></a>
## Question and method

I developed this proof for Sheng Yin on 27 December 2026 UTC under the [individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) and [joint Lehmer contract](../tasks/Yin_T_G0002_v1.md#contract).
In the [torsion node argument of C345 v79](Yin_C_G0345_v79.md#product), bounded degree gives a finite set of possible values for the normalized moments.
A strategy delegate proposed extracting the differences of coefficients in the power basis by adjoining a second cyclic coordinate at a prime conductor.
For a general conductor an analogous product of differences could charge every prime dividing it.
Here I use a determinant to detect distinct classes of summands, followed by averaging automorphisms to recover their coefficients.
The induction parameter is the number of roots of unity in a presentation of each value.
The conductor can have arbitrarily many prime factors.

<a id="statement"></a>
## A uniform representation on the integers

Use the [finite Fourier convention](../audits/literature/San20/Yin_U001.md#finite-abelian-fourier-algebra-norm)
\[
 \widehat f(\chi)=\frac{1}{|G|}\sum_{x\in G}f(x)\overline{\chi(x)},
                       \qquad \|f\|_A=\sum_{\chi\in\widehat G}|\widehat f(\chi)|
\]
for a finite abelian group \(G\).
Write \(\boldsymbol\mu_n\) for the group of \(n\)-th roots of unity and \(\zeta_n=\exp(2\pi i/n)\).
A cyclotomic integer is an algebraic integer in a cyclotomic field.

**Theorem.**
Fix \(M\ge1\).
Let \(F\) have period \(m\ge1\) and take values in the cyclotomic integers.
Suppose
\[
                            \|\sigma F\|_A\le M                       \tag{1}
\]
on \(\mathbb Z/m\mathbb Z\) at every embedding of a common cyclotomic field containing the values.
Then for some \(s\) bounded in terms of \(M\) alone there is an identity for every \(t\in\mathbb Z\),
\[
             F(t)=\sum_{j=1}^s \epsilon_j\,\xi_j\,\eta_j^t
                          \mathbf1_{t\equiv a_j\bmod h_j}.             \tag{2}
\]
Here \(\epsilon_j=\pm1\), \(\xi_j,\eta_j\) are roots of unity, \(h_j\ge1\), and \(a_j\) are integers.
The orders and moduli are unrestricted.
Individual terms may have period larger than \(m\).
Conversely such a representation gives (1) with \(M=\max(1,s)\).
Indeed on a common period the norm of a coset indicator is one by character orthogonality and multiplication by a character permutes the frequencies.
Passing to a multiple of the period preserves the norm since the extra Fourier coefficients vanish.
Conjugation preserves this form, using extensions to the larger cyclotomic field.

We use the algebra inequality \(\|fg\|_A\le\|f\|_A\|g\|_A\) from convolution of the Fourier coefficients.
The norm bounds the supremum norm, is unchanged by complex conjugation and does not increase under pullback by an affine group homomorphism, since each character becomes a constant of modulus one times a character.
We use [cyclotomic degree and the action of units on primitive roots](../audits/literature/Mil22/Yin_U001.md#cyclotomic-degree).
In particular all embeddings under consideration extend after enlarging the conductor.
For a divisor \(d\mid n\), any residue prime to \(d\) can be lifted to one prime to \(n\), by avoiding the other primes with the Chinese remainder theorem.

<a id="rounding"></a>
## Detecting a finite set of possible squared moduli

We use the following consequence of [Sanders, Lemma 10.2](../audits/literature/San20/Yin_U001.md#near-integer-iteration).
For any fixed \(B\ge1\) there is a tolerance \(\epsilon_B>0\) such that a real function of Fourier norm at most \(B\) within \(\epsilon_B\) pointwise of an integer function gives a representation of that integer function by a bounded signed sum of coset indicators.
The bound depends only on \(B\).
For completeness use the [finite iteration in L464 v7](../ledger/Yin_L_G0464_v7.md#rounding).
Let \(n_0=\lceil 2B\rceil+1\), \(\tau=\min(1/8,\exp(-CB))\) for the constant in the lemma and \(\epsilon_B=\eta=2^{-n_0-3}\tau\).
At an unfinished step with approximation error \(e\), subtract the function in the lemma and subtract its signed coset sum from the nearest integer function.
The new error is at most \(2e+\eta\) and the Fourier norm drops by at least \(1-e-\eta\).
Through \(n_0\) steps the error is bounded by \(2^{n_0}(\epsilon_B+\eta)<\tau\).
The norm would become negative unless the integer residual vanishes first.
The coefficient masses in all subtractions are bounded in terms of \(B\) and \(\eta\) as required.

In particular, suppose a complex function \(f\) has Fourier norm bounded by a fixed constant and \(|f|^2\) is uniformly close to a given finite subset of \(\mathbb R_{\ge0}\) containing zero.
To recognize the nonzero alternatives, take a fixed real polynomial equal to zero at zero and one on all the other values.
Its evaluation at \(|f|^2\) has Fourier norm bounded in terms only of the finite set and the initial norm bound.
Sufficiently close approximation, with tolerance depending only on those data, therefore gives the signed coset representation of the desired indicator.
For exact finite ranges we also use [Sanders, Theorem 1.1](../audits/literature/San20/Yin_U001.md#san20-u001) on individual level indicators obtained by interpolation.

<a id="induction"></a>
## The induction and the order of the constants

By inversion (1) bounds the house of every \(F(t)\) by \(M\).
The [length theorem of Loxton](../audits/literature/Lox72/Yin_U001.md#mean-square) bounds the number of roots of unity needed to represent each value as a sum, allowing zero to have the empty sum.
There is no uniform bound required on their orders.

We prove the stronger inductive assertion where, in addition to (1), every value has a presentation with at most \(k\) summands
\[
                         c_i \xi_i,\qquad c_i\in\mathcal C,\quad
                               \xi_i\text{ a root of unity},          \tag{3}
\]
for a fixed finite set \(\mathcal C\) of nonzero cyclotomic integers.
The constants may depend on \(M,k,\mathcal C\).
Start with \(\mathcal C=\{1\}\) and the bound of Loxton.
The case \(k=0\) is immediate.
At a step \(k\ge1\) we may assume \(\mathcal C\ne\varnothing\).
Choose an integer \(D_0\) with \(\mathcal C\subset\mathbb Z[\zeta_{D_0}]\), using the [integer ring of a cyclotomic field](../audits/literature/Bel17/Yin_U001.md#bel17-u001).
Choose an integer \(P_0\) sufficiently large depending only on the present \(M,k,\mathcal C,D_0\), including \(P_0>2k^2+2\) and \(P_0>(2k)^{2k^2}+2\).
A further lower bound specified below also depends only on these data.
Set
\[
                 D=\operatorname{lcm}\big(D_0,\prod_{p\le P_0}p\big),
\]
where the product is over primes.
Take \(N\) divisible by \(D\) and by all the orders in chosen presentations of the \(m\) values.
Put \(G=\mathbb Z/m\mathbb Z\), \(L=\boldsymbol\mu_N/\boldsymbol\mu_D\) and
\[
 \Omega=\{u\in(\mathbb Z/N\mathbb Z)^\times:u\equiv1\bmod D\},
                     \qquad F_u=\sigma_u F,\quad
                    \sigma_u(\zeta_N)=\zeta_N^u .
\]
Thus every \(F_u\) has norm at most \(M\), and \(\sigma_u\) fixes all \(c_i\).
The selection of presentations in (3) needs no regularity as a function of \(t\).

<a id="detector"></a>
## Recognizing all \(k\) classes at once

Choose \(a_1,\ldots,a_k,b_1,\ldots,b_k\) modulo \(N\) uniformly subject to
\[
           a_i\equiv0\bmod D,\qquad b_i\equiv1\bmod D,\qquad
                  a_i+b_j\in\Omega\quad(1\le i,j\le k).
\]
The choices are nonempty since \(a_i=0,\ b_j=1\) works.
On \(G\times\boldsymbol\mu_N^k\) put
\[
   Z(t,\eta)=\mathbb E\left[
        \det(F_{a_i+b_j}(t))_{1\le i,j\le k}
                         \prod_{i=1}^k\eta_i^{-a_i-b_i}\right].      \tag{4}
\]
The Fourier norm is at most \(k! M^k\) by determinant expansion.
Multiply by the indicator that the \(k\) classes of the \(\eta_i\) in \(L\) are distinct.
Call the result \(Z_0\).
The norm increases by a factor at most \(2^{k(k-1)/2}\) since each excluded equality is a subgroup condition.
The modulus of \(Z_0\) is invariant under multiplying any \(\eta_i\) by an element of \(\boldsymbol\mu_D\), as each \(a_i+b_i\equiv1\bmod D\).

If (3) uses fewer than \(k\) classes in \(L\), the determinant vanishes identically.
Indeed the matrix is a sum of rank one terms \(c_h(\xi_h^{a_i})_i(\xi_h^{b_j})_j^{\mathsf T}\), and rows of powers in the first factor agree for the same class.
Otherwise we have exactly \(k\) terms with distinct classes and the determinant is
\[
                 \prod_{h=1}^k c_h\,
                 \det(\xi_h^{a_i})_{i,h}\det(\xi_h^{b_j})_{j,h}.
\]
After expanding, the term of a pair of permutations \(\pi,\rho\) has variable part
\[
          \prod_i(\xi_{\pi(i)}/\eta_i)^{a_i}
                   \prod_j(\xi_{\rho(j)}/\eta_j)^{b_j}.              \tag{5}
\]
If all the ratios lie in \(\boldsymbol\mu_D\), then the two permutations coincide and are unique.
Their signs cancel and the variable part is a constant of modulus one.

Every other term has expectation bounded in modulus by \(2k^2/P_0\).
In fact the conditions split independently over prime powers \(p^e\Vert N\).
Decompose each root of unity into these components.
For \(p\mid D\) the residues have just the specified congruences modulo \(p^{v_p(D)}\), independently, and all sums are automatically units.
A ratio with \(p\)-component outside \(\boldsymbol\mu_{p^{v_p(D)}}\) therefore gives zero by orthogonality.
For \(p\nmid D\), the local law is that of independent uniform residues conditioned on no sum vanishing modulo \(p\).
The excluded probability is at most \(k^2/p\).
If any ratio has nontrivial component here, the unconditioned average is zero and conditioning gives modulus at most \(k^2/(p-k^2)\).
Such primes exceed \(P_0\).
Whenever a ratio is outside \(\boldsymbol\mu_D\) at least one of these arguments applies.

Consequently \(|Z_0|^2\) is within \(O_{k,\mathcal C}(1/P_0)\) of the following function.
It is \(\prod_h|c_h|^2\) when the chosen presentation has \(k\) classes and the tuple lists exactly those classes in any order, and zero otherwise.
Its possible values form a fixed finite set independent of \(P_0,D,N\).
So does the upper bound for the Fourier norm after applying the polynomial in the [rounding argument](#rounding).
Choose \(P_0\) sufficiently large for that argument.
It gives a sum of at most \(B_0\) signed coset indicators recognizing the tuples of classes, with \(B_0\) depending only on the current induction data.
This also shows that the recognition rule cannot depend on which presentation was chosen.

The indicator descends to \(G\times L^k\).
Its Fourier norm there is unchanged because the quotient map is onto.
Apply Sanders's integer theorem on the quotient to obtain a signed coset representation there with at most \(B_1\) terms, for \(B_1\) depending only on the same parameters.
Denote this indicator by \(I\).
For each \(t\), its support in \(L^k\) has size \(k!\) or zero.

<a id="fibres"></a>
## Reducing to a bounded list of graphs

We first remove cosets with large fibres from this last signed representation.
Put \(V=L^k\).
A coset in \(G\times V\) projects onto a coset of a subgroup of \(G\).
Its nonempty fibres have one size \(b\), since they are translates of the intersection of its direction subgroup with \(\{0\}\times V\).
Order the at most \(B_1\) terms by nondecreasing \(b\), counting repetitions.
Starting with none retained, retain the next term while
\[
                       b\le 2 B_1 (k!+\sum_{\rm retained} b_i).
\]
Thus all retained sizes are bounded solely in terms of \(k,B_1\).
If the process stops early, let \(b_*\) be the next size.
At each \(t\), the sum of all remaining terms is supported on at most \(k!+\sum_{\rm retained} b_i\) points.
Its Fourier support in \(V\) has size at most \(B_1 |V|/b_*\), by orthogonality for a subgroup and its translates.
The product of these bounds is strictly less than \(|V|\), so this function is zero.
Indeed for nonzero \(f\) with support of size \(s\) and transform supported on \(u\) frequencies, Cauchy–Schwarz gives
\[
   \sum_{\chi}|\widehat f(\chi)|^2
       \le u\,\frac{s}{|V|^2}\sum_{x\in V}|f(x)|^2 ,
\]
while Parseval gives \(1/|V|\) times the last sum.
Hence \(su\ge |V|\).
This proves the removal without a sign assumption on the summands.

In particular the indicator \(E(t)\) of a nonempty fibre of \(I\) has bounded Fourier norm on \(G\).
Sum the retained cosets over \(V\) and divide by \(k!\).
Each contributes its signed fibre size times a coset indicator on \(G\), divided by \(k!\).

To parameterize the graphs use the larger cyclic group \(G'=\mathbb Z/(mN)\mathbb Z\) and pull back all functions of \(t\) from \(G\).
If one retained coset has projection \(t\equiv c\bmod h\), with \(h\mid m\), take a point above \(c\) and an element of its direction subgroup above \(h\bmod m\).
For \(t=c+hj\) the fibre is the first point's vertical component times the \(j\)-th power of the latter component and all members of the vertical subgroup.
Thus it is a bounded disjoint list of graphs over this progression.
Each component has a lift to \(\boldsymbol\mu_N\) of the form
\[
                              \eta_i(t)=u_i v_i^j                       \tag{6}
\]
on the progression, since we can lift the two factors separately.
This is periodic on that domain in \(G'\) since \(mN/h\) is divisible by \(N\).
It also extends to a constant times a character of \(G'\) with values in \(\boldsymbol\mu_{mN}\), by choosing an \(h\)-th root of \(v_i\) there and adjusting the constant.
This passage to a larger period avoids any splitting assumption on a subgroup extension.

Partition \(G'\) by the domains of these graph terms and by all equalities of their tuples in \(V\) on common domains.
An equality set is empty or a coset, since on an intersection progression both tuples are constants times homomorphisms of its direction subgroup.
Thus the partition consists of boundedly many Boolean combinations of cosets with bounded Fourier norms.
On each part the contributions to each distinct tuple sum to zero or one.
Where \(E=1\), choose one tuple with sum one and one of its graph descriptions.
We now know all \(k\) distinct classes in an order depending on the part.
It remains to recover their coefficients, including the roots of unity of order dividing \(D\) that have not yet been determined.

<a id="averages"></a>
## Powers of the off-diagonal averages

Fix one of the parts with \(E=1\).
Let \(B\) denote its indicator on \(G'\) and \(H\) the entire progression on which its selected graph is defined.
On \(H\) each lift in (6) has values in \(\boldsymbol\mu_N\).
For \(i\ne j\) set
\[
           r_{ij}(t)=\eta_j(t)/\eta_i(t),\qquad
           g_{ij}(t)=\frac1{|\Omega|}\sum_{a\in\Omega} r_{ij}(t)^a .
\]
When using them as elements of the Fourier algebra of \(G'\), extend \(g_{ij}\) by zero outside \(H\).
It has norm at most one by the character extension in (6).
On the selected part we have \(r_{ij}(t)\notin\boldsymbol\mu_D\).

For every integer \(s\ge3\),
\[
                \|B g_{ij}^s\|_A\le
                        2\|B\|_A (P_0-1)^{2-s}.                     \tag{7}
\]
To prove this, take \(s\) independent uniform members of \(\Omega\) and add them modulo \(N\).
Compare their distribution with the uniform distribution on the residues congruent to \(s\bmod D\).
The latter averages \(r_{ij}^a\) to zero on the part by the geometric sum.
Both laws factor across the prime powers in \(N\).
For \(p\mid D\) they agree, since a sum of independent uniform elements of prescribed additive cosets is uniform on the sum coset.
For \(p\nmid D\), modulo \(p^e\Vert N\) a uniform unit first chooses a nonzero residue modulo \(p\) uniformly and then a uniform lift.
This uniformity of the lifts persists in the sum.
Modulo \(p\) the nonconstant character expectations of the sum are all \((-1/(p-1))^s\).
By inversion the sum of absolute differences of masses from the uniform law is at most \((p-1)^{1-s}\).
Telescoping the product distributions, their total absolute difference on \(\mathbb Z/N\mathbb Z\) is at most
\[
          \sum_{p>P_0}(p-1)^{1-s}
             \le\sum_{j\ge P_0}j^{1-s}\le2(P_0-1)^{2-s}.
\]
Applying the difference of the two laws to these characters and multiplying by \(B\) proves (7).
Only values on \(H\) are used, so representatives of exponents modulo \(N\) outside that progression are irrelevant.

<a id="coefficients"></a>
## Recovering the coefficients on one part

On this part the presentation is
\[
    F(t)=\sum_{j=1}^k d_j(t)\eta_j(t),\qquad
              d_j(t)\in\mathcal C\,\boldsymbol\mu_D .
\]
The right hand set is finite and fixed at this stage.
Applying \(\sigma_a\) with \(a\in\Omega\) leaves each \(d_j(t)\) fixed.
Multiplying by the inverse of \(\eta_i(t)^a\) and averaging gives
\[
  b_i(t)=B(t)\frac1{|\Omega|}\sum_{a\in\Omega} F_a(t)\eta_i(t)^{-a},
  \qquad
                    b=(I_k+V_0)d
\]
on \(G'\), where \(d\) is extended by zero, and \(V_0\) has zero diagonal and entries \(B g_{ij}\) off the diagonal.
Use the character extensions for the formula on \(G'\).
The entries of \(b\) have norm at most \(M\|B\|_A\).

The matrix series \(\sum_{s\ge0}(-V_0)^s\) converges in entrywise Fourier norm with a uniform bound at this induction step.
For \(k=1\) this is immediate.
Otherwise an entry of \(V_0^s\) is a sum of at most \(k^s\) products.
Since \(B^s=B\) for \(s\ge1\), every nonzero product has only a single factor \(B\) and \(s\) factors \(g_{ij}\).
At least one ordered pair appears at least \(s/k^2\) times.
For \(s\ge3k^2\) commute these factors together and apply (7) to that pair with \(B\).
Use the norm bound one for the remaining factors.
The entry has norm at most
\[
              2k^s\|B\|_A (P_0-1)^{2-s/k^2}.
\]
This is summable by the initial choice of \(P_0\).
The finitely many earlier powers are bounded by the algebra inequality.
Multiplying partial sums by \(I_k+V_0\) proves that the series is the inverse.
In particular each \(d_j\) has bounded Fourier norm on \(G'\).

The range of each extended \(d_j\) lies in the fixed set
\(\{0\}\cup\mathcal C\,\boldsymbol\mu_D\).
For each nonzero value, polynomial interpolation gives an indicator of bounded Fourier norm.
The integer theorem of Sanders gives its expansion as a bounded signed sum of coset indicators on \(G'\).
Multiplying by the chosen character and constant from (6) recovers the corresponding contribution on the part.
Each scalar coefficient can be written as a bounded sum of signed roots of unity, since the finite set is fixed and its members belong to \(\mathbb Z[\zeta_D]\).
Thus the function equal to \(F\) on this part and zero elsewhere has a presentation of type (2).
There are boundedly many parts, so this gives the presentation for \(EF\).

<a id="descent"></a>
## Fewer classes

It remains to treat \((1-E)F\) on \(G\).
Its conjugates have Fourier norm at most \(M(1+\|E\|_A)\), since \(E\) is integer valued.
At any nonzero value group the chosen summands of (3) by their classes modulo \(\boldsymbol\mu_D\).
Each group is represented by one root of unity times a sum of at most \(k\) members of \(\mathcal C\,\boldsymbol\mu_D\).
Omit zero coefficients.
There are at most \(k-1\) classes here.
The possible coefficients form a fixed finite set of cyclotomic integers.
Apply induction with this new set and the new norm bound.
Both are controlled by the preceding data, and the common upper bound for the number of summands has decreased from \(k\) to \(k-1\).
Combining the two parts proves (2).

The proof gives a bound independent of the period and of the number and powers of primes in the conductor.
It only asserts a decomposition for functions satisfying (1).
An application to an integral polynomial must still provide the simultaneous Fourier bound and account for all factors when returning to scalar Mahler measure.

## Assessment history

### Decision cyclotomic-periods

| Field | Value |
| --- | --- |
| date | 2026-12-27T06:45 |
| status | proved |
| reason | I accept the proof after R2271 and R2272. The tolerance for recognizing distinct classes is fixed before the enlarged conductor is chosen. The cancellation of large fibres and the larger period avoid an assumption of a splitting. Powers of the off-diagonal entries control the series on each part. I clarified the decrease of the common cap in the final induction step as noted by R2271. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C939 v1](#statement) | The uniform representation and its converse at arbitrary conductor. |
| argument | [Rounding](#rounding) | The signed coset test for a fixed set of possible values. |
| argument | [Induction](#induction) | Order of choices and the initial bound on the number of terms. |
| argument | [Classes](#detector) | The simultaneous determinant and prime-power calculation. |
| argument | [Graphs](#fibres) | The removal of large fibres and lifting the progressions to a larger period. |
| argument | [Off-diagonal powers](#averages) | The distribution of a sum of units at each prime power. |
| argument | [Coefficient recovery](#coefficients) | Uniform series inversion and exact finite value sets. |
| argument | [Decrease](#descent) | Induction on the uniform cap on the number of summands. |
| dependency | [San20](../audits/literature/San20/Yin_U001.md#finite-abelian-fourier-algebra-norm) | Fourier conventions. |
| dependency | [San20](../audits/literature/San20/Yin_U001.md#near-integer-iteration) | Lemma 10.2 at its inspected scope. |
| dependency | [San20](../audits/literature/San20/Yin_U001.md#san20-u001) | Integer-valued finite group theorem. |
| dependency | [Lox72](../audits/literature/Lox72/Yin_U001.md#mean-square) | Uniform length from the conjugate mean square. |
| dependency | [Bel17](../audits/literature/Bel17/Yin_U001.md#bel17-u001) | The cyclotomic integer ring. |
| dependency | [Mil22](../audits/literature/Mil22/Yin_U001.md#cyclotomic-degree) | Degree and action of the units on roots of unity. |
| support | [L464 v7](../ledger/Yin_L_G0464_v7.md#rounding) | Earlier finite iteration of the same lemma. |
| support | [C345 v79](Yin_C_G0345_v79.md#product) | The bounded field moment problem. |
| review | [R2271](../audits/reviews/Yin_R_G2271_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |
| review | [R2272](../audits/reviews/Yin_R_G2272_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |

## Current assessment

[Selected decision](#decision-cyclotomic-periods)
