---
author: Yin
---

# Independent review of the prime weights, mixed resultants and short traces in C147 v268

## Finding

At 2026-12-20T21:51 UTC I found the full argument of [C147 v268](../../claims/Yin_C_G0147_v268.md#statement) mathematically supported, including the uniform estimate (1), the coefficient in (2), its conditional improvement and the simultaneous conclusions (3)–(4).
I found no proof gap or unresolved mathematical dependency at this scope.

I reviewed for Sheng Yin as a separate Codex agent in a fresh isolated context, with no role in developing or repairing the proof.
I checked the entire 278-line working file before any decision append, with SHA-256 `0D8ADA341FEB7AFCE5D227FBBD7CAEC8642130CB8F95B68D11524A2CA567766C`.
I received the fixed assignment and Task requirements without proposer discussion or defenses.
I formed my initial findings from the candidate, the necessary mathematical bodies and the stated source formulas before consulting dependency decisions and earlier review findings.
I then checked the applicable source evidence, previous findings and their exact bindings.

### Power lists and the three arithmetic contributions

The degree hypothesis gives the full list of \(d\) distinct conjugates at each exponent by restriction of embeddings.
If \(\mu=0\), every such list would lie in the closed disk, giving finitely many monic integral polynomials by the coefficient bounds and hence finitely many powers of \(\alpha\), contrary to nontorsion.
The bound \(\binom dj e^\mu\) on the coefficient of degree \(d-j\) also forces \(d\to\infty\) along any sequence with positive \(\mu\to0\).
The full lists give \(m(P_a)=a\mu\), so distinct exponents give distinct irreducibles and all cross resultants are nonzero integers.

In C231 the matrix of \(1,\alpha^a,\ldots,\alpha^{a(d-1)}\) in the original power basis has absolute determinant \(I_a\).
Evaluation at all embeddings makes this determinant in absolute value the ratio of the two Vandermonde products, whence the powered discriminant gains \(2\log I_a\) in its logarithm.
Here both orders have rank \(d\), and \(I_1=1\).
The levels \(0,1\) of v225 (9) correspond to exponents \(1,p\) here.
Indeed each elementary symmetric function of the powered roots reduces modulo \(p\) to the \(p\)-th power of the corresponding elementary symmetric function of the original roots, which is an integer fixed modulo \(p\) by Frobenius.
Thus \(P_p-P_1\) is divisible by \(p\), and the norm of its value at \(\alpha\) is divisible by \(p^d\).
This gives \(C_{1,p}\ge\log p\), including at two.
For two distinct primes only \(C_{p,q}\ge0\) is needed.
Each of the three sums defining \(\mathcal R\) is therefore separately nonnegative.

### Weighted energy

Reflection commutes with positive powers and Poisson convolution multiplies the \(k\)-th moment by \(e^{-avk}\).
Every \(\nu_a\) has mass \(d\) and a bounded density, including when \(\omega_a\) has atoms.
Positive damping gives absolute convergence for the kernel expansions at each finite input.
The energy counts positive frequencies once.

In v225 (21) the radius \(e^{-2av}\) gives the two costs \(2(d-1)a\mu/d\) and \((d-1)av\) after division by \(d\).
Concavity of \(1-e^{-2x}\) on \([0,1]\) gives \(1-e^{-2x}\ge x/2\), proving (5).
For a mixed pair the radius is \(r=e^{-(a+b)v}\).
The radial bound follows from \(|1-rz|^2-r|1-z|^2=(1-r)(1-r|z|^2)\ge0\) for \(|z|\le1\).
The reflected distance comparison is an equality across the circle and follows on the same side from \((1-|u|^2)(1-|w|^2)\ge0\) for the two reflected points.
Across the \(d^2\) pairs the radial cost is \(d^2(a+b)v/2\), the log denominators contribute \(d(a+b)\mu\), and the distances subtract \(d C_{a,b}\).
This verifies (6) even if some reflected points coincide.

The full ordered sum of \(c_ac_b(a+b)\) is \(2CH\), with the diagonal already covered by (5).
Each unordered mixed resultant occurs twice, and the base weight one separates out exactly \(2\sum_p c_p\log p\).
The remaining index terms have coefficient \(2c_p^2/d\).
The common diagonal term is \(N(\delta+\log(2/(dv)))\) less \(\sum_a c_a^2\log a\), so discarding the latter weakens the bound in (7).
No cancellation between the arithmetic terms and the energy is required.

### Prime sums and the first lower bound

With \(v=\mu/(dL)\), positive prime weights have \(pv\le T\mu^{1/3}/d\), and the base also meets \(av\le1\) eventually.
Kedlaya's Theorem 4 at modulus one, residue one and \(A=2\) gives \(\pi(y)\sim y/\log y\) and \(\psi(y)\sim y\).
At most \(\sqrt y\) possible bases for each of \(O(\log y)\) higher exponents, with weight at most \(\log y\), cost \(o(y)\).
For either rescaled prime sum, fixed positive endpoints give the limiting lengths by subtraction and the origin contributes zero.
The rescaled total masses tend to \(T\), so uniform approximation by step functions suffices for each fixed continuous integrand.
A prime at \(TZ\) has weight zero.

Since \(Z/\log Z\sim(3/2)\mu^{-2/3}\) and \(T^3=4/9\), the integrals of \(f,tf,f^2\) are \(3T^2/4,1/9,1/3\), respectively.
Thus \(N-1\to1/2\), \(C\sim(9/8)T^2\mu^{-1/3}\) and \(H\sim\mu^{1/3}Z^2/(9\log Z)\sim L/(6\mu)\).
In units of \(M\), the prime logarithms in (7) contribute \(3T^2/2\) in the limit and the cost \((2\mu+dv)CH\) contributes \(3T^2/8\).
Their difference divided by \(3/2\) is \(3T^2/4=c_0=\tfrac12(2/3)^{1/3}\).
The term \(L+\log(2L)\) is \(o(M)\).
Equation (8) keeps the actual \(N\) under both remaining terms.
Since the discriminant has absolute value at least one, (8) already gives \(M=O(\log d)\), \(L=O(\log\log d)\) and \(E(\nu)/d=O(\log d)\), independently of any historical lower bound.

### Cyclotomic tests and the trace error

The use of v229 (6) is confined to its rootwise calculation.
Its surrounding nonreciprocity hypothesis is unnecessary here because v255 gives the boundary identity as well.
At every primitive \(q\)-th root \(\zeta\), the integral of \(\log|\zeta-y|\) against \(\omega_a\) equals \(\log|P_a(\zeta)|-a\mu\).
No circle atom coincides with \(\zeta\), since that would make a conjugate torsion.
Summation gives the log absolute resultant minus \(a\mu\varphi(q)\), and damping costs at most \(dav\varphi(q)/2\).
Weighting by \(c_a\) and dividing by the mass \(dC\) gives \(I_\rho(\Phi_q)\ge-(H/C)(\mu/d+v/2)\varphi(q)\) for all \(q\), including one.
Conjugation invariance follows from the full root lists and real radii.

Write \(X=E(\nu)/d\).
Then \(E(\rho)=X/(dC^2)\) and
\[
  0<dC^2\tau=\max\{X/2,CH(\mu+dv/2)\}=O(X+M)=O(\log d).
\]
Since \(C\ge1\), this gives \(\log(1/\tau)\ge\log d-\log\log d-O(1)\).
The maximal integer cutoff tends to infinity and \(\log(2K)\le L/3+\log 2\) eventually throughout the range.
Thus v267 (1) applies to any sequence of these probabilities and cutoffs.
Its additive \(o(\tau)\) becomes \(o(X+M)\) after multiplication by \(dC^2\).
This proves (9) even for energy much smaller than the charge, and a failure of uniformity would select a violating sequence of integer cutoffs.

The ordinary trace sums over the same \(d\) embeddings.
For an exterior root put \(x=ak\log|\alpha_i|\), so that the reflection error has modulus \(e^x-e^{-x}\le2xe^x\).
Here \(x\le T\) at prime indices and \(x\le1/Z\) at the base.
Summing the positive logarithms gives \(\mu\), and damping the reflected sum costs at most \(dakv\).
The total error is \(O(kH(\mu+dv))=O(kL)\) with an absolute constant.
Its squared norm \(D^2\) for weights \(1/(dk)\) satisfies
\[
  D^2=O(K^2L^2/d)=O(\mu^{-2/3}/d)
       =O((\log d)^2/(dL^2))=o(M).
\]
The change in squared norm is at most \(2\sqrt X D+D^2=o(X+M)\).
Hence \(\mathcal T_K\le(1/2+\epsilon)X+\epsilon M\) with a common \(\epsilon\ge0\) tending to zero.
Solving for \(X\) yields coefficient \(2/(1+2\epsilon)\) on \(\mathcal T_K\) and a loss \(o(M)\).
Substitution into (8) leaves the coefficient of \(\mathcal R\) exactly \(1/N\), as asserted in (1).

### Scaling and simultaneous conditions

With \(r_d=\mu^{1/3}\log d/\log\log d\), any finite lower limit of \(r_d^3\) can be tested on a subsequence with \(r_d\) bounded above.
There
\[
  L=3\log\log d-3\log\log\log d-3\log r_d,\qquad
  \frac M{\log d}=\frac{L}{r_d\log\log d}.
\]
Thus \(L\ge(3-o(1))\log\log d\), and \(M=O(\log d)\) forces \(r_d\) away from zero.
It follows that \(L\sim3\log\log d\) on this subsequence.
Both \(\mathcal R\) and \(\mathcal T_K\) are \(O(\log d)\) by positivity in (1), so replacing the trace coefficient by two costs \(o(1)\) after normalization by \(\log d\).
The lower limit hypothesis for an admissible \(K\) gives \(1\ge\eta+3c_0/r_d-o(1)\).
Since \(1-\eta>0\), this gives \(\liminf r_d^3\ge(3c_0)^3/(1-\eta)^3=9/(4(1-\eta)^3)\), with \(\eta=0\) always available.

At \(r_d^3\to9/4\), the leading term exhausts \(\log d\).
Since \(N\to3/2\), (8) forces the base log discriminant divided by \(d\), \(\mathcal R\) and \(X\) each to be \(o(\log d)\).
Equation (1) at the maximal integer cutoff now gives (3).
For fixed \(0<a<b<T\) there are \(n\sim(3/2)(b-a)\mu^{-2/3}\) primes in \([aZ,bZ]\), each with \(c_p\ge h=(3/2)(T-b)\mu^{1/3}\).
The three sums in \(\mathcal R\) bound the corresponding means of \((\log I_p)/d\), \(C_{1,p}-\log p\) and \(C_{p,q}\) from above after division by
\[
       2nh^2,\qquad 2nh,\qquad n(n-1)h^2,
\]
respectively, since twice the unordered pair sum equals the ordered sum.
Using the powered discriminant identity and \(\mu^{1/3}\log d\sim c_0 L\) gives the three rates in (4) simultaneously.
The argument uses fixed interior endpoints.

### Reliance and limits

The recorded review digests match the current prefixes of v225, v229, v255 and C933 v35 through lines 605, 354, 400 and 438 respectively.
For v267 the digest in R2091 matches the first 361 lines after reversing in memory the two documented edits to the title and the locator on line 107.
Neither edit affects Theorem 1 or its proof.
I checked the use of its additive error against the transform, smoothing and test argument and the independent review.
The independent findings on the other inputs apply only to the portions identified below.
I verified the needed power and norm identities directly, with R515 recorded as self-review.

The source evidence is sufficient for the uses here.
I checked the local pages of Kedlaya and Voutier and used the recorded inspections for the other conventions and the classical inputs to v267.
The prime number theorem is used at statement depth.
Voutier attributes the determinant method to Cantor and Straus and the coefficient \(9/4\) to Louboutin in the multiplicative measure minus one, which is \(e^\mu-1\sim\mu\) here.
I compared the references with the local bibliography without fetching the journal link, auditing the historical proofs or assessing novelty.
C230 supplies a precedent for the arithmetic factors.
C232 v1 remains open over the unsupported sharpness wording identified in R515.
The comparison in v268 describes which factors were discarded and uses no ceiling or optimality result.

A strict record cannot have a zero root, since removing it preserves the measure and lowers the degree.
Below \(\log 2\) the absolute leading and constant coefficients must both be one, since each is bounded by the multiplicative measure.
A proper factorization would give a lower-degree positive competitor by additivity.
If a power lowered the degree, the relative norm to \(\mathbb Q(\alpha^a)\) would have smaller degree and positive total log measure at most \(\mu\), since all extensions of a given embedding have equal modulus on \(\alpha\).
This contradicts strict decrease even at equal measure.
Thus the eventual hypotheses follow without a reciprocity assumption.
The argument supplies no positive additional proportion, and any fixed coefficient times \((\log\log d/\log d)^3\) still tends to zero.
This is an independent key-step review only.
It resolves neither alternative of the unrestricted Task and makes no adoption or completion decision.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Individual contract](../../tasks/Yin_T_G0001_v1.md#contract) | Unrestricted gap and separate key-step and full-chain review requirements. |
| [Finding](#finding) | [Resumption](../../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) | Scope of the active individual question only. |
| [Finding](#finding) | [Joint contract](../../tasks/Yin_T_G0002_v1.md#contract) | Both alternatives for all nonzero integer polynomials and the total logarithmic normalization, for scope comparison. |
| [Finding](#finding) | [Question](../../claims/Yin_C_G0147_v268.md#origin) | Opening claims, historical coefficient, arithmetic precedents and role of the short-frequency bound. |
| [Finding](#finding) | [Theorem](../../claims/Yin_C_G0147_v268.md#statement) | All hypotheses, powers, normalization, nonnegativity, weights, cutoff, (1)–(2) and the additional proportion. |
| [Finding](#finding) | [Necessary conditions](../../claims/Yin_C_G0147_v268.md#limits) | Convergence hypothesis, maximal cutoff, fixed interior interval and three simultaneous means in (3)–(4). |
| [Finding](#finding) | [Orbit comparison](../../claims/Yin_C_G0147_v268.md#proof) | Moments, diagonal and mixed inequalities, all radial costs, indices and ordered weighting in (5)–(7). |
| [Finding](#finding) | [Prime weights](../../claims/Yin_C_G0147_v268.md#primes) | Damping range, both prime limits, integrals, constants, (8) and the resulting degree and energy bounds. |
| [Finding](#finding) | [Short traces](../../claims/Yin_C_G0147_v268.md#frequencies) | All cyclotomic tests, charge, uniformity of (9), trace substitution and separate losses in (1). |
| [Finding](#finding) | [Scaling](../../claims/Yin_C_G0147_v268.md#scale) | Subsequences, conditional coefficient, equality limit and all three averaging denominators. |
| [Finding](#finding) | [Remaining question](../../claims/Yin_C_G0147_v268.md#scope) | Strict-record applicability and limits of a degree-dependent improvement. |
| [Finding](#finding) | [Full power lists](../../claims/Yin_C_G0231_v1.md#statement) | Parts A and B on original embeddings, full degree, integral resultants and distinct exponents. |
| [Finding](#finding) | [Order index](../../claims/Yin_C_G0231_v1.md#powered-order-index) | Equations (1)–(3) for the full power basis and both monogenic orders. |
| [Finding](#finding) | [Mixed products](../../claims/Yin_C_G0231_v1.md#mixed-power-resultant-identities) | Product on the full lists, with nonvanishing checked here by distinct measures. |
| [Finding](#finding) | [Norm descent](../../claims/Yin_C_G0231_v1.md#all-positive-power-existence-descent) | Embedding count and measure in (17)–(19) only for the strict-record implication. |
| [Finding](#finding) | [Tower hypotheses](../../claims/Yin_C_G0147_v225.md#tower) | All levels preserve degree for every prime, with tower index zero at the base. |
| [Finding](#finding) | [Prime divisibility](../../claims/Yin_C_G0147_v225.md#proof) | Equation (9) at levels zero and one, including positivity and the norm exponent. |
| [Finding](#finding) | [Discriminant bound](../../claims/Yin_C_G0147_v225.md#discriminant) | Equation (21) for monic irreducibles and the radial and reflected distance comparisons for all root pairs. |
| [Finding](#finding) | [Poisson measures](../../claims/Yin_C_G0147_v255.md#density) | Reflected root probabilities, boundary atoms, root potential and radial loss. |
| [Finding](#finding) | [Resultant test](../../claims/Yin_C_G0147_v229.md#upper) | Rootwise kernel in (6) after undoing mass normalization, with the circle case checked via v255. |
| [Finding](#finding) | [Frequency theorem](../../claims/Yin_C_G0147_v267.md#statement) | Only Theorem 1 (1) with changing symmetric probabilities, cyclotomic tests and additive error. |
| [Finding](#finding) | [Positive transform](../../claims/Yin_C_G0147_v267.md#transform) | Uniform cutoff dependence in (5) for the test argument. |
| [Finding](#finding) | [Smooth orders](../../claims/Yin_C_G0147_v267.md#moment) | Order moment and uniform constants in (7)–(9) of v267. |
| [Finding](#finding) | [Rough orders](../../claims/Yin_C_G0147_v267.md#rough) | Uniform signed bound and sign selection in the transform. |
| [Finding](#finding) | [Smoothing](../../claims/Yin_C_G0147_v267.md#smoothing) | Pairing and mass bounds in (11)–(12) at the test parameters. |
| [Finding](#finding) | [Orbit diagonal](../../claims/Yin_C_G0147_v267.md#diagonal) | Discriminant cancellation and uniform norm bound underlying (11). |
| [Finding](#finding) | [Test proof](../../claims/Yin_C_G0147_v267.md#test) | Projection, zero case and absolute error after squaring under the energy hypothesis. |
| [Finding](#finding) | [Records](../../claims/Yin_C_G0933_v35.md#records) | Strict decreases among all integer competitors, unit condition, irreducibility and preservation of every power degree. |
| [Finding](#finding) | [Confluent precedent](../../claims/Yin_C_G0230_v1.md#statement) | Comparison with the separate arithmetic factors only. |
| [Finding](#finding) | [Ceiling comparison](../../claims/Yin_C_G0232_v1.md#statement) | Open v1 as context for discarding the surplus, with no sharpness reliance. |
| [Finding](#finding) | [Mahler convention](../literature/Den09/Yin_U001.md#mahler-measure) | Preprint v1, Section 1, total natural logarithm and root product including circle roots, excluding the height convention. |
| [Finding](#finding) | [Discriminant](../literature/Smy08/Yin_U003.md#smy08-discriminant-separation) | Preprint v2, Section 9, polynomial product over root differences only. |
| [Finding](#finding) | [Resultant](../literature/JT26/Yin_U001.md#polynomial-conventions) | Section 2 conventions in the unit, with the absolute monic product over all ordered cross pairs. |
| [Finding](#finding) | [Poisson kernel](../literature/ABR01/readme.md#selected-poisson-attribution) | Recorded disk mass and continuous harmonic reproduction on printed pages 12–15, with singular boundary use checked separately. |
| [Finding](#finding) | [Primitive roots](../literature/Bel17/Yin_U001.md#bel17-u001) | Bell, pages 3 and 6–7, primitive orbits, degree and integrality for all orders and the recorded power basis for v267. |
| [Finding](#finding) | [Cyclotomic discriminant](../literature/Bel17/Yin_U002.md#bel17-u002) | Classical formula used within v267 at statement depth, with the power basis attribution corrected in U001 and no book proof audit. |
| [Finding](#finding) | [Prime asymptotics](../literature/Ked07/Yin_U001.md#siegel-walfisz) | Theorem 4 only at modulus one, with no effective threshold. |
| [Finding](#finding) | [Kedlaya](../../literature/pdf/Ked07.pdf#page=3) | Spring 2007 lecture, definitions and both estimates in Theorem 4 checked on the retained page, without proof audit. |
| [Finding](#finding) | [Voutier](../../literature/pdf/Vou96--arxiv-v1.pdf#page=2) | Author version, historical determinant and coefficient in the multiplicative convention only. |
| [Finding](#finding) | [Voutier references](../../literature/pdf/Vou96--arxiv-v1.pdf#page=16) | Entries [5] and [10] for identification, including the Cantor–Straus corrigendum. |
| [Finding](#finding) | [Bibliography](../../literature/references.bib) | CS82 and Lou83 compared with Voutier for attribution only, with the journal URL checked against the local entry. |
| [Finding](#finding) | [R515 arithmetic](Yin_R_G0515_v1.md#current-arithmetic-norm-finding) | Self-review of C231 v1 covering full lists, order index and norm descent. |
| [Finding](#finding) | [R515 determinant](Yin_R_G0515_v1.md#current-finite-confluent-finding) | Self-reviewed C230 v1 arithmetic factorization as precedent only. |
| [Finding](#finding) | [R515 precision finding](Yin_R_G0515_v1.md#initial-ceiling-sharpness-finding) | Self-review identifying the unsupported optimality wording in C232 v1. |
| [Finding](#finding) | [R2033](Yin_R_G2033_v1.md#finding) | Independent coverage of v225 (9), (21) and the pair comparison. |
| [Finding](#finding) | [R2046](Yin_R_G2046_v1.md#finding) | Independent coverage of v229 (6) within its original hypotheses. |
| [Finding](#finding) | [R2077](Yin_R_G2077_v1.md#finding) | Independent coverage of v255 reflection, including circle atoms and damping. |
| [Finding](#finding) | [R2091](Yin_R_G2091_v1.md#finding) | Independent v267 coverage of the uniform transform, orbit smoothing and Theorem 1 (1) with the additive error qualification. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | Independent coverage of C933 v35 (9) and the strict-record descent only. |
