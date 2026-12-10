---
author: Yin
---

# Review of positive logarithmic tails on Farey grids

On 2026-12-10T20:27 UTC I independently reviewed the three sections of the completed G0147 version 33 candidate and checked its use of the published Erdélyi–Lubinsky theorem.
I did not participate in developing this candidate or in preparing the EL07 source record.
I checked the directly used assertions of the project sources and the published large-sieve statement at its point of use.

<a id="finding"></a>
## The global and local transfers preserve the shift and yield the stated sparse-parent tails

On the unit circle each linear factor with an interior root \(\alpha\) has modulus \(|1-\bar\alpha z|\), and an exterior root contributes \(|\alpha||1-z/\alpha|\).
The logarithm therefore has the indicated factorization with a real additive constant, also for a zero root.
Poisson convolution multiplies the \(n\)-th Fourier coefficient by \(r^{|n|}\), which replaces \(w\) by \(rw\) in \(\log|1-wz|\) through the logarithmic Fourier series, including \(|w|=1\) in \(L^1\).
For \(|z|=1\), \(|w|\le1\), the difference \(|1-rwz|^2-r^2|1-wz|^2=(1-r)(1+r-2r\operatorname{Re}(wz))\) is nonnegative.
Thus the pointwise upward allowance after summing is \((d/b)\log(1/r)\).
At \(r=1-M^{-2}\) this is at most \(2d/(bM^2)\) for \(M\ge2\).
A finite nonnegative nondecreasing convex function has a finite limit at \(-\infty\), so the upward inequality and Jensen apply at boundary zeros with the stated convention.
It is bounded on the upper range of the circle logarithm for each fixed nonzero input polynomial.

Distinct Farey nodes have circular separation at least \(M^{-2}\) by the integer numerator of a difference of reduced fractions, including across the endpoints of the period.
At \(h=M^{-2}\) the kernel is bounded by a constant times \(h/(h^2+x^2)\), so the separated sum is \(O(1/h)\) by the convergent sum over the annuli of width \(h\).
There are \(Z_M\asymp M^2\) points including the origin once.
Convolution against the full uniform grid or its restriction to an arc consequently has bounded density.
Outside the \(v\)-neighborhood of that arc every contributing kernel is at most \(O(h/v^2)\), giving the second term of (2) multiplied by the restricted mass \(\sigma_M(I)\).
Integrating the nonnegative majorant proves both global and local statements with absolute implied constants.

I read Theorem 1.1 and its potential and discrepancy conventions on printed page 731 of the 2007 journal edition, as well as Examples 1 and 2 on pages 732–733.
At 20:31 UTC I also compared the registered EL07 source unit and its edition locator with these passages.
The theorem permits a positive compactly supported root measure of mass \(\kappa>0\) and positive additive shift \(\alpha\), with multiplier \(1+8\kappa\Delta/\alpha\).
The value \(|Q|^{1/b}\), multiplied by the constant needed to translate the logarithm, has mass \(\kappa=d/b\).
Every Farey gap of length \(l\ge h\) splits into \(\lceil l/h\rceil\) equal gaps of length between \(h/2\) and \(h\).
Taking right-endpoint weights equal to these lengths in turns gives discrepancy at most \(h\), by telescoping cumulative weights measured from zero, with the node at zero represented at the end of the period.
Each original node then has weight at least \(h/2\gg1/Z_M\).
With \(\alpha=2\kappa h\) the theorem recovers (1) by discarding the added nonnegative terms.
Constants \(d=0\) satisfy the global bound directly.
Example 1 covers the positive part and positive powers of the potential, and Example 2 treats interval-length weights.
This attribution is at statement scope for the global estimate. [Erdélyi and Lubinsky, journal edition](https://doi.org/10.4153/CJM-2007-032-x)

For the conductor bound the elementary inequality \(x_+\le(x-\beta)_++\beta\) gives (3), without loss of a growing multiplicative factor on the degree term.
The totient cardinality estimate yields \(|E|\ll(\sum_{m\in E}\varphi(m))^{1/2}\).
Dividing by \(\lfloor M\rfloor\), using \(Z_M\asymp M^2\), proves \(w_\#(E)\ll\sqrt{w_\varphi(E)}\).
Since each \(\varphi(m)/m\le1\) and their sum is comparable to \(M\), the harmonic weight is at most a constant times the counting weight.
Consequently \(\gamma M\) high orders contribute \(\gg\gamma^2 T\) to the left of (3).
For nonzero integer resultants \(H^+-H^-\) is their nonnegative normalized log norm, giving the claimed one-sided upper bounds for the negative means as well.

The sparse-parent source controls the maximum coefficient by \(\exp(\mu+24s^2)\); summing at most \(s\) coefficients gives the stated uniform circle supremum bound.
The exact torsion-coset layers, including multiplicities, yield at most \(J_s\) binomial logarithms with coefficients \(+1\) or \(-1\) after expanding inclusion–exclusion with repetitions.
A rotation and a positive integer power of the variable preserve the distribution of each under Haar probability.
For an individual summand the absolute exponential moment is finite at every exponent below one by integrability of \(|t|^{-\tau}\) near its zero.
Applying Hölder to at most \(J_s\) summands with \(c_sJ_s\le1/2\) bounds the requisite exponential moment of the complete cyclotomic logarithm, with unit moment for the empty list.
Since monomial removal has zero circle logarithm, the pointwise positive deviation of the quotient above \(\mu\) is bounded by \(24s^2+\log s+|\log|C_A||\) almost everywhere.
This gives (7) with no restriction on coefficient sizes or the degree of the sparse parent.

For each positive \(a\), the absolute value of the full monic powered polynomial is the product of the parent values over all \(a\) preimages on the circle.
Dividing the logarithm by \(a\) therefore gives a fiber average with multiplicities, and Jensen for \(x\mapsto\exp(c_s x_+)\) transfers (7) to that average.
The first section applied with \(b=a\) gives the Farey shift \(\beta=2d/(aM^2)\) in the degree of the quotient.
For \(s_0=\mu+\beta\ge0\), \(g_+\le s_0+(g-s_0)_+\).
Taking one primitive-orbit average and then the exponential bounds \(\exp(c_s[\langle g_+\rangle-s_0]_+)\) by \(\langle\exp(c_s(g-s_0)_+)\rangle\).
Markov gives (6) for \(w_\varphi\), and transfer to the other weights allows a halving of \(c_s\).
Removal of all the torsion roots and all zero roots ensures the full powered resultants are nonzero integers, even when the powered conjugates are repeated.
Thus the upper tails for the two signs and the union bound for a prescribed finite list have the stated scopes.

For \(a=1\) and \(M=L\sqrt{d\log(2d)}\), the shift is bounded and tends to zero.
Choosing a constant threshold in (6) gives any fixed positive exceptional fraction at bounded \(\mu\) and fixed \(s\).
In particular a retained proportion strictly above \(2/3\) contradicts the diverging simultaneous lower bounds on at least \(1/3-o(1)\) of the conductors along the fixed-target sequences in version 23.
This excludes bounded least support on every infinite subsequence of those minima and requires the represented positive-measure factor to be the entire noncyclotomic quotient.
I found no gap in the three sections at their stated scope.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Global and local transfer](../../claims/Yin_C_G0147_v33.md#transfer) | Reflection and Poisson majorant, exact shift, Farey separation, localized error and global large-sieve attribution. |
| [Finding](#finding) | [Conductor bounds](../../claims/Yin_C_G0147_v33.md#conductors) | Positive means, lower estimate with the squared counting fraction and transfer among three probability measures. |
| [Finding](#finding) | [Complete sparse quotient](../../claims/Yin_C_G0147_v33.md#sparse) | Exponential moments, all positive powers with their original multiplicities, sign transfer and consequence for the fixed-target families. |
| [Finding](#finding) | [Separated Poisson kernels](../../claims/Yin_C_G0911_v18.md#sampling) | Uniform annular summation, converted to turns. |
| [Finding](#finding) | [Conductor normalization](../../claims/Yin_C_G0147_v21.md#window) | Ordinary and harmonic totient total masses. |
| [Finding](#finding) | [Weighted large sieve](../literature/EL07/Yin_U001.md#el07-u001) | Published Theorem 1.1 and Examples 1–2 at statement scope, mesh and additive shift in the global specialization. |
| [Finding](#finding) | [Totient cardinality estimate](../../claims/Yin_C_G0147_v23.md#density) | Square-root conversion of ordinary totient mass to number of conductors. |
| [Finding](#finding) | [Sparse coefficient bound](../../claims/Yin_C_G0345_v330.md#division) | Control of the supremum of the sparse integer parent. |
| [Finding](#finding) | [Torsion cosets](../../claims/Yin_C_G0345_v330.md#cosets) | Exact finite unions and their binomial intersections. |
| [Finding](#finding) | [Multiplicity layers](../../claims/Yin_C_G0345_v330.md#multiplicity) | Uniform number of signed binomial logarithms after complete cyclotomic extraction. |
| [Finding](#finding) | [Power folding](../../claims/Yin_C_G0917_v7.md#transfer) | Normalized Haar fiber averages on full root lists. |
| [Finding](#finding) | [Interval criterion](../../claims/Yin_C_G0147_v23.md#interval) | Exclusion of bounded support along its conditional fixed-target minima. |
