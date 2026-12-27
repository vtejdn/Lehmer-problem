---
author: Yin
---

# Independent review of the discriminant estimate and the two measures of a rational approximation

## Finding

At 2026-12-27T08:38 UTC I found **no mathematical gap** in the full argument of [C345 v987](../../claims/Yin_C_G0345_v987.md#statement) at working SHA-256 `F15B7FE2EE6576D3DB62422C15E0E0FC2F5BE6954E11E711CA10B7CE4633B5E8`.
The review covers (1) through (7), the direct rational approximation consequence and the assertions about every solution of the half degree system.
Each stated bound on the retained factors suffices for the claimed uniform gap when $m(P)>0$.
The unrestricted problem still requires an argument beyond these estimates.

I acted for Sheng Yin as a separate Codex reviewer in a fresh context and had no role in developing or repairing the proof.
I received the fixed input, the requested checks, the main agent's startup information and notice that v985 and v986 had been accepted.
I formed my initial findings from the candidate and the relevant mathematical bodies of its local inputs before reading the selected decisions, prior findings and source inspection reports.
I used no development dialogue, drafts or author defenses.
This review makes no Claim or Task decision.

### Energy of the squarefree layers

In characteristic zero the distinct primitive irreducibles in each layer have disjoint simple root sets.
A factor of multiplicity $h$ occurs in precisely the first $h$ layers, so degrees, total logarithmic measures and the individual power sums add.
The unit case has no layers.
For each fixed $d$ the absolute majorant for the series of a layer of degree $q$ is $q^2\sum_{j\ge1}\rho^{2j}/j<\infty$.

The distance calculation of v108 applies to individual complex points.
For two exterior roots the distance between the folded points is $|x-y|/(|x||y|)$, and for points on opposite sides the normalized distance equals $|1-\overline{w(x)}w(y)|$.
The disk identity covers the other cases, including the circle.
For $|u|\le1$ the difference $|1-\rho^2u|^2-\rho^2|1-u|^2=(1-\rho^2)(1-\rho^2|u|^2)$ is nonnegative.
Thus damping costs at most $1/d$ per ordered off-diagonal pair.

For a layer with leading coefficient $a$, evaluation of its derivative at its roots gives $|\operatorname{Res}(G_i,G_i')|=|a|^{2q-1}\prod_{x\ne y}|x-y|$.
The top coefficient row of the Sylvester map is divisible by $a$, so division gives a nonzero integral discriminant of absolute value $|a|^{2q-2}\prod_{x\ne y}|x-y|$.
This also gives one for $q=1$.
Consequently the distance denominators and the factor $|a|^{2q-2}$ together contribute $2(q-1)m(G_i)$, and the discriminant contributes $-\log|\operatorname{disc}G_i|$.
The diagonal contributes at most $q\log(1/(1-\rho^2))$.

Writing $S_{ij}$ for the power sum in layer $i$ at frequency $j$, I get $|\sum_i S_{ij}|^2\le r\sum_i |S_{ij}|^2/r_i$ for $r>0$.
Every $r_i$ here is positive and $2(r_i-1)m(G_i)/r_i\le2m(G_i)$ by integrality.
This proves the first bound of (1) with the signed sum $\Lambda_d(G)$.
Since $(1-\rho^2)^{-1}\le1+d/2\le2d$, the upper bound $r/d+b\log(2d)$ for that sum is nonnegative and also bounds its positive part.

### Integral normalization and simultaneous estimates

Agreement with $n>\deg A$ gives $A(0)=P(0)D(0)\ne0$.
A common factor with nonzero constant term is invertible modulo $z^n$ over the rationals, and common rescaling preserves agreement.
Every prime dividing the content of the normalized $D$ divides all coefficients of $A$ by the same congruence, so joint primitivity makes $D$ primitive.
The condition $P\nmid A$ and coprimality of $A,D$ give $\gcd(PD,A)=1$ over the rationals.
Thus $X=PD$ satisfies $X-A=z^n B$ with integral $B\ne0$, and $\deg A<n\le\deg(PD)\le(1+K)d$.

In v986 (3) take $S$ to contain all roots of $U$ with multiplicities and take $D_1=V$.
If $J$ is the omitted interior depth and $W=m(D/V)$, then
$$
m(A)=\log|A(0)|+L_A(S)+J,\qquad m(D)=m(V)+W.
$$
This first identity follows by subtracting the logarithm of the constant term modulus from the full root formula.
It cancels the term $-\log|A(0)|$ in v986 even when $A$ has nonunit content.
Selecting all occurrences indicated in v987 gives $J=W=0$, since the residual denominator is primitive and its factors have zero measure.
With $R$ as in v986 (2), the two bounds for arbitrary choices satisfying v987 (3) give
$$
 T\le 1+2m(P)+\log 2+J+2W+C\big(R(S)+2R(V)\big).
$$
One copy of $m(D)$ comes from the numerator bound and the other from $T$ itself.
Both copies have been estimated here.

For a nonmonic test take $P=2z^2-z+2$, $D=1+2z$ and $A=2+3z$.
The discriminant of $P$ is $-15$, its roots have modulus one and $PD-A=4z^3$.
Here $m(P)=\log 2$, the numerator depth is $\log(3/2)$ and adding $\log|A(0)|$ gives $\log 3$.
The denominator has $m(D)=\log 2$ entirely from the finite places of its root.
This test concerns the identities before absorption.

With $\nu_0=r/d$, the two degree terms cost at most $2\nu_0 T$ inside the error and the two square roots sum with their coefficients to at most $\sqrt{5T(E_d(U)+E_d(V))/d}$.
Integral cofactors give $m(U)+m(V)\le m(A)+m(D)$, so (1) bounds the energy sum by $r(2T+\Lambda)$.
Using $m(P)\le1$ and $J,W\le H$ leaves the error bounded by $C(\nu_0T+\sqrt{\nu_0T(2T+\Lambda)})$ with $C$ depending only on $K,\delta$.
After splitting the square root, $C(\nu_0+\sqrt{2\nu_0})T$ costs at most $T/4$ for the chosen $c_0$.
The mixed term costs at most $T/4+C^2\nu_0\Lambda$.
This leaves half of $T$ on the left, and $\Lambda\le r/d+2b\log(2d)$ gives the second bound of (4), also for $r=0$.

Once $T$ is bounded, v985 (3) applies with degree ratio $1+K$, order fraction $\delta$ and the resulting uniform budget for $m(A)+m(D)$.
The original $P$ occurs in $PD$ and is absent from $A$ even if $P$ also divides $D$.
The argument needs only boundedness of the two measures and incurs no subtraction of $m(D)$ from a lower bound for $m(PD)$.

### Multiplicities and the minimum through each degree

For case 1 the hypotheses give $r/d\le c_0$ eventually and $(r/d)b\log(2d)\le C_2^2$.
In the remaining bounded degrees the coefficient bound $e\binom di$ at $m(P)\le1$ leaves finitely many inputs, so all positive measures among them are uniformly separated from zero.
For $\mu_d$, the constant two gives the ceiling $\log 2$ and the coefficient bound becomes $2\binom ji$ in each degree $j\le d$.
This proves attainment and positivity over all integer polynomials, including constants.

Each removed factor of measure zero has unit leading coefficient in absolute value and every root has modulus at most one.
Its nonzero integral constant term forces every modulus to equal one.
Removing these factors from the selections keeps both omitted costs unchanged and can only decrease $r$.
In (5), $\mu_d\le\log 2\le\log(2d)$ gives $r\le c_0 d$ for $c\le c_0$.
Every remaining irreducible has degree at most $d$ and positive measure, whence $b\mu_d\le m(U)+m(V)\le T$, also for empty selections.
Thus $(r/d)b\log(2d)\le cT$, and taking $C_3c\le1/2$ closes the estimate independently of $H$.

For $f(x)=\log\log x/\log x$ one has $0<f(x)\le 1/e$ on $x\ge3$, with derivative $(1-\log\log x)/(x(\log x)^2)$.
A positive contribution from content or a linear factor is at least $\log 2$, since a linear polynomial has multiplicative measure equal to the larger coefficient modulus.
For a primitive irreducible factor $Q$ of degree $q\ge2$ with $m(Q)>0$, each root $\alpha$ is nonzero and nontorsion, and $m(Q)=q h(\alpha)$ even when $Q$ is nonmonic.
For $q\ge16$ the theorem of Vou96 gives $q h(\alpha)>f(q)^3/4\ge f(3d)^3/4$.
For $2\le q\le15$ Corollary 2 gives $q h(\alpha)>2/(\log 45)^3$.
Thus $c_4=\min\{\log 2,1/4,2/(\log 45)^3\}$ suffices in every degree including $d=1$.
Taking $c'\le c c_4$ gives (5) from (6) because $\log(2d)\le\log(3d)$.

### The two ends and all half degree pairs

Reversal followed by division by $P(0)=\pm1$ preserves monicity, irreducibility, measure and the ranks for the exchanged ends.
For $s=s_M<k$ the first $s+1$ columns are dependent.
I read column zero as the start of the indexing, with $e_0$ allowed to vanish.
Only the last used coefficient $e_t$ must be nonzero, and $p_0\ne0$ excludes $t=0$.
The coefficient of $z^{t+i}$ in $PD$ is $\sum_{j=0}^t e_jp_{i+j}=0$ for $0\le i\le M-k$, with $M-k+t\le M-1$.
Hence $D(0)=e_t$, $A(0)=p_0e_t$, $\deg D\le t$ and $\deg A\le t-1$.
The guaranteed order $n=M-k+t+1$ gives $n-\deg A\ge\lfloor M/2\rfloor+2$ for either parity.

Choose $c_\epsilon\le\min\{\epsilon/2,c(1,\epsilon/2)/2\}$.
A strict violation of (7) gives $s<\min(k,d)$ by the ceiling on $\mu_d$ and $M\ge\epsilon d$.
Reduction leaves $\deg A<d$ and the order margin at least $\epsilon d/2$.
With $H=0$ the retained degree is at most $2s$, so (5) gives one positive gap for every violating length and either end once $m(P)\le1$.
This excludes even a subsequence with the length and end changing at every index.
For a rational approximant regular at zero, reducing first gives $D(0)\ne0$.
If both degrees are at most $c_\epsilon d\mu_d/\log(2d)$, agreement to order at least $\epsilon d$ leaves the same margin, $\deg A<d$ and $r\le 2c_\epsilon d\mu_d/\log(2d)$.
This gives the direct gap when $0<m(P)\le1$, and larger measures already exceed one.
The lower bound for $\mu_d$ supplies the last inequality of (7).

On strict records $m(P)=\mu_d$ by C933 v35 (9).
A strict decrease below $\log 2$ forces a unit leading coefficient and excludes zero roots and proper factorizations by minimality and additivity.
On shrinking strict records the monic irreducible minimizer eventually satisfies $\exp m(P)<\theta_0$, where $\theta_0>1$ solves $\theta_0^3-\theta_0-1=0$.
Smyth's theorem then gives reciprocity, hence $P(0)=1$ and even degree by inverse pairing without roots at $\pm1$.

For $d=2m$, the $2m+1$ equations in $2m+2$ coefficients admit a nonzero integral solution by clearing denominators.
In every nonzero solution $D=0$ would force $A=0$, and $P(0)=1$ forces $A$ and $D$ to have the same initial order $a\le m$.
Division by $z^a$ and cancellation of the remaining gcd leave agreement at least $2m+1-a$ and numerator degree at most $m-a<d$.
The margin is at least $m+1$, so (2) holds with $K=1,\delta=1/2$ and irreducibility gives coprimality with $P$.
Any infinite subsequence admitting even one pair per index with $r\le c d m(P)/\log(2d)$ would contradict the uniform gap in case 2.
For a fixed multiplicity bound, any bounded subsequence of $r\log(2d)/d$ would likewise violate case 1.
For each fixed $C_1$ the first consequence of (4) excludes all sufficiently late pairs satisfying both $r\le c_0d$ and $r\Lambda/d\le C_1$.
This last assertion only tests $\Lambda$ where it is defined.
The dimension count gives no estimate ensuring any such small selection.

### Fixed inputs and source evidence

I checked the selected proofs of v985 and v986 at the interfaces used above.
In both, dividing the coprime pair $X,A$ by $a=X(0)=A(0)$ costs at most $2\log|a|$ in the negative log resultant divided by a common degree bound.
This follows from homogeneity in the actual degrees and the nonzero integral resultant, also for constant $A$.
The order fraction for degree bound $\deg X$ is at least $\delta/(1+K)$, as required in v961 (1) with auxiliary quotient one.
In that comparison the crossing estimate controls the mean radius, the radial derivative integral is half the boundary energy and the compact kernel bounds permit continuation from the real segment.
The two coefficients of the unknown height can therefore be made small with the order fraction fixed.

In v986 the mean of $F$ is consequently $O_{K,\delta}(T)$.
The opposite monotonicities in the smoothed logarithmic ratio give a nonpositive energy pairing in C917 v87 (11), and the integral resultant gives $\mathcal D(F)=O_{K,\delta}(dT)$.
For real boundary data the two frequency signs give the discrepancy bound $\sqrt{2\mathcal D(f) E_d(S)}$ for arbitrary multisets.
At a denominator root $x$, $x^nB(x)=-A(x)\ne0$.
At finite places integrality and this identity give $\log|B(x)|_v+(n-\deg A)\log^+|x|_v\le0$.
The complex estimate uses the reversed numerator outside the disk, the Poisson majorant inside and the identity at the circle.
The positive weight $|X|^2+|A|^2$ admits a scalar outer factor of degree at most $\deg X$, so damping adds at most $\deg X/(2d)$ per root.
The product formula cancels the terms from $B(x)$, and the local degree weights recover the entire primitive factor measure with multiplicity.

For the numerator the Lipschitz enlargement uses the crossing threshold divided by three, and integrating the squared difference divided by the squared chord costs $O(\overline{s_1})$ by splitting at $s_1(t)$.
The resulting mean and energy of $s$ are $O_{K,\delta}(T/d)$.
When $0<y\le1$ lies below $s_1(t)$, the Poisson mass on the arc of radius $(y+1/d)/4$ gives the needed lower bound for $U_s(\rho z)$.
The crossing inequality covers larger $y$ up to one and the constant part of $s$ covers $y\ge1$.
In the Jensen step the smoothed positive part has Laplacian divided by $2\pi$ equal to a probability density in the transition region minus the mass at zero.
The roots of $A$ are disjoint from zero and contribute their multiplicities with positive sign.
Integration against $u\le\log 2$ on the density support and passage to the finite root sum give $\log 2-u(0)$ as the upper bound.
Positivity permits sampling the entire selected multiset, including its exterior roots.

In v985 the bounded joint height gives a presentation of bounded integral length $L$ by C147 v199.
The rounding and discarded tail errors there sum to less than the first nonzero coefficient separation, so the resulting relation is exact.
For a common degree bound $N$, gaps strictly larger than $N$ separate product supports and each nonempty group retains the ratio with span at most $(2L-1)N$.
Coprimality leaves $P$ dividing one shifted member.
At a root $\alpha$ of positive height the relation has between two and $L$ terms and relative heights at most $2LN m(P)/d$.
In v300 the negation of uniform collision gives quotients of heights tending to zero that eventually avoid every fixed finite subgroup.
This gives strictness for Bilu’s one-dimensional theorem, and the relative height bounds force all normalized moduli to approach one in probability over the embeddings.
The phase test drives the off-diagonal means to zero while normalized rational coefficients retain diagonal mass at least one, contradicting convergence of the bounded phase sum to zero in probability.
Distinct powers of $\alpha$ cannot have torsion quotient, so v985 supplies a positive lower bound proportional to $d/N$.
Here $N=\lceil(1+K)d\rceil\le(K+2)d$ works directly for $X=PD,A$.

I compared R2279 and R2280 after checking the current arguments.
The v985 text through its last prose newline matches the working digest in R2279.
R2280 describes a 270-line input and the current v986 body has 272 lines through its last sentence.
I checked the present coprimality qualification directly and used R2280 only for comparison.
The earlier v984 gap concerns monic irreducibles with unit constant term and supplies context for the new criterion.
I verified its column construction directly.

I found the local source evidence sufficient for the uses above.
Den09 v1, Section 1, and Hay59, Part I, (1.2), give the logarithmic integral and root conventions.
The degree conversion uses Smy08 v2 and the local weights of BGH21 v5, avoiding the height normalization issue in Den09.
I used only the discriminant convention in Smy08 Section 9 and the resultant convention in JT26 v1 Section 2.
I checked the statements and applicability of Vou96 in the author edition, Section 1, pages 1, 3 and 4, Smy71 on printed page 169, Bil97 Theorem 1.1 and the scalar factorization in DR10 Section 1.
I relied on the recorded source inspections without reopening external originals or independently auditing their proofs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Question](../../claims/Yin_C_G0345_v987.md#origin) | I checked the scope of the comparison with the earlier degree criterion. |
| [Finding](#finding) | [C345 v987 statement](../../claims/Yin_C_G0345_v987.md#statement) | I checked the normalization, allowed choices, constants, implications (2) through (6) and cases with zero measure. |
| [Finding](#finding) | [Squarefree layers](../../claims/Yin_C_G0345_v987.md#layers) | I checked (1), the nonmonic discriminant, the signed correction, multiplicities and units. |
| [Finding](#finding) | [Simultaneous estimates](../../claims/Yin_C_G0345_v987.md#absorb) | I checked both omitted costs, absorption, recovery of the original factor and the minimum in every degree. |
| [Finding](#finding) | [End ranks](../../claims/Yin_C_G0345_v987.md#ranks) | I checked both orientations, all lengths, (7), the record substitution and the direct approximation consequence. |
| [Finding](#finding) | [Half degree system](../../claims/Yin_C_G0345_v987.md#automatic) | I checked the simultaneous quantifiers over all solutions and each conditional divergence. |
| [Finding](#finding) | [C345 v108](../../claims/Yin_C_G0345_v108.md#phases) | I checked the pointwise reflection and damping inequalities used before the angular estimate. |
| [Finding](#finding) | [C345 v984](../../claims/Yin_C_G0345_v984.md#statement) | I compared the earlier rational degree range and the monic unit hypotheses. |
| [Finding](#finding) | [C345 v984 end argument](../../claims/Yin_C_G0345_v984.md#ends) | I checked the indexing, reversal, truncation and order supplied by a column dependence. |
| [Finding](#finding) | [C345 v985](../../claims/Yin_C_G0345_v985.md#statement) | I checked (3) for bounded separate measures, order fraction and comparable degrees. |
| [Finding](#finding) | [C345 v985 normalization](../../claims/Yin_C_G0345_v985.md#contact) | I checked the common scalar and the normalized resultant loss. |
| [Finding](#finding) | [C345 v985 support](../../claims/Yin_C_G0345_v985.md#span) | I checked the strict separation of product intervals and divisibility after shifting. |
| [Finding](#finding) | [C345 v985 factor](../../claims/Yin_C_G0345_v985.md#evaluation) | I checked the relation on powers and the lower bound for the specified irreducible. |
| [Finding](#finding) | [C345 v985 system](../../claims/Yin_C_G0345_v985.md#automatic) | I checked the full solution set of (4), the common order and both degree bounds. |
| [Finding](#finding) | [C345 v986](../../claims/Yin_C_G0345_v986.md#statement) | I checked both inequalities in (3) with the full selected numerator multiset and a primitive denominator divisor. |
| [Finding](#finding) | [C345 v986 norm](../../claims/Yin_C_G0345_v986.md#joint) | I checked the relative order and the dependence of the common mean and energy on the unknown measures. |
| [Finding](#finding) | [C345 v986 sampling](../../claims/Yin_C_G0345_v986.md#sampling) | I checked the damping, both Fourier signs and arbitrary multiplicities. |
| [Finding](#finding) | [C345 v986 denominator](../../claims/Yin_C_G0345_v986.md#denominator) | I checked the local inequalities and the leading coefficient recovered by the product formula. |
| [Finding](#finding) | [C345 v986 displacement](../../claims/Yin_C_G0345_v986.md#barrier) | I checked the mean, energy and three ranges of the Poisson estimate. |
| [Finding](#finding) | [C345 v986 numerator](../../claims/Yin_C_G0345_v986.md#jensen) | I checked both logarithmic mass signs, multiplicities and inclusion of the entire selection. |
| [Finding](#finding) | [C345 v986 qualification](../../claims/Yin_C_G0345_v986.md#scope) | I checked coprimality after reduction for the present irreducible inputs. |
| [Finding](#finding) | [C933 v35](../../claims/Yin_C_G0933_v35.md#records) | I checked the minimum including constants, strict decreases in (9) and the eventual class of shrinking records. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | I used natural logarithms, probability measure, the leading coefficient and all root multiplicities. |
| [Finding](#finding) | [Smy08 U003](../literature/Smy08/Yin_U003.md#smy08-discriminant-separation) | I checked the leading coefficient exponent and conversion to ordered distances for degree at least two. |
| [Finding](#finding) | [JT26 U001](../literature/JT26/Yin_U001.md#polynomial-conventions) | I checked evaluation of the ordinary resultant at the roots with the actual degrees. |
| [Finding](#finding) | [Vou96 U001](../literature/Vou96/Yin_U001.md#height) | I checked the theorem and Corollary 2 for primitive minimal polynomials, including degree two and nonintegral roots. |
| [Finding](#finding) | [Vou96 edition](../literature/Vou96/readme.md#edition) | I verified the recorded author version and page locators of the two lower bounds. |
| [Finding](#finding) | [Den09 qualification](../literature/Den09/Yin_U001.md#height-normalization-finding) | I checked the missing degree factor in the height comparison. |
| [Finding](#finding) | [Smy08 U001](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I checked the conversion between total measure and absolute height for a primitive polynomial. |
| [Finding](#finding) | [Smy71 U001](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | I checked the strict multiplicative threshold and positive reciprocity for the record application. |
| [Finding](#finding) | [Smy71 inspection](../literature/Smy71/Yin_U001.md#smy71-u001) | I checked the edition and the scope of the endpoint qualification in the retained inspection. |
| [Finding](#finding) | [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the centered Jensen formula and the boundary zero convention. |
| [Finding](#finding) | [BGH21 U001](../literature/BGH21/Yin_U001.md#normalization) | I checked the local degree weights and finite absolute values in the height formula. |
| [Finding](#finding) | [DR10 U001](../literature/DR10/Yin_U001.md#dr10-u001) | I checked the scalar degree and zero-free factor for the positive weight in v986. |
| [Finding](#finding) | [Bil97 U001](../literature/Bil97/Yin_U001.md#strict-small-points-and-orbit-measures) | I checked strictness, orbit averaging and the bounded phase test in dimension one. |
| [Finding](#finding) | [C345 v961](../../claims/Yin_C_G0345_v961.md#statement) | I checked the comparison with auxiliary quotient one and the scaled resultant. |
| [Finding](#finding) | [C345 v961 energy](../../claims/Yin_C_G0345_v961.md#energy) | I checked the pairing and the radial derivative integral for the boundary comparison. |
| [Finding](#finding) | [C345 v961 radius](../../claims/Yin_C_G0345_v961.md#radius) | I checked the Lipschitz enlargement and its threshold change. |
| [Finding](#finding) | [C345 v961 transfer](../../claims/Yin_C_G0345_v961.md#transfer) | I checked the lower bound for the integrated moving kernel and the one-sided error. |
| [Finding](#finding) | [C345 v961 continuation](../../claims/Yin_C_G0345_v961.md#comparison) | I checked convergence in measure on the real segment and the compact kernel bounds. |
| [Finding](#finding) | [C345 v961 conclusion](../../claims/Yin_C_G0345_v961.md#absorption) | I checked the order of the two small parameter choices for (1). |
| [Finding](#finding) | [C345 v956 radius](../../claims/Yin_C_G0345_v956.md#radius) | I checked the dyadic covering estimate for a finite positive measure. |
| [Finding](#finding) | [C345 v956 reflection](../../claims/Yin_C_G0345_v956.md#radial) | I checked the Poisson majorant, averaged interior loss and radial comparison. |
| [Finding](#finding) | [C345 v956 kernel](../../claims/Yin_C_G0345_v956.md#scale) | I checked the real kernel bound on the averaging interval. |
| [Finding](#finding) | [C345 v956 compact bounds](../../claims/Yin_C_G0345_v956.md#propagation) | I checked the complex kernel estimate and the limit at a fixed positive radius. |
| [Finding](#finding) | [C917 v87](../../claims/Yin_C_G0917_v87.md#energy) | I checked (3) for one entry of weight one on each side. |
| [Finding](#finding) | [C917 v87 root evaluations](../../claims/Yin_C_G0917_v87.md#arithmetic) | I checked the resultant sign and the smoothed pairing in (9) through (11). |
| [Finding](#finding) | [C147 v96](../../claims/Yin_C_G0147_v96.md#sections) | I checked the scalar factorization of the common positive weight and its normalization. |
| [Finding](#finding) | [C904 v279](../../claims/Yin_C_G0904_v279.md#statement) | I used the product formula and the local normalization only. |
| [Finding](#finding) | [C934 v1](../../claims/Yin_C_G0934_v1.md#identity) | I checked the use of Gauss’s lemma for integral quotients before localization. |
| [Finding](#finding) | [C147 v199](../../claims/Yin_C_G0147_v199.md#height) | I checked the two integral length bounds for a ratio with bounded joint height. |
| [Finding](#finding) | [C147 v199 exact relation](../../claims/Yin_C_G0147_v199.md#collision) | I checked strict separation after the truncation and rounding errors. |
| [Finding](#finding) | [C345 v300](../../claims/Yin_C_G0345_v300.md#statement) | I checked the bounded number of terms and the relative height hypothesis for a rational relation. |
| [Finding](#finding) | [C345 v300 phase argument](../../claims/Yin_C_G0345_v300.md#phase) | I checked the normalized coefficients and the contradiction in the second moment. |
| [Finding](#finding) | [C345 v108 decision](../../claims/Yin_C_G0345_v108.md#decision-cyclotomic-parent-exclusion-reviewed) | I confirmed selection of the section containing the reflected distance calculation. |
| [Finding](#finding) | [C345 v984 decision](../../claims/Yin_C_G0345_v984.md#decision-initial-rational-agreement) | I confirmed the scope of the earlier gap and end argument. |
| [Finding](#finding) | [C345 v985 decision](../../claims/Yin_C_G0345_v985.md#decision-factor-from-separate-measures) | I confirmed selection of the individual factor estimate and automatic system. |
| [Finding](#finding) | [C345 v986 decision](../../claims/Yin_C_G0345_v986.md#decision-two-measures-from-root-costs) | I confirmed selection of the two finite estimates with the coprimality condition. |
| [Finding](#finding) | [C933 v35 decision](../../claims/Yin_C_G0933_v35.md#decision-dyadic-code-transfer) | I confirmed selection of the record definition and its elementary consequences. |
| [Finding](#finding) | [R2278](Yin_R_G2278_v1.md#finding) | I compared the interpretation of the end ranks and varying lengths only. |
| [Finding](#finding) | [R2279](Yin_R_G2279_v1.md#finding) | I compared the individual factor argument and the scope of the solution set. |
| [Finding](#finding) | [R2280](Yin_R_G2280_v1.md#finding) | I compared the two estimates and the caveat for reducible inputs at the recorded scope. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | I compared the record minimum, reciprocity and parity only. |
