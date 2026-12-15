---
author: Yin
---

# Periods modulo one and the two-term indices for varying mixed polynomials

<a id="finding"></a>
## Independent finding on C917 v227

At 2026-12-15T20:37 UTC I found [both theorems and the two-term consequence](../../claims/Yin_C_G0917_v227.md#statement) supported in full at their stated scopes.
I found no missing premise.
In particular (7) holds with the original principal parts even at bounded degree and for a marked factor with support differences of rank one.
There is no bound required on the degree of the normalized residue.
The linear estimate assumes a bound on total logarithmic measure and both weight budgets together.

Sheng Yin is the human author of this record.
I worked as a separate Codex reviewer outside proof development and repair, with no collaborator dialogue, development summary, author defense or prior verdict on v227.
Before reading the candidate I verified SHA-256 `5B73340963FF802179BC7A36A56C8548D1E4E9C87AD7AEE119CA5DBCF08EA650` on the 25,079-byte working file.
This review covers those bytes before any assessment append.
I read the assignment, current rules, Task and allocation, then the candidate, mathematical dependencies and source evidence.
The candidate itself points to earlier reviews.
I formed my first findings before opening those reviews, then compared the selected decisions, findings and bindings with the present uses and checked additional passages in the originals.
I found no project erratum file or relevant pending source issue.
This is a mathematical review without proof-assistant verification or a decision on a Claim or Task.

### The mixed hypothesis and the period lemma

A circle root has its inverse among the conjugates.
Irreducibility therefore identifies the reversal up to sign, and the negative sign would give a root at one.
All roots are simple, nonzero and nontorsion.
The total logarithmic measure is positive by Kronecker's theorem.
Each circle zero gives an integrable logarithmic singularity in the probability integral, with \(\log^+0=0\).
Thus \(h(\alpha)=\mu/d\) and the pair height of \(P,1\) is \(J(P)\).

The transform averages against \(\zeta^{-n}\) on the cyclic group, and inversion sums against \(\zeta^n\) on the dual.
Shifts multiply coefficients by phases.
In \(f(b+rn)\) the coefficients with equal \(\zeta^r\) add after multiplication by \(\zeta^b\), so the norm cannot increase even if multiplication by \(r\) has a kernel.
This works on the original group for every integer \(r\).

For \((S-1)^2g\) integral the first difference is a constant \(\theta\) modulo one and \(N\theta=0\).
The integer-valued difference in the proof has mean \(-x_j\) and norm at most \(2M+1\).
Sanders gives a uniform bound on the number of signed cosets, counting repetitions.
Their means are signed reciprocals of indices.
The possible sums with this many terms, padded by zeros, form a compact countable set since the only additional limit of the individual reciprocals is zero.
Its image modulo one misses an open arc.
The negatives of the \(j\theta\) for \(j\ge0\) already fill the subgroup, so its mesh gives a uniform upper bound for the order.
A common multiple \(D_0\) kills all these slopes.

For \(k\ge2\) the norm of \((S-1)^{k-2}f\) is at most \(2^{k-2}B\).
In \((S^{D_0}-1)^{k-1}f\) the geometric sum raised to power \(k-1\) multiplies the constant top difference modulo one by \(D_0^{k-1}\), giving zero.
Induction on each progression therefore gives the same period \(D_0D(k-1,B)\) on the original indices, with \(D(1,B)=1\).
For \(k\ge1\) each binomial in (1) divides \(1-S^{M_0}\) integrally for the indicated least common multiple \(M_0\).
The product divides \((1-S^{M_0})^k\) even with repetitions.
Applying (4) at step \(M_0\) gives \(\pi(f)\mid M_0D(k,B)\), since periods of the class form a subgroup of \(\mathbb Z\).
One may take \(C\) to be a sufficiently large multiple of all the finitely many required \(D(k,B)\).
For \(k=0\) the lift is integral and its class has period one.
Otherwise the least common multiple is at most \((Cd)^C\), and its part at each prime is at most the largest \(m_j\).
The extra factor \(C\) gives the claimed \(C^2d\) prime-power bound.

### Sparse torsion divisors and the two short polynomials

At a torsion zero take a minimal vanishing block of the actual nonzero terms.
The rational relation proof applies even when root values coincide.
If \(p^2\) divided the normalized group order, the \(p\) powers \(1,\eta,\ldots,\eta^{p-1}\) of the primitive prime-power root would be independent over the smaller cyclotomic field.
Minimality would then force every term into the exponent class of the normalized root one, contradicting the group order.
In the squarefree case the relative minimal polynomial is \(1+\cdots+X^{p-1}\), so all \(p\) classes must occur, including for \(p=2\).
Thus a torsion zero of multiplicative order \(n\) satisfies \(n\mid p_s|a-b|\) for two distinct support exponents \(a,b\).
The resulting exponents are at most \(p_s l\) and there are at most \(\binom{s}{2}\) pairs.
The Euler derivatives beginning at order zero give a Vandermonde system on distinct exponents.
Multiplicity is below the term count, so \(s\) copies per pair suffice.
Rational conjugacy and the constant-one normalization give integral divisibility, including the sign at order one.

For (5) the bordered minors in v126 have nonzero pivot coefficients.
The finitely many minimal block patterns in each expansion give power equations whose nonempty solution sets are translated root groups.
The simultaneous intersections in each Euler derivative layer lie in the zeros of the original polynomial.
Each nonempty group or intersection actually used in inclusion–exclusion for that layer therefore has size \(j\le l\).
This also holds for the single group of a binomial and the at most two groups of a trinomial, counting a tangent double root in both layers.
A monomial or empty torsion divisor requires no factors.
No signed factor vanishes at a nontorsion \(\beta\).
In a common field, inversion preserves height and each factor costs at most \(\log 2+jh(\beta)\), giving (5).

I checked the short relation of v199 for \((P,1)\) and its use for a meromorphic germ in v201.
Reflection of interior roots and the radial \(L^2\) logarithm series for circle roots give the Poisson majorization in the pair argument.
The common analytic denominator has real coefficients and constant \(e^{J(P)}\).
Circle orthogonality on increasing radii bounds the combined squared coefficient sum by two.
The first surviving integer coefficient gives separation \(c=e^{-H}\) when the cost is at most \(H\).

In the rounding argument the second and fourth moments are at most \(M^2v\) and \(3M^4v^2\).
Comparison with the discrete Gaussian at \(M^{-2}\) and at \(\log(1+1/v)\) gives the two entropy bounds, using \(v\log(1+1/v)\le1\) for \(v>0\) and deterministic rounding at zero.
Choose the digit bound before the energy tolerance.
Polynomial growth of the repeated sumsets gives \(|S+\Lambda|\le3|S|/2\) with bounded \(|S|\) before choosing the next smaller threshold.
The disjoint bands give one with energy at most \(\epsilon\), hence at most \(\epsilon|S|\) summed outside \(S+\Lambda\) after shifting.
Entropy subadditivity gives a strict deficit even for dependent outputs.
The collision costs at most \(c/4\) and restoring both tails costs less than \(c/2\) per coefficient.
Separation forces the relation, with both integer differences nonzero and both lengths uniformly bounded.

In \(A=PB_0\), intervals of length \(d\) from different components give disjoint cross-product contributions.
Each chosen component contains both sides by injectivity of multiplication by \(P\).
The ordered gaps are at most \(d\), so a common shift bounds all exponents by the number of slots times \(d\).
This uses only the interval argument of v158.

### Specialization and the scale of the denominator

For both (6) and (7), a failure of uniformity would give inputs defeating successively larger simultaneous integer bounds.
A subsequence with a fixed bound suffices to contradict this, including when degrees stay bounded.
Bounded integer length fixes the coefficient lists on a subsequence.
The eventual exact relations among exponent slots form a saturated subgroup after diagonal selection.
A finite set of generators vanishes simultaneously on a tail, so quotient coordinates give \(b\cdot u_i\ne0\) eventually for every fixed \(b\ne0\).
Each fixed finite support then specializes without collisions, including that of a removed Laurent gcd.
Multiplying the distinct normalized conjugates of a common geometric divisor would give a rational divisor of the reduced pair.

In rank at least two the components of a proper intersection of a geometric factor with a polynomial coprime to it have dimension at most the ambient rank minus two.
BMZ07 applies over \(\overline{\mathbb Q}\) with twists one.
At a nontorsion parameter its bounded nonzero character gives an exact relation, impossible eventually for the finite set of possibilities over all components.
Rank one uses ordinary coprimality and rank zero cannot give a nonconstant quotient.
This exclusion holds for every nontorsion parameter on a tail for each fixed pair.

In (6) the basis representatives are fixed combinations of the compressed slots.
The reduced pair thus still has spans \(O(d)\) and bounded lengths after clearing fixed denominators.
Any nonzero denominator root must cancel since the quotient is \(P\), so only torsion roots remain away from zero.
As \(P(0)=1\), the two lowest exponents agree.
After translating, the denominator divided by its nonzero integral constant is a constant-one cyclotomic product \(W\).
Its numerator becomes \(PW\), integral as well, and neither length increases.

In (7) there is no initial exponent bound.
The exclusion of common nontorsion zeros implies that every nontorsion zero of the reduced specialized denominator persists, is simple and belongs to the prescribed orbit.
For each noncyclotomic rational irreducible factor of width \(w_i\), Evertse gives finitely many minimal block ratio patterns at torsion points.
A single direction of block differences would force a cyclotomic factor in a primitive monomial.
For two independent differences the number of roots in a pattern is at most the gcd of the absolute specialized exponents.
A gcd comparable to \(w_i\) would fix a reduced pair of signed integers along a subsequence and violate the exact relation property.
With the multiplicity bound this gives \(o(w_i)\) torsion zeros, eventually none for bounded widths.
Consequently \(w_i\le2d_i\) eventually by the pole count, and widths add on products.
This step uses neither the degree of a residue nor escape of the marked pole under powering.

The finite limits of exponent pairings divided by \(d_i\) define the saturated slow lattice after diagonal extraction.
Every nonzero quotient vector dominates \(d_i\) in absolute specialized size, with an eventual sign independent of its lift.
This orders the quotient additively.
After extracting monomials all noncyclotomic factors are slow.
Grouping conjugates and orienting each fast direction positively leaves \(D\) rational with integral constant-one specializations, including repeated factors.
A fixed lowest term of \(V_0\) on a subsequence permits a common monomial and scalar normalization.
Its specialization is then \(PC_0\) by rational factorization and simplicity at the nontorsion roots.
The bounded length here is that of \(PC_0\), without an assumption on the length of \(C_0\).

### Division at the marked factor

I checked the division in v219 through its equation (6) under the hypotheses of (7) here.
Its later residue-field argument is unnecessary.
In the decomposition there, changing the first numerator by \(GJ\) changes the second by \(-J D_{I_0\setminus I}\).
Removing a factor by division with remainder \(GJ\) adds the corresponding term instead.
The second denominator retains **all** earlier binomials and is regular at the marked pole.
Thus the first numerator remains nonzero modulo \(G\).
Regularity of the original quotient at zero and infinity bounds its numerator exponents between the denominator extremes.
In the ordered quotient lattice the interval therefore runs from zero to the sum of the fast exponents.
After dropping coefficients zero modulo \(G\), the extreme coefficients multiply without cancellation in the domain modulo \(G\).
Each division shortens the upper endpoint by the removed exponent, so the final numerator modulo \(G\) uses only \(Y\).
If \(D=1\) the original interval already forces this conclusion.

At a greatest remaining exponent \(M_i\), the first fraction has all exponents \(O(M_i)\).
The earlier factors in the second denominator may have larger scales.
For a grid \(\zeta^{M_i}=\omega\), averaging a character over the \(M_i\) original roots gives zero unless \(M_i\mid b\cdot u_i\), when it gives \(\omega^{(b\cdot u_i)/M_i}\).
The phase has finite order.
Stabilizing these tests, using finite generators and approximating by finite Fourier sums gives Haar probability on the limiting coset with the correct component masses, even for a noninjective grid map.
Among vectors with pairing \(O(M_i)\) a divisible one has bounded integer quotients and hence must be a multiple of the selected primitive direction by eventual noncollision.
Thus the projection is onto the connected binomial coset.
The identity component has closed image of finite index, so every component maps onto that coset and submersively onto the slow torus.
These arguments need \(M_i/d_i\to\infty\), which still gives \(M_i\to\infty\) for bounded \(d_i\).

If division fails, reduction modulo \(T^k-\omega Y^{-\gamma}\) leaves a remainder of degree below \(k\) in \(T\) with some coefficient in the slow variables surviving modulo \(G\).
The constant term of the modulus is a Laurent unit.
At the slow coordinates of a sufficiently late marked point, proper intersection exclusion keeps the chosen coefficient and the slow cofactor nonzero.
A previous character constant on connected fibers either imposes no exclusion or, after taking a power, imposes a torsion equation on the projected coset.
Without a free-coordinate term this forces a slow character with exponent \(k\delta-l\gamma\) to be torsion.
That vector is nonzero by primitivity, and its value is a nonzero power of the nontorsion marked point for every sufficiently late index.
Hence all \(k\) branches avoid those equations and one branch retains a nonzero numerator by the degree bound.
The remaining exclusions have empty interior on the free torus or along each connected fiber, with the nonzero constant test when no free coordinates remain.

Simplicity gives a nonzero angular differential along the specializing circle, preserved at the lifted point by surjectivity.
The conjugate reciprocal of \(G\) vanishes along the same marked sequence, so proper intersection exclusion makes it an associate.
A smooth local square root of the unit phase makes \(G\) real.
For rank-one support differences \(G\) is a primitive monomial minus a fixed nontorsion circle value up to a unit.
The same nonzero differential and finite list of character exclusions hold in that case.
No contradiction with such a fixed value is needed.

At \(z=\zeta\exp(w/M_i)\), exactly the \(e\) identical remaining factors vanish identically on the chosen component in the first denominator.
Away from \(G=0\) each copy contributes \(\omega(\exp w-1)\) in the convention of v219.
The coefficient of order \(-e\) in the first fraction is therefore \(U_I/(\omega^e G H D_*)\) on this neighborhood, with \(U_I,H,D_*\) bounded away from zero.
Replacing \(\mathbf X^a-\omega^{-1}\) by \(1-\omega\mathbf X^a\) multiplies it by the nonzero scalar \(-\omega\).
In the second fraction each identically vanishing binomial contributes an inverse Laurent series starting at order \(-1\) with scalar coefficients, possibly depending on unbounded scale ratios.
Every other inverse uses only finitely many powers of fixed nonvanishing denominators at the orders needed.
The second contribution therefore belongs to one fixed finite-dimensional space of continuous functions across \(G=0\).

Since the original poles are simple and \(dz/dw=\zeta/M_i\) at zero, the sum of these coefficients is zero for \(e>1\) and \(M_i r_\zeta(F_i)\) for \(e=1\), including zero at a regular point.
Averaging with \(1/M_i\) uses precisely the assumed variation.
For fixed cutoffs supported away from \(G=0\), unbounded supremum norms of the second contributions on a closed box would yield a normalized uniform limit of norm one vanishing off the zero set by the grid bound and full support.
The complement of \(G=0\) in the open box is dense in its closure by the nonzero derivative, contradicting norm one.
Thus a subsequence of the unscaled contributions converges uniformly to a bounded function.
Passing first with fixed cutoffs and then increasing them to one off the zero set gives absolute integrability of the sum by monotone convergence.
Opposite face signs and bounded slope force reciprocal-distance divergence along every crossing segment even after deleting the zero.
Tonelli on the angular box, or the one-dimensional integral alone, contradicts integrability since the component has positive mass.
This justifies division one occurrence at a time through finitely many extractions.

### The initial block and every principal part

The normalized specialized denominator \(PC_0D\) is integral of constant term one.
Multiplication by the integral Taylor germ of \(F\) gives the specialized Laurent numerator \(U\), so it has no negative powers and all its coefficients are integers.
Distinct support terms specialize distinctly eventually.
A negative fast exponent would give a negative power, and every positive fast exponent lies beyond all slow terms on a tail.
The \(Z\)-constant block of this **original** numerator therefore specializes to an integral polynomial \(A_0\) of degree \(O(d)\).
Its length is bounded by the sum of the absolute coefficients on the fixed support of \(U\).
There is no integrality claim about intermediate divisions over \(\overline{\mathbb Q}\).

Every nonempty selection of fast factors contributes strictly positive total \(Z\)-exponent when their nonconstant terms are chosen.
Thus \([Z^0]D=1\), and coefficient extraction in (9) is legitimate modulo \(G(Y)\).
At the marked tuple \(x=\xi^u\) this gives
\[
             U(x)=D(x)U_1(Y(x))=D(x)A_0(\xi)\ne0 .
\]
Indeed \(D(x)\ne0\) by infinite order and \(U(x)\ne0\) because the specialized denominator has a simple zero at an actual pole.
This excludes an empty or cancelled initial block.
After division by \(D(x)\) the two fractions have identical numerator values over the same simple denominator \(PC_0\) there.
Rationality transports equality of principal parts to every conjugate.
Repeated torsion poles of \(F_0\) and a polynomial part at infinity cause no problem.

### The varying period bound

The multipliers taking \(f\) to \(g,b\) are \(W(\zeta^{-1})\) and \((PW)(\zeta^{-1})\), respectively.
Thus \(\|g\|_{A_N}\le B\ell(W)\) and \(\|b\|_{A_N}\le B\ell(PW)\) are bounded by (6).
Since \(W\) is integral and \(P(S^{-1})=S^{-d}P(S)\), the sequence \(b\) is integral.
If \(b=0\), nonvanishing of \(P\) on the grid forces \(g=0\).
Otherwise Sanders applied to \(b\) gives (10) with \(q_i\mid N\).
Each representative lies between zero and \(q_i-1\).
Clearing these boundedly many binomials and using \(W/(PW)\) bounds both integer lengths independently of \(N\).
The resulting function vanishes at infinity and has integral Taylor coefficients at zero.
Repeated grid denominators in a presentation can only yield simple poles in the sum.

At \(\zeta^{-1}\) the normalized residue of \(1/(1-\zeta z)\) is \(-1\), so \(r_{\zeta^{-1}}(F)=-\widehat b(\zeta)/P(\zeta^{-1})=-\widehat g(\zeta)\), also zero at a regular point.
These account for all torsion principal parts and the absolute sum of the normalized residues is \(\|g\|_{A_N}\).
With no nontorsion pole the difference \(F-Z_g\) is a polynomial vanishing at infinity, hence zero, and \(g\) is integral by periodicity.
Otherwise rationality and irreducibility give the complete simple orbit of \(P\) and (7) applies.
At each root of \(P\) the principal parts of \(F_0\) and \(F\) coincide, and at each torsion point those of \(F\) and \(Z_g\) coincide.
Thus \(C_0(F_0-F+Z_g)\) is a polynomial since \(C_0\) clears every possible torsion multiplicity of \(F_0\).
Both \(A_0/P\) and \(C_0F\) have integral series at zero.
Consequently \(C_0Z_g\) is integral in sufficiently high degrees.
Only beyond the initial convolution boundary do these coefficients automatically equal \(C_0(S^{-1})g(n)\).
Periodicity then gives integrality at every bilateral index.

Taking \(C_0=1\) when \(g\) is integral, apply the torsion divisor bound to the short polynomials \(PC_0,W\).
The combined binomials cover \(C_0W\) with all multiplicities, even at shared zeros.
Their number is bounded and their exponents are \(O_B(d)\).
Reversing the shifts costs a sign and an invertible integral shift, so the period lemma applies directly to \(f\).
The singleton indicator has coefficients \(1/N\), norm one, real period \(N\) and integral values.

### The corrected trace and the height estimate

Clearing the first \(d\) rational trace values by \(M\) works bilaterally by the two unit end coefficients.
The recurrence permutes states modulo \(M\), including \(M=1\).
Poisson probabilities in the open disk and point masses on its boundary give a measurable kernel preserving nonnegative moments and contracting variation.
For its circle output \(\eta\) the input to v190 is \(Mt_{n+1}\) and \(z\,d\eta\), starting at \(n=0\).
This requires neither integrality at zero for the original correction nor negative moments of a disk measure.

For the atomless part the Cesàro geometric kernel is bounded by one and tends to zero off the diagonal, null for the product variation.
Dominated convergence gives vanishing mean square and exceptional indices of density zero.
The summable atoms have uniformly accurate almost periods with bounded gaps in the residue period lattice by finite approximation and compactness.
Translates of each bilateral index thus reach good nonnegative indices at every tolerance.
Closedness of the integers gives the bilateral congruence for the atoms alone.
Their moments lie in \(M^{-1}\mathbb Z\), so uniform accuracy below \(1/M\) gives an exact period.
Fourier uniqueness forces support on the corresponding finite root group.
Undoing the shift gives a real \(f\) with Fourier norm equal to the surviving variation, including period one for empty support.
Now \(t+f\) is integral on \(\mathbb Z\), hence so is \(P(S)f=P(S)(t+f)\) by the trace recurrence.

The corrected trace germ in v227 has integral coefficients including the constant.
Its nonzero conjugate weights give distinct simple poles at the inverse roots, precisely the original orbit, disjoint from the torsion nodes.
The normalized residues are the negatives of the weights.
For v201 the disk part includes all nonexpanding conjugates together with the correction, and the combined variation including expanding weights is at most \(2B\).
On radii tending to one avoiding pole moduli, reflection of the exterior terms gives a constant and two transforms at nodes strictly inside the disk for each radius.
For each of at most eight positive pieces of mass \(b\), the transform \(J\) has positive real part.
The inequality \(|J|^{1/2}\le\sqrt2\,\Re\sqrt J\) and the mean value at zero give the bound \(\sqrt{2b}\).
The interior pole sum is at most \(\mu\), so one may use
\[
            H=B+2\log\bigl(1+(1+8\sqrt2)\sqrt{2B}\bigr).
\]
Blaschke cancellation and the Poisson majorant yield real bounded analytic pairs by symmetry of the integral germ.
The denominator constant is at least \(e^{-H}\).
Diagonal coefficient convergence preserves the energy bound on finite partial sums and gives the product identity coefficientwise.
The first nonzero coefficient test and the rounding argument above thus supply both integer lengths before reduction, with no restriction on the degree of \(a\).

Applying (7) now bounds \(J(P)\) by the implication from a short cyclotomic multiple in v199.
Indeed the logarithms of the rotated binomials for \(C_0\) have the same finite \(L^1\) norm as \(\log|1-z|\) by invariance of circle probability.
This controls the negative logarithm of the correction even at circle singularities in the integral.
Theorem 1 applies with an enlarged common budget.
Since \(t\equiv-f\) modulo one, both product integrality and the least period transfer to \(t\).
A real period \(q>0\) would force every \(\sigma a((\sigma\alpha)^q-1)\) to vanish by the first \(d\) Vandermonde equations, which is impossible.

At \(\alpha^{-1}\) the normalized residue is
\[
           -a=\frac{\alpha A_0(\alpha^{-1})}
                            {P'(\alpha^{-1})C_0(\alpha^{-1})}.
\]
Differentiating reciprocity gives \(P'(\alpha)=-\alpha^{d-2}P'(\alpha^{-1})\), hence \(P'(\alpha)a=\alpha^{d-1}A_0(\alpha^{-1})/C_0(\alpha^{-1})\) as in (12).
For \(\ell(A_0)\le K\) the archimedean triangle bound contributes at most \(\log K\) beyond \(\deg(A_0)h(\alpha)\) in the averaged height, and integrality adds no such term at finite places.
Apply (5) to \(PC_0\) at \(\alpha^{-1}\).
The resulting bound and \((d-1)h(\alpha)\le\mu\) give (3).

### Common costs and the limit of the conclusion

The numerator and denominator of the two-term quotient are nonzero.
The product and difference inequalities give
\[
 h(\alpha^N-1)\ge Nh(\alpha)-\log2,\qquad
 h(\alpha^{h_0}(\alpha^{h_0}-1))\le2h_0h(\alpha)+\log2 .
\]
Using \(h(x/y)\ge h(y)-h(x)\) and \(N=4h_0+1\) gives \((2h_0+1)\mu/d\le h(P'(\alpha)a)+2\log2\), bounded by (3).
The integer polynomial \(PC_0\) has bounded support by its length and positive total logarithmic measure \(\mu\) unchanged by the cyclotomic factors.
DS17, Theorem 2 gives the needed uniform lower bound for \(\mu\) in this family, proving \(h_0\le C'(B)d\).

With \(H=X^{h_0}(X^{h_0}-1)\) and \(N=4h_0+1\), the conjugate weight sum is exactly \(A_{h_0}\).
The monic modulus \(P(X)(X^N-1)\) has distinct nodes and derivative \(N\zeta^{-1}P(\zeta)\) at each grid node.
The top coefficient of the integral remainder in v225 (10) therefore gives the correction with weights \(\zeta(H(\zeta)/P(\zeta)+Q(\zeta))/N\) for every \(n\ge0\).
Its variation equals the cost in (9) there.
Positive indices meet every grid class and reduction of \(Q\) realizes all integer differences by the permutation \(n\mapsto -n-1\).
The Fourier norm dominates each coordinate, so only finitely many integer differences can match or improve on \(Q=0\) and the minimum is attained.
Both costs must be bounded for the same polynomial and index.
The arbitrary disk assertion requires no grid restriction.

The argument uses the full integral \(P\), its exact quotient identities and the actual pole, beyond the deficient rational observations of C910 v16.
For mixed records the proposed test in v225 (13) may restrict to \(d\le h_0\le C d\) at a fixed common budget.
This gives no supply of indices and no corresponding hyperbolic restriction.
The exact negation of (13) requires, for every finite \(K\ge0\), a record \(P\) in its stated class for which every \(h\ge d\) with \(A_h\le1\) has \(B_h>K\).
That negation would defeat the proposed estimate and would not establish positive total measures tending to zero.
Neither alternative of G0001 is settled.

### Sources and earlier coverage

I found the source identifications and applicability sufficient at the scopes below.
I checked the cited external statements directly or through their recorded inspections and accept them at statement and applicability depth without a new full audit of their proofs.
Evertse's account identifies Mann's result, whose rational order bound is proved locally.
I did not inspect Mann's original proof.
The Wiener attribution identified in R1940 is present in v190, and the later normalization credit in v201 follows the short relation used here.

The pre-assessment texts of C147 v219 and C917 v225 reproduce the candidate digests in R1964 and R1940.
Omitting only the repeated simple-pole qualification in the opening of v217 and only the later attribution line in v201 in memory recovers the R1962 and R1477 digests respectively.
The full current v199 matches the digest recorded in R1938.
Its pre-assessment text differs from the R1473 digest, so I checked the present pair estimate and the needed direction of its criterion directly and used R1473 only for corresponding reasoning.
R1964 covers the earlier division under the hypotheses of v219.
I checked its use at bounded degree and rank one and the initial block argument here independently.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Periods and indices](../../claims/Yin_C_G0917_v227.md#statement) | All hypotheses and quantifiers of (1)–(3), both period notions, degree and prime-power bounds, two-term consequence and spectrum restriction. |
| [Finding](#finding) | [Polynomial sequences](../../claims/Yin_C_G0917_v227.md#periodic) | Slope argument and induction in (4), restrictions, products, multiplicities and empty list. |
| [Finding](#finding) | [Sparse divisors](../../claims/Yin_C_G0917_v227.md#torsion) | Integral binomial cover, actual exponents and multiplicities, signed factors and (5). |
| [Finding](#finding) | [Cyclotomic completion](../../claims/Yin_C_G0917_v227.md#sparse) | Both lengths and degree in (6), component choice, specialization, normalization and uniformity. |
| [Finding](#finding) | [Principal parts](../../claims/Yin_C_G0917_v227.md#compression) | All of (7)–(9), including denominator scales, grid division, bounded degree, rank one, integrality, noncancellation and conjugation. |
| [Finding](#finding) | [Theorem 1](../../claims/Yin_C_G0917_v227.md#proof) | Signed cosets, (10)–(11), all pole cases, convolution boundary, bilateral integrality, reversal and example. |
| [Finding](#finding) | [Theorem 2](../../claims/Yin_C_G0917_v227.md#trace) | Positive-index assumption, bilateral atomic lift, short presentation, transfer of (1), height and derivative in (12). |
| [Finding](#finding) | [Two-term consequence](../../claims/Yin_C_G0917_v227.md#two-term) | Height lower bound, uniform gap for the multiple, linear estimate, both finite costs and arbitrary disk corrections. |
| [Finding](#finding) | [Scope](../../claims/Yin_C_G0917_v227.md#origin) | Original arithmetic data, previous coverage, mixed window and outstanding existence problem. |
| [Finding](#finding) | [C917 v225 selection](../../claims/Yin_C_G0917_v225.md#decision-bounded-period-of-lifts) | Earlier statement, selected arguments and R1940. |
| [Finding](#finding) | [Fixed polynomial](../../claims/Yin_C_G0917_v225.md#statement) | Mixed spectrum, shift, Fourier convention, least period and singleton comparison. |
| [Finding](#finding) | [Cyclic cosets](../../claims/Yin_C_G0917_v225.md#periods) | Sanders specialization, indices dividing the period and expansion of integer multiplicities. |
| [Finding](#finding) | [Disk corrections](../../claims/Yin_C_G0917_v225.md#disk) | Two-sided recurrence, circle sweep and the shift to nonnegative indices before atomic reduction. |
| [Finding](#finding) | [Grid correction](../../claims/Yin_C_G0917_v225.md#construction) | Weights and costs (9), monic remainder (10), normalized variation, integral differences and existence of a minimum. |
| [Finding](#finding) | [Return indices](../../claims/Yin_C_G0917_v225.md#returns) | The choices of \(N_h,H_h\), the common index and the fixed-input qualification. |
| [Finding](#finding) | [Spectrum boundary](../../claims/Yin_C_G0917_v225.md#hyperbolic) | Fixed hyperbolic comparison and bounded two-term grid cost only. |
| [Finding](#finding) | [Proposed test](../../claims/Yin_C_G0917_v225.md#criterion) | Record class, quantifier order, simultaneous costs in (13) and measure range. |
| [Finding](#finding) | [Negation](../../claims/Yin_C_G0917_v225.md#limits) | Exact failure of the sufficient estimate and its limits for the Task. |
| [Finding](#finding) | [C262 v2 selection](../../claims/Yin_C_G0262_v2.md#decision-complete-retained-adoption) | Rational minimal-relation argument and original self-review only. |
| [Finding](#finding) | [Minimal block](../../claims/Yin_C_G0262_v2.md#statement) | Rational coefficients, coincidences and signs in the first assertion only. |
| [Finding](#finding) | [Order bound](../../claims/Yin_C_G0262_v2.md#minimal-vanishing-order) | Relative cyclotomic degrees and squarefree grouping for a minimal relation. |
| [Finding](#finding) | [C345 v204 selection](../../claims/Yin_C_G0345_v204.md#decision-cyclotomic-resultants-reviewed) | Choice of the argument on exceptional orders and R562 v204. |
| [Finding](#finding) | [Mann attribution](../../claims/Yin_C_G0345_v204.md#orders) | Minimal rational block proof and attribution via Evertse before Lemma 1. |
| [Finding](#finding) | [C147 v126 selection](../../claims/Yin_C_G0147_v126.md#decision-cyclotomic-free-sparse-corrections) | Choice of the torsion divisor argument and R1379. |
| [Finding](#finding) | [Full divisor](../../claims/Yin_C_G0147_v126.md#torsion) | Bordered minors, exact translated root groups, derivative layers, intersections, short supports and signed product. |
| [Finding](#finding) | [C933 v4 selection](../../claims/Yin_C_G0933_v4.md#decision-common-powers-of-conjugates) | Height convention and R1818 only. |
| [Finding](#finding) | [Absolute heights](../../claims/Yin_C_G0933_v4.md#weights) | Extension, embedding and valuation weights, inversion, products, powers and differences before the external inequality. |
| [Finding](#finding) | [C147 v199 selection](../../claims/Yin_C_G0147_v199.md#decision-bounded-pair-height) | Choice of (2), its proof and the implication from bounded length in the criterion. |
| [Finding](#finding) | [Pair height](../../claims/Yin_C_G0147_v199.md#height) | Pair \(P,1\) and unreduced integer presentation of bounded lengths. |
| [Finding](#finding) | [Separation](../../claims/Yin_C_G0147_v199.md#separation) | Poisson majorant, circle roots, real coefficients, energy and first surviving integer coefficient. |
| [Finding](#finding) | [Entropy](../../claims/Yin_C_G0147_v199.md#entropy) | Both rounding estimates, zero variance and the order of the digit and energy choices. |
| [Finding](#finding) | [Shifts](../../claims/Yin_C_G0147_v199.md#supports) | Sumset cardinality, disjoint bands and threshold recursion independent of the locations. |
| [Finding](#finding) | [Exact relation](../../claims/Yin_C_G0147_v199.md#collision) | Joint entropy, discarded tails, nonzero differences and both length bounds. |
| [Finding](#finding) | [Irreducible criterion](../../claims/Yin_C_G0147_v199.md#criterion) | Bounded length of a cyclotomic multiple implies bounded positive logarithmic integral and a gap. |
| [Finding](#finding) | [C147 v158 selection](../../claims/Yin_C_G0147_v158.md#decision-implicit-power-equations) | Location of the interval argument and R1412 only. |
| [Finding](#finding) | [Components](../../claims/Yin_C_G0147_v158.md#linear) | Separate cross-products, nonzero components and span bound only. |
| [Finding](#finding) | [C147 v217 selection](../../claims/Yin_C_G0147_v217.md#decision-short-quotient-residues) | Choice of fixed Laurent presentation and intersection argument, including the opening clarification. |
| [Finding](#finding) | [Earlier hypotheses](../../claims/Yin_C_G0147_v217.md#statement) | Simple poles and residue-degree assumption for comparison only. |
| [Finding](#finding) | [Laurent quotient](../../claims/Yin_C_G0147_v217.md#limit) | Exact relations, fixed basis, cancellation, geometric coprimality, endpoints and widths. |
| [Finding](#finding) | [Vanishing patterns](../../claims/Yin_C_G0147_v217.md#point) | Minimal blocks and Evertse's homogeneous normalization only. |
| [Finding](#finding) | [Nontorsion intersection](../../claims/Yin_C_G0147_v217.md#nontorsion) | Each factor's own width, bounded widths, geometric components, bounded characters and persistence. |
| [Finding](#finding) | [C345 v236 selection](../../claims/Yin_C_G0345_v236.md#decision-sparse-reciprocal-templates-reviewed) | The bounded-character input and R562 v236. |
| [Finding](#finding) | [Bounded character](../../claims/Yin_C_G0345_v236.md#source) | BMZ07 with twists one on every fixed component over the algebraic numbers. |
| [Finding](#finding) | [Geometric factors](../../claims/Yin_C_G0345_v236.md#descent) | Normalized conjugates and the codimension test only. |
| [Finding](#finding) | [C934 v13 selection](../../claims/Yin_C_G0934_v13.md#decision-exterior-separation) | Location of the Laurent factor argument and R1951. |
| [Finding](#finding) | [Laurent gcd](../../claims/Yin_C_G0934_v13.md#proof) | Localization, geometric coprimality and the rank-one exception. |
| [Finding](#finding) | [C934 v14 selection](../../claims/Yin_C_G0934_v14.md#decision-mixed-grids) | Choice of grid arguments and R1950. |
| [Finding](#finding) | [Lattice and torus](../../claims/Yin_C_G0934_v14.md#limits) | Saturation, diagonal coordinates, finite generation, exact containment and character convergence. |
| [Finding](#finding) | [Angular coordinates](../../claims/Yin_C_G0934_v14.md#integrability) | Real local phase and divergence on transverse segments only. |
| [Finding](#finding) | [C934 v7 selection](../../claims/Yin_C_G0934_v7.md#decision-finite-quadratic-minima) | Product approximation and R1939 only. |
| [Finding](#finding) | [Uniform approximation](../../claims/Yin_C_G0934_v7.md#energy) | Unit mass and concentration of finite products of Fejér kernels. |
| [Finding](#finding) | [C147 v219 selection](../../claims/Yin_C_G0147_v219.md#decision-one-circle-pole) | Exact earlier hypotheses, choice of division and R1964. |
| [Finding](#finding) | [Earlier pole theorem](../../claims/Yin_C_G0147_v219.md#statement) | Normalized residues, variation, simple poles and distinction from the power conclusion. |
| [Finding](#finding) | [Specialized factors](../../claims/Yin_C_G0147_v219.md#setup) | Eventual noncollision, width bound, persistence of poles and (3), without the escape assumption. |
| [Finding](#finding) | [Successive divisions](../../claims/Yin_C_G0147_v219.md#scales) | Saturated slow lattice, ordered extrema, (4)–(6), both numerator changes and the full second denominator. |
| [Finding](#finding) | [Greatest remaining exponent](../../claims/Yin_C_G0147_v219.md#grid) | Intermediate lattice, phases, averages with multiplicity, projection of each component and differentials. |
| [Finding](#finding) | [Regular zero](../../claims/Yin_C_G0147_v219.md#regular) | Laurent remainder, all branches, slow characters, fiber exclusions and local real phase, including rank one here. |
| [Finding](#finding) | [Principal coefficients](../../claims/Yin_C_G0147_v219.md#principal) | Local parameter, repeated and earlier factors, continuous finite-dimensional space, cancellation and variation bound (9). |
| [Finding](#finding) | [Singular limit](../../claims/Yin_C_G0147_v219.md#integral) | Compactness after restriction, fixed cutoffs, monotone convergence, divergence and finite iteration. |
| [Finding](#finding) | [Residue-degree boundary](../../claims/Yin_C_G0147_v219.md#residue) | Where v219 first needs the field-degree bound after division, excluded from the present inference. |
| [Finding](#finding) | [Trace application](../../claims/Yin_C_G0147_v219.md#traces) | Presentation before the field-degree test and distinction between (11) there and (2) here. |
| [Finding](#finding) | [Earlier inputs](../../claims/Yin_C_G0147_v219.md#origin) | Location of the torus approximation and provenance of the division. |
| [Finding](#finding) | [C917 v224 selection](../../claims/Yin_C_G0917_v224.md#decision-finite-angle-moments) | Circle kernel and R1935 only. |
| [Finding](#finding) | [Probability kernel](../../claims/Yin_C_G0917_v224.md#kernel) | Measurability, mass one, boundary points and nonnegative moments. |
| [Finding](#finding) | [C147 v186 selection](../../claims/Yin_C_G0147_v186.md#decision-explicit-pisot-return-gaps) | Disk sweep in the unrestricted torsion argument and R1453 only. |
| [Finding](#finding) | [Disk sweep](../../claims/Yin_C_G0147_v186.md#torsion) | Poisson reduction and variation contraction only. |
| [Finding](#finding) | [C147 v190 selection](../../claims/Yin_C_G0147_v190.md#decision-torsion-corrections-for-divided-traces) | General atomic argument and R1464. |
| [Finding](#finding) | [Moment convention](../../claims/Yin_C_G0147_v190.md#support) | Circle moments with \(z_0^n\) starting at \(n=0\), without invoking the prime hypotheses. |
| [Finding](#finding) | [Atomic reduction](../../claims/Yin_C_G0147_v190.md#atomic) | Arbitrary modulus, one-sided input, mean square, almost periods, bilateral congruence and finite torsion support. |
| [Finding](#finding) | [C147 v201 selection](../../claims/Yin_C_G0147_v201.md#decision-total-expansion) | Transform, meromorphic argument, rounding inputs and R1477. |
| [Finding](#finding) | [Moment hypotheses](../../claims/Yin_C_G0147_v201.md#moments) | Distinct expanding nodes, variation including the disk part and integral coefficients from index zero. |
| [Finding](#finding) | [Transform bound](../../claims/Yin_C_G0147_v201.md#transform) | Radii, reflected nodes, positive pieces, square-root estimate and pole cost. |
| [Finding](#finding) | [Meromorphic series](../../claims/Yin_C_G0147_v201.md#poles) | Condition (2), bounded analytic pairs, limiting coefficients and short relation before denominator normalization. |
| [Finding](#finding) | [C910 v16 selection](../../claims/Yin_C_G0910_v16.md#decision-rank-at-an-integral-minimum) | Observation comparison and R1668 only. |
| [Finding](#finding) | [Calibration](../../claims/Yin_C_G0910_v16.md#statement) | Degree-preserving reciprocal input and the limits of a deficient observation. |
| [Finding](#finding) | [Observation rank](../../claims/Yin_C_G0910_v16.md#observations) | Combined rational affine rank on the free coefficient space. |
| [Finding](#finding) | [Further processing](../../claims/Yin_C_G0910_v16.md#filters) | Restriction to calculations determined by the same data. |
| [Finding](#finding) | [R1940](Yin_R_G1940_v1.md#finding) | Independent fixed-polynomial review, cyclic convention, shifted reduction, (9)–(10), hyperbolic comparison and scope of (13). |
| [Finding](#finding) | [Wiener attribution](Yin_R_G1940_v1.md#wiener-source) | CEF19, arXiv v6, Theorem 1.1, p. 1, finite complex measures and endpoint shift, for attribution. |
| [Finding](#finding) | [R532](Yin_R_G0532_v1.md#current-complete-unit-root-block-finding) | Self-review of the local prime-power and squarefree arguments only. |
| [Finding](#finding) | [R562 v204](Yin_R_G0562_v204.md#cyclotomic-resultants) | Independent order calculation for rational blocks with possible coincidences. |
| [Finding](#finding) | [R1379](Yin_R_G1379_v1.md#finding) | Independent review of full multiplicities and signed binomial representation. |
| [Finding](#finding) | [R1818](Yin_R_G1818_v1.md#finding) | Independent review of the height and field normalizations only. |
| [Finding](#finding) | [R1473](Yin_R_G1473_v1.md#finding) | Corresponding pair, rounding and torsion logarithm arguments with the earlier digest limitation. |
| [Finding](#finding) | [R1938](Yin_R_G1938_v1.md#finding) | Matching current full v199 digest and independent review through the nonzero pair. |
| [Finding](#finding) | [R1412](Yin_R_G1412_v1.md#finding) | Independent check of component nonvanishing and exponent span. |
| [Finding](#finding) | [R1962](Yin_R_G1962_v1.md#finding) | Independent review of exact relations, both width regimes, coprimality and the nontorsion intersection. |
| [Finding](#finding) | [R562 v236](Yin_R_G0562_v236.md#finding) | Independent geometric intersection and rank checks. |
| [Finding](#finding) | [Field of definition](Yin_R_G0562_v236.md#scope-of-the-bounded-character-theorem) | Dependence of the character bound on the fixed geometric component. |
| [Finding](#finding) | [R1951](Yin_R_G1951_v1.md#finding) | Independent check of rational descent of a geometric common divisor. |
| [Finding](#finding) | [R1950](Yin_R_G1950_v1.md#finding) | Independent check of lattice reduction, grid convergence and the transverse integral. |
| [Finding](#finding) | [R1939](Yin_R_G1939_v1.md#finding) | Independent product kernel check in the finite-coordinate approximation. |
| [Finding](#finding) | [R1964](Yin_R_G1964_v1.md#finding) | Independent division, variation and trace presentation in v219, subject to the distinctions above. |
| [Finding](#finding) | [R1935](Yin_R_G1935_v1.md#finding) | Independent review of the circle kernel and zeroth moment. |
| [Finding](#finding) | [R1453](Yin_R_G1453_v1.md#finding) | Independent review of the disk sweep and its variation bound. |
| [Finding](#finding) | [R1464](Yin_R_G1464_v1.md#finding) | Independent general atomic reduction for bilateral residues without prime assumptions. |
| [Finding](#finding) | [R1477](Yin_R_G1477_v1.md#finding) | Independent transform and meromorphic estimates through the integer relation. |
| [Finding](#finding) | [Length transfer](Yin_R_G1477_v1.md#uniform-length-of-the-exact-relation) | Energy, separation and collision for the limiting pair. |
| [Finding](#finding) | [R1668](Yin_R_G1668_v1.md#finding) | Independent observation-rank comparison at the stated centers only. |
| [Finding](#finding) | [Measure and height](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Total logarithmic measure, unit-circle zeros, primitive minimum, Kronecker qualification and absolute height. |
| [Finding](#finding) | [Smy08](../../literature/pdf/Smy08.pdf#page=1) | Preprint v2, pp. 322–323, (1)–(5) and the irreducible measure-one case. |
| [Finding](#finding) | [Mahler conventions](../literature/Den09/Yin_U001.md#mahler-measure) | Probability integral and singularities in the earlier mixed convention only. |
| [Finding](#finding) | [Sanders edition](../literature/San20/readme.md#arxiv-v5) | Preprint and theorem locator. |
| [Finding](#finding) | [Fourier convention](../literature/San20/Yin_U001.md#finite-abelian-fourier-algebra-norm) | Average with conjugate character on the group and absolute sum on the dual. |
| [Finding](#finding) | [Signed cosets](../literature/San20/Yin_U001.md#san20-u001) | Theorem 1.1 at fixed norm, applied to the integral difference and to \(b\). |
| [Finding](#finding) | [San20](../../literature/pdf/San20--arxiv-v5.pdf#page=1) | Section 1, pp. 1–2, normalization and Theorem 1.1 for finite abelian groups. |
| [Finding](#finding) | [Cyclotomic arithmetic](../literature/Bel17/Yin_U001.md#bel17-u001) | Rational irreducibility, degrees and integrality for the order and factorization arguments. |
| [Finding](#finding) | [Bel17](../../literature/pdf/Bel17--author-2017.pdf#page=3) | Author notes pp. 3 and 6–7, factorization, Theorem 7, rational degree and Lemma 8 on constant terms. |
| [Finding](#finding) | [Normalized blocks](../literature/Eve99/Yin_U001.md#eve99-u001) | Finite ratio patterns for nondegenerate homogeneous equations with fixed complex coefficients. |
| [Finding](#finding) | [Eve99 theorem](../../literature/pdf/Eve99.pdf#page=2) | Manuscript pp. 2–3, theorem, (2.1) and equivalence up to proportionality. |
| [Finding](#finding) | [Mann's bound](../../literature/pdf/Eve99.pdf#page=3) | Rational statement attributed to Mann's Theorem 1 before Lemma 1. |
| [Finding](#finding) | [BMZ edition](../literature/BMZ07/readme.md#yins-source-edition) | Published text and pagination. |
| [Finding](#finding) | [BMZ07](../../literature/pdf/BMZ07.pdf#page=20) | Theorem 4.1 on pp. 20–21 and field convention on p. 2, trivial twists, arbitrary integral exponents. |
| [Finding](#finding) | [Lattice basis](../../literature/pdf/Hun74.pdf#page=99) | II.1.6, pp. 73–74, subgroups of finite-rank free abelian groups. |
| [Finding](#finding) | [Factorization](../../literature/pdf/Hun74.pdf#page=188) | III.6.11–14, pp. 162–164, content and polynomial unique factorization before localization. |
| [Finding](#finding) | [Torus notes](../literature/Tao10/readme.md#edition) | Author HTML edition and formula conventions. |
| [Finding](#finding) | [Fejér products](../../literature/pdf/Tao10/equidistribution-20100328.html#weyl-equi) | Convolution, product formula and mass in the proof of Proposition 9, qualitative approximation only. |
| [Finding](#finding) | [Measure theory edition](../literature/Tao11/readme.md#edition) | Preliminary text and page mapping. |
| [Finding](#finding) | [Monotone convergence](../../literature/pdf/Tao11--author-preliminary.pdf#page=123) | Theorem 1.4.44, p. 107, increasing cutoff products. |
| [Finding](#finding) | [Dominated convergence](../../literature/pdf/Tao11--author-preliminary.pdf#page=127) | Theorem 1.4.49, p. 111, bounded kernels against finite product variation. |
| [Finding](#finding) | [Product measures](../literature/Tao11/Yin_U001.md#fubini) | Both nonnegative orders, independent of the duplicated display in Theorem 1.7.21. |
| [Finding](#finding) | [Tonelli](../../literature/pdf/Tao11--author-preliminary.pdf#page=216) | Theorem 1.7.15, pp. 200–201, nonnegative Borel functions on finite angular boxes. |
| [Finding](#finding) | [Poisson attribution](../literature/ABR01/readme.md#selected-poisson-attribution) | Disk probability and reproduction of harmonic polynomials, with the moment calculation supplied locally. |
| [Finding](#finding) | [Height reference](../literature/PM26b/readme.md#edition) | Preprint 2612.01833v1 and page mapping. |
| [Finding](#finding) | [Height formulas](../../literature/pdf/PM26b.pdf#page=8) | Lemma 2.1, pp. 8–9, all places, field extension, inversion, powers, differences and products. |
| [Finding](#finding) | [Lagrange interpolation](../literature/Nat26/readme.md#lagrange-interpolation-attribution-20261012) | DLMF §3.3(i), (3.3.1)–(3.3.2), distinct complex nodes. |
| [Finding](#finding) | [Fixed-support gap](../literature/DS17/Yin_U001.md#ds17-u001) | Isolation of zero for total logarithmic measure with at most a fixed number of monomials. |
| [Finding](#finding) | [DS17](../../literature/pdf/DS17.pdf#page=2) | Preprint v2, (3), definition of the class and Theorem 2 on p. 2, applied to \(PC_0\). |
| [Finding](#finding) | [Bibliographic identities](../../literature/references.bib) | Existing entries for the cited works, including Man65 and CEF19. |
| [Finding](#finding) | [Individual decision](../../tasks/Yin_T_G0001_v1.md#decision-resume-adjacent-and-trace) | Active selection and objective only. |
| [Finding](#finding) | [Individual contract](../../tasks/Yin_T_G0001_v1.md#contract) | Primitive normalization, unrestricted degree and limits of a sufficient test. |
| [Finding](#finding) | [Joint contract](../../tasks/Yin_T_G0002_v1.md#contract) | Both alternatives for all nonzero integer polynomials, for scope only. |
| [Finding](#finding) | [Joint decision](../../tasks/Yin_T_G0002_v1.md#decision-initial) | Selection of the common contract only. |
| [Finding](#finding) | [Current allocation](../../strategies/Yin_S_G0001.md#adaptive-allocation) | 15 December 2026 UTC, same-index test, full arithmetic observation and suspended questions. |
| [Finding](#finding) | [Periodic lifts](../../strategies/Yin_S_G0004.md#periodic-lifts) | Context of short representatives at the same marked input only. |
