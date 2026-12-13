---
author: Yin
---

# Independent review of the excess over the exterior capacity cost in C0858 v28

<a id="finding"></a>
## Whole-proof finding

**I recommend a proved assessment of [C0858 v28](../../claims/Yin_C_G0858_v28.md#statement) for (11), (12), (K) and the stated implications at their exact scopes.**
I found no mathematical gap, incorrect constant or unresolved necessary premise.
The gain in (11) applies to \(2H_{A,B}=S+d_0\).
The loss in (K) divided by \(N\) is still \(C_5\log(2N)\).
Neither the exclusion of a shrinking Salem family nor a resolution of the [common Lehmer contract](../../tasks/Yin_T_G0002_v1.md#contract) adopted by [G0001](../../tasks/Yin_T_G0001_v1.md#contract) follows here.

I completed this independent mathematical review for Sheng Yin, the human record author, at 2026-12-13T09:00 UTC.
As a separate Codex reviewer I took no part in development or repair and received the fixed input, digest and scope without proposer discussion, defense or a prior verdict on v28.
I inspected the entire working file, lines 1–430, 24,331 bytes, SHA-256 `4497662F5B39AA75AF9AD4F1A177670B2EB605488B5DCC363F71876FD6E51208`.
I formed my findings from the candidate and the requisite mathematical passages before consulting the earlier dependency findings identified below.
I make no adoption or Task decision and claim no proof-assistant verification.

### Arithmetic and the height being bounded, lines 10–63

A positive power of the exterior conjugate has a singleton fiber since all other conjugates have smaller modulus.
Transitivity on the original list transports that fiber to every conjugate.
Hence each powered list is a single simple orbit of size \(d\).
Symmetry and the unit norm give integral constant-one polynomials with leading coefficient of modulus one.
Neither has a torsion zero, and irreducibility and unequal measures exclude any common zero.
In the linear-base convention, centered Jensen counts each interior zero at its full positive depth, with zero contribution from circle zeros.
This gives \(m(X)=2b\mu=h,\ m(Y)=b\mu=h/2\), and \(M=3b\mu\).

Only \(e^h,e^{h/2}\) give disk factors, with signs \(+,-\) in that order.
Dividing them out leaves reflected factors with bases of modulus at most one.
Their disk logs with real constants at zero give \(w(0)=e^{-\mu}\), \(O(0)=e^\mu\), and a zero-free holomorphic \(O\) on the disk.
The unreflected power initially needs only its germ.
The Blaschke factors have unit boundary modulus, giving the factor \(1/b\) in \(t\).
All boundary logarithms involved are integrable, since the finite singularities are logarithmic.
For the two real boundary logs of \(A,B\), twice their maximum is their sum plus their absolute difference almost everywhere.
This proves the height identity including common factors, and \(|m(A)-m(B)|\le d_0\).

Eventually \(b\ge2,\ u\le b\mu<2u,\ 2u\le h<4u<1\).
Voutier's bound for this nonzero nontorsion number gives \(\mu>2/\log^3(3d)\).
Thus \(d,b\to\infty,\ b<u\log^3(3d)\), and \(N\ge c_-d/b\) gives \(N\to\infty,\ \log d=O(\log(2N)),\ \log b=o(N)\) and \(V/N\le2/c_-\).

For the boundary estimate one applies C0147 v45 (2) to each powered polynomial separately.
At \(r=e^{-2/d}\), the diagonal costs \(d\log(1/(1-r))\), the measure term \(2(d-1)m(F_i)=O(d)\) and the damping term \(d-1\).
The off-diagonal distances use the ordered pairs, so they contribute the nonpositive term \(-\log|\operatorname{disc}F_i|\).
Indeed damping gives \(|1-rz|\ge\sqrt r\,|1-z|\) for \(|z|\le1\), and reflection bounds the undamped factor below by the distance divided by the two exterior normalization factors.
Each normalization occurs \(2(d-1)\) times.
The bases match by inversion and conjugation.
With \(S_k\) the reflected power sums, the centered log smoothed at \(\sqrt r\) has squared norm \(\tfrac12\sum_{k\ge1}r^k|S_k|^2/k^2=O(d\log(2d))\) by that bound with \(1/k\).
The smoothed log minus the original has mean zero and is at least \((d/2)\log\sqrt r=-1/2\) by the same damping inequality.
Its absolute integral is at most one.
Including the two bounded means gives \(t\ll\sqrt{d\log(2d)}/b\) and \(t/N=O_{c_-}(\sqrt{\log(2d)/d})=o(1)\).
This uses the smoothing in C0858 v24 with no cyclotomic corrections, independently of the even lengths and larger degree scale of its projection theorem.

### Potential and radial inequality, lines 65–141

For \(|z|=e^{-v}\) and \(|a_i|=e^{-x_i}\) one has
\[
 e^{2G_i(z)}=1+\frac{(1-|z|^2)(1-|a_i|^2)}{|z-a_i|^2}.
\]
Alignment minimizes the denominator, giving exactly \(g(v,x_i)\) after taking half the log.
In exterior coordinates the same expression uses \((|y|^2-1)(|q|^2-1)/|y-q|^2\) in place of the fraction.
All depths in the majorants are unweighted occurrences, even at cancellations, so their sum is \(M+S\).

In C0855 v7 put the interval parameter equal to \(h/4\).
Only the potential calculation is used, which works for every such positive real parameter independently of any arithmetic realization.
The map \(J(z)=z+z^{-1}\) takes the exterior segment bijectively to \([a,B_*]\).
The square root normalized at infinity has upper values with signs \(-i,+i\) on the left and right intervals and is negative on the gap.
The jump of (7) gives the density
\[
 \frac{|y-\xi_h|}{\pi\sqrt{|(y^2-4)(y-a)(y-B_*)|}} .
\]
The coefficient at infinity gives unit total mass and the gap mean equalizes the two potential constants.
The exterior measure is just the lift of the right restriction, with no doubling or renormalization.
In (8) the factorization \(J(z)-J(r)=(z-r)(z-r^{-1})/z\) cancels the singular log against the exterior Green kernel.
The harmonic difference is zero on the circle and bounded at infinity.
The constant at infinity gives the log moment, and sweeping to the circle subtracts the source depth in (10).
The resulting probability has potential \(-L\) on the disk and slit in the reciprocal-distance convention.
This checks \(\int v\,d\sigma_h=L>0\), its mass bound and positive interior density, and \(g\sigma_h(x)=x\) on the entire slit including endpoints.

At \(y=2\cosh x\) the derivative \(2\sinh x\) cancels \(\sqrt{y^2-4}\).
The gap sign gives exactly the derivative on lines 92–94, positive up to \(2\cosh x=\xi_h\) and negative thereafter until the slit.
The right exterior sign is positive for \(x>h\).
Together with the contact values this gives strict positivity of \(\Psi_h\) off the slit for \(x>0\).
At zero differentiation under the integral is allowed by \(v\ge u\), with derivative \(\coth(v/2)\) for the kernel.
Thus the deficit in (A) is strictly positive with the displayed normalization.

On \([2u,4u]\) the gaps \(a-2,B_*-a\) are bounded below by positive constants.
After each affine substitution the endpoint singularities are dominated by a fixed multiple of \(1/\sqrt{r(1-r)}\) on \(0<r<1\).
This gives continuity of the gap mean, weak continuity of the lifted measures and continuity of \(L\).
The depth change on the right interval has uniformly bounded positive derivative and inverse derivative.
Integrating the endpoint majorant over subintervals gives the uniform \(O(\sqrt\delta)\) mass bound.
On compact positive ranges, capping the singular part \(-\log|x-v|\) at \(-\log\delta\) costs \(O(\int_0^\delta r^{-1/2}\,dr)=O(\sqrt\delta)\), with a continuous remainder.
This gives joint continuity through moving endpoints.
The ratio \(\Psi_h(x)/x\) extends continuously by (A) to zero and has positive minimum for \(0\le x\le h/4\).
At infinity \(g(x,v)\to v\) uniformly on the supports, so a common \(R_0>4u\) works in (B).

Write \(D\) for the product of disk factors at all the listed occurrences.
The congruence gives \(Z=GB/A=1+O(z^N)\), hence \(R=zZ'/Z=O(z^N)\).
Each simple logarithmic derivative pole is cleared by one factor, leaving modulus at most \(r/(1-r)\) per unit weight on radius \(r<1\), also the bound for bases of modulus at most one.
Extra factors have modulus at most one.
Applying the maximum principle to \(DR/z^N\) at \(r=e^{-1/N}\) gives \(|R|\le2eN(V+W)|z|^N/|D|\) inside, off the divisor.
This recovers the full exponent \(N\) from v25 (3) for \(R/z\).

At every nonexceptional \(h/2<v<h\) we have \(v\ge u>1/N\) eventually.
The circle encloses precisely the zero from \(X\) among the two main interior occurrences.
The period \((2\pi i)^{-1}\int R\,dz/z\) is \(1/b\) plus the integral count from \(B/A\), even for complex fits.
Its distance from the integers is \(1/b\), so \(\sup |R|\ge1/b\) there.
This verifies the extension of v26 (F) from its shorter interval directly, with no small budget assumption.
Its logarithmic cost is at most \(\log(2ebN(1+V+W))=O(\log(2N))\).
Neither v26's asymptotic degree estimate nor v27 enters.

Integration of (C) ignores finitely many depths and charges each occurrence \(x_i-\Psi_h(x_i)\), including points of the slit.
Thus (D) holds, for example with \(C_4=C_3+(1+6u)/\log2\), since \(M<6u\).
It yields \(P_0\ge1+d_0+c_2 S_0\).
Failure of an eventual uniform \(t\le C'P_0\) at the fixed bounds gives inputs with \(\mu\downarrow0\) and \(t/P_0\to\infty\).
Then \(P_0=o(N)\) since \(t=o(N)\), whence \(d_0+S_0=o(N)\) and \(S=NL+o(N)\).
All later subsequences preserve the assumed divergence of the ratio.

### The limiting measure, lines 143–192

Pass first to \(h\to h_*\) in the closed range, allowing either endpoint.
The masses of \(\lambda_N\) are bounded by \(2(M+S)/(uN)\).
By (B) and (D), \(\int_{x\ge R_0}x\,d\lambda_N\le2P_0/N\to0\), controlling both mass and moment there.
Weak compactness on \([u/2,R_0]\) applies after extracting convergent total masses and normalizing the restrictions if their limiting mass is positive.
A zero limiting mass gives the zero limit directly.
Restoring the tail preserves weak convergence and the moment limit.
On every compact subset of this interval disjoint from the limiting slit, \(\Psi_h\) eventually has a positive lower bound.
Testing there with continuous cutoffs and using (D) confines the support to \([h_*/2,h_*]\).
The moment tends to \(L_*\) since it is \((M+S-S_0)/N\).
No mass count near depth zero is needed.

For a nonnegative continuous test function \(\chi\) compactly supported in the open limiting slit, its support eventually lies inside the varying slit and a fixed distance above \(h/4\).
The omitted part of (C) after testing and dividing by \(N\) is \(O_\chi(S_0/N)\) by the bounded \(x\)-derivative from zero.
For the retained part, integration against length first gives a bounded continuous function of \(x\ge u/2\).
The integral from \(|v-x|<\delta\) is uniformly \(O_\chi(\delta(1+|\log\delta|))\), and the kernel stays bounded on the test support as \(x\to\infty\).
Hence the test passes to the limit despite the diagonal and exceptional radii.
The potential \(p=g\lambda_*\) is locally integrable in the open slit by the same bound, and the tests imply \(p(v)\ge v\) almost everywhere for length.

With \(\sigma=\sigma_{h_*}\), absolute continuity transfers this inequality to \(\sigma\).
Nonnegativity, symmetry and contact give
\(\int p\,d\sigma=\int x\,d\lambda_*=L_*=\int v\,d\sigma\).
Equality thus holds on a dense set reaching both endpoints by positivity of the interior density.
For an equality sequence \(v_n\to v\), Fatou gives \(p(v)\le\liminf p(v_n)=v\).
This direction is essential since \(\lambda_*\) need not initially be absolutely continuous.
The self-energy is consequently at most \(L_*\), and the mixed and \(\sigma\) energies are both \(L_*\).

Factoring the hyperbolic sines gives the minimum term and the positive series on lines 181–183, infinite on the diagonal.
Integrating the two decaying exponentials against \(2j\,dy\) from zero to the smaller depth gives exactly the \(j\)-th numerator.
For \(\eta=\lambda_*-\sigma\), the three energies bound the integral of \(g\) against \(|\eta|\otimes|\eta|\) by \(4L_*\).
Thus the signed expansion follows by domination, with every quadratic form a nonnegative integral of squares.
The minimum term alone gives \(\int_0^\infty\eta([y,\infty))^2\,dy\).
Its vanishing forces every positive tail to vanish by left continuity, and no mass at zero is possible.
The difference energy is at most \(L_*-2L_*+L_*=0\), proving \(\lambda_*=\sigma\).

### The inner circle and the annulus, lines 194–258

On \(x\ge u/2,\ 0<v\le u/4\), \(g(v,x)/v\) is the average of the first-variable derivative over the interval from zero to \(v\).
That derivative is the half-sum of \(\coth((x\pm v)/2)\), tending uniformly to one as \(x\to\infty\).
Thus the quotient extends continuously to \(v=0\) and to the compactified \(x\)-endpoint.
Choose \(8\kappa<\Psi_{h_*}'(0+)\) and then \(0<T<u/4\) so the change from \(v=0\) integrated against any \(\lambda_N\) costs at most \(2\kappa\) for \(v\le T\).
Weak convergence at zero costs at most another \(2\kappa\) eventually.
This gives (E) simultaneously down to zero.

For (F) the weights over **all** linear factors have absolute sum \(V+W\).
On the boundary the derivative terms split by sign and side of the circle into four groups and a constant.
For a root \(a\), the two formulas use \((1-\mathcal C(z/a))/2\) for \(|a|\ge1\) and \((1+\mathcal C(a/z))/2\) for \(|a|<1\), where \(\mathcal C(q)=(1+q)/(1-q)\).
In the latter case conjugate on the boundary.
After division by \(N\), removal of signs and conjugations gives five rational functions \(Z_l\) of nonnegative real part with nonnegative constants summing to at most \((V+W)/N\).
Cauchy–Schwarz bounds \(\max(1,|R/N|)^2\) by \(1+5\sum_l|Z_l|^2\le\prod_l|1+\sqrt5 Z_l|^2\).
Jensen on the zero-free factors, allowing boundary poles, and concavity give the stated \(5\log(1+(V+W)/N)\) allowance.
This and the bounded Poisson kernel for \(s\ge T/2\) give the needed uniform bound on \(U\).
Clearing the distinct disk poles of \(R/(Nz^N)\) gives a holomorphic rational function in the disk.
Its log modulus lies below the Poisson extension of its boundary log by factorization, since interior zeros subtract Green functions.
The positive part majorizes the boundary log.
Undoing the factors and then allowing all repetitions proves (F), retaining the prefactor \(N\).

On \([T/2,T]\), depths below \(T/4\) have kernel \(O_T(x)\).
For \(T/4\le x<h/4\) the uniformly integrable log singularity costs \(O_T(1)=O_T(x)\) after integration in \(v\).
Averaging and omitting finitely many depths give \(v_0\) as required, also when the shallow list is empty.
On \(\Sigma\) the bound for \(\log|R|\) is \(\log N+O_T(1+S_0)-4\kappa Nv_0\), at most \(-\kappa TN\) eventually.
This is small enough to force the normalized period in \(b^{-1}\mathbb Z\) to be zero since \(\log b=o(N)\).

The mean of \(u_Z\) on this circle is \(\sum_{i\in I}\alpha_i(x_i-v_0)\), and the \(v_0\) term vanishes by that period.
The whole signed depth sum is \(\mu+m(B)-m(A)\).
Removing \(J\) costs at most \(S_0\), since \(v_0<h/4\) and \(|\alpha_i|\le1\).
The oscillation is at most \(2\pi\sup_\Sigma|R|\) by local differentiation, proving (G).
For \(x>v_0\) the second derivative in line 251 is nonnegative by decrease of \(\operatorname{csch}^2\) on the positive axis.
Convexity and the value zero at zero bound the contributions from \(v_0<x_i<h/4\) by \(O_T(S_0)v/v_0=o(N)v\).
The remaining inward points, including equality at \(h/4\), obey (E).
This yields (H) on the entire annulus without an angular separation or minimum radial spacing condition.

### The Green identity with inward points present, lines 260–325

The finite set of points indexed by \(J\) lies strictly outside \(\Sigma\), so \(U_1\) is harmonic on a neighborhood of its closed inner disk.
The choice of radius and the maximum principle give \(U_1=O_T(1+S_0)=o(N)\) there.
For each fixed input the closed band \(\kappa\le U_1/(Ns)\le2\kappa\) is compact in the punctured disk off \(J\).
The ratio tends to zero at zero, diverges at each point of \(J\), and diverges uniformly at the circle since \(U_1\ge1\).
At a critical point with value \(v\) in the band, \(U_1-vNs\) is a nonconstant harmonic function on the connected punctured region by its singularity at zero.
Its first nonzero homogeneous term is \(\Re(c z^m)\) in coordinates centered at that point, \(m\ge2,\ c\ne0\).
The gradient has leading magnitude \(m|c|r^{m-1}\), and division by \(Ns\) scales this by a positive constant with error \(O(r^m)\).
Hence critical points are isolated and their closed set in the band is finite.
A regular \(\theta\in(\kappa,2\kappa)\) exists for each input.

The inner disk belongs to the positive component since \(s\ge T/2\) there and \(\theta\ge\kappa\).
The same endpoint bounds exclude the unit circle and \(J\) from its closure.
The compact regular level is locally a single smooth arc separating signs, so a finite chart cover gives finitely many boundary components.
All are in \(0<s<v_0\) with strictly negative outward derivative.
The only singularity of \(g_0\) inside is the unit pole at zero.
On an excised circle of radius \(r\), the normal points toward zero, \(\partial_{\mathbf n}g_0=1/r+O(1)\), and the integral of \(g_0\partial_{\mathbf n} f-f\partial_{\mathbf n}g_0\) tends to \(-2\pi f(0)\).
This verifies (I), with ordinary area and the indicated positive probability by taking \(f=1\).
Using \(f=U_1\) gives
\[
 N\int s\,d\omega=\frac{U(0)+\sum_{i\in J}x_i}{\theta}
 \le\frac{U(0)+S_0}{\kappa}.
\]
It would be invalid to reproduce a Green function with an inward pole this way.

In the outer portion, (F) and (H) leave exponent at most \(-(3\kappa-\theta)Ns\le-\kappa Ns\).
The stated \(f_0\) is zero on the negative half-line, \(y^3/3\) on \([0,1]\), and \((y-1)^2+(y-1)+1/3\) above one.
It is convex and \(C^2\) with the required lower bound.
Compactness of the divisor-free circle and the extra unit in \(B_0\) make the outer expression zero on a neighborhood of \(\Sigma\).
The zero extension thus removes all inward singularities and is \(C^2\) near the closure, which stays away from \(J\).
Local logarithms give \(\Delta u_Z=0\) and \(|\nabla u_Z|=|R/z|\) in the outer part.
At most one of the two second derivatives of the cutoff contributes, so \(\Delta f\le2|R/z|^2\) there and \(\Delta f=0\) in the inner disk.
Since \(f(0)=0\) and \(g_0\le s\), (I) bounds \(\int (|u_Z|-B_0-1)_+^2\,d\omega\) by
\[
 2N^2\int_0^1\log(1/r)r^{2\kappa N-1}\,dr
 =\frac{2N^2}{(2\kappa N)^2}=\frac1{2\kappa^2}.
\]
Thus \(\int |u_Z|\,d\omega\le B_0+1+1/(\sqrt2\kappa)\).
This uses single-valued real log moduli only and allows holes.

### Reflection, last coefficient and arithmetic loss, lines 327–368

Each original interior factor contributes its reflected log minus \(G_i\).
With the signs of \(Z\) this gives exactly \(\log|O|=u_Z+\log|H_\circ|+\sum_i\alpha_iG_i\).
At a circle base the inequality \(\sqrt r|1-\gamma\zeta|\le|1-r\gamma\zeta|\le2\) for \(1/2\le r<1\) gives integrable domination of the logs.
Poisson reproduction passes to the limit at each disk point, also when a circle factor occurs in the denominator.
Consequently the Poisson extension of the absolute boundary log of \(A/B\) majorizes \(|\log|H_\circ||\) and has \(\omega\)-mean \(d_0\).
The \(J\) terms cost at most \(S_0\) by harmonic reproduction.
The \(I\) terms cost at most \((1-3\kappa)N\int s\,d\omega\) by (H).
Together with (G) and the threshold estimate this proves (J).

For the last row of \([I\ T_j(O)]\), restriction to the common kernel of the earlier rows gives its distance to their span by complex Hilbert space duality.
Reversing the entries in both blocks of a row difference produces \(D,T_j(O)D\) with \(D(0)=1\) and every such \(D\) occurs.
Conjugation for the dual norm preserves distance.
This proves the formula used at line 346 for the full disk germ.
The quotient \(C(z)\) in line 348 is holomorphic at zero by the imposed vanishing and elsewhere throughout the disk by reflection.
The regularized log has Laplacian \(2\varepsilon |C'|^2/(|C|^2+\varepsilon)^2\).
The majorant follows from the squared triangle bound and \(e^{2(j-1)s+2|\log|O||}\ge1\), also for its \(\varepsilon\) term.
The squared polynomial moduli are bounded by their Poisson extensions from the circle by Cauchy–Schwarz.
These harmonic majorants reproduce under (I) and their values at zero sum to at most one by coefficient orthogonality.
Concavity then gives \(\tfrac12\log(2+\varepsilon)\).
Passing to zero in this bound for each pair before taking the supremum yields
\[
 \log\rho_j(O)\le (j-1)\int s\,d\omega+\int|\log|O||\,d\omega+\tfrac12\log2.
\]
There is no need for convergence of a singular boundary log of \(C\).
At \(j=\lceil V\rceil\) we have \(j-1\le V\le2N/c_-\), even if \(j>N\).

For C0917 v87 the entries are \(X,Y\), both with weight \(1/b\).
The denominator mean is \(\bar q=m(Y)/b=\mu\), the total weighted degree is \(V\), and \(\mathcal R=b^{-2}\log|\operatorname{Res}(X,Y)|\ge0\) by coprimality and integrality at the actual degrees.
I checked the finite-length lower bound as follows.

* For fixed smoothing the normalized analytic multipliers of v87 satisfy \(B=OA,\ |A|^2+|B|^2=1\) on the circle in its notation.
  The row times its adjoint is an invertible positive contraction whose leading principal determinants are \(e^{-2j(\bar F-\bar q)}J_j(O)^2\) by triangularity.
  Schur complements make these determinants nonincreasing.
  The full multiplication identity uses \(A/B+\overline{B/A}=1/(\bar A B)\), with analytic \(1/B\) acting first.
* With \(L=T(\beta)\), \(M=-T(\alpha)^*\) in that proof, the missing negative modes contribute \(+\sum_{l\ge1}\beta_{i+l}\overline{\alpha_{k+l}}\) to entry \((i,k)\) of \(LM-ML\).
  The exponential decay for fixed smoothing makes both the path derivative and the path minus identity absolutely summable in the entries, uniformly along the path.
  The extended compressions therefore converge in norm with uniformly convergent inverses for large sizes.
  The integrated real trace counts coefficient \(n\) exactly \(n\) times and gives \(2[p-F,q-F]\) for the limit of the log determinant.
  Taking the square root and using monotonicity gives the lower estimate at each fixed \(j\).
* At damping \(e^{-s}\) the Poisson evaluation uses the conjugate damped base, hence \(e^{-2s}\) in each crossed distance.
  The same reflected distance inequality as above costs at most \(s\) per unweighted pair.
  In v87 (10) the loss is \(V_P\bar q+sV_PV_Q\), and the \(V_P\bar q\) term cancels in (11).
  The log Euclidean norm \(F_s\) converges uniformly by absence of common circle zeros, the finite matrices converge entrywise, and finite subsums give lower semicontinuity of the nonnegative energy.
  Smoothing is removed only after the finite-length inequality.
  Reverse column distances multiply to \(J_j\) and truncation makes the minima nondecreasing.

In v87 notation \(\bar F-\bar q\ge t\) by domination of the maximum by the Euclidean norm.
Dropping the nonnegative energy and half resultant in (2) and dividing by \(j\) gives, with \(\theta_j=V/(2j)\le1/2\),
\[
 \log\rho_j(O)\ge(1-\theta_j)t-\theta_j\mu
 \ge (t-\mu)/2 .
\]
This retains the denominator loss and needs no integrality of the reflected series.
Consequently \(t\le2\log\rho_j(O)+\mu\ll1+S_0+d_0\ll P_0\) on the extracted subsequence, a contradiction.
Even constants obtained after extraction suffice, since any failure of a uniform bound produced a sequence with ratio tending to infinity.
An eventual \(t\le C'P_0\) gives (11) with \(c_1=1/C'\), \(C_1=C_4\).
The proof is qualitative in these constants and gives no such \(t\)-gain for \(S\) alone.

### Determinant and summed bounds, lines 370–418

Set \(P=W_NW_N^*>0\) in this calculation.
Its eigenvalues \(\lambda>0\) give the eigenvalues \(\lambda/(1+\lambda)\) of \(K\).
Both Taylor matrices are invertible triangular and \(T_N(G)=D_NW_N\) in the truncated polynomial ring.
Moving the first \(W_N^*\) in \(I+W_N^*D_N^*D_NW_N\) to the end is similarity by this invertible factor, and the same interchange gives the denominator \(\det(I+P)\).
Right division by \(I+P\) gives \(I-K+D_N^*D_NK\).
Similarity by \(K^{1/2}\) gives the Hermitian matrix of (12), strictly positive since \(I-K>0\).
No commutation of \(D_N^*D_N\) with \(K\) is used.
The determinant is the **squared** volume ratio.
This proves (12) also for arbitrary such factorizations of germs.

The top \(N\) singular values of \(\operatorname{diag}(I,D_N)\) have product \(\prod_i\max(1,s_i(D_N))\), since the first block supplies \(N\) ones.
The order-\(N\) exterior norm therefore controls the gain of the column graph.
In C0917 v86 (9) the analytic multiplier with log modulus \(-\mathcal P(\log^+|O|)\) and its product with \(O\) are contractions after truncation by circle orthogonality at radii increasing to one.
The first determinant has modulus \(e^{-Nt}\), so the inverse contributes exactly \(Nt\) to the positive log singular sum.
This gives \(\Delta_N\le Nt\) with the positive boundary part alone.

For each length \(j\), coercivity gives a minimizing \(B\), and \(A=T_j(G)B\) has constant one and degree below \(j\).
The coefficient norm, circle orthogonality and log concavity give \(H_{A,B}\le\log\rho_j(G)\).
Throughout \(\lceil N/2\rceil\le j\le N\), use (11) with the single fixed triple \(c_-/2,c_+,2\).
This gives a common \(c_6>0\), and replacing \(jL\) by \((j-1)L\) only weakens the bound.

For smaller \(j\ge2\) it is the **finite** v25 (5) that is needed.
There the level logarithm is at most \(1+\log(100ebj(1+V+W)(j+q+1))\).
Here \(W\le2j-2,\ q\le2d+2N,\ V=O(N)\), hence the cost including \(M\) is uniformly \(O(\log(2N))\) even if \(V/j\) is large.
The level has length at most \(8(j-1+q)\) by the two projections of its cleared equation of degree at most \(2(j-1+q)\).
With (3) and the threshold of v25, each absolute normalized period is less than \(1/b\).
Vanishing around each hole suffices by constancy of winding on the complementary components.
The disk sweep and global potential bound of C0855 v7–v8 bound the integral of each Green term against the exterior equilibrium restriction by its source depth.
This gives \((j-1)\mathcal L_b(E)\le S+O(\log(2N))\) with \(S\le2\log\rho_j(G)\).
At \(j=1\), \(\rho_1(G)=\sqrt2\).

For clarity the cut value in this application equals \(L\) at each input.
The joining segment pairs the two indices, hence is feasible with the disk.
Filling bounded holes leaves capacity unchanged by maximizing each Vandermonde variable on the boundary.
A missed intermediate circle in the filling would have signed index difference \(-1\), forbidden modulo \(b\ge2\).
Thus the filling meets every radius of the slit.
Selecting the least angle on each radius is Borel by compactness of the angular sublevel projections.
Transport \(\sigma_h\) to those points as a measure \(\tau\).
Distances increase weakly, so the exterior Green energy is at most \(L\), and the log moment stays \(L\).
The swept density is bounded by the aligned value \(\int\coth(v/2)\,d\sigma_h(v)<1\) from (A).
The circle probability plus \(\tau\) minus its sweep is therefore a probability on the filling.
Its energy is at most \(0-2L+L=-L\) in the reciprocal-distance convention.
This proves the reverse capacity bound directly for the signed orders, so \(\mathcal L_b(E)=L\).
It also gives the one-ray parity comparison for the two positive branches at order two.

Reverse Gram–Schmidt on the columns of the graph at length \(N\) leaves exactly the \(j\)-term pair after removing \(N-j\) leading zeros in each block.
This proves \(\log J_N(G)=\sum_{j=1}^N\log\rho_j(G)\) for the germ alone.
The sum of \(j-1\) is \(N(N-1)/2\), and at least \(N/2\) terms receive \(c_6t\) before division by two.
The resulting lower bound has leading term \(E_N=N(N-1)L/4\), gain \(c_6Nt/4\), and loss \(O(N\log(2N))\).

I checked the upper side of C0858 v23 (2) for the exact signs, \(b\ge2\) and \(\ell=h/2\).
The comparison square root \(v\) has **two positive branches** of depths \(h,\ell\).
The sum over the sheets in v22 at order two gives the row distance bound \(r_k\le\sqrt2 e^{k C_2}\), with no pole penalty.
The vanishing of the first \(k\) coefficients cancels the Green pole and the two boundary values cancel cross terms.
The Green sum is \(-\log|z|\) in the base disk coordinate.
The odd difference in v21 has constant \(-2C_2\) at the exterior infinity after the leading log.
Its regular levels give capacity logarithm tending to \(2C_2\), and the Dirichlet integral comparison on the split sheets of a thickened competitor gives \(\log\operatorname{cap}H\ge2C_2\) on removing the level and thickening.
The parity comparison just checked gives \(2C_2=L\).
Consequently \(\log J_N(v)-(N/2)\log2\le E_N\), and inversion costs \(N(h+\ell)/2\le Nh\).

In v23 the upper minus lower jump for \(w\) is \(-2i\sin(\pi/b)\) times the common modulus of the two boundary values.
Both endpoints have integrable singularities of order at worst \(1/2\).
Reversing the rows leaves a contraction plus a signed positive moment matrix with weight \(x^{i+j-N}\).
The comparison of the moduli for \(1/b\le1/2\) bounds this positive matrix by that of \(1/v\).
For \(R=Nh\) the trace bound \(2\sinh R\) suffices when \(R<1\).
Otherwise projection onto the first \(m=\lceil8R\rceil\) powers of the index costs \(m\le9R\) plus tail at most \(3Re^R(eR/m)^{2m}\le R\) when \(m<N\), and \(N\le9R\) suffices otherwise.
The clipped eigenvalue sum is at most \(10R\).
The contraction changes singular values by at most one, costing \(10R\) in positive log sum.
The two signs of the singular logarithms are controlled using the section and its inverse.
The scalar estimate in the proof of (6a) charges half the sum of their clipped absolute values, at most another \(10R\) for the normalized graph log.
The two transfers and the inversion therefore cost at most \((20+1+20)Nh\).
This verifies
\(\log J_N(w)\le E_N+N(\log2)/2+41Nh\)
without a \(\log b\) loss on this side.
Subtracting gives (K) with \(c_4=c_6/4\) and \(C_5\) depending only on \(u,c_-,c_+\).

### What the estimates imply, lines 420–430

The divergence uses C0917 v41 with \(p=2,\ a=b\) and both corrections equal to one.
The fixed bound is \(M_0=6u<(\log2)/8\), the negative exterior base squares to the positive one, and a nontorsion divisor survives.
For \(b=2^k\) the powered characteristic coefficients agree modulo \(2^{k+1}\) and reversal and division preserve the congruence to one for the ratio.
In the binomial series the multiplier of the \(l\)-th power of \((X/Y-1)/2^{k+1}\) has valuation \(l-v_2(l!)\ge1\) for \(l\ge1\).
At odd primes coefficient recursion divides by a unit.
Thus \(G\in1+z\mathbb Z[[z]]\) to all orders as needed for v41.
The argument for (11) uses only the resultant sign at the reflected comparison step.

I checked the interfaces of the divergence proof.
Under bounded normalized cost the deletion count in C0917 v29 (A) is independent of the later fixed rank.
At the first surviving order \(n\), the presence of a label with depth at least \((\log b)/(10n)\) gives \(D=n/\log b\ge1/(10M_0)>1\), and (18) puts each further fixed rank within \(O_T(D)\).
C0917 v28 (2) holds at this fixed rank and its (3), (6) allow bounded earlier exponent mass and interpolation through \(2n\).
With \(m=\lfloor\sqrt{nD}\rfloor\) one has \(m/D\to\infty\), \(m/n\to0\).
Removing earlier harmonics leaves just the translated coefficients through \(n+m-1\).
For a fixed cutoff \(0<\alpha<1\), removing shallow terms costs at most \(2M_0 b^{\alpha(1+m/n)-1}=o(1)\).
The differentiated cutoff has bounded kernel integral by two differences, and each retained disk logarithmic derivative has boundary integral of its modulus one.
Thus v41 (8) realizes the required real pair with the exact weight \(1+l/n\) at translated order \(l\), at most \(M_0D/\alpha\) Blaschke factors and pole mass at most \(M_0\).
At scale \(R=o(D), R\ge1\), the threshold \(v_-n/R\) exceeds any fixed multiple of \(\log b\) eventually on each fixed rectangle.
At \(R=D\) it exceeds \(\log b\) by a fixed factor for \(v_->1\).
These are the two uses of v34 (2).
For \(v_+<1\) one may instead take \(\alpha>v_+\) with the same coefficients, as permitted by v40.
The bound in v40 (4) is independent of the fixed multiple of \(D\).
One chooses a rank beyond that bound plus the deletion count and only then a multiple containing the rank, which gives the contradiction in v41.

The uncorrected cost dominates the infimum in v41 (3).
The bound \(|X-Y|\le 2|Y|\max(1,|X/Y|)\) almost everywhere therefore gives
\[
 t\ \ge\ m(X-Y)/b-\mu-(\log2)/b\ \longrightarrow\ \infty .
\]
On the other hand, (K) gives only
\[
 c_4t-C_5\log(2N)\ \le\ \Delta_N/N\ \le\ t .
\]
At the scale \(Nt\) the lower error is \(C_5\log(2N)/t\), which need not vanish from the divergence assertion.
Even an \(O(N)\) upper bound for the log determinant \(2\Delta_N\) would give only \(t=O(\log(2N))\) here.
An \(O(N)\) lower loss with positive uniform coefficient together with that upper bound on the same subsequence would force \(t=O(1)\), contradicting divergence.
No such pair of improvements is proved.

The v24 control has a genuine denominator at three, \(h\to0\) at its chosen powers and a nonintegral germ despite the long prefix.
The exact denominators \(3^{2vb},3^{vb}\) there preclude integral extraction since \(3^{vb}Y\) is integral and \(3^{vb}X\) is not.
It supplies no resultant floor here.
Extra cyclotomic products preserve the v41 power relation but can change the degrees, reflected germ and graph.
I read the last comparison as a limitation of the supplied arguments, with no universal impossibility claim about further arithmetic methods.
The full contract allows much more than a single exterior conjugate.

### Source completeness and scope of reliance

I found adequate source evidence for the substantive uses above.
I accept the following established inputs at statement and applicability depth, without a new full audit of their original proofs.

* I used the [Salem convention](../literature/Smy08/Yin_U003.md#smy08-salem-number), [Den09](../literature/Den09/Yin_U001.md#mahler-measure) for Haar probability and total log measure, [Hay59, Part I, §1.2, (1.2)](../literature/Hay59/Yin_U001.md#hay59-u001) for centered Jensen with boundary zeros, and the [ABR01 disk formulas](../literature/ABR01/readme.md#selected-poisson-attribution) for continuous harmonic reproduction.
  I checked [ABR01, p. 4, (1.1)–(1.2)](../../literature/pdf/ABR01.pdf#page=12) and the displayed derivation for smooth bounded open sets, outward normals and \(C^2\) data near the closure of the excised domain.
* I checked [Vou96, pp. 3–4, Corollary 2](../../literature/pdf/Vou96--arxiv-v1.pdf#page=4) for \(d\) times absolute logarithmic height and [MP10, Theorem 1.1(ii), p. 184](../../literature/pdf/MP10.pdf#page=2) for the integral companion matrix at exponent parameter \(k+1\).
  The extraction at two is the witness-one case identified in C0917 v25, with the local valuation check above.
* I checked [Saff, Saf10 v1, p. 172, proof of Lemma 1.7 and Theorem 1.9](../../literature/pdf/Saf10--arxiv-v1.pdf#page=8) for weak compactness of probabilities on a compact set and the capacity convention.
  Here the compact interval has a countable dense family of continuous tests in the uniform norm, so compactness gives subsequence extraction.
  For lines 106–110 and 157–191 I checked Terence Tao, *An Introduction to Measure Theory*, preliminary edition, [Corollary 1.4.47 and Theorem 1.4.49, pp. 110–111](../../literature/pdf/Tao11--author-preliminary.pdf#page=126) and [Theorem 1.7.15, pp. 200–201](../../literature/pdf/Tao11--author-preliminary.pdf#page=216).
  The kernels are nonnegative Borel functions on products of finite measures or with length measure, and the signed uses split into absolutely integrable parts as verified above.

After my own checks I compared the following earlier findings at their actual bindings.

* [R1530](Yin_R_G1530_v1.md#finding) covers C0855 v7, including the two-interval and sweep attributions to SS25 and Saf10.
  [R1653](Yin_R_G1653_v1.md#finding) covers the v25 derivative, periods, equilibrium, arithmetic and Salem cut.
  [R1654](Yin_R_G1654_v1.md#finding) covers v26 (F) before averaging.
  The v26 proof through line 244 still matches its reviewed SHA-256 `BA7007CAA564CECF852EA8A72FDAAE409278F660F19571785FDABF2E7BF65F89` after the appended assessment.
  The interval extension also agrees with the scoped check in [R1655](Yin_R_G1655_v1.md#finding).
* [R1626](Yin_R_G1626_v1.md#finding), [R1628](Yin_R_G1628_v1.md#finding) and [R1647](Yin_R_G1647_v1.md#finding) cover the reflection and contractions, weighted bound and derivative and row arguments respectively.
  I checked the current passages with their qualifications on the additive loss and vanishing order.
  The finite compression proof in v87 supplies the determinant limit locally, with the DIK13 attribution checked in R1628.
  The annular restriction and cutoff in v28 require the separate checks above.
* [R1630](Yin_R_G1630_v1.md#finding) covers the signed slit bound, two positive comparison branches, Green constant, parity and exterior norm sources including Tro22, Propositions 2.34 and 2.36.
  The v23 and v22 proofs before assessment match its two candidate hashes.
  [R1631](Yin_R_G1631_v1.md#finding) covers the full power smoothing and the one-prime comparison.
* The 13,546-byte v41 proof through line 240 matches the digest in [R1563](Yin_R_G1563_v1.md#finding).
  I rely on that independent coverage for the underlying interpolation, fixed-rank, angular and meromorphic results at its recorded inputs and source limits, after checking the uses in v41.
  I did not repeat every upstream proof in that chain.
  Divergence enters the final test alone.

For adoption the responsible decision would need to select the fixed statement, all seven argument sections from the radial estimate through the final test, their actual dependencies at the scopes below and this finding.
The comparison with the one-prime examples supplies no premise of the lower estimate.
I found no circular dependency or need for substantive repair.
This finding covers no subsequent substantive revision or Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C0858 v28 statement](../../claims/Yin_C_G0858_v28.md#statement) | Entire candidate, all quantifiers, normalizations, moving lengths, complex fits, (11), (12), (K) and final implications. |
| [Finding](#finding) | [Radial estimate](../../claims/Yin_C_G0858_v28.md#slack) | All occurrences, equilibrium, strictness, continuity, both tails, periods, (A)–(D) and contradiction sequence. |
| [Finding](#finding) | [Limiting depths](../../claims/Yin_C_G0858_v28.md#depths) | Mass, first moment, moving support, tested inequality, dense equality, endpoint bounds and strict energy argument. |
| [Finding](#finding) | [Inner circle](../../claims/Yin_C_G0858_v28.md#collar) | Uniform margin, Poisson bound, radius selection, signed count, mean, oscillation, convexity and (E)–(H). |
| [Finding](#finding) | [Green domain](../../claims/Yin_C_G0858_v28.md#domain) | Compact band, regular value, component, holes, normals, (I), cutoff and constant in the second moment bound. |
| [Finding](#finding) | [Reflected minimum](../../claims/Yin_C_G0858_v28.md#transfer) | Reflection signs, two point sets, (J), row formula, regularization, actual weighted resultant and uniform conclusion of (11). |
| [Finding](#finding) | [Graph volumes](../../claims/Yin_C_G0858_v28.md#volume) | Complete (12), positivity, upper norm, both length ranges, radial comparison, summation, constants and (K). |
| [Finding](#finding) | [Remaining comparison](../../claims/Yin_C_G0858_v28.md#test) | Divergence, normalized losses, common subsequence implication, control examples and limits for Lehmer. |
| [Finding](#finding) | [C0858 v25 sections](../../claims/Yin_C_G0858_v25.md#cuts) | Winding condition, coefficient basis, complex minimum and graph volume. |
| [Finding](#finding) | [C0858 v25 arithmetic inputs](../../claims/Yin_C_G0858_v25.md#powers) | Full lists and dyadic window, with the length bounds checked directly for v28. |
| [Finding](#finding) | [C0858 v25 derivative](../../claims/Yin_C_G0858_v25.md#derivative) | (3) for complex entries with all repeated interior factors. |
| [Finding](#finding) | [C0858 v25 periods](../../claims/Yin_C_G0858_v25.md#periods) | Finite (5), length, threshold and unweighted charge for every shorter length at least two. |
| [Finding](#finding) | [C0858 v25 powers](../../claims/Yin_C_G0858_v25.md#arithmetic) | Dyadic crossing, degree comparison and boundary norm, at the variable lengths here. |
| [Finding](#finding) | [C0858 v25 minima](../../claims/Yin_C_G0858_v25.md#integral) | Complex minimizing pair and uniform smaller-length lower estimate only. |
| [Finding](#finding) | [C0858 v25 Salem comparison](../../claims/Yin_C_G0858_v25.md#concentration) | Exact signed cut value at each crossing, independent of the asymptotic cost formula. |
| [Finding](#finding) | [C0858 v26 radial estimate](../../claims/Yin_C_G0858_v26.md#rate) | (F) before averaging and extension to the open Salem slit with arbitrary measure budget. |
| [Finding](#finding) | [C0855 v7 equilibrium](../../claims/Yin_C_G0855_v7.md#energy) | Finite-energy probability, global potential inequality and comparison on compact sets containing the disk. |
| [Finding](#finding) | [C0855 v7 intervals](../../claims/Yin_C_G0855_v7.md#intervals) | (7), density, gap mean, differential signs and endpoints at parameter \(h/4\). |
| [Finding](#finding) | [C0855 v7 disk](../../claims/Yin_C_G0855_v7.md#disk) | (8)–(11), single lift, log moment, contact, sweep and derivative. |
| [Finding](#finding) | [C0855 v8 disk](../../claims/Yin_C_G0855_v8.md#disk) | Circle decomposition, global bound and moment for the cut in v25 (5). |
| [Finding](#finding) | [C0855 v8 projection](../../claims/Yin_C_G0855_v8.md#radial) | Filled radii, measurable selection and Green energy for the signed pair and the order-two comparison. |
| [Finding](#finding) | [C0855 v9 kernel](../../claims/Yin_C_G0855_v9.md#variation) | Fixed-radius distance formula only. |
| [Finding](#finding) | [C0858 v24 Salem data](../../claims/Yin_C_G0858_v24.md#salem) | No extra products, degree preservation, full powers, signs and reflection. |
| [Finding](#finding) | [C0858 v24 smoothing](../../claims/Yin_C_G0858_v24.md#discriminant) | (9b) for two simple integral lists independently of section length. |
| [Finding](#finding) | [C0147 v45](../../claims/Yin_C_G0147_v45.md#energy) | (2), ordered discriminant and \(r=e^{-2/d}\) for each actual power. |
| [Finding](#finding) | [C0917 v86 reflection](../../claims/Yin_C_G0917_v86.md#reflection) | Positive constants, disk germs and boundary logarithms including the complex fit. |
| [Finding](#finding) | [C0917 v86 minimum](../../claims/Yin_C_G0917_v86.md#least-squares) | Coercive finite coefficient objective with constant one. |
| [Finding](#finding) | [C0917 v86 analytic proof](../../claims/Yin_C_G0917_v86.md#outer) | Circle zeros and poles, Poisson majorants, exterior norms and positive-part side of (9). |
| [Finding](#finding) | [C0917 v79 groups](../../claims/Yin_C_G0917_v79.md#actual) | Constant and four signed radial groups underlying v94 (7). |
| [Finding](#finding) | [C0917 v94 discrepancy](../../claims/Yin_C_G0917_v94.md#discrepancy) | Real-weight pole removal, (5) and regular-level reasoning with the modified set of exclusions. |
| [Finding](#finding) | [C0917 v94 weights](../../claims/Yin_C_G0917_v94.md#real-weights) | Rational derivative, signed real log modulus and separate use of distinct poles and repeated factors. |
| [Finding](#finding) | [C0917 v94 Green identity](../../claims/Yin_C_G0917_v94.md#green) | (6) on the excised smooth domain, area normalization and (7) for all weights. |
| [Finding](#finding) | [C0917 v94 reflection](../../claims/Yin_C_G0917_v94.md#transfer) | Pointwise identity and boundary majorant only, with inward poles handled separately. |
| [Finding](#finding) | [C0917 v94 last row](../../claims/Yin_C_G0917_v94.md#row) | (10) for complex coefficients and the regularized log estimate at the different length. |
| [Finding](#finding) | [C0917 v87 entries](../../claims/Yin_C_G0917_v87.md#weighted-entries) | Two coprime integral entries, weights \(1/b\), actual degrees, means and resultant. |
| [Finding](#finding) | [C0917 v87 bound](../../claims/Yin_C_G0917_v87.md#energy) | Lower side of (2) and (4) at \(j=\lceil V\rceil\) with the full denominator loss. |
| [Finding](#finding) | [C0917 v87 smooth proof](../../claims/Yin_C_G0917_v87.md#smooth) | Normalized compression, factorization and finite monotonicity. |
| [Finding](#finding) | [C0917 v87 limit](../../claims/Yin_C_G0917_v87.md#commutator) | Decay at fixed smoothing, trace sign, finite compression convergence and factor two. |
| [Finding](#finding) | [C0917 v87 evaluations](../../claims/Yin_C_G0917_v87.md#arithmetic) | (9)–(11), actual-degree cross comparison, smoothing limit and circle zeros. |
| [Finding](#finding) | [C0917 v87 minima](../../claims/Yin_C_G0917_v87.md#minima) | (12) and monotonicity by reverse column distances for arbitrary germs. |
| [Finding](#finding) | [C0858 v23 slit](../../claims/Yin_C_G0858_v23.md#statement) | Upper side of (2) for the signed pair at \(\ell=h/2\), every length and order in use. |
| [Finding](#finding) | [C0858 v23 normalization](../../claims/Yin_C_G0858_v23.md#slit) | Signed quotient, positive square root, baseline, \(E_N\) and depth scale \(Nh\). |
| [Finding](#finding) | [C0858 v23 jumps](../../claims/Yin_C_G0858_v23.md#jump) | Reversal, contraction, endpoint integrability and positive order against the reciprocal square root. |
| [Finding](#finding) | [C0858 v23 trace](../../claims/Yin_C_G0858_v23.md#trace) | Trace, polynomial projection and clipped count for the comparison and inverse matrices. |
| [Finding](#finding) | [C0858 v23 volumes](../../claims/Yin_C_G0858_v23.md#volumes) | (6a)–(6b), signs, graph normalization and upper error 41. |
| [Finding](#finding) | [C0858 v22 Green functions](../../claims/Yin_C_G0858_v22.md#green) | Order two with two distinct positive branches and unit poles over zero. |
| [Finding](#finding) | [C0858 v22 fiber sum](../../claims/Yin_C_G0858_v22.md#mean) | Ramification, orthogonality and boundary mean for two sheets. |
| [Finding](#finding) | [C0858 v22 rows](../../claims/Yin_C_G0858_v22.md#rows) | Upper row bound in (1a) for the positive comparison root. |
| [Finding](#finding) | [C0858 v22 specialization](../../claims/Yin_C_G0858_v22.md#specializations) | Order-two identification with the positive double cover. |
| [Finding](#finding) | [C0858 v21 Green constant](../../claims/Yin_C_G0858_v21.md#green-constant) | Equation (1) at the two real exterior points in the reciprocal coordinate. |
| [Finding](#finding) | [C0858 v21 descent](../../claims/Yin_C_G0858_v21.md#capacity) | Odd Green difference, zero set and exterior parity condition. |
| [Finding](#finding) | [C0858 v21 levels](../../claims/Yin_C_G0858_v21.md#levels) | Odd difference, flux, compact limit and normalization of the level capacities. |
| [Finding](#finding) | [C0858 v21 competitors](../../claims/Yin_C_G0858_v21.md#comparison) | Opposite lifts, Dirichlet integral sign and limiting capacity inequality. |
| [Finding](#finding) | [C0917 v41 divergence](../../claims/Yin_C_G0917_v41.md#statement) | (3)–(4) at prime two and the first dyadic crossing, uncorrected cost versus infimum. |
| [Finding](#finding) | [C0917 v41 rank](../../claims/Yin_C_G0917_v41.md#indices) | Fixed deletion, interpolation premises and rank-dependent width. |
| [Finding](#finding) | [C0917 v41 witnesses](../../claims/Yin_C_G0917_v41.md#witness) | Horizon, cutoff, differentiated series, analytic bounds and pole mass. |
| [Finding](#finding) | [C0917 v41 exclusion](../../claims/Yin_C_G0917_v41.md#exclusion) | Angular threshold, changes of witness, uniform translated bound and order of choices. |
| [Finding](#finding) | [C0917 v41 powers](../../claims/Yin_C_G0917_v41.md#applications) | Full integral series, nontorsion divisor, squaring relation, strict window and corrections. |
| [Finding](#finding) | [C0917 v25 congruence](../../claims/Yin_C_G0917_v25.md#mixed) | (16) and integral extraction with orientation reversed at two. |
| [Finding](#finding) | [C0917 v25 cutoff](../../claims/Yin_C_G0917_v25.md#interpolation) | Two differences for the differentiated cutoff kernel used in v41. |
| [Finding](#finding) | [C0917 v26 shallow terms](../../claims/Yin_C_G0917_v26.md#test) | Poisson modulation (8) and the variation cost at horizon \(n+m\). |
| [Finding](#finding) | [C0917 v28 reflection](../../claims/Yin_C_G0917_v28.md#reflection) | Occupancy hypothesis, earlier exponent mass and interpolation through twice the first surviving order. |
| [Finding](#finding) | [C0917 v29 deletion](../../claims/Yin_C_G0917_v29.md#bounds) | Fixed deletion and the nonempty list at the next rank. |
| [Finding](#finding) | [C0917 v29 ranks](../../claims/Yin_C_G0917_v29.md#ranks) | Conversion of (18) to width for each fixed rank. |
| [Finding](#finding) | [C0917 v34 angles](../../claims/Yin_C_G0917_v34.md#statement) | Power relation and admissible thresholds for the rectangles in v41. |
| [Finding](#finding) | [C0917 v40 witnesses](../../claims/Yin_C_G0917_v40.md#statement) | Interface of (1), (3) and (4), uniform bound and witness changes at the critical scale only. |
| [Finding](#finding) | [C0858 v24 control](../../claims/Yin_C_G0858_v24.md#control) | Comparison only, different depth scale and coefficient ring. |
| [Finding](#finding) | [C0858 v24 denominators](../../claims/Yin_C_G0858_v24.md#denominator) | Exact denominator obstruction to an integral series despite prefix agreement. |
| [Finding](#finding) | [Smy08](../literature/Smy08/Yin_U003.md#smy08-salem-number) | Salem conjugate signature only. |
| [Finding](#finding) | [Den09](../literature/Den09/Yin_U001.md#mahler-measure) | Probability arclength and total log measure. |
| [Finding](#finding) | [Hay59](../literature/Hay59/Yin_U001.md#hay59-u001) | Centered Jensen with circle zeros and the rational difference of log means. |
| [Finding](#finding) | [Vou96](../literature/Vou96/Yin_U001.md#height) | Corollary 2 for the original degree and total measure. |
| [Finding](#finding) | [ABR01](../literature/ABR01/readme.md#selected-poisson-attribution) | Disk Poisson kernel, mass and continuous harmonic reproduction. |
