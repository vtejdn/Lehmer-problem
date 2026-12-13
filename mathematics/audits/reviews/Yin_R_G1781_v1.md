---
author: Yin
---
# Independent review of the endomorphism bound for rectangular Witt decoders in C928 v20

<a id="finding"></a>
## Whole-proof finding

**The argument proves (4) under (1)–(3), including the specialization (5).**
I found no mathematical gap or unresolved proof input in [Yin_C_G0928_v20](../../claims/Yin_C_G0928_v20.md#statement).
This finding supports adoption of that statement and its complete argument at the scope below.
I have made no Claim or Task decision.

At `2026-12-13T13:56` UTC I reached this finding for Sheng Yin as a Codex reviewer outside proof development, with no proposer discussion.
I inspected all 290 lines of the fixed candidate, SHA-256 `652E3F2874F1B9D3888DDDB4B88F6B15DDCFBA83843A9E21798FE24405247493`.
I first worked from the candidate, the actual mathematical arguments and definitions cited there and the original source passages.
After forming my findings I compared the applicable decisions and [R1674](Yin_R_G1674_v1.md#finding), [R1671](Yin_R_G1671_v1.md#finding), [R1679](Yin_R_G1679_v1.md#finding) and [R1681](Yin_R_G1681_v1.md#finding).
The first 357, 269, 508 and 368 lines of v4, v11, v12 and v18 respectively reproduce their reviewed hashes.
I used these findings only for the unchanged inputs identified below and checked the applications in v20 directly.
This is a mathematical review without proof-assistant verification.

### What is counted

Fix positive integers \(f,s\) and real parameters \(C,A_0\ge1\) and \(0<\rho,\zeta,\beta\le1\).
The positive integers \(T,a,r\) with \(a\le r\le A_0a\), ordered rational tuples, heights and nonzero integral probe menus precede the certificate primes.
So do the finitely many \(\overline{\mathbb Q}\)-linear maps for each counted prefix.
At each label the \(r\times a\) probes give \(D_j\) by concatenating the columns of \(S_j-S_{j,l}\) for \(l\ne1\), with image \(U_j\).
The maps preserve all those images through the target, have individual ranks at most \(\rho T/2\) and leave a residual identity of rank at most \((1-\beta)a\).
For \(P=p^{s-1}\), each successful certificate uses one \(a\times r\) matrix of formal scalar polynomials over \(\mathbb F_p\) of entrywise weighted degree at most \(CTP\).
At each \(z_j\) with \(j\le i\), the translated product \(G_iD_j\) has zero coefficients through weight \(\rho TP\).
Only the value of the \(a\times a\) product \(G_i(z_i)S_i\) must have rank \(a\).
The [v18 prefix convention](../../claims/Yin_C_G0928_v18.md#targets) requires arbitrarily large primes separately for each target, allowing the decoder to vary with the prime.
There is no requirement of a common prime, an identity jet, equivariance or further restrictions on higher slots.
Subsequences in the original order preserve both prefix requirements and all height inequalities.

The [v4 laws](../../claims/Yin_C_G0928_v4.md#witt) give integral operations by the gain of one power of \(p\) on raising congruent inputs to the \(p\)-th power in the ghost recursion.
The resulting addition is homogeneous and multiplication separately homogeneous in weight \(p^j\) at level \(j\).
Multiplication by \(p\) shifts the slotwise \(p\)-th powers, so the unit has order \(p^s\) and counting gives the integer isomorphism.
Thus rational coordinates away from denominator primes map into \(W_s(\mathbb F_p)\) with ordinary reduction on the base.
Scalar matrix entries reduce modulo \(p\).
Length one gives ordinary translation, and the strict index inequality requires vanishing also at an integral endpoint.

### The integer estimate and repeated tuples

Let \(A_i\) stack the scalar difference equations on the chosen prefix and \(B_i\) the output equations at \(i\).
The gain is
\[
 c_i=\operatorname{rank}\begin{pmatrix}A_i\\ B_i\end{pmatrix}-\operatorname{rank}A_i
     =\dim B_i(\ker A_i)
\]
by subtracting nullities, identifying rows with their coordinate columns.
For constant tests these are exactly the equations with blocks \(D_j^{\mathsf T}\) and \(S_i^{\mathsf T}\).
The same identity works on \(rQ\) coordinates for the general integral tests in [v20](../../claims/Yin_C_G0928_v20.md#charge), with one common testing map per label and the stated Euclidean bound for every menu member.
No height bound for arbitrary polynomial evaluation is implicit here.

Retain actual independent difference equations, adding \(e_j\) at \(j\), and extend at \(i\) by \(c_i\) output equations to choose a nonzero square minor.
Only the difference equations persist to the next step.
Changing the output equations to the corresponding rows for a minimizing alternative adds combinations of retained equations, including those from \(i\), even on the selected columns.
This preserves the same nonzero integer at every place, with the empty determinant equal to one.
The actual replacement rows are integral regardless of the coefficients of those combinations.
At \(q\) the ultrametric inequality bounds the absolute value by \((\min_l\|S_{i,l}\|_q)^{c_i}\).
The finite menus give only finitely many nonzero logarithmic contributions.
At infinity orthogonalization bounds the determinant by the product of row lengths.
For constant rows the extra factor is bounded by \(\sqrt r\), giving \(\tfrac12\log r\le\zeta TH_1/8\le\zeta TH_i/8\) within the general allowance \(\zeta TH_i/2\).
A difference costs at most \((3+\zeta/2)TH_j+\log2\le5TH_j\) since \(TH_j\ge1\).
Prime factorization and (1) therefore give
\[
 \frac{\zeta}{2}c_i\le5\sum_{j\le i}e_j H_j/H_i
\]
on the chosen sublist.
Since \(H_{i+1}\ge2H_i\), the ratio sum for fixed \(j\) is at most two and \(\sum e_j\le rQ\), giving \(20rQ/\zeta\).
This rechecks the [v11 replacement argument](../../claims/Yin_C_G0928_v11.md#determinant) without importing its Taylor or label bounds.

Both ranks in the gain persist outside finitely many primes by maximal minors and are unchanged by extending the residue field.
On a sublist of counted occurrences of one tuple each decoder value kills every retained difference through its index.
Its output has rank \(a\), the maximum possible, hence \(c_i=a\) over \(\mathbb Q\) there.
Taking \(Q=1\) proves (6) and at most \(\lfloor20A_0/\zeta\rfloor\) occurrences per tuple.
We can now keep one counted occurrence per tuple.
The bound is trivial for an empty collection, and a menu with no nonzero difference would itself violate (1) by the product formula on a nonzero entry.

### Fields, lifts and the derivative cutoff

For [v12's triangular system](../../claims/Yin_C_G0928_v12.md#cover), monic division gives \(D=\prod d_j\) basis monomials of degrees at most \(L=\sum(d_j-1)\) without increasing degree.
The shifts in degree from input to output monomial cancel in determinant products.
In particular the determinant \(\Delta\) of multiplication by the Jacobian determinant has degree at most \(DL\) and is a unit at every labelled fibre by full simplicity.
A separating linear form gives the generic algebra as a product of separable fields since its powers form a basis on those fibres.
Its monic characteristic polynomial has total degree \(D\) equal to its degree in the last variable, and so each monic factor has the analogous equality by primitivity and additivity of degrees.
There are at most \(D\) classes.

For a factor \(\phi\) of degree \(e\) through a rational label, the formal root at that label only requires inverting finitely many primes by the simple-root recursion.
The monomials of total degree below \(e\) evaluated on that root are independent by irreducibility over the rational function field in the free bases.
A finite minor of their coefficient columns stays nonzero after all sufficiently large reductions and **every** subsequent extension of constants.
A proper factor vanishing on the root would contradict this minor, since its total degree would be below \(e\).
This verifies the [part of v12 used for extension](../../claims/Yin_C_G0928_v12.md#full-span) even when the adjoining residue field changes with the prime.
Adjoining independent higher slots preserves irreducibility.
Neither the scalar interpolation theorem nor the spanning order in v12 (10) is needed.

Writing \(n_j\) for the width of \(D_j\), invariance gives \(M_\lambda D_j=D_j B_{\lambda j}\) with \(B_{\lambda j}\) of size \(n_j\times n_j\) by choosing preimages columnwise.
Finitely many algebraic entries lie in one number field per target.
The real rank cutoffs only prescribe integer bounds and require no reduction.
Outside finitely many denominators any place above \(p\) gives a finite field \(k\) containing \(\mathbb F_p\).
The identities and upper rank bounds, including the bound for the residual identity, persist by polynomial identities and vanishing minors.
The decoder and its full output rank extend from \(\mathbb F_p\) to \(k\).
The selected field \(E\) now has degree \(e\le D\) over \(k(\mathbf U)\) in the free Witt slots, with all retained branches of the class defined at their rational labels over \(k\).

With \(d=\max(\{1\}\cup\{d_j\})\) and \(c=2DL+1\), the inverse Jacobian costs at most \(2L(D-1)+L+L+1=c\) by the two adjugates, basis monomials and inverse symbol.
For the [Witt lift](../../claims/Yin_C_G0928_v12.md#lift) the new slot matrix is the entrywise \(p^j\)-th power of the Jacobian since a change starting in slot \(j>0\) multiplies there by the other factor's base raised to \(p^j\).
The previous solutions cost at most \(dC_{j-1}p^j\), and inversion costs \(cp^j\).
This gives \(C_0=1,\ C_j=dC_{j-1}+c\).
Uniqueness gives the prescribed rational values and the inverse linear coordinate change has Witt ring degree one.
Under translation, the **Witt differences** of the dependent variables have no terms of increment weight below \(p^j\) in slot \(j\).
Indeed each term in the change of the equations contains an increment, and the unknown slot changes enter with the twisted Jacobian at the translated base, invertible at zero increment.
Induction by homogeneity gives the asserted lower bounds.
Thus the restriction \(G\) costs at most \(CC_{s-1}TP\) per entry and loses no index.
The same is true of \(GM_\lambda\) since \(GM_\lambda D_j=(GD_j)B_{\lambda j}\) and these matrices of scalars are constant.

Translations preserve the field factor by the fixed idempotents and compose by uniqueness of the formal solution.
Hence iterated extractions combine at the sum of their weights, with convolution on products.
For [v12 (6)](../../claims/Yin_C_G0928_v12.md#derivatives) the degree-\(q\) change of a dependent base costs at most \((d+c)(2q-1)\) for \(q\ge1\).
After solving the linear term, at least two lower increments contribute at most \((d+c)(2q-2)\), or a lone free increment costs zero, before adding \(d+c\).
The reciprocal series for \(\Delta\) costs at most \(1+cq\) and free translation is homogeneous.
The resulting extra cost through \(h=\rho TP/2\) is at most \(2(d+c)h\), giving exactly \(MTP\) with \(M=CC_{s-1}+(d+c)\rho\).

### Stabilization and the two row spaces

For a nonzero product \(GM_\lambda\) on this component, its derivative rows lie in the \(E\)-row space of \(M_\lambda\), of dimension \(t=\operatorname{rank}_k M_\lambda\).
The \(t\) transitions from \(V_0\) to \(V_t\) cannot all increase dimension since the initial dimension is positive.
Thus some \(b<t\) gives equality and \((b+1)P\le tP\le h\).
A zero product contributes only zero rows and values.
If \(\rho T<2\), all the maps would be zero, contradicting \(r\ge a>(1-\beta)a\).

The product and composition rules give stability through \(P\) even for \(E\)-linear combinations.
Restriction to pivot columns is injective on the stabilized span, so all positive derivatives through \(P\) of each normalized row vanish there and hence everywhere.
For a basis of \(v\) rows its normalized entries are quotients of \(v\)-row minors of cost at most \(vMTP\le rMTP\).
These quotients are used generically, without dividing by pivots at a label.

I checked both uses of the [v12 norm calculation](../../claims/Yin_C_G0928_v12.md#norm).
For expression bound \(R\), clearing by \(\Delta^{\lfloor R\rfloor}\) gives weight at most \(c\lfloor R\rfloor\).
The characteristic polynomial on the full algebra has weighted degree \(Dc\lfloor R\rfloor\) with the characteristic variable of weight \(c\lfloor R\rfloor\).
The monic factors are polynomial by primitivity, and their leading terms exhaust this bound.
Thus the norm of a nonzero component element after clearing is nonzero of weight at most \(ec\lfloor R\rfloor\).
The distinct roots lift over the algebraic closure at a labelled projection, so the component norm is a product of regular factors including that branch.
Clearing costs no index there.

For a quotient \(b_1/b_2\), clear both representatives by the same power of \(\Delta\).
The determinant of multiplication by \(Z\widehat b_2-\widehat b_1\) divided by the norm of \(\widehat b_2\) then gives the characteristic coefficients as ratios of that degree, with \(Z\) of weight zero.
The translated basis remains a basis by its constant term, so the positive derivatives through \(P\) of those coefficients also vanish.
For \(R=rMTP\) one has \(ec\lfloor R\rfloor<pP\) when \(p>DcrMT\).
Descending from the highest slot, ordinary changes at level \(j\) now test orders through \(p^{s-1-j}\).
Coprimality forces both polynomials of a reduced nonzero fraction with zero derivative to involve only \(p\)-th powers of that variable.
Iterating at the tested powers of \(p\) forces exponents divisible by \(p^{s-j}\), larger than the individual degree bound \(ec\lfloor R\rfloor/p^j\).
Consequently the characteristic coefficients belong to \(k\).
The labelled formal branch embeds \(E\) into \(\operatorname{Frac}(k[[\Xi]])\) by free translation and the specified simple root.
A quotient of series algebraic over \(k\) is a scalar over \(\bar k\) by splitting its polynomial, and comparison at a nonzero denominator coefficient puts it in \(k\).
This proves constancy over the required field.

Each stabilized space therefore has a constant basis and contains every later derivative by differentiating in that basis.
Adding these spaces gives \(EW\), spanned by actual rows through \(h\), with \(w=\dim_k W=\dim_E EW\le r\) regardless of overlaps or the number of maps.
Constant equations defining \(W\) put every expansion coefficient at the retained \(k\)-valued branches in \(W\).
Only the span \(W_i^0\) of the undifferentiated values at \(i\) is required to kill \(D_i\), which it does by the transported jets.
For \(R_i=I_r-\sum_\lambda M_\lambda\),
\[
 \dim_k(W_i^0S_i)
 \ge \operatorname{rank}\bigl(G(z_i)(I_r-R_i)S_i\bigr)
 \ge a-\operatorname{rank}R_i\ge\beta a .
\]
This proves (7) and \(w>0\) without asserting that \(WD_i=0\).

### The common minor, projection and rational ranks

Select \(w\) independent actual rows over \(E\) and a nonzero minor \(F\) of size \(w\).
At an earlier retained \(j\), a derivative of weight at most \(h\) followed by extraction through \(h\) uses weight at most \(2h=\rho TP\).
Thus the truncated rows have all coefficients in \(W\cap\ker_{\rm left}D_j\), of dimension \(w-b_j\) for \(b_j=\dim_k WD_j\).
Restriction to the chosen columns cannot increase this dimension, even over the fraction field of series.
By multilinearity any term with fewer than \(b_j\) remainder rows vanishes.
Each remainder has index greater than \(h\), giving index at least \(b_jh\) also for \(b_j=0\).

Put \(m=\lfloor40A_0/(\beta\zeta)\rfloor+1\).
The expression cost \(wMTP\) gives norm weight at most \(DcrMTP\).
For \(b_j\ge\beta a/(2m)\) its index is at least \(\beta a\rho TP/(4m)\).
Projecting **coefficients** onto one nonzero component in an \(\mathbb F_p\)-basis of \(k\) preserves the upper degree and lower index bounds because the projected rational Witt labels and translation laws are over \(\mathbb F_p\).
No multiplicativity of that projection is required.
The two scales for [v12 (2)](../../claims/Yin_C_G0928_v12.md#projection) are \(DcrMT\) and \(\beta a\rho T/(4m)\), fixed before \(p\), with ratio at most \(4mA_0DcM/(\beta\rho)\).

In that projection estimate at length at least two, let \(A,\delta\) be the current scales and \(b\le A<p\) the last-slot degree.
The penultimate derivation \(\partial_x-x^{p-1}\partial_Y\) has \(p\)-th iterate \(\partial_Y\) by evaluation on generators.
A first dependence among its iterates through \(b\) would give a stable span containing \(b+1\) independent ordinary \(Y\)-derivatives of distinct degrees.
The coefficient determinant survives triangular translation in \(Y\).
For \(b/p\le\delta/2\), the first \(n=\min(b+1,1+\lfloor\delta/4\rfloor)\) columns each retain index at least \(\delta P/4\).
The resulting ratio is at most \(4(b+1)A/(n\delta)\le32\max(1,A/\delta)^2\), using \(b+1\le2A\) when \(n<b+1\).
After \(\ell\) removals, raising to \(\lceil2\ell/\delta\rceil\) with the updated scales and separating exponents modulo \(p\) loses at most \(\ell(P-1)\) in index before taking a Frobenius root.
Indeed the translated monomials remain a basis modulo the individual increment \(p\)-th powers by triangularity, with that maximum surviving weight.
At least half the powered index bound survives, so the ratio at most doubles.
The \(s-1\) rounds, each with \(\ell\) updates \(x\mapsto32x^2\) followed by doubling, have finitely many intermediate last-slot degree choices.
At length one the power \(\lceil\ell p/\delta\rceil\) gives index exceeding \(\ell(p-1)\) and a nonzero extracted polynomial vanishing at the bases with degree at most \(\ell A/\delta+A/p\).
This verifies the final ceiling \(\lceil\ell x+1\rceil\) in \(\mathcal B\), including \(s=1\), and hence \(B\) in (8) starting at \(\max(1,4mA_0DcM/(\beta\rho))\).

For each target there are finitely many exceptional subsets, so one persists on an unbounded set of its primes.
A full column minor for evaluation of ordinary monomials through degree \(B\) over \(\mathbb Q\) would persist there, contradicting the nonzero polynomial modulo \(p\).
Thus one rational polynomial suffices, possibly \(1\) for the empty set.
It may also vanish at nonexceptional labels.
Take any sublist of at most \(m\) members in the class ending at \(i\) whose earlier projections avoid this polynomial.
Intersecting \(W_i^0\) with the earlier kernels loses at most \(\sum b_j<\beta a/2\) dimensions since each of at most \(m-1\) earlier indices has \(b_j<\beta a/(2m)\) on that set of primes.
The dimension of the image under \(S_i\) drops by at most this codimension.
The two original ranks therefore give \(c_i\ge\beta a/2\) over \(\mathbb Q\), without descending \(W\) or any basis.

### Selection and descent

At each step select the latest remaining target and remove it and the earlier members on its polynomial.
If this gives \(m\) selections in a class, reverse the first \(m\) selections.
In the original order every selected target then has only earlier selections avoiding its polynomial, so each successive gain has the preceding lower bound.
This forces \(m\le40r/(\beta\zeta a)\le40A_0/(\beta\zeta)\), contradicting the floor plus one in (8).
Each of the at most \(m-1\) selections contributes a polynomial of degree at most \(B\) and an affine linear factor through itself.
Their nonzero product of degree at most \(B_*=(m-1)(B+1)\) covers the **whole** class, including selected targets.

At \(\ell=1\) distinct projections give at most \(B_*\) points per class.
For \(\ell>1\) the [v12 construction](../../claims/Yin_C_G0928_v12.md#next-cover) applies to any such nonempty class.
A direction avoiding the first nonzero homogeneous Taylor parts gives multiplicities from 1 to \(B_*\).
Differentiating one order less gives simple zeros, each on one simple rational irreducible factor, hence at most \(B_*^2\) groups.
For a group factor \(F_0\) and a labelled point \(u\), substituting \(U=u+tV\) with indeterminate \(V\) is invertible after adjoining \(t,t^{-1}\).
Localizing further over \(\mathbb Q(V)\) keeps \(F_0\) prime or makes it a unit, with no common factor with \(\Delta\) since \(\Delta(u)\ne0\).
The omitted root at \(t=0\) is simple by the gradient, and characteristic zero gives squarefreeness away from it.
The coprimality identities, top degree and distinct projections persist for a rational direction avoiding finitely many proper conditions.
Prepending the monic equation of degree \(1\le d'\le B_*\) then gives \(d'D\) simple points over each new projection.
Each child restricts the original data anew after fixing the rational cover.
The class factor \(D\) gives exactly \(DB_*\) at the base and \(DB_*^2\max_{d'}N(\ell-1,(d',\mathbf d))\) otherwise.
The empty cover has \(D=d=c=1,L=0\).
The depth is at most \(f-1\) below it.
Restoring the multiplicity factor proves (4) with only the seven fixed parameters, allowing list-dependent prime thresholds and unrestricted rational label heights.

### Multiplicities and the exact reduction to indecomposables

For a completely reducible action over \(\overline{\mathbb Q}\) preserving every \(U_j\) in the prefix, a maximal subsum of the simple summands disjoint from \(U_j\) complements it.
Indeed any simple summand outside their combined span would meet it trivially and enlarge the subsum.
Projection to \(U_j\) along this stable complement is equivariant.
On a copy of \(V_\gamma\) its components into nonisomorphic simples vanish, and the components into like copies are scalars by the kernel, image and eigenvalue arguments.
Each nonzero image is \(V_\gamma\) tensored with a line, so summing gives \(V_\gamma\otimes L_{j,\gamma}\) in that isotypic component.
A fixed basis of each **simple** factor thus splits every \(U_j\) simultaneously into intersections with the spaces \(\overline{\mathbb Q}v\otimes L_\gamma\).
Each ambient block has dimension \(\dim L_\gamma\), irrespective of \(\dim V_\gamma\), so the stated multiplicity bound gives (5).
The resulting projections need only preserve the subspaces.
They need not commute with the group or act on decoder outputs.
For finite groups division by the group order is valid here, and averaging a projection fixes the stable subspace pointwise with image in it.

I interpret the requested atomic reduction as the test on indecomposable summands of the simultaneous inclusion diagram \(U_j\hookrightarrow V\) for the actual prefix.
A direct splitting of that diagram splits \(V\) and each \(U_j\) by intersections, since the arrows are inclusions and the component projections preserve \(U_j\).
Conversely (5) gives such a splitting, and its projections satisfy (3) with \(\beta=1\).
Every nonzero summand has positive central dimension, so successive proper splittings terminate.

Take any indecomposable summand with centre \(X\) of dimension \(n>\rho T/2\), inclusion \(\iota\) and projection \(\pi\).
Each compression \(A=\pi M_\lambda\iota\) preserves the induced subspaces and has rank at most \(\rho T/2<n\), even if \(M_\lambda\) mixes summands.
Take one power \(q\) large enough for stabilization on the centre and on all these subspaces.
On each, \(A^q\) is bijective on its stabilized image, giving complementary kernel and image by rank-nullity.
The splittings respect the inclusions, and the central kernel is nonzero.
Indecomposability forces zero image, hence nilpotence.
Each compressed trace vanishes, while an exact sum would compress to \(I_X\) of trace \(n\ne0\) in characteristic zero.
This argument uses linearity of compression and trace without assuming that a sum of nilpotents is nilpotent.
Thus for \(\beta=1\) the identity sum is possible exactly when all final central dimensions are at most the cutoff, equality allowed.
No uniqueness theorem for the splitting is necessary.
Individual label splittings or maps on a quotient alone do not supply this condition.
The fixed text invokes no separate atomic reduction theorem.

As a check of the partial-rank limitation, take \(f=s=C=\rho=\zeta=1,\ T=2,\ a=4,\ r=10,\ A_0=3,\ \beta=1/2\), four zero labels and \(H_j=2^{j+2}\) for \(1\le j\le4\).
Write \(N_j=2^{3H_j}\).
For the first three labels take the first probe to have first column \(e_1,e_2,e_1+e_2\), respectively, and remaining columns zero, and the second probe to be \(N_j\) times the first.
At label four take \([e_3,\ldots,e_6]\) and \(N_4[e_7,\ldots,e_{10}]\).
Here \(\log 10<4\) and \(2H_j<\log N_j<6H_j\), with sum of local minima \(-\log N_j\).
The three distinct lines on the first plane make it indecomposable above cutoff one since a splitting into two lines could preserve at most two distinct lines there.
On the remaining eight coordinates the four difference columns together with \(e_7,\ldots,e_{10}\) give a basis.
Its line projections extended by zero on the first plane preserve all difference spaces and leave residual rank \(2=(1-\beta)a\).
At every odd prime the constant row block \([0_{4\times2},I_4,N_4^{-1}I_4]\) meets (2) at the fourth target.
Replacing the second probe at label four by \(N_4\) times the first there forces every annihilating value to kill that first probe for all sufficiently large primes.
Thus a large summand alone implies neither recovery nor failure of the partial condition.

### Source completeness and limits

I checked [Web16](https://www-users.cse.umn.edu/~webb/RepBook/RepBookLatex.pdf), Peter Webb, 23 February 2016, Theorems 1.2.1 and 2.1.1 on printed pp. 6–7 and 14, including their proofs.
Lemma 1.2.3 on p. 8 also gives the maximal-subsum argument.
For an arbitrary group here the linear span of its image in \(\operatorname{End}(V)\) is a finite-dimensional unital algebra with the same invariant subspaces and intertwiners.
This meets the scalar clause of Schur's lemma over the algebraically closed field without extending Maschke's hypothesis to infinite groups.
I checked the finite quiver conventions and Fitting decomposition in [Kra10](https://arxiv.org/pdf/0804.1428#page=6), Henning Krause, arXiv:0804.1428v2, 31 August 2010, §§1.1–1.3 and Lemma 2.2.1 with proof on p. 6.
Both attributions match the arguments given locally.

I checked the [11 December 2026 Ope26l text](../literature/Ope26l/readme.md) at [§§2.1–2.3, pp. 9–12](../../literature/pdf/Ope26l.pdf#page=9) and [§3.3, Lemma 3.4, pp. 15–16](../../literature/pdf/Ope26l.pdf#page=15).
Theorem 2.1 places \(k\) before the dimension and aspect bounds and uses small integer labels, disjoint full-rank blocks over a number field, common certificate places, all-label differences and identity jets.
It supplies the model only.
The Witt conventions and the last-slot and Frobenius methods match the stated origins of the inputs.
The ratio bound and the new endomorphism argument have local proofs.
I found the source coverage adequate at these uses and did not review the external obstruction proof, tensor functionals or entire source works.

The [v19 comparison](../../claims/Yin_C_G0928_v19.md#limits) concerns small label heights after fixing \(f\) and the aspect bound.
The [v17 application](../../claims/Yin_C_G0928_v17.md#probe) uses independent combined columns and small excess without a simultaneous action.
Neither supplies a premise here.
This finding covers no later application, arbitrary rectangular families without (3), or completion of the [individual](../../tasks/Yin_T_G0001_v1.md#contract) or [joint](../../tasks/Yin_T_G0002_v1.md#contract) Lehmer problem.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [v20 Counting theorem](../../claims/Yin_C_G0928_v20.md#statement) | Entire claim (4), fixed parameters, unrestricted label heights, special case (5) and theorem scope. |
| [Finding](#finding) | [v20 Probes and targets](../../claims/Yin_C_G0928_v20.md#data) | All data and quantifiers of (1)–(5), rank cutoffs, prefix order, real thresholds and separate prime sets. |
| [Finding](#finding) | [v20 Integer determinant](../../claims/Yin_C_G0928_v20.md#charge) | Full proof of (6), the general integral tests, placewise replacement, repeated labels and descent of ranks. |
| [Finding](#finding) | [v20 Derivative spaces](../../claims/Yin_C_G0928_v20.md#component) | Fields, reduction witnesses, regular restrictions, all constants, separate stabilization, sum of spaces and (7). |
| [Finding](#finding) | [v20 Common minor](../../claims/Yin_C_G0928_v20.md#minor) | Truncation, rank loss, norm, coefficient projection, all constants of (8), exceptional sets and prefix gains. |
| [Finding](#finding) | [v20 Count](../../claims/Yin_C_G0928_v20.md#recursion) | Greedy selection, complete class polynomial, all children, terminal case, order of choices and (4). |
| [Finding](#finding) | [v20 Simultaneous decompositions](../../claims/Yin_C_G0928_v20.md#representations) | Multiplicity dimensions, scalar and averaging hypotheses, both directions for the exact identity, compression and nilpotence. |
| [Finding](#finding) | [v20 Scope](../../claims/Yin_C_G0928_v20.md#limits) | Partial rank, simultaneous versus individual invariance, comparisons, source use and boundaries of the conclusion. |
| [Finding](#finding) | [v4 Witt conventions](../../claims/Yin_C_G0928_v4.md#witt) | Integral ghost laws, homogeneity, integer map and truncation. |
| [Finding](#finding) | [v4 Index](../../claims/Yin_C_G0928_v4.md#derivatives) | Formal jets, real cutoff, convolution and composition (3). |
| [Finding](#finding) | [v4 Projection method](../../claims/Yin_C_G0928_v4.md#projection) | Pointwise consequence of (5) and dependence on the ratio. |
| [Finding](#finding) | [v4 Last-slot determinant](../../claims/Yin_C_G0928_v4.md#columns) | Derivation, independent rows, joint index from the low columns and ratio update. |
| [Finding](#finding) | [v4 Shortening](../../claims/Yin_C_G0928_v4.md#shortening) | Truncated bases, Frobenius powers, final ceiling and thresholds at the pointwise scope. |
| [Finding](#finding) | [v4 Rational coefficients](../../claims/Yin_C_G0928_v4.md#span) | Pivot normalization and rational descent used inside v12 (7). |
| [Finding](#finding) | [v11 Rank identity](../../claims/Yin_C_G0928_v11.md#ranks) | Increment on the difference kernel and persistence of both ranks. |
| [Finding](#finding) | [v11 Replacement](../../claims/Yin_C_G0928_v11.md#determinant) | Same minor under placewise alternatives and summation in (10), with the testing costs verified in v20. |
| [Finding](#finding) | [v12 Projection bound](../../claims/Yin_C_G0928_v12.md#projection) | Pointwise (2), its degree function, scales and prime order. |
| [Finding](#finding) | [v12 Cover](../../claims/Yin_C_G0928_v12.md#cover) | Triangular monic system (3), multiplication, full simple fibres and separating form. |
| [Finding](#finding) | [v12 Component classes](../../claims/Yin_C_G0928_v12.md#stable) | Rational factor, finite coefficient minor and prime stability. |
| [Finding](#finding) | [v12 Field factor](../../claims/Yin_C_G0928_v12.md#field) | Adjoining higher slots, localization and inverse Jacobian cost. |
| [Finding](#finding) | [v12 Constant extension](../../claims/Yin_C_G0928_v12.md#full-span) | Absolute irreducibility argument for the labelled factor only. |
| [Finding](#finding) | [v12 Restriction](../../claims/Yin_C_G0928_v12.md#lift) | Recursion (4), branch specialization, translations and minimum increment weights. |
| [Finding](#finding) | [v12 Extractions](../../claims/Yin_C_G0928_v12.md#derivatives) | Composition (5), regularity, branch embedding and expression bound (6). |
| [Finding](#finding) | [v12 Norm and constants](../../claims/Yin_C_G0928_v12.md#norm) | Degree after clearing, index on a branch and quotient test (7) over the finite residue field. |
| [Finding](#finding) | [v12 Row normalization](../../claims/Yin_C_G0928_v12.md#matrices) | Stability, normalized minors, constants and specialization applied separately to each product. |
| [Finding](#finding) | [v12 Next cover](../../claims/Yin_C_G0928_v12.md#next-cover) | Multiplicity and factor groups, rational directions, degree and simplicity of the entire new fibre. |
| [Finding](#finding) | [v18 Prefix convention](../../claims/Yin_C_G0928_v18.md#targets) | Rational labels, value rank and difference jets at each target's own primes. |
