---
author: Yin
---

# Independent review of Frobenius differences and sampling on the roots of minus one

## Finding

I found no mathematical gap in the [statement and complete argument of C1028 v13](../../claims/Yin_C_G1028_v13.md#statement) at the input scopes below.
Estimate (2) holds for every lift in (1).
The transfer (4) and the degree bound (5) use (3), with the small measure and power degree assumptions also required for (5).
Both examples establish divergence for the specified truncation at a fixed positive measure.
This is an intermediate proof review and makes no Task decision.

I completed the review at 2027-01-01T13:32 UTC for Sheng Yin, the human author of this record.
I worked as a delegated Codex reviewer in a fresh isolated context and took no part in developing or repairing the proof.
I received the fixed input, objective, assignment and startup facts without development dialogue or author defenses.
I first formed my findings from the candidate and the relevant mathematical passages of its cited Claims with assessment histories and selectors withheld.
I then compared the applicable decisions, review evidence and local source inspections.
I checked the entire working file at SHA-256 `B771DF5360821CA6A91F4089CE7D2018F06DF49E3032783D86D91D33FD851971`.

### Periods, integrality and the two sets of poles

I used natural logarithms and probability arclength throughout.
After removing zeros at zero, Jensen's formula adds the interior corrections to the logarithm of the constant coefficient and gives the root sum including the logarithm of the absolute leading coefficient.
Circle zeros contribute integrable logarithms and zero radial correction.
This also gives the mean of the logarithm of a rational modulus by taking the difference for the two polynomials.

The units occur in inverse pairs, so $t_{-j}=t_j$ and the traces are rational algebraic integers.
In $d-XP'/P$ each root contributes $1/(1-X/\alpha)$, giving the asserted series by inversion.
All reduced roots are nonzero and their multiplicities lie in $[1,d]$, so the Vandermonde system on the distinct roots detects every order.
It proves the criterion for any period, even when $p\mid n$.
The least period is prime to $p$ because each reduced root has order prime to $p$.
Frobenius fixes the reduced traces for negative indices as well.
Summing at zero gives $(1-X^n)\bar F=\bar E$, whence $\bar B_E=X^{-n}(1-X^{2n})(\bar F-g)=B$.
The support of $B_E$ lies in $[-n,n]$, and $Q_E+B_E=B_E(X^p)$ has the requisite integral factor.
Since $1<\sqrt{\log p}<\log p$, one has $n\le M<N/2$ even after taking the floor.

The reduction of $Dpf$ vanishes coefficientwise because both denominators survive reduction and (1) holds in the Laurent ring.
This proves integrality of $Df$.
Every root of $P$ is simple and nontorsion.
A common root with $P(X^p)$ would imply $P\mid P(X^p)$ and a finite forward orbit under powering, impossible for a nontorsion unit.
The residue $-\alpha$ of $G$ gives $\alpha V_n(\alpha)/p$ for $f$ at $\alpha$.
At $\beta^p=\alpha$ division by $p\beta^{p-1}$ in the substitution gives $-\beta V_n(\alpha)/p^2$.
Neither residue vanishes since $\alpha^{2n}\ne1$.

The pair $(Df,D)$ has finite maximum one at every prime because $D$ is monic.
Factoring $|D|$ from the circle maximum away from its finitely many zeros gives height $m(D)+I(f)=2\mu+I(f)$ by invariance under powering.
Over $\mathbb Q$ the embedding condition of C904 v309 (7) holds automatically.
The entire polynomial of nonzero nontorsion poles of order one is the primitive monic $D$, including all preimages whether or not $P(X^p)$ is irreducible.
Any pole at zero is irrelevant in the Laurent ring.
Selecting this entire class gives exactly the second inequality in (2).

### Uniform positive moments

The reversal identity gives $\Re(zP'(z)/P(z))=g$ at regular circle points.
For $|\gamma|\le1$ the term $z/(z-\gamma)$ is the conjugate of $1/(1-\bar\gamma z)$ there.
For $|\gamma|>1$ it equals $1-1/(1-z/\gamma)$.
Thus the sign change from C992 v1 gives $\Im G=g\Im K$ and $|G|=g|\Im K|$.
This calculation uses no restriction on the modulus of the representatives in that Claim.
The real parts of the kernels are positive in the disk and nonnegative on the regular boundary.
Applying Jensen separately to the reduced numerator and denominator of $1+K/t$ gives mean log modulus $\log(1+1/t)$ since both are zero-free inside and $K(0)=1$.
The lower bound $\tfrac12\log 2$ on the event $|K|\ge t$ and nonnegativity elsewhere give probability at most $2/(t\log 2)$ for $t\ge1$.
Integration bounds the half moment by $1+2/\log 2$.
Since $|V_n|g/p\le 2g/p<1$, this controls both half moments and both positive logarithms independently of $n$.
The three summands in $f$ cost at most $\log 3$ in addition to their positive logarithms, and $2\mu\le2$ gives $H\le h+C_1$.

The common support in C904 v309 has size $s_0$ with $\log(2s_0)\ll e^{8H}$ at this same height.
Scaling the two rational coefficient lists together to a primitive integral vector makes the joint log maximum at most $2s_0H$.
An absolute $C_2$ suffices for $S=\exp(C_2e^{8H})$ since $\log(1+H)\ll e^{8H}$.
Consequently $\|U\|_\infty\le s_0 e^{2s_0H}\le e^S$ and a nonzero Fourier coefficient gives $\|W\|_\infty\ge1$.

For $m\ge2$ nonzero terms of $W$, BS13 gives $1\le(C/\lambda)^{m-1}e^{-v}$ whenever the sublevel set has positive relative length $\lambda$.
The frequency factor is one for purely imaginary exponents, with no bound needed on their size.
Hence $\lambda\le C e^{-v/(m-1)}\le C e^{-v/S}$.
A single term has modulus at least one.
For $\eta=1/(2S)$ the excess integral above one for $|W|^{-\eta}$ is at most $C\eta/(1/S-\eta)=C$.
The numerator contributes at most $e^{1/2}$, and common zeros form a null set.
Under (4), $C_2e^{8H}\le(\log\log d)/16$ for the stated choice of $C_*$.
Eventually $\log(2S)\le(\log\log p)/8$ uniformly for $p>d$, so $\rho\le\eta\le1/2$.
Subadditivity of the power $\rho$ and the bounds for the three summands of $Q/p$ prove (7) with an absolute constant.

### Sampling at a varying exponent

For $0<s\le1$ Jensen and convexity give the circle and disk mean inequalities with constant one, including zero centers by nonnegativity.
The disk automorphism with $a=r/R_0<1$ has no pole on the closed disk.
Averaging its boundary values over the outer rotation gives the mean at $R_0$, proving radial monotonicity.
The reversed polynomial $z^{2m}D_0(1/z)$ is regular at zero for every degree at most $2m$.
Its inward bound gives the outward factor $r^{2ms}\le e^2$ up to $1+1/m$.
This argument includes the zero polynomial and degrees strictly below $2m$.

For a fixed $u$, choose any admissible circle point if one exists.
All the others have chord distance at most $2/m$ from it and hence lie in an arc of angular length at most $2\pi/m$.
The arc has circle mass at most $1/m$ and contains at most two of the $m$ equally spaced samples, including ties.
This also covers $m=1$.
The area mean on the disk of radius $1/(4m)$ about a maximizer costs $16m^2/\pi$.
The enlarged annulus has area $4\pi/m$, and its integral is at most that area times $e^2\int |D_0|^s\,d\nu$ by the radial bounds.
Integrating the disk inequality therefore gives constants $64e^2$ for the continuous maximal term and $128e^2$ for the samples in (8).
Neither depends on $s$, $m$ or the coefficients.

For (9) the degree bound is $2M$ after the shift by $X^M$, and the sample count is $N$.
Eventually $4\pi M/N\le1$ since $M/N\le e^{-\sqrt{\log p}}$.
The segment to the nearest sample then stays within $1/(4M)$ of the starting point.
Extracting the first Fourier coefficient on radius $1/(4M)$ along the segment bounds the derivative by $4M D_M^*(z)$.
For two values $x,y$ one has $\Psi_s(x)\le\Psi_s(y)+|x-y|^s$ by subadditivity.
Each sample receives mass $1/N$ and $(4\pi)^s\le4\pi$, so the continuous bound above permits $C_3=256\pi e^2$ in (9).

### Transfer and arithmetic normalization

At the complex grid (3) gives $A=-Q$ exactly.
The separate upper estimate for $Q$ uses degree at most $2N$ after the shift by $X^N$.
For $J=X^NQ/p+y$ the normalized log product on the grid contributes its log leading modulus once and $N^{-1}\log|1+\alpha^N|$ per root.
The excess over $m(J)$ is at most $(\deg J/N)\log 2\le2\log 2$, allowing degree drops, constants and a grid zero with value $-\infty$.
One phase at most makes $J$ identically zero.
Subtracting the log modulus from a finite common upper bound permits the exchange of means, and Jensen in $y$ gives $\log^+|Q/p|$ even at a zero of $Q$.
This verifies the upper comparison directly without requiring the nonvanishing hypothesis of the two-sided statement in C147 v202.

Apply (8) with $m=N$ and exponent $\rho$ to this shifted $Q/p$ without the phase.
By (7) the grid mean of $\Psi_\rho$ is bounded absolutely.
For $t\ge0$ each term of degree at least two in $e^{st}$ is bounded by $(s/\rho)^2$ times the corresponding term in $e^{\rho t}$.
With $s=(\log p)^{-1/3}$ and $\delta=C_3(M/N)^s$, (9) and (10) thus give
$$
 I(A/p)\le \frac{h+2\log 2+O(s/\rho^2)+\delta/s}{1-\delta}.
$$
Here $\delta\le C_3 e^{-(\log p)^{1/6}}=o(s)$ and $s/\rho^2=(\log p)^{-1/12}$.
The hypothesis on $h$ gives $sh=o(1)$ uniformly for $p>d$, so the denominator contributes only $o(1)$ beyond the stated main terms.
This proves (4) with no upper bound on the period, prime or coefficient sizes.

Modulo $p$, the factor $1+X^N$ divides $B(X^p)$, so it divides $\bar A-B$ in the Laurent ring.
The shifted difference has degree at most $2M<N$ and vanishes in the polynomial quotient since $X$ is a unit there.
Thus $\bar A=B$ coefficientwise despite inseparability.
With $E'=X^n(A+gV_n)$ and $C=1-X^{2n}=X^n V_n$ this gives $PE'\equiv CR\pmod p$.
The factorization of $X^{2n}-1$ makes $C$ an allowed signed cyclotomic product and $E'$ is integral Laurent.
Since $m(V_n)=0$, one has $I(1/V_n)=I(V_n)\le\log 2$.
Bounding the modulus of $A/(pV_n)+g/p$ by $(1+g/p)\max(1,|A/p|)\max(1,|1/V_n|)$ gives $I(E'/(pC))\le I(A/p)+\log 3$.
C1028 v7 (1) allows this span and every prime above the degree.
Its lower bound combined with (4) gives (5) in the small range of $h$.
Above that range the threshold gives (5) directly, and $h\ge0$ covers bounded degrees after enlarging the constant.

### Centering and the two examples

The endpoints of $B_E$ have coefficient $g=d/2<p/2$, and the central coefficient $d$ cancels in $Q_E$.
At negative interior exponents $j$ the coefficient comes from $E_{n+j}$, which represents $t_j$ by periodicity.
Thus at each nonzero interior multiple of $p$ the two centered representatives agree by Frobenius.
All other nonzero coefficients away from $\pm n$ already lie in the centered interval.
If $p\nmid n$ the coefficients at $\pm n$ are $-g$.
If $p\mid n$ they are $[d]_p-g$, equal to $g$ for $2d<p$ and $g-p$ for $2d>p$.
Oddness of $p$ excludes equality and half-integer ties.
In the latter case adding $p$ at both endpoints and subtracting it at both endpoints of the correction preserves the integral divisibility and the required supports.

The half-open interval for $r_N$ gives $N$ consecutive exponents for either parity of $N$.
When $N$ is even only the positive endpoint is included.
The quotient has this basis over $\mathbb Z$ and after reduction, so $r_N(-Q)$ reduces to $B$ and cutting retains that reduction.
In the quartic test the smaller trace root lies in $(-2,2)$, where the quadratic discriminant is negative.
This excludes a square in the real quadratic trace field and proves degree four.
The larger trace root is between $2$ and $5/2$, putting the exterior root strictly between one and two.
Thus the measure is fixed in $(0,\log 2)$.
The fifth power permutes the trace roots, so the twenty-fifth power fixes each trace root and permutes the roots above it.
Squaring this last permutation gives the identity, hence period $625-1=624$.
Along the chosen multiples, $E_0-[t_0]_5=5$, and the geometric sum identity bounds $I(E)$ uniformly because $I(1/(1-X^{624}))\le\log 2$.
This bounds the starting cost by (6) and gives $r_N(-Q_0)=B_E$.

Here $M/n\to\kappa\in(1,2)$, so in the first example $u\to\infty$ and the added block lies strictly between $n$ and $5n/2$.
Its peak at $M$ survives the cut with coefficient $-5u$ in the remainder.
In the second example $k/n\to\kappa/5$ and $u/n\to1/20$, so $k-u+1>0$, $5k>n$ and $k+u-1<n/2$ eventually.
The support of $X^n Z$ lies in the two-period block and the substituted exponents remain strictly inside the representative interval.
Since $5k\le M<5(k+1)$, the last surviving term of $-5Z(X^5)$ is at $5k$, beyond $B_E$ and $5Z$, again with coefficient $-5u$.
The nonzero $Z$ has span below $n$, excluding divisibility by $1+X^n$ and hence equality of the two integral lists.
Their reductions agree.
In both examples $I(D_u)\le2\log 2$ bounds the perturbation after division by five.
After that division the cut has leading coefficient of modulus $u$ up to a monomial shift, so its positive log integral is at least its measure and hence at least $\log u$.
Undoing the perturbation costs a bounded amount and restores (3).

### Shrinking records and evidence limits

At total measure at most $\log 2$ each degree $j$ gives coefficient bounds $2\binom ji$ including the leading coefficient.
Finiteness at bounded degree forces $d\to\infty$ on shrinking strict records.
A zero root or a proper factorization would yield a lower-degree competitor of positive measure at most $\mu$.
Below the strict Smy71 threshold the monic irreducible minimizer is reciprocal with constant coefficient one.
The coefficient lemma's constant endpoint is outside its use in that proof.
Inversion has no fixed root, giving even degree.
If $L_0=\mathbb Q(\alpha^j)$ were proper in $K_0=\mathbb Q(\alpha)$, all extensions of a given embedding of $L_0$ would have equal modulus on $\alpha$.
Adding their positive logarithms therefore gives the positive logarithm for the norm $\gamma=N_{K_0/L_0}\alpha$.
Hence $\mu=[L_0:\mathbb Q(\gamma)]m(P_\gamma)$ for its monic minimal polynomial, contradicting strict decrease even at equality.
This gives every power degree on the same tail.

Taking logarithms in (2) and discarding $-3\log(1+H)\le0$ gives $\log(1/\mu)\le36h+O(1)$.
Subtracting $pJ$ as in the final paragraph preserves (1) and raises the cost by at most $I(J)+\log 2$.
Thus (5) gives the claimed exclusion whenever such an adjustment is available.
The examples leave that existence question on shrinking records open.

I found the local source evidence adequate for these uses.
Den09 supplies the normalization and Hay59 (1.2) supplies the centered Jensen formula including boundary zeros.
Bel17 supplies the integral cyclotomic factorization.
I accepted the Turán–Nazarov inequality at the statement and applicability depth of BS13, Theorem 2.1, p. 556.
I checked the selected decisions and relevant bindings for the ten cited Claim versions.
Their mathematical texts through the last prose line with one final LF reproduce the recorded review digests except for C147 v202.
I could not match the working digest in R1478 and used the direct upper grid calculation above.
The one-variable order and presentation inputs in R2861 use the common shifts and order comparison independently of the bounded length theorem for C904 v309 (3).

I used C1028 v7 (1) with the evidence limits in its source section and R3314 and R3315.
Both uses of ND26, Hexagon 2612.05226v1, Theorem 2.1 retain the field discriminant term inside the factor $r^{32^{18}}$.
The recorded covering substitute suffices without the sharper attribution on p. 7.
The two Witt steps depend on the transcribed range and chain at Ser26 commit `6b1a33c1a32933e35fb9584b09ac00f74f4eea16`, the reported build and external checks, fidelity of the export, correspondence to that release and the checkers' trusted foundations.
Both declarations are intermediate results outside the direct challenge targets.
J218 traces references without type checking.
Vou96 Corollary 2 remains a statement-level degree bound for individual nonzero nontorsion points of degree at least two.
R3296 checked the needed analytic denominator and entropy arguments of C147 v199 directly, with the older R1473 digest still unmatched.
I checked the cited local evidence at these interfaces and did not reread the external originals, reprove the transitive inputs, rebuild the formalization or replay kernel checks.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Construction](../../claims/Yin_C_G1028_v13.md#origin) | I checked why the substitution can cancel traces and where the short correction is sought. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G1028_v13.md#statement) | I checked the quantifiers, normalizations, supports, (1)–(6) and both truncation assertions. |
| [Finding](#finding) | [Periods](../../claims/Yin_C_G1028_v13.md#period) | I checked the series identity and divisibility for all multiples of the least period. |
| [Finding](#finding) | [Poles](../../claims/Yin_C_G1028_v13.md#poles) | I checked integrality, both residues, disjointness and the full pole class in (2). |
| [Finding](#finding) | [Positive moments](../../claims/Yin_C_G1028_v13.md#moment) | I checked the boundary tail, sparse denominator, scaling and the absolute constants in (2) and (7). |
| [Finding](#finding) | [Sampling](../../claims/Yin_C_G1028_v13.md#sampling) | I checked the disk and annulus bounds, the two degree scales and the uniform constants in (8) and (9). |
| [Finding](#finding) | [Transfer](../../claims/Yin_C_G1028_v13.md#transfer) | I checked the phase average, the uniform error, recovery in the Laurent quotient and the application of v7. |
| [Finding](#finding) | [Centering](../../claims/Yin_C_G1028_v13.md#center) | I checked negative exponents, the cancellation at zero and both endpoint choices. |
| [Finding](#finding) | [Truncation](../../claims/Yin_C_G1028_v13.md#cut) | I checked the representative, period, support bounds, two integral lists and both divergent costs. |
| [Finding](#finding) | [Scope](../../claims/Yin_C_G1028_v13.md#limits) | I checked the record hypotheses, asymptotic exclusions and the conditional adjustment. |
| [Finding](#finding) | [C992 v27](../../claims/Yin_C_G0992_v27.md#grid) | I used the bilateral trace expansion at zero. |
| [Finding](#finding) | [C992 v10](../../claims/Yin_C_G0992_v10.md#period) | I used the Vandermonde criterion on visible roots for the least period. |
| [Finding](#finding) | [C904 v284](../../claims/Yin_C_G0904_v284.md#statement) | I checked the finite and infinite maxima for the given pair in (1). |
| [Finding](#finding) | [C904 v309 heights](../../claims/Yin_C_G0904_v309.md#statement) | I checked the rational coefficient field and the joint projective normalization. |
| [Finding](#finding) | [C904 v309 (7)](../../claims/Yin_C_G0904_v309.md#orders) | I checked the invariant multiplicities and the selection of every simple pole. |
| [Finding](#finding) | [C904 v309 presentation](../../claims/Yin_C_G0904_v309.md#box) | I checked the common support size and joint coefficient height for the quotient. |
| [Finding](#finding) | [C904 v309 order comparison](../../claims/Yin_C_G0904_v309.md#minima) | I checked how common factors cancel in the signed orders. |
| [Finding](#finding) | [C904 v309 quantitative bound](../../claims/Yin_C_G0904_v309.md#shortening) | I checked the order selection and the exponent 36 in the bound. |
| [Finding](#finding) | [C992 v1](../../claims/Yin_C_G0992_v1.md#circle) | I checked the reflected roots and the sign of the imaginary part before (10). |
| [Finding](#finding) | [C904 v332](../../claims/Yin_C_G0904_v332.md#height) | I checked the primitive scaling and the sublevel integral used in (18). |
| [Finding](#finding) | [C147 v202](../../claims/Yin_C_G0147_v202.md#grid) | I verified the upper half of (1) directly at degree at most twice the grid size. |
| [Finding](#finding) | [C1028 v7 (1)](../../claims/Yin_C_G1028_v7.md#statement) | I checked the signed denominator, integral numerator, prime, power degrees and absolute lower bound. |
| [Finding](#finding) | [C1028 v7 threshold](../../claims/Yin_C_G1028_v7.md#scale) | I checked that the positive measure cutoff is absolute. |
| [Finding](#finding) | [C1028 v7 (2)](../../claims/Yin_C_G1028_v7.md#excess) | I compared the place weights and the discriminant term with the cited source estimate. |
| [Finding](#finding) | [C1028 v7 conclusion](../../claims/Yin_C_G1028_v7.md#second) | I checked the scope of the final contradiction giving an absolute additive constant. |
| [Finding](#finding) | [C1028 v7 evidence](../../claims/Yin_C_G1028_v7.md#sources) | I checked the inherited limits of both Witt steps, the compression inputs and the record application. |
| [Finding](#finding) | [C933 v35 (9)](../../claims/Yin_C_G0933_v35.md#records) | I checked strict decrease among all integer competitors and the norm descent. |
| [Finding](#finding) | [C1028 v1](../../claims/Yin_C_G1028_v1.md#support) | I checked the reduction of shrinking monic strict records to the required polynomial hypotheses. |
| [Finding](#finding) | [Den09 normalization](../literature/Den09/Yin_U001.md#mahler-measure) | I used natural logarithms and Haar probability in arXiv 0905.0604v1, §1, pp. 1–2. |
| [Finding](#finding) | [Den09 root formula](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the deduction retaining the leading coefficient and multiplicities. |
| [Finding](#finding) | [Hay59](../literature/Hay59/Yin_U001.md#hay59-u001) | I used the TIFR electronic edition, Part I, §1.2, (1.2), pp. 3–4, including boundary zeros. |
| [Finding](#finding) | [BS13](../literature/BS13/Yin_U001.md#bs13-u001) | I checked Theorem 2.1 in the author-hosted journal edition for purely imaginary frequencies and positive measurable relative length. |
| [Finding](#finding) | [Bel17](../literature/Bel17/Yin_U001.md#bel17-u001) | I used the factorization and Theorem 7 on p. 6 of the notes dated 12 April 2017 for order twice the period. |
| [Finding](#finding) | [Smy71](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | I checked the strict multiplicative threshold on printed p. 169 for the monic minimizer. |
| [Finding](#finding) | [Smy71 endpoint](../literature/Smy71/Yin_U001.md#smy71-coefficient-lemma) | I retained the separate constant case of the coefficient lemma. |
| [Finding](#finding) | [ND26 (2.1)](../literature/ND26/Yin_U001.md#nd26-u001) | I checked the normalization and field dependence in the recorded asymmetric estimate. |
| [Finding](#finding) | [ND26 Witt input](../literature/ND26/Yin_U001.md#witt) | I checked the scope of the two steps in Lemma 2.3. |
| [Finding](#finding) | [ND26 conclusion](../literature/ND26/Yin_U001.md#conclusion) | I checked the acceptance limits for §2 of the cited v1 edition. |
| [Finding](#finding) | [Ser26 range](../literature/Ser26/Yin_U001.md#parameters) | I checked the height threshold for the recorded specialization. |
| [Finding](#finding) | [Ser26 chain](../literature/Ser26/Yin_U001.md#chain) | I checked that a common chain precedes the tests in the transcription. |
| [Finding](#finding) | [Ser26 evidence](../literature/Ser26/Yin_U001.md#verification) | I retained the limits of the reported external checks and reference traversal. |
| [Finding](#finding) | [Vou96](../literature/Vou96/Yin_U001.md#height) | I checked the degree and height convention of Corollary 2 on p. 4 at statement depth. |
| [Finding](#finding) | [R2861](Yin_R_G2861_v1.md#finding) | I checked the coverage of the presentation and quantitative pole bound in C904 v309. |
| [Finding](#finding) | [R1478](Yin_R_G1478_v1.md#finding) | I compared the upper grid estimate and recorded the unmatched digest. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | I checked the norm calculation for powers of a strict record. |
| [Finding](#finding) | [R3314](Yin_R_G3314_v1.md#finding) | I checked the coverage of v7 (1), the covering substitute and the external verification assumptions. |
| [Finding](#finding) | [R3315](Yin_R_G3315_v1.md#finding) | I checked the coverage of the signed cost, record application and source limits. |
| [Finding](#finding) | [R3296](Yin_R_G3296_v1.md#evidence-and-limits) | I checked the scope of the direct checks of C147 v199 and the qualification on R1473. |
