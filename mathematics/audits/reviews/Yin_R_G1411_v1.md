---
author: Yin
---

# Review of the quadratic form and endpoint at fixed Pisot seed norm

<a id="finding"></a>
## The integral form has squared lengths at least four

At 2026-12-11T08:09 an agent for Yin independently checked the entire statement and proof of G0147 v157, including the equality profile and both signed completions.
The reviewer took no part in developing the proof and received the fixed argument and its review assignment without proof-development discussion, author explanations or an earlier finding on v157.
The stated lower bound holds on every sequence covered by the hypotheses.
The construction at the upper seed endpoint gives returns of measure one, while existence of a sequence approaching it with strictly positive measure excess remains open in this argument.

At fixed \(q\), a linear seed is fixed, and every fixed seed has only two delay-one measures.
Each possible measure greater than one can occur only finitely often along the given convergent sequence.
For the nonlinear seeds the opposite sign has measure greater than the seed itself, and the matched sign has a single simple positive exterior root whenever the measure exceeds one.
Closedness of the Pisot set separates the seeds from one, and the two-point estimate bounds them from above for fixed \(q\).
The compactness theorem therefore applies to distinct seeds along each convergent subsequence.
Their signed quotients have constant \(q\) and their derived limit has a simple pole at \(1/x\) and strict modulus loss on an arc.

In the pole-removal argument at delay one, the disk map at the interior fixed point has degree at least two for every remaining seed.
The positive angular derivatives at the circle solutions give positive kernel weights for \(K_i\).
The difference from the unit normalization enters through \(J_i'(0)=-2q\), giving \(K_i(0)=(\tau_i+\tau_i^{-1})/2+q\).
Twice the limiting Herglotz measure consequently has mass \(2(q+1)\), and its nonzero-index moments are the stabilized integer coefficients of \(K\).
The strict boundary loss gives positive density on an arc.
The finite coset decomposition of the integer Fourier–Stieltjes transform on \(\mathbb Z\) identifies its absolutely continuous part as a symmetric integral Laurent polynomial \(D\).
Indeed each singleton contributes a monomial and every other coset gives a measure on a finite annihilator.
Positivity of the measure gives nonnegativity of the continuous density everywhere.

The bounded coefficient sequence of the rational \(K\) has finitely many recurrence states, hence an integral generating function with denominator \(1-z^h\) for some \(h\).
In reduced form the denominator has constant one and measure one.
The unreduced polynomials representing \(F\) satisfy \(Q+zA=(1-z)^2l\) and \(\gcd(A,l)=1\), so their common factors have measure one.
The defect identity identifies their squared-modulus difference with \(|1-z|^2|l|^2D\) almost everywhere on the circle, hence as a Laurent polynomial.
Every circle zero of the denominator cancels by the boundary modulus inequality.
The reduced pole and constant normalization thus meet the width formula, giving \(w(F)=M(D)\).
At width one the fixed-profile completion theorem provides cyclotomic multiples of bounded support for the actual late seeds, at any positive numerator constant.
Reversal gives the same type of bound for their returns, contradicting the fixed-support gap on this subsequence.

For any integral Laurent test, symmetry makes the off-diagonal terms occur twice, and the even mass makes the diagonal term even.
The positive density on an arc gives strict positivity.
If the squared length were two, the continuous contribution \(V=D|U|^2\) would have positive integral mean at most two and \(M(V)>1\).
At mean one strictness of the Fourier coefficient bound forces \(V=1\).
At mean two the finite symmetric Laurent classification leaves two possibilities up to the frequency and sign.
The squared binomials have measure one, and a constant product \(V=2\) forces \(U\) to be a scalar monomial by invertibility over the rational Laurent ring.
Its integer scalar then makes its squared length at least the mass \(2(q+1)\).
This excludes squared length two for every test, including Laurent shifts.

The two binomial tests give \(|a_j|\le2q\).
Evaluation at the removable point \(1/x\) gives \(K(1/x)=x-1\), whence \(x^2-(q+3)x+2-q\le0\).
Equality at the larger root forces every positive-frequency coefficient to equal \(2q\).
Inverting this power series gives the asserted pair \(A,Q\), whose defect has width two and whose only possible common zero is excluded by \(Q(1)=-2q\).
The denominator has its second zero outside the circle when \(q=1\) or \(q>2\), and at \(q=2\) it is \(1-5z\).
Rouché's theorem with the shrunk high term bounds the strict disk count by one in the unshrunk \(Q_t\).
Uniform convergence near the simple zero of \(Q\) gives a simple positive zero there at which \(A_t\) is nonzero, since \(A(1/x_q)\ne0\).
On the circle the defect allows only the root one, which cannot be a conjugate of the exterior root.
The monic reversal \(sA_t\) therefore has a Pisot factor with a cyclotomic complement.
The complement has constant of absolute value one, leaving norm \(q\) for the Pisot root, and its reversal sign leaves exactly the normalized quotient \(A_t/Q_t\).

The difference from \(A/Q\) is \(s z^t\Delta/(Q_tQ)\) with \([z^{-2}]\Delta=2\), so the first discrepancy equals \(2s\) at index \(t-2\).
This realizes distinct seeds with both extreme departures at each sufficiently large index.
Reversing the identity \(Q+zA=(1-z)^3\) in the high term gives \(Q_t+zA_t=(1-z)^3(1-sz^{t-2})\), placing the matched return entirely on the unit circle.
At width two the endpoint distances in Boyd's coefficient interval both tend to two and the length of the next interval tends to zero after either admissible extreme choice.
All subsequent lengths are nonincreasing, so the exhibited integral continuation for each extreme is unique.
Compactness and the unique equality profile give convergence to that profile along any proposed sequence at the endpoint.
Its positive-excess returns exclude both extreme continuations and its first discrepancies must eventually have magnitude one.
External compactness, width, interval, transform and measure-gap results were used at their recorded statement and application depths.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Fixed-norm quadratic form](../../claims/Yin_C_G0147_v157.md#minimum) | Whole statement, fixed norm, both signs, all integral Laurent tests, evenness and lower bound, moment cap and upper seed bound. |
| [Finding](#finding) | [Limiting density](../../claims/Yin_C_G0147_v157.md#density) | Compactness and sign reduction, Herglotz normalization, coset decomposition, rational denominator, reduced defect and exclusion of width one. |
| [Finding](#finding) | [The squared length bound](../../claims/Yin_C_G0147_v157.md#form) | Continuous mass one or two, factorization of the constant case, binomial tests, pole evaluation and necessity of coefficientwise equality. |
| [Finding](#finding) | [Equality profiles](../../claims/Yin_C_G0147_v157.md#endpoint) | Exact quotient and defect for every norm, disk and circle roots, normalization, both reciprocal completions, measure-one returns and conditional exclusion of extreme departures. |
| [Finding](#finding) | [Unit seed interval](../../claims/Yin_C_G0147_v155.md#interval) | Comparison with the fixed unit endpoint. |
| [Finding](#finding) | [Exterior root and sign](../../claims/Yin_C_G0147_v76.md#completion) | Opposite-sign lower bound, linear exception and unique positive exterior root at the matched sign. |
| [Finding](#finding) | [Two-point seed bound](../../claims/Yin_C_G0147_v76.md#endpoint) | Boundedness of the seed when the norm is fixed and the return measure tends to one. |
| [Finding](#finding) | [Compactness and derived functions](../literature/BM96/Yin_U001.md#bm96-u001) | Closed Pisot set, bounded pole parameter, meromorphic compactness, continuity of the pole and boundary loss on a derived quotient. |
| [Finding](#finding) | [Delay-one Herglotz measure](../../claims/Yin_C_G0147_v155.md#measure) | Positive residues and kernel cancellation after replacing the unit numerator constant by \(q\). |
| [Finding](#finding) | [Integer transform decomposition](../../claims/Yin_C_G0345_v11.md#classification) | Inverse transforms of singleton and other cosets in the absolutely continuous and singular parts. |
| [Finding](#finding) | [Integer Fourier–Stieltjes theorem](../literature/San20/Yin_U001.md#fourier-stieltjes) | Finite signed coset decomposition on the discrete group of integers. |
| [Finding](#finding) | [Delay-one defect identity](../../claims/Yin_C_G0147_v155.md#moments) | Eventually periodic denominator, common cyclotomic divisor and defect after inversion of the limiting \(K\). |
| [Finding](#finding) | [Width formula](../../ledger/Yin_L_G0462_v116.md#width) | Reduced pole, absence of a circle pole, harmless common factors and multiplicative width. |
| [Finding](#finding) | [Width-one completions](../../ledger/Yin_L_G0462_v116.md#completions) | Bounded-term multiples of the actual late Pisot minima at a fixed derived function with positive numerator constant. |
| [Finding](#finding) | [Fixed-support gap](../literature/DS17/Yin_U001.md#ds17-u001) | Positive measure excess excluded for uniformly bounded support after cyclotomic multiplication. |
| [Finding](#finding) | [Mean-two classification](../../claims/Yin_C_G0403_v1.md#integer-mean-two-classification) | Exhaustive alternatives for a finite nonnegative symmetric Laurent polynomial with integer coefficients and mean two. |
| [Finding](#finding) | [Reversed completions at an endpoint](../../claims/Yin_C_G0147_v155.md#endpoint) | Identity for the first discrepancy and actual Pisot factor in the two signed completions. |
| [Finding](#finding) | [Kronecker's theorem](../literature/Smy08/Yin_U001.md#smy08-u001) | All monic complementary factors with nonzero constant and closed-disk roots are cyclotomic. |
| [Finding](#finding) | [Boyd coefficient intervals](../literature/Boy78/Yin_U001.md#narrow-branches) | Width, limiting endpoint distances and next-interval length at a fixed associated function. |
| [Finding](#finding) | [Extreme continuations](../../ledger/Yin_L_G0462_v117.md#extreme) | At width two either admissible extreme departure at a sufficiently large index has at most one integral continuation. |
