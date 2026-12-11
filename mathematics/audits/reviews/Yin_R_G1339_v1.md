---
author: Yin
---

# Review of prime denominators and the path realization of delayed nonintegrality

At 2026-12-11T01:00 UTC a reviewer for Yin examined all three sections of the fixed candidate for G0147 v86.
The reviewer had no part in deriving this result and received the fixed text without its development discussion, author explanations or earlier findings on it.
The inspection included the two direct source claims at the interfaces used in the proof.

<a id="finding"></a>
## Denominator growth, the Pisot seed and the lifted support

The slope and bounded-error estimates hold, and the constructed family gives the stated exact common denominators for every \(N\ge0\).
The example realizes nonintegrality first at the last of the original \(d\) moments and has a genuine Salem output whose exterior root increases to two.

### Scaled inversion and passage to circle moments

Writing \(B^*(t)=t^dB(1/t)\), the equality \(B^*(t)M(t)=t^{d-1}C(1/t)/j\) gives a monic recurrence in the moments at indices \(k\ge d\), since \(B^*(0)=1\).
The smallest valuation among the first \(d\) moments therefore bounds all later valuations from below, and \(m_0=1\) also covers degree one.
The definition of \(\nu_p\) gives \(v_p(m_k)\ge-k\nu_p\), while \(j m_k\in\mathbb Z\) gives the separate bound \(v_p(m_k)\ge-v_p(j)\).
From \(M^{-1}M=1\), each inversion step preserves the former inequality for \(u_n\).
The constant and linear coefficients of the inverse are \(1,-m_1\), giving \(\ell_k=-u_{k+2}\) with the indicated shift and sign.
Positivity and location of the stripped masses at zeros of \(C\) use interlacing independently of normalized integrality, which is needed for the separate cyclotomic conclusion.
The variance-zero case gives the zero measure.

For positive slope \(a/b\) the uniformizer \(\pi\) with \(\pi^b=p\) gives scaled coefficient valuation \(b v_p(m_k)+ak\).
All these integers are nonnegative, one positive index attains zero, and all indices greater than \(v_p(j)/\nu_p\) have positive valuation.
The extension is totally ramified, so reduction gives the stated nonconstant polynomial \(U\) over \(\mathbb F_p\).
Choose a common multiple of the orders of its nonzero roots and multiply by a power of \(p\) at least as large as their greatest multiplicity.
Then \(U\mid 1-T^q\), and \((1-T^q)/U\) has degree less than \(q\) and constant coefficient one.
Expanding over \(1-T^q\) gives coefficient one at every multiple of \(q\), as does reduction of \(M(\pi^aT)^{-1}\).
This forces \(v_p(u_n)=-n\nu_p\) at those indices.
More precisely, the least period of this reduced inverse series is the least such \(q\), because any period gives a numerator of degree less than that period on multiplication by \(1-T^q\).
The general statement only requires a computable period.

For \(n\ge3\) the leading coefficient of \(D_{n-2}\) is one and the lower terms integrate to numbers of strictly higher valuation when this extremum is attained.
At \(n=2\) the constant polynomial \(D_0=2\) need only supply the upper bound.
The greatest eligible multiple of \(q\) up to \(N+2\) differs from \(N+2\) by less than \(q\) for sufficiently large \(N\), giving the lower slope bound with bounded error.
Zero slope gives integrality throughout by inversion and the integral trace recurrence.
Only primes dividing \(j\) can occur, so a positive slope for one prime already gives exponential growth of the full denominator, and vanishing of every slope gives the stated integrality criterion.
In that case the cited cyclotomic coefficient bound retains its dependence on an upper bound for the associate measure, and the cited positive gap is absolute.

### The two paths and the two minimal polynomials

For the rank-one update at the two chosen vertices, the determinant multiplier is \(1-g_m-g_{m+1}\).
The sum of its updated diagonal resolvents equals \(g_m+g_{m+1}+(g_m^2+g_{m+1}^2)/(1-g_m-g_{m+1})\), which gives the two claimed polynomial formulas.
The eigenvectors of this tridiagonal matrix are determined by their first coordinate, and simultaneous vanishing at adjacent vertices forces all coordinates to vanish.
Thus the two resolvents together see every simple eigenvalue with strictly positive residue.
Rank-one interlacing leaves at most one eigenvalue at or above two and none at or below minus two.
The secular sum exceeds one at two and decreases to zero at infinity.
For each \(y>2\), \(g_i(y)\) increases to the smaller root of \(g^2-yg+1=0\), which bounds the recursion from above and equals \(1/2\) at \(y=5/2\).
This proves \(2<p_m\uparrow5/2\) strictly and \(1<\tau_m\uparrow2\) strictly.
The interval \((2,5/2)\) contains no rational integer, so the algebraic integer \(p_m\) has another conjugate.
Every other conjugate is in \((-2,2)\), so the discriminant \(p_m^2-4\) is negative at some real embedding and cannot be a square in \(\mathbb Q(p_m)\).
The two conjugates over the distinguished embedding are \(\tau_m,\tau_m^{-1}\), and the other embeddings give circle roots.

In reversing \(h\), \(C_0\) has zero constant term and is reciprocal in the fixed degree \(2d\).
This gives \(h^*=(1-z)D_0-zC_0\), \(h(0)=-1\), and \(zh-h^*=(z^2-1)D_0\).
At a root away from zero, coprimality excludes poles in the equation \(z-1=R(z+1/z)\).
For nonreal exterior \(z\) the sign of \(\operatorname{Im}(z+1/z)\) equals that of \(\operatorname{Im}z\), while the positive-residue Cauchy transform reverses the sign.
On the nonreal circle the trace and its finite transform are real.
The signs \(R(2)<0\) and \(R(-2)>-2\) exclude the endpoints.
On each real exterior interval avoiding the pole the derivative of \(z-1-R(z+1/z)\) is positive.
At \(-1\) it is negative in value, at \(1\) positive, and on passing through \(\tau_m\) its limits go from \(+\infty\) to \(-\infty\).
It follows that \(h\) has exactly one exterior root, simple and greater than \(\tau_m\).
Every remaining root is strictly interior, so monicity and the nonzero unit constant exclude another integral factor.
The Pisot minimum is nonreciprocal since its degree exceeds two and it has no circle root.
Substitution in the matching trace formula recovers \(C_0/D_0=C/B\), and the displayed associate has multiplicative Mahler measure \(\tau_m\).

### The first delayed denominator and the primes of the lifted roots

After deletion of the far endpoint of the longer arm, reflection exchanges the two marked vertices and their loops.
Reaching the deleted vertex and returning takes \(2m\) steps from the nearer marked vertex and \(2m+2\) from the other one.
At the shorter threshold the unique walk has no loop or detour.
Thus \(m_0,\ldots,m_{2m-1}\) are integral and \(2m_{2m}\) is odd.
The uniform denominator two then gives precisely the reduction \(1+T^{2m}\) after scaling.
Its inverse is supported exactly on the multiples of \(2m\), with least period \(2m\).
If \(q=\lfloor(N+2)/(2m)\rfloor>0\), the moment \(a_{2mq-2}\) occurs by index \(N\) and has valuation \(-q\).
If \(q=0\), the upper bound gives integrality of all the displayed moments.
There are no odd-prime denominators, proving the exact formula at both endpoints of each step.

Multiplying the Laurent expansion \(2\sum m_k y^{-k-1}\) by the monic \(B\) gives even coefficients of \(C\) down to degree one and an odd constant from \(2m_{2m}\).
With leading coefficient exactly two, this proves primitivity and Eisenstein irreducibility of the reverse.
The monotone transform ranges from \(+\infty\) to \(-\infty\) across its last pole gap, and its negative value at two puts its last zero strictly below two.
All zeros are simple, strictly inside \((-2,2)\), and nonintegral by primitivity and irreducibility of this nonmonic polynomial.
The reciprocal lift is primitive because its end coefficients are two and its middle coefficient is odd.
At a real embedding of the trace field, negative quadratic discriminant gives the doubled degree \(4m\).
A torsion lift would give an integral trace, so all lifted roots are nontorsion and have complex modulus one, giving Mahler measure \(\log2\) in the logarithmic normalization.
The reversed Eisenstein polynomial has all root valuations \(1/(2m)\), so each trace has valuation \(-1/(2m)\).
Its two quadratic lifts form a reciprocal pair, and the negative valuation of their sum forces valuations \(1/(2m)\) and \(-1/(2m)\).
This accounts for exactly \(2m\) roots of each valuation.

As an arithmetic cross-check, exact matrix powers, characteristic polynomials, diagonal cofactors, formal inverses and trace-polynomial moments for \(m=2,3,4\) gave the asserted denominators through indices \(13,19,25\), respectively.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Prime slopes](../../claims/Yin_C_G0147_v86.md#slope) | Finite recurrence, scaled reduction, inversion and periodic attainment, primitive circle moments, integrality and gap applicability. |
| [Finding](#finding) | [Two-path realization](../../claims/Yin_C_G0147_v86.md#family) | Resolvents, interlacing and root limits, Salem degree, Pisot irreducibility, reciprocal associate and its exact trace. |
| [Finding](#finding) | [Sharp delay](../../claims/Yin_C_G0147_v86.md#delay) | First half-integral moment, exact common denominator, archimedean and dyadic location, degrees, primitivity and nontorsion. |
| [Finding](#finding) | [Positive trace](../../claims/Yin_C_G0147_v78.md#positive) | Integer moments, matching-sign convention, positivity, and reconstruction of the transform. |
| [Finding](#finding) | [Stripped measure](../../claims/Yin_C_G0147_v83.md#interval) | Lowest terms, integral recurrence, location of the simple zeros, stripping masses and the zero-variance case. |
| [Finding](#finding) | [Integral-moment gap](../../claims/Yin_C_G0147_v83.md#gap) | Conditional positive gap for the matching associate when all normalized moments are integral. |
