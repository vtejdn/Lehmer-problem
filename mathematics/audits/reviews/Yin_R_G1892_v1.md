---
author: Yin
---

# Independent review of unit factors of shifted traces in C345 v947

<a id="finding"></a>
## Whole-proof finding

At 2026-12-15T14:38 UTC I found all five parts of the [statement](../../claims/Yin_C_G0345_v947.md#statement) supported at their stated scopes.
Parts 1–4 are unconditional.
Part 5 assumes AS18, Conjecture 2.1, for the single polynomial \(G\) attached to the fixed \(H\).
I found no blocking mathematical or source defect.
The qualification about the zero exponent in Fil22 is material to the comparison and does not affect the proof.

Yin is the human record author.
I worked as a separate Codex reviewer outside proof development and repair, with no collaborator dialogue or proposer defense.
I received the Task context, requested checks, path and digest and verified the 28,038-byte working file before reading it.
Its SHA-256 was `421F78709BDD61C6EA0E39B6C397D2F78B575713856992488241F359EA348557`, before any decision append.
I read the applicable rules and Task materials, then the candidate, the required mathematical passages of v945 and v938, and the source evidence.
The candidate identifies earlier reviews and v945 attributes its reflected-pair observation to an earlier reviewer.
I formed my first findings before consulting the dependency decisions and prior project findings.
I then compared the selections and bindings of R1881 and R1888 and checked the observation restriction against C910 v16 and R1668.
The first 25,976 bytes of v938 and 18,528 bytes of v945 match the respective reviewed digests.
I reuse their independent coverage only for the unchanged inputs below.
There was no local mathematics erratum file.
This finding makes no Claim or Task decision.

### Trace hypotheses and elimination

The sums of powers of \(s,2/s\) start at \(2,X-3\) and are monic integral in every positive degree by the recurrence with product \(2\).
Consequently the full \(P_m\) determines \((1+s)^mH\) by triangular inversion, including the doubled constant, and hence determines \(H\) at known \(m\).
The proof uses this full polynomial, including the gcd in the recovery step.
It draws no inference about integrality from a rational projection of deficient rank.

In v945 the reflected gcd has no root at zero and any nonzero roots come in pairs of equal multiplicities.
Each pair contains a simple exterior root.
One pair has absolute sum strictly between \(2r\) and \(17/6\), and two give a quadratic coefficient in \((-145/36,-4)\).
Both contradict integrality of the monic gcd.
After removing the factors \(1+s\), each interior root gives a ratio \(|2+z|/|1+z|>r\) and each exterior root a ratio greater than one.
The remaining value at \(-1\) is a nonzero integer, so even degree gives \(H(-2)>1\).
For \(m>0\) the value at zero is \((-1)^mH(-2)\).
At \(m=0\) either \(H(-1)=0\) or \(|H(-1)|<H(-2)/2\) and \(H(-2)>2\), so \(P_0(0)=H(-2)+H(-1)>1\).

With \(n=N+m\), the semicircle argument change is \((n-2)\pi\), giving at least \(n-2\) distinct interior crossings at half-integer multiples of \(\pi\).
The signs at \(0,a,b,+\infty\) are \((-1)^m,(-1)^{m+1},-1,+1\), exhausting the degree with two more simple positive roots.
At any root \(ww'=x>0\) and the gcd exclusion precludes either amplitude vanishing.
The equation \(y^m=R\) therefore holds in both preimages, and repetition is equivalent to torsion of \(y\).
For each sign the outward ratio at each of the \(n-2\) interior factors exceeds \(e^t\) by the squared-distance identity of v938.
The opposite exterior ratio exceeds one.
The resulting bounds \(2te^{-(n-2)t}\) for \(t\ge\eta\) and \((1-e^{-2t})/(e^{(n-2)t}-1)\) for \(t<\eta\) are both at most \(2/(n-2)\).

Over the rational function field the two roots \(s,\tau(s)\) of \(D_y\) have product \(-2y\), interchange \(X\) and \(X^{-1}\), and give \(w'(s)w'(\tau(s))=-1/y\).
Thus the scalar from the monic resultant is \(2^{-N}(-2y)^N(-1/y)^{-m}=(-1)^ny^n\).
The identity \(y+y^{-1}=X+X^{-1}-4\) gives precisely (2) after multiplication over the trace roots.
This proves the specialization even for \(m=0\) and extends to \(Y=0\) by polynomial identity.
Symmetry gives integral transform coefficients, with both end coefficients equal to \(T(0)\).
Modulo each prime a reduced root \(x=0\) gives the nonzero factor \(Y\), and every other root gives a nonzero quadratic, so the transform is primitive.
Both extreme \(Z\)-coefficients of the scaled resultant are nonzero generically.
For large \(m\) distinct exponent pairs in either fixed finite support separate under \(i+mj\).
This transfers integral primitivity from the specialization and proves the Laurent reciprocity identity from degree \(2n\).
The sign at zero gives \(G(0,0)=H(-2)\).

### All nonsingular monomial substitutions

The nonidentity involution \(\tau\) fixes \(y\), so the quadratic relation gives degree exactly two.
The pole orders of \(R\) at the exchanged points \(0,-1\) are \(N+\operatorname{ord}_0 H\) and \(\operatorname{ord}_{-1}H\le N-2\).
The numerator at \(-1\) is nonzero.
Thus \(R\) generates the quadratic extension over \(\mathbb C(y)\), even when \(H(0)=0\).
At an exterior \(\alpha\), \(R\) has a simple pole and \(y\) has order zero.
There and at zero the orders force \(j=i=0\) for any constant \(y^iR^j\).
Since \(G(y,R)=0\), this excludes the cyclotomic form of AS18.

For every \(d\ge1\) the constant term of a monic degree \(e\) factor of \(T^d-c\) has \(d\)-th power \((-1)^{ed}c^e\).
An integer-valued order \(\pm1\) on \(c\) forces \(d\mid e\), including composite \(d\).
Apply this first at the simple zero of \(y\) and separately to \(y\) as a variable over \(\mathbb C\).
At \(s=\alpha+t\) a chosen nonzero constant root \(c_0\) lifts coefficient by coefficient since \(d c_0^{d-1}\ne0\) in characteristic zero.
Irreducibility of the first binomial makes this an embedding of \(\mathbb C(s,u)\) into \(\mathbb C((t))\).
The restricted order is integral and still gives \(R\) order \(-1\), so \(v\) has degree \(d\) over \(\mathbb C(s,u)\).
Since \(s\in\mathbb C(u^d,v^d)\), the tower gives \([\mathbb C(u,v):\mathbb C(u)]=2d^2/d=2d\).
This equals the \(V\)-degree of \(G(U^d,V^d)\).

For every \(U_0\ne0\) the two roots of \(D_{U_0^d}\) are nonzero.
Even a double root cannot make the product identically zero in \(V\), since a vanishing factor would require a reflected pair.
Thus no nonunit depending only on \(U\) divides the Laurent polynomial.
Its nonzero constant coefficient in \(V\) and the field degree exclude any further factorization.
Postcomposition with the signed adjugate gives the diagonal exponent \(|\det M|\) and preserves distinct support points of each factor.
This covers both determinant signs, negative entries and nonprimitive rows.

### Unit factors, multiplicities and degree growth

The two \(Y\)-values are inverses and coincide at \(x=1\) only, since the endpoints are excluded.
There they are both \(-1\).
The power sum equation \(D_l^*(x+x^{-1}-4)=2\) passes to every conjugate and forces \((Y^l-1)^2=0\) for either value.
Thus cyclotomic removal respects the whole transform of each trace factor, including multiplicities.
For monic irreducible \(T\), the reversed monic polynomial for \(x^{-1}\) has constant term \(1/T(0)\).
This gives the first equivalence in (8).
For the second, adjoining both a unit and its inverse gives an integral ring extension.
In either direction the next two generators solve the same monic quadratic over that ring, so The26b, Lemmas 36.5–36.6, give integrality over \(\mathbb Z\).

At least one trace factor has absolute constant greater than one and hence contributes only nonunits, which survive cyclotomic removal.
Any unit divisor carrying an exterior root has a monic irreducible divisor carrying that root with absolute constant one.
Its exterior trace exceeds two, so this gives a distinct surviving factor with unit roots.
Conversely a surviving unit root comes from a unit \(T\).
If all its trace roots were interior, the sign-normalized transform would be monic integral with nonzero constant and all roots on the circle.
For each positive integer \(k\), raising every root to the same power \(k\) gives a monic integral polynomial by symmetry, with each coefficient bounded by a binomial coefficient.
The resulting finite root set forces every root to be torsion, a contradiction.
This verifies the Kronecker step without invoking a converse about recurrent units.

For fixed \(H\) the radial bound puts all trace roots in a common bounded interval.
Bounded degree then bounds every coefficient of a monic integral factor, leaving finitely many candidates, each nontorsion one occurring at most once.
The minimum is taken over a nonempty set and tends to infinity.
An inverse pair at one index would force \(R(s)=R(\tau(s))\) with both values defined.
The difference is a nonzero rational function, with finitely many zeros, and each associated nontorsion trace root accounts for at most one index.
For a nonunit trace root the inverse is never integral.

Eventually every nontorsion factor has degree above two and hence has an interior conjugate \(x\).
When \(x^{-1}\) is absent, the monic gcd of \(P_m\) and \(X^2-(4+Y+Y^{-1})X+1\) over \(\mathbb C\) is \(X-x\).
The Euclidean algorithm over \(\mathbb Q(Y)\) gives the same monic gcd, so \(x\in\mathbb Q(Y)\).
The interior trace lies strictly between \(-2\) and \(2\) because \(x=1\) is excluded.
Thus \(Y\) is nonreal and quadratic over the real field \(\mathbb Q(x)\).
The degree \(2\deg T\) exhausts the transform, and the recovered \(x\) rules out any second trace factor giving it.
Multiplicativity and simplicity of \(P_m\) now give exactly the asserted reciprocal factors with multiplicity one.

### Every positive shift in the prime case and the composite example

Primality makes exactly one trace factor nonunit by multiplication of absolute constant terms.
Outside \(\mathcal I(H)\) it must carry both exterior roots, and the other factors contribute only torsion.
For all \(m\ge1\) the bound \(N+m-2\ge3\) gives \(t_{m,+}<\log(3/(2r))+2/3<1\), so \(x_{m,+}<9\) while \(x_{m,-}<1/5\).
Their product is less than two and cannot be the absolute constant of that nonunit factor.
It therefore has an interior root, and the preceding gcd and degree argument applies at this very index.
Membership implies reducibility by the two distinct surviving factor types.

For the example the real solution of \(z^2(z-2)=1\) lies strictly between \(2\) and \(9/4\) and is simple.
The other two have modulus \(\beta^{-1/2}\), so taking square roots and adjoining \(0,1\) preserves the required root pattern.
The sextic has value \(31\) at \(-2\) and the full input has value \(186\).
Expanding the shifted polynomial and applying the recurrence gives the coefficients \(1,-21,152,-429,359\) in descending even powers of \(L\) after removing \(L\).
In characteristic three the equation for \(\lambda=\delta^4\) yields \(\delta^{16}=-1\), hence order \(32\).
The order of \(3\) modulo \(32\) is eight, forcing degree eight for every root of the reduction.
Monicity transfers irreducibility to the rational translate.
The absolute constants are \(3,62\), so neither trace factor is a unit.
The first transform has discriminant \(-32\) and the other has degree sixteen and is irreducible by the interior-root argument.
Both survive, disproving the converse for arbitrary shifts while leaving the eventual converse for composite values undecided.

### Source completeness and limits

I checked the indicated editions, statements and applications and accept the elementary algebra inputs at the scopes below.
I checked the monic-factor argument, the integral tower, the local powers proof and the recurrence counterexample.
In Ked26 U002 the signed values at \(-1\) start at \(1,0\) and satisfy \(b_n=2b_{n-1}+b_{n-2}>0\) for \(n\ge2\).
A unit alone therefore cannot justify periodicity under the printed hypotheses of Lemma 3.11(a).
The present proof uses the exact multiplier equation.
I did not recursively audit the textbook proofs, audit the specialization theorems' proofs or repeat the literature search.

AS18, Conjecture 2.1, uses rational Laurent factorization and removes cyclotomic parts on both sides.
For \((1,m)^{\mathsf T}\) each nonzero exceptional vector excludes at most one index.
In the remaining alternative the row convention gives \(M\mathbf b=(1,m)^{\mathsf T}\).
The unique pullback factor occurs once and specializes up to a nonzero rational monomial.
Its stripped specialization is nonconstant by the nonunit factor and has a polynomial representative \(C_m\) with nonzero constant.
Thus the conjectured factorization gives ordinary rational irreducibility eventually.
The journal and preprint alternatives agree.
Reciprocity excludes the cited non-self-inversive case, Theorem 1.3 keeps a free variable, Theorem 2.4 would remove the entire constant input, and the parametrized curve cannot dominate the two-dimensional torus.

For Fil22 the fixed coefficients have gcd one by primitivity, Laurent content and \(f_0(0)\ne0\).
The two twists have exponent rows \((1,0),(\pm t,\ell)\) before the monomial adjustment.
For \(\ell\ge1\) the determinant is \(\ell\), so irreducibility in the Laurent ring and preservation of coefficient content apply.
The nonzero constant coefficient in \(Z\) leaves only powers of \(Y\) to remove.
The plus case of the displayed (1.2) alone permits \(\ell=0,\ t=m,\ k>6m\) with \(k\) sufficiently large, despite the adjacent remark.
That test would be the specialization itself.
The claim correctly limits the twist check to positive \(\ell\) and uses no disputed quantifier.
Even with all tests satisfied, the theorem removes every reciprocal irreducible factor with multiplicity, including all eventual factors of \(C_m\).

The exact negation of \(\forall H,\ \#\mathcal I(H)<\infty\) is the existence of one admissible \(H\) with infinitely many successful positive shifts.
This would contradict the conjecture for its \(G\).
Yet \(t_{m,\pm}\to\eta_\pm>0\) and \(\eta_-<\log r\), so the limiting negative-branch root is positive and below \(a\), and the other limit exceeds \(b\).
Both limiting exterior logarithms in v947 are strictly positive.
Half their minimum bounds either choice away from zero on a tail, with the unit transform contributing no leading-coefficient cost.
Neither alternative settles the simultaneous varying-input supply of v938 or the unrestricted total Mahler measure gap.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [v947 statement](../../claims/Yin_C_G0345_v947.md#statement) | Basic input, introduction, all five parts and their quantifiers, including \(m=0\) in (3). |
| [Finding](#finding) | [v947 eliminant](../../claims/Yin_C_G0345_v947.md#eliminant) | Both resultants, multiplicities, torsion, units, choice of scalars and exact theorem. |
| [Finding](#finding) | [v947 elimination](../../claims/Yin_C_G0345_v947.md#proof) | Trace and amplitude hypotheses, two preimages, signs, primitive coefficients and reciprocity. |
| [Finding](#finding) | [v947 isogenies](../../claims/Yin_C_G0345_v947.md#isogenies) | Quadratic generator, noncyclotomicity, two orders, series embedding, degrees, content and signed adjugate. |
| [Finding](#finding) | [v947 units](../../claims/Yin_C_G0345_v947.md#units) | All conjugates, double value, both directions of (8), existence and separation of surviving factors. |
| [Finding](#finding) | [v947 correspondence](../../claims/Yin_C_G0345_v947.md#correspondence) | Minimum degree, inverse exclusion, gcd descent, real quadratic obstruction, bijection and multiplicity. |
| [Finding](#finding) | [v947 prime case](../../claims/Yin_C_G0345_v947.md#prime) | Both implications of (4) for each positive shift, including the small-degree obstruction. |
| [Finding](#finding) | [v947 composite example](../../claims/Yin_C_G0345_v947.md#composite) | Admissibility, expansion, reduction, degrees, constants and scope of the counterexample. |
| [Finding](#finding) | [v947 specialization](../../claims/Yin_C_G0345_v947.md#schinzel) | Conditional use of the rational conjecture, exceptional indices, Laurent units and multiplicities. |
| [Finding](#finding) | [v947 sources](../../claims/Yin_C_G0345_v947.md#sources) | Provenance, actual algebra inputs, distinction from prescribed division and limits of the recurrence citation. |
| [Finding](#finding) | [v947 limits](../../claims/Yin_C_G0345_v947.md#limits) | Source comparisons, twist quantifiers, exact negation, exterior limits and varying-input boundary. |
| [Finding](#finding) | [v945 statement](../../claims/Yin_C_G0345_v945.md#statement) | Basic hypotheses and parts 1, 2 and 4 as used, in particular both estimates in (1). |
| [Finding](#finding) | [v945 phase](../../claims/Yin_C_G0345_v945.md#phase) | Semicircle count with the shifted interior multiplicities. |
| [Finding](#finding) | [v945 origin](../../claims/Yin_C_G0345_v945.md#origin) | Shift parity, strict bounds at zero and the possible factor \(1+s\). |
| [Finding](#finding) | [v945 reflection](../../claims/Yin_C_G0345_v945.md#reflection) | Integral gcd, multiplicities and exclusion of one or two reflected pairs. |
| [Finding](#finding) | [v945 exterior roots](../../claims/Yin_C_G0345_v945.md#outside) | Degree exhaustion, simple positive roots and the radial estimate for either sign. |
| [Finding](#finding) | [v945 recurrence](../../claims/Yin_C_G0345_v945.md#repetition) | Two nonzero amplitudes and the exact repetition criterion including \(x=1\). |
| [Finding](#finding) | [v945 division](../../claims/Yin_C_G0345_v945.md#division) | Earlier exclusion of the prescribed complement under additional hypotheses, for comparison only. |
| [Finding](#finding) | [v945 limits](../../claims/Yin_C_G0345_v945.md#limits) | Measure of the unit transform and the difference between fixed and shrinking parameters. |
| [Finding](#finding) | [v945 decision](../../claims/Yin_C_G0345_v945.md#decision-strict-exterior-motion) | Selection of these arguments and R1888. |
| [Finding](#finding) | [R1888](Yin_R_G1888_v1.md#finding) | Independent coverage of those unchanged v945 inputs and recurrence qualifications. |
| [Finding](#finding) | [v938 statement](../../claims/Yin_C_G0345_v938.md#statement) | Conditional construction and its domain for the comparison. |
| [Finding](#finding) | [v938 transform](../../claims/Yin_C_G0345_v938.md#transform) | Trace, monic-first resultant, multiplicities and total logarithmic normalization. |
| [Finding](#finding) | [v938 inputs](../../claims/Yin_C_G0345_v938.md#inputs) | Extra sign and division requirements of the earlier construction only. |
| [Finding](#finding) | [v938 count](../../claims/Yin_C_G0345_v938.md#proof) | Power sums, triangularity and factorwise argument count. |
| [Finding](#finding) | [v938 radial argument](../../claims/Yin_C_G0345_v938.md#radial) | Distance identity and both parameter orders as used in v945. |
| [Finding](#finding) | [v938 measure](../../claims/Yin_C_G0345_v938.md#measure) | Reduction at every prime, end coefficients, unit circle and individual exterior costs. |
| [Finding](#finding) | [v938 reconstruction](../../claims/Yin_C_G0345_v938.md#reconstruction) | Correction term and leading coefficient needed for the prescribed-division comparison only. |
| [Finding](#finding) | [v938 supply](../../claims/Yin_C_G0345_v938.md#scope) | Joint integer existence with varying degree and shrinking parameters. |
| [Finding](#finding) | [v938 decision](../../claims/Yin_C_G0345_v938.md#decision-two-exterior-roots) | Selection of these inputs and R1881. |
| [Finding](#finding) | [R1881](Yin_R_G1881_v1.md#finding) | Independent coverage of these v938 passages and the limits on the winding precedent. |
| [Finding](#finding) | [Cubic precedent](../../ledger/Yin_L_G0462_v185.md#schinzel) | Adjugate and conditional specialization method only, with no transfer of the cubic factor count. |
| [Finding](#finding) | [AS18 unit](../literature/AS18/Yin_U001.md#as18-u001) | Rational conjecture, function-field distinction and toric comparison. |
| [Finding](#finding) | [AS18 edition](../literature/AS18/readme.md#journal) | Published article and pagination. |
| [Finding](#finding) | [AS18 definitions](../../literature/pdf/AS18--published.pdf#page=2) | Printed p. 362, cyclotomic Laurent polynomials and the free variable in Theorem 1.3. |
| [Finding](#finding) | [AS18 matrices](../../literature/pdf/AS18--published.pdf#page=3) | Printed p. 363, row exponents and column direction convention. |
| [Finding](#finding) | [AS18 conjecture](../../literature/pdf/AS18--published.pdf#page=4) | Printed pp. 364–365, Conjecture 2.1, both alternatives and the multiplicities of the stripped factors. |
| [Finding](#finding) | [AS18 comparison](../../literature/pdf/AS18--published.pdf#page=5) | Printed pp. 365–366, self-inversive restriction, constant part and Theorem 2.4. |
| [Finding](#finding) | [AS18 covers](../../literature/pdf/AS18--published.pdf#page=6) | Printed p. 366, equal dimension and dominance in the cover setup. |
| [Finding](#finding) | [AS18 preprint](../../literature/pdf/AS18--arxiv-v3.pdf#page=4) | arXiv v3, pp. 4–5, same conjectural alternatives and function-field distinction. |
| [Finding](#finding) | [Fil22 edition](../literature/Fil22/readme.md#preprint) | Identification of the cited arXiv v1 pagination. |
| [Finding](#finding) | [Fil22 unit](../literature/Fil22/Yin_U001.md#fil22-u001) | Fixed coefficients and reciprocal removal only, without using the other family. |
| [Finding](#finding) | [Fil22 definition](../../literature/pdf/Fil22--arxiv-v1.pdf#page=1) | Preprint pp. 1–2, reciprocal factors with either sign, removed with multiplicity. |
| [Finding](#finding) | [Fil22 twists](../../literature/pdf/Fil22--arxiv-v1.pdf#page=3) | Preprint pp. 3–4, Theorem 1.1, both twists, (1.2) and the precise conclusion. |
| [Finding](#finding) | [Fil22 remark](../../literature/pdf/Fil22--arxiv-v1.pdf#page=4) | Preprint p. 4, interpretation of the conclusion and the remark on \(\ell\). |
| [Finding](#finding) | [Ked26 edition](../literature/Ked26/readme.md#edition) | Published version and cover offset. |
| [Finding](#finding) | [Ked26 recurrence](../../literature/pdf/Ked26.pdf#page=5) | Printed p. 4, (3.1) with multiplier sum \(X-1\) and product \(X\). |
| [Finding](#finding) | [Ked26 units](../../literature/pdf/Ked26.pdf#page=7) | Printed p. 6, hypotheses of Lemmas 3.10 and 3.11(a), with the interval restriction absent in the latter. |
| [Finding](#finding) | [Ked26 U002](../literature/Ked26/Yin_U002.md#ked26-u002) | Distinction between a repeated root and a unit occurring once. |
| [Finding](#finding) | [Ked26 example](../literature/Ked26/Yin_U002.md#example) | Isolated occurrence of the unit \(-1\) in the stated monic sequence. |
| [Finding](#finding) | [Mil22 edition](../literature/Mil22/readme.md#editions) | Kea Books pagination for all Mil22 references. |
| [Finding](#finding) | [Mil22 monic factors](../../literature/pdf/Mil22.pdf#page=18) | Printed p. 8, Proposition 1.14 for the reflected gcd, trace factors and inverse minimal polynomial. |
| [Finding](#finding) | [Mil22 reduction](../../literature/pdf/Mil22.pdf#page=20) | Printed p. 10, Remark 1.18 with leading coefficient one modulo three. |
| [Finding](#finding) | [Mil22 towers](../../literature/pdf/Mil22.pdf#page=21) | Printed p. 11, Proposition 1.20 for both finite degree computations. |
| [Finding](#finding) | [Mil22 minimal polynomials](../../literature/pdf/Mil22.pdf#page=26) | Printed pp. 16–17, degree, annihilation and the basis of a simple extension. |
| [Finding](#finding) | [Mil22 embedding](../../literature/pdf/Mil22.pdf#page=39) | Printed p. 29, Proposition 2.1(b) for a root in the Laurent series field. |
| [Finding](#finding) | [Mil22 resultant](../../literature/pdf/Mil22.pdf#page=82) | Printed p. 72, Proposition 4.35(b) with monic first argument in (1) and (2). |
| [Finding](#finding) | [Mil22 symmetric functions](../../literature/pdf/Mil22.pdf#page=110) | Printed pp. 99–100, Theorem 5.36 over commutative rings for products and powers of roots. |
| [Finding](#finding) | [Mil22 cyclotomic factors](../../literature/pdf/Mil22.pdf#page=92) | Printed pp. 82–83, description and Theorem 5.10 over the rationals. |
| [Finding](#finding) | [The26b generators](../../literature/pdf/The26b--algebra-20261002.pdf#page=76) | Revision ed88ff78, pp. 76–77, Definition 36.1 and Lemmas 36.4–36.5 on integral generators. |
| [Finding](#finding) | [The26b composition](../../literature/pdf/The26b--algebra-20261002.pdf#page=77) | Lemmas 36.5–36.6, Tags 02JJ and 00GN for both directions of (8). |
| [Finding](#finding) | [MV226 edition](../literature/MV226/readme.md#edition-1-0-25cfec7) | Version 1.0 at the identified commit. |
| [Finding](#finding) | [MV226 criterion](../literature/MV226/Yin_U001.md#mv226-kronecker-algorithm) | Kronecker's theorem for a monic integral polynomial with nonzero constant. |
| [Finding](#finding) | [MV226 original](../../literature/pdf/MV226/25cfec788c330430968048a3f95a88e2d952f440/README.md#3-kroneckers-theorem-proved-as-an-algorithm) | Section 3, theorem and powers argument only. |
| [Finding](#finding) | [Bibliography](../../literature/references.bib) | AS18, Fil22, Ked26, Mil22, The26b and MV226 identifications. |
| [Finding](#finding) | [Individual decision](../../tasks/Yin_T_G0001_v1.md#decision-resume-adjacent-and-trace) | Selected objective and scope of this assignment. |
| [Finding](#finding) | [Individual contract](../../tasks/Yin_T_G0001_v1.md#contract) | Polynomial normalization, primitive reduction and completion alternatives only. |
| [Finding](#finding) | [Joint decision](../../tasks/Yin_T_G0002_v1.md#decision-initial) | Active common objective. |
| [Finding](#finding) | [Joint contract](../../tasks/Yin_T_G0002_v1.md#contract) | Total logarithmic measure with multiplicity and leading coefficient on the unrestricted domain, for comparison only. |
| [Finding](#finding) | [Allocation](../../strategies/Yin_S_G0001.md#adaptive-allocation) | 15 December 2026 requirement to retain full arithmetic data. |
| [Finding](#finding) | [S19](../../strategies/Yin_S_G0019.md#prescribed-factor) | Joint integer supply and scope of the fixed-input comparison. |
| [Finding](#finding) | [C910 v16 statement](../../claims/Yin_C_G0910_v16.md#statement) | Reciprocal seed assumptions, for comparison only. |
| [Finding](#finding) | [C910 v16 observations](../../claims/Yin_C_G0910_v16.md#observations) | Rational affine rank restriction and distinction from recovery of all coefficients. |
| [Finding](#finding) | [C910 v16 decision](../../claims/Yin_C_G0910_v16.md#decision-rank-at-an-integral-minimum) | Selected evidence for that distinction. |
| [Finding](#finding) | [R1668](Yin_R_G1668_v1.md#finding) | Prior independent coverage of the observation restriction only. |
