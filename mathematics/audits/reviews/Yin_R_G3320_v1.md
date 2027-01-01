---
author: Yin
---

# Independent review of the two finite quotient bounds and the sparse congruence

## Finding

At 2027-01-01T13:10 UTC I found no mathematical gap in (1), (2) or the exclusion of (4) under all the stated hypotheses of [C1028 v11](../../claims/Yin_C_G1028_v11.md#statement).
I reviewed the entire working file with SHA-256 `388294F550FDDE7540C9E41CCEEC68E28DE13ADCAB54C90E51196099B1DF7CD1`.
I worked for Sheng Yin as an isolated agent in a fresh context and took no part in developing the proof.
I formed my initial findings from the candidate and the cited mathematical passages with assessment histories withheld.
I then compared the relevant fixed input decisions, review passages and edition evidence.
I received no development discussion or author defense.
This finding covers the intermediate result, including the two separate sparse polynomials allowed in its application.
The existence of such polynomials for a general input and the resolution of Lehmer's problem lie outside this finding.

### The width and the two uses of minimality

I used natural logarithms and probability arclength.
For a polynomial $Q$ after removal of all factors at zero, the centered Jensen correction adds $\log(1/|z|)$ at each interior root to $\log|Q(0)|$.
The logarithmic singularities on the boundary are integrable and contribute zero correction.
Thus the total measure includes the log modulus of the leading coefficient, and for monic $P$ the sum of the positive root logarithms is $\mu$.
A Laurent shift preserves the integral.

The unit constant term makes $X$ invertible in $\mathcal R$, and monic division gives $M^d$ elements even for composite $M$.
Shifting a minimal vanishing subsum preserves its length bound and gives $P\mid F$ over the integers.
Irreducibility excludes a vanishing proper nonempty subsum at any conjugate.
At a gap of length $b$ the shifted suffix therefore has nonzero integral norm.
Its length bounds its modulus by $e^J$ at roots in the closed disk, and the preceding terms bound it by $e^J|\gamma|^{-b}$ at every exterior root $\gamma$.
The norm lies in absolute value between $1$ and $\exp(dJ-b\mu)$, giving $b\mu\le dJ$.
Summing over at most $s-1$ gaps and using $P\mid F$ gives $d\le w\le dW$ and $W\ge1$.

For (5), evaluation at the distinct roots diagonalizes multiplication by $A$ over a splitting field.
The determinant is nonzero whenever $A(\alpha)\ne0$.
Unimodular row operations preserve the index, and triangular reduction counts the residue choices from the last coordinate upwards.
Reduction modulo $M$ gives a quotient of this integral cokernel.
Bounding each evaluation by $\ell(A)\max(1,|\gamma|)^w$ gives (5), hence (6) by $dJ+w\mu\le dsJ$.
This argument counts the full quotient with any nilpotents present.

For the derivative one needs independence of every proper subset of the chosen powers over $\mathbb Q$.
The second minimization supplies it, since shifting the subset multiplies all powers by a common nonzero scalar.
The remainder matrix has rank $h-1$, which the invertible evaluation matrix preserves.
The signed minors of $h-1$ independent rows give a nonzero vector $\lambda(a_i)$.
An integral combination of the primitive entries $a_i$ equals one, so $\lambda$ is an algebraic integer.
Its nonzero norm gives a nonnegative average of $\log|\sigma\lambda|$ over the splitting field automorphisms.
Each selected root separately ranges uniformly over all $d$ roots by transitivity and equal stabilizer sizes.
Averaging the determinant bound and passing from the maximum coordinate to the sum gives
$$
\log\ell(G)\le \log(h!)+(h-1)w\mu/d\le \log(s!)+(s-1)^2J.
$$
This uses only the individual distributions of the rows.

In either approximation, placing $B^q+1$ points in $B^q$ half-open cubes gives a positive difference at most $B^q$ and coordinate errors at most $1/B$.
For (1) take $q=h-1$ and coordinates $b_i/M$ for $i>0$.
If every residue vanished, $M/\gcd(a,M)\ge M/B^{s-1}>W$ would divide every exponent.
Then $G$ would give a nonzero polynomial of degree less than $d$ vanishing at the corresponding power of $\alpha$.
The zero constant residue and at least one nonzero residue now give a proper nonempty support for $A$, so $A(\alpha)\ne0$ by rational independence.
Writing $G=PH$ gives $A=aXP'H$ in $\mathcal R$, hence $A\mathcal R\subseteq P'\mathcal R$ even for nonunit $a$.
The quotient map gives $L_M(P')\le L_M(A)$, and (5) with $\ell(A)\le(M/B)\ell(G)$ proves (1).

### The period and the prime power filtration

Taking $q=t-1$ and coordinates $e_i/T$ gives $c=\gcd(a,T)\le B^{s-1}$ and $T=cL$.
If $L\le W$, monic division by $X^T-1$ bounds $|D|$ by $M^T$, which gives the first entry in (2).
For $L>W$, the degree of $\alpha^L$ again rules out all exponents being multiples of $L$.
Thus the sum $A$ over those multiples includes the constant term and is proper with the original coefficients.

Since $a'=a/c$ is invertible modulo $L$, its inverse $u$ gives $X=Y^{a'}Z^{(1-ua')/L}$ with $Y=X^u$ and $Z=X^L$.
Both variables are units and $Z^c=1$.
This recovers $X$ even when $c$ and $L$ share primes or $u$ fails to be a unit modulo $T$.
The approximation gives representatives $k_i$ of $a'e_i$ modulo $L$ with $|k_i|\le L/B$.
Consistent choices also work at $B=2$, and $k_i=0$ holds precisely for $L\mid e_i$.
The integer $(e_i-uk_i)/L$ gives the required power of $Z$ in (8).
Consequently the relation kills $D$, has width at most $2L/B$ in $Y$ and has constant coefficient acting as the same $A$ at every prime.

Fix $\ell^b\parallel M$ and write $c=m\ell^v$ with $\ell\nmid m$.
The formula for $X$ makes $D_\ell$ cyclic over $S[Y^{\pm1}]$.
The geometric sums telescope to $Z^c-1$ after multiplication by $Z^m-1$.
Even when their reductions share factors, the successive images $G_jD_\ell$ run from $D_\ell$ to zero.
Multiplication by $G_j$ followed by projection surjects onto $D_j$ and commutes with $A$.
Thus $g_j$ annihilates this cyclic quotient, and $D_\ell/AD_\ell$ surjects onto $D_j/AD_j$.
Monic division gives $\sum_j\log|S_j|=c\log(\ell^b)$ because the degrees sum to $c$.

As a check of these ring identities, take $M=72$, $T=96$ and $a=36$.
Then $c=12$, $L=8$ and $a'=u=3$ give $X=Y^3Z^{-1}$ with $\gcd(u,T)=3$.
The successive monic degrees are $3,3,6$ over $\mathbb Z/8\mathbb Z$ and $4,8$ over $\mathbb Z/9\mathbb Z$.
The first two factors at $2$ coincide modulo $2$, and the filtration still counts both degrees.

### Local rings and the image of the constant coefficient

In $S_j$ the relation $Z^{m\ell^j}=1$ follows from $g_j$, including $j=0$.
Hence $U=Z^{\ell^j}$ and $V=Z^m$ satisfy the two displayed relations and recover $Z$ by coprimality.
Monic division makes both rings free of rank $m\varphi(\ell^j)$ over $O$, with $\varphi(1)=1$, so the surjection is an isomorphism by equal cardinalities.
The derivative of $U^m-1$ is a unit at every root modulo $\ell$.
At each lift from $\ell^r$ to $\ell^{r+1}$ the correction map is injective by reduction modulo each distinct irreducible factor and surjective by dimension $m$.
Terms containing two corrections vanish at that precision.
The lifted factors remain comaximal since an element congruent to one modulo $\ell$ is invertible.
Each resulting coefficient ring has a field as quotient by the nilpotent ideal $(\ell)$.

For $j=0$ this gives the claimed generator $\pi=\ell$.
For $j>0$, set $e=\ell^{j-1}(\ell-1)$.
Reduction of the geometric sum at $1+\pi$ gives $\pi^e$ modulo $\ell$, and its constant term is $\ell$.
Thus $\pi^e=-\ell H(\pi)$ with $H(0)=1$, so $\pi^{eb}=0$ and $H(\pi)$ is invertible.
It follows that $\ell\in(\pi)$ and the quotient by $\pi$ is the same residue field.
An inverse lifts across a nilpotent ideal, so each nonzero element is a unit times the largest power of $\pi$ whose ideal contains it.
This also covers a field component with $\pi=0$.

On a summand $D'$ where all coefficients vanish, $AD'=0$.
Otherwise write $f_k=\pi^l r_k$ with $l$ minimal among the exponents of $\pi$ in the nonzero coefficients.
Some $r_k$ is a unit, and $\sum_k r_kY^k$ annihilates $N'=\pi^lD'$ by (8).
This uses multiplication on the module and requires no cancellation of $\pi^l$.
The module $N'$ remains cyclic over the Laurent ring.
Over the residue field its reduction is a quotient of the Laurent polynomial ring modulo a nonzero polynomial of width at most $2L/B$.
Shifting the least surviving exponent to zero makes the constant term invertible, so the dimension is bounded by the width, including dimension zero for a monomial.
Lifts of a residue basis generate $N'$ over $S'$ since the quotient by their span equals its own multiple by the nilpotent $\pi$.
Hence $AD'\subseteq N'$ gives $\log|AD'|\le(2L/B)\log|S'|$.

Taking products over idempotent summands and then using the successive quotient orders gives
$$
\log|D_\ell|=\sum_j\big(\log|AD_j|+\log|D_j/AD_j|\big)
\le (2T/B)\log(\ell^b)+(v+1)\log|D_\ell/AD_\ell|.
$$
The equality counts each layer separately and requires no identification of the associated images with a filtration of $AD_\ell$.
The weight is at most $1+(s-1)\log B/\log 2$ at every prime.
The Chinese remainder theorem sums the unweighted quotient logarithms to $\log|D/AD|$, which is at most $L_M(A)$ by projection from $\mathcal R/A\mathcal R$.
Applying (6) once proves (2) with no loss for the number of primes.

### The cover and the uniform saving

For a root of $C$, removing vanishing subsums avoiding the first term leaves a minimal relation through that term, since a proper vanishing part containing it would have a vanishing complement.
There are at least two terms.
Normalize one root power to one and let $n$ be the order of the group generated by the ratios.
For $p^a\parallel n$, grouping modulo the subgroup of order $n/p$ gives a polynomial of degree at most $p-1$ over $\mathbb Q(\zeta_{n/p})$ vanishing at a primitive $p^a$-th root.
The identity class is nonempty and proper, so its coefficient is nonzero.
Adjoining that root gives $\mathbb Q(\zeta_n)$, of relative degree $\varphi(n)/\varphi(n/p)$.
For $a>1$ this degree is $p$, which is impossible.
For $a=1$ the polynomial is a nonzero multiple of $\Phi_p$, so all $p$ classes occur and $p\le s$.
Thus $n\mid Q_s$, including $n=1$ and coincidences of root powers.
Pairing the first term with another gives $\zeta^{Q_s(n_i-n_0)}=1$ for the root $\zeta$ of $C$, so its order divides $T_i$.

At a nonzero root, multiplicity at least $r$ would make the first $r$ Euler derivatives vanish, starting at order zero.
Their matrix on the term values is Vandermonde in the distinct integer exponents, also for negative exponents.
The resulting multiplicity bound $r-1$ and simplicity of the binomial roots in characteristic zero give the claimed divisibility over the integers by monic division up to sign.
For $r=1$, $C$ is a unit and the product is empty.
In $\mathcal R$, (4) forces $CP'=0$ since $X$ is a unit.
Divisibility orders the quotient sizes, and multiplication by $D_1$ maps $\mathcal R/D_2\mathcal R$ onto $D_1\mathcal R/D_1D_2\mathcal R$.
Counting the intermediate quotient gives subadditivity and then (10).

Write $x=\log d$ and $y=\log M\ge x^\delta$.
The bounds on $s,J,1+\mu^{-1}$ give $1+W,J_1,sJ,\log Q_s\le x^{o(1)}$ using $\log(s!)\le s\log s$.
With $B=\lfloor\exp(y/(2s))\rfloor$, eventually $B\ge2$ and $WB^{s-1}\le W\exp(y/2)<M$.
We have $\log B\ge y/(2s)-\log 2$, and the ratio $6s(\log 2+J_1+(s-1)J)/y$ tends to zero.
Thus the rounding loss and both additive costs in (1) leave the saving $dy/(3s)$ in (11).

For (2) set $z=x^{\delta/2}$ and $B=\lceil e^z\rceil$.
Using $\log B\le z+\log 2$, $T_i\le Q_sN$ and the assumed bound on $\log(2+N/d)$, I obtain
$$
\frac{WB^{s-1}}d\le e^{-x+o(x)},\qquad
\frac{2T_i}{dB}\le \exp(-z+x^{o(1)}),\qquad
\frac{(1+(s-1)\log B/\log 2)sJ}{y}\le x^{-\delta/2+o(1)}.
$$
All three bounds tend to zero after multiplication by $s^3$, including at $\delta=1$.
They hold uniformly in $i$ and use only the lower bound on $y$ for any family satisfying the stated growth conditions.
Consequently $s^2\sum_{i=1}^{r-1} L_M(X^{T_i}-1)/(dy)=o(1)$.
Equations (10) and (11) require this quantity to be at least $1/3$.
The contradiction is independent of $E$ and uses the span of $V$ separately from the length of the relation at $\alpha$.

### Source scope

I found the source evidence adequate for these uses.
I accepted the centered Jensen formula in Hay59, Part I, Section 1.2, pp. 3–4, (1.2), and the finite splitting field statements in Mil22, 2022 edition, pp. 42–46, at the statement scope recorded in the cited local inspections.
The polynomial after removing all factors at the center is analytic on a neighborhood of the closed disk and nonzero at the center.
Irreducibility over $\mathbb Q$ in characteristic zero supplies separability and the single orbit required in the averaging argument.
Den09, arXiv 0905.0604v1, Section 1, pp. 1–2 supplies the normalization, and the one-variable root sum follows by the calculation above.
The EPF26 slide identifies simultaneous approximation, which the candidate proves directly.
The published Eve99 calculation in Section 2, pp. 46–48 supports the rational relation attribution to Mann and the use of every pair in a minimal relation.
I checked the local order argument directly, including the case $p=2$.
I used the recorded edition and passage checks without re-auditing the original publications or inspecting Mann's original proof.
The earlier Claim decisions and findings were used only to compare the stated interfaces after reconstruction.
No prime size restriction, compression estimate or existence result from those earlier Claims enters this proof.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1028 v11 context](../../claims/Yin_C_G1028_v11.md#origin) | I checked the distinction between the earlier reduced-root count and the two quotient orders. |
| [Finding](#finding) | [Finite estimates](../../claims/Yin_C_G1028_v11.md#statement) | I checked the hypotheses, total measure, arbitrary modulus, independent choices of $B$ and constants in (1) and (2). |
| [Finding](#finding) | [Sparse exclusion](../../claims/Yin_C_G1028_v11.md#sparse) | I checked the two polynomial hypotheses, span, growth conditions and tail quantifier for every $E$. |
| [Finding](#finding) | [Conjugate products](../../claims/Yin_C_G1028_v11.md#width) | I checked minimality, the gap bound and the integral index comparison in (5) and (6). |
| [Finding](#finding) | [Derivative](../../claims/Yin_C_G1028_v11.md#derivative) | I checked the primitive kernel vector, the average over conjugates, simultaneous residues and the ideal inclusion proving (1). |
| [Finding](#finding) | [Period relation](../../claims/Yin_C_G1028_v11.md#period) | I checked the short-period case, the inverse modulo $L$ and the common proper subsum in (8). |
| [Finding](#finding) | [Prime power quotients](../../claims/Yin_C_G1028_v11.md#layers) | I checked the maps onto the layers and their quotients by $A$, the ranks from monic division, factor lifting and the nilpotent local generators. |
| [Finding](#finding) | [Coefficient image](../../claims/Yin_C_G1028_v11.md#image) | I checked the annihilator on the image module, generation over the local ring and summation giving (2). |
| [Finding](#finding) | [Cyclotomic factors and saving](../../claims/Yin_C_G1028_v11.md#cover) | I checked the order and multiplicity cover, (10), (11) and both uniform bounds after the factor $s^3$. |
| [Finding](#finding) | [C1028 v4 hypotheses](../../claims/Yin_C_G1028_v4.md#statement) | I compared the characteristic-zero assumptions and the separate restrictions on the older prime estimate. |
| [Finding](#finding) | [C1028 v4 gaps](../../claims/Yin_C_G1028_v4.md#subsum) | I verified the shifted suffix argument before reduction at any prime. |
| [Finding](#finding) | [C1028 v5 cover](../../claims/Yin_C_G1028_v5.md#cover) | I checked the use of separate exponent differences in characteristic zero before any prime factors are removed. |
| [Finding](#finding) | [C345 v204 orders](../../claims/Yin_C_G0345_v204.md#orders) | I reconstructed the rational relation argument for a specified term and possibly coincident powers. |
| [Finding](#finding) | [Den09 normalization](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the natural logarithm and Haar probability convention in Section 1 of the first arXiv version. |
| [Finding](#finding) | [Den09 root sum](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the deduction with the leading coefficient, Laurent shifts and boundary zeros. |
| [Finding](#finding) | [Hay59 centered formula](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the hypotheses, correction sign and integrable boundary terms in (1.2) using the recorded electronic edition inspection. |
| [Finding](#finding) | [Mil22 finite splitting field](../literature/Mil22/readme.md#finite-splitting-field) | I checked the Galois action and transitivity used to average the selected minors. |
| [Finding](#finding) | [EPF26 attribution](../literature/EPF26/readme.md#dirichlet-simultaneous-selected-attribution) | I compared the simultaneous denominator range and errors on PDF page 8 with the two elementary cube arguments. |
| [Finding](#finding) | [Eve99 in ND26 U005](../literature/ND26/Yin_U005.md#nd26-u005-mann) | I checked the published attribution after (2.1) and the all-pairs calculation in (2.2)–(2.5) and on page 48. |
| [Finding](#finding) | [JT26 monic convention](../literature/JT26/Yin_U001.md#polynomial-conventions) | I compared the product over conjugates in the v4 gap bound with the determinant calculation in v11. |
| [Finding](#finding) | [Hay59 edition](../literature/Hay59/readme.md#edition) | I checked the identification and page correspondence of the TIFR electronic text. |
| [Finding](#finding) | [Mil22 edition](../literature/Mil22/readme.md#editions) | I checked that the page references use the 2022 book pagination. |
| [Finding](#finding) | [Eve99 edition](../literature/Eve99/readme.md#published) | I checked the journal pagination of the rational statement and calculation. |
| [Finding](#finding) | [C1028 v4 decision](../../claims/Yin_C_G1028_v4.md#decision-multiplicities-and-cosets) | I confirmed the selection of the width argument used before reduction. |
| [Finding](#finding) | [C1028 v5 decision](../../claims/Yin_C_G1028_v5.md#decision-degree-and-prime-in-the-signed-cost) | I confirmed the order cover and its rational relation input in the selected argument. |
| [Finding](#finding) | [C345 v204 decision](../../claims/Yin_C_G0345_v204.md#decision-cyclotomic-resultants-reviewed) | I checked the selected divisor argument at its rational vanishing block step. |
| [Finding](#finding) | [R3296](Yin_R_G3296_v1.md#finding) | I compared the conjugate nonvanishing and integral norm checks for the shifted suffix. |
| [Finding](#finding) | [R3297](Yin_R_G3297_v1.md#finding) | I compared the two width inequalities and the exclusion of a binomial. |
| [Finding](#finding) | [R3300](Yin_R_G3300_v1.md#finding) | I compared the minimal block through the specified exponent and the order divisibility before removing prime factors. |
| [Finding](#finding) | [R3301](Yin_R_G3301_v1.md#finding) | I compared the relative degree argument for repeated values and the trivial group. |
| [Finding](#finding) | [R562 v204](Yin_R_G0562_v204.md#cyclotomic-resultants) | I compared the class sums and the two relative degree cases in the fixed order argument. |
