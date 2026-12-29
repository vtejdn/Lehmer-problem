---
author: Yin
---

# Conditional independence and the height of a product from several strict records

On 29 December 2026 UTC in draft D171 I investigated the coordinating agent's proposed height inequality for [the relative projection test](../strategies/Yin_S_G0056.md#relative) for Sheng Yin under the [individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) of [Lehmer's problem](../tasks/Yin_T_G0002_v1.md#contract).
The [earlier conditional means and variance identity](Yin_C_G0901_v159.md#moments) concern products of positive powers of exterior products in increasing degree.
The [two-record inversion argument](Yin_C_G0901_v244.md#block-inversions) allows separate actions when the two block sizes exceed both block counts.
Here the same separation lets us condition once for an arbitrary finite family and estimate the first absolute moment for radicals of arbitrary conjugate monomials.
This bounds cancellation of heights in a multiplicative substitution.
A bound for a [mixed monomial's total measure](Yin_C_G0901_v103.md#statement) addresses a different quantity, since passing from height to measure multiplies by the degree of the output.

<a id="statement"></a>
## The height bound and the field on which to condition

Write \(h\) for the [absolute logarithmic Weil height](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization) and \(m(x)=[\mathbb Q(x):\mathbb Q]h(x)\).
Fix \(M>0\) and take any finite nonempty family \(x_i\) of strict degree records with distinct degrees \(d_i\ge D\) and \(0<m(x_i)\le M\).
A record first attains the running minimum of positive total logarithmic measures of integer polynomials at its own degree.
Take \(D\) sufficiently large in terms of \(M\).
By the [strict-record reduction](Yin_C_G0901_v163.md#rows), each \(x_i\) is a reciprocal unit with no torsion quotient between distinct conjugates.
The [canonical partition](Yin_C_G0345_v270.md#statement) of its inverse pairs has \(u_i\) blocks of size \(b_i\), with \(d_i=2u_i b_i\).
Write \(L_i\) for the rational splitting field, \(P_i\) for the field of the permutation action on inverse pairs and \(B_i\) for that of the action on the blocks.
All fields lie in a fixed algebraic closure of \(\mathbb Q\) in \(\mathbb C\).

Let \(A/\mathbb Q\) be a possibly infinite normal extension such that
\[
                  B_i\subseteq A,\qquad P_i\not\subseteq A
                  \qquad\text{for every }i.                              \tag{1}
\]
Let \(K=A^{\rm sol}\) be the compositum of all finite solvable Galois extensions of \(A\).
Under \(\max_i u_i<\min_i b_i\), [the construction below](#base) allows \(K\) to include the splitting fields of all records of degree below \(D\).
For any \(w\in K^\times\) and \(z_i\in D(x_i)\), put \(y=w\prod_i z_i\).
Here \(D(x_i)\) consists of all torsion twists of radicals of monomials with integer exponents in the conjugates of \(x_i\).
Then
\[
 h(y)\ \ge\ \max\left\{h(w),\ \frac{1}{2\sqrt3}
                          \left(\sum_i h(z_i)^2\right)^{1/2}\right\}.       \tag{2}
\]
In fact omitting any subset of the \(z_i\) cannot increase the height.

Take a finite Galois extension \(E/\mathbb Q\) containing all \(L_i\), \(w\) and the \(z_i\).
For uniform \(g\in\operatorname{Gal}(E/\mathbb Q)\), condition on its restriction to \(E\cap K\).
On every such fiber, the \(X_i=\log|g z_i|\) are independent with mean zero.
The law of each \(X_i\) can depend on the fiber.
The assertions concern log moduli, so the possible choices of a radical under an embedding will have no effect.

<a id="base"></a>
## Including all earlier fields at once

Put \(M_0=\max(M,\log 2)\) and \(b_*=\min_i b_i\).
Let \(F\) be the compositum of the splitting fields of all nonzero algebraic \(x\) with \(0<m(x)\le M_0\) whose product over the conjugates equal to \(x\) modulo torsion has degree below \(D\).
This includes all earlier records since \(X-2\) gives the bound \(\log 2\) from degree one.
Let \(F_*\) be the union of towers over \(F\) allowing solvable Galois steps and single adjunctions of degree below \(b_*\).
Both fields are normal over \(\mathbb Q\), since conjugating any defining input or tower preserves the conditions and towers can be combined by base change.

Matching means that some conjugates have nonzero powers equal up to torsion.
By [compression and matching](Yin_C_G0901_v87.md#small), matching forces equal compressed degrees.
The records are already compressed, so they are pairwise unmatched and each is unmatched to every input defining \(F\).
The [relative alternating theorem](Yin_C_G0901_v87.md#statement) at ceiling \(M_0\) therefore gives
\[
      \Delta_i=(A_{b_i})^{u_i}\ \le\ \operatorname{Gal}(F_*P_i/F_*)
                  \quad\text{on the pairs of }x_i.                       \tag{3}
\]
Indeed \(F\) is an intermediate normal base in that theorem for each \(i\), and all the steps used here are allowed for that \(i\).
If \(u_i<b_*\), then \(B_i\subseteq F_*\) by stabilizing the \(u_i\) blocks successively, with each index at most \(u_i\).
Thus the separation of sizes from counts allows \(A=F_*\) in (1).

In particular [the explicit block bound (2)](Yin_C_G0901_v150.md#statement) gives \(u_i<C_M\log^{36}(8d_i)\), with \(C_M=16M^2\cdot29920^{36}\).
As \(t/\log^{36}(8t)\) is eventually increasing, \(b_*>D/(2C_M\log^{36}(8D))\).
Consequently separation holds if
\[
             \log(8\max_i d_i)\ \le\
             \frac{D^{1/36}}{(2C_M^2)^{1/36}\log(8D)}.
\]
This covers \([D,\exp(D^c)]\) for every fixed \(0<c<1/36\) and all sufficiently large \(D\) in terms of \(M,c\).

More generally take \(A=F_*\prod_j B_j\).
It suffices that none of the groups \(\operatorname{Gal}(B_j/\mathbb Q)\) have \(A_{b_i}\) as a composition factor for any \(i\).
Indeed \(\operatorname{Gal}(A/F_*)\) is a subdirect product of the groups \(\operatorname{Gal}(B_j/(F_*\cap B_j))\), each normal in the corresponding rational group.
The [composition-factor argument for subdirect products](Yin_C_G0901_v106.md#factors) excludes every such factor from \(\operatorname{Gal}(A/F_*)\).
If \(P_i\subseteq A\), then \(\operatorname{Gal}(F_*P_i/F_*)\) would be a quotient of \(\operatorname{Gal}(A/F_*)\) containing the normal subgroup \(\Delta_i\) by (3), a contradiction.

<a id="actions"></a>
## Independent actions on the actual roots

For any \(A\) satisfying (1), \(K/\mathbb Q\) is normal.
The nontrivial group \(\operatorname{Gal}(AP_i/A)\) is normal in \(\operatorname{Gal}(P_i/\mathbb Q)\) under restriction, so it contains the [unique minimal normal subgroup](Yin_C_G0345_v270.md#partition) \(\Delta_i\).
It is therefore nonsolvable and \(P_i\not\subseteq K\), since each finite Galois subextension of \(K/A\) is solvable.
On the other hand \(P_i^{\Delta_i}\subseteq K\), since over \(B_i\) this field records only the permutation parities within the blocks.
Apply [the joint label-field identity (3)](Yin_C_G0901_v106.md#independence) with external field \(K\), input ceiling \(M_0\) and auxiliary ceiling one.
All indices survive, the base enlarged by all block fields and parities is still \(K\), and restriction identifies
\[
            \operatorname{Gal}\left(K\prod_i P_i/K\right)
                    \simeq\prod_i\Delta_i.                                \tag{4}
\]

Use the [two actions on roots](Yin_C_G0345_v274.md#statement).
In the independent inversion case choose one representative of each inverse pair arbitrarily.
In the oriented case choose one of the canonical halves on each block.
Let \(J_i\) be generated by the pure even permutations on each block and, in the inversion case, the even sign changes on each block.
A sign change replaces a representative by its inverse.
We claim that restriction gives the exact equality
\[
        H=\operatorname{Gal}\left(K\prod_i L_i/K\right)
                      \simeq\prod_i J_i.                                  \tag{5}
\]

For the upper inclusion, on the subgroup of \(\operatorname{Gal}(L_i/\mathbb Q)\) fixing \(B_i\), record the permutation parity and one further sign per block.
Use the product of the signs in the inversion case and the common orientation sign in the oriented case.
These data are homomorphisms to elementary abelian two-groups since the blocks are fixed individually.
The fixed fields of their kernels are abelian over \(B_i\), hence contained in \(K\) by base change to \(A\).
Thus the restriction of \(H\) lies in the displayed product.

For the converse use the [relative lift calculation](Yin_C_G0901_v159.md#orbits) with the other coordinates of (4) fixed.
Lift a three-cycle on one block of \(i\), trivial on every other label, to \(s\in H\) by (4) and Galois restriction.
Since \(s^3\) acts by signs alone, \(s^6=1\) and \(s^4\) has order three with the same label permutation as \(s\).
Outside those three pairs \(s\) acts by signs, so \(s^4\) fixes all other roots, including those from every other record.
In the oriented case \(s^4\) is the pure cycle because the common sign on the block disappears.
In the inversion case the [double flips](Yin_C_G0345_v274.md#cycles) in the individual rational group lift to the full rational Galois group of \(K\prod_i L_i\).
Choose such a lift \(t\) of a flip on one moved label and one spare label of the same block.
The commutator \(s^4 t s^{-4}t^{-1}\) belongs to \(H\) by normality and is trivial on all other records.
On this block it flips just the chosen moved label and its cyclic successor, since conjugation permutes sign changes according to the label permutation.
Varying the cycle and the moved label gives every double flip there.
They cancel any remaining signs in \(s^4\), which are even since the signed cycle has order three.
The resulting pure cycles generate each alternating factor, and all these actions are supported on their own block.
This proves (5).

<a id="laws"></a>
## Conditional laws and the first absolute moment

The conditioning fibers in \(\operatorname{Gal}(E/\mathbb Q)\) are cosets \(g_0\operatorname{Gal}(E/(E\cap K))\).
By Galois restriction the subgroup in this formula is the image of \(\operatorname{Gal}(EK/K)\), so its restriction to the \(L_i\) is precisely (5) with equal fiber sizes.
For each \(i\) choose an integer \(q_i\ge1\) such that \(z_i^{q_i}=a_i\) is a monomial in the actual roots in \(L_i\), absorbing the torsion into the exponent.
Thus the conditional joint law is that of
\[
             \left(q_i^{-1}\log|g_0 j_i(a_i)|\right)_i,
             \qquad j_i\ \text{independent uniform in }J_i.              \tag{6}
\]
In the inversion case averaging over even flips balances the two signs at each individual label.
In the oriented case averaging over the alternating group sends each representative uniformly over its half, whose product is torsion by [record minimality](Yin_C_G0901_v84.md#modules).
In either case the mean of the log modulus after \(g_0\) vanishes for each representative and thus for each monomial in (6).

Write \(T=\log|g w|\), constant on each conditioning fiber, and \(S=T+\sum_i X_i\).
Every \(z_i\) is a unit.
By the height formula applied to a number and its inverse, \(2h(y)=\mathbb E|S|+f(w)\), where \(f(w)\ge0\) is the normalized sum of absolute log values at finite places and is unchanged on multiplying by units.
Also \(2h(z_i)=\mathbb E|X_i|\).
On each fiber, averaging first over any omitted coordinates and applying convexity of absolute value proves the height monotonicity on taking subsets, including the empty subset.

On a fixed fiber write \(\mathbb E_0\) for expectation and take an independent copy \(X'\) of the entire vector \(X\).
The differences \(X_i-X_i'\) are independent and symmetric there.
For independent uniform signs \(\epsilon_i\) and a real vector \(v\), put \(R=\sum_i\epsilon_i v_i\).
Expanding gives \(\mathbb E_\epsilon R^2=\|v\|_2^2\) and \(\mathbb E_\epsilon R^4=3\|v\|_2^4-2\sum_i v_i^4\).
Hölder's inequality \((\mathbb E_\epsilon R^2)^3\le(\mathbb E_\epsilon |R|)^2\mathbb E_\epsilon R^4\) yields \(\mathbb E_\epsilon |R|\ge\|v\|_2/\sqrt3\), also for \(v=0\).
Subtracting \(T+\sum_i X_i'\) from \(S\) cancels \(T\), so the triangle inequality and symmetry give
\[
 \begin{aligned}
  2\mathbb E_0|S|
   &\ge \mathbb E_0\left|\sum_i(X_i-X_i')\right|
    = \mathbb E_0\mathbb E_\epsilon\left|\sum_i\epsilon_i(X_i-X_i')\right|\\
   &\ge \frac1{\sqrt3}\mathbb E_0\|X-X'\|_2
    \ge \frac1{\sqrt3}\mathbb E_0\|X\|_2 .
 \end{aligned}
\]
The last step averages \(X'\) first, using its zero mean.
Averaging over the fibers and applying convexity to the vector of absolute values gives
\[
     4h(y)\ \ge\ 2\mathbb E|S|\ \ge\ \frac{1}{\sqrt3}\mathbb E\|X\|_2
        \ \ge\ \frac{1}{\sqrt3}\|(\mathbb E|X_i|)_i\|_2
        \ =\ \frac{2}{\sqrt3}\|(h(z_i))_i\|_2 ,
\]
which proves (2).

<a id="equality"></a>
## When the height stays unchanged

Equality \(h(y)=h(w)\) holds exactly when on each fiber all possible \(S\) have the same weak sign as \(T\), with \(S=0\) required if \(T=0\).
Indeed this is the equality condition in the absolute-value inequality with mean \(T\).
For \(T\ne0\), independence makes this equivalent to
\[
            |T|\ \ge\ \sum_i\max\{-\operatorname{sgn}(T)x:
                                      x\in\operatorname{supp}_0 X_i\},
\]
where the supports are conditional on that fiber.
Each maximum is at least \(\mathbb E_0|X_i|/2\) by centering.
For \(T=0\), equality forces each \(X_i\) to vanish on the fiber, by independence and centering.
Thus height equality implies \(\sum_i h(z_i)\le\mathbb E|T|\le 2h(w)\).
These restrictions do not force a smaller-measure candidate from a substitution to belong to the indicated multiplicative group.
If (1) fails because a later block action already supplies an earlier label field, the proof of joint independence also loses that coordinate.

## Assessment history

### Decision conditional

| Field | Value |
| --- | --- |
| date | 2026-12-29T10:04 |
| status | proved |
| reason | I accept the joint law under the stated survival hypothesis. The independent action fixes the conditioning field, and symmetrization gives the asserted lower bound without a bound on the number of records. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Height and conditional laws](#statement) | Uniform record threshold, distinct degrees, normal base, radicals of conjugate monomials with torsion twists, nonzero base multiplier and every finite Galois field as specified. |
| argument | [Earlier fields](#base) | Normal towers, joint unmatchedness, strict separation, explicit interval and alternative composition-factor condition. |
| argument | [Exact root actions](#actions) | Solvable extension, survival, independent label factors, sign kernels, fourth powers and commutators on the full compositum. |
| argument | [Laws and heights](#laws) | Uniform restriction, radical powers, centering, finite places, arbitrary deletions, symmetrization and the numerical constant. |
| argument | [Equality](#equality) | Fiberwise sign criterion, simultaneous extrema, zero conditional sum and the resulting sum of heights. |
| dependency | [Absolute height](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization) | Total measure, normalized places, weights under extension and finite contributions. |
| dependency | [Strict decreases](Yin_C_G0901_v163.md#rows) | Unit and reciprocity reduction and exclusion of nonsingleton torsion classes. |
| dependency | [Canonical blocks](Yin_C_G0345_v270.md#statement) | Uniform threshold, inverse-pair action and alternating factors. |
| dependency | [Normal subgroups](Yin_C_G0345_v270.md#partition) | Block size, independent support and uniqueness of the minimal nontrivial normal subgroup. |
| dependency | [Compression and matching](Yin_C_G0901_v87.md#small) | Equality of compressed degrees for matches and application to the earlier fields. |
| dependency | [Relative alternating theorem](Yin_C_G0901_v87.md#statement) | Intermediate normal bases, unmatched inputs and the allowed tower degrees. |
| dependency | [Tower argument](Yin_C_G0901_v87.md#independence) | Base change and preservation of the alternating product in the union of towers. |
| dependency | [Block count](Yin_C_G0901_v150.md#statement) | Unrestricted estimate (2) with two roots per label and the common ceiling. |
| dependency | [Explicit constants](Yin_C_G0901_v150.md#curve) | Two independent labels in one block, the joint degree bound and the square giving exponent 36. |
| dependency | [Joint theorem hypotheses](Yin_C_G0901_v106.md#statement) | Normal external field, unmatched sources, uniform thresholds and the surviving set. |
| dependency | [Joint label identity](Yin_C_G0901_v106.md#independence) | Parity extension and identification of the whole restriction image in (3). |
| dependency | [Subdirect products](Yin_C_G0901_v106.md#factors) | Inheritance of composition factors by a finite subdirect product from its coordinate images. |
| dependency | [Root alternatives](Yin_C_G0345_v274.md#statement) | Even flips or canonical inverse halves for reciprocal torsion-separated units. |
| dependency | [Supported permutations](Yin_C_G0345_v274.md#cycles) | Availability of rational double flips and compatibility of the oriented choices. |
| dependency | [Oriented norm](Yin_C_G0345_v274.md#fields) | Degree and total measure of each half-product before applying record minimality. |
| dependency | [Relative lifts](Yin_C_G0901_v159.md#orbits) | Commutators, fourth powers and correction by even signs with other fields fixed. |
| dependency | [Oriented relations](Yin_C_G0901_v84.md#modules) | Common block signs and torsion of every oriented half-product at a strict record. |
| review | [R2631](../audits/reviews/Yin_R_G2631_v1.md#finding) | Isolated independent review of the normal base, exact action, conditional laws, height inequalities, equality criterion and numerical estimates. |

## Current assessment

[Selected decision](#decision-conditional)
