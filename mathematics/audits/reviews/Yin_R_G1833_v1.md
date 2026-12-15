---
author: Yin
---

# Independent review of cancellation on a positive proportion of a cyclotomic grid

<a id="finding"></a>
## The density bound and the gap for the whole difference

At 2026-12-15T08:51 UTC I found the full statement of [G0345 v933](../../claims/Yin_C_G0345_v933.md#statement) supported, including (1)–(8), the example for both signs and the limits on the conclusion.
The gap means that for each fixed \(c>0\) there is a \(\delta_c>0\) such that \(\rho\ge c\) implies \(m(P)=0\) or \(m(P)\ge\delta_c\).
I found no unresolved mathematical premise.
The source qualifications below concern the range of the primitive sum in v91 and the precise location of the product formula used in v932.

Yin is the human record author.
I was the separate Codex reviewer, outside proof development and repair, with no collaborator dialogue, proposer defense or prior verdict supplied.
Before inspecting the candidate I verified the SHA-256 of the 20,089 working bytes, lines 1–380 before any decision append, as `C98AAEF2FC0266EA52B123BDC7E22E82A92EF895BDA16F0EC2472F70E83BC17D`.
I read the current rules, assignment, Task decisions and allocation, then the candidate, the needed arguments including v932 and the source statements.
I formed my first findings before consulting the earlier assessments and project review conclusions.
I then compared the applicable findings and bindings, including the separate R1831 that was available by then, and checked further source locators.
The v932 input matched its reviewed SHA-256 `779187C5A09596E16FB96470CBC05930DD91A059D7FA6CDF12B92997109F7998`.
I checked its arguments directly before reading its decision.
I verified that the first 13,991 bytes still have that digest after the decision append.
There was no local erratum file.
This is a mathematical review of v933 and its inputs at the scopes below, with no Claim decision or Task completion assessment.

### Arithmetic of an arbitrary nonempty gcd set

Lifting units prime power by prime power shows that multiplication by units acts transitively on the characters of each fixed order.
Invariance of the indicator makes its Fourier coefficients constant there.
Parseval with the normalized transform gives total squared mass \(\rho\), and subtracting the mean \(\rho t\) removes exactly the order-one term.
For \(1<q\le t^3\) the remainder after complete periods has length \(a=t\bmod q\).
Adding the missing frequencies after this reduction gives total squared sum \(qa\) by orthogonality, hence \(V_q(t)\le tq/\varphi(q)\).
The squarefree divisor sum is bounded by the harmonic sum through \(q\), and the other Euler product is bounded by \(\sum_{n\ge1}n^{-2}\le2\).
Thus the unit average costs \(O(t\log(2t))\).

For \(q>t^3\) and \(0<|k|<t\), reduction of units onto modulus \(v=q/(q,k)\) has equal fibers.
The primitive sum at frequency one is \(\mu_{\rm M}(v)\), since summing it over divisors of \(v\) gives \(\mathbf1_{v=1}\).
This includes nonsquarefree \(v\).
Only the prime power 2 has \(\varphi(p^a)^2/p^a<1\), and its factor is \(1/2\).
Hence \(v>t^2\) bounds every normalized off-diagonal term by \(\sqrt2/t\).
The \(t\) diagonal terms and the \(t(t-1)\) other terms give \(O(t)\), proving (4) after weighting.
This includes \(t=1\), and no estimate assumes \(t\le L\).

### The threshold and the conditional mean

The variance constant \(C_1\ge4\) below can be chosen independently of \(K\) whenever \(2<y\le\sqrt t\).
Choose \(K\ge64C_1\) first.
For \(u\ge C_0\log^2(e/\rho)\),
\[
 \frac{V}{\sqrt u}\le \frac{2}{\sqrt{C_0}}+
                 \sup_{x\ge C_0}\frac{\log(Kx)}{\sqrt x}.
\]
This tends to zero as \(C_0\) increases.
Thus \(u/V^2\) can be made uniformly large, \(V>2\), \(V\le u/2\) and \(V\ge\max(\log u,\log(1/\rho))\).
All later choices require only absolute lower bounds on \(u/V^2\) and \(u\).

The product \(Q\) contains the full powers of its primes, so after fixing \(a\bmod Q\) the remaining coordinates are uniform and independent across primes.
At a single position, averaging over these coordinates leaves exactly a function \(h(d)\in[0,1]\) of \(d=\gcd(a+i,Q)\), of uniform-residue mean \(\rho\).
Linearity suffices for the interval mean even though the positions share residues.
For \(s=1/V\) each local moment of the gcd is at most \(1+\sum_{j\ge1}p^{-(1-s)j}\).
The series is \(O(1/p)\) since \(p^s\le e\) and \(s<1/2\).
The uniform mass of \(d>t^{1/4}\) is therefore at most \(\exp(O(1+V)-u/(4V))\le\rho/8\).

For the remaining divisors the divisibility test for \(d\) and the exclusions for \(Q/d\) enforce the exact gcd, even when \(d\) and \(Q/d\) share primes.
At odd truncation \(r\), a quotient hit by \(k\ge1\) excluded primes has weight \(-\binom{k-1}{r}\), while the next even truncation gives a majorant.
Only the lower truncation needs interval rounding.
There are at most \(2y^r\le2t^{1/4}\) counts per divisor, each off by at most one, giving total error at most \(2t^{-1/2}\) in proportions.
The difference of the two uniform predictions is \(1/d\) times the elementary symmetric sum of degree \(r+1\) in the reciprocals of the primes dividing \(Q/d\).
The sum over \(d\) costs at most
\[
 (1+u)\left(\frac{e(1+V)}{r+1}\right)^{r+1}.
\]
Indeed the reciprocal sum is at most \(1+V\) and each distinct subset contributes \((r+1)!\) ordered terms in the power.
Since \(r+1\ge u/(8V)\), the base can be made at most \(1/2\) with \((r+1)\log 2\ge4V+10\).
The displayed error is then at most \(2e^{-3V-10}\), and together with rounding it is at most \(\rho/8\).
Weighting the lower counts by \(h\) and discarding the large divisors loses at most \(\rho/4\) in all, uniformly in the initial residue.
The empty product \(Q=1\) gives a constant \(h=\rho\).

### Concentration and the sum over gaps

For \(p>t^6\) at most one position can be divisible by \(p\).
Independent replacement preserves every marginal, including the distribution of higher valuations conditional on divisibility.
It loses at most \(t(t-1)/p^2\) in total singleton mass by the factor \((1-1/p)^{t-1}\), and gives mass at most \(\binom t2/p^2\) to multiple hits.
The change at zero is bounded by the sum of those errors.
Summing the resulting total variation bounds costs \(O(t^2\sum_{m>t^6}m^{-2})=O(t^{-4})\), also conditionally on the small primes.
The mean is unchanged since the joint law across primes at each fixed position is unchanged.

With the remaining independent coordinates fixed, changing one prime \(y<p\le t\) affects at most \(2\lceil t/p\rceil\) positions.
Averaging over the same future coordinates preserves the range bound \(4/p\) on the fraction.
For \(t<p\le t^6\) the event of a hit has probability \(t/p\), and on this event the conditional value differs from the no-hit value by at most \(1/t\).
Centering gives an absolute increment at most \(2/t\), and the second moment about the no-hit value bounds the conditional variance by \(1/(tp)\).
The independent replacement groups now cost \(1/t\) per position in range and \(1/t\) altogether in variance.
Thus the largest absolute increment is at most \(4/y\), and the predictable quadratic variation satisfies
\[
 \sum_i\mathbb E_{i-1} X_i^2
 \le 16\sum_{m>y}m^{-2}+\frac1t\sum_{t<m\le t^6}m^{-1}+\frac1t
 \ll \frac1y+\frac{1+\log t}{t}\ll\frac1y
\]
since \(y\le\sqrt t\), giving the asserted absolute \(C_1\).
Any of the prime ranges may be empty.

For \(\lambda=\rho y/(4C_1)\), the bound \(\lambda |X_i|\le\rho/C_1\le1\) permits the stated exponential majorant.
Conditional centering eliminates the linear term and \(1+x\le e^x\) absorbs the variance term.
At \(Z=0\) the negative sum of increments is the conditional starting mean, at least \(\rho/2\).
Iteration therefore costs \(\exp(-\rho^2y/(16C_1))\le t^{-4}\).
Undoing replacement and averaging over the fixed residues proves the probability bound in (3).

In a gap of length \(g\) the possible starting offsets for an empty interval are exactly \(0\le a-j<g-t\) in the lifted period.
Summing over \(t\ge1\) gives \(g(g-1)/2\), and \(\sum g_j=L\) gives the identity for \(J\).
This handles wraparound, a singleton, full occupancy and \(L=1\).
Below \(T_*=\exp(C_0\log^2(e/\rho))\), (4) divided by \((\rho t)^2\) bounds the empty probability.
Its sum is \(O(\rho^{-1}(1+\log T_*)^2)=O(B(\rho))\).
The fourth-power tail adds \(O(1)\), with no factor of \(T_*\) in the short-interval cost.

### Sampling and the positive part of the logarithm

For fixed \(b>0\) the Poisson kernel is bounded and has mass one.
Its denominator is \((1-e^{-b})^2+4e^{-b}\sin^2(t/2)\), giving the stated comparison for \(b\le1\).
An interior root \(\alpha\) of \(W\) has boundary parameter \(w=\bar\alpha\), including zero.
An exterior root gives \(w=1/\alpha\) and constant \(\log|\alpha|\).
On the boundary the radial approximation has an integrable majorant \(O(1)+|\log\|t-t_0\|_{2\pi}|\) near the root at \(t_0\).
Thus the Fourier damping passes to the limit at fixed \(b\), preserving the leading constant and the division by \(L\).
The difference \(|1-e^{-b}z|^2-e^{-b}|1-z|^2=(1-e^{-b})(1-e^{-b}|z|^2)\) is nonnegative for \(|z|\le1\), so the loss is at most \(b/2\) per root, at most \(Lb/2\) in all.
The estimate is used at finite sample values.

For \(T/2<g_j\le T\), the choice \(b=\min(T/L,1)\) gives \(g_j/L\le b\le2g_j/L\) even for a full-circle arc.
On that arc the distance from the initial point is at most \(2\pi b\).
The kernel there is bounded below by a constant times \(1/b\).
By the triangle inequality for circle distance, shifting its center anywhere along the arc changes its value at any argument by at most an absolute factor.
Consequently the first term after integrating costs \(O(Lb^2)=O(g_j^2/L)\).
The other costs \(O(b(\mathcal P_b*v_+)(t_j))\), bounded by the integral in (7) up to an absolute factor since the arc has probability length at least \(b/2\).
The half-open arcs partition the circle, so the constant part of \(v_+\) costs \(O(A_0)\) only once.
Cauchy–Schwarz and the unit mass give the \(L^2\) contraction.
On each dyadic group \(\nu(E_T)=\sum_{I_j\subseteq E_T}g_j/L\le2J/T\), so the sum of square roots is \(O(\sqrt J)\).
This proves (5) for arbitrary nonempty sample sets.

### The actual polynomial and the inputs from v932

The constant terms force even multiplicities of \(z-1\), also in the common monic divisor.
Dividing out the common factors preserves the constant terms, degree difference, ratio and total logarithmic measure.
The resulting degree of \(z^\ell Y\) is \(D-\ell<D\), and reversal in degree \(D\) fixes this term.
Thus \(P\) is monic reciprocal with \(P(0)=1\) even for \(Y=1\).
Here \(D\ge2\), so at least one root is occupied.
Every primitive orbit is present or absent in full, giving precisely the required gcd invariance.
The logarithm \(f=\log|Y/X|\) has mean zero, so \(\int f_+\,d\nu=H\).

For the signed orders \(b_j\) in v932 the translated one-root coefficient is \(-\zeta_j^{-n}/(2n)\) at \(n>0\).
In the recovery kernel the factor \(n\) cancels this denominator up to the factor two.
Each nonzero residue \(h\) has weights \(h,L-h\) and the zero residue has weight \(L\) at frequency \(L\), recovering \(\sum b_j=-2\ell\) there.
Finite Fourier inversion therefore recovers every \(b_j\).
On a rotated grid the two factors in the kernel have mean squares \(L(4L^2-1)/12\) and \(L\).
With the prefactor \(2/L^2\) the mean absolute value is at most two.
Thus \(D\le\sum|b_j|\le4L\|f\|_1=8LH\) by coprimality.
Clearing each \(z\Phi_s'/\Phi_s\) by \(z^L-1\) is integral for \(s\mid L\).
The partial fractions give \(W(0)=-\ell\), degree at most \(L\) and \(W(\zeta_j)=L\zeta_j^{L-1}b_j\zeta_j=Lb_j\).
Since \(b_j\) is a nonzero integer on \(S\), this gives every required sample without a positive lower bound on \(q/L\) in v932.
A singleton coset is always available, and the product estimate over a coset is unused.

For circle roots \(2J_T=\deg T-U_T\) with \(J_T=zT'/T\), hence \(2G=U_X-U_Y\) by the degree relation.
Each summand in \(U_T\) has positive real part inside the disk.
The empty sum gives \(h_T=0\).
Otherwise \(1+U_T/D\) lies in the right half-plane, so the selected logarithm is analytic with bounded imaginary part and real initial value in \([0,\log2]\).
The real part of the mean of its square gives the asserted difference of second moments, and Fatou applies to the nonnegative squared real parts along radii tending to one.
Off the finitely many poles, \(|1+U_T/D|\ge\max(1,|U_T|/D)\).
Consequently
\[
 |W|/L\le (2D/L)\exp(\Re h_X+\Re h_Y)
          \le16H\exp(\Re h_X+\Re h_Y).
\]
Taking \(A_0=\log(1+16H)\) gives \((v_+-A_0)_+\le \Re h_X+\Re h_Y\), proving (8) uniformly in both degrees and all multiplicities.
Since \(J\ge1\), (5) now costs \(O(B(\rho)+\log(2+H))\).
The factor \(z^L-1\) has measure zero, giving the asserted lower bound on \(m(G)=m(W)\) with the term \(+\log L\).

Write \(R=\sigma z^\ell Y/X,\ F=1-R=P/X,\ A=zF'/F\).
Then \(A=-RG/F\) and \(A-G=-G/F\), so the logarithm of their maximum modulus equals \(\log|G|+f_+-\log|F|\) almost everywhere.
All terms are integrable, since \(F(0)=1,\ G(0)=\ell\) and all singularities are logarithmic.
For \(P\) the interior roots in v901 contribute the conjugated inside sum on the boundary, whereas circle roots belong to the outside sum.
For either sum \(U\), \(1+U/D\) has no interior pole or zero and its boundary log mean is \(\log(1+U(0)/D)\le\log2\).
This gives \(\int\log^+(|J_T|/D)\,d\nu\le\log6\) for each of \(P,X,Y\), including constants.
Using \(A=J_P-J_X\) and \(A-G=J_P-J_Y-\ell\) bounds the maximum's log mean by \(\log D+\log3+3\log6\).
Hence the net degree loss is \(\log(D/L)\le\log(8H)\), bounded above by \(\log(2+H)+O(1)\) even if the loss is negative.
The other direction follows from \(|F|\le2\max(1,|R|)\).
This verifies both sides of (1).

### Separation and the exact excluded sequence

In G0147 v204 take the original pair \((P,1)\), corrections \((1,X)\), center zero and \(\mu=m(P)>0\).
Monicity supplies an exterior root, so a nontorsion zero survives.
I checked the argument through v204 (1), including its use of a possibly unreduced presentation.
The following points matter for unrestricted multiplicities and orders.

* With \(L'=\log(1/\mu)\), \(Y'=\exp(\sqrt{L'})\) and \(s=\lfloor\sqrt{L'}/8\rfloor\), the common substitution is removed from the nontorsion part only.
  Reversal gives monic integral factorizations, and a discrepant order moves into the disk by applying Kronecker to the inverse and extending the embedding to the rotating root of unity.
  The conjugation of the averaging operator in v204 gives \(\|J_p^e\|\le(p+1)/(p-1)\) independently of the exponent, with bounded product over the prime interval.
  Each binomial is killed or its index is divided with integral weight unchanged.
* For a presentation with at most \(N\le (Y')^{(\log 2)/64}\) terms per side, the purely imaginary frequency sublevel estimate integrated against \(2t\,dt\) bounds the centered logarithmic norm in \(L^2\) by \(O(N)\).
  The discarded prime count \(s(2N)^4=o(Y'/\log Y')\) leaves the required blocks, and \(2^{s+1}N/Y'=o(1)\).
  The characters at the least Taylor orders stay distinct for each nonempty union of blocks.
  Meshulam's bound applies below the least prime divisor even for prime-power components, so the union bound gives simultaneous minima.
  Telescoping and powering project a nonzero mixed difference to distinct primes, with invariance on the larger interior radii.
* For each proper divisor \(k\) of their product \(r\), a prime missing from \(k\) pairs the fibers for each \(b\mid k,\ b>1\) at the larger radius.
  Only \(b=1\) survives the difference with coefficient \(\mu_{\rm M}(k)\).
  This supplies noncancellation without importing the distinct-base hypothesis of G0909 v4.
  Integral binomial cancellation and the Frobenius congruences make the first coprime log coefficient an integer divisible by \(k\).
  The equal-degree rotated pair has combined measure at most \(2^s(1+2Y')^s e^{-L'}<\log2\) eventually.
  The first coefficient estimate of G0917 v5 permits common factors and complex coefficients, yielding a normalized lower bound \(3/16-1/(2^{s+1}k)\ge1/8\).
  Input frequencies \(bn\) with \((n,r)=1\) have gcd \(b\) with \(r\), so the joint squared norm costs at most \(e^{2s/Y'}\).
  All \(2^s-1\) rows force \(N\gg 2^{s/2}\), contradicting the assumed exponent.
* The pair height for \((P,X)\) is \(h=(\mu+\|\log|P/X|\|_1)/2\).
  In v199 and v203 the common analytic denominator gives squared coefficient mass at most two and separation \(e^{-h}\) by the first nonzero integer coefficient.
  Each failed box adds disjoint mass greater than \(\epsilon\), yielding the stated shift size and exceptional set of size at most \(3/2\) times the input set.
  With rounding scale \(q=e^{-h}/4\), the second and fourth moment bounds give the two entropy estimates, and \(\epsilon=c(q/M)^8\) controls the total outside cost.
  The finite rounded list has an entropy deficit, giving an exact collision after separation.
  Thus both support sizes are bounded by the integral lengths \(\exp(\exp(O(1+h)))\).
  Comparing with the lower support bound gives divergence of \(h\) and the required logarithmic separation for normalized arclength.

In particular \(c_0\log\log(1/\mu)\le\|\log|P/X|\|_1\le 2(H+\log2)-\mu\) eventually, since the signed mean is \(\mu\).
Thus \(H\to\infty\), and the logarithmic loss in (1) is \(o(H)\).
Absorbing it gives \(H\ll B(\rho)\), forcing \(\rho\to0\) since \(B\) is bounded on every \([c,1]\) with \(c>0\).
Failure of the fixed-density gap would give one fixed \(c\) and inputs with \(\rho_i\ge c\) and \(0<m(P_i)<1/i\).
This is precisely the shrinking sequence excluded here.
For \(c>1\) the class is empty.
Zero measures are allowed.

### Many orders and the scope of the obstruction

For each odd squarefree \(s\) selected in the example, \(\mu_{\rm M}(2s)=-\mu_{\rm M}(s)\) and \(\varphi(2s)=\varphi(s)\).
The initial pair contributes the same degree to each side, already growing for \(s=M\).
Doubling the negative occurrence adds the even positive degree \(\varphi(s_0)\) only to \(X\).
There is no order one or common factor.
The two largest selected orders \(M,2M\) alone give density at least \(1-\sum_{p\mid M}1/p\ge1-ke^{-3^k}\).
In any contained coset the odd components at primes dividing \(q\) can be cancelled simultaneously by squarefreeness.
The resulting element still needs at least \(\lceil k/2\rceil\) odd prime factors in its order.
Thus \(M/\gcd(M,q)\) contains at least that many primes and \(q/L\le1/\min_{p\mid M}p\) uniformly.

Each signed primitive inverse sum contributes one per original order, and the extra negative occurrence contributes one because that order has Möbius value \(-1\).
Hence \(4H\ge 2|\mathcal A|+1\), with \(|\mathcal A|\ge2^{k-1}\) by complementation.
Now \(B(\rho)=O(1)\) and (1) gives \(m(P)/H\to1\) for either sign.

The full signed multiplicities recover both reduced monic products and their degree difference, and \(X F=P\) retains the original coefficients for the given \(X\).
The occupied set alone loses multiplicities.
The rank obstruction of G0910 v16 is a comparison about rational linear data, with no irreducibility hypothesis imported here.
The estimate controls total measure after common cancellation.
It leaves vanishing densities and extraction of a small factor with an uncontrolled nontorsion complement open.
It neither tests the separate fixed-window divergence criterion on irreducible units nor resolves either alternative of the unrestricted Lehmer contract.

### Source checks and prior evidence

I checked Tropp, arXiv:1101.3039v1, Theorem 1.1, p. 2.
Its upper-tail event covers the negative centered conditional means starting at zero, with increments bounded above by \(4/y\) and predictable variation at most \(C_1/y\).
This identifies the setting.
The terminal estimate and its constant follow directly from the conditional exponential argument.

The link to G0345 v91 covers the one-root logarithm and the squarefree primitive sum used in the example.
Its \(q=\operatorname{rad}(n)\) restricts that calculation to squarefree moduli.
For arbitrary moduli the divisor inversion in v933 itself is sufficient.
I checked the exact general formulas in Bell, Bel17, 12 April 2017, pp. 13–14, Lemma 15 and (2), dividing the latter by \(\varphi(q)\) for the unit average.
Negative frequencies follow by conjugation.
Theorem 16 there is an open-disk expansion for orders greater than one.
The boundary passage above uses the one-root radial limit.
For the Chinese remainder theorem I checked Hun74, III.2.25, printed p. 131, for pairwise comaximal prime-power ideals of the integers.
For the radial limits I checked Keh25, Lemma 3.50 and Theorem 3.51, pp. 37–38, with nonnegative squares and the integrable logarithmic majorant respectively.

I confirmed the locator qualification in R1831.
Den09 v1, §1, pp. 1–2, gives the probability integral and integrability of the logarithm and mentions Jensen.
The explicit product with the leading coefficient is in Smy08 v2, printed p. 322, (1)–(2) and the following one-root formula.
The Fejér display on p. 325 before (10) has constant term \(1/2\), so doubling it gives the complex weights in v932 at length \(L\).
The finite pair count works for every \(L\), independently of the even-length sign construction in G0917 v177.

I used the source units below for the stated classical inputs at statement and applicability depth, without a new audit of the original proofs.
I compared the prior independent evidence only on the indicated interfaces.
In particular R1481 covers the new noncancellation step in v204, and R1480's restriction to normalized arclength holds throughout.
The earlier findings do not cover the new interval or sampling estimates in v933.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [G0345 v933](../../claims/Yin_C_G0345_v933.md#statement) | Entire reduced class, hypotheses, both signs, (1)–(2), positive gap, sequence quantifiers and factor limitation. |
| [Finding](#finding) | [Gaps](../../claims/Yin_C_G0345_v933.md#gaps) | All nonempty gcd sets, cyclic convention, threshold and both assertions of (3). |
| [Finding](#finding) | [Variance](../../claims/Yin_C_G0345_v933.md#variance) | Finite transform, exact orders, both ranges of q and (4) for all positive t. |
| [Finding](#finding) | [Small primes](../../claims/Yin_C_G0345_v933.md#sieve) | Order of absolute choices, conditional mean for every residue, gcd moment, two truncations and accumulated errors. |
| [Finding](#finding) | [Large primes](../../claims/Yin_C_G0345_v933.md#tail) | Replacement, conditional independence, increments, variances, exponential bound and return to the original law. |
| [Finding](#finding) | [Second moment](../../claims/Yin_C_G0345_v933.md#moment) | Cyclic starts, exact sum, short intervals and fourth-power tail. |
| [Finding](#finding) | [Sampling](../../claims/Yin_C_G0345_v933.md#sampling) | Arbitrary sample sets, degree at most L, (5)–(7), radial limits, arc constants and dyadic sum. |
| [Finding](#finding) | [Application](../../claims/Yin_C_G0345_v933.md#application) | Residues, (8), degree loss, both sides of (1), separation, divergence and fixed-density gap. |
| [Finding](#finding) | [Example](../../claims/Yin_C_G0345_v933.md#example) | Orders, signed multiplicities, parity, density, all cosets, first coefficient and asymptotic for both signs. |
| [Finding](#finding) | [Sources and limits](../../claims/Yin_C_G0345_v933.md#sources) | Theorem attribution, arithmetic information, scope of the whole difference and unrestricted question. |
| [Finding](#finding) | [G0345 v932](../../claims/Yin_C_G0345_v932.md#statement) | Alignment, common cancellation, conventions and the availability of q equal to one. |
| [Finding](#finding) | [Signed orders](../../claims/Yin_C_G0345_v932.md#fourier) | Equations (4)–(6), recovery of all multiplicities, first coefficient and degree bound. |
| [Finding](#finding) | [Residue values](../../claims/Yin_C_G0345_v932.md#grid) | Clearing, integrality, degree, constant and (7) at every grid point. No reliance on (8). |
| [Finding](#finding) | [Signed integral](../../claims/Yin_C_G0345_v932.md#cancellation) | Identity (9), normalized derivative cost, upper estimate and separation application before any coset loss. |
| [Finding](#finding) | [Decision on v932](../../claims/Yin_C_G0345_v932.md#decision-complete-coset-bound) | Subsequent adoption of R1831 and scope of the product formula attribution, checked after the argument. |
| [Finding](#finding) | [G0345 v91](../../claims/Yin_C_G0345_v91.md#fourier) | One-root coefficients and squarefree primitive sums only. |
| [Finding](#finding) | [G0926 v21](../../claims/Yin_C_G0926_v21.md#poisson) | One-factor reflection, damping and boundary logarithm in (12) only. |
| [Finding](#finding) | [G0345 v901](../../claims/Yin_C_G0345_v901.md#identity) | Logarithmic derivative identity (3) at radius one. |
| [Finding](#finding) | [Boundary derivatives](../../claims/Yin_C_G0345_v901.md#boundary) | Both root classes in (10), empty sum and the circle-root identity for X and Y. |
| [Finding](#finding) | [G0917 v177](../../claims/Yin_C_G0917_v177.md#band) | Normalization of the finite Fejér kernel only. |
| [Finding](#finding) | [G0147 v204](../../claims/Yin_C_G0147_v204.md#separation) | Inequality (1) with original pair P and one, corrections one and X, center zero, and support bound (2) used to prove it. |
| [Finding](#finding) | [Common substitutions](../../claims/Yin_C_G0147_v204.md#periods) | Integral reduction, interior discrepancies, transfer of signed binomials and bounded operator product. |
| [Finding](#finding) | [Prime blocks](../../claims/Yin_C_G0147_v204.md#blocks) | Centered norm, prime count, deletion cost and restricted partitions. |
| [Finding](#finding) | [Mixed differences](../../claims/Yin_C_G0147_v204.md#rotations) | Least orders, character estimate, simultaneous choice and passage to the larger radii. |
| [Finding](#finding) | [Proper divisors](../../claims/Yin_C_G0147_v204.md#powers) | Fiber contributions, surviving coefficient and integral divisibility. |
| [Finding](#finding) | [Rows](../../claims/Yin_C_G0147_v204.md#rows) | Leading coefficient, measure scale, row constants, disjoint frequencies and contradiction. |
| [Finding](#finding) | [Separation conclusion](../../claims/Yin_C_G0147_v204.md#consequences) | From length to (1) for the corrected pair only. |
| [Finding](#finding) | [G0909 v4](../../claims/Yin_C_G0909_v4.md#mixed) | Coefficient divisibility, rotations and row normalization after the new noncancellation argument. |
| [Finding](#finding) | [Joint estimate](../../claims/Yin_C_G0909_v4.md#operators) | Distinct frequency classes and divisor weights for row-dependent rotations. |
| [Finding](#finding) | [G0917 v5](../../claims/Yin_C_G0917_v5.md#coefficient) | First bound of (1) for common factors and complex equal-degree pairs with constant term one. |
| [Finding](#finding) | [G0147 v199](../../claims/Yin_C_G0147_v199.md#height) | Pair-height identity (1) with normalized arclength. |
| [Finding](#finding) | [Common denominator](../../claims/Yin_C_G0147_v199.md#separation) | Analytic majorant, squared mass and first integer coefficient. |
| [Finding](#finding) | [Digits](../../claims/Yin_C_G0147_v199.md#entropy) | Discrete Gaussian comparison and second and fourth moment bounds. |
| [Finding](#finding) | [G0147 v203](../../claims/Yin_C_G0147_v203.md#estimate) | Integer length and resulting support upper bound. |
| [Finding](#finding) | [Shift sets](../../claims/Yin_C_G0147_v203.md#shifts) | Box growth, disjoint mass and dependence of size on the cutoff. |
| [Finding](#finding) | [Rounding](../../claims/Yin_C_G0147_v203.md#rounding) | Entropy estimates, simultaneous collision, separation and length scale. |
| [Finding](#finding) | [G0910 v16](../../claims/Yin_C_G0910_v16.md#statement) | Domain of the rank obstruction for comparison only. |
| [Finding](#finding) | [Observation model](../../claims/Yin_C_G0910_v16.md#observations) | Rational affine rank versus full polynomial information in the cancellation argument. |
| [Finding](#finding) | [Tro11 v1](../../literature/pdf/Tro11--arxiv-v1.pdf#page=2) | Theorem 1.1 at p. 2, upper-tail convention and predictable variance, for attribution. |
| [Finding](#finding) | [Bel17, p. 13](../../literature/pdf/Bel17--author-2017.pdf#page=13) | Primitive character sum and Lemma 15 including divisor inversion. |
| [Finding](#finding) | [Bel17, p. 14](../../literature/pdf/Bel17--author-2017.pdf#page=14) | Formula (2) for arbitrary modulus and scope of Theorem 16. |
| [Finding](#finding) | [Hun74](../../literature/pdf/Hun74.pdf#page=157) | III.2.25 for simultaneous residues and uniform prime-power coordinates. |
| [Finding](#finding) | [Keh25, p. 37](../../literature/pdf/Keh25.pdf#page=37) | Lemma 3.50 for the nonnegative squared real parts. |
| [Finding](#finding) | [Keh25, p. 38](../../literature/pdf/Keh25.pdf#page=38) | Theorem 3.51 for a circle logarithm at fixed damping. |
| [Finding](#finding) | [Den09 v1](../../literature/pdf/Den09.pdf#page=1) | Section 1, pp. 1–2, Haar convention, integrability and extent of the Jensen citation. |
| [Finding](#finding) | [Smy08 v2, p. 322](../../literature/pdf/Smy08.pdf#page=1) | Integral, root product and single-factor Jensen formula. |
| [Finding](#finding) | [Smy08 v2, p. 325](../../literature/pdf/Smy08.pdf#page=4) | Display before (10) converted to unit constant coefficient. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | Total logarithm and integrable circle zeros. |
| [Finding](#finding) | [Smy08 U001](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Leading coefficient, multiplicities and constants. |
| [Finding](#finding) | [Fejér identity](../literature/Smy08/Yin_U001.md#smy08-u001) | Section 4 finite kernel convention. |
| [Finding](#finding) | [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) | Centered formula (1.2) with boundary zeros, applied separately to numerator and denominator. |
| [Finding](#finding) | [Bel17 U001](../literature/Bel17/Yin_U001.md#bel17-u001) | Primitive orbits, integral cyclotomic factorization and degrees. |
| [Finding](#finding) | [Con26d U001](../literature/Con26d/Yin_U001.md#con26d-u001) | Theorem 2.1 for monic reversals in v204. |
| [Finding](#finding) | [Ked07 U001](../literature/Ked07/Yin_U001.md#siegel-walfisz) | Theorem 4 for the dyadic interval at modulus one. |
| [Finding](#finding) | [MV226 U001](../literature/MV226/Yin_U001.md#mv226-u001) | Edition and Section 3 of the Kronecker input. |
| [Finding](#finding) | [Kronecker](../literature/MV226/Yin_U001.md#mv226-kronecker-algorithm) | Closed-disk criterion for the inverse algebraic integer in v204. |
| [Finding](#finding) | [BS13 U001](../literature/BS13/Yin_U001.md#bs13-u001) | Theorem 2.1 on a period for pure imaginary frequencies. |
| [Finding](#finding) | [Mes06 U001](../literature/Mes06/Yin_U001.md#mes06-u001) | Theorem 1.2 below the least prime divisor, including nonsquarefree orders. |
| [Finding](#finding) | [R1831](Yin_R_G1831_v1.md#finding) | Separate independent evidence on the matching v932 statement, Fourier recovery, clearing, cancellation and source qualification. |
| [Finding](#finding) | [R0562 v91](Yin_R_G0562_v91.md#cyclotomic-monomial-growth) | Earlier independent review of radial coefficients and squarefree primitive sums. |
| [Finding](#finding) | [R1527](Yin_R_G1527_v1.md#finding) | Comparison of the squarefree Ramanujan convention only. |
| [Finding](#finding) | [R1645](Yin_R_G1645_v1.md#finding) | Prior independent check of root damping and the boundary limit in G0926 v21. |
| [Finding](#finding) | [R1490](Yin_R_G1490_v1.md#finding) | Prior independent identity and circle derivative estimates of G0345 v901. |
| [Finding](#finding) | [R1787](Yin_R_G1787_v1.md#finding) | Prior independent Fejér normalization check for G0917 v177. |
| [Finding](#finding) | [R1481](Yin_R_G1481_v1.md#finding) | Independent review through G0147 v204 (1) with arbitrary cyclotomic corrections and coincidences of powers. |
| [Finding](#finding) | [R1162](Yin_R_G1162_v1.md#finding) | Independent first coefficient estimate for the unreduced complex pair. |
| [Finding](#finding) | [R1171](Yin_R_G1171_v1.md#finding) | Independent rotation and operator bounds within the earlier hypotheses. |
| [Finding](#finding) | [R1473](Yin_R_G1473_v1.md#finding) | Independent pair-height identity, analytic denominator and digit estimates. |
| [Finding](#finding) | [R1480](Yin_R_G1480_v1.md#finding) | Independent shift and length estimates for normalized arclength only. |
| [Finding](#finding) | [R1668](Yin_R_G1668_v1.md#finding) | Earlier review of the rank threshold and its domain for comparison. |
| [Finding](#finding) | [Individual decision](../../tasks/Yin_T_G0001_v1.md#decision-resume-adjacent-and-trace) | Active individual scope only. |
| [Finding](#finding) | [Individual contract](../../tasks/Yin_T_G0001_v1.md#contract) | Positive total measure and unrestricted completion criteria for comparison. |
| [Finding](#finding) | [Joint contract](../../tasks/Yin_T_G0002_v1.md#contract) | Total measure convention, unrestricted alternative and distinction from the restricted gap. |
| [Finding](#finding) | [Allocation](../../strategies/Yin_S_G0001.md#adaptive-allocation) | 15 December 2026 allocation and full arithmetic observation condition. |
| [Finding](#finding) | [Two tests](../../strategies/Yin_S_G0019.md#split-lineage) | Fixed-window divergence versus a shrinking positive sequence. |
| [Finding](#finding) | [Construction question](../../strategies/Yin_S_G0019.md#unexcluded-corridors) | Whole difference and residual cost of extracting an individual factor. |
