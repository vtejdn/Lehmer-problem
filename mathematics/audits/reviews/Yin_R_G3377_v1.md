---
author: Yin
---

# Independent review of the coordinate gaps for two cyclotomic products

## Finding

I found no gap in the entire argument of [C1034 v1](../../claims/Yin_C_G1034_v1.md#statement) at its stated external evidence level.
For all $k,\ell\ge0$ and all nonzero rational integers $A,B$, both bounds in (3) hold for each nontorsion coordinate separately.
The second bound and its consequence for positive-measure monic factors retain the verification assumptions for the asymmetric height estimate.
This is an intermediate proof review.
The argument supplies no implication from a failure of the unrestricted gap to a sequence of the specified pairs.

I performed this review for Sheng Yin at 2027-01-01T16:43 UTC in a fresh isolated agent context with no role in developing the proof.
I checked the entire working file `mathematics/claims/Yin_C_G1034_v1.md` at SHA-256 `AC0931D9B25934DCCE437287ACE8C604DF5E103824CBB01804A8085DAFFB1427`.
I first read the candidate and the mathematical inputs from C345 v264, C944 v5, C1028 v7 and C1028 v20 with assessment histories withheld.
I formed my initial findings before consulting the fixed decisions, source inspections and relevant earlier findings.
I used no development dialogue or author defense.

### Elimination and height conventions

The Haar probability integral uses natural logarithms.
Removing a power of $X$ leaves the integral unchanged, and the centered Jensen formula adds $\log(1/|\alpha|)$ for each interior root of the remaining polynomial to the log modulus at zero.
This cancels exactly the negative root logarithms, retains $\log|c|$ and permits integrable boundary zeros and empty root lists.
For a primitive minimal polynomial the finite places account for the logarithm of its positive leading coefficient, giving $m(w)=d_w h(w)$.

The recurrence gives the two Laurent identities, with monic $C_j$ of degree $j$ for $j\ge1$.
For $p=3,5$ and the corresponding exponent $p^i$, a zero of the geometric sum forces the $p^i$-th power to have order $p$ away from characteristic $p$, hence the original order is $p^{i+1}$.
In characteristic $p$ the power is one and so is the element.
The two orders are always different, including in characteristics three and five, and the trace quadratic always has a nonzero lift.
The highest possible determinant degree is $2b a+a(2b)=4ab$.
Its coefficient up to sign is the determinant of the map with columns from $U,V$.
Coprimality forces $V\mid H$ and $U\mid J$ in its kernel, so the bounds on the degrees of $H,J$ give injectivity over every field.
This integer determinant is a unit.

At a complex specialization a degree drop leaves a nonzero constant since both targets are nonzero, and at least one polynomial retains full degree.
In the coprime case this full degree forces the opposite coefficient polynomial in the kernel relation to vanish, hence both vanish.
A common factor of positive degree gives a kernel vector by taking the two quotients in reverse order with opposite signs.
Thus the resultant detects precisely finite common traces, and both trace lifts satisfy (1).
The highest term of $R$ alone contributes to the two endpoints after substitution in (2).
Both coefficients are one, inversion gives reciprocity of degree $8ab$, and every coordinate and its inverse are integral.
Over $\mathbb Q(x)$ the cleared equations for $y^a,y^b$ are monic of degrees two and four.
The compositum of $\mathbb Q(x,y^a)$ and $\mathbb Q(x,y^b)$ contains $y$ by Bézout since $\gcd(a,b)=1$, giving (4) even at $a=b=1$ or with repeated roots.

### Comparison at a single embedding

Each complex place counts twice in the embedding mean.
For a unit the product formula gives mean absolute log modulus $2h$, and all the observed Laurent values are nonzero algebraic integers.
Inverting the argument if needed, the relative tail beyond the leading term has modulus at most $1/2$ for modulus at least three.
On the other range $jL$ is bounded, so the two-sided estimate for $\log^+$ is uniform even near a zero.
Averaging proves (6), with the negative part bounded by the height of the reciprocal.
Integer targets of either sign have heights $Y,Y'\ge0$, also when their moduli are one.
Subadditivity for each product and for the quotient expressing the second factor yields (7) for both orders.

At the same embedding, the upper modulus estimate for $F$ gives the lower bound on $rsL(y_\sigma)$, and (5) for $G$ gives $qtL(y_\sigma)\le Y'+\log^-|G(x_\sigma^t)|+O(1)$.
The cancellation needed for (8) is
\[
 \frac{rs}{qt}Y'-Y
 \le 2rs(h(x)+h(y))-Y+O(1)
 \le 4rs h(x)+O(1).
\]
Here $rs/(qt)\le2$ keeps the error absolute with no bound on either target.

### Equidistribution at the smaller scale

Assume $s h(x)\to0$ for nontorsion $x$ and fix the order of the equations on a subsequence.
The height in Bil97 is bounded by the sum of the coordinate heights.
Every embedding of the point field has equally many extensions to $K$, so the orbit mean is the stated embedding mean even when the fields vary.
A bounded continuous nonnegative function supported in the chosen neighborhood and positive at its central torus point has positive Haar integral.
This gives positive lower frequency without integrating a singular logarithm against a weak limit.

If $t/s$ is bounded and $s$ stays bounded on a subsequence, both powers can be fixed.
The points $x$ form a strict sequence because every proper algebraic subgroup of $\mathbb G_m$ is finite.
At a zero of $F(Z^s)$ on the circle, $G(Z^t)$ is nonzero by separation, so a fixed neighborhood contradicts (8) once $4rs h(x)<1$.
For bounded $t/s$ with $s,t\to\infty$, the joint height is at most $(s+t)h(x)\to0$.
If a fixed proper algebraic subgroup contained infinitely many terms, a fixed nonzero Laurent polynomial vanishing on that subgroup would vanish at all integer powers of those terms.
Substitution of $(Z^s,Z^t)$ would then vanish identically because $x$ has infinite order.
A collision in the fixed support requires differences divisible by $t$ and $s$ respectively, forcing both differences to vanish eventually.
This proves strictness even for disconnected subgroups.
Near $(\xi,1)$ the first log loss exceeds $C+1$ off its zero and the second loss vanishes since $G(1)>1$.

For unbounded ratios take $t/s\to\infty$ on a subsequence.
The mean of the nonnegative last term of (8) is at most $2rs h(x)+O(s/t)=o(1)$ even if $t h(x)$ is large.
The proportion exceeding one tends to zero, while the strict small points $x^s$ retain positive lower frequency near $\xi$ with first loss above $C+2$.
All observed values avoid zero, so (8) fails there for large indices.
These cases rule out every sequence tending to zero and give an absolute $c_0$ for either nontorsion coordinate.

### Dependence and the growth of the targets

For torsion $y$, adjoining it as a radical of one, then $x^a$ by the quadratic and then $x$ by a radical uses a fixed ordinary degree bound of two.
C345 v264 gives a uniform gap for the positive total measure of $x$.
For two nontorsion coordinates a dependence has both exponents nonzero, and taking a power also reduces any torsion-valued relation to this case.
The absolute log moduli are proportional at each embedding with factor $\lambda=|u/v|$, hence $h(y)=\lambda h(x)$.
If $sH<\log3$ or $s\lambda H<\log3$, the corresponding scale bound gives $H\le(\log3)h(x)/c_0$.
Otherwise both factors have leading-term lower bounds at the embedding attaining $H$.
Comparing with (7) gives $H\le2h(x)+O(1/(rs(1+\lambda)))\ll h(x)$ uniformly in $\lambda$.
This covers coincident coordinates and inverse pairs.
A nontorsion unit has degree $d>1$ and monic noncyclotomic irreducible minimal polynomial.
Dim19 gives $dH\ge(\log2)/4$ since $H$ dominates the log house, so $d h(x)$ is bounded below.

Failure of a common gap therefore allows a sequence of independent pairs with $\mu=d h(x)>0$ tending to zero, after interchanging coordinates as needed.
For $0\le j\le d$ the coefficient bound $e\binom dj$ follows by bounding each root subproduct by the full multiplicative measure when $\mu\le1$.
It forces $d\to\infty$.
AD99 uses the product of the two individual heights at joint degree $n_K$, with exponent $2(3(3!)^2-2)=212$.
Writing $L_d=\log(3d)$ and using $d\le n_K\le8d$ gives
\[
 h(y)\gg\frac{1}{\mu L_d^{212}},\qquad
 \frac{h(x)}{h(y)}\ll\frac{\mu^2 L_d^{212}}d=o(1),\qquad
 s h(y)\gg\frac{d}{\mu^2 L_d^{212}}\longrightarrow\infty
\]
because $s\ge c_0d/\mu$.
For $(T,j,n)=(Y,r,s)$ or $(Y',q,t)$, (7) gives $|T-2jn h(y)|\le2jn h(x)+O(1)$.
Thus (10) holds for both targets even with unbounded $t/s$.
It implies domination of every fixed log power, $h(H_0)=o(Y)$ and $h(y)=O(Y/s)=o(Y)$.
The argument allows $h(y)$ to vary freely subject to these inequalities.

### Distinct images and the field of a pair

By (6) the mean absolute log modulus of $H_0$ is at most $2h(H_0)$.
Markov's inequality leaves proportion $1-o(1)$ with $|\log|\sigma H_0||\le Y/10$, hence $rsL(y_\sigma)\ge9Y/10-\log5\ge4Y/5$ eventually.
One global choice of $y$ or $y^{-1}$ keeps at least half these embeddings expanding and preserves both equations and the field.
On the resulting set of size at least $n_K/3$, division by the leading power gives (12) with an absolute geometric tail and the same signed integer $M$ at every embedding.

If $[\mathbb Q(y^s):\mathbb Q]$ were bounded by $D$ along a subsequence, adjoining $y^s$ and then $x^s$ would use ordinary degrees bounded by $\max(D,4)$.
The radical step to $x$ would contradict $\mu\to0$ by the same tower theorem with this fixed bound.
For $w=y^s$, multiplying $Z/M=w^r/F(w)$ by the cleared denominator gives the displayed polynomial of degree at most $2r$ with nonzero constant $Z/M$.
The degree bound through $\mathbb Q(Z,w)$ proves $d_Z\to\infty$ even if the top coefficient cancels.

Equal-image ordered pairs number $d_Z(n_K/d_Z)^2$ by separability.
At least $(1/9-1/d_Z)n_K^2\ge n_K^2/20$ good pairs have distinct images eventually.
Distinctness is invariant under simultaneous Galois action, and averaging by orbit size gives one such orbit with good fraction at least $1/20$.
Both embedded copies of $K$ generate $E$ together, so agreement on the pair determines an embedding of $E$.
Every embedding extends to the normal closure by adjoining generators successively, and normality makes the extension an automorphism.
This gives a bijection with the orbit even for a nonnormal $E$.
The quotient $z$ is nonzero and differs from one.
Dividing the two approximations to one in (12) gives $\log^-|1-\tau z|\ge4Y/(5r)-O(1)$ on that fraction, proving (13).

### Finite primes, discriminants and the limit

Subadditivity gives $h(z)\le2h(H_0)+2rs h(y)=O(Y)$.
The powers of $y_i$ are units, so every finite prime counted for $z$ divides at least one of the two integral conjugates of $H_0$ in $E$.
For each, counting prime divisors once costs at most its log absolute norm divided by $n_E$, bounded by its height.
This gives (14) with no finite cost for the common target.

In C944 v5 (5) inclusion of the basis span in the generated fractional ideal contributes an integral square to the local trace determinant.
The squared ideal norm accounts for the finite projective terms, and the archimedean determinant row bound contributes $\log m$ after normalization.
The power basis has local maximum $\max(1,|\xi|_v)^{m-1}$, including relative degree one.
Adjoining $x_1,x_2,y_1,y_2$ in that order gives successive degree bounds $d,d,8,8$ since each corresponding $x_i$ is present before $y_i$.
The resulting degree is at most $64d^2$, and the height costs are at most $4(d-1)h(x)+28h(y)$ in addition to $2\log d+2\log8$.
Thus $\delta_E=o(Y)$ even if $d h(y)$ is large.

At a prime of ramification index $e$ and residue degree $f$ above $p$, the local weight $ef/n_E$ turns one order into $f\log p/n_E$.
Computing $h(1/(z-1))$ and subtracting one order at each finite zero leaves the infinite mean plus nonnegative excess orders.
This proves the upper-bound direction in (16) for this very field $E$.
For each fixed $R_0\ge4$, (10) implies $(1+\log n_E)^{32^{18}}=o(Y)$ and (14)–(15) make the other field and prime terms negligible after division by $Y$.
The absolute constant in ND26 and the uniform bound on $h(z)/Y$ give an upper limit at most $C'/R_0$ with $C'$ independent of $R_0$.
Letting $R_0$ grow now contradicts (13).
This proves the existence of $c_1$.
A monic rational divisor has integral coefficients as its roots are integral, and additivity and nonnegativity force a positive-measure irreducible factor whenever the divisor has positive measure.
Its root is nontorsion and appears in (1), so a single copy suffices.

### Source evidence and limits

I found the source identification and evidence adequate for these uses.
I used the cited Den09, Hay59, Smy08, BGH21 and Mil22 passages for the conventions, centered formula and field facts.
I checked the retained theorem displays in Bil97 p. 465, Dim19 arXiv:1912.12545v1 p. 1 and AD99 p. 148 at statement and application depth.
I accept those inputs here without a fresh audit of their original proofs.
The house estimate uses Theorem 1 of that precise Dimitrov edition.
I checked the tower statement, its selected decision and R562 v264 against the two towers above.
Exclusion of a fixed nonabelian simple section persists under extensions since the image of the intersection with the kernel is normal in the simple quotient.
The bounded steps introduce subgroups of products of bounded symmetric groups, and the radical steps introduce cyclotomic and abelian layers after adjoining the roots of unity.
I used the reviewed finiteness theorem at this scope.

For C944 v5 and C1028 v7 and v20 the mathematical texts through the last prose line with one final LF match the review digests in R2358, R3314 and R3315, and R3348 and R3349 respectively.
I checked the selected decisions and used only the relative basis estimate, the two inequalities of v20 (8), the decomposition in v7 (2) and the associated source qualifications.
I also matched the ND26 PDF, ND26 U001, Ser26 U001 and R2334 v1 to the four hashes in R2337.

In ND26, Hexagon 2612.05226v1, pp. 5–6 and 10, the constant is absolute and $R_0^{32^{18}}$ multiplies both the degree power and the normalized log discriminant.
The substitute covering radius in ND26 U001 costs $O(h+1+\log d_F+\delta_F)$ in logarithmic height for a field of degree $d_F$.
For the ideal $I$ in that argument, the chosen prime $p_0\ll1+\log\mathrm N I$ is coprime to $\mathrm N I$.
The least power of $p_0$ reaching eight times the radius bound retains the prescribed orders and gives the required archimedean intervals with an extra logarithmic cost of at most $\log p_0$ from rounding.
This suffices without the sharper attribution on p. 7.
For bounded $R_0$ or height below the field term the elementary excess bound $h+\log2$ suffices.
In the remaining range the auxiliary height fits $H=R_0h$ for sufficiently large absolute $R_0$, with no restriction on the degree.

I compared pp. 8–9 with the Ser26 transcription and the retained declarations at commit `6b1a33c1a32933e35fb9584b09ac00f74f4eea16`.
The parameters $(n,s,b,y,\kappa,\Lambda)=(2,2,32,R_0,32^{18},0)$ in `WittVanishing.inVanishingRange_of_pow_mul_le` in `Range.lean`, lines 324–327, allow arbitrary number fields.
The width is $7+4(2+2)+2(0+2)=27$.
With size $R_0^{32}$ the chart degrees and coefficient lengths fit the range, and the empty charts with multipliers one and the field element realize its height.
The declaration `WittVanishing.Atlas.exists_vanishingChain` in `Main.lean`, lines 166–169, supplies one chain beyond a chosen prime cutoff before the tests.
For prime $p$ put $N=(R_0^{32})^2p$ in this check.
The first family gives simultaneous decay $e^{-tN}$ on the second valuation set.
The elimination coefficients have weight at most $N-1$, bounding the nonzero univariate eliminant there by $e^{-t}$.
A first coordinate of modulus above one would force $t>0$ and a dominant leading term of modulus at least one.
The second family can thus clear the constant one there, contradicting unitality.

I rely on the recorded mathematical transcription, the reported build and external checks, the fidelity of the export, its correspondence to that release and the checkers' trusted foundations.
Both declarations are intermediate theorems outside the direct challenge targets.
J218 traces references without type checking.
I did not rebuild the formalization, compare the export myself, replay a kernel or independently prove Witt vanishing.
This finding makes no Claim adoption or Task decision.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1034 v1 context](../../claims/Yin_C_G1034_v1.md#origin) | I checked that the two powers determine each coordinate and where this enters the proof. |
| [Finding](#finding) | [C1034 v1 statement](../../claims/Yin_C_G1034_v1.md#statement) | I checked (1)–(3), both variable targets, every exponent, the zero set and the divisor conclusion. |
| [Finding](#finding) | [Elimination](../../claims/Yin_C_G1034_v1.md#elimination) | I checked separation in every characteristic, both determinants, trace lifting and (4). |
| [Finding](#finding) | [Height comparison](../../claims/Yin_C_G1034_v1.md#bounds) | I checked (5)–(8) with both equations evaluated at the same embedding. |
| [Finding](#finding) | [Smaller exponent](../../claims/Yin_C_G1034_v1.md#scale) | I checked strictness, orbit averages, the three subsequence cases and uniformity in the targets. |
| [Finding](#finding) | [Dependent pairs](../../claims/Yin_C_G1034_v1.md#dependent) | I checked the torsion tower and the proportionality and house bounds for all dependencies. |
| [Finding](#finding) | [Target growth](../../claims/Yin_C_G1034_v1.md#targets) | I checked the degree limit and (9)–(11) without imposing a size condition on the second height. |
| [Finding](#finding) | [Pairs of embeddings](../../claims/Yin_C_G1034_v1.md#images) | I checked orientation, growing image degree, the orbit count and (12)–(13). |
| [Finding](#finding) | [Field estimates](../../claims/Yin_C_G1034_v1.md#field) | I checked the finite support, adjunction order, degree and discriminant in (14)–(15). |
| [Finding](#finding) | [Mean upper bound](../../claims/Yin_C_G1034_v1.md#excess) | I checked the excess identity, (16), the order of limits and passage to divisors. |
| [Finding](#finding) | [External inputs](../../claims/Yin_C_G1034_v1.md#sources) | I checked the stated evidence limits and the scope of the coordinate conclusion. |
| [Finding](#finding) | [Joint problem](../../tasks/Yin_T_G0002_v1.md#contract) | I compared the normalization and range only, without assessing completion. |
| [Finding](#finding) | [Den09](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the Haar probability and natural logarithm conventions. |
| [Finding](#finding) | [Hay59](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the centered formula (1.2) with the boundary-zero qualification. |
| [Finding](#finding) | [Root formula](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the deduction retaining the leading coefficient after removing zero roots. |
| [Finding](#finding) | [Smy08](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I checked the primitive minimal polynomial and the absolute height normalization. |
| [Finding](#finding) | [BGH21](../literature/BGH21/Yin_U001.md#normalization) | I checked finite orders, local degrees, ideal norms and independence of the containing field. |
| [Finding](#finding) | [Bil97](../literature/Bil97/Yin_U001.md#strict-small-points-and-orbit-measures) | I checked Theorem 1.1 in dimensions one and two with full embedding multiplicities. |
| [Finding](#finding) | [C345 v264](../../claims/Yin_C_G0345_v264.md#statement) | I checked the positive total measure gap with a fixed bound on ordinary adjunction degrees. |
| [Finding](#finding) | [Tower closure](../../claims/Yin_C_G0345_v264.md#permutations) | I checked both uses with unrestricted radical degrees and the section exclusion argument. |
| [Finding](#finding) | [Tower decision](../../claims/Yin_C_G0345_v264.md#decision-alternating-sections-mahler-spectrum-reviewed) | I verified the selected tower theorem and its review scope. |
| [Finding](#finding) | [R562 v264](Yin_R_G0562_v264.md#tower-specialization) | I checked the scope of the earlier independent finding for mixed towers. |
| [Finding](#finding) | [Dim19](../literature/Smy08/Yin_U001.md#smy08-house) | I checked Theorem 1 of v1 for the noncyclotomic irreducible unit polynomial. |
| [Finding](#finding) | [AD99](../literature/AD99/Yin_U001.md#ad99-u001) | I checked Theorem 1.6 for two independent coordinates with absolute joint degree and exponent 212. |
| [Finding](#finding) | [Mil22](../literature/Mil22/readme.md#finite-splitting-field) | I checked the finite normal closure and restriction to the field generated by both images. |
| [Finding](#finding) | [C944 v5](../../claims/Yin_C_G0944_v5.md#discriminants) | I checked (5) with the maximum norm at every place and its power basis specialization. |
| [Finding](#finding) | [R2358 v1](Yin_R_G2358_v1.md#the-two-projections-and-the-field-term-in-4) | I checked the trace determinant and the normalization of the relative discriminant term. |
| [Finding](#finding) | [C1028 v20](../../claims/Yin_C_G1028_v20.md#input) | I checked both inequalities in (8) for the actual pair field and arbitrary admissible parameter. |
| [Finding](#finding) | [C1028 v7](../../claims/Yin_C_G1028_v7.md#excess) | I checked (2) and the sign of the discarded finite orders. |
| [Finding](#finding) | [C1028 v7 qualifications](../../claims/Yin_C_G1028_v7.md#sources) | I checked the scope of the external evidence for the asymmetric estimate. |
| [Finding](#finding) | [ND26](../literature/ND26/Yin_U001.md#nd26-u001) | I checked Theorem 2.1, the normalized sums, the field term and the absolute constant. |
| [Finding](#finding) | [ND26 covering](../literature/ND26/Yin_U001.md#approximation) | I checked that the substitute covering bound gives the required auxiliary height. |
| [Finding](#finding) | [ND26 Witt tests](../literature/ND26/Yin_U001.md#witt) | I checked the two families, simultaneous decay and the test of the constant one. |
| [Finding](#finding) | [ND26 range](../literature/ND26/Yin_U001.md#conclusion) | I checked the small-height and bounded-parameter cases and the uniform large-height estimate. |
| [Finding](#finding) | [Ser26 release](../literature/Ser26/readme.md#edition) | I checked the release identifier and both declaration locators. |
| [Finding](#finding) | [Ser26 range](../literature/Ser26/Yin_U001.md#parameters) | I checked the width bound, numerical substitutions and absence of a field degree restriction. |
| [Finding](#finding) | [Ser26 charts](../literature/Ser26/Yin_U001.md#charts) | I checked the size, width, multiplier and point conditions in the transcription. |
| [Finding](#finding) | [Ser26 chain](../literature/Ser26/Yin_U001.md#chain) | I checked the quantifier order, weights and two clearing conclusions used in ND26. |
| [Finding](#finding) | [Ser26 evidence](../literature/Ser26/Yin_U001.md#verification) | I checked the recorded scope of the build, export and external verification. |
| [Finding](#finding) | [R2334 v1](Yin_R_G2334_v1.md#evidence-for-the-external-theorems) | I checked the coverage of the intermediate declarations and the assumptions on the external checks. |
| [Finding](#finding) | [R2337 v1](Yin_R_G2337_v1.md#uniformity-and-evidence-limits) | I checked the field-uniform estimate and the retained evidence limits. |
| [Finding](#finding) | [J218](../../computations/programs/Yin_J_G0218/readme.md#results) | I checked the reported reachability of the two declarations and the scope of the reference traversal. |
| [Finding](#finding) | [R3314 v1](Yin_R_G3314_v1.md#finding) | I checked the C1028 v7 digest and the coverage of the cited height estimates. |
| [Finding](#finding) | [R3315 v1](Yin_R_G3315_v1.md#finding) | I checked the C1028 v7 digest and the coverage of the cited height estimates. |
| [Finding](#finding) | [R3348 v1](Yin_R_G3348_v1.md#finding) | I checked the C1028 v20 digest and the coverage of the cited height estimates. |
| [Finding](#finding) | [R3349 v1](Yin_R_G3349_v1.md#finding) | I checked the C1028 v20 digest and the coverage of the cited height estimates. |
| [Finding](#finding) | [C944 v5 decision](../../claims/Yin_C_G0944_v5.md#decision-projective-ramification) | I checked the selected support for the relative basis calculation. |
| [Finding](#finding) | [C1028 v7 decision](../../claims/Yin_C_G1028_v7.md#decision-all-primes-for-the-signed-integral) | I checked the selected support for the decomposition and source qualifications. |
| [Finding](#finding) | [C1028 v20 decision](../../claims/Yin_C_G1028_v20.md#decision-one-point-with-an-algebraic-multiplier) | I checked the selected support for the two uniform inequalities. |
