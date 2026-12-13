---
author: Yin
---
# Independent review of scalar Witt jet interpolation and the component estimates in C928 v12

<a id="finding"></a>
## Whole-proof finding

**The proof is valid at the stated scope.**
I found no unresolved mathematical dependency in [Yin_C_G0928_v12](../../claims/Yin_C_G0928_v12.md#statement).
This finding supports the scalar theorem with (8)–(9), its consequence for repetitions and the component results through (10).
Equation (10) bounds the order needed to span the extension of the component's constant row space to its function field.
It gives no prescribed fraction of that space at an earlier order.
This finding makes no adoption or completion decision.

At `2026-12-13T06:48` UTC I completed this review for Sheng Yin as an independent Codex reviewer outside proof development, with no proposer discussion.
I inspected all 508 lines of the fixed candidate, SHA-256 `3775F28493454F067C7B8B1A4DA38058673AD176CCBEEC2F99632D2D74FFA08D`.
I first checked the statement, proof, v4 inputs and original source passages and formed my findings before consulting the [v4 decision](../../claims/Yin_C_G0928_v4.md#decision-bounded-rows-and-projection) and [R1674](Yin_R_G1674_v1.md#finding).
The first 357 lines of v4 reproduce the reviewed SHA-256 `E1370B4372F4B48F1673AD3153308770AA8D4EA9D6EC76B139DDD4A1C100236B`.
I then compared the earlier coverage and inspected references to these interfaces in other materials.
I used no companion conclusion to establish any step.
This is a mathematical proof review without proof-assistant verification.

### Quantifiers and conventions

Fix positive integers \(f,s\), positive \(A,\rho\), a finite ordered list in \(\mathbb Q^f\), and for each proposed target \(i\) an integer \(T_i\ge1\) with \(\rho T_i\ge2\) and fixed rational prefix ratios \(\xi_{ij}\).
The only required separations among the ratios are \(\xi_{ij}\ne\xi_{ii}\) for \(j<i\).
At each prime in the unbounded set for a successful \(i\), a single pair \(g,h\) of formal scalar polynomials over \(\mathbb F_p\) of weighted degree at most \(AT_iP\), where \(P=p^{s-1}\), must satisfy
\[
 h(z_i)\ne0,\qquad \operatorname{ind}_{z_j}(g-\xi_{ij}h)>\rho T_iP\quad(1\le j\le i).
\]
The list, scales and ratios precede the primes, while the pair may vary with the prime and target.
Equality through the real cutoff \(\rho T_iP\) means strictly greater index for the difference, including when the cutoff is integral.

In [v4](../../claims/Yin_C_G0928_v4.md#witt) the ghost recursion is integral because raising congruent inputs modulo \(p^u\), \(u\ge1\), to the \(p\)-th power gains a power of \(p\).
Thus the earlier terms \(p^i A_i^{p^{j-i}}\) account for the operation on the \(j\)-th ghosts modulo \(p^j\).
Triangularity over \(\mathbb Q\) gives the ring identities before reduction and the recursion gives the joint homogeneity of addition, separate homogeneity of multiplication and compatibility with truncation.
The ghosts of \(pX\) and of the shifted slotwise \(p\)-th powers differ in level \(j\) by \(p^{j+1}X_j\), which gives equality of the slots modulo \(p\) by the same powering estimate.
The unit therefore has order \(p^s\), giving the integer isomorphism by cardinality.
This includes \(s=1\) and permits all denominators prime to \(p\).
Rational coordinates and ring coefficients use this map, while the scalar ratios reduce in \(\mathbb F_p\).

Two successful indices cannot have the same label since the later pair would give two different values for \(g/h\) at that label for all sufficiently large allowed primes.
Restricting to successful indices preserves the required prefix jets.
For fixed ratios with repetitions one can first choose one successful occurrence per distinct ratio in the induced order, which restores exactly the inequalities needed.
The single-target example works because at the earlier points the first base slot translates to the increment alone, and \(\lfloor\rho T_iP\rfloor+1\le2\rho T_iP\).
The target has \(h=1\), and for \(f\ge2\) the displayed hyperplane has arbitrarily many distinct rational points.

### Projection with a uniform ratio

Associativity gives the double extraction formula by comparing coefficients of two increments.
Homogeneity forces their weights to add, and convolution gives the product rule.
Thus an extraction of weight \(w\) costs at most \(w\) in index and lowers the polynomial degree bound by \(w\).
Start with degree at most \(aP\) and index at least \(\delta P\) at the indicated points on \(l\) vectors, with \(R=\max(1,a/\delta)\).
For a pure penultimate increment \(t\), the last ghost gives the carry \((x^p+t^p-(x+t)^p)/p\) before reduction, also with nonzero earlier slots.
Hence \(D_x=\partial_x-x^{p-1}\partial_Y\) has weight \(P/p\).
Its \(p\)-th iterate is a derivation by the binomial formula, taking \(Y\) to \(-(p-1)!=1\) by inverse pairing and killing the other generators.

For \(b=\deg_Y F\le a<p\), \(D_x\) preserves the coefficient field omitting \(Y\).
A first dependence through row \(b\) would give a stable span of dimension at most \(b\) containing \(\partial_Y^jF\) for \(0\le j\le b\), whose degrees \(b-j\) are distinct.
The change to coefficients at \(Y+u\) is unit triangular, so the determinant is nonzero, independent of \(Y\) and of weighted degree at most \((b+1)aP\).
Truncation preserves its index after projection.
The entry in row \(i\) and column \(j\) uses extraction weight \((i/p+j)P\).
When \(b/p\le\delta/2\), each of the \(n=\min(b+1,1+\lfloor\delta/4\rfloor)\) low columns therefore costs at most \(3\delta P/4\).
Every product in the determinant therefore has index at least \(n\delta P/4\).
The new ratio is \(4a/\delta\) for \(n=b+1\), including \(b=0\).
Otherwise \(b+1\le2a\) and \(n\ge\delta/4\), giving at most \(32(a/\delta)^2\).
This permits each of the \(l\) updates \(R\mapsto32R^2\) at the same scale \(P\).

After all removals, use the updated \(a,\delta\) and \(k=\lceil2l/\delta\rceil\).
Separation of exponents modulo \(p\) in \(F^k\) works over the prime field and gives some \(H_I\ne0\).
The triangular change to slot differences and its inverse preserve the ideal of the individual increment \(p\)-th powers by Frobenius.
Ordinary shifts then give an invertible change of the truncated monomial basis.
The largest surviving weight is \(l(p-1)\sum_{j=0}^{s-2}p^j=l(P-1)\), and \(H_I(U+\Xi)^p\) reduces to \(H_I(U)^p\).
Consequently \(H_I^p\) is a polynomial combination of extractions of weight at most \(l(P-1)\) and has index at least \(k\delta P-l(P-1)\ge k\delta P/2\).
Taking the Frobenius root divides degree and index by \(p\), giving factors \(ka,k\delta/2\) at scale \(P/p\).
This accounts for the doubling in each of the \(s-1\) rounds.
At length one \(k=\lceil lp/\delta\rceil\) gives \(k\delta>l(p-1)\), so a nonzero \(H_I\) vanishes on the projected points and has degree at most \(la/\delta+a/p\).
For \(p>a\) this gives the ceiling in (2), also when \(s=1\) initially.
Only finitely many intermediate integer degrees \(b\) can arise recursively for fixed \(l,s,a,\delta\), so the threshold works for varying polynomials.
This uses only the pointwise consequence of v4 (5).

### The fibres and the selected field

Successive monic division in (3) gives a free basis of \(D\) monomials \(Y^I\).
Reducing from the last variable backwards cannot increase total degree because each monic equation has total degree \(d_j\).
The entry from \(I\) to \(I'\) for multiplication by a polynomial of degree \(m\) thus costs at most \(m+|I|-|I'|\).
The shifts cancel in determinant terms, giving \(\deg\Delta\le DL\) from \(\deg J_0\le L\).
A full simple fibre splits by successive interpolation.
Conversely a zero diagonal derivative at any partial root would extend by monicity to a point killing \(J_0\), impossible when \(\Delta\ne0\).
Thus the determinant condition controls the entire fibre.

A rational linear form separates each of the finitely many fibres by avoiding finitely many proper linear conditions, even when the points are algebraic.
The determinant estimate gives total degree \(D\) for the monic \(\Phi\).
Interpolation makes the powers of \(Z\) a basis on each indicated fibre and hence generically.
The basis determinant, \(\Delta\) and the discriminant of \(\Phi\) remain nonzero at the labels away from finitely many primes, as do the determinants of the coordinate changes.
The empty system gives \(D=1,L=0,\Delta=1,\Phi=X\).
For a nonempty label set the generic algebra is a product of separable fields.

Clearing content in the polynomial coefficient ring gives monic polynomial factors, since reduction at any prime divisor preserves nonvanishing of a product of primitive polynomials.
Total degrees add and each factor has total degree at least its degree in \(X\), so equality holds for each.
At each labelled point exactly one factor \(\phi\) vanishes by simplicity.
Its formal root at \(u_i+V\) with the specified rational constant term requires division only by the fixed nonzero \(\phi_X(u_i,\ell(y_i))\) beyond the original denominators.
For \(e=\deg_X\phi\), a rational dependence of the substituted monomials of total degree below \(e\) would contradict minimality over \(\mathbb Q(U)\), since the free substitution is injective.
A finite coefficient minor witnesses independence and survives all sufficiently large reductions.
It also survives every subsequent extension of constants.
A proper factorization over the enlarged rational function field would have a polynomial factor of total degree below \(e\) killing this root in a power series domain, contradicting the minor.
Independent higher slots preserve irreducibility.
This proves the prime-independent partition into at most \(D\) classes and the geometric irreducibility needed in (10) for every factor meeting a label.

### Lifts, specialization and derivatives

The entries of \(m_{J_0}\) cost at most \(2L\).
The adjugate column for the unit, its basis monomials, the adjugate of \(J\) and the inverse symbol respectively cost \(2L(D-1),L,L,1\).
Thus \(J^{-1}\) has expression bound \(2DL+1\).
At level \(j>0\) two vectors agreeing below \(j\) have ordinary slot difference there under Witt subtraction.
The product ghost divided by \(p^j\) for a change supported from \(j\) onwards gives the multiplier \(c^{p^j}\) for a factor of base \(c\).
The product of two such changes has zero slot there.
This gives the entrywise Frobenius twist of \(J\) for the new unknowns, with inverse cost \((2DL+1)p^j\).
The known terms cost at most \(dC_{j-1}p^j\) by homogeneity, proving (4) with \(C_0=1\).
Uniqueness recovers the integer-map values at every rational label.
The inverse rational linear transformation has ring degree one, so the restriction of degree \(aP\) has expression bound \(C_{s-1}aP\).

The base formal solution exists uniquely in each positive degree by the invertible Jacobian, and \(\Delta\) translates to a unit.
Translation extends to the generic algebra because a nonzero base denominator has invertible constant term there.
The factor idempotents stay fixed in the product of power series domains.
Uniqueness through the original simple root in two sets of variables gives composition by Witt addition, hence (5) with exactly the sum of weights.
At a label, free translation is a polynomial automorphism and the formal root on its branch satisfies \(\phi\) because all other factors are units there.
This embeds \(E\) into \(\operatorname{Frac}(k[[\Xi]])\).
Regular representatives give actual series on that branch, independent of the representative.
One need not evaluate arbitrary field denominators at the label.

For order preservation the dependent changes are Witt differences.
In the difference of the equations each term contains an increment.
With the unknown level-\(j\) changes set to zero, separate homogeneity in one increment factor and homogeneity of addition give minimum weight \(p^j\) by induction from the unchanged constant terms.
Restoring the unknowns uses \(J(U+\Xi_0,\tau_\Xi Y)^{(p^j)}\) since the two inputs being compared now agree through the translated lower levels.
Its inverse has nonnegative increment weights by the invertible constant term.
The inverse linear coordinate change preserves these minima, so substituting in any original jet loses no order.
By (5) the subsequent loss for a derivative is at most its weight.

For (6) put \(c=d+2DL+1\).
At positive ordinary base degree \(q\), after removing the linear unknown, a lone free increment costs zero.
A term with \(t\ge2\) increments of total degree \(q\) costs at most \(c(2q-t)\) from the earlier solutions, counting a free increment of degree one within this bound.
The polynomial expansion and the inverse Jacobian add at most \(c\), proving \(c(2q-1)\) for the change in \(Y\).
A term with \(t\le q\) factors of the change in \(\Delta\) costs at most \(1+(2DL+1)t\) in the reciprocal series.
Together with joint homogeneity on free slots this gives \(M+2cw\) by distributing the extracted weight \(w\) among the factors.
The calculation uses coefficient extraction in all characteristics.

### The component norm and constancy

Let \(m=\lfloor M\rfloor\) and \(H=(2DL+1)m\).
A monomial with \(q\) inverse symbols has remaining weight at most \(m-q\), so multiplying by \(\Delta^m\) gives weight at most \((1+2DL)(m-q)\).
In the full free algebra the characteristic polynomial of this cleared element has weighted degree \(DH\) with characteristic variable of weight \(H\), by the same cancellation of basis shifts and the monic term.
The characteristic polynomials on the field factors are monic polynomial factors by primitivity.
Their weighted degrees add in a domain, and their monic terms already account for \(DH\).
Thus the component determinant has degree at most \(eH\), also for \(H=0\) and with extra scalar parameters of weight zero.
It is nonzero for a nonzero image in \(E\).

After translation at a label, all the roots of \(\Phi\) lift separately over the algebraic closure of the coefficient field.
The powers of \(Z\) remain a basis and the differences between roots are units.
Passing to the fraction field identifies the determinant on \(E\) with the product over precisely the roots of \(\phi\) by interpolation.
Every factor is regular, one is the specified branch and \(\Delta^m\) is a unit.
The projected norm therefore has at least the index on that branch, even if other branches also vanish.

For \(u=b_1/b_2\) the determinant of \(Z'\widehat b_2-\widehat b_1\) divided by that of \(\widehat b_2\) gives the characteristic polynomial of multiplication by \(u\) with the asserted common degree bounds.
The translated basis over \(K[[\Xi]]\) is invertible since it reduces to the original basis.
In that basis the matrix of multiplication by \(\tau_\Xi u\) is the translate of the original matrix.
Consequently the characteristic coefficients inherit the vanishing of the positive derivatives through weight \(P\).
After higher levels have been eliminated, a pure change in level \(j\) tests ordinary orders through \(p^{s-1-j}\).
For a nonzero reduced fraction \(A(y)/B(y)\), \(A'B=AB'\) forces both derivatives to vanish by coprimality and the degree drop.
The polynomials are in \(y^p\), still coprime in that variable.
Successively testing orders \(p,p^2,\ldots,p^{s-1-j}\) when available forces exponents divisible by \(p^{s-j}\).
The individual degrees are at most \(eH/p^j<p^{s-j}\) by (7), so the coefficient is independent of \(y\).
Zero coefficients require no argument.
Descending through every slot gives coefficients in \(k\), hence \(u\) algebraic over \(k\).
In the rational branch embedding, splitting an annihilating polynomial over \(\bar k\) makes the quotient of series a scalar, and a nonzero denominator coefficient puts that scalar in \(k\).

### Matrix statements and the generic bound (10)

Expanding the entries in a \(k\)-basis of their finite span gives the minimal \(W\) by testing constant linear functionals.
These equations persist at regular specializations, and every derivative row belongs to \(EW\).
At \(V_j=V_{j+1}\) the product rule on arbitrary \(E\)-coefficients and (5) on generators give stability through weight \(P\).
The positive derivatives of a basis normalized in pivot columns vanish there, so injectivity of projection onto those columns makes them zero.
For \(v=\dim_E V_j>0\) the normalized entries are quotients of \(v\)-row minors by column replacement in the pivot determinant.
Each term costs at most \(v(M+2cjP)\).
When (7) holds with this bound the normalized rows are constant, giving equality with \(EW\) by minimality.
When \(v=0\) the original rows vanish.
For fixed dimensions one need only reach the first equality or full span within the number of columns, so \(M=O(P)\) permits the threshold for this finite range of \(j\).

For (10) the stronger input is irreducibility over the first copy \(E\) as constant field, already verified by the finite minor.
With new slots \(\mathbf U'\), \(E\otimes_k k(\mathbf U')\) is the localization of \(E[\mathbf U']\) at nonzero \(k\)-polynomials.
It injects into \(E(\mathbf U')\), and adjoining the second root preserves injectivity because its powers of orders \(0,\ldots,e-1\) remain a basis there.
This verifies the map \(E\otimes_k E\hookrightarrow E'\).

Take a column \(v\in V(eH)^\perp\) over the first copy, using the ordinary row-column pairing.
Its entries have weight zero in the second variables and remain fixed during translation.
If a second-copy row paired with \(v\) were nonzero, its cleared norm would be a nonzero polynomial in \(E[\mathbf U']\) of weight at most \(eH\).
At the first generic point the discriminant of \(\Phi\), the basis determinant and \(\Delta\) are nonzero since the free slots are algebraically independent over \(k\).
The splitting argument over \(\bar E\) thus applies, with the branch through the first dependent coordinates giving exactly \((\tau_\Xi G_b)v\).
Its index exceeds \(eH\) by the choice of \(v\).
The norm would have that same lower bound, impossible since \(\mathbf U'\mapsto\mathbf U+\Xi\) is an invertible polynomial substitution over \(E\) that cannot raise weighted degree.
Hence all row products vanish in \(E'\).
The tensor injection makes the second-copy basis of the entry span linearly independent over the first \(E\), so \(v\) annihilates every coefficient row.
Equality of annihilators proves (10) at \(e(2DL+1)\lfloor M\rfloor\) without (7) or a matrix dimension factor.

The distinction between spanning and truncating a series is substantive.
For instance at length one the cover \(Y^2+Y-U^2=0\) has a simple fibre over zero, and the branch through \((0,0)\) gives the degree-one input \(Y\) order two.
For odd \(p\) this series cannot be polynomial since \(1+4U^2\) has simple roots and would equal \((2Y+1)^2\).
The endpoint (10) permits discarding later rows in a dimension count even in this situation.
It supplies neither a digit-count estimate from [v16](../../claims/Yin_C_G0928_v16.md#growth) nor a guarantee that restriction preserves the original constant space.

### One target, the next cover and the count

In each class use the last retained target \(i\), with \(T=T_i\).
The restriction of \(h\) is nonzero in \(E\) by the value at \(i\), and \(M=C_{s-1}ATP\) suffices for both restrictions.
If \(g/h\in k\), then \(g=\xi_{ii}h\) on the component by this value and the target jet.
Each earlier difference \(\xi_{ii}-\xi_{ij}\) survives all sufficiently large reductions, so \(b=h\) has index \(>\rho TP\) there.

Otherwise (7) holds once \(p>e(2DL+1)C_{s-1}AT\) and the cover is good.
Vanishing of all the indicated cross products would make
\[
  \tau_\Xi(g/h)-g/h
   =\frac{h\,\tau_\Xi g-g\,\tau_\Xi h}{h\,\tau_\Xi h}
\]
zero through weight \(P\), since the denominator is a unit over the generic field.
This contradicts the constancy test.
Choose one nonzero cross product \(b=h\partial^{[\alpha]}g-g\partial^{[\alpha]}h\) with \(0<w=\operatorname{wt}(\alpha)\le P\) for the whole class at that prime.
At each earlier label replacing \(g\) by \(g-\xi_{ij}h\) cancels the extra terms exactly.
Regularity and (5) now give index \(>\rho TP-w\ge(\rho T-1)P\ge\rho TP/2\), with no division at the label, even at \(\rho T=2\).

In both cases the expression costs at most \((2C_{s-1}AT+2c)P\).
With \(e\le D\) the norm and (2) apply with
\[
 a=D(2DL+1)(2C_{s-1}AT+2c),\qquad \delta=\rho T/2,\qquad
 \frac a\delta\le D(2DL+1)(4C_{s-1}A/\rho+2c).
\]
Here \(4c/(\rho T)\le2c\), which gives precisely (8) by monotonicity.
The resulting degree bound is fixed as the prime varies.
Full column rank of the rational evaluation matrix through degree \(B_*\) would persist by one nonzero minor at all sufficiently large good primes, contradicting the nonzero polynomial obtained on the unbounded target set.
This proves rational descent, including the single-target assertion in the empty cover where duplicate earlier points need only be counted once.

For \(l>1\) and nonempty earlier set, one rational direction avoids the zeros of every first nonzero homogeneous Taylor part.
At multiplicity \(a'\) the derivative of order \(a'-1\) has a simple zero there, since the next directional derivative is nonzero in characteristic zero.
Exactly one rational irreducible factor passes through such a point, with multiplicity one and nonzero gradient.
There are at most \(B_*\) choices of order and at most \(B_*\) factors per order.

For each group and each point \(u_i\), the prime \(F\) does not divide \(\Delta\) since \(\Delta(u_i)\ne0\).
The substitution \(U=u_i+tV\) is invertible with \(t\) inverted.
Further localization to \(\mathbb Q(V)[t,t^{-1}]\) makes \(F\) a unit or keeps it prime and unable to divide \(\Delta\), since in the latter case no inverted element belongs to its prime ideal.
The root \(t=0\) omitted by localization is simple by \(\nabla F(u_i)\cdot V\ne0\) and avoids \(\Delta\).
Thus the line polynomial is squarefree by characteristic zero, including the case with only the root zero.
Bézout identities with the derivative and with \(\Delta\) survive outside finitely many denominator zero sets.
Avoiding these, the zero set of the leading form and the finitely many lines of differences is possible over \(\mathbb Q\) since \(l>1\).
The new projections are distinct and the new monic equation has degree \(d'=\deg F\) with \(1\le d'\le B_*\).
The old equations keep their degrees and monicity under this linear change.
All \(d'\) roots over each new projection carry \(D\) simple points, giving the required full \(d'D\)-point fibre.

At \(l=1\) the univariate root bound and distinctness of the projections give at most \(B_*\) earlier labels and one last label per class.
Otherwise its earlier points lie in at most \(B_*^2\) groups, each eligible for the induction with \(l-1\) free variables and degree list \((d',\mathbf d)\).
Each later use restricts the original pair anew through the entire fixed system.
Maximizing over the finitely many integral \(d'\) and multiplying by the class bound \(D\) gives exactly \(D(1+B_*^2\max_{1\le d'\le B_*}N(l-1,(d',\mathbf d)))\) for \(l>1\), with base case \(D(1+B_*)\).
The empty list satisfies (9) automatically.
The initial empty system yields \(N(f,())\) depending only on \(f,s,A/\rho\).
Prime exclusions can depend on the list, the rational choices and the individual scales.
Every new node may use its target's unbounded set afresh, so no intersection of such sets is assumed.

### Source completeness and scope

I checked the [11 December 2026 edition of Ope26l](../literature/Ope26l/readme.md) directly at [§§2.1–2.3, pp. 9–12](../../literature/pdf/Ope26l.pdf#page=9) and [§3.3, Lemma 3.4, pp. 15–16](../../literature/pdf/Ope26l.pdf#page=15).
Equation (2.2) is the matrix model.
The ring laws and integer map occur around Lemma 2.2, whose degree estimate concerns ring substitution.
The local argument treats length one, rational labels and implicit solutions explicitly.
Lemma 3.4 supplies the last-slot determinant and Frobenius method with separate scale dependence.
The use of several columns for a bound in terms of the ratio is justified in v4 and above.

I also checked the cited Stacks Project statements and constructions in The26b, revision `ed88ff78` compiled 14 July 2026.
[Tag 04GM, Lemma 10.153.9, p. 416](../../literature/pdf/The26b--algebra-20261002.pdf#page=416) lifts simple roots in complete local rings.
[Tag 0BD2, Lemma 31.18.6, p. 36](../../literature/pdf/The26b--divisors-20260930.pdf#page=36) constructs the norm by multiplication determinants for finite locally free maps and gives base change.
These comparisons match formal lifting over fields and the finite free algebra respectively.
The solution over \(\mathcal A\), degree estimate on a single factor and branch index inequality are justified locally.
For the polynomial rings over fields used in the primitive factor argument I checked [Tag 0BC1, Lemma 10.120.10, p. 290](../../literature/pdf/The26b--algebra-20261002.pdf#page=290) on unique factorization.
I found the substantive source identifications adequate at these uses.
I did not audit the rest of the sources or their full dependency chains.

Neither the external obstruction theorem, tensor functionals nor any companion application is a premise.
I do not assess other versions as a whole, the [strategy](../../strategies/Yin_S_G0015.md#next-step) or general growing matrices of bounded aspect ratio.
The link labelled G0001 in v12 goes to the [common contract](../../tasks/Yin_T_G0002_v1.md#contract) adopted by [Yin's individual Task](../../tasks/Yin_T_G0001_v1.md#task-coordination).
The scalar bound does not decide the unrestricted Mahler gap.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Scalar theorem](../../claims/Yin_C_G0928_v12.md#statement) | All quantifiers and hypotheses of (1), uniform count, repetitions and the single-target example. |
| [Finding](#finding) | [Sources and inputs](../../claims/Yin_C_G0928_v12.md#inputs) | Actual v4 uses, Ope26l conventions and methods, The26b comparisons and limits above. |
| [Finding](#finding) | [Projection](../../claims/Yin_C_G0928_v12.md#projection) | Entire proof of (2), mixed lengths, determinant columns, extraction, constants, rounding and thresholds. |
| [Finding](#finding) | [Triangular cover](../../claims/Yin_C_G0928_v12.md#cover) | All of (3), free basis, degrees, full fibres, separating element and separability. |
| [Finding](#finding) | [Component stability](../../claims/Yin_C_G0928_v12.md#stable) | Monic factors, rational branches, finite minor, class partition and reduction. |
| [Finding](#finding) | [Field and expressions](../../claims/Yin_C_G0928_v12.md#field) | Localization, field degree, weighted representatives and inverse Jacobian. |
| [Finding](#finding) | [Witt lift](../../claims/Yin_C_G0928_v12.md#lift) | (4), specialization, formal translation, field factors, Witt differences and index preservation. |
| [Finding](#finding) | [Translation derivatives](../../claims/Yin_C_G0928_v12.md#derivatives) | (5)–(6), branch embedding, composition, index loss and coefficient bounds. |
| [Finding](#finding) | [Norm and constants](../../claims/Yin_C_G0928_v12.md#norm) | Clearing, degree and branch index, characteristic coefficients and the full test (7). |
| [Finding](#finding) | [Matrix stabilization](../../claims/Yin_C_G0928_v12.md#matrices) | Minimal constant space, specialization, pivot normalization, minor bounds and prime range. |
| [Finding](#finding) | [Generic spanning](../../claims/Yin_C_G0928_v12.md#full-span) | Entire (10), constant extensions, tensor injection, frozen column, generic norm and scope. |
| [Finding](#finding) | [Single target](../../claims/Yin_C_G0928_v12.md#one-target) | Both quotient cases, cross products, order and degree losses, (8) and rational descent. |
| [Finding](#finding) | [Next cover](../../claims/Yin_C_G0928_v12.md#next-cover) | Multiplicities, factor groups, rational directions, all fibre roots and degree update. |
| [Finding](#finding) | [Uniform recursion](../../claims/Yin_C_G0928_v12.md#recursion) | Full induction (9), root, separate prime sets, uniformity and limitations. |
| [Finding](#finding) | [v4 statement](../../claims/Yin_C_G0928_v4.md#statement) | Degree function and scope of the exceptional hypersurface only. |
| [Finding](#finding) | [v4 source roles](../../claims/Yin_C_G0928_v4.md#origin) | Ope26l conventions and projection method used here. |
| [Finding](#finding) | [v4 Witt laws](../../claims/Yin_C_G0928_v4.md#witt) | Ghost recursion, homogeneity, integer identification and truncation. |
| [Finding](#finding) | [v4 derivatives](../../claims/Yin_C_G0928_v4.md#derivatives) | Jet cutoffs, product, composition (3) and power rule underlying (4). |
| [Finding](#finding) | [v4 projection](../../claims/Yin_C_G0928_v4.md#projection) | Pointwise consequence of (5) with the actual uniform ratio and prime threshold. |
| [Finding](#finding) | [v4 columns](../../claims/Yin_C_G0928_v4.md#columns) | Derivation, coefficient determinant and low-column argument for the index in (6). |
| [Finding](#finding) | [v4 shortening](../../claims/Yin_C_G0928_v4.md#shortening) | Truncated bases and Frobenius extraction in (7) at the pointwise scope. |
| [Finding](#finding) | [v4 row spaces](../../claims/Yin_C_G0928_v4.md#span) | Rational constancy argument and normalization within the proof of (8). |
