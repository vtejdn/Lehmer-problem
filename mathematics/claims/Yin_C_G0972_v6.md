---
author: Yin
---

# Later corrections over number fields of bounded degree

On 29 December 2026 UTC I used draft D176 to investigate the [rotation test](../strategies/Yin_S_G0057.md#rotations) as a research delegate for Sheng Yin under [the individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) of [Lehmer's problem](../tasks/Yin_T_G0002_v1.md#contract).
The question is whether the [later extraction for a fixed integral relation](Yin_C_G0345_v1035.md#relative) still gives a strict cone and holomorphic specializations at every phase when the fields of the input polynomials vary with bounded degree.
The main researcher suggested stabilizing the logarithms before exponentiation and using all embeddings in the two finiteness arguments.

<a id="statement"></a>
## Correction at the first discrepancy with an earlier quotient

Let \(K_i\subset\mathbb C\), \(i\ge2\), be number fields containing a fixed field \(K_0\) and satisfying \([K_i:\mathbb Q]\le D\).
Use [logarithmic Mahler measure](../audits/literature/Den09/Yin_U001.md#mahler-measure) with probability Haar measure and write \(\mathbb E_K\) for the uniform mean over embeddings of \(K\) into \(\mathbb C\).
Take fixed \(a,b,c\in K_0^\times\) and \(A_i,B_i,C_i\in\mathcal O_{K_i}[z]\) with
\[
 aA_i=bB_i+cC_i,\qquad A_i(0)=C_i(0)=1,\qquad
 B_i=z^{r_i}+O(z^{r_i+1}),\qquad r_i\ge0,
\]
\[
 \mu_i=\mathbb E_{K_i}\big(m(A_i^\sigma)+m(B_i^\sigma)+m(C_i^\sigma)\big)\to0 .
\]
Here \(\sigma\) acts on coefficients.
The three summands are nonnegative by [Jensen's formula](../audits/literature/Hay59/Yin_U001.md#hay59-u001) after removal of the initial monomial.
Thus bounded degree makes this limit equivalent to convergence to zero uniformly over the embeddings.

Let \(\Lambda_0\) be a free abelian group of finite rank, possibly zero, and let \(e_i:\Lambda_0\to\mathbb Z\) be homomorphisms with \(e_i(v)\ne0\) eventually for each fixed \(v\ne0\).
Take nonzero \(P,Q,T\in\mathcal O_{K_0}[\Lambda_0]\) with \(aQ=bP+cT\).
Their specializations \(P_i,Q_i,T_i\) by \(X^v=z^{e_i(v)}\) are assumed to be polynomials with \(Q_i(0)=T_i(0)=1\) and \(P_i=z^{r_i}+O(z^{r_i+1})\).
For every embedding of \(K_0\) assume
\[
 m(P^\sigma)=m(Q^\sigma)=m(T^\sigma)
 =m(P_i^\sigma)=m(Q_i^\sigma)=m(T_i^\sigma)=0 .
\]
Put \(f_i=B_i/A_i,\ g_i=C_i/A_i\) and suppose
\[
 J_i=\operatorname{ord}_0(f_i-P_i/Q_i)<\infty,\qquad \|e_i\|=o(J_i).
                                                               \tag{1}
\]
Use any fixed basis to measure \(e_i\).

On a subsequence there is a fixed field \(K_1\) with \(K_0\subseteq K_1\subseteq K_i\) eventually, a free abelian group \(\Gamma\supset\Lambda_0\) of strictly larger finite rank, and homomorphisms \(d_i:\Gamma\to\mathbb Z,\ \lambda:\Gamma\to\mathbb R\) satisfying
\[
 d_i|_{\Lambda_0}=e_i\ \text{eventually},\qquad
 d_i/J_i\to\lambda,\qquad \lambda|_{\Lambda_0}=0,\qquad
 d_i(v)\ne0\ \text{eventually for each fixed }v\ne0 .
                                                               \tag{2}
\]
There are formal sums \(U,V\) on \(\Gamma\) over \(\mathcal O_{K_1}\) with constant coefficients one and
\[
 aQ=bPU+cTV,\qquad \Gamma=\langle\Lambda_0,\operatorname{supp}U\rangle .
                                                               \tag{3}
\]
For any chosen norm on \(\Gamma\otimes\mathbb R\) there is a \(\delta>0\) such that
\[
 \lambda(v)\ge1,\qquad \lambda(v)\ge\delta\|v\|
 \qquad(v\in\operatorname{supp}(U-1)\cup\operatorname{supp}(V-1)).
                                                               \tag{4}
\]
In particular only finitely many terms lie below any fixed weight bound.

At every embedding of \(K_1\), both sums and their formal inverses converge absolutely with nonzero values at \(X^v=\omega(v)e^{-s\lambda(v)}\) for every character \(\omega:\Gamma\to\mathbb T\) and every \(s>0\).
For all sufficiently large \(i\), simultaneously at all embeddings and characters, the substitution \(X^v=\omega(v)z^{d_i(v)}\) gives holomorphic functions in the unit disk for \(U,V,PU/Q,TV/Q\).
The first two are zero-free there and the last two are zero-free in the punctured disk, with orders \(r_i,0\) at zero.
On the supports of \(PU,TV\) the maps \(d_i\) eventually have nonnegative values and finite fibers, and for each fixed \(L\ge1\) only a fixed finite set of exponents can contribute through degree \(LJ_i\) for all sufficiently late \(i\).
Writing \(F_i,G_i\) for the last two at the given inclusion into \(\mathbb C\) and trivial character, we have
\[
 \frac{\operatorname{ord}_0(f_i-F_i)}{J_i}\to\infty,\qquad
 \frac{\operatorname{ord}_0(g_i-G_i)}{J_i}\to\infty,
                                                               \tag{5}
\]
allowing infinite orders.
This includes \(\Lambda_0=0,\ P=Q=T=1,\ a=b+c\), even for bounded \(J_i\).

<a id="logarithms"></a>
## The two logarithms on a common scale

The fixed support of \(P\) gives \(r_i=o(J_i)\), and \(J_i>r_i\) by the matching initial terms.
Write \(\Delta_i=[z^{J_i}](f_i-P_i/Q_i)\ne0\).
As \(c(g_i-T_i/Q_i)=-b(f_i-P_i/Q_i)\), the two formal quotients are
\[
 \begin{aligned}
 U_i^*&=\frac{z^{-r_i} B_i Q_i}{z^{-r_i} A_i P_i}
        =1+\Delta_i z^{J_i-r_i}+\cdots,\\
 V_i^*&=\frac{C_i Q_i}{A_i T_i}
        =1-(b/c)\Delta_i z^{J_i}+\cdots .
 \end{aligned}                                                    \tag{6}
\]
Each numerator and denominator is a polynomial over \(\mathcal O_{K_i}\) with constant term one, so both quotients have integral coefficients in that ring.
For each pair the mean sum of its measures is at most \(\mu_i\).

Let \(h_s\) denote the arclength mean of the logarithm of the maximum modulus of the row entries at radius \(e^{-s}\).
At each embedding \(Q_i,T_i,z^{-r_i}P_i\) have no zeros in the disk by Jensen's formula, and the radial log mean of \(Q_i\) is zero.
Thus \(y_i=(1,P_i/Q_i,T_i/Q_i)\) satisfies the analytic and arithmetic conditions of [C972 v2, (1)](Yin_C_G0972_v2.md#statement) for \(x_i=(A_i,B_i,C_i)\), since \(A_i\) is a unit at zero and eventually \(2r_i<J_i\).
For either displayed pair \((X_i,Y_i)\) in (6), the pointwise product bound before integration gives
\[
 \mathbb E_{K_i} h_s(X_i^\sigma,Y_i^\sigma)
 \le r_i s+\mathbb E_{K_i}\big(h_s(x_i^\sigma)+h_s(y_i^\sigma)\big)
 \ll r_i s+1+\mu_i+\log^+(1/(sJ_i)).
\]
Indeed the common factor \(Q_i\) in the two products with the entries of \(y_i\) has zero radial log mean.
At \(s=1/(Lj_i)\) with \(L\ge2\) and \(j_i=J_i-r_i\) or \(J_i\) respectively this is \(O(\log(2L))\), since \(j_i\ge J_i/2\) eventually.

Write \((u_{n,i},v_{n,i})=[z^n](\log U_i^*,\log V_i^*)\), using formal logarithms with zero constant terms.
Apply [C972 v1, (1)](Yin_C_G0972_v1.md#statement) at cutoff \(2Lj_i\) for each quotient.
There is an absolute \(C\) such that for each fixed integer \(L\ge2\), eventually
\[
 \sum_{\substack{n\le LJ_i\\ (u_{n,i},v_{n,i})\ne(0,0)}}
 \left(1+\mathbb E_{K_i}\big(|\sigma u_{n,i}|+|\sigma v_{n,i}|\big)\right)
 \le \exp(C\log^3(2L)) .                                          \tag{7}
\]
The two lists of coefficients in this range take values in fixed finite sets depending on \(D,L\).

<a id="transfer"></a>
## Stabilization, exponentiation and exact coefficients

Use the [joint construction of C345 v1028](Yin_C_G0345_v1028.md#group) with the logarithm coefficients in (7).
For each integer \(m\ge1\) list in increasing order the indices \(n\) with nonzero pair in \(mJ_i/2\le n<(m+1)J_i/2\).
These ranges cover the support eventually by (6).
Diagonal selection stabilizes the number of terms and the pairs in each range, with limits for all the indices divided by \(J_i\).
Denote the resulting indices and fixed pairs by \(n_{j,i},(u_j,v_j)\), disregarding finite initial segments for each label \(j\).
Stabilize the positions of the two first indices \(J_i-r_i,J_i\) in these lists, allowing coincidence.
By [the field argument in C972 v1](Yin_C_G0972_v1.md#labels), the field \(K_1\) generated by all \(u_j,v_j\) over \(K_0\) has degree at most \(D\) over \(\mathbb Q\) and is contained in every sufficiently late \(K_i\).
Indeed each fixed finite set of entries belongs to every sufficiently late \(K_i\), and such a set giving maximal degree over \(K_0\) generates the entire field.

Stabilize also the sign, including equality, of every integer linear combination of the label sequences and the images under \(e_i\) of an old basis.
These are countably many tests.
Let \(\Gamma\) be the group generated by these sequences modulo eventual equality, writing \(\gamma_j=[n_{j,i}]\).
It is torsion-free and contains the old lattice by separation.
The limits after division by \(J_i\) give an additive weight \(\lambda\), zero on \(\Lambda_0\).
The labels are distinct and have weights at least one, since \(n_{j,i}\ge J_i-r_i\) eventually for each \(j\).
There are only finitely many labels of bounded weight, and each bounded weight interval contains only finitely many words in these labels under addition.

Define formal sums
\[
 L_U=\sum_j u_j X^{\gamma_j},\qquad L_V=\sum_j v_j X^{\gamma_j},
 \qquad U=\exp L_U,\quad V=\exp L_V.
\]
The finiteness of the words gives well-defined coefficients.
For each embedding \(\tau\) of \(K_1\) and each \(s>0\),
\[
 \sum_j\big(|\tau u_j|+|\tau v_j|\big)e^{-s\lambda(\gamma_j)}<\infty .
                                                               \tag{8}
\]
In fact \(\tau\) extends to each sufficiently late \(K_i\), and the sum of the moduli in the \(m\)-th range is bounded by \(D\exp(C\log^3(2m+4))\) by (7), while the damping there is at most \(e^{-sm/2}\).
Absolute expansion of the exponentials with either sign proves the weighted absolute convergence and nonvanishing for \(U,V\) and their inverses.
In particular substitution of \(X^g=\omega(g)e^{-t\lambda(g)}\) in \(U^\tau,V^\tau\) gives holomorphic functions \(U^\tau_\omega(t),V^\tau_\omega(t)\) on \(\Re t>0\), continuous in \(\omega\) locally uniformly in \(t\), tending uniformly to one as \(\Re t\to\infty\).

For each fixed \(L\ge1\), truncate \(U,V\) at weight \(L+1\) inclusive and specialize using representatives of the finitely many classes involved.
These polynomials eventually agree through \(\lfloor LJ_i\rfloor\) with \(U_i^*,V_i^*\), respectively.
Indeed, as in [C345 v1028](Yin_C_G0345_v1028.md#transfer), any word contributing to this actual prefix has at most \(\lfloor2L\rfloor\) letters from the finitely many ranges starting at most at \(LJ_i\).
Of these candidate words, those of weight greater than \(L+1\) eventually lie above the cutoff.
Combine the candidate list with every word of weight at most \(L+1\).
On this finite union the labels stabilize, and equality of specialized exponents is eventually exactly equality of classes.
Collecting coefficients with the same factorial denominators on both sides proves the assertion, including at a tied limiting weight.

Taking \(L\) strictly above the weight of an individual occupied class isolates its coefficient eventually in (6).
This proves that all coefficients of \(U,V\) are in \(\mathcal O_{K_1}\), since they belong to \(K_1\) and are algebraic integers.
It also retains the nonzero term of \(V-1\) at \([J_i]\) of weight one.
The same transfer works after multiplication by an old polynomial, allowing an extra unit of weight for the finitely many shifts of size \(o(J_i)\).
Any nonzero coefficient at a fixed class of \(aQ-bPU-cTV\) would persist in a sufficiently long fixed range, contradicting \(aQ_i=bP_iU_i^*+cT_iV_i^*\).

For each coset \(\alpha\) of \(\Lambda_0\) in \(\Gamma\), remove a common monomial \(X^{g_\alpha}\) with \(g_\alpha\in\alpha\) from the corresponding terms of \(U-1,V-1\).
The remaining coefficients \(U_\alpha,V_\alpha\) are Laurent polynomials on \(\Lambda_0\) as all terms in a coset have the same weight.
Since \(bP U_\alpha=-cT V_\alpha\) in an integral domain, \(U-1,V-1\) have the same set \(E\) of occupied cosets.
Every label occurs in at least one of \(\log U=L_U,\ \log V=L_V\), hence is a sum of supported exponents of \(U-1,V-1\) by formal expansion.
Both supports project onto \(E\), proving the generation assertion in (3).

<a id="fiber"></a>
## Finitely many generators modulo the old lattice

We use two consequences of [the vertex bound for Laurent polynomials](Yin_C_G0345_v1026.md#least).
For any nonzero Laurent polynomial \(R\) over \(\mathcal O_{K_1}\) and any vertex coefficient \(u\),
\[
 m(R^\tau)\ge\log|\tau u|,\qquad
 \mathbb E_{K_1}m(R^\tau)\ge [K_1:\mathbb Q]^{-1}\log|N_{K_1/\mathbb Q}(u)|\ge0 .
                                                               \tag{9}
\]
The log modulus is integrable at every embedding, including on a torus of rank zero.
If all the measures are zero, then every \(|\tau u|\le1\), hence every \(|\tau u|=1\) by the norm.
In particular \(u\) is a unit.
For a primitive coordinate separating the support, the lowest and highest coefficients are therefore monomials of modulus one in the remaining torus variables, at every embedding.
After removing the least power, every root in the first variable has modulus one at every choice of the remaining phases.
Indeed Jensen from both ends gives this almost everywhere by equality of the means, and an off-circle root would persist for nearby phases since neither extreme coefficient vanishes.

Let \(\mathcal P\subseteq E\) consist of those classes not expressible as a sum of two or more members of \(E\).
Fix \(\tau\) and an old character \(\chi\) where \(P^\tau,Q^\tau,T^\tau\) are nonzero.
On the fiber of characters extending \(\chi\), put
\[
 h_0=\frac{\tau(b)P^\tau(\chi)}{\tau(a)Q^\tau(\chi)},\qquad
 h_\omega(t)=h_0 U^\tau_\omega(t),\qquad
 1-h_\omega(t)=(1-h_0)V^\tau_\omega(t),
\]
using (3) and the substitution following (8).
Here \(h_0\notin\{0,1\}\) and \(h_\omega\) omits both values on \(\Re t>0\).
Apply the [fiber argument of C345 v1035](Yin_C_G0345_v1035.md#fiber) through its first square sum.
The [character construction](Yin_C_G0345_v1028.md#fiber) allows countable groups and torsion in the quotient.
For the [disk lift and projection](Yin_C_G0345_v1028.md#bessel), convergence to \(h_0\) is uniform by (8), and only the linear term in the local inverse contributes to a class in \(\mathcal P\).
The [covering](../audits/literature/KRS11/Yin_U001.md#cover) and [Hempel estimate](../audits/literature/KRS11/Yin_U001.md#hempel) at the [inspected scope](../audits/literature/KRS11/Yin_U001.md#inspection) give
\[
 \sum_{\alpha\in\mathcal P}|U_\alpha^\tau(\chi)|^2
 \le 4\big(L_0+|\log|h_0||\big)^2,\qquad
 L_0=\frac{\Gamma(1/4)^4}{4\pi^2},
\]
where \(\Gamma(1/4)\) denotes the gamma value.

For any \(n\ge1\) distinct such classes take the geometric mean of \(|U_\alpha^\tau(\chi)|\) over these classes, bounded above by \(2(L_0+|\log|h_0||)/\sqrt n\).
Integrate its logarithm over \(\chi\) and average over \(\tau\).
By (9) the left side has nonnegative mean, so concavity gives
\[
 \sqrt n\le2\left(L_0+\mathbb E_{K_1}\int|\log|h_0||\,d\chi\right)<\infty .
\]
The right side is finite by logarithmic integrability of \(P^\tau,Q^\tau\).
Thus \(\mathcal P\) is finite.
Every class in \(E\) is a sum of these classes by induction on the integer part of its weight, as each summand in a proper decomposition has weight at least one.
It follows from (3) that \(\Gamma\) is generated by \(\Lambda_0\) and finitely many representatives.
It is free of finite rank, strictly larger than the old rank since \(\lambda([J_i])=1\).
Choosing representative sequences on a basis defines \(d_i\) satisfying (2), including eventual extension on the entire old lattice by checking an old basis.
These representatives preserve the recovery of each fixed truncation proved above.

<a id="cone"></a>
## Strict minima in each slow direction

If \(\Lambda_0=0\), the common support \(E\) itself consists of elements of \(\Gamma\).
The minimum of \(\lambda(v)/\|v\|\) over the finite nonempty generating set \(\mathcal P\) gives (4) by the triangle inequality.
Otherwise write \(\Gamma=\Lambda\oplus L\), with \(\Lambda\) the saturation of \(\Lambda_0\).
The weight still vanishes on \(\Lambda\), and the old measures are unchanged since restriction of characters from \(\Lambda\) to \(\Lambda_0\) is surjective and preserves probability Haar measure.
As in [C345 v1029](Yin_C_G0345_v1029.md#end), choose a primitive coordinate \(\ell\) on \(\Lambda\) separating the distinct exponents of the union of the supports of \(P,T,Q\).
Write \(x\) for its variable and \(\eta\) for the other slow phases.
Let \(p,t_0,q_0\) be the lowest orders in \(x\) of \(P,T,Q\).
At least two are minimal by \(aQ=bP+cT\).

Use the [four cases of C345 v1034](Yin_C_G0345_v1034.md#ends) with
\[
 (B,W)=
 \begin{cases}
 (cT/(aQ),V) & t_0>p=q_0,\\
 (aQ/(bP),U^{-1}) & q_0>p=t_0,\\
 (bP/(aQ),U) & p>t_0=q_0\ \text{or}\ p=t_0=q_0 .
 \end{cases}
\]
The choice and all orders are common to every embedding.
For each \(\tau\) write
\[
 B^\tau(x,\eta)=x^r(\beta_\tau(\eta)+O(x)),\qquad
 |\beta_\tau(\eta)|=\kappa_\tau>0 .
\]
Here \(r\ge0\), and \(\kappa_\tau\) is independent of \(\eta\) by the extreme coefficient conclusion of (9).
If \(r>0\) the center \(\alpha_\tau=B^\tau(0,\eta)\) is zero.
Otherwise the three least monomials have identical exponent vectors by separation.
Their coefficients satisfy the weighted relation and are nonzero, so \(\alpha_\tau=\beta_\tau\) is constant in \(\eta\) and belongs to \(\Omega=\mathbb C\setminus\{0,1\}\).
By (9) and the two weighted identities, \(B^\tau\) maps the punctured disk to \(\Omega\), and \(B^\tau W^\tau\) omits zero and one on the circle away from the zeros of \((PTQ)^\tau\) for every fast phase and every positive depth.
For instance in the reciprocal case \(1-BW=-cTV/(bPU)\).

Write \(Y^v\) for a monomial on \(L\) and \(W=1+\sum_{v\in A} W_v(x,\eta)Y^v\), keeping just the nonzero coefficients off the constant term.
These are Laurent polynomials on \(\Lambda\) over \(\mathcal O_{K_1}\) by local finiteness and formal inversion.
Let \(h_v\) be the lowest order in \(x\) and \(H_v(\eta)\) its coefficient in \(W_v\).
Define \(D_\ell\subseteq A\) by
\[
 h_v<\sum_{j=1}^k h_{v_j}
 \qquad\text{for every }v=\sum_{j=1}^k v_j,\quad k\ge2,\quad v_j\in A .
\]
This set and the nonzero Laurent polynomials \(H_v\) are specified before choosing an embedding.

For each \(\tau\) use the [cusp coordinate](Yin_C_G0345_v1025.md#lift) \(J(e^{\pi i w})\) of the universal covering, with the [lifting facts recorded in R1504](../audits/reviews/Yin_R_G1504_v1.md#source-completeness-and-reliance).
Choose \(q_\tau\) in the disk with \(J(q_\tau)=\alpha_\tau\), using zero over zero.
Then \(J'(q_\tau)\ne0\) by simplicity at zero and local inversion elsewhere.
The [slow and fast lifts](Yin_C_G0345_v1029.md#lift) with the regular center allowed as in [C345 v1034](Yin_C_G0345_v1034.md#ends) apply by the omissions just checked and (8).
For \(v\in D_\ell\) the nonlinear terms in the inverse expansion have order at least \(kr+\sum_j h_{v_j}>r+h_v\).
Thus the lifted coefficient divided by \(x^{r+h_v}\) has center value \(\beta_\tau(\eta)H_v^\tau(\eta)/J'(q_\tau)\), also when \(H_v^\tau(\eta)=0\).
The [boundary square sum and damping](Yin_C_G0345_v1029.md#orders) use rationality of \(B^\tau\), the bounded local inverse and only finitely many Laurent coefficients for each finite sum.
Consequently the [strict minimum estimate of C345 v1034](Yin_C_G0345_v1034.md#orders) before using integrality gives, for every finite \(I\subseteq D_\ell\),
\[
 \sum_{v\in I}\int|H_v^\tau(\eta)|^2\,d\eta
 \le (1-|q_\tau|^2)\frac{|J'(q_\tau)|^2}{\kappa_\tau^2}.
                                                               \tag{10}
\]
For each \(v\) choose a nonzero coefficient \(u_v\) of \(H_v\).
The integral on the left is at least \(|\tau u_v|^2\) by orthogonality.
Its embedding average is at least \(|N_{K_1/\mathbb Q}(u_v)|^{2/[K_1:\mathbb Q]}\ge1\) by the arithmetic-geometric mean inequality.
Averaging (10) therefore bounds \(|I|\) independently of \(I\), proving finiteness of \(D_\ell\).

Choose \(C_\ell\) bounding both \(\|v\|/\lambda(v)\) and \(-h_v/\lambda(v)\) on \(D_\ell\).
For every other \(v\in A\) some decomposition has \(\sum_j h_{v_j}\le h_v\).
Induction on \(\lfloor\lambda(v)\rfloor\) and the triangle inequality give both bounds on all of \(A\).
As in [the transfer to both series](Yin_C_G0345_v1029.md#cone), the bounds persist under inversion because the corresponding inequalities on individual monomials persist under addition.
At each nonzero fast index \(v\) the identity \(bP U_v=-cT V_v\) gives simultaneous vanishing or \(\operatorname{ord}_x V_v-\operatorname{ord}_x U_v=p-t_0\).
Increasing the constant by \(|p-t_0|\) thus suffices for both supports.
Apply this to both signs of a basis of the real dual of \(\Lambda\) consisting of primitive separating forms, chosen successively off the finitely many forbidden hyperplanes and the span already chosen.
We obtain (4) by equivalence of norms, also on the semigroup of nonempty sums of the two nonconstant supports.

<a id="phases"></a>
## The entire specialization

By (2) and (4), for all sufficiently late \(i\) simultaneously on that semigroup,
\[
                          d_i(v)\ge J_i\lambda(v)/2 .
\]
Indeed the error in the dual norm of \(d_i/J_i-\lambda\) is then at most \(\delta/2\).
Every label belongs to this semigroup by the logarithm argument.
On \(|z|\le e^{-\rho}<1\) the specialized logarithms therefore converge absolutely and uniformly by (8) with \(s=\rho J_i/2\), for every embedding and character.
Exponentiating with either sign gives the asserted holomorphy and nonvanishing of both corrections and their inverses, all with constant term one.
The same estimate gives finite fibers under \(d_i\) and a fixed finite set of possible contributors through \(LJ_i\) for each fixed \(L\).

For the old polynomials use [the slow specialization of C345 v1033](Yin_C_G0345_v1033.md#slow) with (9).
In detail \(e_i\) eventually separates the union of their supports and the origin, so all terms have nonnegative orders and the twisted initial terms have the same orders as before.
In particular \(Q_i,T_i\) still have constant one at all phases since their terms of order zero come from exponent zero.
The supports of \(PU,TV\) are contained in finitely many translates of the correction supports by old exponents of nonnegative order, which preserves the fiber and degree assertions.
When the old rank is positive, divide \(e_i\) by its positive content to make a primitive coordinate and use (9) with the restricted character.
In this coordinate twisting multiplies the first variable by a phase and fixes the remaining variables at torus points, while the power substitution raises \(z\) to the positive content.
Thus no nonzero root enters the disk.
For old rank zero the assertion holds directly.
Multiplication by these polynomials and division by the twisted \(Q_i\) give the two remaining holomorphic functions and their stated zero restrictions.

Finally for each fixed \(L\ge1\) use the coefficient recovery with cutoff \(2LJ_i\) and weight bound \(2L+1\).
Every higher weight contributes only above degree \(LJ_i\).
Thus the full specializations of \(U,V\) at the trivial character agree with \(U_i^*,V_i^*\) through \(\lfloor LJ_i\rfloor\) eventually.
Since \(P_i/Q_i,T_i/Q_i\) are regular at zero, (6) gives (5).
This supplies the later correction in a [rank increase argument](Yin_C_G0345_v1036.md#increase) over fields of bounded degree.
Obtaining a new rational presentation of bounded size and deciding when such three-term relations exist require separate arguments.

## Assessment history

### Decision later

| Field | Value |
| --- | --- |
| date | 2026-12-29T10:41 |
| status | proved |
| reason | I accept the correction at every later discrepancy, including a constant starting quotient. The averaged bounds on primitive classes and on strict minima give finite rank and a strict cone, preserving the old specialization. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All hypotheses, subsequence and field, (1)–(5), rank, phase, fiber and order quantifiers, including bounded discrepancies. |
| argument | [Logarithms](#logarithms) | Both normalized pairs in (6), radial costs, common range, absolute constant and finite lists in (7). |
| argument | [Transfer](#transfer) | Diagonal choices, common field, group, (8), both exponentials, finite words, integrality, identity and support generation. |
| argument | [Character fibers](#fiber) | Vertex bound (9), all-phase roots, primitive projections, averaged logarithms, finite rank and representatives. |
| argument | [Cone](#cone) | Rank zero, saturation, four centers, both lifts, strict orders, damping, (10), embedding average, inversion and signed directions. |
| argument | [Specialization](#phases) | Simultaneous degree bound, convergence, twists, orders, finite fibers, cutoffs and both limits. |
| dependency | [Row comparison](Yin_C_G0972_v2.md#statement) | Normalization, determinant order and absolute estimate (1) at all positive depths. |
| dependency | [Logarithm bound](Yin_C_G0972_v1.md#statement) | Mean and radial hypotheses, enlarged cutoff, (1) and finite sets without growth of the initial order. |
| dependency | [Field](Yin_C_G0972_v1.md#labels) | Finite subsets of bounded degree with the fixed old field adjoined. |
| dependency | [Joint construction](Yin_C_G0345_v1028.md#group) | Half-scale ranges, marked indices, sign tests and weights, adapted to logarithms. |
| dependency | [Word comparison](Yin_C_G0345_v1028.md#transfer) | Candidate lists, ties, finite shifts, coefficient collection and support under logarithms. |
| dependency | [Vertex](Yin_C_G0345_v1026.md#least) | Successive Jensen bounds, integrability, separating rows and persistence of roots at exceptional phases. |
| dependency | [Weighted center](Yin_C_G0345_v1035.md#fiber) | First square sum for the weighted ratio and comparison of the count before embedding averages. |
| dependency | [Extensions](Yin_C_G0345_v1028.md#fiber) | Countable character extension, torsion in the quotient and orthogonality. |
| dependency | [Projection](Yin_C_G0345_v1028.md#bessel) | First row of (11)–(12), lift continuity, primitive classes, continuation and derivative normalization. |
| dependency | [Saturation](Yin_C_G0345_v1029.md#end) | Splitting, measure preservation, separating coordinates and inversion. |
| dependency | [Four centers](Yin_C_G0345_v1034.md#ends) | Four choices of ratio, both omissions, regular center and reciprocal. |
| dependency | [Cusp](Yin_C_G0345_v1025.md#lift) | Period two, simple zero and descent by exponentiation. |
| dependency | [Slow and fast lifts](Yin_C_G0345_v1029.md#lift) | Germs, continuation, finite Taylor coefficients (4) and boundary estimate (5). |
| dependency | [Damping](Yin_C_G0345_v1029.md#orders) | Local Cauchy estimate, growth at the finite exceptional set and passage to the center. |
| dependency | [Strict minima](Yin_C_G0345_v1034.md#orders) | Strict inequalities at both centers, square sum before integrality and weak induction outside the minima. |
| dependency | [Both supports](Yin_C_G0345_v1029.md#cone) | Induction, inversion, order shift, dual basis and uniform lower bound. |
| dependency | [Old factors](Yin_C_G0345_v1033.md#slow) | Twisting on a subgroup, initial orders, finite translates and all-phase specialization. |
| dependency | [Logarithmic measure](../audits/literature/Den09/Yin_U001.md#mahler-measure) | Natural logarithm, probability Haar measure and invariance under monomial factors. |
| dependency | [Jensen](../audits/literature/Hay59/Yin_U001.md#hay59-u001) | Centered formula, multiplicities and integrable circle zeros. |
| dependency | [Root persistence](../audits/literature/Sha23/Yin_U001.md#rouche-disk) | Strict boundary comparison around an isolated off-circle root. |
| dependency | [Covering](../audits/literature/KRS11/Yin_U001.md#cover) | Ideal triangle and reflection for three infinite orders. |
| dependency | [Hempel estimate](../audits/literature/KRS11/Yin_U001.md#hempel) | Derivative bound, complex center and gamma constant. |
| dependency | [Source scope](../audits/literature/KRS11/Yin_U001.md#inspection) | First arXiv edition and limits of the statement checks. |
| dependency | [Lifting facts](../audits/reviews/Yin_R_G1504_v1.md#source-completeness-and-reliance) | Hat02 lifting and uniqueness on simply connected domains. |
| review | [R2639](../audits/reviews/Yin_R_G2639_v1.md#finding) | Isolated independent review of the two quotients, coefficient transfer, group, conditional square sums, both signs of each slow direction and the entire substitutions. |

## Current assessment

[Selected decision](#decision-later)
