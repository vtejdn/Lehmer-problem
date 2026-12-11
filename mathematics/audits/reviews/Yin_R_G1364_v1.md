---
author: Yin
---

# Independent review of critical endpoint equality for trace planes

<a id="finding"></a>
## Rational tangency, integer norms and concentration for a fixed complement

A separate agent acting for Sheng Yin examined the three sections prepared for G0147 v111 and the fixed input sections identified below on 2026-12-11 at 03:14 UTC.
The reviewer took no part in developing the argument and received the fixed material without development dialogue, author explanations or prior findings on it.
For a two-dimensional plane with the specified integral complementary polynomial \(F\) of degree \(d-2\), unbounded absolute integer norms occur exactly when \(m_F\le1\).
At equality the rational tangency supplies an arithmetic progression of realized norms and controls every presenting parameter at rate \(O_{B,F}(n^{-1/2})\).

The deleted polynomial \(F(y)(y-s)\) weakly interlaces \(B\) exactly for \(s\) in the remaining closed gap \(I\).
Every zero of \(F\) is a positive distance from \(I\), and the arrow residues make each term of \(\Psi\) positive there, including the two endpoints.
The interpolation at \(2,-2\) is defined since all \(F\)-roots are strictly between them.
It makes \(LF-B\) divisible over \(\mathbb Q\) by \(4-y^2\), and the leading coefficient of the quotient \(T\) is one because \(\deg(LF)<d\).
Consequently \(J=F-T\) has strictly smaller degree than \(F\).
At a root \(f\) its residue in \(J/F\) is \(B(f)/((4-f^2)F'(f))\), proving \(\Psi=J/F=1-T/F\).
Continuity carries a strictly positive endpoint value of \(T/F\) into the open gap.

At \(m_F=1\), the irreducibility of \(B\) excludes an endpoint zero of \(T\), since \(T\) is rational, monic and of degree \(d-2\).
Thus the minimum is interior, and it is unique because the second derivative of each positive inverse-distance summand is strictly positive.
There \(T/F=0\) and its derivative vanishes.
To check rationality, the residue in \(J/F\) has the sign of \(s_0-f\), because the corresponding summand at \(s_0\) is positive.
Between consecutive \(F\)-roots on one side of \(s_0\), opposite infinite limits of \(\Psi\) give a separate root of \(\Psi=1\), hence of \(T\).
Writing \(h=\deg F\), if all roots were on one side this would give \(h-1\) roots in addition to the multiple root at \(s_0\), impossible in degree \(h\).
Otherwise the two sides give exactly \(h-2\) such disjoint gaps.
Together with \(s_0\) these exhaust the degree, forcing multiplicity exactly two at \(s_0\) and one at every other root, even over \(\mathbb C\).
The monic polynomial \(\gcd(T,T')\) in \(\mathbb Q[y]\) is therefore \(y-s_0\).
The argument also excludes equality when \(d=3\).

For \(m_F<1\) the open-cell construction realizes every sufficiently large integer norm, and for \(m_F>1\) the fixed positive margin bounds all actual norms, including weak-cell presentations.
At equality, \(Q=y-s_0\) is rational and strictly interlaces in its assigned gap.
The inverse construction gives the prescribed complement to \(W=\operatorname{span}(v,Xv)\), where \(v\) has positive squared spectral coordinates \(u_i=F(x_i)/(Q(x_i)B'(x_i))\).
Write \(V=W^\perp\) and \(M=4I-X^2\), which is invertible with a single negative square.
Writing \(D=\operatorname{diag}(4-f^2)\), multiplication of the complementary restriction on both sides by \(D^{-1/2}\) gives the identity minus a rank-one matrix whose nonzero eigenvalue is \(\Psi(s_0)=1\).
Thus \(M|_V\) is positive semidefinite with one-dimensional kernel.
The map \(t\mapsto Mt\) takes that kernel bijectively onto the kernel of \(P_W M^{-1}|_W\), with inverse \(w\mapsto M^{-1}w\).
A negative vector for the latter form would give a negative vector for \(M\) orthogonal in the \(M\)-form to \(V\), forcing a positive definite restriction on \(V\).
This proves that the inverse restriction and hence the endpoint form on the plane are positive semidefinite of nullity one.

In the basis \(v,Xv\), the endpoint matrix entries are the sums \(4\sum_i u_i x_i^j/(4-x_i^2)\), \(0\le j\le2\), and are rational by Galois invariance.
A nonzero rational kernel vector thus defines a polynomial \(q\) of degree at most one.
Irreducibility of \(B\) makes every \(q(x_i)\) nonzero, so \(q(X)v\) is cyclic.
Its transform has positive residues \(u_iq(x_i)^2\), and its numerator is represented by \(q^2F/Q\bmod B\) over \(\mathbb Q\).
Positive scaling gives an integral numerator \(C\), leaves the plane fixed and preserves equality of its two endpoint values.
Their common value is negative since all the denominators \(-2-x_i\) are negative.
Writing \(\alpha=-C(-2)/B(-2)>0\) in lowest terms, positive multiples of its denominator give \(g\) for which \(n=g\alpha\) runs through positive multiples of its numerator.
For these \(g,n\) the real branch difference \(z-n-gC(y)/B(y)\) takes the strict signs \(1,-1\) at \(1,-1\).
The integral polynomial has degree \(2d+1\), constant \(-n\) and no zero at a pole because \(B,C\) are coprime.
Positive residues rule out nonreal exterior and circle roots by the sign of the imaginary part.
On the real exterior branches monotonicity and the endpoint signs give exactly one simple positive exterior zero.
All other zeros are strictly inside, and any monic integral factor omitting the exterior zero would have a nonzero integer constant of absolute value below one.
This checks the genuine Pisot realization and the full reversal identity at the critical equality.

For an arbitrary presentation with \(s\ne s_0\), the complementary determinant is \((1-\Psi(s))\prod_f(4-f^2)<0\).
The fixed margin proof, applied at that value of \(s\), bounds the least eigenvalue of the positive inverse restriction below by \(c_{B,F}(\Psi(s)-1)\), uniformly up to the weak endpoints.
The actual endpoint inequalities give \(4c_{B,F}(\Psi(s)-1)\|e\|^2\le2\) and \(n-1\le\|(2I-X)^{-1}\|\,\|e\|^2\).
Hence \(\Psi(s)-1=O_{B,F}((n-1)^{-1})\) for \(n>1\), also at \(s_0\) where the excess vanishes.
The continuous positive \(\Psi''\) on the compact gap has a positive lower bound, and integration twice from its interior minimizer gives the asserted parameter estimate.

In the example, reduction modulo two yields the fifth cyclotomic polynomial, irreducible since two has order four modulo five.
The values \(3,-3,1,-3,-9\) at the five test points and the positive leading coefficient account for four disjoint simple real roots, three compact and one greater than two.
At a compact conjugate the negative value of \(y^2-4\) excludes a square in the totally real trace field, giving the irreducible reciprocal Salem lift.
Independent exact polynomial division gives \(T=y^2\) and \(C_v=y^3-y^2-4y+1\).
For \(q=b+cy\) the remainder of \(q^2C_v\) modulo \(B\) is
\[
 (b^2+c^2)y^3+(-b^2+2bc)y^2-(4b^2+c^2)y+b^2-2bc .
\]
Evaluating its ratio to \(B\) at \(2\) and \(-2\) gives difference \(4(b-c)^2/3\).
With \(b=c=1\), both values equal \(-1\), permitting \(g=n\) for every positive integer \(n\).
As a concrete check, the norm-one seed expands to \(z^9-2z^8-2z^7-2z^6-2z^5-z^2-1\), and exact substitution for general \(n\) gives \(zh-h^*=(z^2-1)z^4B(z+z^{-1})\).

## Review relationships

| Review | Relationship |
| --- | --- |
| [Critical endpoint equality](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Critical endpoint equality](#finding) | [Missing-gap sign test](../../claims/Yin_C_G0147_v111.md#sign) | Partial fractions, strict positivity and convexity, endpoint exclusion, multiplicity count and rationality of the tangency. |
| [Critical endpoint equality](#finding) | [Unbounded critical norms](../../claims/Yin_C_G0147_v111.md#norms) | All three cases of the equivalence, rational null line, cyclic positive residues, integer scaling and concentration through the weak endpoints. |
| [Critical endpoint equality](#finding) | [Quartic example](../../claims/Yin_C_G0147_v111.md#example) | Irreducible trace and reciprocal lift, location of the missing gap, exact remainder and endpoint values, and all positive integer norms. |
| [Critical endpoint equality](#finding) | [Complementary endpoint forms](../../claims/Yin_C_G0147_v109.md#complement) | One negative square, inverse restriction to the plane and normalization of the endpoint difference. |
| [Critical endpoint equality](#finding) | [Arrow construction](../../claims/Yin_C_G0147_v109.md#arrow) | Weak closed gap, residues, complementary rank-one subtraction, rational Krylov plane and strictly subcritical realization. |
| [Critical endpoint equality](#finding) | [Positive margin estimate](../../claims/Yin_C_G0147_v109.md#boundary) | Complementary-minor estimate and actual unscaled endpoint inequalities, applied with the pointwise excess above one. |
| [Critical endpoint equality](#finding) | [Specified interlacer](../../claims/Yin_C_G0147_v105.md#interlacer) | Positive weights, complementary characteristic polynomial, transform of \(q(X)v\) and rational residue formula. |
| [Critical endpoint equality](#finding) | [Integer Pisot realizations](../../claims/Yin_C_G0147_v105.md#realizations) | Both branch signs, root count, irreducibility, negative constant and complete matching polynomial. |
