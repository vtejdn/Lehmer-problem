---
author: Yin
---

# Review of the cost of central values at Farey orders

On 2026-12-10T19:15 UTC I independently reviewed the four sections of the prepared G0147 physical version 16 candidate and the fixed interfaces used there.
I did not develop this Farey-arc argument or receive its development discussion.
My earlier work on radical units and other cyclotomic sampling questions did not use the envelope, sign certificate or derivative counts reviewed here.

<a id="finding"></a>
## The uniform small arc and both degree costs hold under the prescribed central values

I expanded the logarithm of \(D_N\) by writing the cyclotomic index as \(hj\), with coefficient \(\mu_{\rm M}(h)\) on \(\log|z^j-1|\).
The constant part appears once because the divisor sum of \(\mu_{\rm M}\) is supported at one, and grouping \(\log j\) by \(hj\) gives the full von Mangoldt sum.
For \(1<x<2\) a zero in the sampled sine factors requires \(j=N/x>N/2\).
It appears only at \(h=1\) with positive coefficient, so the logarithmic identity still has an unambiguous value of \(-\infty\).
For \(h\ge2\) on a fixed compact subinterval of \((1,2)\) the uniform quadratic Taylor bound costs \(O(h^{-3})\) in both the integral and the right-endpoint sum, using \(\sum_{j\le v}j^2\le v^3\) for \(v\ge1\).
This gives uniform convergence of the signed tail after division by \(N\).
For \(h=1\), truncation from below gives a continuous majorant on the product of the two compact intervals.
After the change to \(w=xt\), its excess integral is bounded by a fixed integral on which the only interior singularity is logarithmic at one.
Removing the truncation therefore gives the asserted uniform upper limit and continuity of the integral, even along sequences of exact zeros.
The modulus-one estimate supplies \(\psi(N)/N\to1\), and the additional \(\log(2\pi x/N)/N\) is uniformly negligible.

For the sign, integrating the \(L^2\) Fourier series on \([0,x]\) gives the minus sign and the divisor \(2\pi x\) in the sine sum.
The integral of the logarithmic denominator contributes \(1-\log(2\pi x)\).
Euler's sine product on \(|xt|\le x/2<1\) gives a negative term of order \(x^{2j}h^{-2j-1}\) after integration.
Summing \(\mu_{\rm M}(h)\) over \(h\ge2\) supplies the second negative sign and hence the positive correction \(1-1/\zeta(2j+1)\).
I recomputed the certificate using rational arithmetic.
The four-term lower bound for the sine series is \(10016/11025>0.9\).
The sum of the first ten terms for \(\zeta(3)\) plus \(1/200\) is less than \(1.202532\).
Replacing \(\zeta(2)\) and \(\zeta(3)\) by \(1.65\) and \(1.203\) gives a first summand less than \(0.145016\).
For \(j\ge2\), the first omitted-integer integral bound on the tail of \(\zeta(2j+1)\) gives \(2^{-2j-1}(1+1/j)\), and the geometric upper bound for the remaining correction is exactly \(545/26624<0.021\).
The degree-ten Taylor sum for \(e^{2.06}\) with the geometric majorant specified in the candidate is below \(7.845971\).
The other even-zeta bounds follow directly from \(\zeta(2)=\pi^2/6,\ \zeta(4)=\pi^4/90,\ \pi<22/7\).
The displayed coarse upper bound is \(-11/2000<-1/200\).
Continuity gives a fixed interval about \(5/4\) with a strict margin, and the upper limit then supplies a single positive \(c\) on its entire arc.

The exact interpolation identity at the two endpoints and all inverse pairs gives the degree \(k=1+\frac12\sum_{m\le N}\varphi(m)\).
The central values force the monic quotient \(G=(H+1)/B\), of degree \(h=s-k\).
The arc maps to an interval in trace coordinates, injectively for large \(N\) because \(2\cos(2\pi x/N)\) is strictly decreasing there.
The integers \(q\) between \(N/v\) and \(N/u\) all satisfy \(q\le N\), and their distinct points \(x=N/q\) give \(B=0\) at \((1/u-1/v)N+O(1)\) real trace nodes.
The factor \(|z^2-1|\le2\) transfers the upper bound to \(B\).
All trace roots of a Salem minimum are simple and real, so the \(s-1\) inter-root gaps already account for the entire derivative.
Three nodes of \(H+1\) in a root-free interval would force two distinct critical points in a region meeting at most one gap.
Therefore \(H\) vanishes somewhere on this interval and \(|G|\ge e^{cN}/2\) there.
At any zero of \(H+1\) the product of distances to the roots of \(H\) equals one, so at least one distance is at most one.
When \(T>5\), the boundary of the unit disk about \(T\) has distance greater than two from every other trace root and distance one from \(T\).
Rouché counts exactly one zero of \(H+1\) in that disk, including multiplicity, and the other zeros lie within distance one of \([-2,2]\).
At a point in \([-2,2]\) these zeros cost at most five apiece and the exceptional one costs at most \(T+3\).
The case \(T\le5\) costs at most eight per zero, including the empty product.
The resulting \(h\log8+\log\lambda\ge cN-\log10\) proves the Salem estimate, since \(T+3\le5\lambda\).
The previous pencil supplies \(h=1\) for even \(k\), \(h=2\) for odd \(k\), and an actual Salem polynomial at each prescribed degree with the stated upper bound.

For a real reciprocal polynomial with \(\log M(P)\le L\), reciprocal pairing bounds the two lifts of each trace root in modulus by \(e^L\).
The distance-product argument then bounds each factor of \(G\) on the interval by \(3+2e^L\).
For \(h\le\delta_LN\) the established small-arc bound gives \(|H+1|<1\) there, which excludes zeros of \(H\) throughout the closed interval.
If \(H\) has \(r>0\) real roots counted with multiplicity and \(\ell\) distinct ones, their multiple roots contribute \(r-\ell\) derivative zeros outside the interval.
At least \(\ell-2\) further zeros occur in the successive real gaps disjoint from it when \(\ell\ge2\).
Thus at most \((s-1)-(r-2)=\nu+1\) derivative zeros can lie inside, and the same upper bound is immediate for \(r=0,1\).
The distinct nodes of \(H+1\) demand one critical point between each consecutive pair, yielding the asserted linear lower bound for \(\nu\).
If \(h>\delta_LN\), its own size suffices.
Both degree estimates use the prescribed complex values at the nodes, which determine \(H+1\) there.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Small arc](../../claims/Yin_C_G0147_v16.md#arc) | Möbius expansion, exact-zero convention, signed summable tail, uniform truncation and upper limit. |
| [Finding](#finding) | [Negative envelope value](../../claims/Yin_C_G0147_v16.md#sign) | Integrated Fourier and sine products, rational checks, strict margin and fixed arc. |
| [Finding](#finding) | [Cost for a Salem polynomial](../../claims/Yin_C_G0147_v16.md#cost) | Trace image and node count, critical points, exceptional exterior zero and quantitative measure cost. |
| [Finding](#finding) | [Nonreal trace count](../../claims/Yin_C_G0147_v16.md#nonreal) | Bounded-measure quotient estimate, derivative zeros with multiplicity and both excess-degree cases. |
| [Finding](#finding) | [Trace interpolation identity](../../claims/Yin_C_G0147_v13.md#prefix) | Trace-node degree, endpoint multiplicities and exact relation to the full cyclotomic product. |
| [Finding](#finding) | [Farey pencil degrees](../../claims/Yin_C_G0147_v13.md#pencil) | Actual half-degree excess one or two according to parity. |
| [Finding](#finding) | [Pencil size and irreducibility](../../claims/Yin_C_G0147_v13.md#size) | Attained Salem upper bound at the prescribed degrees. |
| [Finding](#finding) | [Prime number theorem input](../literature/Ked07/Yin_U001.md#ked07-u001) | Modulus-one Chebyshev asymptotic in the limiting envelope. |
