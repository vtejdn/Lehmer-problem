---
author: Yin
---

# Independent review of the complete rational pullback over number fields

## Finding

At 2026-12-26T20:25 UTC I found the full [C904 v290 argument](../../claims/Yin_C_G0904_v290.md#statement) valid under its stated hypotheses, including (2), (3), the sharp limit, the consequences and both final examples.
I checked the working file with SHA-256 `8FF1893CF3603FF3E37FFF6B42A2FFF044332B5B3B5EEBF9B8685992FC8380C4`.
I acted as an isolated reviewing agent for Sheng Yin and had no role in developing the proof.
I received the fixed input, the mathematical scope and requested checks, and formed my initial findings from the candidate and the relevant mathematical passages of its dependencies before checking selected input decisions, earlier findings and source evidence.
No development dialogue, author defense or prior verdict on this candidate entered the review.
The earlier reviews below concern only the indicated input interfaces.

For each fixed \(M_0>0\) and \(m(P)\le M_0\) as in the statement, every quotient outside the scalar Laurent monomials satisfies
\[
 \frac{\mathfrak m(F)}d\ge c_*-C(M_0)\frac{\log(2d)}{\sqrt d}
\]
for the complete product, with no restriction on the degree of the map.
The absolute error at the original torus retains the exponent span in (2).
Neither estimate supplies a uniform lower bound for a selected factor.
This is an intermediate proof review with no Task decision.

### Heights and common factors

Extending a complex embedding preserves the embedded rows and permutes the full root list.
Above a finite prime the log norms of the original lists scale by the relative \(ef\), whose sum is the relative field degree.
Counting both members of a complex pair and dividing both sums by \(D\) preserves the heights and errors even for fractional coefficients.
Scaling each polynomial locally to have maximum one gives nonzero reductions with nonzero product in the Laurent domain.
This proves Gauss multiplicativity.
The translation argument in v276 retains a chosen coefficient and removes a second term on an intersection of measure at least half the squared sublevel measure.
Its power bound after scaling gives integrable logarithms for each fixed input, which suffices for Fubini.
Successive Jensen bounds using the same leading coefficient at every embedding give nonnegative absolute height by the product formula.

For a common multiplier \(C\ne0\), the changes in \(T,\mathfrak m(F),\mathfrak m(W)\) are respectively \(\mathfrak m(C),d\mathfrak m(C),2\mathfrak m(C)\), since the extra derivative terms cancel.
The pointwise errors off the null zero sets and all finite errors stay unchanged, as does \(2T-\mathfrak m(W)\).
For a jointly primitive integral pair over \(\mathbb Q\) the finite loss is the log content, with the opposite sign in the height of the product.
These computations justify use of the joint formula on unreduced rows without any coprimality hypothesis from v279.
Nonconstancy excludes identically zero fibers and gives \(W\ne0\) in the chosen variable.

### Regularization and finite places

In either chart reciprocity gives \(e=-\log|P(w)|\) with \(|w|\le1\).
For a circle of radius \(r>0\) and center \(a\), the negative logarithmic potential is \(-\log\max(r,|x-a|)\), also at the center and on the circle.
The signed energy inequality applies even when circles intersect.
Indeed each such potential is continuous and locally Lipschitz, with distributional negative Laplacian equal to \(2\pi\) times circle probability.
For a zero-mass combination the potential and gradient at infinity are respectively \(O(|x|^{-1})\) and \(O(|x|^{-2})\).
Integration by parts therefore gives the nonnegative Dirichlet form divided by \(2\pi\), with no boundary term at infinity, and polarization gives Cauchy–Schwarz.

Since \(e^{-M}=\min(1,\min_i\delta_i)\), the two radii for a root and the test point sum to at most \(\delta_i/(2d)\).
Their interaction is exactly \(-\log\delta_i\).
Replacing a distance by its maximum with a circle radius can only decrease the negative logarithm, so two averages for distinct roots give the claimed upper bound without separation.
The diagonal contributes \(d\log(4d)+e\), and the ordered off-diagonal terms contribute at most \(-\log\Delta_P\).
The unit circle has self-energy zero and contributes \(-b_i,-b_*\) against the small circles.
The bounds \(b_i\le\log^+|\alpha_i|+1/(2d)\) and \(b_*\le1/(4d)\) give the cross-term correction at most \(\mu+3/4\) and the two self-energy bounds in (4).
Hadamard applied to the Vandermonde rows of norm at most \(\sqrt d\max(1,|\alpha_i|)^{d-1}\), followed by squaring, gives the stated discriminant bound.

At a finite prime any positive depth forces both row norms to equal \(C_{\mathfrak p}\), as each root is a unit.
Subtracting the fibers bounds each minimum depth by the valuation in log units of the root difference.
Thus \(\int N^2=\sum_i t_i+\sum_{i\ne j}\min(t_i,t_j)\le e_{\mathfrak p}+b_{\mathfrak p}\).
Cauchy–Schwarz gives the first inequality of (5) on an interval of length \(u_{\mathfrak p}\), including the zero-length case.
Replacing the first row in \(W\) by a fiber leaves \(W\) unchanged, and the integral Euler multipliers have finite modulus at most one.
This gives the other half of (5), including primes of zero discriminant depth.

The product formula gives \(\Sigma_f b_{\mathfrak p}=\log\Delta_P\) exactly, including ramification.
Pairing \(B_0-\log\Delta_P+|e|\) with the finite terms \(e_{\mathfrak p}+b_{\mathfrak p}\) gives total \(B_0+E\) since the complex distribution has mass one.
The complementary factors sum to \(U\), so weighted Cauchy–Schwarz applies with exactly these two totals.
For \(x=E-c_0>0\), \(x^2\le Ux+(B_0+c_0)U\) gives (6).
The absolute value at infinity is taken after the full product logarithm at each point.

### On the original torus

The three logarithmic derivatives have numerators \(W,-W,W\) with the denominators displayed before (7).
The first bounds \(|W|\) by \(g^2K_1\) and the chosen fiber bounds it by \(g^2K_1\min_i\delta_i\).
A common shift puts every row and fiber in degrees zero through \(L\) without changing the ratios.
A nonzero coefficient polynomial in the remaining variables excludes identically zero specializations off a null set.
The root formula then uses at most \((2d+2)L\) inverse distances with multiplicities, even when some degrees drop.
For \(|a|\ge1/2\) integrating the stated lower bound on distance gives a half-power integral at most \(2/2^{1/4}\), and for smaller moduli \(\sqrt2\) suffices.
Taking square roots before logarithmic averaging gives precisely \(2\log(1+4(d+1)L)\).

Adding (5) to (7) subtracts the full height of \(W\), yielding \(0\le U\le Z\).
As \(B_0+c_0=O_{M_0}(d\log(2d))\) and \(Z=O(H_L)\), (2) follows.
For nonmonomial quotients \(T\ge c_*\) by reduction and v282.
Both \(H_L/(dT)\) and \(\log(2d)H_L/(dT^2)\) tend to zero when \(\log(2L)=o(d/\log(2d))\), without an upper bound on \(T\).

### Slices and the two determinants

Reciprocity permits swapping the rows, and a common shift changes the pullback by a monomial.
The chosen weights separate the union including the translated support of \(B\).
Thus the index of the first unequal normalized coefficient is independent of the phases and the embedding, because both terms at offset \(u\) acquire the same phase \(\omega^{v+u}\).
If every difference vanished the original ratio would be a scalar monomial.
In particular no slice has a constant quotient, even over a field containing every root.
Radial monotonicity follows from subharmonicity of the maximum of the two log moduli and separately of the log modulus of the product.
Haar translation recovers the original means at radius one.
Jensen using the constant coefficient \(a\ne0\) gives \(0\le H(t)\le T\) after adding \(\gamma\).
The finite lists remain fixed throughout.

For \(A(rz), B(rz)/(rz)^\ell\) the common Poisson denominator dominates both moduli inside by reflection of interior zeros, with circle zeros allowed by the square-summable logarithm series.
It has value \(e^{h'}\) at zero, where \(h'\le h_r+\ell t\).
The vanishing of the earlier differences gives determinant modulus \(|\Delta|r^ke^{-2h'}\).
Averaging a disk contraction \(f\) over the \(k\)-th roots of unity gives a contraction in \(z^k\).
The disk automorphism at the constant value and Schwarz's lemma give \(|f_k|\le1-|f_0|^2\), with the endpoint following by constancy.
For normalized constant moduli \(p_1,p_2\) this bounds the determinant by \((p_1+p_2)(1-p_1p_2)\le1-(p_1p_2)^2\).
Consequently \(x>0\) and \(y\ge-\log(1-e^{-2x})\) in the candidate.
The finite bounds for \(ab,\Delta\) give the two lower bounds \(-2\gamma\) on their mean log moduli.
Thus \(\mathbb E_0 x\) and \(\mathbb E_0 y\) are at most \(2H(t)+2Jt\), using \(2\ell+k\le2J\).
Convexity and decrease give \(2H(t)+2Jt\ge q(2H(t)+2Jt)\).
The fixed point is \(\log\varphi=2c_*\), where \(\varphi=(1+\sqrt5)/2\), proving (9).

For \(\ell>0\) the determinant of the original columns at \(0,\ell\) is \(ab\) up to phase.
For \(\ell=0\) the columns at \(0,k\) give \(\Delta\).
Only this \(\Delta_0\) needs to be invariant under subtracting a multiple of \(B\) from \(A\).
Its finite modulus is at most \(C_{\mathfrak p}\|A-\alpha_i B\|_{\mathfrak p}\) for every \(i\).
The mean of the log modulus of \(aB-B(0)A\) lies between \(\log|\Delta_0|-jt\) and \(2h_r+\log2\), since the maximum of the two constant moduli is at most \(e^{h_r}\).
Averaging at \(t=s/4\) and using the product formula gives (10) with \(js/4\le1/4\).
This avoids any cost for primes dividing a large derivative multiplier.

### Annular averaging

For \(\ell>0\) the two fiber types have nonzero constants.
For \(\ell=0\) cancellation at zero makes the fiber proportional to \(aB-bA\), hence of order \(k\).
For any integer \(N\ge1\), the choice \(A=\alpha_1+z^N,B=1\) gives a fiber \(z^N\), \(J=N\), \(\Delta_0=-1\) and \(W=-Nz^N\).
The determinant bound gives zero finite depth even for primes dividing \(N\).
A top coefficient can also vanish, as in \(A=1+\alpha_1 z^N,B=z^N\), where the corresponding fiber is constant.
Neither case requires retaining the full degree in each fiber.

The first surviving coefficient of each list member is one field element times a phase by separation, with finite norm at most \(C_{\mathfrak p}\).
This holds for each fixed root index when roots and coefficients are embedded together.
After removing the power at zero, Jensen gives the sum of \(\log(\rho/|\beta|)\) over \(0<|\beta|<\rho\) with root multiplicities, namely \(m_\rho(Q)-\log|q_Q|-n_Q\log\rho\).
The sum plus the nonnegative deficit \(h_\rho+C_\mu-m_\rho(Q)\) is at most \(\epsilon_Q\).
The common pointwise majorant \(\log g+C_\mu\) bounds the integral of \(\big|\log|Q_1/Q_2|\big|\) by the sum of the two deficits.
Common factors canceled from the ratio can only reduce the Jensen sums.
The bound is independent of which admissible \(\rho\) is chosen on a slice, and the product formula gives \(\mathbb E_0\epsilon_Q\le H_*+C_\mu+1/3\).

For \(u=r/\rho\) one has \(s/6\le-\log u\le3s/4\), \(1-u\ge s/12\), \(|I_s|\ge s/(2e)>s/6\) and an interval in \(u\) of length at most \(s/2\).
The absolute differentiated kernel integrates to \(2u/(1-u^2)\le12/s\).
The initial power costs at most \(J\le1/s\).
For a disk factor of parameter modulus \(q\ge1/4\), the common angular term \(4uq\sin^2(t/2)\) in the squared distances is at least \(t^2/36\).
Outside \(|t|<s\) this gives \(36/(\pi s)\) for the normalized reciprocal-product integral.
Inside, the bound is \(72/s\) times the inverse distance to \((q,0)\) in the \((u,t)\) plane.
Its inverse-distance integral is at most \((2\pi+2)s\), using the disk of radius \(s\) and the remaining rectangle.
With \(dr=\rho\,du\) and \(2\pi|I_s|\ge s\) this costs at most \(648/s\).
For \(q<1/4\) the two distances are at least \(1/12,3/4\).
Thus \(700/s\) works, including singularities at intermediate radii after joint integration.
The numerator is at most \(2\log(1/q)\), so the constant \(2000\) covers the power, kernel and disk factors together.
Summing the \(2d+1\) estimates before applying log concavity proves (11).

### The Wronskian and the order of the limits

When \(\ell=0\), Jensen at the first term \(k\Delta z^k\) gives \(\lambda_s\le ks\le1\).
When \(\ell>0\), the centered estimate is valid for unequal degrees.
In the notation \(X=B_X O_X,Y=B_Y O_Y\) of the reflection calculation, set \(U_0=B_XB_Y\), \(S=m(X)+m(Y)\).
The degree \(k\) coefficient of \(U_0\partial\log(Y/X)\) divided by \(k\) is \(v_k\).
The two inner derivatives contribute a convolution weighted by \(1-2j/k\), bounded by \(e^S\) by Parseval and Cauchy–Schwarz.
For the outer logarithm the weights are \(1-j/k\) for \(0\le j<k\).
The Fejér mean of \(U_0\) has supremum at most \(e^S\), and the positive-index coefficients of \(\log(O_Y/O_X)\) are twice the corresponding Fourier coefficients of its real part.
The coefficient extraction samples the log modulus only at frequencies \(k-j>0\), so every real center is admissible, including for shared circle zeros by the same logarithm series.
The matching assertion in v5 requiring equal degrees is unused.

For the normalized \(X,Y\) of v290 the expansion of \(B/A\) gives \(v_k=J\Delta r^k/(\ell ab)\).
Subtracting the stated center leaves exactly \(Z_r\).
Multiplication by \(\ell|ab|r^\ell\) gives
\[
 J|\Delta|r^J\le
 \exp\!\big(m_r(W)+2m_r(A)-2\log|a|\big)(1+2\|Z_r\|_1).
\]
Thus (13) retains \(J\) even for \(A=1+z^N,B=z\) where \(J/\ell=N+1\) is unbounded.
For fixed rows, each polynomial log modulus has bounded positive part and a Jensen lower bound for its mean from a nonzero initial coefficient of fixed modulus at each embedding.
Their differences are therefore integrable as well.

Put \(A_s=\mathbb E_s\log|A|+\gamma\ge0\).
Then \(\mathbb E_s Z_r=-\lambda_s-2A_s\) and \(\mathbb E_s(Z_r)_+\le2(H_*-A_s)+D_s\).
Hence \(Y_s\le4H_*-2A_s+2D_s+\lambda_s\).
Averaging (13) uses \(-\mathbb E_0\log|\Delta|-2\gamma\le0\) and gives \(\lambda_s\le2H_*+1+\log(1+2Y_s)\).
Using \(\log(1+2y)\le1+y/2\) for \(y\ge0\) gives (12).

Now (7) gives \(\mathbb E_s M\le2H_*+\lambda_s+D_s\), and (10) adds at most \(2H_*+\log2+1\).
Together (11) and (12) bound \(U\) by a constant depending only on \(M_0\) times \(V=\log(2d)+\log(1/(Js))+H_*\).
Monotonicity puts \(H(s)\) below the annular joint mean including \(\gamma\), and the annular product mean with its original finite part below \(\mathfrak m(F)\).
Thus (6) costs \(O_{M_0}(V/\sqrt d)\) after division by \(d\), since \(V\ge\log(2d)\).

For fixed data and \(\delta\le1/2\), iteration leaves at most \(\delta^j T\), which tends to zero before the data vary.
The additive \(j\log4\) in the logarithm sums to \(\delta^2\log4/(1-\delta)\) after multiplying by \(1-\delta\).
At \(s=1/(dJ)\), (9) gives \(H(s)\ge c_*-1/d\) and \(\log(1/(Js))=\log d\).
This proves (3) uniformly in the field, dimension, support, height and map degree.
Nonnegativity covers the remaining bounded degrees by enlarging the constant.

### Consequences, examples and sources

For \(\lambda^2+\lambda=1\), the two linear rows have equal moduli on the circle at both real conjugates.
All finite maxima are one, and their joint logarithmic integral averages to \((0+\log\varphi)/2\).
They are coprime since \(1-\lambda^2=\lambda\) and their quotient has a zero and a pole in \(\mathbb C^\times\).
Taking \(L=1\) in (2) proves sharpness, including along cyclotomic polynomials of growing odd prime order, which are reciprocal of measure zero and irreducible by Eisenstein after translation.

If \(d\to\infty\) and \(\mathfrak m(F)=o(d)\), infinitely many nonmonomial quotients would contradict (3).
For the eventual form \(c\mathbf X^u\) the nonzero character has uniform distribution even for nonprimitive \(u\).
At finite places its two binomial exponents are distinct.
Each binomial thus contributes the projective height of \((c,\alpha_i)\), equal by rescaling to \(h(\alpha_i/c)\).
Factoring out \(B\) proves (15).
The height triangle inequality in both directions gives an error at most \(\mu/d\) per root, hence at most \(\mu\) in the signed difference.
The absolute local errors reduce to the one-variable pair by cancellation and Haar distribution.
For coprime rows \(B\) is a Laurent unit, and splitting in the primitive direction followed by a lattice basis change gives irreducible binomials.
For unreduced rows the extra \(B^d\) remains.
On shrinking records with \(\mathfrak m(F)=o(1)\), the signed bound gives \(dT=o(1)\).
This addresses the common substitution in S27 without needing the separate projected-support hypothesis.

In v35, finiteness in each degree at measure at most \(\log2\) gives strict decreases of growing degree if the gap fails.
Strict decrease excludes zero roots and proper factorizations, and the bound below \(\log2\) forces unit endpoints up to sign.
Smy71, p. 169, then gives reciprocity below the strict plastic-number threshold, hence constant term one after monic normalization.
These records have positive measure and are nontorsion.
A bounded subsequence of \(J(P)\) would give bounded pair height with the companion \(1\) in v199.
I checked the direction used there.
The first surviving integer coefficient gives separation \(e^{-H}\) after division by the common denominator.
The rounded entropy bounds follow from the second and fourth moments with the two indicated Gaussian weights.
The bounded growth of a sumset of shifts and the threshold band of small squared weight make the joint output entropy strictly smaller than the input entropy by v199, (5)–(6).
The collision costs at most \(e^{-H}/4\) before restoring tails of size below \(e^{-H}/2\), yielding an exact short presentation.
The bounded-character descent in v154 preserves both original specializations, lowers rank with finite branching at a common nontorsion root and leaves only cyclotomic common factors apart from Laurent units and scalars.
The reduced numerator is \(P\), so a cyclotomic multiple has bounded integer length, hence bounded support.
DS17 isolates zero for this support size, contradicting \(m(P)\to0\) through positive values.
Thus \(J(P)\to\infty\).

The difference quotient gives \(Q-1\) divisible by \(z^dP\), so \(P(R)\) contains \(P\) exactly once while the map fixes every root.
The degrees of the monic \(R,P(R),Q\) are \(3d,3d^2,3d^2-d\).
On the circle \(|P|^2=|R-z|\) gives both inequalities for the maximum and hence \(|T-2J(P)|\le\log2\).
Subtracting \(\mu\) in (2) with \(L=3d\) gives the claimed error.
After division by \(dJ(P)\) the linear losses vanish, and the squared relative square-root loss is \(O(\log(2d)/(dJ(P))+\log^2(2d)/(dJ(P)^2))=o(1)\).
It follows that \(m(Q)/(dJ(P))\to2\) along the hypothetical shrinking records.

In the finite example expansion gives \((273,693,441)=21(13,33,21)\), with primitive last triple and \(W=-21z\).
At \(7\) the sum of depths is \(q\) and no overlap is possible.
At \(3\) the product and sum of the two constants have depth \(q\), forcing equal depths \(q/2\) by the strict ultrametric equality for unequal depths.
The linear coefficient has depth \(q\), so these are the fiber depths.
Then \(u_{\mathfrak p}(e_{\mathfrak p}+b_{\mathfrak p})=(q/2)(2q)=q^2\).
There is no loss elsewhere, and normalization gives \(\log21\).

**Source scope.**
I found the recorded source evidence sufficient for the uses above.
I used the local passages and their edition and inspection records, without a new audit of the original publications.
Den09 supplies the total measure convention only, with the degree correction for heights supplied by Smy08.
Hay59's centered (1.2) supplies the log modulus formula after removing any initial power, including its radial term.
The malformed general display is unnecessary.
Mah64, Theorem 1, p. 261, and CGHR23, §4, pp. 154–155, identify the discriminant estimate and differentiated Poisson–Jensen method through v919, v901 and their source checks.
The row bound and the uniform annular constants were checked directly here.
For the conditional record example I accept Smy71, BMZ07 Theorem 4.1 on the components of codimension at least two with trivial twists, and DS17 Theorem 2 at statement and applicability depth.
The selected-factor and projected-support comparisons supply no additional premise for (2) or (3).

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Question and comparisons](../../claims/Yin_C_G0904_v290.md#origin) | Scope of the common substitution and comparison with the rational and selected-factor settings. |
| [Finding](#finding) | [C904 v290 statement](../../claims/Yin_C_G0904_v290.md#statement) | All hypotheses, normalizations, absolute errors (1), bounds (2) and (3), uniformity and exceptional quotients. |
| [Finding](#finding) | [Complex point](../../claims/Yin_C_G0904_v290.md#energy) | Both charts, all three radii, signed energies, diagonal and discriminant in (4). |
| [Finding](#finding) | [Finite losses](../../claims/Yin_C_G0904_v290.md#finite) | Gauss maxima, ordered depths and both inequalities in (5). |
| [Finding](#finding) | [Combined error](../../claims/Yin_C_G0904_v290.md#budget) | Discriminant cancellation, weighted Cauchy–Schwarz and quadratic bound (6). |
| [Finding](#finding) | [Original torus](../../claims/Yin_C_G0904_v290.md#boundary) | Logarithmic derivatives, (7), half-power integral, full Wronskian height and (2). |
| [Finding](#finding) | [Smaller circles](../../claims/Yin_C_G0904_v290.md#slices) | Order-preserving slices, phase independence, radial means, disk normalization and (8)–(9). |
| [Finding](#finding) | [Coefficient determinant](../../claims/Yin_C_G0904_v290.md#minor) | Both choices of columns, finite depth and (10). |
| [Finding](#finding) | [Annular estimate](../../claims/Yin_C_G0904_v290.md#annulus) | Initial orders, Jensen sums, Poisson kernel, zeros and poles, probability normalization and (11). |
| [Finding](#finding) | [Wronskian scale](../../claims/Yin_C_G0904_v290.md#wronskian) | Both initial orders, centered coefficient extraction, (13), signed averages and (12). |
| [Finding](#finding) | [Iteration and sharpness](../../claims/Yin_C_G0904_v290.md#iteration) | Uniform recurrence (14), order of limits, small degrees, (3) and attaining family. |
| [Finding](#finding) | [Consequences](../../claims/Yin_C_G0904_v290.md#consequences) | Eventual form, (15), absolute versus signed error, common factors and geometric splitting. |
| [Finding](#finding) | [Fixed orbit](../../claims/Yin_C_G0904_v290.md#example) | Record criterion, exact multiplicity, degree, integrality, both error scales and the complement. |
| [Finding](#finding) | [Finite example](../../claims/Yin_C_G0904_v290.md#finite-example) | Content, Wronskian, depths at 3 and 7, equality and normalization. |
| [Finding](#finding) | [S27 test](../../strategies/Yin_S_G0027.md#test) | Only the mathematical goal of changing the conjugate product at small height. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | arXiv:0905.0604v1, §1, pp. 1–2, total measure, probability Haar integral and root formula. |
| [Finding](#finding) | [Den09 height correction](../literature/Den09/Yin_U001.md#height-normalization-finding) | Scope of the degree discrepancy on p. 1. |
| [Finding](#finding) | [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) | TIFR electronic text, Part I §1.2, pp. 1–4, centered (1.2), signs and boundary zeros. |
| [Finding](#finding) | [Smy08 U001](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | arXiv:math/0701397v2, §§1–4, pp. 322–327, scalar height, finite contributions and division by degree. |
| [Finding](#finding) | [C904 v279](../../claims/Yin_C_G0904_v279.md#statement) | Joint height (1), local maxima and field extension only. |
| [Finding](#finding) | [C904 v275](../../claims/Yin_C_G0904_v275.md#layers) | Local embedding multiplicities and norm conversion (16) used in v279. |
| [Finding](#finding) | [BGH21 U001](../literature/BGH21/Yin_U001.md#normalization) | §2, p. 4, integral ideal order, ramification, residue degree and absolute height. |
| [Finding](#finding) | [C904 v285](../../claims/Yin_C_G0904_v285.md#statement) | Absolute height (1), Gauss multiplicativity, nonnegativity and geometric factor conventions. |
| [Finding](#finding) | [C904 v285 application](../../claims/Yin_C_G0904_v285.md#application) | Projected support and nonbinomial factor conditions for the comparison only. |
| [Finding](#finding) | [C904 v276](../../claims/Yin_C_G0904_v276.md#sublevel) | Translation induction (5) after rescaling, integrability and null sets for each fixed input. |
| [Finding](#finding) | [C904 v282](../../claims/Yin_C_G0904_v282.md#statement) | Reduced pair and scalar monomial exclusion in the lower bound (2). |
| [Finding](#finding) | [C904 v282 slices](../../claims/Yin_C_G0904_v282.md#slice) | Separation, Poisson majorization, disk coefficient and determinant inequalities (5)–(8). |
| [Finding](#finding) | [C904 v282 parameters](../../claims/Yin_C_G0904_v282.md#parameters) | Unit parameters in (13) and both conjugates of the quadratic unit. |
| [Finding](#finding) | [C345 v172](../../claims/Yin_C_G0345_v172.md#disk) | Negative logarithmic energy and Cauchy–Schwarz on zero-mass measures only. |
| [Finding](#finding) | [C345 v919](../../claims/Yin_C_G0345_v919.md#statement) | Scope of the rational primitive pullback comparison (1) and signed powers. |
| [Finding](#finding) | [C345 v919 normalization](../../claims/Yin_C_G0345_v919.md#pullback) | Joint primitivity, content and rational-map restrictions in that comparison. |
| [Finding](#finding) | [C345 v919 finite argument](../../claims/Yin_C_G0345_v919.md#content) | Ordered pair count and the determinant bound underlying (2). |
| [Finding](#finding) | [C345 v919 scale](../../claims/Yin_C_G0345_v919.md#scale) | Radial and coefficient comparison (4) and the Vandermonde bound with Mah64 attribution. |
| [Finding](#finding) | [C345 v919 annulus](../../claims/Yin_C_G0345_v919.md#annulus) | Method of (9) and the change needed for fibers with vanishing constant. |
| [Finding](#finding) | [C345 v919 Wronskian](../../claims/Yin_C_G0345_v919.md#wronskian) | Derivative and first-discrepancy mechanism in (10)–(11). |
| [Finding](#finding) | [C345 v919 iteration](../../claims/Yin_C_G0345_v919.md#iteration) | Fixed-input remainder and geometric sums after (12). |
| [Finding](#finding) | [C345 v919 sharpness](../../claims/Yin_C_G0345_v919.md#sharpness) | Scope of the fixed rational map comparison only. |
| [Finding](#finding) | [C345 v363](../../claims/Yin_C_G0345_v363.md#rotation) | Comparison with the half-power circle integral only. |
| [Finding](#finding) | [C345 v901 annulus](../../claims/Yin_C_G0345_v901.md#annulus) | Differentiated Poisson formula, two-dimensional singularity estimate and CGHR23 attribution. |
| [Finding](#finding) | [C345 v901 centering](../../claims/Yin_C_G0345_v901.md#centering) | Removal of a real constant in the positive Fourier coefficients in (4). |
| [Finding](#finding) | [C345 v903](../../claims/Yin_C_G0345_v903.md#wronskian) | Centered two-polynomial bound, unequal degrees and Wronskian normalization. |
| [Finding](#finding) | [C917 v5](../../claims/Yin_C_G0917_v5.md#coefficient) | Reflection, Parseval and Fejér weights in the first coefficient estimate before matching. |
| [Finding](#finding) | [C345 v920 selection](../../claims/Yin_C_G0345_v920.md#selection) | Meaning of a single rationally irreducible factor and scope of the Salem example. |
| [Finding](#finding) | [C345 v920 limits](../../claims/Yin_C_G0345_v920.md#limits) | Fixed orbit versus cost of the other factors, for comparison only. |
| [Finding](#finding) | [C933 v35](../../claims/Yin_C_G0933_v35.md#records) | Strict decreases in (9), irreducibility, growing degrees and reciprocal units. |
| [Finding](#finding) | [Smy71 U001](../literature/Smy71/Yin_U001.md#smy71-u001) | Published pp. 169–175, evidence and endpoint qualification for the reciprocity theorem. |
| [Finding](#finding) | [Smy71 theorem](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Strict threshold on p. 169 for the eventual monic integer minima. |
| [Finding](#finding) | [C147 v199 criterion](../../claims/Yin_C_G0147_v199.md#criterion) | Bounded positive logarithm integral implies a uniform positive gap for these irreducibles. |
| [Finding](#finding) | [C147 v199 pair](../../claims/Yin_C_G0147_v199.md#height) | Companion one in (1)–(2) and bounded integer length. |
| [Finding](#finding) | [C147 v199 separation](../../claims/Yin_C_G0147_v199.md#separation) | Common denominator and first nonzero coefficient in (3). |
| [Finding](#finding) | [C147 v199 entropy](../../claims/Yin_C_G0147_v199.md#entropy) | Rounding, moments and strict inequality (4)–(5). |
| [Finding](#finding) | [C147 v199 shifts](../../claims/Yin_C_G0147_v199.md#supports) | Finite sumset growth and threshold band in (6)–(7). |
| [Finding](#finding) | [C147 v199 collision](../../claims/Yin_C_G0147_v199.md#collision) | Entropy deficit and restoration of discarded coefficients. |
| [Finding](#finding) | [C147 v154](../../claims/Yin_C_G0147_v154.md#descent) | Common nontorsion factors, rank descent and cyclotomic completion of the monic numerator. |
| [Finding](#finding) | [C345 v236 source](../../claims/Yin_C_G0345_v236.md#source) | BMZ07 Theorem 4.1, pp. 20–21, bounded relation for an untwisted power point. |
| [Finding](#finding) | [C345 v236 lattice step](../../claims/Yin_C_G0345_v236.md#descent) | Primitive quotient, finite branching and preservation of specialization. |
| [Finding](#finding) | [DS17 U001](../literature/DS17/Yin_U001.md#ds17-u001) | arXiv:1606.04376v2, p. 2, Theorem 2 for the nonzero integer multiple of bounded support. |
| [Finding](#finding) | [R2213](Yin_R_G2213_v1.md#finding) | C904 v279 fractional ideals, extension and common scaling. |
| [Finding](#finding) | [R2214](Yin_R_G2214_v1.md#finding) | C904 v279 local degrees and complex embedding counts. |
| [Finding](#finding) | [R2222](Yin_R_G2222_v1.md#finding) | C904 v285 finite and archimedean additivity and the application to a product of binomials. |
| [Finding](#finding) | [R2223](Yin_R_G2223_v1.md#finding) | C904 v285 successive leading coefficients, extension and signed maxima. |
| [Finding](#finding) | [R2209](Yin_R_G2209_v1.md#finding) | C904 v276 translated intersections and the sublevel exponent. |
| [Finding](#finding) | [R2210](Yin_R_G2210_v1.md#finding) | C904 v276 complex rescaling and logarithmic tails. |
| [Finding](#finding) | [R2218](Yin_R_G2218_v1.md#finding) | C904 v282 common boundary zeros, coefficient bound, deficits and quadratic unit. |
| [Finding](#finding) | [R2219](Yin_R_G2219_v1.md#finding) | C904 v282 disk normalization, determinant convexity and unit parameters. |
| [Finding](#finding) | [R562 v172](Yin_R_G0562_v172.md#finding) | C345 v172 energy convention and positivity for mass zero. |
| [Finding](#finding) | [R1162](Yin_R_G1162_v1.md#finding) | C917 v5 inner coefficient sum, circle logarithms and Fejér mean. |
| [Finding](#finding) | [R1490](Yin_R_G1490_v1.md#finding) | C345 v901 centering, annular integration and CGHR23 source check. |
| [Finding](#finding) | [R1494](Yin_R_G1494_v1.md#finding) | C345 v903 arbitrary center and unequal-degree argument. |
| [Finding](#finding) | [R1610](Yin_R_G1610_v1.md#finding) | C345 v919 pair count, annular estimates, centered coefficient, iteration and source locators for Mah64 and CGHR23. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | C933 v35 attainment, strict decrease and eventual reciprocity. |
| [Finding](#finding) | [R1473](Yin_R_G1473_v1.md#finding) | C147 v199 entropy collision, descent, gap and BMZ07 and DS17 applicability. |
| [Finding](#finding) | [R1408](Yin_R_G1408_v1.md#finding) | C147 v154 finite branching, specialization and terminal multiplicities. |
| [Finding](#finding) | [R562 v236](Yin_R_G0562_v236.md#finding) | C345 v236 BMZ07 field, dimension, twists and bounded character. |
