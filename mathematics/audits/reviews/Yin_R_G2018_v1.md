---
author: Yin
---

# Integer word fibers, loss of parity under reduction and the small-frequency limits in C933 v74

<a id="finding"></a>
## Independent whole-proof finding

At 2026-12-16T01:32 UTC I found the [full statement and argument of C933 v74](../../claims/Yin_C_G0933_v74.md#statement) mathematically supported under the stated hypotheses.
This covers Theorems 1, 2, 4 and 6, Propositions 3 and 5, equations (1)–(30), the finite example and all limiting qualifications.
The polynomial parity bound on eligible records is equivalent to an eventual lower bound of order \(1/\log d\) for the total logarithmic measure.
Neither that bound nor a sequence violating it is established.
The unrestricted Lehmer problem remains open here.

Sheng Yin is the human record author.
I worked as a separate Codex reviewer outside proof development and repair, without collaborator dialogue, proposer discussion or defense.
I received the fixed path, digest, Task and allocation context, review questions and source locators.
Before opening the candidate I verified working-file SHA-256 `2B0C46FBC928B59C72D4E2553F218496B49C8D1EFFFC3A54163BCE88B05CCDBC`.
The finding covers all 41,888 bytes through line 679 before any decision append.
I read the applicable rules and Task materials, the fixed argument, its mathematical inputs and the relevant source passages.
I treated review references in those materials as locators and formed my first findings before consulting prior project verdicts.
I then compared the selected decisions, earlier findings, relationships and bindings with the actual uses below.
I found no local `mathematics/erratum.md` or relevant pending objection.
This is a mathematical review without proof-assistant verification, adoption or Task completion.

### A partition of labels and its exceptional mass

The support in (1) contains zero and \(v_0\).
Multiplication by \(X^i\) is injective by coprimality over \(\mathbb Q\) and monic division, including for repeated factors.
The two equiprobable translates in v68 give \(J=\mathbb E g(t)\) and \(V=\mathbb E|t|\) under the mixture, where \(t\) is the relative difference of the masses and \(g(t)\ge t^2/2\), including the endpoints.
Thus \(V^2\le2J\) uses only finite additive laws.
The ordered information bound of v69 gives (5) at retention \(r\).
There is no use of the two margins of the interior theorem.
For \(N=0\) one has \(U\ge\log2\), so \(k=0\) and Theorem 1 makes no assertion.
The one-word empty mask and the empty nonconstant list in degree one are allowed.

For each \(z\), one alternating pairing leaves at most \(\tfrac12\sum_i|m_i-m_{i+1}|\) unmatched labels because the two parity choices cover every adjacent edge once between them.
This includes the edges at both ends of the finite support, also for negative constants.
Each choice uses every label at most once.
Summing and normalizing gives exactly \(V(C)\) as the upper bound.
The earlier two-copy matching of C283 alone would allow reuse of a label.

For fixed disjoint colors the word restrictions are independent.
Under exclusive assignment the decreasing functions used in (6) are the variations, by convolution.
At one site the multiplier \(1-\sum_i r t_i\) is at most \(\prod_i(1-r t_i)\) for the relative drops \(0\le t_i\le1\), and a zero prefactor makes both products zero.
Sitewise replacement therefore gives the product bound with unchanged marginals.
Here \(r=\rho/k\), so \(\sqrt{2U/r}\le1/16\).
If \(K<l\), at least \(\lceil k/2\rceil\) restrictions are singletons, giving \(2^k16^{-k/2}=2^{-k}\) as a union bound.
Minimizing this fraction over colorings at each mask preserves the average bound and takes place before sampling the word.

Addition in the power basis preserves \(z\) throughout a cube and gives \(T^{s_*}(1+T)^K\) with integral multiplicities.
Factoring only for \(K\ge l\) proves (2) with nonnegative integer coefficients in both Laurent polynomials.
Conditional on the chosen part, the orientations are uniform.
The expectation of \(3^{-J_+}\) is \((2/3)^K\), giving the tail factor \(2/3^{3/4}\) in each direction.
Since \(K/4\ge k/8\) on the large parts, the interval of possible changes contains every required integer simultaneously outside the event bounded in (3).
The difference polynomial minus that integer has zero remainder, giving (4) in the original order.

At parity all large cubes vanish.
With the mask revealed the signed numerator at \(z\) is \(E_{B,z}(-1)\) against \(F_{B,z}(1)\).
Hiding the mask mixes the counts with weights \(p_B2^{-|B|}\) before division and squaring, giving (7) only on positive-mass fibers.
Multiplication by \((2c)^N\) at \(\rho=b/c\) gives \(b^{|B|}(2(c-b))^{N-|B|}\), including the stated half-retention and full-retention cases.
The average estimate gives no uniformly small bound in every fiber.
For the comparison with C291, the full-rank sign residual includes both terms of v69 (6).
Projecting onto \((-1)^{Y_0}f(Z)\) kills the tail linear terms by the independent fresh sign and gives coefficient \((1-\ell)M\).
A lower bound on the total residual need not give one on this projection.

### The two mask laws

For the revealed law the fresh-sign correlation has squared modulus \(\sin^2(\pi t)|m_{B,z}(t)|^2\) in the notation of v69.
The posterior second moment bounds it independently of \(t\), and the fair information dominates half that moment after averaging.
Submultiplication over disjoint masks and exclusive coloring give \((2jU/(\rho a))^j\) for \(j\) colors.
Rounding \(\rho a/(2\mathrm e U)\) down costs at most a factor \(\mathrm e\) when the floor is positive.
The cap one covers the other case.
Conditional convexity bounds every coarser squared amplitude by the conditional mean of the finer maximum, proving (9) even for adaptive frequencies.

For (12) the unit constant and positive measure give a nonempty interior factor with absolute root product \(e^{-\eta}\).
Its local powers decay for each fixed input even with multiplicities, and the cyclic power basis makes the Gramian positive definite.
Reduction to this factor in the original order followed by normalization gives the identity orbit sum.
Subtracting the shifted sum and taking determinants gives \(p=1-e^{-2\eta}\) and operator norm at most one.
Testing the orbit sum on \(v\) and dividing by \(p^2\) gives \(\sum_{j\ge0}w_j^2=1/p\).
Removing \(w_0^2=1\) leaves exactly \(1/(e^{2\eta}-1)\), with \(|w_j|\le1\).
No uniform decay rate for the matrix powers enters.

The phase from \(\Lambda(Z)\) is observable for any fixed representative.
For hidden masks the effective digits are independent with parameter \(\rho/2\), giving loss coefficient \(\rho(2-\rho)\) after squaring.
For revealed masks one squares the fixed-mask product first, then averages over retentions to obtain coefficient \(\rho\).
These are the two products in (13).
At parity the hidden chord costs \(-\log((1-\rho)^2)\) times the squared sine, hence \(2C_\rho/(e^{2\eta}-1)\le C_\rho/\eta\) for \(\rho<1\).
For \(a<1\), taking \(\pi t=\arcsin\sqrt a\) bounds every individual loss by \(\lambda a\) and its sum by \(\lambda(\arcsin\sqrt a)^2/(e^{2\eta}-1)\).
The logarithmic cost is at most this sum divided by \(1-\lambda a\), also for \(\rho=1\).

### Powers, rank and strict records

The \(h\) divided derivatives at \(\alpha\) are integral by the binomial formula.
Equality of the lists is equivalent to divisibility of the difference by \(P^h\) by conjugacy, separability and monic division.
At a place \(\beta\) put \(A=n^{j+1}\max(1,|\beta|)^{n-1}\).
Centering gives radius at most \(A/2\), including identically zero derivatives.
The half-open cells of C281 separate distinct algebraic integers because a nonzero difference has absolute norm at least one.
There are at most \(A+2\) real intervals or \((\sqrt2 A+2)^2\) complex squares, within \(4A\) per real dimension since \(A\ge1\).
Multiplying over places and derivative indices gives the error in (14) and a measure term \(h(n-1)\mu/n\le h\mu\) for every \(N\ge0\).

Each full block of \(D\) consecutive tail columns is unimodular since \(|Q(0)|=1\).
For \(m\ge1\), independence across blocks gives the product of the annihilation probabilities for each nonzero binary row.
Adding the zero row, applying Hölder with exponent \(m\) and permuting the binary rows by each block gives \((1+(1-\rho)^m)^D\).
The zero row costs exactly one, also at \(\rho=1\).
An odd maximal minor ensures full rational rank.
The weaker rational basis hypothesis of the torus comparison alone would not ensure the required bijections modulo two.
The full multiplication matrix includes the coefficient column even when the sampled word is short.
At \(h=1\) its restriction to the reciprocal perturbations is injective of rank \(g\).
For fixed \(h>1\) unique monic factorization recovers \(P\) from \(P^h\).
These input facts are separate from rank after erasure and from any single scalar test.

At bounded degree the coefficient bounds at \(M\le2\) and the constant two give attainment.
A strict decrease below the threshold forces the actual degree, unit extreme coefficients and irreducibility by removal of zero roots and additivity on integral factors.
Smyth gives reciprocity, and inversion has no fixed root, so \(d\) is even.
Failure of the unrestricted gap forces such records tending to zero, with no specified rate.

At \(N=3d^2\), (9) yields (16) with the same \(\rho_0\) even if \(\rho\) depends on \(P\).
After multiplication by \(\log d\), the right side of (16) tends to \(\rho_0/(2\mathrm e A)>0\) and the support error tends to zero.
Conversely (10) at \(\rho_0<1\) gives \(A=C_{\rho_0}/c\) and \(A_1^{(1)}\ge H_1^{(1)}\).
This also covers bounded record degrees by eventual vacuity.
For each law write \(L_1\) for its mean squared parity bias at level one.
At fixed \(0<\rho_0<1\) the exact negation requires, for every \(A>0\) and \(d_0\ge2\), one eligible record of degree \(d\ge d_0\) with \(L_1(\rho)<d^{-A}\) for every \(\rho\in[\rho_0,1]\).
By the equivalence this amounts to records with \(d\to\infty\) and \(\mu\log d\to0\).
Such records would answer the joint question in the small-measure direction.
A failed individual test supplies no such sequence.

For (17) the relative error is \(O(h\log d/(d\mu))\).
Voutier gives \(1/\mu<\log^3(3d)/2\), hence the uniform \(O(\log^7(3d)/d)\) for \(1\le h\le1/\mu\).
When \(h\mu\to0\) and \(\rho\ge\rho_0\), rounding gives \(k\sim\rho/(512h\mu)\) and \(l\sim k/2\).
Both errors in (3) then decay exponentially in \(\rho/(h\mu)\).
Here \(m=\lfloor3d/h\rfloor\) and \(hd\,e^{-\rho_0 m}\to0\), so (15) tends to zero and the two events hold jointly by a union bound.
At level one the liminf of \(-\mu\log H_1^{(1)}\) is at least \(\rho_0/(2\mathrm e)\), allowing infinite costs.
A subexponential lower bound as specified would exclude shrinking records.
The fixed-density limsup for \(\rho<1\) is at most \(C_\rho\), giving the stated \(1/(4\mathrm e)\) and \(\pi^2\log2/4\) for \(\rho_0=\rho=1/2\).

### Signed descent

For any common horizon, reduction fixes constants, with \(Z_1=R_hZ_h\) and \(s_1=s_h+c_h(Z_h)\).
For the hidden law \(Z_1\) is observable from \(Z_h\), and the signed fine conditional mean has square \(M_h^2\).
Conditioning it on \(Z_1\) gives \(M_1\), so its expected conditional variance is exactly the difference in (18).
Keeping \(B\) at both levels gives the revealed identity.
At other frequencies the carry has unit phase and conditional convexity still gives monotonicity of the adaptive maxima.
For \(h=1\) the carry vanishes.
For \(h\ge2,\ N\ge d\) the isolated digit at \(d\) has odd carry \(-P(0)\).
At \(N=d,\rho=1\) under the coefficient restriction, each zero interior coefficient gives two choices for a doubly occupied fiber coordinate, each nonzero one only one.
Thus \(2^{z_0+1}\) of the \(2^d\) words cancel in pairs at level one, whereas all fine constants vanish.
This verifies the sign and both finite values.

For \(0<\rho<1\), (10) and the ordering of the mask laws ensure positivity at both levels.
For either ratio in (19), multiplying its negative logarithm by \(\mu\) gives a lower bound
\[
  \frac{\rho\mu}{2\mathrm e U_1}-\mu-\frac{C_\rho}{h}.
\]
On shrinking records with \(N=3d^2\), only \(U_1\) needs (17).
This proves (20) for arbitrary \(h\to\infty\), even when \(hd>N\), and the fixed-\(h\) bound is positive for \(h>2\mathrm e C_\rho/\rho\).
There is no ratio assertion at full retention.
Under the additional assumption \(\mu\log d\to0\), the chosen ceiling gives \(1/\log d\le h\mu<1/\log d+\mu\).
The fine lower bound is therefore at least \(d^{-C_\rho}\), while \(1/\mu\) dominates \(\log d\), giving the claimed decay faster than every power for the coarse bias and ratio.

### Uniformity in the frequency

In (23) the revealed experiment has \((r,q)=(\rho,1/2)\).
The hidden experiment has \((r,q)=(1,\rho/2)\) because the entire vector of masked bits has the product law with that prior.
For fixed \(q>0\) in the stated range and variable \(r\), revealing the retained digits in order after the mask gives the sum entropy.
Subtracting the prefix and using injective shifts identifies the contribution at \(i\) given retention with the averaged first-digit information at horizon \(N-i\).
Independent extra noise cannot increase that information by the Markov chain of C282 for any such prior.
The \(n\) contributions thus total at least \(nr I(b_0;Y\mid B)\) and at most \(nU\).
This verifies (24) for the biased law independently of the fair-bit estimate.

Put \(x=p/r\to0\) and \(v=q(1-q)\) as in (25).
Observability gives \(\mathbb E[gT]=v\), and (12) gives \(\mathbb E T^2\le v(1+1/x)\).
Only fourth powers and paired squares survive in the fourth moment of the independent centered terms, so \(\mathbb E T^4=O_q(x^{-2})\).
For \(t=xT/v\), the tilt is measurable given the observation, \(\mathbb E[tg]=x\), \(v\mathbb E t^2\le x+x^2\), and \(\mathbb E|t|^3=O_q(x^{3/2})\).
The bounded third derivative gives expected divergence to the tilted law at most \(x(U/p-1/2)+O_q(x^{3/2})=o(x)\).
The curvature \(1/(u(1-u))\ge4\) gives the factor two in the binary squared distance, extending to posterior endpoints by continuity.
The Taylor error in the tilted mean has mean square \(O_q(\mathbb E t^4)=O_q(x^2)\).
This proves (25) with no lower bound on \(r\) beyond \(p/r\to0\).

Both \(T\) and \(\mathcal F=\sigma(B,Z)\) are observable from \((B,Y)\).
Replacing \(g\) inside the conditional correlation by \(X_0\) and using independence from the tail gives \(\phi'(\sqrt x t)F(t)\) after multiplication by \(i\).
The \(xT\) term gives \(\sqrt x\,(\phi(\sqrt x t)F(t))'\), with the derivative in \(t\).
Thus the coefficient after division in (26) is \((1-x)\phi'/(\sqrt x\,\phi)\).
On a fixed \([-L,L]\), \(|\phi(\sqrt x t)|\ge1/2\) eventually and this coefficient is \(-vt+O_{q,L}(\sqrt x)\).
The remaining error is bounded on the entire interval by \(2\mathbb E[|g-xT|\mid\mathcal F]/\sqrt x\), of vanishing \(L^2\) norm.
The integrating factor is bounded there, so (27) controls the supremum before expectation.

Further thinning by \(2q\) makes the final set \(C\) have retention \(2qr\).
Given \(C\), the fair digits are independent of the original mask, and observing their nonconstant remainder preserves that conditional independence from the mask.
Convexity therefore bounds the biased maximum by the revealed fair one in expectation.
The centering phase drops out of the modulus.
The complementary range \(L\le |t|\le\pi/\sqrt x\) corresponds to the threshold \(\sin^2(L\sqrt x/2)\).
For fixed \(L\) the exponent subtracted in (9) tends to \(qL^2/(2\mathrm e)\) since \(rx=p\) and \(U/p\to1/2\).
This proves (28) without dividing by a characteristic function away from zero.
When \(a/x\to b'<\infty\), the lower endpoint tends to \(2\sqrt{b'}\).
On a larger fixed interval the squared Gaussian maximum tends to \(e^{-4vb'}\), including one at \(b'=0\).
The expected increase outside is bounded by (28) before sending \(L\to\infty\), proving (29) for adaptive choices.

For disjoint fixed sets the characteristic functions multiply conditional on the separate lists \(Z_i\).
Conditioning back on their sum bounds each squared amplitude by the conditional mean of the product of the separate squared maxima.
Averaging factors this bound and gives monotonicity under inclusion, so the exclusive-color comparison applies in (30).
For \(a/x\to\infty\), \(k'=\lfloor a/x\rfloor\sim a/x\) and \(x'=k'x\sim a\to0\).
Equation (29) at retention \(r/k'\) gives a positive limiting factor \(e^{-4v}\).
Taking the logarithm per color gives \(4v-o(1)\) as a lower bound on the cost, requiring no convergence rate relative to \(k'\).
The products \(4vr\) are \(\rho\) and \(\rho(2-\rho)\) respectively.
Combining with (11), \(U/(e^{2\eta}-1)\to1/2\) and \((\arcsin\sqrt a)^2/a\to1\) gives \(1/2\) and \((2-\rho)/2\) in (21).
Substitution of \(b'=rb/2\) gives the two exponents in (22).
The record application uses \(h\mu\to0\) and the original \(N=3d^2\).
The fixed prefactor contributes \(o(1)\) to the normalized logarithm in (21).
At parity a strict improvement over the leading cost in (10) would require \(c>C_\rho/\rho\ge\pi^2/4\), since \(-\log(1-\rho)\ge\rho\).
The limits themselves concern \(a\to0\) at fixed positive \(\rho\).

### Evidence and source limits

The pre-assessment prefixes of v69, v55, v35 and C910 v16 match the respective digests in R2013, R1995, R1890 and R1668.
Omitting only the two attribution sentences at current v68 lines 277–278 and the four source sentences at v62 lines 494–497 reproduces the digests in R2010 and R2003 respectively.
I checked the added qualifications separately.
The v62 zero-root issue is outside this use.
I checked the relevant arguments directly, preserving the self-review status of R535 and R539 and using the other findings only at the scopes below.

I found no unresolved source obligation for this argument.
I accept Smy71, printed p. 169, using the retained primary inspection.
For the minimal polynomial of an algebraic integer other than zero or one, \(M(P)<\theta_0\) implies reciprocity.
I checked Vou96, arXiv:1211.3110v1, pp. 1 and 4, directly and accept Corollary 2 for a nonzero nontorsion root of degree \(d\ge2\).
Its lower bound applies to \(d\,h(\alpha)=\mu\).
I did not re-audit either external proof.
For attribution I used the earlier checks of Gun11 for half the \(L^1\) distance, MT10 and MMT12 for finite entropy, and EH14 for binary divergence with full \(L^1\) distance \(2|u-y|\).
The chain rule reference is Madiman and Tetali, arXiv:0901.0044v2.
The color and contraction methods have the BBL09 and BV20 comparisons recorded in v69 and R2013.

I checked GW17, arXiv:1412.3980v1, §2.2, pp. 7–8, (2.3)–(2.8) and Lemmas 2.2–2.3.
Positive adjacent overlap permits extraction of an independent fair step in law and the construction combines independent summands.
The disjoint integer labels and exclusive color sets in (2) require the local argument.
I compared AVR12, Theorem 2 and (11)–(14), printed p. 3499, with arXiv:1104.1217v3, p. 3.
Both use logarithmic derivatives for exact linear estimation with independent additive noise.
Here (25) controls the error, and (26)–(28) use only local division.
Neither comparison supplies an external limit or regression theorem to the proof.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Question and provenance](../../claims/Yin_C_G0933_v74.md#origin) | Opening summary, endpoint question and comparison with v68 and v69. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0933_v74.md#statement) | Whole experiment and all six results with their respective hypotheses, quantifiers and limits, including (1). |
| [Finding](#finding) | [Word counts](../../claims/Yin_C_G0933_v74.md#counts) | Laurent polynomials, labeled cubes, Theorem 1 and (2)–(4). |
| [Finding](#finding) | [Adjacent constants](../../claims/Yin_C_G0933_v74.md#proof) | Two-law bound (5), injectivity, convolution and both alternating matchings. |
| [Finding](#finding) | [Products](../../claims/Yin_C_G0933_v74.md#colors) | Exclusive masks, singleton probabilities in (6), choice before sampling and integer extraction. |
| [Finding](#finding) | [Orientations](../../claims/Yin_C_G0933_v74.md#orientations) | Both binomial tails, rounding, simultaneous changes and divisibility in (4). |
| [Finding](#finding) | [Signed counts](../../claims/Yin_C_G0933_v74.md#exception) | Revealed counts, hidden mixture, rational weights, (7) and residual comparison. |
| [Finding](#finding) | [Mask laws](../../claims/Yin_C_G0933_v74.md#bias) | Theorem 2, (8)–(13), adaptive maxima, normalized row, both products, endpoints and constants. |
| [Finding](#finding) | [Powers and rank](../../claims/Yin_C_G0933_v74.md#powers) | Proposition 3, divided derivatives, support and rank in (14)–(15), full arithmetic observation. |
| [Finding](#finding) | [Strict records](../../claims/Yin_C_G0933_v74.md#records) | Theorem 4, both implications for each law, (16), exact negation and limits for the Task. |
| [Finding](#finding) | [Record scales](../../claims/Yin_C_G0933_v74.md#scales) | Uniform error in (17), rank and cube events, exponential costs and half retention. |
| [Finding](#finding) | [Reduction](../../claims/Yin_C_G0933_v74.md#descent) | Proposition 5, (18)–(19), both conditioning fields, positivity and general phases. |
| [Finding](#finding) | [Finite example](../../claims/Yin_C_G0933_v74.md#carry) | Odd carry, double and singleton counts and the two values at full retention. |
| [Finding](#finding) | [Loss ratios](../../claims/Yin_C_G0933_v74.md#ratios) | Both laws in (20), fixed and unbounded powers, ceiling and additional rate hypothesis. |
| [Finding](#finding) | [Low frequencies](../../claims/Yin_C_G0933_v74.md#frequency) | Theorem 6, both regimes in (21)–(22), record specialization and upper limits from (11). |
| [Finding](#finding) | [Biased posterior](../../claims/Yin_C_G0933_v74.md#posterior) | Experiments (23), information bound (24), tilted law, moment errors and (25). |
| [Finding](#finding) | [Conditional Fourier estimate](../../claims/Yin_C_G0933_v74.md#characteristic) | Equation (26), compact uniformity, further thinning, tail and moving endpoint in (27)–(29). |
| [Finding](#finding) | [Growing ratios](../../claims/Yin_C_G0933_v74.md#amplification) | Submultiplication in (30), varying retention, both constants and the limitation at parity. |
| [Finding](#finding) | [Sources](../../claims/Yin_C_G0933_v74.md#sources) | Direct dependencies, selected prior evidence, attributions, comparisons and remaining question. |
| [Finding](#finding) | [Individual decision](../../tasks/Yin_T_G0001_v1.md#decision-resume-adjacent-and-trace) | Active selection and objective only. |
| [Finding](#finding) | [Individual contract](../../tasks/Yin_T_G0001_v1.md#contract) | Primitive normalization and unrestricted positive gap. |
| [Finding](#finding) | [Joint contract](../../tasks/Yin_T_G0002_v1.md#contract) | Full integer-polynomial alternatives and completion boundary only. |
| [Finding](#finding) | [Joint decision](../../tasks/Yin_T_G0002_v1.md#decision-initial) | Scope of the common objective. |
| [Finding](#finding) | [Allocation](../../strategies/Yin_S_G0001.md#adaptive-allocation) | 16 December 2026 UTC endpoint, erasure and arithmetic questions for context only. |
| [Finding](#finding) | [v69 experiment](../../claims/Yin_C_G0933_v69.md#statement) | Support with the extra first position, finite information in nats and fixed-mask laws. |
| [Finding](#finding) | [v69 amplitudes](../../claims/Yin_C_G0933_v69.md#characters) | Theorem 1, (3), maximum after both observations and all retention probabilities. |
| [Finding](#finding) | [v69 sign predictor](../../claims/Yin_C_G0933_v69.md#posterior) | Fixed-mask definition and parity decomposition (6) only. |
| [Finding](#finding) | [v69 information](../../claims/Yin_C_G0933_v69.md#proof) | Shift argument, (10), fair first-sign comparison and frequency-independent bound. |
| [Finding](#finding) | [v69 splitting](../../claims/Yin_C_G0933_v69.md#colors) | Disjoint sets, decreasing functions, (11)–(12), rounding and conditional convexity. |
| [Finding](#finding) | [v69 projection](../../claims/Yin_C_G0933_v69.md#orthogonal) | Projection coefficient and nonnegative remainder in (6). |
| [Finding](#finding) | [v69 interior factor](../../claims/Yin_C_G0933_v69.md#contraction) | Direct reduction, decay with multiplicities, cyclic Gramian and (14). |
| [Finding](#finding) | [v69 blocks](../../claims/Yin_C_G0933_v69.md#denominators) | Unimodular block argument in (30) as comparison for (15). |
| [Finding](#finding) | [v69 sources](../../claims/Yin_C_G0933_v69.md#inputs) | BBL09 and BV20 attribution, scope of entropy and rank comparisons. |
| [Finding](#finding) | [v69 selection](../../claims/Yin_C_G0933_v69.md#decision-first-digit-cubic-error) | Selected finite and contraction inputs only, excluding the cubic asymptotic. |
| [Finding](#finding) | [R2013](Yin_R_G2013_v1.md#finding) | Independent verification of the foregoing v69 interfaces and method attributions. |
| [Finding](#finding) | [Entropy references](Yin_R_G2013_v1.md#entropy-sources) | MT10 Lemma IV, MMT12 Corollary 2.6(1) and EH14 (34) and Theorem 31. |
| [Finding](#finding) | [v68 setting](../../claims/Yin_C_G0933_v68.md#statement) | Fair sums and ambient hypotheses distinguished from the two-law argument. |
| [Finding](#finding) | [v68 margins](../../claims/Yin_C_G0933_v68.md#interior) | Two-sided requirement of the interior estimate, for comparison. |
| [Finding](#finding) | [v68 increment](../../claims/Yin_C_G0933_v68.md#derivative) | Mixture, convexity, total variation in (12) and subsequent source sentences. |
| [Finding](#finding) | [v68 selection](../../claims/Yin_C_G0933_v68.md#decision-random-retention-and-prescribed-omissions) | Selected variation calculation only. |
| [Finding](#finding) | [R2010](Yin_R_G2010_v1.md#finding) | Independent check of v68 (12) and the separate two-sided condition. |
| [Finding](#finding) | [Variation reference](Yin_R_G2010_v1.md#variation-source) | Gun11, Corollary II.3 and Example II.4, pp. 3–4, convention and factor two. |
| [Finding](#finding) | [Discrete submodularity](Yin_R_G2010_v1.md#discrete-source) | MMT12, p. 9, independent discrete group summands. |
| [Finding](#finding) | [v62 setting](../../claims/Yin_C_G0933_v62.md#statement) | Measure and multiplicity conventions. |
| [Finding](#finding) | [v62 curvature](../../claims/Yin_C_G0933_v62.md#digits) | Binary estimate in the proof of (8) with its endpoints. |
| [Finding](#finding) | [v62 normalization](../../claims/Yin_C_G0933_v62.md#application) | Cyclic normalization and distinction from the reversed construction. |
| [Finding](#finding) | [v62 sources](../../claims/Yin_C_G0933_v62.md#scope) | Later endpoint and source clarifications, in particular EH14. |
| [Finding](#finding) | [v62 selection](../../claims/Yin_C_G0933_v62.md#decision-largest-fiber-through-cubic-order) | Binary and normalization calculations only. |
| [Finding](#finding) | [R2003](Yin_R_G2003_v1.md#finding) | Independent curvature and normalization checks, EH14 convention and irrelevant zero-root caveat. |
| [Finding](#finding) | [v55 setting](../../claims/Yin_C_G0933_v55.md#statement) | Measure of the minimal polynomial, unit and length conventions. |
| [Finding](#finding) | [v55 eligibility](../../claims/Yin_C_G0933_v55.md#records) | Exact record definition, strict threshold and shrinking sequence implication. |
| [Finding](#finding) | [v55 selection](../../claims/Yin_C_G0933_v55.md#decision-incidences-on-one-return) | Record scope only. |
| [Finding](#finding) | [R1995](Yin_R_G1995_v1.md#finding) | Independent check of eligibility and strict decrease. |
| [Finding](#finding) | [v35 setting](../../claims/Yin_C_G0933_v35.md#statement) | Distinction between the earlier conjugate assumptions and record selection. |
| [Finding](#finding) | [v35 minima](../../claims/Yin_C_G0933_v35.md#records) | Attainment in (9), all integer competitors, unit, irreducibility, reciprocity and even degree. |
| [Finding](#finding) | [v35 selection](../../claims/Yin_C_G0933_v35.md#decision-dyadic-code-transfer) | Record reduction only. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | Independent scope and fixed input for v35. |
| [Finding](#finding) | [R1890 record argument](Yin_R_G1890_v1.md#records-and-the-variable-rank) | Strict descent, threshold and existence conditional on failure of the gap. |
| [Finding](#finding) | [C910 setting](../../claims/Yin_C_G0910_v16.md#statement) | Original degree and reciprocity convention. |
| [Finding](#finding) | [C910 observations](../../claims/Yin_C_G0910_v16.md#observations) | Dimension and rank on the reciprocal perturbation space. |
| [Finding](#finding) | [C910 selection](../../claims/Yin_C_G0910_v16.md#decision-rank-at-an-integral-minimum) | Rational observation comparison only. |
| [Finding](#finding) | [R1668](Yin_R_G1668_v1.md#finding) | Independent scope for the observation convention and rank threshold. |
| [Finding](#finding) | [C281 domain](../../claims/Yin_C_G0281_v1.md#statement) | Nonzero algebraic integer and all lengths. |
| [Finding](#finding) | [C281 setup](../../claims/Yin_C_G0281_v1.md#argument) | Field, evaluation, minimal polynomial and normalization. |
| [Finding](#finding) | [C281 cells](../../claims/Yin_C_G0281_v1.md#norm-grid-support-bound) | Norm separation, half-open cells, complex multiplicity and absolute constant in (1). |
| [Finding](#finding) | [C281 selection](../../claims/Yin_C_G0281_v1.md#decision-complete-retained-proof-adoption) | Cell estimate only. |
| [Finding](#finding) | [R535 on C281](Yin_R_G0535_v1.md#current-effective-height-one-finding) | Self-review of the original cell argument. |
| [Finding](#finding) | [C282 domain](../../claims/Yin_C_G0282_v1.md#statement) | Independent fair summands in an abelian group. |
| [Finding](#finding) | [C282 setup](../../claims/Yin_C_G0282_v1.md#argument) | Finite entropy and logarithm base. |
| [Finding](#finding) | [C282 addition](../../claims/Yin_C_G0282_v1.md#entropy-set-function-thinning) | Markov chain in the proof of (2) and applicability to a biased prior. |
| [Finding](#finding) | [C282 selection](../../claims/Yin_C_G0282_v1.md#decision-complete-retained-proof-adoption) | Independent addition only. |
| [Finding](#finding) | [R535 on C282](Yin_R_G0535_v1.md#current-thinning-poisson-finding) | Self-review of diminishing increments. |
| [Finding](#finding) | [C283 domain](../../claims/Yin_C_G0283_v1.md#statement) | Original unit hypotheses and finite two-law convention. |
| [Finding](#finding) | [C283 setup](../../claims/Yin_C_G0283_v1.md#argument) | Original binary orbit and notation. |
| [Finding](#finding) | [C283 divergence](../../claims/Yin_C_G0283_v1.md#binary-increment-js-divergence) | Mixture, variation constants and convolution. |
| [Finding](#finding) | [C283 matching](../../claims/Yin_C_G0283_v1.md#punctured-binary-near-invariance) | Two labeled copies in (9) compared with one-copy disjointness. |
| [Finding](#finding) | [C283 selection](../../claims/Yin_C_G0283_v1.md#decision-complete-retained-proof-adoption) | Divergence and matching scope. |
| [Finding](#finding) | [R535 on C283](Yin_R_G0535_v1.md#current-binary-increment-finding) | Self-review of the mixture inequality and two-copy matching. |
| [Finding](#finding) | [C287 domain](../../claims/Yin_C_G0287_v1.md#statement) | Full row rank and rational basis blocks in their original settings. |
| [Finding](#finding) | [C287 setup](../../claims/Yin_C_G0287_v1.md#argument) | Original bit normalization and row-space argument. |
| [Finding](#finding) | [C287 projection](../../claims/Yin_C_G0287_v1.md#posterior-covariance-leverage) | Measurable row projection and zero cross term, with affine conversion to signs. |
| [Finding](#finding) | [C287 blocks](../../claims/Yin_C_G0287_v1.md#independent-basis-block-collision) | Torus Hölder comparison, distinct from invertibility modulo two. |
| [Finding](#finding) | [C287 selection](../../claims/Yin_C_G0287_v1.md#decision-isolated-whole-review-adoption) | Projection and block comparisons only. |
| [Finding](#finding) | [R545](Yin_R_G0545_v1.md#f-g288) | Independent scope for the C287 comparisons. |
| [Finding](#finding) | [C291 domain](../../claims/Yin_C_G0291_v1.md#statement) | Full rank and residual of the sign predictor. |
| [Finding](#finding) | [C291 projection](../../claims/Yin_C_G0291_v1.md#argument) | Identity (1) at the argument opening. |
| [Finding](#finding) | [C291 integer counts](../../claims/Yin_C_G0291_v1.md#integer-fiber-posterior-separation) | Signed numerators and lower bound conditional on positive total residual in (2)–(3). |
| [Finding](#finding) | [C291 selection](../../claims/Yin_C_G0291_v1.md#decision-isolated-whole-review-adoption) | Comparison with the total residual only. |
| [Finding](#finding) | [R539](Yin_R_G0539_v1.md#current-finite-posterior-finding) | Self-review of the C291 projection and denominator. |
| [Finding](#finding) | [R547](Yin_R_G0547_v1.md#f-g292) | Independent finding on C291 (1)–(3) and finite scope. |
| [Finding](#finding) | [Den09 root formula](../literature/Den09/Yin_U001.md#mahler-measure) | Total logarithm and multiplicities including unit-circle roots. |
| [Finding](#finding) | [Den09 caveat](../literature/Den09/Yin_U001.md#height-normalization-finding) | Excluded normalized-height wording. |
| [Finding](#finding) | [Smy08](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Product, leading coefficient and conversion to absolute height. |
| [Finding](#finding) | [Li26](../literature/Li26/Yin_U001.md#li26-positive-order-comparison) | Finite Shannon convention in nats only. |
| [Finding](#finding) | [Smy71 inspection](../literature/Smy71/Yin_U001.md#smy71-u001) | Scope of the retained primary inspection. |
| [Finding](#finding) | [Smy71 theorem](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Printed p. 169, hypotheses, strict multiplicative threshold and reciprocity. |
| [Finding](#finding) | [Smy71 limits](../literature/Smy71/Yin_U001.md#smy71-assessment-and-use) | The coefficient lemma endpoint does not affect the threshold theorem. |
| [Finding](#finding) | [Vou96](../literature/Vou96/Yin_U001.md#height) | Corollary 2, strict constant and degree of the root. |
| [Finding](#finding) | [Vou96 edition](../literature/Vou96/readme.md#edition) | Author manuscript and page correspondence. |
| [Finding](#finding) | [Vou96 normalization](../../literature/pdf/Vou96--arxiv-v1.pdf#page=1) | Page 1 of arXiv:1211.3110v1, minimal polynomial and height. |
| [Finding](#finding) | [Vou96 bound](../../literature/pdf/Vou96--arxiv-v1.pdf#page=4) | Page 4, Corollary 2, first bound and exclusions. |
| [Finding](#finding) | [MT10 edition](../literature/MT10/readme.md#edition) | Madiman and Tetali, arXiv:0901.0044v2, pp. 4–5, chain rule identification. |
| [Finding](#finding) | [GW17 edition](../literature/GW17/readme.md#edition) | Preprint version and page numbers for the comparison. |
| [Finding](#finding) | [GW17 extraction](../../literature/pdf/GW17--arxiv-v1.pdf#page=7) | Page 7, (2.3)–(2.7), adjacent overlap, independent fair step and Lemma 2.2. |
| [Finding](#finding) | [GW17 sums](../../literature/pdf/GW17--arxiv-v1.pdf#page=8) | Page 8, (2.8) and Lemma 2.3 for independent summands in law. |
| [Finding](#finding) | [AVR12 editions](../literature/AVR12/readme.md#edition) | UCSB article and arXiv version, page correspondence and bylines. |
| [Finding](#finding) | [AVR12 journal](../../literature/pdf/AVR12--published.pdf#page=3) | Printed p. 3499, Theorem 2 and (11)–(14), exact regression comparison. |
| [Finding](#finding) | [AVR12 preprint](../../literature/pdf/AVR12--arxiv-v3.pdf#page=3) | Page 3 of arXiv:1104.1217v3, same logarithmic derivative calculation. |
| [Finding](#finding) | [Bibliography](../../literature/references.bib) | Identities of GW17, AVR12, Den09, Smy08, Smy71, Vou96, Li26, Gun11, MT10, MMT12, EH14, BBL09 and BV20. |
