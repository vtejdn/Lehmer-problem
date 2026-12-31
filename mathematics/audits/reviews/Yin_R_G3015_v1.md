---
author: Yin
---

# Late power sums, rational corrections and the depth of the discriminant test

## Finding

At `2026-12-31T02:38` UTC I independently reviewed the entire working version of [C1006 v10](../../claims/Yin_C_G1006_v10.md#statement) for Sheng Yin.
The SHA-256 of the complete file was `70E1BDD32CCE61566745711A34BBE37774B8A17D1B8BD0A14DE9B96F1BAFCBF7`.
I found no mathematical gap in (1)–(8) or their stated consequences under the given hypotheses.
The example has measure zero and passes the uniform test up to the asserted depth with an artificial positive budget.
Its collision at the growing power $Q$ prevents an application of the distinct-power bound there.

I worked in a separate context as the delegated reviewer and took no part in developing the proof.
The assignment identified the objective, earlier adoptions and the checks requested for this version.
I formed my initial findings from the candidate and the cited mathematical passages with assessment histories withheld, before consulting the selected decisions, prior review findings and source inspection reports.
I then checked the relevant decisions, the norm calculation behind C933 v35 and the scope of its review in R1890.
I used no development dialogue or author defense.
This finding covers the intermediate claim only.

### A single choice of prime orders

Write $\beta=(1-a)/a$, so $3/4<\beta<1$ and $n\sim 10^{-5}X^\beta$.
The prime estimate with modulus one gives a main term at least $0.01X/\log(1.42X)$ in each of the three intervals, with error $O(X/\log^2 X)$.
The exponent bound gives $n=o(X)$, $d\asymp nX=o(X^2)$ and $B\asymp X$.
The ceiling costs at most four in (9), and $3\sqrt{2\cdot10^{-5}}<0.02$.
Each prime contributes its complete grid with the identity removed, which gives simple disjoint root lists, integral reciprocal factors and zero measure.
Every positive power below $X$ permutes each list.
The arc count loses at most three per list, giving discrepancy at most $3N/d$.
The geometric sum for that list is $q\mathbf 1_{q\mid j}-1$.
For fixed $C>0$ one has $Cd<X^2$ eventually, so at most one order divides each index from $1$ to $Cd$.
This gives $|t_j|/d\le(N+1.42X)/d=O_C(1/n)$.

For each allowed ratio $q_s/u$, its distance from the integers is at least $0.13$ and that of its double is at least $0.26$.
Two exclusions by the same $u$ would give distance at most $0.04X/u$ for one of these numbers.
Thus the other distinguished prime and a prospective prime from $I_2$ together remove at most two of the three candidates.
There are at most $3^{4L+2}=O((\log X)^{4\log_2 3})$ choice lists, leaving more than $n$ primes in some class eventually.
This selects $S$ before $\delta$ is fixed.
For any fixed $\delta$, the ratio $M/(nX)$ stays in a compact subinterval of $(0,\infty)$ uniformly over the allowed $M$.
The dyadic range therefore contains the first $Y_\ell\ge5M/4$ eventually, and $Y_\ell<5M/2$.
The shift by less than $3q_s$ and both end margins in (11) fit since $X=o(M)$.
The separation exceeds $3B+1$, so both centers have the required isolation, including the last index of the row used for subtraction.

### Rank and the costs of approximation

For either distinguished prime $q$ and its center $m$, the index $m-u+i$ hits the single exceptional term precisely when $u=i$ for $0\le u,i\le B$.
Subtracting the row at $m+B+1$ leaves $q I_h$.
At least one such scalar survives in every characteristic.
For maximum entry error $e$, the Frobenius norm of $q I_h-D_mV$ is at most $2he$ and at least $q\sqrt{h-s}$ by restriction to the kernel of $D_mV$.
This gives (3) for every stated $s$, including zero.
Each nonzero exponential node contributes rank at most one, and a zero node contributes zero since $j\ge M$.
For $s\le B/2$ the lower bound is at least $X/(2\sqrt{2h})$, of order $\sqrt B$.

The same square in $R$ is $(q/m)I_h$.
Each nonzero entry is bounded by $1.42X/M=O_\delta(1/n)$, and its denominator divides the least common multiple through $\lfloor3d/(\delta X)\rfloor$ simultaneously for all the allowed windows.
The logarithmic cost is $O_\delta(n)$.
Removing $R$ leaves exactly $-N/(j+i)$.
The $k$ separated terms of the geometric expansion leave absolute error $N(i/j)^k/(j+i)$, including the empty expansion at $k=0$ with zeroth power one.
This error is at most $(N/M)(B/M)^k$, and bounding the operator norm by the Frobenius norm contributes the factor $\sqrt{(2M-B+1)h}$.

For $3X<p\le3M-B$ prime with $p\nmid b_A$, one has $p>B,N$ and $p^2>3M$ uniformly eventually.
If $p<M+B$, the first multiple $m=vp$ at or above $M+B$ is below $2(M+B)\le3M-B$ since $M\ge3B$ eventually.
Otherwise $m=p$ works.
Now $v=O_\delta(n)<X<p$, and $p$ exceeds every order, so $t_m=-N$.
The denominators of $pF$ are prime to $p$, and $pA$ vanishes modulo $p$.
The square on rows $m-u$ reduces to $-(N/v)I_h$ since $|i-u|\le B<p$.
The invertible reduction gives full rational rank and forces $x\equiv0\bmod p$ for integral $x$ with $(F-A)x$ integral.
A single denominator for a rank loss must therefore contain every prime in that interval.

The logarithm of the least common multiple through $\lfloor y\rfloor$ is $\psi(y)$.
Removing the higher prime powers costs at most $\sqrt y\log y$, so the sum of prime logarithms is also $y+o(y)$.
The interval above contributes $3M+o(M)$ since $X+B=o(M)$ uniformly for fixed $\delta$.
Taking $A=F$ costs at most $\psi(3M)=3M+o(M)$ and gives rank zero.
Taking $A=0$ and $A=R$ costs $o(M)$, proving both full ranks.
The geometric approximation gives no guarantee of a small common denominator.

### Distinct powers and the energy estimate

For a monic strict record, additivity and nonnegativity on integer factors exclude reducibility, and a zero root would also violate strict decrease.
For a root $\alpha$, set $K_0=\mathbb Q(\alpha)$ and $L_0=\mathbb Q(\alpha^r)$.
If $L_0$ were proper, the algebraic integer $\gamma=\mathrm N_{K_0/L_0}\alpha$ would have degree below $d$.
The extensions of any embedding of $L_0$ give a common modulus on $\alpha$ because their $r$-th powers agree.
Summing positive logarithms over each fiber thus gives $\log\max(1,|\tau(\gamma)|)$ for the underlying embedding $\tau$ of $L_0$.
Counting each embedding of $\mathbb Q(\gamma)$ gives $m(P)=[L_0:\mathbb Q(\gamma)]m(\gamma)$ for the measure of the minimal polynomial of $\gamma$.
Even equality of the two measures contradicts strict decrease.
This argument applies to every $r$ on the same record, so the embeddings give distinct powered roots simultaneously.

For general monic integral $P$ with distinct $x_i=\alpha_i^r$, the powered polynomial and its discriminant are integral by symmetry over the integers.
The absolute discriminant is the product of $|x_i-x_l|$ over ordered pairs of distinct indices and is at least one.
Reflection commutes with powering and gives $|z_i|\le1$, so $d^2\sum_{j\ge1}\rho^j/j$ controls absolute convergence in (14).
The diagonal costs at most $dT$.
For two exterior points, $|z_i-z_l|=|x_i-x_l|/(|x_i||x_l|)$, so the disk calculation for two interior points also applies after reflection.
The difference of squares in the disk comparison is $(1-|z_i|^2)(1-|z_l|^2)\ge0$, and opposite sides give equality in the first distance comparison.
The identity for $|1-\rho u|^2-\rho|1-u|^2$ costs $\frac12\log(1/\rho)$ per ordered off-diagonal pair.
The distance terms sum to minus the logarithm of the absolute discriminant, and each positive log modulus occurs $2(d-1)$ times.
Their unweighted sum is $r m(P)$ by monicity, giving (6) at every allowed radius.

### The two depths and the disk bound

If $S_r$ is empty, the permutation argument gives (6) with budget zero.
Otherwise the weighted sums over multiples of $b$ with numerator $b$ give $T_b$.
Expanding the real square yields the three expressions in (15), with $T_{qp}\le T_q,T_p\le T$ for distinct primes.
Thus mixed terms with $A_r$ are nonpositive and the remaining squares and ordered cross terms cost at most $(d+N^2)T$.
For one collapsed order $A_r^2/r\le Q$, and for $l\ge2$ the bound $1.42^2 l^2 X^{2-l}$ decreases with successive ratio at most $9/(4X)$.
Since $r\ge X$ here, $(d+N^2)/(rQ)=o(1)$ uniformly.
Consequently $(2-\epsilon)(1+o(1))<2(1-1/d)$ suffices for the first half of (7) for all powers and all indicated radii.

At $r=Q$ one has $t_{Qj}\ge Q-N>0$ for every $j\ge1$ eventually.
At the larger depth $T=(2+\epsilon)d\eta_*/Q\asymp\sqrt n$, one has $N/Q=o(1)$, $d/Q^2=o(1)$ and $d^2e^{-T}=o(1)$.
Dividing by $Q^2T$ gives a lower bound tending to one for the energy and an upper budget tending to $2/(2+\epsilon)<1$.
This brackets the infimum of depths with a violation for the artificial budget $\eta_*=n^{-1/2}$ for every fixed $0<\epsilon<2$.
Each fixed power eventually permutes the roots.
The growing power $Q$ sends $Q-1$ of them to one.

For $T\ge2\log d$, the comparison radius $\rho_0=1-1/d$ satisfies $\rho_0\le\rho$.
The identity $\rho|1-\rho_0u|^2-\rho_0|1-\rho u|^2=(\rho-\rho_0)(1-\rho\rho_0|u|^2)\ge0$ shows that the difference of the two logarithmic kernels is bounded below by $\frac12\log(\rho_0/\rho)\ge-1/(2(d-1))$ for each ordered pair.
For the $K^2$ pairs from the disk, including the diagonal, the triangle inequality gives $|1-\overline{z_i}z_l|\le2e^{-T}$.
Their logarithmic ratio has numerator at least $1/d$ and denominator at most $3e^{-T}$.
Since $E_r(\rho_0)\ge0$, the remaining loss is at most $(d^2-K^2)/(2(d-1))\le(d+1)/2$.
The radius term in (6) costs at most $d/(2(d+1))$, so the combined cost is at most $d$ even for $d=2$.
This proves (8), and division requires $K^2>d$.
When $K/r\to1$ and $r\asymp B$, the condition $a>1/2$ gives $d/K^2=o(1)$.
The hypothesis $\log d=o(d\,m(P)/B)$ absorbs the logarithmic and constant errors and gives the stated leading factor two.

### Source scope and limits

I checked the cited local source evidence for the total natural logarithm including the leading coefficient, the monic discriminant product and the prime-power weights.
I accept Ked07, Spring 2007, Theorem 4 on printed page 3 at statement scope with modulus one, reduced class one and error exponent two.
Its two estimates suffice for the interval counts and denominator costs.
I used the recorded source inspections and did not re-audit the original proofs.
The cited lecture omits the full proof and supplies no effective starting value here.
The comparisons with C1006 v8 and v9 preserve their different hypotheses and index ranges.
The construction gives no opposing rank bound or concentration on positive strict records, and reflection can change the traces off the circle.
No conclusion on the unrestricted Lehmer contract follows from this example.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Setting](../../claims/Yin_C_G1006_v10.md#origin) | I checked which earlier tests motivate the example and excluded the background checkout from the proof inputs. |
| [Finding](#finding) | [C1006 v10](../../claims/Yin_C_G1006_v10.md#statement) | I checked all hypotheses, quantifiers and conclusions in (1)–(8), including the exact measure and the artificial budget. |
| [Finding](#finding) | [Orders](../../claims/Yin_C_G1006_v10.md#orders) | I checked the supply of primes, growth, distinctness, arc discrepancy and signed power sums. |
| [Finding](#finding) | [Isolation](../../claims/Yin_C_G1006_v10.md#isolated) | I checked the three choices per scale, common prime selection and uniform window margins. |
| [Finding](#finding) | [Rank](../../claims/Yin_C_G1006_v10.md#rank) | I checked the row subtraction in every characteristic and the complex approximation bound. |
| [Finding](#finding) | [Divided sums](../../claims/Yin_C_G1006_v10.md#divided) | I checked the correction, its rank and common denominator, and both approximation norms. |
| [Finding](#finding) | [Denominators](../../claims/Yin_C_G1006_v10.md#denominators) | I checked the prime minors, integral vectors and both bounds for the cost of rank loss. |
| [Finding](#finding) | [Discriminant](../../claims/Yin_C_G1006_v10.md#energy) | I checked integrality, distinct powers on records, reflection and the ordered logarithmic sum. |
| [Finding](#finding) | [Depth](../../claims/Yin_C_G1006_v10.md#cutoff) | I checked the weighted sums, uniformity in all powers and the violation at the largest order. |
| [Finding](#finding) | [Concentration](../../claims/Yin_C_G1006_v10.md#disk) | I checked the two radii, all ordered pairs, the finite error and the asymptotic hypotheses. |
| [Finding](#finding) | [Limits](../../claims/Yin_C_G1006_v10.md#limits) | I checked the collision, the zero measure and the remaining conditions on strict records. |
| [Finding](#finding) | [C1006 v8](../../claims/Yin_C_G1006_v8.md#statement) | I compared the interval, width and complex rank test on shrinking strict records. |
| [Finding](#finding) | [C1006 v9](../../claims/Yin_C_G1006_v9.md#statement) | I checked the scope of the comparison with the earlier divided sums and rational lattice condition. |
| [Finding](#finding) | [Earlier prime minor](../../claims/Yin_C_G1006_v9.md#minor) | I checked how the reduction at a prime changes for the new index range and trace numerator. |
| [Finding](#finding) | [Earlier Cauchy matrix](../../claims/Yin_C_G1006_v9.md#cauchy) | I checked the finite expansion with the new indices and the scalar factor $N$. |
| [Finding](#finding) | [C345 v987](../../claims/Yin_C_G0345_v987.md#layers) | I checked the reflected distance calculation with the squared radius there replaced by the free radius here. |
| [Finding](#finding) | [C933 v35](../../claims/Yin_C_G0933_v35.md#records) | I checked (9), irreducibility and preservation of degree for every positive power by norm descent. |
| [Finding](#finding) | [C231 v1](../../claims/Yin_C_G0231_v1.md#all-positive-power-existence-descent) | I checked (17)–(19) behind C933, including the embedding multiplicities and possible equality of measures. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | I checked the recorded scope for the C933 norm argument after deriving it independently. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the one-variable formula in arXiv v1, Section 1, pages 1–2, including unit-circle roots. |
| [Finding](#finding) | [Ked07 U001](../literature/Ked07/Yin_U001.md#siegel-walfisz) | I checked the two estimates at modulus one in the Spring 2007 lecture, Theorem 4, page 3. |
| [Finding](#finding) | [Vau77 U001](../literature/Vau77/Yin_U001.md#prime-exponential-sum) | I checked only the von Mangoldt weight convention in the unit on Theorem 1, page 136. |
| [Finding](#finding) | [Smy08 U003](../literature/Smy08/Yin_U003.md#smy08-discriminant-separation) | I checked the discriminant convention in the author preprint v2, Section 9, at the discussion of (33). |
