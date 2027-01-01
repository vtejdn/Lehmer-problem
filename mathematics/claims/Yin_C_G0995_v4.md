---
author: Yin
---

# Reducing the differential charge of a product of conjugates to one power or one quotient

<a id="origin"></a>
## The question at primes with many charged conjugates

On 1 January 2027 UTC I developed this argument as a research delegate for Sheng Yin under his [individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) of the [common Lehmer problem](../tasks/Yin_T_G0002_v1.md#contract).
The [question about products of conjugates](../strategies/Yin_S_G0086.md#quadratics) concerns the sum of a height and local costs at all finite places.
The [three-position estimate in C995 v3, (D)](Yin_C_G0995_v3.md#statement) can vanish when nearly every position in a block has large local cost.
I use sign changes on the entire block in one action and compare the logarithmic derivatives of roots of pair ratios at each valuation level in the other.
Both arguments give one algebraic unit for all primes.
The factor two in the comparison matters at the [conditional numerical threshold](Yin_C_G1022_v9.md#charge).

<a id="statement"></a>
## A uniform comparison with a nontorsion unit

Use natural logarithms and the total logarithmic Mahler measure
\[
 m\left(a\prod_j(X-z_j)\right)=\log|a|+\sum_j\log\max(1,|z_j|),\qquad a\ne0,
\]
with multiplicities.
The integral uses Haar probability as in [Den09 v1, §1, pp. 1–2](../audits/literature/Den09/Yin_U001.md#mahler-measure).
After removal of the monomial at zero, [Hay59, Part I, §1.2, pp. 3–4, (1.2)](../audits/literature/Hay59/Yin_U001.md#hay59-u001) gives the [one-variable root formula](../audits/literature/Den09/Yin_U001.md#root-formula-scope), including zeros on the circle.
Write \(h\) for the [absolute logarithmic Weil height](../audits/literature/BGH21/Yin_U001.md#normalization) of BGH21 v5, §2, p. 4.
For the [primitive integer minimal polynomial](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization) \(P_w\) with positive leading coefficient, \(m(P_w)=[\mathbb Q(w):\mathbb Q]h(w)\).

Use the hypotheses of [C995 v3](Yin_C_G0995_v3.md#statement).
Let \(P\) be a monic irreducible reciprocal polynomial in \(\mathbb Z[X]\) of degree \(d\) with \(0<\mu=m(P)\le1\).
Assume \(\mu\) is the minimum positive measure through degree \(d\) among all integer polynomials and is strictly smaller than the minimum through degree \(d-1\).
Assume every positive power of each root has degree \(d\).
These hypotheses hold eventually on any sequence of [strict records of measure tending to zero](Yin_C_G0933_v35.md#records).
Let \(\alpha\) be a root and \(L\) the rational splitting field.
The roots are nontorsion units of height \(\mu/d\).
Their \(n=d/2\) inverse pairs are distinguished by the traces \(a+a^{-1}\).

Take \(d\) sufficiently large at ceiling one for the [canonical partition](Yin_C_G0345_v270.md#statement), the [two actions on actual roots](Yin_C_G0345_v274.md#statement) and the [bounds of C995 v3](Yin_C_G0995_v3.md#action).
There are \(u\) blocks \(I\) of \(b=d/(2u)\) inverse pairs each, with \(b\ge d^{2/3}\) and \(b\ge192\).
Choose one representative \(a_i\) per pair, taking one canonical half per block in the oriented case.
Let \(B\subseteq L\) be the fixed field of the kernel of the action on the set of blocks.
Let \(\mu_\infty\) denote the roots of unity, \(E=\mathbb Q(\mu_\infty)\) and \(\mathcal S\) the compositum of the finite solvable Galois extensions of \(EB\).
Allow every
\[
 x=cy,\qquad c\in\mathcal S^\times,\qquad
 y\in\overline{\mathbb Q}^{\,\times}\setminus\mu_\infty,\qquad
 y^r=\zeta\prod_i a_i^{e_i},\qquad
 r\in\mathbb Z_{\ge1},\quad e_i\in\mathbb Z,\quad\zeta\in\mu_\infty .
\]
The support, the radical degree and the field degree of the multiplier can vary with the record.

For \(w\ne0\) in a number field \(N\) and a finite place \(v\mid p\), use
\[
 \nu_v=-\log|\cdot|_v,\qquad \nu_v(p)=\log p,\qquad
 n_v=\frac{[N_v:\mathbb Q_p]}{[N:\mathbb Q]},\qquad
 t_v(w)=
 \begin{cases}
 w&\nu_v(w)\ge0,\\
 w^{-1}&\nu_v(w)<0 .
 \end{cases}
\]
The charge \(j_v(w)\) is the valuation of a generator of the annihilator ideal in \(\mathcal O_{N_v}\) of the differential \(d(t_v(w))\) in \(\Omega^1_{\mathcal O_{N_v}/\mathbb Z_p}\).
Equivalently it is the integral order of this ideal times \((\log p)/e_v\) for ramification index \(e_v\), by [C1022 v10, (1) and the local formula](Yin_C_G1022_v10.md#local).
Put
\[
 \begin{aligned}
 J_p(w)&=\sum_{v\mid p}n_v j_v(w), & J_0(w)&=\sum_p J_p(w),\\
 V_p(w)&=\sum_{v\mid p}n_v|\nu_v(w)|, & V(w)&=\sum_p V_p(w),\\
 A(w)&=2h(w)-V(w), & H(w)&=J_0(w)+2h(w).
 \end{aligned}
\]
Here \(A(w)\) is the mean of \(\big|\log|\omega w|\big|\) over all complex embeddings \(\omega\) of \(N\), by adding the height formulas for \(w\) and \(w^{-1}\).
All these quantities are independent of \(N\).

Suppose
\[
                    H(x)\le\kappa,\qquad \kappa=0.8588-\log2 .
\]
Let \(f\) count the distinct \(E\)-conjugates of \(x\) with torsion quotient by \(x\).
Use the [coefficients below](#action) of the nonzero class \(f[y]=\sum_i q_i[a_i]\) modulo roots of unity, with \(\sum_{i\in I}q_i=0\) on each oriented block.
Then \(f\le2\), and there exists a nontorsion algebraic unit \(R\) satisfying simultaneously
\[
 \boxed{\quad J_p(R)\le2J_p(x)+V_p(x)\quad\text{for every prime }p,
              \qquad h(R)\le A(x).\quad}                              \tag{1}
\]
In particular
\[
             J_0(R)\le2J_0(x)+V(x),\qquad
             H(R)\le2H(x)-V(x)\le2H(x).                              \tag{2}
\]
The following choices give (1).

* With independent even inversions, suppose some block has \(q_i\ne0\) and \(q_j=0\).
  The quotient of \(x\) by its image under a lift of the flip on \(i,j\) fixing \(\mathcal S\) gives
  \[
                          R^{4f}=a_i^{8q_i}.                          \tag{3}
  \]
  Here \(4q_i\) is an integer and the root is selected by the lift.
* With independent even inversions, suppose every block with a nonzero coefficient has all its coefficients nonzero.
  In any such block choose \(i\) minimizing \(|q_i|\).
  One can take
  \[
          R=\alpha^k,\qquad k=8|q_i|\in\mathbb Z_{>0},\qquad
          h(R)\le4f\sqrt{3/b}\,A(x),\qquad k=o(d).                   \tag{4}
  \]
  The last estimate is uniform as \(d\to\infty\).
* In the oriented case let \(Q\) be the least common denominator of the \(q_i-q_j\) with \(i,j\) in the same block.
  Choose \(i_I\in I\) in each block and set \(m_i=Q(q_i-q_{i_I})\).
  Let \(g>0\) be the greatest common divisor of all within-block differences \(m_i-m_j\), taken over all blocks.
  For any ordered distinct pair \(i,l\) in one half there are [coherent units](#roots) \(U_{il}\in\mathbb Q(a_i,a_l)\) giving
  \[
            R^f=U_{il}^{\,g},\qquad U_{il}^{\,Q}=a_i/a_l,\qquad
            R^{fQ}=(a_i/a_l)^g .                                     \tag{5}
  \]
  Either sign is permitted when \(f=2\).
  The choice of the \(Q\)-th roots is specified by their permutation and product identities.

These comparisons require no spectral inequality and no lower bound for the contribution of primes dividing the polynomial discriminant of the trace exactly once.

<a id="action"></a>
## The finite action and the choice of lifts

Write \([w]\) for the class in \(\overline{\mathbb Q}^{\,\times}/\mu_\infty\), written additively over \(\mathbb Q\).
Use the [supported permutations of C995 v3](Yin_C_G0995_v3.md#action) and the [normality and restriction argument of C995 v1](Yin_C_G0995_v1.md#actions) at base \(E\).
In \(\operatorname{Gal}(L/\mathbb Q)\) the group \(J\) contains the pure alternating group on each block acting on the chosen representatives and their inverses in parallel.
Take \(J\) generated by these groups and, in the inversion case, all even sets of flips in each block.
These actions fix the other blocks pointwise.
In the oriented case each rational conjugation transports any one half to a whole half by [C345 v274](Yin_C_G0345_v274.md#cycles).
The induced bijection conjugates the source alternating group onto the target alternating group.
The full rational Galois group acts transitively on the blocks since it is transitive on the roots.

Every member of \(J\) lifts fixing \(\mathcal S\).
Indeed \(J\) is perfect, acts trivially on the abelian intersection \(L\cap E\) and fixes \(B\).
Its restriction over \(EB\) to the intersection of \(EBL\) with any finite solvable Galois extension of \(EB\) is trivial.
Since \(EBL/EB\) is finite, a basis of \(EBL\cap\mathcal S\) over \(EB\) is already in one such extension.
This gives the assertion by restriction.
The field \(\mathcal S\) is normal over \(\mathbb Q\).

We will also use the [perfect subgroups of C971 v1](Yin_C_G0971_v1.md#stabilizers) on subsets of at least five positions of one block.
The alternating group there is perfect since it is generated by three-cycles, and each three-cycle is a commutator of two double transpositions up to inversion.
Indeed \((i\,j)(l\,m)\) and \((j\,k)(l\,m)\) have product a three-cycle and commutator its square for five distinct letters.
In the inversion case commuting \((i\,j\,k)\) with the flip at \(i,l\) gives the flip at \(i,j\).
Thus the group including the even flips is also perfect.
Any such perfect group acting on a finite normal field fixes its roots of unity because their automorphism group is abelian.
If it fixes the class of an element of this field, it fixes the element, since the quotient of the image by the element defines a homomorphism to these roots of unity.

We have \(J_0(x)+h(x)\le\kappa<(\log3)/4\).
By the [torsion calculation in C995 v3](Yin_C_G0995_v3.md#torsion), every conjugate with torsion quotient by \(x\) equals \(x\) or \(-x\).
Thus \(f\le2\) and the product \(\gamma\) of the indicated \(E\)-conjugates equals \(x\) for \(f=1\) and \(-x^2\) for \(f=2\).
Use the [descent of C995 v3](Yin_C_G0995_v3.md#descent).
An automorphism fixing \(EL(c)\) fixes \([x]\) and permutes the factors of \(\gamma\).
Choose a finite Galois field \(L_0/\mathbb Q\) in \(\mathcal S\) containing \(c\) and enough coefficients from \(E\) that \(\gamma\in M=L_0L\).
Then
\[
           z=\gamma/c^f=\pm y^f\in M,\qquad
           [z]=\sum_i q_i[a_i]\ne0.                                 \tag{6}
\]
The radical relation makes \(z\) a global unit.
The action over \(L_0\) on \(M\) contains a copy of \(J\), unique there for its prescribed action on \(L\) since \(L_0,L\) generate \(M\).
In the inversion case we have independent classes and \(4q_i\in\mathbb Z\).
In the oriented case the only relations are the vanishing sums on the blocks, which gives the specified unique choice of coefficients.
Here [C971 v1, (1)](Yin_C_G0971_v1.md#oriented) and [C995 v3, (C) and (9)](Yin_C_G0995_v3.md#descent) give
\[
 Q\mid b,\qquad uQ\le18\mu^2 W_d^{36},\qquad
 g<G_d,\qquad W_d=29920\log(8d^{3/2}),\qquad
 G_d=36(\log3)dW_d^{36}.                                             \tag{7}
\]
Some oriented block is nonconstant by (6), and \(g\) divides every \(m_i\) since \(m_{i_I}=0\).

For averaging take a finite Galois extension \(N/\mathbb Q\) containing \(M,x\) and all the finitely many roots used in the given calculation.
For each \(\pi\in J\) choose a lift fixing \(\mathcal S\) in the algebraic closure and restrict it to \(N\), writing \(\widehat\pi\) for that restriction.
Its action on \(M\) is the copy just specified.
Products of permutations and flips acting on \(z\) are computed on \(M\).
On \(N\) we only use individual lifts and translation of uniform counting measure by each lift.
For instance \((\widehat\pi x/x)^f=\pi z/z\), so these quotients are units, and different lifts give the same quotient up to sign.

<a id="levels"></a>
## Comparing charges at every level

Fix a prime \(p\) and one embedding of \(N\) into \(\overline{\mathbb Q}_p\).
Use \(j,\nu\) at this embedding and let \(\omega\) be uniform in \(\operatorname{Gal}(N/\mathbb Q)\).
By [C995 v3, (1)–(3) and (B)](Yin_C_G0995_v3.md#local),
\[
 \begin{aligned}
 J_p(w)&=\mathbb E_\omega j(\omega w),\qquad
 V_p(w)=\mathbb E_\omega|\nu(\omega w)|,\\
 j(w_1/w_2)&\le\max(j(w_1),j(w_2))+|\nu(w_1)|
                        \qquad(\nu(w_1)=\nu(w_2)).
 \end{aligned}                                                       \tag{8}
\]
Use the logarithmic derivative \(\lambda(v)=\partial v/v\) for a local unit \(v\), in \(\mathbb C_p/\mathcal O_{\mathbb C_p}\), with the [first-order convention of Ope26w, 14 December 2026, pp. 8 and 10](../audits/literature/Ope26w/Yin_U001.md#first-order-ring).
The equality with the charge of the differential uses [JT26b v1, Lemmas 3.1–3.3, p. 7](../audits/literature/JT26b/Yin_U001.md#jt26b-u001) and [Lemma 4.2, p. 9](../audits/literature/JT26b/Yin_U001.md#comparison) as in [C1022 v10, (1)](Yin_C_G1022_v10.md#statement).
For \(t\ge0\) write \(\lambda_t\) for its image in
\[
                 D_t=\mathbb C_p/\{v:\nu(v)\ge-t\}.
\]
It takes products to sums, kills signs and vanishes on \(v\) precisely when \(j(v)\le t\).
Each element of \(D_t\) is killed by some power of \(p\) since \(\nu(p)=\log p\), so multiplication by an integer prime to \(p\) is injective.
For a nonzero integer \(s\) one has \(j(v^s)=(j(v)-\operatorname{ord}_p(|s|)\log p)_+\), where \(a_+=\max(a,0)\).

Fix \(\omega\) temporarily and average \(\pi\) uniformly over a subgroup of \(J\) chosen independently of \(\omega\).
Write \(a=|\nu(\omega x)|\), which also equals \(|\nu(\omega\widehat\pi x)|\) because the quotients are units.
For \(t\ge a\), all the choices satisfying
\[
                          j(\omega\widehat\pi x)\le t-a              \tag{9}
\]
give one value of \(\lambda_t(\omega(\widehat\pi x/x))\) if any such choices exist.
Indeed (8) bounds the charge of the quotient for any two of them by \(t\).
They also give one value of \(\lambda_t(\omega\pi z)\), by taking the \(f\)-th power of that quotient.
Thus an upper bound \(1-P_\omega(t)/2\) on the probability of any one value of either function gives
\[
                 2\mathbb E_\pi j(\omega\widehat\pi x)+a
                 \ \ge\ \int_0^\infty P_\omega(t)\,dt               \tag{10}
\]
whenever \(0\le P_\omega(t)\le1\) and the indicated bound holds for \(t\ge a\).
This follows by integrating the complementary probability in (9) from \(a\) to infinity and allowing at most \(a\) for the omitted interval.
Each \(P_\omega\) used below is a finite average of indicators of bounded intervals.
Averaging the left side over \(\omega\) gives \(2J_p(x)+V_p(x)\) by (8).

<a id="flips"></a>
## Isolating one coefficient by flips

Write \(f_{ij}\) for the flip of two positions in one block.
In the case of (3) take \(R=x/\widehat f_{ij}x\).
By (6) the element \(z^4\) equals \(\prod_l a_l^{4q_l}\) times a root of unity in \(M\).
The group \(J\) fixes that root of unity.
Dividing \(z^4\) by its image under the flip gives (3) because \(q_j=0\) and \(R^f=z/f_{ij}z\).
The unit \(R\) is nontorsion since \(q_i\ne0\).
Applying (8) directly to the quotient and averaging bounds \(J_p(R)\) by \(2J_p(x)+V_p(x)\).
At the archimedean embeddings, the absolute logarithm of the quotient is bounded by the sum of the two absolute logarithms.
Consequently \(2h(R)=A(R)\le2A(x)\).

For (4) fix the chosen block and position \(i\).
For \(j\ne i\) in this block put \(E_{ij}=z/(f_{ij}z)\).
Its class is \(2q_i[a_i]+2q_j[a_j]\), so the perfect subgroup of permutations and even flips on the remaining \(b-2\) positions fixes the element \(E_{ij}\).
For \(l\) distinct from \(i,j\) in the block we have
\[
           E_{ij}/f_{il}E_{ij}=\pm a_i^{4q_i}.                       \tag{11}
\]
Indeed [C971 v1, (3)](Yin_C_G0971_v1.md#stabilizers) gives equality of the classes.
The flip \(f_{ij}\) inverts \(E_{ij}\), commutes with \(f_{il}\) and inverts \(a_i\).
It therefore inverts the torsion factor in (11), which it also fixes as a member of \(J\).
This forces the factor to be a sign.

<a id="signs"></a>
## Counting on each parity class

In (10) let \(\pi=\epsilon\) run over the even sign changes in the chosen block, writing \(\epsilon_i=+\) when the representative is preserved.
At fixed \(\omega,t\) put \(F(\epsilon)=\lambda_t(\omega\epsilon z)\).
We show that every value occurs with probability at most \(1/2\) if
\[
                         j((\omega a_i)^k)>t.                       \tag{12}
\]
In fact \(D=\lambda_t(\omega(a_i^{4q_i}))\) then satisfies \(2D\ne0\).
The difference
\[
 F(\epsilon)-F(\epsilon f_{ij})
      =\lambda_t(\omega\epsilon E_{ij})=U_j(\epsilon_i,\epsilon_j)
\]
depends only on the indicated signs by the complementary subgroup above.
All four assignments of these signs occur.
Simultaneous reversal negates \(U_j\), and (11) gives
\[
             U_j(+,+)-U_j(-,+)=D
\]
by starting at the identity and then flipping \(i,l\).
If some \(U_j\) never vanishes, pairing by \(f_{ij}\) proves the probability bound.

Otherwise for each \(j\ne i\) exactly one of \(U_j(+,+),U_j(-,+)\) vanishes.
Exchange the two sign labels at \(j\) if necessary so that after relabelling \(U_j(+,-)=U_j(-,+)=0\) and \(U_j(+,+)=D\).
Indeed if the original \(U_j(+,+)\) vanishes then \(U_j(-,+)=-D\) and \(U_j(+,-)=D\).
The new sign vectors are uniform on one fixed parity class.
In the new labels an exchange of opposite signs at \(i,j\) leaves \(F\) unchanged, and an exchange of equal signs leaves the vector unchanged.
These exchanges generate every permutation of the signs because \((j\,l)=(i\,j)(i\,l)(i\,j)\) for distinct \(i,j,l\).
Thus \(F\) depends only on the number of minus signs.
At every allowed weight at most \(b-2\) we can put two plus signs at \(i,j\).
Increasing the weight by two then subtracts \(D\) from \(F\).

The order of \(D\) is finite and at least three.
Condition on all but nine of the signs.
The remaining weights of the prescribed parity have total multiplicity \(256\), with multiplicities taken from the row
\[
                  1,\ 9,\ 36,\ 84,\ 126,\ 126,\ 84,\ 36,\ 9,\ 1 .
\]
Weights giving a common value differ by at least six.
A single weight contributes at most \(126\), and two such weights together contribute at most \(85\).
Three cannot occur.
This proves the bound, including at \(p=2\), where the factor two in \(k=2|4q_i|\) ensures \(2D\ne0\) in (12).

Apply (10) with \(P_\omega(t)\) the indicator of (12).
The integral is \(j((\omega a_i)^k)\), whose mean is \(J_p(\alpha^k)\) by conjugacy.
This proves the finite part of (1) for (4).

<a id="height"></a>
## Height when all positions in a block occur

At a fixed complex embedding \(\omega\), (6) gives
\[
 X=\log|\omega\widehat\epsilon x|
      =C+\sum_{j\in I}\epsilon_j v_j,\qquad
 v_j=\frac{q_j}{f}\log|\omega a_j|.
\]
Here \(C\) contains the multiplier and the contributions from other blocks, and signs have numerical values \(1,-1\).
Every assignment at up to four positions has equally many completions to an even sign vector since at least one sign is still free.
With \(S=\sum_j v_j^2\), expansion gives
\[
 \mathbb E X^2=C^2+S,\qquad
 \mathbb E X^4=C^4+6C^2S+3S^2-2\sum_jv_j^4\le3(C^2+S)^2 .
\]
Two applications of the finite sum Cauchy inequality give
\((\mathbb E X^2)^2\le\mathbb E|X|\,\mathbb E|X|^3\) and
\((\mathbb E|X|^3)^2\le\mathbb E X^2\,\mathbb E X^4\).
Hence \(\mathbb E|X|\ge\sqrt{S/3}\), also when \(C^2+S=0\).
Since all \(|q_j|\ge |q_i|>0\) in the block, we obtain
\[
 \mathbb E_\epsilon |X|\ge
 \frac{|q_i|}{f\sqrt{3b}}\sum_{j\in I}\big|\log|\omega a_j|\big| .
\]
Averaging over \(\omega\) gives \(A(x)\ge 2|q_i|\sqrt{b/3}\,\mu/(fd)\).
Since \(h(\alpha^k)=k\mu/d\), this proves the height estimate of (4), with \(4f\sqrt{3/b}\le1\) for \(b\ge192\).
The [block estimate of C995 v3, (8)](Yin_C_G0995_v3.md#action) gives \(1\le u<16\mu^2W_d^{36}\).
Thus \(\mu^{-1}<4W_d^{18}\) and \(k/d\le 4f\sqrt{3/b}\,A(x)/\mu=o(1)\) since \(A(x)\le\kappa\) and \(b\ge d^{2/3}\).

<a id="roots"></a>
## Coherent roots on oriented halves

Assume now the oriented action.
In each chosen half and for every ordered pair of distinct positions \(i,l\) we construct units in \(L\) with
\[
 U_{ii}=1,\qquad
 U_{ij}U_{jl}=U_{il},\qquad U_{il}^{\,Q}=a_i/a_l.                    \tag{13}
\]
They will be equivariant for the pure alternating group of the block.

First [C971 v1, (4) and the denominator argument](Yin_C_G0971_v1.md#oriented) supplies a unit \(\xi\in\mathbb Q(a_i,a_l)\) of class \(([a_i]-[a_l])/Q\) for one ordered pair in the half.
Indeed the [two differences there](Yin_C_G0971_v1.md#stabilizers) apply to \(z\) in (6) with fixed component zero.
They give representatives of \((q_r-q_s)([a_i]-[a_l])\) for every within-block difference \(q_r-q_s\), after transport of the two retained roots to \(a_i,a_l\).
One can transport between any two chosen halves since the full group is transitive on the roots and preserves the halves as a system.
The integer span of \(1\) and these coefficient differences is \(Q^{-1}\mathbb Z\) by minimality of \(Q\).
Products of the representatives and the pair ratio therefore give \(\xi\).

Transport \(\xi\) to \(W_{ij}\) for all ordered distinct pairs of this half by pure even permutations.
The pointwise stabilizer of the starting pair fixes \(\xi\) by its membership in the pair field.
Hence the transport is well defined.
Even permutations are transitive on ordered distinct triples since two unused positions can correct parity.
For distinct \(i,j,l\) the quotient \(W_{ij}W_{jl}/W_{il}\) is torsion by its class and is the same element \(\theta\) for every triple, since the alternating group fixes torsion in \(L\).
Set \(U_{ij}=W_{ij}/\theta\) for \(i\ne j\).
This gives the product identity for distinct triples.
Using a third position in \(U_{ij}U_{jl}=U_{il}\) and \(U_{ji}U_{il}=U_{jl}\) gives \(U_{ij}U_{ji}=1\), so the identity extends to repeated positions.
The factors \(U_{ij}^Q/(a_i/a_j)\) are again torsion and constant on distinct pairs.
The product identity makes this nonzero constant equal to its square, proving (13).

Any two equivariant systems satisfying (13) have a torsion quotient constant on distinct pairs, and the same identity makes the quotient one.
This uniqueness gives exact transport under rational conjugation.
If \(\sigma\in\operatorname{Gal}(L/\mathbb Q)\) takes the chosen half to a half over any block, including the starting block, write \(\sigma a_j=a_{\sigma j}^{\,s}\) with a common \(s\in\{1,-1\}\) relative to the chosen target half.
Conjugation identifies the two pure alternating groups.
Thus the transported system, raised to \(s\), satisfies (13) equivariantly on the chosen target half.
Consequently
\[
                       \sigma U_{ij}=U_{\sigma i,\sigma j}^{\,s}.   \tag{14}
\]
In particular every automorphism fixing \(a_i,a_j\) fixes \(U_{ij}\), proving \(U_{ij}\in\mathbb Q(a_i,a_j)\) even after the correction by \(\theta\).

For every \(\pi\in J\) one has the exact identity
\[
                \frac{\pi z}{z}=\prod_I\prod_{j\in I}
                           U_{\pi j,j}^{\,m_j}.                     \tag{15}
\]
In fact the two sides have equal classes by (6) and \(m_j/Q=q_j-q_{i_I}\), since a constant coefficient within a block cancels upon taking the difference.
Writing \(D(\pi)\) for the right side, (13) and (14) give \(D(\pi\sigma)=\pi D(\sigma)D(\pi)\) for \(\pi,\sigma\in J\).
The left side obeys the same law.
Their quotient takes values in the torsion of \(M\), on which \(J\) acts trivially.
It is a homomorphism from a perfect group and hence trivial.

Choose units \(R_{ij}\) with \(R_{ij}^f=U_{ij}^{\,g}\) and \(R_{ii}=1\).
For every extension of \(\sigma\) in (14) to \(N\), (13) and (14) give
\[
            R_{ij}R_{jl}/R_{il}\in\mu_f,\qquad
            \sigma R_{ij}/R_{\sigma i,\sigma j}^{\,s}\in\mu_f,
            \qquad \mu_f\subseteq\{1,-1\}.
\]
Indeed the \(f\)-th powers of both quotients equal one.
In particular all \(R_{ij}\) for distinct positions in one half, as the half varies, have the same height and the same \(J_p\) at each prime.
This follows from transitivity on ordered pairs of this kind and invariance under conjugation, signs and inversion.
They are nontorsion since distinct roots have nontorsion quotient by preservation of power degrees.
With \(n_j=m_j/g\in\mathbb Z\), (15) gives for \(\pi\) supported on \(I\)
\[
 \frac{\widehat\pi x}{x}=\delta_\pi\prod_{j\in I}R_{\pi j,j}^{\,n_j},
                       \qquad \delta_\pi\in\mu_f.                   \tag{16}
\]
The \(f\)-th power of the displayed product is \(\pi z/z\), which is also the \(f\)-th power of \(\widehat\pi x/x\).
No compatibility among the choices of these last roots or among the lifts on \(N\) is needed.

<a id="pairs"></a>
## The charge of a root of a quotient

Fix \(p\).
The greatest common divisor of the within-block differences of \(n_j\) is one.
Choose a block \(I\) and two positions \(h,j\in I\) with \(p\nmid(n_h-n_j)\).
For \(\omega,t\) as in (10), choose a reference position \(o\in I\) and write
\[
 L_r=\lambda_t(\omega R_{ro}),\qquad
 P_\omega(t)=\frac{\#\{(r,s)\in I^2:r\ne s,\ L_r\ne L_s\}}{b(b-1)} .
\]
Equations (13) and (16) and the vanishing on signs give
\[
 \lambda_t(\omega R_{rs})=L_r-L_s,\qquad
 \lambda_t(\omega(\widehat\pi x/x))=
       F(\pi)-F(1),\qquad F(\pi)=\sum_{r\in I}n_r L_{\pi r}.           \tag{17}
\]
Take \(\pi\) uniform on the alternating group of \(I\).
We prove that each value of \(F\) has probability at most \(1-P_\omega(t)/2\).

If two \(L_r\) coincide, composing on the left with their transposition reverses parity and preserves \(F\).
Hence its distribution is the same as for all permutations.
In the full group, pairing by right composition with \((h\,j)\) changes the sum by
\((n_h-n_j)(L_{\pi h}-L_{\pi j})\) up to sign.
This is nonzero exactly when the two classes differ since the integer is prime to \(p\).
On that fraction \(P_\omega(t)\) of the permutations, at most half can give any prescribed value.

If all the classes differ, take \(l\) distinct from \(h,j\) and \(\sigma=(h\,j\,l)\).
We have
\[
 F(\pi)-F(\pi\sigma)
    =(n_h-n_l)L_{\pi h}+(n_j-n_h)L_{\pi j}+(n_l-n_j)L_{\pi l}.
\]
Conditional on \(\pi h,\pi l\), the position \(\pi j\) is uniform among the remaining \(b-2\) positions by transitivity on ordered triples.
At most one choice gives zero difference by injectivity of multiplication by \(n_j-n_h\).
In a three-element orbit under right composition with \(\sigma\), the number of occurrences of a prescribed value is at most one plus the number of edges with equal values at both ends.
Averaging over the orbits bounds the probability by \(1/3+1/(b-2)\le1/2\), as required since \(P_\omega(t)=1\).

By (17) the integral of \(P_\omega(t)\) from zero to infinity is the average of \(j(\omega R_{rs})\) over ordered distinct positions of \(I\).
Averaging over \(\omega\) gives \(J_p(R_{il})\) for any pair in (5), by (14) and (8).
Equation (10) proves the finite part of (1).
The marked block and positions can depend on \(p\), while \(g,Q,f\) and the output \(R_{il}\) stay fixed.

<a id="arch"></a>
## The archimedean comparison in the oriented case

Choose positions \(h,j\) with \(m_h\ne m_j\) in some block \(I\).
At a fixed complex embedding \(\omega\) put \(w_r=\log|\omega a_r|\).
For uniform even \(\pi\) supported on \(I\), (6) gives
\[
            \log|\omega\widehat\pi x|
                = C+\frac1f\sum_{r\in I} q_r w_{\pi r},
\]
where \(C\) is independent of \(\pi\).
Condition on \((\pi h,\pi j)=(r,s)\) and on the opposite order \((s,r)\).
In both cases every remaining position is uniform over the same \(b-2\) targets.
The two conditional means therefore differ by \((q_h-q_j)(w_r-w_s)/f\).
The sum of the two conditional means of the absolute logarithm is at least the absolute value of this difference.
Averaging over the two orders, the target pairs and \(\omega\), we get
\[
       A(x)\ge\frac{|q_h-q_j|}{f}\, h(a_i/a_l)
              \ge\frac{g}{fQ}\,h(a_i/a_l)=h(R_{il}).
\]
Here the mean absolute logarithm of each unit ratio is twice its height, and all the pair heights agree by transport.
This proves (1) in the last case.
Summing the finite bounds once gives (2) since \(V(x)+2A(x)=4h(x)-V(x)\).

<a id="control"></a>
## Two quadratic collisions in a local example

The factor two for the oriented pair can occur asymptotically in the local comparison.
Use one list of \(b=\lceil18\log p\rceil\) positions for a sufficiently large odd prime \(p\), with uniform sampling of a position or an ordered distinct pair.
In \(\mathbb Q_p(\pi)\), \(\pi^2=p\), set \(w=(1+\pi)/(1-\pi)\).
Use the four entries
\[
                     t_1w,\quad t_1/w,\quad t_2w,\quad t_2/w
\]
and \(b-4\) entries in \(\mathbb Z_p^\times\).
Choose \(t_1,t_2\) and these latter entries in \(\mathbb Z_p^\times\) with distinct residues up to inversion, avoiding \(1,-1\), and make the product of the full list one.
Indeed choose all but the last two entries with the product \(C\) so far different from one modulo \(p\), excluding one extra residue in the last free singleton choice.
For the remaining entries take \(v,(Cv)^{-1}\).
The earlier restrictions exclude only \(O(b)\) residues of \(v\), and \(Cv^2\equiv1\pmod p\) excludes at most two more.
The last two cannot be inverse modulo \(p\) by the choice of \(C\).

For the monic polynomial of the \(b\) traces \(a+a^{-1}\), each of the two colliding pairs has trace difference \((t_i-t_i^{-1})(w-w^{-1})\) with \(w-w^{-1}=4\pi/(1-p)\).
All other differences are units since equal trace residues require equal or inverse residues.
Thus the [polynomial discriminant](../audits/literature/Smy08/Yin_U003.md#smy08-discriminant-separation) has order two at \(p\).
By [C995 v3, (2)](Yin_C_G0995_v3.md#local) applied to \(X^2-p\), \(j(\pi)=(\log p)/2\).
The identity \(\lambda(w)=2\partial\pi/(1-p)\) gives the same charge for \(w\).
The factors from \(\mathbb Z_p^\times\) have zero logarithmic derivative, and the two opposite classes are distinct below this level since \(p\) is odd.
The class sizes there are \(2,2,b-4\), and above or at the level all coincide.
The two mean charges, first for an entry and then for a quotient, are therefore
\[
       \frac{2\log p}{b}\longrightarrow\frac19,\qquad
       \frac{4(b-3)\log p}{b(b-1)}\longrightarrow\frac29 .
\]
They lie on opposite sides of \(\kappa\) eventually since \(2/3<\log2<7/10\), by integrating \(1/t\) above its tangent at \(3/2\) on \([1,2]\) and using the first four terms of the exponential series at \(7/10\).
Putting \(d=2b\) for comparison, \(G_d<p\) eventually by (7), so every positive integer power through \(G_d\) preserves both local costs.
This calculation uses a local list and uniform sampling only.
It supplies neither a global record nor a restriction on the other primes of such a record.

<a id="scope"></a>
## Consequences and limits of the reduction

Along any sequence of the indicated records with degrees tending to infinity, transformations of the stated kind with \(H(x)\to0\) exist exactly when nontorsion rational powers of single roots in the inversion case or of same-half quotients in the oriented case can be chosen with \(H\to0\).
Indeed the small-cost hypothesis then holds eventually in the forward direction, and the reverse direction uses \(c=1\).
Here a rational power means a choice of a root of a nonzero integer power.
For (5), using the integer power \((a_i/a_l)^g\) preserves the upper bound for charge but multiplies the height of \(R\) by \(fQ\).
The bound (7) allows \(Q\) to grow.

Under the first inequality of [OpenAI, Ope26w, 14 December 2026, Theorem 1.1, p. 1](../audits/literature/Ope26w/Yin_U001.md#unrestricted-weights-and-opening), [C1022 v9, (3)](Yin_C_G1022_v9.md#charge) gives \(H(w)>\kappa\) for every nonrational \(w\).
The [global premise](../audits/literature/Ope26w/Yin_U001.md#audit-scope) remains unverified here.
Each \(R\) is nonrational since the only rational units are signs.
At this threshold (2) transfers \(H(x)\le\kappa/2\) to \(H(R)\le\kappa\).
The implication from \(H(x)\le\kappa\) to the same bound on \(R\) remains unsupported.
The existence of a suitable transformation on arbitrary shrinking records and the unrestricted Mahler measure question remain unresolved.

## Assessment history

### Decision one-unit-for-every-prime

| Field | Value |
| --- | --- |
| date | 2027-01-01T08:59 |
| status | proved |
| reason | I accept (1) through (5), the auxiliary estimates and the stated controls after R3236 and R3237. The small torsion multiplicity is used before the sampling comparisons. The same unit satisfies the bound at every prime and the archimedean estimate. In the fully occupied inversion case the conclusion gives an ordinary power with sublinear exponent. The factor two in the general comparison is retained. The local example controls its specific sampling experiment and makes no global realization assertion. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C995 v4](#statement) | An unconditional comparison at every prime with a single nontorsion unit given the small cost hypothesis, with the three permitted choices and their height bounds. |
| argument | [Group and exponent data](#action) | Normalization of the block coefficients and the lifted permutations. |
| argument | [Local thresholds](#levels) | Classes of logarithmic derivatives and averaging over embeddings. |
| argument | [An unoccupied position](#flips) | Pair flips with one zero coefficient. |
| argument | [All positions occupied](#signs) | Even signs, the double difference and a bound for one atom. |
| argument | [Size of the integer exponent](#height) | Fourth moments and the improved height bound in a full block. |
| argument | [Transport of roots](#roots) | Coherent quotient representatives and the exact action modulo signs. |
| argument | [Oriented comparison](#pairs) | Probability for two different classes in the same half and cost across the primes. |
| argument | [Archimedean contribution](#arch) | Conditioning on both orders and the ordinary absolute height. |
| argument | [Local example](#control) | Two trace collisions at one prime and the comparison of thresholds. |
| argument | [Scope of the implication](#scope) | Vanishing costs and the limitation at a fixed threshold. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#mahler-measure) | Integral convention. |
| dependency | [Hay59](../audits/literature/Hay59/Yin_U001.md#hay59-u001) | Circular mean with boundary roots. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#root-formula-scope) | Total measure in one variable. |
| dependency | [BGH21](../audits/literature/BGH21/Yin_U001.md#normalization) | Absolute logarithmic Weil height. |
| dependency | [Smy08](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization) | Degree and measure. |
| dependency | [C933 v35](Yin_C_G0933_v35.md#records) | Eventual properties of shrinking strict records. |
| dependency | [C345 v270](Yin_C_G0345_v270.md#statement) | Partition on the actual input. |
| dependency | [C345 v274](Yin_C_G0345_v274.md#statement) | Action on inverse pairs. |
| dependency | [C345 v274](Yin_C_G0345_v274.md#cycles) | Supported cycles. |
| dependency | [C995 v3](Yin_C_G0995_v3.md#statement) | Allowed multipliers and radical powers. |
| dependency | [C995 v3](Yin_C_G0995_v3.md#action) | Supported actions over the solvable extension. |
| dependency | [C995 v3](Yin_C_G0995_v3.md#torsion) | Small cost and torsion multiplicity. |
| dependency | [C995 v3](Yin_C_G0995_v3.md#descent) | Integer exponents and the bound on the number of blocks. |
| dependency | [C995 v3](Yin_C_G0995_v3.md#local) | Charge under powers and quotients. |
| dependency | [C995 v1](Yin_C_G0995_v1.md#actions) | Permutations and flips under the field restriction. |
| dependency | [C1022 v10](Yin_C_G1022_v10.md#local) | Local normalizations and extension of the ideal. |
| dependency | [C971 v1](Yin_C_G0971_v1.md#stabilizers) | Double differences and the fields where they are fixed. |
| dependency | [C971 v1](Yin_C_G0971_v1.md#oriented) | Denominator in one oriented half. |
| dependency | [Ope26w](../audits/literature/Ope26w/Yin_U001.md#first-order-ring) | Derivative and algebraic lifts. |
| dependency | [JT26b](../audits/literature/JT26b/Yin_U001.md#jt26b-u001) | Local computation of the derivative ideal. |
| dependency | [JT26b](../audits/literature/JT26b/Yin_U001.md#comparison) | Spectral derivative identification. |
| dependency | [../audits/literature/Smy08/Yin_U003.md](../audits/literature/Smy08/Yin_U003.md#smy08-discriminant-separation) | Discriminant of the polynomial in the local test. |
| support | [C1022 v9](Yin_C_G1022_v9.md#charge) | Conditional spectral threshold. |
| support | [Ope26w](../audits/literature/Ope26w/Yin_U001.md#unrestricted-weights-and-opening) | Identification of the hypothesis. |
| support | [Ope26w](../audits/literature/Ope26w/Yin_U001.md#audit-scope) | Limit of the spectral theorem inspection. |
| review | [R3236](../audits/reviews/Yin_R_G3236_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |
| review | [R3237](../audits/reviews/Yin_R_G3237_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |

## Current assessment

[Selected decision](#decision-one-unit-for-every-prime)
