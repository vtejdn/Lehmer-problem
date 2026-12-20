---
author: Yin
---

# Roots near odd roots of unity at two and the degree remaining on a dyadic tower

## Finding

At 2026-12-20T22:02 UTC I found Theorems 1 and 2 of [C147 v270](../../claims/Yin_C_G0147_v270.md#statement) and the upper bound for the separate strict-price infima supported.
The two lower bounds after further removal follow conditionally from [C147 v269, Theorems 1 and 2](../../claims/Yin_C_G0147_v269.md#statement), respectively.
I found no mathematical gap in v270 on those terms.

I reviewed for Sheng Yin in a fresh isolated Codex context outside the development and repair of the proof.
I checked the entire working file through line 386 before any assessment append, with SHA-256 `F9504F2451D662F2994D94C5B8E1327CC2FA1CE2F257B3F39D100CB299CF57B7`.
I received the fixed assignment and Task requirements without proposer discussion or defenses.
I formed my initial findings from the candidate and the necessary mathematical bodies before consulting dependency decisions, source inspections and prior findings.
I then compared the relevant supporting proofs, source limits and earlier review bindings with the uses below.
I identified the inputs to v269 and checked the inference from its statements without consulting any concurrent review or certifying its proof.
This is a key-step review with no Claim adoption or Task completion decision.

### The local estimate

With \(v_2(2)=1\), the two terms in \(2+w\) have different valuations except at depth one, where cancellation can only improve the lower bound in (2).
The geometric sum for an odd power reduces to one, and inversion divides the difference from the lift by a unit up to sign.
Infinite depth persists.
Starting above \(\delta\), doubling up to the first depth at least one and then using (2) gives depth strictly greater than one after powering by \(K\), including \(K=1\).
The product of rotations gives the indicated leading coefficient up to sign, integral coefficients by Galois invariance and the bound \(\ell(B)\le\ell(G)^K\).
Collisions add multiplicities and Frobenius preserves the size of the residue set.
Its lift permutes the roots of \(B\) and carries those in each disk over \(z\) to those in the corresponding disk over \(z^2\), so the count equality requires no stability assumption on \(\mathcal Z\).

Primitive cancellation leaves integral coprime rows even with residual contents.
The derivative of the squaring map at a nonzero root is nonzero in characteristic zero, so normalization by \(av\) gives the two parts of the stated signed difference.
Above depth one the opposite square root has depth exactly one, proving injectivity on the first disk.
For \(i\ge1\) either square root at depth at most \(2^{-i}\) would have square at depth at most \(2^{1-i}\), excluded by the strict parent inequality.
Both roots have the unique inverse Frobenius residue.
These counts give (3), and multiplying the second inequality by \((q/2)^i\) cancels the intermediate terms.
The weighted sum is nonnegative and at most \(q^L\sum_i2^{-i}V_{i,z}\), yielding (4) also for \(L=1\).

In the nonempty case (3) gives positive numerator degree.
After normalizing the negative-valuation roots, each row is a scalar times a product whose reduction is nonzero, so the scalar has nonnegative valuation.
The resultant includes each scalar to the opposite degree and all determinants of pairs of normalized linear factors.
Every determinant is integral locally, and a unit pair contributes \(v_2(x-y)\).
This accounts for nonmonic rows, roots of either valuation sign, zero roots and a constant second row.
If \(i_0\) is the first qualifying disk for a denominator root, half the geometric tail is at most \(2^{-i_0}\le\min(1,\tau(y))\).
Thus the repeated counts fit inside the valuation of the same pair, and different residues use disjoint pairs.

Put \(e_z=(b_{0,z}-(q/2)^Lb_{L,z})_+\).
Using \(b_{0,z}\ge e_z\), \(q-1=1/L\) and \(q^{1-L}\ge1/\mathrm e\) gives (5) with divisor \(2\mathrm e L\).
For (6) the integral before cancellation is at most \(uKaC\) since \(u\ge v\) and \(\ell(B)\ge1\).
The common factor subtracts its nonnegative total logarithmic measure, with equality of logarithms off finitely many zeros and integrable singularities there.
The coprime row degree sum is at most \((u+2v)aD\), so the normalized Sylvester bound costs \(q(q+2)KCD\le8KCD\).
The logarithm of the absolute value of the nonzero integer resultant is at least its valuation times \(\log 2\).
Consequently \(\sum_{z\in\mathcal Z'} e_z^2\le16\mathrm e LKCD/\log 2\).
Cauchy–Schwarz and \(\sum_z b_{L,z}\le D\) give exactly (1).
Empty counts, constants and \(C=0\) cause no exception, since length one forces a signed monomial.
For fixed \(\delta\) and bounded \(C\), division by \(D\) gives limit superior at most \(\mathrm e2^{-L}\) for each fixed \(L\) when \(|\mathcal Z|/D\to0\), hence zero.

### Conjugates, residues and inertia

The full power degrees give simple powered lists, \(m(P_i)=2^{i-j}m(F)>0\) and no torsion quotient of distinct conjugates.
The inputs may vary with \(j\).
For any witness (7), the two charges in v252 at \(p=2\) are at most \(D/d=1+X_0\) and \(C\), including when \(F\mid H\).
The truncated mean in v270 is therefore at most \(6C(1+c_2)/\log 2\) for \(j\ge1\).
Each residue contributes \(b_z\) conjugates because the monic integral unit polynomial splits before reduction.
Choosing \(B_0\) greater than twice this bound and taking the truncation at least \(B_0\) leaves at least half the conjugates.
At positive depth below \(1/b_z\) the term of index \(b_z\) in the translated polynomial would have valuation below one and strictly below all higher terms.
The lower indices have valuation at least one in the unramified coefficient ring, proving (11) even for ramified roots.

Both \(\beta\) and its inverse are integral by (9), so \(R\) is the monic minimal polynomial.
For a fixed representation with \(n=\operatorname{ord}\zeta\), the \(un\)-th powers of the \(d\) conjugates of \(x\) are distinct.
The \(bn\)-th power of any conjugate of \(\beta\) therefore identifies its associated conjugate of \(x\), and transitivity makes all fibers equally large.
Reciprocity permits inversion of \(x\) for a negative numerator.
Odd torsion reduces injectively and dyadic torsion reduces to one.
Applying inverse Frobenius \(l\) times gives \(\bar\beta^v=\xi(\operatorname{Frob}^{i-l}\bar x)^r\), where \(\xi\) still has order \(t\) and Frobenius permutes the roots of \(P_0\bmod 2\).
The \(v\)-th power equation has at most \(v\) solutions for each of at most \(d\varphi(t)\) right sides, independently of \(i,l\).
This gives (12) even for an infinite family of factors.

For \(A\ge1\), the product over primitive dyadic roots at one equals two and odd powering preserves depth, giving valuation \(1/2^{A-1}\), including \(A=1\).
The ramification index in \(E\) is divisible by \(2^{A-1}=[E:\mathbb Q]\).
The degree sum forces a unique prime and residue field \(\mathbb F_2\).
The proposed norm argument works because the chosen algebraic integer is one modulo every conjugate of the second prime, so its relative norm cannot lie in the common prime below.
Thus any automorphism of \(E\) lifts preserving the chosen prime, and the relative decomposition group can cancel the induced residue automorphism.
This proves full inertia action without an unramified hypothesis on the splitting field.
The inertia orbit of \(x\in\mathcal X\) has at most \(b_{\bar x}\le B_0\) members.
If its field contains \(\mu_{2^A}\), the stabilizer fixes that group pointwise, giving (13) by the index bound.
The group is stable under every conjugation, so the dyadic part of the number of roots of unity in the seed field is at most \(2B_0\).

### Denominators and depth

Only the extension to unbounded \(v_2(b)\) needs primitivity.
The hypotheses of C345 v336 (1) hold for the conjugate \(x\), with coprime exponents \(u,b\) and an arbitrary external phase.
Over the compositum with \(\mathbb Q^{\rm ab}\), the relative automorphisms multiply \(\beta\) by exactly \(\mu_{s_0}\), and the degree comparison over \(\mathbb Q(\beta^{s_0})\) gives the substitution in (14).
After removal of a torsion \(h\)-th root and use of Bézout, the commuting automorphisms force each cyclotomic exponent to be one modulo \(h\) by primitivity.
Thus \(h\) divides the number of roots of unity of \(\mathbb Q(x)\).
For a retained \(R\), \(M\nmid s_0\) gives \(v_2(b)\le m_0-1+\lfloor\log_2(2B_0)\rfloor\).
For a strict record, summing over embeddings in \(\alpha=\eta y^k\) repeats each embedding of \(\mathbb Q(y)\) exactly \([\mathbb Q(\alpha):\mathbb Q(y)]\) times.
Divisibility by \(k>1\) would yield a smaller positive total measure in degree at most \(d\), contradicting the same-degree minimum as well.
This proves primitivity in the free group modulo torsion.

For the resulting fixed \(h_0\), or the given one, a depth below \(1/(B_0 2^l)\) for \(y\) survives odd powering and doubles through all \(l\) squarings to a value below \(1/B_0\).
This contradicts \(\tau(y^b)=\tau(x^u)\ge\tau(x)\ge1/B_0\) by (2), odd powering and (11).
The \(b\)-th powers in the inertia orbit of \(y\) have at most \(B_0\) values.
Within a fiber the ratios reduce to one and belong to \(\mu_{2^l}\), giving orbit size at most \(B_0 2^l\).
Consequently the image of the stabilizer in the dyadic unit group has index at most \(2^{t_0}\).
This index is a power of two, so the abelian quotient is annihilated by \(2^{t_0}\).
For \(A\ge m_0+t_0+2\), successive squaring gives \(v_2(5^{2^i}-1)=i+2\), and \(5^{2^{t_0}}\) generates the entire subgroup congruent to one modulo \(2^{t_0+2}\).
It contains every \(1+k2^{A-m_0}\), so inertia fixing \(y\) and the odd phase supplies the full orbit \(\beta\mu_M\).
Conjugating transports this inclusion to each root, and the disjoint simple nonzero orbits force \(R\in\mathbb Z[X^M]\).

For retained factors \(A\le m_0+t_0+1\), so the dyadic phase has depth at least \(2^{-m_0-t_0}\), infinite for \(A=0\).
The odd phase multiplies the Teichmüller lift, so the minimum bound in (15) strictly exceeds the displayed fixed \(\delta\).
The argument applies separately at each root lying over \(\mathcal X\).
At least half the roots of each contributing irreducible count with its full multiplicity in \(G\), and distinct irreducibles have disjoint roots.
By (8) and (12) the residue bound is \(o(dj)=o(D)\), while \(D/W=1+1/X_0\to1\).
Theorem 1 now gives (10) uniformly over (7) for each family obeying (8), with no dependence on the exponent \(a\).
The rate can depend on the decay in (8).

### Strict prices and the conditional lower bounds

I read “each witness” in the final paragraph on infima in the strict sense specified there by v269.
With \(b_F(W)<s\le C\) a witness exists with \(\deg H<aW\) and \(\log\ell(F^aH)<as\).
Every such witness satisfies (7) and bounds every \(t_R=r_R(s)\) for \(R\in\mathcal R\) by \(\operatorname{ord}_R H/a=\operatorname{ord}_R G/a\).
This comparison does not extend by definition to a witness satisfying only (7) at a price at least \(s\).
One strict witness suffices for finite support and the \(o(W)\) estimate, even if the infima have different minimizing sequences or \(s-b_F(W)\) tends to zero.
Here \(\mathcal R\) excludes \(F\), which may itself belong to \(\mathcal A_j\).
The examples follow from \(\varphi(1)=1\), unit cost per selected odd numerator for \(v=t=1\), and the denominator reduction for primitive classes.

The hypotheses of v269 agree for all sufficiently large \(j\), including \(j\ge2\), the same window, reciprocal unit, all power degrees, constants, \(X_0,W,D\) and strict price.
In both conclusions the excluded set \(\mathcal E_j\) consists of the earlier \(P_{j-r}\) for \(1\le r\le\lfloor j/2\rfloor\) and all twists in \(\mathcal R\) from \(P_{j+r}\) for integral \(r\ge0\).
For v269 (2), take \(h_R=t_R\) on \(\mathbb Z[X^M]\) and zero elsewhere.
Then \(0\le h\le t\) and its logarithm sum is rotation invariant almost everywhere.
The asserted \(T_{\mathcal R\setminus\mathcal E_j}(t-h)\gg W\) loses at most \(o(W)\) on further removal of \(\mathcal A_j\).
Here \(M=2^{m_0}>8C\) is fixed even though v269 (2) permits varying \(M\).
For v269 (3), take the same finite prime set above \(M\) and the prime it supplies for each input.
Equation (9) precludes torsion roots, so only the retained noncyclotomic degree \(N\) can decrease.
The cyclotomic degrees \(Y_p,Z_p\) for orders divisible and indivisible by \(p\) are unchanged.
Thus \(N+\min(Y_p,Z_p)\ge\epsilon W\) gives the corresponding bound with \(\epsilon/2\) eventually, with the original dependence of the constant on \(C,c_1,c_2,M\).
The starting index can also depend on the family in (8).

The signed logarithm proposition of v269 uses (5)–(6) there, the equilibrium and variation formulas of v255 and the prescription estimate v266 (4).
Its applications use the count formula in v254 (4), the exceptional degree in v266 (1), the rotation and power actions and, for the divisible orders, v252 (4) on the auxiliary product \(J\).
The count in v254 includes the boundary of the norm ball, while the separate infima in its maximizing vector use strict prices.
These inputs belong to the separate proof of v269.
The local and tower estimates through (10) and the strict-infimum upper bound do not depend on that proposition.
No existence of short witnesses on shrinking records, exclusion of all larger odd data or resolution of the unrestricted gap follows.

### Source coverage

I found the recorded sources adequate for the mathematical uses in v270.
I checked the cited source units at the indicated passages without a fresh audit of the original works or their foundational references.
In particular the unramified coefficient ring and the possibly ramified decomposition group have distinct roles, and the resultant identity over the local splitting field is the same algebraic identity as over \(\mathbb C\).
The earlier independent findings cover the precise uses indicated below.
C345 v367 has an open decision and supplies a comparison only, since v270 proves the required normalization directly.
This source assessment excludes the independent sufficiency of the internal proof chain of v269.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Individual contract](../../tasks/Yin_T_G0001_v1.md#contract) | Unrestricted positive total measure and separate key-step and completion reviews. |
| [Finding](#finding) | [Resumption](../../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) | Scope of the question about factors forced into a short multiple. |
| [Finding](#finding) | [Common contract](../../tasks/Yin_T_G0002_v1.md#contract) | Both alternatives over all nonzero integer polynomials with leading coefficient and multiplicities. |
| [Finding](#finding) | [Question](../../claims/Yin_C_G0147_v270.md#origin) | Comparison with preimages and the precise separation from the signed logarithm argument. |
| [Finding](#finding) | [Theorem 1](../../claims/Yin_C_G0147_v270.md#statement) | Definitions, strict depth, length, all parameters and constants in (1), and the iterated limit. |
| [Finding](#finding) | [Local proof](../../claims/Yin_C_G0147_v270.md#proof) | Depth changes, powered polynomial, Frobenius transport, cancellation and nested disk counts (2)–(4). |
| [Finding](#finding) | [Resultant](../../claims/Yin_C_G0147_v270.md#resultant) | All root types, scalar contents, overlapping disks, (5)–(6) and the final summation. |
| [Finding](#finding) | [Theorem 2](../../claims/Yin_C_G0147_v270.md#tower) | Tower, witnesses, odd data, both denominator hypotheses, record assertion and uniform bound (7)–(10). |
| [Finding](#finding) | [Residues](../../claims/Yin_C_G0147_v270.md#residues) | Truncated multiplicity, (11), equal fibers and the joint residue bound (12). |
| [Finding](#finding) | [Inertia](../../claims/Yin_C_G0147_v270.md#inertia) | Full dyadic action, prime conjugacy, relative residue correction and (13). |
| [Finding](#finding) | [Denominators](../../claims/Yin_C_G0147_v270.md#radicals) | External phases in (14), fixed bound on the dyadic denominator and strict record primitivity. |
| [Finding](#finding) | [Conjugate depths](../../claims/Yin_C_G0147_v270.md#depth) | Orbit size, congruence subgroup, excluded substitutions, strict (15) and uniform passage to (10). |
| [Finding](#finding) | [Compulsory degree](../../claims/Yin_C_G0147_v270.md#consequence) | Strict witnesses, separate infima, examples and conditional survival of v269 (2)–(3) with the original exclusions. |
| [Finding](#finding) | [C147 v252 estimates](../../claims/Yin_C_G0147_v252.md#statement) | Theorem 1 (1)–(2) at two with degree charge at most \(D/d\) and height charge at most \(C\). |
| [Finding](#finding) | [C147 v252 depths](../../claims/Yin_C_G0147_v252.md#proof) | Translation over the unramified ring, Frobenius, depth iteration and the truncated mean lower bound. |
| [Finding](#finding) | [C147 v252 preimages](../../claims/Yin_C_G0147_v252.md#branches) | Disjoint levels, telescoping weights, forward multiplicities, integral factors and the upper bound for energy. |
| [Finding](#finding) | [C147 v252 unequal powers](../../claims/Yin_C_G0147_v252.md#multiplicities) | Primitive cancellation and normalized signed orders used as a model for the two local rows. |
| [Finding](#finding) | [C147 v225 division](../../claims/Yin_C_G0147_v225.md#proof) | Reduction modulo primes for integral division by the primitive gcd even for nonmonic rows. |
| [Finding](#finding) | [C345 v366 inequality](../../claims/Yin_C_G0345_v366.md#statement) | Only (1) for nonzero coprime complex polynomials of positive degree sum, including one constant. |
| [Finding](#finding) | [C345 v366 factor](../../claims/Yin_C_G0345_v366.md#factor) | Strict positivity, exterior roots and analytic normalization of both rows. |
| [Finding](#finding) | [C345 v366 determinant](../../claims/Yin_C_G0345_v366.md#sylvester) | Truncated multiplication, Parseval, Hadamard and vanishing logarithmic error with the exact degree coefficient. |
| [Finding](#finding) | [C345 v367 comparison](../../claims/Yin_C_G0345_v367.md#length) | Normalized linear determinants only, without invoking the nested disk estimate or the length formula. |
| [Finding](#finding) | [C345 v714 local valuation](../../claims/Yin_C_G0345_v714.md#packing) | Comparison with the valuation of a shifted dyadic root, obtained directly in v270. |
| [Finding](#finding) | [C345 v714 unit group](../../claims/Yin_C_G0345_v714.md#twists) | Order of five by squaring, with the smaller congruence subgroup checked directly. |
| [Finding](#finding) | [C345 v336 compression](../../claims/Yin_C_G0345_v336.md#statement) | Equation (1) for a primitive unit class, nontorsion quotients of distinct conjugates, coprime exponents and arbitrary phase. |
| [Finding](#finding) | [C345 v336 norm](../../claims/Yin_C_G0345_v336.md#norm) | Field inclusion, integrality, primitive coordinate and total measure comparison for records. |
| [Finding](#finding) | [C345 v336 descent](../../claims/Yin_C_G0345_v336.md#descent) | Relative binomial group, exact degree of the substitution and remaining denominator dividing the torsion order. |
| [Finding](#finding) | [C933 v35 records](../../claims/Yin_C_G0933_v35.md#records) | Definition (9) with minimality among all positive competitors of degree at most \(d\). |
| [Finding](#finding) | [C147 v269 hypotheses and bounds](../../claims/Yin_C_G0147_v269.md#statement) | Definitions and Theorems 1 (2) and 2 (3) as hypotheses only, with the same strict price, exceptional set and fixed \(M\). |
| [Finding](#finding) | [C147 v269 signed lists](../../claims/Yin_C_G0147_v269.md#lists) | Identified the internal signed logarithm proposition (5)–(6) as a premise of the lower bounds only. |
| [Finding](#finding) | [C147 v269 proposition proof](../../claims/Yin_C_G0147_v269.md#proof) | Identified the equilibrium, variation and prescription inputs without a verdict on this proof. |
| [Finding](#finding) | [C147 v269 operators](../../claims/Yin_C_G0147_v269.md#operators) | Identified the count identity and signed tests leading to (12) in that argument. |
| [Finding](#finding) | [C147 v269 rotation](../../claims/Yin_C_G0147_v269.md#rotation) | Located the application to invariant subtraction in (2), restricted here to the individual substitutions. |
| [Finding](#finding) | [C147 v269 coprime orders](../../claims/Yin_C_G0147_v269.md#coprime) | Identified the \(N+Z_p\) part of the split. |
| [Finding](#finding) | [C147 v269 divisible orders](../../claims/Yin_C_G0147_v269.md#divisible) | Identified the choice of prime, auxiliary product using v252 (4) and \(N+Y_p\) part of (3). |
| [Finding](#finding) | [C147 v266 tower](../../claims/Yin_C_G0147_v266.md#statement) | Matched v269 tower parameters and exception set and identified (1) there. |
| [Finding](#finding) | [C147 v266 prescription](../../claims/Yin_C_G0147_v266.md#matrix) | Identified the input (4) to the v269 proposition, without a new proof assessment. |
| [Finding](#finding) | [C147 v254 strict bounds](../../claims/Yin_C_G0147_v254.md#statement) | Matched \(x=1+X_0\), the strict degree and price bounds and (1) excluding \(F\). |
| [Finding](#finding) | [C147 v254 count](../../claims/Yin_C_G0147_v254.md#count) | Identified (4) at the vector of actual infima as used in v269. |
| [Finding](#finding) | [C147 v255 pair identity](../../claims/Yin_C_G0147_v255.md#energy) | Identified the sign and normalization in (6) used in v269. |
| [Finding](#finding) | [C147 v255 variational formula](../../claims/Yin_C_G0147_v255.md#proof) | Identified (7) at the mass left by a prescription. |
| [Finding](#finding) | [C147 v255 density](../../claims/Yin_C_G0147_v255.md#density) | Identified the contact and density bounds used in v269 (7). |
| [Finding](#finding) | [C147 v255 variation](../../claims/Yin_C_G0147_v255.md#derivative) | Identified (11), the right derivative at zero and the count identity at actual infima. |
| [Finding](#finding) | [C147 v255 complementary test](../../claims/Yin_C_G0147_v255.md#complement) | Identified the reflected-root resultant test used in v269 (9). |
| [Finding](#finding) | [C147 v255 actual tests](../../claims/Yin_C_G0147_v255.md#two-sided) | Identified (5) at \(s>b\) as used in v269 (11). |
| [Finding](#finding) | [C147 v262 comparison](../../claims/Yin_C_G0147_v262.md#maps) | Identified the probability version of the dyadic action compared in v269 with an unnormalized sum. |
| [Finding](#finding) | [Prime reciprocals](../../ledger/Yin_L_G0017_v1.md#discriminant-divergence) | Identified the DLMF attribution used in v269 for the finite prime choice, with a direct calculation there. |
| [Finding](#finding) | [Bui15](../literature/Bui15/Yin_U001.md#bui15-u001) | Section 1, p. 246, with the recorded odd-order convention at two and finite unramified restriction for the translated coefficients. |
| [Finding](#finding) | [Stacks Project](../literature/The26b/Yin_U001.md#the26b-u001) | Tags 09EC, 09ED and 09E8 for finite Galois residue lifts over both bases and the degree sum in the cyclotomic field, without ancestor proofs. |
| [Finding](#finding) | [JT26](../literature/JT26/Yin_U001.md#polynomial-conventions) | Section 2 conventions in arXiv v1 for the algebraic resultant product with both leading coefficients and multiplicities. |
| [Finding](#finding) | [Den09](../literature/Den09/Yin_U001.md#mahler-measure) | Section 1 of the preprint for the probability mean and total root formula, excluding the disputed normalized height wording. |
| [Finding](#finding) | [Hay59](../literature/Hay59/Yin_U001.md#hay59-u001) | Centered formula (1.2) and the boundary-zero argument after removal of monomials, accounting for the electronic display issue. |
| [Finding](#finding) | [Bel17](../literature/Bel17/Yin_U001.md#bel17-u001) | Pages 6–8 for the accepted irreducibility statement, degree and value at one for \(2^A>1\), without an original irreducibility proof audit. |
| [Finding](#finding) | [DR10](../literature/DR10/Yin_U001.md#dr10-u001) | Section 1, p. 2 of the recorded survey for the scalar factorization attribution in v366, which proves the needed case locally. |
| [Finding](#finding) | [R2072](Yin_R_G2072_v1.md#finding) | Independent v252 coverage of (1)–(2), depth and preimage proofs and unequal row cancellation. |
| [Finding](#finding) | [R562 v371](Yin_R_G0562_v371.md#sylvester-row-integral-review) | Independent v366 coverage of (1), the boundary factor and the determinant including the constant endpoint. |
| [Finding](#finding) | [R562 v336](Yin_R_G0562_v336.md#cyclotomic-radical-compression-review) | Independent v336 coverage of (1), the primitive norm coordinate and abelian descent with external twists. |
| [Finding](#finding) | [R562 v854](Yin_R_G0562_v854.md#finding) | Independent v714 coverage of the dyadic group and shifted root calculations only as used here. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | Independent v35 coverage of strict records in (9), with no use here of the code bounds. |
