---
author: Yin
---

# One denominator prime and the integral tests in C917 v67

<a id="finding"></a>
## Independent whole-proof finding

At 2026-12-13T01:27 UTC I found [C917 v67](../../claims/Yin_C_G0917_v67.md#statement) valid at its stated scope and recommend acceptance of (1)–(9) with the limitations below.
For each sufficiently large even \(K\), (1) holds for every \(n\ge2\).
One choice of the approximating data for that \(K\) works for every sufficiently large \(n\), with an absolute bound in (2) and an absolute lower constant in (3), also after reciprocal completion.
The denominator conclusion concerns these constructions.
The integral results give necessary conditions for \(S=o(K)\) as \(K\to\infty\).
I found no unresolved mathematical premise at these uses.

Yin is the human record author.
I reviewed as a separate Codex agent outside development and repair, with the fixed assignment, applicable rules and mathematical materials, without proposer discussion, defense or a prior verdict on v67.
I checked the arguments for the candidate and the needed premises before consulting the earlier R findings.
The dependency files included their decision information.
Line references concern the complete working candidate, 344 lines and 22,204 bytes, SHA-256 `0A341D181F633E6B9F0DA7FFFCFBCCECA3A3C781B5CEE3FF1804283FD880C5E6`.
This is a mathematical review without proof-assistant verification, adoption or a Task decision.

### Targets and radii (lines 10–69)

I use natural logarithms and probability arclength, with product measure on the torus.
For a nonzero polynomial \(P=z^u(c+\cdots)\), the centered formula after removing the monomial gives
\[
 m_s(P)=\log|c|-us+\sum_{\alpha\ne0}(-\log|\alpha|-s)_+ ,
\]
where the sum counts its nonzero roots with multiplicity.
Circle zeros give integrable logarithms and zero weight.
This retains the actual scalar even for rational coefficients.
Only a zero sum in the integral test has its cost omitted.
For two nonzero entries the pointwise maximum identity gives
\[
 \int\big|\log|(A/B)(e^{-s}z)|\big|\,d\nu
 =2h_s(A,B)-m_s(A)-m_s(B).
\]
Common zeros affect a null set, and the circular log maximum mean decreases weakly as \(s\) increases by subharmonicity.

The quadratic has reciprocal parameters \(\lambda,\lambda^{-1}\), and all other specialized factors have zero measure.
Positive integer powers preserve Haar measure, so \(m(X)=0,\ m(Y)=\log\lambda\).
The off-circle poles survive since every zero of \(X\) is on the circle.
Through degree \(n-1\) the quotient is \(1-z\), giving \([z]\big(X-Y\big)=-1\), \(e_1=1\) and no further occupied index by division by the first Euler factor.
For \(r=N=n-1\) or \(r=j=\lfloor n/2\rfloor\) we have \(n/r\ge1>\log\lambda\).
Thus \(e^{-1/r}<\lambda^{-1/n}\), the first pole modulus, and both individual means vanish.
In the analytic logarithm the terms at \(n\) contribute \(-1/n,-K,-(K-3),+3\), with no contribution from \(1-z^{n+1}\).
Taking the real part halves the coefficient at the positive frequency.
The absolute integral dominates its modulus, so
\[
 h_{1/r}(X,Y)\ \ge\ \tfrac14(2K-6+1/n)e^{-n/r}.
\]
Here \(n/N\le2\) and \(n/j\le3\), including the odd endpoint \(n=3\).
For \(K\ge6\) the two lower constants can be taken as \(e^{-2}/4\) and \(e^{-3}/4\), respectively.

### Disk perturbation and stopping (lines 71–126)

The induction is on real polynomials with constant one.
At the start \(|2-z|\ge1\) on the disk.
The evenness in line 97 uses this inductive reality assumption through conjugation, since (4) alone would give no such symmetry for complex coefficients.
The kernel in line 101 has mass one, is real, even and nonnegative, and is bounded by \(4/(m|1-z|^2)\) away from one.
Splitting the convolution by uniform continuity proves uniform approximation, preserving reality and evenness.
For each current \(f\) the positive minimum of \(\eta\) allows \(\eta/2\le p\le3\eta/2\) on the circle.

The first three margins are at least \(8\eta\) and the last is at least \(16\eta\).
An increment of size \(2\eta\) changes the last modulus by at most \(4\eta\).
Strict slack and compactness give an outer annulus where \(|p|\) is still admissible, chosen before \(l\).
On its inner complementary disk of radius \(b<1\), for Laurent support in \([-t,t]\) the shifted polynomial has modulus at most \(b^{l-t}\sum |p_a|\).
Taking \(l-t>\deg f\) sufficiently large both absorbs the negative powers and preserves (4) throughout that disk.
The shift preserves the constant and adds disjoint frequencies.

Each continuing step increases the squared norm by more than \(K^{-4}\epsilon^2/256\), since \(p\ge\epsilon/16\) on the tested set.
Consequently fewer than \(256K^4 e^{2H+2B_0}\) steps suffice at fixed \(K\).
At termination, outside a set of mass at most \(K^{-4}\), a small first or second margin forces the corresponding extreme of \(|f|\) since \(\epsilon=e^{-K^8}\ll e^{-H}\).
A small third or fourth margin forces a sum below \(2\epsilon\) or \(3\epsilon\), respectively.
All three polynomials in the Jensen calculation are zero-free on the closed disk and have center values \(1,2,2\).
For each sum the positive log is at most \(H+\log3\), so the negative log integral is at most that large.
The total exceptional probability in (5) is bounded by
\[
 K^{-4}+2(H+\log3)/(B_0-\log3)=O(K^{-4}).
\]
This argument requires no degree bound uniform in \(K\).

### The switch and the angular intervals (lines 128–191)

On \(E\) the second multiplier is \(C\), giving \(CD(1+a)\) and \(fD+C\).
Off \(E\) it is \(D\), giving \(D(aC+D)\) and \(D(1+f)\).
The sign in \(1+a-(1-z)(1+f)=z\) gives \(|1+f|>1/4\) on \(E\), and \(|1+a|\ge1/2\) off \(E\), including equality.
Thus in every unfactored expression the ratio \((1+|x|)/|1+x|\) is at most \(1+2/|1+x|\le9\).
The outer \(D\) in the first column contributes another \(\log\lambda\) when present outside the unfactored expression.

For fixed \(z\), the four constant terms in \(w\) are \(f,1,1+a,1+f\).
Their moduli have a common positive lower bound for fixed \(K\), and the positive log parts are bounded above.
Jensen in \(w\) bounds all four negative integrals uniformly in \(z\) for this \(K\), justifying the iterated means.
It also makes each conditional mean excess over the corresponding baseline nonnegative.
The means of the multiplier logs are \(\log\lambda\) and \((1-\nu(E))\log\lambda\).
For either factored sum the excess has mean \(\log\lambda\) in \(w\).

On the circle \(|1-3w+w^2|=3-2\Re w\in[1,5]\).
The radial series for the log of a linear circle factor has real-part coefficients of modulus \(r^k/(2k)\) at frequencies \(\pm k\), \(k>0\).
Square summability gives the boundary \(L^2\) limit, identified off the singular point by the radial limit, uniformly in norm under rotation.
The triangle inequality gives both \(O(K)\) norms, and \(K\log2+\log5\) bounds the log maximum above.

For \(b=e^{-H/4}\) the omitted arc has probability \(2\arcsin(b/2)/\pi\le b/2\).
On the retained set \(|f|\ge e^{H/2}\) gives \(|a|\ge e^{H/4}\), and \(|f|\le e^{-H/2}\) gives \(|a|\le2e^{-H/2}\le e^{-H/4}\).
When \(x\) is large, dividing the triangle bound by \(|x|/2\) and factoring \(|P|\) costs at most \(2\log2+(\log|Q|-\log|P|-H/4)_+\) above \(\log|P|\).
When \(x\) is small, divide by \(1/2\) and factor \(|Q|\) instead.
The positive-part mean is at most \(4\|\log|Q|-\log|P|\|_2^2/H=O(K^{-2})\).
The omitted angles cost \(O(K^{-3})\) in the excess by the factor nine and the pointwise upper bound.
Both baselines are integrated on the full circle and have means \(\log2\).
This gives an absolute upper bound for the torus sum.

### Approximation in the required order (lines 193–228)

Fix \(K\) and finish the construction of \(f\).
For \(0<\delta\le1\) subtract the four regularized logarithms from fixed upper bounds and use monotone convergence as \(\delta\downarrow0\).
The finite limiting means allow one positive \(\delta\) with combined increase below one.
Keep it fixed.

The continuous ramps converge pointwise to the strict indicator, taking value zero on its boundary.
Even convolution and symmetric rounding with total absolute coefficient error tending to zero give uniformly bounded real even Laurent polynomials with the same pointwise limit.
The mesh \(3^{-l}\) can be taken as small as needed after the finite support is fixed at each step.
Round the finitely many nonconstant coefficients of \(f\) with total error tending to zero as well.
At fixed \(K,\delta\) all four regularized integrands for these approximations have a common finite upper bound and lower bound \(\log\delta\).
Dominated convergence gives the second unit of combined error with strict slack.
A further small constant adjustment in \(\mathbb Z[1/3]\) preserves that bound and excludes both identically constant choices \(0,1\) for \(\chi\).
Here \(p\) denotes the approximation to the final \(f\).

Now fix \(p,\chi\).
For Laurent support of \(\chi\) in \([-t,t]\), \(n>t\) makes \(\chi(C-D)\) after substitution a polynomial of positive order because \(w\mid C-D\).
The constants of \(U,V,W_1,W_2\) are \(1,1,2,2\).
The four regularized torus integrands are now continuous.
The product kernels approximate them uniformly since the mass outside each product neighborhood tends to zero.
Each fixed nonconstant character has specialized mean zero apart from at most one \(n\), by the equation \(u+nv=0\).
A finite approximation therefore gives combined error below one for **all** sufficiently large \(n\).
The actual circle logs are integrable by the nonzero constants and bounded above by the regularizations.
This adds at most three in total to the torus bound, while Jensen gives \(S\ge2\log2\).
There is no passage of a singular logarithm through specialization, no varying-degree uniformity and no joint limit in \(K,n,\delta\).

### Reversal and the common denominator (lines 230–277)

Write \(\iota T=T(1/z)\).
We have \(z^{D_i}\iota L_i=\epsilon_i L_i\) and the same for \(R_i\).
In row one the \(K\) copies of \(1-z^n\) have combined sign \(+1\), leaving the minus from \(1-z\).
On the right the sole minus is from \(1-z^{n+1}\) and the degree is \(n+1+(K-3)n+2n=Kn+1\).
Row two has sign \(+1\) and degree zero.
For \(l>2\max(\deg U,\deg V)+2n\) the reflected blocks start strictly above \(2n\), with top coefficients one.
The completed multipliers have reversal sign \(+1\) in the same degree \(l\).
The new row sum is \(W_i+\epsilon_i z^{l+D_i}\iota W_i\), still with constant two, and numerator and denominator of each row quotient have equal reversal factors.
Reality gives modulus at most twice the old modulus for each of the four polynomials on the circle, so the total increase is at most \(4\log2\).
No root location for either completion is needed.

After canceling \(D\) in \(f_1\) the errors from \(p_1=(1-z)p,\ p_2=p\) are
\[
 f_1-p_1=\frac{(1-z)p(1-\chi)(C-D)}{V},\qquad
 f_2-p_2=-\frac{p\chi(C-D)}{V}.
\]
Indeed \([w]D=K-6-z\), so \([w]\big(C-D\big)=-2K+6+z\) and the specialized difference has exact order \(n\).
Take \(t\) to be the largest absolute frequency of \(\chi\).
By symmetry and exclusion of \(0,1\), both \(\chi\) and \(1-\chi\) have order \(-t\), also for \(t=0\).
Thus the two errors have the same finite order \(n-t\).
Changing the multipliers above \(2n\) preserves these orders because the row denominators are units at zero.

For every clearing integer \(q>0\), set \(A_i=qUL_i,\ B_i=qVR_i,\ (P_i,Q_i)=(qp_i,q)\) using either version of the multipliers.
All three actual coordinates are integral.
The model is coprime over \(\mathbb C\), both constant vectors equal \((q,q)\), and \(A_iQ_i-B_iP_i=B_iQ_i(f_i-p_i)\) has order \(n-t\).
For \(n\ge2t\) this reaches \(j=\lfloor n/2\rfloor\).
Both model degrees are at most \(1+\deg p\), fixed before \(n\), so eventually \(j\ge c_1(2+\deg p)^2\log(2+j)\).
This meets the hypothesis of [v65 (2)](../../claims/Yin_C_G0917_v65.md#statement) with a threshold independent of the row cost and of \(q\).
The estimate bounds the height by an absolute multiple of the row cost parameter.
Requiring v65 (3) here for every \(q\) would be unjustified.

The sum of the two v65 cost parameters is
\[
 2+M+2m(U)+2m(V)+m(W_1)+m(W_2)+6\log q
 \le 2+M+2S+6\log q .
\]
The product of row maxima dominates both cross-products, so at \(s=1/j\)
\[
 h_s(X,Y)+2\log q\le h_s(X,Y)+m_s(q^2UV)
 \le h_s(A_1,B_1)+h_s(A_2,B_2)\ll1+M+S+\log q .
\]
The first inequality uses the constant \(q^2\).
The lower bound at \(j\) and the absolute bounds on \(M,S\) give (3) for large \(K\).
The least common denominator is a power of three since all coefficients lie in \(\mathbb Z[1/3]\).
The four costs in (2) increase by exactly \(4\log q\) on clearing, distinct from the six entry costs in the height estimates.

### Integral multipliers (lines 279–344)

For \(C=A+B\), expansion gives \(A\iota C-C\iota A=C\iota B-B\iota C=D_*\).
A nonzero \(D_*\) excludes \(C=0\).
On the circle each determinant is bounded by twice the product of its two coordinate moduli.
Taking the smallest bound gives
\[
 |D_*|\max(|A|,|B|,|C|)\le2|ABC|.
\]
A monomial shift preserves its boundary measure and gives a nonzero integral polynomial, so \(m(D_*)\ge0\).
Integration proves (8).
Vanishing of the determinant is equivalent to inversion invariance of \(A/B\).
Since \(f_1/f_2=X/Y\) is invariant, the two invariance conditions are equivalent.
A zero sum already gives the invariant quotient \(-1\).
In the other case (8) twice gives
\[
 h_{1/N}(X,Y)\le h_0(X,Y)+m(UV)\le
 h_0(UL_1,VR_1)+h_0(UL_2,VR_2)\le M+2S+2\log2 .
\]
This forces eventual invariance of the quotients for sublinear cost, without implying separate reciprocity of arbitrary multipliers.

For (9), [v25 after (19)](../../claims/Yin_C_G0917_v25.md#targets) applies at \(N=n-1\) for \(g=1\), with no small-measure or divisibility hypothesis.
Its spacing term is at most \(\log n\), absorbed if \(S\ge\log n\).
Otherwise remove the common monomial, preserving costs and quotients.
Use \(p_2=p_1/(1-z)\) when row one is given and \(p_1=(1-z)p_2\) when row two is given.
Relative agreement transfers because \((X/Y)/(1-z)\in1+z^n\mathbb C[[z]]\).
The degrees after reduction are at most \(d+1\).

Write \(A_i=UL_i,\ B_i=VR_i\) now and \(p_i=P_i/Q_i\) in coprime form.
Both pairs have minimum coordinate order zero.
Equality of quotient orders fixes both coordinate orders, and \(k=\operatorname{ord}_0(UV)=|\operatorname{ord}_0 p|\le d\).
If one constant vanishes, the same one vanishes in the model.
Otherwise the constant ratios agree.
This permits the unique scaling to equal constant vectors, including a pole at zero.
Since \(\operatorname{ord}_0(B_iP_i)=k\), every nonzero \(B_iP_i(f_i/p_i-1)\) has order at least \(n+k\).

For \(c\ge\max(1,4c_2)\) in (9) we have \(d\le n-1\), and the row parameter \(K_i\le1+M+S\) satisfies \(K_i+\log(2+\deg p_i)\le4\log(2+n)\).
Thus v65 (3) holds with \(j=n\) for each nonexact row.
It gives integrality in the indicated scaling and both heights at \(1/n\) bounded by \(O(1+S)\).
Since \(1/N>1/n\), neither height increases, and each pair's two radial means at \(1/N\) sum to at least \(-k/N\ge-1\) by integrality of the initial coefficients.
The maximum identity and the triangle inequality now bound the absolute log integral of \(f_i/p_i\) by \(O(1+S)\).
An exact row contributes zero directly, with no determinant estimate.
Taking the ratio of \(f_1/p_1\) and \(f_2/p_2\) gives \((X/Y)/(1-z)\).
The remaining linear factor contributes at most \(2\log2\) in absolute integral since its mean is zero and its positive log is at most \(\log2\).
The radial lower bound proves (9).

At \(T=1,\ M=\log\lambda\) any finite term depending only on \(T,M\) stays fixed.
Even its product with \(\log(2+S)\) is \(o(K)\) when \(S=o(K)\).
This excludes the indicated bound with archimedean costs alone for rational multipliers.
For integral multipliers the invariant case without the specified agreement remains open here.
A constant-one integral \(b\)-th root would have linear coefficient \(-1/b\), forcing \(b=1\).
Thus the fixed positive measure example does not address growing compatible powers on shrinking inputs or decide [G0001](../../tasks/Yin_T_G0001_v1.md#task-coordination) under the [common contract](../../tasks/Yin_T_G0002_v1.md#contract).

### Dependency checks and the common interval

I checked [v64 (2)–(3)](../../claims/Yin_C_G0917_v64.md#separate) for integral triples, including a zero coordinate, and the variable-radius upper bound in v25.
For determinant order \(J>0\), normalizing by a column nonzero in both rows at zero makes the other columns agree through \(J-1\).
A coordinate of order at least \(J/2\) therefore gives that case in both rows.
The third value for the chosen pair is \(-1\) for columns \(12\) and \(1\) for \(13,23\), with no determinant count needed.
An identically zero member leaves a single measure.
When all entries have order below \(J/2\), the two rows have equal orders column by column and at most one column order is positive.
Removing the two orders from each cross pair gives equal nonzero integer constants and difference order greater than \(J/2\).

In [v20 (6)–(12)](../../claims/Yin_C_G0917_v20.md#ahlfors) the two row norms after harmonic division are simultaneously bounded below by \(\exp[-O(1+n_0(64E))]\) at a point of the inner quarter disk, by the integrated Green kernel bound.
Two entries per row reach half the maximum, so a cross pair with distinct indices has the required lower bound there.
The Jensen weight at least \(\log(8/5)\) bounds its area without a determinant count.
Each of the two remaining maps contributes at most one copy of the count of distinct determinant zeros in addition to the row zeros and the disk constant.
In the radial integration the power substitution with divided depth preserves \(Js\) and the weights summed over lifts.
The center weights (15)–(16) have ratio tending to one for the determinant comparison.
The deep exceptional fraction at depth \(v\) is at most \(\min(1,16W(s)/(Jv))\) for the sum \(W\) of normalized pair means.
This costs \(O_\eta(1+\log(2+W(s)))\) against \(dv/v\) from \(16/J\), while the good disks give integrable decay with exponent \(9/32-\eta>1/4\) before squaring.
Averaging (18) over the three pairs divides the determinant contribution by three.
Its coefficient tends to \(2/3\), so it can be made below \(3/4\) before absorbing \(W(s)/8\).
The resulting contraction below \(6/7\) kills the finite boundary remainder for each fixed input.
Summing the additive terms including the depth increments \(i\log2\) gives a uniform constant for \(0<s\le1/J\).

Two cross maxima are at least half the determinant modulus and the remaining one can be chosen to be at least half the product of row maxima.
At \(s=1/\max(H,J)\) the extra cost is at most \(\log8+2\) by \(m_s(D)\ge-1\).
This gives v64 (2) by monotonicity and (3) by comparison to the constant row, using proportionality if that determinant vanishes.
The nonzero initial coefficients of individual entries must also be integral here.
For v25 the common monomial is removed first and \(m_s(UV)\ge-ks\ge-1\) at \(s=1/\max(N,g+k)\).
No derivative continuation or interval summation from v64 is required.

For [v65](../../claims/Yin_C_G0917_v65.md#statement) let \(d\) denote the actual model degree and \(E\) its row cost parameter plus \(\log(2+d)\).
Degree zero uses the constant comparison, allowing one zero constant.
For \(d>0\), (3) permits \(j>4d\).
Division by a model coordinate nonzero at zero gives the common unit germ in (5).
On the disk of radius \(r_0=e^{-1/(4d)}\), the common analytic denominator majorizes both entries by linear-factor reflection, including boundary roots by the radial log limit.
The center log is \(O(E)\) by v64 (3).
After triangular division, the shifted coefficient columns have norm at most one by orthogonality on increasing radii.
The inverse scaling costs at most \(\exp(m(m-1)/(8d))\) for \(m\le2d+1\), proving the \(e^{O(dE)}\) minor bound.

A kernel vector of the first square matrix would give a relation of degree below \(2d\) divisible by \(z^{2d}\) after canceling the unit.
Coprimality excludes a nonzero relation with both multipliers of degree below \(d\).
The two unshifted deletions in the enlarged matrix give the opposite constants times \(\pm\Delta\), so the signed minors give \(\pm\Delta(Q,-P)\).
The last adjugate column deletes the last row, preserving the initial rows for the minor bound and giving (7) since the germ has constant one.
The congruences (9) retain \(m_*=j-2d+1\) coefficients.
For a denominator prime, the rescaled model entry starts modulo that prime at some order at most \(d\).
Each successive division of the forced divisible prefix loses at most \(d\) coefficients.
With \(e=v_p(\Delta)\le C_3dE/\log2\), choosing \(c_2\) large gives \(m_*-(e+1)d>0\).
The surviving constant of \(H^\#\) would satisfy \(p^{e+1}\mid\Delta\), contradicting \(v_p(\Delta)=e\).
This proves integrality in the original normalization.

In [v65 (10)](../../claims/Yin_C_G0917_v65.md#circle), removing the finite disk factors subtracts \(\sum u_\gamma\) from the central negative log, bounded above by \(H_0+\log2+1/4\).
The positive harmonic estimate costs at most \(1+2/v\le3d\), and the monomial costs at most two.
The worst angular loss of a source of depth \(u\) occurs at equal angles.
Factoring the radial difference and using the decrease of \((1-e^{-x})/x\) bounds it by
\[
 \min(u,v)+\log(1+2\min(u,v)/|u-v|).
\]
Average with probability \(d\,dv\) on \([1/d,2/d]\).
For \(du<1/2\) the bound is at most \(u+4du\), and for \(du>4\) it is at most \(2/d+8/(du)\le4\).
For \(x=du\in[1/2,4]\) and \(y=dv\in[1,2]\) use \(2+\log5+\log^+(1/|x-y|)\).
The singular term integrates to at most \(2\int_0^1-\log t\,dt=2\), giving a mean less than \(6\le12du\).
Thus the mean loss is at most \(12du\) in all cases.
Sum before choosing \(v\), using \(\sum u_\gamma\le m(F)\) for each actual entry.
One radius works for every angle of all three entries.

Division by the monomial of order \(2d-1\) costs less than \(e^{1/2}\) in the scaled supremum.
The error exponent \(C_7dE-m_*v\) is at most \(-C_5dE-\log2\) for a sufficiently large absolute \(c_2\), since \(v\ge1/d\).
The common polynomial factor has constant one, and returning to the boundary costs at most \(d(1/(4d)+v)\le9/4\) per model entry.
Now v64 (2) applies to integral triples at \(H=j\) no larger than their actual determinant order.
If the row cost parameter exceeds \(\log(2+j)\), v64 (3) already gives the actual height in v65 (2).
Otherwise \(c_1\ge\max(1,2c_2)\) suffices to reach (3) from (2)'s hypothesis.
These are the two branches needed for uniformity in \(q\).

### Applicability of earlier findings

The [v64 decision](../../claims/Yin_C_G0917_v64.md#decision-individual-row-heights) and [v65 decision](../../claims/Yin_C_G0917_v65.md#decision-long-rational-agreement) both select proved results.
The condition left pending in [R1594](Yin_R_G1594_v1.md#finding) is satisfied at the integral scope of [R1593](Yin_R_G1593_v1.md#finding).
The first 13,704 bytes of v65 match R1594.
The current 16,005-byte v64 proof differs from the 15,839-byte input in those reviews at the clarification of lines 76–77.
I reproduced the earlier digest on a byte string formed by replacing only those lines with the earlier sentence about the triple relations, nonzero constant vectors and determinant coefficient.
I checked the clarified text directly.
The stated integral hypothesis is unchanged and supplies the individual coefficient bounds flagged in R1593.
No estimate for triples with rational entries is inferred from an integral determinant alone.

The v20 and v25 proof prefixes of 32,870 and 35,016 bytes match [R1514](Yin_R_G1514_v1.md#finding) and [R1544](Yin_R_G1544_v1.md#finding), respectively.
I compared their checks of the disk estimates, the two order cases and the arbitrary upper endpoint.
I also compared the Euler recursion, linear logarithm and common majorant with [R1522](Yin_R_G1522_v1.md#finding), [R1383](Yin_R_G1383_v1.md#finding) and [R1473](Yin_R_G1473_v1.md#finding) at those steps only.
The present v22 matches the v22 digest in R1544.
The [v66 normalization](../../claims/Yin_C_G0917_v66.md#models) is local algebra rechecked above.
In v67 the quotient \(1-z\) already gives the needed interval of agreement through \(n-1\).
The empty-interval construction, shrinking-measure hypotheses and final result of v66 play no role.
The references to [v23](../../claims/Yin_C_G0917_v23.md#statement), [v31](../../claims/Yin_C_G0917_v31.md#completion), [C345 v359](../../claims/Yin_C_G0345_v359.md#grid) and [v22 powers](../../claims/Yin_C_G0917_v22.md#power) are comparisons.
There is no reverse dependence on v67.

### Source completeness and limits

I checked [AF19, §5.1, p. 328, (5.1) and the preceding approximation](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/C79DA5B2F3A0AED43E5F6F039EBA1E41/S1446788718000125a.pdf/new_complex_analytic_methods_in_the_theory_of_minimal_surfaces_a_survey.pdf#page=42) in the published edition.
The Laurent coefficients in the boundary variable and high power substituted in the disk variable give the method with \(G(z,w)=p(z)w\).
The avoidance conditions, reality, disjoint supports and quantitative stopping argument are local.
No minimal-surface theorem enters.
For classical attribution I checked the probability convention and Fejér convolution in [Tao09, Exercises 25–26](../../literature/pdf/Tao09/fourier-transform-20090406.html) and the product kernel in [Tao10, proof of Proposition 9](../../literature/pdf/Tao10/equidistribution-20100328.html).
The geometric sum gives exactly the squared sine quotient there.
The uniform approximation and character argument are proved directly, without a quantitative equidistribution estimate or a theorem on convergence of singular Mahler integrals.

I accept the [Den09 convention](../literature/Den09/Yin_U001.md#mahler-measure), [Hay59, Part I, §1.2, (1.2), pp. 1–4](../literature/Hay59/Yin_U001.md#hay59-u001) and [ABR01, pp. 12–15](../literature/ABR01/readme.md#selected-poisson-attribution) at the recorded scopes.
The centered corollary avoids the defective general display in the electronic Hay59.
Poisson reproduction for harmonic data on smaller closed disks gives the positive harmonic bound by passage to the limit.
For v20 I used the original inspections in R1514 and [R1543](Yin_R_G1543_v1.md#finding) of Ahl35, §21 (B₁), p. 181 and §26, pp. 188–189, with Zha23 v1, Theorem A and LCZ23 v2, Theorem 1.3 for the disk formulation.
The nonconstant maps extend meromorphically past closed disks, are open and orientation preserving with branching, and have finite fibers and finite spherical boundary length.
Area and length count multiplicity, the interior preimages count once, and changing sphere diameter preserves the area ratio.
The two triples differ by a sign isometry.
For \(S(r)\le n+bL(r)\), the bound \(L(r)^2\le8\pi^2 r S'(r)\) and integration of \(S'/(S-n)^2\) when \(S>n\) retain coefficient one on \(n\), with additive error \(8\pi^2b^2/\log(1+\eta)\).
For the Green potential I used CE11, arXiv:math/0607743v2, §3, Theorems 3.1–3.2, pp. 4–5 at the \(2dd^c=\Delta/(2\pi)\) normalization checked in v20 and R1514.
I accept these inputs at statement and application depth using that evidence, without a new audit of the source proofs.
The column volume and finite prime argument in v65 are given locally, with the Hadamard and BR10 attribution limits in R1594.
I found no outstanding source issue affecting this result.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [v67 statement](../../claims/Yin_C_G0917_v67.md#statement) | Lines 10–52, all parameters, (1)–(3), both choices of multipliers, integral consequences and scope of the obstruction. |
| [Finding](#finding) | [v67 height](../../claims/Yin_C_G0917_v67.md#height) | Lines 57–69, poles, Euler sign, measure, Fourier normalization and both radial lower bounds. |
| [Finding](#finding) | [v67 perturbation](../../claims/Yin_C_G0917_v67.md#perturbation) | Lines 74–126, method, all four margins, support, finite iteration, Jensen and (4)–(5). |
| [Finding](#finding) | [v67 switch](../../claims/Yin_C_G0917_v67.md#switch) | Lines 131–191, (6), both angular regions, baseline signs, integrability and absolute mean bounds. |
| [Finding](#finding) | [v67 specialization](../../claims/Yin_C_G0917_v67.md#specialization) | Lines 196–228, regularization, both approximations, (7), character averages and order of all limits. |
| [Finding](#finding) | [v67 reciprocal completion](../../claims/Yin_C_G0917_v67.md#completion) | Lines 233–249, both signs and degrees, persistence of constants, quotient invariance and cost. |
| [Finding](#finding) | [v67 denominators](../../claims/Yin_C_G0917_v67.md#denominators) | Lines 254–277, exact discrepancies, every clearing integer, both versions, v65 (2), heights and cleared costs. |
| [Finding](#finding) | [v67 inversion](../../claims/Yin_C_G0917_v67.md#inversion) | Lines 282–299, general (8), Laurent determinant, zero sums and both integral quotients. |
| [Finding](#finding) | [v67 models](../../claims/Yin_C_G0917_v67.md#models) | Lines 304–333, (9), both cost ranges and orientations, exact rows, degree, orders, v65 (3)–(4) and return to the radial bound. |
| [Finding](#finding) | [v67 limits](../../claims/Yin_C_G0917_v67.md#limits) | Lines 338–344, fixed function, possible logarithmic loss, integral test and exclusion of growing root order. |
| [Finding](#finding) | [v64 conventions](../../claims/Yin_C_G0917_v64.md#statement) | Means, zero cost, common monomial, integral row data, Euler occupation and degree. |
| [Finding](#finding) | [v64 individual heights](../../claims/Yin_C_G0917_v64.md#separate) | (2)–(3) for integral triples, including the clarified entry hypothesis, variable radius and proportional case. |
| [Finding](#finding) | [v65 row theorem](../../claims/Yin_C_G0917_v65.md#statement) | (1)–(4), separate thresholds, constant models, determinant orders and scaling. |
| [Finding](#finding) | [v65 normalization](../../claims/Yin_C_G0917_v65.md#normalization) | Common germ and analytic division with a nonzero constant vector. |
| [Finding](#finding) | [v65 minors](../../claims/Yin_C_G0917_v65.md#minors) | (6)–(8), scaled columns, rank, cofactor bounds and rationality. |
| [Finding](#finding) | [v65 integrality](../../claims/Yin_C_G0917_v65.md#integrality) | (9) there, finite prime reduction and surviving prefix. |
| [Finding](#finding) | [v65 interval](../../claims/Yin_C_G0917_v65.md#circle) | (10), center signs, normalized interval average, endpoint ranges and simultaneous choice. |
| [Finding](#finding) | [v65 transfer](../../claims/Yin_C_G0917_v65.md#transfer) | Error exponent, three costs, v64 invocation and exact equality limitation. |
| [Finding](#finding) | [v25 two sums](../../claims/Yin_C_G0917_v25.md#targets) | (19) and its radial upper consequence at arbitrary endpoints, both order cases and zero forms. |
| [Finding](#finding) | [v20 comparison](../../claims/Yin_C_G0917_v20.md#determinant) | Integral triples over the rationals, first coefficients, signs and (4)–(5). |
| [Finding](#finding) | [v20 disk inequality](../../claims/Yin_C_G0917_v20.md#ahlfors) | (6)–(7), metric, disk hypotheses, common atoms and counting coefficient. |
| [Finding](#finding) | [v20 local estimate](../../claims/Yin_C_G0917_v20.md#local) | (8)–(9), Green potential, distinct columns and two determinant counts. |
| [Finding](#finding) | [v20 radial estimates](../../claims/Yin_C_G0917_v20.md#radial) | (10)–(12) for the high entry and the three cross pairs. |
| [Finding](#finding) | [v20 center](../../claims/Yin_C_G0917_v20.md#center) | Weights, dilation and central tail. |
| [Finding](#finding) | [v20 disk averages](../../claims/Yin_C_G0917_v20.md#averaging) | (15)–(16) and the limiting coefficient. |
| [Finding](#finding) | [v20 deep disks](../../claims/Yin_C_G0917_v20.md#deep) | Denominator loss, angular integral and decay. |
| [Finding](#finding) | [v20 order split](../../claims/Yin_C_G0917_v20.md#orders) | High, infinite and low orders, (18) and the uniform contraction. |
| [Finding](#finding) | [v22 Euler recursion](../../claims/Yin_C_G0917_v22.md#euler) | Initial integral factors, signs and uniqueness through finite order. |
| [Finding](#finding) | [v22 power comparison](../../claims/Yin_C_G0917_v22.md#power) | First coefficient of a constant-one integral power only. |
| [Finding](#finding) | [v66 local normalization](../../claims/Yin_C_G0917_v66.md#models) | Coprime pairs, matching constant vectors and determinant orders at a common zero or pole of the quotients, checked directly in v67. |
| [Finding](#finding) | [Circle logarithm](../../claims/Yin_C_G0147_v130.md#coordinates) | Fourier coefficients, square norm and radial limit only. |
| [Finding](#finding) | [Analytic denominator](../../claims/Yin_C_G0147_v199.md#separation) | Harmonic majorization on scaled disks and boundary zeros. |
| [Finding](#finding) | [Mahler convention](../literature/Den09/Yin_U001.md#mahler-measure) | Total archimedean logarithm with probability measure. |
| [Finding](#finding) | [Jensen](../literature/Hay59/Yin_U001.md#hay59-u001) | Centered formula, first coefficients and circle roots. |
| [Finding](#finding) | [Poisson formula](../literature/ABR01/readme.md#selected-poisson-attribution) | Disk kernel, reproduction and positive harmonic estimate. |
