---
author: Yin
---

# Independent review of the lower bound for complete rational pullbacks

## Finding

I found no mathematical gap in the theorem, its full argument or the examples in [C345 v991](../../claims/Yin_C_G0345_v991.md#statement).
For the stated coprime integral generators and monic integral source, the argument gives absolute \(c>0\) and \(n_0\ge3\) such that \(m(F)\ge cn\) outside (2) whenever the number \(n\) of distinct source roots is at least \(n_0\).
The conclusion includes the zero measure exclusion and permits arbitrary multiplicities, coefficients and degrees.
The examples show why every form in (2) must be allowed.
This finding concerns the intermediate theorem only.
It makes no assessment decision or Task completion judgment.

Sheng Yin is the record author.
At 2026-12-27T13:34 UTC I completed this review as a delegated AI reviewer in a fresh isolated context with no role in developing the proof.
I read the entire working file `mathematics/claims/Yin_C_G0345_v991.md` with SHA-256 `FD81A59C5E8CCF01C6961A1B75E9DD25C7AA56ACE0ABB236B722583E1558ED2C`.
I first examined the fixed text and the relevant mathematical arguments in its cited inputs with assessment histories and selectors withheld.
I formed my initial findings before consulting the applicable decisions, source evidence and the two earlier reviews cited for source checks.
I used no development dialogue, author defense or prior verdict on this candidate.
The bindings below distinguish the calculations checked here from the comparisons and source attributions.

### Normalization, coefficients and the annulus

Negating the asserted uniform existence allows the next threshold to exceed the preceding \(n\) and the next proposed constant to tend to zero.
Thus the contradiction sequence covers the full quantifiers, including sequences with some zero measures.
The constant coefficient of each fiber is one, even in a degree drop, so Jensen gives \(0\le m_r(P_y)\le m(P_y)\) for \(r\le1\).
This permits removal of multiplicities in the upper bound (3).
Galois invariance and integrality apply to the monic product over all distinct roots before any deletion.
Its absolute discriminant counts each ordered difference once in (4).
The initial sign change preserves every fiber after relabeling.

In (5) the quotient \(B_P=P/O_P\) has boundary modulus \(e^{m(P)}\) and value one at zero after identical factors cancel.
The remaining logarithms have square-summable Taylor coefficients even for boundary roots, so twice the positive Fourier coefficients of the real part recover the positive Taylor coefficients.
The real center disappears since the Fejér polynomial has degree below \(k\).
The coefficient from differentiating \(B_X,B_Y\) uses the multiplier \(\theta(1-j/k)-j/k\), of modulus at most one.
Cauchy–Schwarz bounds the sum by the product of the two norms, and each summand for \(k>0\) uses a positive index on at least one side.
The squared norm of that tail for each factor is \(e^{2m(P)}-1\).
This proves uniform decay in (7) for the weighted calculation, including \(\theta=1/p\), and gives (6) at the first discrepancy for \(\theta=1\).
Unequal degrees and constant polynomials cause no change.

For the height comparison, independence excludes an identically zero phase combination and coprimality makes the maximum positive on each circle.
The phase average and the bounded positive part justify interchanging the two integrals.
The root formula then gives the direction \(H(s)\le H(-\log r)\le H(s/4)\) on \(I_s\).
At the auxiliary radius both the \(L^1\) norm of the boundary logarithm of the quotient modulus and the total Jensen weight of its zeros and poles are bounded by \(2(\log A_0+H(s/4))\).
Cancellation can only reduce the latter weight.
I checked the differentiated kernel norm \(2u/(1-u^2)\) with \(u=r/\rho_0\) and \(1-u\asymp s\).
For a disk factor near the annulus the inverse first distance integrates to \(O(s)\) on the small rectangle in radius and angle.
The second inverse distance and radial normalization cost \(O(1/s)\) each there, and the complementary angular integral of \(O(x^{-2})\) costs \(O(1/s)\).
The numerator leaves a cost \(O((1-|\alpha|)/s)\), summable by Jensen.
This verifies (8) even with singularities on individual circles.

### Three fibers and the loss in the discriminant

For the three ordered moduli, linear interpolation gives \(p_2\ge\delta L/(2D)\) and \(p_3\ge L\).
One endpoint is at distance at least \(D/2\) from the label of \(p_1\), so the corresponding determinant gives \(|\Delta|\le4Lp_1K\).
Their product gives the displayed lower estimate for \(|XYZ|\) with \(b+K\) in the denominator.
The first coefficient of \(\Delta\) has modulus \(Dbv\), so Jensen cancels \(\log(Db)\) and loses at most one from \(b\log r\).
Averaging (8) for just three pairs gives the stated recursion.
The remainder \(2^{-j}H(0)\) vanishes for each fixed input before taking any sequence limit.
The quotient coefficient at \(e^{-1/b}\) has modulus \(Dv/e\), giving (9) by (6).

Write \(d=|\mathcal B|\) and \(A=1+\log^+D+\log(1+\log^+(1/D))\).
For a discarded label near either endpoint the bound \(D+1\) suffices.
Otherwise (9) applies to the actual farthest pair with minimum separation at least \(\min(D,1)\), giving \(\log^+|y-a|\ll A+\mu_y\).
The triangle inequality through \(a\) bounds all ordered positive contributions touching the discarded set by
\[
 O\left(ndA+n\sum_{y\in\mathcal B}\mu_y\right)=o(n^2)A .
\]
This covers pairs of two discarded labels as well as mixed pairs.
As \(D\to0\), \(A=o(|\log D|)\) and the retained pairs cost order \(n^2|\log D|\) in negative logarithms.
As \(D\to\infty\), (9) puts all retained labels in two disks of radius \(e^{-c_1D}\).
At least \(|\mathcal A|^2/2-|\mathcal A|\) ordered pairs within the disks have logarithms at most \(\log 2-c_1D\) each, dominating the remaining \(O(n^2\log D)\) positive contribution.
Both alternatives violate (4).
Thus (10) costs only \(o(n^2)\) once \(D\asymp1\) is established.

Conjugation preserves \(\mathcal A\), so translation by the nearest integer to \(\Re a\) places it in a fixed disk and preserves the exceptional class.
For fixed truncation \(\delta\), weak convergence on that disk gives convergence of product integrals by a finite net in one variable.
The retained sum divided by \(|\mathcal A|^2\) has lower bound \(-o(1)\) off the diagonal, and the diagonal adds \(\log\delta/|\mathcal A|\).
Decreasing the truncation after the sequence limit gives (11) by monotone convergence from a constant upper bound.
This proves absolute logarithmic integrability and excludes atoms.
For (12), \(p\le\sqrt n\) and rounding up any fractional cell count stays within the available integer population.
The total mass error is \(O(p^{-1/2})\), the cell diameters vanish and \(p\eta_n\to0\).
Hence the same limit is obtained with distinct sampled labels and \(m(T)=o(1)\).

### The two orders in (13)–(20)

Two separated support neighborhoods supply sample points and hence a uniformly separated partner for every index.
The identity \(P_i\partial P_j-P_j\partial P_i=(y_i-y_j)W\) proves both bounds in (14) with the same constant.
Estimate (13) follows pair by pair from (8).
At \(J=b\) the leading term of \(W\) suffices for (15).

For a later first discrepancy, \(W=z^bC^2(bf-\partial f)\) and \(Q(0)=1\) give
\[
 \frac{W}{b z^b C^2 Q(z^b)}
   =1+(1-J/b)a_Jz^J+O(z^{J+1}).
\]
The term \(wG'(w)\) in \(Q\) removes all differentiated terms of the fixed polynomial at once.
Centering at \(\log J-\log b-b\log r\) and multiplying by \(br^b\) gives precisely (16), including \(r^{J+b}\).
Its left side is at least \(Je^{-2}/2\) by integrality, \(J\ge2b\) and \(Js\le1\).
I checked that \(m_r(X)\le2H_r+2+m(Q)\) and that the mean negative logarithm of \(|Q((rz)^b)|\) is bounded by the logarithm of the sum of the absolute values of its coefficients.
Also \(\log(L/|C|)\ge b\log r\) on this circle, so its positive part has mean at most \(H_r-m_r(C)-b\log r\).
These bounds and (14) control \(Z_+\) in (16).
The mean of \(Z\) is \(-E_0-m_r(X)\), placing the remaining \(E_0\) inside a logarithm on the right of the inequality for \(E_0>0\).
Absorbing half of \(E_0\) proves (15) uniformly in \(J/b\) for fixed \(G\).

The concentration limit (17) follows by taking convergent centers of shrinking disks with positive limiting mass and testing continuous cutoffs there.
In (18) the common positive logarithm \(B_*\) is charged at most \(\alpha\) times pointwise.
Its underlying logarithm has negative part bounded by \(\log(1+K_1/J)\) by the second bound of (14).
This gives the claimed mean estimate using (15).
For the remaining terms, the product probability of an active index and point is \(u\le\alpha\).
Conditional Jensen bounds their contribution by \(u\log(1+A'/u)\) with \(A'=C_1(1+H(s/4))/(Js)\), using the full integrals of the nonnegative \(K_i\).
This expression increases with \(u\) and extends to zero at zero.
It gives the loss \(\alpha\log(1/\alpha)\) without a factor growing with \(p\).

One fixed small \(\delta\) makes \(C_4\alpha_n(\delta)\le1/2\) eventually.
Iteration for each input gives (19) since \(\sum j2^{-j}<\infty\) and \(H(0)<\infty\).
For each fixed truncation the potentials converge uniformly on compact sets and both differ from \(\log|x|\) by \(O(M_0/|x|)\) at infinity.
This justifies the diagonal choice of \(\delta_n\) on the whole plane.
Then \(0<1/p\le\beta_n\to0\) and \(Js=\exp(-1/\sqrt{\beta_n})\) give a vanishing mean in (18), even with \(H(s/4)\) there.
Markov's inequality and the finite set of forbidden radii give \(\rho\) with the required contact bound and \(J|\log\rho|\to0\).
Smoothing replaces each distance by its maximum with \(\delta_n\) inside the logarithm.
The positive parts are bounded for each input and the smoothed mean is at least \(\log\delta_n\), ensuring absolute integrability.
Expansion against the sample cancels \(q\) and leaves \(m_\rho(T)/p\) plus the contact mean in (20).
These choices work anew after \(G\) has been fixed.

### Energy, convergence and analytic normalization

For (21) the truncated identity for \(-\log r\) is dominated by \(|\log r|\) because the integrand has constant sign for fixed \(r\).
The mass-zero condition cancels the constant, and the Gaussian expansion on a compact set integrates to a sum of squares with nonnegative weights.
This gives Cauchy–Schwarz for \(-E\) on the indicated differences.
For (22) the inner mean is \(\Phi_\rho(y)-q\ge-q\).
Together with bounded positive part on each compact product this gives absolute integrability even for \(\gamma=\nu\).
Smoothing increases the mutual integral, so (20) and (22) squeeze \(q+E(\nu,\sigma)\) to zero.
Consequently
\[
 -q\le E(\nu)\le 2E(\nu,\sigma)-E(\sigma)
                    \le -2q-E(\sigma)+o(1).
\]
Since \(q\ge\log v+b\log\rho\), (11) and \(b|\log\rho|\to0\) force \(v=1\) eventually, \(E(\sigma)=0\) and all the limits in (23).

In (24) the second difference \(\gamma-\sigma\) has fixed finite energy.
The mixed integrals exist by (22) and the stated hypotheses, so pairing with \(\nu-\sigma\) costs \(o(1)\).
Circle averages truncate below, and the disk average integrates this bound against \(2u\,du/h^2\).
This also verifies admissibility of the fixed smoothed probabilities.
The limit in (25) gives a nonnegative potential for every center and every positive radius, hence also at the varying arguments used in (30).
The circle of radius \(K>M_0\) gives the vanishing log tail (26).
I obtained \((|x-a|^2-h^2)/(2h^2)\) inside the disk and zero outside for the difference of the disk and circle potentials.
This checks (27) and the normalization \(\pi h^4/2\) of the associated kernel.
For fixed \(h\) dominated convergence against compactly supported tests of the center gives convergence after convolution.
Uniform approximation as \(h\downarrow0\) and the cutoff of total limiting mass one give weak convergence on bounded continuous tests.
The same tests determine a compactly supported law uniquely.
In particular (28) follows with a fixed truncation even if the image supports grow.

The boundary maximum in the Poisson construction is continuous and positive.
Uniform convergence of its extended log modulus and the maximum principle give the two disk bounds.
The log tail and \(m_\rho(C)\to0\) give \(O(0)\to1\), hence \(\|c_\rho-1\|_{H^2}\to0\).
Parseval on increasing radii gives the squared norm of \(u_\rho\) from its boundary modulus.
Replacing the truncated square by its version with \(\rho^{2b}\) changes the integrand by at most \(K^2(1-\rho^{2b})\).
This establishes (29) without any assumption of uniform integrability of the untruncated squares.

### Integer coefficients, the smaller circles and the late test

The function inside (30) has mean tending to zero.
Its positive part is bounded by the nonnegative truncated potential of \(\sigma\) plus a uniform vanishing error, and that potential has vanishing integral by (20) and (23).
This proves (30) and allows (7) for the actual dilates of \(C,T\), since even the unweighted measure of the sampled product tends to zero.
The use of logarithms of germs in (31) imposes no convergence requirement at \(\rho\).

In the induction for (32), a first nonzero coefficient at \((j-1)b<k<jb\) contributes exactly \([z^k]f\) to \(d_k\), a nonzero integer since \(C(0)=1\).
There are at most \(j-1\) preceding nonzero terms, all \(o(1)\), and \(\rho^k\ge\rho^{jb}\to1\) for fixed \(j\).
The uniform estimate (31) excludes this possibility even for varying \(k\).
At \(jb\) it gives \(d_{jb}=o(1)\), and the remaining integral in the coefficient formula converges since its integrand is a fixed polynomial on the sample disk.
The integer coefficient thus stabilizes.
At each finite list of positions \(jb\), (29) controls all coefficients of \(c_\rho\) of positive index uniformly, so the coefficients of \(u_\rho\) there tend to \(g_j\).
Taking finite sums first proves (33), and integrality makes \(G\) a fixed polynomial.

For each fixed \(t>0\) the circle \(r_t\) is eventually smaller than \(\rho\).
For each fixed \(l\ge\deg G\) the bounded analytic difference vanishes through \(lb\), giving the bound by a constant times \((r_t/\rho)^{lb+1}\).
Taking the upper limit in \(n\) and then increasing \(l\) gives uniform decay since \((r_t/\rho)^b\to e^{-t}\).
The denominator \(c_\rho\) tends to one in mean square on those circles, so division outside a set of vanishing probability is justified.
The comparison variable has fixed compact law \(\tau_t\) by Haar invariance under the power map.
This gives weak convergence even when there are poles on the smaller circle.

For (34) monotonicity applies to every fiber and \(m_{r_t}(V)\ge-t\).
Logarithmic pole singularities are integrable and the smoothing circle again supplies a lower bound for the inner mean.
For fixed \(t,\delta>0\) one passes first to the limit in \(n\) on bounded truncations from above of the nonnegative potential, then removes the upper cutoff.
This gives the required upper inequality without passing an unbounded test through weak convergence.
At fixed \(\delta\) the defining maps for \(\tau_t\) converge uniformly as \(t\downarrow0\).
Only then does \(\delta\downarrow0\) give (35) by decreasing kernels on compact products.
The polynomial \(G(w)-yw\) has constant term one, so Jensen gives nonnegative inner means and absolute logarithmic integrability against both \(\tau\) and \(\sigma\) by the compact positive-part bound.
Thus \(E(\tau,\sigma)=0\), \(E(\tau)\ge0\), and (21) forces \(E(\tau-\sigma)=0\).
Pairing with the disk and circle differences proves \(\tau=\sigma\).
Parseval now gives the exact equality (36).

On any subsequence of disagreements, (32) gives \(J/b\to\infty\) since the assertion holds eventually for each fixed multiple.
The second choice in (15)–(20) keeps the translated labels and their limit, hence the identical \(M_2\) in (29).
At the new radii both \(\rho^J\) and \(\rho^b\) tend to one.
The coefficient at \(J\) is \(a_J\rho^J c_\rho(0)+o(1)\) because only finitely many fixed \(g_j\) occur and every \(J-jb\) is positive.
Its modulus has lower limit at least one regardless of the size of \(a_J\).
The earlier positions still contribute \(\sum |g_j|^2=M_2\) and are distinct from \(J\).
This contradicts (29) and proves exact agreement.

### The maps, examples and scope

Coprimality now gives \(C=1\).
Almost every label has \(m(G(w)-yw)=0\) by (35) and nonnegativity.
In degree \(l\ge2\) the leading integer has modulus one and the product of root moduli forces every root onto the circle.
The conjugate reciprocal identity then fixes \(g_1-y=g_l\overline{g_{l-1}}\) for \(l\ge3\), impossible for the nonatomic law.
The remaining degrees give exactly (2) after undoing translation and the sign change.

For each indicated sign and integer translate, Galois invariance gives a monic integral source from the roots of unity.
The label equation has degree at most two and constant term one, so there are at least \(N/2\) distinct labels even with coincidences.
Multiplying \((1-\zeta^{-1}z^b)(1-s_0\zeta z^b)\) over the full list gives \((1-z^{bN})(1-s_0^Nz^{bN})\), including \(s_0=0\).
Both factors have logarithmic measure zero.
The bound for a complementary factor follows by additivity and leaves the measure of an individual chosen factor uncontrolled.

The comparison in v953 has the stated fixed pole fraction or bounded joint height hypothesis and requires small positive total measure.
Its two-label example is conditional on shrinking strict records.
The strict decrease excludes a lower-degree positive factor or a norm of no larger positive measure.
For a power that lowers degree, equal moduli in each extension fiber give the norm measure \(m(P)/[L:\mathbb Q(\gamma)]\), contradicting that decrease.
Below the strict Smyth threshold the irreducible monic record is reciprocal of even degree with constant term one.
The two eighth-root rotations in \(X\) give integer even coefficients and odd coefficients in \(\sqrt2\,\mathbb Z\).
A common zero with \(X(-z)\) would give distinct conjugates with quotient \(-1\) or \(\pm i\), identifying their fourth powers.
Thus the even and scaled odd parts are coprime, \(V\) is nonzero and odd, and \(S(Y)=Y^2-2\) gives the full product of measure \(4m(P)\).
In (2) the degrees would force \(b=\deg P\), contradicting parity.
This checks the bounded-label qualification without assuming that such a sequence exists.
The theorem supplies neither numerical constants nor a reduction of arbitrary integer polynomials to the indicated complete products.

### Source evidence and limits

I checked the cited physical versions and their decisions at the uses below.
The earlier arguments supply the indicated calculations and comparisons.
The weighted estimate, the dependence on both orders and the convergence arguments were checked directly in v991.
I accept Den09 for the natural logarithm with Haar probability, Hay59 for centered Jensen after removing any power of the variable, and Wal18 for compact metric probability limits and uniqueness from continuous tests.
The height sentence in Den09 and the general display issues in Hay59 have no bearing on those uses.
The two cited fixed reviews document the method in CGHR23 and the reciprocal-distance sign in FMT24.
The constants in (8) and the sign in (21) follow from the calculations checked above.
Smy71 enters only through the conditional two-label comparison.
I used the local source records at their recorded editions and passages, with no new inspection of the original publications or independent audit of their full proofs.
This is a mathematical review of the specified text and its interfaces, without formal verification.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Comparison with earlier estimates](../../claims/Yin_C_G0345_v991.md#origin) | The earlier pole and height alternatives enter only in the comparison. |
| [Finding](#finding) | [Theorem and reduction](../../claims/Yin_C_G0345_v991.md#statement) | The contradiction sequence respects the full quantifiers, constant fibers, multiplicities and sign change in (1)–(4). |
| [Finding](#finding) | [Logarithmic coefficients](../../claims/Yin_C_G0345_v991.md#coefficients) | Reflection and positive Fourier modes give the centered and weighted bounds (5)–(7) uniformly in the index. |
| [Finding](#finding) | [Annular derivatives](../../claims/Yin_C_G0345_v991.md#annulus) | The two kernel calculations give (8) with the stated radial normalization and height. |
| [Finding](#finding) | [Three labels](../../claims/Yin_C_G0345_v991.md#triple) | Interpolation and the determinant cancel the order term before the iteration giving (9). |
| [Finding](#finding) | [Discarded labels](../../claims/Yin_C_G0345_v991.md#diameter) | Both mixed and doubly discarded pairs obey (10) in the two extreme diameter regimes. |
| [Finding](#finding) | [Limiting source and sample](../../claims/Yin_C_G0345_v991.md#sample) | Translation, truncation with the diagonal and rounding give (11)–(12) for the same nonatomic law. |
| [Finding](#finding) | [Two orders](../../claims/Yin_C_G0345_v991.md#orders) | The separated partners and the full differentiated polynomial give (13)–(16) with uniform dependence on the order ratio. |
| [Finding](#finding) | [Small distances](../../claims/Yin_C_G0345_v991.md#contacts) | Shrinking disks, the common logarithm and conditional averaging give (17)–(18). |
| [Finding](#finding) | [Choice of radii](../../claims/Yin_C_G0345_v991.md#radii) | The fixed truncation in (19) allows a separate moving truncation and the smoothed mean (20). |
| [Finding](#finding) | [Energy and image laws](../../claims/Yin_C_G0345_v991.md#energy) | Absolute integrability justifies the energy signs, fixed tests and convergence in (21)–(28). |
| [Finding](#finding) | [Analytic normalization](../../claims/Yin_C_G0345_v991.md#norms) | The Poisson extension and truncated square give (29) at both orders. |
| [Finding](#finding) | [Taylor coefficients](../../claims/Yin_C_G0345_v991.md#series) | The mean estimate and induction at varying indices give (30)–(33) and a finite polynomial. |
| [Finding](#finding) | [Smaller circles](../../claims/Yin_C_G0345_v991.md#limit) | Convergence in probability and the ordered limits in (34)–(35) determine the law and the equality (36). |
| [Finding](#finding) | [First late discrepancy](../../claims/Yin_C_G0345_v991.md#late) | The new radius keeps the same moment and exposes an extra coefficient at a distinct position. |
| [Finding](#finding) | [Classification](../../claims/Yin_C_G0345_v991.md#maps) | Divisibility and reciprocal symmetry give all the listed degrees and signs after undoing the changes. |
| [Finding](#finding) | [Examples and limitations](../../claims/Yin_C_G0345_v991.md#scope) | The full multiplicities give the exceptional examples and additivity gives the complementary factor estimate. |
| [Finding](#finding) | [Source uses](../../claims/Yin_C_G0345_v991.md#sources) | The local records support the conventions, foundational inputs and method attributions at the stated scopes. |
| [Finding](#finding) | [C917 v5](../../claims/Yin_C_G0917_v5.md#coefficient) | The reflected factors and Fejér weights in (5) work independently for the two degrees. |
| [Finding](#finding) | [C345 v903 centered estimate](../../claims/Yin_C_G0345_v903.md#wronskian) | The real center and both measure costs carry over to (6) and (16). |
| [Finding](#finding) | [C345 v952 radial comparison](../../claims/Yin_C_G0345_v952.md#height) | The phase average gives radial monotonicity before (8) independently of reciprocity. |
| [Finding](#finding) | [C345 v901 annular integral](../../claims/Yin_C_G0345_v901.md#annulus) | The kernel norm and disk factor integral have the required order in the annulus width. |
| [Finding](#finding) | [C345 v903 quotient estimate](../../claims/Yin_C_G0345_v903.md#derivative) | The zero and pole calculation in its equation (4) applies after cancellation. |
| [Finding](#finding) | [C345 v919 annular comparison](../../claims/Yin_C_G0345_v919.md#annulus) | Unit constant terms remove the losses for unequal initial values in each individual pair. |
| [Finding](#finding) | [C345 v919 determinant estimate](../../claims/Yin_C_G0345_v919.md#wronskian) | The determinant argument extends to (15)–(16) with the extra fixed polynomial in the denominator. |
| [Finding](#finding) | [C345 v953 Theorem 1](../../claims/Yin_C_G0345_v953.md#statement) | The stated alternatives use fixed bounds and small positive total measure. |
| [Finding](#finding) | [C345 v953 energy comparison](../../claims/Yin_C_G0345_v953.md#energy) | The two denominator contributions and the energy sign agree with (22)–(23). |
| [Finding](#finding) | [C855 v7 Gaussian calculation](../../claims/Yin_C_G0855_v7.md#energy) | The Gaussian calculation applies with the opposite kernel sign and the same absolute integrability. |
| [Finding](#finding) | [C855 v7 source convention](../../claims/Yin_C_G0855_v7.md#sources) | The sign matches FMT24 after Corollary 5. |
| [Finding](#finding) | [C147 v199 analytic denominator](../../claims/Yin_C_G0147_v199.md#separation) | The common Poisson denominator applies to the rescaled pair in (29). |
| [Finding](#finding) | [C345 v953 two values](../../claims/Yin_C_G0345_v953.md#rotations) | The four rotations give coprime generators of opposite parity and the stated total measure. |
| [Finding](#finding) | [C933 v35 strict records](../../claims/Yin_C_G0933_v35.md#records) | Strict minimality, reciprocity and fourth-power degree preservation apply in the conditional example. |
| [Finding](#finding) | [C231 v1 norm formula](../../claims/Yin_C_G0231_v1.md#all-positive-power-existence-descent) | The embedding multiplicities in (17)–(18) give the needed descent even at equality. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | The record for arXiv:0905.0604v1, §1, pp. 1–2 gives Haar probability and the total logarithmic root formula. |
| [Finding](#finding) | [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) | The TIFR edition record for Part I §1.2, pp. 1–4 supports centered (1.2) and zero boundary weight. |
| [Finding](#finding) | [Wal18 U001](../literature/Wal18/Yin_U001.md#wal18-u001) | The 4 January 2018 notes, §7.2, pp. 62–65 supply Proposition 7.2.4 and Theorem 7.2.1 for compact metric disks. |
| [Finding](#finding) | [R1610 v1 on CGHR23](Yin_R_G1610_v1.md#source-completeness-and-prior-coverage) | The source check covers the method in §4, pp. 154–155 and the initial-value limitation on p. 152. |
| [Finding](#finding) | [R1530 v1 on FMT24](Yin_R_G1530_v1.md#source-completeness-and-review-limits) | The recorded convention on pp. 685–686 and in Remark 3 on p. 695 applies to real mass-zero measures. |
| [Finding](#finding) | [Smy71 U001 theorem](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | The strict multiplicative threshold on published p. 169 applies in the record comparison. |
| [Finding](#finding) | [Smy71 U001 inspection](../literature/Smy71/Yin_U001.md#smy71-u001) | The recorded inspection of pp. 169–175 clarifies the coefficient lemma endpoint for that comparison. |
