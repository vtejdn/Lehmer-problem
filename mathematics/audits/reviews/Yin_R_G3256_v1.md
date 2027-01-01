---
author: Yin
---

# Two inverse images near a rational exponent ratio

## Finding

At 2027-01-01T09:44 UTC I found both inequalities in (2) of [C1024 v4](../../claims/Yin_C_G1024_v4.md#statement) proved for each rational \(\rho\in[0,1]\), including both endpoints and coincident inverse images.
The interval and constant may depend on \(\rho\) and work simultaneously for all the allowed integers \(a,b,r\) and all the indicated triples.
I found no mathematical gap in the argument or its required inputs.
One attribution issue concerning the irreducibility argument is recorded below.

Sheng Yin is the human author of this record.
I reviewed the proof as a separate Codex agent in a fresh isolated context with no part in its development or repair.
I received the delegation, startup facts, mathematical scope, working path and digest.
I checked the entire working file `mathematics/claims/Yin_C_G1024_v4.md` with SHA-256 `93E0221AEEAC850C0E6EBD9E7E4CE89D0BC36ECBC070EE0DBEC563412D467D4E` before any assessment append.
I formed my initial findings from the candidate and the mathematical passages of its inputs with assessment histories excluded.
I then compared the relevant input decisions, review findings and source evidence with the uses below.
I received no development discussion or author defense and used no result about irrational limiting ratios.

### Quantifiers and size

Fix \(\rho=p/q\) in lowest terms with \(q>0\).
Failure of the first bound supplies a sample with \(|a/b-\rho|<1/j\) and \(Nh(u)<1/j\) for every positive integer \(j\).
Since \(N-br=(b+1)r-2>0\), this forces \(brh(u)\to0\) even for varying \(r\).

We have \(B(1/X)=X^{-b}B^*(X)\) and \(B^*(1/X)=X^{-b}B(X)\), hence \(G(1/X)=1/G(X)\) on the stated domain.
The nonzero values of \(G\) guarantee nonvanishing denominators after that operation.
At each finite place choose the orientation with \(|u|\ge1\).
Then \(1\le |u|^r\le L^2\), and at \(L>1\) both trinomial moduli at the larger argument equal \(L^b\).
This would give \(|u|=L^{b+1}>L^{2/r}\), so all three moduli equal one.
This proves the unit assertion in a common number field.

At an infinite place the smaller modulus is at least \(1/L\).
The numerator estimate follows from \(|B|\ge L^b-L^a-1\), and \(|B^*|\le3L^b\) gives the displayed inequality even when the lower estimate is negative.
For \(\lambda\ge1\) we have \(1-e^{-\delta\lambda}\ge1-e^{-\delta}\ge\delta/2\) by concavity on \([0,1]\).
Also \(b+1-2/r\ge b-1\ge 2b/3\), giving \(\lambda\le(3/2)\log(8/\delta)\).
For \(\lambda<1\) use \(E\ge1\).
Since \(N\log|u|\le6\lambda\) in this orientation, inversion gives (3) with absolute constants at every embedding.
The finite contributions vanish, so averaging with both embeddings of every complex pair gives \(h(x),h(y)\le CE/b\).

### Fixed relations and bounded exponents

In C904 v271 I checked (2) through the phase estimate, rank comparison and descent.
The order bound for each nonzero conjugate difference gives the lower bound \(-2h\) after normalization by the two archimedean maxima and inclusion of the finite terms.
Each base embedding transports the whole ordered pair sum with equal multiplicity.
For relative degree \(m\ge2\), division by \(1-1/m\) bounds the averaged squared reflected mean by \(\log(m)/(m-1)+\tfrac12\log(m/(m-1))+2h\), and returning to phases adds at most \(4h\).
Degree one satisfies (3) there directly.
Counting both orientations in the Gram matrix and bounding the squared row error by the sum of absolute log ratios gives coefficients \(12+4=16\) and \(6\) in the rank bound.
At length \(s\) and pair heights at most \(1/(16s^2)\), relative degrees all at least \(64s^2\log(2s)\) would force rank defect at most \((53/64)(1-1/s)<1\).
Merging a pair over its quotient field preserves minimality and the remaining height bounds.
Iteration gives degree at most \(\prod_{j=3}^s64j^2\log(2j)\) for the field of ratios, including degree one at \(s=2\).

Here the coefficients of a minimal part are nonzero rationals and the entries are its monomial values.
A fixed finite term list permits one partition on a subsequence even with repeated values.
Every ratio in a part eventually has height at most \(1/(16s^2)\).
The degree bound and \(|a_i|\le\binom di\exp(dh)\) for primitive minimal polynomials give a finite set of possible ratios on a tail.
Since their heights tend to zero, the ratios eventually have height zero and hence are roots of unity.
All parts can be treated on the same tail.

The determinant map has domain and codomain of dimension \(2e\).
A common factor gives a kernel vector, and coprimality forces \(P\mid B\) in \(AP+BQ=0\), whence both multipliers vanish by degree.
Only vanishing matters, so the order of the monomial bases introduces no sign issue.
For bounded \(b\) fix \(a,b\) on a subsequence.
The common root at \(x\) uses only \(u^r/x=y\), also for \(x=y\).
For large positive \(t\), large roots of \(L_t\) satisfy \(|X|^{b+1}\le6t\), and the other roots are bounded.
As \(2/(b+1)<1\le r\), no pair has product \(t^r\) there.
The reversed polynomial has leading coefficient \(-t\) and constant term \(t^{r(2b+1)}\), so there is no exceptional zero root or degree loss.
Hence \(J(t,t^r)\) is nonzero for every fixed \(r\).
Bounded \(r\) leaves finitely many possible nontorsion \(u\), each of positive height.
For \(r\to\infty\), the finitely many distinct exponent pairs of \(J\) give distinct integers \(i+rj\) eventually.
Applying the fixed relation to \(u,u^r\) forces a nonzero power of \(u\) to be torsion.
Thus \(b\to\infty\).

### Weights, coordinates and formal substitution

The bounds \(E\le1+\log b\) and \(brh(u)\to0\) give the four small heights for \(T,S,U,V\).
Dividing by \(xZ\) gives the right side \(U/Z-U/W-U\) before transposition, which checks all signs of (5).
If \(h(Z)\to0\) on a subsequence, \(h(W)=ah(Z)/b\) and the two product identities make both six-term lists eligible for the same subsum reasoning.
At some embedding \(|u|\ne1\) by the unit assertion and the zero-height characterization.
The two weights of \(x,y\) add to \(r\), so the larger \(s\) is at least \(1/2\).
Then \(bs>as\) and \(bs\ge3/2>1-s\), which also excludes every other listed weight from tying \(bs\).
Every term needs a partner of equal weight in its minimal part.
This contradiction bounds \(h(Z)\) away from zero on a tail, and \(|h(Z')-h(Z)|\le h(T)\) does the same for \(Z'\).
In particular \(h(u)/h(x)=bh(u)/h(Z)\to0\).

The matrix with rows \((k,l)\) and \((-p,q)\) has determinant one.
Its inverse gives (6), including \(q(kb+la)=b+ln\).
For \(\rho<1\), \(|n|/b\to0\) and \(E\) stays bounded.
At \(\rho=1\), \(|n|E/b=\delta(1+\log(1/\delta))\to0\).
These estimates control both error powers, and \(h(H)\le |k|h(T)+|l|h(S)\to0\).
For \(n\ne0\) a fixed torsion relation with exponents \(i,j\) gives \(|nj-i|=|i|h(u)/h(x)\) on a tail.
Integrality forces \(nj=i\) there, and nontorsion of \(u\) forces \(i=j=0\).
This works on every further subsequence.
For \(n=0\), \(0<p<q\) and the same comparison with \(j=0\) gives the required nonzero class of \(U\).

Clearing denominators in the rational span \(D\) shows that each integral vector there gives a torsion monomial at every retained sample.
This proves the asserted independence in the quotient even if other entries have relations.
In each fixed minimal part all exponent differences project to zero.
Thus substitution (4) multiplies the sum at the chosen sample by a single Laurent monomial and preserves its vanishing identically.
This requires no common torsion value across samples.
An identically zero determinant already has the required property.
The common denominator \(m\) makes the chosen independent classes into separate \(m\)-th powers.

### Elimination and irreducibility

Expansion of \(t^q F_U\) gives (7), with \(q-p\ge0\).
When \(n=0\) the common roots have \(t\ne0\), \(t^q-t^p=1\) and \(1+t^{-p}-t^{-q}=0\), giving \(t^{p+q}=-1\).
Thus the monic rational gcd has constant term of modulus one and divides out safely since \(w^q=Z\) and \((w')^q=Z'\) are nontorsion.
For \(p<q\) the extreme coefficients before division are \(R^{-l}\) and \(-UR^l\), including \(p=0,q=1\).
For \(p=q=1\) they are \(1-R\) and \(U(R^{-1}-1)\), both nonzero since \(n=a-b\ne0\) and \(h(x)>0\).
The same facts hold for the second pair.
Since \(ww'=H\ne0\), the reversal in (9) has degree \(e\) and shares the root \(w\) with the first polynomial.
After fixing \(p,q,k,l\) and the case \(n=0\) or \(n\ne0\), the determinant has fixed rational Laurent support independent of \(a,b,r\).
The substitution therefore applies, and specializing at all ones witnesses nonzero extreme coefficients over the function field.

For \(n\ne0\) the independent second variable makes \(R\) transcendental over \(\mathbb C\).
For \(p<q\) a common nonzero root forces \(z-v=1\) and \(zv=-1\), while a repeated root of the inner factor forces \(z-v=1\) and \(qz=pv\).
Each system forces complex constants in conflict with \(v^q/z^p=R\).
The inner factor has nonzero constant term even at \(p=0\), where it is \(-R-1\).
For \(p=q=1\), zero is simple in \(A\) and absent from \(B_0\), and the other possible common root would give \(R^2-R+1=0\).
For \(n=0\), Bézout preserves coprimality after division and field extension.
The polynomial \(t^q-t^p-1\) changes sign between one and some larger real number.
Its real root greater than one survives division and is simple since \(qt^{q-1}>pt^{p-1}\) there.

In all cases the leading coefficient in \(z_1\) is a unit modulo \(t-t_0\) at the simple zero of \(A/D_0\).
Reduction keeps the degrees of both prospective factors and makes their product a nonzero multiple of \(z_1^m\).
Two positive degrees would give two constant terms divisible by \(t-t_0\), contrary to the simple zero.
Coprimality excludes a nonconstant factor independent of \(z_1\).
This covers every \(m\ge1\).
Irreducibility in the polynomial ring and positive \(t\)-degree imply primitive content over \(K[z_1]\), a Euclidean domain.
Gauss's lemma therefore gives irreducibility over \(K(z_1)\) even when the entries in the second polynomial depend on \(z_1\).

### Root products and total measure

The zero determinant gives a common nonconstant factor, and irreducibility of the first polynomial together with equality of degrees gives proportionality.
For leading and constant coefficients \(a_e,a_0\), reversal gives \(a_0,a_e H^e\) in that order.
This proves (10), and the resulting ratios lie in the original rational function field with denominators nonzero at the sample.
Evaluation there needs no specialization of the algebraic closure or of any chosen root.

For \(n\ne0,\ p<q\), each ratio is \(-UR^{2l}\) or its primed counterpart with \(V\).
Cancelling \((RR')^{2l}\) gives \(u^{2br}=u^{2-r}\).
For \(p=q=1\) we have \(H=T\) and \(RR'=u^{(a-b)r}\), and the first ratio is \(U/R\), so \(T^2=UV/(RR')\) gives \(u^{(a+b+1)r-2}=1\).
For \(n=0\) the two identical sign corrections from \(D_0\) cancel in the product.
The equality \(qa=pb\) gives \(q\mid b\) and \(H=u^{br/q}\), and the surviving real root gives \(\deg D_0\le q-1\).
Hence \(UV=H^e\) forces \(u^{ebr/q+r-2}=1\) with \(e\ge q+1\).
All three exponents \(N,(a+b+1)r-2,ebr/q+r-2\) are strictly positive in their respective cases, even for \(r=1\).
This exhausts the possible subsequences and proves the local positive lower bound \(Nh(u)\ge c_0\).

A rational unit would be \(1\) or \(-1\), so \(d=[\mathbb Q(u):\mathbb Q]>1\).
The primitive integer minimal polynomial is monic, irreducible and noncyclotomic.
Every embedding of \(\mathbb Q(u)\) extends to the field of the triple, so the house bound and (3) give \(d\ge N\log 2/(4CE)\).
The identity \(m(P_u)=dh(u)\) includes the logarithm of the positive leading coefficient, which vanishes for this unit.
Taking \(c=c_0\min(1,\log 2/(4C))\) works for both bounds.
For \(\rho<1\) one may impose \(\delta>(1-\rho)/2\) by shrinking the interval.
At \(\rho=1\) the uniform estimate concerns \(Nh(u)\), and \(a=b-1\) allows \(E=1+\log b\).
The triple \(x=y=u=1\) satisfies (1) with zero measure.
The proof gives neither a uniform positive total bound up to the upper endpoint nor a reduction of arbitrary integer polynomials to this family.
This is an intermediate proof review with no Task verdict.

### Evidence and attribution

I checked that the pre-assessment text of C904 v271 through its final sentence with one terminal line break matches the digest recorded in R2177.
The selected decisions and reviews support the quotient bound and the place conventions used here.
Only the height formulas from C933 v4 enter that bound.
The source passages listed below supply the stated conventions and established inputs at their recorded inspection depths.
I accept Dimitrov's Theorem 1 on page 1 of arXiv:1912.12545v1 at the statement scope recorded in the Smy08 unit.
I used the cited local source evidence without reopening the original PDFs or auditing the external proofs.

The reduction modulo \(t-t_0\) is the simple-zero case of Eisenstein's criterion in \(z_1\).
The specified Hun74 passage on primitive products verifies Gauss's lemma.
I found no separate locator for Eisenstein's criterion in the permitted passages.
A checked citation for that criterion remains an attribution follow-up for the responsible author.
The reduction proves the needed case in full, so this leaves no missing mathematical premise.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1024 v4 statement](../../claims/Yin_C_G1024_v4.md#statement) | I checked (1), the rational centers, both bounds in (2), coincident points and the dependence of the constants. |
| [Finding](#finding) | [Size](../../claims/Yin_C_G1024_v4.md#size) | I checked inversion, all finite places, the absolute archimedean constant and both endpoint estimates. |
| [Finding](#finding) | [Relations](../../claims/Yin_C_G1024_v4.md#relations) | I checked the fixed subsums, the quotient space, the monomial replacement and the singularity criterion. |
| [Finding](#finding) | [Bounded degrees](../../claims/Yin_C_G1024_v4.md#bounded) | I checked that the eliminant remains a nonzero polynomial for every fixed product exponent and checked the unbounded case. |
| [Finding](#finding) | [Weights](../../claims/Yin_C_G1024_v4.md#weights) | I checked both six-term equations and the strict weight comparison that bounds both main heights from below. |
| [Finding](#finding) | [Coordinates](../../claims/Yin_C_G1024_v4.md#coordinates) | I checked the inverse matrix, both error heights and independence on further subsequences. |
| [Finding](#finding) | [Elimination](../../claims/Yin_C_G1024_v4.md#elimination) | I checked removal of torsion roots, preservation of degrees and the fixed Laurent support in (9). |
| [Finding](#finding) | [Irreducibility](../../claims/Yin_C_G1024_v4.md#irreducibility) | I checked coprimality, the simple zeros, reduction for every positive power and passage to the fraction field. |
| [Finding](#finding) | [Products](../../claims/Yin_C_G1024_v4.md#products) | I checked proportionality, specialization, signs and the three positive torsion exponents. |
| [Finding](#finding) | [Total measure](../../claims/Yin_C_G1024_v4.md#total) | I checked the house hypotheses, the degree inequality, the common constant and the limits of the result. |
| [Finding](#finding) | [C904 v271 (2)](../../claims/Yin_C_G0904_v271.md#statement) | I checked the minimal relation over the rationals with every quotient height at most the length-dependent threshold. |
| [Finding](#finding) | [Phase estimate](../../claims/Yin_C_G0904_v271.md#phases) | I checked the finite contributions, ordered pair averaging and the change from reflected points to phases. |
| [Finding](#finding) | [Rank estimate](../../claims/Yin_C_G0904_v271.md#rank) | I checked the projection bound and the two constants controlling the rank defect. |
| [Finding](#finding) | [Descent](../../claims/Yin_C_G0904_v271.md#descent) | I checked the degree bound after merging and the base case of two terms. |
| [Finding](#finding) | [C904 v271 decision](../../claims/Yin_C_G0904_v271.md#decision-rank-over-the-coefficient-field) | I checked the selected support for (1) and (2) of that version. |
| [Finding](#finding) | [R2177](Yin_R_G2177_v1.md#finding) | I compared the fixed digest and the independent review of the phase, rank and descent steps. |
| [Finding](#finding) | [C933 v4 place formulas](../../claims/Yin_C_G0933_v4.md#weights) | I checked field normalization, the signs of the finite terms and the product and inverse height rules used in C904. |
| [Finding](#finding) | [C933 v4 decision](../../claims/Yin_C_G0933_v4.md#decision-common-powers-of-conjugates) | I checked selection of the place formulas alone. |
| [Finding](#finding) | [R1818](Yin_R_G1818_v1.md#finding) | I checked the scope of its binding for the field extension and norm conventions in C933 v4. |
| [Finding](#finding) | [Mil22 field facts](../literature/Mil22/readme.md#finite-splitting-field) | I checked the characteristic zero splitting and separability facts used to count extensions of embeddings. |
| [Finding](#finding) | [BGH21 normalization](../literature/BGH21/Yin_U001.md#normalization) | I checked the absolute logarithmic height with local degrees and its leading coefficient convention. |
| [Finding](#finding) | [Smy08 normalization](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I checked the total measure formula, the coefficient bound and the nonzero case of Kronecker’s theorem. |
| [Finding](#finding) | [JT26 resultant convention](../literature/JT26/Yin_U001.md#polynomial-conventions) | I checked the complex resultant convention and the local proof of the determinant criterion over a field. |
| [Finding](#finding) | [Hun74 principal ideals](../literature/Hun74/Yin_U007.md#hun74-principal-ideals) | I checked the polynomial Euclidean domain and Bézout inputs in III.3.9 and III.3.11 for both coprimality arguments. |
| [Finding](#finding) | [Sha23 polynomial roots](../literature/Sha23/readme.md#polynomials) | I checked the complex factorization input of Theorem 6.33 and Corollary 6.34 for the bounded case. |
| [Finding](#finding) | [Hun74 primitive products](../literature/Hun74/readme.md#primitive-products) | I checked Lemma III.6.11 for primitive products over the polynomial ring in the free parameter. |
| [Finding](#finding) | [Smy08 house input](../literature/Smy08/Yin_U001.md#smy08-house) | I checked the recorded Dim19 v1 statement, degree restriction and source inspection limits. |
| [Finding](#finding) | [Dim19 Theorem 1](../../literature/pdf/Dim19.pdf#page=1) | I matched Theorem 1 on page 1 as recorded in the Smy08 unit to the monic irreducible polynomial of the nontorsion unit. |
