---
author: Yin
---

# Review of the prime cyclotomic one-sided logarithmic profile

On 2026-12-10T19:35 UTC I independently reviewed the three sections of the completed G0147 version 22 candidate and the mathematical interfaces it uses.
I reviewed the preceding height-spectrum transfer and its prime cyclotomic example.
I did not develop the individual-conductor estimate or the limiting profile in this version.

<a id="finding"></a>
## A single set of conductors gives the stated constant for every admissible power

Every positive exponent prime to \(q\) permutes the \(q-1\) primitive \(q\)-th roots, so all the full power polynomials are exactly \(\Phi_q\).
For \(2\le m\le M<q\), raising to \(q\) also permutes the primitive \(m\)-th roots, and the nonzero numerator and denominator in \(\Phi_q(z)=(z^q-1)/(z-1)\) have the same product on that orbit.
This proves the exact equality of the two partial means at each such order.
At \(m=1\) their values are \(\log q,0\), and at any \(m>1\) dividing \(q-1\) or \(q+1\) the logarithmic difference vanishes pointwise by symmetry under inversion.
These exceptional behaviors occur within the stated range, including \(m=2\) for all odd \(q\).
The original cutoff \(L\sqrt{d\log(2d)}\) lies between \(d^{1/3}\) and \(q\) eventually for any fixed \(L>0\).

For every tested integer pair \((k,j)\ne(0,0)\), the relation \(k+qj=0\) would force \(j=0\) when \(|k|\le H<q\), and hence \(k=0\).
Thus all the nonconstant characters in the comparison to product Haar use nonzero integer frequencies, whatever their residues modulo the individual \(m\).
Their absolute sizes are at most \(H(q+1)\), polynomial in \(M\) uniformly for the given \(c>0\).
The absolute Ramanujan estimate follows from the divisor formula by summing first over divisors of that nonzero frequency, bounding the remaining harmonic sum by \(O(\log(2M))\) and \(m/\varphi(m)\) by \(\tau(m)\).
It controls the sum of the absolute errors, as required by the union over \(O(H^2)\) tests.
The product Fejér kernel on two circles has first angular moments \(O(\log(2H)/H)\) in both coordinates, and the truncated partial logarithms have Lipschitz constant \(O(t^{-1})\) and supremum norm \(O(\log(2/t))\).
This gives both Fourier error terms with constants independent of \(m,q\).

Each marginal of the sampled pairs is the uniform primitive orbit, also for composite \(m\).
Möbius inversion counts reduced residues in any interval of normalized length \(l\) with error \(O(\tau(m))\) about \(l\varphi(m)\).
The arc where \(|1-z|\le v\) has normalized length \(O(v)\) for \(0<v\le1\), while the sampled distribution vanishes there for \(v<4/m\), by the chord lower bound.
Consequently the integral of the sampled sublevel mass against \(dv/v\) from zero to \(t\) is \(O(t+\tau(m)\log(2m)/\varphi(m))\), including when \(t<4/m\).
The Haar analogue is \(O(t)\).
The positive part is \(1\)-Lipschitz, so the two marginal errors add for either choice of sign.

With the candidate's \(\epsilon_0,b,\eta\), the Markov union costs at most \(M^{2b+\eta+o(1)}=M^{5\epsilon_0/16+o(1)}\), and the small-order removal costs \(O(M^\eta)\).
Beyond that removal, \(\tau(m)/\varphi(m)\le\tau(m)^2/m\ll m^{-1/2}\).
The four error terms are bounded respectively by \(O(M^{-b/3})\), \(O(M^{-\eta/2}\log(2M))\), \(O(M^{-2b/3}\log(2M))\), and \(O(M^{2b-\eta}\log(2M))\).
All save a fixed power of \(M\), uniformly for every cutoff \(d^c\le M<q\), and no additional exceptional conductors arise when varying the power.

The folded-angle quantile \(Q(u)=\log(2\sin(\pi u/2))\) increases strictly on \(0<u<1\) and is integrable at zero.
Integrating \(Q(v)-Q(u)\) over \(u<v\) gives \(\int_0^1(2u-1)Q(u)\,du\).
The \(L^2\) log-sine series permits termwise pairing with the bounded weight, and integration of each cosine gives \(2((-1)^k-1)/(\pi^2 k^2)\).
Thus the partial expectation is \(4(1-2^{-3})\zeta(3)/\pi^2=7\zeta(3)/(2\pi^2)\), numerically \(0.4262783988175\ldots\).
At \(\epsilon=1/4\), the exceptional conductors contribute \(O_c(M^{-3/4}\log(2M))\) to the average absolute deviation under any of the three weights.
Indeed each normalized weight is \(O(1/M)\), the two logarithms at every \(m\ge2\) lie in a common interval of length \(O(\log(2M))\), and \(\log q=O_c(\log(2M))\) at \(m=1\).

For odd primes \(p\), the real algebraic integers \(t_p=2+\zeta_p+\zeta_p^{-1}\) have degree \((p-1)/2\), since a primitive \(p\)-th root has degree two over its real trace field.
All conjugates are strictly positive because \(p\) is odd.
Half the height of \(t_p\) is the mean of the continuous function \(\log^+|1+z|\) on primitive \(p\)-th roots, with the value zero at \(z=-1\).
Prime-grid Riemann sums converge to \(\mathbb E[f(X)_+]\) after changing the sign of the uniform circle point.
Since the \(t_p\) are distinct, every threshold above this limiting half-height has infinitely many exceptions, proving \(b_+/2\le\mathbb E[f(X)_+]\).
The quantile above has range \((-\infty,\log 2)\), and every interior \(w\) has strictly positive probabilities on both sides under the law of \(f(X)\).
Conditionally on \(f(Y)=w\), the two parts of \(w-f(X)\) thus have positive expectations, and their difference is \(w\) because \(\mathbb E f(X)=0\).
It follows that the conditional positive-part expectation strictly exceeds \(w_+\).
Integrating proves the strict comparison with the full essential threshold, independently of the explicit Tomar lower bound.
As a numerical check, integration of \(Q(u)\) from \(1/3\) to \(1\) gives \(\mathbb E[f(X)_+]=0.3230659472194\ldots\).
The example quantifies the two lower bounds on a torsion sequence at the stated cutoffs and permits exceptional individual orders.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Individual conductor profile](../../claims/Yin_C_G0147_v22.md#profile) | Exact orbit identities, common power range, cutoff range and exceptional fixed orders. |
| [Finding](#finding) | [Finite sampling error](../../claims/Yin_C_G0147_v22.md#estimate) | Nonzero integer frequencies, four uniform error terms, singular marginal tails and exceptional count. |
| [Finding](#finding) | [Constant and threshold comparison](../../claims/Yin_C_G0147_v22.md#constant) | Product-Haar quadrature, three weighted deviations and strict domination of the essential half-height. |
| [Finding](#finding) | [Ramanujan and Fejér estimates](../../claims/Yin_C_G0147_v11.md#sampling) | Absolute error summed over conductors at polynomial-size nonzero frequencies and product-kernel Lipschitz comparison. |
| [Finding](#finding) | [Primitive conductor sampling](../../claims/Yin_C_G0147_v7.md#sampling) | Ramanujan divisor formula, reciprocal totient and divisor bounds. |
| [Finding](#finding) | [Logarithmic sine series](../../claims/Yin_C_G0147_v16.md#sign) | Radially damped \(L^2\) circle series and the cosine coefficients of the folded quantile. |
| [Finding](#finding) | [Prime torsion calibration](../../claims/Yin_C_G0147_v21.md#common) | Original-degree window and the same cyclotomic polynomial for all admissible powers. |
| [Finding](#finding) | [Conductor normalizations](../../claims/Yin_C_G0147_v21.md#window) | Three probability weights and largest atom for the averaged error. |
| [Finding](#finding) | [Essential height threshold](../../claims/Yin_C_G0147_v21.md#limit) | Finite strict sublevels, the half-height convention and the numerical lower bound from Tomar. |
