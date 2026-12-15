---
author: Yin
---

# Quadratic cosets at prime conductor and the level-sixteen test

<a id="finding"></a>
## Independent whole-proof finding

At 2026-12-15T13:03 UTC I found the [C933 v32 statement](../../claims/Yin_C_G0933_v32.md#statement) supported for every prime \(p\equiv1\bmod8\) and every indicated primitive root.
The four rows characterize existence of a common matching sign at level \(16\).
Failure excludes every higher dyadic level, and the primes in (2) alone have natural density \(1/16\) among rational primes.
I read “a single \(c\)” as one choice valid for both cosets.
Uniqueness would be false in the first row.
I found no blocking mathematical or source defect under the common-choice reading.

Yin is the human record author.
I worked in a separate Codex context outside proof development and repair, with no collaborator dialogue, proposer discussion or defense.
I received the fixed locator, digest and requested scope and verified SHA-256 `B1AB46105A2BFC04BC1022314F2968E2FC992191505E0AE8E3CEA182560B9384` before inspecting the candidate.
This finding covers all 14,353 working bytes, lines 1–231 before any subsequent assessment append.
I read the current rules and Task context, then examined the claim, the necessary mathematical passages and source evidence and checked the cases and examples.
I formed my first findings before consulting the earlier assessment decisions and project review conclusions.
I then compared the relevant findings, their relationships and bindings with the versions actually used.
There was no local `mathematics/erratum.md`.
This review makes no Claim or Task decision.

### From the two cosets to the two permutations

The square map has kernel \(\{1,-1\}\) in \(\mathbb F_p^\times\).
Every quotient of order two kills its image, so the kernel of such a quotient is exactly the squares.
The nontrivial character cannot factor through conductor one.
It descends modulo signs and kills two precisely when both \(-1\) and \(2\) are squares.
A primitive eighth root of unity is fixed by \(p\)-power Frobenius for \(p\equiv1\bmod8\), and its square and its sum with its inverse supply the required square roots.
Conversely for \(i^2=-1,\ s^2=2\), the square of \((1+i)/s\) is \(i\), forcing order eight.
Thus inversion and squaring preserve each \(R_C\), and folded doubling permutes each \(E_C\).
The order \(p\) divides no \(N\) in the statement, ruling out zero denominators and ties at the cuts.

Squaring fixes each period \(b_D\) and their sum is one by the geometric series in characteristic two.
Exactly one label \(\sigma\) satisfies \(b_\sigma=1\).
For an exponent \(a\) prime to \(p\), multiplication by \(a\) changes \(cC\) to \(cC\chi(a)\), so its Fourier bit is one precisely for \(\chi(a)=\sigma cC\).
At multiples of \(p\) the bit is zero by even cardinality.
I checked the constant and direction of v25 (4) at \(d=p\).
At \([pj]\), reflection and the permutation \(\delta\mapsto\delta^N\) give the sum of \(\xi^{-n}/(1+\xi)\) over the same root set with \(n=\lfloor pj/N\rfloor\).
At zero each inverse pair contributes one, as it does to the half sum of the Fourier coefficients since its paired exponents exhaust the nonzero residues.
The increment at \(n\ge1\) is the bit at \(n\), leaving the selected indices strictly larger than \(n\), including the empty end interval.
This gives the forward shift \([p]\) in (3) without the sampling assumption \(N\ge4p\).
Varying \(c\) realizes both bits \(\epsilon\) independently of \(C\) for any fixed \(\zeta\).

For v12 (5), multiplying the reflected odd array by \(1+Z^2+Z^{-2}\) gives the two endpoint terms \(Z+Z^{-1}\) in the cyclic polynomial quotient.
The period-three count leaves odd augmentation, hence a unit in the group algebra over \(\mathbb F_2\) of the cyclic group of order \(N/4\).
Indeed \(v_2(3^{2^j}-1)=j+2\) for \(j\ge1\) by successive squaring, and no power of three is \(-1\bmod8\).
At \(16\) the excluded representative is \(5\), and the powers of \(g=[3]\) run through \(1,3,7,5\).
Thus \(B=1+g+g^2,\ B^*=g^2B,\ B^2=g^2\), so v17 (3) gives \(W_{16}(v)=gv^*\).
Inverting the shifted argument yields \(v(3p^{-1}j^{-1})\).

In angular order \(1,3,5,7\), the permutations for \(p=16t+1,16t+9\) are respectively \((1\ 3)(5\ 7)\) and \((1\ 5)(3\ 7)\).
The complete prefix counts \((p-1)/2-\lfloor pj/16\rfloor\) integers.
Its parity vectors are \((t,t,t,t)\) and \((t,t+1,t,t+1)\), each constant on the indicated pairs.
Consequently replacing \(w\) by \(w+z\) preserves the equations for each fixed \(\epsilon\).
Even the set of allowable signs is the same for either prescribed coset and for simultaneous matching.

### Parity, cases and downward projection

A cut contributes an odd number of times to the four-bit sum exactly on \((1/16,3/16)\cup(5/16,7/16)\).
This is \(\|4\theta\|>1/4\), and folded multiplication by four permutes the cuts.
The sum thus equals \(r_C\bmod2\).
The \((p-1)/4\) nonzero numerators are permuted by doubling with exactly \(r_C\) sign reversals.
Cancelling their product gives \(2^{(p-1)/4}=(-1)^{r_C}\) in \(\mathbb F_p\), so the parity is \(\rho\) for either \(C\).

For \(C=1\) a pair sum counts exactly the residues strictly between the samples.
For \(p=16t+1\) the two sums \(I_{1,3},I_{5,7}\) have sum \(\rho\) and must both equal \(\epsilon t\).
For \(p\equiv1\bmod32\) both must vanish, equivalently \(\rho=I_{1,3}=0\), and either sign then works.
For \(p\equiv17\bmod32\) equality alone suffices, equivalently \(\rho=0\), and the common value fixes \(\epsilon\).
For \(p=16t+9\) the sums \(I_{1,5},I_{3,7}\) must equal \(\epsilon t,\epsilon(t+1)\), respectively.
Modulo \(32\), class \(9\) forces the first sum to vanish and class \(25\) forces the second to vanish.
In each case the other sum fixes \(\epsilon\) without a further restriction.
For a concrete check on uniqueness, \(577\) is prime by trial division through \(23\).
Squaring \(1,\ldots,288\) modulo \(577\) gives respectively \(120,84,54,20\) squares strictly between \(577j/16\) and \(577/2\) for \(j=1,3,5,7\).
Both \(w\) and \(z\) vanish in this example.

Reduction of group elements takes the upper \(B\) to the lower one by folding the two odd coefficients at \(j,N-j\).
It respects products, unit inverses and the involution, so it intertwines \(W\).
An upper cut contributes the sum of the tests \(j/N<2\theta\) and \(j/N>1-2\theta\).
Below \(1/4\) the second test is impossible and above \(1/4\) the first is automatic.
This gives the lower cut at \(\|2\theta\|\) without ties.
The Fourier partner is stable too and \([p]\) reduces compatibly, so both arrays project for the same pair.
Iteration excludes all \(N\ge16\) in the dyadic range whenever a row fails, in particular under (2).
It gives no sufficiency above \(16\).

### Density and source coverage

I checked Hun74, Chapter V, §5, pp. 279–281, especially Lemma 5.5 and Propositions 5.6 and 5.10, for the prime-field fixed points and squaring in the finite splitting fields.
In Bel17, pp. 6–7, the irreducibility and degree statements following Theorem 7 apply to the primitive sixteenth root.
Its eight primitive powers are precisely the roots of \(X^8+1\), so \(K\) has degree eight and abelian Galois group.
The automorphism raising \(\xi\) to its third power negates \(\xi^2+\xi^{-2}=\sqrt2\) and commutes with complex conjugation.
If the positive real fourth root \(\alpha\) of two lay in \(K\), its image would be real with negative square.
Hence \([K(\alpha):K]=2\).
Since \(i\in K\), the field \(L\) contains all four roots of \(X^4-2\) and is the indicated splitting field of degree sixteen over \(\mathbb Q\).
The kernel over \(K\) is normal of order two, so its unique nonidentity element \(\tau\) is central.

I checked Mil96, version 4.03, Chapter V, §1, pp. 152–153, including 1.9, for a finite Galois extension at an unramified prime.
Here the base is \(\mathbb Q\), so arithmetic Frobenius acts modulo the chosen upper prime by the \(p\)-th power and the choices give one conjugacy class.
At odd \(p\) the reduction of \(\xi\) has order sixteen since its eighth power is \(-1\).
Distinct powers remain distinct, hence fixing \(K\) is equivalent to \(p\equiv1\bmod16\).
Then \(F(\alpha)/\alpha\) is a sign, and \(\alpha^4=2\) permits division in the residue field.
Its reduction is \(2^{(p-1)/4}\), so (2) selects exactly \(\{\tau\}\) there.

I compared KW22-U001 with the first display of §1 in arXiv v2, p. 1, and in the [journal edition, p. 701](https://www.math.nsysu.edu.tw/~pjwong/stuff/leastprimeALL.pdf#page=2).
For a fixed Galois extension of number fields with group \(G\) and a conjugacy class \(A\), the count of unramified base prime ideals of absolute norm at most \(x\) with Artin class \(A\) is asymptotic to \((\#A/\#G)\operatorname{Li}(x)\) as \(x\to\infty\).
The restriction \(L\ne\mathbb Q\) in the subsequent least-prime theorem does not restrict this classical formula.
The class here is its own inverse and has size one, and base prime ideals have norm \(p\).
Thus its count is asymptotic to \(\operatorname{Li}(x)/16\).
Summing the finitely many classes gives \(\operatorname{Li}(x)\) asymptotically for unramified primes, and the trivial extension gives the same asymptotic for all rational primes.
The difference is \(o(\operatorname{Li}(x))\), and discarding the prime two has no effect on the ratio.
This proves the stated natural density for (2) alone.
I accept these external statements at the checked hypotheses and application scope without a fresh audit of their original proofs.

### Examples and limits

I recalculated the successive squares modulo \(4129\) from \(2^8\) through \(2^{1024}\), obtaining \(256,3601,2141,691,2646,2661,3815,3629\).
Multiplying the last residue by the first gives \(4128\) modulo \(4129\).
At every prime divisor the order therefore divides \(2064=16\cdot129\) but fails to divide \(1032\), forcing its full factor \(16\).
The only prime \(1\bmod16\) below \(65\) is \(17\), and \(4129\equiv15\bmod17\).
This proves primality and (2) beyond the v25 cutoff \(4095\).
For \(73\), trial division through \(7\) suffices and \(2^9=512\equiv1\bmod73\), giving \(\rho=0\).
The tested integers are \(5,\ldots,22\).
Squaring \(1,\ldots,36\) gives precisely \(6,8,9,12,16,18,19\) there, so \(73\) fails the interval test for class \(9\bmod32\).

The mathematical prefixes of C933 v9, v11, v12, v17, v25 and C910 v16 match the respective digests in R1848, R1855, R1858, R1863, R1871 and R1668.
R1863's qualification about the binomial coefficient in the Vatsal comparison falls outside v17 (3).
I used no rank computation from J211 to infer the new exclusion and did not rerun it.
The multiplier and descent results of v26 and v30 and the comparison in v29 supply context only.
The argument assumes no descent, treats no composite conductor or odd prime index and gives no bound on ideal norms.

At the original reciprocal degree \(2g\), equality of the full values \(Q_1(t_N)\) with \(D_N=N/4>g\) forces equality of the trace polynomials by the minimal degree of \(t_N\).
The triangular substitution recovers \(P\), so this observation has rational rank \(g\) on the free monic reciprocal coefficients.
The binary equations cannot replace that observation.
Negating v11 (6) requires for every \(\varepsilon>0\) fixed \(g,q,f_0\) and one admissible sequence with \(\log\mathrm N J_N<\varepsilon D_N\) eventually on all dyadic levels.
The data can depend on \(\varepsilon\), and all support, prime budget, projected sign and separation conditions persist throughout the required tail.
A strict upper limit below the threshold gives the tail condition, and using the tail condition at \(\varepsilon/2\) gives the strict upper limit below \(\varepsilon\).
Even this negation would supply no realization by integer polynomials.
Neither a uniform positive gap in total logarithmic Mahler measure nor a sequence of positive values tending to zero follows here.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C933 v32 statement](../../claims/Yin_C_G0933_v32.md#statement) | Prime range, primitive root, both sign quantifiers, (1)–(2), all four equivalences, higher exclusions and density. |
| [Finding](#finding) | [Quadratic Fourier partner](../../claims/Yin_C_G0933_v32.md#proof) | Conductor, stability, periods, zero bit, sign orientation and shift in (3). |
| [Finding](#finding) | [Level sixteen](../../claims/Yin_C_G0933_v32.md#kernel) | Coefficient order, unit inverse, (4)–(6), both permutations and common sign. |
| [Finding](#finding) | [Doubling and projection](../../claims/Yin_C_G0933_v32.md#parity) | Cut parity (7), character product, all four cases, necessity and sufficiency at sixteen and exclusion above it. |
| [Finding](#finding) | [Prime density](../../claims/Yin_C_G0933_v32.md#density) | Degree, normal subgroup, Frobenius, unramified classes, all-prime denominator and natural limit. |
| [Finding](#finding) | [Both examples](../../claims/Yin_C_G0933_v32.md#examples) | Successive squares and divisor argument for 4129, trial division and interval enumeration for 73. |
| [Finding](#finding) | [Scope and dependencies](../../claims/Yin_C_G0933_v32.md#scope) | Actual inputs, provenance, common sign, full observation, limits and quantifiers of the negation. |
| [Finding](#finding) | [C933 v25 conventions](../../claims/Yin_C_G0933_v25.md#statement) | Angular representatives, group algebra and transform for dyadic levels from eight. |
| [Finding](#finding) | [Admissible arrays](../../claims/Yin_C_G0933_v25.md#spaces) | Stable sets, reflection, roots, denominators and strict prefix convention at \(d=p\). |
| [Finding](#finding) | [Rank hypotheses](../../claims/Yin_C_G0933_v25.md#test) | The bound \(N\ge4d\) belongs to the sampling test. |
| [Finding](#finding) | [Finite Fourier formula](../../claims/Yin_C_G0933_v25.md#fourier) | Equation (4), constant, endpoints, shift and validity below the sampling bound. |
| [Finding](#finding) | [Projection](../../claims/Yin_C_G0933_v25.md#projection) | Two lifts, both cut cases, transform and persistence for the same pair down to sixteen. |
| [Finding](#finding) | [Finite range](../../claims/Yin_C_G0933_v25.md#range) | Only the stated upper endpoint 4095 for comparison with 4129. |
| [Finding](#finding) | [Selected v25 decision](../../claims/Yin_C_G0933_v25.md#decision-odd-grid-rank-test) | Selection of the formulas and finite range with R1871. |
| [Finding](#finding) | [C933 v17 transform](../../claims/Yin_C_G0933_v17.md#pairing) | Involution, orientation and multiplier in (3) on the coefficient space. |
| [Finding](#finding) | [Selected v17 decision](../../claims/Yin_C_G0933_v17.md#decision-rational-jump-labels) | Scope of (3) and separation from the source qualification. |
| [Finding](#finding) | [C933 v12 coordinates](../../claims/Yin_C_G0933_v12.md#statement) | Angular ordering and one representative per sign pair. |
| [Finding](#finding) | [Group algebra](../../claims/Yin_C_G0933_v12.md#transform) | Coefficient convention, definition of \(B\) and two-lift map. |
| [Finding](#finding) | [Odd coefficients](../../claims/Yin_C_G0933_v12.md#coefficients) | Equation (5), reflection, augmentation and invertibility at the levels used. |
| [Finding](#finding) | [Reduction of the unit](../../claims/Yin_C_G0933_v12.md#projection) | Compatibility of additive and multiplicative reduction for the reflected array. |
| [Finding](#finding) | [Selected v12 decision](../../claims/Yin_C_G0933_v12.md#decision-binary-signature-transform) | Coefficient and projection inputs covered by R1858. |
| [Finding](#finding) | [C933 v9 fields](../../claims/Yin_C_G0933_v9.md#statement) | Dyadic conductors, \(t_N\), real degree and indexing. |
| [Finding](#finding) | [Trace degree and generator](../../claims/Yin_C_G0933_v9.md#proof) | Real degree \(N/4\), order of three modulo signs and the unit criterion. |
| [Finding](#finding) | [Original evaluation](../../claims/Yin_C_G0933_v9.md#transfer) | Only the full trace observation with \(D_N>g\). |
| [Finding](#finding) | [Selected v9 decision](../../claims/Yin_C_G0933_v9.md#decision-dyadic-signatures) | Field and evaluation scope covered by R1848. |
| [Finding](#finding) | [C933 v11 notation](../../claims/Yin_C_G0933_v11.md#statement) | Degree, parity projection and ideal conventions. |
| [Finding](#finding) | [Fixed data](../../claims/Yin_C_G0933_v11.md#signs) | One monic residue polynomial and one initial function with its projected signs. |
| [Finding](#finding) | [Admissibility](../../claims/Yin_C_G0933_v11.md#chains) | All three conditions and the common dyadic tail. |
| [Finding](#finding) | [Tower condition](../../claims/Yin_C_G0933_v11.md#criterion) | Absolute threshold and order of quantifiers in (6), which remains open. |
| [Finding](#finding) | [Exact negation](../../claims/Yin_C_G0933_v11.md#implications) | Upper limit and both directions of the eventual strict inequality. |
| [Finding](#finding) | [Arithmetic observation](../../claims/Yin_C_G0933_v11.md#scope) | Retention of the original full value and limits of the sign data. |
| [Finding](#finding) | [Selected v11 decision](../../claims/Yin_C_G0933_v11.md#decision-compatible-ideal-towers) | Conditional status of (6) and scope of R1855. |
| [Finding](#finding) | [C910 v16 setting](../../claims/Yin_C_G0910_v16.md#statement) | Original degree and class of monic reciprocal observations. |
| [Finding](#finding) | [Rational observations](../../claims/Yin_C_G0910_v16.md#observations) | All field coordinates count jointly on the free coefficient space. |
| [Finding](#finding) | [Cyclotomic rank](../../claims/Yin_C_G0910_v16.md#rank) | Equation (2) with no prefix and one primitive orbit, triangular trace substitution and full rank. |
| [Finding](#finding) | [Selected C910 v16 decision](../../claims/Yin_C_G0910_v16.md#decision-rank-at-an-integral-minimum) | Rank and observation scope covered by R1668. |
| [Finding](#finding) | [C933 v30 comparison](../../claims/Yin_C_G0933_v30.md#quotient) | Prime-index coset equation (12) as motivation only. |
| [Finding](#finding) | [C933 v26 comparison](../../claims/Yin_C_G0933_v26.md#statement) | Four multipliers in (2) as provenance only. |
| [Finding](#finding) | [Odd inverse images](../../claims/Yin_C_G0933_v26.md#extensions) | Identification of the earlier construction only. |
| [Finding](#finding) | [C933 v29 comparison](../../claims/Yin_C_G0933_v29.md#orientation) | Related period calculation only. |
| [Finding](#finding) | [Hun74-U006](../literature/Hun74/Yin_U006.md#hun74-u006) | Chapter V, §5, prime fields, finite extensions and Frobenius convention. |
| [Finding](#finding) | [Hun74 original](../../literature/pdf/Hun74.pdf#page=305) | Printed pp. 279–281, PDF pp. 305–307, especially 5.5, 5.6 and 5.10. |
| [Finding](#finding) | [Bel17-U001](../literature/Bel17/Yin_U001.md#bel17-u001) | Primitive cyclotomic polynomial, irreducibility and degree. |
| [Finding](#finding) | [Bel17 original](../../literature/pdf/Bel17--author-2017.pdf#page=6) | Author notes of 12 April 2017, pp. 6–7 after Theorem 7, applied at conductor sixteen. |
| [Finding](#finding) | [Mil96 Frobenius](../../literature/pdf/Mil96--v4.03.pdf#page=161) | Version 4.03, Chapter V, §1, p. 152, finite Galois extension and unramified decomposition group. |
| [Finding](#finding) | [Mil96 conjugacy](../../literature/pdf/Mil96--v4.03.pdf#page=162) | Printed p. 153, arithmetic power congruence, 1.9 and transitivity over a base prime. |
| [Finding](#finding) | [KW22-U001](../literature/KW22/Yin_U001.md#kw22-u001) | Absolute norm, Artin class, fixed-extension counting asymptotic and natural density. |
| [Finding](#finding) | [KW22 preprint](../../literature/pdf/KW22--arxiv-v2.pdf#page=1) | First display of §1 on p. 1, including applicability to the trivial extension. |
| [Finding](#finding) | [KW22 editions](../literature/KW22/readme.md) | The sole section “Author edition” identifies both versions checked against the [first display of §1 on p. 701](https://www.math.nsysu.edu.tw/~pjwong/stuff/leastprimeALL.pdf#page=2) and the separate hypotheses of Theorem 1. |
| [Finding](#finding) | [R1858](Yin_R_G1858_v1.md#finding) | Independent coverage of v12 (5), unit and group projection only. |
| [Finding](#finding) | [R1863](Yin_R_G1863_v1.md#finding) | Independent coverage of v17 (3) and limits of the separate source objection. |
| [Finding](#finding) | [R1871](Yin_R_G1871_v1.md#finding) | Independent coverage of v25 (4), two projections and the reported finite range. |
| [Finding](#finding) | [R1848](Yin_R_G1848_v1.md#finding) | Independent coverage of v9 degree, generator and full observation. |
| [Finding](#finding) | [R1855](Yin_R_G1855_v1.md#finding) | Independent coverage of v11 admissibility, observation and negation. |
| [Finding](#finding) | [R1668](Yin_R_G1668_v1.md#finding) | Independent coverage of the original-degree rank calculation. |
| [Finding](#finding) | [Individual decision](../../tasks/Yin_T_G0001_v1.md#decision-resume-adjacent-and-trace) | Active individual scope only. |
| [Finding](#finding) | [Individual contract](../../tasks/Yin_T_G0001_v1.md#contract) | Unrestricted objective and distinction between partial progress and a resolution. |
| [Finding](#finding) | [Joint contract](../../tasks/Yin_T_G0002_v1.md#contract) | Full integer-polynomial alternatives with total logarithmic measure. |
| [Finding](#finding) | [Allocation of 15 December 2026](../../strategies/Yin_S_G0001.md#adaptive-allocation) | Classification scope and requirement to retain the original arithmetic data. |
| [Finding](#finding) | [S20 context](../../strategies/Yin_S_G0020.md#multipliers) | Coset test and separate arithmetic cost question only. |
