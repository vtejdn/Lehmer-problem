---
author: Yin
---

# Independent review of the sparse nonlinear contact bound in C917 v236

## Finding

At 2026-12-26T14:07 UTC I found **no mathematical gap** in [C917 v236](../../claims/Yin_C_G0917_v236.md#statement) at its stated scope.
I support (2) for the weighted complex list, (3) after integral cancellation, and (25) including the unrotated dyadic application.
The contact estimate is uniform over the equations for fixed \(r,S\).
It leaves open the existence of suitable equations on arbitrary shrinking sequences.
This is an intermediate proof review and makes no Claim or Task decision.

Sheng Yin is the human record author.
I was the separate Codex reviewer in a fresh context, with no role in proof development or repair.
I checked the entire working candidate, lines 1–539, 32,336 bytes, SHA-256 `3815EF28CACD60E94493D927CBF731B744B117E00F2482CB523A1CC705EB9D90`.
I received the fixed input, scope, human requirements, points to challenge and the main agent's startup checks.
I used the candidate and the mathematical passages of its inputs without proposer discussion or defenses.
One range extended past the last mathematical line of C917 v41 and displayed lines 242–267 of its assessment history before I finished forming initial findings.
This exposed the older decision on the powered-list result and part of its input table.
I checked the congruence, extraction and surviving pole directly and used no verdict on the v41 difference theorem to infer boundary divergence.
I consulted the other input decisions, the source evidence and the earlier review findings after forming my initial mathematical findings.
No earlier verdict on v236 was supplied or used.

### The interval and the product, (1)–(6)

For \(P(0)=1\) the root product gives \(\log|P|\le m(P)+\deg(P)\log 2\) on the circle.
Subtracting the mean from twice the positive-part integral gives the asserted absolute first moment.
When \(M>D\) this already bounds \(T\) by an absolute multiple of \(M\).
Otherwise \(T+M\ll D\), including constant entries and the empty list.
Off the finitely many root directions, differentiating the real log modulus in \(s\) gives \(-\Re R\), with zero limiting value of the log modulus at infinity.
Simple poles have locally integrable modulus in two dimensions, even at the boundary, and \(R(0)=0\) gives exponential decay, justifying (4).

There are at most \(S-1\) positive occupied exponents.
An integer below the ceiling of the upper endpoint of the empty interval is strictly below that endpoint, hence below the lower endpoint if retained.
Deleting terms starting at \(K\) preserves the congruence through degree \(K-1\).
Removing a power of \(w\) divides by a unit on substitution.
The nonzero specialization vanishing at \(1\) forces positive degree, and both extreme coefficient polynomials are nonzero.
Thus \(K\le N\le D\) and \(2a m_0\le K/8\), even if \(m_0=0\).

In v99's two degree slots the coefficient of \(v^a\) is \(A_a^a\prod_i h_i^\tau H_w(z,h_i^\tau)\) at a generic specialization.
At fixed \(z\) with \(A_a(z)\ne0\), only finitely many shifts give a zero or multiple root.
At an unshifted nonzero root \(h\) of multiplicity \(k\), write \(H=(w-h)^k g\).
Putting \(\tau=\delta^k\), the \(k\) limiting slopes solve \(u^k g(h)=-1\), are distinct and nonzero, and each corresponding value of \(H_w\) has exact order \(k-1\) in \(\delta\).
The cluster therefore contributes \(k-1\) to the order in \(\tau\).
Off the zeros of \(A_0 A_a Q\) the distinct count is constant, so separated root disks preserve each multiplicity and the ordinary derivative \(\partial_w^{\,k-1} H\) gives analytic labels by the implicit function theorem.

With \(\partial_z\) the Euler derivative at fixed \(w\), cancellation gives
\[
 \frac{\partial_z H}{H_w}
 =\frac{-k(\partial h)g+(w-h)\partial_z g}{kg+(w-h)g_w}.
\]
Thus the \(k\) factors of the monic quotient from this cluster all tend to \(v-R_j/D\).
The finite coefficientwise limit forces all lower powers of \(\tau\) in the numerator to vanish identically by generic specialization.
Taking the same coefficient in both polynomials proves the product identity in (5).
For \(v^a\) all \(a\) rows of the second block use \(wH_w\), so each of the \(2a\) entries in a determinant term has at most \(S+1\) monomials and \(z\)-degree at most \(m_0\).
Coefficient extraction only removes terms or combines equal powers.
This proves (6) for the actual unreduced \(Q\), without factoring a sparse polynomial or dividing out a discriminant.

Monodromy permutes at most \(a\) labels, and the leading coefficient bound and its reversal give polynomial growth on the \(a!\)-cover.
For the exponential \(E_H\) of the mean log modulus in \(w\), \(\sum |A_j|\le 2^a E_H\) and \(E_H\le\sum |A_j|\).
This sum stays bounded above and away from zero near the center for the fixed input.
The negative orders therefore cancel \(\operatorname{ord}_0 A_a\) exactly, and positive orders give no contact with the unit germ.
For contact \(m/a!>0\) the first term \(c t_0^m\) of \(G/h_j-1\) becomes \((m/a!)c t_0^m\) in \(R-R_j\).
All remaining differences are regular there, and an identically zero factor gives the allowed zero product.

As a check with both extreme coefficients vanishing at zero, take \(H=(w-1)^2(w-z)(1-zw)\), \(G=1+z^n\), \(n>64\), \(r=4\), \(S=12\), \(N=2n\).
One can take \(K=N\).
The labels give \(D^4\mathcal E=R^2(R-1)(R+1)\), of order \(2n\), as required despite the repeated root and the escaping root.

### Variation and the comparison circle, (7)–(9)

On a regular ray or circle, fix one parameter at which both polynomials in the elimination have degree \(a\).
A common root requires \(h_i=e^{2i\beta}\overline{h_j}\), leaving only finitely many directions at that parameter since all roots are nonzero.
Outside these directions the resultant is nonzero as a polynomial or Laurent polynomial.
Each occurrence of argument \(\beta\) gives a common positive real root in the elimination variable, hence a zero of this resultant.
On rays a nonzero real or imaginary coefficient part has at most \((2a)!S^{2a}\) terms.
After removing the least power, Rolle's theorem and induction give at most the term count minus one distinct positive zeros.
On circles the two sets of \(a\) rows contribute exponents in \([0,a m_0]\) and \([-a m_0,0]\) respectively.
Clearing the negative powers gives at most \(2a m_0\) distinct hits on the circle.

For each label the translates of an angle strictly between successive lifted endpoint values require distinct interior hits.
At a given point at most \(a\) labels count, including repetitions.
Integrating the counts over the angle and taking suprema over partitions bounds total variation, also when the labels permute after one turn.
The derivatives are \(-\Im R_j\) on rays and \(\Re R_j\) on circles.
Compact exhaustion and invariance of the sum under relabelling justify the integrals.
Averaging (7) over the interval of width \(1/K\) and using (8) gives the claimed regular \(s_0\).

After dilation the four unsigned kernel groups in v79 have total value \(V/(2D)\) at zero, and the absolute value of the constant group contributes at most that much.
The inside kernels require conjugation on the circle.
Cauchy–Schwarz bounds \(1+|R/D|^2\) by \(\prod_i(1+5|Z_i|^2)\), with each factor at most \(|1+\sqrt5 Z_i|^2\).
The latter analytic factors before taking moduli have no disk zero or pole, giving (9) by the rational circle formula.
Since \(|Q|\le1\) after normalization,
\[
 f\le a\log 2+a\log^+|R/D|+\sum_j |R_j|/D .
\]
This controls precisely the boundary majorant needed for division, independently of the size of any coefficient of the numerator.

### Exceptional area, (10)–(14)

In C345 v956, a positive crossing at \(s\) forces some ball of radius \(r=2^j s\) to carry at least \(\rho r^2/(16(j+1)^2)\).
Otherwise the annular estimate gives \(1\le\frac14\sum_{j\ge0}(j+1)^{-2}<1\).
At fixed \(j\), selecting disjoint closed balls of at least half the remaining supremal radius covers discarded centers within three selected radii, with discarded radii at most twice the selected ones.
No positive radius can persist indefinitely on the finite circle.
Integration costs \(O(2^{-j}\sum r_i^2)\), summable over \(j\) by the mass bound and disjointness.
This includes atoms and the empty case.
Decrease in \(s\) identifies the area with the integral of the crossing height.

I checked (11) by splitting the sum into three nonnegative parts.
For separated large depths, \(\sinh u/(\cosh u-\cos v)\le\coth(u/2)\) is bounded on \(u\ge1/2\).
Integration over length \(2\min(y,\lambda)\) bounds the sum by \(C\sum\lambda\), so a fixed fraction of the threshold requires \(y\ll_c\sum\lambda/K\).
For separated \(y\le1,\lambda\le2\), \(|y-\lambda|\ge y/2\) and the numerator increment is \(O(y\lambda)\).
Consequently (10) applies to the measure with masses \(\lambda\) even when angles coincide.
For comparable depths the exact contribution per pole to the integral after division by \(y\) is
\[
 \int_{\lambda/2}^{2\lambda}\frac{\min(y,\lambda)}{y}\,dy
 =(\tfrac12+\log 2)\lambda .
\]
The mean follows from the real circle formula, including at equality of depths.
The superlevel bound now follows by nonnegative integration, without integrating a \(1/y\) tail over the entire cylinder.

In the rescaled disk \(Q\mathcal E=\mathcal N(z,R/D)\) has pole order at most \(a\) at each distinct pole and vanishes to order at least \(K\) at the center.
Removing the center monomial and multiplying by the stated Blaschke factors leaves a holomorphic rational function with unchanged boundary modulus.
For a nonzero product the numerator of a reduced presentation satisfies the polynomial Poisson upper bound of v956 and the zero-free denominator has equality.
This gives the minus sign on \(Ky\) and plus sign on the Green terms in (12).
The shifted depths sum to at most \(B\).
For \(U_f\), the small-\(y\) estimate uses (10) with \(f\nu\), while for \(y\ge1\) boundedness of the kernel directly limits the length of the exceptional interval.

On the radius \(e^{-s}\), one Fourier coefficient has modulus at least \(e^{-s\deg Q}/l\).
In the application of BS13 the exponents are purely imaginary, the interval has length \(2\pi\), and the ratio of the two suprema is at least \(e^u\) on applying the theorem to the indicated positive-measure sublevel set.
Thus its probability is at most \(A e^{-u/(l-1)}\) for \(l\ge2\).
With \(u=Ky/8\) its integrated cost is at most \(8A(l-1)/K\).
A single monomial has no exceptional set.
Elsewhere the division loss is at most \((K/8)(s_0+y)+\log l+Ky/8\).
Together with the two \(Ky/8\) allowances in (12) this leaves \(-Ky/2+O_{r,S}(1)\).
Since \(Ks_0<2\), taking the smallest factor gives (13), including the zero product.
The error integrates to \(O_{r,S}(D/K)\), and a pointwise minimum against the symmetric sum in (7) suffices for (14).

### Weighted transfer and boundary zeros, (15)–(19)

The mass of \(\gamma\) uses the weighted multiplicities in \(M\).
The cone envelope dominates the crossing and is \(1\)-Lipschitz.
For \(d(t,v)<r=b_D(v;\gamma)\) the triangle inequality gives \(r^2+d(t,u)^2\le3(r^2+d(v,u)^2)\), with \(d\) angular distance.
Thus the larger crossing at threshold \(D/3\) controls all positive cones, and the floor adds at most one to \(D\int h\).
The mass bound \(T+M\ll D\) gives an absolute upper bound on \(h\).

The two lists in C917 v87 have weights \(c_i\) for \(c_i>0\) and \(-c_i\) for \(c_i<0\).
Their total weighted degree and weighted sum of log absolute resultants at the actual degrees are exactly \(V\) and \(\mathcal R\) of (1).
Opposite lists do not vanish together, so the positive powers of their moduli give continuous \(F\), even with weights below one and repeated circle zeros.
The maximum identity gives \(\bar F\le(M+T+\log 2)/2\).

I rechecked the energy argument in v87 for this use.
At fixed positive damping its normalized analytic row is contractive by the boundary sum of squares.
Writing \(Z\) for the row times its adjoint, multiplying \(Z\) on the left by \(T(1/B)\) and on the right by \(T(1/A)^*\) gives the compression of \(1/(\bar A B)\), with the analytic factor acting first.
This yields the stated multiplicative commutator on the full space.
The sign in \(M_{\rm op}=-T(\alpha)^*\) makes the omitted negative intermediate indices contribute \(+\sum_{\ell\ge1}\beta_{i+\ell}\overline{\alpha_{j+\ell}}\).
Exponential decay in \(i+j\) permits cyclic trace summation after conjugation and makes the tails of the path minus identity and of its derivative tend uniformly to zero in absolute entry sum.
The inverse path is uniformly bounded, hence the finite inverse and log absolute determinant derivative limits used there follow.
The diagonal counts \(k\) copies of the \(k\)-th term.
Doubling the positive Fourier coefficients and pairing both signs gives the limiting log determinant \(2[p_s-F_s,q_s-F_s]\le0\), since the endpoint compressions are positive contractions.

In v87 (9) the evaluation point is \(e^{-s}\bar u\), giving damping \(e^{-2s}\) in a cross distance.
The identity \(|1-u\bar v|^2-|u-v|^2=(1-|u|^2)(1-|v|^2)\) handles bases on the same side, with the normalized cross distance exact on opposite sides before damping.
The loss after damping is at most \(s\) per pair by the scalar inequality in v87.
Using the actual degrees in the resultant cancels the reciprocal base denominators.
The nonnegative evaluation sums in v87 (11) use \(F_s\ge q_s,p_s\), and the cross estimate cancels the \(V_P\bar q\) term.
Together these give
\[
 2\mathcal D(F_s)\le V\overline{F_s}-\mathcal R+sV_PV_Q .
\]
Uniform convergence of the two moduli, positivity of their limiting sum of squares and lower semicontinuity of the Fourier sum give (17) for each fixed input.
No uniform lower bound on that sum across inputs is needed.

Parseval and integration of \(j^2e^{-2|j|s}\) give the squared radial norm \(\mathcal D(F)/2\).
For \(0<\delta<2\epsilon/D\), integrate from \(\delta\) to \(y(t)\) and apply Cauchy–Schwarz on the region between the graphs.
The bound is \((\epsilon\mathcal D(F)\int h\,d\nu)^{1/2}\ll\sqrt\epsilon W\).
The Poisson kernels are an approximate identity, so \(U_F(\cdot,\delta)\to F\) uniformly by continuity.
This justifies passage to zero without a boundary derivative or smoothness of either individual log.

For a fixed source angle and \(a=2\epsilon h\) at that angle, the relative change of radius on the arc of radius \(a/\sqrt{2\epsilon}\) is at most \(\sqrt{2\epsilon}\).
The bounded logarithmic derivative of the kernel and the \(O(\sqrt\epsilon)\) discarded fixed-radius mass give the lower bound in the output angle of v961 (9).
For \(v=p,q\), set \(D_v=F-v\ge0\), of integral at most \(\bar F\) since \(\bar v\ge0\).
In \(U_v-v=U_F-F+D_v-U_{D_v}\) this lower bound controls the signed integral from above.
The floor makes these integrals finite at each fixed input.
The negative part costs at most \(Vy(t)/2\) pointwise almost everywhere by v956 (7).
Twice its integral is \(O(\epsilon W)\), which proves (16) with a constant independent of small \(\epsilon\).

The reflected derivative is \((K_{s+\lambda}-1)/2\) per factor, including a boundary zero away from its direction.
Adding the two signed changes with positive weights gives (18), with the constant term \(V\int y\,d\nu\).
The actual real part uses \((1\pm K_{|s-\lambda|})/2\) for an interior root.
Off the comparable interval the kernel parameters have ratio between \(1/3\) and \(1\).
On it the full angular integral costs at most \(3\lambda/2\) for the kernel, since a single equality of depths costs no area.
The sum of these additional costs is \(O(M)\), proving (19).

### The interior and punctured cylinder, (20)–(24)

Reflection includes the constant log changes, so the real part of the analytic logarithm is \(U_L\).
The differentiated Schwarz kernel has modulus \(1/(\cosh s-\cos v)\ll1/(s^2+v^2)\) for principal angular distance \(v\).
At \(s\ge\epsilon h(t)\) the resulting integral is at most \(C\epsilon^{-2}D\) by (15).
Subtracting the two Euler derivatives for an interior root gives numerator modulus \(2e^{-s}\sinh\lambda\) and a product of moduli with the same factor \(2e^{-s}\) outside the square root in the denominator of \(H_\lambda\).
This gives \(H_\lambda\).

For separated depths with \(\lambda\le1\) the denominator dominates \(s^2+v^2\), and for \(\lambda>1\) it dominates \(e^{\max(s,\lambda)}\).
The weighted cost is bounded by \(C(V+J_\sigma)\).
On comparable depths with \(\lambda\le1\), the inverse distance on \(v\le\lambda\) integrates to \(O(\lambda)\) and on \(v>\lambda\) the integral is \(O(\lambda^2\int_\lambda^\pi v^{-2}\,dv)=O(\lambda)\).
For \(\lambda>1\) a bounded integrand suffices outside \(|s-\lambda|\le1/2\).
Inside, the second square root dominates \(e^\lambda\) and the remaining inverse distance has bounded integral.
This proves (21) with constants independent of the pole positions.
Summation gives \(\int E\ll M\).
On the exceptional area intersected with the interior, (20) therefore costs \(O_\epsilon(D|\mathcal B|+M)\).
Using (14) elsewhere gives (22) since \(D/K\ge1\).

For v99 (21), in coordinates \(s+iy\), \(y=-t\), the angular derivative integrates to zero on each lifted circle, giving the radial derivative of the mean as \(2\,\mathrm{avg}(e^{-i\alpha}\bar\partial J)\).
Averaging at radii up to \(s/2\) costs \(O(\int s|\bar\partial J|)\) in the difference from \(J\).
Indeed the dilation and shear have Jacobian \(1+v_1\) between \(1/2\) and \(3/2\), also on the periodic cylinder.
In the smoothed real part, the Cauchy–Riemann equations with error \(2\bar\partial J\) move the derivatives of the imaginary part to the averaging kernel after multiplication by \(s\).
Integration from infinity gives the real-part estimate and hence (23).
Changing angular measure by the constant \(1/(2\pi)\) preserves the bound.

After truncation at infinity, one-dimensional absolute continuity on coordinate lines gives the weak derivatives of the punctured Lipschitz product.
Convolution on the lift has weighted derivative cost at most the original cost plus its radius times the unweighted derivative integral on this fixed compact strip.
Smoothing can thus be removed for each fixed puncture radius.
The truncation error tends to zero by the fixed-input exponential tail.
On the transition of \(\chi\), \(s|\chi_s|\le2\) and \(s|\chi_t|\le4\epsilon\) almost everywhere.
The real and imaginary parts there are both covered by the respective regions in (24).

In the cylinder coordinate at a pole of depth \(\lambda\) the residue is \(-\sum_i c_i\,\mathrm{mult}_x(P_i)\) since \(dz/d(s+iy)=-z\).
For a cutoff annulus \(\eta<\rho<2\eta\) the extra cost is bounded by
\[
 C(\lambda+2\eta)\eta^{-1}
 \int_\eta^{2\eta}\left(\frac{|\mathrm{res}|}{\rho}+C_x\right)\rho\,d\rho .
\]
For each fixed input take disjoint disks away from \(s=0\) and send \(\eta\) to zero before any change of input.
The bounded remainders disappear, and the sum of the limsup bounds is at most \(CM\).
Local integrability takes care of the other terms, and \(\chi\) already vanishes near every boundary pole.
This proves (24) with an absolute constant.
Combining with the remaining real part in (4), only (19) contributes a multiple of \(T\) on the right, with coefficient \(C\sqrt\epsilon\) independent of the interior constant.
Choosing \(\epsilon\) first and using \(D/K\le(16r)^S(1+V/N)\) gives (2).

### Cancellation and the shrinking sequence

An integer polynomial with constant term one is primitive.
Reduction modulo each prime proves the primitive-product assertion, so clearing rational factors and normalizing their constant signs gives integral irreducibles of constant term one.
Distinct normalized irreducibles are coprime over \(\mathbb Q\) and have no common complex root.
At each irreducible the net coefficient is the sum of the signed weights over all occurrences.
This preserves the germ and boundary difference because the chosen logarithms all vanish at zero.
The triangle inequality and additivity of degree and measure bound the new \(V,M\) by their original values, and the distinct interior root set can only shrink.
Each remaining cross resultant is a nonzero integer.
Complete cancellation gives \(T=0\).
For the pair in (3), the original \(M=(m(X)+m(Y))/b\) and \(B\le m(X)+m(Y)\), giving exactly the asserted dependence.

For bounded \(M,B\) the reduced estimate gives \(T\le C(1+V/N)\) with the original \(V\).
Once \(T>2C\), every admissible equation has \(N\le2CV/T\), simultaneously for all its coefficients and exponents at fixed \(r,S\).
An exact identity would permit arbitrarily large \(N\).
This proves (25).

In v96 the whole integral germ gives integer Euler exponents by successive division, and a surviving nontorsion residue precludes finite support.
For a base \(\gamma\) with weight \(w\), the discrepancy of the negative formal log coefficient from \(-2\) times the corresponding weighted boundary Fourier coefficient is \(w(\gamma^n-\bar\gamma^{-n})/n\) on exterior bases and zero otherwise.
Thus a bounded subsequence of \(T\) would supply the same real even measure \(-2L\,d\nu\) at all horizons for each fixed input, of uniformly bounded variation.
The main signs and power condition are taken before cancellation.
The auxiliary depth sum is unweighted and tends to zero, while \(|c_i|\le1\).
Eventually the v95 thresholds hold, including \(\log b>A\).
At each such input the shortened prefix \(H(1-A/\log b)\) tends to infinity with the horizon \(H\).
The established v95 bound forces finite absolute mass, impossible for infinite integer support.
This is the divergence needed from v96.
Both \(M\) and \(B\) are bounded by the original unweighted sum, and the conclusion uses the entire original weighted degree.

For the first dyadic crossing \(b=2^k\), eventually \(k\ge1\).
The full lists give integral \(F_j\) by symmetry, degree \(d\) since all bases are nonzero, and \(m(F_j)=j\mu\) including every collision.
Powering the coefficient vector fixes it modulo two and gains one digit per further squaring by the integral coefficient formula in C911 v1.
Equivalently the companion matrix congruence in C345 v206 applies with exponent parameter \(k+1\), since based closed walks of length \(2^{k+1}\) other than doubles have full cyclic orbit size and exterior powers give the coefficients.
Reversal gives \(F_{2b}\equiv F_b\bmod 2^{k+1}\).
Division by the constant-one denominator preserves congruence, in either orientation.
For \(\ell\ge1\) the coefficient \(2^{(k+1)\ell}\binom{1/b}{\ell}\) has valuation \(\ell-v_2(\ell!)\ge1\), and the root recursion divides by a unit at every odd prime.
This checks integrality of the whole rational-coefficient root used in v41 and v236.

The first crossing has \(b\to\infty\) and eventually \(u_0\le b\mu<2u_0\), giving the fixed bound \(M_0=6u_0<(\log2)/8\).
Every negative exterior label has its square on the positive list.
Before weighting, the difference between the two sums of interior depths with multiplicities is \(b\mu>0\), forcing a nonzero net multiplicity at some interior root and hence a nontorsion pole after division by \(b\).
The preceding argument applies with empty auxiliary list and \(V=2d/b\).
It yields \(N=o(d/b)\) without a degree-preservation hypothesis.

### Evidence and limits

I accept the centered real formula (1.2) in Hay59, TIFR electronic edition, Part I §1.2, pp. 1–4, including integrable boundary zeros with zero depth.
The source unit identifies the defective electronic Theorem 1 display and the correct centered formula.
BS13, author-hosted journal edition, Theorem 2.1, p. 556, supplies the measurable-set inequality with an absolute constant and ordinary suprema.
Hun74, Lemma III.6.11, pp. 162–163, supplies the primitive-product attribution over \(\mathbb Z\).
I used the local source inspections and checked these applications without reopening the publications or auditing the original proofs.
The dyadic congruence and extraction have the local proofs checked above.
I found no unresolved source issue affecting the conclusion.

I checked the selected decisions and the relevant passages and bindings of the earlier independent findings listed below.
The mathematical prefixes through the final line and its newline match the reviewed digests for C917 v99, v96, v41, v25 and C345 v961.
For v95, reversing only the two link edits at lines 84 and 340 in memory reproduces the 25,757-byte digest in R1648 and R1649.
I rely on their coverage of the v95 prefix theorem at its infinite-list interface, without a new full audit of its earlier interpolation and pole-exclusion chain.
The current mathematical prefixes of C917 v79, v87 and C345 v956 differ from the working inputs of R1609, R1628 and R2163/R2164.
Their decisions describe an attribution and prose qualifications.
I checked the needed mathematics directly in the current passages and used those findings for comparison only.
The introductory comparisons with v97, v99 and v100 supply no hypothesis of (2).
This review covers the specified candidate and the stated input uses, without formal verification or a completion review of the Lehmer problem.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Finite bound](../../claims/Yin_C_G0917_v236.md#statement) | All hypotheses, (1)–(3), depths summed over distinct interior roots, arbitrary complex coefficients and fixed support and degree limits. |
| [Finding](#finding) | [Coordinates and truncation](../../claims/Yin_C_G0917_v236.md#coordinates) | Radial integration, absolute moments, empty interval, integer endpoints and unit division. |
| [Finding](#finding) | [Sparse denominator](../../claims/Yin_C_G0917_v236.md#product) | (5)–(6), generic leading coefficient, all multiplicities, center orders and the zero product. |
| [Finding](#finding) | [Comparison circle](../../claims/Yin_C_G0917_v236.md#variation) | (7)–(9), both elimination counts, lifted arguments, weighted kernel groups and the normalized majorant. |
| [Finding](#finding) | [Exceptional area](../../claims/Yin_C_G0917_v236.md#area) | (10)–(14), all depth ranges in (11), Poisson and Green signs, division by a sparse polynomial and the integrated minimum. |
| [Finding](#finding) | [Boundary interval](../../claims/Yin_C_G0917_v236.md#transfer) | (15)–(19), weighted energy, continuity, moving kernel mass, one-sided loss and true real part. |
| [Finding](#finding) | [Remaining cylinder](../../claims/Yin_C_G0917_v236.md#interior) | (20)–(22), reflected derivative, exact correction, local integrability and the exceptional-set cost. |
| [Finding](#finding) | [Combination](../../claims/Yin_C_G0917_v236.md#cylinder) | (23)–(24), orientation, smoothing, residues, transition bounds and uniform absorption giving (2). |
| [Finding](#finding) | [Arithmetic consequences](../../claims/Yin_C_G0917_v236.md#powers) | Cancellation, (3), uniform (25), v96 hypotheses and the first unrotated dyadic crossing. |
| [Finding](#finding) | [C917 v99 determinant](../../claims/Yin_C_G0917_v99.md#resultant) | Euler derivative at fixed second coordinate, two full slots and the leading coefficient before extraction. |
| [Finding](#finding) | [C917 v99 labels](../../claims/Yin_C_G0917_v99.md#roots) | Generic multiplicities, analytic continuation and the finite monic limit over the complex numbers. |
| [Finding](#finding) | [C917 v99 center](../../claims/Yin_C_G0917_v99.md#contact) | Finite cover, meromorphic growth, cancellation of negative orders and preservation of contact. |
| [Finding](#finding) | [C917 v99 rays](../../claims/Yin_C_G0917_v99.md#rays) | Argument lifts, sparse positive-zero count and (18) for the radial derivative. |
| [Finding](#finding) | [C917 v99 cylinder](../../claims/Yin_C_G0917_v99.md#cylinder) | The general inequality (21) and its proof before the special cutoff in v99. |
| [Finding](#finding) | [C917 v79 groups](../../claims/Yin_C_G0917_v79.md#actual) | Constant and four kernel sums, conjugation, squares and Jensen after dilation and weighting. |
| [Finding](#finding) | [C345 v956 crossing](../../claims/Yin_C_G0345_v956.md#radius) | (3)–(4) for arbitrary finite positive measures, including atoms and zero. |
| [Finding](#finding) | [C345 v956 reflection](../../claims/Yin_C_G0345_v956.md#radial) | Poisson extension, Green sign, center factors, boundary zeros and (7) for a single factor. |
| [Finding](#finding) | [C345 v961 envelope](../../claims/Yin_C_G0345_v961.md#radius) | Cone majorant, floor and lowered crossing threshold in (7) at the changed measure and scale. |
| [Finding](#finding) | [C345 v961 transfer](../../claims/Yin_C_G0345_v961.md#transfer) | Lower mass (9) in the output variable, signed error and negative parts with the new energy bound. |
| [Finding](#finding) | [C917 v87 reflection](../../claims/Yin_C_G0917_v87.md#statement) | Bases, moduli, positive powers and probability normalization. |
| [Finding](#finding) | [C917 v87 lists](../../claims/Yin_C_G0917_v87.md#weighted-entries) | Actual degrees, positive real weights on each side, empty lists and cross coprimality. |
| [Finding](#finding) | [C917 v87 energy](../../claims/Yin_C_G0917_v87.md#energy) | Both Fourier signs and the exact resultant coefficient in (3). |
| [Finding](#finding) | [C917 v87 row](../../claims/Yin_C_G0917_v87.md#smooth) | Analytic logarithms, contraction, compressions and factorization on all nonnegative modes. |
| [Finding](#finding) | [C917 v87 determinant limit](../../claims/Yin_C_G0917_v87.md#commutator) | Trace sign, decay, finite inverses and factor two at fixed positive damping. |
| [Finding](#finding) | [C917 v87 evaluations](../../claims/Yin_C_G0917_v87.md#arithmetic) | Poisson pairing, cross distance, actual resultant, (11) and lower semicontinuity at the boundary. |
| [Finding](#finding) | [C917 v87 comparison](../../claims/Yin_C_G0917_v87.md#minima) | Finite upper estimate by truncation and the deduction of (3). |
| [Finding](#finding) | [C917 v96 hypotheses](../../claims/Yin_C_G0917_v96.md#statement) | Entire integral germ, powering before reduction, unweighted depth bounds and surviving residue. |
| [Finding](#finding) | [C917 v96 costs](../../claims/Yin_C_G0917_v96.md#costs) | Raw degree and the first conclusion of (3) for the boundary logarithm. |
| [Finding](#finding) | [C917 v96 divergence](../../claims/Yin_C_G0917_v96.md#boundary) | Euler exponents, signs in (5), even interpolant and the infinite-list contradiction. |
| [Finding](#finding) | [C917 v41 conventions](../../claims/Yin_C_G0917_v41.md#statement) | Full power lists and the strict first-crossing range. |
| [Finding](#finding) | [C917 v41 application](../../claims/Yin_C_G0917_v41.md#applications) | Integral root, pole survival, multiplicity and power matching with both cyclotomic products one. |
| [Finding](#finding) | [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) | Part I §1.2, centered (1.2), real log means, rational subtraction and circle zeros. |
| [Finding](#finding) | [BS13 U001](../literature/BS13/Yin_U001.md#bs13-u001) | Theorem 2.1, p. 556, measurable sets, pure imaginary exponents, ordinary suprema and the absolute constant. |
| [Finding](#finding) | [Hun74 primitive products](../literature/Hun74/readme.md#primitive-products) | Lemma III.6.11 over the integers and the directly checked content argument. |
| [Finding](#finding) | [C917 v95 interpolation](../../claims/Yin_C_G0917_v95.md#statement) | Positive indices, probability convention and the divisor sum used in v96. |
| [Finding](#finding) | [C917 v95 infinite list](../../claims/Yin_C_G0917_v95.md#lists) | Two labelled lists, uniform constants, (1)–(2) and the all-horizons consequence. |
| [Finding](#finding) | [C917 v95 shallow terms](../../claims/Yin_C_G0917_v95.md#cutoff) | Locator at line 84 and the shallow coefficient convention only. |
| [Finding](#finding) | [C917 v95 modified transfer](../../claims/Yin_C_G0917_v95.md#boundary) | Locator at line 340 and the depth error for the additional list at fixed test size. |
| [Finding](#finding) | [C917 v95 endpoint](../../claims/Yin_C_G0917_v95.md#translation) | Shortened endpoint, order of fixed choices and the infinite-list limit, using the reviewed prefix theorem. |
| [Finding](#finding) | [C917 v25 full lists](../../claims/Yin_C_G0917_v25.md#dyadic) | Full power convention, integrality by symmetry and measures. |
| [Finding](#finding) | [C917 v25 congruence](../../claims/Yin_C_G0917_v25.md#mixed) | (16) and the witness-one prime-power extraction with inversion allowed. |
| [Finding](#finding) | [C911 v1 digits](../../claims/Yin_C_G0911_v1.md#digits) | Iteration in (3) on the full polynomial without the later degree-preservation condition. |
| [Finding](#finding) | [C345 v206 matrix powers](../../claims/Yin_C_G0345_v206.md#congruence) | Based closed walks and exterior powers at two on the integral companion matrix. |
| [Finding](#finding) | [C858 v4 extraction](../../claims/Yin_C_G0858_v4.md#root-test) | Witness one, binomial valuation and coefficient recursion at other primes. |
| [Finding](#finding) | [C917 v97 comparison](../../claims/Yin_C_G0917_v97.md#statement) | Introductory comparison only, complex linear equation with integral prefix. |
| [Finding](#finding) | [C917 v99 comparison](../../claims/Yin_C_G0917_v99.md#statement) | Introductory comparison only, length in the earlier integral equation bound. |
| [Finding](#finding) | [C917 v100 comparison](../../claims/Yin_C_G0917_v100.md#rotations) | Introductory comparison only, the product over determinations and its factor depending on the order. |
| [Finding](#finding) | [C917 v99 decision](../../claims/Yin_C_G0917_v99.md#decision-arbitrary-extreme-coefficients) | Selection of the determinant, labels, center, rays and cylinder arguments and R1660. |
| [Finding](#finding) | [C917 v79 decision](../../claims/Yin_C_G0917_v79.md#decision-rational-log-derivative-discrepancy) | Derivative groups and scope of the later attribution. |
| [Finding](#finding) | [C917 v87 decision](../../claims/Yin_C_G0917_v87.md#decision-weighted-length) | Energy argument and qualification on a separate length estimate. |
| [Finding](#finding) | [C345 v956 decision](../../claims/Yin_C_G0345_v956.md#decision-rational-prefix) | Crossing and radial estimates, including the scope of the prose changes. |
| [Finding](#finding) | [C345 v961 decision](../../claims/Yin_C_G0345_v961.md#decision-quotient-height-from-taylor-agreement) | Selection of the radius and signed return arguments. |
| [Finding](#finding) | [C917 v96 decision](../../claims/Yin_C_G0917_v96.md#decision-vanishing-corrections) | Whole-list divergence and the infinite use of v95. |
| [Finding](#finding) | [C917 v41 decision](../../claims/Yin_C_G0917_v41.md#decision-fixed-positive-window) | Selection of the arithmetic input from v25. |
| [Finding](#finding) | [C917 v95 decision](../../claims/Yin_C_G0917_v95.md#decision-additional-exterior-list) | Uniform prefix result and its infinite consequence. |
| [Finding](#finding) | [C917 v25 decision](../../claims/Yin_C_G0917_v25.md#decision-integral-determinant) | Full-power congruence and prime-power application. |
| [Finding](#finding) | [C911 v1 decision](../../claims/Yin_C_G0911_v1.md#decision-prescribed-window) | Selection of the coefficient congruence. |
| [Finding](#finding) | [C345 v206 decision](../../claims/Yin_C_G0345_v206.md#decision-uniform-radical-bound-reviewed) | Selection of the integral matrix proof. |
| [Finding](#finding) | [C858 v4 decision](../../claims/Yin_C_G0858_v4.md#decision-integral-dyadic-orders) | Selection of the formal root criterion. |
| [Finding](#finding) | [R1660](Yin_R_G1660_v1.md#finding) | Perturbation, center orders, ray variation and general cylinder estimate in v99. |
| [Finding](#finding) | [R1609](Yin_R_G1609_v1.md#finding) | Comparison of the five groups in v79 and the distinct attribution issue. |
| [Finding](#finding) | [R1628](Yin_R_G1628_v1.md#finding) | Comparison of the v87 determinant limit, root evaluation and energy normalization. |
| [Finding](#finding) | [R2163](Yin_R_G2163_v1.md#finding) | Comparison of the crossing and reflection calculations in v956. |
| [Finding](#finding) | [R2164](Yin_R_G2164_v1.md#finding) | Comparison of the v956 concentration and boundary-zero tests. |
| [Finding](#finding) | [R2167](Yin_R_G2167_v1.md#finding) | Envelope and direction of the variable kernel mass estimate in v961. |
| [Finding](#finding) | [R2168](Yin_R_G2168_v1.md#finding) | Uniform lower mass, signed changes and scope of the v961 transfer. |
| [Finding](#finding) | [R1649](Yin_R_G1649_v1.md#finding) | Divergence in v96, coverage of v95 and the two changed locators. |
| [Finding](#finding) | [R1648](Yin_R_G1648_v1.md#finding) | v95 uniform prefix theorem and the consequence for one infinite integer list. |
| [Finding](#finding) | [R1563](Yin_R_G1563_v1.md#finding) | v41 full-power integrality, noncancellation and first crossing. |
| [Finding](#finding) | [R1544](Yin_R_G1544_v1.md#finding) | v25 congruence with multiplicities and local extraction. |
| [Finding](#finding) | [R1126](Yin_R_G1126_v1.md#finding) | Full power coefficient contraction in C911 v1. |
| [Finding](#finding) | [R562 v206](Yin_R_G0562_v206.md#uniform-radical-bound) | Matrix congruence, cyclic orbits and exterior powers in C345 v206. |
| [Finding](#finding) | [R1497](Yin_R_G1497_v1.md#finding) | C858 v4 witness form and the prime-by-prime argument. |
