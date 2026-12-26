---
author: Yin
---

# Independent review of trace generation by a fractional linear parameter

## Finding

At 2026-12-26T14:55 UTC I found no mathematical gap in the full argument of [C904 v270](../../claims/Yin_C_G0904_v270.md#statement), including (1)–(12), the conditional application to strict records and the example delimiting (11).
I checked the working file with SHA-256 `7335D9F0F70AC05B4E73E83CB1DACD166111975724B5742F0650A02437DE28EF`.
This finding covers that mathematical text and the input scopes below.

Sheng Yin is the human record author.
I was the separately assigned Codex reviewer in a fresh context and had no part in developing the proof.
I received the fixed candidate, review instructions and access to its cited inputs.
I formed my initial findings from the candidate and the mathematical statements and arguments of those inputs before consulting their assessment decisions, source inspection histories or earlier review findings.
I received no separate development dialogue or defense.
I then compared the relevant decisions, source evidence and listed findings with the precise interfaces used here.

### Embeddings and the height threshold

The reciprocal conjugate generates \(K\), and inversion moves \(x\) while fixing \(t\).
Together with \(x^2-tx+1=0\) this gives \(K^\tau=F\) and \([K:F]=2\).
Neither \(x\) nor \(x^{-1}\) can equal \(c\), so \(y\) is finite and nonzero.
Substitution gives \(\tau y=y^{-1}\), \(x+y=(x^2-1)/(x-c)\ne0\) and both factorizations of \(c\pm1\) in (2).
Thus the excluded signs account exactly for \(y=\pm1\).
Every embedding of \(F=E(t)\) over \(E\) extends by either root of the transported quadratic, and properness supplies a moving embedding.
For any such lift, a torsion relation \(x^az^b=\xi\) implies \(|a|=|b|\) by equality and positivity of the heights.
If either exponent vanishes, so does the other.
Otherwise raising to the order of \(\xi\) gives agreement with the identity or inversion on a generating positive power of \(x\), impossible for a moving trace.
This needs neither a real trace nor normality over \(\mathbb Q\).

Equating the two expressions for \(c\) gives (4), independently of the field and the parameter.
Over \(K\sigma(K)\), the local logarithm of the maximum including \(1\) is bounded by the sum of the four positive logarithms, also at finite places.
Conjugacy therefore gives \(H_4(p)\le2h(x)+2h(y)<4\epsilon\).
Bil97, Theorem 5.1, removes all contained torsion translates, including points.
One quarter of its positive infimum suffices when the complement is nonempty, and an empty complement needs no restriction.

For the effective bound I checked the closure in the embedding \((1:X:Y:U:V)\).
With \(A=X+Y\) and \(B=XY+1\), a common prime factor of \(AU-B,A-BU\) would divide \(A^2-B^2\ne0\).
It would be independent of \(U\) and divide both \(A\) and \(B\), impossible since \(B(X,-X)=1-X^2\).
The primitive linear polynomial in \(V\) is absolutely irreducible.
With homogenizing coordinate \(S\) the cubic is
\[
 (X+Y)(UV+S^2)-(XY+S^2)(U+V).
\]
Its terms of degree three in the affine variables exclude a factor \(S\), so dehomogenization rules out any factorization.
The torus open subset contains \((1:2:3:2:3)\) and is dense.
Thus this cubic is the actual closure, of dimension three, defined over \(\mathbb Q\), with \(1\le\delta\le3\).
AV12, Definition 2.1(iii) and Theorem 1.1, give on the complement
\[
 H_4\ge\delta^{-1}(935\cdot4^5\log(16\delta))^{-4\cdot25}
 \ge \tfrac13(935\cdot4^5\log48)^{-100}=4\epsilon
\]
for (6), by monotonicity in \(\delta\).
The strict upper bound suffices for either theorem without an assertion at equality.

### Coordinate identities on a contained translate

The character equation forces a single Laurent monomial of coefficient one before translation.
The torsion multipliers then turn any dependence of the \(X,U\) vectors into the excluded relation at \(p\).
In particular both vectors are nonzero and span different rational lines.
All four Cayley factors are defined and nonzero at \(p\).
On the translate their identity (7) follows by cross multiplication, since \(Z(X)Z(Y)=(XY+1-X-Y)/(XY+1+X+Y)\).

A primitive vector extends to a lattice basis, so \(s\) in its direction is a Laurent coordinate.
For a positive integer \(l\), the negative exponent gives
\[
 Z(\xi s^{-l})=(\xi-s^l)/(\xi+s^l).
\]
Its \(l\) simple zeros and \(l\) simple poles are disjoint in the punctured line, just as for exponent \(l\).
Its values at zero and infinity are \(1,-1\), reversed for exponent \(l\).
At any of those finite nonzero zeros or poles, a different direction retains a nonconstant monomial in the remaining independent coordinates, so both its numerator and denominator have order zero there.
A constant coordinate cannot be either excluded sign and also contributes order zero.
Consequently \(X\) and \(U\) each require a second factor in their own direction, exhausting \(Y,V\) and excluding even one constant.
In each direction the product of the two factors, with right-hand factors inverted, now has trivial divisor on the projective line.
It is constant and its value at zero is \(\pm1\).

For \(Y\) parallel to \(X\), inversion of the Cayley map gives \(Y=-X\) or \(Y=-X^{-1}\).
The first violates \(x+y\ne0\), and the second gives precisely \(c=0\).
For \(Y\) parallel to \(U\), (7) forces the same sign in \(Z(Y)/Z(U)=Z(V)/Z(X)\).
Thus \((y,w)=(z,x)\) or \((z^{-1},x^{-1})\).
Substitution gives the two reciprocal values in (8), both finite and nonzero because \(x+z=0\) and \(xz=-1\) are each forbidden torsion relations.

### Fields and total measure

For \(c\ne0\) every moving embedding yields the same second trace \(y+y^{-1}\ne t\), even if the translate changes.
Separability gives exactly two trace images, each with two distinct lifts.
All four images of the generator lie in \(K\), so \(K/E\) is Galois of degree four.
The matrix \(\left(\begin{smallmatrix}c&-1\\1&-c\end{smallmatrix}\right)\) of \(R_c\) squares to \((c^2-1)I\ne0\), so the automorphism \(\rho\) taking \(x\) to \(y\) interchanges them since it fixes \(c\).
The distinct involutions satisfy \(\rho\tau x=y^{-1}=\tau\rho x\), proving the Klein four assertion.
For \(c=0\), the two distinct numbers \(-x^{-1},x^{-1}\) could not both be conjugates since \(x^2\) generates \(K\).
Both alternatives give degree \(d\), unit status and measure \(\mu\), excluding all remaining torsion outputs.

In the crossed case \(x,y\) are independent with joint degree \(d\).
AD99, Theorem 1.6, at rank two gives \((\mu/d)^2\gg d^{-1}(\log(3d))^{-212}\), since \(2(3(3!)^2-2)=212\).
The same argument excludes any automorphism moving \(x\) off its inverse pair uniformly for \(\mu\le M\) once \(d\) is sufficiently large in terms of \(M\).
This use of the ceiling is separate from the classification.

For the contraction estimate retain \(E\subsetneq F\) and \(h(x)<\epsilon\), now allowing arbitrary \(h(y)\).
For \(y=a/b\) with \(a,b\) nonzero integers of \(K\), subtracting \(\min(\nu_{\mathfrak p}(a),\nu_{\mathfrak p}(b))\) from \(\nu_{\mathfrak p}(b)\) gives precisely the exponent of \((b)(a,b)^{-1}\).
The local weight \(ef\) cancels the divisor \(e\) in the normalized valuation, leaving this exponent times \(f\log p\).
Each complex pair contributes twice, and each embedding of \(\mathbb Q(y)\) has \(d/e_y\) lifts.
Subtracting the repeated archimedean sum from \(d h(y)=(d/e_y)m(y)\) therefore leaves \((d/e_y)\log a_y=\log N_K\mathfrak b_y\).
If \(0<A_K(y)<\mu\), the two alternatives would both force \(A_K(y)=\mu\).
Thus \(h(y)\ge\epsilon\), giving \(m(y)\ge e_y\epsilon\) and \(\log N_K\mathfrak b_y\ge d\epsilon-A_K(y)>d\epsilon-\mu>0\) since \(h(x)<\epsilon\).
Under the stronger \(\mu<\epsilon\), the hypothesis \(0<m(y)\le\mu\) controls \(h(y)\) directly and forces equality at full degree without assuming integrality.

### Signed powers, records and limits

For \(n\ge2\), nontorsion excludes \(x^{n-1}=-\eta\) and \(x^{n+1}=-\eta\).
Solving (2) with \(y=\eta x^n\) gives exactly \(T_{n,\eta}\in F\) by simultaneous inversion, with neither excluded sign.
The minus sign uses \(Z(-a)=1/Z(a)\).
Under \(nh(x)<\epsilon\), either proper parameter field would imply \(h(y)=h(x)\), contradicting \(h(y)=nh(x)>h(x)\).
This proves (11) separately for each sign, including \(n=2\), with no restriction on the height of the parameter.

Writing \(j=n-1\) gives precisely the two coordinates of C904 v116 after a common sign change when \(\eta=-1\).
Its uniform comparison uses the same slope for the angular mean and the circle integral, including resonances.
The common ideal divides \((1-x^2)\), and the bound from \(1+\eta x^j\) controls the finite height.
The shared lower tail is controlled by the endpoint logarithm before removing the cutoff, without any signature assumption.
At frequency \(j\) the logarithm for exponent \(j\) has Fourier coefficient of modulus \(1/2\), while that for \(j+2\) has zero coefficient.
Both have mean zero, so the integral of the maximum equals half their mean absolute difference and is at least \(1/4\).
The two-phase limit is \(4\pi^{-2}\sum_{k\ {\rm odd},\,k>0} k^{-3}=7\zeta(3)/(2\pi^2)\).
Since \((W+2)h_0\to0\), (11) supplies degree \(d/2\) throughout \(1\le j\le W\) for both signs.
Multiplication by this degree gives (12), the limit \(7\zeta(3)/(4\pi^2)\) for growing \(n\), and \(\log a_T=(d/2)h_{\rm fin}(T)=o(d)\).
Within this window the degree argument covers even the possible exceptional pair in C904 v115.
A bounded total measure alone need not make \((W+2)h_0\) tend to zero in a linear window.

At bounded degree the coefficient bounds at multiplicative measure at most two give attainment, so failure of a gap forces infinitely many strict drops to zero.
Below \(\log2\), strict minimality rules out a removable zero root, and the leading and nonzero constant coefficients have modulus one by the root product.
Additivity would give a lower-degree positive competitor from any nontrivial factorization.
Smy71 applies to the resulting monic irreducible unit polynomial strictly below the logarithm of the real root greater than one of \(X^3-X-1\).
Over each embedding of \(L=\mathbb Q(x^j)\) the extensions have identical modulus on \(x\), so summing \(\log^+\) of these moduli gives \(\log^+\) of their product.
Counting the repeated images of \(\gamma=N_{K/L}x\) gives \(\mu=[L:\mathbb Q(\gamma)]m(\gamma)\).
A proper \(L\) would contradict strict decrease even at equality.
For fixed \(C>0\), \(W=\max(1,Cd)\) now works because \(dh_0=\mu\to0\).

In C904 v112 the unique expanding root forces every power to retain degree.
For \(n=30k+1\), the branch with coefficient \(\phi\) gives \(T_{n,+}=\phi\) of degree two and \(d/2=n+1\).
Since \(\lambda_n\downarrow\phi\), we have \(h(x)=\log\lambda_n/d\to0\) and \(nh(x)\to(\log\phi)/2\).
The smaller measure of \(\phi\) precludes strict minimality.
This verifies the claimed limitation on replacing powered height by base height alone.

I accept the external statements and conventions at the recorded primary inspection scopes below.
I found no missing source input for these uses and did not re-audit the original source proofs.
The listed earlier findings support only their indicated fixed interfaces.
For \(E=F\) no embedding fixing \(c\) moves \(t\), and the proof gives no classification there.
This is an intermediate proof review only, with no Task verdict.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Proposition](../../claims/Yin_C_G0904_v270.md#statement) | Reciprocal unit, all generating powers, proper parameter field, strict heights, alternatives and total measure. |
| [Finding](#finding) | [Embeddings](../../claims/Yin_C_G0904_v270.md#embeddings) | Inversion, nonvanishing, Cayley identity, both lifts and independence modulo torsion. |
| [Finding](#finding) | [Height](../../claims/Yin_C_G0904_v270.md#height) | Fixed cubic, actual projective closure, tuple normalization, qualitative and explicit thresholds. |
| [Finding](#finding) | [Torsion coset](../../claims/Yin_C_G0904_v270.md#coset) | Constant and signed exponents, orders along primitive directions, all sign pairings and (8). |
| [Finding](#finding) | [Fields](../../claims/Yin_C_G0904_v270.md#fields) | Quantifier over embeddings, relative Galois group, disjoint cases and bounded-measure exclusion. |
| [Finding](#finding) | [Denominators](../../claims/Yin_C_G0904_v270.md#denominator) | Cancelled ideal, local degrees, complex multiplicities, leading coefficient and strict inequalities (9)–(10). |
| [Finding](#finding) | [Powers](../../claims/Yin_C_G0904_v270.md#powers) | Both signs, nonvanishing and separate generation below the powered threshold in (11). |
| [Finding](#finding) | [Window](../../claims/Yin_C_G0904_v270.md#window) | Uniform substitution, degree multiplier, finite contribution, lower bound and limit in (12). |
| [Finding](#finding) | [Strict records](../../claims/Yin_C_G0904_v270.md#records) | Unrestricted conditional reduction, norm descent, linear windows and the Salem boundary. |
| [Finding](#finding) | [Input distinctions](../../claims/Yin_C_G0904_v270.md#origin) | Scope of source uses, mathematical comparisons and the full parameter field limitation. |
| [Finding](#finding) | [Smy08, arXiv:math/0701397v2, (3)–(5)](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Primitive minimum, total logarithm, field invariance, fixed-degree finiteness and the irreducible measure-one criterion. |
| [Finding](#finding) | [BGH21, arXiv:2108.09857v5, §2, p. 4](../literature/BGH21/Yin_U001.md#normalization) | Absolute values in any containing field, integer prime valuations, ramification, residue degree and norm. |
| [Finding](#finding) | [Bil97, pp. 465–467 and 474–475](../literature/Bil97/Yin_U001.md#bil97-u001) | Published edition, inspected conventions, attribution and theorem scope. |
| [Finding](#finding) | [Bil97, height](../literature/Bil97/Yin_U001.md#strict-small-points-and-orbit-measures) | Projective tuple with leading coordinate one and all local weights in (5). |
| [Finding](#finding) | [Bil97, Theorem 5.1](../literature/Bil97/Yin_U001.md#torus-bogomolov-complement) | Fixed closed torus subset and positive infimum off all contained torsion translates. |
| [Finding](#finding) | [AV12, Theorem 1.1, p. 357](../literature/AV12/Yin_U001.md#av12-u001) | Published bound for a proper \(\mathbb Q\)-irreducible variety of dimension three in ambient dimension four. |
| [Finding](#finding) | [AV12, Definition 2.1(iii), p. 360](../literature/AV12/Yin_U001.md#degree-of-definition) | Set-theoretic degree of definition for the projective closure used in (6). |
| [Finding](#finding) | [AD99, Theorem 1.6](../literature/AD99/Yin_U001.md#ad99-u001) | Published rank-two product of absolute heights, joint degree and logarithmic exponent for the large-degree exclusion only. |
| [Finding](#finding) | [AD99, height conventions](../literature/AD99/Yin_U001.md#ad99-height-obstruction-conventions) | Individual absolute heights and the distinction between joint degree and obstruction index. |
| [Finding](#finding) | [Smy71, p. 169](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Strict multiplicative threshold converted to total logarithms for the monic irreducible record. |
| [Finding](#finding) | [C345 v78, hypotheses](../../claims/Yin_C_G0345_v78.md#statement) | Torsion-separated reciprocal conjugates and the separate strict-record comparison. |
| [Finding](#finding) | [C345 v78, automorphisms](../../claims/Yin_C_G0345_v78.md#subfields) | Off-pair image inside the original field at bounded total measure. |
| [Finding](#finding) | [C901 v42, field assertion](../../claims/Yin_C_G0901_v42.md#statement) | Fixed ceiling and all powers in the reciprocal specialization. |
| [Finding](#finding) | [C901 v42, height product](../../claims/Yin_C_G0901_v42.md#independent) | Equal field degrees for independent internal conjugates. |
| [Finding](#finding) | [C901 v42, automorphisms](../../claims/Yin_C_G0901_v42.md#fields) | Untwisted field only, with distinct torsion twists excluded by power generation. |
| [Finding](#finding) | [C904 v116, (1)](../../claims/Yin_C_G0904_v116.md#statement) | Exact shifted quotient for arbitrary nontorsion units, both signs and the entire real window. |
| [Finding](#finding) | [C904 v116, angular comparison](../../claims/Yin_C_G0904_v116.md#powers) | Fixed frequencies, resonance and equal multiplicities for powered conjugates. |
| [Finding](#finding) | [C904 v116, logarithms](../../claims/Yin_C_G0904_v116.md#logs) | Common ideal, finite height, radial error and uniform removal of the lower cutoff. |
| [Finding](#finding) | [C904 v116, integral](../../claims/Yin_C_G0904_v116.md#profile) | Fourier lower bound and the two-phase limit before multiplying by degree. |
| [Finding](#finding) | [C904 v116, decision](../../claims/Yin_C_G0904_v116.md#decision-whole-window-height-profile-reviewed) | Adopted uniform height scope and distinction from the earlier degree exception. |
| [Finding](#finding) | [Unrestricted contract](../../tasks/Yin_T_G0002_v1.md#contract) | Definition of the full class of integer competitors and the gap alternative used conditionally. |
| [Finding](#finding) | [C933 v35, (9)](../../claims/Yin_C_G0933_v35.md#records) | Strict minima, attainment, unit and reciprocal reduction, and degree descent by the relative norm. |
| [Finding](#finding) | [C904 v112, family](../../claims/Yin_C_G0904_v112.md#statement) | Indices, exact degree, Salem signature and the smaller quadratic quotient. |
| [Finding](#finding) | [C904 v112, real roots](../../claims/Yin_C_G0904_v112.md#real) | Unique expanding root, positive branch equation and decrease to the golden ratio. |
| [Finding](#finding) | [C904 v112, factors](../../claims/Yin_C_G0904_v112.md#torsion) | Cyclotomic exclusion and irreducibility supporting the stated degree. |
| [Finding](#finding) | [R562 v78](Yin_R_G0562_v78.md#record-field-restrictions) | Independent coverage of the C345 v78 internal conjugate argument only. |
| [Finding](#finding) | [R562 v1099](Yin_R_G0562_v1099.md#finding) | Independent coverage of the C901 v42 joint degree and untwisted automorphism conclusion. |
| [Finding](#finding) | [R562 v1768](Yin_R_G0562_v1768.md#finding) | Independent coverage of the uniform C904 v116 height comparison, finite part and integral. |
| [Finding](#finding) | [R1890 v1](Yin_R_G1890_v1.md#finding) | Independent coverage of the C933 v35 strict minimum and norm reduction only. |
| [Finding](#finding) | [R562 v1763](Yin_R_G0562_v1763.md#finding) | Independent coverage of the C904 v112 family, irreducibility, limit and quadratic competitor. |
| [Finding](#finding) | [C904 v136, polynomial](../../claims/Yin_C_G0904_v136.md#norm) | Comparison of the four-variable polynomial after renaming, without its Frobenius estimates. |
| [Finding](#finding) | [C904 v121, two signs](../../claims/Yin_C_G0904_v121.md#product) | Comparison of Cayley products and joint generation only. |
| [Finding](#finding) | [C933 v23, ideal relation](../../claims/Yin_C_G0933_v23.md#relations) | Comparison with the separate principal relation and its finite charge. |
| [Finding](#finding) | [C904 v115, degree comparison](../../claims/Yin_C_G0904_v115.md#statement) | Earlier possible exception in a bounded-measure linear window. |
| [Finding](#finding) | [C904 v119, quotient height](../../claims/Yin_C_G0904_v119.md#statement) | Comparison with the hypothesis of vanishing quotient height. |
| [Finding](#finding) | [C904 v123, unrestricted times](../../claims/Yin_C_G0904_v123.md#statement) | Comparison with a small quotient at unrestricted exponents. |
