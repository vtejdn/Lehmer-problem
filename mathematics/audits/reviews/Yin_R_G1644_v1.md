---
author: Yin
---

# Independent review of the resultant and energy bound for changes of the identity graph

<a id="finding"></a>
## Finding on Yin_C_G0926_v20

At 2026-12-13T04:46 UTC I completed this whole-proof review for Sheng Yin of [C926 v20](../../claims/Yin_C_G0926_v20.md#statement), lines 1–243, SHA-256 `A950CEA12BF74A75C69AC0130A1A2607CD1EB35EFCC46724B0FE1830BE091EBC`.
I was the independent Codex reviewer in a separate context, outside development and repair.
I received the fixed input and review assignment without proposer discussion, defense or a prior verdict.
I checked the statement, proofs and necessary mathematical inputs and formed my findings before consulting the dependency reviews listed below.

**I recommend a proved assessment at the exact scope of v20.**
I found no mathematical gap in (1)–(7), the intersection assertion, the powered consequences or the example.
In particular, one admissible error subtracted in (1) is
\[
             (1+B)\big(20d+5000r\sqrt d\log(2d)\big).
\]
The following checks give this nonoptimal choice and identify precisely which earlier arguments enter.
This finding makes no adoption or Task decision.

### Metrics, lattices and the scope of comparison

Distinct monic irreducibles in characteristic zero give \(2d=N\) distinct roots, including when \(d=1\).
The constant terms give nonzero roots and \(\prod_Z|x|\ge1\).
With [v18's reflection](../../claims/Yin_C_G0926_v18.md#energy) this implies
\[
 \sum_Z(1-|u_x|)\le\sum_Z|\log|x||\le2M,\qquad
 \sum_Z(1-|u_x|^2)\le4M.
\]
Here \(M\) is the sum of the two total logarithmic measures.
No unit or reciprocal condition enters (1).

In [v10's coordinates](../../claims/Yin_C_G0926_v10.md#trace), normality and simple eigenvalues give orthogonal eigenlines after complexification.
Real conjugation pairs equal weights, and the two real unit vectors \((1,1)/\sqrt2,(i,-i)/\sqrt2\) in a conjugate coordinate pair form a unitary basis on complexification.
Thus positive row factors on evaluation give the allowed metrics and ordinary real covolumes use the absolute determinant once.
For the canonical factors the squared Vandermonde cancels \(\prod|P'(x)|\) on the first list, and likewise on the second.
Covolume one fixes the product of the further factors on each list.
These arguments apply to the two general orders of [v19](../../claims/Yin_C_G0926_v19.md#identity) without any assumption about the trace lift.

Clearing a denominator of \(A\) shows that \(D_A\) has full rank, and \(A\) is invertible, so \(AD_A\) also has full rank.
The projections of a graph basis are bases of those lattices.
Their determinant moduli are \(I_A,I'_A\), while \(\det(W^*W)=V^2\) in the orthogonal sum.
For an intersection of index \(h\) in the graph, \(V\) increases by the factor \(h\).
This preserves (1) with the old indices, and even with both projected indices recomputed since each also gains a factor \(h\).
A finite-index ambient intersection has finite \(h\) by injection of the quotient into the ambient finite quotient.

### Sampling and the two logarithm bounds

Put \(H=1+B,\ L=\log(2N),\ U_0=\sqrt{HN}L,\ D_0=H\sqrt N L\).
For \(F=P\) or \(PQ\) of degree \(n=d\) or \(N\), let \(Z_F\) be its roots.
At depth \(1/N\), [v18, (4)](../../claims/Yin_C_G0926_v18.md#distances) gives
\[
 E_{1/N}(Z_F)\le nL+2(n-1)B+n(n-1)/(2N)\le 2HnL .
\]
Indeed the reflected distance dominates \(|x-y|/(a_xa_y)\) before damping by the disk difference of squares on the same side and equality on opposite sides.
Damping costs \(1/(2N)\) per ordered off-diagonal pair.
The product of the original off-diagonal distances is the absolute nonzero integral discriminant, and every damped diagonal factor is at least \(1-e^{-1/N}\ge1/(2N)\).
This uses the actual depth also for the single polynomial, including the empty off-diagonal product.

In [v19, (6)](../../claims/Yin_C_G0926_v19.md#sample) the grouping parameter is one irrespective of the perturbation rank.
For a pair of reflected diameter \(\delta\), uniform sampling contributes variance at most \(\rho^{2j}\min(4,j^2\delta^2)/4\).
The weighted sum for this pair is at most \(3+\log^+(N\delta)\) for \(\delta>0\).
Indeed the range \(j\le1/\delta\) costs at most one, the remaining terms through \(N\) cost at most \(1+\log^+(N\delta)\), and the exponential tail above \(N\) costs less than one.
Zero diameter costs zero.
Disjoint angular spans and the radial bound give \(\sum\delta\le2\pi+2B\).
The combined sum \(c_j\) has mean \(\rho^j b_j/2\), and independence adds the pair variances.
Nonnegativity allows summation under expectation.
Since \(\log^+ y\le y\), we may choose the sample with
\[
 W_c=\sum_{j\ge1}\rho^{-j}|c_j-\rho^jb_j/2|^2/j
 \le (3+4\pi+4B)d\le16Hd .
\]
Reflected repetitions and tied angles cause no separation requirement on the sample.

Consequently \(\sum\rho^{-j}|c_j|^2/j\le2W_c+E_{1/N}(Z)/2\le17HNL\).
Using \(\sum\rho^j/j\le L\) in Cauchy–Schwarz gives (3) with \(5U_0\).
For \(s\ge1/N\), the same calculation with \(E_{1/N}(Z_P)\) and \(\sum e^{-(2s-1/N)j}/j\le L\) gives \(|L_s|\le U_0\).
All these logarithmic series converge absolutely at the indicated radii.

### Avoidance and removal of smoothing

The denominator \(A_0\) has no closed-disk zero, and \(|\ell|\ge1-\rho^d=1-e^{-1/2}\).
For \(|\gamma|=1\), the identity \((1-\bar w\gamma)(\gamma-w)=\gamma|\gamma-w|^2\) gives exactly the positive phase derivative in radians, with multiplicities.
Each kernel has mean one by expanding the two geometric series.
Since \((1+\rho)/(1-\rho)\le2N+1\), we obtain
\[
             1/5\le d/(2N+1)\le D(\gamma)\le d(2N+1)\le5N^2/4.
\]
Strict increase through \(2\pi d\) gives exactly \(d\) simple preimages of every unit value, counted on a half-open turn.
They exhaust the degree-\(d\) numerator \(B_1\).
Even the full closed forbidden arcs of radius \(N^{-5}\) have image length at most \(2N N^{-5}(5N^2/4)<2\pi\) in total.
Hence one common \(\eta\) suffices for all nodes for every \(N\ge2\).

For every root the change from \(s_0=1/N\) to \(s_1=1/\sqrt N\) contributes at least \(-(s_1-s_0)/2\) in the signed difference by damping the first factor further.
For \(|u_x-\gamma|\le N^{-3/4}\) the ratio of the two distances is at least \(N^{1/4}/4\).
For \(N\ge 2^{12}\) its logarithm is at least \((\log N)/12\).
Thus the near count is at most \(12(2U_0+\sqrt N/4)/\log N\le32\sqrt{HN}\), using \(L\le(13/12)\log N\).
Below this cutoff use \(d=N/2\le32\sqrt N\).

At the selected nodes the distance to any reflected root is at least \(N^{-5}/2\), by minimizing along its ray and using the sine bound for acute angles.
At \(s_0\) the distance is at least \(1/(2N)\), and both distances are at most two.
The total absolute change on the near set is therefore at most \(160U_0\).
For the other roots, dividing the displayed squared-distance identity of v20 by \(|1-z|^2>N^{-3/2}\) and using \(\log(1+y)\le y\) gives the stated upper bound, while the first term alone gives the lower bound.
The total absolute cost is at most
\[
 d/(2N)+d/(2\sqrt N)+2B\sqrt N\le 2H\sqrt N .
\]
On the circle \(|\gamma-x|=a_x|1-u_x\bar\gamma|\), including exterior roots.
Adding \(m(P)\le B\) and \(|L_{s_0}|\le U_0\) proves (4) with \(164D_0\).
In particular \(t_i^*\ne0\) and \(\max_i|\log|t_i^*||\le169D_0\).

### Rank and Laurent support

All interpolants differ by a scalar multiple of \(B_1\) since the nodes are distinct and the degree bound is \(d\).
Adding that multiple of the first block to the second preserves \(\Phi\), even if the scalar depends on \(t\).
The interpolant of degree below \(d\) is linear in \(t\), hence \(\Phi\) is homogeneous of degree \(d\).
The division defining \(J\) is in the Laurent ring, with evaluations only at nonzero coordinates.

On the same domain basis the first projection of \(W-W_0\) vanishes and the second has complex rank at most \(r\) by extension of scalars.
The two images of this difference under \(B_1(T),L_t(T)\) have combined rank at most \(2r\) pointwise.
Integrality of \(W_0\) plays no role.
To check the changes of basis explicitly, let \(C\) have the coefficients of the domain basis as columns, \(C_c\) represent \(m_c\), and \(F_\gamma\) have the cardinal polynomials at the nodes as columns in the power basis.
Right multiplication in both blocks by \((C_c C)^{-1}F_\gamma\) gives background inputs \(m_c^{-1}f\) and outputs \(m_b I f\) for these polynomials \(f\).
After removing metric weights and the respective nonzero embedding factors of \(c^{-1}\) and \(b\), the two lists evaluate the same \(f\).
These diagonal operations commute with \(T\).

Evaluation on \(Z\) identifies the space of polynomials of degree below \(2d\) with all row data.
The \(d\) nodal functionals are independent already on polynomials of degree below \(d\), so they admit the claimed completion.
The products with \(B_1,L_t\) have degrees at most \(2d-1\).
Thus the first \(d\) rows on the background are exactly \([0,\operatorname{diag}(t_i A_0(\gamma_i))]\).
The final row change acts on these products and need not commute with \(T\).
All changes are fixed in \(t\) and multiply the determinant by a nonzero constant only.
They are used solely for support.

In the expansion of these rows, more than \(2r\) chosen difference rows are dependent at every complex \(t\), hence that determinant polynomial vanishes.
Each retained background row forces its own factor \(t_i\).
Thus each monomial of \(\Phi\) omits at most \(2r\) variables, a vacuous restriction if \(2r\ge d\).
After division all negative exponents equal \(-1\) and their number equals the positive exponent sum by homogeneity.
This proves (5) and bounds the number of active coordinates by \(4r\).
There is no need for one common active set over all monomials or a rank bound on \(YA-AX\).

### The small polydisk and extrapolation

The formula at line 155 has the required values since its cardinal factors have removable values one at their own nodes and zero at the others.
Differentiation at a node gives \(|B_1'|=|A_0|D\).
On the boundary the shorter arc has length at most \(\pi/2\) times the chord.
After division by \(A_0(z)\), the modulus of the coefficient of \(t_i-1\) is bounded by
\[
  \frac{|\mathcal B(z)-\mathcal B(\gamma_i)|}{|z-\gamma_i|D(\gamma_i)}
        \le (25\pi/8)N^2<10N^2
\]
with continuity at the node.
Thus \(|L_t/A_0|\le1+5/N\), and \(|B_1/A_0|\le2\).
For either numerator \(f\), \(f^\#(z)=z^d\overline{f(1/\bar z)}\) has polynomial extension at zero and the same boundary modulus.
The original and reversed quotients are holomorphic past the closed disk, so the bounds hold inside.
Outside use \(|f(x)|=|x|^d|f^\#(u_x)|\).
The damping inequality applied to each \(\bar w u_x\) now gives the pointwise majorant \(4a_x^d\rho^{-d/2}|A_0(\rho u_x)|\).

Return to the original \(W\) in orthonormal coordinates.
Expansion by blocks gives one evaluation per row.
Writing \(p_S=|\det W_{S,:}|\), we have
\(\sum p_Sp_{S^c}\le\sum p_S^2=\det(W^*W)=V^2\)
by complementation and the Gram determinant expansion.
This is the calculation in [v13](../../claims/Yin_C_G0926_v13.md#gain) for general graph columns, without invoking its displacement theorem.
The pointwise constants give \(4^{2d}\), the radial factors give \(e^{dM}\), smoothing gives \(\rho^{-Nd/2}=e^{d/2}\), and division costs at most \((16/15)^d\).
Thus (6) holds with \(C_B=B+4\).

In the subset sum the coefficient of \(J(t(U))\) before truncation is \((1-1)^{d-|U|}\), one for the full set.
Within each inner sum a missing coordinate of \(S\) pairs equal evaluations with opposite signs.
Hence (5) permits restriction to \(|S|\le4r\) before taking absolute values.
For \(m=|U|\) freeze the other variables at one and clear each remaining possible simple pole once.
The polynomial has total degree at most \(m+2r\le6r\), also after translation to the center.
On the distinguished boundary of radius \(N^{-4}\) its modulus is at most \(2^m H_0\).
Iterated circle integration against the corresponding negative Fourier character extracts a Taylor coefficient of multi-index \(\kappa\) times \(N^{-4|\kappa|}\).
Thus the bound is \(2^mH_0N^{4|\kappa|}\) with no factorial or extra power for the dimension.

Write \(T_*=\max_i|\log|t_i^*||\).
There are at most \(\binom{m+6r}{m}\le2^{10r}\) coefficients and at most \((1+2d)^{4r}\) pairs, encoding the sorted elements of \(S\) with membership bits and a padding symbol.
Using \(|t_i^*-1|\le2e^{T_*}\) and paying \(e^{mT_*}\) to undo the multiplier gives
\[
 |J(t^*)|\le H_0(1+2d)^{4r}2^{4r+10r}N^{24r}
                    (2e^{T_*})^{6r} e^{4rT_*}
 \le H_0\exp\!\big(r(48L+10T_*)\big).
\]
Since \(T_*\le169D_0\) and \(\sqrt N L\le 2\sqrt2\sqrt d\log(2d)\), the exponent is at most \(5000Hr\sqrt d\log(2d)\).
This proves (7) uniformly, including \(r=0\) when only the empty pair remains and \(J\) is constant.

### Exact recovery and sign of the energy

The admissible choice \(L_{t^*}=P\) has \(P(X)=0\) and \(|\det P(Y)|=\mathcal R\).
Block triangularity gives \(|\Phi(t^*)|=I_AI'_A\mathcal R\prod_{P(x)=0}|B_1(x)|\).
Factoring \(B_1\) and using monicity of \(P\) supplies \(|\ell|^d\prod_i|P(\gamma_i)|\) for the last product.
Division by \(\prod|t_i^*|\) leaves exactly \(|\ell|^d\prod_i|A_0(\gamma_i)|=R_d(B_1,A_0)\) besides the indices and \(\mathcal R\).
The power \(d\) on the leading coefficient agrees with [v13's Sylvester columns](../../claims/Yin_C_G0926_v13.md#comparison).
Adding \(\eta\) times each corresponding second column recovers \(B_0\).
The monic evaluation product is \(\prod_{w,v}|1-\bar v w|\), with all ordered sample pairs and multiplicities.
Its logarithm is \(-S_c\) by absolute convergence, even for coincident samples.

Taking logs of (6)–(7) therefore contributes
\[
 -S_c-\sum_x\log|A_0(\rho u_x)|
 =\sum_{j\ge1}\frac{\Re(\rho^j b_j\bar c_j)-|c_j|^2}{j}
 =\frac{E_{2/N}(Z)}4-\sum_{j\ge1}\frac{|c_j-\rho^j b_j/2|^2}{j}.
\]
The last sum is at most \(W_c\) because \(\rho^{-j}\ge1\).
This checks the sign, the diagonal, the factor \(1/4\) and the doubled depth.
The two linear errors total at most \((B+4)d+16Hd\le20Hd\), proving the advertised bound.

### Arithmetic input and actual consequences

I use the [v7 powers](../../claims/Yin_C_G0926_v7.md#powers) with \(p=2\), including \(a=2^j\) for \(j=0\).
The reciprocal nontorsion unit retains degree under every positive power, so the two lists are full simple orbits with distinct positive total measures \(a\mu,2a\mu\).
Their minima \(P,Q\) are disjoint, \(M=3a\mu\), and \(q=2^{j+1}\).
In [C904 v244](../../claims/Yin_C_G0904_v244.md#digits) the coefficient map at a prime \(p\) has components \(c_i^p+pH_i(c)\) with integral \(H_i\) by symmetric functions modulo \(p\).
It fixes integral vectors modulo \(p\), and the binomial expansion gains a digit on differences already divisible by \(p^s\), \(s\ge1\).
Thus the first digit and \(j\) further steps give \(P\equiv Q\bmod q\), even for repeated residue roots.
Multiplication by \((Q-P)/q\) on \(O_P\) has nonzero integral determinant of modulus \(\mathcal R/q^d\).
This verifies [C911 v1, (3)–(4)](../../claims/Yin_C_G0911_v1.md#digits) with the full exponent \(d\).

I checked [v18, (1)](../../claims/Yin_C_G0926_v18.md#statement) for the union itself.
The following are the critical points of that check.

* Set \(A_e=1+E/N\) and \(F_t=\sum_{j\ge1}e^{-tj}|b_j|^2\), where \(F_t\) denotes v18’s derivative sum.
  At \(s=4/N\), \(F_s\le NE/(2e)\).
  The geometric-series kernels summing to \(N^2+2F_t\) have ratio at \(t\le s\) maximized at angle zero since \((\cosh(s+h)-w)/(\cosh(t+h)-w)\) increases in \(w=\cos\theta\), where \(h=-\log|u_xu_y|\).
  Concavity of \(\tanh\) then bounds the ratio by \((s+h)/(t+h)\le s/t\).
  Thus \(F_t\le2NA_e/t\) for \(0<t\le4/N\), and integration of \(-\partial_t E_t=F_t\) gives \(E_t/N\le A_e-1+2A_e\log^+(2/(Nt))\).
  The series and derivative converge locally uniformly for \(t>0\).
* Reflection commutes with powers.
  For \(v_i=(e^{-tj/2}b_{ij}/\sqrt j)_j\), summing the damped distance estimate on disjoint lists gives the upper bound \(N(i+l)M+tN^2/2-\log|\operatorname{Res}(F_{[i]},F_{[l]})|\) on \(\Re\langle v_i,v_l\rangle\), where \(F=PQ\).
  In the \(p\)-rotation product at depth \(t/p\), the nonidentity rotations contribute diagonal distances with product \(p^N|F(0)|^{p-1}\).
  The off-diagonal product is the squared absolute Vandermonde quotient, at least one since the residues of \(z^{pj}\), \(0\le j<N\), modulo monic \(F\) have integral coefficient matrix of nonzero determinant for a separable powered list.
  This works also for reducible \(F\), giving the gain \(-N\log p\) and costs \(2N(p-1)M+(p-1)tN^2/(2p)\) relative to \(E_{t/p}\).
* For distinct odd primes \(p,l\) the exponent sets divided by \(a\) are \(\{1,2\},\{p,2p\},\{l,2l\}\).
  Full degree and distinct measures exclude all common roots across them and repetitions within them.
  The first coefficient digit applied to all of \(F\) gives the base-to-prime floor \(p^N\) by the same multiplication determinant, and the prime-to-prime floor is one.
  Allowing two in this auxiliary prime set would lose disjointness.
* With \(L_m=\log(1/M), Y=M^{-2/3}L_m,\tau=M^{1/3}L_m,\ t=\tau/N\), [C219 v9](../../claims/Yin_C_G0219_v9.md#selection) supplies \(k\gg M^{-2/3}\) primes in one fixed-ratio interval above \(Y\).
  Each prime contributes a factor at most \(2n\) to \(\binom{2n}{n}\ge4^n/(2n+1)\) since each floor difference in its valuation is zero or one.
  Conversely the primes in \((n,2n]\) divide this binomial coefficient, which is at most \(4^n\).
  Summing over dyadic intervals gives \(\sum_{p\le x}\log p\ll x\).
  These give the two bounds of order \(x/\log x\) for the prime count, splitting at \(\sqrt x\) for the upper bound.
  On the interval, \(pM\ll\tau,\ \log p\gg L_m,\ \log(p/\tau)\ll L_m\).
  The two depths \(t,t/p\) therefore give squared norms \(O(NA_e L_m)\) for \(v_1,v_p\), and the mixed real parts are at most \(-cNL_m\) against the base and \(O(N\tau)\) between distinct primes.
  The prime average has squared norm \(O(N(A_e L_m/k+\tau))\).
  Cauchy–Schwarz against \(v_1\) yields \(1\ll A_e^2M^{2/3}+A_e M^{1/3}\), so subtracting one for sufficiently small \(M\) proves \(E/N\gg M^{-1/3}\).
  This calculation squares the combined moments and permits cancellation.

Since \(I_AI'_A\ge1\), subtracting \(d\log q\) from (1) and dividing by \(2d\) proves (2) with error at most \(H(10+2500K)\) in the stated rank range.
The energy term is \((E/N)/4\), so it dominates this fixed error as \(M\to0^+\).
For bounded \(M\), nonnegativity alone bounds \(\tfrac12\log q-H_g(A)\) above by the same constant.
In [v1's window](../../claims/Yin_C_G0926_v1.md#powers) the least dyadic power reaching \(u\) gives \(u\le a\mu<2u\), so \(B=6u\) suffices.
The exclusion holds on every actual sequence in these orders and this rank range, even along subsequences.
It does not settle the existence of shrinking sequences, the universal conditional in v1, or arbitrary realizations and rational lifts.
For large ranks the error can dominate the energy, since already \(E\le E_{1/N}\ll_B N\log(2N)\).
A graph covolume lower bound supplies no lower estimate of the required Gaussian overlap.

### The generated lattice

For \(d\ge2\) the matrix unit \(e_0e_{d-1}^t\) has rank one and square zero, giving the integral inverse \(I-qe_0e_{d-1}^t\).
Subtracting the graph vector over \(Xe_{d-2}\) from the image under \(T\) of the vector over \(e_{d-2}\) gives \((0,-qe_0)\), also for \(d=2\).
Negation and the next \(d-1\) powers supply all the multiples \(qe_j\) in the second summand.
The graph projects onto \(O_P\) and is congruent to the coefficient identity, hence adjoining these vertical vectors gives the whole lattice.
The reverse inclusion follows from invariance by the common residue presentation and the unit generators.
The difference of residues is onto \(O_Q/qO_Q\), giving index \(q^d\) in \(O_P\oplus O_Q\).

For a strict check take \(P=z^2-3z+1\), \(a=1\), \(Q=z^2-7z+1\).
The positive reciprocal conjugates remain distinct under every power, and \(\mathcal R=16\) since \(Q-P=-4z\).
For \(I\) the generated group consists of simultaneous evaluations of integral polynomials, with vertical part \(P(Y)O_Q\) by monic division, hence index \(16\).
For the indicated change the index is \(2^2=4\).
The determinant used to prove (1) retains \(\mathcal R\) through specialization at \(P\) independently of this drop.

### Source completeness and review limits

The following identifications supplement the local calculations in v20.
I found no unresolved source input at the scope used.

* [GMR18, arXiv v2, §7, p. 14, (7.2)–(7.4)](../literature/GMR18/Yin_U001.md#gmr18-u001) gives the finite Blaschke boundary derivative with multiplicities, unchanged by a unit factor.
  [Nat26, DLMF 1.2.8, §3.3(i), (3.3.1)–(3.3.2)](../literature/Nat26/readme.md#lagrange-interpolation-attribution-20261012) covers the distinct complex interpolation nodes, with \(n=d-1\) or \(2d-1\).
  I used the recorded passage checks for attribution.
* I checked Shapiro's MAT330 notes of 14 May 2023, [Sha23, Theorem 6.26, p. 50, (6.12)](../../literature/pdf/Sha23.pdf#page=50), [Theorem 6.30, p. 53](../../literature/pdf/Sha23.pdf#page=53) and [Corollary 7.52, p. 88](../../literature/pdf/Sha23.pdf#page=88).
  I accept the circle formula and estimate for each polynomial variable about one and the maximum modulus principle on the connected unit disk for the pole-free quotients, with constant functions covered directly.
  I checked statements and applicability without a full review of the source proofs.
* I used [R1627](Yin_R_G1627_v1.md#finding) for its recorded HR08, Proposition 3.3 and Theorem 6.2, and Kni14, Corollary 8, p. 16, identifications.
  The transposed Sylvester convention has the same determinant modulus, and the Gram expansion pairs \(\bar W,W\) in the transpose convention.
  No v13 displacement hypothesis or partition estimate is imported.

After checking the premises I compared [R1620](Yin_R_G1620_v1.md#finding) on real volumes, [R1627](Yin_R_G1627_v1.md#finding) on the expansion, [R1587](Yin_R_G1587_v1.md#finding) and [R1491](Yin_R_G1491_v1.md#finding) on powers and the saving, [R1126](Yin_R_G1126_v1.md#finding) and [R562 v1967](Yin_R_G0562_v1967.md#finding) on coefficient powering and [R1457](Yin_R_G1457_v1.md#finding) on prime supply.
I also compared [R1642](Yin_R_G1642_v1.md#finding) on the exact v18 input.
The first 8,792 bytes of v18 match the input in R1642 (SHA-256 `FE6E6962A40148B96AB546BFF6513F5066D9EA6334D148DA2150C6D68DECCB68`), before the appended [assessment](../../claims/Yin_C_G0926_v18.md#decision-smoothed-energy).
The [single-orbit rotation](../../claims/Yin_C_G0909_v2.md#rotation) and [Mat96, Lemma 2, p. 416](../literature/Mat96/Yin_U001.md#nonvanishing-and-simultaneous-arithmetic-divisibility) give comparisons for that input, whose product case is proved directly.
I checked the required v19 arguments directly at SHA-256 `FB238BAB732455E983F989B11EB3956DB2451A6A6EC68DA0523C0516A2D54290`.
At 2026-12-13T04:47 UTC I compared those checks with [R1643](Yin_R_G1643_v1.md#finding) on the same input, including its treatment of repeated samples and real volumes.
Only v19's paired sampling, product calculation and setup enter, independently of its optimization or equality cases.
The general inequality and bounded-window exclusion use the upper discriminant estimate of v18, while the diverging conclusion additionally uses its two-orbit lower bound.
No step assumes v20, a saving construction or the Lehmer gap.
The bindings cover the inspected arguments and uses, without selecting assessments for any of these versions.
This is a mathematical proof review, without proof-assistant verification or a completion review of [G0001](../../tasks/Yin_T_G0001_v1.md#contract) or the [unrestricted contract](../../tasks/Yin_T_G0002_v1.md#contract).

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C926 v20 statement](../../claims/Yin_C_G0926_v20.md#statement) | Entire fixed candidate, all hypotheses and quantifiers of (1)–(2), intersection, shrinking limit and bounded window. |
| [Finding](#finding) | [Nodes](../../claims/Yin_C_G0926_v20.md#nodes) | Paired sample, (3), phase, leading coefficient, all preimages and common avoidance for every degree. |
| [Finding](#finding) | [Root values](../../claims/Yin_C_G0926_v20.md#samples) | Single-list depth, near count, both radial errors, reflection and (4). |
| [Finding](#finding) | [Determinant](../../claims/Yin_C_G0926_v20.md#determinant) | Interpolant freedom, fixed changes on both blocks, pointwise ranks, polynomial identity, (5) and active coordinates. |
| [Finding](#finding) | [Small polydisk](../../claims/Yin_C_G0926_v20.md#small) | Cardinal factors, boundary and disk bounds, padded reversals, complementary minors and every factor of (6). |
| [Finding](#finding) | [Extrapolation](../../claims/Yin_C_G0926_v20.md#extrapolation) | Subset cancellation, degrees, Cauchy estimate, counts, (7), indices, full resultant and energy recovery in (1). |
| [Finding](#finding) | [Generated lattice](../../claims/Yin_C_G0926_v20.md#limits) | Rank one, all nonnegative iterates, exact ambient index, possible strict drop and stated limits. |
| [Finding](#finding) | [C926 v19 orders](../../claims/Yin_C_G0926_v19.md#identity) | General monogenic setup, metrics and coefficient identity only. |
| [Finding](#finding) | [C926 v19 sampling](../../claims/Yin_C_G0926_v19.md#sample) | Proof of (6) at grouping parameter one, arbitrary ties, independent choices and weighted error. |
| [Finding](#finding) | [C926 v19 product](../../claims/Yin_C_G0926_v19.md#polynomials) | Monic evaluation, repetitions, log series, damping and completed square at grouping parameter one. |
| [Finding](#finding) | [C926 v18 bound](../../claims/Yin_C_G0926_v18.md#statement) | Two-orbit case of (1) for the full-degree unit, all required dyadic powers and small total measure. |
| [Finding](#finding) | [C926 v18 moments](../../claims/Yin_C_G0926_v18.md#energy) | Closed-disk reflection, sum before squaring, ordered pairs and depths. |
| [Finding](#finding) | [C926 v18 scales](../../claims/Yin_C_G0926_v18.md#scales) | Kernel ratio and integrated estimate at both depths in the prime argument. |
| [Finding](#finding) | [C926 v18 distances](../../claims/Yin_C_G0926_v18.md#distances) | Mixed bound (3) and (4) for the separable monic product and the single polynomial at depth one over the union size. |
| [Finding](#finding) | [C926 v18 rotations](../../claims/Yin_C_G0926_v18.md#rotations) | Formula (5) for the product of two minima, diagonal and integral Vandermonde quotient. |
| [Finding](#finding) | [C926 v18 primes](../../claims/Yin_C_G0926_v18.md#primes) | Both floors in (6), common prime set, averaging, constants and exponent for the union. |
| [Finding](#finding) | [C926 v13 convention](../../claims/Yin_C_G0926_v13.md#comparison) | Absolute Sylvester determinant at degree \(d\) only. |
| [Finding](#finding) | [C926 v13 expansion](../../claims/Yin_C_G0926_v13.md#gain) | Complementary-minor step of the proof of (7) applied directly to the graph basis. |
| [Finding](#finding) | [C926 v10 metrics](../../claims/Yin_C_G0926_v10.md#metrics) | General orders and normal embedding conventions. |
| [Finding](#finding) | [C926 v10 domains](../../claims/Yin_C_G0926_v10.md#volumes) | Rational graph, indices, orthogonal sum and unnormalized volume. |
| [Finding](#finding) | [C926 v10 coordinates](../../claims/Yin_C_G0926_v10.md#trace) | Equation (7), real conjugate planes, complexification and diagonal rescaling. |
| [Finding](#finding) | [C926 v10 reflection](../../claims/Yin_C_G0926_v10.md#reflected) | Scalar reflected distance and damping only. |
| [Finding](#finding) | [C926 v7 congruence](../../claims/Yin_C_G0926_v7.md#statement) | Congruence lattice and affinity definitions only. |
| [Finding](#finding) | [C926 v7 powers](../../claims/Yin_C_G0926_v7.md#powers) | Two full powered orders at \(p=2\), all dyadic exponents, quotient ring and invariance. |
| [Finding](#finding) | [C926 v1 graph](../../claims/Yin_C_G0926_v1.md#graph) | Volume per degree and congruence conventions in (4). |
| [Finding](#finding) | [C926 v1 saving](../../claims/Yin_C_G0926_v1.md#powers) | Fixed positive window and actual subsequence quantifier at \(p=2\). |
| [Finding](#finding) | [C911 v1](../../claims/Yin_C_G0911_v1.md#digits) | Coefficient congruence (3) on both inputs and dyadic resultant floor (4). |
| [Finding](#finding) | [C904 v244](../../claims/Yin_C_G0904_v244.md#digits) | Integral coefficient contraction with repeated residue roots allowed. |
| [Finding](#finding) | [C219 v9](../../claims/Yin_C_G0219_v9.md#selection) | First paragraph only, uniform prime supply in a fixed-ratio interval. |
