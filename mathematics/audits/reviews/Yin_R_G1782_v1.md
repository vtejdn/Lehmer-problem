---
author: Yin
---
# Independent whole-proof review of the moving rectangular probes in C928 v21

<a id="finding"></a>
## Whole-proof finding

**All three assertions hold at the stated scope.**
I found no mathematical gap or unresolved premise in [Yin_C_G0928_v21](../../claims/Yin_C_G0928_v21.md#statement).
This finding supports adoption of (1)–(3), the rank dichotomy and the bound \(240\,N(f,())\) with the recursion of [v20](../../claims/Yin_C_G0928_v20.md#recursion).
The bound counts successful target indices, including repetitions, for a fixed list and fixed probes.
If the list is longer than this bound, at least one target must fail.
I make no Claim assessment or Task decision.

At `2026-12-13T14:02` UTC I reached this finding for Sheng Yin as an independent Codex reviewer outside proof development.
I reviewed all 167 lines of the working candidate, SHA-256 `660297B2AB7196F2F9E6FAD4F00E63E409AA16610265E7FE0ACDA6A8F1860B30`.
I received the fixed object and review instructions without proposer discussion or defenses.
I first examined the statement, proof, actual dependency arguments and the original comparison theorem and formed my findings before consulting the earlier findings listed below.
I checked the dependent argument in v20 through the count for the projections used here, independently of its assessment.
This is a mathematical proof review without proof-assistant verification.

### Powered coefficients and local estimates

The [measure convention](../../tasks/Yin_T_G0002_v1.md#contract) gives precisely \(\mu\) for monic integral \(F\), without degree normalization.
Clearing a least denominator \(\ell^J\) adds \(J\log\ell\) to this archimedean contribution.
The schedule exists even with increased lower bounds, since the admissible \(b_i\) include the unbounded progression \(6j+1\).
All powered coefficients are integral polynomials in the signed coefficients of \(F\) by symmetry in the full multiset of roots.
The coefficient of \(z^{d-1}\) is \(-T_b\) at power \(b\).
Collisions preserve these identities.
Both choices from the complete list are rational, and on integral input \(B_{il}\) is the leading one by the tie rule.

For \(p=2,3\) the coefficient map for powering by \(p\) has components \(x_j^p+pQ_j(x)\) with integral \(Q_j\), by reduction of elementary symmetric polynomials.
It fixes the first residue digit over \(\mathbb F_p\).
For a change divisible by \(p^u\) with \(u\ge1\), the linear term in the power gains a factor \(p\), higher terms contain \(p^{2u}\), and the change in \(pQ_j\) is divisible by \(p^{u+1}\).
This includes \(p=2,u=1\).
After the initial congruence and \(H_i-1\) further applications, the trace difference is divisible by \(p^{H_i}\), exactly [C911 v1 (3)](../../claims/Yin_C_G0911_v1.md#digits) at \(a=p^{H_i-1}\).
The positive representative has valuation in \([H_i,2H_i]\), including the top endpoint for the zero class.
For rational inputs the representative still has valuation at most \(2H_i\) whenever used, and the unaltered nonintegral difference has negative valuation.
Thus every scalar is nonzero and \(u_{il}^T\) survives in the upper block.

Write \(E_l=2^d\exp(s_lH_i\mu)\) at a fixed label.
Multiplying the coefficient one-norms of the linear factors bounds both \(|A_{il}|\) and \(|R_{il}|\) by \(E_l\).
For integral input the inner matrix of (1) has maximum modulus at most \(2E_l^T\).
The graph map retains the upper entries and adds at most two signed terms per lower entry by the column support of \(I_h\otimes W_{il}\).
Tensoring by the identity and including one block preserve the maximum.
Thus all entries are integral and the overhead at infinity satisfies
\[
 Td\log2+\log4\le T(d+2)\log2\le 0.01TH_i
\]
since \(H_i\ge1000(d+1)\).
At a finite prime the graph cannot raise the maximum, and before the scalar it is exactly one by integrality and the retained one.
These are maximum entry norms throughout, so neither the number of copies nor the dimension of the exterior power contributes an extra factor.

Using \(0.69<\log2<0.70\) and \(1.09<\log3<1.10\), the worst upper bound at infinity divided by \(TH_i\) is at most \(8/6+2\log3+0.01<3.6<15/4\).
The bounds on the logarithms follow, for example, by summing \(2\sum_{j=0}^4 x^{2j+1}/(2j+1)\) at \(x=1/3,1/2\) and bounding the tail by \(2x^{11}/(11(1-x^2))\).
The distinguished probe costs at most \(6\mu+0.01\) in these units.
At the two selected primes the contributions sum to at most \(-\log6\), and every other selected finite term is zero.
The minimum can only decrease this sum.
Since \(1.01-\log6<-5/8\), both parts of (2) hold at \(\mu=1/6\) and throughout the interval, with \(\mathcal H_i=5H_i/4\).

### The rational control and rank

The coefficient maximum in a local splitting field is multiplicative, since dividing each polynomial by a coefficient of largest modulus gives a nonzero reduction and the product stays nonzero over the residue field.
The product of the linear-factor maxima for \(F_{[b]}\) is therefore the \(b\)-th power of that for \(F\).
With the single denominator prime, the maximum for \(F\) at \(\ell\) is \(\ell^J\) and it is one elsewhere finite.
Only powers of \(\ell\) can be reduced coefficient denominators after powering, so the coefficient selected for \(B_{il}\) has \(|B_{il}|_\ell=\ell^{Js_lH_i}\).
Its pure \(T\)-th power in the upper block suffices regardless of any cancellation in the lower right entry of the \(2\times2\) matrix.

Before the scalar the selected logarithm at \(\ell\) is at least \(Js_{l(\ell)}TH_i\log\ell\), with \(s_{l(\ell)}=7,8,6\) for \(\ell=2,3,\ell\ge5\), respectively.
At all other finite primes the inner maximum is one.
Subtracting \(T\sum_{p\in\{2,3\}}v_p(u_{ip})\log p\) charges each selected scalar once, including when \(\ell\) is selected for its own alternative.
The distinguished upper entry gives a nonnegative archimedean term.
Thus (3) follows with coefficient at least \(6\log2-2\log6=\log(16/9)>0\).
It requires no smallness of \(\mu\) and pertains only to the prescribed choices.
I draw no lower bound for the sum of the placewise minima from (3).

A torsion root of order \(m\) has monic integral minimal polynomial of degree at most \(d\), even on rational input.
Its nonzero reduction at \(p=2,3\) generates a field of size \(p^b\) for some \(b\le d\).
The part of \(m\) prime to \(p\) survives, since a nontrivial root of order prime to \(p\) reducing to one would have a vanishing geometric sum reducing to a unit.
Thus the two surviving parts divide factors in \(L_d\), and their least common multiple is \(m\).
Consequently a torsion root forces every \(R_{il}\) to vanish, while any vanishing would itself give a torsion root.
The determinant \(u_{il}^{2T}R_{il}^T\) and nonzero upper left entry give rank two or one for \(W_{il}\).
The graph inclusion has a left inverse, and the two identity factors multiply rank by \(h\nu\).
This gives \(a\) or \(a/2\), including for a cyclotomic multiple with its new degree and schedule.
An odd multiplicity of \(z-1\) in the cyclotomic multiplier reverses the reciprocal sign without changing this argument.
On torsion inputs even the target value cannot have rank \(a\) at any certificate prime, by vanishing of the maximal minors.

### Simultaneous projections and the target conditions

Let \(K_{il}\) be \(J_{il}\) included in the block labelled \(l\) among the three blocks of \(4h\) rows.
In the stipulated order
\[
 S_{il}=K_{il}\otimes I_V,\qquad
 D_i=[K_{i0}-K_{i2}\ \ K_{i0}-K_{i3}]\otimes I_V.
\]
Thus \(U_i\) is the image of the bracket tensored with \(V\), also after extension to \(\overline{\mathbb Q}\).
For full rank the individual block images are graphs of the freely varying \(L_{il}\), tensored with \(V\).
The factorization of \(D_i\) survives even for singular blocks.
It implies invariance under the stated exterior action and in fact under every endomorphism of the last factor.

For a wedge coordinate projection \(\pi\), put \(M_\pi=I_{12h}\otimes\pi\).
Then \(M_\pi D_j=D_j(I_{4h}\otimes\pi)\) for every \(j\).
These integral identities survive over every \(\mathbb F_p\).
The projections sum to \(I_r\) and each has rank \(12h\le\rho T/2\), so v20 (3) holds with \(\beta=1\) on every prefix.
They need not commute with the exterior action.
No irreducibility, semisimplicity, decomposition of a modular representation, or equivariance of the decoder is required.
The representation criteria in v20 supply no extra premise.

At \(T\ge24/\rho\) we have \(1\le h\le T/24,\ n\ge4,\ 1\le q<n\) and \(\nu\le2^n\le T\).
Hence \(a=2h\nu,\ r=12h\nu=6a\le T^2/2\).
Since \(\mathcal H_1\ge16\) and \(\log T\le T\), we have \(\log r\le2\log T\le T\mathcal H_1/8\).
The height ratios are at least \(100m_*\ge2\).
Together with (2) these verify v20 (1) with \(A_0=6,\ \zeta=1/2\), including the size condition.
In [v17](../../claims/Yin_C_G0928_v17.md#probe), \(b=3\) and \(r=(b+\delta)a\) would force \(\delta=3\), exceeding \(\kappa_0\le\zeta/32\).

Fix \(f,s\ge1\) integral, \(C\ge1\) and \(0<\rho\le1\).
The matrices fixed before the primes are the input matrices and projections.
For each counted \(i\) and arbitrarily large primes for that \(i\), the \(a\times r\) decoder \(G_i\) may vary with \(p\).
Its formal entries have weighted degree at most \(CTP\), \(P=p^{s-1}\), with slot weights \(p^j\).
The index condition kills all coefficients of \(G_iD_j\) through weight \(\rho TP\) at \(z_j\) for \(j\le i\), including the endpoint if integral.
Recovery requires only \(\operatorname{rank}(G_i(z_i)S_{i0})=a\) at the target.
Rational labels away from denominators use the integer map modulo \(p^s\), whereas matrix entries reduce modulo \(p\).
In v4 the integral ghost recursion follows from the one-digit gain on taking \(p\)-th powers, and multiplication by \(p\) shifts slotwise \(p\)-th powers.
This gives the integer isomorphism by the order of the unit and cardinality.
Length one gives ordinary translation.

### Verification of the v20 count at these parameters

On any ordered sublist the constant-row gain \(c_i\) is the rank increase from adding the equations of \(S_{i0}^{\mathsf T}\) to the stacked \(D_j^{\mathsf T}\) through \(i\).
Equivalently it is the dimension of the output on their common difference kernel, by rank-nullity.
Both ranks persist at all sufficiently large primes by maximal minors.
Keep \(e_j\) new independent difference equations at \(j\) and append the \(c_i\) independent outputs only for the current minor.
Replacing those outputs by one alternative adds combinations of retained equations, including those from \(i\), even after restricting to the chosen columns.
Thus each place can minimize on the same nonzero integer determinant.

Finite-place bounds use the integral replacement rows.
At infinity row lengths cost at most an extra \(\frac12\log r\le\zeta T\mathcal H_i/8\), within the allowance \(\zeta T\mathcal H_i/2\).
Each difference costs at most \((3+\zeta/2)T\mathcal H_j+\log2\le5T\mathcal H_j\).
Orthogonalizing the rows and using the product formula gives
\[
 (\zeta/2)c_i\le5\sum_{j\le i}e_j\mathcal H_j/\mathcal H_i,\qquad
 \sum_i c_i\le(20/\zeta)r=40r=240a
\]
since the ratio sum for each \(j\) is at most two and \(\sum e_j\le r\).
On counted repetitions of a tuple, the value at each target kills all retained prefix differences and gives full output, hence \(c_i=a\) by rank persistence.
This costs at most 240 occurrences per tuple.
Keep one counted occurrence per tuple in order.
Empty sublists need no estimate.

For the remaining distinct labels I checked the following steps of v20 against the indicated v12 arguments.
Use \(\ell\) for the free dimension here, \(D=\prod d_j,\ L=\sum(d_j-1),\ d_{\max}=\max(\{1\}\cup\{d_j\})\) for a cover and \(c=2DL+1\).
Monic division without degree increase gives the \(D\) basis monomials.
The shifts between input and output degrees cancel in determinants, so the determinant \(\Delta\) of multiplication by the Jacobian determinant has degree at most \(DL\).
It is a unit at the labelled fibres by full simplicity.
A separating linear form has a monic characteristic polynomial of total degree \(D\), with powers giving a basis on those fibres and hence generically.
Primitivity and additivity of total degree make each monic factor's total degree equal its degree in the last variable.
This gives at most \(D\) classes of rational labels.

For a factor of degree \(e\) through a label, lifting that simple rational root to a series requires only finitely many denominator primes.
The monomials of total degree below \(e\) evaluated on the series are independent by irreducibility over the rational function field.
A finite coefficient minor preserves independence at every sufficiently large prime and after extension of constants.
A proper factor vanishing on the series would contradict that independence.
Hence the labelled field component persists, also on adjoining independent higher slots.
Here the projection witnesses already lie over the prime field.
In v20's extension-field formulation a nonzero coefficient component of the final norm polynomial preserves the index bounds because translation by the projected rational labels is defined over \(\mathbb F_p\).

The two adjugates, basis monomials and inverse symbol bound the inverse Jacobian by \(2L(D-1)+L+L+1=c\).
The level-\(j\) unknowns in the Witt equations enter with the entrywise \(p^j\)-th power of the Jacobian by the product ghost law.
Thus \(C_0=1,\ C_j=d_{\max}C_{j-1}+c\) bound the lift in units \(p^j\).
Uniqueness gives the prescribed values.
In the translated equations every term of the difference has an increment.
Induction by homogeneity gives minimum weight \(p^j\) for the dependent **Witt differences** at level \(j\), since the twisted Jacobian at the translated base has an invertible constant term.
Restriction therefore preserves the index lower bounds, including after the inverse linear coordinate change.

Translation fixes component idempotents and composes by uniqueness of the lifts.
Extraction weights add under composition, and products obey convolution.
At positive base order \(b\) the change of a dependent coordinate costs at most \((d_{\max}+c)(2b-1)\) by solving the linear term and using at least two lower increments or a single free increment.
The reciprocal series for \(\Delta\) costs at most \(1+cb\).
Thus extraction through weight \(u=\rho TP/2\) costs at most \(2(d_{\max}+c)u\) extra.
The restricted entries of \(G_iM_\pi\) through this order have expression bound \(MTP\) for \(M=CC_{s-1}+(d_{\max}+c)\rho\).

For each nonzero restricted product the derivative spans through \(bP\) start in positive dimension and have dimension at most \(t=12h\).
They stabilize for one step at some \(b<t\), with \((b+1)P\le u\).
Composition and convolution give closure through weight \(P\) even on combinations over the component field.
Normalize a basis on pivot columns there.
Positive derivatives through \(P\) belong to the span and vanish on the pivots, hence vanish identically.
The normalized entries are quotients of minors with numerator and denominator of bound \(rMTP\).
This normalization requires no division at the labels.

For bound \(R\), clearing by \(\Delta^{\lfloor R\rfloor}\) gives weight at most \(c\lfloor R\rfloor\).
The full multiplication characteristic polynomial factors into monic polynomial factors, whose leading terms exhaust its weight bound by the same basis shifts.
Thus a nonzero component element has nonzero cleared norm of weight at most \(ec\lfloor R\rfloor\).
Lifting all distinct roots at a labelled fibre exhibits the norm as a product of regular branches including the specified one, so clearing and taking the norm preserve a lower index bound there.

Applying this determinant to a scalar parameter times the denominator minus the numerator bounds the characteristic coefficients of a quotient by ratios of the same degree bound.
The translated basis remains a basis, so the positive derivatives of those coefficients also vanish through weight \(P\).
For \(R=rMTP\), the strict bound \(ec\lfloor R\rfloor<pP\) holds once \(p>DcrMT\).
Descending from the last slot, pure changes at level \(j\) test ordinary orders through \(p^{s-1-j}\).
A reduced nonzero fraction with zero derivative has numerator and denominator in the \(p\)-th power of that variable by coprimality.
Iteration at orders \(p,p^2,\ldots,p^{s-1-j}\) forces exponents divisible by \(p^{s-j}\), exceeding the individual degree bound \(ec\lfloor R\rfloor/p^j\).
The characteristic coefficients are therefore constant.
The labelled branch embeds the component into the fraction field of series over \(\mathbb F_p\).
An algebraic constant there belongs to \(\mathbb F_p\) by splitting its polynomial and comparing a nonzero denominator coefficient.
This proves the required constancy in v12 (7).

The stabilized spaces consequently have constant bases and contain all later derivatives.
Zero products add nothing.
Their sum is the extension of a constant space \(W\) of dimension \(w\le r\), spanned over the component field by actual derivative rows through \(u\).
Constant equations put every regular expansion coefficient in \(W\).
At the target the span \(W_i^0\) of the undifferentiated projected values kills \(D_i\) and has output dimension \(a\), since the projections preserve differences and sum to the identity.
This gives \(w>0\) without requiring \(WD_i=0\).

Choose one nonzero minor on \(w\) independent actual rows of the stack.
At an earlier \(j\), extracting through \(u\) and then expanding through \(u\) uses at most \(2u=\rho TP\).
All truncated rows have coefficients in \(W\cap\ker_{\rm left}D_j\), of dimension \(w-b_j\) with \(b_j=\dim WD_j\).
Restriction to the chosen columns cannot increase this dimension.
Each surviving determinant term needs at least \(b_j\) remainder rows, giving index at least \(b_ju\).
The common minor costs at most \(wMTP\), regardless of the number of projections.

Here \(m=\lfloor40A_0/(\beta\zeta)\rfloor+1=481\).
At \(b_j\ge a/(2m)\) the cleared norm has index at least \(a\rho TP/(4m)\) and degree at most \(DcrMTP\).
The ratio of the two bounds is \(4m(r/a)DcM/\rho=11544DcM/\rho\).
For [v12 (2)](../../claims/Yin_C_G0928_v12.md#projection) use the two fixed scales \(DcrMT,\ a\rho T/(4m)\) before \(p\) varies.
Only the ratio enters the degree bound \(B=\mathcal B(\ell,s,\max(1,11544DcM/\rho))\).

In that estimate, with current scales \(A,\delta\) and last degree \(b\le A<p\), the penultimate derivation \(\partial_x-x^{p-1}\partial_Y\) has \(p\)-th iterate \(\partial_Y\) by evaluation on generators.
A dependence among its iterates through \(b\) would give a stable span containing \(b+1\) independent \(Y\)-derivatives of distinct degrees.
Translation in \(Y\) preserves the nonzero coefficient determinant by triangularity.
Entry \((i,j)\) costs \((i/p+j)P\) in index by composition, with \(0\le i,j\le b\).
For \(b/p\le\delta/2\), the first \(n_0=\min(b+1,1+\lfloor\delta/4\rfloor)\) columns each retain index at least \(\delta P/4\).
The new ratio is at most \(4(b+1)A/(n_0\delta)\le32\max(1,A/\delta)^2\), using \(b+1\le2A\) if \(n_0<b+1\).

After \(\ell\) removals, raise the polynomial to \(\lceil2\ell/\delta\rceil\) with the updated scales and separate exponents modulo \(p\).
The translated monomials form a basis modulo the individual increment \(p\)-th powers by triangularity and Frobenius.
The maximum surviving weight \(\ell(P-1)\) costs at most half the powered index bound.
Taking a nonzero Frobenius component and its root therefore at most doubles the ratio at scale \(P/p\).
After \(s-1\) such rounds the length-one power \(\lceil\ell p/\delta\rceil\) gives index exceeding \(\ell(p-1)\) and a nonzero extracted polynomial vanishing at the bases with degree at most \(\ell A/\delta+A/p\).
This gives the final ceiling \(\lceil\ell x+1\rceil\) for the updated ratio bound \(x\), including \(s=1\) initially.
Only finitely many intermediate integer degrees occur for the given fixed scales.

For each target one exceptional subset recurs on an unbounded set of its primes.
A full column minor of evaluation through degree \(B\) on those free projections over \(\mathbb Q\) would survive for all sufficiently large primes, so a nonzero rational polynomial of degree at most \(B\) vanishes there.
For an empty subset take the constant polynomial \(1\).
On a prefix of at most \(m\) members ending at the target, with earlier members avoiding this polynomial, their kernels cost \(W_i^0\) codimension at most \(\sum b_j<a/2\).
The output loses at most that dimension.
Persistence of the original two ranks gives \(c_i\ge a/2\) over \(\mathbb Q\), without lifting a decoder or descending \(W\).

Choosing the latest remaining target and removing it and all earlier zeros cannot yield 481 selections.
In reverse selection order each successive prefix would give the gain just proved, contradicting \(481a/2>240a\).
The product of the exceptional polynomials and one affine linear factor through each selected target covers the entire class with degree at most \(B_*=480(B+1)\).
This inclusion of the selected points explains why v20 needs no extra summand for a last target.

With one free variable the bound is \(DB_*\) by distinctness.
Otherwise grouping by directional multiplicity and the unique factor through a simple zero of the derivative one order lower gives at most \(B_*^2\) groups per class.
For a group factor and point \(u_i\), the substitution \(U=u_i+tV\) is invertible with \(t\) inverted.
Localizing over \(\mathbb Q(V)\) retains a prime factor or a unit, coprime to the old \(\Delta\) since \(\Delta(u_i)\ne0\).
The omitted zero at \(t=0\) is simple by the gradient, and characteristic zero gives squarefreeness away from it.
The coprimality identities, leading degree and distinct projections persist for a rational direction avoiding finitely many proper conditions.
Thus a prepended monic equation of degree \(1\le d'\le B_*\) yields \(d'D\) simple points over every new projection.
The bound is \(DB_*^2\max_{d'}N(\ell-1,(d',\mathbf d))\), restricting the original data anew at each child.
The empty cover starts with \(D=c=d_{\max}=1,\ L=0\).
Restoring repetitions gives \(240\,N(f,())\) depending only on \(f,s,C,\rho\).
Large-prime thresholds can depend on the fixed sizes, list and covers.
The proof never requires a prime common to different targets and never interchanges a limit in \(p\) with one in \(T\) or \(d\).

### Comparisons, source completeness and limits

I checked [Ope26l, 11 December 2026](../literature/Ope26l/readme.md) directly at [Theorem 2.1, pp. 9–10](../../literature/pdf/Ope26l.pdf#page=9).
For the comparison take \(s\ge2,\ b_0=3,\ T_0=1,\ C_*=C,\rho,\zeta=1/2\) before \(k\), then the tuple bound \(f=1+12(4k+1)\) and aspect bound six.
On the integral range of part 1, each of \(A,B,R,u\) at each alternative has modulus at most \(e^{4H_i}\), since \(d\log2+8H_i/6<4H_i\) and \(2\log3<4\).
With \(b=\lceil e^{H_i/k}\rceil\), the inclusive bound \(b^{4k}\) needs at most \(4k+1\) digits using a common sign per entry.
Including the base itself costs one more coordinate per tuple.
For \(H_1/k\ge\log2\), all coordinates have modulus at most \(b\le e^{2H_i/k}\le e^{2\mathcal H_i/k}\).
Thus the length can exceed the bound of part 3 after \(k,f\) are fixed.
The schedule can also accommodate any prescribed minimum height and spacing, using a prefix for any shorter prescribed length.
The labels precede \(T\) in this example, and the graph maps precede the certificate primes.

Over \(\mathbb Q(\mathrm i)\) rational entries have the same normalized sums since the weights above each rational place total one.
For torsion-free input the three disjoint blocks are full column rank and \(r\le T^2/2\) for every sufficiently large \(T\).
The source requires this full rank, which fails with torsion.
Its (2.2) requires common unramified degree-one certificate places, differences on the whole list and a target identity jet.
These conditions imply the prefix and value requirements here.
No converse, certificate construction or use of the external impossibility proof enters the count.
I also checked the Witt conventions around [Lemma 2.2, pp. 10–12](../../literature/pdf/Ope26l.pdf#page=10) and the determinant and Frobenius method of [Lemma 3.4, pp. 15–16](../../literature/pdf/Ope26l.pdf#page=15).
The uniform ratio estimate and the implicit restrictions have local proofs.

For the power congruence I checked [Mazur and Petrenko, Theorem 1.1 and §2, pp. 184–187](../../literature/pdf/MP10.pdf#page=2).
Part (ii) applies to the integral companion matrix at exponent parameter \(H_i\), and Corollary 2.2, Theorem 2.5 and Proposition 2.6 give the coefficient operation and digit gain used above.
For multiplicativity I checked [Faber, Part I, arXiv:1102.1432v4, §§2.1–2.2.1, pp. 4–5](../../literature/pdf/Fab13b.pdf#page=5).
Over \(\mathbb C_\ell\) the unit disk supremum equals the coefficient maximum since a nonzero normalized reduction cannot vanish on the entire infinite residue field.
These identify locally justified steps.
I used [R1679](Yin_R_G1679_v1.md#finding) for its source checks of The26b, revision `ed88ff78`, Tags 0BC1, 04GM and 0BD2 on polynomial unique factorization over fields, simple-root lifting over complete local rings and multiplication determinants with base change.
For symmetric polynomials I used [R1680](Yin_R_G1680_v1.md#finding) at [Symmetric polynomials, Theorem 1.1(a), p. 1](https://www2.math.upenn.edu/~chai/notes_clc_courses/course_notes_ugrad/symm_polynomials.pdf#page=1) over \(\mathbb Z\) and the prime field.
For the determinant bound I used the source identification there and in [R1613](Yin_R_G1613_v1.md#finding), [Lin and Sinnamon, §1, (1), p. 1](https://arxiv.org/pdf/2007.13155v1#page=1) for Hadamard's inequality on the positive definite Gram matrix of a nonsingular minor.
I found the source coverage adequate at these uses.
I did not re-audit entire source proofs or any associated code.

After the independent checks I compared [R1781](Yin_R_G1781_v1.md#finding) with the 290-line v20 input, SHA-256 `652E3F2874F1B9D3888DDDB4B88F6B15DDCFBA83843A9E21798FE24405247493`.
The findings agree at the invoked interfaces.
I verified that the first 19,443 bytes still have that digest after the [v20 assessment](../../claims/Yin_C_G0928_v20.md#decision-endomorphisms-preserving-differences) was appended.
The pre-assessment texts of v4, v11, v12, v17 and v18 with one terminal line break reproduce the digests in [R1674](Yin_R_G1674_v1.md#finding), [R1671](Yin_R_G1671_v1.md#finding), [R1679](Yin_R_G1679_v1.md#finding), [R1680](Yin_R_G1680_v1.md#finding) and [R1681](Yin_R_G1681_v1.md#finding), respectively.
I also reproduced [R1672's digest](Yin_R_G1672_v1.md#finding) on the 19,871 bytes of the v2 mathematical text with one terminal line break and only the two standalone bold definition labels omitted as explained in [v2](../../claims/Yin_C_G0928_v2.md#assessment-history).
The checks here concern the specified arguments in their present texts.
No earlier finding covers the new application by itself.

The warning about mixing concerns changes that break the common tensor factor.
A common invertible change on the last factor across all alternatives at one label preserves \(U_i'\otimes V\), even if it varies by label.
To test a change affecting only one alternative, take \(F=z+1,\ \rho=1,\ T=24,\ L_{il}=0\).
Here \(L_1=2\), so all powered polynomials used for \(W_{il}\) are \(z-1\).
The three maps before the wedge factor are nonzero scalar multiples of the same rank-one map within their blocks.
Replace the identity in the second alternative at one label by a swap of two wedge basis vectors \(v_1,v_2\).
Apply the first difference to \(e_1\otimes v_1\) and project onto the \(v_1\) coordinate.
This leaves just a nonzero vector in the first block.
Such a vector cannot lie in the modified difference image, since zero in the second and third blocks forces both contributing inputs into the common kernel.
This illustrates possible failure of the displayed projections outside (1) without excluding other decompositions.
The result gives no transport error estimate, tensor recovery, general obstruction for all representations or decision of the [unrestricted Lehmer problem](../../tasks/Yin_T_G0001_v1.md#contract).

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Moving probes](../../claims/Yin_C_G0928_v21.md#statement) | Whole statement, hypotheses, claims 1–3, uniformity and precise obstruction. |
| [Finding](#finding) | [Power data](../../claims/Yin_C_G0928_v21.md#data) | Monic measure, coefficient choices, schedule, exponents, both branches and nonzero scalars. |
| [Finding](#finding) | [Matrices](../../claims/Yin_C_G0928_v21.md#blocks) | All of (1), dimensions, places and the exact conclusions (2)–(3) and part 3. |
| [Finding](#finding) | [Integral estimates](../../claims/Yin_C_G0928_v21.md#height) | Maximum norms, integrality, trace valuations, endpoints, height scaling and all constants of (2). |
| [Finding](#finding) | [Denominator and torsion](../../claims/Yin_C_G0928_v21.md#controls) | Complete proof of (3), exceptional primes, prescribed choices, torsion divisibility and both ranks including padding. |
| [Finding](#finding) | [Recovery and comparison](../../claims/Yin_C_G0928_v21.md#recovery) | Full argument for part 3, simultaneous projections, size estimates, v20 application, v17 comparison, digits and choice order. |
| [Finding](#finding) | [Scope](../../claims/Yin_C_G0928_v21.md#limits) | Mixing, transport and limits of the resulting obstruction. |
| [Finding](#finding) | [v2 schedule](../../claims/Yin_C_G0928_v2.md#parameters) | Existence and spacing in (3) including stronger thresholds. |
| [Finding](#finding) | [v2 coefficients](../../claims/Yin_C_G0928_v2.md#probes) | Complete lists in (4), rationality, tie rules, trace difference and zero residue. |
| [Finding](#finding) | [v2 local input](../../claims/Yin_C_G0928_v2.md#height) | Only the congruence and valuations in (8) and the upper bound on the exceptional branch. |
| [Finding](#finding) | [v2 root product](../../claims/Yin_C_G0928_v2.md#archimedean) | Coefficient one-norm and evaluation bound preceding (10). |
| [Finding](#finding) | [v2 denominator](../../claims/Yin_C_G0928_v2.md#denominator) | Single-prime coefficient maximum after powering. |
| [Finding](#finding) | [v2 orders](../../claims/Yin_C_G0928_v2.md#torsion) | Two reductions, order divisibility and vanishing criterion. |
| [Finding](#finding) | [C911 v1](../../claims/Yin_C_G0911_v1.md#digits) | Congruence (3) and its trace coefficient at the preceding prime power. |
| [Finding](#finding) | [C904 v244](../../claims/Yin_C_G0904_v244.md#digits) | Coefficient contraction and initial congruence at both primes. |
| [Finding](#finding) | [C901 v315](../../claims/Yin_C_G0901_v315.md#slopes) | Gauss product calculation only. |
| [Finding](#finding) | [C910 v8](../../claims/Yin_C_G0910_v8.md#finite-primes) | Residue degree and multiplicative exponent only. |
| [Finding](#finding) | [v20 theorem](../../claims/Yin_C_G0928_v20.md#statement) | Count (4) via (5) for these projections and the three specified constants. |
| [Finding](#finding) | [v20 hypotheses](../../claims/Yin_C_G0928_v20.md#data) | Norms, menus, (1)–(3), target quantifiers, weight conventions and simultaneous splitting. |
| [Finding](#finding) | [v20 integer bound](../../claims/Yin_C_G0928_v20.md#charge) | Constant tests in (6), replacement and repetition factor 240. |
| [Finding](#finding) | [v20 components](../../claims/Yin_C_G0928_v20.md#component) | Restriction, finite fields, separate stabilization for projections of rank \(12h\) and full output in (7). |
| [Finding](#finding) | [v20 minor](../../claims/Yin_C_G0928_v20.md#minor) | Common minor, index and degree costs, projection, exceptional sets, rational descent and rank gains in the exact-sum case. |
| [Finding](#finding) | [v20 recursion](../../claims/Yin_C_G0928_v20.md#recursion) | Constants in (8), selection, class polynomial, descent, count and prime thresholds. |
| [Finding](#finding) | [v4 Witt laws](../../claims/Yin_C_G0928_v4.md#witt) | Ghost identities, integer map, weights and truncation. |
| [Finding](#finding) | [v4 derivatives](../../claims/Yin_C_G0928_v4.md#derivatives) | Translation, index, composition and products. |
| [Finding](#finding) | [v4 projection](../../claims/Yin_C_G0928_v4.md#projection) | Pointwise consequence of (5) and ratio dependence. |
| [Finding](#finding) | [v4 last slots](../../claims/Yin_C_G0928_v4.md#columns) | Derivation, coefficient basis, low columns and ratio update. |
| [Finding](#finding) | [v4 Frobenius step](../../claims/Yin_C_G0928_v4.md#shortening) | Truncated basis, loss, shortening and final degree ceiling. |
| [Finding](#finding) | [v4 constants](../../claims/Yin_C_G0928_v4.md#span) | Pivot normalization and rational descent used in v12 (7). |
| [Finding](#finding) | [v11 gains](../../claims/Yin_C_G0928_v11.md#ranks) | Kernel rank identity and persistence of ranks only. |
| [Finding](#finding) | [v11 replacement](../../claims/Yin_C_G0928_v11.md#determinant) | Fixed minor at all places and summation in (10) as specialized to constant rows. |
| [Finding](#finding) | [v12 degree bound](../../claims/Yin_C_G0928_v12.md#projection) | Projection (2), ratio function, scale and prime dependence. |
| [Finding](#finding) | [v12 triangular cover](../../claims/Yin_C_G0928_v12.md#cover) | Monic bases, separating form, discriminant and full simple fibres. |
| [Finding](#finding) | [v12 classes](../../claims/Yin_C_G0928_v12.md#stable) | Labelled field factors and finite minor under reduction. |
| [Finding](#finding) | [v12 field](../../claims/Yin_C_G0928_v12.md#field) | Generic field, localization, expression weights and inverse Jacobian. |
| [Finding](#finding) | [v12 restriction](../../claims/Yin_C_G0928_v12.md#lift) | Witt lift (4), translation, specialization and preservation of order. |
| [Finding](#finding) | [v12 extraction](../../claims/Yin_C_G0928_v12.md#derivatives) | Branch embedding, formulas (5)–(6) and expression bounds. |
| [Finding](#finding) | [v12 norm](../../claims/Yin_C_G0928_v12.md#norm) | Clearing, degree and branch index, characteristic coefficients and constancy test (7). |
| [Finding](#finding) | [v12 stabilization](../../claims/Yin_C_G0928_v12.md#matrices) | Derivative spans and constant basis, applied per projection. |
| [Finding](#finding) | [v12 scalar extension](../../claims/Yin_C_G0928_v12.md#full-span) | Irreducibility after extending constants only. |
| [Finding](#finding) | [v12 descent](../../claims/Yin_C_G0928_v12.md#next-cover) | Grouping and rational directions giving all simple fibres of the new cover. |
| [Finding](#finding) | [v17 comparison](../../claims/Yin_C_G0928_v17.md#probe) | Only the dimensions and small excess condition for three alternatives. |
| [Finding](#finding) | [v18 targets](../../claims/Yin_C_G0928_v18.md#targets) | Prefix jets, value rank, rational reduction and separate prime sets. |
| [Finding](#finding) | [Ope26l model](../literature/Ope26l/Yin_U001.md#ope26l-u001) | Theorem 2.1 conventions, hypotheses and comparison only, with the original passages identified above. |
| [Finding](#finding) | [Measure convention](../../tasks/Yin_T_G0002_v1.md#contract) | Total logarithmic measure and scope only. |
| [Finding](#finding) | [Individual question](../../tasks/Yin_T_G0001_v1.md#contract) | Scope comparison only, without completion review. |
