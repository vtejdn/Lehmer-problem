---
author: Yin
---

# Weighted quadratic cost after a power substitution

<a id="finding"></a>
## Independent review of C986 v32

At 2026-12-29T21:06 UTC I found the full statement and proof of [C986 v32](../../claims/Yin_C_G0986_v32.md#statement) supported, including (1)–(8), the strict record consequence and the limits on comparing costs.
Sheng Yin is the human record author.
I was an isolated Codex reviewer with no role in developing the argument.
I checked the unassessed file with SHA-256 digest `0D61BE636B1803863615EBADB57399974907B2020A3D8438BA06BFFDE2DBF871`.
I formed and reported my first findings from that text before consulting the cited inputs, earlier decisions, review findings or research context.

### The common weight and the contribution of one section

Powering preserves probability arclength, so all denominators have the same total logarithmic measure.
If that measure were zero, the root formula and Kronecker's theorem would force every nonzero root of \(P\) to be torsion.
Every nonzero pole of a section is nontorsion, and if all sections were Laurent polynomials the original quotient would be one as well.

Measurable inverse branches give the fiber averages, and a null change in \(w\) affects only a null set of fibers.
Only finitely many fibers meet a pole or consist entirely of zeros since \(Y\ne0\).
Orthogonality gives a denominator of \(h\sum_j|S_{h,j}|^2\) in \(W_h\), and Cauchy–Schwarz bounds each numerator coefficient by \(N_h\sum_j|S_{h,j}|^2\).
Convexity bounds the loss by the corresponding weighted mean of the individual losses.
Their nonnegativity permits using the coefficient bound \(N_h/h\) separately, giving \(\Delta_h\le N_h\delta\).
Integration of the nonnegative fiber sums proves the energy identity even at infinite energy.

For (5), the mean logarithm of \(W|U|^2\) is \(2m(G)-2\mu-\Delta\), so Jensen gives the first bound and \(R>0\).
In the finite case the determinant-one scaling with \(t=\sqrt R\) gives \(e^{2H}\le2e^{2\mu+\Delta}\sqrt R\).
A nontorsion pole ensures a nonconstant quotient, and clearing Laurent powers together preserves the height and all orders away from zero.
Taking one copy of each nonempty class of nontorsion poles grouped by order in C147 v310 gives exactly the squarefree product in the proof, even with repeated or canceled factors.
This primitive product divides the shifted denominator over the integers and has measure at most \(\mu\).
Thus \(H\ge0\) and \(\mu\gg(1+H)^3e^{-24H}\).
It follows that \(\log(2+1/\mu)\ll1+H\), so the inverse twelfth power of the latter lower bound gives \(L(\mu)\ll e^{2H}\).
Squaring the comparison proves the second bound with an absolute constant.

### Which sections can use the stronger estimate?

Summing (5) with the same \(W_h\) gives (6) since \(2\mu\le1\).
For odd \(r/h\) and dyadic \(q\), equality of two \(q\)-th powers first gives equality after raising the roots to \(r/h\) by injectivity on the roots of \(P\).
The quotient of the roots then has order dividing \(\gcd(q,r/h)=1\).
This ensures a unique highest pole in its fiber for every remaining pole, without any simplicity or coprimality assumption.
Under the loss condition in (2) the chosen \(q\) is at least two, exceeds \(1/(2(\mu+N_h\delta))\), and satisfies \(q\mu,q\Delta_h\le1\).
With \(p=2\) and correction zero, C986 v31 contributes at least a constant times \(\lceil q/2\rceil L(\mu)^2e^{-2}\) per such section.
This proves (2), and \(N_r=b,\ A_r\ge1\) give (3) in its small loss range.
In the other range (5) applied directly to \(Y\) suffices because \(1/(\mu+b\delta)<2\).

Write \(x=\mu+\delta\).
At the first crossing of \(1/(2x)\), doubling the modulus at most doubles the number of occupied residues.
Thus \(1/(2x)\le N_h\le1/x\), also for a crossing at \(h=1\) when \(x=1/2\).
Then \(N_h\delta\le1\) and \(A_h\ge\kappa N_h\), so (6) gives (1).
Without a crossing, \(\mu+N_g\delta\le N_g x<1/2\) and \(A_g\ge\kappa N_g\) give (1) by (2), including \(g=1\).
An interval of \(r\deg P\) integers gives section width at most \((r/h)\deg P-1\).
Additivity of width excludes a Laurent multiple of the denominator, so every occupied class counts toward \(A_h\).
For shrinking strict records, the relative norm descent in C933 v35 excludes a degree drop for any positive power, making all the required maps injective simultaneously.
In the proper case \(\delta=O(\mu)\) therefore gives \(E\gg\mu^{-7/6}\sqrt{\log(1/\mu)}\) uniformly in \(r\), with the constant allowed to depend on the bound for \(\delta/\mu\).

### Comparison with every final section

For \(m(P)<\log 2\) the endpoint coefficients are units and all root moduli are strictly below two.
If all roots were negative real numbers, their distances to \(-1\) would give \(0<|P(-1)|<1\).
For the example the numerator has only torsion zeros and hence no common root with the denominator.
The first loss tends to zero uniformly in \(r\) by Haar invariance and domination by \(2\log^+(1/|P|)\) in the powered variable.
The second costs \(O(a)\), and \(|1-z^r|\le2\) gives the majorant \(16K\min(a^{-4},|1-z|^{-4})\) of integral \(O(Ka^{-3})\).
Thus one choice of \(K,a\) for each \(P,\eta\) suffices for (7) for all \(r\).
For \(P(y)=y^2-3y+1\) one has \(|P(e^{it})|=3-2\cos t\ge1\).

The two triangular coefficients of \(D_r^2\) sum to \(r\), including the zero second coefficient at \(j=r-1\).
Each interval attached to the component of \([0,1]\) extends it by at most \(d\) and contains the full support of its translate of \(P\).
Evaluation at \(\alpha\) kills all these translates, leaving \(r\) times a point of the segment from \(1\) to \(\alpha\), uniformly separated from zero.
The sum of \(|\alpha|^k\) over \(-sd\le k\le1+sd\) is finite and depends only on \(P,s\), giving the asserted coefficient bound even for \(s=0\) or \(r=1\).
For \(n\ge2\) nonzero terms the measurable-set estimate with imaginary frequencies gives normalized sublevel probability at most \(A e^{-u/(n-1)}\).
Its integral is at most \(A(n-1)\), while one term has zero normalized loss.
Since each coefficient is bounded by the circle maximum and \(n\le2+s(d+1)\), this proves \(m(N)\ge\log r-O_{P,s}(1)\).
Jensen then gives (8) from \(\exp(2m(N)-2m(P)-B)\) for all complex corrections of this sparsity and every finite \(B\), including infinite weighted energy.
For fixed \(P,s\) and bounded loss even the cheapest corrected section costs at least a constant times \(r^2\) while (7) stays bounded.
It gives no contradiction to (1) and requires no shrinking sequence.

### Evidence and limits

I found no unresolved direct mathematical or source input.
I matched the selected proved decisions and the independent findings below to the cited versions and used the recorded source inspections at their stated scopes.
I did not reread the external originals, recheck every transitive proof, verify the private history of the assignment or assess Task completion.
The argument neither supplies shrinking strict records nor resolves the unrestricted gap.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Question](../../claims/Yin_C_G0986_v32.md#origin) | Power substitution, comparison with the original denominator and the cost of taking all sections. |
| [Finding](#finding) | [Bounds](../../claims/Yin_C_G0986_v32.md#statement) | All assumptions and quantifiers in (1)–(3), the support condition, proper fractions and shrinking strict records. |
| [Finding](#finding) | [Fiber weight](../../claims/Yin_C_G0986_v32.md#weight) | Measurability, exceptional sets, coefficient bound and (4) for finite or infinite energy. |
| [Finding](#finding) | [Individual cost](../../claims/Yin_C_G0986_v32.md#individual) | Both bounds of (5), scaling of the joint height, pole classes and logarithmic factor. |
| [Finding](#finding) | [Splitting](../../claims/Yin_C_G0986_v32.md#splitting) | Equation (6), odd remaining exponent, both loss ranges, first crossing and width. |
| [Finding](#finding) | [Example](../../claims/Yin_C_G0986_v32.md#example) | Root condition, coprimality, both weights and (7)–(8) uniformly in all stated parameters. |
| [Finding](#finding) | [Two sections](../../claims/Yin_C_G0986_v31.md#statement) | Equation (1) with exponent two, zero correction and a unique pole of highest order, and the original record scale. |
| [Finding](#finding) | [Moments](../../claims/Yin_C_G0986_v31.md#moments) | Fiber orthogonality and weighted Jensen comparison after scaling. |
| [Finding](#finding) | [Joint height](../../claims/Yin_C_G0147_v293.md#upper) | Nonnegativity for nonconstant quotients under determinant-one changes. |
| [Finding](#finding) | [Pole classes](../../claims/Yin_C_G0147_v304.md#models) | Primitive simple factors grouped by actual order at nonzero nontorsion poles. |
| [Finding](#finding) | [Pole estimate](../../claims/Yin_C_G0147_v310.md#poles) | Product of all nonempty classes with exponent one at denominator measure at most one. |
| [Finding](#finding) | [Strict records](../../claims/Yin_C_G0933_v35.md#records) | Definition (9), irreducibility, absence of zero and torsion roots and degree preservation for every positive power. |
| [Finding](#finding) | [Sparse comparison](../../claims/Yin_C_G0147_v204.md#blocks) | Normalized sublevel estimate only, integrated here to the first moment. |
| [Finding](#finding) | [Den09](../literature/Den09/Yin_U001.md#mahler-measure) | Preprint v1, Section 1, total logarithmic measure, integrability, monomial shifts and the one-variable root formula. |
| [Finding](#finding) | [Kronecker](../literature/MV226/Yin_U001.md#mv226-kronecker-algorithm) | Section 3 of version 1.0, zero logarithmic measure with nonzero constant coefficient. |
| [Finding](#finding) | [Gauss](../literature/Hun74/readme.md#primitive-products) | Lemma III.6.11 for primitive products and divisibility in the shifted integral denominator. |
| [Finding](#finding) | [Turán–Nazarov](../literature/BS13/Yin_U001.md#bs13-u001) | Bownik and Speegle, Theorem 2.1, printed page 556, measurable subsets of the full period with purely imaginary frequencies. |
| [Finding](#finding) | [S64](../../strategies/Yin_S_G0064.md#sections) | Attribution of the test with rotated poles only. |
| [Finding](#finding) | [Individual continuation](../../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) | Context of the named continuation only. |
| [Finding](#finding) | [Original question](../../tasks/Yin_T_G0002_v1.md#contract) | Total measure convention and scope of the unrestricted gap question only. |
| [Finding](#finding) | [R2751](Yin_R_G2751_v1.md#finding) | Coverage of C986 v31 for the weighted bound, the pole condition and fiber calculations. |
| [Finding](#finding) | [R2523](Yin_R_G2523_v1.md#finding) | Coverage of the nonnegative joint height in C147 v293. |
| [Finding](#finding) | [R2547](Yin_R_G2547_v1.md#finding) | Coverage of grouping by actual pole orders in C147 v304. |
| [Finding](#finding) | [R2554](Yin_R_G2554_v1.md#finding) | Coverage of the sharpened bound for nonconstant pole products in C147 v310. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | Coverage of strict record descent in C933 v35. |
| [Finding](#finding) | [R2531](Yin_R_G2531_v1.md#finding) | Coverage of the normalized sparse estimate in C147 v204. |
