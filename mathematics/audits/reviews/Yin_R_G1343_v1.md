---
author: Yin
---

# Review of the Salem factors, trace lattice and fixed multiples of two-path seeds

<a id="finding"></a>
## The factorization, the spectral vectors and the divisibility minima

On 11 December 2026 at 01:25 UTC an independent agent for Yin inspected the four sections of the candidate for G0147 v90.
The reviewer did not develop the result and received the candidate without its development discussion or previous findings about it.
The direct inputs included the retained Beukers and Smyth author edition, the earlier two-variable elimination, the actual two-path realization and the trace-lattice and shift definitions.

### The full trace and Salem degrees

I checked the determinant lemma on the two disjoint arms with endpoint resolvents \(U_{m-1}/U_m\) and \(U_m/U_{m+1}\).
It gives the stated monic \(B_m\), while the sum of the two updated diagonal entries gives the numerator \(C\) used in the seed.
The endpoint recurrence gives a simple spectrum and forbids a common zero in the two adjacent coordinates of an eigenvector, so no spectral pole cancels from this sum.
Positive rank-one interlacing and the secular equation give one eigenvalue \(p_m>2\) and all the others strictly in \((-2,2)\).
The increasing path resolvents tend to \((y-\sqrt{y^2-4})/2\) for \(y>2\), giving \(p_m\uparrow5/2\).
In particular \(p_m\) is a nonrational algebraic integer with a compact real conjugate, so \(p_m^2-4\) cannot be a square in its totally real field.
This verifies the quadratic extension and the Salem pair used to pass from the reciprocal polynomial to the trace degree.

I read Lemma 1(ii) on page 1 and its forward conjugacy proof on page 2 of the Beukers and Smyth author edition.
The exponent choices for the three order classes are units modulo the order of \(x\).
The same automorphism acts on \(u=x^{2m+2}\), whose even exponent removes the sign in its image.
Thus all three transformed rational equations hold exactly as stated.
Substitution of the geometric path formulas into \(x(x^2-1)^2D_m\) yields the displayed bivariate polynomial \(F\).
I recomputed the three resultants directly over \(\mathbb Z[x]\), using degree two against degree four in the first two cases and degree two against degree two in the third.
All three signs, monomial factors and multiplicities agree with the table.
The additional odd-order factor expands to
\[
 x^8+x^7-x^6+6x^5+5x^4+6x^3-x^2+x+1
 =x^4Q(x+x^{-1}).
\]
The order of two modulo five proves the irreducibility of the reduction of \(Q\).
Its sign change strictly between \(-3\) and \(-2\) excludes every torsion trace from its irreducible conjugacy class.
At \(x=\pm1\) the endpoint recurrence gives exactly the two stated nonzero values of \(B_m\).
At a primitive sixth root direct reduction gives \((1-2x)(u^2+x)\), so survival is equivalent to \(6\mid4m\).
The trace map has nonzero derivative at these two roots and the eigenvalue is simple, giving a single \(\Phi_6\) precisely for \(3\mid m\).
Kronecker's theorem applies to every monic factor left after the unique Salem pair has been accounted for in its minimum.
Consequently the full Salem degree is \(4m+2-2\epsilon_m\), and the trace factorization follows by the quadratic extension.
For \(3\nmid m\) the poles form one orbit of size \(2m+1\), and the first half-integral moment occurs at index \(2m\) because a walk to the extra far endpoint and back first distinguishes the two loops at that length.

### The spectral lattice and the endpoint shift

For the primitive measure the spectral theorem identifies the squared polynomial norm with the sum of the two given squared Euclidean norms.
Both endpoint vectors are integral and the identity polynomial gives squared norm two.
If \(B_m\) is irreducible, Bézout makes every nonzero residue class act invertibly on the full rational space, so each summand is a positive integer.
If \(3\mid m\), neither endpoint vector is an eigenvector at one, and each therefore projects nontrivially to the irreducible complementary summand.
For \(T_m\nmid f\) the Bézout argument on that summand again keeps both integer vectors nonzero.
For \(T_m\mid f\) the class equals an integer multiple of \(T_m\), since \(T_m q\equiv q(1)T_m\pmod{B_m}\).

For the remaining line, the two nonsingular path resolvents at one give \(v_l=0\), \(v_r=1\), hence \(w^{\mathsf T}v=1\).
The equation \((I-A_0)v=w\) then gives \(Av=v\).
On the left the two initial values going outward are \(0,-1\), and on the right they are \(1,0\).
The recurrence \(v_{i+1}=v_i-v_{i-1}\) gives the two periods in the candidate, including the respective last entries for lengths \(m\) and \(m+1\).
Each group of three consecutive entries in either pattern contains two nonzero entries, and the final extra entry on the right is nonzero.
Thus \(s=4m/3+1\).
The secular derivative at one is \(w^{\mathsf T}(I-A_0)^{-2}w=s\), and the separate path determinants have product one there, giving \(T_m(1)=s\).
By the spectral theorem \(T_m(A)=vv^{\mathsf T}\), so its two columns from the join are exactly zero and \(v\), respectively.
This proves the stated rank-one minimum and leaves the global minimum equal to two.
As a separate arithmetic check, I formed the actual integral matrices for \(2\le m\le10\) and checked their trace factorizations and walk parities through index \(2m\).
The resolvent vectors at \(m=3,6,9\) had squared norms \(5,9,13\) respectively.
For the shift, \(-R(-2)>1\) excludes every positive integer shift when \(2bc>1\), equivalently \(m>2\).
At \(m=2\), substitution of \(b=2/3,c=3/4\) gives \(R(-2)=R(2)=-1\), so the unit shift meets both endpoint conditions.

### Sparse products and least fixed divisors

I used \(u=x^{2m+2}\) as an indeterminate in the geometric expressions for the scaled products of path determinants.
Substitution into \(E((x-1)D_m-x^d C)\) gives the three coefficients of \(u^2,u,1\) in the first identity.
The substitution into \(E(x^2-1)D_m\) gives the second identity, and division by \(x+1\) gives the smaller output multiple.
The exponent shift \(2m+2\ge6\) separates the three blocks in each product even at \(m=2\).
Counting and summing the absolute integer coefficients gives respectively six terms of length eight, ten terms of length twelve and nine terms of length twelve.

The unit constant of \(E\) permits division in the formal series ring at zero.
Every fixed coefficient of \(P h_m\) stabilizes to that of \(P/E\) as \(m\) tends to infinity, since the moving blocks have starting exponents tending to infinity.
The corresponding limit for \(P D_{h_m}\) is \(P(1-2x)/(x^2-1)\), with the same stabilization even for the block beginning at exponent \(2m+1\).
A series with infinitely many nonzero coefficients would supply more than any proposed fixed number of nonzero indices simultaneously on every sufficiently late member of an unbounded set of lengths.
The first series must therefore be a polynomial under the uniform term hypothesis, and the same argument applies to the second series under its respective hypothesis.
Since \(1-2x\) is coprime to \(x^2-1\), the resulting necessary divisors are \(E\) and \(x^2-1\) respectively, with integral quotients by monicity.
Multiplication of the displayed products by any fixed integer polynomial preserves bounded term count and coefficient length.
This verifies minimality under divisibility for both families at the stated quantifiers.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Factorizations](../../claims/Yin_C_G0147_v90.md#factors) | Complete trace and Salem degrees, congruence classes, one-orbit conclusion and position of the first nonintegral moment. |
| [Finding](#finding) | [Torsion elimination](../../claims/Yin_C_G0147_v90.md#torsion) | Geometric identity, endpoints, cyclotomic automorphisms, three exact resultants, quartic exclusion and sixth-root multiplicity. |
| [Finding](#finding) | [Spectral lattice](../../claims/Yin_C_G0147_v90.md#lattice) | Primitive normalization, irreducible summand, actual integral eigenvector, secular derivative, both norm minima and the integer shift. |
| [Finding](#finding) | [Fixed multiples](../../claims/Yin_C_G0147_v90.md#multiples) | Both product identities and the smaller output multiple, exact counts and lengths, coefficientwise stabilization and divisibility in both directions. |
| [Finding](#finding) | [Path realization](../../claims/Yin_C_G0147_v86.md#family) | Actual matrix and its diagonal entries, simple trace roots, limit of the exterior root, quadratic extension and matching seed identity. |
| [Finding](#finding) | [Moment delay](../../claims/Yin_C_G0147_v86.md#delay) | Primitive numerator, the extra closed walk and the first half-integral normalized moment. |
| [Finding](#finding) | [Trace lattice](../../claims/Yin_C_G0147_v88.md#lattice) | Positive integral form on the quotient for the primitive trace and the squared-norm convention. |
| [Finding](#finding) | [Integral shift](../../claims/Yin_C_G0147_v88.md#shift) | Both inequalities for a positive integer shift and allowance for endpoint equality. |
| [Finding](#finding) | [Earlier elimination](../../claims/Yin_C_G0345_v312.md#torsion) | Three parity classes and specialization of both coordinates under the same cyclotomic automorphism. |
| [Finding](#finding) | [Beukers and Smyth conjugations](../literature/BS02/Yin_U002.md#bs02-u002) | Direct inspection of Lemma 1(ii) on page 1 and its forward proof on page 2 of the author edition, including the exponents and the three exact-order classes listed in the source unit. |
