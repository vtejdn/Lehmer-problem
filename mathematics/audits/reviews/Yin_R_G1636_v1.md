---
author: Yin
---

# Independent whole-proof review of the zero extension in C917 v88

<a id="finding"></a>
## Finding on the integral prefix and tail estimates

At 2026-12-13T04:19 UTC I completed an independent mathematical review for Yin of [C917 v88](../../claims/Yin_C_G0917_v88.md#statement), lines 1–420, SHA-256 `C820ED769AEE8A9F065D088EF5DDBCF850AF6294CFD30AD2F507BC1600C8A404`.
I worked as a separate reviewing agent outside proof development, with the fixed candidate, review instructions, local rules and necessary inputs, without proposer discussion.
I checked the statements, proofs, source passages and dependency interfaces and formed my findings before consulting the earlier project reviews listed below.

**I find (1)–(11), the quantitative refinements and both examples valid at the stated scopes**, with the nonintegrality in the last example understood as \(V\to\infty\).
I find no unresolved mathematical dependency or circular use.
This finding supports adoption of the exact result for signed integer lists, with (9) at its matrix scope and (11) also for real lists.
The source notes below identify two classical estimates proved locally.
I make no assessment decision.

With only \(C=E(H)/H\) controlled, the quadratic tail estimate retains the displayed subpower factor in \(H\).
The uniform conclusion (3) holds for each fixed finite \(q>2\).
The uniform quadratic conclusion (4) uses the bound on **every** earlier prefix.
Neither example decides the integral single-cutoff question at \(q=2\).
This is an intermediate estimate under the [common Lehmer contract](../../tasks/Yin_T_G0002_v1.md#contract) adopted by [G0001](../../tasks/Yin_T_G0001_v1.md#contract).
It establishes neither alternative for the unrestricted Mahler measure and supplies no completion review or review of subsequent applications.

### Coordinates and prime estimates

In either composition of the two operators in [C909 v7](../../claims/Yin_C_G0909_v7.md#coefficients) the dilation by \(d\) has weight \(d^{-1}\sum_{l\mid d}\mu_{\rm M}(l)=\mathbf1_{d=1}\).
Every input index is at most the output index.
In [C147 v130, (2)](../../claims/Yin_C_G0147_v130.md#coordinates) the real part of the radial logarithm has coefficient \(-r^l/(2l)\) at positive frequency \(l\).
Square summability gives the boundary limit in \(L^2\), identified by convergence away from the zero.
Dilation by \(j\) and multiplication by \(-2e_j\) give \(e_j/l\) at \(jl\).
This works for the empty support and both signs, with cancellation of common cyclotomic factors allowed.
The factorization of \(z^n-1\) by exact root orders and divisor inversion also give the signed binomial coordinates used in the example, up to a constant sign.

I accept the prime count in [Kedlaya, Spring 2007, Theorem 4, p. 3](../literature/Ked07/Yin_U001.md#siegel-walfisz) at statement scope.
I checked the [original statement](https://kskedlaya.org/18.785/errorbounds2.pdf#page=3) with modulus and residue one, \(A=3\) and the auxiliary parameter one.
I did not re-audit the proof of Siegel–Walfisz or extract an effective numerical threshold.
For \(r(x)=\pi(x)-\operatorname{li}(x)\), partial summation leaves \(r(x)/x\) and an integral of \(r(t)/t^2\) whose tail is \(O((\log x)^{-2})\).
Thus the reciprocal sum is \(\log\log x+c+O((\log x)^{-2})\).
The convergence of the error to a constant supplies the difference \(\log(3/2)+o(1)\) between the two powers of \(B\).
The \(O(1)\) error in the reciprocal sum in the proof of [C147 v134, (3)](../../claims/Yin_C_G0147_v134.md#divisibility) alone would not suffice for that difference.
Expanding the logarithm with summable \(O(p^{-2})\) remainder gives the two-sided product order \(\log(2x)\) for the inverse product.
The extra primes have reciprocal sum at most one, so their product cost is absolute.

### The two ranges in (5)

The zero case is immediate.
For \(D>U/2\), \(U=B^{1/4}\), the term at one suffices since \(B^{-1/8}D>B^{1/8}/2\gg\log B\).
For \(1\le D\le U/2\), remove the excluded prime powers and then the largest remaining square from each integer through \(U\).
The harmonic sum through \(U\) is at most \(Z\sum_{j\ge1}j^{-2}\) times the inverse product on the excluded primes.
This gives the stated lower bound for \(Z\), uniformly even when many additional primes were chosen.

Fix any history of the tests strictly before an eligible prime \(p\le U\).
Deleting \(p\) injects the admissible continuations containing it into those omitting it and multiplies their mass by \(p\).
Thus the inclusion probability is at most \(1/(p+1)\), without independence of the tests.
The initial capped square is \(D^2\) since \(p>2D\).
When \(|D_{m_0}|\le p/2\), this signed representative minimizes absolute value in its residue class and \(p\nmid m_0\).
Otherwise oddness and integrality give \(|D_{m_0}|\ge(p+1)/2\).
The next parameter, including \(U+1\), is at least \(p+1\).
Thus omission alone preserves the bound in conditional expectation since \((1-1/p)(p+1)^2-p^2=p-1-1/p>0\).
Iteration therefore gives terminal expected capped square at least \(D^2\), also for no eligible primes.

For \(|D_m|\le\sqrt B/2\), each added prime is coprime to \(m\), preserves the lower bound in absolute value and puts \(mp\) in \((\sqrt B,B]\).
The unique prime above \(\sqrt B\) recovers the pair.
The reciprocal mass lost is at most \(Y/\sqrt B\le Y^{-3}\).
For the other \(m\), \(B^{-1/8}D_m^2>B^{7/8}/4\) dominates \((U+1)^2/4\) for large \(B\).
The two sums therefore cover a constant times \(ZD^2\).
Since \(\log(2Y)+\log(2+D)\ll D\log(2Y)\), this proves (5) with the stated linear dependence on \(|D_1|\).

### Exact orders and conditioning in (6)–(8)

Möbius cancellation in \(K_{\mathcal P}J\) leaves precisely the rough divisors, and the smooth geometric factors invert \(K_{\mathcal P}\) coefficientwise.
A multiple of \(m\mid v\) has probability \(1/m\), and only \(m=1\) contributes on the units.
Thus the two means to compare are \(z_N\) and \(e^0_N\).
For every rough prime \(p\nmid a\), \(W_{ap}-W_a=\sum_{s\mid a}psF_{ps}\) is pointwise divisible by \(p\), even for \(p\mid v\).
Subtracting at two points preserves the congruence and integrality.

The average of a character of order \(k\) on the subgroup of multiples of \(m\) is \(\mathbf1_{k\mid m}\).
The subgroup has mass \(1/m\), giving the coefficient \(\mathbf1_{k\mid m}/m\) of its indicator.
For \((a,k)=1\) and \(l\mid av/k\), put \(d=(a,l)\).
Reduction gives \(s=a/d,\ m=kl/d\), with \(l/d\mid v/k\) since \((l/d,a/d)=1\).
Conversely \(l=(a/s)(m/k)\) divides \(av/k\), with quotient \(sv/m\).
This proves (7) including common prime powers of \(a\) and \(v/k\).
For general \(a=a'b\) as in v88, \(k\mid m\) forces \((s,k)=1\), so only \(s\mid a'\) occur.
Summing the positive weights over all \(b\) supported on the primes of \(k\) costs \(k/\varphi(k)\).
The \(\varphi(k)\) characters have reduced frequencies of denominator \(k\), and the combined weight is exactly \((\varphi(k)/a')(k/\varphi(k))(a'/k)^2=a'/k\) after enlarging the \(b\)-range.
This verifies (8).

The map to the prime-power residues is injective by coprimality and bijective by cardinality, so uniform measure is product measure.
The cost of restricting to \(A_P\) is \(\prod_{p\mid v,\,p\le P}(1-1/p)^{-1}\ll\log(2P)\).
At \(P_0\) the independent-copy difference is integral, so its first absolute moment is at most its second moment \(2\operatorname{Var}W_1\).
Here \(\log(2P_0)\ll_\alpha\log(2Y)\) and the \(a=1\) terms suffice.
For \(v=1\) the difference is zero.

In each later step write \(X=(L,T)\) for the components through \(P\) and above \(P\), and \(X'=(L,T')\) with \(T'\) fresh.
Conditioning \(X\) on \(A_{P^2}\) restricts \(L\) exactly as \(A_P\) does and leaves \(T'\) uniform and independent.
Bounding the conditional difference by \(\Pr(A_{P^2})^{-1}\) times the unconditional absolute moment costs \(O(\log P)\).
Apply (5) to \(D_a=W_a(X)-W_a(X')\) for each pair before averaging.
Under the original law the two values are conditionally independent and identically distributed given \(L\), hence \(\mathbb E D_a^2=2\mathbb E\operatorname{Var}(W_a\mid L)\).
The \(v\) characters form an orthonormal basis by the finite geometric sum.
Averaging over \(T\) removes exactly the orders having a prime above \(P\), so these and only these orders contribute to that variance.

Now \(B_i=P_i^\alpha=Y^{8\cdot 2^i}\), each surviving \(k>P_i\) permits \(a\le B_i<k^\alpha\), and \(\log P_i/\log B_i=1/\alpha\).
Each \(a\) occurs in at most one half-open large strip and the small-strip weights sum to at most \(\sum_iY^{-2^i}\).
Telescoping to the units and applying (8) proves (6).
Every resulting \(aN/k\le N k^{\alpha-1}\le H\) since \(k>Y\), even for a tested \(N>H\).

### The weighted matrix and simultaneous testing

For (9), fixing the rough part and conjugating by the square root of the index changes the positive majorant to \(d_b(l)/\sqrt l\).
Taking absolute values first also covers arbitrary deletions and complex entries.
The finite prime product has an absolutely convergent expansion with coefficient \(d_b(l)/\sqrt l\) at \(\overline{X(l)}\) for \(b=1,2\).
Projecting \(V_bP\) onto the nonnegative exponents keeps exactly the pairs \(u=dl\) at input part \(d\).
Orthogonality makes this a contraction and gives \(\|P\|_2^2=\sum|c_u|^2\).
Duality and summation of squares over rough parts thus require only the single bound on \(\|V_bP\|_2\).

Hölder uses \(2s_0\) and \(2s_0/(s_0-1)\) for the two factors.
Interpolation with \(\|P\|_\infty\le\sqrt s\|P\|_2\) costs \(s^{1/(2s_0)}\).
Each real log summand is centered by its absolutely convergent series and bounded by \(2/(\sqrt p-1)\le7/\sqrt p\).
Endpoint interpolation and \((2j)!\ge2^j j!\) give the stated exponential moment for either sign of the parameter.
At \(2s_0\) independence gives \(\log\|V_b\|_{2s_0}\le49s_0\sum_{p\in\mathcal P}1/p\).
Writing \(L=1+\log\log(3Y)\), the total log cost is \(O(s_0L)+(\log s)/(2s_0)\).
The given choice bounds this by \(O(\sqrt{L\log(3s)}+L)\), including the case \(s_0=2\).
One absolute \(C_1\) works in both cases.

Distinct targets with equal small-prime valuations differ at some larger prime, so at most \(\binom{s}{2}\le Y\) extra primes separate them.
The reduced fractions distinguish the indices for one target, and their unchanged smooth parts distinguish different targets.
Multiplication by \(N/H\) gives precisely \(m/H\) at \(m=aN/k\).
For \(m\le H\), \(K_{\mathcal P}\) only uses the available prefix and satisfies (9) with \(b=1\).
This gives (10) with the dependence on \(\alpha\) inherited from (6).

For (1) take \(\alpha=1/2\) and the stated quadratic choice of \(Y\).
For \(s>0\) the log cost above gives \(\log(2Y)\mathcal B^2\ll_\eta s^\eta\).
Cauchy–Schwarz on \(N>H/2\) costs \(\sqrt{2sC}\mathcal B\) for the sum of \(|z_N|\).
Integrality gives \(s\le W\) regardless of signs.
Either term in the upper bound for \(W\) then yields \(s^{1-\eta}\ll_\eta C\), and substitution gives \(W\ll_\eta C^{1/(1-\eta)}\).
Taking \(\eta/(1-\eta)\le\epsilon\) covers both \(C\le1\) and \(C>1\).
Empty support is immediate, and \(C=0\) forces the zero list by inversion.
For real \(1\le T\le H\), \(h=\lfloor T\rfloor\ge T/2\), \(I_T\subseteq I_h\) and \(E(h)/h\le2B_T\), including \(h=1\).

### The tail estimates and the extra hypothesis for (4)

In (2), \(S\subseteq\mathcal N\) and each \(N\in S\) contributes at most \(2R\) distinct divisors \(M=N/l>H\).
Here \(l\le2R\) is smooth.
Taking \(Y=A(2Rt)^2\) with a large absolute \(A\) ensures both \(Y\ge|\mathcal N|^2\) and \(M/H\le Y^{1/2}\).
The part through \(H\) has at most \(\tau(l)\) factorizations per multiplier, each of size at most \(1/l\).
Thus (9) with \(b=2\) and \(N>RH\) gives \(\mathcal B\sqrt{C/R}\).
For each distinct \(M>H\) the column norm is \(O(\sqrt{M/(RH)})\) by the reciprocal-square tail, valid also when \(RH/M<1\).
This is \(O((M/H)/\sqrt R)\).
Since \(e^0_M=0\), the triangle inequality and (10) give the other term \(O(C\log(2Y)\mathcal B^2/\sqrt R)\).

With \(u=\log(3Rt)>1\), one has \(\log(3|\mathcal N|)=O(u)\) and \(L=O(1+\log u)\).
Since \(1+\log u\le u\), the logarithm of the full loss is \(O(\sqrt{u(1+\log u)})=o(u)\) as \(u\to\infty\).
This gives both forms of (2) with absolute constants in the exponential.
For whole octaves, \(\log(3Rt)\le\log(6R^2H)\ll\max(\log(3H),1+\log R)\).
The function \(g\) of v88 satisfies \(g(cu)\ll_c g(u)\) for fixed \(c\ge1\).
After squaring, the \(R\)-dependent series is bounded by a constant times \(\sum_{j\ge0}2^{-j}\exp(O(g(1+j\log2)))<\infty\).
Taking the square root leaves the claimed \(H\)-dependent factor.
Applying (2) to the largest \(j\) entries and dividing by \(\sqrt j\) bounds the \(j\)-th magnitude by \(O_\epsilon((\sqrt C+C)(Rj)^{-1/2+\epsilon})\).
With \(0<\epsilon<1/2-1/q\), the power \(q(1/2-\epsilon)>1\) gives summability over all ranks and dyadic \(R\), proving (3).

For (11), \(T_n\) is bounded by the finite absolute weighted sum, so the pair expansion is absolutely summable.
The two integrals equal one and the variations are two and one, respectively, including the jumps at one.
Integrating the discrepancies on \(((j-1)h,jh]\) gives absolute error at most three per pair after subtracting the sums at \(h=[m,k]/H\).
The \(f\)-term equals the tail exactly, while \(n^2/H^2\le n/H\) bounds the \(g\)-term by \(C\).
This proves (11) for real lists with error at most \(3(H^{-1}\sum m|e_m|)^2\).

For (4) put \(r=T/H\).
Then \(B_T\le C_0r^{\delta-1}\), so (1) gives a bound for \(r\sum_{I_T}|e_n|\) of order \(r^{\delta-(1-\delta)\epsilon}\) for \(0<\delta<1\), and of order \(r\) for \(\delta\ge1\).
The stated choice of \(\epsilon\) makes the first exponent positive.
These dyadic octaves cover the entire list down to one, and summation bounds the weighted sum divided by \(H\).
Now \(C\le C_0\) and (11) give (4).
The bound \(E(T)\le E(H)\) alone would lose the positive exponent here.

### Examples and their limits

In the first example, \(b\mid d\) is equivalent to \(H/d\mid aH/b\) since \((a,b)=1\).
Writing \(d=bc\) and using squarefreeness gives \(\mu_{\rm M}(b)q_0 b/(a\varphi(b))\), including \(b=1\).
For \(a\le b\) the harmonic sum costs at most \(1+\log b\).
With \(\gamma_p=p/(p-1)^2=1/p+O(p^{-2})\), the sum over \(b\) without the log is \(\prod(1+\gamma_p)\ll\log(2P)\).
Inserting \(\log b\) multiplies that product by \(\sum\gamma_p\log p/(1+\gamma_p)\ll\log(2P)\) by partial summation.
The factor \(q_0^2\asymp(\log(2P))^{-2}\) suffices.
For \(a>b\), \(\sum a^{-2}\le1/b\) even after dropping coprimality, giving a tail \(O(q_0^2\prod(1+\gamma_p))\).
Meanwhile \(\prod(1+1/p)\asymp\log(2P)\) diverges.
Cancellation in the signed transform thus permits a large absolute sum in (11) at bounded \(C\).

In the second example \(V=\prod(1+1/p)-1\), and \(JKx=x\) gives \(E(H)=N\sum_{k\mid N,\,k>1}1/(kV)=N\) by squarefreeness.
The missing diagonal at \(N\) gives \(y_N=-\sum_{k\mid N,\,k>1}1/(k\sqrt V)=-\sqrt V\).
Here \(R=t=1,\ S=\{N\}\) and \(C=N/(N-1)\le2\).
For \(V>1\) the magnitude of \(e_1\) lies strictly between zero and one.
This is an eventual assertion in line 418, since at \(N=6\) one has \(V=1,\ e_1=1\) and \(e_2=x_2-x_1/2=-3/2\).
The divergence disproves the real-list extension of (2) without contradicting any integral estimate.

### Source completeness and prior coverage

The proof of (9) is local.
[Aistleitner, Berkes and Seip, arXiv:1210.0741v5, Lemma 1, (23), p. 11](https://arxiv.org/pdf/1210.0741#page=11) represent a quadratic form by the squared modulus of a monomial sum integrated against a product Poisson kernel.
For \(b=1\), \(|V_1|^2\) has those factors at \(t_p=p^{-1/2}\) up to \(\prod(1-1/p)^{-1}\).
The comparison is to the torus representation.
The finite random monomials and the Hölder exponent occur in [C147 v212, (5)](../../claims/Yin_C_G0147_v212.md#rough).
No infinite Euler product at exponent \(1/2\) or homogeneous moment theorem is used.
I checked [LR17b](../literature/LR17b/Yin_U001.md#lr17b-u001) against arXiv:1408.2334v1, pp. 3, 5–6.
For the mean-zero sawtooth in the application of Theorem 5, matching harmonics gives the Gram entry \((i,j)^2/(12ij)\).
The extra \(1/k\) in its displayed (4) is irrelevant here.
The model in §3 uses conjugation for orthogonality.
Neither comparison paper supplies a premise of (9).

Two classical attributions can be made explicit in the responsible Claim.
The product order at lines 79 and 402 is a consequence of Mertens' product theorem, recorded in [Williams, p. 353, (1.1)](../../literature/pdf/Wil74.pdf#page=1), also [Theorem 1](../literature/Wil74/Yin_U001.md#prime-product) at modulus one.
Line 274 is the symmetric centered case of [Hoeffding, p. 22, (4.12)–(4.16)](../literature/Hoe63/Yin_U001.md#independent-sum), with width \(2h\) giving \(t^2(2h)^2/8=t^2h^2/2\).
I verified both passages and the applicability above.
The candidate cites the prime-count input and proves the moment inequality directly, leaving these identifications implicit.
These are attribution notes only, with no outstanding theorem verification at the scope used here.
I did not audit the complete external papers, search for priority or perform proof-assistant verification.

In [C917 v33, (7)–(10)](../../claims/Yin_C_G0917_v33.md#extension) the finite integral correction is \(k\) and its transformed prefix is \(y-x\) in that version's notation.
The extension there is \(x+Jk\).
The comparison concerns the \(Jk\) term only and imports no determinant or energy theorem into v88.

After the independent checks I compared [R1383](Yin_R_G1383_v1.md#finding) on Fourier inversion, [R1387](Yin_R_G1387_v1.md#finding) on prime summation, [R1483](Yin_R_G1483_v1.md#finding) on the kernels, [R1538](Yin_R_G1538_v1.md#finding) on the finite torus estimate and [R1552](Yin_R_G1552_v1.md#finding) on the earlier extension.
Their relevant bindings agree with these interfaces.
No earlier verdict was extended to v88.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [v88 statement](../../claims/Yin_C_G0917_v88.md#statement) | All hypotheses and conclusions (1)–(4), absolute exponential refinement, single-cutoff quadratic loss and open endpoint. |
| [Finding](#finding) | [v88 notation](../../claims/Yin_C_G0917_v88.md#notation) | Divisor inverses, Fourier coefficients, real endpoints, integers of either sign and zero extension. |
| [Finding](#finding) | [v88 harmonic estimate](../../claims/Yin_C_G0917_v88.md#harmonic) | Prime estimates and complete proof of (5), conditional inclusion, caps, both ranges and uniformity. |
| [Finding](#finding) | [v88 cyclic calculation](../../claims/Yin_C_G0917_v88.md#cyclic) | Rough convolution, integral differences, statement and prefix range of (6), exact-order bijection and multiplicities in (7)–(8). |
| [Finding](#finding) | [v88 conditioning](../../claims/Yin_C_G0917_v88.md#conditioning) | Entire deduction of (6), coupling, variance projection, thresholds, weights and dependence on alpha. |
| [Finding](#finding) | [v88 restricted rows](../../claims/Yin_C_G0917_v88.md#rows) | Both majorants in (9), all entry restrictions, transpose, projection, moments and optimization. |
| [Finding](#finding) | [v88 simultaneous tests](../../claims/Yin_C_G0917_v88.md#simultaneous) | Prime separation, disjointness in (10), occupancy, absorption and all real cutoffs in (1). |
| [Finding](#finding) | [v88 recovery](../../claims/Yin_C_G0917_v88.md#tail) | Both terms of (2), target count, losses, dyadic quadratic estimate and rank summation in (3). |
| [Finding](#finding) | [v88 earlier prefixes](../../claims/Yin_C_G0917_v88.md#degree) | Variation and pair expansion in (11) for real lists, then the all-prefix integral implication (4) for every positive delta. |
| [Finding](#finding) | [v88 examples](../../claims/Yin_C_G0917_v88.md#examples) | Both primorial constructions, cancellation, energy, tail and eventual failure of integrality. |
| [Finding](#finding) | [C909 v7](../../claims/Yin_C_G0909_v7.md#coefficients) | Operator definitions and prefix inversion only. |
| [Finding](#finding) | [C147 v130](../../claims/Yin_C_G0147_v130.md#coordinates) | Binomial inversion and positive-frequency identity (2) only. |
| [Finding](#finding) | [Ked07](../literature/Ked07/Yin_U001.md#siegel-walfisz) | Theorem 4, modulus one, prime-count error with exponent three and its partial summation. |
| [Finding](#finding) | [C147 v134](../../claims/Yin_C_G0147_v134.md#divisibility) | Prime partial summation in the proof of (3) and its scope. |
| [Finding](#finding) | [C147 v212](../../claims/Yin_C_G0147_v212.md#rough) | Finite monomials and Hölder step (5) for comparison only. |
| [Finding](#finding) | [LR17b](../literature/LR17b/Yin_U001.md#lr17b-u001) | Exponent-one matrix normalization for comparison only. |
| [Finding](#finding) | [C917 v33](../../claims/Yin_C_G0917_v33.md#extension) | Identification of the integral correction and power loss in (7)–(10) for context only. |
| [Finding](#finding) | [Wil74](../literature/Wil74/Yin_U001.md#prime-product) | Modulus-one product attribution only. |
| [Finding](#finding) | [Hoe63](../literature/Hoe63/Yin_U001.md#independent-sum) | Symmetric centered exponential moment attribution only. |
