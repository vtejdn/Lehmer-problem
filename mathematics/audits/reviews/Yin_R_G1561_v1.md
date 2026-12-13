---
author: Yin
---

# Independent review of integral Taylor coefficients and sparse Laurent quotients

<a id="finding"></a>
## Finding on C0917 v39

At 2026-12-12T23:26 UTC I found **no mathematical gap in (5), (6) or (7)** of the [fixed candidate](../../claims/Yin_C_G0917_v39.md#statement), SHA-256 `A77252DDFE981CBBECF5DBF5D6EA4C53E2489FCEC60FCBB6351359BB562ECC4E`.
I recommend adoption at the three stated scopes.
In (5) all fixed shifts are \(o(m_i)\) and \(\mathcal P(m)\) holds.
In (6) only \(\mathcal P(R)\) is required and divisibility concerns the zero face.
In (7) the bounded presentation is a congruence through \(m_i-1\).
This finding makes no assessment decision and leaves open the unrestricted [Lehmer contract](../../tasks/Yin_T_G0002_v1.md#contract) of [G0001](../../tasks/Yin_T_G0001_v1.md#task-coordination).

I reviewed for Yin as a separate Codex agent outside proof development, with the fixed text, the requested checks, the rules and the necessary mathematical inputs.
I had no proposer discussion or defense.
I formed my findings on v39 and the premises it uses before comparing the earlier reviews identified below.
I checked the project reasoning directly, including the parts of v36–v38 used here.
The review covers the written proofs and their interfaces, without proof-assistant verification.

### Reduction and the passage to Taylor orders

The least term of a product comes uniquely from the two least terms, since increasing either exponent strictly increases the sum.
Normalize the gcd by a Laurent unit so that its least exponent is zero.
Dividing by it leaves both quotients supported in the nonnegative cone and the new denominator with least exponent zero.
Eventual strict comparisons on each finite support give ordinary polynomial specializations, with the gcd and both denominators nonzero at zero.
Thus reduction preserves (4), also for a common integer divisor.
In the Laurent unique factorization domain, \(P/Q=A/S\) with \(S\) an allowed product implies \(Q\mid S\) for the reduced pair by \(PS=AQ\).
The converse follows by multiplying \(P\) by \(S/Q\).
An empty product covers a unit denominator.

The kernel and image of \(\lambda\) are finite free abelian, and lifting a basis of the image gives the splitting.
If the least positive weight of \(Q\) is \(a\), only powers through \(\lfloor h/a\rfloor\) in v38 (1) can contribute at weights at most \(h\).
This works for dense image as well.
After taking \(n\) terms with \(na>h\), the exact geometric remainder is
\[
  \frac{(-1)^n P (Q-Q_0)^n}{Q Q_0^n}.
\]
This remainder and the discarded finite groups have numerator weights strictly above \(h\), with denominators nonzero at zero after specialization.
For \(Q=Q_0\) only the finite expansion \(P/Q_0\) remains.
Take \(\eta>0\) smaller than the minimum excess over \(h\) among the finitely many remaining numerator weights, with no restriction if none remain.
Convergence for these finitely many exponents gives ordinary orders **strictly** greater than \((h+\eta)R_i\).
This proves the inclusive cutoff in (9) without evaluating an infinite expansion term by term.

Normalizing the numerator and denominator of \(C_v\) leaves the difference \(\alpha_v\) of their least exponents.
Changing the lift changes \(\alpha_v\) by the opposite displacement.
For \(v>0\), \(\lambda(\gamma_v)>0\) forces \(\gamma_v>0\), and at zero \(C_0=P_0/Q_0\) gives \(\alpha_0\ge0\) when present.
Differences of shifts for increasing weights have positive weight.
Thus each finite list has the asserted eventual signs and strict order, with \(d_{i,v}/R_i\to v\).
The two normalized polynomials have nonzero constants and degrees \(o(R_i)\).
All alternative fraction representations used here specialize by cross multiplication on fixed finite supports with nonvanishing denominators.

### The translated witnesses

Only finitely many predecessors of a fixed \(v\) occur.
For each previously localized \(D_w\), its denominator product has initial term one, so its numerator has least exponent zero.
With \(b_w\) factors and numerator length \(M_w\), the common denominator has \(b=\sum_w b_w\) factors, length at most \(2^b\) and constant one.
The numerator length is at most \(M=\sum_w M_w2^{b-b_w}\).
All binomial exponents are eventually positive, and both degrees are bounded by \(G R_i\) for a fixed \(G\) depending on these choices.
The empty sum has \(M=b=0\) and denominator one.
Consequently \(R_i^*\) is holomorphic on the disk and integral as a formal Taylor series.

By (4) and (9), the two inequalities at line 161 give
\(K_i-R_i^*\equiv z^{d_i}D_{i,v}\pmod{z^{d_i+h_i}}\).
In particular division by \(z^{d_i}\) gives an integral series, including when \(d_i=0\).
The Euler operator preserves the congruence ideal, and at order \(d_i+j\) the multiplier after normalization is
\[
 \frac{1+(d_i+j)/N_i}{1+d_i/N_i}=1+\frac{j}{N_i+d_i}.
\]
This proves both congruences in (10), removability at zero and \(h_i/(N_i+d_i)\le m_i/N_i\to0\).
At any nonzero disk point subtraction of the holomorphic term and multiplication by a holomorphic local unit preserve every actual pole and its order.

Write \(H,D,c\) for uniform upper bounds on \(\|A_i\|_{H^1},\|B_i\|_\infty\) and a positive lower bound on \(|B_i(0)|\), respectively.
For \(B_i^*=B_i(V_i^*)^2\) one has \(|B_i^*(0)|\ge c\) and \(\|B_i^*\|_\infty\le D4^b\).
The quotient rule gives precisely \(V_i^*\partial U_i^*-U_i^*\partial V_i^*\) in the correction.
Since \(\ell(\partial W)\le\deg(W)\ell(W)\) for \(W\ne0\), the resulting bound is
\[
 \|B_i^* F_i^*\|_{H^1}
 \le 4^b H+D M2^b(1+2G R_i/N_i).
\]
Indeed the scalar divisor is at least one, and removing \(z^{d_i}\) from the vanishing holomorphic numerator preserves its norm by taking the limit of increasing radial means for each fixed \(i\).
Thus \(R_i=O(m_i)\) suffices even at the last scale.
Only the auxiliary polynomials \(U_i^*,V_i^*\) need these degree estimates.
The holomorphic witnesses need not be polynomials.

For fixed \(i,R_i,E\), the compact range of the disk arguments meets only finitely many poles, and each set of angles producing a hit is compact by projection.
The probabilities are therefore defined and unchanged by (10).
If \(h_i=O(L_i)\), every test \(1\le r_i=o(h_i)\) on any subsequence is also \(o(L_i)\).
This gives exactly the inheritance of \(\mathcal P\) used below, including vacuity on bounded horizons.

### Complete agreement and the smaller scales

At rank zero (4) makes the rational constant integral even for \(m_i=1\).
In positive rank the basis maximum \(R_i\) is eventually at least one and is \(o(m_i)\).
The vector \((\nu_i(\gamma_j)/R_i)_{j=1}^r\) has sup norm one.
A convergent subsequence gives a nonzero, nondecreasing \(\lambda\), so \(\operatorname{rank}\Lambda<\operatorname{rank}\Gamma\).
One such limit suffices for divisibility of the fixed \(Q\).

Induct over the locally finite support in increasing weight, starting with the empty predecessor sum.
If \(R_i\) is unbounded, take a subsequence tending to infinity.
For each fixed \(v\), \(h_i=\lfloor\eta R_i/2\rfloor\) is eventually positive and
\((d_i+h_i)/R_i\to v+\eta/2<v+\eta\).
Also \(d_i+h_i\le m_i\) eventually because \(m_i/R_i\to\infty\).
Every fixed kernel element has image \(o(h_i)\) and the restricted homomorphisms preserve eventual positivity.
The translated data satisfy (1), (4) for \(H_v/L_v\), and \(\mathcal P(h)\) by \(\mathcal P(m)\).
The lower rank assertion (5) localizes \(D_v\) and thus \(C_v\), since a monomial is a unit.
This conclusion concerns a fixed fraction, so neither a common cutoff for infinitely many weights nor a uniform complexity bound in \(v\) is needed.

For bounded \(R_i\), any element of the kernel has integer image tending to zero, forcing it to be zero by eventual signs.
Each \(D_v\) is then a rational constant.
Here \(m_i\to\infty\), \(d_i=vR_i+o(1)\) and \(\eta R_i\ge\eta\), so \(h_i=1\) works and the translated constant gives integrality.
This proves the coefficient premise in both cases, with missing coefficients zero.

I checked the [v38 criterion](../../claims/Yin_C_G0917_v38.md#statement) for **all** weights.
For a prime \(\pi\) of \(\mathbb Z[\Lambda]\) avoiding the binomial products, the coefficients lie in the local valuation ring.
If every coefficient of \(Q\) reduced to zero, \(Q\sum C_vY^v=P\) would force every coefficient of \(P\) into the same prime by contraction, contradicting reduction even for integer primes.
An integer grading positive on the finite positive supports exists by strict rational approximation and gives finite convolutions in each degree.
Independent Laurent parameters keep distinct monomials at coincident degrees, so the minimum coefficient valuation still gives nonzero reduction of \(Q^*\).
The substitution \(t_j\mapsto t_jz^{w_j}\) is invertible before localizing the parameters, and \(Q^*(0)=Q_0\ne0\) excludes a common power of \(z\) afterwards.
Thus the univariate Bézout identity over the parameter field yields \(Q^*(S^*U+V)=\pi^e\) after clearing valuations.
The residue series ring is a domain, so \(e\) successive divisions of the second factor yield an integral inverse with constant \(1/Q_0\).
Every prime divisor of \(Q_0\) must therefore divide an allowed product.
Repeating those products for the required multiplicities gives (6) in the kernel ring, and the initial scalars multiply to one.
The reverse implication in v38 follows by the finite coefficient formulas.
This argument includes \(\Delta=0\) and does not infer a denominator bound from \(C_0\) alone.

### Torus inputs to (5)

The application of [v37, assertion 1](../../claims/Yin_C_G0917_v37.md#statement) uses the **original** \(F_i,A_i,B_i\) and the reduced \(P,Q\) on the full group.
Reduction gives rational Laurent coprimality, even if some one-variable specializations have common factors.
Every nonzero element has eventually nonzero image, both polynomial degrees are \(O(R_i)\), the denominator constant is nonzero and the limiting support weights are nonnegative.
The two ratios \(m_i/R_i,N_i/R_i\) diverge, including on bounded scales.
Since \(\partial\) preserves the Taylor ideal, (1) and (4) give exactly v37 (1).
Every compact rectangle of the right half-plane qualifies by \(\mathcal P(m)\).

I checked the [coprimality argument of v36](../../claims/Yin_C_G0917_v36.md#coprime) separately from its denominator theorem.
When neither polynomial is a monomial, a primitive separating coordinate gives unit end coefficients and a nonzero resultant over the other variables by primitivity and rational coprimality.
It stays nonzero over \(\mathbb C\).
In each complex product neighborhood one can choose base coordinates with resultant nonzero at \(s=0\), leaving only countably many possible times of common vanishing and finitely many last coordinates per time.
On a disk with zero-free denominator boundary, Rouché fixes the count locally and the logarithmic derivative has residues equal to the orders.
Weighting by \(p_\chi^j\) gives the power sums over denominator zeros, hence a holomorphic product of numerator values by Newton's identities, including collisions.
The complex choices show this product is nontrivial, so the arc-wise identity theorem and Fubini give a Haar null exceptional set.
Countably many disks and neighborhoods suffice.
Identically vanishing restrictions are already exceptional by evaluation at zero, and monomials cause no common zero.
This use precedes any assumption on \(Q_0\).

The random phases \(\gamma\mapsto e^{\mathrm i\theta\nu_i(\gamma)}\) converge in law to Haar by eventual vanishing of every nonconstant Fourier mean and uniform trigonometric approximation.
Convergent phases give locally uniform convergence to \(p_\chi,q_\chi\) by finite support.
Clearing with \(Q_i^2\) costs a derivative numerator of norm at most
\((\deg P_i+\deg Q_i)\ell(P_i)\ell(Q_i)/N_i=O(R_i/N_i)\).
The remaining holomorphic error has bounded \(H^1\) norm and vanishes to order \(m_i\).
At \(\Re s=x>0\) the resulting expected absolute error in \(q_i^2a_i-b_i p_i q_i\) is \(O(e^{-xm_i/R_i}+R_i/N_i)\) in v37 notation.
Disk averaging on a slightly larger compact neighborhood gives convergence of the expected compact supremum to zero.

With \(D\ge1\), centered Jensen at radius \(e^{-1/R_i}\) bounds the probability of \(|b_i(1)|<\delta\) by \(\log(D/c)/\log(D/\delta)\) for \(0<\delta<1\).
By Markov's inequality one can require a compact error tending to zero at a further probability cost \(o(1)\).
Along retained angles converging in phase to a character \(\chi\) satisfying simultaneous coprimality, the bounded \(b_i\) have a locally uniform subsequential limit \(b\) by Cauchy estimates and diagonal extraction.
Then \(|b(1)|\ge\delta\) and \(q_i^2a_i\to b p_\chi q_\chi\) uniformly on the chosen compact neighborhood.
Near an isolated denominator zero of order \(k\) with numerator nonzero, choose a disk avoiding boundary zeros of \(b,q_\chi\) and all numerator zeros.
If \(b\) has \(\ell\) zeros there, strict boundary comparison for \(b_i,q_i,q_i^2a_i\) gives counts \(\ell,k,\ell+k\).
Thus \(a_i\) has \(\ell-k\) zeros and after cancellation at least \(k\) actual poles remain.
These counts force a pole for retained phases in a neighborhood for all sufficiently large indices, by the subsequence contradiction in v37.
For a fixed rectangle one takes increasing unions of such neighborhoods by index threshold, uses the open-set lower bound for Haar convergence and then sends \(\delta\) to zero.
This removes the discarded probability without any independence assumption.
Since the actual pole probability tends to zero, the phases with an interior denominator zero in that rectangle have Haar measure zero.
A countable cover gives simultaneous half-plane exclusion for almost every phase.

For [v36, assertion 1](../../claims/Yin_C_G0917_v36.md#statement), one sufficiently late \(\nu_i\) is positive on any prescribed finite positive set.
Equation (6) supplies divisibility also in the full group ring and the required unit sign.
The inclusion of zero sets in assertion 1 holds vacuously almost everywhere.
In the mean argument a separating coordinate and Jensen give integrability, nonnegativity from the initial unit and continuity for fixed support by the continuous root multiset with nonvanishing leading coefficient.
Each binomial has logarithmic measure zero by uniform circle evaluation, so additivity and nonnegativity give \(m(Q_0)=0\).
For \(U(x)=m(D_xQ)\), truncating the logarithm from below gives \(\limsup_{x\to\infty}U(x)\le0\).
Haar translation and the harmonic mean identity give harmonicity of \(U(\Re s)\) on the half-plane, with Tonelli justified by subtracting the logarithms from a common upper bound on each disk.
The resulting nonnegative affine function vanishes there and by continuity at zero.
Boyd's measure-one characterization after a monomial shift gives (5), using \(1-X^{n\gamma}\) for each nonconstant \(\Phi_n(X^\gamma)\) and reversing negative exponents up to units.
This implication uses no pole mass or boundary integral estimate from v37 and no small-measure hypothesis from v36, assertion 2.

### The separate assertion (6)

For the prescribed \(R_i=o(m_i)\), use (5) only after it has been proved in every rank.
Along \(R_i\to\infty\), the same floors \(h_i\sim\eta R_i/2\) give \(\mathcal P(h)\) from \(\mathcal P(R)\).
The fixed kernel shifts are \(o(h_i)\), so (5) applies to each successive \(D_v\) even if \(\lambda=0\) and \(\Lambda=\Gamma\).
For bounded \(R_i\) the one-coefficient argument still applies.
Either subsequence establishes the same fixed coefficient conclusion for the prescribed limit, and v38 yields (6).
There is no circular invocation of (6) in (5).

As a check on the distinction, take \(R_i=i,\ m_i=i^2,\ N_i=i^3\), \(\nu_i(1)=i\) on \(\mathbb Z\), \(K_i=(1-2z^i)^{-1}\), \(F_i=(1+\partial/N_i)K_i\) and \(B_i=(1-2z^i)^2\).
Then \(A_i=1-2z^i+2z^i/i^2\).
Both witnesses are uniformly bounded and \(B_i(0)=1\).
At scale \(r_i=o(i)\) all lifted poles have real part \((r_i/i)\log 2\to0\), whereas at \(R_i\) every angle has a pole at real part \(\log 2\) with imaginary part in \([-\pi,\pi]\).
The zero face is one while \(1-2X\) cannot divide a binomial product.

### Finite and noncofinal horizons

The minimum cost in (7) exists at every index by integer truncation.
Unbounded costs would have a subsequence tending to infinity, so a bounded construction on a further subsequence of every subsequence suffices.
If the input length sum is at most \(L\), the coefficient recursion with \(|V_i(0)|\ge1\) bounds the partial absolute sum through order \(j\) by \(S_j\le(1+L)S_{j-1}+L\), starting with \(S_{-1}=0\).
Thus the cost with \(T_i=1\) is at most \((1+L)^{m_i}-1\) on bounded horizons.
Otherwise one may take \(m_i\to\infty\).
Truncating both polynomials modulo \(z^{m_i}\) preserves the quotient in the rational Taylor ring, including when degrees exceed the horizon.
A zero truncated numerator gives zero cost.
Integrality and bounded length leave finitely many ordered nonzero coefficient lists.

For fixed lists, diagonal selection over the countably many integer combinations of all exponent sequences **and the horizon** fixes each eventual sign, zero included.
Modulo eventual equality this gives a translation-invariant total order and torsion-freeness.
Finite generation gives a free lattice.
Evaluation is defined on a chosen basis by representative sequences and extended additively, avoiding any assumption that evaluation on arbitrary representatives at a fixed index is well defined.
For all sufficiently large indices the evaluations agree with the original sequences on the entire finite list of generators.
All fixed elements have image \(O_\gamma(m_i)\) by the truncation and the horizon generator.
The element \(\mu_*\) representing \(m_i\) is positive, excluding rank zero.
A basis limit at \(R_i=m_i\) has \(\lambda(\mu_*)=1\), hence strictly smaller kernel rank.

For each of the finitely many occupied \(v<1\), the choice
\(0<c_v<\min(1-v,\eta)/2\) gives \(h_i=\lfloor c_vm_i\rfloor\) and
\((d_i+h_i)/m_i\to v+c_v<\min(1,v+\eta)\).
Both cutoffs hold, every fixed kernel image is \(o(h_i)\), and \(\mathcal P(h)\) follows from \(\mathcal P(m)\).
Successive translation and (5) apply to the normalized coefficients.
No pole exclusion at \(m_i\) is used.
The whole preceding rational sum may be subtracted, including its Taylor terms reaching the last interval.

By (9) at \(h=1\), the preceding sum suffices if \(C_1=0\) or if \(d_{i,1}\ge m_i\), including equality.
Otherwise pass to \(d_i=d_{i,1}<m_i\).
The positive difference \(\mu_*-\gamma_1\) belongs to \(\Lambda\) and represents \(h_i=m_i-d_i=o(m_i)\).
The last original index in (10) is exactly \(d_i+h_i-1=m_i-1\), below the cutoff \((1+\eta)m_i\) in (9).
The translated pair retains the required bounds, integrality, and \(\mathcal P(h)\).
Bounded \(h_i\) uses the same recursion for the fixed-length specializations of \(H_1,L_1\).

Even when \(h_i\to\infty\) along a further subsequence, some kernel images may grow faster than \(h_i\).
The proof correctly discards terms of both polynomials with exponents **at least** \(h_i\) before choosing the subgroup.
Comparisons with \(\mu_*-\gamma_1\) stabilize by eventual signs, so fixed supports survive with their nonzero constants.
Truncation preserves agreement through \(h_i-1\).
The subgroup generated by these exponents and the difference has all fixed images \(O(h_i)\), inherited order and eventual positivity, and rank at most \(\operatorname{rank}\Lambda<\operatorname{rank}\Gamma\).
This verifies the full finite induction hypothesis without assuming cofinality in \(\Lambda\) or applying (5) to the last coefficient.

If \(T'K_i^*\equiv W\pmod{z^{h_i}}\) with \(k'\) factors, the returned denominator and numerator are
\[
 V_i^* T',\qquad U_i^*T'+z^{d_i}V_i^*W .
\]
The shifted error vanishes modulo \(z^{d_i+h_i}=z^{m_i}\), and the cost is at most \(b+k'+2^{k'}M+2^b\ell(W)\).
All exponents are ordinary and the bound is uniform on the chosen subsequence.
The minimum-cost argument proves the stated sequence-wise finite bound, without a numerical rate or a bound on the exponents.
For example \(K_i=F_i=A_i=B_i=U_i=1\) and \(V_i=1-2z^{m_i}\) satisfy the finite hypotheses when \(m_i/N_i\to0\).
The pole of \(U_i/V_i\) at \(2^{-1/m_i}\) rules out any exact identity with such a binomial denominator.

### Input coverage and source completeness

I found adequate support for the results used.
The [quadratic estimate in v28 (4)](../../claims/Yin_C_G0917_v28.md#statement) is a comparison only.
The present proof assumes the sparse Taylor presentation and the witnesses, and supplies neither from general Lehmer data.
From [C0147 v198](../../claims/Yin_C_G0147_v198.md#pair) I checked only the sign selection at lines 44–45, also covered by [R1472](Yin_R_G1472_v1.md#finding).
Its analytic pair and finite generation theorem are unnecessary here.

I compared [R1558](Yin_R_G1558_v1.md#finding) for common zeros and part 1 of v36 and [R1560](Yin_R_G1560_v1.md#finding) for v38.
I also compared [R1559](Yin_R_G1559_v1.md#finding) for assertion 1 of v37.
The v36 and v37 drafts I inspected match the respective candidate digests in those findings.
The Ronkin locator issue recorded by R1559 concerns v37's logarithmic means, outside the pole-exclusion proof used here.
The v38 attribution changed during review.
A byte comparison excluding the appended assessment and substituting the original attribution sentence in memory reproduced R1560's candidate hash.
The current [v38 statement](../../claims/Yin_C_G0917_v38.md#statement) separates the [direct proof in C0147 v201, lines 70–75](../../claims/Yin_C_G0147_v201.md#poles) from the classical conclusion in [BR10, April 2010 manuscript, Chapter 7, Corollary 1.2, p. 122](../../literature/pdf/BR10.pdf#page=134).
I checked that passage, which uses linear representations.
The correction leaves the mathematical input unchanged.

I accept the following established results at their stated scopes.
I checked the cited source units and inspected the indicated original passages for polynomial factorization, residues, disk counts and Boyd's theorem.
I did not re-audit the external proofs.

- [Hun74, IV.6.1 and IV.6.5](../literature/Hun74/Yin_U005.md#hun74-u005) apply to subgroups of finite lattices and finitely generated torsion-free groups over \(\mathbb Z\).
  [III.6.11–14, pp. 162–164](../../literature/pdf/Hun74.pdf#page=188) give contents and unique factorization over the integers and fields, retained after inverting variables by deleting inverted prime factors.
  [III.3.9 and III.3.11](../literature/Hun74/Yin_U007.md#hun74-principal-ideals) apply to the univariate ring over the parameter field.
- [Hay59, Part I, §1.2, (1.2)](../literature/Hay59/Yin_U001.md#hay59-u001) covers the centered logarithmic inequality even with circle zeros.
  [Sha23, Corollary 7.26, p. 73](../../literature/pdf/Sha23.pdf#page=73) covers the finite contour sum, and [Theorem 7.43 and Corollary 7.44](../literature/Sha23/Yin_U001.md#rouche-disk) count orders on disks with strict boundary domination.
  For Newton's identities over \(\mathbb C\) and the circle mean property with its continuous converse in dimension two, I reused [R1558's source checks](Yin_R_G1558_v1.md#source-completeness-and-inspection-limits) of Mas12, Problem 7(a), and ABR01, 1.4 and 1.24.
- [Den09, §1](../literature/Den09/Yin_U001.md#mahler-measure) and [Boy81, §3, (6)–(7), p. 456](../../literature/pdf/Boy81--published.pdf#page=4) match the Haar probability convention and \(M=\exp m\).
  [Boy81, §5, p. 459](../../literature/pdf/Boy81--published.pdf#page=7) states the integral measure-one factorization, with an overall sign immaterial to divisibility.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [v39 statement](../../claims/Yin_C_G0917_v39.md#statement) | All assumptions, definitions, subsequence quantifiers, reduction, (5)–(7) and limits. |
| [Finding](#finding) | [v39 expansion](../../claims/Yin_C_G0917_v39.md#orders) | Splitting, normalization, signs, finite specializations, (8) and the strict remainder margin in (9). |
| [Finding](#finding) | [v39 translation](../../claims/Yin_C_G0917_v39.md#translation) | Predecessor fractions, (10), both cutoffs, Euler shift, integral series, holomorphic bounds and actual poles. |
| [Finding](#finding) | [v39 complete case](../../claims/Yin_C_G0917_v39.md#complete) | Full rank and weight inductions, both scale cases, coefficient criterion and both torus interfaces for (5). |
| [Finding](#finding) | [v39 zero face](../../claims/Yin_C_G0917_v39.md#zero-face) | Prescribed limit, smaller scales only, bounded scales, zero map and sign in (6). |
| [Finding](#finding) | [v39 finite case](../../claims/Yin_C_G0917_v39.md#finite) | Whole proof of (7), truncations, lattice with horizon, every endpoint, subgroup descent and cost bound. |
| [Finding](#finding) | [v38 statement](../../claims/Yin_C_G0917_v38.md#statement) | Ordered expansion (1), all coefficients in (2), integral divisibility and sign. |
| [Finding](#finding) | [v38 grading](../../claims/Yin_C_G0917_v38.md#specialization) | Finite sums, valuation, primitivity and separate parameters. |
| [Finding](#finding) | [v38 descent](../../claims/Yin_C_G0917_v38.md#coprime) | Twist before localization, Bézout descent and prime powers. |
| [Finding](#finding) | [v37 statement](../../claims/Yin_C_G0917_v37.md#statement) | Assertion 1 on the whole open right half-plane with the original witnesses, including bounded scales. |
| [Finding](#finding) | [v37 proof](../../claims/Yin_C_G0917_v37.md#proof) | Proof of pole exclusion only, through the probability comparison at threshold zero. |
| [Finding](#finding) | [v37 phases](../../claims/Yin_C_G0917_v37.md#coprime) | Haar limit, local uniform convergence and simultaneous coprimality. |
| [Finding](#finding) | [v37 error](../../claims/Yin_C_G0917_v37.md#residual) | Euler error, compact supremum, centered Jensen and discarded angles. |
| [Finding](#finding) | [v37 transfer](../../claims/Yin_C_G0917_v37.md#transfer) | Disk counts with cancellation and passage to phase neighborhoods in (6) at threshold zero. |
| [Finding](#finding) | [v37 exclusion](../../claims/Yin_C_G0917_v37.md#exclusion) | Compact rectangles and almost sure simultaneous exclusion. |
| [Finding](#finding) | [v36 statement](../../claims/Yin_C_G0917_v36.md#statement) | Assertion 1 with the reduced pair, unit scalar, divisibility of the zero face and no right half-plane zeros almost surely. |
| [Finding](#finding) | [v36 argument](../../claims/Yin_C_G0917_v36.md#argument) | Part 1 only, through the half-plane proof, together with the separate coprimality input to v37. |
| [Finding](#finding) | [v36 common zeros](../../claims/Yin_C_G0917_v36.md#coprime) | Rational Laurent pairs and arbitrary additive real weights as required by v37. |
| [Finding](#finding) | [v36 means](../../claims/Yin_C_G0917_v36.md#means) | Separation, Jensen, continuity and the limiting face. |
| [Finding](#finding) | [v36 factorization](../../claims/Yin_C_G0917_v36.md#half-plane) | Harmonic averaging and integral binomial divisibility with multiplicities. |
| [Finding](#finding) | [C0147 v198](../../claims/Yin_C_G0147_v198.md#pair) | Diagonal stabilization of all integer signs, including equality, only. |
