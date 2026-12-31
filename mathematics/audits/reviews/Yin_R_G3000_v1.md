---
author: Yin
---

# Independent review of the two possible weights on the noncyclotomic factor

## Finding

I find the conditional dichotomy (1) and the decomposition (2) in C1006 v5 proved for each fixed \(0<a<2/3\), including the stated interval \(1/2<a<4/7\) and its two endpoints.
For each sufficiently large member of the sequence the same alternative holds at every conjugate of \(Q\).
The alternative may depend on the member.

At 2026-12-31T01:11 UTC I completed this review as a separate Codex agent for Sheng Yin in a fresh context with no role in developing the proof.
I checked the entire working file [Yin_C_G1006_v5.md](../../claims/Yin_C_G1006_v5.md#statement) with SHA-256 `2F2984BAD20069DA290CCE151D0DA0DBFE5A924EC2DB7854A8BB069654EAEDF4`.
The assignment supplied the problem, delegation and prior acceptance context.
I formed my initial finding from the fixed proof and the mathematical portions of its cited inputs with assessment histories excluded.
I then checked the relevant input decisions and source inspection limits.
I used no development dialogue, author defense or earlier review verdict to establish a step.

### Measures and scales

The coefficient bound at bounded degree forces \(d\to\infty\) along a sequence of positive measures tending to zero.
Hun74, Lemma III.6.11, makes a product of primitive integral factors primitive, so clearing denominators in a rational factorization of the primitive polynomial \(P\) leaves a scalar \(\pm1\) after removing contents.
Additivity and nonnegativity would give a lower degree factor of positive measure at most \(\mu\), contradicting the strict decrease in C933 v35 (9).
Both end coefficients of each integral factor of \(D_0\) are units.
Thus \(Q\) has degree at least two, and both irreducibles \(P,Q\) have nonzero nontorsion roots for large \(d\).

I accept Vou96, Corollary 2, at the inspected statement scope with \(n h(\alpha)=m(F)>2/(\log(3n))^3\) for the primitive minimal polynomial \(F\) of degree \(n\), up to sign.
This gives \(\mu\gg L^{-3}\) and forces \(\deg Q\to\infty\).
The use of Den09 concerns the total measure including the leading coefficient, so its flagged height normalization has no effect here.
I checked these source uses against the cited local records without reauditing the original proofs.
Since \(N<d\), comparison with \(Q\) gives \(\mu<m(Q)=m(D_0)\le(1+o(1))\mu\).
For each of \(P,Q,D_0\) the sum of all logarithmic radii is zero, so the interior depth equals the total measure and each absolute logarithmic radius is bounded by it.

The denominator \(PD_0\) is one at zero.
Coprimality of \(P\) and \(zP'\) precludes a zero discrepancy numerator since it would force \(P\mid D_0\).
Hence \(d/L\ll k\le d+N\).
With \(\eta=1/(BL^6)\), the last three ratios in (4) are bounded by constants times \(B^{3/2}/d\) times \(L^8,L^{15},L^5\), respectively.
For fixed \(0<a<2/3\) all tend to zero and \(d\eta\to\infty\).

### Reflected roots and boundary estimates

I checked (5) of C1004 v5 using only its polynomial hypotheses.
The reversed polynomial of \(D_0\) gives one squarefree layer, whose smoothed squared moments at \(1-1/N\) cost \(O(N\log N)\) by its integral discriminant.
The circle comparison costs \(O(1)\) plus the square root of that bound times \(\sqrt{\log N}\), giving \(O(\sqrt B\,L)\) for the logarithm of the maximum.
The differential equation hypotheses play no role.

For (6) the candidate uses the actual roots at \(\rho=1-1/d\).
Reflection gives equality in the unsmoothed distance comparison for opposite sides and a nonnegative difference of squares for the same side.
Smoothing adds \((1-\rho)(1-\rho|u|^2)\) to the squared comparison with \(\rho|1-u|^2\).
Consequently every \(b_{il}\) is nonnegative, including when reflected points coincide.
In \(E+\sum_{i\ne l}b_{il}\) the off-diagonal kernel logarithms cancel exactly.
The ordered distances give the absolute discriminant, at least one by integral multiplication by \(D_0'\) modulo \(D_0\).
The remaining upper bound is \(NL+2(N-1)m(D_0)+O(N^2/d)=O(BL)\).
Each chosen nearest neighbor uses a distinct ordered pair even if two centers select each other.
The smoothed numerator is at least \(1/d\), yielding (7).

The linear factor identity in C904 v334 follows from the boundary factor \(|1-\bar w u|\) after division by \(\max(1,|x|)\).
The logarithm coefficients converge in square sum as the radius increases to one, and the Poisson kernel is bounded for each fixed interior point.
This justifies boundary roots and integrable logarithms even at cancellations.
Subtracting the two denominator logarithms adds both Green sums in (8).
The \(k\) zeros at zero contribute \(k\log|z|\) after subtraction of the numerator Green sum, and all its other terms can only lower the bound.

For \(|z|\le\rho\), the absolute deviation of the Poisson average of \(\log|D_0|\) from its mean is at most \(\sqrt{EL}\) since \(|z|^2/\rho\le\rho\).
The signed denominator term therefore costs \(O(\sqrt B\,L)\).
I checked the weak estimate in C1007 v1 (2) by the positive real part argument for sums \(J\) of \(m\) reciprocal linear factors.
The boundary mean of \(\Re(J/(u+J))\) is \(m/(u+m)\) by bounded convergence, and on \(|J|>u\) the integrand is at least \(1/4\).
Splitting the roots by side of the circle and allowing the exterior constant terms gives \(\nu\{|T|/d>y\}\ll1/y\).
Multiplying the tail by \(2d\) for Poisson averaging and integrating above \(2L\) costs \(O(1/d)\), with at most \(2L\) below.
The numerator length bound and the cost \(\log d\) of restoring the factor \(d\) now give (9).

### Depth retained by the disks

Shallow centers lose at most \(2B\eta=2L^{-6}\) in depth.
For each center discarded because of a close neighbor, \(Bh_\beta L^{12}<\log(1/\delta_i)\), so (7) bounds this further loss by \(O(L^{-11})\).
Both losses are \(o(\mu)\).
For the remaining centers \(r_\beta\le e^{-L^6}=o(\eta)\), and their separation is at least the larger of the two corresponding radii \(r_\beta,r_\gamma\).
The forbidden intervals for \(P\) have total length at most \(r_\beta/50\) inside a choice interval of length \(r_\beta/8\).
Thus the disjoint disks isolate their respective \(D_0\) roots and their circles have the stated lower distance bounds to both root sets.
Uniformly on each closed disk the depth differs from \(h_\beta\) by \(O(e^{-L^6})\), placing it inside \(0<|z|\le\rho\).

Fix an interior root \(\xi\) of either denominator and set \(v=-\log|\xi|\).
For a layer \(h\le h_\beta<2h\), the series in (12) has Cauchy–Schwarz factor \(O(1/h)\) since \(e^{-2h}/\rho\le e^{-h}\).
All summands \(p_i\) are positive and those at centers are comparable to \(h/(h^2+\Delta_\beta^2)\) uniformly up to angle \(\pi\).
Thus an arc of angular radius \(O(h)\) contains \(O(Bh+\sqrt{BL})\) layer centers.
If \(|\beta-\xi|<h/4\), the distance identity gives \(\Delta_\beta=O(h)\) and \(v\asymp h\).
The arc count for \(h\le B^{-1/2}\) and the total depth bound \(m(Q)/h\) for larger \(h\) give \(O(\sqrt{BL})\) such centers.
Their individual Green suprema are at most \(K_\beta+\log(200d)=O(BhL^{12})\), including the case \(\xi=\beta\).
The near contribution per layer is therefore \(O(B^{3/2}L^{25/2}v)\).

At all other centers the circle displacement is \(o(h)\) and the squared distance to \(\xi\) is bounded below by a constant times \(h^2+\Delta_\beta^2\).
The identity for twice the Green function as a logarithm gives both factors \(1-|z|^2=O(h)\) and \(1-|\xi|^2\le2v\).
Consequently the supremum is \(O(vp_i)\), even for arbitrarily small \(v\).
The far contribution per layer is \(O(v(B+\sqrt{BL}/h))=O(B^{3/2}L^{13/2}v)\).
The \(O(L)\) layers cost at most \(O(B^{3/2}L^{14}v)\) in total.
Summing separately over interior roots replaces \(v\) by \(m(P)+m(D_0)\), proving (11) with both Green sums.
The centers exceeding \(kh_\beta/4\) thus lose \(o(\mu)\) in depth.

### Counting roots and taking the resultant

On a surviving circle the uniform error in (9) is \(o(kh_\beta)\), giving \(|T-R|\le e^{-kh_\beta/2}\).
The partial fractions of \(R\) have residues \(-xc_x\), and their subtraction leaves a polynomial bounded at infinity and zero at zero.
Integrating \((T-R)/z\) gives \(2\pi i(c_\beta-n_\beta)\) with the indicated sign, including at a canceled pole.
The circle length and \(|z|\ge1/2\) give (14).
Disjointness charges each paired root of \(P\) at most once, with total error \(O(d e^{-L^6})=o(\mu)\) in replacing its depth by the center depth.
Hence \(\sum n_\beta h_\beta\le\mu+o(\mu)\) on the survivors.
Removing centers with \(n_\beta\ge2\) loses at most \(\mu/2+o(\mu)\), leaving at least \((1/2-o(1))\mu\) on \(\mathcal A\).

At each such center the two possible counts give \(|c_\beta(c_\beta-1)|\le2e^{-kh_\beta/3}\).
The sign in \(A_0(\beta)=-c_\beta\theta D_0(\beta)\) gives \(J(\beta)=c_\beta(c_\beta-1)(\theta D_0(\beta))^2\).
Fourier coefficient bounds give \(\ell(\theta D_0)\le N(N+1)\|D_0\|_\infty\).
For \(J\ne0\) the JT26 convention and the unit leading coefficient give the exact absolute resultant \(\prod_{Q(x)=0}|J(x)|\).
Multiplication by \(J\) in the integral power basis modulo \(Q\) has this absolute determinant by evaluation at the distinct roots.
If nonzero, its logarithm is nonnegative, yet summing over all conjugates bounds it above by
\[
 O(B^{3/2}L)+2N m(Q)-\frac{k}{3}\sum_{\beta\in\mathcal A}h_\beta
 \le o(k\mu)-(1/6-o(1))k\mu<0 .
\]
Here \(N=o(k)\) controls the entire exterior contribution.
Irreducibility forces one factor of \(J\) to vanish modulo \(Q\), and the unit leading coefficient ensures integral division.
For \(J=0\) one factor already vanishes identically.
The two divisibilities are incompatible since \(xD_0'(x)\ne0\) at every root of \(Q\).
The resulting common weight is zero or one, and summing the weight-one terms gives \(-\theta Q/Q\), leaving at most \(2B\) distinct roots of unity in (2).

### Limits

For \(a\le0\) bounded degree of \(Q\) contradicts the height bound.
At \(a=2/3\) the requirement \(B^{3/2}L^{14}=o(k)\) fails by \(k\le d+N\).
The argument supplies no threshold claim beyond the proved range.
It assumes the rational approximation with all the stated bounds and leaves its existence, the rank question and the cyclotomic weights unresolved.
This finding covers the intermediate implication alone and gives no Task verdict.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1006 v5 introduction](../../claims/Yin_C_G1006_v5.md#origin) | I distinguished the motivation from the hypotheses on the rational approximation. |
| [Finding](#finding) | [C1006 v5 statement](../../claims/Yin_C_G1006_v5.md#statement) | I checked the sequence quantifiers, both exclusive alternatives, cancellation convention and decomposition (1)–(2). |
| [Finding](#finding) | [C1006 v5 scales](../../claims/Yin_C_G1006_v5.md#scale) | I checked irreducibility, depth, finiteness of the order and all estimates in (3)–(4). |
| [Finding](#finding) | [C1006 v5 moments](../../claims/Yin_C_G1006_v5.md#energy) | I checked (5)–(7), including the ordered pair losses and integral discriminant. |
| [Finding](#finding) | [C1006 v5 Poisson estimate](../../claims/Yin_C_G1006_v5.md#poisson) | I checked boundary convergence, both denominator signs, the weak tail integral and (8)–(9). |
| [Finding](#finding) | [C1006 v5 disks](../../claims/Yin_C_G1006_v5.md#disks) | I checked both initial losses, permissible radii, disjointness and uniform depth in (10). |
| [Finding](#finding) | [C1006 v5 Green sums](../../claims/Yin_C_G1006_v5.md#green) | I checked (11)–(13) for every direction, both distance regimes and summation with the pole depths. |
| [Finding](#finding) | [C1006 v5 counts](../../claims/Yin_C_G1006_v5.md#counts) | I checked the discarded depth, residues, pairing of roots and the surviving mass in (14)–(15). |
| [Finding](#finding) | [C1006 v5 resultant](../../claims/Yin_C_G1006_v5.md#resultant) | I checked the zero polynomial case, the integral product over all conjugates, exact divisibility and recovery of (2). |
| [Finding](#finding) | [C1006 v5 range](../../claims/Yin_C_G1006_v5.md#limits) | I checked the extension to each fixed exponent in the open interval from zero to two thirds and the endpoint limitations. |
| [Finding](#finding) | [C933 v35 records](../../claims/Yin_C_G0933_v35.md#records) | I used (9), bounded degree finiteness and the irreducibility argument for strict records. |
| [Finding](#finding) | [C1004 v5 statement](../../claims/Yin_C_G1004_v5.md#statement) | I checked that (5) requires only the polynomial hypotheses satisfied by the squarefree denominator. |
| [Finding](#finding) | [C1004 v5 moments](../../claims/Yin_C_G1004_v5.md#moments) | I checked the squarefree layer and circle bound and the change of smoothing radius in C1006 v5. |
| [Finding](#finding) | [C904 v334 linear factors](../../claims/Yin_C_G0904_v334.md#smoothing) | I checked the reflected linear factor and its boundary limit in square mean. |
| [Finding](#finding) | [C1007 v1 conventions](../../claims/Yin_C_G1007_v1.md#statement) | I checked the rational degree and probability arclength conventions for the derivative estimate. |
| [Finding](#finding) | [C1007 v1 derivative](../../claims/Yin_C_G1007_v1.md#derivative) | I checked (2) with the polynomial of degree \(d\) and threshold \(dy\), including circle roots. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the natural logarithm, leading coefficient and boundary zeros in arXiv v1, Section 1, pp. 1–2. |
| [Finding](#finding) | [Hun74 primitive products](../literature/Hun74/readme.md#primitive-products) | I checked the use of Lemma III.6.11 on pp. 162–163 over the integers. |
| [Finding](#finding) | [Vou96 U001](../literature/Vou96/Yin_U001.md#height) | I checked the hypotheses and total measure in Corollary 2 of the author manuscript, arXiv v1, pp. 1, 3–4. |
| [Finding](#finding) | [JT26 U001](../literature/JT26/Yin_U001.md#polynomial-conventions) | I checked the resultant, coefficient length and circle norm conventions in arXiv v1, Section 2, pp. 5–10. |
| [Finding](#finding) | [C1006 v3 limits](../../claims/Yin_C_G1006_v3.md#limits) | I checked the open multiplicity question as motivation only. |
| [Finding](#finding) | [S72 late power sums](../../strategies/Yin_S_G0072.md#late) | I identified the cited topic solely as the origin of the question. |
| [Finding](#finding) | [Individual continuation](../../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) | I identified the cited continuation as the delegation context only. |
| [Finding](#finding) | [Common contract](../../tasks/Yin_T_G0002_v1.md#contract) | I compared the conditional conclusion with the unrestricted question for total measure solely to delimit this review. |
