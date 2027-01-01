---
author: Yin
---

# Independent review of the signed section bounds in C1028 v2

## Finding

At 2027-01-01T11:33 UTC I found no mathematical gap in the full statement and argument of [C1028 v2](../../claims/Yin_C_G1028_v2.md#statement), including (1)–(8) and the stated applications.
I verified the entire working file against SHA-256 `0DD0DA1AF869D99BEE97AEBA0A4A9200DD7206FA4B680CFAED5768362C05E206`.
Sheng Yin is the human record author.
I worked as a delegated Codex reviewer in a fresh isolated context and took no part in proof development.
I formed my initial findings from the candidate and the necessary mathematical passages with assessment histories withheld.
I then checked the applicable input decisions, review findings, source evidence and the cited mathematical context.
I received no development dialogue or defense of the argument.

### Rational identities and the estimate for one class

For any rational function, multiplying its denominator over the rotations makes an invariant denominator in $z^q$.
Collecting powers of the resulting numerator proves existence of the sections, and $q^{-1}\sum_{\omega^q=1}\omega^{n-j}$ selects exactly $n\equiv j\bmod q$, including negative $n$.
Thus (2) holds rationally, with boundary values used off the finite union of rotated pole sets.
At a pole the identity compares local Laurent expansions.
It requires no convergence of a Fourier series on the circle.

Logarithmic differentiation gives $W(z)=\sum_\alpha(1-z/\alpha)^{-1}$ since $1-z/(z-\alpha)=\alpha/(\alpha-z)$.
For $|\alpha|\ge1$, the powers $i+qk$ with $k\ge0$ give $\alpha^{-i}/(1-\alpha^{-q}y)$, first near zero and then rationally.
For $|\alpha|<1$, the indices of the negative powers start at $q-i$ and increase by $q$, giving $-\alpha^{q-i}y^{-1}/(1-\alpha^qy^{-1})$.
In particular the first negative exponent in class zero is $-q$.
Each group has coefficient mass at most one after division by $d$ and removal of the common unit phase.

Splitting real and imaginary parts by sign gives at most eight nonnegative combinations $H$ with $H(0)\le1$.
For $|b|\le1$ the real part of $(1-bv)^{-1}$ is $(1-\Re(bv))/|1-bv|^2$ wherever regular on the closed disk.
Consequently $|1+\lambda H|^2\ge1+\lambda^2|H|^2$ for $\lambda>0$, and $1+\lambda H$ is regular and zero-free in the open disk.
Applying the centered formula separately to its reduced numerator and denominator gives mean log modulus $\log(1+\lambda H(0))\le\lambda$.
A boundary factor of any finite order has an integrable logarithmic singularity and contributes zero to the radial correction.
Inversion preserves probability arclength.
Bounding the sum by eight times the largest modulus and summing the eight positive logarithms with $\lambda=8/u$ gives (7) with $C_1=64$.
This uses the positive real part method of C992 v1 without needing its reversal identities.

### Uniform loss for the multiplier

Since $P\nmid B$, the mass $M$ is positive and $s\ge1$.
The exponent $(b+i_r-j)/q$ is integral, so the factor $y^{(b+i_r-j)/q}$ has unit modulus on the circle.
This gives the stated weighted bound even for arbitrarily separated negative exponents.
On $X_r\ge u$ the positive logarithm at scale $u/e$ is at least one.
Integrating the tail bound $eC_1/u$ from $1$ to $s$ gives $\int\min(X_r,s)\,d\nu\le1+eC_1\log s$, including $s=1$.
Each summand is recovered from its truncation by multiplying by $\max(1,X_r/s)$, which is bounded by the common product.
The logarithmic cost of the first factor in the displayed bound before (8) is at most $(1+eC_1\log s)/(1+\log s)\le eC_1$.
The product costs at most $sC_1/s=C_1$ by (7).
Thus $I(V_j/t)\le\log(1+h/t)+64(1+e)$ for all $t>0$ independently of $p$, the occupied classes and the shifts.

### Poles and the two independent infima

The coefficient congruence makes $F=(PE-BDR)/p$ integral, including when $p=1$.
A torsion root of the irreducible monic $P$ would make its measure zero.
At every root $\alpha$, clearing a Laurent power and using primitive divisibility gives $B(\alpha)\ne0$.
Separability, $\alpha\ne0$ and $D(\alpha)\ne0$ give $F(\alpha)=B(\alpha)D(\alpha)\alpha P'(\alpha)/p\ne0$.
The simple poles at these roots survive every cancellation.
The other nonzero poles can only be torsion.

After the common shift the rotated product of $T_0$ and the product omitting the identity both have rational algebraic integer coefficients by Galois invariance.
The full product is invariant under rotation and equals $T_1(z^q)$.
Thus the collected numerators are integral, and invariance under powering and rotation gives $m(T_1)=q\mu$.
Each cyclotomic factor has zero measure at every multiplicity.
Distinct torsion roots can coalesce under powering and can have unequal multiplicities without affecting any nontorsion fiber or the measure calculation.

At $z=\alpha$ only the identity rotation has a pole.
Writing $\rho$ for the residue of $Y$ there, the coefficient of $(y-\alpha^q)^{-1}$ in $y^{-a_i}Y_i$ is $\rho\alpha^{q-1-i-qa_i}$ by $dy/dz=q\alpha^{q-1}$.
Consequently both numerators are nonzero and the ratio is $\alpha^{k-j+q(a_k-a_j)}$.
The exponent has gcd $g$ with $q$ for every pair of integer shifts.
The common nonzero nontorsion poles are exactly the $d$ distinct conjugates of $\alpha^q$.
Their monic minimal polynomial has measure $q\mu$, so their absolute logarithmic heights sum to $q\mu$.
In particular the parameter of C986 v31 is exactly $\lambda=g\mu>0$ here.

I checked the uniformity of (4) in C986 v31 through its integer presentation and order selection.
In this comparison $H$ denotes the larger of the two transformed logarithmic heights.
For each pair the same multiplier controls an adapted integral row of measure at most $2H+O(1)$ and the denominator, even for an ill-conditioned complex change of determinant one.
If $a$ is the nonzero numerator coefficient of the adapted combination and $U,V$ are the resulting integral rows, a nonzero minor is divisible by $a$ and has modulus at most $2\ell(U)\ell(V)$, where $\ell$ is the sum of absolute coefficients.
The two products in the fifth row of C986 have distinct residues, and the extra generator for the shifted exponent costs one coordinate regardless of its size or sign.
The test on the five orders selects whole classes even with common factors, since dividing by the two denominators leaves the same leading cancellation test.
It selects $\alpha$, and the ratio of any two selected points over the same pole is killed by both $q$ and $k-j+q(a_k-a_j)$, giving at most $g$ points per fiber.
The height sum of the selection is at most $\lambda$ by the power law, and the box parameter of C147 v303 is $O(e^{8H})$ when $q\mu\le1$.
For denominator measure at most one the resulting $\lambda\gg(1+H)^3 e^{-24H}$ gives $\log(2+1/\lambda)\ll1+H$ and then $e^{2H}\gg L(\lambda)$.
The presentations and the order estimate use the respective fixed inputs C147 v293, v310 and v303.

Take $0<\kappa\le1$ absolute with $e^{2H}\ge\kappa L(g\mu)$ for the larger height.
Both triangular matrices have determinant one.
Factoring $t^{1/2}|T_1|$ from the maximum norm and using $|y^{-a_i}|=1$ gives exactly $q\mu+\tfrac12\log t+I((Y_i-c_iX^{a_i})/t)$ for each height.
All the logarithmic integrals are finite since the rational functions have only finitely many singularities of finite order.
The triangle inequality for $Y_i=A_i-V_i$ costs at most $\log 2$ in addition to the two positive logarithms.
Using $q\mu\le1$ and (8) therefore permits
$$
C_0=1+\log 2+64(1+e)+\tfrac12\log(1/\kappa).
$$
For each $\epsilon>0$ choose both monomials independently within $\epsilon$ of their respective infima.
The larger cost increases by at most $\epsilon$ over the larger infimum, which proves (3) on letting $\epsilon$ decrease to zero.

### Counts, centering and applications

For the threshold with $g=1$, the exceptional set is disjoint from its translate by one, including across the cyclic endpoint and for $q=2$.
It has at most $\lfloor q/2\rfloor$ members, and at most one for prime $q$ because every pair then has gcd one.
Taking $c_*=\exp(-2(C_0+2))$ gives (4) once $h/(c_*L(\mu))\le e-1$, which holds eventually for bounded $h$.
At $t=1$ the additional loss is at most $\log(1+\sup h)$.
These counts allow different classes at different scales.

For $D=1$, write $E'=E-pK$ using one integral Laurent polynomial $K$ obtained by rounding every $e_n/p$ to a nearest integer, with either tie choice.
This keeps finite support and changes $F$ to $F-PK$, preserving its values at the roots and leaving $h$ unchanged.
Apply (4) once to $E'$ to obtain a single set of classes before choosing any deletions.
The classes counted for the original representative need not be used.
In each selected class the allowed monomial cancels the coefficient at $(m-j)/q$ for every $m\equiv j\bmod q$, including a missing term.
The remaining exponents $r=(n-j)/q$ are distinct integers.
For two such exponents $r,r'$ the full-circle integral of $y^{r-r'}$ against $\nu$ equals one if $r=r'$ and zero otherwise.
Expanding the squared modulus therefore gives precisely the sum in (5), since $|[X^n]E'|/p=\|e_n/p\|_{\mathbb R/\mathbb Z}$.
The inequality $\log^+x\le x^2$ forces this sum to be at least $c_*^2L(\mu)^2$ for every such $m$.
When the permitted $q$ equals $\lfloor1/\mu\rfloor$, at least $1/(4\mu)$ classes contribute on the tail.
Their contributions add after any simultaneous deletions, and the surviving residue support has size at least four times the resulting energy.
This gives (5)–(6) with absolute constants and excludes a bounded centered Euclidean coefficient norm divided by $p$ under those hypotheses.

For $p>d$ prime the reductions of $P$ and the signed cyclotomic product $C$ are nonzero, so $PE\equiv CR\bmod p$ is equivalent to $E/C=R/P$ in $\mathbb F_p(X)$.
For a product $B=C$ of $r$ binomials with $D=1$, all zeros are torsion and $s\le M\le2^r$ even with coincidences or repetitions.
Hence $h\le(1+r\log 2)2^r$ is bounded independently of the periods for fixed $r$.
For $B=1$ and $D=C$ one has $h=d/p$ and (3)–(4) concern the sections of $E/(pC)$ with arbitrary cyclotomic multiplicities.
The coefficient conclusion uses the polynomial sections for $D=1$.

At a strict decrease below $\log 2$, the leading coefficient has modulus one, a zero root is removable and a factorization would give a lower-degree positive competitor of no larger measure.
For a root $\alpha$, if $L_0=\mathbb Q(\alpha^n)$ were a proper subfield of $K_0=\mathbb Q(\alpha)$, the integral norm $\gamma=N_{K_0/L_0}\alpha$ would have lower degree.
The extensions of each embedding of $L_0$ give the same modulus on $\alpha$, so $m(P)=[L_0:\mathbb Q(\gamma)]m(\gamma)$ with $m(\gamma)$ the measure of its minimal polynomial.
This contradicts strict decrease even at equality and gives distinct powered roots for every positive exponent.
The record application assumes shrinking records and the required congruence.

Finally (2) bounds the section modulus by the maximum over its fiber.
The positive part of the logarithm is bounded by the sum of those of the $q$ rotated values, yielding $I(A_j)\le q I(A)$.
The same values enter every section, so the counts give no additive lower bound on the original integral by this reasoning.
This intermediate review makes no Task determination.

### Source evidence and review limits

I found the cited evidence sufficient for the uses above.
Den09 supplies the normalization and the local root calculation follows from Hay59 after removal of zero roots, retaining the logarithm of the absolute leading coefficient.
The absolute height convention in Smy08 divides total measure by degree.
Hun74 supplies the primitive product rule, and monic division also gives the divisibility step directly.
I used the full period at the top of page 97 of Sha23 and checked the warning in R1835 about the limits printed below (8.1).
I used the local source inspections and the fixed reviews below at their indicated scopes.
I did not reread the external originals or independently reprove every transitive input.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Question](../../claims/Yin_C_G1028_v2.md#origin) | I checked the proposed use of two sections and the separate circle estimate. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G1028_v2.md#statement) | I checked (1)–(4) for all allowed data, both counts and the uniformity of the constants. |
| [Finding](#finding) | [Applications](../../claims/Yin_C_G1028_v2.md#residues) | I checked (5)–(6), the deletion quantifiers, both choices of multiplier and the record hypotheses. |
| [Finding](#finding) | [One progression](../../claims/Yin_C_G1028_v2.md#derivative) | I checked both rational expansions, the zero class and the boundary mean in (7). |
| [Finding](#finding) | [Several classes](../../claims/Yin_C_G1028_v2.md#multiplier) | I checked the Laurent shifts, truncation and the loss in (8). |
| [Finding](#finding) | [Comparison](../../claims/Yin_C_G1028_v2.md#comparison) | I checked integrality, surviving poles, the shifted ratio, the heights and both infima. |
| [Finding](#finding) | [Centering](../../claims/Yin_C_G1028_v2.md#deletion) | I checked simultaneous reduction and orthogonality for every allowed deletion. |
| [Finding](#finding) | [Scope](../../claims/Yin_C_G1028_v2.md#limits) | I checked the comparison with the original integral and the limits of the count. |
| [Finding](#finding) | [C986 v31 heights](../../claims/Yin_C_G0986_v31.md#heights) | I checked (4) for a shared simple pole with independent complex matrices and denominator measure at most one. |
| [Finding](#finding) | [C986 v31 rows](../../claims/Yin_C_G0986_v31.md#rows) | I checked the adapted combination and the bound on the integer minor. |
| [Finding](#finding) | [C986 v31 selection](../../claims/Yin_C_G0986_v31.md#selection) | I checked the full order classes, the fiber count and the exponent in the height bound. |
| [Finding](#finding) | [C986 v31 sections](../../claims/Yin_C_G0986_v31.md#sections) | I checked (8)–(9) for unbounded shifts and a unique pole in the fiber. |
| [Finding](#finding) | [C986 v31 heights in (11)](../../claims/Yin_C_G0986_v31.md#moments) | I checked the maximum norm identity for arbitrary positive scale. |
| [Finding](#finding) | [C986 v31 records](../../claims/Yin_C_G0986_v31.md#records) | I checked the passage from degree preservation to distinct powers. |
| [Finding](#finding) | [C992 v1 circle estimate](../../claims/Yin_C_G0992_v1.md#circle) | I checked the positive real part argument and its local extension beyond reciprocal polynomials. |
| [Finding](#finding) | [C933 v35 records](../../claims/Yin_C_G0933_v35.md#records) | I checked strict minima in (9), irreducibility and the relative norm argument. |
| [Finding](#finding) | [Den09 normalization](../literature/Den09/Yin_U001.md#mahler-measure) | I checked natural logarithms and Haar probability in arXiv 0905.0604v1, Section 1, pages 1–2. |
| [Finding](#finding) | [Den09 root formula](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the local deduction retaining the leading coefficient and boundary roots. |
| [Finding](#finding) | [Hay59](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the centered formula (1.2) in the TIFR electronic edition, Part I, Section 1.2, pages 3–4. |
| [Finding](#finding) | [Hun74](../literature/Hun74/readme.md#primitive-products) | I checked primitive divisibility over the integers using Lemma III.6.11, pages 162–163. |
| [Finding](#finding) | [Sha23](../literature/Sha23/readme.md#fourier-scope) | I checked the full period at the top of page 97 in the version typeset on 14 May 2023. |
| [Finding](#finding) | [R1835 source check](Yin_R_G1835_v1.md#source-completeness-and-prior-evidence) | I checked the discrepancy in the integration limits below (8.1) in Sha23. |
| [Finding](#finding) | [Smy08](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I checked the degree factor in the absolute height used in C986. |
| [Finding](#finding) | [C147 v293 presentation](../../claims/Yin_C_G0147_v293.md#upper) | I checked the real reduction and (4)–(5) for complex changes of determinant one. |
| [Finding](#finding) | [C147 v293 basis](../../claims/Yin_C_G0147_v293.md#digits) | I checked unimodularity and (6) for the adapted rows. |
| [Finding](#finding) | [C147 v293 rank argument](../../claims/Yin_C_G0147_v293.md#rows) | I checked the rank and collision conditions used with the improved box. |
| [Finding](#finding) | [C147 v293 recovery](../../claims/Yin_C_G0147_v293.md#recover) | I checked the common multiplier for the integer span. |
| [Finding](#finding) | [C147 v310 box](../../claims/Yin_C_G0147_v310.md#rounding) | I checked (8) with the same coefficient bounds. |
| [Finding](#finding) | [C147 v303 orders](../../claims/Yin_C_G0147_v303.md#statement) | I checked (2) for the nonempty selection from five rows. |
| [Finding](#finding) | [C345 v664 sections](../../claims/Yin_C_G0345_v664.md#sections) | I checked the finite transform used in C986 independently of annular convergence. |
| [Finding](#finding) | [C231 v1 norm](../../claims/Yin_C_G0231_v1.md#all-positive-power-existence-descent) | I checked the embedding count and the equality case of (18). |
| [Finding](#finding) | [R2751](Yin_R_G2751_v1.md#finding) | I checked coverage of the height, shifted ratios and section identities in C986 v31. |
| [Finding](#finding) | [R2829](Yin_R_G2829_v1.md#finding) | I checked the scope of the boundary calculation for C992 v1. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | I checked coverage of the all-power descent in C933 v35. |
| [Finding](#finding) | [R2523](Yin_R_G2523_v1.md#finding) | I checked coverage of the presentation and coefficient recovery in C147 v293. |
| [Finding](#finding) | [R2554](Yin_R_G2554_v1.md#finding) | I checked coverage of the sharper presentation in C147 v310. |
| [Finding](#finding) | [R2544](Yin_R_G2544_v1.md#finding) | I checked coverage of the order selection bound in C147 v303. |
| [Finding](#finding) | [R562 v801](Yin_R_G0562_v801.md#finding) | I checked the finite transform scope of the C345 v664 review. |
| [Finding](#finding) | [R515](Yin_R_G0515_v1.md#current-arithmetic-norm-finding) | I checked the self-review of the norm product in C231 v1. |
| [Finding](#finding) | [Correction question](../../strategies/Yin_S_G0094.md#mechanism) | I compared the two readings of the congruence with the proposed correction problem as context only. |
| [Finding](#finding) | [Individual scope](../../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) | I checked the scope of the cited continuation for context only. |
| [Finding](#finding) | [Joint question](../../tasks/Yin_T_G0002_v1.md#contract) | I compared the intermediate conclusions with the original quantifiers and normalization only. |
