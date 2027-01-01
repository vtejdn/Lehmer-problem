---
author: Yin
---

# Simultaneous pivots for overlapping power intervals in a spectral height inequality

<a id="origin"></a>
## From aligned powers to arbitrary overlaps

On 1 January 2027 UTC I developed this project deduction for Sheng Yin under the [individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) of the [common Lehmer contract](../tasks/Yin_T_G0002_v1.md#contract).
This is the direct successor of [C1031 v1](Yin_C_G1031_v1.md#decision-conditional-interval-comparison).
The [unit chains in L467](../ledger/Yin_L_G0467_v1.md#spectral-unit-tests) attain all scalar contacts when one column annihilates the compatible marks.
The [first-order bound (3) of v1](Yin_C_G1031_v1.md#statement) allows arbitrary signed powers but loses twice the mass of mismatched contacts, weighted by the prime logarithms.
Here we keep the two columns together and compare their pivots with the contacts between slots of the same sign in an auxiliary test.
The resulting error depends on the heights of differences of powers.
This extends the first-order comparison at zero weights and the identity metric, leaving the [other tests of v1](Yin_C_G1031_v1.md#limits) and the [pause of S12](../strategies/Yin_S_G0012.md#integer-reconstruction) unchanged.

<a id="data"></a>
## Powers, heights and comparison forms

Take any sequence of [strict records of C933 v35, (9)](Yin_C_G0933_v35.md#records) of degree \(d\) and positive total logarithmic Mahler measure \(\mu\to0\).
Each record attains the least positive measure among nonzero integer polynomials of degree at most \(d\), strictly below the minimum through \(d-1\).
We use natural logarithms and the [Haar probability integral of Den09 v1, pp. 1–2](../audits/literature/Den09/Yin_U001.md#mahler-measure).
The [one-variable formula](../audits/literature/Den09/Yin_U001.md#root-formula-scope) derived from [Hay59, Part I, Section 1.2, pp. 3–4, (1.2)](../audits/literature/Hay59/Yin_U001.md#hay59-u001) is
\[
 m\left(c\prod_j(X-z_j)\right)=\log|c|+\sum_j\log\max(1,|z_j|),
 \qquad c\ne0,
\]
with all multiplicities, including zeros at the origin and on the unit circle.
By the cited record argument we work on the tail where the record is monic, irreducible and reciprocal, with a nontorsion unit root \(\alpha\) of full degree under every positive power.
Its [absolute logarithmic Weil height](../audits/literature/BGH21/Yin_U001.md#normalization) is \(h=\mu/d\) by the [primitive minimum convention](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization).

Let \(\mathcal N\) be a nonempty finite set of positive integers with \(N=\max\mathcal N\).
Take \(I=[u_0,u_1)\), \(0<u_0<u_1\), with \(I_n=nI\) pairwise disjoint for \(n\in\mathcal N\).
Put \(T=u_1/u_0\) and let \(a\) be the indicator of their union.
The mark on \(I_n\) is
\[
 P_n=[1:x_n],\qquad x_n=\epsilon_n\alpha^{\tau_n n},
 \qquad \epsilon_n,\tau_n\in\{1,-1\}
\]
with independent choices of both signs.
Use \(dB(z)=dz/z\), \(dR(z)=dz/z^2\), \(R'_n=R(I_n)=R(I)/n\) and \(R=\sum_n R'_n\).
Endpoints can be ignored throughout.

Use the [definitions of v1, (1)](Yin_C_G1031_v1.md#input) from [OpenAI, Absolute spectral height inequalities on the projective line, 14 December 2026](../audits/literature/Ope26w/readme.md#edition), denoted by Ope26w.
The [inspection of the local definitions and Lemma 2.2](../audits/literature/Ope26w/Yin_U001.md#layers-and-theorem-2-1) and the [limits of the inspection](../audits/literature/Ope26w/Yin_U001.md#audit-scope) apply throughout.
Take \(E/\mathbb Q\) finite Galois containing \(\alpha\), zero weights at all finite places and \(L=I_2\).
For \(v\mid p\) put \(n_v=[E_v:\mathbb Q_p]/[E:\mathbb Q]\), take an embedding into \(\mathbb C_p\) inducing \(v\), and use \(\nu_v=-\log|\cdot|_v\) with \(\nu_v(p)=\log p\).
For real step functions supported on our intervals write
\[
 C_p^0(f)=(\log p)\sum_{j\ge1}\int f(z)f(z/p^j)\,dR(z),
 \qquad C^0(f)=\sum_p C_p^0(f).
\]
At \(1\le u<p\) list the active slots \(s_1<\cdots<s_r\) in \(\mathbb Z\), with \(p^{s_i}u\in I_{n_i}\), and put \(t_i=p^{-s_i}\log p\).
Write \(m_{s_i,0}(u)\) for the value pivot on the common kernel of the preceding slots, as specified [below](#columns).
By [Ope26w (2.2), p. 8](../literature/pdf/Ope26w.pdf#page=8) the integrated pivots, gains and total loss from the scalar upper bound are
\[
 D_v^0=\int_{[1,p)}\sum_i p^{-s_i}m_{s_i,0}(u)\,dR(u),
 \quad G_v=D_v^0-\tfrac12 C_p^0(a),
 \quad \mathcal L=C^0(a)-\sum_v n_vD_v^0
                 =\tfrac12 C^0(a)-\sum_v n_vG_v .
\]
Indeed \(\sum_{v\mid p}n_v=1\).
The scalar contact for \(j<i\) is \(t_i\), and integrating the sum over these pairs gives \(C_p^0(a)\) by the substitution \(z=p^{s_i}u\).

The [power mark argument of v1](Yin_C_G1031_v1.md#marks) gives distinct marks, stability and positive reflection sign on the whole square for all sufficiently late records.
It uses full degree of powers, their distinct heights \(nh\) and the exclusion of totally real roots on this tail.
Thus, with \(\Gamma_0=\gamma_{\rm Euler}+\log(2\pi)\) and \(H_0(T)=(T\log T-(T-1)\log(T-1))/(T-1)\), put
\[
\begin{aligned}
 C_P(a)&=\tfrac12 R(H_0(T)-\Gamma_0)
    +\tfrac12\sum_{m<n}\int_{I_m\times I_n}\frac{dB(z)dB(z')}{|z-z'|},\\
 D_+(f)&=\tfrac14\iint f(z)f(z')\frac{dB(z)dB(z')}{z+z'},\\
 \mathcal D&=\sum_n R'_n h_{I_2}(P_n)
              +\tfrac12(C_P(a)+D_+(a))-\tfrac12 C^0(a)+\mathcal L .
\end{aligned}                                                    \tag{1}
\]
The projective height is the mean over the complex embeddings of \(\frac12\log(1+|x_n|^2)\) with \(x_n\) evaluated at the embedding, since \(x_n\) is a unit.
It is at least \(b_0=\frac12\log2\) by \(1+|x_n|^2\ge2|x_n|\) and the unit product.

**Rational hypothesis.**
For the comparison using connected components assume [Ope26w, Theorem 2.1, p. 9](../literature/pdf/Ope26w.pdf#page=9) only over \(\mathbb Q\) with \(L=I_2\), zero weights, the two coordinate marks and equal total \(dR\)-mass on the lines with orders included.
For this first rational class of [v1](Yin_C_G1031_v1.md#input) the inequality reads \(\sum_pG_p\le(C_P(a)+D_P(a))/2\) in the notation of that version, since both heights vanish.
Only order one on the support is needed here.
For equal marks the difference sign is \(+1\) and the reflection sign is \(-1\), with both signs reversed for different marks.
We assume these printed signs, including the negative reflection sign on the two diagonal blocks.
The global proof through Parts II–IV remains unverified here.
We use no global inequality on the algebraic powers.

<a id="statement"></a>
## Loss for signs on simultaneous readings

At each \(p,u\) choose auxiliary signs \(\sigma_i\in\{1,-1\}\) independently of the place over \(p\), constant by pieces of a finite interval partition for each \(p\).
Require
\[
 n_i p^{-s_i}=n_j p^{-s_j}\quad\Longrightarrow\quad \sigma_i=\sigma_j.
\]
Define
\[
\begin{aligned}
 W&=\sum_p\int_{[1,p)}\sum_{\substack{j<i\\\sigma_j\ne\sigma_i}}t_i\,dR(u),\\
 \omega(x)&=\inf_{l\ge2,\ l\in\mathbb Z}
       \left(\frac{\log l}{l-1}+\frac{l+1}{3}x\right),\\
 \mathcal E&=\sum_{n\in\mathcal N}R'_n
       \sum_{\substack{q=p^j\le TN/n\\ p\ {\rm prime},\ j\ge1}}
       \frac{\omega((T+1)qnh)}{q},
 \qquad Z=T(T+1)Nh .
\end{aligned}
\]
Only finitely many prime powers give overlaps.
For every such choice of signs the local comparison and the height estimate give
\[
 \boxed{\quad \mathcal L\ge W-\mathcal E,\qquad
       \mathcal E\le (15Z^{1/3}+Z)R .\quad}                       \tag{2}
\]

On \(\mathcal N\) join \(n\) and \(m\) by an undirected edge whenever \(m=p^j n\) for a prime \(p\) and \(j\ge1\).
Let \(R_{\max}\) be the largest sum of \(R'_n\) over a connected component.
Under the rational hypothesis,
\[
 \boxed{\quad
 \mathcal D\ge \tfrac12D_+(a)+b_0(R-R_{\max})-\mathcal E,
 \qquad \tfrac12D_+(a)\ge\frac{T-1}{8(T+1)}R .
 \quad}                                                          \tag{3}
\]
In particular \(\mathcal D>0\) eventually if \(Nh\to0\) and \(1+\delta\le T\le T_0\) for fixed \(\delta>0\) and finite \(T_0\).
The conclusion also holds if \(Z\to0\) and \(\limsup R_{\max}/R<1\).
All choices of intervals, indices and signs can vary subject to these conditions.

For \(I=[1,2)\), \(\mathcal N=\{2^j:0\le j\le K\}\) and \(N=2^K\to\infty\), the [mismatched contact sum of v1](Yin_C_G1031_v1.md#statement) satisfies \(C_{\rm mis}/R\to\infty\).
In this example
\[
 \mathcal D\ge \log\min(N,h^{-1})-\tfrac12\log N-O(1),             \tag{4}
\]
with an absolute constant, so \(\mathcal D\to+\infty\) if \(Nh^2\to0\).
The proofs of (2) and (4) are independent of the rational hypothesis.

<a id="columns"></a>
## Replacing one kernel factor at all later slots

Fix \(p,v,u\) and use Fontaine's ring \(\mathcal A=A_{\rm inf}\) with Frobenius \(\varphi\), evaluation \(\theta_s=\theta\varphi^s\) and \(\xi_s=\varphi^{-s}(p-\langle p\rangle)\) from [Ope26w, p. 8](../literature/pdf/Ope26w.pdf#page=8).
We use the valuation ring \(\mathcal A/p\mathcal A=\mathcal O_{\mathbb C_p^\flat}\), its valuation \(\nu^\flat\), the unit criterion and (2.5) on [p. 10](../literature/pdf/Ope26w.pdf#page=10).
Choose one multiplicative lift \(\langle\alpha\rangle\) of the local unit using compatible roots.
For each slot set
\[
 \rho_i=\tau_{n_i}n_i p^{-s_i},\qquad
 X_i=\epsilon_{n_i}\varphi^{-s_i}(\langle\alpha\rangle^{\tau_{n_i}n_i})
          \in\mathcal A^\times .
\]
The sign \(\epsilon_{n_i}\) is the constant integer sign in \(\mathcal A\), including at two.
For \(l\ge i\),
\[
 \theta_{s_l}X_i=\epsilon_{n_i}\alpha^{\tau_{n_i}n_i p^{s_l-s_i}}.   \tag{5}
\]
If \(\rho_i=\rho_j\), the two lifts \(X_i/\epsilon_{n_i}\) and \(X_j/\epsilon_{n_j}\) coincide by the Frobenius rule on multiplicative lifts.
In particular \(\sigma_i=\sigma_j\) in that case.

The input at zero weights is \(\mathcal A^2\), since the flag basis is unimodular.
There is just the value reading \(y\mapsto\theta_{s_i}((1,X_i)y)\) at each slot.
Indeed the image of \(X_i\) in the order-one quotient is determined by its evaluation \(x_{n_i}\).
The pivot is the least valuation of a nonzero output on the columns satisfying all earlier readings.
We may use increasing \(s_i\) by [Lemma 2.2, pp. 10–11](../literature/pdf/Ope26w.pdf#page=10).

For each \(i\) we have
\[
 \sum_{j>i}t_j<t_i,                                               \tag{6}
\]
since the finite sum is bounded by an initial segment of the geometric series with terms \(t_i p^{-k}\), \(k\ge1\).
This is strict also for \(p=2\).
When later slots remain, put \(Q_i=\prod_{j>i}\xi_{s_j}\).
Modulo \(p\), the element \(p-\xi_{s_i}\) has tilt valuation \(t_i\), whereas \(Q_i\) has valuation \(\sum_{j>i}t_j\).
Hence the latter reduction divides the former in the valuation ring.
Lifting the quotient gives \(p-\xi_{s_i}=Q_i V+pZ_i\) in \(\mathcal A\), and thus
\[
 \xi_{s_i}\equiv pU_i\pmod{Q_i\mathcal A},\qquad U_i=1-Z_i .
                                                                    \tag{7}
\]
For \(j>i\), (2.5) gives \(\nu_v(\theta_{s_j}\xi_{s_i})=\log p\), so \(\theta_{s_j}U_i\) is a unit.
The unit criterion gives \(U_i\in\mathcal A^\times\).
Consequently a column multiplied by \(\xi_{s_i}\) and the same column multiplied by \(p\) generate identical \(\mathcal A\)-modules of simultaneous evaluations on the later slots.

<a id="pairing"></a>
## A common submodule for the remaining readings

Let \(\Pi_i\) send a column to the tuple of its coordinatewise evaluations under \(\theta_{s_j}\) for \(j\ge i\).
Use the componentwise \(\mathcal A\)-action through these maps.
Let \(K_i\subseteq\mathcal A^2\) be the actual common kernel before slot \(i\).
Write
\[
 e_1=(1,0)^t,\qquad v_C=(-C,1)^t,\qquad
 L_k(C)=\mathcal A p^ke_1+\mathcal A v_C .
\]
Before the reading we maintain
\[
 \Pi_i(K_i)\supseteq \Pi_i\big(\Delta p^b L_k(C)\big).             \tag{8}
\]
Among the earlier slots there are \(b\) disjoint pairs and \(k\) unpaired slots, called pending below.
When \(k>0\) all pending slots have the same \(\rho\), and the center \(C=X_c\) belongs to one of them.
When \(k=0\) the module \(L_0(C)=\mathcal A^2\) needs no center.
The factor \(\Delta\) starts at one and accumulates the differences specified below.
Initially \(b=k=0\) and (8) holds with equality.

A column on the right of (8) has one representative in \(K_i\) with the same evaluations at the current and all later slots.
Thus a nonzero current output gives an upper bound for the actual pivot.
A zero current output gives a representative in \(K_{i+1}\) and retains all its later evaluations.
This proves the induction rule for (8), allowing (7) after imposing the current kernel.
When \(i=r\) no further inclusion is needed.

In the following steps write \(X=X_i\) and omit the common factor \(\Delta p^b\) from the columns.
For a nonzero output the contribution of this factor to the weighted pivot is
\[
 b t_i + p^{-s_i}\nu_v(\theta_{s_i}\Delta).
\]
All accumulated factors have nonzero evaluations where used, as checked [below](#errors).

**Adding a pending slot.**
If \(k=0\), take \(C=X\).
If \(k>0\) and \(X=C\), keep the center.
There is one more case when \(p=2\), \(k=1\), \(\rho_i=\rho_c\) and \(X=-C\).
Here \(L_1(C)=L_1(X)\) since \(X-C\in p\mathcal A\), and we use \(X\) as the new center.
In all three cases the module at this step is \(L_k(X)\).
The pivot from \(p^ke_1\) costs \(kt_i\) beyond the omitted contribution.
The columns \(\xi_{s_i}p^ke_1,v_X\) vanish at the current reading.
By (7) their later images contain those of \(L_{k+1}(X)\).
Add \(i\) to the pending set and use \(i\) as center, including when the sign changed.

**Removing a pair at two with opposite signs.**
Suppose \(p=2\), \(k\ge2\), \(\rho_i=\rho_c\) and \(X=-C\).
Write \(X-C=pU\) with \(U=-C\) a unit.
The extra pivot cost from \(v_C\) is \(t_i\).
The two columns
\[
 \xi_{s_i}v_C,\qquad p^ke_1-p^{k-1}U^{-1}v_C
\]
vanish at this reading since \((1,X)v_C=pU\).
Their later images contain those of \(pv_C\) and \(p^ke_1\), using (7) and \(k-1\ge1\).
This gives \(pL_{k-1}(C)\) with no change to \(\Delta\).

**All other removals.**
Here \(k\ge1\).
Set \(F_i=X-C\).
The extra pivot cost from \(v_C\) is \(p^{-s_i}\nu_v(\theta_{s_i}F_i)\).
The columns \(\xi_{s_i}v_C,p^k v_X\) vanish at the current reading.
Their later images contain those of \(pv_C\) and \(p^kF_i e_1\), by (7) and \(v_X=v_C-F_i e_1\).
In particular they contain the images of \(pF_i L_{k-1}(C)\).
Multiply \(\Delta\) by \(F_i\) for subsequent slots.

In both removals pair \(i\) with a pending slot \(j(i)\), decrease \(k\) by one and increase \(b\) by one.
For \(k\ge2\) before the decrease take the earliest pending slot other than \(c\), so that the center remains pending.
For \(k=1\) remove \(c\) and discard the center.
The rules preserve (8) and the asserted property of the pending set.
By (5) and nontorsion, equality or opposition of these lifts can only occur at equal \(\rho\).
All these choices use the indices and signs alone and can be made identically at every \(v\mid p\).

<a id="count"></a>
## Comparing the pivot sum with same-sign contacts

Let \(J\) be the set of indices at which a factor \(F_i\) is introduced.
For fixed \(p,v,u\) define the nonnegative errors
\[
 e_l=\sum_{\substack{i\in J\\i\le l}}
           p^{-s_l}\nu_v(\theta_{s_l} F_i).
\]
The term \(i=l\) comes from the current pivot, and all \(i<l\) come from the common factor \(\Delta\) in (8).
Let \(b_l,k_l\) be the counts before slot \(l\).
The three steps give
\[
 p^{-s_l}m_{s_l,0}(u)\le (b_l+d_l)t_l+e_l,\qquad
 d_l=\begin{cases}
 k_l&\text{when adding a pending slot},\\
 1&\text{when removing a pair at two with equal }\rho\text{ and opposite lift signs},\\
 0&\text{at every other removal}.
 \end{cases}                                                       \tag{9}
\]
We claim that
\[
 \sum_l p^{-s_l}m_{s_l,0}(u)
 \le \sum_l t_l\,\#\{j<l:\sigma_j=\sigma_l\}+\sum_l e_l .           \tag{10}
\]

To compare the two counts at \(l\), first consider the pending slots.
Their auxiliary signs agree because their \(\rho\)'s agree.
On adding a slot they all agree with \(\sigma_l\), so their same-sign count equals \(d_l\).
At a removal with opposite auxiliary signs their same-sign count and \(d_l\) are both zero.
At a removal with equal auxiliary signs the count is \(k_l\) and exceeds \(d_l\) by at least one, since the case \(d_l=1\) requires \(k_l\ge2\).

Now each previously removed pair contributes one to \(b_l\).
For a pair of opposite auxiliary signs this equals its same-sign count at \(l\).
For a pair of equal auxiliary signs removed at \(i\), its excess over its same-sign count is at most one at each \(l>i\).
The total possible weighted excess from this pair is at most \(\sum_{l>i}t_l<t_i\) by (6).
The saving of at least \(t_i\) at its own removal covers this entire excess.
Each such saving is used for just the pair formed at that step, proving (10).

<a id="errors"></a>
## Evaluations of a difference after the pair is removed

For \(i\in J\) write \(j=j(i)<i\) and let \(c\) be the center index just before the removal.
We have \(\rho_j=\rho_c\), including when a dyadic sign change has replaced the center.
Indeed that change adds a slot with the same \(\rho\) as the previous pending slot, and a removal from at least two pending slots leaves the center among them.
For every \(l\ge i\), (5) gives
\[
 \theta_{s_l}F_i
   =\epsilon_{n_i}\alpha^{\tau_{n_i}n_i p^{s_l-s_i}}
     -\epsilon_{n_c}\alpha^{\tau_{n_j}n_j p^{s_l-s_j}}.             \tag{11}
\]
The second sign belongs to \(c\), even if it differs from the sign at \(j\).
The exponent can use \(j\) since the two normalized signed exponents are equal.
If the two exponents in (11) agree then \(\rho_i=\rho_c\).
Equal lift signs would have given an addition, and opposite lift signs at two were both treated without a factor.
Thus this equality in (11) with \(i\in J\) can occur only for odd \(p\) with opposite lift signs.
The difference is then twice a unit up to sign and has valuation zero.

In the other case put \(q=p^{s_l-s_j}\), \(n=n_j\) and
\[
 e=\tau_{n_i}n_i p^{s_l-s_i}-\tau_{n_j}n q .
\]
This exponent is a nonzero integer, so nontorsion implies that (11) is nonzero.
Both \(p^{s_i}u/n_i\) and \(p^{s_j}u/n\) belong to \(I\).
It follows that \(n_i p^{s_l-s_i}\le T qn\), giving \(|e|\le (T+1)qn\).
Also \(p^{s_l}u\in qI_n\cap I_{n_l}\) implies \(qn\le TN\).
Dividing (11) by a signed unit reduces its valuation to \(\nu_v(1-y)\) for \(y=\epsilon_{n_i}\epsilon_{n_c}\alpha^e\).
This is a nontorsion unit of height \(|e|h\), independent of \(v\).

Use [C345 v730, (1)](Yin_C_G0345_v730.md#statement) in the form [v1, (20)](Yin_C_G1031_v1.md#sum).
Its \(t=1\) cyclotomic factor has coefficient one, and all the other terms are nonnegative.
All finite valuations of \(1-y\) are nonnegative as well.
The function \(\omega\) is nondecreasing as the infimum of nondecreasing functions.
We obtain
\[
 \sum_{v\mid p}n_v\nu_v(\theta_{s_l}F_i)
 \le\sum_{v\ {\rm finite}}n_v\nu_v(1-y)
 \le\omega(|e|h)\le\omega((T+1)qnh).                              \tag{12}
\]
The last bound also holds in the zero-valuation case of equal exponents.

For fixed slots and \(l\), assign the term of \(F_i\) in \(e_l\) to \((j(i),l)\).
This is injective because a removed slot cannot be paired again.
For fixed \(p,q,n\), change variables to \(z=p^{s_l}u\).
At a given \(z\) there is a unique \(s_l,u\) with \(1\le u<p\), and \(q\) determines the lower slot \(s_j\).
Hence these terms count \(z\) at most once.
Their support is in the disjoint pieces \(qI_n\cap I_m\) as \(m\) varies, including possible \(m=n\).
Since \(p^{-s_l}dR(u)=dR(z)\), the total measure is at most \(R(qI_n)=R'_n/q\).
The slot data have finite partitions and the place sum in (12) applies on each piece.
Consequently
\[
 \sum_p\sum_{v\mid p}n_v
       \int_{[1,p)}\sum_l e_l\,dR(u)\le\mathcal E .
\]
Integrating (10) now proves \(\mathcal L\ge W-\mathcal E\).

For \(0<x\le1\) take \(l=1+\lceil x^{-2/3}\rceil\) in \(\omega\).
Then
\[
 \omega(x)\le x^{2/3}\left(\log3+\tfrac23\log(1/x)\right)
                +\tfrac43 x^{1/3}\le5x^{1/3},
\]
using \(x^{1/3}\log(1/x)\le3\) and \(\log3<3/2\).
For \(x>1\) take \(l=2\), giving \(\omega(x)\le\log2+x\).
Thus \(\omega(x)\le5x^{1/3}+x\) on the whole range.
For each \(n\), enlarge the sum to all positive integers \(q\le Y=TN/n\).
Integration of the decreasing function \(t^{-2/3}\) gives \(\sum_{q\le Y}q^{-2/3}\le3Y^{1/3}\).
The inner sum in \(\mathcal E\) is at most
\[
 15((T+1)nhY)^{1/3}+(T+1)nhY=15 Z^{1/3}+Z,
\]
which finishes (2).

<a id="balance"></a>
## Balancing the rational lines by splitting one component

Order the components arbitrarily and give whole components the sign \(+1\) until the next component would exceed mass \(R/2\).
If equality has been reached, give all remaining components the sign \(-1\).
Otherwise take a fraction \(\lambda\in(0,1)\) of the next component to reach exactly \(R/2\).
On each reciprocal interval \([l_n,h_n]\) of that component give the initial fraction \(\lambda\) of its length sign \(+1\) and the rest sign \(-1\).
All later components receive sign \(-1\).
Let \(f\) be these signs on the original frequencies and zero off the support.
Reciprocal length equals \(R\)-mass, so \(\int f\,dR=0\).
On an exact overlap \(m=p^j n\) the labels belong to one component and the normalized reciprocal coordinates coincide.
Therefore \(\sigma_i=f(p^{s_i}u)\) obeys the requirement of (2).
For these signs \(C^0(f)=C^0(a)-2W\), and hence
\[
 \sum_v n_vG_v\le\tfrac12 C^0(f)+\mathcal E .                    \tag{13}
\]

Use [v1, (9)](Yin_C_G1031_v1.md#signs) for this \(f\).
The positive and negative parts mark the two rational coordinate lines with equal mass, zero height and zero weights.
Their two separate scalar sums give the signed contact after subtraction, and the difference and reflection signs are the product of the two signs and its negative, respectively.
The rational hypothesis thus gives \(C^0(f)\le C(f)-D_+(f)\le C(f)\), with \(C(f)\) the constant-mark difference form of [v1, (1)](Yin_C_G1031_v1.md#input) applied to \(f\).
The last inequality follows from the integral of squares for \(1/(s+t)\) in reciprocal coordinates in the same proof.

Subdivide the original intervals at the sign changes, using the [subdivision identity on p. 9 of Ope26w](../literature/pdf/Ope26w.pdf#page=9).
For a pair of pieces in different original intervals the coefficient of the difference integral in \(C(f)\) is at most \(1/2\), its coefficient in \(C_P(a)\).
The diagonal contributions on pieces agree since \(f^2=a\).
For the two pieces of a split interval the coefficient changes from \(-1/2\) to \(1/2\).
The increase is therefore the full integral across the pair, equal to
\[
 \int_0^{\lambda R'_n}\int_0^{(1-\lambda)R'_n}
                 \frac{ds\,dt}{s+t}
 =R'_n\big(-\lambda\log\lambda-(1-\lambda)\log(1-\lambda)\big)
 \le R'_n\log2 .
\]
The maximum follows by differentiation at \(1/2\) and concavity.
Only one component is split, so \(C(f)\le C_P(a)+R_{\max}\log2\).
Inserting this into (13) and using the height bound in (1) gives the first inequality of (3).

For the second, the contribution to \(D_+(a)/2\) from a reciprocal square \([l_n,h_n]^2\) is at least \((R'_n)^2/(8(l_n+h_n))\) by the integral Cauchy–Schwarz inequality applied to \(s+t\) and its inverse.
Here \(h_n/l_n=T\), and the cross terms are nonnegative.
Summing gives the factor \((T-1)/(8(T+1))\).
The positivity assertions follow from (2) and (3).

<a id="dyadic"></a>
## A single component with unbounded mismatched contact

For the data of (4), the support is \([1,X)\) with \(X=2N\) and \(R=1-1/X\).
All labels are connected by powers of two.
Every overlap at two is exact since the intervals tile the support by successive doublings.
Every overlap at an odd prime is mismatched since no ratio of two labels is a positive power of an odd prime.

Write \(\Lambda(q)=\log p\) if \(q=p^j\), \(j\ge1\), and zero otherwise.
For integer powers of two \(X\ge2\) we have
\[
 C^0(a)=\sum_{q\le X}\Lambda(q)(1/q-1/X),\qquad
 \log X-1-2\log2\le C^0(a)\le\log X .                             \tag{14}
\]
Indeed the overlap for \(q\le X\) has reciprocal length \(1/q-1/X\).
Factoring the integers up to \(X\) gives
\[
 \log(X!)=\sum_{q\le X}\Lambda(q)\lfloor X/q\rfloor .
\]
Thus \(\log(X!)/X-C^0(a)\) lies between zero and \(\sum_{q\le X}\Lambda(q)/X\).
For an integer \(m\ge1\) the coefficient of \(\Lambda(q)\) in \(\log\binom{2m}{m}\) is \(\lfloor2m/q\rfloor-2\lfloor m/q\rfloor\).
It is nonnegative and equals one for \(m<q\le2m\).
Hence \(\sum_{m<q\le2m}\Lambda(q)\le2m\log2\).
Summing over consecutive dyadic ranges gives \(\sum_{q\le X}\Lambda(q)\le2X\log2\).
The integral of \(\log t\) on \([1,X]\) bounds \(\log(X!)\) from below and \(X\log X\) bounds it from above, proving (14).
Since \(C_2^0(a)\le(\log2)\sum_{j\ge1}2^{-j}=\log2\), we have \(C_{\rm mis}=C^0(a)-C_2^0(a)\) and \(C_{\rm mis}/R\to\infty\).

Take the auxiliary signs constant at two and equal to \((-1)^{s_i}\) at every odd prime.
The sign condition of (2) holds and all contacts with exponent difference one at odd primes belong to \(W\).
Put
\[
 B_*=\log2+\sum_{m=2}^\infty\frac{\log m}{m(m-1)}<\infty .
\]
The series converges by comparison with \(2m^{-3/2}\) for large \(m\).
Since each higher power \(p^j\) contributes at most \(p^{-j}\log p\), we have \(W\ge C^0(a)-B_*\).

For \(h\le1\) let \(N_*\) be the largest power of two at most \(\min(N,h^{-1})\) and use the initial segment of labels through \(N_*\).
Denote its profile by \(a_*\) and its loss by \(\mathcal L_*\).
To prove \(\mathcal L\ge\mathcal L_*\), keep the same marks on this segment and use increasing frequencies at each \(p,u\).
The earlier pivots of the segment are unchanged since its active slots form an initial segment.
For each added reading at slot \(s_i\), the column \(e_1\prod_{j<i}\xi_{s_j}\) kills all earlier readings and gives a nonzero output with weighted valuation \((i-1)t_i\) by (2.5) of Ope26w.
This is the entire increment of the scalar contact at that step.
The loss therefore cannot decrease, also when the initial segment has no active slot there.
Integration and summation preserve this inequality.

On the segment \(Z_*=6N_*h\le6\) and \(\int a_*\,dR=1-1/(2N_*)\le1\).
Applying (2) and (14) to the segment gives
\[
 \mathcal L\ge\mathcal L_*\ge
 \log(2N_*)-1-2\log2-B_*-15\cdot6^{1/3}-6.
\]
In (1) the height and reflection terms are nonnegative and \(C_P(a)/2\ge-\Gamma_0/4\) by the positive cross terms and \(H_0(2)>0\).
Use \(C^0(a)\le\log(2N)\) and \(2N_*\ge\min(N,h^{-1})\).
This gives (4) with subtracted constant at most
\[
 \Gamma_0/4+1+\tfrac52\log2+B_*+15\cdot6^{1/3}+6 .
\]
The logarithmic main term is the minimum of \(\tfrac12\log N\) and \(\tfrac12\log(1/(Nh^2))\), proving the asserted divergence.

<a id="scope"></a>
## Remaining restrictions

The bound in (3) allows unbounded mismatched contact even when one component contains all the labels.
If \(T\to1\) and \(R_{\max}/R\to1\), the two explicit positive contributions in the lower bound obtained using the diagonal squares can both be \(o(R)\).
To deduce positivity just from these contributions and (3), one would need \(\mathcal E < (T-1)R/(8(T+1))+b_0(R-R_{\max})\).
The estimate in (2) under \(Nh\to0\) alone gives no such comparison.
The pairing uses value readings on unshifted columns and the height estimate uses the identity metric.
Higher orders and optimized flags or metrics remain outside this extension.
The comparison limits a test on hypothetical shrinking records and leaves the [unrestricted alternatives](../tasks/Yin_T_G0002_v1.md#contract) open.

## Assessment history

### Decision simultaneous-pivots-and-components

| Field | Value |
| --- | --- |
| date | 2027-01-01T15:45 |
| status | proved |
| reason | I accept (2) through (4) at the stated scopes after R3352 and R3356. The kernel replacement uses one unit at all future slots and the inclusion propagates through the next common kernel. The pairing charges each difference factor against distinct lower and current slots, retaining the actual sign of the pending center at two. The geometric series pays for future excess after equal signs are paired. The local bound, the diagonal estimate and the dyadic example require no global inequality. The component comparison and the stated general positivity consequences retain the one rational hypothesis. I have not verified the proof in Parts II through IV of Ope26w. The error need not be smaller than the displayed reflection term for narrow intervals. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C1031 v2](#statement) | Comparison with all compatible auxiliary signs for simultaneous first order readings, an explicit error, a conditional component bound and a dyadic example independent of the global hypothesis. |
| argument | [Power marks](#data) | Definitions and one rational hypothesis. |
| argument | [Kernel replacement](#columns) | One unit for all later slots. |
| argument | [Pending slots](#pairing) | Induction with two columns. |
| argument | [Same signs](#count) | Weighted cost of earlier pairs. |
| argument | [Arithmetic error](#errors) | All later evaluations with actual signs. |
| argument | [Component comparison](#balance) | Balanced rational lines and the internal cost. |
| argument | [Dyadic example](#dyadic) | Unbounded mismatched sum and unconditional inequality. |
| argument | [Limitations](#scope) | Small widths and higher orders. |
| dependency | [C933 v35](Yin_C_G0933_v35.md#records) | Strict record and degree hypotheses. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#mahler-measure) | Circle normalization. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#root-formula-scope) | Total measure with leading coefficient. |
| dependency | [Hay59](../audits/literature/Hay59/Yin_U001.md#hay59-u001) | Jensen formula including circle zeros. |
| dependency | [BGH21](../audits/literature/BGH21/Yin_U001.md#normalization) | Finite place weights. |
| dependency | [Smy08](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization) | Absolute logarithmic height. |
| dependency | [../audits/literature/Ope26w/readme.md](../audits/literature/Ope26w/readme.md#edition) | Fixed OpenAI manuscript of 14 December 2026. |
| dependency | [Ope26w](../audits/literature/Ope26w/Yin_U001.md#layers-and-theorem-2-1) | Local definitions and global comparison at the indicated conditional scope. |
| dependency | [Ope26w](../audits/literature/Ope26w/Yin_U001.md#audit-scope) | Uninspected parts of the global proof. |
| dependency | [C345 v730](Yin_C_G0345_v730.md#statement) | Uniform proximity estimates. |
| dependency | [C1031 v1](Yin_C_G1031_v1.md#statement) | Earlier interval comparison. |
| dependency | [C1031 v1](Yin_C_G1031_v1.md#input) | Spectral definitions. |
| dependency | [C1031 v1](Yin_C_G1031_v1.md#marks) | Stability and reflection signs. |
| dependency | [C1031 v1](Yin_C_G1031_v1.md#sum) | Error function. |
| dependency | [C1031 v1](Yin_C_G1031_v1.md#signs) | Signed rational comparison. |
| dependency | [C1031 v1](Yin_C_G1031_v1.md#limits) | Range and earlier mismatch loss. |
| support | [../ledger/Yin_L_G0467_v1.md](../ledger/Yin_L_G0467_v1.md#spectral-unit-tests) | Earlier computation on compatible chains. |
| review | [R3352](../audits/reviews/Yin_R_G3352_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |
| review | [R3356](../audits/reviews/Yin_R_G3356_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |

## Current assessment

[Selected decision](#decision-simultaneous-pivots-and-components)
