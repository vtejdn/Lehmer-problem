---
author: Yin
---

# Independent review of the forced periodic interval in C345 v940

<a id="finding"></a>
## Finding on both assertions

At 2026-12-15T13:30 UTC I found the [uniform periodic interval](../../claims/Yin_C_G0345_v940.md#statement) and the [joint restriction on the two ends](../../claims/Yin_C_G0345_v940.md#ends) supported as stated.
The second assertion holds for every indicated subsequential limit with a fixed period, without a balance hypothesis.
The first gives a single balanced periodic extension on each prescribed closed interval strictly inside the two thresholds.

Yin is the human record author.
I reviewed the whole proof as a separate Codex agent outside proof development and repair.
I received the fixed target, scope questions and applicable instructions without collaborator dialogue, author defenses or prior verdicts.
Before opening v940 I verified its working SHA-256 as `21723C876096E9B123FE21F212B30F4498B4F3CEB782479E51E6008393A81B97`.
I read the statement and argument, directly checked the necessary portions of v938 and v939 and inspected the relevant source evidence.
I formed my first findings before consulting project review conclusions and then compared the findings identified below.
The mathematical inputs of v938 and v939 had working SHA-256 `D2C05439E2737CE72C4590B290B82837F9C9208C097BCB7F6A9B77D2D8361292` and `8EE5A472F8867DAC75791C3DF9198CF8CDFCF967082F693336BF99A6E5B2E90D` respectively.
This review covers those mathematical texts before any later assessment append.
No project erratum file was present.

### The two inputs from v938

The hypotheses include even \(d\ge20\), all the signs of \(B\), the exact identity for the same \(H\) and \(U\), and both simple exterior roots.
The recurrence for the reflected powers gives the monic integral transforms.
On the circle the perturbation has modulus at most \((r^d-1)/(r-1)<2^d\), so the disk comparison gives \(2d\) interior roots of \(A\).
Each full winding forces at least two imaginary-axis crossings and each interior value of \(X\) occurs twice.
Thus \(R\) has \(2d\) distinct interior roots and \(P=\mathcal D H\) has at least \(3d-2\).
The negative values of \(P\) at both interval endpoints, \(P(0)=R(0)>0\) and monicity account for the two remaining roots and force simplicity.
The quotient is squarefree, monic and integral with constant term one.

At either exterior zero of \(P\), simultaneous zeros of the two evaluations of \(H\) give \(t=\eta_\sigma\).
Otherwise each interior factor has outward ratio greater than \(e^t\) and the opposite exterior factor has ratio greater than one.
For \(m=3d-2\) the two orders of \(t,\eta_\sigma\) give bounds \(2t e^{-mt}\) and \((1-e^{-2t})/(e^{mt}-1)\) on their distance, each at most \(2/m\).
Hence both exceptional roots of \(U\) approach their respective endpoints.

I checked the reciprocal-pair product for \(K(s,u)=s^2+(3-u)s+2\) including \(s=0,-1\).
With \(y=s(s+1)/(s+2)\), both circle means of \(\log|1-y e^{\pm i\phi}|\) vanish for \(|y|\le1\), including equality.
Averaging over the two branches gives \(\log|s+2|\), and subtraction of \(\log r\) on the boundary gives the real potential \(\tfrac12\log X(s)\).
The approaching roots stay in a compact positive interval and the root product is one, so each weak limit has logarithmic mean zero.
Truncation from below at \(-M\) gives energy at least \(-M/d\) by the nonzero integral discriminant and the diagonal contribution.
Taking the degree limit before removing the truncation gives nonnegative energy for the kernel \(\log|x-u|\).
The reference and mixed energies vanish.
The angular logarithms are separately integrable against the square of the sum of the two measures since both are bounded above and their sum is integrable.
The lower bound by \(\sqrt\rho\) times the undamped modulus gives domination as \(\rho\uparrow1\).
The resulting negative sum of squared cosine moments forces them all to vanish for the difference measure.
Zero mass and polynomial density give uniqueness.
On compact subsets of the open disk the factors \(K\) stay uniformly separated from zero even for the approaching roots.
Uniform continuity and a finite net give eventual nonvanishing and (4) uniformly, without any assertion of two-sided convergence on the boundary.

For the reconstruction, \(s^{2d}U(X(s))\) starts at degree \(d\).
Each term \(p_{d-i}s^{-i}\) of the remaining negative part is replaced by \(2^{-i}p_{d-i}s^i\), preserving the reflected sum.
The constant is \(p_d\) since the transform doubles it.
This proves (3) with the strict upper cutoff \(i<d\) in its coefficient identity.

### Growth and the initial interval

Reflection of (4) at \(2/s\) gives (5) with the factor \((2/s)^d\) removed.
For fixed \(r<t<2\), conjugating the reflected evaluation preserves its modulus because \(H\) is real.
The squared-distance identity gives a ratio at most \(r/t\) per interior root.
The two exterior denominators stay separated from zero for this fixed \(t\), and the reflected leading power and both perturbations are negligible against \(s^{2d}\) in \(R(X(s))\).
Consequently the boundary rates for \(L/(s+2)^d\) and \(H/(s+2)^d\) tend uniformly in angle to zero and \(\log r\), respectively, as \(t\downarrow r\) after the degree limit.
Both quotients are holomorphic on the closed disks in use.
The resulting upper bounds suffice near \(-r\) since \(r(2-r)<1\) and \(\lvert A(s)s^{-d}\rvert\le(d+1)|s|^d\) there on the inside.
The antisymmetry of \(Z\) extends the exponential decay to a full fixed disk.

For each nonzero Laurent polynomial the rational-slope maximum argument gives convexity on every closed annulus of holomorphy.
Upper interpolation survives division by \(d\) and passage to limsup, including zero polynomials by the trivial bound.
In the local propagation argument the half-radius disk lies inside the original one and the quarter-radius disk contains the original center in its interior.
Interpolation from a strict inner circle and the disk maximum principle therefore make local strictness relatively closed.
Connectedness and a finite covering give the required strict saving on each compact subset.
At a stationary radius the interpolation weight of a fixed outer improvement is \(x/(x+\log(t_1/t_0))\).
For one sufficiently small fixed \(x\) this linear saving dominates the quadratic loss.
The same pair of bounding circles then gives strictness in a neighborhood of \(t_0\), including radii just below it.

Extraction at one bounds all \(p_j\) by \(3^d e^{o(d)}\).
The factors \(s^{-i}\) and \((s/2)^i\) in the two halves of \(Z\) have modulus at most one for \(1<|s|<2\).
Both halves consequently have rate at most \(\log3\) there.
Strictness from the disk at \(-r\) reaches the entire circle of radius \(r\).
There the coefficient of \(s^{-i}\) in \(Z\) is exactly \(-p_{d-i}\), giving (8) even at \(i=d\).
For \(i\le\delta d\) the factor \(r^i\) costs less than half the saving, and \(2^{-i}r^i=r^{-i}\) in the positive offsets.
The small circle for \(H\) has \(r(2+t_0)<3\), and the second restriction on \(\delta\) absorbs \(t_0^{-i}\).
Together with \(p_d=H(0)\) these prove (9) through zero in both directions.

### The precise interval implication of v939

I checked the general implication with margins \(\delta/2\), using (9) for the entire outer interval.
Its proof uses the global coefficient bound (4) of v939, eventual nonvanishing of \(L\) on compact subsets and the uniform logarithmic limit there.
It is independent of the positive-offset application in v939.
In logarithmic coordinates the linear term in \(\log|2+e^{x+i\theta}|\) at zero is \(x/3\).
Thus the outer powers have \(k/d-n/d-1/3\) at most \(-\beta\) or at least \(\beta\), uniformly up to the inner endpoints.
The exponential image of both closed rectangles stays inside \(|s|<r\).
The two displaced vertical integrals retain decay \(\beta\tau/2\), the connectors retain \(C\delta^2\) in the notation of v939, and the central segment retains \(3\gamma/4\) before the uniform errors.
The normalized tails cost at most \(d\sqrt2 e^{-Md\delta^2/8}\).
All margins are fixed along the sequence.

The Gaussian multiplier for frequency \(k=j-n\) is \(e^{-k^2/(4Md)}e^{iku}\).
The shifted centers recede uniformly from both word boundaries.
The summable Fourier bounds on smooth tests justify passage to a common open gap for every two-sided limit.
The cutoff kernel continues the nonnegative series to the negative of the strictly negative series across the gap.
The past determines the future by analytic uniqueness, and compactness of pairs gives one finite memory length \(m\).
Translation and reversal give mutually inverse block maps, hence periods at most \(2^m\).
Testing at zero while avoiding all other period frequencies gives zero period sum.
Any sequence of offending blocks of length \(m+1\) would stabilize after extraction to a block in the limit class.
The unique successor therefore propagates one translate through all consecutive centers, including the last.
This provides the balanced initial word even though its period and phase may vary with the input.

### The cutoff and the two growth rates

For the second assertion the prescribed local period \(k\) suffices under the integer and limit hypotheses.
The coefficients \(c_j\) vanish on a smaller fixed neighborhood, including the central index when integral.
The extreme terms give \(0\le\lambda<2/3<\nu\le1\) in the limit.
For \(F=s^{-d}G\) the exact discrepancy is
\[
 E_d=D F_{-}-(DF)_{-}=(D F_{-})_{+}-(D F_{+})_{-},\qquad C_d=E_d(2/s)-E_d(s).
\]
The two parts of \(E_d\) have supports in \([0,k-1]\) and \([-k,-1]\).
The constant cancels and reflection preserves the range \([-k,k]\), giving (10) with the stated signs.
The projection estimates on the full regions \(|s|\ge t\) and \(|s|\le t\) keep powers of the indicated sign.
For fixed exponents crossing zero, the last observation in [the rate estimates](../../claims/Yin_C_G0345_v940.md#rates) preserves the upper rate on fixed compact annuli.
For instance a retained positive power has no uniform bound out to infinity.
No step uses such a bound across the cutoff.

The bounded integral coefficients give (11) by the geometric bounds at the two ends.
After normalization at \(l_d\) or \(h_d\), diagonal extraction and the geometric tails give a power series in \(1/s\) or \(s\) with nonzero constant term.
On each fixed circle in the respective open range, points tending to the positive radius can avoid its isolated zeros.
Taking the degree limit along that subsequence at each fixed point before approaching the radius gives the matching lower bound for the original limsup.
No boundary equality at \(r\) is needed.

The derivative of \(b_x(t)\) with respect to \(\log t\) is \(x-2/(2+t)\), strictly increasing with \(t\).
Substitution at its zero gives \(\Phi(x)\), and \(b_\lambda(r)=\log(1+r)+\lambda\log r\).
This gives (12) also at \(\lambda=0,\lambda_*\).
For \(\nu=1\) the infimum is \(\log2<A_l\), so a fixed positive \(t_h<1\) with strictly smaller rate than \(A_l\) suffices.
At radius \(r\) both reflected and unreflected negative parts are controlled by extraction at \(t_l,t_h\).
Subtracting them from \(DZ\) at \(2k+1\) distinct fixed points on the decaying arc bounds \(C_d\) at those points by rate \(M\).
The fixed interpolation matrix for \(s^k C_d\) is invertible, giving the same upper rate for each coefficient and on every compact annulus.
This uses no prior saving on any coefficient near the cutoff.

If \(A_h>A_l\), then \(0<t_h<1\).
The lower terms have strictly smaller rate on a neighborhood of \(-r\) by extraction at a radius strictly between one and \(r\), even if \(t_l=r\).
Thus \(J\), including \(C_d\), is strict there and throughout \(t_h<|s|<2/t_h\) on compact sets.
At \(t=t_h e^{-x}\) only the unreflected upper negative part needs the bound \(b_\nu(t)=M+O(x^2)\).
Interpolation gives strictness just below \(t_h\).
The reflected part, correction and upper nonnegative part have rates at most \(M\), forcing \(q_{F_h}(t)\le M<b_\nu(t)\), contrary to (11).

Now \(A_h\le A_l\).
If \(\lambda>\lambda_*\), then \(1<t_l<r\), and the same propagation applies to \(DZ\) itself on \(t_l<|s|<2/t_l\), including the tie \(A_h=A_l\).
For \(t=t_l e^{-x}>1\) close to \(t_l\), both \(t\) and \(2/t\) exceed \(t_h\), and \(2/t>t_l\).
Only the unreflected lower negative part needs the quadratic allowance.
Strictness just below \(t_l\) and extraction of the lower nonnegative part at \(t_l\) now force \(q_{F_l}(t)\le M<b_\lambda(t)\).
This proves (2).
At \(\lambda=\lambda_*\) the annulus for this last step collapses.
Strict decrease of \(\Phi\) from \(\log3\) to \(\log2\) on \([2/3,1]\) gives the unique \(\nu_*\) and \(\nu\ge\nu_*\), without strict endpoint exclusion.

### Uniformity and scope

Failure for a single fixed interval would give violations with period cap \(n\), \(d\ge\max(n,20)\) and both parameters below \(1/n\).
Sequence-dependent positive savings suffice to obtain a bounded period on this sequence.
Pass first to a fixed period and then to convergent endpoint ratios.
The hull of the target interval and a sufficiently small closed central neighborhood stays a positive distance inside the two thresholds.
Every index there eventually lies strictly in the gap, and its two \(k\)-neighbors are in the word.
The vanishing coefficient expresses a sign as a strictly positive weighted average of two signs, forcing both equalities.
The central neighborhood meets every residue class for large \(d\), so stepping in either direction extends the same balanced word, contradicting the increasing caps.
This proves the joint uniform thresholds for each fixed interval, with no inclusion of the limiting endpoints.

The exact quotient and discriminant use the full arithmetic input, without transferring any irreducibility or power assumptions from C910 v16.
For the scope comparison, only the two exceptional roots \(x_\pm\) of \(U\) give traces \(x_\pm+x_\pm^{-1}-4>2\) in the monic reciprocal polynomial of v938.
Each trace exceeds two by \(O(t_\pm^2)\), so the two positive logarithms tend to zero with the parameters, counting multiplicity.
The periodic block by itself is no test of integrality.
The negation of the proposed supply would require some \(\varepsilon>0,D_0\) such that every eligible pair with even \(d>D_0\) has \(\max(\eta_+,\eta_-)\ge\varepsilon\).
Balanced periodic words are allowed, and v940 proves neither that exclusion nor existence.
Even exclusion would settle only this proposed construction.
Neither alternative of the unrestricted total logarithmic Mahler measure problem follows.
I make no Claim assessment or Task completion decision.

### Source completeness and prior evidence

I accepted the disk comparison under its strict boundary inequality and the one-variable circle formula including the constant and boundary-zero cases.
I checked the cited Sha23 interior maximum criterion on the connected disks and annuli in use, with constant functions immediate.
That criterion supplies the maximum principle in the local proof.
For the named three-circle result I separately verified [McM25, Theorem 3.5, printed pp. 83–84](https://people.math.harvard.edu/~ctm/papers/home/text/class/harvard/213a/course/course.pdf#page=84) in the 2 December 2025 course notes online.
It explicitly allows analytic functions on annuli and gives convexity of the logarithm of the circle maximum in the logarithmic radius.
Translation of the center and restriction to the closed subannuli used here match its statement.
This identifies the result named in v940 without relying on the source proof.

I checked the Kedlaya transform and winding precedent with the qualifications in R1881.
Ked26 (4.3) and (5.2) at \(n=k\) give the reflected powers with \(s=w-1\).
The disk condition of Lemma 5.1 fails for \(H\).
At the odd multiples of \(\pi\) in the cited winding proofs a nonzero complex value is real and its real part cannot vanish.
The local count uses \(\pi/2+j\pi\), and the reconstruction is independent of the faulty display following Ked26 (5.7).
The Breuer–Simon fixed-arc precedent matches the two series and determination from the past.
The extension for varying finite words is established in v939.
For Tao09 the Haar normalizations are \(du/(2\pi)\) and uniform counting on a period.
Theorem 21 and absolute convergence identify the smooth test function everywhere.
Exercise 41 at scale \(\sqrt{\pi/(Md)}\) and frequency \(-k/(2\pi)\) agrees with the directly integrated multiplier.

After my direct checks I compared R1882 on the nested intervals and R1881 on the quotient, radial limits, reconstruction and root law at their matching input hashes.
Their coverage agrees at those scopes.
The centered saving (9) and the two-end conclusion require the additional v940 arguments checked above.
The earlier comparisons in the bindings concern only the indicated normalizations, precedents and input restrictions.
I found no unresolved mathematical or source dependency for the two assertions.
I checked established external results at statement and application depth without a recursive proof audit.
This finding gives no whole review of either predecessor or any later consumer.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [v940 theorem](../../claims/Yin_C_G0345_v940.md#statement) | Full integer hypotheses, thresholds, fixed closed interval, one balanced word and uniform constants in (1). |
| [Finding](#finding) | [v940 endpoint assertion](../../claims/Yin_C_G0345_v940.md#ends) | Fixed period, variable words, extreme indices, all subsequential limits and (2) without balance. |
| [Finding](#finding) | [v940 growth](../../claims/Yin_C_G0345_v940.md#bounds) | (3)–(7), reflection, both exterior factors, compact uniformity, order of limits and the fixed disk of decay. |
| [Finding](#finding) | [v940 interpolation](../../claims/Yin_C_G0345_v940.md#rates) | Rational slopes, limsup interpolation, propagation on compact sets, stationary radii and signed coefficient projections. |
| [Finding](#finding) | [v940 initial interval](../../claims/Yin_C_G0345_v940.md#start) | (8)–(9) on both sides of zero, central coefficient and the centered application of v939. |
| [Finding](#finding) | [v940 Laurent decomposition](../../claims/Yin_C_G0345_v940.md#split) | Gap, support and sign of the correction in (10), both bounds in (11) and equality on the two open intervals. |
| [Finding](#finding) | [v940 rate comparison](../../claims/Yin_C_G0345_v940.md#comparison) | Both constrained minima in (12), all endpoint cases and recovery of every correction coefficient. |
| [Finding](#finding) | [v940 upper end](../../claims/Yin_C_G0345_v940.md#large-end) | Strict improvement for the upper difference including the correction and the contradiction below the upper stationary radius. |
| [Finding](#finding) | [v940 lower end](../../claims/Yin_C_G0345_v940.md#small-end) | Propagation for the full product, including equal rates, and the second contradiction yielding (2). |
| [Finding](#finding) | [v940 uniformity](../../claims/Yin_C_G0345_v940.md#uniform) | Violating sequence, extractions, all residue classes, extension and unchanged balance up to the two requested interval endpoints. |
| [Finding](#finding) | [v940 scope](../../claims/Yin_C_G0345_v940.md#scope) | Inputs, three-circle attribution, endpoint limits and remaining integer existence question. |
| [Finding](#finding) | [v938 construction](../../claims/Yin_C_G0345_v938.md#statement) | Conditional nature of the proposed mechanism only. |
| [Finding](#finding) | [v938 transform](../../claims/Yin_C_G0345_v938.md#transform) | Radius, interval, reflection, polynomial transform and reciprocal resultant convention. |
| [Finding](#finding) | [v938 integer inputs](../../claims/Yin_C_G0345_v938.md#inputs) | Simultaneous hypotheses (1), quotient for the same pair, two exceptional roots and (2). |
| [Finding](#finding) | [v938 potential statement](../../claims/Yin_C_G0345_v938.md#limits) | Root masses, simultaneous limits and compact uniformity of (5). |
| [Finding](#finding) | [v938 antecedents](../../claims/Yin_C_G0345_v938.md#provenance) | Transform and winding precedents and the open-disk restriction. |
| [Finding](#finding) | [v938 root count](../../claims/Yin_C_G0345_v938.md#proof) | Recurrence, signs, monic division, distinct roots, simplicity and separation of the quotient. |
| [Finding](#finding) | [v938 radial argument](../../claims/Yin_C_G0345_v938.md#radial) | Coincident zeros, both signs and parameter orders, and comparison with the complex-circle argument. |
| [Finding](#finding) | [v938 transfer](../../claims/Yin_C_G0345_v938.md#measure) | Total logarithmic normalization and the consequence of a shrinking admissible sequence for scope comparison only. |
| [Finding](#finding) | [v938 inverse](../../claims/Yin_C_G0345_v938.md#reconstruction) | (7)–(8), negative powers, constant, reflected factors and the upper index cutoff. |
| [Finding](#finding) | [v938 limiting argument](../../claims/Yin_C_G0345_v938.md#law) | Paired factors, integrable circle means, discriminant truncation, mixed energy, cosine uniqueness, nonvanishing and (5). |
| [Finding](#finding) | [v938 existence question](../../claims/Yin_C_G0345_v938.md#scope) | Simultaneous quantifiers and the effect of excluding this construction. |
| [Finding](#finding) | [v939 period convention](../../claims/Yin_C_G0345_v939.md#statement) | Meaning of extension and zero sum in (1). |
| [Finding](#finding) | [v939 general implication](../../claims/Yin_C_G0345_v939.md#intervals) | Arbitrary moving inputs, both margins, two-sided saving, eventual conclusion and dependence of the period bound. |
| [Finding](#finding) | [v939 antecedents](../../claims/Yin_C_G0345_v939.md#provenance) | Role of the fixed-arc comparison and distinction from the integer application. |
| [Finding](#finding) | [v939 global estimate](../../claims/Yin_C_G0345_v939.md#proof) | Only the deduction of (4) from (2) for the general implication. |
| [Finding](#finding) | [v939 contour estimates](../../claims/Yin_C_G0345_v939.md#contours) | Compact division, offset signs, uniform margins on both rectangles, tails and (7). |
| [Finding](#finding) | [v939 limit words](../../claims/Yin_C_G0345_v939.md#arc) | Gaussian normalization, Fourier signs, arbitrary centers, summable domination and common gap (9). |
| [Finding](#finding) | [v939 determination](../../claims/Yin_C_G0345_v939.md#prediction) | Continuation, compactness, reversal, permutation cycles and the zero Fourier coefficient. |
| [Finding](#finding) | [v939 finite interval](../../claims/Yin_C_G0345_v939.md#finite) | Eventual simultaneous block occurrence and one translate through all centers. |
| [Finding](#finding) | [v939 scope limit](../../claims/Yin_C_G0345_v939.md#application) | The isolated central saving and the limitation of the positive-offset argument for negative offsets. |
| [Finding](#finding) | [R1881](Yin_R_G1881_v1.md#finding) | Independent comparison for the exact v938 inputs used above, including the two source qualifications. |
| [Finding](#finding) | [R1882](Yin_R_G1882_v1.md#finding) | Independent comparison for the fixed v939 general implication and its centered hypothesis. |
| [Finding](#finding) | [Sha23 U001](../literature/Sha23/Yin_U001.md#rouche-disk) | Strict disk comparison for the monomial and sign perturbation with multiplicities. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | Normalized one-variable circle means for the reciprocal pair. |
| [Finding](#finding) | [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) | Centered Jensen formula (1.2) with center value one, including boundary zeros. |
| [Finding](#finding) | [Smy08 U001](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Total logarithmic measure, leading coefficient and multiplicities for the scope comparison. |
| [Finding](#finding) | [Wal18 U001](../literature/Wal18/Yin_U001.md#wal18-u001) | Sequential compactness of probability measures and uniqueness on a compact interval. |
| [Finding](#finding) | [Mil22](../../literature/pdf/Mil22.pdf#page=82) | Printed pp. 72–73, Propositions 4.35–4.36 for the monic product and absolute discriminant. |
| [Finding](#finding) | [Tre19](../../literature/pdf/Tre19--first6.pdf#page=50) | Extended edition, Theorem 6.1, p. 43, polynomial density after affine rescaling. |
| [Finding](#finding) | [Keh25](../../literature/pdf/Keh25.pdf#page=36) | Theorems 3.45 and 3.51, pp. 36–38, monotone truncation after subtraction and dominated convergence of the angular integrals. |
| [Finding](#finding) | [Sha23 contours](../../literature/pdf/Sha23.pdf#page=46) | 14 May 2023 notes, Theorem 6.22 on closed rectangles with holomorphic integrands on a neighborhood. |
| [Finding](#finding) | [Sha23 uniqueness](../../literature/pdf/Sha23.pdf#page=69) | Theorem 7.16 and Corollary 7.18, pp. 69–70, isolated zeros and equality on the connected continuation domain. |
| [Finding](#finding) | [Sha23 maximum principle](../../literature/pdf/Sha23.pdf#page=88) | Corollary 7.52, pp. 88–89, applied to nonconstant holomorphic functions on connected interiors. |
| [Finding](#finding) | [McM25](../../literature/pdf/McM25.pdf#page=84) | Online edition linked above, printed pp. 83–84, PDF pp. 84–85, annular scope and Theorem 3.5 for attribution only. |
| [Finding](#finding) | [Sha23 coefficients](../../literature/pdf/Sha23.pdf#page=97) | Full-circle convention at the top of p. 97, excluding the half-circle limits below (8.1). |
| [Finding](#finding) | [R1835](Yin_R_G1835_v1.md#finding) | Previous checks of the maximum criterion and full-circle convention only. |
| [Finding](#finding) | [Ked24](../../literature/pdf/Ked24--arxiv-v3.pdf#page=3) | Preprint v3, §2 and Lemma 4.1, pp. 3 and 5–6, interval and winding precedent with the phase qualification. |
| [Finding](#finding) | [Ked26](../../literature/pdf/Ked26.pdf#page=9) | Printed pp. 8–12, (4.3), (5.2), the disk restriction, the phase after (5.4) and the unused display after (5.7). |
| [Finding](#finding) | [BS11b series](../../literature/pdf/BS11b--arxiv-v2.pdf#page=3) | Preprint v2, (1.5)–(1.7), limits, two series and the exterior sign. |
| [Finding](#finding) | [BS11b fixed arc](../../literature/pdf/BS11b--arxiv-v2.pdf#page=9) | Theorem 2.2, common bound and determination across a fixed arc. |
| [Finding](#finding) | [BS11b finite alphabet](../../literature/pdf/BS11b--arxiv-v2.pdf#page=13) | Section 5, pp. 13–14, single-series precedent only. |
| [Finding](#finding) | [Tao09](../../literature/pdf/Tao09/fourier-transform-20090406.html) | Author HTML of 6 April 2009, Theorem 21 and Exercise 41 for circle and cyclic inversion and the Gaussian convention. |
| [Finding](#finding) | [Tao09 source notes](../literature/Tao09/readme.md#singular-convolution-model-attribution-20261010) | Identification of the earlier Gaussian check. |
| [Finding](#finding) | [C589](../../claims/Yin_C_G0589_v1.md#primitive-reciprocal-singular-model) | Comparison of the one-dimensional Gaussian identity only. |
| [Finding](#finding) | [R786](Yin_R_G0786_v1.md#primitive-model-current-independent) | Earlier independent check of that transform in C589 only. |
| [Finding](#finding) | [L464 v33 law](../../ledger/Yin_L_G0464_v33.md#stationary-law) | Equal-weight reciprocal marginal only. |
| [Finding](#finding) | [L464 v33 potential](../../ledger/Yin_L_G0464_v33.md#marginal) | Real potential on the support only. |
| [Finding](#finding) | [R1107 v75](Yin_R_G1107_v75.md#stationary-law-review) | Earlier independent check of that marginal and support potential. |
| [Finding](#finding) | [C345 v172](../../claims/Yin_C_G0345_v172.md#disk) | Negative-logarithm sign convention for mass-zero measures only. |
| [Finding](#finding) | [R562 v172](Yin_R_G0562_v172.md#finding) | Earlier independent energy-sign comparison. |
| [Finding](#finding) | [C855 v7](../../claims/Yin_C_G0855_v7.md#sources) | FMT24 Remark 3 following Corollary 5 for the opposite kernel convention. |
| [Finding](#finding) | [R1530](Yin_R_G1530_v1.md#finding) | Earlier source check of the FMT24 sign and absolute integrability condition. |
| [Finding](#finding) | [C910 v16](../../claims/Yin_C_G0910_v16.md#statement) | Hypotheses on the reciprocal seed for the rank comparison only. |
| [Finding](#finding) | [C910 v16 observations](../../claims/Yin_C_G0910_v16.md#observations) | Rank limitation for rational affine observations only. |
| [Finding](#finding) | [R1668](Yin_R_G1668_v1.md#finding) | Earlier independent coverage of that comparison only. |
| [Finding](#finding) | [Individual decision](../../tasks/Yin_T_G0001_v1.md#decision-resume-adjacent-and-trace) | Selected unrestricted objective only. |
| [Finding](#finding) | [Individual contract](../../tasks/Yin_T_G0001_v1.md#contract) | Primitive normalization and completion alternatives for comparison. |
| [Finding](#finding) | [Joint contract](../../tasks/Yin_T_G0002_v1.md#contract) | Full integer-polynomial domain and both alternatives for total logarithmic measure. |
| [Finding](#finding) | [Allocation](../../strategies/Yin_S_G0001.md#adaptive-allocation) | 15 December 2026 requirement to retain full arithmetic data, as context only. |
| [Finding](#finding) | [Construction scope](../../strategies/Yin_S_G0019.md#unexcluded-corridors) | Genuine integer construction and control of the complementary factor, as context only. |
