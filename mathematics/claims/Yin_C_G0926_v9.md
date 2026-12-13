---
author: Yin
---

# Gaussian images and conditional entropy for Frobenius on one powered order

<a id="statement"></a>
## The experiment on a single order

Consider a reciprocal nontorsion algebraic unit \(\alpha\) of degree \(d\) such that \(\deg(\alpha^b)=d\) for every integer \(b\ge1\).
Let \(\mu=m(\alpha)>0\) be its [total logarithmic Mahler measure](../tasks/Yin_T_G0002_v1.md#contract).
For each integer \(j\ge0\) put
\[
   a=2^j,\quad q=2a,\quad \beta=\alpha^a,\quad O=\mathbb Z[\beta],
   \qquad \nu=a\mu,\quad M=3\nu.
\]
The experiment applies the substitution \(\beta\mapsto\beta^2\) to a Gaussian sample modulo \(qO\).
The substitution can be singular modulo two.
Nevertheless, at \(q=1024,\ s=16\) and \(0<\mu\le1/30720\), any prescribed ball of radius \(64\sqrt d\) contains a lift of the image with probability less than \(e^{-d}\) under the [metric conventions below](#lifts).
With a common metric, adding a second independent sample to that image gives an entropy gain over ordinary addition of more than \(2.2d\) nats.
At growing \(q\) the [conditional entropy estimate](#precision) gives a separate test for the unrestricted gap.

These are unconditional bounds under the stated input hypotheses, with the [external Gaussian estimate](#external) used for (K).
The [determinant and slope estimates of C926 v8](Yin_C_G0926_v8.md#slopes) enter the fixed-precision argument.
The [sufficient lower bounds](#test) remain unresolved.

<a id="frobenius"></a>
## Frobenius and its image

Write \(Q,R\) for the respective monic minima of \(\beta,\beta^2\) and \(T\) for multiplication by \(\beta\) on \(O\).
The full conjugate lists give these minima by degree preservation, so \(m(Q)=\nu,\ m(R)=2\nu\).
In particular \(Q,R\) are distinct irreducible polynomials of degree \(d\).
Reciprocity pairs the conjugates of \(\alpha\) by inversion without a fixed point, since neither \(1\) nor \(-1\) is a conjugate.
Thus \(d\) is even.

<a id="substitution"></a>
**Definition.**
Using a bar for reduction in \(O/qO\), define
\[
        F:O/qO\longrightarrow O/qO,\qquad
        F(\overline{f(\beta)})=\overline{f(\beta^2)}
                    \quad(f\in\mathbb Z[z]).
\]
Here Frobenius means this substitution, which reduces modulo two to squaring.
At higher precision the definition uses polynomial substitution on the generator.

Indeed [C911 v1, (3)](Yin_C_G0911_v1.md#digits) gives \(Q\equiv R\bmod q\), whence \(Q(\beta^2)\in qO\).
The presentation \(O/qO=(\mathbb Z/q\mathbb Z)[z]/(Q)\) makes \(F\) a well-defined ring endomorphism with \(FT=T^2F\) on the quotient.
It is the [power-basis isomorphism of C926 v7](Yin_C_G0926_v7.md#powers) followed by the map on quotients induced by \(\mathbb Z[\beta^2]\subseteq O\).
The latter map may have a kernel.
The image of \(F\) contains the free submodule with basis
\[
                      1,\bar\beta^2,\ldots,\bar\beta^{d-2}
\]
because these are images of the first \(d/2\) powers starting with \(1\), and they belong to the power basis modulo \(q\).
In particular \(|\operatorname{im} F|\ge q^{d/2}\), including when the reduction of \(Q\) has repeated roots.

For example, take \(\alpha=2+\sqrt3\), whose conjugate is \(2-\sqrt3=\alpha^{-1}\).
The two positive real conjugates have distinct \(b\)-th powers for every \(b\ge1\), so all these powers have degree two.
The trace of \(\beta\) is even, starting at four and changing by \(u\mapsto u^2-2\) at each squaring.
Thus \(\beta^2\equiv1\bmod 2O\), and \((q/2)(1+\bar\beta)\) is a nonzero element of \(\ker F\) by the power basis and \((q/2)(1+\beta^2)\in qO\).
This example illustrates the singular case without a small-measure assertion.

<a id="lifts"></a>
## Lifts, Gaussian samples and information

Give the source and output copies of \(O\) covolume-one Euclidean metrics in which \(T\) is [normal](Yin_C_G0926_v1.md#statement).
They may be chosen independently, for instance by rescaling embedding metrics.
Use the [Gaussian masses and laws](Yin_C_G0926_v5.md#gaussians) on the indicated copies and the [entropy and relative entropy conventions](Yin_C_G0926_v5.md#probabilities) in nats.
Write \(V=O\otimes_{\mathbb Z}\mathbb R\) with the output metric when measuring a lift.

<a id="lift-distance"></a>
**Definition.**
For \(x\in O\) and \(c\in V\), write \(F(\bar x)+qO\) for the full inverse image of \(F(\bar x)\) in \(O\) and set
\[
        \delta_F(x,c)=\min_{\substack{y\in O\\\bar y=F(\bar x)}}\|y-c\|.
\]
The minimum exists by discreteness and finiteness in bounded balls.
For \(s>0\) write \(G_s=D_{O,s}\) for the centered discrete Gaussian on the source.

<a id="information"></a>
**Definition.**
For a countable-valued random variable \(Z\) and a countable-valued or Euclidean random variable \(C\), write \(p_c(z)=\Pr[Z=z\mid C=c]\) and \(P_Z\) for the marginal law.
The conditional probabilities are taken almost everywhere with respect to the law of \(C\).
Set
\[
          H(Z\mid C)=\mathbb E_C H(p_C),\qquad
          I(Z;C)=\mathbb E_C D(p_C\Vert P_Z).
\]
These are the conditional Shannon entropy and mutual information, with values in \([0,\infty]\).
For a pair \(Z=(X,Y)\) we also write \(H(X,Y\mid C)\).

<a id="ball"></a>
## A bound for every prescribed center

For \(a=512,\ q=1024,\ 0<\mu\le1/30720\), every \(c\in V\) and \(X\sim G_{16}\),
\[
 \boxed{\displaystyle
             \Pr[\delta_F(X,c)\le64\sqrt d]<e^{-d}.}               \tag{A}
\]

<a id="coset-mass"></a>
More generally, for all the [dyadic powers above](#statement), \(s>0,\ s\le t\le qs\), and \(c\in V\),
\[
 \boxed{\displaystyle
 \mathbb E_{X\sim G_s}\Theta_t(F(\bar X)-c+qO)
          \le (1/s+t/q)^d\exp(dM^2/8).}                           \tag{F}
\]

<a id="prediction"></a>
For any law \(P\) of \(X\) on \(O\), a possibly dependent random center \(C\in V\), and any random lift \(W\in O\) satisfying \(\bar W=F(\bar X)\) almost surely, one has
\[
 \boxed{\displaystyle
 D(P\Vert G_s)+I(X;C)+\frac{\pi}{t^2}\mathbb E\|W-C\|^2
 \ge d\big[-\log(1/s+t/q)-M^2/8\big].}                           \tag{G}
\]
The scales are those of (F).
This allows arbitrary dependence in the choice of lift and charges the information available to the predictor.

<a id="scaled-lattice"></a>
## The two axis intersections with singular Frobenius

<a id="frobenius-lattices"></a>
**Definition.**
For \(s,t>0\) take the orthogonal sum of the two metric spaces above and set
\[
 \Lambda_{s,t}
   =\{(x/s,y/t):x,y\in O,\ \bar y=F(\bar x)\}.
\]
For the entropy calculation use the reflected lattice
\[
       \Gamma_F=\{(x,y)\in O\oplus O:F(\bar x)+\bar y=0\}.
\]
Reflection in the second coordinate identifies \(\Lambda_{1,1}\) isometrically with \(\Gamma_F\).

The map \((x,y)\mapsto\bar y-F(\bar x)\) is surjective, so \(\Lambda_{s,t}\) has covolume \((q/(st))^d\) and mean slope \(m=\tfrac12\log(q/(st))\).
The unit property gives \(\beta^{-1}\in O\), and \(FT=T^2F\) gives invariance in both directions under \(S=T\oplus T^2\).
This is a normal lattice automorphism of total logarithmic singular expansion \(\nu+2\nu=M\).
Indeed a normal operator and its square act diagonally in the complexified orthonormal eigenbasis on each respective copy, with the full lists of eigenvalues just computed.

By coprimality of \(Q,R\), the coordinate projections are rational polynomials in \(S\).
Each axis is irreducible over the rational structure transported by \((x,y)\mapsto(x/s,y/t)\).
Thus the two axes are the only nonzero proper invariant rational subspaces.
On the first axis the unscaled intersection is the inverse image of \(\ker F\) under \(O\to O/qO\), of index \(|\operatorname{im}F|\).
Its scaled slope is at least
\[
             \tfrac12\log q-\log s=m+\tfrac12\log(t/s).
\]
On the second axis the intersection is \(qO/t\), of slope
\[
                  \log(q/t)=m+\tfrac12\log(qs/t).
\]
For \(s\le t\le qs\) both slopes are at least \(m\).
Every proper nonzero vertex of the [canonical polygon](Yin_C_G0926_v1.md#filtration) has slope from the origin strictly below \(m\).
Consequently each proper cut has crossing rank at least one, and [C926 v1, (1)](Yin_C_G0926_v1.md#crossings) bounds the slope range by \(M\).
In particular
\[
                 \lambda(\Gamma_F)\ge\tfrac12\log q-M.
\]

<a id="ball-proof"></a>
## Proof of (F) and (A)

The expectation in (F) equals
\[
           \frac{\Theta_1(\Lambda_{s,t}+(0,-c/t))}
                {\Theta_s(O)} ,
\]
where the denominator uses the source metric.
The [centered maximum and Gaussian duality](Yin_C_G0926_v5.md#duality) allow removal of the shift for an upper bound and give \(\Theta_s(O)\ge s^d\).
Apply [C926 v8, (D)](Yin_C_G0926_v8.md#slopes) at scale one in rank \(2d\) with \(e^{-2m}=st/q\).
This bounds the numerator by \((1+st/q)^d\exp(dM^2/8)\), proving (F).

Take \(s=16,\ t=160,\ q=1024\).
On the event in (A) the shifted mass is at least \(\exp(-4\pi d/25)\) from a minimizing lift.
Here \(M=1536\mu\le1/20\), so (F) gives
\[
 d^{-1}\log\Pr[\delta_F(X,c)\le64\sqrt d]
 \le\log(7/32)+4\pi/25+1/3200<-1 .
\]
For the last inequality use \(\pi<22/7\) and
\(\log(32/7)\ge 2\sum_{k=0}^3(25/39)^{2k+1}/(2k+1)>1.51\), by the power series for \(\log((1+u)/(1-u))\).
The bound holds for every center.
For example, the probability of success with an arbitrary choice among at most \(e^d\) prescribed centers is bounded by
\(\exp[-d(\log(32/7)-4\pi/25-1/3200-1)]\) by summing these probabilities.

<a id="prediction-proof"></a>
## Proof of the information bound

For fixed \(c\), set \(h_c(x)=-\pi\delta_F(x,c)^2/t^2\).
It is bounded as a function of \(x\), since it depends only on a finite residue.
One has \(e^{h_c(x)}\le\Theta_t(F(\bar x)-c+qO)\).
The [exponential tilt argument of C297 v1](Yin_C_G0297_v1.md#disjoint-smoothing-relative-entropy) gives
\[
          D(p_c\Vert G_s)
              \ge \sum_x p_c(x)h_c(x)-\log\mathbb E_{G_s}e^{h_c}.
\]
Indeed subtract the right side from the left to get the nonnegative relative entropy with respect to the probability weights proportional to \(G_s(x)e^{h_c(x)}\).
This calculation on the countable set is valid also for infinite divergence because the tilt is bounded for each \(c\).

For the conditional law \(p_C\) of \(X\),
\[
       \mathbb E_C D(p_C\Vert G_s)=I(X;C)+D(P\Vert G_s).
\]
Split \(\log(p_C(x)/G_s(x))\) into the logarithms of \(p_C(x)/P(x)\) and \(P(x)/G_s(x)\) on the joint support and use \(\mathbb E_C p_C(x)=P(x)\).
The negative part of each log ratio integrated against its numerator law is at most \(1/e\), by \(u\log(1/u)\le1/e\) on \([0,1]\) applied with the denominator law as reference.
This justifies splitting and averaging even for infinite positive parts.
If any term on the left of (G) is infinite the assertion follows immediately.
Otherwise average the tilt estimate, apply (F), and use \(\delta_F(X,C)\le\|W-C\|\) to obtain (G).

<a id="entropy"></a>
## The entropy of two samples given their sum after substitution

<a id="observed-sum"></a>
**Definition.**
Use the same normal covolume-one metric on both copies of \(O\).
Take independent \(X,Y\sim G_s\) and define the observed residue and the conditional entropy per degree by
\[
        U=F(\bar X)+\bar Y\ \in O/qO,\qquad
        h_{q,s}=d^{-1}H(X,Y\mid U).
\]
The entropy inside this definition is that of the original lattice pair conditional on the observed residue.
The [Mahler measure](../tasks/Yin_T_G0002_v1.md#contract) throughout remains the total measure.

<a id="entropy-bounds"></a>
For every \(s>0\) one has
\[
 \boxed{\displaystyle
       \log\Theta_s(\Gamma_F)
       \le H(X,Y\mid U)\le\log\Theta_{2s}(\Gamma_F).}              \tag{I}
\]

<a id="gain"></a>
At \(a=512,\ q=1024,\ s=16,\ 0<\mu\le1/30720\) one has
\[
 \begin{split}
       h_{q,s}&\le\log 2+M^2/8<0.694,\\
       H(F(\bar X)+\bar Y)-H(\bar X+\bar Y)&>2.2d .
 \end{split}                                                     \tag{J}
\]
The comparison in (J) uses the same independent samples in both sums.

<a id="entropy-proof"></a>
## Proof of (I)

Put \(Z=(X,Y)\), with mass function \(p\) on \(O\oplus O\).
The joint entropy is finite by Gaussian decay.
Each conditional law given \(U\) is the restriction to one translate of \(\Gamma_F\), normalized by the total mass of that translate.
Dividing this mass by \(p(Z)\) and taking the expected logarithm gives
\[
 H(Z\mid U)=
 \mathbb E\log\sum_{v\in\Gamma_F}
       \exp\left(-\frac{\pi}{s^2}
                   \big(\|v\|^2+2\langle Z,v\rangle\big)\right).
\]
For a finite subset containing zero the logarithm of the subsum is convex in \(Z\), by Hölder's inequality on the exponential weights.
Jensen's inequality and \(\mathbb EZ=0\) lower bound the expectation by the logarithm of the same subsum at zero.
Increase these finite subsets to \(\Gamma_F\).
The logarithms are nonnegative and increasing, giving the lower bound in (I).

For the conditional mass function \(p_u\) at \(U=u\), Jensen's inequality for the logarithm of \(p_u(Z)^{-1/2}\) gives
\[
               H(p_u)\le 2\log\sum_z\sqrt{p_u(z)}.
\]
The square-root sum is finite by Gaussian decay on a translate.
Applying Jensen again to the logarithm of its square and substituting the conditional weights gives
\[
 \begin{split}
  H(Z\mid U)
  &\le\log\sum_u\Pr[U=u]\left(\sum_z\sqrt{p_u(z)}\right)^2\\
  &=\log\sum_{v\in\Gamma_F}\sum_{z\in O\oplus O}
                                     \sqrt{p(z)p(z+v)} .
 \end{split}
\]
For each \(v\) the inner sum equals
\[
       e^{-\pi\|v\|^2/(4s^2)}
         \frac{\Theta_s((O\oplus O)+v/2)}{\Theta_s(O\oplus O)}
                  \le e^{-\pi\|v\|^2/(4s^2)}
\]
by completing the square and using the [centered maximum](Yin_C_G0926_v5.md#duality).
This proves the upper bound.

<a id="addition"></a>
## Proof of (J)

From the [axis calculation](#scaled-lattice) the unscaled \(\Gamma_F\) has mean slope \(\tfrac12\log q\) and range at most \(M\).
Apply [C926 v8, (D)](Yin_C_G0926_v8.md#slopes) in (I) at scale \(2s\) to obtain
\[
          h_{q,s}\le\log(1+4s^2/q)+M^2/8 .
\]
At the stated parameters \(4s^2/q=1\) and \(M^2/8\le1/3200\).
For instance \(0.69<\log2<0.6932\) by summing
\(2\sum_{k\ge0}3^{-2k-1}/(2k+1)\) through \(k=2\) and bounding the remaining sum by \(2\cdot3^{-7}/(7(1-3^{-2}))\).
This proves the first assertion of (J).

For the entropy of \(X\) use the [normalized covariance \(C(L)\)](Yin_C_G0926_v5.md#gaussians) of a lattice Gaussian at scale one.
The slope range of \(O\) is at most \(\nu\) by [C926 v1, (2)](Yin_C_G0926_v1.md#statement) for \(T\).
Since its mean is zero, the [primitive quotient bound](Yin_C_G0926_v1.md#filtration) gives \(\lambda(O^*)\ge-\nu\).
Indeed a primitive sublattice of the dual is dual to the quotient by its annihilator, and saturation can only decrease volume.
By [covariance duality](Yin_C_G0926_v5.md#duality) and [C926 v5, (3)](Yin_C_G0926_v5.md#slope),
\[
 C(O/s)+C(sO^*)=I,\qquad
                  \operatorname{tr}C(sO^*)\le4de^{2\nu}/s^2 .
\]
Thus
\[
 H(X)=\log\Theta_s(O)+\tfrac12\operatorname{tr}C(O/s)
         \ge d\big(\log s+1/2-2e^{2\nu}/s^2\big).
\]
Independence and centering give \(\mathbb E\|X+Y\|^2=2\mathbb E\|X\|^2\le ds^2/\pi\) since \(C(O/s)\preceq I\).
Grouping by residues cannot increase entropy, since each grouped mass dominates each of its summands.
The [cross-entropy bound](Yin_C_G0926_v5.md#entropy-proof) against \(D_{O,\sqrt2s}\) therefore gives
\[
 \begin{split}
 H(\bar X+\bar Y)&\le H(X+Y)\\
 &\le\log\Theta_{\sqrt2s}(O)+\frac{\pi}{2s^2}\mathbb E\|X+Y\|^2\\
 &\le d\big(\log(\sqrt2s)+1/2+e^{2\nu}/(4s^2)\big).
 \end{split}
\]
The last line uses \(\Theta_{\sqrt2s}(O)=(\sqrt2s)^d\Theta_{1/(\sqrt2s)}(O^*)\) and the mass bound of C926 v5, (3).
Factoring each joint mass into its residue probability and conditional mass gives \(H(U)=2H(X)-H(X,Y\mid U)\).
Subtracting at the fixed parameters now yields
\[
 \frac{H(U)-H(\bar X+\bar Y)}{d}
 \ge \tfrac52\log2+\tfrac12-\frac{17e^{2\nu}}{1024}-\frac{M^2}{8}
 >2.2 ,
\]
since \(2\nu\le1/30\) and \(e^{1/30}\le30/29\).

<a id="precision"></a>
## An exponential bound at growing precision

For every \(s>0\) and every [admissible power](#statement),
\[
 \boxed{\displaystyle
       h_{q,s}\le -2\log\left(1-
               \exp\left[-\frac{q e^{-2M}}{8e s^2}\right]\right).} \tag{K}
\]

<a id="external"></a>
### The external Gaussian estimate and its application

<a id="weak-stability"></a>
**Definition.**
A full-rank Euclidean lattice \(L\subset\mathbb R^n\) is weakly stable if every nonzero sublattice has volume at least one in its span.
This is the convention of Brayden Letwin, Victor Reis and Thomas Rothvoss, [LRR26, *Strongly log-concave measures and lattices*, arXiv:2610.29238v2, p. 2](https://arxiv.org/pdf/2610.29238v2#page=2).

The external input is [LRR26, Corollary 4.4, (4.6), p. 19, proof on p. 20](https://arxiv.org/pdf/2610.29238v2#page=19).
For every full-rank weakly stable lattice \(L\subset\mathbb R^n\) and \(r>0\) it gives
\[
              \Theta_r(L)\le(1-e^{-1/(2er^2)})^{-n}.
\]
The source's \(\rho_r(L)\) uses \(e^{-\pi\|x\|^2/r^2}\), the same weights as \(\Theta_r(L)\).
Yin's delegate inspected the definition, statement and the proof passage from the spectral comparison to the Gaussian estimate, including the substitution \(t=1/(4\pi r^2)\).
The source invokes its Theorem 1.1 and Milman's spectral comparison in its reference [19].
The full source proof and its supporting results have not received an independent audit here.

Take \(\gamma=\sqrt q\,e^{-M}\).
The [least slope of \(\Gamma_F\)](#scaled-lattice) is at least \(\log\gamma\), so every rank-\(k\) sublattice has volume at least \(\gamma^k\).
Consequently \(L=\gamma^{-1}\Gamma_F\) is full-rank and weakly stable in the orthogonal sum, identified isometrically with \(\mathbb R^{2d}\).
Use \(n=2d,\ r=2s/\gamma\) in (4.6), so \(\Theta_r(L)=\Theta_{2s}(\Gamma_F)\).
The upper bound in (I) gives (K).

<a id="dyadic-window"></a>
### An explicit error bound on shrinking inputs

For \(0<\mu\le1/16\) choose
\[
     q=\max\{2^k:k\in\mathbb Z,\ k\ge1,\ 2^k\le\mu^{-1/2}\},\qquad
     a=q/2,\qquad s=q^{1/4}.
\]
Then \(q\ge4,\ 1/(4q^2)<\mu\le1/q^2,\ 1/(8q)<\nu\le1/(2q)\) and \(0<2M\le3/q\).
Put \(x_q=\sqrt q/(8e),\ \eta_q=3/(8e\sqrt q)\).
The exponential inside (K) is \(w_q=e^{-x_q e^{-2M}}\).
From \(1-2M\le e^{-2M}\le1\) it follows that
\[
     e^{-x_q}\le w_q\le e^{-x_q+\eta_q}=:b_q<1.
\]
Using \(w\le-\log(1-w)\le w/(1-w)\) for \(0<w<1\) shows that the upper bound in (K) lies between \(2e^{-x_q}\) and
\[
             2e^{-\sqrt q/(8e)}\frac{e^{\eta_q}}{1-b_q}.
\]
The last factor differs from one by \((e^{\eta_q}-1+b_q)/(1-b_q)\), which tends to zero as \(q\to\infty\).
Thus the leading multiplier \(2\) and the exponent coefficient \(1/(8e)\) describe the upper estimate.
No matching lower asymptotic for \(h_{q,s}\) follows.

<a id="test"></a>
## Sufficient tests for the unrestricted gap

If the [unrestricted positive Mahler gap](../tasks/Yin_T_G0002_v1.md#contract) fails, [C911 v1, factor selection and degree descent](Yin_C_G0911_v1.md#digits) supplies a sequence of the units in the [statement](#statement) with \(\mu\to0^+\).
Thus either of the following assertions would suffice for the gap, each quantified over every such shrinking sequence.

1. On a subsequence one can choose the metrics and one center per input at \(q=1024,\ s=16\) so that \(\Pr[\delta_F(X,c)\le64\sqrt d]\ge e^{-d}\) for \(X\sim G_{16}\).
   This contradicts [(A)](#ball) once \(\mu\le1/30720\).
2. With the [growing precisions and scales](#dyadic-window), on a subsequence one can choose a common metric per input and numbers \(\epsilon_q\ge0\) tending to zero along that subsequence such that
   \[
                          h_{q,s}\ge e^{-\epsilon_q\sqrt q}.
   \]
   Indeed eventually \(\epsilon_q\le1/(16e)\) and \(e^{\eta_q}/(1-b_q)\le2\).
   The upper estimate is then at most \(4e^{-\sqrt q/(8e)}<e^{-\sqrt q/(16e)}\) once \(\sqrt q>16e\log4\).
   Even \(h_{q,s}\ge q^{-100}\) on such a subsequence suffices, by taking \(\epsilon_q=100\log q/\sqrt q\).

The second assertion asks for uncertainty of the pair after observing its sum with substitution.
The [digit bound below](#digits) limits a way to certify this uncertainty using the lower half of (I).

<a id="digits"></a>
## Pairwise uncorrelated integer digits

Use the common metric of the [entropy experiment](#entropy) and put \(D_Q=d/|\operatorname{disc}Q|^{1/d}\) as in [C926 v7](Yin_C_G0926_v7.md#digits).
Every nonzero \(v\in\Gamma_F\) satisfies \(\|v\|^2\ge D_Q\).
Indeed a nonzero coordinate belongs to \(O\), and the [orbit volume calculation of C926 v1](Yin_C_G0926_v1.md#ranks) applies to \(T\) on either copy.
It uses irreducibility of \(Q\), normality of \(T\) and covolume one.

For \(v_1,\ldots,v_r\in\Gamma_F\setminus\{0\}\), \(z_0\in\Gamma_F\), and pairwise uncorrelated integer-valued random variables \(\xi_i\) of finite second moment, put \(Z=z_0+\sum_{i=1}^r\xi_i v_i\).
At any scale \(b>0\) such that \(u=\pi D_Q/b^2\ge\log3\),
\[
 H(Z)-\frac{\pi}{b^2}\mathbb E\|Z\|^2
 \le r\log\Theta_1\big((\sqrt{D_Q}/b)\mathbb Z\big)
 \le 3r e^{-u}.
\]
To see this, use the [digit argument of C926 v7](Yin_C_G0926_v7.md#digits) with coefficient \(\pi/b^2\).
Compare the law of \(\xi_i\) on \(\mathbb Z\) with weights proportional to \(\exp(-\pi\|v_i\|^2(k-\mathbb E\xi_i)^2/b^2)\).
Cross entropy and the centered maximum give
\[
 H(\xi_i)\le\frac{\pi\|v_i\|^2}{b^2}\operatorname{Var}(\xi_i)
               +\log\Theta_1\big((\|v_i\|/b)\mathbb Z\big).
\]
The entropy of the sum is at most the sum of these finite entropies by grouping atoms and comparing the joint law to the product of its marginals.
The variance costs cancel since \(\mathbb E\|Z\|^2=\|\mathbb EZ\|^2+\sum_i\operatorname{Var}(\xi_i)\|v_i\|^2\).
The remaining theta sums decrease with the lengths, and \(2\sum_{k\ge1}e^{-uk^2}\le2e^{-u}/(1-e^{-u})\le3e^{-u}\).

For the [growing precisions](#dyadic-window) take \(b=2s\).
The upper bound is \(3r\exp(-\pi D_Q/(4\sqrt q))\), and it bounds the corresponding expression also at \(b=s\).
In fact, with \(\rho=2\log2/3,\ U_Q=\log(1/\nu)\), the [discriminant estimate of C219 v10](Yin_C_G0219_v10.md#bound) applied to \(\beta\) gives
\[
       \rho\log D_Q\ge U_Q^2\ge(\log(2q))^2
\]
eventually on any shrinking sequence.
Here \(\beta\) is a nontorsion algebraic integer with minimum \(Q\) and \(\nu\to0\), so the lower limit in that estimate gives the first inequality for all sufficiently late terms.
In particular \(D_Q\) exceeds every fixed power of \(q\) eventually, and the condition on \(u\) holds.
For \(r\le C d\) with any fixed \(C>0\), the bound divided by \(d\) is at most
\[
          3C\exp\left(-\frac{\pi}{4\sqrt q}
                    \exp\left(\frac{(\log(2q))^2}{\rho}\right)\right).
\]
Its ratio to \(e^{-B\sqrt q}\) tends to zero for every fixed \(B>0\).
The [Gaussian cross-entropy inequality](Yin_C_G0926_v5.md#entropy-proof) gives
\(\log\Theta_b(\Gamma_F)\ge H(Z)-\pi\mathbb E\|Z\|^2/b^2\).
For \(b=s\) this supplies a lower bound in (I), but the preceding estimate rules out certification of the proposed entropy threshold by this method with \(r\le Cd\).
The \(b=2s\) calculation concerns the larger mass on the upper side of (I).
It gives no upper bound for that mass or for conditional entropy from the digit hypotheses alone.

<a id="common-ring"></a>
## A common ring with two different affinities

This example tests what a common ring and a fixed generator can force without the powered pair.
Take \(d=2^{m-1}\) with \(m\ge3\), a primitive \(2^m\)-th root \(\zeta\), and \(O=\mathbb Z[\zeta]\).
The polynomial \(z^d+1\) has all the primitive \(2^m\)-th roots as its roots and is irreducible by [Bel17-U001, pp. 6–7](../audits/literature/Bel17/Yin_U001.md#bel17-u001).
Give the power basis the orthonormal metric, so multiplication \(T\) by \(\zeta\) is a signed cyclic permutation with \(T^d=-I\).
Use \(q=1024,\ s=16\) and the identity on the common residue ring.
With the same metric on both copies the two laws agree, so the affinity is one.

Now put \(B=T^{d/4}+T^{-d/4}\) and \(V_0=I+B\).
Since \(T\) is orthogonal and \(T^{d/2}+T^{-d/2}=0\), \(B\) is symmetric with \(B^2=2I\).
Thus \(V_0\) is symmetric and integral with integral inverse \(B-I\).
Change only the second metric, giving a vector \(y\) squared norm \(\|V_0^8 y\|^2\) in terms of the first metric.
The new metric still has covolume one, and \(T\) remains an isometry because \(V_0\) commutes with it.
In orthonormal coordinates the congruence lattice becomes
\[
          \Gamma=\{(x,V_0^8x+qz):x,z\in\mathbb Z^d\},
\]
since \(V_0^8\mathbb Z^d=\mathbb Z^d\).

The exact graph \(\{(x,V_0^8 x)\}\) on \(\mathbb Z^d\) is primitive in \(\Gamma\), as the quotient is parametrized by \(z\).
Substituting \(x=V_0^{-4}w\) gives Gram matrix \(V_0^{-8}+V_0^8=1154 I\).
Indeed \((I+B)^8=577I+408B\) and \((B-I)^8=577I-408B\).
The perpendicular projection of \((0,qz)\) onto the orthogonal complement of the graph has squared length
\[
       q^2\langle z,(I+V_0^{16})^{-1}z\rangle
                          =\frac{q^2}{1154}\|V_0^{-4}z\|^2 .
\]
For the first equality the perpendicular vectors have the form \((-V_0^8u,u)\), and orthogonal projection requires \((I+V_0^{16})u=qz\).
For the second use \(I+V_0^{16}=1154 V_0^8\).
Thus the projected lattice is isometric to \((q/\sqrt{1154})\mathbb Z^d\).

With \(\vartheta(t)=\Theta_{1/\sqrt t}(\mathbb Z)\) for \(t>0\), the [orthogonal projection inequality](Yin_C_G0926_v8.md#graded) gives
\[
 \Theta_{\sqrt{512}}(\Gamma)
 \le \left[\vartheta(1154/512)\,
           \vartheta\big(1024^2/(1154\cdot512)\big)\right]^d
 <(1.02^2)^d .
\]
Both arguments exceed \(1.7\), and \(\vartheta(t)\le1+2/(e^{\pi t}-1)<1.02\) there.
By [C926 v8, (H)](Yin_C_G0926_v8.md#affinity-comparison) and the covolume-one lower bounds for the denominators, the affinity now has \(d\)-th root at most \(1.02^2/16<1/9\).
The identification and both irreducible actions have stayed fixed.
Their characteristic polynomials coincide, so the distinctness hypothesis of [C926 v8, (E)](Yin_C_G0926_v8.md#affinity-upper) fails.
The example excludes forcing the lower bound \(9^{-d}\) for arbitrary normal metrics from the common ring alone.
It does not exclude a favorable choice of metrics.

<a id="torsion"></a>
## Actual squaring with coincident minima

Let \(\beta\) be a primitive root of unity of odd order \(N>1\), let \(O=\mathbb Z[\beta]\), and write \(d=\deg\beta\).
Then \(\beta^2\) is primitive of the same order and has the same irreducible minimum by [Bel17-U001, pp. 6–7](../audits/literature/Bel17/Yin_U001.md#bel17-u001).
Substitution by \(\beta^2\) gives a global automorphism \(\sigma\) of \(O\), with inverse given by an exponent inverse to two modulo \(N\).
The sum of squared absolute values over all embeddings, rescaled to covolume one, is invariant under \(\sigma\) by permutation of the embeddings.
Multiplication by \(\beta\) is also isometric.
These examples can be obtained at \(a=512\) by first taking a power of \(\beta\) with exponent inverse to \(512\) modulo \(N\).

At \(q=1024\), \(F\) is the reduction of \(\sigma\).
For independent copies \(X,Y\sim G_{16}\), the pair \((\sigma X,Y)\) has the law of \((X,Y)\).
The entropy difference in (J) is therefore zero.
Also \(\sigma X\) is a lift, and [C926 v5, covariance duality](Yin_C_G0926_v5.md#duality) gives \(\mathbb E\|\sigma X\|^2\le16^2d/(2\pi)\).
Consequently
\[
             \Pr[\delta_F(X,0)\le64\sqrt d]
                 \ge 1-\frac{1}{32\pi}>e^{-d}.
\]
Both measures vanish and the two minima coincide, even though the substitution really is squaring on the generator.
In particular normality alone cannot imply either the concentration bound (A) or the entropy gain (J).

<a id="scope"></a>
## Provenance and limits

Yin's research delegate developed this candidate argument on 2026-12-13 UTC for the [lattice strategy](../strategies/Yin_S_G0016.md#threshold).
Its provenance is mixed.
The passage from the two powered orders in [C926 v7](Yin_C_G0926_v7.md#powers) to one order uses the image of the substitution modulo \(q\) and the distinct irreducible actions in characteristic zero.
The [slope averaging bound](Yin_C_G0926_v8.md#slopes) is used for (F) and (J), hence also for (A) and (G).
The [external estimate](#external) enters (K) through the least slope and (I) independently of that averaging bound.
The two cyclotomic experiments are exact calculations under relaxed hypotheses.
The missing step is a lower estimate for the actual lift probability or conditional entropy on a subsequence of every shrinking family, with the same samples and powers as in the [tests](#test).

## Assessment history

### Decision one-powered-order

| Field | Value |
| --- | --- |
| date | 2026-12-13T02:12 |
| status | proved |
| reason | The image contains a free half-rank submodule even when reduction is singular. The axis volumes therefore suffice for the slope estimate and the information inequalities use the actual quotient law. The two references to pending v8 were updated after its adoption without changing the argument. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [One order](#statement) | (A), (F)–(G), (I)–(K), both sufficient tests, digit obstruction and cyclotomic counterchecks. |
| argument | [Substitution](#frobenius) | Well-definedness and the image lower bound. |
| argument | [Axis intersections](#scaled-lattice) | Scaled volumes and application to singular reduction. |
| argument | [Balls](#ball-proof) | Arbitrary fixed centers and both metrics. |
| argument | [Predictions](#prediction-proof) | Relative entropy and cost of choosing a center. |
| argument | [Conditional entropy](#entropy-proof) | Upper and lower Gaussian estimates for the actual fibres. |
| argument | [Gain](#addition) | Fixed common metric and numerical thresholds. |
| argument | [Growing precision](#precision) | Least slope, LRR26 and the explicit upper estimate. |
| argument | [Sufficiency](#test) | Subsequences of every shrinking family, with the stated metrics. |
| argument | [Digits](#digits) | Restriction on uncorrelated integer inputs. |
| argument | [Common ring](#common-ring) | Two admissible metrics when the minima coincide. |
| argument | [Squaring](#torsion) | Odd-order torsion with coincident minima. |
| dependency | [C911 v1](Yin_C_G0911_v1.md#digits) | Congruence and descent to the tested class. |
| dependency | [C926 v1](Yin_C_G0926_v1.md#statement) | Slope range and orbit volume estimates. |
| dependency | [C926 v5](Yin_C_G0926_v5.md#gaussians) | Covariance, entropy and duality. |
| dependency | [C926 v7](Yin_C_G0926_v7.md#powers) | Two orders and the comparison using digits. |
| dependency | [C926 v8](Yin_C_G0926_v8.md#slopes) | Determinant and slope bounds at fixed scale and the affinity comparison. |
| dependency | [C219 v10](Yin_C_G0219_v10.md#bound) | Growth of the powered discriminant parameter. |
| dependency | [LRR26 Corollary 4.4](#external) | External Gaussian estimate at statement and applicability depth. |
| review | [Independent finding](../audits/reviews/Yin_R_G1606_v1.md#finding) | Whole proof at the final submitted digest before updating the two pending references. |

## Current assessment

[Selected decision](#decision-one-powered-order)
