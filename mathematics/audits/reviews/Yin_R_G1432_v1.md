---
author: Yin
---

# Review of the least negative constant in a same-degree Boyd representation

<a id="finding"></a>
## The codifferent minimum and its quantitative bounds

At 2026-12-11T10:27 UTC an agent for Yin independently reviewed all five sections of the fixed candidate for G0914 v22.
The reviewer received the candidate and the review assignment, took no part in its development, and received no development dialogue, author explanations or prior finding on this proof.
The minimum formula, existence, both bounds in (2), and the explicit lower bound on \(\log\tau\) hold for every Salem minimum of the stated degree, including representatives of constant term \(-1\).

Subtracting the return for \(T\) gives \(W=z^{2m-1}W(1/z)\) for \(W=A-T\), with \(W(0)=-(q+1)\).
Division by \(z+1\) leaves an integral polynomial reciprocal at degree \(2m-2\).
After centering at \(m-1\), the recurrence for \(z^i+z^{-i}\) gives a unique integral trace polynomial, whose leading coefficient after the sign change is \(q+1\).
Conversely this polynomial produces the required degree, constant and return.
The trace-pairing input applies to the order \(\mathbb Z[M]\) itself.
For a rational numerator of degree below \(m\), testing the traces against \(1,M,\ldots,M^{m-1}\) successively recovers its coefficients from highest to lowest by a unit triangular integral system.
Thus all codifferent elements, including those of trace exactly two, occur in the asserted integral coordinates.
The coefficient at infinity and the value at two of the partial fractions give respectively the trace and the endpoint trace.
Since \(S(2)<0\), the strict upper endpoint bound is exactly \(A(1)=S(2)-2C(2)<0\).

At \(s=0\), the roots of \(p_q\) lie strictly in \((-1,0)\) and \((1,\infty)\), by its signs at \(-1,0,1\) and monicity.
Every other root at zero parameter is simple because the trace nodes are simple and \(z-z^{-1}\ne0\) at their circle lifts.
To check the radial velocity, put \(u=\cos t,\ v=\sin t>0\), and \(a=(1-q)u-(M+q+1)\), so \(p_q(\zeta)/\zeta=a+\mathrm i(1+q)v\).
The imaginary part of \((1+u-\mathrm i v)(a-\mathrm i(1+q)v)\) equals \(v(M-2u)\).
Division by \(2v|p_q(\zeta)|^2\) gives the real factor in the velocity, and \(C(x_j)/H'(x_j)=(x_j-M)\lambda_j\) fixes its negative sign for \(\lambda_j>0\).
The \(m-1\) pairs therefore contribute exactly twice the number of negative interior residues to the exterior count for small positive \(s\).
No residue can vanish, since \(C\) has positive leading coefficient and smaller degree than the irreducible \(S\).

The endpoint inequality persists by affinity from \(A_0(1)<0\) to \(A_1(1)<0\).
For \(s>0\) the return identity restricts every circle zero to one or to a circle root of \(T\), where the term proportional to \(sC(x_j)\) is nonzero.
In particular \(-1\) is excluded as \(T(-1)\ne0\).
Monicity keeps the degree fixed, so the exterior count with multiplicities stays constant through \(s=1\).
A positive Pisot minimum has \(A(1)<0\) by the signs of the real factors and positivity of the conjugate pair products.
Conversely, with positive interior residues the single exterior root is simple, real and greater than one by \(A(1)<0\).
An additional monic integral factor would have a nonzero integer constant term of absolute value less than one.
If \(\lambda_m\le0\), the interior residues have sum at least \(q+1\ge2\), and their endpoint contributions have sum strictly greater than half because \(2-x_j<4\).
The exterior term would add a nonnegative quantity, contradicting the strict endpoint bound.
This proves the asserted equivalence separately for each \(q\ge1\).

For an endpoint check, \(S=x^2-4x+2\) has roots \(2\pm\sqrt2\) and gives an irreducible Salem quartic.
Indeed the discriminant \(M^2-4\) of the exterior lift has negative conjugate in the real quadratic trace field and hence cannot be a square there.
Both \(C=2x-4\) and \(C=2x-5\) have positive residues at both nodes and give constant term \(-1\).
The first gives \(A(1)=-2\), while the second gives \(A(1)=0\), checking the strict boundary at the unit norm.

For the construction, \(S'\) is a strict interlacer, so the minimum \(t\) is attained and is a positive integer.
At a neutral node, \(2-D_k(x_j)>0\) for all \(k\ge1\) since a torsion lift would make \(T\) cyclotomic.
At the exterior node both factors multiplying \(c_m\) are strictly negative.
The endpoint trace of \(\eta\) is at most \(4(t-c_m)-4t=-4c_m\).
At \(k=1\) the exterior quantity is at most \((M-2)t\).
For \(k\ge2\), the recurrence for \(\sinh(kw)\) subtracts the nonnegative \(\sinh((k-2)w)\), so the successive ratio of the squared hyperbolic sines is at most \(M+2\), including equality at \(k=2\).
The first crossing thus costs at most \(4(M+2)t\) in either case.
The interior contribution to \(\operatorname{Tr}\eta\) is at most \(16t\), and its exterior contribution is at most \(4(M^2-4)t\).
If this integer trace is one, doubling it keeps the endpoint trace negative and gives the allowed trace two, still below \(4M^2t\).
The lower bound follows from total positivity and \(q\ge1\), and the two bounds give the stated boundedness equivalence on every bounded range of \(M\).

For each actual representative the positive residues give a strict integral interlacer of leading coefficient exactly \(q+1\).
Equation (4) of G0904 v163 therefore applies with \(A=q+1\) to every prime \(p>4(q+1)\).
Bertrand's postulate at the integer \(8(q+1)\) gives \(p>8(q+1)\) and \(p+1\le16(q+1)\).
These give the strict numerator bound \(\log(p/(4(q+1)))>\log 2\) and the denominator bound \(2(p+1)\le32(q+1)\), also at the attained minimum.
The finite prime estimate and the Erdős source unit were checked at the statement and application level.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Negative constant minimum](../../claims/Yin_C_G0914_v22.md#negative) | Exact-degree return with cofactor \(z-1\), equality of minima, inclusion of the unit, both quantitative bounds and boundedness equivalence. |
| [Finding](#finding) | [Integral coordinates](../../claims/Yin_C_G0914_v22.md#coordinates) | Two-way integral parametrization, codifferent lattice, prescribed trace and strict endpoint test. |
| [Finding](#finding) | [Exterior root count](../../claims/Yin_C_G0914_v22.md#crossing) | Initial roots, radial signs, persistence of the count with multiplicity, endpoints, irreducibility and exterior residue positivity. |
| [Finding](#finding) | [Feasible element](../../claims/Yin_C_G0914_v22.md#construction) | Existence, strict positivity, least crossing, bounds for every frequency and the trace-one doubling case. |
| [Finding](#finding) | [Effective bound](../../claims/Yin_C_G0914_v22.md#effective) | Prime-specific bound, strict constant at the minimum and growth as the Salem number tends to one. |
| [Finding](#finding) | [Trace pairing](../../ledger/Yin_L_G0462_v135.md#minimum) | Trace dual for the monogenic order, leading coefficient, residue signs and existence of the least trace. |
| [Finding](#finding) | [Single-prime estimate](../../claims/Yin_C_G0904_v163.md#statement) | Equation (4) for the original Salem trace with an integral strict interlacer of positive leading coefficient \(q+1\). |
| [Finding](#finding) | [Bertrand's postulate](../literature/Erd32/Yin_U001.md#erd32-u001) | The open interval from \(8(q+1)\) to its double at every positive integer \(q\). |
