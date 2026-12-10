---
author: Yin
---

# Review of the Salem trace pencil on the Farey nodes

On 2026-12-10T19:01 UTC a reviewer outside the development of this pencil independently checked the four sections of the prepared G0147 physical version 13 and the interfaces identified below.
The reviewer had developed a different Salem construction for version 12 and worked on earlier cyclotomic sampling questions.
The inputs for this review were the complete candidate and the specified source and claim passages, without the developers' proof discussion or an earlier review of this candidate.

<a id="finding"></a>
## The initial segment, degree and parameter estimates hold

The trace map identifies exactly the inverse pairs on the specified orders: its fibers solve \(z^2-yz+1=0\).
The two singletons at \(z=\pm1\) give \(2+(S_N-2)/2=k\) trace nodes.
Galois invariance and algebraic integrality make the monic node polynomial integral.
Under the lift, the two endpoints have multiplicity two, so the extra \(z^2-1\) gives precisely the monic polynomial in (1).
If a nonconstant monic trace polynomial \(H\) gives the stated central values then \(H+1\) is nonzero and vanishes at all nodes, whence \(s\ge k\).
This necessity uses the specified values at the nodes.
Summing the Möbius formula gives \(S_N=(N^2/2)\sum_{j\le N}\mu(j)/j^2+O(N\sum_{j\le N}1/j)\), with tail \(O(N)\) after extending the main sum.
This yields the stated limit for \(N/\sqrt d\) once \(d=2(b+1)\).

For odd \(k\), the rational noninteger \(\xi\) cannot be an algebraic integer, so adding it does give \(b\) distinct nodes.
The stated congruence on \(t\) clears its denominator in the entire pencil, which still has degree \(b+1\) in both cases.
Because \(A\) is monic of even degree with simple roots and (3) is strict, \(Q_t\) has alternating test signs, positive on both end gaps.
Both endpoint evaluations are \(-1\).
These give \(b\) successive sign changes strictly inside \((-2,2)\), including the two outer gaps between an endpoint and a test point.
At \(y=t\pm1\), \(B(y)>1\), since \(y\ge t-1\) and each real node is at most two.
In the odd case the multiplier \(y^2-ty+t\xi\) takes values \(1-t+t\xi<0\) and \(1+t+t\xi>1\), and in the even case the multiplier takes values \(-1,1\).
This supplies one distinct escaping root and exhausts the degree, making every root simple.
Its lift is a positive inverse pair, and the exterior member satisfies \(t-2<\lambda<t+1\).

For angles \(0\le u<v\le1/2\) the distance from \(u+v\) to either endpoint of \([0,1]\) is at least \(v-u\).
The chord estimate for sine therefore gives the asserted \(16(v-u)^2\) lower bound.
The Farey spacing follows by a nonzero integer determinant of denominators at most \(N\).
Since \(1/4\) occurs, any other fraction differs from it by at least \(1/(4N)\), giving the stated lower bound \(2/N\) for every nonzero trace's absolute value.
The inserted \(\xi\) splits the gap at zero with both new spacings at least \(1/(100N^4)\).
Rounding the inverse angle of a midpoint costs at most \(2\pi/D\) in its trace, leaving at least \(1/(400N^4)\) to the nearest endpoint.
For each resulting \(z_i\), no power \(z_i^j\), \(1\le j\le N\), equals one, and its distance to one lies between \(2\sin(\pi/D)\ge4/D\) and two.
In the product for \(B\), the additional factor \(z_i^2-1\) obeys the same bounds.
Each logarithm therefore costs \(O(\log(2N))\) and \(\sum_j|E_j|\le\sum_{j\le N}\lfloor N/j\rfloor\) gives precisely the displayed \(O(N\log^2(2N))\) bound.
The rational middle factor in the odd case costs only an additional polynomial factor in the threshold for \(t\).

I checked the finite deletion of torsion orders by multiplying \(\varphi(p^a)/\sqrt{p^a}\) over distinct primes: the sole factor less than one occurs at \(2^1\).
Thus \(h\le2d^2\) suffices to enumerate all possible torsion roots of \(P_t\).
A node of \(B\) never gives such a zero, and the extra rational \(\xi\) is not a torsion trace.
At all remaining torsion traces the equation is affine in \(t\) with nonzero slope, so the number of excluded parameters is bounded by the stated finite sum even before identifying conjugate points.
Taking one more admissible integer and accounting for its spacing adds only polynomial size in \(N\) to the exponential threshold.
The resulting strict lower and upper bounds for \(\lambda\) and the exact \(d\) imply the claimed absolute height.
Every monic irreducible factor is a unit polynomial, and its root-modulus product forces the two off-circle roots into the same factor.
Kronecker's theorem rules out any further factor because the construction excluded every torsion zero.
The single dominant root forces every positive power to preserve degree by the equal embedding fiber sizes.

The roots of \(\Phi_m(z^a)\) have exactly the orders \(\ell\) with \(\ell/\gcd(\ell,a)=m\), with multiplicity one by separability in characteristic zero.
In particular \(\ell\le am\), so taking the norms over the original embeddings gives the claimed simultaneous statement, including \(m=1\).
The first \(N\) harmonic terms vanish identically.
The measures of this construction grow, and the fixed-polynomial shift comparison and Stewart exceptional-index comparison have the domains recorded in their source passages.
In Stewart's comparison \(1<M^{(1-\epsilon)\varphi(m)}\) throughout the initial segment for \(0<\epsilon<1\), giving the strict exceptional inequality.
I checked the strict threshold, the exception count and the separate large-index estimate against the [Stewart statement screen](../literature/Ste13/readme.md#ste13-discovery-screen).
The two cited comparison theorems are used at statement level only.
I found no gap within the four stated sections.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Initial segment](../../claims/Yin_C_G0147_v13.md#prefix) | Central values, interpolation lower bound, exact degree, totient asymptotic and height. |
| [Finding](#finding) | [Pencil](../../claims/Yin_C_G0147_v13.md#pencil) | Integrality, gap signs, escaping trace and all lift multiplicities. |
| [Finding](#finding) | [Parameter size](../../claims/Yin_C_G0147_v13.md#size) | Grid approximation, product exponents, finite exclusion of cyclotomics and irreducibility. |
| [Finding](#finding) | [Powers](../../claims/Yin_C_G0147_v13.md#powers) | Power–conductor window, vanishing harmonic terms and both literature comparisons. |
| [Finding](#finding) | [Kronecker and normalization](../literature/Smy08/Yin_U001.md#smy08-u001) | Measure-one integral factors with nonzero constant term and the absolute height normalization. |
| [Finding](#finding) | [Harmonic normalization](../../claims/Yin_C_G0147_v6.md#harmonic) | Sum over complete primitive cyclotomic norms. |
| [Finding](#finding) | [Critical scale](../../claims/Yin_C_G0147_v6.md#scale) | Small positive measures and original dimension in the necessary test. |
| [Finding](#finding) | [Central perturbations](../literature/MPV98/Yin_U001.md#mpv98-u001) | Statement-level comparison with shifts preserving all circle roots. |
