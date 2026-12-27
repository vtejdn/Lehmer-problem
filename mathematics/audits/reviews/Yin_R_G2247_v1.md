---
author: Yin
---

# Independent review of the local pressure bound in C933 v148

## Finding

At 2026-12-26T22:32 UTC I found no mathematical gap in [C933 v148](../../claims/Yin_C_G0933_v148.md#statement).
I checked (2) for arbitrary real lifts under (1), the two implications of (4) under the stated size hypotheses and the corollary for distinct real continuations.
The finite estimate uses the definition of the pressure alone.
The asymptotic conclusions use the first assertion of v136 (1).

Sheng Yin is the human record author.
I worked as a Codex reviewer in a fresh isolated context and took no part in developing or repairing the proof.
I received the fixed input, questions to test, original objective, allocation and startup facts.
I verified the entire working file `mathematics/claims/Yin_C_G0933_v148.md`, lines 1–231, 11,582 bytes, SHA-256 `977029463E70D1C2D033BE6461B0A59A86C4E4F438500B3CC470CB0F200DA8F3`.
I formed my initial findings from the candidate and the mathematical passages of its inputs before checking selected input decisions, earlier findings and source evidence.
I used no development dialogue, author defense or later proposal.
The Task and strategy links identify the motivation only.
This intermediate review makes no adoption or Task decision.

### Which observations determine an overlap

Since \(P(S)x=0\) on the torus, \(P(S)z\) is integral and so is \(w\).
Monic division gives the same \(F(S)x\) for the whole residue class of \(F\).
The first \(d\) values from \(j_0=1-m\) propagate by the columns \(v_i\), which satisfy the monic recurrence with the identity as their initial block.
The unit constant coefficient gives uniqueness backwards modulo one as well as over the reals.

For intersecting translates in one record, \(u'-u\) lifts the initial difference for \(Q=F-F'\).
The real continuation satisfies \(h_{j_0+i}=v_i^{\mathsf T}(u'-u)\) for \(i\ge0\).
Each of its first \(T\) values has modulus at most \(2\rho\) by the two Gram bounds.
Here \(J+[0,a]\) has length \(T\), whereas \(J+[0,m-1]=I\), all intervals being taken in the integers.
Thus even for \(a>m-1\) the extra observations needed for \(A(S)h\) cost no energy outside \(I\).
Commutation and reduction modulo one give \(Q(S)z-A(S)h\in\mathbb Z^{\mathbb Z}\).
On \(J\), \(|(A(S)h)_j|\le 2l\rho=1/8\).
Equality of the two floors places both lift values in the same half-open interval of length \(1/2\), including for negative values.
The integer \(t_j\) therefore has modulus below \(5/8\) on both ends and vanishes there.

After extension by zero, \(t\) is supported in \([j_0+D,g-1]\), which allows even \(m=D+1,\ g=1\) with just one possible site.
Hence \(P^s(S)t\) is supported in \([j_0,g-1]\).
For \(j_0\le j\le g-1\) every index from \(j\) through \(j+D\) lies in \(J\).
Since \(P(S)h=0\), commutation gives
\[
 (P^s(S)t)_j=(Q(S)w)_j
 =\sum_{k=0}^{m-1}([X^k]Q)w_{j+k}=[X^{-j}](QU).
\]
The last equality uses the two zero intervals because \(j+k\) stays in \([1-m,g+m-2]\).
Outside \([j_0,g-1]\) both finite sides of (5) vanish by support.
It imposes no vanishing of the original \(Q(S)w\) there.

For \(Q\ne0\), (5) implies
\[
  \operatorname{ord}_P Q\ \ge\ s-\operatorname{ord}_P U\ \ge\ 1 .
\]
Indeed \(U\ne0\) and \(P\) is irreducible over \(\mathbb Q\).
Clearing powers of \(X\) preserves the order since \(P(0)\ne0\), and division by the monic \(P^s\) preserves integrality.
The same monic division by \(P\) gives equal integral residues.
The zero difference already has equal residues.
No cancellation of \(A\), decay of the lift or separation between different records is required.

### Volume and cosine loss

Put \(V_T=(v_0,\ldots,v_{T-1})\) and \(H=(\beta^i)_{\beta,\,0\le i<d}\) on the roots of \(P\).
The roots are distinct in characteristic zero, so \(|\det H|^2=|\operatorname{disc}P|\ge1\).
The Gram determinant of \(HV_T\) is \(|\det H|^2\det G\).
Its rows are the powers through \(T-1\) at each root, so orthogonal projection bounds the determinant by \(T^d e^{2T\mu}\), including roots of modulus one.
The dimension is \(d\) because \(h\) solves the recurrence of \(P\).
The exponent \(s\) affects the ends through \(D\).

Since \(G\ge I_d\) and \(2\rho<1\), projection to the torus preserves the volume of \(V\).
Applying \(G^{-1/2}\) to the cube of side \(2\rho/\sqrt d\) in the radius-\(\rho\) ball gives the claimed lower bound.
Averaging opposite offsets multiplies each center cosine by \(\cos(2\pi v_i^{\mathsf T}u)\).
The total downward change is at most \(2\pi^2\sum_{i<M}(v_i^{\mathsf T}u)^2\le2\pi^2\rho^2\), regardless of the signs at the center.
Convexity, symmetry and disjointness for each fixed record give (6), with loss \(2\pi^2\mu/(256l^2)\).
Finite subsums suffice even before observing that positive volume bounds the number of residues per record.

### Unconditional averages and the record cost

The two Poisson series of mean \(\mu/4\) give the characteristic function \(\exp((\mu/2)(\cos(2\pi t)-1))\).
For a fixed \(j\) the expected cosine is exactly
\[
 \exp\left(-\frac{\mu}{2}\sum_{i=0}^{m-1}(1-\cos(2\pi x_{j+i}))\right).
\]
The word coefficients are independent even at equal phases.
The squared distances in this window sum to at most \(E\) with the prescribed index multiplicities.
Linearity over \(j\) gives (7) for arbitrarily overlapping windows.

Every fixed lift has finite \(L\) on \(I\).
Each absolute record entry is at most \(1+2L\sum_{i<m}|W_i|\), with expectation at most \(B\) since \(\mathbb E|W_i|\le\mu/2\).
The two-sided geometric sum is \(Z\le1+2B\), since \(e^{1/B}-1\ge1/B\).
Thus the expected negative log weight is \(2D\log Z+\mathbb E\|c\|_1/B\), at most (8).
There is no uniform bound on the integer alphabet or on the lift.

For \(p_b=\sum_c p_{b,c}\), one has \(\sum_{b,c}p_{b,c}^2\le\sum_b p_b^2\).
Integration against Haar probability selects equality of the two full integer residue columns.
The double character series is absolutely summable with total mass one.
Squaring the single-site characteristic functions doubles the exponent, giving \(e^{-m\mu}Z_m(\mu)\).
For \(Y=\mu C_M(y_b)+\log\lambda_c\), (8) and boundedness of \(C_M\) give integrability.
The tangent inequality for the exponential and Cauchy–Schwarz give
\[
 e^{\mathbb E Y}\le(\mathbb E e^{Y/2})^2
 \le \left(\sum_{b,c}p_{b,c}^2\right)
     \sum_c\lambda_c\sum_{b:\,p_{b,c}>0}e^{\mu C_M(y_b)} .
\]
By (6) the second factor is at most \(Z_M(\mu)e^{T\mu+E_1}\) because the weights sum to one.
Taking logarithms therefore gives
\[
 m\mu+M\mu e^{-\pi^2\mu E}
 \le (m+M)p_P(\mu)+T\mu+E_1+2D(1+\log(1+2B)).
\]
Division by \(M\mu>0\) gives exactly (2).

### A test where the record determines the residue

Take \(P=X^2-4X+1\), irreducible with exterior root \(2+\sqrt3\), the constant trajectory \(x_j=1/2\bmod1\), and \(A=1+X\).
Then \(P(1)=-2\) and \(A(S)x=0\).
For any \(s\ge2\) put \(D=2s,\ g=D-1,\ m>D\).
Let \(z_j=0\) for \(j<D\), take \(z_D=N\) for any positive integer \(N\), and continue by the recurrence of \(P\) from \(j=D-1\).
This integral lift grows without bound and \(P(S)z=N\delta_{D-2}\), where \(\delta_k\) is the unit mass at index \(k\).
Consequently \(w\) is supported in \([0,g-1]\) and \(U=NX^{-(D-2)}P^{s-1}\), with exactly the largest permitted order at \(P\).

The left record is zero.
For remainder \(r_0+r_1 X\) the first two right bins are \(2Nr_1\) and \(2N(r_0+4r_1)\), since \(P(S)z\) vanishes from \(g\) onwards.
Thus the record determines the residue, and the rest of the right record also depends only on that residue.
The event \(c(F)=c(1)\) has positive probability since each word coefficient has full integer support.
On that event every cosine equals \(-1\).
A conditional version of (7) would fail there.
The proof uses the unconditional mean and applies (6) alone within a bin, so even this dependence causes no loss beyond (8).

### Limits and the real continuations

The integral of v90 at intensity \(t\) equals \(e^{-nt}Z_n(t)\) here.
Two independent zero residues concatenate to zero, so \(\log Z_n(t)\) is superadditive.
Division into fixed blocks and a bounded remainder identifies the supremum in v148 with the length limit in v136 at fixed \(P\).
The first conclusion of v136 (1) applies to these monic inputs as \(0<\mu\to0\), without an exterior-root count or a restriction on \(m,M\).
In v136 the term \(C_P/(N\mu)\) is removed at fixed input after the limit in \(n\), by letting the common multiple \(N\) diverge.
With \(\alpha=\epsilon/(16(p+1))\) the remaining \(13\epsilon/4\) contradicts the assumed positive pressure ratio for \(\epsilon<c/4\).
This use needs no uniform length of convergence over the polynomials.

Here \(M\ge m\), and \(\mathcal E=O(d\log(2ldT)+D\log(2B)+\mu)\) since \(l,B\ge1\).
Under (3) and \(D+a=o(m)\) the normalized error vanishes, \(T/M\to1\), and replacing \(m/M\) by \(m/(m+g)\) costs at most \(D/m\).
This proves (4) even for unbounded \(g/m\).
If \(g=o(m)\) the exponential tends to zero, forcing \(\mu E\to\infty\).
If \(\mu E\to0\) the fraction tends to zero, forcing \(g/m\to\infty\).

For the two intervals take their integer lengths as in the candidate.
A nonzero finite sequence supported from \(r\) to \(q\) with both endpoints nonzero has image under \(P(S)\) with endpoints \(r-d,q\).
Hence divisibility of the block on \([-d,g_0-1]\) would allow an integral correction confined to \([0,g_0-1]\).
The zero block needs no correction and is the only divisible case for \(g_0=0\).
The corrected lift would solve every equation starting from \(-L_0\) through \(g_0+L_0-d-1\).
Uniqueness in both directions would identify the two continuations.

Adding \(d\) to the indices multiplies the Laurent block by the unit \(X^{-d}\).
The two adjoining zero intervals each have length \(L_0-d=m-1\), with \(m=L_0-d+1>d\), \(g=g_0+d\) and \(T=M=L_0+g_0+d\).
Undoing the translation gives precisely \(I=[-L_0,g_0+L_0-1]\).
The growth hypotheses imply \(d=o(L_0)\), \(m\sim L_0\) and \(g=o(m)\).
If \(\mu\sum_{j\in I}z_j^2\) were bounded on a subsequence, including the centered gap, then \(B\le1+O(m\sqrt\mu)=O(L_0)\).
Both terms in (3) would be \(O(d\log(2L_0))=o(m\mu)\).
This contradicts divergence of \(\mu E\) because \(E\le\sum_{j\in I}z_j^2\).
A positive lower bound for \(g_0/L_0\) leaves room in (4) for a bounded scaled energy.

### Evidence and limits

I matched the mathematical prefixes of v90, v111, v113 and v136, respectively 27,933, 13,078, 12,705 and 27,200 bytes, to the SHA-256 digests in the selected independent findings below.
I rechecked the elementary formulas directly.
The decaying separation in v111 is motivation, and the periodic separation of v113 is unnecessary.
I relied on R2152 and R2153 for the established pressure theorem at its unchanged scope and checked the normalization, quantifiers and final limits here.
I did not repeat their full audits of its internal estimates.

I found the source evidence sufficient for the uses below.
I used local inspection records without reopening private originals or auditing the external proofs.
Smy08 gives the total natural logarithm with multiplicity.
The subadditive argument and the positive definite Gram estimate are elementary here.
For nonnegative sums and product integrals the measures are sigma-finite, so Tao11 Theorem 1.7.15 suffices without the duplicated order in Theorem 1.7.21.
The result gives a necessary local cost under the stated assumptions.
It supplies no upper construction, full-chain verification or resolution of the original gap question.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [v148 Question and method](../../claims/Yin_C_G0933_v148.md#origin) | Role of v111 and the distinction between motivation and proof inputs. |
| [Finding](#finding) | [v148 Statement](../../claims/Yin_C_G0933_v148.md#statement) | All hypotheses, normalization, intervals, constants in (2), limiting conditions and both implications of (4). |
| [Finding](#finding) | [v148 Separation](../../claims/Yin_C_G0933_v148.md#separation) | Real continuation, bin endpoints, supports, Laurent identity (5) and multiplicity for arbitrary \(A\) and \(s\). |
| [Finding](#finding) | [v148 Volume](../../claims/Yin_C_G0933_v148.md#volume) | Gram determinant, injectivity, symmetric cosine loss and the fixed-record estimate (6). |
| [Finding](#finding) | [v148 Averaging](../../claims/Yin_C_G0933_v148.md#averaging) | Unconditional estimates (7)–(9), repeated indices, joint law, summability, signs in (2) and passage to (4). |
| [Finding](#finding) | [v148 Two continuations](../../claims/Yin_C_G0933_v148.md#jump) | Divisibility obstruction, empty gap, translation, exact energy interval and subsequence argument. |
| [Finding](#finding) | [v136 Pressure](../../claims/Yin_C_G0933_v136.md#statement) | Original frequency, ascending columns, Haar probability, length supremum and first assertion of (1). |
| [Finding](#finding) | [v136 Pressure contradiction](../../claims/Yin_C_G0933_v136.md#groups) | Positive ratio in (2) and retained depth in (3) at the summation step. |
| [Finding](#finding) | [v136 Terminal increment](../../claims/Yin_C_G0933_v136.md#fields) | Fixed-input lower limit in (7) used in the pressure comparison. |
| [Finding](#finding) | [v136 Block lengths](../../claims/Yin_C_G0933_v136.md#observation) | Common multiples at fixed input before the length limit. |
| [Finding](#finding) | [v136 Comparison](../../claims/Yin_C_G0933_v136.md#comparison) | Measure spaces, reverse integration and the fixed-input cost in (10). |
| [Finding](#finding) | [v136 Loss parameter](../../claims/Yin_C_G0933_v136.md#test) | Choice of \(\alpha\) for the last inequality. |
| [Finding](#finding) | [v136 Pressure limits](../../claims/Yin_C_G0933_v136.md#limits) | Summation and successive limits eliminating the fixed-input cost. |
| [Finding](#finding) | [v113 Evaluation determinant](../../claims/Yin_C_G0933_v113.md#volume) | Distinct-root specialization and symmetric integration with the new radius and length. |
| [Finding](#finding) | [v111 Signed separation](../../claims/Yin_C_G0933_v111.md#separation) | Forward shift and Laurent convention, with the old decay assumption excluded from the new argument. |
| [Finding](#finding) | [v111 Residue collision](../../claims/Yin_C_G0933_v111.md#collision) | Full coefficient lattice and orthogonality for two independent words with the law replaced in v148. |
| [Finding](#finding) | [v90 Poisson normalization](../../claims/Yin_C_G0933_v90.md#statement) | Defect integral and change of sign to the unshifted cosine integral. |
| [Finding](#finding) | [v90 Single-site law](../../claims/Yin_C_G0933_v90.md#elementary) | Poisson difference at intensity half the measure, concatenation and unrestricted length identity. |
| [Finding](#finding) | [v66 Evaluation rows](../../claims/Yin_C_G0933_v66.md#taylor) | Equation (13) with order-zero rows at distinct roots, determinant checked directly. |
| [Finding](#finding) | [v136 Selected pressure decision](../../claims/Yin_C_G0933_v136.md#decision-one-frequency-transition) | Proved scope of (1) and the two selected findings. |
| [Finding](#finding) | [v113 Selected volume input](../../claims/Yin_C_G0933_v113.md#decision-periodic-generators-and-pressure) | Identification of the reviewed determinant argument only. |
| [Finding](#finding) | [v111 Selected word input](../../claims/Yin_C_G0933_v111.md#decision-energy-and-the-cosine-integral) | Identification of the collision and separation sections and their original scope. |
| [Finding](#finding) | [v90 Selected Poisson input](../../claims/Yin_C_G0933_v90.md#decision-entropy-at-the-expansion-scale) | Elementary identities distinguished from the bounded exterior count theorem. |
| [Finding](#finding) | [Smy08 U001](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | arXiv:math/0701397v2, §1, total logarithm for a monic polynomial without degree division. |
| [Finding](#finding) | [DGB16 U001](../literature/DGB16/Yin_U001.md#entropy-trajectory) | Published Lemma 2.2, p. 620, subadditive limit convention only. |
| [Finding](#finding) | [Tao11 U001](../literature/Tao11/Yin_U001.md#fubini) | Preliminary Theorem 1.7.15, pp. 200–201, nonnegative product integration on sigma-finite spaces. |
| [Finding](#finding) | [Nay18 edition](../literature/Nay18/readme.md#edition) | arXiv:1704.05421v2, Theorem 1.1 at singleton blocks for the positive definite row Gram matrix. |
| [Finding](#finding) | [R2039 v1](Yin_R_G2039_v1.md#finding) | v90 digest, Poisson coefficients, zero-residue probabilities and fixed-block limit. |
| [Finding](#finding) | [R2127 v1](Yin_R_G2127_v1.md#finding) | v111 digest, full-lattice collision and scope of the earlier separation. |
| [Finding](#finding) | [R2128 v1](Yin_R_G2128_v1.md#finding) | v113 digest, discriminant, row norms and opposite offsets. |
| [Finding](#finding) | [R2152 v1](Yin_R_G2152_v1.md#finding) | v136 digest, unrestricted monic pressure assertion, summation, source scope and length limits. |
| [Finding](#finding) | [R2153 v1](Yin_R_G2153_v1.md#finding) | Same v136 input, normalization, full pressure coverage and order of limits. |
