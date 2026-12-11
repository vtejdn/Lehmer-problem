---
author: Yin
---

# Independent review of the Pisot star construction and the growth of the first doubling coefficient

At 2026-12-11T05:27 UTC a reviewer for Yin checked the four sections of the fixed G0147 v136 candidate.
The reviewer received this construction after its development, had previously examined the quartic norm argument of v133, and checked its use at the new polynomial-size delay here.

<a id="finding"></a>
## Exponential trace at logarithmic measure

I find (1), (2) and the degree, first-index and individual measure assertions valid for all sufficiently large \(k\).
I inspected the retained paper by McKee at printed pp. 373–374, covering equation (1) at its parameter zero, the distinct nontrivial pole orders in (2), and formulas (3) and (5) for the first trace.
At the proposed arm lengths its rational equation is the one in the candidate.
The combinatorial family, explicit homotopy check and estimates for the irreducible reciprocal output are verified below.
This use does not require examination of the source's reference [1] or of its later degree-minimization results. [McKee, pp. 373–374](../../literature/pdf/McK00.pdf#page=1)

The graph has exactly \(5k\) vertices and \(10k\) edges.
The incident-edge sets distinguish the vertices, so their complement products with distinct prime labels give distinct arm lengths.
The estimate for primes at modulus one supplies \(10k\) primes of size \(O(k^2)\) for all sufficiently large \(k\).
Each reduced arm denominator is \((z^{a_i}-1)/(z-1)\), since the consecutive exponents are coprime, and the reduced numerator has lower degree.
Their monic least common multiple \(C\) has precisely the indicated distinct nontrivial poles, is reciprocal with constant one, and makes \(G_s\) monic of the same degree at every \(s\).
At any one pole \(\zeta\), the residue of a contributing summand is \((\zeta^{-1}-1)/(a_i\zeta^{-1})=(1-\zeta)/a_i\).
They add without cancellation, including at a pole common to many arms.
Implicit differentiation at \(s=0\) moves each simple zero with velocity \((1-\zeta)\sum 1/a_i\); the logarithmic radial velocity has the sign of \(\mathrm{Re}(\bar\zeta)-1<0\).
For sufficiently small positive \(s\), every zero is interior.

The reversal relation for \(G_s\) follows by substituting \(1/z\) in each \(H_i\); it places every possible circle crossing at a root of \(C\) or at one.
The former are excluded by the nonzero residues for \(s>0\).
At one the derivative relation \(-H_i'(1)=H_i(1)+H_i'(1)\) gives a nonzero \(z\)-derivative of \(G_s\) at the single crossing parameter \(s_0\), because \(C(1)\ne0\).
This parameter belongs to \((0,1)\) since \(r=5k\) and each \(H_i(1)>1/2\).
An exterior count can therefore increase by at most one.
For \(z>1\), the lower comparison with \(1/(z+1)\) reduces to \(z^{a_i-1}>z\), and the upper comparison with \(1/z\) to \(z>1\).
The values at \(r-1\) and \(r\) give a crossing of \(\sum H_i=1\) between these two points.
Hence this simple exterior root accounts for the whole exterior count, and no zero is on the circle at \(s=1\).
Every nonconstant monic integral factor has nonzero integral constant coefficient and cannot consist solely of strictly interior roots.
This proves irreducibility including multiplicities.
The constant \(1-r\) has absolute value greater than one and differs in absolute value from the leading coefficient; the irreducible \(G\) is coprime to its reversal and its measure is \(\log\theta\).

For an intersection indexed by nonempty \(J\), the nonidentity \(d\)-th roots have sum \(-1\) for \(d>1\) and sum zero for \(d=1\).
Inclusion-exclusion therefore counts \((-1)^{|J|}\) when the complement contains both vertices of an edge.
For the complementary case let \(K=J^c\) be independent.
Its weight is \((-1)^r(-1)^{|K|}\), and each of the \(k\) components contributes \(1-5\).
Since the parity of \(r=5k\) equals the parity of \(k\), the independent sum is \(4^k\).
The sum over the other \(J\)'s is \(-4^k\) before excluding the empty \(J\), which contributes \(+1\).
Thus \(T_1(C)=-4^k-1\).
Each \(H_i\) contributes \(1/z\) to first order at infinity, yielding \(T_1(G)=r+T_1(C)\).
At zero all their derivatives vanish by \(a_i>2\), giving \(G'(0)=(1-r)(1+4^k)\).
The gcd formula agrees with the fixed source and the largest product of the \(10k\) prime labels bounds each arm length, so \(\log(2+D)\ll k\log(2k)\).

The v129 fiber theorem applies to this real monic seed of nonzero linear and constant coefficients, coprime to its reversal.
Its threshold is bounded by a constant times \((D+1)^3\), since \(\ell(G)\le2^D\theta\) and \(D\ge r\) eventually.
Its measure upper bound gives \(m(F_n)\le4\log\theta+\log5\).
The fixed positive lower bound for each factor needs the smaller-circle argument at this same scale.
Indeed \(G^*(z)=\prod(1-\alpha z)\); on \(|z|=\rho=1/\lambda\) its exterior-root factor has modulus at least \(\rho\theta-1\) and every other factor at least \(1-\rho\).
The bound \(|G(z)|\le2^D\theta\) follows directly from the linear factors.
After cancelling the factor comparable to \(\theta\), strict dominance of \(\lambda G^*\) holds once \(n\ge C(D+1)\), since \(0<\rho<1\) is fixed.
On the unit circle that dominance also holds, so the one inner root of the exterior-parameter fiber lies strictly inside radius \(\rho\).
For any factor with relative norm \(\pm1\), v133's exterior-parameter product requires an inner root and its reciprocal belongs to the same factor, giving \(m(P)\ge\log\lambda\).
Every other factor has that same bound from the relative norm at a real embedding.
The count with multiplicity is thus \(O(\log(2k))\); this reasoning would not follow from a lower bound on the measure of the complete product alone.

The first two log coefficients agree with those of \((G^*)^4\), and reciprocity converts them to the two root traces of \(F_n\).
Negation reverses the first trace and preserves the second, so one sign gives an absolute discrepancy of at least \(4|5k-1-4^k|\).
The count and additivity give (1) for a single irreducible reciprocal unit preserving every positive power degree.
For \(0\le\gamma<1/4\), the proposed right side of (2) is \(O_\gamma(k^{4\gamma})\), even allowing its fixed prefactor, and (1) gives a left side \(k\log4-O(\log\log(2k))\).
There is no implication of a bounded upper measure for this sequence.

<a id="star-check"></a>
## Separate check of the graph trace, the Pisot seed and the growth bound

On 11 December 2026 at 05:29 UTC a second independent agent for Yin checked the fixed star construction, its graph calculation and the transfer estimates.
The agent had not taken part in developing this result and received the candidate and the subjects to check, without the original development discussion or prior v136 findings.
The reviewer read the retained journal text of James McKee on pp. 373–374 and the reference on p. 385.
McKee's equation (1) with his scalar parameter zero is the arm equation in the candidate; he attributes its Pisot property to McKee, Rowlinson and Smyth, *Salem numbers and Pisot numbers from stars*.
On p. 374 his formulas (3) and (5) give the trace in terms of the distinct nontrivial orders or the alternating gcd subsets of arms.
The citation supplies those formulas with their actual hypotheses.
The choice of prime patterns on a disjoint union of five-vertex complete graphs, its evaluation here and the application to the quartic fiber are separately justified by the candidate.

I recovered the residue of the rational term by dividing the numerator value \(\zeta^{-1}-1\) by \(a_i\zeta^{-1}\).
It equals \((1-\zeta)/a_i\), always nonzero in the summed residue over incident poles because the weights \(1/a_i\) are positive.
The initial crossing velocities of the simple zeros of \(C\) point inwards.
The reversal formula follows from \(H_i(1/z)=zH_i(z)\), so for positive \(s\) the only possible later crossing is at \(z=1\).
Its parameter is unique, and differentiating the rational equation in \(z\) there gives \(-s_0\sum H_i'(1)=1/2\).
At \(s=1\) the sum of the \(H_i\) exceeds one at \(r-1\) and is below one at \(r\).
Therefore exactly one root has escaped; every other root is strictly inside.
The constant \(1-r\) rules out zero roots, so a second monic integral factor with all roots inside is impossible by its nonzero integral constant term.
Irreducibility and the nonunit constant also rule out a common root with \(G^*\).

For each nonempty \(J\), the union formula uses the trace \(-1\) of the nonidentity elements in a nontrivial finite cyclic group.
Its signed contribution is thus \((-1)^{|J|}\) if some prime divides every selected arm, equivalently if the complementary vertices contain both ends of an edge.
For independent complements, first choose no vertex or one of five in each clique.
Their total weight is \((-1)^{5k}(1-5)^k=4^k\).
The sum over all \(J\) is zero, and the empty \(J\) contributed one on the edge-containing side.
Consequently \(T_1(C)=-4^k-1\).
The coefficient of \(z^{-1}\) in the ratio \(G/C\) at infinity is \(-r\), giving \(T_1(G)=r-4^k-1\).
Since the denominators and numerators of all arms have vanishing linear coefficients at zero, \(G'(0)=(1-r)(1+4^k)\).
The two Taylor coefficients are nonzero for all parameters considered.
The sizes of the \(10k\) primes and the degree bound by the sum of the arm lengths give the required \(\log D=O(k\log(2k))\).

For the delayed quartic fiber I checked the seed hypotheses of monicity, coprimality, and the endpoint and linear coefficients.
With \(\rho=\lambda^{-1}\), the factors \(1-z\alpha\) for all interior seed roots have modulus at least \(1-\rho\) on \(|z|=\rho\).
The unique exterior one gives at least \(\rho\theta-1\), eventually \(\ge\rho\theta/2\).
Thus a delay only linear in \(D\) suffices for the small-circle Rouché inequality, within the cubic delay chosen for all-power degree preservation.
Rouché at the unit circle and the smaller circle gives exactly one zero in both disks of the fiber above \(\lambda\).
This is the radial input of the relative norm bound for every individual factor, including the norm-unit case.
The total logarithmic measure is \(O(\log(2k))\), and each factor contributes at least \(\log\lambda\), counting repeated factors with multiplicity.
Negating the parent flips \(T_1\) and keeps \(T_2\); the maximum of the two absolute differences is at least the full absolute first trace.
Division by the factor count therefore leaves some actual irreducible unit with discrepancy \(\gg4^k/\log(2k)\).
The upper measure bound implies \(\exp(\gamma m(P))=O_\gamma(k^{4\gamma})\), dominated by the lower bound \(k\log4-O(\log\log(2k))\) for the discrepancy logarithm when \(0\le\gamma<1/4\).
This checks the stated growing-measure obstruction.
The argument does not place the examples in a fixed compact positive measure interval.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |
| [Second finding](#star-check) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Growth statement](../../claims/Yin_C_G0147_v136.md#growth) | Individual reciprocal unit, true first coefficient, total measure and degree, excluded rate and open window. |
| [Finding](#finding) | [Pisot star](../../claims/Yin_C_G0147_v136.md#star) | Arm count, lcm, pole residues and movement, only circle crossing, real exterior root, irreducibility and reversal. |
| [Finding](#finding) | [Graph and trace](../../claims/Yin_C_G0147_v136.md#trace) | Intersection signs, empty set, independent-set count, first trace, nonzero derivative and dimension. |
| [Finding](#finding) | [Individual-factor lift](../../claims/Yin_C_G0147_v136.md#lift) | Polynomial delay, explicit smaller-circle dominance, norm dichotomy and multiplicity count, sign and extraction. |
| [Finding](#finding) | [Prime availability](../literature/Ked07/Yin_U001.md#siegel-walfisz) | Existence of the required distinct primes of size \(O(k^2)\). |
| [Finding](#finding) | [McKee source](../literature/McK00/Yin_U001.md#mck00-u001) | Star equation, pole set and first trace with distinct arms on printed pp. 373–374. |
| [Finding](#finding) | [Fixed quartic](../../claims/Yin_C_G0147_v129.md#fiber) | Seed hypotheses, delay threshold, nontorsion reciprocal factors, all positive power degrees and total upper bound. |
| [Finding](#finding) | [Relative norm and inner roots](../../claims/Yin_C_G0147_v133.md#poles) | Both types of norm, inner-root count over \(\lambda\), strict annular radius and individual lower bound. |
| [Second finding](#star-check) | [Degree-preserving units and growth](../../claims/Yin_C_G0147_v136.md#growth) | Exact class, first-index conclusion, growth comparison and interval limitation. |
| [Second finding](#star-check) | [Pisot arm equation](../../claims/Yin_C_G0147_v136.md#star) | Pole residues, inward velocities, unique simple crossing and irreducibility of the polynomial with nonunit constant. |
| [Second finding](#star-check) | [Alternating graph sum](../../claims/Yin_C_G0147_v136.md#trace) | Independent sets, the omitted empty set, trace and coefficient signs, and degree growth. |
| [Second finding](#star-check) | [Delay and factor extraction](../../claims/Yin_C_G0147_v136.md#lift) | Explicit small-circle estimate, applicability to all fibers, repeated factors, sign and first trace. |
| [Second finding](#star-check) | [McKee's star equation and trace](../literature/McK00/Yin_U001.md#mck00-u001) | Directly checked the source parameters and trace formulas and the stated original attribution. |
| [Second finding](#star-check) | [Prime estimate](../literature/Ked07/Yin_U001.md#siegel-walfisz) | Modulus-one availability of \(10k\) primes in the indicated range. |
| [Second finding](#star-check) | [Quartic transfer](../../claims/Yin_C_G0147_v129.md#fiber) | The delay, coefficient length, all-power degrees, reciprocity and total measure. |
| [Second finding](#star-check) | [Relative norm and interior roots](../../claims/Yin_C_G0147_v133.md#poles) | Actual radial threshold and individual factor measure for the one-exterior-root seed. |
