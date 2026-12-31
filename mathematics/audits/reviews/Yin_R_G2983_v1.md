---
author: Yin
---

# Independent review of the loss for a shifted rational term

## Finding

I found no gap in (1), the nonvanishing assertion or the integrated maximum inequality of [C1007 v1](../../claims/Yin_C_G1007_v1.md#statement).
For fixed $s$ the condition $q\ge C_s b$ gives the loss bound $c_s(1+bK/q)$ for each chosen index.
The proof permits arbitrary integer translations and arbitrarily unequal gaps.

I performed this initial independent review for Sheng Yin at 2026-12-30T23:29 UTC as a separate agent with no role in developing the proof.
I checked the entire working candidate with SHA-256 `505C56A8B51251A8E2EF7FD39E49E316704E4DA8AD9A757ECA2DA94E569D5A5F`.
The delegation supplied the scope, project context and adoption history of earlier inputs.
I formed my findings from the candidate and the cited mathematical passages before opening selected input decisions, earlier review findings or source audit passages.
I used no development dialogue, author defense or prior verdict on this candidate.

### The logarithmic derivative

For $|y|<1$ the identity $2\Re(1-y)^{-1}-1=(1-|y|^2)/|1-y|^2$ gives the required positive real part for every summand of $J$.
Thus $J/(u+J)$ has modulus at most one for $u>0$, and its real part is nonnegative and at least $1/4$ on $|J|>u$ by the displayed numerator and $|u+J|\le u+|J|$.
The bound by one allows passage of the circular mean to the boundary even when some parameters have modulus one.
For a group of size $h$ the resulting tail is at most $4h/(u+h)$, also after reversing the angular variable.

Each occurrence of a root or pole contributes to one group with a common sign, and an exterior occurrence also gives a signed constant.
At zero the fraction is constant, and an empty group contributes zero.
For $u>4b$ the constants cost at most $2b$, so one of the four groups must exceed $u/8$ whenever $|T_R|>u$.
Their total size is at most $2b$, which gives $\nu\{|T_R|>u\}\le64b/u$ for all $u>0$ by the trivial estimate at smaller thresholds.
Integration at $u=b e^t$ over $t\ge0$ proves the uniform positive logarithm bound.
The identity $z/(z-\alpha)=1+\alpha/(z-\alpha)$ leaves at most $k(R)$ simple poles and a constant.
Clearing those factors bounds both degrees of every nonzero constant translate of a scalar multiple of $T_R$ by $k(R)$.

### Second differences and the exceptional set

For a finite root $\alpha$, set $a=\alpha/\max(1,|\alpha|)^2$.
The circle identity $|z-\alpha|=\max(1,|\alpha|)|1-\bar a z|$ gives the stated rotation or Poisson average of $\kappa$ after taking logarithms and removing the constant.
The coefficients $-1/(2|j|)$ for $j\ne0$ follow by square summability of the radial series and its pointwise limit away from the singularity.
The mean is zero, so the uniform probability at $a=0$ gives zero and a boundary atom gives the rotated kernel.
Poles reverse the sign, and convolution by a probability contracts the $L^1$ norm of the second difference.

Write $\Delta_u^2 f(t)=f(t+u)+f(t-u)-2f(t)$.
For $0<u\le1/4$ and $|t|\le2u$, scaling by $u$ cancels $\log u$ and leaves integrable logarithms at $0,1,-1$ with uniformly bounded remainders.
For $2u\le|t|\le\pi$ the segment from $t-u$ to $t+u$ stays at distance at least $|t|/2$ from $2\pi\mathbb Z$, including across the endpoints of the period.
The second derivative then costs $O(u^2/t^2)$ in the difference, with integral $O(u)$.
Evenness in $u$ and at most $2d$ factors give (3).

For $B=1+T_R/m$ the exceptional set requires $|T_R|>|m|/2$, so $\delta\le128b/|m|$.
For example $C=4096\pi$ ensures $8\pi\delta\le1/4$ and excludes identically zero $B$.
If $\delta=0$, the cost is at most $\log 2$.
Otherwise each of the two translations from the shift interval of length $d_0=8\pi\delta$ is injective modulo one period and loses at most $2\pi\delta$ in angular length.
On the remaining set of length at least $d_0/2$ both translated logarithms are at least $-\log 2$ almost everywhere.
Averaging the resulting inequality for $-f(t)$ and extending the nonnegative difference integral gives
$$
\int_{\mathcal E}-f\,d\nu
\le \delta\log 2+\frac{1}{d_0}\int_0^{d_0}\|\Delta_u^2 f\|_{L^1(\nu)}\,du
\le \delta\log 2+O(k(R)d_0).
$$
All logarithmic singularities are integrable by the factor calculation.
Adding the complementary contribution proves (4), including the case $k(R)=0$.

### Elimination and constants

The product denominator gives nonzero polynomial rows of degree at most $sb$.
The intervals $[n_i,n_i+sb]$ are disjoint for $q\ge C_s b$ with $C_s>2s$, even for negative initial exponents.
After shifting by $-n_1$ the numerator degree is at most $W+sb$ and the denominator degree is at most $sb$.
Thus $F\ne0$ and $\deg(z^{-n_1}F)\le2W$.

The operator kills the selected extreme term because its logarithmic derivative is $n_i+T_{A_i}$.
For every survivor the difference $T_{A_l}-T_{A_i}=T_{A_l/A_i}$ gives the stated $B_l$ with the signed gap $n_l-n_i$.
The ratio has degree at most $2b$ and its divisor away from zero and infinity has at most $\min(2K,4b)$ distinct points.
Taking $C_s\ge2C$ makes (4) applicable to every survivor.
The parenthesis is nonzero with degree at most $k(A_l/A_i)$ and contributes at most twice that many distinct points.
Consequently the updated bounds are $b+4b=5b$ and $K+4K=5K$, also when $K=0$.
Cancellation can only reduce these bounds.

For $s\ge3$, taking $C_s\ge5C_{s-1}$ suffices since the surviving gaps are at least $q$.
The inductive loss is at most $c_{s-1}(1+25bK/q)$, and for $s=2$ the remaining monomial ratio has zero loss.
Only the chosen index needs the inverse scalar estimate $W/|n_j-n_i|\le2$, which follows from the farther endpoint choice.
Its inverse parenthesis costs $O(1+4bK/q)$ by (4).
The identity $F_1/F=(T_{z^{-n_1}F}+n_1-n_i-T_{A_i})/W$ removes the common translation of all exponents.
The shifted derivative costs $O(1)$ after division by $W$ since its input has degree at most $2W$.
The constant has modulus at most one and $T_{A_i}/W$ has bounded cost since $W\ge b$.
Subadditivity for products applied to $(A_j/B_j)(B_j/F_1)(F_1/F)$ now permits $c_s=25c_{s-1}+D$ with a sufficiently large absolute constant $D$ and $c_1=0$.
This accounts for all dependence on the exponent span.
Integrating $\log\max_i|A_i|-\log|F|\le\sum_i\log^+|A_i/F|$ gives the asserted factor $s$.

### Source scope and limits

The selected C904 v337 and v334 decisions cover the cited passages.
I compared R2945 and R2941 only for the fraction decomposition and reflected factor convention, respectively.
The earlier half moment alone would give a weaker exceptional measure than (2).
The candidate proves (2) directly and uses only the linear factor identity from the smoothing argument.
Den09 and Hay59 confirm the circle conventions for polynomial factors, with the centered formula and proof in Hay59 addressing the recorded display issue.
The rational case follows here by subtracting the factor logarithms, including for poles on the circle.
I consulted the local source audits only.
The candidate invokes no external separation theorem and claims no publication priority.
This review makes no novelty determination.

The [individual continuation](../../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples), [common contract](../../tasks/Yin_T_G0002_v1.md#contract) and [differential equation test](../../strategies/Yin_S_G0071.md#mechanism) identify the motivation.
The interval result for irreducible integer polynomials is a comparison only.
The estimate supplies no uniform constants for growing $s$ and no control of arithmetic denominators at other places.
This finding covers the analytic ingredient alone and gives no Task verdict.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1007 v1 statement](../../claims/Yin_C_G1007_v1.md#statement) | I checked the quantifiers, degree and point conventions, nonvanishing, individual loss and integrated maximum. |
| [Finding](#finding) | [Euler derivative](../../claims/Yin_C_G1007_v1.md#derivative) | I checked the boundary mean, signed groups, tail integration and degree after clearing simple poles. |
| [Finding](#finding) | [Second differences](../../claims/Yin_C_G1007_v1.md#translations) | I checked the factor representation, contraction and both angular regions in (3). |
| [Finding](#finding) | [Inverse estimate](../../claims/Yin_C_G1007_v1.md#inverse) | I checked the threshold, the good shift lengths, normalized averaging and the distinct point cost in (4). |
| [Finding](#finding) | [Induction](../../claims/Yin_C_G1007_v1.md#elimination) | I checked the support intervals, elimination, updated bounds, gap recursion, span normalization and final integration. |
| [Finding](#finding) | [C904 v337](../../claims/Yin_C_G0904_v337.md#derivative) | I verified the two disk fractions and positive real part calculation used in (2). |
| [Finding](#finding) | [C904 v334](../../claims/Yin_C_G0904_v334.md#smoothing) | I verified the reflected factor and Fourier representation used in (3). |
| [Finding](#finding) | [C904 v333](../../claims/Yin_C_G0904_v333.md#weights) | I compared the earlier half moment in (9) with the tail estimate required here. |
| [Finding](#finding) | [C933 v212](../../claims/Yin_C_G0933_v212.md#mixed) | I checked the earlier use of reflected Poisson probabilities and atoms with multiplicities. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the probability integral, natural logarithm and monomial convention for polynomial factors. |
| [Finding](#finding) | [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the recorded boundary zero convention and qualification of the electronic display in Section 1.2. |
| [Finding](#finding) | [R2945](Yin_R_G2945_v1.md#finding) | I compared the prior derivative check at its original half moment scope. |
| [Finding](#finding) | [R2941](Yin_R_G2941_v1.md#finding) | I compared the prior check of the reflected factors at zero and the boundary. |
| [Finding](#finding) | [C1007 v1 context](../../claims/Yin_C_G1007_v1.md#origin) | I checked the role of the farther extreme and the distinction between multiplicities and distinct points. |
| [Finding](#finding) | [C345 v333](../../claims/Yin_C_G0345_v333.md#statement) | I checked the integral polynomial hypotheses of the comparison cited in the introduction. |
