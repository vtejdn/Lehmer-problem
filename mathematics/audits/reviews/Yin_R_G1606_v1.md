---
author: Yin
---

# Independent review of Gaussian images and conditional entropy on one powered order

<a id="finding"></a>
## Whole-proof finding for G0926 v9

At 2026-12-13T02:10 UTC I completed the mathematical review for Yin of the [fixed candidate](../../claims/Yin_C_G0926_v9.md#statement), lines 1–532, SHA-256 `38902EC25CA1F03AA70994329CC3FB681478472E343A81A5C529D7BD2A9F5A78`.
I was the independent reviewing agent and took no part in proof development.
I received the assignment and a revision notice without proposer discussion, development account or defense.
The replacement digest identifies the text I read from the outset.
I verified the digest and reread the entire matching text, including the definitions and anchors.
I have no complete comparison with the superseded bytes and rely only on the final revision.
I formed my findings from the candidate, contracts, mathematical premises and source passages before consulting prior project findings about those premises.
I inspected the v8 arguments independently before consulting the separate finding selected for v8.

**I recommend acceptance of the bounds, sufficient implications, digit obstruction and counterchecks at their stated scope.**
I found no mathematical gap or circular dependence in the reviewed argument.
The [v8 decision](../../claims/Yin_C_G0926_v8.md#decision-determinant-and-affinity) now covers the inputs described as pending at lines 24 and 529 of the fixed v9.
This finding makes no adoption decision.
Neither proposed lower bound has been obtained, and neither the [individual](../../tasks/Yin_T_G0001_v1.md#contract) nor the [common](../../tasks/Yin_T_G0002_v1.md#contract) Lehmer problem is settled here.

### Precision, image and the two axes

Degree preservation identifies the full powered lists with the distinct roots of the two minima.
Thus the total logarithmic measures are \(\nu\) and \(2\nu\), so the minima are coprime over \(\mathbb Q\).
Inversion pairs the original conjugates without fixed points, giving even \(d\ge2\).
For the coefficient map taking a full list to its squares, each output is \(c_i^2+2H_i(c)\) with integral \(H_i\), by elementary symmetric functions modulo two.
This fixes integral vectors modulo two and sends a difference divisible by \(2^u\) to one divisible by \(2^{u+1}\) for \(u\ge1\), since the paired entries have even sum.
Starting with the minimum of \(\alpha\), the first congruence and \(j\) gains give \(Q\equiv R\bmod 2^{j+1}\), including \(j=0\) and repeated residue roots.

Monic division gives free power bases over \(\mathbb Z/q\mathbb Z\).
The common presentation identifies the two order quotients, after which inclusion of the smaller order induces the map into \(O/qO\).
Equivalently \(Q(\beta^2)\in qO\), so substitution descends, is additive and satisfies \(FT=T^2F\).
Reduction modulo two gives squaring of elements, whereas for \(q\ge4\) substitution fixes the scalar \(2\) and its square differs from it modulo \(q\).
The images of the basis powers with exponents \(0,\ldots,d/2-1\) are distinct members of the target basis with even exponents, giving \(q^{d/2}\) different linear combinations.
For \(2+\sqrt3\) the positive conjugates stay distinct under powering, and the trace recursion preserves evenness.
The unit quadratic gives \(\beta^2\equiv-1\pmod{2O}\), so \((q/2)(1+\bar\beta)\) is killed and is nonzero even at \(q=2\).

The map \((x,y)\mapsto\bar y-F(\bar x)\) is onto by varying \(y\).
The kernel has index \(q^d\), hence after scaling its volume is \((q/(st))^d\) and its mean slope is \(m=\frac12\log(q/(st))\).
Both multiplications have integral inverses, and the intertwining identity also intertwines their inverses.
Scaling and reflection commute with \(S\).
Normality on the two copies gives expansion \(M=\nu+2\nu\), counting all eigenvalues of the complexifications.
The embedding metrics provide such choices by orthogonal real and complex blocks and separate scalar normalization.

The finite-index kernel has the same rational span as the product before scaling.
In the transported rational structure the polynomial projections in \(S\) split every invariant subspace, and each summand is simple.
The first primitive axis intersection before scaling has index \(\lvert\operatorname{im} F\rvert\) by the map \(x\mapsto F(\bar x)\).
The second is \(qO\).
The first scaled slope is at least \(m+\tfrac12\log(t/s)\), and the second equals \(m+\tfrac12\log(qs/t)\).
At either endpoint of \(s\le t\le qs\), equality with the mean still excludes a proper vertex, whose initial average is strictly below the mean.

I checked the simultaneous crossing estimate of v1 on this lattice.
Saturation of planes determined by bounded basis wedges gives attained minima, and projection followed by saturation gives submodularity and nested primitive vertices.
Lifting sublattices gives semistable graded pieces, while subtraction of the kernel ordinate bounds quotient slopes by the last slope.
In the adapted two-flag decomposition the sum of positive jumps of permutation positions counts each cut with its crossing rank.
Choosing precisely those positions in one exterior power uniquely maximizes the increase.
Triangular factors preserve the extreme component through their diagonal blocks, leaving decomposable vectors and covectors with a nonzero integral scalar in primitive generators.
Changing to orthogonal lifts preserves this component, and the graded primal and dual bounds give norm at least the exponential of the weighted sum of jumps.
Every proper cut here has crossing rank at least one, so the slope range is at most \(M\), also for a single segment.
At \(s=t=1\) reflection therefore gives \(\lambda(\Gamma_F)\ge\frac12\log q-M\).
No inverse of \(F\) enters this argument.

### What is needed from v8

I inspected [v8](../../claims/Yin_C_G0926_v8.md#statement), lines 1–280, SHA-256 `B998C40FD9E74E3BCD7026076235A1FEB61AD20BE2C12A71C3A6920C149312E4`, at the following interfaces.
For (F), hence (A), (G) and the first test, and for (J), adoption requires support for (D) on arbitrary Euclidean lattices at the indicated widths and covolumes.
For the common-ring example it requires the projection inequality in the proof of (D) and the **upper** half of (H) for an additive identification without distinct characteristic polynomials.
The lower half of (H), (E) and the proposed v8 lower bounds supply no premise.
The singular substitution is never used as an identification in (H).
The slope argument itself, (I), (K), the second test, the digit estimate and the odd-order countercheck are independent of v8.
The selected [independent finding R1605](Yin_R_G1605_v1.md#finding) covers these inputs at the same digest.
I verified that the first 280 lines still hash to that value after the assessment was appended.
The dependency conditions are therefore satisfied.

For (D) I traced the determinant upper bound through the penalized maximum.
A bounded trace gives a summable Gaussian majorant and upper semicontinuity even at loss of rank by the supremum formula in v5.
Duality bounds logarithmic growth at infinity, so the positive trace penalty gives attainment.
Zero gives ratio one, covered by the rank-zero sublattice.
On a nonzero maximizing image \(E\), both signs of a symmetric variation are available with fixed support and locally Gaussian domination.
Writing \(W_E\) for the restriction gives
\[
  2\pi W_E^{-1}\Sigma W_E^{-1}=(I_E+W_E)^{-1}+2\varepsilon I_E=:D.
\]
Thus \(B=L\cap E\) spans \(E\).
The translates of the density \(g\) in v8 by \(B\) sum to \(1/\operatorname{vol}B\), so \(g\) integrates to one on \(E\).
At zero \(g(0)=1/(\operatorname{vol}B\,\rho_W(L))\).
After the linear change by \(W_E^{-1/2}\), the sum and difference bijection modulo twice the lattice and Cauchy–Schwarz in v5 give the shifted covariance bound by taking the log Hessian at equality.
Consequently the negative log density has Hessian at least \(2\pi D\).
Evenness and Gaussian integration give
\(\rho_W(L)\operatorname{vol} B\le\det(D)^{-1/2}\le\det(I+W)^{1/2}\).
Bounding the penalized maximum and letting the penalty vanish at each fixed test matrix gives the upper estimate needed for (B) by rescaling.

For a primitive sublattice, the parallel components in each projection fibre form a translate, whose Gaussian mass is maximal at zero.
Iterating the product bound and applying (B) with \(\gamma=e^{\lambda_i}\) on each semistable quotient gives the first inequality of (D).
For \(z=s^2e^{-2x}\) the scalar summand \(\tfrac12\log(1+z)\) has second derivative \(2z/(1+z)^2\le1/2\) in \(x\).
Averaging at the mean cancels the linear term and comparison with the midpoint bounds the variance by \(M^2/4\), giving \(M^2/16\) per rank.
For (H), take the weights at width \(\sqrt2s\) on each matched product of cosets.
Their sum dominates their Euclidean norm, whose square is the product of the two unnormalized coset masses at width \(s\).
Summation and the two normalizers give the claimed upper comparison.
These checks cover the inputs to v9 without deciding the full v8 candidate.

### Coset mass, balls and prediction

Each lift set is a nonempty discrete coset meeting bounded balls in finite sets, so its distance minimum exists and depends continuously on the center for each residue.
Unfolding the periodization as in C914 v26 and using the product of the Gaussian transforms in C589 v1 with parameter \(s^{-2}\) gives the coefficients \(s^n e^{-\pi s^2\|w\|^2}/\operatorname{vol} L\).
Their positivity gives both the centered maximum and the zero-frequency lower bound.
Summing the source weights against the lift weights gives exactly the translated mass at width one on \(\Lambda_{s,t}\) divided by \(\Theta_s(O)\).
Use (D) in rank \(2d\) with \(e^{-2m}=st/q\), then divide by at least \(s^d\).
This gives \((1/s+t/q)^d e^{dM^2/8}\) in (F) with the two metrics independent.

At \(s=16,t=160,q=1024\), the base is \(7/32\) and a successful lift contributes at least \(e^{-4\pi d/25}\).
Here \(M=1536\mu\le1/20\).
The four stated odd terms for \(\log(32/7)\) sum to \(1454045597600/960617046753>1.51\).
Even \(1.51-4(22/7)/25-1/3200=1+153/22400\), proving strict (A) at the endpoint.
A zero success probability satisfies (A) directly.
For a prescribed list of at most \(e^d\) centers the union bound costs a factor of at most \(e^d\), including adaptive selection within that list.

Conditional masses exist simultaneously almost everywhere by conditioning the countably many atom indicators.
For fixed \(c\), the tilt is bounded because there are finitely many residues, and its exponential is at most the full shifted coset mass.
Subtracting the tilt lower bound from \(D(p_c\Vert G_s)\) gives divergence from the normalized tilted law.
The bounded log change preserves infinite divergence.
For \(P(x)=0\), \(p_C(x)=0\) almost surely.
On the joint support each of the three log ratios in the splitting has integrated negative part at most \(1/e\), by comparison to its denominator law and marginalization for the term depending only on \(x\).
Thus the averaged divergence is \(I(X;C)+D(P\Vert G_s)\) even in the extended sense.
If the left side of (G) is finite, the squared lift error dominates the squared minimum and permits averaging the lower bound using (F) uniformly in \(c\).
An infinite left side already suffices.
No uniform bound on the tilt over centers, independence of the lift or finite entropy of \(C\) is assumed.

The tilt in [C297](../../claims/Yin_C_G0297_v1.md#disjoint-smoothing-relative-entropy) supplies the method.
For attribution I checked Polyanskiy and Wu, MIT 6.441, Spring 2016, [Chapter 3, Theorems 3.3 and 3.5, (3.1), PDF pp. 3–4](https://ocw.mit.edu/courses/6-441-information-theory-spring-2016/486b7d83cc428acf75b74323ecafcc11_MIT6_441S16_chapter_3.pdf#page=3).
The finite-divergence formulas use the center as conditioning variable, \(X\) as response and \(G_s\) as reference.
The candidate proves the needed extensions directly.

### Entropy of the original pair and the gain

With a common metric the joint Gaussian is centered on \(O\oplus O\), and its finite entropy follows from Gaussian decay.
Every residue is attained by varying \(Y\).
The fibres of the sum map are precisely translates of \(\Gamma_F\), and dividing the mass of the fibre by the sampled atom gives the reciprocal conditional probability.
Truncate the sum over lattice differences to a finite set containing zero.
Its logarithm is nonnegative, convex by Hölder and integrable by its at most linear growth.
Jensen at mean zero followed by monotone convergence gives the lower side of (I).

For each conditional distribution Jensen gives \(H(p_u)\le 2\log\sum_z\sqrt{p_u(z)}\), with finite square-root sum.
The second Jensen step averages the **squares** of these sums.
The factor \(\Pr[U=u]\) cancels both square-root denominators.
Ordered pairs in one fibre are uniquely \((z,z+v)\) with \(v\in\Gamma_F\), permitting the nonnegative rearrangement.
Completing the square leaves the factor \(e^{-\pi\|v\|^2/(4s^2)}\) times a shift ratio at \(v/2\) bounded by one.
This gives width \(2s\) on the upper side of (I).
The entropy is conditioned on a residue but counts the full pair before reduction.

For (J), (D) on the reflected lattice of mean \(\frac12\log q\) gives
\(h_{q,s}\le\log(1+4s^2/q)+M^2/8\).
The fixed ratio \(4s^2/q\) is one.
The three terms of the series for \(\log 2\) give \(842/1215\) and adding the stated tail majorant gives \(23581/34020\).
Thus \(0.69<\log 2<0.6932\) and the upper bound with \(1/3200\) added is below \(0.694\).

On \(O\), irreducibility and v1 (2) put the last slope at most \(\nu\) since the mean is zero.
A primitive rank-\(k\) sublattice of \(O^*\) is the dual of the quotient by its annihilator, of quotient volume at most \(e^{k\nu}\).
Nonsaturation only increases the sublattice volume, hence \(\lambda(O^*)\ge-\nu\).
Differentiating the periodization identity twice at zero is justified by locally summable Gaussian majorants and gives \(C(O/s)+C(sO^*)=I\) with \(C=2\pi\operatorname{Cov}\) at unit scale.
For the bound (3) in v5, the first variation at the maximizing matrix gives \(\pi A^+\Sigma A^+=\Phi I\) on its image.
The same periodized density calculation there yields \(1\le e^{-k\lambda}(2\Phi)^{-k/2}\) in image dimension \(k\), hence \(\log\Theta_r(L)\le nr^2 e^{-2\lambda}/2\) by the scalar test.
Convexity of \(t\mapsto\log\Theta_1(\sqrt t L)\) bounds minus twice its derivative at one by four times its value at \(1/2\), giving the trace bound.

In particular \(\operatorname{tr}C(sO^*)\le4de^{2\nu}/s^2\).
The entropy identity \(H(X)=\log\Theta_s(O)+\operatorname{tr}C(O/s)/2\) gives the claimed lower bound.
Independence, centering and \(C(O/s)\preceq I\) give \(\mathbb E\|X+Y\|^2\le ds^2/\pi\).
Grouping atoms cannot increase entropy.
Comparison to the lattice Gaussian of width \(\sqrt2s\) costs at most \(d/2\) in energy, with the dual mass at \(1/(\sqrt2s)\) costing at most \(de^{2\nu}/(4s^2)\).
These countable cross-entropy bounds follow by exhausting the support in \(p\log(q'/p)\le q'-p\) with finite cross entropy.

Since \(U\) is a function of the independent pair, \(H(U)=2H(X)-d h_{q,s}\).
Subtracting the ordinary residue entropy upper bound costs \((4+1/4)e^{2\nu}/s^2=17e^{2\nu}/1024\) per degree in the two dual errors.
The gain per degree is at least
\[
  \tfrac52(0.69)+\tfrac12-\frac{17}{1024}\frac{30}{29}-\frac1{3200}
    =\frac{819429}{371200}>2.2,
\]
using \(2\nu\le1/30\) and the geometric majorant for the exponential.
Both sums use the same laws.

### External input and growing precision

I accept [Letwin, Reis and Rothvoss, arXiv:2610.29238v2, Corollary 4.4, (4.6)](https://arxiv.org/pdf/2610.29238v2#page=19) at the scope used here.
I checked the definitions and Gaussian normalization on pp. 1–2, Theorem 1.1 on p. 3, its forward construction on pp. 14–15 and the corollary and proof on pp. 19–20.
Weak stability concerns volumes in the respective spans, with no equality required at full rank.
Theorem 1.1 is applied to \(L^*\), whose dual is the weakly stable \(L\).
The construction periodizes the density on a maximizing subspace and uses the weakly stable dual of the projected lattice for the orthogonal complement.
Summing first over the parallel translates gives uniformity on the full torus.

The resulting Euclidean density \(f\) satisfies \(\nabla^2(-\log f)\succeq(2\pi/e)I\).
This is the positive curvature condition in [Milman, *Spectral estimates, contractions and hypercontractivity*, (1.1), Question 1, Theorem 1.1 and §2.1, pp. 671–672, 682–683](https://ems.press/content/serial-article-files/33655#page=3).
I checked the comparison statement and the Gaussian spectrum there.
The eigenvalue indexing shifts by one since Milman starts at index one with eigenvalue zero.
Pullback of torus eigenfunctions preserves both squared norm and Dirichlet integral by uniformity and the local isometry, giving the required min–max direction.
The torus frequencies are in \(L\), with eigenvalues \(4\pi^2\|v\|^2\).
The Gaussian eigenvalues are \((2\pi/e)\sum_i m_i\) for nonnegative integer multi-indices, by scaling.
At time \(1/(4\pi r^2)\) comparison of the heat sums therefore bounds \(\Theta_r(L)\) by \((1-e^{-1/(2er^2)})^{-n}\) for all \(r>0\).
I did not re-audit the complete source papers or their foundational inputs.

The standing convention on p. 2 is \(n\ge2\), satisfied here since \(n=2d\ge4\).
Even in rank one the displayed estimate follows directly for spacing at least one, since the nonzero mass is at most \(2/(e^{\pi/r^2}-1)\le1/(e^{1/(2er^2)}-1)\).
For \(\gamma=\sqrt q\,e^{-M}\) every rank-\(k\) sublattice of \(\Gamma_F\) has volume at least \(\gamma^k\).
Hence \(L=\gamma^{-1}\Gamma_F\) is full-rank weakly stable.
The width \(r=2s/\gamma\) gives exponent \(qe^{-2M}/(8es^2)\), and \(n/d=2\) gives the prefactor in (K).

Maximality gives \(4\le q\le\mu^{-1/2}<2q\), including \(\mu=1/16\).
Thus \(1/(4q^2)<\mu\le1/q^2\), \(1/(8q)<\nu\le1/(2q)\) and \(2M\le3/q\).
At \(s=q^{1/4}\) the exponent magnitude lies between \(x_q-\eta_q\) and \(x_q\), with \(x_q=\sqrt q/(8e)\) and \(\eta_q=3x_q/q<x_q\).
The logarithmic bounds in v9 give the stated two-sided estimate for the **right side** of (K), with relative excess bounded by \((e^{\eta_q}-1+b_q)/(1-b_q)\to0\).
They yield no matching lower bound for the entropy.

### The two tests and the restriction on digit certificates

If the unrestricted positive gap fails, take polynomials with positive logarithmic measures tending to zero.
Remove zero roots and use multiplicativity with content, leading coefficients and multiplicities retained.
Below multiplicative measure two the content and the absolute leading and constant coefficients of all primitive irreducible factors are one, and some factor has positive logarithmic measure.
A degree drop under a power gives a norm to the power field of smaller degree.
It is a unit, and the extensions of any embedding of that field give the same modulus on the original unit.
Grouping them divides the positive total logarithm by the degree of the power field over the field of the norm.
This descent terminates with all powers of full degree.
I accept Smyth's bound at the [recorded primary statement](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions), printed p. 169, as also recorded for [Smy08, §5.1, (15)](../literature/Smy08/Yin_U002.md#smy08-reciprocal-number).
Eventually the endpoint is nonzero, nontorsion and below the multiplicative threshold given by the real root greater than one of \(x^3-x-1\).
This gives reciprocity at the endpoint without assuming its preservation by descent.

Every subsequence of such a shrinking sequence eventually enters the uniform range of (A), ruling out even equality in the proposed lower bound for one prescribed center per input.
For the second test \(q\to\infty\), and eventually \(\epsilon_q\le1/(16e)\) and the upper multiplier is at most four.
For \(\sqrt q>16e\log4\), \(4e^{-\sqrt q/(8e)}<e^{-\sqrt q/(16e)}\le e^{-\epsilon_q\sqrt q}\).
The polynomial threshold uses \(100\log q/\sqrt q\to0\).
Thus either universal subsequence assertion would suffice, with the allowed metrics chosen separately for each input.
A positive gap would make both assertions vacuous.

For any nonzero coordinate \(w\) use **multiplication by \(\beta\)** on \(O\), including on the output side.
The first \(d\) iterates are independent by irreducibility, so in covolume one the orbit volume is at least one.
Unitary diagonalization and the Vandermonde determinant give this volume as \(\lvert\operatorname{disc}Q\rvert^{1/2}\prod_i|w_i|\).
Arithmetic–geometric mean on the squared moduli gives \(\|w\|^2\ge D_Q\).
The discriminant here is that of the power basis for the actual minimum.

At width \(b\), comparison on \(\mathbb Z\) with the Gaussian centered at the digit mean has finite cross entropy and normalizer at most \(\Theta_1((\|v_i\|/b)\mathbb Z)\).
Comparison to the product of the marginals bounds the joint entropy by the sum of the marginal entropies, and grouping cannot increase it.
Zero pairwise covariances cancel all mixed variance terms in the energy, leaving the nonpositive mean contribution after subtraction.
Neither independence of the digits nor injectivity of the sum map is needed.
The remaining logarithms decrease with length, and \(2e^{-u}/(1-e^{-u})\le3e^{-u}\) for \(u\ge\log3\), including equality at the endpoint of this scalar estimate.

I checked the second term of C219 v10 at \(\beta\), whose total logarithmic measure is \(\nu\to0\) and whose every positive power preserves degree.
Bounded \(D_Q\) is excluded by a fixed prime above twice its bound in C219 v1, using the discriminant index and the Frobenius resultant in the joint Vandermonde.
For \(L=\log D_Q\) large put \(z=\sqrt{\rho L}\), \(x=z-\tfrac12\log z\), \(k=\lceil2L/x\rceil\).
The elementary prime interval in C219 v9 gives \(\gg e^x/x\) primes between \(e^x\) and a fixed multiple, enough for \(k^2\) distinct choices.
All preserve degree, so the determinant branch alone applies.
In [Mat96, (5)–(7)](../literature/Mat96/Yin_U001.md#mat96-finite-multiprime-formula) the powered blocks are disjoint by nontorsion, the divided derivatives give the base multiplicity \(k\), and the admissible discriminant parameter is \(D_Q\).
The numerator is at least \(2k^2(kx-L-\log(k+k^2))=(2+o(1))k^2L\), the denominator is \(O(e^x k^4)\), and \(L/k^2\to\rho/4\).
Thus \(\nu\gg z^{1/2}e^{-z}\), giving \(z\ge U_Q+\tfrac12\log U_Q-O(1)\).
This verifies the positive second term needed for \(\rho\log D_Q\ge U_Q^2\) eventually.
Also \(U_Q\ge\log(2q)\).

Thus at \(b=2s\) one has \(u=\pi D_Q/(4\sqrt q)\ge(\pi/(4\sqrt q))\exp((\log(2q))^2/\rho)\), so \(u/\sqrt q\to\infty\).
At \(b=s\) the energy penalty is larger.
For \(r\le Cd\) the normalized upper bound on the digit expression is therefore \(o(e^{-B\sqrt q})\) for each fixed \(B>0\).
Cross entropy makes that expression a **lower** certificate for log mass.
Of the two widths, only \(s\) gives a lower certificate for the entropy through (I).
This obstruction supplies no upper bound for either mass or entropy and does not treat arbitrary correlated digits.

### Cyclotomic counterchecks

I accept the cyclotomic minimum and degree at the [Bell source inspection](../literature/Bel17/Yin_U001.md#bel17-u001), pp. 6–7, for all positive orders.
No assertion about maximal orders or separability after reduction is needed.
For \(d=2^{m-1}\), \(m\ge3\), the \(d\) roots of \(z^d+1\) have order \(2^m\).
In the orthonormal power basis \(T^d=-I\) and the signed shift is orthogonal.
Hence \(T^{d/2}+T^{-d/2}=0\), \(B=B^*\), \(B^2=2I\) and \(V_0^{-1}=B-I\) is integral.
The unimodular change of the second metric commutes with the action.
The initially identical laws give affinity one.
In the new orthonormal coordinates the same abstract identification sends \(x\) to \(V_0^8x\) modulo \(q\).

The exact graph is primitive by the quotient coordinate \((y-V_0^8x)/q\).
Repeated squaring gives \(V_0^{\pm8}=577I\pm408B\).
The integral substitution \(x=V_0^{-4}w\) gives graph Gram matrix \(1154I\).
For \((0,qz)\) the perpendicular projection is \((-V_0^8u,u)\) with \((I+V_0^{16})u=qz\).
Since \(I+V_0^{16}=1154 V_0^8\), the squared norm is \(q^2\|V_0^{-4}z\|^2/1154\).
Unimodularity gives the entire projected lattice with the indicated metric.
The theta arguments at squared width \(512\) are \(577/256\) and \(1024/577\), both above \(1.7\).
For such \(t\), \(e^{\pi t}>e^5>101\) already by the terms through degree six for \(e^5\).
Thus \(\vartheta(t)\le1+2/(e^{\pi t}-1)<1.02\), and the projection inequality bounds the mass by \(1.02^{2d}\).
The denominator in the upper half of (H) is at least \(16^d\), so the \(d\)-th root of the affinity is at most \(1.02^2/16=2601/40000<1/9\).
Distinctness fails, and the example excludes the threshold \(9^{-d}\) only as a guarantee uniform over arbitrary normal metrics.

For odd order \(N>1\), both two and \(512\) are invertible modulo \(N\).
This supplies the indicated starting generator and makes substitution an integral automorphism permuting the embeddings.
It preserves the normalized embedding metric and Gaussian law, while multiplication by \(\beta\) is isometric.
Independence gives identical sum laws after reduction, so the gain is zero.
The lift \(\sigma X\) has expected squared norm at most \(16^2d/(2\pi)\), giving failure probability at most \(1/(32\pi)\) by Markov's inequality at \(64^2d\).
The success probability exceeds \(e^{-d}\).
Here both measures are zero and the minima coincide.
Neither example contradicts the positive-measure results.

### Source coverage and limits

After checking the premises I compared [R1491](Yin_R_G1491_v1.md#finding) with its [source correction](Yin_R_G1491_v1.md#source-recheck), [R1584](Yin_R_G1584_v1.md#finding), [R1587](Yin_R_G1587_v1.md#finding), [R1126](Yin_R_G1126_v1.md#finding) and [R1463](Yin_R_G1463_v1.md#finding) at their respective slope, Gaussian, order, reduction and discriminant bindings.
They agree at the uses above.
I reused the recorded source evidence for the earlier inputs, including the finite selected-prime formula, without a new full audit of those originals.
The direct source checks above cover the external estimate and the information formulas at the stated depth.
I found no unresolved source premise at these uses.
I checked the numerical margins by exact rational arithmetic.
This review covers the identified text alone and makes no claim of proof-assistant verification.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Single-order experiment](../../claims/Yin_C_G0926_v9.md#statement) | Full hypotheses and conclusions, total measure, powers, metrics and scope of the open tests. |
| [Finding](#finding) | [Powered minima](../../claims/Yin_C_G0926_v9.md#frobenius) | Degree, coprimality, evenness, full precision, image count and singular example. |
| [Finding](#finding) | [Substitution](../../claims/Yin_C_G0926_v9.md#substitution) | Well-defined ring map, intertwining, two quotient maps and the possible kernel. |
| [Finding](#finding) | [Metrics and laws](../../claims/Yin_C_G0926_v9.md#lifts) | Separate normal metrics and covolume, Gaussian normalization and information conventions. |
| [Finding](#finding) | [Distance](../../claims/Yin_C_G0926_v9.md#lift-distance) | Full cosets, attainment and prescribed centers. |
| [Finding](#finding) | [Conditioning](../../claims/Yin_C_G0926_v9.md#information) | Countable laws, Euclidean centers, joint conditioning and extended divergences. |
| [Finding](#finding) | [Ball bound](../../claims/Yin_C_G0926_v9.md#ball) | Every center, event, parameters and strict inequality in (A). |
| [Finding](#finding) | [Mass bound](../../claims/Yin_C_G0926_v9.md#coset-mass) | All powers, widths, endpoints and independent metric choices in (F). |
| [Finding](#finding) | [Prediction bound](../../claims/Yin_C_G0926_v9.md#prediction) | Arbitrary source law, dependent center and lift, energy and information terms in (G). |
| [Finding](#finding) | [Axis proof](../../claims/Yin_C_G0926_v9.md#scaled-lattice) | Index, transported rational structure, exact axis estimates, crossing ranks and least slope. |
| [Finding](#finding) | [Two lattices](../../claims/Yin_C_G0926_v9.md#frobenius-lattices) | Scaled kernel and reflection for the sum observation. |
| [Finding](#finding) | [Proof of (F) and (A)](../../claims/Yin_C_G0926_v9.md#ball-proof) | Shift, normalization, rank, constants, strict margin and list of centers. |
| [Finding](#finding) | [Proof of (G)](../../claims/Yin_C_G0926_v9.md#prediction-proof) | Tilt, conditional splitting, negative parts, averaging and infinite cases. |
| [Finding](#finding) | [Entropy experiment](../../claims/Yin_C_G0926_v9.md#entropy) | Common metric, independent samples and full conditional law. |
| [Finding](#finding) | [Observation](../../claims/Yin_C_G0926_v9.md#observed-sum) | Finite residue and entropy of the original pair per degree. |
| [Finding](#finding) | [Entropy sandwich](../../claims/Yin_C_G0926_v9.md#entropy-bounds) | Both inequalities of (I) at every positive width. |
| [Finding](#finding) | [Fixed-scale gain](../../claims/Yin_C_G0926_v9.md#gain) | Both assertions of (J) and the ordinary sum comparator. |
| [Finding](#finding) | [Proof of (I)](../../claims/Yin_C_G0926_v9.md#entropy-proof) | Fibre law, truncation, Jensen steps, rearrangement and square completion. |
| [Finding](#finding) | [Proof of (J)](../../claims/Yin_C_G0926_v9.md#addition) | Slope averaging, dual covariance, cross entropy, grouping and numerical margins. |
| [Finding](#finding) | [Growing precision](../../claims/Yin_C_G0926_v9.md#precision) | All positive scales and constants in (K). |
| [Finding](#finding) | [Corollary 4.4](../../claims/Yin_C_G0926_v9.md#external) | Source version, proof interface, normalization, dimensions and rescaling for (K). |
| [Finding](#finding) | [Weak stability](../../claims/Yin_C_G0926_v9.md#weak-stability) | Volume in each sublattice span and application to the rescaled lattice. |
| [Finding](#finding) | [Dyadic choice](../../claims/Yin_C_G0926_v9.md#dyadic-window) | Maximal power, endpoints, exponential comparison and error of the upper estimate. |
| [Finding](#finding) | [Sufficient tests](../../claims/Yin_C_G0926_v9.md#test) | Unrestricted reduction, both universal subsequence implications and polynomial threshold. |
| [Finding](#finding) | [Digit obstruction](../../claims/Yin_C_G0926_v9.md#digits) | Orbit bound, entropy, energy cancellation, both widths, discriminant growth and direction of certification. |
| [Finding](#finding) | [Common-ring example](../../claims/Yin_C_G0926_v9.md#common-ring) | Both metrics, fixed identification, primitive graph, projection, theta product, affinity and limitations. |
| [Finding](#finding) | [Odd order](../../claims/Yin_C_G0926_v9.md#torsion) | Generator, inverse automorphism, metric invariance, entropy and lift probability. |
| [Finding](#finding) | [Scope](../../claims/Yin_C_G0926_v9.md#scope) | Actual logical inputs, independent role of (K), comparisons and unresolved lower estimates. |
| [Finding](#finding) | [Determinant comparison](../../claims/Yin_C_G0926_v8.md#statement) | Ambient span and arbitrary covolume for the slope bound only. |
| [Finding](#finding) | [Volume ratio](../../claims/Yin_C_G0926_v8.md#determinant-ratio) | Rank zero, singular support and normalization of the ratio. |
| [Finding](#finding) | [Variational upper bound](../../claims/Yin_C_G0926_v8.md#variational-identity) | Upper direction of (C) used for (B). |
| [Finding](#finding) | [Determinant bound](../../claims/Yin_C_G0926_v8.md#determinant) | Upper estimate (B) on semistable graded lattices. |
| [Finding](#finding) | [Penalized maximum](../../claims/Yin_C_G0926_v8.md#optimization) | Upper direction through support, density, Hessian, integration, penalty limit and rescaling. |
| [Finding](#finding) | [Slope bound](../../claims/Yin_C_G0926_v8.md#slopes) | Both inequalities of (D), multiplicities and conversion to rank twice the degree. |
| [Finding](#finding) | [Projection and averaging](../../claims/Yin_C_G0926_v8.md#graded) | Primitive fibres, semistable quotients, Taylor remainder and variance bound. |
| [Finding](#finding) | [Affinity setting](../../claims/Yin_C_G0926_v8.md#affinity) | Covolume-one lattices and additive identification in the common-ring example. |
| [Finding](#finding) | [Matched cosets](../../claims/Yin_C_G0926_v8.md#matched-cosets) | Congruence graph and product fibres for the changed metric. |
| [Finding](#finding) | [Affinity upper comparison](../../claims/Yin_C_G0926_v8.md#affinity-comparison) | Upper half of (H) without any distinctness assumption. |
| [Finding](#finding) | [Fibre norms](../../claims/Yin_C_G0926_v8.md#fibres) | Upper comparison by summing square roots of product weights. |
| [Finding](#finding) | [Distinct actions](../../claims/Yin_C_G0926_v8.md#affinity-upper) | Failed distinctness hypothesis of (E) only. |
| [Finding](#finding) | [Expansion](../../claims/Yin_C_G0926_v1.md#statement) | Normal automorphisms, slopes and (1)–(2) for the kernel and the order. |
| [Finding](#finding) | [Canonical polygon](../../claims/Yin_C_G0926_v1.md#filtration) | Primitive vertices, semistability, sublattice, quotient and dual volume bounds. |
| [Finding](#finding) | [Simultaneous cuts](../../claims/Yin_C_G0926_v1.md#crossings) | Extreme integral exterior component and the slope range. |
| [Finding](#finding) | [Orbit volume](../../claims/Yin_C_G0926_v1.md#ranks) | Unscaled single-coordinate bound from irreducibility and normality. |
| [Finding](#finding) | [Gaussian comparisons](../../claims/Yin_C_G0926_v5.md#statement) | Mass, trace and covariance inputs only. |
| [Finding](#finding) | [Gaussian notation](../../claims/Yin_C_G0926_v5.md#gaussians) | Weights, lattice translates, scale and normalized covariance. |
| [Finding](#finding) | [Information notation](../../claims/Yin_C_G0926_v5.md#probabilities) | Countable entropy, divergence, natural logs and ordinary real trace. |
| [Finding](#finding) | [Least slope](../../claims/Yin_C_G0926_v5.md#slope) | Definition and both inequalities of (3) at the dual scales. |
| [Finding](#finding) | [Gaussian duality](../../claims/Yin_C_G0926_v5.md#duality) | Periodization, centered maximum, dual Hessians and shifted covariance. |
| [Finding](#finding) | [Mass and trace](../../claims/Yin_C_G0926_v5.md#optimization) | Upper bound at arbitrary covolume and convexity estimate for the trace. |
| [Finding](#finding) | [Cross entropy](../../claims/Yin_C_G0926_v5.md#entropy-proof) | Finite cross entropy on countable supports and product comparison. |
| [Finding](#finding) | [Residue laws](../../claims/Yin_C_G0926_v7.md#statement) | Identification, probabilities and Hellinger affinity for the first example. |
| [Finding](#finding) | [Two orders](../../claims/Yin_C_G0926_v7.md#powers) | Power-basis identification before inclusion only. |
| [Finding](#finding) | [Digit method](../../claims/Yin_C_G0926_v7.md#digits) | Single-digit comparison and variance cancellation at the changed energy coefficient. |
| [Finding](#finding) | [Gaussian transform](../../claims/Yin_C_G0589_v1.md#primitive-reciprocal-singular-model) | One-dimensional integral at the inverse squared width. |
| [Finding](#finding) | [Periodization](../../claims/Yin_C_G0914_v26.md#uniform) | Unfolding over the fundamental cell and covolume factor. |
| [Finding](#finding) | [Power congruence and descent](../../claims/Yin_C_G0911_v1.md#digits) | Equation (3), small unit factor, reciprocal endpoint and all positive powers. |
| [Finding](#finding) | [Coefficient contraction](../../claims/Yin_C_G0904_v244.md#digits) | Integral doubling map, initial digit and iterated gain. |
| [Finding](#finding) | [Norm descent](../../claims/Yin_C_G0231_v1.md#all-positive-power-existence-descent) | Unit, degree, positive total logarithm and termination. |
| [Finding](#finding) | [Exponential tilt](../../claims/Yin_C_G0297_v1.md#disjoint-smoothing-relative-entropy) | Bounded test method only, rechecked for conditional countable laws. |
| [Finding](#finding) | [Discriminant growth](../../claims/Yin_C_G0219_v10.md#bound) | Positive second term for the powered minimum with measure tending to zero. |
| [Finding](#finding) | [Shifted parameter](../../claims/Yin_C_G0219_v10.md#overshoot) | Bounded-parameter exclusion and degree-preserving branch only. |
| [Finding](#finding) | [Prime interval](../../claims/Yin_C_G0219_v9.md#selection) | Effective elementary count at the shifted parameter. |
| [Finding](#finding) | [Many primes](../../claims/Yin_C_G0219_v9.md#determinant) | Selected full-degree primes, numerator, denominator and asymptotic constants. |
| [Finding](#finding) | [One prime](../../claims/Yin_C_G0219_v1.md#finite-prime-discriminant-gap) | Bounded discriminant parameter under preservation of degree. |
| [Finding](#finding) | [Finite determinant](../literature/Mat96/Yin_U001.md#mat96-finite-multiprime-formula) | Nontorsion, divided derivatives and selected distinct primes in (5)–(7). |
| [Finding](#finding) | [Reciprocity](../literature/Smy08/Yin_U002.md#smy08-reciprocal-number) | Threshold and total multiplicative normalization in §5.1, (15). |
| [Finding](#finding) | [Primary Smyth statement](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Strict small-measure endpoint after norm descent. |
| [Finding](#finding) | [Cyclotomic minima](../literature/Bel17/Yin_U001.md#bel17-u001) | Irreducibility and degree for powers of two and arbitrary odd orders. |
| [Finding](#finding) | [Individual objective](../../tasks/Yin_T_G0001_v1.md#contract) | Positive-gap scope and primitive normalization for the two implications only. |
| [Finding](#finding) | [Common objective](../../tasks/Yin_T_G0002_v1.md#contract) | Full integer-polynomial domain and total logarithmic measure for the two implications only. |
