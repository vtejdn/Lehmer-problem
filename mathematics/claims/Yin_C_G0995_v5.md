---
author: Yin
---

# Reducing a product of conjugates to a single quotient at almost the same height and differential cost

<a id="origin"></a>
## Can the same choice work at all places?

I developed this argument on 1 January 2027 UTC for Sheng Yin under [the individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) of the [common problem](../tasks/Yin_T_G0002_v1.md#contract).
The question arises from [the local cost of changing the input in S86](../strategies/Yin_S_G0086.md#quadratics).
A strategy delegate obtained a comparison with a loss of a factor two and asked about the concentration of sums of permuted coefficients in the presence of two disjoint unequal pairs.
The proof below uses two transpositions with independently selected partners, taking the same average at finite and infinite places.
It uses the adopted [group and height inputs of C995 v3](Yin_C_G0995_v3.md#statement) directly.
No hypothesis about the simple part of the discriminant will be needed.

<a id="statement"></a>
## The reduction and the single conjugate exception

Use the [strict records of C933 v35](Yin_C_G0933_v35.md#records) in the range of [C995 v3](Yin_C_G0995_v3.md#statement).
Thus a monic polynomial \(P\) of sufficiently large degree \(d\) has total logarithmic Mahler measure \(0<\mu\le1\) minimal among the positive measures through degree \(d\) and strictly below the minimum through degree \(d-1\).
Assume it is irreducible, reciprocal with constant term one and every positive power of each root has degree \(d\).
These properties hold eventually on every sequence of shrinking strict records.
The [measure convention](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization) includes the logarithm of the absolute leading coefficient and all positive logarithmic root moduli with multiplicity.
Use natural logarithms and the [absolute logarithmic Weil height](../audits/literature/BGH21/Yin_U001.md#normalization) \(h\).

Write \(L\) for the splitting field, \(E=\mathbb Q(\mu_\infty)\) for the field of all roots of unity and \(B\subseteq L\) for the fixed field of the kernel of the action on the [canonical blocks of inverse pairs](Yin_C_G0995_v3.md#action).
There are \(u\) blocks \(I\) of size \(b=d/(2u)\ge d^{2/3}\).
We take \(b\ge 14\).
In each block use representatives \(a_i\) of the inverse pairs, choosing one canonical half in the oriented case.
Write \(\mathcal S=(EB)^{\rm sol}\), the compositum of the finite solvable Galois extensions of \(EB\).

As in C995 v3, consider all
\[
  x=cy,\qquad c\in\mathcal S^\times,\qquad
  y\in\overline{\mathbb Q}^{\,\times}\setminus\mu_\infty,\qquad
  y^r=\zeta\prod_i a_i^{e_i}
       \quad(r\ge1,\ e_i\in\mathbb Z,\ \zeta\in\mu_\infty)
\]
with \(r\) integral.
Call \(y\) a radical of a single root if \(y^s=\eta\alpha^t\) for some root \(\alpha\) of \(P\), integers \(s>0,\ t\ne0\) and \(\eta\in\mu_\infty\).

For nonzero \(w\) in a number field \(N\) let
\[
  J_0(w)=\sum_{v\nmid\infty} n_v j_v(w),\qquad H(w)=J_0(w)+2h(w),
  \qquad n_v=[N_v:\mathbb Q_p]/[N:\mathbb Q]\quad(v\mid p).
\]
Here \(j_v\) uses the [integral projective coordinate and the valuation of the annihilator of its differential](../audits/literature/JT26b/Yin_U001.md#global), with \(\nu_v(p)=\log p\).
The [spectral derivative comparison](../audits/literature/JT26b/Yin_U001.md#comparison) agrees with [C995 v3](Yin_C_G0995_v3.md#local).
The sum is unchanged on passing to a larger number field.

Suppose \(H(x)<\tau=(\log3)/4\).
If \(y\) is not a radical of a single root, there are distinct positions \(i,j\) of one block and a unit \(R\) satisfying
\[
 \boxed{\quad
     R^{fQ}=(a_i/a_j)^k,\qquad k\in\mathbb Z\setminus\{0\},\qquad
     H(R)\le\frac{H(x)}{(1-1/m)(b-4)/(b-2)},\qquad
     m=\lfloor(b-2)/4\rfloor .
 \quad}                                                               \tag{1}
\]
Here \(f\le2\) is the torsion multiplicity over \(E\) and \(Q\) is the clearing integer of [C995 v3, (C)](Yin_C_G0995_v3.md#descent).
In the inversion case we allow a new choice of the representatives, with \(Q=4\).
The unit \(R\) is nontorsion.
No multiplier occurs on its right side in (1), and the loss is \(1+O(1/b)\).
In particular, for any fixed \(0<c_0<\tau\) the existence of transformations with \(\limsup H(x)<c_0\) along shrinking records is unchanged on restricting to the union of

* radicals of a single root with a multiplier in \(\mathcal S^\times\),
* radicals of a quotient of two representatives in one block without any multiplier.

This is unconditional.
The motivation is \(c_0=0.8588-\log2\), for which the [conditional inequality of C1022 v9](Yin_C_G1022_v9.md#charge) gives \(H(x)>c_0\) for every nonrational \(x\).
The reduction gives no contradiction to that inequality by itself.

<a id="transport"></a>
## Transporting roots of quotients coherently

Apply the [torsion test](Yin_C_G0995_v3.md#torsion) and [descent of C995 v3](Yin_C_G0995_v3.md#descent).
Its assumption \(J_0(x)+h(x)<\tau\) follows from the one here.
There are \(f\in\{1,2\}\), \(\epsilon\in\mu_\infty\), a finite Galois field \(L_0\subseteq\mathcal S\) containing \(c\), and a unit
\[
          z=\epsilon x^f/c^f\in L_0L,\qquad
          [z]=\frac1Q\sum_i m_i[a_i],\qquad m_i\in\mathbb Z.          \tag{2}
\]
The brackets are classes modulo torsion, written additively over \(\mathbb Q\).
The group \(\Gamma=\prod_I A_I\) of pure alternating permutations on the chosen representatives acts on \(L_0L\) over \(L_0\), and lifts fixing \(\mathcal S\).
In particular its action on the roots of unity in \(L_0L\) is trivial.
By [the action and relation description](Yin_C_G0995_v3.md#action), any choices of signs in the inversion case are possible, with the corresponding changes of the \(m_i\).
In the oriented case constant lists on a block contribute zero to (2).

In each block \(I\) with nonconstant coefficients put \(g_I=\gcd_{i,j\in I}|m_i-m_j|>0\).
For ordered pairs of positions \(s,t\in I\) there exist units \(T_{st}\in L_0L\), equivariant under \(\Gamma\), such that
\[
            T_{st}T_{tv}=T_{sv},\qquad
            T_{st}^Q=(a_s/a_t)^{g_I}.                               \tag{3}
\]
Here and below equivariance means transport with the indicated ordered indices.

To prove this choose \(i,k\in I\) with \(m_i\ne m_k\) and three further distinct positions \(j,l,h\) of \(I\).
For \(\Delta_\sigma w=w/(\sigma w)\), (2) gives
\[
  [\Delta_{(i\,l\,h)}\Delta_{(i\,j\,k)}z]
              =\frac{m_i-m_k}Q([a_i]-[a_l]).
\]
Indeed the first difference has coefficient \((m_i-m_k)/Q\) at \(i\) and zero at \(l,h\), and the second subtracts the transport of that entry to \(l\).
Transport each such element to one fixed ordered pair and multiply integer powers realizing the gcd.
This gives a representative of \(g_I([a_s]-[a_t])/Q\) for that pair.
All elements used here are units.
The pointwise stabilizer of the pair acts on the representative by multiplication by roots of unity.
These factors give a homomorphism because the group fixes those roots.
The stabilizer is a product of alternating groups of degrees at least five and is perfect by [the same alternating group calculation](Yin_C_G0995_v1.md#actions).
Thus it fixes the representative itself.

Transport now defines an equivariant list for every distinct ordered pair.
For distinct \(s,t,v\) the defect \(T_{st}T_{tv}/T_{sv}\) of this preliminary list is torsion by its class and constant by transitivity on ordered triples.
All required transitivity holds because two unused positions allow parity adjustment.
Divide every entry by the common defect to get the first identity on distinct triples.
Using two such triples with two indices exchanged gives \(T_{st}T_{ts}=1\), so setting \(T_{ss}=1\) gives the identity without restrictions.
The defect \(T_{st}^Q/(a_s/a_t)^{g_I}\) is again torsion and constant on distinct pairs.
By the first identity this constant equals its own square, so equals one.

Choose \(i_0\) in each nonconstant block and set \(n_i=(m_i-m_{i_0})/g_I\).
Then for every \(\pi\in\Gamma\)
\[
                     \frac{\pi z}{z}
                    =\prod_I\prod_{i\in I} T_{\pi i,i}^{n_i},         \tag{4}
\]
with the product over nonconstant blocks.
The two sides have the same class by (2), since a common coefficient on a block disappears in a difference.
They both obey \(F(\sigma\pi)=\sigma(F(\pi))F(\sigma)\), on the right by equivariance and (3).
Their ratio is therefore a homomorphism to torsion, and is trivial by perfectness.
For a lift \(\widehat\pi\) fixing \(\mathcal S\) the left side equals \((\widehat\pi x/x)^f\), because \(c,\epsilon\) are fixed.
Thus a computation of \(\widehat\pi x/x\) by choosing \(f\)-th roots in (4) is exact up to a sign.
Absolute values and the logarithmic derivatives of local units modulo integral elements are unchanged by this sign.

<a id="choices"></a>
## Two swaps with independently chosen partners

We can select two marked positions \(i_1,i_2\) and sets of partners \(J_1,J_2\), each of size \(m\), such that all these positions are distinct.
Each mark and its partners lie in the same block \(I_l\) for \(l=1,2\), and
\[
             d_{lj}=m_{i_l}-m_j,\qquad j\in J_l
\]
are nonzero and of constant sign for each \(l\).

First suppose some block has no coefficient occurring more than \(b-2\) times.
When a coefficient occurs at least \(b/2\) times, take two marks outside its class and disjoint sets of partners from its class.
Otherwise take a minimum and a maximum for the two marks.
Each has at least \(b/2-1\) eligible partners among the remaining positions, all differences having fixed sign.
Since \(2m\le b/2-1\) choose the partner sets disjointly.
In both cases we have used one block.
If no such block exists but two blocks each have a single exceptional coefficient, use these exceptions as the marks and choose partners from the common class in their respective blocks.
We can reserve two further common positions in each block in this case.

In the oriented case the only other possibility would make \(y\) torsion or a radical of a single root by (2) and the block relations.
In the inversion case we first choose signs within each block to divide its nonzero coefficients as evenly as possible into positive and negative entries.
If a block has at least two nonzero entries, no coefficient then occurs more than \(b-2\) times.
Otherwise there must be two blocks with a nonzero entry by the same exclusions.
This proves the selection in all cases under consideration.

Choose \(j\in J_1,\ k\in J_2\) independently and uniformly.
If the blocks are the same, use \(\pi_{jk}=(i_1\,j)(i_2\,k)\).
If the blocks differ, include in each block the transposition of the two reserved positions.
This gives \(\pi_{jk}\in\Gamma\), and the reserved swaps contribute one in (4) since their coefficients agree.
For every \(l\) and \(j\in J_l\) choose a unit \(R_{lj}\) by
\[
      R_{lj}^f=T_{j,i_l}^{\,d_{lj}/g_{I_l}} .
\]
Equations (3) and (4) yield
\[
    \widehat\pi_{jk} x=\pm x R_{1j} R_{2k},\qquad
    R_{lj}^{fQ}=(a_j/a_{i_l})^{d_{lj}}.                             \tag{5}
\]
The exponents in (5) are nonzero and every ratio uses distinct positions, so none of these units is torsion by the degree of the powers.

<a id="distance"></a>
## An average of local costs

Work in one finite Galois field \(N/\mathbb Q\) containing \(L_0L,x\), the \(R_{lj}\) and chosen \(f\)-th roots of all \(T_{st}\) in use.
Embeddings \(\omega\) of \(N\) into \(\mathbb C\) or \(\overline{\mathbb Q}_p\) are always uniform.
At \(p\) this weights a place by its local degree as in [C995 v3, (3)](Yin_C_G0995_v3.md#local).
Precomposition with any fixed lift in (5) preserves uniformity.
For a nonzero \(w\in N\), set
\[
 V(w)=\sum_p\mathbb E_\omega|\nu(\omega w)|,\qquad
 A(w)=\mathbb E_{\omega:N\to\mathbb C}\big|\log|\omega w|\big| .
\]
The product formula gives \(A(w)+V(w)=2h(w)\) and \(V(w)=0\) for units.
We will prove
\[
 H(x)\ \ge\ \frac12\sum_{l=1}^2
             \mathbb E_{j,j'\in J_l} H(R_{lj}/R_{lj'}),              \tag{6}
\]
where \(j,j'\) are independent with replacement.

At infinity we use the elementary one-dimensional [energy distance identity of Székely and Rizzo, p. 1251 before (2.3)](../audits/literature/SR13/readme.md#real).
For independent finitely supported real random variables \(X,Y\) and a real constant \(c'\), one has
\[
  \mathbb E|c'+X+Y|
    \ge\tfrac12\big(\mathbb E|X-X'|+\mathbb E|Y-Y'|\big)
\]
with independent copies \(X',Y'\).
In the cited identity the two variables are \(X,-c'-Y\) and their first moments are finite.
For a direct proof write the absolute difference of \(X\) and \(-c'-Y\) as the integral over real \(t\) of the absolute difference of the two indicators of exceeding \(t\).
If the two probabilities are \(a,b'\), the excess of the expected integrand over the half sum for the two independent copies is
\(a+b'-2ab'-a(1-a)-b'(1-b')=(a-b')^2\).
Use \(X=\log|\omega R_{1j}|\), \(Y=\log|\omega R_{2k}|\), \(c'=\log|\omega x|\) in (5) at each embedding and then average over embeddings.
This gives
\[
 A(x)\ge\tfrac12\sum_l\mathbb E_{j,j'} 2h(R_{lj}/R_{lj'}).          \tag{7}
\]

At a finite prime define, for local algebraic units \(v\) and \(t\ge0\),
\[
 \lambda_t(v)=\frac{\partial v}{v}
        \pmod{\{z\in\mathbb C_p:\nu(z)\ge-t\}} .
\]
The [unit product rule of C995 v3](Yin_C_G0995_v3.md#local) makes this an additive class under multiplication of units.
It kills signs, and \(\lambda_t(v)=0\) is equivalent to \(\mathfrak j(v)\le t\).
At fixed \(\omega\), put \(a=|\nu(\omega x)|\), unchanged for every left side of (5).
For two choices with charges at most \(t-a\), the ratio of these left sides has charge at most \(t\) by [C995 v3, (B)](Yin_C_G0995_v3.md#statement).
Thus every such choice gives the same sum of classes
\(\lambda_t(\omega R_{1j})+\lambda_t(\omega R_{2k})\).
This also bounds the probability of the event when \(t<a\), when it is empty.

For independent variables on an additive group with finite probability lists \(P_1,P_2\), every atom of the sum has mass at most
\[
  \left(\sum_a P_1(a)^2\sum_b P_2(b)^2\right)^{1/2}
                           \le\tfrac12\sum_l\sum_a P_l(a)^2
\]
by Cauchy–Schwarz.
Each sum of squares is the probability of equality of two independent draws.
Taking complements in our application gives
\[
  \Pr_{j,k}\big(\mathfrak j(\omega\widehat\pi_{jk}x)>t-a\big)
   \ge\tfrac12\sum_l
            \Pr_{j,j'}\big(\mathfrak j(\omega R_{lj}/\omega R_{lj'})>t\big).
\]
Here \(\mathfrak j(\cdot)\) denotes the local charge in the chosen embedding.
Integrate in \(t\ge0\) using ordinary length.
The integral of each indicator on the left is its charge plus \(a\).
Averaging over embeddings and summing over primes gives
\[
 J_0(x)+V(x)\ge\tfrac12\sum_l
                   \mathbb E_{j,j'}J_0(R_{lj}/R_{lj'}).              \tag{8}
\]
There are only finitely many numbers in these averages and their charges vanish outside finitely many places.
Adding (7) and (8) proves (6).

<a id="infinite"></a>
## Comparing two partners at infinity

Fix one of the two sets, write \(i=i_l,\ J=J_l,\ R_j=R_{lj},\ d_j=d_{lj}\), and take distinct \(j,j'\in J\).
At a complex embedding set \(X_s=\log|\omega a_s|\).
Then \(\log|\omega R_j|=d_j(X_j-X_i)/(fQ)\) by (5).
The ordered triple of real entries at \(i,j,j'\) is exchangeable under uniform embeddings, by precomposition with pure even permutations in the block.
We may therefore average the expression for \(2h(R_j/R_{j'})\) with the one in which \(X_j,X_{j'}\) are interchanged.
Writing \(u=X_j-X_i,\ v=X_{j'}-X_i\), the pointwise inequality is
\[
  \frac{|d_j u-d_{j'}v|+|d_j v-d_{j'}u|}{2}
          \ge \frac{|d_j|+|d_{j'}|}{2}|u-v| .
\]
This follows by subtracting the two expressions inside absolute values and using the common sign of \(d_j,d_{j'}\).
On dividing by \(fQ\) and averaging we obtain
\[
                2h(R_j/R_{j'})
                    \ge \frac{2h(R_j)+2h(R_{j'})}{2},               \tag{9}
\]
because the absolute difference has the same mean for any two distinct positions and all these numbers are units.

<a id="sampling"></a>
## Comparing two partners at a finite place

Again fix the same distinct \(j,j'\).
The changes of signs allowed when \(f=2\) do not affect \(\lambda_t\).
For a fixed \(p,t,\omega\), choose any reference position \(o\) in the block and set
\[
         Z_s=\lambda_t(\omega T_{so}^{\,1/f}),\qquad
         h_j=d_j/g_I,\quad h_{j'}=d_{j'}/g_I ,
\]
using \(I=I_l\).
Both coefficients here are integers.
For the derivative of \(R_j\) it gives the class \(h_j(Z_j-Z_i)\) by (3).
Under precomposition by a uniform pure alternating permutation of the block this becomes \(h_j(Z_{J'}-Z_{I'})\), where \(I',J'\) are its images of \(i,j\).
Indeed the common reference cancels, even when it moves, by the first identity in (3).
Any two choices of an \(f\)-th root have ratio a sign.
Together with the image \(K'\) of \(j'\), the indices \(I',J',K'\) are a uniform ordered triple without replacement.

We give the probability estimate explicitly.
First take independent uniform indices \(I',J',K'\) with replacement from the \(b\) positions.
For an integer \(a\) put \(p_a=\Pr(a Z_{J'}\ne a Z_{I'})\).
Condition on \(I'\).
By Cauchy–Schwarz the probability of equality
\[
       h_j(Z_{J'}-Z_{I'})= h_{j'}(Z_{K'}-Z_{I'})                      \tag{10}
\]
is at most \(\sqrt{(1-p_{h_j})(1-p_{h_{j'}})}\), since the individual collision probabilities are unchanged by translations.
Thus the probability of inequality is at least \((p_{h_j}+p_{h_{j'}})/2\).
When \(I'=J'\) the contribution to this probability is \(p_{h_{j'}}/b\).
For \(I'=K'\) it is \(p_{h_j}/b\), and when \(J'=K'\) it is at most \((p_{h_j}+p_{h_{j'}})/b\) by the union bound.
These cases refer to repeated indices, independent of any equality of the entries \(Z_s\).

After subtracting these upper bounds, divide by the probability \((1-1/b)(1-2/b)\) of distinct indices.
The probability of inequality in (10) without replacement is at least
\[
           \frac{b-4}{b-2}\,
                 \frac{p_{h_j}+p_{h_{j'}}}{2(1-1/b)} .              \tag{11}
\]
For a uniform pair of distinct indices the probability of unequal multiples by \(a\) is exactly \(p_a/(1-1/b)\).
This proves (11) in terms of the two corresponding pair probabilities.
In particular its loss is relative even when both probabilities are very small.
The argument did not require invertibility of any exponent at \(p\).

Now average also over \(\omega\).
Uniform embeddings are unchanged by precomposition with each of the chosen lifts.
The left probability in (11) therefore averages to the probability that \(\mathfrak j(\omega(R_j/R_{j'}))>t\), and the two pair probabilities average to the corresponding probabilities for \(R_j,R_{j'}\).
Integrating in \(t\ge0\) and summing over primes gives
\[
       J_0(R_j/R_{j'})\ge
             \frac{b-4}{b-2}\frac{J_0(R_j)+J_0(R_{j'})}{2}.          \tag{12}
\]
In this calculation the pair of positions and both integer differences stay fixed throughout the sum.

<a id="selection"></a>
## One unit for all places

Combining (9) and (12) in (6), and keeping the zero cost on the diagonal \(j=j'\), gives
\[
        H(x)\ge
          \left(1-\frac1m\right)\frac{b-4}{b-2}
                \frac12\sum_{l=1}^2\mathbb E_{j\in J_l} H(R_{lj}).
\]
Choose one of the \(2m\) terms no larger than their mean.
Equation (5) now proves (1), with the ordered indices arranged as in its right side.
Thus the choice is made only after adding the actual local and archimedean costs.

For the consequence with \(c_0\), discard a finite prefix to have \(H(x)<\tau\).
On any term with the single root exception keep \(x\) unchanged.
On the other terms use (1), whose multiplicative loss tends to one.
The upper limit of the new costs is at most that of the original costs, hence strictly below \(c_0\).
Conversely all the restricted transformations occur in the initial class.

<a id="scope"></a>
## Limits of the reduction

When only one position of an oriented block has an exceptional coefficient and all other blocks have constant lists, the common block products are torsion by [C995 v3](Yin_C_G0995_v3.md#action).
The two independently varying partner sets are then unavailable, and the single root exception retains the original multiplier.
The statement also allows a rational exponent in (1).
Replacing the root of a quotient by its \(fQ\)-th power can multiply its height by \(fQ\), even if the differential cost decreases.

For the indicated application, every allowed \(x\) is nonrational by [the field exclusion of C995 v1](Yin_C_G0995_v1.md#statement).
Thus a construction with a fixed margin below \(0.8588-\log2\) would contradict the conditional height estimate.
This reduction leaves open whether either of the two restricted types can meet that target along hypothetical shrinking records.
It gives no decision on the unrestricted Lehmer problem.

## Assessment history

### Decision two-swaps-and-one-quotient

| Field | Value |
| --- | --- |
| date | 2027-01-01T08:59 |
| status | proved |
| reason | I accept (1) through (12) and the equivalence with a fixed strict margin after R3234 and R3235. The roots in the transported lists are coherent before taking the last root of order at most two. Two disjoint sets of partners give independent choices even when parity requires two extra equal-coefficient positions. The correction for repeated indices is relative and the two averages are the same at every place. The selected quotient works for the sum of costs. The single root case keeps the multiplier, and the loss does not transfer a non-strict threshold unchanged. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C995 v5](#statement) | Reduction of a genuine product to one radical of a quotient of two representatives at a relative loss tending to zero, with the multiplier preserved in the single root exception. |
| argument | [Transport in each block](#transport) | Exact roots of quotients and compatibility under the alternating permutations. |
| argument | [Choice of partners](#choices) | Two disjoint sets with independent choices and a fixed sign within each set. |
| argument | [Full cost of pair differences](#distance) | Same average for the real absolute value and every finite level. |
| argument | [Comparison at infinity](#infinite) | Exchangeability and the constant sign of the coefficient differences. |
| argument | [Distinct positions](#sampling) | Translation of the classes, collision probabilities and the relative sampling loss. |
| argument | [One global choice](#selection) | Combining the costs before selecting the pair and proving the consequence with a strict margin. |
| argument | [Limitations](#scope) | Single position, rational exponent and the remaining spectral application. |
| dependency | [C995 v3](Yin_C_G0995_v3.md#statement) | Allowed products and threshold hypotheses. |
| dependency | [C933 v35](Yin_C_G0933_v35.md#records) | Eventual properties on shrinking sequences. |
| dependency | [Smy08](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization) | Primitive minimal polynomial convention. |
| dependency | [BGH21](../audits/literature/BGH21/Yin_U001.md#normalization) | Absolute logarithmic height. |
| dependency | [C995 v3](Yin_C_G0995_v3.md#action) | Alternating permutations, changes of signs and all block relations. |
| dependency | [C995 v3](Yin_C_G0995_v3.md#local) | First order rules and local averages. |
| dependency | [C995 v3](Yin_C_G0995_v3.md#torsion) | Torsion multiplicity under the cost hypothesis. |
| dependency | [C995 v3](Yin_C_G0995_v3.md#descent) | Class over the compositum and cleared exponents. |
| dependency | [C995 v1](Yin_C_G0995_v1.md#actions) | Supported alternating groups and perfectness. |
| dependency | [C995 v1](Yin_C_G0995_v1.md#statement) | Exclusion from the solvable base. |
| dependency | [JT26b](../audits/literature/JT26b/Yin_U001.md#global) | Normalized local sum. |
| dependency | [JT26b](../audits/literature/JT26b/Yin_U001.md#comparison) | Spectral identification. |
| support | [../audits/literature/SR13/readme.md](../audits/literature/SR13/readme.md#real) | Attribution of the one-dimensional energy identity proved here for finite distributions. |
| support | [C1022 v9](Yin_C_G1022_v9.md#charge) | Conditional application at a fixed height threshold. |
| review | [R3234](../audits/reviews/Yin_R_G3234_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |
| review | [R3235](../audits/reviews/Yin_R_G3235_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |

## Current assessment

[Selected decision](#decision-two-swaps-and-one-quotient)
