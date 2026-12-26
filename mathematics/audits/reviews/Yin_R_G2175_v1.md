---
author: Yin
---

# Independent review of the first coefficient bound for sparse equations

## Finding

**I find the proof of [C0917 v237, (A)](../../claims/Yin_C_G0917_v237.md#statement) complete, including both lemmas and the stated arithmetic consequence.**
For fixed \(r,S\) the bound is uniform in \(b,n,\deg_z Q,\deg X,\deg Y\).
I found no mathematical gap or unresolved necessary premise.
The proof gives no numerical value for the implied constant.
Taylor integrality enters the subsequent elimination, and the existence of equations of bounded support and bounded degree in \(w\) on the hypothetical shrinking families remains open.
There is one attribution follow-up below.

At 2026-12-26T14:24 UTC I made this finding as an independent Codex reviewer for Sheng Yin, the human record author.
I took no part in development or repair.
I inspected the entire working candidate, lines 1–874, 57,830 bytes, SHA-256 `7F49DBAF3A21B70480204CAF7838E77263EF084ECDBB0C99595CCFE6B8A4436F`.
I formed my initial findings from the candidate and the requisite mathematics of the cited inputs in isolation, before consulting the fixed input decisions, earlier findings on those inputs and their source checks.
I received no proposer discussion or defense and consulted no other review of this candidate.
This is a mathematical proof review of the intermediate result, without formal verification, adoption or a Task verdict.

### Approximation and the choice of induction parameter

Failure of (1) at a fixed triple gives a sequence with unbounded ratio chosen to tend to infinity.
An estimate with any fixed constant on an infinite subsequence contradicts that choice.
Minimizing the rational dimension across *all* failing sequences with a fixed triple per sequence allows the next problem to have more variables or higher degrees.
Restriction respects every existing rational dependence modulo eventual equality.
Order zero has a direct bound from \(B(0)=1\), the numerator bound, the monic root bound at zero and the fixed number of powers in (D).
Thus one can assume \(q>0\).

Call the variables with \(e_i/q\to0\) slow.
The remaining ratios, if any, have a common positive lower bound \(\delta\) on a tail, including those tending to infinity.
A discarded homogeneous degree \(l\) with \(l\delta>1\) contributes only above \(q\) since all coefficients in the slow variables are regular.
With no large variables only the constant term is needed.
In the free algebra modulo \(P_0\), the determinant of multiplication by \(P_{0,W}\) at zero is the signed discriminant, by evaluation at the distinct roots.
Clearing original denominators leaves this constant unchanged.
The adjugate and the bound on the reciprocal of the determinant at zero therefore permit normalization at cost \(e^{O(J)}\).
All finite jets use only this inverse, denominators with constant one and fixed polynomial operations.
Uniqueness after evaluation at the selected branch suffices even if evaluation has a kernel.
There is no uniform radius assumption.

### The uniform operator

In the power basis, differentiating \(P_0(x,Y_0)=0\) gives the displayed minus sign, and the matrix of the derivatives of the basis vectors vanishes at zero.
After the shift \(t^{m_\ell}\), \(D=\partial/q\) adds \(\rho_\ell\) on that block.
In particular the shifted evaluation intertwines the iterates even for coincident shifts.

I checked (4) before using it on the universal module.
Projection onto one coordinate and induction control submodules of a finite free module.
In the leading coefficient argument, cancellation leaves a submodule in degrees below the largest chosen degree, including the zero module if that degree is zero.
The polynomial ring, quotient and localization arguments therefore apply to the parameter ring.
The Rees module for the ambient free module has generators in degree zero.
The intersections with \(U\) form a graded submodule, and taking homogeneous parts of finitely many generators still gives finitely many generators.
Above their largest degree every multiplier needed in that degree has coefficient in \(I\).
This gives (4) without assuming that \(U\) is free.

Only the original normalized denominators of \(v,\mathcal M\) are inverted in \(\mathscr A\).
Both \(j_0\) and \(h\) are chosen there before specializing any parameter.
Although \(\mathcal D\) differentiates coefficients, it preserves \(I^a\) and acts on layer \(a\) by the scalars \(\rho_\ell+\omega\cdot\beta\) on \(x^\beta\) in block \(\ell\) for \(|\beta|=a\).
Indeed the coefficients modulo \(I\) are constants for \(\delta_x\) and \(\mathcal M\) raises degree.
The factors of (5) commute and carry the vector through the successive layers.
Since \(p(\mathcal D)v\) is also in the span of the iterates, (4) puts it in \(IU\).
This proves (6) with every \(a_j\) in \(I\), including for \(I=0\).
Clearing a fixed power of the denominator product on the left leaves \(p_*(Z)=p(Z)\) upon setting the variables to zero in (3).
No differentiated multiplier or reciprocal of a specialized parameter enters.
Each of the finitely many factors at \(1\) tends to \(1-\lim\rho_\ell>0\) because \(\beta\) is fixed and the slow weights tend to zero.
Equality or near equality of two different weights causes no loss.

### Dilation and descent

For the identity operator take \(p=1\).
The coefficient at \(q\) of a difference vanishing below \(q\) is multiplied by \(p(1)\), then by \(e^{-1}\).
The quotient rule gives denominator \(B^{j+1}\) for \(D^jF\), so \(B^{k+1}\) suffices for the whole operator before dilation.
At \(\lambda=e^{-1/q}\) the bound \(q(1-\lambda)\ge 1-e^{-1}\) pays for each ordinary derivative in the Euler iterates, including \(q=1\).
The fixed polynomial coefficients are bounded by their lengths on the substituted disk.
This proves (C) at cost \(O(J)\) even in the presence of interior poles.
If \(I_1\) is empty, the holomorphic numerator has the stated coefficient at \(q\), bounded by its supremum.

Otherwise the numerator vanishes below \(m=\min_{I_1}m_\ell\), since the denominator is a unit at zero.
Division by \(t^m\) costs at most \(R^{-m}\) on a circle of radius \(R<1\), and one lets \(R\uparrow1\) for each input.
The same shifted blocks on the target side retain normalized denominators, and dilation preserves the discriminant at zero.
After division, zero shifts need no variable and positive differences can be independent variables before substitution.
Fixing a minimizing index and the zero shifts on a subsequence makes every new exponent a fixed rational combination of the old ones.
The new exponents and \(q-m\) all have ratio tending to zero relative to \(q\).
They lie in a proper subspace of the restricted span because \(q\) does not have this property.
The case \(q=m\) returns directly to order zero.
Otherwise the dimension drops while the divergent ratio survives multiplication of \(c\) by a factor bounded away from zero and enlargement of \(J\) by a fixed factor.

As a test take \(u=j!\), \(v=u^2\), \(q=u^4\) for \(j\ge2\), and
\[
 f=(1+t^{q/2}+t^{q/2+u}+t^{q-v}+t^{q-u}+t^q)\sqrt{1+t^u},
 \qquad F=f+\frac{t^q}{1-2t}.
\]
The chosen square root has value one and its defining monic quadratic has discriminant four at zero.
The numerator \((1-2t)f+t^q\) is bounded on the disk independently of \(j\).
The shifts \(q/2\) and \(q/2+u\) differ by exactly the slow exponent, so their weights can coincide across filtration layers.
The factors at \(1\) still tend to \(1\) or \(1/2\).
The last three shifts leave \(0,v-u,v\) after removing \(q-v\), with new order \(v\).
The old span has basis \(q,v,u\) and the remaining span is contained in that of \(v,u\).
This also tests division with an interior pole of \(F\).

### Scalar bounds, stabilization and the field of germs

For each fixed scalar expression the degrees and number of factors in the products over independent root lists are bounded.
Lexicographic elimination preserves the total degree bound and symmetry in the other lists.
Clearing bounded powers of leading coefficients thus gives integer equations with coefficients of size \(e^{O(K)}\).
For a nonzero polynomial with scalar coefficients, the list for at least one nonzero coefficient omits zero entirely, so the product used to adjoin a root cannot vanish identically.
Zero placeholders are harmless.
Removing initial zero powers and reversing an equation controls the reciprocal of each nonzero entry.
These bounds are per fixed expression, which is enough for any finite list.

The ambient ring of sequences modulo eventual equality can have zero divisors.
In the first countable closure every test against zero and every equality of scalar expressions stabilizes.
An inverse assigned zero at exceptional indices is therefore the field inverse of a nonzero class on a tail.
A polynomial over \(k\) uses finitely many recorded sequences and has stable actual degree on a tail, so its recorded factorization proves algebraic closure.
Signs of all rational combinations distinguish unequal exponents eventually.
Consequently any nonzero finite sum of distinct monomials has its predicted least exponent and nonzero initial coefficient on a tail, and the same holds by division for \(F_0^\times\).
A fraction of nonnegative value can be normalized by the initial term of its denominator without introducing negative exponents.

The second diagonal choice is over countably many expressions and tests against the countable \(\Gamma\).
It preserves the first field and order and decides equality of germ expressions by testing their differences.
Each temporary reciprocal is either zero in the quotient or an actual inverse there.
The field so generated is precisely the finite splitting field, since the finite list of roots factors \(H\) on a tail with nonzero leading coefficient.
For any nonzero algebraic element, a relation over \(F_0\) holds pointwise on a tail with all retained coefficients and that element nonzero.
A minimum attained twice gives one of finitely many slopes in \(W_\Gamma\).
A slope attained infinitely often is eventually integral by the first tests, and its equality with the order is then eventual by the second tests.
This proves value group equality without assuming a fixed minimizing pair in advance.
Normalizing a relation for an integral element by the least coefficient value gives a nonzero residue polynomial over \(k\).
Algebraic closure forces the residue into \(k\).
Positive value of the difference from a residue representative, including an identically zero difference, gives equality of the actual constant coefficients eventually.

### Distinct residues and differentiation

At each step in the root tower the transported minimal polynomial divides \(H\), splits in \(E\) and has distinct roots in characteristic zero.
Counting extensions of embeddings over \(F_0\) and then over the fixed field proves the order and fixed-field assertions, also with repeated factors in \(H\).
If a nonidentity \(\tau\) preserved \(v\), it would fix residues since it fixes \(k\).
The normalizing monomial of \(x-\tau x\ne0\) belongs to \(F_0\) by value group equality.
The cyclic sum of the normalized difference telescopes to zero but has residue equal to a positive integer times a nonzero element of \(k\).
This separates all the valuations \(v\circ\sigma\).

After normalizing a pair to values zero and nonzero, \(x/(1+c_0x)\) is integral at all the conjugate valuations for any rational \(c_0\ne0\) avoiding the finite exceptional set.
Its residue at value zero is distinct from both \(0\) and \(1/c_0\), the two other possibilities.
Each pair then excludes only finitely many rational weights in the polynomial construction of \(y\).
The orbit polynomial is invariant and monic, and all its \(d_0\) distinct roots must be roots of the minimal polynomial of \(y\) over \(F_0\).
Thus the two polynomials agree.
Every conjugate difference is a unit at every conjugate valuation because composition permutes the orbit.
The Vandermonde system for an element integral at all these valuations has an inverse integral at \(v\).
Its solution lies in \(F_0\), hence in \(\mathcal O_0\), proving (8).
For a trivial group \(P_1=W\) and these statements hold in degree one.

Only a basis of \(W_\Gamma\) over \(\mathbb Q\) is used.
The coordinate functions on \(\Gamma\) are additive and rational, so they give derivations of the monomial ring by linear independence and then of its fraction field.
They preserve \(\mathcal O_0\) by the normalized fractions.
The unit \(P_1'(y)\) permits implicit differentiation and (8) gives preservation of \(\mathcal O\).
For (9) the normalized \(x\) need be a unit only at the chosen valuation.
The two fractions in lines 612–614 are integral at every conjugate valuation and units at the chosen one, so their logarithmic derivatives can be subtracted there.
Restoring the monomial adds a rational constant.
This proves (9) separately at each valuation, including for roots with poles.

The specialized derivations need not exist separately on a field at a single index.
For a fixed monomial the weighted sum of the \(D_i\) gives its actual Euler derivative divided by \(q\), since the rational coordinate expansion holds on a tail.
The identity extends by the field rules and differentiation of \(P_1(y)=0\), since \(P_1'(y)\) is eventually a nonzero germ.
Only finitely many equalities and nonvanishing denominators are needed for this computation and the expansion of \(h\).
The numbers \(\gamma_i/q\) are bounded and enter only as numerical multipliers after obtaining the integral power basis coefficients.
No inverse or height bound for those numbers is needed.

Replacing the finitely many positive exponents in the normalized fractions by independent variables preserves their constants and gives the original equations after substitution.
In particular \(P_1\) stays monic and its discriminant at zero is exactly the residue of the original discriminant.
This is a fixed nonzero class in \(k\) with inverse bounded by \(e^{O(K)}\) on a tail.
The selected simple root has the actual constant term of \(y\) and is unique as a formal germ after substitution.
Thus relations among the substituted monomials and any further dilation by \(0<\lambda\le1\) cause no loss in (D).

### Contacts, repeated branches and truncation

Removing the initial powers of \(z,w\) preserves the leading discrepancy coefficient since \(G(0)=1\).
Reduced order zero costs at most \(\ell(Q)\).
In positive order the two extreme coefficients are nonzero polynomials and the specialization at zero vanishes at one.
The exceptional polynomial in v99 is nonzero by generic constant perturbation.
Off its zeros and the two extremes' zeros, the distinct root count is locally constant and multiplicities persist in disjoint disks.
The local analytic labels therefore continue on a punctured disk.
The permutation order divides \(d!\), and the root bounds give at most pole growth after the \(r!\) cover.
This uses no uniform disk or degree bound in \(z\).

Minimum coefficient orders add by multiplication of the nonzero reductions.
Thus (11) cancels the leading coefficient order against precisely the negative root orders.
At each root, the initial equation has at most one minimizing monomial per \(w\)-degree, hence is a nonzero integer polynomial of length at most \(\ell(Q)\).
Its root bound controls the modulus of the initial coefficient of every noncontact difference by \(2+\ell(Q)\).
The remaining factors have finite positive orders since \(Q(z,G)\ne0\).
In (12) one can bound the product of their initial moduli by \((1+\max_{i\in I}|c_i|)^r\), so a divergent ratio in (A) forces (13).
Discarding degrees strictly above \(rq\) gives order strictly above \(rq\) on this unit root.
The remaining exponents still descend to polynomials in \(z\), and removal of a common \(w\)-power leaves a nonzero specialization vanishing at one.
By the same cancellation, either the root is exact or at least one of at most \(r\) positive contacts exceeds \(q\).
The replacement preserves the coefficient as well as the order.

For a collision test take \(u=j!\), \(v=u^2\), \(D=u^4\), \(X=Y=1\), \(r=7\), \(\kappa=7!\), and
\[
 Q=(z^D w-1)
   \big((w-1)^2-z^{2v+1}(1+z^u+z^D)\big)^2
   \big((w-1)^2-z^{2D+1}\big).
\]
Length and support stay bounded.
The root \(z^{-D}\) has order \(-\kappa D\) and the leading coefficient has order \(\kappa D\).
There are four contacts of order \(q=\kappa(v+1/2)\) and two of order \(\kappa(D+1/2)\).
Their sum is \(\kappa(4v+2D+3)\), which is the order of \(Q(t^\kappa,1)\) by direct substitution.
The leading coefficient is one.
For the smaller contact, eventually \(2(2v+1+u)<7(v+1/2)<D\).
Truncation replaces the pole factor by \(-1\), the last factor by \((w-1)^2\) and removes the \(z^D\) inside the square.
For \(h=1+t^q\sqrt{1+t^{\kappa u}+t^{\kappa D}}\) with square root one at zero, the change has order \(q+\kappa D\) with leading coefficient \(1/2\) in \(h-\widehat h\).
Writing \(x=t^{\kappa u}\), \(s=t^q\), \(y^2=1+x\), \(y(0)=1\), gives
\[
 \widehat h=1+s y,\qquad
 \frac{\partial\widehat h}{q\widehat h}
 =\frac{s\big(y+(\kappa u/(2q))x/y\big)}{1+s y}.
\]
Here \(1/y=y/(1+x)\) and rationalizing the other denominator gives \(1-s^2(1+x)\) as denominator.
The new discriminant at zero is four.
The group contains \(\kappa u/n\) for every fixed positive integer \(n\), since \(\kappa u\) is a difference of retained exponents and \(n\mid j!\) eventually.
In a rational basis beginning with \(\kappa u\), a finite set of group generators would give a common denominator for the first coordinates, impossible for all \(1/n\).
The representation uses just the two positive exponents displayed.

### The analytic bound and the first coefficient

Probability arclength is preserved under \(t\mapsto t^\kappa\), so the reflected boundary data have \(L^1\) norm \(T\) and the original depth budget is \(M\).
The reflected logarithm in v86 includes unit-circle zeros and poles by the integrable domination there.
After the cover, use the actual Euler derivative in \(t\).
At \(\lambda=e^{-\eta/q}\) the kernel derivative has absolute mean \(2\lambda/(1-\lambda^2)=1/\sinh(\eta/q)\le q\).
Differentiation on compact subdisks and integration against the boundary data therefore cost at most \(T\) after division by \(q\).
For each finite Blaschke product \(D_0\) the scaled logarithmic derivative is bounded by \(C_1/|D_0|\) with \(C_1=2/(1-e^{-1})\), since \(b\ge1\) and \(q(1-\lambda)\ge1-e^{-1}\).
Centered Jensen at radius \(\lambda\) charges its mean negative logarithm to the corresponding undilated polynomial measure.
Bounding the sum by three times the largest term and using concavity gives
\[
 \int\log^+|F|\,d\nu\le \log 3+2\log C_1+M+\log(1+T).
\]
There are only finitely many forbidden radii.
The poles are simple even for multiple zeros, and an original zero \(a_0\) inside the chosen radius contributes at most \(\log(\lambda/|a_0|)\le\log(1/|a_0|)\) in pole depth.
Jensen at radius one counts the two original lists before cancellation, including boundary zeros at zero cost.
This gives (14).

The pole product has \(D_1(0)\ge e^{-M}\) after fixing its phase, and \(J_0=D_1F\) is holomorphic near the closed disk.
The boundary function \(\log^+|J_0|\) is continuous even at zeros.
Poisson mass one and uniform decay off an arc give the asserted uniform radial convergence of \(\operatorname{Re}U\).
The maximum principle then bounds \(J_0e^{-U}\) by one, and nonnegativity bounds \(D_1e^{-U}\) by one.
Their common normalization has logarithm at most the preceding integral bound plus \(M\), and makes the denominator one at zero.
This includes the empty pole product and \(F=0\).

Since \(h(0)=1\), the term of degree \(q\) in \(\log(g/h)\) is exactly \(c\).
Euler differentiation supplies \(q\), which cancels the division by this same contact order.
Dilation multiplies the coefficient by \(e^{-\eta}\ge e^{-2}\).
The representation gives fixed complexity on an infinite subsequence and both size parameters can be covered by one fixed multiple of \(K\) there.
Thus (1) contradicts (13), which suffices for uniformity at fixed \(r,S\).
In the candidate's example the two derivative coefficients are \(j,-1\), and division by \(j+1\) twice gives \(-j/(j+1)^2\).
Separate division recovers the actual product \(-1\).

### Arithmetic implication and scope

The pivots act on a complex span of integer polynomials.
At the first failing coefficient each nonzero pivot is initial, and integrality through \(N-1\) suffices to keep the new vectors integral.
Their coordinates away from the eliminated index give a nonzero scalar diagonal matrix, hence a basis of the complex kernel.
The surviving solution guarantees positive dimension and eventually a vector nonzero at \(z=0\) as a polynomial in \(w\).
The bound \(L_{j+1}\le2L_j\max_i|a_i|\) and (A) give the claimed recurrence, iterated at most \(S-1\) times on the original support.
The resulting \(Q_*\) meets v99 (1) even for an exact identity.
With \(M\le C\) and \(V\le CN\) its right side is \(O_{C,r,S}(1+\log(1+T))\), forcing bounded \(T\).

For full lists, symmetry gives integral \(F_j\), nonzero powered roots retain degree \(D_0\) with multiplicities, and the sum of positive log moduli gives \(j\mu\).
For \(b=2^k\) eventually \(k\ge1\).
In v25 (16) take the prime two and \(m=b\), so the inverse quotient is one modulo \(2^{k+1}\).
The scaled binomial multiplier of index \(l\ge1\) has valuation \(l-v_2(l!)\ge1\), and at odd primes coefficient recursion divides by a unit.
The resulting integral unit series can be inverted to give \(G\).
The first crossing gives \(u_0\le b\mu<2u_0\), \(3b\mu<6u_0<(\log2)/8\), and \(V/N\le2/c_0\).
Every exterior base from \(Y\) has its square on the original \(X\) list and the differing measures exclude a torsion-only quotient.
Taking both corrections one in v41 (3)–(4) gives divergence for the actual difference.
Taking logarithms in \(|X-Y|\le2\max(|X|,|Y|)\) and integrating gives \(m(X-Y)\le\log 2+m(Y)+bT\).
This forces \(T\to\infty\), excluding the stated equations even on a subsequence for fixed \(u_0,c_0,r,S\).

When \(0<m(P)<\log2\), the absolute values of the leading and lowest nonzero coefficients of the integer polynomial \(P\) are at most \(e^{m(P)}<2\), hence both one.
After removing zero roots and fixing the sign, additivity and nonnegativity allow selection of a positive-measure irreducible unit factor of no larger measure.
This checks the reduction from the unrestricted objective.
The argument supplies no construction of the required equations for all such shrinking families.

### Evidence and limits

I checked the pertinent fixed decisions and the scope and bindings of the earlier independent findings listed below.
The mathematical prefixes of v25, v41 and v99 of lengths 35,016, 13,546 and 45,015 bytes reproduce the SHA-256 digests in R1544, R1563 and R1660 respectively.
I rely on that coverage for the full power congruence, the powered divergence and the integral equation theorem at their stated scopes.
I checked the local root, reflection, radius and elimination arguments directly against their present cited passages, including the change of radius in v237.
The comparisons with v97 and the rotation product of v100 introduce no premise for (A).
I did not repeat the full upstream proof chains.

I used the cited local source inspections at statement and applicability depth, without a new inspection of original publications or their full proofs.
Den09 supplies the total measure convention.
Hay59, Part I, §1.2, (1.2) supplies the centered formula with a nonzero center value, avoiding the earlier display issue recorded in its unit.
ABR01, pp. 12–15, supplies the disk kernel and continuous reproduction.
The cited passages in Mus22 and Mil22 match the classical results proved locally.
In particular the degree-zero generators avoid the issue in Mus22, Remark 4.21, and no theorem extending valuations is imported.

**Attribution follow-up.**
Lines 405–410 prove the fundamental theorem of symmetric polynomials over the integers in the form needed for the separate root lists.
I found no precise source attribution for this classical result in the permitted passages.
The remaining source work is to verify and record a locator covering integer coefficients.
The terminating lexicographic argument proves the step independently, so this affects source completeness only.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Scope](../../claims/Yin_C_G0917_v237.md#origin) | The nonlinear question and the distinction between coefficient control and constructing an equation. |
| [Finding](#finding) | [Estimate](../../claims/Yin_C_G0917_v237.md#statement) | All hypotheses and quantifiers of (A), the normalization in (B) and unrestricted root order, discrepancy order and degrees in \(z\). |
| [Finding](#finding) | [Approximation lemma](../../claims/Yin_C_G0917_v237.md#approximation) | (C), (D) and (1) for meromorphic quotients, fixed complexity, arbitrary positive monomial exponents and the polynomial consequence. |
| [Finding](#finding) | [Induction](../../claims/Yin_C_G0917_v237.md#rank) | Failure sequences, minimum over fixed triples, order zero and the split by limiting ratios. |
| [Finding](#finding) | [Finite expansion](../../claims/Yin_C_G0917_v237.md#expansion) | Free algebra, determinant normalization, finite jets and the truncation in (2). |
| [Finding](#finding) | [Differentiation](../../claims/Yin_C_G0917_v237.md#operator) | Derivative on the power basis, evaluation and the shifted operator in (3). |
| [Finding](#finding) | [Filtration](../../claims/Yin_C_G0917_v237.md#noetherian) | Finite generation, localization, degree-zero generators and inclusion (4). |
| [Finding](#finding) | [Uniform operator](../../claims/Yin_C_G0917_v237.md#annihilator) | Universal parameters, layers in (5), (6), specialization and the lower bound at one. |
| [Finding](#finding) | [Descent](../../claims/Yin_C_G0917_v237.md#descent) | Cauchy bounds, both shift cases, normalized division and strict dimension decrease. |
| [Finding](#finding) | [Representation lemma](../../claims/Yin_C_G0917_v237.md#representation) | Sequential hypotheses, (7), fixed bounds on a subsequence and dilation. |
| [Finding](#finding) | [Scalar estimates](../../claims/Yin_C_G0917_v237.md#scalar-bounds) | Nonzero integer equations, inverse bounds, separate symmetry and root lists. |
| [Finding](#finding) | [First diagonal choice](../../claims/Yin_C_G0917_v237.md#stabilization) | Countability, algebraic closure, sign and integrality tests and finite rational rank. |
| [Finding](#finding) | [Germ field](../../claims/Yin_C_G0917_v237.md#germ-field) | Second diagonal choice, actual splitting, slopes, value group and residues. |
| [Finding](#finding) | [Automorphisms](../../claims/Yin_C_G0917_v237.md#splitting) | Embedding counts, fixed field and the cyclic residue contradiction. |
| [Finding](#finding) | [Generator](../../claims/Yin_C_G0917_v237.md#separation) | Pair separation, simultaneous residues, unit discriminant and the integral basis in (8). |
| [Finding](#finding) | [Derivations](../../claims/Yin_C_G0917_v237.md#derivations) | Rational coordinates, extension, the integral ring and logarithmic derivatives in (9). |
| [Finding](#finding) | [Specialization](../../claims/Yin_C_G0917_v237.md#specialization) | Common tail for (10), numerical multipliers, monic presentation and simple branch. |
| [Finding](#finding) | [Contacts](../../claims/Yin_C_G0917_v237.md#contacts) | Reduction, finite cover, minimum coefficient orders, initial equations and (11)–(13). |
| [Finding](#finding) | [Truncation](../../claims/Yin_C_G0917_v237.md#truncation) | Strict cutoff, same cover, exact or higher contact and the hypotheses of (7). |
| [Finding](#finding) | [Holomorphic quotient](../../claims/Yin_C_G0917_v237.md#quotient) | Changed radius, (14), pole depth, continuous boundary majorant and normalization in (C). |
| [Finding](#finding) | [Conclusion of (A)](../../claims/Yin_C_G0917_v237.md#conclusion) | Contact coefficient after dilation, common size bound and uniform contradiction. |
| [Finding](#finding) | [Unequal contacts](../../claims/Yin_C_G0917_v237.md#example) | Two orders and the cost of using their sum twice. |
| [Finding](#finding) | [Arithmetic consequence](../../claims/Yin_C_G0917_v237.md#elimination) | Complex kernel, integer pivots, length estimate, bounded integral, full dyadic lists and scope. |
| [Finding](#finding) | [Input scope](../../claims/Yin_C_G0917_v237.md#inputs) | Roles of the analytic inputs, attributions and separate arithmetic premises. |
| [Finding](#finding) | [v97 linear data](../../claims/Yin_C_G0917_v97.md#statement) | Circle, germ and length conventions for comparison. |
| [Finding](#finding) | [v97 linear estimate](../../claims/Yin_C_G0917_v97.md#coefficient) | Comparison with (3) for arbitrary root order and no Taylor integrality. |
| [Finding](#finding) | [v100 nonlinear data](../../claims/Yin_C_G0917_v100.md#statement) | Meaning of the original measures and normalization. |
| [Finding](#finding) | [v100 earlier estimate](../../claims/Yin_C_G0917_v100.md#pivot) | Comparison with (3), including the factor \(b\) and integrality through the discrepancy. |
| [Finding](#finding) | [v100 rotation product](../../claims/Yin_C_G0917_v100.md#rotations) | Source of the earlier dependence on \(b\), for comparison only. |
| [Finding](#finding) | [v100 dilation](../../claims/Yin_C_G0917_v100.md#dilation) | (4), reflected derivative, finite Blaschke terms and depths, rechecked for the new radii. |
| [Finding](#finding) | [v100 kernel argument](../../claims/Yin_C_G0917_v100.md#elimination) | Complex span, length recurrence and use of the original circle with the improved pivots. |
| [Finding](#finding) | [v99 exceptional set](../../claims/Yin_C_G0917_v99.md#resultant) | Nonzero leading perturbation coefficient defining the exceptional set for the labels. |
| [Finding](#finding) | [v99 local labels](../../claims/Yin_C_G0917_v99.md#roots) | Multiplicity, constant distinct count and local analytic continuation. |
| [Finding](#finding) | [v99 central orders](../../claims/Yin_C_G0917_v99.md#contact) | Permutation cover, pole bounds and cancellation (5) with the new cover. |
| [Finding](#finding) | [v99 integer equation](../../claims/Yin_C_G0917_v99.md#statement) | (1) with raw costs, support, coefficient length, arbitrary extremes and exact identity. |
| [Finding](#finding) | [v99 power inputs](../../claims/Yin_C_G0917_v99.md#powers) | Unrotated dyadic choice, weighted lengths, full multiplicities and scope. |
| [Finding](#finding) | [v86 raw entries](../../claims/Yin_C_G0917_v86.md#statement) | Integral entries, cancellation and unit constants. |
| [Finding](#finding) | [v86 reflection](../../claims/Yin_C_G0917_v86.md#reflection) | Blaschke normalization, common factors and reflected logarithm. |
| [Finding](#finding) | [v86 Poisson extension](../../claims/Yin_C_G0917_v86.md#outer) | Boundary zeros and poles, radial domination and the analytic kernel. |
| [Finding](#finding) | [v86 unit reduction](../../claims/Yin_C_G0917_v86.md#criterion) | Positive measures tending to zero give shrinking unit minima. |
| [Finding](#finding) | [v25 full powers](../../claims/Yin_C_G0917_v25.md#mixed) | (16) and the integral root following it at prime two, power \(b\) and multiplier one. |
| [Finding](#finding) | [v41 divergence](../../claims/Yin_C_G0917_v41.md#statement) | (3)–(4) with both corrections one and strict mass ceiling. |
| [Finding](#finding) | [v41 power specialization](../../claims/Yin_C_G0917_v41.md#applications) | Signs on the original lists, surviving divisor and first crossing. |
| [Finding](#finding) | [v25 decision](../../claims/Yin_C_G0917_v25.md#decision-integral-determinant) | Selected coverage of (16) and prime powers. |
| [Finding](#finding) | [v41 decision](../../claims/Yin_C_G0917_v41.md#decision-fixed-positive-window) | Selected coverage of the unrotated divergence and dyadic application. |
| [Finding](#finding) | [v86 decision](../../claims/Yin_C_G0917_v86.md#decision-reflected-least-squares) | Selected coverage of the reflected logarithm and unit reduction. |
| [Finding](#finding) | [v97 decision](../../claims/Yin_C_G0917_v97.md#decision-sparse-prefix) | Scope of the linear comparison only. |
| [Finding](#finding) | [v99 decision](../../claims/Yin_C_G0917_v99.md#decision-arbitrary-extreme-coefficients) | Selected labels, contact, finite bound and power application. |
| [Finding](#finding) | [v100 decision](../../claims/Yin_C_G0917_v100.md#decision-sparse-complex-equation) | Selected dilation, pivot, rotation and elimination scopes. |
| [Finding](#finding) | [Den09](../literature/Den09/Yin_U001.md#mahler-measure) | Haar probability, natural logarithms, leading coefficient and multiplicities. |
| [Finding](#finding) | [Hay59](../literature/Hay59/Yin_U001.md#hay59-u001) | Part I, §1.2, (1.2) for the Blaschke products and the original polynomial zero lists. |
| [Finding](#finding) | [ABR01](../literature/ABR01/readme.md#selected-poisson-attribution) | Disk Poisson kernel, mass one and continuous harmonic reproduction on pp. 12–15. |
| [Finding](#finding) | [Mus22](../literature/Mus22/readme.md#graded) | Attribution of the Noetherian and Artin–Rees arguments on pp. 13–17, including Remark 4.21. |
| [Finding](#finding) | [Mil22](../literature/Mil22/readme.md#finite-splitting-field) | Attribution of the finite splitting field, separability, fixed field and orbit facts on pp. 31, 37, 42, 44–46. |
| [Finding](#finding) | [R1660](Yin_R_G1660_v1.md#finding) | v99 local labels, central orders, (1), dyadic application and stated analytic source evidence. |
| [Finding](#finding) | [R1661](Yin_R_G1661_v1.md#finding) | v100 (4), rotation and pivot scopes, integer elimination and the undilated use of v99. |
| [Finding](#finding) | [R1563](Yin_R_G1563_v1.md#finding) | v41 (3)–(4), strict threshold, full lists and infimum with unit corrections. |
| [Finding](#finding) | [R1544](Yin_R_G1544_v1.md#finding) | v25 (16), full multiplicities, prime power congruence and integral root. |
| [Finding](#finding) | [R1626](Yin_R_G1626_v1.md#finding) | v86 reflected factors, boundary logarithms, unit reduction and pertinent source qualifications. |
| [Finding](#finding) | [Common contract](../../tasks/Yin_T_G0002_v1.md#contract) | Comparison of total measure and the two unrestricted alternatives only. |
