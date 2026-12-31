---
author: Yin
---

# Independent review of the denominator criterion in C1004 v23

## Finding

At 2026-12-31T01:39 UTC I found no mathematical gap in the full argument of [C1004 v23](../../claims/Yin_C_G1004_v23.md#statement) at the source scope described below.
The working file had SHA-256 `DAC7A9A0DD39D396D1D4A39FDA8FC4C338E25654F506389CED94763D4BE8EEC7`.
I reviewed this intermediate Claim for Sheng Yin as a delegated Codex agent in a fresh isolated context with no role in developing the proof.
The assignment supplied the research scope, earlier adoption metadata and specific questions about the argument.
I formed my initial findings from the candidate and the cited mathematical arguments with assessment histories withheld.
I then checked the relevant fixed decisions, source evidence and portions of the supporting reviews listed below.
I used the earlier results at the indicated interfaces and made no Task assessment.

### The two normalizations of the shift determinant

Multiplying $F$ by $c\ne0$ multiplies the Gram determinant by $|c|^{2j}$ and adds $\log|c|$ to both the obstacle and its translated majorants.
Hence monic normalization preserves both $J_j$ and $X_R$.
The shifts are independent, and each orthogonal residual has the form $FQ$ with $Q$ monic, so its coefficient norm is at least $\exp(m(F)+m(Q))\ge\exp m(F)$ by Parseval and the geometric mean inequality.
This gives $J_j\ge0$.

With $n=v$ and $m=j$ in C933 v251 the coefficient length is $v+j$ and $\gamma_{v+j}=2J_j/v$.
The error in twice the obstacle cost is between zero and $R\log(1+1/R)\le1$ for $R=j/v$.
In particular $K(F)\le X_1(F)\le K(F)+1/2$.
Under the change from turns to radians the two Fourier conventions agree, and each reflected root contributes a probability measure even on the boundary.
C933 v227 (2) with starting penalty one therefore gives $X_{j/v}\ll(1+\log(j/v))X_1$ for $j\ge v$.
Multiplication by $v/j$ gives exactly the weight $\psi(v/j)$ in (6).
The reciprocal polynomial hypotheses of the separate asymptotic in v227 play no role.
For (7) the excess integrals add and Cauchy–Schwarz with weights equal to the degrees bounds the energy divided by their sum.

### The reduced pair and the contribution of every place

The cutoff gives $a<n$, so a prime dividing the content of $D$ divides all coefficients of $A$ by the agreement.
Joint primitivity excludes that prime.
For $g=\deg G$ the two integral quotients by the primitive gcd are coprime over $\mathbb Q$, and $A/G$ remains coprime to $D$.
Since $G(0)\ne0$, removing $G$ preserves divisibility of the difference by $z^n$.
Here $N=d-g+e$, $q=a-g$ and $N-q=d+e-a>0$, so $B$ is nonzero and $N\ge n$.
We have $n\ge(\delta/2)N$, $q/N\le c_\delta/(1-c_\delta)$ and $n-q\ge\delta d/2$.
Thus v20 (1) applies at degree $N$ after decreasing $c_\delta$, including $q=0$ where $m(A')=\log|X(0)|\le m(X)$.
The identity $m(X)=m(P)-m(G)+m(D)$ gives $1+m(X)+m(A')\ll_\delta T$ without a bound on $H$.
For v20 (10) the original $d$ and its parameter $K=1$ give $N\le2d$ and $n\ge\delta d$.
The nonzero integral resultant in v20 (7) gives $2\mathcal E(F)\le(N+q)\bar F$.
These are the coprime pair estimates underlying (8).

For each root $x$ of $V$ the value $x^nB(x)=-A'(x)$ is nonzero.
Inside the disk the boundary inequality $|B|\le\sqrt2\exp F$ gives the claimed majorant, with direct evaluation on the circle.
Outside the disk the expression $\log|B(x)|+(n-q)\log|x|$ equals the log modulus of the reversed conjugate numerator at $1/\bar x$.
The radial loss is at most $N/(2d)$ by the Poisson inequality of v20 at $y=1/d$.
At a finite place with $|x|_p\le1$ we have $|B(x)|_p\le1$, and with $|x|_p>1$ the identity gives $|B(x)|_p\le |x|_p^{q-n}$.
Summing with local degrees over $\mathbb Q(x)$ cancels the logarithm of $B(x)$ by the product formula.
Indeed equal absolute heights of $B(x)$ and its inverse follow by reversal of their primitive minimal polynomials.
The remaining weighted sum of positive logarithms of $x$ equals the total measure of its primitive minimal polynomial, including the logarithm of its absolute leading coefficient.
Repeating for every copy of every factor proves the first line of (9) for the reduced pair even when $P$ is reducible.

### The two terms of the estimate

In the reflection formula the replacement of $L_V$ by $u$ leaves the term $2\int(u-L_V)\Lambda_\rho F\,d\nu$ with a plus sign.
The upper bound $\Lambda_\rho F\le N/2$ suffices since the excess is nonnegative.
The term $-2\int u\Lambda_\rho F\,d\nu$ is bounded in absolute value by twice the geometric mean of the energies, with both signs of frequency included.
For $Z=X_{d/v}(V)$ the energy is at most $vZ$ and the mean excess at most $vZ/d$.
Dividing by $n-q$ gives
$$
m(V)\ll_\delta (v/d)T+\sqrt{(vZ/d)T}+vZ/d .
$$
The first term includes the sampling mean and the bounded loss at each root since $T\ge1$.
The scale estimate gives $vZ/d\ll Y$ with $Y=\psi(v/d)(1+K(V))$.
For $Y<T$ the last term is absorbed by the square root, and for $Y\ge T$ we already have $m(V)\le m(D)\le T\le\sqrt{YT}$.
This proves (2).
Writing $T=1+H+m(D/V)+m(V)$ permits absorption of the linear term for a fixed sufficiently small $c_\delta$ and of the square root by Young's inequality, proving (3).
The constants in these choices depend only on $\delta$.
For $v=0$ a primitive constant is a unit and (2) and (3) follow directly.

### The determinant with bounded multiplicities

The constant trial function gives $X_1(V)\le\log\ell(V)-M\le v\log2$.
For the smoothed trial function in (11) the excess integral is $1/2$.
Each reflected root contributes Fourier coefficients of modulus $|w(x)|^j/(2j)$ at the two frequencies of magnitude $j$.
Summing the coefficients before squaring gives the displayed moment sum for twice the energy.
With the degree parameter $v$ and at most $l$ squarefree layers, C345 v987 (1) gives (11) after division by $2v$.
Removing content preserves the obstacle cost and decreases or preserves the measure.
Consequently a sequence violating (10) has $v\to\infty$ and $\log v/(1+M)\to\infty$.

The bounded multiplicity clause of v18 (2) restores the removed cyclotomic factors at degree cost at most $lL$.
Thus one fixed $C=(1-z^L)^b$ works for the sequence and $\exp(C'(1+M))=v^{o(1)}$ for every fixed $C'$.
Ordering the shifts and merging close neighbors enlarges the degree bound by at most a fixed quadratic function at each of at most $r-1$ steps.
The nonzero product survives cancellation of any zero subtotal.
For at least two remaining rows, the final separation is at least the required constant times $w$ and at least $w^2$.
Both the degree and the number of distinct finite nonzero zeros and poles of each row are at most $w$, so the correction in C1007 v1 (1) is bounded.
For a single row the ratio has modulus one almost everywhere.

Adding $\log r$ to the maximum of the smoothed majorants gives $U\ge L_{CV}$ by the triangle inequality.
Its mean excess is bounded by the sum of the positive logarithmic losses, $\log r$ and at most $rw/(2v)$ from smoothing.
The maximum is Lipschitz because the smoothed rows are smooth for each fixed $v$.
Its squared increment is bounded by the sum of the squared row increments.
Integration against the positive double integral kernel bounds the energy by $O_r(w^2\log(2v))=o(v)$, independently of the row coefficients.
The logarithm $L_C$ is integrable even at the repeated boundary zeros and has mean zero.
Applying the positive Poisson operator to $L_V\le U-L_C$ and adding $1/2$ recovers a majorant of $L_V$ at degree $v$.
Poisson averaging contracts the energy of $U$, and $\mathcal E(P_{1/v}L_C)=O((\deg C)^2\log(2v))=o(v)$ since $C$ is fixed.
Thus the new excess mean is bounded and the energy divided by $v$ tends to zero, contradicting the choice of sequence.

### Unrestricted multiplicities and the final cutoffs

Let $s$ be the highest order with nonzero coefficient in (4), so $1\le s\le r$.
At a root $x\ne0$ of multiplicity $k\ge r$, the initial local coefficient of $\theta^sD_0$ is that of $D_0$ times $x^s k!/(k-s)!$, at order $k-s$.
Every lower derivative vanishes to higher order, forcing $A_s(x)=0$.
Hence the removed product $W$ has at most $h$ distinct roots, including complete conjugacy classes.
The rational function $\theta W/W=\sum_x k_x z/(z-x)$ has numerator and denominator degrees at most $h$.
Conjugation replaces $\theta$ by $\theta+\theta W/W$ and preserves the top coefficient before clearing denominators.
The product rule through $s$ steps bounds the new degrees in terms of $r,h$ alone, even for arbitrarily large $k_x$.
This justifies (10) for nonconstant $V_0$ with multiplicities below $r$.
When $r=1$ the residual factor is constant, and when $h=0$ there are no removed roots.

For $h\ge1$ the coefficient bound gives only finitely many primitive polynomials of degree at most $h$ and measure at most one.
Taking the minimum of one and their positive measures gives a positive lower bound for each irreducible in $V_1$.
Counting copies gives $\deg V_1\ll_h m(V_1)$, so the constant majorant suffices for $V_1$.
For either choice of $D_0$ all omitted factors have zero measure and $V=V_0V_1$ is primitive with $m(V)=m(D)$.
Omitting constants, (7) and $K(V)\le X_1(V)$ give (12).
For constant $V$ the measure vanishes.
Otherwise $v\le e$, $\psi$ is increasing and $1+K(V)\ll_{r,h} T$, giving (5) from both terms of (2).

First choose the degree ratio small enough to absorb the $m(D)$ term in (5), then for fixed $H$ ensure $m(D)\le1$.
Now (8) bounds the joint height of $(A',X)$ solely in terms of $\delta,H$, since the logarithmic maximum at infinity is bounded by $F$ and each finite coefficient contribution is nonpositive.
In C904 v309 take the field $\mathbb Q$ and one copy of the identity embedding.
Coprimality and $X(0)\ne0$ make the primitive part of $X$ a representative of the reduced Laurent denominator.
Clearing a monomial preserves length and gives the required nonzero integer multiple.
Every primitive positive measure irreducible of $X$ survives torsion removal from that multiple.
C345 v1004 (2) therefore supplies a common $\eta>0$ for those irreducibles at the fixed length bound.
One may take $\eta\le\log 2$ to include any nonunit integer content as well.

Only now decrease $c$ again to make the absorbed bound for $m(D)$ strictly smaller than this same $\eta$.
This is possible since $\psi(x)\to0$ at zero and the height bound remains fixed.
Primitivity, $D\mid X$ and $D(0)\ne0$ imply that $D$ is a signed cyclotomic product.
Any missing copy in $G$ of a positive measure irreducible of $P$ below $\eta$ would remain in $X$, proving full multiplicity in $G\mid A$.
For irreducible $P$ the degree inequality $a<d$ excludes this possibility.
Taking $H=1$ covers all inputs with $m(P)\le1$ for this last gap, and larger measures already exceed the reduced threshold.

### Source limits

The last two conclusions use the bounded length divisor theorem at the scope of C345 v1004 and R2347.
This includes the first assertion over $\mathbb Q$ of Nguyen-Dang's Theorem A in Hexagon 2612.05226v1 on page 2, with torsion removed after specialization.
The Ser26 input retains the reported external kernel checks and the assumed correspondence of the checked export to the pinned source.
I checked the local evidence for these uses without repeating the original proofs, compilation or kernel checks.
Estimates (2), (3) and (5) are independent of this factorization input.
The proof assumes the actual agreement in (1), and the differential conclusions require (4) for one of the specified denominators.
Existence of such approximations for unrestricted inputs remains outside this finding.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Context](../../claims/Yin_C_G1004_v23.md#origin) | I checked the roles of the input, numerator and denominator in the proposed comparison. |
| [Finding](#finding) | [C1004 v23](../../claims/Yin_C_G1004_v23.md#statement) | I checked (1) through (5), the constant cases, both choices of the polynomial in (4) and the two final conclusions. |
| [Finding](#finding) | [Shift length](../../claims/Yin_C_G1004_v23.md#length) | I checked the complex Gram normalization, degree scaling and addition of majorants in (6) and (7). |
| [Finding](#finding) | [Denominator roots](../../claims/Yin_C_G1004_v23.md#actual) | I checked the gcd reduction, both estimates in (8), every place in (9) and the two terms and absorption in (2) and (3). |
| [Finding](#finding) | [Bounded multiplicity](../../claims/Yin_C_G1004_v23.md#short) | I checked (10) and (11), the growth regime, separation, the maximum and smoothing through the binomial zeros. |
| [Finding](#finding) | [Factor selection](../../claims/Yin_C_G1004_v23.md#factors) | I checked (12), equation order, high multiplicities, (5), the two degree cutoffs and full divisibility. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | I used the total logarithmic integral with probability measure and monomial invariance. |
| [Finding](#finding) | [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the centered circle formula including boundary zeros after separating any power of the variable. |
| [Finding](#finding) | [C933 v251](../../claims/Yin_C_G0933_v251.md#statement) | I checked (2) and (3) for all finite lengths and monic complex polynomials. |
| [Finding](#finding) | [C933 v251 comparison](../../claims/Yin_C_G0933_v251.md#entropy) | I checked the signs of the entropy error and the upper bound by the obstacle cost. |
| [Finding](#finding) | [C933 v227](../../claims/Yin_C_G0933_v227.md#statement) | I used the existence of the minimizer and (2) starting at penalty one for a positive measure of mass equal to the degree. |
| [Finding](#finding) | [C933 v227 root measure](../../claims/Yin_C_G0933_v227.md#polynomials) | I checked the reflected Poisson probabilities and boundary atoms with multiplicities. |
| [Finding](#finding) | [Hun74](../literature/Hun74/readme.md#primitive-products) | I checked integral division by a primitive gcd and primitivity of products using Lemma III.6.11. |
| [Finding](#finding) | [C1004 v20](../../claims/Yin_C_G1004_v20.md#statement) | I checked the degree and order hypotheses in (1) and the distinct hypotheses of its denominator assertion. |
| [Finding](#finding) | [C1004 v20 first block](../../claims/Yin_C_G1004_v20.md#block) | I checked the constant case and uniform absorption as the input measure varies. |
| [Finding](#finding) | [C1004 v20 mean](../../claims/Yin_C_G1004_v20.md#mean) | I checked (10) with upper degree twice the original degree and the reduced pair of integer polynomials. |
| [Finding](#finding) | [C1004 v20 energy](../../claims/Yin_C_G1004_v20.md#energy) | I checked the coprime resultant bound (7), including a constant numerator. |
| [Finding](#finding) | [C1004 v20 evaluation](../../claims/Yin_C_G1004_v20.md#places) | I checked the root identity, boundary and exterior estimates and the dependence on the leading coefficient. |
| [Finding](#finding) | [C1004 v20 reflection](../../claims/Yin_C_G1004_v20.md#roots) | I checked the sampling identity (5) and the one-sided multiplier bound (6) at the radius in v23. |
| [Finding](#finding) | [Smy08 U001](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I checked the local weights, total height of a primitive factor and zero measure criterion with multiplicities. |
| [Finding](#finding) | [C345 v331](../../claims/Yin_C_G0345_v331.md#logarithms) | I checked the two Fourier coefficients for a reflected linear factor including a boundary root. |
| [Finding](#finding) | [C345 v987](../../claims/Yin_C_G0345_v987.md#layers) | I used (1) for the primitive part at its own degree with bounded layer count. |
| [Finding](#finding) | [C1004 v18](../../claims/Yin_C_G1004_v18.md#statement) | I checked (2) in the bounded multiplicity case at sublogarithmic measure. |
| [Finding](#finding) | [C1004 v18 restoration](../../claims/Yin_C_G1004_v18.md#normalization) | I checked that restoring all removed roots costs bounded degree and preserves the fixed binomial power. |
| [Finding](#finding) | [C1007 v1](../../claims/Yin_C_G1007_v1.md#statement) | I checked the separation threshold and the uniform integral bound in (1) for the merged rows. |
| [Finding](#finding) | [C1004 v19](../../claims/Yin_C_G1004_v19.md#shifts) | I checked the merger rule including repeated starting positions and zero subtotals. |
| [Finding](#finding) | [C345 v986](../../claims/Yin_C_G0345_v986.md#barrier) | I checked applicability of the double integral for the energy to a Lipschitz maximum. |
| [Finding](#finding) | [C345 v961](../../claims/Yin_C_G0345_v961.md#energy) | I checked the Fourier normalization of the double integral cited through C345 v986. |
| [Finding](#finding) | [C1004 v16](../../claims/Yin_C_G1004_v16.md#preparation) | I checked the conjugation argument with boundedly many distinct roots and unrestricted multiplicities. |
| [Finding](#finding) | [C904 v309](../../claims/Yin_C_G0904_v309.md#statement) | I checked the joint torus height and (1) and (2) over the rationals with one embedding. |
| [Finding](#finding) | [C904 v309 presentation](../../claims/Yin_C_G0904_v309.md#sparse) | I checked divisibility by the reduced Laurent denominator. |
| [Finding](#finding) | [C904 v309 integral multiple](../../claims/Yin_C_G0904_v309.md#descent) | I checked that the conclusion bounds the length of a nonzero integral multiple. |
| [Finding](#finding) | [C345 v1004](../../claims/Yin_C_G0345_v1004.md#statement) | I checked (2) for primitive divisors surviving torsion removal from the bounded length multiple. |
| [Finding](#finding) | [C345 v1004 gap](../../claims/Yin_C_G0345_v1004.md#measure) | I checked that the lower bound is uniform for a fixed length bound. |
| [Finding](#finding) | [C345 v1004 source scope](../../claims/Yin_C_G0345_v1004.md#source) | I checked the first assertion of Theorem A used over the rationals and its recorded evidence limits. |
| [Finding](#finding) | [ND26 U005](../literature/ND26/Yin_U005.md#nd26-u005-statement) | I compared the fixed polynomial hypothesis and torsion removal after specialization with the input in C345 v1004. |
| [Finding](#finding) | [Ser26 U001](../literature/Ser26/Yin_U001.md#verification) | I checked the stated reliance on the external checks and correspondence between the export and the source. |
| [Finding](#finding) | [R2948](Yin_R_G2948_v1.md#finding) | I checked the reviewed scope of the complex determinant comparison. |
| [Finding](#finding) | [R2808](Yin_R_G2808_v1.md#finding) | I checked the scope of the penalty estimate for arbitrary positive measures. |
| [Finding](#finding) | [R3001](Yin_R_G3001_v1.md#finding) | I checked the reviewed scope of the initial block, joint energy and denominator evaluation. |
| [Finding](#finding) | [R2996](Yin_R_G2996_v1.md#finding) | I checked uniformity of the multiplier and the bounded multiplicity restoration. |
| [Finding](#finding) | [R2983](Yin_R_G2983_v1.md#finding) | I checked that the separation constants allow a fixed upper bound on the number of terms. |
| [Finding](#finding) | [R2861](Yin_R_G2861_v1.md#finding) | I checked the scope of the multiple construction and its separate gap consequence. |
| [Finding](#finding) | [R2347](Yin_R_G2347_v1.md#finding) | I checked the recorded scope of the factorization input and the resulting divisor gap. |
