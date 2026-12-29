---
author: Yin
---

# Rational reduction when the coefficient limits have bounded relative degree

<a id="statement"></a>
## The same support bound after a field extension

On 29 December 2026 UTC I continued [the study of three directions](../strategies/Yin_S_G0057.md#cyclotomic) for Sheng Yin under [the individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) of [Lehmer's problem](../tasks/Yin_T_G0002_v1.md#contract).
I asked the delegate who developed [the cyclotomic reduction](Yin_C_G0978_v3.md#statement) to examine the denominator problem over finite extensions as well.
The proof below uses the delegate's suggestion of a relative norm before descending the primes.

Use [the coefficient data and evaluations of C978 v2](Yin_C_G0978_v2.md#statement).
In particular \(E=\mathbb Q(\mu_\infty)\), \(R=\mathcal O[\Delta]\) with \(\mathcal O\) the ring of integers of \(E\), \(F=\operatorname{Frac}R\) and \(A\) is the integral closure of \(R\) in the finite extension \(L=F(u)\).
Let \(\Gamma\), \(e_i\) and \(N_i\) be as in [C978 v3](Yin_C_G0978_v3.md#statement).
Use the hypotheses and conclusions of that result with the following changes.

* Replace the group ring of coefficients by \(A\) and its fraction field by \(L\).
  The input polynomials \(A_i,B_i,C_i\) now have arbitrary algebraic integer coefficients.
  Average their measures over the embeddings of a number field containing the input data at \(i\).
* Apply \(\operatorname{ev}_i\) to obtain the actual coefficients.
  For the complex specializations use \(\operatorname{ev}_\omega\) on \(A\) and any character \(\rho\) on \(\Gamma\), thus sending each \(h_v X^v\) to
  \(\operatorname{ev}_\omega(h_v)\rho(v)z^{e_i(v)}\).
  The analytic hypotheses on the two quotients are required for every such specialization with \(\operatorname{ev}_\omega Z\ne0\), for one fixed \(0\ne Z\in A\).

Then all conclusions hold, with the same absolute support bound \(B\) for the first presentation, independent of \(L/F\).
The notation \(A_i\) for the first input polynomial is unrelated to the integral closure \(A\).
In particular, when \(J_i/N_i\to\infty\) with \(J_i\) finite, on a subsequence we obtain
\[
  0\ne P_*,Q_*\in A[\Gamma],\qquad Q_*H=P_*Q,\qquad
           |\operatorname{supp}P_*|+|\operatorname{supp}Q_*|\le B ,
\]
where the supports are in \(\Gamma\).
After reduction we obtain
\[
   0\ne P',Q',T'\in A[\Gamma],\qquad
   Q'H=P'Q,\quad Q'H^\dagger=T'Q,\quad aQ'=bP'+cT' .
\]
Here \(P',Q'\) are coprime over \(L[\Gamma]\).
The three reduced polynomials have the initial monomials of \(H,Q,H^\dagger\), respectively.
The zero measure conclusions on the torus of \(\Gamma\) and for the one-variable specializations hold for **every** complex specialization of the coefficient data, even when \(\operatorname{ev}_\omega Z=0\).

<a id="positions"></a>
## Comparison and lifting

All evaluations of any fixed nonzero elements of \(A\) are eventually nonzero at the actual indices, by [C978 v2](Yin_C_G0978_v2.md#evaluation).
In particular this holds simultaneously for \(a,b,c,Z\).
All actual series coefficients are algebraic integers and any embedding of \(\overline{\mathbb Q}\) applies to their values by a complex specialization.
Indeed the first two coordinates come from restriction to \(E\) and composition with \(\eta_i\), and the last is the image of \(u_i\).
The character on \(\Gamma\) for these evaluations is trivial.

Consequently the [comparison of C978 v3](Yin_C_G0978_v3.md#comparison) applies also in this setting.
For infinite order the identities persist at every embedding, and after dividing the common factor the omission argument gives the conclusion at once.
For finite order choose a number field containing the input coefficients, the three scalars and the three nonzero algebraic integer leading coefficients of the minors at order \(J_i\).
Each embedding extends to \(\overline{\mathbb Q}\) by [successive extension](Yin_C_G0944_v15.md#valuation) through finite extensions.
The same initial terms, omissions and averaged norm inequalities apply, so the estimate at depth \(1/\lfloor J_i/2\rfloor\) and [the absolute Taylor bound](Yin_C_G0975_v3.md#statement) give the same bound on the number of positions.
By [the linear equations on those positions](Yin_C_G0978_v3.md#lifting) we obtain \(P_*,Q_*\).
Indeed the matrices have entries in \(A\), fixed nonzero minors stay nonzero eventually, and we can clear denominators in \(A\) since \(L\) is its fraction field.

<a id="relative"></a>
## Taking the relative norm before descending the primes

The case \(\Gamma=0\) gives the constant triple of ones.
For \(\Gamma\ne0\) use the [cancellation and grading of C978 v3](Yin_C_G0978_v3.md#grading) over \(L\).
Thus the denominator \(Q'\) has been normalized by its fixed lowest term on a further subsequence.
For any sufficiently late index on it, take the positive generator \(d\) of \(e_i(\Gamma)\), put \(\Lambda=\ker e_i\), and take \(w\in\Gamma\) with \(e_i(w)=d\).
With \(x=X^w\) we have
\[
  f=H/Q,\quad g=H^\dagger/Q\in A[\Lambda][[x]],\qquad Q'\in1+xL[\Lambda][x],
  \qquad Q'f=P',\quad Q'g=T'.
\]
This gives all the claimed identities and initial terms over \(L\).
The coprime pair \(P',Q'\) over \(L[\Gamma]\) is coprime in \(\operatorname{Frac}(L[\Lambda])[x]\) by the same argument as there using \(Q'(0)=1\).
Clearing a [Bézout identity](../audits/literature/Hun74/Yin_U007.md#hun74-principal-ideals) gives
\[
           0\ne D_0=UQ'+VP'\in A[\Lambda],\qquad U,V\in A[\Lambda][x].
\]
Thus \(Q'S=D_0\) with \(S=U+Vf\in A[\Lambda][[x]]\).

Take the product \(N\) over all embeddings of \(L\) over \(F\) into an algebraic closure, fixing every variable.
We obtain
\[
   N(Q')\in1+x F[\Lambda][x],\quad
   N(S)\in R[\Lambda][[x]],\quad
   N(Q')N(S)=N(D_0)\in R[\Lambda]\setminus\{0\}.                    \tag{1}
\]
Indeed each coefficient uses finitely many sums and products and is invariant under permutation of the embeddings by the Galois group of a splitting field.
Equivalently, writing each input coefficient in the power basis, each resulting scalar is a symmetric polynomial in the \(s\) roots with coefficients in \(F\).
For \(S,D_0\) the resulting scalars are also integral over \(R\), so use [normality](Yin_C_G0978_v2.md#integral).

We can now apply exactly the [intersection step (7)](Yin_C_G0978_v3.md#grading) and [prime descent](Yin_C_G0978_v3.md#norm) to (1).
Choose a finite cyclotomic field \(K\) and a finitely generated subgroup \(\Delta_0\le\Delta\) large enough for \(N(Q')\) over \(\operatorname{Frac}(K[\Delta_0])\) and \(N(D_0)\) over \(\mathcal O_K[\Delta_0]\).
Recursion by the constant one puts the coefficients in \(x\) of \(N(S)\) in \(\operatorname{Frac}(K[\Delta_0\oplus\Lambda])\).
Their membership in \(R[\Lambda]\) gives membership in \(\mathcal O_K[\Delta_0\oplus\Lambda]\) by that intersection.
Taking the second product over \(K/\mathbb Q\) and descending the primes as there gives
\(N(Q')\in R[\Lambda][x]\).

To conclude, send \(X^v\) to \(z^{e_j(v)}\) for one sufficiently late \(j\) separating the support of \(Q'\), with zero uniquely minimal there.
This works for all its relative conjugates, which have the same support.
We obtain polynomials of constant one whose product belongs to \(R[z]\).
Reversing the product gives a monic polynomial over \(R\).
The coefficients of the specialized \(Q'\), by reversing its own factor, are integral over \(R\) as elementary symmetric expressions up to signs in a sublist of those roots.
Separation now gives \(Q'\in A[\Gamma]\).
The identities with \(f,g\) put \(P',T'\) there as well.

<a id="measure"></a>
## Passing to every complex specialization

Fix any sufficiently late grading used above.
Almost surely in \(\omega\), both \(Z\) and a fixed nonzero coefficient of \(D_0\) have nonzero image by [C978 v2](Yin_C_G0978_v2.md#evaluation).
For each such \(\omega\), almost every character \(\theta\) of \(\Lambda\) gives \(D_0\ne0\) by [logarithmic integrability](Yin_C_G0345_v1026.md#least).
At these choices apply the [disk argument of C978 v3](Yin_C_G0978_v3.md#measure) with \(\rho|_\Lambda=\theta,\ \rho(w)=1\).
The specialized Bézout identity excludes any common root of \(P',Q'\) in \(x\).
Holomorphy and the two omissions after \(x=z^d\) therefore exclude nonzero interior zeros of all three entries.

The full measure set of these choices is dense by the full support in [C978 v2](Yin_C_G0978_v2.md#evaluation) and that of Haar probability.
Coefficients depend continuously on \((\omega,\theta)\), and the initial monomials always give first coefficients of modulus one.
Hence the same Rouché argument as in C978 v3 excludes nonzero interior zeros at every choice.
Jensen in \(x\), followed by integration in \(\theta\) or by the substitution \(x=\rho(w)z^d\), gives both zero measure assertions.
This includes the actual evaluations at all sufficiently late indices.

## Assessment history

### Decision norm

| Field | Value |
| --- | --- |
| date | 2026-12-29T12:48 |
| status | proved |
| reason | I accept the reduction over the integral closure. The relative norm preserves the power series identity, allowing the cyclotomic descent before a separating specialization recovers the coefficients. R2665 covers this change and the use of full support on the allowed specializations. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C978 v4 statement](#statement) | All inherited and modified hypotheses, both order cases, subsequences, support bound, identities, initial terms and measures. |
| argument | [C978 v4 positions](#positions) | Embeddings, integral leading coefficients, absolute estimates, congruences, lifting and clearing denominators. |
| argument | [C978 v4 relative norm](#relative) | Grading, cancellation, Bézout, (1), intersection, both products, prime descent and recovery of all integral coefficients. |
| argument | [C978 v4 measure](#measure) | Almost sure nonvanishing, all allowed phases, disk zeros, integration and actual embeddings. |
| dependency | [C978 v2 statement](Yin_C_G0978_v2.md#statement) | Coefficient data, discriminant, actual and complex evaluations and probability. |
| dependency | [C978 v2 integral](Yin_C_G0978_v2.md#integral) | Normality of the base ring, closure under integral operations and Laurent coefficients. |
| dependency | [C978 v2 evaluation](Yin_C_G0978_v2.md#evaluation) | Trace denominator, integrality, nonvanishing, continuity and full support. |
| dependency | [C978 v3 statement](Yin_C_G0978_v3.md#statement) | Quantifiers, grading and scale assumptions, order, omissions, normalization, support and measures. |
| dependency | [C978 v3 comparison](Yin_C_G0978_v3.md#comparison) | Infinite agreement and finite family of embeddings, minors, heights and (4). |
| dependency | [C978 v3 lifting](Yin_C_G0978_v3.md#lifting) | Position selection, (5), ranks over the fraction field and nonvanishing. |
| dependency | [C978 v3 grading](Yin_C_G0978_v3.md#grading) | Normalization, (6), Laurent coprimality, Bézout and intersection (7). |
| dependency | [C978 v3 norm](Yin_C_G0978_v3.md#norm) | Cyclotomic product, primitive polynomial, all primes, separating substitution and reversal. |
| dependency | [C978 v3 measure](Yin_C_G0978_v3.md#measure) | Holomorphic identities, omissions, root persistence and circle means. |
| dependency | [C944 v15 embeddings](Yin_C_G0944_v15.md#valuation) | Choice of roots in characteristic zero, equal multiplicities and norm. |
| dependency | [C975 v3 statement](Yin_C_G0975_v3.md#statement) | Arbitrary number field, finite maxima, depth, contact, normalization and degree-independent support bound. |
| dependency | [C345 v1026 logarithm](Yin_C_G0345_v1026.md#least) | Integrability and the null zero set of a nonzero Laurent polynomial. |
| dependency | [Hun74 U007](../audits/literature/Hun74/Yin_U007.md#hun74-principal-ideals) | Polynomial example, III.3.9 and III.3.11 for Bézout over a field. |
| review | [R2665](../audits/reviews/Yin_R_G2665_v1.md#finding) | Independent review of both orders, integrality, support before cancellation and the measure conclusions. |

## Current assessment

[Selected decision](#decision-norm)
