---
author: Yin
---

# Independent whole-proof review of the one-prime examples and the truncation test

## Finding

**I recommend acceptance of [C0917 v93](../../claims/Yin_C_G0917_v93.md#statement) for (1)–(4), the auxiliary estimates through (15), and the sufficiency implication in (16).**
I found no mathematical gap or unresolved necessary premise at this scope.
The inputs \(P\) producing (15) have one denominator prime and \(b\mu\to0\).
The assertion that witnesses satisfying (16) exist along a subsequence of every genuine shrinking family remains open.
This finding makes no adoption or Task decision.

At 2026-12-13T04:40 UTC I completed the review as a separate Codex reviewer for Yin, the human record author.
I had no part in development or repair and received the fixed input and scope without proposer discussion or defense.
I read the statement, argument and necessary mathematical passages and formed my findings before consulting the earlier project review findings identified below.
I inspected the entire working candidate, lines 1–608, 38,873 bytes, SHA-256 `9A4893BBC6335B5D61314970F5E3D89EE34592538147605222B782265226CB94`.
The review is by mathematical reasoning, without proof-assistant verification.

### Normalizations and the reference configuration (lines 17–139)

For \(C(0)=1\) the total logarithmic measure is \(\sum_\gamma\log^+|\gamma|\) in the indicated linear factors, including multiplicities.
For \(|\gamma|>1\), squaring on the circle gives \(|1-\gamma z|^2=|\gamma|^2|1-z/\bar\gamma|^2\).
Consequently reflection is multiplicative, including its positive scalar, and cancels common factors.
Each reflected linear factor admits a holomorphic logarithm on the open disk that vanishes at zero.
These logarithms and the real scalar logarithm specify \(O\) uniquely, with \(O(0)=e^{(m(X)-m(Y))/b}=e^\mu\) on the full powered lists.
The logarithmic singularities at the finite circle divisor are integrable.
Only the constant-one germ of \(G\) is used, so no continuation across its possible interior branch points is required.
The affine minimum exists because its squared objective has matrix \(I+T_m(f)^*T_m(f)\ge I\).

The ceiling gives \(b^5\le n+1<5b^5\), so \((1-b^{-5})b^4\le\lambda=n/b<5b^4\).
The permutation of the \(K\)-th roots of unity by each of \(b,2b\) transports every full fiber to the fiber over the corresponding powered value.
At the reference point the double factors cancel, all bases have modulus one and the two normalized germs are \(H(z^K)\).
The identity
\[
 \delta=4\sin(3\phi/2)\sin(\phi/2)=3\phi^2+O(\phi^4)
\]
gives \(0<\delta\le3b^{-7}\) for large \(b\), and the coefficient at \(K\) is \(\lambda\delta\asymp b^{-3}\).

On \(I\) the value \(Q_a(e^{ix})=e^{ix}(c_a-c_x)\) gives the claimed sign and ratio, since subtracting \(c_x\) from both positive terms increases the larger-to-smaller ratio and \(c_{2\phi}/c_\phi=4-c_\phi>3\).
The \(K\) arcs each have length \(\phi/(4K)\).
For fixed \(b,K\), compactness gives positive minima for both moduli and a strict margin for \(|X_*|-2^n|Y_*|\) on their union.
Thus the same set gives the lower bound
\[
 t\ge\frac{\lambda\phi\log2}{8\pi}
   \ge (1-b^{-5})\,\frac{\log2}{8\pi}\,b^{1/2}
\]
after sufficiently close approximation.
The neighborhood may be very small and no integral is passed through a collision.

### Truncation and both section estimates (lines 141–252)

The binomial recursion determines the normalized series even when \(\lambda\) is integral.
The substituted variable starts in degree one.
At order \(1\le j<m\), replacing the phases by one in the two inverse powers gives the coefficient majorant \((1-y)^{-2j}\).
Summing through degree \(m-1-j\) bounds the operator norm by \(\binom{m+j-1}{2j}\) because each shift is contractive.
This includes the single term at \(j=m-1\).
The factorial bound gives (5) with \(em/j\) and the binomial bound with \(e\max(\lambda,j)/j\), also for \(j>\lambda\).

For a section in \(y\) of length \(l\le32(n+1)<160b^5\), the omitted base in line 173 decreases across both ranges \(j\le\lambda\) and \(j\ge\lambda\).
Since \(b^{5/2}\le J\le2b^{5/2}<\lambda\) eventually, a common bound for this base is
\[
 B_b=3\cdot160^2\cdot5e^3 b^{-1/2}.
\]
Thus (6) costs at most \(E_b=B_b^{J+1}/(1-B_b)\) once \(B_b<1\), with zero actual tail for \(l\le J+1\).
In \(z\), the nonempty residue classes modulo \(K\) have lengths at most \(\lceil m/K\rceil\le32(n+1)\), even at the last position of \(m=N\).
Their orthogonal sum takes the maximum of these bounds, without a factor \(K\).

For \(1\le j\le J\), the bound \(\binom Jj\ge(J/j)^j\) gives the majorant for \(R_J\) with \(w=e\lambda\delta/J\), and the constant terms agree.
There is exactly one \(s\in(0,1)\) since \(s+s^{-1}-2\) decreases from infinity to zero.
The two squared distances after damping are \(s(u_\pm^2+w)\).
As \(u_+u_-=|Q_\phi|\), the excess of \((1+w/u_+^2)(1+w/u_-^2)\) over \((1+w/(u_+u_-))^2\) is \(w(1/u_+-1/u_-)^2\).
This gives (7) for both products, including the two circle points by cancellation to order at most \(J\).
The remaining denominator has its roots at modulus \(s^{-1}>1\).
Writing \(a_b=-J\log s\), we have
\[
 0\le a_b\le2\sqrt{eJ\lambda\delta}\le2\sqrt{30e}\,b^{-1/4}
\]
eventually, by \(1-s=\sqrt{sw}\).
The multiplier has mean log modulus zero, counting its circle zeros with weight zero in Jensen's formula.
Subtracting this mean from the mean of \(\log\max(|C|,|CR_J|)\) gives (8) with upper bound \(a_b\).

Put \(D_m=T_m(\widetilde C)\) and \(D_{m,f}=T_m(\widetilde C f)\).
Orthogonality on the circle followed by truncation, (6) and compression of (10) give simultaneously for \(f=G,O\)
\[
 \|D_m\|\le e^{a_b},\qquad
 \|D_{m,f}\|\le e^{a_b}(1+E_b+b^{-1}).
\]
The two error terms come from multiplying the truncation and perturbation errors by \(D_m\).
The first column of \(D_m\) has constant one and multiplication by \(f\) modulo \(z^m\) takes it to the first column of \(D_{m,f}\).
Thus for all \(1\le m\le N\), including \(m=1\),
\[
 \sqrt2\le\sqrt{1+|f(0)|^2}\le\rho_m(f)
 \le e^{a_b}\sqrt{1+(1+E_b+b^{-1})^2}.
\]
The product of the largest \(j\) singular values is the exterior norm at order \(j\).
Maximization including order zero gives \(\Lambda\) after taking logs, hence subadditivity for products, also for rectangular maps by singular bases.
Since \(\det D_m=1\), the reciprocal singular values give \(\Lambda(D_m^{-1})=\Lambda(D_m)\).
Using \(T_m(f)=D_m^{-1}D_{m,f}\) yields
\[
 m^{-1}\Lambda(T_m(f))\le 2a_b+\log(1+E_b+b^{-1}).
\]
Both bounds tend to the claimed limits independently of \(K,m\).
They require no uniform bound on the unmultiplied operator norm of either germ.
The lengths \(\lceil4D/b\rceil\) and \(8D\) are in this range.

### Trace splitting, congruences and irreducibility (lines 254–382)

The recursion for \(C_j\) gives the trace identity and monicity for \(j\ge1\).
Each of the \(K\) monotone intervals supplies exactly one interior preimage of \(2\cos\theta_i\) with nonzero derivative.
Distinct targets give \(Kn\) simple roots of \(U\).
For odd \(K\) the \((K-1)/2\) interior maxima at value two are quadratic, and the remaining degree of \(C_K-2\) is the simple endpoint \(2\).
This gives \((x-2)R\), with \(R(2)>0\) and \(U\) positive at every zero of \(C_K-2\).

At \(2\) the perturbation has sign given by \(U(2)-cR(2)<0\), while a fixed nearby right endpoint is positive for small \(\eta\).
At each double root \(x_j\) it gives \(\eta^2 U(x_j)>0\) between two negative flanks.
The simple roots of \(U\) have opposite flanking signs at \(\eta=0\) because \(C_K-2\) is nonzero there.
After the angles are fixed, finitely many disjoint sign intervals can be used simultaneously.
They force \(1+(K-1)+Kn=D\) simple roots and leave no endpoint root.
Shrinking the exterior interval gives convergence of its root to two.
The product part lifts in \(z^K\) alone, and the other term starts at \(D-K+1=Kn+1>2bK\).
Also \(2bK<D\), uniformly for large \(b\).
Thus the zero restrictions (11) lie strictly below the middle.

Reciprocity gives \(F_1=P\).
In \(-\partial P=P\sum_{j\ge1}\tau_j z^j\), condition (11) gives \(\tau_j=0\) for \(K\nmid j\) through \(2bK\) by induction.
The sign in \(l_i=(\tau_{bi}-\tau_{2bi})/b\) follows from the numerator \(F_{2b}\).
Coprimality with \(K\) gives \(l_i=g_i=0\) for \(0<i<K\), then \(Kg_K=l_K\).
The term \(-2bKp_{2bK}\) occurs only in \(\tau_{2bK}\), giving slope \(+2\) in (12).
The remainder in (12) is an integral polynomial in the preceding coefficients divided by \(bK\).
Every prime in \((N,2N]\) exceeds \(bK\) and is prime to \(2,3,5\).

Formula (13) has diagonal one through \(D\) in both directions and preserves the common denominator.
Because \(D=5^{l+\lceil5\log_5 b\rceil}\), the leading trace monomial contributes only the two endpoints modulo five.
All coefficients frozen by (11) meet the zero residue condition.
At the free position \(2bK\), after rounding the earlier coefficients we can prescribe one residue of \(p_{2bK}\) at each indicated prime by inverting two.
On the integer numerator \(3^fp_{2bK}\) these classes coexist with zero modulo five and one modulo three.
The middle coefficient is separately free to set \(s_D\equiv5\bmod25\), which also makes \(p_D\) zero modulo five.
The moduli for each position are coprime.
Adding multiples of the product already imposed traverses every class at the next modulus, so irrespective of the earlier choices the mesh is at most
\[
  75\left(\prod_{N<p\le2N}p\right)3^{-f}.
\]
This bound tends to zero at fixed \(b,K\).
Copying the coefficients to their reciprocal positions fixes the upper half without disturbing any of these choices.

The numerator at \(2bK\) gives exact denominator \(3^f\) and content one for \(3^fP\), since its leading coefficient is \(3^f\).
It also forces content one for \(3^f S\) by the integral lift.
The latter has leading coefficient prime to five, all lower coefficients divisible by five and constant coefficient of valuation one at five.
Thus the primitive nonmonic Eisenstein hypotheses hold.
In an integral factorization the positive degrees would survive reduction and the two monomial reductions would force constant term divisible by \(25\).
The sign tests persist under sufficiently accurate rounding by triangular continuity.

All trace roots are conjugate, so a real embedding taking any one to an interior root makes \(x^2-4\) negative.
The inverse quadratic is irreducible over \(\mathbb Q(x)\) and the lift has degree \(2D\) since it recovers \(x\).
Distinct traces have disjoint lifts, and neither ramification value occurs.
The sole exterior root is positive and its fiber under every positive power is a singleton by modulus.
Galois transitivity carries the fiber bijectively to every other fiber, separately for each exponent on the same polynomial.
This proves degree preservation for every positive power.
In particular \(X,Y\) are irreducible with simple reciprocal lists, monic of degree \(2D\) with measures \(2b\mu,b\mu\) by counting the full lists.
Their distinct measures imply coprimality.
The resulting simple orders cannot be orders of a rational \(b\)-th power for \(b>1\).

### The localized germ and the order of choices (lines 375–443)

Doubling sends \(E(z^2)+zZ(z^2)\) to \(E(z)^2-zZ(z)^2\) by the product at opposite arguments.
This preserves \(\mathbb Z[1/3]\), reduces to the original coefficient list over \(\mathbb F_2\), and gains a digit on congruent inputs modulo \(2^u\) for \(u\ge1\) because the corresponding sums are even.
For \(b=2^r\) there are \(r\) gains after the initial congruence, giving \(2^{r+1}=2b\).
Since \(Y(0)=1\), dividing \(X-Y\) by \(Y\) gives \(X/Y-1\in 2b z\mathbb Z[1/3][[z]]\).
The scaled binomial coefficient in line 395 has valuation \(j-v_2(j!)\ge1\) for \(j>0\), since the numerator factors \(1-ib\) are odd and the floor sum is strictly below \(j\).
There are finitely many contributions per degree.
At each odd prime other than three, recursion divides by the unit \(b\).
Uniqueness of the constant-one root in \(\mathbb Q[[z]]\) identifies these local series and gives the claimed localization.

At \(p\ne3\) one can lift each coefficient through \(p^vu\) to an integer representative modulo \(p^v\), keeping constant one.
Inversion and \(\partial\) preserve this truncated congruence.
Successively matching coefficients with \((1-z^j)^{e_j}\) gives integer exponents of either sign.
The log derivative at order \(h\) is \(-\sum_{j\mid h}j e_j\) to this precision.
For \(p\nmid u\) the divisors added at \(p^vu\) are precisely \(p^vd\) for \(d\mid u\), giving the difference \(-p^v\sum_{d\mid u}d e_{p^vd}\) modulo \(p^v\).
This includes two and five and places no condition at three.

For fixed \(b,K\), bounded coefficients of monic polynomials bound all roots, and subsequential convergence of the factorizations gives matching up to permutation with multiplicities, even at \(P_*\).
Powers, the reflected bases including at modulus one, and their scalar factors are continuous on these finite lists.
The constant terms in the two divisions stay nonzero and the scalar \(b\)-th power has nonvanishing derivative at the specified centers.
Thus both sets of Taylor coefficients converge through \(N-1\).
The elementary matrix bound \(N\max_{ij}|a_{ij}|\) suffices here.
At equal degrees the Sylvester determinant has no padding loss.
A common factor gives a dependence by using the two cofactors with opposite signs, and coprimality precludes a dependence of shifts of degree below \(2D\).
Thus its modulus tends to zero by the limiting double factor but stays positive on the constructed pairs.

Choose the tolerances at these fixed sizes, including the additional ones for (15) below.
Choose the distinct angles first, then \(c\) and small \(\eta>0\), then sufficiently large \(f\) for both the open conditions and the sign margins at this last real input.
No common perturbation radius as \(K\) varies is required.
This realizes \(0<\mu<b^{-2}\), the strict resultant bound at \(e^{-b^2N^2}\), both errors in (10), and \(\lambda\delta/2<g_K<3\lambda\delta/2<1\).
The relative error here is an extra requirement beyond (10).
Consequently \(g_K\asymp b^{-3}\) uniformly and, as a noninteger in the localized ring, fails integrality at three.
So does \(l_K=Kg_K\) since \(3\nmid K\).
Choosing a power of five larger than any prescribed finite horizon before approximation gives the stated vanishing at all positive orders through that horizon.

### Determinants and the two ranks (lines 445–501)

Here \(d=d_*=4D,\ k=4d_*=16D,\ N=8d\).
I checked the analytic steps of [v79 (4)](../../claims/Yin_C_G0917_v79.md#actual) and [v77 (1)](../../claims/Yin_C_G0917_v77.md#corner) directly since the global integral-germ hypothesis in v79 fails.
For \(L/N=U/B\) the normalized denominator has one factor at each surviving pole and \(m(B)\le M\).
Writing \(J_0(w)=(1+w)/(1-w)\), the terms \(z/(z-\rho)\) on the circle are \((1-J_0(z/\rho))/2\) for \(|\rho|\ge1\) and \((1+\overline{J_0(\bar\rho z)})/2\) otherwise.
After signs and division by \(bN\), the four unsigned groups have center values summing to \(d/(2bN)\).
The absolute constant adds \(|\deg X-\deg Y|/(2bN)=0\), so the total is at most \(V/N\).
Up to signs and conjugation the five terms \(Z_i\) have nonnegative real part in the disk.
Cauchy–Schwarz and the product expansion give
\[
 1+|L/N|^2\le\prod_i(1+5|Z_i|^2)\le\prod_i|1+\sqrt5 Z_i|^2 .
\]
Each rational function \(1+\sqrt5 Z_i\) has no open-disk zero or pole.
Jensen applied to its polynomial numerator and denominator gives mean log modulus \(\log(1+\sqrt5 Z_i(0))\), also for a circle pole.

For the stack of \(U,B\), the [spectral factor](../../claims/Yin_C_G0345_v366.md#factor) at power one has squared boundary modulus \(|U|^2+|B|^2\).
Coprimality makes this strictly positive, so choosing the exterior member of each reciprocal conjugate pair gives a factor \(W\) zero-free on the closed disk, with \(\log|W(0)|=h_2(U,B)\).
Division by \(W\) makes the truncated stack contractive.
Restoring \(W\) costs \(|W(0)|^N\) in volume, and removing \(T_N(B)\) costs exactly one since \(B(0)=1\).
Hence for \(T=T_N(L)\),
\[
 h_N=\frac{\log\det(I+T^*T/N^2)}{2N}
 \le h_2(U,B)\le M+\sqrt5 V/N
 < \frac{3+\sqrt5/8}{b}.
\]
For \(0\le x\le1\), \(\log(1+x^2)\ge x^2/2\), and for \(x>1\), \(1+x\le1+x^2\).
Averaging with Cauchy–Schwarz on the first range gives exactly \(\delta_N\le2\sqrt{h_N}+2h_N=o(1)\) for the normalized sum in (4).
It is positive since \(l_K\ne0\) and \(K<N\).

The block inverse gives \(A=FC_1^{-1}\).
Compression of the conjugate of \(P_0\) costs at most \(2\Lambda(T_N(G))\) by the unit determinant and the exterior norm inequality.
The determinant identity used here is \(\det T_N(G)=1\), while \(\det T_N(O)=e^{N\mu}\).
Reversing the columns of \(F\) changes \(g_{k+i-j}\) to \(g_{i+j+1}\) for zero-based indices.
For rank \(s<k\), a dependence with last nonzero index \(h\le s\) gives \(Q_1(0)=P_1(0)=a_h\ne0\) and kills orders \(h+1,\ldots,h+k\) after truncating through \(h\).
Dividing the polynomial in line 481 by the unit \(B_2P_1Q_1\) gives the Euler logarithmic derivative of \(GQ_1/P_1\), so no order is lost.
Identical vanishing would force \(GQ_1/P_1=1\) in characteristic zero, contradicting nonrationality.
The simple fractions have common denominator of degree \(d_*\) and numerator degree at most \(d_*\).
Thus \(k+h+1\le d_*+2h\), giving \(s\ge12D+1\), also true at full rank.
This argument uses the long section and no arithmetic hypothesis.

For \(N<p\le2N\) the reduced first coefficient of \(L\) is \(K\bmod p\) at order \(K\).
The rank \(N-K\) in line 494 concerns \(T_N(L)\), whose rows starting at \(K\) and first \(N-K\) columns give a triangular unit minor.
I checked [v91 (5)](../../claims/Yin_C_G0917_v91.md#local) directly, without assuming any global assessment of v91.
For \(W_p\in GL_N(\mathbb Q_p)\) suppose \(A_p=W_p^{-1}T_N(L)W_p\) is integral over \(\mathbb Z_p\) and has reduced rank at most \(r\).
Lifting a rank factorization and expanding in columns makes every minor of \(A_p\) of order \(R>r\) divisible by \(p^{R-r}\).
The corresponding exterior power of \(A_p^j\) is therefore divisible entrywise by \(p^{j(R-r)}\).
At \(R=N-jK>r\) the \(j\)-th power of the original section still has a unit \(R\)-minor, with diagonal \(l_K^j\).
Comparing exterior powers gives \(K_p(W_p)\ge j(N-r-jK)\log p\), including the zero lower bound separately.
Maximization gives \(F_K(N-r)\log p\).
The localization makes \(T_N(G)^{\pm1}\) integral away from three.

For the counterfactual in line 497, let \(P_g\) be the orthogonal graph projection, \(D_0=\operatorname{diag}(0,\ldots,N-1)\) and \(\Delta=\operatorname{tr}(D_0(P_g-P_0))\).
The identity \([D_0,T_N(G)]=T T_N(G)\) gives the invariant graph for \(H+T/N\), \(H=2I-D_0/N\).
Let \(U_g\) be an isometry onto this graph and \(R_g=(U_g^*H^2U_g)^{1/2}\).
By conjugation the restriction of \(H+T/N\) to the graph has determinant \(\prod_{0\le i<k}(2-i/N)\).
The column volume of \((H+T/N)U_gR_g^{-1}\) therefore satisfies
\[
 \log\frac{\prod_{0\le i<k}(2-i/N)}{\det R_g}
 \le\sum_{j=1}^k\log(1+s_j(T/N))\le N\delta_N .
\]
Indeed \(HU_gR_g^{-1}\) is isometric and \(U_gR_g^{-1}\) is contractive.
Approximating \(T/N\) by its first \(j-1\) singular directions gives a subspace of codimension at most \(j-1\) on which the full sum has norm at most \(1+s_j(T/N)\).
Compression bounds the ordered eigenvalues of \(R_g^2\) by the first \(k\) of \(H^2\).
The derivative of \(\tfrac12\log x\) is at least \(1/8\) on \([1,4]\), and the diagonal weights of \(H^2\) decrease with slope at most \(-2/N\).
Subtracting the common weight at \(k-1/2\) gives a lower bound \(\Delta/(4N)\) for the log ratio.
The two diagonal blocks measuring the deficits above and gains below the cut have eigenvalues \(s_j(A)^2/(1+s_j(A)^2)\).
Weighting the diagonal entries in each block by \(j-1/2\) in order from the cut and summing by parts gives
\[
 \sum_j(2j-1)\frac{s_j(A)^2}{1+s_j(A)^2}\le\Delta\le4N^2\delta_N ,
\]
since every initial diagonal sum is at most the corresponding top eigenvalue sum.

Write \(a=\#\{j:s_j(A)>1\}\) and \(q=\operatorname{rank}A-a\).
Then \(a^2\le2\Delta\), \(a\le4\sqrt2\,k\sqrt{\delta_N}=o(k)\), and \(q\ge3k/4+1-o(k)\).
The remaining positive values satisfy \(\sum_{j=a+1}^{a+q} j s_j(A)^2\le2\Delta\).
Arithmetic-geometric mean and \((a+q)!/a!\ge(q/e)^q\) bound their product by \((2e\Delta/q^2)^{q/2}\).
If the germ were integral, \(A\) would be integral and a maximal independent column volume would be at least one.
Thus [v85 (16)](../../claims/Yin_C_G0917_v85.md#arithmetic) at the zero subspace would give
\[
 \Lambda(A)\ge\frac q2\log\frac{q^2}{8eN^2\delta_N}
 \ge(3/8-o(1))k\log(1/\delta_N).
\]
Here \(q/k\) stays bounded away from zero and \(N=2k\).
This contradicts (4) under that extra hypothesis.
For the actual example the product of all positive singular values is at most \(\exp(o(N))(8eN^2\delta_N/q^2)^{q/2}\to0\).
In [v85's earlier example](../../claims/Yin_C_G0917_v85.md#one-denominator) only the first fifteen positive binomial orders can enter at length \(16K_0\), giving the asserted \(O(1/b)\) bound for its block and the same failure of the integer volume bound.

### The determinant loss and the two controls (lines 503–518 and 594–603)

I checked [v87 (2), (4)](../../claims/Yin_C_G0917_v87.md#energy) and [(14)](../../claims/Yin_C_G0917_v87.md#powers) with the actual degrees.
For one coprime pair with both weights \(1/b\), the means satisfy \(\bar q=m(Y)/b\) and \(\bar F-\bar q\ge t\) in the notation of v87.
At length \(m\ge V/2\) the lower bound for \(\log\rho_m(O)\) retains
\[
  (1-V/(2m))t-\frac{V}{2m}\bar q+
                 \frac{\mathcal R/2+\mathcal D(F)}{m}.
\]
In particular the factor one half on the resultant survives division by the length.

I checked the following points in the proof of that input.

* On smooth data the normalized analytic pair \(A_0,B_0=OA_0\) has squared boundary norm one and \(A_0(0)=e^{\bar q-\bar F}\).
  Its row operator times its adjoint is an invertible contraction.
  Triangularity gives determinant \(e^{2m(\bar q-\bar F)}J_m(O)^2\) on compression, nonincreasing by the positive Schur complement bounded by one.
  The commutator factorization in v87 (7) uses the full space before compression, since \(A_0/B_0+\overline{B_0/A_0}=1/(\bar A_0 B_0)\).
  The omitted negative indices enter the trace in v87 (8) with a plus sign, giving \(\sum_{j>0}j\beta_j\bar\alpha_j\).
  At fixed smoothing the uniform exponential decay in the sum of indices for the commutator persists in the derivative and in the path minus identity.
  Hence the finite tails tend to zero in absolute entry sum, the inverses converge in operator norm by the bounded inverse path, and the real log determinant derivatives converge uniformly.
  Taking real parts counts both Fourier signs, giving limit \(2[p-F,q-F]\) for the log determinant and half this for the centered log volume.
  Monotonicity transfers the lower bound to every finite length.
* At radius \(e^{-s}\) the evaluation of a reflected log uses the second factor \(e^{-s}\) in the Poisson point.
  The [scalar inequality](../../claims/Yin_C_G0926_v10.md#reflected) at damping \(e^{-2s}\) loses at most \(s\) per cross pair, by \(|1-\lambda z|^2-\lambda|1-z|^2=(1-\lambda)(1-\lambda|z|^2)\).
  Before damping the normalized distance is \(|u-v|\) for bases on the same side and \(|1-u\bar v|\) on opposite sides, with the former bounded by the latter.
  Evaluation at reciprocal bases gives the [ordinary resultant](../literature/JT26/Yin_U001.md#polynomial-conventions) with multiplicities and no padded leading power.
  The Fourier coefficient of \(\log|1-e^{-s}uz|\) at \(j>0\) is \(-(e^{-s}u)^j/(2j)\).
  Thus the two evaluation sums in v87 (11) give the lower correction
  \(\mathcal D(F_s)-V\overline{F_s}/2+(\mathcal R-sV_PV_Q)/2\), with \(V_P\bar q\) canceled.
  Cross coprimality gives uniform convergence of the log Euclidean norm at the boundary, and finite Fourier subsums give lower semicontinuity of the energy.
  Smoothing is removed at fixed length.
  Reverse column distances in the stack are \(\rho_j\), nondecreasing by truncation, so \(\log J_m/m\le\log\rho_m\).

Here \(m_*=\lceil V\rceil\) gives \(V/(2m_*)\le1/2\) and \(\bar q=\mu\).
For integral entries the resultant would have modulus at least one, allowing the last term to be dropped.
In this construction \(\mathcal R=b^{-2}\log|\operatorname{Res}(X,Y)|<-N^2\), so that justification fails.
The [v86 comparison](../../claims/Yin_C_G0917_v86.md#comparison) also uses modulus at least one for the original reduced pair, here of equal degrees \(2D\).
Its length \(4\max(\deg X,\deg Y)=8D\) does not restore that premise.
The rational construction and (3) are independent of either lower bound.

The primitive multiple costs \(f\log3+\mu\) in total logarithmic measure.
The rational inputs have \(b\mu<1/b\) and cannot meet a fixed positive crossing eventually.
For the [v91 control](../../claims/Yin_C_G0917_v91.md#scope), \(X=(1-z^q)^b,\ Y=1\) has only orders divisible by \(b\), so its constant-one root is rational and the differential polynomial in the rank proof need not be nonzero.

### Grouped truncations (lines 520–560)

Extract the positive scalar before grouping and take the individual powers normalized to one at zero.
Since \(U_i(0)=0\), grouping and taking the formal coefficient of \(u^j\) involve only finite products at each order.
Every denominator exponent is at most \(j\le J\), so \(B_1=\prod_i Q_i^J\) clears (14), has constant one and no open-disk zeros.
This includes empty products and \(J=0\).
The numerator has constant \(O(0)>0\).
No convergence of an infinite expansion at \(u=1\) is used.

At the reference input the common pair contributes one and the \(n\) identical ratios combine by the formal log at \(u=0\).
They give exponent \(n/b\), hence exactly \(R_J(z^K)\).
The earlier section bound \(E_b\) and the circle mean bound \(a_b\) apply by the residue blocks and invariance of probability arclength.
With \(b,K,J,N\) fixed, match the labeled factors and retain these groups, even if labels within a limiting multiple root can be interchanged.
The finite coefficients and both polynomials after clearing vary continuously in the labeled factors.
Almost everywhere \(\log^+|R|=\log\max(|A_1|,|B_1|)-\log|B_1|\), and the last term has mean zero by Jensen.
Inserting \(\epsilon>0\) in the maximum gives a continuous upper bound on the integral of \(\log^+|R|\).
At the limit input the negative part of the regularized logarithm is dominated by \(\log^-|B_1|\), integrable even at common zeros, and its positive part is bounded for \(\epsilon\le1\).
First choose \(\epsilon\) there and then the neighborhood to obtain upper error \(b^{-1}\).
Together with finite matrix convergence this permits bounds \(a_b+b^{-1}\) and \(E_b+b^{-1}\) in (15) on the same examples.
No uniform domination in the degrees or lower semicontinuity of this integral is needed.

### The test for genuine minima (lines 562–608)

For a rational \(R\) as in (14) the boundary function \(v=\log^+|R|\) is integrable.
Replacing interior zeros with their reflected factors increases the modulus in the disk and preserves it on the circle, by the squared difference in line 580.
For a circle factor the bounds
\(\sqrt r\,|1-\beta\zeta|\le|1-r\beta\zeta|\le2\) for \(1/2\le r<1,\ |\beta|=|\zeta|=1\)
give \(L^1\) convergence of the logarithms as \(r\uparrow1\).
At a fixed interior point the kernel is bounded.
Thus continuous harmonic reproduction passes to circle factors with either sign, giving \(\log|R|\le\mathcal P v\) also at interior zeros with the extended logarithm.
The analytic kernel in line 576 has locally uniformly convergent series and real part the Poisson kernel.
The multiplier \(Q\) therefore has \(Q(0)=1\) and both \(Q,RQ\) are bounded by \(e^{C_0}\).
Orthogonality on smaller circles and monotone convergence of the squared coefficient sums give the same coefficient norm bounds.
For \(q=[Q]_{<m_0}\), the image under \(T_{m_0}(O)\) is \([RQ]_{<m_0}+T_{m_0}(O-R)q\).
This gives exactly line 587.
Both summands in (16) are nonnegative, so a bound \(C\) there gives \(C_0\le C\) and error norm at most \(e^C\), including zero error.

At the first dyadic crossing, \(b\to\infty\) and \(u_0\le b\mu<2u_0\) eventually by minimality.
Even for a nonreciprocal minimum \(P\), \(F_1=z^{d_0}P(1/z)\) has integral coefficients and constant one.
The full lists have degree \(d_0\) and measures \(j\mu\) at exponent \(j\), also when distinct conjugates coalesce under powering.
The dyadic calculation above now works at every prime, or one inverts the integral formal unit in [v25 (16)](../../claims/Yin_C_G0917_v25.md#mixed) to obtain the required orientation.
This concerns \(G\) before reflection.
For [v41](../../claims/Yin_C_G0917_v41.md#statement) take \(M_0=6u_0<(\log2)/8\) and \(p=2\).
Every negative exterior base has its square on the original positive list, and unequal means exclude a quotient supported only on torsion points.
No injectivity hypothesis or degree descent is needed.

I checked the v41 argument at this application, using [R1563](Yin_R_G1563_v1.md#finding) for its independently reviewed underlying estimates.
In the next three steps \(n_*\) denotes the occupied order in v41 and \(D'=n_*/\log b\), unrelated to the trace degree.

* On a subsequence with \(m(X-Y)\le C_0' b\), the Euler exponents are integral and have infinite support by the surviving divisor.
  In [v29 (A)](../../claims/Yin_C_G0917_v29.md#bounds) the deletion \(k_0\) is independent of the fixed tested rank.
  At \(n_*=n_{k_0+1}\) the retained list must be nonempty, giving \(D'\ge1/(10M_0)>1\).
  [The ratio bound](../../claims/Yin_C_G0917_v29.md#ranks) then gives \(n_T-n_*\le C_TD'\) for each fixed \(T>k_0\).
  The count through \(n_*\) is fixed, so [v28 (3), (6)](../../claims/Yin_C_G0917_v28.md#reflection) give bounded mass there and one interpolating measure through \(2n_*\).
  The harmonic columns have coefficients \(1/j\) at the \(j\)-th multiple, hence bounded \(L^1\) norm by their square sum.
  Subtraction gives the signed interpolation needed by [v34 (2)](../../claims/Yin_C_G0917_v34.md#statement).
* With \(h=\lfloor\sqrt{n_*D'}\rfloor\), \(h/D'\to\infty\) and \(h/n_*\to0\).
  After removing earlier columns no higher harmonic of a retained index occurs below \(n_*+h\).
  [The shallow interpolation](../../claims/Yin_C_G0917_v26.md#test) costs at most \(2M_0 b^{\alpha_0(1+h/n_*)-1}=o(1)\) for fixed \(0<\alpha_0<1\).
  In v41 (8) the term \(-\epsilon_j zD_j'/D_j\) has coefficient \(\epsilon_j(\gamma_j^n-\bar\gamma_j^{-n})\) at \(n>0\), before division by \(bn_*\).
  The shift leaves \((1+j/n_*)e_{n_*+j}\) through \(j=h-1\).
  The cutoff has bounded kernel norm by the second difference estimate in [v25](../../claims/Yin_C_G0917_v25.md#interpolation), and each boundary function \(zD_j'/D_j\) is a Poisson kernel of integral one.
  Conjugation gives real coefficients.
  At cutoff \(1/2\) the clearing product has at most \(2M_0D'\) zeros and center modulus at least \(e^{-M_0}\).
  The cleared numerator has bounded \(H^1\) norm and the original meromorphic witness has pole mass at most \(M_0\).
* A pole in a rectangle with real lower edge \(v_->0\) at scale \(R'\) requires coverage at threshold \(v_-n_*/R'\) with fixed aperture.
  Dividing the threshold by \(\log b\) gives \(v_-D'/R'\), tending to infinity along every subsequence with \(1\le R'=o(D')\) and exceeding one by a fixed margin at \(R'=D'\) when \(v_->1\).
  For upper edge \(v_+<1\) at \(D'\), choosing \(v_+<\alpha_0<1\) excludes poles while preserving the same coefficients and horizon.
  This is the permitted witness change in [v40 (4)](../../claims/Yin_C_G0917_v40.md#statement).
  Its bound \(L_*\) is independent of the fixed interval multiple.
  Choosing \(T>k_0+L_*\) and then a multiple larger than \(1+C_T\) contradicts that bound by counting occupied indices, with no exchange of thresholds over growing ranks.

Consequently \(m(X-Y)/b\to\infty\).
Integrating \(|X-Y|\le2\max(|X|,|Y|)\) gives \(t\ge m(X-Y)/b-\mu-(\log2)/b\to\infty\).
The common divisor can be normalized to constant one by primitive integral factorization.
Its removal preserves \(O,t\), gives coprime integral entries, and leaves \(0\le m(Y_{\rm red})\le b\mu\).
Now \(m_0=\lceil2d_0/b\rceil\ge1\) and \(V_{\rm red}\le2d_0/b\le m_0\).
In v87 (14) the exponent is one, with weights \(1/b\).
In particular
\[
 \log\rho_{m_0}(O)\ge
 \left(1-\frac{V_{\rm red}}{2m_0}\right)t
 -\frac{V_{\rm red}}{2m_0}\frac{m(Y_{\rm red})}{b}
 \ge \frac t2-\frac\mu2\longrightarrow\infty .
\]
This contradicts the bounded minimum on any proposed subsequence.

For any integer polynomial \(P\) with \(0<m(P)<\log2\), the absolute leading and lowest nonzero coefficients lie between one and \(e^{m(P)}<2\) by the root formula.
After removing zero roots and fixing the sign, every monic irreducible factor has integer coefficients and constant term of modulus one.
By additivity and nonnegativity some such factor has positive measure at most \(m(P)\).
It is the minimal polynomial of a nontorsion algebraic unit.
Thus failure of the unrestricted gap supplies just such a shrinking family.
One fixed admissible \(u_0\) and a bound allowed to depend on the chosen subsequence of each family suffice for the implication.
No uniform bound on \(J\) or on the number of groups is claimed for those families.

### Evidence, source completeness and scope of reuse

I found adequate support and attribution for the substantive inputs at these scopes.
I accept the classical statements indicated here with their application hypotheses checked.
I used the following source evidence and inspected the project deductions above.
I did not re-audit entire external proofs or determine priority.

* [Den09](../literature/Den09/Yin_U001.md#mahler-measure) supplies the probability and total-measure convention.
  [Hay59, Part I, §1.2, (1.2)](../literature/Hay59/Yin_U001.md#hay59-u001) covers the centered Jensen signs and circle zeros, with rational formulas obtained by subtraction.
  [ABR01, pp. 12–15](../literature/ABR01/readme.md#selected-poisson-attribution) supplies positivity, unit mass and continuous harmonic reproduction.
  I used these recorded source inspections and checked the damping and integrability arguments separately.
* The [Mas12 inspection](../literature/Mas12/readme.md#newton-identity-selected-attribution) identifies Problem 7(a), p. 2, with elementary symmetric coefficients multiplied by alternating signs.
  The recurrence is derived locally.
  I checked [Hungerford, IV.6.11, p. 224](../../literature/pdf/Hun74.pdf#page=250) at the coprime prime-power decomposition over the integers and [Conrad, Appendix A, Theorems A.2 and A.4, pp. 6–8](../../literature/pdf/Con26d--author.pdf#page=6) directly, including the primitivity condition.
  The [monic source unit](../literature/Con26d/Yin_U001.md#con26d-u001) alone has narrower scope.
  For transitivity on the separable lift I checked [Milne, Fields and Galois Theory, Kea Books 2022, Proposition 4.5, pp. 59–60](../../literature/pdf/Mil22.pdf#page=69) in the retained book edition.
  The [v23 lift](../../claims/Yin_C_G0917_v23.md#seed), [mesh](../../claims/Yin_C_G0917_v23.md#mesh) and [v31 prefix](../../claims/Yin_C_G0917_v31.md#mesh) are precedents, with the current signs, locations and rounding proved afresh.
* I checked [Mazur and Petrenko, Theorem 1.1(ii), p. 184](../../literature/pdf/MP10.pdf#page=2) for the integral companion matrix at exponent parameter \(r+1\), reversing the characteristic coefficients, and [Pomerat and Straub, v1, Theorem 1.1 and Proposition 1.2, pp. 1–2](https://arxiv.org/pdf/2406.12010v1#page=1) for the local extraction criterion and passage to integral series.
  In the congruence-to-one case the extracted series is itself one modulo \(2^{r+1}\).
  The localized assertion uses the direct doubling and valuation proof.
  [Byszewski, Graff and Ward, v4, §2, Lemma 2.6 and Proposition 2.7, pp. 7–8](https://arxiv.org/pdf/2007.04031v4#page=7) identify the integral Euler and Dold equivalence.
  Their divisor sum uses the opposite sign to the coefficients of \(\partial G/G\) for exponents \(e_j\).
  The local congruence follows from the finite lifting argument above.
* [Tropp, §2.5, Proposition 2.36, p. 18](https://www.tropp.caltech.edu/notes/Tro22-Matrix-Analysis-LN.pdf#page=31) gives the square singular products.
  I checked the statement and the rectangular extension in [v83](../../claims/Yin_C_G0917_v83.md#matrix-sums).
  The [DR10 inspection](../literature/DR10/Yin_U001.md#dr10-u001) identifies the scalar Fejér–Riesz factor, with strict positivity here excluding circle zeros.

I compared the prior independent evidence after the mathematical checks.
The proof texts of v25 through line 532, v41 through line 240 and v91 through line 233 match the respective input digests of [R1544](Yin_R_G1544_v1.md#finding), [R1563](Yin_R_G1563_v1.md#finding) and [R1639](Yin_R_G1639_v1.md#finding).
The [v91 assessment](../../claims/Yin_C_G0917_v91.md#decision-dilated-basis-cost) was appended during this review with its mathematical text unchanged.
For v41 I rely on R1563 at its fixed bindings for the underlying radial, interpolation, angular and meromorphic estimates, with its source qualifications.
I checked the interfaces and the deduction of the fixed-window contradiction above without independently repeating every earlier proof in that chain.

I also compared [R1607](Yin_R_G1607_v1.md#finding), [R1609](Yin_R_G1609_v1.md#finding), [R1622](Yin_R_G1622_v1.md#finding), [R1624](Yin_R_G1624_v1.md#finding), [R1626](Yin_R_G1626_v1.md#finding) and [R1628](Yin_R_G1628_v1.md#finding) at the matrix, reflection, determinant and arithmetic interfaces.
I checked the actual cited versions, including their present qualifications and source locators, without identifying revised files with earlier candidate digests.
The rational rank formula discussed in R1624 is unused.
The denominator losses emphasized in R1626 and R1628 are respected.
The construction uses no lower estimate from v87, while the implication for genuine minima uses both v41 and v87.
There is no circular use of the desired upper bound or the Lehmer gap.
The verdict covers only the versions and scopes listed below and supplies no completion review for either Task.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [v93 statement](../../claims/Yin_C_G0917_v93.md#statement) | Whole fixed candidate, normalization, branches, both minima, all assertions and limitations through (16). |
| [Finding](#finding) | [v93 parameters](../../claims/Yin_C_G0917_v93.md#parameters) | Full quantifiers in (1)–(4), dyadic indices, arbitrary powers of five, lengths and uniformity. |
| [Finding](#finding) | [v93 reference pair](../../claims/Yin_C_G0917_v93.md#reference) | Full proof at the multiple roots, normalized ratio, arc length, stability and lower constant for the boundary mean. |
| [Finding](#finding) | [v93 series](../../claims/Yin_C_G0917_v93.md#truncation) | Binomial recurrence, (5)–(6), both ranges of the omitted orders and uniform tail. |
| [Finding](#finding) | [v93 multiplier](../../claims/Yin_C_G0917_v93.md#multiplier) | Choice of damping, both suprema, removability, Jensen and (7)–(8). |
| [Finding](#finding) | [v93 sections](../../claims/Yin_C_G0917_v93.md#sections) | Residue blocks, (9)–(10), simultaneous minima and both normalized singular costs at every stated length. |
| [Finding](#finding) | [v93 trace splitting](../../claims/Yin_C_G0917_v93.md#split) | Both perturbations, all root counts, strict signs and exact coefficient restrictions (11). |
| [Finding](#finding) | [v93 coefficient](../../claims/Yin_C_G0917_v93.md#prefix) | Newton recurrence, vanishing, signs, slope and residue domain in (12). |
| [Finding](#finding) | [v93 approximation](../../claims/Yin_C_G0917_v93.md#mesh) | Triangular inverse (13), simultaneous residue choices, mesh, content, Eisenstein, signature and every positive power. |
| [Finding](#finding) | [v93 arithmetic](../../claims/Yin_C_G0917_v93.md#integrality) | Full dyadic lists, disjointness, nonrationality, doubling, local extraction and every adjacent congruence away from three. |
| [Finding](#finding) | [v93 limits](../../claims/Yin_C_G0917_v93.md#limits) | All parameter choices together, root matching, both germs, determinant and relative error at the first nonzero coefficient. |
| [Finding](#finding) | [v93 long section](../../claims/Yin_C_G0917_v93.md#rank) | All of (4), graph determinant, constants, compression and Hankel order argument. |
| [Finding](#finding) | [v93 comparisons](../../claims/Yin_C_G0917_v93.md#arithmetic-limit) | Local rank and basis cost, conditional integer volumes, weighted resultant, both controls and primitive measure. |
| [Finding](#finding) | [v93 truncation test](../../claims/Yin_C_G0917_v93.md#test) | All of (14)–(16), grouping at collisions, upper limit, Poisson bound, fixed crossing, cancellation, short length and conditional gap implication. |
| [Finding](#finding) | [v77 conventions](../../claims/Yin_C_G0917_v77.md#statement) | Taylor sections and the equal-degree Sylvester determinant. |
| [Finding](#finding) | [v77 volume](../../claims/Yin_C_G0917_v77.md#corner) | Coprimality, column volume and upper bound in (1) with determinant-one denominator. |
| [Finding](#finding) | [C0345 v366](../../claims/Yin_C_G0345_v366.md#factor) | Strictly positive scalar factor at power one in the volume estimate. |
| [Finding](#finding) | [v79 derivative](../../claims/Yin_C_G0917_v79.md#actual) | Complex proof of (4) at scale N, with actual poles, unsigned groups and circle singularities. |
| [Finding](#finding) | [v83 products](../../claims/Yin_C_G0917_v83.md#matrix-sums) | Rectangular exterior norms, products and compressions. |
| [Finding](#finding) | [v85 estimates](../../claims/Yin_C_G0917_v85.md#statement) | Scope of (13)–(16), separating the complex arguments from the integral hypothesis. |
| [Finding](#finding) | [v85 projections](../../claims/Yin_C_G0917_v85.md#projections) | Block and graph conventions and trace weights. |
| [Finding](#finding) | [v85 singular sums](../../claims/Yin_C_G0917_v85.md#singular-sums) | Ordering of singular values and normalizations of both averages. |
| [Finding](#finding) | [v85 derivative](../../claims/Yin_C_G0917_v85.md#derivative) | First bound for the singular sum and its graph-volume input. |
| [Finding](#finding) | [v85 graph](../../claims/Yin_C_G0917_v85.md#volume) | Conjugation, block identity and constants in the orthogonal projection comparison. |
| [Finding](#finding) | [v85 rank](../../claims/Yin_C_G0917_v85.md#rank) | Nonrational case of (15) only, including the last active column. |
| [Finding](#finding) | [v85 volumes](../../claims/Yin_C_G0917_v85.md#arithmetic) | Integer column argument in (16) with zero subspace only. |
| [Finding](#finding) | [v85 limiting bound](../../claims/Yin_C_G0917_v85.md#scales) | Coefficient 3/8 with its precise rank and smallness assumptions. |
| [Finding](#finding) | [v85 rational control](../../claims/Yin_C_G0917_v85.md#one-denominator) | Nonintegral coefficient and small block despite high rank at the indicated length. |
| [Finding](#finding) | [v86 setup](../../claims/Yin_C_G0917_v86.md#statement) | Primitive integral reduction and coefficient conventions. |
| [Finding](#finding) | [v86 reflection](../../claims/Yin_C_G0917_v86.md#reflection) | Positive center, cancellation, boundary modulus and multiplicities. |
| [Finding](#finding) | [v86 minimum](../../claims/Yin_C_G0917_v86.md#least-squares) | Affine constraint, norm and length four times the larger reduced degree. |
| [Finding](#finding) | [v86 multipliers](../../claims/Yin_C_G0917_v86.md#outer) | Poisson extension, boundary zeros and poles, contraction and exterior products. |
| [Finding](#finding) | [v86 comparison](../../claims/Yin_C_G0917_v86.md#comparison) | Where integrality enters the rational determinant bound before reflection. |
| [Finding](#finding) | [v86 criterion](../../claims/Yin_C_G0917_v86.md#criterion) | Uncorrected full lists, primitive reduction, degree loss and implication for integer polynomials. |
| [Finding](#finding) | [v87 lower bound](../../claims/Yin_C_G0917_v87.md#statement) | Weighted determinant (2) and (4) with additive loss, and applicability to a single pair. |
| [Finding](#finding) | [v87 weights](../../claims/Yin_C_G0917_v87.md#weighted-entries) | Both weights equal to the reciprocal root order, actual resultant and mean conventions. |
| [Finding](#finding) | [v87 energy](../../claims/Yin_C_G0917_v87.md#energy) | Both Fourier signs and finite-length determinant inequality. |
| [Finding](#finding) | [v87 smooth data](../../claims/Yin_C_G0917_v87.md#smooth) | Row normalization, full operator product and monotonicity at fixed smoothing. |
| [Finding](#finding) | [v87 determinant limit](../../claims/Yin_C_G0917_v87.md#commutator) | Trace sign, finite compressions, inverse convergence and factor two. |
| [Finding](#finding) | [v87 evaluations](../../claims/Yin_C_G0917_v87.md#arithmetic) | Cross distances, damping cost, actual degrees and passage to the boundary. |
| [Finding](#finding) | [v87 distances](../../claims/Yin_C_G0917_v87.md#minima) | Column distances and the lower comparison after division by length. |
| [Finding](#finding) | [v87 powers](../../claims/Yin_C_G0917_v87.md#powers) | Exponent one in (14), ceiling, recomputed reduced degrees and denominator loss. |
| [Finding](#finding) | [C0926 v10](../../claims/Yin_C_G0926_v10.md#reflected) | Scalar comparison at the double damping radius only. |
| [Finding](#finding) | [C0147 v96](../../claims/Yin_C_G0147_v96.md#projection) | Evaluation formula and exclusion of the padded leading power only. |
| [Finding](#finding) | [v91 matrices](../../claims/Yin_C_G0917_v91.md#statement) | Unscaled derivative section and initial order. |
| [Finding](#finding) | [v91 notation](../../claims/Yin_C_G0917_v91.md#distortion) | Local exterior distortion and discrete maximum. |
| [Finding](#finding) | [v91 minors](../../claims/Yin_C_G0917_v91.md#minors) | Triangular block and divisibility at a single prime. |
| [Finding](#finding) | [v91 local bound](../../claims/Yin_C_G0917_v91.md#local) | All hypotheses of (5) at reduced order K for primes in the indicated interval. |
| [Finding](#finding) | [v91 torsion control](../../claims/Yin_C_G0917_v91.md#scope) | The specified rational root and exact divisibility of the orders only. |
| [Finding](#finding) | [v23 seed](../../claims/Yin_C_G0917_v23.md#seed) | Triangular lift (4) as precedent. |
| [Finding](#finding) | [v23 mesh](../../claims/Yin_C_G0917_v23.md#mesh) | Prescribed coefficients and a denominator prime as precedent only. |
| [Finding](#finding) | [v23 irreducibility](../../claims/Yin_C_G0917_v23.md#perturbation) | Nonmonic Eisenstein argument and locator. |
| [Finding](#finding) | [v23 power fibers](../../claims/Yin_C_G0917_v23.md#roots) | Real embedding and singleton fiber arguments. |
| [Finding](#finding) | [v31 mesh](../../claims/Yin_C_G0917_v31.md#mesh) | Fixed zero prefix and exact denominator as precedent only. |
| [Finding](#finding) | [C0345 v206](../../claims/Yin_C_G0345_v206.md#congruence) | Integral companion matrix congruence at two and coefficient reversal. |
| [Finding](#finding) | [C0911 v1](../../claims/Yin_C_G0911_v1.md#digits) | Full multiplicity convention in (3) and dyadic digit gain. |
| [Finding](#finding) | [C0858 v4](../../claims/Yin_C_G0858_v4.md#root-test) | Witness one and prime-by-prime sufficiency. |
| [Finding](#finding) | [C0909 v12](../../claims/Yin_C_G0909_v12.md#distinction) | Adjacent divisor differences with sign adjusted to the log derivative. |
| [Finding](#finding) | [v25 powers](../../claims/Yin_C_G0917_v25.md#mixed) | Congruence (16) and the integral root in either orientation for genuine dyadic inputs. |
| [Finding](#finding) | [v41 growth](../../claims/Yin_C_G0917_v41.md#statement) | Hypotheses and (2)–(4) for the unrotated full lists at two. |
| [Finding](#finding) | [v41 indices](../../claims/Yin_C_G0917_v41.md#indices) | Fixed deletion, additive spacing and both interpolation ranges. |
| [Finding](#finding) | [v41 witnesses](../../claims/Yin_C_G0917_v41.md#witness) | Truncation horizon, derivative sign, shifted coefficients, analytic and pole bounds. |
| [Finding](#finding) | [v41 exclusion](../../claims/Yin_C_G0917_v41.md#exclusion) | Smaller scales, critical rectangles, alternate witnesses and final order of quantifiers. |
| [Finding](#finding) | [v41 specialization](../../claims/Yin_C_G0917_v41.md#applications) | Integral root, first dyadic crossing, repeated powers and surviving exterior divisor. |
| [Finding](#finding) | [v22 recursion](../../claims/Yin_C_G0917_v22.md#euler) | Integral Euler exponents and finite dependence per order. |
| [Finding](#finding) | [v25 kernel](../../claims/Yin_C_G0917_v25.md#interpolation) | Compact cutoff kernel estimate for the translated derivative. |
| [Finding](#finding) | [v26 modulation](../../claims/Yin_C_G0917_v26.md#test) | Shallow terms at the enlarged horizon in v41. |
| [Finding](#finding) | [v28 mass](../../claims/Yin_C_G0917_v28.md#statement) | Occupancy condition and fixed-rank mass in (3). |
| [Finding](#finding) | [v28 interpolation](../../claims/Yin_C_G0917_v28.md#reflection) | One measure through twice the endpoint in (6). |
| [Finding](#finding) | [v29 deletion](../../claims/Yin_C_G0917_v29.md#bounds) | Rank-independent deletion in (A) at the retained product. |
| [Finding](#finding) | [v29 spacing](../../claims/Yin_C_G0917_v29.md#ranks) | Conversion of (18) to additive spacing at each fixed rank. |
| [Finding](#finding) | [v29 factors](../../claims/Yin_C_G0917_v29.md#derivative) | Boundary Poisson kernel and logarithmic derivative sign. |
| [Finding](#finding) | [C0147 v130](../../claims/Yin_C_G0147_v130.md#coordinates) | Positive harmonic columns and their uniform absolute integrals. |
| [Finding](#finding) | [v34 arcs](../../claims/Yin_C_G0917_v34.md#statement) | Signed interpolation, common power, threshold and fixed aperture in (2). |
| [Finding](#finding) | [v40 transfer](../../claims/Yin_C_G0917_v40.md#statement) | Premises and uniform conclusion of (4), including the allowable changes of witnesses. |
| [Finding](#finding) | [Den09](../literature/Den09/Yin_U001.md#mahler-measure) | Probability measure, natural log and leading coefficient. |
| [Finding](#finding) | [Hay59](../literature/Hay59/Yin_U001.md#hay59-u001) | Centered Jensen formula, circle zeros and subtraction for quotients. |
| [Finding](#finding) | [Mas12](../literature/Mas12/readme.md#newton-identity-selected-attribution) | Problem 7(a) with the signed symmetric coefficients. |
| [Finding](#finding) | [ABR01](../literature/ABR01/readme.md#selected-poisson-attribution) | Positive disk kernel, unit mass and continuous harmonic reproduction. |
| [Finding](#finding) | [DR10](../literature/DR10/Yin_U001.md#dr10-u001) | Scalar factor and reciprocal conjugate pairing. |
| [Finding](#finding) | [JT26](../literature/JT26/Yin_U001.md#polynomial-conventions) | Absolute resultant with actual degrees and multiplicities. |
| [Finding](#finding) | [Hun74](../../literature/pdf/Hun74.pdf#page=250) | IV.6.11 for coprime prime-power moduli over the integers. |
| [Finding](#finding) | [Con26d](../../literature/pdf/Con26d--author.pdf#page=6) | Appendix A, Theorems A.2 and A.4 for the primitive cleared trace polynomial. |
| [Finding](#finding) | [Milne](../../literature/pdf/Mil22.pdf#page=69) | Kea Books 2022, Proposition 4.5 on transitivity for separable irreducible polynomials. |
| [Finding](#finding) | [MP10](../../literature/pdf/MP10.pdf#page=2) | Theorem 1.1(ii) on characteristic polynomials of positive prime powers of an integral matrix. |
| [Finding](#finding) | [G0001](../../tasks/Yin_T_G0001_v1.md#contract) | Original polynomial objective and limits of this result only. |
| [Finding](#finding) | [Unrestricted question](../../tasks/Yin_T_G0002_v1.md#contract) | All integer polynomials and the sufficiency direction only, without completion review. |
