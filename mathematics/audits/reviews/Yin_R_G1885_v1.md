---
author: Yin
---

# Independent review of the Fourier orders, least periods and dyadic test in C345 v941

<a id="finding"></a>
## Finding on the whole argument

At 2026-12-15T13:47 UTC I found the full [statement of v941](../../claims/Yin_C_G0345_v941.md#statement) and its proof supported.
This includes the joint bound (3) for every indicated limit, the sharp classification for the Fourier inequality alone, the uniform conclusion (2) and the separate fixed-degree assertion (4).
I found no blocking mathematical defect or unresolved source premise.

Yin is the human record author.
I worked as a separate Codex reviewer outside proof development and repair, with no collaborator dialogue or proposer defense.
I received the fixed path and digest, review questions, Task context and notice that the predecessors had been reviewed.
Before inspecting v941 I verified the 32,737-byte working file against SHA-256 `366ED65F5C1AABBB927A2AA9EA7E775F4F3DD34D5B715FD93572CE2938A5B9ED`.
This finding covers that text before any decision append.
I read the applicable rules and Task materials, then checked the candidate, the necessary mathematical texts of v938–v940, the determinant comparison in v421 and the direct source records.
I formed my first findings before reading the predecessor assessment decisions and earlier project review conclusions.
I then compared the selected independent findings and their bindings, checked the remaining source evidence and cross-checked the finite examples.
No project erratum file was present.

### Exact inputs and limits

In v938, v939 and v940 respectively, the first 25,976, 18,612 and 19,145 bytes match the SHA-256 digests in R1881, R1882 and R1883.
In each case this prefix ends at the newline after the mathematical text, before the blank line and assessment history.
I used these reviews at the following scopes after checking the interfaces directly.
The description of these inputs as candidates in v941 predates their separate decisions.

For the same signs and \(H\), the reflected power recurrence gives monic integral transforms in positive degree, and \(R(0)=1+2^{2d}+B(-1)+B(-2)>0\).
Thus division gives the monic integral \(U\) of degree \(d\) with \(U(0)=1\).
In \(A(s)U(X(s))\) only \(s^{-d}BL\) contributes negative powers.
Replacing \(p_{d-j}s^{-j}\) by \(2^{-j}p_{d-j}s^j\) preserves the reflected sum, giving (1) with its stated sign.
The invariant expansion determines the positive powers and half the constant uniquely.
This reconstruction needs no root restriction for the separate test (4).

For shrinking inputs the strict circle comparison for \(A\), the imaginary-axis crossings for \(H\) and its endpoint signs exhaust the degrees of both transforms.
The quotient has simple roots and its two exceptional roots approach the respective endpoints by the error \(2/(3d-2)\) in v938 (2).
In the limiting law the product of the roots is one and their nonzero integral discriminant gives the lower energy bound after taking the degree limit at fixed truncation.
The paired logarithmic means give the reference potential, including boundary zeros, and the damped cosine squares give uniqueness by integrability and polynomial density.
On compact subsets of \(|s|<r\) the factors \(s^2+(3-u)s+2\) stay separated from zero for all sufficiently late inputs, including the approaching exceptional roots.
This gives the two-sided logarithmic limit v938 (5) at all the finitely many unit roots used here.
On a fixed angular interval with \(a<x<1/4\) the limiting \(U\)-density is \((x+1)/(2\pi x)>5/(2\pi)\), while the \(R\)-count has density \(2/\pi\) after division by \(d\).
Between consecutive \(U\)-roots without an intervening \(R\)-root the first crossing inequality forces a sign change of \(V\).
Losing at most one gap per \(R\)-root and one at the ends gives the positive lower limit in v938 (6).

For the upper bound on the closed disk, v940 (6) first fixes an exterior radius \(r<t<2\), uses reflection and the maximum principle for the quotients by \((2+s)^d\), and only then lets \(t\downarrow r\).
After conjugating the reflected evaluation of the real polynomial \(H\), the interior root ratios are bounded by \(r/t\) and both exceptional factors are bounded at this fixed radius.
The resulting bound and antisymmetry give v940 (7) near \(-r\).
In v940 the saving propagated from there controls the negative coefficients, and the small circle for \(H\) controls the positive coefficients through the reconstruction, including \(p_d=H(0)\).
This supplies the whole outer interval \([-\delta,\delta]\) required for the centered application of v939 with inner interval \([-\delta/2,\delta/2]\).
The positive-offset application in v939 alone does not give that saving.
The degree, compact nonvanishing and potential conditions hold for this \(L\).
The two contour displacements have positive margins, the Gaussian estimate passes to smooth tests by summable Fourier bounds, and continuation across the common arc determines a two-sided limit from its past.
Compactness and reversal give a permutation of finitely many blocks, and consecutive overlapping blocks propagate one translate throughout the inner interval.
This is the only use of v939, through v940's uniform assertion.

For a prescribed central period, v940 (2) instead uses the two separate Laurent parts.
The correction at the cutoff has support in \([-k,k]\), so interpolation at \(2k+1\) fixed points on the decaying arc controls its varying coefficients.
The normalized end polynomials have nonzero constant terms and subsequential limits by bounded integral coefficients, giving equality of rates on the open ranges of radii.
Strict propagation below the upper stationary radius excludes a larger upper rate.
At equal rates the full reflected difference still gives the lower-radius contradiction when \(\lambda>\lambda_*\).
At \(\lambda=\lambda_*\) that annulus collapses, and at \(\nu=1\) a fixed small positive radius suffices.
I retain R1883's qualification that adding finitely many powers of the opposite sign preserves the stated projection rates on compact annuli away from zero.
No such bound on an unbounded radial range is needed here.

### The two ends and the individual values of the quotient

The fixed neighborhood eventually leaves room for two steps of length \(k\) on each side, even when \(2d/3\) is an integer.
For the coefficients of v940, the first nonzero terms bordering the gap are \(w_\ell-b_\ell\) at \(\ell+k\) and \(2^k(w_h-b_h)\) at \(h-k\).
All three signs in the coefficient formula agree by periodicity strictly between those indices.
Zero extension gives the same conclusion for \(\ell=-1\) or \(h=d\), also simultaneously.
The shifts disappear after division by \(d\).
Thus \(0\le\lambda<2/3<\nu\le1\) and v940 gives \(\lambda\le\lambda_*\) and \(\Phi(\nu)\le\Lambda=\log(1+r)+\lambda\log r\) without presuming balance.
Since \(2+r=r(1+r)\) and \(r-1=(1+r)^{-1}\), substitution gives \(\Phi(\lambda_*)=\log(1+r)+\lambda_*\log r\).
This value lies strictly between \(\log2\) and the maximum \(\log3\).
Strict decrease to \(\log2\) on the upper branch gives the unique \(\nu_*\) and \(\nu\ge\nu_*\).

In (6) integration on a fixed circle bounds all coefficients at once.
The infinite periodic series is used coefficientwise at zero.
For index \(d-j\) the periodic contribution uses \(w_{d-j-m}\), giving the factor \(\zeta^{j-d+m}\).
Completing the \(L\)-sum at radius \(r\) costs \(O(r^j(1+r)^d e^{o(d)})\).
The left correction costs at most this bound times \(O(r^\ell)\) when present.
On the right the geometric sum starts at \(h\) and costs at most
\[
 O_t\!\left(t^j\exp\{d(\log(2+t)+(\nu-1)\log t)+o(d)\}\right).
\]
For \(2/3<\nu<1\) the fixed choice \(t=2(1-\nu)/\nu\) gives \(\Phi(\nu)\).
For \(\nu=1\) any fixed \(0<t<r-1\) works because \(h-d=o(d)\), even if some terms remain.
The right contribution vanishes for \(h=d\).
These estimates give (7) uniformly through \(j=d\), using \(t<r\) and \(\lambda\ge0\).

On the upper arc over the fixed \(J\), \(|s-2/s|\) has a positive minimum and the two powers in (1) have modulus \(r^{-j}\).
The factor \(d\) from summing the errors is absorbed into \(e^{o(d)}\).
Extending the main sum costs \(O((3/r)^d e^{o(d)})\) by (8), and \(3/r<1+r\).
The geometric difference divided by \(s-2/s\) equals \(\zeta s/((2-\zeta s)(s-\zeta))=1/(\xi_\zeta-x)\).
Together with \(\zeta^{-d}L(\zeta)=U(\xi_\zeta)\) this checks the sign and normalization in (9).

Two distinct unit roots cannot have product two, so the images are distinct.
The only real images are \(0,6\), outside \(J\).
Each of the finitely many separated subintervals has a nondegenerate angular preimage, so v938 (6) supplies all the required zeros for every sufficiently late input.
Multiplying by the bounded \(Q\) bounds \(T\) there.
Interpolation of degree at most \(|S|-1\) at these moving nodes has bounded weights by fixed separation, including the empty product when \(|S|=1\).
At \(\xi_\zeta\) the surviving multiplier is fixed and nonzero.
Taking logarithms divided by \(d\) and using (8) therefore bounds every \(\log|2+\zeta|\) by \(\Lambda\), including ties.
The alternative fixed nodes also work by choosing a compact arc inside v940's disk of decay close to, but separated from, \(-r\).

### Orders, exact comparisons and the sign restriction

Finite Fourier uniqueness makes the least period the least common multiple of the active orders.
The integer word polynomial vanishes at one primitive root of a given order exactly when its minimal cyclotomic polynomial divides it, so each primitive orbit is present in full or absent.
The order one would require \(3\le e^\Lambda\), impossible.
Balance follows, hence even period.
For \(m\ge2\) the closest primitive angle to zero has absolute value \(2\pi/m\), and \(D_m^2=5+4\cos(2\pi/m)\) increases strictly.
Thus \(D_M\) tests the entire support.

I checked the decimal bounds as rationals.
The gaps \(1.414-41/29\), \(2-1.414^2\), \(1.4143^2-2\) and \(17/12-1.4143\) are respectively \(3/14500,151/250000,24449/10^8,71/30000\).
The resulting exponent lies between \(7/24\) and \(17/58\).
Direct integer powers give \(1223^{24}<2^7 1000^{24}\) and \(12254^{58}>2^{17}10000^{58}\).
For the lower comparison \(4(0.925)^2-(2+1.4143)=41/5000>0\).
The squared products in order are \(8716205191684/10^{12}>8.7\) and \(87526229630215684/10^{16}<8.756\).
At \(939/1000\) the cubic \(8t^3-6t-1\) has numerator \(-10511848\) over \(10^9\).
It increases strictly for \(t>1/2\), giving \(D_{18}^2>8.756\).
Hence order 16 passes at \(\lambda_*\) and orders at least 18 fail throughout.
No comparison at 17 is required.

The least common multiple of \(2,\ldots,17\) is \(16\cdot9\cdot5\cdot7\cdot11\cdot13\cdot17\).
Independent residue coordinates follow by injectivity and equal cardinalities.
Conjugate grouping gives real functions.
Two independently varying additive summands would give at least three ordered values.
On fixing parity, variation confined to an odd coordinate of size \(m\) therefore gives a mean with reduced denominator dividing \(m\) and greater than one, since a nonconstant list of \(m\) signs has nonzero sum of magnitude less than \(m\).
The opposite parity must have the negative mean and cannot achieve it from a number of settings coprime to \(m\).
This also works for \(m=9\) when the denominator is only three.

* Each of \(11,13,17\) could occur only alone in its coordinate.
  Variation would force an odd-period word, incompatible with balance.
  Seven can occur only in orders \(7,14\), so conditioning on parity gives period dividing 14 if seven is active.
  Evenness and variation force 14, and omitting order 14 would separate the two coordinates.
* The remaining possible orders give precisely the coordinate dependences in (12).
  An order divisible by eight forces variation in \(x\) on some fixed \(x_4\) class.
  The other terms must then sum to a constant for all \(y,z\) on that class.
  Varying the lifts of \(y_3\) excludes nine and the same equality separates \(J\) on its entire domain.
  The five-coordinate can now interact only with parity, so variation would force period dividing ten.
  This leaves a divisor of 48.
* With order nine, variation in a fiber over \(y_3\) forces constancy of the remaining sum there for all \(x,z\).
  Taking one \(x\) of each parity separates \(G\) on its whole domain.
  Each \(y_3\) class varying in \(z\) then depends only on \(z\) and has mean of reduced denominator five.
  A class independent of \(z\) has denominator dividing \(4\cdot3\).
  Zero total mean would require at least two varying classes if there were any.
  The class varying among the lifts of \(y_3\) already depends only on \(y\), so all classes would ignore \(x\), impossible for a balanced word of odd period.
  This leaves a divisor of 36.
* Otherwise the period divides 60.
  For period 20 only \(5,10\) could involve five, forcing a divisor of ten if active and of four otherwise.
  Taking the even divisors of \(14,48,36,60\) except 20 gives precisely (2).

### Sharpness for words and passage to the uniform assertion

The maximal prime powers force the listed lower bounds for \(2,4,8,16,18,48\).
For \(6,10,14\) omitting the full order separates two necessary coordinates.
For \(12,24,36\) omitting 12 leaves only six as a mixed order, so the parity argument would force a divisor of \(2m\) for the respective odd parts \(3,3,9\).
For \(30,60\) omitting 15 would again force a divisor of ten.
This checks every lower bound in the table.

The single upward transition of \(s_k\) gives its full even period for \(k\le16\).
In the other examples a preserving translation preserves each coordinate separately by taking a multiple congruent to that translation in one coordinate and zero in the others.
For \(9u\) the first two classes cancel, their nonconstant \(g\) excludes period three in the nine-coordinate, and the remaining class has full period \(u\) and mean zero.
For \(3u\) the first two classes cancel, while translation by \(u/2\) reverses the signs in the remaining two classes.
This excludes every proper divisor of \(u=8,16\), and the three-coordinate is active.
For \(15u\) the opposite classes cancel and force dependence on three, nonconstancy forces dependence on five, and the last class has mean zero and period \(u\).
The two pieces extended by zero have periods dividing the respective entries of \((9,3u),(12,u),(15,3u)\).
Their union of possible Fourier orders gives all matching upper bounds.
Thus (11) holds also at equality.
At \(\lambda=0\) the fifth-root sum gives \(D_5^2=4+\sqrt5>3+2\sqrt2>D_4^2=5\), leaving exactly two and four.

Each listed even order \(m\) occurs in \(s_m\), and \(9,15\) occur as maxima for periods \(18,30\).
If \(m=3,5,7\) is active, a maximum below \(2m\) would isolate that odd coordinate additively, contrary to balance.
In the proposed parity example, averaging the two translates separated by \(m\) retains just orders dividing \(m\).
The average \((g(v)-g(v+1))/2\) is nonzero with mean zero.
Primality forces order \(m\), and period \(2m\) forces the upper bound matching the necessity.
This proves the individual thresholds, without requiring simultaneous occurrence.

As a finite cross-check I used exact integers for every displayed family.
For a proposed length \(k\), take all divisors \(t\mid k\) in increasing order and compute
\[
 E_t=t\sum_{a=0}^{t-1}\left(\sum_{\substack{0\le n<k\\ n\equiv a\bmod t}}w_n\right)^2
            -\sum_{\substack{b\mid t\\b<t}}E_b .
\]
Summing the geometric series over the \(t\)-th roots identifies this as \(k^2\sum_{\operatorname{ord}\zeta=t}|a_\zeta|^2\).
I used all sign tuples except the two constants for each \(g\), counting parameter choices before identification by translation.
The eight \(s_k\), the \(12,12,60\) choices for \(9u,3u,15u\) and the \(6,30,126\) choices for the odd-prime examples all had zero sum and failed every proper divisor as a translation period.
In all 254 cases the largest \(t\) with \(E_t>0\) agreed with the stated maximum, and each odd-prime example had \(E_m>0\).
The union of orders detected was \(2,3,4,5,6,7,8,9,10,12,14,15,16\).
The exclusions above use the sign argument independently of this check.

For a fixed closed inner interval \(I\) its hull with a small closed neighborhood of \(2/3\) stays strictly inside the open range.
Failure of uniform thresholds gives violating inputs with \(d\ge n\) and both parameters below \(1/n\).
By v940 on the enlarged interval there are only finitely many possible extensions including their phases.
A subsequence fixes the word and a further one gives both endpoint limits.
Applying (3) and the classification to this same word contradicts violation on \(I\).
This gives one word throughout \(I\) for each eligible input, with no conclusion at the two excluded endpoints.

### Dyadic test and source scope

For any permitted \(B,U\), invariance gives \([s^{-i}]U(X(s))=2^i u_i\) for \(i\ge1\).
Hence \(p_{d-j}/2^j=\sum_{n=0}^{d-j}2^n b_n u_{j+n}\) reduces to \(u_j\), also for \(j=d\).
Modulo two the Laurent polynomial \(U(X(s))\) becomes \(U(1+s)\).
The divided differences reduce by their recurrence to \((X-1)^{j-1}\), so summing deletes the constant \(U(1)\) and divides by \(X-1\) in the polynomial ring.
The top coefficient of \(V\) is \(b_0\).

In the power basis, the shift and the last column of negatives of the lower coefficients give \(\det(XI-C)=U(X)\) by expansion in that column.
Triangularizing over \(\mathbb C\) by successive eigenlines in the quotients puts the roots on the diagonal with algebraic multiplicity.
Applying \(V\) evaluates it on this diagonal, so the determinant of \(V(C)\) gives the product in the monic-first resultant convention.
This works for repeated roots and common factors.
For odd \(U(1)\) the inverse of \(\overline V\) in the quotient is \(X-1\).
For even \(U(1)\), the image is spanned by \(\overline V\), which is nonzero there by degree \(d-1\).
Every power of \(X\) multiplies it to itself.
Subtracting the first integral column from the other \(d-1\) columns exhibits the divisibility, including when the determinant vanishes.
The older v421 test and R562 v541 concern a nonzero resultant under coprimality.
Only the multiplication determinant is compared, and v941 establishes the needed identity directly.

I checked Bell's primitive-root description and the irreducibility statement following Theorem 7 against the retained notes.
I accept irreducibility over \(\mathbb Q\) at statement level without inspecting its original proof.
I checked the monic product against Milne's retained Kea Books edition and used the recorded DLMF interpolation statement for attribution, with the interpolation identity verified locally.
The coprime decomposition agrees with Hungerford over \(\mathbb Z\), and the companion normalization agrees with the monic case in the DGB16 source record.
For the earlier analytic inputs I used the source checks in R1881–R1883 at their stated scopes.
The Kedlaya references supply the interval and algebraic specialization with \(s=w-1\).
The open-disk hypothesis fails for \(H\).
Neither the problematic angular parametrizations and phase counts nor the display after Ked26 (5.7) is used.
The local count uses \(\pi/2+j\pi\) for real-part zeros.
No full external proof audit or proof-assistant verification is claimed.

### Consequence for the construction

The argument uses the full integral data via the exact reflected identity, quotient, discriminant and reconstruction.
It draws no denominator-detection conclusion from a short block or from the parity test alone.
For alternating signs the only frequency is \(-1\), where \(X(-1)=0\) and \(U(0)=1\).
The word examples impose neither the disk condition nor the crossing inequalities.

The proposed supply requires, for every \(D_0\) and \(\varepsilon>0\), one even \(d\ge20\) above \(D_0\) and one admissible integer pair with both parameters below \(\varepsilon\).
Its exact negation is that some \(D_0\) and \(\varepsilon_0>0\) force \(\max(\eta_+,\eta_-)\ge\varepsilon_0\) for every such pair beyond \(D_0\), possibly because there are none.
The supply would yield genuinely positive total logarithmic measures tending to zero by v938.
Its negation would exclude only this construction.
Neither follows from v941, and the unrestricted gap question remains open.
This finding makes no Claim or Task decision.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [v941 statement](../../claims/Yin_C_G0345_v941.md#statement) | All integer and shrinking hypotheses, reconstruction (1), interval parameters, quantifiers and uniform conclusion (2). |
| [Finding](#finding) | [Endpoint assertion](../../claims/Yin_C_G0345_v941.md#endpoints) | Fixed word without initial balance, zero extension, every joint limit in (3) and its consequences. |
| [Finding](#finding) | [Fixed-degree assertion](../../claims/Yin_C_G0345_v941.md#dyadic-statement) | Both alternatives in (4) for arbitrary indicated monic quotients and signs, including zero resultant. |
| [Finding](#finding) | [Inputs and attribution](../../claims/Yin_C_G0345_v941.md#provenance) | Roles of v938–v940, the older transforms and the limits of the disk hypotheses. |
| [Finding](#finding) | [Gap indices](../../claims/Yin_C_G0345_v941.md#proof) | Both shifted indices, boundary mismatches, the center and the exact hypotheses for (5). |
| [Finding](#finding) | [Coefficient bounds](../../claims/Yin_C_G0345_v941.md#coefficients) | Full-circle extraction, formal splitting, both tails and (7) uniformly for all indicated indices. |
| [Finding](#finding) | [Frequency separation](../../claims/Yin_C_G0345_v941.md#separation) | Images, compact arc, (8)–(9), geometric tail and sign, separated moving zeros and fixed-node alternative. |
| [Finding](#finding) | [Primitive orders](../../claims/Yin_C_G0345_v941.md#orders) | Fourier uniqueness and conjugacy, balance, monotonicity and all exact comparisons in (10). |
| [Finding](#finding) | [Classification](../../claims/Yin_C_G0345_v941.md#classification) | Entire minimum table and both directions of (11) for the Fourier inequality alone. |
| [Finding](#finding) | [Coprime coordinates](../../claims/Yin_C_G0345_v941.md#coordinates) | Full residue product, both sign observations, odd denominators, large primes, seven and (12). |
| [Finding](#finding) | [Order cases](../../claims/Yin_C_G0345_v941.md#cases) | Variation within a residue class, both separations, the three means, remaining divisors and exclusion of 20. |
| [Finding](#finding) | [Minimum maxima](../../claims/Yin_C_G0345_v941.md#thresholds) | Every lower bound, all least-period examples, support maxima and the endpoint at zero. |
| [Finding](#finding) | [Individual orders](../../claims/Yin_C_G0345_v941.md#frequencies) | Full union, smaller thresholds, necessity of a multiple for the odd primes and all parity examples. |
| [Finding](#finding) | [Uniformity](../../claims/Yin_C_G0345_v941.md#uniform) | Common extension on a larger closed interval, subsequences, violation argument and excluded endpoints. |
| [Finding](#finding) | [Integral argument](../../claims/Yin_C_G0345_v941.md#dyadic) | Reflected coefficients, reduction, degrees, determinant with multiplicity, inverse and rank-one cases. |
| [Finding](#finding) | [Limits of the tests](../../claims/Yin_C_G0345_v941.md#scope) | Alternation, limits of the examples and resultant, outstanding simultaneous existence and its negation. |
| [Finding](#finding) | [v938 decision](../../claims/Yin_C_G0345_v938.md#decision-two-exterior-roots) | Selection of the fixed construction and R1881 for the following uses. |
| [Finding](#finding) | [v938 construction](../../claims/Yin_C_G0345_v938.md#statement) | Conditional scope of the prescribed-factor construction. |
| [Finding](#finding) | [v938 transform](../../claims/Yin_C_G0345_v938.md#transform) | Radius, interval, reflection, monic-first resultant and total measure convention. |
| [Finding](#finding) | [v938 hypotheses](../../claims/Yin_C_G0345_v938.md#inputs) | Same integral pair, exact divisibility and equality at zero, quotient, root locations and simultaneous limit. |
| [Finding](#finding) | [v938 limits](../../claims/Yin_C_G0345_v938.md#limits) | Both (5) on compact subsets of the open disk and (6) on each fixed angular interval. |
| [Finding](#finding) | [v938 source comparison](../../claims/Yin_C_G0345_v938.md#provenance) | Origin of the reflected sum and winding precedent with the open-disk limitation. |
| [Finding](#finding) | [v938 root count](../../claims/Yin_C_G0345_v938.md#proof) | Monic recurrence and division, endpoint signs, degree exhaustion, simplicity and coprimality. |
| [Finding](#finding) | [v938 radial bounds](../../claims/Yin_C_G0345_v938.md#radial) | Both exceptional roots approach their own endpoints, including coincident zeros. |
| [Finding](#finding) | [v938 measure](../../claims/Yin_C_G0345_v938.md#measure) | Positive total logarithmic contributions and implication of shrinking parameters for scope only. |
| [Finding](#finding) | [v938 inverse](../../claims/Yin_C_G0345_v938.md#reconstruction) | Equations (7)–(8), strict low-degree range, divisibility and the integral inverse without root assumptions. |
| [Finding](#finding) | [v938 crossing signs](../../claims/Yin_C_G0345_v938.md#crossings) | Necessity of the first sign in (9) at interior quotient roots. |
| [Finding](#finding) | [v938 potential](../../claims/Yin_C_G0345_v938.md#law) | Reciprocal pairing, energies, discriminant, uniqueness, zero avoidance and compact uniformity in (5). |
| [Finding](#finding) | [v938 real zeros](../../claims/Yin_C_G0345_v938.md#oscillation) | Angular density, subtraction of gaps meeting roots of the divisor and positive lower limit in (6). |
| [Finding](#finding) | [v938 supply](../../claims/Yin_C_G0345_v938.md#scope) | Simultaneous quantifiers and the scope of excluding this mechanism. |
| [Finding](#finding) | [v939 decision](../../claims/Yin_C_G0345_v939.md#decision-periodic-block) | Selection of the general implication and R1882, separately from the positive-offset application. |
| [Finding](#finding) | [v939 convention](../../claims/Yin_C_G0345_v939.md#statement) | Period, period sum and agreement in (1) as used by the general implication. |
| [Finding](#finding) | [v939 nested intervals](../../claims/Yin_C_G0345_v939.md#intervals) | Both margins, varying inputs, hypotheses (2)–(3), constant dependence and centered specialization. |
| [Finding](#finding) | [v939 precedent](../../claims/Yin_C_G0345_v939.md#provenance) | Distinction between fixed-arc determination and the finite moving words. |
| [Finding](#finding) | [v939 global bound](../../claims/Yin_C_G0345_v939.md#proof) | Only the deduction of (4) from (2) for the general implication. |
| [Finding](#finding) | [v939 contours](../../claims/Yin_C_G0345_v939.md#contours) | Both offset signs, compact holomorphic division, uniform savings and Gaussian tails. |
| [Finding](#finding) | [v939 limit words](../../claims/Yin_C_G0345_v939.md#arc) | Normalized multiplier, arbitrary centers, summable test bounds and the common arc. |
| [Finding](#finding) | [v939 determination](../../claims/Yin_C_G0345_v939.md#prediction) | Continuation, finite memory, reversal, permutation cycles and vanishing mean. |
| [Finding](#finding) | [v939 extension](../../claims/Yin_C_G0345_v939.md#finite) | Simultaneous block occurrence and propagation of a single translate up to the last center. |
| [Finding](#finding) | [v939 limitation](../../claims/Yin_C_G0345_v939.md#application) | Distinction between the positive-offset estimate and the additional two-sided hypothesis. |
| [Finding](#finding) | [v940 decision](../../claims/Yin_C_G0345_v940.md#decision-two-end-rates) | Selection of both assertions and R1883 with the compact-annulus qualification. |
| [Finding](#finding) | [v940 interval](../../claims/Yin_C_G0345_v940.md#statement) | The exact thresholds and one periodic extension with uniformly bounded period on every prescribed inner interval. |
| [Finding](#finding) | [v940 linked ends](../../claims/Yin_C_G0345_v940.md#ends) | Fixed period, no assumed balance, zero extension, extreme coefficients and all joint limits in (2). |
| [Finding](#finding) | [v940 disk estimates](../../claims/Yin_C_G0345_v940.md#bounds) | Reflection, exterior comparisons, order of limits, upper bound (6) and fixed decay neighborhood (7). |
| [Finding](#finding) | [v940 rates](../../claims/Yin_C_G0345_v940.md#rates) | Strict propagation, stationary-radius interpolation and signed projections at their actual radial scopes. |
| [Finding](#finding) | [v940 center](../../claims/Yin_C_G0345_v940.md#start) | Saving across both signs of the offset including zero and the centered application of v939. |
| [Finding](#finding) | [v940 split](../../claims/Yin_C_G0345_v940.md#split) | Two Laurent parts, bounded correction support and equality of rates in the two open intervals. |
| [Finding](#finding) | [v940 minima](../../claims/Yin_C_G0345_v940.md#comparison) | Both constrained exponential rates, boundary radii and control of the finite correction. |
| [Finding](#finding) | [v940 upper end](../../claims/Yin_C_G0345_v940.md#large-end) | Contradiction below the upper stationary radius when the upper rate is greater. |
| [Finding](#finding) | [v940 lower end](../../claims/Yin_C_G0345_v940.md#small-end) | Full reflected difference including the tie case and the non-strict conclusion at the lower threshold. |
| [Finding](#finding) | [v940 uniformity](../../claims/Yin_C_G0345_v940.md#uniform) | Fixed-period extraction, extension in every residue class and uniformity for a fixed inner interval. |
| [Finding](#finding) | [v940 limits](../../claims/Yin_C_G0345_v940.md#scope) | No inclusion of the limiting endpoints or assertion of a supply of integer inputs. |
| [Finding](#finding) | [v421 determinant](../../claims/Yin_C_G0345_v421.md#factorial) | Multiplication determinant in the argument for (2) only, with coprimality in that test. |
| [Finding](#finding) | [v421 record](../../claims/Yin_C_G0345_v421.md#decision-all-exponents-count-submitted) | The older submission is open in this version and supplies no required assertion about common factors. |
| [Finding](#finding) | [R1881](Yin_R_G1881_v1.md#finding) | Independent coverage of v938 through its limiting law, crossing signs and zero count, with both source qualifications. |
| [Finding](#finding) | [R1882](Yin_R_G1882_v1.md#finding) | Independent coverage of the v939 nested-interval implication under the required saving. |
| [Finding](#finding) | [R1883](Yin_R_G1883_v1.md#finding) | Independent coverage of the v940 disk and end estimates and bounded-period theorem at the stated radial scopes. |
| [Finding](#finding) | [R562 v541](Yin_R_G0562_v541.md#finding) | Earlier independent check of the nonzero determinant for the coprime test in v421 only. |
| [Finding](#finding) | [Bel17 U001](../literature/Bel17/Yin_U001.md#bel17-u001) | Primitive-root description and minimal polynomial over the rationals for every positive order. |
| [Finding](#finding) | [Bell, p. 3](../../literature/pdf/Bel17--author-2017.pdf#page=3) | Definition by all primitive roots, in the retained 2017 notes. |
| [Finding](#finding) | [Bell, pp. 6–7](../../literature/pdf/Bel17--author-2017.pdf#page=6) | Irreducibility stated after Theorem 7 and its minimal-polynomial consequence, at statement depth. |
| [Finding](#finding) | [Nat26](../literature/Nat26/readme.md#lagrange-interpolation-attribution-20261012) | DLMF 1.2.8, §3.3(i), (3.3.1)–(3.3.2) for distinct nodes and arbitrary complex evaluation, attribution only. |
| [Finding](#finding) | [Hun74 U005](../literature/Hun74/Yin_U005.md#main-proof-chain) | IV.6.11, p. 224, coprime prime-power decomposition over the integers for comparison with the direct residue count. |
| [Finding](#finding) | [DGB16 U004](../literature/DGB16/Yin_U004.md#actionable-findings-in-the-published-source) | P2 on Remark 7.5, p. 648, companion normalization for a monic polynomial only. |
| [Finding](#finding) | [Milne, Kea Books 2022](../../literature/pdf/Mil22.pdf#page=82) | Printed pp. 72–73, Propositions 4.35(b) and 4.36, product with multiplicities and discriminant convention. |
| [Finding](#finding) | [Ked24 editions](../literature/Ked24/readme.md#editions) | Location of the interval and winding passages in the preprint and journal edition. |
| [Finding](#finding) | [Ked24 interval](../../literature/pdf/Ked24--arxiv-v3.pdf#page=3) | Preprint v3, §2, (2.2), interval and reciprocal trace as recorded in v938 and R1881. |
| [Finding](#finding) | [Ked24 precedent](../../literature/pdf/Ked24--arxiv-v3.pdf#page=5) | Lemma 4.1, pp. 5–6, prior winding argument only, subject to the source qualifications. |
| [Finding](#finding) | [Ked24 angle](../literature/Ked24/Yin_U001.md#angle) | Angle and branch discrepancies excluded from the use of the trace relation. |
| [Finding](#finding) | [Ked24 phases](../literature/Ked24/Yin_U001.md#phase) | Real-part zero levels following (4.3) and their distinction from the local count. |
| [Finding](#finding) | [Ked26 edition](../literature/Ked26/readme.md#edition) | Published edition and offset of one between printed and PDF pages. |
| [Finding](#finding) | [Ked26 U001](../literature/Ked26/Yin_U001.md#ked26-u001) | Equal-index specialization and precise disk condition. |
| [Finding](#finding) | [Ked26 transform](../../literature/pdf/Ked26.pdf#page=9) | Printed p. 8, (4.3), equal indices with the substitution recorded in U001. |
| [Finding](#finding) | [Ked26 lemma](../../literature/pdf/Ked26.pdf#page=10) | Printed pp. 9–11, Lemma 5.1, (5.2) at equal degrees and the failure of its hypothesis for the exterior pair. |
| [Finding](#finding) | [Ked26 phases](../literature/Ked26/Yin_U001.md#phase) | Branch choice and phase levels in the argument after (5.4), excluded from the dependency. |
| [Finding](#finding) | [Ked26 remark](../literature/Ked26/Yin_U001.md#specialization) | Exclusion of the faulty display after (5.7) from the reconstruction. |
| [Finding](#finding) | [Sha23 U001](../literature/Sha23/Yin_U001.md#rouche-disk) | Strict boundary comparison for the monomial plus the sign polynomial, counting multiplicity. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | Normalized circle means and logarithmic integrability for the paired linear factors. |
| [Finding](#finding) | [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) | Centered formula (1.2) for those factors, with center value one and possible boundary zeros. |
| [Finding](#finding) | [Wal18 U001](../literature/Wal18/Yin_U001.md#wal18-u001) | Weak sequential compactness on the common compact positive interval in v938. |
| [Finding](#finding) | [Smy08 U001](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Total logarithmic measure including the leading coefficient and multiplicities for the scope comparison. |
| [Finding](#finding) | [Tao09](../../literature/pdf/Tao09/fourier-transform-20090406.html) | Theorem 21 and Exercise 41 at the R1882 and R1883 scopes for normalized finite inversion and the Gaussian multiplier. |
| [Finding](#finding) | [Sha23 contours](../../literature/pdf/Sha23.pdf#page=46) | Theorem 6.22 on rectangles, as checked for the v939 argument by R1882. |
| [Finding](#finding) | [Sha23 uniqueness](../../literature/pdf/Sha23.pdf#page=69) | Theorem 7.16 and Corollary 7.18 on pp. 69–70 for isolated zeros and continuation, as checked by R1883. |
| [Finding](#finding) | [Sha23 maximum criterion](../../literature/pdf/Sha23.pdf#page=88) | Corollary 7.52 on pp. 88–89 for the disks and annuli of v940, as checked by R1883. |
| [Finding](#finding) | [C910 v16](../../claims/Yin_C_G0910_v16.md#statement) | Hypotheses on the reciprocal seed for the comparison only. |
| [Finding](#finding) | [C910 observations](../../claims/Yin_C_G0910_v16.md#observations) | Limitation of rational affine observations of deficient rank, without applying it to these quotients. |
| [Finding](#finding) | [R1668](Yin_R_G1668_v1.md#finding) | Earlier independent coverage of that rank comparison only. |
| [Finding](#finding) | [Individual decision](../../tasks/Yin_T_G0001_v1.md#decision-resume-adjacent-and-trace) | Selected unrestricted objective only. |
| [Finding](#finding) | [Individual contract](../../tasks/Yin_T_G0001_v1.md#contract) | Primitive normalization and completion alternatives for scope comparison. |
| [Finding](#finding) | [Joint contract](../../tasks/Yin_T_G0002_v1.md#contract) | Full integer-polynomial domain and both alternatives for positive total logarithmic measure, without completion review. |
| [Finding](#finding) | [Allocation](../../strategies/Yin_S_G0001.md#adaptive-allocation) | 15 December 2026 requirement to retain full arithmetic data, as context only. |
| [Finding](#finding) | [Construction scope](../../strategies/Yin_S_G0019.md#unexcluded-corridors) | Genuine integral inputs and separation of the target factor from its complement, as context only. |
