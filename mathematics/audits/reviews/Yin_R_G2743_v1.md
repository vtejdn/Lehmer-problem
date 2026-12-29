---
author: Yin
---

# Forced cyclotomic factors and small integral errors in C986 v25

<a id="finding"></a>
## Independent review of the selection rule and the two lattices

At 2026-12-29T20:03 UTC I found the full statement and argument of [C986 v25](../../claims/Yin_C_G0986_v25.md#statement) valid at SHA-256 `40E579CF73BD4CFEA4A7ABC5BA4F6760C6CE806F4BB24DB8BB1643C0C3442290`.
I reviewed this working file for Yin in a separate agent context and took no part in developing the proof.
I read the fixed text and reported my initial findings before consulting the cited inputs, their assessment decisions, source evidence or prior reviews.
I received no development discussion or author defense.
The conclusion holds for all sufficiently large \(d\), uniformly for the indicated polynomials, integers \(L\ge d^5\) and real \(T>H_0\).
The estimate with \(T=d^a\) takes \(a>1\) fixed.

### Selection and the cost of each copy

For an integral cofactor \(f\) avoiding \(\Phi_n\), irreducibility ensures that \(f(\zeta)\ne0\) at every primitive root of order \(n\), including order one.
For any real multiple \(u\) of \(\Phi_n\) in the cofactor space, \((f-u)/f(\zeta)\) is admissible in the complex minimum.
The product of the \(f(\zeta)\) is the determinant of multiplication by \(f\) modulo the monic \(\Phi_n\), a nonzero integer even for constant \(f\).
Taking geometric means bounds the distance from \(Bf\) to the real subspace of multiples of \(B\Phi_n\) below by \(A(B,n)\), a fact needed again for the error lattice.

Monic division at each step preserves integral cofactors.
Since \(P G_0\) fits and has norm below \(T\), every selected product \(C\) divides \(G_0\), so the total added degree is below \(d\).
Removing a power of \(t\) changes neither the norm nor these factors.
Any successful test, including a further copy of an earlier choice, must therefore use one of the initially listed orders.
Compare the current \(B\) with a terminal polynomial \(B D\) at weakly smaller parameters.
A first failure of divisibility would imply \(\Phi_n\nmid D\).
Multiplying an interpolant by \(D/D(\zeta)\) gives the comparison of minima at the longer length, with the factor \(|D(\zeta)|\) on the lower bound for the minimum of \(B D\).
The resultant for \(D\) and the restriction to the shorter length then give a test strictly above the threshold for \(B D\).
This contradiction proves the divisibility direction and gives equality by reversing the roles at equal parameters.

At each step \(b+q<2d\), so \(s=2d-b>q\).
Equation (4) of v17 applies at width \(s\) with auxiliary width one and divisor \(\Phi_n\).
Its distinct roots give full row rank, and the leading coefficient is one.
The numerator is the square root of the absolute discriminant of \(\Phi_n\).
Hadamard's inequality bounds the denominator above by the product of the row norms \(1/p^B_s(\zeta)\), giving (3) in the required direction.

In v19 the displaced circle mean adds the contribution of every linear factor with its multiplicity.
The upper test multiplies a separate normalized polynomial for each occurrence, using the normalized geometric sum even at a root coinciding with the evaluation point.
Thus both estimates apply to the monic \(B\) of degree \(b\), with \(b+s=2d\) and degree cost at most \(124bd^3<L-b\) for the upper test.
Each previous copy gives the factor \(d^2/2\) in the ratio of truncated products, and the remaining factors give at least one.
For an order taken \(m_n\) times the exponents sum to \(\varphi(n)\binom{m_n}{2}\).
Successive widths decrease by exactly the added degree, so the ratios telescope from \(V(P,d)\) to a volume at least one.

For any width \(u\ge1\), the shifts of \(P\) form the saturated relation lattice for reduction modulo \(P\) in length \(N=d+u\).
Writing the reduction matrix as \([I_d\ A]\) identifies its Gram determinant with the squared relation volume by \(\det(I_d+AA^\top)=\det(I_u+A^\top A)\).
Evaluation at all the distinct roots of \(P\) contributes \(\delta^d\), and the squared row norms have product at most \(N^d e^{2(N-1)\mu}\).
This gives the claimed upper bound for \(v_P(u)\), including the initial value at \(u=d\), and also covers the empty selection.
The cube bound in rank \(d\) then gives a nonzero starting product with \(\|P G_0\|_2\le2\sqrt d\,V(P,d)^{1/d}\le H_0\).
Since \(\delta\ge1\) and \(\mu\le1\), the right side of (1) is at most \(\tfrac12 d\log d+O(d)\).
The coefficient of \(g\) exceeds \(\tfrac12\log d+\log(2e)\) and equals \((a-\tfrac12)\log d+O(1)\) for \(T=d^a\).
Using \(m^2=m+2\binom m2\) proves the stated uniform second moment bound as well.

### Variation with length and the terminal basis

For \(D=(t-\zeta)B\) the displayed cofactor basis has unit triangular coefficient matrix.
Its last \(u-1\) members span the kernel of evaluation, so projection gives the minimum in the Hermitian norm even at a root of \(B\).
Shifting the previous distance problem and adding one more allowed direction proves that the log volume increments decrease weakly.
Each increment is at least \(\mu\) because the residual is a product with a monic polynomial and the normalized logarithmic mean is bounded by the log coefficient norm.

In multiplying by \(t-\xi\), deletion of any one output row leaves a triangular block on each side of the deletion with diagonal entries of modulus one.
The product of the singular values is consequently \(\sqrt{m+1}\).
Solving for the input by successive partial sums gives inverse norm on the image at most \(m\).
The product of the largest \(u\) singular values is thus at most \(\sqrt{m+1}\,m^{m-u}\).
There are at most \(d\) such factors from \(P\) to \(D\), with \(m-u\le b<2d\) and \(m\le L-1\).
This gives \(v_D(u)\le u\mu+O(d^2\log L)\) with an absolute constant.

Writing \(\Delta v(u)=v(u)-v(u-1)\), the difference in (4) is
\[
  \sum_{u=j-h}^{j-1}\bigl(\Delta v_D(u)-\Delta v_B(u+1)\bigr).
\]
Here \(u\ge L-4d\) and \(\Delta v_D(u)\le v_D(u)/u\).
Each summand is bounded above by \(O(d^2\log L/L)\), and the full difference is nonnegative by inclusion of the interpolation spaces.
The error tends to zero uniformly since \(\log L/L\) decreases for \(L\ge d^5\) at large \(d\).

With \(r=j-2k\) the bound applies at \(h=2k\) and survives geometric averaging, giving the factor two at every remaining cyclotomic order.
For any other irreducible factor \(Q\), the constant and monomial tests include the leading coefficient contribution in \(m(Q)\).
The lower bound in v19 (5) uses \(\deg Q\le d\), independently of \(b\), and \(G(0)\ne0\) excludes \(t\).
Since \(r\ge L-4d\), the negative term of order at least \(d^2\) dominates \(b\log 2+\mu\).
The basis theorem of v17 permits repeated factors and a nonprimitive cofactor.
For \(k=0\) the shifts of the constant cofactor span the rational space and the theorem omits the factor maximum.
Its length condition holds with equality and the norm bound is at most \(4L\sqrt d\,T\).
Pairing with each basis vector gives an integer linear combination of the entries of \(y\).
The strict upper bound on the norm of \(x\) forces every such integer to vanish, including all pairings with the shifts of \(B\) by linearity.

### Integral errors on the given interval

The projection defining \(M\) has a common denominator in the ambient integer coordinates, so its image on \(\Lambda\) is discrete.
Monic division by \(C\) gives the kernel \(\Lambda'\), and the rank difference is \(g\).
For a nonzero class, the first failed divisibility gives distance at least the corresponding \(A(B,n)>T\) before restriction to the smaller terminal span.
For a rank-\(a\) sublattice of \(M\), a covolume smaller than the stated cube volume would give a translate with at least two points by averaging over a fundamental cell.
Their distance would be at most \(T/2\).

If \(W\) is the span of a primitive kernel in \(M^*\), the dual of the projected lattice in \(W^\perp\) is \(M\cap W^\perp\), taking complements inside the span of \(M\).
Indeed testing a vector in \(W^\perp\) against all projections is equivalent to testing it against \(M^*\).
Reciprocity of covolumes gives the quotient bound \((2\sqrt a/T)^a\le(2\sqrt g/T)^a\).
Lifting shortest vectors in successive quotients and reducing in reverse order as in v17 therefore gives a basis of \(M^*\) of lengths at most \(2g(2\sqrt g/T)\).

The consecutive shifts of \(P\) are a free integral basis of \(\Lambda\).
Prescribing their values gives every integer functional exactly once, and its values on the shifts of \(B\) are precisely the \(j\) entries of \(C(S)y\).
Vanishing on these shifts is equivalent to descent to \(M\), where the functional has a unique representing vector in \(M^*\).
The resulting isomorphism transfers the basis and its lift bound to the entire error lattice.
For \(g=0\), \(C=1\) forces \(y=0\).

### Evidence and limits

I checked the selected decisions and the relevant earlier findings against the input passages below.
The finite Gram identity and evaluation estimate were checked directly, including the scope covered by the self-review of C209.
I used the recorded source inspections for the cyclotomic facts, the resultant convention, the logarithmic mean and the prime count in v19.
The prime count at modulus one with exponent two gives a prime \(4d<p<8d\) for sufficiently large \(d\).
If \(m(Q)<1/(16d^2)\), the positive leading coefficient must be one, and the difference of the two integer power sums in v19 is divisible by \(p\) and bounded by \(2\sqrt e\,d<p\) through index \(d\).
Equality of the first \(\deg Q\) sums preserves the root multiset under the power map, giving precisely the zero or cyclotomic alternatives.
The fundamental cell argument works by tiling in the real span, with Fukshansky supplying attribution.
I found no unresolved necessary premise at this scope.
I did not re-audit the original external proofs or the unrelated applications of the input claims.
This review treats one interval at a time and gives no bound on continuation of the lifts to the whole line.
Task completion is outside its scope.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Claim](../../claims/Yin_C_G0986_v25.md#statement) | All parameters, finite set of tests, order independence, monotonicity, (1), asymptotics, both lattices and (2). |
| [Finding](#finding) | [Selection](../../claims/Yin_C_G0986_v25.md#selection) | Real distance, strict test, initial cofactor restriction, repeated selections and comparison at smaller parameters. |
| [Finding](#finding) | [Volume cost](../../claims/Yin_C_G0986_v25.md#price) | Widths in (3), repeated roots, telescope, discriminant, empty process and both consequences of (1). |
| [Finding](#finding) | [Width estimate](../../claims/Yin_C_G0986_v25.md#length) | Complex projection, increments, singular values, all integer shortenings through twice the degree and uniformity of (4). |
| [Finding](#finding) | [Terminal basis](../../claims/Yin_C_G0986_v25.md#basis) | Remaining factors, equality in the length condition, integral basis, norm and vanishing pairings. |
| [Finding](#finding) | [Error lattice](../../claims/Yin_C_G0986_v25.md#errors) | Projection, first failed division, all positive quotient ranks, dual basis, full lattice identification and rank zero. |
| [Finding](#finding) | [Recurrence](../../claims/Yin_C_G0986_v1.md#count) | Polynomial class, total logarithmic measure, discriminant root, recurrence and initial coordinates. |
| [Finding](#finding) | [Covolume](../../claims/Yin_C_G0986_v2.md#growth) | Upper bound in (1) at every length at least the degree. |
| [Finding](#finding) | [Finite basis theorem](../../claims/Yin_C_G0986_v17.md#statement) | Complex evaluation minimum, leading coefficient, all cofactor types and (1) at the endpoint. |
| [Finding](#finding) | [Evaluation determinant](../../claims/Yin_C_G0986_v17.md#volume) | Equation (4) for a monic divisor with distinct roots and the quotient bound used in the basis theorem. |
| [Finding](#finding) | [Minimizing subspace](../../claims/Yin_C_G0986_v17.md#cut) | Propagation of fullness for the basis theorem, including constant cofactors. |
| [Finding](#finding) | [Basis construction](../../claims/Yin_C_G0986_v17.md#basis) | Primitive quotients, cube, shortest lifts, reverse reduction and the factor twice the rank. |
| [Finding](#finding) | [Starting cofactor](../../claims/Yin_C_G0986_v17.md#finite) | Equality of the two lattice volumes and (5) with no extra sequence hypothesis. |
| [Finding](#finding) | [Circle estimates](../../claims/Yin_C_G0986_v19.md#circle) | Proofs of (2) and (3) for a monic product, with all multiplicities and the explicit width cost. |
| [Finding](#finding) | [Remaining factors](../../claims/Yin_C_G0986_v19.md#other) | Tests in (4), measure bound (5), power sums and the two exceptions. |
| [Finding](#finding) | [Fundamental cell](../../claims/Yin_C_G0917_v156.md#fiber) | Mean count by tiling and differences in the translate, applied in the lattice span. |
| [Finding](#finding) | [Bell](../literature/Bel17/Yin_U001.md#bel17-u001) | April 2017, pp. 3 and 6–7, primitive roots, degrees, integrality and irreducibility at every positive order. |
| [Finding](#finding) | [Jha and Thangadurai](../literature/JT26/Yin_U001.md#polynomial-conventions) | JT26 v1, Section 2 convention for the product over roots with monic first polynomial. |
| [Finding](#finding) | [Deninger](../literature/Den09/Yin_U001.md#mahler-measure) | Den09 v1, Section 1, normalized one-variable mean, root formula and zeros on the circle. |
| [Finding](#finding) | [Fukshansky](../literature/Fuk19/readme.md#edition) | Spring 2019, Section 1.3, Theorems 1.3.1–1.3.2 for attribution of the translation argument. |
| [Finding](#finding) | [Kedlaya](../literature/Ked07/Yin_U001.md#siegel-walfisz) | Spring 2007, Theorem 4, p. 3, modulus one for the prime interval in v19. |
| [Finding](#finding) | [Relation volume](../../claims/Yin_C_G0209_v1.md#argument) | Saturated polynomial shifts and dual Gram equality (1) at arbitrary width. |
| [Finding](#finding) | [Evaluation bound](../../claims/Yin_C_G0209_v1.md#gram-lower-certificate) | All conjugates and the absolute discriminant in (2) for the initial polynomial. |
| [Finding](#finding) | [Resultant determinant](../../claims/Yin_C_G0147_v245.md#proof) | Integral determinant and nonvanishing, including constant second polynomials. |
| [Finding](#finding) | [Quotient volumes](../../claims/Yin_C_G0926_v1.md#filtration) | Primitive minima, saturation, (3) for v17 and duality under orthogonal projection. |
| [Finding](#finding) | [R2719](Yin_R_G2719_v1.md#finding) | Earlier independent coverage of the v1 recurrence lattice and normalization. |
| [Finding](#finding) | [R2720](Yin_R_G2720_v1.md#finding) | Earlier independent coverage of the upper bound in v2 (1). |
| [Finding](#finding) | [R2735](Yin_R_G2735_v1.md#finding) | Earlier independent coverage of v17 (1), (4), (5) and the lift procedure. |
| [Finding](#finding) | [R2737](Yin_R_G2737_v1.md#finding) | Earlier independent coverage of v19 (2)–(5) for its original inputs. |
| [Finding](#finding) | [R1755](Yin_R_G1755_v1.md#finding) | Independent check of translation and differences in C917 v156. |
| [Finding](#finding) | [R502](Yin_R_G0502_v1.md#orbit-gram-current-finding) | Self-reviewed coverage of C209 v1, limited here to the two finite Gram formulas. |
| [Finding](#finding) | [R2065](Yin_R_G2065_v1.md#finding) | Independent coverage of the determinant calculation in C147 v245. |
| [Finding](#finding) | [R2462](Yin_R_G2462_v1.md#finding) | Independent coverage of the primitive volume and duality arguments in C926 v1. |
