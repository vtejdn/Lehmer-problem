---
author: Yin
---

# Independent review of the Salem trace contacts and order index in C147 v248

## Finding

At 2026-12-20T19:43 UTC I found the full argument of [C147 v248](../../claims/Yin_C_G0147_v248.md#statement) supported at its stated scope.
I found no mathematical gap or unresolved source issue affecting (1)–(21).
For every fixed admissible \(F\), the construction gives (1)–(4) simultaneously for every sufficiently large prime and then every sufficiently large exponent at that prime.
The alternative (5)–(6) applies to sufficiently late first dyadic entries of a shrinking sequence of strict records, conditional on such a sequence.
The auxiliary measures grow at fixed input.
Neither a uniform positive lower bound nor arbitrarily small positive total logarithmic measures for the unrestricted Task follow here.
This is an independent review of a key step, with no Claim assessment or Task completion decision.

I reviewed for Sheng Yin as a separate Codex agent in an isolated context outside proof development and repair.
I verified the supplied working file through line 564 before any decision append, with SHA-256 `FDD77C11D69ABCD2974A3ECDCDA53794DC8889EDD913DCAA1C5F1930108A8FD2`.
I received the fixed input, Task requirements and review instructions without proposer discussion or defenses.
I formed my initial findings from the candidate and the necessary mathematical bodies before consulting earlier conclusions.
I then compared the applicable source passages, decisions, findings, relationships and bindings with the uses below.

### Trace values and local distances

Inversion on the roots of \(F\) has no fixed point and induces a nonidentity automorphism fixing \(\theta\).
Since \(\alpha\) satisfies \(X^2-\theta X+1=0\), this gives \([\mathbb Q(\alpha):\mathbb Q(\theta)]=2\), so \(f\) has degree \(h\) and \(O_0\) is a full order.
The recurrence for \(X^i+X^{-i}\) gives a monic triangular change of basis for \(i\ge1\) with the constant handled separately, valid also modulo two.
The degree and total measure of a multiple of \(F^a\) give the two lower bounds for \(B\), and \(G=F\) gives finiteness.
The square of the absolute trace resultant is the absolute resultant of \(F,P\), by cancellation of the monomials at inverse pairs.
Thus \(2W=2p+d\,m(P)\) agrees with the degree tail in v238 at price one, where the best limiting score is \(B\).
The unit in (1) has absolute norm one, so the trace numerator is \(hu\).

The power basis gives coefficientwise divisibility of \(C_0\) by \(\ell^e\), and \(C_0/\ell^e\) evaluates to a unit in each indicated residue class.
In (8) the reduction of \(S\) is one modulo \(\bar f\), so each simple root of \(\bar f\) has multiplicity exactly \(r+1\) in \(\bar g\).
Reduction of the monic factorization counts the roots with multiplicities even when the reductions do not belong to the prime field.
In a given class \(v_\ell(f(y))=w\), since all other linear factors are units.
The intermediate terms indexed by \(2\le s\le r\) have valuations at least \(E+1+sw>E+w\).
At \(w=e/(r+1)\) the middle valuation \(E+w\) is strictly below \(e\), excluding the tie between the outer terms.
The remaining ties give \(E/r\) and \(e-E\).
If \(m\) roots have the larger valuation, then \(m(e-E)+(r+1-m)E/r=e\) by evaluation at \(\theta_i\), forcing \(m=1\).

At the deeper root \(r(e-E)>E\) leaves only \(f'C_1\) at valuation \(E\) in the derivative.
At a shallower root \(e-w>E\), so dividing by \(f(y)\) gives the substitution for \(f(y)^r S(y)\) modulo terms of valuation greater than \(E\).
The differentiated terms containing \(C_0'\), \(fC_1'\), the intermediate coefficients or \(f^{r+1}S'\) all have valuation greater than \(E\).
The surviving expression agrees with \(-r f'(y)C_1(y)\) to that precision and has valuation \(E\), even if \(\ell\mid r+1\).
Thus the \(r\) internal differences from each root have total valuation \(E\) and each has valuation at least \(E/r\), forcing equality throughout.
The other classes have distinct reductions from this one, and roots outside all classes have unit differences from every trace node.
Summing the derivative valuations gives the first bound of (3).

For a split prime, conjugation over \(\mathbb Q_\ell\) preserves the valuation and fixes the trace node, hence fixes the unique deeper root.
For a shallower root \(y\) the powers \((y-\theta_i)^j\) with \(0\le j<r\) have pairwise distinct valuations modulo one because \(E\) is odd and \(r\) is a power of two.
Any linear combination over \(\mathbb Q_\ell\) with a nonzero coefficient has a unique term of least valuation, so the degree is at least \(r\), and the class contains just \(r\) possible conjugates of this valuation.
Chebotarev for the identity class in the fixed splitting field leaves infinitely many primes after the finite exclusions, also when the field is rational.

### The two discriminants

At an embedding outside all prescribed classes, (8) gives \(v_\ell(S(y))\ge E\) because \(f(y)\) is a unit.
Inside a class the factor \(f(y)^j\) covers the entire denominator of (9).
The symmetric product over the \(p\) embeddings consequently has coefficients in \(\mathbb Z[1/\ell]\) integral at \(\ell\), proving integrality without any assumption on the index.
Here and in taking the trace discriminant I used the irreducibility established by the subsequent sign and torsion argument, which is independent of the local conclusions.

The degrees \(s+jh+i\) fill precisely \(s,\ldots,p-1\), including the case \(s=0\).
Monicity makes the change from the power basis unimodular.
The sum of the residues of \(jE\) modulo \(r\) for \(0\le j\le r\) is \(r(r-1)/2\), with zero counted twice.
The displayed enlargement therefore has index \(\ell^{h((r+1)E-(r-1))/2}\) over the power order and lies in the maximal order.
It need only be an additive lattice.
The trace determinant changes by \(I_g^2\) and the maximal order has nonzero integral discriminant, giving the middle inequality of (4).

The cross resultant of two lifted quadratics is \((y-y')^2\) because the two reciprocal roots have product one.
The individual discriminants give the endpoint factor in absolute value, a nonzero integer.
Applying the polynomial discriminant bound in degree \(2p\) and halving its logarithm gives (10), since \(4ph\log\tau\le W^2\).
The residual normalized term is at most \(h\log(2p)/p=o(1)\) at fixed \(F\), uniformly in \(\tau\).
Under (1) and the stated distances with \(E>e/2\), the within-class contribution alone exceeds \(h(r+1)u/2\).
Combining this with \(W<2hu/B\) gives \(r\le(4+o(1))u/B^2\) in the asserted degree limit.

### Constructing the polynomial and prescribing its remainders

The disk factor comparison puts the maximum at \(Q\) inside and \(Q^*\) outside, with equal moduli on the circle, counting multiplicities even for reducible \(Q\).
Neither vanishes at a root of \(F\), which has both interior and exterior roots.
The strict gain outside and the nonzero integer resultant give \(A>0\), and \(-\sum_i\log|\beta_i|=m(F)\) gives (11).
Increasing \(a\) to the exact multiplicity and removing monomial factors preserve the charge bounds.
The nonzero constant term gives \(\deg U=\deg G\), and \(F\nmid H\) gives \(V(\theta_i)\ne0\) at every node.
The degree and logarithmic supremum of \(U\) per copy of \(f\) are at most \(2hB\) and \(2B\).
The remaining exponent below \(2a\) costs a fixed factor in (12).
The determinant of multiplication by \(V(\theta)\) is the nonzero resultant with \(f\).
Excluding the prime divisors of \(2\operatorname{disc}(f)\operatorname{Res}(f,V)\) therefore suffices for all precisions.

The rounding in \(b\) costs less than four beyond the fixed offset.
By (13) the available quantity for \(kA/d+10\log k\) is at least \(3u/5-O(1)\).
Comparison with \(k+4\) bounds the unused amount by \(4A/d+10\log(1+4/k)\), proving \(k\asymp u\), \(b=O(k)\) and the first line of (14).
The largest admissible odd \(E\) loses less than \(3\log\ell\) from \(kA/d\) in \(E\log\ell\), giving the second line at fixed prime.
Since \(k\) and \(b\) are multiples of four, \(p\) is odd.

The target logarithms sum to \(h\log L+k(A-nm(F))/2+(p-1)m(F)=hu\).
The unit lattice of the actual order counts complex pairs twice, and positivity at real places and reduction to one modulo two impose finite index.
The bounded errors are independent of \(b,k,r\), also for a zero-dimensional logarithmic hyperplane.
Both \(p-1\) and \(k\) are even, giving positive real data, while each circle pair has a real trace value and takes conjugate half prescriptions.
The fixed exterior factor is positive on the real segment and has no zero on the closed disk.
After its removal, bounded conjugation-compatible logarithms at the fixed nodes including zero yield a uniformly bounded interpolant.
The exponential tail times the fixed interpolation norm can be made smaller than half the uniform lower bound for the exponential, so exact correction preserves the required lower bound.
This justifies both the interpolation and the derivative control for growing \(b\).

In (15) the first summand supplies both unit end coefficients and the second has neither.
The reversed term vanishes at each interior node and the two terms agree after normalization at each circle node.
The initial congruence for \(g_0\) is compatible with the value because \(-\ell^e(\epsilon-1)\in2O_0\), and the fixed torsion product fits the degree eventually, including \(C=1\).
Removing \(2XF\) from the difference leaves grade \(2p-2-d=kn+b-d\).
Coprimality with \(Q^*\) permits successive cancellation modulo \(Q\), so the \(n(k+1)\) terms with \(j<n\) span through degree \(n(k+1)-1\).
Shifts through \(b-d-n+1\) cover the remaining degrees, and adding reversals maps onto the symmetric subspace.
Rounding preserves the end coefficients, exact values and trace congruence, with \(O(k^2)\) errors of size \(O_F(|Q|^k)\) on the circle.

For (17) the product of the \(W_i\) is \(\exp(kA/2)\), precisely cancelled by \(\exp(-hkA/d)\).
The scaled widths therefore have the power lattice covolume, including both members of each complex pair.
The arbitrary-translate estimate in v227 applies to the monic irreducible \(f\), including degree one.
Multiplication by \(\ell^{E+1}\le\exp(kA/d)\) restores the required residue while keeping every evaluation \(O_F(W_i)\).
The interior interpolation data for \(D_2\) are then bounded by a constant times \(|\beta_i|^{b_2/2}\).
The exterior zeros and circle halves again give exact values, and \(kn+d-1\le2p_0\) permits the reversal.
This time the quotient by \(F\) has grade \(kn+b_2-d\) and only \(O(k)\) terms suffice since \(b_2\) is fixed.
Thus the bound is independent of the residue and applies afresh at every step.

Modulo \(f^{t+1}\) the correction at step \(t\) changes just the coefficient at \(f^t\) by the class of \(2V^iT\) modulo \(f\).
The multiplier is invertible modulo \(\ell^{E+1}O_0\) and the power basis gives exactly (7) coefficientwise, with all earlier blocks unchanged over the integers.
The degree margins for these corrections and the last variation are at least \(hD+(b_0-b_2+2)/2\) and \((b_0+2)/2\), respectively.
The variation is divisible by \(2f^{r+2}\) over the integers, so it leaves every prescription intact.

At a torsion trace where the coefficient of \(j_0\) vanishes, \(U\) must vanish since \(Q\) is expanding and \(f\) has no torsion trace.
The monic minimal polynomial of that trace divides \(C\) and retains positive degree modulo two, excluding a zero of a polynomial congruent to one there.
Every other torsion point forbids at most one parameter.
Only the factor at \(2^1\) can lower \(\varphi(m)^2/m\) below one, giving \(m\le8p^2\) and \(O(k^4)\) points against \(k^5+1\) choices.
The \(O(k^2)\) initial errors, \(O(k)\) corrections each costing at most \(O(k)\exp(H_0(r+1))\) and final \(O(k^5)\exp(H_0(r+2))\) variation are measured in units of \(|Q|^k\).
The slack \(10\log k\) in \(\log L\) gives (18).

### Root count, gaps and exterior size

The analytic logarithm of \(Q^kD_1\) is real on the real segment, and \(Q^kD_1\) has zero winding on a full turn.
The argument derivative of \(Q^*/Q\) is \(n-2(d/dv)\arg Q(e^{iv})=n\rho_Q(e^{iv})\).
Subtracting \(p-1=(kn+b)/2\) in the phase leaves \(-(kn\rho_Q+b)/2+O(1)\), with bounded error from \(D_1\).
The positive minimum of \(\rho_Q\) at fixed \(Q\) gives strict decrease from zero to \(-(p-1)\pi\) on the upper semicircle.
The reflected pair yields \(-\cos\psi\) after normalization, with uniform errors \(O(k^{-5})\) from (18) and \(O(q^{-k}/L)\) from the term containing \(F\).
The alternating signs at the \(p\) marks on the upper semicircle give \(p-1\) distinct roots in \((-2,2)\) because \(2\cos v\) decreases there.
Monicity and \(g(2)<0\) give the last root above two and exhaust the degree with all roots simple.
Unit constant terms keep the real inverse pair in one irreducible factor, and Kronecker would make any remaining factor torsion.
Thus \(P\) is irreducible, and a factorization of \(g\) would lift to one of \(P\).

Each of the \(2p-2\) phase intervals contains one circle root within \(O(k^{-5})\) in phase of its midpoint.
This also gives phase separation \(\pi+O(k^{-5})\) across the cut.
The angle difference is \(O(1/k)\), so uniform continuity at fixed \(Q\) allows the derivative to be evaluated at the left endpoint with relative error \(o(1)\).
This gives (19) with \(b\) retained in both places since \(2p-2=kn+b\).
Integrating the circle bound gives the upper estimate in (20), including the integrable logarithms at circle zeros.
For the lower bound \(b>\deg D_1\) prevents a reflected linear term, and the first line of (15) contributes \(F'(0)+kQ'(0)/Q(0)\).
The equal constant coefficients make \((P-P_0)/(XQ^k)\) holomorphic on the closed disk and (18) bounds its value at zero.
Thus \(|[X]P|\ge Lq^k/2\) eventually, whereas reciprocity bounds it by \(\tau+2p-1\).
Since \(p=O(k)\) and \(q\ge2\), this gives the other side of (20).

### Scores and order of limits

Adding \(p/h=(kn+b+2)/d\) to (20) gives the first line of (21), and \(kw/d=(kA/d)/R\) gives the second.
The expanding degree tail of v229 allows a fixed \(Q\) with ordinary score above \(10B/11\), hence \(1/R<11/(10B)\).
Taking the largest power of two below or equal to the stated cutoff gives a strict lower bound of half that cutoff.
Since \(Dm(F)+H_0\le5B^2\), the main choice costs at most \(5u/16+O_F(1)<2u/5\) eventually and gives \(E/e\ge11/16-o(1)\).
In both choices \(r\asymp u\) at fixed inputs, so \(e-E\) grows proportionally to \(e\) while \(E/r\) stays bounded.
The upper coefficient \(11/10+5/16=113/80<3/2\) in \(W/h\) gives \(J>B/2\).
Using \(E-1\ge3e/5\) in (3) gives the lower fraction \(3\cdot4/(5\cdot32\cdot9)=1/120>1/128\).

On the shrinking sequence the first crossing has \(1\le m(F)<2\), preserves all power degrees and eventually satisfies the reciprocal hypotheses of v226.
The squared maximum charge dominates the product in v229 (8), so \(B^2\ge(j+1)\log 2/(6+\log 2)\).
The annular degree tail is at least \(T_1(F)/4\) with \(T_1(F)\ge B\), so the smaller threshold \(B/5\) is available at arbitrarily large degrees.
Conjugate pairing identifies the two Poisson densities, and the maximum defining \(A\) dominates the ordinary logarithmic resultant.

Here \(v/d\ge B^{3/2}\), making the rounding error in \(d\log a_0/v\) exponentially small in \(B^{3/2}\).
Averaging the Poisson series leaves only multiples of \(v\), with total error at most \(2/(a_0-1)\).
The weight of \(Q_0\) is at most \(B^{-1/2}\) and \(n/n_0\le2+\sqrt B\).
The common maximizing side makes \(A\) additive, so \(w\le3n\) gives \(R\ge B/(15(2+\sqrt B))\) eventually.
These bounds allow repeated roots in the product.

Now \(Dm(F)+H_0<7B\), and the main cost in (13) is at most \(7u/(16\sqrt B)+14B\).
Taking late records first, fixing the comparisons and prime at each record and then taking large \(e\) gives \(E/e=1-O(B^{-1/2})\) and \(W/h\ll u/\sqrt B\).
The second factor in (19) is a convex combination of one and \(\rho_Q\), so it stays away from zero and can be inverted with error \(O(B^{-1/2})\).
The fixed-input error in (19) can be taken below \(B^{-1/2}\) simultaneously for every gap.
The two weights \(kn\) and \(dD(r+2)\) give the claimed average for \(d\log\tau/(2p)\) up to \(o(1)\), with both component ratios close to \(3/2\).
Thus the strict interval and absolute bounds in (5) require no uniform onset in \(F\) or \(\ell\).
By (3), \(2v_\ell(I_g)\log\ell\ge hr(E-1)\log\ell\gg hu^2/B^{3/2}\), so division by \(W^2/h\ll hu^2/B\) gives (6).
The \(hr\) smaller valuations sum to \(hE\), giving exactly the fraction \(E/e\) of the logarithmic resultant.

### Evidence and limits

The predecision texts of C147 v226, v227, v229, v232, v236, v238, v242 and v244 match the respective digests in R2040, R2041, R2046, R2050, R2055, R2058, R2061 and R2064.
I used the earlier findings only for the unchanged inputs and comparisons bound below.
In particular v244 concerns one contact per node under its own hypotheses, and the correction in v242 takes place in a different order.
I checked the trace corrections, growing shift, torsion exclusion and both new parameter choices directly.
No spectral comparison, prime-element estimate or general assertion about the index of arbitrary trace orders enters the construction.

I checked the named source statements and conventions at the recorded scopes, including the retained Orloski–Sardari arXiv:2302.02872v2, pages 1–3.
The one-circle and two-circle measures in v226 and v229 are conjugation invariant, supported on compact sets of transfinite diameter greater than one and tested against every nonzero integer polynomial.
Definition 1.1 and Theorem 1.2 give distinct complete orbits with eventual containment of every conjugate in each fixed neighborhood.
This permits bands missing the zeros of \(F\), bounded continuous cutoffs for the logarithms and degree tending to infinity by coefficient finiteness.
I used these external results at statement and applicability depth, without a new audit of the original proofs.
I used ordinary field, valuation and complex analysis facts at their standard scope, including invariance of the extended valuation over the complete base and the maximum principle.
I performed no formal verification or full-chain completion review.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Individual contract](../../tasks/Yin_T_G0001_v1.md#contract) | Unrestricted total measure, alternatives and separate review obligations only. |
| [Finding](#finding) | [Resumption](../../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) | Scope of the individual question on records and multiples. |
| [Finding](#finding) | [Common contract](../../tasks/Yin_T_G0002_v1.md#contract) | All nonzero integer polynomials, with content and multiplicities and without degree normalization. |
| [Finding](#finding) | [C147 v248 origin](../../claims/Yin_C_G0147_v248.md#origin) | Opening assertions, limiting benchmark, mathematical antecedents and distinction between the two discriminants. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0147_v248.md#statement) | Entire input class, trace order, cost, score, Salem conditions, index and valuation conventions. |
| [Finding](#finding) | [Contacts](../../claims/Yin_C_G0147_v248.md#clusters) | All assertions (1)–(4), simultaneous quantifiers, degree limit, upper restriction on the group size and split orbits. |
| [Finding](#finding) | [Record variant](../../claims/Yin_C_G0147_v248.md#window) | All replacements and retained assertions in (5)–(6), cyclic gaps, absolute constants and conditional divergence. |
| [Finding](#finding) | [Local argument](../../claims/Yin_C_G0147_v248.md#local) | Power basis, (7)–(8), multiplicities, competing valuations, derivative, pair distances, discriminant contribution and split primes. |
| [Finding](#finding) | [Order index](../../claims/Yin_C_G0147_v248.md#index) | Every embedding in (9), lattice degrees, floor sum, both discriminant identities, (10) and the upper bound for \(r\). |
| [Finding](#finding) | [Construction](../../claims/Yin_C_G0147_v248.md#proof) | Comparison, (11), exact multiplicity, trace product, prime exclusions, charges and (12). |
| [Finding](#finding) | [Parameters](../../claims/Yin_C_G0147_v248.md#parameters) | Budget (13), both rounded multiples, parity, precision, growth, errors and (14). |
| [Finding](#finding) | [Real interpolation](../../claims/Yin_C_G0147_v248.md#real) | Weighted units, signs, exterior zeros, (15), integral initial value, torsion congruence, symmetric span and (16). |
| [Finding](#finding) | [Residue lifting](../../claims/Yin_C_G0147_v248.md#lifting) | Width product, all residue classes, bounded interpolation, grade, integral rounding and uniformity in (17). |
| [Finding](#finding) | [Successive corrections](../../claims/Yin_C_G0147_v248.md#successive) | Exact earlier coefficients, simultaneous congruences, degree margins, both torsion cases, counting and cumulative estimate (18). |
| [Finding](#finding) | [Roots and angles](../../claims/Yin_C_G0147_v248.md#angles) | Phase endpoints and derivative, all roots, irreducibility, cyclic uniformity in (19) and both bounds in (20). |
| [Finding](#finding) | [Score](../../claims/Yin_C_G0147_v248.md#score) | Both identities in (21), expanding comparison, powers of two, threshold constants and the normalized fraction in (4). |
| [Finding](#finding) | [Record parameters](../../claims/Yin_C_G0147_v248.md#records) | Annular input, product density, new scale, all limits in (5)–(6), share of the resultant and remaining Task scope. |
| [Finding](#finding) | [C147 v244 statement](../../claims/Yin_C_G0147_v244.md#statement) | Earlier squarefree prescription at the split prime for \(h\ge3\), as a comparison only. |
| [Finding](#finding) | [C147 v244 contacts](../../claims/Yin_C_G0147_v244.md#places) | One contact per node and fraction \(h/p\) in the earlier family, without spectral reliance. |
| [Finding](#finding) | [C147 v242 corrections](../../claims/Yin_C_G0147_v242.md#successive) | Precedent for division by a power and invertibility of a cofactor, checked anew for the trace order. |
| [Finding](#finding) | [C147 v232 trace](../../claims/Yin_C_G0147_v232.md#proof) | Inversion, degree, monic triangular substitution and integral congruences. |
| [Finding](#finding) | [C147 v236 disk comparison](../../claims/Yin_C_G0147_v236.md#proof) | Reversal, strict exterior inequality, positivity and common maximizing side for expanding factors. |
| [Finding](#finding) | [C147 v227 lattice](../../claims/Yin_C_G0147_v227.md#lattice) | Equations (7)–(8) for an arbitrary translate and paired widths at the power basis of the monic \(f\). |
| [Finding](#finding) | [C147 v238 Salem tests](../../claims/Yin_C_G0147_v238.md#salem) | Exact polynomial class and best limiting score at price one, with the prescription as precedent. |
| [Finding](#finding) | [C147 v238 density](../../claims/Yin_C_G0147_v238.md#spacing) | Expanding inputs including multiplicities, maximum and Poisson density, without assuming the bounded shift rates here. |
| [Finding](#finding) | [C147 v238 balancing](../../claims/Yin_C_G0147_v238.md#proof) | Trace resultant square, degree tail, unit target product and finite-index restrictions. |
| [Finding](#finding) | [C147 v238 interpolation](../../claims/Yin_C_G0147_v238.md#interpolation) | Bounded logarithms, truncation and exact correction, conjugate halves and uniform lower bound independent of the shift. |
| [Finding](#finding) | [C147 v238 kernel](../../claims/Yin_C_G0147_v238.md#kernel) | Real symmetric span and integral rounding used at two different grades. |
| [Finding](#finding) | [C147 v238 angles](../../claims/Yin_C_G0147_v238.md#angles) | Angular derivative, signs and coefficient argument with the growing shift retained in v248. |
| [Finding](#finding) | [C147 v238 cost](../../claims/Yin_C_G0147_v238.md#cost) | Salem degree tail at price one for the opening benchmark, without the prime generator extension. |
| [Finding](#finding) | [C147 v238 records](../../claims/Yin_C_G0147_v238.md#records) | Annular choice, matching density convention and equally spaced centers with the new weight checked here. |
| [Finding](#finding) | [C147 v229 statement](../../claims/Yin_C_G0147_v229.md#statement) | Unit price, \(B\le T_1\), lower bounds and expanding degree tail in (1)–(2). |
| [Finding](#finding) | [C147 v229 cost comparison](../../claims/Yin_C_G0147_v229.md#proof) | Passage from two rows to one multiple at fixed input. |
| [Finding](#finding) | [C147 v229 duality](../../claims/Yin_C_G0147_v229.md#dual) | Attained logarithmic tests needed for the expanding realization. |
| [Finding](#finding) | [C147 v229 upper bound](../../claims/Yin_C_G0147_v229.md#upper) | Irreducible degree tail after fixing a multiple, as used for the Salem benchmark. |
| [Finding](#finding) | [C147 v229 realization](../../claims/Yin_C_G0147_v229.md#source) | Two exterior circles, all integer tests, avoidance of the zeros of \(F\) and ordered limits. |
| [Finding](#finding) | [C147 v229 records](../../claims/Yin_C_G0147_v229.md#records) | First dyadic crossing, preserved degrees and the consequence of (8) for \(B^2\). |
| [Finding](#finding) | [C147 v226 statement](../../claims/Yin_C_G0147_v226.md#statement) | Record hypotheses, strict annulus, density bounds and lower tail \(T_1/4\) in (1)–(2). |
| [Finding](#finding) | [C147 v226 radial estimate](../../claims/Yin_C_G0147_v226.md#realization) | Logarithmic integer tests for the measure on one exterior circle. |
| [Finding](#finding) | [C147 v226 realization](../../claims/Yin_C_G0147_v226.md#source) | Complete conjugate sets in the strict band and continuous logarithmic tests. |
| [Finding](#finding) | [C147 v226 limits](../../claims/Yin_C_G0147_v226.md#competitors) | Uniform density convergence and lower bound after taking the degree tail. |
| [Finding](#finding) | [C147 v226 records](../../claims/Yin_C_G0147_v226.md#records) | First crossing and eventual reciprocal class only, without the cofactor hypothesis. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | Haar probability, total log measure, leading term and boundary integrability, excluding the height identification. |
| [Finding](#finding) | [JT26 U001](../literature/JT26/Yin_U001.md#polynomial-conventions) | Monic root product with multiplicities for the absolute resultants. |
| [Finding](#finding) | [KW22 U001](../literature/KW22/Yin_U001.md#kw22-u001) | Chebotarev for a fixed finite Galois extension at the identity, without effective or uniform bounds. |
| [Finding](#finding) | [Smy08 U003](../literature/Smy08/Yin_U003.md#smy08-discriminant-separation) | Polynomial discriminant inequality (33) at degree \(2p\), checked also by the Vandermonde row norms. |
| [Finding](#finding) | [Con26 U002](../literature/Con26/Yin_U002.md#con26-u002) | Full order in arbitrary signature, complex weight two and bounded covering radius at fixed input. |
| [Finding](#finding) | [Bel17 U001](../literature/Bel17/Yin_U001.md#bel17-u001) | Cyclotomic degree over the rationals for every positive order, using irreducibility at statement depth. |
| [Finding](#finding) | [Smy08 U001](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Jensen with boundary zeros and Kronecker for nonzero algebraic integers with all conjugates on the circle. |
| [Finding](#finding) | [OS23 realization](../literature/OS23/readme.md#realization) | Fixed v2 statement used through both comparisons, requiring containment as well as weak convergence. |
| [Finding](#finding) | [Den09 p. 1](../../literature/pdf/Den09.pdf#page=1) | Normalized Haar integral and integrability of the logarithm for nonzero Laurent polynomials. |
| [Finding](#finding) | [JT26 v1 p. 5](../../literature/pdf/JT26--arxiv-v1.pdf#page=5) | Monic resultant convention in the proof of Lemma 2.2 only. |
| [Finding](#finding) | [KW22 v2 p. 1](../../literature/pdf/KW22--arxiv-v2.pdf#page=1) | First display of Section 1 for unramified primes, without reliance on a least-prime theorem. |
| [Finding](#finding) | [Smy08 p. 322](../../literature/pdf/Smy08.pdf#page=1) | Linear Jensen formula and Kronecker applied factor by factor. |
| [Finding](#finding) | [Smy08 p. 336](../../literature/pdf/Smy08.pdf#page=15) | Exact degree and measure exponents in (33) only. |
| [Finding](#finding) | [Con26 p. 1](../../literature/pdf/Con26.pdf#page=1) | Theorem 1.1 for orders, with the complex pair count read as in Section 3. |
| [Finding](#finding) | [Con26 p. 6](../../literature/pdf/Con26.pdf#page=6) | Weighted logarithmic map to the sum-zero hyperplane. |
| [Finding](#finding) | [Con26 p. 7](../../literature/pdf/Con26.pdf#page=7) | Discrete image and compact quotient giving full rank. |
| [Finding](#finding) | [Bel17 p. 3](../../literature/pdf/Bel17--author-2017.pdf#page=3) | Primitive-root product for \(\Phi_m\). |
| [Finding](#finding) | [Bel17 p. 6](../../literature/pdf/Bel17--author-2017.pdf#page=6) | Theorem 7 and the subsequent irreducibility statement. |
| [Finding](#finding) | [Bel17 p. 7](../../literature/pdf/Bel17--author-2017.pdf#page=7) | Minimal polynomial degree \(\varphi(m)\) only. |
| [Finding](#finding) | [OS23 v2 p. 1](../../literature/pdf/OS23--arxiv-v2.pdf#page=1) | Transfinite diameter of a circle and monotonicity under inclusion. |
| [Finding](#finding) | [OS23 v2 p. 2](../../literature/pdf/OS23--arxiv-v2.pdf#page=2) | Definition 1.1 for distinct complete conjugate sets eventually in each neighborhood. |
| [Finding](#finding) | [OS23 v2 p. 3](../../literature/pdf/OS23--arxiv-v2.pdf#page=3) | Condition (3) and Theorem 1.2 from all integer tests to arithmetic measures at statement depth. |
| [Finding](#finding) | [R2040](Yin_R_G2040_v1.md#finding) | Independent coverage of the v226 annular lower bound, density, record hypotheses and source limits. |
| [Finding](#finding) | [R2041](Yin_R_G2041_v1.md#finding) | Independent coverage of v227 (7)–(8) for arbitrary widths and translates. |
| [Finding](#finding) | [R2046](Yin_R_G2046_v1.md#finding) | Independent coverage of v229 (2), its realization and the conditional lower bound (8). |
| [Finding](#finding) | [R2050](Yin_R_G2050_v1.md#finding) | Independent coverage of the v232 trace substitution, outside the separate pullback attribution. |
| [Finding](#finding) | [R2055](Yin_R_G2055_v1.md#finding) | Independent coverage of the v236 disk comparison only, outside its analytic prime application. |
| [Finding](#finding) | [R2058](Yin_R_G2058_v1.md#finding) | Independent coverage of the v238 benchmark, balancing, interpolation, rounding, angle and annular inputs at their original scope. |
| [Finding](#finding) | [R2061](Yin_R_G2061_v1.md#finding) | Independent coverage of the v242 correction precedent only. |
| [Finding](#finding) | [R2064](Yin_R_G2064_v1.md#finding) | Independent evidence for the v244 single-contact comparison only. |
