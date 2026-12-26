---
author: Yin
---

# Independent review of sparse equations after rational correction

## Finding

At 2026-12-26T14:27 UTC I found **no mathematical gap in (1)–(8)** of [C917 v238](../../claims/Yin_C_G0917_v238.md#statement) at the stated scope.
The constant in (1) depends only on \(r,S\).
The arithmetic consequences hold uniformly for every \(N\ge1\) and every rotation order \(l\ge2\) under the stated power-degree hypothesis as \(\mu\to0^+\).
They give a necessary cost and supply no construction of inexpensive corrections or of sparse equations on arbitrary records.
This is an intermediate proof review with no Task verdict, adoption or formal verification.

Sheng Yin is the human author of this record.
I reviewed the entire fixed working candidate as a separate Codex agent in a fresh context with no role in its development or repair.
The input was lines 1–252, 13,635 bytes, SHA-256 `BF58147C24EF3E034D4C9C4BE1D2D680C44E5C038F6BDE2C14A6C5DE8A44A16D`.
I received the assignment, fixed input, questions to test, human requirements and the main agent's startup checks.
I formed my initial findings from the candidate and the mathematical passages of its inputs before reading the v236 decision, any other input decision, source inspection or prior review finding.
I used no development dialogue, author defense, draft or prior verdict on v238.

### Normalization, contact and the two new entries

All means use probability arclength and natural logarithms.
For a constant-one polynomial \(Q\), the log modulus has mean \(m(Q)\ge0\), the sum of the positive root depths with repetitions.
It is bounded above by \(m(Q)+\deg Q\log2\) by multiplying the linear factor bounds.
This gives \(T\le M+2V\log2\) by expressing each absolute moment as twice the positive moment minus the mean.
If \(M+k>D=N+V\), then \(V<M+k\) and this estimate suffices.

The maximum of the two log moduli is bounded above and dominates the integrable logarithm of either polynomial, including in the presence of common boundary zeros.
Thus \(k\ge0\) is finite.
The analytic exponential in C345 v959 has value \(e^k\) at zero and is zero-free in the disk.
For a linear factor \(1-\beta z\) with \(|\beta|>1\), reflection increases its squared modulus inside by \((|\beta|^2-1)(1-|z|^2)\) and preserves its boundary modulus.
For \(|\beta|=1\), the bound \(|1-t\beta z|^2\ge t|1-\beta z|^2\) on the circle for \(1/2\le t<1\) justifies dominated convergence of the logarithms against each interior Poisson kernel.
Harmonic reproduction for the other factors proves both disk bounds.

Multiplication by the same unit \(O(0)/O\) leaves the quotient unchanged, and reducing modulo \(z^N\) commutes with inverting a unit and evaluating \(H\).
This preserves the contact even when several powers occur.
Orthogonality on increasing radii gives squared coefficient norm at most \(e^{2k}\) for each truncation \(Q\).
Applying concavity of the logarithm to \(|Q|^2\) and \(1+|Q|^2\) gives
\[
  0\le m(Q)\le k,\qquad
  \int\log^+|Q|\,d\nu\le \tfrac12\log(1+e^{2k})
        \le k+\tfrac12\log 2,\qquad
  \|L_Q\|_1\le 2k+\log 2 .
\]
The two degrees add at most \(2(N-1)\) and the two depth sums add at most \(2k\), also bounding the increase of the distinct sum.
This proves (2) with the original \(k\).
For \(N=1\) both truncations are one.

For integral original entries, primitivity and factorization over the rationals give integral irreducible factors with constants normalized to one.
Reduction modulo each prime shows that products of primitive factors remain primitive, so clearing denominators introduces only a sign after contents are removed.
Adding the signed weights of each irreducible factor preserves the chosen germs and their boundary logarithms.
The triangle inequality and nonnegativity of the individual means show that \(V,M\) cannot increase, and the distinct interior set can only shrink.
The remaining opposite factors have nonzero integer resultants, giving zero loss before any correction is adjoined.
Empty lists and constants have \(T=0\) when no nonconstant original entry remains.
The specialization \(H=w-1\) is precisely \(G\equiv C/A\bmod z^N\).

### The constants in (3)–(5)

In the remaining case \(M+k\le D\),
\[
 \gamma(\mathbb T)\le T+M+6k+2\log2
     \le 2M+2V\log2+6k+2\log2\le 10D .
\]
The crossing estimate of C345 v956 applies to arbitrary finite positive measures.
At a positive crossing \(s\) of level \(\rho\), the dyadic annuli force a ball of radius \(2^js\) of mass at least \(\rho(2^js)^2/(16(j+1)^2)\).
Otherwise the integral would be at most \((\rho/4)\sum_{j\ge0}(j+1)^{-2}<\rho\).
For fixed \(j\), selecting disjoint balls of radius at least half the remaining supremum covers the discarded centers within three selected radii.
An unremoved ball of positive radius would force infinitely many disjoint balls of uniformly positive radius.
Integrating the resulting bound on \(s\) costs \(O(2^{-j}(j+1)^2\gamma(\mathbb T)/\rho)\), summable in \(j\).
The same argument applies to the single correction measures below, including zero mass by the empty supremum convention.

Each positive contribution of radius \(b_D(v;\gamma)\) to the Lipschitz envelope lies within that radius of \(v\).
At that same radius the kernel based at \(t\) is at least one third of the one based at \(v\) by the triangle inequality.
Thus
\[
 D^{-1}\le h\le\max(D^{-1},b_{D/3}(\cdot;\gamma)),\quad
 h\le\sqrt{10},\quad J_\gamma(t,h(t))\le D,\quad
 D\int h\,d\nu\ll 1+T+M+k .
\]
The absolute bound follows from \(b_D\le\sqrt{\gamma(\mathbb T)/D}\) before enlarging the level set.
In particular \(2\epsilon h\le1\) for an absolute range of small \(\epsilon\).

Write \(p,q\) for the two original sums with positive weight magnitudes and \(F=\tfrac12\log(e^{2p}+e^{2q})\).
The original coprimality ensures continuity of \(F\).
With both Fourier signs counted, C917 v87 (3) gives
\[
 2\mathcal D(F)\le V\bar F-\mathcal R,\qquad
 \bar F\le (M+T+\log2)/2 .
\]
The resulting energy is \(O(DW)\) with \(W\) as in v238.
The squared radial derivative of \(U_F\) integrates to \(\mathcal D(F)/2\).
On the strip of area \(2\epsilon\int h\) Cauchy–Schwarz therefore bounds the first moment of its change by \(O(\sqrt\epsilon W)\).

At a fixed source angle \(u\), restrict to distances at most \(\sqrt{2\epsilon}\,h(u)\).
The relative change of \(y=2\epsilon h\) is at most \(\sqrt{2\epsilon}\), the logarithmic derivative of the Poisson kernel in log scale is absolutely bounded there, and the omitted mass at fixed \(y(u)\) is \(O(\sqrt\epsilon)\).
Thus the integral over the output angle is at least \(1-C\sqrt\epsilon\).
Apply this to \(F-v\ge0\) for \(v=p,q\), of mean at most \(\bar F\).
It bounds the signed integral of \(U_v-v=U_F-F+(F-v)-U_{F-v}\) from above by \(O(\sqrt\epsilon W)\).
The negative part costs at most \(Vy/2\) pointwise almost everywhere by the one-factor bound in C345 v956 (7).

For each reflected factor the radial derivative is \((K_{s+\lambda}-1)/2\) at the shifted angle, with \(\lambda\) the absolute log modulus of the root.
The integrated sum of the positive kernels is therefore \(V\int y\) plus twice the sum of the two signed changes.
Undoing reflection for an interior root replaces the parameter by \(|s-\lambda|\) in the absolute real-part bound.
Outside \([\lambda/2,2\lambda]\) the parameters are within a factor three, giving comparable kernels.
Inside, the angular integral of the replacement kernel is one except at a null radius, costing \(O(\lambda)\).
Summed with absolute weights this gives (3), with the original \(M\).

For either new entry let \(\tau=|L_Q|\nu\) and \(s=h(t)\).
The bound \(K_{2\epsilon s}(v)\le C\epsilon^{-1}s/(s^2+\operatorname{dist}(v,0)^2)\) has absolute \(C\).
On \(J_\tau(t,s)\le\epsilon^2D\) the cost is at most \(C\epsilon Ds\).
On the complement \(s\le b_{\epsilon^2D}(t;\tau)\) and \(J_\tau(t,s)\le D\) since \(\tau\le\gamma\).
Consequently
\[
 \int U_{|L_Q|}(t,y(t))\,d\nu(t)
 \ll \epsilon D\int h\,d\nu+
      \epsilon^{-1}D\,\frac{\tau(\mathbb T)}{\epsilon^2D}
 \ll \epsilon W+\epsilon^{-3}(1+k).
\]
The reflected kernel integral for this entry is \(\deg Q\int y+2\int(U_{L_Q}-L_Q)\) at the variable radius.
Here \(\deg Q<N\le D\) and the comparable-depth cost is \(O(m(Q))\).
This proves (4) and (5) with an absolute coefficient of \(\sqrt\epsilon W\).
The large factor \(\epsilon^{-3}\) multiplies only \(1+k\).

### Reuse of v236 on the second list

At a root \(x\) of any number of entries the contribution to \(\widetilde R\) is
\[
  \left(\sum_i\widetilde c_i\operatorname{mult}_x\widetilde P_i\right)
       \frac{z}{z-x}.
\]
It has at most a simple pole, with possible exact cancellation.
For example, take \(N=2\), original germ \((1-3z/2)^c\) with \(c>0\), and original correction \(A=C=1-2z\).
The outer function is \(2-z\), so both truncations are \(1-3z/2\).
The equation \(w-1+(3c/2)z\) has the prescribed contact.
At the shared root the net coefficient is \(c\), the distinct charge is \(\log(3/2)\) and the occurrence charge is \((c+2)\log(3/2)\).
With the empty original list and \(H=w-1\) the pole disappears altogether.

I checked (5)–(14) of v236 as follows.

* The corrected germ is a unit.
  Among the \(S\) disjoint exponent intervals with ratio \(16r\), one misses the positive occupied exponents.
  Rounding its upper endpoint up to \(K\) leaves only degrees below the old endpoint, so \(N/(16r)^S\le K\le N\) and \(m_0\le K/(16r)\).
  Division by the common power of \(w\) preserves the contact.
  The remaining specialization at zero vanishes at one and is nonzero as a polynomial, so \(1\le a\le r\).
  This includes \(K=1\) and \(m_0=0\).
* In the two degree slots \(a,a\), a generic perturbation gives simple nonzero roots.
  Near a persistent root of multiplicity \(b\), scaling the perturbation as \(\delta^b\) gives \(b\) separated branches on each of which \(H_w\) has order \(b-1\) in \(\delta\).
  The product of these derivative values contributes perturbation order \(b-1\) to the leading coefficient.
  Cancelling the common power \(b-1\) in \(\partial_z H/H_w\) gives the finite limit \(-\partial h_j\).
  Thus the normalized product has a coefficientwise limit, giving the same extraction order for the numerator and denominator in (5), even for complex coefficients.
  The \(2a\) rows give degree at most \(2am_0\le K/8\) and at most \((2a)!(S+1)^{2a}\) terms in the denominator \(Q_H\).
* On the \(a!\)-fold cover the labels are meromorphic by the root and reversed-root bounds.
  The exponential of the one-variable log mean of \(H\) in \(w\) lies between \(2^{-a}\sum|A_j(z)|\) and \(\sum|A_j(z)|\) for its coefficients \(A_j\).
  It stays bounded above and away from zero near the center for the fixed equation.
  The leading order thus cancels the negative label orders.
  Only unit labels can contribute positive contact, and the Euler derivative of a log quotient preserves its first positive order on the cover.
  Hence the product of discrepancies has order at least \(K\), allowing an identical zero.
* The argument derivatives of the labels on rays and circles are \(-\Im R_j\) and \(\Re R_j\).
  At a fixed regular point full degrees and nonzero roots exclude all but finitely many exceptional target arguments for the conjugate elimination.
  On a ray a nonzero real or imaginary part of the resultant has at most \((2a)!S^{2a}-1\) positive zeros by dividing by the lowest monomial and applying Rolle's theorem inductively.
  On a circle the Laurent exponents lie in \([-am_0,am_0]\).
  Integrating the hit counts with at most \(a\) labels per point bounds the variations even under permutation of labels.
  The interval \(1/K<s_0<2/K\) then supplies a regular circle with mean \(\sum_j|R_j|/\widetilde D=O_{r,S}(1)\) since \(K\le\widetilde D\).
* On this circle the signed constant and the four kernel groups by sign and side have total absolute center contribution at most \(\widetilde V/\widetilde D\).
  After sign and conjugation each kernel group has nonnegative real part, regardless of coincident roots.
  Comparing \(1+5|Z_j|^2\) with \(|1+\sqrt5 Z_j|^2\) for each group gives (9) by the center means.
  Normalizing the sum of absolute coefficients of \(Q_H\) to one thus bounds the mean of \(\log^+|Q_H\mathcal E|\) by \(O_{r,S}(1)\).
* Since \(\mathcal N\) is polynomial of degree at most \(a\) in its second variable, \(Q_H\mathcal E=\mathcal N(z,\widetilde R/\widetilde D)\) has pole order at most \(a\) per distinct point.
  In the rescaled disk removing the monomial of order \(K\) and multiplying by disk factors gives \(-Ky\) and positive Green terms for \(y=s-s_0>0\).
  The shifted depths sum to at most \(\widetilde B\).
  At a depth \(\lambda\), integration of the Green mean divided by \(y\) on \([\lambda/2,2\lambda]\) gives \(\lambda(1/2+\log2)\).
  At separated bounded depths the kernel is \(O(y\lambda/(y^2+\operatorname{dist}^2))\), and at separated large depths it is \(O(\lambda)\) by the bounded logarithmic derivative away from zero.
  The crossing estimate and the resulting strip bound give area \(O_r(\widetilde B/K)\) above \(Ky/8\) for the weighted Green sum.
  The Poisson term costs \(O_{r,S}(1/K)\) by the same crossing estimate for \(y\le1\) and its bounded mean majorant thereafter.
* For \(b\) nonzero terms of \(Q_H\), some coefficient on the radius has modulus at least \(e^{-s\deg Q_H}/b\).
  BS13 on one period gives small-set probability at most \(A_0 e^{-Ky/(8(b-1))}\) for the additional loss \(Ky/8\) if \(b>1\), with \(A_0\) absolute.
  For \(b=1\) there is no exceptional set from division.
  The integrated area is \(O_{r,S}(1/K)\), and \(s\deg Q_H+\log b+Ky/8\le Ky/4+O_{r,S}(1)\).
  Together the three losses leave \(-Ky/2+O_{r,S}(1)\).
  Discarding \(s\le s_0\) costs at most \(2/K\).
  The minimum discrepancy is at most \(C_{r,S}\widetilde D e^{-Ks/(2a)}\) by the geometric mean and \(Ks_0<2\), including the zero product.
  Its integral costs \(O_{r,S}(\widetilde D/K)\), in addition to the ray variation.
  This proves the area estimate and the integral bound on the complement in (13)–(14), with \(K\) replaceable by \(N\) in their costs.

In particular none of these steps uses an energy or a resultant of the enlarged list.
For \(s\ge\epsilon h(t)\) the two kernel measures in (20) are dominated by \(\gamma\), so both transforms are at most \(\epsilon^{-2}D\).
The reflected derivative uses \(1/(\cosh s-\cos v)\ll1/(s^2+v^2)\).
The separated reflection errors cost \(O(\widetilde V+J_{\widetilde\sigma})\).
At comparable depths \(\lambda\le1\), the inverse distance on angles \(v\le\lambda\) integrates to \(O(\lambda)\), and the bound \(C\lambda/v^2\) elsewhere costs the same after integrating the strip.
For \(\lambda>1\) only a bounded neighborhood of \(s=\lambda\) needs the integrable inverse distance.
This proves the error integral \(O(\widetilde M)\) in (21).
Charging \(C_\epsilon D\) only on the exceptional area and using (14) elsewhere gives the asserted imaginary-part integral since \(\widetilde D\le3D\) and \(D/N\ge1\).

In the half-cylinder comparison the radial averaging change of variables in C917 v99 (21) has Jacobian between \(1/2\) and \(3/2\).
The Cauchy–Riemann terms integrate by parts in the averaging variables after multiplication by \(s\).
The resulting absolute constant is unchanged by probability arclength.
The transition cutoff satisfies \(s|\chi_s|\le2\) and \(s|\chi_t|\le4\epsilon\) almost everywhere and lies in the overlap of the two estimated regions.
The floor leaves a collar at zero, and smoothing on compact strips after removing pole disks is valid by local Lipschitz continuity and decay at infinity.
In \(s-it\) the residue is the negative of the signed coefficient above.
A cutoff gradient of order \(1/\eta\) on a shrinking annulus of radius \(\eta\) therefore costs in the limit at most an absolute multiple of the depth times the absolute residue.
The sum costs \(O(\widetilde M)\), with no separation hypothesis.

Along rays avoiding the finitely many root directions, radial integration from infinity bounds \(\|\widetilde L\|_1\) by the integral of \(|\Re\widetilde R|\).
Using (2) to return to \(T\), the only term involving \(T\) on the right is bounded by \(C_0\sqrt\epsilon W\) with absolute \(C_0\).
Fixing \(C_0\sqrt\epsilon<1/2\) proves (1), including the original loss \(\mathcal R^-/D\).

### Energy and compensation at the actual degrees

I checked the current energy inequality in C917 v87 for both uses.
For smooth data its normalized analytic multipliers \(A,B\) satisfy \(|A|^2+|B|^2=1\).
Thus the row is contractive and the positive compressions of \(Z=T(A)T(A)^*+T(B)T(B)^*\) have log determinants at most zero.
The identity \(A/B+\overline{B/A}=1/(\bar A B)\) gives the full operator factorization (7).
For the analytic logarithms \(\alpha,\beta\) of those multipliers the missing negative positions give commutator trace \(\sum_{j>0}j\beta_j\overline{\alpha_j}\).
Exponential decay in the sum of indices survives multiplication by the exponentials with decay in the index difference.
Thus the path minus identity and its derivative have uniformly summable tails, giving uniform inverse convergence for the extended compressions and permitting integration of the finite log absolute determinant derivatives.
Taking real parts yields twice the pairing \([p_s-F_s,q_s-F_s]\) at smoothing depth \(s\), so this pairing is nonpositive.

The two damping factors in the cross evaluation give \(e^{-2s}\).
For reflected reciprocal bases \(u,v\) one has \(|1-u\bar v|\ge|u-v|\), and damping costs at most \(s\) in the logarithm by \(|1-e^{-2s}u\bar v|\ge e^{-s}|1-u\bar v|\).
The normalized distance \(|x-y|/(\max(1,|x|)\max(1,|y|))\) for the original bases \(x,y\) equals \(|u-v|\) on the same side of the circle and \(|1-u\bar v|\) on opposite sides.
For constant-one entries the product of the original distances \(|x-y|\) is the absolute actual-degree resultant.
In v87 (11) the term \(V_P\bar q\) cancels the corresponding cross loss, giving
\[
 2\mathcal D(F_s)+\mathcal R\le V\overline{F_s}+sV_PV_Q .
\]
For each fixed coprime input the smoothed moduli converge uniformly and their squared sum stays away from zero.
Lower semicontinuity of the Fourier sum gives (3) of v87 without a restriction on length or a sign assumption on \(\mathcal R\).

Write the normalized reduced pair at \(\zeta\) as \(U_\zeta,V_\zeta^{\rm pol}\), reserving \(V_\zeta\) for the sum of their degrees in v238.
Each unreduced polynomial has degree \(D_0\) and mean \(\mu\).
Common normalized factors subtract nonnegative means, so the sum of remaining means is at most \(2\mu\) and bounds the distinct depth cost.
The coefficients lie in \(\mathbb Q(\zeta)\) by normalized polynomial gcd reduction.
They are algebraic integers because cancellation deletes common occurrences from products of \(1-\gamma z\) with \(\gamma\) a conjugate of the unit or a root of unity, possibly rotated.
Thus the actual-degree Sylvester determinant \(R_\zeta\) is a nonzero algebraic integer.

For each \(n\mid l\), irreducibility of \(\Phi_n\) over \(\mathbb Q\) identifies the embeddings of \(\mathbb Q(\zeta)\) with the primitive \(n\)-th roots when \(\zeta\) has order \(n\).
The original coefficients are rational before rotation.
Every embedding preserves coprimality, normalization and nonzero leading coefficients, hence takes the reduced pair to the reduced pair at the image root.
Thus \(V_\zeta\) is constant on that orbit and the product of its resultants is the nonzero integer field norm.
Taking logs and dividing by the common \(N+V_\zeta\) on each orbit proves (7).
For \(n=1\) the pair is \(1,1\), \(V_1=0\) and \(R_1=1\).

The degree can genuinely vary across orbits.
For \(l=4,\ U=(1-z^2)^a,\ W_0=1,\ a\ge1\), the cyclotomic products cancel at \(-1\) and are disjoint at \(\pm i\).
The nontorsion factors cannot meet their nonidentity rotations since two distinct conjugates would then have equal fourth powers, contrary to the degree assumption.
Thus \(V_{-1}=2d\) while \(V_{\pm i}=2D_0\).
A single unweighted product estimate across all orders would leave the unequal denominators unjustified.

Set \(T_\zeta=\|L_\zeta\|_1\) and \(b_\zeta=(1+k_\zeta)(1+D_0/N)\).
For \(\mu\le1\) and \(|R_\zeta|\ge1\), (1) gives \(T_\zeta\ll_{r,S}b_\zeta\) since \(V_\zeta\le2D_0\).
With unit weights, the energy inequality and the pointwise upper bound for the log Euclidean norm give on this same subset
\[
 \frac{\log^+|R_\zeta|}{N+V_\zeta}
 \le\frac{V_\zeta}{2(N+V_\zeta)}
    \left(m(U_\zeta)+m(V_\zeta^{\rm pol})+T_\zeta+\log2\right)
 \ll_{r,S} b_\zeta .
\]
The factor \(1/2\) comes from \(2\max(p,q)=p+q+|p-q|\), with at most \((\log 2)/2\) added to the maximum.
The positive part vanishes on the complement.
In particular the degree factor is bounded by one before averaging, so no second factor \(1+D_0/N\) appears.
Using (7) for the negative costs in (1) gives
\[
 \frac1l\sum_{\zeta^l=1}T_\zeta
 \ll_{r,S}\frac1l\sum_{\zeta^l=1}b_\zeta
 =(1+\bar k)(1+D_0/N).
\]
No relation among the correcting pairs or equations at conjugate rotations is used.

### The lower bound and all lengths

The left side is exactly \(\Delta_l\) of C345 v962 (7) since the logarithms agree almost everywhere after reduction.
I checked the independence of that estimate from the approximation length.
For a prime \(q\mid l\) the projection \(g=(I-A_q)\log|Z|\) has norm at most \(2\Delta_l\) since \(A_q A_l=A_l\).
Take \(p=2\) unless \(q=2\), when \(p=3\).
Since \(q\ne p\), the deletion at \(n\) and \(pn\) is the same.
For the finite signed binomial list \(a\) representing \(U/W_0\), the divisors of \(pn\) divisible by \(p\) contribute exactly \((Ja)_n/p\) to \((Ja)_{pn}\).
The remaining divisors give \((K_p Jc)_n\) with \(c_i=a_{pi}\).
Since reciprocity gives \(P(z)=\prod_\beta(1-\beta z)\), the Fourier coefficients of \(-2(T_p-I/p)g\) at positive indices are
\[
 X_n=\mathbf1_{q\nmid n}\left(\frac{s_{pn}-s_n}{pn}+(K_p Jc)_n\right)
\]
with the reflected bases of C917 v116.
The density has norm at most \(6\Delta_l\).
Subtracting its Fejér convolution at each cutoff \(m\) costs at most another factor two and multiplies coefficient \(n\) by \(n/m\) through \(n=m\).
This gives \(W_\infty(X)\le12\Delta_l\) with the prescribed zeros and separate tests.

C917 v116 (2) applies with the singleton \(\{q\}\), \(c_0=1\), the finite integral correction above and all power degrees preserved.
Its small parameter is \(2(p+1)\mu\), equal to \(6\mu\) or \(8\mu\).
Either replacement shifts the argument of \(\Psi\) by a bounded amount and gives ratio tending to one.
The interpolation bound is uniform in \(q\) and the correction degrees.
Its cutoff is internal to that estimate and imposes no condition on \(N\).
This proves (6) even when \(N/D_0\) tends to zero.
The fixed-fraction assumption of v962 enters its subsequent approximation comparison, which is not used here.

Since \(Z\in1+z\mathbb Z[[z]]\), successive removal of the earlier binomials determines \(e_j\) as the negative residual coefficient at \(j\).
Inverses of integral series with constant one remain integral, and each coefficient uses finitely many factors.
Let \(W_*\) denote the sum in (8).
Removing the indicated exponents puts positive \(e_j\) into the denominator and negative \(e_j\) into the numerator with their absolute multiplicities.
Factoring each \(1-z^j\) gives admissible constant-one cyclotomic products and total degree \(D_0+W_*\) before any cancellation.
Only multiples of \(l\) survive below \(N\), so every rotation quotient is one modulo \(z^N\).
Equation (6) with \(r=1,S=2,\ H=w-1\) and \(k_\zeta=0\) gives
\[
  1+(D_0+W_*)/N\ge c\Psi(\log(1/\mu))
\]
with absolute \(c>0\) for sufficiently small \(\mu\).
Once the right side is at least two, subtracting one leaves at least half the right side uniformly in \(l,N\).
For \(N=1\) the sum is empty and the only coefficient tested is the constant.
For \(l\ge N\) all positive indices below \(N\) are removed.
If the original occupied positive indices already lie in \(l\mathbb Z\), the same rotation test applies directly to \(Z\).
These checks give (8) and the final bound for \(N\).

### Source evidence and limits

I checked the selected decisions and the relevant prior findings after the initial mathematical inspection.
The current mathematical prefixes through lines 539 of C917 v236, 410 of C345 v959, 204 of C345 v962 and 267 of C917 v116 reproduce the working SHA-256 digests in R2173, R2166, R2170 and R1705 respectively.
For C345 v956 through line 309 and C917 v87 through line 369, the current digests differ from those in R2164 and R1628 respectively.
For C917 v22 through line 216, the current digest differs from the digest of the initially requested input in R1522.
I checked the present crossing and radial estimates, the energy inequality and the formal recursion directly as detailed above.
I relied on the established singleton interpolation bound of v116 at the scope of its decision and the cited findings, without re-auditing its entire earlier chain.

I accept the recorded statements of Mil22, Kea Books edition, Lemma 5.9 and Theorem 5.10, pp. 83–84, for the primitive-root orbit, and Hay59, TIFR electronic edition, Part I §1.2 (1.2), pp. 1–4, for centered means including boundary zeros.
The latter use avoids the malformed Theorem 1 display.
I accept BS13, author-hosted journal edition, Theorem 2.1, p. 556, for measurable sets of positive measure with ordinary suprema and imaginary frequencies.
Den09 §1 fixes the total logarithmic convention, ABR01 (1.15)–(1.16) supplies the kernel normalization and Hun74 Lemma III.6.11 supplies the primitive-product attribution.
I used the cited local source evidence and checked applicability without reopening the external originals or independently auditing their proofs.
I found no unresolved source issue affecting these uses.
The comparison with C917 v94 and L485 concerns the earlier integral estimate with the model truncated below \(N\), giving the stated logarithmic factor at bounded measures and height.
It supplies no premise for (1).

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C917 v238 statement](../../claims/Yin_C_G0917_v238.md#statement) | Full fixed statement, complex weighted data, joint height, (1), integral reduction and rational approximation. |
| [Finding](#finding) | [C917 v238 auxiliary](../../claims/Yin_C_G0917_v238.md#auxiliary) | Outer function, unit truncation, moment estimates, large heights and (2). |
| [Finding](#finding) | [C917 v238 change](../../claims/Yin_C_G0917_v238.md#change) | Original energy, enlarged radius, both correction charges and parameter dependence in (3)–(5). |
| [Finding](#finding) | [C917 v238 remaining](../../claims/Yin_C_G0917_v238.md#remaining) | Common roots in the second list, exceptional area, interior bounds, cutoff comparison and absorption. |
| [Finding](#finding) | [C917 v238 rotations](../../claims/Yin_C_G0917_v238.md#rotations) | All of (6)–(7), actual degrees, orbit norms, positive logarithms and the average at every length. |
| [Finding](#finding) | [C917 v238 cost](../../claims/Yin_C_G0917_v238.md#cost) | Integral signs, strict cutoff, degree sum, uniform absorption in (8) and the concluding scope. |
| [Finding](#finding) | [C917 v236 statement](../../claims/Yin_C_G0917_v236.md#statement) | Original finite lists, germ, weights, actual degrees, depth conventions and resultant sign in (1). |
| [Finding](#finding) | [C917 v236 coordinates](../../claims/Yin_C_G0917_v236.md#coordinates) | Ray integration in (4), exponent interval and division by a unit for the enlarged germ. |
| [Finding](#finding) | [C917 v236 product](../../claims/Yin_C_G0917_v236.md#product) | Perturbation, repeated branches, contact order and sparse denominator in (5)–(6). |
| [Finding](#finding) | [C917 v236 variation](../../claims/Yin_C_G0917_v236.md#variation) | Argument variations, regular circle and signed kernel groups in (7)–(9). |
| [Finding](#finding) | [C917 v236 area](../../claims/Yin_C_G0917_v236.md#area) | Crossings, Green terms per distinct point, sparse division and both costs in (10)–(14). |
| [Finding](#finding) | [C917 v236 transfer](../../claims/Yin_C_G0917_v236.md#transfer) | Envelope and energy for original entries in (15)–(17), linear factors and real-part costs in (18)–(19). |
| [Finding](#finding) | [C917 v236 interior](../../claims/Yin_C_G0917_v236.md#interior) | Reflected derivative, separated depths and integrated errors in (20)–(21). |
| [Finding](#finding) | [C917 v236 cylinder](../../claims/Yin_C_G0917_v236.md#cylinder) | Absolute constants, overlap and residue charges in (23)–(24). |
| [Finding](#finding) | [C917 v236 powers](../../claims/Yin_C_G0917_v236.md#powers) | Integral irreducible reduction and monotonicity of the costs only. |
| [Finding](#finding) | [C345 v959 transfer](../../claims/Yin_C_G0345_v959.md#transfer) | Complex common denominator in (11), including common zeros and unrestricted initial degrees. |
| [Finding](#finding) | [C345 v956 statement](../../claims/Yin_C_G0345_v956.md#statement) | Probability measure, joint height and log conventions. |
| [Finding](#finding) | [C345 v956 radius](../../claims/Yin_C_G0345_v956.md#radius) | Positive measures and the first moment (3) at both thresholds. |
| [Finding](#finding) | [C345 v956 radial](../../claims/Yin_C_G0345_v956.md#radial) | Poisson majorization in (5) and the factor bound (7). |
| [Finding](#finding) | [C345 v961 radius](../../claims/Yin_C_G0345_v961.md#radius) | Geometry of the Lipschitz majorant in (7). |
| [Finding](#finding) | [C345 v961 transfer](../../claims/Yin_C_G0345_v961.md#transfer) | Lower mass of the variable kernel in (9) with an absolute height bound. |
| [Finding](#finding) | [C917 v87 statement](../../claims/Yin_C_G0917_v87.md#statement) | Reflection of reciprocal bases and positive real powers. |
| [Finding](#finding) | [C917 v87 weighted-entries](../../claims/Yin_C_G0917_v87.md#weighted-entries) | Opposite coprimality, positive weights, actual-degree resultant and constant pairs. |
| [Finding](#finding) | [C917 v87 energy](../../claims/Yin_C_G0917_v87.md#energy) | Both Fourier signs and (3) on the original weighted list and separately on the reduced pairs. |
| [Finding](#finding) | [C917 v87 smooth](../../claims/Yin_C_G0917_v87.md#smooth) | Contractive row and the factorization (7) for smooth data. |
| [Finding](#finding) | [C917 v87 commutator](../../claims/Yin_C_G0917_v87.md#commutator) | Commutator sign, decay and determinant limit giving the nonpositive pairing. |
| [Finding](#finding) | [C917 v87 arithmetic](../../claims/Yin_C_G0917_v87.md#arithmetic) | Cross evaluations, degree terms and removal of smoothing in (9)–(11). |
| [Finding](#finding) | [C917 v87 minima](../../claims/Yin_C_G0917_v87.md#minima) | Comparison of the ends of (2) yielding (3). |
| [Finding](#finding) | [C345 v962 statement](../../claims/Yin_C_G0345_v962.md#statement) | Rotation hypotheses, joint height, rate and fixed-fraction scope of the earlier conclusion. |
| [Finding](#finding) | [C345 v962 average](../../claims/Yin_C_G0345_v962.md#average) | Length-independent lower bound (7), projected coefficients and uniformity in the prime and products. |
| [Finding](#finding) | [C345 v962 resultants](../../claims/Yin_C_G0345_v962.md#resultants) | Normalized gcd, integrality, equivariance and the product argument in (8) restricted to each orbit. |
| [Finding](#finding) | [C345 v962 indices](../../claims/Yin_C_G0345_v962.md#indices) | Preservation of the unit and degree accounting in the finite Euler removal. |
| [Finding](#finding) | [C917 v22 euler](../../claims/Yin_C_G0917_v22.md#euler) | Existence and uniqueness by recursion for integral formal units, including negative exponents. |
| [Finding](#finding) | [C917 v99 resultant](../../claims/Yin_C_G0917_v99.md#resultant) | Padded determinant and its leading coefficient, without the length bound. |
| [Finding](#finding) | [C917 v99 roots](../../claims/Yin_C_G0917_v99.md#roots) | Local fixed multiplicities and extraction at the first nonzero perturbation order. |
| [Finding](#finding) | [C917 v99 contact](../../claims/Yin_C_G0917_v99.md#contact) | Order calculation on the finite cover for a unit germ. |
| [Finding](#finding) | [C917 v99 rays](../../claims/Yin_C_G0917_v99.md#rays) | Argument variation by positive real roots, up to (18). |
| [Finding](#finding) | [C917 v99 cylinder](../../claims/Yin_C_G0917_v99.md#cylinder) | Periodic half-cylinder inequality (21) and absolute constants. |
| [Finding](#finding) | [C917 v79 actual](../../claims/Yin_C_G0917_v79.md#actual) | Group decomposition and logarithmic mean in (4) on a regular circle. |
| [Finding](#finding) | [C917 v105 measure](../../claims/Yin_C_G0917_v105.md#measure) | Separate infima for the weighted positive coefficients through each cutoff. |
| [Finding](#finding) | [C917 v116 statement](../../claims/Yin_C_G0917_v116.md#statement) | All-power degree assumption and the singleton estimate (2) with fixed cutoff fraction one. |
| [Finding](#finding) | [C917 v116 projection](../../claims/Yin_C_G0917_v116.md#projection) | Projected linked correction, depth and norm in (1)–(2). |
| [Finding](#finding) | [C917 v94 statement](../../claims/Yin_C_G0917_v94.md#statement) | Comparison only with the earlier rational model and its integral estimate (2). |
| [Finding](#finding) | [L485 v1](../../ledger/Yin_L_G0485_v1.md#earlier) | Comparison only with removal of model degrees and the logarithmic factor in (1). |
| [Finding](#finding) | [C917 v236 decision-sparse-equations-at-arbitrary-order](../../claims/Yin_C_G0917_v236.md#decision-sparse-equations-at-arbitrary-order) | Selected finite argument and review scope before the common-root adaptation. |
| [Finding](#finding) | [C345 v959 decision-integral-prefix-rational-example](../../claims/Yin_C_G0345_v959.md#decision-integral-prefix-rational-example) | Selection of the complex denominator step. |
| [Finding](#finding) | [C345 v956 decision-rational-prefix](../../claims/Yin_C_G0345_v956.md#decision-rational-prefix) | Selection of the first moment and radial bounds. |
| [Finding](#finding) | [C917 v87 decision-weighted-length](../../claims/Yin_C_G0917_v87.md#decision-weighted-length) | Selected estimate including (3), independently of the lower estimate with a loss. |
| [Finding](#finding) | [C345 v962 decision-rotation-order-and-degree](../../claims/Yin_C_G0345_v962.md#decision-rotation-order-and-degree) | Selection of the projected mean, normalized reduction and finite binomial removal. |
| [Finding](#finding) | [C917 v22 decision-compatible-changes](../../claims/Yin_C_G0917_v22.md#decision-compatible-changes) | Selection of the Euler recursion. |
| [Finding](#finding) | [C917 v116 decision-prime-difference-after-deletions](../../claims/Yin_C_G0917_v116.md#decision-prime-difference-after-deletions) | Selected singleton inequality used by the rotation lower bound. |
| [Finding](#finding) | [Mil22 U001](../literature/Mil22/Yin_U001.md#cyclotomic-degree) | Lemma 5.9 and Theorem 5.10 over the rationals for each exact order. |
| [Finding](#finding) | [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) | Centered formula (1.2) with multiplicities and integrable circle zeros. |
| [Finding](#finding) | [BS13 U001](../literature/BS13/Yin_U001.md#bs13-u001) | Theorem 2.1, p. 556, ordinary suprema on a period with purely imaginary frequencies. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | Natural log total measure and normalized Haar convention. |
| [Finding](#finding) | [ABR01](../literature/ABR01/readme.md#selected-poisson-attribution) | Disk kernel and continuous harmonic reproduction for the common denominator. |
| [Finding](#finding) | [Hun74](../literature/Hun74/readme.md#primitive-products) | Lemma III.6.11 for primitive products over the integers, also proved locally. |
| [Finding](#finding) | [R2173](Yin_R_G2173_v1.md#finding) | Prior independent check of the finite v236 estimates through (24), including the two different pole charges. |
| [Finding](#finding) | [R2166](Yin_R_G2166_v1.md#finding) | Prior inspection of the complex common denominator and coefficient norm in v959. |
| [Finding](#finding) | [R2164](Yin_R_G2164_v1.md#finding) | Prior crossing and radial checks compared with the current v956 arguments. |
| [Finding](#finding) | [R1628](Yin_R_G1628_v1.md#finding) | Prior actual-degree and smoothing checks for v87 (3), with its separate qualification on (4). |
| [Finding](#finding) | [R2170](Yin_R_G2170_v1.md#finding) | Prior independent coverage of v962 (7), reduction and finite removal, including the scope of its interpolation input. |
| [Finding](#finding) | [R1705](Yin_R_G1705_v1.md#finding) | Singleton projection and finite-scale applicability in v116 (2). |
| [Finding](#finding) | [R1522](Yin_R_G1522_v1.md#finding) | Prior recursion and finite truncation discussion compared with the present v22 Euler section. |
