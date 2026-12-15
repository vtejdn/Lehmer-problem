---
author: Yin
---

# Independent review of common torsion subgroups and isolated primes of shifted resultants

<a id="finding"></a>
## Whole-proof finding

At 2026-12-15T10:11 UTC I found both assertions of [C0917 v189](../../claims/Yin_C_G0917_v189.md#statement) supported, including (1)–(3) and the limiting statements.
The passage from the sampled classes to every class up to sign retains the two-class event stated before (1).
For each prescribed finite list, one integral polynomial realizes the isolation properties throughout the specified tower without a measure cap.
These results leave the sampled upper test and both alternatives of the unrestricted Lehmer problem open.

Sheng Yin is the human record author.
I worked as a separate Codex reviewer outside proof development and repair, with no collaborator dialogue, proposer discussion, defense or earlier verdict on this candidate.
Before inspecting it I verified the working-file SHA-256 `7403E40093AFC129BC0BFA899FC04B359B1D32B5FF848F85D4D67D0C8C0921BE`.
This finding covers all 28,917 bytes through line 404 before any assessment append.
I read the assignment, current rules, selected Task, joint contract and allocation, then the candidate, necessary mathematical passages and source evidence.
The v186 argument itself points to R1803.
I formed my first findings before reading the dependency assessments and project review findings, then compared the relevant arguments, bindings and source attributions.
I found no `mathematics/erratum.md` or applicable objection in the maintenance list.
This is a mathematical review without proof-assistant verification, adoption or Task completion.

### The common subgroup and its cost

Full degree of \(\alpha^{j/2}\) gives the rank \(d\) power basis of its order and all \(d\) embeddings of \(\mathbb Q(\alpha)\).
The two multiplication operators there have precisely the two powered lists as eigenvalues.
No equality of the orders at the two powers is used.
Inversion permutes the roots and their product is one, giving monic reciprocal \(F_e\) with \(m(F_e)=e\mu\).
Nontorsion excludes zeros on the complex grid.
The reciprocal phases cancel in \(x_n\) at every embedding, so its fourth power cannot equal any odd power of a primitive \(2n\)-th root.
Since \(X^n+1\) is irreducible of degree \(n>d\), an equality \(x_n=\pm1\) would force \(A=\pm B\), excluded by the unequal measures.

In a common cyclotomic field every automorphism acts by the same invertible exponent on both coordinates.
Thus each generator set, with the exact zeros removed, has an integral rational product.
Every point generates just one subgroup, so separate generator sets can be removed with their full multiplicities even when the groups meet.
As \(2n\) is dyadic, the generators of each graph correspond exactly to \(z^n=-1\).
Inverting the first coordinate alone exchanges the two graphs and contributes the product of \(z^{-4d}\), equal to one.
The two equal integers \(D_{n,k},D_{n,-k}\) therefore come from distinct generator sets.

The two classes modulo eight up to sign have equal probability, and missing either has total probability \(2^{1-m}\), including certainty when \(m=1\).
When both occur, any signed representatives \(u,v\) from different classes have \(\gcd(2n,u-v)\) equal to two or four.
Dividing the two points above \(\zeta_n\) therefore produces a point generating a vertical subgroup containing \((1,\zeta_n^4)\).
The coset \(u+4\mathbb Z\) selects one orientation of each odd class modulo sign.
The \(n/2\) selected graphs are distinct by their points above \(\zeta_n\), proving the integral divisibility.
Every represented prime contributes a zero on one of these generator sets after reversing the shift if necessary.
This gives the radical inequalities with each prime counted once.

For the size bound I checked v188 (7) at the level of ideals.
The minimum of the two orders of \(A(\zeta_n),B(\zeta_n)\) gives the common ideal \(\mathfrak g\), and \((B(\zeta_n))=\mathfrak g\mathfrak b(x_n)\).
At a pole the valuation of \(x_n^4-\zeta_n^k\) is four times that of \(x_n\).
At the unique prime over two a unit has fourth power congruent to one modulo the square of the prime, while \(1-\zeta_n^k\) has order one.
Thus after cancellation the odd numerator norm is multiplied by \((N\mathfrak g)^4 2^\epsilon\) with \(\epsilon\in\{0,1\}\).
For \(s=(\sigma x_n)^4\) and \(e^{i\theta}=\sigma\zeta_n^k\), the lower bound for \(\lvert s-e^{i\theta}\rvert/\max(1,s)\) is \(\lvert\sin\theta\rvert\) by taking imaginary parts before and after rotation.
The product of these bounds is \(2^{2-n}\) by evaluating \(X^n+1\) at both signs of one.
Even after the dyadic subtraction the logarithm of the odd numerator norm is at least \(4nh_n-n\log2\), including the finite part of the height.
Schinzel's corrected linear bound applies over the real field since \(x_n\ne0,\pm1\).
The numerator and denominator ideal norms enter with the same positive exponent \((1-1/\sqrt5)/2\) after clearing the denominator.
Consequently \(4h_n-\log2\ge\log((3+\sqrt5)/4)>0\).
Summing over \(n/2\) graphs proves (1).
Under the cap, Voutier's bound \(\mu>2/(\log(3d))^3\) gives \(j<(M_0/3)(\log(3d))^3\), uniformly \(o(n)\) since \(d<n/2\).
Hence the lower bound divided by \(nj\) diverges on the event, with no corresponding size conclusion for the radical.

### The finite choices and the infinite tower

The trace coordinates retain all \(g\) coefficients by triangularity in degrees \(g,\ldots,2g-1\).
The two parameters in (6) vary possible reductions inside that space.
No lower-rank observation is assumed to recover the input.
For fixed \(b,n,j,r\) the class in (4) is coprime to \(b2^{r+1}\).
The main term in Kedlaya's prime count dominates the error with exponent two at this fixed modulus.
This allows arbitrarily large distinct primes with \(v_2(p-1)=r\), including for \(b=1\).
All roots needed for \(a,\omega\) and the initial preimages split since \(8nj\mid 2^r\mid p-1\).
The fourth roots of \(a^k\) have order \(8n\).

Multiplication of \(1-\beta y\) over \(y^e=z\) gives \(1-\beta^e z\), and the product of those preimages is \((-1)^{e+1}z\).
This verifies (5) with its sign, including \(j/2=1\).
The two preimage orders \(2nj,nj\) separate the trace sets, and a trace identifies only a point and its inverse.
There is no inverse pair over \(a\).
Thus the \(3j/2\) sites are distinct and a single nonzero value in the numerator sets the ratio to \(\omega\).
The displayed basis evaluates to the identity matrix since \(Q'(s)\ne0\) at each site.
The perturbation has degree at most \(3j/2+1<g\), also at the minimum allowed \(g\).
Different free sites have nonproportional linear parts.

For \(\operatorname{ord}(z)=c2^s\), the odd part already divides \(p-1\).
An odd exponent preserves \(v_2(p-1)\) and each squaring adds one because \(p\equiv1\bmod4\).
Thus \(v_2(p^l-1)=r+v_2(l)\), giving orbit length \(q=2^{\max(0,s-r)}\).
Since \(z^q\) is fixed by Frobenius, the \(q\) distinct conjugates exhaust the roots of \(X^q-z^q\).
A zero of \(P\) requires \(q\le d\), so exclusion on \(E\) suffices.
All dyadic preimages stay in the tower, proving the individual nonvanishing for every \(e\) under consideration and excluding common zeros.
At a zero of \(f\), the \(q\)-th iterate of Frobenius fixes \(w=(A(z)/B(z))^4\), so \(v_2(\operatorname{ord}(w))\le r+v_2(q)\).
For \(q\le8d\), both orders divide \(b2^{r+\lfloor\log_2(8d)\rfloor}\).

For \(q>8d\) the dyadic part of \(w\) lies in the group generated by \(z^c\), while its odd part and \(z^q\) lie in the base field.
This gives \(w=Cz^l\) with \(0\le l<q\), so the same \(C,l\) work at every conjugate.
In (7) the coefficient at \(l\) on the right survives as \(C\ne0\) because \(4d<q\).
Hence \(l\le4d\) and \(l+4d\le8d<q\).
Equality now holds before reduction, forcing \(l=0,C=1\) by degree and constant term.
Evaluation at \(a\) contradicts \(a^k\ne1\).
The bound on the size of \(E\) therefore precedes the choice of a sufficiently large prime.

Every \(P(z)\) on \(E\) is a nonzero constant or a nonconstant affine polynomial in the parameters.
For \(z=a^{\pm1}\) the ratio fixes exactly the two zeros in (2).
Away from \(a^{\pm1},a^{\pm2}\), all numerator sites are free, giving degree \(j\) even at repeated traces such as those over \(1\) or \(-1\).
The denominator has degree at most \(j/2\).
At \(a^{\pm2}\) the denominator preimages have order \(nj/2\), distinct from the orders \(nj,2nj\) of the numerator or prescribed sites.
A free denominator factor thus cannot divide the numerator.
This excludes identity for every other pair.
The nonzero product of the exclusions has total degree at most \(\lvert E\rvert+4j\lvert E\rvert^2<p\).
Successive univariate root counts work even for coefficients in the algebraic closure, giving a simultaneous choice in \(\mathbb F_p^2\).
By the monic product formula every individual resultant in the tower is then a unit at the assigned prime.

### Lifting and the two valuations

Among the generators of \(\Lambda_{n,k}\), only the point above \(a\) contributes a zero modulo \(p\), since \(a^{-k}\ne a^k\).
The direction \(R\) in the full coefficient space varies precisely one nonzero numerator factor at \(a\) and fixes the denominator there.
The derivative of the resultant is nonzero modulo \(p\) by the unique zero and the factor \(4A(a)^3\ne0\).
The expansion modulo \(p^2\) therefore excludes exactly one digit.
The opposite resultant has the same valuation by the integral identity.
This concerns valuation simplicity and requires no simplicity assertion in the grid variable.

The coefficient congruences combine over the pairwise coprime squares, even for repeated targets assigned different primes.
The perturbation by \(-MJ_{g-1}\) preserves every congruence.
Since \(X(X+X^{-1}-2)=(X-1)^2\), the monic translate reduces to \(X^{2g}\) modulo \(\ell\) and has constant term \(\ell\bmod\ell^2\), exactly the Eisenstein hypotheses.
The cosine formula gives \(g-1\) disjoint intervals with opposite endpoint signs for all sufficiently large multiples \(M\).
After choosing one root from each interval, the remaining linear factor has real root \(M+O(1)\) by the sum of roots.
Consequently the reciprocal lift has a unique exterior root \(\alpha>1\), its inverse and \(2g-2\) roots on the circle, with \(\mu=\log\alpha\to\infty\).
For each positive power every embedding fixing that power fixes \(\alpha\) by modulus, so separability proves simultaneous degree preservation.

The translate \((1+X)^n+1\) is Eisenstein at two, so \(v_2(\zeta_n-1)=1/n\).
Its power-basis discriminant has absolute value \(n^n\), and the valuations of \((\zeta_n-1)^i\) for \(0\le i<n\) are distinct modulo one in the normalization \(v_2(2)=1\).
This excludes a dyadic denominator in any coefficient of an integral element and proves the full basis used for splitting.
The assigned prime splits into degree-one primes indexed by the grid.
The prime at \(a\) accounts for the entire valuation \(v_p(D_{n,k})=1\) of the norm.
Dividing by the local unit \(B(\zeta_n)^4\) and using the other unit factors in v185 (4) gives valuation one for \(x_n^{4n}+1\).
Conjugation fixes \(x_n\) and transports the valuation to the inverse point with shift \(-k\).

For any finite subgroup in the tower, enlarge the level to contain it and \(\mu_{2n}\).
Reduction at one prime over \(p\) bijects the roots of unity at that level with their reductions because \(p\nmid b2^s\).
It preserves orders without requiring the larger field to split.
The only two lifts of (2) generate the two different graphs and have nonzero characteristic-zero values.
Removing all generators of each present graph leaves an integer product of local units.
Each removed product contributes exactly one to the rational valuation, proving (3), including when both or neither occur.
Minimality gives exactly these two ranks of apparition inside the tower.
Preservation of order and the power relation exclude every other grid and shift modulo sign.

### Scope of the obstruction

In line 386, (3) forces inclusion of at least one of the two graphs for each **sampled** class whose assigned prime is covered.
The conclusion for **all** classes in (1) follows on the stated event, even with subsequent sign and subgroup choices.
An unconditional reading would fail for repeated draws of \(1\), since \(\Lambda_{n,1}\) alone covers the prime assigned to that class and misses both graphs for \(3\).
For a finite list containing all classes on each prescribed grid, the unrestricted prime thresholds permit \(\log p_i>Cn_i j\) simultaneously.
All individual dyadic resultants on the tower are units there.
Thus the common order and power identities alone cannot give the proposed support inclusion or a uniform bound of that scale for the omitted weight.

For fixed \(0<M_0<(\log2)/8\), maximality gives \(M_0/3<j\mu\le2M_0/3\) eventually on a shrinking sequence.
The test uses \(\lceil\sqrt n\rceil\) draws with replacement and all represented rational primes above \(n^2j\), each once.
If the supremum of the probabilities in the last display of v189 has positive upper limit for some fixed \(A_0\), any strictly smaller positive number works on a subsequence by choosing one grid at each term.
Attainment of the supremum is unnecessary.
Conversely a common positive lower bound on such a subsequence precludes convergence of that supremum to zero.
This verifies the exact negation with one genuine shrinking sequence and every fixed \(A_0>0\).
The large-measure examples only disprove the unrestricted support mechanism.
Neither a failure of that mechanism nor the large size of a full integer supplies the required sequence.

### Sources and limits of reliance

I checked Silverman's published article against its bibliographic entry and read the definition, Propositions 1 and 4, the rank convention, the proof of Proposition 1 and Theorem 6(a)–(d) with its proof.
The integral domain here is \(\mathbb Z\), the dimension is two and \(f\) is a nonzero integral polynomial.
The direct generator calculation uses the same omission of exact zeros.
Theorem 5 has weight \((\log p)/p\) and a constant depending on \(f\), and serves only for comparison.
I also checked Hungerford III.2.25–26 for the two explicit congruence constructions.
Distinct linear ideals over \(\mathbb F_p\) are comaximal, and the integer moduli are pairwise coprime.
I checked the finite interpolation formula directly over the prime field.
The DLMF reference below records the corresponding real or complex formula only.

I found the source identifications and applicability sufficient at the scopes bound below.
I reused the other source inspections at statement and applicability depth without a new full audit of external proofs.
After normalizing to LF and one final newline, the pre-assessment texts of C0910 v16 and C0917 v185–v188 match the candidate digests in their selected reviews.
Those for v42, v183 and v184 differ.
I checked the current field, ideal, height and powered-root passages directly against the reasoning in the corresponding findings.
No previous finding is extended to changed text by its locator.
The numerical hypotheses in v185–v186, the probabilistic lower bounds in v187 and the universal divisibility theorem in v188 supply no premise of (1)–(3) or of the logical negation above.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Fixed candidate](../../claims/Yin_C_G0917_v189.md) | All 404 lines at the verified working-file digest, before any assessment. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0917_v189.md#statement) | Full domain, powered lists, common order, both assertions and all qualifications. |
| [Finding](#finding) | [Graphs](../../claims/Yin_C_G0917_v189.md#graphs) | Definition, sampling, event, signs, multiplicities, (1), radicals and comparison with \(nj\). |
| [Finding](#finding) | [Isolation](../../claims/Yin_C_G0917_v189.md#isolation) | Fixed odd \(b\), all finite lists and thresholds, individual resultants, (2)–(3), simplicity and exclusions. |
| [Finding](#finding) | [Sources](../../claims/Yin_C_G0917_v189.md#source) | Provenance, earlier constructions, Silverman conventions and comparison limits. |
| [Finding](#finding) | [Generator products](../../claims/Yin_C_G0917_v189.md#proof) | Integrality, orientations, signed sampling, divisibility, height floor and growth under the cap. |
| [Finding](#finding) | [Local construction](../../claims/Yin_C_G0917_v189.md#local) | Prime class, (4)–(6), preimage traces, prescribed quotient and free coefficients. |
| [Finding](#finding) | [Tower](../../claims/Yin_C_G0917_v189.md#tower) | Frobenius orbit, both cutoffs, nonvanishing for all dyadic powers and reduction in (7). |
| [Finding](#finding) | [Avoidance](../../claims/Yin_C_G0917_v189.md#avoidance) | All exceptional sites, nonidentity of each factor, simultaneous choice and unit resultants. |
| [Finding](#finding) | [Lift](../../claims/Yin_C_G0917_v189.md#lift) | Derivative in the full space, prime squares, one integral polynomial, signature and all power degrees. |
| [Finding](#finding) | [Valuations](../../claims/Yin_C_G0917_v189.md#valuation) | Both split primes, products over arbitrary subgroups in the tower, minimality and exclusion on other grids. |
| [Finding](#finding) | [Limits](../../claims/Yin_C_G0917_v189.md#limits) | Scope of line 386, thresholds, missing support, size versus radical and exact negation of the upper test. |
| [Finding](#finding) | [C0917 v188 statement](../../claims/Yin_C_G0917_v188.md#statement) | Grid, shifts modulo sign, cutoff, admissibility and distinct-prime weight. |
| [Finding](#finding) | [C0917 v188 source](../../claims/Yin_C_G0917_v188.md#source) | Role of the sampling question and earlier lift, for provenance only. |
| [Finding](#finding) | [C0917 v188 products](../../claims/Yin_C_G0917_v188.md#products) | All trace coordinates, preimage identity (5), uncentered resultant (6) and opposite orientations. |
| [Finding](#finding) | [C0917 v188 radical](../../claims/Yin_C_G0917_v188.md#radical) | Nonvanishing and the represented-prime inclusion in (1). |
| [Finding](#finding) | [C0917 v188 size](../../claims/Yin_C_G0917_v188.md#size) | Ideal factorization (7) and the lower estimate per shift without a cap. |
| [Finding](#finding) | [C0917 v188 lift](../../claims/Yin_C_G0917_v188.md#lift) | Comparison of the local digit, translated Eisenstein condition, exterior root and split valuations. |
| [Finding](#finding) | [C0917 v188 divisibility](../../claims/Yin_C_G0917_v188.md#divisibility) | Universal divisibility in the coefficient ring as a comparison only. |
| [Finding](#finding) | [C0917 v188 application](../../claims/Yin_C_G0917_v188.md#application) | Sample convention, measure restriction and quantifiers in the negation. |
| [Finding](#finding) | [C0917 v187 statement](../../claims/Yin_C_G0917_v187.md#statement) | Definition of shifts and simplicity at the split prime, independent of the subsequent estimates. |
| [Finding](#finding) | [C0917 v187 source](../../claims/Yin_C_G0917_v187.md#source) | Boundary of higher \(abc\) use in the earlier results only. |
| [Finding](#finding) | [C0917 v187 test](../../claims/Yin_C_G0917_v187.md#test) | Maximal power, grid choices, sample size, unfiltered prime weight and subsequence test. |
| [Finding](#finding) | [C0917 v186 statement](../../claims/Yin_C_G0917_v186.md#statement) | Powered pair, actual quotient without cancellation and grid domain. |
| [Finding](#finding) | [C0917 v186 inputs](../../claims/Yin_C_G0917_v186.md#inputs) | Inequality (3) for \(x\) alone, using the corrected linear specialization. |
| [Finding](#finding) | [C0917 v185 statement](../../claims/Yin_C_G0917_v185.md#statement) | Local notation with \(T=4\), \(M=4n\), and order \(8n\). |
| [Finding](#finding) | [C0917 v185 proof](../../claims/Yin_C_G0917_v185.md#proof) | Integral basis, split prime ideals and their residue degrees. |
| [Finding](#finding) | [C0917 v185 valuations](../../claims/Yin_C_G0917_v185.md#valuations) | Factorization (4), unique positive factor and its order. |
| [Finding](#finding) | [C0917 v184 statement](../../claims/Yin_C_G0917_v184.md#statement) | Single level in family (II) with \(a_0=j/2\) and \(n_0=n\). |
| [Finding](#finding) | [C0917 v184 norms](../../claims/Yin_C_G0917_v184.md#norms) | Full root lists, measure scaling, common phase and exclusion of both signs of one. |
| [Finding](#finding) | [C0917 v183 statement](../../claims/Yin_C_G0917_v183.md#statement) | Height, denominator ideal, odd numerator and (1) at \(T=4\). |
| [Finding](#finding) | [C0917 v183 valuations](../../claims/Yin_C_G0917_v183.md#valuations) | Denominator exponent, unique dyadic prime and (4). |
| [Finding](#finding) | [C0917 v183 height](../../claims/Yin_C_G0917_v183.md#height) | Sine product and the absolute error with finite places included. |
| [Finding](#finding) | [C0917 v42 statement](../../claims/Yin_C_G0917_v42.md#statement) | Dyadic conductor and valuation convention only. |
| [Finding](#finding) | [C0917 v42 field](../../claims/Yin_C_G0917_v42.md#field) | Minimal polynomial, embeddings, real field, ramification at two and integral power basis. |
| [Finding](#finding) | [C0910 v16 statement](../../claims/Yin_C_G0910_v16.md#statement) | Reciprocal degree and domain of the observation comparison. |
| [Finding](#finding) | [C0910 v16 observations](../../claims/Yin_C_G0910_v16.md#observations) | The \(g\)-dimensional space of free coefficients and the scope of the rank restriction. |
| [Finding](#finding) | [C0917 v188 decision](../../claims/Yin_C_G0917_v188.md#decision-universal-resultant-divisibility) | Current selection of the product, radical, size, lift and application passages. |
| [Finding](#finding) | [R1832](Yin_R_G1832_v1.md#finding) | Preimage products, ideal estimate, local lift, scope of universal divisibility and exact negation. |
| [Finding](#finding) | [C0917 v187 decision](../../claims/Yin_C_G0917_v187.md#decision-recovery-at-sampled-shifts) | Chosen sampling statement, conventions and upper test. |
| [Finding](#finding) | [R1820](Yin_R_G1820_v1.md#finding) | Separation of the test from the earlier lower estimate and its external inputs. |
| [Finding](#finding) | [C0917 v186 decision](../../claims/Yin_C_G0917_v186.md#decision-repetitions-at-a-moving-grid) | The height floor in the selected argument only. |
| [Finding](#finding) | [R1814](Yin_R_G1814_v1.md#finding) | Corrected Schinzel exponents for fractions, separate from the conditional estimates. |
| [Finding](#finding) | [C0917 v185 decision](../../claims/Yin_C_G0917_v185.md#decision-distinct-grid-reductions) | Unconditional splitting and valuation steps only. |
| [Finding](#finding) | [R1810](Yin_R_G1810_v1.md#finding) | Integral power basis, splitting and uniqueness of the positive factor. |
| [Finding](#finding) | [C0917 v184 decision](../../claims/Yin_C_G0917_v184.md#decision-tower-intersections) | Selected powered-polynomial calculation and scope of the heading change. |
| [Finding](#finding) | [R1803](Yin_R_G1803_v1.md#finding) | Earlier reciprocal and total measure calculation compared with the current passage. |
| [Finding](#finding) | [C0917 v183 decision](../../claims/Yin_C_G0917_v183.md#decision-reconstruction-at-split-primes) | Selection of the finite and archimedean argument and convention clarifications. |
| [Finding](#finding) | [R1801](Yin_R_G1801_v1.md#finding) | Earlier denominator, dyadic and sine calculations compared with the present argument. |
| [Finding](#finding) | [C0917 v42 decision](../../claims/Yin_C_G0917_v42.md#decision-relative-logarithms) | Selected field calculation and source clarifications. |
| [Finding](#finding) | [R1565](Yin_R_G1565_v1.md#finding) | Earlier dyadic basis argument and field attribution compared with the current text. |
| [Finding](#finding) | [C0910 v16 decision](../../claims/Yin_C_G0910_v16.md#decision-rank-at-an-integral-minimum) | Selected domain and rank comparison for rational affine observations. |
| [Finding](#finding) | [R1668](Yin_R_G1668_v1.md#finding) | Dimension and limitations of the observation criterion only. |
| [Finding](#finding) | [Smy08 smy08-u001](../literature/Smy08/Yin_U001.md#smy08-u001) | Edition and scope of the normalization check, excluding the separate resultant objection. |
| [Finding](#finding) | [Smy08 smy08-height-normalization](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Total logarithmic measure, absolute height with denominators and invariance under field extension. |
| [Finding](#finding) | [Bel17 bel17-u001](../literature/Bel17/Yin_U001.md#bel17-u001) | Cyclotomic minimal polynomial and common action by units for arbitrary ambient conductor. |
| [Finding](#finding) | [Sch73 theorem-2](../literature/Sch73/Yin_U001.md#theorem-2) | Totally real first case of Theorem 2 with the corrected exponents in Sch75. |
| [Finding](#finding) | [Sch73 linear-height](../literature/Sch73/Yin_U001.md#linear-height) | Fractional ideal content and positive bound for nonzero real elements other than the two signs of one. |
| [Finding](#finding) | [Vou96 height](../literature/Vou96/Yin_U001.md#height) | Corollary 2 for the total measure of the original nontorsion root of degree at least two. |
| [Finding](#finding) | [Ked07 siegel-walfisz](../literature/Ked07/Yin_U001.md#siegel-walfisz) | Theorem 4 with fixed reduced class and error exponent two, without any effective threshold. |
| [Finding](#finding) | [Con26d con26d-u001](../literature/Con26d/Yin_U001.md#con26d-u001) | Theorem 4.1 for the two monic translates. |
| [Finding](#finding) | [Sut21c sut21c-u001](../literature/Sut21c/Yin_U001.md#sut21c-u001) | Theorem 6.14 for the full power basis and distinct linear residual factors. |
| [Finding](#finding) | [Hun74 hun74-u006](../literature/Hun74/Yin_U006.md#hun74-u006) | Arithmetic Frobenius and its fixed field in a finite extension. |
| [Finding](#finding) | [DLMF 3.3.1–2](../literature/Nat26/readme.md#lagrange-interpolation-attribution-20261012) | Comparison with the classical basis for distinct real or complex nodes only. |
| [Finding](#finding) | [Hun74, p. 131](../../literature/pdf/Hun74.pdf#page=157) | Theorem III.2.25 for the comaximal linear ideals over the prime field. |
| [Finding](#finding) | [Hun74, p. 132](../../literature/pdf/Hun74.pdf#page=158) | Corollary III.2.26 for the simultaneous integral coefficient residues. |
| [Finding](#finding) | [Sil17, p. 315](../../literature/pdf/Sil17.pdf#page=1) | Author, title, journal issue and DOI of the published edition. |
| [Finding](#finding) | [Sil17, p. 317](../../literature/pdf/Sil17.pdf#page=3) | Table 2 and the definition of the product with exact zeros omitted. |
| [Finding](#finding) | [Sil17, p. 318](../../literature/pdf/Sil17.pdf#page=4) | Proposition 1 on integrality and nested divisibility. |
| [Finding](#finding) | [Sil17, p. 319](../../literature/pdf/Sil17.pdf#page=5) | Proposition 4 and minimality for a rank of apparition. |
| [Finding](#finding) | [Sil17, p. 320](../../literature/pdf/Sil17.pdf#page=6) | Theorem 5 weight and dependence of the constant, for comparison only. |
| [Finding](#finding) | [Sil17, p. 322](../../literature/pdf/Sil17.pdf#page=8) | Proof of Proposition 1 by invariance and integrality. |
| [Finding](#finding) | [Sil17, pp. 323–324](../../literature/pdf/Sil17.pdf#page=9) | Theorem 6(a)–(d), generator formula, integrality, factorization and cyclic case with their proofs. |
| [Finding](#finding) | [Sil17, p. 324](../../literature/pdf/Sil17.pdf#page=10) | Conclusion of the proof of Theorem 6(c)–(d), excluding the later generic theory. |
| [Finding](#finding) | [Individual decision](../../tasks/Yin_T_G0001_v1.md#decision-resume-adjacent-and-trace) | Selected objective for comparison only. |
| [Finding](#finding) | [Individual contract](../../tasks/Yin_T_G0001_v1.md#contract) | Primitive normalization, unrestricted question and completion criteria. |
| [Finding](#finding) | [Joint contract](../../tasks/Yin_T_G0002_v1.md#contract) | Both alternatives for the full integer-polynomial problem, without a completion review. |
| [Finding](#finding) | [Joint decision](../../tasks/Yin_T_G0002_v1.md#decision-initial) | Scope of the common question only. |
| [Finding](#finding) | [Allocation](../../strategies/Yin_S_G0001.md#adaptive-allocation) | 15 December 2026 scope of the upper test and full arithmetic observation. |
| [Finding](#finding) | [S8](../../strategies/Yin_S_G0008.md#signed-frobenius) | Context of the sampled prime estimate and its distinction from the earlier polynomial restriction. |
