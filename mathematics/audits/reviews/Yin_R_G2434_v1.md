---
author: Yin
---

# Independent review of the two endpoints of the four-rotation pencil

<a id="finding"></a>
## Scope and conclusion

I found the full argument of [C345 v1019](../../claims/Yin_C_G0345_v1019.md#statement) valid at its stated scope.
For every admissible \(P\) and either sign the endpoint has neither \(P(z)\) nor \(P(-z)\) as a divisor, is no square in \(\mathbb Q[z]\) and admits no representation (1), even when all the choices depend on \(P\).
Excluding a single common root for every torsion twist and every positive exponent uses both extra assumptions in the partial factor test.
The generic assertion concerns fixed transformations in degree at least four.
These results give no uniform positive lower bound for the endpoint measures and leave the unrestricted problem open.

I completed the mathematical review at 2026-12-28T05:33 UTC as a delegated Codex reviewer for Sheng Yin, the human record author.
I took no part in developing the proof.
I checked the entire supplied revision with SHA-256 `8EE8175912392182943D46A43AC5EEE895895F4BD6B706160171248C1D0717B4` and reported my initial findings before consulting the cited materials or any earlier assessments.
I then checked the source evidence, the mathematical inputs and their applicable review coverage.
I received no proposer discussion or defense.
This finding concerns the intermediate Claim alone.

### Divisibility

Pairing opposite indices gives integral even coefficients of \(X\) and odd coefficients in \(\sqrt2\,\mathbb Z\).
Any intersection of two distinct rotations would give two roots of \(P\) with torsion quotient.
Hence \(X,Y\) are coprime, \(V\ne0\), and the invertible changes of rows give all the asserted coprimalities.
The constant and leading coefficients come from the even row.
Reflection exchanges the endpoints and reduces the divisibility test to \(F=PC\) with a rational cofactor of degree \(d\).

At \(\alpha\) and \(\zeta\alpha\) the vanishing rows are respectively \(F\) and \(X\), so the quotients used in the cancellation are defined and nonzero.
The sign in the resulting even polynomial uses \(\zeta^3=-\zeta^{-1}\).
The \(2d\) distinct zeros and the constant two force the polynomial identity.
After replacing \(z\) by \(\zeta^{-1}z\), conjugating coefficients reverses the signs of \(i\) and the rotation angle.
Replacing \(z\) by \(iz\) exchanges the two right sides, giving exactly the two expressions in each row of (2).

At the root, \(qB=G(\alpha)\ne0\).
The two rows divided by \(qB\) give \(u=hx+y\) and \(t=hy+x\).
Their product and \(8XY=F^2+6FG+G^2\) give \(tu=1/2\).
Invariance of \(XY\) under multiplication of the variable by \(i\) then gives \((tx+uy)^2=1-2xy\).
Elimination yields \(J^2=(1-2K)^2\), with the two factors in (3).
Clearing denominators gives a rational even polynomial of degree below \(2d\) in each branch, including when \(i\in\mathbb Q(\alpha)\).
Divisibility by both \(P(z)\) and \(P(-z)\) forces the selected polynomial to vanish identically.
The constant term fixes the even sign in the first case.
In the second, a nonzero odd coefficient and its reciprocal partner force \(d\equiv2\bmod4\).
Adding and subtracting the row equalities transfers the relevant transformation law to \(C\).

For the indicated shift \(m\), the two sides in the first row acquire the common factor \(i^m z^{2m}\) and those in the second acquire \((-i)^m z^{2m}\).
This works also for \(d=2,m=-1,N=0\) in the Laurent ring.
In the first row the real contribution of \(iw(H_i-J_i)^2\) is \(-2iwH_iJ_i\).
Subtracting the resulting \(AE\) from the even product equation gives \(BO=(H_i+iJ_i)^2\).
The odd equation gives \(A=2\sigma E_i\lambda-E\lambda^2\) after division by the nonzero \(O\), hence (5).
The odd reversal exponent \(N-1\) pairs every coefficient of \(H\) with one of \(J\).
Thus both factors occur and the right side has valuation \(1+2v_2(H)\) for the minimum coefficient valuation.
Reduction after scaling to minimum zero proves additivity of the valuation on products of Laurent polynomials, which extends it to rational functions.
The nonzero square on the left cannot have this odd valuation.

### Squares and products

In the square case \(t_1^2=t_7^2=-(\sqrt2-1)^2\) with neither a zero nor a pole.
If the signs differ, \(t_5=1/t_1\) and \(t_3=1/t_7\) make the tuple a common sign times the four images of \(i(\sqrt2-1)\).
An automorphism sending \(\zeta\) to \(\zeta^a\) permutes both lists by \(j\mapsto aj\), preserving that common sign for every conjugate of \(\alpha\).
Reciprocity of the square gives \(z^dD(1/z)=\pm D(z)\), and even \(d\) then gives \(t_1(1/\alpha)=t_7(\alpha)\), a contradiction.
Equality of the two entries at every root forces the odd cross product of degree below \(2d\) to vanish.
The quotient \(D(z)/D(-z)\) is invariant under \(z\mapsto iz\) and thus equals its inverse.
Its value at zero forces equality of the two coprime polynomials of positive degree.

The degree budget in (1) is two input degrees, so a substitution of exponent two exhausts it and gives a forbidden even polynomial.
For exponent one, disjoint root sets recover each rotation with its multiplicity under Galois action, even with arbitrary complex torsion factors.
After the rational rotations are excluded, a nonempty multiset must be one conjugate pair of order three, four or six with no residual degree.
Order four gives evenness.
At the first occupied exponent outside \(3\mathbb Z\), all contributions from two smaller positive indices vanish, so the multiplier \(\pm1\) for the other pairs cannot equal the even integer for the endpoint.
For an entirely torsion endpoint, coprimality with its reflection excludes orders divisible by four and simultaneous orders \(n,2n\) for odd \(n\).
Reduction at \(\zeta=1\) in characteristic two gives \(F_+\equiv P^2\).
The remaining orders give disjoint squarefree reductions by separability and exact odd order, including \(n=1\).
Every cyclotomic multiplicity is therefore even, contradicting the square exclusion.

### Individual roots and generic coefficients

Power preservation follows from the quotient assumption, so \(\beta^{sn}=\alpha^n\) puts \(K\) inside \(L\) and gives \(q\le2\).
The unit constructed from the relative norm and \(\alpha\) generates \(K\) since its \(sn\)-th power does.
Summing over the \(d\) embeddings gives positive total measure \(\gcd(q,s)m(P)/s\).
Minimality through degree \(d\), including competitors of equal degree, forces \(s\mid q\).
The coefficients of the minimal polynomial of \(\rho\) over \(K\) lie in \(K\cap\mathbb Q(\rho)\), so the intersection hypothesis gives \([\mathbb Q(\rho):\mathbb Q]=[K(\rho):K]\le2\).
For \(s=1\) the rational case gives the forbidden divisor and the quadratic case fills the endpoint with a whole conjugate pair.

For \(s=q=2\) a rational multiplier gives opposite conjugates in the same endpoint.
Otherwise the two extensions of every embedding of \(K\) supply both conjugate multipliers, and reflection supplies both square root signs in (6).
Monicity fixes the scalar.
At the least occupied odd exponent \(b\), the coefficient of \(V\) is \(\pm p_b\) and all lower coefficients vanish.
The term of degree \(2b\) in \(XY\) vanishes by rotation invariance, so \(\rho^b+\rho^{-b}=-2p_b\), forcing \(\lvert p_b\rvert=1\) and excluding order four.
The relative trace has square \(c\alpha\) with \(c=\pm1,\pm3\).
For \(c=\pm1\) it generates \(K\) with half the positive measure.
For \(c=\pm3\) all conjugate traces vanish at the same prime above three, so the product of the quadratics is even modulo three, contrary to its coefficient \(\pm2p_b\).

For the generic test the free constant and linear coefficients of \(R\) distinguish the prime evaluation forms at distinct points.
Positive exponents make equality of points force equality of transformations.
After removing the common factors, any factor shared by two terms would divide the third.
Two prescribed roots are possible already for a monic quadratic \(R\), and the remaining roots can avoid the finite list of points.
This leaves one nonzero term whenever two reduced products were nonconstant.
A single nonconstant product cannot sum with two scalars to zero either.
The specialization argument gives no assertion about transformations chosen separately after evaluation.

### Inputs and source scope

The recorded sources suffice for these uses.
I checked the strict decrease in the degree minima, the coefficient bound giving finiteness, and the exclusion of proper factors and zero roots.
I accept Smyth's strict threshold on printed page 169 as inspected in Smy71 for the resulting nonzero nontorsion algebraic integer.
Inverse pairing gives even degree, and equal moduli above each embedding of a power field make the relative norm of \(\alpha\) a forbidden lower-degree positive competitor if that field is proper.
Thus no two conjugates have torsion quotient on the stated tail.
The two rotated products each have total logarithmic measure \(2m(P)\).
For the entirely torsion endpoint I used the product form with multiplicities in the Smy08 inspection of page 322, with monicity and constant one removing the sign and zero factors.
The same unit normalization applies to the norm and trace comparisons.
I checked the twisted-power calculation directly for \(r=1\) without the larger-degree selection in the ledger.

The five-disk alternative motivates the endpoints only.
The relative lower bound tends to zero for a fixed abelian degree greater than one as the relative degree grows, so it cannot supply the extra intersection hypothesis.
This observation asserts no existence of shrinking records.
I compared the prior findings only at the interfaces below and did not recheck the full analytic estimates, the original literature proofs, the development history or Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Origin](../../claims/Yin_C_G0345_v1019.md#origin) | Two small fibers, proposed endpoint and stated limits. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0345_v1019.md#statement) | All input hypotheses, integral rows, coprimality, both signs and all data in (1). |
| [Finding](#finding) | [Identity](../../claims/Yin_C_G0345_v1019.md#identity) | Arbitrary cofactor, nonzero evaluations and both identities in (2). |
| [Finding](#finding) | [Parity](../../claims/Yin_C_G0345_v1019.md#parity) | Elimination, rational divisibility, residue classes and transfer to the cofactor. |
| [Finding](#finding) | [Valuation](../../claims/Yin_C_G0345_v1019.md#square) | Laurent shifts, elimination in (5), reciprocal pairing and odd valuation. |
| [Finding](#finding) | [Square endpoints](../../claims/Yin_C_G0345_v1019.md#squares) | Both sign possibilities, conjugate tuples, inversion and polynomial identity. |
| [Finding](#finding) | [Products](../../claims/Yin_C_G0345_v1019.md#products) | All degree partitions, Galois orbits and the pure torsion case. |
| [Finding](#finding) | [Individual roots](../../claims/Yin_C_G0345_v1019.md#partial) | Both extra hypotheses, every twist and exponent, norm, trace and (6). |
| [Finding](#finding) | [Scope](../../claims/Yin_C_G0345_v1019.md#scope) | Limits for the fixed pencil and the generic three-term test in even degree at least four. |
| [Finding](#finding) | [Four rotations](../../claims/Yin_C_G0345_v953.md#rotations) | Same rows and costs for the two original fibers. |
| [Finding](#finding) | [Five disks](../../claims/Yin_C_G0345_v1018.md#statement) | Centers and quantifiers for comparison. |
| [Finding](#finding) | [Alternative](../../claims/Yin_C_G0345_v1018.md#rotations) | Motivation from (8) for the unpadded input only. |
| [Finding](#finding) | [Degree records](../../claims/Yin_C_G0933_v35.md#records) | Minimum over all integer competitors, strict drops, reciprocity and norm descent. |
| [Finding](#finding) | [Power fields](../../claims/Yin_C_G0345_v1010.md#images) | Distinct images for every positive power on the record tail. |
| [Finding](#finding) | [Relative estimate](../../claims/Yin_C_G0345_v726.md#statement) | Compatibility of (2) with fixed nontrivial abelian degree. |
| [Finding](#finding) | [Twisted powers](../../ledger/Yin_L_G0501_v1.md#radicals) | Norm and degree minimum for exponent one on the original root. |
| [Finding](#finding) | [Smy08](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Total logarithmic measure and Kronecker's product with multiplicities. |
| [Finding](#finding) | [Smy71](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Strict reciprocity threshold for small records. |
| [Finding](#finding) | [R2112](Yin_R_G2112_v1.md#finding) | Comparison of integral rows and rotation hypotheses. |
| [Finding](#finding) | [R2433](Yin_R_G2433_v1.md#finding) | Comparison of the five-disk application. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | Comparison of strict decrease and descent by norms. |
| [Finding](#finding) | [R2382](Yin_R_G2382_v1.md#finding) | Comparison of the all-power degree assertion. |
| [Finding](#finding) | [R562 v866](Yin_R_G0562_v866.md#finding) | Comparison of the relative degree range for abelian subfields. |
