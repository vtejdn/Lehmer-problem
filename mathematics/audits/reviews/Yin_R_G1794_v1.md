---
author: Yin
---

# Volumes of minimizing regions and gradient jumps in C0927 v9

<a id="finding"></a>
## Independent whole-proof finding

**I support adoption of (1)–(6) and their stated consequences at the fixed-input scopes below.**
I found no blocking mathematical defect or unresolved proof input.
The upper rate for \(h=1\) equals \(\nu\) exactly under (5).
The proof does not establish (5), a strict excess, equality of the upper and lower rates in general, or either outcome of Lehmer's problem.
This finding makes no Claim or Task decision.

At 2026-12-13T13:58 UTC I reviewed [Yin_C_G0927_v9](../../claims/Yin_C_G0927_v9.md#statement), lines 1–245, for Sheng Yin as a separate Codex reviewer outside proof development.
The working-file SHA-256 was `189C7993C8A72A77EF45A585B2EFCAE9617B6B7B23907DA954B42CA1249AF06B`.
I received the fixed candidate and assignment without proposer discussion or defense.
I checked the statement, complete argument, constants and necessary mathematical inputs before consulting prior project review findings.
The cited v8 text and the Banaszczyk source unit already flag the sign issue discussed below.
This is a mathematical proof review without proof-assistant verification.

### Inputs and the scale of a region

Fix the algebraic unit of v5 with \(\mu>0\) and degree \(d\) preserved by every positive integer power, a nonempty finite set of positive powers and a positive exponent \(b\) outside that set.
I use \(u,z\) for the independent uniform initial vectors and \(z_i\) for the centered residuals.
For \(h=1\) only \(u\) is free given \(Z\), and for \(h=2\) both vectors are free with no conditioning.
The region estimates use \(N\ge s=D+d\) and \(m\ge3\), with the indicated one-time exception.
The unit end coefficients make the free initial coordinates an identification of each recurrence torus with a standard torus.
Degree preservation gives complete simple conjugate lists, still separated after each positive integer power \(r\) by the distinct measures \(ra\mu,rb\mu,0\) across factors.
Thus \(H,P\) are coprime, \(H,Q\) are squarefree and their total logarithmic measures are \(\sigma,\sigma+\nu\).

The last \(N-D\) columns of \(T\) are triangular with diagonal one.
The admissible real residuals satisfy \(Tz_i=B(u+iz)+n_i\) with arbitrary integral \(n_i\), since the congruence for a correction extends in both directions.
For a fixed right side, \(L\) gives the unique least-norm preimage orthogonal to \(\ker T\).
Integral changes of residual coordinates are allowed in the minimization, so its value with the factor \(1/2\) of v7 is \(N/2\) times the minimum mean circle cost.
The choice is centered, and the stronger margin below holds even at ties.
Changing a real input lift by an integer vector \(a\) translates the minimizing set by \(-Ba\), preserving its lexicographic order.
Consequently the residual is a common measurable function of the torus input for every translate.
The lift and translation arguments apply without the small-measure restriction of v2 or the reciprocity assumption of v7.

Already at \(N=D+d\), \(B_0\) represents \(H(S)\) in the \(d\) real initial coordinates for \(P\).
Its determinant is nonzero by evaluation at the roots of \(P\), and \(B_0\) is unchanged at larger \(N\).
As \(TL=I\), \(A\) is injective and \(C=A^tA=B^tG^{-1}B>0\).
The orthogonal projection \(LT\) kills precisely \(\operatorname{im}V_H^t\) and \(A=LT V_P^t\).
The Gram determinant of the stacked rows is therefore \(\det(V_H V_H^t)\det C\).
Reduction modulo \(H,P\) from degree below \(s\) is integral and invertible over \(\mathbb Q\), so the same determinant is \((\det R)^2\det(V_Q V_Q^t)\).
There is no assumption that \(|\det R|=1\).

For \(U=H,Q\), monic division gives the shifts of \(U\) as an integral kernel basis of \(V_U\).
Writing \(V_U=[I\ E]\), the basis with lower identity has Gram determinant \(\det(I+E^tE)=\det(V_UV_U^t)\), unchanged by the unimodular basis change.
Thus \(g_N=|\Gamma_N|=\det G=\det(V_HV_H^t)\).
The shift Gram symbol \(|U|^2\) is bounded, nonnegative and positive except at finitely many points, with logarithmic integral \(2m(U)\).
The section length is \(N-\deg U\), with empty determinant one.
C0209 A–B gives \(\log g_N=2\sigma N+o(N)\) and \(\log(g_N\det C)=2(\sigma+\nu)N+o(N)\).
Taking half the difference gives \(\log V_N^*=\nu N+o(N)\).

On any compact set comparison with zero and positive definiteness leave finitely many possible minimizers.
After the common quadratic is removed the inequalities are affine, with strictness determined by the tie rule.
Identical objectives have one fixed preferred label.
Proper comparison hyperplanes are null even at fixed \(z\), since \(u\) enters each \(u+iz\) with coefficient one.
The positive-mass regions are convex polytopes up to their boundaries.
Support counts only positive conditional masses.
For a fixed tuple, differences of residuals at time zero have Euclidean norm at most \(\sqrt N\), giving this diameter in \(C^{1/2}u\).
At time one the same holds in \(C^{1/2}(u+z)\).
The shear in the two-input case has determinant one.
Bounding coordinate widths in these \(h\) blocks gives \(p_m\le N^{hd/2}/(V_N^*)^h\), also for one time when \(h=1\).

### Counting tuples by slopes

The linear part of each half-quadratic has coefficient \(B^tG^{-1}n_i\) in its own input.
At fixed side information, equal summed slopes make the difference of the summed affine objectives constant.
Testing the two tuples at their own interior starts forces this constant to vanish.
Every individual gap at either start is nonnegative, so each vanishes.
An affine competitor touching at an interior minimum must be identical there and hence everywhere as an affine function.
The two labels are therefore the same lexicographic choice at every time.

The map \([n]\mapsto B^tG^{-1}n\bmod\mathbb Z^d\) on \(\Gamma_N\) is well defined since adding \(Gk\) adds the integer vector \(B^tk\).
Its image is \(\mathcal L/\mathbb Z^d\) by definition.
Hence \(\mathcal L\) is a lattice of covolume at least \(1/g_N\).
An integral change of the free lifts changes the summed slope by \(-(M_h\otimes C)a\).
The index of the resulting translation lattice in \(\mathcal L^h\) is
\[
  (\det M_h)^d(\det C)^h[\mathcal L:\mathbb Z^d]^h
   \le (\det M_h)^d(g_N\det C)^h .
\]
I get \(\det M_1=m\) and \(\det M_2=m\sum i^2-(\sum i)^2=m^2(m^2-1)/12\).

Align any interior representative in a coset to a fixed representative by an integral translation.
Their tuples now coincide, and applying \(T\) to the difference of residuals bounds the first \(d\) readings in maximum norm by \(|H|_1\).
Put \(c_0'=\|B_0^{-1}\|_\infty |H|_1\).
At time zero this gives \(\|a_u\|_\infty\le 1+c_0'\), and at time one for \(h=2\) it gives \(\|a_u+a_z\|_\infty\le 2+c_0'\).
Thus \(\|a_z\|_\infty\le 3+2c_0'\).
Each translation fixes the original tuple by equivariance.
One possible common \(K\) in (1) is \((2\lceil3+2c_0'\rceil+1)^{2d}\).
The \(O_d(\log m)\) is the added logarithm in this upper bound.
It gives no such estimate for the actual entropy increase over one time.

### What the v8 encoding supplies

The entropy bound for integer second differences alone does not estimate the cost of the first two lifts.
I checked the finer data in the proof of [v8](../../claims/Yin_C_G0927_v8.md#statement), SHA-256 `B69FDABBC4FC7DFE71C45ED24C73C5374D4EC5F54215FC03E4892866CEEA1064`, through its final refinements.
For the encoding estimates I write \(B_{\rm len}\) for its block length and use its subscripts \(B\) for constants.

The dissociation estimate of v1 applies to \(F=H/(X-1)\) on every interval.
In its contracting model the rank-one defect and determinant give one singular value \(e^{-\sigma}\) and all others one.
The Gaussian comparison telescopes at covariance increments \(B^{i-1}(I-BB^t)(B^{i-1})^t\) for the contracting matrix of v1.
Keeping digit \(i-1\) in the left singular direction gives at least the positive fixed gain \(f(2t)-f(t)\) when \(\sigma\ge1\) and \(t\) is chosen as in v3.
The entropy of the prefix dominates this total gain by independent tail subtraction and the finite mixture bound.
Lexicographic binary representatives turn a shattered set into a dissociated set by replacement of equal-sum patterns.
The last-bit union and intersection induction gives at least as many shattered sets as representatives.
For smaller \(\sigma\), dilation by the first dyadic \(q'\) with \(q'\sigma\ge1\) loses a factor \(q'<2/\sigma\).
Subadditivity by restriction makes the limiting density a lower bound at every length.

For the v8 product the constant phase can be prescribed.
At zero phases the integral of each harmonic against the normalized nonnegative product at \(t=1\) bounds the sum of absolute surviving coefficients by one.
Apart from exact cancellation at \(\ell=1\), one selected index is impossible by the nontorsion unit property.
If \(1,\ldots,r\) occur, fewer than \(r\) selections leave at most \(r\) distinct monomials, excluded by the invertible power matrix on distinct nonzero \(\alpha^j\).
The resulting saving \(at/(2\pi^2)-t^r/6\) is at least \(\delta=at/(4\pi^2)\) under the stated restriction on \(t\).
The Fourier coefficients \((-1)^\ell/(\pi^2\ell^2)\) and constant \(1/12\) follow by integration twice on the centered interval as in v2.

For each power, the dual amplitude minimum is at least \(d(\prod r_\gamma)^{1/d}\) by the nonzero integer norm, counting both members of a complex pair.
The cube estimate and the factor \(\sqrt2\) for complex modulus give \(C_d=4\sqrt2\,d\sqrt{\log(8d)/\pi}\).
Taking \(r_\gamma=\max(1,|\gamma|^g)\) gives product \(e^{ga'\mu}\) for \(P_{a'}\).
Copying the expanding part to the left leaves just the nonexpanding error on the right, so summation gives \(|A_{\rm pow}| C_de^{-g\mu/d}\), where \(A_{\rm pow}\) is the original set of powers.
Vandermonde inversion supplies the component decomposition, with one constant throughout.
The prescribed gaps satisfy \(\sum_i2^{-i-1}g_i\le G_\omega\) since the weighted mean of \(i+1\) is two.
Padding \(M=\lfloor N/B_{\rm len}\rfloor\) blocks to fewer than \(2M\) leaves a cost at most \(MB_{\rm len}\omega+2MG_\omega/4+B_{\rm len}/4\).
Each replacement on a deficient block saves at least \(B_{\rm len}\delta/2\) in expectation before these losses.
Pointwise comparison with the global minimum and then averaging bound the deficient fraction by \(b_B+1/(2M\delta)\), with \(b_B=2\omega/\delta+G_\omega/(B_{\rm len}\delta)\).

For the spanning argument the powered roots remain distinct, so each stride determinant in v2 is nonzero.
A primitive normal and the adjugate bound some initial 3-adic valuation by that of the determinant.
The interpolating term of degree at most \(j\) has valuation at least \(j-v_3(j!)\ge j/2\) coefficientwise.
Division at a root lowers the last maximal coefficient index by one, yielding the bound \(K_Q\) for linear hyperplanes.
On a nondeficient block at most \(K_Q\) useful positions would bound the saving by \(1/(\pi^2L)+\eta+K_Q/B_{\rm len}<3\delta/8\), a contradiction.
This fixes \(s\) independent harmonic rows before sampling.

Pairwise independence is under the joint Haar law, since two distinct translates are the image of a surjective integer map of determinant \((i'-i)^d\).
The two mean square errors are bounded by \(1/m,1/u_{\rm short}\), where \(u_{\rm short}=\lfloor\epsilon m\rfloor\) uses the v8 precision.
The thresholds \(\eta/4,\eta\epsilon/4\) and the union over \(s\) rows give exactly the bound
\[
 p_m^{\rm err}=\frac{16s}{\eta^2}\left(\frac1m+\frac1{u_{\rm short}\epsilon^2}\right).
\]
On the grid of size \(M_0=\lceil16\pi m/\eta\rceil\), the long and short grid errors are at most \(\eta/8,\eta\epsilon/8\), and the double summation error is at most \(\pi L/m\le\eta\epsilon/8\).
The nearest slope survives at \(\eta/2\), and orthogonality leaves at most \(4M_0/(m\eta^2)\le J\) possibilities.
The short average after division has error at most \(\epsilon/2\), so projection and recovery of the negative argument suffice.
These estimates require no independence given \(Z\).

Fix \(q>8\max\{L,|Q|_1,|H|_1|P|_1,2\}\) as in v8.
At diameter \(2/q\) the centered differences solve the real recurrence, since every integral reading has modulus less than one.
For a covered good block, \(2L/q<1/2\) makes the selected real harmonic differences at most \(2\epsilon\).
The adjugate gives inverse norm at most \(T_B=s!(LR_B)^{s-1}\).
Propagation through the next block costs at most \(2R_B^2T_B\epsilon=1/(2q)\), allowing fresh inversion on every good block.
Common covers handle bad blocks, run starts and the remainder.
There are at most \(M_-+1\) good runs for \(M_-\) bad blocks.
Thus the two sequences \(r_0,r_1-r_0\) require at most \(4M_-+4\) cover indices.
Packing the injective ellipsoid of radius \(1/(2q)\) in the observation Euclidean norm gives the stated \(K_B\), with \(\log K_B/B_{\rm len}\to\sigma+\nu\) by C0209 for \(Q\).
In the real window maximum norm the refinement count is at most \((1+4/(qe))^{\deg U_0}\) at accuracy \(e\) for \(U_0=H,Q\).
This charges \(O_{Q,m,q}(\log N)\) for refining all \(w_i\) to \(\min(m^{-3},N^{-2})\) and the other two sequences to \(N^{-2}\).

The resulting circle error in every \(r_i\) is at most \((1+\binom m2)N^{-2}\) by summing the second differences twice.
Since \(H(1)=0\), \(z_i\perp\mathbf1\).
The admissible perturbations \(\pm(e_j-\mathbf1/N)\) imply \(2|z_{i,j}|\le1-1/N\).
Thus the same error holds for the centered real residuals for all sufficiently large \(N\) at fixed \(m\).
Conditioning on the flags before charging covers bounds the description entropy given \(\mathcal W\) by
\[
 M(\log 2+s\log J)+(4\mathbb E M_-+4)\log K_B+O_{Q,m,q}(\log N).
\]
Using \(\mathbb E M_-/M\le b_B+p_m^{\rm err}+1/(2M\delta)\) gives exactly the coefficient \(E_B(b_B+p_m^{\rm err})\) in v9.

### Recovering the lifts and comparing rates

The two readings \(Tz_0,T(z_1-z_0)\) give \(Bu,Bz\) modulo one.
The latter are real \(P\)-recurrences because \(T\) applies \(H(S)\) to the lifted \(P\)-recurrences.
Their initial \(d\) entries lie in the bounded image of the unit cube under \(B_0\).
Giving the floors of twice these entries costs \(O_{H,P}(1)\) nats.
For two realizations with identical data, the centered differences modulo one are \(O_{H,m}(N^{-2})\) in maximum norm.
They satisfy the real \(P\)-recurrence because the integral \(P(S)\) readings are then strictly smaller than one in modulus.
The true differences start in \((-1/2,1/2)^d\) by the floors and hence agree with those centered differences throughout by uniqueness.
This avoids amplifying an initial error along an expanding direction.
The possible values of each integral \(n_i=Tz_i-Bu-iBz\) now have maximum-norm diameter less than one for sufficiently large \(N\) at fixed \(m\), forcing uniqueness.

This gives the same limsup bound for \(N^{-1}\mathcal H(\mathcal N_m\mid\mathcal W)\).
Keep \(q\) sufficiently large and fixed.
After the inner limit in \(N\), let \(m\) grow with the block parameters fixed, so \(p_m^{\rm err}\to0\).
The resulting bound tends as \(B_{\rm len}\to\infty\) to \(8\omega(\sigma+\nu)/\delta\), arbitrarily small with \(\omega\).
This proves (2) without a simultaneous limit or a monotonicity assumption on the decoding cost.

The tuple determines the classes by second differences, and \(w_i=LC_i\bmod1\) on the window by cancellation of the affine source term, using any representative since \(LG=T^t\).
The triangular block of \(T\) shows that integral \(Lv\) forces integral \(G^{-1}v\), verifying the class injection.
The recurrence and ordered cover then determine \(\mathcal W\).
For \(H\), initial real root coordinates of size proportional to \(q^{-1}\max(1,|\beta|)^{-N}\) at each root give an injective body of mass \(\gg_{H,q}e^{-\sigma N}\) in a half-radius window ball, with complex pairs counted twice.
Packing at separated points gives the finite cover required by v8.
For either \(S_h\) the entropy of \(\mathbf C\) lies between those of the tuple and report, with total difference
\[
 \mathcal H(\mathcal N_m\mid\mathcal W,S_h)
 \le\mathcal H(\mathcal N_m\mid\mathcal W).
\]
At fixed \(m\), the maximum probability in (1) gives the lower rate \(h\nu\) as a bound and the support estimate gives the upper bound \(2h(\nu+\sigma)\).
The same rule and covers for all prefixes make the three normalized entropies given \(S_h\) nondecreasing in \(m\) at each \(N\).
Both inner liminf and inner limsup therefore have outer limits, and (2) identifies the three rates separately for each operation.
For \(h=1\) these are averaged conditional entropies.
At \(Z=0\) the common rule makes all second differences zero, illustrating the failure of a uniform conditional interpretation.

### Arithmetic used for the transcripts

In v6 the map \([n]\mapsto [V_H w]\) with \(Tw=n\) over the integers is well defined since \(\ker_{\mathbb Z}T=V_H^t\mathbb Z^D\) and \(V_HT^t=0\).
The identity columns give surjectivity, and \(\ker_{\mathbb Z} V_H=T^t\mathbb Z^{N-D}\) gives injectivity after subtracting \(V_H^t\) times the target multiple.
There are at most \(D\) cyclic primary factors per prime by reduction modulo \(p\).
For \(a\) distinct prime divisors, \(a!\le g_N\) gives \(a=o(N)\).
Thus index sets at fixed \(m\) cost \(o(N)\) even when chosen from the starts.

I checked the full prime powers in the v6 length restriction.
The augmented Gram update is integrally invertible, and its tensor power realizes the determinant as a fixed integral reading.
After a stride congruent to the identity modulo three the same valuation argument as above works on the rational orbit span using a nonsingular coordinate minor.
Too many hits of a modulus \(q_0\) on an interval of length \(L'\) yield independent offset columns.
Their projected determinant clears the integral backward iterate in the span, so \(q_0\) divides that determinant times the nonzero initial Gram determinant.
Its size is at most \(e^{c_H L'}\).
Taking \(L'=\lfloor\log q_0/(2c_H)\rfloor\) for large \(q_0\) bounds the hit fraction on \([M,2M)\) by \(O_H(1/\log q_0+1/M)\).
Summation at \(q_0=p^j\) with weight \(\log p\) costs \(O_H(\log(2M))\) per prime.
A prescribed set of \(o(M/\log M)\) primes therefore costs \(o(N)\) in total log order on a density-one set by the first moment bound on dyadic intervals.
This covers v6's \(N/(\log N)^2\) and v7's prescribed \(t_N=o(N)\), since the dyadic envelope \(o(M)\) in the latter case contains \(o(M/\log M)\) primes by the binomial prime count.
The retained set may depend on the prescription.

For the scalar case I checked v7 with inverse conjugacy and a **fixed** \(0\ne c\in\mathbb Z^d\).
The presentation identifies \(I_N\) with the column index of the augmented Gram matrix there.
The two transformed determinants lie in \(I_N\mathcal O_K\) by expansion in maximal minors.
The coefficients of the lifted \(P\)-sequence are all nonzero by conjugacy and \(c\ne0\).
Killing torsion on finitely many progressions leaves distinct exponent vectors by separation under powers.
For the weight specialization of v7, cancelling common monomial row and column labels leaves at most \(\lfloor k/2\rfloor\) of each, or \(\lfloor(k+1)/2\rfloor\) when the extra column contributes a monomial.
The extremal even coefficients of \(F\) have weight \(2S_u\) and the extremal odd coefficients of \(J\) have weight \(l_*+S_u+S_{u-1}\).
In both equality patterns the two complementary blocks are nonsingular Cauchy matrices up to nonzero row and column factors on disjoint lists, allowing an empty block.
The upper bounds for the other coefficients in v7 (5) follow from the same label counts.
For bounded common roots \(j_D\) dominates.
For unbounded roots the decreasing ratios \(y^{2l_u}/|x|^2\) force \(|x|\asymp y^{l_s}\) along a subsequence at a zero of \(F\).
Then \(y^{l_u+l_{u+1}}/|x|^2\) singles out the \(2s-1\) term of \(J\), larger in order than every even term because \(l_*>0\) and \(|x|\to\infty\).
This includes \(s=q\) in v7's notation.
Monicity in \(x\) preserves the degree of any monic common factor on specialization, proving coprimality.

Substitution of the progression index preserves this conclusion.
Distinct Laurent exponents give distinct bases with nontorsion ratios, and nonunits of the occurring recurrence ring remain nonunits in the larger Laurent ring.
All finite places occur in Xiao's same-index coprime estimate because the bases are units.
Their normalized sum is at least \([K:\mathbb Q]^{-1}\log|\mathcal O_K/I_N\mathcal O_K|=\log I_N\), giving \(o(N)\).
For a fixed prime the local lemma applied to the first determinant with its fixed nonzero Vandermonde factors gives \(v_p(g_N)=o(N)\) on all lengths.
The character has order \(\operatorname{ord}([Bc])\) by the integrality test on \(G^{-1}Bc\), hence kernel size \(I_N\).
The observed scalar is the second difference modulo one in v7 (7).
No rationality of an individual derivative is required.
The general volume and wall estimates use none of this cyclic-index argument.

### Grouping regions and the survival test

Given \(Z\), write \(P_Z\) for the Haar law of the start, \(T_0=\mathcal N_m\) for the tuple, and \(A_0\) for its realized cell.
Then \(p_m=P_Z(A_0)\), \(\operatorname{vol}(U)=P_Z(\mathcal D)\) and \(\operatorname{vol}(U')=P_Z(\mathcal D,X)\) at the realized values, all positive almost surely.
Here \(D_1\) is the full first increment and \(X\) is either the full response or its stated scalar projection.
Since \(X\) is a function of \(T_0\), the left side of (4) minus its two explicit right-hand terms is
\[
 \log\frac{P_Z(A_0)}{P_Z(U')}
 =\log\frac{P_Z(A_0)}{P_Z(A_0\cap U')}
  -\log\frac{P_Z(U')}{P_Z(A_0\cap U')}.
\]
The two nonnegative costs are exactly \(I(\mathcal D\mid Z,T_0)\) and \(I(T_0\mid Z,\mathcal D,X)\).
Selections depending on the starts may split a region.
In that case grouping in line 173 concerns the portions with the same transcript and full reply.
When indices depend only on the tuple and \(Z\), the first cost vanishes.

Only the indices can vary in the first cost after the tuple is known.
For the second, inserting \(\mathbf C\) gives the expectation bound
\[
 \mathcal H(T_0\mid\mathcal W)
 +\begin{cases}
 0&\text{for full classes},\\
 (m-2)\log I_N&\text{for the scalar response}.
 \end{cases}
\]
Indeed each projected coordinate has at most \(I_N\) preimages, and further conditioning given the classes can only reduce entropy.
The sum of the two expected costs bounds the expected absolute error, proving (4) in the stated order.
This gives no bound on the number of cells in a group or a pointwise comparison uniform in the transcript.

For fixed \(R,m\), if \(b_N\) is the free primes' total log order in \(\Gamma_N\), the log number of transcripts including \(D_1\) is at most
\[
  (R+1)\log g_N+(m-2)b_N+o(N).
\]
For each remaining component \(B_j\), the values cost at most \(R\log|B_j|\), counting each factor just once.
The scalar image order divides \(g_N\).
Use the respective retained lengths above, all lengths without free primes, and in the scalar test all lengths also for a fixed cutoff.
No extra message of the general v6 budget is included.
Summing atom probabilities below \(e^{-(2\sigma(R+1)+\epsilon)N}\) gives a tail at most \(e^{-\epsilon N+o(N)}\) at fixed \(m\).
Combining this with \(-\log p_m\ge\log V_N^*-(d/2)\log N\) and the first moment bound on the absolute error yields, for every \(\tau>0\),
\[
 \lim_{m\to\infty}\limsup_N
 \Pr\{\operatorname{vol}(U')/\operatorname{vol}(U)\ge
       e^{-(\nu-2\sigma(R+1)-\tau)N}\}=0 .
\]
One can take each of the three losses below \(\tau/4\) on the good event.
A positive decay exponent requires a positive strict margin.

For the v2 powers, \(2\sigma=k(k+1)\mu,\ \nu=k^3\mu,\ R=k/2\).
The fraction \((\nu-2\sigma(R+1))/\nu=1/2-3/(2k)-1/k^2\) exceeds \(1/3\) for dyadic \(k\ge16\).
Smyth gives inverse conjugacy here because \(e^{1/16}\le16/15\) is below the positive root of \(X^3-X-1\).
Thus the proposed positive limiting probability at \(e^{-\nu N/3}\) is excluded for each such fixed input, already from the lower endpoint and (4).
An entropy expectation alone would not ensure this probability conclusion.
The relative norm at a degree drop preserves a positive logarithmic measure up to division by \([\mathbb Q(\alpha^n):\mathbb Q(\gamma)]\), since the extensions of each embedding have the same modulus on \(\alpha\).
This explains the shrinking-family test by descent but supplies no such persistence and no uniform gap.

### Boundary mass and entropy

Use the closures of the full-dimensional one-time cells in \(x=C^{1/2}u\).
Their diameters are at most \(\sqrt N\) by the fixed-label residual estimate even before clipping.
Local finiteness of the comparisons therefore gives bounded polytopes with finitely many pieces per period.
Ties assigned only on boundaries do not affect probabilities.
The full partition repeats up to relabeling by \(C^{1/2}\mathbb Z^d\), of covolume \(V_N^*\).
The distance in (5) excludes the artificial cut by the initial cube.

Suppose (5) holds and put \(\rho=e^{-\epsilon N}\).
Each \(u+iz\) modulo the initial lattice is uniform even at fixed \(z\).
The probability of losing any translated ball of radius \(\rho\) is at most \(m\Pr(t_N\le\rho)\).
Also \(\|B_0v\|_2\le\|TAv\|_2\le |H|_1\|C^{1/2}v\|_2\), by the triangle inequality over the shifts.
Thus \(\|C^{-1/2}\|_2\le |H|_1\|B_0^{-1}\|_2\), and the extra cut costs at most \(2d\rho |H|_1\|B_0^{-1}\|_2\) in probability.
With \(z\) fixed the same displacement works for all translates.
Each label attained on the good event has conditional cell mass at least \(v_d\rho^d/V_N^*\).
There are at most \(V_N^*/(v_d\rho^d)\) such labels.
The flag costs at most \(\log 2\), and the exceptional probability times the uniform log support from (1) is \(o(N)\) for fixed \(m\).
This gives upper rate at most \(\nu+d\epsilon\) for each fixed \(m\), hence \(\nu\) after taking the outer limit and decreasing \(\epsilon\).

Conversely, a point within \(\rho\) of a true wall has distance at most \(\rho\) to a supporting plane.
Choose a unit normal coordinate of absolute value at least \(1/\sqrt d\).
Motion along that axis toward the plane reaches an endpoint of the clipped cell interval within \(\sqrt d\,\rho\), possibly earlier at the cut.
Each projection has volume at most \(N^{(d-1)/2}\) by the diameter.
The two endpoint strips over all coordinates therefore occupy at most \(2d\sqrt d\,\rho N^{(d-1)/2}\) per cell.
Relative to normalized volume at least \(\sqrt\rho\) this tends uniformly to zero, so summation uses the cell probabilities as weights.
If the wall event has probability at least \(a>0\) on a subsequence, mass at least \(a-o(1)\) lies in cells of probability at most \(\sqrt\rho/V_N^*\).
Using the general bound \(N^{d/2}/V_N^*\) elsewhere gives one-time limsup at least \(\nu+a\epsilon/2\).
The time-zero label is independent of \(Z\) and belongs to every tuple.
This proves the converse for the upper rate, and (2) transfers it to both reports.
A subsequence alone would not give the same conclusion for the lower rate.

### Flux, small jumps and their orders

The normalized objective for label \(n\) has gradient \(x+C^{-1/2}B^tG^{-1}n\).
At a common facet the difference of the two objectives vanishes and reverses sign.
With the outward normal from \(n\) to \(n'\), the old gradient minus the new gradient points along that normal with length \(J_f>0\).
Identical objectives cannot give a separating facet.
Subdivide interfaces if needed and use just the two full-dimensional sides, irrespective of the selected value on the wall.

On each piece cut by a generic period parallelepiped, slicing along axis \(j\) integrates \(\partial_j(x_j+\mathrm{constant})=1\).
The endpoint difference gives the boundary integral of that component times the outward normal component, since projected area is face area times the absolute normal component.
This proves the required formula for polytopes, since the intersections of distinct facets have zero \((d-1)\)-dimensional measure.
The periodic gradient cancels opposite outer faces, and the two traces on an interior facet give one drop.
Consequently
\[
  \sum_f J_f\,\operatorname{area}(f)=dV_N^*
\]
per period with each interface counted once.

The ball of minimum supporting-plane distance lies in the closed cell, so a closest plane meets it at the perpendicular foot on the facet.
Any closest boundary point has this property by the distance inequality for a supporting plane through it.
The two prisms above a facet have combined volume at most \(2\rho\,\operatorname{area}(f)\), also as an upper bound after projection modulo the period lattice.
Thus the probability of distance at most \(\rho\) with a nearest jump \(>j\) is at most \(2d\rho/j\).
Taking \(j=\sqrt\rho\) leaves mass at least \(a-o(1)\) with a small nearest jump on the failing subsequence.
It therefore suffices for (5) that, for every \(\epsilon>0\), the probability of \(t_N\le\rho\) with some nearest \(J_f\le\sqrt\rho\) tend to zero.
Small jumps without nearby Haar mass do not certify excess.

Put \(\Delta n=n'-n\).
For \(y\) the projection of \(L\Delta n\) onto \(\operatorname{im}A\), the orthonormal columns of \(AC^{-1/2}\) give \(\|y\|_2=J_f\).
Since \(y\in\operatorname{im}T^t\) and \(A=LT V_P^t\),
\[
 V_Py=V_PLTy=A^ty=A^tL\Delta n=B^tG^{-1}\Delta n .
\]
If \(l\) is the order of \([\Delta n]\), then \(l\Delta n=Gk\) for integral \(k\).
Hence \(lV_Py=B^tk\) is integral and nonzero by \(J_f>0\).
In fact \(l=1\) is impossible at a genuine facet.
Both labels minimize at a common boundary point by continuity, and \(L\Delta n=T^tk\) would then be an integral difference of residuals of maximum norm at most \(1-1/N\), forcing \(\Delta n=0\) by \(TL=I\).
Its coefficient polynomial has degree below \(d\), so irreducibility makes its product of evaluations at the roots of \(P\) a nonzero integer.
Each factor has modulus at most \(l\sqrt N J_f\max(1,|\beta|)^{N-1}\) by the power remainders and Cauchy–Schwarz.
Thus
\[
  1\le(l\sqrt N J_f)^d e^{(N-1)\nu},
  \qquad
  J_f\le e^{-\epsilon N/2}
  \ \Longrightarrow\
  l\ge N^{-1/2}\exp\big((\epsilon/2-\nu/d)N+\nu/d\big).
\]
This proves (6) and the exponential order requirement for \(\epsilon>2\nu/d\).
Line 241 concerns the group order of the class difference.
The real gradient jump itself is small on the specified event.
For example \(l\le g_N\) and this implication exclude failure for \(\epsilon>2\nu/d+4\sigma\), leaving the small exponents untreated.

### Source completeness and prior evidence

I found no missing substantive source or unresolved objection at the uses above.
I checked the following statements against the retained editions and accept them at the indicated interfaces, without a new audit of the full external proofs.

* [Deninger, arXiv v1, Theorem 2, p. 3](../literature/Den09/Yin_U002.md#finite-section-determinant) applies with the [total integral normalization](../literature/Den09/Yin_U001.md#mahler-measure), including the zero at one.
* [Breuillard and Varjú, arXiv v4, Lemma 9(ii)–(iv), p. 8](../literature/BV20/Yin_U001.md#bv20-gaussian-scale-entropy) applies to bounded independent summands at invertible scales ordered by covariance, with the conversion to nats.
  For the [approximation qualifications](../literature/BV20/Yin_U001.md#bv20-u001-findings), adding a bounded independent summand to a Gaussian-smoothed law gives the average relative entropy of conditional translates against their mixture.
  Convolution of both laws averages the likelihood ratio with denominator weights, decreasing this gain by convexity of \(x\log x\).
  This verifies the needed comparisons without the disputed truncation or majorant.
* [Xiao, arXiv v3, Lemma 4.1 and Theorem 4.2, pp. 23–26](../literature/Xia24/Yin_U001.md#gcd) give the fixed-place and same-index coprime inputs with the [normalized local factors](../literature/Xia24/Yin_U001.md#almost).
  [Smyth, p. 169](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) is used only for the small-measure specialization.

For joining I accept the [Ban95 cube estimate](../literature/Ban95/Yin_U001.md#cube-covering) at the recorded scope of Lemmas 1.5, 2.6 and 2.10, pp. 222, 225–226, using the source unit and [R1518](Yin_R_G1518_v1.md#lattice-scale-and-joining).
The two tail bounds give \(1/4+2(1/4)=3/4<1\), so a missed point would require \(\varphi_L(u)\le\beta(U)<1-2\alpha(V)\le\varphi_L(u)\).
This checks the [sign qualification](../literature/Ban95/Yin_U001.md#comparison-sign) without a fresh reading of that external original.

I checked [van der Poorten and Schlickewei, Lemma 1, pp. 217–218](../literature/PS91/Yin_U001.md#ps91-u001) for the last-index bound proved locally.
For the divergence formula I checked [Axler, Bourdon and Ramey, second edition, p. 4, (1.2)](../../literature/pdf/ABR01.pdf#page=12) for the outward-normal convention.
Its smooth-boundary formulation is a comparison only.
The slicing argument above handles corners.
For attribution I used the earlier checks of van Handel, Theorem 7.19, p. 215, Fan, Schmidt and Verbitskiy, §§4.1 and 5, Krattenthaler, §2.1, (2.7), and Erdős, §§1–2, p. 195, in R1518, R1786 and R1793.
The finite product gives unused indices coefficient one and sums all representations.
Neither the stronger uniqueness condition there nor the strategy's A455 analogy supplies a premise.

After forming my findings I compared the independent reviews [R1506](Yin_R_G1506_v1.md#finding), [R1507](Yin_R_G1507_v1.md#finding), [R1518](Yin_R_G1518_v1.md#finding), [R1519](Yin_R_G1519_v1.md#finding), [R1766](Yin_R_G1766_v1.md#finding), [R1767](Yin_R_G1767_v1.md#finding), [R1786](Yin_R_G1786_v1.md#finding) and [R1793](Yin_R_G1793_v1.md#finding) at the interfaces below, and [R0502](Yin_R_G0502_v1.md#orbit-gram-current-finding) at its self-reviewed Gram scope.
The v1 and v2 hashes match those identified in R1518.
The v3–v6 reviewed hashes are recovered by omitting the assessment suffix and separating blank line in memory.
I checked the v7 file `4050E3FB0E4DD78007316E2C5F7B0D3F5D3F7B9FC8A01B2C2A84C2BE63E04526` including the denominator clarification in light of R1786.
R1793 covers the same v8 bytes inspected here.
The first 284 lines of v8 still have the recorded digest after the [assessment](../../claims/Yin_C_G0927_v8.md#decision-translate-counts-and-jumps) was appended.
These findings supply evidence only at their original scopes.
The bindings below concern the complete v9 proof and the specified inputs it uses.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [v9 statement](../../claims/Yin_C_G0927_v9.md#statement) | Whole fixed candidate, model, lifts, lexicographic choice, both conditioning regimes, (1)–(3), wall equivalence and scope through (6). |
| [Finding](#finding) | [v9 volume scale](../../claims/Yin_C_G0927_v9.md#scale) | Rank from the first d readings, Gram determinants, fixed-input limit, both Jacobians, diameter and one-time bound. |
| [Finding](#finding) | [v9 tuple count](../../claims/Yin_C_G0927_v9.md#slopes) | Convexity, null sets, identical objectives, injectivity on interiors, lattice index, both moment determinants and uniform multiplicity in (1). |
| [Finding](#finding) | [v9 lift recovery](../../claims/Yin_C_G0927_v9.md#recovery) | Required v8 data, two real recurrences, bounded side data, integer uniqueness, entropy cost, prefixes and both iterated limits in (2)–(3). |
| [Finding](#finding) | [v9 grouping](../../claims/Yin_C_G0927_v9.md#volume) | Both tests, adaptive indices, realized masses, exact signed error, absolute expectation in (4), transcript counts, tail and survival obstruction. |
| [Finding](#finding) | [v9 walls](../../claims/Yin_C_G0927_v9.md#walls) | Both implications of (5), lattice period, initial cut, entropy of the exception, strip constant, subsequence excess, signed facet flux and nearest prisms. |
| [Finding](#finding) | [v9 arithmetic](../../claims/Yin_C_G0927_v9.md#arithmetic) | Projection, order, polynomial norm, all constants in (6), exponential necessity, sufficiency limits and the closing test. |
| [Finding](#finding) | [v8 report and (2)](../../claims/Yin_C_G0927_v8.md#statement) | Fixed ordered covers, resolution and the parameters and entropy cost of the encoding used in v9. |
| [Finding](#finding) | [v8 prescribed phase](../../claims/Yin_C_G0927_v8.md#fixed-constant) | Uniform local saving at fixed powers and common constant, all harmonics and the choice of t. |
| [Finding](#finding) | [v8 deficient blocks](../../claims/Yin_C_G0927_v8.md#blocks) | Component joining, binary padding, loss estimates, expected savings and (4). |
| [Finding](#finding) | [v8 parameters](../../claims/Yin_C_G0927_v8.md#parameters) | Spanning, Fourier thresholds, matrix bounds, two covers, refinement count, exceptional means and phase list constants. |
| [Finding](#finding) | [v8 block propagation](../../claims/Yin_C_G0927_v8.md#propagation) | Flags and covers for both sequences, real inversion on runs and the common diameter on the whole window. |
| [Finding](#finding) | [v8 residual refinement](../../claims/Yin_C_G0927_v8.md#exact) | Real recurrence packing, summation, centering margin (5), mean entropy of the data and parameter order. |
| [Finding](#finding) | [v7 scalar premise](../../claims/Yin_C_G0927_v7.md#statement) | Reciprocal input, fixed nonzero integral direction, cyclic index (1) and character (2) only for the scalar specialization. |
| [Finding](#finding) | [v7 index determinants](../../claims/Yin_C_G0927_v7.md#minors) | Index divisibility, nonzero direction coefficients, transformed determinants and fixed denominators. |
| [Finding](#finding) | [v7 specialization](../../claims/Yin_C_G0927_v7.md#weights) | Torsion removal, genuine exponent group, separating weights and all progressions. |
| [Finding](#finding) | [v7 coefficients](../../claims/Yin_C_G0927_v7.md#coefficients) | Extremal and upper weights in (5), Cauchy factors, empty block and middle weight zero. |
| [Finding](#finding) | [v7 coprimality](../../claims/Yin_C_G0927_v7.md#coprime) | Monicity, bounded and unbounded common roots and dominance at all possible scales. |
| [Finding](#finding) | [v7 arithmetic input](../../claims/Yin_C_G0927_v7.md#gcd) | Recurrence coprimality, finite-place normalization, kernel rate, fixed primes and prescribed growing cutoffs. |
| [Finding](#finding) | [v7 minimum and character](../../claims/Yin_C_G0927_v7.md#derivative) | Half-quadratic, translation (6), ties, kernel order and preimage loss for (7) modulo one. |
| [Finding](#finding) | [v7 scalar observations](../../claims/Yin_C_G0927_v7.md#scalar-test) | First increment, fixed primary projections and allowed adaptive transcripts at the specified lengths. |
| [Finding](#finding) | [v7 conditional volume](../../claims/Yin_C_G0927_v7.md#volume-test) | Haar mass definitions, strict threshold, order of limits and shrinking-family obstruction. |
| [Finding](#finding) | [v6 component model](../../claims/Yin_C_G0927_v6.md#statement) | Preselected primary decompositions and entire responses for the alternative full-class test. |
| [Finding](#finding) | [v6 presentation](../../claims/Yin_C_G0927_v6.md#presentation) | Integral isomorphism, Gram order and sublinear component count. |
| [Finding](#finding) | [v6 prime powers](../../claims/Yin_C_G0927_v6.md#congruences) | Unimodular tensor orbit, projected determinant, stride interpolation and short-interval divisibility. |
| [Finding](#finding) | [v6 prime removal](../../claims/Yin_C_G0927_v6.md#large-primes) | Prescribed sets, whole valuations, density-one lengths and logarithmic cost at fixed translate count. |
| [Finding](#finding) | [v6 indices](../../claims/Yin_C_G0927_v6.md#budget) | Sets of queried times and values, with no arbitrary extra message. |
| [Finding](#finding) | [v5 inputs](../../claims/Yin_C_G0927_v5.md#statement) | Powers and total measures, independent Haar law, lifts, classes, first increment and conditional entropy convention. |
| [Finding](#finding) | [v5 Gram formula](../../claims/Yin_C_G0927_v5.md#gram) | Least squares, centered residuals, lift changes, injection and the exact determination of the circle differences. |
| [Finding](#finding) | [v5 Fourier readings](../../claims/Yin_C_G0927_v5.md#bias) | Harmonics selected from the unconditional law on nondeficient blocks, as used in v8. |
| [Finding](#finding) | [v5 two phases](../../claims/Yin_C_G0927_v5.md#recovery) | Pairwise independence before conditioning, variance, double summation, grid identity and short-average mechanism. |
| [Finding](#finding) | [v4 separation](../../claims/Yin_C_G0927_v4.md#orders) | Separation of all powered roots of the general product, including the root one. |
| [Finding](#finding) | [v4 integer classes](../../claims/Yin_C_G0927_v4.md#gram) | Correspondence of minimizers, integral triangular block and changes of representative. |
| [Finding](#finding) | [v3 phase method](../../claims/Yin_C_G0927_v3.md#correction) | Choice of the dissociation constant and normalized finite product used in v8. |
| [Finding](#finding) | [v3 amplitude estimate](../../claims/Yin_C_G0927_v3.md#lattice) | Scaled dual, integer norm, complex weights and the constant in (1) for each irreducible power. |
| [Finding](#finding) | [v3 joining](../../claims/Yin_C_G0927_v3.md#gluing) | Expanding and remaining coordinates, arbitrary segment lengths and decomposition with common constant. |
| [Finding](#finding) | [v2 schedule](../../claims/Yin_C_G0927_v2.md#statement) | Dyadic k, powers, small-measure range and both rates in the final specialization. |
| [Finding](#finding) | [v2 Fourier calculation](../../claims/Yin_C_G0927_v2.md#distortion) | Squared circle distance coefficients, absolute convergence and tail bound. |
| [Finding](#finding) | [v2 lift](../../claims/Yin_C_G0927_v2.md#lifting) | Finite congruences, least norm and action of the coprime polynomial on real initial coordinates. |
| [Finding](#finding) | [v2 spanning](../../claims/Yin_C_G0927_v2.md#span) | Stride determinants, primitive normal and local zero count at the general separated product. |
| [Finding](#finding) | [v1 descent](../../claims/Yin_C_G0927_v1.md#statement) | Unit factor and strictly decreasing degree in the existence reduction only. |
| [Finding](#finding) | [v1 tori](../../claims/Yin_C_G0927_v1.md#torus) | Free initial coordinates, Haar probability, recurrence extension and polynomial characters. |
| [Finding](#finding) | [v1 density](../../claims/Yin_C_G0927_v1.md#density) | All intervals, contracting coordinates, Gaussian comparison, shattering and dilation for the product F. |
| [Finding](#finding) | [v1 window cover](../../claims/Yin_C_G0927_v1.md#weights) | Separated cover of the recurrence torus used for the fixed ordered report only. |
| [Finding](#finding) | [C0209 A and B](../../claims/Yin_C_G0209_v1.md#statement) | Gram identity and fixed-input determinant rates for H and Q. |
| [Finding](#finding) | [C0209 proof](../../claims/Yin_C_G0209_v1.md#argument) | Monic division, unimodular kernel basis, dual Gram equality and nonnegative Toeplitz symbol. |
| [Finding](#finding) | [C0209 section length](../../claims/Yin_C_G0209_v1.md#fixed-input-limiting-consequence) | Passage from section length to window length for fixed degree. |
| [Finding](#finding) | [C0231 norm descent](../../claims/Yin_C_G0231_v1.md#all-positive-power-existence-descent) | Relative norm, unit property, degree drop and exact measure multiplicity. |
| [Finding](#finding) | [C0901 elementary count](../../claims/Yin_C_G0901_v296.md#orders) | Dyadic binomial estimate for the prime count only. |
| [Finding](#finding) | [C0924 interpolation](../../claims/Yin_C_G0924_v1.md#congruences) | Division of a convergent 3-adic series at a root and offset argument as used in v6. |
| [Finding](#finding) | [C0926 determinant](../../claims/Yin_C_G0926_v1.md#transverse) | Cauchy identity for disjoint lists used in the specialization. |
| [Finding](#finding) | [Deninger normalization](../literature/Den09/Yin_U001.md#mahler-measure) | Logarithmic integral, total root product and circle zeros. |
| [Finding](#finding) | [Deninger Theorem 2](../literature/Den09/Yin_U002.md#finite-section-determinant) | Nonnegative symbol, positive on a set of positive measure. |
| [Finding](#finding) | [Gaussian comparison](../literature/BV20/Yin_U001.md#bv20-gaussian-scale-entropy) | Lemma 9(ii)–(iv) for bounded independent variables at invertible ordered scales. |
| [Finding](#finding) | [Gaussian qualifications](../literature/BV20/Yin_U001.md#bv20-u001-findings) | F1–F2 and the bounded comparison argument, with no numerical input. |
| [Finding](#finding) | [Banaszczyk cube estimate](../literature/Ban95/Yin_U001.md#cube-covering) | Dual sum norm and maximum norm covering at the strict parameters. |
| [Finding](#finding) | [Banaszczyk comparison](../literature/Ban95/Yin_U001.md#comparison-sign) | Correct directions and strict contradiction in Lemma 1.5. |
| [Finding](#finding) | [Local zeros](../literature/PS91/Yin_U001.md#ps91-u001) | Lemma 1 and normalization of the locally proved last-index argument. |
| [Finding](#finding) | [Xiao normalization](../literature/Xia24/Yin_U001.md#almost) | Finite valuations weighted by local degree over field degree. |
| [Finding](#finding) | [Xiao Lemma 4.1](../literature/Xia24/Yin_U001.md#arch) | Fixed place and nondegenerate polynomial-coefficient sequence with unit bases. |
| [Finding](#finding) | [Xiao Theorem 4.2](../literature/Xia24/Yin_U001.md#gcd) | Same-index coprime clause on each progression for the scalar premise. |
| [Finding](#finding) | [Smyth](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Strict product threshold for inverse conjugacy at the small-measure inputs. |
| [Finding](#finding) | [Divergence convention](../../literature/pdf/ABR01.pdf#page=12) | Printed p. 4, (1.2), outward normals on smooth domains for comparison only. |
| [Finding](#finding) | [Unrestricted contract](../../tasks/Yin_T_G0002_v1.md#contract) | Total logarithmic normalization and comparison of the conclusions with the original alternatives only. |
