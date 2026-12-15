---
author: Yin
---

# Covering radius, separation and geometric simplex blocks in C933 v36

<a id="finding"></a>
## Independent whole-proof finding

At 2026-12-15T14:23 UTC I found Theorems 1–4 of [C933 v36](../../claims/Yin_C_G0933_v36.md#statement) supported at their stated scopes.
I found no blocking mathematical defect.
The source qualification below concerns the attribution of the one-variable Mahler formula.
This finding addresses the necessary bound, both arithmetic conclusions, the restricted exclusion and the synthetic example.
It makes no Claim or Task decision.

Sheng Yin is the human record author.
I worked in a separate Codex context outside proof development and repair, without collaborator dialogue, proposer discussion or defense.
I received the fixed locator, digest and scope and verified SHA-256 `D2F20B723DC532E5D23161AB359EB022F3A148469FD209D06F92805AE0B417F7` before reading the working file.
The review covers all 33,096 bytes, lines 1–613, before any assessment append.
I read the applicable rules and Task context, examined the statement, proof, necessary mathematical inputs and source passages, and formed my first findings before consulting prior project verdicts.
I then compared the selected dependency decisions, findings and their bindings at the scopes below.
There was no local `mathematics/erratum.md`.
This was a mathematical review without proof-assistant verification.

### Shortest sums and the order of the limits

The spanning columns give exactly \(2^r\) syndromes with kernel \(C^\perp\).
A shortest expression for a farthest syndrome uses \(R\) independent columns, since a dependence deletes a nonempty subsum.
An unused column in their span would replace at least two summands by one, using distinctness and exclusion of zero.
Thus the chosen span contains exactly those selected columns from the list, including when \(R=1\) or \(k=r\).
For a uniform functional, restrictions to the span are uniform and every vector outside it has conditionally fair value by basis extension.
Convexity in (9) removes all outside terms even when they are mutually dependent.
The surviving independent signs give \(\prod_{i\in I}\cosh w_{ba_i}\) at each embedding.
After taking logarithms, each permutation \(b\mapsto ba_i\) contributes \(H_N\), and \(\log\cosh t\ge |t|-\log2\) gives (1), including zero weights.

For \(k=D\) the ball of radius \(R\) contains a representative of every coset.
If \(0<R<D/2\), the least probability of a particular word in this ball under Bernoulli parameter \(x=R/D\) is \(e^{-Dh(x)}\).
Hence \(Dh(x)\ge r\log2\), giving \(R\ge Dx_q\).
The latter is automatic above or at half length, and positive rank excludes radius zero.
Using \(H_N\le (r\log2+B_0q^2D)/R\) and \(r\le qD+1\) gives precisely (3).
At fixed \(q\) the rounding error vanishes along any unbounded set of successful levels.
For \(u=q\log2/x_q\) one has \(u=\log(1/x_q)+1+O(x_q)=T+\log u+1-\log\log2+O(x_q)\), whence \(u\to\infty\) and \(T/u\to1\).
Thus \(\log u=\log T+o(1)\) and \(B_0q^2/x_q=B_0qu/\log2=o(1)\) for fixed \(B_0\).
This gives all constants in (4) in the stated iterated limit.

### Actual coefficients, both translations and uniform growth

At half-conductor \(N/2\) the translate of \(z^{N/2}+1\) by one is Eisenstein at two.
Conjugation identifies exactly the inverse pairs, giving degree \(D\) and the stated action even at \(N=8\).
Successive squaring from \(3^2=9\) gives \(v_2(3^{2^j}-1)=j+2\) for \(j\ge1\), and no power is \(-1\) modulo eight.
Thus \(3\) generates the quotient by signs.
The triangular trace coordinates are integral, and \(D>g\) makes evaluation of \(Q_1\) injective in its power basis.
The rank on the original free coefficients is \(\min(g,\varphi(N)/2)=g\) with no prefix.
The retained datum is \(Q_1(t_N)\) at the original degree, with no injectivity assumption on the logarithms alone.

Full power degree gives distinct conjugates at every exponent.
Inverse pairing and the quadratic equation over the trace field give the monic integral irreducibles \(F_e,Q_e\) of degrees \(2g,g\).
The total logarithmic measures \(m(F_e)=e\mu\) distinguish the exponents and exclude torsion and all grid zeros.
These facts need no upper bound on \(\mu\).

A nontrivial stabilizer of \(x=B_1/A_1\) contains the involution sending \(t_N\) to \(-t_N\).
Since \(2g<D\), cross multiplication gives a polynomial identity, and coprimality forces \(Q_4(-X)=(-1)^gQ_4(X)\).
Then \(F_4\) is even and squaring its opposite roots violates degree preservation at exponent eight.
If a nonidentity element sends \(x\) to \(x^{-1}\), its square fixes \(x\), leaving only the involution.
Now \(F_e(z)F_e(-z)=F_{2e}(z^2)\) gives the sign \((-1)^g\) on both sides of the trace identity.
Injectivity of substitution by \(X^2-2\) would give \(Q_{16}=Q_8\).

Thus each signed comparison uses a nonzero \(U-V\).
The first binary digit and two further coefficient contractions give \(F_8\equiv F_4\bmod8\), preserved by the triangular trace change.
Both differences are therefore in \(8\mathcal O_{K_N}\).
The norm gives mean log modulus at least \(3\log2\) before the loss of \(\log2\) in (10).
Pairing primitive roots squares the absolute trace norm.
Taking the logarithm of the bound \(2^{2g}\exp(eN\mu/2)\) for that square and dividing by \(2D\) gives \(e\mu+(g/D)\log2\) for each exponent.
For each sign the product \(UV\) uses each exponent twice, so \(\tfrac12\mathbb E_b\log|\sigma_b(UV)|\le12\mu+(2g/D)\log2\).
Subtracting this half-mean from the mean log maximum leaves \(\tfrac12\mathbb E_b\big|\log|\sigma_b(U/V)|\big|=\|w\pm T_a w\|_1\), giving exactly (5).
No assumption on the signs of the real quotients enters, and the bound can be nonpositive away from small measure.

For \(n=N/2\), the primitive grid counts every trace twice.
The circle mean of the log maximum is \(6\mu\) plus half the absolute logarithmic integral of \(F_8/F_4\).
The second grid inequality in C147 v202 leaves \(+\tfrac12(V_n(F_8)+V_n(F_4))\) in (11), with each mean nonnegative by the nonzero integer resultant.
I checked the one-sided interpolation argument, including the integrable logarithmic error near a root and the \(O((2\pi/n)^2/\Delta^2)\) error away from it at angular distance \(\Delta\).
Both contributions are \(O(1/n)\) per root uniformly in radius.
The loss \(C_0d/n=C_0g/D\) stays bounded.

C147 v211 applies to \(F_8,F_4\), both with constant term one, with empty corrections, center zero and total logarithmic measure \(12\mu\).
These distinct irreducibles leave a nontorsion divisor in the quotient.
For \(L=\log(1/(12\mu))\) the lower bound \(c_0 L^{1/4}/(\log L)^3\) diverges independently of degree.
This proves uniform growth over **all** \(D>2g\) without taking a conductor limit for each polynomial first.

### Two rows with the same signs

On one summand the zero mean gives \(\|X_b\|_1\le 2L_b\), and nonnegativity of \(X_b+L_b\) bounds each individual coefficient by \(L_b\).
Consequently \(\ell\ge W_N\).
Normalized convolution multiplies the coefficients without a dimension factor.
At each column the two rows contribute the same sign, so their product contains \(\eta_j^2=1\).
Independence of \(b,c\) bounds the expected convolution norm by \(4\ell^2\).
The dual permutation sends frequency \(v\) to \(\gamma^{h_0}v\).
After shifting both embeddings the coefficients cancel except for the indices wrapping from \(j-h_0+M\) to \(j<h_0\), giving (13) and the bound \(8\ell^2\) in (14).

The order of \(t\) is a power of two at least \(M\), so \(t^M\ne1\) for the odd \(M\ge7\).
Testing the second variable against the sign of the unshifted row after translation gives the lower bound \(\|\lambda f'-W_N f\|_1\).
Here \(W_N>0\) by (5) and \(\Delta_N>0\).
For \(u=|\lambda|/W_N\le1\) the reverse triangle inequality absorbs \((1-u)W_N\) into \(\|f-\epsilon u f'\|_1\), including \(\lambda=0\).
Both signs in (5) are available, giving \(W_N\Delta_N/2\) in (15).

The chosen phase puts every surviving frequency within angle \(\pi/4\).
For a nonzero functional the additive character is nontrivial.
The change of variables in the squared Gauss sum gives inner sums \(M,-1\) and total \(M+1\), whereas \(G(0)=0\).
Expanding the two normalized Fourier coefficients leaves the **unnormalized** Gauss sum at \(y+z\).
Thus \(\sum_{j<h_0}|d_j|\le 2^{1/4}(M+1)^{1/4}\sqrt{h_0}\,\|Y\|_1\) pointwise.
Averaging this inequality before using (14)–(15) needs no second moment of \(\|Y\|_1\).
Since \(h_0\ge M/8\) also at \(M=7\), taking the square root gives the exponent \(1/8\) in (7).

Each block costs at least \(\ell-s\log2\) by the mass of a minimizing word.
For \(s\le4\log_2 W_N\), \(\ell\ge W_N\) suffices even for dimensions one and two.
Above this cutoff (7) gives \(\ell/s\gg\sqrt{W_N}\,2^{s/8}/s\).
Once \(4\log_2 W_N>8/\log2\), the function \(2^{s/8}/s\) increases throughout this range and its value at the cutoff is \(\sqrt{W_N}/(4\log_2 W_N)\).
Thus both cases give \(\ell/s\gg W_N/\log(2+W_N)\).
The constants are uniform for \(\Delta_N\ge(\log2)/2\).
Conditioning on \(V_*\) removes exactly the other columns by the stated exclusion from the span.
Directness gives independent restrictions at fixed \(b\), so logarithms of block averages add before the common embedding average.
This proves (8) for varying dimensions and ranks.
On shrinking inputs \(\Delta_N>\log2-12\mu\) eventually exceeds the threshold.
A positive lower bound on \(r_*/r\) forces \(\Phi/r\to\infty\), incompatible with \(\Phi/r\le\log2+B_0q\) in (2) when \(q=\sqrt\mu\).

### Fixed angular function and exact rank

For fixed \(s\), the choices of \(J,L\) make \(p<M^{-4}\).
Reflection complements the ternary digits on interval interiors, and the endpoint convention preserves evenness everywhere.
The first occurrence shifts down one position unless it starts at zero or is absent, up to null endpoints and their preimages.
The disjoint trials give the asserted probability bound, and invariance bounds failure over \(M\) steps by \(Mp\) without independence of those steps.
On a good segment the first \(M\) powers exhaust the nonzero field elements and the next returns to the first.
The character associated to the nonzero linear functional sums to \(-1\) on the nonzero elements, hence \(|\bar f+1/M|\le2Mp\).

It follows that \(\bar f<0\) eventually and \(0<\delta\le2s^2/M^2+A/M+2AMp=o(1/s)\).
The signed circle mean is exactly \(2\mu\), agreeing with \((8\mu-4\mu)/2\) for the arithmetic quotient.
The absolute mean is \(A+\delta\bar f=s\log2+o(1)\).
Since \(T=s\log2-\log s+o(1)\), the second expression in (16) follows.
The dyadic samples of each fixed even step function average over the odd midpoints, so convergence here requires no uniformity in \(s\).

On a good segment the character sum is \(-A-\delta\) plus the two nonnegative terms \((M+1)A\mathbf1_{y=y_x}\) and \((M+1)\delta\mathbf1_{y=0}\), giving \(B\le A+\delta\).
The exceptional cost is at most \(M^2p(A+\delta)=o(1/s)\).
The even step function \(B\) therefore leaves a sampled saving of at least \(1/(2s)\) per full segment eventually, uniformly in its starting label by permutation.
With \(D=mM+u\) and \(j_0=\lceil su/M\rceil\), the last \(M+u\) slots fit a basis because \(j_0\le u\).
For \(u>0\) there are at least \(2M+1\) nonzero vectors available there, and for \(u=0\) exactly \(M\).
Separate summands keep columns distinct, and the generator ordering exhausts the \(D\) labels once.
The total rank is \(ms+j_0=\lceil qD\rceil\).
The last cost is less than \(2M(A+\delta)\), fixed at this \(s\), while the accumulated saving \((m-1)/(2s)\) diverges.
Factorization therefore proves (17) at every sufficiently large dyadic level.

For \(D>M\) the multiplier \(3^M\) is nonidentity.
At fixed \(s\) the mean difference tends to the integral for the fixed step function and its composition with \(\tau^M\).
The integral is at most \(2AMp=o(1)\) as \(s\to\infty\).
This separates the calibration from the small-measure trace data of (5).
It attains the two growing terms of (4) in the angular problem without claiming equality of the constant terms.

### Logical and source limits

The exact negation of the proposal in v35 allows a different shrinking sequence of strict records for every \(B_0\ge0\).
All sufficiently late records in that sequence must fail (2) for **every** assignment at **every** sufficiently large dyadic level, with the level threshold allowed to depend on the record.
Theorem 3 excludes choices with a positive proportion of rank in the specified direct summands, with both geometric orderings and no other columns in their sum.
An additional column in their joint span can survive conditioning, and an arbitrary ordering need not give (13).
No shrinking sequence of records is produced.
Such a genuine sequence would settle the small-measure alternative of the joint contract.
Neither the restricted obstruction nor the synthetic construction resolves G0001.
The radical transfer of v35 and any higher \(abc\) input are unused.

I checked the cited coding conventions and shortening passages directly.
The parity check for \(C^\perp\) has full rank \(r\), and the binary simplex lists one vector per projective point.
The size and coordinate restrictions in CFG+14 are unnecessary for the shortest representation argument given here.
I accept Con26j for all \(s\ge1\) after checking the splitting-field and maximal-order proofs.
I checked the adaptation of Con26i from the trace character to arbitrary nonzero binary functionals.
No algorithmic or arithmetic selection result is imported from these sources.

The link at v36 line 275 reaches the correct formula in Den09-U001.
In the original Den09 v1, §1, pp. 1–2, the integral and Jensen reference appear, but the root product is not displayed there and the normalized-height sentence on p. 1 misses division by the degree.
Smy08, p. 322, (1)–(2) and the following Jensen identity explicitly give the normalization used here, including integrable boundary zeros.
This is a locator qualification only.
All power and grid calculations use total log measure.

I checked the current lower grid comparison directly and verified in memory that omitting only the qualifier “for these integer inputs” and one adjacent space from the proof body reproduces the R1478 digest.
The integer hypothesis holds here.
The C147 v211 proof body matches the 27,339-byte working variant in R1527.
I followed its argument from the smooth prefix through the local period, the regrouping of all dilation indices divisible by each order, the shared-prime projections and the separated kernel sum.
I reuse its independent coverage of the underlying estimates, including the stated Sanders qualifications, at the exact scope of (1).
The v210 proof body matches the working digest in R1526 after omitting only the definition label and associated spacing.
The v208 and San20 texts match the updated digests in R1517.
I did not re-audit the full underlying analytic literature or the original proofs of foundational results.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C933 v36](../../claims/Yin_C_G0933_v36.md) | Entire working revision identified above, including the opening comparison and the proof boundary. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0933_v36.md#statement) | Common choices and normalizations, Theorem 1 (1)–(4) and the full four-theorem statement with its subsections and calibration below. |
| [Finding](#finding) | [Arithmetic](../../claims/Yin_C_G0933_v36.md#arithmetic) | Full powers, retained coefficients, rank, signs, all hypotheses and both conclusions of Theorem 2. |
| [Finding](#finding) | [Blocks](../../claims/Yin_C_G0933_v36.md#blocks) | Definition (6), Theorem 3 (7)–(8), isolation, free signs, dimensions and shrinking sequences. |
| [Finding](#finding) | [Shortest representation](../../claims/Yin_C_G0933_v36.md#proof) | Cosets, independence, shortening, conditioning (9), permutation and (1). |
| [Finding](#finding) | [Entropy](../../claims/Yin_C_G0933_v36.md#entropy) | All radius cases, rounding, inverse entropy expansion, (3) and both limits in (4). |
| [Finding](#finding) | [Separation](../../claims/Yin_C_G0933_v36.md#separation) | Stabilizer and inversion, degree cutoff, both integral differences, norm factors, (10) and (5). |
| [Finding](#finding) | [Divergence](../../claims/Yin_C_G0933_v36.md#divergence) | Grid and circle means, nonvanishing, sign in (11), uniform absolute moment and bounded sampling loss. |
| [Finding](#finding) | [Convolution](../../claims/Yin_C_G0933_v36.md#convolution) | Dual restrictions, signs shared across rows, normalized convolution, wrap, contraction and (12)–(15). |
| [Finding](#finding) | [Gauss estimate](../../claims/Yin_C_G0933_v36.md#gauss) | Phase, absolute character sum, normalization, first moment of the norm and exponent in (7). |
| [Finding](#finding) | [Rank sum](../../claims/Yin_C_G0933_v36.md#rank-bound) | Small and large dimensions, threshold, direct sum, absence of extra surviving columns, (8) and the obstruction to (2). |
| [Finding](#finding) | [Calibration statement](../../claims/Yin_C_G0933_v36.md#calibration) | Theorem 4, parameter order, exact signed mean, absolute limit (16) and eventual choices in (17). |
| [Finding](#finding) | [Angular construction](../../claims/Yin_C_G0933_v36.md#angular) | Ternary endpoints, exceptional probability, recurrence, (18), correction, mean and asymptotics. |
| [Finding](#finding) | [Full segments](../../claims/Yin_C_G0933_v36.md#segments) | Character sums, exceptional cost, grid limit at fixed dimension and uniformity in the starting label. |
| [Finding](#finding) | [Last summand](../../claims/Yin_C_G0933_v36.md#last-block) | Exact length, spanning and distinctness, ceiling rank, final cost, (17) and the iterated translation limit. |
| [Finding](#finding) | [Scope](../../claims/Yin_C_G0933_v36.md#limits) | Strict records, proposal, negation, limitations of the ordering and span conditions, and external source roles. |
| [Finding](#finding) | [Code conventions](../../claims/Yin_C_G0933_v35.md#statement) | All common choices, embedding average, natural logarithms and the mean versus maximum coset distance. |
| [Finding](#finding) | [Coefficient comparison](../../claims/Yin_C_G0933_v35.md#weights) | Nonnegative Walsh function and individual coefficient estimate, also verified directly. |
| [Finding](#finding) | [Strict records](../../claims/Yin_C_G0933_v35.md#records) | Definition (9) with all same-degree competitors and the strict drop from the previous degree. |
| [Finding](#finding) | [Selection proposal](../../claims/Yin_C_G0933_v35.md#criterion) | Assertion (10), quantifier order, exact negation and fixed-record choices only. |
| [Finding](#finding) | [Earlier necessary test](../../claims/Yin_C_G0933_v35.md#test) | Comparison with the order in (11) at small positive measure. |
| [Finding](#finding) | [Full powers](../../claims/Yin_C_G0933_v8.md#powers) | First trace argument, irreducibility and distinctness without the smallness restriction. |
| [Finding](#finding) | [Trace field](../../claims/Yin_C_G0933_v9.md#proof) | Real degree, inverse pairs, cyclicity and generator three at each dyadic level. |
| [Finding](#finding) | [Trace congruence](../../claims/Yin_C_G0933_v9.md#dyadic) | Coefficient congruence modulo eight and integral change of basis only. |
| [Finding](#finding) | [Observations](../../claims/Yin_C_G0910_v16.md#observations) | Rank on the rational perturbation space at the original degree. |
| [Finding](#finding) | [Rank formula](../../claims/Yin_C_G0910_v16.md#rank) | Equation (2) with empty prefix and one primitive orbit, triangular basis and recovery. |
| [Finding](#finding) | [Coefficient digits](../../claims/Yin_C_G0911_v1.md#digits) | Equation (3) with prime two, exponent four and full root lists. |
| [Finding](#finding) | [Root product](../../claims/Yin_C_G0933_v11.md#prime-budget) | Norm product in (8) at exponent four and the directly checked extension to eight, without prime-support hypotheses. |
| [Finding](#finding) | [Trace doubling](../../claims/Yin_C_G0933_v11.md#norm) | Identity (9) for exponents four and eight with its monomial sign. |
| [Finding](#finding) | [Grid comparison](../../claims/Yin_C_G0147_v202.md#grid) | Second inequality of (1), degree and grid conventions and nonnegativity of sampled means for integer polynomials. |
| [Finding](#finding) | [Interpolation](../../claims/Yin_C_G0147_v202.md#interpolation) | One-sided local error and its application to the maximum of the two logarithms. |
| [Finding](#finding) | [Absolute moment](../../claims/Yin_C_G0147_v211.md#statement) | Equation (1) for the quotient of powers eight and four, center zero, empty corrections and total measure twelve times the original. |
| [Finding](#finding) | [Moment inputs](../../claims/Yin_C_G0147_v211.md#inputs) | Nontorsion divisor, available Euler indices and the two finite cutoffs. |
| [Finding](#finding) | [Energy](../../claims/Yin_C_G0147_v211.md#energy) | Use of the interior interval and the global norm estimates. |
| [Finding](#finding) | [Smoothing](../../claims/Yin_C_G0147_v211.md#smoothing) | Local regularity and covering losses at the stated source scope. |
| [Finding](#finding) | [Period](../../claims/Yin_C_G0147_v211.md#period) | Shift size, integer period and progression lengths. |
| [Finding](#finding) | [Recovery](../../claims/Yin_C_G0147_v211.md#ramanujan) | Exact sum over all multiples before truncation, including primes dividing the period. |
| [Finding](#finding) | [Fibers](../../claims/Yin_C_G0147_v211.md#fibers) | Entropy and uniform projection loss for shared primes. |
| [Finding](#finding) | [Summation](../../claims/Yin_C_G0147_v211.md#summation) | Rough reciprocal sum and uniform separation of reduced fractions. |
| [Finding](#finding) | [Center](../../claims/Yin_C_G0147_v211.md#conclusion) | Absolute constant and absence of degree dependence in the first moment. |
| [Finding](#finding) | [Prefix](../../claims/Yin_C_G0147_v210.md#statement) | Hypotheses and estimates (1)–(3) as used by v211, with the underlying proof coverage reused. |
| [Finding](#finding) | [List](../../claims/Yin_C_G0147_v198.md#gap) | Integral formal expansion and the consequence of a finite expansion only. |
| [Finding](#finding) | [Subset extraction](../../claims/Yin_C_G0147_v208.md#energy) | Pairing and small doubling through (3) without the exterior coefficient gap. |
| [Finding](#finding) | [Sampling](../../claims/Yin_C_G0147_v208.md#transfer) | Prime sampling and normalization of the finite algebra norm. |
| [Finding](#finding) | [Prime sums](../../claims/Yin_C_G0147_v134.md#divisibility) | Reciprocal prime estimate with leading coefficient one. |
| [Finding](#finding) | [Ramanujan convention](../../claims/Yin_C_G0147_v151.md#prime-towers) | Primitive character sum only. |
| [Finding](#finding) | [Finite entropy](../../claims/Yin_C_G0288_v1.md#argument) | Chain rule and conditioning in (5) only. |
| [Finding](#finding) | [Field degree](../../claims/Yin_C_G0917_v42.md#field) | Half-conductor substitution, translated polynomial and conjugate pairs. |
| [Finding](#finding) | [Trace coordinates](../../claims/Yin_C_G0917_v49.md#field) | Real integral basis as used in v9, without any class-number conclusion. |
| [Finding](#finding) | [Digit gain](../../claims/Yin_C_G0904_v244.md#digits) | Universal symmetric coefficient calculation and iteration at two. |
| [Finding](#finding) | [Full list convention](../../claims/Yin_C_G0147_v215.md#statement) | Full power product with multiplicities behind the trace doubling identity. |
| [Finding](#finding) | [Individual decision](../../tasks/Yin_T_G0001_v1.md#decision-resume-adjacent-and-trace) | Active selection and unrestricted objective only. |
| [Finding](#finding) | [Individual contract](../../tasks/Yin_T_G0001_v1.md#contract) | Primitive normalization and completion alternatives for scope comparison. |
| [Finding](#finding) | [Joint contract](../../tasks/Yin_T_G0002_v1.md#contract) | Total measure of all nonzero integer polynomials, with no degree normalization or completion finding. |
| [Finding](#finding) | [Allocation](../../strategies/Yin_S_G0001.md#adaptive-allocation) | 15 December 2026 allocation and original-coefficient requirement as context only. |
| [Finding](#finding) | [Tower](../../strategies/Yin_S_G0020.md#tower) | Location of the arithmetic question only. |
| [Finding](#finding) | [Code question](../../strategies/Yin_S_G0020.md#codes) | Route context for the variable-rank test only. |
| [Finding](#finding) | [Mahler convention](../literature/Den09/Yin_U001.md#mahler-measure) | Probability integral, integrability, Jensen formula and total measure. |
| [Finding](#finding) | [Height qualification](../literature/Den09/Yin_U001.md#height-normalization-finding) | Scope of the normalization error in the original introduction. |
| [Finding](#finding) | [Den09](../../literature/pdf/Den09.pdf#page=1) | ArXiv v1, §1, pp. 1–2, integral and reference to Jensen, with the height sentence excluded. |
| [Finding](#finding) | [Smy08 convention](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Integral and root product including multiplicities and boundary zeros. |
| [Finding](#finding) | [Smy08](../../literature/pdf/Smy08.pdf#page=1) | ArXiv v2, printed p. 322, (1)–(2) and the displayed Jensen identity. |
| [Finding](#finding) | [Monic Eisenstein criterion](../literature/Con26d/Yin_U001.md#con26d-u001) | Theorem 4.1 at the recorded scope for the monic dyadic translate. |
| [Finding](#finding) | [Coset leaders](../../literature/pdf/IS15--arxiv-v2.pdf#page=2) | IS15 v2, §1, p. 2, minimum weight in a coset of the dual. |
| [Finding](#finding) | [Covering radius](../../literature/pdf/DMP26--arxiv-v1.pdf#page=2) | DMP26, arXiv:2511.02542v1, §1.1, pp. 2–3, Definitions 1.1–1.2 and (1.1)–(1.2) with binary alphabet and codimension r. |
| [Finding](#finding) | [Simplex convention](../../literature/pdf/BBMP21--arxiv-v3.pdf#page=3) | BBMP21 v3, §2, p. 3, projective columns over the binary field. |
| [Finding](#finding) | [Relative sum-free sets](../../literature/pdf/CFG+14--submitted.pdf#page=9) | CFG+14 submitted manuscript, §3, p. 9, definition relative to the column set. |
| [Finding](#finding) | [Shortest expression](../../literature/pdf/CFG+14--submitted.pdf#page=10) | Lemma 4, opening of the proof on p. 10, method only. |
| [Finding](#finding) | [Shortening](../../literature/pdf/CFG+14--submitted.pdf#page=12) | Lemma 5, Case 2, pp. 12–13, replacement of several vectors by one. |
| [Finding](#finding) | [Complete blocks](../../literature/pdf/CFG+14--submitted.pdf#page=13) | Remark 4, p. 13, comparison with disjoint complete blocks only. |
| [Finding](#finding) | [Cyclicity](../../literature/pdf/Con26j.pdf#page=2) | Con26j, 13-page notes, Lemma 1.6 and proof, p. 2, including the trivial multiplicative group. |
| [Finding](#finding) | [Existence](../../literature/pdf/Con26j.pdf#page=3) | Theorem 2.2 and proof, pp. 3–4, prime two and every positive degree. |
| [Finding](#finding) | [Gauss sums](../../literature/pdf/Con26i.pdf#page=1) | Con26i, 19-page notes, Definition 2.1, Theorem 2.2(2) and proof, pp. 1–2, zero extension and change of additive character. |
| [Finding](#finding) | [Fourier convention](../literature/San20/Yin_U001.md#finite-abelian-fourier-algebra-norm) | Probability transform and counting on the dual in the v211 dependency. |
| [Finding](#finding) | [Regularity](../literature/San20/Yin_U001.md#local-regularity) | San20 v5, Propositions 8.1 and 7.1 and Lemmas 4.2 and 3.8 within the recorded v211 review scope. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | Code definitions, coefficient test, record and selection quantifiers and earlier necessary estimate only. |
| [Finding](#finding) | [R1822](Yin_R_G1822_v1.md#finding) | Full power degrees and first trace argument of v8. |
| [Finding](#finding) | [R1848](Yin_R_G1848_v1.md#finding) | Dyadic field, generator and three coefficient digits of v9. |
| [Finding](#finding) | [R1668](Yin_R_G1668_v1.md#finding) | Original affine rank and integral trace coordinates. |
| [Finding](#finding) | [R1126](Yin_R_G1126_v1.md#finding) | Full polynomial congruence with all exponent valuations. |
| [Finding](#finding) | [R1855](Yin_R_G1855_v1.md#finding) | Inverse-pair norm count in (8) and doubling sign in (9) of v11. |
| [Finding](#finding) | [R1478](Yin_R_G1478_v1.md#finding) | Second grid inequality, singularities and interpolation with the integer-input clarification. |
| [Finding](#finding) | [R1527](Yin_R_G1527_v1.md#finding) | Whole v211 estimate, working variant, exact summation, uniformity and accepted analytic inputs. |
| [Finding](#finding) | [R1526](Yin_R_G1526_v1.md#finding) | Smooth prefix hypotheses, both cutoffs and reviewed working text. |
| [Finding](#finding) | [R1516](Yin_R_G1516_v1.md#finding) | Small doubling and the recorded qualifications to the intermediate Sanders estimates. |
| [Finding](#finding) | [R1517](Yin_R_G1517_v1.md#finding) | Updated v208 and San20 texts and v208 subset extraction. |
| [Finding](#finding) | [R1691](Yin_R_G1691_v1.md#finding) | Locator for the v210 definition label difference only, verified by digest here. |
| [Finding](#finding) | [R1565](Yin_R_G1565_v1.md#finding) | Degree and real embeddings in the dyadic field calculation. |
| [Finding](#finding) | [R1573](Yin_R_G1573_v1.md#finding) | Real field and integral coordinates only. |
| [Finding](#finding) | [R562 v1967](Yin_R_G0562_v1967.md#finding) | Coefficient contraction with multiplicities, including at two. |
| [Finding](#finding) | [R1816](Yin_R_G1816_v1.md#finding) | Convention for full root powers only. |
