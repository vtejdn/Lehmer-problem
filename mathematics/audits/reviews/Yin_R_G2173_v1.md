---
author: Yin
---

# Independent review of sparse algebraic equations on a Taylor interval

## Finding

At 2026-12-26T14:14 UTC I found **no mathematical gap** in [C917 v236](../../claims/Yin_C_G0917_v236.md#statement), including (2), (3), (25) and the stated unrotated dyadic application.
The constants in the finite bound can depend only on \(r,S\) after the displayed losses are retained.
The application excludes the indicated equations on hypothetical shrinking sequences under the specified hypotheses.
It supplies no such equation for a general record and makes no decision on either alternative of the unrestricted problem.

Sheng Yin is the human author of this record.
I reviewed the whole fixed working candidate as a separate Codex agent in a fresh context, with no role in proof development or repair.
The input was lines 1–539, 32,336 bytes, SHA-256 `3815EF28CACD60E94493D927CBF731B744B117E00F2482CB523A1CC705EB9D90`.
I received the fixed input, scope, human requirements, proposed stress tests and the main agent's startup checks.
I formed my initial findings from the candidate and the requisite mathematical passages before consulting the input decisions, source evidence and the earlier dependency findings bound below.
I used no development dialogue, defense, draft or other review of v236.
This is an intermediate mathematical review without formal verification or adoption.

### Normalization and truncation

For \(P(0)=1\) write \(P=\prod_x(1-z/x)\) with repetitions.
The mean logarithm is the sum of the positive depths, and the log modulus is bounded above by this sum plus \(\deg(P)\log 2\).
Twice the integral of the positive part minus the mean gives the claimed absolute integral bound.
Thus \(M>D\) already implies \(T\le(1+2\log 2)M\).
Otherwise \(T+M\le(2+2\log 2)D\), including empty lists and constant entries.
All integrals here use natural logarithms and \(d\nu=dt/(2\pi)\).

Applying \(z\,d/dz\) to the normalized logarithms at zero gives the rational sum of \(c_i z/(z-x)\) over the roots.
On every ray avoiding the root directions, \(\partial_s u=-\Re R\) and \(u\) tends to zero as \(s\to\infty\), giving \(L(t)=\int_0^\infty\Re R\,ds\).
Simple poles are locally absolutely integrable in two real dimensions, also at the boundary, and \(R=O(e^{-s})\) at infinity for fixed data.
This proves (4) without continuing a fractional power across a zero.

There are at most \(S-1\) positive occupied exponents since \(H(0,w)\ne0\) as a polynomial.
For the empty interval with upper endpoint \(U=N/J^j\), an integer exponent below \(\lceil U\rceil\) is strictly below \(U\), hence below \(U/J\) if positive.
The deleted terms have order at least \(K=\lceil U\rceil\), and dividing by the common power of \(w\) divides the substitution by a unit.
The specialization is still nonzero and vanishes at one, so \(1\le a\le r\) and the two extreme coefficients are nonzero polynomials.
This includes \(K=1\) and \(m_0=0\).
A single monomial cannot meet the hypotheses.

### The determinant and the order at zero

In the two slots of size \(a\), division of the second block of shifted rows by \(H+\tau\) leaves the leading triangular block of determinant \(A_a^a\) and multiplication by the second entry modulo the first.
At generic \(z\), avoiding finitely many critical values and a zero root gives simple nonzero perturbed roots.
Evaluation then gives the leading coefficient in \(v\) as \(A_a^a\prod_j\big(h_j(\tau) H_w(z,h_j(\tau))\big)\), where \(h_j(\tau)\) denotes a perturbed root.
At a nonzero root of multiplicity \(k\), writing \(\tau=\delta^k\) and \(w=h+\delta v_0\) gives \(k\) separate limiting values of \(v_0\), all nonzero.
Each derivative has order \(k-1\) in \(\delta\), so the group contributes order \(k-1\) in \(\tau\).
Consequently \(Q\ne0\) and the distinct count is constant away from the zeros of \(A_0 A_a Q\).
Each separated local root disk retains its multiplicity and one distinct root, analytic by the implicit function theorem applied to the derivative of order \(k-1\).

For \(H=(w-h)^k g\), cancellation in \(\partial_z H/H_w\) leaves the limit \(-\partial h\), with the Euler derivative at fixed \(w\) in the numerator.
The normalized factors therefore tend to \(v-R_j/D\).
The finite coefficientwise limit forces all numerator coefficients below the selected order of \(\tau\) to vanish at generic \(z\), hence identically.
Substitution of \(v=R/D\) gives \(\mathcal N(z,R/D)/Q=\prod_j((R-R_j)/D)\).
All \(a\) rows of the second block must contribute \(v wH_w\) to the leading coefficient.
Each determinant term uses \(2a\) entries of \(z\)-degree at most \(m_0\) and at most \(S+1\) terms per entry at this extraction, proving both bounds in (6).

The permutation on a punctured disk is killed by \(z=t_0^{a!}\).
The leading coefficient bound for roots and the reversed bound give at most polynomial growth there, so the labels are meromorphic.
The exponential of the circle mean in \(w\) lies between \(2^{-a}\sum_j|A_j(z)|\) and \(\sum_j|A_j(z)|\) by factorization.
These bounds stay positive and finite near zero for the fixed input.
The coefficient of \(\log|z|\) is therefore zero, giving the asserted cancellation of \(\operatorname{ord}_0 A_a\) with the negative root orders.
Positive orders give no contact with a unit.
For \(G/h_j=1+c t_0^n+\cdots\) with \(c\ne0,\ n>0\), the leading term of \(R-R_j\) is \((n/a!)c t_0^n\).
All other differences are regular there, and an identical branch gives a zero product.
Neither a discriminant order nor a coefficient lower bound is charged.

I tested simultaneous degeneracies with odd \(m\ge1,\ k\ge2,\ \zeta\delta\eta\ne0,\ \delta\ne-1\) and
\[
 H=(z^m-\zeta)(z^m w-1)(w-z^m)(w-1)^k(w-1-\delta)
                  ((w-1)^2-\eta z^m).
\]
Here \(a=k+5\), the support has at most \(5(k+6)\) terms and \(m_0\le4m\).
For \(G=(1-z^n)^\alpha,\ \alpha>0,\ N=n>64am\), take \(r=a,\ K=N\).
Both extreme coefficients vanish at zero, two labels interchange, and at \(z^m=\zeta\) the entire equation vanishes.
The contact is \(kn+m\), whereas the product order is \((k+1)n+m\) because the distinct constant \(1+\delta\) gives another discrepancy of order \(n\).
The orders \(m,-m\) give nonzero constant discrepancies and the two ramified labels each contribute \(m/2\).
As \(\delta\) tends to zero the generic perturbation order jumps at the limit from \(k-1\) to \(k\), so the former leading coefficient polynomial can tend to zero.
The argument normalizes the actual nonzero polynomial separately at each input.
For an exact test take \(G=1-z^m\) and \(H=(w-1+z^m)^k\) with \(N\) large enough to retain all terms.
Every discrepancy is then identically zero despite the boundary poles of \(R\).

### Variation and the comparison circle

On a regular ray the lifted argument has derivative \(-\Im R_j\) in \(s\), and on a regular circle it has derivative \(\Re R_j\) in \(t\).
At a fixed regular point, coincidence with a conjugate after rotation requires \(h_i=e^{2i\beta}\overline{h_j}\), leaving only finitely many exceptional \(\beta\).
The degrees there are full.
On a ray the nonzero resultant has at most \((2a)!S^{2a}\) terms.
A nonzero real or imaginary coefficient part shares its positive zeros.
After division by the lowest monomial, differentiation reduces the term count by at least one, so Rolle's theorem gives at most \((2a)!S^{2a}-1\) distinct positive zeros by induction.
On a circle the two blocks give Laurent exponents in \([-am_0,am_0]\), hence at most \(2am_0\) distinct hits for generic \(\beta\).
This gives zero variation when \(m_0=0\).

For each label, translates of \(\beta\) strictly between successive partition values require separate points in the open partition intervals.
The interiors are disjoint, and the endpoints of a full turn cause no double count.
Integrating the counts over \(2\pi\) gives the absolute increments, with at most \(a\) labels at any one point even at persistent multiplicity.
Taking suprema and exhausting each regular ray gives (7)–(8).
The sums are measurable and invariant under permutation.
An interval of length \(1/K\) therefore contains a regular \(s_0\) as required, also avoiding the finitely many root radii, with \(\int\sum|R_j|/D\,d\nu\ll_{r,S}1\) since \(m_0\le K\le D\).

For \(J(w)=(1+w)/(1-w)\), the two formulas for \(z/(z-x)\) are \((1-J(z/x))/2\) inside the root radius and \((1+J(x/z))/2\) outside.
On \(|z|=\rho=e^{-s_0}\) the latter kernel is the conjugate of \(J(\bar x e^{it}/\rho)\).
After signs and conjugations the four kernel groups and the absolute constant have total center value
\[
             \frac{V+|\sum_i c_i\deg P_i|}{2D}\le V/D .
\]
Their real parts are nonnegative.
Cauchy–Schwarz gives \(1+|R/D|^2\le\prod_j(1+5|Z_j|^2)\le\prod_j|1+\sqrt5 Z_j|^2\).
Each \(1+\sqrt5 Z_j\) is holomorphic and zero-free on a neighborhood of the closed disk, giving (9) by its center value.
With \(\sum |Q_j|=1\) for the coefficients of \(Q\), the mean of \(f\) is at most
\[
 a\log 2+a\int\log^+|R/D|\,d\nu+\int\sum_j|R_j|/D\,d\nu .
\]
No coefficient of the numerator has been estimated separately.

### Area and division by the sparse polynomial

For \(\rho>0\), the positive crossing of \(J_\sigma\) has value \(\rho\) by continuity and decrease.
The area in (10) is the integral of the crossing radius.
I checked the disjoint selection in C345 v956.
At a crossing \(s\), summing over annuli forces a ball of radius \(2^js\) with mass at least \(\rho(2^js)^2/(16(j+1)^2)\), since otherwise the upper bound is at most \((\rho/4)\sum_{j\ge0}(j+1)^{-2}<\rho\).
For each \(j\), selecting a radius at least half the remaining supremum and discarding all intersecting closed balls covers their centers within three selected radii.
No positive radius can remain indefinitely on the finite circle.
Disjointness bounds the integrated majorant by \(O(2^{-j}(j+1)^2\sigma(\mathbb T)/\rho)\), summable without a restriction on atoms.
The zero measure has empty crossings.

For a disk factor at \(\alpha=e^{-\lambda+i\phi}\), the Green function is the negative log modulus of \((z-\alpha)/(1-\bar\alpha z)\).
The circle mean is \(\min(y,\lambda)\), also at \(y=\lambda\).
The integral of this mean divided by \(y\) on \([\lambda/2,2\lambda]\) is exactly \(\lambda(1/2+\log 2)\).
Summation and the integral bound for superlevel sets give (11) for this part.
At separated depths with \(y\ge1\) or \(\lambda>2\), the log derivative of the hyperbolic denominator is bounded on the intervening interval starting at \(|y-\lambda|\ge1/2\).
Its length is \(2\min(y,\lambda)\), giving a strip of width \(O_c(\sum\lambda/K)\).
For the remaining separated depths the numerator increment is \(O(y\lambda)\) and the denominator controls \(y^2+\operatorname{dist}(t,\phi)^2\).
Applying (10) at a constant multiple of \(K\) proves the rest of (11).
This split avoids integrating a \(1/y\) tail over all depths.

Rescale by \(z=e^{-s_0}\xi\).
The function \(Q\mathcal E=\mathcal N(z,R/D)\) has at most an order \(a\) pole at each distinct interior pole of \(R\), irrespective of its residue.
Multiplying by \(\xi^{-K}\) and the corresponding disk factors to power \(a\) leaves a holomorphic rational function on a neighborhood of the closed disk with the same boundary modulus.
The numerator satisfies the polynomial Poisson upper bound and the zero-free denominator has harmonic log modulus.
Undoing the multipliers gives \(-Ky\) and **positive** Green terms in (12).
The shifted depths sum to at most \(B\).
For \(U_f\), the bound \(C yJ_{f\nu}\) up to depth one and \(C\int f\,d\nu\) thereafter give exceptional area \(O_{r,S}(1/K)\) at \(Ky/8\).

On any radius some Fourier coefficient has magnitude at least \(e^{-s\deg Q}/l\).
On \([0,2\pi]\) the \(l\) frequencies in BS13 are purely imaginary, so the exponential prefactor is one.
If the stated small-value set has positive probability \(p_0\), comparison of suprema gives \(1\le(A/p_0)^{l-1}e^{-u}\).
For \(l>1,\ u=Ky/8\), integration gives at most \(8A(l-1)/K\) in area.
For \(l=1\) the set is empty.
Off this set, \(s\deg Q+\log l+Ky/8\le Ky/4+1/4+\log l\).
The two other allowances of \(Ky/8\) leave \(-Ky/2\) up to a bounded additive term.
Discarding the first strip costs less than \(2/K\), and converting \(y\) to \(s\) in the minimum costs a factor at most \(e\).
The zero product gives an exact match at every regular point.
Otherwise the geometric mean bounds the minimum, and \(|\Im R|\) is bounded by the sum of the label magnitudes \(\sum|\Im R_j|\) plus the discrepancy.
The exponential integrates to \(2aD/K\) before the constant in (13), proving (14) without choosing a global label.

### The signed boundary estimates

The measure \(\sigma\) in (15) counts interior occurrences with absolute weights and has mass \(M\).
The envelope dominates \(b_D\) and has Lipschitz constant one.
At a positive contribution of radius \(r\) centered at \(v\), the inequality \(r^2+\operatorname{dist}(t,u)^2\le3(r^2+\operatorname{dist}(v,u)^2)\) follows from \(\operatorname{dist}(t,v)<r\).
Thus the envelope above its floor is bounded by \(b_{D/3}\), even for an unattained supremum.
The floor costs one in \(D\int h\), and \((T+M)/D\) is absolutely bounded.
This proves all of (15).

C917 v87 (3) uses exactly the positive magnitudes on the two sides, actual degrees and both Fourier signs.
I checked the energy normalization in its proof.
For fixed smooth data the row of the two analytic multipliers is contractive since their squared moduli sum to one.
The identity \(A/B+\overline{B/A}=1/(\bar A B)\) gives the multiplicative commutator on the full nonnegative modes.
The missing negative positions give trace \(\sum_{k>0}k\beta_k\overline{\alpha_k}\) with the sign in v87 (8).
Exponential entry decay of the commutator in the sum of indices survives conjugation by matrices with exponential decay in the distance from the diagonal.
It gives summable tails for the path minus identity and its derivative, hence uniform convergence of the inverses of the extended finite compressions for large sizes and convergence of the log absolute determinant integrals.
The two doubled analytic coefficients give twice the real pairing as the limit of the log determinants.
Contractivity gives a nonpositive pairing.

For smoothing depth \(s\), the Fourier coefficient of a reflected log factor at \(k>0\) is \(-(e^{-s}u)^k/(2k)\).
Thus the evaluation point is \(e^{-s}\bar u\), with two damping factors in the cross evaluation.
The identity \(|1-rz|^2-r|1-z|^2=(1-r)(1-r|z|^2)\) costs at most \(s\) per pair for \(r=e^{-2s}\).
For reflected bases \(u,v\), \(|1-u\bar v|\ge|u-v|\) handles original bases on the same side, with the normalized original distance equal to \(|1-u\bar v|\) on opposite sides.
For constant-one polynomials the product of the distances between original reciprocal root bases gives the absolute resultant.
The cross evaluation therefore contributes at least \(\mathcal R-V_P\bar q-sV_PV_Q\) in v87 notation.
In its (11) the \(V_P\bar q\) cancels, giving \(2\mathcal D(F_s)\le V\overline{F_s}-\mathcal R+sV_PV_Q\).
Uniform convergence of the two moduli for each fixed input and absence of common zeros give uniform convergence of \(F_s\).
Lower semicontinuity of the Fourier sum suffices, even for arbitrarily small positive weights or repeated boundary zeros.

Now \(F\) exceeds the maximum of \(p,q\) by at most \((\log 2)/2\), so \(\bar F\le(M+T+\log 2)/2\).
Consequently (17) costs \(O(DW)\), retaining a negative log resultant.
Integration of \(j^2e^{-2|j|s}\) gives \(|j|/2\) for each nonzero mode.
Cauchy–Schwarz on the strip of area \(2\epsilon\int h\) costs \(O(\sqrt{\epsilon(1+T+M)W})\) for the change of \(U_F\).
The limit to the boundary is valid by continuity.

For each fixed source point \(u\), restrict to \(\operatorname{dist}(t,u)\le\sqrt{2\epsilon}\,h(u)\).
The relative radius change is at most \(\sqrt{2\epsilon}\), the logarithmic derivative in log scale is bounded by \(s\coth s+s\coth(s/2)\), and the omitted fixed-radius kernel mass is \(O(\sqrt\epsilon)\).
This gives a lower bound on mass in the output angle.
For \(v=p,q\) the needed sign follows from
\[
           U_v-v=U_F-F+(F-v)-U_{F-v}.
\]
The nonnegative defect \(F-v\) has integral at most \(\bar F\) since \(\bar v\ge0\).
Integrating the kernel lower bound against that defect gives \(\int(U_v-v)\,d\nu\le C\sqrt\epsilon W\) after including the change of \(U_F\).
The negative part of \(U_v-v\) is at most \(Vy/2\) by the same squared-modulus identity with \(r=e^{-y}\).
Adding twice its integral proves (16).

For a reflected base the radial derivative is \((K_{s+\lambda}-1)/2\), with the angle shifted by the root argument.
The Euler derivative has the opposite real sign.
Thus (18) equals \(V\int y\,d\nu+2\int(U_p-p+U_q-q)\,d\nu\) at the variable radius.
The **sum** of these signed changes is essential.
The identity holds along each ray off the boundary zero directions, and the kernels are nonnegative.
Undoing reflection for the real part replaces the kernel by \(K_{|s-\lambda|}\) in an absolute upper bound.
Outside the comparable strip the kernel parameters differ by at most a factor three, giving uniform comparison also across parameter one.
Inside it the integral over the full angles costs \(3\lambda/2\) by unit mass, ignoring one null radius.
With multiplicities and absolute weights this costs \(O(M)\), proving (19).

### Interior poles, the cutoffs and absorption

The reflected analytic log has real part \(U_L\) after restoring its constant.
The modulus of the Euler derivative of the analytic Poisson kernel is \(1/(\cosh s-\cos v)\).
For \(s\ge\epsilon h(t)\) it gives a bound \(C J_{|L|\nu}(t,s)\), and \(J_\gamma(t,s)\le\epsilon^{-2}D\).
Subtracting actual and reflected linear derivatives gives numerator modulus \(2e^{-s}\sinh\lambda\) over the product of the two linear denominators.
Factoring \(2e^{-s}\) from that product gives exactly \(H_\lambda\).

For separated depths and \(\lambda\le1\), both hyperbolic denominators control \(s^2+v^2\).
For \(\lambda>1\) their geometric mean controls \(e^{\max(s,\lambda)}\) there.
The weighted sum is bounded by \(C(V+J_\sigma)\).
On comparable depths with \(\lambda\le1\), the inverse distance integrates to \(O(\lambda)\) on \(v\le\lambda\), while \(\int_\lambda^\pi\lambda v^{-2}\,dv\le1\) multiplies a strip of length \(3\lambda/2\).
For larger \(\lambda\) the strip \(|s-\lambda|\le1/2\) costs \(O(1)\) since the second square root absorbs \(\sinh\lambda\), leaving an integrable inverse distance.
The rest costs \(O(\lambda)\).
This proves (20)–(21).
Only the intersection with \(\mathcal B\) needs the term \(C_\epsilon D\), so (13)–(14) give (22) since \(D/K\ge1\).

With \(y=-t\), \(z=e^{-(s+iy)}\) is holomorphic.
I checked the half-cylinder inequality of C917 v99 with the common factor \(1/(2\pi)\) on all integrals.
The vanishing angular integral of a derivative on the lifted circles gives \(M_x'(\rho)=2\operatorname{avg}_\alpha e^{-i\alpha}\bar\partial J(x+\rho e^{i\alpha})\).
After scaling \(\rho\) by \(s\), the map \((s,y)\mapsto((1+v_1)s,y+sv_2)\) has Jacobian \(1+v_1\ge1/2\), so the change of variables costs at most four in integrals weighted by \(s\), even with winding.
This controls the difference from the smooth radial average.
For \(J=A+iB_2\), the two derivatives of \(A\) are \((B_2)_y+2\Re\bar\partial J\) and \(-(B_2)_s+2\Im\bar\partial J\).
In \(s\partial_s A^\circ\) the factor \(s\) turns those derivatives of \(B_2\) into derivatives in the averaging variables.
Integration by parts against the compact kernel and the same change of variables give the right side of (23).
Integration from infinity gives \(\int |A^\circ|\,dx\le\int s|\partial_s A^\circ|\,dx\).

For fixed data first cut out disjoint pole disks with doubled disks still disjoint and inside the cylinder.
The lower floor leaves a collar of width \(\epsilon/D\) at zero, and truncation at large depth costs \(O(R_0 e^{-R_0})\) with an input-dependent constant.
Convolution on the periodically lifted compact strip commutes with the weak derivatives by integration along lines.
For a nonnegative mollifier of radius \(\delta\), the last integral is at most \(\int(s+\delta)|\bar\partial J|\) before taking the limit.
This justifies (23) for the cut functions.

At an interior pole of depth \(\lambda\) the residue in \(s+iy\) is \(-\sum_i c_i\operatorname{mult}_x P_i\).
For residue \(r_x\), integration against the disk cutoff gradient on the annulus costs at most
\[
           C(\lambda+2\eta)(|r_x|+C_x\eta)
\]
by integrating \(|r_x|/\operatorname{dist}+C_x\) with gradient \(O(1/\eta)\).
One takes \(\eta\downarrow0\) for a fixed finite list before any sequence limit, so no separation bound or uniform control of \(C_x\) is required.
The limsup sums to \(O(M)\).
All other terms pass by local integrability and decay.
On the transition of \(\chi\), \(s|\chi_s|\le2\) and \(s|\chi_t|\le4\epsilon\).
Thus \(s|R\bar\partial\chi|\le C(|\Re R|+|\Im R|)\) on that transition, which lies in both integration regions.
Equation (22) covers the imaginary part there and (19) covers the real part there and in the remaining part of (4).
This proves (24) with an absolute constant.
Only \(C\sqrt\epsilon\,W\) reintroduces \(T\), since the exceptional area does not involve the variable radius.
Fixing \(C\sqrt\epsilon<1/2\) first and using \(D/K\le(16r)^S(1+V/N)\) gives (2).

### Moving multiplicities and arithmetic consequences

For a test with nearly canceling entries take positive integers \(n,L_0,b\), \(\lambda>0\), \(0<\theta<2\pi\) and
\[
 P_+=(1-e^\lambda z^n)^{L_0},\qquad
 P_-=(1-e^{\lambda+i\theta}z^n)^{L_0},\qquad c_\pm=\pm1/b .
\]
Then \(H=w-1\) has contact \(N=n\).
Writing \(a_0=L_0/b\), there are \(2n\) distinct poles of depth \(\lambda/n\), each with cylinder residue of modulus \(a_0\).
Thus \(B=2\lambda,\ M=2a_0\lambda,\ V=2na_0\), and direct evaluation at the roots gives
\[
           \mathcal R=n a_0^2\big(\lambda+\log|1-e^{i\theta}|\big).
\]
For fixed \(\lambda,a_0\), \(T\to0\) as \(\theta\to0\) by translation of a continuous boundary logarithm, while \(\mathcal R^-\) can be arbitrarily large.
The two pole charges and the resultant loss are kept separate throughout.
At \(\lambda=0\) the poles are on the boundary and \(B=M=0\), as required by the collar argument.
For just \(P_+=(1-z^n)^{L_0}\) the same equation has contact \(n\) and \(T=a_0\|\log|1-z|\|_1\) by invariance of probability arclength under powering.
Here \(V/N=a_0\), which tests both vanishing weights and arbitrarily large linear growth.

An integral constant-one polynomial is primitive.
Primitive products stay primitive by reduction modulo every prime, so clearing denominators yields primitive integer irreducibles whose constant terms are units.
Choosing each constant term one fixes the signs.
Distinct such irreducibles cannot share a complex root by coprimality over \(\mathbb Q\).
Normalized logarithms add near zero, so collecting identical factors preserves the germ and \(L\) even for real weights.
The triangle inequality and nonnegative measures show that \(V,M\) cannot increase, and the set of interior roots can only shrink.
The remaining resultants are nonzero integers, so the loss vanishes even with the recomputed degree.
For \(X,Y\) before reduction one has \(M=(m(X)+m(Y))/b,\ B\le m(X)+m(Y)\).
This proves (3) also for common factors, complete cancellation and growing \(b\).

Under fixed bounds on \(M,B\) the estimate is \(T\le A+C V/N\), with \(A,C\) independent of the equation and of the input in that range.
Once \(T>2A\), every admissible \(N\) satisfies \(N\le2CV/T\).
Also \(V\to\infty\) by the initial root bound.
This proves (25) uniformly for fixed \(r,S\) and rules out exact equations eventually by taking \(N\) arbitrarily large at that input.

For C917 v96 I checked the first divergence in (3).
Use the original signed occurrences before cancellation, the common power condition on the main list, \(b\to\infty\), \(m(X)+m(Y)\le M_0<(\log 2)/8\), and the additional weights of modulus at most one with \(\sum_i m(P_i)\to0\).
These give bounded \(B,M\) and the raw degree in v96.
Whole-germ integrality gives integer Euler exponents by successive division by the previously fixed binomials.
Finite support would force the rational logarithmic derivative to have only torsion poles, contrary to the surviving residue.
For \(n>0\) the exterior correction to \(-2\widehat L(n)\) in the negative formal log is \(c(\gamma^n-\bar\gamma^{-n})/n\) per exterior base of weight \(c\).
This follows from reflection to \(1/\bar\gamma\), with radial square-sum convergence for circle bases.
Both lists are invariant under conjugation because all coefficients and weights are real.
Thus \(-2L\,d\nu\) is real even and works at every horizon.
On a bounded-\(T\) subsequence its variation would be uniformly bounded.
C917 v95 (2) then applies eventually with the unweighted additional depth tending to zero and \(\log b>A\) in its notation.
Holding each such input fixed and increasing the horizon \(H\) of v95 makes \(H(1-A/\log b)\) unbounded.
Finite absolute mass of the infinite integer list contradicts its infinite support.
This use of the reviewed v95 theorem needs neither a bound on the omitted finite tail nor a rate of divergence.

For the dyadic example the full lists have integral coefficients by symmetry, degree \(d\) since every conjugate is nonzero, and \(m(F_j)=j\mu\) with all collisions counted.
For \(b=2^k\), eventually \(k\ge1\), v25 (16) gives \(F_{2b}/F_b\equiv1\bmod 2^{k+1}\) as a formal unit in the orientation needed here.
I also checked the dyadic congruence by \(F_{2j}(z^2)=F_j(z)F_j(-z)\).
Reduction modulo two gives the first step, and replacing \(F_j\) by \(F_j+2^k A\) changes the product by a multiple of \(2^{k+1}\) for \(k\ge1\), since the two cross terms agree modulo two.
The scaled binomial coefficient \(2^{(k+1)l}\binom{1/b}{l}\) has valuation \(l-v_2(l!)\ge1\) for \(l\ge1\).
At odd primes the coefficient recursion divides by a unit.
This checks integrality of the entire constant-one root.

Minimality gives \(u_0\le b\mu<2u_0\) eventually and \(b\to\infty\).
The total measure \(3b\mu<6u_0<(\log 2)/8\) has the required fixed margin.
The difference \(b\mu>0\) forces an uncanceled interior divisor and hence a nontorsion pole.
Each negative exterior base has its square on the positive list before cancellation.
It follows that \(T\to\infty\) and \(V=2d/b\) before reduction, giving \(N/(d/b)\to0\) uniformly over the allowed equations.
There is no assertion for growing \(r,S\), for arbitrary rotations, or of existence of shrinking records.

### Source evidence and scope of reuse

I accept the centered circle formula in Hay59, TIFR electronic edition, Part I §1.2, pp. 1–4, (1.2), with the boundary-zero justification recorded there.
The malformed electronic Theorem 1 display is unnecessary.
I accept the measurable-set inequality as stated in BS13, author-hosted journal edition, Theorem 2.1, p. 556, for complex coefficients and ordinary suprema.
Hun74, Lemma III.6.11, pp. 162–163, supplies the attribution for primitive products, also proved locally.
I checked the cited local source evidence and the hypotheses at each use, without reopening original editions or auditing their proofs.
I found no unresolved source issue at these interfaces.
The introductory comparisons with v97, v99 and v100 supply no finite estimate used as a premise here.

I checked the selected decisions and relevant bindings and reasoning of the dependency findings listed below.
The mathematical texts before assessment with one final LF in C917 v99, v96, v41, v25 and C345 v961 match their reviewed digests.
For v95, reversing only the two documented link edits on lines 84 and 340 in memory reproduces the digest in R1648.
I use its reviewed infinite-list conclusion at the interface verified above.
The corresponding digests for C917 v79, v87 and C345 v956 differ from their earlier review inputs.
Their decisions describe an attribution addition, a clarification of an additive loss and prose qualifications respectively.
I checked the current mathematical passages directly and used the earlier findings for comparison only at those steps.
This review does not repeat the entire upstream proof chain or assess the original Task for completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C917 v236 statement](../../claims/Yin_C_G0917_v236.md#statement) | Finite real weights, signs, multiplicities, contact, (1)–(3) and the scope of the dyadic statement. |
| [Finding](#finding) | [C917 v236 coordinates](../../claims/Yin_C_G0917_v236.md#coordinates) | Ray integration, integrability, the large measure case, integer truncation and the unit at zero. |
| [Finding](#finding) | [C917 v236 product](../../claims/Yin_C_G0917_v236.md#product) | The two degree slots, multiplicities, extraction, support and order in (5)–(6), including identity. |
| [Finding](#finding) | [C917 v236 variation](../../claims/Yin_C_G0917_v236.md#variation) | Both argument derivatives, elimination counts, circle selection, five groups and the normalized product. |
| [Finding](#finding) | [C917 v236 area](../../claims/Yin_C_G0917_v236.md#area) | Crossings, Green and Poisson bounds, rescaling, poles, sublevel integration and (10)–(14). |
| [Finding](#finding) | [C917 v236 transfer](../../claims/Yin_C_G0917_v236.md#transfer) | Weighted radius, energy, kernel mass, signed changes and actual real part in (15)–(19). |
| [Finding](#finding) | [C917 v236 interior](../../claims/Yin_C_G0917_v236.md#interior) | Reflected analytic log, correction at all depths and the exceptional integral in (20)–(22). |
| [Finding](#finding) | [C917 v236 cylinder](../../claims/Yin_C_G0917_v236.md#cylinder) | Orientation, (23), smoothing, cutoff gradients, residues, (24) and uniform absorption. |
| [Finding](#finding) | [C917 v236 powers](../../claims/Yin_C_G0917_v236.md#powers) | Integral cancellation, (3), uniform (25), v96 hypotheses and the full dyadic argument. |
| [Finding](#finding) | [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) | TIFR Part I §1.2, (1.2), centered means with multiplicity and circle zeros. |
| [Finding](#finding) | [BS13 U001](../literature/BS13/Yin_U001.md#bs13-u001) | Theorem 2.1, p. 556, measurable subsets of one period, complex coefficients and imaginary frequencies. |
| [Finding](#finding) | [Hun74 primitive products](../literature/Hun74/readme.md#primitive-products) | Lemma III.6.11 over the integers and primitive products for factorization. |
| [Finding](#finding) | [C917 v97 statement](../../claims/Yin_C_G0917_v97.md#statement) | Introductory comparison only, complex linear model with integral Taylor prefix. |
| [Finding](#finding) | [C917 v100 statement](../../claims/Yin_C_G0917_v100.md#statement) | Comparison only, dependence of (2) on the order of the root. |
| [Finding](#finding) | [C917 v100 rotations](../../claims/Yin_C_G0917_v100.md#rotations) | Comparison only, product over determinations and the factor of the root order. |
| [Finding](#finding) | [C917 v99 statement](../../claims/Yin_C_G0917_v99.md#statement) | Earlier support and length estimate for integral equations, for comparison. |
| [Finding](#finding) | [C917 v99 resultant](../../claims/Yin_C_G0917_v99.md#resultant) | Padded determinant and leading coefficient in the second indeterminate. |
| [Finding](#finding) | [C917 v99 roots](../../claims/Yin_C_G0917_v99.md#roots) | Perturbed multiple roots, regular labels, lowest coefficient and limiting quotient. |
| [Finding](#finding) | [C917 v99 contact](../../claims/Yin_C_G0917_v99.md#contact) | Meromorphic cover, balance of orders and derivative contact. |
| [Finding](#finding) | [C917 v99 rays](../../claims/Yin_C_G0917_v99.md#rays) | Argument variation (18) for the radial labels, using the number of terms only. |
| [Finding](#finding) | [C917 v99 cylinder](../../claims/Yin_C_G0917_v99.md#cylinder) | Full proof of (21) for periodic continuously differentiable functions. |
| [Finding](#finding) | [C917 v79 actual](../../claims/Yin_C_G0917_v79.md#actual) | The four kernel groups and the real constant in the proof of (4), rescaled for signed weights. |
| [Finding](#finding) | [C345 v956 statement](../../claims/Yin_C_G0345_v956.md#statement) | Circle probability and multiplicity convention. |
| [Finding](#finding) | [C345 v956 radius](../../claims/Yin_C_G0345_v956.md#radius) | First moment (3) for arbitrary finite positive measures, including atoms. |
| [Finding](#finding) | [C345 v956 radial](../../claims/Yin_C_G0345_v956.md#radial) | Poisson representation (5), polynomial upper bound and one-sided estimate (7). |
| [Finding](#finding) | [C345 v961 statement](../../claims/Yin_C_G0345_v961.md#statement) | Normalization of logarithms, circle and angle. |
| [Finding](#finding) | [C345 v961 radius](../../claims/Yin_C_G0345_v961.md#radius) | Lipschitz envelope and comparison with the lower crossing threshold in (7). |
| [Finding](#finding) | [C345 v961 transfer](../../claims/Yin_C_G0345_v961.md#transfer) | Lower mass (9), direction of integration and positive defect in the return to the boundary. |
| [Finding](#finding) | [C917 v87 statement](../../claims/Yin_C_G0917_v87.md#statement) | Reflected factors and normalization for complex polynomials. |
| [Finding](#finding) | [C917 v87 weighted entries](../../claims/Yin_C_G0917_v87.md#weighted-entries) | Opposite lists, positive magnitudes, empty cases, continuity and actual-degree resultants. |
| [Finding](#finding) | [C917 v87 energy](../../claims/Yin_C_G0917_v87.md#energy) | Both Fourier signs and the precise inequality (3). |
| [Finding](#finding) | [C917 v87 smooth](../../claims/Yin_C_G0917_v87.md#smooth) | Analytic multipliers, contraction and full-space factorization in (7). |
| [Finding](#finding) | [C917 v87 commutator](../../claims/Yin_C_G0917_v87.md#commutator) | Trace sign, decay and determinant limit for the smoothed energy inequality. |
| [Finding](#finding) | [C917 v87 arithmetic](../../claims/Yin_C_G0917_v87.md#arithmetic) | Poisson points, damping, resultant bound and passage to the nonsmooth limit. |
| [Finding](#finding) | [C917 v87 minima](../../claims/Yin_C_G0917_v87.md#minima) | Upper determinant bound and deduction of (3) from (2). |
| [Finding](#finding) | [C917 v96 statement](../../claims/Yin_C_G0917_v96.md#statement) | All hypotheses of (1)–(2) for the boundary divergence. |
| [Finding](#finding) | [C917 v96 costs](../../claims/Yin_C_G0917_v96.md#costs) | Signed boundary log, unreduced weighted degree and first conclusion of (3). |
| [Finding](#finding) | [C917 v96 boundary](../../claims/Yin_C_G0917_v96.md#boundary) | Full Euler list, Fourier correction (5) and the order of the subsequence and horizon arguments. |
| [Finding](#finding) | [C917 v95 statement](../../claims/Yin_C_G0917_v95.md#statement) | Divisor transform and probability Fourier convention. |
| [Finding](#finding) | [C917 v95 lists](../../claims/Yin_C_G0917_v95.md#lists) | Applied (2) and its infinite-list consequence with the two exterior lists and uniform variation. |
| [Finding](#finding) | [C917 v41 statement](../../claims/Yin_C_G0917_v41.md#statement) | Unrotated power convention, occurrences and first dyadic choice. |
| [Finding](#finding) | [C917 v41 applications](../../claims/Yin_C_G0917_v41.md#applications) | Arithmetic input, integral root, surviving divisor and strict measure threshold. |
| [Finding](#finding) | [C917 v25 mixed](../../claims/Yin_C_G0917_v25.md#mixed) | Congruence (16) and the dyadic unit-series root in either quotient orientation. |
| [Finding](#finding) | [C917 v99 decision](../../claims/Yin_C_G0917_v99.md#decision-arbitrary-extreme-coefficients) | Selection of the determinant, local roots, contact, rays and cylinder arguments with R1660. |
| [Finding](#finding) | [C917 v79 decision](../../claims/Yin_C_G0917_v79.md#decision-rational-log-derivative-discrepancy) | Selection of the true derivative estimate with R1609 and the separate attribution note. |
| [Finding](#finding) | [C345 v956 decision](../../claims/Yin_C_G0345_v956.md#decision-rational-prefix) | Selection of the radius and radial estimates with R2163 and R2164 and the scope clarification. |
| [Finding](#finding) | [C345 v961 decision](../../claims/Yin_C_G0345_v961.md#decision-quotient-height-from-taylor-agreement) | Selection of the radius and boundary transfer with R2167 and R2168. |
| [Finding](#finding) | [C917 v87 decision](../../claims/Yin_C_G0917_v87.md#decision-weighted-length) | Selection of the smoothed proof and weighted resultant estimate with R1628 and the retained loss. |
| [Finding](#finding) | [C917 v96 decision](../../claims/Yin_C_G0917_v96.md#decision-vanishing-corrections) | Selection of the whole-list divergence using v95 and R1649. |
| [Finding](#finding) | [C917 v95 decision](../../claims/Yin_C_G0917_v95.md#decision-additional-exterior-list) | Selection of the uniform estimate and infinite-list consequence with R1648. |
| [Finding](#finding) | [C917 v41 decision](../../claims/Yin_C_G0917_v41.md#decision-fixed-positive-window) | Selection of the arithmetic input from v25 with R1563. |
| [Finding](#finding) | [C917 v25 decision](../../claims/Yin_C_G0917_v25.md#decision-integral-determinant) | Selection of the full power congruence and root calculation with R1544. |
| [Finding](#finding) | [R1660](Yin_R_G1660_v1.md#finding) | Independent checks of the v99 determinant, multiplicities, center, radial argument count and cylinder inequality. |
| [Finding](#finding) | [R1609](Yin_R_G1609_v1.md#finding) | Independent check of the v79 group estimate and the scope of its separate attribution issue. |
| [Finding](#finding) | [R2163](Yin_R_G2163_v1.md#finding) | Independent check of the v956 crossing selection, reflection and one-sided estimate. |
| [Finding](#finding) | [R2164](Yin_R_G2164_v1.md#finding) | Independent check of concentration, polar singularities and the v956 kernel inequalities. |
| [Finding](#finding) | [R2167](Yin_R_G2167_v1.md#finding) | Independent check of the v961 Lipschitz bound, lower kernel mass and sign of the defect. |
| [Finding](#finding) | [R2168](Yin_R_G2168_v1.md#finding) | Independent check of the v961 weighted integration direction, uniformity and input digest limits. |
| [Finding](#finding) | [R1628](Yin_R_G1628_v1.md#finding) | Independent check of v87 reflection, paired signs, smoothing, resultant loss and scope of the length qualification. |
| [Finding](#finding) | [R1649](Yin_R_G1649_v1.md#finding) | Independent check of v96 infinite support, signed interpolation and the v95 horizon and locator changes. |
| [Finding](#finding) | [R1648](Yin_R_G1648_v1.md#finding) | Independent coverage of v95 (2), its infinite-list consequence, quantifiers and corrected locators. |
| [Finding](#finding) | [R1563](Yin_R_G1563_v1.md#finding) | Independent check of v41 full powers, formal root, noncancellation and dyadic thresholds. |
| [Finding](#finding) | [R1544](Yin_R_G1544_v1.md#finding) | Independent check of v25 (16), full multiplicities and local integrality including the prime two. |
