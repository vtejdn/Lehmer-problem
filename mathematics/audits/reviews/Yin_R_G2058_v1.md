---
author: Yin
---

# Independent review of the Salem tests with a prescribed trace value

## Finding

At 2026-12-20T18:59 UTC I found the full mathematical argument of [C147 v238](../../claims/Yin_C_G0147_v238.md#statement) supported, including (1)–(11), the separate application to v236 and the stated limits of the record implication.
I found no proof gap or unresolved mathematical input at this scope.
The uniform upper bound proposed after (11) remains open.
This finding concerns a key step and makes no Claim assessment or Task completion decision.

I reviewed for Sheng Yin as a separate Codex agent in an isolated context with no role in proof development or repair.
I verified the entire working file through line 415, before any subsequent decision, with SHA-256 `5B2562CB3024AF1776E7B92FEB33820B932135CDD088F608EF0EC49B2B8A0C0C`.
I received the fixed input, Task requirements and review instructions without proposer discussion or defenses.
I formed my initial findings from the candidate and the necessary mathematical bodies before consulting prior conclusions.
I then checked the relevant source statements, selections, review relationships and bindings against the actual uses.

### Trace substitution and the upper bounds

Inversion pairs the simple roots of \(F\) without fixed points since torsion would contradict irreducibility and \(m(F)>0\).
It induces a nonidentity automorphism fixing \(\theta\), over which \(\alpha\) satisfies \(X^2-\theta X+1=0\).
Thus \([\mathbb Q(\alpha):K_0]=2\), so \(K_0\) is the fixed field, the integral trace has degree \(h\) and \(O_0\) is a full order.
The recurrence for \(X^i+X^{-i}\) gives monic polynomials of degree \(i\) for \(i\ge1\), with the constant term handled separately.
The change between integral symmetric Laurent coefficients and trace coefficients is therefore triangular with diagonal one, including after reduction modulo a prime.
The same reasoning for a Salem polynomial gives a monic irreducible \(g\) of degree \(p\), with one root above two and all others in the open interval since neither endpoint lifts to a nontorsion root.
The total logarithm is \(\log\tau\).

At the inverse pair above each root of \(f\) the monomial factors in \(P\) cancel and the two trace values agree.
Thus the resultant is the square of \(N_{K_0/\mathbb Q}g(\theta)\), and \(2W(P)=2p+d\,m(P)/\lambda\).
If \(F\) and \(P\) share a root, both scores are \(-\infty\).
For (2) the unit has absolute norm one and the trace numerator is exactly \(S\).
The restriction \(S>0\) excludes a zero generator even in a field without real places.

We have \(\lambda\le B<\infty\) by the degree of a multiple and the test \(G=F\).
Fixing \(G,b\) first, \(2p>\deg G\) ensures that the cofactor resultant is a nonzero integer.
Consequently \(b\log|\operatorname{Res}(F,P)|\le\log|\operatorname{Res}(G,P)|\le 2p\log\ell(G)+(\deg G)\log\tau\), where the last bound follows by evaluation at all roots of \(P\).
Division by \(2bW(P)\) bounds \(J(P)\) by the maximum charge per copy.
This proves the upper bounds in (1) in the order of limits of v229.
For every \(\xi>0\), the growing cutoff in (3) makes \(S/W(P)\le B+\xi\) simultaneous for all its competitors eventually.
Taking the infimum gives \(I(z)/S\ge1/(B+\xi)\), including the empty case.

### Balancing and interpolation

The roots of \(Q^*\) lie strictly inside the disk and the quotient \(Q^*/Q\) is a product of the disk factors in v236, counting multiplicity.
Neither polynomial vanishes at a conjugate of \(\alpha\), since divisibility by \(F\) would require both interior and exterior roots.
The disk comparison gives the maximum at \(Q\) inside and at \(Q^*\) outside, with equality of moduli on the circle.
There is an exterior root of \(F\), so \(A(Q)>\log|\operatorname{Res}(F,Q)|\ge0\).
These facts use no irreducibility or simplicity assumption on \(Q\).
Since \(-\sum_i\log|\beta_i|=m(F)\), pairing yields \(A(Q)=2\sum_i\log|u_i|+n m(F)\).

The next multiple \(k+4\) fails the defining inequality, so
\[
 e^{-b m(F)/(2h)} k^9\le L<
 e^{2A(Q)/h-b m(F)/(2h)}(k+4)^9 .
\]
Thus \(k\to\infty\), \(S=kA(Q)/2+O(\log k)\), \(p-1=(kn+b)/2\) is even and \(p\sim nS/A(Q)\).
The sum of the target logarithms is \(h\log L+k\sum_i\log|u_i|+(p-1)m(F)=S\).
For a nonreal trace the unique interior choices respect conjugation, and a circle pair gives a real trace.
After combining complex pairs with weight two, the required displacement lies in the sum-zero hyperplane.
The sign and reduction kernels have finite index in the unit group of the actual order, including the trivial reduction condition for \(m_1=1\).
The logarithmic lattice therefore has bounded covering radius, also in dimension zero.
This proves (6) independently of the size and shape of \(z\) and of the choice of \(b\).

At a real interior node positivity follows from the even exponents \(p-1,k\) and the sign of \(\eta_i\).
On a circle pair the prescriptions are conjugate since \(\eta_i\) is real.
The interior list is closed under conjugation, so \(D_1\) is positive on the real segment, equals one at zero, has no disk zero and vanishes at every reflected interior node.
Dividing by \(D_1\) and adjoining zero gives fixed distinct interpolation nodes with data in a fixed compact annulus.
Bounded conjugate logarithms exist even for negative values at nonreal nodes by taking opposite arguments there.
For a logarithmic interpolant bounded by \(H\), the combined truncation and restoration error is at most \((1+\sum_i\|\mathcal L_i\|_\infty)\sum_{j>t}H^j/j!\) at truncation order \(t\), with \(\mathcal L_i\) the fixed Lagrange basis on the disk.
The exponential has modulus at least \(e^{-H}\), so a fixed order suffices before restoring \(D_1\).
The bounds on the degree, coefficients and inverse modulus allow a single \(b\) satisfying both inequalities without circular dependence.

The two terms inside \(U/X\) are reversals of grade \(kn+b\), and \(b>\deg D\) leaves zero ends in grade \(2p\) for \(U\).
The terms inside \(q^k V/F\) are reversals of grade \(2p-d\) with end coefficients \(Q(0)^k=q^k\).
Hence \(V\) and \(P_0\) are monic reciprocal with constant one.
At interior nodes only the first term of \(U\) contributes, while on the circle each normalized term contributes \(\eta_i/(2L)\).
This gives \(P_0(\beta_i)=-\beta_i^p\eta_i\), and reversal determines the other values.

### The integral choices and exclusion of torsion

Eventually \(p>h\), so the power basis correction of \(Y^p\) preserves the leading term.
For \(z=l^e\), \(-\eta\in lO_0\) gives the required coefficientwise correction of a lift of \(\bar fD'\) for every monic \(D'\) of the stated degree.
The difference \(P_0-P_1\) vanishes at every simple root of \(F\) and at zero and has degree at most \(2p-1\).
Removing \(m_2XF\) leaves a real polynomial of grade \(2p-2-d=kn+b-d\), with exactly the asserted symmetry.

Since \(Q^*\) is invertible modulo \(Q\), repeated reduction and cancellation give independence for the \(n(k+1)\) products with \(j<n\), including for \(n=1\) and for repeated roots.
They fill all degrees through \(n(k+1)-1\), and shifting through \(b-d-n+1\) gives the full degree range.
Adding reversals doubles every symmetric member of this space, so the resulting integral list spans the required real subspace.
Any real expansion can be rounded, even with redundant generators.
Every resulting perturbation preserves both end coefficients, reciprocity, the value and the required congruence, which passes to \(g\) by triangularity.
There are \((k+1)(b-d+1)\) terms, with coordinate error at most \(k^6+1/2\) and circle modulus at most \(2|Q|^k\) per generator before multiplication by \(m_2XF\).
This gives (7) uniformly in the chosen residue polynomial, allowing dependence on the fixed \(l\) when imposed.

For a prime power \(r^t\) the ratio \(\varphi(r^t)/\sqrt{r^t}=r^{t/2-1}(r-1)\) is at least one except at \(2^1\).
Thus the degree bound \(\varphi(a)\le2p\) implies \(a\le8p^2\), including order one.
The total number of possible points is \(O(k^4)\).
At each such point \(F\) is nonzero and the central monomial of the even grade belongs to the symmetric span, so some coordinate has nonzero evaluation coefficient.
Fixing the others excludes at most one increment in that coordinate.
The union of the excluded sets occupies a fraction at most \(O(k^4)/(k^6+1)<1\) for large \(k\), without requiring distinct coefficient vectors to give distinct polynomials.

### Root count, gap normalization and exterior size

The analytic logarithm of \(Q^kD\) with real value at zero is real along the whole real segment by positivity there.
Consequently the endpoint phases on the upper semicircle are \(0\) and \(-(p-1)\pi\).
On the circle the argument derivative of \(Q^*/Q\) equals \(n-2(d/du)\arg Q(e^{iu})=n\rho_Q(e^{iu})\), by differentiating each disk factor with its multiplicity.
Since \(p-1=(kn+b)/2\), this gives (8) with the negative sign and the term \(-b/2\).
The derivative of the argument of \(D\) is uniformly bounded and the continuous density has positive minimum for fixed \(Q\).
Thus the negative phase derivative is bounded above and below by positive multiples of \(k\).
The normalized \(U\) contributes the cosine exactly, while \(V\) and (7) cost \(O((q^{-k}+k^7)/L)=O(k^{-2})\) in (9).

Reciprocity makes the normalized expression real, so the \(p\) successive phase marks give \(p-1\) sign changes on the upper semicircle.
Strict decrease of \(2\cos u\) gives distinct trace roots in \((-2,2)\).
The initial negative sign and monicity give another root above two, exhausting the degree and proving simplicity.
The lifted roots therefore have exactly the indicated configuration.
In a monic integral factorization the constant terms have modulus one, so the off-circle pair stays together.
Every remaining nonconstant factor would have only circle roots and hence a torsion zero by Kronecker's criterion, contradicting the choice of increments.

The continuous logarithm returns to its initial value, so \(Q^kD\) has zero winding and the full turn contains \(2p-2\) phase intervals.
Each interval contains exactly one circle zero by the same sign test and the total root count.
The simple cosine zero in each interval gives midpoint error \(O(k^{-2})\) in phase uniformly, including the two intervals adjacent across the cut.
For successive arguments \(a<b'\), the mean value theorem gives some \(u_*\in(a,b')\) with
\[
 \pi+O(k^{-2})=(b'-a)\big(kn\rho_Q(e^{iu_*})/2+O(1)\big).
\]
Thus \(b'-a=O(1/k)\), and uniform continuity and the positive minimum allow replacement of the density by its value at \(a\) with relative error \(o(1)\).
Since \(2p-2=kn+b\), this is precisely (5).

The circle bound \(|P|\le C L|Q|^k\) and integrability of the logarithm give \(\log\tau\le k\log q+\log L+O(1)\).
The reflected term in \(U\) starts at degree at least two, so its linear coefficient vanishes and \([X]U=q^k\).
In \(V\) only the first summand contributes to that coefficient, giving \(F'(0)+kQ'(0)/Q(0)\).
The quotient \((P-P_0)/(X Q^k)\) is holomorphic across zero since the constant terms agree, and (7) bounds its value there by \(O(k^7)\).
Thus \(|[X]P|\ge Lq^k/2\) eventually.
By reciprocity and the root sum, \(\tau\ge Lq^k/2-(2p-1)\), which gives the third relation of (4) since \(q\ge2\) and \(m(Q)=\log q\).
For a fixed residue prime its effect in (7) can be absorbed by increasing the threshold in these size bounds.

### The two limits and the prescribed residue

With \(F,Q,\lambda,m_1\) fixed, \(W(P)=k(n+d\,m(Q)/\lambda)/2+O(\log k)\) and the numerator is \(S\).
This gives (10) uniformly in the generator and eventually \(p\ge\lceil\sqrt S\rceil\).
Given \(0<\delta<B\), v229 (2) supplies a fixed irreducible expanding \(Q\) with score above \(\delta\).
The maximum defining \(A(Q)\) dominates its log resultant, so \(I(z)/S\le1/\delta\) eventually for every permitted \(z\).
Taking \(\delta\uparrow B\) after this estimate proves (3) with the earlier lower bound.
Taking \(z=l^e\) gives unbounded \(S=eh\log l\) and yields the lower bound in the first degree tail in (1), also with this prime power restriction.
These choices prescribe the residue at each constructed degree without asserting that all large degrees occur.

For \(a=p-h>h\) sufficiently large, \(Y^{l^a}-Y\) has derivative \(-1\), and its roots are a field closed under inversion of nonzero elements as well as addition and multiplication.
The proper divisor bound \(\sum_{1\le s\le a/2}l^s<l^a\) leaves a full orbit because every orbit length divides \(a\).
The orbit polynomial is fixed by Frobenius, and any polynomial over the base field that vanishes on one member vanishes on the whole orbit.
This gives a separable irreducible \(D'\) of degree \(a\) coprime to \(\bar f\).
The discriminant condition makes \(\bar f\) squarefree, as required for their product.

### Prime generators and the use in v236

I checked the ray quotient, arithmetic Frobenius convention and ray class field statement in Milne, version 4.03, Chapter V, printed pages 148–149, 156 and 158, and the counting asymptotic in Kadiri and Wong, arXiv:2105.14181v2, page 1.
For the fixed field \(H\), the modulus includes every real place and \(a=1\) or \(m-1\) is positive and prime to the finite part.
The Artin isomorphism specifies a single element of a fixed abelian group \(G\).
The counting theorem over \(H\) gives a difference asymptotic to \(X/(\#G\log X)\), since \(\operatorname{Li}(2X)-\operatorname{Li}(X)\sim X/\log X\) and each remainder is \(o(X/\log X)\).
The finitely many primes at the modulus disappear eventually.
A norm at either endpoint accounts for at most \(r\) ideals, and each higher residue degree forces the underlying prime to be at most \(\sqrt{2X}\).
The degree sum bounds their number by \(r\sqrt{2X}\) and bounds the remaining multiplicity per rational prime by \(r\).
This leaves the claimed number of distinct rational primes for every sufficiently large \(X\).

Equality of ray classes gives the fractional principal quotient \((x)\) with the indicated signs and local congruences.
The ideal \((ax)\) is integral, so \(z=ax\) is integral and \(z-c\in m\mathcal O_H\) by the valuations at every prime dividing \(m\).
The additive index annihilates \(\mathcal O_H/O'\), hence \(z-c\in4M O'\).
The field norm is positive by the real signs and the squared complex moduli, equals the degree-one prime norm and is \(c^r\bmod m\) by the integral multiplication matrix.
Taking \(H=K_0\) and \(c=1\) gives the progression for every \(m_0\).
Using one \(Q\) for the chosen \(\delta\), (10) holds simultaneously for those generators at large \(X\), past any fixed degree threshold.
This proves the remaining count and equality in (1).

In v236 the original field has even degree \(d\), so \(c=-1\) gives norm \(1\bmod M\) and a positive generator congruent to \(3\bmod4O\).
These are the hypotheses at \(p_0=2\) of its prescription.
Its unit choice, interpolation and rounding are uniform in the generator after the expanding \(Q\) is fixed, and the residue \(X^N+2\bmod4\) gives Eisenstein irreducibility.
Since \(B\ge\lambda\), the required choice has \(A(Q)\ge R(Q)>\lambda n/2+d\,m(Q)/2>m(Q)\) in the notation of v236.
There \(S=kA(Q)+O(\log k)\) and \(m(Z)=k m(Q)+O(\log k)\), giving the strict size comparison and the requested score eventually.
The positive unit has norm one.
After removing the finite discriminant exceptions, multiplication by \(Z(\alpha)\) has prime determinant on the power order and hence cokernel of that prime order.
For determinant \(p'\) this cokernel is killed by \(p'\), so \(\mathbb F_{p'}[X]/(\bar F,\bar Z)\) has dimension one.
The gcd is therefore linear, and distinct reduced roots of \(F\) preclude a prime ideal common to two conjugate values since their full product is \(p'\).
The ray class argument supplies the count without any prime-element estimate in boxes or any assumption on the initial embedding sizes.

### Strict records and the order of the limits

The strict-record reduction starts with all integer polynomials, since \(M\le2\) bounds every coefficient in bounded degree and the constant two is available.
Failure of the gap would force strict decreases to zero in the logarithmic minima.
Below \(\log2\), minimality and additivity give a monic irreducible polynomial up to sign, with no removable zero root and constant coefficient of modulus one.
Smyth's strict threshold gives reciprocity eventually.
A power degree drop to a proper subfield would give a lower-degree unit by relative norm with positive total logarithm at most the original one, since conjugates above each subfield embedding have equal moduli.
This contradicts strict decrease even at equality.
Consequently the first dyadic entry has the full degree, all further powers preserve it, \(1\le m(F)<2\) and \(j\to\infty\).

The squared maximum charge per copy at \(\lambda=1\) dominates the product in v229 (8), so \(T_1(F)\ge B_1(F)\ge\sqrt{(j+1)\log 2/(6+\log 2)}\).
Since the lower tail bound \(T_1(F)/4\) of v226 exceeds \(T_1(F)/5\), one may choose \(Q_0\) with score above the latter threshold and \(n_0\ge jd\).
Its density uses the same roots after conjugate pairing, and \(A(Q_0)\) dominates the log resultant.
For \(v=\lceil j^{1/4}n_0\rceil\), the ratio \(v/d\) tends to infinity, so \(d\log a_0/v=3/2+o(1)\).
The added factor has equally spaced reversed roots of radius \(a_0^{-1/v}\).
Averaging the two-sided Poisson series leaves absolute error at most \(2\sum_{s\ge1}a_0^{-s}=2/(a_0-1)\).
The original factor has weight \(n_0/n=O(j^{-1/4})\), giving the asserted uniform density error and preserving the strict interval for \(d\,m(Q)/n\) by weighted averaging.

The maximizing side is common to both factors at each root of \(F\), with ties on the circle, so \(A\) adds and the second contribution is positive.
Since \(n+d\,m(Q)<3n\) and \(n/n_0\le 2+j^{1/4}\), the lower bound in (10) is at least \(T_1(F)/(15(2+j^{1/4}))\).
For each fixed record and this \(Q\), (4) puts the first ratio in (11) inside the open interval eventually, while (10) retains at least half the lower bound.
Taking the error in (5) below \(j^{-1/4}\) and dividing by the density, eventually at least \(1/2\), proves the last estimate in (11) with absolute constants.
Both choices of generators allow unbounded \(S\) at this stage, even when the fixed prime is chosen separately for each record.
The inner thresholds may vary with all fixed data.
A uniform score bound on either family would contradict this consequence of gap failure.
The auxiliary exterior roots grow at fixed \(F\), and neither alternative of the unrestricted Task follows here.

### Evidence limits

The predecision texts of C147 v226, v229, v232, v233 and v236 match the respective digests in R2040, R2046, R2050, R2051 and R2055.
I reused the unchanged annular and expanding comparisons and the record estimates at their reviewed scope.
In particular the realization input in v226 and v229 gives eventual containment of complete conjugate sets in fixed neighborhoods avoiding the zeros of \(F\), with \(F\) fixed before the degree limit.
I checked the trace, disk, interpolation, rounding and generator arguments at the interfaces used here, including the changes to reducible comparison polynomials and the reciprocal subspace.
The pullback criterion discussed in R2050, the higher prime-power scalar action questioned in R2011 and the broader analytic derivation discussed in R2055 are outside these uses.
I accepted the external statements at the indicated source scopes without a new audit of their proofs.
I did not undertake formal verification or a completion review.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Individual contract](../../tasks/Yin_T_G0001_v1.md#contract) | Total logarithm, unrestricted alternatives and separate review obligations. |
| [Finding](#finding) | [Resumption](../../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) | Scope of the individual assignment concerning records and multiples. |
| [Finding](#finding) | [Joint contract](../../tasks/Yin_T_G0002_v1.md#contract) | All nonzero integer polynomials, including content, multiplicities and leading coefficients, without degree normalization. |
| [Finding](#finding) | [Origin](../../claims/Yin_C_G0147_v238.md#origin) | Opening assertions, comparisons with earlier constructions and the role of ray classes. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0147_v238.md#statement) | Entire theorem, field and order, reciprocal input, price, one-norm and both charges. |
| [Finding](#finding) | [Salem tests](../../claims/Yin_C_G0147_v238.md#salem) | Exact class, both limits in (1), progression and prime count, all conditions of (2)–(3), residue freedom and squarefreeness. |
| [Finding](#finding) | [Spacing](../../claims/Yin_C_G0147_v238.md#spacing) | Arbitrary fixed expanding comparison, multiplicities, constants of (4) and cyclic uniformity of (5). |
| [Finding](#finding) | [Norms and balancing](../../claims/Yin_C_G0147_v238.md#proof) | Squared resultant, degree tails, infimum, positivity, scale and weighted unit calculation in (6). |
| [Finding](#finding) | [Interpolation](../../claims/Yin_C_G0147_v238.md#interpolation) | Every prescribed value and sign, uniform bounds, fixed shift, end coefficients and reflection. |
| [Finding](#finding) | [Rounding](../../claims/Yin_C_G0147_v238.md#kernel) | Integral representative, reciprocal quotient, span, congruences, perturbation in (7) and exclusion of every torsion order. |
| [Finding](#finding) | [Angles](../../claims/Yin_C_G0147_v238.md#angles) | Phase and signs in (8)–(9), root count, irreducibility, all gaps and both exterior size bounds. |
| [Finding](#finding) | [Cost](../../claims/Yin_C_G0147_v238.md#cost) | Limit (10), choice of comparison, quantifiers in (1) and (3), prime powers and the finite field construction. |
| [Finding](#finding) | [Prime supply](../../claims/Yin_C_G0147_v238.md#prime) | Both signs, the fixed ray class, degree-one sieve, interval count, order congruences and the entire application to v236. |
| [Finding](#finding) | [Records](../../claims/Yin_C_G0147_v238.md#records) | Conditional reduction, annular choice, added factor, absolute constants in (11), order of limits and unproved sufficient bound. |
| [Finding](#finding) | [C147 v229 statement](../../claims/Yin_C_G0147_v229.md#statement) | Costs, score normalization, bounds by the two-row cost and the expanding limit in (1)–(2) for all positive prices. |
| [Finding](#finding) | [C147 v229 upper bounds](../../claims/Yin_C_G0147_v229.md#upper) | Unrestricted irreducible degree tail after fixing the multiple, and individual nonreciprocal bound in v236. |
| [Finding](#finding) | [C147 v229 realization](../../claims/Yin_C_G0147_v229.md#source) | Two exterior circles, all integer tests, eventual containment and successive limits behind the expanding comparison. |
| [Finding](#finding) | [C147 v229 records](../../claims/Yin_C_G0147_v229.md#records) | First dyadic crossing and product bound (8) for every multiple. |
| [Finding](#finding) | [Cost decision](../../claims/Yin_C_G0147_v229.md#decision-one-multiple-and-all-resultants) | Selection of the earlier cost theorem and record inequality. |
| [Finding](#finding) | [R2046](Yin_R_G2046_v1.md#finding) | Independent coverage of v229 (2), its unrestricted upper estimate, expanding realization and (8). |
| [Finding](#finding) | [C147 v226 statement](../../claims/Yin_C_G0147_v226.md#statement) | Record hypotheses, strict annulus, density convention, unbounded degrees and lower constant in (1)–(2). |
| [Finding](#finding) | [C147 v226 radial movement](../../claims/Yin_C_G0147_v226.md#realization) | Fixed-field radial estimate and admissible probability for the annular lower bound. |
| [Finding](#finding) | [C147 v226 realization](../../claims/Yin_C_G0147_v226.md#source) | Complete orbits in bands avoiding the zeros of the fixed input. |
| [Finding](#finding) | [C147 v226 limiting comparison](../../claims/Yin_C_G0147_v226.md#competitors) | Uniform density control and limiting lower bound before the record varies. |
| [Finding](#finding) | [C147 v226 records](../../claims/Yin_C_G0147_v226.md#records) | Inverse pairing, measure interval and preservation of all power degrees. |
| [Finding](#finding) | [Annulus decision](../../claims/Yin_C_G0147_v226.md#decision-annular-resultants-and-avoidance) | Selection of the annular comparison only, independent of the proposed avoidance hypothesis. |
| [Finding](#finding) | [R2040](Yin_R_G2040_v1.md#finding) | Independent annular realization, density bounds and record hypotheses for v226. |
| [Finding](#finding) | [C147 v232 interval tests](../../claims/Yin_C_G0147_v232.md#statement) | Earlier real interval class and its leading coefficient charge for comparison. |
| [Finding](#finding) | [C147 v232 sequence](../../claims/Yin_C_G0147_v232.md#sequence) | Growth of the earlier leading coefficients, for provenance only. |
| [Finding](#finding) | [C147 v232 substitution](../../claims/Yin_C_G0147_v232.md#proof) | Trace field, integral triangular transformation and resultant square, checked for the present lift. |
| [Finding](#finding) | [C147 v232 derivative](../../claims/Yin_C_G0147_v232.md#fibers) | Angular derivative of each disk factor only, extended here by multiplicity. |
| [Finding](#finding) | [R2050](Yin_R_G2050_v1.md#finding) | Earlier independent trace and angular calculations, excluding the geometric pullback argument. |
| [Finding](#finding) | [C147 v233 kernel](../../claims/Yin_C_G0147_v233.md#rounding) | Independence by reduction, shifts and real rounding, checked here with symmetry and additional increments. |
| [Finding](#finding) | [R2051](Yin_R_G2051_v1.md#finding) | Independent coverage of the original unsymmetrized span and rounding only. |
| [Finding](#finding) | [C147 v236 assumptions](../../claims/Yin_C_G0147_v236.md#statement) | Original reciprocal field, power order and positive price. |
| [Finding](#finding) | [C147 v236 prime test](../../claims/Yin_C_G0147_v236.md#tests) | Precise simultaneous conditions of the second supremum and prime count. |
| [Finding](#finding) | [C147 v236 prescription](../../claims/Yin_C_G0147_v236.md#prescription) | Positive generator congruent to three modulo four for the auxiliary prime two. |
| [Finding](#finding) | [C147 v236 balancing](../../claims/Yin_C_G0147_v236.md#proof) | Reversal comparison, unit lattice, fixed scales and independence from the generator shape. |
| [Finding](#finding) | [C147 v236 interpolation](../../claims/Yin_C_G0147_v236.md#interpolation) | Exponential interpolation and correction, including the original exterior correction for v236. |
| [Finding](#finding) | [C147 v236 rounding](../../claims/Yin_C_G0147_v236.md#rounding) | Uniform prescribed value, expansion, Eisenstein residue, size and score asymptotics. |
| [Finding](#finding) | [C147 v236 final reduction](../../claims/Yin_C_G0147_v236.md#prime) | Choice above both thresholds, signed norm, prime determinant, gcd and pairwise coprimality after the generator count. |
| [Finding](#finding) | [Generator decision](../../claims/Yin_C_G0147_v236.md#decision-two-prime-restrictions) | Earlier selected construction and separation of the original prime-element input. |
| [Finding](#finding) | [R2055](Yin_R_G2055_v1.md#finding) | Independent checks of the unchanged generator and final reduction steps, without reuse of the box estimate. |
| [Finding](#finding) | [C904 v269](../../claims/Yin_C_G0904_v269.md#arbitrary-jets) | Earlier single-pair irreducibility argument as provenance only. |
| [Finding](#finding) | [R1459](Yin_R_G1459_v1.md#finding) | Earlier Kronecker step only, with the present torsion exclusion checked separately. |
| [Finding](#finding) | [C933 v67 number fields](../../claims/Yin_C_G0933_v67.md#sources) | Sutherland, Lectures 3, 5 and 6, for maximal-order ideals, degree sums, residue degrees and absolute principal norms. |
| [Finding](#finding) | [R2011](Yin_R_G2011_v1.md#finding) | Independent source check of those ideal facts, excluding scalar lifts on higher prime-power quotients. |
| [Finding](#finding) | [C933 v81 index](../../claims/Yin_C_G0933_v81.md#reduction) | Absolute determinant of multiplication on the preserved full lattice in the v236 reduction. |
| [Finding](#finding) | [R2027](Yin_R_G2027_v1.md#finding) | Independent check of the full-lattice index calculation only. |
| [Finding](#finding) | [C933 v35](../../claims/Yin_C_G0933_v35.md#records) | Strict minima over the full domain, irreducibility, reciprocity and relative norm descent. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | Independent record reduction including the equality case of descent. |
| [Finding](#finding) | [C147 v225 tower](../../claims/Yin_C_G0147_v225.md#tower) | Prime two, all power degrees fixed, coefficient six for the inequality used in v229 (8). |
| [Finding](#finding) | [C147 v225 determinant](../../claims/Yin_C_G0147_v225.md#proof) | Signed multiplicities after cancellation and both bounds giving the tower inequality. |
| [Finding](#finding) | [R2033](Yin_R_G2033_v1.md#finding) | Independent coverage of the tower estimate in the product obstruction. |
| [Finding](#finding) | [Den09](../literature/Den09/Yin_U001.md#mahler-measure) | Recorded Jensen formula, boundary integrability, leading term and all multiplicities. |
| [Finding](#finding) | [JT26](../literature/JT26/Yin_U001.md#polynomial-conventions) | Monic root product and resultant orientation in the trace and field norm identities. |
| [Finding](#finding) | [Con26](../literature/Con26/Yin_U002.md#con26-u002) | Weighted logarithmic lattice of a full order in every signature, including zero rank. |
| [Finding](#finding) | [Bel17](../literature/Bel17/Yin_U001.md#bel17-u001) | Characteristic-zero cyclotomic minimal degree at every positive order, using the recorded irreducibility statement. |
| [Finding](#finding) | [Smy08](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Kronecker criterion for a monic integral factor on the circle, with products and multiplicities allowed. |
| [Finding](#finding) | [Con26d](../literature/Con26d/Yin_U001.md#con26d-u001) | Monic rational factors and the monic Eisenstein criterion for the application to v236. |
| [Finding](#finding) | [Mil96](../literature/Mil96/Yin_U003.md#mil96-u003) | Marked real signs, local congruences, principal quotient and Artin isomorphism at statement scope. |
| [Finding](#finding) | [Milne modulus](../../literature/pdf/Mil96--v4.03.pdf#page=157) | Version 4.03, Chapter V, printed pages 148–149, fractional ideals and modulus. |
| [Finding](#finding) | [Milne ray quotient](../../literature/pdf/Mil96--v4.03.pdf#page=158) | Printed page 149, exact local valuations, signs and quotient giving the generator. |
| [Finding](#finding) | [Milne Frobenius](../../literature/pdf/Mil96--v4.03.pdf#page=165) | Printed page 156, arithmetic Frobenius at unramified primes. |
| [Finding](#finding) | [Milne ray class field](../../literature/pdf/Mil96--v4.03.pdf#page=167) | Printed page 158, Theorems 3.5–3.6 and the ensuing ray class field identification, statement only. |
| [Finding](#finding) | [KW22](../literature/KW22/Yin_U001.md#kw22-u001) | Counting form of Chebotarev over a number field for a fixed finite Galois extension. |
| [Finding](#finding) | [Kadiri and Wong](../../literature/pdf/KW22--arxiv-v2.pdf#page=1) | Preprint v2, Section 1 first display, prime ideals by absolute norm and the logarithmic integral main term, statement only. |
| [Finding](#finding) | [OS23](../literature/OS23/readme.md#realization) | Recorded v2 Definition 1.1 and Theorem 1.2 through v226 and v229 only, with eventual containment as well as weak convergence. |
| [Finding](#finding) | [Smy71](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Recorded strict multiplicative threshold for the original record, excluding zero and one. |
| [Finding](#finding) | [Smy71 scope](../literature/Smy71/Yin_U001.md#smy71-assessment-and-use) | The coefficient endpoint qualification does not affect the threshold theorem. |
