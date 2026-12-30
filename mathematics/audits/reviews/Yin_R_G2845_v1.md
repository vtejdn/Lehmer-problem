---
author: Yin
---

# Independent review of the height bound for sums over subsets of roots

## Finding

At 2026-12-30T09:28 UTC I found **no mathematical gap in (1) through (15) or in (A), (B) and (C)** of [C998 v1](../../claims/Yin_C_G0998_v1.md#statement).
This finding covers the entire working file with SHA-256 `4398286379D6632978B02275E2CA86F908275870B1B13BF4D6BCABFD708D9189`, including the boundary example and the scope of the final trace question.
Sheng Yin is the human author of this record.
I reviewed the proof as a delegated Codex agent in a fresh isolated context with no role in its development or repair.
I received the fixed input, the original question, the main agent's startup facts and the requested checks.
I formed my initial findings from the candidate and the relevant mathematical bodies with assessment histories withheld.
I then compared the selected decisions, the relevant portions of the earlier reviews and the local source evidence.
I used no development dialogue, drafts or author defense.
This intermediate review makes no Task decision.

### Input and normalization

The measure counts the leading coefficient and all roots with multiplicity.
At bounded degree the coefficient bounds under a fixed measure ceiling give finiteness for integer inputs, so positive measures tending to zero force $d\to\infty$.
For strict records below $\log 2$, removing a zero root or selecting a proper factor of positive measure would violate strict descent, and both endpoint coefficients have modulus one.
The reciprocity threshold in C933 v35 applies eventually, and irreducibility and positive measure exclude the fixed points of inversion.
If $E=\mathbb Q(\alpha^n)$ were proper in $K=\mathbb Q(\alpha)$, all extensions of a fixed embedding of $E$ would give $\alpha$ the same modulus.
For $\gamma=N_{K/E}\alpha$ and each embedding $\tau$ of $E$, this gives $\sum_{\sigma\mid\tau}\log^+|\sigma\alpha|=\log^+|\tau\gamma|$.
Thus $\gamma$ would be a unit of lower degree with positive total measure $\mu/[E:\mathbb Q(\gamma)]\le\mu$.
This contradicts strict descent even at equality.
For any input satisfying the power hypothesis the $d$ images of $\alpha_i^u$ are distinct, and the zero finite contribution gives $h(\alpha_i^u)=u\mu/d$.
The condition $u\mu=o(d)$ allows varying $u$, and $d\ge2k$ gives (3) with $\epsilon=1$.

At a prime of ramification index $e$ and residue degree $f$, the weight $ef/[K:\mathbb Q]$ multiplies $-\operatorname{ord}_{\mathfrak p}(u)\log p/e$.
This gives the norm convention of both C904 inputs.
Relative local degrees sum to the extension degree above each place, and the infinite mean counts both embeddings of a complex pair.
The product formula cancels scalar multiplication in both polynomial heights, while a monomial shifts the coefficients and has modulus one on the circle.
A constant coefficient one ensures nonnegativity at each finite place and of each embedded Mahler measure.

### The direct disk argument

In C993 v1 use power one, range parameter one and measure ceiling one eventually.
The polynomial defined by $2\cos\theta\mapsto2\cos(j\theta)$ has zero limiting mean for each fixed $j\ge1$.
Summing over the $d/2$ inverse pairs and restoring moduli costs at most $j e^{j\mu}\sum_i|\log|\alpha_i||=2je^{j\mu}\mu$ in the unnormalized sum.
This proves (5) with no growing frequency requirement.

For $V^\sigma(0)=1$, centered Jensen gives $m_\sigma=\sum_i\log^+|\gamma_i|$ for the inverse roots, allowing an empty list and circle zeros.
Each product in the coefficient expansion has modulus at most $e^{m_\sigma}$.
For $m_\sigma\le d$, the common initial coefficients and $R^k\le e^{-4d}$ bound the disk error by $2e^{(\log 2-3)d}<2^{-d}$ eventually.
At the same time $|P|\ge(1-2R)^d\ge2^{-d}$ there.
This yields $|\gamma_i|\le R^{-1}$ uniformly on these embeddings, even if the degree drops.
Taking logarithms modulo $z^k$ identifies the inverse power sums for $j<k$ since both constant terms are one.

For $t=\log|\gamma_i|>0$, reflection replaces $\gamma_i$ by $1/\overline{\gamma_i}$.
It costs $e^{jt}-e^{-jt}\le2jt R^{-j}$ in the power sum and removes the factor $e^t$ from the boundary modulus.
The other factors stay fixed.
The inequality for $w=b_i z$ gives $|1-w|\le e^{s/2}|1-e^{-s}w|$, including at $w=1$.
The damped series converges absolutely and the tail costs at most $dE_{s,N}$.
Substituting (6) costs $2m_\sigma\sum_{j=1}^N(e^{-s}/R)^j$ in addition to the initial $m_\sigma$.
For $m_\sigma>d$ the coefficient sum alone gives the bound $(1+\log 2)m_\sigma$ for the log maximum.
Thus (7) follows by bounding each Fourier coefficient and averaging, since the finite contribution can also be multiplied by $C_{s,N}\ge1$.
There is no need for every embedding to have small measure.

First take the upper limit after division by $d$ at fixed $s,N$, then send $N$ to infinity and finally $s$ to zero.
This order permits the large constant $C_{s,N}$ and gives (A) for $V$, including $P$ itself.
For two distinct constant-normalized polynomials the two local maxima are each at least one.
Their product bounds the norm of the difference at finite places and twice their product suffices at infinity.
This proves (8) even if the difference has zero constant term and supplies the second conclusion of (A).

### The polarized polynomial and its two coefficients

Reciprocity and $P(0)=1$ give the factorization in (1).
The term of index $h$ in the transformed polynomial is $p_h(z+Ty)^h(1+y)^{d-h}$.
Extraction gives integral coefficients and $T$-degree at most $k$, and the subset product gives $z$-degree at most $L$.
Differentiating in $z$ before diagonal evaluation leaves $(1+y)^{d-a}P^{(a)}(x)$.
For a nonroot take $a=0$.
For a root take $a=1$, since separability makes the derivative nonzero and $k\le d-1$ keeps $B$ positive.
The undifferentiated value then vanishes, so the common root causes no loss.
Conjugacy preserves the choice of $a$.

If (9) failed, reciprocity would confine the support to the two end intervals with $W=\lfloor cd\rfloor$.
The fixed margin $(\log\theta)/2$ permits C345 v337 (2) with $c\le\epsilon_\delta$ and $c<1/2$.
The exponent $d-\deg U$ is positive even if $\deg U<W$.
A nonconstant $U$ gives a proper factorization, while a constant $U=1$ gives measure zero, including $W=0$.
Now $j\le d/2\le L$ gives $A(0)=p_j\binom{d-j}{k}\ne0$.
The ratio of this binomial to $\binom dk$ is at most $(1-j/d)^k\le e^{-c\eta d}$.
The derivative choice costs only the factor $(d-k)/d\ge1/2$ in $B$, and $\log|p_j|\le h_{\rm coeff}(P)=o(d)$ proves (B).

### Interpolation and the sum over places

At a finite place integrality in $T$ gives $\|F_{x_i}\|_v\le M_{i,v}^k$ even for nonintegral $x_i$.
The evaluation or derivative bound from (10) gives $J_{i,v}\ge0$, since integer multipliers have modulus at most one.
Also $|P^{(a)}(x_i)|_v\le M_{i,v}^d$ and $L+k=d$ give $J_{i,v}\ge-R_{i,v}-\log|B|_v$.

Distinct nodes make the Lagrange basis valid over the common field by polynomial uniqueness.
No division by a nodal value is needed.
Each of the $k$ factors at zero costs at most $\exp(D_{i\ell,v})/M_{i,v}$, exactly canceling the power $M_{i,v}^k$ in the bound for $|A(x_i)|_v$.
If $k+1$ indices failed the full row bound for $R_{i,v}$, interpolation on those indices would bound every summand strictly below $|A(0)|_v$ because all finite $D_{i\ell,v}$ are nonnegative.
This contradicts the ultrametric inequality.
Choosing exactly $n-k$ successful indices locally keeps the coefficient of $\log|A(0)|_v-\log|B|_v$ fixed even when this difference is negative.
Using $J_{i,v}\ge0$ elsewhere and enlarging the loss to all ordered pairs proves (11) before any summation over places.

For any selected list the squared Vandermonde product is a nonzero element of the common field.
The product formula cancels it, and each $\log M_{i,v}$ occurs $2(n-1)$ times.
The total is $2n(n-1)h(x)$ even for a proper subset of the conjugates.
At infinity the squared row norms are at most $n M_{i,v}^{2(n-1)}$, so the ordered sum is at least $-n\log n$.
Subtracting the infinite part gives (12).
The value or derivative at infinity costs at most $(L+1)^2\|F_{x_i}\|_v M_{i,v}^L$.
Each denominator in $J_{i,v}$ is nonzero and disappears by the product formula.
Passing to a finite Galois field identifies the heights of $x_i$ and $F_{x_i}$ with those of $x$ and $F_x$ by permutation of the weighted places.
The weighted finite sum of $\log|A(0)|_v-\log|B|_v$ is $\log(B/|A(0)|)$, so (11) contributes $(1-k/n)\log(B/|A(0)|)$ after division by $n$.
After division by $n$ the distance loss contributes $2(n-1)h(x)+\log n$, and the evaluation loss contributes $2\log(L+1)$, giving (C).

### Scalars, cancellation and uniformity

Taking $n=\min(2k,[\mathbb Q(x):\mathbb Q])$ gives $k<n\le d$, $1-k/n\ge\rho$ and $L+2n-2\le5d/2$.
Thus the losses are $o(d)$, including when the full orbit is arbitrarily large.
In (13) the factor $1-k/n$ can be replaced by $\rho$ once the right side of (B) is positive.
For one term the difference from $P$ is nonzero for every nonzero scalar, and projective invariance gives (14).
For any finite sum, including a pair, the stipulated automorphism fixes the parameters and all other scalars.
Subtracting its image isolates exactly the nonzero scalar difference times $z^k F_{x_i}$, so $Q\ne P$ and the two polynomials in (8) are distinct with equal height.
This gives (15) independently of the number of terms or cancellations in their coefficients.
In both cases $k\ge1$ and $k+L=d$ ensure that $Q$ has constant term one, degree at most $d$ and agreement modulo $z^k$ as required by (7).

With $b=\rho c\eta$, the fixed choices $s=b/16$ and $E_{s,N}\le b/32$ cost at most $bd/16$ in the first term of (7).
Eventually $k>N$ and (5) bounds the finite sum of weighted $|T_j|$ in (7) by $o(d)$.
In either case $2C_{s,N}\mathfrak m(Q)\ge(7b/8-o(1))d$, which permits the stated constant $b/(4C_{s,N})$ uniformly in the scalars and fields.

### Boundary and trace

For $d$ a power of two the primitive $2d$-th roots are exactly the roots of $1+z^d$.
Their degree is $d$ and their height is zero, while raising them to the power $d$ gives $-1$.
Only the two endpoint terms survive extraction, giving $\binom dk(1+x^kz^{d-k})$.
After the prescribed rescaling all coefficients are algebraic integers and the constant term is one, so each finite maximum is one and $1+1+|1+\sigma(x)^k|\le4$ gives the claimed embedded bound.
Here the input has measure zero and lacks (9).

In the trace the term of index $j+t$ supplies the displayed two binomial factors and $x^t$.
Formal division in $-zP'/P$ gives integral traces for $t\ge1$ by reciprocity, and $T_0=d$ counts all summands.
An automorphism fixes the sum and can only retain a multiple of the entire trace when the common scalar moves.
For $W_k\ne0$ the primitive polynomial $W_k/g_k$ has finite maxima one, proving the displayed projective height formula.
The proposed linear bound would exclude sublinear output height by (A).

The scale matters in the converse discussion.
If $h_{\rm coeff}(W_k)=o(d)$, choosing $\lambda=1/g_k$ would already give $\mathfrak m(P+z^kW_k/g_k)=o(d)$ by the coefficient sum bound $(d+1)(e^{h_{\rm coeff}(P)}+e^{h_{\rm coeff}(W_k)})$ and integrality.
This leaves the cost for arbitrary scalars and the much smaller target $o(G)$ uncontrolled.
Indeed C993 v2 uses the same Gram determinant and gives $G\to\infty$ with $G=O(\log(2d))$.
For $Q\ne P$ of degree at most $d$ with $Q(0)=1$ and agreement through all orders below $\eta d$, the inequalities $\eta d\le j(Q)\ll d(1+\mathfrak m(Q))/G$ preclude $\mathfrak m(Q)=o(G)$ even along a subsequence.
The trace lower bound and the proposed general construction remain open here.

### Evidence and limits

I found adequate local source evidence for the stated uses.
I accepted the cited conventions and standard statements at the passages identified below without re-auditing the original source proofs.
Den09 supplies the total measure, and the division by degree in the scalar height agrees with BGH21 and the correction in the Den09 unit.
The centered corollary and boundary argument recorded for Hay59 support Jensen's formula despite the defective general display.
Nat26 identifies the interpolation formula, and the local identity proves its use before taking absolute values.
R2643 records the check of Mah64 Theorem 1 for complex polynomials, and the row proof agrees with Smy08 (33).
Mil22 supplies the orbit statement in a finite Galois extension, and Bel17 supplies the cyclotomic degree in characteristic zero.

I checked the selected decisions of the ten fixed Claim inputs and the applicable passages of one selected review for each.
For nine inputs their mathematical bodies before assessment history, with LF line endings and one final newline, reproduce the respective recorded SHA-256 digests.
For C345 v337 I checked the fixed statement, rigidity argument and R562 v337 bindings directly.
I used this evidence at the indicated interfaces without repeating the full earlier proof chains.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C998 v1 statement](../../claims/Yin_C_G0998_v1.md#statement) | I checked all hypotheses, (1) through (4), varying powers and both scalar assertions. |
| [Finding](#finding) | [C998 v1 context](../../claims/Yin_C_G0998_v1.md#origin) | I distinguished the separate averages and the earlier agreement test from the construction under review. |
| [Finding](#finding) | [Disk estimate](../../claims/Yin_C_G0998_v1.md#disk) | I checked (5) through (8), the two embedding ranges, the order of limits and both conclusions of (A). |
| [Finding](#finding) | [Interior coefficient](../../claims/Yin_C_G0998_v1.md#interior) | I checked (9), (10), both derivative choices and the uniform binomial loss in (B). |
| [Finding](#finding) | [Local interpolation](../../claims/Yin_C_G0998_v1.md#places) | I checked the degree conditions, zero nodal values, changing index sets and signs in (11). |
| [Finding](#finding) | [Averaging](../../claims/Yin_C_G0998_v1.md#average) | I checked ordered pairs, conjugate heights, the infinite contribution, (12) and (C). |
| [Finding](#finding) | [Scalar estimates](../../claims/Yin_C_G0998_v1.md#scalars) | I checked (13) through (15), the two differences and the eventual constant in (4). |
| [Finding](#finding) | [Cyclotomic example](../../claims/Yin_C_G0998_v1.md#boundary) | I checked the degree, failed hypotheses, exact cancellation and all local costs. |
| [Finding](#finding) | [Trace](../../claims/Yin_C_G0998_v1.md#trace) | I checked the coefficient identity, primitive normalization, scope of subtraction and the required scale of agreement. |
| [Finding](#finding) | [Individual continuation](../../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) | I checked the cited continuation as context for the assignment. |
| [Finding](#finding) | [Common objective](../../tasks/Yin_T_G0002_v1.md#contract) | I compared the intermediate assertion with the unrestricted total measure and both alternatives. |
| [Finding](#finding) | [C933 v35 records](../../claims/Yin_C_G0933_v35.md#records) | I checked strict descent in (9), the unit endpoints, reciprocity and the degree of every power. |
| [Finding](#finding) | [C904 v279 coefficients](../../claims/Yin_C_G0904_v279.md#statement) | I checked the projective maximum over the coefficient vector and the ideal orders. |
| [Finding](#finding) | [C904 v285 measure](../../claims/Yin_C_G0904_v285.md#statement) | I checked the one-variable specialization of (1) and scalar and monomial invariance. |
| [Finding](#finding) | [C993 v1 averages](../../claims/Yin_C_G0993_v1.md#statement) | I checked the separate averages in (1) as motivation and the hypotheses of the phase argument. |
| [Finding](#finding) | [C993 v1 phases](../../claims/Yin_C_G0993_v1.md#angles) | I checked the substitution of power one into (3) and (4) and the cosine normalization. |
| [Finding](#finding) | [C933 v188 logarithms](../../claims/Yin_C_G0933_v188.md#statement) | I checked the inverse power sum identity at zero and the integral trace convention. |
| [Finding](#finding) | [C933 v192 factor](../../claims/Yin_C_G0933_v192.md#pair) | I used the single factor inequality for a point of the closed disk, independently of coprimality. |
| [Finding](#finding) | [C345 v337 threshold](../../claims/Yin_C_G0345_v337.md#statement) | I checked the fixed margin and the precise exponent in (2) for the entire input. |
| [Finding](#finding) | [C345 v337 proof](../../claims/Yin_C_G0345_v337.md#rigidity) | I checked the low block degree, the signed copy conclusion and the constant case. |
| [Finding](#finding) | [C975 v1 distances](../../claims/Yin_C_G0975_v1.md#discriminant) | I checked the ordered product and infinite determinant bound in the derivation of (2). |
| [Finding](#finding) | [C975 v4 lists](../../claims/Yin_C_G0975_v4.md#places) | I checked the substitution of an arbitrary distinct list in the product formula. |
| [Finding](#finding) | [C993 v2 agreement](../../claims/Yin_C_G0993_v2.md#statement) | I checked the normalization of the determinant and the consequences of (1) and (3). |
| [Finding](#finding) | [C993 v2 common roots](../../claims/Yin_C_G0993_v2.md#resultant) | I checked the order after division and the range allowed for first disagreement. |
| [Finding](#finding) | [C993 v2 transfer](../../claims/Yin_C_G0993_v2.md#transfer) | I checked the zero Taylor error at first disagreement and uniformity in the coefficient field. |
| [Finding](#finding) | [Den09 measure](../literature/Den09/Yin_U001.md#mahler-measure) | I used the one-variable formula in section 1 of the first preprint with probability arclength. |
| [Finding](#finding) | [Den09 correction](../literature/Den09/Yin_U001.md#height-normalization-finding) | I checked the division by degree for a monic minimal polynomial. |
| [Finding](#finding) | [BGH21 normalization](../literature/BGH21/Yin_U001.md#normalization) | I checked the v5 section 2 conventions for integer orders, norm and local degree weights. |
| [Finding](#finding) | [Hay59 Jensen formula](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked Part I, section 1.2, formula (1.2) with center value one and possible circle zeros. |
| [Finding](#finding) | [Nat26 interpolation](../literature/Nat26/readme.md#lagrange-interpolation-attribution-20261012) | I checked DLMF 1.2.8, equations (3.3.1) and (3.3.2), for distinct nodes and evaluation at zero. |
| [Finding](#finding) | [Smy08 discriminant](../literature/Smy08/Yin_U003.md#smy08-discriminant-separation) | I checked section 9, equation (33), for the monic complex polynomial on the selected list. |
| [Finding](#finding) | [Mil22 conjugates](../literature/Mil22/readme.md#finite-splitting-field) | I checked Remark 3.14 on page 46 for a common finite Galois extension in characteristic zero. |
| [Finding](#finding) | [Bel17 degree](../literature/Bel17/Yin_U001.md#bel17-u001) | I checked pages 6 and 7 for the degree of a primitive root of order twice a power of two. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | I checked the coverage of the lower degree norm contradiction in C933 v35. |
| [Finding](#finding) | [R2213](Yin_R_G2213_v1.md#finding) | I checked the treatment of fractional coordinates and extension of the field in C904 v279. |
| [Finding](#finding) | [R2222](Yin_R_G2222_v1.md#finding) | I checked the single field degree divisor and the finite maxima in C904 v285. |
| [Finding](#finding) | [R2831](Yin_R_G2831_v1.md#finding) | I checked the fixed frequency estimate and paired phase limit in C993 v1. |
| [Finding](#finding) | [R2314](Yin_R_G2314_v1.md#finding) | I checked the local logarithmic expansion and reciprocal list in C933 v188. |
| [Finding](#finding) | [R2323](Yin_R_G2323_v1.md#finding) | I checked the scope of the displacement estimate in C933 v192. |
| [Finding](#finding) | [R562 v337](Yin_R_G0562_v337.md#sharp-two-band-threshold-review) | I checked the whole-polynomial margin, actual block degree and zero width in C345 v337. |
| [Finding](#finding) | [R2643](Yin_R_G2643_v1.md#finding) | I checked the Mah64 Theorem 1 attribution on printed pages 257–258 and 261 and the C975 v1 normalization. |
| [Finding](#finding) | [R2647](Yin_R_G2647_v1.md#finding) | I checked the arbitrary list product calculation in C975 v4. |
| [Finding](#finding) | [R2835](Yin_R_G2835_v1.md#finding) | I checked coverage of the determinant scale, common roots and field uniformity in C993 v2. |
