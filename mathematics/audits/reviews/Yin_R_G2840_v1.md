---
author: Yin
---

# Relative height costs of products of conjugate roots

## Finding

**I find no unresolved mathematical gap in the [statement](../../claims/Yin_C_G0995_v1.md#statement) or the full argument of Yin_C_G0995_v1 at the reviewed revision.**
This includes the uniformity in \(K\), the two exceptions in (1), the exact minimum with the permitted multipliers and the contribution of the individual lines at every embedding.
The result is an obstruction for one strict record.
It leaves the existence of shrinking records and the construction of a third small line open.
I give no Task verdict.

At 2026-12-30T09:13 UTC I completed this isolated independent review for Sheng Yin, the human record author.
I was a fresh-context agent outside proof development and received the fixed candidate, the mathematical scope and the review instructions.
The reviewed working file has SHA-256 `484EA523112A430599E0BB0026FFAABD2AA78C511F96936EC799CFE7C7AB3794`.
I formed my initial findings from the candidate and the cited mathematical arguments with assessment histories withheld, without proposer discussion, defenses or prior verdicts.
I then compared the relevant fixed decisions, earlier findings and source evidence at the uses identified below.
The hash identifies the entire candidate file at review time and does not cover subsequent changes.

### The record and the fields

The minimum through degree \(d\) includes competitors of degree \(d\) itself.
The bound on coefficients at measure at most \(\log 2\) gives finiteness at each fixed degree, so shrinking positive records force \(d\) to infinity.
Below \(\log 2\) the leading and constant coefficients have modulus one after excluding a removable zero root, and a proper factorization would give a lower-degree positive competitor.
Smyth's strict threshold gives reciprocity eventually.
In a putative degree drop to \(F=\mathbb Q(a^k)\), the extensions of each embedding of \(F\) have a common modulus on \(a\).
For \(z=N_{\mathbb Q(a)/F}a\) this gives \(\mu=[F:\mathbb Q(z)]m(z)>0\), contrary to strict decrease.
Thus distinct roots have nontorsion quotient and the labels are the inverse pairs.

The compressed degree in the alternating action and in the block estimate is therefore \(d\), with two actual roots per label.
At ceiling one the estimate \(u\ll\mu^2\ell_d^{36}\) gives \(b\ge d^{2/3}\) and \(b^2/d\to\infty\) uniformly.
The fourth power of a lift of a supported three-cycle fixes all other roots and has order three, so the remaining signs around the cycle have product one.
Even flips remove them in the inversion case, and the canonical halves give pure lifts in the oriented case.
The commutator of a cycle with a double flip on one moved and one spare position gives the flip on that moved position and its successor.
This gives perfection of \(J\), including on the subsets of at least five positions used later.
On the subgroup fixing all blocks setwise, the permutation parities and the sign products or common orientation signs on all blocks have joint kernel exactly \(J\).
Transport of these kernels gives normality in \(G\) and an abelian quotient over \(B\).

For every algebraic base \(U\), restriction from \(UL/U\) to \(L\) has fixed field \(U\cap L\) in \(L\).
The abelian base \(E\) retains \(J\).
After adjoining a field of relative degree at most \(D\), the new image has index at most \(D\) by the tower law.
In the coset action a pure \(A_b\) must act trivially by simplicity and \(b!/2>D!\), and the commutator above kills every double flip as well.
This works for nonnormal adjunctions and iterates for finite collections of conjugates of \(K\).
A basis of the intersection with the finite field \(L\) occurs at a finite stage.
Adjoining \(B\) retains \(J\), and restriction to the intersection with any finite solvable Galois extension kills \(J\) by perfection.
This proves survival over \(C\) and over every finite normal \(L_0\) used in the proof.
Normality of \(C\) follows by transporting the defining extensions by rational conjugation.

Base change gives \(\mathcal S\subseteq C\cap\mathcal A\).
Survival and the abelian quotient give \(KL\cap\mathcal S=(KL)^J=K L^J\), the last equality by restriction to \(L\).
The pair kernel over \(KT\) has exponent dividing two and acts by commuting inversions.
A finite solvable Galois step preserves the solvable closure because the finitely many conjugates of a further such extension have solvable compositum over the intermediate field.
This also proves the comparison with \((KT)^{\mathrm{sol}}\).

In the oriented case the half product has degree at most \(2u<d\) and measure at most \(2ub\,h(a)=\mu\), so strictness makes it torsion.
The rank \(ub-u\) leaves exactly the block sums as relations.
In the signed basis invariance under double flips forces every coefficient to vanish, and in the oriented model constant coefficients of sum zero vanish on each block.
A radical of a root monomial lies in a cyclic extension of \(KL\) since all roots of unity are present.
Membership in \(C\) would fix its class under \(J\), proving \(\mathcal D\cap C=\mu_\infty\).
This gives (2) and the stated exclusion of \(cy\) from both exceptional sets unless \(c\) is torsion and \(y\) lies on a line.

### Compression, the height exponents and the solvable kernels

The \(K\)-conjugates form a finite transitive set even over the infinite base.
The classes modulo torsion have common size \(f\), and their products have pairwise nontorsion quotients.
Consequently there are \(n=[K(x):K]/f\) distinct conjugates of the product.
Since \(K\) contains the torsion factors, \(K(\gamma)=K(x^f)\) and the \(f\) conjugates over that field exhaust the roots of \(Z^f-x^f\).
Their product is \((-1)^{f-1}x^f\), giving \(nh(\gamma)=\lambda_K(x)\) at all places.
The kernel over the products embeds into a product of groups of \(f\)-th roots of unity and the next kernel into a product of groups of order at most two.
Representatives of different labels are multiplicatively independent because a dependence forces equal absolute exponents by equality of their positive heights.

For an independent tuple \(\mathbf z\) of degree \(m_0\) over \(K\), its degree over \(\mathbb Q^{\rm ab}\) is at most \([E(\mathbf z):E]\le Dm_0\).
Independence excludes every proper torsion translate by raising a defining monomial relation to a power.
The strict contrapositive of Delsinne's product bound has the positive constant in the denominator and exponent \(3r(2(r+1)^2(r+1)!)^r\).
Thus \(\kappa_2=6\cdot108^2=69984\) and \(\kappa_4=12\cdot6000^4>2\kappa_2\).
Replacing the degree by \(Dm_0\) costs only a constant at these two fixed ranks.
For (9), \(j\le[E(z):E]\le Dj\) controls the degree and both logarithms, including \(j=1\).

The last nontrivial derived term of a solvable normal subgroup is abelian and normal in the full label image.
Its image on a nontrivial orbit \(Y\) acts regularly, so conjugation transports the operation \(a-b'+c\) between translated orbits.
After the first image is fixed, the second representative of a different label in \(Y\) has at most \(2m\) images for \(m=|Y|\).
Their joint degree is at most \(2nm\), giving (11).
The lattice generated modulo torsion over \(Y\) has finite action transitive on its labels.
Reduction modulo three is injective on the finite image by the prime-order binomial argument, so \(m\le3^{r^2}\).
For \(r\le12\), squaring (11) gives (10).

For \(r>12\) the signed action preserves the kernel of the column map, hence commutes with the orthogonal projection onto its complement.
Transitivity and trace give diagonal \(r/m\).
After rescaling, \(P_0^2=P_0\) gives mean squared inner product \(1/r\) over all ordered pairs, including equal indices.
Sampling three labels independently and appending their alternating sum gives independent uniform entries at each pair of positions, even in exponent two, since a remaining summand is free with coefficient \(\pm1\).
The expected squared Frobenius norm of the off-diagonal part is \(12/r<1\), so some Gram matrix is positive definite.
Three labels determine the fourth, and the four representatives have at most \(16n^3\) joint images.
Applying (8) to their common height \(\lambda/n\) gives (10).
The infimum of \(n/\ell_n^{\kappa_4}\) is positive because this sequence tends to infinity.

In \(N/K\), the conjugates of \(x\in\mathcal A^\times\) lie together in a finite solvable Galois extension of \(KL\) by normality of \(KL/K\).
Thus \(W_0\) is solvable and \(W/W_0\) acts by inversions.
We have \(U/W=\Delta\) and \(H_B/U\) embeds by the block parities.
For \(x\notin\mathcal S\), solvability of \(\rho(U)\) would therefore give a solvable action of \(H_B\) on all original conjugates via both compression kernels.
Their splitting field over \(KB\) would put \(x\) in \(\mathcal S\).

For nontorsion \(x\in\mathcal A\cap C\), normality of \(C\) places every \(K\)-conjugate in \(N\cap C\).
The subgroup \(I\) fixing this intersection is normal, lies in \(H_B\) and maps onto a subgroup containing \(J\) on \(KL\) by restriction of lifts fixing \(C\).
Thus \(H_B/IW_0\) is abelian and \(IW_0/I\) solvable, proving the reverse inclusion in \(\mathcal A\cap C=\mathcal S\).
Zero and roots of unity already lie in \(K\).
For nontorsion \(x\in\mathcal S\), normality of \(KB/K\) makes the conjugate action of \(H_B\) solvable.
At sufficiently small cost (10) kills its normal label image, giving \([KB(x^f):KB]\le2\) and \(n\le2[KB:K]\).
Equation (9) gives (3) since \(\log\log(5n)\ge\log\log 5>0\), and larger costs are covered by reducing the constant.
The resulting quotient action kills all solvable normal subgroups of the block group, giving \(n\le2\) at small cost when that group is solvable.

### The two ranges for the compressed degree

For \(n<d^6\) the permutation estimates apply with \(d_*=d^2\) and \(\eta=1/3\), since \(b\ge d_*^\eta\).
If \(V_0=\Delta\), the image of \(W\) is transitive on \(U\gamma\).
The permutation image of \(U\) modulo the image of \(W\) is a quotient of \(\Delta\).
Every nontrivial such quotient retains an \(A_b\) section by commutation with individual factors.
In the invariant partition chain a simple section would occur in a primitive constituent, where a regular elementary abelian normal subgroup bounds the logarithm of the order by \(O(\log^2(3d_*))\).
This excludes that section, so the orbit image is solvable.
Normality of \(U\) and transitivity of \(H\) transport this to every compressed orbit, contradicting nonsolvability on the labels.

A proper subdirect subgroup would identify two simple coordinates up to an isomorphism and have index at least \(b!/2>n\).
Thus some projection is proper.
The product of projection indices is at most \([\Delta:V_0]\le n\).
The small-index estimate excludes transitivity of a proper projection because its order is at least \(b!/(2b^9)\).
An invariant subset of size between ten and \(b-10\) would give index at least \(\binom b{10}>d^6\) eventually.
Accumulating smaller orbits therefore gives a unique largest orbit missing between one and nine positions, with index at least \(b\) for the projection.
Since \(b^9\ge d^6\), at most nine projections are proper.
The stabilizer \(H_\gamma\) transports their complements, giving a nonempty invariant union of at most 81 pairs.
A root \(a\) above it has at most 162 images over \(K(\gamma)\).
Independence follows from \([\gamma]=f[x]\) and exclusion of the lines.
Using degree at most \(162n\) in (8) with heights \(\lambda/n,\mu/d\) gives \(\lambda\mu\gg_D d/\ell_d^{69984}\), since \(n<d^6\).

For \(n\ge d^6\), the assumption \(\lambda\le d\) contradicts (10) whenever a nontrivial solvable normal image exists, since \(d^4\le n^{2/3}\).
In particular \(\rho(W)=1\), so the action on labels factors through the permutation of record pairs.
The nontrivial normal action of \(\Delta\) has no common fixed label by transitivity.
Some generating three-cycle moves the label of \(\gamma\).
Its conjugates under the stabilizer are counted in the pair permutation group, with at most \(2\binom{d/2}{3}\) cycles and two actual images per resulting label.
For the two independent conjugates (8) now gives \(n\ll_D\lambda^2 d^3\ell_n^{69984}\ll_D n^{5/6}\ell_n^{69984}\), impossible eventually.
Thus \(\lambda>d\), and Voutier's bound on the individual root gives \(\mu>2/\ell_d^3\).
Both contradictions are uniform on the whole upper range because each fixed logarithmic power is dominated by the indicated positive power of \(n\).

### Denominators and the number of occupied positions

The classes from \(\mathcal S^\times\) form a rational subspace since adjoining radicals over a finite solvable Galois step stays in the solvable closure.
Its intersection with \(V\) vanishes by (2), and both spaces are stable over \(K\).
Hence fixing \(\gamma\) fixes \(v=f[y]\).
Fixing \(KL(c)\) preserves the class of \(x\) and permutes the factors of \(\gamma\), so \(\gamma\in KL(c)\).
Normality of \(C\) allows a finite normal \(L_0\) containing \(c\) and the finitely many needed coefficients from \(K\).
Then \(z=\gamma/c^f\) is a unit in \(L_0L\), even for nonunit \(c\).
It meets C971 v1 with zero earlier component, and both differences agree with those of \(\gamma\).

In the inversion case the two flips retain \(4q_i[a_i]\).
In the oriented case the cycles share only \(i\), retaining \((q_i-q_k)([a_i]-[a_l])\).
In the descent the complementary perfect subgroup fixes the representative and can adjust the auxiliary positions with parity corrected on spare letters.
The first difference of the adjusted conjugate quotient is torsion and the second kills it.
This gives the actual fields \(\mathbb Q(a_i)\) and \(\mathbb Q(a_i,a_l)\).
A fractional coefficient on the first line in \(\mathbb Q(a_i)\) would, after subtraction of its floor, give positive total measure less than \(\mu\) through degree \(d\).
Thus \(4q_i\) is integral.

All ordered pairs in a canonical half transport to one another across halves.
The permissible positive denominators contain one and are closed under least common multiples by Bézout.
For a denominator \(t\), a representative of the divided difference is a unit in \(L\) with coefficients \(1/t,-1/t\) and zeros elsewhere.
A spare zero makes the least common denominator of differences exactly \(t\).
C971 v1 with \(L_0=\mathbb Q\) gives \(t\mid b\) and \(ut\ll\mu^2\ell_d^{36}\).
Thus the maximum \(s\) exists and every such \(t\) divides it.
Bézout applied to each reduced difference gives \(s(q_i-q_k)\in\mathbb Z\).
The \(b-1\) ratios with fixed numerator have common height and product of class \(b[a_i]\).
Together with the double difference bound \(4h(\gamma)\) this gives (12) in both cases.

On a signed block an unused position corrects flip parity, giving \(2^j\binom bj\) arrangements for \(j<b\) and at least \(2^{b-1}\) for full support.
On an oriented block one counts images of unions of equal-coefficient classes in the unique centered vector.
Subtract a most frequent coefficient and count the remaining nonzero entries as \(j\).
For \(j\ge h_0\) with \(h_0=2,3\), a largest class or the first union reaching \(h_0\) has size between \(h_0\) and \(b-h_0\).
The independent block counts multiply.
Three or more occupied positions therefore give at least \(\binom b3\) images.
At \(\lambda_K(cy)\le2M\), equation (12) gives \(|Jv|\le n\le8e(b-1)<\binom b3\) eventually, since \(e\le d\) and \(b^2/d\to\infty\).
Off the lines exactly two positions remain.

For two signed positions \(i,k\), the quotient \(z/f_{ij}(z)\) is unchanged when the spare \(j\) varies because the perfect group on unused positions fixes \(z\).
For \(\sigma\) fixing \(a_i\), conjugation transports the flip on \(L\) and preserves its trivial action on \(L_0\).
Choose a common spare outside \(i,k,\sigma k\).
The class of \(\sigma z/z\) is supported on \(k,\sigma k\), so the perfect group omitting these positions fixes the quotient itself.
It contains the common flip, proving the claimed invariance even when the occupied positions belong to different blocks.
Descent to \(\mathbb Q(a_i)\) and the same fractional argument give \(2q_i\in\mathbb Z\) at either position.

### Attainment and the exceptional multiplier

Absorbing signs by inversion gives positive integers \(r\ge t\) in \(Qv=r[\alpha]+t[\beta]\).
A stabilizer comparison uses at most four pairs, so it cannot hide a nonzero constant on an entire block.
Thus it preserves the two actual roots as a set and fixes them separately for \(r>t\).
The joint degree is at least \(2e_\alpha(b-1)\) with flips and \(e_\alpha(b-1)\) with orientations, since the stabilizer of \(\alpha\) moves \(\beta\) over at least the other \(b-1\) pairs even across blocks.
At most a factor two is lost for the unordered pair.
The flip differences give \(h(\gamma)\ge r\mu/(2d)\).
In the oriented case moving \(\alpha\) within its half while fixing \(\beta,c\) gives \(2h(\gamma)\ge r h(\alpha/\alpha')/s\ge r\mu/(sd)\).
These estimates yield \(M/4\).

In the inversion case a supported interchange corrected on two spare positions and, if needed, by two flips halves the ordered orbit bound for the product.
Taking a square root at most doubles degree and halves height.
In the oriented case an \(s\)-th root of \(\alpha/\alpha'\) lies in \(K(\alpha,\alpha')\) after removing torsion, and the stabilizer of \(\alpha\) preserves the half.
Both witnesses are in (5), using \((\alpha')^{-1}\) in the second case, and \(e_\alpha=e\) gives the upper bound \(2M\).

Take \(c=1\) for the comparison with the finite list.
For unequal coefficients the full ordered degree and \(r\ge2\) give \(\lambda_K(y)\ge2e_\alpha(b-1)\mu/d\) with flips and \(\lambda_K(y)\ge e_\alpha(b-1)h(\alpha/\alpha')/s\) with orientations.
Each lower bound dominates the cost of the corresponding witness for the same \(\alpha\), using the same \(\alpha'\) in the oriented case.
For equal coefficients the \(r\)-th power of any listed radical for that pair equals \(\gamma\) up to torsion, so the degree increases by at most \(r\) as height divides by \(r\).
Every listed entry lies off the lines by independence on at most three pairs.
The finite list thus attains the infimum.
Writing \(r_E=[\mathbb Q(a)\cap E:\mathbb Q]\), normality gives the same \(r_E\) for each root and \([E(a):E]=d/r_E\).
The abelian subfield has conjugacy class size one and \(\mu\le1\) excludes the growing branch of C345 v726 for large \(d\).
Hence \(e\ge d/(Dr_E)\) with \(r_E\ll\mu(\log(2d)/\log\log(5d))^3\).
Substitution in \(M\) with \(us\ll\mu^2\ell_d^{36}\) gives the power \(39\) and the factor \(\mu^{-2}\) in (4).

The oriented exponents in \(Z(v)\) sum two integral scaled differences and reverse sign under reversal of the half.
This gives equivariance of the actual unit, also immediate for the signed exponents \(4q_i\).
Thus \(w=\gamma^{Q'}/Z(v)\) belongs to \(K(\gamma)\) and differs from \(c^{fQ'}\) by torsion.
For nontorsion \(c\) the element \(w\) is nontorsion in \(\mathcal S\).
Lifts over \(C\) give \([K(\gamma):K(w)]\ge |Jv|\).
Over \(L_0\) the perfect group fixes \(w\), and the product of the translates of \(Z(v)\) is torsion by the vanishing fixed space.
Convexity of the positive part at infinity and equality of the scaled contributions at finite places give \(h(w)\le Q'h(\gamma)\).
By (3), \(|Jv|\ge b\) and \(Q'\le4s\) this gives (13) even on a line.
Off the lines \(|Jv|\ge\binom b2\) gives a ratio to \(M\) bounded below by a constant depending only on \(D\) times \(b/(\mu\log^4(3[KB:K]))\).
This tends uniformly to infinity since \([KB:K]\le u!\) and \(u\ll\ell_d^{36}\), including \(u=1\).
Torsion multipliers preserve both degree and height.

### Signed powers and individual embeddings

For a reduced \(p/q\) represented on the line in \(K(a)\), Bézout and the torsion in \(K\) give an actual \(q\)-th root \(z\) of \(a\) there.
Choose \(L_0\) with \(z\in L_0(a)\).
The copy of \(J\) fixing \(L_0\) is normal in the rational group of \(L_0L\) by restriction to the two normal generating fields.
For \(ga=a'\) and \(\sigma\) fixing \(a,a'\), the conjugate of \(g\) by \(\sigma\) agrees with \(g\) on \(L_0(a)\) and fixes the root of unity \(\sigma z/z\).
Thus \(z/gz\in\mathbb Q(a,a')\).
Taking \(a'=a^{-1}\) forces \(2/q\) integral by strictness, while a second root in the half gives \(q\mid s\).
The exponent subgroup lies between \(\mathbb Z\) and \(Q^{-1}\mathbb Z\), so it is \(t_a^{-1}\mathbb Z\) with \(t_a\mid Q\).

For (6), \(K(x)\) contains \(a\) by preservation of degree under powers.
The torsion fiber consists precisely of the conjugates over \(K(a)\).
Its group acts by \(q\)-th roots of unity and has order the least positive \(m\) with \(x^m\in K(a)\).
This means \(q\mid mp t_a\), equivalent to \(q\mid m t_a\), giving \(f=q/g\).
Multiplying the resulting degree by \(p\mu/(qd)\) proves (6).
Inversion accommodates negative exponents without changing the field or \(t_a\), and exponent zero contributes only torsion.
Every nonzero power of a \(t_a\)-th root in \(K(a)\) generates \(K(a)\) since its \(t_a\)-th power generates that field over \(K\).
This gives every positive multiple claimed.

Reversal after removal of the initial monomial makes the inverse roots integral.
The factors \(1-X/x_i\) include the leading coefficient in (14), and equal extension counts over all embeddings give the mean \(\sum_i h(x_i^{-1})=\sum_i h(x_i)\).
The normalized common divisor and quotients use invariant submultisets, so they remain integral and defined over \(K\).
A surviving orbit costs at least \(\lambda_K(x)\) in the mean, which excludes the stated roots eventually by (1) and (2) at bounded mean.

Equal heights and absence of torsion quotients make the base root unique for a positive exponent.
The \(q_i/g_i\) lifts per base root contribute \(m_i p_i/g_i\) times its inverse logarithmic term.
An extension of an embedding carries all the orbits to a partition of \(R\) over the transported field.
This proves (15), with mean contribution \(|O|w_O\mu/d\) per orbit and total at most \(\mu\max_O w_O\) at each embedding.
For one exterior root, transitivity sends a root in a maximizing orbit to the unique interior root, attaining equality.
For several polynomials the weights add before taking a common maximum.
The bound on \(e\) gives the first weight estimate, and (9) at degree \(e_a\in[b,d]\) on the \(t_a\)-th root gives the second.

Zero roots, torsion and initial monomials cost zero.
Substitution \(X^q\) preserves the measure while allowing unbounded reduced denominators.
For \(\phi=1+\zeta_5+\zeta_5^{-1}\) with \(\zeta_5=\exp(2\pi i/5)\), the images \(\phi,-1/\phi\) give costs \(\log\phi\) and zero for \(1-\phi X\), with mean \((\log\phi)/2\).
The nonunit \(1/2\) has fixed cost \(\log 2\) in the exceptional field and belongs to no record line.
Over \(EL\) a ratio from distinct pairs has degree one and height at most \(2\mu/d\), while the alternating factor forces \([EL:E]\ge b!/2\).

### Source evidence and limits

I find the source support sufficient for these uses.
I used the local primary-source inspections and accepted the identified external statements within their recorded limits.
Smy08, arXiv version 2, pp. 322–327, gives the absolute height normalization including finite places.
The disputed resultant calculation is unused.
The strict reciprocity implication uses Smy71, published p. 169, away from the coefficient lemma's constant endpoint.
The block and denominator bounds use the rationally irreducible curve case of AV12, published Theorem 1.1 on p. 357 and Definition 2.1(iii) on p. 360.
Independence excludes torsion cosets, and the homogenized equation bounds the degree of definition, giving \(29920\) and exponent \(18\) before squaring.

I used Del09, published pp. 981–984, Theorem 1.6, at ranks two and four only.
AD07, ESI preprint pp. 3–4 and 19–23, supplies unconditional Theorem 1.3 through the fixed quadratic base of discriminant five.
This avoids the exceptional literal factor at discriminant one and retains the degree in the denominator of the height bound despite display (5.26).
A finite abelian subfield containing the minimal polynomial coefficients suffices over \(E\).
Vou96, author manuscript pp. 1 and 3–4, Corollary 2, applies to the nontorsion root of absolute degree \(d\ge2\).

I checked the cited project arguments at their actual uses and reused the earlier evidence identified below for established inputs.
I did not re-audit the underlying classification results, the original papers or the external determinant proofs.
This finding covers the intermediate proof at the specified hash and supplies no independent completion review of the full Lehmer contract.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Question](../../claims/Yin_C_G0995_v1.md#origin) | I distinguished the pencil motivation and absolute comparison from the relative conclusion for one record. |
| [Finding](#finding) | [Relative obstruction](../../claims/Yin_C_G0995_v1.md#statement) | I checked the quantifiers, normalizations, exceptional sets and the degree assertion in (1)–(3). |
| [Finding](#finding) | [Scale and lines](../../claims/Yin_C_G0995_v1.md#scale) | I checked both actions, the bounds and exact minimum, the permitted multipliers and all positive line costs in (4)–(6). |
| [Finding](#finding) | [Polynomial consequence](../../claims/Yin_C_G0995_v1.md#polynomial) | I checked the surviving orbits, bounded means and the distinction between mean and individual costs. |
| [Finding](#finding) | [Supported actions](../../claims/Yin_C_G0995_v1.md#actions) | I checked pure lifts, perfection, the two parity kernels and survival over all base changes and solvable closures used here. |
| [Finding](#finding) | [Fixed vectors](../../claims/Yin_C_G0995_v1.md#classes) | I checked the exact relations, the vanishing fixed space, radical inclusion and both exceptions for a product. |
| [Finding](#finding) | [Compression](../../claims/Yin_C_G0995_v1.md#compression) | I checked the sign of the class product, (7), the two kernels and independence for different labels. |
| [Finding](#finding) | [Relative heights](../../claims/Yin_C_G0995_v1.md#heights) | I checked the joint degrees, both rank exponents and the one-variable estimate over varying fields. |
| [Finding](#finding) | [Four conjugates](../../claims/Yin_C_G0995_v1.md#affine) | I checked regular translations, the small rank bound, signed projection, pairwise sampling and the joint image count in (10)–(11). |
| [Finding](#finding) | [Solvable kernels](../../claims/Yin_C_G0995_v1.md#kernels) | I checked both implications for the label action, the equality of the field intersection and all cases of (3). |
| [Finding](#finding) | [Small orbit](../../claims/Yin_C_G0995_v1.md#short) | I checked the full-image contradiction, diagonal exclusion, small-index projections and the bound of 162 actual roots. |
| [Finding](#finding) | [Large orbit](../../claims/Yin_C_G0995_v1.md#long) | I checked the boundary \(n=d^6\), the quotient action, the cycle count and the uniform logarithmic comparisons. |
| [Finding](#finding) | [Rational denominators](../../claims/Yin_C_G0995_v1.md#differences) | I checked the finite normal field, unit quotient, both differences, the common denominator and (12). |
| [Finding](#finding) | [Support size](../../claims/Yin_C_G0995_v1.md#positions) | I checked sign and subset counts, ties among largest classes and the threshold excluding three positions. |
| [Finding](#finding) | [Two signed positions](../../claims/Yin_C_G0995_v1.md#halves) | I checked the common spare, perfect subgroups, descent to one root field and the conclusion that the reduced denominators divide two. |
| [Finding](#finding) | [Exact minimum](../../claims/Yin_C_G0995_v1.md#minimum) | I checked both joint degrees, equal and unequal coefficients, both witnesses, attainment and the lower estimate for the scale. |
| [Finding](#finding) | [Exceptional multiplier](../../claims/Yin_C_G0995_v1.md#multiplier) | I checked equivariance, the degree over the extracted element, all places in (13) and strict separation above twice the scale. |
| [Finding](#finding) | [Rational powers](../../claims/Yin_C_G0995_v1.md#powers) | I checked the actual roots, signed powers, the cyclic fiber, the greatest common divisor and every multiple in the progression. |
| [Finding](#finding) | [Embedding costs](../../claims/Yin_C_G0995_v1.md#cost) | I checked normalization after division, (14)–(15), multiplicities, transported orbits, the common maximum and both weight estimates. |
| [Finding](#finding) | [Limits](../../claims/Yin_C_G0995_v1.md#limits) | I checked the substitution, golden ratio, rational nonunit and enlarged coefficient field examples. |
| [Finding](#finding) | [C901 v103 statement](../../claims/Yin_C_G0901_v103.md#statement) | I checked the absolute mixed-monomial estimate as motivation only. |
| [Finding](#finding) | [C933 v35 records](../../claims/Yin_C_G0933_v35.md#records) | I checked minimality through the current degree, the reciprocal reduction and all-power preservation by the norm. |
| [Finding](#finding) | [C345 v270 statement](../../claims/Yin_C_G0345_v270.md#statement) | I checked the ceiling, compressed degree, pair labels, independent natural factors and rank bound. |
| [Finding](#finding) | [C345 v270 partition](../../claims/Yin_C_G0345_v270.md#partition) | I checked the independent factors and the commutator test for normal subgroups of their product. |
| [Finding](#finding) | [C345 v274 statement](../../claims/Yin_C_G0345_v274.md#statement) | I checked the hypotheses for reciprocal units and the precise alternatives on actual roots. |
| [Finding](#finding) | [C345 v274 cycles](../../claims/Yin_C_G0345_v274.md#cycles) | I checked even flips, supported lifts, canonical halves and their transport by conjugation. |
| [Finding](#finding) | [C345 v274 fields](../../claims/Yin_C_G0345_v274.md#fields) | I checked the degree and measure of the half product and its torsion at a strict record. |
| [Finding](#finding) | [C901 v150 statement](../../claims/Yin_C_G0901_v150.md#statement) | I used only the unrestricted block bound (2) with two roots per label. |
| [Finding](#finding) | [C901 v150 curve](../../claims/Yin_C_G0901_v150.md#curve) | I checked the joint degree, projective height and exponent in the proof of that bound. |
| [Finding](#finding) | [C904 v281 action](../../claims/Yin_C_G0904_v281.md#action) | I checked the fourth power and even sign correction producing pure lifts. |
| [Finding](#finding) | [C904 v298 actions](../../claims/Yin_C_G0904_v298.md#actions) | I checked the commutator producing a prescribed double flip and its effect on torsion. |
| [Finding](#finding) | [C970 v3 actions](../../claims/Yin_C_G0970_v3.md#actions) | I checked the sign and parity kernel calculation for a single record. |
| [Finding](#finding) | [C901 v84 modules](../../claims/Yin_C_G0901_v84.md#modules) | I checked the signed basis and the unique centered model after the half relations. |
| [Finding](#finding) | [C345 v727 relative-compression](../../claims/Yin_C_G0345_v727.md#relative-compression) | I checked the finite orbit proof and its validity over the algebraic base here. |
| [Finding](#finding) | [C345 v264 labels](../../claims/Yin_C_G0345_v264.md#labels) | I checked separation of products and dependence only on the same label. |
| [Finding](#finding) | [C345 v264 block](../../claims/Yin_C_G0345_v264.md#block) | I checked the lattice rank argument and injectivity modulo three. |
| [Finding](#finding) | [C345 v267 affine](../../claims/Yin_C_G0345_v267.md#affine) | I checked the regular translation argument and its use here for arbitrary finite abelian images. |
| [Finding](#finding) | [C345 v966 arrays](../../claims/Yin_C_G0345_v966.md#arrays) | I checked the signed projection identities and the change to sampling with replacement. |
| [Finding](#finding) | [C345 v979 permutation](../../claims/Yin_C_G0345_v979.md#permutation) | I checked both permutation estimates with size parameter equal to the square of the record degree and exponent one third. |
| [Finding](#finding) | [C345 v979 small](../../claims/Yin_C_G0345_v979.md#small) | I checked the transfer of the stabilizer argument to the relative action on the compressed conjugates. |
| [Finding](#finding) | [C345 v268 normal](../../claims/Yin_C_G0345_v268.md#normal) | I checked the simple-factor induction giving a diagonal identification in a proper subdirect subgroup. |
| [Finding](#finding) | [C971 v1 statement](../../claims/Yin_C_G0971_v1.md#statement) | I checked the finite Galois field, supported subgroup, unit and zero earlier component required for descent. |
| [Finding](#finding) | [C971 v1 stabilizers](../../claims/Yin_C_G0971_v1.md#stabilizers) | I checked the two retained classes in (3) and (4) and descent of their actual representatives. |
| [Finding](#finding) | [C971 v1 oriented](../../claims/Yin_C_G0971_v1.md#oriented) | I checked the common denominator, relative norm, degree bound and inequality (1) on an individual divided difference. |
| [Finding](#finding) | [C971 v1 removal](../../claims/Yin_C_G0971_v1.md#removal) | I checked the integral equivariant monomial and its behavior under reversal of the chosen half. |
| [Finding](#finding) | [C345 v726 statement](../../claims/Yin_C_G0345_v726.md#statement) | I checked (1) on the original integral record root with an abelian subfield of conjugacy class size one. |
| [Finding](#finding) | [C345 v726 primes](../../claims/Yin_C_G0345_v726.md#primes) | I checked the original field discriminant and the exceptional prime estimates for the cubic bound. |
| [Finding](#finding) | [C345 v726 weighted](../../claims/Yin_C_G0345_v726.md#weighted) | I checked the normalized relative determinant height term for the subfield estimate. |
| [Finding](#finding) | [C345 v726 range](../../claims/Yin_C_G0345_v726.md#range) | I checked the cubic logarithmic factor and the passage to an infinite abelian base. |
| [Finding](#finding) | [C971 v2 iteration](../../claims/Yin_C_G0971_v2.md#iteration) | I checked the finite-place equality and convexity at infinity for nonunit inputs. |
| [Finding](#finding) | [C978 v8 statement](../../claims/Yin_C_G0978_v8.md#statement) | I checked the integral normalization and maximum over common embeddings. |
| [Finding](#finding) | [C978 v8 scope](../../claims/Yin_C_G0978_v8.md#scope) | I checked reciprocal root integrality and descent of the normalized common divisor and quotients. |
| [Finding](#finding) | [Smy08 smy08-height-normalization](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I checked the primitive leading coefficient, local weights, height of zero and the total logarithmic measure convention. |
| [Finding](#finding) | [Del09 del09-u001](../literature/Del09/Yin_U001.md#del09-u001) | I checked the published Theorem 1.6, its strict contrapositive, constant placement and both fixed exponents. |
| [Finding](#finding) | [Del09 relative-obstruction-and-torsion-conventions](../literature/Del09/Yin_U001.md#relative-obstruction-and-torsion-conventions) | I checked the degree of the joint tuple over the maximal abelian field and the excluded torsion locus. |
| [Finding](#finding) | [AD07 theorem-1-3](../literature/AD07/Yin_U001.md#theorem-1-3) | I checked the unconditional preprint statement and the degree factor required in the last case. |
| [Finding](#finding) | [AD07 rational-base](../literature/AD07/Yin_U001.md#rational-base) | I checked the discriminant qualification, quadratic base change and finite reduction over the cyclotomic union. |
| [Finding](#finding) | [Vou96 height](../literature/Vou96/Yin_U001.md#height) | I checked Corollary 2 in the author manuscript at the absolute degree of a nontorsion root. |
| [Finding](#finding) | [Smy71 smy71-u001](../literature/Smy71/Yin_U001.md#smy71-u001) | I checked the recorded inspection scope and the unused endpoint in the coefficient lemma behind the record reduction. |
| [Finding](#finding) | [Smy71 smy71-statement-and-conventions](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | I checked the strict multiplicative threshold in the published reciprocity theorem. |
| [Finding](#finding) | [AV12 av12-u001](../literature/AV12/Yin_U001.md#av12-u001) | I checked the curve specialization of Theorem 1.1 behind the two degree estimates. |
| [Finding](#finding) | [AV12 degree-of-definition](../literature/AV12/Yin_U001.md#degree-of-definition) | I checked the set-theoretic degree of the projective closure used in those estimates. |
| [Finding](#finding) | [R1890 v1](Yin_R_G1890_v1.md#finding) | I compared the prior review of the record reduction and the norm identity. |
| [Finding](#finding) | [R0562 v270](Yin_R_G0562_v270.md#finding) | I verified coverage of the independent alternating factors and ranks, retaining the underlying classical exclusion as an established input. |
| [Finding](#finding) | [R0562 v274](Yin_R_G0562_v274.md#finding) | I verified coverage of the lifts, transported halves and degree descent. |
| [Finding](#finding) | [R0562 v1210](Yin_R_G0562_v1210.md#finding) | I verified coverage of the unrestricted block estimate and its plane curve input. |
| [Finding](#finding) | [R2205 v1](Yin_R_G2205_v1.md#finding) | I verified coverage of the permutation estimates, including the primitive order requirement and the projection argument. |
| [Finding](#finding) | [R2629 v1](Yin_R_G2629_v1.md#finding) | I verified coverage of descent over arbitrary admissible finite normal fields and of the denominator bound. |
| [Finding](#finding) | [R0562 v866](Yin_R_G0562_v866.md#finding) | I verified coverage of the subfield estimate and the normalization of the relative degree. |
| [Finding](#finding) | [Individual continuation](../../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) | I checked the cited resumption as context for the pencil question only. |
| [Finding](#finding) | [Common contract](../../tasks/Yin_T_G0002_v1.md#contract) | I compared the original unrestricted domain and total measure with the scope of this obstruction. |
| [Finding](#finding) | [Pencil question](../../strategies/Yin_S_G0068.md#mechanism) | I checked the opening construction target solely to identify the question after common division. |
