---
author: Yin
---

# Independent review of the finite residue class test in C933 v209

<a id="finding"></a>
## Independent finding on the complete finite test

At 2026-12-28T13:31 UTC I found no mathematical gap in the [finite test](../../claims/Yin_C_G0933_v209.md#origin), including the exact order comparison, the dense interval case and the necessary condition (7).
This finding covers the entire working proof at SHA-256 `3CABD23143F5271E8C1B978DCC3DE6D21A65708A088B989556494AC8D8FB64EB`.
Sheng Yin is the record author.
I was the isolated reviewing agent and took no part in development.
I formed and reported my initial findings from the candidate and the relevant mathematical sections of its direct Claim inputs before consulting their assessments, prior reviews, source evidence or the cited strategy comparisons.
I received no development dialogue or author defense.
The conclusion assumes (1) and concerns an intermediate obstruction only.
It establishes neither the existence of the circle data nor a uniform upper construction on shrinking records.

### The circle and its powers

A strict decrease below the constant competitor forces degree \(d\), unit extreme coefficients and irreducibility by additivity.
Smyth's strict threshold applies eventually, and the absence of roots at \(1,-1\) gives \(d\) even and at least two.
A proper power subfield would give a lower degree unit by the relative norm.
Conjugates over each embedding of that subfield have equal absolute values, so the norm's total logarithmic measure is \(\mu\) divided by the positive multiplicity of the norm images.
This contradicts strict minimality even at equality with \(\mu\).

In v183 (10) the substitution \(v=u-\mu\) removes the constant shift, and for real \(u\) the positive frequency term equals \(2\langle u,Du\rangle\).
Thus the infimum in v209 is at least half the one in v183, which dominates \(\gamma_{2d}\) up to an absolute factor by (11).
I checked the common shift determinant normalization and the deduction of \(\gamma_{2d}\gg k\) from v181 (7) using its prediction increment between zero and \(\gamma_{2d}\) and even \(k\sim(2/\mu)^{1/3}\).
I relied on R2307 for the approximation estimate and R2306 for the premise (7) left conditional by R2307.
The current mathematical prefixes of v183 and v181, of lengths 19578 and 24016 bytes respectively, reproduce those reviews' digests.
It follows that \(B\ge E+\delta\gg\mu^{-1/3}\) for the stated majorants, so a bounded approximation cost on a subsequence of every shrinking sequence would suffice for the gap.

Power degree preservation makes the \(d\) powered roots distinct, and the power map is unramified at each nonzero root.
The monic quotient in (2) therefore has order zero at \(P\) and span \((q-1)d\).
The product of the rotated factors differs from the quotient by a phase of modulus one, so their log moduli agree.
The sum of the \(q\) translates of \(h\) has mean \(qA\) and pairs with \(Dh\) to give \(E_q\) by projection.
Indeed \(\widehat p(j)=-2|j|\widehat h(j)/d\) off zero, giving exactly the two expressions for \(E_q\).
Removing one translate and using \(p\ge0\) gives \(-(q-1)A\le(q-1)A-2(E_q-E)\), with the sign required in (2).

### Order and weighted norm

The \(ab\) distinct coefficients leave a nonzero rational kernel whenever \(dv<ab\), including \(v=0\).
For \(l\) occupied rows the top coefficient of the Euler determinant contains the ordinary Vandermonde on distinct highest exponents.
After the monomial is removed the degree in \(z^q\) is at most \(l(b-1)\).
Replacing one column by the sum preserves the determinant and loses at most \(l-1\) in order at a root of \(P\).
The power map preserves that order locally, and integrality propagates it to every root of \(P_q\).
Thus \(d\max(0,v-l+1)\le l(b-1)\), which gives the unrounded bound for \(l\le a\) without a fixed-\(q\) limit.

For each bounded real even \(V\), positivity of the weight and independence of the monomials make \(T\) positive definite, and evenness makes it real.
For a cube of radius \((1+\epsilon)(\det T)^{1/(2M)}\), its half-scale copy has volume \((1+\epsilon)^M\) times the covolume.
Only finitely many lattice vectors can occur for \(0<\epsilon\le1\), so the closed limiting cube contains a nonzero one.
Its Euclidean norm gives the factor \(\sqrt M\), also for \(M=1\).
For either \(X=|Ge^V|^2\) or \(X=K\), integrating \(\log t\le t-1\) with \(t=X/(p\int X)\) against \(p\) on \(\{p>0\}\) gives \(\int p\log X\le\log\int X+H(p)\).
Zeros of the polynomial cause only integrable logarithms, and \(p\log p\) is bounded with the zero convention.
Using \(\operatorname{span}(G)\le w\) and \(\operatorname{ord}_P G\le v_*\) in (1) gives (4).

### Sampling and determinant cost

For each coprime progression step the power \(z^{s_0}\) orders the preimages on a regular \(q\)-gon.
One can start at the least argument in a fixed half-open interval and use half-open quantile cells.
On almost every fiber with \(p_q>0\), (5) gives \(\pi_*\le1/a\), so the equally spaced levels select distinct points almost surely, including at the threshold.
Summing the \(a\) translated uniform laws gives expectation \(a\pi_z\) at each atom.
Averaging against \(p_q\) cancels the normalizing denominator and gives \(a p\,d\nu\) per base.
The independent bases are distinct almost surely since their law has bounded density.

Across \(m\) forward grid steps a quantile interval of length \(l/a\) meets at most \(m+1\) cells, also across the chosen cut.
Thus \(m\ge\max(1,l/(a\pi_*)-1)\ge l/(2a\pi_*)\).
Reversing the direction and using \(2\sin(\pi m/q)\ge4\min(m,q-m)/q\) gives the claimed chord bound.
Reducing exponents modulo \(q\) contributes column phases, and the common starting exponent contributes row phases.
The local squared Vandermonde counts each ordered pair once in its logarithm.
The decreasing logarithm sum costs at most \(a\) per starting point by integration.
Averaging the remaining \(\log p_q\) term gives nonnegative entropy, so the total loss is at most \(a^2+a(a-1)\log(R+1)\le2a(a-1)C_R\) for \(a\ge2\).
For \(a=1\) the local modulus is one.

The two stages of evaluation give \(a\) base Vandermondes and one local determinant per base up to permutations.
The expansion of \(\log|1-rz|\) has coefficients \(-r^{|n|}/(2|n|)\) off zero and mean zero for \(0<r<1\).
Square summability gives the boundary series in \(L^2\) as \(r\uparrow1\), identified by pointwise convergence off \(1\).
The pair density is bounded and \(\widehat{p_q}(n)=\widehat p(qn)\), so integration yields \(-\sum_{n>0}|\widehat p(qn)|^2/n=-2E_q/d\).
After division by \(2ab\), the \(2a\binom b2\) pair terms cost \((b-1)E_q/d\), including zero for \(b=1\).
The normalized rows have squared norms \(K\) of integral \(\operatorname{tr}(T^{-1}T)=M\).
Their squared determinant equals \(e^{2\sum V}|\det Z|^2/\det T\).
Orthogonalization bounds this by the product of the squared row norms, and the expected counting measure and entropy estimate now give (6).

### Comparisons and limits

Subtracting (6) from the Wronskian bound replaces the width term by \(((b-1)(qA-E_q)+(\max J-\min J)A)/d\).
Since \(qA-E_q\ge A-E\) by (2), the difference is at least the right side of (7).
It is nonnegative when \(B\ge C_R\) since \(B\ge2E\).
For \(b\ge d+1\) set \(x=(b-1)/d\ge1\).
When \(a\ge2\) the lower bound in (3) is at least \(\lfloor ax\rfloor\ge\max(a-1,x)\), so \(Bv_*/2\) dominates each of \(xE\) and \((a-1)C_R\) if \(B\ge2C_R\).
For \(a=1\) the estimate \(2\lfloor x\rfloor\ge x\) gives \(Bv_*\ge xE\).

After translating the interval to start at zero, the sparse predecessors form a subset of the full predecessors.
The full squared distances decrease by shift invariance, so each block's first \(a\) log distances average at least the full block average.
Applying the same determinant calculation to \(qb\) independent points of density \(p\) gives the energy term \((qb-1)E/d\) and adds exactly \(\log(q/a)/2\) to \(L(p)\).
For \(2\le a\le q\le2a\), the displayed surplus in v209 is at least \(a-1-(2a-1)/4\ge(a-1)/4\).
With \(B\ge2\) this covers the logarithmic difference even at \(a=2,q=4,d=2\), without (5).

For progression sections let \(m_y\) be the largest density on the fiber and \(c_y=q p_q(y)/a\).
The least mixing coefficient is zero if \(m_y\le c_y\) and otherwise equals \((m_y-c_y)/(m_y-p_q(y))\in(0,1]\).
This preserves the mean on every fiber and the bound \(R+1\), decreases entropy weakly by convexity and leaves \(E_q\) unchanged.
The sampling proof for the mixture needs no new inequality (1).
Subtracting its (6) from a proposed strict improvement over the Wronskian test gives (7) using (2) for the original density.
Only \(p_q(y)<a(R+1)/q\) permits nonzero mixing, and fiberwise constant \(V\) gives zero difference.
This is a necessary condition, with no assertion of gain for concentrated densities, other residue sets or methods exploiting the individual vector.

### Source scope

I found the evidence sufficient for the uses above.
In Ringer's Hexagon v1, Lemma I.1.3 motivates (1), Proposition I.2.3 uses different directions for multiplicity and width, and Lemmas I.2.4 and I.2.5 supply the logarithmic comparison.
The proof following Lemma I.2.8 uses the dyadic growth bound to absorb the residual penalty.
Theorem I.1.1 uses Newton dimension at least two, specifically a second direction annihilating the extremal difference.
No rank-one theorem is imported.
I checked the source passages and the cited project comparisons at those interfaces, without auditing the preprint, the full proofs behind accepted inputs or the private development history.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C933 v209, finite test](../../claims/Yin_C_G0933_v209.md#origin) | The construction, its aim and conditional scope. |
| [Finding](#finding) | [C933 v209, circle](../../claims/Yin_C_G0933_v209.md#circle) | Record lower bound, source comparison, hypotheses (1), pushforward and (2). |
| [Finding](#finding) | [C933 v209, rows](../../claims/Yin_C_G0933_v209.md#rows) | Both bounds in (3), the comparisons and (4) for all sections and bounded real even weights. |
| [Finding](#finding) | [C933 v209, obstruction](../../claims/Yin_C_G0933_v209.md#obstruction) | All progression and density hypotheses, sampling, integrability, (6) and both order comparisons. |
| [Finding](#finding) | [C933 v209, dense intervals](../../claims/Yin_C_G0933_v209.md#dense) | Translation, distance averages, full section and constants without (5). |
| [Finding](#finding) | [C933 v209, remaining test](../../claims/Yin_C_G0933_v209.md#test) | Minimal mixing, entropy, strict (7), contributing fibers and remaining questions. |
| [Finding](#finding) | [C933 v178](../../claims/Yin_C_G0933_v178.md#statement) | Total measure, degree and distinct powers. |
| [Finding](#finding) | [C933 v35](../../claims/Yin_C_G0933_v35.md#records) | Strict records, reduction from the full class, reciprocity and norm descent. |
| [Finding](#finding) | [C933 v183, conventions](../../claims/Yin_C_G0933_v183.md#statement) | Real reciprocal input and shift determinant. |
| [Finding](#finding) | [C933 v183, energy](../../claims/Yin_C_G0933_v183.md#approximation) | Competitors and lower comparison in (10) through (13). |
| [Finding](#finding) | [C933 v183, records](../../claims/Yin_C_G0933_v183.md#records) | Determinant lower bound preceding (16). |
| [Finding](#finding) | [C933 v181, hypotheses](../../claims/Yin_C_G0933_v181.md#statement) | Common determinant, increment, powers and parameter in (7). |
| [Finding](#finding) | [C933 v181, deduction](../../claims/Yin_C_G0933_v181.md#linear) | Lower bound at twice the degree. |
| [Finding](#finding) | [C901 v9](../../claims/Yin_C_G0901_v9.md#wronskian) | Euler determinant, highest term and local order under column replacement. |
| [Finding](#finding) | [C345 v902](../../claims/Yin_C_G0345_v902.md#wronskian) | Normalization and cost on exceptional rotations for comparison. |
| [Finding](#finding) | [C147 v234](../../claims/Yin_C_G0147_v234.md#statement) | Integral span of several rows for comparison. |
| [Finding](#finding) | [C147 v228](../../claims/Yin_C_G0147_v228.md#proof) | Strict half cube argument with general covolume and limiting radius. |
| [Finding](#finding) | [C917 v5](../../claims/Yin_C_G0917_v5.md#coefficient) | Boundary logarithm expansion including unit roots. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | Independent coverage of the record reduction in v35. |
| [Finding](#finding) | [R2307](Yin_R_G2307_v1.md#finding) | Independent v183 approximation review and explicit conditional use of v181 (7). |
| [Finding](#finding) | [R2306](Yin_R_G2306_v1.md#finding) | Independent proof coverage of v181 (7) and its consequence. |
| [Finding](#finding) | [R2042](Yin_R_G2042_v1.md#finding) | Earlier cube comparison and source locators. |
| [Finding](#finding) | [Den09](../literature/Den09/Yin_U001.md#mahler-measure) | Haar logarithmic mean and unit circle zeros. |
| [Finding](#finding) | [Smy71](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Printed p. 169, strict threshold in the record reduction. |
| [Finding](#finding) | [Mat96](../literature/Mat96/Yin_U001.md#mat96-normalized-confluent-interface) | Lemma 4, printed p. 417, ordinary Vandermonde at multiplicities one. |
| [Finding](#finding) | [Fuk19](../../literature/pdf/Fuk19.pdf#page=14) | Printed pp. 10–11, Theorems 1.3.1 and 1.3.2 for transformed cubes. |
| [Finding](#finding) | [Nay18](../../literature/pdf/Nay18--1704.05421v2.pdf#page=2) | Theorem 1.1 at singleton blocks of the positive definite row Gram matrix. |
| [Finding](#finding) | [Rin26 edition](../literature/Rin26/readme.md#edition) | Identity and digest of Hexagon 2612.06106v1. |
| [Finding](#finding) | [Rin26, rank](../../literature/pdf/Rin26--hexagon-v1.pdf#page=7) | Pages 7–8, Theorem I.1.1 and the analogy with Lemma I.1.3. |
| [Finding](#finding) | [Rin26, rectangle](../../literature/pdf/Rin26--hexagon-v1.pdf#page=10) | Pages 10–11, Proposition I.2.3 and the second covector. |
| [Finding](#finding) | [Rin26, rotation](../../literature/pdf/Rin26--hexagon-v1.pdf#page=12) | Lemmas I.2.4 and I.2.5 and the normalization of the circle kernel. |
| [Finding](#finding) | [Rin26, penalty](../../literature/pdf/Rin26--hexagon-v1.pdf#page=14) | Lemma I.2.8 and the final absorption argument. |
| [Finding](#finding) | [Individual continuation](../../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) | Context of the cited continuation only. |
| [Finding](#finding) | [Common problem](../../tasks/Yin_T_G0002_v1.md#contract) | Unrestricted class and measure convention only. |
| [Finding](#finding) | [S47](../../strategies/Yin_S_G0047.md#circle) | Directional comparison and sparse section question. |
| [Finding](#finding) | [S34](../../strategies/Yin_S_G0034.md#volumes) | Missing upper estimate for the determinant. |
| [Finding](#finding) | [S37](../../strategies/Yin_S_G0037.md#obstruction) | Limits of a short prediction estimate. |
| [Finding](#finding) | [S22](../../strategies/Yin_S_G0022.md#next-step) | Distinction from the cost of a prescribed multiple. |
