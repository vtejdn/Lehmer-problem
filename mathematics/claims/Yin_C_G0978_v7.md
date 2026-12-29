---
author: Yin
---

# Later corrections at bounded degree over the cyclotomic field

<a id="statement"></a>
## Enlarging the exponent lattice at the first discrepancy

On 29 December 2026 UTC I continued [the study of three directions](../strategies/Yin_S_G0057.md#cyclotomic) for Sheng Yin under [the individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) of [Lehmer's problem](../tasks/Yin_T_G0002_v1.md#contract).
In [the later extraction over number fields of bounded degree](Yin_C_G0972_v6.md#statement) there are finitely many limiting embeddings.
Here we average over the complex specializations of an integral closure.
To prove finiteness of the strict minima in a slow direction we will use a logarithmic mean, choosing among three functions according to the value at the center.

Use \(E=\mathbb Q(\mu_\infty)\), \(E\subset K_i\subset\overline{\mathbb Q}\) with \([K_i:E]\le D_0\) for a fixed \(D_0\), and [the data of C978 v2](Yin_C_G0978_v2.md#statement) with \(u_i\in K_i\).
Denote the original integral closure by \(A_0\).
Take \(0\ne a,b,c\in A_0\), and write \(a_i,b_i,c_i\) for their actual evaluations.
Take algebraic integer polynomials \(A_i,B_i,C_i\) over \(K_i\) with
\[
 a_i A_i=b_iB_i+c_iC_i,\qquad A_i(0)=C_i(0)=1,\qquad
 B_i=z^{r_i}+O(z^{r_i+1}),\quad r_i\ge0,
\]
\[
 \max_{\tau:K_i\hookrightarrow\mathbb C}
        \big(m(A_i^\tau)+m(B_i^\tau)+m(C_i^\tau)\big)\to0 .
\]
Use [logarithmic Mahler measure](../audits/literature/Den09/Yin_U001.md#mahler-measure) with probability Haar measure.

Let \(\Lambda_0\) be a free abelian group of finite rank, possibly zero, with homomorphisms \(e_i:\Lambda_0\to\mathbb Z\) separating each fixed nonzero element from zero eventually.
Take nonzero \(P,Q,T\in A_0[\Lambda_0]\) with \(aQ=bP+cT\).
Require the following.

* At every complex specialization of the original coefficient data the three Laurent polynomials have measure zero.
* For every sufficiently late \(i\) the terms of \(P,Q,T\) have nonnegative orders under \(e_i\).
  The unique initial terms are \(X^{v_i},1,1\), respectively, with \(e_i(v_i)=r_i\).
  The actual polynomials \(P_i,Q_i,T_i\), evaluated by \(\operatorname{ev}_i\) and \(X^v=z^{e_i(v)}\), have measure zero at every embedding.
* With \(f_i=B_i/A_i,\ g_i=C_i/A_i\) we have
  \[
        J_i=\operatorname{ord}_0(f_i-P_i/Q_i)<\infty,\qquad
                                 \|e_i\|=o(J_i).                    \tag{1}
  \]
  Here and below any fixed basis can be used to measure a homomorphism.

Then on a subsequence enlarge the coefficient data as in [C978 v2](Yin_C_G0978_v2.md#extend), with integral closure \(A\supset A_0\).
We obtain a nonzero \(Z\in A\), a free abelian group \(\Gamma\supset\Lambda_0\) of strictly greater finite rank, homomorphisms \(d_i:\Gamma\to\mathbb Z\), \(\lambda:\Gamma\to\mathbb R\), and formal series \(U,V\) on \(\Gamma\) over \(A\) with constant terms one, such that
\[
  d_i|_{\Lambda_0}=e_i\ \text{eventually},\qquad d_i/J_i\to\lambda,
  \qquad \lambda|_{\Lambda_0}=0,\qquad
  d_i(v)\ne0\ \text{eventually for each fixed }v\ne0,
\]
\[
   aQ=bPU+cTV,\qquad \Gamma=\langle\Lambda_0,\operatorname{supp}U\rangle .
                                                                    \tag{2}
\]
For some \(\delta>0\) and a fixed norm we have
\[
 \lambda(v)\ge\max(1,\delta\|v\|)\quad
        (v\in\operatorname{supp}(U-1)\cup\operatorname{supp}(V-1)).
                                                                    \tag{3}
\]
In particular only finitely many terms lie below any fixed weight bound.

With \(H=PU,\ H^\dagger=TV\), scale \(N_i=J_i\) and homomorphisms \(d_i\), all the hypotheses of [C978 v4](Yin_C_G0978_v4.md#statement) hold.
In particular the initial terms of \(H,H^\dagger,Q\) are the same as those of \(P,T,Q\) and at the actual evaluations
\[
   \frac{\operatorname{ord}_0(f_i-H_i/Q_i)}{J_i}\to\infty,\qquad
   \frac{\operatorname{ord}_0(g_i-H_i^\dagger/Q_i)}{J_i}\to\infty .
\]
This covers \(\Lambda_0=0,\ P=Q=T=1\) even for bounded \(J_i\).

<a id="transfer"></a>
## Stabilizing a pair of logarithms and their exponentials

The finite support of \(P\) gives \(r_i=o(J_i)\).
As in [the two logarithms of C972 v6](Yin_C_G0972_v6.md#logarithms), put
\[
           U_i^*=\frac{z^{-r_i} B_i Q_i}{z^{-r_i} A_i P_i},\qquad
           V_i^*=\frac{C_i Q_i}{A_i T_i}.
\]
Their constant terms are one and their differences from one have orders \(J_i-r_i,J_i\) since all three scalars are nonzero eventually.
Use [the product of the three discrepancies in C978 v5](Yin_C_G0978_v5.md#triples) for \(Z_i^*\), a nonzero algebraic integer of bounded house.
That argument can be applied over finite fields of definition as in [C978 v6](Yin_C_G0978_v6.md#statement).
For \(m=1,2,\ldots\) list the positions of nonzero coefficient pairs of \(\log U_i^*,\log V_i^*\) in
\[
                      mJ_i/2\le n<(m+1)J_i/2 .
\]
These cover all nonzero pairs eventually.
Use [estimate (2) of C978 v5](Yin_C_G0978_v5.md#statement) with \(L=2m+2\) for each of the two orders.
For each fixed \(m\), eventually the count plus the sum of absolute coefficients at any embedding \(\tau\) is bounded by
\[
           \exp(C\log^3(2m+4))(1+\log^-|\tau Z_i^*|).
\]
The count itself has the same bound without the logarithmic factor.
The denominators are cleared by \(\operatorname{lcm}(1,\ldots,2m+2)\).

Use [the selection in C972 v6](Yin_C_G0972_v6.md#transfer) on these positions, stabilizing also which individual coefficients vanish.
This gives labels with sequences \(n_{j,i}\) in each interval in increasing order.
The counts are fixed on tails, the first positions are among the labels and normalized limits exist.
The signs, including zero, of all fixed integer combinations of the labels and the images under \(e_i\) of an old basis stabilize by countable diagonal selection.
Write \(\Gamma\) for the group of these sequences modulo eventual equality, generated by \(\Lambda_0\) and \(\gamma_j=[n_{j,i}]\).
The old lattice embeds by separation.
The group is torsion-free and carries the weight \(\lambda\) given by limits after division by \(J_i\).
This vanishes on \(\Lambda_0\) and is at least one on all labels.
There are only finitely many ordered words in labels of bounded total weight.

Use [the extension in C978 v2](Yin_C_G0978_v2.md#extend) for \(Z_i^*\) and all the label coefficients with the indicated denominators cleared.
Include also both coefficients of \(U_i^*,V_i^*\) at a representative index of each class in the semigroup of nonempty sums of the \(\gamma_j\).
These coefficients are integral by formal division.
For each such class the normalized index is bounded on a tail, so its coefficients are polynomials with fixed rational denominators in a bounded list of logarithm coefficients from a fixed finite set of intervals, with only boundedly many possible words and lengths.
Thus the logarithmic alternative (2) there applies to all these sequences with \(Z_i^*\) as controller and constants allowed to depend on the sequence.
Fill missing initial entries with zero and start on a tail where \(Z_i^*\ne0\).

Write \(Z^*\) for the lifted controller and \(u_j,v_j\) for the lifted pairs after restoring their integer denominators.
Put
\[
  L_U=\sum_j u_j X^{\gamma_j},\qquad L_V=\sum_j v_j X^{\gamma_j},
                \qquad U=\exp L_U,\quad V=\exp L_V.
\]
Use the finite word argument in [C972 v6](Yin_C_G0972_v6.md#transfer).
For each fixed \(M\ge1\), truncate at weight \(M+1\) and use representative indices.
These polynomials after actual evaluation agree through \(\lfloor MJ_i\rfloor\) with \(U_i^*,V_i^*\), respectively, for all sufficiently late \(i\).
Indeed every word contributing at an actual index in range has length at most \(2M\), with letters from finitely many fixed intervals.
On these candidates together with the formal words of weight at most \(M+1\), all coefficients have their prescribed actual values eventually and all equalities of indices stabilize.
Weights above \(M+1\) on this finite list give no term in range eventually.

At each fixed class this identifies the exponential coefficients with the indicated integral lifts by [eventual nonvanishing](Yin_C_G0978_v2.md#evaluation) after clearing integer denominators.
The same recovery after old shifts, all of size \(o(J_i)\), gives \(aQ=bPU+cTV\) by the exact identity at the actual indices for \(U_i^*,V_i^*\).
For this test one takes the cutoff above the weight of the class being checked and allows one more unit of weight for the shifts.
The coefficient of \(V-1\) at \([J_i]\) is nonzero.

At each occupied class \(\alpha\) of \(\Gamma/\Lambda_0\) in \(U-1,V-1\), remove a common representative monomial.
The remaining coefficients \(U_\alpha,V_\alpha\) are Laurent polynomials over \(A\) on \(\Lambda_0\), by finiteness at each weight.
We have \(bP U_\alpha=-cT V_\alpha\), so the sets of occupied classes coincide.
Denote this set by \(\mathcal E\).
Both logarithms are recovered formally from the two corrections.
Thus the labels belong to the semigroup generated by the nonconstant supports, and \(U\) together with the old lattice generates \(\Gamma\), proving the last assertion of (2).

Let \(Z=abc Z^*D_{\rm old}\) with \(D_{\rm old}\) the old discriminant.
For every complex specialization \(\omega\) of the new data with \(Z_\omega=\operatorname{ev}_\omega Z\ne0\), use subscripts \(\omega\) for coefficient evaluations.
Such specializations restrict to old ones.
Choose [approximating embeddings](Yin_C_G0978_v2.md#evaluation) and extend them to \(K_i\).
At them the controllers tend to \(Z^*_\omega\ne0\), so for each fixed \(m\) the bound for the interval passes to the limit.
For any \(s>0\) it follows that
\[
           \sum_j (|u_{j,\omega}|+|v_{j,\omega}|)
                             e^{-s\lambda(\gamma_j)}<\infty .         \tag{4}
\]
As in (8) of C972 v6 this gives absolute convergence for \(U,V\) and their inverses at any character times \(e^{-t\lambda}\), \(\Re t>0\), with nonzero values, holomorphic dependence on \(t\), and uniform convergence to one over characters as \(\Re t\to\infty\).

<a id="fiber"></a>
## Finitely many generators modulo the old lattice

For every nonzero Laurent polynomial \(R\) on a free lattice of finite rank with coefficients in \(A\), the log modulus after evaluation at \(\omega\) and a Haar character is integrable over this product, and
\[
                        \mathbb E_\omega m(R_\omega)\ge0.            \tag{5}
\]
Indeed each coefficient has bounded modulus by the monic root bound in [C978 v2](Yin_C_G0978_v2.md#evaluation).
For a vertex coefficient \(u\), the [vertex estimate](Yin_C_G0345_v1026.md#least) gives \(m(R_\omega)\ge\log|u_\omega|\) almost surely.
The latter logarithm is integrable and has nonnegative mean by [C978 v2](Yin_C_G0978_v2.md#moment).
Together with the bounded positive parts this proves both assertions.
If \(m(R_\omega)=0\) almost surely, every vertex coefficient therefore has modulus one at every complex specialization by that same result.
Apply this to \(P,T,Q\).
Where \(Z_\omega\ne0\) each has measure zero.
At every primitive coordinate separating its support, for every phase of the remaining variables, all nonzero roots in that coordinate are on the unit circle by [Jensen from the two ends and persistence](Yin_C_G0972_v6.md#fiber).

Consider the primitive classes \(\mathcal P\subseteq\mathcal E\) not expressible as sums of two or more elements of \(\mathcal E\).
At almost every pair \((\omega,\chi)\) of coefficient specialization and old character the three polynomial values are nonzero and \(Z_\omega\ne0\).
On the fiber of characters of \(\Gamma\) over \(\chi\), use the [first square sum of C972 v6](Yin_C_G0972_v6.md#fiber) with
\[
 h_0=\frac{b_\omega P_\omega(\chi)}{a_\omega Q_\omega(\chi)},\qquad
              h=h_0U_\omega,\qquad 1-h=(1-h_0)V_\omega
\]
where the latter two substitutions include damping as in (4).
We have \(h_0\notin\{0,1\}\), the two omissions and uniform convergence at the right end by (4).
That argument allows countable groups and torsion in the quotient.
It gives, for any finite list of \(n\ge1\) distinct primitive classes,
\[
           \sum_{\alpha\ {\rm listed}}|U_{\alpha,\omega}(\chi)|^2
                      \le 4(C+|\log|h_0||)^2
\]
with absolute \(C>0\).
The mean of \(|\log|h_0||\) over \(\omega,\chi\) is finite by (5) and the scalar case of its proof.
The logarithm of the geometric mean of the \(n\) moduli has nonnegative integral by (5), so
\[
           \sqrt n\le2\big(C+\mathbb E_{\omega,\chi}|\log|h_0||\big)
\]
by the arithmetic-geometric mean inequality and concavity.
Hence \(\mathcal P\) is finite and generates \(\mathcal E\) additively by descent in weight.
Thus \(\Gamma\) is finitely generated and torsion-free, hence free, of strictly greater rank than \(\Lambda_0\) since \(\lambda([J_i])=1\).
Taking representatives on a basis defines \(d_i\) with the asserted convergence, separation and restriction on the old basis, preserving all the finite coefficient comparisons.

<a id="minima"></a>
## A uniform estimate for strict minima

If \(\Lambda_0=0\), (3) follows by bounding the norm divided by weight on the finite generating set \(\mathcal P\).
Otherwise take a splitting \(\Gamma=\Lambda\oplus L'\) with \(\Lambda\) the saturation of \(\Lambda_0\).
The old polynomials have the same measures on \(\Lambda\), since restriction of characters preserves Haar probability.
Use [the separating coordinates and orders of C972 v6](Yin_C_G0972_v6.md#cone).
Fix a primitive integer coordinate on \(\Lambda\) separating the distinct exponents of the old support union.
Let \(x\) be its variable, \(\eta\) the remaining phases on \(\Lambda\), and \(p,t_0,q_0\) the lowest orders of \(P,T,Q\) in \(x\).
These orders are unchanged at every allowed \(\omega\) with \(Z_\omega\ne0\) by the vertex conclusion.
Use
\[
 (B,W)=
 \begin{cases}
 (cT/(aQ),V) & t_0>p=q_0,\\
 (aQ/(bP),U^{-1}) & q_0>p=t_0,\\
 (bP/(aQ),U) & p>t_0=q_0\ \text{or}\ p=t_0=q_0 .
 \end{cases}
\]
At least two of the orders are minimal by the relation.
For \(Z_\omega\ne0\) write
\[
 B_\omega(x,\eta)=x^r(\beta_\omega(\eta)+O(x)),\qquad
                   |\beta_\omega(\eta)|=k_\omega>0 .
\]
Then \(r\ge0\), and \(k_\omega\) is the modulus of the indicated ratio of scalars among \(a,b,c\) at \(\omega\), by the extreme coefficients of modulus one.
If \(r=0\) the lowest monomials have identical exponent vectors by separation.
Then \(\alpha=B_\omega(0,\eta)=\beta_\omega\) is independent of \(\eta\), with \(\alpha\notin\{0,1\}\).
In both cases \(B_\omega\) omits zero and one in the punctured disk by the root locations and the relation.
On the circle away from the zeros of \((PTQ)_\omega\) the two omissions hold for \(B_\omega W_\omega\) at every character on \(L'\) and every positive damping depth, by (2) and (4).

Write \(W=1+\sum_{v\in\mathcal A}W_vY^v\) in monomials of \(L'\), using its nonconstant support in this group.
Each \(W_v\) is a Laurent polynomial on \(\Lambda\) over \(A\), also for \(U^{-1}\) by formal inversion.
Let \(h_v\) be its least order in \(x\) and \(H_v\) the corresponding coefficient.
Use the set \(\mathcal D\) of indices satisfying
\[
           h_v<\sum_{j=1}^m h_{v_j}
         \quad\text{for every }v=\sum_{j=1}^m v_j,\quad
                               m\ge2,\quad v_j\in\mathcal A .
\]
We may work almost surely in \(\omega\) with all nonzero elements of the countable ring \(A\) remaining nonzero.
Thus these orders and supports are unchanged.
I claim that for any finite \(I\subseteq\mathcal D\), with an absolute constant,
\[
           \sum_{v\in I}\int |H_{v,\omega}(\eta)|^2\,d\eta
                          \le C_1\big(k_\omega^{-2}+k_\omega^2\big).    \tag{6}
\]

Use [estimate (10) of C972 v6](Yin_C_G0972_v6.md#cone) before the arithmetic step.
All its analytic hypotheses were checked above, including local finiteness, (4) and the two omissions.
Its bound for this choice of \((B,W)\) is
\[
             (1-|q|^2)|\mathcal J'(q)|^2/k_\omega^2 ,
\]
where \(\mathcal J\) is the [cusp coordinate](Yin_C_G0345_v1025.md#lift) and \(q\) is a lift of the central value.
If \(r>0\), use \(q=0\).
For \(r=0\), a lift with bounded derivative can always be used when the center belongs to
\[
                \{z:|z|\le2,\ |z-1|\ge1/2\}.
\]
Indeed each such point has a local inverse, including zero by simplicity, so compactness gives finitely many inverse neighborhoods with bounded derivative of \(\mathcal J\) at the lifted points.
This proves (6) in these cases.

Two further choices handle all other centers at \(r=0\).
Both have the same analytic hypotheses by the identities for the two omitted values, the root locations and convergence also for inverse corrections.
The proof of (10) there uses the regular center through a local inverse and the strict inequalities on the listed terms, so it applies to these choices as well.

* For \(|1-\alpha|<1/2\) take \((1-B,V)=(cT/(aQ),V)\).
  The supports in \(L'\) and least orders agree with those of \(U\) by \(bP U_v=-cT V_v\) and \(p=t_0\).
  The leading coefficients of \(V_v\) at \(\omega\) are \(-\alpha H_{v,\omega}/(1-\alpha)\) by the same identity.
  The new center \(1-\alpha\) belongs to the compact set.
  Multiplying the resulting estimate by \(|1-\alpha|^2/|\alpha|^2\) gives (6).
* For \(|\alpha|>2\) take \((1/B,U^{-1})\) with center \(1/\alpha\) in the same compact set.
  Every listed strict minimum for \(U\) is still strict for \(U^{-1}\) and its leading coefficient changes sign.
  Indeed the linear term in the inverse gives the negative of that coefficient and every product of two or more nonconstant terms at this index has strictly greater order.
  A decomposition using at least two nonconstant inverse coefficients likewise expands into such products, so its order is strictly greater too.
  All expansions at a fixed index are finite by the positive weight bound.
  The estimate for this center gives (6) with right side \(C_1|\alpha|^2\) alone.

For each listed \(v\) choose a nonzero coefficient \(u_v\in A\) of \(H_v\).
By orthogonality the integral in (6) dominates \(|u_{v,\omega}|^2\).
For \(n=|I|\ge1\) take geometric means, logarithms and expectation to get
\[
  \log n\le
   \mathbb E_\omega\log\big(C_1(k_\omega^{-2}+k_\omega^2)\big)
      -\frac{2}{n}\sum_{v\in I}\mathbb E_\omega\log|u_{v,\omega}|
   \le \log(2C_1)+2\mathbb E_\omega|\log k_\omega|<\infty .
\]
Here (5) for scalars gives nonnegative means in the sum and logarithmic integrability of the scalar ratio.
This proves finiteness of \(\mathcal D\).

<a id="cone"></a>
## Passing from strict minima to all specializations

Finish [the cone argument in C972 v6](Yin_C_G0972_v6.md#cone) over the integral domain \(A\).
Bound \(\|v\|/\lambda(v)\) and \(-h_v/\lambda(v)\) on the finite set of strict minima.
At every other occupied index some decomposition has sum of least orders at most \(h_v\), so the bounds pass to all indices by induction on the integer part of the weight.
They persist under inversion by addition of exponents.
The identity \(bP U_v=-cT V_v\) at each nonzero index transfers the bounds between \(U,V\), since the least orders differ by a fixed integer and the weights are at least one.
Using both signs of a basis of the real dual on \(\Lambda\) consisting of primitive separating coordinates gives (3) by equivalence of norms.

On the entire semigroup generated by the nonconstant supports, eventually \(d_i(v)\ge J_i\lambda(v)/2\) by (3) and convergence on a basis.
As in [the final substitutions of C972 v6](Yin_C_G0972_v6.md#phases), this gives finite fibers and only fixed finite sets of terms at each bounded normalized degree.
This remains true after the fixed old shifts.
They have nonnegative orders, and the sums \(PU,TV\) have exactly the stated initial terms because the corrections have constant term one and strictly positive orders otherwise.
Applying the finite coefficient agreement above through \(2MJ_i\) gives agreement for the full \(U_i,V_i\) through \(MJ_i\), as weights above \(2M+1\) contribute only later.
The formulas for \(U_i^*,V_i^*\) give the two order limits.

At every \(\omega\) with \(Z_\omega\ne0\), (4) and the uniform cone estimate give absolute local uniform convergence of the two logarithms under every substitution \(X^v=\rho(v) z^{d_i(v)}\) on the open disk, with \(\rho\) any character.
Thus the two corrections have no zeros there.
For positive old rank take the primitive coordinate in the direction of \(e_i\), separating the old supports eventually.
The unit circle root conclusion after (5) applies with every transverse phase, followed by a rotation and a power substitution.
This gives no nonzero interior zeros of any of the three old entries, also immediate for old rank zero.
Since \(Q\) has constant term one, the quotients \(PU/Q,TV/Q\) have exactly the holomorphy and zero restrictions required.
All final index thresholds here come from separation on fixed finite sets or the inequality on the entire cone, independently of \(\omega,\rho\).
The estimate \(\|d_i\|=O(J_i)\) and the measure hypothesis complete the verification for C978 v4.

## Assessment history

### Decision increase

| Field | Value |
| --- | --- |
| date | 2026-12-29T13:18 |
| status | proved |
| reason | I accept the extraction with the larger lattice. The three choices of center control the logarithm of the bound for every finite list of strict minima. R2670 checks the changes of correction and the uniform cone needed for reduction. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All hypotheses and conclusions, (1)–(3), subsequence, generation, rank, bounded discrepancy and both order limits. |
| argument | [Transfer](#transfer) | Both orders, controller, intervals, countable integral extension, finite recovery, identity, generation and convergence in (4). |
| argument | [Fibers](#fiber) | Joint logarithmic integrability and (5), vertices, roots, primitive projections, finite rank and representatives. |
| argument | [Strict minima](#minima) | Splitting, all centers, both omissions, uniform estimate (6), changes of correction and logarithmic averaging. |
| argument | [Cone](#cone) | Induction, signed coordinates, uniform thresholds, degree cutoffs, quotients, all twists and C978 v4 hypotheses. |
| dependency | [C978 v2 data](Yin_C_G0978_v2.md#statement) | Coefficient fields, integral closures, both evaluations, probability and discriminants. |
| dependency | [C978 v2 extension](Yin_C_G0978_v2.md#extend) | Countable integral sequences under (2), degree, separate tails, old evaluations and complex restriction. |
| dependency | [C978 v2 evaluation](Yin_C_G0978_v2.md#evaluation) | Monic bound, eventual and almost sure nonvanishing, full support and approximating embeddings. |
| dependency | [C978 v2 moments](Yin_C_G0978_v2.md#moment) | Integrable scalar logarithms, nonnegative mean and equality at every specialization. |
| dependency | [C978 v4 statement](Yin_C_G0978_v4.md#statement) | Modified coefficient ring, actual maps, averaging and simultaneous analytic hypotheses with the exceptional factor. |
| dependency | [C978 v5 statement](Yin_C_G0978_v5.md#statement) | Estimate (2), count, pointwise sums, denominators and fixed-cutoff quantifiers. |
| dependency | [C978 v5 triples](Yin_C_G0978_v5.md#triples) | Second application with three nonzero minors, bounded product and both cleared pairs. |
| support | [C978 v6 statement](Yin_C_G0978_v6.md#statement) | Number fields of definition and extension of embeddings only. |
| support | [C972 v6 statement](Yin_C_G0972_v6.md#statement) | Comparison with bounded absolute degree and the fixed limiting number field. |
| dependency | [C972 v6 logarithms](Yin_C_G0972_v6.md#logarithms) | Normalized quotients in (6) and their first coefficients. |
| dependency | [C972 v6 transfer](Yin_C_G0972_v6.md#transfer) | Labels, sign tests, finite words, equal weights, old shifts, generation and the use of (8). |
| dependency | [C972 v6 fibers](Yin_C_G0972_v6.md#fiber) | Jensen from both ends, regular characters, first square sum and descent in weight. |
| dependency | [C972 v6 cone](Yin_C_G0972_v6.md#cone) | Four order cases, analytic part of (10), strictness, induction and transfer to both series. |
| dependency | [C972 v6 phases](Yin_C_G0972_v6.md#phases) | Degree inequality, convergence, all old phases and enlarged prefix. |
| dependency | [Vertex estimate](Yin_C_G0345_v1026.md#least) | Opening Laurent logarithm argument, exposing a vertex and root persistence. |
| dependency | [Cusp coordinate](Yin_C_G0345_v1025.md#lift) | Period two, simplicity at zero and inverse germs. |
| dependency | [Mahler convention](../audits/literature/Den09/Yin_U001.md#mahler-measure) | Natural logarithm, probability Haar measure and monomial invariance. |
| review | [R2670](../audits/reviews/Yin_R_G2670_v1.md#finding) | Independent review of the transfer, integral estimates, rank growth and simultaneous phase assertions. |

## Current assessment

[Selected decision](#decision-increase)
