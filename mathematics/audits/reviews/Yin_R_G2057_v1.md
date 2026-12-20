---
author: Yin
---

# Independent review of the least shift for a Salem cofactor at full dyadic cost

<a id="finding"></a>
## Whole-proof finding

At 2026-12-20T18:57 UTC I found the full argument of [C147 v239](../../claims/Yin_C_G0147_v239.md#statement) mathematically supported at the stated scope.
The sharp shift is \(r+1\), both equalities in (2) hold with all the simultaneous restrictions, and the construction covers every sufficiently large integer \(e\) for each fixed input.
I found no proof gap or unresolved source dependency in this use.
The estimate along shrinking records remains a sufficient hypothesis.
This key-step review makes no Claim assessment or Task completion decision.

I reviewed for Sheng Yin in a fresh isolated Codex context outside proof development and repair.
I verified the entire working file through line 368 before any decision append, with SHA-256 `0B99F9AB70B2F74C83180A0CCBEDAEA0D2CE0A97C7B597D9869556EEDFB29F93`.
I received the fixed proof, Task requirements and review instructions without proposer discussion or defenses.
I formed my initial findings from the candidate and the necessary mathematical bodies before consulting dependency decisions and earlier review conclusions.
I then checked the applicable source evidence, decisions, findings, relationships and bindings.
The strategy reference is provenance only.

### The obstruction

Monicity, reciprocity and irreducibility give a unit with inverse in \(O\), and positive total logarithmic measure excludes torsion and forces an exterior root.
The roots are simple and nontorsion, so inversion pairs them without fixed points and \(r\ge1\).
Every integral expanding \(Z\) is coprime to \(F\), since a common root would force all of \(F\) into \(Z\).
Thus the resultant is the nonzero norm in the statement, and expansion gives \(m(Z)=\log|Z(0)|\).

With \(u\) running over the reciprocal roots of \(Z\), conjugation preserves the list and the quotient \(Z^*/Z\) is the displayed product of disk factors up to a constant of modulus one.
The squared-modulus difference is positive in the open disk and zero on the circle.
The integer-power relation passes to all embeddings, even for negative \(h\) since the roots are nonzero.
Evaluation at any interior conjugate forces \(h>0\).

For positive \(h\), \(W_h\) has opposite endpoint coefficients \(1,-1\) and its reversal is \(-W_h\).
Each numerator circle winds once about zero and each denominator circle has winding number zero.
A continuous argument of \(f(z)/z^h\) therefore gains \(2\pi(N-h)\).
Since \(W_h\) is a nonzero polynomial, the initial point can be chosen with \(f(z)/z^h\ne1\).
The change of argument and continuity give at least \(|N-h|\) distinct preimages of one, including the vacuous bound when \(N=h\).
The remaining degree permits at most \((N+h-|N-h|)/2=\min(N,h)\) interior zeros counted with multiplicity, because inversion supplies as many exterior zeros.
Divisibility by \(F\) requires \(h\ge r\).
At \(h=r\) the \(r\) interior roots exhaust the allowance, so all circle roots are simple and the quotient has only circle roots.
Its negative is monic integral with nonzero constant term, giving the asserted roots of unity by Kronecker's theorem.

### Balance and the choice of degree

The disk comparison for \(Q\) reverses strictly outside by inversion, and neither \(Q\) nor \(Q^*\) vanishes at a root of \(F\).
Consequently \(A>R(Q)\ge0\), with strictness supplied by the exterior roots and nonnegativity by the integral resultant.
For fixed \(Q,b\) the defining cost increases to infinity with \(k\) through multiples of four.
For every sufficiently large \(e\) the last admissible \(k\) exists and tends to infinity.
Failure at \(k+4\) gives \(10\log k\le\log L<4A/d+10\log(k+4)\), proving (3).
The congruences give \(N\equiv l\bmod4\) and even \(c\).

The trace generator is integral and generates \(K_+\), so \(O_+\) is a full order contained in \(O\).
The quadratic equation and nontrivial involution give precisely two extensions of every trace embedding, interchanged by inversion.
The difference \(t_x-t_{1/x}\) is \((nk+b-l-2c)\log|x|=0\).
The sum over all roots is \(d\log L+kA+(b-l)m(F)-ed\log2=0\), since the unit \(\alpha\) contributes zero in the sum.
Passing to inverse pairs divides this sum by two and combining conjugate trace embeddings doubles each complex coordinate.
These are exactly the weights in the full unit lattice.
The kernel of the real sign map has finite index, so its logarithms have bounded covering radius in the same hyperplane, also when the hyperplane is zero.
This gives (4) with constants depending only on \(F\) because \(M(x)=|Q(x)|\) on the closed disk.
At real nodes even \(k,c\) give the prescribed sign \(s\).
The factor \(s\alpha^c\varepsilon_+\) is a unit of \(O\) and inversion fixes \(\varepsilon_+\), proving both the ideal identity and \(\iota\eta=\alpha^{-2c}\eta\).

### Boundary conditions and reversal

On the circle \(P=z^r\overline H\) and \(H\) never vanishes there.
Thus \(0<\delta|H|^2<2\) gives a uniform \(\rho<1\) by compactness, while \(B(0)=0\) and \(B(\beta)=\beta^l\) on \(I\).
By inversion the product of the interior moduli is \(\exp(-m(F))\).
Since \(|Q(0)|\ge2\), the interval parameter \(T\) tends to infinity.
At modulus one the prime-count errors at \(T,2T\) are \(O(T/\log^2 T)\), smaller than the logarithmic integral difference asymptotic to \(T/\log T\).

At each circle node \(|q(x)|=1\), so the real-linear map in (5) has lower and upper norm bounds \(1-\rho,1+\rho\).
It is bijective and its inverse gives conjugate data with modulus between \(C_1/(1+\rho)\) and \(C_2/(1-\rho)\).
This step imposes no conditions if \(J\) is empty.
Division by \(sH\) gives positive real data because \(H(0)=1\) and \(H\) has no real zero on the interval, with \(1<p/T\le2\) at zero.
Logarithms with conjugate phases can be chosen even for negative real values at nonreal paired nodes by using opposite signs of \(\pi\).
The fixed Lagrange basis gives the asserted uniform \(C_0\).
The exponential truncation error and its interpolation correction together cost at most \(t_0(1+\sum_i\|L_i\|_\infty)\), so a fixed order gives \(|D_1|\ge e^{-C_0}/2\) throughout the disk.
The coefficient and degree bounds depend only on \(F,\delta\), including at the boundary where \(b\) affects only a phase in the map.
Hence the choice of \(b>\deg(BD)\) with the required lower bound and congruence is consistent before \(Q,k,e,p\) are chosen.

The coefficients of \(E\) at indices \(0,b\) both vanish by the strict degree bound and \(B(0)=0\).
Only the last term of (6) supplies the leading coefficient, and \(LQ(0)^k D(0)=sp\).
On \(J\) the reversal gives exactly the conjugate term in (5).
For \(\beta\in I\), the factor indexed by \(\bar\beta\) in \(H\) kills \(D(1/\beta)\), so \(E(\beta)\) and \((\operatorname{rev}_bD)(\beta)\) vanish.
Reversal of the monic term of (6) contributes \(F(Q^*)^k\) by reciprocity.
The other terms therefore give \(V(\beta)=\eta_\beta\) and \((\operatorname{rev}_N V)(\beta)=\beta^l\eta_\beta\).
The exponent \(l-N=-2c\) supplies the correct exterior values without any extra interpolation error.
The quotient \(E/D\) is holomorphic near the closed disk and has boundary modulus at most \(\rho\).
Poisson reproduction and the triangle inequality give the same bound inside.
Since \(|q|\le1\) there, (7) holds eventually with half the product of \(1-\rho\) and a uniform positive lower bound for \(|D|\).

### Integer rounding and the excluded parameters

The integral lift exists because \(\alpha^{-1}\in O\) and the power basis represents every element of \(O\).
It matches all conjugates and the two end coefficients, so the real difference is divisible by \(XF\) and the quotient has degree below \(m_0=N-d-1\).
After removing \(XF\), the first \(n\) shifts in (8) are independent since \(Q^*\) is invertible modulo \(Q\) over the reals and each successive coefficient polynomial has degree below \(n\).
They span all degrees below \(n(a+1)\), and shifts through \(u-n\) reach \(na+u-1=m_0-1\), including \(n=1\) and \(u=n\).
Rounding any real representation costs at most half the sum of the generator moduli.
After division by \(|Q|^k\) each generator has circle modulus \(|F||Q|^{a-k}\), bounded even for negative \(a-k\) since this exponent is fixed and \(Q\) has no circle root.
There are \(u(a+1)=O_{F,Q,b}(k)\) terms.
No congruence or power-degree hypothesis from the earlier constructions is needed.

The parity and lower bound on \(b-l-d\) give integral \(j_0\ge1\).
Reciprocity of \(F(Q Q^*)^{k/2}\) and \(N-\deg C=b-d-j_0=j_0+l+2\) give (9) while preserving the degree, constant and evaluations of \(Y\).
Both endpoints are automatic roots by parity, and the increment has nonzero derivative there.
At any other root of unity the increment is nonzero by nontorsion of the roots of \(F\) and strict separation for \(Q,Q^*\).
A primitive root of order \(m\) costs \(\varphi(m)\) degrees, and the factors in \(\varphi(m)^2/m\) are at least one except possibly \(1/2\) from a single factor of two.
Thus \(m\le2(N+l)^2\).
Conjugacy and linearity in \(t\) exclude at most one value per order and at most two further values for the endpoint derivatives.
The total is \(O_{F,Q,b}(k^2)<k^6+1\) eventually.

The circle modulus of \(C/Q^k\) is \(|F|\), and the real error and its degree-\(N\) reversal have the same circle modulus.
Both quotients by \(Q^k\) are holomorphic near the closed disk, giving the joint bound \(O_{F,Q,b}(k^6/L)=O_{F,Q,b}(k^{-4})\) in (10) by Poisson averaging.
Together with (7) this proves strict expansion for every allowed parameter.
Monic rational factors are integral, and each nonconstant factor would have absolute constant greater than one, so primality of \(p\) proves irreducibility.
The unit quotient \(\eta/2^e\) gives absolute norm \(2^{ed}\) for \(\eta\) and exact exponent \(e\) since \(2O\) is proper.
The reversal gives \(\alpha^N\iota\eta=\alpha^l\eta\).

### The Salem factor

On each compact subdisk \(\sup|q|<1\), so the terms containing \(q^k\) in the two normalized expressions tend uniformly to zero.
The terms involving \(F/L\) vanish as well.
The uniform bounds on the auxiliary polynomials, the lower bound on \(D\) and (10) give (11) without requiring \(D\) itself to converge.
At zero \(f(0)=s/p\), whereas for each fixed \(0<x<\min_{\beta\in I}|\beta|\) the limiting difference at \(x\) has sign \(-s\).
Continuity on the real interval gives a further interior zero \(y\in(0,x)\) of \(W_l\).
The \(r\) distinct roots in \(I\) and this zero exhaust the allowance \(l\).
Inversion and the \(N-l\) distinct circle roots exhaust degree \(N+l\), so all roots are simple.
Uniqueness for each polynomial and the sign test for every such fixed \(x\) give \(y\to0\) uniformly over the surviving choices.

Each \(f\) is holomorphic past the circle, so its Taylor coefficients are bounded by one from its boundary values.
The first coefficient of \(f-z^l\) converges to \(-\delta P(0)\) by integration on any fixed smaller circle.
As \(l\ge2\), the remaining terms at \(y\) have absolute sum at most \(y^2/(1-y)+y^l\).
Dividing the zero equation by \(s y\) gives \(1/(py)\to\delta |P(0)|=\delta e^{-m(F)}\), with the positive sign in (12).

The factors \(1-X^2,F\) are relatively prime over \(\mathbb Q\) and their product has unit leading coefficient, so the quotient is integral, monic and has constant one.
Its degree \(N+l-d-2\) tends to infinity and its only roots off the circle are \(y,1/y\).
The parameter exclusions and endpoint simplicity remove all roots of unity from the quotient.
Any additional irreducible factor besides the one containing \(1/y\) would be monic integral with nonzero constant and all roots in the closed disk, contradicting Kronecker's theorem.
This proves the Salem condition including the degree threshold, and simplicity excludes a second copy of \(F\).
With the other choices fixed, (9) gives distinct quotients for distinct surviving parameters.

### Cost, limits and the unrestricted question

The primitive irreducible input and positive price meet the hypotheses of v229.
The degree charge gives \(B_\lambda(F)\ge\lambda\), and \(G=F\) gives finiteness.
Every monic expanding irreducible belongs to the nonreciprocal class there.
The factorwise choice between \(Q\) and \(Q^*\) in v229 (6) supplies all the dual tests, with the mass \(a\) there satisfying \((1-a)m(Q)/n=a\lambda/d\).
The resulting individual upper bound \(R(Q)\le B_\lambda(F)w(Q)\) extends to reducible expanding inputs by addition with multiplicities.

For the converse in v229 the outer circle pays the deficit per degree \(a\lambda/d+\epsilon\), including the endpoint masses.
The compact union is symmetric and contains a circle of radius \(R>1\), so its transfinite diameter is at least \(R\).
The nonnegative tests for every nonzero integral polynomial give the complete orbits of OS23, Theorem 1.2.
Eventual containment in fixed exterior bands avoiding the zeros of \(F\) permits both logarithmic averages, and the degrees tend to infinity because bounded degrees and bounded roots allow only finitely many distinct monic integral polynomials.
The radial displacement tends to zero before the smoothing is removed, with \(F,\lambda\) fixed, and enlarging the band then recovers the full lower bound.
This justifies selecting \(Q\) before the limit in \(e\).

For every member of (1) the upper bound gives \(w(Z)/(ed\log2)\ge1/B_\lambda(F)\).
For a fixed \(0<\theta<B_\lambda(F)\) choose \(Q\) with \(R(Q)>\theta w(Q)\).
The prime interval gives \(\log p=k m(Q)+\log L+O(1)\), and (12) adds \(\log\delta-m(F)+o(1)\) to this for \(m(S)\).
Both measures diverge since \(m(Q)>0\).
Together with \(N=nk+b\) and (3), this gives \(w(Z)/(ed\log2)\to w(Q)/A<1/\theta\).
For every sufficiently large \(e\) this supplies a member below \(1/\theta\) satisfying all fixed lower bounds and the congruence at once.
Thus the eventual infima are finite, their upper limit is at most \(1/B_\lambda(F)\) on increasing \(\theta\), and the reciprocal ratios have supremum \(B_\lambda(F)\).
Possible empty sets at small exponents have no effect.

Under failure of the unrestricted gap, coefficient finiteness at multiplicative measure at most two forces strict degree records decreasing to zero.
Eventually the leading coefficient and content have modulus one, a zero root is removable, and a proper factorization would yield a lower-degree positive competitor.
The nonzero constant has modulus one and Smyth's strict threshold gives reciprocity of the original monic record.
A power degree drop would give a lower-degree unit by relative norm with positive total measure at most the record, since all extensions of a given embedding of the power field have equal modulus on the root.
Hence the first crossing gives a monic irreducible reciprocal \(F\) of unchanged degree, with \(1\le 2^j\mu=m(F)<2\) and \(j\to\infty\).
At two the tower estimate is \(D(6H+\log2)\ge(j+1)\log2\) with \(H\ge1\).
For the triple with rows \(G,1\) and multiplicity \(a\), one has \(D=\deg G/(da)\) and \(H\le\log\ell(G)/a\).
Using \(6H+\log2\le(6+\log2)H\) and bounding the product of the two charges by their squared maximum gives the consequence of v229 (7)–(8)
\[
 B_1(F)^2\ge\inf_{a,G}\frac{\deg G}{d a^2}\log\ell(G)
 \ge \frac{(j+1)\log2}{6+\log2}.
\]
Thus the proposed \(o(\sqrt j)\) bound on a subsequence of every shrinking sequence would contradict (2) and this inequality.
The fixed-input construction supplies no such uniform bound, and the Salem measures grow.

### Source support and review limits

I found the source support adequate for the specific uses below.
The texts before the appended decisions of C147 v225, v226, v229, v233, v236 and C933 v35 match the digests in R2033, R2040, R2046, R2051, R2055 and R1890 respectively.
I relied on R2046 for the unchanged cost identity and record bound and checked the interfaces above, including the reciprocity needed here for the powered record.
I checked the adaptations of the interpolation in v236 and the spanning argument in v233 directly, including the new conditions on \(D\) and the extra factor \(X\) in the rounding kernel.
The earlier result on an exponent progression serves only for comparison.
The separate prime-element argument of v236 is unused.
I checked the cited passages of Con26, Ked07, Bel17, Mil22 and OS23 directly and used the other recorded source inspections within their stated limits.
I used the external theorems at statement and applicability depth without a new audit of their full proofs.
This review covers neither a later revision nor a complete logical chain resolving either alternative of the Task.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Individual Task](../../tasks/Yin_T_G0001_v1.md#contract) | Unrestricted gap or arbitrarily small positive total logarithmic measures and separate key-step and completion reviews. |
| [Finding](#finding) | [Resumption](../../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) | Scope of the individual Task and the question about multiples. |
| [Finding](#finding) | [Common contract](../../tasks/Yin_T_G0002_v1.md#contract) | All nonzero integer polynomials, with content, leading coefficient and multiplicities, without degree normalization. |
| [Finding](#finding) | [Provenance](../../claims/Yin_C_G0147_v239.md#origin) | Opening claims and mathematical relation to the earlier cost and power-of-two constructions only. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0147_v239.md#statement) | All hypotheses, the power order, cost, exact conditions in (1), both assertions in (2), empty sets, simultaneous restrictions and the obstruction for integer shifts. |
| [Finding](#finding) | [Shift obstruction](../../claims/Yin_C_G0147_v239.md#proof) | Disk factors, nonpositive shifts, winding for both signs of \(N-h\), multiplicities, divisibility and equality at \(h=r\). |
| [Finding](#finding) | [Unit prescription](../../claims/Yin_C_G0147_v239.md#balance) | Strict comparison, scale (3) for all large exponents, parity, trace order, complex weights, rank zero, uniform bounds (4), signs and involution. |
| [Finding](#finding) | [Real interpolation](../../claims/Yin_C_G0147_v239.md#interpolation) | Boundary contraction, rational prime interval, all data in (5), uniform choice of \(b\), both reversals in (6), all conjugates and the lower bound (7). |
| [Finding](#finding) | [Fixed constant](../../claims/Yin_C_G0147_v239.md#rounding) | Integral lift, the smaller kernel, dimension and shifts in (8), and the circle error including degree one for \(Q\). |
| [Finding](#finding) | [Exclusions](../../claims/Yin_C_G0147_v239.md#torsion) | Direction (9), endpoints, totient bound and parameter count, both errors in (10), expansion, irreducibility, exact exponent, resultant and shift. |
| [Finding](#finding) | [Remaining factor](../../claims/Yin_C_G0147_v239.md#salem) | Compact convergence (11), uniform sign argument, simplicity, Fourier estimates, sign and scale in (12), integral division, irreducibility, degree and distinctness. |
| [Finding](#finding) | [Cost and records](../../claims/Yin_C_G0147_v239.md#cost) | Both bounds for (2), reducible inputs, all large exponents with simultaneous restrictions, diverging measures and the conditional subsequence assertion. |
| [Finding](#finding) | [Selected cost decision](../../claims/Yin_C_G0147_v229.md#decision-one-multiple-and-all-resultants) | Exact selection of the cost identity and record obstruction with the scope of R2046. |
| [Finding](#finding) | [Single multiple](../../claims/Yin_C_G0147_v229.md#statement) | Costs (1)–(2) for the same \(F,\lambda\), coefficient sum, lower bound and expanding degree tails. |
| [Finding](#finding) | [Lower bound](../../claims/Yin_C_G0147_v229.md#proof) | Degree and total logarithmic measure per copy in the last step of the comparison only. |
| [Finding](#finding) | [Dual formula](../../claims/Yin_C_G0147_v229.md#dual) | The degree point, all cofactor inequalities and optimizer in (3) used for both bounds. |
| [Finding](#finding) | [Individual upper bound](../../claims/Yin_C_G0147_v229.md#upper) | Reversal and the two choices in (6) for nonreciprocal irreducibles, applied here to expanding factors. |
| [Finding](#finding) | [Expanding realization](../../claims/Yin_C_G0147_v229.md#source) | Two-circle tests, containment, exterior logarithmic averages and limit order at fixed price and polynomial. |
| [Finding](#finding) | [Product obstruction](../../claims/Yin_C_G0147_v229.md#records) | Equations (7)–(8), the first dyadic entry, every multiplicity and the squared maximum at unit price. |
| [Finding](#finding) | [R2046](Yin_R_G2046_v1.md#finding) | Independent coverage of the unchanged cost identity, realization with its source limit and necessary record bound. |
| [Finding](#finding) | [Kernel selection](../../claims/Yin_C_G0147_v233.md#decision-coprime-expanding-replacement) | The v233 rounding argument and its selected independent review. |
| [Finding](#finding) | [Earlier spanning argument](../../claims/Yin_C_G0147_v233.md#rounding) | Coprimality, real span and circle estimate in (6), checked anew with \(XF\) and one less degree. |
| [Finding](#finding) | [R2051](Yin_R_G2051_v1.md#finding) | Independent evidence for the original kernel and rounding only. |
| [Finding](#finding) | [Dyadic selection](../../claims/Yin_C_G0147_v236.md#decision-two-prime-restrictions) | The earlier dyadic progression and interpolation evidence at their original scope. |
| [Finding](#finding) | [Earlier hypotheses](../../claims/Yin_C_G0147_v236.md#statement) | Same reciprocal unit setting and price without an assumption about degrees of powers. |
| [Finding](#finding) | [Earlier dyadic test](../../claims/Yin_C_G0147_v236.md#tests) | Exact ideal and shift on the original exponent progression as comparison. |
| [Finding](#finding) | [Earlier interpolation](../../claims/Yin_C_G0147_v236.md#interpolation) | Uniform logarithmic interpolation in (7), with the changed boundary conditions and exterior vanishing checked here. |
| [Finding](#finding) | [Earlier rounding](../../claims/Yin_C_G0147_v236.md#rounding) | Previous congruence and kernel construction compared with the prescribed constant in v239. |
| [Finding](#finding) | [Earlier powers of two](../../claims/Yin_C_G0147_v236.md#two) | Distinction between exact exponents in one progression and the earlier all-exponent modular condition. |
| [Finding](#finding) | [R2055](Yin_R_G2055_v1.md#finding) | Independent evidence on those original inputs only, excluding reliance on the prime-element branch. |
| [Finding](#finding) | [Strict decreases](../../claims/Yin_C_G0933_v35.md#records) | Bounded-degree attainment, irreducible units, reciprocity of the original record and norm descent for powers. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | Independent evidence for the strict-record reduction and degree preservation in C933 v35 only. |
| [Finding](#finding) | [Smyth threshold](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Recorded strict multiplicative inequality on printed page 169 applied to the original record before powering. |
| [Finding](#finding) | [First crossing](../../claims/Yin_C_G0147_v226.md#records) | Unchanged degree and reciprocal pairing after taking the first dyadic power with total logarithmic measure at least one. |
| [Finding](#finding) | [R2040](Yin_R_G2040_v1.md#finding) | Independent coverage of that first crossing without assuming the proposed avoidance bound. |
| [Finding](#finding) | [Two rows](../../claims/Yin_C_G0147_v225.md#cost) | Normalization and admissibility of \(G,1\) even with extra copies of \(F\). |
| [Finding](#finding) | [Tower inequality](../../claims/Yin_C_G0147_v225.md#tower) | Theorem 1 at two on a degree-preserving tower, with coefficient six. |
| [Finding](#finding) | [Tower argument](../../claims/Yin_C_G0147_v225.md#proof) | Orders after squaring, signed multiplicities and the two resultant bounds giving the record inequality. |
| [Finding](#finding) | [R2033](Yin_R_G2033_v1.md#finding) | Independent evidence for the tower determinant argument including the power congruence and coprime row bound. |
| [Finding](#finding) | [Total measure](../literature/Den09/Yin_U001.md#mahler-measure) | Recorded one-variable formula with leading coefficient, all multiplicities and circle roots. |
| [Finding](#finding) | [Resultant](../literature/JT26/Yin_U001.md#polynomial-conventions) | Recorded root product for monic first argument and the coefficient length convention. |
| [Finding](#finding) | [Salem convention](../literature/Smy08/Yin_U003.md#smy08-salem-number) | Degree at least four, one positive inverse pair off the circle and the resulting measure. |
| [Finding](#finding) | [Kronecker](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Recorded product form at measure one with the zero-root factor excluded in both applications. |
| [Finding](#finding) | [Unit lattice](../literature/Con26/Yin_U002.md#con26-u002) | Full orders in arbitrary signature, doubled complex coordinates and the stated foundational limits. |
| [Finding](#finding) | [Con26 p. 6](../../literature/pdf/Con26.pdf#page=6) | Direct check of the weighted logarithm and its hyperplane. |
| [Finding](#finding) | [Con26 p. 7](../../literature/pdf/Con26.pdf#page=7) | Direct check of the lattice conclusion, using the recorded compactness input. |
| [Finding](#finding) | [Prime count](../literature/Ked07/Yin_U001.md#siegel-walfisz) | The recorded error for modulus one suffices with no effective threshold. |
| [Finding](#finding) | [Ked07 p. 3](../../literature/pdf/Ked07.pdf#page=3) | Theorem 4 for the prime count with \(A=2\) at \(T,2T\), statement only. |
| [Finding](#finding) | [Poisson formula](../literature/ABR01/readme.md#selected-poisson-attribution) | Recorded positivity, unit mass and continuous harmonic reproduction for the disk quotients. |
| [Finding](#finding) | [Cyclotomic degree](../literature/Bel17/Yin_U001.md#bel17-u001) | Recorded irreducibility and conjugacy over the rationals at statement depth. |
| [Finding](#finding) | [Bel17 p. 6](../../literature/pdf/Bel17--author-2017.pdf#page=6) | Theorem 7 and the statement of irreducibility following it. |
| [Finding](#finding) | [Bel17 p. 7](../../literature/pdf/Bel17--author-2017.pdf#page=7) | Minimal polynomial and degree \(\varphi(m)\) for primitive roots, without a new proof audit. |
| [Finding](#finding) | [Monic factors](../literature/Mil22/readme.md#editions) | Mil22 book edition and page offset for Proposition 1.14. |
| [Finding](#finding) | [Mil22 p. 8](../../literature/pdf/Mil22.pdf#page=18) | Proposition 1.14 on integrality of monic rational factors, used for prime-constant irreducibility and the factorization of expanding inputs. |
| [Finding](#finding) | [Orbit realization](../literature/OS23/readme.md#realization) | OS23 v2 statement and neighborhood condition through the unchanged v229 formula only. |
| [Finding](#finding) | [OS23 v2 p. 1](../../literature/pdf/OS23--arxiv-v2.pdf#page=1) | Transfinite diameter under inclusion and the circle value. |
| [Finding](#finding) | [OS23 v2 p. 2](../../literature/pdf/OS23--arxiv-v2.pdf#page=2) | Definition 1.1 on weak convergence of distinct complete orbits with eventual containment of all conjugates. |
| [Finding](#finding) | [OS23 v2 p. 3](../../literature/pdf/OS23--arxiv-v2.pdf#page=3) | Condition (3) and Theorem 1.2 for the symmetric union of two circles at statement and applicability depth. |
