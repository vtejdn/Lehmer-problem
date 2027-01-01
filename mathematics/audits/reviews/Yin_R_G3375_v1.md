---
author: Yin
---

# Area bounds for integral inverse branches of one rational map

## Finding

At 2027-01-01T16:36 UTC I found no mathematical gap in the complete working [C1032 v5](../../claims/Yin_C_G1032_v5.md#statement) for Sheng Yin.
The SHA-256 of the entire reviewed file was `E190FF19EDFD41C9E6F3C2672F122569D1CBC0AD57E593A85A451362CB4E6827`.
I checked both general inequalities, their specialization to the two powered orbits and the strict-record application.
These are necessary conditions for branches on the same map.
The argument supplies no construction of such a map from a polynomial and gives no Task verdict.

I acted as a separate agent in a fresh context and took no part in developing the proof.
I formed my initial findings from the candidate and the cited mathematical passages with assessment histories withheld.
The dependency bodies themselves included source notes and references to prior coverage.
Only after forming those findings did I consult the fixed input decisions and compare the relevant portions of R3357, R3360, R1086 and R1890.
I used no development dialogue, author defense or prior verdict to establish a step.

### Source coordinates and integrality

The fraction field in (1) contains \(K\), and a nonconstant germ cannot make the denominator of a fractional linear change vanish identically.
Applying the inverse change proves invariance, including for a Laurent germ at infinity.
Every auxiliary point in either fiber is algebraic, so a finite extension \(L/K\) suffices.
The original fraction field embeds in the enlarged one, and each embedding of \(K\) has exactly \([L:K]\) extensions, preserving both logarithmic means with the pulled-back domains.

In a local parameter at \(z_i\) the inverse has a simple first term by regularity.
Sending \(z_i,q\) to \(0,\infty\) leaves exactly a scalar, fixed by making that first term \(X\).
The resulting \(g\) has order one.
For a pole \(q\) one has \(\deg U=n>\deg V\), and for a zero \(q\) one has \(\deg V=n>\deg U\).
This handles arbitrary pole multiplicity.
After clearing local denominators the leading coefficient \(A\) is respectively \(c\) or \(cX\) with \(c\ne0\).
Multiplication by \(A^{n-1}\) makes the equation monic in \(Y=Ag\), with the old coefficient of \(g^k\) multiplied by \(A^{n-1-k}\) for \(k<n\).

The recurrence propagates a common denominator \(D\) for \(1,Y,\ldots,Y^{n-1}\) to every power.
If \(D\) starts with \(dX^h\), the coefficient at \(X^h\) in \(DY^m\) is \(dY(0)^m\).
Its integrality for every \(m\) forces \(Y(0)\) integral, including the trivial zero case.
The binomial expansion gives \(D(Y-Y(0))^m\in X^m\mathcal O[[X]]\), so the same \(D\) works for the next tail.
This verifies the induction from C1032 v1 and the lower bound \(-v(c)\) for all coefficient valuations of \(g\), even when \(A=cX\).

Discreteness gives the minimum at a nonzero coefficient \(b\).
For \(t=\operatorname{ord}_X\overline{g/b}>0\), evaluating any nonzero reduced polynomial of initial degree \(k\) gives order \(kt\).
Joint scaling leaves at least one such polynomial, and the equation forces the other evaluation nonzero too.
The orders differ by one, so \(t=1\).
Thus the linear coefficient \(1/b\) is a unit and the minimum valuation is zero.
This proves (6) at every finite place without assuming good reduction or distinct reduced points.

### Two marked zeros

The divisors of \(T_{ij}\) and \(T_{ji}\) cancel.
Any one pole \(q\) works simultaneously for the two changes, even for \(n=2\) or a pole at the original infinity.
Its coordinate \(u=T_{ij}(q)\) is finite and nonzero.
The change \(t\mapsto t/(1-t/u)\) fixes the derivative at zero and adds \(1/u\) to the quadratic coefficient since the input begins with \(X\).
Both quadratic coefficients are integral by (6).
Using the same pole in the opposite order and multiplying gives \(1/C_{ij}\in\mathcal O_L\cap K=\mathcal O_K\).

One may choose \(T\) over \(K\) since \(z_j\) is rational.
The leading terms on the two sheets normalize \((T-b_i)/c_i\) and \(c/(T-b_i)\) respectively.
Their product is \(c/c_i\), and an affine change after \(T\) scales \(c\) and \(c_i\) equally.
This checks the direction, nonvanishing and coordinate independence of (8).

### Signed area and continuation

For \(0<v<r\) and a finite \(z\) off \(\Gamma\), the holomorphic function \(X(g_0(X)-z)\) takes the nonzero value \(a\) at zero.
After removing its zeros in the subdisk, one obtains a factor with a holomorphic logarithm on a slightly larger disk.
Counting changes of argument thus gives the number of zeros with multiplicity minus one for \(g_0-z\).
Injectivity makes every preimage simple and allows at most one.
The winding number is therefore nonpositive everywhere off the curve and equals \(-1\) on every indicated holomorphic image.

The curve is smooth and has area zero.
For an enclosing disk of radius \(M\) the translated kernel has absolute area integral at most \(\int_{|u|<2M}|u|^{-1}\,dA(u)=4\pi M\), uniformly along the curve.
Finite length permits Fubini.
For \(w\ne0\) the angular means of \(1/(w-z)\) are \(1/w\) inside radius \(|w|\) and zero outside by geometric expansion.
The exceptional radius is null, so the area integral is \(\pi|w|^2/w=\pi\bar w\), also valid at zero by symmetry.
This gives the signed factor \(1/(2\mathrm i)\) in the contour integral.

On this interior circle the Laurent series and its derivative converge absolutely and uniformly.
Fourier orthogonality leaves weight \(-1\) for the pole and \(j\) for mode \(j>0\), with the constant term absent.
For a holomorphic sheet the integral of the squared derivative over the subdisk gives weight \(\pi jv^{2j}\) for the squared coefficient by radial integration.
Disjointness bounds the sum of those areas by the negative signed integral.
Multiplying by \(v^2/\pi\) gives the powers \(2j+2\), and monotone convergence gives (9) up to the open radius, including an empty list.
No boundary extension at \(r\) is needed.

At each regular value there are \(n\) distinct local sections over one sufficiently small neighborhood, exhausting each nearby fiber by degree.
Simple connectivity splits the covering, and applying \(R^\sigma\) to any coincidence forces equal parameters.
Uniqueness of continuation back to zero separates the labels.
The coordinate pole \(z_j^\sigma\) occurs only at parameter zero on sheet \(j\).
If the disk parametrization has derivative \(\lambda\), the pole coefficient becomes \(\sigma(c)/\lambda\) and the other linear coefficients become \(\lambda\sigma(c_i)\).
This gives \(\sum_{i\ne j}|\sigma(c_i/c)|^2\le r_\sigma^{-4}\).
For \(s\ge2\) the arithmetic and geometric mean comparison followed by the uniform mean over embeddings removes each logarithm of a nonzero integral ratio since its mean is the log absolute norm divided by the field degree.
That quantity is nonnegative, giving (2) also for \(s=2\), while \(s=1\) has zero left side.

### The single branch

With a pole as second point, \(g/X\) is a unit with constant coefficient one over the enlarged integer ring.
Its reciprocal yields integral coefficients of \(1/g\), whose only pole on the disk is at zero by injectivity.
If \(a_2,\ldots,a_{2n-1}\) all vanished, the remaining error would have order at least \(2n\) after substituting \(X=R_0(T)\), where \(g(R_0(T))=T\).
The multiplier \(TUV\) has order two since \(U\) has a simple zero and \(V(0)\ne0\).
The numerator \(UV-T(V^2+a_0UV+a_1U^2)\) would thus have order at least \(2n+2\) and degree at most \(2n+1\).
Its vanishing would express \(T\) as \(R_0/(1+a_0R_0+a_1R_0^2)\), contradicting a generic fiber of size \(n\ge2\).

Consequently one index \(j\) in the indicated range works before taking any embedding, including the range \(2,3\) for degree two.
The pole coefficient is one at every embedding.
Keeping the term of degree \(j\) in (9) gives \(j|\sigma(a_j)|^2\rho_\sigma^{2j+2}\le1\).
The nonzero integer norm gives (3) after taking logs and averaging, so all radii equal to one are impossible even for one marked branch.

### Powered orbits and uniformity

I checked the Haar probability convention against Den09 v1, Section 1, and the centered Jensen calculation against Hay59, TIFR electronic edition, printed pages 3–4.
Deleting powers of \(X\) leaves the circle modulus unchanged.
For the remaining polynomial the center logarithm is \(\log|b|+\sum\log|z_i|\), and the interior zeros add \(-\log|z_i|\) each with multiplicity.
Boundary singularities are integrable with zero correction.
This gives the total natural logarithm including the leading coefficient.
For monic \(P\) of positive measure this yields \(B>0\) and \(E\le\mu^2\) by nonnegativity of the positive parts.

For each positive integer \(N\) the powered products have rational coefficients by symmetry.
Embedding extensions preserve local multiplicities, so the permitted set works for every conjugate map even with collisions and arbitrary ramification over infinity.
Each allowed finite value is \(1/\beta\) with \(\beta^N=x^l\) and \(|\beta|\le e^{4B/N}\).
Thus equality at the boundary still permits the open disk of radius \(e^{-4B/N}\).
It gives \(16B/N\) in (2) and \(4B/N\ge\log j/(2j+2)\) in (3).
The derivative of the last quotient has the sign of the decreasing function \(1+1/j-\log j\), so a minimum lies at an endpoint.
At two the quotient is \(\log 2/6\), above \(\log(2n)/(8n)\) since the latter decreases from \(\log 2/8\) for \(n\ge2\).
At \(2n-1\) use \((2n-1)^2\ge2n\) and denominator \(4n\).
This gives \(B\ge N\log(2n)/(32n)\), hence \(\log(2n)\le64dB\) for \(n=Nd+1\) since \(n/N\le2d\).

Inversion of the exterior of \(H\) gives a domain star-shaped about zero and excluding every allowed finite value.
Dim19 v1, Section 3, pages 12–13 identifies the capacity with the inverse mapping radius at infinity for this simply connected exterior.
For the exterior map \(F(w)=Aw+O(1)\) from the exterior unit disk with \(A>0\), this means \(A=\operatorname{cap}H\).
Indeed \(1/F(1/X)\) has derivative \(1/A\) at zero.
Only this convention is needed from Dim19.

I checked (SC1) and (SC2) of C855 v2 on the actual common unit disk.
After rotation the Joukowski map is injective on the exterior since its two inverse roots have product one.
Removing the radial slit to \(e^v\) extends the omitted interval \([-2,2]\) to \([-2,e^v+e^{-v}]\).
Its leading coefficient is one, and scaling the interval of length four gives capacity \((2+e^v+e^{-v})/4=\cosh^2(v/2)\).
For each hull the Green function is the logarithm of the modulus of its inverse exterior map.
It tends to zero at the boundary since the image of \(\{|w|\ge1+\epsilon\}\) including infinity is compact in the exterior for every \(\epsilon>0\).
The difference \(g_0-g_\nu\) is nonnegative by boundary comparison with the disk and removability at infinity.
Every boundary point of the union belongs to at least one individual boundary, so \(\sum_\nu(g_0-g_\nu)-(g_0-g)\) has nonnegative boundary values.
Its logarithmic singularities cancel, and evaluating the minimum principle at infinity gives the upper bound on the logarithm of the union capacity.

For \(u=\log\max(1,|x|)\) the \(N\) segments of exponent \(l\) cost at most \(2N\log\cosh(lu/(2N))\le l^2u^2/(4N)\) by integration of \(\tanh t\le t\) on the positive half-line.
Inner or boundary endpoints cost zero, and repeats or nested slits only overcount.
Summing gives \(5E/N\) and hence \(20E/N\) in (2).
Both choices of domain are available for the same map, yielding the minimum in (4).
For \(s\ge3\) this forces \(\log 2\le20\mu^2/N\), proving (5).
Since \(N\ge1\), the exclusion below \(\sqrt{\log 2/20}\) is uniform in \(N,n,K\).

For C933 v35 the ceiling \(\log 2\) bounds degree-\(k\) coefficients by \(2\binom{k}{i}\) at index \(i\) from the leading term, proving attainment at bounded degree.
Strict decreases below that ceiling force full degree, unit leading coefficient up to sign and no removable zero root.
The nonzero constant coefficient has modulus less than two, and a proper factorization would have a positive-measure factor of smaller degree by additivity and nonnegativity.
These facts suffice for the asserted eventual polynomial hypotheses.
They impose no branch existence on a shrinking sequence.

### Source limits

The cited local source units agree with the passages used, including the prime ideal exponent convention of BGH21 v5, Section 2, page 4.
I checked the source statements and their use here, with no full audit of the external proofs or of unrelated conclusions in the input Claims.
The empty-list case of (9) is the classical area theorem for univalent functions after inversion and scaling.
The candidate proves the estimate directly, including the extra disjoint images.
A precise reference for attribution of that classical case remains to be verified outside the supplied citations.
This attribution question does not affect the mathematical finding.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Context](../../claims/Yin_C_G1032_v5.md#origin) | I checked how the two tests relate to the stated branch selection question. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G1032_v5.md#statement) | I checked (1) through (3), the domain hypotheses and the quantifiers on embeddings and indices. |
| [Finding](#finding) | [Powered orbits](../../claims/Yin_C_G1032_v5.md#powers) | I checked (4) and (5), the degree specialization, the uniform conclusion and the scope of the record application. |
| [Finding](#finding) | [Normalization](../../claims/Yin_C_G1032_v5.md#normalization) | I checked both types of second point, field extension, the monic recurrence and reduction in (6). |
| [Finding](#finding) | [Pairs](../../claims/Yin_C_G1032_v5.md#pair) | I checked the common pole, quadratic coefficients, descent and ratio in (7) and (8). |
| [Finding](#finding) | [Area](../../claims/Yin_C_G1032_v5.md#area) | I checked winding, area integration, summation and the limit in (9). |
| [Finding](#finding) | [Counting](../../claims/Yin_C_G1032_v5.md#count) | I checked continuation, disjointness, scaling and the norm bound on each mean logarithm. |
| [Finding](#finding) | [Single branch](../../claims/Yin_C_G1032_v5.md#single) | I checked inversion, the nonzero higher coefficient and its simultaneous use at all embeddings. |
| [Finding](#finding) | [Uniform domains](../../claims/Yin_C_G1032_v5.md#slits) | I checked conjugation, the disk and slit bounds, endpoint constants and the limitation to simultaneous branches. |
| [Finding](#finding) | [C1032 v1 denominator](../../claims/Yin_C_G1032_v1.md#characters) | I checked the fixed denominator induction for the successive tails at a finite place. |
| [Finding](#finding) | [C1032 v1 capacity](../../claims/Yin_C_G1032_v1.md#capacity) | I compared the exterior coefficient convention and the common disk estimate. |
| [Finding](#finding) | [C1032 v1 source limits](../../claims/Yin_C_G1032_v1.md#limits) | I checked the restricted source scope of the capacity identity. |
| [Finding](#finding) | [C855 v2](../../claims/Yin_C_G0855_v2.md#argument) | I checked (SC1) and (SC2) for the common disk, including repeated and degenerate slits. |
| [Finding](#finding) | [C933 v35](../../claims/Yin_C_G0933_v35.md#records) | I checked attainment and the monic irreducible unit conclusion for shrinking strict records in (9). |
| [Finding](#finding) | [Den09 normalization](../literature/Den09/Yin_U001.md#mahler-measure) | I checked Haar probability and the natural logarithm in arXiv v1, Section 1. |
| [Finding](#finding) | [Den09 root formula](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the local Jensen deduction including the leading coefficient and multiplicities. |
| [Finding](#finding) | [Hay59](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the centered formula (1.2) and the circle-zero qualification on printed pages 3 and 4. |
| [Finding](#finding) | [BGH21](../literature/BGH21/Yin_U001.md#normalization) | I checked the v5 prime ideal exponent convention used to test integrality. |
| [Finding](#finding) | [Dim19](../../literature/pdf/Dim19.pdf#page=12) | I checked the v1 capacity convention on pages 12 and 13 within the cited range through page 15. |
| [Finding](#finding) | [R3357](Yin_R_G3357_v1.md#finding) | I compared the denominator induction and the stated scope for the capacity convention. |
| [Finding](#finding) | [R3360](Yin_R_G3360_v1.md#finding) | I compared the tail argument and the direction of the exterior normalization. |
| [Finding](#finding) | [R1086](Yin_R_G1086_v1.md#raw-p2-whole) | I compared the common disk and boundary argument for (SC1) and (SC2). |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | I compared the strict minimum argument up to irreducibility. |
