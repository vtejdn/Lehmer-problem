---
author: Yin
---

# Independent review of finite pole costs and the area of Frobenius logarithmic derivatives

<a id="finding"></a>
## Finding on the fourth differential and the window equivalence

At 2026-12-12T14:06 UTC I found all four assertions and the supporting estimates (1)–(9) of [Yin C G0925 v1](../../claims/Yin_C_G0925_v1.md#test) valid within the stated hypotheses.
I reviewed the entire working candidate with SHA256 `BDE83832FB99F05C73454D2B80A877A4B3157AC810487535B7284448612916B7`.
I was the independent reviewing agent for Yin and took no part in developing the proof.
I received the fixed input, the review assignment and the intended [Phase 1 use](../../strategies/Yin_S_G0011.md#staged-roadmap).
I checked the arguments and mathematical inputs directly, with no earlier findings on this candidate, proposer discussion or author defenses.
I then compared the relevant findings on the cited dependencies at their original scopes.

The test detects every denominator prime, permits exact removal of the appended cyclotomic product and has absolute upper and lower bounds on the displayed Salem family.
On integral minima of bounded total logarithmic measure it gives an equivalent formulation of the window bound.
The finite pole sum itself vanishes on these integral inputs.
The positive Frobenius resultant floor is a separate comparison in (3).
The proof establishes neither a comparison inequality coupling these two costs in general nor a uniform upper bound on a full window.
This finding assesses the explicit case only and makes no decision on the strategy or on completion of G0001.

### Divisors, normalization and the two arithmetic controls

Differentiating the quotient in the logarithm cancels the factor \(p\) against the prefactor in both terms.
If \(a\ne0\) is a zero or pole of \(R\) of signed order \(k\), the logarithmic derivative \(\mathcal L R\) has residue \(ka\).
At \(b^p=a\) the second term with its minus sign has residue \(-ka/(p b^{p-1})=-kb/p\).
All roots of \(U\) are nonzero and simple in characteristic zero.
If a root \(a\) and \(a^p\) were both roots, an automorphism of the splitting field carrying \(a\) to \(a^p\) would give \(a^{p^h-1}=1\) for its finite order \(h\).
This also excludes coincidences over the algebraic closure of each local field, since the two polynomials are coprime over \(\mathbb Q\).
The full pullback is simple and nontorsion.
All cancellations involving torsion stay on the unit circle at every place.
There is no pole at zero.

Squaring doubles every surviving pole order, and raising the absolute coefficient to \(2/4\) gives \(|F_p|\).
Even a multiple divisor of \(R\) gives at most a simple logarithmic pole, whose absolute value is locally area integrable, including at the boundary.
For \(|a|_\ell<1\), put \(x=-\log|a|_\ell\).
The contribution of \(a\) and its \(p\) preimages to \(J_{\ell,p}\) is \((2x+2p(x/p))/4=x\), also when \(\ell=p\).
The analogous archimedean sum is \(m(U)\) because \(U(0)=1\).
Over a finite place the factors \(1-z/a\) have maximum coefficient norms \(\max(1,|a|_\ell^{-1})\).
Dividing each factor by a coefficient of maximal norm gives nonzero reductions with nonzero product.
Thus (2) is exact and equals
\[
  \max_{j:\,u_j\ne0}\{ -v_\ell(u_j)\}\log\ell,\qquad U=\sum_j u_j z^j .
\]
The maximum is nonnegative by the constant term and equals the exponent of \(\ell\) in the least common denominator.
It vanishes outside a finite set, so summing (2) gives the logarithm of that denominator.

At a place of vanishing cost every polynomial being inverted has integral coefficients and unit constant term.
The difference defining \(F_p\) thus has integral Taylor coefficients even for \(\ell=p\).
The identity \(d\log(1-z)=-dz/(1-z)\) gives precisely the claimed fourth tensor in the module over \(\mathbb Z_{(\ell)}[[z]]\).
Conversely an integral Taylor series for \(F_p^2\) would converge at any pole of norm less than one in a finite extension containing it.
Multiplication by the reduced denominator there would give zero equal to a nonzero numerator.
These checks concern the stated formal module and the affine coefficient of the differential.

The [one-prime inputs](../../claims/Yin_C_G0910_v6.md#range) are reciprocal monic irreducibles with an exterior root, so no root can be torsion.
Their trace polynomial has a genuinely nonintegral constant term at \(q\), which an integral lift would preclude by the triangular coefficient change, as checked in [R1241](Yin_R_G1241_v1.md#finding).
Thus each summand before averaging pays at least \(\log q\), even if \(q\) is omitted from \(\mathcal P\).
In the [integer controls](../../claims/Yin_C_G0147_v125.md#tests) the extra factors are exactly a monic cyclotomic product for either sign.
Multiplication by \(T\) on the quotient group has inverse multiplication by \(1/T\), independently at each prime.
This preserves the set of entire cost tuples, hence the infimum.
Only the factorization of these controls is used.
Their trace and resultant tests impose no restriction on the corrections here.

### Salem minima and the two degree estimates

For \(G=z-3\) the reciprocal is \(1-3z\).
The winding count uses only the circle argument of [G0147 v140](../../claims/Yin_C_G0147_v140.md#roots), independently of its later restrictions on the delays.
The numerator has \(n\) zeros inside and the denominator one, with equal moduli on the circle.
A continuous lift of the argument gains \(2\pi(n-1)\), so it reaches at least \(n-1\) distinct levels over \(-1\) on a half-open circuit.
The values \(U_n(3)=-8\) and \(U_n(4)=4^n-11>0\) give the exterior root.
Its inverse and the circle roots exhaust \(n+1\) positions and are simple.

For a torsion zero the algebraic integer \(\xi^n+\xi\) has absolute norm less than one by the bound \(2/3\) at each embedding.
Its vanishing gives \(\xi^{n-1}=\xi^{n+1}=-1\), hence \(\xi^2=1\), impossible since \(n-1\) is even.
Every monic irreducible factor has unit constant term up to sign, so the factor of \(\beta\) must also contain the only interior root.
Kronecker's theorem excludes all remaining factors.
This proves irreducibility for every allowed \(n\), including \(n=3\), and gives \(m(U_n)=\log\beta\in(\log3,\log4)\).
For every positive exponent the stabilizers of \(\beta\) and its power in the splitting field agree by uniqueness of the conjugate of modulus \(\beta\).
The powered degree is therefore \(d\).

The product \(\prod_a U_n(a^p)\) over the roots is exactly the resultant in (3).
The [Frobenius bound](../../claims/Yin_C_G0911_v1.md#digits) applies with exponent \(a=1\) in that source.
Directly, \(U_n(z^p)-U_n(z)^p\) is divisible coefficientwise by \(p\), so the nonzero product is divisible by \(p^d\) by taking the norm at \(\beta\).
The length \(1+3+3+1=8\) gives an upper bound \(8^d\exp(pd\,m(U_n))\) for its modulus.
Division of the logarithm by \(d\) gives both stated endpoints, with the upper endpoint allowed to grow with \(p\).

On \(3/8\le r\le7/16\) the only interior pole is at \(b=\beta^{-1}\in(1/4,1/3)\), since \(b^{1/p}\ge\sqrt b>1/2\).
The residue formula gives \(r\int |F_p(re^{it})|\,d\nu(t)\ge b\) for every correction.
Using \(dA=2r\,dr\,d\nu\) gives at least \(2b(7/16-3/8)>1/32\).
This estimate survives both averaging and taking the infimum.

### Uniform area for the Salem family

On the annulus \(1/2\le r<1\) one may take \(C=4\), since
\[
  |\mathcal L B|\le r/(3-r)+3r/(3r-1)\le 1/2+3.
\]
Integrating the real part along a radius in \(\log r\) gives \(|B|\le r^{-C}\).
Factoring \(U_n=(1-3z)(1+z^n B)\) gives the displayed difference estimate and angular speed \(n+\operatorname{Re}\mathcal L B\).
For \(s=n-C>n/2\), the modulus \(\rho\) of \(z^n B\) is at most \(r^s\).
Write \(\delta\in[0,\pi]\) for angular distance to the negative real ray.
The distance from \(-1\) to the point is at least \(1-r^s\) and at least \(\delta/\pi\), by minimizing over all \(\rho\ge0\).
It is therefore at least \((1-r^s+\delta)/(1+\pi)\).
The angle increases through \(n-1\) turns with inverse speed at most \(1/s\).
Integrating the reciprocal distance over a turn gives \(O(1+|\log(1-r^s)|)\), yielding exactly the asserted angular bound.
The radial integral is bounded by an absolute multiple of
\[
  \frac ns\int_0^1 u^{1/s}(1+|\log(1-u)|)\,du\le4 .
\]
The term \(\mathcal L(1-3z)\) is bounded on this annulus.

On \(|z|=2/3\), \(1-\beta z\) is bounded away from zero and \(\beta-3=(3\beta-1)/\beta^n\to0\).
Thus \(U_n/(1-\beta z)\) tends uniformly to one there.
The quotient is a polynomial, so the maximum principle and then the Cauchy estimate give a uniform lower modulus and bounded derivative on \(|z|\le1/2\) for large \(n\).
The remaining logarithmic derivative is \(z/(z-b)\), of bounded area integral by translation.
Every exceptional fixed \(n\) has finite integral even at circle zeros.
For \(|z|\le1/8\), \(|U_n-1|\le7|z|\) and \(|U_n'|\le7\), giving \(|\mathcal L U_n|\le56|z|\) for the entire family.

In (4) the angular probability is unchanged by multiplication of the angle by \(p\), and the radial density becomes \((2/p)r^{2/p-1}\,dr\) in the image.
If \(|L(w)|\le D|w|\) up to radius \(r_0\in(0,1)\), the inner contribution is at most \(2D r_0^{1+2/p}/(p+2)\).
The outer contribution is at most \(r_0^{-2}\|L\|_{L^1(dA)}/p\).
Thus the triangle inequality with the trivial correction gives the absolute upper bound uniformly over all primes, and over every nonempty finite set.

### The boundary trace and signed corrections

At regular points off zero, \(2\partial_z v=F_p(R;z)/z\) and its modulus equals \(|\nabla v|\).
Write \(v_r(t)=v(re^{it})\) and let \(v_1\) denote its boundary values almost everywhere.
For \(1/2<r<3/4\), integration along rays missing the divisor gives
\[
  \|v_1-v_r\|_1
    \le\int_r^1\int |F_p(se^{it})|\,d\nu(t)\,\frac{ds}{s}
    \le 2 A_p(R).
\]
The excluded rays and radii have measure zero, and every boundary logarithm is integrable.
At regular radii the deviation from the mean is bounded in \(L^1\) by the total variation, at most \(2\pi\int |F_p(re^{it})|\,d\nu(t)\).
Averaging over the interval of length \(1/4\) and allowing twice the radial difference for centering gives (5) with constant \(4+8\pi\).
The mean of \(g\) is \(m(U)\) since all cyclotomic log means vanish.
The centered boundary expression is exactly \(f(t)-f(pt)/p\) for \(f=g-m(U)\).
The second term has norm \(\|f\|_1/p\), giving the factor \(1-1/p\ge1/2\) in (6).

Given a uniform bound \(M\) on (1), a tuple within one of the infimum has some prime with \(A_p\le M+1\) by nonnegativity.
This choice may vary with the entire input.
Writing \(TK_p=C/D\), (6) bounds the first centered infimum in [G0147 v200](../../claims/Yin_C_G0147_v200.md#window) with center \(m(U)\).
For integral \(U\) of bounded measure it also bounds the uncentered norm, and
\[
  2h(UC,D)=m(U)+\|\log|UC/D|\|_1.
\]
The [removal theorem](../../claims/Yin_C_G0147_v200.md#removal) applies with coprime nontorsion parts \(U,1\), without assuming coprime or short corrections.
It gives the required uncorrected norm, regardless of \(|\mathcal P|\).

### Area estimate for every short integer polynomial

In (8) the case of one frequency has empty sublevel set.
For a nonzero frequency \(j\), Haar invariance gives discarded shift measure \(2\arcsin(b/8)/\pi\le b/8\).
The total intersection integral is \(b^2\) by Fubini, and each intersection has measure at most \(b\).
One can therefore choose a retained shift with intersection at least \(b^2/2\).
The difference quotient kills frequency \(j\), preserves the constant exactly and has modulus below \(8x/b\) on that intersection.
Enlarging the induction constant to at least one covers \(8x/b\ge1\).
Thus \(b^{2+c_{k-1}}\le 2C_{k-1}8^{c_{k-1}}x^{c_{k-1}}\), giving the stated positive exponent.
The case \(b=0\) requires no division.
Integer length at most \(K\) bounds the number of terms by \(\lfloor K\rfloor\), and the constant coefficient stays of modulus at least one even at radius zero.
The negative logarithm has tail at most \(C_k e^{-c_k y}\) for \(y>0\), hence bounded second moment by integration against \(2y\,dy\).
The positive part is bounded by \(\log K\) throughout the closed unit disk.

For (9), at almost every center subtract all signed terms from zeros strictly within distance \(t\), retaining both lists with multiplicities.
The remainder \(h\) is harmonic on the open disk even if a zero lies on its boundary.
With normalized planar area, its first angular coefficients give
\[
  \nabla h(z)=\frac{4}{t^4}\int_{|w-z|<t} h(w)(w-z)\,dA(w)
\]
in real vector notation.
The formula follows first at smaller radii and then by absolute integrability of the logarithms.
Each removed term has absolute integral \(O(t^2)\) by scaling into a disk of radius two about the corresponding zero in scaled coordinates.
The center estimate thus charges \(O(1/t+1/|z-a|)\) per occurrence.
Integrating over centers charges \(O(t)\) per zero in \(E_t\), while the overlap for \(|u(w)|\) is at most \(t^2\).
This gives (9) with an absolute constant and allows the neighborhood to extend outside the disk.

Deleting the leading term preserves the nonzero integer constant coefficient of \(Q\).
In the enlarged boundary strip \(r\le1+1/(4N)\), so each polynomial has modulus at most \(K e^{1/4}\).
Jensen's formula gives nonnegative mean logarithm at every radius, hence bounded mean absolute logarithm there.
The enlarged area is \(O(1/N)\) and the two zero counts sum to at most \(2N\).
Both charges in (9) are bounded, including for \(N=1\).

The dyadic shells cover the rest up to the origin and harmless overlaps.
Their enlargements satisfy \(3s/4\le1-r\le9s/4\), hence have area \(O(s)\).
The perturbation is at most \(K e^{-3Ns/4}\).
Where both moduli exceed or equal \(e^{-Ns/4}\), the real logarithm difference is at most \(K e^{-Ns/2}\).
The exceptional angular measure is \(O_K(e^{-c_k Ns/4})\) by (8), and the second moment bound gives an \(O_K(e^{-c_k Ns/8})\) contribution by Cauchy–Schwarz.
These estimates apply on entire circles at the relevant radii, so restriction to the enlargement causes no loss.
The first charges sum as \(\sum_{j\ge0}O_K(e^{-c_K2^j})\).
A zero of depth \(x=1-|\alpha|>0\) occurs only for \(4x/9\le s\le4x/3\), with total charge \(O(x)\).
For each polynomial the sum of depths is bounded by the sum of \(-\log|\alpha|\) over interior zeros and thus by \(\log K\) by Jensen at one.
This accounts for repeated zeros as well.
Since \(|\nabla u|=|H'/H-Q'/Q|\) almost everywhere, induction from the constant case takes at most \(\lfloor K\rfloor-1\) steps and proves (7) independently of the degrees.

### Converse and dependency checks

For \((U,1)\) the pair height is \(\int\log^+|U|\le\|\log|U|\|_1\).
The [integer pair estimate](../../claims/Yin_C_G0147_v199.md#height) gives \(A=UB\) with both integer lengths bounded by a common \(K\).
Both orders at zero coincide, so removing that common monomial preserves the ratio and the length bounds.
By (7) the difference \(\mathcal L A-\mathcal L B\) has bounded area integral, including when there are common zeros.
For \(r_0=1/(2K)\) the nonconstant terms of either polynomial have total modulus at most \(1/2\) up to radius \(r_0\).
Each derivative is bounded there by \(K\) since \(j2^{1-j}\le1\) for \(j\ge1\).
Consequently \(|\mathcal L U(z)|\le4K|z|\) there.
The calculation for (4) now bounds the uncorrected area at every prime.
Choosing \(K_p=1/T\) simultaneously and using the zero finite cost proves the converse.

I checked the uniformity of the pair estimate through its exact relation, also covered by [R1473](Yin_R_G1473_v1.md#finding).
The common analytic denominator has value \(e^h\) at zero and the two normalized series have total squared coefficient norm at most two by boundary majorization and Parseval.
The first nonzero integer coefficient before division forces separation \(c=e^{-H}\) when \(h\le H\).
The rounded coordinate entropy estimates allow the digit bound \(M\) to be fixed before the small energy budget \(\epsilon\).
The finite sumset growth bound then permits choosing each next cutoff after the shift count bound.
A band of energy at most \(\epsilon\) controls all retained coordinates outside the enlarged shift set in aggregate.
This leaves the output entropy strictly below the input entropy.
For the resulting collision the rounding error \(c/4\) and omitted tails below \(c/2\) in each coefficient force an exact relation by separation.
Both differences are nonzero and their lengths are bounded in terms of \(H\) alone.

For the removal and window implications I checked the inputs of [R1474](Yin_R_G1474_v1.md#finding) concerning these two sections.
In the descent a common nontorsion zero after specialization gives a point on a component of codimension at least two for the coprime residuals.
The bounded character yields a primitive relation on the exponent vector, allowing restriction of both original forms with rank loss and finite branching.
At termination the residuals have bounded lengths and no common nontorsion zero.
Multiplicity differences therefore recover the prescribed coprime nontorsion parts exactly.
After normalization, the bounded signed binomial description of each entire torsion divisor applies because integer length bounds support.
It includes multiplicities by intersecting the zero conditions for successive Euler derivatives and using inclusion–exclusion.
The map \(z\mapsto\omega z^k\) for \(k\ge1\) and \(|\omega|=1\) preserves Haar probability, so every binomial contributes the same finite log norm.
This justifies removal with constants depending only on the height bound.

For \(G=U_{[2]}\) the full square list retains even degree and reciprocity even when entries coincide.
Coprimality with \(U\) follows from irreducibility and \(m(G)=2m(U)>m(U)\).
The identity \(U(z)U(-z)=G(z^2)\) controls \(\|\log|G|\|_1\).
Both corrected logarithms have mean \(m(U)\), so bounded deviation from a chosen constant bounds that constant on the family.
Removal applies also to the pair \(G,U\).
After the common half-degree phase is removed, \(|U^2+G^2|=|U|^2+|G|^2\) on the circle, giving the comparison with \(h(U,G)\) to within \((\log 2)/2\).
In particular bounded \(L_U\) bounds the uncorrected pair height and hence the second infimum by the height identity.
Either bounded infimum gives a bounded-length cyclotomic multiple of \(U\) by removal, on the denominator side for \(G,U\).
Conversely the short multiple gives the log norm by the torsion divisor bound, and the log norm controls both infima by trivial corrections and bounds \(h(U,G)\).
The length minimum exists because the admissible lengths form a nonempty set of positive integers.

Finally, under failure of the unrestricted gap, factoring below \(\log 2\) gives positive-measure unit factors.
Norm descent lowers degree whenever a power loses degree and divides the positive logarithmic measure by a positive integer.
Smyth's strict threshold then gives degree-preserving reciprocal minima \(F_i\) with \(m(F_i)\to0\), as in [R1126](Yin_R_G1126_v1.md#finding).
For fixed \(u>0\) the least power \(a_i\) of two reaching \(a_i m(F_i)\ge u\) eventually puts the full irreducible power in \([u,2u)\), with \(v_2(a_i)\to\infty\).
The [doubling estimate](../../claims/Yin_C_G0147_v58.md#limit) gives \(L_{(F_i)_{[a_i]}}\ge v_2(a_i)\log 2\).
The coefficient congruence gains one digit per doubling, and the loss \((r/n)\log 2\) in the normalized dyadic norm estimate tends to zero as the auxiliary conductor \(2n\) tends to infinity at each fixed input, as checked in [R1311](Yin_R_G1311_v1.md#finding).
Here \(r\) is the multiplicity of one in the reduction of that input modulo two.
Thus no uniform rate in the input is assumed.
This contradicts a uniform bound for (1) on one such full window even with input-dependent prime sets.
The explicit Salem family supplies no such premise.

### Source completeness and scope

I found no unresolved mathematical dependency.
For source attribution, the candidate names Kronecker and Jensen without precise locators and gives its own proof of (8) without identifying the established sublevel estimate.
The following checked references supply those identifications for use in recording the Claim.

* [Smyth, p. 322](../literature/Smy08/Yin_U001.md#smy08-height-normalization) gives the total measure convention and Kronecker's characterization.
  The [fixed Section 3 proof](../literature/MV226/Yin_U001.md#mv226-u001) applies to monic integral factors without zero roots, since their successive squared root lists remain in a finite coefficient box when all moduli are one.
* [Hayman, Part I, §1.2, (1.2)](../literature/Hay59/Yin_U001.md#hay59-u001) gives the centered Jensen formula used for polynomials nonzero at zero, including boundary zeros.
* The [Turán–Nazarov inequality in Bownik and Speegle, Theorem 2.1, p. 556](../literature/BS13/Yin_U001.md#bs13-u001) implies (8).
  On a full period the exponents are purely imaginary, the supremum is at least the modulus of the constant coefficient and the sublevel supremum is at most \(x\).
  For \(k\ge2\) this gives \(b\le A x^{1/(k-1)}\), allowing fewer terms and treating constants separately.
  This identifies a known stronger estimate independently of the local proof.

I used the recorded source inspections at statement and applicability depth, including [Bombieri, Masser and Zannier, Theorem 4.1](../../claims/Yin_C_G0345_v236.md#source) with trivial twists and [Smyth's 1971 theorem](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) for the nonzero nontorsion endpoint.
For the torsion blocks the [local rational relation proof](../../claims/Yin_C_G0262_v2.md#minimal-vanishing-order) allows repetitions and signs, with the [attribution to Mann](../../claims/Yin_C_G0345_v204.md#orders).
I did not re-audit the original external proofs.
The full \(p d\) pullback in the test follows from the chosen logarithmic derivative, irrespective of how many Galois orbits that pullback has.
No transitivity assertion for a general pullback or cancellation theorem for arbitrary rational test objects follows here.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Test](../../claims/Yin_C_G0925_v1.md#test) | Full statement, definitions, fractional exponent, infimum, four assertions and all prime-set quantifiers. |
| [Finding](#finding) | [Arithmetic controls](../../claims/Yin_C_G0925_v1.md#finite) | Entire proof of (2), formal integrality in both directions, archimedean normalization and both test families. |
| [Finding](#finding) | [Salem family](../../claims/Yin_C_G0925_v1.md#salem) | All odd delays, irreducibility, power degrees, (3), corrected lower bound, uncorrected upper bound and (4). |
| [Finding](#finding) | [Boundary trace](../../claims/Yin_C_G0925_v1.md#trace) | Full proof of (5) and (6), measurable exceptions, prime selection and signed removal. |
| [Finding](#finding) | [Short polynomials](../../claims/Yin_C_G0925_v1.md#sparse) | Statements and proofs of (7)–(9), constants, neighborhoods, zero multiplicities and summation over shells. |
| [Finding](#finding) | [Converse](../../claims/Yin_C_G0925_v1.md#converse) | Integer pair, common monomial, small disk, all-prime upper bound, equivalence and conditional window conclusion. |
| [Finding](#finding) | [Rational controls](../../claims/Yin_C_G0910_v6.md#range) | Monic reciprocal irreducible inputs with genuine denominator prime. |
| [Finding](#finding) | [Trace perturbation](../../claims/Yin_C_G0910_v6.md#amplification) | Negative valuation of the trace constant and the triangular lift. |
| [Finding](#finding) | [Reducible controls](../../claims/Yin_C_G0147_v125.md#tests) | Fixed Salem minimum and the complete appended cyclotomic products for both signs. |
| [Finding](#finding) | [Winding](../../claims/Yin_C_G0147_v140.md#roots) | Distinct points over the direction minus one for the linear seed. |
| [Finding](#finding) | [Frobenius and reduction](../../claims/Yin_C_G0911_v1.md#digits) | Full multiplicity floor with exponent one, dyadic congruences and production of reciprocal minima. |
| [Finding](#finding) | [Five bounds](../../claims/Yin_C_G0147_v200.md#window) | Two corrected infima, doubling integral, uncorrected norm, length and the full dyadic window implication. |
| [Finding](#finding) | [Signed removal](../../claims/Yin_C_G0147_v200.md#removal) | Coprime nontorsion parts and unrestricted cyclotomic numerator and denominator. |
| [Finding](#finding) | [Pair estimate](../../claims/Yin_C_G0147_v199.md#height) | Height identity and degree-independent integer presentation for the two applications. |
| [Finding](#finding) | [Separation](../../claims/Yin_C_G0147_v199.md#separation) | Common denominator, coefficient energy and integer separation. |
| [Finding](#finding) | [Entropy](../../claims/Yin_C_G0147_v199.md#entropy) | Rounding bounds and order of choices. |
| [Finding](#finding) | [Shifts](../../claims/Yin_C_G0147_v199.md#supports) | Finite sumset bound and cutoff construction. |
| [Finding](#finding) | [Exact relation](../../claims/Yin_C_G0147_v199.md#collision) | Entropy deficit, restored tails and length bound. |
| [Finding](#finding) | [Common factors](../../claims/Yin_C_G0147_v154.md#descent) | Simultaneous restriction through residuals without a common nontorsion zero. |
| [Finding](#finding) | [Bounded character](../../claims/Yin_C_G0345_v236.md#source) | Codimension at least two, nontorsion base and trivial twists. |
| [Finding](#finding) | [Torsion divisor](../../claims/Yin_C_G0147_v126.md#torsion) | Uniform number of rotated binomials including multiplicities. |
| [Finding](#finding) | [Rational blocks](../../claims/Yin_C_G0262_v2.md#minimal-vanishing-order) | Square-free ratio orders for minimal signed relations. |
| [Finding](#finding) | [Mann identification](../../claims/Yin_C_G0345_v204.md#orders) | Attribution for the rational relation bound. |
| [Finding](#finding) | [Doubling floor](../../claims/Yin_C_G0147_v58.md#limit) | Normalization and limit for each fixed full-degree input. |
| [Finding](#finding) | [Dyadic digits](../../claims/Yin_C_G0147_v56.md#digits) | Valuation and conductor loss in (4) of that source. |
| [Finding](#finding) | [Coefficient map](../../claims/Yin_C_G0904_v244.md#digits) | Gain of one digit under repeated squaring. |
| [Finding](#finding) | [Norm descent](../../claims/Yin_C_G0231_v1.md#all-positive-power-existence-descent) | Degree loss and exact total measure conversion for units. |
| [Finding](#finding) | [Mahler convention](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Total logarithmic measure and Kronecker's characterization. |
| [Finding](#finding) | [Kronecker](../literature/MV226/Yin_U001.md#mv226-u001) | Section 3 squaring proof for nonzero roots in the closed disk. |
| [Finding](#finding) | [Jensen](../literature/Hay59/Yin_U001.md#hay59-u001) | Centered formula, multiplicities and boundary zeros. |
| [Finding](#finding) | [Sublevel estimate](../literature/BS13/Yin_U001.md#bs13-u001) | Attribution for (8) via Theorem 2.1 with purely imaginary exponents. |
| [Finding](#finding) | [Smyth](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Reciprocity below the strict multiplicative threshold in the window reduction. |
