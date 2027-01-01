---
author: Yin
---

# Coefficient norms, cancellation and the height of the output in C1029 v6

## Finding

At 2027-01-01T13:17 UTC I found **no mathematical gap** in the [statement of C1029 v6](../../claims/Yin_C_G1029_v6.md#statement) or its proof at the stated scopes.
The first degree forces a height cost for every specified squarefree reduction.
The two original lifts and the scaled construction force coefficient costs under retention of all double poles.
The norm estimates leave the simultaneous bounded height question open.

Sheng Yin is the human author of this record.
I reviewed the entire working file `mathematics/claims/Yin_C_G1029_v6.md` at SHA-256 `46487E227A735A10A6B9EBED58EC075FEF62829735828E6792A715351263B51D`.
I worked as a delegated Codex reviewer in a fresh isolated context and took no part in developing or repairing the proof.
I received the fixed input, objective, startup facts and questions to test without proposer dialogue or defenses.
I formed my initial findings from the candidate and the relevant mathematical bodies of its dependencies with assessment histories withheld.
I then compared the applicable fixed decisions, review findings, bindings and local source evidence at the interfaces below.
This independent review covers the intermediate argument and makes no Claim adoption or Task decision.

### Parameters, records and height

The ceiling $\log 2$ gives coefficient bounds $2\binom ji$ at degree $j$ by expanding the root product with its leading coefficient.
Finiteness at bounded degree forces $d\to\infty$ on shrinking strict records.
A strict drop below the ceiling excludes a removable zero, a nonunit leading or constant coefficient and any proper factor of positive measure by additivity and nonnegativity on integer factors.
After the sign choice the minimizer is monic and irreducible.
Smy71 applies eventually because each root is an algebraic unit different from one and $e^\mu$ is strictly below the specified cubic root.
Reciprocity then gives constant coefficient one and even degree by pairing inverses without fixed points.
No assertion about the degrees of powers is needed.

The half-open dyadic interval contains a power of two and either allowed endpoint convention gives even $n$ for large $d$.
In (1) we have $N=2q^5 b$ or $2q^5 b+n$, with $b\asymp q\log q$ and $n\le q$.
Thus $q^6\le N\le q^7$ eventually, $m=N-q/2=nh$ and $h\to\infty$ uniformly even for very small $\mu$.
Exactly one permitted $k$ makes $h$ odd.
The square reduction uses $k=2dbM$ regardless of that parity.

For $Y\ne0$ the finite coefficient maximum of the pair is one at every prime by integrality and monicity.
Factoring $|P|^2$ from the circle maximum almost everywhere gives $H=2\mu+\mathbb E_\sigma I(R^\sigma)$ on the given presentation.
Both complex embeddings of a conjugate pair count, and extension repeats each embedding equally often.
For any nonzero integral Laurent polynomial over $K$, the average of its logarithmic measures is nonnegative since the leading coefficient contributes the log absolute norm divided by $[K:\mathbb Q]$ and the remaining root terms are nonnegative.
A common monomial shift preserves the coefficient norms, the circle moduli and the orders at the nonzero roots of $P$.

### Cancellation and the first possible degree

The residue $A\equiv X^N\bmod P^n$ gives coprimality since $P(0)=1$.
Differentiating $\theta Z=nX^{-m}P^{-n-1}F_1$ gives $F_2=P\theta F_1-(mP+(n+1)\theta P)F_1$ and $AY=BF_2+CPF_1$.
The hypothesis on $\theta A$ makes the rows integral, and monic division after a shift gives integral Laurent $Y$.
At a root $\alpha$ of $P$ this yields $Y(\alpha)=(n+1)(\theta P(\alpha))^2 B(\alpha)$, proving both directions of the double pole test.
At a simple root of $A$ the product rule on $X^{-m}P^{-n}A$ leaves $\theta^2 A-2(m+n\theta P/P)\theta A$ in the second derivative after removal of the common unit.
Clearing $P$ gives exactly (12), which suffices at all auxiliary poles by squarefreeness.

At zero and infinity $Z$ has leading powers $-m$ and $m$.
Thus $G_1$ tends to $-h,h$ respectively and $G_2$ tends to $mh$ at both ends.
For an ordinary pair of degree at most $L$, cancellation gives an ordinary output bounded in degree by $L+2d$.
Its two indicated coefficients are $h(mB_0-C_0)$ and $h(mB_L+C_L)$.
Either nonzero coefficient gives $H\ge\log h$ by the leading coefficient bound or by reversal and the integral norm of the second factor.

For every allowed $W$, the residue and constant terms make $\bar P$ a unit modulo $W$, and squarefreeness makes $\theta W$ a unit there.
These identities persist over $\mathcal O_K/p\mathcal O_K$.
Reducing (12) modulo $W$ leaves the factor $2\bar P(\theta W)^2$ multiplying $\bar B$.
After $\bar B=Wu$, dividing by the monic $W$ and reducing again forces $\bar C=-u\theta W+Wv$ and hence $\bar J=W(v+\theta u)$.
The argument reverses, and at cap $N+t$ the two multipliers have degrees at most $t$.
It also gives zero kernel below $N$ over the prime field and therefore in characteristic zero.

At cap $N$ the two free constants give rank $2N$ for the remainder equations over $\mathbb F_p$.
An invertible maximal minor lifts the solution $(u,v)=(1,0)$ over $\mathbb Z_{(p)}$.
Clearing denominators prime to $p$ leaves a nonzero scalar multiple of $W$ in the first entry modulo $p$, excluding divisibility by $P$ and retaining every original double pole by irreducibility.
Adding both zero endpoint conditions after dividing by $h$ gives $v=mu$ and $v-Nu=-mu$.
Since $0<2m-N=N-q<p$, this augmented integer matrix has full column rank modulo $p$ and over every number field.
This proves (2) even for a pair whose own reduction vanishes and without assuming retention.

### Shifted minors and multiplicities

For $e>0$ both $B$ and $J$ are nonzero.
A dependence among their first $e$ shifts gives $fV+gU=0$ for the reduced quotient $U/V=J/B$, with both multiplier degrees below $e$.
Coprimality forces $U\mid f$ and $V\mid g$, so the larger degree forces both multipliers to vanish.
Select a nonzero minor of size $2e$ before embedding.
Modulo the full ideal $p\mathcal O_K$ its columns lie in the span of the $t+e$ restricted shifts of $W$.
In the multilinear expansion after lifting those combinations, any term with more than $t+e$ combinations vanishes over $K$.
Thus the minor belongs to $p^{(e-t)_+}\mathcal O_K$, giving an absolute norm at least $p^{(e-t)_+[K:\mathbb Q]}$ even with ramification.

At each embedding orthogonalizing the restricted columns preserves the determinant and decreases or preserves their norms.
The Gram determinant bounds the absolute minor by $(\|B^\sigma\|_2\|J^\sigma\|_2)^e$.
Taking logarithms and dividing the norm comparison by the field degree proves (3).
Since $\|\theta B^\sigma\|_2\le2N\|B^\sigma\|_2$ and $NS_2=S_1$, the product inside the mean is at most $3n^2N^4\mathcal L_\sigma^2$.
The geometric mean bound and $n\le N^{1/6}$ give $12(e-t)\log N\le e((13/3)\log N+O_{L_0}(1))$ for $e>t$.
Rearrangement gives $e\le(36/23+O_{L_0}(1/\log N))t$ uniformly over the stated choices.
The cases $e\le t$ and constant quotient are immediate, and $t=0$ forces $e=0$ eventually under this bound.

Under the extra integer hypotheses in (5), $\deg D_B=N+t-e$ also when $J=0$.
At a root of $D_0=\gcd(D_B,A)$, (12) forces $C=0$ and $J=0$ forces $\theta B=0$.
These roots are nonzero and simple in $D_0$, so $D_0^2\mid B$.
Gauss's lemma gives integrality of the monic rational factor $D_0$ of $A$, and monic division preserves the square divisibility over the integers.
For multiplicity $a$ in $\bar D_0$, the nonzero reduction $Wu$ of $B$ forces multiplicity at least $2a-1\ge a$ in $u$.
Hence $\deg D_0\le t$.

Differentiation gives $B\theta^3Z+J\theta^2Z+(\theta C-nR)\theta Z=n(\theta R)Z$.
Multiplication by $C$ and substitution of $C\theta Z=nRZ-B\theta^2 Z$ give (15) with the positive $nR^2$ term.
At each zero of $D_B$, the exclusions of zero and the roots of $P$ and cancellation at $A$ ensure regularity.
Both terms on the right vanish to at least the multiplicity in $D_B$ since each contains $B$ or $J$ as a factor after expansion.
The order of $Z$ on the left equals the multiplicity in $D_0$ there.
Clearing by $P^4$ gives the displayed integral polynomial $U_R$, nonzero since $U_R(\alpha)=nY(\alpha)^2$ at every original root.
Thus $D_B/D_0$ divides $U_R$, giving degree at least $N-e$ in the gcd.

For the actual v5 lifts the rounding error at each coefficient is at most $p/2$ against the central size $2npN^4$.
For the centered rounding error, the full-circle $L^2$ norm of its $j$-th Euler derivative before multiplication by $2n$ is at most $(p/2)\sqrt{2m+1}\,m^j$.
With the two endpoint monomials and the bounded kernel derivatives off the exceptional arcs, this gives a bounded scaled square integral there.
The arc estimate below controls the remaining positive logarithms.
Thus for integer pairs of bounded cost retaining the poles, (16) gives bounded $H$ and forces both endpoints in (13) to vanish eventually.
At each occupied end the corresponding $B$ coefficient must then be nonzero, and $\|B\|_2\le L_0 nN^{3/2}<p$ gives $\bar B\ne0$.
For $t=o(N)$ the common degree is consequently at least $N-o(N)$.

### Arbitrary degrees and the signed comparison

In a common field, each pair at a zero of $A$ lies in the same one-dimensional kernel since $P\theta A$ is nonzero there.
Squarefreeness and shifted monic division give an integral Laurent quotient of the determinant by $A$.
When the determinant is nonzero the quotient has nonnegative mean measure.
Full-circle orthogonality and the product inequality in $L^2$ bound the integral of the absolute determinant by $2S_1S_2\mathcal L_{1,\sigma}\mathcal L_{2,\sigma}$.
Concavity of the logarithm and uniform restriction of embeddings give (6), including pairs over different fields.
If $B=0$, cancellation gives $A\mid C$ and hence $\mathrm m(A)\le\log(S_1\mathcal L)$, impossible under the stated strict inequality and cost bound.
The determinants then vanish for all admissible pairs of bounded cost.
Inversion fixes $Z,G_2$, negates $G_1$ and preserves cancellation and cost for $(B(1/X),-C(1/X))$, giving (7) for any such pair.
For the v5 rounding, the central term dominates the $O(npN)$ Laurent error and the excess in the logarithmic integral from $U/p_c^n$ is $O(1)$ by the arc bounds.
Subtracting $\log(n^2N^4)$ from the resulting measure gives $n\mu+\log(2p/n)+O(1)\to\infty$.

For (8), divisibility of $\theta Q$ by $n$ gives the same divisibility for $\theta^2Q$.
Thus $Y_Q$ is integral Laurent and $Y_Q(\alpha)=Q(\alpha)Y(\alpha)\ne0$ at every original root, since the integer Laurent $Q$ is prime to the irreducible $P$.
Consequently $0\le\mathbb E_\sigma\mathrm m(Y_Q^\sigma)=2\mu+\mathbb E_\sigma\int\log|R_Q^\sigma|\,d\nu$.
The bound $|R_Q^\sigma|\le2M_QV_\sigma$ has integrable logarithms because each maximum or norm dominates a nonzero scaled rational modulus and has integrable positive logarithm.
Here nonvanishing of $R_Q$ excludes two identically zero comparison functions.
Orthogonality gives $\int V_\sigma^2\,d\nu=\mathcal L_\sigma^2$, hence $\int\log V_\sigma\,d\nu\le\log\mathcal L_\sigma$.
These signs yield (8).
For $Q=1$ the positive logarithm estimate uses $\int\log^+ V_\sigma\,d\nu\le\frac12\log(1+\mathcal L_\sigma^2)$, proving (16).
Uniform control of each embedding suffices there.
A bound on the geometric mean alone does not bound that last average by this argument.

### Exceptional arcs and the two large constants

For any nonzero root the distance on the circle dominates the absolute angular difference in $[-\pi,\pi]$ divided by $\pi$.
Integrating the positive logarithm with numerator $\epsilon\le1$ therefore costs at most $\epsilon$.
Taking $\epsilon=\delta$ per root of $P$ and $\epsilon=\delta/(2N+d)$ for the closest root of $AP$ gives the two arc inequalities even with coincident directions.
Since $|z|\le1+|X-z|$ on the circle, each logarithmic derivative term costs at most $1/\rho$ and its Euler derivative at most $2/\rho^2$.
Including $m$ and the weight $n$ gives $|\Lambda|\le4N/\rho$ and $|\theta\Lambda|\le6N/\rho^2$.
The identity $\theta^2Z/Z=\Lambda^2+\theta\Lambda$ yields the factor $22N^{7/2}\rho^{-j}$ for both scaled derivatives.
The constant one and both $Q_s$ have polynomially bounded moduli and derivatives there.
Monotonicity of $x(1+\log(1/x))$ and $\delta\le2d/q^4$ give (17) and $\delta\log N=o(1)$.
A bound $M_Q\ll N^{-\lambda}$ off $E$ therefore gives an upper bound $-\lambda\log N+O_\lambda(1)$ for the full logarithmic integral whenever defined, with the positive part alone used on $E$.

For the second lift C1025 v5 applies with free length $d^5$ and the coefficient one prescribed at each end.
Both initial norms are $e^\mu$, $E_1=10d^2\log d/(d^5-2d)=o(1)$ and the rounding term is $2d^{10}$.
Thus $F$ can have degree $d^5+1$, both ends one and $\ell(F)\le3d^{10}\sqrt{d^5+2}\le d^{14}$.
Here $u\ge d|F|^2$ on the circle, $p_c\mid u$ and $\ell(D)\le d^{30}$.
The derivative of $(1+y)^4\Phi(y)$ is $(1+y)^3(n+4)\binom{n+3}{3}y^n$ for even $n$.
This proves positivity for $y\ge0$ and the inverse congruence through order $n$.

Each normalized kernel has coefficient sum in absolute value at most one, takes value one at its root and lies in $[0,1]$ on the circle.
Conjugation and inversion permute the factors, and the $n$ repetitions give the congruence of $U$ modulo $p_c^n$ with radius at most $qb(M-1)<N/2$.
Since $(n+4)f+ng<k/2$ eventually, the extreme terms of $L_c$ and $A_{0,c}$ have coefficients one.
Their residues give $A_{0,c}-L_c^n$ divisible by both $p_c^n$ and $D^4$, which are coprime by the inverse congruence.
Cancellation at the extremes leaves radius at most $m-4f-1$ after division for $J_0$.
Off $E$ the kernel bases have modulus at most $1/4$ and $|P|\ge(2/M)^d$.
Up to two derivatives retain the factor $4^{-b}$ with polynomial losses, and the v3 bound $300N^6q^{5q}4^{-b}\le1$ absorbs the growth of the other factors since $b\ge40q\log q$.
This verifies the bound for $V$ and its derivatives used in (18) and (19).

The first lift uses the two adjustments checked below with the added $a_0T_l$ omitted.
In both original lifts the base polynomial equals one at zero and $\alpha^N$ at every original root, so it is coprime to the parameter coefficient $2nX^mP^n$.
Each excludes fewer than $4N$ parameters by the derivative count below, leaving a common integer in $[N^{1000},N^{1000}+10N]$.
For the second lift $D_o=X^fD$ is monic reciprocal of degree $2f$ with constant coefficient one and has measure at least $\log d+2\mathrm m(F)\ge\log d$.
The residue $A_c\equiv(1+2nt_0)p_c^n\bmod D^4$ gives coprimality with $A$ and $Z-(1+2nt_0)$ divisible by $D^4$ after inverting $P$.
Differentiation thus gives $D_o^3\mid F_1$ and $D_o^2\mid F_2$.
Clearing a shift and dividing by the monic $AD_o^2$ proves integral divisibility of $Y$ by $D_o^2$ for integer pairs.
For nonzero output, $I(R)\ge\mathrm m(Y)-2\mu\ge2\log d-2\mu$.

In (18) the actual rounding error including both possible adjustments has absolute coefficient sum $O(N)$.
Thus $|\theta^jW_0|\ll wnN^{j+1}$ for $0\le j\le2$, with $w=1$ or $w\le q^{120}\le N^{20}$.
Nonnegativity of $V$ gives $Z\ge nt_0$ wherever finite on the circle, so $\mathrm m(A)\ge n\mu+\log(nt_0)$ suffices for the strict inequality before (7).
Differentiation removes the constant and gives $M_1\ll wN^{9/2}/t_0$ off $E$.
With (8) and (17) this yields exponents $1000-9/2=1991/2$ and $1000-20-9/2=1951/2$ in (9) over all number fields without a degree restriction on the pair.

### Two scaled choices with a common offset

For $D=1$ the formula reduces to $L_c=1+p_c^nT_{k-ng}$.
Odd $h$ gives $2l=m-n$, so $1<l<m-1$ and $l/N\to1/2$.
The new support after shifting by $m$ stays in $[1,2m-1]$.
Symmetry and $2m+nd=2N$ preserve both endpoints and reciprocity.
The displayed formula for $A$ gives both congruences, and differentiating it gives integral $\theta A/n$.

For $i\ge1$ the coefficient $(2n)^i\binom{1/n}{i}$ has valuation $i-v_2(i!)\ge1$ at two because each $1-jn$ is odd.
At odd primes the root recursion divides by the unit $n$.
The resulting integral series has argument $P^nT/L^n$ of positive order at both ends because the degree of $P^nT$ is below $2N$ and its constant coefficient vanishes.
The two unit endpoints of $L$ give the claimed leading terms after multiplication.
In the $(P)$-adic completion, $X$ and then $L$ are units, so the very same series gives the required residue $X^k$ modulo $P^n$.

The $a_0T_l$ term starts above degree one after shifting, as do the $aT_1$ and constant terms.
The change by $cT_{m-1}$ adds $2c$ to $A_1/n$, so odd $h$ permits $[X]F_1\equiv1\bmod h$.
Together with $F_1(0)=-h$ this gives primitivity.
The entire dependence on $t_s$ disappears from $\theta Z$.
Inversion forces the two fixed roots of $F_1$, and the change from $aT_1$ is $2aX^{m-1}P^{n+1}(X^2-1)$.
The constant term and values at the roots of $P$ make $R_0,Q_0$ coprime, and $Q_0(1)Q_0(-1)\ne0$.
The leading coefficient $h$ gives $\deg R_0=2N+d-2$ and $\deg R_0-\deg Q_0=m-1$.

For coprime $U_0,V_0$ of strictly decreasing degrees a repeated root determines the parameter uniquely and annihilates $U_0'V_0-U_0V_0'$.
Its leading coefficient is nonzero by the degree difference and its degree is below $2\deg U_0$.
Allowing two further exclusions at $1,-1$ leaves an admissible $a$ in $[0,10N+10]$ for the single common $F_1$.
For $s_-=\lceil N^{7/2}\rceil$ and $s_+=s_-+1$, the two actual intervals for $t_s$ start at $a_0s_-$ and $a_0s_+$ and each has length $10N$.
At either start $A$ has value one at zero and $\alpha^N$ at each original root, so it is coprime to the coefficient $2nX^mP^n$ of $\Delta$, of degree $m+nd<2N$.
Each construction excludes fewer than $4N$ offsets.
Their union misses an integer among the $10N+1$ offsets, giving squarefreeness at both distinct centers with exactly the same $c,a,\Delta$.
Both polynomials $Q_s$ satisfy $n\mid\theta Q_s$ since $n\mid l$.
Their difference is one, so at least one avoids $P$.

### Scaled derivatives and the actual height

The Laurent part of $E_0$ in (19) has radius at most $m$ and absolute coefficient sum $O(nN)$, including $2n\Delta$.
With $V\ge0$ this gives $Z\ge2na_0(s-2)-O(nN)\ge na_0s>1$ wherever finite on the circle.
Hence $X^{-N}A>0$ there by evenness of $n$ and equals one at the other circle points by congruence.
Off $E$ the relative error in $Z/(2na_0s)$ is $O(1/s+N/(a_0s))$.
On $E$ the same lower bound and $V\le |P|^{-n}$ bound the integral of the absolute logarithmic error by $O(\delta+q\delta(1+\log(1/\delta)))=o(1)$.
This proves the first formula in (10), and the main logarithm exceeds $\log(S_1S_2)$ by a quantity tending to infinity.
Since $|A|=|P|^n Z$ almost everywhere, the radical cost equals $(\mathrm m(A)-n\mu)/n\asymp(\log q)/n$ and tends to zero on shrinking records by $(\log q)/n\le\sqrt\mu+(\log n)/n$.

In $Q_s\theta^j Z-Z\theta^j Q_s$ the terms with $2na_0$ cancel exactly.
Off $E$, $|\theta^j E_0|\ll nN^{j+1}$ for $0\le j\le2$, and $|\theta^j Q_s|\le2l^j$ for $j=1,2$.
Multiplication by $N^{7/2-j}/|Z|$ bounds the residual by $O(N^{9/2}/a_0)=O(N^{-11/2})$.
Dividing by $Q_s\ge s-2$ makes the scaled derivative error $O(N^{-9})$.
For either integer $s$ the common factor $N^{7/2}/(s+2\cos(lv))$ differs from one by $O(N^{-7/2})$ uniformly.
The amplitudes $2l/N\to1$ and $2(l/N)^2\to1/2$ multiply $|\sin(lv)|$ and $|\cos(lv)|$ respectively.
At least one trigonometric factor is at least $1/\sqrt2$, giving an absolute positive lower bound for the larger modulus.
The deficit $1-2l/N=(ng+n)/N\ge1/N$ absorbs both errors in the first upper bound, and $2(l/N)^2\le1/2$ suffices for the second.
Thus $c_*\le M_1\le1$ off $E$ for both choices.
Equation (17) gives both positive logarithmic integral bounds, while (8) with $Q_s$ gives (11) for every choice avoiding $P$.

For a primitive squarefree $F_1$, C1029 v2 has $\Delta_2=1$.
The two rows have gcd one including content, and their Laurent ideal contains a positive integer by clearing a rational identity.
The quotient ring is finite by reduction at each prime of that integer followed by the filtration with multiplicities, since some row survives at each prime.
Repetition of powers of the unit $X$ gives one binomial $X^T-1$ for every field.
It avoids all roots of $P$ and increases the height by at most $\log 2$, also after clearing Laurent shifts.
This gives the unrestricted infimum comparison without a coefficient bound.
Large coefficients in (9) or (11) alone give no lower bound for $I(R)$ through (16).

Under retention, coprimality with $P$ survives every embedding and all nonzero finite poles of $Y/P^2$ form exactly that rational orbit, each of order two.
A torsion root would force $\mu=0$.
C904 v309 (7) applies to the actual pair at $H\ge2\mu$, with $P_2=P$ and weight one on order two.
The resulting bound $\mu\gg(1+H)^3 e^{-36H}$ is uniform in the field.
In that input the averaged mass is at most two, the common shifts at $\tau=ce^{-4H}$ give box dimension and logarithmic radius $O(e^{4H})$, and the logarithm of the support size is $O(e^{8H})$.
The two conjugate spans preserve the respective minimum orders, and the positive part of their difference recovers the invariant pole multiplicities.
The integer row length bound then gives the order selection parameter $O(e^{12H})$, yielding the stated exponent by the decreasing function $\log(2+x)/x$ cubed.
A uniform bound for $H$ along shrinking records would contradict $\mu\to0$ by this inequality.
The argument leaves existence of such simultaneous choices unresolved.

### Evidence and limits of reliance

I used the proved decision in v5 for the retained v1 arguments.
The v1 decision leaves the regular term open.
From $A\equiv X^N\bmod P^n$ and $n\ge2$ we have $\theta A(\alpha)/A(\alpha)=N$, giving the regular value $g-1-\alpha P''(\alpha)/(2P'(\alpha))$ in v5.
Only regularity enters the pole calculation, and the distance bounds supply uniformity separately.
The v1, v2, v3 and v5 mathematical bodies through the final prose newline match the respective digests in R3304 through R3309 and R3312 through R3313.
I checked the relevant arguments and review coverage of the specific inputs listed below.
I used reviewed upstream results at these interfaces without repeating every upstream proof.

I found the source evidence sufficient at the actual uses.
I used the local inspections of the identified editions and did not independently re-audit the original publications.
Den09 supplies the normalized integral.
After removing a monomial at zero, Hay59 (1.2) cancels the negative root logarithms in $\log|P(0)|$ and leaves the leading coefficient and all positive root logarithms with multiplicity.
Boundary zeros have integrable logarithms and zero correction.
This uses the centered formula with real log modulus and avoids the defective electronic theorem display.
In Smy71 the nonreciprocal branch has $0<1/\Lambda<1$ for the source's multiplicative measure $\Lambda$, so the constant endpoint of the coefficient lemma is absent.
I used the full-circle definition at the top of Sha23 p. 97, avoiding the two incorrect upper limits below (8.1).
Axl24 supplies the successive span property, and Hun74 applies over the unique factorization domain $\mathbb Z$.
The determinant and orthogonality calculations above give the required inequalities directly.

The mathematical body of C858 v4 through its last prose newline has SHA-256 `6C6DFF950B699F4F0D7120489FF47B4F51A6298A80AF3944DDCC8C5BAA65FD81`, different from the earlier file digest in R1497.
I checked the current root test directly and used the recorded PS24 statement inspection for attribution only.
I infer no byte identity for that earlier file and no additional proof coverage from the digest comparisons.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1029 v6 Question and comparisons](../../claims/Yin_C_G1029_v6.md#origin) | I checked which restrictions concern a prescribed numerator, the first degree and the two earlier constructions. |
| [Finding](#finding) | [C1029 v6 Statement](../../claims/Yin_C_G1029_v6.md#statement) | I checked all hypotheses, field ranges, alternatives, quantifiers and conclusions (1) through (11). |
| [Finding](#finding) | [C1029 v6 Pole equations](../../claims/Yin_C_G1029_v6.md#poles) | I checked integral division, the exact pole test, cancellation and both endpoint coefficients. |
| [Finding](#finding) | [C1029 v6 First degree](../../claims/Yin_C_G1029_v6.md#square) | I checked reduction over the full quotient ring, rank, existence and the height bound for every allowed square. |
| [Finding](#finding) | [C1029 v6 Shifted minors](../../claims/Yin_C_G1029_v6.md#minors) | I checked independence, prime divisibility, field norms and the uniform constant in (4). |
| [Finding](#finding) | [C1029 v6 Common divisor](../../claims/Yin_C_G1029_v6.md#common) | I checked the loss at shared roots with multiplicities and the extra hypotheses for bounded integer pairs. |
| [Finding](#finding) | [C1029 v6 Two pairs](../../claims/Yin_C_G1029_v6.md#direction) | I checked the compositum, determinant bound, zero first entry, inversion and strict mass condition. |
| [Finding](#finding) | [C1029 v6 Signed logarithm](../../claims/Yin_C_G1029_v6.md#comparison) | I checked nonvanishing, integrability, the mean coefficient norm bound and the direction of (16). |
| [Finding](#finding) | [C1029 v6 Exceptional arcs](../../claims/Yin_C_G1029_v6.md#arcs) | I checked the distance integrals and both derivative bounds with uniform constants. |
| [Finding](#finding) | [C1029 v6 Original lifts](../../claims/Yin_C_G1029_v6.md#lifts) | I checked both actual roundings, the common parameter interval and the two exponents in (9). |
| [Finding](#finding) | [C1029 v6 Scaled parameters](../../claims/Yin_C_G1029_v6.md#choices) | I checked the three expansions and the common choices of both adjustments and the offset at the two distinct centers. |
| [Finding](#finding) | [C1029 v6 Scaled estimates](../../claims/Yin_C_G1029_v6.md#scale) | I checked positivity, mass, the radical cost, both derivative amplitudes, the residual and (11). |
| [Finding](#finding) | [C1029 v6 Height consequences](../../claims/Yin_C_G1029_v6.md#limits) | I checked the scope of the norm obstructions, the separate signed cost and the full pole class implication. |
| [Finding](#finding) | [G0002 v1 objective](../../tasks/Yin_T_G0002_v1.md#contract) | I compared the original question and the normalization only. |
| [Finding](#finding) | [C1029 v5 statement](../../claims/Yin_C_G1029_v5.md#statement) | I used the corrected scope of the square construction. |
| [Finding](#finding) | [C1029 v5 calculation](../../claims/Yin_C_G1029_v5.md#calculation) | I checked the regular value and double coefficient at each original root. |
| [Finding](#finding) | [C1029 v5 assembly](../../claims/Yin_C_G1029_v5.md#assembly) | I identified the v1 arguments retained for the lift, mass, cancellation, estimates and rank. |
| [Finding](#finding) | [C1029 v1 statement](../../claims/Yin_C_G1029_v1.md#statement) | I matched the parameters, residues and rounded estimates under the v5 correction. |
| [Finding](#finding) | [C1029 v1 lift](../../claims/Yin_C_G1029_v1.md#lift) | I checked the prescribed residue rounding error and central interval. |
| [Finding](#finding) | [C1029 v1 circle](../../claims/Yin_C_G1029_v1.md#circle) | I checked the dominant central term and the mass used in the strict inequality. |
| [Finding](#finding) | [C1029 v1 poles](../../claims/Yin_C_G1029_v1.md#poles) | I checked (12), cancellation at auxiliary roots and both ends under the corrected convention. |
| [Finding](#finding) | [C1029 v1 degree](../../claims/Yin_C_G1029_v1.md#degree) | I checked the modular kernel, rank and lifting of a retaining integer pair. |
| [Finding](#finding) | [C1029 v1 estimates](../../claims/Yin_C_G1029_v1.md#estimates) | I checked (3) and (6) on the rounded lift at each embedding. |
| [Finding](#finding) | [C1029 v2 statement](../../claims/Yin_C_G1029_v2.md#statement) | I specialized (4) and (5) to order two and primitive squarefree first numerator. |
| [Finding](#finding) | [C1029 v2 recursion](../../claims/Yin_C_G1029_v2.md#recursion) | I checked (8) with the shift equal to nh and the common factor calculation. |
| [Finding](#finding) | [C1029 v2 necessity](../../claims/Yin_C_G1029_v2.md#necessity) | I checked shifted monic division for integral Laurent rows. |
| [Finding](#finding) | [C1029 v2 finite](../../claims/Yin_C_G1029_v2.md#finite) | I checked the finite quotient and the single binomial for every coefficient field. |
| [Finding](#finding) | [C1029 v2 height](../../claims/Yin_C_G1029_v2.md#height) | I checked the additive height cost at unrestricted degrees and the infima over fields. |
| [Finding](#finding) | [C1029 v3 statement](../../claims/Yin_C_G1029_v3.md#statement) | I matched the strict dyadic range, odd shift parameter, expansions and two multiplicity conclusions. |
| [Finding](#finding) | [C1029 v3 factor](../../claims/Yin_C_G1029_v3.md#factor) | I checked the prescribed multiple, inverse polynomial, positivity and coefficient sums. |
| [Finding](#finding) | [C1029 v3 lift](../../claims/Yin_C_G1029_v3.md#lift) | I checked kernel symmetry, interpolation, extreme coefficients, support and rounding. |
| [Finding](#finding) | [C1029 v3 branches](../../claims/Yin_C_G1029_v3.md#branches) | I checked one series in all three completions. |
| [Finding](#finding) | [C1029 v3 simple](../../claims/Yin_C_G1029_v3.md#simple) | I checked how the two adjustments force primitivity and simple roots. |
| [Finding](#finding) | [C1029 v3 constant](../../claims/Yin_C_G1029_v3.md#constant) | I checked the common integer in the interval of length ten times N. |
| [Finding](#finding) | [C1029 v3 multiple](../../claims/Yin_C_G1029_v3.md#multiple) | I checked cube divisibility and the resulting signed cost for nonzero integer output. |
| [Finding](#finding) | [C1029 v3 bounds](../../claims/Yin_C_G1029_v3.md#bounds) | I checked the linear rounding estimate and the derivatives of the rational remainder through order two. |
| [Finding](#finding) | [C1029 v3 arcs](../../claims/Yin_C_G1029_v3.md#arcs) | I checked the two distance estimates and their scope for the modified lift. |
| [Finding](#finding) | [C1028 v1 support](../../claims/Yin_C_G1028_v1.md#support) | I used only the eventual hypotheses on shrinking strict records. |
| [Finding](#finding) | [C933 v35 records](../../claims/Yin_C_G0933_v35.md#records) | I checked attainment and the reduction to even reciprocal minimizers with the leading coefficient included. |
| [Finding](#finding) | [C858 v4 root-test](../../claims/Yin_C_G0858_v4.md#root-test) | I checked dyadic sufficiency with witness one and the current direct coefficient proof. |
| [Finding](#finding) | [C904 v284 rows](../../claims/Yin_C_G0904_v284.md#rows) | I checked the column norm argument used in (4) at the orthogonalization step. |
| [Finding](#finding) | [C904 v313 statement](../../claims/Yin_C_G0904_v313.md#statement) | I matched the joint height of the given pair in (1). |
| [Finding](#finding) | [C904 v313 places](../../claims/Yin_C_G0904_v313.md#places) | I checked the field averages, finite maximum and monomial invariance. |
| [Finding](#finding) | [C904 v309 statement](../../claims/Yin_C_G0904_v309.md#statement) | I matched the pair height and arbitrary coefficient field convention. |
| [Finding](#finding) | [C904 v309 orders](../../claims/Yin_C_G0904_v309.md#orders) | I checked the whole pole class hypothesis and (7) with weight one on order two. |
| [Finding](#finding) | [C904 v309 descent](../../claims/Yin_C_G0904_v309.md#descent) | I checked the rational pivot rows and the length bound (6) used in (7). |
| [Finding](#finding) | [C904 v309 box](../../claims/Yin_C_G0904_v309.md#box) | I checked the common shift parameters and the averaged mass bound. |
| [Finding](#finding) | [C904 v309 minima](../../claims/Yin_C_G0904_v309.md#minima) | I checked recovery of invariant multiplicities from the two spans. |
| [Finding](#finding) | [C904 v309 shortening](../../claims/Yin_C_G0904_v309.md#shortening) | I checked the class selection and the exponent in the quantitative estimate. |
| [Finding](#finding) | [C1025 v5 statement](../../claims/Yin_C_G1025_v5.md#statement) | I used (1) and (2) with one prescribed coefficient at each end and free length equal to the fifth power of the degree. |
| [Finding](#finding) | [C1025 v5 factor](../../claims/Yin_C_G1025_v5.md#factor) | I checked the two one-term Taylor norms. |
| [Finding](#finding) | [C1025 v5 projection](../../claims/Yin_C_G1025_v5.md#projection) | I checked the placement of the two reflected blocks in the length used by v3. |
| [Finding](#finding) | [C1025 v5 integer](../../claims/Yin_C_G1025_v5.md#integer) | I checked the size of the rounding term at that length. |
| [Finding](#finding) | [C1025 v6 peaks](../../claims/Yin_C_G1025_v6.md#peaks) | I checked the original kernel and angular inequalities with the new parameters supplied by v3. |
| [Finding](#finding) | [C147 v310 shifts](../../claims/Yin_C_G0147_v310.md#shifts) | I matched the mass and the exterior sum for the box in C904 v309. |
| [Finding](#finding) | [C147 v303 statement](../../claims/Yin_C_G0147_v303.md#statement) | I matched the integer list and the complete order classes required in (2). |
| [Finding](#finding) | [Den09 mahler-measure](../literature/Den09/Yin_U001.md#mahler-measure) | I used natural logarithms and Haar probability in arXiv 0905.0604v1, Section 1, pp. 1-2. |
| [Finding](#finding) | [Den09 root-formula-scope](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the local deduction of the root sum with the leading coefficient and multiplicities. |
| [Finding](#finding) | [Hay59 hay59-u001](../literature/Hay59/Yin_U001.md#hay59-u001) | I used the TIFR electronic edition, Part I, Section 1.2, pp. 3-4, (1.2), including boundary zeros. |
| [Finding](#finding) | [Smy71 smy71-statement-and-conventions](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | I checked the strict multiplicative threshold on printed p. 169. |
| [Finding](#finding) | [Smy71 smy71-u001](../literature/Smy71/Yin_U001.md#smy71-u001) | I retained the inspection limits and the qualification for the proof on pp. 169-175. |
| [Finding](#finding) | [Smy71 smy71-coefficient-lemma](../literature/Smy71/Yin_U001.md#smy71-coefficient-lemma) | I checked the singular constant endpoint of the coefficient lemma. |
| [Finding](#finding) | [Smy71 smy71-inner-products](../literature/Smy71/Yin_U001.md#smy71-inner-products) | I checked the common constant in the nonreciprocal branch. |
| [Finding](#finding) | [Axl24 schur](../literature/Axl24/readme.md#schur) | I used only Gram-Schmidt preservation of successive spans in the fourth edition, 6.32, p. 201. |
| [Finding](#finding) | [Hun74 primitive-products](../literature/Hun74/readme.md#primitive-products) | I used Lemma III.6.11, pp. 162-163, for the primitive product over the integers. |
| [Finding](#finding) | [Sha23 fourier-scope](../literature/Sha23/readme.md#fourier-scope) | I used full-circle Fourier orthogonality at the top of p. 97. |
| [Finding](#finding) | [Erd32 erd32-u001](../literature/Erd32/Yin_U001.md#erd32-u001) | I checked the open prime interval in the v1 parameters at the statement scope of pp. 197-198. |
| [Finding](#finding) | [R3304](Yin_R_G3304_v1.md#finding) | I checked the scope of the regular remainder objection in v1. |
| [Finding](#finding) | [R3305](Yin_R_G3305_v1.md#finding) | I checked the distinction between the rounded estimates and the rank assertion for general lifts. |
| [Finding](#finding) | [R3312](Yin_R_G3312_v1.md#finding) | I checked the corrected local use, the retained uniform bounds and the degree calculation. |
| [Finding](#finding) | [R3313](Yin_R_G3313_v1.md#finding) | I checked the v1 input correspondence and the squarefree kernel at the first degree. |
| [Finding](#finding) | [R3306](Yin_R_G3306_v1.md#finding) | I checked coverage of the v2 Laurent ideal over all fields. |
| [Finding](#finding) | [R3307](Yin_R_G3307_v1.md#finding) | I checked coverage of the common exponent and the two height infima. |
| [Finding](#finding) | [R3308](Yin_R_G3308_v1.md#finding) | I checked the reviewed short multiple used in the second v3 construction. |
| [Finding](#finding) | [R3309](Yin_R_G3309_v1.md#finding) | I checked the v3 input limits and the scope of the root extraction evidence. |
| [Finding](#finding) | [R3288](Yin_R_G3288_v1.md#finding) | I checked the strict minimum and irreducibility argument. |
| [Finding](#finding) | [R3289](Yin_R_G3289_v1.md#finding) | I checked the unit threshold and inverse pairing on records. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | I checked the record argument through reciprocity and parity. |
| [Finding](#finding) | [R1497](Yin_R_G1497_v1.md#finding) | I used the PS24 statement check for the dyadic criterion at arXiv 2406.12010v1, Theorem 1.1 and Proposition 1.2, pp. 1-2. |
| [Finding](#finding) | [R1835](Yin_R_G1835_v1.md#source-completeness-and-prior-evidence) | I checked the distinction between the full-circle definition and the erroneous integration limits in Sha23. |
| [Finding](#finding) | [R2221](Yin_R_G2221_v1.md#finding) | I checked the column determinant estimate after row restriction. |
| [Finding](#finding) | [R2875](Yin_R_G2875_v1.md#finding) | I checked the normalization under field extension. |
| [Finding](#finding) | [R2861](Yin_R_G2861_v1.md#finding) | I checked coverage of the order comparison and uniform bound in C904 v309 (7). |
| [Finding](#finding) | [R3276](Yin_R_G3276_v1.md#finding) | I checked the rounding cost at the free length used for the short multiple. |
| [Finding](#finding) | [R3277](Yin_R_G3277_v1.md#finding) | I checked preservation of the prescribed ends under integer correction. |
| [Finding](#finding) | [R3283](Yin_R_G3283_v1.md#finding) | I checked the kernel normalization with repeated directions. |
| [Finding](#finding) | [R3285](Yin_R_G3285_v1.md#finding) | I checked the symmetry and angular estimate used by the adapted kernels. |
| [Finding](#finding) | [R2554](Yin_R_G2554_v1.md#finding) | I checked coverage of the exterior sum for arbitrary mass at most two. |
| [Finding](#finding) | [R2544](Yin_R_G2544_v1.md#finding) | I checked coverage of nonconstant selections of whole order classes. |
