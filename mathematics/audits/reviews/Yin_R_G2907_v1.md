---
author: Yin
---

# Independent review of product multiplicities and inertia in C994 v4

## Finding

At 2026-12-30T15:19 UTC I found no mathematical gap in the [statement](../../claims/Yin_C_G0994_v4.md#statement) or the arguments of C994 v4 under their stated hypotheses.
I reviewed the entire 31,966-byte working file with SHA-256 `8DB3AD2EB309D766D39CB8D190DD6CC878497DD13437CD7866B44A98BD285682`.
Sheng Yin is the human record author.
I worked as a separately assigned Codex reviewer in a fresh context and took no part in proof development.
The brief identified the intermediate question, the strict record setting, the earlier adoptions and the checks requested.
I formed my initial findings from the candidate and the cited mathematical arguments with assessment histories withheld, without proposer dialogue or defenses.
I then checked the relevant decisions, earlier findings and local source evidence.

The conditions detect multiplicities at a single residue and can exclude radicals there.
For the sextic, rational conjugation excludes all ten residual roots from \(\mathcal D\).
The hypotheses of (6) fail at every forced residue.
The [question about surviving factors](../../strategies/Yin_S_G0068.md#surviving-factors) supplies context only.
This review gives no Task verdict.

### Hypotheses and common division

I checked the total natural logarithm with multiplicities and the leading coefficient included.
On shrinking strict records the norm descent in C933 v35 preserves positivity because extensions of any given embedding of the power field have the same modulus on the original root.
A degree drop would give a lower-degree unit of measure at most \(\mu\), contradicting strictness.
Reciprocity identifies \(p\) with the coefficient at depth \(q\) in C345 v958, so \(q/d\le q|p|/d=o(1)\).
Over the field of all roots of unity the actions in C995 v1 move \(a\) through at least \(b\to\infty\) images, distinct also on \(a^q\) by equality of the two generated rational fields.
This excludes \(-p-s\) uniformly in \(s\).
A product equality uses at most four pair labels, so independence or constancy of relations on each block of size \(b>4\) forces the two signed sums to agree formally.
Only the zero sum permits several inverse pairs.

The \(d\) squares, \(d(d-2)/2\) mixed products and one inverse product give \(1+d^2/2\) distinct denominator factors.
Conjugation invariance and integrality give integer coefficients for \(F_2,Q,H\).
The ordered partial fractions show that multiplication by \(H\) leaves degree at most \(\deg H-1\).
Since \(D/H=(1-Z)^{d-1}Q\), the normalized common divisor of \(DS,DT\) is \((1-Z)^{d-1}QJ\).
Since \(f_0=1\) and \(f_q=s\), reversal of \(HS\) and \(HT/s\) gives monic integral polynomials.
Each constant-one factor over \(K\) is a product of linear factors with integral inverse roots, hence has coefficients in \(\mathcal O_K\).

At each \(\lambda=ab\ne1\), removing the other denominator factors leaves the ordered coefficient pair proportional to \((2,a^q+b^q)\) for mixed products and \((1,a^q)\) for squares.
The scalar is nonzero by root simplicity, product uniqueness and \(a^q\ne-c\).
Thus \(J(\lambda^{-1})\ne0\) in characteristic zero.
The factor \(1-XY\) handles inverse partners, and the square calculation gives (2) directly.
Replacing \(X^{-1}\) by \(-(P(X)-1)/X\) and doing the same for \(Y\) permits monic division over \(\mathcal O_K\).
Evaluation on the full grid of distinct roots kills the remainder of degree below \(d\) successively in each variable.
This proves the integral identities before reduction, with no division by a reduced value of \(J\) or by two.

### Reduction at repeated roots

The coprime primary factors in each variable give all the truncated local rings in (3), including equal residues with two independent variables.
Here \(1+u\) is a unit and the difference between \((XY)^{-1}\) and \(\rho\) is \(-\rho u/(1+u)\).
The remaining factor after extracting the root of \(\bar V\) has nonzero constant term.
The inverse-pair factor contributes \(u^\delta\) up to a unit.
For equal \(q\)-th powers, extracting the odd part of \(q\) gives a difference quotient with constant term one, followed by the \(h\)-th power map.
For unequal powers the whole sum is a unit.
These reversible steps prove (3) including \(r_\rho=0\).

When \(\epsilon=0\), scaling \(y\) by the unit \(1+x\) preserves the truncations and takes \(x+y\) to \(u\).
Each nonzero binary digit of an exponent goes to exactly one variable, so choices respecting both truncations give distinct surviving monomials.
The first vanishing exponent is one more than the maximum in (4), with the shift \(\delta\) already supplied.
For \(\epsilon=1\) both factors in (3) remain relevant.
Persistence of vanishing under multiplication by \(u\) justifies the maximum over pairs and the empty case.
The separate diagonal identity remains an additional constraint.

Squaring coefficients with \(Z\) fixed preserves \(\bar P\) and sends the series for \(f_j\) to \(\bar S\).
It also gives \(\bar F_2=\bar P\), establishing the first identity in (5).
Removing the original diagonal and the disjoint \(d\) ordered inverse pairs before halving counts exactly the mixed factors, even at a collision.
A zero of the extra numerator has order \(h\) by the odd exponent after removing Frobenius powers, and \(\bar c=0\) contributes none.
The bound counts all finite roots since \(\bar V(0)=1\) and allows a degree drop.

### Inertia and the number of classes

For odd \(n\), separability of \(Z^n-1\) modulo two gives distinct reductions of all \(n\) roots.
This proves uniqueness of the odd-order lift and forces inertia to fix it.
The surviving phases of v2 have orders dividing six, so inertia fixes their coefficient fields including the case \(c=0\).
The general argument assumes directly that \(I\) fixes \(V\).

For each of \(L/\mathbb Q\) and \(L/L^I\), the decomposition group has order \(ef\) and maps onto the group of the residue extension of order \(f\).
Indeed for a base residue field of size \(Q_0\) the \(Q_0\)-power map has order \(f\) on the field of size \(Q_0^f\), since an exponent \(0<j<f\) giving the identity would make all \(Q_0^f\) elements roots of \(X^{Q_0^j}-X\).
The second Galois group equals its own inertia group at this prime.
Both ramification indices are therefore \(|I|\), and multiplicativity gives index one below in \(L^I/\mathbb Q\).
This needs no normality of that intermediate field over \(\mathbb Q\).

The integral inverse roots give factors \(1-Z/z\).
Precisely the local units \(z\) above \(\rho\) contribute positive valuation at \(\eta\), and a nonunit inverse root contributes zero valuation.
When \(V(\eta)\ne0\) each orbit product belongs to \((L^I)^\times\), so its positive valuation is an integer for \(v(2)=1\).
Thus \(r=\sum a_i l_i\) and \(k=\sum a_i b_i\ge\sum a_i\), counting the common multiplicity of each orbit.
For \(k=1\) there is one simple orbit.
A zero at the lift precludes this finite bound.

Within one orbit the equivalence classes have equal fiber size.
A torsion ratio reducing to one has only its two-primary part, and all ratios within a single fiber to a fixed member lie in the cyclic group generated by one of largest order \(2^a\).
For \(a>0\) the class stabilizer is transitive on its fiber and acts there through the affine group of order \(2^a2^{a-1}\).
Hence the fiber size is a power of two, including the singleton case \(a=0\).
The class count is therefore divisible by the odd part of \(l_i\).
Membership in \(\mathcal D\) is invariant under inertia, and the torsion multiplier in a defining relation belongs to \(L\) by division.
An element fixing every original root changes the represented number by a ratio whose positive power is torsion.
It fixes the class, so the transitive class action factors through \(I_P\).

This gives the stated divisibility for a radical orbit and forces a torsion orbit to have size a power of two.
For general finite \(k\) the necessary sums count orbit lengths with repetitions.
Binary carrying gives the bound on the number of ones for torsion, and overlaps between different orbits prevent adding their class counts.
For \(k=1\) the unique orbit gives (6), and an odd part exceeding one excludes torsion throughout that orbit.
The embedding of \(I_P\) into the product of the symmetric groups on the residue fibers proves the sufficient prime test.

### Arithmetic and conjugation for the sextic

I obtained \((-5,2,1,-2,-1,10)\) for \(g_0\) at the six indicated integers.
The rational root test and the three sign changes give an irreducible cubic with two roots in \((-2,2)\) and one above two.
The two negative images of \(t_0^2-4\) exclude a square in the cubic field generated by the root \(t_0>2\).
This proves degree six and gives the unique pair off the circle.
Sending each representative in turn to the real root above one isolates its exponent in any torsion relation.
Independence gives both the six distinct powered images and uniqueness for every noninverse product.

I recomputed the displayed coefficient lists by exact integer arithmetic.
For \(p_j=\sum_{a\in R}a^j\) I used the power sums of \(P\) through \(j=24\).
The power sums for \(F_2\) and \(Q\) are respectively \(p_{2j}\) and \((p_j^2-p_{2j}-6)/2\) on their lists of factors.
For either list with sums \(s_j\), logarithmic differentiation gives \(jA_j=-\sum_{i=1}^j s_iA_{j-i}\) for its product coefficients starting at \(A_0=1\).
This reproduced both lists, and I also expanded the displayed determinant using \(t^3=t^2+3t-1\).
The two traces in each quartic have sum \(vw\) and product \(v^2+w^2-4\), giving the middle coefficient \(5-t^2\).
Multiplication recovered every coefficient of \(H\).
Forward division through \(f_{19}=1432\) and the two convolutions agreed through degree eighteen, including the trailing zeros.
The degree bound makes the check exact.
Substitution of \(Z+Z^{-1}\) into \(g,w\) verified both factorizations in (8).

Modulo seven I obtained the displayed three power lists and \(t^{49}-t\) with coefficients \((1,5,6,3)\) modulo \(g\).
The next remainders had lists \((2,2,1),(5,2),(5)\).
This excludes both linear and quadratic factors, since their roots satisfy \(t^{49}=t\).
Any proper factorization of a quintic has a factor of degree at most two, and monic rational factors of \(g\) would remain monic of the same degree modulo seven by integrality.
I verified \(w(-2)=2,\ w(0)=-2\) and \(w-(t+1)g=t^4+4t^3+5t^2-4\).
A common root away from the two cyclotomic factors would have trace annihilated by both \(g\) and this nonzero remainder of lower degree, contradicting irreducibility.
Hence \(J=1\).

Both endpoint values of \(g\) are \(-2\), so its five simple roots give ten distinct inverse images.
The conjugate trace above two excludes torsion for each.
A hypothetical radical has a unique nonzero rational vector by clearing denominators and using independence.
Equal vectors identify classes since a number with a torsion power is torsion.
The map from conjugates to classes is equivariant with equal fiber sizes, so the class orbit size divides the degree five or ten of the root.
The action on vectors factors through a subgroup of the signed permutation group, so this size also divides \(2^3\cdot3!=48\).
Complex conjugation and transitivity on pairs supply all three double flips.
Their group has trivial stabilizer on a vector with at least two nonzero coordinates, and a single nonzero coordinate can occupy all three positions.
Each case contradicts the bound of two on the orbit size.
This excludes every one of the ten roots from \(\mathcal D\).
The number of different classes among all ten remains unspecified.

### What the reductions permit

I verified \(\bar P=\bar\Phi_3^3\) and \(\bar V=(1+Z)^7\bar\Phi_3^3\).
In the two cubic truncations, \(u^3=u^2(x+y)=x^2y+xy^2\ne0\) while \(u^4=u^3(x+y)=0\).
The inverse and equal pairs thus each require three copies, with \(b_1=(18-6)/2=6\) and \(b_\omega=(9-3)/2=3\).
The factors \(\Phi_2\Phi_4\) already give the three required copies at one.
Modulo \(\Phi_3\) I obtained \(2+2Z\) for \(V\) and \(2\) for \(P\).
Both valuations are one at either lift, giving three nontorsion classes for \(V\) and a three-element orbit for \(P\) above each primitive third root.
Hence \(3\mid |I_P|\).
At one I obtained \(V(1)=-8\), allowing the binary sum \(7=1+2+4\) with \(k=3\).
In the inertia-fixed field the index-one calculation makes local divisibility by two and nonvanishing modulo four equivalent to valuation one.

I multiplied the five cyclotomic factors and obtained the difference \(2Z^4(1+Z)^3(1+Z^2)\).
This preserves degree thirteen, coefficients \(1,2,2,1\) and the entire reduction with \(W,J\) unchanged.
I checked \(w(-1)=-2\) and the remainders \(2+2t,10+6t\) at \(t^2=2,3\) respectively, with norms \(-4,-8\).
Together with the two earlier trace values this excludes every common root with \(W\).
The replacement vanishes at both primitive third roots of unity and the difference is nonzero at every \(a^{-2}\), so all characteristic-zero diagonal equalities fail.

For the auxiliary cyclotomic input the separated pairs of nonzero coefficients have equal signs within each pair.
Thus \(S=(1+Z^q)T\) and \(T=1/(1-Z^{\ell q})\).
The recurrence still clears both series by the determinant since \(2q<(\ell-1)q\).
Common division gives \(V=1+Z^q,\ W=1\), making (2) require order six for an element of order \(2\ell\).
There are \(\ell-1\) nonidentity choices of \(\theta\) and at most two exclusions because \(q\) is coprime to \(\ell\).
For any remaining choice both shifted powers are negatives of nontrivial \(\ell\)-th roots, hence have order \(2\ell\).
This gives distinct roots with product \(a^2\).
This example with measure zero checks the role of product uniqueness.

### Sources and limits

I found the cited source evidence sufficient at the recorded scope.
I used Den09 v1 only for total measure, Bel17 for primitive roots and divisor factorization, and Con26d Theorem 2.1 for monic rational factors.
Mil22 supplies finite splitting fields, rational orbits and finite field facts at the indicated book pages.
I distinguished the chapter revision `ed88ff78` recorded in C179 from the stable-tag HTML inspections in The26b-U001.
The order calculation uses only the opening of the proof of Tag 09EE, with surjectivity from Tag 09ED and multiplicativity from Tag 0BRL.
I checked the local applications against those records and C933 v48.
I did not re-audit the original source proofs or the entire transitive project proofs.

The mathematical bodies ending with one newline before the assessment histories of v2 and v3 match the SHA-256 digests in R2900 and the R2898 addendum respectively.
The mixed evaluation after division supplies the interpolation required in v3, and the degree bound here is stronger than its \(d^2\) requirement.
The large-order and field restrictions there retain their own hypotheses.
The sextic has fixed positive measure.
The proof leaves open the existence of an excluding residue on shrinking records and the simultaneous upper bound for \(V,W,(V^2-s^2 Z^q W^2)/F_2\) at the same embeddings.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Question](../../claims/Yin_C_G0994_v4.md#origin) | I checked how the question about small residue orders follows from the earlier matrix and support tests. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0994_v4.md#statement) | I checked the hypotheses, normalization, quantifiers, (1) through (6) and the sextic conclusion. |
| [Finding](#finding) | [Integral quotients](../../claims/Yin_C_G0994_v4.md#poles) | I checked the common factor, inverse roots, evaluations and interpolation before reduction. |
| [Finding](#finding) | [Local rings](../../claims/Yin_C_G0994_v4.md#local) | I checked the equivalence in (3), the exact binary maximum in (4) and the case of equal powers. |
| [Finding](#finding) | [Available multiplicities](../../claims/Yin_C_G0994_v4.md#budget) | I checked coefficientwise Frobenius, the ordered counts, the extra numerator and the degree bound in (5). |
| [Finding](#finding) | [Orbit valuations](../../claims/Yin_C_G0994_v4.md#inertia) | I checked the lift, coefficient hypothesis, two ramification indices, integral orbit values and repeated roots in (7). |
| [Finding](#finding) | [Torsion classes](../../claims/Yin_C_G0994_v4.md#classes) | I checked the affine action, the permutation kernel, both sum restrictions and the single-orbit conclusion. |
| [Finding](#finding) | [Sextic hypotheses](../../claims/Yin_C_G0994_v4.md#sextic) | I checked the trace cubic, degree six, signature and independence modulo torsion. |
| [Finding](#finding) | [Exact products](../../claims/Yin_C_G0994_v4.md#arithmetic) | I verified the quartics, determinant, all coefficient lists, recurrence and trace identities in (8). |
| [Finding](#finding) | [Quintic certificate](../../claims/Yin_C_G0994_v4.md#quintic) | I checked the modular powers and remainders, rational irreducibility and coprimality. |
| [Finding](#finding) | [Radical exclusion](../../claims/Yin_C_G0994_v4.md#radicals) | I checked all ten roots by trace conjugation, the two orbit divisors and the double flips. |
| [Finding](#finding) | [Cyclotomic replacement](../../claims/Yin_C_G0994_v4.md#substitute) | I checked the nilpotent powers, both valuations, the inertia obstruction, (9), coprimality and the diagonal failure. |
| [Finding](#finding) | [Product collisions](../../claims/Yin_C_G0994_v4.md#collapse) | I checked the series, common division, order contradiction and alternative pair for every allowed prime and power. |
| [Finding](#finding) | [Remaining questions](../../claims/Yin_C_G0994_v4.md#limits) | I checked the local test modulo four and the two outstanding implications on shrinking records. |
| [Finding](#finding) | [Individual continuation](../../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) | I checked the individual scope as context for the construction. |
| [Finding](#finding) | [Common question](../../tasks/Yin_T_G0002_v1.md#contract) | I checked the unrestricted polynomial class and total measure convention as context. |
| [Finding](#finding) | [C994 v2 inputs](../../claims/Yin_C_G0994_v2.md#statement) | I matched the hypotheses, series, constant terms and normalized entries. |
| [Finding](#finding) | [C994 v2 records](../../claims/Yin_C_G0994_v2.md#records) | I checked the uniform phase exclusion and product uniqueness on the record tail. |
| [Finding](#finding) | [C994 v2 matrix](../../claims/Yin_C_G0994_v2.md#matrix) | I checked the recurrence, partial fractions and determinant denominator, including its use with collisions. |
| [Finding](#finding) | [C994 v2 poles](../../claims/Yin_C_G0994_v2.md#poles) | I checked the ordered coefficients at mixed, diagonal and inverse products. |
| [Finding](#finding) | [C994 v2 phases](../../claims/Yin_C_G0994_v2.md#phases) | I checked the surviving signs and phase orders for the inertia hypothesis. |
| [Finding](#finding) | [C994 v2 cost](../../claims/Yin_C_G0994_v2.md#limits) | I checked the simultaneous embedding maximum and the residual quotient. |
| [Finding](#finding) | [C994 v3 classes](../../claims/Yin_C_G0994_v3.md#statement) | I checked the definition of the radical set and the interpolation and degree hypotheses. |
| [Finding](#finding) | [C994 v3 range](../../claims/Yin_C_G0994_v3.md#limits) | I checked the conditional role of the large-order test. |
| [Finding](#finding) | [C933 v35](../../claims/Yin_C_G0933_v35.md#records) | I checked strict decreases, reciprocity and the degree descent for powers used in v2. |
| [Finding](#finding) | [C345 v958 estimate](../../claims/Yin_C_G0345_v958.md#statement) | I used (2) for the first occupied depth of an irreducible unit. |
| [Finding](#finding) | [C345 v958 depth](../../claims/Yin_C_G0345_v958.md#first) | I checked the direction of coefficient indexing and the implication for the ratio of depth to degree. |
| [Finding](#finding) | [C995 v1 actions](../../claims/Yin_C_G0995_v1.md#actions) | I checked the growing block action over the cyclotomic base. |
| [Finding](#finding) | [C995 v1 relations](../../claims/Yin_C_G0995_v1.md#classes) | I checked both alternatives for relations supported on at most four labels. |
| [Finding](#finding) | [C179 v1](../../claims/Yin_C_G0179_v1.md#local-degree-source-interface) | I checked the chapter evidence on pages 333–336 for multiplicativity and the decomposition group order. |
| [Finding](#finding) | [C933 v48](../../claims/Yin_C_G0933_v48.md#ramification) | I checked the inertia kernel order for separable residue extensions. |
| [Finding](#finding) | [Den09](../literature/Den09/Yin_U001.md#mahler-measure) | I matched the univariate formula in section 1 of arXiv v1 on pages 1–2. |
| [Finding](#finding) | [Mil22 splitting fields](../literature/Mil22/readme.md#finite-splitting-field) | I checked the finite Galois and conjugate orbit statements on pages 31, 37, 42 and 44–46 of the Kea Books edition. |
| [Finding](#finding) | [Mil22 finite fields](../literature/Mil22/readme.md#finite-fields) | I checked the finite field and Frobenius facts on book pages 65–66 for the residue extension. |
| [Finding](#finding) | [The26b](../literature/The26b/Yin_U001.md#the26b-u001) | I checked Tags 09EC, 09ED and 09E8 for inertia, surjectivity and normalized prime valuations. |
| [Finding](#finding) | [Bel17](../literature/Bel17/Yin_U001.md#bel17-u001) | I checked the root description and divisor factorization on pages 3 and 6–7 of the 2017 notes. |
| [Finding](#finding) | [Con26d](../literature/Con26d/Yin_U001.md#con26d-u001) | I checked the monic integral factor conclusion of Theorem 2.1 on pages 2–3. |
| [Finding](#finding) | [C994 v2 decision](../../claims/Yin_C_G0994_v2.md#decision-tensor-square) | I verified the selection of the matrix argument and R2900. |
| [Finding](#finding) | [R2900](Yin_R_G2900_v1.md#finding) | I matched the reviewed body and the record, pole, phase and cost interfaces. |
| [Finding](#finding) | [C994 v3 decision](../../claims/Yin_C_G0994_v3.md#decision-dyadic-support) | I verified the selection of the support tests after the extension argument was revised. |
| [Finding](#finding) | [R2898](Yin_R_G2898_v1.md#finding) | I checked the interpolation hypothesis, support conclusions and their restrictions. |
| [Finding](#finding) | [R2898 addendum](Yin_R_G2898_v1.md#addendum-on-extending-embeddings) | I matched the revised digest and checked the scope of the extension correction. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#records-and-the-variable-rank) | I checked the earlier coverage of norm descent under strict decrease. |
| [Finding](#finding) | [R2165](Yin_R_G2165_v1.md#moving-powers-and-the-first-occupied-depth) | I checked the scope of the earlier first coefficient estimate. |
| [Finding](#finding) | [R2840](Yin_R_G2840_v1.md#finding) | I checked the earlier coverage of the supported permutations and class relations. |
| [Finding](#finding) | [R1988](Yin_R_G1988_v1.md#ramification-collisions-and-descent) | I checked the earlier inertia order calculation at the indicated scope. |
