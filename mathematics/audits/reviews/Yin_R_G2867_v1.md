---
author: Yin
---

# Independent review of the cyclotomic interpolation bounds in C992 v9

## Finding

At 2026-12-30T11:26 UTC I found no mathematical gap in the full working candidate [C992 v9](../../claims/Yin_C_G0992_v9.md#statement) with SHA-256 `D847D31F6BA19B1AC26D4C1AE513A5CAEB6C383395233B2D99C7A3F249C81327`.
I checked the construction, (3), (5), (6), (7) and the concluding conditional implication.
The bounds apply to the specified powers and correction under their respective hypotheses.
The existence of suitable general corrections on shrinking records remains open.

Sheng Yin is the human author of this record.
I reviewed as a delegated Codex agent in a fresh isolated context with no role in proof development.
I received the fixed file, the mathematical scope, the delegated startup facts and the requested checks.
I formed my initial findings from the candidate and the relevant mathematical texts with assessment histories withheld, without development dialogue or author defenses.
I then checked the applicable fixed decisions, source evidence and earlier findings, including the proof of the rational relation bound that follows its decision history.
This is an intermediate proof review and makes no Task decision.

### Integral data and the three lines

Multiplication by $X$ is invertible in the free rank-$d$ integral quotient because $P(0)=1$.
If its order modulo ten is $h$, then $h\le 10^d$ and $t=h\lceil d/h\rceil<d+h$ works.
The numerator of the class defining $C$ lies in ten times the quotient, where division by ten is unique.
The shifted basis gives the required support, and inversion sends the class to its negative by reciprocity.
Thus $5X^t(C-C(1/X))$ represents $1-X^{2t}$.
The sign in grade $2t$ is negative and $t-g\ge T/4$ while $t+g<T$.
An irreducible polynomial of positive measure under these hypotheses cannot have a torsion root, so this representative gives $R\ne0$.

For arbitrary (1), the leading term of $H-5R$ forces $T\ge d$.
Factoring the difference of the two powers supplies an integral quotient by $P$ coefficientwise, and the changes in (4) cancel in $PY_\ell+DL_\ell$.
Both $L_\ell$ have zero constant and degree below $n$, and both $Y_\ell$ have constant $-g$ and degree at most $sT$.
At every root of $P$ the factors on the right of (8) are nonzero by separability, the unit constant and the torsion exclusion.
This proves distinctness using the common constant one, including for (4) with $s<8$.
The common gcd is the rational gcd of $A,L_\ell$ normalized at zero, even over the complex numbers by the polynomial Bézout identity.
It divides $H^s$, so cyclotomic factorization gives integral division with unit leading coefficient and zero loss of measure.
The relation and the factor $P$ survive, and reflection exchanges the Gaussian entries at the two embeddings.

### Height and derivative losses

The Laurent difference has a coefficient of modulus one at $X^T$, so a monomial shift gives a nonzero integer polynomial with integrable log modulus and nonnegative mean.
Its nonvanishing almost everywhere gives $u>0$ almost everywhere, and $\int u=2a-m(R)\le2a$.
The factorization expresses $\log(1-e^{-2u})$ as a difference of integrable functions, so the concavity estimate applies near $u=0$ as well.
It yields $e^{2a}-e^{-2a}\ge1$, hence $a\ge\kappa$.

The two radial formulas give $\Im p=-g\Im K_P$, and reversal makes $\Re p=0$ on the regular circle.
The majorant $1+gqK_P$ has positive real part in the disk and center value $1+gq$.
Centered Jensen on its two rows gives (9).
At $q=1/g$ this yields $\int\log^+|p|\,d\nu\le\log(2g)$, and the leading coefficient $g$ of $W$ gives $m(p)\ge\log g-\mu$, hence $\int\log^-|p|\,d\nu\le\mu+\log2$.
In $\log^+|p(R/H)^s|$ this costs at most that negative part, giving (10).
The additional loss for $Z/H$ is at most $\log4$ since $|H|+|Z|\le4$ and $m(H)=0$.

In (12) the two signs and two radial ranges give four sums after taking moduli, with one more group for the exterior constants.
A zero at the origin contributes a constant in the inner formula.
Each scaled group has nonnegative real part after dropping its sign and boundary conjugation, and its center value lies in $[0,2]$.
Each logarithmic cost is at most $\log2+\log3$ by Jensen, giving $5\log6<9$.
All boundary exceptions in these rational identities have integrable logarithmic singularities.

The three log derivatives are nonzero by (8), and $\max(|f_1|/2,|f_2|)/|f|=\max(1,|r|)/|2-r|$ almost everywhere.
The numerator and denominator of each quotient before logarithmic differentiation have degree at most $n$, including $r/(2-r)=B_{\ell,+}/B_{\ell,-}$.
Using $f=i\partial w_\ell/r$ gives $m(f)=m(\partial w_\ell)-b_\ell+\mu$, including the minus sign on $\mu$ in (13).
The first coefficient of $\partial w$ has modulus at least $gJ$ by integrality.
After removing $X^J$, interior poles cost at most $2\mu$ since $P(0)=1$ and each pole has order at most two.
The combined loss is $27+2\log2+\mu<30$.
The two degree bounds give $J/n\ge\eta/2$ and in the centered case $J/n\ge1/6$, where $30+\log6<32$.

### The correction and the displaced polynomial

For $s\ge8$ we have $J\ge2T$ and $k=T-1\ge3$.
The operator $(\partial-1)\partial$ kills the term $X$ of $v$ and multiplies the coefficients in degrees $k,J$ by $k(k-1),J(J-1)$ respectively.
Subtracting the $E$ column leaves $Q$, so the determinant starts in degree $k+J$ with coefficient
$$
 -g([X^j]R)^s k(k-1)J(J-1)(J-k).
$$
Its modulus is at least $gT^2J^3/16$ by $k(k-1)\ge T^2/4$, $J-1\ge J/2$ and $J-k\ge J/2$.
Only the $Q$ column can have interior poles and the highest derivative of $w$ is the third, giving total pole depth at most $4\mu$.
This proves (15) and ensures $F/E$ is nonconstant.

Clearing a squared denominator doubles the degree bound at each step.
Since $m(v)=0$, (12) costs $\log T+\log(4T)+18$ for $E$ and $\log(4n)+9$ beyond $m(f_*)$ for $F$.
The last logarithmic derivative costs at most $\log(8n)+9$ since $4n+4T\le8n$.
Thus the factors in the upper bound multiply to $128T^2n^2$, and the comparison with (15) costs $\log2048+36+4\mu$ beyond the degree terms.
Equations (11) and (13) give the loss $63+3\mu+15\log2+3\log(n/J)\le66+15\log2+3\log6<82<84$.

Under the stated reversal, $Y_\ell$ has sign $-\sigma^s$, including the term $H^{s-1}Z$ when $\sigma=-1$.
Both $u_\ell$ and $ip$ are real on the regular circle, so the two vectors $(u_\ell,\delta)$ and $(1,ip/(D\delta))$ give the claimed bound.
The constant $1+i(\delta+g/D)$ contributes $\log|c_\delta|$ in addition to the expansion.
Applying (9) gives (7) for every $\delta>0$.
For $D\ge g$ and $\delta=\sqrt{g/D}$ the loss is at most $2+2\log2+\log5<5$, giving $37,89$ and linear growth when $s=d\to\infty$.

### Arbitrary starting order

Cancelling the normalized $G$ is valid since $P$ is prime in the integral polynomial ring and coprime to $G$.
This leaves $j$ unchanged, gives $N\ge d$ by degree, and preserves both the joint height and the individual measures after division by $G^s$.
For $n'=d+sN$, $n'/(gJ)\le2N$.
Under $2b\le\kappa s$, (3) therefore gives (16) with a bound depending only on $K$.
For $N\le C_Kd^5$ the loss in (3) is already $O_K(\log(2d))$.

I checked the forward implication of C147 v199 (2) directly for the nonzero integer pair $U,V$.
The common analytic denominator has center value $e^a$ and both normalized rows have modulus at most one by reflection of interior zeros and Poisson extension.
Their real coefficient lists have combined squared norm at most two and any surviving integer combination has a first normalized coefficient of modulus at least $c=e^{-(\kappa+K+30)}$.
For rounding at mesh $c/4$, the second and fourth moment estimates give respectively the large coordinate bound $\log M_0+O_c(1)$ and the bound $O_{c,M_0}(v)$ for squared weight $v$, where $M_0$ is the digit bound.
Choosing $M_0$ before the band energy makes the entropy of at most $3|S|/2$ main coordinates plus the tail strictly less than $2|S|\log(2M_0+1)$.
The finite sumset growth bound depends only on the threshold count, so the next threshold can make the discarded error less than $c/2$ uniformly in the shift positions.
A rounded collision then costs less than $3c/4$ in every coefficient and forces an exact relation with both rows nonzero.
This establishes the required length bound solely in terms of $K$.

In the one-variable torsion formula the minimal rational relation argument excludes prime squares by splitting into independent residue groups and forces every remaining prime to be at most the block size by equality of all group sums.
The consistent power equations give exact cosets, and the Euler derivative layers stop below the term count by Vandermonde invertibility.
Averaging a coset of the form $z^a=\omega$ with $\omega$ of order $t$ gives complete grids with absolute coefficient sum $2^{\omega_0(t)}/\varphi(t)\le2$, where $\omega_0$ counts distinct prime factors.
Descending inversion on primitive orders gives integer coefficients.
This step uses only the torsion calculation in C345 v1004.

The short rows may share factors.
Their denominator multiplicity minus numerator multiplicity has positive part equal to the order in $V$ because $U,V$ are coprime.
Expanding that positive part and its support indicator on the bounded list of grids introduces no constant term, and intersections use gcds.
This gives (17) for both polynomials with bounded multiplicities, using the constant one to fix the scalar.

For $V_*$ the largest surviving exponent index $M$ has coefficient one by testing a primitive root.
Degree and multiplicity give $N\ll_K M$.
The chosen primes all divide $M$, so the retained classes have density at least $2^{-p}$ for $p$ distinct chosen primes, giving $M\ll_K N$.
Taking $B$ with $B2^{-p}-2^p\ge2$ suffices by inclusion and exclusion, also when $p=0$.
A torsion zero of $W$ has order at most $2d^2$ since $\varphi(q)\le d$ and $\varphi(q)^2\ge q/2$.
Distinct such arguments are separated by at least $1/(4d^4)$ turns, also across the origin.
We can now fix $C_K$ so that $M>4Bd^4$ in the large case.
Deleting the zeros of $W$ leaves a point in every block of $B$ indices and preserves complete primitive orbits.

### From samples to the circle

The factor $V_*$ clears each logarithmic pole of $V$ once, regardless of multiplicity.
The other rows clear the remaining poles, and boundedness of the logarithmic derivatives at infinity gives $\deg F\le2d+2N$.
Multiplication by $w$ gives (18) with $P^2$ in the denominator and $U^{s-1}$ in the numerator, so $m(\partial w)\ge m(F)-2\mu$.
At a retained point the residue of $-\partial\log V$ is $-e_\xi\xi$.
The surviving factor $1-X^M$ has Euler derivative $-M$ there.
The products of $U$ and the positive binomial factors over complete orbits are nonzero integer determinants, and every negative exponent costs at most its absolute value times $\log2$ per point.
This proves (19) with divisor $M$.
For (20), (17) controls the positive logarithms of $V,V_*$ by the binomial absolute mean bound $2\log2$.
The integral for $U$ costs at most $a$ more than that for $V$, and (12) applies at scales $sM,M$ up to bounded factors since $d\le N\ll_K M$.

Poisson convolution adds $\rho$ to the absolute logarithmic radius in the reflected factor by Fourier damping.
At radius one the limiting singularity is dominated by a constant plus the absolute logarithm of angular distance.
Adding $\rho/2$ gives the nonnegative hyperbolic cosine expression, with just $\rho/2$ for a zero at the origin.
Subtracting the two errors leaves the favorable term $\deg\Omega/(2M)$ that (21) drops.
Full removal of grid zeros of $\Omega$ leaves an integral polynomial of unchanged measure at most $2\mu+\log(2g)$.
Its full grid product has modulus at least one, and damping gives an additional grid mean at most $(\log2)/M$ per root.
For each removed root, $1-\cos(2\pi l/M)\ge8l^2/M^2$ for $1\le l\le M/2$.
The summed error per removed root is bounded, so the total averaged loss is $O(d/M)$ even with multiplicities.

The full grid kernel sum divided by $M$ is bounded by a constant times $\sum_{l\ge0}(1+l^2)^{-1}$.
A single point within $B/M$ turns gives a positive lower bound depending only on $K$.
Averaging (21) therefore bounds the weighted negative part using (19) and (20), then the unweighted negative part by $O_K(\log(2d))$.
Since $\Omega$ is nonzero integral and $n'\ll_K sM$, (18) gives $m(\partial w)\ge\log n'-O_K(\log(2d))$.
Substitution in (10) and (13) proves (6) uniformly down to $j=1$.
This argument uses the single power in (18).

### Scope and evidence

I found the local source evidence adequate at the cited interfaces.
I used Den09 arXiv v1, §1, pp. 1–2 for the total natural logarithm with the leading coefficient, Hay59 TIFR electronic edition, Part I, §1.2, (1.2), pp. 1–4 for centered Jensen with boundary zeros, and Mil22 Kea Books edition, Lemma 5.9 and Theorem 5.10, pp. 83–84 for cyclotomic degree and irreducibility over the rationals.
I used the recorded source inspections without a new audit of the original publications.
The degree normalization issue in Den09 and the display issue in Hay59 do not affect these formulas.

The pre-assessment text of C147 v199 with LF endings and one final LF has SHA-256 `4F66D256A5C10EE64A861A1EBF380A75C87D14671735031CC169FAFAA9F34507`.
I could not reproduce the earlier working-file digest in [R1473](Yin_R_G1473_v1.md#finding).
The passage through the collision agrees with the local committed version, and [R2347](Yin_R_G2347_v1.md#finding) also covers the forward pair estimate.
I relied on the direct argument checked above for this input and make no claim of byte identity with R1473.

Along a shrinking sequence of strict records, the coefficient bounds at $m(P)\le\log2$ give only finitely many polynomials in each bounded degree, so the degrees diverge.
Strict minimality rules out removable factors, and the leading and constant coefficients have modulus one.
The strict threshold of Smy71, published p. 169, gives reciprocity eventually since $e^\mu$ tends to one.
Inversion has no fixed root, giving even degree and constant one.
The estimates in v9 require no preservation of degree under powering.
The growth conclusion from (6) uses both $\log(2N)=O(s)$ and $\log(2d)=o(s)$.

The conditions on $Q$ preserve the degree and constant of each line, the values of $L+PQ$ at roots of $P$ and the required reversal sign for $Y-DQ$.
If a subsequence admitted $g/5^s\to0$, $\delta\to0$, $g/(5^s\delta)\to0$ and $\mathcal E_{Q,\delta}\to0$, then (7), $\mu\to0$ and nonnegativity would give $b_Q\to0$.
After common division the normalized triple has no common nonconstant factor and satisfies the full relation with scalars $2,1,1$.
Its Gaussian integer coefficients lie in $\mathbb Q(\mu_\infty)$, so adjoining them gives relative degree one.
The two Gaussian embeddings give the same strictly positive cost $\mu+2b_Q$, contradicting C978 v8 (1).
I used that accepted gap at its stated interface.
The condition in [R2671](Yin_R_G2671_v1.md#finding) on the later extraction is met by the selected C978 v7 decision and [R2670](Yin_R_G2670_v1.md#finding).
The pre-assessment mathematical texts of C978 v7 and v8 with LF endings and one final LF match the respective reviewed digests.
I did not repeat the underlying extraction proofs.
The positive lower bounds supply no shrinking inputs, and the proposed existence of a subsequence and corrections is unproved.
Neither alternative of the unrestricted contract follows here.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Origin](../../claims/Yin_C_G0992_v9.md#origin) | I distinguished the congruence and pencil models from the hypotheses required here. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0992_v9.md#statement) | I checked all quantifiers, normalizations, ranges and conclusions of (1) through (7). |
| [Finding](#finding) | [Interpolation](../../claims/Yin_C_G0992_v9.md#interpolation) | I checked the return, centered lift, coefficient identity, degrees, root values and common division. |
| [Finding](#finding) | [Height](../../claims/Yin_C_G0992_v9.md#height) | I checked the Laurent difference, concavity, kernel and both lower bounds (10) and (11). |
| [Finding](#finding) | [Derivatives](../../claims/Yin_C_G0992_v9.md#derivative) | I checked (12) through (14), the initial order and the constants in (3) and the first part of (5). |
| [Finding](#finding) | [Additive correction](../../claims/Yin_C_G0992_v9.md#correction) | I checked the killed monomial, determinant coefficient, pole orders, derivative scales and the second bound of (5). |
| [Finding](#finding) | [Expansion](../../claims/Yin_C_G0992_v9.md#expansion) | I checked both reversals, the displacement, scalar, inequality (7) and losses for the chosen parameter. |
| [Finding](#finding) | [Reduction](../../claims/Yin_C_G0992_v9.md#reduction) | I checked cancellation, the reduced degree, (16) and the small denominator case. |
| [Finding](#finding) | [Bounded gaps](../../claims/Yin_C_G0992_v9.md#support) | I checked (17), common factors, prime exclusions, root spacing and the order of the uniform choices. |
| [Finding](#finding) | [Samples](../../claims/Yin_C_G0992_v9.md#samples) | I checked the degree and identity (18), repeated roots, orbit products and both logarithmic estimates. |
| [Finding](#finding) | [Poisson comparison](../../claims/Yin_C_G0992_v9.md#poisson) | I checked (21), omitted roots with multiplicity, the weight bounds and the conclusion of (6). |
| [Finding](#finding) | [Limits](../../claims/Yin_C_G0992_v9.md#limits) | I checked the record specialization, asymptotic regimes and the hypothetical implication for general corrections. |
| [Finding](#finding) | [Common contract](../../tasks/Yin_T_G0002_v1.md#contract) | I compared the domain and both alternatives solely to delimit the intermediate conclusion. |
| [Finding](#finding) | [C345 v999](../../claims/Yin_C_G0345_v999.md#congruence) | I checked the pattern of (4) with the powered denominator, without importing its additional height hypotheses. |
| [Finding](#finding) | [C992 v1 pencil](../../claims/Yin_C_G0992_v1.md#statement) | I compared the normalized Gaussian relation in (2) without assuming a trace period for the new inputs. |
| [Finding](#finding) | [C992 v1 circle](../../claims/Yin_C_G0992_v1.md#circle) | I checked the reflected roots and real vector comparison in (10) for the new ratios. |
| [Finding](#finding) | [C992 v2 comparison](../../claims/Yin_C_G0992_v2.md#loss) | I checked the three logarithmic derivatives and the actual degree normalization. |
| [Finding](#finding) | [C992 v2 products](../../claims/Yin_C_G0992_v2.md#grid) | I checked the multiplication determinant on complete primitive orbits. |
| [Finding](#finding) | [C979 v13 determinant](../../claims/Yin_C_G0979_v13.md#columns) | I checked the leading coefficient and pole argument with the two new columns. |
| [Finding](#finding) | [C979 v13 scales](../../claims/Yin_C_G0979_v13.md#derivatives) | I checked the degree estimates after differentiation and their use for the shifted operator. |
| [Finding](#finding) | [C147 v199 pair](../../claims/Yin_C_G0147_v199.md#height) | I checked the forward implication of (2) for arbitrary nonzero integer rows at the bound (16). |
| [Finding](#finding) | [C147 v199 separation](../../claims/Yin_C_G0147_v199.md#separation) | I checked the common denominator and separation at the first nonzero coefficient. |
| [Finding](#finding) | [C147 v199 entropy](../../claims/Yin_C_G0147_v199.md#entropy) | I checked the two rounding bounds and the order of parameter choices. |
| [Finding](#finding) | [C147 v199 shifts](../../claims/Yin_C_G0147_v199.md#supports) | I checked the shift count and threshold band independently of the degrees. |
| [Finding](#finding) | [C147 v199 collision](../../claims/Yin_C_G0147_v199.md#collision) | I checked the entropy deficit, restored tails and exact short presentation. |
| [Finding](#finding) | [C345 v1004 torsion](../../claims/Yin_C_G0345_v1004.md#torsion) | I checked (5) in one variable with full multiplicities and integral signed exponents. |
| [Finding](#finding) | [C345 v330 cosets](../../claims/Yin_C_G0345_v330.md#cosets) | I checked minimal blocks, exact power equations and intersections. |
| [Finding](#finding) | [C345 v330 layers](../../claims/Yin_C_G0345_v330.md#multiplicity) | I checked the Euler derivative layers and the bound in terms of the number of terms. |
| [Finding](#finding) | [C262 v2](../../claims/Yin_C_G0262_v2.md#minimal-vanishing-order) | I checked the prime power and squarefree arguments for rational relations including repeated roots. |
| [Finding](#finding) | [C147 v149](../../claims/Yin_C_G0147_v149.md#support) | I used only the conjugate averaging and descending integer inversion. |
| [Finding](#finding) | [C992 v3](../../claims/Yin_C_G0992_v3.md#poisson) | I checked the single root formula and the smoothed product in (6) through (8). |
| [Finding](#finding) | [C345 v933](../../claims/Yin_C_G0345_v933.md#sampling) | I checked the boundary limit for convolution in the proof of (6). |
| [Finding](#finding) | [C992 v8](../../claims/Yin_C_G0992_v8.md#samples) | I checked the comparison with the grid removal in (3) and the distinct treatment of omitted roots here. |
| [Finding](#finding) | [C933 v35](../../claims/Yin_C_G0933_v35.md#records) | I checked the strict record definition (9) and the eventual hypotheses used for the pencil. |
| [Finding](#finding) | [C978 v8](../../claims/Yin_C_G0978_v8.md#statement) | I checked the normalized full relation, relative degree one, both embeddings and the positive alternative in (1). |
| [Finding](#finding) | [C978 v7](../../claims/Yin_C_G0978_v7.md#statement) | I matched the rank increase and generation used in the accepted gap to the reviewed extraction. |
| [Finding](#finding) | [C978 v7 substitutions](../../claims/Yin_C_G0978_v7.md#cone) | I checked the scope of the simultaneous substitutions required by the gap review. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | I checked probability arclength, natural logarithms, the leading term and boundary roots in arXiv v1, §1, pp. 1–2. |
| [Finding](#finding) | [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the centered signs, removal of origin factors and separate polynomial rows under TIFR Part I, §1.2, (1.2), pp. 1–4. |
| [Finding](#finding) | [Mil22 U001](../literature/Mil22/Yin_U001.md#cyclotomic-degree) | I checked irreducibility, degree and complete rational orbits using the Kea Books edition, Lemma 5.9 and Theorem 5.10, pp. 83–84. |
| [Finding](#finding) | [Smy71 U001 threshold](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | I checked the strict multiplicative threshold in the published theorem on p. 169 for the record specialization. |
| [Finding](#finding) | [Smy71 U001 inspection](../literature/Smy71/Yin_U001.md#smy71-u001) | I checked the scope of the published pp. 169–175 inspection and the endpoint qualification. |
| [Finding](#finding) | [R1473](Yin_R_G1473_v1.md#finding) | I compared the prior pair argument and recorded the limitation on matching its historical digest. |
| [Finding](#finding) | [R2347](Yin_R_G2347_v1.md#finding) | I checked the earlier coverage of the forward pair implication and complete torsion multiplicities. |
| [Finding](#finding) | [R562 v330](Yin_R_G0562_v330.md#bounded-energy-band-dips-review) | I compared the evidence for the precise rational cosets and their full multiplicities. |
| [Finding](#finding) | [R2832](Yin_R_G2832_v1.md#finding) | I checked the prior radial error and whole grid estimates at their original scope. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | I compared the evidence for the strict record reduction and its assumptions. |
| [Finding](#finding) | [R2671](Yin_R_G2671_v1.md#finding) | I checked the three-line gap review and its express dependence on the extraction. |
| [Finding](#finding) | [R2670](Yin_R_G2670_v1.md#finding) | I matched the accepted extraction to the exact text and required substitutions in R2671. |
