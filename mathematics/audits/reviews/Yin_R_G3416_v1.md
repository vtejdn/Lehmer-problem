---
author: Yin
---

# Independent review of the simultaneous Mahler bound for rational interactions

## Finding

At 2027-01-01T18:46 UTC I found no mathematical gap in the full argument of [C1037 v1](../../claims/Yin_C_G1037_v1.md#statement).
Every sequence with vanishing maximum radial displacement has a subsequence of fixed or diverging arity, and the proof rules out both cases for the stated units.
The proof establishes (3) for units and (2) for the stated algebraic tuples, with constants uniform in the number of coordinates, the number and sizes of the factors, the exponent, the sign and the fields.
The conclusion concerns the largest total logarithmic measure in a solution with at least one nontorsion coordinate.
The proof gives no uniform positive lower bound for a prescribed nontorsion coordinate in an arbitrary such solution and makes no reduction from unrestricted Lehmer.
This is an intermediate proof review and supplies no Task verdict.

Sheng Yin is the record author.
I conducted this review as a separate Codex agent in an isolated context with no role in developing the proof.
I checked the working file `mathematics/claims/Yin_C_G1037_v1.md` with SHA-256 `8E48C04DE6D60766EA840E9F26D5BA45CB471B631ECF6A23201D93C12F2BAF29`.
I formed my initial findings from the candidate and the mathematical input in C904 v271 before consulting its decision, the relevant part of R2177 and the cited source evidence.
I used no development dialogue or author defense.

### Normalization and embeddings

Removing a power of the variable preserves the boundary modulus and gives a polynomial nonzero at the center.
At radius one the interior Jensen terms cancel the negative logarithms in the constant term, and boundary zeros contribute integrable singularities with zero correction.
This leaves the logarithm of the absolute leading coefficient and all positive root logarithms with multiplicity.
Both end coefficients of the primitive minimal polynomial of a nonzero number have absolute value at least one.
Their logarithms are each bounded above by the total measure, so a value below \(\log 2\) forces a unit.
For a unit the two sums of positive and absolute negative logarithms agree and each equals the total measure.
Thus (3) gives (2) with \(\delta=\min(\log 2,\eta_0)\), without dividing by the degree.

For a simple adjunction of degree \(d\) in characteristic zero a given embedding has exactly \(d\) extensions, one for each distinct root of the transformed minimal polynomial.
Hence full embedding averages count conjugates equally, including both members of each complex pair.
The product of the images of a nonzero integral element is a nonzero integer, giving (4).
If all images of a unit have modulus one, its powers have bounded degrees and uniformly bounded integral minimal polynomial coefficients, forcing repetition.
In particular a nontorsion unit has some image off the circle.

### The real parameters and the exponent

The three test values of the cubic have signs \(-,+,-\) for every \(s\ge1\).
The two small roots have product \(q=ab<a\), and the root product forces the last root to be \(1/q\).
The factor in the cubic quotient for this last root is \(1/U_q\), so the explicit power \(T^{1-g}\) leaves precisely \(T\) in (6).
The logarithm of \(R(T)/T\) given by that series has positive first coefficient and zero constant term.
In particular the winding is one and \(R\) cannot be a monomial.
The sum of \(a+b\) over all factors is bounded by \(3\sum_\ell s_\ell^{-1}/10\).
Bounding each shifted power by \(Q^t\) times the unshifted power and using \(q<a<b\) gives (5), including \(W_j\le3c_j\) and \(c_{j+t}\le2Q^tc_j\).
Repetitions and arbitrarily many factors preserve these estimates.

Each row has a nonzero left side, so all evaluated factors \(R(z_i/z_j)\) are finite and nonzero.
Reciprocity and \(R(1)=1\) give \(D^L=\epsilon^n\).
Every embedding preserves the rational equations.
At each image one uses the same ordered real roots to expand the same rational function on the annulus.
No embedding is required to preserve an ordering of algebraic roots, and no norm estimate is applied to the analytic coefficients \(c_j\).

The derivative error is at most \((3/5)e^{2\eta}/(1-Qe^{2\eta})\), with limiting upper bound \(3/4<4/5\).
At an embedding with nonzero radial displacement the zero sum of the \(u_i\) gives a positive maximum.
The radial differences from this maximum are nonnegative and sum to \(nu_i\), proving (7) for the common exponent.
Substitution in (6) gives \(Z^n e^{-H(Z)}/D\) for the row product, so the sign in \(F=Z^k e^H-\epsilon/D\) is correct.
The roots of \(P\) lie inside the annulus eventually and are simple by distinctness.
This justifies removal of the singularities of \(F/P\).

### Growing numbers of coordinates

For the reflected points the difference of the squared sides in the first kernel comparison is \((1-\rho)(1-\rho|w_iw_l|^2)\).
The second comparison is equality for opposite sides of the circle and follows from the disk identity for points on the same side, reflecting both if necessary.
Each off-diagonal difference \(z_i-z_l\) is a nonzero algebraic integer, so (4) applies to its log modulus even for unrelated conjugacy classes.
The diagonal contributes at most \(\log n/n\), the two radial factors cost at most \(2\eta\), and the kernel scaling costs at most \(-\tfrac12\log\rho\).
The resulting nonnegative energy selects a single set of embeddings of proportion at least \(1-\sqrt{\Delta}\).
On this set each fixed reflected moment tends to zero after division by \(n\), and the radial replacements for both signs cost \(o(1)\) per point.

The majorant \((r_0e^\eta)^j/j\) is summable uniformly on the tail for fixed \(r_0<1\).
Reversal therefore gives (9) with an error uniform for all \(u\ge u_0>0\), including unbounded \(u\).
Taking the upper limit of the logarithmic maximum divided by \(n\) on the unit circle gives at most every fixed \(u>0\).
Circle integration now bounds every coefficient by \(e^{o(n)}\).
The same moment estimates with \(Qe^{1/2+\eta}<1\) give the required \(o(n)\) bound for \(H\).

The maximum modulus argument for \(Z^{-m}f^N\) permits slopes of either sign and recovers the chord in logarithmic radius as \(m/N\) tends to its slope.
For \(F/P\) the midpoint exponent after restoring \(P\) is at most \(-n/20+o(n)\) since \(u=1/2\) and \(|k|\le4n/5\).
The disk in (10) misses zero, forcing \(k=0\) by winding.
The small logarithm of \(e^H/\gamma\) differs from \(H\) by a constant determined by its mean since \(H\) has zero mean.
This gives the stated factor four and exponential smallness of \(1-\gamma\).
The bound two on the omitted embeddings then forces this algebraic integer to vanish by (4).
Interpolation halfway to either boundary makes \(H=o(1)\) at all roots on the selected embeddings.
There \(e^{H(z_i)}=1\) forces \(H(z_i)=0\), so \(H/P\) extends across every root.

With \(t=9\lambda/10\) the margin is at least \((\log 5)/10-\eta\) and the tail ratio is at most \(5^{-1/10}e^\eta\).
The bound \(O(ne^t)\) on \(H\) and (9) give the midpoint factor \(e^{t-nt/2+o(n)}\) apart from \(O(n)\).
Recovering either moment costs at most \(j e^{j\lambda}\).
For \(j\le2n/5\) this gives exponent at most \((9/10-n/20)\lambda+o(n)\), uniformly even when \(Q\) tends to zero.
The remaining embeddings cost at most \(\log n+j\eta=o(n)\) in logarithmic size.
Both signs give integral sums because the coordinates are units, so (4) forces simultaneous vanishing throughout the indicated range.
Exponentiating at zero gives the two gaps and \(A_j=cP_{n-j}\) transfers them to opposite ends of \(P\).
A binomial would give \(z_i^{2n}=1\) for every \(i\).
Otherwise simultaneous inversion if needed exchanges \(P,A\), conjugates the reflected points and replaces \(H(Z)\) by \(-H(1/Z)\), preserving the selected embeddings and the root cancellations.

### The middle coefficients

In \(\log P(qZ)-\log A(q/Z)\) the negative powers have coefficients \(q^j\sum_i z_i^j/j\), with the positive sign in (8).
The gaps and the coefficient bound give deviations from one of size at most \(e^{o(n)}(qe^\tau)^r\), since \(Qe^\tau\le e^{1/4}/5\).
Both logarithms therefore agree with their expansions about value one by continuity from zero on the small disk.
The total error after summing the quadratic remainders is at most \(e^{o(n)+2r\tau}W_{2r}\), with \(W_{2r}\le3Q^rc_r\).
Thus the error remains relative to \(c_r\) even if \(g\) grows and \(c_r\) shrinks.
The factor \(Z^{n-r}/P\) costs at most \(e^{-r\tau+o(n)}\) on either contour, and the normalized absolute length for \(dZ/(2\pi iZ)\) is one.

I computed the two constant terms independently.
Inside, the index needed from \(1/P\) is \(j-(n-r)\), so only \(0,r\) contribute with values \(1,-P_r\).
This gives \(-c_{n-r}A_{n-r}+c_n A_nP_r=-cP_r(c_{n-r}-c_n)\).
Outside, \(cZ^{-r}/A(1/Z)\) requires index \(j-r\) from \(1/A\).
For \(r<j\le n-r\) this lies strictly between zero and \(r\), and at \(j=n\) it gives \(-A_{n-r}\) since \(n-r<2r\).
The result is \(cP_r(c_r-c_n)\), including when \(n=2r\).
Both contours are positively oriented and the full integrals agree by holomorphy.
Their linear terms differ by \(cP_r(c_r+c_{n-r}-2c_n)\), with the sum of the two error bounds giving the factor six.
Since \(2c_n\le4Q^{n-r}c_r\), division yields \(|P_r|\le12e^{o(n)}(Qe^{1/4})^r\) on the selected set.
Here \(r>2n/5\), and the omitted proportion times \(n(\log 2+\eta)\) is \(o(n)\).
This contradicts (4) for the nonzero integral coefficient \(P_r\).

### Fixed numbers of coordinates

For \(n=1\) the product equation already forces torsion.
For fixed \(n\), (7) bounds \(L\) and a subsequence fixes \(L,\epsilon,D\).
For fixed \(m\), every conjugate of the unit \(z^m\) has absolute logarithmic modulus at most \(\eta\sum_i|m_i|\).
Bounded degree along a subsequence bounds the integral coefficients, giving a constant further choice which must be torsion.
Diagonal selection over the countable characters thus gives the stated dichotomy.
A power fixed at a root of unity leaves only finitely many possible bases, proving saturation by the dichotomy.
If \(\Lambda=\mathbb Z^n\), the finitely many basis vectors would force all coordinates to be torsion eventually.
The rational orthogonal complement is therefore nonzero and each cross-group equality is a proper hyperplane there.
Avoiding finitely many such hyperplanes and clearing denominators gives \(v\) with distinct values on distinct groups and sum zero.

For (15) the phase of \(z^m\) is exactly \(x^m\), also for negative exponents.
I checked C904 v271 (3) with base \(\mathbb Q\) and degree \(d=d_m\).
For this unit the differences of distinct conjugates are nonzero algebraic integers in a common splitting field.
Averaging their logarithms by (4) of C1037 and subtracting the two radial terms costs at most \(2h(z^m)\) per ordered pair.
At \(1-1/d\) the squared reflected mean is bounded by \((2\log d+1)/d+2h(z^m)\) for \(d\ge2\).
Passing to phases costs at most twice the mean absolute logarithmic modulus, hence \(4h(z^m)\).
This gives the claimed constants, and \(3\log 2\) covers degree one.
Extension multiplicities give exactly the same mean over \(K\).
Off \(\Lambda\) the degree diverges and the height tends to zero.
On \(\Lambda\) translation fixes each character, so finite approximation gives (16) uniformly in \(w\).

For a nonnegative test function in (16) tending uniformly to zero on the phase tuples, integration in \(w\) makes the mean circle integral tend to zero.
Choosing an embedding whose integral is at most this mean and using compactness and continuity gives (17).
All within-group ratios are eventually fixed roots of unity before embedding.
Their joint images belong to a finite set and come from one field embedding, preserving vanishing and nonvanishing in (18).
The series tails for \(H_\sigma(\sigma z_i)\) are uniform by \(Qe^{2\eta}<1\) with fixed \(n\).
The limiting test function admits uniform trigonometric approximation by truncation, and raising to \(2L\) removes all images of \(\gamma\).
Each \((y_i w^{v_i})^k\exp H_i^*(y w^v)\) on the resulting circle takes values in a finite set and has winding \(kv_i\).
This forces \(k=0\) and then each continuous logarithm is constant.

For \(Q_*>0\) an index of maximal \(v_i\) gives only first terms at negative frequencies.
There is at least one positive difference, and the simultaneous return to an angular box of width below \(\pi/2\) makes every summand of (19) have positive real part.
For \(Q_*=0\) a common order of the ratios guarantees existence of \(h_0\).
The lower harmonics cancel in each group for both signs at the actual embedded tuples before any division or radial approximation.
Choose an extreme group different from one with a surviving sum.
At frequency \(h_0(v_C-v_i)\) the opposite terms have the wrong sign and the other groups have different exponents.
The surviving coefficient is nonzero for every admissible limit point by (18).
This contradicts constancy directly if \(c_{h_0}^*>0\), since all higher coefficients tend to zero.
Otherwise the relative tail in (20) is at most \(4ne^{2h_0\eta}(Qe^{2\eta})/(1-Qe^{2\eta})\).
The logarithms tend uniformly to zero and their exponentials have bounded order, so the logarithms eventually vanish exactly.
Only then is the fixed harmonic replaced by its phase value.
A fresh application of (17) forces all these harmonics to vanish on a circle, where the extreme-group argument still applies even if the limit point changes.

### Examples and scope

For odd \(n\) every row runs through the full set of \(n\)-th roots of unity and inverse pairing leaves only \(R(1)\).
For two coordinates I expanded \(x^4B_1^*(x^2)+B_1(x^2)\) and obtained the displayed coefficients and values \(-156,11319\).
The ordered roots of the cubic and its reciprocal are disjoint, excluding a zero denominator at the intermediate root.
For three coordinates I obtained \(339675\) at \(2\) and \(35631219-21829008\sqrt{10}<0\) at \(\sqrt{10}\).
The bound \(B_1(T)\le-90T^2+22T-1<0\) throughout \([2,10]\) excludes both numerator zeros and the equation excludes both denominator zeros.
Reciprocity supplies the inverse rows with the same signs, and the row at one in the triple is automatic.
Both cleared polynomials have leading and constant coefficients of absolute value one, and the real roots above one give distinct unit tuples with positive maximum measure.

Conjugates share a primitive minimal polynomial.
For an integer polynomial containing the entire tuple, reduction modulo each prime proves primitivity of a product of primitive factors, so the rational quotient by each minimal polynomial is integral.
Additivity and nonnegativity on the integral factors give the asserted maximum bound.
Projection loses simultaneous control of the other coordinates, and the annulus and derivative estimates use the fixed separation of the real parameters from the unit circle.

### Source evidence

The local records support the cited normalizations, Jensen formula, separability and attributions at the passages bound below.
I accept the centered formula with its recorded boundary treatment and the stated height convention.
The deduction of the root sum uses Hay59 after the Haar normalization from Den09.
The corrected interpretation of the electronic display in Hay59 is supported by the centered corollary and the recorded proof passages.
I checked the unit case of Kronecker and the annulus comparison within the candidate.
The selected C904 decision covers (3) and the phase check in R2177 agrees with the unit specialization above.
My source check used the cited local evidence without reopening the original publications or independently auditing their full proofs.
The review of C904 is confined to the indicated interface.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Plan](../../claims/Yin_C_G1037_v1.md#origin) | I checked how the two arity cases cover a hypothetical sequence. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G1037_v1.md#statement) | I checked the quantifiers, rational domain, nontorsion condition and both uniform conclusions. |
| [Finding](#finding) | [Units](../../claims/Yin_C_G1037_v1.md#units) | I checked the embedding counts, norm inequality and reduction from total measure. |
| [Finding](#finding) | [Factors](../../claims/Yin_C_G1037_v1.md#factors) | I checked the root intervals, reciprocal signs and estimates (5) and (6) for arbitrary repetitions. |
| [Finding](#finding) | [Exponent](../../claims/Yin_C_G1037_v1.md#radial) | I checked the product, derivative, exponent restriction and zeros in (7) and (8). |
| [Finding](#finding) | [Angular estimates](../../claims/Yin_C_G1037_v1.md#energy) | I checked the common set of embeddings, uniformity in (9) and coefficient bounds. |
| [Finding](#finding) | [Winding](../../claims/Yin_C_G1037_v1.md#winding) | I checked interpolation, the small logarithm, the norm step and removal of the zeros. |
| [Finding](#finding) | [Moments](../../claims/Yin_C_G1037_v1.md#moments) | I checked the varying radii, both signs through degree \(2n/5\), reversal and inversion. |
| [Finding](#finding) | [Middle coefficients](../../claims/Yin_C_G1037_v1.md#middle) | I checked both Laurent expansions, relative errors and the contradiction in (14). |
| [Finding](#finding) | [Characters](../../claims/Yin_C_G1037_v1.md#characters) | I checked the diagonal choice, saturation, separating vector and character averages. |
| [Finding](#finding) | [Rotation](../../claims/Yin_C_G1037_v1.md#rotation) | I checked the circle selection, joint images of the ratios and winding at fixed arity. |
| [Finding](#finding) | [Frequency](../../claims/Yin_C_G1037_v1.md#frequency) | I checked both limits of \(Q\), extreme groups and division in (20). |
| [Finding](#finding) | [Examples](../../claims/Yin_C_G1037_v1.md#examples) | I verified the torsion family, both cleared equations, endpoint signs and domains. |
| [Finding](#finding) | [Scope](../../claims/Yin_C_G1037_v1.md#limits) | I checked the orbit and divisibility consequences and the limitation under projection. |
| [Finding](#finding) | [Height convention](../../claims/Yin_C_G0904_v271.md#statement) | I checked the height and embedding convention used in the phase estimate. |
| [Finding](#finding) | [Phase estimate](../../claims/Yin_C_G0904_v271.md#phases) | I checked (3) for units over the rationals, the reflection inequalities and the multiplicities. |
| [Finding](#finding) | [Selected decision](../../claims/Yin_C_G0904_v271.md#decision-rank-over-the-coefficient-field) | I verified the selection of the relative phase argument at this version. |
| [Finding](#finding) | [R2177](Yin_R_G2177_v1.md#finding) | I compared the prior independent check of the averaging and phase costs in (3) and (4) after my initial findings. |
| [Finding](#finding) | [Den09 edition](../literature/Den09/Yin_U001.md#den09-u001) | I verified the identification of arXiv 0905.0604v1. |
| [Finding](#finding) | [Den09 normalization](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the recorded Haar probability and natural logarithm conventions for §1, pp. 1–2. |
| [Finding](#finding) | [Root sum](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the recorded deduction with the leading coefficient and boundary roots. |
| [Finding](#finding) | [Hay59](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked applicability of the centered formula (1.2) in the TIFR electronic edition, Part I, §1.2, pp. 3–4. |
| [Finding](#finding) | [Smy08 edition](../literature/Smy08/Yin_U001.md#smy08-u001) | I verified the recorded scope of arXiv math/0701397v2, §§1–4, pp. 322–327. |
| [Finding](#finding) | [Smy08 conventions](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I checked the primitive polynomial and degree convention and the scope of Kronecker on p. 322. |
| [Finding](#finding) | [Mil22 edition](../literature/Mil22/readme.md#editions) | I identified the 2022 Kea Books pagination. |
| [Finding](#finding) | [Mil22 separability](../literature/Mil22/readme.md#finite-splitting-field) | I checked the characteristic zero input to the extension count at Proposition 2.24, p. 37. |
| [Finding](#finding) | [MRV07](../literature/MRV07/readme.md#circles) | I checked the attribution recorded for report A502, Theorem 1.1, p. 3. |
