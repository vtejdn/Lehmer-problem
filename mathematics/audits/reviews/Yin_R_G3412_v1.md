---
author: Yin
---
# Independent review of simultaneous power comparisons and interpolation on two arcs

## Finding

At 2027-01-01T18:39 UTC I found no mathematical gap in the full statement and proof of [C1036 v10](../../claims/Yin_C_G1036_v10.md#statement) for real polynomials.
I reviewed the working file with SHA-256 `FB12739B44981B68AA760B3226DFEA224508F768761B29A075652FF9D209F195` for Sheng Yin.
I was the separately assigned Codex reviewer in a fresh context and took no part in developing the proof.
I formed my initial findings from the candidate and the relevant mathematical arguments of its fixed inputs with assessment histories excluded.
I then checked the applicable input decisions, earlier findings on the reused calculations and local source inspections.
I received no proof-development discussion or author defense.
This finding covers the intermediate claim at the stated hash and makes no Task decision.

### Normalizations and scope of the inputs

I accept the Haar probability convention of Den09, arXiv v1, Section 1, pages 1–2, and the centered Jensen formula in Hay59, TIFR electronic edition, Part I, Section 1.2, (1.2), pages 3–4, at the recorded inspection scope.
After removing a Laurent monomial, the polynomial is analytic across the closed disk and nonzero at zero.
Adding the interior corrections to the logarithm of its absolute value at zero gives $\log|c|+\sum_j\log\max(1,|z_j|)$ with the full leading coefficient and multiplicities.
Boundary zeros have integrable logarithms and contribute zero to the correction.
This also gives the zero mean of $U$.
The source audit for Den09 identifies the root sum as a deduction.

The squared differences in Smy08, arXiv v2, Section 9, give one absolute distance per ordered distinct pair for monic polynomials.
Evaluation in the JT26 v1 Section 2 convention gives all cross distances once, including pairs with the same original index at unequal powers.
I found the cited local source evidence sufficient for these uses.
I did not reexamine the original publications or audit their proofs.

### Frequencies and redistribution

The binomial estimate counts at most one $\log p$ per prime power, and the higher powers cost $O(\sqrt B\log^2 B)$ at $8B$.
The dyadic upper sum through the first power of two at least $B$ costs at most $4B\log 2$.
Thus the window contains $\gg B/\log B$ primes, enough for $H\binom Q2$ assignments.
Each position has a unique prime factor above $Q$, so disjoint assignments give distinct positions even for pairs with the same reduced ratio.
The count and amplitudes give $\sum |c_j|\ll Q^2\sqrt{HB\log Q/d}$ and $\sum |c_j|^2\ll Q^2 B\log Q/d$.
Division of the first bound by $B$ gives $O(a)$ for the weighted sum in (5).

For $r<s\le Q$ the primes assigned to $(r,s)$ contribute $-d\sum_p A_p^2/p=-10\log Q$ to $dT^g_{rs}$ at $j=p$.
Every other contribution from one prime also has opposite signs, and interchanging $r,s$ preserves the sum.
With distinct primes the reduced numerator and denominator each retain their unique factor above $Q$.
They determine the ordered prime pair and force $M>B$.
Each of the four choices of positions determines at most one $j$, so the absolute error divided by $\mu M$ is $O(h\log Q/H)=o(1)$ after scaling by $d$.

The disjoint changes preserve mass separately on each arc and give the asserted density bounds.
The variation is bounded since $\sum j|c_j|\le 8BQ\sum |c_j|=o(1)$.
Subtracting the central phase and using variation give the two bounds for $\widehat f$.
Splitting at $1/(ak)$ gives (7), with the whole sum $O(k^{-2})$ when $ak>1$.
Cauchy–Schwarz now gives the uniform bound on $d|T_{rs}|$, including the diagonal.
The radial logarithm series passes to the limit by absolute summability after integration and by the integrable logarithmic majorant under multiplication by $r$.
Evenness gives the sign $-T_{rs}$ with no extra factor of two.

For $r\ne s$ and $M\le L^4$ the two cross terms cost $O(Ma^2\sum |c_j|)=o(d^{-1})$.
At the two centers the possible combinations have the form $(\pm r\pm s)\theta$ with nonzero multiplier of magnitude at most $2M$.
Factoring $2j^2-l^2$ for the nearest integer $l$ to $j\sqrt2$ gives separation $\gg 1/M$, preserved across both supports since $M^2a=o(1)$.
Cancellation in the first variable saves a factor $O(M^2a)$ against mass product $O(a^2)$.
This proves (8) throughout its stated range.

### Sampling and the mean of every comparison

The conditional densities are bounded by $6b$ and average to $\tau$ of density at most six.
Outside the gap the density of $\tau$ is at least one.
At most two strata include positive lengths of the gap, so their lengths and those of the other strata give $\sum_I |I|^2=O(1/b+a^2)=O(1/b)$.
The conjugate pairs and the real reciprocal pair give degree $2n+2$, reciprocal symmetry and total measure $\mu$ for either sign.
The angular separation gives chord distance at least $12a$ for circle roots, and the real roots stay a fixed distance from both centers.
All forbidden circle relations are countably many null events by absolute continuity, including the relations within a conjugate pair.
The real moduli exclude the remaining collisions and torsion relations.

For $r>s$ the logs of the larger moduli for the four real comparisons are $r\mu,r\mu,s\mu,-s\mu$.
For $r=s$ the two ordered distinct terms each supply $r\mu$.
The remaining real logarithms cost $O(1+|\log\mu|)$ since the smaller to larger modulus ratio is at most $e^{-\mu}$.
Both directions against circle roots supply $2n(r+s)\mu$ with total mean error $O(n)$ by the uniform radial logarithm bound, including the possible half-turn from a negative sign.

Summing the four circle signs for $i\ne j$ gives $2K_{rs}$.
Reflection in both variables gives $\int J_{rs}\,d\tau=-2T_{rs}$, hence the independent product average contributes $-4n^2T_{rs}$.
Removing the independent copies on the diagonal subtracts $2\sum_i\mathbb E K_{rs}(t_i,t'_i)$.
The actual diagonal contributes twice the sum-frequency logarithm and, for unequal powers, twice the difference-frequency logarithm.
Their aggregate mean is $O(n)$ since all retained multipliers are nonzero.

The exceptional strata cost $O((n/b)\log(2b))$ in the subtraction by the density bound and exponential tail.
On an ordinary stratum the density after multiplication by $M$ is $O(1+b/M)$ by counting inverse images.
This suffices for $M\ge b$.
For $M<b$ and $r\pm s\ne0$, proximity within $\delta$ requires the other sample multiplied by $r\pm s$ to lie within $\delta+O(M/b)$ of an integer.
Its averaged probability is $O(\delta+M/b)$ since the restricted mixture is dominated by $\tau$.
Multiplication by the conditional bound $\min(1,C\delta b/M)$ gives $O(\delta)$ on both sides of $\delta=M/b$.
Integrating the tail proves the required bounded absolute mean.
For the equal-power difference with $r<b$, the chord is $O(r/b)$ and the probability of circular distance below $(r/b)e^{-v}$ is $O(e^{-v})$.
Thus its mean logarithm is $\log(r/b)+O(1)$.
The omitted exceptional fraction times $\log b$ is bounded, so the subtraction gives precisely $2n\log^+(b/r)$ up to $O(n)$.
These computations give (10) uniformly.

### Concentration and the simultaneous choice

The two projections use $h_j^{rs}$ and $h_i^{sr}$ because $K_{rs}(t,u)=K_{sr}(u,t)$.
Conditioning on either endpoint kills $R_{ij}$.
Conditional Jensen and addition of independent diagonal copies for an upper bound give $\sum_{i\ne j}\mathbb E|R_{ij}|^4=O(n^2)$.
In a product of four residuals any index occurring once gives zero expectation, leaving at most four indices.
Fixing a factor leaves $O(n^2)$ choices for the other indices, including repeated or reversed pairs.
Averaging the four fourth powers therefore gives $O(n^4)$ for the residual sum's fourth moment.

Subtracting the uniform density in $J_{rs}$ gives (9) by the integral triangle inequality since $\|w-1\|_1\ll a+\sum |c_j|$.
The sum of individual fourth moments of the $nJ$ terms is $O(n^5 h^{O(1)}/d^2)$ by the average law.
Each omitted projection costs $O(\log(2b))$ pointwise by the conditional density bound.
The single-coordinate logarithms have total fourth moment sum $O(n)$ by the bounded average density.
Centering costs an absolute factor, and the independent fourth moment expansion costs at most $1+3n$ within each sum.
Combining the groups by the triangle inequality gives (13) with no independence assumption between groups.

For $M\le L^4$ the independent-copy double difference has conditional mean $R_{ij}$ given the original pair.
The argument shifts are $O(Ma)=o(\delta)$ for $\delta=d^{-1/6}$.
Away from both singularities the difference is $O(Ma/\delta)$.
The bad event has average probability $O(\delta)$ and the differences have bounded average fourth moment by the product average density.
Cauchy–Schwarz bounds the second moment contribution there by $O(\sqrt\delta)$.
Different unordered pairs have zero covariance by conditioning, and reversals cost at most a factor two.

Integrating near the singularities and integrating the derivative elsewhere gives the stated $L^1$ translation bound.
The image of $w$ under multiplication by $s$ has bounded density.
Since $1/(6b)\le |I|\ll a$, the oscillation of $J_{rs}$ on $I$ is $O(M|I|L)$.
The average squared length is $O(b^{-2})$ with equal sample counts.
Including the reverse projection, subtractions and single sums, I obtain
$$
\frac{\operatorname{Var} Z_{rs}}{n^2}
\ll L^8d^{-2/3}+d^{-1/12}+\frac{nL^{10}}{b^2}+\frac{L^2}{n}
\ll d^{-1/20}.
$$
Here $n/b^2=m^{-3}$.

The probability of any small-range failure at tolerance $d/L$ is $O(L^{10}d^{-1/20})$.
At tolerance $dM/h^2$ the fourth moment gives $O(h^{C_0+8}/M^4)$ per large pair, with at most $2M$ pairs at each maximum.
The tail sum is $O(h^{C_0+8}L^{-8})=o(1)$.
Intersecting both success events with the probability-one exclusions gives one deterministic list at each sufficiently large degree for every comparison at once.

### Inequalities and folded energy

For $r=s=k$ the real terms sum to $(2d-2)k\mu$.
The Fourier correction is $O(dh^{O(1)})=o(dL)$, and both tolerances are uniformly $o(d(L+k\mu))$ in their ranges.
This proves (2).
For $k\le d^{1/4}$ the second term is at least $(11/20+o(1))dL$, and above that threshold $k\mu/L$ tends uniformly to infinity.
Thus all discriminant logarithms are positive eventually.

For unequal powers through $Q$, the gain per degree is at least $(4n^2/d^2)10\log Q-O(1)-o(1)$.
For $M>Q$ the real main term per degree is at least $M\mu$ and $\log M=o(M\mu)$ uniformly by monotonicity of $\log M/M$.
Equations (6) and (8) suffice through $L^4$.
Above $L^4$ both $h^{O(1)}$ and $M/h^2$ are $o(M\mu)$.
This establishes (1), including $d j\log p\ge d(i+1)\log p$ for $r=p^i,s=p^j$ with $0\le i<j$.

For the fold $W(x)=x/\max(1,|x|)^2$, the disk distance comparison follows by subtracting squared moduli to get $(1-|x|^2)(1-|y|^2)$.
Exterior inversion divides the distance by $|x||y|$, and opposite sides give equality in the normalized comparison.
For $|u|\le1$ and $\rho=e^{-1/d}$ the difference $|1-\rho^2u|^2-\rho^2|1-u|^2$ equals $(1-\rho^2)(1-\rho^2|u|^2)\ge0$.
The absolutely convergent logarithm series therefore costs at most $d-1$ for damping the ordered distinct pairs and $d\log(2d)$ for the diagonal.
Adding $2(d-1)k\mu$ and subtracting the discriminant logarithm gives the bound in v9 (3), even when folded points coincide.

### Values on the circle and at one

Each stratum contributes at most $m$ times its oscillation to the discrepancy.
The truncated translates have variation $O(L)$, and the expected excess below $-3L$ is $O(d^{-3})$ per translate under the average law.
Truncation gives the upper estimate everywhere and is inactive at both centers.
The two real roots cost at most $O(1+\log h)$ in absolute logarithm on the circle.
The weighted coefficient bound controls the convolution with $g$ by $O(a)$.
On each nearby support arc of $f$, subtracting $\log a$ leaves an integrable rescaled logarithm with integral of absolute value $O(a)$.
On distant arcs the derivative bound and separate cancellation give the same order.
Since $mL=o(\sqrt d)$ this proves (16).

At zero in turns the contribution from $f$ improves to $O(a^2)$.
The contribution from each assigned pair is negative because $1/u-1/v>0$ for $u<v$.
The pair $(1,2)$ alone gives a negative term of magnitude $\gg n\sqrt{H\log Q/(Bd)}$ after multiplication by $2n$.
This dominates $mL+\log(2h)+na^2$.
Hence $\log|P(1)|<0$ and the root exclusions give $P(1)\ne0$.
The conjugate products are positive there.
The real factors give $-1<P(1)<0$ for $\varepsilon=1$ and $0<P(1)<1$ for $\varepsilon=-1$.

### Interpolation on the two arcs

The gap makes $\log|P|$ harmonic in both disks of radius $4a$.
The maximum principle for $P$ and its reversal adds at most $4da=4\sqrt d$ to the circle upper bound on the logarithm.
Subtracting the logarithm from a common upper bound gives a nonnegative harmonic function with central value $O(\sqrt d)$ by (16).
The radius $2a$ disk about each point of the inner disk lies in the larger disk, so the area means compare with factor four.
This gives the required inverse bound at both centers.

The coefficients of $R^{s_0}$ sum to one on at most $s_0p_0$ indices, giving kernel denominator at least $1/(s_0p_0)$.
For $\|t\|\ge1/p_0$ the geometric sum bounds $|R|$ by $1/2$.
On the remaining tail $5\eta\le p_0\|t\|\le1$ the sine quotient has limiting supremum below one for fixed $\eta$ whenever the interval is nonempty.
The logarithm of the normalization loss is $o(s_0)$.
The plateau half-width $\eta B_0$ thus gives the inner estimate.
The support has chord radius below $a/5$, so for $r_0\ge1/2$ the separation is at least $3ar_0/5$, enough for the outer bound.

The two translates of $\phi$ have disjoint support before convolution, and the probability kernel preserves the bound of one for their sum.
Translating the first indicator in the convolution gives total squared integral norm $4A_0$ for its sum of translates.
The second has squared integral norm $2B_0$.
Cauchy–Schwarz on the Fourier coefficients gives $\sqrt{4A_0}\sqrt{2B_0}/(2B_0)=\sqrt{2(1+\eta)}$ after the kernel multipliers of modulus at most one.

The Taylor polynomials at conjugate centers have conjugate coefficients, as do the translated Laurent kernels.
Consequently $F$ is real and takes value one at every nonzero root of $P$.
Cauchy's bound on radius $2a$ gives the inner remainder factor $(4/3)4^{-s_0}$ after extracting $e^{O(\sqrt d)}$.
Outside, $\max(1,r_0/2)/(200r_0)^2\le10^{-4}$.
Since $s_0/\sqrt d\to\infty$, the two products $J_\xi(1-PT_\xi)$ together satisfy (17).
With $N=s_0(p_0-1)$ the combined exponents lie in $[-N,d+s_0-1+N]$.
Thus $D=O(d\sqrt h)$, $D\mu/d=O(h^{-1/2})$, and summing the coefficient errors costs $O(d\sqrt h\,e^{-cs_0})=o(1)$.

The interpolation values ensure $F$ is nonzero.
For fixed $\eta$ the two central arcs have total length $2\eta B_0$ in turns, so
$$
m(F)\le 2\eta B_0\big(\log 2-\min(c,c_\eta)s_0\big)+e^{-cs_0}.
$$
This tends to $-\infty$ since $as_0\sim\sqrt h$.
Increasing the degree thresholds for $\eta=1/j$ secures $m(F)\le-j$ and coefficient error at most $1/j$ while retaining the absolute span bound.
This proves the limsup in (3) without requiring a uniform positive lower bound on $c_\eta$.

### Arithmetic limitation

The complete resultant inequalities are simultaneous numerical comparisons for a real root list.
C983 v3 supplies the comparison with expectations and C147 v225 supplies the numerical benchmark for a prime tower.
The proof uses neither the random law of C983 nor the arithmetic congruences of C147.
Already the resultant against $X-1$ has absolute value strictly between zero and one.
This excludes integral $P$ and shows exactly where a test against all cyclotomic polynomials would fail.
The construction leaves the original question for integer polynomials unresolved.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1036 v10 origin](../../claims/Yin_C_G1036_v10.md#origin) | I distinguished the earlier single-power and expectation tests from the new comparison. |
| [Finding](#finding) | [C1036 v10 statement](../../claims/Yin_C_G1036_v10.md#statement) | I checked all quantifiers, both real signs, (1) through (4) and the folded energy assertion. |
| [Finding](#finding) | [C1036 v10 frequencies](../../claims/Yin_C_G1036_v10.md#frequencies) | I checked the supply of primes, distinct positions, unreduced pairs and cross terms in (5) and (6). |
| [Finding](#finding) | [C1036 v10 density](../../claims/Yin_C_G1036_v10.md#density) | I checked the two mass changes, the radial limit, separation and (7) and (8). |
| [Finding](#finding) | [C1036 v10 sampling](../../claims/Yin_C_G1036_v10.md#sampling) | I checked the conditional laws, lengths, exclusions, root data and (9). |
| [Finding](#finding) | [C1036 v10 means](../../claims/Yin_C_G1036_v10.md#means) | I checked the ordered products, real terms, actual and subtracted diagonals and (10) through (12). |
| [Finding](#finding) | [C1036 v10 large](../../claims/Yin_C_G1036_v10.md#large) | I checked both projections, the fourth moment and the infinite tail of the probability bound. |
| [Finding](#finding) | [C1036 v10 small](../../claims/Yin_C_G1036_v10.md#small) | I checked the double difference, covariance, oscillations, (14) and the common realization. |
| [Finding](#finding) | [C1036 v10 resultants](../../claims/Yin_C_G1036_v10.md#resultants) | I checked uniform positivity, (2) and all three mixed ranges in (1). |
| [Finding](#finding) | [C1036 v10 one](../../claims/Yin_C_G1036_v10.md#one) | I checked truncation, the convolution bounds, (15) and (16) and the strict sign estimates. |
| [Finding](#finding) | [C1036 v10 interpolation](../../claims/Yin_C_G1036_v10.md#interpolation) | I checked both inverse disks, the joint coefficient estimate, (17), the span and the two limits. |
| [Finding](#finding) | [C1036 v10 limits](../../claims/Yin_C_G1036_v10.md#limits) | I checked the precise scope of the real example and its failure at the first cyclotomic polynomial. |
| [Finding](#finding) | [C1036 v9 statement](../../claims/Yin_C_G1036_v9.md#statement) | I checked the total measure convention and the exact damping and right side of (3). |
| [Finding](#finding) | [C1036 v9 average](../../claims/Yin_C_G1036_v9.md#average) | I checked radial domination, logarithmic tails and the fourth moments under integer multiplication. |
| [Finding](#finding) | [C1036 v9 moments](../../claims/Yin_C_G1036_v9.md#moments) | I checked conditional centering and the counting argument as adapted to unequal powers. |
| [Finding](#finding) | [C1036 v9 energy](../../claims/Yin_C_G1036_v9.md#energy) | I checked the ordered distance estimate and the harmonic comparison at the new radii. |
| [Finding](#finding) | [C1036 v9 plateau](../../claims/Yin_C_G1036_v9.md#plateau) | I checked the support, normalization and both kernel tails in (11) through (13) with the new parameters. |
| [Finding](#finding) | [C1036 v9 inverse](../../claims/Yin_C_G1036_v9.md#inverse) | I checked the Taylor error in (14) and the threshold argument applied to the two translates. |
| [Finding](#finding) | [C1036 v3 primes](../../claims/Yin_C_G1036_v3.md#primes) | I checked the binomial lower constant and dyadic upper estimate at the new window. |
| [Finding](#finding) | [C345 v987 layers](../../claims/Yin_C_G0345_v987.md#layers) | I checked the squarefree distance and damping calculation with the discriminant retained explicitly. |
| [Finding](#finding) | [C983 v3 statement](../../claims/Yin_C_G0983_v3.md#statement) | I checked the expectation quantifier and the normalized prime-power comparison in (1). |
| [Finding](#finding) | [C983 v3 mixed](../../claims/Yin_C_G0983_v3.md#mixed) | I checked which complete product is averaged at the end of the argument. |
| [Finding](#finding) | [C147 v225 tower](../../claims/Yin_C_G0147_v225.md#tower) | I identified the degree and algebraic unit hypotheses behind the arithmetic comparison. |
| [Finding](#finding) | [C147 v225 proof](../../claims/Yin_C_G0147_v225.md#proof) | I compared (9) with the asserted numerical bound for two powers of a common prime. |
| [Finding](#finding) | [Smy08 U003](../literature/Smy08/Yin_U003.md#smy08-discriminant-separation) | I checked the discriminant convention in Section 9 for the monic powered polynomials. |
| [Finding](#finding) | [JT26 U001](../literature/JT26/Yin_U001.md#polynomial-conventions) | I checked evaluation with multiplicities in the absolute resultant. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the probability measure and natural logarithm in the circle integral. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the derivation with the leading coefficient, boundary zeros and Laurent shifts. |
| [Finding](#finding) | [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the hypotheses and signs of the centered Jensen formula used in that derivation. |
| [Finding](#finding) | [R3404 v1](Yin_R_G3404_v1.md#finding) | I checked the prior coverage of the v9 moments, folded estimate and kernel constants. |
| [Finding](#finding) | [R3405 v1](Yin_R_G3405_v1.md#finding) | I checked the prior scope for the v9 inverse bound, Taylor approximation and limiting choice. |
| [Finding](#finding) | [R3389 v1](Yin_R_G3389_v1.md#finding) | I checked the earlier binomial estimate and the cost of higher powers in v3. |
| [Finding](#finding) | [R3394 v1](Yin_R_G3394_v1.md#finding) | I checked the earlier scope for the lower constant and dyadic sum in v3. |
| [Finding](#finding) | [R2283 v1](Yin_R_G2283_v1.md#finding) | I checked the earlier scope for the one-layer distance and diagonal estimates. |
