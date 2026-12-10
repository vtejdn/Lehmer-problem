---
author: Yin
---

# A rational power-orbit model with integral initial coefficients and separated signed sums

<a id="model"></a>
## The orbit sums and their arithmetic boundary

Use normalized circle measure, and write \(F_{[a]}\) for the monic polynomial on the full list of \(a\)-th powered roots of \(F\).
Prescribe finite positive integers \(B_j,s_j\) and real numbers \(H_j\ge1\), allowing arbitrarily rapid growth.
Put \(\eta_j=e^{-j}\) and \(K_j=\lfloor1/\eta_j\rfloor\).
There are monic reciprocal polynomials \(P_j\in\mathbb Z[1/3][X]\), irreducible over \(\mathbb Q\), of strictly increasing degrees, such that the following hold.

* The constant coefficient is one and the coefficients of degrees \(1,\ldots,K_j\) are exactly zero.
  There is a single positive reciprocal pair off the circle, every circle root is simple and every positive power of a root retains the full degree.
  The monic logarithmic measure \(\varepsilon_j=m(P_j)\) belongs to \((\eta_j/2,2\eta_j)\).
* The centered logarithms \(f_j=\log|P_j(e^{it})|-\varepsilon_j\) have uniformly bounded \(L^1\) norms and \(f_j\,d\nu\) converges weakly to zero.
  Set \(f_{i,a}=\log|(P_i)_{[a]}(e^{it})|-a\varepsilon_i\).
  Take integers \(h_{i,a}\) for \(1\le i\le j,\ a\ge1\), at least one with \(i=j\) nonzero, and with \(\sum_{i,a}a|h_{i,a}|\le B_j\).
  For any signed integral cyclotomic logarithm \(G\) and any sum \(v\) of integrable functions with periods \(2\pi/q\) from a set of at most \(s_j\) primes, put \(w=\sum_{i,a}h_{i,a} f_{i,a}+G-v\).
  Constants may be added to \(v\).
  Uniformly in these choices,
  \[
             \int_{\{|w|>H_j\}} |w|\,d\nu\ge1/64,\qquad
                         \|w\|_2\ge 2H_j .                            \tag{1}
  \]
  The second conclusion allows an infinite norm.
* For any prime \(p\) and \(a\ge1\) with \(pa\le B_j\), the integral \(H_a\) of the log maximum for \((P_j)_{[a]},(P_j)_{[pa]}\) is at least \(4a(p-1)\).
  The minimum total distance \(W_a\) in turns between the two full argument lists satisfies \(2\pi W_a\ge 8a(p-1)-2(p+1)a\varepsilon_j\).

For example \(B_j\ge 2j e^j\) covers every combination with absolute measure budget \(\sum_{i,a}a|h_{i,a}|\varepsilon_i\le j\), since \(\varepsilon_i>e^{-j}/2\) for \(i\le j\).
Taking \(s_j\ge j+1,\ H_j=e^{j^2}\) then covers the separation thresholds and profile counts in the [signed product and subset-sum estimates](Yin_C_G0916_v4.md#tail) whenever their small-budget hypotheses apply.
All fixed primes and all exponents of any fixed positive measure window eventually satisfy \(pa\le B_j\) under this choice.
The model meets the growth required there by the [integral and angular orbit tests](Yin_C_G0917_v5.md#powers) since \(p^{1+v_p(a)}\le pa\).
The first \(K_j\asymp1/\varepsilon_j\) Taylor coefficients impose actual integer Newton traces and Euler coordinates through that range.
Some later coefficient has a denominator divisible by three, and the primitive integral normalization has logarithmic measure at least \(\log3+\varepsilon_j\).

<a id="rows"></a>
## Prime tests insensitive to all signed cyclotomic corrections

For a prime \(\ell\) define \(D_\ell u=\widehat u(\ell)-\widehat u(1)/\ell\) with \(\widehat u(n)=\int u(t)e^{-int}\,d\nu(t)\).
For \(L_n(t)=\log|1-e^{int}|\), its positive Fourier coefficient at \(k\) is \(-n/(2k)\) if \(n\mid k\), zero otherwise.
Thus for any finite integral binomial sum \(G=\sum b_nL_n\) we have \(D_\ell G=-b_\ell/2\).
The cyclotomic factorization and Möbius inversion identify these sums with all signed integral cyclotomic logarithms.
For \(\ell\) outside the prime set of \(v\), both its first and its \(\ell\)-th coefficient vanish, so \(D_\ell v=0\).
Each test has \(L^1\) operator norm at most two.
For any list \(\mathcal P\) of distinct primes,
\[
   \sum_{\ell\in\mathcal P}|D_\ell u|^2
     \le 2\sum_{\ell\in\mathcal P}|\widehat u(\ell)|^2
       + 2|\widehat u(1)|^2\sum_{\ell\ge2}\ell^{-2}
     \le4\|u\|_2^2.                                                   \tag{2}
\]

We shall arrange, for every allowed integer combination \(u=\sum h_{i,a}f_{i,a}\), at least \(s_j+\lceil16384(H_j+1)^2\rceil\) distinct primes at which \(\operatorname{dist}(D_\ell u,\frac12\mathbb Z)\ge1/8\).
The functions \(f_{i,a}\) are real and even.
After deleting the at most \(s_j\) primes of \(v\), every remaining row satisfies \(|D_\ell w|\ge1/8\), even when \(G\) is selected after \(u\) and \(v\).
If the tail in (1) had mass below \(1/64\), every remaining row on \(w1_{\{|w|\le H_j\}}\) would have modulus at least \(1/8-2/64>1/16\).
Their number and (2) contradict the upper bound \(H_j\) for the truncated quadratic norm.
Applying (2) directly when \(w\in L^2\) gives the second inequality in (1).

<a id="frequencies"></a>
## Placing spikes while keeping the first harmonics small

At stage \(j\) abbreviate \(\eta=\eta_j,\ K=K_j,\ B=B_j\) and fix \(A=16\).
For the finitely many nonzero integer vectors \(h=(h_a)\) with \(\sum a|h_a|\le B\), put
\[
                   U_h(x)=-A\sum_{a\le B}a h_a\cos(ax).
\]
Its mean is zero and its \(L^2\) norm is at least \(A/\sqrt2\) by cosine orthogonality.
By continuity and the intermediate value theorem there is an arc on which \(U_h\) is within \(1/64\) of either \(1/4\) or \(-1/4\), choosing one sign for each \(h\).

Let \(d_0=K+1\) and choose angles \(\theta_b=2\pi t_b/m_b\), one extremely close to each point of the regular \(d_0\)-point grid.
Use distinct odd prime denominators \(m_b\) and \(1\le t_b<m_b\), for \(1\le b\le d_0\).
They may be taken so large that the nonzero residues modulo every \(m_b\) sample every one of the preceding finitely many arcs, and that
\[
 C_n=d_0^{-1}\sum_b\cos(n\theta_b),\qquad
                        \sum_{n=1}^{K}|C_n|\le1 .
\]
Indeed the exact grid gives zero at all these indices, and \(\cos(nt)\) is \(n\)-Lipschitz.
Also require \(k_0=\prod_b m_b>10^5B+K\), so \(C_{a k_0}=1\) for every integer \(a\).

For each \(h\) choose a residue \(c_h\bmod k_0\) such that \(2\pi c_h t_b/m_b\) lies in its chosen arc modulo \(2\pi\) for every \(b\).
The Chinese remainder theorem gives a reduced class because each chosen residue and each \(t_b\) is nonzero modulo \(m_b\).
For any prime \(\ell\equiv c_h\bmod k_0\) the average \(d_0^{-1}\sum_b U_h(\ell\theta_b)=-A\sum_a a h_a C_{a\ell}\) is within \(1/64\) of the chosen signed quarter.
The [prime number theorem in a fixed reduced class](../audits/literature/Ked07/Yin_U001.md#siegel-walfisz) supplies as many such primes as required, however large the fixed modulus at this stage.

Choose a finite list of the size specified after (2) for each \(h\), with all its primes as large as needed below.
Earlier stages are already fixed.
By the Riemann–Lebesgue lemma, we may require on every chosen prime that
\[
                  |D_\ell f_{i,a}|<1/(64B)
                    \qquad(i<j,\ 1\le a\le B).
\]
Also take every \(\ell>\max(K,10^5 B)\).
We may increase this lower bound by any fixed absolute factor needed for the \(L^1\) estimate below.

Let \(\mathcal E\) consist of all \(a\ell\) with \(1\le a\le B\) and \(\ell\) among the chosen primes, together with all \(ak_0\), \(1\le a\le B\).
For the Fejér kernel \(K_N\), of mean one and coefficients \((1-|n|/N)_+\), put
\[
 b_N(t)= A\left(1-\frac1{2d_0}\sum_b
            [K_N(t-\theta_b)+K_N(t+\theta_b)]\right).
\]
This even centered polynomial has \(L^1\) norm at most \(2A\), and positive-index coefficients \(-A(1-n/N)_+ C_n\).
Choose \(N\) so large that \(|\widehat b_N(n)+AC_n|<1/(1024B)\) throughout \(\mathcal E\).
Change just the coefficients of \(b_N\) at the pairs \(\pm n,\ 1\le n\le K\), setting them to \(\cosh(n\eta)/n\), and call the resulting real even trigonometric polynomial \(b\).
These changes have absolutely bounded \(L^2\) norm: the old coefficients have absolute sum at most \(A\), and the new ones have squared sum at most \(\cosh(1)^2\zeta(2)\) on positive indices.
Thus \(\|b\|_1\) remains bounded by an absolute constant, and the coefficients on \(\mathcal E\) are unchanged.

<a id="realization"></a>
## Exact low integer coefficients and a rational irreducible realization

With \(V(z)=z^2-2\cosh(\eta)z+1\), define
\[
         O_\infty(z)=\exp\!\left(2\sum_{n\ge1}\widehat b(n)z^n\right).
\]
It is entire without zeros, equals one at zero, and has boundary log modulus \(b\).
Since \(\log(1/V)=2\sum_{n\ge1}\cosh(n\eta) z^n/n\) near zero, one has \(O_\infty V\equiv1\bmod z^{K+1}\) in the Taylor series ring.
Choose a sufficiently long Taylor polynomial \(O\) which preserves this jet, has no zeros on the closed disk and satisfies \(\|\log|O|-b\|_\infty<1/(1024B)\) on the circle.
Uniform approximation relative to the nonvanishing \(O_\infty\) gives these properties.

Put \(d=\deg O\) and \(O^*(z)=z^d O(1/z)\).
Choose \(D\) so large that \(D>\max(\mathcal E\cup\{K,d\})\), that the total degree \(D+d+2\) is a power of two exceeding all prior degrees, and that the phase derivative of \(Z=z^D O^*/O\) on the circle is between \(D\) and \(2D\).
Indeed \(Z\) is a finite Blaschke product up to a constant, and its derivative of the argument is \(D\) plus a fixed bounded sum of positive Poisson kernels.
As in the [circle-root realization](Yin_C_G0921_v1.md#realization), \(S=O+z^D O^*\) is monic reciprocal, with constant coefficient one and \(D+d\) simple circle roots.
The phase has degree \(D+d\) and its pushforward of Haar measure has density at most \((D+d)/D\le2\).
Consequently \(\log|1+Z|\) has uniformly bounded \(L^1\) norm.
It also has all Fourier coefficients of absolute index less than \(D\) equal to zero.
For \(0<r<1\), the analytic series \(\log(1+rZ)\) starts at order \(D\), so the assertion holds for its boundary real part.
As \(r\uparrow1\), the real parts converge in \(L^1\) by the bounded phase density and \(L^1\) convergence of \(\log|1+r e^{it}|\), the latter following also from square-summable Fourier coefficients.

The product \(P^0=S V\) is real monic reciprocal with exactly one positive reciprocal pair off the circle, and \(P^0\equiv1\bmod z^{K+1}\).
Its centered logarithm has uniformly bounded \(L^1\) norm since \(\log|S|=\log|O|+\log|1+Z|\) and the centered log of \(V\) has positive coefficients \(-e^{-n\eta}/n\) and hence bounded \(L^2\) norm.
At all \(n\in\mathcal E\) the centered coefficient is within \(3/(1024B)\) of \(-A C_n\) by the choices of \(N,O,D\) and the bound \(1/n\) for the radial term.

Approximate \(P^0\) in its real reciprocal coefficient space while holding the constant, leading and all the specified zero entries and their reflections fixed.
Use denominator \(3^e\) for arbitrarily large \(e\), with every free interior coefficient even in \(\mathbb Z_{(2)}\) and the central coefficient zero modulo four there.
These congruences permit arbitrarily fine meshes, and some free numerator can at the same time be required to be prime to three.
There is a free central position and there are free reflected pairs, since \(D\) can be increased further.
The resulting \(P_j\) of degree \(2^u\) satisfies \(P_j\equiv1+z^{2^u}\bmod2\), and \(P_j(1)\equiv2\bmod4\) since the noncentral entries come in equal even pairs.
Thus \(P_j(z+1)\) is Eisenstein at two over \(\mathbb Z_{(2)}\), proving irreducibility over \(\mathbb Q\).
Taking this perturbation sufficiently small keeps the positive reciprocal pair simple and off the circle, and all simple circle roots remain there by reciprocal conjugation and uniqueness of a nearby root.
The unique exterior root has a singleton fiber under every power.
Transitivity of the conjugate list then implies that all power fibers are singletons.
The measure can be kept in \((\eta/2,2\eta)\).
The primitive integral multiple is \(3^eP_j\), by its leading numerator \(3^e\) and the numerator prime to three.

We may also require the perturbation of the centered boundary log in \(L^1\) to be below \(1/(1024B)\).
Continuity for this fixed degree follows by factoring into linear terms and using the \(L^2\) Fourier series of each reflected factor, including limits at the circle.
This proves the absolute norm bound \(\|f_j\|_1\le C\) for a constant independent of every parameter.
In particular the construction gives
\[
           |\widehat f_j(n)+A C_n|\le 1/(128B)\qquad(n\in\mathcal E).
                                                                         \tag{3}
\]
For fixed \(n\le K\) the zero coefficient jet gives zero \(n\)-th power trace by Newton's identities and reciprocity.
Replacing the exterior root \(e^{\varepsilon_j}\) by its disk reflection \(e^{-\varepsilon_j}\) in that power sum gives \(\widehat f_j(n)=\sinh(n\varepsilon_j)/n\).
The remaining roots were already in the closed disk.
The bounded \(L^1\) norms and trigonometric approximation to continuous tests now give the asserted weak convergence.

<a id="orbit"></a>
## All earlier powers, arbitrary signed corrections and the positive window

The full-list logarithm identity gives \(f_{i,a}=aT_a f_i\) and \(\widehat f_{i,a}(n)=a\widehat f_i(an)\), where \(T_a\) is the average over the \(a\) inverse angles.
For a combination with latest index \(j\), choose the prime list for \(h=(h_{j,a})_a\).
At each of its primes, (3) bounds the error of \(\sum_a h_{j,a}\widehat f_{j,a}(\ell)\) from \(-A\sum_a a h_{j,a} C_{a\ell}\) by \(1/128\).
The term from the first Fourier coefficient divided by \(\ell\) is at most \(CB/\ell\le1/64\), taking the prime thresholds large enough using the absolute norm bound above.
The total contribution from earlier stages is at most \(1/64\) by their chosen row bounds.
Accounting for the \(1/64\) arc error leaves distance greater than \(1/8\) from \(\frac12\mathbb Z\).
This proves (1) by the prime tests.
In particular it applies simultaneously to all pairwise differences of subset sums of powers of the \(j\)-th seed whose exponent budget fits \(B_j\), and to differences involving earlier seeds whenever the latest surviving index is \(j\).
No term count or conductor bound on the signed integral cyclotomic correction was used.

At the frequency \(k_0\) the center averages \(C_{ak_0}=C_{pak_0}=1\).
For \(pa\le B_j\), (3) therefore gives
\[
 |\widehat f_{j,pa}(k_0)-\widehat f_{j,a}(k_0)|
   \ge A a(p-1)-(pa+a)/(128B_j)\ge 8a(p-1).
\]
This nonzero-frequency difference also belongs to the uncentered logs.
The identity expressing the maximum as half the sum and half the absolute difference gives \(2H_a\ge 8a(p-1)\).
For a list at exponent \(d\), write \(w_i\) for its disk-reflected root parameters and \(\omega_i\) for their unit directions.
Its positive Fourier coefficient at \(k\) has modulus and phase given by \(-\sum_i\overline{w_i}^{\,k}/(2k)\).
The sum of \(|w_i^k-\omega_i^k|\) is at most \(k\sum_i|\log|\gamma_i||=2kd\varepsilon_j\), where \(\gamma_i\) are the powered roots.
For two lists the direction sums differ by at most \(2\pi k W_a\), by comparing \(k\)-th powers along a minimizing matching in turns.
At \(k=k_0\) these bounds give \(2\pi W_a\ge16a(p-1)-2(p+1)a\varepsilon_j\), which implies the stated weaker inequality.
These comparisons use an actual frequency but impose no bound on its size relative to a first unequal coefficient.
The construction separates the signed sums and matches the window growth in the monic rational problem, with the loss of integrality confined to later coefficients at the prime three.

## Assessment history

### Decision rational-orbit-packing

| Field | Value |
| --- | --- |
| date | 2026-12-10T13:39 |
| status | proved |
| reason | A single rational model realizes the initial integral coefficients, the separated signed power sums, and the finite-window angular lower bounds. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Rational full-degree orbit models](#model) | Rational full-degree orbit models. |
| argument | [Prime tests under signed corrections](#rows) | Prime tests under signed corrections. |
| argument | [Placement of the Fourier coefficients](#frequencies) | Placement of the Fourier coefficients. |
| argument | [Prescribed coefficients and irreducible realization](#realization) | Prescribed coefficients and irreducible realization. |
| argument | [Cross-seed sums and angular windows](#orbit) | Cross-seed sums and angular windows. |
| dependency | [Real approximation by reciprocal polynomials](Yin_C_G0921_v1.md#realization) | Real approximation by reciprocal polynomials. |
| dependency | [Primes in a fixed reduced class](../audits/literature/Ked07/Yin_U001.md#ked07-u001) | Primes in a fixed reduced class. |
| review | [Packing, realization and power windows](../audits/reviews/Yin_R_G1184_v1.md#finding) | Packing, realization and power windows. |

## Current assessment

[Selected decision](#decision-rational-orbit-packing)
