---
author: Yin
---

# Independent review of discriminant bounds for Hankel divisibility of an integral radical

<a id="finding"></a>
## Finding on C0858 v5

At 2026-12-12T18:58 UTC I found the full argument of [C0858 v5](../../claims/Yin_C_G0858_v5.md#scalar) mathematically sound at its stated scope.
I recommend acceptance of (1)–(9) with the qualifications below.
The source checks identify two attributions to add for (2) and the invariant-factor comparison.
Both steps have sufficient local proofs.
This finding makes no adoption decision.

I reviewed the working file with SHA-256 `342BD8F1DF73202B9DD9E931B439C04BA121C97C692F91A1924A78F6D4F153B5` as a separate reviewing agent for Yin.
I had no part in development or repair and received no proposer discussion or prior verdict.
I checked the statements, proofs and necessary input arguments before comparing earlier findings.
I independently checked the relevant parts of [C0858 v4](../../claims/Yin_C_G0858_v4.md#hankel), SHA-256 `E54C14F32758C826D3D8BADD641F0AB7497090F8049CBF8659ADD6268AAA00D1`, without using the parallel review.
The checks below are mathematical, with small arithmetic examples included to test the boundaries.

### Hypotheses, normalization and the v4 examples

For the pair, division by \(B\) is integral at zero and the chosen root has constant term one.
Integrality of that root is an assumption.
In v4 (1), at \(p\mid b\) the exponent prime to \(p\) can be removed by coefficient recursion.
For \(q=p^{v_p(b)}\), Frobenius recovers a local root modulo \(p\) by extracting the coefficients of indices \(qn\).
Each successive \(p\)-th powering gains at least one digit, also at two.
Conversely a witness leaves a quotient \(1+p^{v_p(b)+1}Z\) with \(Z(0)=0\), and the binomial coefficient after scaling has valuation \(k-v_p(k!)\ge1\) for \(k\ge1\).
The witnesses at all prime divisors of the exponent thus suffice for global integrality of the unique constant-one root over the rationals.
This matches [Pomerat and Straub, arXiv:2406.12010v1, Theorem 1.1 and Proposition 1.2, pp. 1–2](https://arxiv.org/pdf/2406.12010v1#page=1).

In v4 (2) the coefficient map from \(U_t(x)U_t(-x)=U_{t+1}(x^2)\) is a square in the corresponding coordinate plus twice an integral polynomial.
It fixes integral inputs modulo two and gains one digit on differences already divisible by two.
Thus \(t\ge J\ge j\) gives \(U_t\equiv U_J\bmod 2^{j+1}\), sufficient for the three witnesses in v4.
The degree hypothesis gives full simple orbits, and their different positive measures \(2^t\mu\) exclude intersections.
Consequently \(S=F\) is squarefree with unit endpoints and the logarithmic derivative of \(Y_{\rm prod}^b=F/U_J^b\) has residues \(1-b,1,\ldots,1\) by levels.
The ratio in v4 uses \(S=U_TU_J\) and residues \(1,-1\).
This use needs no simple reduction.
The v4 dyadic profile explicitly assumes squarefree reduction modulo two.
I do not use its explicit ranks, Padé construction or reduction from zero infimum.

For (3), \(T=bSf'/f\) has integral Taylor coefficients and is a polynomial of degree at most \(n-1\) by clearing the simple poles.
Hence all embeddings give the same polynomial and permute the corresponding pole data.
A rational germ over \(\mathbb Q_p\) would give a rational identity after clearing denominators and force \(c_i=b\operatorname{ord}_{\alpha_i}f\) in a splitting field.
The exclusions in (3) rule this out.
For the pair \(T=A'B-AB'\).
The unit endpoints make every root a local unit and eliminate the leading-coefficient contribution to both discriminant formulas.
Thus \(D_p=\sum_i\delta_i=2\sum_{i<l}\rho_{il}\), and squaring the product of the Vandermonde row bounds gives exactly \(D\le n^n\exp(2(n-1)m(S))\).
Total measure adds on \(AB\).
The degree-one conventions are consistent, although (3) would then already contradict integrality of \(f'(0)\).

### Disks and averaging in (4)

Primitive rescaling leaves \(Z\) unchanged, and \(ZUV\) is polynomial even with common factors.
Translate and scale over a finite extension for rational \(t>t_i\).
The other centers are outside, and for each zero of \(U,V\) the strict comparison to the radius stabilizes near \(t_i\).
A zero on the limiting boundary stays outside and a zero at the center stays inside.
For different centers both chosen radii are strictly smaller than their mutual distance, so the counts satisfy \(\sum_{i\in I}|k_i|\le a\) before taking limits.

The two geometric expansions converge in the scaled Laurent algebra since their respective ratios have norm below one.
After normalization the minimal terms reduce to a nonzero Laurent polynomial, proving multiplicativity and agreement with the rational Gauss valuation on the quotients used here.
Only inner zeros contribute to the \(y^{-1}\) coefficient of the logarithmic derivatives.
That coefficient in \(Z/S\) is \(bk_i-c_i\ne0\) on \(I\), proving nonvanishing.
Its valuation bound includes \(-t\), canceled exactly by the center factor in \(w_{i,t}(S)=t+\delta_i\).
Integral translation and contraction can only increase the Gauss valuation of the polynomial \(ZUV\), whose original valuation is \(v_G(Z)\).
Continuity for the two polynomial weights now gives
\[
 v_G(Z)\le\delta_i+w_i(U)+w_i(V)+v_p(bk_i-c_i).
\]
No disjointness of closed disks at the limiting radii is needed.
If \(D_p=0\), translation at radius one is invertible integrally and \(w_i(U)=w_i(V)=0\).
Some \(i\in I\) has \(|k_i|\le a/u\), and the valuation of the nonzero rational integer is integral even in a ramified extension, giving the floor in (4).

The uniform test vector costs at most \(2D_p/u^2\) since the diagonal and the ordered off-diagonal sums each cost at most \(D_p\), including when centers outside \(I\) determine the radii.
A minimum exists by compactness.
Moving mass in either direction between positive coordinates equates their potentials, with common value \(E\) by averaging.
This also holds for singleton support and requires no uniqueness.
For integral \(\beta\) write \(q_l=\min(t_l,v_p(\beta-\alpha_l))\) and maximize \(q_i\) on that support.
For each other supported \(l\), both distances in valuation to \(\beta\) are at least \(q_l\), hence \(\rho_{il}\ge q_l\).
Also \(t_i\ge q_i\), giving \(\omega^\top q\le (M\omega)_i=E\).
For a nonintegral zero the increment from the unit disk is zero.
Factoring with the leading coefficient therefore bounds the primitive polynomial increments by \(aE\) in total.
The remaining integer has absolute value at most \(C+ba\) and is a unit if \(p\mid b\) and \(p\nmid c_i\).
This proves all variants including constant \(U,V\), an empty distance list and unselected zero residues.

For a test with unequal weights let \(P_s=1-sx+x^2\), \(A=P_{11}\), \(B=P_{79}\), \(b=2\).
The quotient is one modulo four and is an admissible radicand.
At three the two quadratic discriminants have valuations two and four and the pairs reduce to different centers.
Thus \(M\) has constant diagonal blocks of values one and two and zero cross entries.
The cost at first-block mass \(z\) is \(z^2+2(1-z)^2\), minimized at \(2/3\), giving \(E=2/3\le 2D_3/16=3/4\).
The mass can concentrate on just one index of each pair.

### The rectangular matrix, Smith bounds and all primes

The coefficient of \(x^{r+1+i}\) in \(fV\) is \(\sum_j a_{i+j+1}v_j\).
The first unit coefficient of \(V\) survives truncation and multiplication by \(f\), so both \(V\) and \(U\) are primitive even if \(V(0)=0\).
Substitution of \(U=fV-W\) cancels \(bSf'V^2-TfV^2\) and gives both signs in (5).
Differentiation loses at most one power of \(x\) and preserves divisibility.
Thus the defect vanishes modulo \(p^s\) below \(h+r\).
Its degree is at most \(2r+n-1\), strictly below \(h+r\) for the asserted window, including \(r=0\).
It equals the nonzero \(ZUV\), so \(s\le v_G(Z)\).
With \(a\le2r,\ u=n\), (4) gives exactly \(4rD_p/n^2\) on the first line of (6) and \(C+2br/n\) inside the logarithm on the second.
An exact kernel would admit a primitive vector at every precision, impossible by (6).
Full rank gives \(G_m>0\).

For the rectangular matrix the last \(m-r\) Smith input directions and the first \(r+1\) coordinate directions have dimension sum \(m+1\).
A nonzero intersection vector can be scaled to be primitive, and the unimodular input and output changes preserve the minimum coordinate valuation.
The image has valuation at least \(e_{r+1}\) and \(m+n-1\ge r+n\), giving the asserted bound, trivially also at exponent zero.
The observation at line 213 generalizes this intersection argument to any chosen \(r+1\) columns.
A precision bound for those particular columns is still needed to conclude a numerical bound.
Here the initial columns give precisely the shifted block of (6).

Expansion in both directions under unimodular operations preserves each minor ideal.
The ideal of maximal minors has valuation \(\sum_i e_i\) by diagonalization.
Summing \(4rD_p/n^2\) gives \(2D_pm(m-1)/n^2\), with the other terms \(O_{S,b,C,p}(m\log(2m))\).
Only finitely many \(p\mid D\) incur these errors.
For the other primes the sum of the weighted floors is bounded above by including every prime power up to \(C+2br/n\) at each \(r\).
I checked [Ked07, Spring 2007, Theorem 4, p. 3](../../literature/pdf/Ked07.pdf#page=3) and its source unit.
At modulus one the reduced class includes all integers and \(\varphi(1)=1\), so the von Mangoldt sum gives \(\psi(x)=x+o(x)\).
The arguments sum to \(Cm+bm(m-1)/n\).
A fixed initial segment and an arbitrarily small relative error thereafter give \(o(m^2)\) for fixed data.
This proves the coefficient \(b/n\) in (2), without summing a prime-dependent error over moving primes.

### The fixed-prime determinant and v4 (4)

I checked the following chain directly for the shift starting with \(a_1\).
For a reduced normalized rational series \(U/V\), reversing the denominator and padding to \(k=\max(\deg U,\deg V)\) gives a monic recurrence of length \(k\) on this shift.
Conversely a monic recurrence of length \(d\) makes the product with the reversed polynomial vanish in degrees above \(d\), so reduced numerator and denominator degrees are at most \(d\).
This handles polynomial parts and rank zero for constants.
Integral coefficients exclude poles in the open unit disk by convergence and coprimality.
The constant-one denominator then has integral coefficients by factoring, as does the numerator.
This argument works over every \(\mathbb Q_p\).

A monic annihilator modulo \(p^s\) lifts along with its initial values to an integral rational approximation, keeping \(a_0\).
The preceding paragraph gives the converse.
In the finite-generation case the first \(k=\dim_{\mathbb F_p}(M_s/pM_s)\) shifts span the quotient by cyclicity.
Iterating the span equality modulo \(pM_s\) through \(p^s=0\) gives generation in \(M_s\).
The next shift gives a monic relation of degree \(k\), and any smaller degree contradicts the quotient dimension.
Hence \(k=r_s\), and the first \(k\) coordinates detect every vector by that same recurrence.
Finite \(r_s\) itself implies finite generation.

For any finite block at precision \(t\), its column image modulo \(p^t\) needs exactly as many generators as there are Smith exponents below \(t\).
Each surviving diagonal summand contributes one dimension modulo the image's own multiple by \(p\).
An integral minimizing approximant has the same reduced image and at most \(r_t\) nonzero diagonal entries in characteristic zero.
Thus the number of exponents at least \(t\) is at least \((m-r_t)_+\) for either block with \(m\) columns, also when \(r_t=\infty\).
Summation gives \(B_f(m)\le v_p(G_m)\) and the v4 determinant lower bound.
At a finite \(h=r_s\) the first \(h\) shifts generate \(M_t\) for \(t\le s\) and the first \(h\) coordinates detect it by reduction of the recurrence.
The square counts below \(t\) equal \(r_t\), all \(h\) exponents are below \(s\), and later positive parts vanish.
This proves exactness, including \(h=0\).

Over a field, after a nonsingular leading block of size \(k\) the monic orthogonal \(Q\) of degree \(k\) exists by that block.
For a nonrecurrent sequence let \(j\ge k\) be the first index with \(\ell(X^jQ)\ne0\).
In the indicated monic basis through degree \(j\), the mixed indices are at most \(j-1\) against \(Q\).
In the remaining block \(\ell(X^{d+e}Q^2)\) vanishes for \(d+e<j-k\) and equals \(\ell(X^jQ)\) at equality.
This gives a larger nonsingular leading block even starting at zero.
It agrees with [BNZ22, arXiv:2205.02145v3, §2.2, Corollary 2.3, pp. 4–6](../../literature/pdf/BNZ22.pdf#page=6) over either field at index \(h-1\) for \((f-f(0))/x\).

If all ranks are finite, boundedness would force eventual zero determinants, contradicting this criterion.
Between successive distinct positive ranks the normalized budget is \((dh-c)/h^2\) with \(d,c\ge0\), whose derivative has sign given by \(2c-dh\).
Its minimum is at an endpoint, so unbounded exact ranks suffice for the liminf.
If the first infinite rank is at \(s=1\), reduction already gives arbitrarily large unit determinants.
Otherwise let \(k=r_{s-1}\) and lift its monic annihilator \(Q\).
The sequence \(p^{1-s}Q(L)^2a\) is integral and nonrecurrent modulo \(p\), since a lifted recurrence times \(Q^2\) would contradict \(r_s=\infty\).
The triangular basis change in v4 puts \(p^{s-1}\) in both cross blocks and factors it from the lower block with this new sequence.
The inverse of the leading block costs at most \(s-2\) digits by exactness at \(k\), so the correction is divisible by \(p^s\), also for an empty leading block.
Arbitrarily large nonsingular reductions of size \(t\) give valuation \(B_f(k)+(s-1)t=B_f(k+t)\).
Both normalized liminfs then vanish.

Thus the v4 equality of liminfs applies to (3).
The upper bound for \(B_f\) from the rectangular block now gives the second part of (1) at each fixed prime.
The indices can depend on that prime.

### What the last rows leave open

In the last \(m-i+1\) square Smith directions the extra rows leave dimension at least \(m-i-n+2\).
Adding the first \(i+n-1\) rectangular directions gives dimension sum at least \(m+1\) in the stated range.
On a primitive intersection vector the square image has valuation at least \(e'_i\), even if infinite, and the rectangular image has valuation at most \(e_{i+n-1}\) since a retained input coordinate is a unit.
The images agree up to zero rows.
This proves the interlacing direction and finiteness of the first \((m-n+1)_+\) exponents.
Their sum is bounded by the sum of the corresponding last rectangular exponents, hence by \(v_p(G_m)\).
Taking all primes proves the integer divisibility and the smaller-minor formulation, with divisor one for size zero.

The coefficient calculation in (5) before the degree comparison works also for \(h=m,\ r=m-1\).
The degrees still available modulo \(p^s\) run from \(2m-1\) through \(2m+n-3\), exactly the range in (7), empty at \(n=1\).
For \(b=2,\ A=P_6,\ B=1\), the congruence \(A\equiv(1-x)^2\bmod4\) gives an integral root.
At two the root distance valuation is \(5/2\) since \(D=32\).
The closed disks at the limiting radius coincide, \(M\) is constant \(5/2\), and \(E=2D_2/2^2\) even if all mass is placed at one of the two indices.
The first four nonconstant coefficients are \(-3,-4,-12,-44\) by squaring.
For \(m=2\) the three minors are \(20,84,32\), so \(\Delta_2=20\) and \(G_2=4\).
At five the square relation \((1,-2)\) gives \(V=x-2,\ U=7x-2\) and \(P_*=40x+50x^2-14x^3\equiv x^3\bmod5\).
Here \(L_5(1)=0\), so the shorter window really can fail to give (6).
This tests the limitation of the argument without suggesting an asymptotic lower bound for the residual.

### The scaled crossing and (8)–(9)

Here the bases are reciprocals of the polynomial zeros, one signed list for \(A/B\).
For a constant-one member the sum of the positive logarithms of its base moduli equals its total logarithmic measure by the root formula.
For \(|\alpha|>1\) and \(|z|=1\) one has \(|1-\alpha z|=|\alpha|\,|1-z/\bar\alpha|\).
For circle factors the radial logarithmic series converges in \(L^2\) by square summability and has the asserted pointwise limit off the zero.
Thus the positive coefficients are \(-c_l/2\) and \(2W^2=\|c\|_2^2\).
The factors in \(D_1,D_2\) have no poles on the closed disk and have constant term one.
The three squared norms in (9) individually equal \(e^{2m(A)}-1,e^{2m(B)}-1,e^{2\eta}-1\).
Each norm is at most \(3\sqrt\eta\) for \(0\le\eta\le1\), including a constant member.

Successive cancellation in the integral series fixes each \(u_l\) by the negative of its next coefficient.
Logarithms give \(c+r=bJu\), and the convolution of the divisor kernels at dilation \(a\) is \(a^{-1}\sum_{d\mid a}\mu_{\rm M}(d)\).
Hence \(K(c+r)=bu\).
Positive \(\eta\) gives an exterior base, and coprimality prevents cancellation of its interior divisor in \(R\).
With no crossing, inversion bounds \(|r_l|\) by \(b(1+\log l)/2\).
The resulting exponential on the open disk would be zero-free and holomorphic and agree meromorphically with \(R\), a contradiction.

For the entrywise absolute matrix, on \(j\ge k^2/N\) the weighted row sum is at most \(\sqrt{j/N}\sum_{a<N/j}a^{-1/2}\le2\).
In a fixed contributing column the prefactor is \(k^{3/2}/N\).
For \(j\ge k\) use \(j\ge N/(2a)\), giving weighted sum at most \(\sqrt2\).
For \(k^2/N\le j<k\), distinct \(a,a'\le N/k\) have spacing \(N|a-a'|/(aa')\ge k^2/N\) in \(j\).
The sum of \(j^{-1/2}\) is at most \((\sqrt N/k)\sum_{i\le N/k}i^{-1/2}\le2N/k^{3/2}\).
Weighted Cauchy–Schwarz gives norm at most \(\sqrt{2(\sqrt2+2)}\).
Below the cutoff the same spacing permits at most one entry per column.
Each dyadic block has row sum at most two and column sum at most \(2K_0/N\).
Summing \(2\sqrt{K_0/N}\) gives at most \(2/(1-2^{-1/2})\).
In particular ten bounds the whole norm and that of the transpose.

The signed identity follows from \(-xD_1D_2R'/R=x(D_1D_2'-D_1'D_2)\).
The weights \(\mu_{\rm M}(N/l)/N\) yield \(Kr\) at \(N\) and the matrix term with \(k\) on the \(r_k\) coordinate.
The linear term costs at most \(6\sqrt{\zeta(2)\eta}\).
Bounding \(|k-j|\) by \(k+j\) costs at most \(180\eta\) by the two matrix orientations.
Thus
\[
 b/2\le 8\sqrt\eta+180\eta+3\sqrt\eta\,\|Mr\|_2 .
\]
For instance \(\eta_0=10^{-4}\) suffices for absorption since \(b\ge2\), giving \(\|Mr\|_2\ge b/(12\sqrt\eta)\).
This excludes \(N=1\) in that range and uses only \(l<N\) in the matrix.

On that prefix \(u=K(c/b)+Kr/b\) differs from \(K(c/b)\) by less than \(1/2\) in each coordinate.
Integrality gives the factor two, including zero coordinates.
For \(g=\gcd(v,w)\), the absolute row Gram entries of \(K\) and column Gram entries of \(J\) are bounded respectively by
\[
 (vw)^{-1}\sum_{d\mid g}d^2,\qquad
 vw\sum_{\operatorname{lcm}(v,w)\mid a}a^{-2},
\]
both at most \(\zeta(2)g^2/(vw)\).
I checked [LR17b, arXiv:1408.2334v1, (5) and Theorem 5, pp. 3–5](../../literature/pdf/LR17b--arxiv.pdf#page=5) and its source unit.
The sawtooth \(\{t\}-1/2\) has zero mean and coefficients \(-1/(2\pi i j)\) for \(j\ne0\).
Matching frequencies at indices \(wj/g,vj/g\) gives inner product \(g^2/(12vw)\).
Use the full sum under the maximum with the \(h\) distinct positive indices in increasing order and absolute test coefficients.
This bounds the unnormalized Gram forms by \(O(L(h)^2)\) times the squared Euclidean norm independently of the largest index.
Small \(h\) follows directly from entry bounds.
The extra \(1/h\) in the source's different display (4) is never used.

Each restricted operator thus costs \(O(L(h))\).
For \(h>0\), \(\sqrt h\le\|u\|_2\ll L(h)X\) implies \(h^{1/4}\ll X\), hence \(L(h)\ll L(X)\).
It follows that \(\|Ju\|_2\ll L(X)^2X\), also for empty support.
Now \(r/b=Ju-c/b\) on the prefix, so \(\eta^{-1/2}\ll XL(X)^2\).
Use \(X\le\sqrt2 W/b\) and \(L(Ct)\ll_C L(t)\) for fixed \(C>0\) to obtain the first bound of (8).

For a scale check take \(b=4,\ A=P_{11}P_{12},\ B=P_3P_{20}\).
The traces match modulo eight in the pairs \((11,3)\) and \((12,20)\), giving the witness one for the ratio.
In this example \(r_1=\sqrt{117}+\sqrt{140}-\sqrt5-\sqrt{396}\) lies between \(0.51\) and \(0.52\).
The second coordinate \((Kr)_2\) is half the same signed sum with respective multipliers \(10,11,2,19\), hence below \(-72\).
These comparisons follow by enclosing each square root between consecutive multiples of \(10^{-4}\) by squaring.
The first crossing is two at the required scale and one at threshold \(1/2\).
This only tests the normalization outside the small-measure regime.

For the degree cost use the monic reversal of each nonconstant member, whose roots are the bases.
The estimate in C0147 v45 (2) is proved again in v5, extending the calculation to torsion and degree one.
Conjugation of the reflected list preserves the squared moduli of its power sums.
At \(0<t<1\) absolute convergence permits summation over ordered pairs.
The smoothing inequality follows from
\[
 |1-tz|^2-t|1-z|^2=(1-t)(1-t|z|^2).
\]
The mixed inside-outside reflection bound is equality and the two same-side cases follow by the disk inequality, inverting both exterior points when necessary.
For a member \(Q\) of degree \(l\) the ordered distances contribute \(-\log|\operatorname{disc}Q|\le0\), each exterior logarithm occurs \(2(l-1)\) times, and the smoothing loss is \(-l(l-1)\log(t)/2\).
This proves the displayed estimate with \(\eta\) in place of each member's measure.
For \(t=e^{-1/l}\) the diagonal is \(O(l\log(2l))\), \(t^k\ge e^{-1}\) through \(l\), and \(l^2\sum_{k>l}k^{-2}\le l\).
The triangle inequality gives \(W^2\ll n\log(2n)\).
Thus \(L(W/b)\ll L(n)\) and squaring the first bound of (8) gives exactly \(b^2\ll\eta n\log(2n)L(n)^4\).

### Source completeness and limits

I accept the stated modulus-one prime number estimate and the mean-zero full-sum specialization of the maximal inequality at statement level.
I checked the cited editions and applications, without auditing their source proofs.
The v4 root test and field criterion also have direct proofs.
For the level congruence I checked [Dim19, arXiv:1912.12545v1, Lemma 2.1 and Proposition 2.2, pp. 3–4](../../literature/pdf/Dim19.pdf#page=3) for the reversed mod-four case.
The general iteration is supplied locally.
The one-letter Hankel convention in BR10 applies to the shifted series, and [Hun74, IV.6.12, p. 225](../../literature/pdf/Hun74.pdf#page=251) orders nonunit invariant factors by divisibility over a PID.
Here the matrix counts include unit pivots and allow zero pivots of infinite valuation, as verified by the local diagonalization.

Two established results lack direct attribution in the fixed v5 text.
For line 50 I checked [Mahler, Mah64, Lemma 1 and Theorem 1, pp. 257 and 261](../../literature/pdf/Mah64--reprint.pdf#page=6) for the squared determinant inequality and degree \(n\ge2\) with the full leading coefficient.
For lines 249–254 I checked João Filipe Queiró, [*Axioms for invariant factors*, Portugaliae Mathematica 54 (1997), 263–269, §3, p. 267](https://www.emis.de/journals/PM/54f3/pm54f302.pdf#page=5).
Its submatrix divisibility over an elementary divisor domain specializes to deletion of \(n-1\) rows and zero columns over \(\mathbb Z\) or \(\mathbb Z_p\).
Section 1 also gives the determinantal-divisor convention with zeros appended.
These citations identify the known inequalities and add no unproved premise.
The responsible author should carry both references into the source attribution for v5 and register the Queiró reference in the bibliography, where I found no entry.
Those edits are outside this review.

For the analytic conventions I checked [GMR18, arXiv:1512.05444v2, §2, pp. 2–3](../../literature/pdf/GMR18.pdf#page=2) at \(z_0=1/\alpha\) after division by the factor's value at zero, [Keh25, Lemma 5.27, p. 55](../../literature/pdf/Keh25.pdf#page=55) on the closed span of the exponentials, and the [weighted Schur test, Tec24, Exercise 7.2, Lemma 0.1](https://www.iaa.tu-bs.de/konmerz/ws2324/ha/exercises/hw7.pdf#page=1) for counting measure with exponent two and weight \((w_k/w_j)^2\).
Only the individual reflection identity of C0917 v5 and the formal cancellation of C0147 v180 are used.
Neither equal degrees nor a rationality hypothesis on the root is needed there.
C0909 v7 supplies the model for the crossing calculation, whose changed threshold and constants were checked above.

After forming my findings I compared the relevant portions of [R1483](Yin_R_G1483_v1.md#finding), [R1439](Yin_R_G1439_v1.md#finding), [R1162](Yin_R_G1162_v1.md#finding), [R1297](Yin_R_G1297_v1.md#finding), [R1350](Yin_R_G1350_v1.md#finding), [R1126](Yin_R_G1126_v1.md#finding), [R1076 v4](Yin_R_G1076_v4.md#pade-minimum-rank-whole) and [R1074](Yin_R_G1074_v1.md#hankel-all-place-whole).
I found no conflict at the interfaces used, circularity or unresolved mathematical premise.
No earlier verdict is extended to new arguments.
The bounds are for fixed inputs as \(m\) grows, except for the absolute estimates with their stated ranges.
There is no all-prime square determinant estimate here, no synchronization of nonzero minors with an analytic estimate and no degree-independent gap from (8).
This review covers neither later revisions nor completion of the [common Lehmer contract](../../tasks/Yin_T_G0002_v1.md#contract).

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Scalar bounds](../../claims/Yin_C_G0858_v5.md#scalar) | Entire statement and reasoning for (1)–(3), both classes, rank, discriminant, nonrationality, examples and order of limits. |
| [Finding](#finding) | [Local estimate](../../claims/Yin_C_G0858_v5.md#local) | Both bounds of (4), all selected subsets, ramification, disk limits, Laurent coefficients, averaging and unit improvement. |
| [Finding](#finding) | [Finite matrix](../../claims/Yin_C_G0858_v5.md#finite) | Complete shift, primitive truncation, differential identity (5), degree cutoff, both lines of (6) and full rank. |
| [Finding](#finding) | [Smith summation](../../claims/Yin_C_G0858_v5.md#smith) | Column comparison, minors, fixed-prime estimates, approximation budget, liminf and all-prime asymptotic in (1)–(2). |
| [Finding](#finding) | [Residual rows](../../claims/Yin_C_G0858_v5.md#residual) | Interlacing with singular and empty cases, integer divisibility, (7) and the precise remaining obstruction. |
| [Finding](#finding) | [Scaled crossing](../../claims/Yin_C_G0858_v5.md#crossing) | All of (8)–(9) and proof, Fourier normalization, divisor matrix, integer correction, energy, constants and limitations. |
| [Finding](#finding) | [Root test](../../claims/Yin_C_G0858_v4.md#root-test) | Criterion (1), composite denominators, witnesses and applicability to integral quotients. |
| [Finding](#finding) | [Dyadic product](../../claims/Yin_C_G0858_v4.md#construction) | Construction (2) under its degree and measure assumptions, level separation, integrality, endpoints and residues needed in v5. |
| [Finding](#finding) | [Shifted identity](../../claims/Yin_C_G0858_v4.md#hankel) | Exact statement of (4), rank convention, all precisions, finite-rank equality and fixed-prime liminf. |
| [Finding](#finding) | [Shift modules](../../claims/Yin_C_G0858_v4.md#rank-proof) | Complete proof through (4) in both rank cases, lines 128–189, excluding the subsequent rational multiplier observation. |
| [Finding](#finding) | [Dyadic profile](../../claims/Yin_C_G0858_v4.md#dyadic-profile) | Squarefree reduction hypothesis for comparison only. |
| [Finding](#finding) | [Power digits](../../claims/Yin_C_G0911_v1.md#digits) | Dyadic specialization of (3) and contraction on integral coefficient vectors. |
| [Finding](#finding) | [Normalized denominator](../../claims/Yin_C_G0860_v5.md#integral-rational-denominator) | Open-disk argument and its extension from two to every prime. |
| [Finding](#finding) | [Earlier budget](../../claims/Yin_C_G0858_v1.md#all-place-hankel-budget) | Finite Smith comparison and shifted indexing only. |
| [Finding](#finding) | [Gauss norm](../../claims/Yin_C_G0147_v97.md#denominators) | Multiplicative unit-disk normalization only. |
| [Finding](#finding) | [Euler expansion](../../claims/Yin_C_G0147_v180.md#last) | Successive cancellation and divisor inversion. |
| [Finding](#finding) | [Individual reflection](../../claims/Yin_C_G0917_v5.md#coefficient) | Constant-one factors, boundary modulus and circle logarithms. |
| [Finding](#finding) | [Divisor matrix](../../claims/Yin_C_G0909_v7.md#matrix) | Absolute Euclidean estimate in (6) with no dependence on the index. |
| [Finding](#finding) | [Earlier crossing](../../claims/Yin_C_G0909_v7.md#crossing) | Coefficient identity, divisor summation and small-measure absorption as adapted in v5. |
| [Finding](#finding) | [Integer corrections](../../claims/Yin_C_G0909_v7.md#integers) | Pure quadratic case, restricted Gram bounds and cardinality argument. |
| [Finding](#finding) | [Reflected energy](../../claims/Yin_C_G0147_v45.md#energy) | Ordered-pair proof of (2) and the v5 extension to degree one and torsion. |
| [Finding](#finding) | [Prime weights](../literature/Ked07/Yin_U001.md#siegel-walfisz) | Theorem 4 for the von Mangoldt sum at modulus one, statement and application. |
| [Finding](#finding) | [Gcd matrix](../literature/LR17b/Yin_U001.md#lr17b-u001) | Theorem 5 at full sum for the sawtooth, normalization and arbitrary finite supports. |
| [Finding](#finding) | [Formal rank](../literature/BR10/Yin_U002.md#formal-hankel-rank) | Chapter 2, §1, pp. 30–31, field convention applied to one letter and the shifted series. |
| [Finding](#finding) | [Invariant factors](../literature/Hun74/Yin_U005.md#hun74-u005) | PID convention for nonunit factors and its relation to the matrix counts. |
