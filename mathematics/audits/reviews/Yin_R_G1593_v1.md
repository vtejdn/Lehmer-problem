---
author: Yin
---

# Separate row heights and continuation from one logarithmic derivative in C917 v64

<a id="finding"></a>
## Independent whole-proof finding

At 2026-12-13T01:16 UTC I found both bounds in [v64 (1)](../../claims/Yin_C_G0917_v64.md#statement) and the auxiliary results (2)–(8) valid with absolute implied constants under the stated hypotheses.
I recommend acceptance at that scope.
The first bound requires no derivative model.
The second retains \(\log^+(d/J)\), which vanishes for \(0\le d\le J\).
The qualification concerning line 76 matters for reuse.
I found no unresolved mathematical or source obligation for the stated integral result.

Yin is the human record author.
I reviewed as a separate Codex agent outside proof development and repair, with the fixed assignment, applicable rules and mathematical inputs, without proposer discussion, defense or a prior verdict on v64.
I formed my findings from the candidate and the arguments for its premises before reading the earlier project findings discussed below.
Line numbers refer to all 276 lines of the 15,839-byte working file, SHA-256 `D69C2C574AAE1FC63BA70B155FB6730D18B5B980FFDD08DD9EE9A767AD006E0A`.
This is a mathematical review without proof-assistant verification.
It makes no adoption or Task decision.

### Normalization and initial orders (lines 15–80)

For \(P=z^u(c+\cdots)\ne0\), [Den09](../literature/Den09/Yin_U001.md#mahler-measure) and [Hay59](../literature/Hay59/Yin_U001.md#hay59-u001) give
\[
 m_s(P)=\log|c|-us+Z_P(s),\qquad
 Z_P(s)=\sum_{P(\alpha)=0,\ \alpha\ne0}(-\log|\alpha|-s)_+ .
\]
The mean uses probability arclength, natural logarithms and the full multiplicities.
Circle roots have integrable logarithms and zero weight there.
A maximum with one nonzero polynomial has integrable logarithm by comparison with that member, even at shared zeros.
An identically zero member contributes only the prescribed zero cost.
For integral entries \(\log|c|\ge0\), so \(Z_P(s)\le m(P)\) and each row height is nonnegative by a coordinate nonzero at zero.
Circular means of the subharmonic log maxima decrease weakly as \(s\) increases.
Dividing both multipliers by \(z^r\) preserves the boundary costs and the quotients.
It increases the row heights at a fixed depth \(s\) by \(rs\), so the heights and \(k,J\) in (1) must use the indicated reduced multipliers.

For (2) the minors in order \(12,13,23\) are \(D,D,-D\).
The two nonzero constant vectors are proportional and each has at most one zero coordinate.
In \(\mathbb Q[[z]]\) divide each row by its entry in one common column nonzero at zero.
In every other column the difference has order \(j\) since it is a signed minor divided by the product of those two units.
Consequently orders coincide up to truncation at \(j\), including infinite orders.
The proof of [v25 (19)](../../claims/Yin_C_G0917_v25.md#targets) applies to these triples at **every** \(0<s\le1/j\) by the following checks on [v20 (4)–(18)](../../claims/Yin_C_G0917_v20.md#determinant).
The single endpoint of v20 (5) alone would not give this range.

* If a coordinate reaches \(j/2\), the corresponding coordinate in the other row does too.
  Use it with the chosen column in each row.
  For a nonzero high entry, the quotient with that entry on top has the second vanishing condition of v20 (10).
  Its preimages of zero, infinity and the third value are covered by row zeros, with third value \(-1\) for \(12\) and \(1\) for \(13,23\).
  The remaining coordinate is nonzero at zero.
  Thus the determinant coefficient in (11) is zero, and the logarithmic term of (12) can be absorbed into half the pair mean plus an absolute constant.
  An identically zero high entry leaves just the other member's radial measure, at most its boundary cost.
  Passing to the full row costs at most \(\log 2\) per row.
  This covers equality at \(j/2\) and a zero third entry.
  If the corresponding orders differ, the smaller is exactly \(j\) and the larger can be infinite.
* Otherwise all entries are nonzero and the common column orders \(r_l\) satisfy \(r_l+r_m<j/2\), since at most one is positive.
  After division by \(z^{r_l+r_m}\) the two products in each pair have equal nonzero integer constants and their difference has order \(j-r_l-r_m>j/2\).
  Their six costs sum to \(2K_0\).
  Write \(W(s)\) for the sum of the three nonnegative pair means after division.
  For each pair Jensen applied to the difference bounds the distinct nonzero determinant count with weights at \(s/2\) by that pair's mean there plus
  \(\log 2+(j-r_l-r_m)s/2-\log|[z^j]D|\le\log 2+1/2\).
  Averaging supplies \(W(s/2)/3\) plus this constant.

### Constants in the determinant comparison

For the normalized area of v20 (6), the sphere length element is \(2|dy|/(1+|y|^2)\) and area is divided by \(4\pi\).
For a nonconstant meromorphic map past a closed disk the disk inequality is \(S(r)\le n+b\ell(r)\), with \(n\) a distinct interior preimage count for three fixed values, and with area and boundary length \(\ell\) counted with multiplicity.
The disk is a Jordan domain, the map is open and orientation preserving with branching, its fibers are finite there by isolation and compactness, and its spherical boundary speed is bounded.
Changing sign interchanges the two fixed triples isometrically.
Taking \(n\) on the enlarged disk, \(\ell(r)^2\le8\pi^2 r S'(r)\) gives
\[
 S(\rho)\le n+\frac{8\pi^2b^2}{\log(1+\eta)}
\]
by integrating \(S'/(S-n)^2\) when \(S(\rho)>n\).
The coefficient of \(n\) stays one.
Constant maps have zero area.

For the low orders, [v20 (8)–(9)](../../claims/Yin_C_G0917_v20.md#local) saves one of three determinant counts.
On a disk \(E\) of radius \(\rho\) the two row log norms have Riesz masses on \(4E\) bounded by \(O(1+n_0(64E))\), where \(n_0\) counts row zeros with multiplicity.
This uses the disk inequality through \(6E\) and the common-zero atoms.
Harmonic division on a circle between \(3\rho\) and \(4\rho\) avoiding row zeros gives norms at most one, with losses on \(E/4\) bounded in integral by \(O(\rho^2)\) per unit mass from the Green kernel majorant \(\log(8\rho/|z-w|)\).
Area averaging gives a point in the inner quarter disk of combined loss \(O(1+n_0(64E))\).
At that point two entries in each row attain at least half the largest modulus.
A cross-product using distinct columns therefore has modulus at least the product of the two normalized Euclidean norms divided by eight.
Jensen on the disk of radius \(2\rho\) about that point has weight at least \(\log(8/5)\) on \(E\) and boundary log norm at most \(\log(2\sqrt2)\).
This bounds one area by \(O(1+n_0(64E))\).
For the other two maps each preimage of \(0,\infty,1\) after cancellation forces an original product zero or determinant zero, so the total determinant coefficient is two.

In [v20 (12)–(17)](../../claims/Yin_C_G0917_v20.md#radial) the preliminary power substitution by an integer \(l\) preserves \(js\) at depth \(s/l\) and preserves both weighted counts since every nonzero root has \(l\) lifts of depth divided by \(l\).
The local estimates apply again to the composed rows.
Convergence to the nonzero constant vectors on the fixed inner disk allows the Euclidean mean excess at depth \(1/4\) to be at most one, bounding the tail beyond \(1/2\) by two per pair.
No bound on \(l\) enters.
For center depth \(t\), the constant in the disk inequality costs \(O_\eta(1+\log(1/(js)))\) through \(16/j\).
Deeper disks meeting a denominator zero charge the row zeros.
For each normalized denominator \(X/O\), the full angular mean of \(-\log|X/O|\) at depth \(t>s\) is the corresponding pair mean at \(s\) minus \(m_t(X)\).
Since \(X(0)\) is a nonzero integer, Jensen bounds the sum of these means by \(W(s)\), with the single pair mean used in the high case.
Thus the fraction of all angles failing the threshold \(jt/16\) is at most \(\min(1,16W(s)/(jt))\), giving \(O_\eta(1+\log(2+W(s)))\) against \(dt/t\).
On good disks the half-radius Poisson ratio is three, leaving decay exponent
\((1-2\eta-1/16)/2-3/16=9/32-\eta>1/4\)
from the order \(j/2\).
Cauchy's estimate then gives area \(O(e^{-jt/2})\), integrable uniformly from \(jt=16\).

For enlargement \(\lambda\), centers seeing depth \(v\) lie within radius \(\lambda\eta v/(1-\lambda\eta)\) and have \(t\ge v/(1+\lambda\eta)\).
The inner comparison for \(\lambda=1\) uses radius \(\eta v/(1+\eta)\) for \(s\le v\le1/2\).
With the weights in v20 (15)–(16), the enlargement by \(64\) charges only row zeros.
For \(\eta=1/1024\), \(u=(1+\eta)\eta\), the determinant comparison and the average over three pairs give coefficient at most
\[
 \frac23\frac{(1+\eta)^5(1+u)^2}{(1-\eta)^2(1-u)^3}<\frac34
\]
on \(W(s/2)\).
The large constants \(C_\eta\) in the local bounds multiply only additive errors.
Absorbing \(W(s)/8\) leaves a coefficient below \(6/7\).
The remainder after \(i\) steps is at most \((6/7)^i W(0)\to0\) for each fixed input.
The sum with costs \(1+K_0+\log(1/(js))+i\log2\) is uniform.
Restoring each monomial subtracts \((r_l+r_m)s\) from its mean.
In either case the pair means also have the lower bound \(m_s(D)-\log2\ge-1-\log2\).

### Extracting the heights (lines 76–104)

Line 76 must be read within the stated class of **integral triples**.
The row zero costs and the lower bounds for the normalized means also use integrality of the individual first coefficients.
For instance, outside this class take an integer \(u>1\) and rows
\[
 (u^2,0,u^2),\qquad (u^{-1},z/u^2,u^{-1}+z/u^2).
\]
They have \(D=z\) and \(K_0=0\), yet the sum in (2) at \(H=1\) is \(\log u\).
Thus integrality of the determinant's first coefficient alone would be insufficient.
All uses in v64 satisfy the full hypothesis.

Each \(K_{lm}\ge |D|/2\), and choosing a maximum of row \(a\) leaves a different column of row \(b\) of modulus at least \(H_b/2\) by the sum relation.
One pair therefore gives \(H_aH_b/2\) and the other two give \(|D|^2/4\).
The resulting integrated upper bound for the sum of the two heights is the sum of the three product means plus \(\log8-2m_s(D)\).
At \(s=1/\max(H,j)\) this extra term is at most \(\log8+2\), and \(\log(1/(js))=\log^+(H/j)\).
Monotonicity gives (2) also for \(H<j\).
Comparing to the constant row at zero costs at most another \(K\) by Jensen, and any nonzero comparison determinant has order at least one.
For an identically zero determinant the row is proportional to its constant vector, so the member with larger constant modulus realizes the maximum everywhere and its radial measure is at most \(K\).
This gives (3) and settles (5) for constant \(f\), including \(C\equiv0\).
A nonconstant quotient has all three entries nonzero as polynomials.

### The two radii and the logarithmic derivative (lines 106–183)

Let \(\alpha,\beta\) be the initial orders of \(A,B\).
Their minimum is zero, \(\kappa=\alpha+\beta\) and \(F(0)=\alpha-\beta\), allowing either sign.
Under \(z\mapsto z^{64}\) the means at divided depths recover the old means by periodicity.
The operator \(\partial\) gives the factor \(64\) on the model and every \(c_n\), also on the constant term.
The new orders are \(64n\), the error has order at least \(64(N+1)\), and a degree bound \(64d\) preserves the ratio with the enlarged \(B_*\).
Neither \(t\) nor \(K\) changes.
In the new variables \(s=1/N\le1/B_*\), \(a\le2/B_*\le1/32\), \(\kappa s\le1\) and \(a\kappa\le2\).

Write \(H_2(s)\) for the circular mean of the log Euclidean norm and \(H_2(\infty)\) for its value at the center.
Differentiation in a regular chart gives \(\Delta\log(1+|f|^2)/2=2|f'|^2/(1+|f|^2)^2\).
The reciprocal chart gives the same density, and each common zero contributes its smaller order to \(\Delta/(2\pi)\) of the log norm.
The center is free of common zeros and \(0\le H_2(\infty)\le K+\tfrac12\log2\).
Thus [v20 (13)](../../claims/Yin_C_G0917_v20.md#center) holds with weight \((v-s)_+\) on area and common atoms, even when only one constant is nonzero.
The change \(z=e^{-w}\) covers the punctured disk once per period with the derivative included in \(f^\#\).
The atoms cost at most \(K\).
The area beyond \(2/B_*\) with weight \(v\) costs at most \(2(H_2(1/B_*)-H_2(\infty))\) by \(v\le2(v-1/B_*)\).
Since \(0\le H_2(t)-h_t(A,B)\le\tfrac12\log2\) at either depth, this proves (6).

In [v27's rectangles](../../claims/Yin_C_G0917_v27.md#area) the two sides are between \(a/65\) and \(a/64\).
The radius \(a/32\) disk contains the rectangle, and its eightfold enlargement stays at depths between \(3a/4\) and \(9a/4\).
This gives bounded overlap across scales and within each grid, also across the periodic seam.
Use the disk inequality from \(4E_P\) to \(6E_P\) with \(\eta=1/2\).
After cancellation a preimage of \(0,\infty,-1\) is still a zero of \(A,B,C\), respectively.
Thus \(S_f(4E_P)\le q_P+O(1)\), giving the first part of (7).
When \(q_P=0\), harmonic normalization of \((1,f)\) on \(3E_P\) gives a Green potential of bounded mass whose integral on \(E_P\) is \(O(a^2)\).
At some point of \(E_P\) one normalized entry is bounded below absolutely.
Its nonnegative harmonic loss increases by a factor at most \(2\cdot5\) on \(2E_P\) via the center.
Cauchy's estimate for the resulting bounded chart gives \(\sup_P f^\#\ll1/a\).
Each counted zero has weight \(v\ge3a/4\), so the sum of \(a q_P\) is \(O(K)\), paying also the unit terms on those rectangles.

For \(a\ge8s\) the scaled radius \(r=\exp(s-a/4)\) satisfies \(1-r\ge a/16\).
The boundary integral of \(\big|\log|f|\big|\) is \(2h-m_s(A)-m_s(B)\le2h+1\).
Removing monomials shifts the boundary logarithm by a constant of modulus at most one.
Using the two finite inner factors \(B_A,B_B\) for the remaining interior roots in \(\zeta=e^s z\), put \(\mathcal B=B_A B_B\).
Then \(-\log|\mathcal B(0)|=Z_A(s)+Z_B(s)\le K\).
For \(\psi\) the analytic log of the remaining quotient, pole cancellation gives
\[
 \mathcal B F=(\alpha-\beta)\mathcal B+
 \zeta(B_A'B_B-B_A B_B')+\zeta\mathcal B \psi'.
\]
The inner derivatives cost \(O(1/a)\).
The analytic Poisson kernel derivative has modulus \(2/|\xi-\zeta|^2\) and angular mean \(2/(1-r^2)\), so the last derivative costs \(O((1+h)/a)\) in mean.
The constant shift drops out, and circle factors have the \(L^2\) logarithm limit by the square-summable coefficients of the analytic log series.
Hence \(\langle a|\mathcal B F|\rangle\ll1+h\).
Taking the mean of \(\log(1+a|\mathcal B F|)-\log|\mathcal B|\) bounds the left side of (8) by concavity and Jensen, even with isolated zeros on the averaging circle.

### Comparison, direction and boundary terms (lines 185–232)

There are at most \(1+t\) intervals, and the common threshold is \(L=64(1+K+\log(2+h))\).
Write \(b=n_{j+1}\) and \(D_j=\deg G_j\) on one interval.
All omitted terms start at order at least \(b\), including at the final endpoint \(N+1\).
A common product denominator gives the stated bound on both polynomial degrees before cancellation, independent of \(c_n\).
The slabs \(s/2\le a<8s\) number at most four and include any unassigned slab.
The additional range \(b/L<1/a<b\) has at most \(1+\log_2 L\) scales per interval.
A whole slab costs \(O(1)\) apart from zeros since it contains \(O(1/a)\) rectangles.
Equality \(aD_j=1\) pays the full unit, while \(a=8s\) and \(ab=L\) are permitted for comparison.

For \(aD_j<1\) the three entries are analytic past the comparison circle, since \(a/4>s\) and \(\mathcal B\) cancels the noncentral poles of \(F\).
The [common division in v27](../../claims/Yin_C_G0917_v27.md#normalized) uses the Poisson extension of \(\log\max(|Q_j|,a|Q_jF|,a|P_j|)\).
An isolated pole in the data has integrable logarithm.
Reflection of interior zeros and the circle-factor limit give majorization of each nonzero analytic entry, since \(|\mathcal B|\le1\).
The exponential denominator \(O\) is zero-free.
The last two normalized entries have difference bounded by two and vanishing through degree \(b-1\), hence bounded by \(2e^{-b(v-a/4)}\) inside.
This works for exact agreement and a nonzero constant term.

Reversal of both model polynomials in degree \(D_j\) and monotonicity at reciprocal radii bound the drop of the mean log maximum of \(|Q_j|,a|P_j|\) by \((v-a/4)D_j\le7aD_j/4\).
Together with (8) and the inner factor loss this bounds the mean of
\[
 W=\log|O|-\log|\mathcal B|-\log\max(|Q_j|,a|P_j|)\ge0
\]
by \(O(L+aD_j)\), uniformly in the coefficients.
The nonzero model polynomials have at most \(2D_j\) roots, costing \(O(aD_j)\) by overlap.
Where \(W>ab/100\) throughout a rectangle its integral is at least a constant times \(a^3 b\), against \(O(aL)\) on the slab.
This costs \(O(L/(ab))\) in summed \(a\).
On a remaining rectangle the larger of \(|\mathcal B Q_j/O|\) and \(|a\mathcal B P_j/O|\) at a witness for \(W\le ab/100\) selects an entry nonzero on \(4E_P\).
Indeed \(q_P=0\) excludes all zeros of \(\mathcal B\) there, and the model zero test excludes roots of each nonzero model polynomial.
The Poisson ratio bounds its loss on \(P\) by \((5/3)^2ab/100=ab/36\).
Dividing by the maximum of the two comparison moduli leaves exponent at least \((3/4-1/36)ab=13ab/18\), sufficient for the stated relative error.

For \(G_j\ne0\) put \(p=(d/dw)\log G_j(e^{-w})\).
Its factors give at most \(2D_j\) signed terms \(z/(z-c)\), counting repetitions and \(c=0\).
For exterior \(c\) use \(1-1/(1-z/c)\).
Splitting by sign and side gives four positive-real-part kernel sums and a constant of modulus at most \(2D_j\).
A group of size \(k>0\) has value \(k\) at zero in its disk variable and its principal square root has argument bounded by \(\pi/4\).
The mean value property gives a square-root moment at most \(\sqrt{2k}\), hence a total bound \((4+\sqrt2)\sqrt{D_j}\) by subadditivity and Cauchy–Schwarz.
Fatou from nearby depths handles equality of radii off finitely many angles.
The same model zero test makes \(p\) holomorphic on \(4E_P\).
At a witness for \(a|p|>1\) the sub-mean inequality gives integral of \(|p|^{1/2}\) at least \(\pi a^{3/2}/1024\) on a radius \(a/32\) disk contained in \(2E_P\).
Bounded overlap over a depth range \(O(a)\) charges \(O(\sqrt{aD_j})\) for the discarded perimeters.
The retained integral of \(|p|\) has the same bound since \(|p|\le a^{-1/2}|p|^{1/2}\) there.

With \(q=|f|/(1+|f|^2)\), the derivatives of a local log of \(f(e^{-w})\) are \(-F,-iF\).
Thus \(\nabla\Phi=q(-\Re F,\Im F)\) has length \(f^\#\), and \(|\operatorname{div} V_j|\le2|p|\) on retained neighborhoods.
Putting \(\delta=2e^{-ab/2}\), the projection loses at most \(2q|F-G_j|\) and
\[
 q|F-G_j|\le\frac{\delta}{1-\delta}(1/a+f^\#).
\]
Since \(ab\ge L\ge64\), \(1-2\delta/(1-\delta)\ge1/2\).
This gives the factor two on the projection and allows error \(10 e^{-ab/2}/a\), even for a negative projection.
A nonzero constant model has \(p=0\) and fixed direction.
For the zero model the error alone suffices and there is no direction test.

The scale restrictions before individual discards intersect in a single interval, possibly empty.
By (7), \(v(f^\#)^2\ll f^\#\), so the integration by parts is unweighted.
The same field on each band cancels the shared fluxes after splitting sides at all endpoints, including the periodic seam.
Only two end circles of total length at most \(4\pi\) and the charged discarded perimeters remain.
The bound \(\Phi\le\pi/2\) controls the boundary and divergence terms.
The full slab area is \(2\pi a\).
Since \(ab\) doubles starting at least at \(L\), the sums of \(L/(ab)\) and \(e^{-ab/2}\) are at most \(2\) and \(e^{-L/2}/(1-e^{-L/2})\), respectively.
Also \(aD_j\le\sqrt{aD_j}\) when \(aD_j<1\).
This accounts for all terms preceding the double sum.

### Uniform summation and return to the two rows (lines 234–276)

The half-open intervals assign each \(a\) at most once.
For \(d>0\) the number of scales \(1/d\le a\le2/B_*\) is at most \(2+\log^+(d/B_*)/\log 2\).
The smaller scales cost at most \(1/(1-2^{-1/2})=2+\sqrt2\), and \(d=0\) costs zero.
Subadditivity charges every included \(n\le n_j\le1/a\) at most
\(\sum_{a\le1/n}\sqrt{an}\le2+\sqrt2\)
over **all** intervals together.
There is no factor \(1+t\) on the base degree cost.
For \(p=1+t\) we have \(L\le128(p+K+h)\).
Taking logs and using \(\log(1+x)\le\epsilon x+O_\epsilon(1)\) with \(x=(K+h)/p\) gives the two displayed absorption inequalities.
Choose \(\epsilon\) so the coefficient on \(h\) after multiplication by the absolute estimate constant is at most \(1/2\).
The prescribed starting height stays on the right, and \(\log(2+p)\le2\log(2+t)\).
This proves (5), including \(B_*=N\), \(\kappa=B_*\) and empty \(I\), with all parameters restored after dilation.

The reduced rows have determinant \(UV(X-Y)\) of order \(J=g+k\ge1\) and combined cost
\(M+2m(U)+2m(V)+\mathcal M(W_1)+\mathcal M(W_2)\le M+2S\).
Taking \(H=J\) in (2) proves the first assertion.
For \(N\ge J\), each \(A_iB_i\) has order \(k<J\), so (5) applies at \(B_*=J\).
The [Euler recursion](../../claims/Yin_C_G0917_v22.md#euler) applies since \(X/Y\in1+z\mathbb Z[[z]]\).
Successive division by units determines each exponent as the negative residual coefficient and preserves integrality even for negative powers.
Only finitely many factors affect each degree and \(\partial\) preserves the precision.
Since \(f_1/f_2=X/Y\), the difference \(F_1-F_2\) has coefficients \(-ne_n\) on \(z^n/(1-z^n)\) through \(N\), with zero constant.
Thus the extra terms for row two have signs \(+ne_n\) given row one, and for row one have signs \(-ne_n\) given row two.
The supplied row needs no extra terms.
The two applications cost at most an absolute multiple of the right side of (1).

At \(s=1/\max(N,J)\) the two row maxima multiply to dominate both cross-products.
Removing \(UV\) costs at most \(ks\le1\) by Jensen, valid also at shared circle roots by integrability.
Monotonicity then gives the desired bound at \(1/N\), using just the first assertion for \(N<J\).
The first occupied index is \(g\), so \(T=0\) implies \(N<g\le J\).
As endpoint tests, take \(L_1=R_1=R_2=1,\ L_2=1+z^g\).
For \((U,V)=(z^k,1)\) or \((1,z^k)\) the first model is constant \(k\) or \(-k\) for arbitrarily large \(k\).
For \((1,-1)\) the first model is zero, \(W_1=0,\ W_2=z^g\), and \(N=g\) gives \(T=1\).
Two zero third entries would force \(D=0\).

### Source completeness and limits

I accept the external inputs at their recorded statement and application scope.
The measure convention is Den09 v1, §1, and the centered formula is Hay59, Part I, §1.2, (1.2), printed pp. 1–4, including the boundary qualification in the linked unit.
For the disk inequality I used the original inspections in [v20](../../claims/Yin_C_G0917_v20.md#ahlfors), [R1514](Yin_R_G1514_v1.md#finding) and [R1547](Yin_R_G1547_v1.md#finding) of Ahl35, §21, (B₁), p. 181, with the metric comparison in §26, (b₁), pp. 188–189.
The diameter-one convention scales length by one half and preserves the area ratio.
The finite disk hypotheses are those recorded for Zhang v1, Definitions 1.2–1.3 and Theorem A, and Lin, Chen and Zhang v2, Definition 1.1 and Theorem 1.3.
The [disk potential](../../claims/Yin_C_G0345_v904.md#area) uses Cherry and Eremenko v2, §3, Theorems 3.1–3.2, with \(2dd^c=\Delta/(2\pi)\) in measure notation.
The [disk Poisson formula](../literature/ABR01/readme.md#selected-poisson-attribution) gives the continuous harmonic case, and the individual linear factors justify the singular boundary limits used here.
I checked the normalizations and applications from this evidence without a fresh inspection of the original publications or an audit of their proofs.

After the independent checks I compared the relevant arguments and bindings of R1514, [R1522](Yin_R_G1522_v1.md#finding), [R1544](Yin_R_G1544_v1.md#finding) and R1547.
The current v20, v25 and v27 files have the reviewed 32,870-, 35,016- and 19,311-byte prefixes respectively, verified against the corresponding SHA-256 values.
The current 14,848-byte v22 matches the input hash in R1544, whose Euler binding agrees with the directly checked recursion.
R1522 records earlier text states.
No part of the proof needs the arithmetic lower bounds of v25 or the constant-one hypothesis of the full v27 theorem.
In particular the nonzero constant model here uses the direction calculation with zero variation, beyond the normalized constant-term case in R1547.

A Taylor polynomial always allows \(d=N\).
The estimate gives no general guarantee of \(d\le J\), no proof that a degree loss is necessary, and no construction of multipliers of small cost.
The Euler data determine the derivative difference and leave the common contribution from \(U/V\) unspecified.
This finding covers the fixed v64 proof only, with no conclusion on later versions or completion of the [common Lehmer contract](../../tasks/Yin_T_G0002_v1.md#contract) adopted by [G0001](../../tasks/Yin_T_G0001_v1.md#task-coordination).

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [v64 statement](../../claims/Yin_C_G0917_v64.md#statement) | All definitions, normalization, quantifiers and both absolute bounds (1), including their distinct model requirements. |
| [Finding](#finding) | [v64 separate heights](../../claims/Yin_C_G0917_v64.md#separate) | All integral triples in (2), variable radius, every order case, product inequality, (3) and proportional rows. |
| [Finding](#finding) | [v64 continuation](../../claims/Yin_C_G0917_v64.md#continuation) | (4)–(6), arbitrary initial orders within the stated bound, constant maps, dilation and both radii. |
| [Finding](#finding) | [v64 slabs](../../claims/Yin_C_G0917_v64.md#slabs) | (7)–(8), all scale and rectangle choices, model degrees, errors, exceptional sets, direction and boundary terms. |
| [Finding](#finding) | [v64 summation](../../claims/Yin_C_G0917_v64.md#sum) | Uniform degree and occupancy costs, absorption, endpoint cases, signs, recovery of (1) and limitations. |
| [Finding](#finding) | [v25 two sums](../../claims/Yin_C_G0917_v25.md#targets) | Proof of (19) at variable radius and its applicability to all three pairs under the integral triple hypotheses. |
| [Finding](#finding) | [v20 determinant](../../claims/Yin_C_G0917_v20.md#determinant) | (4)–(5) over the rationals, individual first coefficients, cost and minor hypotheses. |
| [Finding](#finding) | [v20 spherical area](../../claims/Yin_C_G0917_v20.md#ahlfors) | (6)–(7), metric, disk assumptions, counting coefficient, both triples and common atoms. |
| [Finding](#finding) | [v20 local choice](../../claims/Yin_C_G0917_v20.md#local) | (8)–(9), harmonic normalization, Green bound and two remaining determinant counts. |
| [Finding](#finding) | [v20 radial estimate](../../claims/Yin_C_G0917_v20.md#radial) | (10)–(12) in the two order cases with uniform additive costs. |
| [Finding](#finding) | [v20 center](../../claims/Yin_C_G0917_v20.md#center) | (13)–(14), pullback, dilation, atoms and central tail, including (13) for a general nonzero constant vector. |
| [Finding](#finding) | [v20 averaging](../../claims/Yin_C_G0917_v20.md#averaging) | (15)–(16), two disk weights and the coefficient on the distinct count. |
| [Finding](#finding) | [v20 deep disks](../../claims/Yin_C_G0917_v20.md#deep) | (17), denominator loss, angular exceptional cost and integrable exponential bound. |
| [Finding](#finding) | [v20 order split](../../claims/Yin_C_G0917_v20.md#orders) | High, infinite and low orders, (18), contraction and return of the monomials. |
| [Finding](#finding) | [v27 area](../../claims/Yin_C_G0917_v27.md#area) | Rectangles, disks, (6)–(7) for the sign-changed triple and the uniform derivative bound. |
| [Finding](#finding) | [v27 reflected logarithm](../../claims/Yin_C_G0917_v27.md#logarithm) | (8) after separating monomials, including boundary singularities and the derivative constant. |
| [Finding](#finding) | [v27 comparison](../../claims/Yin_C_G0917_v27.md#normalized) | (9)–(12), outer division, reversal, mean loss, discarded costs and relative estimate. |
| [Finding](#finding) | [v27 direction](../../claims/Yin_C_G0917_v27.md#direction) | (13)–(14), all pole radii, constant and zero models, variation, absorption and exposed sides. |
| [Finding](#finding) | [v27 summation](../../claims/Yin_C_G0917_v27.md#sum) | Dyadic summation in (15) and charging each occupied index across all intervals. |
| [Finding](#finding) | [v22 Euler expansion](../../claims/Yin_C_G0917_v22.md#euler) | Integral recursion, uniqueness and finite precision for the unit quotient. |
| [Finding](#finding) | [Disk potential](../../claims/Yin_C_G0345_v904.md#area) | Disk Green kernel, normalization and integrated logarithmic loss. |
| [Finding](#finding) | [Common denominator](../../claims/Yin_C_G0147_v199.md#separation) | Harmonic majorization including common boundary roots. |
| [Finding](#finding) | [Reflection](../../claims/Yin_C_G0147_v210.md#analytic) | Factorwise Poisson extension and differentiated quotient only. |
| [Finding](#finding) | [Individual factor](../../claims/Yin_C_G0917_v5.md#coefficient) | Reflected linear factor and its boundary modulus only. |
| [Finding](#finding) | [Circle factors](../../claims/Yin_C_G0147_v130.md#coordinates) | Square-integrable radial limit of the logarithm series. |
| [Finding](#finding) | [Cauchy kernels](../../claims/Yin_C_G0147_v201.md#transform) | Positive-real-part square-root estimate and reflection. |
| [Finding](#finding) | [Mahler convention](../literature/Den09/Yin_U001.md#mahler-measure) | Total logarithmic measure and probability normalization. |
| [Finding](#finding) | [Scalar Jensen](../literature/Hay59/Yin_U001.md#hay59-u001) | Centered formula, first coefficient after monomial removal and boundary roots. |
| [Finding](#finding) | [Poisson kernel](../literature/ABR01/readme.md#selected-poisson-attribution) | Reproduction and positivity for continuous harmonic data on a disk. |
