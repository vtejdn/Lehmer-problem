---
author: Yin
---

# Simultaneous resultants and interpolation for a real reciprocal polynomial

## Finding

I found no mathematical gap in (1)–(4) or the folded energy consequence of [C1036 v10](../../claims/Yin_C_G1036_v10.md#statement).
For either prescribed exterior sign, one list at each sufficiently large degree in the sequence works for every ordered pair of positive integer powers.
The strict inequality $0<|P(1)|<1$ excludes integer coefficients.
The conclusion concerns complete resultants and leaves simultaneous cyclotomic tests and the integer problem open.

I performed this initial independent proof review for Sheng Yin at 2027-01-01T18:42 UTC as an isolated agent with no role in developing the proof.
I checked the entire mathematical body of the working file `mathematics/claims/Yin_C_G1036_v10.md` with SHA-256 `FB12739B44981B68AA760B3226DFEA224508F768761B29A075652FF9D209F195`.
I formed my initial findings from that text and the cited mathematical arguments with assessment histories withheld.
I then compared the relevant input decisions, selected passages of the earlier reviews and the source evidence with the uses below.
I received no proposer discussion or defense and made no Task assessment.

### Frequencies and the gaps

I use the candidate's $n=m^5$, $b=m^4$, $d=2n+2$, $L=\log d$, $h=\log L$, $\mu=1/h$ and $a=d^{-1/2}$.
The central binomial lower estimate at $8B$ loses only $O(\sqrt B\log^2 B)$ from higher prime powers, and the dyadic upper sum through the first power of two at least $B$ costs at most $4B\log 2$.
Thus $(B,8B]$ supplies $\gg B/\log B$ primes, enough for $H\binom Q2$ with $B=Q^{20}$ and $H=Q^5$.
Each assigned position has a unique prime factor above $Q$ and a unique remaining multiplier.
Summing at most $HQ^2$ entries gives (5), with the weighted sum bounded by $O(aQ^{-11/2}\sqrt{\log Q})$.

For $r\ne s$ every same-prime contribution has negative sign.
When $M=\max(r,s)\le Q$, the $H$ indices $j=p$ assigned to the sorted pair alone contribute $-10\log Q$ to $dT^g_{rs}$, even for unreduced ratios.
For different primes, reduction of $r/s$ retains the unique large prime on each side.
Each side then has only two possible assigned positions, and each position pair determines at most one $j$.
These terms require $M>B$ and their total absolute cost after multiplication by $d$ is $O(B\log Q/H)=o(\mu M)$.

Each redistribution preserves mass on its own arc, and the changes have bounded variation since $\sum j|c_j|=o(1)$.
Subtracting the central phase and using variation give the two bounds on $\widehat f$.
Splitting at $1/(ak)$ gives (7), with the high frequency estimate alone giving $O(k^{-2})$ when $ak>1$.
Weighted Cauchy–Schwarz gives $d|T_{rs}|\le h^{O(1)}$ for all pairs.
For unequal powers through $L^4$, the cross terms cost $O(Ma^2\sum |c_j|)=o(d^{-1})$.
At the arc centers the frequencies are $\pm r\pm s$, all nonzero with magnitude at most $2M$.
Factoring $2j^2-l^2$ for the nearest integer $l$ to $j\sqrt2$ gives separation $\gg 1/M$, preserved across the arcs since $M^2a=o(1)$.
Subtracting the kernel at the first center thus costs $O(M^2a^3)=o(d^{-1})$ in the double integral.
The radial logarithm series passes to the limit by the integrable logarithmic majorant and absolute summability of the integrated coefficients.
Evenness gives the sign $-T_{rs}$ for the full density and the factor $-2T_{rs}$ for the mean of $J_{rs}$ under $\tau$.
The constant density contributes zero, so the uniform fourth norm of the translated logarithm times $2\|w-1\|_1$ gives (9).

### Sampling and the mean

The half-circle density is at most six and at least one off its single gap.
Every length $\lambda$ lies between $1/(6b)$ and $6a+1/b$, and at most two lengths exceed $1/b$.
Consequently $\sum\lambda^2=O(1/b+a^2)=O(1/b)$, even with a cut inside the gap.
Equal sample counts give the exact average law $\tau$ and each conditional density is bounded by $6b$.
The reflected pairs and the two real roots give a real monic reciprocal polynomial with measure $\mu$ and one exterior root.
The angular gaps give chord distance at least $12a$ for circle roots and the real pair stays a fixed distance from the two centers.
Moduli separate the real roots and their powers from the circle and from each other across different powers.
All remaining forbidden equalities and torsion conditions are countably many nontrivial linear congruences in continuous independent angles, including the two signs of one angle.

For $r>s$ the four real comparisons have larger log moduli $r\mu,r\mu,s\mu,-s\mu$.
Each correction lies between $\log(1-e^{-\mu})$ and $\log 2$, and the equal-power case retains two ordered comparisons with total leading term $2r\mu$.
The two directions between real and circle roots give $2n(r+s)\mu$ with $O(n)$ mean error by the uniform radial logarithm bound, including the half-turn for negative signs.
Distinct sample indices give $2K_{rs}$ per ordered pair.
Adding independent copies along the diagonal gives $-4n^2T_{rs}$ before subtracting $2\sum_i\mathbb E K_{rs}(t_i,t'_i)$.
The actual same-index terms have arguments $(r+s)t_i$ and, for unequal powers, $(r-s)t_i$, each with multiplicity two and bounded average absolute mean.

The exceptional strata contribute $O(m\log(2b))$ to the copy correction by integrating the tail $\min(1,Cb e^{-v})$.
Omitting their share of a possible $\log^+(b/r)$ term costs at most the same order.
On every other stratum multiplication by $M$ gives density $O((M/b+2)b/M)$ by counting preimages.
For $M\ge b$ this is bounded.
For $M<b$ and $r\pm s\ne0$, conditioning on the other point bounds the small-ball probability by $O(\min(1,\delta b/M))$.
The other point must itself land within $\delta+O(M/b)$ of an integer under multiplication by $r\pm s$.
Its average probability with the original weights is $O(\delta+M/b)$, so the product is $O(\delta)$, proving (12) even when the powers differ by one.
For $r=s<b$ the difference has size at most $r/b$ after scaling and density $O(b/r)$ modulo one.
The chord upper bound and the lower tail at $(r/b)e^{-v}$ give mean $\log(r/b)+O(1)$.
The subtraction therefore contributes $+2n\log^+(b/r)$ at equal powers, proving (10) with uniform $O(n)$ error.

### Deviations and simultaneous bounds

The two conditional projections use opposite orders of the exponents because $K_{rs}(t,u)=K_{sr}(u,t)$.
Averaging over the product laws with independent diagonal copies bounds the sum of residual fourth moments by $O(n^2)$.
A singleton index vanishes by conditioning, so each surviving product has at most four indices and each fixed ordered factor has $O(n^2)$ completions.
Bounding the product by the average of fourth powers gives $O(n^4)$ for the residual sum.
The linear projections have fourth moments summing to $O(n^5h^{O(1)}/d^2+n\log^4(2b))$ by (9) and the conditional density tail.
The single-coordinate terms contribute $O(n)$ to this sum.
Grouping by independent sample and expanding the fourth power costs at most the factor $1+3n$, giving (13).
There are $2M-1$ ordered pairs with maximum $M$, so the failure probability above $L^4$ at threshold $dM/h^2$ is $O(h^{C_0+8}L^{-8})=o(1)$.

For $M\le L^4$ the independent-copy double difference has conditional mean $R_{ij}$ given the original pair.
The displacement $O(Ma)$ is $o(\delta)$ for $\delta=d^{-1/6}$.
Away from both singularities its square is $O((Ma/\delta)^2)$.
The exceptional event has average probability $O(\delta)$ and the double difference has bounded average fourth moment by the product law estimate.
Conditional Jensen and Cauchy–Schwarz therefore bound the residual variance divided by $n^2$ by $O(L^8d^{-2/3}+d^{-1/12})$, allowing a factor two for reversed pairs since distinct unordered pairs are uncorrelated.
Integrating the two logarithmic singularities within $2|t|$ of zero and the derivative outside gives the stated $L^1$ translation bound.
The projected density is bounded, so the oscillation on each stratum is $O(M\lambda L)$ using $\lambda\ge1/(6b)$.
The mean square length is $O(b^{-2})$ with equal counts.
After division by $n^2$ the linear and single-coordinate variances thus cost $O(nL^{10}/b^2+L^2/n)=O(d^{-3/5}L^{10}+L^2/n)$.
These estimates imply (14) and the small-range failure probability $O(L^{10}d^{-1/20})$.
Consequently one list satisfies both deviation bounds and all almost sure exclusions.

At $r=s=k$ the leading terms combine to $(2d-2)k\mu$ and $2n=d-2$ multiplies the logarithmic correction.
The Fourier term is $O(dh^{O(1)})=o(dL)$, and both deviation bounds are uniformly $o(d(L+k\mu))$ in their ranges.
For $k\le d^{1/4}$ the correction per circle root is at least $(11/20)L+O(1)$, while above that cutoff $k\mu/L$ tends uniformly to infinity.
This proves (2) and positivity.
In the folded distance calculation the disk inequality follows from $(1-|x|^2)(1-|y|^2)\ge0$ inside, conjugate inversion treats two exterior points, and the comparison across the circle is equality.
Damping by $\rho^2=e^{-2/d}$ costs at most $1/d$ per ordered distinct pair since $|1-\rho^2u|^2-\rho^2|1-u|^2=(1-\rho^2)(1-\rho^2|u|^2)\ge0$ for $|u|\le1$.
Adding the diagonal costs at most $d\log(2d)$.
With $m(P_{[k]})=k\mu$ and the nonnegative discriminant logarithm this yields $E_d(P_{[k]})\le d(2k\mu+1+\log(2d))$.

For unequal powers through $Q$, the gain per degree is at least $10(1-2/d)^2\log Q-O(1)-o(1)$.
Above $Q$ the real terms per degree give at least $M\mu$ since $2n+2=d$.
Up to $L^4$ the possible Fourier loss is $o(M\mu)$ by (6) and (8).
Beyond $L^4$ both $h^{O(1)}$ and the allowed deviation per degree $M/h^2$ are $o(M\mu)$.
Since $M/(h\log M)$ tends uniformly to infinity for $M>Q$, these estimates give (1).
For $r=p^i,s=p^j$ with $j>i$, the gain $j\log p$ per degree includes $(i+1)\log p$ from the cited numerical comparison.
This comparison concerns the numerical bound for the complete product alone.

### Values on the circle and at one

Each stratum contributes at most $m$ times the oscillation to the discrepancy.
The truncation at $-3L$ has variation $O(L)$ and discarded mean $O(d^{-3})$ per logarithm by the exponential tail.
The gap permits the reverse bound at both centers, and the real factors cost $O(1+\log h)$ in absolute logarithm there.
The convolution with $g$ costs $O(a)$ by (5).
For $f$, subtracting $\log a$ on an arc whose center lies within $12a$ of the evaluation point gives $O(a)$ by rescaling, and on more distant arcs subtracting the kernel at the arc center gives the same bound by differentiation.
Together with $mL=o(\sqrt d)$ this proves (16).

At zero in turns the $f$ term improves to $O(a^2)$ before multiplication by $2n$.
Every assigned pair contributes $-(A_p/p)(1/u-1/v')<0$ to the convolution with $g$.
The primes for $(1,2)$ alone give magnitude $\gg n\sqrt{H\log Q/(Bd)}$ after multiplication, which is at least a constant times $\sqrt d\,Q^{-15/2}\sqrt{\log Q}$.
This dominates $mL+\log(2h)+na^2$, so $\log|P(1)|<0$.
Nontorsion excludes zero value, the conjugate products at one are positive, and the real factors give positive sign for $\varepsilon=-1$ and negative sign for $\varepsilon=1$.
This verifies (4) and the failure of integrality for both signs.

### Two translated interpolants

The maximum principle for $P$ and its reversal adds at most $4da$ to the logarithmic upper bound on the disks of radius $4a$.
The gap gives harmonicity there, and comparing disk averages at radii $2a$ and $4a$ costs a factor four for the nonnegative harmonic difference.
Thus the inverse on each smaller disk is bounded by $e^{O(\sqrt d)}$.

The squared coefficient sum of $R^{s_0}$ is at least $1/(s_0p_0)$ since the coefficients sum to one.
For $\|t\|\ge1/p_0$ the geometric sum gives $|R(e(t))|\le1/2$.
In the remaining tail $5\eta\le p_0\|t\|\le1$, the uniform sine quotient limit has supremum below one whenever this interval is nonempty.
As $\log(s_0p_0)=o(s_0)$, the central plateau error is exponentially small for fixed $\eta$.
The support chord radius is below $a/5$, so $r_0\ge1/2$ leaves distance at least $3r_0a/5$, sufficient for the factor $(200r_0)^{-2s_0}$.
The disjoint translates of $\phi$ sum to at most one before convolution with the probability kernel.
The sum of the two first indicators has squared integral norm $4A_0$, and the second indicator has squared norm $2B_0$.
Fourier Cauchy–Schwarz and division by $2B_0$ give $\sqrt{2A_0/B_0}$ for the coefficient bound of the sum.

Conjugation interchanges the Taylor polynomials and the translated Laurent factors, so $F$ is real and equals one at every nonzero root of $P$.
Cauchy's estimate at radius $2a$ gives the inner remainder factor $(4/3)4^{-s_0}$.
For $r_0\ge1/2$ the ratio $\max(1,r_0/2)/(200r_0)^2$ is at most $10^{-4}$.
Since $\sqrt d=o(s_0)$, the two errors together satisfy (17) with an absolute exponential rate.
The combined support lies between $-s_0(p_0-1)$ and $d+s_0-1+s_0(p_0-1)$.
Thus $D=O(d\sqrt h)$, $D\mu/d=O(h^{-1/2})$, and summing the uniform error over its possible coefficients costs $o(1)$.
The nonzero Laurent polynomial has integrable logarithm.
On total length $2\eta B_0$ its logarithm is at most $\log 2-\min(c,c_\eta)s_0$, and elsewhere it is at most $e^{-cs_0}$.
Since $as_0\to\infty$, fixed $\eta$ gives divergence to $-\infty$.
Taking increasing thresholds for $\eta=1/j$ preserves $m(F)\le-j$ and coefficient error at most $1/j$ with the same span constant, giving (3).

### Sources and limits of inspection

The cited source evidence is sufficient for the conventions and analytic input used here.
I checked the Haar probability normalization in the audit of Den09, arXiv v1, Section 1, pages 1–2, and accepted the centered Jensen formula in Hay59, TIFR electronic edition, Part I, Section 1.2, (1.2), pages 3–4, at the recorded scope.
Removing a Laurent monomial gives a polynomial nonzero at zero, and adding the interior corrections to its central logarithm gives the logarithm of the absolute leading coefficient plus the sum of positive log moduli with multiplicities.
Boundary zeros have integrable logarithms and zero correction.
The polynomial discriminant convention in Smy08, arXiv v2, Section 9, and the resultant convention made explicit in the audit of JT26, arXiv v1, Section 2, give exactly the two ordered products used here for monic lists.
I used the cited local source inspections and did not re-audit the original publications.
The earlier findings cited below served to check the scope of the inputs after my initial review.
The argument for unequal powers, the changed density and strata, and the two translates were checked directly for this version.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Origin](../../claims/Yin_C_G1036_v10.md#origin) | I checked the stated distinction between the single-power test, averages and the simultaneous comparisons. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G1036_v10.md#statement) | I checked both signs, all powers, the normalization, (1)–(4) and the energy assertion. |
| [Finding](#finding) | [Frequencies](../../claims/Yin_C_G1036_v10.md#frequencies) | I checked the prime supply, unique positions, signs, multiplicities and uniform bounds (5)–(6). |
| [Finding](#finding) | [Density](../../claims/Yin_C_G1036_v10.md#density) | I checked the local mass, variation, radial limits, center separation and (7)–(8). |
| [Finding](#finding) | [Sampling](../../claims/Yin_C_G1036_v10.md#sampling) | I checked the stratum lengths, laws, root exclusions, gap and projected kernel in (9). |
| [Finding](#finding) | [Means](../../claims/Yin_C_G1036_v10.md#means) | I checked all ordered contributions in (10), the diagonal correction (11) and the averaged estimate (12). |
| [Finding](#finding) | [Large powers](../../claims/Yin_C_G1036_v10.md#large) | I checked the asymmetric projections, fourth moments in (13) and the infinite union. |
| [Finding](#finding) | [Small powers](../../claims/Yin_C_G1036_v10.md#small) | I checked the independent copies, exceptional sets, linear oscillations, (14) and the finite union. |
| [Finding](#finding) | [Simultaneous inequalities](../../claims/Yin_C_G1036_v10.md#resultants) | I checked the uniform remainder, positivity and all three ranges for mixed powers. |
| [Finding](#finding) | [Value at one](../../claims/Yin_C_G1036_v10.md#one) | I checked the variation and tail estimates in (15), the bounds (16), strict size and sign. |
| [Finding](#finding) | [Interpolation](../../claims/Yin_C_G1036_v10.md#interpolation) | I checked the two disks, kernels, real coefficients, (17), span, coefficient cost and simultaneous limits. |
| [Finding](#finding) | [Limits](../../claims/Yin_C_G1036_v10.md#limits) | I checked the distinction between complete numerical products and arithmetic requirements. |
| [Finding](#finding) | [C1036 v3 primes](../../claims/Yin_C_G1036_v3.md#primes) | I checked the elementary central binomial and dyadic estimates used to choose the labels. |
| [Finding](#finding) | [C1036 v9 statement](../../claims/Yin_C_G1036_v9.md#statement) | I checked the total logarithmic root convention and the exact folded energy bound (3). |
| [Finding](#finding) | [C1036 v9 mean](../../claims/Yin_C_G1036_v9.md#average) | I checked the logarithmic majorant, zero mean and uniform fourth moments. |
| [Finding](#finding) | [C1036 v9 moments](../../claims/Yin_C_G1036_v9.md#moments) | I checked conditional centering and the singleton argument before applying them to two orders. |
| [Finding](#finding) | [C1036 v9 energy](../../claims/Yin_C_G1036_v9.md#energy) | I checked the squarefree estimate using the numerical discriminant bound and the harmonic comparison. |
| [Finding](#finding) | [C1036 v9 kernel](../../claims/Yin_C_G1036_v9.md#plateau) | I checked (11)–(13) at the new scales and for each translated center. |
| [Finding](#finding) | [C1036 v9 inverse](../../claims/Yin_C_G1036_v9.md#inverse) | I checked the two Taylor ranges in (14) and the slow choice of the plateau width. |
| [Finding](#finding) | [C345 v987 layers](../../claims/Yin_C_G0345_v987.md#layers) | I checked the pointwise distance inequalities and the damping cost for one monic squarefree layer. |
| [Finding](#finding) | [C147 v225 comparison](../../claims/Yin_C_G0147_v225.md#proof) | I compared the numerical threshold in (9) for powers of one prime. |
| [Finding](#finding) | [C983 v3 context](../../claims/Yin_C_G0983_v3.md#statement) | I checked the expectation and the normalized prime-power comparison in (1). |
| [Finding](#finding) | [Bounded length context](../../strategies/Yin_S_G0100.md#integral) | I used the cited coefficient budget question only to identify the scope of the obstruction. |
| [Finding](#finding) | [Smy08 discriminant](../literature/Smy08/Yin_U003.md#smy08-discriminant-separation) | I checked the Section 9 polynomial convention and absolute ordered product. |
| [Finding](#finding) | [JT26 resultant](../literature/JT26/Yin_U001.md#polynomial-conventions) | I checked the Section 2 convention and the audit’s explicit monic evaluation product. |
| [Finding](#finding) | [Den09 normalization](../literature/Den09/Yin_U001.md#mahler-measure) | I checked natural logarithms and the Haar probability integral in Section 1. |
| [Finding](#finding) | [Den09 root calculation](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the local deduction with the leading coefficient, Laurent shifts and circle zeros. |
| [Finding](#finding) | [Hay59 Jensen formula](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the centered formula (1.2) and the boundary-zero convention at the recorded scope. |
| [Finding](#finding) | [R3389](Yin_R_G3389_v1.md#finding) | I compared the prior scope for the binomial and dyadic prime estimates of C1036 v3. |
| [Finding](#finding) | [R3394](Yin_R_G3394_v1.md#finding) | I checked the earlier coverage of the loss from higher prime powers in C1036 v3. |
| [Finding](#finding) | [R2283](Yin_R_G2283_v1.md#finding) | I compared the squarefree distance and damping calculation for C345 v987. |
| [Finding](#finding) | [R3404](Yin_R_G3404_v1.md#finding) | I checked the earlier scope for the logarithmic moments, energy and single kernel of C1036 v9. |
| [Finding](#finding) | [R3405](Yin_R_G3405_v1.md#finding) | I compared the earlier centering, folded distance, cutoff and Taylor checks for C1036 v9. |
