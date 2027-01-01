---
author: Yin
---

# Independent review of the simultaneous cyclotomic inequalities for a real reciprocal polynomial

## Finding

I found no mathematical gap in the full [statement of C1038 v1](../../claims/Yin_C_G1038_v1.md#statement), its proof of (1) through (3) or its stated arithmetic limitations.
The construction gives one real polynomial for all the indicated powers and orders at each sufficiently large even degree for each fixed $0<\mu<1/10$.
The nonintegral trace excludes integer coefficients.
This finding covers the intermediate comparison only and gives no Task verdict.

I performed this review at 2027-01-01T18:55 UTC as an isolated agent for Sheng Yin with no role in developing the proof.
I checked the entire working file `mathematics/claims/Yin_C_G1038_v1.md` with SHA-256 `09D3C6D8E5379EF998D8B4D9D682D63417FECE71B74001437E1E3FB0A3603ED2`.
I formed my initial findings from that text and the cited mathematical arguments with assessment histories withheld.
I then checked the relevant input decisions, earlier findings and local source evidence at the interfaces listed below.
I received no proof-development discussion or author defense.
I checked the new estimates directly, including the changes to the earlier sampling argument.

### Orders and omitted pairs

The root formula includes the logarithm of the absolute leading coefficient and all multiplicities.
Here monicity and the sole exterior root give $m(P)=\mu$.
For any $j,r$ the orders $h$ with $h/\gcd(h,r)=j$ divide $rj$ and include $rj$ itself.
The roots of $\Phi_j(X^r)$ are exactly the primitive roots of these orders, each simple by the derivative of the power map.
Thus $W_j(r)$ is a nonempty sum of positive $W_h(1)$ once (5) holds.

I checked the normalization of (9) before estimating its error.
The absolute discriminant uses each ordered distinct pair once.
The mixed resultant includes every ordered pair.
The inverse pairs give $W(a(r+s))$ after extracting powers of the moduli whose product is one.
The identical indices contribute $W(a|r-s|)$ only for $r\ne s$.
For equal exponents the discriminant has already excluded these indices, so $W(0)=0$ merely records an empty contribution.
Nontorsion keeps the two exclusions disjoint.
On the remaining pairs the homogeneous divisor factorization and finite inversion give exactly $B_j$ after division by $d$.
In particular no factor from $\Phi_j(X,X)$ enters the equal-power transform.

The two linear terms removed after inversion sum to $2M\mu\varphi(j)/d$.
Relative to $M\varphi(j)/d$, the error allowed by (5) is at most a fixed multiple of $M^{-9/100}j^{-9/100}\tau(j)^2$, uniformly bounded by (4) and its divisor estimates.
For large $d$ the correction therefore fits within the margins below uniformly in all three indices.

Under multiplication by $a$ the reduced ratio stays fixed, the gcd scales by $a$ and $g_d$ scales by $a$.
For $j>1$ the transform of $a^{-\eta}$ is a product of factors $-p^{-(b-1)\eta}(1-p^{-\eta})$ over $p^b$ exactly dividing $j$.
One such factor costs at most $\eta\log j$ and two cost at most $\eta^2\log^2 j$.
The transform of $\log a$ is supported on prime powers by summing $\log p$ once per power dividing $j$.
Since $\tau(j)\ll j^{1/100}$ and $\varphi(j)\ge j/\tau(j)$, the constant in (4) is absolute.
The mixed error and the transformed gcd term each cost at most $\mu(r+s)\varphi(j)/16$ for $j>1$, leaving more than (7).
At $j=1$ the extra mixed term is nonnegative and is at least $B/2$ for $M\le Q$.
For $M>Q$ the choice of $Q$ leaves the margin $\mu M/4$ in (8).

For equal powers the main term is at least $30k\mu\varphi(j)/16$.
At orders with multiple prime divisors the transformed correction costs at most $8\eta\log^2 j$.
At $j=p^b$ a loss of $\log p\le k\mu\varphi(j)/2$ still leaves the asserted bound after the error in (6).
The opposite inequality bounds $j$ and then $k$ at fixed $\mu$, so the limit $7\log p$ suffices simultaneously on the exceptional finite set.
At $j=1$ the bounded supremum of $\log k-\mu k/2$ permits a single choice of $n$ sufficiently large despite the constant $A$.
These margins give (1) after the exclusions and give (2) and (3) for the complete products.
Summing the positive primitive increments over the nonunit divisors of a further common power gives strict increase.

### Prescribing the Fourier coefficients

Each reduced pair uses a given index at most twice, with each mass bounded by $BQ^\eta/(Z_\eta i^\eta)$.
Shrinking $\eta$ ensures $8/\eta>2Q^2 BQ^\eta$ while preserving the previous requirements.
The remaining mass at every index is positive.
On the diagonal the multiples $i=kj$ give exactly the first sum of (11).
For unequal powers the reduced ratio determines the coprime pair, and each eligible $t=lj$ contributes $-\lambda/j$ once for the ordered pair.
The errors are bounded by $A+B$ before weighting, so dividing by $M^{3/4}$ reduces the choice of $T$ to finitely many convergent sums.

The binomial lower estimate at $8P_0$ and the dyadic upper bound $4P_0\log 2$ at $P_0$ supply $\gg P_0/\log P_0$ primes.
This dominates any fixed multiple of $H$ since $2/3-5/8=1/24$.
Each assigned prime pair contributes zero to $\sum u_p/p$ and $2\lambda/H$ to $d\sum u_p^2/p$.
Thus opposite signs give exact linear cancellation and preserve the quadratic mass.
Each independent sign multiplies at most four cosines with coefficients $O_\mu(d^{-23/48})$.
Pairing the surviving factors in the twenty-fourth moment gives $O_\mu((Hd^{-46/48})^{12})=O_\mu(d^{-4})$.
The grid failure bound is $O_\mu(d^2 d\,d^{-4})$, and the derivative bound costs $O_\mu(d^{-1})$ in interpolation.
The fixed initial coefficients also tend uniformly to zero.

For $M<P_0/(2R+2T)$ a large prime in just one frequency survives reduction of the ratio, which is impossible.
With a shared prime the summation index is divisible by that prime, and the remaining divisibility conditions give (11) exactly for the prime terms.
The initial block contributes $O_\mu(d^{-1})$ to $dT_{rs}$.
Above the cutoff $M$ eventually exceeds $R,T$, so $M\mid pi$ forces $p\mid M$ and determines the unique large prime.
At most two positions remain for $Mj$, giving $d|T_{rs}|\ll_\mu d^{1/24}$ against $M^{3/4}\gg_\mu d^{1/2}$.
For $k<P_0$ each contributing index $i$ of a prime instruction supplies $\pm(k/i)\sum_p u_p/p$ to the linear sum, leaving only the initial block.
For $k\ge P_0$ the two-position bound gives $O_\mu(d^{25/48})=o(k^{17/20})$ uniformly.

### Single-coordinate estimates and the order of choices

The conditional densities are bounded by $3n$ on intervals of length between $1/(3n)$ and $1/n$.
The equal mixture of their average law and its reflection has density $w$.
In the radial logarithm series the bound from C1036 v9 follows from $|1-\rho e(t)|^2=(1-\rho)^2+\rho|1-e(t)|^2$ for $\rho\ge1/2$, with a bounded logarithm below that range.
This gives an integrable fourth power majorant and justifies taking the limit in each integral.
Orthogonality leaves $\mathbb E N_k=-(d-2)\sum_j c_{kj}/j$.

For $k<n$ at most $O(k)$ intervals meet the near region and at most $O(k)$ occur in each distance band of width $1/n$.
On a near interval the density after multiplication is $O(n/k)$, giving tail $O(e^{-v})$ below $\log(k/n)-v$ by the chord bound.
The upper deviation from $\log(k/n)$ is bounded there.
In band $l\ge2$ the derivative gives oscillation $O(1/l)$, summable after taking either the second or fourth power.
For $k\ge n$ the bounded average density gives total moments $O(n)$.
Independence gives (15) with an absolute constant, and $\sum k^{-6/5}<\infty$ permits choosing $K$ before $C_2,R$.

In (17) grouping the product of the two summation indices as $h$ gives the weight $h^{-1}\sum_{l\mid h}\mu_{\rm M}(l)$, selecting exactly $T_k$.
The real-root correction has absolute value at most $2|\log(1-e^{-\mu})|$, and (14) eventually costs at most $k^{17/20}$.
Thus $C_3$ is independent of $C_2,R$.
For $j\le R$ inversion leaves $C_2j^{9/10}$ against $O(C_3j^{86/100})$, so $C_2$ can be chosen independently of $R$.
For $j>R$ the truncated contribution costs $O(C_2j^{92/100})$, dominated by $\mu\varphi(j)\gg\mu j^{99/100}$ for large $R$.
This fixes the initial block before $d$ grows and proves both parts of (5) throughout the event (16).

### The equal-power correction

Reflection gives $J_{rs}(t)=-2\sum_j c_{sj}\cos(2\pi rjt)/j$ and its average is $-2T_{rs}$.
The four signs at distinct indices give $2K_{rs}$, hence the independent product contributes $-4n^2T_{rs}/d$ before subtracting independent copies on the same interval.
The actual same-index terms have multiplicity two at $r+s$ and also at $r-s$ when nonzero.
Their normalized means and the remaining radial means against circle roots are uniformly $o(1)$ by the zero circle means and uniform convergence of $w$.
For $r>s$ the four real comparisons have leading logarithms $\mu$ times $r,r,s,-s$.
Reversing the exponents gives the same total $2M\mu$, and at equality the two surviving terms contribute $2r\mu$.
The combined leading term from these comparisons and those between real and circle roots is $(2n(r+s)+2M)\mu/d=g_d(r,s)\mu$.
The real pair contributes a further $O_\mu(1/d)$ because each remaining distance factor lies between $1-e^{-\mu}$ and two.

For the copies with $r\pm s\ne0$, multiplication by $M\ge n$ gives bounded density.
For $M<n$ the conditional bound times the probability of the necessary location of the other point is $O(\min(1,un/M)(u+M/n))=O(u)$.
The resulting uniform logarithmic tail permits truncation, coalescence of the two points at fixed powers and passage to the uniform half-circle mean zero.
For the equal-power difference the same density estimate at scale $k/n$ gives mean $-\log^+(n/k)+O(1)$.
At fixed $k$ each rescaled interval has density converging uniformly to one and chord asymptotic $(\pi k/n)|v-v'|$ off the diagonal.
The constant logarithmic term integrates exactly against each probability law, and $2\int_0^1(1-x)\log x\,dx=-3/2$ gives the remaining limit.
Subtracting the copies therefore adds $\log n-\log k+3/2-\log\pi$ up to $o(1)$ since $2n/d=1-2/d$.
Replacing the positive part for $k>n$ costs at most $\log k$.
The bound $O_\mu(1+\log M)$ and convergence at each fixed pair imply the uniform weighted error in (20).

### One realization for every power

The second conditional mean reverses the exponents because $K_{rs}(t,u)=K_{sr}(u,t)$.
Averaging with independent diagonal copies and applying Jensen gives $\sum_{i\ne j}\mathbb E|R_{ij}|^4=O(n^2)$.
A singleton index vanishes by conditioning, so a surviving product has at most four indices and each fixed ordered factor admits $O(n^2)$ completions.
Bounding each product by the average of the fourth powers gives fourth moment $O(n^4)$ before normalization.
At fixed powers continuous truncation has vanishing oscillation on all rectangles, and the averaged squared truncation error is controlled by the circle $L^2$ error even after centering.
Only identical and reversed ordered pairs contribute to the variance, giving $o(n^2)$ before normalization.

The omitted projections $h_i$ cost $O(\log(2n))$ each by integrating the tail bounded by $\min(1,Cne^{-v})$.
For $s<P_0$ the prime terms of $J_{rs}$ have denominator at least $P_0$ and total size $O_\mu(Hd^{-23/48}/P_0)=O_\mu(d^{-25/48})$.
For $s\ge P_0$ the two-position bound gives $O_\mu(d^{-23/48})$.
The reversed projection satisfies the corresponding estimates in $r$.
The normalized projection variance for fixed powers is $O_\mu(nd^{-50/48}+n^{-1}\log^2(2n))=o(1)$.
The independent sum estimate bounds the normalized fourth moments by $O_\mu(1)$ for $M<P_0$ and $O_\mu(d^{1/12})$ for $M\ge P_0$.
The remaining random terms can be grouped by sample and have total individual fourth moments $O(n)$.
Combining these bounds requires no independence between the groups.

There are $2M-1$ ordered pairs with maximum $M$.
After the threshold in the simultaneous estimate is raised to the fourth power, the intermediate tail costs $O_{\mu,c}(\sum_{M>K_0}M^{-2})$ and the high tail costs $O_{\mu,c}(d^{-7/12})$.
Equation (21) handles the finite remainder.
In (20) the quadratic term is $-(2n/d)^2dT_{rs}$, so (13) and boundedness of $D_{rs}$ justify replacing it by $-D_{rs}$ in the weighted norm.
After division by $M^{3/4}$, the truncation in (11) and the random deviation each cost at most $\delta/4$, leaving $\delta/2$ for the vanishing errors.
This event of probability tending to one intersects (16), whose probability is at least $3/4$.

Absolute values force the real representative's exponent to vanish in any torsion relation.
For each remaining nonzero integer vector, conditioning on all angles except one with nonzero coefficient leaves a continuous variable with only countably many forbidden values.
The countable union includes torsion, repetitions and collisions under powers.
Conditioning on all but one angle also excludes integral trace almost surely by strict monotonicity of the cosine on the open half circle and countability of the integers.
One may therefore choose the required samples and then take $\mu$ decreasing to zero with strictly increasing degrees.

### Arithmetic and source scope

For a genuine irreducible monic reciprocal integer polynomial the roots are conjugate units of equal positive height under the nontorsion hypothesis.
A relation $x^r y^s$ equal to a root of unity implies $|r|h(x)=|s|h(y)$ by invariance under torsion and the power rule.
Thus a nontrivial two-root relation would identify powers of two distinct conjugates after possible inversion, contradicting preservation of degree for different inverse pairs.
This checks pairwise independence in the arithmetic comparison.
The real construction has the stated simultaneous independence for a full set of representatives.
The single and restricted ordered products are nonzero algebraic integers fixed by Galois because the cyclotomic coefficients are integral and inversion commutes with the action.
Their absolute values are at least one.
For $r=p^i,s=p^b$ with $b>i$ the model's complete resultant bound gives $db\log p\ge d(i+1)\log p$.
The congruence for adjacent powers telescopes modulo $p^{i+1}$, since the powering map on coefficients has the form $c_t^p+pH_t(c)$ with integral $H_t$ and raises each positive congruence exponent by at least one.
Taking the norm of the resulting nonzero integral quotient at a root yields the factor $p^{d(i+1)}$ in the arithmetic comparison.
It concerns the complete product.
The extra bound on $B_1$ is a feature of the model and supplies no residue identity or individual factor estimate.

I found the recorded local source evidence sufficient for the uses below.
I accept the stated conventions, the centered Jensen formula including boundary zeros, the cyclotomic factorization and integrality, the height facts and the characteristic-zero fixed-field result at those scopes.
I did not reexamine the original publications or independently audit their proofs.
I consulted [R3404](Yin_R_G3404_v1.md#finding) and [R3405](Yin_R_G3405_v1.md#finding) on the radial bounds and [R3412](Yin_R_G3412_v1.md#finding) and [R3414](Yin_R_G3414_v1.md#finding) on the earlier prime count, copy subtraction and centering.
The earlier reviews cover their own fixed inputs.
The earlier expectations and the earlier construction with $0<|P(1)|<1$ provide context.
The estimates here establish neither a uniform gap nor arbitrarily small positive measures for integer polynomials.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1038 v1 context](../../claims/Yin_C_G1038_v1.md#origin) | I checked how the two earlier comparisons differ in their quantifiers and tests at one. |
| [Finding](#finding) | [C1038 v1 statement](../../claims/Yin_C_G1038_v1.md#statement) | I checked the root conditions, total measure, every order and power in (1) through (3), strict increase and trace. |
| [Finding](#finding) | [Error scales](../../claims/Yin_C_G1038_v1.md#plan) | I checked the divisor estimates, normalization and order of choices in (4) through (6). |
| [Finding](#finding) | [Primitive orders](../../claims/Yin_C_G1038_v1.md#inversion) | I checked (7) through (9), all prime and composite cases, both exclusions and the uniform margins. |
| [Finding](#finding) | [Quadratic terms](../../claims/Yin_C_G1038_v1.md#profiles) | I checked the mass available at each index, the two sums in (11) and the finite truncation. |
| [Finding](#finding) | [Prime indices](../../claims/Yin_C_G1038_v1.md#density) | I checked disjointness, the paired signs, positivity of the density and uniform estimates (12) through (14). |
| [Finding](#finding) | [Sampling](../../claims/Yin_C_G1038_v1.md#sampling) | I checked the conditional laws, independence modulo torsion, trace and the Fourier mean of the single sum. |
| [Finding](#finding) | [Single products](../../claims/Yin_C_G1038_v1.md#linear) | I checked (15) through (18), the absolute choice of the probability constant and inversion across the cutoff. |
| [Finding](#finding) | [Means](../../claims/Yin_C_G1038_v1.md#means) | I checked all ordered contributions, the copy subtraction, the constant at equality and uniformity of (19) and (20). |
| [Finding](#finding) | [Fluctuations](../../claims/Yin_C_G1038_v1.md#deviations) | I checked conditional centering, both projections, the variance limit and the two fourth moment bounds. |
| [Finding](#finding) | [Simultaneous choice](../../claims/Yin_C_G1038_v1.md#simultaneous) | I checked the countable union, the shared event, the tolerance in (6) and the sequence of degrees. |
| [Finding](#finding) | [Arithmetic limits](../../claims/Yin_C_G1038_v1.md#limits) | I checked degree preservation, pairwise independence, integrality of the products and the limits of the congruence comparison. |
| [Finding](#finding) | [C983 v3 statement](../../claims/Yin_C_G0983_v3.md#statement) | I checked the expectation quantifier for the earlier random lists as context. |
| [Finding](#finding) | [C1036 v9 statement](../../claims/Yin_C_G1036_v9.md#statement) | I checked the natural logarithm, probability measure and total root formula including the leading coefficient. |
| [Finding](#finding) | [C1036 v9 logarithms](../../claims/Yin_C_G1036_v9.md#average) | I checked the radial majorant, zero mean and uniform fourth moments. |
| [Finding](#finding) | [C1036 v10 statement](../../claims/Yin_C_G1036_v10.md#statement) | I checked the ordered product conventions and the earlier complete comparisons and value at one. |
| [Finding](#finding) | [C1036 v10 prime interval](../../claims/Yin_C_G1036_v10.md#frequencies) | I checked the prime count with the lower endpoint replaced by the present scale. |
| [Finding](#finding) | [C1036 v3 prime estimates](../../claims/Yin_C_G1036_v3.md#primes) | I checked the binomial lower bound, higher prime powers and dyadic upper bound used for that count. |
| [Finding](#finding) | [C1036 v10 mean](../../claims/Yin_C_G1036_v10.md#means) | I checked the multiplicities and (12) with one sample per interval, no exceptional intervals and division by the degree. |
| [Finding](#finding) | [C1036 v10 centering](../../claims/Yin_C_G1036_v10.md#large) | I checked the two conditional projections and the fourth moment count for ordered pairs. |
| [Finding](#finding) | [C147 v225 hypotheses](../../claims/Yin_C_G0147_v225.md#tower) | I checked the nontorsion unit and the degree condition on the prime powers in the comparison. |
| [Finding](#finding) | [C147 v225 resultant](../../claims/Yin_C_G0147_v225.md#proof) | I checked the modulus, norm and degree factor in (9) for complete resultants. |
| [Finding](#finding) | [C911 v1 congruence](../../claims/Yin_C_G0911_v1.md#digits) | I checked the adjacent congruence (3) used to telescope the prime power comparison. |
| [Finding](#finding) | [Bel17](../literature/Bel17/Yin_U001.md#bel17-u001) | I checked the recorded statements from the 2017 notes, pages 3 and 6 to 7, for primitive roots, divisor factorization and integral coefficients before homogenizing. |
| [Finding](#finding) | [Smy08 height](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I checked the arXiv v2 absolute height convention and the zero height criterion for nonzero algebraic units. |
| [Finding](#finding) | [Mil22](../literature/Mil22/readme.md#finite-splitting-field) | I checked the recorded 2022 book statements of Theorem 3.10 and Remark 3.14 for the rational fixed field and the conjugate orbit. |
| [Finding](#finding) | [Den09 normalization](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the arXiv v1 Section 1 convention of Haar probability and natural logarithms. |
| [Finding](#finding) | [Den09 root sum](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the recorded deduction from Jensen with all multiplicities and boundary zeros. |
| [Finding](#finding) | [Hay59](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the applicability of the TIFR electronic edition, Part I, (1.2), pages 3 to 4, to the nonzero linear factors. |
| [Finding](#finding) | [Smy08 discriminant](../literature/Smy08/Yin_U003.md#smy08-discriminant-separation) | I checked the arXiv v2 Section 9 squared difference convention for monic polynomials. |
| [Finding](#finding) | [JT26 resultant](../literature/JT26/Yin_U001.md#polynomial-conventions) | I checked the product evaluation in the arXiv v1 Section 2 convention for monic inputs. |
