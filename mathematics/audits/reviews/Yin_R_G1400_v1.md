---
author: Yin
---

# Review of the sharp delay bound for a cyclotomic Pisot associate

<a id="finding"></a>
## Root orbits, unbounded degrees at delay three, and the last possible delay

At 2026-12-11 06:49 UTC an agent for Yin independently reviewed the complete statement and proof of G0147 v146.
The reviewer received the candidate and its dependency locators, took no part in proof development, and received no development discussion or author explanations.
The earlier findings on the moment construction and the root-orbit classification concern the fixed inputs identified below.
The stated support and coefficient bounds, the degree alternatives and the unique seed at delay seven all follow under the single negative-associate hypothesis.

At \(h\ge2\), \(G(0)=0\) gives mass two and \(V=1+(1-z)(1-G/C)\), including its constant coefficient.
Since \(C\) is monic and coprime to \(G\), clearing \(V=N/B\) gives \(C\mid(1-z)B\) with multiplicities.
Taking a sign makes the quotient a monic product of cyclotomic polynomials, and the shift by \(z^{h-1}\) preserves both counts.
In the orbit lattice the shift acts transitively on the orthogonal components.
Summing the signed coordinate correlations on the returning component gives \(N=2-U-W\) on two cycles and \(N=2+\tau(x^k+\eta x^{p-k})\) on one.
Expansion of \((2-z)B-N\) gives coefficient lengths at most eight and six, respectively, even when exponents coincide.

The remaining components \(D_4,E_6,E_7,E_8\) have rank \(r\le8\).
The determinant in the return variable \(x\) has constant one and degree \(r\), and the adjugate has degree at most \(r-1\).
Integrality of the moments makes the polynomial numerator integral.
The cancellation at zero leaves at most \(r\) monomials from \(2B-N\) and \(r+1\) from \(zB\), for any number of components.
The eigenvalue orders of the finite integral return isometry have total cyclotomic degree at most eight when counted once per order, giving least common multiple at most 60.
In the resulting least moment period \(P\), \(T^ju=u\) would make \(j\) a period, while \(T^ju=-u\) makes \(2j\) a period.
Hence only \(j=P/2\) can have magnitude two within \(1\le j<P\), by equality in Cauchy–Schwarz.
The nonconstant period block has length at most \(P\), also for \(P=1\).
With the separate denominator \(1-x^P\), the two remaining contributions to the length are at most two each.

For \(h\ge3\) the first moment fixes a single component.
The determinant then gives \(d+h-1\le r+1\) in the exceptional cases.
In the two-cycle case a first moment of \(-1\) requires exactly one negative singleton and gives \(Q=z^2[\tau z^{q-2}(z^2-z-1)-1]\), including \(q=2\).
At \(h=3\), division by \(z^2\) leaves \(f\) times only the cyclotomic product already identified, so the noncyclotomic factor has multiplicity one.
At larger delays the zero second moment forces a negative two-cycle, leaving \(Q=z^3(1-z)\).
For one cycle the coincidence at \(p=2\) gives even first moment, and either permissible offset at \(p>2\) leaves \(Q=\eta z^{p-1}(1-z)^2\).
Neither of these last two polynomials has an exterior positive root.

For the unbounded-degree examples, \(z^m(z^2-z-1)\) has \(m+1\) zeros inside the disk and modulus at least one on its boundary.
The count stays fixed after subtraction of \(0<t<1\) by the strict boundary inequality in Rouché's theorem.
Continuity at \(t=1\) allows at most one exterior zero, and the signs at the golden ratio and at large positive arguments ensure its existence.
The only possible boundary points are \(1,-1\), and only \(-1\) occurs, simply, for even \(m\).
After removal of this factor, a further factor without the exterior root would have a nonzero integral constant of modulus less than one.
Expanding the delay-three identity gives \((z^{m+2}-1)(z-1)^2(z+1)\).
The optional factor \(z+1\) passes through reversal, and a reciprocal residual polynomial would force the product to vanish at the exterior root.
Thus the residual degrees, at least \(m+1\), occur for the stated nonreciprocal minima.

At \(1\) the angular derivative of the quotient is its ordinary derivative \(C(1)/f(1)\le0\).
The exterior real root contributes \(-(\theta+1)/(\theta-1)\), and every interior root contributes a strictly positive Poisson kernel.
This gives \(\theta\le(h+1)/(h-1)\), strictly in degrees above one.
For \(h\ge4\), bounding all conjugates at degree at most six bounds every elementary symmetric coefficient.
For \(h\ge7\), the norm bound gives a unit in degrees above one, and both possible quadratic traces lie strictly between consecutive integers.
A degree at least three and \(d+h\le10\) leave only \(d=3,h=7\).
Writing \(f(1)=-b\) and \(c=f(0)\), the trace bound gives \(A\le0\), while \(27f(4/3)=28+12A-9c-36b>0\) forces \(A=0,c=-1,b=1\).
The resulting cubic is irreducible, its two nonreal roots have squared modulus \(1/\theta\), and direct multiplication gives the stated factorization at delay seven.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0147_v146.md#statement) | Both choices of cyclotomic multiple, all delay and degree alternatives, finiteness, unbounded degree at delay three and unique attainment of seven. |
| [Finding](#finding) | [Signed cycles and exceptional component](../../claims/Yin_C_G0147_v146.md#cycles) | Clearing denominators, cycle numerators, determinant support, least period and coefficient length. |
| [Finding](#finding) | [Restrictions from the first correlations](../../claims/Yin_C_G0147_v146.md#long) | Exceptional degree, both signed-cycle exclusions, factor multiplicity and the unbounded family including its unit roots and reversal. |
| [Finding](#finding) | [Maximal delay](../../claims/Yin_C_G0147_v146.md#seven) | Angular derivative, root and coefficient bounds, integer and quadratic exclusions, cubic uniqueness and exact cyclotomic factorization. |
| [Finding](#finding) | [Exceptional point](../../claims/Yin_C_G0147_v142.md#sign) | Coprimality, cyclotomic factorization with multiplicities and sign of the angular derivative at one. |
| [Finding](#finding) | [Integer moments](../../claims/Yin_C_G0147_v142.md#moments) | Periodic even sequence of a positive torsion measure with zeroth moment two when the shifted minimum vanishes at zero. |
| [Finding](#finding) | [Moment generating function](../../claims/Yin_C_G0147_v142.md#multiple) | Normalization of the one-sided series and integral divisibility after clearing any cyclotomic denominator. |
| [Finding](#finding) | [Root-orbit classification](../../ledger/Yin_L_G0462_v38.md#cycles) | Signed-permutation formulas, component spacing, exceptional ranks and the degree budget for the period. |
| [Finding](#finding) | [Finite root lattices](../../claims/Yin_C_G0403_v1.md#finite-root-lattice-determinant-lemma) | Orthogonal decomposition of the norm-two orbit lattice, intrinsic root components and their simply laced diagrams. |
