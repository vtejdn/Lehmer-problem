---
author: Yin
---

# Independent review of the simultaneous circle estimates in G0910 v13

<a id="finding"></a>
## Validity and scope of the common density

At 2026-12-13T09:07 UTC I completed this whole-proof review for Yin as a separate Codex reviewer with no role in developing the argument.
I examined the [fixed candidate](../../claims/Yin_C_G0910_v13.md#statement), SHA-256 `90A368D21B5C744AA36A9D3990A52EA3B88B6E64CABE3B0EF4C1631BD5316CE9`, from the definitions through (14).
I received the review request and fixed mathematics without proposer discussion or defenses.
I checked the required premises in the mathematical texts and source units and formed my findings before consulting the earlier project reviews listed below.

**The proof supports (1)–(4) and (14) as stated.**
I found no mathematical gap or unresolved input at this scope.
For every fixed \(0<s<1\), real \(B,U\ge1\), positive integers \(h,H_0,J_0\) and real prefix of length \(h\), a single even trigonometric probability density works at each sufficiently large integer \(D\).
The bounds hold simultaneously for all positive integers \(a,b,n\), with the exceptional case in (3) treated separately.
The array in (4) is fixed, the convergence is for each fixed pair, and both lower bounds there are required only through \(J_0\).
This finding is available for a separate assessment decision.
It makes no adoption and covers neither discrete sampling nor the construction of integer polynomials required for a small-measure example in the [Lehmer problem](../../tasks/Yin_T_G0002_v1.md#contract).

### Fourier normalization and primitive rotations

Factoring \(X^v-1\) and inverting over divisors gives the formula for \(f_n\) away from finitely many singularities.
The identity
\[
 |1-\rho e(t)|^2=(1-\rho)^2+\rho |1-e(t)|^2
\]
gives the claimed integrable domination for \(1/2\le\rho<1\), since \(f\) has only a logarithmic singularity modulo one.
Dilation by a positive integer and translation preserve probability length, also in one variable with the other fixed in the double integral.
Bounded weights thus allow the radial limit even for \(a=b,n=1\), where the diagonal has measure zero.
The radial series has zero constant and coefficients \(-\rho^{|k|}/(2|k|)\) for \(k\ne0\).
Pairing the two signs gives the minus sign and \(1/k\) in (5), with a single factor \(D^{-1}\) left in the quadratic sum because the two real moments are \(\beta_{ak}/D,\beta_{bk}/D\).
Only finitely many frequencies survive integration.

Factoring \(\Phi_n\) into its linear factors gives the sum of \(P_w\) over exact-order angles, without division by \(\varphi(n)\).
All \(v\)-th roots contribute \(v\mathbf1_{v\mid j}\) to the character sum.
Inverting gives \(c_n(j)\), including \(c_1(j)=1\).
At \(p^e\) only the last two divisors can contribute, giving \(\varphi(p^e),-p^{e-1},0\) in the three stated cases.
The factors multiply across distinct primes, proving both the gcd bound and the normalized loss \(1/(p-1)\) when \(p\mid n,\ p\nmid j\).
For \(e\ge1\), \((e+1)(1-1/p)\ge1\), and \((e+1)p^{-\eta e}\le1\) for \(p^\eta\ge2\) with finite suprema for the remaining primes.
Thus \(\varphi(n)\ge n/\tau(n)\) and \(\tau(n)\ll_\eta n^\eta\) for every fixed \(\eta>0\).

### The matrix and its differences

With \(\eta=1/20\), \(m\varphi(n)\gg(mn)^{19/20}\) permits (6) before choosing \(C_0\).
In (7) the coefficient of \(T_{au,bu}/u\) is \(\sum_{v\mid u}\mu_{\rm ar}(v)=\mathbf1_{u=1}\).
The zero extension is consistent because a nondivisor of \(W\) has no multiple dividing \(W\).
For row \(i\) the positive diagonal contribution is \(A_0\prod_{p\mid W/i}(1-1/p)\).
The reduced pair fixes the column once \(i\) is fixed, and scaling both indices preserves that pair.
There are at most \(H^2\) choices, each with \(J\le H\), and the absolute squarefree weights sum to at most \(\prod_{p\mid W}(1+1/p)\).
The ratio of the sum of absolute remainders in the row to the diagonal contribution is therefore
\[
 \ll C_0 H^3 K^{-1/4}\log^2(2+K)=o(1).
\]
Symmetry and \(2|x_i x_j|\le x_i^2+x_j^2\) give strict positivity of \(S\) on the finite index set, hence a real sum of outer products.
Since \(a,2a\mid W\) for \(a\le J_0\), the lower bounds \(A_0-C_0H\) and \(2A_0-4C_0H\) both exceed \(B\) for sufficiently large \(K\).

When \(an,bn\mid W\), the indicator of the reduced ratio factors out of the entire difference.
For \(g=(a,b)\), summing over \(v\mid n\) with \(r/(r,g)\mid v\) leaves exactly the indicator of \(r/(r,g)=n\).
The \(A_0\) contribution survives only at \(a=b,n=1\).
Under these two divisibilities, \(-\Delta_n T(a,b)\ge0\) outside that exception.
If \(mn\le H\) both divisibilities and the ratio test hold, and \(r=ng\le H\) supplies at least \(C_0\) outside the exception.
If either divisibility fails then \(mn>K\), and even an incomplete divisor sum has relative size at most
\[
 (K^{1/4}+C_0H)\frac{\tau(n)^2}{mn}
 \ll (K^{1/4}+C_0H)(mn)^{-9/10}.
\]
This is at most \(s/32\) uniformly for all sufficiently large \(K\).

### The fixed linear correction

The prefix costs at most \(C_q\) at each point and in each primitive sum because \(|c_n(i)|\le i\).
Expanding \(v\sum_l u_{vl}\) gives the same divisor cancellation as (7) with \(F_0(vd)/d\) at index \(d\).
For \(n\mid W\) the resulting primitive sum is (9).
The large-prime loss is at worst \(n^{-1/20}\), since each prime occurs just once in the product, and the finitely many remaining primes cost one fixed positive factor.
This includes the empty product.
Since \(7/10>2/3\), one \(C_1\) covers all \(n\) and the additional finite list through \(H_0\), independently of \(K\).
In (10) the largest growth exponent on the left is at most \(4/5<19/20\).
Thus \(K\) can be fixed to meet all preceding constraints, including (10) for every \(n>K\).

Now choose \(J_1\) a sufficiently large multiple of \(\varphi(L_0)\) and \(P_*>W+h+1\) sufficiently large for the two \(s/64\) errors.
At each step use \(L_0\), every prime through \(P_*\) not dividing \(L_0\) and all prime factors of the earlier representatives as pairwise coprime moduli.
The prescribed unit and residue-one conditions admit arbitrarily large positive representatives.
They give pairwise coprime integers avoiding every prime through \(P_*\), with the trivial class when \(L_0=1\).
The unit projection modulo each \(n\mid L_0\) is onto by prime-power lifting and has equal fibres.
At each protected point this gives exactly \(\Delta_n F_0/\varphi(n)\) before adding the prefix, so the resulting value is at least \(U\).
Every new frequency exceeds \(h\).

If \((n,v)=1\) then \((n,jv)=(n,j)\), so \(c_n(jv)=c_n(j)\).
The primitive sum is unchanged when \(n\) is coprime to all the representatives, in particular for every \(n\mid W\).
Meeting just one representative changes the normalized sum by at most \(2\sum_j|u_j|/J_1\), regardless of valuations.
When \(n\) meets at least two representatives, each \(jv\) misses some prime \(p>P_*\) dividing \(n\), as does \(j\), since \(j\mid W\) and distinct representatives have disjoint prime supports.
The normalized change is then at most \(2\sum_j|u_j|/(P_*-1)\).
For \(n\nmid W\) the lower bound follows from (10) with one further loss of \(s\varphi(n)/64\).
This gives the \(s/32\) version of (2) with a fixed finite \(\gamma\) and the exact prefix.

### Prime pairs and the two spectra

Write \(d_S\) for the fixed number of vectors in the factorization.
For every fixed \(\kappa>0\), \(R/\log R\gg_\kappa D/\log^2 D\) eventually dominates \(2d_S T_*+L_0\).
Pairing within classes loses at most \(L_0\) primes in total.
There is no prescribed class and no progression estimate is needed.
We may simultaneously take \(R\) above \(W,h\) and every frequency of \(\gamma\).
In (11) a frequency has only one possible prime label since its cofactor is below \(R\).
For each pair the weights in the outer product are \(p/(p+p')\) and \(p'/(p+p')\) after extracting \(1/T_*\).
They sum to one, whereas division of the two linear coefficients by their respective primes gives exact opposites.
Thus (12) is independent of every sign.
Division by \(i\) preserves the cancellation, and at orders dividing \(L_0\) the two cosines agree.
The degree is at most \(WQR\) for large \(D\), and \(\sqrt{DR/T_*}\ll D^{3/4}\) since \(T_*=\lfloor\sqrt D\rfloor\).

For \(a,b<R\), if \(ak=ip\) then \(p\mid k\), so \(bk\) cannot be in the fixed support and any label there must equal \(p\).
Writing \(k=p l\) leaves precisely \(al,bl\mid W\) for the two indices, with the same list of \(l\) for each prime.
This proves (13) by (12) and (7), with the fixed quadratic remainder bounded by \(D^{-1}\sum_j\gamma_j^2\) by Cauchy–Schwarz.
With just \(a<R\) the same grouping over \(al\mid W\) gives \(\sum_k z_{ak}/k=0\).
Consequently (4) follows for each fixed pair.

If \(a\ge R\), a nonzero \(\beta_{ak}\) requires \(a\mid ip\) with \(i<R\), hence \(p\mid a\).
Two distinct chosen primes dividing \(a\) would force one to divide \(i\), which is impossible.
All hits for this \(a\) therefore use one label and give at most \(|\mathcal I|\) indices \(k\).
This bounds the linear sum by \(O(D^{3/4})\) and the quadratic sum for \(m\ge R\) by \(O(D^{1/2})\), even if the other coefficient comes from \(\gamma\).

For \(n<R\) the added linear error vanishes.
For \(n\ge R\) its ratio to \(\varphi(n)\) is
\[
 \ll D^{3/4}\tau(n)^2/n\ll D^{3/4}R^{-9/10}
 =O_\kappa(D^{-3/20}\log^{9/10}D),
\]
eventually at most \(s/32\), as needed for (2).
For the quadratic error at each \(v\mid n\), use (13) if \(mv<R\), and otherwise use \(T_{av,bv}=0\) and the large-index bound.
Thus even when \(m<R\le mn\), the relative error satisfies
\[
 \frac{|\Delta_n(T^{(D)}-T)(a,b)|}{m\varphi(n)}
 \ll
 \begin{cases}
 D^{-1}(mn)^{-9/10},&mn<R,\\
 D^{1/2}(mn)^{-9/10}\le D^{1/2}R^{-9/10},&mn\ge R .
 \end{cases}
\]
The second bound tends to zero as \(O_\kappa(D^{-2/5}\log^{9/10}D)\).
For \(mn\le H\) outside the exception, the absolute error tends uniformly to zero and \(C_0>2(B+\log(2H))\).
For \(mn>H\) the target is at most \(-3s m\varphi(n)/32\), so the lower bound \(-s m\varphi(n)/32\) for the matrix leaves \(s m\varphi(n)/16\) for error.

On the untwisted diagonal the small range is bounded and \(D^{1/2}/R^{2/3}\to0\) handles the rest.
The distinction between (3) and (4) is necessary.
For a moving label \(p\) of a nonzero vector \(v_j\), (11) gives
\[
 T^{(D)}_{pp}=\frac{p^2}{T_*(p+p')}\sum_{i\mid W}\frac{(v_j)_i^2}{i}
 \asymp R/T_*\longrightarrow\infty,\qquad T_{pp}=0 .
\]
This respects (3) and precludes reading (4) as uniform convergence over all powers.

### One sign choice and the normalized integral

The independent variables are the pair signs.
Summing first over \(i\) gives bounds \(\sqrt{2QDR/T_*}\sum_i|(v_j)_i|\) and \(\sqrt{2D/(RT_*)}\sum_i|(v_j)_i|/i\) per pair for the two real coefficients.
Hence the squared sums are bounded by \(CDR\) and \(CD/R\) with common \(C>0\) independent of \(\kappa,D,t\).
For \(V=\sum x^2>0\) the product of the hyperbolic cosines is at most \(\exp(u^2V/2)\).
Exponential Markov with \(u=y/V\) and both tails gives \(2\exp(-y^2/(2V))\), and \(V=0\) gives no error.
At \(y=D/16\) and \(y=C'\log D\) the respective exponents are at least
\[
 \frac{\log D}{512C\kappa},\qquad \frac{(C')^2\kappa\log D}{2C}.
\]
Taking \(0<\kappa\le1/(3584C)\) and then \(C'\ge\sqrt{14C/\kappa}\) makes both exponents at least \(7\log D\).
The probability of any failure in either test anywhere on the mesh is at most \(4\lceil D^5\rceil D^{-7}<1\) for large \(D\).
No independence between tests is needed.
There are \(O(\sqrt D)\) terms, so even the larger derivative is \(O(D^{1/2+3/4+1})=O(D^3)\).
The mesh error is \(O(D^{-2})\).
The unweighted supremum is therefore at most \(D/8\) before adding the fixed part, which costs at most another \(D/8\) eventually.
The weighted supremum including that part is \(O(\log D)\).
The factor \(2/D\) in \(w\) gives both bounds on the density and the exact moments by cosine orthogonality.
The constant term integrates to one, and all prior deterministic estimates hold for this choice.

For (14) the normalized integral equals
\[
 -D^{-1}\sum_{k\ge1}\rho^k\beta_{ak}\cos(2\pi kt)/k .
\]
This includes \(\rho=0\) and, by the same domination, \(\rho=1\).
Bounding the harmonic sum through \(\deg w\) gives \(O(D^{-1/4}\log D)\) uniformly, with an empty sum for \(a>\deg w\).
The unnormalized sum on \(x_j=j/D\), \(1\le j\le D\), with \(a=D,t=1/2,\rho=1\) equals \(D\log 2\), illustrating the last qualification.

### Dependency and source findings

I found the source support sufficient for these uses.
I checked the following interfaces directly and then compared the corresponding earlier findings.
No earlier verdict supplies the new simultaneous construction.

* G0910 v5 uses the circle coefficient from G0917 v2 with two real moments, as checked in [R1237](Yin_R_G1237_v1.md#finding) and [R1143](Yin_R_G1143_v1.md#finding).
  The radial calculation above verifies the extension to arbitrary powers and conductors.
  In G0910 v6 the common prime forces distinct frequencies in the same two-term block to have opposite signs, giving the stated positive interaction for a finite list, consistent with [R1241](Yin_R_G1241_v1.md#finding).
  This is a comparison only.
* G0147 v7 supplies the exact-order sum and the elementary divisor bound used above, consistent with [R1257](Yin_R_G1257_v1.md#finding).
  For attribution of the primitive sum convention I used the recorded identification with Tóth, Tot12b v2, p. 1, (1)–(2) in [R1527](Yin_R_G1527_v1.md#ramanujan-weights-and-progression-errors) and [R1544](Yin_R_G1544_v1.md#source-completeness-earlier-findings-and-limits).
  I did not reopen Tóth or assume squarefreeness.
  For the congruences I checked [Hungerford, III.2.25–26, pp. 131–132](../../literature/pdf/Hun74.pdf#page=157), including the integer specialization to pairwise coprime positive moduli and uniqueness modulo their product.
* For G0147 v134 (3) I checked [Kedlaya, Spring 2007, Theorem 4, p. 3](../../literature/pdf/Ked07.pdf#page=3) and accept the prime count at modulus one, \(A=3,\epsilon=1\), at statement scope.
  It places the \(r\)-th prime at \(O((1+r)^2)\).
  Partial summation gives \(\sum_{p\le x}1/p=\log\log x+O(1)\) since the integrated error is bounded by a constant times \(\int_2^\infty dt/(t\log^3t)\).
  The factors decrease with \(p\), and their logarithms are \(2/p+O(p^{-2})\), proving the asserted squared logarithm for any \(r\) distinct primes, here \(r\le K\).
  This agrees with [R1387](Yin_R_G1387_v1.md#finding).
  No effective threshold from that theorem is needed.
* In G0219 v9 each prime contributes at most \(2N\) to \(\binom{2N}{N}\) because each valuation floor difference is at most one.
  Comparison with \(4^N/(2N+1)\) gives the lower prime count.
  The product over \((N,2N]\) divides the binomial coefficient, so dyadic summation bounds \(\sum_{p\le x}\log p\ll x\).
  Splitting at \(\sqrt x\) gives the upper count.
  With lower and upper constants \(c,C>0\) for \(x/\log x\), take fixed \(Q>2C/c\) and \(R\ge Q\) sufficiently large so \(cQ/2-C>0\) gives the required interval count, consistent with [R1457](Yin_R_G1457_v1.md#finding).
  No algebraic-unit hypotheses enter this estimate.
* I checked [Hoeffding, printed p. 13, (1.1)–(1.4)](../../literature/pdf/Hoe63.pdf#page=2) and [Theorem 2, printed p. 16, (2.6)](../../literature/pdf/Hoe63.pdf#page=5).
  The independent centered terms have widths \(2|x|\), so the squared widths sum to \(4V\) and the two tails give the stated exponent.
  This is attribution for the local sign proof.
  I did not re-audit the general proofs of the prime number theorem in progressions or Hoeffding's inequality.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Circle definitions](../../claims/Yin_C_G0910_v13.md#notation) | Singular kernels, probability length, powers, conductors and both normalizations. |
| [Finding](#finding) | [Common density](../../claims/Yin_C_G0910_v13.md#statement) | All fixed data, all sufficiently large integers, simultaneous (1)–(3), diagonal exception and the precise convergence and inequalities in (4). |
| [Finding](#finding) | [Fourier identities](../../claims/Yin_C_G0910_v13.md#identities) | Radial limit, (5), exact-order sums, prime powers, divisor and totient bounds. |
| [Finding](#finding) | [Matrix](../../claims/Yin_C_G0910_v13.md#matrix) | (6)–(8), inversion, positive definiteness, both divisibility regimes and lower bounds in (4). |
| [Finding](#finding) | [Linear correction](../../claims/Yin_C_G0910_v13.md#linear) | (9)–(10), prefix, choices before fixing the support, all intersections with the dilations and protected values. |
| [Finding](#finding) | [Realization](../../claims/Yin_C_G0910_v13.md#realization) | Prime supply and pairing, (11)–(13), both spectra, mixed and high ranges, uniform slack in (2)–(3) and fixed-pair limit. |
| [Finding](#finding) | [Signs](../../claims/Yin_C_G0910_v13.md#signs) | Common sign choice, squared sums, thresholds, mesh, positivity and Fourier normalization. |
| [Finding](#finding) | [Dilated logarithms](../../claims/Yin_C_G0910_v13.md#uniform) | All powers, angles and radial endpoints in (14) and the distinction from point sums. |
| [Finding](#finding) | [Circle interaction](../../claims/Yin_C_G0910_v5.md#energy) | Kernel and real-moment calculation only. |
| [Finding](#finding) | [Kernel coefficient](../../claims/Yin_C_G0917_v2.md#angular) | Nonconstant coefficient used in the v5 calculation. |
| [Finding](#finding) | [Finite blocks](../../claims/Yin_C_G0910_v6.md#frequency) | Positivity for distinct powers as comparison only. |
| [Finding](#finding) | [Primitive sums](../../claims/Yin_C_G0147_v7.md#sampling) | Exact-order character formula and divisor bound at arbitrary positive exponent. |
| [Finding](#finding) | [Prime product](../../claims/Yin_C_G0147_v134.md#divisibility) | (3) for distinct primes and its application to the primes of the least common multiple. |
| [Finding](#finding) | [Prime interval](../../claims/Yin_C_G0219_v9.md#selection) | Opening binomial proof for all sufficiently large real interval parameters. |
| [Finding](#finding) | [Prime count](../literature/Ked07/Yin_U001.md#siegel-walfisz) | Theorem 4 at modulus one and exponent three in the product bound. |
| [Finding](#finding) | [Integer congruences](../../literature/pdf/Hun74.pdf#page=158) | Corollary III.2.26 for the representative choices and unit lifting. |
| [Finding](#finding) | [Independent tails](../literature/Hoe63/Yin_U001.md#independent-sum) | Theorem 2 applied to the two signs of a centered sum, as attribution. |
