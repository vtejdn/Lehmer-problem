---
author: Yin
---

# Differential residues and short cyclotomic corrections in C1028 v3

## Finding

At 2027-01-01T11:54 UTC I found the full [statement of C1028 v3](../../claims/Yin_C_G1028_v3.md#statement) supported by the argument, including the simultaneous bounds in (2)–(4) and both conditional conclusions (6)–(7).
I checked the entire working file at SHA-256 `DAC2EA003EEA3977966130B29EAF0C50249BED80327F640F27ABF840114F23F6`.
I worked for Sheng Yin as a separate Codex reviewer with no role in developing the proof.
I received the fixed input, scope and requested checks without the development discussion, drafts or author defenses.
I excluded assessment histories from the initial reading and formed my findings from the candidate and the mathematical passages of its cited Claims before consulting input decisions, review findings and source evidence.
This finding concerns the intermediate Claim alone.

### The two normalizations

The circle integral includes the logarithm of the absolute leading coefficient, with no division by degree.
Removing a power of \(X\) preserves the boundary modulus, and Jensen's interior correction leaves the roots on the circle with zero radial contribution and integrable logarithmic singularities.
Since \(\bar C\) and \(\bar P\) are nonzero, clearing (1) gives integral Laurent coefficients of \(Y\).
Irreducibility and \(\mu>0\) exclude torsion roots, and the end coefficients make every root a unit.
Thus \(pY(\alpha)=\alpha P'(\alpha)C(\alpha)\ne0\) at every root of \(P\).
The residue of \(f\,dX\) there is \(\alpha/p\), so that of \(f\,dX/X\) is \(1/p\).

Only cyclotomic factors and Laurent units can cancel from the primitive denominator.
Shifting the coprime Laurent pair to joint minimum exponent zero removes any common power of \(X\) and gives coprime ordinary integral rows.
Their denominator has measure \(\mu\), and subtracting its logarithm pointwise from the logarithm of the joint maximum gives \(\log^+|f|\) almost everywhere.
This proves the height identity including any content of the numerator.

For the reflected kernel of C992 v1 the interior and exterior summands of \(XP'/P\) both give the negative imaginary part of \(1/(1-\overline{b_\beta}X)\) on the regular circle.
Reciprocity therefore gives \(W/P=-ig\Im K\) there.
Only this calculation and the positive real part of \(K\) enter here, so the modulus restriction on the pencil in that Claim is immaterial.
With \(q=g/p<1/2\), the squared maximum for \(R/(pP)\) is bounded by \(1+q^2(\Im K)^2\le |1+qK|^2\).
Jensen applied to the reduced numerator and denominator of \(1+qK\), both zero-free in the disk, gives the mean \(\log(1+q)\).
Applying the triangle inequality in each direction costs at most \(\log 2+\log(3/2)=\log 3\) for the absolute difference of integrals.

### The leading derivatives before and after translation

The poles ensure a nonconstant quotient for C147 v310 (8) at the identity matrix.
The same multiplier satisfies C147 v293 (5) for both entries, each of measure at most \(H\).
Coprimality makes the multiplier integral, and removing its content only decreases coefficient sizes and makes \(V\) primitive.
The support count and the maximum coefficient bound \(O((1+2H)e^{3H})\) permit \(J\ge1+H\) with \(\log(\ell(U)+\ell(V))\le J\ll k^2\).
In particular \(s\le e^J\) and \(n,\log(2R_0)\ll k\).

The orders of \(V,U\) are \(l,l-1\) at each \(\alpha\) by the simple poles and separability.
In \(X=\alpha e^t\) the differential \(dX/X\) is \(dt\), and the ratio of the first nonzero Taylor coefficients is \(l\,\partial^{l-1}U(\alpha)/\partial^l V(\alpha)=1/p\).
This gives exactly the factor \(pl\) in (9), including \(l=1\).
Divisibility and nonnegativity of the remaining integral measure give \(l\mu\le m(V)\le J\).
Voutier's bound for the individual degree \(d\) yields \(l\ll J\log^3(3d)\).

For either row the cutoff in C147 v311 (3) at \(D=d\) is at most \(T_1\) after the absolute constant is chosen.
Every individual block from that lemma lies inside one block of the union.
For a row of order \(h\) each finer piece has order at least \(h\), so every merged piece does too.
If all merged pieces had order greater than \(h\), their sum would have greater order as well.
Hence the minimum over the merged pieces is exactly \(h\), including zero entries with order infinity.
This reasoning applies to any arrangement satisfying the same length and cutoff bounds.

In each leading derivative, every term that differentiates the translating monomial vanishes because the remaining derivative of the block has order below its required vanishing multiplicity.
The remaining relation uses the polynomials \(W_i=\partial^l V_i-pl\,\partial^{l-1}U_i\), with local exponents between zero and \(T_1e^J\).
For a nonzero list the logarithmic length is at most \(J+\log(2pl)+l\log(1+T_1e^J)\).
It is \(O((1+\log C_1)J^2(1+\log p)\log^4(3dJ))\), and \(T_1\mu/d\) has a lower bound with \(C_1\) in place of \(1+\log C_1\) up to an absolute factor.
Thus one absolute choice works for every \(p\).
At a cut of gap \(G>T_1\), the last exponent on the left controls the exterior conjugates and the first on the right controls the interior conjugates by the total identity.
The logarithm of the absolute norm of a nonzero prefix would be at most \(d\log\sum_i\ell(W_i)-G\mu<0\), impossible for an algebraic integer even with negative shifts since \(\alpha\) is a unit.
Differencing the zero prefixes proves (11), also when some pieces vanish identically.

One lift per occupied position suffices for both entries.
The comparison radius in C147 v311 controls zero relations independently of the cutoff for the signed values.
Choosing the least nonnegative residues of the free coordinates of \(w\) modulo the absolute pivot determinant gives integral pivot coordinates bounded by \(T_1(2nR_1)^{O(n)}\).
The homogeneous directions have bounds independent of \(T_1\).
For \(K\) excluded hyperplanes and \(f_0>0\) free directions, at most \(K(K+1)^{f_0-1}\) choices fail on the grid with \(K+1\) values per direction.
Here \(K\le(2T_1+1)(1+2\lceil R_1\rceil)^n\), and in full rank the unique solution already works.
This proves the linear dependence in (12).

All pair differences of the lifts have norm at most \(2\sqrt n R_0\).
Thus the short edges retain their signed differences and no new edge joins two components.
The two coefficient lists remain aligned and each component translates as a whole, even if components exchange order.
Applying the merged minimum argument again to the new rows gives the same minima \(l,l-1\), since each translated piece has unchanged order.
This second application excludes cancellation in the leading coefficients of both sums.
Now (11) survives every common translation within a block and summation restores (9), so the residue of \(f_*\,dX/X\) is still \(1/p\).

### Size before division and the exact denominator

The bound \(2nR_0\|w_*\|_\infty\) applies to the whole union of the two new supports before common division.
For the precision of v3 the logarithm of this bound with two added is at most
\[
 \log(d(1+\log p))+O\big(k^2+k\log L+k\log(1/\epsilon)+k\log(1/c_0)\big).
\]
Indeed \(\log J=O(1+\log k)\) and \(\log(1/\eta)=\log(1/c_0)+\log(1/\epsilon)+\log(1+\mu)+4\log B\).
Bounding \(B\) by a constant times \(L(1+k^2)(1+\log(1/\epsilon))\) absorbs \(k\log B\) in the displayed error.
This gives \(S_*\le N\) after fixing \(c_0\), with just one factor \(1+\log p\) outside the powers of \(L\).
The lowest and highest exponents of products add, so a common factor adds exactly its span to the joint span of the reduced rows.

In C147 v311 the denominator coordinate is an allowed integral form and the old reduced height \(H\le J\) qualifies the identity matrix for (2).
The comparison on zero relations alone applies to the same vector (12).
Weighting each class by the denominator order after subtracting the common minimum gives total nontorsion measure at most \(e^\eta\mu\) with multiplicities.
The retained \(P\) already costs \(\mu\), leaving at most \(2c_0/B^4\).
Every additional nonzero nontorsion factor has degree at most \(S_*\).
Since \(k\log L\ll k^2+L\), the logarithmic size bound is \(O((1+\log(1/c_0))B)\).
The individual degree bound in degree at least two and the elementary \(\log 2\) bound in degree one exclude every extra factor for a single small \(c_0\), since \(c_0(1+\log(1/c_0))^3\to0\).

Distinct positions preserved the primitivity of \(V_*\).
By Gauss's lemma the common divisor and remaining denominator are primitive, and the respective orders of the common divisor and remaining numerator at \(\alpha\) are \(l-1\) and zero.
Removing the denominator monomial and fixing its sign gives precisely \(PC_*\), where factorization over \(\mathbb Q\) makes \(C_*\) a product of monic cyclotomic polynomials, possibly empty and allowing repetitions.
There is no residual scalar denominator.
The simple pole then gives \(pY_*(\alpha)=\alpha P'(\alpha)C_*(\alpha)\).
Clearing a Laurent shift and dividing by the monic \(P\) proves integrality of \(E_*=(pY_*+C_*R)/P\), hence (1).
The reduced height is now \(\mu+I(f_*)\), so the height comparison gives the error \(\eta\le\epsilon\) and the circle comparisons give the other bounds in (2).
The unchanged lists and (13) give (3), including finiteness up to common shift at fixed \(P,p\), height bound and precision.

### Periods and differential residues

The traces are integral in both directions because the roots are conjugate units.
After reduction the first \(r\) differences form an invertible Vandermonde system on distinct nonzero roots with weights \(1\le m_z\le d<p\).
This gives the least common multiple in (4) and \(p\nmid T_0\).
The simple pole of \(d-X\bar P'/\bar P\) at each such \(z\) forces \(\bar C_*(z)=0\).
Separability at prime-to-\(p\) orders and \(\bar\Phi_{ap^h}=\bar\Phi_a^{\varphi(p^h)}\) for \(h\ge1\) charge distinct factors for distinct \(a\).
Their degrees give \(\sum_a\varphi(a)\le\deg C_*\le S_*-d\).

At precision \(1/2\) each required cyclotomic factor divides the unreduced \(V_*\) by integral proportionality.
At a corresponding primitive root the minimal vanishing part containing the fixed exponent \(e_0\) has at least two terms.
In the rational relation proof the relative cyclotomic degrees exclude a squared prime in the ratio group order and force every class for each remaining prime, bounding it by the number of terms.
This includes coincident monomial values and gives \(a\mid Q_s|e_i-e_0|\) for some other exponent of that same row.
All these nonzero differences are at most \(S_*\).
Taking the product of the differences and a single \(Q_s\) bounds the least common multiple, with logarithm at most \(s\log(2s)+(s-1)\log N\).
Fixing the constant of (3) first gives the middle bound of (4) by \(\log(2s)\ll k^2\) and \(\log N\ll L+k^2+k\log L\), followed by an absolute enlargement.

The unramified ring contains the prime-to-\(p\) roots of unity and reduction is bijective at each such order by separability.
Each exceptional order costs at least \((p-1)\varphi(a)\) degrees, proving (14).
Off this set, after removing \((X-\xi)^j\) from \(C_*\), the remaining value is a unit.
For \(j\ge1\) the residue of \(E_*\,dX/(XC_*)\) is the coefficient of \((X-\xi)^{j-1}\) in the integral expansion of \(E_*/(XC_1)\) with \(C_1=C_* /(X-\xi)^j\).
For \(j=0\) the residue is zero.
The term \(R\,dX/(XP)\) is regular in characteristic zero at \(\xi\).
Reducing the first differential by (1) gives \((d/X-\bar P'/\bar P)dX\), hence residue \(-m_z\) even at repeated roots.
This order of operations avoids inverting a possibly nonunit \(P(\xi)\) modulo \(p\).

In the quartic example \(y=X+X^{-1}\) gives \(y^2-y-3=0\), with one conjugate above two and the other strictly between minus two and two.
The latter makes \(y^2-4\) a nonsquare in the real quadratic field, giving degree four, and the former gives positive measure.
I recomputed the square modulo thirteen, \(z^7=1\ne z\) from \(z^2=7z-1\), and \(PE_0-GR=-13X^5(1+X)\).
Clearing the common denominator preserves the congruence since both added numerators have the factor thirteen.
At one the three residues are \(-26/7,-13/7,-1\), the middle term using the linear coefficient of \(1/y\) at \(y=1\) after \(y=X^7\).
Their sum \(-46/7\) reduces to \(-1\) although \(m_1=0\).
The simple poles at primitive thirteenth roots persist because the other terms are regular there.
This verifies the need for the exception for general pairs.

### Translated grids and common zeros

By (2) and (5), \(k=(\log d)^{o(1)}\).
For each input hold this value of \(k\) fixed when majorizing \(N/(p-1)\) as a function of \(u=\log p\).
The logarithmic derivative \(-1+(1+ck/L)/(1+u)\) is negative uniformly for \(u\ge\log d\) eventually.
At the left endpoint the factor \(d e^{-u}\) cancels, leaving logarithmic cost \(O(k^2+(1+k)\log\log(3d))\).
Thus (16) holds even for unrestricted primes.

For \(b\ge d/B_d\), the bound \(T/b\le B_d^2\) gives \(\log Q^n=O(k^3+k\log\log(3d)+k\log B_d)=o(\log d)\) for every fixed \(\delta>0\) in range.
The two points in the same cube have indices differing by a positive integer \(q\le Q^n\).
Division by \(\gcd(q,T)\) leaves \(M\ge d^{1-o(1)}\), a permutation exponent \(a\) modulo \(M\) and errors below \(M/Q\).
Removing the common shift preserves the quotient as a rational function.
On \(\xi=\gamma Z^a\) the reduced exponents have representatives of absolute value at most \(W=nR_0M/Q\).
The coordinate \(X=\xi(1+t)\) gives \(dX/X=dt/(1+t)\).
Each Taylor coefficient uses \(\gamma^e Z^{ae}\) with integral binomial multipliers, including for negative exponents and the numerator power \(e-1\) of \(1+t\).

The minimum order \(j\) on this coset is below \(s\) by the characteristic-zero Vandermonde matrix of the distinct denominator exponents.
Every earlier coefficient vanishes at every lift in the coset.
Where \(v_j\ne0\) and \(j\ge1\), factor \(t^j\) out of the denominator and extract degree \(j-1\) from the remaining quotient.
The term with \(h\) positive-degree denominator coefficients has sign \((-1)^h\) and denominator \(v_j^{h+1}\), giving exactly \(F_j/v_j^j\) after summation.
For \(j=0\) the residue vanishes there.
I read \(D\) in this expansion as the characteristic-zero residue multiplied by \(p\), using its integrality and congruence in (15) only outside \(\mathcal B\).
The extra \(v_j\) in both rows keeps the formula restricted to \(v_j\ne0\) even when \(j=0\).
Each product has at most \(j+1\le s\) factors from the Taylor lists, giving span at most \(D_1=2sW\le bM/(32T\log d)\).

The denominator is nonzero somewhere and scaling by a coefficient of minimum valuation gives a nonzero reduction with at most \(D_1\) zeros.
There are at least \(M-D_1-e_\gamma>D_1\) distinct good points eventually, since \(e_\gamma\le|\mathcal B|=o(M)\).
At these points the scaled numerator is integral by (15).
A coefficient of negative valuation would yield a nonzero reduction after further scaling of that numerator, vanishing on more points than its span permits.
This proves coefficient integrality and (17) with normalization allowed to vary across cosets.
A zero reduced numerator permits at most \(D_1+e_\gamma\) occupied points because the positive multiplicities stay nonzero.
A nonzero one forces at least \(M-2D_1-e_\gamma\) occupied points.
The cosets are disjoint, so the former account for at most \(b/(32\log d)+|\mathcal B|=o(b)\).
The latter have density \(1-o(1)\) uniformly.

### Records, collisions and consequences

At bounded degree the coefficient bounds at measure at most \(\log 2\) give finiteness.
On a shrinking strict record the end coefficients are eventually units, since a zero root is removable and the absolute constant coefficient is at most \(e^\mu<2\).
A proper factorization would give a lower-degree positive competitor.
Smyth's strict threshold gives reciprocity, and the lack of fixed points of inversion gives even degree.
If a power \(\alpha^M\) dropped the degree, the norm to the power field would be a unit of lower degree.
Above each embedding of that field all extensions give equal moduli, so the measure of the norm \(\gamma\) times \([\mathbb Q(\alpha^M):\mathbb Q(\gamma)]\) equals \(\mu\).
This contradicts strict decrease even at equality and covers the varying exponent \(M\).

The nullity \(d-r\) of multiplication by \(\bar P'\) gives \(p^{d-r}\mid\operatorname{disc}P\) and \(\Delta\le x\).
The powered conjugates are distinct, with total logarithmic measure \(M\mu\).
The absolute value of the Vandermonde quotient is the index of the powered order in the original order, and its square multiplies the original absolute discriminant.
In the complete ring, coprime lifting separates the factors for distinct \(z\), retaining every multiplicity.
Across two distinct factors the product of differences is a unit.
The product of powered differences is separately symmetric, hence integral in the base ring, and reduces up to sign to \((z^M-(z')^M)^{m_zm_{z'}}\).
A collision therefore contributes a full factor of \(p\) per unordered pair of residues even with ramification in the splitting field.
The remaining ratios are integral geometric sums and thus contribute nonnegative valuation.
Squaring accounts for ordered pairs and the powered discriminant bound gives (18).

The dense cosets contribute at least \((1-o(1))bM\) ordered distinct collisions since they contain \(b-o(b)\) points and \(M\to\infty\).
Dividing (18) by \(dM\) gives the coefficient two in (6), because \(\Delta/M\le\log d/M=o(\mu)\) by the individual degree bound.
All errors are uniform in the allowed translates and sizes along the sequence, and the smaller \(b\) are covered by the first term of (6).

C933 v233 (1) gives a positive deficit tending to infinity on this tail, so \(x\to\infty\) and \(\log|\operatorname{disc}P|\le d\log d\) eventually.
For \(p\le d^2\) the bound \(x\ge1\) gives \(r\ge d/(2\log d)\), and for \(p>d^2\) the discriminant divisibility gives \(r>d/2\).
Hence both terms of (6) are \(o(r)\).
This proves the bounded-union assertion and \(T_0>dB_d\), since the least grid contains every root.
Writing \(n=p^h a\) with \(p\nmid a\) gives \(1-X^n=(1-X^a)^{p^h}\) after reduction, so repetitions and arbitrary numerators leave the stated obstruction intact.

For \(p\le d^D\), (3) at fixed precision gives \(\log(N/d)\ll_D k^2+(1+k)\log\log(3d)\).
Ordering the prime divisors gives \(a/\varphi(a)\le1+\log a/\log 2\), including \(a=1\).
First \(a\ll N^2\) and then \(a\ll N\log(2N)\) give the asserted upper bound for every fixed \(\rho>0\).
At \(\rho=\delta=1/2\) each exact order class lies in an allowed grid and \(d/B_d=o(d\mu/\log p)\).
Summing the uniform estimate over the disjoint exact classes and inverting gives the factor \(1/2-o(1)\) in (7).

The rational pair \(Y,PC\) has zero finite-place contributions because \(PC\) is primitive.
All roots of the rational orbit survive, so C904 v309 (10) gives \(\log(1/\mu)\le36H-3\log(1+H)+O(1)\).
Together with (2) this excludes \(I(A)=o(\log(1/\mu))\).
The bound \(\log(1/\mu)=O(\log\log d)\) allows the two scales to differ.
Adding a multiple of \(pC\) to \(E\) preserves (1) and allows arbitrarily large integral cost even at fixed denominator.
These are necessary restrictions under the stated hypotheses.
Existence of low-cost corrections in the remaining range stays open.

### Evidence and limits

I found the source evidence adequate at the scopes below.
I used the retained inspections for normalization, Jensen's formula, content, cyclotomic factorization and degree, the strict reciprocity threshold, the discriminant estimate and symmetric polynomials.
I accepted Voutier's Corollary 2 and the complete unramified ring at statement scope and checked the two Hensel statements in the retained HTML.
The unit gap and rational relation arguments are given locally, with the attribution to Mann checked through Evertse.
I did not inspect Mann's original proof, re-audit the other external proofs or reconstruct every upstream proof chain.

I checked the selected proved decisions and the relevant portions of the bound findings for the twelve input versions.
With assessment histories removed and one final LF, the nine bodies with recorded digests matched [R2554](Yin_R_G2554_v1.md#finding), [R2523](Yin_R_G2523_v1.md#finding), [R2555](Yin_R_G2555_v1.md#finding), [R2556](Yin_R_G2556_v1.md#finding), [R2829](Yin_R_G2829_v1.md#finding), [R2957](Yin_R_G2957_v1.md#finding), [R1890](Yin_R_G1890_v1.md#finding), [R2817](Yin_R_G2817_v1.md#finding) and [R2861](Yin_R_G2861_v1.md#finding).
For the unit cut, rational relation and simultaneous approximation I checked the mathematical arguments against the versioned bindings in [R562 v250](Yin_R_G0562_v250.md#finding), [R562 v204](Yin_R_G0562_v204.md#cyclotomic-resultants) and [R562 v1309](Yin_R_G0562_v1309.md#finding).
I found no unresolved dependency for these uses.
The review leaves Claim adoption and any Task decision to the responsible researcher.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Context](../../claims/Yin_C_G1028_v3.md#origin) | I checked the mathematical comparisons with the earlier model and grid test. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G1028_v3.md#statement) | I checked all finite quantifiers, (1)–(7), uniformity and the shrinking record hypotheses. |
| [Finding](#finding) | [Poles](../../claims/Yin_C_G1028_v3.md#poles) | I checked the congruence, simple residues, primitive pair, circle mean and signed costs. |
| [Finding](#finding) | [Rows](../../claims/Yin_C_G1028_v3.md#rows) | I checked the shared multiplier, (8), the derivative factor in (9) and the order bound. |
| [Finding](#finding) | [Blocks](../../claims/Yin_C_G1028_v3.md#blocks) | I checked merged minima, the uniform strict inequality in (10), prefix norms and (11). |
| [Finding](#finding) | [Substitution](../../claims/Yin_C_G1028_v3.md#move) | I checked (12), component translations, both exact orders after moving and the unreduced span (13). |
| [Finding](#finding) | [Precision](../../claims/Yin_C_G1028_v3.md#precision) | I checked the choice of constants, additional factor exclusion, content, exact denominator and recovery of (1)–(3). |
| [Finding](#finding) | [Period](../../claims/Yin_C_G1028_v3.md#period) | I checked all of (4), including the use of one sparse row before division. |
| [Finding](#finding) | [Local residues](../../claims/Yin_C_G1028_v3.md#residue) | I checked (14)–(15) with repeated factors, Laurent powers and the exceptional classes. |
| [Finding](#finding) | [Quartic](../../claims/Yin_C_G1028_v3.md#example) | I checked irreducibility, the congruence, all three residues and persistence of the exceptional order. |
| [Finding](#finding) | [Cosets](../../claims/Yin_C_G1028_v3.md#cosets) | I checked (16), both prime ranges, simultaneous approximation, the Taylor supports and the minimum order. |
| [Finding](#finding) | [Values](../../claims/Yin_C_G1028_v3.md#values) | I checked the inverse series, the regular case, coefficient integrality, (17) and both density estimates. |
| [Finding](#finding) | [Collisions](../../claims/Yin_C_G1028_v3.md#collisions) | I checked (18), ordered pairs, both errors in (6), the least period and the binomial consequence. |
| [Finding](#finding) | [Orders](../../claims/Yin_C_G1028_v3.md#orders) | I checked both parts of (7) with the polynomial upper bound on the prime. |
| [Finding](#finding) | [Limits](../../claims/Yin_C_G1028_v3.md#limits) | I checked the rational height, the entire pole orbit and the distinction between the two cost scales. |
| [Finding](#finding) | [C147 v312 model](../../claims/Yin_C_G0147_v312.md#statement) | I checked the earlier model as context for the additional residue constraint. |
| [Finding](#finding) | [C147 v312 precision](../../claims/Yin_C_G0147_v312.md#precision) | I checked the mass comparison against one possible extra factor at the new degree bound. |
| [Finding](#finding) | [C147 v311 model](../../claims/Yin_C_G0147_v311.md#statement) | I checked the independent rows, length parameter, order weights and reduced height threshold. |
| [Finding](#finding) | [C147 v311 gaps](../../claims/Yin_C_G0147_v311.md#gaps) | I checked the minimum formula at degree \(d\) on both sides of the substitution. |
| [Finding](#finding) | [C147 v311 comparison](../../claims/Yin_C_G0147_v311.md#comparison) | I checked the common radius, primitive order classes and gcd correction for the identity height. |
| [Finding](#finding) | [C147 v311 vector](../../claims/Yin_C_G0147_v311.md#vector) | I checked signed differences and the integer solution for the enlarged cutoff at every rank. |
| [Finding](#finding) | [C147 v310](../../claims/Yin_C_G0147_v310.md#rounding) | I checked (8) with the identity matrix and simultaneous recovery of both rows. |
| [Finding](#finding) | [C147 v293](../../claims/Yin_C_G0147_v293.md#upper) | I checked integrality under coprimality and bound (5) with the same multiplier. |
| [Finding](#finding) | [C345 v250](../../claims/Yin_C_G0345_v250.md#cuts) | I checked the unit norm comparison including Laurent shifts. |
| [Finding](#finding) | [C345 v204](../../claims/Yin_C_G0345_v204.md#orders) | I checked the all-pairs order argument for a minimal rational relation. |
| [Finding](#finding) | [C992 v1](../../claims/Yin_C_G0992_v1.md#circle) | I checked the reflected kernel and Jensen calculation independent of the pencil modulus. |
| [Finding](#finding) | [C992 v27 setting](../../claims/Yin_C_G0992_v27.md#statement) | I checked the original periodic representative assumptions and its height convention. |
| [Finding](#finding) | [C992 v27 grid](../../claims/Yin_C_G0992_v27.md#grid) | I checked bilateral trace reduction and the least-period criterion. |
| [Finding](#finding) | [C992 v27 index](../../claims/Yin_C_G0992_v27.md#collisions) | I checked (8)–(10) for varying powers with full degree and repeated residual factors. |
| [Finding](#finding) | [C992 v27 period](../../claims/Yin_C_G0992_v27.md#period) | I checked the approximation on generators and the earlier least-grid comparison. |
| [Finding](#finding) | [C992 v27 example](../../claims/Yin_C_G0992_v27.md#example) | I checked the degree, reduction, trace lift and sign of the quartic identity. |
| [Finding](#finding) | [C904 v10](../../claims/Yin_C_G0904_v10.md#cosets) | I checked the cube difference, common divisor and permutation exponent. |
| [Finding](#finding) | [C933 v35](../../claims/Yin_C_G0933_v35.md#records) | I checked (9), all integer competitors, reciprocity and the degree of every power. |
| [Finding](#finding) | [C933 v233](../../claims/Yin_C_G0933_v233.md#statement) | I checked (1) on the tail of irreducible units with small positive measure. |
| [Finding](#finding) | [C904 v309 height](../../claims/Yin_C_G0904_v309.md#statement) | I checked the joint height over the rationals including finite places. |
| [Finding](#finding) | [C904 v309 poles](../../claims/Yin_C_G0904_v309.md#shortening) | I checked the full disjointness and cyclotomic cofactor required in (10). |
| [Finding](#finding) | [Den09 definition](../literature/Den09/Yin_U001.md#mahler-measure) | I checked natural logarithms and Haar probability in arXiv v1, §1. |
| [Finding](#finding) | [Den09 root sum](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the leading coefficient and the derivation from centered Jensen. |
| [Finding](#finding) | [Hay59](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the boundary convention and the mean in Part I, §1.2, (1.2). |
| [Finding](#finding) | [Hun74](../literature/Hun74/readme.md#primitive-products) | I checked Lemma III.6.11 on content after monomial shifts. |
| [Finding](#finding) | [Bel17](../literature/Bel17/Yin_U001.md#bel17-u001) | I checked the factorization and integrality from page 3 and Theorem 7. |
| [Finding](#finding) | [Mil22 degree](../literature/Mil22/Yin_U001.md#cyclotomic-degree) | I checked Theorem 5.10 for the rational factors and the relative degrees. |
| [Finding](#finding) | [Vou96](../literature/Vou96/Yin_U001.md#height) | I checked Corollary 2 with the individual degree and total measure, including nonmonic factors. |
| [Finding](#finding) | [Len99a](../literature/Len99a/readme.md#yins-inspected-author-copy) | I checked the author copy attribution to Proposition 2.3 on page 270. |
| [Finding](#finding) | [Eve99 in ND26 U005](../literature/ND26/Yin_U005.md#nd26-u005-mann) | I checked the published §2 attribution and the minimal relation calculation on pages 46–48. |
| [Finding](#finding) | [Bui15](../literature/Bui15/Yin_U001.md#bui15-u001) | I checked the complete ring and roots of unity of order prime to the residue characteristic on page 246. |
| [Finding](#finding) | [The26b Theorem 59.32.3](../../literature/pdf/The26b/03QD--20261117.html#03QG) | I checked henselianity for the complete local ring. |
| [Finding](#finding) | [The26b Theorem 59.32.4](../../literature/pdf/The26b/03QD--20261117.html#03QH) | I checked (1)–(2) for the coprime factors indexed by distinct residues. |
| [Finding](#finding) | [Smy71 via C933 v35](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | I checked the strict multiplicative threshold on page 169. |
| [Finding](#finding) | [Smy08 via C992 v27](../literature/Smy08/Yin_U003.md#smy08-discriminant-separation) | I checked (33) for the squared Vandermonde bound. |
| [Finding](#finding) | [Mil22 via C992 v27](../literature/Mil22/readme.md#symmetric) | I checked the coefficient rings in Theorem 5.36 for the two root lists. |
