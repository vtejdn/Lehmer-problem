---
author: Yin
---
# Independent review of the local pressure bound in C933 v148

## Finding

At 2026-12-26T22:32 UTC I found no mathematical gap in [C933 v148](../../claims/Yin_C_G0933_v148.md#statement), including the finite inequality (2), its limiting consequences and the corollary for two distinct real continuations.
I checked the entire working candidate, lines 1–231, 11,582 bytes, SHA-256 `977029463E70D1C2D033BE6461B0A59A86C4E4F438500B3CC470CB0F200DA8F3`.
This is an intermediate proof review.
The estimate supplies no construction of small positive measures, and this finding makes no Claim or Task decision.

Sheng Yin is the human record author.
I worked as a Codex reviewer in a fresh isolated context with no role in developing or repairing the proof.
I received the fixed input, original objective, review questions, allocation and startup facts.
I formed my initial findings from the candidate and the relevant mathematical passages of its inputs before checking selected decisions, source inspection evidence or earlier findings and bindings.
I used no development dialogue, author defense, draft or parallel assessment of this candidate.

### The two ends and the Laurent identity

Reduction modulo one commutes with the integral shifts, so \(P(S)^s z\) reduces to \(A(S)P(S)^s x=0\).
Any real lift of \(A(S)x\) on the integers therefore gives integral errors.
Write \(r=1-m\) and \(q=g-1+D\).
Then \(J=[r,q]\) has length \(M\), \(J+[0,m-1]=I\), and \(J+[0,a]=[r,r+T-1]\), all in integer indices.
The recorded ranges are \([r,D-m]\) and \([g,q]\).
There are \(m+g-D-1\ge1\) intervening positions, even at \(m=D+1,\ g=1\).

Equal residues give equal trajectories modulo one because their difference is a polynomial multiple of \(P(S)x\).
Monic division gives \((F(S)x)_{r+i}=v_i^{\mathsf T}y_b\) for every \(i\ge0\), using the first \(d\) entries starting at \(r\).
The first \(d\) columns are the coordinate vectors, so \(G\ge I_d\) and the diameter of \(V\) is at most \(2\rho<1\).
Thus its projection preserves volume and is injective.

Conversely, an overlap with equal records gives \(y(F)-y(F')=u'-u\bmod1\).
For \(Q=F-F'\), the real solution \(h\) with initial vector \(u'-u\) reduces to \(Q(S)x\) forward by monicity and backward by \(P(0)=\pm1\).
For \(0\le i<T\), each of \(u,u'\) has \(i\)-th observation of modulus at most \(\rho\) by the Gram form, so \(|h_{r+i}|\le2\rho\).
Since \(Q(S)z\equiv Q(S)A(S)x=A(S)Q(S)x\equiv A(S)h\bmod1\), the difference \(t=Q(S)z-A(S)h\) is integral on \(J\).
The \(a\) additional observations give \(|(A(S)h)_j|\le 2l\rho=1/8\) throughout \(J\).
Equality of floors puts the two values of \(F(S)z\) and \(F'(S)z\) in the same half-open interval of length \(1/2\), including for negative values.
On both ends their difference \(Q(S)z\) has modulus strictly below \(1/2\), so the integral difference vanishes.

After zero extension, \(t\) is supported on \([r+D,g-1]\), so \(P(S)^s t\) is supported on \([r,g-1]\).
For \(r\le j\le g-1\), all positions \([j,j+D]\) lie in \(J\), and \(P(S)^s A(S)h=0\) by the real recurrence.
The indices of \(w\) used by \(Q(S)\) lie in \([r,g+m-2]\), exactly covered by the block and the two zero intervals.
Consequently
\[
  (P(S)^s t)_j=(Q(S)w)_j=\sum_{k=0}^{m-1}([X^k]Q)\, w_{j+k}
      =[X^{-j}](QU) \qquad (r\le j\le g-1).
\]
Outside \([r,g-1]\) the first and last expressions vanish by support, even though \((Q(S)w)_j\) need not vanish.
This gives (5) with the forward shift corresponding to multiplication by \(X\).

Since \(P(0)\ne0\), shifting any finite Laurent polynomial by a monomial preserves its multiplicity at \(P\).
Monic division after clearing negative powers gives the same divisibility by \(P^s\) over the integers and rationals.
For \(Q\ne0\), irreducibility and (1) now give
\[
  \operatorname{ord}_P Q\ge s-\operatorname{ord}_P U\ge1.
\]
This covers multiplicity \(s-1\) in \(U\), and \(Q=0\) gives equal residues immediately.
Thus at fixed record an overlap forces equal residues, while equal residues always give the same center.
No converse about equality of records is required.
The proof uses \(A\in\mathbb Z[X]\) as stated, with no coprimality condition, and needs neither decay of a bilateral lift nor injectivity of the residue map to centers across records.

### Volume and integration at one record

For \(H=(v_0,\ldots,v_{T-1})\) and the evaluation matrix \(R=(\beta^k)_{\beta,\,0\le k<d}\), the rows of \(RH\) are \((\beta^i)_{0\le i<T}\).
The discriminant is a nonzero integer by monic integrality and separability in characteristic zero, so \(|\det R|^2=|\operatorname{disc}P|\ge1\).
Orthogonalizing the rows gives
\[
  |\det R|^2\det G=\det((RH)(RH)^*)\le
       \prod_{\beta}T\max(1,|\beta|)^{2T}=T^d e^{2T\mu}.
\]
The cube of side \(2\rho/\sqrt d\) pulls back under \(G^{1/2}\) with volume factor \((\det G)^{-1/2}\).
This gives exactly the volume lower bound with \(T=M+a\), also for roots on the unit circle.

The loss from averaging the offsets \(u,-u\) is at most \(\sum_{i=0}^{M-1}(1-\cos(2\pi v_i^{\mathsf T}u))\le2\pi^2\rho^2\), even for negative center cosines.
Symmetry and convexity give an integral of at least \(\operatorname{vol}(V)e^{\mu C_M(y_b)-2\pi^2\mu\rho^2}\) on each translate.
Summing at fixed \(c\) proves (6) with \(2\pi^2\mu\rho^2=2\pi^2\mu/(256l^2)\).
Finite subsums suffice since the integrands are nonnegative.

### The weighted sum and the limit

For the difference of the two independent Poisson variables of mean \(\mu/4\), the two exponents add to \(-(\mu/2)(1-\cos(2\pi t))\).
The absolute first moment is at most the sum of the means, \(\mu/2\).
Consequently for each \(j\in J\),
\[
 \mathbb E\cos(2\pi(F(S)x)_j)
   =\exp\!\left(-\frac{\mu}{2}\sum_{i=0}^{m-1}(1-\cos(2\pi x_{j+i}))\right)
   \ge e^{-\pi^2\mu E}.
\]
The inequality uses \(1-\cos(2\pi t)\le2\pi^2\operatorname{dist}(t,\mathbb Z)^2\).
The product uses independence of the coefficients, including when several observed coordinates coincide.
Each window lies in \(I\) with every integer index counted, so (7) uses the original point modulo one for periodic and nonperiodic choices alike.

For each recorded integer the absolute first moment is at most \(1+2mL(\mu/2)=B\).
The geometric sum \(Z=1+2/(e^{1/B}-1)\) is at most \(1+2B\).
Thus the weights have total mass one and
\[
  \mathbb E[-\log\lambda_{c(F)}]
     =2D\log Z+B^{-1}\mathbb E\|c(F)\|_1
     \le 2D(1+\log(1+2B)).
\]
This bounds the expected logarithmic cost without a finite alphabet or independence of the entries.

Agreement of two independent copies of \((b,c)\) implies agreement of their residues in the full coefficient lattice \(\mathbb Z^d\).
Integrating the squared modulus of the characteristic function of \(\sum_i W_i v_i\) selects exactly this latter probability.
The character series is absolutely summable with probability weights, and squaring doubles the one-site exponent, giving \(e^{-m\mu}Z_m(\mu)\).
For \(Y=\mu C_M(y(F))+\log\lambda_{c(F)}\), (8) gives integrability and \(Y\le\mu M\).
Convexity and Cauchy–Schwarz give
\[
 e^{\mathbb E Y}\le(\mathbb E e^{Y/2})^2
 \le \left(\sum_{b,c}p_{b,c}^2\right)
     \sum_c\lambda_c\sum_{b:\,(b,c)\ {\rm occurs}}e^{\mu C_M(y_b)}.
\]
The inner sum is uniformly bounded by (6).
Summing with \(\sum_c\lambda_c=1\) leaves exactly one copy of the expected record cost.
Taking logarithms yields
\[
 m\mu+M\mu e^{-\pi^2\mu E}
 \le T\mu+E_1+2D(1+\log(1+2B))+\log Z_m(\mu)+\log Z_M(\mu).
\]
Using the pressure supremum at both lengths and dividing by \(M\mu>0\) gives (2).

Condition (3) implies \(m\mu\to\infty\), and the entire error is \(O(d\log(2ldT)+D\log(2B)+\mu)\) since \(l,B\ge1\).
Under the additional assumption \(D+a=o(m)\) we have \(M\ge m\), \(T/M=1+o(1)\), and \(0\le m/(m+g)-m/M\le(D-1)/m=o(1)\).
The first part of v136 (1) gives \(p_P(\mu)/\mu\to0\) with multiplier at most two, regardless of how \(g\) varies.
This proves (4).
For \(g=o(m)\) the exponential must tend to zero, forcing \(\mu E\to\infty\).
For \(\mu E\to0\) the fraction \(m/(m+g)\) must tend to zero, forcing \(g/m\to\infty\).

### Two distinct real continuations

Take \(A=1,\ s=1\) and the given integer lengths.
The internal equations range from \(-L_0\) to \(-d-1\) and from \(g_0\) to \(g_0+L_0-d-1\).
For a nonzero finite Laurent quotient with extreme sequence indices \(u,v\), multiplication by \(P\) gives extremes \(u-d,v\) because both endpoint coefficients are nonzero.
A divisible block on \([-d,g_0-1]\) would therefore admit an integral correction supported on \([0,g_0-1]\).
The zero block takes the zero correction, the only possibility under divisibility for \(g_0=0\).
Subtracting the correction leaves the specified lifts unchanged and enforces every equation from \(-L_0\) to \(g_0+L_0-d-1\).
Uniqueness in both directions from \(d\) consecutive values then contradicts distinct continuations.

New index \(j\) corresponds to old index \(j-d\), multiplying the block polynomial by the unit \(X^{-d}\).
With \(m=L_0-d+1>d\) and \(g=g_0+d\), both flanks have length \(m-1\), \(M=T=L_0+g_0+d\), and \(I-d=[-L_0,g_0+L_0-1]\).
Values of the lift farther out have no effect.

The smallness assumptions imply \(d=o(L_0)\), \(m\sim T\sim L_0\) and \(g=o(m)\).
On a subsequence with bounded \(\mu\sum_{i\in I-d}z_i^2\) in the old coordinates, \(L=O(\mu^{-1/2})\) and \(B=O(1+L_0\sqrt\mu)\).
Both terms on the left of (3) are then \(O(d\log(2L_0))=o(m\mu)\).
But (4) would force \(\mu E\to\infty\) on this subsequence, whereas \(E\le\sum_{i\in I-d}z_i^2\).
This proves divergence for the chosen representatives.
When \(g_0/L_0\) stays bounded below by a positive constant, (4) alone allows a bounded positive value of \(\mu E\) sufficiently large.

### Fixed inputs and source evidence

The selected decisions for v90, v111, v113 and v136 all record proved inputs.
Their mathematical texts reproduce the respective SHA-256 digests in R2039, R2127, R2128 and both R2152 and R2153 at lengths 27,933, 13,078, 12,705 and 27,200 bytes.
Only whitespace separates each checked prefix from its assessment history.
I checked the cited interfaces against those findings and their bindings.
I rely on the two independent reviews of v136 for the unrestricted pressure theorem, without repeating its internal proof.
They cover the limit at fixed \(P\) before taking the small-measure limit.
Here \(e^{-nt}Z_n(t)\) is the normalized integral in v90.
Zero residues concatenate, so its negative logarithm is nonnegative and subadditive.
Division into fixed blocks and a bounded remainder identifies the pressure limit with the supremum used in v148.
The bound on exterior roots in the separate asymptotic result of v90 plays no role.
The finite estimate uses only the supremum definition.
I checked its separation, determinant and probability calculations directly, without invoking the decay or periodicity hypotheses of v111 or v113.

I found the source evidence adequate for these uses.
Smy08 gives the total natural logarithm with multiplicities, with no division by degree.
DGB16 supplies the subadditive limit convention, and the diagonal case of Nay18 agrees with the row calculation above.
For the product integrals, Tao11, Theorem 1.7.15 applies to the nonnegative parts on products of probability spaces.
The characters are bounded, so the positive and negative parts of their real and imaginary parts are integrable.
I used the cited local source records without reopening originals or auditing the external proofs.
This review covers the fixed version and its input interfaces only, with no later application, formal verification or full-chain completion review.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [v148 method](../../claims/Yin_C_G0933_v148.md#origin) | Role of v111 and the replacement of decay by observations at both ends of a lift. |
| [Finding](#finding) | [v148 statement](../../claims/Yin_C_G0933_v148.md#statement) | All hypotheses, original energy, finite constants in (2), (3) and both consequences of (4). |
| [Finding](#finding) | [v148 separation](../../claims/Yin_C_G0933_v148.md#separation) | Both residue implications at fixed record, bilateral recurrence, end intervals, zero extension and Laurent multiplicity in (5). |
| [Finding](#finding) | [v148 volume](../../claims/Yin_C_G0933_v148.md#volume) | Evaluation at all roots, Gram determinant, projected volume and the symmetric integral in (6). |
| [Finding](#finding) | [v148 averaging](../../claims/Yin_C_G0933_v148.md#averaging) | Equations (7)–(9), countable weights, collision direction, both lengths and passage from (2) to (4). |
| [Finding](#finding) | [v148 two continuations](../../claims/Yin_C_G0933_v148.md#jump) | Support of a possible correction, empty gap, translation, exact energy interval and subsequence argument. |
| [Finding](#finding) | [v136 pressure](../../claims/Yin_C_G0933_v136.md#statement) | Natural logarithms, Haar probability, common columns and the first assertion of (1) for unrestricted monic inputs. |
| [Finding](#finding) | [v136 limits](../../claims/Yin_C_G0933_v136.md#limits) | Order of fixed-input length limits and the resulting small-measure estimate. |
| [Finding](#finding) | [v111 separation](../../claims/Yin_C_G0933_v111.md#separation) | Origin of the residue and forward-coordinate argument, with no imported tail estimate. |
| [Finding](#finding) | [v111 collisions](../../claims/Yin_C_G0933_v111.md#collision) | Orthogonality on the full remainder lattice, with the characteristic function recalculated for the new law. |
| [Finding](#finding) | [v113 volume](../../claims/Yin_C_G0933_v113.md#volume) | Only the determinant, cube and opposite offsets, adapted to the exact observation count and radius. |
| [Finding](#finding) | [v90 conventions](../../claims/Yin_C_G0933_v90.md#statement) | Sign of the cosine defect and the factor relating the two integrals. |
| [Finding](#finding) | [v90 single site](../../claims/Yin_C_G0933_v90.md#elementary) | Poisson means, absolute coefficient sum, zero residues and fixed-input concatenation. |
| [Finding](#finding) | [v66 evaluation](../../claims/Yin_C_G0933_v66.md#taylor) | Equation (13) with simple roots, as cited in the determinant argument of v113. |
| [Finding](#finding) | [C282 v1 Poisson integral](../../claims/Yin_C_G0282_v1.md#statement) | Normalization check for a root of \(P\), a unit of infinite order by irreducibility and positive measure. At \(\lambda=\mu/2\) the exponent is \(-2\mu\sum_i\sin^2(\pi v_i^{\mathsf T}z_0)\), as in (9). |
| [Finding](#finding) | [Smy08 total measure](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | arXiv:math/0701397v2, §1, monic root product used in v136 and the volume estimate. |
| [Finding](#finding) | [DGB16 limit convention](../literature/DGB16/Yin_U001.md#entropy-trajectory) | Published edition, §2, nonnegative subadditive sequences in the fixed-length argument of v90. |
| [Finding](#finding) | [DGB16 Lemma 2.2](../literature/DGB16/Yin_U001.md#retained-dependencies-and-unchecked-scope) | Recorded statement and inspection boundary for the normalized infimum. |
| [Finding](#finding) | [Tao11 product integration](../literature/Tao11/Yin_U001.md#fubini) | Preliminary edition, Theorem 1.7.15, pp. 200–201, integration of nonnegative parts. |
| [Finding](#finding) | [Nay18 determinant comparison](../literature/Nay18/readme.md#edition) | arXiv:1704.05421v2, Theorem 1.1, singleton blocks for the positive definite row Gram matrix. |
| [Finding](#finding) | [v136 decision](../../claims/Yin_C_G0933_v136.md#decision-one-frequency-transition) | Selected statement, supporting argument and both independent findings for (1). |
| [Finding](#finding) | [v113 decision](../../claims/Yin_C_G0933_v113.md#decision-periodic-generators-and-pressure) | Selected volume argument and its review. |
| [Finding](#finding) | [v111 decision](../../claims/Yin_C_G0933_v111.md#decision-energy-and-the-cosine-integral) | Selected collision and separation arguments and their review. |
| [Finding](#finding) | [v90 decision](../../claims/Yin_C_G0933_v90.md#decision-entropy-at-the-expansion-scale) | Selected elementary argument and its review. |
| [Finding](#finding) | [R2152](Yin_R_G2152_v1.md#finding) | Independent coverage of v136 (1), normalization, fixed-input limits and unrestricted quantifiers. |
| [Finding](#finding) | [R2153](Yin_R_G2153_v1.md#finding) | Second independent coverage of v136 (1), the pressure supremum and the order of limits. |
| [Finding](#finding) | [R2128](Yin_R_G2128_v1.md#finding) | v113 evaluation determinant, volume and integration at opposite offsets. |
| [Finding](#finding) | [R2127](Yin_R_G2127_v1.md#finding) | v111 character orthogonality, residue implication and the scope of its tail hypothesis. |
| [Finding](#finding) | [R2039](Yin_R_G2039_v1.md#finding) | v90 Poisson identity and subadditive limit at fixed input. |
