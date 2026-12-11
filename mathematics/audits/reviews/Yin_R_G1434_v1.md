---
author: Yin
---

# Review of the least residual mass in a positive-sign Boyd representation

<a id="finding"></a>
## The lattice conditions characterize the Pisot minima and attain the stated bounds

At 2026-12-11T10:35 UTC an agent for Yin independently reviewed all five sections of G0914 v23 and checked the dependency interfaces listed below.
The reviewer had no part in developing this proof and received the candidate and the requested scope without proof-development discussion, author explanations or earlier conclusions about v23.
The two-sided estimates hold for every Salem minimum of the stated degree, and the example attains the fractional minimum claimed.

Degree comparison gives \(\deg A=2m+1\).
The difference \(A-zT\) reverses with a minus sign in degree \(2m\), so division by \(1-z^2\) and by \(z^{m-1}\) gives a symmetric integral Laurent polynomial.
Its expansion in \(1,z^j+z^{-j}\) gives exactly the integral choices of \(L\) in (2), with \(q=[X^{m-1}]L\).
Monic reduction modulo \(S\) then identifies those choices bijectively with \(u\in S'(M)^{-1}\mathbb Z[M]\).
The partial fractions of \(L/S\) at infinity and at zero give \(q=\operatorname{Tr}u\) and \(L(0)/S(0)=-\operatorname{Tr}(u/M)\).
Irreducibility and \(m\ge2\) give \(S(0)\ne0\).

Substitution in the return gives \(K^0=(z^{-1}-z)W/(XS)\).
The residues of \(W/(XS)\) are \(1-2L(0)/S(0)=b\) at zero and \((x_j-2)u_j/x_j=\lambda_j\) at \(x_j\).
The average of the two kernels over lifts of \(x\) equals \((1-z^2)/(1-xz+z^2)\), so the residues are the combined weights with precisely the normalization in G0147 v177.
Its positive-weight result applies to an actual positive-constant Pisot minimum here since the degree is odd, the constant is nonzero and the irreducible minimum of degree greater than one cannot be reciprocal.
There is no lift at one, and both real Salem weights are strictly positive as well.
Evaluation at zero gives \(q+1=b+\sum_j\lambda_j\), yielding all necessary conditions and the residual trace.

At each simple circle lift \(\zeta\) the implicit derivative is
\[
 -\frac{(1-\zeta^2)\zeta^{m-1}L(x_j)}
 {\zeta^{m+1}(1-\zeta^{-2})S'(x_j)}=u_j.
\]
The radial velocity is \(x_j^2\lambda_j/(2(x_j-2))<0\), so both conjugates enter the open disk while zero and the two real roots start strictly off the circle.
Along the whole positive part of the homotopy the return is fixed and forces every possible circle zero to lie in \(T\) or at a fourth root.
The nonzero values \(s(1-\zeta^2)\zeta^{m-1}L(x_j)\) exclude the former, and the convex combination \(1-s+sb>0\) excludes both fourth roots.
Monicity therefore preserves the single exterior root counted with multiplicity.
Its reality and position above one follow from \(S(2)<0\) and the sign at positive infinity.
Every additional monic integer factor would have all its roots in the open disk and a nonzero integer constant of modulus less than one.
This proves the converse, including irreducibility at \(q=1\).

Multiplication by \(M(M-2)\) sends \(u\) to the totally positive codifferent element \(M^2\lambda\), whose trace is at most \(M^2R\).
The first-crossing choice in G0914 v22 gives \(0<2-D_k(x_j)\le4\) at every interior node, using the nontorsion lifts.
At the exterior node \(4t\le c_m(D_k(M)-2)\le4(M+2)t\), by minimality and the consecutive hyperbolic sine ratio for \(k\ge2\), or directly from \(D_1(M)=M\).
These inequalities give \(h=\operatorname{Tr}\eta\le16t+4(M-2)(M+2)t=4M^2t\) and \(-4(M+2)t\le e\le-4c_m<0\).
Both \(h\) and \(e\) are integers since \(\eta\) and \(c(2-D_k(M))\) lie in the codifferent.
The element \(u=-Mc(2-D_k(M))\) gives \(\lambda=\eta,\ b=1-2e,\ q=h-2e\), so the undoubled element suffices even at \(h=1\).
This same representative satisfies both upper estimates.
For any representative \(q>R/2\) follows from \(0<R<q+1\le2q\), giving the lower comparison for its constant term as well.
The denominator of \(W(0)/S(0)\) divides \(\lvert S(0)\rvert\), so the nonempty set of positive residual masses has a least element.

In degree four the two traces are \((1\pm\sqrt{13})/2\), and the reduction of \(T\) modulo two is \(\Phi_5\), irreducible since 2 has order four modulo 5.
At these nodes \((x-2)/x\) is positive, and both \(x+1\) and \(x-2\) have the sign of \(S'(x)\).
For \(L=X+1\), direct expansion gives the quintic displayed in the claim and evaluation gives \(b=5/3,\ q=1\).
The positive denominator lattice permits no value below \(R=1/3\), and the nonintegral trace excludes the optimal weight from the codifferent.
For \(L=X-2\) the same sign comparisons give total positivity, but \(b=-1/3\) violates the independent fourth-root inequality.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Least positive-sign residual mass](../../claims/Yin_C_G0914_v23.md#inverse) | Minimum for every stated Salem polynomial, both mass estimates, simultaneous bound on the constant and comparison on bounded trace ranges. |
| [Finding](#finding) | [Lattice coordinates](../../claims/Yin_C_G0914_v23.md#lattice) | Integral parametrization in both directions, trace dual, transform and partial fractions, exact combined weight normalizations and necessity of all three conditions. |
| [Finding](#finding) | [Pisot sufficiency](../../claims/Yin_C_G0914_v23.md#roots) | Implicit derivative at all circle lifts, sign of radial velocity, full homotopy root count including fourth roots, positivity, irreducibility and nonreciprocity. |
| [Finding](#finding) | [Quantitative construction](../../claims/Yin_C_G0914_v23.md#bounds) | Positive element for the lower bound, simultaneous upper bounds from the undoubled element, negative integral trace \(e\), discreteness and attainment. |
| [Finding](#finding) | [Fractional quartic example](../../claims/Yin_C_G0914_v23.md#quartic) | Salem irreducibility, both integral choices of \(L\), explicit quintic, exact minimum, exclusion from the codifferent and necessity of the fourth-root condition. |
| [Finding](#finding) | [Codifferent trace minimum](../../ledger/Yin_L_G0462_v135.md#minimum) | Monogenic trace dual, partial fractions, total positivity and equivalence with strict integral interlacing. |
| [Finding](#finding) | [Matched residual mass](../../claims/Yin_C_G0147_v177.md#residue) | Hypotheses of the positive-constant identity, normalization \(R=q+1-b\), and lower estimate specialized to the fourth-root cofactor. |
| [Finding](#finding) | [Signs of the combined weights](../../claims/Yin_C_G0147_v177.md#weights) | Strict positive kernel coefficients at both real Salem lifts and all relevant unit-circle poles, with combined fourth-root coefficient \(b\). |
| [Finding](#finding) | [Undoubled interlacer construction](../../claims/Yin_C_G0914_v22.md#construction) | Strict signs at interior and exterior nodes, first frequency and overshoot including \(k=1\), and simultaneous control of exterior contribution and total trace. |
