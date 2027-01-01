---
author: Yin
---

# Joint height after cancellation of Frobenius auxiliary poles in C1036 v7

## Finding

I found no mathematical gap in (1)–(5) or in the stated choice of precisions on shrinking strict records.
The bound in (4) survives arbitrary cancellation subject to the specified pole multiplicities.
The two asymptotics in (5) use $N=1$.
This finding covers an intermediate result and makes no Task assessment.

At 2027-01-01T18:47 UTC I completed an independent review for Sheng Yin of the entire working [C1036 v7](../../claims/Yin_C_G1036_v7.md#statement), including all 431 lines and 24,528 bytes with SHA-256 `72ABCEF165D4D3AB1630825DE2319777004863DFC1AB048D4C993B63569C9EC3`.
I worked as an isolated agent in a fresh context and took no part in developing the proof.
I received the fixed input, the objective, the review scope and the requested checks.
I formed my initial findings from the candidate and the relevant mathematical bodies of its cited inputs with assessment histories withheld.
I then checked the relevant input decisions, review findings and local source records.
I used no development discussion or author defense.

### Exact values and the integral correction

The polynomial of the unit is monic and irreducible, and the prescribed prime has squarefree reduction.
The tolerance $e^{-2d\mu}/4$ is in $(0,1)$, so C1036 v4 applies with $\mathcal P=T=\{p\}$.
I checked how its proof supplies all the orders in (1).
The two interpolation degrees give an invertible evaluation matrix even after reduction at the good prime.
The integral projector onto the selected rows gives index $p^{t\ell}$ at starting precision $t$.
For $n\mid t$ the coefficient box with side coordinates from zero through $p^{t\ell/n}$ has more points than this index.
The nonzero difference has no zero orbit value by transitivity and injectivity.
Matching the bounded norm surplus and its individual valuations cancels the excess orders in the quotient.
At primes dividing the squared determinant, the matched coefficient congruence includes the norm surplus, so division still leaves the congruence to one needed for integral interpolation.
The lower bound on each normalized modulus makes the complex grid comparison a relative error estimate.
Applying the inverse matrix gives the coefficient tolerance.
Arbitrarily wide spacings divisible by $n$ force the difference $s$ past any fixed threshold.

The conclusions after (1) use only the stated constraints on the tuple.
The Galois action permutes all occurrences, including repeated values, so the coefficients of $A$ and the product of the $u_\lambda$ are rational algebraic integers.
The rectangle bound gives $|\sigma u_\lambda/C-1|\le e^{(d+m-2-2d)\mu}/4\le1/4$.
Conjugate pairs and positive real factors give positive product, whose orders are $s\ell$ at $p$ and zero elsewhere.
Thus $A(1)=M$ exactly.
The estimate $|\sigma r_\lambda|\ge3C/4-1$ gives $R$ for $C\ge4$.
For $C=2,3$ the integer coefficient difference has length at most $C/4<1$, giving $F_0=C$ and $|r_\lambda|=C-1\ge R$.

Since $P(0)=\pm1$, the equation for $\alpha$ expresses $\alpha^{-1}$ in $\mathbb Z[\alpha]$.
Division of $M-A(U^N)$ by the monic $U-1$ in $\mathbb Z[U]$ has zero remainder, so substitution gives the asserted integral $E_N$.
The identity $D_N+(U-1)E_N=M$ gives (2).
At $X=\alpha(1+w)$ the factor $U-1$ equals $w$ and the other factor has value $M$ at $w=0$.
This gives a simple pole with coefficient $a/M$ in this coordinate for every nonzero integer $a$.
The integral denominator has unit leading coefficient $\alpha^{-1-nN}$, hence finite norm one and $\Lambda(f_{a,N})=0$ even when $a$ shares factors with $M$.

### Changes of field, multiplicities and the finite estimate

With integer orders the logarithm at $v\mid q$ equals $-f_v\operatorname{ord}_v(\cdot)\log q$.
In an extension both the order and residue degree acquire their respective relative factors.
The products of these factors sum over the primes above $v$ to the relative field degree.
Each embedding into $\mathbb C$ has that many extensions by separability, with both members of a complex pair counted.
Thus the averages, including the positive parts and maxima, survive passage to any common field containing the coefficients, $\alpha$, $\beta$ and all the roots under consideration.
The norm identity in C904 v275 applied to a quotient of algebraic integers gives the product formula with these weights and $h(1/\beta)=h(\beta)$.

Normalizing each Laurent polynomial by a maximal coefficient gives nonzero reductions whose product remains nonzero.
This proves finite multiplicativity and makes the fraction norm independent of presentation.
Circle logarithms are integrable after removal of monomials, including at common zeros and at poles on the circle, so the almost everywhere factorization of the maximum gives (6).
A scalar times a Laurent monomial contributes zero to $\mathcal M$, and each linear factor contributes the height of its root.
At a nonzero root with numerator and denominator multiplicities $i,j$, cancellation removes $\min(i,j)$ copies from each and subtracts $\min(i,j)$ times that root height from the pair height.
The residual pole order is $\max(j-i,0)$.
Coprimality survives field extension by the polynomial Bézout identity after removing Laurent units.
These facts give $T(F,G)\ge T(f)$ and independence of the reduced presentation.

Only one denominator factor remains at $\alpha$.
Absorbing the scalar and monomial in the Laurent numerator leaves $(U-1)Q$, with $Q=1$ allowed and all other nonzero poles repeated by their remaining orders.
This permits unrestricted orders at zero and infinity.
Evaluation gives $H(\alpha)=(a/M)\beta Q(\alpha)\ne0$.
Every integral power of $\alpha$ has finite absolute value one, so $|H(\alpha)|_v\le\|H\|_v=\|f\|_v\|Q\|_v$ even for negative powers.
The ultrametric inequality gives $\max(1,|\xi|_v)/|\alpha-\xi|_v\ge1$ for each occurrence.
Consequently taking positive parts costs at most the three terms following (7).
Since $\gcd(a,M)=1$, the normalized finite sum on the left is $\log M=Y$ regardless of $|a|$, and the reciprocal of $\beta$ costs at most $h(\beta)$.
For each occurrence the product formula turns the negative finite logarithms of $\alpha-\xi$ into the archimedean mean of $\log|\sigma\alpha-\sigma\xi|$ with a plus sign.
Adding the finite positive part for $\xi$ gives $h(\xi)+E_\alpha(\xi)$.
It follows that $\Lambda(f)+\sum_\xi h(\xi)\ge Y-h(\beta)-\sum_\xi E_\alpha(\xi)$, which gives (8) by (7).

### Descent and the uniform exponent bound

Fix one occurrence $r=r_\lambda$ and one choice $\eta^N=r$.
The conjugates of $r$ occur in the orbit, so $K=\mathbb Q(r)$ has degree $k\le n$ even with coincidences.
For sufficiently large $s$ we have $R>1$ and each conjugate has modulus at least $R$.
Over $K'=K(\mu_N)$ the extension by $\eta$ splits the separable binomial.
The ratios of images of $\eta$ to $\eta$ form the subgroup $\mu_{h_1}$ because the automorphisms fix $\mu_N$ and the ratio map is injective.
Hence $h_1\mid N$, $y=\eta^{h_1}\in K'$ and $y^t=r$ with $t=N/h_1$.

The power action on $\mu_N$ embeds $\Gamma$ into an abelian group.
Commutation gives $z_\tau^{c_\sigma-1}=z_\sigma^{c_\tau-1}$, so applying $\tau$ to $y^{c_\sigma-1}/z_\sigma$ multiplies it by one.
Its $t$-th power is $r^{c_\sigma-1}$.
The integer combination defining $g$ therefore gives (9) in $K^\times$, including negative exponents.
Every element of $\Gamma$ fixes $\mu_g$ since $g$ divides $t$ and each $c_\sigma-1$.
Thus $\varphi(g)\le k$ by the rational cyclotomic degree formula.
The factor $(q-1)^2q^{a-2}$ for $q^a$ exactly dividing $g$ is at least one except at $2^1$, where it is $1/2$.
This proves $g\le2n^2$ and includes the empty product for $g=1$.
When $t=1$ equation (9) simply gives $z=r$.

Substitution into a monic annihilator of $r^g$ proves integrality of $z$ despite the negative exponents allowed in its construction.
Every complex image of $z$ has modulus greater than one, so its absolute norm from $K$ is an integer at least two, even when $z$ generates a proper subfield.
Hence $h(z)\ge\log(2)/n$.
Since $\ell\le n$, the upper bound $|\sigma r|\le1+5C/4$ gives $h(r)\le2s\log p$ for large $s$.
Combining this with $t h(z)=g h(r)$ gives $t\le4n^3s\log p/\log 2$ before estimating the loss from the $p$-part.

For this particular $r$, sending $\lambda$ into the nonempty $J$ and then using the chosen embedding gives a place of $K$ with $v(p)=1$ and $v(r-1)=s$.
The place can depend on $\lambda$.
Both $r$ and $z$ are units there.
Reduction gives $v(z^{p^{f_0}-1}-1)\ge1/e$.
For depth $w\ge1/e$ the binomial lower bound increases depth by at least $\min(1,(p-1)w)\ge1/e$.
Thus $b=(p^{f_0}-1)p^n\le p^{2n}$ gives depth at least $(n+1)/e>1/(p-1)$, including at $p=2$.
Only beyond this strict threshold is the linear term needed as the unique minimum.
The prime-to-$p$ part of $t$ preserves depth by the geometric sum, and each of the $j=\operatorname{ord}_p(t)$ further powers adds exactly one.
All differences are nonzero by the complex modulus bounds.
Since $r^{gb}-1$ is divisible by $r-1$ in the local integers, $v(z^b-1)+j\ge s$.

The preliminary linear bound on $t$ gives $j\le s/2$ for all sufficiently large $s$ depending only on $n,p$.
The one prime contributes at least $s\log p/(2n)$ to $h(1/(z^b-1))$ because its weight is $ef_0/k\ge1/n$.
Inversion and the triangle inequalities bound the same height by $\log 2+2bgs\log p/t$.
When $s\log p\ge4n\log2$, subtracting $\log2$ leaves at least $s\log p/(4n)$, giving $t\le8nbg\le16n^3p^{2n}=B$.
Neither threshold depends on $N$, the chosen root or the coefficient field.

### Arbitrary retained occurrences

Each factor $U^N-r_\lambda$ has $N$ simple nonzero roots since $r_\lambda\ne0$ and the characteristic is zero.
Coincident values of $r_\lambda$ repeat the entire factor with its multiplicity.
The value $D_N(\alpha)=M$ separates all these roots from the distinguished pole.
For a retained $\xi=\alpha\eta$, replacing $\max(1,|\sigma\xi|)$ by $|\sigma\xi|$ bounds the logarithm from above by $\log|1-(\sigma\eta)^{-1}|$.
This last function depends only on $\eta$, so a common field containing $K'(\eta)$ gives the same mean as $K'(\eta)$ even if $\alpha$ lies outside that field.
Over each embedding of $K'$ the $h_1$ extensions run through one image times $\mu_{h_1}$ exactly once.
Their product of the factors $1-(\tau\eta)^{-1}$ is $1-(\sigma y)^{-1}$.
It is nonzero since $|\sigma y|\ge R^{1/t}>1$.
The mean thus gives

$$
 E_\alpha(\xi)\le \frac{t}{N}\log(1+R^{-1/t})
                 \le \frac{B}{N}R^{-1/B}.
$$

This averages the images of one algebraic number without assuming that any other image remains a pole.
Summing the upper bound over at most $nN$ occurrences proves (4), including the empty submultiset.
No sign condition on the individual $E_\alpha(\xi)$ is needed.

### Circle estimates and limits

Minimizing distance over the radius gives the sine bound on the near half circle and the full modulus on the far half.
The resulting lower bound $|z||\theta|/\pi$ bounds the normalized integral by $\int_0^1\log^+(a_0/x)\,dx$, equal to $a_0$ for $0<a_0\le1$ and $1+\log a_0\le a_0$ thereafter.
This proves (13) also at radius zero and at a circle singularity.
The product of the comparison arguments in the estimate of $I(f_{1,N})$ is $R^{(n-1)/2}|f_{1,N}|$ with $R\ge1$.
The power map preserves uniform angle at every radius, so (13) contributes at most $R^{-1/2}$ from the first factor and from each of the $n$ remaining factors.
It also gives $I(1/(U-1))\le1$.

The constant numerator has no zeros.
For each occurrence the leading coefficient contributes $-N\log|\sigma\alpha|$ and the $N$ roots contribute $\max(0,N\log|\sigma\alpha|+\log|\sigma r_\lambda|)$ in total.
Their sum is the maximum in (14).
A common scaling by $1/M$ moves $Y$ from the archimedean part to the finite part without changing the joint height.

At $N=1$ the unit norm gives $|\sigma\alpha|^{-1}\le e^\mu$ and each perturbation in $D_1^\sigma/M$ has modulus at most $4(1+e^\mu)/(3C)$.
Once this bound is at most $1/2$, put $\delta=8n(1+e^\mu)/(3C)$.
The estimate in (15) and the unit finite norm give $|\mathcal M(D_1)-Y|\le\delta$.
The absolute errors in the two lines of (5) are therefore at most $\delta+(n+1)R^{-1/2}$ and $2\delta+|\log(1-1/M)|$, respectively.
The latter uses the Lipschitz bound for the positive part away from the finite singular set.
These errors vanish for fixed $P,\mathcal O,p$ as the available $s$ tend to infinity.

For the conditional record application, the coefficient bound at total measure at most $\log 2$ includes the leading coefficient and gives attainment in each bounded degree.
Failure of the gap forces infinitely many strict decreases to zero.
Below $\log2$ a minimizer at a decrease has unit leading and constant coefficients after excluding a removable zero, and a proper factorization would yield a smaller degree positive competitor.
The positive maximum $W\ge4s\log d$ in C1036 v3 eventually gives a good prime with $|I_p|=\ell>0$ by distinctness of the reduced roots.
The common positive factor $s$ in all weights allows this choice before interpolation.
Fixing the record, orbit and prime first fixes $B$.
The spacings can then enforce the thresholds above and make $(n+1)R^{-1/2}$, $nB R^{-1/B}$, $n(1+e^\mu)/C$ and $1/M$ arbitrarily small while exceeding any prescribed finite lower bound on $Y$.
Taking $Y\ge d$ gives the asserted growth since both reduced rational heights equal $\log M$.
Along these choices $h(\beta)=o(Y)$ gives the claimed relative lower bound.
The precision can depend on each record.
Equations (2)–(4) hold for every subsequent $N\ge1$ at the selected precision, and (5) uses $N=1$.
Changing a representative while preserving every orbit value leaves $A$ and $D_N$ unchanged.
The proof gives no bound of this form for arbitrary auxiliary pole sets.

### Input evidence and source scope

I checked the cited decisions and the relevant coverage of the findings bound below after my initial mathematical review.
For C1036 v3, v4 and v6, C933 v35 and C904 v275, v313 and v330, the bytes preceding the assessment history with a single terminal newline reproduce the proof digests in those findings.
I checked the commuting identity from C345 v336 directly.
C1036 v7 proves the step for a nonunit in (9)–(11) using the finite place and the norm estimate.
The earlier argument about primitive units supplies no bound on $t$ in this application.
I used C1036 v3 only for the good prime on the specified records and C1036 v4 only for interpolation at freely chosen precisions.
The dominance and asymmetric comparisons supply no premise.

I found the local source evidence sufficient for the uses in this proof.
Den09 supplies the normalized integral, and the root sum follows from the centered formula in Hay59 after removing powers of $X$ at zero.
This accounts for boundary zeros and the leading coefficient.
Smy08 and BGH21 agree after conversion of the local weights.
I accepted the recorded characteristic-zero splitting field, fixed field, orbit and rational cyclotomic degree statements in Mil22 at their stated scopes.
I relied on the identified editions and passages in the local inspection records and did not independently audit the original source proofs or the full upstream chains of the cited Claims.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Question](../../claims/Yin_C_G1036_v7.md#origin) | I checked the proposed cost after cancellation and the scope of the motivating comparisons. |
| [Finding](#finding) | [C1036 v7 statement](../../claims/Yin_C_G1036_v7.md#statement) | I checked the normalizations, all hypotheses and quantifiers in (1)–(5) and the conditional record assertion. |
| [Finding](#finding) | [Orbit product](../../claims/Yin_C_G1036_v7.md#values) | I checked positivity, exact orders, the small values of C, integral division and the finite norm. |
| [Finding](#finding) | [Joint height](../../claims/Yin_C_G1036_v7.md#places) | I checked extension invariance, cancellation with multiplicity, the pole coordinate and the signs in (6)–(8). |
| [Finding](#finding) | [Power descent](../../claims/Yin_C_G1036_v7.md#descent) | I checked the two Galois groups, the fixed elements, the integer combination and the bound on g. |
| [Finding](#finding) | [Local precision](../../claims/Yin_C_G1036_v7.md#precision) | I checked integrality, the norm floor, the chosen prime, the strict depth threshold and both exponent bounds. |
| [Finding](#finding) | [Retained poles](../../claims/Yin_C_G1036_v7.md#poles) | I checked the embedding average for each occurrence and the uniform sum over arbitrary submultisets. |
| [Finding](#finding) | [Integral and cost](../../claims/Yin_C_G1036_v7.md#circle) | I checked (13)–(15), multiplicities, leading coefficients and the two errors at N equal to one. |
| [Finding](#finding) | [Record choices](../../claims/Yin_C_G1036_v7.md#limits) | I checked the order of selection, growth of both rational heights and the scope of the relative bound. |
| [Finding](#finding) | [C1036 v4 (2)](../../claims/Yin_C_G1036_v4.md#statement) | I checked the singleton subset, rectangle, tolerance and exact valuations at all rational primes. |
| [Finding](#finding) | [Integral interpolation](../../claims/Yin_C_G1036_v4.md#matrix) | I checked invertibility, equivariance and the determinant congruence. |
| [Finding](#finding) | [Local index](../../claims/Yin_C_G1036_v4.md#single) | I checked the projector and box argument for the starting representatives. |
| [Finding](#finding) | [Excess orders](../../claims/Yin_C_G1036_v4.md#finite) | I checked cancellation of the matched surpluses and integrality at the determinant primes. |
| [Finding](#finding) | [Spacing](../../claims/Yin_C_G1036_v4.md#infinite) | I checked how the normalized grid and arbitrarily wide spacings supply (1). |
| [Finding](#finding) | [C904 v313 (7)](../../claims/Yin_C_G0904_v313.md#places) | I matched the finite coefficient norm, extension rule, cancellation and joint height decomposition. |
| [Finding](#finding) | [C904 v275 (16)](../../claims/Yin_C_G0904_v275.md#layers) | I checked the local degree count, normalization of orders and the norm identity. |
| [Finding](#finding) | [C904 v330](../../claims/Yin_C_G0904_v330.md#residues) | I checked the unit evaluation step with the local coordinate and each remaining factor kept separately. |
| [Finding](#finding) | [C345 v336](../../claims/Yin_C_G0345_v336.md#descent) | I checked the relative binomial group and the commuting automorphism identity used in the adaptation. |
| [Finding](#finding) | [C933 v35 (9)](../../claims/Yin_C_G0933_v35.md#records) | I checked the minima over all integer polynomials and the irreducible unit conclusion at a strict decrease. |
| [Finding](#finding) | [C1036 v3 (1)–(2)](../../claims/Yin_C_G1036_v3.md#statement) | I checked the record hypotheses, the maximizing orbit and positivity of its total weight. |
| [Finding](#finding) | [Residue permutation](../../claims/Yin_C_G1036_v3.md#local) | I checked uniqueness of the second root over each selected first index at a good prime. |
| [Finding](#finding) | [Prime weights](../../claims/Yin_C_G1036_v3.md#primes) | I traced the positive weighted average after exclusion of bad primes and forbidden pairs. |
| [Finding](#finding) | [C1036 v6](../../claims/Yin_C_G1036_v6.md#statement) | I checked the scope of the assertion that the representatives may share the same tuple. |
| [Finding](#finding) | [Kernel changes](../../claims/Yin_C_G1036_v6.md#approximation) | I checked exact preservation of every value under addition from the evaluation kernel. |
| [Finding](#finding) | [C1036 v5 comparison](../../claims/Yin_C_G1036_v5.md#statement) | I identified the coefficient restriction in the opening comparison only. |
| [Finding](#finding) | [C1028 v22 comparison](../../claims/Yin_C_G1028_v22.md#statement) | I checked that the comparison allows other poles and invokes a separate asymmetric estimate. |
| [Finding](#finding) | [Den09 v1, §1, pp. 1–2](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the natural logarithm and Haar probability convention. |
| [Finding](#finding) | [Den09 root formula audit](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the local derivation from Jensen’s formula with the leading coefficient and multiplicities. |
| [Finding](#finding) | [Hay59, TIFR edition, Part I, (1.2), pp. 3–4](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked applicability after removing zeros at the center and the integrable contribution of boundary zeros. |
| [Finding](#finding) | [Smy08 v2, §§1–4, pp. 322–327](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I checked absolute height, the weights of complex pairs and the formula for a reduced rational number. |
| [Finding](#finding) | [BGH21 v5, §2, p. 4](../literature/BGH21/Yin_U001.md#normalization) | I checked ideal norms, integer orders and the conversion to valuation one on the rational prime. |
| [Finding](#finding) | [Mil22, Kea Books, pp. 31, 37, 42, 44–46](../literature/Mil22/readme.md#finite-splitting-field) | I checked the splitting field, orbit and fixed field statements in characteristic zero. |
| [Finding](#finding) | [Mil22, Kea Books, Lemma 5.9 and Theorem 5.10, pp. 83–84](../literature/Mil22/Yin_U001.md#cyclotomic-degree) | I checked the degree of a primitive root of unity over the rationals. |
| [Finding](#finding) | [R3395](Yin_R_G3395_v1.md#finding) | I confirmed coverage of exact interpolation, finite matching and spacing in C1036 v4. |
| [Finding](#finding) | [R3397](Yin_R_G3397_v1.md#finding) | I confirmed coverage of simultaneous orders and the coefficient error for the same proof. |
| [Finding](#finding) | [R3389](Yin_R_G3389_v1.md#finding) | I confirmed coverage of the good primes and the positive maximum in C1036 v3. |
| [Finding](#finding) | [R3394](Yin_R_G3394_v1.md#finding) | I confirmed coverage of the discarded pairs and the weight estimate for the same proof. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | I confirmed coverage of the strict decreases and integer competitors in C933 v35. |
| [Finding](#finding) | [R2875](Yin_R_G2875_v1.md#finding) | I checked coverage of extension and cancellation in C904 v313. |
| [Finding](#finding) | [R2203](Yin_R_G2203_v1.md#finding) | I checked coverage of the local degree and norm calculation in C904 v275. |
| [Finding](#finding) | [R2903](Yin_R_G2903_v1.md#finding) | I checked coverage of the unit evaluation in C904 v330. |
| [Finding](#finding) | [R562 v336](Yin_R_G0562_v336.md#cyclotomic-radical-compression-review) | I checked the scope of the commutation step for the earlier unit argument. |
| [Finding](#finding) | [R3402](Yin_R_G3402_v1.md#finding) | I checked coverage of preservation of the orbit values in C1036 v6. |
| [Finding](#finding) | [R3403](Yin_R_G3403_v1.md#finding) | I checked coverage of the same kernel construction and its quantifiers. |
