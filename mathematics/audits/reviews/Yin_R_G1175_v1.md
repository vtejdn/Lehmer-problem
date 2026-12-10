---
author: Yin
---

# Review of the tail bound for real off-circle roots

At 2026-12-10T12:54 UTC an agent outside the development of \(G0909\), physical version 5, independently reviewed its three fixed sections and the cited interfaces.
The reviewer received the fixed mathematical text without its development dialogue, author explanations or a prior review of this proof.

<a id="finding"></a>
## The real-pair crossing, selected divisor tests and truncation

The tail estimate (1) and the quadratic lower bound hold with absolute constants for the full stated real off-circle class.
No bound on the number of reciprocal pairs or the signed cyclotomic multiplicities enters the argument.
The stated trace-field example is included because the imaginary part of \(z+z^{-1}\), for \(z=r e^{it}\), is \((r-r^{-1})\sin t\).

### Crossing for arbitrary radial masses

For every unit-circle factor, including every pole of the correction, the actual and projected powers agree.
Reciprocity pairs the remaining roots as \(\epsilon e^\beta,\epsilon e^{-\beta}\), and the difference between their two power sums is \(\epsilon^j 2(\cosh(j\beta)-1)\).
Thus \(\sum_i\beta_i=\mu\), with repetitions from \(h\) and from multiple roots included, and \(b=\max_i\beta_i\le\mu\).
The unit-constant reversal of the full signed product and its inverse lie in \(\mathbb Z[[z]]\).
Eliminating coefficients by integer powers of \(1-z^n\), followed by logarithmic differentiation and Möbius inversion, makes \(U_n(t)\) integral for the actual signed roots with the displayed division by \(n\).

For \(\phi(y)=2(\cosh y-1)\), each positive summand \(\phi(u\beta)/u\) strictly increases from zero to infinity by its positive power series.
Hence \(A(T)=1/2\) has one solution.
If \(x=Tb\) stayed bounded as \(\mu\to0\), the bound \(A(T)\le\mu\sup_{0<y\le x}\phi(y)/y\) would contradict that crossing.
Conversely the largest pair contributes \(\phi(x)\le T/2=x/(2b)\).
For large \(x\), this gives \(e^x\ll x/b\), implying \(x\ll\log(1/b)\) and \(T\ll b^{-1}\log(1/b)\).
Using \(\coth(z)=1+2/(e^{2z}-1)\) yields \(0<(\log A)'(u)\le b+1/u\) by averaging the logarithmic derivatives of its positive summands.
Over a displacement of at most \(1/(20b)\) from \(T\), the change of \(\log A\) is at most \(1/20+O(1/x)\).
Thus \([2/5,3/5]\) contains all values on the indicated interval for \(\mu\) sufficiently small, uniformly in the pairs.
The integer count \(N\asymp b^{-1}\) follows from the interval length, and \(n/T\to1\) uniformly there.

For even \(n\) the leading term in \(U_n(t-s)\) is \(A(n)\) independent of the signs.
The absolute sum over all divisors above one is bounded by \(n^{-1}\sum_iE(n\beta_i)\).
Indeed \(\phi(v)\le v^2e^v\), giving \(E(y)\le y^2 e^{y/2}\sum_{d\ge2}d^{-2}\).
This is \(o(\phi(y))\) for large \(y\) and \(O_Y(y)\) for \(0\le y\le Y\).
The resulting error is at most \(A(n)/20+C_Y\mu<1/10\) for a fixed large \(Y\) and sufficiently small \(\mu\).
Consequently the distance of \(U_n(t-s)\) to the integers is at least \(1/4\).
Since \(U_n(t)\) is an integer, \(|U_n(s)|\ge1/4\).

### Transfer to centered boundary values

The projected signed log \(g\) has positive Fourier coefficients \(-s_j/(2j)\), including the factor two from the real logarithm.
The sums \(s_j\) are real by conjugation.
The uncentered radial excess of \(P^h\) is nonnegative and has mean \(\mu\), while the cyclotomic quotient already agrees with its projection.
Centering therefore gives \(\|f-g\|_1\le2\mu\).
The displayed divisor row satisfies \(B_ng=-U_n(s)/2\) and \(|B_nu|\le(\sum_{d\mid n}1/d)\|u\|_1\).

In a block of \(N\) consecutive integers there are at most \(N/d+1\) multiples of \(d\).
The sum of these row bounds over the entire crossing interval is \(O(N+\log(2T))=O(N)\).
There are \(N/2+O(1)\) even indices, so discarding the indices whose row bound exceeds a sufficiently large absolute \(C_0\) leaves \(\gg N\) even indices.
On these, \(|B_n f|\ge1/8-2C_0\mu\ge1/16\).

For two selected rows, an entry of their Gram matrix in absolute value is at most \((nm)^{-1}\sum_{j\mid n,\ j\mid m}j^2\).
Summing first over multiples \(m\) in the interval bounds an absolute row sum by \(O(T^{-2}(N\sigma_1(n)+n^2\zeta(2)))\).
Here \(\sigma_1(n)\le C_0n\), \(n\asymp T\) and \(N/T\ll1\).
The absolute column sums obey the same bound by symmetry, giving (2) by the matrix norm bound and Parseval on the positive frequencies.

Losing less than \(1/(32C_0)\) in absolute first moment changes each retained row by less than \(1/32\).
There remain \(\gg b^{-1}\) tests of modulus at least \(1/32\) on the truncation, forcing its squared norm to be at least \(c_1/b\).
When \(b^{-1/2}\) is the larger scale in (1), the bound by \(K^2=c^2/b\) contradicts this for small \(c\).
When \(1/(b\|f\|_1)\) is larger, the bound by \(K\|f\|_1=c/b\) gives the contradiction.
The individual rows give \(\|f\|_1>0\), and the untruncated quadratic estimate gives \(\|f\|_2\gg b^{-1/2}\).
All power lists preserve the measure and house scaling in the statement with full multiplicities.
For a Salem seed its single exterior base gives \(b_0=\log\tau\).

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Real-root tail](../../claims/Yin_C_G0909_v5.md#real-tail) | Both scales in (1), fixed first moment, quadratic bound, full powers and real-root scope. |
| [Finding](#finding) | [Common crossing](../../claims/Yin_C_G0909_v5.md#real-crossing) | Existence and size of \(T\), its interval, all multiplicities, negative real roots and uniform proper-divisor error. |
| [Finding](#finding) | [Divisor rows](../../claims/Yin_C_G0909_v5.md#real-rows) | Projection in \(L^1\), positive proportion of bounded rows, Gram bound and both cases of truncation. |
| [Finding](#finding) | [Integral Euler exponents](../../claims/Yin_C_G0904_v176.md#integrality) | Signed unit-constant series extension and Möbius normalization. |
| [Finding](#finding) | [Radial projection](../../claims/Yin_C_G0916_v1.md#projection) | Nonnegative uncentered radial excess, its mean and centered error. |
| [Finding](#finding) | [Single-pair comparison](../../claims/Yin_C_G0904_v223.md#crossing) | Earlier Euler crossing for one Salem pair, cited for comparison. |
| [Finding](#finding) | [General signed tail](../../claims/Yin_C_G0909_v4.md#tail) | Scope of the earlier estimate used for comparison with the real off-circle hypothesis. |
