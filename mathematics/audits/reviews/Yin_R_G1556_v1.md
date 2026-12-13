---
author: Yin
---

# Geometric separation and positive heights for Lehmer's polynomial

<a id="finding"></a>
## Whole-proof finding on Yin_C_G0858_v20

**I recommend a proved assessment of (1) and the stated correspondence obstruction for every positive \(e\equiv1\bmod 1\,339\,816\,678\,200\).**
I found no failed implication, unresolved mathematical premise or discrepancy in the finite certificates.
The two locator qualifications below do not change the result.
This finding makes no adoption.

I completed this independent mathematical review for Yin at 2026-12-12T23:06 UTC.
I worked in a separate context outside proof development with the fixed candidate, review instructions and necessary materials, without proposer discussion or defense.
I formed my findings on the proof, its inputs and the computations before consulting the earlier R findings.
The reviewed [candidate](../../claims/Yin_C_G0858_v20.md#statement) has SHA-256 `6AFE6749CE317C49DBFAAB427F636DFE12FEDCC8AB605D8C540A782480CB3B2F`.
The scope includes all sections through [the limitations](../../claims/Yin_C_G0858_v20.md#limits), with the exact computational inputs identified below.
I assessed the mathematics and the available evidence, without independently attesting the delegate's work history.

### The powers, the curves and the height

Expanding \(x^5 f(x+x^{-1})\) recovers all eleven coefficients of \(P\).
The values of \(f\) at the six test arguments in order are \(-1,3/32,-1,3,-1,159\).
Modulo two both linear tests give one and reducing with \(u^2=u+1\) leaves \(u\).
A reducible quintic must have a factor of degree at most two.
Thus the five intervals isolate distinct conjugates of degree five, four inside \((-2,2)\) and one in \((2,3)\).
For each \(u\), an embedding sending it inside the interval \((-2,2)\) makes \(u^2-4\) negative.
The quadratic lift therefore doubles the degree, since \(u=x+x^{-1}\) belongs to the field of the lift.
The last interval gives a positive inverse pair straddling one and the other four give eight unit-circle roots.

Conjugating one of two distinct roots to the unique expanding root keeps the other distinct, excluding equality of their \(j\)-th powers for every \(j\ge1\).
Inversion preserves the orbit, its product is one, and Galois invariance and integrality give the monic integral reciprocal minimum \(P_j\) with constant term one.
Its [total log measure](../literature/Smy08/Yin_U001.md#smy08-height-normalization) is \(j\log\lambda\) for the expanding root \(\lambda>1\).
An intersection of two powered orbits would give the same minimum and hence the same exponent.
This verifies squarefreeness of every \(F_j\) and the full-degree hypothesis even for all powers of the input \(P_j\).
I also matched the polynomial in [C0227 v1](../../claims/Yin_C_G0227_v1.md#exact-coarse-bounds-for-the-lehmer-root) and [Smy08, arXiv v2, pp. 322–324, (2), (5) and §2](../../literature/pdf/Smy08.pdf#page=1).
No lower bound or catalogue classification is used.

For a monic squarefree right side of degree \(2d\) the two monic quadratic charts give a finite locally free cover of rank two.
Over the indicated odd local bases, the derivative in the ordinate is a unit off the branch locus, including at the split infinities, and the derivative in the abscissa is a unit at the simple branch points.
The same tests hold in characteristic zero.
A simple root prevents a square over the geometric rational function field, giving geometrically integral fibres.
The cover is projective and flat over the base.
On the affine overlap the second generator changes by \(x^{-d}\), leaving \(x^{-1},\ldots,x^{1-d}\) in the quotient by \(k[x]+x^{-d}k[x^{-1}]\), with no contribution from the constant generator.
Thus the genus computation in [v8](../../claims/Yin_C_G0858_v8.md#model) gives nine for \(d=10\) and four for \(d=5\), without imposing the v8 radical hypotheses on a quotient.
I checked the [smoothness criterion](https://stacks.math.columbia.edu/tag/00T1) (10.137.5–6), [projectivity of finite morphisms](https://stacks.math.columbia.edu/tag/0B3I) and [affine Čech computation](https://stacks.math.columbia.edu/tag/01XD).
The sections persist under base change, so [Mil86, June 2021 revision, Theorem 8.1 and the smooth case, pp. 27–28](../../literature/pdf/Mil86--jacobians.pdf#page=27) give abelian schemes with precisely the Jacobians of the reduced curves as special fibres.

For the [v9 convention](../../claims/Yin_C_G0858_v9.md#statement) at \(P_j\), let \(H\) be the fibre at infinity and \(D_B\) the ten branch points above \(B=P_{4j}\).
Then \(2D_B\sim10H\) by the divisor of \(B\), and \(dx/y\) has divisor \(8H\) by the simple branch parameters and the second chart.
Thus \(L_0=\mathcal O(D_B-H)\) has degree eight and square canonical.
The frame \(1,y/B\) for the direct image before subtracting \(H\) works even above \(B=0\), since multiplying by \(y\) there gives \(y,P_{2j}\) with \(P_{2j}\) a unit.
It agrees at infinity, so \(L_0\) pushes forward to \(\mathcal O(-1)^{\oplus2}\).
The [translate](../../claims/Yin_C_G0858_v9.md#translate) avoids zero and is symmetric by [Riemann–Roch and duality, 53.5.2](https://stacks.math.columbia.edu/tag/0B5B) at Euler characteristic zero.
Indeed \(L_0+W\) and \(L_0-W\) have equal section dimensions.
The reduced effective locus is a rational translate of \(W_8\) using \(Q_+=(0,1)\).
[Mil86, Theorem 5.1(a)](../../literature/pdf/Mil86--jacobians.pdf#page=16), [Theorem 6.6 and its setup](../../literature/pdf/Mil86--jacobians.pdf#page=21) and [Summary 6.11](../../literature/pdf/Mil86--jacobians.pdf#page=24) give an ample divisor inducing the principal polarization.
This checks one copy on \(J_j\), with no genus divisor.

### The geometric Hom test

At 131 the two derivative resultants are \(13,109\) in order, so the preceding good models apply.
I checked Mil86b, *Abelian Varieties*, 2 January 2022, [Theorem 12.5](https://www.jmilne.org/math/xnotes/AVs.pdf#page=21), [Proposition 12.9 with the preceding definition](https://www.jmilne.org/math/xnotes/AVs.pdf#page=23) and [Theorem 19.1(a)–(c) with the identification on p. 41](https://www.jmilne.org/math/xnotes/AVs.pdf#page=40).
The two polynomials on the covariant rational Tate modules are monic integral of degree \(2g=18\), and complex conjugation pairs each root with \(131/\alpha\), including multiplicities.

A geometric morphism descends to a number field by finite presentation, and the homomorphism identities descend with it.
For either direction, freeness of Hom and injectivity of the map from \(\mathbb Z_\ell\otimes\operatorname{Hom}\) give a nonzero equivariant map after rationalization for \(\ell\ne131\).
This is injectivity of the realization on Hom, with no injectivity assumption on the individual homomorphism.
At a place over 131, good reduction survives extension to the complete local field.
[Mil20 v0.10, Proposition 6.10 and Corollary 6.11, pp. 50–51](https://www.jmilne.org/math/CourseNotes/CM.pdf#page=50) apply to each \(\ell^a\) over the henselian unramified extension and identify all geometric torsion of these orders with residue torsion, equivariantly and compatibly with multiplication by \(\ell\).
Thus inertia acts trivially even when the field of definition is ramified, and an arithmetic Frobenius lift acts on the two inverse limits by the powers indexed by the same residue degree \(b\).

If the powered spectra were disjoint, applying the source characteristic polynomial to the intertwining identity for these powered operators would give zero on the source and an invertible operator on the target.
This contradicts a nonzero map without any semisimplicity assumption.
An embedding of a common splitting field into \(\overline{\mathbb Q}_\ell\) therefore gives an equality \(\alpha^b=\beta^b\) of algebraic numbers.
Since neither root vanishes, [Bel17, 12 April 2017, pp. 1, 6–7](../../literature/pdf/Bel17--author-2017.pdf#page=6) gives
\[
  \varphi(q)=[\mathbb Q(\alpha/\beta):\mathbb Q]\le18\cdot18=324,
  \qquad q=\operatorname{ord}(\alpha/\beta).
\]
For \(r^k\Vert q\), multiplicativity gives \(\varphi(r^k)\le\varphi(q)\), and \(r/(r-1)\le2\) gives \(r^k\le648\).
Hence \(q\mid N=\operatorname{lcm}(1,\ldots,648)\), including \(q=1\).
Only the ratio order must divide \(N\).

I checked [Harvey–Sutherland, HS14, p. 257, (1.1)](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/5B804435BD9D57CBCFB1D0C4949D7B36/S1461157014000187a.pdf/computing-hassewitt-matrices-of-hyperelliptic-curves-in-average-polynomial-time.pdf#page=1).
Both degree-twenty equations satisfy the odd good-prime hypotheses, with leading and constant coefficients one.
The source uses exactly \(131r-s\) and \((131-1)/2=65\).
Its sign cancels the reversal of \(H_i-UI\), giving (3).
The larger prime bound for recovering a trace is irrelevant.

At one common place over 131, integrality permits reduction of the entire split polynomial.
Constants \(28,7\) give exactly nine unit roots in each multiset.
Their reciprocal partners of valuation one are disjoint from them and account for all remaining roots.
An equality of \(N\)-th powers forces equal valuations, and replacing both roots by their reciprocal partners preserves that equality.
We would therefore get a common \(N\)-th power of nonzero reduced roots.
Triangularization gives the powered characteristic polynomials even for repeated roots and even though \(131\mid N\).
Their resultant \(6\bmod131\) excludes this possibility for every \(b\) in both directions.

### Quotients, orders and the marked classes

Subtracting the leading multiple of \(x^{10}(x+x^{-1})^k\) successively for \(k=10,\ldots,0\) gives the unique monic integral \(T_j\).
A multiple root, or a root at either branch value \(\pm2\) of \(x+x^{-1}\), would give a multiple root upstairs.
The map to \(D_j\) is nonconstant and the extension has degree at most two since \(x^2-ux+1=0\) and \(y=vx^5\).
Reciprocity makes \((1/x,y/x^{10})\) a nontrivial automorphism fixing \(u,v\), so the degree is two.
[Stacks, Theorem 53.2.6](https://stacks.math.columbia.edu/tag/0BY1) applies to these nonsingular projective integral curves over \(\mathbb Q\).
At the two marked points \(1/u=x/(1+x^2)\) vanishes and \(v/u^5=y/(1+x^2)^5\) has the original sign.
Both image residue degrees are one.
[Definition 42.12.1](https://stacks.math.columbia.edu/tag/02R4) and [Lemma 42.18.1](https://stacks.math.columbia.edu/tag/02RT) give pushforward of cycles and descent modulo principal divisors for this proper dominant map over a field between integral curves of equal dimension.
Thus \(Z_j\) maps to \(B_j=[\infty_--\infty_+]\) in the divisor class group, with no degree-two multiplier.
At candidate line 145 [02RS](https://stacks.math.columbia.edu/tag/02RS) is the containing section, while the lemma's own tag is 02RT.
The link and lemma number together identify the correct statement.

The quotient derivative resultants at five and seven are respectively \((1,1)\) and \((3,6)\).
[Mil86, Theorem 11.1, pp. 35–36](../../literature/pdf/Mil86--jacobians.pdf#page=35) gives \(s_k=1+p^k-N_k\) since extension to \(\mathbb F_{p^k}\) replaces Frobenius by its \(k\)-th power.
The logarithmic derivative of \(\prod(1-\alpha_j z)\) gives the indicated minus sign and divisor \(k\).
By Mil86b 12.9 and 19.1 the product of the eight eigenvalues is a nonnegative degree of absolute value \(p^4\).
Complementing \(k\)-subsets and using the reciprocal multiset thus gives \(c_{8-k}=p^{4-k}c_k\).
Evaluation at one is the order by 19.1(b).
The two rational points at infinity count over every extension.

By Mil20 6.10 over \(\mathbb Q_p\) reduction is injective on the prime-to-\(p\) subgroup of each cyclic group generated by a rational torsion point.
The orders at seven have residues \(2,2\bmod5\), and those at five have residues \(1,2\bmod7\).
Thus neither exceptional prime divides the rational torsion order, which consequently divides both orders for its curve.
The gcds are \(4,16\).
The classes \(B_i\) are rational, so torsion even over \(\overline{\mathbb Q}\) would imply \(16B_i=0\).
This bound concerns the quotient Jacobians' rational torsion only.

Such vanishing gives a nonzero function with divisor \(16(\infty_--\infty_+)\).
It is regular on the smooth affine chart, hence belongs to its coordinate ring and has the form \(A(u)+B(u)v\) for polynomials \(A,B\).
The hyperelliptic involution \(v\mapsto-v\) on \(D_i\) interchanges the infinities, so the sum and difference with the conjugate bound each separate pole order by sixteen.
The pole orders of \(u,v\) are one and five, giving degree bounds \(16,11\).
At \(\infty_-\) the uniformizer \(z=1/u\) gives \(v=-z^{-5}g_i(z)\).
A zero of order sixteen requires vanishing through degree 31 after multiplication by \(z^{16}\).
Rows \(17,\ldots,28\) eliminate \(A\) and give exactly twelve equations on the twelve coefficients of the reversed \(B\).
The square root has constant one and denominators powers of two, so the nonzero minors \(6,2\bmod7\) force \(B=0\) in characteristic zero, also over the algebraic closure.
The remaining polynomial has degree at most sixteen and order at least 32, forcing \(A=0\).
This contradiction proves nontorsion downstairs and hence upstairs.

[Sil24, Theorem 5.4(a)–(b), pp. 25–26](https://swc-math.github.io/aws/2024/2024SilvermanNotes.pdf#page=25) applies over the number field \(\mathbb Q\) with the symmetric ample divisor already checked and the rational \(Z_j\).
Its nonnegativity and exact torsion kernel give strict positivity.
[dJM14, arXiv v1, Proposition 3.3 and proof of Theorem 4.2, pp. 5–6](../../literature/pdf/dJM14--arxiv-v1.pdf#page=5) agree on the global convention and use positivity.
The off-support hypothesis of their local formulas and Theorem 4.2 is unnecessary here because Sil24 applies to all rational points.
No odd-degree model or fixed-place approximation is used.

### Independent verification of J0204

I read the complete [README](../../computations/programs/Yin_J_G0204/readme.md) at SHA-256 `E4DE57B5B5C467AEC125641926082899CDE2F25CD4AC0955E16ECA4316C5DE61` and [certificate.py](../../computations/programs/Yin_J_G0204/certificate.py) at `74157D64E7C546B3F8110195C8BE5C970CDB993111C8E585DB49098D67A5FEE0`.
From the repository root I ran `python -B mathematics/computations/programs/Yin_J_G0204/certificate.py` under Python 3.13.15 and compared all twenty stdout lines with the retained text, with exact agreement.
All inputs are in the program.
The README's explicit `reproduction` anchor and same-name heading give two matches under the repository anchor rule.
The whole-file binding includes lines 27–39 to identify that command unambiguously.

I checked the native arithmetic, including ascending coefficients, modular trimming, long division, monic gcd, row-swap signs and the order of the Sylvester blocks.
The odd coefficients in \(P_m(x)P_m(-x)\) vanish by the factorization into \(1-\alpha^{2m}x^2\).
The descending trace extraction subtracts all binomial terms and checks zero residual.
At five one can drop vanishing leading derivative coefficients in the resultant because the first polynomial is monic.
The traces of matrix powers, modular Newton divisions through nine, interpolation at ten distinct nodes and multiplication by \(t^N\) in the characteristic algebra all have the required dimensions and signs.
Transposing the multiplication matrix preserves its characteristic polynomial.
For the counts the power-basis tuples exhaust the fields once, the square set includes zero, and the zero case contributes one affine point.
I independently tested all eight moduli against every possible monic divisor through half degree by resultants.
The scalar Newton divisions for (4) are integral, the square-root recursion uses \(2^{-1}=4\bmod7\), and the residue powers use the original \(P\).

I made a second exact Python calculation in memory without importing the certificate or taking its outputs as inputs.
The following intermediate values specify the checks.

* I took characteristic polynomials of powers \(2,4,8\) of the companion matrix of \(P\), expanding determinants by subsets of columns.
  Separately, starting from the companion matrix of \(f\), I iterated \(U\mapsto U^2-2I\).
  The three trace minima in ascending order were \((-1,6,3,-5,-1,1)\), \((-1,2,3,-5,-1,1)\) and \((31,34,-5,-13,-1,1)\).
  Lifting each by \(x^5\) and \(x+x^{-1}\) agreed with the respective power polynomial.
  Adjacent products gave both displayed \(T_i\) coefficient for coefficient and reconstructed \(F_i\).
  For monic \(a\) I computed \(\operatorname{Res}(a,b)\) as the determinant of multiplication by \(b\) modulo \(a\), using integer fraction-free elimination.
  This gave the six reduction residues reported above.

* For each \(F_i\) I raised the integer encoding of its least nonnegative coefficients to power 65, with radix larger than the 65th power of their sum, so there were no carries between coefficients.
  The extracted matrices at indices \(131r-s\) gave the entire middle column of the spectra table by determinant expansion.
  Both commute with reversal since the coefficient indices pair to \(1300\).
  I split the matrices into reversal eigenspaces of dimensions five and four, then applied the 118 maximal prime powers through 648 successively.
  For a block of size \(d\) at a step \(m\), I generated the root power sums through \(md\) by the monic polynomial recurrence, and recovered the new polynomial from sums at \(m,2m,\ldots,dm\) by Newton identities.
  The product of the steps is \(N\).
  The resulting degree-five and degree-four factors, respectively, were
  \[
  \begin{array}{c|l|l}
  i & + & -\\ \hline
  1 &(130,8,48,97,86,1)&(1,68,78,68,1)\\
  2 &(130,89,66,130,108,1)&(1,125,60,125,1).
  \end{array}
  \]
  Multiplication recovers every coefficient in the last column, and the multiplication determinant gives resultant six modulo 131 and hence gcd one.

* For \(p=5,7\) I enumerated all monic irreducibles of degrees one to four, excluding roots for degrees above one and also quadratic divisors for quartics.
  Their counts were \((5,10,40,150)\) and \((7,21,112,588)\).
  For each such \(a\) of degree \(d\), the Legendre symbol of \(\operatorname{Res}(a,T_i)\) is the extension-field character at a root of \(a\), since the norm exponent times \((p-1)/2\) is \((p^d-1)/2\).
  Zero gives one closed point of degree \(d\), a nonzero square gives two, and a nonsquare gives one of degree \(2d\).
  Including infinity and retaining degrees through four gave the following closed-point counts \(b_d\) and first coefficients.

  | \(i\) | \(p\) | \(b_1,b_2,b_3,b_4\) | \(c_1,c_2,c_3,c_4\) | Order |
  | --- | --- | --- | --- | --- |
  | 1 | 5 | 8, 10, 36, 129 | 2, 3, 0, −24 | 932 |
  | 1 | 7 | 12, 22, 120, 618 | 4, 11, 32, 108 | 4692 |
  | 2 | 5 | 10, 9, 38, 157 | 4, 9, 14, 24 | 1472 |
  | 2 | 7 | 12, 24, 110, 609 | 4, 13, 30, 84 | 4752 |

  Indeed \(N_k=\sum_{d\mid k}d b_d\) reproduces all sixteen counts in (4).
  Through degree four the logarithmic derivative identifies the coefficient polynomial with \((1-z)(1-pz)\prod_{d=1}^4(1-z^d)^{-b_d}\).
  I expanded that product and used reciprocity for the remaining coefficients.
  Equivalently, writing \(a_r\) for the coefficients of the product before multiplication by the two linear factors, the sum is \(a_4-pa_2\) by cancellation.

* For \(R=z^{10}T_i(1/z)\) the series \(R^{172}\bmod(7,z^{29})\) has square \(R^{344}=R\,R^{343}\equiv R\) since \(343=7^3\) and \(R(0)=1\).
  It therefore gives the required branch through degree 28.
  Integer determinants of the two residue matrices gave \(6,2\bmod7\) in the specified row and column order.
  Finally I raised the original \(10\times10\) companion matrix to \(L=1\,339\,816\,678\,200\) separately modulo \(5,7,131\).
  Each result was the identity, which on the cyclic vector gives the asserted polynomial residue even without a separability assumption.

### Transfer, consequences and limits

For \(e=1+tL>0\) with \(t\in\mathbb Z\) one has \(t\ge0\).
The three congruences imply \(\bar\alpha^e=\bar\alpha\) for each reduction of an integral root of \(P\).
Multiplying the reduced factors with multiplicities gives \(P_{je}\equiv P_j\) for every \(j\ge1\).
In particular \(j=2,4,8\) transfers the two full equations at 131 and the two trace equations at five and seven by integral triangular extraction.
At seven the constant-one recursion transfers every entry of the minors.
Thus the good reductions, spectra, orders and nonvanishing tests used above apply to \(e,2e\).
The characteristic-zero hypotheses were proved for all positive powers.
This includes \(e=1\) and gives an infinite progression without a minimality assertion.

Isogenies over a common number field give isomorphisms on rational Tate modules.
Indeed a finite kernel has zero Tate module and the dimensions agree by [Mil86b, Proposition 8.1](https://www.jmilne.org/math/xnotes/AVs.pdf#page=12).
A common positive-dimensional geometric isogeny factor would therefore give a common nonzero summand after a single finite extension and contradict the spectral exclusion.
On the smooth product of the curves a correspondence divisor is Cartier by [local factoriality](https://stacks.math.columbia.edu/tag/0AG0).
Normalizing its line bundle at the marked base points by pullbacks from the factors does not change the action on degree-zero classes.
On every \(\{x\}\times X_{\rm target}\) the source pullback is trivial and the target pullback has constant class, which cancels on differences.
[Mil86, Theorem 1.2](../../literature/pdf/Mil86--jacobians.pdf#page=3) and [Corollary 6.3](../../literature/pdf/Mil86--jacobians.pdf#page=20) identify the normalized action with a Jacobian homomorphism.
It is zero in either direction, whereas a nonzero multiple of either marked point is still nontorsion.
This excludes the proposed action in every degree, including modulo torsion.

I accept the established source statements at the indicated editions, passages and applications, without an independent audit of their original proofs.
I used the cited Stacks HTML passages as read on 2026-12-12 UTC.
The proof's source premises are sufficient, with the precise correspondence reference and section-versus-lemma distinction above.
After my own checks I compared [R1521](Yin_R_G1521_v1.md#finding) on the charts, [R1524](Yin_R_G1524_v1.md#finding) on the translate and [R1528](Yin_R_G1528_v1.md#finding) on Sil24.
The [self-review of C0227](Yin_R_G0512_v1.md#current-matrix-realization-finding) concerns the polynomial identification here.
No earlier verdict supplies the new calculation or the separation argument.
The [v16 comparison](../../claims/Yin_C_G0858_v16.md#comparison) is motivation only.
Neither its estimates nor the v9 determinant limit enters, and the links back from J0204 describe the application of its finite data without assuming (1).

This is a fixed-input mathematical and computational review, without proof-assistant verification or coverage of subsequent changes.
It gives no claim for all exponents or all Salem inputs and no quantitative uniform lower bound for heights.
Since \(m(P_e)=e\,m(P)>0\) grows with \(e\), this example does not settle the [unrestricted alternative](../../tasks/Yin_T_G0002_v1.md#contract) or constitute a completion review of [G0001](../../tasks/Yin_T_G0001_v1.md#contract).

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0858_v20.md#statement) | Entire (1), positive exponents in the given class, both directions, marked classes, normalization and correspondence consequence. |
| [Finding](#finding) | [Salem input](../../claims/Yin_C_G0858_v20.md#input) | Irreducibility, signature, all powers, disjointness, models, genera and good reduction. |
| [Finding](#finding) | [Frobenius](../../claims/Yin_C_G0858_v20.md#frobenius) | Field of definition, Tate realization, arithmetic Frobenius, spectral necessity, ratio and bound (2). |
| [Finding](#finding) | [Unit roots](../../claims/Yin_C_G0858_v20.md#spectra) | Congruence (3), all coefficients, valuation pairing, powering, resultant and both Hom groups. |
| [Finding](#finding) | [Quotients](../../claims/Yin_C_G0858_v20.md#quotients) | Equations, degree, extension, signs, norm on classes, both trace polynomials and good primes. |
| [Finding](#finding) | [Orders](../../claims/Yin_C_G0858_v20.md#orders) | Entire (4), trace and reciprocal conventions, group orders and rational torsion bounds. |
| [Finding](#finding) | [Infinity](../../claims/Yin_C_G0858_v20.md#infinity) | Principal divisor obstruction, both degree bounds, order 32, two minors, nontorsion and positivity. |
| [Finding](#finding) | [Progression](../../claims/Yin_C_G0858_v20.md#progression) | Sufficiency of the stated period and transfer of all necessary tests with multiplicities. |
| [Finding](#finding) | [Consequences](../../claims/Yin_C_G0858_v20.md#limits) | Common factor, universal action obstruction, fixed measure, source and computation limits. |
| [Finding](#finding) | [J0204 entrance](../../computations/programs/Yin_J_G0204/readme.md) | Whole hashed README including Reproduction, lines 27–39, and observed stdout. |
| [Finding](#finding) | [J0204 scope](../../computations/programs/Yin_J_G0204/readme.md#scope) | One input, two pairs of branch orbits, three primes and geometric applications. |
| [Finding](#finding) | [J0204 files](../../computations/programs/Yin_J_G0204/readme.md#files) | Native program, embedded polynomial, field and exponent inputs, coefficient ordering. |
| [Finding](#finding) | [J0204 spectra](../../computations/programs/Yin_J_G0204/readme.md#spectra) | Squared orbits, trace extraction, reduction, both original and powered characteristic calculations and separation. |
| [Finding](#finding) | [J0204 counts](../../computations/programs/Yin_J_G0204/readme.md#counts) | Eight fields, both character methods, infinity contributions, orders, minors and period method. |
| [Finding](#finding) | [J0204 witnesses](../../computations/programs/Yin_J_G0204/readme.md#results) | All twenty lines, recomputed independently at the reported primes, degrees and exponents. |
| [Finding](#finding) | [J0204 native program](../../computations/programs/Yin_J_G0204/certificate.py) | Entire source at the stated hash, executable checks, exact replay and independent arithmetic comparison. |
| [Finding](#finding) | [C0227 v1](../../claims/Yin_C_G0227_v1.md#exact-coarse-bounds-for-the-lehmer-root) | Identification of the input polynomial and trace only. |
| [Finding](#finding) | [C0858 v8 inputs](../../claims/Yin_C_G0858_v8.md#statement) | Powered polynomial hypotheses and degree convention for the original curves. |
| [Finding](#finding) | [C0858 v8 charts](../../claims/Yin_C_G0858_v8.md#model) | Genus argument in both even degrees and branch divisor formulas for the original curves. |
| [Finding](#finding) | [C0858 v9 definition](../../claims/Yin_C_G0858_v9.md#statement) | Marked difference and one logarithmic theta height for the powered input. |
| [Finding](#finding) | [C0858 v9 translate](../../claims/Yin_C_G0858_v9.md#translate) | Rational symmetric ample translate in genus nine. |
| [Finding](#finding) | [Smy08 U001](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Total logarithmic measure with multiplicity, arXiv v2 (2) and (5). |
| [Finding](#finding) | [Bel17 U001](../literature/Bel17/Yin_U001.md#bel17-u001) | Degree of a primitive root of unity and the prime-power estimate, pp. 1 and 6–7. |
| [Finding](#finding) | [Mil86 U001, Jacobians](../literature/Mil86/Yin_U001.md#jacobian) | Theorem 8.1 and smooth base change for the two pointed families. |
| [Finding](#finding) | [Mil86 U001, theta](../literature/Mil86/Yin_U001.md#polarization) | Theorems 5.1(a), 6.6 and Summary 6.11 for the effective divisor and its translates. |
| [Finding](#finding) | [Mil86, correspondence](../../literature/pdf/Mil86--jacobians.pdf#page=20) | June 2021, Theorem 1.2 and Corollary 6.3, pp. 3 and 20, action on degree-zero classes. |
| [Finding](#finding) | [Mil86, counts](../../literature/pdf/Mil86--jacobians.pdf#page=35) | June 2021, Theorem 11.1, pp. 35–36, curves over all four extensions for each prime. |
| [Finding](#finding) | [Mil86b](../../literature/references.bib) | Mil86b, Abelian Varieties, January 2022, 8.1, 12.5, 12.9 and 19.1, pp. 12, 21, 23 and 40–41, isogenies, Hom injection, degree, Weil roots and orders. |
| [Finding](#finding) | [Mil20](../../literature/references.bib) | Mil20, Complex Multiplication v0.10, 6.10–11, pp. 50–51, henselian specialization, unramified Tate action and prime-to-residue-characteristic rational torsion. |
| [Finding](#finding) | [HS14](../../literature/references.bib) | HS14, published p. 257, matrix convention and (1.1) only, at genus nine and prime 131. |
| [Finding](#finding) | [The26b U006](../literature/The26b/Yin_U006.md#the26b-u006) | Theorem 53.2.6 on extending maps and Lemma 53.5.2 on duality for the theta translate. |
| [Finding](#finding) | [The26b, models](../../literature/references.bib) | The26b, Stacks 00T1, 0B3I and 01XD for smoothness, projectivity and the affine cover, 0AG0 for divisors on the smooth product. |
| [Finding](#finding) | [The26b, pushforward](../../literature/references.bib) | The26b, Stacks 02R4 and 02RT in the setting 02QL, including rational point coefficients and principal divisors. |
| [Finding](#finding) | [dJM14 U001, convention](../literature/dJM14/Yin_U001.md#normalization) | One symmetric divisor and the global logarithmic normalization in Proposition 3.3. |
| [Finding](#finding) | [dJM14 U001, positivity](../literature/dJM14/Yin_U001.md#approximation) | Positivity used in the proof of Theorem 4.2, without invoking its off-support conclusion. |
| [Finding](#finding) | [Sil24](../../literature/references.bib) | Sil24, Arizona Winter School 2024, Theorem 5.4(a)–(b), pp. 25–26, ample symmetric height and torsion kernel over a number field. |
| [Finding](#finding) | [R1528 source locator](Yin_R_G1528_v1.md#finding) | Comparison only with the cited Sil24 passage after direct verification. |
