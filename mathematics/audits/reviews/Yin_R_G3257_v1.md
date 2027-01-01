---
author: Yin
---

# Independent review of the two bounds near a rational exponent ratio

## Finding

At 2027-01-01T09:48 UTC I found both inequalities in (2) of [C1024 v4](../../claims/Yin_C_G1024_v4.md#statement) proved for every stated rational center, including zero and one.
For each center the same neighborhood and positive constant work for both bounds, uniformly in the allowed integers and inverse images.
The second bound permits a logarithmic loss at one.
This is an intermediate proof review and makes no Task decision.

Sheng Yin is the human record author.
I worked as an isolated Codex reviewer with no role in developing or repairing the proof.
I checked the entire working file `mathematics/claims/Yin_C_G1024_v4.md` with SHA-256 `93E0221AEEAC850C0E6EBD9E7E4CE89D0BC36ECBC070EE0DBEC563412D467D4E`.
I received the fixed input, scope, startup facts and review requirements without development dialogue or author defenses.
I formed my initial findings from the candidate and the mathematical inputs with assessment histories withheld.
I then checked the selected C904 v271 decision, the relevant coverage of R2177 and the cited source evidence.
The argument uses no conclusion about irrational limits from C1024 v3.

### Size and quantifiers

Nonvanishing of \(u\) and both denominators gives \(B(x)B(y)\ne0\), so reversal gives \(G(1/x)=1/G(x)\) and the corresponding identity for \(y\).
At each place simultaneous inversion can therefore arrange \(1\le |u|^r=|xy|\le L^2\).
At a finite place \(L>1\) gives equal numerator and denominator trinomial moduli \(L^b\) at the larger point and forces \(L^{b+1}=|u|\le L^{2/r}\), which is impossible.
With \(L=1\) the product forces both moduli and \(|u|\) to equal one.

At an infinite place the reverse triangle inequality for \(B\) and the upper bound \(3L^b\) for the denominator give
\[
  1-e^{-\delta\lambda}\le e^{-\lambda}+3e^{-(b+1-2/r)\lambda/b}.
\]
Here \((b+1-2/r)/b\ge2/3\).
For \(\lambda\ge1\) the left side is at least \(\delta/(1+\delta)\ge\delta/2\), giving \(\lambda\le(3/2)\log(8/\delta)\).
For \(\lambda<1\) the bound by a constant times \(E\) is immediate.
Both moduli lie in \([1/L,L]\) after the choice of orientation, and \(N|\log|u||\le6\lambda\).
This proves (3) in either orientation and bounds both heights by \(CE/b\) since all finite contributions vanish.

Failure of a local positive bound for \(Nh(u)\) at a fixed \(\rho\) supplies a sample within \(1/j\) of \(\rho\) with \(Nh(u)<1/j\) for each positive integer \(j\).
Here \(N\ge br\), so \(brh(u)\to0\) even when \(r\) varies.

### Fixed equations and bounded exponents

In a fixed Laurent equation the height of each monomial quotient is bounded by the sum of the entry heights weighted by the absolute exponent differences.
A minimal vanishing part of size \(s\) has \(s\ge2\), nonzero rational coefficients and no nonempty proper vanishing subsum.
Thus C904 v271 (2) over \(\mathbb Q\) bounds the field degree of all its quotients once every pair has height at most \(1/(16s^2)\).
The two-term bound is one.
Repeated monomial values cause no difficulty since the theorem permits indexed lists with equal entries.
For bounded degree \(d\) and bounded height \(h\) the coefficient bounds \(\binom{d}{j} e^{dh}\) give finitely many primitive minimal polynomials.
The heights tend to zero, so eventually every quotient has height zero and is a root of unity by Kronecker.
There are finitely many partitions, allowing a common subsequence and tail for all the required parts.

If an integral vector lies in the rational span \(D\), some positive multiple is an integral combination of relations holding throughout that tail.
Taking a root of a torsion value preserves torsion.
The difference of two exponent vectors in the same part therefore maps to zero in the quotient used in (4).
The values at the chosen sample already sum to zero within the part, and all its terms gain one common Laurent monomial.
One common denominator clears the coordinates of the finitely many basis images, so the selected independent entries receive separate \(m\)-th powers.
This proves the formal identity even with variable torsion values, coincident entries or further dependencies among the coordinates.
An identically zero determinant needs no relations.

For two polynomials of degree \(e\) the determinant tests a square map of dimension \(2e\).
A common nonconstant factor gives the indicated kernel vector, and coprimality forces \(P\mid B\) in \(AP+BQ=0\), hence both multipliers vanish by degree.
This criterion works over both coefficient fields used in the proof.
With \(a,b\) fixed, \(x\) is a common root of the polynomials defining \(J(u,u^r)\) since \(u^r/x=y\), including \(x=y\).
For large positive \(t\), the leading and constant coefficients of the two polynomials at \(v=t^r\) are respectively \(1,-t\) and \(-t,v^{2b+1}\).
For every root of \(L_t\) of sufficiently large modulus, \(|X|^{b+1}\le6t\).
Since \(2/(b+1)<1\), the modulus of any product of two roots of \(L_t\), even the same root twice, is eventually less than \(t^r\).
Complex factorization gives \(J(t,t^r)\not\equiv0\).
Bounded \(r\) leaves finitely many possible \(u\) of positive height, contradicting \(Nh(u)\to0\).
For \(r\to\infty\), distinct exponent pairs in the collected polynomial yield distinct integers \(i+rj\) eventually.
Since \(h(u^r)=rh(u)\to0\), a minimal part forces a nonzero power of \(u\) to be torsion.
This excludes every bounded subsequence of \(b\).

### Heights and the error coordinate

Now \(E\le1+\log b\) gives \(h(x),h(y)\to0\), so \(U,V,T,S\) all have heights tending to zero.
Division by \(xZ\) gives the signs in (5) since \(B^*(x)/Z=1/Z-1/W-1\).
If \(h(Z)\to0\) on a subsequence, \(h(W)=a h(Z)/b\) and the identities for \(Z',W'\) make both six-term lists eligible for the same subsum argument.
A nontorsion unit has an embedding with \(|u|\ne1\), which extends to the joint field.
The normalized logarithmic weights of \(x,y\) sum to \(r\), so one is \(s\ge r/2\).
In its equation \(bs>as\) and \(bs\ge3/2>0\).
The remaining weights \(1-(b+1)s,1-(a+1)s,1-s\) are at most \(1/2\).
The term of unique weight cannot have a torsion quotient with any partner in its part.
Thus \(h(Z)\) stays bounded away from zero on a tail, and \(h(Z')\ge h(Z)-h(T)\) does also.
In particular \(h(u)/h(x)\to0\).

Writing \(d_0=bk+al\), I obtain \(qd_0-ln=b\) and \(pd_0+kn=a\).
These give (6) with \(H=u^{rd_0}\), \(RR'=u^{nr}\) and \(UV=u^{2-r}\).
The height of either error power is at most \(C|n|E/b\).
For \(\rho<1\) this tends to zero by \(n=o(b)\) and bounded \(E\), including \(p=0,q=1,n=a\).
At \(\rho=1\) we have \(p=q=1\) and \(n=a-b\), giving the vanishing factor \(\delta(1+\log(1/\delta))\).
Also \(h(H)\le |k|h(T)+|l|h(S)\to0\).

For fixed integers \(i,j\), torsion of \(U^iR^j\) gives \(|nj-i|=|i|h(u)/h(x)\) on the tail.
The integer on the left must eventually vanish, forcing \(u^i\) torsion and \(i=0\).
When \(n\ne0\) this forces \(j=0\), even on any further subsequence.
When \(n=0\), both error entries equal one and the class of \(U\) alone suffices.
No independence of \(V,R',H\) is required, including when \(r=2\) gives \(UV=1\).

### Elimination and irreducibility

Substitution into (5) and multiplication by \(t^q\) give exactly (7).
For \(p<q\) the extreme coefficients are \(R^{-l}\) and \(-UR^l\).
For \(p=q=1\) both pairs retain degree two and nonzero constant term in (8) since \(R,R'\) are nontorsion.
Exact proportionality requires \(0<p<q\).
Then \(B_0(0)=-1\), and at a common root the equations \(z-v=1\) and \(1-1/z+1/v=0\) with \(z=t^q,v=t^p\) give \(zv=-1\).
Every removed root is torsion, so the monic rational gcd has constant term \(\pm1\), including the trivial gcd.
For example \(p=2,q=7\) gives a common root \(t=e^{\pi i/3}\), since \(t^7-t^2=1\) and \(t^7+t^5=1\).
Both \(w^q=Z\) and \((w')^q=Z'\) have positive height in this case, so division preserves the two selected roots.
The polynomial \(t^q-t^p-1\) increases from \(-1\) at one to infinity with positive derivative on \((1,\infty)\).
Its simple root there survives division, and \(D_0\) divides this degree \(q\) factor since \(B_0(0)\ne0\).
Consequently \(\deg D_0\le q-1\) and \(e\ge q+1\).

The two polynomials in (9) share \(w\) because \(ww'=H\).
Their determinant is fixed over \(\mathbb Q\) in the small entries on each branch, as all varying exponents are absorbed into those entries.
After (4) it vanishes identically.
All extreme coefficients stay nonzero as rational functions because they are nonzero at the original sample.
In particular a dependence of the second pair on \(z_1\) causes no degree loss.

For \(n\ne0\) the independent variable \(z_2\) makes \(R=R^0 z_2^m\) transcendental over \(\mathbb C\).
For \(p<q\) a common nonzero root forces \(z-v=1,zv=-1\) with \(z=t^q R^{-l},v=t^p R^k\).
These force complex constants, contradicting \(v^q/z^p=R\).
A multiple root of the inner factor of \(A\) forces \(z-v=1,qz=pv\), again determining constants.
The inner factor has degree \(q\) and nonzero constant term even at \(p=0\), where that term is \(-R-1\).
Thus it supplies a simple zero, and \(B_0(0)\ne0\).
For \(p=q=1\), zero is simple in \(A\) and misses \(B_0\), while a nonzero common root requires \(1/(1-R)=1-1/R\), hence \(R^2-R+1=0\).
For \(n=0\) the gcd division gives coprimality over \(K\) by Bézout and the surviving real root supplies simplicity.

Coprimality excludes a nonconstant factor in \(K[t]\) alone.
At the selected simple zero the coefficient of \(z_1^m\) survives, so two factors of positive \(z_1\)-degree would reduce to monomials of their original positive degrees.
Their constant coefficients would both vanish there, giving a zero of multiplicity at least two in \(A/D_0\).
This proves irreducibility in \(K[t,z_1]\) for every \(m\ge1\).
Positive \(t\)-degree then forces primitivity over the unique factorization domain \(K[z_1]\).
Gauss's lemma makes the product of two primitive factors primitive, so clearing denominators could leave only a unit scalar in a factorization of this primitive polynomial.
This justifies passage to \(K(z_1)[t]\).

### Root products and total measure

The vanishing determinant gives a common nonconstant factor over \(K(z_1)\), so equal degrees and irreducibility of the first polynomial in (9) force proportionality.
Reversal exchanges the extreme coefficients and multiplies the new constant by \(H^e\), giving (10) with both signs accounted for.
The ratios belong to the original rational function field in the \(z_j\) with denominators nonzero at the sample.
Thus evaluation at all ones uses no specialization of the auxiliary algebraic closure.

For \(n\ne0,p<q\) the product is \(UV(RR')^{2l}\), and \(H^{2q}=T^2(RR')^{2l}\) gives exponent \(N\).
At \(\rho=1\) the two ratios are \(U/R,V/R'\), giving exponent \(2br+nr+r-2=(a+b+1)r-2\).
For \(n=0\) the signs from \(D_0\) cancel, \(q\mid b\) and \(H=u^{br/q}\), giving exponent \(ebr/q+r-2\).
All three exponents are positive even for \(r=1\).
Each forces \(u\) torsion, which closes the contradiction for the first bound.

A rational unit is \(\pm1\), so the nontorsion unit \(u\) has a monic irreducible noncyclotomic minimal polynomial of degree \(d>1\).
Every embedding of its field extends to the joint field.
Dimitrov's bound and (3) yield \(d\ge N\log 2/(4CE)\).
If \(Nh(u)\ge c_0\), then \(m(P_u)=dh(u)\ge c_0\log 2/(4CE)\), so one may take \(c=c_0\min(1,\log 2/(4C))\).
The height convention includes the leading coefficient and counts both embeddings of every complex pair.
Shrinking the interval below one bounds \(E\), while \(a=b-1\) at the upper limit gives \(R=x^{-1}\) and \(E=1+\log b\).
The example \(x=y=u=1\) satisfies (1) with zero measure.
The proof gives neither a uniform positive total bound at one nor a reduction of arbitrary integer polynomials to (1).

### Source checks and limits

I found the mathematical inputs sufficient at their recorded scopes.
C904 v271 selects a proved decision covering (2), and R2177 covers the same relative degree statement and descent.
Its recorded digest matches the pre-assessment body with LF line endings and one final newline.
I checked the phase and rank estimates feeding the descent, including the \(12+4=16\) height cost and the strict rank bound \((53/64)(1-1/s)<1\) when all degrees meet the threshold.
Merging over the field generated by a quotient of degree below the threshold preserves minimality and the remaining pairwise height bounds.
Only the resulting quotient bound over \(\mathbb Q\) enters C1024 v4.

I used the local source checks for the stated editions and interfaces without reopening originals or auditing the external proofs.
In particular I accept Dimitrov's 2019 v1 Theorem 1 at statement scope solely for the second bound.
The resultant sign convention does not affect the determinant's zero set.
For attribution, the local simple-zero argument is the Eisenstein criterion over \(K[t]\) at \(t-t_0\).
The candidate proves this case directly and links Gauss's lemma for the subsequent change of coefficient ring.
The separate Hungerford locator below identifies Eisenstein's criterion for that first step.
This attribution adds no premise to the proof.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1024 v4 statement](../../claims/Yin_C_G1024_v4.md#statement) | I checked (1), the common constants in (2), coincident points and both endpoints. |
| [Finding](#finding) | [Size](../../claims/Yin_C_G1024_v4.md#size) | I checked placewise inversion, the unit property and uniformity in (3). |
| [Finding](#finding) | [Fixed equations](../../claims/Yin_C_G1024_v4.md#relations) | I checked minimal parts, saturation, the substitutions in (4) and the determinant criterion. |
| [Finding](#finding) | [Bounded degrees](../../claims/Yin_C_G1024_v4.md#bounded) | I checked the contradiction sequence, the fixed determinant and both ranges of the product exponent. |
| [Finding](#finding) | [Weights](../../claims/Yin_C_G1024_v4.md#weights) | I checked (5), the simultaneous partitions and the strict weight comparison for the larger weight. |
| [Finding](#finding) | [Coordinates](../../claims/Yin_C_G1024_v4.md#coordinates) | I checked (6), both limits for the error heights and independence on every further subsequence. |
| [Finding](#finding) | [Elimination](../../claims/Yin_C_G1024_v4.md#elimination) | I checked (7) through (9), the exceptional gcd, retained degrees and collapsed coordinates. |
| [Finding](#finding) | [Irreducibility](../../claims/Yin_C_G1024_v4.md#irreducibility) | I checked coprimality, simple zeros in each case and both polynomial ring arguments. |
| [Finding](#finding) | [Products](../../claims/Yin_C_G1024_v4.md#products) | I checked (10), specialization, reversal signs and all three torsion exponents. |
| [Finding](#finding) | [Total measure](../../claims/Yin_C_G1024_v4.md#total) | I checked the degree estimate, both examples and the neighborhood restriction for bounded loss. |
| [Finding](#finding) | [C904 v271](../../claims/Yin_C_G0904_v271.md#statement) | I used (2) for minimal rational subsums at the pairwise threshold, including two terms. |
| [Finding](#finding) | [Relative phases](../../claims/Yin_C_G0904_v271.md#phases) | I checked the normalization in (3) and (4) leading to the rank bound. |
| [Finding](#finding) | [Rank estimate](../../claims/Yin_C_G0904_v271.md#rank) | I checked the projection and scaling costs in (1). |
| [Finding](#finding) | [Degree descent](../../claims/Yin_C_G0904_v271.md#descent) | I checked strictness of the threshold and preservation of the ratio field after merging. |
| [Finding](#finding) | [C904 decision](../../claims/Yin_C_G0904_v271.md#decision-rank-over-the-coefficient-field) | I verified selection and scope for the quotient bound. |
| [Finding](#finding) | [R2177](Yin_R_G2177_v1.md#finding) | I checked the earlier independent coverage of C904 v271 (1) and (2) after forming my findings. |
| [Finding](#finding) | [BGH21 height](../literature/BGH21/Yin_U001.md#normalization) | I checked the local degrees and absolute values in the recorded v5 convention on page 4. |
| [Finding](#finding) | [Smy08 normalization](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I checked the leading coefficient, finiteness at bounded degree and height, and Kronecker's criterion for nonzero numbers. |
| [Finding](#finding) | [House estimate](../literature/Smy08/Yin_U001.md#smy08-house) | I checked the recorded primary statement for a monic irreducible noncyclotomic polynomial of degree greater than one. |
| [Finding](#finding) | [Dimitrov, Theorem 1](../../literature/pdf/Dim19.pdf#page=1) | I used page 1 of arXiv 1912.12545v1 through the preceding source record at statement scope only. |
| [Finding](#finding) | [JT26 resultant](../literature/JT26/Yin_U001.md#polynomial-conventions) | I checked agreement of the complex vanishing criterion with the Section 2 convention. |
| [Finding](#finding) | [Hungerford on principal ideals](../literature/Hun74/Yin_U007.md#hun74-principal-ideals) | I checked III.3.9 and III.3.11 for Bézout over a polynomial ring over a field. |
| [Finding](#finding) | [Complex factorization](../literature/Sha23/readme.md#polynomials) | I checked Theorem 6.33 and Corollary 6.34 on page 54 for the large parameter argument. |
| [Finding](#finding) | [Primitive products](../literature/Hun74/readme.md#primitive-products) | I checked Lemma III.6.11 for the polynomial ring in the free parameter over the field \(K\). |
| [Finding](#finding) | [Eisenstein attribution](../literature/Hun74/readme.md#eisenstein) | I matched Theorem III.6.15 to the locally proved reduction at a simple zero for attribution only. |
