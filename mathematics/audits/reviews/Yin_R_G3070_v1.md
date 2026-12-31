---
author: Yin
---

# Universal divisibility and nonvanishing on independent algebraic tuples

## Finding

At 2026-12-31T07:36 UTC I completed an isolated independent review for Sheng Yin of the entire working [C1010 v8](../../claims/Yin_C_G1010_v8.md#statement) with file SHA-256 `FD7F240D11619528DF1C70492FDF2167C850C851CB6863BCB26A74C01CB27832`.
I had no role in developing or repairing this proof.
The delegation supplied the problem, coordination facts, earlier adoption identifiers and the requested checks.
I formed my initial findings from the candidate and the mathematical passages of its inputs with assessment histories excluded.
Only then did I consult relevant decisions, earlier findings, source evidence and the cited context.
I used no development dialogue or author defense.

I find the uniform bound (1), the limit of the suprema and the trace polynomial consequence proved under the stated hypotheses.
The same threshold in \(b\) works for all eligible \(H\), with no size restriction on the support, the denominators or \(L>0\).
The conclusion concerns the lower bound on measure obtained by using \(1\) as the lower bound for the absolute integer product.
This review makes no Task determination.

### Algebraic zeros

A nonunit irreducible Laurent factor has at least two terms.
Localization removes coordinate factors, and the primitive product identity permits passage to the fraction field in one variable after removal of contents.
A unimodular substitution transports every multiplicative relation by a bijection of the exponent lattice.
In rank one the primitive direction generates all lattice points on the difference line, so the resulting ordinary factor is irreducible with nonzero constant term.
For a nontorsion root \(\beta\), the valuation of the rational norm of a proposed relation at each new prime equals the degree of \(\beta\) times the corresponding prime exponent.
Those exponents vanish, leaving a relation on \(\beta\) alone.
This works also in one variable with no added primes.
A torsion root forces the cyclotomic factor by rational irreducibility.

In higher rank the endpoints of the segment of forms give different unique minima.
At a transition the tie occurs at a rational parameter because the original separating form distinguishes the two exponents.
Independence of the two restrictions prevents all terms from attaining that minimum.
The primitive last row thus gives positive width and a nonunit bottom coefficient.
An irreducible divisor \(g\) of the bottom coefficient must miss some \(f_j\) with \(j>0\), since a quotient of positive width cannot be a unit.
Removing powers of \(t_1\) gives nonzero constant terms, and the resulting polynomial from \(g\) is primitive over the remaining Laurent ring.
A common divisor of positive degree over the fraction field would descend and contradict the choice of \(f_j\).

The finite avoidance conditions on the remaining prime arguments include a nonzero coefficient of \(f_0\) and both ends of \(g\).
The induction works with an empty list when \(b=2\).
For \(a=G(0)\ne0\) the polynomial \(G(aM_0 k)/a\) lies in \(1+M_0 k\mathbb Z[k]\) and is unbounded on the integers, even for nonmonic \(G\).
A prime divisor outside the excluded list gives a nonzero residue root, where the specialized Bézout identity forces \(f_j\) to be a unit.
The extra prime dividing \(t_1\) detects its exponent separately from the other coordinates, and the progression still avoids the zeros of \(f_0\).
All coordinates are \(q\)-units.

Even if the degree drops at specialization, it remains at least \(j\), and \(f_0(t)\ne0\) excludes a zero root.
Dependence for every adjoined root would force each inverse root to have a positive power in the rational \(q\)-units.
The bounded powers span a finite module over \(\mathbb Z_{(q)}\), and the adjugate argument on a generating set containing \(1\) gives integrality without assuming a free basis.
Expanding \(\prod_\beta(1-X/\beta)\) with multiplicity makes \(f_j(t)/f_0(t)\) integral there, contradicting its negative valuation.
At least one independent algebraic zero therefore exists in this case, and the inverse substitution preserves it.
This proves the exclusion required for (2).
Conversely all factors in (2) are nonzero at an independent tuple, including with repeated factors or an empty product.

### Integral traces and a common local law

Grouping opposite exponents gives a polynomial in the traces by the stated recurrence.
The traces are algebraically independent as functions of the indeterminates, since the leading positive Laurent powers distinguish their monomials.
Permutation invariance therefore gives a symmetric trace polynomial, hence \(D_*\) over \(\mathbb Q\).
Integral values of all the labeled factors of the orbit product make its rational value an integer.

The four auxiliary reductions are compatible with every coefficient class modulo \(p^k\).
At \(q>4b\) the degree \(e\) orbit of a multiplicative generator avoids the branch traces for \(e>1\).
Removing the two branch traces leaves \((q-3)/2\) split and \((q-1)/2\) nonsplit choices, enough even for the fourth prescription.
The separated reductions in the finite Galois splitting field identify the lifted residue actions on both traces and roots.
The first two actions yield double transitivity on pairs, so conjugating the third projected action gives every transposition.
The fourth action belongs to the kernel and flips just one pair.
Its conjugates generate the full kernel, proving the full group and transitivity on roots.
The free choice \(|c_1|>2b\) excludes an orbit lying entirely on the unit circle by the root sum.
Conjugacy excludes torsion and a single flip in a relation would force \(z_i^{2a_i}=1\).
Thus the integral lifts meet condition 1 and continuity gives (3) on the entire local coefficient space, including repeated trace roots.

The degree \(b\) unramified ring uses zero and the Teichmüller digits of order dividing \(p^b-1\).
At two every nonzero representative has odd order.
Arithmetic Frobenius acts by powering these digits, cycles the \(x_i\) and fixes precisely the series with digits over \(\mathbb F_p\).
The trace coefficients therefore lie in \(\mathbb Z_p\).
For fixed signs and permutation the residue exponent gives (5) since \(p\) is coprime to \(p^b-1\).
This is a necessary test for positive valuation, which suffices for an upper bound.

In the next digit calculation the quotient of each changed principal unit by the old one is \(1+p^h u^{p^i}\) modulo \(p^{h+1}\) using any lift in the increment.
Inverting changes the linear sign, and \(2h\ge h+1\) also at the first step.
Removing the \(p\)-part of \(m\) and using primitivity leaves a nonzero polynomial of degree at most \(p^{b-1}\), even when several exponents agree.
Each target thus retains at most a fraction \(1/p\) of the new digits.
The tail bound \(p^{1-h}\) gives probability zero for equality with each target and sums to \(1+1/(p-1)\).
For odd \(p\) the linear binomial term has uniquely least valuation at each powering.
At two both signs start at the same residue and each has expected depth at most two.
The identity \(u_0^2-1=(u_0-1)(u_0+1)\) accounts for both depths, and \(u_0^2\equiv1\bmod4\) makes each subsequent square add exactly one to the valuation of the difference from one.
This gives \(2+2+t-1=t+3\) for \(t\ge1\).
For \(t=0\) the target \(1\) alone suffices.
Divisibility by the monic integral cyclotomic factor now gives (6).

### Orders, support and uniformity

Multiplying the rotated numerator at \(i+1\) by \(p\) subtracts the old first term and adds \(p^b c'_i\).
This gives (8) with the stated sign and the geometric bound, excluding \(p>Q+1\).
At a maximum entry and \(p>\sqrt Q+2\), changing the common sign if needed gives \(p\mid Q+j\) with \(|j|<\sqrt Q\).
Every such integer is positive, including for \(Q=1\).
Their product covers the union over all possible witnesses, even if the maximizing position varies with \(p\).
Its log and the sum of logs below the cutoff are \(O(\sqrt Q\log(2Q))\), while the extra powers cost at most \(\log m\).

For \(Q\le b^8\), \(p^J\ge b^{10}>2Q\) for large \(b\).
The \(J\) preceding zeros force a zero incoming carry by successive division of a bounded integer.
The following zeros would force the nonzero outgoing contribution to be an integer of absolute value below one.
The argument holds for a difference of two arrays as well.
It eliminates singletons.
For two entries on the event in (5), isolation is impossible and there is exactly one short direction since \(2J<b\).
In that direction \(Q(1+p^k)<p^{2J}<p^b-1\), so the rotated integer must vanish before dividing out \(m\).
Primitivity leaves opposite signs with sizes \(p^k,1\) in this order.
The larger entry fixes the prime and distance uniquely, and equal magnitudes never qualify.
The probability is \(1/(2(b-1))\) for that pattern, with all other primes excluded.
In (6) the three weighted costs are bounded by \(\log m,\log A,2\), giving (10).

For \(3\le r<(2J+1)h\) a support with no isolated entry needs two distinct close pairs.
With labels kept distinct the joint probability is at most \((2J)^2/((b-1)(b-3))\) for either intersecting or disjoint pairs, by revealing the last position after the others.
The \(O(r^4)\) choices cost \(O((\log b)^{10}/b^2)\) in total.
Above or at the cutoff the greedy deletion bound gives \(h\) separated positions before any signs are chosen.
Two successful assignments would differ on a nonempty isolated support of size at most \(h\) with entries bounded by \(2Q\).
Thus the conditional probability is at most \(2^{-h}\le b^{-3}\), also for full support.
Summation through \(Q+1\) gives (11) since \(\log(2Q)=O(\log b)\) here.

With \(k\) distinct prime divisors the totient ratio is at least \(\prod_{j=1}^k j/(j+1)=1/(k+1)\), including the empty product.
After division by \(A\varphi(m)/b\), (11) costs \(O((\log b)^{12}/b)\) through equality at \(Q=b^8\).
Above that cutoff the decreasing function \(\log^2(2Q)/\sqrt Q\) bounds the ratio in (9) by \(O((\log b)^2/b^3)\) after including \(b\).
These estimates are uniform in the primitive vector and the order, including \(m=1\).

### Signed samples and the product

Fix \(s\) first.
The deficit in (13) before adding \(B\) tends to minus infinity and is bounded above on every compact interval of \(Q\ge1\).
One \(B\) and a single fixed denominator prime therefore suffice.
C984 v5 supplies the simultaneous inequalities at every sufficiently large \(n\) of C984 v3.
The ratio of consecutive sizes is at most \(2n/(n-1)\) since \(\kappa\log n\) crosses at most one power of two in one step for large \(n\).
The first size at least \(b\) hence lies in \([b,3b]\), including when the power of two changes.

Every ordered signed sample has exactly \(2^{b'-b}(b'-b)!\) completions to a signed permutation.
Padding by zeros preserves the law even with repeated exponents.
The full signed action counts each embedding with the same stabilizer multiplicity and all logarithms are finite by nontorsion.
With \(d'=2b'\le6b\) and \(\sigma\ge s/2\), the first norm estimate gives the constant \(s/96\) in (15).
For two coordinates the ordered count is \(4b'(b'-1)\), and the homogeneous power of the second root has mean log modulus zero.
Dividing the count by \(d'\) gives \(2(b'-1)\).
The distinct pair estimate applies even for equal powers at \(m=1\).
By (13) its numerator is at least \(4(\log Q+2)\), which suffices since \(b'-1\le4(b-1)\) for \(b\ge2\).
This covers the exceptional two entries in (10).
The singleton cost vanishes in the small range, and the two uniform ratios give (17) everywhere else with one threshold depending only on \(s\).

For a fixed prime (6) excludes zeros simultaneously for the finitely many factors and labelings.
The valuation of the full orbit product is nonnegative by (3), and dividing it by the group size counts the rational scalar once and the monomial unit at valuation zero.
Averaging then gives the sum of the factor expectations with their true multiplicities on the same local sample.
This uses no separate integrality of individual factors on that sample.
The prime sums are finite for every \(H\), and \(\sum_p v_p(c_*)\log p=\log|c_*|\) has the required sign even for a denominator.
The common archimedean law has zero mean log modulus on the monomial and dominates the entire remaining sum term by term.
This includes the case of no cyclotomic factors.

For an arbitrary Laurent polynomial the disk argument uses \(w^L H(\ldots,w^{\pm1},\ldots)\), choosing \(w\) inside or on the circle.
Both choices preserve the boundary supremum and cost \(L\) times the absolute log modulus in that coordinate.
Inversion symmetry of \(H\) is unnecessary.
At most one sampled label has modulus different from one.
The nonnegative mean thus gives \(-\log\|H\|_{\mathbb T^b}\le L\sigma\), and \(s<\epsilon/2\) makes \(\sigma<\epsilon\) eventually.
The monomial \(Z_0\) attains rate zero.
For the trace consequence, descending powers in the reciprocal expansion recover integral coefficients by a triangular system with diagonal one.
The leading Laurent vector of \(c^\alpha\) consists of successive tail sums of \(\alpha\), so it recovers \(\alpha\) and has first entry the ordinary degree.
All coordinates obey the same degree bound in absolute value, and the torus realizes every trace list in \([-2,2]^b\).
This gives both asserted equalities.

### Evidence and limits

I checked the scope of R2710 against C984 v5, including its initial conditions on v3 and v4.
The selected decisions for v3 and v4 now cover the required list and the uniform monomial estimate with R2708 and R2709 respectively.
The latter estimate only covers support at least three or \(Q>d^{40}\) in its own dimension.
The finite range transfer in v5 supplies the missing small supports and the stronger two-coordinate inequality.
I used these fixed results at their reviewed interfaces without repeating the underlying construction or the proofs in the original publications.

The recorded source passages support the content identity over a unique factorization domain, the characteristic zero and finite field statements, the residue lift for the finite Galois extension over \(\mathbb Z_{(q)}\), and the finite unramified digit convention.
I accept those inputs at the inspected scopes listed below.
The prime-divisor calculation in C345 v262 is reproduced in full generality as needed here.
For attribution of the general assertion usually called Schur's theorem on prime divisors of polynomial values, the permitted passages give no checked external locator.
That bibliographic point remains for source follow-up and leaves no missing mathematical premise.

Den09 supplies the Haar probability convention.
The root sum follows from the centered formula in Hay59 after removing any power of the variable at zero, with zero boundary correction and with \(\log|a_d|\) retained.
Each inverse pair in a monic input contributes the absolute log modulus of its representative.
The primitive integral version of the rational orbit includes the leading coefficient cost.
The local samples may vary from prime to prime independently of this orbit.
On shrinking strict records a drop in degree under a positive power would give a norm of lower degree whose positive total measure is at most the record minimum, by grouping equal moduli above each embedding.
This excludes torsion quotients of distinct roots.
It supplies neither full signed action nor independence of all representatives.
The specialization used arbitrary independent algebraic tuples, so tests relying on nonvanishing only on units or additional record arithmetic remain outside this obstruction.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1010 v8 context](../../claims/Yin_C_G1010_v8.md#origin) | I checked which hypotheses replace the positive measure threshold. |
| [Finding](#finding) | [C1010 v8 statement](../../claims/Yin_C_G1010_v8.md#statement) | I checked both universal hypotheses, the order of quantifiers, the limiting supremum and the trace consequence. |
| [Finding](#finding) | [Laurent factors](../../claims/Yin_C_G1010_v8.md#factors) | I checked the primitive directions, rank split, norm argument and tied minimum. |
| [Finding](#finding) | [Specialization](../../claims/Yin_C_G1010_v8.md#specialization) | I checked prime avoidance, the two residue requirements, possible degree loss and integrality of inverse roots. |
| [Finding](#finding) | [Trace density](../../claims/Yin_C_G1010_v8.md#density) | I checked the invariant polynomial and full signed orbits in every local coefficient class. |
| [Finding](#finding) | [Local distribution](../../claims/Yin_C_G1010_v8.md#local) | I checked the common Frobenius law and the necessary residue event in (5). |
| [Finding](#finding) | [Conditional valuations](../../claims/Yin_C_G1010_v8.md#digits) | I checked the one-digit fibers, both dyadic targets and all powers in (6). |
| [Finding](#finding) | [Cyclic carries](../../claims/Yin_C_G1010_v8.md#carries) | I checked the rotated recurrence and the union of possible primes in (9). |
| [Finding](#finding) | [Small orders](../../claims/Yin_C_G1010_v8.md#support) | I checked isolation, the exact two-entry probability and both bounds for larger supports. |
| [Finding](#finding) | [Uniform estimates](../../claims/Yin_C_G1010_v8.md#scales) | I checked the totient bound and both ratios in (12), including the cutoff. |
| [Finding](#finding) | [Archimedean sampling](../../claims/Yin_C_G1010_v8.md#sampling) | I checked the availability of sizes, ordered completions, normalizations and uniform domination in (13)–(17). |
| [Finding](#finding) | [Denominator](../../claims/Yin_C_G1010_v8.md#product) | I checked simultaneous valuation, finite summation, the rational scalar and the disk bound. |
| [Finding](#finding) | [Record scope](../../claims/Yin_C_G1010_v8.md#limits) | I checked the total measure comparison and the limits of the two hypotheses on strict records. |
| [Finding](#finding) | [Trace notation](../../claims/Yin_C_G1010_v2.md#statement) | I checked the trace lift, norm and pointwise comparison used for context. |
| [Finding](#finding) | [Inverse pairs](../../claims/Yin_C_G1010_v2.md#roots) | I checked exact ordinary degree, torus image and the non-strict part of (8) for either orientation. |
| [Finding](#finding) | [Threshold comparison](../../claims/Yin_C_G1010_v6.md#statement) | I checked the positive threshold in the earlier simultaneous assertion. |
| [Finding](#finding) | [Prime divisors](../../claims/Yin_C_G0345_v262.md#labels) | I checked the integer substitution for excluding an arbitrary finite prime list. |
| [Finding](#finding) | [Local model](../../claims/Yin_C_G0904_v277.md#local) | I checked the order and digit action of arithmetic Frobenius on the finite unramified ring. |
| [Finding](#finding) | [Degree records](../../claims/Yin_C_G0933_v35.md#records) | I checked the norm descent under a degree drop and its implication for root quotients. |
| [Finding](#finding) | [List sizes](../../claims/Yin_C_G0984_v3.md#statement) | I checked the power of two defining the sizes and existence at each sufficiently large index. |
| [Finding](#finding) | [Uniform monomial estimate](../../claims/Yin_C_G0984_v4.md#statement) | I checked the hypotheses and range of (3) used inside the rational orbit result. |
| [Finding](#finding) | [Rational orbit](../../claims/Yin_C_G0984_v5.md#statement) | I checked both bounds (1) and (2) on one orbit, distinct labels, parameter order and denominator cost. |
| [Finding](#finding) | [Auxiliary reductions](../../claims/Yin_C_G0984_v5.md#approximation) | I checked the four local prescriptions and the scope of the coefficient approximation. |
| [Finding](#finding) | [Signed group](../../claims/Yin_C_G0984_v5.md#group) | I checked the group generation, transitivity and exclusion of torsion monomials. |
| [Finding](#finding) | [Separation](../../claims/Yin_C_G0984_v5.md#separation) | I checked which two ranges supply the hypotheses for the large monomial estimate. |
| [Finding](#finding) | [Signed norms](../../claims/Yin_C_G0984_v5.md#norms) | I checked the common embedding multiplicity and normalization of the ordered distinct pairs. |
| [Finding](#finding) | [Small supports](../../claims/Yin_C_G0984_v5.md#transfer) | I checked how the finite range and the single and double support bounds complete (1) and (2). |
| [Finding](#finding) | [Cyclotomic polynomials](../literature/Mil22/Yin_U001.md#cyclotomic-degree) | I checked rational irreducibility and degree for every positive order in Lemma 5.9 and Theorem 5.10, Kea Books, pp. 83–84. |
| [Finding](#finding) | [Splitting fields](../literature/Mil22/readme.md#finite-splitting-field) | I checked finite splitting, separability and conjugate orbits over the rationals on pp. 31, 37, 42 and 44–46. |
| [Finding](#finding) | [Symmetric invariants](../literature/Mil22/readme.md#symmetric) | I checked Theorem 5.36 on pp. 99–101 with the coefficient ring equal to the rationals. |
| [Finding](#finding) | [Finite fields](../literature/Mil22/readme.md#finite-fields) | I checked the generator and residue orbit uses of Propositions 4.19–4.20 and their proofs on pp. 65–66. |
| [Finding](#finding) | [Content](../literature/Hun74/readme.md#primitive-products) | I checked the content identity in Lemma III.6.11, pp. 162–163, for the primitive product step. |
| [Finding](#finding) | [Residue action](../literature/The26b/Yin_U001.md#the26b-u001) | I checked the decomposition group and surjectivity in Tags 09EC and 09ED of the October 2026 snapshots. |
| [Finding](#finding) | [Frobenius digits](../literature/Bui15/Yin_U001.md#bui15-u001) | I checked the journal convention in Section 1, p. 246, and the recorded finite restriction including the odd order digits at two. |
| [Finding](#finding) | [Disk maximum](../literature/Sha23/readme.md#polynomials) | I checked the attribution through C1010 v2 to Corollary 7.52, May 2023 notes, p. 88. |
| [Finding](#finding) | [Haar convention](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the integral normalization in arXiv v1, Section 1, pp. 1–2. |
| [Finding](#finding) | [Root sum](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the deduction including leading coefficient, multiplicities and boundary zeros. |
| [Finding](#finding) | [Centered Jensen formula](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the signs and boundary treatment in the TIFR electronic edition, Part I, Section 1.2, pp. 3–4, (1.2). |
| [Finding](#finding) | [R2708](Yin_R_G2708_v1.md#finding) | I checked the scope of the list selection and the simultaneous margins used by C984 v5. |
| [Finding](#finding) | [R2709](Yin_R_G2709_v1.md#finding) | I checked the uniform range of the monomial estimate and the separate status of the example. |
| [Finding](#finding) | [R2710](Yin_R_G2710_v1.md#finding) | I checked the conditional scope of the orbit review against the later selections of both inputs. |
| [Finding](#finding) | [R3034](Yin_R_G3034_v1.md#finding) | I checked the degree and disk argument in the review of C1010 v2. |
| [Finding](#finding) | [R562 v262](Yin_R_G0562_v262.md#finding) | I checked the finite exclusion calculation in the review of the monic example. |
| [Finding](#finding) | [R2211](Yin_R_G2211_v1.md#finding) | I checked the arithmetic Frobenius convention used in the review of C904 v277. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | I checked the descent argument in the review of the strict minimum condition. |
| [Finding](#finding) | [Individual continuation](../../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) | I checked the cited individual continuation as context for the assignment. |
| [Finding](#finding) | [Common objective](../../tasks/Yin_T_G0002_v1.md#contract) | I checked the unrestricted normalization and the scope left unresolved by this comparison. |
| [Finding](#finding) | [Threshold question](../../strategies/Yin_S_G0074.md#defer) | I checked the requested absence of a supplied lower bound. |
| [Finding](#finding) | [Independent tuples](../../strategies/Yin_S_G0074.md#independence) | I checked the integral orbit and algebraic nonvanishing conditions in the comparison. |
| [Finding](#finding) | [Rational comparison](../../strategies/Yin_S_G0060.md#denominator) | I checked the distinction between real norm inequalities and the primitive integer measure. |
