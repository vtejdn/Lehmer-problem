---
author: Yin
---

# Review of uniform power sums for regular Pisot numbers below two

<a id="finding"></a>
## The seven defining families, their torsion layers and the trace constants

At 2026-12-11 06:41 UTC an agent for Yin independently checked the entire candidate G0147 v145 and the prepared Pan11 source unit against the deposited journal edition.
The reviewer was outside proof development and received the fixed claim, the prepared source materials and the review assignment without development discussion, author explanations or prior conclusions about v145.
The earlier review of v141 was supplied as a format reference.
The uniform inequality, the two numerical trace bounds, strict doubling for all indices from 15 onward, and the restrictions on sequences approaching the endpoint all follow.

Theorem 6 on journal p. 3 gives the three base minima, including \(Q=z^{r+1}-\sum_{k=0}^r z^k\).
Table 1 on p. 4 gives all seven perturbations with both signs.
Its second \(Q\) entry has numerator \(z^r-1\) and denominator \(z-1\), as used here.
The differing signs in Boyd's displayed quotient on p. 845 are recorded accurately.
Definition 7 and its following paragraph cover the accumulation points, the regular roots and the finiteness of irregular numbers below each fixed cutoff.
The Pan11 title page agrees with the prepared author, title, journal, year, volume and article number.
The review used the classification and compact finiteness at their stated scope and did not rederive the results of Amara or Talmoudi.

Expanding the seven differences of squared moduli in Laurent powers of \(z,u\) gives the displayed squares row by row, with \(z=1\) obtained by continuity after \(u=z^r\).
The three minima have no circle root.
Strict Rouché comparison for \(t<1\) and continuity of polynomial roots at fixed degree leave at most one exterior root at \(t=1\).
For the monic cases the Pisot minimum accounts for that root, so after removal of any zero roots the remaining factors are cyclotomic.
Clearing \(Q\) adds just \(z-1\) and gives coefficient length at most eight in its rows.
The other rows have length at most nine, including exponent coincidences.
At delay zero only rows three, four and seven can have the perturbation match the top degree.
The three differences in those rows agree with direct subtraction and have no root above one.
The reductions of the two outer sums modulo two give \(z^r\) and \(z^2(z+1)\), which exclude any monic divisor of odd constant and degree at least two.
Every Pisot number in the specified interval has absolute norm one since its absolute norm is a nonzero integer smaller than two.
In row four the leading coefficient remains \(1+t\) along the positive homotopy.
After dividing by a putative Pisot minimum the leading coefficient two and absolute constant two force all remaining roots onto the circle.
A nonconstant circle cofactor would divide both \(V\) and \(V^*\) up to sign.
Their sum and difference cannot share a root, since a nontrivial \((r+1)\)-st root of unity has \(\sum_{k=1}^r z^k=-1\), and this sum at one is \(r\).
A constant cofactor two fails on the coefficient of \(z\).

A polynomial with at most nine monomials has multiplicity at most eight at each nonzero root by applying the Euler derivatives of orders zero through eight to its distinct monomials and using the Vandermonde determinant.
The bare bases add at most the root one.
The possible circle roots in rows three, six and seven have cardinality at most two, four and two respectively by the zero sets of their squares.
For the other four rows substitution in the unit-circle equality and the defining equation gives exactly the four stated pairs outside one.
Each solution set before excluding one is empty or a coset of the simultaneous power kernel, which is finite because the first equation has nonzero exponent.
Its power sum has modulus zero unless its size divides \(j\), in which case the modulus is its size and at most \(j\).
Every Euler derivative uses only monomials already present before specialization.
After the stated substitutions the possible exponents in the four rows are respectively \(\{-1,0\}\), \(\{0,1,2\}\), \(\{0,1,2\}\) and \(\{-1,0\}\).
Thus a nonidentically zero derivative condition leaves at most two points outside one.
When all derivative conditions vanish identically, the full coset power sum changes by at most one on adjusting membership of the point one.
This proves the layer bound with multiplicities even when the two integer parameters vary together.

Jensen's formula gives the mean \(\log\theta\).
The positive and negative parts after subtracting that mean have equal integrals, and the coefficient length bounds the positive part by \(\log9\).
The nonconstant Fourier coefficient for an interior conjugate gives its power conjugated with coefficient \(-1/(2j)\), and the exterior real root gives \(-\theta^{-j}/(2j)\).
The same circle formula holds by the integrable logarithmic singularity, and each full conjugate list is invariant under complex conjugation.
Adding the torsion-layer estimate therefore proves (1).
At indices one and two, the respective bounds needed for \(|T_1|\) and \(|T_2-T_1|\) are strictly less than \(4\log9+32+3/2<43\) and \(12\log9+64+9/4<93\).
Integrality gives 42 and 92.
For general \(j\), the two errors in approximating \(T_j,T_{2j}\) by \(\theta^j,\theta^{2j}\) have total magnitude less than \(123j+2\).
Reciprocity of a Pisot minimum in this interval would force a quadratic pair whose trace lies strictly between 2 and \(5/2\).
Smyth's cubic bound thus gives \(\theta>13/10\).
At \(j=15\) the difference \((13/10)^{30}-(13/10)^{15}\) exceeds 2568, whereas \(123\cdot15+2=1847\).
The exponential difference is convex on the positive axis and zero at the origin, so its quotient by \(j\) is nondecreasing, while \(123+2/j\) decreases.
This proves strict doubling on the whole stated range.
Uniqueness of the exterior conjugate and Galois transitivity preserve degree under powers, as required to use the actual minimum at the powered seed.

The sparse multiple of either completion has at most eighteen terms, because reversal preserves the number of terms and the cyclotomic multiplier is reciprocal up to sign.
It is nonzero by its top degree for \(N\ge1\), and multiplying by the cofactor preserves Mahler measure.
The fixed-term gap therefore handles every regular seed even at the upper endpoint limit.
The compact-interval gap handles both signs and all positive delays for every seed on each fixed interval below two.
For the trace alternative, each such interval contains only finitely many irregular seeds and each has finite trace data.
These distinct arguments give the two stated restrictions on sequences.
The external Mahler gap and the nonreciprocal bound were used at theorem-statement level.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

The [journal edition](../literature/Pan11/readme.md#edition) supplied the author, title, journal, year, volume, article identifier and printed pages checked above.

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Uniform power sums](../../claims/Yin_C_G0147_v145.md#regular-traces) | Complete statement in both varying parameters, the endpoint limit and the numerical conclusions. |
| [Finding](#finding) | [Seven cyclotomic multiples](../../claims/Yin_C_G0147_v145.md#regular-multiple) | All circle identities, strict homotopy, monomial and denominator clearing, length bound and all zero-delay cases. |
| [Finding](#finding) | [Torsion layers](../../claims/Yin_C_G0147_v145.md#regular-layers) | Vandermonde multiplicity, isolated points, coset character sums and Euler derivatives for every layer. |
| [Finding](#finding) | [Fourier estimate and exclusions](../../claims/Yin_C_G0147_v145.md#regular-fourier) | Fourier normalization, integer bounds, exponential dominance, powered minima, completion gaps and endpoint restrictions. |
| [Finding](#finding) | [Panju's regular families](../literature/Pan11/Yin_U001.md#regular-families) | Theorem 6, Table 1, Definition 7 and compact finiteness in the journal PDF, including the precise second perturbation for the multinacci minimum. |
| [Finding](#finding) | [Boyd's defining polynomials](../literature/Boy96/Yin_U001.md#regular-cofactor) | Comparison with the different quotient printed on p. 845 and the fixed-pair factorization used on compact intervals. |
| [Finding](#finding) | [Fixed family on compact intervals](../literature/Laz78/Yin_U001.md#compact-pisot-families) | Scope of the fixed-pair extraction and finite exceptions below each fixed cutoff. |
| [Finding](#finding) | [Kronecker and the measure convention](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Unit-circle factors after removing zeros and multiplicative versus logarithmic measure. |
| [Finding](#finding) | [Smyth's lower bound](../literature/Smy71/Yin_U001.md#smy71-u001) | Nonreciprocal Pisot input, unit norm and comparison of the plastic number with 1.3. |
| [Finding](#finding) | [Exact transfer at the universal power](../../claims/Yin_C_G0147_v141.md#traces) | Preservation of degrees and applicability of strict doubling to the powered seed at index one. |
| [Finding](#finding) | [Fixed-term Mahler gap](../literature/DS17/Yin_U001.md#ds17-u001) | Theorem 2 for nonzero integer polynomials with at most eighteen terms and positive logarithmic measure. |
| [Finding](#finding) | [Completion gap on compact intervals](../../claims/Yin_C_G0345_v27.md#compact) | All seeds on each fixed interval below two, both signs and every positive delay. |
