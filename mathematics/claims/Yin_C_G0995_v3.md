---
author: Yin
---

# Height and differential charge of products of conjugates at primes of the trace discriminant

<a id="origin"></a>
## Can several conjugates absorb the ramification of a small unit?

I developed this argument for Sheng Yin on 1 January 2027 UTC under the [individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) of the [common Lehmer problem](../tasks/Yin_T_G0002_v1.md#contract).
The question arose from the [test with critical values](../strategies/Yin_S_G0086.md#several-powers) and the [spectral calculation on units and roots of unity](../ledger/Yin_L_G0467_v1.md#spectral-unit-tests).
Under the first inequality of OpenAI, [Ope26w, 14 December 2026, Theorem 1.1, p. 1](../audits/literature/Ope26w/Yin_U001.md#unrestricted-weights-and-opening), [C1022 v9, (3)](Yin_C_G1022_v9.md#charge) gives
\[
                2h(x)+J_0(x)>\kappa,\qquad
                \kappa=0.8588-\log 2,\qquad x\notin\mathbb Q .
\]
Can a shrinking record supply a nonrational point for which the left side is at most \(\kappa\)?
The [global spectral premise](../audits/literature/Ope26w/Yin_U001.md#audit-scope) remains unverified here.
The obstruction below uses only local calculations and arithmetic bounds independent of that premise.

For the [products considered in S68](../strategies/Yin_S_G0068.md#surviving-factors), [C995 v1](Yin_C_G0995_v1.md#statement) bounds a relative degree times a height.
The [finite list in C995 v2](Yin_C_G0995_v2.md#limits) concerns pencils for a fixed record with additional conditions on the torsion factors.
Here the cost concerns a single point even when its degree grows without restriction.
I use the action and descent from v1.
At each prime a permutation of three positions detects a contribution from a single large local derivative among the three.
The same integer bounds the possible loss from powering at all primes.

<a id="statement"></a>
## A lower bound from the trace discriminant

Use natural logarithms and the total logarithmic Mahler measure
\[
  m\left(A\prod_j(X-z_j)\right)=\log|A|+\sum_j\log^+|z_j|,
  \qquad A\ne0,\qquad \log^+t=\log\max(1,t)\quad(t\ge0).
\]
Roots count with multiplicity.
The integral normalization is that of [Den09 v1, pp. 1–2](../audits/literature/Den09/Yin_U001.md#mahler-measure).
The [one-variable formula](../audits/literature/Den09/Yin_U001.md#root-formula-scope) follows by removing the monomial at zero and applying [Hay59, Part I, §1.2, pp. 3–4, (1.2)](../audits/literature/Hay59/Yin_U001.md#hay59-u001), including zeros on the circle.
Use the [absolute logarithmic Weil height](../audits/literature/BGH21/Yin_U001.md#normalization) \(h\), with \(m(P_z)=[\mathbb Q(z):\mathbb Q]h(z)\) for the [primitive integer minimal polynomial](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization) \(P_z\) with positive leading coefficient.

Let \(P\) be a monic [strict record](Yin_C_G0933_v35.md#records) of degree \(d\).
Thus \(\mu=m(P)>0\) is minimal among positive measures of integer polynomials of degree at most \(d\) and strictly below the minimum through degree \(d-1\).
Assume that \(\mu\le1\), that \(P\) is irreducible and reciprocal and that every positive power of each root has degree \(d\).
These conditions hold eventually on every sequence of strict records with \(\mu\to0\), where \(d\to\infty\).
Let \(\alpha\) be a root and \(L\) the splitting field over \(\mathbb Q\).
All roots are nontorsion units of height \(\mu/d\).
Inversion has no fixed point among the roots, and \(a+a^{-1}\) determines the pair as the roots of \(X^2-(a+a^{-1})X+1\).
Thus the monic minimal polynomial \(T\) of \(\alpha+\alpha^{-1}\) is integral of degree \(n=d/2\).
Use the [polynomial discriminant](../audits/literature/Smy08/Yin_U003.md#smy08-discriminant-separation) and put
\[
 S(T)=\frac1n\sum_{\substack{p\ {\rm odd\ prime}\\
                     \operatorname{ord}_p(\operatorname{disc}T)=1}}\log p .
\]

Write \(\mu_\infty\) for the roots of unity and put \(E=\mathbb Q(\mu_\infty)\).
Take \(d\) sufficiently large at measure ceiling one for the [canonical partition](Yin_C_G0345_v270.md#statement), the [actions of C995 v1](Yin_C_G0995_v1.md#actions) over \(E\) and the [denominator bounds of C971 v1](Yin_C_G0971_v1.md#statement).
The \(n\) inverse pairs form \(u\) blocks \(I\) of size \(b=n/u\ge9\).
Here \(b\ge d^{2/3}\) for all sufficiently large \(d\).
Choose a representative \(a_i\) of each inverse pair, taking a canonical half of each block in the [oriented case](Yin_C_G0345_v274.md#statement).
Let \(B\subseteq L\) be the fixed field of the kernel of the action on the set of blocks and let \(\mathcal S=(EB)^{\mathrm{sol}}\) be the compositum of the finite solvable Galois extensions of \(EB\).

Allow
\[
 x=cy,\qquad c\in\mathcal S^\times,\qquad y\in\overline{\mathbb Q}^{\,\times}\setminus\mu_\infty,\qquad
 y^r=\zeta\prod_i a_i^{e_i},\quad
 r\ge1,\quad e_i\in\mathbb Z,\quad \zeta\in\mu_\infty ,
\]
where \(r\) is an integer.
This includes a single rational power, and there is no restriction on the support, the radical degree or the height of the multiplier.
The point \(x\) is outside \(\mathcal S\) by [C995 v1, (2)](Yin_C_G0995_v1.md#classes), so it is nonrational.

Use the [local charge of C1022 v9](Yin_C_G1022_v9.md#charge).
For a nonzero algebraic number \(z\) and a finite place \(v\mid p\), let
\[
 \nu_v=-\log|\cdot|_v,\qquad \nu_v(p)=\log p,\qquad \nu_v(0)=+\infty,
 \qquad
 t_v(z)=\begin{cases}z& |z|_v\le1,\\ z^{-1}& |z|_v>1.\end{cases}
\]
Write \(w_+=\max(w,0)\), including \((-\infty)_+=0\).
For a number field \(N\) containing \(z\) put
\[
 j_v(z)=(-\nu_v(\partial t_v(z)))_+,\qquad
 J_p(z)=\sum_{v\mid p}n_v j_v(z),\qquad
 n_v=\frac{[N_v:\mathbb Q_p]}{[N:\mathbb Q]},\qquad J_0(z)=\sum_p J_p(z).
\]
Here \(\partial\) is the spectral derivative in the first-order ring specified below.
Set
\[
 \tau=\tfrac14\log3,\qquad W_d=29920\log(8d^{3/2}),\qquad
 G_d=36(\log3)dW_d^{36},\qquad
 \rho_b=\frac{(b-4)(b-5)}{(b-1)(b-2)}.
\]
Uniformly for the stated transformations,
\[
 \boxed{\quad J_0(x)+h(x)\ge
       \min\left\{\tau,\ \rho_b\left(S(T)-\frac{\log G_d}{n}\right)_+\right\} .\quad}
                                                                    \tag{A}
\]
In particular, on shrinking records with \(S(T)\ge\kappa+\eta\) for any fixed \(\eta>0\), all these points eventually satisfy \(2h(x)+J_0(x)>\kappa\) independently of the spectral premise.

The following estimates give a version using all primes.
For any two nonzero algebraic numbers with \(\nu_v(z)=\nu_v(z')\),
\[
 j_v(z/z')\le \max\{j_v(z),j_v(z')\}+|\nu_v(z)|.                    \tag{B}
\]
Let \(f\) count the distinct \(E\)-conjugates of \(x\) whose quotient by \(x\) is torsion.
There are a positive integer \(Q\), a root of unity \(\xi_0\) and integers \(m_i\) such that
\[
 x^{fQ}=c^{fQ}\xi_0\prod_i a_i^{m_i}.
\]
In the case of independent even inversions we may change representatives.
The \(m_i\) can be taken nonconstant on at least one block.
With \(g>0\) the gcd of the absolute differences \(|m_i-m_j|\) for positions in a common block, over all blocks, we have
\[
 \begin{aligned}
 h(c)&\le h(x),\qquad g\le72f h(x)dW_d^{36},\\
 J_0(x)+h(x)<\tau
 &\ \Longrightarrow\quad
 f\le2,\qquad g<G_d,\qquad
 \log g\le\log d+36\log\log(3d)+O(1).
 \end{aligned}                                                       \tag{C}
\]
The implied constant is absolute.

At each \(p\) fix one embedding of \(L\) into \(\overline{\mathbb Q}_p\) and denote its valuation by \(\nu\), with \(\nu(p)=\log p\).
Use \(j(a_i)\) for the local charge in this embedding, and define
\[
 s_{p,I}(t)=\#\{i\in I:j(a_i)>t\},\qquad
 F_b(s)=\frac{s}{b}\frac{(b-s)(b-s-1)}{(b-1)(b-2)},\qquad
 \ell_p(k)=\operatorname{ord}_p(k)\log p\quad(k\ge1).
\]
For the same \(g\) at every prime,
\[
 \boxed{\quad J_0(x)+h(x)\ge
   \sum_p\frac1u\sum_I\int_{\ell_p(g)}^\infty F_b(s_{p,I}(t))\,dt .\quad}
                                                                    \tag{D}
\]

In the oriented case there is also an exact test for cancellation.
For \(t\ge0\), partition each block \(I\) by equality of the classes
\[
     \frac{\partial a_i}{a_i}\pmod{\{z\in\mathbb C_p:\nu(z)\ge-t\}} .
\]
Denote the class sizes by \(r_{p,I,j}(t)\).
For any distinct \(i,l\) in one chosen half and every positive integer \(q\),
\[
 \boxed{\quad J_0((a_i/a_l)^q)=
 \sum_p\frac1u\sum_I\int_{\ell_p(q)}^\infty
 \left(1-\frac{\sum_j r_{p,I,j}(t)(r_{p,I,j}(t)-1)}{b(b-1)}\right)\,dt .\quad}
                                                                    \tag{E}
\]
The point on the left is nonrational and has height at most \(2q\mu/d\).

<a id="local"></a>
## Local derivatives and the cost of a quotient

Work in \(\mathbb C_p\) with the [first-order conventions of Ope26w, pp. 8 and 10](../audits/literature/Ope26w/Yin_U001.md#first-order-ring).
Write \(A=A_{\rm inf}\), let \(\theta:A\to\mathcal O_{\mathbb C_p}\) have kernel \(\xi A\), and use the algebraic lift into \(A[1/p]/(\xi^2)\).
For integral algebraic \(t\), the class of
\[
             \partial t=\theta((\widetilde t-\langle t\rangle)/\xi)
                      \pmod{\mathcal O_{\mathbb C_p}}
\]
is unchanged on replacing the multiplicative representative \(\langle t\rangle\) by any lift in \(A\).
We can therefore use sums and products of integral representatives.
Expansion in the square-zero ideal gives additivity and the product rule modulo \(\mathcal O_{\mathbb C_p}\), as in [C1022 v9, (4)](Yin_C_G1022_v9.md#chain).
In particular \(\partial\) kills \(\mathbb Z_p\) modulo integral elements.
For a local unit \(w\) put \(\lambda(w)=\partial w/w\) in the additive quotient \(\mathbb C_p/\mathcal O_{\mathbb C_p}\).
Then \(\lambda(ww')=\lambda(w)+\lambda(w')\) for units, including \(\lambda(w^{-1})=-\lambda(w)\).
For any nonzero integer \(k\) this gives
\[
         j(w^k)=\big(j(w)-\ell_p(|k|)\big)_+.                         \tag{1}
\]
Indeed multiplication by \(k\) adds \(\ell_p(|k|)\) to the valuation until the class becomes zero.
The choice of representative of a zero class gives charge zero.
The exponent zero gives the unit \(1\) of charge zero.

We use [Jha and Thangadurai, JT26b v1, Lemmas 3.1–3.3, p. 7](../audits/literature/JT26b/Yin_U001.md#jt26b-u001) and the [local comparison in Lemma 4.2, p. 9](../audits/literature/JT26b/Yin_U001.md#comparison) at their inspected scope.
For a finite extension \(M/\mathbb Q_p\) with maximal unramified subfield \(M_0\), take a uniformizer \(\pi\) with minimal polynomial \(A_\pi\) over \(M_0\).
For \(t=U(\pi)\), \(U\in\mathcal O_{M_0}[X]\), the comparison gives
\[
       (-\nu(\partial t))_+
       =\big(\nu(A_\pi'(\pi))-\nu(U'(\pi))\big)_+.                    \tag{2}
\]
The [local basis and different in C1022 v8, (7)–(8)](Yin_C_G1022_v8.md#local) apply to these finite extensions, with \(\nu=(\log p)v\) for the valuation \(v(p)=1\) used there.
They give the integral power basis over \(\mathcal O_{M_0}\) and the derivative generating the different.
The comparison proves invariance under valued isomorphisms and extension inside \(\mathbb C_p\).
By the [global normalization of JT26b, §3.2, p. 8](../audits/literature/JT26b/Yin_U001.md#global), the sum defining \(J_0\) is independent of the number field and has finite support.
In particular the integrands in (D) and (E) vanish outside the ramified primes of \(L\) and above the largest local charge in the block.

For a finite Galois extension \(N/\mathbb Q\) containing all the elements being averaged, fix an embedding at \(p\) extending the chosen embedding of \(L\) when \(L\subseteq N\).
Write \(\mathbb E_\sigma\) for uniform averaging over \(\operatorname{Gal}(N/\mathbb Q)\).
We have
\[
       J_p(z)=\mathbb E_\sigma j(\sigma z),\qquad
       \sum_{v\mid p}n_v|\nu_v(z)|=\mathbb E_\sigma|\nu(\sigma z)| .     \tag{3}
\]
In fact the [local decomposition](Yin_C_G1022_v8.md#local) gives exactly \([N_v:\mathbb Q_p]\) embeddings at \(v\), and all embeddings occur once.
In particular \(J_p\) is invariant under rational conjugacy.

To prove (B), write \(t=t_v(z)\), \(t'=t_v(z')\).
Their equal valuations put them in the same chart, and \(w=t/t'\) is \(z/z'\) or its inverse.
The relation \(t=wt'\) gives \(t'\partial w\equiv\partial t-w\partial t'\) modulo integral elements.
Thus \(\nu(t'\partial w)\ge-\max(j_v(z),j_v(z'))\).
Subtracting \(\nu(t')=|\nu_v(z)|\) and using (1) gives (B).
The [height formula](../audits/literature/BGH21/Yin_U001.md#normalization) gives
\[
          \sum_{v\nmid\infty} n_v|\nu_v(z)|\le h(z)+h(z^{-1})=2h(z),    \tag{4}
\]
since reversing the primitive minimal polynomial preserves its degree and measure for a nonzero root.
In particular if \(z'\) is a conjugate of \(z\) and \(z/z'\) is a global unit, then
\[
                     J_0(z/z')\le 2J_0(z)+2h(z).                     \tag{5}
\]
For an arbitrary algebraic multiplier \(c\ne0\) and a global unit \(y\), applying (B) to \(x=cy\) and \(c\) gives
\[
          J_0(y)+h(y)\le J_0(x)+h(x)+J_0(c)+3h(c).                    \tag{6}
\]
Here the finite absolute valuations sum to at most \(2h(c)\), and \(h(y)\le h(x)+h(c)\) follows place by place with \(c^{-1}\).
This records the possible cost of a coefficient outside the hypothesis on \(c\) in (A).

<a id="torsion"></a>
## Roots of unity in a conjugate quotient

For a primitive \(p\)-th root \(\zeta_p\) at an odd prime \(p\), use \(\pi=\zeta_p-1\) and \(A_\pi(X)=((1+X)^p-1)/X\).
For a primitive \(2^k\)-th root at two, \(k\ge2\), use \(\pi=\zeta_{2^k}-1\) and \(A_\pi(X)=(1+X)^{2^{k-1}}+1\).
Each polynomial of degree \(e\) reduces to \(X^e\) and has constant term of valuation \(\log p\) at the indicated prime.
Its integral root has positive valuation by reduction, so the constant term dominates the other nonleading terms at this root.
Consequently \(\nu(\pi)=(\log p)/e\).
The ramification index must be at least \(e\), and the degree is at most \(e\).
This gives a totally ramified field of degree \(e\) and the stated minimal polynomial.
Using \(U(X)=1+X\) in (2) gives
\[
 j(\zeta_p)=\frac{p-2}{p-1}\log p,\qquad
 j(\zeta_{2^k})=(k-1)\log 2                                         \tag{7}
\]
at the respective primes, since the derivatives are \(p\zeta_p^{p-1}/\pi\) and \(2^{k-1}\zeta_{2^k}^{2^{k-1}-1}\).
At a prime away from its order \(m\), a root of unity has zero charge by (1) applied to its \(m\)-th power.
Thus (7) also gives the global sums by (3), recovering the [ramified cyclotomic calculation in L467](../ledger/Yin_L_G0467_v1.md#spectral-unit-tests) and including order four.

Any root of unity of order greater than two has a power of odd prime order or of order four.
By (1) and (7) its charge is at least \((\log3)/2\).
If two conjugates of \(x\) have such a quotient then (5) gives \(J_0(x)+h(x)\ge\tau\).
Otherwise every conjugate with torsion quotient by \(x\) is \(x\) or \(-x\), proving the restriction on \(f\) in (C).
For comparison, \(\zeta_p^p=1\) and \(\zeta_{2^k}^{2^{k-1}}=-1\) eliminate the entire charge on these two families.
Both powers are rational and so lie outside the hypothesis of the proposed height test.

<a id="action"></a>
## Permutations fixing the multiplier

Distinct roots of \(P\) have nontorsion quotient by preservation of power degrees.
By reciprocity the only torsion products of two roots occur in inverse pairs.
Thus the [block bound of C901 v150, (2)](Yin_C_G0901_v150.md#statement) applies at compressed degree \(d\) with two roots per label and gives
\[
                   u<16\mu^2(29920\log(8d))^{36}\le16\mu^2 W_d^{36}. \tag{8}
\]
In particular \(b\ge d^{2/3}\) eventually since \(\mu\le1\).

Use [C995 v1 at \(K=E\)](Yin_C_G0995_v1.md#actions).
Write \(J\) for the group on the actual roots generated by the pure even permutations of each block, acting on the chosen representatives and their inverses in parallel, together with the double flips in each block when independent even inversions are available.
Each of these generators fixes every root in the other blocks.
In the inversion case a change of representatives on a set of positions \(U\) in one block introduces flips on the symmetric difference of \(U\) and its permuted image when lifting a pure permutation.
This set has even size, so the available double flips restore a pure permutation for the new representatives.
In the oriented case the full rational group carries a chosen half to a half, allowing a simultaneous inversion on the target block.
These are the two [actions on the roots](Yin_C_G0345_v274.md#cycles).

The group \(J\) is perfect by the alternating factors and the commutator calculation in the cited action proof.
It survives over \(E\) since the intersection of \(E\) with \(L\) is abelian over \(\mathbb Q\), and fixes \(B\) by definition.
Over \(EB\), restriction to the intersection of \(EBL\) with a finite solvable Galois extension of \(EB\) kills \(J\) since the image is solvable.
As \(EBL/EB\) is finite, its intersection with \(\mathcal S\) already occurs in a finite such extension.
Thus every member of \(J\) lifts fixing \(\mathcal S\).
Also \(\mathcal S\) is normal over \(\mathbb Q\), since \(EB\) is normal and rational conjugation permutes its finite solvable Galois extensions.

Write \([z]\) for the class of \(z\) in the additive rational vector space \(\overline{\mathbb Q}^{\,\times}/\mu_\infty\).
Indeed the quotient is divisible and torsion free.
By [C995 v1 on these classes](Yin_C_G0995_v1.md#classes) the span \(V\) of the \([a_i]\) has no nonzero vector fixed by \(J\).
In the inversion case they are independent.
In the oriented case each [half product](Yin_C_G0345_v274.md#fields) has degree at most \(2u<d\) and total measure at most \(2ub\,h(\alpha)=\mu\), hence is torsion by strictness.
The rank \(ub-u\) leaves exactly the \(u\) independent block sums as generators of the relations.
In this case use coefficients summing to zero on each block.
The radical relation gives \([y]=\sum_i(e_i/r)[a_i]\in V\), so its image under a lift of any member of \(J\) depends only on the action on the roots.
The average of \([y]\) under \(J\) lies in the fixed space and is therefore zero.
Choosing one lift fixing \(\mathcal S\) for each element of \(J\), the product of the images of \(x\) is \(c^{|J|}\) times torsion.
Heights are invariant under conjugacy and torsion multiplication and subadditive under products.
This proves \(h(c)\le h(x)\).

<a id="descent"></a>
## Clearing the exponents and bounding their differences

Form the product \(\gamma\) of the \(f\) distinct \(E\)-conjugates of \(x\) with torsion quotient by \(x\), as in [C995 v1, (7)](Yin_C_G0995_v1.md#compression).
Then \([\gamma]=f[x]\) and \(h(\gamma)=f h(x)\).
Every automorphism fixing \(EL(c)\) fixes \([x]\) by the displayed radical relation and permutes these \(f\) factors.
Hence \(\gamma\in EL(c)\).
Choose a finite Galois extension \(L_0/\mathbb Q\) in \(\mathcal S\) containing \(c\) and enough coefficients from \(E\) that \(\gamma\in L_0L\), possible by normality.
In \(L_0L\) the element \(z=\gamma/c^f\) has class
\[
                        [z]=f[y]=\sum_i q_i[a_i]\ne0,\qquad q_i\in\mathbb Q .
\]
It is a unit since it differs from \(y^f\) by torsion and \(y^r\) is a unit.
The action of \(\operatorname{Gal}(L_0L/L_0)\) on the roots contains \(J\).
These facts give the hypotheses of [C971 v1](Yin_C_G0971_v1.md#statement) for \(z\) with its fixed component zero.

For \(\sigma\in J\) acting over \(L_0\) put \(\Delta_\sigma z=z/\sigma z\).
The [descent of the two differences in C971 v1, (3)–(4)](Yin_C_G0971_v1.md#stabilizers) applies to actual representatives in this compositum.
We use its field conclusions and the [height calculation of C995 v1](Yin_C_G0995_v1.md#differences).
Every double difference has height at most \(4h(\gamma)\), since the first difference cancels \(c^f\) and each difference at most doubles the height.

With independent even inversions let \(f_{ij}\) flip positions \(i,j\).
For three distinct positions \(i,j,k\) in one block, \(\Delta_{f_{ik}}\Delta_{f_{ij}}z\) lies in \(\mathbb Q(a_i)\) and has class \(4q_i[a_i]\).
Thus \(4q_i\in\mathbb Z\) by strictness, since a fractional coefficient would give, after subtracting its floor, a positive measure less than \(\mu\) in degree at most \(d\).
The height bound gives \(|q_i|\mu/d\le h(\gamma)\).
Take \(Q=4\), \(m_i=4q_i\).
If every block has constant coefficients, reverse one representative in a block with nonzero coefficient and negate its coefficient.
This keeps the represented class and creates a nonzero difference.

In the oriented case take five distinct positions \(i,j,k,l,m\) in one block.
The element \(\Delta_{(i\,l\,m)}\Delta_{(i\,j\,k)}z\) belongs to \(\mathbb Q(a_i,a_l)\) and has class \((q_i-q_k)([a_i]-[a_l])\).
All \(b-1\) ratios \(a_i/a_l\) with \(i\) fixed in this half have the same height by the supported permutations fixing \(i\).
Their product is \(a_i^b\) times torsion.
Thus \(h(a_i/a_l)\ge b\mu/((b-1)d)\), giving \(|q_i-q_k|\mu/d\le4h(\gamma)\).
Here absolute height scales by the absolute value of a rational coefficient on a class, by raising to a common denominator.
Let \(Q\) be the least common denominator of all the differences within blocks.
By [C971 v1, (1) and its proof](Yin_C_G0971_v1.md#oriented),
\[
                 Q\mid b,\qquad uQ\le18\mu^2W_d^{36}.                 \tag{9}
\]
This uses the denominator of differences itself.
For our purpose a reference position \(i_I\) in each block suffices, since we need no equivariance of the resulting integer list.
Put \(m_i=Q(q_i-q_{i_I})\) for \(i\in I\).
The vanishing block sum gives \(\sum_i m_i[a_i]=Q[z]\), and a nonzero class requires a nonconstant block.

In either case \([x^{fQ}]=[c^{fQ}]+\sum_i m_i[a_i]\), so the remaining factor is a root of unity in \(E\).
The common divisor \(g\) is bounded by the largest absolute difference within a block.
In the inversion case we obtain from (8)
\[
                 g\le8 f h(x)d/\mu\le32 f h(x)d W_d^{18}.
\]
In the oriented case (9) gives
\[
                 g\le4Q f h(x)d/\mu\le72 f h(x)d\,\mu W_d^{36}/u .
\]
Since \(u\ge1\) and \(\mu\le1\), this proves the uniform bound in (C).
If \(J_0(x)+h(x)<\tau\), use \(f\le2\) and \(h(x)<\tau\) to get \(g<G_d\).
Taking logarithms gives (C) since \(\log(8d^{3/2})\le 2\log(3d)\).

<a id="triples"></a>
## One large term among three

Fix \(p\) and choose \(i,j\) in one block with
\(\operatorname{ord}_p(m_i-m_j)=\operatorname{ord}_p(g)\).
Such a nonzero difference exists by the gcd definition.
Choose a third position \(k\) in this block.
Use the pure cycle \(\sigma=(i\,j\,k)\) lifted fixing \(\mathcal S\).
For averaging, take a finite Galois extension \(N/\mathbb Q\) containing \(L,x,c,\xi_0\) and restrict the lift to \(N\).
Then
\[
 R=\left(\frac{x}{\sigma x}\right)^{fQ}
   =a_i^{m_i-m_k}a_j^{m_j-m_i}a_k^{m_k-m_j}.                          \tag{10}
\]
The exponents sum to zero and are all divisible by \(g\).
At least two have valuation \(\ell_p(g)\), since after division by \(g\) at least one is a unit at \(p\) and a single nonzero residue cannot sum to zero.
Mark two such positions, allowing the unmarked exponent to be zero.

Equation (10) shows that \(x/\sigma x\) is a unit at every finite place.
By (1), (B) and conjugacy invariance at \(p\),
\[
       J_p(R)\le J_p(x/\sigma x)
               \le 2J_p(x)+\sum_{v\mid p}n_v|\nu_v(x)| .              \tag{11}
\]
The passage to \(x/\sigma x\) before estimating its charge keeps the last term independent of \(fQ\).

For a uniform \(\omega\in\operatorname{Gal}(N/\mathbb Q)\) the ordered triple in \(\omega R\) lands in a uniformly distributed block \(I\) of inverse pairs.
Indeed restriction to \(L\) is onto, and the full group is transitive on blocks.
Conditionally on \(I\) the three positions are uniform among the \(b(b-1)(b-2)\) ordered distinct triples.
Postcomposing with pure even permutations of \(I\) gives bijections between the fibers, since two unused positions allow parity correction.
An image representative may be inverted, which changes the sign of \(\lambda\) and preserves its charge.

Fix \(t\ge\ell_p(g)\) and put \(s=s_{p,I}(t)\).
Count triples for which one marked position has charge greater than \(t\) and the other two positions have charge at most \(t\).
There are \(2s(b-s)(b-s-1)\) choices if \(b-s\ge2\), and zero otherwise, as also given by the formula.
The selected term of \(\lambda(\omega R)\) has charge strictly greater than \(t-\ell_p(g)\) by (1).
The other two terms have charge at most \(t-\ell_p(g)\) since their integer coefficients are divisible by \(g\).
Addition in \(\mathbb C_p/\mathcal O_{\mathbb C_p}\) cannot cancel this unique term of least valuation, even at equality in the other two bounds.
Consequently
\[
 \Pr\big(j(\omega R)>t-\ell_p(g)\big)
      \ge \frac2u\sum_I F_b(s_{p,I}(t)).
\]
Integrating from \(\ell_p(g)\) to infinity gives \(J_p(R)\) on the left by (3), since the integral of each indicator is the nonnegative charge.
Sum (11) over primes using the cycle chosen separately at each prime.
Division by two and (4) give (D).

<a id="simple"></a>
## A prime dividing the polynomial discriminant exactly once

Fix an odd prime \(p\) with \(\operatorname{ord}_p(\operatorname{disc}T)=1\).
Multiplication by \(T'\) on \(\mathbb Z_p[X]/(T)\) has determinant \(\prod_{T(w)=0}T'(w)=\pm\operatorname{disc}T\), by evaluation at the distinct roots in a splitting field.
The nullity modulo \(p\) is one, since a rank deficiency of at least two would give two rows divisible by \(p\) after invertible row operations.
This nullity equals \(\deg\gcd(\bar T,\bar T')\), since a kernel element is a multiple of \(\bar T/\gcd(\bar T,\bar T')\) modulo \(\bar T\).
Hence there is one double root and all other roots are simple over the algebraic closure of the residue field.
Indeed each multiplicity \(m\) contributes at least \(m-1\) to the gcd degree, and some root must be repeated.

In the local splitting field exactly two roots \(w_1,w_2\) of \(T\) reduce to the double root.
The pair is invariant under the local Galois group by uniqueness of the collision.
Their sum \(A_0\) and product are in \(\mathbb Z_p\).
All other differences are units, so \(r=w_1-w_2\) satisfies \(r^2=pU_0\) with \(U_0\in\mathbb Z_p^\times\).
It is a uniformizer of a totally ramified quadratic extension by its valuation.
Apply (2) to \(w_i=(A_0\pm r)/2\) with \(A_\pi(X)=X^2-pU_0\) and \(\pi=r\).
Here \(U'(\pi)=\pm1/2\) is a unit and \(\nu(2r)=(\log p)/2\), giving
\[
                       j(w_1)=j(w_2)=\tfrac12\log p .               \tag{12}
\]
Every other root \(w\) has charge zero since \(T'(w)\) is a unit and \(T'(w)\partial w\equiv0\) modulo integral elements.

For a representative above \(w\), the [trace derivative in C1022 v9](Yin_C_G1022_v9.md#lift) gives
\[
              \partial w\equiv(1-a_i^{-2})\partial a_i
                           \pmod{\mathcal O_{\mathbb C_p}}.
\]
Thus both positions above the double residue have charge at least \((\log p)/2\).
A simple residue can give positive charge upstairs only if \(a_i^2\equiv1\) in the residue field, hence \(w\equiv2\) or \(-2\).
There are at most two such simple positions.
This includes the possibility that the double residue itself is a branch value.
There are therefore at most four positions of positive charge in all blocks together.

For \(0\le s\le4\) we have \(F_b(s)\ge \rho_b s/b\).
When \(p\nmid g\), the contribution of this prime to (D) is at least
\[
              \frac{\rho_b}{ub}\int_0^{(\log p)/2}2\,dt
                    =\rho_b\frac{\log p}{n}.
\]
The terms of \(S(T)\) at primes dividing \(g\) sum to at most \((\log g)/n\), since the product of those distinct primes divides \(g\).
Thus (D) gives \(J_0(x)+h(x)\ge\rho_b(S(T)-(\log g)/n)_+\).
Use (C) when \(J_0(x)+h(x)<\tau\) to obtain (A), with the other case immediate.
We have \(\rho_b\to1\), \((\log G_d)/n\to0\) and \(\kappa<\tau\).
For the last inequality, \(\log t>2(t-1)/(t+1)\) for \(t>1\) by differentiation, so \(\kappa<0.8588-2/3<1/4<\tau\).
This gives the stated exclusion at any fixed positive margin.

<a id="pairs"></a>
## Exact cancellation for a ratio in an oriented half

For two units \(a,a'\), the condition \(j(a/a')\le t\), \(t\ge0\), means exactly that \(\lambda(a)\) and \(\lambda(a')\) have the same image modulo \(\{z:\nu(z)\ge-t\}\).
The subgroup contains the integral elements, so these images are independent of all choices of integral representatives.
By (1), \(j((a/a')^q)\) is the integral from \(\ell_p(q)\) to infinity of the indicator that the images differ.

In the oriented case the image of the specified ordered pair of distinct positions lies in one half of a uniform block.
Conditional on that block and on either occurring half, the pair of positions is uniform by the pure even permutations.
If the half is the inverse of the one used to define \(r_{p,I,j}(t)\), both images change sign together.
Equality is preserved.
The number of ordered distinct pairs with equal images in \(I\) is \(\sum_j r_{p,I,j}(t)(r_{p,I,j}(t)-1)\).
Averaging the indicator by (3), integrating and summing proves (E).
The ratio is a unit with nontorsion class since the roots are distinct and all their positive powers retain degree \(d\).
No positive power of this ratio is a rational unit, and the height bound follows from subadditivity and inversion.

<a id="scope"></a>
## What a contradiction to the height test would require

For example, if \(|\operatorname{disc}T|\) is squarefree, its logarithm divided by \(n\) differs from \(S(T)\) by at most \((\log2)/n\).
The absolute field discriminant of \(\mathbb Q(\alpha+\alpha^{-1})\) divides \(|\operatorname{disc}T|\) by changing from an integral basis to the power basis in the trace determinant.
The [Minkowski bound in C345 v970](Yin_C_G0345_v970.md#selection) for this degree \(n\) field gives \(S(T)\ge 2+\log(\pi/4)-o(1)\).
In this range (A) rules out a contradiction to the indicated inequality even with varying radicals and multipliers in the stated class.

At a prime where almost all positions in a block have large charge, the counting factor in (D) can be small.
In the oriented case (E) measures the additional agreement required for a quotient to have small charge there.
For a fixed \(C>0\), a choice \(1\le q\le Cd\) with the right side of (E) at most \(\kappa-\eta\) for fixed \(\eta>0\) would give \(2h((a_i/a_l)^q)+J_0((a_i/a_l)^q)\le\kappa\) once \(4C\mu\le\eta\).
The same integer must work at all primes.
No such choice or bound on \(S(T)\) in the needed direction has been established on arbitrary shrinking records.
The obstruction concerns only the attempt to violate [C1022 v9, (3)](Yin_C_G1022_v9.md#charge) with the stated transformations.
It leaves the unrestricted positive gap and the existence of shrinking records unresolved.

## Assessment history

### Decision simple-primes-and-finite-derivatives

| Field | Value |
| --- | --- |
| date | 2027-01-01T08:25 |
| status | proved |
| reason | I accept (A) through (E) and the stated implications after R3228 and R3229. The quotient precedes exponentiation in the local estimate so that the valuation error does not grow with the exponent. The three-cycle may vary with the prime, but the common divisor of coefficient differences stays fixed. The actual field of the multiplier is essential. The resulting obstruction is unconditional at the stated discriminant threshold. A contradiction via the spectral test would still require the global premise, and the threshold and dense agreement cannot be presumed on arbitrary records. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C995 v3](#statement) | Finite differential costs of radicals of products of conjugates with multipliers in the specified solvable extension, including a lower bound from simple primes of the trace discriminant. |
| argument | [Local charge](#local) | Quotient and power rules for integral units and nonunit multipliers. |
| argument | [Torsion quotient](#torsion) | Cost of a quotient of order greater than two and the bound on the number of such conjugates at small cost. |
| argument | [Block action](#action) | Choice of representatives and supported permutations fixing the permitted multipliers. |
| argument | [Denominator and height](#descent) | Compression, the common divisor of the differences and quantitative loss. |
| argument | [Three positions](#triples) | Lower bound by counting a unique largest charge and integrating at each prime. |
| argument | [Simple primes](#simple) | Discriminant of the trace and the possible extra positions over the branch values. |
| argument | [Oriented pairs](#pairs) | Exact local agreement formula for quotients. |
| argument | [Applicability](#scope) | Threshold on the simple part of the discriminant and the unresolved alternative. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#mahler-measure) | Integral normalization. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#root-formula-scope) | Total measure with multiplicity. |
| dependency | [Hay59](../audits/literature/Hay59/Yin_U001.md#hay59-u001) | Logarithmic integral at a boundary root. |
| dependency | [BGH21](../audits/literature/BGH21/Yin_U001.md#normalization) | Absolute logarithmic height. |
| dependency | [Smy08](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization) | Relation to the primitive minimal polynomial. |
| dependency | [C933 v35](Yin_C_G0933_v35.md#records) | Eventual properties of shrinking strict records. |
| dependency | [../audits/literature/Smy08/Yin_U003.md](../audits/literature/Smy08/Yin_U003.md#smy08-discriminant-separation) | Discriminant convention. |
| dependency | [C345 v270](Yin_C_G0345_v270.md#statement) | Canonical partition and size of the blocks. |
| dependency | [C345 v274](Yin_C_G0345_v274.md#statement) | Action on the inverse pairs. |
| dependency | [C345 v274](Yin_C_G0345_v274.md#cycles) | The supported cycles. |
| dependency | [C345 v274](Yin_C_G0345_v274.md#fields) | Base fields in the action. |
| dependency | [C995 v1](Yin_C_G0995_v1.md#statement) | Exclusion of nontorsion products from the solvable base. |
| dependency | [C995 v1](Yin_C_G0995_v1.md#actions) | Permutations and orientations. |
| dependency | [C995 v1](Yin_C_G0995_v1.md#classes) | Conjugacy classes modulo torsion. |
| dependency | [C995 v1](Yin_C_G0995_v1.md#compression) | Descent of powers over the cyclotomic base. |
| dependency | [C995 v1](Yin_C_G0995_v1.md#differences) | Height cost from two differences. |
| dependency | [C971 v1](Yin_C_G0971_v1.md#statement) | Group action and denominators. |
| dependency | [C971 v1](Yin_C_G0971_v1.md#stabilizers) | Stabilizers in the required action. |
| dependency | [C971 v1](Yin_C_G0971_v1.md#oriented) | Bound in the oriented case. |
| dependency | [C901 v150](Yin_C_G0901_v150.md#statement) | Block bound at compressed degree equal to the record degree with two roots per label. |
| dependency | [Ope26w](../audits/literature/Ope26w/Yin_U001.md#first-order-ring) | Integral representatives and algebraic lifts. |
| dependency | [C1022 v9](Yin_C_G1022_v9.md#charge) | Local charge and the conditional test. |
| dependency | [C1022 v9](Yin_C_G1022_v9.md#chain) | Derivative congruence in an integral coordinate. |
| dependency | [C1022 v9](Yin_C_G1022_v9.md#lift) | Inverse trace at finite places. |
| dependency | [JT26b](../audits/literature/JT26b/Yin_U001.md#jt26b-u001) | Local annihilator and normalization. |
| dependency | [JT26b](../audits/literature/JT26b/Yin_U001.md#comparison) | Identification with the spectral derivative. |
| dependency | [JT26b](../audits/literature/JT26b/Yin_U001.md#global) | Passage to a common extension. |
| dependency | [C1022 v8](Yin_C_G1022_v8.md#local) | Completed integer rings and the local different. |
| dependency | [C345 v970](Yin_C_G0345_v970.md#selection) | Discriminant estimate for the squarefree control. |
| support | [C995 v2](Yin_C_G0995_v2.md#limits) | Boundary of the earlier argument. |
| support | [Ope26w](../audits/literature/Ope26w/Yin_U001.md#unrestricted-weights-and-opening) | Identification of the spectral premise. |
| support | [Ope26w](../audits/literature/Ope26w/Yin_U001.md#audit-scope) | Unverified global input. |
| review | [R3228](../audits/reviews/Yin_R_G3228_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |
| review | [R3229](../audits/reviews/Yin_R_G3229_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |

## Current assessment

[Selected decision](#decision-simple-primes-and-finite-derivatives)
