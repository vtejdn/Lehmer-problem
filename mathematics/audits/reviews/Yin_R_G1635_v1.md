---
author: Yin
---

# Shifts of Frobenius, Gaussian laws and conditional entropy

<a id="finding"></a>
## Independent whole-proof finding for G0926 v17

**I recommend acceptance of the full mathematical statement and argument at the stated scope.**
I found no gap in (1)–(8), the six estimates carried over from v9, or the additional implications and comparisons.
For \(F_j=T^jF\) and \(h_j=d^{-1}H(X,Y\mid F_j(\bar X)+\bar Y)\), the graph bounds hold at every integer shift under their respective hypotheses.
The comparison of the individual entropies has its own restrictions on the scale and the expansion.
The lower bound needed to rule out shrinking families remains open.
This finding makes no adoption or Task completion decision.

At 2026-12-13T04:19 UTC I completed this review for Sheng Yin as an independent reviewing agent outside proof development.
I checked the [fixed candidate](../../claims/Yin_C_G0926_v17.md#statement), lines 1–301, SHA-256 `4DED7F3E455235CDCB743EA14D8059D77982DF3979604C2E87D50C2FC45703F5`.
I received the fixed input and review questions without proposer discussion, development dialogue, defense or a prior verdict on v17.
I formed my findings from the mathematical sections, relevant contracts and source evidence before consulting the earlier project reviews of the premises.
The checks below concern the entire identified text and the parts of earlier proofs actually used.
They are mathematical checks without proof-assistant verification.

### Substitution, shifts and admissible lattices

Inversion has no fixed conjugate of the nontorsion unit, so \(d\) is even and at least two.
Full degree makes each powered conjugate list the complete list for its minimum.
The measures \(\nu,2\nu\) are total logarithms and differ, so the two degree-\(d\) irreducibles are coprime over \(\mathbb Q\).
For a monic polynomial with coefficient vector \(c\), squaring its roots gives coefficients \(c_l^2+2H_l(c)\) with integral \(H_l\), by elementary symmetric functions modulo two.
This fixes integral vectors modulo two and takes differences divisible by \(2^u\) to differences divisible by \(2^{u+1}\) for \(u\ge1\).
The initial digit and \(k-1\) further steps give congruence of the minima modulo \(q=2^k\), including \(k=1\).
Thus the first minimum vanishes at \(\beta^2\) modulo \(qO\), and the monic presentation gives the additive substitution with \(FT=T^2F\).
The images of the first \(d/2\) power basis vectors occupy the even positions starting with exponent zero, giving the image bound even with repeated residue roots.

The unit constant term puts \(\beta^{-1}\) in \(O\).
Hence \(FT^b=T^{2b}F\) for every integer \(b\), and postcomposition by \(T^j\) preserves the kernel, image size and intertwining relation.
At zero shift the observation and entropy are exactly those of v9.
For the six estimates let \(A\) be any additive map on this quotient with \(AT=T^2A\) and \(\lvert\operatorname{im}A\rvert\ge q^{d/2}\).
The map \((x,y)\mapsto\bar y-A\bar x\) is onto by varying \(y\), and \(S=T\oplus T^2\) acts on its values by the invertible \(T^2\).
Consequently its kernel is invariant in both directions and has index \(q^d\).
In coordinates \((x/s,y/t)\) the volume is \((q/(st))^d\) and the mean slope is \(m=\frac12\log(q/(st))\).

The finite index and transport of rational structure by scaling preserve the rational module decomposition, even for irrational scales.
The two projections are rational polynomials in \(S\) by coprimality, and the summands are simple.
The only proper nonzero invariant rational spaces are therefore the axes.
Before scaling their intersections have indices \(\lvert\operatorname{im}A\rvert\) and \(q^d\).
With independently chosen normal covolume-one metrics the first scaled axis slope is at least \(m+\frac12\log(t/s)\) and the second is \(m+\frac12\log(qs/t)\).
Both corrections to the mean are nonnegative for \(s\le t\le qs\).
Equality at either endpoint still excludes a proper vertex, whose slope from the origin is strictly below \(m\).

I checked the crossing argument in v1.
Bounded integral wedges determine finitely many saturated sublattices at fixed rank.
Projection and saturation give submodularity of log volume, so minimizing after subtraction of a linear rank term gives nested primitive vertices.
Lifting from the successive quotients gives semistability, and subtracting the kernel ordinate bounds quotient slopes by the last slope.
In the common basis for the source and inverse image flags, each crossing counts one slope jump in the sum of positive increases of permutation positions.
Choosing all positive positions in one exterior power uniquely maximizes the increase.
Block upper triangular changes cannot increase weight, so only their diagonal blocks act on that component.
Its rank-one tensor has decomposable factors and a nonzero integral scalar after taking primitive generators in integral lifts.
Passing to orthogonal lifts preserves the component.
The semistable primal and dual wedge bounds then give the exponential of the sum of increases as a lower bound for its norm.
Here each proper cut has positive crossing rank, and normality gives \(E(S)=\nu+2\nu=M\).
Thus the slope range is at most \(M\), including the single-segment case.
Reflection in the second coordinate is isometric, so at unit scales \(\lambda(\Gamma_j)\ge\frac12\log q-M\).

### Gaussian inputs and the six estimates

Unfolding the periodization gives Fourier coefficients \(s^n e^{-\pi s^2\|w\|^2}/\operatorname{vol}L\) on \(L^*\).
The one-dimensional transform with parameter \(s^{-2}\) gives the scale, and Gaussian decay dominates the differentiated series locally.
Positivity gives the centered maximum and the zero-frequency lower bound.
The log Hessian at zero yields \(C(L)+C(L^*)=I\) on the span, with \(C=2\pi\operatorname{Cov}\) at scale one.

I checked the mass estimates used from v5 and v8 at arbitrary covolume.
For a matrix parameter, the supremum formula for its inverse quadratic form, infinite off the image, gives upper semicontinuity of the weights even at rank loss.
Bounded trace supplies Gaussian domination.
The log mass grows at most logarithmically in the trace at infinity by duality.
The v5 quotient tends to zero also at trace zero by the shortest nonzero length, while the v8 penalty gives attainment allowing zero.
At a nonzero maximizer \(W\) vary on its image \(E\) in both directions.
Writing \(\Sigma\) for the covariance there, \(D=2\pi W_E^{-1}\Sigma W_E^{-1}\) equals \(2\Phi I_E\) in v5 and \((I_E+W_E)^{-1}+2\varepsilon I_E\) in v8.
Thus \(B=L\cap E\) spans \(E\).
The sum and difference bijection modulo twice the lattice and Cauchy–Schwarz give the shifted covariance lower bound by a log Hessian at equality, also after changing coordinates by \(W_E^{-1/2}\).
The density obtained by dividing the Gaussian by its periodization and by \(\operatorname{vol}(B)\) integrates to one, is even and has negative log Hessian at least \(2\pi D\).
Integration from its value at zero gives
\[
  \operatorname{vol}(B)\rho_W(L)\le\det(D)^{-1/2}.
\]
It follows in v5 that \(\Phi\le e^{-2\lambda(L)}/2\), giving the scalar mass bound by testing \(W=r^2 I\).
Convexity of \(\log\Theta_1(\sqrt t L)\) bounds minus twice its derivative at one by four times its value at \(1/2\), giving the trace bound in (3).
In v8 the determinant factor is at most \(\det(I+W)^{1/2}\).
The zero maximizer is covered by the rank-zero volume, and removing the penalty at each fixed test matrix and rescaling gives (B).
Bounding each projected fibre by its centered mass then gives the product over the semistable quotients.
The function \(\frac12\log(1+r^2e^{-2x})\) has second derivative at most \(1/2\), and the variance of the repeated slopes is at most \(M^2/4\) by comparison to their midrange.
This gives the error \(M^2/16\) per rank in (D).

**(F), (A) and (G).**
The expectation in (4) is the scale-one mass of the scaled graph translated by \((0,-c/t)\), divided by \(\Theta_s(O)\) in the source metric.
Remove the translation for an upper bound and apply (D) in rank \(2d\) with \(e^{-2m}=st/q\).
Dividing by at least \(s^d\) gives \((1/s+t/q)^d e^{dM^2/8}\) for every center.
For \(q=1024,\ s=16,\ 0<\mu\le1/30720\), one has \(\nu\le1/60\) and \(M\le1/20\).
The admissible \(t=160\) gives base \(7/32\), and a lift within \(64\sqrt d\) contributes at least \(e^{-4\pi d/25}\).
The sum of the four odd terms through degree seven in the expansion of \(2\operatorname{arctanh}(25/39)\) exceeds \(1.51\).
Thus \(\log(32/7)-4\pi/25-1/3200>1\) even using \(\pi<22/7\), giving strict (A).

For (G), the minimum exists by discreteness and is continuous in the center for each residue.
At each fixed \(c\), the negative squared distance times \(\pi/t^2\) is a bounded tilt with exponential dominated by the translated mass.
Comparison with the normalized tilted Gaussian gives the conditional divergence inequality.
Averaging \(D(P_{Z\mid C}\Vert G_s)\) gives \(I(Z;C)+D(P\Vert G_s)\) by splitting the logarithm on the joint support.
Each integrated negative part is at most \(1/e\) by \(u\log(1/u)\le1/e\) and marginalization.
Infinite left sides are harmless.
Otherwise the actual lift error dominates the minimum and permits averaging with (4), yielding the stated cost for arbitrary dependence of input, center and lift.

**(I), (J) and (K).**
With the common metric the original pair has a centered product Gaussian law of finite entropy.
Each observed sum has a coset of the reflected graph as fibre.
For the lower bound in (I) the negative log conditional mass is the logarithm of the sum of atom ratios over graph differences.
Finite sums including zero give nonnegative convex logarithms of at most linear growth in the sampled pair.
Jensen at mean zero and increasing exhaustion give \(\log\Theta_s(\Gamma_j)\).
For the upper bound apply Jensen within each fibre to the reciprocal square root of the conditional mass, then average the squares of the resulting square-root sums inside a logarithm.
The fibre weights cancel the conditional denominators.
Ordered pairs in a fibre differ by \(v\in\Gamma_j\), and completing the square leaves \(e^{-\pi\|v\|^2/(4s^2)}\) times a translated-to-centered mass ratio at shift \(v/2\), at most one.
The nonnegative sums converge, giving \(\log\Theta_{2s}(\Gamma_j)\).

At the fixed parameters (D) now gives \(h_j\le\log(1+4s^2/q)+M^2/8\le\log 2+1/3200<0.694\).
On \(O\) the last slope is at most \(\nu\) by irreducibility and mean zero.
Each primitive sublattice of \(O^*\) is dual to the quotient of \(O\) by its annihilator.
The quotient slope bound and saturation therefore give \(\lambda(O^*)\ge-\nu\).
Consequently \(\operatorname{tr}C(sO^*)\le4de^{2\nu}/s^2\), giving \(H(X)/d\ge\log s+1/2-2e^{2\nu}/s^2\) by covariance duality.
Independence gives \(\mathbb E\|X+Y\|^2\le ds^2/\pi\).
Grouping into residues and comparing the sum with the Gaussian of width \(\sqrt2s\) bounds its residue entropy per degree by \(\log(\sqrt2s)+1/2+e^{2\nu}/(4s^2)\).
Since \(H(U_j)=2H(X)-d h_j\), the gain per degree is at least
\[
 \tfrac52\log 2+\tfrac12-\frac{17e^{2\nu}}{1024}-\frac1{3200}>2.2 .
\]
The three odd terms through degree five of \(2\operatorname{arctanh}(1/3)\) and a geometric tail give \(0.69<\log2<0.6932\).
Using \(e^{2\nu}\le30/29\) and the lower decimal bound still leaves margin \(2789/371200\).

For (K), every rank-\(l\) sublattice of \(\Gamma_j\) has volume at least \((\sqrt q\,e^{-M})^l\) in its span.
Thus \(e^M\Gamma_j/\sqrt q\) is full-rank weakly stable in dimension \(2d\ge4\).
I checked and accept [Letwin, Reis and Rothvoss, arXiv:2610.29238v2, pp. 1–2 and Corollary 4.4 (4.6), pp. 19–20](https://arxiv.org/pdf/2610.29238v2#page=19) at this use.
The heat sum at time \(1/(4\pi r^2)\) has weights \(e^{-\pi\|v\|^2/r^2}\), and the comparison with frequency \(2\pi/e\) gives \((1-e^{-1/(2er^2)})^{-2d}\).
At \(r=2s e^M/\sqrt q\) the left mass is exactly \(\Theta_{2s}(\Gamma_j)\).
Taking logs and dividing by \(d\) proves (1) for every \(s>0\).
I checked the statement, hypotheses and spectral-to-Gaussian passage, without a new full proof audit of Theorem 1.1 or Milman's comparison.
This step uses (I) and the least slope independently of (D).

### Mass variation and likelihood ratios

For (5), \(V=I\oplus T^{j-i}\) bijects \(\Gamma_i\) with \(\Gamma_j\).
On \(J=\Gamma_i/t\) use \(H=\log|V|\).
The derivative of the log mass along \(e^{uH}J\) at width one is \(-\operatorname{tr}(HC(e^{uH}J))\).
The orthogonal polar factor preserves the terminal mass.
On \(0\le u\le1\) the singular values are bounded above and away from zero, giving summable Gaussian domination for each \(t>0\).
Thus the differentiation of v6 applies on the orthogonal sum without requiring \(VJ=J\).
Normality and unimodularity give \(\operatorname{tr}H_+=\operatorname{tr}H_-=\lvert j-i\rvert\nu\).
Since \(0\preceq C\preceq I\), the two traces against \(C\) lie in \([0,\lvert j-i\rvert\nu]\), so their difference has absolute value at most \(\lvert j-i\rvert\nu\).
The two widths in (I) prevent a same-width mass comparison alone from proving (2).

For (6) take any lattice automorphism \(V\), without normality.
Its singular values have product one and those of the inverse are the reciprocals, giving equal expansion \(\Delta\) in both directions.
Bijectivity cancels the normalizers and the likelihood ratio at \(x\) uses \(\|x\|^2-\|V^{-1}x\|^2\) with the positive sign in v17.
The positive part \(B\) of this quadratic form has eigenvalues \((1-\sigma_l^{-2})_+\) and trace at most \(2\Delta\), since \(1-e^{-2u}\le2u\) for \(u\ge0\).
Therefore \(I/2\preceq A=I-pB\preceq I\) even at \(4p\Delta=1\).
Discarding the negative part gives an upper bound for the \(p\)-th moment.
The lattice \(A^{1/2}L\) has dual \(A^{-1/2}L^*\) and covolume \(\sqrt{\det A}\operatorname{vol}(L)\).
The common scale and original covolume cancel in the ratio of the two duality formulas.
Since \(A^{-1}\succeq I\), the dual sum ratio is at most one.
Hence the log moment is at most \(-\frac12\log\det A\le p\operatorname{tr} B\le2p\Delta\) by the scalar log bound on \([0,1/2]\).
Taking the \(p\)-th root gives (6) for all stated scales and finite orders, including \(p=1\).
At rank zero or \(\Delta=0\) the law is unchanged.

Adjoining an unchanged independent variable preserves the ratio, and a common observation replaces it by its conditional mean under the reference law.
Jensen contracts the \(L^p\) norm.
For attribution I checked [van Erven and Harremoës, arXiv:1206.2459v2, Proposition 1 and Theorem 1, pp. 4–5](https://arxiv.org/pdf/1206.2459v2#page=4).
For \(1<p<\infty\) the Rényi divergence is \(p/(p-1)\) times the log norm of the density, and the sub-\(\sigma\)-algebra is generated by the observation.
The direct conditional-mean calculation suffices here.

### Conditional information and pointwise transfer

For (7) keep the function \(U\) fixed under both laws and use any normalization \(d>0\).
On each fibre of positive \(P'\)-mass the conditional law under \(P'\) is absolutely continuous with respect to the one under \(P\).
For \(p>2\) the average reference cross entropy divided by \(d\) is \(\mathbb E_P R I_P\), finite by Hölder since \(p/(p-1)<2\).
Each such fibre therefore has finite cross entropy, and summing the countable information inequality there bounds \(h(P')\) by that average.
For \(r=p/(p-1)\), Hölder on the powers of \(I_P\) gives
\[
 \|I_P\|_r\le\|I_P\|_1^{1-2/p}\|I_P\|_2^{2/p},
 \qquad 1/r=(1-2/p)+(2/p)/2 .
\]
This gives (7) even when \(h(P)=0\), since then \(I_P=0\) almost surely for both laws.

For the product Gaussian \(d\) is now the degree.
The conditional atom equals its original mass divided by its fibre probability, so \(0\le I_P\le-d^{-1}\log P(Z)\).
Thus \(\mathbb E e^{dI_P/2}\le\sum_z\sqrt{P(z)}=\Theta_{\sqrt2s}(O)^2/\Theta_s(O)\).
The dual slope argument above gives \(\log\Theta_r(O)\le d\log r+de^{2\nu}/(2r^2)\) for every \(r>0\).
Using \(r=\sqrt2s\) twice and \(\Theta_s(O)\ge s^d\) yields the exponent \(db\) with \(b=\log(2s)+e^{2\nu}/(2s^2)\).
For \(s\ge1\), \(b>0\).
The tail above \(2b+t\) is bounded by \(e^{-dt/2}\), so integration against \(2t\,dt\) on the positive half-line gives \(8/d^2\) as an upper bound for the second moment of the excess.
The triangle inequality gives \(\|I_P\|_2\le2b+\sqrt8/d\le K_s\) uniformly over the observations.

The output permutation \(T^{i-j}\) turns \(U_j\) into \(F_i(\bar X)+\overline{T^{i-j}Y}\).
Relabeling the full second sample by the same bijection preserves the conditional atom probabilities under the transported joint law.
Thus for the fixed observation at \(i\), \(h(P')=h_j\) and \(h(P)=h_i\).
Only the law of \(Y\) changes, with expansion \(\delta=\lvert i-j\rvert\nu\) for either direction.
For \(s\ge1\) and finite \(p>2\) with \(4p\delta\le1\), (6)–(7) therefore give \(h_j\le e^{2\delta}h_i^{1-2/p}K_s^{2/p}\) and the same inequality with \(i,j\) exchanged.
Every fibre has positive-mass translates by \(qO\) in the second coordinate, giving \(0<h_i\le K_s\).
If the transporting power is isometric, equality of entropies follows directly without irreducibility.

For neighbors and \(0<\nu\le1/16\), \(p=1/(4\nu)\ge4\) is admissible.
The logarithmic inequality is \(D_{i+1}\ge(1-8\nu)D_i-2\nu\).
Adding \(1/4\) absorbs the constant, and \(1-8\nu\ge e^{-16\nu}>0\) even at the endpoint.
Swapping the neighbors gives the reciprocal upper factor.
Iteration proves (3) for arbitrary integer indices without imposing the one-step restriction on their total separation.

### Metric changes and the dyadic window

The map \(T^j\) is a unimodular isometry from \(g\) to \(g_j=g\circ T^{-j}\) commuting with \(T\), so normality and covolume one persist.
Transport both samples and apply \(T^{-j}\) to the zero-shift output.
The identity \(T^{-j}FT^j=T^jF\) gives \(h_0(g_j)=h_j(g)\).
For lifts the same inverse bijects the residue conditions and carries the center \(T^jc\) back to \(c\), preserving the distance for every candidate lift.
This proves equality of the attainable probability sets with free common metric and center, since shift zero is included.
The center generally moves in this argument.
In v16 (15) the same two positive embedding weights are used on \(\beta^j(a+b\beta)\) for every \(j\).
Indeed the trace \(T_q\) starts at \(T_8=2207\) and the recursion \(T_{2q}=T_q^2-2\) preserves \(T_q>2q+1\).
Thus \(\sqrt{T_q^2-4}>2q\), allowing positive weights of sum \(1/q\) and product \(1/(T_q^2-4)\).
The Gram determinant is their product times \((\beta-\beta^{-1})^2\), hence one, and the change from zero to one is exactly this pullback.
There \(q\ge8\) and \(\nu=(q/2)\log((7+\sqrt{45})/2)>1/16\).
Only the metric formula enters this comparison.

Maximality gives \(q\le\mu^{-1/2}<2q\), hence \(1/(8q)<\nu\le1/(2q)\) and \(2M\le3/q\).
At \(s=q^{1/4}\), \(K_s>1\) and \(K_s=O(1+\log q)\).
For any input-dependent starting index \(i\), eventually
\[
  D_j+1/4\le e^{8C}(D_i+1/4)\qquad(\lvert j-i\rvert\le Cq)
\]
for fixed \(C\), with the same metric throughout each input.
Since \((-\log h_i)_+\le D_i\le\log K_s+(-\log h_i)_+\) and \(\log K_s=o(\sqrt q)\), the lower bound \(h_i\ge e^{-o(\sqrt q)}\) with nonnegative exponent cost is equivalent to \(D_i=o(\sqrt q)\).
Likewise \(h_i\ge q^{-C'}\) eventually for some fixed \(C'>0\) is equivalent to \(D_i=O(\log q)\).
This proves uniform transfer, allowing the polynomial exponent to change.
For \(\lvert j\rvert\le q/8\) one has \(16\lvert j\rvert\nu\le1\), so (2) at \(i=0,p=4\) gives \(h_0\ge e^{-4\lvert j\rvert\nu}h_j^2/K_s\).

Put \(x=\sqrt q/(8e)\).
The inner exponential in (1) is at most \(w=\exp(-x+3x/q)\) since \(e^{-2M}\ge1-3/q\).
Eventually \(-2\log(1-w)\le2w/(1-w)\le4e^{-x}\), since \(e^{3x/q}/(1-w)\to1\).
This bounds every \(h_j\) and every average \(\sum_j w_jh_j\) with probability weights, including countably many shifts of unrestricted size.
The assertion concerns an average of conditional entropies and makes no claim about concealing the index in a mixed experiment.

If the full positive gap fails, remove zero roots and factor the integer polynomials with positive total logarithmic measures tending to zero, retaining content and multiplicities.
Below multiplicative measure two the content and absolute leading and nonzero constant coefficients of the primitive factors are one.
Some factor gives a nontorsion unit of positive total logarithm no larger than the original.
When a power lowers degree, take the norm to the field of that power.
Over each embedding of the power field all extensions give the same modulus on the unit.
Thus the norm is a unit of smaller degree whose total logarithm is the old one divided by the degree of the power field over the field generated by the norm.
Positivity survives and descent terminates at full degree for every positive power.
I accept [Smyth's theorem, printed p. 169](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) at the recorded primary statement and applicability depth, also checking [Smy08, §5.1 (15)](../literature/Smy08/Yin_U002.md#smy08-reciprocal-number).
Eventually the descended unit has multiplicative measure below the real root greater than one of \(z^3-z-1\), so it is reciprocal.
No preservation of reciprocity by the norm step is needed.

On a subsequence of every such shrinking family, the proposed average or even one favorable shift per input would eventually give at least \(e^{-x/2}>4e^{-x}\).
This would exclude the full failure sequence, using (1) alone.
Neither the comparison nor the upper bound provides such a subsequence.

### Events and two-order affinities

For \(1<p<\infty\) under \(4p\Delta\le1\), Hölder against an indicator gives the event exponent \(1-1/p\) and factor \(e^{2\Delta}\).
Applying the inverse estimate to the inverse image of the event interchanges the probabilities.
For \(j=i+2b\), \(F_j=F_iT^b\) even for negative \(b\).
Apply this argument to the source with \(\Delta=\lvert b\rvert\nu\), keeping the output metric, center and radius fixed, including radius zero or a null event.
This source change compares shifts of the same parity.
The direct bound (4) has no parity restriction under its metric and scale assumptions.

For (8) use weights \(w_x=\sqrt{P(x)Q(x)}\) and set the density to zero off the support of \(Q\).
Hölder gives
\[
 \sum_x w_x\sqrt{R(x)}
 \le \Big(\sum_x w_x\Big)^{1-1/p}
      \Big(\sum_x w_x R(x)^{p/2}\Big)^{1/p}.
\]
Cauchy–Schwarz bounds the second factor by \((\mathbb E_Q R^p)^{1/(2p)}\le e^\Delta\), including disjoint supports.
This requires only the stated norm bound.

In v7 the identification \(A\) is additive and bijective on the quotients.
Since \(A_j=T_2^jA=AT_1^j\), simultaneous relabeling by \(T_2^{i-j}\) gives \((A_i)_*P_1\) against \((T_2^{i-j})_*P_2\).
Alternatively \((A_j)_*P_1=(A_i)_*(T_1^{j-i})_*P_1\).
Reduction commutes with the powers and contracts the density norm, so (6) and (8) give both comparison directions with either permitted \(\Delta=\lvert j-i\rvert m_l\), \(l=1,2\).
Here \(p\) denotes the real moment order independently of the prime in the modulus.

Every residue has positive mass.
Writing \(b_i=-d^{-1}\log B_i\), the common zero residue and the individual dual bounds give for every \(s>0\)
\[
 0\le b_i\le L_s=\log s+(e^{2m_1}+e^{2m_2})/(4s^2).
\]
Indeed each zero coset contains the origin and \(A_i(0)=0\).
For \(0<\Delta<1/4\), \(p=1/(4\Delta)>1\) gives \(b_j\ge(1-4\Delta)b_i-\Delta/d\).
Interchanging the indices yields \(\lvert b_j-b_i\rvert\le\Delta/d+4\Delta L_s\).
At zero expansion the relevant Gaussian is invariant.
This proves the claimed convergence uniformly in degree for fixed scale and bounded measures.

Finally every \(A_j\) is still an intertwining identification.
The distinct irreducibles in v7 give just the two invariant axes with intersections \(qL_l\), and hence slope range at most \(m_1+m_2\).
On each matched product of cosets, the sum of weights at width \(\sqrt2s\) dominates their Euclidean norm, giving the upper half of v8 (H).
Applying (D) to the graph and using both normalizers gives \(B_j^{1/d}\le(1+2s^2/q)e^{(m_1+m_2)^2/8}/s\) for every shift.
This use of (E) requires the distinct actions and an identification.
The comparisons of laws do not require distinct actions, and (E) is never applied to a possibly singular one-order substitution.

### Sources and limits of reuse

After the direct mathematical checks I compared [R1491](Yin_R_G1491_v1.md#finding) with its [Grayson correction](Yin_R_G1491_v1.md#source-recheck), [R1584](Yin_R_G1584_v1.md#finding), [R1586](Yin_R_G1586_v1.md#finding), [R1587](Yin_R_G1587_v1.md#finding), [R1605](Yin_R_G1605_v1.md#finding), [R1606](Yin_R_G1606_v1.md#finding) and [R1126](Yin_R_G1126_v1.md#finding) at the interfaces above.
The reviewed prefixes for v6–v8 match their recorded digests.
The current v5 and v9 prefixes differ from the earlier submitted digests, so my conclusions on their used passages rest on the present arguments inspected directly.
The [coefficient check](Yin_R_G0562_v1967.md#finding) and the [norm self-review](Yin_R_G0515_v1.md#current-arithmetic-norm-finding) agree with the arithmetic checks above.

I reused the recorded source checks for Grayson §1, including [Lemma 1.15](../literature/Gra84/Yin_U001.md#finite-fibres), Taylor Theorem 5.2 on flags, RS17 Theorem 2.1 and Corollary 3.2 on Gaussian shifts, and LRR26 Lemmas 3.2–3.4 and the density construction in Theorem 1.1.
The local optimization arguments justify general covolume independently of the covolume restriction in LRR26 Lemma 3.4.
For the information inequalities I used the local proofs and the attributions in R1584 to Wu §4 and in R1606 to Polyanskiy and Wu, Chapter 3, Theorems 3.3 and 3.5.
I found no unresolved source or applicability issue at these uses.
I did not re-audit the complete external works, including Smyth's original proof.
The strategy, the v5 total variation bound and the other examples of v16 supply no logical premise.
This review makes no novelty claim and covers no later mathematical revision.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Full statement](../../claims/Yin_C_G0926_v17.md#statement) | Entire fixed text, hypotheses, all integer shifts, metric and scale conventions, six v9 bounds, (1)–(8), applications and limits. |
| [Finding](#finding) | [Graph arguments](../../claims/Yin_C_G0926_v17.md#direct) | All additive maps satisfying both conditions, scaled and reflected lattices, (A), (F), (G), (I), (J), (K), constants and the separate family comparison (5). |
| [Finding](#finding) | [Gaussian densities](../../claims/Yin_C_G0926_v17.md#density) | All lattice automorphisms, all stated scales and orders, positive part, duality, determinant, observations and independent extension in (6). |
| [Finding](#finding) | [Information](../../claims/Yin_C_G0926_v17.md#observation) | Full countable-law inequality (7) for a fixed function and arbitrary positive normalization, including zero entropy, and both Gaussian moment estimates. |
| [Finding](#finding) | [Entropy transfer](../../claims/Yin_C_G0926_v17.md#transfer) | Bijections, (2) in both directions, positivity, (3) at all distances, isometries, common metrics, centers and the quadratic comparison. |
| [Finding](#finding) | [Shrinking inputs](../../claims/Yin_C_G0926_v17.md#window) | Maximal dyadic choice, uniform transfer, polynomial and subexponential thresholds, explicit pointwise estimate, arbitrary probability averages and conditional implication. |
| [Finding](#finding) | [Events and affinity](../../claims/Yin_C_G0926_v17.md#affinity) | Event comparisons, parity, (8), both order choices, logarithmic modulus, zero expansion, uniformity and (E) for every shift. |
| [Finding](#finding) | [One order](../../claims/Yin_C_G0926_v9.md#statement) | Exact powered-unit setting, total measure, independent and common metric regimes and scope of the six estimates. |
| [Finding](#finding) | [Minima](../../claims/Yin_C_G0926_v9.md#frobenius) | Distinct simple rational actions, powered measures and even degree. |
| [Finding](#finding) | [Residue map](../../claims/Yin_C_G0926_v9.md#substitution) | Full dyadic precision, free half-rank submodule in the image, intertwining and possible singularity. |
| [Finding](#finding) | [Lifts](../../claims/Yin_C_G0926_v9.md#lifts) | Source and output spaces, normal metrics and scale. |
| [Finding](#finding) | [Lift distance](../../claims/Yin_C_G0926_v9.md#lift-distance) | Full inverse images, minimization, real centers and transport. |
| [Finding](#finding) | [Conditioning](../../claims/Yin_C_G0926_v9.md#information) | Conditional entropy in nats, mutual information and dependent Euclidean centers. |
| [Finding](#finding) | [Ball test](../../claims/Yin_C_G0926_v9.md#ball) | Strict probability threshold (A) at the specified radius and parameters. |
| [Finding](#finding) | [Translated mass](../../claims/Yin_C_G0926_v9.md#coset-mass) | All centers and both scale endpoints in (F). |
| [Finding](#finding) | [Prediction](../../claims/Yin_C_G0926_v9.md#prediction) | Full arbitrary-law, center and lift scope of (G). |
| [Finding](#finding) | [Scaled axes](../../claims/Yin_C_G0926_v9.md#scaled-lattice) | Rational structure, invariance, volumes, crossing ranks and reflection. |
| [Finding](#finding) | [Mass and ball proofs](../../claims/Yin_C_G0926_v9.md#ball-proof) | Gaussian normalization, shift and strict numerical margin. |
| [Finding](#finding) | [Prediction proof](../../claims/Yin_C_G0926_v9.md#prediction-proof) | Bounded tilt, chain identity and extended values. |
| [Finding](#finding) | [Observation](../../claims/Yin_C_G0926_v9.md#observed-sum) | Original pair and common metric at zero shift. |
| [Finding](#finding) | [Entropy bounds](../../claims/Yin_C_G0926_v9.md#entropy-bounds) | Both widths in (I) at every positive scale. |
| [Finding](#finding) | [Gain](../../claims/Yin_C_G0926_v9.md#gain) | Both fixed-parameter inequalities in (J). |
| [Finding](#finding) | [Fibre argument](../../claims/Yin_C_G0926_v9.md#entropy-proof) | Both Jensen arguments, convergence and square completion. |
| [Finding](#finding) | [Ordinary sum](../../claims/Yin_C_G0926_v9.md#addition) | Input entropy, grouped sum, dual covariance and fixed numerical margins. |
| [Finding](#finding) | [All scales](../../claims/Yin_C_G0926_v9.md#precision) | Statement and rescaling of (K). |
| [Finding](#finding) | [External estimate](../../claims/Yin_C_G0926_v9.md#external) | LRR26 v2 Corollary 4.4 (4.6), weak stability, normalization and inspection depth. |
| [Finding](#finding) | [Dyadic estimate](../../claims/Yin_C_G0926_v9.md#dyadic-window) | Endpoint inequalities and uniform exponential upper bound. |
| [Finding](#finding) | [Gap implication](../../claims/Yin_C_G0926_v9.md#test) | Second sufficient test, failure sequence reduction and subsequence quantifiers only. |
| [Finding](#finding) | [Expansion](../../claims/Yin_C_G0926_v1.md#statement) | Covolume slopes, singular expansion, normality and (1)–(2). |
| [Finding](#finding) | [Filtration](../../claims/Yin_C_G0926_v1.md#filtration) | Primitive vertices, semistable quotients and dual volume bounds. |
| [Finding](#finding) | [Crossings](../../claims/Yin_C_G0926_v1.md#crossings) | Simultaneous cut argument and its use for the scaled graphs and individual lattices. |
| [Finding](#finding) | [Gaussian conventions](../../claims/Yin_C_G0926_v5.md#gaussians) | Scales, translated masses, normalization, covariance and rank zero. |
| [Finding](#finding) | [Probability conventions](../../claims/Yin_C_G0926_v5.md#probabilities) | Countable laws, nats and divergences. |
| [Finding](#finding) | [Total variation](../../claims/Yin_C_G0926_v5.md#variation) | Comparison of scope only, with no deduction of (6) from total variation. |
| [Finding](#finding) | [Duality](../../claims/Yin_C_G0926_v5.md#duality) | Periodization, centered maximum, matrix changes, covariance identity and shifted comparison. |
| [Finding](#finding) | [Least slope](../../claims/Yin_C_G0926_v5.md#slope) | Both bounds in (3) at the indicated dual scales. |
| [Finding](#finding) | [Mass proof](../../claims/Yin_C_G0926_v5.md#optimization) | Attainment, variations on the image, density, integration and trace estimate. |
| [Finding](#finding) | [Cross entropy](../../claims/Yin_C_G0926_v5.md#entropy-proof) | Countable comparison on positive conditional supports and for ordinary addition. |
| [Finding](#finding) | [Mass derivative](../../claims/Yin_C_G0926_v6.md#variation) | Equation (5) and extension of the differentiation to a scaled sublattice in the orthogonal sum. |
| [Finding](#finding) | [Two orders](../../claims/Yin_C_G0926_v7.md#statement) | Normal actions, identification, residue measures, positive affinity and normalization. |
| [Finding](#finding) | [Zero residue](../../claims/Yin_C_G0926_v7.md#sharpness) | Individual dual mass estimates and common zero-residue lower bound at every scale. |
| [Finding](#finding) | [Slope estimate](../../claims/Yin_C_G0926_v8.md#slopes) | Both parts of (D), rank normalization and error term. |
| [Finding](#finding) | [Determinant proof](../../claims/Yin_C_G0926_v8.md#optimization) | Upper bound, penalized variation, support and scaling for (B). |
| [Finding](#finding) | [Graded pieces](../../claims/Yin_C_G0926_v8.md#graded) | Projected translates, semistable factors and Taylor remainder. |
| [Finding](#finding) | [Affinity bound](../../claims/Yin_C_G0926_v8.md#affinity-upper) | All hypotheses and constants of (E) for the shifted identifications. |
| [Finding](#finding) | [Matched cosets](../../claims/Yin_C_G0926_v8.md#fibres) | Upper half of (H) only. |
| [Finding](#finding) | [Graph of an identification](../../claims/Yin_C_G0926_v8.md#gluing) | Invariant axes and deduction of (E) from (D) and the upper mass comparison. |
| [Finding](#finding) | [Quadratic comparison](../../claims/Yin_C_G0926_v16.md#quadratic) | Metric (15), its pullback by the inverse unit and the size of the powered measure only. |
| [Finding](#finding) | [Powering and reduction](../../claims/Yin_C_G0911_v1.md#digits) | Congruence (3), factor selection and passage to reciprocal endpoints only. |
| [Finding](#finding) | [Coefficient arithmetic](../../claims/Yin_C_G0904_v244.md#digits) | Contraction under squaring and iteration with arbitrary residue multiplicities. |
| [Finding](#finding) | [Norm descent](../../claims/Yin_C_G0231_v1.md#all-positive-power-existence-descent) | Smaller degree, positive total logarithm, units and termination in existence scope. |
| [Finding](#finding) | [Survey convention](../literature/Smy08/Yin_U002.md#smy08-reciprocal-number) | Smyth's nonreciprocal bound and normalization. |
| [Finding](#finding) | [Primary statement](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Strict multiplicative threshold and applicability to the descended unit. |
| [Finding](#finding) | [Gaussian transform](../../claims/Yin_C_G0589_v1.md#primitive-reciprocal-singular-model) | One-dimensional integral with parameter equal to the inverse squared width only. |
| [Finding](#finding) | [Periodization](../../claims/Yin_C_G0914_v26.md#uniform) | Unfolding the Fourier coefficient and covolume factor only. |
| [Finding](#finding) | [Tilt](../../claims/Yin_C_G0297_v1.md#disjoint-smoothing-relative-entropy) | Bounded exponential comparison method only. |
| [Finding](#finding) | [Common contract](../../tasks/Yin_T_G0002_v1.md#contract) | Total logarithmic measure, full polynomial domain and direction of the sufficient implication only. |
| [Finding](#finding) | [Individual contract](../../tasks/Yin_T_G0001_v1.md#contract) | Comparison with the unrestricted classical objective only. |
