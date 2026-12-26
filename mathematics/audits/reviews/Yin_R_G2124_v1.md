---
author: Yin
---

# Independent review of concentration under powers in C933 v109

## Finding

At 2026-12-26T05:45 UTC I found the full [C933 v109 candidate](../../claims/Yin_C_G0933_v109.md#statement) supported, including (1)–(10), the separate polynomial comparison and the calibration.
I found no unresolved mathematical gap at the stated scope.
The obstruction concerns the two concentration tests for selections retaining nearly all the powered depth.
It gives no failure of the pressure transition.

Sheng Yin is the human record author.
I worked as a Codex reviewer in a fresh isolated context with no role in proof development or repair.
I received the fixed path and digest, review questions, allocation, startup facts and original objective.
I verified SHA-256 `7447B7C9A59BFE410FF403304C888A360EDA5C9761769B8FFFE50F6B1E08BA5C` for the whole working file, 22,537 bytes, lines 1–386 before any assessment append.
I formed my first findings from the candidate and the mathematical passages of its local inputs before reading earlier decisions, review findings or source assessments.
I treated review references in those passages as pointers until then.
I subsequently compared the relevant selections, bindings, findings and source evidence, including the newly available v108 decision.
I used no development dialogue, drafts or author defense.
This is an intermediate mathematical review without proof-assistant verification, adoption or Task decision.

### Which measure enters each assertion

The definitions give \(\sum_i\gamma_i=s\) and \(q\log|\beta_i|=\gamma_i\rho/s\).
The original resolution is \(1/L=\mu/s\), even when only some indices are retained.
At the powered input the full measure in v107 (1) and v108 (1) is \(\rho\).
The selected measure \(\sigma\) enters the hypothesis on the fraction retained.
For a list alone these are the two numerical tests on the indicated real space, with one occurrence per distinct powered base.
Their failure follows directly from (2) for one fixed \(K\) and a positive lower bound independent of the input.
Indeed \(\sigma/\rho\to1\) eventually meets the fixed retention threshold.
Neither the equivalence in v108 nor the pressure implication in either earlier version is needed.
In particular no assertion about v107 (2) alone follows here.

### Polynomial comparison

For an irreducible monic integral \(P\) with \(P(0)\ne0\), equality of degrees makes \(\mathbb Q(\alpha^q)=\mathbb Q(\alpha)\).
Distinct embeddings then differ on \(\alpha^q\), an algebraic integer, giving exactly the roots of \(P_q\).
The exterior list remains complete and the positive logarithms of the moduli sum to \(q\mu\).
For a strict record below \(\log 2\), a zero root could be removed, and a proper factorization would give a lower-degree positive competitor by additivity.
The absolute constant coefficient is then a positive integer bounded by \(e^\mu<2\), so the root is a unit.
If \(E=\mathbb Q(\alpha^q)\) were a proper subfield of \(F=\mathbb Q(\alpha)\), all extensions of a given embedding of \(E\) would agree on the modulus of \(\alpha\).
For \(\gamma=N_{F/E}\alpha\) this gives \(\sum_{\nu\mid\tau}\log^+|\nu\alpha|=\log^+|\tau\gamma|\) for each embedding \(\tau\) of \(E\).
Counting extensions from \(\mathbb Q(\gamma)\) gives \(m(P)=[E:\mathbb Q(\gamma)]m(\gamma)\).
The norm is integral of lower degree and positive measure at most \(m(P)\), contradicting strict decrease even at equality.
A degree-preserving power with \(q>1\) increases the measure at that degree.

The one-site exponential has absolutely summable nonnegative Fourier coefficients of sum \(e^t\) and constant coefficient \(\sum_{k\ge0}(t/2)^{2k}/(k!)^2=I_0(t)\).
Integration selects zero remainder in the full integer power basis.
Two words with zero remainder concatenate to another such word by multiplying the second polynomial by \(X\) to the power of the first length.
The weights multiply and the fixed split recovers both words.
Hence \(n\log I_0(t)\le\log Z_n\le nt\) and \(\log Z_n\) is superadditive.
For each fixed block length the bounded remainder disappears after division by \(n\), giving the supremum limit.
Equivalently the cost \(nt-\log Z_n\) is subadditive as in the convention of DGB16, Lemma 2.2.

The division of \(P_q(X^q)\) by monic \(P\) has integral quotient and zero remainder by evaluation at \(\alpha\).
The additive map \(f(Y)\mapsto X^bf(X^q)\) on the quotients is therefore well defined.
Over \(\mathbb Q\) it identifies the fields and multiplies by \(\alpha^b\ne0\).
The integral matrix \(A_b\) has full rank, so \(A_b^{\mathsf T}\) has a real inverse on lifts and maps the torus onto itself, preserving Haar probability by translation invariance.
Unimodularity is unnecessary.
The column identity gives the same \(q\)-th moment \(Z_n(P_q,qt)\) for every residue factor.
Taking the product of the \(q\)-th roots of these moments in Hölder gives \(Z_{qn}(P,t)\le Z_n(P_q,qt)\), with equality for \(q=1\).
Division by \(qn\) and passage to the limit at fixed \(P,q,t\) precede any variation of \(q\).

At \(t=\mu\), \(0\le p_P(\mu)/\mu\le p_{P_q}(\rho)/\rho\).
For \(\Psi=t-p_P(t)\), nonnegative costs and log convexity of \(e^{-nt}Z_n\) give monotonicity and concavity after taking negative logarithms per site and limits.
The chord on \([0,\mu]\) and monotonicity thereafter give
\[
 t-n^{-1}\log Z_n(P,t)\ \ge\ \Psi(P,t)
 \ge\big(1-p_P(\mu)/\mu\big)\min(t,\mu).
\]
The limiting ratio attains its infimum at \(\mu\), and the finite bound includes \(t=0\).
Strict positivity of \(\log I_0(u)\) for \(u>0\) follows from the series.
Convexity by Hölder and the zero value at \(u=0\) make \(\log I_0(u)/u\) nondecreasing, excluding \(p_{P_q}(\rho)/\rho\to0\) on any subsequence bounded away from zero in \(\rho\).
This comparison uses all exterior roots and full degree, independently of (1).

### From the original energy to the powered cells

An arc of length \(2/L\) contains at most \(b_0=1+2/\delta\) original angles for large \(L\), including arcs crossing zero.
Fixing a discarded index in one position leaves two free indices and at most \(b_0\) choices for the last.
At most \(\eta s/\gamma_-\) indices are lost, so the stated \(\eta\) leaves at least \(\kappa s^3/2\) ordered quadruples even with repetitions.
Rounding changes each angle by at most \(1/(2N)\) and is injective by \(1/N<\delta/L\).
There are at most \(2\lfloor N/L+2\rfloor+1=O_\delta(1)\) offsets.
For each, the correlation of the representation counts is bounded by the zero-offset value by Cauchy–Schwarz.
Thus the exact energy is \(\gg s^3\) and at most \(|S|^3\).

For \(t=|S|\) the omitted sums cost at most \(\alpha t\sum m=\alpha t^3\).
The remaining energy and \(m\le t\) give at least \(\alpha t^2\) edges with at most \(t/\alpha\) sums.
Summing common-neighbor probabilities over ordered bad pairs gives the stated upper expectation, while the mean degree gives the lower second moment.
The chosen \(V\) has \(|V|\ge\alpha t/\sqrt2\) and \(b(V)\le|V|^2/50\).
Pruning costs at most \(4|V|/50\).
Each surviving pair admits at least \((|V|/2)(\alpha^2t/100)^2\) walks, allowing repeated vertices.
The alternating sum recovers the endpoint difference.
For one fixed pair per difference the first endpoint and successive subtractions then recover the walk.
Consequently \(|A-A|\ll(t/\alpha)^4/(\alpha^5t^3)\ll t\), also in a composite cyclic group.

For the minimizing \(X\subset -A\), the overlap \(X_0+c\) contributes \(X_0+A+c\) already covered.
Its size is at least \(D|X_0|\), including zero for empty overlap.
Thus each increase after adding \(A\) is at most \(D\) times the increase before addition.
Using \(C=A\) and \(C=2A\) successively gives \(|3A|\le |X+3A|\le D^3|X|\ll s\).
This checks the additional iteration beyond the doubling conclusion reviewed in R1516.

Since \(N/L\) is bounded above and below, \(\tau=q/N\asymp\rho/s\), \(h=M\tau\le s\tau\), and \(hr=s\tau\asymp\rho\).
The maximizing integer exists even for a singleton.
If \(M<|A|\), a cell of length \(1/J\le h\) containing more than \(M\) indices would also fit in an arc of length \((M+1)\tau\).
For \(M=|A|\) the cap holds automatically.
For each distinct sum of occupied cells choose just one translate \(a+b+U\).
It has \(M\) distinct elements in the original group.
Its image lies in the indicated arc of length \(h+2/J\), and the starting points for different sums are spaced by at least \(1/J\).
Since \(Jh\le1+h\), any image point belongs to at most four such arcs for \(h<1\).
Counting original elements therefore gives \(M|\mathcal J+\mathcal J|\le4|3A|\), including a full collapse of images.
Finally \(t_i/\tau=\gamma_iN/L\) and the true angular error is at most \(q/(2N)+1/(2J)\le h\).
These estimates require no separation at the new scale.

### The squared norm and the coefficient error

Substituting \(z_i e(\phi_i)=\overline{\beta_i^{-q}}\) as the zero in C296 (2) gives the displayed \(b_i\).
In \(1-R_jB_j\) the leading terms of the two products cancel since both leading coefficients equal \(\prod_{i\in I_j}(-z_i e(-\phi_i))\).
The denominator has simple zeros by distinctness of the powered points, so partial fractions give precisely the allowed complex modes, with no polynomial remainder at lag zero.
Only the form of C296 (5) is adapted.
No projection limit or uniform bound on the residues is needed.

The cap gives \(T_j\ll h\), so \(w_j\asymp T_j\), \(W\asymp |A|\tau\asymp\rho\) and \(\max p_j\ll M/s=1/r\).
On the boundary \(\Re(1-R_jB_j)=1-R_j+R_j|1-B_j|^2/2\).
For \(d_j>2h\), the sine bound in the denominator gives \(|1-b_i|\ll t_i/d_j\), and telescoping factors of unit modulus gives \(|1-B_j|\ll h/d_j\).
Nearer centers contribute at most \(2\) each to the absolute difference.
Spacing \(1/J\ge h/(1+h)\) bounds the number per distance interval of length \(h\) on either side, so the squares sum uniformly by \(\sum k^{-2}<\infty\).
Together with \(\sum(1-R_j)\le W\) this gives \(0\le\Re F\ll1\) and mean \(W\).
Because \(f_0=W\) is real and the nonzero frequencies of \(\Re F\) occur in conjugate pairs with half amplitude,
\[
 W^2+\tfrac12\sum_{n\ge1}|f_n|^2=\int(\Re F)^2\ll W.
\]
Analyticity on a neighborhood of the closed disk for each finite list suffices for this calculation.

For \(1\le n\le H\), the single nonconstant factor has positive sign after subtraction.
Its radial multiplier uses \(z_i^{-1}-z_i=2t_i+O(t_i^3)\) and \(|1-z_i^{n-1}|\le nt_i\).
The phase error is at most \(2\pi nh\).
Together with \(R_j^2=1+O(T_j)\) and \(w_j=2T_j+O(T_j^2)\), the summed error per cell is \(O(nh w_j)\).
For \(k\) distinct factors the positive compositions contribute \(\binom{n-1}{k-1}\), and the sum of products is bounded by \((CT_j)^k\).
The terms with \(k\ge2\) thus cost at most \(CT_j((1+CT_j)^{n-1}-1)\ll nT_j^2\).
Indeed \(nT_j\le C'nh\le C'\epsilon<C'/2\), so the exponential bound is uniform in \(\epsilon\).
Summing and dividing by \(W\) gives (9), with equality of the two compared quantities at zero.

### Initial lags and real vectors

The convolution \(g=p*p\) is nonnegative with mass one and support of size \(O(r)\), hence \(\sum g_k^2\gg1/r\).
For \(R=H+1\), counting pairs of indices in \([0,H]\) with difference \(n\) gives the multiplier \(1-|n|/R\) for \(|n|\le H\).
All the resulting terms \(g_kg_l K_R((k-l)/J)\) are nonnegative, and the diagonal has weight \(H+1\).
Since \(|S_n|\) is even and the weights are at most one, the nonnegative lags give an unweighted fourth sum at least \((H+1)\sum g_k^2/2\gg\epsilon/(hr)\).
Since \(H<J\), orthogonality over one period gives the upper second moment \(J\sum p_j^2\ll1/(hr)\).
These are the two bounds in (10), with constants independent of \(\epsilon\).

The threshold has \(\lambda^2=c_1\epsilon/(2C_1)\), so a fixed sufficiently small \(\epsilon\) makes \(C_0\epsilon\le\lambda/2\) and \(\lambda\le1\).
The discarded fourth moment is at most \(\lambda^2 C_1/(hr)\), half the guaranteed lower bound.
On \(B\), \(\lambda\le |S_n|\le1\) gives the upper cardinality bound from the second moment and the lower one from the retained fourth moment.
Thus \(|B|\asymp1/\rho\) and (9) gives \(|f_n|\ge\lambda W/2\) there.
The squared mass on \(B\) is \(\gg W^2/\rho\gg W\), a fixed fraction of the full squared norm by (8).
All constants can be fixed using only the four parameters in (1).

Extending coefficients by zero to \(I\) makes conjugation of the sequence act by \(\omega_i\mapsto\overline{\omega_{\bar i}}\).
Both coefficient formulas for the real and imaginary parts therefore satisfy the required symmetry, including at real roots, even if the rounded set breaks symmetry.
The parts split both the squared norm and the mass on \(B\) additively.
The complex fraction is therefore a weighted average of the fractions for the nonzero parts.
Since \(W>0\), some nonzero part attains or exceeds that fraction.
After normalization Cauchy–Schwarz gives \(\sum |a_n|^4/\rho\ge c^2/(\rho |B|)\ge c^2/K\).
For a single real base the normalized geometric sequence gives \(\sum |a_n|^4/\rho=\tanh(\rho)/\rho\), consistent with this boundary case.

### Calibration, source evidence and limits

For the odd list the nearest wrap gap is \(1/s-(s-1)\xi/s\).
A modular equality of index sums has ordinary difference \(0\) or \(\pm s\), hence error at most \(\xi\le1/L\) for large \(s\), with one fourth index for each ordered triple.
Powering gives angles \(\xi a\bmod1\), distinct by irrationality.
The radial data give \(\mu=s^{-2}\) and \(\rho=s^{-1}\).
Since \(s\mid N=10s^3\) and \(\xi/2<1/(2N)\) eventually, the rounded set is the subgroup represented by \(a/s\).
All its images vanish, so \(M=s,\ h=1/(10s)\) and \(S_n=1\).
Equation (9) then gives coefficients comparable to \(W\asymp\rho\) on the entire indicated interval.
This is a calibration with exterior data only.

I found the indicated source evidence sufficient for the uses here.
I checked the Fekete sign convention and the finite Fejér formula against the two U passages.
The Lipschitz rate questioned in Tao10 is unused.
The graph and translate arguments are complete locally.
I checked the attributions in C147 v208 and [R1516](Yin_R_G1516_v1.md#attribution) to [Tao08 v3, Lemma 5.1 and proof of Theorem 5.2, pp. 13–16](../../literature/pdf/Tao08--arxiv-v3.pdf#page=13) and [Pet12 v3, Proposition 2.1, pp. 5–6](https://arxiv.org/pdf/1101.3507v3#page=5).
I did not re-audit the external originals or take the earlier findings as coverage of the powered construction.

For bounded exterior count, v90 Theorem 1 already gives the transition without these tests.
For unbounded count the proof leaves open whether shrinking strict records meet (1).
The comparison transfers small pressure if available, and failure of the tests does not rule out such pressure.
Neither a degree-independent positive gap nor arbitrarily small positive total logarithmic measures on nonzero integer polynomials follow from this argument.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C933 v109 statement](../../claims/Yin_C_G0933_v109.md#statement) | Entire fixed statement, (1)–(2), conjugation, distinct powers, uniform constants, depth selection and both test failures. |
| [Finding](#finding) | [Pressure](../../claims/Yin_C_G0933_v109.md#pressure) | Polynomial hypotheses, strict records, limits, integral maps, (3), sharp conditional transition, finite lengths and necessity of shrinking powered measure. |
| [Finding](#finding) | [Energy](../../claims/Yin_C_G0933_v109.md#energy) | Cost of deletions, rounding, exact energy, walk count, minimization and tripling in (4). |
| [Finding](#finding) | [Cells](../../claims/Yin_C_G0933_v109.md#cells) | Maximal occupancy, scale changes, counting before projection, overlap and powered errors in (5)–(6). |
| [Finding](#finding) | [Blaschke factors](../../claims/Yin_C_G0933_v109.md#blaschke) | Pole locations, proper fractions, weights, boundary real part, summable tails and (7)–(8). |
| [Finding](#finding) | [Coefficients](../../claims/Yin_C_G0933_v109.md#coefficients) | Sign, radial and angular errors, all higher terms and uniformity of (9). |
| [Finding](#finding) | [Lags](../../claims/Yin_C_G0933_v109.md#lags) | Finite kernel, (10), threshold choice, cardinality, real selection and the normalized fourth moment. |
| [Finding](#finding) | [Calibration](../../claims/Yin_C_G0933_v109.md#calibration) | Odd lists, counts, separation, distinct powers, rounding, one cell and coefficient scale. |
| [Finding](#finding) | [Scope](../../claims/Yin_C_G0933_v109.md#scope) | Separation of list and polynomial assertions, bounded exterior count and limits for strict records and the unrestricted gap. |
| [Finding](#finding) | [C933 v108 statement](../../claims/Yin_C_G0933_v108.md#statement) | Theorem 1 condition (1), full measure in the denominator and separate selected-depth hypothesis. |
| [Finding](#finding) | [C933 v108 angle count](../../claims/Yin_C_G0933_v108.md#energy) | Theorem 2 original depths, separation, ordered quadruples and repetitions, without applying its equivalence at powered angles. |
| [Finding](#finding) | [C933 v107 statement](../../claims/Yin_C_G0933_v107.md#statement) | Ascending columns, Haar probability, cosine integral, pressure and length limit. |
| [Finding](#finding) | [C933 v107 distribution](../../claims/Yin_C_G0933_v107.md#distribution) | Real space for distinct bases, nonnegative lags, fixed size constant in (1) and separate condition (2). |
| [Finding](#finding) | [C933 v107 comparison](../../claims/Yin_C_G0933_v107.md#comparison) | One-site integral and constant coefficient series only. |
| [Finding](#finding) | [C933 v35 records](../../claims/Yin_C_G0933_v35.md#records) | Strict minima (9), integrality, irreducibility, norm descent and degree preservation for every positive power. |
| [Finding](#finding) | [C933 v90 elementary bounds](../../claims/Yin_C_G0933_v90.md#elementary) | Removing the exponential normalization, concatenation, sign of the limit and chord argument. |
| [Finding](#finding) | [C933 v90 statement](../../claims/Yin_C_G0933_v90.md#statement) | Theorem 1 for bounded exterior multiplicity as a scope comparison only. |
| [Finding](#finding) | [C147 v208 energy](../../claims/Yin_C_G0147_v208.md#energy) | Popular sums, good pairs, walks and the translate argument through (3), checked in the cyclic group and iterated once more. |
| [Finding](#finding) | [C296 v1 factors](../../claims/Yin_C_G0296_v1.md#endpoint-row-hardy-closure) | Normalization (2) with the conjugated inverse powered point as zero. |
| [Finding](#finding) | [C296 v1 function](../../claims/Yin_C_G0296_v1.md#strong-endpoint-coefficient-limit) | Form of (5) in separate cells only. |
| [Finding](#finding) | [C933 v101 kernel](../../claims/Yin_C_G0933_v101.md#limit) | Normalization of the finite square with length \(H+1\). |
| [Finding](#finding) | [DGB16 U001](../literature/DGB16/Yin_U001.md#entropy-trajectory) | Published edition, Lemma 2.2, subadditive infimum convention and its sign reversal. |
| [Finding](#finding) | [Tao10 U001](../literature/Tao10/Yin_U001.md#fejer-rate) | Author's HTML, proof of Proposition 9, one-dimensional kernel and triangular weights, excluding the disputed rate. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | Earlier review relationship and binding to v35 records. |
| [Finding](#finding) | [R1890 norm check](Yin_R_G1890_v1.md#records-and-the-variable-rank) | Counting embeddings and the strict lower-degree contradiction, excluding variable-rank estimates. |
| [Finding](#finding) | [R1516](Yin_R_G1516_v1.md#finding) | Earlier review relationship and binding to v208 extraction. |
| [Finding](#finding) | [R1516 graph check](Yin_R_G1516_v1.md#energy-and-doubling) | Ordered pairs, pruning constants, difference injection and overlap argument. |
| [Finding](#finding) | [R1516 attribution](Yin_R_G1516_v1.md#attribution) | Tao08 v3, pp. 13–16 and Pet12 v3, pp. 5–6 for the two locally proved steps. |
| [Finding](#finding) | [R2039](Yin_R_G2039_v1.md#finding) | v90 Theorem 1 scope, normalization, block limit, finite lower estimate and fixed exterior bound. |
| [Finding](#finding) | [R2122](Yin_R_G2122_v1.md#finding) | v107 bindings for the two conditions, pressure normalization, critical field and one-site integral. |
| [Finding](#finding) | [R2123](Yin_R_G2123_v1.md#finding) | v108 statement and angular hypotheses, distinction between test failure and the pressure conclusion. |
| [Finding](#finding) | [G0001 contract](../../tasks/Yin_T_G0001_v1.md#contract) | Original domain, natural logarithm and alternatives for scope comparison only. |
