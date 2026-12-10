---
author: Yin
---

# Review of the signed harmonic sum in the positive plastic Salem family

On 2026-12-10T20:08 UTC I independently checked the four sections of the G0147 version 28 candidate against the fixed arithmetic and sampling results it uses.
I had previously reviewed related primitive-orbit estimates and examined whether the fixed large-prime argument could cover all the specified powers.
I did not develop the proof in this candidate or receive its author's proof discussion.
My review of the transition is on the positive side \(w/\log\log Y\to+\infty\).

<a id="finding"></a>
## Uniform power normalization, both unit-resultant densities and the transition above \(Y\)

For \(n=D_Y^2-1\) the fixed Salem construction gives \(F=\Phi_8P\), and full degree at every power identifies the sampled power polynomial with the actual minimum.
At \(k=N/8\) the exact eighth-order resultant \((1-4k-4k^2)^2\) has logarithm \(4\log N+O(1)\sim8Y\).
The sole primitive eighth-root contribution can occur only over \(m_a=8/(8,a)\).
That order always divides \(D_Y\) eventually, and \(a\mid D_Y\) for \(a\le Y\).
Thus the full product of the remaining preimages there has modulus one, and division by \(a\varphi(m_a)\) gives exactly the exceptional term in (2).
In the harmonic sum its contribution is \(E/(a m_a M)\), retaining both the power and conductor denominators.
This gives \(\gcd(8,a)/(c a)+o(1)\) uniformly at \(M\sim cY\); it vanishes uniformly when \(M/Y\to\infty\).
When \(8\le M\le Y\), the prefix computation covers every sampled order and gives the stated exact formula.

For the large-prime argument all bounds are at fixed \(B,K,u\), with \(y\asymp\log(2D)\).
At most \((2H+1)^s\) nonzero short integer frequencies must be tested and \(\log(2+|h|)\ll_B\log(2+sHD)\).
Their marked prime reciprocal weight is at most the displayed frequency bound, which is \(O((\log M)^{-3})\) since \(4s(B+2)\le4B(B+2)<J\).
The tuple-marking estimate uses the larger height cutoff \(T=M^{1+K}\); the choice of \(\eta\) gives \(T^\eta\le y^{1/3+o(1)}\).
The reciprocal sum of the primes above \(Z\) from the reduced coordinate denominators therefore also satisfies the required bound.
If \(p\mid\ell\) is unmarked, every primitive-point coordinate formed from a pair difference has denominator divisible by \(p\).
No forbidden tuple for any sublist can occur, because its coordinates have denominators prime to this \(p\).
This gives the uniform lower bound \(T^{-C_0}\), also when \(\ell\) is divisible by additional marked primes.
For each nonresonant short frequency \(h\), multiplicativity gives the bound \(1/(p-1)\) for \(|c_\ell(h)|/\varphi(\ell)\), while resonances agree exactly with the circle integral.
The product Fejér comparison applies both to the truncated logarithm and its cutoff function, whose Lipschitz constants are \(O_B(1/t)\).
The first error is \(O_B((\log M)^{-2B-8}\log\log M)\), and the second is \(o(1/\log M)\) using \(p>Z\).
Also \((\log T)t^{1/(s-1)}=o(1)\) for \(s\ge2\).
Together with the bound on the sampled negative tail and the integral of the Haar tail these estimates give \(V_\ell(A)=m(A)+o(1)\).
For a monomial the modulus is constant on the circle and no nontrivial cyclotomic divisor occurs.

The same \(p>B\) divides none of the pair differences, so G0147 version 15 bounds the effect of removing any cyclotomic product \(C\mid A\) by \(2(s-1)\log(2T)/p=o(1)\).
The factorization of \(\Phi_m(X^a)\) has simple factors at exactly the orders \(\ell\) satisfying \(\ell/(\ell,a)=m\).
All are multiples of \(m\), all are at most \(T\), and their totients sum to \(a\varphi(m)\).
The same usable \(p\mid m\) thus applies in every preimage orbit and to every \(C\) and every \(a\le M^K\), without summing individual exceptions over powers.
Each residual resultant is nonzero, and the stated convex combination gives (3).
Multiples of marked primes cost at most \(M\) times their reciprocal sum.
Partial summation bounds the reciprocal sum for \(y<p\le Z\) by \(O((1+\log(Z/y))/\log y)=O(\log\log M/\log M)\).
The lower bound on the sum in the general polynomial case uses nonnegativity on the omitted conductors, including a zero value under the stated convention.

For the plastic polynomial the bounded-length parent has \(m(F)=m(P)=\mu\).
Every smooth divisor of \(D_Y\) satisfies the exact signed identity, including the moving exceptional order.
If \(m\ne m_a\), none of the preimage orders is eight, so both resultants in the comparison \(0\le V_\ell(P)\le V_\ell(F)\le\log6\) are nonzero at every preimage.
This proves the \(a\)-uniform bound for \(W_{a,m}\) wherever the isolated term needs no subtraction.
The smooth orders outside \(D_Y\) have natural count \(O(M/\sqrt Y)\), and the lost rough orders have count \(O(M\log\log M/\log M)\).
Taking \(K=2\) covers every \(a\le Y\) even if \(M=Y^{1+o(1)}<Y\).
The uniform residual bound on these exceptional orders and (3) on the remaining rough orders give the maximum inside (2).
Multiplication by \(\varphi(m)/m\) followed by the weighted smooth-number limit then gives (1).
The common flat smooth orders and the common positive rough orders bound both the all-powers and the at-least-one-power unit-resultant sets up to \(o(M)\) elements.
The largest normalized mass is \(O(1/M)\) under each weight.
For the ordinary totient density, the cumulative smooth harmonic sum at \(tM\), divided by \(M\), tends to \(t\rho(u)/\zeta(2)\) for every fixed \(0<t\le1\).
Partial summation therefore gives the smooth totient mass \((\rho(u)/(2\zeta(2))+o(1))M^2\), yielding the same normalized density.

In the positive transition range \(M=Ye^w<Y^2\), the large prime in each rough order is unique and occurs to the first power.
The sum of the reciprocals of \(Y<p\le M\) is asymptotic to \(w/\log Y\) by the modulus-one prime number theorem and partial summation, whose endpoint errors \(O(1/\log Y)\) are negligible since \(w\to+\infty\).
The integer floor errors in counting multiples have this same normalized bound.
For the harmonic weight write \(m=ph\) with \((p,h)=1\).
Expanding \(\varphi(h)/h\) by Möbius inversion gives the stated summatory error \(O(\log(2M/p))\).
Summing these errors over \(Y<p\le M\) costs \(O(M/\log Y)\), since \(\pi(x)\ll x/\log Y\) on that interval and partial summation integrates \(1/x\) against the prime count.
The factor \(1-1/p\) changes the main term by relative \(O(1/Y)\).
The lost rough fraction \(O(\log\log M/\log M)\) is \(o(w/\log Y)\) and the smooth exceptions obey the same comparison.
The eighth-order contribution is \(O(e^{-w})=o(w/\log Y)\) under the stated positive growth assumption, uniformly in \(a\).
Thus the sharp first-order term and both natural proportions follow, and \(M/2>Z\) eventually gives the claimed individual-prime estimate after discarding \(O(M/(\log M)^3)\) primes.
At \(w=\sqrt{\log Y}\) the positive prime proportion tends to one in the specified prime interval even as the natural proportion of positive conductors tends to zero.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Slope and isolated term](../../claims/Yin_C_G0147_v28.md#slope) | Exact normalization at \(m_a\), uniform max error, proportional and subpower cutoffs, and the density statements. |
| [Finding](#finding) | [Large prime factor for all powers](../../claims/Yin_C_G0147_v28.md#primes) | Marked reciprocal weights, uniform orbit and cofactor estimates, larger tuple cutoff and all-power convex combination. |
| [Finding](#finding) | [Plastic family bounds](../../claims/Yin_C_G0147_v28.md#families) | Exact smooth cancellation, exceptional sizes, upper bound away from \(m_a\), and partial summation for ordinary totient weight. |
| [Finding](#finding) | [Positive logarithmic transition](../../claims/Yin_C_G0147_v28.md#transition) | First-order rough count and weight, eighth-order cost, both quantifiers over powers and the dyadic prime interval. |
| [Finding](#finding) | [Eighth-order norm](../../claims/Yin_C_G0147_v26.md#plastic) | Exact polynomial in \(N/8\) giving \(E=4\log N+O(1)\). |
| [Finding](#finding) | [Common Salem prefix](../../claims/Yin_C_G0147_v26.md#prefix) | Minimum, degree preservation, original measure, flat preimage values and excess smooth prime powers. |
| [Finding](#finding) | [Exceptional sublists](../../claims/Yin_C_G0147_v11.md#small) | Finite tuple count and denominator restrictions through \(T\), for every coefficient sublist. |
| [Finding](#finding) | [Sampling and truncation](../../claims/Yin_C_G0147_v11.md#sampling) | Lipschitz Fejér approximation and the sparse circle sublevel bound. |
| [Finding](#finding) | [Rough conductor argument](../../claims/Yin_C_G0147_v11.md#rough) | One unmarked prime suffices for all nonresonant Ramanujan coefficients. |
| [Finding](#finding) | [Prime-order cutoff](../../claims/Yin_C_G0147_v11.md#primes) | Polylogarithmic box and sampled negative tail. |
| [Finding](#finding) | [Cyclotomic cofactor expense](../../claims/Yin_C_G0147_v15.md#small-primes) | Clean prime and arbitrary cyclotomic removals at each preimage order. |
| [Finding](#finding) | [Power factorization](../../claims/Yin_C_G0147_v15.md#powers) | Simple factors, lifted orders and dimension-normalized convex combination. |
| [Finding](#finding) | [Smooth conductor limits](../../claims/Yin_C_G0147_v9.md#smooth) | Natural and harmonic Dickman limits for changing \(M\), including the fixed \(tM\) cutoffs. |
| [Finding](#finding) | [Conductor normalizations](../../claims/Yin_C_G0147_v21.md#window) | Probability denominators and exceptional counts for all three weights. |
| [Finding](#finding) | [Prime number theorem](../literature/Ked07/Yin_U001.md#ked07-u001) | Modulus-one counting and partial summation on the restricted prime interval. |
