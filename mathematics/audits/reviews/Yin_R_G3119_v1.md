---
author: Yin
---

# Simultaneous trace units and the measure of every shifted quadratic inverse equation

## Finding

At 2026-12-31T13:01 UTC I found the full argument of [C1019 v2](../../claims/Yin_C_G1019_v2.md#statement) sound for the stated hypotheses and quantifiers in (1)–(5).
I checked the working file of 30,211 bytes with SHA-256 `35120E6D37DA126B240223EF2AFFCBFC72CBB36EBB83E6A4D4BB7C2F07467719`.
Sheng Yin is the human author of this record.
I worked as a separate Codex reviewer in a fresh context and took no part in proof development or repair.
The delegation supplied the fixed target, questions, Task context and earlier adoption notices.
I formed my initial findings from the candidate and the relevant mathematical texts with assessment histories withheld, without reading previous review findings, proposer discussions or defenses.
I then checked the applicable decisions, cited review findings, the norm descent placed after its decision and the source evidence.
The mathematical texts of C933 v35 and C1005 v2 through their last lines before the assessment histories match the respective digests in R1890 and R3020.

### Records, orders and signs

At bounded degree the coefficient estimates leave finitely many integer polynomials of multiplicative measure at most two, so the record degrees diverge.
Below that ceiling a strict minimum has no removable zero, has constant term of modulus one and is irreducible by additivity on integral factors.
Smyth's strict threshold applies eventually and gives reciprocity.
For a root \(\alpha\), put \(K=\mathbb Q(\alpha)\) and \(L=\mathbb Q(\alpha^n)\).
All extensions of each embedding of \(L\) give the same modulus on \(\alpha\), so for \(\gamma=N_{K/L}\alpha\) we have \(\mu=[L:\mathbb Q(\gamma)]m(P_\gamma)\).
A proper \(L\) would give a lower-degree competitor of positive measure at most \(\mu\), including the equality case.
This checks the use of (9) in C933 v35 for every positive power.

Each trace determines its two distinct roots by the quadratic, and transitivity and integrality give the degree \(d\) minimal polynomial \(Q\) with \(Q^\sharp=P\).
An integral recovery polynomial gives the reciprocal of each \(U_{ij}\) by polynomial divided differences.
Conversely the determinant of the integral change of columns is the ratio of the two Vandermonde determinants, hence the product of those units.
A rational integer unit is \(\pm1\), giving equality of the orders.

The reflection preserves \(f_a\), so \(R(r_a)-R=X-r_a\) and its divided difference is \(-1\).
Monic division gives \(R=QH\) for recovery, and a constant \(S\) gives degree one, impossible when \(d\ge2\).
In the product difference the term with \(Q(X)\) vanishes at \(t_i\).
The remaining divided difference of \(Q\) is \(\prod_{j\ne i}(r_a(t_i)-t_j)=(-1)^{d-1}\prod_{j\ne i}U_{ij}\), valid by polynomial evaluation even at a fixed point.
Thus (6) has sign \((-1)^d\), and the inverse of \(B_a\) modulo \(Q\) is the remainder of \(-H(r_a(X))\).
This representative is integral and unique below degree \(d\).

With \(\tau=\operatorname{sgn}(a)\), the transformed inner map satisfies \(f_b(\tau X)=f_a(X)\).
Changing \(S\) to \(\tau S\) gives \(\tau R(\tau X)\), with factors \(\tau^dQ(\tau X)\) and \(\tau^{1-d}H(\tau X)\).
The lifts change by substitution and a possible sign, the pair factors by \(\tau\), and the orbit fibers and all measures are preserved.

### Joint orbits and the moving cutoffs

For roots on opposite sides of the circle the disk comparison is an equality.
On the same side the squared slack after dividing by \(A_j A_k\) is \((1-|w_j|^2)(1-|w_k|^2)\).
The lower bounds for \(|1-ru|\) by \(1-r\) and by \(\sqrt r|1-u|\) give the maximum used in (7).
The ordered off-diagonal log distances sum to the nonnegative log absolute discriminant, and each \(\log A_j\) occurs \(2(n-1)\) times.
The diagonal contributes at most \(n\log(1/(1-r))\).
The absolutely convergent logarithm series identifies \(E_r\) with the negative sum of the kernel logarithms, giving the joint bound in (7).
For \(r=1-1/n\), the first frequency gives (8) after a mean radial error at most \(2h(\lambda)\) by the unit norm.
In (9) the two numerator distances use distinct ordered root pairs for all \(i\ne j\).
Splitting the cutoff as \(\sqrt\delta\sqrt\delta\) costs at most the two positive parts and \(s_i\), whose total extra cost is \((d-1)\mu\).

Both root heights equal \(\mu/(2d)>0\), so any relation after clearing torsion forces equal absolute exponents.
A nonzero relation would then identify powers from distinct inverse pairs.
The joint field degree \(N\) counts ordered root images, with constant fiber size between one and eight over the unordered trace orbit.
The two-height bound gives \(N\gg d^2/(\mu^2\log^{36}(3N))\).
Since \(N\le4d(d-1)\) and \(\mu\le1\), this proves (10) uniformly.

For a nonzero frequency in the box of radius \(L\), the character comes from the phase of a nontorsion unit of height at most \(L\mu/d\), also for negative exponents.
Zero height would force every power into a finite set by bounded degree and bounded integral coefficients.
If its degree \(n\) is below \(2d\), strict minimality forces \(nL\mu/d>\mu\).
Thus \(d/L\le n\le N\) throughout, and equal embedding multiplicities \(N/n\) permit (8) on the joint orbit.
This yields (11) even on the coordinate axes.

The telescoping identity for \(J K_J\) gives disk positivity and the circle geometric sum gives first absolute moment \(O(\log J/J)\).
With \(L=\lfloor d^{1/10}\rfloor\) and \(\epsilon=d^{-1/20}\), smoothing costs \(O(d^{-1/20}\log d)\).
Summing the nonconstant coefficients against (11) costs \(O(d^{-1/4}(\log d)^{3/2})\).
Each marginal counts every root equally, so the two trace replacements together cost \(O(\mu d^{-19/20})\) in the truncated logarithm.
The symmetric trace test descends with the same average.
The quadratic in the second variable has logarithmic measure zero for \(|b+x|\le2\) and positive measure for \(x>2-b\), since \(b+x\ge-1\).
The positive part is bounded by \(\log(b+4)\), and nonnegative fiber means give the same integral bound for the negative part, including at a double circle root.
Absolute integrability and truncation give (13) with the stated positive \(\kappa_b\).

### One matching and the endpoint

Each entire orbit product is Galois invariant and a unit, so its log modulus vanishes.
Processing all edges together sends a rejected edge to \((j,k)\), where the accepted partner of \(k\) recovers the shared vertex \(i\).
This assignment is injective, including ties, and \(|t_j-t_k|\le2|U_{ij}|\) has the direction needed to dominate the loss.
At \(\delta=2\epsilon\) the global cost is \(O(d\log d+d\mu+d^{79/40})=o(d^2/(\log d)^{36})\).
Discarding accepted edges above \(d^{-2}\) and restoring full logarithms on the others costs \(O(d\log d)\).
The latter cost uses at most \(d/2\) accepted edges, each requiring a change of at most \(2\log d\).
Both errors are negligible for each orbit by (10), proving (1) with a single matching.
The uniform relative errors sum against orbit sizes to give (14).

Every fixed nonzero Fourier coefficient of a marginal tends to zero.
Approximating at fixed kernel degree first and then increasing that degree gives weak convergence, which survives the uniform trace error and the twofold count of each trace.
Each larger real endpoint lies between \(-b/2-o(1)\) and \(2-b+o(1)\), using the lower bound \(-2\cosh\mu\) on the other endpoint.
The limiting interval has arcsine mass \((\arcsin((2-b)/2)+\arcsin(b/4))/\pi=\rho_b/2\) and null boundary.
For \(b<4\) this mass is positive, so dividing (14) by the upper count from disjointness gives the coefficient \(\kappa_b/\rho_b\) in (2).

For \(b=4\) the real-part identity subtracts \(2(\cosh s_i-1)\cos\theta_i\) and its partner from \(\operatorname{Re}U_{ij}\).
Bounding each from above in modulus forces \(\Delta_i+\Delta_j\ll d^{-1}+s_i+s_j\) about angle \(\pi\).
Thus the kernel must be evaluated at \(-w_i\).
For \(J=\lfloor\sqrt d\rfloor\), disjointness excludes at most \(\mu J/\eta\) edges with large radial sum.
For sufficiently small fixed \(\eta\) every other endpoint has \(|1+w_i|\le1/(4J)\), giving \(K_J(-w_i)\ge1+3(J-1)/4\).
The remaining kernel terms are nonnegative.
At \(r=1-1/(2d)\), (7) gives \(E_r=O(d\log d)\) and \(\sum_{h<J}h r^{-h}=O(J^2)\).
Cauchy–Schwarz and division by the kernel lower bound give \(O(d/J+\sqrt{d\log d}+\mu J)\) edges.
Averaging (14) proves (3).

### The full equation at arbitrary degree

Failure of (4) permits \(D\to\infty\) with measure per degree tending to zero.
Each reciprocal quadratic contributes \(g(y_j)\) including multiplicity, so both \(\log|c|\) and \(\sum_j g(y_j)\) are \(o(D)\) by integrality of the nonzero leading coefficient.
For \(h=b/2\), the identity \(f_b(X-h)=X^2-h^2\) gives \(W(-X)-W(X)=2X\).
The nearest point projection costs at most \(2\sinh g(y_j)\).
For \(g(y_j)\le1\) the two log arguments in each comparison on \([A,A+1]\) have modulus at least \(A-7\), giving error \(O(g(y_j))\).
The other \(o(D)\) roots contribute \(o(D)\) in total \(L^1\) error, since each negative part integrates to at most two by real projection and each positive part is at most \(g(y_j)+O_A(1)\).
This proves (17) for both signs even in the presence of outliers and repeated roots.

A single \(x_D\) controls the sum of both absolute errors.
The projected log averages exceed zero uniformly for fixed \(A\), so the bounded difference of reflected values makes the ratio of their moduli tend to one.
Since \(|v_j|\le4\), the odd expansion converges absolutely.
After multiplication by \(x_D^k\), lower odd moments vanish by induction at fixed \(A\), and the tail is bounded by \(O_k(A^{-2})\) from a geometric series of ratio at most \(16/A^2\).
Taking the degree limit before sending \(A\) to infinity proves vanishing of every fixed odd moment.
The lower support bound \(-q\) then bounds the limiting upper proportion above \(q+\delta\) by \((q/(q+\delta))^k\) for each odd \(k\), including \(q=0\).
The projection error tends to zero in proportion by (15), giving concentration near \([-2,2-b]\).

For \(s=X(X+1)\) on \([-2,1]\), the ranges \(-1/4\le s\le0\) and \(0\le s\le2\) give bounds \(45/64\) and \(2/(3\sqrt3)\) on \(|G|\).
Compactness permits one complex neighborhood with bound \(\gamma<1\).
Removing all common irreducible factors with their full multiplicities preserves integrality and the leading coefficient.
The nonzero integer resultant has the factor \(c^6\) and positive interchange sign since \(\deg G=6\), also for constant \(R_0\).
The exceptional positive log contributions are \(o(D)\) by the degree-six growth bound and (15).
Thus \(0\le(\deg R_0)\log\gamma+o(D)\), forcing all but \(o(D)\) roots onto the six actual zeros of \(G\).

Projection fixes these six values.
Any reflected partner outside them contributes at most \(o(D)\) copies, and all projected powers of fixed order are bounded.
Factoring \(e\) from each positive-radius column leaves a Vandermonde matrix on distinct squares, so the two multiplicity fractions at each such radius differ by \(o(1)\).
Equation (16) forbids both members of a noncentral pair from vanishing.
The derivative at the center is \(-1\), so that point contributes at most one root.
The resulting total \(o(D)\) contradicts degree \(D\).
This gives a positive constant and a threshold depending only on \(b\), with no squarefreeness, coefficient bound or growth restriction on \(S\).

### The cofactor and the comparison examples

For every recovering \(S\) we have \(D=2\deg S\ge d\) eventually, so additivity on the lifts gives \(m(H^\sharp)\ge c_bD-\mu\ge c_bD/2\) uniformly.
At \(b=4\), (6) at an extreme pair loses at most \(O(d)\) from the other bounded factors.
At the bounded reflected argument \(x\), each root \(y\) of \(H\) satisfies \(|x-y|\le(|x|+2)e^{g(y)}\).
The resulting degree term is absorbed by \(\deg H\le D\le2m(H^\sharp)/c_b\), proving (5) for every degree above threshold.
The same extreme evaluation gives the stated lower bound for \(\max_i\log|V(t_i)|\) because \(V(t_i)=-H(r_a(t_i))\).

In the two quadratic examples \(b-p=\pm1\) gives \(R=(b-p)Q\) and the unique pair factor \(b-p\).
The interior real embedding rules out a root of the reciprocal quadratic in the totally real trace field.
The quartic lift has a unique exterior root, so the extension count over every power of that root is one.
Both fixed measures are positive, and the sign change gives the negative shifts.

At zero shift the recurrence gives \(C_N(X^2-2)=C_{2N}(X)\), hence the five terms of \(G_{2N}\) and the circle bound five.
In C1005 v2 the coprime exponents \(2N-1,2N+1\) force the unique greatest modulus at the positive root and preserve every power degree.
The fixed template \(XG_{2N}\) at exponent \(2N\) supplies the linear degree and positive measure floor for its selected factor.
The shortest relation on \((1,2N)\) has maximum norm \(2N\), so the specialization limit and the strict integral comparison apply before Smyth's reciprocity criterion.
The parent equation gives \(S(t^2)=t\) directly for the indicated multiples of six.
These examples have measures bounded away from zero.

### Source coverage and limits

I found the source identifications and applicability sufficient at the invoked scope.
I checked the printed displays on Smy08 v2 p. 325 and published AV12 p. 359 directly.
Doubling the former with \(K=J-1\) gives mean one, and Corollary 1.6 of the latter uses individual absolute heights with exponent \(2^2 3^2=36\) in the joint field.
I accept that theorem at the recorded statement and application scope.
I used the cited local inspections for normalized Haar measure, centered Jensen including boundary zeros, absolute height, Smyth's threshold and the specialization theorem.
I checked the fixed project interfaces and did not re-audit the underlying external proofs.

The lower bound for the full equation leaves the cofactor free to grow.
An upper bound \(O(d\log d)\) on \(\max_i\log|V(t_i)|\) at shift magnitude four would contradict the lower bound since \(\sqrt d/(\log d)^{3/2}\to\infty\).
That upper bound and the existence of recovery on shrinking records remain open.
This intermediate finding uses no assumption on word length and makes no Claim adoption or Task decision.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1019 v2 statement](../../claims/Yin_C_G1019_v2.md#statement) | I checked all hypotheses, constants, quantifiers and conclusions in (1)–(5). |
| [Finding](#finding) | [Scope](../../claims/Yin_C_G1019_v2.md#origin) | I distinguished the full equation from the individual trace factor and the comparison at zero. |
| [Finding](#finding) | [Orders](../../claims/Yin_C_G1019_v2.md#orders) | I checked the trace field, simultaneous unit equivalence, divisibility and signed identity (6). |
| [Finding](#finding) | [Negative shifts](../../claims/Yin_C_G1019_v2.md#sign) | I checked both lifts, the transformed cofactor and the orbit correspondence. |
| [Finding](#finding) | [Discriminant estimates](../../claims/Yin_C_G1019_v2.md#disk) | I checked the energy, diagonal, ordered distances and trace cutoff in (7)–(9). |
| [Finding](#finding) | [Joint orbit](../../claims/Yin_C_G1019_v2.md#orbits) | I checked independence, fiber sizes, the product bound and character degrees in (10)–(11). |
| [Finding](#finding) | [Moving cutoff](../../claims/Yin_C_G1019_v2.md#cutoff) | I checked both kernel estimates, all errors in (12), the radial replacement and the Haar limit (13). |
| [Finding](#finding) | [Matching](../../claims/Yin_C_G1019_v2.md#matching) | I checked the global injection, uniform errors, total loss (14) and the larger endpoint count. |
| [Finding](#finding) | [Shift four](../../claims/Yin_C_G1019_v2.md#endpoint) | I checked the angular sign, the radial exceptions, disk positivity and both bounds in (3). |
| [Finding](#finding) | [Odd moments](../../claims/Yin_C_G1019_v2.md#moments) | I checked (15)–(17), the simultaneous evaluation point, the order of limits and concentration at the endpoint. |
| [Finding](#finding) | [Integer resultant](../../claims/Yin_C_G1019_v2.md#atoms) | I checked the strict contraction, all multiplicities, the finite moment system and the center derivative. |
| [Finding](#finding) | [Every inverse](../../claims/Yin_C_G1019_v2.md#cofactor) | I checked the uniform threshold and absorption of the unrestricted degree cost in (5). |
| [Finding](#finding) | [Comparisons](../../claims/Yin_C_G1019_v2.md#examples) | I checked the finite quartics, all signs, the zero-shift recurrence and the positive measure floor. |
| [Finding](#finding) | [Remaining estimate](../../claims/Yin_C_G1019_v2.md#limits) | I checked the integral inverse representative, its forced evaluation size and the scope of the open upper bound. |
| [Finding](#finding) | [Individual continuation](../../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) | This decision identifies the delegated research context. |
| [Finding](#finding) | [Common contract](../../tasks/Yin_T_G0002_v1.md#contract) | The objective concerns total measure with leading coefficient over all nonzero integer polynomials. |
| [Finding](#finding) | [S83 context](../../strategies/Yin_S_G0083.md#mechanism) | The fixed point equation raises the question of the cost of the cofactor. |
| [Finding](#finding) | [C933 v35](../../claims/Yin_C_G0933_v35.md#records) | I checked (9), attainment, irreducibility, reciprocity and the degree of every power. |
| [Finding](#finding) | [C933 v35 decision](../../claims/Yin_C_G0933_v35.md#decision-dyadic-code-transfer) | The selected argument includes the strict record descent. |
| [Finding](#finding) | [R1890 v1](Yin_R_G1890_v1.md#finding) | The independent finding covers (9) and the norm multiplicity under degree loss. |
| [Finding](#finding) | [C1005 v2](../../claims/Yin_C_G1005_v2.md#statement) | I checked the range of multiples of six and the selected factor assertions in (1). |
| [Finding](#finding) | [C1005 v2 root](../../claims/Yin_C_G1005_v2.md#root) | I checked the maximal modulus and extension counts used at zero shift. |
| [Finding](#finding) | [C1005 v2 measure](../../claims/Yin_C_G1005_v2.md#measure) | I checked the fixed template, lower bounds and strict reciprocity threshold. |
| [Finding](#finding) | [C1005 v2 orders](../../claims/Yin_C_G1005_v2.md#orders) | The parent equation recovers the trace and explains the power order comparison. |
| [Finding](#finding) | [C1005 v2 decision](../../claims/Yin_C_G1005_v2.md#decision-powers-and-units) | The selected decision includes (1) at the cited positive lower bound. |
| [Finding](#finding) | [R3020 v1](Yin_R_G3020_v1.md#finding) | The independent finding covers the same factor, normalization and degree bounds. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | I used the preprint's normalized Haar probability and natural logarithm. |
| [Finding](#finding) | [Den09 U001 root formula](../literature/Den09/Yin_U001.md#root-formula-scope) | The local deduction includes the leading coefficient, multiplicities and removal of zero roots. |
| [Finding](#finding) | [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) | The centered formula (1.2) allows integrable boundary zeros with zero correction. |
| [Finding](#finding) | [Smy08 U001 height](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I checked division by the minimal degree and the unit embedding convention. |
| [Finding](#finding) | [Smy08 U001 kernel](../literature/Smy08/Yin_U001.md#smy08-u001) | The inspection covers the cosine weights in Section 4.1. |
| [Finding](#finding) | [Smy08 v2 p. 325](../../literature/pdf/Smy08.pdf#page=4) | I checked the factor of two and index shift in the printed kernel. |
| [Finding](#finding) | [AV12 U002 product](../literature/AV12/Yin_U002.md#product) | I applied the product estimate to two independent root representatives in their joint field. |
| [Finding](#finding) | [AV12 U002 inspection](../literature/AV12/Yin_U002.md#argument) | I checked the applicable height convention and limits of the source proof inspection. |
| [Finding](#finding) | [AV12 p. 359](../../literature/pdf/AV12--published.pdf#page=5) | I checked the hypotheses, constant and exponent of published Corollary 1.6. |
| [Finding](#finding) | [C231 v1](../../claims/Yin_C_G0231_v1.md#all-positive-power-existence-descent) | I checked the relative norm identity used in the strict record argument. |
| [Finding](#finding) | [Smy71 U001](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | The strict multiplicative threshold gives exact reciprocity in both cited project inputs. |
| [Finding](#finding) | [C879 v1](../../claims/Yin_C_G0879_v1.md#statement) | The fixed integral template covers the positive rational factor at exponent twice the parameter. |
| [Finding](#finding) | [C879 v1 factor bounds](../../claims/Yin_C_G0879_v1.md#factor-bounds) | I checked the transfer of the moment bounds to the degree and measure of the selected factor. |
| [Finding](#finding) | [Den09 U002](../literature/Den09/Yin_U002.md#den09-u002) | Theorem 14 supplies the specialization limit with torus zeros in the comparison. |
| [Finding](#finding) | [C345 v306](../../claims/Yin_C_G0345_v306.md#limit) | I checked the fixed integral and its strict comparison with the logarithm of the plastic number. |
