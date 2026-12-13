---
author: Yin
---
# Independent whole-proof review of Gaussian lifts under actual squaring in C926 v16

<a id="finding"></a>
## Finding on the fixed candidate

At 2026-12-13T04:22 UTC I completed this review for Sheng Yin of [Yin_C_G0926_v16](../../claims/Yin_C_G0926_v16.md#statement), lines 1–429, SHA-256 `3A4C9942A7AC7BC2254350A50C99D9F7E01DE4C38B3375E13D2CF40218EBE51F`.
I was the independent reviewing agent, outside the development of the proof.
I received the fixed candidate and the review assignment without proposer discussion, worked through the statements, proofs, numerical margins and necessary mathematical inputs, and formed my findings before consulting the earlier project reviews of those inputs.
I checked the cited originals and further source identifications at the depths given below.

**I recommend acceptance of the complete argument at the stated example scope.**
I found no mathematical gap, erroneous constant, circular dependence or unresolved theorem input.
In each one-order experiment the two copies share a metric, which may depend on the input and precision.
The two-order comparisons specify a pair of metrics separately.
The result gives neither a bound on the best choice across shrinking positive-measure inputs nor a resolution of the [unrestricted contract](../../tasks/Yin_T_G0002_v1.md#contract).
This finding makes no assessment selection or Task decision.

### Which Gaussian and lattice estimates apply

In (1) the affinity uses the residue masses and the probability concerns a prescribed real center, uniformly in that center.
In (6) the entropy in nats counts the original lattice pair and is divided by \(d\) only in \(h_{q,s}\).
Substitution sends the generator to its square and evaluates integral polynomials there.
Modulo two this equals elementwise squaring, whereas at higher dyadic precision the two maps already differ on the constant \(2\).
The proofs below justify the maps in each example independently of the nontorsion assumptions in v9.

I checked the following interfaces directly.

* Periodizing the weight of [v5](../../claims/Yin_C_G0926_v5.md#gaussians) on an \(n\)-dimensional span gives coefficients \(s^n e^{-\pi s^2\|w\|^2}/\operatorname{vol}L\) on the dual lattice.
  The [one-dimensional transform](../../claims/Yin_C_G0589_v1.md#primitive-reciprocal-singular-model) follows by integration by parts and the Gaussian integral, and [unfolding](../../claims/Yin_C_G0914_v26.md#uniform) divides by the cell volume.
  Polynomial counting growth gives absolute convergence also after two derivatives on compact shift sets.
  Positivity gives the centered maximum and the zero mode gives the lower bound at zero.
  The log Hessian at this maximum gives \(\operatorname{Cov}(X)\preceq s^2 I/(2\pi)\).
* For a primitive kernel, orthogonal projection gives a lattice and each fibre has parallel component a translate of the kernel.
  This proves the product upper bound for theta mass.
  For any sublattice \(J\), the kernel in \(J\) is primitive and the projection on \(J\) factors through a contraction of its orthogonal quotient.
  Hence \(\operatorname{vol}J\) is at least the product of the kernel and image volumes, also for zero ranks.
* The semistable case of [v8 (D)](../../claims/Yin_C_G0926_v8.md#slopes) gives \(\Theta_r(L)\le(1+r^2e^{-2\lambda})^{n/2}\) at slope \(\lambda\).
  I checked its determinant premise after rescaling the lattice to have nonnegative least slope.
  In the [penalized optimization](../../claims/Yin_C_G0926_v8.md#optimization), the variational inverse quadratic form and a summable Gaussian majorant give upper semicontinuity at singular supports.
  The trace penalty dominates logarithmic growth at infinity, and the zero test has value zero.
  For a nonzero maximizer \(W\), two-sided variation on its image \(E\) gives \(2\pi W_E^{-1}\Sigma W_E^{-1}=D=(I_E+W_E)^{-1}+2\varepsilon I_E\).
  Thus \(B=L\cap E\) spans \(E\).
  The density obtained by dividing the Gaussian by its \(B\)-periodization and by \(\operatorname{vol}B\) integrates to one.
  Shifted covariance dominates centered covariance, so the Hessian of the negative log density dominates \(2\pi D\).
  Evenness and integration give \(\operatorname{vol}B\,\rho_W(L)\le\det_E(D)^{-1/2}\le\det(I+W)^{1/2}\).
  Here \(\operatorname{vol}B\ge1\), and removal of the penalty at a fixed test gives the required upper bound, including the zero-maximizer case.
* On each matched residue product the \(\ell^2\) norm of the weights at width \(\sqrt2s\) is the square root of the product of the two masses at \(s\).
  Bounding by the \(\ell^1\) norm and summing proves the upper half of [v8 (H)](../../claims/Yin_C_G0926_v8.md#affinity-comparison) for any additive identification.
  Thus for a semistable graph of index \(q^d\), rank \(2d\) and mean slope \(\tfrac12\log q\), the affinity to power \(1/d\) is at most \((1+2s^2/q)/s\).
  This verifies the [general step of v14](../../claims/Yin_C_G0926_v14.md#affinity) independently of its conductor and unit construction.
* The [v9 fibre proof](../../claims/Yin_C_G0926_v9.md#entropy-proof) works for any additive \(F\).
  The observed sum has fibres given by translates of the reflected graph \(\Gamma_F\).
  For the lower bound, the reciprocal conditional probability at \(Z=(X,Y)\) is a sum over \(v\in\Gamma_F\) of the ratios of the weights at \(Z+v\) and \(Z\).
  The log of a finite subsum containing zero is convex in \(Z\), nonnegative and integrable, so Jensen at mean zero and monotone convergence give \(\log\Theta_s(\Gamma_F)\).
  For the upper bound apply Jensen to the reciprocal square root of the conditional probability and then to the logarithm of the **square** of the resulting sum of square roots.
  Averaging cancels the fibre normalizations.
  Pairing \(z,z+v\) leaves \(e^{-\pi\|v\|^2/(4s^2)}\) times a shift ratio at \(v/2\) bounded by one.
  Gaussian decay gives finite entropies and square-root sums.
  This proves both inequalities in (6) with upper width \(2s\).

### Cyclotomic graphs, lines 46–154

For odd \(N>1\), both \(2\) and \(q/2\) are units modulo \(N\), so the inverse substitution and the original primitive \(\alpha\) exist even at \(q=2\).
The minima of \(\beta,\beta^2\) coincide.
On every conjugate pair the multiplication acts by rotation, and the change \(y=\sigma z\) pulls the squared weights back to \(b_i=a_{i/2}\).
The product of weight ratios over all embeddings is the Gram determinant ratio, with its square root giving the covolume ratio.
Thus the geometric mean weights preserve volume.
Factoring \(\sqrt{a_i b_i}/(st)\) out of \(a_i/s^2+b_i/t^2\) leaves the sum of two reciprocal terms with log arguments \(\pm(L_N(i)/2+\log(t/s))\).
This verifies the full \(2\log(t/s)\) shift.

The map \((x,z)\mapsto z-x\) onto \(qO\) has primitive diagonal kernel.
The graph index before metric scaling is \(q^d\), by the surjective difference modulo \(qO\).
Relative to the covolume-one geometric mean metric, the diagonal volume is the square root of the product of the weight ratios, namely \((q C_{s,t}/(st))^{d/2}\).
Dividing the scaled graph volume by this volume gives the quotient volume, so the two slopes are
\[
  \lambda_D=\tfrac12\log(qC_{s,t}/(st)),\qquad
  \lambda_Q=\tfrac12\log(q/(stC_{s,t})).
\]
Simultaneous multiplication in \(x,z\) induces multiplication by \(\zeta_N\) also on the difference, isometric for the orthogonal quotient since the diagonal is invariant.
Both rational actions are irreducible.
An interior polygon vertex would determine a unique proper nonzero invariant rational subspace, impossible by irreducibility.
This verifies the zero-expansion case of v1 (2) used here.
Applying the product and slope bounds to these pieces gives (3) in either slope order, without a filtration assumption on the diagonal.
At \(s=t=1\) the volume comparison gives the lower bound \(\gamma^j\) in every rank with \(\gamma^2=q\min(C_{1,1},1/C_{1,1})\).

For (4) the first normalization is at least \(s^d\).
For the second, summing over \(X\) and its whole output coset gives the width-one graph sum translated by \((0,-c/t)\) in scaled coordinates, divided by \(\Theta_s(O)\).
One admissible lift contributes at least \(e^{-\pi R^2d/t^2}\).
Removing the translate gives a bound independent of \(c\), so the strict numerical margin survives taking the supremum.
Writing \(u=\log C_{s,t}\) and \(b=st/q\) gives \(D_{s,t}^2=1+b^2+2b\cosh u\).
The two tests use \(b=1/2,5/2\) respectively and \(R^2/t^2=4/25\) for the second.
Under (5) the first squared factor is below \(2.32<1.6^2\), and the second below \(12.6\), with \(e^{1+4\pi/25}<4.495<4.5\) and \(4.5^2\cdot12.6=255.15<256\).

For (7), reflection is isometric and \(\gamma^{-1}\Gamma_F\) has full rank \(2d\) with all sublattice volumes at least one.
The external estimate checked below applies with \(r=2s/\gamma\).
The exponent magnitude \(1/(2er^2)\) becomes \(\gamma^2/(8es^2)\), and \(2d/d=2\).
For \(s=q^{1/4}\) the bound is \(O(e^{-c\sqrt q})\) when \(\gamma^2\ge8ecq\) for fixed \(c>0\), by \(-\log(1-w)\le w/(1-w)\).

For \(N=5\), \(a=(q+\sqrt{q^2-4})/2\) exists and the two pairs have equal size.
The factors \(a,a^{-1}\) preserve volume and are exchanged by squaring.
Their product calculation gives \(q^2 C_{s,t}^2=q^2+(t/s-s/t)^2\).
Consequently both unscaled slopes equal the mean, the graph is semistable, and \(c=1/(8e)\) works.
At 1024 the log deviation for the ball is at most \(9.9^2/(2\cdot1024^2)<0.00005\), and the affinity bound is \(1.5/16=3/32\).
At \(q=2\) the weights coincide, consistent with the asymptotic claim.

With equal weights at any odd conductor in scope, \(\sigma\) preserves the full law, hence affinity one.
Markov's inequality for \(\|\sigma X\|^2\) costs at most \(16^2/(2\pi\,64^2)=1/(32\pi)\).
The sublattice \((x,-\sigma x)\) has volume \(2^{d/2}\) in its span, so duality in rank \(d\) and (6) give \(h_{q,s}\ge\log(s/\sqrt2)\).

### Canonical weights and the two limits, lines 156–239

For \(P=\Phi_N\), evaluation in the power basis has absolute determinant \(\prod_{i<j}|\beta_i-\beta_j|=\prod_i|P'(\beta_i)|^{1/2}\).
Counting both members of a complex pair in the real metric makes the normalization of [v10](../../claims/Yin_C_G0926_v10.md#metrics) exactly covolume one.
The [v11 trace argument](../../claims/Yin_C_G0926_v11.md#isodual) agrees with this calculation.
Interpolation gives the top coefficient of the product remainder, so the pairing is unimodular by reversing the columns and its orthogonal representative carries the lattice to its dual.
The calculation works for any order \(\mathbb Z[\beta]\) with \(\beta\) integral and \(P\) its monic minimal polynomial.

Replacing \(i\) by \(2i\) gives the **negative** log derivative ratio.
In the Möbius product only \(z^N-1\) vanishes at a primitive root.
After removing that factor, all denominators are nonzero and the differentiated factor contributes the same modulus \(N\) at both roots.
The remaining ratios are \(|1+\zeta_r^i|\).
At three this is one, and \(\mu_{\rm Mob}(3r)=-\mu_{\rm Mob}(r)\) for \(r\mid m\).
With \(z=\zeta_{3r}^i\), \(|(1+z^3)/(1+z)|=|1-2\cos(2\pi i/(3r))|\), where \(i\) denotes the residue index.
This proves (8) with the signs of (9).

After cancellation, the largest prime differing between two divisor products exceeds \(B\) times the product of all previous primes.
For any fixed nonzero character with smallest active divisor \(r_0\), this gives \(\left|r_0\sum h_r/r-h_{r_0}\right|\le\sum_{r>r_0}|h_r|/B\).
Since \(r_0>B\), the unscaled sum is nonzero and has modulus less than one eventually.
The denominator after division by three divides \(N\) and cannot divide three.
Reduction of the uniform unit to this squarefree denominator is uniform by the Chinese remainder theorem.
Each local nontrivial average is \(-1/(p-1)\), and a prime \(p>B\) occurs.
This gives decay for every fixed character.
The product Fejér approximation in C171 extends to each fixed \(2^k-1\) by the same uniform continuity and finite union bound.
The earlier frequency constructions supply the method only.

The two simple zeros of \(1-2\cos(2\pi u)\) are \(1/6,5/6\).
Clearing denominators gives distance at least \(1/(18r)\) from the odd grid.
The event \(Y<-t\) confines the sample to intervals of total length \(O(e^{-t})\) around those zeros.
Thus the additive counting error of order one is absorbed by \(O(3re^{-t})\) whenever a point occurs.
The primitive proportion is at least \(2^{-(k+1)}\).
Integrating the resulting negative tail from \(T\) to infinity bounds each truncation error by \(O_k(e^{-T})\), also for Haar measure by the interval lengths.
The positive side is bounded by \(\log3\).
The \(1/2\)-Lipschitz bound on \(f\) permits first passing to the limit for the continuous truncations and then removing them.
This proves (9) along every allowed choice at fixed \(k\).

Radial damping of the log series and square summability give the \(L^2\) expansion of \(l\) with coefficients \((-1)^{j-1}/j\).
The pointwise radial limit identifies the \(L^2\) limit almost everywhere.
Tripling preserves Haar measure, and \(j,3j\) have the same parity.
Thus the covariance is \(\sum_{j\ge1}1/(6j^2)=\pi^2/36\), against \(\pi^2/12\) for each second moment.
The difference has mean zero and variance \(V=\pi^2/9\).
For \(\delta\le1/2\) the cosine interval has length \(\delta\) and lies in \([1/4,3/4]\).
The density bound \(4/(\pi\sqrt7)<1/2\) gives \(\mathbb E Y^4\le(\log3)^4+(\log2)^4+12<13.7<14\).

For \(m_k=2^k-1\) the surviving fourth-moment terms have one index four times or two indices twice, giving respectively \(m_k\mathbb E Y^4\) and \(6\binom{m_k}{2}V^2\).
Interpolation of the first and fourth absolute moments therefore gives \(\mathbb E|S_k|\gg\sqrt{m_k}\).
Since \(f\ge|\cdot|/2\), the choice with error less than one at zero and increasing degrees forces \(G_N(0)\to\infty\).
Rounding its logarithmic scale to a dyadic modulus costs at most \((\log2)/2\) in the logarithm.
Also \(G_N(0)\ge\log2\), so \(q\ge2\).
This gives \(\gamma^2\ge q/\sqrt2\) and \(c=1/(8e\sqrt2)\) in (7).
No estimate uniform in \(k\) or validity at all growing dyadic moduli for the canonical family is needed.

### Fixed canonical precision, lines 241–336

At \(k=8\) there are 128 positive and 127 negative terms.
Pairing gives a symmetric \(W\) independent of the last \(Y\), with characteristic function \(P=|\phi|^{254}\ge0\).
For a difference of independent copies the second moment is \(2V\) and the fourth is \(2\mathbb E Y^4+6V^2\).
The global upper cosine polynomial follows by integrating \(1-\cos x\ge0\) four times from zero and using evenness.
The fourth-order coefficient is below \(1.47\), so raising the bound for \(|\phi|^2\) to power 127 and using \(1+u\le e^u\) gives the quoted exponential.
I obtained \(127(V-0.24)>108.64\) and
\[
 127x(V-1.5x)>17.38\quad(x=0.16),\qquad
 127x(V-1.5x)>11.014\quad(x=0.64).
\]
Concavity and \(e^{11}>50000\) suffice for the middle interval.
The branch \(\cos(2\pi U)=(1-e^y)/2\) is interior on \([-2,1]\) since \(e<3\).
Its Jacobian times the cosine density gives at least \(c=e^{-2}/(2\pi)>0.0215\).
Removing this uniform component costs exactly \(3c\) in mass.
For \(x\ge1.2\), the sinc modulus is bounded by \(0.77728\) up to \(\pi\) by monotonicity and the degree-four Taylor bound at \(1.2\), and then by \(1/\pi\).
Hence \(e^{-254\cdot3c\cdot0.22}<0.028<0.03\).
Both endpoint overlaps in (11) are valid.

For (12), Tonelli applies to \(u e^{-ut}(1-\cos(tx))\).
Integration in \(t\) gives \(x^2/(u^2+x^2)\), with zero integral at \(x=0\) and integral \(\pi|x|/2\) otherwise.
The lower cosine bound gives \(|\phi(t)|\ge(1-Vt^2/2)_+\).
Integration by parts for the resulting upper estimate has vanishing boundary terms at zero and infinity.
The integration includes the tail where the comparison numerator is one.
The integral of \(e^{-253Vt^2/2}\) gives the upper bound with square \(254^2\pi/(9\cdot506)<6.673^2\).
Comparison with \(e^{-127Vt^2}\) gives \(\sqrt{127\pi/9}>6.656\).
On the small interval the excess after division by \(t^2\) is at most \(127\cdot1.5t^2e^{-108t^2}\).
Extending that integral to infinity, and bounding the two other pieces as in (11), gives loss below \(0.036\) including the factor \(1/\pi\).
This verifies both margins in (12).

For (13), \(e^x-2x>0\) on the nonnegative axis by its minimum at \(\log2\), and \(\cosh^2(x/2)=1+\sinh^2(x/2)\ge1+x^2/4\).
These give the rational majorants of the log remainder and curvature.
Bounded derivatives permit differentiation, and the cosine transform kernels are absolutely integrable.
Symmetry removes the sine term and \(P\ge0\) permits dropping \(\cos(tz)\) for an upper bound.
I get upper bounds \(0.0854+0.000008+0.03\cdot0.45=0.098908\) and \((0.0854+0.000008+0.015\cdot0.21)/2=0.044279\).
Even convex \(g\) has minimum at zero.
Independence, \(g'(0)=0\) and \(\mathbb E(Y+v)^2=V+v^2\) then give (14) with upper comparison
\[
 6.674+0.10+0.023(1.1+4.61^2)=7.2880983.
\]
Together with \(6.61\) from below and \(6.93<\log1024<6.94\), this leaves strict room on each side for both \(v=0\) and \(v=2\log10\).
The two fixed-\(k\) thresholds in (9) can be met simultaneously.
The proof gives no explicit cutoff for \(B\).

I checked the decimal inequalities with rational arithmetic, using \(3.14<\pi<22/7\) and squaring positive comparisons, including \(\sqrt\pi>1.77\) and \(\sqrt{108}>10.39\) for the loss.
For \(0\le x\le5\) I bounded \(e^x\) by its degree-20 sum from below and added \(x^{21}/(21!(1-x/22))\) from above, since successive ratios after the first omitted term are at most \(x/22\).
Reciprocals bound negative exponents.
These checks include \(0.693<\log2<0.694\), \(\log3<1.1\), \(\log10<2.305\), \(\cosh(0.37)<1.07\) and the tails at \(0.8,1.6\).
The degree-36 sum at 11 exceeds 50000.
The conclusions use analytic bounds throughout, with no simulation or numerical quadrature.

### Quadratic substitution and metric changes, lines 338–420

The nonsquare discriminant \(45\) gives the two positive reciprocal roots of \(x^2-7x+1\).
All positive powers separate them.
The trace recursion gives \(7,47,2207\) at \(q=2,4,8\).
Since \(4q\mid T_q+1\) initially and \(T_q-1\) is even, factorization of \(T_{2q}+1\) proves the induction.
Both monic minima reduce to \(z^2+z+1\) even modulo \(2q\).
Thus the substitution respects the defining relation, \(\beta^3\equiv1\), and \(\beta^4\equiv\beta\).
The unit multiple \((\beta,\beta^2)\) of the standard basis is swapped modulo \(q\).
Meanwhile \(\gamma=\beta^2=T_q\beta-1\) gives index \(T_q\) by the two integral bases, so the two powered orders really differ.
The notation \(\gamma\) here denotes a unit, independently of the earlier length scale.

For \(q\ge8\), \(T_q>2q+1\) propagates since \((2q+1)^2-2>4q+1\).
Thus for both traces \(T^2-4>4q^2\).
The weights are the positive roots of \(u^2-u/q+1/(T^2-4)=0\), with larger root on the expanding embedding.
Multiplication by any integral power of the unit changes the integral basis unimodularly.
Pullback by \(\omega^{-j}\) leaves the multiplication diagonal in real embedding coordinates.
The Gram entry \(1/q\), cross entry \(\eta/q\) and determinant \((\omega-\omega^{-1})^2/(T^2-4)=1\) give exactly (15), with no bound needed on the shear.

For \(j=1\) on the single order, the two congruences determine \(a,a'\bmod q\) from arbitrary \(b,b'\).
In orthonormal coordinates \(((a+\eta b)/\sqrt q,\sqrt q\,b)\) on each side, projection off the two first axes gives \(\sqrt q\,\mathbb Z^2\).
The kernel has \(b=b'=0\) and \(a,a'\in q\mathbb Z\), giving the same lattice.
A nonzero integral minor before scaling gives the lower volume bound \(q^{h/2}\) in each positive rank \(h\) of each piece.
Projection and index \(q^2\) now prove semistability, verifying the part of [v15](../../claims/Yin_C_G0926_v15.md#projection) used here without its arithmetic example or metric approximation.
This gives \(3/32\) at the fixed scales.
Applying the product bound to the kernel and image gives \(\Theta_{2s}(\Gamma_F)\le\Theta_{2s/\sqrt q}(\mathbb Z)^4\).
Division by \(d=2\) in (6) gives \(2\log\Theta_{2q^{-1/4}}(\mathbb Z)=O(e^{-\pi\sqrt q/4})\) by the geometric series in the text.

At 1024 the interval for \(b'\) has length \(4\sqrt2<6\), hence at most six integers even with closed endpoints.
Each fixes \(a\bmod q\).
For a fixed \(b\) and one residue the first-coordinate spacing is \(\sqrt q\), while the sum over the second coordinate has the same spacing.
The centered maximum bounds the numerator by \(6\Theta_{1/2}(\mathbb Z)^2\).
At \(b=0\) the unrestricted first-coordinate spacing is \(1/\sqrt q\), so the denominator is at least \(s\sqrt q=512\).
Using \(m^2\ge m\) for positive integers and the lower exponential sum at \(3.14\) raised to the fourth power gives
\[
 \Theta_{1/2}(\mathbb Z)\le1+2/(e^{4\pi}-1)<1.00001,\qquad
 6(1.00001)^2/512<0.01172<0.012<e^{-2}.
\]
This bound too is uniform in \(c\).

At \(j=0\), \(F\) fixes constants and the kernel line through \((1,-1)\) has spacing \(\sqrt{2/q}\).
Its mass is at least \(s\sqrt{q/2}\), proving the stated half-log bound at \(s=q^{1/4}\).
For any of (15) the shifted sum in the first coordinate is maximized at zero shift.
Thus at the fixed scales the event \(b=0\) has probability at least \(1/\Theta_{1/2}(\mathbb Z)>0.9999\).
In the \(j=0\) basis a centered integer then lifts the output with norm at most \(512/32=16\).

For the two orders the common quotient presentation sends \(\beta\) to \(\gamma\).
In the target basis \((\gamma^2,\gamma^3)\) the two source basis vectors have images \((-1,-1),(1,0)\) modulo \(q\).
This gives \(a\equiv-b'\) and \(a'\equiv b+b'\).
Any intertwiner differs from the unital map by multiplication by the image \(u\) of one, since powers generate.
The two coefficient pairings agree under the unital map by monic reduction.
Compatibility forces \(u^2=1\) modulo \(q\) by testing one argument at one and using unimodularity.
Modulo two the polynomial is irreducible, so in \(\mathbb F_4\) necessarily \(u=1\).
Thus the entry from \(a\) to \(b'\) is odd, enough for the same projection and kernel with arbitrary distinct shears.
The bound \(\mathcal B_A(16)^{1/2}\le3/32\) holds for every stated compatible intertwiner.
This uses only the finite bilinear test, with no phase or isodual metric assumption.

For \(j=1\) on both sides, the unital map matches first axes.
At \(b=0\) the normalized law of \(a\) is identical on each side and remains so after reduction.
Keeping these submasses in the affinity sum gives at least the geometric mean of the two event probabilities, hence \(\mathcal B_A(16)>0.9999\) for the affinity itself.

### Source completeness and scope of reliance

I checked [Bel17-U001](../literature/Bel17/Yin_U001.md#bel17-u001) against [Bell's 12 April 2017 notes](../../literature/pdf/Bel17--author-2017.pdf#page=3), Lemma 1 on p. 3, Theorem 7 and the subsequent statements on pp. 6–7.
Lemma 1 gives the product away from the roots, hence a rational identity that can be used after removing the unique vanishing factor as above.
Theorem 7 proves integrality, and I accept the irreducibility and degree stated there without a new proof audit of irreducibility.
Monic division gives the power basis of the specified order.
No identification with the maximal order is needed.
[Con26g, Theorem 3.7, pp. 6–7](../../literature/pdf/Con26g--author.pdf#page=6) confirms the trace dual for an integral generator by interpolation.

I checked [Gra84, §1, printed pp. 607–610](../../literature/pdf/Gra84.pdf#page=9), especially Theorems 1.12 and 1.18 and Observation 1.22.
A subgroup acting irreducibly suffices since the canonical vertices are unique and preserved by every isometry.
Finite fibres in Lemma 1.15 suffice for attainment, as the wedge determines the saturation and the index.
For shifted covariance I checked [RS17, arXiv:1502.04796v3](https://arxiv.org/pdf/1502.04796v3#page=3), pp. 1, 3–5, Theorem 2.1, Proposition 3.1 and Corollary 3.2.
The sum and difference bijection onto pairs congruent modulo twice the lattice yields a Gaussian inner product to which Cauchy–Schwarz applies with equality at zero shift in the second variable.
Its log Hessian there compares covariances, including after applying \(W_E^{-1/2}\) in the maximizing span.
[LRR26 v2, Lemmas 3.2–3.4 and the forward construction of Theorem 1.1, pp. 11–15](https://arxiv.org/pdf/2610.29238v2#page=11) confirm the density, optimization method and support convention.
The determinant comparison in v8 changes the objective and proves its bound for arbitrary initial covolume.

I accept [Letwin, Reis and Rothvoss, LRR26, arXiv:2610.29238v2, Corollary 4.4 (4.6), pp. 19–20](https://arxiv.org/pdf/2610.29238v2#page=19).
I verified the definitions on pp. 1–3, the relevant lift construction and the spectral argument for this corollary.
For the full-rank weakly stable lattice \(L\) itself, with \(n=2d\ge4\) here, the estimate is
\[
  \Theta_r(L)\le(1-e^{-1/(2er^2)})^{-n}\qquad(r>0).
\]
The restricted scale for the subsequent constant mass bound in Theorem 1.7 does not apply to (4.6).
Theorem 1.1 uses \(L^*\), whose dual \(L\) has all sublattice volumes at least one, so \(\operatorname{vol}(L^*)\le1\) as required for Lemma 3.4.
The maximizing support gives curvature at least \(2\pi/e\) there.
The dual of the projected lattice is the intersection of \(L\) with the orthogonal complement, so weak stability persists in the induction.
Summing first along the parallel fibres verifies uniformity of the product lift.

I checked [Milman, *Spectral estimates, contractions and hypercontractivity*, (1.1), Question 1, Theorem 1.1 and §2.1, pp. 671–672, 682–683](https://ems.press/content/serial-article-files/33655#page=3), at statement and applicability depth.
The smooth positive lift on Euclidean space has potential Hessian at least \(\alpha I\), \(\alpha=2\pi/e\), giving the required curvature condition.
The comparison applies on that space.
Pullback from the torus preserves norm and energy by uniformity and local isometry, so the torus eigenvalues dominate the lift's by min–max.
Milman counts zero at index one and LRR26 at index zero.
The torus frequencies are \(v\in L\), with eigenvalues \(4\pi^2\|v\|^2\).
The scaled Gaussian eigenvalues are \(\alpha\sum_i m_i\) for nonnegative integer multi-indices, counted with multiplicity.
Summing the decreasing heat weights at time \(1/(4\pi r^2)\) gives the displayed bound.
I did not reprove Milman's theorem or audit the entire source papers.

For the Fourier calculation I verified [Nat26, (4.6.1)](https://dlmf.nist.gov/4.6.E1) at \(z=e^{2\pi i u}\ne-1\) by taking real parts, and [Nat26, (25.6.1)](https://dlmf.nist.gov/25.6.E1) for the value of \(\zeta(2)\).
[Tao10, §1, Proposition 1](../../literature/pdf/Tao10/equidistribution-20100328.html#weyl) states the character criterion for sequence averages.
The varying primitive-grid measures here are handled by the direct approximation argument above.
[Lin and Hu, *Absolute moments in terms of characteristic functions*, arXiv:1809.07460v2, p. 3 immediately after (5)](https://arxiv.org/pdf/1809.07460#page=3) identifies the first absolute moment formula for finite first moment.
Here the second moment suffices for finiteness and v16 supplies the integral proof.
The additional identifications supply attribution, and I found no unresolved source premise at these uses.
I found no entries for Milman's article or Lin and Hu's paper in the shared bibliography.
Their registration remains separate bibliographic work outside this review.

### Limits and comparison with earlier findings

For lines 422–429 I compared the actual sufficient tests.
The two-order test allows an admissible identification and realizations, the one-order ball test allows a prescribed center and its permitted metrics, and the entropy test requires a common metric with \(q\) chosen from the original measure window.
Each asks for favorable choices on a subsequence of **every** shrinking input sequence.
In that regime the distinct irreducible actions have only the axes as proper nonzero invariant rational spaces.
At the indicated scales their intersection slopes are at least the mean, including in v9 by the image bound \(q^{d/2}\).
Thus each interior vertex has positive crossing rank and v1 gives slope range at most \(M\).
The fixed-scale comparison uses \(M=1536\mu\to0\), and the entropy comparison uses \(2M=3q\mu\le3/q\).
The [factor and degree reduction](../../claims/Yin_C_G0911_v1.md#digits) selects a unit factor of positive log measure below multiplicative measure two and descends by [norms](../../claims/Yin_C_G0231_v1.md#all-positive-power-existence-descent) at degree drops, preserving positivity without increasing total log measure.
I checked the reciprocity threshold in [Smy71, p. 169](../../literature/pdf/Smy71.pdf#page=1) and [Smy08, §5.1 (15), p. 328](../../literature/pdf/Smy08.pdf#page=7) at statement level for this comparison.
The cyclotomic inputs have zero measure.
The quadratic unit has fixed positive total log measure \(\log\alpha\), and the powered measures are \((q/2)\log\alpha\) and \(q\log\alpha\).
Neither family tests the universal subsequence quantifier in its required regime.

After the independent checks I compared the applicable portions of [R1491](Yin_R_G1491_v1.md#finding) and its [finite-fibre correction](Yin_R_G1491_v1.md#source-recheck), [R1584](Yin_R_G1584_v1.md#finding), [R1587](Yin_R_G1587_v1.md#finding), [R1605](Yin_R_G1605_v1.md#finding) and [R1606](Yin_R_G1606_v1.md#finding) for filtration, Gaussian laws, powered orders, mass, entropy and the sufficient tests.
I compared [R1620](Yin_R_G1620_v1.md#finding) and [R1621](Yin_R_G1621_v1.md#finding) for trace and metric conventions, [R1632](Yin_R_G1632_v1.md#finding) and [R1633](Yin_R_G1633_v1.md#finding) for the general comparison and projection, and [R1268](Yin_R_G1268_v1.md#finding), [R1460](Yin_R_G1460_v1.md#finding) and [R0417](Yin_R_G0417_v1.md#moving-salem-coherence-whole-independent-finding) for the circle logarithm, separated frequencies and continuous approximation.
I reread the current v14 and v15 passages after their assessment updates.
The dyadic qualification in v14 concerns its conductor example, and the clarification in v15 that the added term \(qb\) vanishes modulo two leaves the projection argument unchanged.
I found no conflicting qualification at these uses.
This review covers v16 and the indicated interfaces only, with no transfer of the earlier verdicts to its new arguments.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Complete statement](../../claims/Yin_C_G0926_v16.md#statement) | All three examples, common and paired metric quantifiers, (1), scales, rates and measure limits. |
| [Finding](#finding) | [Graph under squaring](../../claims/Yin_C_G0926_v16.md#diagonal) | Full argument (2)–(5), actual automorphisms, slopes, volumes, both strict bounds and all centers. |
| [Finding](#finding) | [Entropy comparisons](../../claims/Yin_C_G0926_v16.md#entropy) | Both sides of (6), weak stability, external input, scaling and (7). |
| [Finding](#finding) | [Fifth roots and equal weights](../../claims/Yin_C_G0926_v16.md#alternating) | Both metrics, all dyadic precisions, fixed constants, entropy rates and equal weights for all odd conductors in scope. |
| [Finding](#finding) | [Canonical metric](../../claims/Yin_C_G0926_v16.md#separation) | All of (8)–(9), derivative ratio, joint primitive sampling, tails, truncation and order of limits. |
| [Finding](#finding) | [Moments and growing precision](../../claims/Yin_C_G0926_v16.md#moments) | All of (10), moment interpolation, choice of degrees and moduli and dimension-independent exponent. |
| [Finding](#finding) | [Eight varying primes](../../claims/Yin_C_G0926_v16.md#fixed-canonical) | Entire argument (11)–(14), endpoints, errors, rational comparisons, simultaneous shifts and eventual threshold. |
| [Finding](#finding) | [Quadratic order](../../claims/Yin_C_G0926_v16.md#quadratic) | Trace arithmetic, substitution, distinct orders, (15), both common metrics, all lift and entropy bounds. |
| [Finding](#finding) | [Two powered orders](../../claims/Yin_C_G0926_v16.md#two-orders) | Both basis maps, all compatible intertwiners in the small bound and the unital lower bound. |
| [Finding](#finding) | [Limits](../../claims/Yin_C_G0926_v16.md#scope) | Positive total measure, comparison with the actual tests and remaining quantifiers. |
| [Finding](#finding) | [v1 actions](../../claims/Yin_C_G0926_v1.md#statement) | Normality, semistability and the irreducible isometry case of (2). |
| [Finding](#finding) | [v1 filtration](../../claims/Yin_C_G0926_v1.md#filtration) | Unique vertices, primitive kernels and quotient volume contraction. |
| [Finding](#finding) | [v5 Gaussian law](../../claims/Yin_C_G0926_v5.md#gaussians) | Scale, mass, translates, centered samples and covariance convention. |
| [Finding](#finding) | [v5 duality](../../claims/Yin_C_G0926_v5.md#duality) | Periodization, maximum, zero frequency, covariance and matrix shifts. |
| [Finding](#finding) | [v5 support](../../claims/Yin_C_G0926_v5.md#optimization) | Variational inverse and domination on bounded trace sets used in v8. |
| [Finding](#finding) | [v7 affinity](../../claims/Yin_C_G0926_v7.md#statement) | Residue normalization and additive identification only. |
| [Finding](#finding) | [v7 orders](../../claims/Yin_C_G0926_v7.md#powers) | Unital power-basis isomorphism and intertwining on the two quadratic orders. |
| [Finding](#finding) | [v8 (D)](../../claims/Yin_C_G0926_v8.md#slopes) | Equal-slope mass estimate in each indicated rank and metric. |
| [Finding](#finding) | [v8 determinant proof](../../claims/Yin_C_G0926_v8.md#optimization) | Upper estimate on rescaled lattices via the penalized objective. |
| [Finding](#finding) | [v8 projection](../../claims/Yin_C_G0926_v8.md#graded) | Fibre inequality and application of the scalar determinant bound. |
| [Finding](#finding) | [v8 (H)](../../claims/Yin_C_G0926_v8.md#affinity-comparison) | Upper inequality for every additive identification without distinct minima. |
| [Finding](#finding) | [v8 test](../../claims/Yin_C_G0926_v8.md#threshold) | Permitted realizations, powers and subsequence quantifier for comparison. |
| [Finding](#finding) | [v9 experiment](../../claims/Yin_C_G0926_v9.md#statement) | One-order sampling with hypotheses relaxed as specified in v16. |
| [Finding](#finding) | [v9 substitution](../../claims/Yin_C_G0926_v9.md#substitution) | Ring map on the generator and its independently verified existence in these examples. |
| [Finding](#finding) | [v9 information](../../claims/Yin_C_G0926_v9.md#information) | Conditional Shannon entropy of the full pair in nats. |
| [Finding](#finding) | [v9 lift argument](../../claims/Yin_C_G0926_v9.md#ball-proof) | Translated coset expectation and event comparison only. |
| [Finding](#finding) | [v9 (I)](../../claims/Yin_C_G0926_v9.md#entropy-proof) | Full fibre argument and both Gaussian widths under additivity. |
| [Finding](#finding) | [v9 external estimate](../../claims/Yin_C_G0926_v9.md#external) | LRR26 v2 (4.6), weak stability, correct lattice, scale and exponent in (7). |
| [Finding](#finding) | [v9 torsion](../../claims/Yin_C_G0926_v9.md#torsion) | Equal-weight invariance and covariance bound at the specified radius. |
| [Finding](#finding) | [v9 tests](../../claims/Yin_C_G0926_v9.md#test) | Ball and growing entropy criteria, precision window and allowed choices. |
| [Finding](#finding) | [v10 metric](../../claims/Yin_C_G0926_v10.md#metrics) | Canonical weights with both conjugate coordinates. |
| [Finding](#finding) | [v10 trace](../../claims/Yin_C_G0926_v10.md#trace) | Interpolation, dual of a power basis and determinant normalization. |
| [Finding](#finding) | [v11 coefficient pairing](../../claims/Yin_C_G0926_v11.md#isodual) | Unimodularity, isoduality and normality for the canonical metric. |
| [Finding](#finding) | [v11 compatibility](../../claims/Yin_C_G0926_v11.md#compatibility) | Bilinear pairing modulo the precision on the two orders. |
| [Finding](#finding) | [v11 multipliers](../../claims/Yin_C_G0926_v11.md#multipliers) | Multiplier criterion after the unital identification, at pairing level. |
| [Finding](#finding) | [v14 comparison](../../claims/Yin_C_G0926_v14.md#affinity) | First paragraph, general semistable graph estimate and numerical specialization. |
| [Finding](#finding) | [v15 projection](../../claims/Yin_C_G0926_v15.md#projection) | Kernel, image and sublattice volume method only, checked in the exact quadratic metrics. |
| [Finding](#finding) | [C147 v16](../../claims/Yin_C_G0147_v16.md#sign) | Radially damped logarithmic sine expansion in square mean. |
| [Finding](#finding) | [C147 v189 separation](../../claims/Yin_C_G0147_v189.md#resultants) | Separated divisor method only, with the new prime condition proved in v16. |
| [Finding](#finding) | [C147 v189 integral](../../claims/Yin_C_G0147_v189.md#constant) | Mean, variance and absolute moment identity only. |
| [Finding](#finding) | [C171 v1](../../claims/Yin_C_G0171_v1.md#two-block-discrete-torus-limit) | Product approximation for fixed dimension and the character argument only. |
| [Finding](#finding) | [Bel17-U001](../literature/Bel17/Yin_U001.md#bel17-u001) | Original pp. 3, 6–7, factorization, integral polynomial, degree and irreducibility for the power basis. |
| [Finding](#finding) | [Common contract](../../tasks/Yin_T_G0002_v1.md#contract) | Full positive-gap scope and total measure convention for comparison only. |
