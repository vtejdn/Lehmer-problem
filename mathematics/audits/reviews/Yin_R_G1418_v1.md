---
author: Yin
---

# The strict Mahler inequality for the first moving harmonic

<a id="finding"></a>
## Uniform moment estimates and rigidity of the boundary modulus

At 2026-12-11 09:10 UTC a separate agent for Yin independently reviewed all four sections of the proposed G0147 v164 and the fixed mathematical inputs listed below.
The reviewer previously developed the unit-seed endpoint argument in G0147 v155, an ancestor of the fixed-norm transform, and took no part in developing v164.
The reviewer received its frozen text and assignment without development dialogue, explanations of its proof, or previous findings on v164.
The polynomial obstruction, strict comparison at every point outside a finite set, exclusion of the stated densities and local stability all hold.

**The three estimates at one.**
For the matched first return, \(F_i(s_i)=-1/s_i\), so \((1-z)(1+F_i)\) is nonzero at the zero \(s_i\) of \(1+zF_i\).
This gives the required genuine pole of \(K_i^0\) and a first discrepancy with the disk-analytic \(K\).
Convergence of the integral germs makes its index \(n\) tend to infinity.
The identities for \(J_i\) follow by eliminating \(F_i\) and then substituting \(K_i=K_i^0+t_iJ_i/2\).
The actual positive-index coefficients of \(K_i\) are the moments of \(\nu_i\), whereas its constant is half the mass.

If \(b=\gamma(\{1\})>0\), the atom contributes \(-bz(1+z)/(1-z)^3\) to \(J\), with coefficient exactly \(-bj^2\) at \(j\ge1\).
The regular remainder of \(K\) at one and the other simple torsion poles give \(O(j+1)\).
At \(j=\lfloor n/2\rfloor\), boundedness of both moments in the prefix comparison implies \(t_i n^2=O(1)\).
For \(k=\lfloor n/3\rfloor\) and every fixed \(r\), both \(\ell k+r\) for \(\ell=1,2\) eventually lie in the compared prefix and outside the Fourier support of the density.
With \(t_i k^2\to u\) and the residue class of \(k\) fixed modulo the atom orders, the limits of the corresponding moments describe the measures \(\sum_\zeta\zeta^{\ell k}\gamma(\{\zeta\})\delta_\zeta-bu\ell^2\delta_1/2\).
Their conditional moments at the first-coordinate atom one are \(1-u\ell^2/2\), including their real parts.
Thus the conditional expectation of \(6-8\operatorname{Re}y+2\operatorname{Re}y^2=|1-y|^4\) vanishes, forcing \(u=0\).
This applies to every cluster value, so \(t_i n^2\to0\).

When \(b=0\), the nonreal conjugate atom terms cancel at one and an atom at \(-1\) also contributes zero there.
The finite density polynomial gives \(K(1)=D(1)/2\) by symmetry and the half-mass normalization.
At \(D(1)>0\) the coefficient of \(J\) is \(-D(1)j+O(1)\).
In the unnormalized Fejér test of length \(n\) the baseline is \(O(n)\), since \(D\) is bounded and the geometric sums at the other atoms are bounded.
The mass correction is \(t_i n\) and the paired nonzero indices contribute \(t_i\sum_{j=1}^{n-1}(n-j)[z^j]J\).
Here \(\sum_{j=1}^{n-1}(n-j)j=(n^3-n)/6\), giving \(t_i n^2=O(1)\) by positivity.

If \(D(1)=0\), its vanishing order on the circle is at least two, so \(c=\int |1-v|^{-2}\,d\mu\) is finite.
The lower bound \(c>\mu(\mathbb T)/4\ge1\) is strict because there is positive continuous mass off \(-1\).
For real \(r\uparrow1\) the ratio \(K(r)/(1-r)\) equals \((1+r)\int |1-rv|^{-2}\,d\mu/2\) and tends to \(c\) by domination.
Consequently \(K'(1)=-c\), and the principal part of \(J\) at one is \(2(1-c)/(1-z)\).
The nontrivial torsion modes have bounded partial sums and their weighted sums are \(O(n)\).
The baseline is at most \(4c\) by the geometric sum formula.
Positivity after the correction \(t_i(1-c)n^2+O(t_i n)\) proves the same boundedness.

**Removing the atoms and extracting a polynomial.**
Since \(n\log\tau_i=O(1)\), the inverse quadratic in the identity involving \(K_i\) has positive increasing coefficients of size \(O_C(n)\) through \(Cn\).
Their sum is \(O_C(n^2)\), giving the uniform error \(o_C(1)\) after multiplication by \(t_i\) when \(b>0\).
When \(b=0\), summation by parts against \(v^\ell\) bounds the kernel also by \(O_C(n)/|1-v|\).
After division by \(n^2\) the integral tends uniformly to zero by first taking a small fixed arc about one, since the weak limit has no atom there.
The remaining constant-term and numerator corrections are \(O_C(n)\).
Together these estimates give the uniform integer approximation on every fixed multiple of \(n\) in all three cases.

The normalized Fejér kernel of height one has absolutely summable Fourier coefficients with sum one and tested indices below \(n\).
Each of the fixed, finitely many density coefficients contributes \(O_D(1/n)\).
The other atoms contribute \(o(1)\) at the selected atom, whose limiting kernel integral equals its full mass.
Weak convergence and the strict kernel deficit beyond an arc of radius \(\epsilon/n\) force the full atom mass into that arc, for every fixed \(\epsilon>0\).
A diagonal choice at the finite conjugation-invariant atom set gives symmetric removed arcs of radius \(o(1/n)\).
Their moments through \(Cn\) agree uniformly with the atomic moments to \(o_C(1)\).
Those moments are integers by the fixed-norm decomposition, so the residual measures have the stated integer approximants, with the separate zero-index mass \([z^0]D\).
The same reasoning includes an empty atom set.

The first marginal of the joint limit of \((v,v^n)\) is \(D\,dm\).
Projection with the unit factor \(y\) therefore gives an absolutely continuous complex measure with density bounded in modulus by \(D\).
Its coefficient at the specified index \(r\) is the limit of the integers \(e_{n+r}\).
For \(r<0\) these are eventually the matching density coefficients and hence zero, while for \(r=0\) they are bounded nonzero integers.
The density is square integrable, so its integer Fourier coefficients have finite support.
With the convention that its moment against \(v^r\) is the coefficient of \(z^r\), this gives \(B(1/v)\) with \(B\) an ordinary integral polynomial and \(B(0)\ne0\).
Continuity and the symmetry of \(D\) extend \(|B|\le D\) to the whole circle.

**The recurrence in the equality case.**
Equality in modulus almost everywhere would put \(y=B(1/v)/D(v)\) almost surely over the positive-density set.
The zero-density set has zero first-marginal mass.
The corresponding continuous squared-error test gives vanishing integrals of \(|v^nD(v)-B(1/v)|^2\) for the residual measures.
An exponent shift clears negative powers without affecting this modulus.
Multiplication by the ordinary reversal makes the product reciprocal, with nonzero end coefficients, degree \(O(n)\) and uniformly bounded coefficient length.
The shift can take the lowest occupied exponent to zero, since the two fixed translated supports are disjoint for large \(n\).
The polynomial is then nonzero of positive degree.
Multiplication by the reversal preserves the convergence to zero of the squared integrals because its circle supremum is bounded uniformly.

Even when \(D(1)=0\), equality of boundary moduli makes the numerator and denominator of \(L(z)=B(1/z)/D(z)\) vanish to equal orders at one.
The reduced quotient is analytic and nonzero there, with \(|L(1)|=1\), so \(|\log|L(r)||\le C|\log r|\) near one on the real radius.
There are no other zeros of \(D\) there after taking a sufficiently small neighborhood.
Thus \(s_i\) and \(s_i^{-1}\), both different from one, cannot solve \(r^n=L(r)\) when \(n>C\).
This check applies to both factors used in the reciprocal product \(V_i\), giving \(V_i(s_i)\ne0\).

Uniform Cauchy–Schwarz against all monomial shifts, the length bound on \(V_i\) and the residual moment approximation force the integer convolutions to vanish exactly on every fixed multiple of \(n\), using a larger window to include the degree.
A block of \(\deg V_i\) consecutive values determines the recurrence in both directions over \(\mathbb Q\) since both end coefficients are nonzero.
Reflection satisfies the same recurrence and agrees throughout such a block, so the extension is symmetric.
Multiplying the positive-index series \(S'\), with half its zero-index term, by \(V_i\) gives a polynomial of degree at most \(\deg V_i\).
The coefficients of \(V_i(z)(S'(z)+S'(1/z))\) are precisely the bilateral convolutions, using reciprocity to clear the reflected denominator.
This proves antisymmetry as a rational identity without a convergence assumption on the bilateral series.

After restoration of the fixed atomic transform the resulting \(G\) is analytic at \(s_i\), since neither the restored torsion denominators nor \(V_i\) vanish there.
Its antisymmetry gives \(F'(z)F'(1/z)=1\) for the indicated inverse, with denominator one at zero and \(F'(0)=q\).
A reduced circle pole would also be a pole at its reciprocal by reality, contradicting that rational identity.
The inverse has degree \(O(n)\), even if it has several disk poles.
Multiplying both inverses by one common product of the Blaschke factors for all disk poles, with multiplicity and including the actual seed pole, gives two analytic Schur functions of unit boundary modulus.
Only the degree of the comparison product needs to be bounded, and it is \(O(n)\), with a constant independent of the window on which the recurrences are tested.
Taylor agreement of \(G,K_i^0\) carries through the inverse, whose denominators are units at zero, and through multiplication by the common factors.
Taking a fixed window larger than the comparison degree suffices for the finite Blaschke uniqueness theorem.
It implies \(F'=F_i\), and hence \(G=K_i^0\).
The latter identity contradicts their different pole behavior at \(s_i\).

**Mahler measure and stability.**
The real trigonometric polynomial \(D^2-|B|^2\) is nonnegative and is now known to be nonzero, so it is positive except at finitely many points.
Both logarithms are integrable across the finite zeros, and the strict inequality on an arc yields \(M(B)<M(D)\).
After removal of a monomial every circle root of a rational irreducible factor of \(D\) forces the same or higher vanishing order of \(B\) by the local modulus bound.
Separability, rational divisibility and Gauss's lemma therefore place the full primitive product of those factors into \(B\) with the required multiplicities.
The nonzero integral quotient has measure at least one, so the remaining factor of \(D\), including its content, has measure strictly greater than one.
The stated families have primitive product and all their factors have circle roots, including after multiplication by the displayed squared cyclotomic moduli.
Finally, convergence to the fixed pure quotient in the bounded-pole topology forces its actual matched-return measures to converge to one.
Failure of a pure neighborhood at that fixed norm would give a sequence of nonpure inputs to which the obstruction applies.
This proves the local conclusion, with no uniform neighborhood size across the derived functions.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [First moving harmonic](../../claims/Yin_C_G0147_v164.md#obstruction) | Every derived function on a strictly shrinking fixed-norm sequence, nonzero constant, pointwise comparison, strict Mahler inequality, excluded families and local stability. |
| [Finding](#finding) | [General-density windows](../../claims/Yin_C_G0147_v164.md#window) | All three alternatives at one, mass normalization, Fejér corrections, Abel estimates, shrinking atom arcs and integer approximation on fixed multiples of the first discrepancy. |
| [Finding](#finding) | [Boundary equality and the inverse function](../../claims/Yin_C_G0147_v164.md#harmonic) | Fourier orientation, first coefficient, conditional rigidity, radial pole exclusion, reciprocal polynomial, bilateral rational continuation, comparison degree and finite Blaschke uniqueness. |
| [Finding](#finding) | [Factors meeting the circle](../../claims/Yin_C_G0147_v164.md#circle-factors) | Vanishing orders, primitive multiplicities, content, strict remaining measure and exclusion in a neighborhood of the fixed pure function. |
| [Finding](#finding) | [Fixed-norm limiting measure](../../claims/Yin_C_G0147_v157.md#density) | Matched sign, positive measure, genuine real return roots, weak limits, normalization, nonzero polynomial density and finite torsion part with integer Fourier moments. |
| [Finding](#finding) | [Fixed-norm pure parametrization](../../claims/Yin_C_G0147_v160.md#parametrization) | Derived quotient determined by its integral measure and pole, and the normalization of admissible densities. |
| [Finding](#finding) | [Convergence of matched returns](../../claims/Yin_C_G0147_v160.md#stability) | Fixed-norm bounded-pole topology, convergence of the seed parameter and the local criterion for purity. |
| [Finding](#finding) | [First-scale atom removal](../../claims/Yin_C_G0147_v161.md#prefix) | Abel denominator for the true measure, uniform estimates off one and concentration by normalized Fejér kernels, with the present general-density prefix supplied in v164. |
| [Finding](#finding) | [Bilateral inverse comparison](../../claims/Yin_C_G0147_v161.md#recurrence) | Recurrence and reversal identity, comparison degrees and Taylor contact with the return, allowing other disk poles after checking the actual return pole separately. |
| [Finding](#finding) | [Rational generating series of the recurrence](../../ledger/Yin_L_G0462_v127.md#annihilator) | Reflection of the bilateral data and the half-mass constant in the rational antisymmetry identity. |
| [Finding](#finding) | [Finite Blaschke uniqueness](../../ledger/Yin_L_G0462_v121.md#unique) | Agreement of Schur functions through the degree of the comparison Blaschke product after clearing all disk poles. |
