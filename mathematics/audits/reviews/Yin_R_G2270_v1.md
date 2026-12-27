---
author: Yin
---

# Independent review of information in stationary corrections and the Salem character bound

## Finding

At 2026-12-27T06:26 UTC I found no mathematical gap in the [statement and proof of C319 v6](../../claims/Yin_C_G0319_v6.md#statement).
The two character estimates hold with the mutual information rate of the original input and the full correction.
The direct Salem estimate permits every stationary correction satisfying (1) with \(A=1\).
The translated construction gives the stated savings for separate disclosures, and the two disclosures together reveal input information.
I found one local citation locator to correct in the comparison section.

Sheng Yin is the human record author.
I worked as a Codex reviewer in a fresh isolated context and took no part in developing or repairing the proof.
I received the fixed input, digest, review questions, original objective, allocation and startup facts.
I checked the entire working file `mathematics/claims/Yin_C_G0319_v6.md`, lines 1–484, 29,810 bytes, SHA-256 `B7C978D80B1D42DE977C8AF6E3C376FF327E7D6565187F344B6D6DB91D492ACC`.
I excluded assessment histories and selectors from the initial mathematical reading.
I formed my findings from the candidate and the relevant mathematical bodies of its inputs before checking the selected decisions, source evidence and earlier reviews of those inputs.
I used no development dialogue, author defense or prior verdict on this candidate.
This intermediate review makes no Claim or Task decision.

### Entropy and independent information

I write \(I(X:Z\mid F)\) for conditional mutual information in nats and \(\mathcal I\) for the rate in the statement.
The Poisson difference has first absolute moment at most \(\mu/2\), mean zero and variance \(\mu/2\).
Finite filters preserve integrability, so (1) gives an integrable integer correction.
For a finite subset of mass \(s>0\), the entropy of the normalized restriction is \(s^{-1}\sum -p_v\log p_v+\log s\), with the sum over that subset.
The finite weight inequality bounds it by the conditional first absolute moment divided by \(K\) plus the logarithm of the weight sum.
As \(s\) increases to one along an exhaustion, the nonnegative sums converge and \(\log s\) vanishes.
The geometric sum is \(1+2/(e^{1/K}-1)\le1+2K\), giving (4).
Factoring joint masses and applying concavity to each atom of a mixture extend the chain rule and decrease under conditioning to these finite-entropy countable blocks.
The three stationary entropy sequences for \(W,C,(W,C)\) are subadditive.
Division into fixed lengths and a remainder gives each normalized limit, so their signed sum gives \(\mathcal I\).

For every finite observation \(F\) of the independent data, \(I(W_I:(C_I,F))=I(W_I:C_I\mid F)\) because \(I(W_I:F)=0\).
The left side increases under refinement and dominates \(I(W_I:C_I)\).
On the right the two conditional entropies of \(C_I\), with and without \(W_I\), decrease to their respective infima along the same refinements.
Combining two approximating observations proves the asserted difference of limits in (5)–(6).
For a countable disclosure \(D\) with finite entropy the folded tail has \(H(D\mid F_n)=H(D)-H(F_n)\to0\), so conditioning on \(D\) gives the claimed upper bound.
Common refinements also give the conditional chain rule and block subadditivity.
Invertible reindexing transports the entire class of finite observations to itself, giving translation invariance and all three conditional rates in (7).
Without independence the chain expansion retains \(I(W_I:F)\).

### Residue information and the two ends

Monic division identifies the quotient with an integral coefficient lattice inside the field \(\mathbb Q[X]/(P)\).
The indeterminate is a unit and multiplication by \(BA\) is injective since \(P\) divides neither factor.
The quotient term in polynomial division of \(B\) acts on the integer sequence \(P(S)Y\), giving precisely the reduction to nonzero integral rows claimed after (3).

For \(a=\deg(BA)\) the two filters use only digits in \(E=[-a,N-1+a]\) on \(J=[-a,N-1]\).
The coefficient at a digit \(W_j\) in \(I_N\) uses every index \(j-i\) for \(0\le i\le a\), giving \(X^{-j}BA\) in the residue.
Given \(F=W_{E\setminus I_N}\) and \(\widetilde C_J\), the residue is thus a known translate of an injective image of \(X_N\).
Independence of \(X_N\) and \(F\) gives the entropy difference in (8).
Applying the chain rule to the two deterministic images bounds the subtracted term by \(I(W_{I_N}:C_E\mid F)\).
Adding the nonnegative \(I(F:C_E)\) gives exactly \(I(W_E:C_E)\), even for a correction that depends on the exterior digits.
This includes the case \(a=0\) with empty exterior data.

Multiplication by \(X^{N-1}\) and reversal preserve the collision probability.
The single-digit characteristic function is \(\exp((\mu/2)(\cos(2\pi x)-1))\).
Squaring its modulus and integrating the independent product against Haar probability selects equality of the two integer coefficient columns, with probability \(e^{-N\mu}Z_N(\mu)\).
Jensen applied to the realized mass gives \(H(X_N)\ge N\mu-\log Z_N(\mu)\).

I checked C319 v3 (6) for the filtered lift at \(n=N+a\).
The \(n+d\) columns propagate the initial window modulo one because the forcing is integral.
An intersection of the two translated ellipsoids of radius \(1/16\) gives a real homogeneous difference of size at most \(1/8\) congruent to the lift difference at every position.
Subtracting it leaves an integer sequence that vanishes on both recorded ends, since equal floors of twice a value give differences smaller than \(1/2\).
Its zero extension has support in \([-a+d,N-1]\), possibly empty, and applying \(P(S)\) gives the forcing difference on \(J\) and zero elsewhere.
The Laurent sum is therefore a multiple of \(P\), proving disjointness for different residues at fixed record.

The Gram matrix dominates the identity.
Evaluation at the simple roots multiplies its determinant by the absolute discriminant, at least one.
The evaluation row norms are at most \(\sqrt{n+d}\max(1,|\alpha|)^{n+d}\), giving \(\sqrt{\det G}\le(n+d)^{d/2}e^{(n+d)\mu}\).
A cube of side \(1/(8\sqrt d)\) in the radius \(1/16\) ball gives the cited volume after taking the inverse image under \(G^{1/2}\).
Averaging opposite offsets costs at most \(2\pi^2/16^2\) in the cosine sum.
In the absolutely convergent character expansion each surviving coefficient at zero phase is nonnegative, so inserting any common phase gives an integral at most \(Z_n(t)\).
For each positive-mass residue at a fixed record one can choose a representative whose cosine sum is at least the corresponding conditional mean minus \(\epsilon\).
Summing the integral bounds over disjoint translates and letting \(\epsilon\downarrow0\) bounds the sum of the exponentials of \(t\) times those means.
The weight inequality and the bounded entropy of the \(2d\) recorded floors give (6) of v3 with the stated logarithmic error.

Dropping the record can only decrease the entropy.
After inserting (8), the uncancelled linear term is \(a\mu\) and the pressure terms are bounded by \(Np_P(\mu)+np_P(t)\).
Stationarity and \(|E|=N+2a\) give the original information rate after division by \(N\).
The length limit at fixed \(B\) precedes phase optimization and the supremum over \(B\).
In C933 v136 the pressure has the same supremum because the zero-residue probabilities \(e^{-nt}Z_n(t)\) are supermultiplicative by concatenation.
Its first conclusion in (1) applies to these monic inputs with total natural logarithmic measure, giving \(2p_P(\mu)/\mu=o(1)\) at \(t=\mu\).

### The forward and reverse boundary laws

The first \(d-1\) entries in (9) identify the consecutive windows and the last gives precisely the forcing.
The determinant of \(T\) has modulus one, so all integer powers are integral.
The columns \(T^i b\) for \(0\le i<d\) have successive leading entries one in reverse order.
Thus \(b\) has nonzero component on every simple eigendirection.
On the neutral subspace this gives an invertible Vandermonde matrix for \(D\) with nonzero row factors, and diagonalization bounds all powers of \(R\) at fixed \(P\).

In \(D\) coordinates the initial neutral state is \(\widetilde a_k+Q^{-1}\widetilde b_k\).
After \(L\) steps it is \(Q\widetilde a_k+\widetilde b_k+f_k+c_k\) because the last \(r\) impulses have exactly the ordered columns of \(D\).
Equating this to the next prescribed state gives (10).
Reduction removes \(g_{k+1}\) and \(h_k\) and retains the two translations multiplied by \(Q\) and \(Q^{-1}\).
This verifies integrality and the signs for every measurable choice of representatives.

Fix the whole input and marks.
Given \(a_k,b'_{k+1}\), translation of the independent \(b'_k\) on the torus gives a uniform \(a_{k+1}\).
The resulting triple \(a_k,a_{k+1},b'_{k+1}\) has product law.
Solving the congruence for the unique cube representative gives
\[
 b'_k=[a_{k+1}+Q^{-1}\widetilde b_{k+1}-Q\widetilde a_k-f_k].
\]
Drawing \(a_k\) independently of the terminal pair therefore reproduces the forward adjacent law.
With independent innovations on either side this identity moves the starting pair to the left end of any finite interval.
In that forward law, if \(b'_k\) is independent of \(a_p,\ldots,a_k\), integrating it out conditional on this list and \(b'_{k+1}\) makes \(a_{k+1}\) uniform independently of them.
Induction proves the product law for the first sequence and the fresh draws give it for the second.
Each law separately is constant in the entire input and marks.

For fixed functions or the stationary marked rule, the moment assumption and these uniform marginals bound the first moments of the translated states, corrections and intermediate states uniformly in the block index at fixed \(P,L\).
I read the statement about arbitrary fixed schedules as limited to the conditional recursion, since individual finite moments alone need not be uniform.
On \(E_-\) the past sum and on \(E_+\) the negative future sum converge absolutely almost surely and in first mean by summable geometric estimates.
Subtracting \(T\) times each sum at \(j\) from its value at \(j+1\) leaves \(b_-U_j\) and \(b_+U_j\), respectively.
The stationary rules give block invariance, and the common independent phase gives one-step stationarity after subtraction.
Conditionally on each phase the input difference has the prescribed product law.
The two independent copies at that phase give conjugate character means whose product yields the squared modulus in C319 v3 (10).

### What each disclosure costs

Given the two inputs and marks, the first sequences of the independent copies have constant product law, as do the second sequences separately.
The phase is independent and the shifted input law is the same at each phase.
This proves the independence needed in (7) for each disclosure.
Incrementing the phase and reindexing all block data when it wraps is invertible.

Expanding the two copies of (10) gives the four translation terms of (11) in the order \(G_{k+1},-QG_k,Q^{-1}H'_{k+1},-H'_k\).
The four cube terms in each coordinate of \(V_k\) cost at most \(2+\|Q\|_\infty+\|Q^{-1}\|_\infty\).
Independence and centering of the difference digits give variance \((\mu/2)\sum_{j=0}^{L-1}|(D^{-1}R^jb_0)_i|^2\) for coordinate \(i\) of \(\Delta f_k\).
Cauchy–Schwarz gives precisely the additional term in \(K_L\).
Bounded neutral powers give \(K_L=O_P(1+\sqrt L)\).

With \(h=0\) the phase and rounded first translation offsets form a countable disclosure of finite entropy by the assumed moments and (4).
Subtraction is a bijection for fixed offsets.
After dropping the offsets from the conditioning, each integer residual has conditional first absolute moment at most \(K_L+1/2\) given the phase, by the rounding error and independence of the phase from unshifted data.
This gives \(1+\log(2+2K_L)\) per correction position by (4).
At most \(r(N/L+2)\) positions contribute, giving (12) in the limit.
For \(g=0\) one rounds \(Q^{-1}H'_{k+1}-H'_k\) using the second disclosure with the same residual bound.
With both translations, condition first on the phase and first list, then charge the conditional entropy of the second list by the chain rule.
The consecutive blocks use at most \(N/L+3\) distinct second indices, each with entropy \(H(H'_0)\) given the phase.
Rounding the combined translation and dropping both lists gives the same residual cost and the additional rate \(H(H'_0)/L\).
Interchanging the lists gives \(H(G_0)/L\).
These estimates require no independence between the two lists.

Together the disclosures determine the displayed residue of \(\Delta f_k\) since the correction difference is integral.
It is a countable image of a finite input word and has finite entropy.
The zero word and the word with a single one at position \(L-1-r\) both have positive probability.
If \(D^{-1}R^rb_0\) were integral, the column identity would annihilate \(b_0\) by a monic integer polynomial of degree \(r\).
Each neutral root would then be a zero, impossible by irreducibility and \(0<r<d\).
Thus the two residues differ and \(H_*>0\).
Conditional on the phase, the complete blocks give independent residues determined by \(W_{I_N}\).
Their joint conditional entropy is the number of such blocks times \(H_*\).
Retaining the phase and folding the countable list outside finite sets recovers this quantity in the limit, giving the lower bound \((N/L-2)H_*\) for the joint disclosure.
It provides no comparable lower bound for arbitrary coarser observations.

### The direct Salem estimate

For the contracting root \(e^{-\mu}\), the nonzero projection of \(b\) and irreducibility give \(c=\ell b_-\ne0\) for every nonzero integral row of length \(d\).
Indeed the polynomial with those coefficients has degree below \(d\) and cannot vanish at the contracting root.
In (13) forward propagation from \(s_0\) uses \(i<j\) and backward propagation from \(s_N\) uses \(j\le i<N\) with a minus sign.
For each future index, replacing \(-\ell T^{j-1-i}(b-b_-)\) by \(u_{j-1-i}\) changes the coefficient by an integer even at negative powers.
Multiplication by \(W_i+C_i\) preserves the congruence.
This accounts for all correction digits.

The two projected endpoint operators are bounded in their respective time directions, including the neutral summand.
Each rounded state has error at most \(\sqrt d\,\delta\) in Euclidean norm.
Thus a fixed mesh depending on \(P,\ell,\epsilon\) suffices for all \(j,N\).
Stationarity and (4) bound the joint entropy of the \(2d\) floors independently of \(N\).
This bound requires no independence of the endpoints from the input.

Taking \(q=\lfloor\log(|c|/\eta)/\mu\rfloor\) gives the stated half-open range for \(|u_q|\).
At fixed row and parameters the retained interval count loses at most \(O(|q|+m+1)\) observations.
At \(i=a_j-v\) with \(v\ge1\) the coefficient is \(u_q e^{-\mu v}\).
The omitted centered sum has variance at most \((\mu/2)|u_q|^2/(e^{2\mu}-1)\), giving (14).
Only the input prefix is omitted, with its error estimated under the original unconditioned law.
The endpoint and prefix errors together cost at most \(2\pi(\epsilon+\sigma_\eta)\).
The remaining phase outside \(J_j\) is a function of \(Z=(C_{I_N},K)\) and the strict future \(F_j\), including when that future is empty.

For the comparison in (15) the product of the two marginals is positive everywhere on the joint support.
The expectation under \(p\) of the absolute log ratio is bounded by the sum of the joint entropy and both marginal entropies, all finite.
Expansion gives \(I(W_{J_j}:(Z,F_j))=\mathcal J_j\) by independence of disjoint input blocks.
On the support of \(p\), summing \(-2p\log\sqrt{p'/p}\ge2p-2\sqrt{pp'}\) gives \(\mathcal J_j\ge2(1-\rho)\).
On the whole countable space, including any extra support of \(p'\), the square root vectors have norm one.
Cauchy–Schwarz therefore bounds the full sum of absolute differences by
\[
 \sqrt{(2-2\rho)(2+2\rho)}\le2\sqrt{\mathcal J_j}.
\]
For a complex function of modulus at most one, the triangle inequality bounds the change in expectation by this full sum.
Under the product law the interval sum is independent of the remaining phase.
The coefficients at \(a_j+v\) are \(u_q e^{\mu v}\) for \(0\le v<m\).
Evenness of \(1-\cos(2\pi x)\) and the Poisson formula give the exponential in (15) with coefficient \(-\mu/2\).

In the reverse chain expansion of \(\mathcal J_j\) the digit at \(i\) is conditioned on exactly \(W_{[i+1,N-1]}\), since \(F_j\) starts at \(b_j+1\).
The same \(Z\) works at every observation.
Each nonnegative summand occurs at most \(m\) times, giving (16) with endpoint charge at most \(mH(K)\).
Stationarity and Cauchy–Schwarz bound the averaged comparison cost by
\[
 2\sqrt{\frac{m}{n_N}\big(I(W_{I_N}:C_{I_N})+H(K)\big)}.
\]
At fixed parameters \(n_N/N\to1\), so the length limit removes the endpoint charge before the mesh error tends to zero.
The resulting bound holds for every row, however large the displacement or fine the required mesh.

As \(\mu\to0^+\), (14) gives \(\sigma_\eta\to\eta/2\).
The logarithmic sampling offset lies in \([0,\mu)\), and \(m\mu\) exceeds or equals \(\log(M/\eta)\) by less than \(\mu\).
Uniform continuity of \(f(\eta e^x)\) on the interval enlarged by one and \(0\le f\le2\) give a Riemann error uniform in the offset.
Changing variables gives the integral in (3), with the prefix cost tending to \(\pi\eta\).
The remaining error is independent of the row and law, so taking the supremum is valid.
For \(\mathcal I=o(\mu)\) the information term vanishes at fixed \(\eta,M\).
The intervals \([n+1/4,n+3/4]\) contribute at least \(1/(2(n+3/4))\) each to the integral once included.
Letting \(M\) increase and then \(\eta\) decrease to zero proves vanishing without pressure or any boundary construction.

### Evidence and limits

The first 22,177 bytes of C319 v3 reproduce the digest in R2266, and the first 27,200 bytes of C933 v136 reproduce the common digest in R2152 and R2153.
I checked the selected decisions and the relevant findings, relationships and bindings at these interfaces.
I accept C933 v136 (1) at its reviewed scope for the shrinking-input consequence of (2).
I checked the normalization and order of limits there and relied on its independent reviews for the underlying pressure estimates without recursively auditing their auxiliary proofs.

The local Wu20 record identifies the Yale notes dated 14 January 2020, §5.2.1, p. 39 after (5.4).
I used the convention of C926 v55 in which total variation equals half the absolute sum.
The EH14 arXiv v2 record identifies §I.B, p. 2, (5) and (7), with squared Hellinger distance \(2(1-\rho)\) for finite alphabets and natural logarithms.
These records suffice for attribution at those scopes.
I used the local source evidence without reopening the publications or auditing their proofs.
The countable comparison follows directly from the calculation above.

At line 417 of v6 the link to C926 v55 lands at [the definition of affinity](../../claims/Yin_C_G0926_v55.md#exchange).
The cited upper bound on total variation appears [after (10)](../../claims/Yin_C_G0926_v55.md#reciprocity).
The Wu20 note uses the same earlier local locator.
This is a locator issue only and leaves (15) intact.

The Salem calculation uses one contracting line and \(A=1\).
It gives no general exclusion at information rate comparable to \(\mu\), no existence of shrinking Salem inputs and no conclusion on the unrestricted Lehmer problem.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C319 v6 context](../../claims/Yin_C_G0319_v6.md#origin) | I distinguished the two comparisons with earlier versions from the inputs used in the proof. |
| [Finding](#finding) | [C319 v6 statement](../../claims/Yin_C_G0319_v6.md#statement) | I checked (1)–(3), both suprema, normalization, stationarity, the Salem specialization and the order of limits. |
| [Finding](#finding) | [Independent information](../../claims/Yin_C_G0319_v6.md#information) | I checked (4)–(7), countable truncation, simultaneous refinement and existence of the rates. |
| [Finding](#finding) | [Residue estimate](../../claims/Yin_C_G0319_v6.md#pressure) | I checked the full correction term in (8), the collision calculation, both ends and the pressure consequence. |
| [Finding](#finding) | [Companion coordinates](../../claims/Yin_C_G0319_v6.md#state) | I checked (9), unimodularity, cyclicity and the three invariant spaces. |
| [Finding](#finding) | [Translated representatives](../../claims/Yin_C_G0319_v6.md#representatives) | I checked (10) in both directions, the bilateral law, moment bounds, filling the states and the common shift. |
| [Finding](#finding) | [Separate disclosures](../../claims/Yin_C_G0319_v6.md#saving) | I checked (11)–(12), both choices of offsets and both additional entropy allowances. |
| [Finding](#finding) | [Joint disclosure](../../claims/Yin_C_G0319_v6.md#joint) | I checked recovery, strict positivity, the complete block count and finite observations. |
| [Finding](#finding) | [Contracting direction](../../claims/Yin_C_G0319_v6.md#salem) | I checked (13)–(14), the signs, integer powers, rounding and the omitted prefix. |
| [Finding](#finding) | [Countable comparison](../../claims/Yin_C_G0319_v6.md#comparison) | I checked support, entropy expansion, affinity, the product law and all constants in (15). |
| [Finding](#finding) | [Averaging and limits](../../claims/Yin_C_G0319_v6.md#averaging) | I checked (16), the multiplicity, endpoint cost, uniform integral approximation and successive limits. |
| [Finding](#finding) | [Scope](../../claims/Yin_C_G0319_v6.md#scope) | I checked the consequences of (7) and the restrictions on the direct argument. |
| [Finding](#finding) | [C319 v3 assertions](../../claims/Yin_C_G0319_v3.md#statement) | I compared the correction entropy bound and the conventions for filters and pressure. |
| [Finding](#finding) | [C319 v3 input](../../claims/Yin_C_G0319_v3.md#input) | I checked injectivity, reversal and the Poisson collision law. |
| [Finding](#finding) | [C319 v3 two ends](../../claims/Yin_C_G0319_v3.md#separation) | I checked (6) for the filtered real lift, including overlapping end records and the phase. |
| [Finding](#finding) | [C319 v3 state](../../claims/Yin_C_G0319_v3.md#state) | I checked the companion basis, projected columns and both convergent sums. |
| [Finding](#finding) | [C319 v3 boundaries](../../claims/Yin_C_G0319_v3.md#boundary) | I compared (8) and its reverse law with the translated transitions. |
| [Finding](#finding) | [C319 v3 cost](../../claims/Yin_C_G0319_v3.md#rate) | I checked the variance and block count used for the residual cost. |
| [Finding](#finding) | [C319 v3 character](../../claims/Yin_C_G0319_v3.md#test) | I checked (10) for two independent copies with a shared origin. |
| [Finding](#finding) | [C319 v3 decision](../../claims/Yin_C_G0319_v3.md#decision-stationary-corrections) | I checked the adopted sections and the selection of R2266. |
| [Finding](#finding) | [C319 v4 comparison](../../claims/Yin_C_G0319_v4.md#statement) | I confirmed the bounded exterior count and the uniform cube test as context only. |
| [Finding](#finding) | [C933 v76 entropy](../../claims/Yin_C_G0933_v76.md#masked) | I checked the finite weight inequality (15), chain rule and conditioning argument used in the countable extension. |
| [Finding](#finding) | [C933 v136 pressure](../../claims/Yin_C_G0933_v136.md#statement) | I checked the exact pressure and first conclusion of (1) at the total measure. |
| [Finding](#finding) | [C933 v136 limits](../../claims/Yin_C_G0933_v136.md#limits) | I checked the fixed-input lengths before passage along shrinking inputs. |
| [Finding](#finding) | [C933 v136 decision](../../claims/Yin_C_G0933_v136.md#decision-one-frequency-transition) | I checked the adoption of (1) and the selection of R2152 and R2153. |
| [Finding](#finding) | [C933 v148 separation](../../claims/Yin_C_G0933_v148.md#separation) | I compared the zero extension mechanism with the real lift argument in C319 v3. |
| [Finding](#finding) | [C933 v148 volume](../../claims/Yin_C_G0933_v148.md#volume) | I checked the evaluation determinant and the radius used in C319 v3. |
| [Finding](#finding) | [C933 v148 collision](../../claims/Yin_C_G0933_v148.md#averaging) | I checked (9) with the two Poisson means and the squared modulus. |
| [Finding](#finding) | [C926 v55 affinity](../../claims/Yin_C_G0926_v55.md#exchange) | I located the definition and the separate event estimate (6). |
| [Finding](#finding) | [C926 v55 variation](../../claims/Yin_C_G0926_v55.md#reciprocity) | I located the square root comparison following (10). |
| [Finding](#finding) | [Wu20 §5.2.1](../literature/Wu20/readme.md#edition) | I checked the recorded edition and attribution for the variation bound after (5.4). |
| [Finding](#finding) | [EH14 §I.B](../literature/EH14/readme.md#hellinger) | I checked the recorded finite-alphabet normalization and the scope of (5) and (7). |
| [Finding](#finding) | [R2266](Yin_R_G2266_v1.md#finding) | I checked the reviewed v3 prefix and the coverage of the input and two-end estimates. |
| [Finding](#finding) | [R2152](Yin_R_G2152_v1.md#finding) | I checked the reviewed v136 prefix, pressure normalization, quantifiers and limit order. |
| [Finding](#finding) | [R2153](Yin_R_G2153_v1.md#finding) | I checked the same v136 prefix and the independent coverage of the unrestricted pressure conclusion. |
