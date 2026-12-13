---
author: Yin
---

# Independent whole-proof review of real cyclotomic corrections from two discriminants

## Finding

**I recommend acceptance of the mathematics of [G0917 v179](../../claims/Yin_C_G0917_v179.md#statement) at its stated scope.**
I found no proof gap or unresolved necessary premise in (1)–(7), the extension to real reciprocal inputs or the conditional comparison.
The construction gives one finite real correction for the circle and every admissible grid.
For example, the proof permits \(30\,000\) for the circle error and \(43\,000 R^3L^7\) for the cost in (1).
There is a source attribution to add at line 207, identified below.
This finding makes no adoption or Task decision.

I reached this finding at 2026-12-13T13:40 UTC as a separate Codex reviewer for Yin, the human record author.
I took no part in development or repair and received the fixed input and scope without proposer discussion, defense or a prior verdict.
I examined all 236 lines of the 13,535-byte working candidate, SHA-256 `FBFFDC20F9F8E3BC92D1074C25DB5F3F37DC656223D8AEFADB0B8A4EAAFDD5A4`, separately identified from the supplied integrated base `8196dd7cdcf9fcaafd216f5902d4206947414ea6`.
I formed my findings from the statement, proof and mathematical inputs before consulting the earlier project reviews listed below.
The strategy and suggestions mentioned in lines 7–10 supply no premise.

### Powers, normalization and energy (lines 15–88)

The full lists have size \(d\), and equality of two \(a\)-th powers implies equality of their \(p\)-th powers.
Thus distinctness at \(j\) suffices for both lists separately.
Symmetry gives integral monic polynomials on those lists and integral \(F_l\) of degree \(d\) since all roots are nonzero.
No irreducibility, mutual disjointness of the lists, distinctness after reflection or preservation at other powers is needed.
A grid zero of either \(F_l\) would give \(\beta^{ln}=1\), hence \(\beta^{jn}=1\).
Powering by \(p\) preserves probability arclength and permutes the allowed grid, so the geometric inverse converges in operator norm with bound \(1/(j-a)\le2/j\).
The circle inverse requires only an isometry.
The grid inverse acts on actual samples, independently of any representative of a circle class.

For \(|\gamma|>1\) one has \(|1-\gamma z|=|\gamma||1-z/\bar\gamma|\) on the circle.
For \(w=\gamma^\flat\) the expansion of \(-\log|1-wz|\) is the real part of \(\sum_{k\ge1}w^k z^k/k\).
The radial series converges in \(L^2\) by square summability and its pointwise limit away from a possible zero identifies the real part.
This works for repeated factors and cancelling occurrences, even if the two polynomials agree.
Conjugation symmetry gives real sums, and reflection commutes with powering.
The constant for \(F_l\) is \(l\mu\) with no division by \(d\), so the inverse sends the constant of \(Y\) to \(\mu\), also for \(\mu=0\).
At frequency \(k\) the insertion with index \(r\) contributes \(p^{-r}y_{k/p^r}\) exactly when \(p^r\mid k\).
Each contribution is bounded by \(2d/(jk)\), with at most \(1+\log_2 k\) terms.
This gives (3) with the indicated sign and \(\|C_k\|_2^2=1/2\).

For \(l=j,a\) let \(P_{[l]}\) be the monic polynomial of the powered roots and take \(t=1/\max(d,T)\).
In G0926 v18 (4) the normalized distance on the same side of the circle is the distance of the reflected points, at most \(|1-u_x\bar u_y|\).
On opposite sides the normalized distance equals the latter modulus.
Damping costs at most \(t/2\) per ordered pair by the displayed difference of squares there.
Expanding the absolutely convergent damped energy gives \(d\) diagonal costs at most \(-\log(1-e^{-t})\) each.
The other pairs give the radial cost \(2(d-1)l\mu\) and subtract \(\log|\operatorname{disc}P_{[l]}|\), since the ordered distance product is the absolute discriminant.
Using \(1-e^{-t}\ge t/2\), \(td^2\le d\), the nonzero integer discriminant and \(l\mu\le B\) yields
\[
 \sum_{k\le T}\frac{|s_{lk}|^2}{k}
 \le e d A_T,\qquad A_T=\log(2\max(d,T))+2B+1/2 .
\]
The difference in \(y\) costs at most four times this bound divided by \(j^2\) in squared weighted norm.
Insertion at multiples of \(p^r\) multiplies the weighted norm by at most \(p^{r/2}\), since the contributing input stops at \(T/p^r\).
Consequently
\[
 \sum_{k\le T} k|x_k|^2
 \le \frac{4e}{(1-2^{-1/2})^2}\frac{d A_T}{j^2}
 <128\frac{d A_T}{j^2}.
\]
This proves (4) uniformly for real \(T\ge1\).
It uses neither a lower energy estimate nor a mixed resultant.

### The common truncation (lines 93–131)

Here \(W\ge8\), \(W^6\le N\le2W^6\), \(1+\log N\le6L_X\) and \(A_N\le6(L_X+B)\).
Hence \(\sqrt E\le32R_X\).
Integrating the decreasing function \((1+\log t)^2/t^2\) from \(N\) to infinity gives at most \(5(1+\log N)^2/N\).
Using (3) and cosine orthogonality gives a circle tail at most \(32dL_X/(j\sqrt N)\).

For a reflected base \(w\) put \(u=wz\) at a grid point.
Partial summation bounds the absolute tail of the complex series by \(2/((M+1)|1-u|)\), including the convergent boundary case \(u\ne1\).
For \(w\ne0\) the modulus dominates the circular distance in turns from the singular direction, by the sine formula for \(|w|\ge1/2\) and the radial gap otherwise.
After setting aside one nearest point, rank \(r\ge1\) has distance at least \(r/(2n)\) by counting equally spaced points in an arc, including ties.
These remaining points contribute at most \(4(1+\log n)/M\) to the mean.
The exceptional error before averaging is at most two for \(|1-u|\ge1/M\).
Otherwise \(|u^k-1|\le k|1-u|\), the harmonic sum differs from \(\log M\) by at most one and \(|1-w^n|\le n|1-u|\).
Thus the exceptional error is at most \(2+\log^-|1-w^n|\) for \(M\ge n\).
This also covers the single sample at \(n=1\), and a zero base has zero tail.

The absolute grid product for \(F_l\) is \(\prod_\beta|1-\beta^{ln}|\ge1\).
Reflection removes \(nl\mu\) from its logarithm, so summing the negative parts costs at most \(d\log2+nl\mu\).
For \(p^r\le W^2\), \(M=\lfloor N/p^r\rfloor\ge W^4/2\) gives mean error at most \(4d/n+l\mu\) for each power, since \(n(1+\log n)\le W^2\).
The permuted samples have the same error.
Both powers together with the inverse weights cost at most \(16d/(jn)+3\mu\).
For \(p^r>W^2\) each centered grid logarithm has mean at least \(-l\mu\) and upper bound \(d\log2\), hence absolute mean at most \(2d+B\).
Each centered partial sum costs at most \(6dL_X\), even if empty.
The remaining weights sum to at most \(2/(jW^2)\), so the combined further cost is at most \(36d/(jn)\) using \(n,L_X,B\le W\).
The cutoff \(kp^r\le N\) on an original harmonic \(k\) gives exactly the polynomial \(T_b\) in (5) after summation.
This proves simultaneity for all eligible \(n\le X\) without sampling an \(L^2\) remainder.

### Inversion and effective costs (lines 136–212)

For \(f_k\) the cosine at \(lk\) has coefficient \(-1/l\).
Subtracting \(q^{-1}f_{qk}\) deletes exactly the harmonics with \(q\mid l\), even when \(q\mid k\).
The convolution of the two divisor kernels at \(m\) is \(\mathbf1_{m\in I}\sum_{l\mid m}\mu_{\rm M}(l)/m=\mathbf1_{m=1}\).
These finite prefix identities extend to real weights by linearity.
The degrees of the cyclotomic factors of \(z^k-1\) sum to \(k\), so the two costs per column are at most \(k\) and \(2k\), uniformly in \(q\).
Cancellations can only reduce the cost.

Put \(A=1+\log N\).
Cauchy–Schwarz gives \(\sum |b_k|\le\sqrt{EA}\), whence \(\sum|c_k|\le\sqrt E A^{3/2}\le500\sqrt H\).
At the required indices replace \(k\) by \(H\tau(k)\) in the cost and write \(k=ml\).
Since \(\tau(ml)\le\tau(m)\tau(l)\), their cost in the second line of (6) is bounded by
\[
 H\sqrt E\left(\sum_{m\le N}\tau(m)^2/m\right)^{1/2}
            \sum_{l\le N}\tau(l)/l
 \le H\sqrt E A^4\le 42\,000 R_X^3 L_X^7 .
\]
Indeed \((i+1)^2\le\binom{i+3}3\) at each prime exponent, and dropping the product cutoff on ordered quadruples or pairs yields \(A^4\) or \(A^2\).
Any optional subset adds at most \(500 X\sqrt H\).

For omitted indices use Cauchy–Schwarz over divisors and \(\tau(k)<k/H\).
The summand with \(k=ml\) is then bounded by \(m|b_m|^2/(Hl)\), giving total squared error at most \(EA/H\) before \(J_I\).
The truncated dilations are contractions in unweighted sequence norm, so \(J_I\) costs at most \(A\).
The output error through \(N\) is at most \(\sqrt E A^{3/2}/\sqrt H\le500\).
This estimate allows arbitrarily small positive \(H\).

For an explicit support bound one may take \(\tau(k)\le16k^{1/4}\).
At primes at least 16 use \(i+1\le2^i\).
At \(2,3,5,7,11,13\) the consecutive-term ratio for \((i+1)p^{-i/4}\) gives maxima at \(i=5,3,2,1,1,1\), respectively, with product below 16.
Thus each retained \(k\) is at most \(X+41H^{4/3}\), with \(X\) dispensable for required indices alone.
The squared column tail is at most \(\sum_{l>N/k} l^{-2}\le2k/N\).
Using the absolute coefficient sum, the squared output tail is bounded by
\[
 500\,000 H(X+41H^{4/3})/N
 \le 500\,000\big(W^{-4}L_X^4+41W^{-11/3}L_X^{28/3}\big)
 <26\,000^2 .
\]
Here \(H\le W L_X^4\) and \(X\le W\).
The functions \(L_X^4/W^4\) and \(L_X^{28/3}/W^{11/3}\) decrease for \(W\ge8\) and have values below 1 and 32 respectively at 8.
The factor \(1/\sqrt2\) from cosine orthogonality only decreases the sequence norm in (6).
The order bound for the final correction uses all multipliers, so no unbounded auxiliary \(q\) enters it.

Take \(X=1\) and no optional indices.
The first line of (5) suffices for \(H<1\), since \(R<1\) and \(dL/(j\sqrt N)\le1\).
Otherwise each \(f_v\) contributes one copy of the order-one logarithm, so (7) gives \(u_1=0\).
Matching harmonics gives
\[
 \langle f_v,f_w\rangle=\tfrac12\sum_{l\ge1}l^{-2}\frac{\gcd(v,w)^2}{vw},
\]
consistent with the factor \(-2\) in G0917 v46.
For a fixed gcd \(g\) discard the coprimality restriction on the reduced pair.
The resulting sum over \(g\) is at most \(\int_0^M(1+\log(M/t))^2\,dt=5M\).
The change in norm is at most \(500\sqrt{5H/M}<1\,200\).
Its degree cost is at most \(|S|(M+1)/2\le750H^{3/2}\).
Since \(H^{3/2}=R^3L^{9/2}\le R^3L^7\), adding the preceding estimates proves both constants stated in this finding.
Each occupied order divides a retained index or one of \(1,\ldots,M\), hence is at most \(41H^{4/3}\le41R^3L^7\) for \(H\ge1\).
This bound comes from the actual support, since a real coefficient can have arbitrarily small magnitude.

### Grid transfer and joint range (lines 37–52 and 214–222)

The error mapped to \(Z\) is \(h-V_u\) on the circle and \(h_{j,n}-V_u\) on the grid.
Consequently \(\|Z\|_1\le(j+a)(30\,000+\mu)\).
For the upper bound on the grid mean the centered cells in G0147 v52 (1) give the correct direction.
The affine argument of G0917 v175 alone gives the opposite direction.

I checked the centered estimate at grid rotation one.
For a reflected base \(w\ne0\), let \(s=1-|w|\), \(h_0=1/n\), \(\rho=\log^-|1-w^n|\) and let \(\delta\) denote distance in turns to the singular direction.
On the at most four cells meeting \(\delta\le h_0\), subtract \(\log(s+h_0)\).
The modulus lies between \((s+\delta)/2\) and \(s+2\pi\delta\).
The positive part of the shifted logarithm is at most \(\log(4\pi)\), and its negative part at most \(\log2+\log^+(h_0/\delta)\), giving absolute integral at most \(6h_0\) per cell.
The sampled absolute value after this shift is at most \(3+\rho\), using the radial gap for \(s\ge h_0\) and \(|1-wz|\ge h_0|1-w^n|\) otherwise.
Farther out the second derivative in turns is bounded by \(\pi^2/(4\delta^2)\) by the sine formula.
Symmetric averaging cancels the linear term and costs at most \(h_0^2/24\) times the derivative bound.
Grouping by the minimum distance to the singular direction gives at most four cells per layer of width \(h_0\).
Summing the inverse squares gives total mean error at most \(40h_0(1+\rho)\) including the near cells.

The product bound therefore gives error at most \(40(m(Q)+(1+\log2)\deg(Q)/n)\) for each individual polynomial \(Q\) used here.
At every occupied order, \(m\nmid n\) and the permutation ensure nonvanishing for \(\Phi_m(z)\) and \(\Phi_m(z^p)\).
Both have logarithmic measure zero and nonzero integer grid resultants, with degrees \(\varphi(m)\) and \(p\varphi(m)\).
Taking absolute weights gives \(j+ap=2j\) per unit of cost.
The cells partition the circle, so the mean of the absolute cell averages is at most the integral of the absolute value.
Dividing by \(j-a\) gives the explicit bound
\[
 \|h_{j,n}-V_u\|_{1,n}
 \le 3(30\,000+\mu)+120\mu+
 160(1+\log2)\left(\frac d{jn}+\frac{D(u)}n\right).
\]
No resultant of a real power is used.

For prime \(n>41(1+R^3L^7)\) neither 1 nor \(n\) occurs.
The input exclusions remain in force, including \(p\) and any \(n\) with some \(\beta^{jn}=1\).
Only \(p\) is excluded for torsion-free inputs, while \(\beta^j=1\) excludes every period.
For instance \(P=z^2-1\) and odd \(p\) satisfy distinctness with this obstruction.
For composite \(n\), size alone need not exclude smaller occupied divisors.

The constants above are simultaneous in \(d,j,p,B\) with \(j\mu\le B\), and in the indicated ranges of \(X,q,n\).
For fixed \(B\), the logarithmic exponent is \(7+3/2=17/2\).
A sufficiently large multiple of \(1+d/j+R^3L^7\) suffices for eligible primes because both error ratios are then bounded and \(\mu\le B/j\).
On admissible grids with \(n\asymp d/j\) the cost ratio bound becomes \(O_B(\sqrt d\log^{17/2}(2d)/j^2)\).
The expression \(\sqrt d\log^{17/2}(2d)/j^2\) can diverge under \(j\mu\le B\).
For example, take \(j=2\), \(P=\Phi_r\) for odd primes \(r\to\infty\), and odd periods near \(d/2\) below \(r\).
Squaring permutes the roots, so \(\mu=0\) and the constructed correction is empty despite the growing upper bound.
For variable \(B\) the full \(L+B\) and \(\mu\) terms must be retained.

### Comparisons, source completeness and limits (lines 224–236)

For the real reciprocal extension conjugation symmetry persists.
The only arithmetic inequalities about \(P\) used above are the two absolute discriminant floors and the two absolute grid-product floors at each grid in use.
The distance calculation precedes integrality, and the correcting polynomials retain their own integrality.
For \(l=j,a\), G0910 v15 (1) gives
\[
 \log|\operatorname{disc}P_{[l]}|=dL_{l,l}(1;P),\qquad
 \log\prod_{\zeta^n=1}|F_l(\zeta)|=\sum_{m\mid ln}R_m(P).
\]
The first uses the ordered unequal pairs and the second uses all divisors of \(ln\).
Both are positive there.
These product bounds cover every power and conductor.
The separate lower energy bounds of G0910 v15 (2) are for its specified lists through fixed \(J_0\) and are unnecessary here.

The comparison uses the proposed G0917 v178 conclusion only conditionally.
For fixed \(j\le J_0\) and fixed \(s\), its monic measure is within \(1/d\) of \(s\), so the upper estimate can use a fixed \(B\ge\max(1,j(s+1))\) independently of the product margin.
On sufficiently large eligible primes also satisfying \(n\ge c_0d\), take no deletion and a fixed target above the bounded upper error.
The proposed exclusion through \(\gamma d^{3/2}\) would then match the degree exponent up to logarithms.
The normalization agrees because \((jI-a\sigma)V_u\) has cost at most \(2jD(u)\) by factoring each substituted cyclotomic polynomial, and division by \(\sqrt2\) gives the unit direction of the two logs.
On the circle the same operation on \(h-\mu-V_u\) leaves the additional constant \(-(j-a)\mu\), bounded at fixed \(B\).
Thus the proposed circle separation would also apply after allowing for that constant and using \(\|\cdot\|_1\le\|\cdot\|_2\).
There is no uniform lower constant inferred as \(j\) or the target varies, or upper guarantee for an arbitrarily prescribed small error.
The least denominator \(\ell^J\) gives a primitive integral multiple by monicity and exactness of the denominator, adding \(J\log\ell\) to the logarithmic measure.
This review does not certify the construction in v178, an integral quotient in v167 (3), or the unrestricted [Lehmer contract](../../tasks/Yin_T_G0001_v1.md#lehmer-entropy-growth).

**Attribution.**
Line 207 cites the correct project calculation.
The Claim should also identify [Lalín and Sinha, 2011, Theorem 21, printed p. 270](../literature/LS11/Yin_U001.md#definitions) for precisely these two binomial logarithms, with constant \(\pi^2/12\) on probability arclength.
The [mixed cyclotomic formula issue](../literature/LS11/Yin_U001.md#mixed) concerns a different formula.
The local harmonic calculation suffices independently.
I used the recorded source inspections of Den09 for the measure convention, Hay59 for the centered formula allowing boundary zeros and Bel17 for primitive roots, factorization and integrality.
The Parseval steps amount to orthogonality on finite sums followed by the established quadratic limits.
I found no unresolved source premise and did not re-audit the original external proofs.

After my direct checks I compared [R1751](Yin_R_G1751_v1.md#finding), [R1763](Yin_R_G1763_v1.md#finding) and [R1773](Yin_R_G1773_v1.md#finding) on powers, grids and real costs.
I compared [R1545](Yin_R_G1545_v1.md#finding), [R1551](Yin_R_G1551_v1.md#finding) and [R1642](Yin_R_G1642_v1.md#finding) on reflection, divisor sums and distances.
I also checked the corresponding passages in [R1383](Yin_R_G1383_v1.md#finding), [R1257](Yin_R_G1257_v1.md#finding), [R1569](Yin_R_G1569_v1.md#finding) and [R1304](Yin_R_G1304_v1.md#finding) on inversion, divisor counts, harmonic matching and interpolation.
The LF texts before assessment history with one final newline for G0917 v152, v32 and G0926 v18 differ in digest from the candidates in R1751, R1551 and R1642.
I checked the present passages directly without extending those findings to changed texts.
For the comparison example I used [R1664](Yin_R_G1664_v1.md#finding) for the existing G0910 v15 construction, whose corresponding proof digest matches its recorded input.
I checked the application here without repeating that construction or auditing unrelated conclusions of the cited works.
I found no circular dependence.
This is a mathematical proof review without proof-assistant verification.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [G0917 v179 statement](../../claims/Yin_C_G0917_v179.md#statement) | Entire statement, joint quantifiers, definitions, (1)–(2), fixed and variable parameters, prime thresholds and exclusions. |
| [Finding](#finding) | [Fourier coefficients](../../claims/Yin_C_G0917_v179.md#frequencies) | Full proof of (3)–(4), real sums, inverse, square summability, damping, discriminants and weighted dilations. |
| [Finding](#finding) | [Common prefix](../../claims/Yin_C_G0917_v179.md#prefix) | All of (5), circle tail, direct samples, nearest point, product bounds, both weight ranges and common truncation. |
| [Finding](#finding) | [Selection](../../claims/Yin_C_G0917_v179.md#cutoff) | Both multiplier sets, inverse, required and optional indices, both cost sums, prefix and tail errors in (6). |
| [Finding](#finding) | [Order one and transfer](../../claims/Yin_C_G0917_v179.md#order-one) | Empty case, (7), average, support, completion of (1), centered transfer and all constants in (2). |
| [Finding](#finding) | [Comparison](../../claims/Yin_C_G0917_v179.md#comparison) | Real reciprocal extension, product hypotheses, conditional match, denominator loss and limits of the relaxation. |
| [Finding](#finding) | [Full powers](../../claims/Yin_C_G0917_v152.md#transfer) | Full degree, symmetry, measure and product over one grid. |
| [Finding](#finding) | [Grid function](../../claims/Yin_C_G0917_v167.md#correction) | Definition, inverse direction and admissible factors only. |
| [Finding](#finding) | [Grid products](../../claims/Yin_C_G0917_v167.md#grid) | Inverse norm and negative parts on one grid, also directly verified at zero measure. |
| [Finding](#finding) | [Integral criterion](../../claims/Yin_C_G0917_v167.md#criterion) | Distinction between the integral infimum and real weights only. |
| [Finding](#finding) | [Real costs](../../claims/Yin_C_G0917_v175.md#statement) | Finite real list, cost and forbidden divisors. |
| [Finding](#finding) | [Signed transfer](../../claims/Yin_C_G0917_v175.md#transfer) | Individual products and absolute weights, with the centered direction checked separately. |
| [Finding](#finding) | [Reflection](../../claims/Yin_C_G0917_v26.md#reflection) | Factorwise part of (2), signs and conjugation, including coincidences. |
| [Finding](#finding) | [Boundary calculation](../../claims/Yin_C_G0917_v32.md#coordinates) | Quadratic limit in (4) and real coefficient normalization. |
| [Finding](#finding) | [Divisor estimates](../../claims/Yin_C_G0917_v32.md#rounding) | Ordered quadruple majorant and harmonic sums. |
| [Finding](#finding) | [Reflected energy](../../claims/Yin_C_G0926_v18.md#energy) | Full reflected series and diagonal convention only. |
| [Finding](#finding) | [Distance estimate](../../claims/Yin_C_G0926_v18.md#distances) | Pair inequalities and (4) separately for both lists, with explicit discriminant floors in the real case. |
| [Finding](#finding) | [Binomial coordinates](../../claims/Yin_C_G0147_v130.md#coordinates) | Fourier and divisor identities (2), extended by linearity and harmonic deletion. |
| [Finding](#finding) | [Divisor count](../../claims/Yin_C_G0147_v7.md#sampling) | Effective exponent one quarter only. |
| [Finding](#finding) | [Integer columns](../../claims/Yin_C_G0917_v46.md#statement) | All positive harmonics and normalization of the binomial logarithm. |
| [Finding](#finding) | [Matching harmonics](../../claims/Yin_C_G0917_v46.md#signs) | Integer case of (5) with both denominators one. |
| [Finding](#finding) | [Centered cells](../../claims/Yin_C_G0147_v52.md#interpolation) | Centered half of (1) at rotation one, all nonsingular sampled bases and every period. |
| [Finding](#finding) | [Rational examples](../../claims/Yin_C_G0910_v15.md#statement) | Application of (1), power ranges, monic measure and distinction from the energy floor. |
| [Finding](#finding) | [Denominator](../../claims/Yin_C_G0910_v15.md#valuation) | Exact denominator and primitive content used in the comparison. |
| [Finding](#finding) | [Proposed separation](../../claims/Yin_C_G0917_v178.md#statement) | Fixed target, grids and cost quantifiers for comparison only. |
| [Finding](#finding) | [Linked lower estimate](../../claims/Yin_C_G0917_v178.md#linked) | Conditional fixed-power normalization and range only, without reliance on the proposed lower bound. |
| [Finding](#finding) | [Den09](../literature/Den09/Yin_U001.md#mahler-measure) | Section 1, pp. 1–2, total natural logarithm and probability arclength. |
| [Finding](#finding) | [Hay59](../literature/Hay59/Yin_U001.md#hay59-u001) | Part I, Section 1.2, (1.2), centered polynomial means with boundary zeros. |
| [Finding](#finding) | [Bel17](../literature/Bel17/Yin_U001.md#bel17-u001) | Page 3 and Theorem 7 on p. 6, primitive roots, degrees, factorization and integrality. |
| [Finding](#finding) | [LS11](../literature/LS11/Yin_U001.md#definitions) | Theorem 21, printed p. 270, identification of the binomial inner product only. |
