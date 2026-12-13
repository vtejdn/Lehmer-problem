---
author: Yin
---

# Growing Euler ranks and cancellation at occupied differences

<a id="finding"></a>
## Independent whole-proof finding

At 2026-12-12T23:40 UTC I found the [fixed C0917 v35 candidate](../../claims/Yin_C_G0917_v35.md#statement) mathematically sound and recommend acceptance at its stated scope.
I checked lines 1–262, 13,570 bytes, SHA-256 `3BC17F93C932CBD9034318B562DB16C93F6B7297D6F42487997EFDF4255287A3`, including (1)–(10), the choices of constants and the proposed test.
I found no unresolved premise or source obligation for these conclusions.
This finding makes no adoption or Task decision.

Yin is the human record author.
I reviewed as a separate Codex agent with no role in developing or repairing the proof.
I received the fixed input and scope without proposer discussion, defense or an earlier verdict on this candidate.
I worked through the candidate and the requisite mathematical passages and formed my findings before consulting the project review findings on those inputs.
The checks below concern the actual arguments used, including the dependence on rank left implicit in the earlier fixed-rank result.

### Formal data and the uniform rank bound (lines 10–33 and 83–102)

After removal of the preceding binomials the negative of the coefficient at order \(n\) determines \(e_n\).
Division preserves integral unit series, including for negative exponents.
A finite list would give a rational identity after taking the \(b\)-th power and hence only torsion zeros and poles in \(\mathbb C^\times\).
Thus every rank exists, \(X\ne Y\), and \(-b^{-1}\log(X/Y)\) has coefficients \(\ell_n=\sum_{d\mid n} e_{n/d}/d\).
In particular the exponents used to count orders for \(X/Y\) are \(b e_n\), with the same support.

With probability arclength and constant terms one, Jensen gives \(M=m(X)+m(Y)=\sum_{\gamma\in\Gamma}u_\gamma\), where \(u_\gamma=\log|\gamma|>0\) on the exterior list \(\Gamma\).
Circle roots have integrable logarithms and contribute zero.
Common exterior factors occur in both lists, cancel in the signed difference and remain with their full multiplicities in the product.
Each \(B_\gamma=-\gamma(z-1/\gamma)/(1-z/\bar\gamma)\) has constant one and boundary modulus \(|\gamma|\).

For \(N=n_T\) the count at \(N\) is exactly \(T\).
In [v27 (4)](../../claims/Yin_C_G0917_v27.md#statement) the first nonzero coefficient of \(X-Y\) has modulus at least one, so \(Z_{X-Y}\le C_0b\).
For \(D_b=\log(2+\log(2+b))\) and \(1\le T\le b/D_b\), the remaining occupancy cost is \(O_{M_0}((1+b/D_b)D_b)=O_{M_0}(b)\).
The [sum over orders](../../claims/Yin_C_G0917_v27.md#sum) charges each denominator once with dyadic sum \(\sum_{a\le1/n}\sqrt{an}=O(1)\), regardless of gaps or multiplicities.
This controls \(h_{1/N}/b\) without counting through \(2N\).

In [v26 (2)–(4)](../../claims/Yin_C_G0917_v26.md#reflection) the scaled density \(-2b^{-1}\log|R(e^{-s}e(x))|\), \(R=X/Y,\ s=1/N\), has norm at most \(4h_s/b\) by nonnegativity of the two individual radial means.
Reflection replaces an exterior base by \(1/\bar\gamma\).
After undoing the radial weight, one subtracts \(r_n-r_n(s)\) from the scaled density's undamped coefficients.
For \(\gamma=e^{u_\gamma}e(\theta_\gamma)\) its summand is
\[
 \frac{\epsilon_\gamma e(n\theta_\gamma)}b
       \int_{-u_\gamma}^{-u_\gamma+2\min(s,u_\gamma)} e^{vn}\,dv .
\]
The upper endpoint is at most \(s\), including at the crossing.
The lengths total at most \(2M\).
The Poisson probabilities for nonpositive integration parameters and the compact multiplier equal to \(e^{v|n|}\) through \(2N\) for \(0<v\le s\) have uniformly bounded cost.
This follows in the second case from bounded derivative variation of the scaled symbol, including the corner at zero.
Pairing conjugates yields the single real even measure in (5), with a fixed variation bound \(H_2\).

In [C0147 v213 (5)–(7)](../../claims/Yin_C_G0147_v213.md#pair) the data through \(2N\) have weights \(\epsilon_\gamma/b\), parameter at most \(L_*=\max(1,H_2)\) and \(\sqrt\tau=e^{-M}/16\).
The primitive inequality follows by integrating each Taylor order with weight \(2\log(1/|z|)\) against normalized disk area for the squared derivative.
The measure terms cost at most two together, and the two signed subproducts cost at most two together since their boundary factors cancel those of the complementary multiplier.
Writing \(w_j=\sum_{i\le j}|e_{n_i}|\), the coefficient comparison gives \(\sqrt\tau\,|e_{n_j}|\le4L_*+2w_{j-1}\) with \(w_0=0\).
Thus \(1+W\le(1+96e^{M_0}L_*)^T\), as needed in [v28 (3) and (6)](../../claims/Yin_C_G0917_v28.md#reflection).
With \(C=\log(1+96e^{M_0}L_*)\) one may take \(c=1/(20C)\).
The chosen rank tends to infinity, lies in the permitted range eventually and gives \(W\le(\log b)^{1/20}\le L^{1/10}\) eventually, including the factor ten in \(L\).

### The exceptional set and finite interpolation (lines 102–129)

One harmonic column at \(d\) has real even density \(-2\log|1-e(dx)|\), of squared norm \(2\sum_{j\ge1}j^{-2}<4\).
Weighting these columns by \(e_d\) for \(d\le N\) and subtracting \(\sigma\) gives an interpolant for \(r\) through \(N\) of cost at most \(2W+H_2\).
This is the measure used in the commutator.
The fixed-cost limit in v29 (C) by itself would not justify (6).

I checked the following estimates in the proof of (C) with that growing cost.
For each occurrence the scales \(m=N2^{-j}\) with \(m u_\gamma<L\) form a terminal segment.
Telescoping before taking the norm leaves one cutoff at its largest scale \(m_*\), with no positive frequency contribution if \(m_*<1\).
The symbol \(\chi(t)e^{vm_*t}\) for \(|v|\le u_\gamma\) has supremum and derivative variation \(O((1+L)^2e^L)\).
The integral over \(v\), deletion of the mean and summation therefore cost \(O(M_0(1+L)^2e^L/b)\) in \(L^1\).
For clarity about line 111, v29 (7) sums the **retained** occurrences, \(\sum_m J_m/m\le2M_0/L\), by a geometric series for each occurrence.
The preceding shallow estimate uses the telescoping alone.
Equality \(m u_\gamma=L\) goes into the retained list.

Multiplying the differentiated germ by \(D_m=B_{S_m}\) cancels each pole even for repeated or oppositely signed occurrences.
On the circle \(zB_\gamma'/B_\gamma=(1-|1/\gamma|^2)/|z-1/\gamma|^2\) has mean one.
The scaled derivative term consequently costs \(O(e^{M_0}J_m/(bm))\), since the positive band uses coefficients only through \(m/2\) where the derivative cutoff is exact.
The total is \(O(1/(bL))\).
The unsigned product has angular variation \(2\pi e^{M_{S_m}}J_m\), with \(x\) of period one.

For the commutator the single positive measure \(\omega\) of v29 has mass at most \(H_2+2W+M_0\).
The kernel of \(t_+\eta(t)\) decays as \(O(m/(1+m\|x\|)^2)\) by two differences.
The shallow subtraction costs an extra bounded factor \(O((1+L)^2e^L/b)\) against the weighted atoms.
Moving the kernel center and summing doubled annuli costs two powers of distance against \(\mathcal M\omega\).
Five differences of the smooth band symbol leave three powers after this loss.
The integral of \(m\|t\|/(1+m\|t\|)^3\) is at most \(1/m\), giving
\[
  \sum_m\|A_m\|_1\le 4\pi e^{M_0}M_0/L.
\]
Division by \(D_m\) costs at most one on the circle.
Exclude \(\sum A_m>L^{-1/2}\), then use the weak bound \(3\|\omega\|/\lambda\) at \(\lambda\) a fixed positive multiple of \(\sqrt L\).
The bound holds for measures by retaining disjoint witnessing arcs in decreasing length and covering by their triples, including the whole-circle case separately.
Allowing for the factor two in the real cutoff and splitting the tolerance among the errors proves (6) without any scale count.

The exceptional measure is \(O((1+W)L^{-1/2})\) for large \(b\).
By the column square sums the integral of \(|\mathcal S_N\ell|\) there is
\[
 O\big(W\sqrt{1+W}\,L^{-1/4}\big)=O(L^{-1/10}).
\]
On the complement the integral is at most \(1+(1+C_\chi)H_2\), where \(C_\chi\) bounds the cutoff kernel norms and the extra one in the factor covers removal of the mean.
The real even density interpolates exactly through \(\lfloor N/4\rfloor\).
Thus [v25 (7)](../../claims/Yin_C_G0917_v25.md#interpolation) gives a fixed \(K_0\), also allowing an empty prefix.

I checked the finite scope of [v25's argument](../../claims/Yin_C_G0917_v25.md#finite) separately.
Its large parameter, say \(R_0\), is chosen after fixing the variation bound and is independent of \(L\) here.
Shortening at the prescribed occupancy \(t=\lfloor e^{R_0/32}\rfloor\) keeps the divisor equations.
Inverting with the Möbius weights beyond \(t^4\) costs at most \(2\max|a_n|/t\) by the square sums and distinct quotients.
The earlier part gives the required \(O((1+H_0)R_0)\) bound at cost \(H_0\) after absorption.
The positive band through each \(m\) keeps only the first harmonic of entries above \(m/2\), and the earlier columns meet v25 (4) with zero nonpositive part.
This supplies the [one-sided test](../../claims/Yin_C_G0147_v210.md#occupancy) and the [two sieves](../../claims/Yin_C_G0147_v210.md#sieve) on the same polynomial.
Six halvings leave \(\exp(R_0/32-o(R_0))\) occupied entries, and the full prime powers of the selected coprime divisors give the [witnesses](../../claims/Yin_C_G0147_v210.md#witnesses) inside the plateau.
The resulting errors \(O(R_0^2 e^{-R_0/16}+R_0^{14}/Z)\) suffice at both cutoffs \(Z\).

These are the [finite data of C0147 v211](../../claims/Yin_C_G0147_v211.md#inputs).
The small doubling extraction and restricted shifts have logarithmic covering cost \(o(R_0)\) with norm parameter \(O((1+H_0)\log R_0)\).
The integer period gives progression length at least \(e^{R_0/40}\).
Grouping **all** multiples of each order \(d\) before truncation gives \(d^{-1}\Delta_d u\) in [the recovery formula](../../claims/Yin_C_G0147_v211.md#ramanujan).
For the other terms, classes modulo the dilation index retain the same progression step even when the index shares primes with the period.
The fiber estimate removes at most \(R_0^{11}\) primes, leaving a [reciprocal sum](../../claims/Yin_C_G0147_v211.md#summation) of order at least \(R_0^{1/4}/\log R_0\), incompatible with the norm bound.
No small bound on \(M_0\) or continuation of the finite list enters this contradiction.

For [v25 (9)](../../claims/Yin_C_G0917_v25.md#approximation) the stopping rank exceeds the exact bound at cost \(H_0+1\).
Error at most one first bounds the shortened mass by the triangular recursion.
The symmetric boxes grow at most polynomially in their radius at this fixed rank, so some bounded box overlaps its first prescribed harmonic translates in proportion at least \(1-\delta\).
Convolution by its normalized squared sum confines the approximation error to at most the squared box cardinality in frequency.
With the choices there, the low harmonics, tails and remaining error each cost at most \(1/10\) in positive-frequency quadratic norm.
The even correction costs at most \(3\sqrt2/10<1\) in variation, contradicting the stopping rank.
Both the resulting positive tolerance and mass bound depend only on \(H_0\).

### Shortening the endpoint and translating the list (lines 35–47 and 131–161)

For \(0<Nu_\gamma<L\), integrating the two oppositely modulated Poisson probabilities as in v29 (12) costs at most \(2(e^{Nu_\gamma}-1)/(bN)\) per occurrence.
The sum is at most \(2M_0 e^L/b=o(1)\).
After removing the columns through \(N/4\) we may use \(H_3=H_2+2K_0+1\) for the residual measure.
The remaining divisor list \(k\) vanishes through \(N/4\) and has mass at most \((1+1/2+1/3)W<2W\) through \(N\).
Write \(D=B_S,\ J=|S|\), so \(J/N\le M_0/L\).

For any admissible \(A\), the holomorphic quotient \(U=A/D\) satisfies \(\|U\|_\infty\le\Lambda e^{-M_S}\) by maximum modulus on circles approaching one.
Uniform boundary modulus convergence is needed only for each individual finite product.
In [v29 (14)–(15)](../../claims/Yin_C_G0917_v29.md#endpoint) the positive cutoff \(t_+\eta_1(t)\) has a common kernel norm bound \(C_\eta\).
The differentiated product costs at most \(e^{M_S}J/b\) before multiplication by \(U/N\).
Consequently, for residual variation at most \(H_3\),
\[
 \|P_A\|_{H^1}\le\Lambda(C_\eta H_3+J/(bN)),\qquad
 P_A\equiv A K_N\pmod{z^{N+1}},\quad K_N=\sum_{n=1}^N(n/N)k_n z^n .
\]
The product with the differentiated germ extends analytically, and its boundary integral bounds its radial means.
The cutoff is exact through \(N\), including the top coefficient.

For \(0\le d<N\) take \(A=D\), which qualifies since \(e^{M_S}\le e^{M_0}\le\Lambda\).
The derivative mean gives \(\sum j|D_j|^2=e^{2M_S}J\).
The degree-\(d\) Fejér mean \(Q_d\) has norm at most \(e^{M_S}\) and squared error at most \(e^{2M_S}J/(d+1)\), by \(\min(1,j/(d+1))^2\le j/(d+1)\).
In \(e^{-2M_S}\overline{Q_d}P_D\) use the congruence first, since \(1\le n\le N-d\) requires only orders \(n,\ldots,n+d\).
Now replacing \(Q_d\) by \(D\) gives \(K_N\), with error per coefficient at most
\[
 e^{-M_S}\|Q_d-D\|_2\|K_N\|_2\le 2W\sqrt{J/(d+1)}.
\]
Use v29's symbol \(p\) and real even projection.
The exact target is zero below the plateau, and the projection takes the real part at each positive frequency.
Thus \(C'=2\|p\|_\infty\) suffices.
With \(C_p\) a uniform kernel norm bound, \(H_4=2C_p\Lambda(C_\eta H_3+1)\) suffices eventually for the variation, independently of \(d,W,N\).

Fix \(\varepsilon,K_1\) from stability at \(H_4\), then take \(C''>(C'/\varepsilon)^2\) and \(d=J\lceil C''(1+W)^2\rceil\).
The error is strictly below \(\varepsilon\) when \(J>0\) and zero when \(J=0\).
The ceiling gives \(d\le (C''+1)M_0 N(1+W)^2/L\ll NL^{-4/5}<N/2\) eventually.
Apply stability to the shortened integer list with the early entries zeroed and restore their mass.
Then \(K=\max(1,\lceil K_0+K_1\rceil)\) works through \(N-d\).
For \(T>K+1\), integrality forces \(N_0>N-d\), excluding \(J=0\) at such inputs.
Consequently
\[
 T-K-1\le H<d,\qquad N_0>N/2,\qquad HW/N_0=O(L^{-7/10}).
\]
The lower bound follows from unit spacing of the \(T-K\) occupied indices and tends to infinity.

Apply [v28 (4)–(5)](../../claims/Yin_C_G0917_v28.md#statement) with its starting endpoint equal to \(N_0\).
The count there is \(K+1\), the earlier mass is at most \(e^{CK}\), and \(0\le H<N_0\).
The weighted quadratic norm is at most \(HW\), so \(W_0=e^{CK}, W_1=1\) suffice eventually.
This is the finite assertion of v28 and requires no diagonal selection of ranks.

In [the translation](../../claims/Yin_C_G0917_v28.md#shift), the earlier columns cost at most \(2W_0\), and the remaining list has only first harmonics through \(N_0+H\).
Evenness of the measure and conjugation symmetry give a real analytic pair in the sense of real Taylor coefficients.
Division of the differentiated identity by \(N_0z^{N_0}\) leaves precision through \(H\).
The factors \(1+j/N_0<2\) and the derivative error at most \(W_1\) bound both quadratic norms while the denominator constant remains bounded below after common scaling.
For [the finite collision](../../claims/Yin_C_G0917_v28.md#entropy), denote this lower bound by \(a>0\).
The two real digit lists have input entropy \(2|S'|\log(2D'+1)\) on the shift set \(S'\) with digit bound \(D'\).
The large coefficients occupy at most \(3|S'|/2\) output positions after shifting.
Choosing the digit bound first and the intermediate squared mass sufficiently small next gives strictly smaller rounded entropy by C0147 v199 (4)–(6).
The discarded threshold is chosen after the shift cardinality bound, so restoration costs less than \(a/2\) beyond rounding error \(a/4\) at every order.
This permits removal of a common monomial before using the congruence.
A first nonzero integer residual through \(H\) would yield modulus at least \(a\), a contradiction.
One surviving constant forces \(Q(0)\ne0\), and truncation preserves the congruence without increasing length.
The result includes every zero in the interval and asserts neither a unit denominator constant nor a common quotient across inputs.

### Analytic output and relative error (lines 49–81 and 163–257)

Return to (5) with the full list and now remove exactly the columns strictly before \(N_0\).
The residual variation after the same shallow subtraction is at most \(H_2+2W_0+1\) eventually.
Since \(N<2N_0\), \(k_n=0\) below \(N_0\) and \(k_n=e_n\) from \(N_0\) through \(N\).
The preceding bound for \(P_A\) applies with this new variation.
Replacing the weights \(n/N\) by one costs at most \(\Lambda HW/N=o(1)\).
In (8) one may therefore take
\[
  \|V\|_{H^1}\le C_V=\Lambda\big(C_\eta(H_2+2W_0+1)+1\big)+1
\]
eventually, uniformly over the allowed complex multipliers.
All terms have zero constant.
Only inputs through \(m_t\) can affect coefficients through \(m_t\).
Multiplication by \(A\) has quadratic operator norm at most \(\Lambda\) by integrating on each circle and passing to the limit.
Projecting afterwards gives (9) on **all** orders through \(m_t\), including the gaps.
Restricting to occupied orders gives precisely \(c_{\le t}=C_t(A)E_t\), with diagonal one.

There is at least one complete block since \(b_0=1\).
Each \(D_h\ge1\) by integrality.
For \(U_h>0\), Cauchy–Schwarz gives \(\sum_{I_h}|c_j|\le b_h U_h\), and orthogonality gives \(\|P_h\|_2^2=1/b_h\).
The conjugated undamped pairing is \(\sum_{I_h}|c_j|^2/(b_h U_h)=U_h\), including complex phases.
If \(U_h=0\) the zero test gives zero pairing and meets both norm bounds.
No lower bound on an individual output is used.

For \(Z_h\), conjugate symmetry gives \(\Re Z_h=|P_h|\) and \(\|Z_h\|_2^2=2\|P_h\|_2^2-(\int|P_h|)^2\).
Poisson smoothing preserves nonnegative real parts and gives absolutely summable nonpositive spectra.
Exponentiation preserves that direction, and integrating the derivative along segments in the closed right half-plane gives the Lipschitz bound one for \(e^{-z}\).
Thus the smoothed exponentials converge in \(L^2\), proving the spectral assertion and
\[
 \|P_h(T_h-1)\|_2\le\|T_h-1\|_2
 \le\sqrt2\sum_{k>h}q^{-k}\le\frac{\sqrt2}{(q-1)\sqrt{b_h}} .
\]
The last damping factor is one.
The sum of \((1-e^{-|P_h|})\exp(-\sum_{k>h}|P_k|)\) is \(1-\exp(-\sum_k|P_k|)\le1\), giving the stated supremum bound.

Both the damped test and its correction have frequencies at most \(m_{t_h}\).
Analyticity and \(V(0)=0\) restrict the conjugated radial pairing to \(1\le n\le m_{t_h}\).
Its limit uses a finite sum, even though no uniform quadratic norm is available for the entire \(V\).
The correction therefore costs at most
\[
 \frac{\sqrt2\Lambda}{q-1}\frac{\|E_{t_h}\|_2}{\sqrt{b_h}}
 \le\frac{\sqrt2\Lambda}{q-1}\sum_{j\le h}q^{j-h}D_j .
\]
In particular the error is relative to the **input** prefix, independently of how small \(U_h\) is.

Write \(\rho=q/(q-1)\le2\) and \(\delta=\min_{1\le t\le l}\|c_{\le t}\|_2/\|E_t\|_2\).
Each denominator is positive.
The total pairing has modulus at most \(C_V/(1-e^{-1})\), so
\[
 \sum_h U_h\le \frac{C_V}{1-e^{-1}}
       +\frac{\sqrt2\Lambda\rho}{q-1}\sum_h D_h .
\]
Conversely \(\delta D_h\le \|c_{\le t_h}\|_2/\sqrt{b_h}\le\sum_{j\le h}q^{j-h}U_j\).
This uses complete prefixes ending at the block endpoints and remains valid when an earlier block dominates the norm.
Summing in the other order and using \(\sum D_h\ge r\) yields
\[
 \boxed{\displaystyle
 \delta\le\frac{\rho C_V}{(1-e^{-1})r}
              +\frac{\sqrt2\Lambda\rho^2}{q-1}.}
\]
The discarded tail is shorter than the next block, so \(l<\sum_{h=0}^r q^{2h}\le2q^{2r}\) even if the tail is empty.
For \(\log l\ge2\), \(q-1\ge(\log l)/2\) and \(1/r\le 4\log q/\log l\), with \(\log q\le\log(2+\log l)\).
For smaller \(l\ge2\) the first prefix gives \(\delta\le1\).
Thus \(8C_V/(1-e^{-1})+8\sqrt2\Lambda\) suffices as the implied constant in (3) for every stated \(l\).

### The finite test and its limits (lines 70–81 and 254–262)

Fix \(l_0\) so the displayed bound for \(\delta\) is at most \(1/2\), then take \(b\) sufficiently large that \(T-K\ge l_0\).
A minimizing \(t\) for \(l_0\) is at least two because the first ratio is one.
The reverse triangle inequality gives \(\|(C_t-I)E_t\|_2\ge\|E_t\|_2/2\).
The Frobenius norm is at most \(\sqrt{t(t-1)/2}\) times the largest strict lower entry in modulus, hence at most \(l_0\) times the maximum in (4).
This proves the claimed \(1/(2l_0)\), allowing repeated differences.
Both \(B_S\) and \(B_\Gamma\) qualify by their constant terms, boundary moduli and full multiplicities.

For a proposed sequence, fix common \(M_0,C_0,\Lambda\) and use the resulting \(c,K,l_0\) and the actual \(S\) of each input.
One admissible \(A\) per input with \(A_{n_{K+j}-n_{K+i}}\to0\) for each fixed \(i<j\) would make the maximum over the finitely many pairs through \(l_0\) tend to zero.
Already a simultaneous strict bound below \(1/(2l_0)\) there contradicts (4) for a sufficiently large input.
Decay at fixed numerical orders does not suffice when the differences move.
Choosing different multipliers for different pairs also fails to give this contradiction.
Neither the witnessing pair nor the minimizing prefix must work for all \(A\).
At the boundary \(\Lambda=e^{M_S}\) the quotient has norm at most one and value one at zero, so the only admissible choice is \(B_S\).
The criterion supplies no general construction of a multiplier with the required small coefficients, no determinant upper bound and no decision of the [unrestricted contract](../../tasks/Yin_T_G0002_v1.md#contract) adopted by [G0001](../../tasks/Yin_T_G0001_v1.md#task-coordination).

### Dependency evidence and source completeness

After the mathematical checks I compared the relevant arguments and bindings in [R1522](Yin_R_G1522_v1.md#finding), [R1544](Yin_R_G1544_v1.md#finding), [R1545](Yin_R_G1545_v1.md#finding), [R1547](Yin_R_G1547_v1.md#finding), [R1553](Yin_R_G1553_v1.md#finding) and [R1546](Yin_R_G1546_v1.md#finding).
The proof prefixes of C0917 v25, v26, v27, v28 and C0147 v213 reproduce the corresponding reviewed SHA-256 values.
The current full files for C0917 v22 and C0147 v210–211 match the inputs in R1544, and C0147 v199 matches the input for the digit, support and collision checks in R1553.
I used only the finite part of v25, the indicated formulas of v26–28 and the actual elementary Euler recursion.
The proof of (3) uses the interval bounds and the analytic product, independently of the entropy presentation.

I compared [R1548](Yin_R_G1548_v1.md#finding) at its fixed-rank and smoothing scope and [R1538](Yin_R_G1538_v1.md#finding) at its damping construction.
The current v29 includes the GMR18 attribution identified in R1548.
I checked the current v29 arguments and v212 test directly, without assuming byte identity with the earlier candidates or importing a fixed-rank threshold for varying \(T\).
The full-file SHA-256 values identifying those passages are `F9099CB386123EBCC79437364FC6A366A7AE6790D045C952428E62B0B1A8ED3B` for C0917 v29 and `3FCEC486F7D6EE1790BB0E885D8D945C99E4C2A219F50B058A427F71B39CB3D3` for C0147 v212.

I checked [Jaming, Kellay and Saba, arXiv:2303.10919v2, pp. 11–14](../../literature/pdf/JKS24.pdf#page=11), Notation 2.7 and Lemmas 2.8–2.11, for the construction.
Their damping has nonnegative frequencies, whereas the tests here use nonpositive damping frequencies, parameter one and orthogonality on the probability circle.
The display in Lemma 2.11(1) prints \(i\pi\) in place of the \(2i\pi\) convention of Notation 2.7 and p. 14.
The local proof uses \(e(nx)\) consistently and verifies the spectral claim directly.
Neither that paper's interval estimate nor the relative approximation hypothesis of C0147 v212 is invoked as a theorem about \(c_j\).

For the radial estimate I accept the [Ahlfors disk input](../../claims/Yin_C_G0917_v20.md#ahlfors) at the normalization and statement scope of [R1543](Yin_R_G1543_v1.md#finding) and R1547.
The meromorphic map extends past the disks, and distinct preimages of \(0,1,\infty\) after cancellation are covered by zeros of the original \(X,X-Y,Y\).
For the finite estimates I checked the relevant [Sanders v5](../literature/San20/Yin_U001.md#local-regularity) statements in the retained preprint, Lemmas 2.4, 3.5, 3.7, 3.8, 4.2 and Propositions 7.1 and 8.1, with the proof qualifications in R1544.
Both smoothing parameters equal \(1/(128M_F)\) for the finite algebra norm bound \(M_F\), and the propositions precede the near-integer iteration.
The [prime estimate](../literature/Ked07/Yin_U001.md#siegel-walfisz) at modulus one and exponent three gives the needed reciprocal sum by partial summation.
I accept the recorded Den09 and Hay59 conventions, the GMR18 derivative attribution, the circle adaptation of the covering argument cited in v29 and the quadratic identity attribution checked in R1546 at these scopes.
I found no circular dependency or unverified external step in the selected argument.
I did not re-audit entire external proofs, determine priority, calculate optimal thresholds or perform proof-assistant verification.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C0917 v35 statement](../../claims/Yin_C_G0917_v35.md#statement) | All hypotheses, definitions, quantifiers, (1)–(4), uniform bounds, both products and the finite list of differences at the specified hash. |
| [Finding](#finding) | [Growing rank](../../claims/Yin_C_G0917_v35.md#growth) | (5)–(7), range of ranks, uniform exponential constant, common measure, exceptional set and first-quarter interpolation. |
| [Finding](#finding) | [Interval](../../claims/Yin_C_G0917_v35.md#interval) | Shortening, stability, integer choices, empty exterior sublist, both bounds on the gap and all of the translated presentation (2). |
| [Finding](#finding) | [Analytic product](../../claims/Yin_C_G0917_v35.md#product) | Second column removal, complex quotient, Hardy norm, weight correction, (8) and every full or occupied prefix in (9). |
| [Finding](#finding) | [Blocks and test](../../claims/Yin_C_G0917_v35.md#blocks) | Zero blocks, spectra, (10), pairing, both relative norm sums, constants in (3)–(4), final criterion and limitations. |
| [Finding](#finding) | [Total measure](../literature/Den09/Yin_U001.md#mahler-measure) | Natural logarithm, probability arclength, leading coefficient and multiplicities. |
| [Finding](#finding) | [Centered Jensen](../literature/Hay59/Yin_U001.md#hay59-u001) | Radial means, boundary zeros and total exterior mass for constant terms one. |
| [Finding](#finding) | [Euler expansion](../../claims/Yin_C_G0917_v22.md#euler) | Successive division, uniqueness, integrality and exponent scaling only. |
| [Finding](#finding) | [Finite estimates](../../claims/Yin_C_G0917_v25.md#finite) | Finite contradiction (3)–(6) underlying exact interpolation, including both sieves on the same polynomial. |
| [Finding](#finding) | [Exact interpolation](../../claims/Yin_C_G0917_v25.md#interpolation) | (7), arbitrary integral prefixes with free mean, and the uniform sampled kernel estimate. |
| [Finding](#finding) | [Stability](../../claims/Yin_C_G0917_v25.md#approximation) | (9), tolerance and mass bound at fixed variation independent of length and occupancy. |
| [Finding](#finding) | [Reflection](../../claims/Yin_C_G0917_v26.md#reflection) | (2)–(4) through the doubled endpoint with all crossings and signs. |
| [Finding](#finding) | [Radial bound](../../claims/Yin_C_G0917_v27.md#statement) | (4) and its normalized integral specialization under the count at the starting endpoint. |
| [Finding](#finding) | [Radial summation](../../claims/Yin_C_G0917_v27.md#sum) | Per-order charge, gap independence and height absorption for (4). |
| [Finding](#finding) | [C0917 v28 statement](../../claims/Yin_C_G0917_v28.md#statement) | (1)–(5) at ranks T, K and K+1 as applicable, only the running mass and finite translated conclusion. |
| [Finding](#finding) | [C0917 v28 reflection](../../claims/Yin_C_G0917_v28.md#reflection) | One real measure in (6) and exponential mass bound in (3) without a count through twice the endpoint. |
| [Finding](#finding) | [Translation](../../claims/Yin_C_G0917_v28.md#shift) | (7), earlier mass, real pair, truncation and the weighted quadratic condition. |
| [Finding](#finding) | [Separation](../../claims/Yin_C_G0917_v28.md#entropy) | Uniform all-order collision estimate, monomial removal, nonzero denominator constant and finite congruence. |
| [Finding](#finding) | [C0917 v29 statement](../../claims/Yin_C_G0917_v29.md#statement) | Assumptions (1), notation and the infinite occupied list only. |
| [Finding](#finding) | [Exterior lists](../../claims/Yin_C_G0917_v29.md#lists) | Signed sums, unsigned products, repetitions, constant terms, boundary norms and real interpolation cost. |
| [Finding](#finding) | [Columns](../../claims/Yin_C_G0917_v29.md#reflection) | Single-column norm and subtraction for the cost of the exterior list. |
| [Finding](#finding) | [Cutoff](../../claims/Yin_C_G0917_v29.md#smoothing) | Definition in (C) and the fixed-cost limitation. |
| [Finding](#finding) | [Scales](../../claims/Yin_C_G0917_v29.md#scales) | (6)–(7), telescoping first, shallow kernel and retained reciprocal scales. |
| [Finding](#finding) | [Derivative](../../claims/Yin_C_G0917_v29.md#derivative) | (8)–(9), cancellation, unsigned variation, band cutoff and signed derivative cost. |
| [Finding](#finding) | [Commutator](../../claims/Yin_C_G0917_v29.md#commutator) | One growing measure, weak bound, kernel decay, integrated errors and dependence on its mass. |
| [Finding](#finding) | [Interior](../../claims/Yin_C_G0917_v29.md#interior) | (10)–(11), mean deletion and exact interpolation after the new exceptional integral estimate. |
| [Finding](#finding) | [Endpoint](../../claims/Yin_C_G0917_v29.md#endpoint) | (12)–(15) at both truncations, quotient bounds, positive-frequency cutoff and inverse weight multiplier. |
| [Finding](#finding) | [Spacing](../../claims/Yin_C_G0917_v29.md#spacing) | (17), Fejér approximation, order of replacement, cost and error through the inclusive shortened endpoint. |
| [Finding](#finding) | [Product derivative](../literature/GMR18/Yin_U001.md#gmr18-u001) | Section 7, (7.2)–(7.4), normalized product formula and scaling only. |
| [Finding](#finding) | [Harmonic columns](../../claims/Yin_C_G0147_v130.md#coordinates) | Binomial logarithm, square limit and Fourier normalization. |
| [Finding](#finding) | [Digits](../../claims/Yin_C_G0147_v199.md#entropy) | (4)–(5), real rounding bounds and choice of entropy margin. |
| [Finding](#finding) | [Shifts](../../claims/Yin_C_G0147_v199.md#supports) | Bounded cardinality, small growth and threshold order in (6)–(7). |
| [Finding](#finding) | [Collision](../../claims/Yin_C_G0147_v199.md#collision) | Through the restored coefficient estimate, before the all-orders separation there. |
| [Finding](#finding) | [Damping](../../claims/Yin_C_G0147_v212.md#test) | Reversed spectral direction and weighted test construction only, with the new output normalization checked in v35. |
| [Finding](#finding) | [JKS24 source scope](../literature/JKS24/Yin_U001.md#jks24-u001) | Edition and distinction from Theorem 1.1(i), with Notation 2.7 and Lemmas 2.8–2.11 checked directly in the cited preprint. |
| [Finding](#finding) | [Finite data](../../claims/Yin_C_G0147_v213.md#statement) | (1) and the running absolute mass in (4) for the full and shortened lists. |
| [Finding](#finding) | [Analytic pair](../../claims/Yin_C_G0147_v213.md#pair) | (5)–(7), primitive estimate, signed subproducts, coefficient reality, lower constant and exponential recursion. |
