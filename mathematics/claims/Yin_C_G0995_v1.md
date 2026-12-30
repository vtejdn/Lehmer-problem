---
author: Yin
---

# The relative cost of a surviving product of conjugate roots

<a id="origin"></a>
## The question after common division

I developed this argument for Sheng Yin on 30 December 2026 UTC under the [individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) of the [common Lehmer contract](../tasks/Yin_T_G0002_v1.md#contract).
For the [pencil construction](../strategies/Yin_S_G0068.md#mechanism), can a product of several conjugates survive cancellation in a polynomial of small measure over a bounded extension of the field of roots of unity?
The strategy agent proposed combining the [absolute estimate for mixed monomials](Yin_C_G0901_v103.md#statement) with the [stabilizer argument for solvable extensions](Yin_C_G0345_v979.md#small) and an affine configuration over the relative base.
I prove the relative estimate and use the [descent of two differences](Yin_C_G0971_v1.md#stabilizers) to reduce the exact minimum to radicals of products of two roots.

<a id="statement"></a>
## The obstruction and its exceptions

Fix an integer \(D\ge1\).
Work in \(\overline{\mathbb Q}\subset\mathbb C\), with natural logarithms and the [absolute logarithmic Weil height](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization) \(h\) including finite places.
Write
\[
 E=\mathbb Q(\mu_\infty),\qquad E\subseteq K,\qquad [K:E]\le D,
 \qquad \lambda_K(x)=[K(x):K]h(x),\qquad \ell_t=\log(3t).
\]
Here \(\mu_\infty\) denotes the roots of unity.
For a field \(U\) let \(U^{\mathrm{sol}}\) be the compositum of its finite solvable Galois extensions.
Every finite set of elements of this compositum lies in one such extension, by simultaneous restriction to finitely many factors.

Take a monic [strict record](Yin_C_G0933_v35.md#records) \(P\in\mathbb Z[X]\) of degree \(d\).
Its total logarithmic Mahler measure \(\mu=m(P)>0\) is the least positive measure among all nonzero integer polynomials through degree \(d\), strictly below the minimum through degree \(d-1\).
For a polynomial with leading coefficient \(a_d\) and roots \(\alpha_j\) counted with multiplicities this measure is \(\log|a_d|+\sum_j\log^+|\alpha_j|\), with \(\log^+0=0\).
Assume \(\mu\le1\), that \(P\) is irreducible and reciprocal, and that every positive power of each root retains degree \(d\).
These hypotheses hold eventually on every sequence of strict records with \(\mu\to0\), on which \(d\to\infty\), by the same record reduction.
The roots \(R\) are nontorsion units of height \(\mu/d\).

Let \(L\) be the rational splitting field and \(B\subseteq L\) the fixed field of the kernel of the action on the [canonical blocks of inverse pairs](Yin_C_G0345_v270.md#statement).
Put
\[
          \mathcal A=(KL)^{\mathrm{sol}},\qquad
          \mathcal S=(KB)^{\mathrm{sol}}.
\]
Write \([x]\) for the class of \(x\ne0\) in the additive rational vector space \(\overline{\mathbb Q}^{\,\times}/\mu_\infty\).
The quotient is divisible and torsion free, which gives the rational scalar multiplication.
Let \(V\) be the span of the \([a]\) for \(a\in R\), and set
\[
 \mathcal D=\{x\ne0:[x]\in V\},\qquad
 \mathcal L=\{x\ne0:[x]\in\mathbb Q\cdot[a]\text{ for some }a\in R\}.
\]
Thus \(\mathcal D\) consists of torsion twists of radicals of monomials with arbitrary integer exponents in \(R\).
We call each \(\mathbb Q\cdot[a]\) an individual line and call a member of \(\mathcal D\setminus\mathcal L\) a mixed monomial.
The set \(\mathcal L\) allows a single rational power up to torsion, including exponent zero.
Membership concerns the class of the value, allowing all relations among the roots.

For \(d\) sufficiently large in terms of \(D\), simultaneously for all such \(K\) and all nonzero \(x\), one has
\[
 \boxed{\quad x\in\mathcal A\setminus(\mathcal S\cup\mathcal L)
   \quad\Longrightarrow\quad
   \lambda_K(x)\mu\gg_D\frac{d}{\ell_d^{69984}} .\quad}                \tag{1}
\]
Moreover
\[
             \mathcal D\subseteq\mathcal A,\qquad
             \mathcal D\cap\mathcal S=\mu_\infty .                    \tag{2}
\]
In particular, for \(y\in\mathcal D\setminus\mu_\infty\) and \(c\in\mathcal S^\times\), (1) applies to \(x=cy\) unless \(c\) is torsion and \(y\in\mathcal L\).
For \(x\in\mathcal S^\times\setminus\mu_\infty\) one has
\[
 \lambda_K(x)\gg_D(\log(3[KB:K]))^{-4}.
                                                                         \tag{3}
\]
If this cost is sufficiently small in terms of \(D\), then \([KB(x^f):KB]\le2\), where \(f\) counts the \(K\)-conjugates of \(x\) with torsion quotient by \(x\).

<a id="scale"></a>
### The least cost off the individual lines

Write \(d=2ub\) with \(u\) blocks of size \(b\) and use the [two actions on the roots](Yin_C_G0345_v274.md#statement).
In the case of independent even inversions set \(s=1\) and \(Q=2\).
In the oriented case fix two different roots \(a_i,a_j\) in the same canonical half and put
\[
 s=\max\{t\in\mathbb Z_{>0}:\quad
       ([a_i]-[a_j])/t=[z]\text{ for some }z\in\mathbb Q(a_i,a_j)^\times\},
 \qquad Q=s .
\]
This maximum is independent of the chosen pair.
One has \(s\mid b\) and \(us\ll\mu^2\ell_d^{36}\).
Define
\[
 e_a=[K(a):K],\qquad e=\min_{a\in R}e_a,\qquad
 M=\frac{(b-1)e\mu}{d s}.
\]
Then
\[
 \boxed{\quad
   \frac{M}{4}\ \le\ \min_{y\in\mathcal D\setminus\mathcal L}
       \lambda_K(y)\ \le\ 2M,\qquad
 M\gg_D\frac{d(\log\log(5d))^3}{\mu^2\ell_d^{39}} .\quad}              \tag{4}
\]
The exact minimum is
\[
 \min_{y\in\mathcal D\setminus\mathcal L}\lambda_K(y)
   =\min_{\substack{\alpha,\beta\in R\\
                     \beta\notin\{\alpha,\alpha^{-1}\}}}
              \lambda_K\big((\alpha\beta)^{1/Q}\big).                  \tag{5}
\]
Use any \(Q\)-th root since the quotient of two choices is a root of unity in \(K\).
The minimum remains unchanged on allowing an arbitrary multiplier \(c\in\mathcal S^\times\) on the left.
In fact \(\lambda_K(cy)>2M\) whenever \(c\in\mathcal S^\times\setminus\mu_\infty\) and \(y\in\mathcal D\setminus\mathcal L\).

On the line of \(a\) let \(t_a\) be the largest positive integer \(t\) for which \(a\) has a \(t\)-th root in \(K(a)\).
It divides two in the inversion case and \(s\) in the oriented case.
For
\[
 x^q=\eta a^p,\qquad \eta\in\mu_\infty,\qquad
 p,q\in\mathbb Z_{>0},\qquad \gcd(p,q)=1,\qquad g=\gcd(q,t_a),
\]
one has
\[
      f=[K(x):K(a)]=q/g,\qquad
      \lambda_K(x)=\frac{e_a\mu}{d}\frac{p}{g}.                         \tag{6}
\]
Negative powers are included by choosing the inverse root.
In particular the positive costs on this line are exactly the positive integer multiples of \(e_a\mu/(d t_a)\).
For a nontorsion multiplier in \(\mathcal S\) the [additional bound (13)](#multiplier) covers even an individual line.

<a id="polynomial"></a>
### A polynomial after common division

Take a polynomial over \(K\) with algebraic integer coefficients and first nonzero coefficient one in increasing degree.
Its mean measure over all embeddings of any number field of definition is the sum of the heights of its roots with multiplicities, taking \(h(0)=0\).
Each surviving nonzero root \(x\) therefore costs at least \(\lambda_K(x)\) in the average and hence in the maximum over embeddings.
Along shrinking records, a bounded average forces every surviving nontorsion root in \(\mathcal D\) onto an individual line, and every such root in \(\mathcal A\) onto an individual line or into \(\mathcal S\).
The [embedding formula (15)](#cost) gives the contribution of the individual lines at every embedding.

<a id="actions"></a>
## Which permutations still act on the actual roots?

Distinct roots cannot have torsion quotient, since otherwise two embeddings would agree on a positive power.
Consequently torsion products occur only between inverse partners.
The record has trivial torsion compression, so [C345 v270](Yin_C_G0345_v270.md#statement) at ceiling one gives the canonical partition and the independent natural alternating groups
\[
               \Delta=\prod_{I} A_I
\]
on the blocks \(I\) of inverse pairs.
By [C901 v150, (2)](Yin_C_G0901_v150.md#statement),
\[
             u<16\mu^2(29920\log(8d))^{36}.
\]
Thus \(b=d/(2u)\ge d^{2/3}\) eventually, \(b^2/d\to\infty\), and we may assume \(b\ge9\) and \(b>D\).

Choose one representative per pair, taking one canonical half per block in the oriented case.
In \(G=\operatorname{Gal}(L/\mathbb Q)\) let \(J\) be generated by the pure even permutations of the representatives on each block and, when available, the even flips on each block.
A pure permutation transports the inverses in parallel, and a flip interchanges the two roots in a pair.
These actions are supported on the indicated blocks by [C345 v274](Yin_C_G0345_v274.md#cycles) and the [pure lift calculation](Yin_C_G0904_v281.md#action).
In the inversion case a lift of a three-cycle becomes supported on its three pairs on taking the fourth power.
The remaining inversions on them have even parity and can be removed by the available flips.
In the oriented case each element of \(G\) takes a half to a half.

The group \(J\) is perfect.
The pure alternating factors are nonabelian simple, and in the inversion case the commutator of \((i\,j\,k)\) with the double flip at \(i,l\) is the double flip at \(i,j\) for four distinct positions of one block.
This is the [commutator calculation of C904 v298](Yin_C_G0904_v298.md#actions).
On the subgroup fixing each block setwise, record the permutation parity and either the product of inversion signs or the common orientation sign on each block.
These homomorphisms have joint kernel \(J\), by the generators above.
Conjugating by \(G\) transports the same kernels between blocks, so \(J\) is normal in \(G\).
In particular \(\operatorname{Gal}(L/B)/J\) is abelian, as in the [calculation on actual roots in C970 v3](Yin_C_G0970_v3.md#actions).

The restriction of \(\operatorname{Gal}(EL/E)\) to \(L\) contains \(J\), since \(E/\mathbb Q\) is abelian and the image is \(\operatorname{Gal}(L/(L\cap E))\).
Here and below the restriction formula over an algebraic base \(U\) follows since the image on \(L\) of \(\operatorname{Gal}(UL/U)\) has fixed field \(U\cap L\) in \(L\).
At a further adjunction \(U'/U\) of degree at most \(D\), the index of the new image in the old one is
\[
           \frac{[UL:U]}{[U'L:U']}=\frac{[U':U]}{[U'L:UL]}\le D .
\]
In the action on its cosets each pure alternating factor acts trivially, by simplicity and \(b!/2>D!\).
The commutator formula kills every double flip in this action as well.
Thus \(J\) remains in the new image, including for a nonnormal adjunction.

In particular \(G_K=\operatorname{Gal}(KL/K)\), identified by restriction with its image in \(G\), contains \(J\).
The same holds over the compositum \(\widehat K\) of all rational conjugates of \(K\).
Indeed each conjugate has degree at most \(D\) over \(E\), so the argument iterates over every finite subcollection.
The intersection of \(L\) with the full compositum is already attained by a finite subcollection, by taking a basis of the intersection.
Adjoining \(B\) retains \(J\) since it fixes \(B\).
Pass now to
\[
                      C=(\widehat K B)^{\mathrm{sol}}.
\]
For each finite solvable Galois extension \(M_1/\widehat K B\), restriction from \(\operatorname{Gal}(\widehat K BL/\widehat K B)\) to \(M_1\cap(\widehat K BL)\) has solvable image.
Its kernel is the image of \(\operatorname{Gal}(M_1L/M_1)\) by Galois restriction.
The restriction kills \(J\) by perfection.
The same finite intersection argument proves \(J\le\operatorname{Gal}(CL/C)\).
The auxiliary field \(C\) is normal over \(\mathbb Q\) since \(\widehat K B\) is normal and conjugation preserves the defining solvable extensions.
It contains \(\mathcal S\) by base change.
In particular for every finite normal \(L_0/\mathbb Q\) in \(C\), the action of \(\operatorname{Gal}(L_0L/L_0)\) on \(R\) contains \(J\).

Already over \(KB\), the quotient \(\operatorname{Gal}(KL/KB)/J\) is abelian.
Consequently
\[
          KL\cap\mathcal S=(KL)^J=K L^J .
\]
Indeed \(J\) survives over \(\mathcal S\), and its fixed field in \(KL\) is abelian over \(KB\).
The last equality follows by restriction to \(L\).
For the field \(T\) of the permutation action on individual inverse pairs, \(KL/KT\) has elementary abelian group of exponent dividing two.
Thus \((KT)^{\mathrm{sol}}=\mathcal A\), since a finite solvable Galois step leaves the solvable closure unchanged.
For this last fact take the compositum of all conjugates of a further finite solvable Galois extension, which is still solvable over the intermediate field and Galois over the original base.
The opposite inclusion follows by base change.

<a id="classes"></a>
## The fixed space of the supported groups

By [C901 v84](Yin_C_G0901_v84.md#modules) the chosen classes \([a_i]\) form a basis of \(V\) in the inversion case and have rank \(ub-u\) in the oriented case.
In the latter case the [products over the chosen halves are torsion by strictness](Yin_C_G0345_v274.md#fields).
Their zero sums give \(u\) independent relations on disjoint supports, hence all the relations.
We represent a vector by coefficients of sum zero on each block in this case.
The space \(V^J\) vanishes.
Double flips force each fixed coefficient to vanish in the first case.
In the second, transitivity forces a constant coefficient on each block and the zero sum forces that constant to vanish.

A member of \(\mathcal D\) has a positive power in \(KL\), and adjoining a root of that power gives a cyclic extension because \(K\) contains the roots of unity.
If the member belongs to \(C\), the lifts of \(J\) fixing \(C\) fix its class, so the member is torsion.
This proves (2), even with \(C\) in place of \(\mathcal S\) in the intersection.
For \(c,y\) as in the statement, \(cy\in\mathcal S\) would give \(y\in\mathcal S\).
If \(cy\in\mathcal L\), then \(c\in\mathcal D\cap\mathcal S\), so \(c\) is torsion and \(y\in\mathcal L\).

<a id="compression"></a>
## Relative degree and height after removing torsion quotients

For nontorsion \(x\) partition its \(K\)-conjugates by torsion quotient.
All classes have the same size \(f\) by transitivity.
Take the product \(\gamma\) of the class of \(x\).
As in [C345 v727](Yin_C_G0345_v727.md#relative-compression), the argument uses only the finite conjugate set, so it works over our algebraic base.
Each product is the \(f\)-th power of any member times a root of unity.
A torsion quotient between products would imply one between the original representatives.
The products are therefore exactly the distinct \(K\)-conjugates of \(\gamma\), with no torsion quotient between different ones.
It follows that
\[
 n=[K(\gamma):K]=[K(x):K]/f,\quad [\gamma]=f[x],\quad
 h(\gamma)=f h(x),\quad n h(\gamma)=\lambda_K(x)=:\lambda .             \tag{7}
\]
The height calculation holds at all places since roots of unity have absolute value one.
In fact \(K(\gamma)=K(x^f)\) since all roots of unity belong to \(K\).
The extension \(K(x)/K(\gamma)\) has degree \(f\), and its conjugates of \(x\) are exactly the \(f\) roots of \(Z^f-x^f\).
Thus \(\gamma=(-1)^{f-1}x^f\).

Identify opposite classes of the compressed conjugates, calling the resulting set of labels \(\Omega\).
There are at most two actual compressed conjugates per label.
Different labels give multiplicatively independent numbers, since equality of nonzero powers up to torsion would force equal absolute exponents by their common positive height.
This is the [two-label calculation](Yin_C_G0345_v264.md#labels).
The kernel from the action on the original conjugates to the action on \(\Omega\) is solvable.
Over the products, the kernel embeds by the multipliers of the original roots into a product of groups of \(f\)-th roots of unity fixed by \(K\).
From the products to the labels the kernel embeds in a product of groups of order at most two.

<a id="heights"></a>
## The field in the height estimates

Use [Del09, Theorem 1.6](../audits/literature/Del09/Yin_U001.md#del09-u001), published edition, pp. 981–984, at fixed ranks \(r=2,4\).
The local source inspection covers the statement and constants without a proof or appendix audit.
A tuple of multiplicatively independent nonzero \(z_1,\ldots,z_r\) lies on no torsion translate of a proper subtorus, since a power of its defining monomial relation would give a nontrivial multiplicative relation.
With \(F=\mathbb Q^{\mathrm{ab}}\) and \(m_0=[K(z_1,\ldots,z_r):K]\), we have
\[
 [F(z_1,\ldots,z_r):F]\le [E(z_1,\ldots,z_r):E]
      \le [K:E]m_0\le Dm_0 .
\]
The first inequality uses \(E\subseteq F\) and base change.
The strict contrapositive of the theorem and monotonicity of the denominator give
\[
 \prod_{i=1}^r h(z_i)\gg_D
 \frac{1}{m_0\ell_{m_0}^{\kappa_r}},\qquad
 \kappa_r=3r\big(2(r+1)^2(r+1)!\big)^r,\qquad \kappa_2=69984 .         \tag{8}
\]
Here \(\kappa_r\) denotes the source's \(\kappa_2(r)\).
The degree \(m_0\) counts the joint images of the actual tuple under automorphisms fixing \(K\).
The separate factor \(d\) in \(h(a)=\mu/d\) always uses the absolute degree of a record root.

For one nontorsion element \(z\) put \(j=[K(z):K]\).
The [rational-base estimate of AD07](../audits/literature/AD07/Yin_U001.md#rational-base) gives
\[
 jh(z)\gg_D \frac{(\log\log(5j))^3}{(\log(2j))^4}.                     \tag{9}
\]
Indeed \(E/\mathbb Q\) is abelian and \(j\le[E(z):E]\le Dj\).
We use the recorded deduction from Theorem 1.3 of the ESI preprint, pp. 3–4 and 19–23, via a fixed quadratic base.
The source inspection checks the discriminant exception and the degree factor in the final bound without a full review of the determinant proof.

<a id="affine"></a>
## Four independent conjugates from an abelian normal subgroup

Let \(H\) be the Galois group over \(K\) of any finite Galois extension containing all \(K\)-conjugates of \(x\), and \(\rho\) its action on \(\Omega\).
We prove that a nontrivial solvable normal subgroup of \(\rho(H)\) forces
\[
                   \lambda^4\gg_D n/\ell_n^{\kappa_4}.                 \tag{10}
\]
Take the last nontrivial term \(A\) of the derived series of this solvable normal subgroup.
It is abelian and normal in \(\rho(H)\).
Take an orbit \(Y\) of \(A\) of size \(m\ge2\).
Normality makes its translates disjoint or equal, and the image of \(A\) on \(Y\) is regular since an element fixing one point fixes them all by commutativity.
Thus \(Y\) can be identified with the additive group of this image after choosing an origin.
An element of \(\rho(H)\) maps \(Y\) to another such orbit and transports translations by conjugation.
Consequently it preserves the operation \(a-b+c\) between the two orbits, independently of the origins.
This uses the [regular action in C345 v267](Yin_C_G0345_v267.md#affine).

For two distinct labels in \(Y\), after choosing the first actual image there are at most \(2m\) choices for the second.
By (7) and (8) the joint degree bound \(2nm\le2n^2\) gives
\[
                  \lambda^2\gg_D n/(m\ell_n^{\kappa_2}).               \tag{11}
\]
Let \(r\) be the rational rank of representatives of \(Y\) modulo torsion.
Then \(m\le3^{r^2}\) by the [lattice calculation in C345 v264](Yin_C_G0345_v264.md#block).
Indeed the preimage of \(A\) acts through a finite group on the lattice generated modulo torsion by the actual compressed conjugates over \(Y\).
The image on this lattice is transitive on the labels in \(Y\) and injects under reduction modulo three in a lattice basis.
For \(r\le12\), (11) gives (10) since \(\kappa_4>2\kappa_2\).

For \(r>12\) use the [signed projection in C345 v966, (8)](Yin_C_G0345_v966.md#arrays).
Choose one class \(v_i\) per label and extend scalars to the reals.
Let \(P_0\) be the orthogonal projection onto the orthogonal complement of the kernel of the map \(e_i\mapsto v_i\) from \(\mathbb R^m\).
The lifted action permutes these classes up to sign, so its signed permutation matrices commute with \(P_0\).
The diagonal of \(P_0\) is constant by transitivity and equals \(r/m\) by trace.
Thus \(u_i=\sqrt{m/r}\,P_0e_i\) are unit vectors with the same linear relations as the \(v_i\), and
\[
      \frac1m\sum_i u_i u_i^{\mathsf T}=\frac1r P_0,\qquad
      \frac1{m^2}\sum_{i,j}\langle u_i,u_j\rangle^2=\frac1r .
\]
Sample \(a,b',c\) independently and uniformly in \(Y\) and append \(a-b'+c\).
Each pair of positions is independent and uniform, since fixing one of the first three leaves a free uniform summand with coefficient \(1\) or \(-1\) in the fourth.
This includes exponent two and allows coincidences in the sampling.
The expected sum of the squares of all off-diagonal entries of the Gram matrix is \(12/r<1\).
Some realization has off-diagonal part of operator norm less than one by its Frobenius norm.
The Gram matrix is then positive definite, giving four distinct independent labels.

The first three label images determine their common orbit and the fourth label image by the transported operation.
The joint degree of the four actual representatives over \(K\) is at most \(16n^3\), allowing two choices at each label.
Now (8) gives \((\lambda/n)^4\gg_D1/(n^3\ell_n^{\kappa_4})\), proving (10).
In particular \(\rho(H)\) has no nontrivial solvable normal subgroup whenever \(\lambda\) is sufficiently small in terms of \(D\), since \(n/\ell_n^{\kappa_4}\) has a positive infimum on the positive integers.

<a id="kernels"></a>
## The two permutation actions over the same base

For \(x\in\mathcal A^\times\setminus\mu_\infty\), take \(N\) to be the compositum of \(KL\) and the splitting field over \(K\) of the minimal polynomial of \(x\).
Set \(H=\operatorname{Gal}(N/K)\), keep \(\rho\) as above and let \(\pi\) be the action of \(H\) on the inverse pairs of \(P\).
Write \(H_\gamma\) for the stabilizer of \(\gamma\) in \(H\).
Put
\[
 W=\ker\pi,\qquad U=\pi^{-1}(\Delta),\qquad H_B=\operatorname{Gal}(N/KB).
\]
All three are normal in \(H\), with \(W\le U\le H_B\).
The group \(\operatorname{Gal}(N/KL)\) is solvable since \(KL/K\) is Galois and the finitely many \(K\)-conjugates of \(x\) lie in \(\mathcal A\).
The remaining kernel on passing from the actual record roots to their pairs acts by inversions, so \(W\) is solvable.
The group \(H_B\) fixes each block setwise since \(B\) is the field of the block action.
By the [supported actions](#actions), \(U/W=\Delta\) under \(\pi\), and \(H_B/U\) embeds by the block parities in a product of groups of order two.

If \(x\notin\mathcal S\), then \(\rho(U)\) is nonsolvable.
Otherwise \(\rho(H_B)\) would be solvable by the parity quotient, and its lift to the action of \(H_B\) on the \(K\)-conjugates of \(x\) would be solvable by the [two compression kernels](#compression).
The field generated by these conjugates over \(KB\) would then be solvable Galois over \(KB\), contrary to the choice of \(x\).

We can now identify the part of the auxiliary normal field \(C\) that lies in \(\mathcal A\).
In fact \(\mathcal A\cap C=\mathcal S\).
For \(x\in\mathcal A\cap C\) nontorsion, the normal subgroup \(I=\operatorname{Gal}(N/(N\cap C))\) fixes all \(K\)-conjugates of \(x\), by normality of \(C\).
Its image on \(KL\) contains \(J\), by extending the supported actions over \(C\) and restricting to \(N\).
Writing \(W_0=\operatorname{Gal}(N/KL)\), we have \(I\le H_B\) and \(H_B/(I W_0)\) abelian by the quotient over \(KB\).
Since \(W_0\) is solvable, \(H_B/I\) is solvable, giving \(x\in\mathcal S\).
The reverse inclusion follows by base change, and zero and roots of unity already belong to \(K\).

If \(x\in\mathcal S\), all its \(K\)-conjugates belong to \(\mathcal S\) by normality of \(KB/K\).
Thus the image of \(H_B\) on them is solvable, and so is \(\rho(H_B)\).
For \(\lambda\) sufficiently small this normal subgroup is trivial by (10).
Then \(H_B\) fixes every label, so \([KB(\gamma):KB]\le2\) and \(n\le2[KB:K]\).
Together with \(K(\gamma)=K(x^f)\) this proves the degree assertion after (3).
Applying (9) to \(\gamma\) gives (3) by (7), using \(\log\log(5n)\ge\log\log 5>0\).
For costs above the fixed small threshold (3) holds by decreasing the implied constant.
In fact the small-cost label action factors through \(\operatorname{Gal}(KB/K)\) and kills every solvable normal subgroup there.
If the block action is solvable, this forces \(n\le2\) at small cost, giving a positive lower bound depending only on \(D\) by (9).

<a id="short"></a>
## A small orbit marks a bounded number of record labels

Assume \(x\in\mathcal A\setminus(\mathcal S\cup\mathcal L)\) and \(n<d^6\).
Put \(V_0=\pi(H_\gamma\cap U)\).
Then
\[
              [\Delta:V_0]\le [U:H_\gamma\cap U]\le n.
\]
We apply the [two permutation estimates of C345 v979](Yin_C_G0345_v979.md#permutation) with size parameter \(d_*=d^2\) and \(\eta=1/3\).
They apply since \(n<d_*^3\) and \(b\ge d_*^\eta\).
In particular a permutation group of degree at most \(n\) with a transitive solvable normal subgroup has no section isomorphic to \(A_b\).
A section means a quotient of a subgroup.

If \(V_0=\Delta\), then \(U=W(H_\gamma\cap U)\), so \(W\) is transitive on \(U\gamma\).
In the permutation image of \(U\) there, the quotient by the image of \(W\) is a quotient of \(\Delta\).
A nontrivial such quotient retains an \(A_b\) factor, since normal subgroups of a product of nonabelian simple groups are products of factors by [commutation with each factor](Yin_C_G0345_v270.md#partition).
This contradicts the preceding estimate.
Thus the permutation image on this orbit is solvable.
The same holds on every \(U\)-orbit of the compressed conjugates by normality and \(H\)-transitivity.
The simultaneous image embeds in their product, contradicting nonsolvability of \(\rho(U)\).

Consequently \(V_0\) is proper and has a proper projection to some factor.
Indeed if all projections were full, the [subdirect product argument](Yin_C_G0345_v268.md#normal) would link two factors diagonally and give index at least \(b!/2>d^6\).
Each proper projection has index at most \([\Delta:V_0]\le n\), hence at least \(b\) by the second permutation estimate.
It has a unique largest orbit with complement of size between one and \(\lceil3/\eta\rceil=9\).
The product of the projection indices is at most \([\Delta:V_0]\), since \(V_0\) lies in the product of its projections.
Thus at most nine projections are proper since \(b^9\ge d^6>n\).
As \(H_\gamma\) normalizes \(H_\gamma\cap U\), it permutes these blocks and transports the corresponding orbits.
The union of the complements is a nonempty invariant set of at most 81 pairs.

For any actual root \(a\) over that set we obtain
\[
        [K(\gamma,a):K(\gamma)]=|H_\gamma a|\le162.
\]
The pair \(\gamma,a\) is multiplicatively independent by \(x\notin\mathcal L\) and (7).
Using (8) with joint degree at most \(162n\) gives
\[
        \frac{\lambda}{n}\frac{\mu}{d}
        \gg_D \frac{1}{n\ell_d^{69984}},
\]
since \(n<d^6\).
This is (1) in the stated range.

<a id="long"></a>
## A large orbit and a three-cycle in the quotient

Suppose \(x\in\mathcal A\setminus(\mathcal S\cup\mathcal L)\) and \(n\ge d^6\).
If \(\lambda\le d\), then (10) is impossible for large \(d\), since \(d^4\le n^{2/3}\) and \(n^{1/3}/\ell_n^{\kappa_4}\to\infty\).
Hence \(\rho(W)=1\) and the action on \(\Omega\) factors through \(\pi(H)\).
The normal subgroup \(\Delta\) acts nontrivially by nonsolvability of \(\rho(U)\).
The set of labels fixed by all of \(\Delta\) is invariant under \(\pi(H)\), so transitivity on \(\Omega\) makes it empty.
Some supported three-cycle \(\tau\) therefore moves the label of \(\gamma\), since these cycles generate \(\Delta\).

Choose a lift to \(H\) and write \(\gamma'\) for the image of \(\gamma\).
For \(g\in H_\gamma\) the label of \(g\gamma'\) is obtained from the label of \(\gamma\) by \(\pi(g)\tau\pi(g)^{-1}\).
In the permutation group on the record pairs there are at most \(2\binom{d/2}{3}\) such cycles.
The count concerns the quotient where the action factors.
Each image label permits at most two actual images of \(\gamma'\), giving
\[
                [K(\gamma,\gamma'):K]\ll n d^3 .
\]
These conjugates are independent by their different labels.
Equations (7) and (8) now give
\[
             n\ll_D \lambda^2 d^3\ell_n^{69984}
                \le d^5\ell_n^{69984},
\]
impossible since \(d^5\le n^{5/6}\).
Thus \(\lambda>d\) in this range for large \(d\).
By [Vou96, Corollary 2](../audits/literature/Vou96/Yin_U001.md#height), \(\mu>2/\ell_d^3\) at the individual degree \(d\ge2\) of the nontorsion root.
We use the checked statement in the author manuscript, pp. 1, 3–4, without an audit of its determinant proof.
This completes (1).

<a id="differences"></a>
## Denominators in the splitting field after extending the base

Take \(c\in\mathcal S^\times\), \(y\in\mathcal D\setminus\mu_\infty\), \(x=cy\), and use the relative product \(\gamma\) of (7).
The two summands in
\[
                        [\gamma]=f[c]+v,\qquad v=f[y]\in V
\]
are determined by \([\gamma]\).
Indeed the classes of \(\mathcal S^\times\) form a rational subspace, since \(\mathcal S\) contains roots of its elements by adjoining radicals over finite solvable Galois extensions of \(KB\).
Its intersection with \(V\) is zero by (2).
Both spaces are stable under automorphisms fixing \(K\).
Hence every such automorphism fixing \(\gamma\) fixes \(v\).

Every automorphism fixing \(KL(c)\) fixes \([x]\) and permutes the factors of \(\gamma\).
Thus \(\gamma\in KL(c)\).
Choose a finite Galois subfield \(L_0/\mathbb Q\) of \(C\) containing \(c\) and enough elements of \(K\) that \(\gamma\in L_0L\), possible by normality of \(C\).
The element \(z=\gamma/c^f\) is a unit since it differs from \(y^f\) by torsion and a power of \(y\) is a unit.
It has class \(v\), and the [action over the finite normal field](#actions) supplies \(J\) in \(\operatorname{Gal}(L_0L/L_0)\).
This verifies the hypotheses of [C971 v1](Yin_C_G0971_v1.md#statement) for \(z\) with earlier component zero.
Write \(v=\sum_i q_i[a_i]\) in the two models above.
For \(g\in J\) put \(\delta_g t=t/g(t)\).
The differences of \(z\) below equal the same differences of \(\gamma\) since \(J\) fixes \(c\).
Any double difference has height at most \(4h(\gamma)\) by the height triangle inequality and conjugation invariance.

In the inversion case [C971 v1, (3)](Yin_C_G0971_v1.md#stabilizers) gives
\[
    [\delta_{f_{ik}}\delta_{f_{ij}}z]=4q_i[a_i],
    \qquad 4q_i\in\mathbb Z,
\]
where \(f_{ij}\) flips \(i,j\) and \(i,j,k\) are distinct positions in one block.
Thus \(|q_i|\mu/d\le h(\gamma)\).

In the oriented case [C971 v1, (4)](Yin_C_G0971_v1.md#stabilizers) gives
\[
 [\delta_{(i\,l\,m)}\delta_{(i\,j\,k)}z]
         =(q_i-q_k)([a_i]-[a_l])
\]
for five distinct positions in one block.
The representative lies in \(\mathbb Q(a_i,a_l)\).
Rational transitivity on halves and double transitivity within each half transport the possible fractions to every ordered pair there.
For a fixed pair the positive integers in the definition of \(s\) include one and are closed under taking least common multiples by Bézout's identity.
For any such integer \(t\), its representative belongs to \(L\) and has coefficients \(1/t,-1/t\) with all others zero.
The least common denominator of its within-block differences is \(t\), using a spare position.
Applying [C971 v1, (1)](Yin_C_G0971_v1.md#oriented) with \(L_0=\mathbb Q\) gives
\[
           t\mid b,\qquad
           ut\le18\mu^2(29920\log(8d^{3/2}))^{36}.
\]
This proves existence and the asserted bounds for \(s\), and every such \(t\) divides \(s\).
Reducing any \(q_i-q_k\) to lowest terms and combining its representative with \(a_i/a_l\) by Bézout now gives \(s(q_i-q_k)\in\mathbb Z\).

For fixed \(i\) the \(b-1\) ratios \(a_i/a_l\) on this half have the same height by the alternating action fixing \(i\).
Their product is \(a_i^b\) up to torsion by the vanishing half sum.
Hence \((b-1)h(a_i/a_l)\ge b\mu/d\) and \(|q_i-q_k|\mu/d\le4h(\gamma)\).
Since \(v\ne0\), some such difference is nonzero in the oriented case and some \(q_i\) is nonzero in the inversion case.
We have proved in both cases
\[
                   h(\gamma)\ge\frac{\mu}{4ds},
             \qquad us\ll\mu^2\ell_d^{36}.                             \tag{12}
\]
The bound for \(u\) alone in the inversion case was obtained in the [block calculation](#actions).

<a id="positions"></a>
## How many positions can occur near the minimum?

Let \(j\) count the nonzero coefficients in one block in the inversion case.
In the oriented case subtract a most frequent coefficient on that block and let \(j\) count the remaining nonzero entries.
This subtraction preserves the class since the product on each chosen half is torsion.
The supported groups act independently.
On an inversion block, a support of size \(j<b\) gives at least \(2^j\binom bj\) arrangements.
Indeed the alternating group moves the support to every \(j\)-subset by parity correction, and an unused position allows arbitrary signs on the support.
Full support gives at least \(2^{b-1}\) arrangements.
On an oriented block any union of coefficient classes with total size \(k\) gives at least \(\binom bk\) arrangements by acting on the unique sum-zero vector before subtraction.
In either case an occupied block gives at least \(b\) arrangements.
For \(j\ge2\) it gives at least \(\binom b2\), and for \(j\ge3\) at least \(\binom b3\), for large \(b\).
For the inversion count at \(j>b-3\) use the exponential sign count.
For the oriented count with \(j\ge h_0\), \(h_0=2,3\), the largest value class has size at most \(b-h_0\).
If all classes have size less than \(h_0\), accumulate them until the size first reaches \(h_0\), obtaining a union of size at most \(2h_0-2\).
This gives a subset of size in \([h_0,b-h_0]\) in all cases.

Thus \(|Jv|\ge b\), and \(|Jv|\ge\binom b2\) if \(y\notin\mathcal L\).
If the sum of the \(j\)'s is at least three, then \(|Jv|\ge\binom b3\) by multiplying the bounds on separate blocks.
Each element of \(J\) lifts over \(K\), and the stabilizer of \(\gamma\) over \(K\) fixes \(v\).
Consequently \(n\ge|Jv|\).
If \(\lambda_K(cy)\le2M\), (12) gives
\[
             n\le8e(b-1)<\binom b3
\]
eventually, since \(b^2/d\to\infty\) and \(e\le d\).
For \(y\notin\mathcal L\) exactly two positions then remain.

<a id="halves"></a>
## Half-integral coefficients at two occupied positions

In the inversion case with exactly two occupied positions \(i,k\), we improve \(4q_i\in\mathbb Z\) to \(2q_i\in\mathbb Z\).
Work in \(L_0L\) with the unit \(z\) above.
On any subset of at least five positions of a block, the group of pure even permutations and even flips supported there is perfect by the same commutator calculation as for \(J\).
Such a group fixes all roots of unity of \(L_0L\).
If it fixes \([z_1]\) for \(z_1\in(L_0L)^\times\), it fixes \(z_1\), since \(g\mapsto g(z_1)/z_1\) is then a homomorphism to the roots of unity.

Choose a spare position \(j\ne i,k\) in the block of \(i\) and put \(\eta=z/f_{ij}(z)\).
This is independent of the spare position, since two such flips differ by a flip on two unused positions.
The perfect group on the unused positions of the block fixes \([z]\) and hence \(z\).
For \(\sigma\in\operatorname{Gal}(L_0L/\mathbb Q)\) fixing \(a_i\), the conjugate of \(f_{ij}\) is \(f_{i,\sigma j}\) on \(L\) and fixes \(L_0\) by normality.
Here \(\sigma j\) denotes the image pair.
Thus \(\sigma\eta\) is the corresponding quotient for \(\sigma z\), with the same freedom to choose its spare position.
Choose \(l\) outside \(i,k,\sigma k\) in this block for both quotients.
The class of \(\sigma z/z\) is supported on \(k,\sigma k\) since the \(i\)-terms cancel.
The perfect group on the block with these positions omitted fixes the class of \(\sigma z/z\), hence the number itself.
In particular \(f_{il}\) fixes it, so
\[
           \frac{\sigma\eta}{\eta}=
           \frac{\sigma z/z}{f_{il}(\sigma z/z)}=1 .
\]
Hence \(\eta\in\mathbb Q(a_i)\) and \([\eta]=2q_i[a_i]\).
A fractional exponent here, after removing its integer part, would give a number of degree at most \(d\) and positive total measure less than \(\mu\), contradicting strictness.
This proves the improvement at either occupied position.

<a id="minimum"></a>
## Reduction to one product of two roots

For \(y\notin\mathcal L\) and \(\lambda_K(cy)\le2M\), the preceding calculation and the oriented denominator bound give
\[
             v=(r[\alpha]+t[\beta])/Q,\qquad
             r\ge t\ge1,\qquad r,t\in\mathbb Z
\]
for actual roots on distinct pairs.
Here we absorb signs by inverting roots and choose the order by the coefficient magnitudes.
An automorphism fixing \(v\) must preserve the unordered pair of actual roots, and must fix each of them if \(r>t\).
Indeed comparing the two expressions gives a relation on at most four inverse pairs.
By the class models such a relation vanishes coefficient by coefficient since \(b>4\), and positivity of \(r,t\) fixes the choices within the inverse pairs.
Consequently
\[
        n\ge [K(\alpha,\beta):K]/2,
        \qquad n\ge [K(\alpha,\beta):K]\quad\text{if }r>t .
\]
In the inversion case \([K(\alpha,\beta):K]\ge2e_\alpha(b-1)\) since the stabilizer of \(\alpha\) moves \(\beta\) over at least \(b-1\) pairs with both signs by the supported actions.
In the oriented case the same permutations give at least \(e_\alpha(b-1)\) for the joint degree.
These counts allow two different blocks.

In the inversion case the height bound from the double differences gives \(h(\gamma)\ge r\mu/(2d)\).
In the oriented case choose \(\alpha'\) in the same half as \(\alpha\) away from both occupied pairs.
An element \(g\in J\) carries \(\alpha\) to \(\alpha'\) fixing \(\beta\).
Acting over \(L_0\) it fixes \(c\), whence
\[
     2h(\gamma)\ge h(\gamma/g\gamma)
               =\frac{r}{s}h(\alpha/\alpha')\ge\frac{r\mu}{sd}.
\]
In both cases \(n\ge e(b-1)/2\) and \(h(\gamma)\ge\mu/(2sd)\), giving \(\lambda_K(cy)\ge M/4\).
Larger costs satisfy this bound as well.

Here are two comparisons valid for any \(\alpha\in R\).
In the inversion case choose \(\alpha'\) over another pair in its block.
There are at most \(2e_\alpha(b-1)\) images of the ordered tuple, and a supported even permutation with even flips if necessary interchanges the two roots.
For instance use a transposition of two spare positions to correct permutation parity and flip both moved pairs if their signs differ.
Thus the product \(\alpha\alpha'\) has degree at most \(e_\alpha(b-1)\) over \(K\).
For \(z_0^2=\alpha\alpha'\) we get
\[
           \lambda_K(z_0)\le\lambda_K(\alpha\alpha')
                    \le 2e_\alpha(b-1)\mu/d .
\]
Taking any \(j\)-th root increases the degree by at most \(j\) and divides the height by \(j\).
In the oriented case take \(\alpha'\ne\alpha\) in its half.
An \(s\)-th root \(z_0\) of \(\alpha/\alpha'\) lies in \(K(\alpha,\alpha')\) by the definition of \(s\) and the roots of unity in \(K\).
Fixing \(\alpha\) preserves the half, so
\[
       \lambda_K(z_0)\le e_\alpha(b-1)h(\alpha/\alpha')/s
                    \le 2e_\alpha(b-1)\mu/(ds).
\]
Here \((\alpha')^{-1}\in R\), so this is also a candidate of (5).
Taking \(e_\alpha=e\) gives the upper bound \(2M\) among those candidates.

For \(c=1\) and \(r>t\), we have \(r\ge2\).
In the inversion case
\[
   \lambda_K(y)=nh(\gamma)\ge 2e_\alpha(b-1)\mu/d\ge\lambda_K(z_0).
\]
In the oriented case use the same \(\alpha'\) as in the difference calculation to obtain
\[
   \lambda_K(y)\ge e_\alpha(b-1)h(\alpha/\alpha')/s\ge\lambda_K(z_0).
\]
For \(c=1\) and \(r=t\), a \(Q\)-th root of \(\alpha\beta\) raised to \(r\) equals \(\gamma\) up to torsion.
The height is divided by \(r\) and the relative degree increases by at most \(r\), giving cost at most \(\lambda_K(\gamma)=\lambda_K(y)\).
Every entry of (5) lies off the individual lines by the absence of relations supported on at most three pairs.
The finite list has an entry of cost at most \(2M\) and supplies one of no larger cost for each \(y\) at or below that threshold.
This proves (5) and the two comparisons with \(M\).

To estimate \(e\), put \(r=[\mathbb Q(a)\cap E:\mathbb Q]\), independent of \(a\in R\) since \(E/\mathbb Q\) is normal.
This intersection is abelian over \(\mathbb Q\) and \([E(a):E]=d/r\) by Galois restriction.
Using [C345 v726, (1)](Yin_C_G0345_v726.md#statement) with conjugacy class size one at the integral root \(a\) gives
\[
             r\ll\mu\left(\frac{\log(2d)}{\log\log(5d)}\right)^3,
       \qquad e_a\ge\frac{d}{Dr}.
\]
Indeed \(\mu\le1\) excludes the growing \(\log(2d)\) branch for large \(d\), and the degree inequality follows from \(E(a)\subseteq K(a)\).
Together with \(b=d/(2u)\) and (12) this proves the remaining estimate of (4).

<a id="multiplier"></a>
## A nontorsion multiplier from the exceptional field

If \(c\in\mathcal S^\times\setminus\mu_\infty\) and \(y\in\mathcal D\setminus\mu_\infty\), we also have
\[
      \lambda_K(cy)\gg_D
           \frac{d}{\mu^2\ell_d^{36}(\log(3[KB:K]))^4}.                \tag{13}
\]
This covers \(y\) on an individual line.
Use the [equivariant monomial of C971 v1](Yin_C_G0971_v1.md#removal) on \(v=f[y]\).
In the inversion case take \(Q'=4\) and exponents \(4q_i\).
In the oriented case take \(Q'=2s\) and on block \(I\) take exponents
\[
             s\left(2q_i-\max_{j\in I}q_j-\min_{j\in I}q_j\right).
\]
They are integers by the two differences, change sign under common reversal and differ from \(2s q_i\) by a block constant.
Thus in both cases the actual monomial \(Z(v)\) is equivariant under \(G\) and has class \(Q'v\).
Set \(w=\gamma^{Q'}/Z(v)\).
The stabilizer of \(\gamma\) over \(K\) fixes \(v\), hence \(w\in K(\gamma)\).
Also \(w\) differs from \(c^{fQ'}\) by torsion, so it is nontorsion in \(\mathcal S\).
Lifts of \(J\) fixing \(C\) give \([K(\gamma):K(w)]\ge |Jv|\), since distinct images of \(v\) give distinct images of \(\gamma\) over \(K(w)\).

For each embedding \(\sigma\) of \(L_0L\), the mean over \(j\in J\) of \(\log|\sigma j Z(v)|\) vanishes since \(\sum_{j\in J}jv=0\) by \(V^J=0\).
The action over \(L_0\) fixes \(w\), since it fixes \(c\) and the perfect group fixes roots of unity.
Consequently \(\log|\sigma w|\) is \(Q'\) times the mean of \(\log|\sigma j\gamma|\).
Taking positive parts and averaging over embeddings bounds the archimedean contribution to \(h(w)\) by \(Q'\) times that for \(\gamma\).
At finite places equality holds since \(Z(v)\) is a unit.
Thus \(h(w)\le Q'h(\gamma)\), including nonunit multipliers as in [C971 v2](Yin_C_G0971_v2.md#iteration).
We obtain
\[
            \lambda_K(cy)\ge\frac{|Jv|}{Q'}\lambda_K(w).
\]
Using \(|Jv|\ge b\), (3), (12) and \(Q'\le4s\) gives (13).
If \(y\notin\mathcal L\), then \(|Jv|\ge\binom b2\) by the [position count](#positions).
Since \(e\le d\), we have
\[
  \frac{\lambda_K(cy)}{M}\gg_D
           \frac{b}{\mu(\log(3[KB:K]))^4}\longrightarrow\infty .
\]
Indeed \([KB:K]\le u!\), \(u\ll\ell_d^{36}\), \(\mu\le1\) and \(b\ge d^{2/3}\).
Torsion multipliers leave both the degree over \(K\) and height unchanged.
This proves the assertion about multipliers in (5).

<a id="powers"></a>
## Exact cost on one line

For \(a\in R\) consider the additive subgroup of rational numbers \(r\) such that \(r[a]\) has a representative in \(K(a)^\times\).
It contains the integers.
For a reduced \(r=p/q\) in this subgroup with \(q>0\), let \(w\) represent \(r[a]\) and take integers \(i,j\) with \(ip+jq=1\).
Then \((w^i a^j)^q/a\) is torsion.
Removing a \(q\)-th root of this torsion factor in \(K\) gives an actual \(q\)-th root \(z\) of \(a\) in \(K(a)\).
Choose \(L_0\) as above containing the finitely many coefficients from \(K\) needed to write \(z\in L_0(a)\).
Take \(g\in J\) sending \(a\) to \(a'\), where \(a'=a^{-1}\) in the inversion case and \(a'\) is another member of its half in the oriented case.

We claim \(z/gz\in\mathbb Q(a,a')\).
Inside \(\operatorname{Gal}(L_0L/\mathbb Q)\) the copy of \(J\) fixing \(L_0\) is normal, by normality of \(L_0\) and of \(J\) on \(L\).
For \(\sigma\) fixing both \(a,a'\), write \(\sigma z=\xi z\) with \(\xi\) torsion.
The element \(\sigma g\sigma^{-1}\in J\) also sends \(a\) to \(a'\).
It agrees with \(g\) on \(L_0(a)\) and fixes \(\xi\) by perfection.
Hence \(\sigma(gz)=\xi gz\), proving the claim.
In the inversion case this gives a representative of \(2[a]/q\) in \(\mathbb Q(a)\).
If this exponent were fractional, removing its integer part would give a number of degree at most \(d\) and positive total measure less than \(\mu\), contradicting strictness.
Thus \(q\mid2\).
In the oriented case the ratio gives a representative of \(([a]-[a'])/q\), so \(q\mid s\).
It follows that the subgroup is \((1/t_a)\mathbb Z\) with \(t_a\) as asserted.

For \(x^q=\eta a^p\) as in (6), the field \(K(x)\) contains \(a\) because it contains \(a^p\) and \(\mathbb Q(a^p)=\mathbb Q(a)\).
A \(K\)-conjugate of \(x\) has torsion quotient by \(x\) exactly when the corresponding embedding fixes \(a\), since different record roots have nontorsion quotient.
Thus \(f=[K(x):K(a)]\) and \(K(\gamma)=K(a)\) by (7).
Over \(K(a)\) the Galois group acts on \(x\) through the subgroup of order \(f\) of the \(q\)-th roots of unity.
Hence \(f\) is the least positive \(m\) with \(x^m\in K(a)\).
Since \(K\) contains all torsion factors, this membership is equivalent to \(mp/q\in (1/t_a)\mathbb Z\), or \(q\mid m t_a\).
The least such \(m\) is \(q/g\), proving (6) since \(h(x)=p\mu/(qd)\).
The powers of an actual \(t_a\)-th root in \(K(a)\) attain every positive multiple in the stated progression, since each nonzero power generates \(K(a)\) over \(K\).

<a id="cost"></a>
## The contribution at each embedding

Use the [integral normalization of C978 v8](Yin_C_G0978_v8.md#statement).
Let \(F\in K[X]\) have algebraic integer coefficients and first nonzero coefficient one in increasing degree.
Choose a number field \(M_0\subseteq K\) containing its coefficients.
Writing \(x_i\) for the nonzero roots with multiplicities, each \(x_i^{-1}\) is integral by reversing after removing the initial monomial.
For each embedding \(\tau\) of \(M_0\) extend it to a splitting field containing all \(x_i\).
The factorization into the initial monomial and the factors \(1-X/x_i\) gives
\[
 m(F^\tau)=\sum_i\log^+(|\tau(x_i)|^{-1}),\qquad
 \overline m(F)=\frac{\sum_\tau m(F^\tau)}{[M_0:\mathbb Q]}
          =\sum_i h(x_i)\le\max_\tau m(F^\tau).                       \tag{14}
\]
Indeed each embedding has the same number of extensions, and the mean of each inverse-root term over all extensions is \(h(x_i^{-1})=h(x_i)\) by integrality and the product formula.
This uses the [root normalization and common division](Yin_C_G0978_v8.md#scope) with the full leading coefficient in the measure.
A surviving root \(x\) contributes its whole \(K\)-orbit, hence at least \(\lambda_K(x)\) in (14).
The normalized greatest common divisor of several such polynomials and the resulting normalized quotients stay integral and defined over \(K\).
Their root multisets are invariant under automorphisms fixing \(K\), and each is obtained by taking the corresponding factors \(1-X/x_i\) and the appropriate initial monomial.

In particular, at bounded \(\overline m(F)\) along shrinking records, every surviving nontorsion root in \(\mathcal A\) eventually belongs to \(\mathcal S\) or to an individual line by (1).
For roots in \(\mathcal D\) only the lines remain by (2).
Zero and torsion roots contribute zero at every embedding.
For the nontorsion orbits on these lines take one root \(x_i\) per orbit, now with orbit multiplicity \(m_i\), and data \(a_i,p_i,q_i,g_i\) as in (6).
Group them by the \(K\)-orbit \(O\) of \(a_i\) in \(R\), putting
\[
           w_O=\sum_{i:\,a_i\in O}m_i p_i/g_i .
\]
The root \(a_i\) is unique with the positive exponent convention since different roots have nontorsion quotient and all have the same positive height.
For each \(a\in O\) the orbit of \(x_i\) has \(q_i/g_i\) elements over \(a\), each of modulus \(|\tau(a)|^{p_i/q_i}\) after applying \(\tau\).
Hence the contributions of these orbits at \(\tau\) and in the mean are respectively
\[
       \sum_O w_O\sum_{a\in O}\log^+(|\tau(a)|^{-1}),
       \qquad
       \frac{\mu}{d}\sum_O |O| w_O .                                  \tag{15}
\]
Here \(O\) ranges over all \(K\)-orbits in \(R\), with zero weight for an empty sum.
One can enlarge the finite number field to contain all roots involved, leaving the mean and maximum unchanged.
An extension of \(\tau\) to \(\overline{\mathbb Q}\) sends \(O\) to an orbit over \(\tau K\), which may differ from \(K\).
The first expression is at most \(\mu\max_O w_O\), since the translated orbits partition \(R\) and the total inverse contribution is \(\mu\).
With just one exterior root its maximum equals \(\mu\max_O w_O\), since the unique interior root can be reached from any given orbit by rational conjugation.
For several polynomials over the same \(K\), add the weights to obtain the combined contribution of these orbits before taking the maximum over common embeddings.
Any remaining roots contribute nonnegative terms separately.

In particular (15) and the bound for \(e\) give
\[
 \sum_O w_O\ll_D \overline m(F)
                 \left(\frac{\log(2d)}{\log\log(5d)}\right)^3 .
\]
Also, applying (9) to a \(t_a\)-th root of \(a\) in \(K(a)\) gives \(e_a\mu/(dt_a)\gg_D(\log\log(5d))^3/\ell_d^4\), since \(b\le e_a\le d\) and \(b\ge d^{2/3}\).
Thus \(\sum_i m_i p_i t_{a_i}/g_i\ll_D\overline m(F)\ell_d^4/(\log\log(5d))^3\).

<a id="limits"></a>
## Scope of the obstruction

The uncompressed denominators \(q_i\) can be arbitrarily large.
For example \(P(X^q)\) has measure \(\mu\) for every \(q\ge1\) by grouping the \(q\)-th roots over each record root.
Their exponents \(1/q\) are reduced, while \(g_i\) in (6) absorbs only the part of \(q\) dividing \(t_{a_i}\).
The weights refer to the surviving classes and allow a monomial involving many roots to simplify to a single line.
The lower bound from (14) applies to the average and hence to the maximum over embeddings.
For \(1-\alpha X\) with \(\alpha=(1+\sqrt5)/2\in E\), the two measures are \(\log\alpha\) and zero while the average is \((\log\alpha)/2\).
Here \(\alpha=1+\zeta_5+\zeta_5^{-1}\) for \(\zeta_5=\exp(2\pi i/5)\).

The field exception in (1) is needed on any shrinking sequence, as \(x=1/2\) belongs to \(K\), has cost \(\log 2\) and lies on no record line since it is a nonunit.
The degree \([KB:K]\le u!\) may grow, and (3) gives no uniform gap for arbitrary such block fields.
If the coefficient degree restriction is removed and \(K=EL\), a ratio of roots from distinct pairs has cost at most \(2\mu/d\) and is off the lines.
The supported alternating group forces \([EL:E]\ge b!/2\), excluding this choice at fixed \(D\).
The argument uses the conjugates of one record and makes no classification of general roots outside \(\mathcal A\).
Extending (1) to composita of arbitrarily many records would require control of the several block fields and the remaining alternating factors.
These results leave open the existence of shrinking strict records and the supply of a third small line in the pencil.

## Assessment history

### Decision relative-orbits

| Field | Value |
| --- | --- |
| date | 2026-12-30T09:18 |
| status | proved |
| reason | I adopt (1) through (6), the polynomial consequence and the individual embedding formula after R2840. I checked the base fields in the two actions, the compression of torsion quotients, the distinction between the two block actions and the degree calculation on one line. The estimate leaves the solvable extension of the block field as a separate exception. It gives no general pencil or prohibition on additive identities among the actual roots. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C995 v1](#statement) | Relative degree times absolute height in a solvable extension, the minimum over mixed radicals, and the remaining costs in a polynomial with normalized integral coefficients. |
| argument | [Minimum and lines](#scale) | Scale and exact minimum, multiplier rule and costs on a single line. |
| argument | [Residual factors](#polynomial) | Root contributions to the mean and maximum measures. |
| argument | [Group actions](#actions) | Supported permutations fixing the appropriate fields. |
| argument | [Fixed classes](#classes) | Intersection with the solvable extension of the block field. |
| argument | [Compression](#compression) | Degree after identifying torsion quotients. |
| argument | [Relative heights](#heights) | Choice of the base fields and the cost in the exceptional field. |
| argument | [Independent classes](#affine) | Four conjugates from the abelian normal subgroup. |
| argument | [Two actions](#kernels) | Comparison of permutation kernels. |
| argument | [Small orbits](#short) | Bounded labels in the stabilizer test. |
| argument | [Large orbits](#long) | Action of a three-cycle in the quotient. |
| argument | [Divisibility](#differences) | Descent of two differences and possible denominators. |
| argument | [Labels near the minimum](#positions) | Counting occupied positions. |
| argument | [Two labels](#halves) | Half-integral coefficients and the two actions. |
| argument | [Exact reduction](#minimum) | Cost attained by a radical of a product of two roots. |
| argument | [Multipliers](#multiplier) | Nontorsion factors from the exceptional field. |
| argument | [Individual lines](#powers) | Degrees and heights of single radicals. |
| argument | [Polynomial roots](#cost) | Formula at each embedding after common division. |
| argument | [Scope](#limits) | Examples and restrictions on the field. |
| dependency | [C933 v35](Yin_C_G0933_v35.md#records) | Strict records and retention of degree. |
| dependency | [C345 v270](Yin_C_G0345_v270.md#statement) | Canonical partition and supported permutations. |
| dependency | [C345 v270](Yin_C_G0345_v270.md#partition) | Properties of the blocks. |
| dependency | [C345 v274](Yin_C_G0345_v274.md#statement) | Two types of action on inverse pairs. |
| dependency | [C345 v274](Yin_C_G0345_v274.md#cycles) | Supported cycles. |
| dependency | [C345 v274](Yin_C_G0345_v274.md#fields) | Fields of definition of the lifts. |
| dependency | [C901 v150](Yin_C_G0901_v150.md#statement) | Number of blocks as a function of degree and measure. |
| dependency | [C904 v281](Yin_C_G0904_v281.md#action) | Action on root classes. |
| dependency | [C904 v298](Yin_C_G0904_v298.md#actions) | Commutator calculation for lifted permutations. |
| dependency | [C970 v3](Yin_C_G0970_v3.md#actions) | Abelian quotient on the actual roots. |
| dependency | [C901 v84](Yin_C_G0901_v84.md#modules) | Multiplicative relations on the blocks. |
| dependency | [C345 v727](Yin_C_G0345_v727.md#relative-compression) | Relative degree with torsion identifications. |
| dependency | [C345 v264](Yin_C_G0345_v264.md#labels) | Calculation on two labels. |
| dependency | [C345 v264](Yin_C_G0345_v264.md#block) | Rank bound for the relevant finite action. |
| dependency | [C345 v267](Yin_C_G0345_v267.md#affine) | Independent conjugates from an abelian action. |
| dependency | [C345 v966](Yin_C_G0345_v966.md#arrays) | Signed projection for the arrays at higher ranks. |
| dependency | [C345 v979](Yin_C_G0345_v979.md#small) | Stabilizer bounds with small orbits. |
| dependency | [C345 v979](Yin_C_G0345_v979.md#permutation) | Permutation estimates for the compressed action. |
| dependency | [C345 v268](Yin_C_G0345_v268.md#normal) | Normal subgroups in the product of simple factors. |
| dependency | [C971 v1](Yin_C_G0971_v1.md#statement) | Descent in the finite splitting field. |
| dependency | [C971 v1](Yin_C_G0971_v1.md#stabilizers) | Representatives fixed by stabilizers. |
| dependency | [C971 v1](Yin_C_G0971_v1.md#oriented) | Height estimate for divided differences. |
| dependency | [C971 v1](Yin_C_G0971_v1.md#removal) | Equivariant integral monomial in the oriented case. |
| dependency | [C345 v726](Yin_C_G0345_v726.md#statement) | Bound for an integral root over an abelian base. |
| dependency | [C971 v2](Yin_C_G0971_v2.md#iteration) | Local heights in multiplying by an exceptional element. |
| dependency | [C978 v8](Yin_C_G0978_v8.md#statement) | Normalized coefficients over the common field. |
| dependency | [C978 v8](Yin_C_G0978_v8.md#scope) | Integral inverse roots and common division. |
| dependency | [Smy08](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization) | Absolute height and local weights. |
| dependency | [Del09](../audits/literature/Del09/Yin_U001.md#del09-u001) | Relative lower bounds at fixed ranks. |
| dependency | [AD07](../audits/literature/AD07/Yin_U001.md#rational-base) | Auxiliary quadratic base for the relative height bound. |
| dependency | [Vou96](../audits/literature/Vou96/Yin_U001.md#height) | Absolute height lower bound. |
| support | [C901 v103](Yin_C_G0901_v103.md#statement) | Earlier absolute mixed monomial estimate. |
| review | [R2840](../audits/reviews/Yin_R_G2840_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |

## Current assessment

[Selected decision](#decision-relative-orbits)
