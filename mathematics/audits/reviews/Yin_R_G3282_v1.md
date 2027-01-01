---
author: Yin
---

# Regularity of rescaled coefficient limits in C1025 v7

## Finding

At 2027-01-01T11:03 UTC I found **no mathematical gap** in the [statement of C1025 v7](../../claims/Yin_C_G1025_v7.md#statement) or its proof, including the version starting directly from (3).
The conclusion is piecewise smoothness with finite one-sided limits of every derivative and the stated obstruction to bounded joint height.
This intermediate review makes no Task determination.

Sheng Yin is the human record author.
I worked as a separate Codex reviewer in an isolated context and took no part in developing or repairing the proof.
I checked the entire 11,516-byte working file `mathematics/claims/Yin_C_G1025_v7.md` at SHA-256 `F54E7090E7AE997DE6E2566B94E0C95A4BACE1D5D00A78582F8C0CEF0C550E93`.
I received the fixed input, scope, review questions and startup facts without development dialogue or author defenses.
I formed my initial findings from the candidate and the relevant mathematical bodies of its inputs with assessment histories withheld.
I then compared the input decisions, the applicable part of R2221 and the cited EP17 edition note.

### Uniformity before taking limits

For the pair \(F,1\), every finite coefficient maximum is exactly one by integrality and the unit coefficient.
The archimedean terms in C904 v284 (1) give precisely the stated probability integral averaged over all embeddings, counting both members of each complex pair.
A common monomial shift clearing negative exponents preserves every maximum and every support difference.

I checked why the bound in C904 v284 (2)–(3) is uniform here.
At each embedding the boundary log maximum for the shifted pair is continuous and nonnegative.
The common analytic denominator has modulus equal to the exponential of the Poisson extension of this log maximum.
Logarithmic subharmonicity bounds each quotient by one in modulus, and circle orthogonality bounds each squared coefficient sum by one.
This part of C147 v199 works for complex coefficients without evenness or integer separation.
Averaging the sum of the two squared coefficient moduli at each index over the embeddings gives one mass of total at most two.
In C147 v203 each failed box captures more than \(\epsilon\) disjointly from all previous captures.
The doubling ratio is at most \(2^\ell\) for \(\ell\) generators, so one of the \(J\) successive ratios is at most \(3/2\).
With at most \(d_0\) enlargements this gives a common shift set of size at most \(N(H)/2\).

Suppose the columns have full rank \(p\), twice the number of shifts, and write \(L_\sigma\) for the corresponding circle integral at embedding \(\sigma\).
At each retained row, all earlier rows lie in the span of the earlier retained ones.
Division thus acts by a triangular matrix on the first independent rows and scales the determinant by \(e^{-pL_\sigma}\).
The original nonzero determinant is an algebraic integer, so its absolute norm is at least one.
The mean logarithm of the absolute determinant after division is thus at least \(-pH\).
At most \(3p/4\) retained indices are exceptional, since the exceptional set has size at most three halves the number of shifts.
At least \(p/4\) divided rows therefore have mean squared norm at most \(\epsilon\), and every row has mean squared norm at most two.
The row product bound and log concavity give an upper bound per row of \((\log\epsilon)/8+(\log 2)/2<-H\).
Dependence over \(K\) follows.
A nonzero relation uses both column types, and a connected component of overlapping product contributions still gives such a relation.
A simple path from one base term uses at most \(N(H)-1\) support differences.
Consequently after recentering, every exponent has modulus at most \(2AS N(H)\), including when the support union is a singleton.

The selected embedding preserves the identity and the nonzero denominator.
Every rotation multiplies coefficients by units of modulus one, also at negative exponents.
The product of the \(m\) denominators is nonzero in the Laurent domain.
Writing \(N=N(H)\), the product and the sum of cross products have at most \(N^m\) and \(mN^m\) terms respectively, with exponent moduli at most \(2mASN\).
Moreover \(\sum_j |d_j|\le(\sum_i|b_i|)\sum_j|\iota(f_j)|=O(S)\), and \(d_j=0\) for \(|j|>AS\).
These estimates allow the field, its degree, the embedding and all phases to vary.
The analytic argument also applies with the three stated conditions on \(D\) and (3) alone, retaining the hypotheses on the limit density in (2).

### Coalescing nodes and the weak equation

Bounded counts and compact rescaled supports allow fixed counts and convergent ordered positions on a single subsequence.
Counting terms after combining equal powers gives distinct exponents in each list.
In each nonempty denominator group the first \(m_\tau\) moments form a square Vandermonde transform of the coefficients at distinct real nodes.
Since \(V\ne0\), the common maximum \(\rho\) is positive.
A convergent subsequence of the normalized vectors exists by finite-dimensional compactness, and its limit still has maximum modulus one.

For each prefix of \(r+1\) nodes, the Newton update coefficient is the coefficient of \(z^r\) in the interpolant of degree at most \(r\), including when it vanishes.
Rolle's theorem applied to the interpolation error identifies it with a derivative divided by \(r!\) for real tests, with evaluation for \(r=0\).
The real and imaginary parts may use different intermediate points.
Their distances from zero in the node variable are at most \(\max_i |z_i|\), giving uniform convergence on compact \(x\)-sets by uniform continuity of the derivatives.
The monic update products converge coefficientwise to \(z^r\).
Pairing the resulting monomial coefficients exactly with \(M_{\tau,r}/\rho\) proves (4) even for arbitrarily uneven spacings and unbounded \(|v_i|/\rho\).

A compact test support avoiding \(E\) eventually misses every rescaled numerator exponent.
For \(U=0\) this holds for every test and \(D=0\) follows from \(V\ne0\), so the density vanishes at every continuity point.
In the product the tested argument is \(j/S+n_i/S\).
After division by \(S\rho\) the replacement error is at most \(\sum_j|d_j|/S\) times the sum of the uniform errors in (4) on the common rescaled support.
It tends to zero, leaving fixed compactly supported tests in (2), which proves (5) without any numerator size bound.

### Interior and endpoint regularity

The smallest active translate exists by the normalized maximum.
Testing with \(\varphi(y)=\psi(y-\tau_0)\) changes the derivative argument to \(x+s\), and changing variables puts \(f(x-s)\) beside \(\psi^{(r)}(x)\).
The excluded set becomes \(E-\tau_0\).
On an interval avoiding it and all earlier shifted cuts, integration by parts gives
\[
 G(x)=-\sum_{s>0,r}(-1)^r c_{s,r} f^{(r)}(x-s).
\]
The largest active unshifted order \(k\) has nonzero coefficient even if a delayed order is larger.

For \(k=0\), continuity gives pointwise equality in (6) after division by \(c_0\).
For \(k>0\), moving \(k-r\) derivatives from the test onto \(I^{k-r}h\) cancels the sign \((-1)^{k-r}\), and the \(G\) term contributes \(-\int G\psi\).
Thus \(H\) annihilates all \(k\)-th test derivatives.
The \(k\)-fold primitive from the left of a test with moments zero through order \(k-1\) vanishes beyond its support by expansion of the integration kernel.
The bump moment matrix is positive definite over the reals and invertible over the complex numbers.
Matching moments therefore identifies \(H\) with a polynomial of degree less than \(k\), pointwise by continuity.
Solving for \(c_k h\) first gives both endpoint limits because bounded functions have convergent primitives on a finite interval.
Each positive primitive of \(h\) then gains one order of regularity up to both ends at every iteration.

Choose the outer endpoints strictly beyond the support.
When positive delays occur, each coarse piece is shorter than the least one.
For every interior point \(x\) of that piece and every positive delay \(s\), the point \(x-s\) lies strictly to its left.
Cutting at all shifts of earlier endpoints, including the first outer endpoint, places each delayed open interval within one earlier open interval or the left zero region.
At either end its image approaches an earlier cut from a single side or approaches an interior point.
The induction thus gives every required limit for \(G\), even at coincident cuts.
Cuts at the exceptional continuity points give continuous \(h\) on each new interval, and cuts at \(E-\tau_0\) ensure (6) there.
A finite earlier partition and finitely many delays add only finitely many cuts at each of the finitely many steps.
With no positive delay one piece suffices and \(G=0\).
The function vanishes on both exterior intervals, and no matching across a cut is required.

### Consequences and evidence limits

On a bounded interval of smoothness each derivative is bounded on every intervening piece by continuous extension to its finite ends.
The finitely many cuts inside that interval contribute only finite values.
An unbounded derivative therefore rules out every bounded-height subsequence, since (1) and the same limit (2) persist there.
This proves divergence without a rate.
For the geometric sum the normalized samples are left Riemann sums, and \(\log\max(1,|F_n|)\le\log(2/|1-z|)\) almost everywhere gives an integrable majorant independent of \(n\).
The example permits jumps.
The partition construction depends on the limiting positions, and a rounding application still needs the two coefficient hypotheses.

The [selected C904 v284 decision](../../claims/Yin_C_G0904_v284.md#decision-first-independent-rows) uses [R2221](Yin_R_G2221_v1.md#finding).
The pre-assessment bytes through the last prose newline of C904 v284 and C147 v199 and v203 match the three corresponding digests in that finding.
I checked that the finding covers the pair argument and both C147 inputs used here.
The [EP17 edition note](../literature/EP17/readme.md#edition) identifies the ordering in Theorem 3, equation (3) on page 4 of arXiv:1606.06572v1.
The nodes used for each interpolation are distinct before passage to the limit.
The citation supplies attribution for the ordered divided differences.
The candidate proves (4) locally without using a graph bound.
My source check was confined to that note and the use in the candidate.
I did not inspect the original paper or audit its proof.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1025 v7 motivation](../../claims/Yin_C_G1025_v7.md#origin) | The description of merging exponents agrees with the derivative terms retained in (4). |
| [Finding](#finding) | [C1025 v7 statement](../../claims/Yin_C_G1025_v7.md#statement) | I checked the quantifiers, (1)–(3), both regularity formulations and the divergence consequence. |
| [Finding](#finding) | [Common denominator](../../claims/Yin_C_G1025_v7.md#sparse) | I checked uniformity in the field and embedding, moving rotations, support and total variation. |
| [Finding](#finding) | [Translated derivatives](../../claims/Yin_C_G1025_v7.md#translations) | I checked subsequences, Vandermonde normalization, interpolation, vanishing away from the numerator and passage to (5). |
| [Finding](#finding) | [Local regularity](../../claims/Yin_C_G1025_v7.md#local) | I checked (6), the moment argument, order zero and regularity at both endpoints. |
| [Finding](#finding) | [Partition](../../claims/Yin_C_G1025_v7.md#intervals) | I checked the direction of translation, the forcing term, all cuts, one-sided limits and termination. |
| [Finding](#finding) | [Test and limits](../../claims/Yin_C_G1025_v7.md#limits) | I checked the geometric sum, jumps, dependence on positions and the scope of any application. |
| [Finding](#finding) | [C904 v284 pair](../../claims/Yin_C_G0904_v284.md#statement) | I used (1)–(3) for the integral Laurent pair with second member one, including the field-independent count and support bound. |
| [Finding](#finding) | [C904 v284 rows](../../claims/Yin_C_G0904_v284.md#rows) | I checked analytic division and the determinant lower bound for this pair. |
| [Finding](#finding) | [C904 v284 translates](../../claims/Yin_C_G0904_v284.md#translates) | I checked the common mass, rank contradiction and relation over the given field. |
| [Finding](#finding) | [C904 v284 lifting](../../claims/Yin_C_G0904_v284.md#lifting) | I checked the common monomial shift and the component argument in one variable. |
| [Finding](#finding) | [C147 v199 denominator](../../claims/Yin_C_G0147_v199.md#separation) | I checked the disk and energy bounds as used for complex embeddings in C904 v284. |
| [Finding](#finding) | [C147 v203 translates](../../claims/Yin_C_G0147_v203.md#shifts) | I checked the finite mass construction and the explicit size used in C904 v284. |
| [Finding](#finding) | [C904 v284 decision](../../claims/Yin_C_G0904_v284.md#decision-first-independent-rows) | I confirmed the selected pair statement, reasoning and review evidence. |
| [Finding](#finding) | [R2221 finding](Yin_R_G2221_v1.md#finding) | I compared the fixed body digests and the independent coverage of the pair and its two C147 inputs. |
| [Finding](#finding) | [EP17 edition](../literature/EP17/readme.md#edition) | I checked the edition note and its passage locator for the attribution of ordered divided differences. |
