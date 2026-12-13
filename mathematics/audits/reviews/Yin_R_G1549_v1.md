---
author: Yin
---

# Weighted separation of exterior bases at linear determinant cost

<a id="finding"></a>
## Independent whole-proof finding

At 2026-12-12T22:51 UTC I found **(D), (3)–(8) and the finite-prefix extension valid** in [C917 v30](../../claims/Yin_C_G0917_v30.md#statement).
I recommend acceptance at the scopes below, including the dyadic divergence implication in lines 245–247.
I exclude the stronger reading of line 248 that would infer full-sequence divergence from mere unboundedness.
An unbounded violation factor forces unbounded costs and gives divergence on a subsequence where the factor tends to infinity.

Yin is the human record author.
I am a separate Codex reviewer who did not develop or repair the proposed proofs.
I received the fixed assignment without proposer discussion, defense or a prior verdict.
I read the statement, reconstructed the proof and checked the necessary premises before consulting the earlier project findings identified below.
I reviewed the following working texts by mathematical argument, without proof-assistant verification.

| Input | Bytes | SHA-256 |
| --- | ---: | --- |
| [C917 v30](../../claims/Yin_C_G0917_v30.md#statement), all 251 lines | 12697 | 72F90508BC196268857AAB5567095052AE18305AE5F7E3DECAE482A65A8574CB |
| [C917 v29](../../claims/Yin_C_G0917_v29.md#statement), interfaces and proofs needed below | 26897 | DA8000AF44BB24969A3EFF2D20369CB5A5608093DBEEF64B7B1F1B3A10EDAC1B |

### Hypotheses, radii and the cost of the complement (lines 17–72)

The measures are total logarithms with probability arclength, as in [Den09](../literature/Den09/Yin_U001.md#mahler-measure).
For a constant-one polynomial the zero of each factor \(1-\gamma z\) contributes \(\log^+|\gamma|\) by [centered Jensen](../literature/Hay59/Yin_U001.md#hay59-u001), including zero weight for circle zeros.
This proves the stated sum \(M\) without dividing by the degree or cancelling common factors.
Real coefficients pair conjugates with the same sign.
Both parts of the strict cut are therefore admissible in v29.

The cut includes every occurrence of radius \(|\gamma|>e^s\), or equivalently \(|z_j|<e^{-s}\).
A tie at \(u_j=s\) stays entirely in the complement.
In decreasing order of distinct log radii, a nonempty eligible cut must take whole levels starting at the largest.
For a nonempty exterior list the mass constraint permits a nonempty cut exactly when the mass of the top level is at most \(\delta\).
One can then put \(s\) at the next level, or strictly between zero and the only level.
No existence of a nonempty cut is needed, and \(s=M_0\) always permits the empty cut.

Take \(b\) above the v29 threshold for \(H_0=2M_0\) and large enough that \(\log b\ge2,\ x_b\ge2M_0\).
Then \(N\ge1\) and \(x_b-M_0\le Ns\le x_b\), uniformly even when \(s\) tends to zero.
For an occurrence of argument \(2\pi\theta\), modulating the Poisson law of radius \(e^{-v}\) by \(e(Nx)+e(-Nx)\) and multiplying by \(e^{vN}\) gives coefficients \(e^{vn}+e^{-vn}\) for \(|n|\le N\) and variation at most \(2e^{vN}\).
At \(v=0\) the law is the unit atom at zero.
Integration from \(0\) to \(u\), translation by \(-\theta\) and scaling by \(\epsilon/b\) give the required signed difference, including \(1/n\), with cost at most \(2(e^{Nu}-1)/(bN)\).
Conjugate pairs restore evenness.
This verifies [v29 (12)](../../claims/Yin_C_G0917_v29.md#endpoint) directly.
Since \((e^y-1)/y=\int_0^1e^{ty}\,dt\) increases, summing over \(u\le s\) costs at most
\[
  2M_0\frac{e^{x_b}-1}{b x_b}
    =2M_0\frac{\log b-1/b}{x_b}\le 2M_0 .
\]
Thus [v29 (19)](../../claims/Yin_C_G0917_v29.md#small-mass) applies with \(\Omega=S\).

### Independent check of the small-mass implication in v29

I checked (19) from its proof, including the weakening immediately after its display.
Over \(\mathbb Q[[z]]\) the constant-one \(b\)-th root is unique since the new coefficient at each order enters its power with multiplier \(b\).
Removing earlier binomials determines each Euler exponent uniquely as minus the next residual coefficient.
Through any \(q\le N\) the exponents of \(R=X/Y\) are \(b e_n\), and \(-[z^n]\log R/b=\ell_n=(\mathcal J e)_n\).
The occupied count is identical for the two lists.
Here \(X\ne Y\) makes the difference nonzero and the integer hypothesis gives initial coefficient of absolute value at least one.
Neither infinitely many occupied indices nor a nontorsion divisor enters (19).

**Uniform bounds before fixing a rank.**
For at most \(T\) occupied indices through \(q\), [v24 (1)](../../claims/Yin_C_G0917_v24.md#statement) gives \(h_{1/q}/b\ll C_0+1\) once \(b\ge(1+M_0)(1+T)^2\).
The [scaled discrepancy bound](../../claims/Yin_C_G0917_v24.md#conclusion) loses at most \(e\) since \(n_j\le q\).
Division by \(b\) gives the recursion in v29, hence a bound \(W_T\) on \(\sum_{n\le q}|e_n|\) depending on the fixed rank.
This includes the empty prefix.

At depth \(d=1/q\) the density \(-2\log|R(e^{-d}e(x))|/b\) has norm \((4h_d-2m_d(X)-2m_d(Y))/b\le4h_d/b\).
Undoing the damping multiplies its positive coefficients by \(e^{dn}\).
For \(u>d\) the reflected base then contributes \(e^{2dn}\bar\gamma^{-n}\) in the numerator, while for \(u\le d\) the scaled base needs no reflection.
The circle case follows by the square-summable logarithmic series.
The correction \(r_n-r_n(d)\) has integration intervals from \(-u\) to \(-u+2\min(d,u)\), ending at most at \(d\) with total length at most \(2M\).
Nonpositive parameters use Poisson laws.
The positive ones and the undamping use compact cutoffs of \(e^{vq|t|}\), \(0\le vq\le1\), with uniformly bounded variation of the derivative including its jump.
Two summations by parts give bounded kernel integrals.
Subtracting the correction gives a representative of \(c=\ell-r_\Gamma\) at cost \(H_c\) independent of \(T\) once the indicated threshold holds.
Adding the restricted complementary representative gives (10), namely \(\ell_n=\widehat\sigma_0(n)+r_{\Omega,n}\) through \(q\) at cost \(H_2=H_c+H_0\).
Each column at index \(j\) of \(\mathcal J\) has density \(-2\log|1-e(jx)|\), of norm at most \((2\sum_{k\ge1}k^{-2})^{1/2}<2\) in \(L^2\).
Consequently \(r_\Omega\) through \(q\) has interpolation cost at most \(H_2+2W_T\).

**Uniform convergence in measure in v29 (C).**
For the shortened endpoint \(q\), use \(m=q2^{-j}\), \(L=(\log b)/10\) and a single interpolating measure \(\sigma\) for \(r_\Omega\).
For each occurrence the scales with \(mu<L\) form a terminal segment.
Their differences of cutoffs telescope before taking norms.
The symbol on the largest such scale \(m_*\) is \(\chi(t)e^{vm_*t}\), \(|v|\le u\), with the constant mode removed.
Symmetry of the integral in \(v\) gives the correct negative frequencies.
Scales below one contribute nothing.
The second-difference bound therefore costs \(O(M_0(1+L)^2e^L/b)=o(1)\) in \(L^1\) altogether.
For the remaining lists \(S_m\), each occurrence contributes at most \(2u/L\) to \(\sum_m J_m/m\) by geometric summation.

The unsigned product \(D_m=B_{S_m}\) cancels every pole of the logarithmic derivative in the disk in (8), even with multiplicities and opposite signs.
On the circle each \(z B_\gamma'/B_\gamma\) equals the Poisson kernel at \(1/\gamma\) with integral one.
Thus the continued derivative product costs at most \(e^{M_0}J_m/b\) in \(L^1\), and the integral of the absolute angular derivative of \(D_m(e(x))\) is \(2\pi e^{M_{S_m}}J_m\).
The positive band multiplier \(T_m\) only needs coefficients through \(m/2\).
Multiplication by \(D_m\) cannot move higher frequencies down, so the exact derivative cutoff there gives (9) with the additional divisor \(m\).

Use \(\omega=|\sigma|+\sum_{\gamma\in\Omega}u_\gamma\delta_{-\theta_\gamma}\).
The kernel for \(t_+\eta(t)\) is bounded by a constant times \(m/(1+m\|x\|)^2\), and the shallow corrections satisfy that bound with a further factor \(O((1+L)^2e^L/b)\) against the atomic part of \(\omega\).
Their supports in frequency use only the prescribed coefficients, since \(m\le q\).
Moving the center and summing doubled annuli gives
\[
 |Z_m(e(x-t))|\ll (1+m\|t\|)^2\mathcal M\omega(x).
\]
Five differences of the smooth band symbol leave three powers of decay after this loss.
The angular derivative estimate and \(\int_{\mathbb T}m\|t\|(1+m\|t\|)^{-3}\,dt=O(1/m)\) give \(\|\sum_m A_m\|_1\ll_{M_0}1/L\) for the commutator factors.
The weak bound \(3\|\omega\|/\lambda\) follows by slightly opening strict witnessing arcs, taking a finite cover of a compact subset and tripling the disjoint longest-first selection.
A whole-circle witness satisfies the bound directly.
Outside a set of size \(O_{M_0}(L^{-1/2})\) the commutator sum is bounded by \(O(L^{-1/2})\mathcal M\omega\), which tends to zero in measure for fixed \(T\).
The sum of (9) is \(O_{M_0}(1/(bL))\) and \(|D_m|\ge1\) on the boundary.
This proves the required uniformity in \(q\), without paying for the number of scales.

**Shortening and returning to the given endpoint.**
If the \(T\)-th index occurs, take \(q=n_T\).
The smoothed \(\ell\) has \(L^2\) norm \(O(W_T)\), hence absolute integral \(o_T(1)\) on the set where the smoothed \(r_\Omega\) exceeds one in modulus.
Elsewhere (10) costs \(1+O(H_2)\) in \(L^1\) including removal of the mean.
The real even smoothed density thus interpolates \(\mathcal J e\) through \(\lfloor q/4\rfloor\) at rank-independent cost for sufficiently large \(b\) depending on \(T\).
By [v25 (7)](../../claims/Yin_C_G0917_v25.md#interpolation) this bounds the early absolute mass by \(K_0\) independently of \(T\).
An empty early list contributes zero.

Remove those columns and absorb the shallow part \(qu<L\) of \(\Omega\) at cost at most \(2M_0 e^L/b\) by (12).
For the remaining \(k=\mathcal J e^>\) in (13) only the first three harmonics can occur, so \(\sum_{n\le q}|k_n|\le(1+1/2+1/3)W_T<2W_T\) when \(W_T>0\).
Use \(A=D=B_{\{\gamma\in\Omega:qu_\gamma\ge L\}}\) in (14), so the analytic quotient is identically one.
This product has constant one and supremum \(e^{M_D}\le e^{M_0}\), writing \(M_D\) for its list mass.
The positive derivative multiplier and (8) bound \(\|P_D\|_1\) independently of \(T\) since \(J/q\le M_0/L\).
Its coefficients through \(q\) are those of \(D K_q\).
The band symbol \(p\) divides by \(n/q\) above \(q/4\), and all earlier coefficients vanish.
Real even projection gives \(\Re\widehat V(n)\) at each positive index and costs at most \(2\|V\|_1\).
Thus the cost \(H_4\) is independent of \(T\) and the uniform error is at most \(2W_T\max_{1\le j<q}|[z^j]D|\) by (16).

Choose \(\varepsilon,K_1\) from [v25 (9)](../../claims/Yin_C_G0917_v25.md#approximation) at this \(H_4\), then an integer \(K\ge\max(1,K_0+K_1)\), then \(T=K+1\).
Now fix \(W_T\) and the large-\(b\) threshold.
With \(c_T=\varepsilon/(2(1+W_T))\), one may take \(\delta=\tfrac14\log(1+c_T^2)>0\).
Indeed \(M_D\le M_\Omega\le\delta\), so Parseval gives
\[
 \sum_{j>0}|[z^j]D|^2=e^{2M_D}-1\le e^{2\delta}-1<c_T^2 .
\]
This covers \(D=1\) too.
Stability then bounds the late mass by \(K_1\), contradicting the \(T\) occupied integral entries.
At the original endpoint \(N\) there are consequently fewer than \(T\) occupied indices.
Reapplying the rank bounds gives (19), with \(H=H_2+2W_T\) sufficient for the cost used in v30.
The argument uses no spacing conclusion, growing-rank estimate or dyadic coefficient decay criterion from v29.

### Reflected test and interpolation (lines 74–204)

The analytic part requires only a finite signed exterior list and the specified positive coefficients of a complex measure.
The kernel \(N^{-1}|\sum_{k=0}^{N-1}z^k|^2\) has mass one and coefficients \((1-|k|/N)_+\) by counting pairs.
Multiplication of the Fejér mean of \(F\) by \(z^{-N}\) therefore tests exactly \(F_{N-n}n/N\) against \(\widehat\sigma(n)\) with no conjugation of the data and no use of \(\widehat\sigma(0)\).
The two geometric series of the Poisson kernel give mass one and moments \(w^m,\bar w^m\) against \(z^m,z^{-m}\), respectively.
Since \(F\) is holomorphic past the circle its series converges absolutely there.
For \(k\ge N\), including equality, the Poisson term at \(z_j\) is \(F_k z_j^{k-N}=F_k\gamma_j^N z_j^k\).
For \(k<N\) it is \(F_k\bar\gamma_j^{-(N-k)}\).
This gives exactly (3) because \(bN(n/N)/(bn)=1\).
Each Poisson integral costs at most \(\|F\|_\infty\), giving (4) also for \(N=1\) and for nodes arbitrarily close to the circle.

For (5), take the empty sum when \(h=0\).
For a nonempty distinct list with \(r=\max_j|z_j|>0\), any \(1<R<1/r\) works as a radius of holomorphy for the displayed construction.
If \(r=0\), the only distinct node is zero and there is no denominator restriction.
For the selected exterior list one can even take \(R=e^s\) by strict selection.
The norm estimate is on the unit disk and requires no fixed enlargement.
The difference of squared moduli in line 143 gives \(0<\rho<1\) for distinct interior points, \(\|P_j\|_\infty\le1\) and \(|P_j(z_j)|=\Delta_j\).
After dividing by \(P_j(z_j)\), the cardinal functions in the sum have evaluation matrix the identity since \(C_j(z_j)=1\), the exponential there equals one and every other term contains the vanishing factor.
Thus the data uniquely specify the coefficients in this span once the order is fixed.

For \(|z|\le1\), \(1-|z_l|^2|z|^2\ge t_l\) proves \(a_l(z)=\Re H_l(z)\ge |C_l(z)|\).
For \(l<j\), including radius ties,
\[
 a_l(z_j)=(1-\rho(z_j,z_l)^2)\frac{t_l+t_j-t_lt_j}{t_j}
       \le 2(1-\rho(z_j,z_l)^2)\le4\log(1/\rho(z_j,z_l)).
\]
The diagonal term is \(1+|z_j|^2\le2\).
Including the remaining nonnegative logarithms proves (6).
The factor \(1/4\) thus costs at most \(\sqrt e/\Delta_j\) at normalization.
Together with \(1/|P_j(z_j)|\) it consumes exactly the two powers allowed in \(|w_j|\).
For \(A_j=\Re U_j\) the increments are \(a_j\), so the decreasing integrand gives
\[
 |F(z)|\le\sqrt e\sum_j a_j e^{-A_j/4}
   \le4\sqrt e(1-e^{-A_h/4})\le4\sqrt e(1-e^{-h}),
\]
where \(a_l(z)\le(1+|z_l|)^2\le4\).
This proves (5) with slack for every finite list.
In particular **analytic uniqueness would be false** even with the stated norm bound.
Adding \(c\prod_{l=1}^h\frac{z-z_l}{1-\bar z_l z}\) with \(0<|c|<4\sqrt e\,e^{-h}\) preserves the data and bound.
Neither uniqueness of the analytic function nor uniqueness of a measure with finitely prescribed moments enters the proof.

Equal moduli at different points still use distinct cardinal functions.
At an exact coincidence all original products there vanish, regardless of equal or opposite signs.
Use one zero datum at that point and keep the original products at singletons, where deleting factors of modulus at most one only enlarges the permitted bound.
No division by a zero product occurs.
For each singleton the factor \(\epsilon_j^2=1\) and the phase choice give \(\epsilon_j\gamma_j^NF(z_j)=e^{Nu_j}\Delta_j^2\).
The vanishing in line 198 concerns these evaluation terms.
Poisson integrals at repeated nodes need not vanish, and (4) still pays for every occurrence.
This gives (7) for the full list, including a singleton with product one or a list consisting entirely of repetitions.

### Uniform constants and annuli (lines 206–243)

The threshold above gives \(|S|/(bN)\le M_0/[b(x_b-M_0)]\le1\).
Hence \(C_1=4\sqrt e(H+1)\) works for the first bound of (D).
For \(y=u_j/s>1\), the floor loses at most \(u_j\le M_0\) in the exponent, and \(Nu_j\le x_b y\) controls the denominator in the required direction.
Thus
\[
 \frac{e^{Nu_j}}{bN}
 \ge e^{-M_0}u_j\frac{\log b}{x_b}
            \exp\big(x_b(y-1)-\log y\big)
 \ge \tfrac12 e^{-M_0}u_j b^{(y-1)/2}.
\]
Here \(x_b\le2\log b\), \(\log y\le y-1\) and \(x_b-1\ge(\log b)/2\).
A common constant is \(C=2e^{M_0}C_1\).
All choices are uniform in the degree, \(s\), signs and multiplicities.

Every counted term in (8) carries weight at least \(\eta^2e^{t/2}\) relative to its log mass, using the product against the entire cut.
This includes \(t=0,\eta=1\) and equality at the outer threshold.
For mass at least \(\alpha>0\), one may take \(t=\max(1,2\log(C/(\epsilon\alpha\eta^2)))\), leaving at least the fraction \(1-\epsilon\) in the stated open annulus.
Putting \(t=\lambda\log b\) gives \(C\eta^{-2}b^{-\lambda/2}\), hence \(Cb^{-\lambda/4}\) at \(\eta=b^{-\lambda/8}\).
This is a product condition against the full selected list.

### Dyadic determinants and the sequence quantifier (lines 245–251)

Use exactly [v29's dyadic hypotheses](../../claims/Yin_C_G0917_v29.md#dyadic), including \(a\to\infty\), bounded \(a\mu\) and preservation of degree.
For the first dyadic \(a\) crossing a fixed \(u>0\), \(u\le a\mu<2u\) eventually by minimality.
Each full power polynomial has integer coefficients by symmetry.
For \(a=2^j\), squaring roots transforms the coefficient vector by integral polynomials of the form \(x_i^2+2Q_i(x)\), as follows by comparing coefficients of \(F_a(z)F_a(-z)=F_{2a}(z^2)\) modulo two.
This fixes integral vectors modulo two and gains one digit on inputs congruent modulo \(2^k\) for \(k\ge1\).
Starting with \(F_1\), the first congruence and \(j\) further steps give \(F_a\equiv F_{2a}\bmod 2a\).
Formal division therefore gives \(F_a/F_{2a}\in1+2az\mathbb Z[[z]]\).
For \(a>1\), \((2a)^m\binom{1/a}{m}\) has valuation \(m-v_2(m!)\ge1\) at two for \(m\ge1\).
At odd primes the root recursion divides by a unit.
Uniqueness therefore gives \(G_a\in1+z\mathbb Z[[z]]\) with \(G_a^a=F_a/F_{2a}\), with extraction trivial at \(a=1\).
The quotient in this orientation is \(((A_0/B_0)G_a(-z)/G_a(z))^a\), so \(b=a\).

For each exterior conjugate \(\beta\) the bases in \(X\) are \(-\beta^a,\beta^{2a}\) and in \(Y\) are \(\beta^a,-\beta^{2a}\).
The corrections contribute none, and \(M=6a\mu\) is bounded.
Distinct conjugates cannot give equal or opposite powers within either level by full degree at \(2a,4a\).
Across levels equality up to sign would give a common conjugate of the \(2a\)-th and \(4a\)-th powers upon squaring.
Their minimal polynomials have different largest root moduli \(\rho^{2a},\rho^{4a}\) for house \(\rho>1\).
In particular the maximal exterior factors survive and \(X\ne Y\).
Fixing the cutoff therefore fixes the test for every pair of corrections.

Write \(I_i=\inf_{A_0,B_0} m(X-Y)/a_i\), \(D_i\) for the second sum in (D), and \(Q_i=\eta_i^2 e^{t_i/2}\) times the left side of (8).
Then \(Q_i\le D_i\) termwise for any allowed parameters.
If \(M_{S_i}\to0\), on **every** subsequence with \(I_i\le B\) choose products of cost at most \(I_i+1\).
The infima are finite and nonnegative since the differences are nonzero integer polynomials and the empty corrections are allowed.
One \(C_0=B+1\) works, so eventually \(M_{S_i}\le\delta(M_0,B+1)\) and \(Q_i\le D_i\le C(M_0,B+1)\) there.
Thus \(D_i\to\infty\) or \(Q_i\to\infty\) forces \(I_i\to\infty\).
For merely unbounded \(Q_i\), the subsequence on which it grows can miss a bounded-cost subsequence completely.
Line 248 supports divergence along the growing subsequence and unboundedness overall.
For full-sequence divergence one must require the factor to tend to infinity or independently rule out every bounded-cost subsequence.
This is a limit on the inference, without a counterexample to the dyadic statement for actual shrinking minima.

For a fixed positive mass cap the comparison with the cost-dependent \(\delta\) is indispensable to this use of (19).
The proof establishes necessary conditions for bounded cost and supplies neither a separation lower bound nor a determinant upper bound.
This review makes no adoption or completion decision for [G0001](../../tasks/Yin_T_G0001_v1.md#task-coordination) or the [full Lehmer question](../../tasks/Yin_T_G0002_v1.md#contract).

### Dependency evidence and source completeness

I found the source identifications adequate at the scope used.
I checked the half-plane formula, the ordered exponential sum estimate and its relation to Theorem 1 in Nicolau, Ortega-Cerdà and Seip, [*The constant of interpolation*, Pacific J. Math. 213 (2004), pp. 390–392](https://msp.org/pjm/2004/213-2/pjm-v213-n2-p11-p.pdf#page=4) and [arXiv:math/0301334v1, pp. 2–4](https://arxiv.org/pdf/math/0301334#page=2).
Page 390 and [the entry Jon83 on p. 397](https://msp.org/pjm/2004/213-2/pjm-v213-n2-p11-p.pdf#page=11) support the stated indirect attribution to Peter W. Jones.
The disk ordering, data allowance and \(1/4\) damping are checked above from the local formula.
I used no interpolation constant from the half-plane theorem and did not audit Jones's original paper.
I also checked [Tao, *Lecture Notes 3 for 247A*, Proposition 1.1 and Lemma 1.3, pp. 1–3](https://www.math.ucla.edu/~tao/247a.1.06f/notes3.pdf#page=1) for the Euclidean covering argument.
The extension to measures on the circle is supplied in v29.

For the previously reviewed inputs I compared the actual mathematical passages and relevant bindings after the independent checks.
The first 14,112, 35,016 and 40,058 bytes of v24, v25 and v26 respectively match the candidate digests in [R1543](Yin_R_G1543_v1.md#finding), [R1544](Yin_R_G1544_v1.md#finding) and [R1545](Yin_R_G1545_v1.md#finding).
The remaining text starts with the assessment history.
The v22 and C147 v210–211 texts match the corresponding full-file digests in R1544.

* For v24, the three-value count charges the roots of the actual difference away from zero after removal of its initial monomial.
  The selected disks and gap estimates give (10) of v24 with absolute constants.
  The scaled first discrepancy controls the logarithm of the accumulated absolute exponents by \(O((1+t_q)(1+M)+\log(2+h_{1/q}))\).
  Absorbing the height term leaves the quadratic occupancy loss used above.
  I rely on R1543 for the Ahlfors source check and its normalization, including the doubling of the disk.
* For v25, (7) concerns arbitrary integral lists with real even interpolation and free mean.
  Shortening does not change the required divisor sums.
  Inversion above \(t^4\) costs at most \(2A/t\) for \(t\) occupied entries of maximum size \(A\), so the exponent bound needed by the finite contradiction follows by absorption.
  I checked its use of [C147 v210](../../claims/Yin_C_G0147_v210.md#occupancy) from (12) onward and [C147 v211](../../claims/Yin_C_G0147_v211.md#inputs) from the finite hypotheses.
  The one-sided tests use no frequencies above the block endpoint, the two sieves act on the same polynomial and all multiples of the prescribed order are regrouped before truncation.
  The resulting lower bound of order \(L^{1/4}/\log L\) contradicts the upper bound of order \(L^{1/4}/(\log L)^2\) in v25's parameter.
  For (9), the almost invariant finite set bounds the number of frequencies paying the uniform error.
  The three positive-frequency residuals sum to at most \(3/10\) in quadratic norm, leaving variation cost at most \(3\sqrt2/10<1\) for exact correction.
  These inputs require no small total Mahler measure.
  I reuse R1544's source checks and qualifications for the finite argument, in particular [Sanders v5](../literature/San20/Yin_U001.md#local-regularity), Propositions 7.1 and 8.1 at the parameters of v211.
* I compared the power and Euler calculations with [R1522](Yin_R_G1522_v1.md#finding) and R1544, and the reflection and Poisson estimates with R1545.
  I used no prior verdict on v29, no limit theorem from v26 and no conclusion of v30 to justify its inputs.

This is a whole-proof review of v30 with the stated quantifier limitation.
The v29 coverage is confined to the indicated interfaces and their necessary reasoning.
The accepted earlier inputs retain their original source inspection limits.
I did not re-audit the underlying external proofs or assess later physical versions.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [v30 statement](../../claims/Yin_C_G0917_v30.md#statement) | (1), (2), both inequalities (D), all constants and quantifiers, signs, multiplicities and empty or tied cuts. |
| [Finding](#finding) | [v30 cutoff](../../claims/Yin_C_G0917_v30.md#cutoff) | Uniform endpoint and complementary cost, applicability of v29 (19) and integrality only through the endpoint. |
| [Finding](#finding) | [v30 duality](../../claims/Yin_C_G0917_v30.md#duality) | (3)–(4) for arbitrary finite signed exterior lists and complex measures, including mean, reflection and endpoint cancellation. |
| [Finding](#finding) | [v30 interpolation](../../claims/Yin_C_G0917_v30.md#jones) | (5)–(6), source attribution, holomorphy, distinct nodes, equal radii, cardinal evaluations, damping constant and limits of uniqueness. |
| [Finding](#finding) | [v30 weighted test](../../claims/Yin_C_G0917_v30.md#weighted) | Phase and sign, exact coincidences, original products, (7), point count, floor loss and common constant. |
| [Finding](#finding) | [v30 consequences](../../claims/Yin_C_G0917_v30.md#separation) | (8), annulus and both power rates, dyadic infimum and limits. Line 248 supports full divergence for a factor tending to infinity and subsequential divergence for mere unboundedness. |
| [Finding](#finding) | [v29 hypotheses](../../claims/Yin_C_G0917_v29.md#statement) | Polynomial and formal data in (1) with the weakening in (19), divisor sums and occupancy through each prefix. |
| [Finding](#finding) | [v29 lists](../../claims/Yin_C_G0917_v29.md#lists) | Signed occurrences, unsigned products, total mass and real even interpolation cost. |
| [Finding](#finding) | [v29 rank dependence](../../claims/Yin_C_G0917_v29.md#bounds) | Coefficient obstruction of (A) for the product itself as needed in (19). |
| [Finding](#finding) | [v29 reflection](../../claims/Yin_C_G0917_v29.md#reflection) | (3)–(5) at shortened and original endpoints, uniform cost and rank-dependent absolute mass. |
| [Finding](#finding) | [v29 smoothing](../../claims/Yin_C_G0917_v29.md#smoothing) | (C) under bounded interpolation for fixed rank uniformly in the endpoint. |
| [Finding](#finding) | [v29 scales](../../claims/Yin_C_G0917_v29.md#scales) | (6)–(7), shallow telescoping and deep geometric sum. |
| [Finding](#finding) | [v29 derivative](../../claims/Yin_C_G0917_v29.md#derivative) | (8)–(9), pole cancellation, angular variation and band support. |
| [Finding](#finding) | [v29 commutator](../../claims/Yin_C_G0917_v29.md#commutator) | Circle measure bound, kernels, common maximal function and summation in measure. |
| [Finding](#finding) | [v29 interior](../../claims/Yin_C_G0917_v29.md#interior) | (10)–(11) with the complementary representative, exceptional integral and early mass. |
| [Finding](#finding) | [v29 endpoint](../../claims/Yin_C_G0917_v29.md#endpoint) | (12) for both complements, (13)–(16) for the unsigned deep product with quotient one. |
| [Finding](#finding) | [v29 coefficient test](../../claims/Yin_C_G0917_v29.md#spacing) | Parseval in (17) and full-endpoint stability contradiction for (19) only. |
| [Finding](#finding) | [v29 small mass](../../claims/Yin_C_G0917_v29.md#small-mass) | Both conclusions of (19), finite prefix, thresholds, order of choices and return to the original endpoint. |
| [Finding](#finding) | [v29 dyadic setting](../../claims/Yin_C_G0917_v29.md#dyadic) | Inputs, root, nonidentity, measure, correction independence and normalized infima only. |
| [Finding](#finding) | [v24 radial estimate](../../claims/Yin_C_G0917_v24.md#statement) | Integer case of (1) at each relevant endpoint, absolute constants and common factors. |
| [Finding](#finding) | [v24 discrepancy](../../claims/Yin_C_G0917_v24.md#conclusion) | Scaled first coefficient and recursion divided by the root order. |
| [Finding](#finding) | [v25 finite argument](../../claims/Yin_C_G0917_v25.md#finite) | Finite contradiction for (7), half-line control, sieves and period inputs with the source scope in R1544. |
| [Finding](#finding) | [v25 exact interpolation](../../claims/Yin_C_G0917_v25.md#interpolation) | (7), shortening, free mean and uniform multiplier estimates. |
| [Finding](#finding) | [v25 stability](../../claims/Yin_C_G0917_v25.md#approximation) | (9) with tolerance and mass bound fixed by the variation bound alone. |
| [Finding](#finding) | [v25 dyadic polynomials](../../claims/Yin_C_G0917_v25.md#dyadic) | Definitions and quotient orientation in (14) only. |
| [Finding](#finding) | [v26 reflection](../../claims/Yin_C_G0917_v26.md#reflection) | Signs, normalization, interpolation convention and radial correction. |
| [Finding](#finding) | [v26 modulation](../../claims/Yin_C_G0917_v26.md#test) | Poisson identity (8) and the upper cost for a sublist. |
| [Finding](#finding) | [v22 root](../../claims/Yin_C_G0917_v22.md#power) | Dyadic congruence, integral extraction and survival at maximal modulus under negation. |
| [Finding](#finding) | [v22 Euler factors](../../claims/Yin_C_G0917_v22.md#euler) | Unique finite recursion and multiplication by the root order. |
| [Finding](#finding) | [Full powers](../../claims/Yin_C_G0911_v1.md#digits) | (3) for the prime two and the full list of conjugates. |
| [Finding](#finding) | [Reflected coefficients](../../claims/Yin_C_G0909_v7.md#coefficients) | Reflected linear factors and divisor operator only. |
| [Finding](#finding) | [Columns](../../claims/Yin_C_G0147_v130.md#coordinates) | Binomial Fourier series and square norm at the boundary. |
| [Finding](#finding) | [Mahler measure](../literature/Den09/Yin_U001.md#mahler-measure) | Total logarithm and probability normalization. |
| [Finding](#finding) | [Jensen](../literature/Hay59/Yin_U001.md#hay59-u001) | Constant-one and monomial-removed polynomials with possible circle zeros. |
