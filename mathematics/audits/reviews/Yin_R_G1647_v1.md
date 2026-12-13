---
author: Yin
---

# Independent review of the transfer from a rational Taylor approximation to a reflected power

<a id="finding"></a>
## Whole-proof finding

**I recommend acceptance of [C0917 v94](../../claims/Yin_C_G0917_v94.md#statement) for (1)–(10), the two divergence tests, the finite integer presentation equivalence and the stated sufficient condition for the gap.**
I found no mathematical gap or unresolved premise at this scope.
In particular, at the first dyadic crossing the length \(\lceil cd/b\rceil\) works for the original germ \(G\) itself for every fixed \(c>0\).
The proof gives no bounded presentations on a shrinking family and leaves the unrestricted problem open.

At 2026-12-13T04:32 UTC I made this finding as a separate Codex reviewer for Sheng Yin, the human record author.
I took no part in development or repair and received the fixed input and scope without proposer discussion or defense.
I examined all 316 lines of the 17,626-byte working file, SHA-256 `EA0B4228718ED4DFFC033306B661BFBF228F330F7F93E82278B68E0D02034532`.
I formed my findings from the candidate and the requisite mathematical passages before consulting the earlier project reviews identified below.
This is a mathematical review without proof-assistant verification, adoption or Task decision.

### Orders, branches and the majorant (lines 10–33 and 66–129)

For a base \(\gamma\) let \(h_\gamma=\max(1,|\gamma|)\).
The reflected factor \(h_\gamma(1-\gamma z/h_\gamma^2)\) has the original modulus on the circle and has no zero in the open disk.
The products of the scalar factors are \(e^{m(X)},e^{m(Y)}\) since the constant terms are one.
Thus \(\log O(0)=(m(X)-m(Y))/b\), and the disk logarithm real there gives \(\log|O^\lambda|=\lambda\log|O|\) for every real \(\lambda\).
The unreflected quotient needs only a logarithm near zero with value zero.
The Taylor agreement and the units at zero give \(G/H=1+O(z^N)\).

In line 68 the order is **at least** \(N\).
Indeed \(Z=1+z^N E\) gives \(R=z^N(NE+zE')/Z\), allowing higher order or \(R\equiv0\).
The uniform exponential estimate in line 69 is for \(|R|/N\), with the prefactor \(N\) retained for \(|R|\) in (5) and squared in the area estimate.
Both qualifications agree with the displayed estimates.
For example \(Z=1-z^N\) precludes dropping that prefactor uniformly.
Here \(S\) is empty and the Poisson term is the extension of \(\log^+(1/|1-\zeta|)\) evaluated at \(z^N\), by the Fourier series of the kernel.
It is uniformly bounded for \(|z|^N\le1/2\).
Thus for large \(N\) the whole disk \(|z|^N\le N^{-1/2}\) belongs to the positive component for every allowed \(\tau\).
At its positive real endpoint \(Ns=(\log N)/2\) yet \(|R|=\sqrt N/(1-N^{-1/2})\).

For arbitrary real weights, repeated factors at \(x=1/\gamma\) contribute a sum of multiples of \(z/(z-x)\).
One disk factor per distinct interior point therefore clears all poles of \(R/(Nz^N)\), even if some points already cancel.
Such a factor has log modulus \(-G_x\) and unit boundary modulus.
For nonzero \(R\) the resulting rational function has integrable boundary logarithm, allowing poles or zeros on the circle.
Factoring it subtracts one Green function per interior zero from the Poisson extension, with \(s\) for each zero at zero.
For a circle base the bound \(\sqrt r\,|1-\gamma\zeta|\le|1-r\gamma\zeta|\le2\) for \(1/2\le r<1\) gives convergence of the logarithms in \(L^1(\nu)\) by domination.
The kernel and its derivatives are bounded on compact subdisks, so the reproduction used for these factors and their reciprocals is valid.
Undoing the disk factors and \(z^{-N}\) gives
\[
 \log |R/N|\le \mathcal P_z(\log^+|R/N|)+\sum_{x\in S}G_x-Ns=U-1-Ns
\]
where the left side is finite, which suffices for (5).
For \(R\equiv0\) the stipulated convention gives \(D_N=0\) and no boundary log of the zero function is needed.

### Regular boundary and both moments (lines 131–182)

For a fixed input the levels in the closed parameter interval avoid the outer circle since \(U\ge1\) and \(Ns/2\to0\).
They avoid zero since \(U\) stays bounded there and \(Ns/4\to\infty\), and avoid each point of \(S\) since its \(G_x\to\infty\) with \(s\) locally bounded.
The resulting closed band of \(U/(Ns)\) is compact in the punctured disk off \(S\).
At a critical point of value \(v\) in the band, \(U-vNs\) cannot be locally constant since the punctured disk off the finite set is connected and the singularity at zero persists.
In a centered local coordinate \(w\) the leading term is \(\Re(a w^k)\) with \(a\ne0,\ k\ge2\).
Its gradient has length \(k|a||w|^{k-1}\).
Division by \(Ns\) multiplies the leading gradient by the reciprocal center value and contributes an error \(O(|w|^k)\).
Thus each critical point is isolated, and closedness of the critical set in the band makes it finite.

For a regular \(\tau\), \(g>0\) includes a punctured neighborhood of zero.
The compact zero level has a finite cover by local graphs with just one connected positive side in each chart.
Where a chart meets the boundary of the chosen component, that side belongs to the component and the local graph belongs to its boundary.
This gives smooth boundary with finitely many components and \(\partial_{\mathbf n}g=-|\nabla g|<0\) on each, including around holes.
The specific harmonic test functions extend across this boundary since the closure stays inside the disk and away from \(S\).

On removing \(|z|\le r\), the small circle has \(\partial_{\mathbf n}g=r^{-1}+O(1)\).
The \(g\partial_{\mathbf n}v\) term costs \(O(r\log(1/r))\), while \(-v\partial_{\mathbf n}g\) integrates to \(-2\pi v(0)+o(1)\).
The area term converges since \(0<g\le s\) and \(\Delta v\) is bounded.
On the original boundary only \(-v\partial_{\mathbf n}g\) remains.
This proves (6) with ordinary area and arclength.
Testing the constant function gives mass one and testing harmonic functions gives reproduction.
In particular, testing \(U\) and using \(s=U/(\tau N)\) on the boundary gives \(\int s\,d\omega=U(0)/(\tau N)<4U_0/N\).

The real log modulus \(u\) is a sum of single-valued real harmonic functions throughout a neighborhood of the closure.
Local analytic logs suffice for \(|\nabla u|=|R/z|\), and the quotient extends at zero.
Using \(u(0)=0\), \(\Delta u^2=2|\nabla u|^2\) and \(U<\tau Ns\) gives
\[
 \int u^2\,d\omega
 =\frac1\pi\int_\Omega g\,|R/z|^2\,dA
 \le 2N^2\int_0^1 r^{N-1}\log(1/r)\,dr=2.
\]
The bound uses \(e^{-Ns}=r^N\) after squaring and the last integral equals \(1/N^2\), finite also at \(N=1\).
No global analytic logarithm on the perforated domain enters this argument.

### The two charges and the reflection signs (lines 184–230)

Write \(J(w)=(1+w)/(1-w)\).
On the circle the unweighted summand is \((1-J(z/x))/2\) for \(|x|\ge1\) and \((1+\overline{J(\bar x z)})/2\) for \(|x|<1\).
Separating signs and ranges gives four analytic sums with nonnegative real parts before the outside signs and boundary conjugation.
Their center values sum to \(\sum_i|a_i|/(2N)\), and the constant group adds \(|\sum_i a_i|/(2N)\).
Cauchy–Schwarz bounds the squared maximum by \(1+5\sum_l|Z_l|^2\), bounded by the displayed product since \(\Re Z_l\ge0\).
Each \(1+\sqrt5 Z_l\) has neither zero nor pole in the disk, with positive constant term.
Centered Jensen on numerator and denominator, followed by concavity over five groups including empty groups, gives
\(D_N\le5\log(1+\sum_i|a_i|/(\sqrt5 N))\).
This verifies the weaker (7) for arbitrary real weights, including zero.

For \(G/H\) the signed weights in order \(X,Y,A,B\) are \(1/b,-1/b,-1,1\).
Their absolute sum with multiplicity is \(V+W\).
Each distinct depth in \(L\) occurs at least once in \(M+m(A)+m(B)\), with **no** division of \(M\) by \(b\).
All four measures are nonnegative and \(h\ge\max(m(A),m(B))\), proving (8).
For \(x=1/\gamma\) inside the disk the ratio of original to reflected modulus is \(|z-x|/|1-\bar x z|\).
Consequently \(u=\log|O|-\log|H_\circ|-\sum_i a_iG_{1/\gamma_i}\), summing here over interior occurrences only.
Each Green function has mean \(\log(1/|x|)\) on the chosen boundary even when its pole lies in a hole.
Taking absolute values now costs \(M/b+m(A)+m(B)\).
The Poisson majorant of \(|\log|H_\circ||\) has mean \(2h-m(A)-m(B)\) by \(2\max(a,b)-a-b=|a-b|\) on the two boundary logs almost everywhere.
This cancels the last two measures exactly.
Together with \(\int |u|\,d\omega\le\sqrt2\) it proves (9), with common and circle factors allowed.

### The last row and the two lengths (lines 34–45 and 232–260)

For \(T_j(f)\) the entry in position \((k,l)\) is \(f_{k-l}\), zero for \(l>k\), in zero-based indices.
Writing \(r_k\) for the rows of \([I\ T_j(f)]\), reversing each block of \(r_{j-1}-\sum_{k<j-1}c_k r_k\) gives \(D=1-\sum_{k<j-1}c_kz^{j-1-k}\) and \(T_j(f)D\).
All admissible \(D\) occur.
Conjugation identifies the row distance with the distance of its representing vector from the earlier span.
Projection onto its orthogonal complement gives the supremum in (10), including \(j=1\) when the earlier span is zero.
Only the linear functional observation in [C0858 v21](../../claims/Yin_C_G0858_v21.md#rows) is used.

For \(f=O^\lambda\) the vanishing conditions remove the possible pole of \(C\) at zero, with \(C(0)\) the tested coefficient.
The planar Laplacian of \(\tfrac12\log(|C|^2+\epsilon)\) is \(2\epsilon|C'|^2/(|C|^2+\epsilon)^2\).
The boundary factor \(e^{(j-1)s+|\lambda||\log|O||}\) is at least one, so it also absorbs the regularizing term after squaring.
After this factor is removed the squared modulus is bounded by \(2(|P|^2+|Q|^2)\) before adding \(\epsilon\).
Poisson reproduction and Cauchy–Schwarz bound each polynomial square by its harmonic extension from the unit circle.
By (6) and orthogonality their majorants have combined mean at most one.
Concavity thus gives
\[
 |C(0)|^2+\epsilon\le(2+\epsilon)
 \exp\left(2(j-1)\int s\,d\omega+2|\lambda|\int|\log|O||\,d\omega\right).
\]
The scalar limit covers zero coefficients without interchanging singular boundary integrals.
Taking the supremum, then using (4), (8) and (9), gives exactly (1), including \(\lambda=0\), negative \(\lambda\), and independent \(j,N\).
For \(j=1,\lambda=0\) the constant \(\tfrac12\log2\) is attained.

The squared objective has matrix \(I+T_N(G)^*T_N(G)>0\), giving a unique affine minimizer \(B\).
Then \(A=T_N(G)B\) has constant one and \(W\le2(N-1)\).
The maximum of the two squared boundary moduli is bounded by their sum, so integration and log concavity give \(h\le\log\rho_N(G)\).
This step uses only the first \(N\) coefficients of \(G\).
The general estimate places no degree restriction on \(A,B\).

### The arithmetic lower estimate (lines 47–56 and 262–275)

Primitive integral factorization gives \(X=CP,\ Y=CQ\) with all three constants one and \(P,Q\) coprime over \(\mathbb C\).
Both \(G\) and \(O\) are unchanged since the reflection is multiplicative with its positive normalization.
Set \(V'=(\deg P+\deg Q)/b\le V\).
For [v87 (4)](../../claims/Yin_C_G0917_v87.md#energy) the weights are both \(1/b\), the log resultant is divided by \(b^2\), the denominator mean is \(\bar q=m(Q)/b\) and \(t\) is unchanged.
The actual-degree resultant is a nonzero integer by the Sylvester determinant, including the constant cases.
The removed factor has \(m(C)\ge0\), so \(m(Q)=m(Y)-m(C)\le m(Y)\).

I checked the following points in the proof of that input.

* For the smoothed boundary logs the analytic multipliers of [v87](../../claims/Yin_C_G0917_v87.md#smooth) satisfy \(B=OA,\ |A|^2+|B|^2=1\) in its notation.
  Their row times its adjoint is an invertible positive contraction, and its finite compression has determinant \(e^{-2j(\bar F-\bar q)}J_j^2\) by triangularity.
  Successive determinant ratios are Schur complements in \((0,1]\).
  The full multiplication identity uses \(A/B+\overline{B/A}=1/(\bar A B)\), with analytic \(1/B\) acting first.
* With \(L=T(\beta)\), \(M_{\rm op}=-T(\alpha)^*\) the missing negative modes contribute \(+\sum_{l\ge1}\beta_{i+l}\overline{\alpha_{k+l}}\) in entry \((i,k)\) of the commutator.
  The diagonal counts coefficient \(n\) exactly \(n\) times.
  The exponential decay for fixed smoothing gives absolutely summable entries for the path derivative and the path minus identity, uniformly in the path parameter.
  The finite compressions extended by identity converge in operator norm with uniformly convergent inverses for large sizes, so the real log determinant derivative integrates to \(\Re\sum_{n>0}n\beta_n\overline{\alpha_n}=2[p-F,q-F]\) in the limit.
  Taking the square root and using monotonicity gives the lower estimate at every finite length.
* The damped log coefficient at \(k>0\) is \(-(e^{-s}u)^k/(2k)\).
  The kernel evaluation is at \(e^{-s}\bar u\), so the cross comparison uses \(e^{-2s}\) and loses at most \(s\) per pair by \(|1-rz|^2-r|1-z|^2=(1-r)(1-r|z|^2)\).
  The undamped normalized distance is bounded by \(|1-u\bar v|\) by the disk identity on the same side and equality on opposite sides.
  Root evaluation at actual degrees gives (10) of v87 with loss \(V_P\bar q+sV_PV_Q\).
  In (11) the \(V_P\bar q\) term cancels, leaving the full energy, \(-V'\overline{F_s}/2\) and half the remaining resultant bound.
  The moduli cannot vanish simultaneously on the circle, so \(F_s\) converges uniformly, finite Taylor matrices converge entrywise and the energy is lower semicontinuous by finite subsums.
  Reverse column distances multiply to \(J_j\) and equal the minima at lengths one through \(j\).
  Truncation makes these minima nondecreasing in the length, giving \(\log J_j\le j\log\rho_j\).

After division by \(j\), the lower bound in v87 (2) is
\[
 (1-\theta)(\bar F-\bar q)-\theta\bar q+
 \frac{\log|\operatorname{Res}(P,Q)|/(2b^2)+\mathcal D(F)}{j},
 \qquad \theta=V'/(2j).
\]
The log Euclidean norm dominates the log maximum, so \(\bar F-\bar q\ge t\).
Thus \(j=\max(1,\lceil V\rceil)\) gives \(0\le\theta\le1/2\) and
\[
 \log\rho_j(O)\ge(1-\theta)t-\theta m(Q)/b
                  \ge t/2-m(Y)/(2b).
\]
The sign of the denominator term is essential.
Over \(\mathbb C\) the log absolute resultant can be negative even with exact rational agreement at \(b=1\).
For \(1-z,1-(1+\delta)z\) it is \(\log\delta<0\) when \(0<\delta<1\).
Doubling (1) at \(\lambda=1\) and adding \(m(Y)/b\) gives \(\log2+2\sqrt2+(2M+m(Y))/b+4h\) before the length term.
Use \(m(Y)\le M\) and \(j-1\le V\) for (2), including \(V=0\) where \(t=0\).

### The divergence premise and the shorter tests (lines 57–64 and 277–296)

I checked [v41 (1)–(2)](../../claims/Yin_C_G0917_v41.md#statement) for \(b\to\infty\), constant-one integral entries, the full integral unit series, \(M\le M_0<(\log2)/8\), a surviving nontorsion zero or pole and a common \(p\ge2\) per input sending each negative exterior occurrence to a positive one.
This last hypothesis uses the original lists with all coincidences and allows \(p\) to vary.
The following checks concern the independent source of divergence in that argument.

* Bounded \(m(X-Y)/b\) on a subsequence supplies the cost hypothesis of v29.
  The integral Euler expansion has infinitely many occupied indices by the surviving divisor.
  At \(n=n_{k_0+1}\) the common deletion in v29 (A) forces a retained occurrence, hence \(D=n/\log b\ge1/(10M_0)>1\) with a positive choice of \(M_0\).
  Its (18) gives \(n_T-n\le C_TD\) eventually for each fixed \(T>k_0\).
  Fixed occupancy satisfies v28 (2), so its (3) and (6) bound earlier mass and give one interpolation through \(2n\).
  At positive frequencies the column \(-2\log|1-e^{2\pi i d x}|\) has coefficient \(1/l\) at \(ld\), \(l\ge1\), and zero elsewhere.
  Using the columns through \(n\) gives the signed interpolation required by v34.
* At \(h_*=\lfloor\sqrt{nD}\rfloor\) we have \(h_*/n\to0\) and \(h_*/D\to\infty\).
  Removing earlier columns leaves only first harmonics before \(n+h_*\).
  The two modulations of v26 (8) charge the discarded list at most \(2M_0 b^{\alpha_0(1+h_*/n)-1}=o(1)\) for fixed \(0<\alpha_0<1\).
  The minus sign on the logarithmic derivatives in v41 (8) restores the signed differences divided by \(bn\), giving \((1+l/n)e_{n+l}\) after translation for \(0\le l<h_*\).
  The real symmetry, bounded cutoff kernel and unit mean of each boundary logarithmic derivative give the real pair and bounded numerator norm.
  At \(\alpha_0=1/2\) the clearing product has at most \(2M_0D\) factors and center modulus at least \(e^{-M_0}\), with actual pole mass at most \(M_0\).
* The v34 threshold divided by \(\log b\) is \(v_-D/R\), tending to infinity on every subsequence with \(1\le R=o(D)\) and exceeding one for upper rectangles at \(R=D,\ v_->1\).
  For \(v_+<1\) at \(D\), choosing \(v_+<\alpha_0<1\) excludes poles while preserving the same horizon and coefficients, as v40 permits.
  Its (4) bounds the mass below \(CD\) by \(L_*\) independent of each fixed \(C\).
  Choosing \(T>k_0+L_*\) before \(C>1+C_T\) contradicts the occupied count, including when \(D\) stays bounded.
  This proof has no dependence on v94.

The pointwise difference bound gives \(m(X-Y)\le\log2+m(Y)+bt\), hence \(t\to\infty\).
The elementary circle bounds \(\|P\|_\infty\le 2^{\deg P}e^{m(P)}\) and its counterpart for \(Q\) give \(t\le m(P)/b+V'\log2\), so even the reduced weighted degree tends to infinity.
If \(V,W=O(N)\), (2) bounds \(t\) on any subsequence with bounded \(h\).
This forces \(h\to\infty\), and the minimizing pair gives (3).
For the reflected test, divide each reflected entry by its positive constant.
The resulting polynomials have the same degrees, measure zero and no interior zeros, so \(O_1=O/O(0)\) is its own reflection in (1).
The scalar bound for \(\rho\) applies in both directions with loss at most \(M/b\) in logarithms.
Thus bounded \(\log\rho_N(O)\) on a subsequence gives bounded \(\log\rho_N(O_1)\), then bounded \(\log\rho_j(O_1)\) by (1) with its own minimizing pair and \((j-1)/N\le V/N\).
Rescaling by \(O(0)\) now gives bounded \(\log\rho_j(O)\), contradicting the lower bound for the integral pair.
Integrality is never required of the normalized reflected entries.

### Full powers and the gap implication (lines 62–64, 293–296 and 314–316)

For a unit minimum of degree \(d\) and total measure \(\mu>0\), \(F_j\) is the reversed characteristic polynomial of the \(j\)-th power of its integral companion matrix.
It has degree \(d\) and measure \(j\mu\) with all multiplicities.
For a prime \(p\) and \(b=p^k,\ k\ge1\), apply the characteristic polynomial congruence with parameter \(k+1\).
It gives \(F_{pb}/F_b\equiv1\bmod p^{k+1}\) after reversal and formal division.
In the local matrix proof the traces of the \(l\)-th exterior powers give the characteristic coefficients after multiplication by \((-1)^l\).
Exterior powers commute with taking powers of a matrix.
Reducing their entries modulo \(p^{k+1}\) to nonnegative residues permits counting based closed walks.
At length \(p^{k+1}\) all walks except the \(p\)-fold repetitions have full orbit size under rotation.
The repetitions count the walks of length \(p^k\), giving the asserted congruence.
In either orientation, the coefficient multiplier of order \(l\ge1\) for the root has valuation
\[
 v_p\left(p^{(k+1)l}\binom{1/b}{l}\right)=l-v_p(l!)\ge1
\]
since every \(1-ib\) is a unit at \(p\).
Each series coefficient uses finitely many terms and recursion at the other primes divides by a unit.
Thus the unique rational constant-one root has integral coefficients.

For integral cyclotomic products \(E,F\) of constant one, take \(X=E^b F_{pb},\ Y=F^b F_b\).
The root acquires \(E/F\), an integral unit series.
The measures \(pb\mu,b\mu\) differ, excluding torsion-only support of the quotient, and each negative exterior base \(\beta^b\) has \(\beta^{pb}\) on the positive list.
This applies throughout the window \((p+1)b\mu\le M_0<(\log2)/8\) of v41 with \(b\to\infty\).
At the first dyadic crossing for fixed \(0<u_0<(\log2)/48\) and \(\mu\to0^+\), eventually \(k\ge1\), \(u_0\le b\mu<2u_0\), \(b\to\infty\), and \(3b\mu<6u_0<(\log2)/8\).
Without corrections \(V=2d/b\) before reduction, so \(N=\lceil cd/b\rceil\) gives \(V/N\le2/c\) for every fixed \(c>0\).
The new argument uses exponent one at this length for both \(G\) and \(O\).
It does not infer this from v87's test of \(O^{c/2}\).

With corrections and gcd degree \(g_0\), the reduced weighted degree is
\((2d+b\deg E+b\deg F-2g_0)/b\).
One can use this in the length condition by applying (2) to that pair, since \(G,O,t\) are unchanged and v41 supplies divergence on the original lists.
An unrestricted correction carries no guarantee that the old length still suffices.
Dropping the v41 divisor and power assumptions as a package would invalidate the general divergence inference.
For instance \(X=Y=(1-z)^{b^2}\), \(b\to\infty\), has \(M=0,\ V=N=2b,\ G=1\) and \(\rho_N=\sqrt2\).
Here the surviving divisor is absent and the power condition is vacuous.

If positive total log measures approach zero, eventually the leading and lowest nonzero coefficients have modulus one, since each is bounded by the exponential of the measure and this tends to one.
After deleting zero roots and adjusting sign, factor into monic irreducibles with unit constant terms.
By additivity and nonnegativity some factor has positive measure at most the original one and gives a nontorsion algebraic unit.
Hence bounded witnesses on a subsequence of **every** such shrinking family at the stipulated length would contradict (3).
The bound need only be uniform along the chosen subsequence.
The implication supplies neither those witnesses nor a resolution of the [polynomial question](../../tasks/Yin_T_G0002_v1.md#contract).

### Integer presentations (lines 298–313)

If \(QG\equiv P\bmod z^N\) as stated, testing \(Q/Q(0)\) gives \(\rho_N(G)\le(\ell(P)+\ell(Q))/|Q(0)|\), and \(|Q(0)|\ge1\).
Conversely let \(K\) be the integral Taylor polynomial through \(N-1\).
Since \(T_N(G)=T_N(K)\) is real, taking real parts preserves feasibility and removes the nonnegative squared norm of the imaginary pair.
The unique minimum is real.
Write \(A',B'\) for the pair divided by \(\rho_N(G)\).
It has total squared norm one, \(A'\equiv B'K\bmod z^N\), and \(B'(0)\ge a>0\) uniformly under the proposed bound.
This meets [v28](../../claims/Yin_C_G0917_v28.md#entropy) at \(H=N-1\), including \(H=0\).

I checked the underlying real entropy estimate through restoration of the discarded coefficients.
For mesh \(q=a/4\) and independent uniform digits in \([-d_0,d_0]\cap\mathbb Z\), a linear combination \(Z\) with sum of squared weights \(v\) has second and fourth moments at most \(d_0^2v\) and \(3d_0^4v^2\).
For \(J\) obtained by rounding \(Z/q\), one has \(|J|\le2|Z|/q\) and \(J^2\le16Z^4/q^4\).
Comparison with probabilities proportional to \(e^{-t j^2}\) at \(t=d_0^{-2}\) and \(t=\log(1+1/v)\) gives respectively
\[
 \mathcal H(J)\le\log d_0+8/q^2+\log(1+\sqrt\pi)\quad(v\le2),
 \qquad
 \mathcal H(J)\le(48d_0^4/q^4+2)v .
\]
The second uses \(\sum_j e^{-t j^2}\le1+2v\) and \(v\log(1+1/v)\le1\) for \(v>0\), with deterministic output at zero.
Choose \(d_0\) large first, then an energy tolerance \(\epsilon>0\) so that \(3/2\) times the first bound plus \((48d_0^4/q^4+2)\epsilon\) is strictly below \(2\log(2d_0+1)\).

For \(w_n=((A'_n)^2+(B'_n)^2)^{1/2}\), the set \(\Lambda=\{0\}\cup\{n:w_n\ge t_j\}\) has size at most \(D_j=1+\lceil2/t_j^2\rceil\).
The polynomial growth \(|k\Lambda|\le(k+1)^{D_j}\) gives a nonempty \(S\) of size at most \(N(D_j)\) with \(|S+\Lambda|\le3|S|/2\).
This bound is available before fixing \(t_{j+1}<t_j\) with \(4d_0 N(D_j)t_{j+1}<a/2\).
Starting at \(t_0=2\), more than \(2/\epsilon\) disjoint bands ensure one with energy at most \(\epsilon\).
Keep the coefficient pairs of size at least \(t_{j+1}\) and convolve each retained list with its own independent digits on \(S\).
Round each coefficient of the sum of the two convolutions after division by \(q\).
Each output energy is at most two and the sum outside \(S+\Lambda\) is at most \(|S|\epsilon\).
Subadditivity therefore gives smaller entropy than the \(2|S|\) independent input digits, forcing a collision.
Their differences \(U,W\) have uniformly bounded total length at most \(4d_0|S|\), and every coefficient of \(A'U+B'W\) has modulus at most \(q+4d_0|S|t_{j+1}<3a/4\).

The bound holds at **all** orders, so dividing \(U,W\) by their largest common monomial preserves it.
At a first nonzero coefficient of \(KU+W\) below \(N\), the corresponding coefficient of \(A'U+B'W\) would have modulus at least \(B'(0)\ge a\).
Thus \(KU+W\equiv0\bmod z^N\).
At least one constant survives division, and \(K(0)=1\) forces \(U(0)=-W(0)\ne0\).
Truncating \(U,-W\) gives \(Q,P\) of degrees below \(N\) with no length increase.
No unit constant for \(Q\), arithmetic after the tested interval or infinite exact relation follows from this step.
The full formal integrality used in v41 is a separate premise.

### Evidence, source completeness and limits

I found adequate support and source identification for the substantive steps at these scopes.

* I checked the retained Axler–Bourdon–Ramey edition for [local harmonic conjugation, p. 2](../../literature/pdf/ABR01.pdf#page=10), [Green's identity and its derivation, p. 4, (1.1)–(1.2)](../../literature/pdf/ABR01.pdf#page=12), and the [disk kernel, pp. 12–15, 1.15–1.21](../literature/ABR01/readme.md#selected-poisson-attribution).
  The identity uses a bounded smooth open set, outward normal and functions \(C^2\) near its closure, allowing every excised component here.
  The [local defining function and graph argument on p. 230 before 11.13](../../literature/pdf/ABR01.pdf#page=232) applies with defining function \(-g\).
  The nonzero partial derivative persists in a chart, so differentiating the implicit graph equation gives smoothness to every order.
* I checked [Den09 v1, §1, p. 1](../literature/Den09/Yin_U001.md#mahler-measure) for total log measure with Haar probability and [Hay59, Part I, §1.2, p. 4, (1.2)](../literature/Hay59/Yin_U001.md#hay59-u001) for the centered Jensen formula including circle zeros and poles.
  The height normalization issue in Den09 and the earlier display issue in Hay59 do not enter these uses.
  I checked [Hun74, III.6.11–14, pp. 162–164](../../literature/pdf/Hun74.pdf#page=188) on primitive factorization and [MP10, Theorem 1.1(ii), p. 184](../../literature/pdf/MP10.pdf#page=2) on the coefficient congruence.
  I accept the indicated classical statements with the local applications above, without a full audit of their external proofs.
* I compared [R1628](Yin_R_G1628_v1.md#finding) and [R1626](Yin_R_G1626_v1.md#finding) at the weighted lower bound, constants, reflection and reduction.
  I checked the present v87 and v86 passages directly, including the introductory loss qualifications and the added v86 reference for factorization.
  I make no byte identity assumption for those earlier inputs.
  The commutator limit is proved locally in v87, with DIK13 attribution checked in R1628.
  The v79 text before assessment with the later Fatou attribution line omitted reproduces the digest in [R1609](Yin_R_G1609_v1.md#finding).
  Only its five-group calculation enters here.
  The C0858 v21 proof through line 386 matches [R1619](Yin_R_G1619_v1.md#finding), with no capacity or covering theorem used for (10).
* The pre-assessment proofs of v41, v28, v25 and v40 match respectively the 13,546-byte input of [R1563](Yin_R_G1563_v1.md#finding), the 10,301-byte input of [R1553](Yin_R_G1553_v1.md#finding), the 35,016-byte input of [R1544](Yin_R_G1544_v1.md#finding) and the v40 digest recorded in R1563.
  I rely on R1563's independent coverage for the underlying interpolation, fixed-rank, angular and meromorphic results at its explicit bindings and source qualifications.
  I checked their interfaces in v41 above without repeating every upstream proof.
  The prime-power application uses v25 (16) and local extraction alone, with the Pomerat–Straub attribution in [C0858 v4](../../claims/Yin_C_G0858_v4.md#root-test) checked in R1544.
* The current full C0147 v199 digest matches the one recorded by R1553, `560FADFB4EB326DFCCCF87FC25F4312BFC6F3F95BCBB0CB4D25E9C06F3B6495A`.
  Its pre-assessment text differs in digest from the input of [R1473](Yin_R_G1473_v1.md#finding).
  I used the current digit, support and collision passages directly and compared the finite separation in R1553.
  Neither the infinite separation nor the irreducible criterion of v199 is required.

This finding covers only the specified mathematical input and these uses of its dependencies.
It makes no priority claim and gives no completion review of either Task.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [v94 statement](../../claims/Yin_C_G0917_v94.md#statement) | Entire fixed statement, hypotheses, definitions, (1)–(3), both lengths, all real powers, minimizing substitution and applications. |
| [Finding](#finding) | [v94 domain](../../claims/Yin_C_G0917_v94.md#discrepancy) | Complete construction for (4), majorant (5), compact band, critical points, regular boundary and holes. |
| [Finding](#finding) | [v94 real weights](../../claims/Yin_C_G0917_v94.md#real-weights) | Germ, real logarithm, Euler derivative, distinct depths including cancellations, boundary integral and degenerate cases. |
| [Finding](#finding) | [v94 moments](../../claims/Yin_C_G0917_v94.md#green) | (6), both estimates of (4), orientation, normalization, integrability and full proof of (7). |
| [Finding](#finding) | [v94 discrepancy transfer](../../claims/Yin_C_G0917_v94.md#transfer) | (8)–(9), weights, multiplicities, signs, Poisson means and exact cancellation. |
| [Finding](#finding) | [v94 row estimate](../../claims/Yin_C_G0917_v94.md#row) | Complex duality, reversal, (10), regularization, boundary estimates, limit and all constants of (1). |
| [Finding](#finding) | [v94 arithmetic](../../claims/Yin_C_G0917_v94.md#arithmetic) | Entire derivation of (2)–(3), reduced and original degrees, both germs, all lengths and corrected powers. |
| [Finding](#finding) | [v94 integer presentations](../../claims/Yin_C_G0917_v94.md#short) | Both implications, finite integrality, uniform length, last coefficient, sufficient gap criterion and scope of the final warning. |
| [Finding](#finding) | [v87 normalization](../../claims/Yin_C_G0917_v87.md#statement) | Reflection for complex polynomials, positive powers and means. |
| [Finding](#finding) | [v87 weighted data](../../claims/Yin_C_G0917_v87.md#weighted-entries) | Positive weights on the reduced pair, actual degrees and resultant, mean of the positive part and (1). |
| [Finding](#finding) | [v87 lower estimate](../../claims/Yin_C_G0917_v87.md#energy) | (2) and (4) at length \(j\) with weights \(1/b\), including the denominator loss and constants. |
| [Finding](#finding) | [v87 smooth multipliers](../../claims/Yin_C_G0917_v87.md#smooth) | Normalization, contraction, finite compression and full factorization in the lower bound. |
| [Finding](#finding) | [v87 commutator](../../claims/Yin_C_G0917_v87.md#commutator) | Sign, multiplicities, trace limit, inverses and monotone passage to every finite length. |
| [Finding](#finding) | [v87 arithmetic](../../claims/Yin_C_G0917_v87.md#arithmetic) | Damped evaluations, reflected distances, resultant, energy and limit for the reduced entries. |
| [Finding](#finding) | [v87 minima](../../claims/Yin_C_G0917_v87.md#minima) | Column distances, monotonicity and passage from (2) to the lower bound in (4). |
| [Finding](#finding) | [v87 application](../../claims/Yin_C_G0917_v87.md#powers) | First dyadic crossing, weighted degrees, unrotated lists and distinction between powers tested. |
| [Finding](#finding) | [v86 conventions](../../claims/Yin_C_G0917_v86.md#statement) | Primitive integral reduction and finite multiplication. |
| [Finding](#finding) | [v86 reflection](../../claims/Yin_C_G0917_v86.md#reflection) | Positive constants, cancellation, disk continuation and boundary values. |
| [Finding](#finding) | [v86 minimum](../../claims/Yin_C_G0917_v86.md#least-squares) | Complex affine minimum, coefficient metric and uniqueness. |
| [Finding](#finding) | [v86 Poisson formula](../../claims/Yin_C_G0917_v86.md#outer) | Kernel, reproduction at singular boundary factors and norm convention. |
| [Finding](#finding) | [v86 criterion](../../claims/Yin_C_G0917_v86.md#criterion) | Full lists, cyclotomic products and the reduction to shrinking unit minima. |
| [Finding](#finding) | [v79 derivative](../../claims/Yin_C_G0917_v79.md#actual) | Two kernel formulas and the five groups adapted to arbitrary signed real weights. |
| [Finding](#finding) | [C0858 v21 rows](../../claims/Yin_C_G0858_v21.md#rows) | Restricted row functional and Hermitian distance only. |
| [Finding](#finding) | [C0926 v10 comparison](../../claims/Yin_C_G0926_v10.md#reflected) | Scalar reflected distance with general damping as used by v87. |
| [Finding](#finding) | [C0147 v96 evaluation](../../claims/Yin_C_G0147_v96.md#projection) | Actual resultant after removing the degree padding, including repeated roots. |
| [Finding](#finding) | [v41 theorem](../../claims/Yin_C_G0917_v41.md#statement) | All premises of (1)–(2), original occurrence condition and prime-power applications (3)–(4). |
| [Finding](#finding) | [v41 starting rank](../../claims/Yin_C_G0917_v41.md#indices) | Infinite Euler support, fixed deletion, spacing and signed interpolation. |
| [Finding](#finding) | [v41 witnesses](../../claims/Yin_C_G0917_v41.md#witness) | Horizons, cutoff, signed coefficients, real norms, pole mass and multiplicities. |
| [Finding](#finding) | [v41 exclusion](../../claims/Yin_C_G0917_v41.md#exclusion) | Subsequence scales, critical rectangles, change of witness and contradiction at fixed rank. |
| [Finding](#finding) | [v41 applications](../../claims/Yin_C_G0917_v41.md#applications) | Power orientation, corrections, noncancellation, fixed window and first crossing. |
| [Finding](#finding) | [v22 Euler expansion](../../claims/Yin_C_G0917_v22.md#euler) | Integral binomial removal at each finite order. |
| [Finding](#finding) | [v25 cutoff](../../claims/Yin_C_G0917_v25.md#interpolation) | Uniform kernel bound by second differences for the one-sided derivative cutoff. |
| [Finding](#finding) | [v25 power arithmetic](../../claims/Yin_C_G0917_v25.md#mixed) | (16), full multiplicities, formal inversion and integral prime-power root. |
| [Finding](#finding) | [v26 modulations](../../claims/Yin_C_G0917_v26.md#test) | (8) on the shallow list at the translated horizon. |
| [Finding](#finding) | [v28 ranks](../../claims/Yin_C_G0917_v28.md#statement) | (2) and (3) for fixed occupancy in v41. |
| [Finding](#finding) | [v28 interpolation](../../claims/Yin_C_G0917_v28.md#reflection) | One real even measure through twice the endpoint in (6). |
| [Finding](#finding) | [v28 finite separation](../../claims/Yin_C_G0917_v28.md#entropy) | Arbitrary integral list through order \(N-1\), strict bound at every order, division and truncation. |
| [Finding](#finding) | [v29 deletion](../../claims/Yin_C_G0917_v29.md#bounds) | First part of (A) with the retained product and rank-independent bound. |
| [Finding](#finding) | [v29 boundary derivative](../../claims/Yin_C_G0917_v29.md#derivative) | Single factor, sign, phase and unit integral. |
| [Finding](#finding) | [v29 ratios](../../claims/Yin_C_G0917_v29.md#ranks) | Fixed-rank inequality (18) and additive spacing in v41. |
| [Finding](#finding) | [v34 arcs](../../claims/Yin_C_G0917_v34.md#statement) | Signed interpolation, uniformity in powers and applicability of (2) above the logarithmic threshold. |
| [Finding](#finding) | [v40 transfer](../../claims/Yin_C_G0917_v40.md#statement) | All hypotheses and uniformity of (4), including bounded scales and rectangle-specific replacement. |
| [Finding](#finding) | [C0147 v130 columns](../../claims/Yin_C_G0147_v130.md#coordinates) | Positive Fourier coefficients and uniform absolute integral of a binomial column. |
| [Finding](#finding) | [C0147 v199 digits](../../claims/Yin_C_G0147_v199.md#entropy) | Real moments, rounding, zero energy, constants and order of choices. |
| [Finding](#finding) | [C0147 v199 shifts](../../claims/Yin_C_G0147_v199.md#supports) | Uniform cardinality, band and discarded threshold independent of degree. |
| [Finding](#finding) | [C0147 v199 collision](../../claims/Yin_C_G0147_v199.md#collision) | Joint entropy and all coefficients after restoring tails, before infinite separation. |
| [Finding](#finding) | [C0345 v206 matrix proof](../../claims/Yin_C_G0345_v206.md#congruence) | Integral exterior powers, closed walks and characteristic coefficients. |
| [Finding](#finding) | [C0858 v4 extraction](../../claims/Yin_C_G0858_v4.md#root-test) | Witness one, binomial valuations including two and coefficient recursion at other primes. |
| [Finding](#finding) | [Den09](../literature/Den09/Yin_U001.md#mahler-measure) | Total natural log measure and probability normalization. |
| [Finding](#finding) | [Hay59](../literature/Hay59/Yin_U001.md#hay59-u001) | Centered Jensen, zero and pole signs and boundary contributions. |
| [Finding](#finding) | [ABR01 local form](../../literature/pdf/ABR01.pdf#page=10) | Local holomorphic representation of real harmonic functions in two dimensions. |
| [Finding](#finding) | [ABR01 Green identity](../../literature/pdf/ABR01.pdf#page=12) | Printed p. 4, (1.1)–(1.2), hypotheses, derivation and use on the punctured domain. |
| [Finding](#finding) | [ABR01 Poisson kernel](../literature/ABR01/readme.md#selected-poisson-attribution) | Disk kernel, unit mass, positivity and continuous harmonic reproduction. |
| [Finding](#finding) | [ABR01 boundary charts](../../literature/pdf/ABR01.pdf#page=232) | Printed p. 230, local graph for a noncritical defining function. |
| [Finding](#finding) | [JT26 convention](../literature/JT26/Yin_U001.md#polynomial-conventions) | Actual-degree absolute resultant normalization. |
| [Finding](#finding) | [Hun74](../../literature/pdf/Hun74.pdf#page=188) | Primitive factorization and irreducibility over the fraction field, III.6.11–14. |
| [Finding](#finding) | [MP10](../../literature/pdf/MP10.pdf#page=2) | Theorem 1.1(ii) at the integral companion matrix with exponent parameter \(k+1\). |
| [Finding](#finding) | [Individual Task](../../tasks/Yin_T_G0001_v1.md#contract) | Original polynomial objective and total normalization only. |
| [Finding](#finding) | [Common question](../../tasks/Yin_T_G0002_v1.md#contract) | Full polynomial class and direction of the conditional implication only, without completion. |
