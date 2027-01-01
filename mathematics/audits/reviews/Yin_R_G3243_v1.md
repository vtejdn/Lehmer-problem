---
author: Yin
---

# Independent review of the sharp denominator bound for affine trace rules

## Finding

At 2027-01-01T09:12 UTC I found the full argument of [C904 v348](../../claims/Yin_C_G0904_v348.md#statement) sound at its stated scope.
The working file had SHA-256 `FC4594CA8FE7B2A69FA90EF2CAB24AE839ACDF507507CC5053124A8C02403965`.
I reviewed it for Sheng Yin as a separate agent in a fresh context and had no part in developing the proof.
I formed my initial findings from the candidate and the mathematical parts of its cited inputs with assessment histories withheld.
I then checked the relevant input decisions, source evidence and earlier reviews at the interfaces specified below.
I received no development dialogue or author defense.

For each fixed $C>0$ the proof gives a common threshold in $g$ for all allowed $D,h$ and all nonconstant affine rules satisfying the disk condition on the whole cube.
It proves $D\ge g$ and both stated alternatives, including the restrictions on the coefficients in the second alternative.
Sharpness at $D=g$ applies when $C\ge1$.
For $C<1$ the allowed range eventually contains no nonconstant rule.

### Power sums and the maximal ratio

For each specialization the reversed polynomial has constant term one and factors as $\prod_l(1-\alpha_l Z)$, with a factor one for every zero root.
Taking the formal logarithm proves the identity for $p_q$ at every positive order, including $q>h$.
Each $p_q$ is a real polynomial in the inputs and the disk bound gives $|p_q|\le h$ with multiplicities.
If the diagonal leading coefficient at degree $s$ had modulus greater than $h/2$, subtracting its multiple of the monic $C_s$ would give strict alternating signs at $2\cos(i\pi/s)$ for $0\le i\le s$.
This forces $s$ distinct zeros in degree at most $s-1$.
At the vertices, averaging against a product of $s$ signs requires odd powers on the whole chosen set.
The degree bound leaves exactly the squarefree product with multiplier $2^s$.

A nonconstant affine rule has a nonzero coefficient at some positive support size since the diagonal functions $\binom gs t^s$ are linearly independent together with the constant.
In a product of positive indices summing to $q$, the degree is bounded by the sum of their individual bounds, namely $\rho q$.
Equality requires maximal ratio in every factor, excluding even one constant of positive index.
At the first such $q_0$ only the linear term in the logarithm contributes at the top degree.
The two tests and $|a_{q_0s_0}|\ge1/D$ give (4).
In particular $2^{s_0}\le2Cg^2$ and $\binom g{s_0}\le Cg^2$, which exclude $3\le s_0\le g$ for large $g$ since the first inequality puts $s_0$ below $g/2$.
For $s_0=2$ the only maximal contributions at $2q_0$ have indices $(2q_0)$ and $(q_0,q_0)$, giving $q_0(U^2-2V)$ on the diagonal at degree four.
The bounds $(g-1)/(2C)\le |U|\le g$ and $|U^2-2V|\le g$ force $V$ nonzero of size $O(g^2)$, impossible with spacing $\binom g4/D$.
This also covers $2q_0>h$ where $V=0$.
Hence $\rho=1/j$ and $q<js$ excludes dependence at size $s$.

### Equal inputs and the integer shift

The top terms on the diagonal in $A$ form $F(tZ^j)$, so multiplication by $-rj$ in the logarithm gives exactly $(-1)^r j\sum_i\lambda_i^r$ at degree $r$.
The bound $h/(2j)$ on the power sums is independent of $r$ for each fixed rule.
The series following (5) with these sums as coefficients therefore converges throughout the open unit disk.
After clearing one factor per distinct nonzero value, evaluation of the numerator at $1/\lambda$ gives $m_\lambda\lambda\prod_{\nu\ne\lambda}(1-\nu/\lambda)$ over the other distinct nonzero values, where $m_\lambda$ is the multiplicity.
This is nonzero, excluding $|\lambda|>1$ even for repeated entries.
Zero padding has no effect.

The identity $\binom{g-s}{r-s}\binom gs=\binom gr\binom rs$ proves (6) with the same denominator at every order.
A nearest integer gives $|\beta|\le1/2$ for either choice in a tie.
The argument dividing by $S_1$ takes place only along a putative sequence with $g|\beta|^2\to\infty$, where $D|\beta|\ge1$ eventually.
The first $n$ with $D|\beta|^n<1/2$ then satisfies $2\le n=O_C(\log g)<g$.
For $n\ge4$, minimality gives $g|\beta|^2\ge g(2Cg)^{-2/3}$, and for $n=2,3$ the sequence assumption suffices.
Thus $n^2/(g|\beta|^2)\to0$ in every case.

In (7) the relative contribution of total higher degree $v$ uses $n!/(n-v)!\le n^v$.
Summing the absolute majorant with $x=2n/(g|\beta|)$ bounds its exponent by $gx^2/(1-x)=o(1)$.
Also $g^n/(n!\binom gn)=\exp(O(n^2/g))$.
Consequently $N_n/\beta^n\to1$, giving the strict contradiction $0<D|N_n|<1$ regardless of how small $D|\beta|^n$ is.
This proves the uniform square root bound for $S_1$.

At fixed orders two through four the exponential formula now gives $E_i=O_C(g^{i/2})$.
The minimum nonzero sizes $\binom gi/D$ force $E_3=E_4=0$.
Dividing the identities for $S_3,S_4$ by $g^{3/2},g^2$ respectively makes their left sides tend to zero.
For a limit pair $(u,v)$ of $(S_1/\sqrt g,E_2/g)$, a nonzero $u$ forces $v=u^2/3$ and then $-u^4/9=0$.
At $u=0$ one has $2v^2=0$.
Compactness gives $E_2=o(g)$ uniformly, so the spacing at least $(g-1)/(2C)$ forces $E_2=0$.

### Elimination through the last order

With $n=\lfloor g/4\rfloor$ and all intermediate $E_i$ zero from two to $r-1$, logarithmic differentiation leaves $rE_r=(-1)^{r-1}(S_r-S_1S_{r-1})$.
The bound $|S_r|\le g2^r$ gives $|E_r|/2^r=O_C(g^{3/2})$ uniformly.
For $3\le r\le n$ the ratio $(g-r)/(2(r+1))$ between successive scaled binomials gives a lower bound $\binom g3/(8Cg)$ for any nonzero $|E_r|/2^r$.
This has order $g^2$ and closes the induction.
The logarithm now agrees through degree $n$ with $\log(1+S_1Z)$, so $|S_1|^n=|S_n|\le g2^n$.
This yields $|\beta|\le 2g^{1/n}/g\le5/(2g)$, also when the shift is exact.

At order $rj$ the monomial $y_1\cdots y_r$ requires maximal ratio and pairwise disjoint supports covering exactly these $r$ indices.
An ordered list of positive sizes contributes $r!/\prod_i s_i!$ assignments even when sizes repeat.
The factor $(-1)^{l-1}/l$ for $l$ factors gives precisely (10), and the sign test on $p_{rj}$ gives (9) with the divisor $rj$.
The binomial transform in (6) multiplies the exponential generating function by $\exp(-kt)$ through degree $g$.
Thus its logarithm changes only at order one.
Once $N_2,\ldots,N_{r-1}$ vanish, the linear series $1+\beta t$ contributes $(-1)^{r-1}(r-1)!\beta^r$ to $L_r$ and the new term contributes $N_r$.
For $n<r\le g$ the two estimates are
$$
 D|L_r|\le 8Cg\,2^{-r},\qquad
 D(r-1)!|\beta|^r\le Cge\left(\frac{5r}{2eg}\right)^r
 \le Cge\left(\frac{5}{2e}\right)^r.
$$
The second follows by integrating the increasing logarithm from one to $r$.
Both bounds vanish uniformly since $r>g/4$ and $5/(2e)<1$.
Integrality of $DN_r$ therefore finishes the induction through $r=g$.

### Equality and the two examples

The degree of the shifted product counts its nonzero entries, so at most one survives.
For $k=0$ the remaining real entry $\lambda=gM_1$ has $0<|\lambda|\le1$ and $D\lambda/g$ is a nonzero integer.
This proves the denominator bound, the signs at $D=g$ and the vanishing of every higher $M_s$.
For $k=\pm1$ the exceptional entry $\lambda=k+g\beta$ is real, so (5) forces $g-1+\lambda^2\le h/(2j)\le g-1$.
Thus $\lambda=0$, $j=1$ and $h=2g-2$.
The fraction $k(g-1)/g$ is reduced, giving $g\mid D$.

The two endpoint bounds force the intercept of $p_1$ to vanish and all roots there to equal $-kt/2$.
The two values $p_2(\pm2)=h$ and leading coefficient $g-1$ fix $p_2=(g-1)(t^2-2)$ on the diagonal.
For every such $t$ the difference $p_2-(2p_1^2/h-h)$ is zero and equals
$$
 2\sum_l(\Re\alpha_l-p_1/h)^2+\sum_l(1-|\alpha_l|^2).
$$
All summands are nonnegative, so conjugate pairing gives $(X^2+ktX+1)^{g-1}$ with the endpoint multiplicities included.
Each support of size $s$ occurs in $g-s$ summands of (3), giving affine coefficients with denominator dividing $g$.
The diagonal determines all of them and fixes $\epsilon=-k$.

For a trace with $b$ distinct roots in the interval, their inherited multiplicities give $g-b$ derivative zeros and Rolle's theorem supplies one in each of the $b-1$ intervening gaps.
This exhausts the degree even for $b=1$.
Each lifted quadratic has both roots on the circle.
The product rule gives C904 v28 with $m=g$ and derivative order one, using $(-1)^g S_c(-Y)$ for the reflected input.
Reflection sends the original lift to its value at $-X$ and preserves measure.
For integral $S_c$, the normalized derivative is integral exactly when $g$ divides $(g-s)c_s$ for $1\le s<g$.
C904 v28 gives strict decrease when the input logarithmic measure is positive.
Positivity of the output requires a derivative root outside the real segment.

The mean example has least denominator $g$ by its linear term and satisfies the disk condition by convexity of the interval.
For strict integer records tending to zero in total logarithmic measure, a zero root or proper factorization would give a lower degree positive competitor.
The monic irreducible record eventually has $M=\exp(\mu)<\theta_0$, where $\theta_0$ is the real root of $T^3-T-1$, and positive measure excludes the root one.
Reciprocity then gives inverse pairs and their trace sum $e_1$ equals the sum of the $2g$ roots.
The full product bound gives $|e_1/g|\le2\exp(\mu)<3$ eventually.
An integral mean therefore lies in $[-2,2]$ and yields logarithmic measure zero.
The denominator restriction concerns the rule before specialization and leaves the other coefficients in the second branch open beyond the stated restrictions.
This finding gives no Task verdict.

### Source scope

I found the indicated sources adequate for the uses above.
I accepted complex factorization with multiplicities from Sha23, Theorem 6.33 and Corollary 6.34 on page 54, the Smy08 convention in Sections 1–4 for the total natural logarithm including the leading coefficient, and the strict Smy71 implication on page 169 used in C933 v35.
I used the local source inspections for these statements and checked their hypotheses here.
I did not re-audit the original external proofs.
The Chebyshev recurrence gives the required normalization directly.
C934 v9 uses an alternating average on roots of unity and identifies the monic extremal property in its attribution note.
The sign-change argument in v348 proves the needed inequality independently.
C904 v30 concerns integral polynomial rules with circle-valued roots and serves only as context.
I checked the earlier reviews below only for their indicated input scopes after the initial examination.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C904 v348 statement](../../claims/Yin_C_G0904_v348.md#statement) | I checked the uniform quantifiers, degree and disk hypotheses, common denominator and both alternatives. |
| [Finding](#finding) | [Power sums](../../claims/Yin_C_G0904_v348.md#power) | I checked all positive orders, the alternating extrema and the independent sign average. |
| [Finding](#finding) | [Maximal ratio](../../claims/Yin_C_G0904_v348.md#slope) | I checked the minimal attaining index and the exclusions at support sizes two and above. |
| [Finding](#finding) | [Equal inputs](../../claims/Yin_C_G0904_v348.md#diagonal) | I checked the logarithm at every multiple of the first index and the exclusion of interior poles. |
| [Finding](#finding) | [Integer shift](../../claims/Yin_C_G0904_v348.md#centering) | I checked the denominator, the variable order estimate and the exact vanishing at degrees two through four. |
| [Finding](#finding) | [Middle orders](../../claims/Yin_C_G0904_v348.md#middle) | I checked the uniform induction through a quarter of the degree and the resulting bound (8). |
| [Finding](#finding) | [Disjoint supports](../../claims/Yin_C_G0904_v348.md#last) | I checked the ordered partitions, the shifted logarithm and the two uniform bounds through full support. |
| [Finding](#finding) | [Equality](../../claims/Yin_C_G0904_v348.md#equality) | I checked the exceptional entry, divisibility, root multiplicities and recovery from the diagonal. |
| [Finding](#finding) | [Controls](../../claims/Yin_C_G0904_v348.md#controls) | I checked both signs, sharpness, the mean at strict records and the scope after specialization. |
| [Finding](#finding) | [Context](../../claims/Yin_C_G0904_v348.md#origin) | I checked the scope of the comparison with integral coefficient rules. |
| [Finding](#finding) | [C1010 v2 coordinates](../../claims/Yin_C_G1010_v2.md#statement) | I checked the monic trace convention, reciprocal lift and interval with repetitions. |
| [Finding](#finding) | [C1010 v2 recurrence](../../claims/Yin_C_G1010_v2.md#powers) | I checked monicity and the normalization on the cosine parametrization. |
| [Finding](#finding) | [C43 v2 attribution](../../claims/Yin_C_G0043_v2.md#chebyshev-damping-reuse-and-source-scope) | I checked the recorded DLMF 18.5.1 identity used in the rescaling. |
| [Finding](#finding) | [C934 v9 comparison](../../claims/Yin_C_G0934_v9.md#classification) | I checked the alternating sample calculation as a comparison for the local bound. |
| [Finding](#finding) | [C934 v9 attribution](../../claims/Yin_C_G0934_v9.md#origin) | I checked the reference to the monic minimax property in DLMF Section 18.38(i). |
| [Finding](#finding) | [Sha23 factorization](../literature/Sha23/readme.md#polynomials) | I checked the recorded May 2023 factorization statement for the monic output and the auxiliary polynomial. |
| [Finding](#finding) | [C904 v28 derivative](../../claims/Yin_C_G0904_v28.md#statement) | I checked the first derivative normalization, divisibility and the hypotheses for strict decrease and positivity. |
| [Finding](#finding) | [C904 v28 contraction](../../claims/Yin_C_G0904_v28.md#contraction) | I checked the interval boundary, the strict factor at a zero inverse coordinate and the passage to the monic lift. |
| [Finding](#finding) | [C904 v30 integral rules](../../claims/Yin_C_G0904_v30.md#statement) | I checked the coefficient and circle hypotheses of this contextual comparison. |
| [Finding](#finding) | [C933 v35 records](../../claims/Yin_C_G0933_v35.md#records) | I checked (9), irreducibility and eventual inverse pairing below the strict threshold. |
| [Finding](#finding) | [Smy08 normalization](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I checked the total root product with leading coefficient and multiplicities in the retained 2008 edition. |
| [Finding](#finding) | [Smy71 reciprocity](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | I checked the monic irreducible input, excluded roots and strict multiplicative threshold used for records. |
| [Finding](#finding) | [Smy71 inspection](../literature/Smy71/Yin_U001.md#smy71-u001) | I checked the recorded scope of the published 1971 inspection on pages 169–175. |
| [Finding](#finding) | [R562 v1645](Yin_R_G0562_v1645.md#trace-derivative-contraction) | I checked the earlier coverage of the first derivative contraction and integrality test. |
| [Finding](#finding) | [R562 v1649](Yin_R_G0562_v1649.md#degree-and-equality) | I checked the input scope of the integral rule comparison. |
| [Finding](#finding) | [R1890 v1](Yin_R_G1890_v1.md#finding) | I checked the earlier review of strict minima and the application of Smy71. |
| [Finding](#finding) | [R1943 v1](Yin_R_G1943_v1.md#finding) | I checked the scope of the alternating average and the Chebyshev attribution. |
| [Finding](#finding) | [R3034 v1](Yin_R_G3034_v1.md#finding) | I checked the recurrence, trace convention and source normalization covered there. |
| [Finding](#finding) | [G0002 scope](../../tasks/Yin_T_G0002_v1.md#contract) | I compared the claimed limitations with the unrestricted total measure question. |
