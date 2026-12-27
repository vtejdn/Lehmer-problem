---
author: Yin
---

# Integral multipliers and a common numerator in C933 v147

## Finding

At 2026-12-26T22:21 UTC I found no mathematical gap in the entire [C933 v147 candidate](../../claims/Yin_C_G0933_v147.md#statement).
The finite bound holds for every stated \(n,q,x\).
Under (4) both conclusions in (5) hold on one set of lengths for each fixed \(A>1\), including the infimum over all integer translates and the simultaneous assertion for fixed finite lists.

Sheng Yin is the human record author.
I worked as a Codex reviewer in a fresh isolated context with no role in developing or repairing the proof.
I checked the working file `mathematics/claims/Yin_C_G0933_v147.md`, lines 1–238, all 12,434 bytes, SHA-256 `BE4409E2A438222F476E87916A99827A6D7C243EA6510BC5B548D24504E67DA0`.
I received the fixed input, scope, review questions, objective and startup facts.
I formed my initial findings from the candidate and the relevant mathematical bodies of its cited inputs with assessment histories excluded.
Only then did I check the selected input decisions, earlier findings and bindings, and source evidence.
I used no development dialogue or separate defense.
This intermediate review makes no Claim or Task decision.

### The trace quotient and the size of the subgroup

Write \(v=a^n-q\).
The constant coefficient \(\pm1\) expresses \(a^{-1}\) as an integral polynomial in \(a\), and \(|N_K(a^n)|=1\ne |q|^d\).
Thus the recurrence works in both directions and multiplication by \(v\) has nonzero determinant \(N_Kv\).
Evaluating an additive map on the power basis and extending by the recurrence gives exactly the bilateral solutions.
The boundary condition kills the images of \(va^i\) for \(0\le i<d\), hence of \(vR\), and conversely vanishing there gives the condition for every integer index.

For \(l\ge0\), interpolation at the distinct roots identifies \(\operatorname{Tr}_K(a^l/P'(a))\) with the coefficient of \(X^{d-1}\) in \(X^l\bmod P\).
It is integral by monic division, zero for \(l<d-1\) and one for \(l=d-1\).
Thus the pairing matrix against the divided power basis is unimodular, even if \(R\) is nonmaximal.
A character of \(R/vR\) lifts on the basis of \(R\) to a rational linear form since the quotient is finite.
Its trace coefficient lies in \(v^{-1}R^\vee\) and is determined modulo \(R^\vee=P'(a)^{-1}R\).
Multiplication of that coefficient by \(vP'(a)\) therefore identifies the characters with \(R/vR\), giving (2).
Under this identification \(S\) multiplies by \(a\), so the image of the multiples of \(r\) has cardinality
\[
  [rR+vR:vR]=[R:vR]/[R:rR+vR].
\]
This gives (3), including \(r\in vR\).
Since \(a^kR=R\) for all \(k\in\mathbb Z\), all translates generate the same subgroup.
This argument uses no choice of division by \(q\) on the circle.

As a check, take \(P=X^2-4X-1\), \(a=2+\sqrt5\), \(q=-3\), \(n=2\), \(r=2\).
The order \(\mathbb Z[\sqrt5]\) omits the algebraic integer \((1+\sqrt5)/2\).
Here \(v=4(a+1)\) has norm \(64\), and \(rR+vR=2R\) has index \(4\).
Indeed \(r/v=(5-a)/8\), giving initial coordinates \((-1,1)/8\) in (2).
The point has additive order \(8\), while \(x+Sx\) has coordinates \((0,1/2)\) and generates a subgroup of order two meeting \(\mathbb Z x\) only at zero.
The recurrence reduces all shifts to \(x,Sx\), giving exactly \(16\) elements as (3) requires.
Here \(S^{-1}=S-4I\) on the solutions, and \(D_2(Sx)=2\) differs from \(D_2(x)=2-\sqrt2\).

### Collision and the boundary

On \(S^j x\) the character for \(F\) takes the value \(e((F(S)x)_j)\).
Triviality on the generators tests all \(j\ge0\), which determine \(F(S)x\) backwards as well.
Hence averaging over \(H_x\) gives the indicator of \(F(S)x=0\), by translation of the finite sum for a nontrivial character.
This works for the trivial subgroup too.
The two Poisson means \(\mu/4\) give the one-site exponent \(-\mu(1-\cos(2\pi t))/2\).
Taking the independent difference \(W-W'\) squares the modulus of the characteristic function, so the expected indicator is both \(\sum_y p_y^2\) and \(e^{-n\mu}M_x/|H_x|\).

Put \(f(t)=1-\cos(2\pi t)\).
In position \(0\le i<n\) the expected cosine for a single draw is
\[
 \exp\left(-\frac{\mu}{2}
   \left(\sum_{j=i}^{n-1}f(x_j)+\sum_{j=0}^{i-1}f(qx_j)\right)\right).
\]
There is at most one crossing, also for \(n=1\).
Since \(2f(t)=|1-e(t)|^2\), telescoping for \(|q|\) and evenness give \(f(qt)\le q^2 f(t)\).
This bounds the parenthesis by \(q^2D_n(x)\) for either sign.
Jensen's inequality for \(\exp(\mu C_n/2)\), squaring and Cauchy–Schwarz against the masses give
\[
 \mu n e^{-\mu q^2D_n(x)/2}
 \le \log\sum_y p_y^2+\log M_x
 =-n\mu-\log|H_x|+2\log M_x .
\]
In particular the collision term uses the unmodified \(D_n(y)\).

### Packing and constants

The first \(d\) observations give \(G\succeq I\) and determine each center even for \(n<d\).
Every observed offset has modulus at most \(\rho=1/(8m)\).
At a coincidence modulo one, applying the transpose of multiplication by \(v\) to the offset difference gives integers bounded in modulus by \(2m\rho=1/4\), since all indices \(i,n+i\) for \(0\le i<d\) occur.
Invertibility forces equality of offsets and then of centers.
Projection of \(V\) itself is injective since its diameter is at most \(2\rho<1\).

Write \(L=n+d\), \(M=(v_0,\ldots,v_{L-1})\), \(T=(b^i)_{b,\,0\le i<d}\) over the roots.
The rows of \(TM\) are \((b^j)_{j<L}\), so orthogonalization gives
\[
 |\operatorname{disc}P|\det G
 =\det((TM)(TM)^*)\le L^d e^{2L\mu}.
\]
The absolute discriminant is a positive integer.
The inscribed cube in the radius-\(\rho\) ball has side \(2\rho/\sqrt d=1/(4m\sqrt d)\), and the change to \(V\) divides volume by \(\sqrt{\det G}\).
For the opposite offsets the mean cosine at \(j\) is \(\cos(2\pi y_j)\cos(2\pi v_j^{\mathsf T}u)\).
The sum loses at most \(2\pi^2\rho^2\), also for negative center cosines.
Convexity, symmetry and disjointness for Haar probability give
\[
 Z_n(\mu)\ge \operatorname{vol}(V)e^{-2\pi^2\mu\rho^2}M_x,\qquad
 -\log\operatorname{vol}(V)+2\pi^2\mu\rho^2
 \le n\mu+d\mu+\tfrac d2\log L+d\log(4m\sqrt d)+\frac{2\pi^2\mu}{64m^2}.
\]
Inserting this into the collision bound and using \(\log Z_n(\mu)\le np_P(\mu)\) gives precisely \(+1\) and \(2B_{n,d,q}/(n\mu)\) in (1).

### Exceptional indices for one numerator

In (8) every partial intersection \(I\) contains \(rR\) and has finite index.
The map \(I\to (I+I_t)/I_t\) has kernel \(I\cap I_t\), so the index identity telescopes to the final intersection index times the successive indices of the sums.
The former is at most \(|N_Kr|\).
The product of the preceding \(a^i-q\) in the block \(U\) belongs to \(I\), and replacing \(q\) by \(a^t\) modulo \(I_t\) places \(\prod_{i\in U,\,i<t}a^i(1-a^{t-i})\) in \(I+I_t\).
Removing units inside this ideal leaves the product of \(a^{t-i}-1\), up to sign.
The empty product gives index one.
Every positive difference gives a nonzero factor, since torsion would force \(\mu=0\) by irreducibility.
Containment of the principal ideal gives the required upper bound on the index even for noninvertible ideals.
Each pair contributes at most \(d\log 2+(t-i)\mu\), proving (8) for a block of at most \(J\) terms.

Let \(w=\log|N_Kr|/(N\mu)\ge0\).
Condition (4) gives \(N\mu/(d\log(2N))\to\infty\), so \(h\to\infty\) and \(w=o(h)\).
The displayed choice of \(J\) gives \(J\to\infty\), \(J/h\le\sqrt{(1+w)/h}+1/h\to0\) and \(w/J\le\sqrt{w/h}\to0\), including unit numerators.
Dividing the block bound by \(JN\mu\) leaves terms controlled by \(w/J\), \(Jd/(N\mu)\) and \(J^2/N\), all vanishing by the two bounds on \(h\).
There are \(O_A(N/J)\) blocks including the short last one.
Thus \(\delta^2=\sum_{N\le t\le AN} b_t/(N^2\mu)\to0\).
For \(\delta>0\) at most \(\delta N\) terms exceed \(\delta N\mu\), and for \(\delta=0\) all terms vanish.
The same \(r\) on the interval is essential to the intersection estimate.

### Radial loss and all translates

Write \(Q=|q|\).
For \(|b|\le1\) the denominator lies in modulus between \(Q-1\) and \(Q+1\).
For an exterior root delete one nearest integer to \(\log Q/\lambda_b\) if it lies in the interval.
In a tie the other integer has distance \(1/2\), and a nearest integer outside the interval costs no deletion there.
The reverse triangle inequality gives (9) independently of the argument of \(b\) and the sign of \(q\).
If \(n\lambda_b\le(\log Q)/2\) the lower bound is \(\sqrt Q-1\).
Otherwise \(|s|\ge\lambda_b/2>(\log Q)/(4AN)\) for \(s=\log Q-n\lambda_b\), and
\[
 |1-e^s|\ge 1-e^{-|s|}\ge (1-e^{-1})\min(1,|s|).
\]
The upper bound after division by \(|b|^n\) is \(1+Q\).
Thus the total logarithmic error is \(O_{A,q}(d\log(2N))=o(N\mu)\) outside at most \(d=o(N)\) indices.

After also removing the large \(b_t\) above, (3) gives \(\log|H_x|=n\mu+o(N\mu)\) uniformly.
Eventually \(d\le N\), so the logarithmic terms in \(B\) are \(O_{A,q}(d\log(2N))\) and the remaining ratios to \(n\mu\) are \(d/n\) and \(O_q(1/n)\).
By v136 (1) the pressure term tends to zero.
Consequently the right side of (1) is positive and bounded above by a common \(\eta_N\to0\) for the retained lengths and every translate.
Since \(1-\cos(2\pi u)\le2\pi^2\operatorname{dist}(u,0)^2\), we get
\[
 \mu\sum_{j=k}^{k+n-1}\operatorname{dist}(x_j,0)^2
 \ge \frac{\mu D_n(S^kx)}{2\pi^2}
 \ge \frac{\log(1/\eta_N)}{\pi^2 q^2}.
\]
This diverges for fixed \(q\) without any union over \(k\).
For a fixed finite list take the union of the exceptional sets and the maximum of the vanishing errors.
There is no uniformity assertion for growing lists, growing multipliers or a numerator chosen separately at each length.

### Inputs, sources and arithmetic scope

I matched the mathematical prefixes of C933 v35, v90, v113, v136 and v146 to the SHA-256 digests in their selected independent findings below.
Their respective reviewed lengths were 27,255, 27,933, 12,705, 27,200 and 24,882 bytes.
I checked the trace calculation, single-site formula, finite character average, determinant and strict-record reduction directly.
I relied on the fixed v136 theorem and the coverage in R2152 and R2153 for its underlying pressure argument.
Its Haar probability, columns and intensity agree exactly with v147.
The v90 integral uses the extra factor \(e^{-nt}\).
Its zero-residue probabilities are supermultiplicative by concatenation, so division into fixed blocks and a bounded remainder identifies the v136 pressure limit with the supremum.
The bound at \(t=\mu\) in v136 applies to unrestricted monic inputs as \(\mu\to0^+\).
The auxiliary common multiples there tend to infinity at each fixed polynomial, eliminating the input-dependent cost before use here.
They impose no divisibility or rate restriction on the lengths of v147.

I found the source evidence sufficient at these interfaces.
I used the local inspections for the total natural logarithm with multiplicities in Smy08, the subadditive limit comparison in DGB16 and the positive definite Gram determinant comparison in Nay18.
For the density normalization in v136, Tao11, preliminary Theorem 1.7.15, applies to nonnegative functions on finite products of Haar probability and finite-dimensional Lebesgue spaces, all sigma-finite.
The repeated integration order in Theorem 1.7.21 is immaterial.
I did not reopen the originals, audit their full proofs or repeat the full transitive review of v136.

At bounded degree the coefficient bounds for multiplicative measure at most two give finiteness, and the constant two is a competitor.
Failure of the gap would therefore force strict drops to zero.
At a strict drop below \(\log 2\) a minimizer is monic up to sign, has no removable zero root and has nonzero constant coefficient of modulus at most \(e^\mu<2\).
A proper factorization would give a lower-degree positive competitor by additivity.
These facts suffice without reciprocity.
On a subsequence of such shrinking inputs satisfying (4), a uniform bound for the scaled energy on a positive proportion of lengths for the same numerator would meet the good set in (5).
One bounded-energy length per input in that regime with \(\log|H_x|\ge(1-o(1))n\mu\) would already contradict (1).
The lower bound at neutral roots alone supplies no such energy estimate.
The unrestricted alternative remains open in this argument.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [v147 Question](../../claims/Yin_C_G0933_v147.md#origin) | Motivation for the boundary condition only. |
| [Finding](#finding) | [v147 Statement](../../claims/Yin_C_G0933_v147.md#statement) | All hypotheses, normalizations, finite formulas (1)–(3), sequence conditions (4), uniform conclusions (5) and fixed finite lists. |
| [Finding](#finding) | [v147 Quotient](../../claims/Yin_C_G0933_v147.md#quotient) | Bilateral recurrence, trace dual in the given order, parametrization, subgroup indices and negative translates. |
| [Finding](#finding) | [v147 Orthogonality](../../claims/Yin_C_G0933_v147.md#collision) | Character criterion, independent difference, one crossing for either sign of the multiplier and (6)–(7). |
| [Finding](#finding) | [v147 Packing](../../claims/Yin_C_G0933_v147.md#packing) | Separation including short lengths, evaluation determinant, volume, symmetric integration and every constant in (1). |
| [Finding](#finding) | [v147 Nearby lengths](../../claims/Yin_C_G0933_v147.md#nearby) | Ideal sums and intersections, norm direction in (8), block choice, last block and uniform exceptional threshold. |
| [Finding](#finding) | [v147 Order and energy](../../claims/Yin_C_G0933_v147.md#radial) | Radial exclusions and ties in (9), combined exceptional sets, pressure, infimum over shifts and finite unions. |
| [Finding](#finding) | [v147 Scope](../../claims/Yin_C_G0933_v147.md#scope) | Strict records, positive proportion and single-length criteria, and the missing energy construction. |
| [Finding](#finding) | [v146 Trace dual](../../claims/Yin_C_G0933_v146.md#quotient) | Power-basis pairing and principal index only, independently of the prime-period hypotheses. |
| [Finding](#finding) | [C345 v626 Conductor](../../claims/Yin_C_G0345_v626.md#conductor) | Interpolation and the integral antidiagonal pairing used in v146. |
| [Finding](#finding) | [C904 v295 Moments](../../claims/Yin_C_G0904_v295.md#moments) | Interpolant (5) at simple roots for the trace coefficient. |
| [Finding](#finding) | [v113 Conventions](../../claims/Yin_C_G0933_v113.md#statement) | Pressure and generated additive subgroup in the periodic comparison. |
| [Finding](#finding) | [v113 Duality](../../claims/Yin_C_G0933_v113.md#dual) | Character sum and collision identity, with the cyclic coordinate average replaced in v147. |
| [Finding](#finding) | [v113 Volume](../../claims/Yin_C_G0933_v113.md#volume) | Extended observation matrix and discriminant bound, with radius and separation checked afresh. |
| [Finding](#finding) | [v66 Evaluation](../../claims/Yin_C_G0933_v66.md#taylor) | Row Gram calculation in (13) specialized to simple roots. |
| [Finding](#finding) | [v90 Conventions](../../claims/Yin_C_G0933_v90.md#statement) | Exponential of the negative cosine defect and the factor relating the two integrals. |
| [Finding](#finding) | [v90 Elementary expansion](../../claims/Yin_C_G0933_v90.md#elementary) | Single-site law at parameter \(\mu/2\), concatenation and the supremum convention. |
| [Finding](#finding) | [v136 Pressure](../../claims/Yin_C_G0933_v136.md#statement) | First conclusion of (1) at \(t=\mu\), with no restriction on exterior roots. |
| [Finding](#finding) | [v136 Comparison](../../claims/Yin_C_G0933_v136.md#comparison) | Product normalization in (10) and the input-dependent cost. |
| [Finding](#finding) | [v136 Limits](../../claims/Yin_C_G0933_v136.md#limits) | Order of the two fixed-input limits and applicability to arbitrary lengths in v147. |
| [Finding](#finding) | [v35 Records](../../claims/Yin_C_G0933_v35.md#records) | Attainment, strict drops, degree, irreducibility and constant term in the elementary reduction following (9). |
| [Finding](#finding) | [Smy08 U001](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | arXiv:math/0701397v2, §1, total logarithmic root product and additivity. |
| [Finding](#finding) | [DGB16 U001](../literature/DGB16/Yin_U001.md#entropy-trajectory) | Published Lemma 2.2, p. 620, subadditive limit comparison in v90. |
| [Finding](#finding) | [Nay18 Edition](../literature/Nay18/readme.md#edition) | arXiv:1704.05421v2, Theorem 1.1, p. 2, singleton blocks for the positive definite row Gram matrix. |
| [Finding](#finding) | [Tao11 U001](../literature/Tao11/Yin_U001.md#fubini) | Preliminary Theorem 1.7.15, pp. 200–201, nonnegative product integration in v136. |
| [Finding](#finding) | [v35 Decision](../../claims/Yin_C_G0933_v35.md#decision-dyadic-code-transfer) | Selection of the records section and R1890. |
| [Finding](#finding) | [v90 Decision](../../claims/Yin_C_G0933_v90.md#decision-entropy-at-the-expansion-scale) | Selection of the elementary argument and R2039. |
| [Finding](#finding) | [v113 Decision](../../claims/Yin_C_G0933_v113.md#decision-periodic-generators-and-pressure) | Selection of the duality and volume sections and R2128. |
| [Finding](#finding) | [v136 Decision](../../claims/Yin_C_G0933_v136.md#decision-one-frequency-transition) | Selection of the unrestricted pressure theorem and R2152 and R2153. |
| [Finding](#finding) | [v146 Decision](../../claims/Yin_C_G0933_v146.md#decision-real-interval) | Selection of the quotient calculation and R2243. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | Independent coverage of v35 (9) through the irreducible unit reduction. |
| [Finding](#finding) | [R2039](Yin_R_G2039_v1.md#finding) | Independent coverage of the elementary v90 law and pressure convention. |
| [Finding](#finding) | [R2128](Yin_R_G2128_v1.md#finding) | Independent coverage of the periodic character and determinant calculations in v113. |
| [Finding](#finding) | [R2152](Yin_R_G2152_v1.md#finding) | Independent coverage of v136 (1), normalization, fixed-input limits and source scope. |
| [Finding](#finding) | [R2153](Yin_R_G2153_v1.md#finding) | Independent coverage of the same v136 theorem, quantifiers, loss and order of limits. |
| [Finding](#finding) | [R2243](Yin_R_G2243_v1.md#finding) | Independent coverage of the v146 unimodular pairing for the trace dual. |
