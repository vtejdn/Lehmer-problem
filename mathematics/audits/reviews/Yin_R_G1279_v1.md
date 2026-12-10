---
author: Yin
---

# Review of the Gaussian logarithmic profile for squarefree cyclotomic orders

On 2026-12-10T20:01 UTC I independently reviewed the three sections of the completed G0147 version 27 candidate and the mathematical inputs used in them.
I previously reviewed the single-prime profile and developed the separate nontorsion comparison cited in the last section.
I did not participate in deriving this squarefree construction, its joint sampling estimate or its Gaussian limit.

<a id="finding"></a>
## The exceptional order, the joint sampling bound and the Gaussian limit

At fixed \(r\) the prime intervals are disjoint for large \(Y\), and Bertrand's postulate supplies a prime in each even for real \(Y\), by applying it at the integer part of the lower endpoint.
All prime factors tend to infinity and \(d/N=\prod_i(1-1/q_i)\to1\).
Consequently \(M\asymp_{r,L}Y^{(s-1)/2}\sqrt{\log Y}\) and \(M<N\) eventually.
For \(m<N\), the absolute cyclotomic resultant is one unless \(N/m\) is a positive prime power, in which case squarefreeness forces \(m=N/q_i\).
The \(Y\)-exponent of \(N/q_{r-1}\) is \((s-2)/2\), strictly below the cutoff exponent \((s-1)/2\), and every other such order has a larger exponent than the cutoff.
The factors of \(\sqrt{\log Y}\) do not affect these strict comparisons.
The special case \(r=1\) gives \(m_*=1\), where evaluation at one gives \(q_0\).
In every case the exceptional resultant is \(q_{r-1}^{\varphi(m_*)}\), so its primitive signed mean is \(\log q_{r-1}\).
The displayed harmonic sum uses the denominator \(M\); to obtain its probability-weighted version the denominator is instead \(\sum_{m\le M}\varphi(m)/m\).
For natural and ordinary totient probabilities the exceptional order contributes \(\log q_{r-1}/\lfloor M\rfloor\) and \(\varphi(m_*)\log q_{r-1}/\sum_{m\le M}\varphi(m)\), respectively.
For an independent finite check I took \(Y=2\), primes \(3,5,17\) and \(L=1\).
For \(N=255\), \(d=128\) and \(\lfloor M\rfloor=26\), exact cyclotomic resultants were one at all orders except \(15\), where I obtained \(6975757441=17^8\).

The subset products have distinct binary exponents \(0,\ldots,s-1\), including \(h_\varnothing=1\).
For a nonzero test vector with largest active binary exponent \(v\), its leading term has modulus at least \(Y^v\).
For \(v>0\) the remaining terms contribute at most \(2^r H\sum_{j<v}Y^j=O_r(HY^{v-1})\); the case \(v=0\) has no remaining terms.
Here \(H=o(Y)\) since \(b(s-1)/2<1\), and the logarithmic factor from the critical cutoff does not alter this inequality.
All the resulting integer frequencies are nonzero and polynomially bounded in \(M\) at fixed \(r,L\).
The absolute Ramanujan sum estimate, Markov's inequality and a union over \((2H+1)^s-1\) characters therefore remove at most \(M^{bs+\eta+o(1)}\) conductors, with \(bs+\eta=9e/32<\epsilon\).

For \(g=(m,h_J)\) the reduced numerator \(h_J/g\) is a unit modulo \(t_J=m/g\).
The surjection \((\mathbb Z/m)^\times\to(\mathbb Z/t_J)^\times\) then proves exact uniformity of that marginal even when \(m\) has one or more prime factors in \(N\).
The order of the marginal obeys \(m\mid t_Jh_J\), so the number of original orders with \(t_J\le M^\eta\) is at most the stated sum of divisor counts for polynomial-size integers.
At fixed \(r\), discarding these for all subsets, the character exceptions and \(m_*\) stays within \(O_{r,L,\epsilon}(M^\epsilon)\).
At every point retained, each Möbius factor \(1-z^{h_J}\) is nonzero.
The divisor \(h_J\) of the squarefree \(N\) has exponent \(\mu_{\mathrm M}(N/h_J)=(-1)^{r-|J|}\), giving precisely the claimed finite logarithmic identity.
There are equally many signs and the independent Haar coordinates have identical laws, which proves symmetry of \(S_r\).

For the marginal of order \(t_J>M^\eta\), the discrete truncation error is \(O(t+M^{-\eta+o(1)})\) because \(\tau(k)/\varphi(k)\le\tau(k)^2/k\), uniformly in \(M^\eta<k\le M\).
The Haar truncation error is \(O(t)\) by integrating the arc-length estimate.
For any \(1\)-Lipschitz \(g\) normalized by \(g(0)=0\), the error after summing and composing is bounded by the sum of those \(s\) marginal errors.
After truncation the composed test has supremum \(O_r(\log(2/t))\) and Lipschitz constant \(O_r(1/t)\).
The two product Fejér errors are then \(O_r(M^{-2b/3}\log(2M))\) and \(O_r(M^{bs-\eta}\log(2M))\).
These and the marginal errors save a fixed power independent of the particular \(g\), justifying the supremum defining \(W_1\).
The two nonnegative-part tests are admissible, and zero signed norm outside \(m_*\) makes their sampled expectations exactly equal.
Every exponent prime to \(N\) permutes the roots of \(\Phi_N\), so the same laws and the same exceptional conductors work for all such exponents at once.

The \(L^2\) logarithmic sine Fourier series has no constant term and gives variance \(\pi^2/12\).
At the negative tail \(\mathbb P(f(X)<-v)=O(e^{-v})\), which gives finite third absolute moment, and the positive part is bounded.
In the replacement argument the independently signed summands and the Gaussian replacements agree in their first two moments after division by \(\sqrt s\).
For a smoothed \(1\)-Lipschitz test, convolution of its bounded weak derivative with the rescaled second derivative of the kernel costs \(O(\lambda^{-2})\) in supremum norm.
Conditioning on the unchanged summands and summing the third-order Taylor errors costs \(O(s^{-1/2}\lambda^{-2})\), while undoing the smoothing twice costs \(O(\lambda)\).
Taking \(\lambda=s^{-1/6}\) gives the stated bound.
The Gaussian absolute first moment divided by two is \(\sqrt{\pi/24}\), yielding the normalization of \(C_r\).

For each \(r\), both the fixed-\(r\) error and the natural exceptional fraction at \(\epsilon=1/2\) can be made at most \(1/r\) by choosing \(Y_r\) sufficiently large.
This diagonal choice allows the constants and power saving to depend on \(r\).
The largest probability weight is \(O(1/M)\) for both totient normalizations with absolute asymptotic constants, which transfers the exceptional fraction along the same sequence.
Scaling the sampled and target laws by \(s^{-1/2}\) reduces the first \(W_1\) comparison by that factor, and the triangle inequality with the Gaussian comparison gives uniform convergence over the retained conductors.
For exponents divisible by some \(q_i\), their powered primitive root has degree \(\varphi(N/\gcd(a,N))<\varphi(N)\) since all the \(q_i\) are eventually odd.
Thus the distinction from a full-degree nontorsion sequence holds, including vanishing distances between the powers prime to \(N\).

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Individual primitive profiles](../../claims/Yin_C_G0147_v27.md#profile) | Degree window, power invariance, the only nonunit resultant and its exact mass. |
| [Finding](#finding) | [Frequencies and marginal truncation](../../claims/Yin_C_G0147_v27.md#sampling) | Binary separation, exceptional character and image orders, all Möbius signs and the uniform Lipschitz test bound. |
| [Finding](#finding) | [Gaussian limit](../../claims/Yin_C_G0147_v27.md#gaussian) | Variance, third-moment replacement, half-normal constant, diagonal choices and conductor weights. |
| [Finding](#finding) | [Cyclotomic resultants](../literature/Lou97/Yin_U001.md#lou97-u001) | Absolute value at a prime ratio, exponent of the smaller conductor and the linear case. |
| [Finding](#finding) | [Ramanujan and Fejér comparisons](../../claims/Yin_C_G0147_v11.md#sampling) | Absolute sum at nonzero polynomial-size frequencies and approximation of a bounded Lipschitz test on the product torus. |
| [Finding](#finding) | [Primitive marginal tails](../../claims/Yin_C_G0147_v22.md#estimate) | Uniform truncation of one logarithm on primitive orbits and under Haar measure. |
| [Finding](#finding) | [Log-sine Fourier series](../../claims/Yin_C_G0147_v16.md#sign) | Mean and variance for a single Haar logarithm by Parseval. |
| [Finding](#finding) | [Conductor weights](../../claims/Yin_C_G0147_v21.md#window) | Both totient normalizations and control of their largest atoms. |
| [Finding](#finding) | [Nontorsion minima](../../claims/Yin_C_G0147_v24.md#minima) | Contrast with the all-power degree-preservation hypothesis. |
| [Finding](#finding) | [Nontorsion pair distances](../../claims/Yin_C_G0147_v24.md#pairs) | Scope of the separate positive-measure pair-separation result. |
