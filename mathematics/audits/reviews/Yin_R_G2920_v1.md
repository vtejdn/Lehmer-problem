---
author: Yin
---

# Polynomial corrections to the reciprocal of a strict record

## Finding

I found no mathematical gap in (1)–(8) of [C904 v332](../../claims/Yin_C_G0904_v332.md#statement) or in the stated comparisons and limitations.
The estimates apply on the indicated tails of hypothetical shrinking sequences of strict records.
Equations (1)–(8) require no additional selection by earlier degrees.
The construction of a correction of small joint height remains open in this argument.

I performed this initial independent review for Sheng Yin at 2026-12-30T16:55 UTC as an isolated agent with no role in proof development.
I checked the entire working candidate with SHA-256 `FE39DF4DCA5F573753C585B97B0EE409ACC328DF47E1171941891ACEAF3A4E96`.
The delegation supplied the research scope, the candidate identity and background on earlier adoptions.
I formed my first findings from the candidate and the cited mathematical bodies with assessment histories withheld, without proposer dialogue, author defenses or prior review findings.
I then checked the relevant decisions, source inspections and earlier findings at the interfaces used below.
This review covers this intermediate proof and its uses of fixed inputs.
It gives no Task verdict.

### Records and complex corrections

The minimum includes all nonzero integer polynomials through the stated degree, with the log modulus of the leading coefficient included.
At the ceiling $m(2)=\log 2$, coefficients in degree $j$ are bounded by $2\binom ji$ at position $j-i$, so finiteness in bounded degree forces $d\to\infty$.
Strict decrease excludes a zero root and a proper factor of positive measure.
The eventual reciprocity in the record reduction and absence of the fixed roots of inversion give even degree and constant term one.
A drop to $K=\mathbb Q(\alpha^j)$ would give a unit $\beta=\mathrm N_{\mathbb Q(\alpha)/K}\alpha$ of smaller degree with measure $\mu/[K:\mathbb Q(\beta)]>0$, since all extensions of a given embedding agree on the modulus of $\alpha$.
This contradicts strict decrease.
Thus the hypotheses of C933 v226 (3) hold, with its logarithm $L$ denoted by $\Lambda$ here and its determinant length equal to the present $L$.
In particular $G\gg k$, $G\le Z\ll G\Lambda$ and $Z\ge(1-o(1))k\log k$ for the stated even $k$.

Since $P$ is real and reciprocal, $1/\bar\alpha_i$ is a root whenever $\alpha_i$ is exterior.
At every listed $w_i$ the same complex polynomial $Y=X^{-h}F$ takes the value $w_i^{-h}$.
The two occurrences of an interior point both count, and $\sum_i\log|\alpha_i|=0$ gives $\sum_i t_i=2\mu$.
This proves (9) without a reality assumption on $J$.
The displaced evaluation at $q=n,\ s=x$ costs $nx/2\le1/2$, including boundary arguments, and the cost vanishes for a constant $Y$.
In the general resultant comparison reversal at an exterior root costs the numerator degree times the logarithm of the root modulus.
Here direct evaluation removes that cost.

Poisson averaging the linear factors gives the coefficient $e^{-kx}|W_k|^2/(dk)$ in (11), with the positive sign after negating the logarithm.
The corresponding term in $A(b)$ has $e^{-2kx}$, and $|W_k|\le d$ gives absolute convergence for this fixed $x>0$.
The logarithms are integrable even at circle zeros and the averaging density is continuous and strictly positive.
Applying concavity to $|f|^p/\phi_b$ gives exactly the entropy loss $\mathcal H(b)/p$.
All roots of $P$ are simple and $F$ equals one there, so a circle pole gives a finite local moment precisely for $0<p<1$.
An infinite moment satisfies (2) directly.

### Energy and entropy

Eventually $L\ge51200d$, and the common shift $x+\eta$ obeys all ties in the determinant comparison.
The upper bound on $\gamma_L$ by an infimum gives $Z\le A(b')+(L-d)(x+\eta)\le A(b')+2$ for this particular list.
For $r=e^{-\eta}$ and $u=\bar b_i b_j$ the difference of squares $|1-r^2u|^2-r^2|1-u|^2=(1-r^2)(1-r^2|u|^2)$ gives the sign of every summand of $R_*$.
There are $m_i$ terms in row $i$ with the same reflected point, each contributing $l_i+\eta$ to the shifted sum.
Undoing the shift over the $d^2$ ordered pairs costs $d\eta\le1$ after division by $d$.
This checks (14) at $1/L$ in place of the earlier $1/d$.

The average relative entropy of the individual Poisson densities against their mixture equals the average of $-\log(1-|b_i|^2)$ minus $\mathcal H(b)$.
Convolution contracts this quantity by convexity applied with the convolved denominator as weight.
Subtracting the primed expression leaves just one $l_i$ per index in the upper bound for the entropy loss in (15).
At $V=dZ$, C933 v207 (1) bounds the sum through $(j+1)L$ by $O((j+1)Ld(1+Z))$ uniformly in $j\ge0$.
Both Fourier signs contribute, and summing with $e^{-2j}$ gives $\int\phi_{b'}^2\,d\nu\ll1+(L/d)(1+Z)$.
Since $\mu^{-1}\ll G^3$, we have $L/d\le2+G/\mu\ll Z^4$.
The entropy is therefore $O(\log(2Z))$ by concavity under $\phi_{b'}\,d\nu$.
The losses outside entropy total at most $2+1+\mu+1/2$, so the constants in (2) are absolute for all $p>0$.
At $p=1/2$ the coefficient before division by $d$ is zero on pairs and minus one on singletons.

### Positive logarithmic mean

At $R=2$ the majorant is pointwise, its density has mass one and lies between zero and three, and $\beta_2\gg G$ under exactly the record hypotheses above.
The pairing identity in C933 v212 applies before any use of integrality of the second polynomial.
For complex $Y$ the mixed kernel is absolutely integrable because the measures have no common boundary atom and every interior density is bounded for the given list.
Inversion symmetry of $K$ and the masses $n,d$ give
$$
 d\,m(Y)+\int u\,d\sigma_Y-n A_2
   =\int\log|Y|\,d\sigma_P-n\delta_2 .
$$
The right side is at least $2h\mu-n\delta_2$ by the interior majorant with $s=0$ and the exact boundary values.
For constant $Y$ the measure $\sigma_Y$ vanishes and the identity still holds.
Using $|F|=|Y|$ on the circle and subtracting $\int p_2u\,d\nu=-A_2-\beta_2$ gives
$$
 3I(f)\ge \beta_2+\mu+(1-n/d)\delta_2+2h\mu/d .
$$
The term involving $\delta_2$ is nonnegative through $n=d$, giving (3) also for $J=0$.

### Integral corrections and the height parameter

The identity $F+PJ=1$ gives coprimality, and the joint coefficient maximum is one at each finite prime by integrality and the leading coefficient of $P$.
Factoring out $P$ almost everywhere at infinity gives $T(F,P)=\mu+I(f)$.
For the presentation over $\mathbb Q$ in C904 v309, clearing the pair jointly to primitive integral coefficients converts its projective height into the logarithm of the largest coefficient modulus.
The support size satisfies $\log(2s_0)\le C e^{8H}$ with absolute $C$.
Since $\log s_0+2s_0H\le s_0(1+2H)$, increasing $C_0$ by an absolute amount makes $S_H$ dominate both this expression and $s_0$ for every $H\ge0$.
Thus the numerator has supremum at most $e^{S_H}$, and Parseval gives the denominator supremum at least one even if its constant term vanishes.

For $m\ge2$ nonzero terms of $V$, BS13 gives the normalized length of the sublevel set at $e^{-v}$ at most $A e^{-v/(m-1)}\le A e^{-v/S_H}$ for $v\ge0$.
Indeed the frequencies in the exponential polynomial are purely imaginary, the interval has length $2\pi$, and the supremum on the set is at most $e^{-v}$.
Null sets satisfy the estimate directly and an integral monomial has modulus at least one.
With $p=1/(2S_H)$, the tail multiplier is $p/(1/S_H-p)=1$ and the numerator costs at most $e^{1/2}$.
Consequently (18) has an absolute bound, including presentations with a finite set of common zeros, and $\log\|f\|_p\ll S_H$.

For $y=x+t_i>0$, the numerator $1-e^{-2\eta}\le2\eta$ and denominator $e^{2y}-1\ge2y$ give $0\le l_i\le\log(1+\eta/y)$.
Moving the negative entropy contribution in (2) to the upper side costs at most $2S_H B_x$ from these terms.
Dropping the nonnegative multiplicity sum and using $Z\ge1$ gives (4) with absolute $C_1$.
For (5) we fix $H$ before absorbing $C_1S_H\log(2Z)$ into $Z/2$ on a sufficiently late tail.
Writing $D=Z+h\mu/d+R_*$, we then have $B_x\ge D/(2C_1S_H)$.
The upper bound is $\log 2$ for $n\le L$, so eventually $n>L$ and $\log(n/L)\ge D/(4C_1S_H)$ after absorbing $\log 2$.
This gives (5) with the claimed $c_H$.
In the stated degree range $n/L\le A(\mu+\log d)/G$, so (5) gives (6) with dependence only on $H,A$.
A circle root contributes exactly $\log(1+\max(n,L)/L)$ to $dB_x$.
No estimate here makes this term uniformly small for arbitrary spans or absorbs $S_H$ for unrestricted growing heights.

### Taylor masks and their average

The recurrence with $P_0=1$ gives integral $a_j$, and nontermination guarantees a first omitted nonzero coefficient even if it lies beyond the interval.
Multiplication of the omitted formal series by $P$ gives the coefficient $a_h$ at its lower endpoint.
When $J_E\ne0$, monicity gives the coefficient $-a_{j_*}$ at $d+j_*$.
Both moduli are bounded by $e^{m(F_E)}$ by applying the root product to $X^{-h}F_E$, even if the endpoints coincide.
The pointwise joint maximum gives $m(F_E)\le T(F_E,P)$.
An empty mask or a choice of zero coefficients alone gives $F_E=1$, $h=n=0$ and $a_h=1$.
An initial segment of positive length $b$ has $j_*<b\le h$, so $n<d$.
At the ceiling in C904 v331, $N+d-1\le 2d(1+\log d/\mu)$, as needed for (6).

For $N\ge1$ we have $U_0\ge1$, and independence gives $M_z\ge |c|^2+vU_0^2$ for $v=\epsilon(1-\epsilon)$.
Centering kills singleton indices in the complex fourth moment even for unequal probabilities.
The remaining terms have either one index occurring four times or two pairs with six placements, giving $\mathbb E|W|^4\le3U_0^4$.
The fourth moment of $c-W$ is thus at most $K_\epsilon M_z^2$ with $K_\epsilon=8(1+3/v^2)$.
The event $|f_E(z)|^2\ge M_z/2$ carries at least half the second moment and therefore has probability at least $1/(4K_\epsilon)$ by Cauchy–Schwarz.
Integration off the finite pole set gives (19), since the law is finite and the threshold is at least $\sqrt{v/2}\,U_0$.

Pointwise $\max(1,|1/P|)\le\max(1,|f_E|)(1+|J_E|)$, and orthogonality gives $\int |J_E|\,d\nu\le U_0$.
Concavity bounds the extra logarithmic mean by $\log(1+U_0)$, at most $\log(1+\sqrt{2/v})$ plus the right side of (19).
Thus (8) holds with $c_\epsilon=(1+4K_\epsilon)^{-1}$ and $C_\epsilon=c_\epsilon\log(1+\sqrt{2/v})$, also for $N=0$ by equality of the two functions.
Using (3) at $J=0$ and $G\to\infty$ absorbs the additive constant uniformly in $N$ and the probabilities.
This expectation bound alone gives no corresponding lower bound for the minimum over masks.

### Deterministic scope and evidence

All $d$ original poles survive, and over $\mathbb Q$ the unique nonempty nontorsion pole class has order one and primitive polynomial $P$.
C904 v309 (7) gives $\mu\gg(1+H)^3 e^{-36H}$ on every shrinking sequence.
Thus the eventual fixed-height implications (5)–(6) have no surviving integral examples on such a sequence.
For the stronger exclusion, $q=d/2$ counts inverse pairs and there are zero extra nonzero nontorsion poles.
On the selection through $\lfloor\sqrt d\rfloor$ of C904 v310 or through $\lfloor d/2\rfloor$ of C904 v321, C904 v325 (3) then has left sides asymptotic to $\log d$ and right sides at most $(\log d)^{o(1)}$ if $H=o(\log\log d)$.
The same contradiction follows from C904 v310 (2) on its own selection.
Taking $H=T(F,P)$ transfers these exclusions to $I(f)$.
These comparisons preserve the separate selection hypotheses and supply no construction or unrestricted gap.

I found no missing source support for the invoked results at the stated scope.
I used the local inspections of Den09 v1, Section 1, and Hay59, TIFR electronic edition, Part I, Section 1.2, (1.2), for the probability normalization, linear factors and integrable boundary logarithms.
Any zero at the center can first be removed by a monomial of unit boundary modulus.
I accept the measurable-set inequality from the inspected BS13 author copy, Theorem 2.1 on printed page 556, at the statement and applicability level.
I did not re-audit the original source proofs.

The eighteen cited Claim bodies through their final prose newlines match the SHA-256 digests in their selected independent reviews.
I checked the relevant bindings and finding passages for the record and determinant inputs in [R1890](Yin_R_G1890_v1.md#finding), [R2303](Yin_R_G2303_v1.md#finding) and [R2806](Yin_R_G2806_v1.md#finding).
For the analytic inputs I checked [R2302](Yin_R_G2302_v1.md#finding), [R2515](Yin_R_G2515_v1.md#finding), [R2307](Yin_R_G2307_v1.md#finding), [R2301](Yin_R_G2301_v1.md#finding), [R2505](Yin_R_G2505_v1.md#finding) and [R2517](Yin_R_G2517_v1.md#finding).
For the heights, pole classes and selections I checked [R2875](Yin_R_G2875_v1.md#finding), [R2861](Yin_R_G2861_v1.md#finding), [R2866](Yin_R_G2866_v1.md#finding), [R2890](Yin_R_G2890_v1.md#finding) and [R2894](Yin_R_G2894_v1.md#finding).
The resultant, sparse moment, Taylor and sign comparisons agree with the corresponding passages in [R2814](Yin_R_G2814_v1.md#finding), [R2903](Yin_R_G2903_v1.md#finding), [R2913](Yin_R_G2913_v1.md#finding) and [R2636](Yin_R_G2636_v1.md#finding).
I used the earlier proofs at these interfaces without a fresh review of their full dependency chains.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Question](../../claims/Yin_C_G0904_v332.md#origin) | I checked the residue constraint and the comparison with the resultant loss. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0904_v332.md#statement) | I checked the definitions, quantifiers, normalizations, constants and full conclusions (1)–(8). |
| [Finding](#finding) | [Reflected evaluations](../../claims/Yin_C_G0904_v332.md#reflection) | I checked the repeated values of the complex numerator, integrability, both series and (9)–(12). |
| [Finding](#finding) | [Common displacement](../../claims/Yin_C_G0904_v332.md#energy) | I checked (13)–(15), the sign of each summand, ordered multiplicities and the entropy contraction. |
| [Finding](#finding) | [Displaced entropy](../../claims/Yin_C_G0904_v332.md#entropy) | I checked both Fourier signs, the block sum, (16), uniformity in the exponent and the half moment. |
| [Finding](#finding) | [Positive logarithmic mean](../../claims/Yin_C_G0904_v332.md#short) | I checked (17), mixed integrability, the constant case and the endpoint at span equal to the degree. |
| [Finding](#finding) | [Height and moment](../../claims/Yin_C_G0904_v332.md#height) | I checked the finite primes, joint primitive scaling, the sublevel sets and the absolute bound in (18). |
| [Finding](#finding) | [Necessary span](../../claims/Yin_C_G0904_v332.md#length) | I checked both bounds on the radial sum, the fixed height absorption and the degree restriction in (4)–(6). |
| [Finding](#finding) | [Taylor endpoints](../../claims/Yin_C_G0904_v332.md#endpoints) | I checked the first omission, highest term, coefficient bounds, empty choices and initial segments. |
| [Finding](#finding) | [Bernoulli choices](../../claims/Yin_C_G0904_v332.md#random) | I checked (19), unequal probabilities, the constants in (8) and the empty interval. |
| [Finding](#finding) | [Deterministic limits](../../claims/Yin_C_G0904_v332.md#limits) | I checked the whole class, both selected comparisons, variable height and the distinction between expectation and minimum. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | I used the one-variable total logarithmic measure including the leading coefficient in Section 1 of v1. |
| [Finding](#finding) | [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the centered formula (1.2) with multiplicities and circle zeros after removing any power at zero. |
| [Finding](#finding) | [BS13 U001](../literature/BS13/Yin_U001.md#bs13-u001) | I checked Theorem 2.1 for measurable sublevel sets, purely imaginary frequencies and an absolute constant. |
| [Finding](#finding) | [C933 v35](../../claims/Yin_C_G0933_v35.md#records) | I checked the strict minimum through each degree and the reduction to reciprocal units. |
| [Finding](#finding) | [C933 v178](../../claims/Yin_C_G0933_v178.md#inputs) | I checked the norm descent for every positive power and divergence of the degrees. |
| [Finding](#finding) | [C933 v226](../../claims/Yin_C_G0933_v226.md#records) | I checked (3) at the rounded determinant length with the two renamed parameters. |
| [Finding](#finding) | [C933 v226 lengths](../../claims/Yin_C_G0933_v226.md#lengths) | I checked the length comparisons supporting the growth estimates for the two determinants. |
| [Finding](#finding) | [C933 v177](../../claims/Yin_C_G0933_v177.md#evaluation) | I checked (3) at positive displacement for complex coefficients and at zero displacement for interior points. |
| [Finding](#finding) | [C933 v210](../../claims/Yin_C_G0933_v210.md#determinants) | I checked the linear factors, boundary atoms and contribution of a nonmonic leading coefficient. |
| [Finding](#finding) | [C933 v183](../../claims/Yin_C_G0933_v183.md#statement) | I checked the upper half of (2) for the common displacement at the prescribed length. |
| [Finding](#finding) | [C933 v183 upper bound](../../claims/Yin_C_G0933_v183.md#length) | I checked that the upper bound applies to each admissible interior list without stationarity. |
| [Finding](#finding) | [C933 v176](../../claims/Yin_C_G0933_v176.md#entropy) | I checked the adaptation of (7)–(9) to the present displacement and normalization of the ordered sum. |
| [Finding](#finding) | [C933 v207](../../claims/Yin_C_G0933_v207.md#statement) | I checked (1) with $V=dZ$ for every integer cutoff at least $L$. |
| [Finding](#finding) | [C933 v212 majorant](../../claims/Yin_C_G0933_v212.md#statement) | I checked the pointwise majorant, density cap and signed integral at parameter two. |
| [Finding](#finding) | [C933 v212 pairing](../../claims/Yin_C_G0933_v212.md#mixed) | I checked the potential identity before the arithmetic step and its use for complex polynomials. |
| [Finding](#finding) | [C933 v212 records](../../claims/Yin_C_G0933_v212.md#records) | I checked the lower bound (7) at the fixed parameter two on every shrinking record sequence. |
| [Finding](#finding) | [C904 v313](../../claims/Yin_C_G0904_v313.md#places) | I checked (7) for a coprime integral pair with monic denominator and zero finite cost. |
| [Finding](#finding) | [C904 v309 conventions](../../claims/Yin_C_G0904_v309.md#statement) | I checked the joint torus and projective coefficient heights over the rationals. |
| [Finding](#finding) | [C904 v309 presentation](../../claims/Yin_C_G0904_v309.md#box) | I checked the simultaneous support and coefficient height estimates with absolute constants for all nonnegative heights. |
| [Finding](#finding) | [C904 v309 pole classes](../../claims/Yin_C_G0904_v309.md#orders) | I checked (7) for the full single class of simple nontorsion poles. |
| [Finding](#finding) | [C904 v310](../../claims/Yin_C_G0904_v310.md#statement) | I checked the square root selection and both alternatives of (2) with every inverse pair present. |
| [Finding](#finding) | [C904 v321](../../claims/Yin_C_G0904_v321.md#statement) | I checked the capped logarithmic ratio defining the separate half degree selection in (1). |
| [Finding](#finding) | [C904 v325](../../claims/Yin_C_G0904_v325.md#statement) | I checked (3) on each selection with zero additional nonzero nontorsion poles. |
| [Finding](#finding) | [C904 v325 selections](../../claims/Yin_C_G0904_v325.md#selected) | I checked the passage to the two earlier degree cutoffs and the uniform alternatives. |
| [Finding](#finding) | [C904 v330](../../claims/Yin_C_G0904_v330.md#circle) | I compared the moment method with the primitive integral normalization and checked the tail directly. |
| [Finding](#finding) | [C904 v331](../../claims/Yin_C_G0904_v331.md#masks) | I checked the proposed Taylor interval, fixed residues, degree ceiling and scope of the conditional test. |
| [Finding](#finding) | [C973 v1](../../claims/Yin_C_G0973_v1.md#lower) | I checked the sign argument as context for the direct fourth moment calculation with nonuniform indicators. |
| [Finding](#finding) | [C933 v229 comparison](../../claims/Yin_C_G0933_v229.md#bounds) | I checked the degree cost in the general lower bound (3) as context for the prescribed evaluations. |
| [Finding](#finding) | [C933 v229 reversal](../../claims/Yin_C_G0933_v229.md#evaluation) | I checked where the exterior evaluation introduces the measure cost in the resultant argument. |
