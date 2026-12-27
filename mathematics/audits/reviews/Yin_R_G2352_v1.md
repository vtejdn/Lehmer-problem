---
author: Yin
---

# Independent review of the Salem decrease and the two grid estimates

## Finding

At 2026-12-27T18:33 UTC I found no mathematical gap in the [full candidate](../../claims/Yin_C_G0941_v2.md#statement), including the dyadic assertions (3) and their proofs.
The strict decrease holds for all sufficiently large odd \(q\), the uniform positive gap covers all the specified nonnegative combinations, and the mixed estimates are necessary conditions on a hypothetical sequence of shrinking strict records.
The smaller outputs in (1) approach a positive limit.
The argument supplies neither a sequence of positive measures tending to zero nor a contradiction for arbitrary records.
This review makes no Task determination.

Sheng Yin is the human record author.
I worked as a delegated Codex reviewer in a fresh isolated context with no role in developing or repairing the proof.
I checked the entire working file `mathematics/claims/Yin_C_G0941_v2.md` of 13,713 bytes at SHA-256 `EC077E8678385E757205CA2CCC18649C3574042F8FD451AA84DC7D6AEC462685`.
I formed my initial findings from the candidate and the relevant mathematical passages of its inputs with assessment histories withheld.
I then compared the applicable decisions, source evidence and earlier dependency findings with the uses below.
I used no development dialogue or author defense.

### The two limits

For odd \(q\ge5\) all three positions \(q-2,q,q+2\) lie in the odd sum.
Subtracting \(X_{q,2}\) changes their coefficients by \((-1,2,-1)\), preserving the endpoints, symmetry and value at one.
Telescoping gives \((z^2-1)P_q=z^{2q+2}-z^{2q}-z^{2q-1}+z^3+z^2-1\).
The cubic has no rational root and its local maximum is negative.
Its nonreal pair has modulus \(\vartheta^{-1/2}\).
For \(N=2q-1\ge9\), the argument in C345 v131 applies to every such \(N\).
Rouché's theorem for \(z^Nf-tf^*\) with \(0<t<1\) and continuity leave at most one exterior root counted with multiplicity at \(t=1\).
The zero at one has derivative \(7-N<0\), and the value at \(\vartheta\) is positive, so there is an exterior root in \((1,\vartheta)\).
Reciprocity supplies its inverse and the unit constant terms force the two into one irreducible factor.
The trace lies strictly between two and three, excluding a quadratic factor for that pair.
Kronecker's theorem accounts for every remaining factor.
The next completion is negative at the outer root \(\beta_N\), and \(f(\beta_N)=\beta_N^{-N}f^*(\beta_N)\to0\) since \(\beta_N\ge\beta_9>1\).
Thus division by \(z^2-1\) leaves \(m(P_q)=\log\beta_N\) with the asserted strict bounds and limit.

Multiplication of \(X_{q,2}\) by \(z^2-1\) adds exactly \(z^{q-2}(z^2-1)^3\).
For the quadratic \(F(z,Y)\) on the circle, the leading and constant moduli both equal \(|f(z)|>0\).
At \(z=i\) the modulus of the sum of its roots is \(8/\sqrt5>2\), and this persists on an open arc.
The root product has modulus one, so an exterior root there forces an interior root.
Jensen's formula centered at zero in \(Y\) gives the mean \(\log|f(z)|\) plus the nonnegative interior contributions, with strict gain on that arc and integrable boundary zeros.
The Laurent logarithm is integrable on the torus, so the iterated mean exceeds \(m(f)=\log\vartheta\).
The integer relations for \((1,q)\) are the multiples of \((-q,1)\), giving shortest nonzero sup norm \(q\).
Lawton's theorem applies to this single fixed Laurent polynomial even with zeros, and the limiting multiplicative measure is positive.
Taking logarithms and removing the zero-measure factor gives the strict separation of the two limits and hence the eventual decrease.

### Irreducibility on the progression

Writing \(x=z+z^{-1}\), the two terms in \(z^{-5}P_5\) are \(z^5+z^{-5}=x^5-5x^3+5x\) and \(-(z^2+1+z^{-2})=1-x^2\).
Modulo two the quintic becomes \(x^5+x^3+x^2+x+1\), which takes value one at both field elements.
Modulo \(x^2+x+1\) we have \(x^3=1\) and \(x^5=x^2\), leaving \(x\).
These tests exhaust the possible factors of degree at most two, proving irreducibility over the rationals by monicity.
The value at two is \(-1\), so a conjugate lies above two.
Every conjugate of a torsion trace lies in \([-2,2]\), excluding such a root.

For a torsion root of order \(s\) the quotient \(f^*/f\) equals \(z^N\) there.
For odd \(s\), \(4\mid s\), and \(s\equiv2\bmod4\), the conjugations in C147 v26 use exponents \(2,1+s/2,2+s/2\), respectively.
Each is coprime to \(s\) in its case.
Clearing denominators gives degree at most twelve, and the pole at \(\vartheta\) has no counterpart at \(\vartheta^2,-\vartheta,-\vartheta^2\), respectively.
Thus \(\sqrt{s/2}\le\varphi(s)\le12\) without an asymptotic restriction on \(N\).
The progression makes \(N\equiv9\bmod s\), reducing the torsion equation to \((z^2-1)P_5=0\).
The only possibilities are \(1,-1\), where \(P_q\) takes the nonzero values \(4-q,q\).
The unique Salem factor therefore exhausts \(P_q\).

### The uniform bound for one direction

On the odd grid the omitted terms in the complete geometric sum are \(\zeta,\zeta^{-1}\) away from \(-1\).
This gives \(P_q=|1+\zeta|^2\) there and direct evaluation gives \(P_q(-1)=q\).
Also \(X_{q,r}=2-\zeta^r-\zeta^{-r}\) everywhere.
The product of the baseline values off \(-1\) is \(q^2\), and each is at most four.
Thus the loss from using the baseline on any subset is at most \(2\log2\) after division by \(q\).

With \(h=(r,q)\) and \(m=q/h\), the power map has fibers of size \(h\) above the roots of \(u^m=(-1)^{r/h}\).
Evaluation at one or differentiation there gives the product of nonzero \(X_{q,r}\) as \(2^{2h}\) or \(m^{2h}\), respectively.
The zero fraction is zero or \(1/m\), with \(m\ge3\) and \(m=q\) for prime \(q\).
For \(B\ge1\), \(R\) is the weighted mean of \(P_q+B X_{q,r}\) with weights \(b_r/B\).
Concavity bounds its log from below by the weighted logs, so only the individual zero fractions reduce the coefficient of \(\log B\).
The root product on the grid costs at most \((2q/q)\log2\) in the upper comparison with total measure.
Together the two losses give precisely (2).

The sign at one and monicity give a real zero above one even at \(B=0\).
Along any putative shrinking sequence (2) bounds the positive values of \(B\).
Integrality gives at most \(B\) active indices and collecting exponents in \((z^2-1)R\) leaves between two and \(6+6B\) terms, since the endpoints survive.
Dobrowolski's full polynomial bound at finitely many term counts gives a positive logarithmic floor for this multiple, whose measure equals \(m(R)\).

### Dyadic padding and concentration

The choice \(g<n\le2g=d\) gives \(n=2g\) when \(g\) is a power of two.
The square of \(1-z^{n-g}\) adds exactly \(2(n-g)\) to the degree and zero to the measure.
The off-center pairs determine the \(c_r\) uniquely and vanishing at one forces the center \(a=-2-2\sum_r c_r\).
This also proves the converse for the displayed expansion.
Every grid point has order \(2n\), so the padding and all the factors \(1-\zeta^r\) for \(1\le r<n\) are nonzero.
Irreducibility and positive measure exclude a torsion zero of \(P\).
The identity \(R=A_+-A_-\) follows on the grid, including the constant four.

For \(S=\sum_j|[z^j]R|^2\) and coefficient length \(\Lambda\), C345 v186 (1) at a root of \(P\) gives
\[
 c(S/\Lambda^2)^2\le (2n/d)\mu\le2\mu .
\]
The root is a nontorsion unit of degree \(d\), and the rational relation has full width \(2n\).
This proves (4) with the degree of the original root.
Both \(1\) and \(|a|\) are bounded by \(\sqrt S\), so the identities \(2(B_++B_-)=\Lambda-2-|a|\) and \(2(B_+-B_-)=-2-a\) give the two mass estimates and eventual positivity of both masses.
The grid means of \(A_+,A_-\) are \(4+2B_+,2B_-\) because each nonconstant power averages to zero.
After multiplication by \(2/\Lambda\) these means differ from one by \(O(\mu^{1/4})\).
After centering, the coefficient of \(\zeta^r\) is \(c_{n-r}^{\pm}-c_r^\pm\) since \(\zeta^{-r}=-\zeta^{n-r}\).
Orthogonality of the powers from zero through \(n-1\) gives squared norm at most \(4\sum_r(c_r^\pm)^2\), including cancellation at \(r=n/2\).
Normalization and (4) give the claimed \(L^2\) estimates.

For \(X=2A_\pm/\Lambda\) the function \(x^{-1/4}\) is decreasing and convex.
Dropping the four for the plus sign and applying Jensen yields
\[
 \mathbb E_n X^{-1/4}
 \le (2B_\pm/\Lambda)^{-1/4}
       \sum_r\frac{c_r^\pm}{B_\pm}\mathbb E_n|1-\zeta^r|^{-1/2}.
\]
The quotient \(r/\gcd(r,n)\) is odd, so each inner mean is over the solutions of \(u^m=-1\) for \(m=n/\gcd(r,n)\), with equal multiplicity.
The ordered distances in angle are at least \(\pi j/(2m)\), even with ties, giving \(O(m^{-1}\sum_{j=1}^m\sqrt{m/j})=O(1)\).
The upper bound on \(X\) and \(|\log x|^2\ll x^{-1/4}\) on \((0,1]\) now control \(\mathbb E_n|\log X|^2\) uniformly.
The probability of \(X<1/2\) is \(O(\sqrt\mu)\), so Cauchy–Schwarz there and the Lipschitz bound on the complement give the absolute log estimate in (3).
The logarithm of the average of the two normalized values lies between their logarithms, proving (5).

### The size of logarithmic cancellation

For a root \(\alpha\) of a strict record, set \(K=\mathbb Q(\alpha)\) and \(L=\mathbb Q(\alpha^e)\) for any \(e\ge1\).
Over each embedding of \(L\) all extensions give equal moduli on \(\alpha\).
Thus the unit \(\eta=\mathrm N_{K/L}\alpha\) has total measure \(\mu/[L:\mathbb Q(\eta)]>0\), since the contributions add in each fiber and each embedding of \(\mathbb Q(\eta)\) is repeated by that index.
If \(L\) were proper this would contradict strict minimality against all lower degrees.
This checks the all-powers hypothesis in C933 v183 on the original records.

For even \(k\sim(2/\mu)^{1/3}\), the bound in C933 v181 (7) gives \(G=\gamma_{2d}\gg k\) because its prediction increment lies between zero and \(G\).
R2307 checks separation conditionally on that estimate and R2306 covers (7) itself.
The first 14,347, 24,016 and 19,578 bytes of C933 v180, v181 and v183 respectively reproduce the SHA-256 digests in R2305, R2306 and R2307.
At fixed \(D=1\), v180 gives \(G\le A+\sigma\) and \(\sigma\le A/40\) in the notation of v183.
Hence \(A-\sigma\ge39G/41\), and the smoothing error \(O(d/m)\) in v183 is at most a fixed small fraction of this gain when \(m=\lceil C d/k\rceil\) with \(C\) sufficiently large.
The constant \(F=1\) has span zero and resultant one.
The bounded nonnegative weight in (17) therefore gives (18) with \(\int\log^-|P|\,d\nu\gg\mu^{-1/3}\).
The positive integral exceeds this by \(\mu\).

The map \(z\mapsto z^{n-g}\) preserves probability arclength, so the change in the positive logarithmic integral under padding is at most \(2\int|\log|1-z||\,d\nu=O(1)\).
The nonzero integer resultant gives \(V=\mathbb E_n\log|R|\ge0\), and the root product gives \(V\le\mu+2\log2\).
For \(R,1\) the reverse comparison in C147 v202 bounds \(\int\log^+|R|\,d\nu-\mathbb E_n\log^+|R|\) above by \(\mu-V+2C_0\).
The opposite difference is at most \(2\log2\).
Consequently both grid log parts have mean \(\gg\mu^{-1/3}\).
Finally
\[
 \log(1/\Delta)-\log\Lambda
   =\log((A_++A_-)/\Lambda)-\log|R|.
\]
Taking means gives the asserted bounded error, and the reverse triangle inequality in \(L^1\) with (5) gives the diverging absolute deviation.
Centering at the actual mean changes this last estimate by at most a bounded additive term.

### Source coverage

I found the recorded source evidence sufficient for the uses checked here.
I used Section 1 of Den09 v1 for total measure and Theorem 14 on page 12 for Lawton specialization.
I checked the centered formula against Hay59 in the TIFR electronic edition, Part I, (1.2), and the sparse bound against Dob06, published Theorem 1 on page 202.
The height wording flagged in Den09 plays no role, and the centered corollary in Hay59 supplies the real log modulus with the correct sign.
I accepted the established source statements at the indicated scopes using the local inspections.
I checked the cited project proofs and prior findings at their relevant interfaces, without a new audit of the original external proofs or of every transitive project proof.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C941 v2 context](../../claims/Yin_C_G0941_v2.md#origin) | I checked the scope of the comparison with the unrestricted infimum. |
| [Finding](#finding) | [C941 v2 statement](../../claims/Yin_C_G0941_v2.md#statement) | I checked the coefficient change, both limits, the progression and both uniform bounds in (2). |
| [Finding](#finding) | [C941 v2 limits](../../claims/Yin_C_G0941_v2.md#decrease) | I checked the two polynomial identities, exterior roots, Jensen formula and specialization. |
| [Finding](#finding) | [C941 v2 progression](../../claims/Yin_C_G0941_v2.md#irreducibility) | I checked the trace reduction, all possible small factors, torsion orders and endpoint values. |
| [Finding](#finding) | [C941 v2 positive grid](../../claims/Yin_C_G0941_v2.md#direction) | I checked the exceptional point, all power fibers, logarithmic losses, concavity and the bounded support argument. |
| [Finding](#finding) | [C941 v2 mixed signs](../../claims/Yin_C_G0941_v2.md#mixed) | I checked padding, the converse expansion, nonvanishing and every assertion in (3). |
| [Finding](#finding) | [C941 v2 concentration](../../claims/Yin_C_G0941_v2.md#mass) | I checked (4), both masses, overlapping frequencies, the negative moment and (5). |
| [Finding](#finding) | [C941 v2 deviation](../../claims/Yin_C_G0941_v2.md#cancellation) | I checked the constant competitor, the bounded padding cost, both sampling directions and the absolute deviation. |
| [Finding](#finding) | [C941 v2 limits of the test](../../claims/Yin_C_G0941_v2.md#limits) | I checked the restrictions on the output family and on the necessary conditions for records. |
| [Finding](#finding) | [C345 v131 negative completions](../../claims/Yin_C_G0345_v131.md#minus) | I checked the exterior pair, factorization and monotone limit for every exponent used. |
| [Finding](#finding) | [C147 v26 seed](../../claims/Yin_C_G0147_v26.md#seed) | I checked the order calculation for the negative cubic completion at arbitrary exponents. |
| [Finding](#finding) | [C147 v202 sampling](../../claims/Yin_C_G0147_v202.md#grid) | I checked the root product and both directions of (1) with degree at most twice the grid size. |
| [Finding](#finding) | [C147 v202 interpolation](../../claims/Yin_C_G0147_v202.md#interpolation) | I checked the uniform one-sided error and the signs of the resultant corrections. |
| [Finding](#finding) | [C933 v35 records](../../claims/Yin_C_G0933_v35.md#records) | I checked the strict degree minimum and the norm argument preserving the degree of every power. |
| [Finding](#finding) | [C345 v186 effective support](../../claims/Yin_C_G0345_v186.md#statement) | I checked (1) for the full width of the padded relation and the degree of its unit root. |
| [Finding](#finding) | [C345 v186 powers](../../claims/Yin_C_G0345_v186.md#primitive-phase) | I checked the powered degree and the control of the diagonal error in (3). |
| [Finding](#finding) | [C345 v186 radial bound](../../claims/Yin_C_G0345_v186.md#radial) | I checked reversal and the squared mean over all conjugates. |
| [Finding](#finding) | [C345 v186 Fourier bound](../../claims/Yin_C_G0345_v186.md#comparison) | I checked the constant coefficient and the direction of the autocorrelation estimate. |
| [Finding](#finding) | [C933 v183 hypotheses](../../claims/Yin_C_G0933_v183.md#records) | I checked the shrinking sequence, power degrees and scale of the even parameter. |
| [Finding](#finding) | [C933 v183 smoothing](../../claims/Yin_C_G0933_v183.md#smoothing) | I checked the absolute error in (14) for the denominator logarithm. |
| [Finding](#finding) | [C933 v183 separation](../../claims/Yin_C_G0933_v183.md#separation) | I checked the bounded weight and (17) through (18) for the constant polynomial one. |
| [Finding](#finding) | [Den09 conventions](../literature/Den09/Yin_U001.md#mahler-measure) | I checked probability arclength, integrability and the leading coefficient in the total log measure. |
| [Finding](#finding) | [Den09 Theorem 14](../literature/Den09/Yin_U002.md#specializations-and-remaining-source-reports) | I checked the full Laurent specialization theorem and its shortest relation hypothesis. |
| [Finding](#finding) | [Hay59 centered Jensen formula](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the center value, the sign for interior roots and the treatment of boundary zeros. |
| [Finding](#finding) | [Dob06 Theorem 1](../literature/Dob06/Yin_U001.md#sparse-measure) | I checked the positive gap for the actual integral multiple at bounded term count. |
| [Finding](#finding) | [C345 v108 discriminant](../../claims/Yin_C_G0345_v108.md#phases) | I checked (3) at the first harmonic for a powered unit. |
| [Finding](#finding) | [C855 v2 Part A](../../claims/Yin_C_G0855_v2.md#statement) | I matched the unit square sum with the diagonal estimate used in C345 v186. |
| [Finding](#finding) | [C933 v180 density](../../claims/Yin_C_G0933_v180.md#statement) | I checked (1) and (2) at twice the degree and fixed relative span. |
| [Finding](#finding) | [C933 v181 normalization](../../claims/Yin_C_G0933_v181.md#statement) | I matched the even parameter and the prediction increment in (7). |
| [Finding](#finding) | [C933 v181 growth](../../claims/Yin_C_G0933_v181.md#linear) | I checked the deduction of linear growth from (7) for the separation argument. |
| [Finding](#finding) | [Smy08 page 322](../literature/Smy08/Yin_U001.md#smy08-u001) | I checked the Kronecker criterion for the remaining monic unit factors. |
| [Finding](#finding) | [Smy71 page 169](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | I checked the strict multiplicative threshold in the reduction to reciprocal records. |
| [Finding](#finding) | [Vou96 Corollary 2](../literature/Vou96/Yin_U001.md#height) | I checked the total measure normalization in the degree bound used by C933 v183. |
| [Finding](#finding) | [R562 v131](Yin_R_G0562_v131.md#quadratic-chains-to-lehmer) | I matched the checked negative completion argument before any restriction to chains. |
| [Finding](#finding) | [R1278](Yin_R_G1278_v1.md#finding) | I matched the unconditional conductor calculation for the fixed seed. |
| [Finding](#finding) | [R1478](Yin_R_G1478_v1.md#finding) | I confirmed coverage of both sampling bounds including the interpolation error. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | I matched the strict record and norm descent evidence. |
| [Finding](#finding) | [R562 v186](Yin_R_G0562_v186.md#quadratic-divisor) | I confirmed the reviewed width and effective support inequality with absolute constants. |
| [Finding](#finding) | [R562 v108](Yin_R_G0562_v108.md#cyclotomic-parent-exclusion) | I checked the scope of the reflected discriminant estimate used in the phase bound. |
| [Finding](#finding) | [R1086](Yin_R_G1086_v1.md#raw-p2-whole) | I confirmed coverage of the lower bound for nontorsion units in Part A. |
| [Finding](#finding) | [R2305](Yin_R_G2305_v1.md#finding) | I confirmed that the density estimates used here are covered independently of the later conditional applications. |
| [Finding](#finding) | [R2306](Yin_R_G2306_v1.md#finding) | I matched the reviewed proof of v181 (7) to the premise of R2307. |
| [Finding](#finding) | [R2307](Yin_R_G2307_v1.md#finding) | I checked the precise condition attached to the review of v183 (17) and (18). |
