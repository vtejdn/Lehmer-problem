---
author: Yin
---

# Review of the bounded-term cyclotomic multiple for square-root Pisot seeds

On 11 December 2026 at 00:33 UTC an agent outside the development of G0147 v82 independently reviewed its fixed three-section candidate on behalf of Yin.
The inspection covered the proof and its direct mathematical inputs, including the square-resolvent equation and branch estimate in the registered G0147 v80.
The reviewer received the requested scope and the candidate, with no development discussion or earlier assessment of this proof.

<a id="finding"></a>
## The first Jacobi remainder gives a 184-term multiple and the full squared-seed gap

The hypotheses \(j=1\) and \(m_2-m_1^2=1\) suffice for a cyclotomic multiple of the unsquared minimum with at most 184 nonzero terms.
They hold for every matching delay-one squared output in the stated positive range \(t\le1/5\).
The resulting gap applies to the complete Boyd polynomial on squared Pisot seeds at each positive delay and either sign.

### Location of the zeros used for the lift

The positive trace transform has simple poles in \([-2,2]\), with at most one further pole \(p>2\).
Every pole is the trace of a root of the monic associate with constant term \(\pm1\), so it is an algebraic integer.
A reduced monic denominator \(B\) is integral because its roots are Galois-stable.
The integral Laurent series at infinity makes its numerator \(C\) integral, and mass one gives a monic numerator of degree \(\deg B-1\).
The strict decrease of \(R=C/B\) and its opposite infinite limits at the ends of each pole gap account for every zero of \(C\).

When \(p>2\), all circle preimages for the unsquared associate are simple, so \(R\) has no pole at two.
For \(y=v+1/v\), the derivative of \(v-n-R(y)\) is \(1-(1-v^{-2})R'(y)>0\) for \(v>1\) away from the pole.
This function has a zero to the right of \(v_p\), where \(v_p+1/v_p=p\).
If \(1-n-R(2)<0\), it also has a zero in \((1,v_p)\).
Each such zero makes the denominator in the reconstruction of \(S\) vanish at \(1/v\) with numerator \(v-1/v\ne0\), requiring two distinct positive exterior roots of the Pisot minimum.
This proves \(R(2)\le1-n\le0\), so the interlacing zero in the last gap, if present, lies at or below two.
Hence every root of \(C\) is in \([-2,2]\), and the monic integral lift \(z^{\deg C}C(z+1/z)\) has every root on the unit circle and constant one.
Kronecker's theorem applies to this entire lift.
It is the poles of \(L=y-m_1-1/R\), namely the zeros of \(C\), that are thereby proved torsion traces.

### Integral correlations and term counts

At a simple zero \(u\) of \(R\), the residue of \(L\) is \(-1/R'(u)>0\).
Formal inversion of \(R=y^{-1}(1+m_1/y+m_2/y^2+\cdots)\) gives integral moments for \(L\), zero polynomial part, and leading mass \(m_2-m_1^2=1\).
Splitting the mass equally between the two inverse circle points above a trace, or retaining the single endpoint mass, gives a conjugation-symmetric probability with finite torsion support.
Its doubled Fourier coefficients are periodic, even, integral by the trace recurrence, positive definite, and equal two at zero.
These are precisely the hypotheses of the periodic correlation classification.
The finite shift orbit generates a positive definite integral lattice by its integral Gram matrix, and its root components are permuted transitively.
Removing the zero residue classes restricts to a component of type \(A,D,E\).
In the signed-permutation cases the norm-two vector uses two coordinates, in either two cycles or one cycle with an offset.
For the remaining \(D_4,E_6,E_7,E_8\) components, the integral isometry has cyclotomic eigenvalue orders of total distinct totient cost at most eight, which bounds its order by sixty.

Each separate signed cycle contributes \(1/(1-\eta z^p)\).
In one cycle the shifted sequences with \(1\le k<p\) have respective numerators \(\eta z^{p-k}\) and \(z^k\) over that same denominator.
A sequence of period at most sixty uses its period block as numerator.
Restoring the zero classes by substitution preserves the term counts, so \(D_0\) has at most four terms and \(D_0 A\) at most sixty.
The constant term of \(A\) is two, and the trace resolvent kernel gives \(L(z+1/z)=z(A-1)/(1-z^2)\).
Consequently the bounds for \(D=(1-z^2)D_0\) and \(P=z(D_0A-D_0)\) are \(8\) and \(64\).
Inverting the Jacobi relation yields \(A_R=zD\) and \(B_R=(1+z^2-m_1z)D-zP\), with at most \(8\) and \(3\cdot8+64=88\) terms.
The denominator \(B_h=(1-nz)B_R-zA_R\) has at most \(2\cdot88+8=184\) terms.

The constant terms of \(B_R\) and \(B_h\) are one.
A common zero of \(A_R,B_R\) therefore belongs to \(D=0\), a torsion set.
A zero of \(B_R\) with \(A_R\ne0\) leaves the final numerator nonzero.
At any remaining common zero of the final pair, division by \(B_R\) gives \(R=z-n\) from the numerator and \(1-z^2=0\) from the denominator.
This accounts for every possible location of cancellation, independently of multiplicity.
Since \(h,h^*\) are coprime and \(h^*(0)=1\), the excess \(B_h/h^*\) is a rational polynomial and is integral by formal division at zero.
All its zeros are roots of unity and its constant is one, so its irreducible factors are cyclotomic and its scalar is a sign.
Actual-degree reversal preserves support size and gives the claimed multiple of \(h\).

### The finite threshold and all squared associates

The square equation excludes \(j=0\), and \(t\le1/5<\sqrt6-2\) excludes \(j\ge2\) by the two mass-branch bounds.
With \(T=4+t\), the probability \(\rho\) has \(u^2<T\) everywhere on its support and \(\int(T-u^2)^{-1}\,d\rho=1/2\).
Convexity gives \(m_2\le T-2<3\).
For \(m_2=2\), the variance of \(u^2\) is \(m_4-4\), a nonnegative integer.
If it vanishes the equation gives \(T=4\).
Otherwise the exact second-order remainder about two contributes at least \(1/[T(T-2)^2]\), since \(0\le u^2<T\).
This requires \(2\le t(4+t)(2+t)\le231/125\).
It follows that \(m_2\le1\).
Variance zero for \(u\) would force \(T=2+m_1^2\le3\), so the positive integral variance is one and \(m_1=0,\ m_2=1\).

The full \(a\)-th power of the sparse multiple has at most \(184^a\) terms by the product of its \(a\) rotations at \(z^a\).
Its cyclotomic part stays cyclotomic with all multiplicities, and the Pisot conjugate alone lies over its own positive power outside the disk, so the powered minimum retains the degree.
Absorbing the reversal sign of the cyclotomic part gives a cyclotomic multiple of either desired associate with at most \(2\cdot184^a\) terms.
For the square, the support cap is \(67{,}712\), independent of the input, and the accepted fixed-support gap applies to this nonzero integer multiple with unchanged measure.
In the matching positive-excess case the unique exterior zero is positive and equals the measure, and \(t>1/5\) already bounds it away from one by monotonicity of \(\tau+1/\tau\).
For the opposite sign at delay one the exterior root exceeds the squared seed, which is bounded below by the square of the least Pisot number.
Reciprocal squared minima split off from their bracket, and integer squared seeds give the two explicit quadratic brackets.
A reciprocal base has reciprocal squared minimum because inversion permutes the squared conjugates.
The all-seed theorem handles both signs for every delay at least two.
These cases establish the complete square assertion, with the accepted fixed-support and all-seed gap results used at their stated scopes.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Moment criterion and torsion lift](../../claims/Yin_C_G0147_v82.md#multiples) | Integral reduced fraction, last gap at two, Pisot pole uniqueness and Kronecker for the Jacobi poles. |
| [Finding](#finding) | [Finite root system and sparse reconstruction](../../claims/Yin_C_G0147_v82.md#cycles) | Variance-one lift, all periodic cases, generating functions, term counts through 184, cancellations and reversal. |
| [Finding](#finding) | [Squared output and complete gap](../../claims/Yin_C_G0147_v82.md#finite) | Threshold \(1/5\), integral variances, fixed positive powers, support bound and every square branch. |
| [Finding](#finding) | [Unsquared positive trace transform](../../claims/Yin_C_G0147_v78.md#positive) | Integral moments, pole support and residues, simple real preimages and inversion to the Pisot quotient. |
| [Finding](#finding) | [Square trace equation](../../claims/Yin_C_G0147_v80.md#equation) | Equality for the finite measure with strictly positive denominators and nonzero mass. |
| [Finding](#finding) | [Mass-branch gaps](../../claims/Yin_C_G0147_v80.md#gap) | Explicit bounds for masses two and at least three. |
| [Finding](#finding) | [Periodic correlations of mass two](../../ledger/Yin_L_G0462_v38.md#cycles) | Component permutation, two signed cycle formulas, exceptional period at most sixty and restoration of zero classes. |
| [Finding](#finding) | [Finite root lattices](../../claims/Yin_C_G0403_v1.md#finite-root-lattice-determinant-lemma) | Integral lattice generated by norm-two vectors and the underlying simply laced component list. |
| [Finding](#finding) | [Pisot degree preservation](../../claims/Yin_C_G0147_v76.md#powers) | Singleton exterior fiber and equality of the fields of a Pisot number and its positive powers. |
| [Finding](#finding) | [Signs and exterior root count](../../claims/Yin_C_G0147_v76.md#completion) | Matching and opposite signs at delay one, reciprocal and integer minima, and the least-Pisot lower bound. |
| [Finding](#finding) | [Uniform higher-delay theorem](../../claims/Yin_C_G0345_v30.md#statement) | Every Pisot seed, both signs and every integral delay at least two. |
| [Finding](#finding) | [Fixed-support Mahler gap](../literature/DS17/Yin_U001.md#ds17-u001) | Accepted statement for all nonzero univariate integer polynomials of bounded support, allowing unbounded coefficients. |
