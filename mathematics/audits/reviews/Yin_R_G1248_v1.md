---
author: Yin
---

# Review of the real level count and the height gap for two ordered trace blocks

On 2026-12-10T18:16 UTC a reviewer outside the development of this proof independently examined all four sections of G0910 physical version 11.
The reviewer compared the prepared candidate with the registered mathematical text and found the four sections identical.
The review used those sections, the three established external statements listed below and separate derivations of the bounds.
No development dialogue, author explanations or earlier findings about this argument were supplied or consulted.

<a id="finding"></a>
## The level count, effective full-orbit bound, density limit and unit example hold

The Möbius transformation is increasing from \((0,\infty)\) onto \((-2,2)\), and it transfers the original point at infinity to \(t=-1\).
In the transformed finite support the logarithmic derivative has residue equal to the signed order at each distinct point.
It is nonzero for a nonconstant rational function and its common-denominator numerator has degree at most \(l+T+C-1\).
Between consecutive nonpositive real support points of the same sign, its limits from inside that interval have opposite signs.
These \(l-1-V\) forced zeros lie in disjoint intervals away from the positive axis, leaving at most \(T+C+V\) positive critical points when \(l\ge1\).
For an empty nonpositive list the numerator degree alone suffices.
On each sign-compatible component a list of \(k\ge1\) roots of the same nonzero level requires at least \(k-1\) such critical points by Rolle's theorem for \(\log|R|\).
The components are disjoint, their number is at most \(T+1\), and a zero or pole itself cannot solve the level equation.
This also covers \(A=0\), endpoints of the trace interval and arbitrarily large individual orders.

For a Salem number, inversion pairs the conjugates with the same trace, each fiber having size two because the only solutions of \(z+z^{-1}=x\) are an inverse pair.
At any positive power the compact conjugates still give traces strictly between \(-2\) and \(2\), since an endpoint would require a root of unity.
The exterior trace thus has singleton fiber in the original degree-\(g\) trace field under \(C_n\).
Every embedding of the image field has the same number of extensions, so all \(g\) powered traces are distinct.
Rational coefficients, a rational target value and regularity at the exterior trace propagate the equality and nonvanishing denominator to every image.
The real level count bounds \(g-1\), while the nonzero integral norm of the original exterior trace minus two is at least one and at most \(4^{g-1}(x-2)\).
Using \(x=2\cosh(\log\lambda)\) therefore gives the stated bound for the original number at every testing power.

For a left center \(a\le-2\), the maximum distance from the disk at \(x\) is at most \(x-a+\epsilon\), below the minimum \(x'-a-\epsilon\) at the other disk when \(2\epsilon<x'-x\).
The inequalities reverse for a right center \(b\ge2\).
Because at least one order is positive, all regular nonzero level values are strictly ordered in modulus across the two disks, even with factors on only one side.
For the \(z\)-disks of radius \(2/3\) around \(\pm1\), one has \(|z|>1/3\), and the two squared-difference identities give image radii less than \(4/3\) around \(\pm2\).
Thus at least one open \(z\)-disk misses the entire conjugate orbit.
The tent vanishes also on its boundary, has Lipschitz constant one and is supported within radius \(5/3\) about the origin.
The chord at angle \(t\) from the center has length at most \(|t|\), which gives Haar mean at least \(\rho^2/(2\pi)\) for \(\rho=2/3\).
Pritsker's theorem for the simple primitive minimum in its actual degree gives the factor \(2(1+\rho)+1=13/3\), hence the squared threshold \((2/(39\pi))^2>0.000266\).
At \(D=50{,}000\), \(\log D/D<0.000217\), and this ratio decreases thereafter.
Below that cutoff, Voutier yields \(h(\beta)>2/(50{,}000\cdot12^3)>1/50{,}000{,}000\) for all \(D\ge2\), with the rational case covered by \(\log2\).
For the powered orbit \(h(\alpha^k)=k\mu/d\) uses the original minimum degree \(d\), while the discrepancy estimate as applied uses \(\deg(\alpha^k)\).
The fixed \(v\) therefore bounds the original degree directly, and Voutier in that degree bounds the positive logarithmic measure away from zero.

In dimension one nontorsion points avoid every proper algebraic subgroup, so the sequence in the density assertion is strict for Bilu's theorem.
Pushing its orbit probabilities forward by the continuous folding map is legitimate for weak convergence because composition with each bounded continuous test remains bounded and continuous on \(\mathbb C^\times\).
The folded Haar probability is supported on \([-2,2]\) and has no atoms, including at the endpoints.
Each retained subprobability is dominated by the corresponding folded orbit probability, giving uniform tightness and domination of any limit by the arcsine probability.
If a purported limit of positive mass had two different support points, separated open disks about them would both have positive mass along the same tail by the open-set inequality.
Their simultaneous occupancy contradicts the ordered-distance calculation for each individual varying function.
A measure dominated by the arcsine probability and supported on at most one point has mass zero.
Tight convergence preserves total mass, so the stated proportion tends to zero with no compactness assumption on the functions.
Failure of a positive gap at prescribed proportion would produce just such a sequence, and for a union of \(k\) levels at least one has proportion at least the original proportion divided by \(k\).

The displayed family is monic and reciprocal of degree \(2N\) with constant one, and neither \(1\) nor \(-1\) is a zero.
The rational substitution and its inverse identify the field of each root with that of a root of \(t^{2N}-2\), irreducible by Eisenstein at two.
This proves irreducibility, the unit property and the regular modulus-one equation at every folded root.
The squared modulus is strictly increasing in \(\cos\theta\) for \(r>1\), so exactly the positive root with \(t=r\) attains the largest modulus.
For each positive power its image has a singleton conjugate fiber, which forces the same degree \(2N\) for every conjugate's power by equality of embedding multiplicities.
Writing \(u=2N/6\), the count with \(\cos\theta\ge1/2\) is \(1+2\lfloor u\rfloor\ge u\), including \(N=1\) and the boundary angles.
For each such angle \(6r\cos\theta\ge3r\ge1+r^2\), which is exactly the condition for \(|z|^2\ge2\).
This gives at least one sixth of the roots contributing \((\log2)/2\) each to the logarithmic Mahler measure and verifies the height bound \((\log2)/12\).
The external theorems were checked at their accepted statement and applicability scopes.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Real level count](../../claims/Yin_C_G0910_v11.md#real-count) | Endpoints, signed orders, nonreal support, Rolle count, powered Salem traces and the original norm. |
| [Finding](#finding) | [Ordered supports](../../claims/Yin_C_G0910_v11.md#ordered) | Two-disk separation, explicit tent and numerical constants, degree split and height transfer to powers. |
| [Finding](#finding) | [Moving levels](../../claims/Yin_C_G0910_v11.md#density) | Strictness, folded weak convergence, tight subprobabilities, vanishing proportions and fixed finite unions. |
| [Finding](#finding) | [Genuine unit family](../../claims/Yin_C_G0910_v11.md#units) | Field equality, irreducibility, exact modulus relation, all-power degree and count of expanding roots. |
| [Finding](#finding) | [Pritsker's finite degree estimate](../literature/Pri11/Yin_U001.md#pri11-u001) | Simple primitive polynomial, \(D\ge55\), absolute support radius, Lipschitz constant and degree-normalized Mahler measure. |
| [Finding](#finding) | [Voutier's height estimate](../literature/Vou96/Yin_U001.md#height) | Corollary 2 for nontorsion numbers in their actual degree, including the bounded-degree measure consequence. |
| [Finding](#finding) | [Bilu's strict orbit theorem](../literature/Bil97/Yin_U001.md#strict-small-points-and-orbit-measures) | One-dimensional strict sequence, height tending to zero and weak convergence on the complex torus. |
