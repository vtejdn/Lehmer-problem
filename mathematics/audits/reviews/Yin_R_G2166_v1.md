---
author: Yin
---

# Independent review of the cost of complex rational approximation in C345 v959

## Finding

I find the entire [proposition and proof](../../claims/Yin_C_G0345_v959.md#statement) mathematically sound at the stated scope, including the simultaneous constants in (2).
I found no unresolved dependency for this result.
This is intermediate evidence for Sheng Yin and makes no Claim or Task decision.

I completed this review at 2026-12-26T12:47 UTC as an isolated Codex reviewer for Yin, with no role in proof development or repair.
I reviewed lines 1–410 of the fixed working candidate `Yin_C_G0345_v959.md`, SHA-256 `5DE04C33F4DB87FC8EFD7DE74620AFBFDFC7DCEB798A4820F4BD2FA12FB62A60`.
I formed my initial findings from the candidate and the mathematical passages of its inputs before consulting their decisions, source inspection records or separate review findings.
The candidate itself mentions R1668.
I checked the line argument directly before reading that finding.
I received no proposer discussion or defense.
The comparisons with earlier findings below concern only the specified interfaces.

### Conductors, irreducibility and powers

Bertrand's postulate applies at \(256N_j\ge256\), whose double is composite.
The two divisor blocks are disjoint, the new prime exceeds every previous divisor, and the ratio at their join exceeds \(256\).
The recursion doubles \(\log N_j\) and adds a number between \(\log256\) and \(\log512\), yielding (4) from \(N_0=1\).
For \(r\ge2\) the multiples of \(p_1\) already give \(N_r-\varphi(N_r)\ge N_r/p_1>2\), and \(\varphi(N_r)\ge p_r-1\ge256N_{r-1}\).
This verifies both strict cutoffs in (6), and the totient product gives even, strictly increasing degrees.

Möbius inversion gives (7) with positive sign since the sum of the exponents is zero.
The binomial factors have integral Taylor expansions even for negative exponents.
Removing the powers of \(1-z\) leaves the positive product \(\prod_{a\mid N_r}a^{\mu_{\rm M}(N_r/a)}\) at one.
Each possible prime divisor \(p\mid N_r\) has exponent \(\sum_{h\mid N_r/p}\mu_{\rm M}(h)=0\) in this product.
Thus \(\Phi_{N_r}(1)=1\).
Inverse pairing and the double factor at one give the claimed reciprocal center, preserved by the middle perturbation.

I checked the general line lemma inside C910 v16 separately from the stronger hypotheses of its opening proposition.
For fixed \(r\), the primitive direction \(-z^{g_r}\) is coprime to \(F_r\) since \(F_r(0)=1\).
With multiplier one, prime three and index \(a\), the valuation minimum in descending coefficients is exactly \(\min(0,-a+g_rx)\) for \(x\ge0\).
The minima add under monic factorization because the least minimizing indices give a unique minimal product term at their sum.
For \(a=1+hg_r\), a slope drop at \(a/g_r\) must be a multiple of \(g_r\) by integrality of the intercepts.
In a factorization into two nonconstant monic rational factors, concavity assigns the entire drop to one factor.
The other factor's minimum is eventually zero and has no drop, so its coefficients are integral at three, and additivity at zero gives integrality away from three.
At fixed \(r\), bounded roots and bounded degree leave finitely many such monic factors.
A factor recurring at two indices would divide both the direction and the center.
This verifies the finite-exception argument even for the repeated root at one, without requiring a uniform threshold in \(r\).

At the primitive angles, reality of \(V_r\) follows by reciprocity and the displayed derivative is nonzero.
Finitely many disjoint monotonicity intervals avoiding \(0,\pi,2\pi\) admit one common small positive level.
On the real axis the even analytic factor \(e^{-(g_r-1)u}\Phi_{N_r}(e^u)\) has value one at zero, giving \(U_r(u)=u^2+O_r(u^4)\) and positive derivative for small \(u>0\).
The two nonzero solutions near zero and the \(\varphi(N_r)\) angular solutions are simple also in the polynomial variable, by the nonvanishing derivatives of the parametrizations.
They exhaust the degree.
Choosing \(h\ge r\) sufficiently large for each \(r\) achieves irreducibility and \(0<\mu_r<1/r\) together, with \(a_r\to\infty\).

For every \(b\ge1\) the image under powering is one Galois orbit with equal fiber sizes.
The unique exterior root has a singleton fiber over its image by modulus.
The image therefore has \(d_r\) elements, so each \(\beta^b\) has degree \(d_r\) and \(\mathbb Q(\beta^b)=\mathbb Q(\beta)\) by inclusion.
This works for all \(b\) after one choice of parameters.
The monic polynomials on the original and powered roots have measures \(\mu_r\) and \(b\mu_r\), respectively.
The scaled middle coefficient is \(-1\bmod 3\), so the reduced denominator is exact and the integral polynomial with leading coefficient \(3^{a_r}\) is primitive.
Its measure is \(a_r\log3+\mu_r\).

### Truncated moments and common harmonics

The real part of the radial logarithm has coefficients \(-t^n/(2n)\) at both signs of frequency \(n>0\).
Square summability and convergence off the singular point identify the \(L^2\) limit, with zero mean and variance \(\frac12\sum n^{-2}=\pi^2/12\).
The numerical estimates need only \(\sum n^{-2}\le7/4\).
In a product of at most four truncated factors, first combine all signed frequencies attached to the same divisor.
If \(b\) is the largest divisor with nonzero combined coefficient, the total absolute coefficient below it is at most \(4\cdot64-1=255\).
The smaller frequencies contribute at most \(255b/256\), insufficient to cancel the term at \(b\).
Thus the constant terms factor over distinct divisors through order four, including repetitions within each divisor.

With \(s=2^k\), orthogonality gives \(1/2\le v\le7/8\), while \(1+\log64<6\) gives \(w\le36v\).
Centering eliminates all fourth-order patterns with a singleton.
The two-pair count is \(6\binom{s}{2}\), so
\[
 \frac{\int S^4}{(sv)^2}=\frac{w}{sv^2}+3(1-1/s)\le3+72/s.
\]
Hölder gives \(\|S\|_1\ge\|S\|_2^3/\|S\|_4^2\ge\sqrt{sv}/2>\sqrt{s}/3\) for \(s\ge1024\).

For the remaining frequencies the diagonal cost is at most \(1/128\) per divisor.
For \(a<b\), with \(c=(a,b)\), the common positive frequencies require \((n,m)=j(b/c,a/c)\) with both entries above \(64\).
Passing from finite sums by \(L^2\) convergence yields the factor \(c^2/(2ab)\) times the restricted sum of \(j^{-2}\).
Bounding \(c\le a\) and summing \(a/b\) for fixed \(b\) costs at most \(1/255\) in the geometric series.
Including both orders and discarding the signs gives
\[
 \|E\|_2^2/s\le 1/128+7/(4\cdot255)=479/32640<1/64.
\]
No independence assumption enters this estimate.
The mean-zero identity \(2H(F_k)=\|2f+S+E\|_1\) includes the extra double factor at one.
The upper estimate follows from \(2+9\sqrt s/8\le4\sqrt s\) for \(s\ge4\).
For \(s\ge1024\) the lower bound for \(2H(F_k)/\sqrt{s}\) is at least \(1/3-1/8-1/16=7/48>1/8\), proving (8).

### Complex representatives and the finite lower estimate

The boundary maximum of the two logarithms is bounded above and dominates \(\log|B|\) almost everywhere, so it is integrable even at shared zeros.
The circle formula gives \(h(A,B)\ge m(B)\ge0\).
The analytic kernel has the positive Poisson kernel as its real part and value one at zero.
Continuous harmonic reproduction applies directly for \(|\gamma|<1\).
For \(|\gamma|=1\), subtracting \(t|1-\gamma\zeta|^2\) from \(|1-t\gamma\zeta|^2\) gives \((1-t)^2\) on the circle.
This bounds the negative logarithm by an integrable function for \(t\ge1/2\), and the kernel is bounded at each fixed interior point.
For \(|\gamma|>1\) the reflected factor has the same boundary modulus and the squared excess inside is \((|\gamma|^2-1)(1-|z|^2)\).
These checks give both disk bounds for the same zero-free \(O\), without an evenness assumption on the boundary data.

Orthogonality on increasing radii and monotone convergence give squared coefficient norm at most one for each ratio.
Multiplication by the analytic unit \(O(0)/O\) preserves the congruence, and its constant coefficient is one.
Truncating the scaled denominator thus gives an admissible \(D\) with the required scaled numerator as \(T_N(G)D\).
The minimum exists by coercivity on the finite-dimensional affine space.
The joint squared norm bound \(2e^{2h(A,B)}\) proves (11) for arbitrary complex coefficients, common factors and unrestricted finite degrees.
The integer separation step of C147 v199 is unused.

I checked (4) of C917 v87 with the two weight-one entries \(F_k,1\).
Reflection fixes \(F_k\) including its double root, and the quotient in that estimate is \(F_k\).
Here \(V=d_k\), \(\bar q=0\), \(t=H(F_k)\) and \(\mathcal R=\log|\operatorname{Res}(F_k,1)|=0\).
The general integral-entry hypothesis supplies a nonnegative log resultant in (4), which in this instance follows directly from the constant denominator.
Only the application to the center pair invokes this hypothesis.
The loss \(-V\bar q/(2N)\) vanishes exactly.

In particular, the normalized compression determinants in v87 decrease to the smooth bound by the Schur complement and commutator computation.
The doubled positive analytic coefficients give twice the real Fourier pairing in the limit of \(\log\det Z_N\), and the factor \(1/2\) in the centered \(\log J_N\) gives exactly the pairing in (5) there.
For denominator one the smoothed log Euclidean norm is nonnegative, so the root sum in (11) there is nonnegative, counting multiplicity.
Removing the smoothing at fixed \(N\) is legitimate by uniform convergence of that log norm and entrywise convergence of the finite matrix.
Reverse column distances give \(J_N=\prod_{j=1}^N\rho_j\), and truncation gives \(J_N\le\rho_N^N\).
Thus \(N=N_k>d_k\) gives (12) with coefficient at least \(1/2\) for every \(k\) used, without a uniform asymptotic in the changing centers.

### All lengths and both octave quantities

For even \(2\le j<r\), the sign on every old divisor is unchanged since \(r-j\) is even.
Every new divisor exceeds \(N_j\), and its binomial or inverse is one modulo \(z^{N_j+1}\).
Also \(g_r>N_{r-1}\ge N_j\).
This verifies (13) through index \(N_j\), more than needed at the lower cutoff.

The constant pair attains zero at \(q=1\).
For \(q\ge2\) the largest admissible even \(k\) satisfies \(0\le k\le r-2\) because \(q\le d_r<N_r\).
For \(k=0\) the lower logarithmic bound uses \(q\ge2\) alone.
Otherwise \((s-1)\log256\ge s\log2\), and in both cases \(\log q<4s\log512\).
For \(k\ge10\), reduction modulo \(z^{N_k}\) and (8), (11), (12) give \(h\ge\sqrt s/32-(\log2)/2\ge\sqrt s/64\) since \(\sqrt s\ge32\).
For \(k<10\), the index-one exponent is \(2+\mu_{\rm M}(N_r)=3\) and \(g_r>1\).
At \(q=2\) the squared objective is \(13/2+2|u-3/2|^2\) over all complex \(u\).
Every longer matching pair also passes this test, so \(h\ge\frac12\log(13/4)>1/4\ge\sqrt s/64\) for \(k\le8\).
No \(F_0\) is used.

The next center \(F_{k+2}\) suffices when \(k+2<r\), at cost at most \(4\sqrt s\).
When \(k+2=r\), including \(r=2\) and the last length \(d_r\), the polynomial itself costs at most \(4\sqrt s+\log2\le6\sqrt s\) since \(\max(1,|P_r|)\le2\max(1,|F_r|)\).
Taking infima and using \(\sqrt{\log q}/(2\sqrt{\log512})\le\sqrt s\le\sqrt{\log q}/\sqrt{\log2}\) gives both constants in (2).
The construction precedes every choice of \(q\).
At \(q=g_r\) the last matched index is \(g_r-1\).

For each integer \(1\le L<g_r\), removing the earlier Euler factors determines the next exponent integrally using only that prefix.
The occupied indices are precisely the divisors through \(L\), with weight three at one and absolute weight one elsewhere.
Each real octave \((T/2,T]\) contains at most one such index, and \(T=1\) attains three.
The formal logarithm gives \(ny_n=\sum_{a\mid n}ae_a\).
The uniform measure on the \(a\)-th roots has coefficient \(\mathbf1_{a\mid n}\), so the proposed signed measures realize \((n/u)y_n\) through \(u\).
Their variation is \(3/u\) below \(p_1\) and at most \(2/u+256/255<3\) thereafter by summing backward from the largest contributing divisor.
At \(u=1\) the first coefficient forces variation at least three.
This proves the maximum of the separate infima is three, including \(L=1\).
The equality concerns the maximum, and the witnesses depend on \(u\).
These facts give no compatible bounded-height pair as \(L\) grows, by (2) at \(q=L+1\), and make no assertion about integral Euler data at the middle term.

### Source evidence and scope

I accept the stated external inputs on the retained passage evidence linked below.
Den09 supplies the total logarithmic normalization, and Hay59's centered formula covers boundary zeros, with any zero at the origin removed as a monomial first.
Neither the normalized-height issue in Den09 nor the malformed general display in the electronic Hay59 text enters.
Erd32 supplies the prime interval, and ABR01 supplies the probability kernel and continuous harmonic reproduction.
The boundary limit and reflection were checked above.
I found adequate attribution for the uses inspected and did not re-audit the external proofs or consult private originals.

The comparison with C917 v149 uses its positive-modulus example only.
Here \(P_r(1)=-3^{-a_r}\) already excludes integrality and clearing denominators makes the total logarithmic measure grow.
The example leaves the strict integer record question and both alternatives of the unrestricted Lehmer problem undecided.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C345 v959 proposition](../../claims/Yin_C_G0345_v959.md#statement) | Joint height, quantifiers, all four assertions and the primitive integral measure. |
| [Finding](#finding) | [Conductors](../../claims/Yin_C_G0345_v959.md#construction) | Prime choices, divisor ratios, degrees, (4)–(7) and the value at one. |
| [Finding](#finding) | [Root orbit](../../claims/Yin_C_G0345_v959.md#orbit) | Line specialization, both real-variable arguments, parameter order, fields and content. |
| [Finding](#finding) | [Truncated moments](../../claims/Yin_C_G0345_v959.md#moments) | Fourier normalization, exact mixed terms through order four and (9). |
| [Finding](#finding) | [Omitted harmonics](../../claims/Yin_C_G0345_v959.md#tail) | Common frequencies, both off-diagonal orders, (10) and both constants in (8). |
| [Finding](#finding) | [Complex pairs](../../claims/Yin_C_G0345_v959.md#transfer) | Analytic denominator, congruence, coefficient norms and the integral specialization in (11)–(12). |
| [Finding](#finding) | [All prefixes](../../claims/Yin_C_G0345_v959.md#lengths) | Exact congruences, endpoints, small and large indices, simultaneous constants in (2). |
| [Finding](#finding) | [Separate interpolation](../../claims/Yin_C_G0345_v959.md#octaves) | Euler data, (15)–(16), cutoff dependence and limits for the integer problem. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | arXiv:0905.0604v1, §1, pp. 1–2, probability Haar integral and leading coefficient. |
| [Finding](#finding) | [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) | TIFR electronic edition, Part I, §1.2, pp. 1–4, centered (1.2) with boundary zeros. |
| [Finding](#finding) | [Erd32 U001](../literature/Erd32/Yin_U001.md#erd32-u001) | Journal edition, §§4–5, pp. 197–198, open prime interval at 256 times each conductor. |
| [Finding](#finding) | [ABR01 inspection](../literature/ABR01/readme.md#selected-poisson-attribution) | Author edition, pp. 12–15, (1.15)–(1.16), 1.17, 1.20–1.21, disk kernel, mass and reproduction. |
| [Finding](#finding) | [C147 v199 height](../../claims/Yin_C_G0147_v199.md#height) | The integral in (1) extended to complex coefficients. |
| [Finding](#finding) | [C147 v199 denominator](../../claims/Yin_C_G0147_v199.md#separation) | Common analytic divisor and coefficient bounds only. |
| [Finding](#finding) | [C147 v130](../../claims/Yin_C_G0147_v130.md#coordinates) | Cyclotomic inversion and the radial Fourier computation for (2). |
| [Finding](#finding) | [C147 v27](../../claims/Yin_C_G0147_v27.md#gaussian) | Mean and variance of one Haar logarithm only. |
| [Finding](#finding) | [C910 v16 parameters](../../claims/Yin_C_G0910_v16.md#observations) | Multiplier and prime hypotheses carried into the line argument. |
| [Finding](#finding) | [C910 v16 line lemma](../../claims/Yin_C_G0910_v16.md#irreducibility) | Arbitrary monic integral center, primitive coprime direction and fixed-prime tail. |
| [Finding](#finding) | [C910 v16 selection](../../claims/Yin_C_G0910_v16.md#decision-rank-at-an-integral-minimum) | Selected line argument and its review at this version. |
| [Finding](#finding) | [C917 v118](../../claims/Yin_C_G0917_v118.md#perturbation) | Equivariant power fibers and equality of fields only. |
| [Finding](#finding) | [C917 v86](../../claims/Yin_C_G0917_v86.md#outer) | Boundary logarithm limit and disk contractions. |
| [Finding](#finding) | [C917 v87 reflection](../../claims/Yin_C_G0917_v87.md#statement) | Unit-circle bases, scalar normalization and multiplicities. |
| [Finding](#finding) | [C917 v87 entries](../../claims/Yin_C_G0917_v87.md#weighted-entries) | Two weights one, constant denominator, degree and resultant. |
| [Finding](#finding) | [C917 v87 estimate](../../claims/Yin_C_G0917_v87.md#energy) | Complex minimum, (2) and (4) at the finite conductor with zero denominator loss. |
| [Finding](#finding) | [C917 v87 compressions](../../claims/Yin_C_G0917_v87.md#smooth) | Normalized analytic multipliers, determinant monotonicity and factorization for (5). |
| [Finding](#finding) | [C917 v87 limit](../../claims/Yin_C_G0917_v87.md#commutator) | Trace normalization and passage to the bound at each finite length. |
| [Finding](#finding) | [C917 v87 root sums](../../claims/Yin_C_G0917_v87.md#arithmetic) | Nonnegative smoothed evaluation for denominator one and passage to circle zeros. |
| [Finding](#finding) | [C917 v87 distances](../../claims/Yin_C_G0917_v87.md#minima) | Column distances, monotonicity and the resultant term in (4). |
| [Finding](#finding) | [C917 v87 selection](../../claims/Yin_C_G0917_v87.md#decision-weighted-length) | Selected finite-length estimate with the additive loss retained. |
| [Finding](#finding) | [C917 v22](../../claims/Yin_C_G0917_v22.md#euler) | Recursive factor removal through the last integral index. |
| [Finding](#finding) | [C917 v88](../../claims/Yin_C_G0917_v88.md#notation) | Divisor map and half-open octaves with real endpoints. |
| [Finding](#finding) | [C917 v105 norm](../../claims/Yin_C_G0917_v105.md#measure) | Formula (1), positive Fourier constraints and separate complex measures. |
| [Finding](#finding) | [C917 v105 converse](../../claims/Yin_C_G0917_v105.md#finish) | Comparison with the upper estimate after (2), with explicit witnesses in v959. |
| [Finding](#finding) | [C917 v149 example](../../claims/Yin_C_G0917_v149.md#family) | Introductory comparison with its positive-modulus middle perturbation. |
| [Finding](#finding) | [C917 v149 roots](../../claims/Yin_C_G0917_v149.md#signature) | Scope of the earlier real-pair example only. |
| [Finding](#finding) | [C933 v35](../../claims/Yin_C_G0933_v35.md#records) | Meaning of strict integer records in (9) for the final limitation. |
| [Finding](#finding) | [Common contract](../../tasks/Yin_T_G0002_v1.md#contract) | Domain and unnormalized total measure for comparison only. |
| [Finding](#finding) | [R1668](Yin_R_G1668_v1.md#finding) | Independent coverage of the general line lemma including reducible and repeated-root centers. |
| [Finding](#finding) | [R1628](Yin_R_G1628_v1.md#finding) | Independent coverage of v87 (2)–(4), boundary limits, minima and the warning about denominator loss. |
| [Finding](#finding) | [R1383](Yin_R_G1383_v1.md#finding) | Radial Fourier coefficients and inversion in v130. |
| [Finding](#finding) | [R1279](Yin_R_G1279_v1.md#finding) | Single-logarithm variance in v27. |
| [Finding](#finding) | [R1473](Yin_R_G1473_v1.md#finding) | Analytic part of the common denominator argument in v199. |
| [Finding](#finding) | [R1626](Yin_R_G1626_v1.md#finding) | Logarithmic domination and kernel normalization in v86. |
| [Finding](#finding) | [R1707](Yin_R_G1707_v1.md#finding) | Power-fiber argument in v118. |
| [Finding](#finding) | [R1522](Yin_R_G1522_v1.md#finding) | Finite dependence of the integral Euler recursion in v22. |
| [Finding](#finding) | [R1636](Yin_R_G1636_v1.md#finding) | Divisor coefficients and octave convention in v88. |
| [Finding](#finding) | [R1689](Yin_R_G1689_v1.md#finding) | Separate infima and the scope of the converse in v105. |
| [Finding](#finding) | [R1747](Yin_R_G1747_v1.md#finding) | Positive-modulus restriction and root signature in the comparison with v149. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | Strict decreases among integer competitors in v35. |
