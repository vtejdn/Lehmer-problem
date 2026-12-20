---
author: Yin
---

# Independent review of the distribution of successive minima in C147 v274

## Finding

At 2026-12-20T22:16 UTC I found both theorems of [C147 v274](../../claims/Yin_C_G0147_v274.md#statement), including (1)–(5) and the arguments through (11) and the final integrality test, supported at their stated scope.
I found no mathematical gap or unresolved dependency affecting these conclusions.
The review covers the entire working file with SHA-256 `4DBF89941A8D9E751BF3BF904EB1583F8C464C596340E8AFF29CDA8C15433566` before any subsequent assessment or decision.

I reviewed for Sheng Yin in a fresh isolated Codex context and took no part in developing or repairing the proof.
I received the fixed assignment and Task requirements without proposer discussion or defenses.
I formed my initial mathematical findings from the candidate and the relevant mathematical bodies before consulting assessment histories or prior review conclusions.
I then compared the selected decisions, findings, relationships, bindings and source records with the uses below.

### Domain and order of limits

Full degree makes each powered conjugate list simple and complete.
If all conjugates had modulus at most one, the monic integral power polynomials would have bounded coefficients at fixed degree and their roots would form a finite set, contrary to nontorsion.
Thus the total logarithmic measures \(n\mu\) are positive and distinct, so the irreducibles are pairwise coprime.
The coefficient of degree \(d-j\) in \(P\) has modulus at most \(\binom dj e^\mu\), which forces \(d\to\infty\) along the stated sequences.

For each fixed \(P\) with \(x>1\) and \(L>0\), the strict bound \(\deg J<aW\) gives exactly \(\lceil aW\rceil\) free coefficients even at integral \(aW\).
The circle mean and the shifts of \(P^a\) give \(\mu\le b\le\log\ell(P)\).
For \(s>b\) a single strict witness bounds the support and gives \(\Delta(s)<W\).
In v254 (3) the strict rank counts precisely the complement of the tail in the candidate, including at \(yL=b\) where the strict rank is zero.
Subtracting the strict rank from \(\lceil aW\rceil\) and dividing by \(\lceil aW\rceil\) gives a fraction tending to \(U(y)\) since \(\lceil aW\rceil/a\to W\).
The same formula with \(s=yL\) gives the integral of \(U\) as the normalized limiting logarithmic covolume.
The coefficient one-norm body has nonempty relative interior in the lattice span, and the product comparison with Euclidean covolume costs \(O(a\log(2a))\) in logarithms at fixed \(P,x\).
The limit in \(a\) precedes the limit in \(P\) here and in the rank conclusion after (4).

### Prime factors and the upper estimate

In v225 (9) the indices are \(0,1\) in the tower for the chosen prime \(p\).
Reduction of the elementary symmetric functions under the \(p\)-th power gives \(P_p\equiv P\bmod p\) even at ramified primes.
Taking the norm of the nonzero integral quotient \((P_p-P)/p\) evaluated at \(\alpha\) accounts for the full factor \(p^d\).
The two power bases span orders of the same rank, and the absolute determinant of their integral change of basis is the index in C231 (3).
Squaring the determinant in the discriminant gives \(\delta_p=\delta-(2/d)\log[\mathbb Z[\alpha]:\mathbb Z[\alpha^p]]\le\delta\).

For \(N=\deg G\), the coefficient at order \(k\) takes the linear term in each copy of \(P_p\), with no factorial.
The remaining integral factor \(B\) has nonzero norm at a root of \(P_p\), even when \(B\) is constant.
Multiplying the coefficient bounds gives
\[
 a\log|\operatorname{Res}(P,P_p)|+k\log|\operatorname{disc}P_p|
 \le d\log\ell(G)+d\log\binom Nk+(N-k)p\mu .
\]
After division by \(ad\), the binomial bound contributes at most \(u\log(\mathrm e dx/u)\), whose \(u\log d\) combines with the discriminant term.
At \(k=0\) both terms vanish.
The maximum after subtracting \(Lu\) from \(u\log(\mathrm e x/u)\) is \(xe^{-L}\).
Since \(xp\mu/L=Ap/Z\) and \(L/(\delta_++L)=\beta/(D_++\beta)\), taking the positive part and the separate infima gives (6).
The Taylor calculation from v249 and v254 is verified here for each prime without a dyadic first-entry assumption.
The strict cofactor budget gives \(B_0(y)<1\) whenever a witness exists, proving (7) also at the exclusion threshold.

For fixed endpoints the prime count follows from \(\beta^2 Z=L\) and \(\log Z\sim2L/3\).
The function \(t\mapsto(\log t)/L-At/Z\) eventually decreases on \([KZ,\infty)\) and takes a value tending to \(2/3-AK<0\) at \(KZ\).
On \([\epsilon,K]\) the summands inside the positive parts converge uniformly for \(y\to y_0\).
Below \(\epsilon Z\) the bounded positive parts contribute \(O(\epsilon)\) in upper limit with weight \(\beta^2\).
In (8) the factor \(D_++\beta\) cancels before this estimate, so no lower bound for \(D\) is presumed.
The integral gives \(3/(4A^2)=4c\) since \(c^3=1/12\).
For (9) the denominator tends to \(c>0\), and the same truncation controls the absolute differences.

I checked the upper argument of v254 separately from its dyadic application.
The \(ad\) divided derivative rows have first square block of absolute determinant \(|\operatorname{disc}P|^{a^2/2}\) because every pair of distinct nodes contributes exponent \(a^2\).
After reducing that block to the identity, the remaining block \(C\) is real by conjugation symmetry.
Monicity makes the final \(\lceil aW\rceil\) coordinates integral free coordinates for the kernel, so its lattice basis has blocks \(-C,I\).
The equality of \(\det(I+C^*C)\) and \(\det(I+CC^*)\) gives the claimed volume quotient.
The row bounds contribute at most \(\frac12\log(dx)+\frac34\) per root from the scaled binomial sum and \((dx-\frac12)\mu\) in total from the root moduli.
The row length factor \(\sqrt n\) costs \(o(a^2)\) in the logarithm for fixed \(P\).
Multiplication of the limiting bound by \(2/(dM)\) gives (10) since \(WL/(dM)=A-\beta\), with remaining error \(O(\beta)+O(\beta^3/L)\).

### Stability and the coefficient

Equation (10) excludes limits below zero, including divergence to minus infinity.
At a finite limit \(D_0<c\), (7)–(8) give a lower limit at least \(f\), including \(D_0=0\) where \(B_0(y)\to\infty\) for \(y<2/3\).
Fatou's lemma and \(\int f=1/3\) then force \(D_0\ge c\).
For \(D_0\ge c\) finite, reverse Fatou applies to \((f-U)_+\) by domination by \(f\).
The threshold for the plateau of the integrand of \(F(t)\) is \(2/3-\frac12\sqrt{t/c}\) when nonnegative.
I obtain both displayed branches, with common value \(2/9\) and derivative \(-1/(8c)\) at \(16c/9\).
Convexity and \(F'(c)=-1/(6c)\) give (11).
Adding one or two copies of (11) to the signed integral bound \((D_0-c)/(3c)\) bounds the two upper limits by \((D_0-c)/(2c)\) and \(2(D_0-c)/(3c)\), respectively.
For \(D\to+\infty\), (10) bounds the upper limit of \(\int|U-f|/D\) by \(1/(3c)\), strictly below both allowed ratios.
These cases exhaust subsequences and give the additive errors in (1).

On a subsequence with \(r\) bounded above, \(L\ge 3\log\log d-3\log\log\log d-O(1)\).
Since the discriminant is a nonzero integer, \(\delta\le\log d\) and hence \(r\ge DL/\log\log d\).
Along a subsequence realizing any finite lower limit in (2), the absolute error bound in (1) therefore gives \(\liminf r\ge 3c(1+3\eta/2)\), with \((3c)^3=9/4\).
When \(r^3\to9/4\) the upper limit of \(D\) is at most \(c\), so (1) forces convergence to \(c\).

Whenever \(D\to c\), (1) gives convergence in \(L^1\).
Monotonicity bounds \(U(y)\) for \(y>0\) between its averages on adjacent intervals, giving pointwise convergence by continuity of \(f\).
The value one at zero, a fine partition through one and the bound by \(U(1)\) beyond one give uniform convergence.
The strict exclusion from \(B_0(y)>1\) for fixed \(y<1/6\) in the domain and \(U(y)<1\) for fixed \(y>1/6\) eventually trap \(b/L\).
The integral identity gives the iterated limit in (3).

### Individual multiples

At every moving threshold of (4), the limits of \(U(y)\) and \(B_0(y)\) coincide, including the endpoints \(1/6\) and \(2/3\) and all larger finite limits.
The condition \(yL>b\) makes their difference exactly the sum of the weighted nonnegative excesses over (6) and the remaining normalized forced degree.
Equation (9) gives (4), and the limiting fraction is strictly positive in the indicated open interval.

Approximating \(b\) separately for each \(P\) gives the existence assertion of (5).
For any qualifying individual sequence, the slightly larger strict threshold tends to \(1/6\).
The normalized degree in the \(P_p\) lies between \(B_0(y)\to1\) and one.
The weighted sum of excesses over \(g_p(y)\) therefore tends to zero, with residual degree \(o(aW)\).
The Lipschitz bound \(\beta|y-1/6|/c\) per weight on \(O(\beta^{-2})\) primes permits replacement of \(h_p(y)\) by \(h_p(1/6)\) after weighting by \(d/W\).
The identity \(1/(2A)=(2/3)^{2/3}\) gives the weights of v268.
The degree ratio tends to one since \(W/(dx)\to1\), and increasing to the exact multiplicity \(a'\) preserves the strict degree bound.
Thus \(1\le a'/a\le(\log\ell(G)/(aL))/(b/L)\to1\).

All remaining nonzero integral factors have nonnegative total logarithmic measure.
The circle mean gives the upper bound by \(\log\ell(G)\) after removing any monomial at zero, with integrable logarithms at circle roots.
Since \(p\mu/L=\beta p/Z\), the lower sum uses \(\int_0^{1/(2A)}z(1/2-Az)\,dz=1/(48A^2)\), giving \(1/(32cA^2)=1/6\).
Finally, for \(a\beta\to B>0\) finite, the positive distance of \(Bh\) from the integers on the chosen interval persists for \(a\beta h\).
Dividing by \(a\beta\) gives a uniform positive lower bound for the scaled error there.
For \(B=0\) the zero multiplicity and every positive multiplicity are both separated from \(h\) in the scaled coordinates.
On an interval of length \(l>0\) the prime count times \((d/W)\beta\) tends to \(3l/(2A)>0\), contradicting the first limit of (5) in either case.

### Reliance and limits

I checked the cited mathematical interfaces against the fixed decisions and the specific findings bound below.
C231's selected finding is a self-review, and I independently checked the full-degree and index calculations used here.
The historical comparison uses the attribution reported in v268 and checked in R2092, with \(e^\mu-1\sim\mu\).
Neither a historical lower bound nor the angular estimate of v268 enters the proof.
I used the recorded source inspections at the indicated depths without a new inspection of the original publications or their proofs.
The strategy reference is provenance only and was outside the isolated inputs.
These are necessary conditions for a degree-dependent benchmark on the indicated sequences.
The argument leaves existence of such sequences open, and this review makes no adoption or Task completion decision.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Question and provenance](../../claims/Yin_C_G0147_v274.md#origin) | Opening claims, mathematical precedents and historical comparison only. |
| [Finding](#finding) | [Theorem 1](../../claims/Yin_C_G0147_v274.md#statement) | Full hypotheses and definitions, the tail convention, (1)–(3), both error constants and the order of limits. |
| [Finding](#finding) | [Theorem 2](../../claims/Yin_C_G0147_v274.md#factors) | All moving thresholds in (4), fixed interior rank loss, existence and universal assertions in (5), residual degree and prime weights. |
| [Finding](#finding) | [Prime estimates](../../claims/Yin_C_G0147_v274.md#proof) | The power identities, Taylor coefficient including order zero, normalization, positive parts, infima and strict exclusion in (6)–(7). |
| [Finding](#finding) | [Prime sums and determinant](../../claims/Yin_C_G0147_v274.md#density) | All cutoffs and limits in (8)–(9), the fixed-polynomial lattice formula and the signed bound and remainder in (10). |
| [Finding](#finding) | [Stability](../../claims/Yin_C_G0147_v274.md#stability) | Finite and divergent subsequences, (11), both error bounds, passage to degree, uniform convergence and both threshold inequalities. |
| [Finding](#finding) | [Multiplicities](../../claims/Yin_C_G0147_v274.md#copies) | Separate infima, arbitrary near-minimal witnesses, degree, exact exponent, total measure and both integrality cases. |
| [Finding](#finding) | [Remaining question](../../claims/Yin_C_G0147_v274.md#scope) | Necessity only, unrestricted exponent and the absence of a uniform-gap conclusion. |
| [Finding](#finding) | [C231 v1](../../claims/Yin_C_G0231_v1.md#statement) | Complete powered conjugate lists and distinct minimal polynomials in the full-degree case. |
| [Finding](#finding) | [C231 v1 index](../../claims/Yin_C_G0231_v1.md#powered-order-index) | Equations (1)–(3) for the integral bases, field equality and the sign of the discriminant comparison. |
| [Finding](#finding) | [C147 v225 hypotheses](../../claims/Yin_C_G0147_v225.md#tower) | The prime tower starts at exponent one and all its levels preserve degree. |
| [Finding](#finding) | [C147 v225 congruence](../../claims/Yin_C_G0147_v225.md#proof) | Equation (9) only at indices zero and one for each prime, including two. |
| [Finding](#finding) | [C147 v249 Taylor calculation](../../claims/Yin_C_G0147_v249.md#tower) | Coefficient product in (15) as a method, with the new application checked directly. |
| [Finding](#finding) | [C147 v254 setup](../../claims/Yin_C_G0147_v254.md#statement) | Same multiplicities, integral lattice, degree convention, one-norm and strict rank. |
| [Finding](#finding) | [C147 v254 limits](../../claims/Yin_C_G0147_v254.md#energy) | Strict rank and integrated minima in (3) at fixed polynomial and parameter, without use of the variational representation. |
| [Finding](#finding) | [C147 v254 rank](../../claims/Yin_C_G0147_v254.md#proof) | Strict endpoint and the dimension limit via finite witnesses, common divisor, products and shifts. |
| [Finding](#finding) | [C147 v254 volume](../../claims/Yin_C_G0147_v254.md#lattice) | Minima product comparison in the span and integration of the bounded tail at fixed input. |
| [Finding](#finding) | [C147 v254 Taylor bound](../../claims/Yin_C_G0147_v254.md#matrix) | The binomial and discriminant terms in (9) and the maximum after subtracting the linear term only. |
| [Finding](#finding) | [C147 v254 upper estimate](../../claims/Yin_C_G0147_v254.md#upper) | General validity of the kernel, integral basis, determinant ratio, row norms and limiting constants without tower assumptions. |
| [Finding](#finding) | [C147 v268 comparison](../../claims/Yin_C_G0147_v268.md#statement) | Total measure, degree normalization, benchmark and exact equality of the prime weights only. |
| [Finding](#finding) | [C147 v268 attribution](../../claims/Yin_C_G0147_v268.md#origin) | Historical role of Cantor–Straus and Louboutin as reported through Voutier, without relying on those proofs. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | Recorded v1 Section 1 convention for natural logarithms, leading coefficient, multiplicities and monomial invariance. |
| [Finding](#finding) | [Smy08 U003](../literature/Smy08/Yin_U003.md#smy08-discriminant-separation) | Recorded v2 Section 9 polynomial discriminant, specialized to simple monic polynomials and the product of absolute derivatives. |
| [Finding](#finding) | [Hen02 U001](../literature/Hen02/Yin_U001.md#minima) | Definition and Theorem 1.3 at statement depth for the closed symmetric coefficient body in its real span. |
| [Finding](#finding) | [JT26 U001](../literature/JT26/Yin_U001.md#polynomial-conventions) | Recorded v1 Section 2 length and resultant conventions, with integrality and nonvanishing checked for the monic first argument. |
| [Finding](#finding) | [Ked07 U001](../literature/Ked07/Yin_U001.md#siegel-walfisz) | Spring 2007 Theorem 4 at statement depth for prime counts at modulus one, without an effective threshold. |
| [Finding](#finding) | [Mat96 U001](../literature/Mat96/Yin_U001.md#mat96-normalized-confluent-interface) | Printed pages 416–417 and Lemma 4 for divided derivatives, with the recorded normalization check only. |
| [Finding](#finding) | [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) | Electronic edition, Part I, Section 1.2, centered formula (1.2) with monomials removed and the boundary-zero qualification. |
| [Finding](#finding) | [R515](Yin_R_G0515_v1.md#current-arithmetic-norm-finding) | Self-reviewed C231 statement and argument, restricted here to the powered lists and index. |
| [Finding](#finding) | [R2033](Yin_R_G2033_v1.md#finding) | Independent coverage of v225 (9) for the prime step and the norm exponent. |
| [Finding](#finding) | [R2069](Yin_R_G2069_v1.md#finding) | Independent coverage of the v249 Taylor coefficient in its original dyadic scope. |
| [Finding](#finding) | [R2076](Yin_R_G2076_v1.md#finding) | Independent coverage of v254 (3), its rank and volume arguments, Taylor estimate and upper determinant calculation. |
| [Finding](#finding) | [R2092](Yin_R_G2092_v1.md#finding) | Independent coverage of the v268 weights and recorded checks of Kedlaya and Voutier for the stated comparison. |
| [Finding](#finding) | [Individual Task](../../tasks/Yin_T_G0001_v1.md#contract) | Original total logarithmic measure, unrestricted alternatives and separate review obligations as scope only. |
| [Finding](#finding) | [Resumption](../../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) | Identification of the individual Task and the unchanged objective only. |
| [Finding](#finding) | [Common Task](../../tasks/Yin_T_G0002_v1.md#contract) | All nonzero integer polynomials and both alternatives as scope only, without full-chain review. |
