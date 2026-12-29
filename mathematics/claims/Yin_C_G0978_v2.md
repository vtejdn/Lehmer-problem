---
author: Yin
---

# Coefficient limits at bounded degree over the field of roots of unity

<a id="statement"></a>
## A common representation for integral coefficients

On 29 December 2026 UTC I investigated [three small directions over growing fields](../strategies/Yin_S_G0057.md#cyclotomic) for Sheng Yin under [the individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) of [Lehmer's problem](../tasks/Yin_T_G0002_v1.md#contract).
The [cyclotomic construction](Yin_C_G0978_v1.md#stabilization) gives the coefficients of a limiting series in one group ring.
We also need bounded extensions of its fraction field, for instance when only the pencil itself is defined over a cyclotomic field.
The relative degree bounds the number of roots that we must track at each specialization.

Write \(E=\mathbb Q(\mu_\infty)\) and \(\mathcal O=\mathbb Z[\mu_\infty]\), using all roots of unity.
For an algebraic number \(x\) let \(H(x)=\max_\sigma|\sigma x|\) over all embeddings.
For a countable torsion-free abelian group \(\Delta\) write
\[
        R=\mathcal O[\Delta],\qquad F=\operatorname{Frac} R .
\]
An element of \(R\) is a finite sum \(\sum_d c_d T^d\), with coefficients in \(\mathcal O\).
Use the following data.

* Take a monic polynomial \(p\in R[t]\), irreducible over \(F\), of degree \(s\ge1\) and discriminant \(D\ne0\).
  Put \(L=F[t]/(p)\), \(u=t\bmod p\) and let \(A\) be the integral closure of \(R\) in \(L\).
* Take homomorphisms \(\eta_i:\Delta\to\mu_\infty\) such that the order of \(\eta_i(d)\) tends to infinity for each fixed \(d\ne0\).
  Evaluation at \(\eta_i\) maps \(R\) into \(\mathcal O\).
  Suppose \(D(\eta_i)\ne0\) and \(p_i=p(\eta_i,t)\) is irreducible over \(E\).
  Choose a root \(u_i\) of \(p_i\).
* A complex specialization is a triple
  \[
                 \omega=(\sigma,\chi,v),\qquad
       \sigma\in\operatorname{Gal}(E/\mathbb Q),\quad
       \chi\in\operatorname{Hom}(\Delta,\mathbb T),\quad
       D^\sigma(\chi)\ne0,\quad p^\sigma(\chi,v)=0 .
  \]
  Here \(\mathbb T\) is the complex unit circle.
  The superscript acts on coefficients, and \(\chi\) evaluates the monomials.
  Use pointwise convergence on the first two coordinates and the ordinary topology on the last.
  Give the first two coordinates the product of Haar probabilities and choose the last uniformly among the \(s\) roots.

The evaluations with \(u\mapsto u_i\) and \(u\mapsto v\), respectively, define maps
\[
           \operatorname{ev}_i:A\to E(u_i),\qquad
           \operatorname{ev}_\omega:A\to\mathbb C .
\]
They have the following properties.

1. For every fixed \(x\in A\), the \(\operatorname{ev}_i x\) are algebraic integers of bounded house.
   If \(x\ne0\), these values are eventually nonzero, and \(\operatorname{ev}_\omega x\ne0\) almost surely.
2. Every complex specialization can be approached by embeddings at each sufficiently late index.
   In detail, for any fixed \(\omega\) there exist embeddings \(\tau_i:E(u_i)\to\mathbb C\) such that
   \[
             (\tau_i|_E,\tau_i\circ\eta_i,\tau_i u_i)\longrightarrow\omega .
   \]
   In particular \(\tau_i\operatorname{ev}_i x\to\operatorname{ev}_\omega x\) for every fixed \(x\in A\).
3. For each nonzero \(x\in A\),
   \[
             \mathbb E_\omega\log|\operatorname{ev}_\omega x|\ge0,\qquad
             \mathbb E_\omega|\operatorname{ev}_\omega x|^2\ge1.          \tag{1}
   \]
   If \(|\operatorname{ev}_\omega x|\le1\) almost surely then it is one for **every** complex specialization, and \(x\) is a unit of \(A\).

<a id="extend"></a>
## Adding countably many sequences to the same representation

Let \(K_i\subset\overline{\mathbb Q}\) contain \(E(u_i)\) and have \([K_i:E]\le D_0\) for a fixed \(D_0\).
Suppose given countably many sequences of algebraic integers \(x_{ij}\in K_i\) with
\[
                        \sup_i H(x_{ij})<\infty
                              \quad\text{for each }j .
\]
After passing to a subsequence we can enlarge the data above, still with \(s\le D_0\) for the new degree, so that each sequence is represented by an element \(X_j\) of the new \(A\).
This means \(\operatorname{ev}_i X_j=x_{ij}\) eventually for each \(j\), using a tail that may depend on \(j\).
The new root \(u_i\) belongs to \(K_i\).
The new group contains the old and \(\eta_i\) extends the old map at every retained index.
The old field \(L\) embeds in the new one over the old \(F\), and the old integral closure maps into the new one.
The actual evaluations agree on the whole old \(A\) for all retained indices.
A complex specialization of the new data with nonzero old discriminant restricts to a complex specialization of the old data.
For a first application take \(\Delta=0,\ p=t,\ u_i=0\).

In this assertion it suffices to have for each \(j\) a nonzero algebraic integer \(y_{ij}\in K_i\) at each index, with \(H(y_{ij})\le C_j\), and
\[
           |\tau x_{ij}|\le C_j(1+\log^-|\tau y_{ij}|)^{a_j}
                 \qquad(\tau:K_i\hookrightarrow\mathbb C)             \tag{2}
\]
for fixed \(C_j\ge1,\ a_j>0\), using \(\log^- t=\max(0,-\log t)\).
This alternative gives the original house bound even before taking a subsequence.

<a id="integral"></a>
## The coefficient rings

We record details to justify the use of all algebraic integers in finite extensions.
The algebraic integers of \(E\) are precisely \(\mathcal O\).
Indeed take \(n\ge1,\ \zeta_j=\exp(2\pi i/j)\) and write \(S=\mathbb Z[\zeta_n]\).
Fix a prime \(p\) and put \(n=p^a m\), \(p\nmid m\).
For \(a>0\) put \(\pi=1-\zeta_{p^a}\).
The [cyclotomic degrees and minimal polynomials](../audits/literature/Bel17/Yin_U001.md#bel17-u001) identify \(S\) with the tensor product over \(\mathbb Z\) of \(\mathbb Z[\zeta_{p^a}]\) and \(\mathbb Z[\zeta_m]\).
Indeed their products span by coprimality, and the ranks agree by multiplicativity of \(\varphi\).
Also \(p\) is a unit times \(\pi^{\varphi(p^a)}\) in \(S\), by evaluating \(\Phi_{p^a}\) at one.
Each \(1-\zeta_{p^a}^j\) with \(p\nmid j\) divides and is divisible by \(\pi\) by using geometric sums in both directions.
With \(\pi=p\) if \(a=0\), in both cases \(S/\pi S=\mathbb F_p[X]/(\Phi_m)\) is reduced since \(X^m-1\) is separable modulo \(p\).
An element of \(S\) divisible by \(\pi\) in the ring of algebraic integers must already belong to \(\pi S\).
In fact multiplying the monic integral equation for its quotient by a suitable power of \(\pi\) gives a nilpotent reduction of the original element.
Consequently any algebraic integer in \(\mathbb Q(\zeta_n)\) belongs to \(S\), by clearing an integer denominator and removing its prime factors one at a time, using the factorization of \(p\) just proved.

The ring \(R\) is integrally closed.
Here and below we use the elementary rules for integrality.
A finite list of integral elements generates a finite module algebra by reduction of powers in their monic equations.
Conversely an element acting by multiplication on a faithful finite module satisfies a monic equation by the determinant of a matrix expressing this action on generators.
This gives closure under sums and products and transitivity, by including the finitely many coefficients involved.

For a proof of normality, the fraction and the equation testing it use only a finite cyclotomic field \(K\) and a finitely generated subgroup \(\Delta_1\) of \(\Delta\).
A finitely generated torsion-free abelian group is free, so its group ring over a field or over \(\mathbb Z\) is a Laurent polynomial ring and is factorial by [Gauss's lemma](../audits/literature/Hun74/readme.md#primitive-products).
Hence these latter rings are integrally closed, by clearing a reduced denominator.
The fraction is therefore a Laurent polynomial over \(K\), integral over \(\mathbb Z[\Delta_1]\) by transitivity.
The coefficients of the product of \(Y\) minus each conjugate Laurent polynomial, over all embeddings of \(K\), are rational Laurent polynomials integral over \(\mathbb Z[\Delta_1]\), hence in it.
Choose a linear functional separating the finite support and take its largest exponent \(b\).
For the \(j\)-th elementary symmetric polynomial in the conjugate Laurent polynomials, the coefficient at \(jb\) is exactly the corresponding symmetric polynomial in the conjugates of the coefficient at \(b\).
This makes the coefficient at \(b\) integral.
Subtract its monomial and repeat to reach every coefficient.
This proves normality and also applies after adjoining any finite number of Laurent variables to \(R\).

<a id="evaluation"></a>
## Traces and specializations

For \(x\in A\), every coefficient of its characteristic polynomial over \(F\) lies in \(R\).
Indeed the \(s\) embeddings over \(F\) give integral conjugates and the elementary symmetric expressions lie in \(F\), so use normality.
Here the roots of \(p\) are distinct since the ground field has characteristic zero.
Write \(x=\sum_{j=0}^{s-1}b_j u^j\).
Multiplying by \(u^k\) for \(0\le k<s\) and taking traces gives a linear system with matrix \((\operatorname{Tr}(u^{k+j}))_{k,j}\).
Its determinant is \(D\) by the square of the Vandermonde determinant on the roots.
Consequently
\[
                            A\subset R[D^{-1},u].
\]
This proves that all indicated maps on \(A\) are defined, since \(p\) is monic and reduction by \(p\) gives the unique representative of degree below \(s\) in \(u\) over \(R[D^{-1}]\).
Every evaluation at \(\eta_i,u_i\) is integral by the characteristic equation.
Each coefficient of that equation has a fixed finite sum of absolute coefficient bounds at all embeddings and phases.
Thus the roots are bounded uniformly by the elementary monic root bound, proving the house assertion.

For fixed \(0\ne r\in R\), the evaluation \(r(\eta_i)\ne0\) eventually by [exact reflection](Yin_C_G0978_v1.md#reflection).
At the complex specializations \(r^\sigma(\chi)\ne0\) almost surely for each fixed \(\sigma\), by [logarithmic integrability on a torus](Yin_C_G0345_v1026.md#least) on the finitely generated subgroup of exponents involved.
Restriction onto the characters of this subgroup is surjective by [extension](Yin_C_G0978_v1.md#stabilization), so it carries Haar probability to Haar probability.
In particular the excluded set \(D^\sigma(\chi)=0\) is null.
The same nonvanishing conclusions for \(0\ne x\in A\) follow by taking \(r=\operatorname{Norm}_{L/F}(x)\), which is the product over the \(s\) roots before and after each specialization.
The product identity follows by using the determinant of multiplication in the power basis and specializing at \(D\ne0\).

By the [joint phase law](Yin_C_G0978_v1.md#orbits) there are \(\sigma_i\in\operatorname{Gal}(E/\mathbb Q)\) with \((\sigma_i,\sigma_i\circ\eta_i)\to(\sigma,\chi)\) for any prescribed first two coordinates.
For sufficiently large \(i\), choose the root of \(\sigma_i p_i\) nearest to \(v\).
It tends to \(v\) by [Rouché's theorem](../audits/literature/Sha23/Yin_U001.md#rouche-disk) on a small circle around this simple root.
Since \(p_i\) is irreducible, \(\sigma_i\) extends to \(\tau_i\) sending \(u_i\) to the chosen root.
This proves the asserted approximation, using the trace denominators for elements of \(A\).
The same continuity shows that the probability on complex specializations has full support there.
Indeed every simple root continues uniquely in a sufficiently small disk at all nearby pairs, and the base probability has full support.

<a id="moment"></a>
## The lower bound from integral coefficients

Let \(r=\operatorname{Norm}_{L/F}(x)\ne0\).
For a vertex \(d\) of its exponent hull, taken in the lattice of any fixed finite set of generators for its support, write \(c_d\) for the corresponding coefficient.
Taking an integer coordinate exposing this vertex and applying [Jensen's formula](../audits/literature/Hay59/Yin_U001.md#hay59-u001) gives
\[
  \mathbb E_\chi\log|r^\sigma(\chi)|\ge\log|\sigma c_d|.
\]
For a constant polynomial this holds with equality.
Averaging over the embeddings gives a nonnegative result by the integer norm of \(c_d\).
Since \(r^\sigma(\chi)\) is a product over all \(s\) roots, the resulting average divided by \(s\) is the first mean in (1).
The logarithms are integrable since each positive part is bounded by the monic root bound and the sum of the logarithms is integrable.
This proves (1) by the arithmetic-geometric mean inequality.

If the moduli are at most one almost surely, then (1), continuity and full support make them one everywhere on the space of complex specializations.
Thus the norm has modulus one almost surely.
By orthogonality the sum of the mean squares of its nonzero coefficients equals one.
Each summand is at least one by the integer norm.
There is just one term, with coefficient of modulus one at all embeddings, invertible in \(\mathcal O\) by conjugation.
Therefore \(r\) is a unit of \(R\), making \(x\) a unit of \(A\) by its characteristic equation.

<a id="construction"></a>
## Stabilizing one primitive element

First reduce (2) to the house hypothesis.
Fix \(j\), abbreviate \(x=x_{ij}, y=y_{ij}, C=C_j, a=a_j\), and put \(b=\operatorname{Norm}_{K_i/E}(y)\).
This is a nonzero cyclotomic integer of house at most \(C^{D_0}\).
For an embedding \(\sigma\) of \(E\) and each extension \(\tau\) to \(K_i\),
\[
         \log^-|\tau y|\le\log^-|\sigma b|+(D_0-1)\log C
\]
by the product formula for this norm.
The coefficients of the characteristic polynomial of \(x\) over \(E\) are cyclotomic integers.
By the elementary symmetric expressions their moduli at \(\sigma\) are bounded by a constant depending on \(C,a,D_0\) times \((1+\log^-|\sigma b|)^{aD_0}\).
Apply the [cyclotomic house bound](Yin_C_G0978_v1.md#statement) with \(b\) as the nonzero controlling integer.
All coefficients have bounded house independently of \(i\), hence so does \(x\).

For the construction call the preceding data the old data, using subscript zero for their rings, groups and fields.
Include the old roots \(u_{0,i}\) in the list of sequences.
Pass to a diagonal subsequence stabilizing the degrees over \(E\) generated by every finite initial segment.
Choose one fixed finite segment of maximal stabilized degree \(s\le D_0\).
For a finite list take the whole list.
Let \(M_i\) be the field generated over \(E\) by this segment, of degree \(s\) after discarding finitely many indices.
Thus each fixed sequence belongs to \(M_i\) eventually.
Use zero in place of any earlier terms outside \(M_i\).

Use the [primitive element construction](../audits/literature/Mil22/readme.md#simple-extension) with a uniform finite choice.
If the segment has \(h\) entries, take
\[
                        u_i=\sum_{j=1}^h l^{j-1}x_{ij}
\]
with a positive integer \(l\) separating its \(s\) images over \(E\).
At most \(\binom{s}{2}(h-1)\) choices fail, by comparing the polynomials in \(l\) for distinct embeddings, which must differ somewhere on the generators.
This gives \(s\) distinct images, hence degree \(s\), and we can make \(l\) fixed by passing to a subsequence.
The \(u_i\) are integral of bounded house.

Take the monic minimal polynomials \(p_i\) of \(u_i\) over \(E\).
Apply [simultaneous specialization](Yin_C_G0978_v1.md#stabilization), extending the prescribed old \(\eta_{0,i}\), to the following countable list of cyclotomic integer sequences.

* Use the coefficients of \(p_i\) and of the characteristic polynomial of each \(x_{ij}\) over \(E\) in \(M_i\).
* Include the traces of \(u_i^k x_{ij}\) from \(M_i\) to \(E\) for \(0\le k<s\).

Each sequence has bounded house by the fixed degree and elementary symmetric expressions or sums of conjugates, hence bounded length by [the mean square bound](Yin_C_G0978_v1.md#length).
Thus they are represented in \(R=\mathcal O[\Delta]\).
The polynomial \(p\) represented by the first coefficients is irreducible over \(F\).
A factorization into two monic polynomials of positive degree would specialize to one for \(p_i\) eventually, since a finite list of nonzero denominators stays nonzero.
Its discriminant is nonzero and specializes to the discriminant of \(p_i\) eventually.
Use a common tail for these fixed data.

Use the trace system of [the evaluation argument](#evaluation) with the represented traces to define \(X_j\in R[D^{-1},u]\).
Its value at \(\eta_i,u_i\) is \(x_{ij}\) for all sufficiently late \(i\) depending on \(j\), since the trace matrix specializes to the corresponding matrix for \(p_i\).
Any nonzero element of \(R[D^{-1},u]\) stays nonzero eventually by reduction to degree below \(s\), eventual nonvanishing of a nonzero coefficient and the degree of \(u_i\).
Thus the represented monic characteristic equation holds at \(X_j\) in \(L\) by evaluation on its tail.
It follows that \(X_j\in A\).

In particular the representative of the old root satisfies the old polynomial by this same test.
Irreducibility over the old field \(F_0\) gives the claimed embedding of \(L_0\).
The old integral elements go to integral elements.
Discarding finitely many indices makes the old root agree with its representative at every retained index.
By the trace denominators this gives agreement on the entire old \(A_0\), since the evaluations on the old group already agree.
For a complex specialization with nonzero old discriminant, the image of the old root is likewise a root of the specialized old polynomial and all old denominators are allowed.
This proves the restriction assertion and finishes the construction.

## Assessment history

### Decision representation

| Field | Value |
| --- | --- |
| date | 2026-12-29T12:42 |
| status | proved |
| reason | I accept both the representation and its extension. R2663 covers the trace argument and the separate specialization tails. Its cyclotomic inputs are the unchanged mathematical text accepted in C978 v1. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Representation](#statement) | The representation and extension to countably many sequences, evaluations, quantifiers, approximation, both means and the unit conclusion for nonzero elements. |
| argument | [Extension](#extend) | Countable families, degree bound, separate tails, old data, trivial start and alternative (2). |
| argument | [Coefficient rings](#integral) | Cyclotomic integers, transitivity, normality and added Laurent variables. |
| argument | [Evaluation](#evaluation) | Trace denominator, characteristic polynomial, norm, nonvanishing, embeddings and support. |
| argument | [Moments](#moment) | Vertex inequality, integrability, root weights, second moment and equality. |
| argument | [Construction](#construction) | Relative norm reduction, primitive element, simultaneous lifting, irreducibility, trace recovery and restriction. |
| dependency | [Cyclotomic bound](Yin_C_G0978_v1.md#statement) | Arbitrary fixed positive logarithmic exponent and all embeddings with uniform constants. |
| dependency | [Length](Yin_C_G0978_v1.md#length) | Bounded mean square gives bounded summand count independently of conductor. |
| dependency | [Specialization](Yin_C_G0978_v1.md#stabilization) | Countably many sums, entire prescribed group, individual tails and extension of circle characters. |
| dependency | [Joint law](Yin_C_G0978_v1.md#orbits) | Divergent orders, full product support and approximation at all late indices. |
| dependency | [Reflection](Yin_C_G0978_v1.md#reflection) | Eventual nonvanishing for each nonzero finite group ring sum. |
| dependency | [Laurent logarithm](Yin_C_G0345_v1026.md#least) | Opening argument for integrability, null zero set and primitive vertex coordinate. |
| dependency | [Cyclotomic polynomials](../audits/literature/Bel17/Yin_U001.md#bel17-u001) | Pages 6–8, degrees, minimal polynomials, integer ring comparison and prime power value at one. |
| dependency | [Finite freeness](../audits/literature/Hun74/Yin_U005.md#main-proof-chain) | IV.6.1 and IV.6.5 over the integers for subgroups and finitely generated torsion-free groups. |
| dependency | [Gauss](../audits/literature/Hun74/readme.md#primitive-products) | III.6.11 for contents over a unique factorization domain. |
| dependency | [Rouché](../audits/literature/Sha23/Yin_U001.md#rouche-disk) | Corollary 7.44 with strict comparison and multiplicities on isolating disks. |
| dependency | [Jensen](../audits/literature/Hay59/Yin_U001.md#hay59-u001) | Part I, §1.2, centered formula (1.2) with boundary zeros. |
| dependency | [Primitive element](../audits/literature/Mil22/readme.md#simple-extension) | Theorem 5.1 and Remark 5.2 for finite separable extensions over an infinite field. |
| review | [R2663](../audits/reviews/Yin_R_G2663_v1.md#finding) | Independent review including the alternative logarithmic hypothesis for integral inputs. |

## Current assessment

[Selected decision](#decision-representation)
