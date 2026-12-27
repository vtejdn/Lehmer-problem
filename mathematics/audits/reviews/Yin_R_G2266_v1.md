---
author: Yin
---

# Independent review of sparse stationary corrections and the character bound

## Finding

At 2026-12-27T05:52 UTC I found no mathematical gap in the entire [C319 v3 argument](../../claims/Yin_C_G0319_v3.md#statement).
The character estimate holds for every admissible jointly stationary lift, including input-dependent corrections.
The construction for \(A=1\) achieves (4) and the stated test, with vanishing bias at fixed \(P,\ell\) when \(r>0\).
The positive excess required on shrinking inputs remains conditional.
This is an intermediate proof review and makes no Claim or Task decision.

Sheng Yin is the human record author.
I worked as a Codex reviewer in a fresh isolated context with no role in developing or repairing the proof.
I received the assignment, fixed locator and digest, review questions, original objective, allocation and startup facts.
I checked the full working file `mathematics/claims/Yin_C_G0319_v3.md`, lines 1–381, 22,177 bytes, SHA-256 `5FAFC2B0659779CCAEC60116D3856065816D1A3375B51EFF2573D72BC4677517`.
I formed my initial findings from this text and the relevant mathematical passages of its inputs before consulting their decisions, source inspection evidence or prior review findings.
The contextual v1 statement displayed its trailing selector link before the history cutoff.
I did not follow that link or use v1 as a premise.
I used no development dialogue, author defense, parallel construction or concurrent verdict.

### Entropy and the input residue

The monic quotient embeds in \(\mathbb Q[X]/(P)\) by the unique integral remainder, and \(P(0)=\pm1\) makes \(X\) a unit.
Irreducibility gives injectivity of multiplication by every nonzero class.
The roots are simple in characteristic zero and a torsion root would force \(P\) to divide some \(X^n-1\), contrary to \(\mu>0\).

For an integrable integer variable \(Z\) and \(s>0\), the weights \(e^{-|k|/s}\) give
\[
 H(Z)\le \mathbb E|Z|/s+\log(1+2/(e^{1/s}-1)).
\]
Indeed, conditioning on a finite box of mass \(q>0\) and multiplying the finite inequality by \(q\) bounds the partial entropy sum by the truncated moment term, \(q\) times the log normalizer and \(-q\log q\).
The last term vanishes as \(q\to1\).
This proves finiteness before using the entropy identities.
Factoring joint masses gives the chain rule by summing nonnegative terms, and concavity on the mixture of conditional laws gives the decrease under conditioning.
All finite blocks of inputs and corrections have finite entropy since the Poisson differences have finite first moment and (1) expresses \(C_0\) as a finite linear combination of integrable variables.
For a stationary process, division of \(N\) into blocks of length \(n\) and a remainder bounds the upper limit of the entropy per site by \(H(C_{[0,n-1]})/n\) for each \(n\).
This proves the infimum formula.

Filtering by a fixed \(B\) preserves the moment assumptions and stationarity, and \(BA\) still has nonzero class.
The filtered correction block is a function of \(N+\deg B\) consecutive digits, so its entropy rate is at most \(h(C)\).
Use the filtered notation of the candidate and let \(F\) collect the input digits outside \(I\) that enter the calculation on \(J\).
For \(i\in I\) and \(0\le h\le a\), the index \(i-h\) belongs to \(J\), giving the factor \(X^hX^{-i}\) for the term with coefficient \(A_h\).
Hence \(R_J,C_J,F\) determine \(A\sum_{i\in I}W_iX^{-i}\) modulo \(P\) and thus the inner residue \(V_I=\sum_{i\in I}W_iX^{-i}\bmod P\).
In particular
\[
 H(V_I)=H(V_I\mid F)\le H(R_J,C_J\mid F)\le H(R_J)+H(C_J).
\]
Only the first equality needs independence, and it concerns disjoint sets of input digits.
All residues here have finite entropy by their finite discrete descriptions.

Multiplication by \(X^{N-1}\) and reversal give the positive power columns.
The one-site characteristic function is \(\exp((\mu/2)(\cos(2\pi s)-1))\).
Squaring its modulus and integrating the product over Haar probability selects equality of the two integer columns with probability \(e^{-N\mu}Z_N(\mu)\).
For masses \(p_v\), the mean of \(p_{V_I}\) is \(\sum_v p_v^2\), so convexity of \(-\log\) proves (5).

### Separation, weighting and the two limits

Modulo one, the forward recurrence gives \(Y_{-a+i}=v_i^{\mathsf T}z\).
An intersection \(z+u=z'+u'\) on the torus gives the real homogeneous solution \(h_{-a+i}=v_i^{\mathsf T}(u'-u)\).
It agrees with the difference of the lifts modulo one and has modulus at most \(2\rho=1/8\) for \(0\le i<m+d\).
Equal floors of twice the lift place the two real values within a common half-open interval of length \(1/2\), also for negative values.
Thus \(b=Y-Y'-h\) is integral throughout the comparison interval and has modulus below \(5/8\) on both ends, where it must vanish.
After extension by zero its support lies in \([-a+d,N-1]\), possibly empty when the end intervals meet or overlap.
Applying \(P(S)\) gives support in \(J\), where all the needed values lie in the original comparison interval.
The coefficient of \(X^{-j}\) in \(P(X)\sum_i b_i X^{-i}\) is \(\sum_h p_h b_{j+h}\) with \(p_d=1\).
This proves equality of the two residues, establishing disjointness for distinct residues at each fixed \(K\).

With \(n=m+d\) and \(V_n=(v_0,\ldots,v_{n-1})\), the evaluation matrix \(M=(\alpha^i)_{\alpha,0\le i<d}\) satisfies
\[
 |\det M|^2\det G=\det((MV_n)(MV_n)^*)\le n^d e^{2n\mu}.
\]
Each evaluation row has norm at most \(\sqrt n\max(1,|\alpha|)^n\), and the absolute discriminant is at least one.
The first \(d\) columns give \(G\ge I_d\), so the small ellipsoid projects injectively.
Pulling back a cube of side \(2\rho/\sqrt d\) by \(G^{1/2}\) gives the volume in the candidate.
The average cosine loss at opposite offsets is at most \(2\pi^2\sum_{i<m}(v_i^{\mathsf T}u)^2\le2\pi^2\rho^2\) for every center and phase.
Convexity gives the translated integral lower bound.
In the full integral the character series has total absolute coefficient sum at most \(e^{tm}\).
The shift multiplies each surviving term by a unit scalar, so the integral is at most \(Z_m(t)\).

For any \(\eta>0\) and each pair \((v,k)\) of positive joint mass, one can choose a realization with \(R_J=v\), \(K=k\) and \(D_m(z)\ge\mathbb E[D_m(z)\mid R_J=v,K=k]-\eta\).
The realizations can be chosen on the full-measure set where the recurrence holds.
At fixed \(k,m\) there are only finitely many such residues since the representative translates are disjoint and have the same positive volume.
The exponential weights of the means thus sum to at most \(Z_m(t)e^{2\pi^2t\rho^2}/\operatorname{vol}(V)\) by taking the tolerance to zero.
This argument uses entropy only for the discrete records.
Stationarity and \(|\lfloor2Y_i\rfloor|\le2|Y_i|+1\) give \(H(K)\le2dH(\lfloor2Y_0\rfloor)\).
Averaging the weight bound and adding this cost proves (6).

In (5) use \(H(R_J)\le H(R_J,K)\).
The uncancelled linear cost in (6) is \((m-N)\mu=a\mu\), and \(\mathbb E D_m=m\Re(e(-\theta)\mathbb E e(Y_0))\).
Divide by \(N\) at fixed filtered data and \(t\), bounding the two log integrals by \(Np_P(\mu)\) and \(mp_P(t)\).
The correction contributes \(h(C)\) in the limit since \(m/N\to1\).
Maximizing over the phase and then taking the supremum over \(B\) gives (2) with the original correction rate.
At \(t=\mu\) the extra term after division is precisely \(2p_P(\mu)/\mu\).
The cited pressure theorem makes this \(o(1)\) along every shrinking sequence after the fixed-input limit.
The argument requires no uniform control of the filtered moments or degrees.

### Companion dynamics and the boundary law

The shift rows in (7) identify the entries of \(s_j\) with \(Y_j,\ldots,Y_{j+d-1}\), and the last row gives \(P(S)Y=U\).
The unit constant term makes \(T\) unimodular.
The distinct eigenvectors give real invariant summands by conjugate pairing, bounded powers of \(R\) in both directions and exponential decay of \(G_h\) at both ends.
In particular
\[
 G_h-TG_{h-1}=\mathbf1_{\{h=0\}}(b_-+b_+).
\]
The minus sign in \(G_{-1}\) is essential here.
The expected sum of norms in the convolution is at most \(\sup_i\mathbb E|U_i|\sum_h\|G_h\|\), which gives absolute convergence almost surely at every integer time and convergence in first mean.
Subtraction now gives the required hyperbolic recursion, including its dependence on future inputs.

The first nonzero entry of \(T^i b\) is one in position \(d-i\) for \(0\le i<d\), counting positions from one.
These columns span, so every eigencomponent of \(b\) is nonzero.
Restricting to the \(r\) neutral rows gives the invertible reversed Vandermonde matrix with nonzero row factors for \(D\).
For \(r>0\), the boundary vector in \(D\)-coordinates is \(a_k+Q^{-1}b_k'\).
Propagation through \(L\) steps gives \(Qa_k+b_k'+f_k+c_k\) since the correction in position \(L-r+j\) has \(r-1-j\) further steps and contributes column \(j\) of \(D\) in zero-based indexing.
Reduction in (8) makes \(c_k\) integral with exactly the sign required for the next boundary.

Condition on the entire input of one copy.
Starting from the product uniform law and an independent fresh \(b_{k+1}'\), fix \(a_k,b_{k+1}'\).
The map from \(b_k'\) to \(a_{k+1}\) is translation followed by reduction on the unit cube.
Integrating over \(a_k,b_{k+1}'\) shows that \(a_k,a_{k+1},b_{k+1}'\) have product uniform law given the whole input.
Given the latter pair, \(a_k\) is fresh uniform and the unique missing representative is
\[
 b_k'=[a_{k+1}+Q^{-1}b_{k+1}'-Qa_k-f_k].
\]
The half-open cube resolves ties.
For fixed \(a_k,b_{k+1}'\) the two translations are inverse maps on the cube, regardless of integrality of \(Q\).
These two kernels describe the same adjacent joint law for every fixed input.

On an interval containing zero, the initial pair and the independent choices on the two sides give a product of the reverse and forward kernels conditional on the input.
Replacing the initial law and one reverse step by the preceding uniform law and one forward step moves the starting point to the left without changing the other factors.
Iteration and marginalization give the asserted law on every finite interval.
Each boundary pair therefore has constant conditional law given the whole input, which proves independence from that input.
The joint law across different boundaries may depend on the input.
The interval laws commute with simultaneous block shifts of the input and boundaries, and filling the blocks and taking the convergent convolution preserve this invariance.

For each sign the cube terms in (8) are bounded at fixed \(P,L\), and \(f_k\) is a finite linear combination of integrable inputs with the same coefficients on every block.
This gives the required uniform first moment in time for each driving sequence separately.
The central recursion takes at most \(L\) steps from a bounded boundary state, so the resulting lifts are integrable.
Independent copies followed by subtraction give the prescribed input differences.
A common independent uniform shift of the two copies makes the joint process stationary since the wraparound shift is one full block.
Every conditional input law given the shift is the same product law.
When \(r=0\) the hyperbolic convolution alone gives a stationary integrable solution with \(C=0\).

### Correction cost and the character test

For \(r>0\), subtracting the two copies of (8) bounds each correction entry in absolute value by \(2+\|Q\|_\infty+\|Q^{-1}\|_\infty\) plus the absolute value of the corresponding difference of the \(f_k\)'s.
The latter difference is centered with variance \((\mu/2)\sum_{h<L,\ h\ge0}|(D^{-1}R^hb_0)_j|^2\) in coordinate \(j\).
The first absolute moment of that centered difference is at most the square root of its variance, giving \(K_L\) for the correction.
The geometric weights with \(s=K_L\) cost at most \(1+\log(1+2K_L)\) per entry.
Conditional on the shift there are at most \(r(N/L+2)\) possible correction positions, and revealing that shift costs at most \(\log L\) once.
Subadditivity followed by \(N\to\infty\) proves (9).
Bounded neutral powers give \(K_L=O_P(1+\sqrt L)\), hence (4) at fixed \(P\).

A nonzero integer row is the coefficient row of a nonzero polynomial of degree below \(d\).
Conditional on the shift \(j\), the two observed phases come from independent copies with the same law, so their difference has character expectation \(|\mathbb E e(\ell s_j^+)|^2\).
Averaging these nonnegative numbers gives (10).
At \(j=L-r<L\) the first correction of this block still enters only the next central state.
For every indicated \(j\), the central state therefore uses the boundary pair and the input at \(0\le i<j\).
Past central corrections are already included in the boundary.
Future corrections can affect the hyperbolic component even at these times.

Omit just the hyperbolic correction in the difference of the two copies.
The two pairs at zero are jointly independent of both whole input sequences by the conditional law and independence of the copies.
Integrating the two linear forms with rows \(\ell R^jD\) and \(\ell R^{j-L}D\) gives the product of sinc factors, whose squared modulus is \(J_j\).
The coefficient of \(W_i\) is \(\ell G_{j-1-i}\) plus the central term precisely for \(0\le i<j\).
The digit formula gives \(\exp(-\mu T_j/2)\).
Absolute summability for fixed \(j\) gives almost sure convergence of the random series, and the characters are bounded by one.
The deterministic cosine sum converges by exponential decay of the tails.

For an integer correction \(c\), subtracting a nearest integer from its coefficient \(u\) preserves the phase and gives \(|e(uc)-1|\le2\pi |c|\|u\|_{\mathbb T}\).
The triangle inequality for finite products and the integrable series bound give exactly \(E_j\) upon restoring all correction positions in both time directions.
This uses the first moment of the difference and requires no independence from the omitted part.
Truncation below at zero in (12), omission of the other nonnegative summands in (10), and (2) at \(t=\mu\) with (9) give (13).
For each fixed correction offset \(a\), the index \(j-1-(kL+L-r+a)\) runs through \(\mathbb Z\) exactly once as \(0\le j<L\) and \(k\in\mathbb Z\).
Hence the mean error on the indicated positions is at most \(2\pi r K_L\sum_h\|\ell G_h\|_{\mathbb T}/L\), which tends to zero at fixed \(P,\ell\).
For \(r=0\) every position contributes, \(J_j=1\), the correction cost and error vanish, and reindexing \(i\) gives the same positive exponential in every summand for every \(L\).

### Fixed-input decay and the conditional consequence

For \(r>0\) the terms with \(0\le i<j\) give the displayed partial sum in the candidate since \(G_h=T^h b_-\) at \(h\ge0\).
Every neutral coefficient of \(z_h=\ell R^h b_0\) is nonzero by cyclicity and \(B(\alpha)\ne0\).
If all \(z_h\) for \(h\ge0\) were integers, boundedness would give finitely many consecutive \(r\)-tuples.
A repeated tuple and the monic recurrence of the neutral bases would give a positive eventual period \(q\).
The difference at lag \(q\) has coefficients multiplied by \(\alpha^q-1\), all nonzero, contradicting invertibility of the Vandermonde matrix on \(r\) consecutive zeros.

Fix \(h_0\ge0\) such that \(\delta=\|z_{h_0}\|_{\mathbb T}>0\).
From a convergent subsequence of simultaneous neutral powers, differences of increasingly separated indices give unbounded positive returns to the identity.
Adding these return times to \(h_0\) gives infinitely many \(z_h\) within \(\delta/4\) of \(z_{h_0}\).
Eventually the stable term has modulus below \(\delta/4\), so each such late return costs at least \(1-\cos(\pi\delta)>0\).
The partial sum diverges independently of \(L\) as \(j\to\infty\).
At fixed \(\mu>0\) the resulting upper bounds for the exponentials tend to zero in Cesàro mean.
Use \(J_j\le1\), the mean error bound and at most \(r\) omitted terms of size at most one to conclude that (10) tends to zero.
This argument gives no rate uniform in the polynomial or row.

At a fixed degree bound the coefficient bounds at multiplicative measure at most two give finitely many possibilities, including the constant two.
Failure of a gap would force strict decreases of the minimum positive logarithmic measure to zero.
Below \(\log 2\) a minimizer at a strict decrease has unit leading coefficient and, after excluding a removable zero root, unit constant term.
Additivity and nonnegativity on integer factors force irreducibility, so a change of sign gives exactly the input class needed here.
A positive lower bound on the difference between the left side of (13) and its correction term along a subsequence of each such shrinking sequence would contradict \(2p_P(\mu)/\mu\to0\).
The construction proves no such lower bound.

### Input evidence and limits

I found the local source evidence sufficient for the uses above.
Smy08, arXiv:math/0701397v2, §1, gives the natural logarithm of the full root product including the leading coefficient.
For these monic inputs no degree divisor enters.
Li26 supplies the Shannon convention through the finite entropy arguments.
The chain rule, conditioning and logarithmic weight inequality agree with the MT10 and BV04 passages identified in R2020.
The countable extension follows from the truncation check above.
I used the local inspection records without reopening the original publications or reviewing their proofs.

For C933 v35, v76, v136, v148, v152 and v157 I checked the selected proved decisions, the relevant portions of their independent findings and the corresponding bindings.
The mathematical prefixes of respectively 27,255, 38,950, 27,200, 11,582, 15,828 and 12,645 bytes match the SHA-256 digests in those findings.
At 2026-12-27T06:22 UTC I corrected only the C933 v157 prefix length from 12,646 to 12,645 bytes because the extra line feed before the assessment history lies outside the prefix matching R2260.
I used v148 for the individual calculations in (5) and (6) and checked the extension to random real lifts directly.
I accept v136 (1) at its reviewed scope.
Its pressure is the supremum used here since concatenation of zero residues makes the normalized return probabilities \(e^{-nt}Z_n(t)\) supermultiplicative.
The limits there remove the fixed-input cost before the shrinking-input conclusion and impose no exterior-root count restriction.
I relied on R2152 and R2153 for the underlying pressure estimates without a fresh recursive audit of their auxiliary results.
This review covers the stated mathematical interfaces and gives no formal verification.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C319 v3 context](../../claims/Yin_C_G0319_v3.md#origin) | I distinguished the stated motivation from the mathematical premises. |
| [Finding](#finding) | [C319 v3 assertions](../../claims/Yin_C_G0319_v3.md#statement) | I checked the process hypotheses, normalizations, ranges of the filters, bounds (2)–(4) and order of limits. |
| [Finding](#finding) | [Input information](../../claims/Yin_C_G0319_v3.md#input) | I checked filtering, the outside conditioning, injectivity, reversal and the collision estimate (5). |
| [Finding](#finding) | [End separation](../../claims/Yin_C_G0319_v3.md#separation) | I checked the real recurrence, zero extension, volume, arbitrary phase, conditional weights, (6) and the passage to (2). |
| [Finding](#finding) | [Companion coordinates](../../claims/Yin_C_G0319_v3.md#state) | I checked (7), the two tails, convergence, cyclicity and the neutral isomorphism. |
| [Finding](#finding) | [Boundary transitions](../../claims/Yin_C_G0319_v3.md#boundary) | I checked (8) in both directions, the conditional laws on intervals, independence from the full input, subtraction and the common shift. |
| [Finding](#finding) | [Correction entropy](../../claims/Yin_C_G0319_v3.md#rate) | I checked the coordinate variance, first moment, conditional block count, (9) and the dependence on the polynomial. |
| [Finding](#finding) | [Interior test](../../claims/Yin_C_G0319_v3.md#test) | I checked (10)–(13), the endpoint before the first update, all correction phases, the mean loss and the hyperbolic case. |
| [Finding](#finding) | [Fixed-input limit](../../claims/Yin_C_G0319_v3.md#limit) | I checked recurrence away from the integers, the divergent cost, averaging and the conditional strict-record implication. |
| [Finding](#finding) | [C319 v1 context](../../claims/Yin_C_G0319_v1.md#statement) | I read the fair-sign obstruction only as background for the neutral directions. |
| [Finding](#finding) | [Smy08 U001](../literature/Smy08/Yin_U001.md#smy08-u001) | I checked the recorded edition and inspection scope for the root product. |
| [Finding](#finding) | [Smy08 normalization](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I checked the total logarithm, leading coefficient and multiplicativity used for records. |
| [Finding](#finding) | [C933 v152 weights](../../claims/Yin_C_G0933_v152.md#image) | I checked (3) on the positive support and the sign of the expectation of the log weight. |
| [Finding](#finding) | [C933 v76 entropy](../../claims/Yin_C_G0933_v76.md#masked) | I checked (15), the chain rule, subadditivity and conditioning for finite laws. |
| [Finding](#finding) | [C933 v157 truncation](../../claims/Yin_C_G0933_v157.md#rounding) | I checked finite boxes, the vanishing mass correction and the passage to joint entropy. |
| [Finding](#finding) | [C933 v148 collisions](../../claims/Yin_C_G0933_v148.md#averaging) | I checked the single-site law and (9) on the full integer residue column. |
| [Finding](#finding) | [C933 v148 separation](../../claims/Yin_C_G0933_v148.md#separation) | I checked the use of half-open end bins and the Laurent sign in the support argument. |
| [Finding](#finding) | [C933 v148 volume](../../claims/Yin_C_G0933_v148.md#volume) | I checked the determinant and symmetric offsets with radius one sixteenth and the extra end rows. |
| [Finding](#finding) | [C933 v136 pressure](../../claims/Yin_C_G0933_v136.md#statement) | I checked the coefficient order, Haar probability, supremum and first conclusion of (1) at the total measure. |
| [Finding](#finding) | [C933 v136 limits](../../claims/Yin_C_G0933_v136.md#limits) | I checked the fixed-input order of the length limits and the unrestricted shrinking sequence. |
| [Finding](#finding) | [C933 v35 records](../../claims/Yin_C_G0933_v35.md#records) | I checked (9) and the reduction to monic irreducible units using all integer competitors. |
| [Finding](#finding) | [C933 v90 elementary bounds](../../claims/Yin_C_G0933_v90.md#elementary) | I checked the exponential normalization and concatenation for the length supremum. |
| [Finding](#finding) | [C933 v111 collisions](../../claims/Yin_C_G0933_v111.md#collision) | I checked the orthogonality identity and nonnegative Fourier coefficients underlying the integral comparison. |
| [Finding](#finding) | [C933 v113 determinant](../../claims/Yin_C_G0933_v113.md#volume) | I checked the evaluation rows through the extra end coordinates and the volume constant. |
| [Finding](#finding) | [Li26 convention](../literature/Li26/Yin_U001.md#li26-positive-order-comparison) | I checked the finite Shannon formula in nats used through v152. |
| [Finding](#finding) | [DGB16 subadditivity](../literature/DGB16/Yin_U001.md#entropy-trajectory) | I compared the subadditive limit argument cited by v90 with the direct division into blocks. |
| [Finding](#finding) | [C933 v35 decision](../../claims/Yin_C_G0933_v35.md#decision-dyadic-code-transfer) | The selected argument covers all competitors at a strict decrease. |
| [Finding](#finding) | [C933 v76 decision](../../claims/Yin_C_G0933_v76.md#decision-two-coordinates-and-entropy-growth) | The selected masked-sum argument includes the finite entropy rules. |
| [Finding](#finding) | [C933 v136 decision](../../claims/Yin_C_G0933_v136.md#decision-one-frequency-transition) | The decision adopts the unrestricted assertion (1) with its two independent findings. |
| [Finding](#finding) | [C933 v148 decision](../../claims/Yin_C_G0933_v148.md#decision-local-pressure) | The decision covers the separation, determinant and probability calculations. |
| [Finding](#finding) | [C933 v152 decision](../../claims/Yin_C_G0933_v152.md#decision-rank-and-order) | The decision includes the finite weight comparison. |
| [Finding](#finding) | [C933 v157 decision](../../claims/Yin_C_G0933_v157.md#decision-conditional-filter) | The decision covers the countable rounding argument. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | I checked the evidence for attainment and strict decrease through irreducibility. |
| [Finding](#finding) | [R2020](Yin_R_G2020_v1.md#finding) | I checked the scope of the finite entropy review and the source locators for MT10 and BV04. |
| [Finding](#finding) | [R2152](Yin_R_G2152_v1.md#finding) | I checked the coverage of the v136 normalization and the unrestricted pressure limit. |
| [Finding](#finding) | [R2153](Yin_R_G2153_v1.md#finding) | I checked the second independent coverage of the length infimum and removal of the fixed-input cost. |
| [Finding](#finding) | [R2246](Yin_R_G2246_v1.md#finding) | I checked the reviewed end-bin argument, Gram bound and collision exponent in v148. |
| [Finding](#finding) | [R2247](Yin_R_G2247_v1.md#finding) | I checked the independent evidence for the Laurent support, cosine loss and full-column collision in v148. |
| [Finding](#finding) | [R2252](Yin_R_G2252_v1.md#finding) | I checked the review of the positive-support weight inequality in v152. |
| [Finding](#finding) | [R2260](Yin_R_G2260_v1.md#finding) | I checked the review of the finite-box normalization and entropy sums in v157. |
