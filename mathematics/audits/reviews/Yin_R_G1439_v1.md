---
author: Yin
---

# Review of absolute trace errors on a finite window

<a id="finding"></a>
## The last active Euler index gives the asserted total error and individual peak

At 2026-12-11T11:07 UTC an agent for Yin independently reviewed all four sections of G0147 v180 and the two dependency interfaces below.
The reviewer received the candidate and the requested scope without proof-development discussion or previous conclusions about v180.
A second agent outside proof development separately reviewed the measure specialization in its present form.
All estimates hold with the windows and parameter dependence stated.

Successive division in \(1+z\mathbb Z[[z]]\) determines the integral Euler exponents through any prescribed order.
Formal logarithmic differentiation gives \(u_n=\sum_{r\mid n}re_r\) with the displayed positive sign.
If every exponent through \(N\ge D\) vanished, the reduced numerator of \(F\) would have a zero of order greater than its degree.
For the last nonzero index \(j\le N\), a common denominator of the truncated logarithmic derivative is \(\prod_{r\le j}\Phi_r\), of degree \(K(j)\), and boundedness at infinity gives the same bound on its numerator degree.
The surviving nontorsion pole makes the numerator of the difference nonzero, while agreement through degree \(N\) forces \(D+K(j)\ge N+1\).
In particular \(N=D+K_B\) already gives \(j>J_B\).
Möbius inversion at \(j\) yields \(2^{\omega(j)}\max_{n\le N}|u_n|\ge j|e_j|\ge j\).
For \(0<\eta<1\) the finite product \(\prod_{p<2^{1/\eta}}(2/p^\eta)\) bounds \(2^{\omega(j)}/j^\eta\), so \(j^2\ge K(j)>N-D\) proves the individual peak.

For \(h\le N/j\) coprime to \(j\), write a divisor of \(sh\) uniquely as \(a t\), with \(a\mid s\mid j\) and \(t\mid h\).
The sum of \(\mu(j/s)\) over \(a\mid s\mid j\) equals the indicator of \(a=j\).
In the resulting sum every \(jt\) with \(t>1\) is in the zero range \(j<jt\le N\).
Within each test only \(2^{\omega(j)}\) coefficients have modulus one, and \(\gcd(sh,j)=s\) recovers both \(s\) and \(h\) from the index.
Taking positive parts therefore costs at most \(B2^{\omega(j)}\) per test with no repeated error term.
The primes 2 and 3 together contribute less than 2 to \(\prod_{p\mid j}(2/\sqrt p)\), and each larger prime contributes less than one.
It follows that \(B2^{\omega(j)}\le2B\sqrt j\le j/2\) throughout the claimed window.

The prime estimate used from G0147 v20 is \(\vartheta(X)\gg X\) for large \(X\).
The counting argument also gives an effective absolute constant directly.
For \(X\ge 2^{16}\), the logarithm of the central binomial coefficient at \(m=\lfloor X/2\rfloor\) lies between \(2m\log 2-\log(2m+1)\) and \(\psi(X)\), since each term in the prime-power valuation of \(\binom{2m}{m}\) is at most one.
The higher powers of each prime \(p\le\sqrt X\) contribute at most \(\log X\), so \(\psi(X)-\vartheta(X)\le\sqrt X\log X\).
These bounds give \(\vartheta(X)\ge X/2\) for \(X\ge 2^{16}\).
For \(X>2^{17}\log(2N)\), removing the primes dividing \(j\) costs at most \(\log j\le X/2^{17}\), giving at least \(X/(4\log(2X))\) admissible integers.
For smaller \(X\), \(h=1\) suffices, so the constant \(2^{-18}\) works in (1) with natural logarithms.
Inclusion-exclusion for bounded \(\omega(j)\le w\) has floor error at most \(2^w\), and \(\varphi(j)/j\ge2^{-w}\).
Splitting at \(X=2^{2w+1}\) gives the asserted linear estimate.
Dividing (5) by \(N\) shows that total error \(o(N)\) requires \(H(X,j)/X\to0\), hence \(X\to\infty\) by \(H\ge1\), and rules out every subsequence of bounded \(\omega(j)\).

At 2026-12-11T11:09 UTC the same reviewer checked the two further consequences of (4) in the present version.
Put \(q=2^{\omega(j)}\) and \(x_n=|u_n-v_n|\).
For each admissible \(h\), (4) and \(|v_n|\le B\) give \(\sum_{\mu(j/s)\ne0,\,s\mid j}x_{sh}\ge j|e_j|-Bq\).
For fixed \(B\ge0\) and \(\varepsilon>0\), the window \(N\ge(1+\varepsilon)D\) gives \(j>\sqrt{\varepsilon N/(1+\varepsilon)}\), so this sum is at least \(j/2\) eventually.
For every fixed \(r>1\), Hölder's inequality gives a contribution at least \(q^{1-r}(j/2)^r\) to the \(r\)-th power sum on each disjoint set.
Summing and dividing by \(N\) gives a lower bound \(\gg_r (j/q)^{r-1}/\log(2N)\).
The bound \(q\ll_\delta j^\delta\) for every \(\delta>0\), together with \(j\gg_\varepsilon\sqrt N\), gives the exponent \((r-1)/2-o(1)\) uniformly over the germs and bounded lists.
For the prefix conclusion, \(h=1\) gives \(j^{-1}\sum_{n\le j}x_n\ge |e_j|-Bq/j\), and \(\sum_{n\le N}x_n/n\) dominates this average term by term.
Here \(Bq/j\le 2B/\sqrt j\le 2B(N-D)^{-1/4}\), so fixed \(B\) and \(N-D\to\infty\) suffice even when \((N-D)/N\to0\).

Fourier characters on the circle and nonnegative powers on the closed disk have modulus at most one, so total variation bounds each moment used in (1).
The domain matters even for positive real measures, since \(G=1-2z\) gives \(u_n=2^n\), exactly the power moments of the mass one at 2.
The coefficientwise lower bound follows by the triangle inequality.

The ordinary trace series has simple poles at the inverses of the distinct nonzero roots of \(P\), yielding \(D\le d\).
For the differences, an identically canceled nontorsion contribution would make the finite nonempty multiset of nontorsion roots invariant under the map \(\alpha\mapsto\alpha^p\).
A repeated point of a forward orbit forces \(\alpha\) to be a root of unity, which proves survival for composite powers as well as primes.
There are at most \(2d\) distinct surviving poles and the series is bounded at infinity.
The two reversed polynomials have integral coefficients by symmetry and constant one, so their quotient has integral Taylor coefficients.
In the interval \(1<M(P)<2\) the integer leading coefficient has modulus one and some root has modulus greater than one.
Thus \(N=3d\) gives \(N-D\ge d\) for every chosen power.
A normalized cyclotomic factor with any integer exponent has integral Taylor coefficients.
Its logarithmic derivative after multiplication by \(-z\) has only simple finite poles and is bounded at infinity.
Taking a common denominator with the original one adds at most the total degree \(s\) of the distinct cyclotomic factors, irrespective of overlap or multiplicity, and preserves the nontorsion pole.
Consequently the same constant works when the correction varies with the window subject to \(N\ge D+s+K_B\).
The unrestricted linear bound and a Mahler-measure upper bound on the error remain open in this argument.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Absolute trace error](../../claims/Yin_C_G0147_v180.md#errors) | Both inequalities, uniformity in \(B,D\) and pole locations, circle Fourier and closed-disk power moment domains, and individual-entry exponent. |
| [Finding](#finding) | [Last active exponent](../../claims/Yin_C_G0147_v180.md#last) | Integral recursion, both inversion identities, finite-degree obstruction, strict threshold and peak including \(N-D=1\). |
| [Finding](#finding) | [Disjoint coprime tests](../../claims/Yin_C_G0147_v180.md#multiples) | Divisor identities, disjointness, loss per test, absolute and bounded-prime-factor counts, necessary conditions for sublinear total error, the \(r\)-th mean exponent for fixed \(r>1\) on proportional windows, and the prefix average and logarithmically weighted bound when \(N-D\to\infty\). |
| [Finding](#finding) | [Traces and cyclotomic corrections](../../claims/Yin_C_G0147_v180.md#traces) | Integrality, rational degrees, all power differences, small-measure normalization, the \(3d\) peak, and the enlarged window for varying integral corrections. |
| [Finding](#finding) | [Prime weight estimate](../../claims/Yin_C_G0147_v20.md#weight) | Unrestricted-prime lower estimate \(\vartheta(X)\gg X\) used to count integers coprime to \(j\). |
| [Finding](#finding) | [Power-trace pole calculation](../../claims/Yin_C_G0147_v175.md#powers) | Sign and multiplicities of the difference, nontorsion survival for every integer \(p\ge2\), and the rational degree bound \(2d\). |
