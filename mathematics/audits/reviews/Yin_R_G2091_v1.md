---
author: Yin
---

# Independent review of the short frequency estimates and the covolume bound in C147 v267

## Finding

At 2026-12-20T21:39 UTC I found Theorems 1 and 2 of [C147 v267](../../claims/Yin_C_G0147_v267.md#statement) mathematically supported with the errors and quantifiers in (1)–(4).
I found no gap in the supplied argument or unresolved mathematical premise.
The title needs the qualification on the scale of the error discussed below, and the reference at line 107 points to a different step of the same proof.

I reviewed for Sheng Yin as a separate Codex agent in a fresh isolated context with no role in developing or repairing the proof.
I checked the entire 361-line working file before any decision append, with SHA-256 `77E60381AC4ACF0BE72E6BF89A5F35F51CD3E177A45C4E80888D9BDAFFD8D7EF`.
I received the fixed assignment and Task requirements without proposer discussion or defenses.
I formed my initial findings from this text and the necessary mathematical bodies before consulting dependency assessments, earlier findings or source inspection records.
I then checked the applicable decisions, actual review relationships and bindings, and the source evidence at the scopes below.

### The transform for varying cutoffs

In the divisor formula \(c_r(k)=\sum_{d\mid(r,k)}d\mu_{\rm M}(r/d)\), the prime powers give the three values in v10, including vanishing beyond exponent \(v_p(k)+1\).
Thus the smooth sum has finite support at each \(K\), with no need for a uniform bound on the number of terms.
In v265 (18) the local sum at unequal valuations cancels the sum through the smaller valuation \(h\) by the next term \(-p^h\).
At equal valuations \(h\) it is \(p^h+p^{2h}/\varphi(p^{h+1})=p^h/(1-1/p)\).
The primes through \(K\) distinguish the indices, so the diagonal \(kZ\) paired with \(f_k^2/k^2\) gives (6), also for \(K=1\) by the empty product.
Only this exact identity is used from the fixed-cutoff limit argument.

Counting multiples gives \(K\sum_{p\le K}(\log p)/p\le\log(K!)+\sum_{p\le K}\log p\le2K\log K\).
On \(s\ge1\) the absolute derivative of the logarithm of each Euler factor is at most \(\log p/(p-1)\).
The change at \(s=1+1/\log(2K)\) therefore costs at most four in the logarithm, and the integral bound on the positive series gives (7).

For \(h\ge2\) the projection in (8) leaves every coefficient with \(p^h\mid r\) unchanged.
For \(h=1\) on the part supported off multiples of \(p\), the two surviving exponents have weights in ratio \(1:1/(p-1)\) after squaring and dividing by the totient.
Hence the positive exponent takes exactly \(1/p\) of the total on that vector.
The two-vector inequality costs a factor two only at this first level.
For each \(k\) the resulting weight after summation and removal of \(Z\) is at most
\[
  2\sum_{p\le K}\frac{\log p}{p}
  +2\sum_{p\mid k}\log p+\sum_{p\mid k}v_p(k)\log p
  \le 7\log K .
\]
This proves (9) with an absolute constant, including the zero weight at \(K=1\).

Grouping the harmonic sum by the radical gives \(A(U)\ge\log U\) for real \(U\ge1\), since a complete group with radical \(s\) has sum \(1/\varphi(s)\).
The squarefree smooth part has unrestricted mass \(\prod_{p\le K}(1+1/(p-1))=Z\), giving \(A_0(U)\ge\log U/Z\).
In the signed floor sum, each integer through \(U\) contributes one precisely when it has no prime divisor above \(K\), and zero otherwise.
Both the count and the total floor error are at most \(U\), so the restricted harmonic Möbius sum has absolute value at most two.
The local correction for \(p>K\) has coefficient \(-1/(p^j(p-1))\) at \(j\ge1\), and at \(p\le K\) the correction is the identity.
Consequently (10) is bounded by \(2\prod_p(1+(p-1)^{-2})<\infty\), independently of both cutoffs.
In particular no factor \(Z\) occurs in this signed bound.

Half the sum or difference gives the required lower bound for either sign, also valid with empty left side at \(0<U<1\).
In the unique decomposition \(q=rn\), every prime of \(n\) misses every \(k\le K\), giving \(a_q=\mu_{\rm M}(n)a_r\).
Choosing the sign of \(a_r\) separately for each nonzero term at \(U=Y/r\) loses at most the moment (9) divided by \(2Z\) and an absolute multiple of \(Z\|f\|^2\).
This yields (5) for every \(Y\ge2\) and real input, even when its right side is nonpositive.

### The order-dependent radii

Write \(L=\log Y\).
For unit \(f\), (5) gives \(B\ge L/2-O(\log(2K))>0\) eventually under the stated growth condition.
The weights satisfy \(\sum\varphi(q)b_q^2=1/(4B)\) and \(\sum b_q a_q=1/2\).
Cauchy–Schwarz gives \(T_b\le Y/(2\sqrt B)\) and \(U_b\le\sqrt{1+L}/(2\sqrt B RYL^2)\).
The damping error in the pairing is bounded by \(U_b\sum|f_k|\le K U_b=o(1)\), using \(\sum_{k\le K}k\le K^2\) and \(K=Y^{o(1)}\).

Each finite list permits absolutely convergent kernel expansions since every \(v_q>0\).
For two distinct roots the radius is \(r=\exp(-v_q-v_{q'})\), and \(|1-rz|^2-r|1-z|^2=(1-r)(1-r|z|^2)\ge0\) for \(|z|\le1\).
The loss on all distinct ordered pairs is at most \(T_bU_b=O(1/(RL^{5/2}))\).
Different orders have disjoint primitive root sets and nonzero integral resultants, so their undamped contributions are nonpositive with the given weights.
Within one order the distance product over distinct ordered pairs equals the absolute discriminant, while pairing each root with itself gives the diagonal kernel \(-\log(1-e^{-2v_q})\).

For every fixed \(M\ge2\), the sum over primes dividing \(q\) in the discriminant quotient is at most \(\sum_{p\le M}\log p/(p-1)+L/(M-1)\).
Dividing by \(L\), taking the upper limit uniformly over \(q\le Y\) and then increasing \(M\) proves the required little-oh bound.
The diagonal costs at most \(\log q+L+\log R+2\log L+\log 2\) for large \(Y\), since \(v_q\le 1/(RYL^2)\).
The discriminant cancels the term \(\log q\), also for \(q=1\) with discriminant one, and \(\log R=o(L)\).
Thus the squared norm is at most \(T_bU_b+(L+o(L))/(4B)\le1/2+o(1)\).
Expanding the squared distance proves (11) uniformly over all real unit vectors on the selected interval.

### The tests and the scale of the conclusion

Conjugation invariance makes the moment vector real.
Each cyclotomic inequality gives finiteness of the individual logarithmic integrals since there are finitely many summands bounded above.
The negative logarithmic kernel and the radial inequality give \(\langle u,g\rangle\le\tau T_b+U_b/2=O(\sqrt{\tau}/\sqrt L)\) at \(Y=\tau^{-1/2}\), \(R=1\).
Here \(\log(2K)=o(L)\) as required.
For a nonzero initial vector its norm is \(\langle u,f\rangle\).
Bounding the pairing with \(f-g\) by (11) and squaring the resulting nonnegative upper bound incurs \(o(\tau)\) since \(E(\rho)\le2\tau\).
The zero initial vector satisfies (1) directly.
Under \(z\mapsto z^a\) symmetry is preserved, \(\Phi_q(X^a)\) is integral of degree \(a\varphi(q)\), and \(E(\rho_a)=a\sum_{k\ge1}|\widehat\rho(ak)|^2/(ak)\le2a\tau\).
The new charge tends to zero and the new cutoff hypothesis holds by assumption, so dividing the error \(o(a\tau)\) by the same \(a\) proves (2) also for varying \(a\).
The optimizer in v259 meets the full tests and \(E=2\tau\) at each input, with the charge limit required separately.

The relative half-energy reading of the title holds asymptotically at \(E=2\tau\), where (1) leaves at least \(\tau-o(\tau)\) above \(K\).
A relative conclusion for every test in (1) would be false.
For example \(d\rho=(1+2\tau\operatorname{Re}z)\,d\sigma\) for \(0<\tau<1/2\) has only the first positive moment nonzero, equal to \(\tau\).
The first Fourier coefficient of the logarithm gives \(I_\rho(\Phi_q)=-\tau c_q(1)\ge-\tau\varphi(q)\), with integrable boundary logarithms.
All its energy \(\tau^2\) lies at \(k=1\), consistently with the additive error in (1).

### The simultaneous covolume estimate

The reflected roots after damping are nonzero and strictly inside the disk for each allowed input, which gives finite energy.
Grouping coincident points \(x_i\) gives positive multiplicities, and the determinant of their powers \(1,\ldots,n\) for \(n\) distinct points is \((\prod_i x_i)\prod_{i<j}(x_j-x_i)\ne0\).
Thus \(E_u>0\) even if some initial moments vanish.
The coefficients \(s_k\) are real by conjugation symmetry.

For \(A>B_1\) the projection of \(g\) onto the unit vector \(f\) has squared norm \(\langle f,g\rangle^2=1/4+o(1)\).
The squared norm above \(K\) is at most \(1/4+o(1)\), so the initial and remaining pairings with \(s\) total at most \(-A/2+B_1/2+o(\sqrt{E_u})\).
With \(a=(A-B_1)_+\le\sqrt{E_u}\), the cross term saves \(a^2\) up to \(o(E_u)\) and the quadratic cost is at most \(a^2/2+o(E_u)\).
This proves (13) without division by the difference, including equality or reversal of the two norms by the zero prescription.

Each nonzero prescription is finite, nonnegative and supported through \(Y\).
Since \(W=RY\sqrt{E_u}\), we have \(T/W=O(1/(R\sqrt L))\) and \(W\sum t_q\varphi(q)v_q=O(E_u/L^2)\).
In particular \(w>0\) eventually.
The cyclotomic polynomials are primitive irreducibles distinct from \(F\) since \(m>0\).
Taking \(x=1+W/d\) in v254 gives exactly the strict cofactor condition, including integral \(aW\), and (5) there gives \(b_F(W)\le H(t)\) separately at each fixed choice.
The real weights require no uniform lattice limit over changing supports.

The pair identity in v255 counts positive frequencies once, and the maximum exists by upper semicontinuity on the compact set of fixed mass with finite value at \(w\sigma\).
Reflection retains the exterior constants summing to \(m\), and the losses are \(u/2\) per root of \(F\) and \(v_q/2\) per unit of prescribed degree at order \(q\).
The potential of \(\eta\) has an absolutely convergent series for each input, also at \(u=0\) under the exclusion of circle roots.
For finite energy the mixed integral minus \(E(\mu)/2\) is \((E(\eta)-E(\mu+\eta))/2\), and infinite energy gives objective \(-\infty\).
After division by \(w\) and multiplication by \(2W\) this gives
\[
  2W(H(t)-m)\le dWu+W\sum_q t_q\varphi(q)v_q+(W/w)\|s+ag\|^2 .
\]
Only the last term incurs the factor \(W/w=1+o(1)\), and (13) makes that error \(o(E_u)\) even for changing \(F,d,u,W\) or vanishing \(E_u\).
This proves (3) without assuming \(dWu=O(E_u)\).

For fixed \(F\) off the circle, \(u=0,\ R=1,\ K=\lfloor\log Y\rfloor\) eventually meet both growth conditions and give \(A\to\sqrt{E_0}\), \(B_1\to0\).
This gives (4), while the bounded reflected density makes \((d+W)\sigma-\omega_F\) an admissible measure attaining the unweighted square bound for large \(W\).
Line 107 links to [the fixed-input limit](../../claims/Yin_C_G0147_v265.md#fixed), whereas the equality is stated after (15) in [the upper estimate](../../claims/Yin_C_G0147_v265.md#upper) and proved at the end of [its proof](../../claims/Yin_C_G0147_v265.md#upper-proof).
This is a locator issue only.

### Evidence and limits

The recorded digests of R2089, R2081, R2076 and R2077 match the current prefixes of C147 v265, v259, v254 and v255 through lines 549, 363, 432 and 400 respectively.
I used these independent findings for the unchanged inputs below and checked the new uniform estimates and changes of radii directly.
The v254 and v259 decisions record the identifications for the attribution questions in R2076 and R2081.
I checked the elementary calculations from v7 and v10 directly.
The digest in R1613 did not match a line prefix of the current C917 v80, whose decision records subsequent attribution edits.
I verified the square determinant directly by divisibility by the differences, equality of total degrees and the coefficient of \(\prod_i x_i^{i-1}\), using R1613 only for its comparison with Krattenthaler (2.1).

I found the recorded external source evidence sufficient at the scopes below.
I used the existing source inspections without a new reading of the originals or an audit of the cited books.
In particular Bell's power basis identifies the field and monic polynomial discriminants, and the formula used here applies beyond the restricted odd-composite application in the source record.

The explicit saving in (3) is positive only when the initial interval carries more than half of the energy, and a uniform positive fraction requires separation from that threshold.
No such separation on a varying record sequence, matching lower bound in (4), or uniform onset for the fixed-polynomial comparison follows here.
This independent key-step review establishes neither alternative for unrestricted positive total logarithmic Mahler measure and makes no adoption or completion decision.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Individual contract](../../tasks/Yin_T_G0001_v1.md#contract) | Full gap question and separate key-step and completion review obligations. |
| [Finding](#finding) | [Resumption](../../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) | Current individual scope concerning factors in short multiples. |
| [Finding](#finding) | [Common contract](../../tasks/Yin_T_G0002_v1.md#contract) | Both alternatives over all nonzero integer polynomials with no degree normalization, for scope comparison only. |
| [Finding](#finding) | [Question](../../claims/Yin_C_G0147_v267.md#origin) | Title qualification, opening claims, fixed-frequency antecedent and two applications. |
| [Finding](#finding) | [Theorem 1](../../claims/Yin_C_G0147_v267.md#statement) | Definitions, probability and conjugation hypotheses, tests, cutoff and both absolute errors in (1)–(2). |
| [Finding](#finding) | [Theorem 2](../../claims/Yin_C_G0147_v267.md#upper) | All input restrictions, positivity, strict price, support, mass, scaling, (3)–(4) and the unweighted comparison. |
| [Finding](#finding) | [Transform](../../claims/Yin_C_G0147_v267.md#transform) | Real directions, (5) for every cutoff, finite smooth support and normalization of (6). |
| [Finding](#finding) | [Smooth orders](../../claims/Yin_C_G0147_v267.md#moment) | Constants in (7), valuation projections, the first exponent and summation in (8)–(9). |
| [Finding](#finding) | [Rough orders](../../claims/Yin_C_G0147_v267.md#rough) | Both signs, uniform convolution bound (10), empty ranges and recombination at each smooth order. |
| [Finding](#finding) | [Weights](../../claims/Yin_C_G0147_v267.md#smoothing) | Normalization, mass and radial sums in (12), pairing and uniformity in (11). |
| [Finding](#finding) | [Orbit energy](../../claims/Yin_C_G0147_v267.md#diagonal) | Mixed radii, ordered pairs, distinct orders, full discriminant saving, prime tail, squared norm and distance. |
| [Finding](#finding) | [Test argument](../../claims/Yin_C_G0147_v267.md#test) | Logarithmic integrability, projection, zero case, pushforward, changing exponents and optimizer application. |
| [Finding](#finding) | [Covolume argument](../../claims/Yin_C_G0147_v267.md#proof) | Two norm cases, (13), varying support, separate losses, square completion, scale of each error and fixed limit. |
| [Finding](#finding) | [Scope](../../claims/Yin_C_G0147_v267.md#scope) | Threshold and absence of a varying-degree distribution estimate. |
| [Finding](#finding) | [Prior setup](../../claims/Yin_C_G0147_v265.md#statement) | Reflected moments, mass, coefficient length and prescription conventions without tower restrictions. |
| [Finding](#finding) | [Prior upper bound](../../claims/Yin_C_G0147_v265.md#upper) | Domain and comparison with (15), including the exact unweighted equality. |
| [Finding](#finding) | [Radial inequality](../../claims/Yin_C_G0147_v265.md#projection) | Exponential case of (11) for modulus at most one, with the radius chosen for each pair. |
| [Finding](#finding) | [Prior square completion](../../claims/Yin_C_G0147_v265.md#upper-proof) | Reflected majorant, ordered pair signs, polarization and the admissible unweighted equality case. |
| [Finding](#finding) | [Prior transform](../../claims/Yin_C_G0147_v265.md#transform) | Exact finite identity (18) and the fixed-cutoff scope of (17) and (19). |
| [Finding](#finding) | [Prior fixed limit](../../claims/Yin_C_G0147_v265.md#fixed) | Fixed-input truncation and order of limits, including the scope of the link at line 107. |
| [Finding](#finding) | [Varying tests](../../claims/Yin_C_G0147_v259.md#statement) | Full arithmetic inequalities, conjugation invariance and equality of energy with twice the optimizer charge in (1)–(3). |
| [Finding](#finding) | [Optimizer equality](../../claims/Yin_C_G0147_v259.md#equality) | Both rank cases leading to equality at each fixed allowance, with no uniform charge limit assumed. |
| [Finding](#finding) | [Strict budget](../../claims/Yin_C_G0147_v254.md#statement) | Strict inequality via the ceiling and the eligible irreducible factors. |
| [Finding](#finding) | [Prescriptions](../../claims/Yin_C_G0147_v254.md#energy) | Finite nonnegative weights, residual mass and logarithmic functional (2). |
| [Finding](#finding) | [Price](../../claims/Yin_C_G0147_v254.md#count) | Infimum in (5) applied to an admissible cyclotomic vector. |
| [Finding](#finding) | [Covolume limit](../../claims/Yin_C_G0147_v254.md#vandermonde) | Fixed finite support and residual rank for (8), allowing real limiting weights. |
| [Finding](#finding) | [Price comparison](../../claims/Yin_C_G0147_v254.md#maximum) | Direction of the inequality for every prescription at the first price. |
| [Finding](#finding) | [Pair integral](../../claims/Yin_C_G0147_v255.md#energy) | Extended identity (6), radial bound, sign and positive-frequency normalization. |
| [Finding](#finding) | [Existence](../../claims/Yin_C_G0147_v255.md#proof) | Fixed-mass maximum in (7) and finite value at uniform density. |
| [Finding](#finding) | [Reflection](../../claims/Yin_C_G0147_v255.md#density) | Poisson representation of root logarithms with exterior constants and the circle boundary case. |
| [Finding](#finding) | [Primitive characters](../../claims/Yin_C_G0147_v10.md#characters) | Multiplicativity, three prime-power values and cutoff by valuations. |
| [Finding](#finding) | [Divisor calculation](../../claims/Yin_C_G0147_v7.md#sampling) | Ramanujan divisor expansion and unrestricted floor argument, with the restricted count checked here. |
| [Finding](#finding) | [Square determinant](../../claims/Yin_C_G0917_v80.md#determinant) | Polynomial identity for arbitrary distinct complex points, shifted by one exponent using nonzero nodes. |
| [Finding](#finding) | [Cyclotomic polynomials](../literature/Bel17/Yin_U001.md#bel17-u001) | Bell, pages 3 and 6–7, primitive roots, degree, Theorem 7 integrality and accepted irreducibility and power basis statements. |
| [Finding](#finding) | [Discriminant](../literature/Bel17/Yin_U002.md#bel17-u002) | Bell, page 7, absolute discriminant for general orders via the power basis, with the corrected Neukirch attribution and Washington formula accepted without book proof audits. |
| [Finding](#finding) | [Resultant](../literature/JT26/Yin_U001.md#polynomial-conventions) | Section 2 conventions as made explicit in the unit, used only for the monic product over all cross pairs. |
| [Finding](#finding) | [Mahler measure](../literature/Den09/Yin_U001.md#mahler-measure) | Preprint v1, Section 1, total natural logarithm with multiplicity and circle zeros, excluding the disputed height normalization. |
| [Finding](#finding) | [R2089](Yin_R_G2089_v1.md#finding) | Independent coverage of v265 setup, (18), radial comparison and unweighted equality, with fixed-cutoff limits only. |
| [Finding](#finding) | [R2081](Yin_R_G2081_v1.md#finding) | Independent coverage of v259 optimizer hypotheses and energy equality at fixed input. |
| [Finding](#finding) | [R2076](Yin_R_G2076_v1.md#finding) | Independent coverage of v254 rank convention, fixed-support covolume and prescription inequality. |
| [Finding](#finding) | [R2077](Yin_R_G2077_v1.md#finding) | Independent coverage of v255 pair identity, maximum and reflected logarithms. |
| [Finding](#finding) | [R1262](Yin_R_G1262_v1.md#finding) | Prior independent v10 calculation for prime powers, compared with the current character formula. |
| [Finding](#finding) | [R1257](Yin_R_G1257_v1.md#finding) | Prior independent v7 floor calculation for unrestricted divisors only. |
| [Finding](#finding) | [R1613](Yin_R_G1613_v1.md#finding) | Earlier comparison with Krattenthaler, arXiv:math/9902004v3, page 5, (2.1), at attribution depth only. |
