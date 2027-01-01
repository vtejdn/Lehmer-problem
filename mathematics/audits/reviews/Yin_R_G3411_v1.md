---
author: Yin
---

# Independent review of the simultaneous Mahler measure bound in C1037 v1

## Finding

At 2027-01-01T18:39 UTC I found the full argument of [C1037 v1](../../claims/Yin_C_G1037_v1.md#statement) sound under its stated hypotheses.
The proof gives an absolute lower bound for the largest absolute logarithmic displacement over all coordinates and embeddings of a unit solution containing a nontorsion entry.
It follows that the maximum of the total logarithmic Mahler measures has an absolute positive lower bound for every allowed solution with a nontorsion entry.
I found no unresolved mathematical or source issue affecting either conclusion.
This is an intermediate proof review and makes no Task decision.

Sheng Yin is the human record author.
I worked in a separate, isolated Codex context and had no role in developing or repairing the proof.
I checked the entire working file `mathematics/claims/Yin_C_G1037_v1.md` with SHA-256 `8E48C04DE6D60766EA840E9F26D5BA45CB471B631ECF6A23201D93C12F2BAF29`.
The assignment supplied the object, scope, objective, startup facts and review requirements.
I formed my initial findings from the candidate and the cited mathematical arguments with assessment histories excluded.
Only then did I consult the selected phase estimate decision, the corresponding portion of R2177 and the source inspection records.
I received no proof-development dialogue or defense.
The finding covers the mathematics at this hash and the input interfaces identified below.

### Measures, units and the interaction factors

I accept the centered Jensen formula at the scope recorded for Hay59.
After removing the zero roots, the polynomial is analytic across the closed unit disk and has nonzero center value.
Adding the interior corrections to the logarithm of its absolute constant term leaves the logarithm of the absolute leading coefficient and the positive root logarithms with multiplicities.
Boundary zeros have integrable singularities and zero correction.
This uses the Haar probability convention of Den09 and the degree divisor of Smy08 for height.

For a nonzero algebraic number both end coefficients of the primitive minimal polynomial have absolute value at least one.
Their logarithms are each bounded above by the total measure, so a measure below \(\log 2\) makes both absolute values one.
For units the two sums of positive and absolute negative conjugate logarithms coincide with the total measure.
Thus a counterexample sequence to (2) would give one to (3), and the stated minimum of \(\log 2\) and \(\eta_0\) works.
Separability gives the extension count at each adjunction, hence equal multiplicities in every subfield and the norm inequality (4).
The finite coefficient argument for powers of a unit of modulus one at every embedding proves torsion, so some embedding has nonzero radial displacement.

The cubic has signs \(-,+,-\) at the three test points and root product one.
The third root \(1/q_\ell\) contributes \(1/U_{q_\ell}\) to its quotient.
The inequalities \(q_\ell<a_\ell<b_\ell\) and \(\sum_\ell(a_\ell+b_\ell)\le 3/10\) give the lower and upper bounds in (5) with repetitions allowed.
Dropping the negative terms gives \(c_{j+t}\le Q^t\sum_\ell(a_\ell^j+b_\ell^j)\le 2Q^tc_j\).
The unsigned sum satisfies \(W_j\le3c_j\) and shifts without that loss.
These estimates control the sums even for unbounded \(g\).
The net power of \(T\) in (6) is one, so a monomial would have winding one and would force the exponential factor to be constant.
The logarithm has a nonzero first harmonic, ruling this out.

Reciprocity and \(R(1)=1\) give \(D^L=\epsilon^n\), already excluding \(n=1\) for the asserted nontorsion case.
At an embedding with nonzero radial displacement the zero sum of radial logarithms gives a positive maximum.
For all ratio radii the derivative error is bounded by \((3/5)e^{2\eta}/(1-e^{2\eta}/5)\), which tends to \(3/4\).
The displacements from the maximal entry are nonnegative and sum to \(nu_i\), giving (7) for the common exponent.
Substitution of \(Z/z_i\) into (6) gives the product \(Z^n e^{-H}/D\) with the sign in (8).
Every embedded root lies inside the stated annulus eventually, and distinctness makes all the singularities of \(F/P\) there removable.

### Growing numbers of coordinates

For two points on opposite sides of the unit circle the factor \(|1-w_i\overline{w_l}|\) equals \(|z_i-z_l|/(M_iM_l)\).
On the same side the disk identity bounds the distance after reflection, and inserting \(\rho\) costs at most \(-\tfrac12\log\rho\) per ordered pair in the negative logarithm.
Even coincident reflected points cause no problem since the original differences are nonzero algebraic integers.
Applying (4) to those differences before summing, bounding the two normalizing logarithms by \(2\eta\) together and charging the diagonal \((\log n)/n\) gives the stated \(\Delta\).
The energy is nonnegative, so discarding at most \(\sqrt\Delta\) of the embeddings controls every fixed reflected moment on the same selected set.
For fixed powers the radial replacements cost \(o(1)\) per point in either direction.

On a fixed inner disk the normalized logarithm series have a common summable geometric majorant.
Reversal therefore gives (9) with an error independent of \(u\ge u_0>0\), even as \(u\) grows.
For every fixed \(u>0\) the upper limit of \(n^{-1}\log\sup_{|Z|=1}|P|\) is at most \(u\), which yields the subexponential circle and coefficient bounds for both polynomials.
The geometric majorant for \(H/n\) on the first closed annulus follows from \(Q\le1/5\) and (5).

The integer powers in the interpolation argument approximate either sign of the chord slope and are single valued on the annulus.
All the circles used lie strictly inside the domain of holomorphy.
At \(u=1/2\) the two numerator costs for \(F\) sum to \(u|k|+o(n)\), while the denominator supplies \(nu+o(n)\).
At radius one this leaves at most \(-n/20+o(n)\) in the logarithmic upper bound after restoring \(P\).
The curve \(Z^k e^{H(Z)}\) on the unit circle lies in a disk about \(\gamma\) missing zero, so its winding vanishes.
The single valued logarithm of the exponential factor leaves exactly \(k\) as the winding, including for negative \(k\).

With \(k=0\) the small logarithm of \(e^H/\gamma\) differs from \(H\) by a constant determined by its mean since \(H\) has zero constant term.
This bounds both \(H\) and \(1-\gamma\) exponentially on the selected set at radius one.
The latter is an algebraic integer bounded by two elsewhere, so (4) forces \(\gamma=1\) and \(D=\epsilon\).
Interpolating \(H\) toward both boundaries gives a bound tending to zero throughout the closed strip of logarithmic radii from \(-1/4\) to \(1/4\).
At the embedded roots this excludes every nonzero multiple of \(2\pi i\), which justifies division of \(H\) itself by \(P\).

At \(t=9\lambda/10\) the margin \(\lambda-t-\eta\) stays positive uniformly and \(Qe^{t+\eta}\le5^{-1/10}e^\eta\).
The boundary cost \(O(ne^t)\) for \(H\) retains the full dependence on \(t\).
Interpolation of \(H/P\) supplies \(e^{-nt/2+o(n)}\), and coefficient extraction costs at most \(j e^{j\lambda}\).
For \(j\le2n/5\) the resulting exponent apart from polynomial factors is at most \((9/10-n/20)\lambda+o(n)\).
Since \(\lambda\ge\log5\), this gives uniform exponential decay even for arbitrarily small \(Q\).
The complementary bound \(ne^{j\eta}\) is subexponential for all those indices.
Both signed sums are integral because the coordinates are units, so (4) forces simultaneous vanishing with one uniform threshold.
Exponentiation of the two series at zero and reversal now give the gap at each end of (11).
If no interior coefficient survives, each root satisfies \(Z^n=-1/c\) and is torsion.

### The inner and outer coefficients

Inversion interchanges \(P,A\), conjugates the reflected list and sends \(H(Z)\) to \(-H(1/Z)\).
This permits \(P_r\ne0\) on the same selected embeddings.
For \(\tau=1/4\) each logarithm in (12) is taken in a disk where the deviation from one is bounded by \(e^{o(n)}(q e^\tau)^r\).
The uniform geometric tail and the quadratic remainder give the total error \(e^{o(n)+2r\tau}W_{2r}\).
Since \(W_{2r}\le Q^rW_r\le3Q^rc_r\), the estimate remains relative to \(c_r\) even if the latter tends rapidly to zero.
The multiplier \(Z^{n-r}/P\) costs \(e^{-(n-r)\tau+o(n)}\) inside and \(e^{-r\tau+o(n)}\) outside.

The two circles bound an annulus on which \(Z^{n-r}H/P\) is holomorphic, so integration against \(dZ/(2\pi iZ)\) with both circles positively oriented gives equal constant terms.
In the linear approximation the inner inverse series needs degrees only through \(r\), with nonzero terms \(1,-P_r Z^r\) there.
The negative indices of magnitudes \(n-r,n\) give \(-c_{n-r} A_{n-r}+c_n A_nP_r=-cP_r(c_{n-r}-c_n)\).
Outside, \(cZ^{-r}/A(1/Z)\) requires the inverse of \(A\) only through \(n-r<2r\).
For \(r<j\le n-r\) the needed degree \(j-r\) is strictly between zero and \(r\).
Thus the positive indices \(r,n\) give \(c c_rP_r-c c_nP_n A_{n-r}=cP_r(c_r-c_n)\).
At \(2r=n\) the two contributions involving \(c_r\) still enter with opposite signs on the two circles and give \(2(c_r-c_n)\) after factoring out \(cP_r\) in the difference.

The two error bounds give (14), and \(2c_n\le4Q^{n-r}c_r\) leaves a factor at least \(c_r/2\).
Consequently \(|P_r|\le12e^{o(n)}(Q e^\tau)^r\) on the selected set.
Here \(r>2n/5\) gives a uniform negative linear bound for the logarithm.
On the omitted fraction the bound \(2^ne^{n\eta}\) contributes at most \(o(n)\) to the mean logarithm since that fraction tends to zero.
This contradicts (4) for the nonzero algebraic integer \(P_r\).

### Fixed numbers of coordinates

With \(n\) fixed, (7) bounds \(L\) and \(D^L=\epsilon^n\) gives finitely many possible products.
For each fixed character exponent the bound on all conjugate moduli gives finitely many possible minimal polynomials on any bounded degree subsequence.
A constant subsequence has torsion value by the unit argument.
Diagonal extraction over the countable lattice therefore gives the stated dichotomy.
The exponents with eventually constant character values form a subgroup by multiplication and inversion.
If a fixed positive power of a character eventually has a fixed torsion value, the character itself then has only finitely many possible values.
The degree alternative is impossible for this character, so its value is eventually constant.
This proves saturation.
Properness follows because eventual torsion on all the finitely many coordinate vectors would contradict the hypothesis.
Saturation makes every unwanted equality between different groups a proper subspace of the rational orthogonal complement.
The finite union argument gives an integral \(v\) separating the groups, and orthogonality to the product character forces zero sum and at least two groups.

I checked C904 v271 (3) for the required base \(\mathbb Q\) and the unit \(a=z^m\).
In a splitting field every difference of distinct conjugates is a nonzero algebraic integer, so (4) of C1037 gives a nonnegative mean logarithm for each difference.
Normalizing by the two maxima costs \(2h(a)\) on average, and extensions permute the complete list of ordered pairs.
For \(d=[\mathbb Q(a):\mathbb Q]\ge2\) the reflected mean square with smoothing parameter \(1-1/d\) is bounded by
\[
 \frac{\log d}{d-1}+\frac12\log\frac d{d-1}+2h(a)
 \le \frac{2\log d+1}{d}+2h(a).
\]
Replacing reflected points by phases costs at most twice the mean absolute radial logarithm, hence at most \(4h(a)\).
This gives (15), with \(d=1\) covered by \(3\log2>1\).
Every embedding of \(\mathbb Q(a)\) has equal multiplicity in \(K\), and \(h(a)\le\eta\sum_i|m_i|\).
Outside \(\Lambda\) the degree tends to infinity, so each such phase mean tends to zero.

For a character the rotation in (16) either fixes it or changes its mean by at most twice the modulus of that mean, uniformly in \(w\).
Finite sums and uniform approximation preserve the conclusion.
For the nonnegative functions in use the average of the circle integrals tends to zero.
Choosing an embedding with integral at most the average and passing to a limit by compactness proves (17) by continuity.
The joint images of the fixed within-group ratios range over a finite set of tuples under common embeddings, so vanishing of the group sums is equivalent in both directions in (18).

The coefficient limits can be taken simultaneously by (5).
Fixed terms converge uniformly over embeddings after removal of radial errors, and the tails admit a geometric majorant since \(Qe^{2\eta}\) stays below one by a fixed margin.
The function formed with exponent \(2L\) is uniformly approximable by trigonometric polynomials, and \(\gamma^{2L}=1\) makes it tend to zero on the phase tuples.
On the limiting circle each unpowered expression takes values in a finite set and is constant.
Its winding is \(kv_i\), forcing \(k=0\) since \(v\ne0\).
The continuous logarithms \(H_i^*\) are then constant along that circle.

For \(Q_*>0\) the maximal exponent makes the negative frequency in (19) receive contributions only from the first terms of the indicated differences.
There is at least one lower group.
Taking two powers of the finite phase vector in the same angular box gives a positive common multiple for which all contributions have positive real part, since \(c_j^*\ge Q_*^j\).
Absolute convergence permits the coefficient extraction and contradicts constancy.

For \(Q_*=0\) the common multiple of the torsion orders ensures existence of \(h_0\).
Every lower harmonic cancels exactly in each group in both directions before taking limits, at every embedding and on every circle obtained by (17).
An extreme group different from a surviving group \(C\) isolates the frequency \(h_0(v_C-v_i)\) from all reflected terms and all other groups.
Its coefficient is nonzero by (18).
All higher limiting coefficients vanish by (5), giving the contradiction immediately when \(c_{h_0}^*>0\).
If \(c_{h_0}\to0\), it stays positive and (5) bounds the tail after scaling by \(h_0/c_{h_0}\) by \(4n e^{2h_0\eta}\sum_{t\ge1}(Qe^{2\eta})^t=O_{n,h_0}(Q)\).
The unscaled logarithms at the embedded coordinates tend uniformly to zero, and their exponentials have order dividing the fixed \(2L\), so the logarithms eventually vanish exactly.
Since the radial errors at fixed \(h_0\) tend uniformly to zero, (20) makes \(\sum_i|V_{i,h_0}(x)|^2\) tend to zero on the phase tuples.
Applying (17) again to this function forces vanishing on a possibly different circle.
The same nonzero frequency applies to that circle.
The fixed and growing subsequences exhaust any sequence with \(\eta\to0\), proving uniform existence of the constants.

### Examples and scope

For the odd torsion tuple every row consists of inverse pairs and the factor at one, while each \(n\)-th power equals one.
For the pair \((x,x^{-1})\) I obtain the stated coefficients \((-1,22,-99,-99,22,-1)\) in descending powers of \(x^2\) and values \(-156,11319\) at \(1,\sqrt{10}\).
The disjoint zero sets of the cubic and its reciprocal exclude a pole or zero at the solution ratio.
For the triple \((1,x,x^{-1})\) the two nontrivial rows are reciprocal.
The cleared polynomial has value \(339675\) at two and is negative at \(\sqrt{10}\) since \(B_1^*(10)=201\), \(B_1^*(\sqrt{10})=221-110\sqrt{10}<0\) and \(B_1\) is negative throughout \([2,10]\).
Both \(B_1(x)\) and \(B_1(x^2)\) stay nonzero at the root, and the equation then excludes denominator zeros.
Both examples have unit end coefficients and \(x>1\), giving algebraic units of positive measure.
The triple includes a coordinate of measure zero.

A single conjugate orbit shares one primitive minimal polynomial.
For any nonzero integer polynomial containing the whole tuple, primitivity modulo each prime makes the quotient by each relevant primitive minimal polynomial integral, so additivity and nonnegativity bound the polynomial's measure below by the maximum.
The proof gives no uniform positive lower bound for an individually specified nontorsion position in a general tuple or for an arbitrary factor of positive measure after projection.
Small measure in one position gives no simultaneous radial estimate for (7).
The proof uses separation from the unit circle in the derivative estimate and both annuli, and provides no reduction from unrestricted Lehmer inputs.

### Source coverage

The cited local records support the conventions and the centered formula at the editions and passages bound below.
I used the centered corollary and the recorded boundary treatment in Hay59, avoiding the defective electronic theorem display.
The degree divisor in Smy08 avoids the height issue recorded for Den09.
I checked the local proofs of the unit torsion criterion and logarithmic interpolation, with Smy08 and MRV07 supplying attribution.
I used Mil22 for characteristic zero separability and checked the tower count directly.
This source check relied on the indicated local inspection evidence and included no new audit of the original publications.

The selected C904 v271 decision covers its phase estimate (3).
The pre-assessment body with one final line feed matches the SHA-256 recorded in R2177.
I compared its relative averaging check with the unit specialization above and checked the height convention in C933 v4.
The unit specialization requires only the integral norm inequality for differences and uses no external radical estimate from C933 v4.
The strategy and Task references in the introduction identify context only.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1037 v1 context](../../claims/Yin_C_G1037_v1.md#origin) | The introduction describes the two regimes for the simultaneous equations. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G1037_v1.md#statement) | I checked all parameters, the domain, distinctness, the nontorsion condition, both uniform bounds and the conjugate case. |
| [Finding](#finding) | [Units](../../claims/Yin_C_G1037_v1.md#units) | I checked the embedding weights, norm, torsion criterion and reduction from total measure to radial displacement. |
| [Finding](#finding) | [Factors](../../claims/Yin_C_G1037_v1.md#factors) | I checked the cubic quotient, the net winding and estimates (5) and (6) for arbitrarily many repeated factors. |
| [Finding](#finding) | [Exponent](../../claims/Yin_C_G1037_v1.md#radial) | I checked the product, the radial derivative, (7), the Laurent signs and removability in (8). |
| [Finding](#finding) | [Angular estimates](../../claims/Yin_C_G1037_v1.md#energy) | I checked the ordered pairs, the selected embeddings and uniformity of (9) at unbounded logarithmic radii. |
| [Finding](#finding) | [Winding](../../claims/Yin_C_G1037_v1.md#winding) | I checked interpolation, the disk in (10), the product norm and the exact logarithm at each root. |
| [Finding](#finding) | [Power sums](../../claims/Yin_C_G1037_v1.md#moments) | I checked the moving annulus, both signed moment ranges, endpoint gaps and inversion in (11). |
| [Finding](#finding) | [Laurent coefficients](../../claims/Yin_C_G1037_v1.md#middle) | I checked (12) through (14), the relative error, the central index and the final norm contradiction. |
| [Finding](#finding) | [Characters](../../claims/Yin_C_G1037_v1.md#characters) | I checked the diagonal extraction, saturation, separating vector, phase estimate (15) and uniform rotation in (16). |
| [Finding](#finding) | [Limiting circle](../../claims/Yin_C_G1037_v1.md#rotation) | I checked (17) and (18), joint ratio images, the series limit, the finite order and the winding. |
| [Finding](#finding) | [Surviving frequencies](../../claims/Yin_C_G1037_v1.md#frequency) | I checked (19), the exact cancellations, the scaled tail in (20) and the second limiting circle. |
| [Finding](#finding) | [Examples](../../claims/Yin_C_G1037_v1.md#examples) | I checked the torsion rows, both real root tests, exclusion of poles and unit conclusions. |
| [Finding](#finding) | [Projection limits](../../claims/Yin_C_G1037_v1.md#limits) | I checked the divisibility argument, the maximum over a tuple and the restrictions on projection and parameter separation. |
| [Finding](#finding) | [Phase means](../../claims/Yin_C_G0904_v271.md#phases) | I checked the reflected kernel, the embedding count and (3) for units over the rational base in (15). |
| [Finding](#finding) | [Selected phase decision](../../claims/Yin_C_G0904_v271.md#decision-rank-over-the-coefficient-field) | I verified the selection of the phase argument and its evidence for (3). |
| [Finding](#finding) | [Phase review](Yin_R_G2177_v1.md#finding) | I compared the prior review of (3) and (4) with the ordered pair weights and the phase replacement used here. |
| [Finding](#finding) | [Height convention](../../claims/Yin_C_G0933_v4.md#weights) | I checked the induced unit height and the embedding normalization within the C904 phase argument. |
| [Finding](#finding) | [Den09 measure](../literature/Den09/Yin_U001.md#mahler-measure) | I checked Haar probability and natural logarithms in arXiv v1, §1, pages 1–2. |
| [Finding](#finding) | [Den09 root sum](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the local one-variable deduction with the leading coefficient and removal of zero roots. |
| [Finding](#finding) | [Hay59](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the centered formula (1.2) and boundary zeros in the TIFR electronic edition, Part I, §1.2, pages 3–4. |
| [Finding](#finding) | [Smy08](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I checked the primitive minimal polynomial, degree normalization and torsion attribution in arXiv v2, §§1–4, pages 322–327. |
| [Finding](#finding) | [Mil22](../literature/Mil22/readme.md#finite-splitting-field) | I checked separability for the embedding count against Chapter 2, Proposition 2.24, page 37. |
| [Finding](#finding) | [MRV07](../literature/MRV07/readme.md#circles) | I checked the attribution and logarithmic chord formulation in report A502, Theorem 1.1, page 3. |
