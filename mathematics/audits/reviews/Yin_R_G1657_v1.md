---
author: Yin
---

# Independent whole-proof review of the finite Fourier band after deletions

<a id="finding"></a>
## Finding on C926 v23

At 2026-12-13T08:42 UTC I completed the mathematical review for Sheng Yin of the [fixed candidate](../../claims/Yin_C_G0926_v23.md#statement), SHA-256 `5F18883D1DAA31D8B2482E96C4C788E5658FDECCAEDE8846E0D2C2BD395DEEDE`.
I was a separate reviewing agent with no role in developing the proof and no proposer discussion or defense.
I formed my findings from the statement, the complete argument and its mathematical inputs before consulting prior findings on the dependencies.

**The proof supports (1) for both lists, including the prime restriction and arbitrary list-dependent deletions.**
I found no missing inference for that conclusion.
At line 127 I read the bound on the real part for distinct primes as an upper bound, as in the preceding inequality and the cited argument.
The proof gives no corresponding bound on its absolute value.
This distinction is relevant if the symbol \(\ll\) is read in its two-sided sense.
The finding covers the one-sided estimate used in the proof and makes no adoption or Task decision.

One simultaneous choice of constants is
\[
 Q=64,\qquad \kappa=64^{-128},\qquad \epsilon=\kappa/32,\qquad
 M_*=\exp(-1024/\kappa),\qquad c=1/400000.
\]
I use \(L=\log X\ge1024/\kappa\) below.
The constants need no dependence on the degree, the initial power or the deleted set.

### Lists, distances and the prime comparison

Equality of degrees gives \(\mathbb Q(\alpha^h)=\mathbb Q(\alpha)\) for every \(h\ge1\).
Thus the powered embeddings give exactly the distinct roots of the monic integral minimum at exponent \(h\), with [total logarithmic measure](../../tasks/Yin_T_G0002_v1.md#contract) \(h\mu\) and absolute product one.
If \(\mu=0\), all the degree-\(d\) powered minima have coefficients bounded by the binomial coefficients, forcing the powers into a finite set and contradicting nontorsion.
Different exponents have different positive measures and therefore disjoint irreducible root sets.
This verifies \((d,a\mu)\) and \((2d,3a\mu)\) and separability of every \(Z^{[n]}\).
After dividing the exponents by \(a\), the sets \(\{1,2\},\{p,2p\},\{l,2l\}\) have distinct odd parts for distinct odd primes \(p,l\).
This proves disjointness for the union and for the corresponding singleton subsets.
In particular the comparison with the base list for the union excludes \(p=2\).
Reflection commutes with powering and with rotation.
For the union the sum over both orbits enters each \(b_k\) before squaring throughout the argument.

I checked the mixed, diagonal and rotation estimates directly in [C926 v18](../../claims/Yin_C_G0926_v18.md#distances).
The series for the mixed inner product converges absolutely by \(|b_k|\le N\).
Its real part is a sum of negative logarithms over \(N^2\) ordered pairs.
For moduli on the same side of one, the normalized distance is \(|u-v|\), and \(|1-u\bar v|^2-|u-v|^2=(1-|u|^2)(1-|v|^2)\ge0\).
For opposite sides there is equality in the normalized distance comparison, also at the boundary.
The identity \(|1-rz|^2-r|1-z|^2=(1-r)(1-r|z|^2)\) costs at most \(s/2\) per negative logarithm for \(r=e^{-s}\).
Since the powered moduli contribute \(iM\) and \(jM\), the resulting bound in v18 (3) is
\[
 N(i+j)M+sN^2/2-\log|\operatorname{Res}(F_i,F_j)|.
\]
In v18 (4) the off-diagonal product gives the absolute discriminant exactly and each diagonal factor is at least \(1-e^{-s}\).

In v18 (5) multiplication over all \(p\)-th roots of unity at depth \(t/p\) gives the powered energy at depth \(t\), with the identity rotation contributing \(E_{t/p}(Z)\).
For the remaining rotations the diagonal distance product is \(p^N\).
The off-diagonal product is the absolute squared Vandermonde quotient for \(x^p\) and \(x\).
The quotient is the determinant of the integral coefficient matrix of \(z^{pj}\bmod F_1\) for \(0\le j<N\), nonzero by separability.
This works for the product of two minima.
The positive costs are \(2N(p-1)M+(p-1)tN^2/(2p)\), and the diagonal gain is \(-N\log p\).

In v18 (6) the signed elementary symmetric functions of the powered roots reduce modulo \(p\) to the \(p\)-th powers of the original integral coefficients.
Thus \(G=(F_p-F_1)/p\) is integral even with repeated residue roots, including at primes dividing \(a\) or the discriminant.
Disjointness gives \(|\operatorname{Res}(F_1,F_p)|=p^N|\prod_{x\in Z}G(x)|\ge p^N\) by integrality and symmetry.
The distinct-prime resultant is a nonzero integer.
Only the first congruence of [C911 v1 (3)](../../claims/Yin_C_G0911_v1.md#digits) is required.

For real \(u\ge64\) the binomial argument in [C219 v9](../../claims/Yin_C_G0219_v9.md#selection) gives
\[
 u/2\le\pi(u)\log u\le7u.
\]
Indeed each prime contributes at most \(2n\) to \(\binom{2n}{n}\) as a prime power, by the zero-or-one valuation summands for \(n=\lfloor u/2\rfloor\).
The central term is largest in the expansion of \(4^n\), so its logarithm is at least \((u-2)\log2-\log(u+1)\ge u/2\), with the last difference increasing from \(u=64\).
The product of primes in \((m,2m]\) is at most \(4^m\) by the same binomial divisibility.
Summing at dyadic endpoints up to the first power of two at least \(u\) gives \(\sum_{p\le u}\log p\le4u\log2\).
Splitting at \(\sqrt u\) proves the upper bound.
Hence \(\pi(64u)-\pi(u)\ge9u/\log u\), since \(\log(64u)\le2\log u\).

For \(Y=X^{2/3}L,\ \tau=X^{-1/3}L,\ t=\tau/N\), this gives \(K\ge9X^{2/3}\) as \(\log Y\le L\).
All selected primes are odd, \(pM\le64\tau\), \(\log p\ge2L/3\), and \(129\tau\le L/6\).
The mixed estimates are therefore
\[
 \Re\langle v_1,v_p\rangle\le-NL/2,\qquad
 \Re\langle v_p,v_l\rangle\le129N\tau\quad(p\ne l).
\]
The term \(-\log|\operatorname{Res}(F_p,F_l)|\) can be dropped for this upper bound only.
If the squared norms are at most \(C_0 N D L\) for the base and \(C_1 N D L\) for the powers, the average \(v\) has squared norm at most \(N(C_1DL/K+129\tau)\) by counting the \(K\) diagonal and \(K(K-1)\) ordered cross terms.
Since \(|\langle v_1,v\rangle|\ge NL/2\), Cauchy–Schwarz gives
\[
 \tfrac14\le C_0 C_1 z^2/9+129 C_0 z,\qquad z=D X^{-1/3}.
\]

### The cutoff and the finite energy

I checked the preliminary lower bound independently of the finite cutoff.
Take \(D=1+E_{2/N}/N\) in the preceding calculation.
For \(L_s=\sum_{j\ge1}e^{-sj}|b_j|^2\), one has \(L_{4/N}\le NE_{2/N}/(2e)\) by maximizing \(x e^{-2x/N}\).
In [v18 (2)](../../claims/Yin_C_G0926_v18.md#scales), \(N^2+2L_s\) is the sum of the positive kernels \(\sinh(s+h)/(\cosh(s+h)-\cos\theta)\) with \(h=-\log|u_xu_y|\).
For \(0<s\le4/N\) the ratio to the kernel at \(4/N\) is nondecreasing in \(\cos\theta\).
At \(\cos\theta=1\) the ratio is \(\tanh((4/N+h)/2)/\tanh((s+h)/2)\le(4/N+h)/(s+h)\le4/(Ns)\) by concavity.
Thus \(L_s\le2ND/s\).
Local uniform convergence permits integration of \(-E_s'=L_s\), giving
\(E_s/N\le D-1+2D\log^+(2/(Ns))\) for \(0<s\le4/N\).
At \(t,t/p\) this gives \(DL,3DL\) as upper bounds for the normalized energies since \(p/\tau\le64X\).
The positive rotation costs are at most \(129N\tau\), so \(C_0=1,C_1=4\) suffice.
The quadratic inequality gives \(z\ge1/520\) by considering \(z\le1\) and \(z>1\).
Consequently
\[
 X^{1/3}/1040\le E_{2/N}/N
 \le \log(1+N/2)+2M+1\le\log N+4,
\]
where the nonzero integral discriminant and \(1-e^{-s}\ge s/(1+s)\) give the upper bound.
This implies \(\log N\ge L\) in the chosen range, so \(H\ge8\) and \(X^{1/6}\le N/H\le2X^{1/6}\).
There is no use of v23 (4) in establishing the cutoff.

For [C909 v1](../../claims/Yin_C_G0909_v1.md#majorant), multiplying the Poisson series by the factor in \(Q_{r,H}\) gives numerator
\[
 (1+r^{2H})r^{|k|}-r^H(r^{|k-H|}+r^{|k+H|})
\]
over \((1+r^H)^2\).
The numerator vanishes for \(|k|\ge H\) and equals \(r^k-r^{2H-k}\) for \(0<k<H\).
The radial derivative satisfies \(2r\,\partial_r\log|1-re^{i\theta}|=1-P_r(\theta)\).
Since \(Q_{r,H}\le P_r\), integrating \((1-Q_{r,H})/(2r)\) from zero to one gives an upper bound on the circle logarithm.
The constant integrates to \(\int_0^1r^{H-1}/(1+r^H)\,dr=(\log 2)/H\) and the two equal coefficients at \(\pm k\) give \(-w_{k,H}\cos(k\theta)\).
At \(z=1\) the logarithm is \(-\infty\), and the harmonic comparison extends inside the disk since the logarithm tends to \(-\infty\) at that boundary point.
The integral gives \(0<w_{k,H}<1/k\).
For \(k\le H/2\), the denominator is at most four and \(k/(2H-k)\le1/3\), giving \(w_{k,H}\ge1/(6k)\).

The two geometric series in the circle density give \(j\)-th moment \(u^j\) for \(j\ge0\), including mass one, and the boundary point mass gives the same formula.
The product image under \((z,w)\mapsto z\bar w\) thus has mass \(N^2\) and moments \(|b_j|^2\), also for negative \(j\) by conjugation.
The shifted integral of \(K_R\) is a nonnegative real sum by these moments, so its modulus is that sum and is at most the unshifted integral by positivity.
The latter is at most \(N^2+12RNA\) since \(\sum_{1\le j<R}|b_j|^2\le6RNA\).
This verifies (3) including the zero frequency.

For \(r=\lfloor R/2\rfloor\) one has \(r\ge H/8\) and \(R/r\le3\).
Every length-\(r\) block starting at the shift has weights at least \(1/2\), hence square sum at most \(2(N^2+12RNA)\).
The initial range \(1\le k<r\) costs at most \(6A\) in normalized energy.
Summing the remaining blocks starting at \(jr\) for \(j\ge1\) gives, for every \(s>0\),
\[
 E_s/N\le6A+\frac{2(N^2+12RNA)}{Nr}\log(1+1/(sr))
       \le6A+72B\log(1+8/(Hs)).
\]
Here \(-\log(1-e^{-sr})\le\log(1+1/(sr))\).
This proves (2) with absolute constants.

Now \(1/(Ht)\le2X^{1/2}/L\) and \(p/(Ht)\le128X^{7/6}\).
At both depths the last logarithm is at most \(2L\).
Including the rotation costs, the average calculation applies with \(D=B\) and \(C_0=C_1=160\).
For \(z\le1\) its right side is at most \((160^2/9+160\cdot129)z<25000z\).
Thus \(B\ge X^{1/3}/100000\) also when \(z>1\), and subtracting \(N/H\le2X^{1/6}\) gives \(A\ge X^{1/3}/200000\) in (4).

### Primitive twists and moments

For \(n>1\), \(\xi x=y\) with \(\operatorname{ord}\xi=n\) would give \(x^n=y^n\), forcing \(x=y\) by separability and then \(\xi=1\) since \(x\ne0\).
This uses separability within \(Z^{[n]}\) alone, including at \(n=2\).
The diagonal product of absolute distances is \(\Phi_n(1)^N\) since \(\prod |x|=1\).
The cyclotomic polynomial has integer coefficients, and conjugate pairing gives \(\Phi_n(1)>0\) for \(n>2\), with \(\Phi_2(1)=2\) separately.
Before taking absolute values, the product over all primitive \(\xi\) and ordered \(x\ne y\) is a nonzero algebraic integer fixed by Galois, hence a nonzero integer.
No lower bound for each individual rotation is needed.

In the upper bound the radial terms contribute \(2NM\varphi(n)\) and the constants \(N^2\varphi(n)(\log2)/H\).
The Fourier sum over the pairs gives \(|b_k|^2\), and the sum over rotations is real by conjugation.
The character term therefore enters as \(-N\sum_k c_n(k)W_k\).
Comparing with \(N\Lambda(n)\) gives precisely (5), including the negative sign and no extra factor of \(\varphi(n)\) on \(\Lambda(n)\).

For prime \(p\), summing over the \(p\)-th roots and removing the identity gives \(c_p=p\mathbf1_{p\mid k}-1\), so \(c_p^2=p-1+(p-2)c_p\), including \(p=2\).
For \(p\ne l\), multiplication maps the Cartesian product of the two primitive root sets bijectively onto the roots of exact order \(pl\), giving \(c_pc_l=c_{pl}\).
The constant contribution to (6) is \(A\sum_p(p-1)/p^2\le AS\).
The remaining coefficients are nonnegative, so discarding \(-\Lambda\) in (5) costs at most
\(\delta(p-2)(p-1)/p^2\) per diagonal and \(\delta(p-1)(l-1)/(pl)\) per ordered cross term, each at most \(\delta\).
This includes the empty prime set.
Partitioning all \(m\)-th roots by order gives \(\sum_{n\mid m}c_n(j)=m\mathbf1_{m\mid j}\) and \(\sum_{n\mid m}\varphi(n)=m\).
Thus the sum in (7) is over multiples of fixed \(m\) and satisfies
\[
 \sum_{j\ge1:\,m\mid j} W_j\le A/m+(1-1/m)\delta .
\]
This covers \(m=1\) and \(m\ge H\).
Taking \(m=k\) bounds the single \(W_k\) by positivity.

### Surviving frequencies

Set \(Y_0=X^{1/16}\) and \(T=\log_{64}Y_0\).
Each interval \((64^j,64^{j+1}]\) with \(\lceil\kappa T\rceil\le j<\lfloor T\rfloor\) contributes at least \(9/(64j\log64)\) to the reciprocal sum.
These intervals are contained in \((Y_0^\kappa,Y_0]\).
The sum of \(1/j\) over these indices tends to \(\log(1/\kappa)\) by integral comparison.
Already \(\kappa T\ge64/\log64>1\) gives
\[
 S\ge\frac{9}{64\log64}\log\frac{\lfloor T\rfloor}{\lceil\kappa T\rceil}
 \ge\frac{9}{64\log64}\log\frac1{4\kappa}>16.
\]
Using \(\delta\le2X^{1/6}\) and \(|\mathcal P|\le X^{1/16}\) yields
\(\delta|\mathcal P|^2/A\le400000X^{-1/24}\).
If no selected prime divides \(k\), then \(Z_0(k)=-S\).
Equation (6) bounds this entire mass, including all \(k\le Y_0^\kappa=X^{2\epsilon}\), by \(A/S+\delta|\mathcal P|^2/S^2\).
On its complement each term is at most \(AX^{-2\epsilon}+\delta\).
Removing any further \(\mathcal D\) of size at most \(X^\epsilon\) therefore costs at most
\[
 A\left(X^{-\epsilon}+400000X^{\epsilon-1/6}\right).
\]
Each of \(400000X^{-1/24},X^{-\epsilon},400000X^{\epsilon-1/6}\) is below \(1/16\) since \(L\ge1024,\ \epsilon L\ge32,\ \epsilon<1/32\).
The two losses together leave at least \(A/2\), independently of how the set was chosen.

The retained positive weights occur only at
\[
 X^{2\epsilon}<k<H,\qquad k\notin\mathcal D,\qquad
 p\mid k\ \text{for some prime }X^{2\epsilon}<p\le X^{1/16}.
\]
Enlarging the upper range to \(k<NX^{-1/6}\) preserves the lower bound even when the floor had dropped an admissible index.
Replacing the weights by \(1/k\) increases the sum and gives (1) with the stated \(c\).
Dropping the divisibility restriction is also valid.
Extra damping by \(e^{-2k/N}\) retains at least a factor \(e^{-2}\) on this band.

### Scope and source completeness

In the [cyclotomic comparison](../../claims/Yin_C_G0909_v2.md#joint-test), an odd prime coprime to a conductor permutes that component, forcing intersection.
At a conductor divisible by \(p\) the power map on that component has multiplicity at least \(p-1>1\).
Thus the two required properties cannot hold together.
The [one-denominator comparison](../../claims/Yin_C_G0910_v6.md#range) supplies large mixed resultants for distinct exponents through the final \(\mu_j^{-2}\).
A Galois-invariant product there need only belong to \(\mathbb Z[1/q]\), so nonvanishing alone gives no integral lower bound in (5).
This comparison does not assert failure of (5) on every such example.
Neither comparison is a premise of (1).
The estimate is a necessary condition on the indicated units and provides neither a contradictory upper bound nor a resolution of the [unrestricted question](../../tasks/Yin_T_G0001_v1.md#contract).

I checked the statement of [Carneiro and Vaaler, Some extremal functions in Fourier analysis, II, arXiv:0809.4050v1, Theorem 1.5, p. 9](https://arxiv.org/pdf/0809.4050#page=9) directly.
Equations (1.47)–(1.50) with degree parameter \(H-1\) give the circle majorant, mean \((\log 2)/H\), coefficient bounds and extremality.
The complex coefficients at \(\pm k\) in the local calculation are \(-w_{k,H}/2\), consistent with (1.49).
The weight integral and disk argument were checked locally above.
The attribution is accurate, and no external proof is required for this step.
I found no corresponding entry in the [shared bibliography](../../literature/references.bib) by author, title or arXiv identifier.
Registration of this work remains for the responsible agent outside the review-only scope.

For comparison I checked the recorded scopes of [Mat96, Lemma 2, pp. 416–417](../literature/Mat96/Yin_U001.md#nonvanishing-and-simultaneous-arithmetic-divisibility) for the single-minimum divisibility and [Ked07, Theorem 4, p. 3](../literature/Ked07/Yin_U001.md#siegel-walfisz) for the qualitative prime count by subtraction at modulus one with error exponent two.
The full-polynomial congruence and numerical prime bounds above follow from the local arguments.
I did not re-audit external proofs.

After my initial checks I compared [R1642](Yin_R_G1642_v1.md#finding), [R1122](Yin_R_G1122_v1.md#finding), [R1457](Yin_R_G1457_v1.md#finding), [R1126](Yin_R_G1126_v1.md#finding) and [R562 v1967](Yin_R_G0562_v1967.md#finding) at the energy, majorant, prime-count and coefficient interfaces.
I also compared [R1257](Yin_R_G1257_v1.md#finding) for the character convention, [R1125](Yin_R_G1125_v1.md#finding) for the rotation and torsion comparisons and [R1241](Yin_R_G1241_v1.md#finding) for the one-denominator range.
Their applicable findings agree with these checks.
I used the fixed comparison results only at the stated scopes and did not review the full unrelated constructions or later consumers.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0926_v23.md#statement) | Both full-degree unit lists, every starting power, total measures, uniform constants, exact band, arbitrary deletions and optional prime restriction in (1). |
| [Finding](#finding) | [Finite weights and energy](../../claims/Yin_C_G0926_v23.md#weights) | Degree growth, rounding, disk weights, positive measure, zero mode, all shifts and all positive depths in (2)–(3). |
| [Finding](#finding) | [Prime comparison](../../claims/Yin_C_G0926_v23.md#primes) | Both resultants, one-sided real-part estimates, rotation and depth costs, common prime average and (4). |
| [Finding](#finding) | [Primitive twists](../../claims/Yin_C_G0926_v23.md#twists) | All orders above one, pair products, normalization and signs in (5), arbitrary finite prime sets in (6) and all positive moduli in (7). |
| [Finding](#finding) | [Deletions](../../claims/Yin_C_G0926_v23.md#deletions) | Reciprocal sum, surviving mass, uniform exceptional-set loss, endpoints, divisibility and optional damping. |
| [Finding](#finding) | [Limits](../../claims/Yin_C_G0926_v23.md#limits) | Arithmetic hypotheses on both controls and the remaining upper-bound question. |
| [Finding](#finding) | [C926 v18 statement](../../claims/Yin_C_G0926_v18.md#statement) | Both lists and the uniform lower bound (1) at depth two divided by list size. |
| [Finding](#finding) | [C926 v18 energy](../../claims/Yin_C_G0926_v18.md#energy) | Reflected moments, multiplicities and smoothed normalization. |
| [Finding](#finding) | [C926 v18 depths](../../claims/Yin_C_G0926_v18.md#scales) | Kernel comparison and integration used for the preliminary degree bound. |
| [Finding](#finding) | [C926 v18 distances](../../claims/Yin_C_G0926_v18.md#distances) | Mixed logarithms and discriminant in (3)–(4) for the actual monic polynomials. |
| [Finding](#finding) | [C926 v18 rotations](../../claims/Yin_C_G0926_v18.md#rotations) | Equation (5) for lists raised to prime exponents, including the reducible polynomial and depth change. |
| [Finding](#finding) | [C926 v18 primes](../../claims/Yin_C_G0926_v18.md#primes) | Odd prime disjointness, (6) and averaging for the preliminary estimate. |
| [Finding](#finding) | [C909 v1 weights](../../claims/Yin_C_G0909_v1.md#finite-band) | Definition with bandwidth parameter equal to the cutoff. |
| [Finding](#finding) | [C909 v1 majorant](../../claims/Yin_C_G0909_v1.md#majorant) | Circle coefficients, mean and extension to the closed disk. |
| [Finding](#finding) | [C909 v1 transfer](../../claims/Yin_C_G0909_v1.md#transfer) | Pointwise reflected distance including rotations and boundary points. |
| [Finding](#finding) | [C219 v9](../../claims/Yin_C_G0219_v9.md#selection) | First paragraph only, elementary count for real endpoints in both prime ranges. |
| [Finding](#finding) | [C911 v1](../../claims/Yin_C_G0911_v1.md#digits) | Equation (3) at input exponent one on the entire polynomial. |
| [Finding](#finding) | [C904 v244](../../claims/Yin_C_G0904_v244.md#digits) | First coefficient congruence with arbitrary residue multiplicity. |
| [Finding](#finding) | [C147 v7](../../claims/Yin_C_G0147_v7.md#sampling) | Unnormalized sum over primitive roots only. |
| [Finding](#finding) | [C909 v2](../../claims/Yin_C_G0909_v2.md#joint-test) | Odd-prime cyclotomic exclusion only. |
| [Finding](#finding) | [C910 v6](../../claims/Yin_C_G0910_v6.md#range) | Comparison only, mixed resultant range and genuine denominator. |
