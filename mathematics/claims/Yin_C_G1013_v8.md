---
author: Yin
---

# The degree of the map given by two products of derivative ratios at prime level

<a id="origin"></a>
## The question about the fibers

On 31 December 2026 UTC I investigated the degree onto the image as a delegate for Sheng Yin under [the individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) of [the common Lehmer contract](../tasks/Yin_T_G0002_v1.md#contract).
The [modular construction](../strategies/Yin_S_G0077.md#mechanism) led to a [fiber formula](Yin_C_G1013_v1.md#statement) in which division by this degree accounts for the multiplicity of each generic image point.
The question here allows both exponent lists to vary and includes planes in which every nonzero integral combination uses a growing number of labels.
The [lower bound for the full equation](Yin_C_G1013_v6.md#applications) is separate from this question.

I use the orders of the two functions to select four fibers.
If the degree were comparable to the square of the level, two auxiliary functions supported on these fibers would have expansions involving boundedly many labels.
I show that a fixed power suffices to realize them on the image and that a specialization of their expansions gives a rational parametrization.
The leading coefficients at the cusps exclude the resulting four real values of the parameter.

<a id="statement"></a>
## A uniform upper bound and a family of linear degree

Let \(p\equiv1\bmod4\) be prime and fix \(k\in\mathbb F_p\) with \(k^2=-1\).
Put
\[
 G=\mathbb F_p^\times/\{\pm1\},\qquad n=(p-1)/2,\qquad
 d(u)=\min_{j\in\mathbb Z}|u-jp|
\]
for integer representatives \(u\).
Use \(1,\ldots,n\) as the labels of \(G\).
Take one member of each pair \(s,ks\) in \(G\) to form \(T\), with \(1\in T\).
On \(\mathcal X=X^1(p)\) with marked point \(P\) of order \(p\), use the [derivative ratios of C1013 v1](Yin_C_G1013_v1.md#statement)
\[
 H_s(E,P)=\frac{\wp'_E(ksP)}{\wp'_E(sP)},\qquad
 h_x=\prod_{s\in T}H_s^{x_s},\qquad h_z=\prod_{s\in T}H_s^{z_s}.
\]
Take arbitrary linearly independent \(x,z\in\mathbb Z^T\).
For \(K\) the meromorphic function field of \(\mathcal X\), set
\[
                 e=[K:\mathbb C(h_x,h_z)].
\]
Then, uniformly in \(k,T,x,z\),
\[
                         e=o(p^2) \qquad(p\to\infty).                \tag{1}
\]
Equivalently, for each \(\varepsilon>0\) there is a threshold depending only on \(\varepsilon\) above which \(e<\varepsilon p^2\) for every such choice.

For all sufficiently large primes \(p=8m+1\) with \(m\) odd, take the subgroup \(H\) of order \(m\) in \(G\) and a generator \(\rho H\) of \(G/H\).
For \(T=H\cup\rho H,\ x=\mathbf 1_H,\ z=\mathbf 1_{\rho H}\) one has
\[
                         e=m=(p-1)/8 .                              \tag{2}
\]
There are infinitely many such primes.
Every integral combination \(u x+v z\) with \((u,v)\ne(0,0)\) has at least \(m\) nonzero entries.

<a id="branches"></a>
## The image branches and their multiplicities

Write \(f=h_x,\ g=h_z\).
The [charts](Yin_C_G1013_v1.md#charts) use the marked point \(\tau/p\) and the effective group obtained by adjoining the central sign to \(\Gamma^1(p)\).
At each width \(p\) cusp \(c_a\) the first row is \((a,0)\bmod p\) and the parameter is \(t=\exp(2\pi i\tau/p)\) before applying the matrix.
By the [product expansions](Yin_C_G1013_v1.md#products) all zeros and poles of the two functions are among these cusps.
Their joint order there is
\[
 w_a=\left(\sum_{s\in T}x_s(d(ksa)-d(sa)),
           \sum_{s\in T}z_s(d(ksa)-d(sa))\right).
\]
Thus \(w_{ka}=-w_a\).
The [lower singular value bound in C1013 v1, (9)](Yin_C_G1013_v1.md#matrix) gives two independent columns of orders, so both functions are nonconstant.

Write \(\pi:\mathcal X\to Y\) for the map to the normalized image.
Here are details of the branch construction used below.
By [C1013 v1 on valence and field degree](Yin_C_G1013_v1.md#degree), the valence of \(f\) is \([K:\mathbb C(f)]\).
On a generic fiber of \(f\) the product of the linear factors for the values of \(g\) is the \(e\)-th power of its monic minimal polynomial over \(\mathbb C(f)\).
Indeed the symmetric coefficients extend rationally by the local Laurent expansions there.
Each monic irreducible factor vanishes at \((f,g)\) since substitution gives a meromorphic function with infinitely many zeros, and the field degree gives the exponent.
This uses the [generic fiber argument](Yin_C_G1013_v1.md#integral) allowing poles of \(g\) over arbitrary exceptional values of \(f\).

Remove from the base sphere infinity, the critical values of \(f\), the images of poles of \(g\), and the poles of the coefficients and zeros and poles of the discriminant of the minimal polynomial.
There are finitely many such values since the polynomial is separable.
The distinct roots give local graphs on the remaining base, each with \(e\) preimages over each base point.
At an omitted value take a base coordinate \(w\) vanishing there and a source coordinate \(s\) with \(w=s^h\) at each preimage, using an analytic root of the local unit.
The Laurent series of \(g(s)\) under the \(h\) rotations of \(s\) gives an orbit of \(d_0\) distinct germs, where \(d_0\mid h\).
The stabilizer has order \(r=h/d_0\), so the series has powers divisible by \(r\).
With \(u=s^r\) it gives a meromorphic germ in \(u\) over \(w=u^{d_0}\).

Two such orbits sharing a germ coincide by continuation around the puncture.
One can compare the series in a common root of \(w\), and distinct series stay distinct on a sufficiently small punctured disk by their first differing coefficient.
Attach one disk in \(u\) for each orbit, identifying its punctured part with the corresponding graphs.
For different preimages giving the same orbit the choice of \(u\) can differ by a \(d_0\)-th root of unity.
These charts give a Riemann surface with \(f,g\) meromorphic on it and a surjective holomorphic map \(\pi\) from \(\mathcal X\), locally \(u=s^r\) up to the indicated phase.
The separate orbit disks separate the added points, and the surface is compact and connected as the image of \(\mathcal X\).
This construction distinguishes branches even when their two limiting values coincide.
Counting over a nearby regular point of each disk gives
\[
                    \sum_{q\in\pi^{-1}(b)} r_q=e
                          \qquad(b\in Y),                          \tag{3}
\]
where \(r_q\) is the local multiplicity of \(\pi\) at \(q\).

The order vector upstairs is \(r_q\) times the order vector at \(b\).
In particular, write \(w_a=(A,B)\ne(0,0)\), and let \(r_a\) denote the local multiplicity at \(c_a\).
The monomial \(f^{-B}g^A\) is nonconstant by independence of the order columns and has order zero there.
After division by its value, its logarithm is \(-B\) times the logarithm of the unit part of \(f\) plus \(A\) times that of \(g\), using unit parts with constant term one and logarithms vanishing at zero.
Its first nonzero index is the first index at which the vector of the two logarithmic coefficients leaves the line of \(w_a\).
This index is divisible by \(r_a\) since the logarithm is locally a pullback.
Two independent rows and their negatives give four distinct rays, hence four distinct points \(b_1,b_2,b_3,b_4\) on \(Y\).
Every preimage of any of them has a zero or pole in at least one coordinate and so is a width \(p\) cusp.
Put \(E_i=\{a:\pi(c_a)=b_i\}\), and use \(r_a=r_{c_a}\) at all cusps of width \(p\).

<a id="orders"></a>
## Realizing divisors supported on the width \(p\) cusps

For an array \(\eta\) on \(G\) of sum zero put
\[
 W_a(\eta)=\sum_s\eta_s d(as),\qquad V=J\eta,\qquad
                   (J\eta)_s=4\eta_s-\eta_{s/2}.
\]
If \(\eta\) is integral, define \(D_\eta=\prod_{s=1}^n\wp'_E(sP)^{\eta_s}\) using the indicated representatives.
The common scaling cancels, including the sign on changing \(P\) to \(-P\).
Equivalently this is a product of ratios with denominator \(\wp'_E(P)\).
The proof of [C1013 v1, (7)](Yin_C_G1013_v1.md#products) applies to these ratios because every marked multiple here has order \(p\).
They have no zeros or poles away from the width \(p\) cusps.
At \(c_a\) the expansion of \(D_\eta\) is
\[
 \pm t^{W_a(\eta)}
        \prod_{\substack{d\ge1\\p\nmid d}}(1-t^d)^{-V_{d/a}}.       \tag{4}
\]
Indeed the denominator of the theta quotient gives the fourth power at the two classes \(\pm as\), and the numerator gives the classes \(\pm2as\), as in [C1013 v2](Yin_C_G1013_v2.md#products).
For rational \(\eta\) we apply (4) only after clearing denominators.

Write \(\{u\}\) for the fractional part and \(\|u\|_{\mathbb T}\) for distance to the nearest integer.
Put \(B_2(u)=u^2-u+1/6\) and
\[
 \mathcal A_a(v)=\frac p2\sum_{s\in G}v_s B_2(\{as/p\}).
\]
Symmetry of \(B_2\) makes the choice of signs immaterial.
The identity \(B_2(\{2u\})-4B_2(\{u\})=2\|u\|_{\mathbb T}-1/2\) follows on the two halves of the unit interval.
Since \(\sum_s\eta_s=0\), it gives
\[
                      W(\eta)=-\mathcal A(J\eta).                  \tag{5}
\]
The map \(J\) preserves the subspace of sum zero and is invertible there, since the permutation in its definition preserves Euclidean norm and \(\|J\eta\|_2\ge3\|\eta\|_2\).
By [C1013 v6, (7)–(8)](Yin_C_G1013_v6.md#matrix), \(\mathcal A\) is invertible and preserves this subspace.
Both matrices are rational.
It follows that any rational array of sum zero is \(W(\eta)\) for a unique rational \(\eta\) of sum zero.

In particular, for any nonzero meromorphic function with divisor supported on these cusps, the absolute values of its leading coefficients in the indicated parameters are all equal.
Its orders sum to zero by [Mil97, version 1.31, Proposition 1.12(a), p. 19](../audits/literature/Mil97/Yin_U001.md#surface).
Choose \(\eta\) giving these orders and a positive integer \(L\) clearing its denominators.
The \(L\)-th power of the function divided by \(D_{L\eta}\) is constant by compactness, and (4) gives the assertion also at cusps of order zero.

<a id="descent"></a>
## The first varying term over a whole fiber

Let \(\Delta_A=[b_1]-[b_2]\) and \(\Delta_B=[b_3]-[b_4]\).
The order arrays for their pullbacks are
\[
 W^A_a=r_a(\mathbf 1_{E_1}(a)-\mathbf 1_{E_2}(a)),\qquad
 W^B_a=r_a(\mathbf 1_{E_3}(a)-\mathbf 1_{E_4}(a)).                  \tag{6}
\]
They have sum zero by (3).
For \(D\in\{A,B\}\) let \(W(\eta^D)=W^D\) and \(V^D=J\eta^D\).
Both \(V^D\) are nonzero.

If a meromorphic function \(U\) on \(\mathcal X\) has divisor \(L\pi^*\Delta_D\), form the product \(N(U)\) of its values over a regular fiber of \(\pi\).
It extends meromorphically to \(Y\).
In a chart \(u=s^r\) a term \(s^j\) times a unit gives, on multiplying over the \(r\) roots, a constant times \(u^j\) times a unit in \(u\), by rotation invariance.
Thus the order of the product at \(b\) is the sum of the orders at the points above \(b\).
Equation (3) gives \(\operatorname{div}N(U)=Le\Delta_D\).
It follows that \(U^e/(N(U)\circ\pi)\) is a nonzero constant.

Apply this to \(D_{L\eta^B}\) with \(L\) clearing the denominators at this level.
At \(b_i\) for \(i=1,2\), its norm has a finite nonzero value.
Let \(l_i\) be the order of the difference from this value there.
It is finite and positive because the norm has nonzero divisor.
At \(a\in E_i\) the difference from the value of the pulled back norm has order \(r_a l_i\).
Raising a unit with nonzero constant term to a positive integral power preserves its first nonconstant index.
By (4) that index for \(D_{L\eta^B}\) is \(\min_{s\in\operatorname{supp} V^B}d(as)\), since the least index with nonzero exponent contributes alone at its first degree.
Applying the same argument to \(D_{L\eta^A}\) over \(b_3,b_4\) gives
\[
 \begin{aligned}
 \min_{s\in\operatorname{supp} V^B}d(as)&=l_i r_a
                   &&(a\in E_i,\ i=1,2),\\
 \min_{s\in\operatorname{supp} V^A}d(as)&=l_i r_a
                   &&(a\in E_i,\ i=3,4).
 \end{aligned}                                                     \tag{7}
\]
In each identity \(l_i\) is common to the entire fiber.

<a id="support"></a>
## Boundedly many labels under a quadratic lower bound

Suppose that along a sequence with \(p\to\infty\) one has \(e\ge\varepsilon p^2\) for some fixed \(0<\varepsilon<1/4\).
Summing (7) over each fiber gives \(l_i e\le n^2\), so all four positive integers \(l_i\) are bounded.
In each \(E_i\) the indices with \(r_a<\varepsilon p\) contribute at most \(n\varepsilon p\) to (3).
The rest have \(r_a\le n\), so at least \(\varepsilon p\) indices have \(r_a\ge\varepsilon p\).

For \(S\subset G\), suppose at least \(\varepsilon p\) labels \(a\) satisfy \(d(as)\ge\varepsilon p\) for every \(s\in S\).
I claim that \(|S|\ll_\varepsilon1\).
Use the [Fejér kernel in Tao10, HTML edition of 28 March 2010, proof of Proposition 9](../audits/literature/Tao10/Yin_U001.md#fejer-rate)
\[
 K_R(u)=R^{-1}\left|\sum_{j=0}^{R-1}e^{2\pi iju}\right|^2
       =\sum_{|j|<R}(1-|j|/R)e^{2\pi iju}.
\]
Take \(R\) fixed so that \(1/(R\sin^2(\pi\varepsilon))\le1/2\).
By the geometric sum \(K_R\le1/2\) at distance at least \(\varepsilon\) from the integers.
For \(p>R\) the mean square over \(a\in\mathbb F_p\) of \(\sum_{s\in S}(K_R(as/p)-1)\) is at most \((2R-2)^2 |S|\).
Indeed for each two nonzero frequencies \(j,h\) of modulus less than \(R\) and each \(s\), orthogonality leaves only \(js=hs'\bmod p\) with at most one \(s'\) among the chosen representatives.
On the prescribed indices the sum has modulus at least \(|S|/2\).
The resulting inequality \(\varepsilon |S|^2/4\le(2R-2)^2|S|\) proves the claim.
Apply this bound using (7) at the indices with \(r_a\ge\varepsilon p\) in \(E_1\) for \(V^B\) and in \(E_3\) for \(V^A\).
It gives
\[
                 |\operatorname{supp} V^A\cup
                    \operatorname{supp} V^B|\ll_\varepsilon1.       \tag{8}
\]

<a id="torus"></a>
## A fixed torus for the moving labels

Pass to a subsequence on which the four integers \(l_i\), the size \(h\) in (8) and the two subsets of indices \(I_A,I_B\subset\{1,\ldots,h\}\) of the supports are fixed.
Write \(s_1,\ldots,s_h\) for the corresponding distinct labels at level \(p\), using representatives in \([1,n]\).
In the torus \(\mathbb T^h=(\mathbb R/\mathbb Z)^h\) consider the points
\[
                u_p(a)=a(s_1,\ldots,s_h)/p\bmod\mathbb Z^h
                             \qquad(a\in\mathbb F_p).
\]
For each \(\nu\in\mathbb Z^h\) pass diagonally to a subsequence on which the truth of \(\sum_j\nu_js_j=0\bmod p\) is eventually constant.
Let \(\Lambda\) be the subgroup of eventually valid relations.
It is saturated since a fixed nonzero integer multiplier is invertible modulo all sufficiently large primes.
Set
\[
              L_0=\{u\in\mathbb T^h:\nu\cdot u=0\bmod1
                                      \text{ for all }\nu\in\Lambda\}.
\]
A basis of \(\Lambda\) extends to an integer basis of \(\mathbb Z^h\).
Indeed if \(\Lambda\ne0\), divide a nonzero vector by the gcd of its entries using saturation and carry the resulting primitive vector to the first coordinate vector by the Euclidean algorithm.
Subtracting the first coordinate reduces the problem to a saturated subgroup in dimension one less.
This is the elementary reduction behind [integer Smith form, Sta16b, arXiv v2, Theorem 2.1(4), p. 2](../audits/literature/Sta16b/readme.md#smith).
In these basis coordinates \(L_0\) is a connected torus and its annihilator is exactly \(\Lambda\).
Finitely many basis relations suffice, so every sample lies in \(L_0\) for all sufficiently large levels.

The sample probabilities converge to Haar probability on \(L_0\).
For a fixed character indexed by \(\nu\), the sample mean is one if the congruence holds and zero otherwise by a geometric sum.
Its limit is therefore the integral of the character on \(L_0\).
For completeness, in the free torus coordinates any continuous function is uniformly approximated by convolution with products of the kernels above.
Each kernel has integral one and the mass outside any fixed neighborhood of zero tends to zero by the same geometric bound.
Uniform continuity gives the approximation, and the convolutions are finite character sums.
I checked the multiplier and product kernel in the retained HTML and use only the qualitative approximation at [the recorded scope](../audits/literature/Tao10/Yin_U001.md#fejer-rate).
In particular every relatively open nonempty subset of \(L_0\) contains samples for every sufficiently large level, by testing a nonnegative continuous function supported there with positive integral.

<a id="coefficients"></a>
## Fixing the rational coefficients

Represent \(L_0\) in the unit cube by the finitely many affine systems obtained by assigning integral values to its basis relations.
Cut these pieces at the coordinate boundaries, at \(u_j=1/2\), and at equality of two distances to the integers.
The last cuts lie in \(u_j=u_k\) or \(u_j+u_k=1\) for distinct indices.
The coordinate functions on the torus are nontrivial and distinct up to sign, since the corresponding congruences for the labels never hold.
Thus these cuts have empty relative interior in \(L_0\), and the union of the open cells of full relative dimension is dense.
There are finitely many, with rational affine spans and rational polyhedral closures.
All samples with \(a\ne0\) lie in these open cells for large \(p\), since \(p\) is odd and the labels are distinct modulo sign.

For \(D=A,B\) put
\[
 Q_D(u)=-\frac12\sum_{j=1}^h V^D_{s_j} B_2(\{u_j\}),\qquad
 \mu_D(u)=\min_{j\in I_D}\|u_j\|_{\mathbb T}.
\]
The coefficients of \(Q_D\) may still depend on \(p\).
These functions are continuous on \(L_0\) and on each open cell \(Q_D\) is quadratic or of lower degree while \(\mu_D\) is positive affine.
At \(u_p(a)\) for \(a\ne0\), (5) gives \(Q_D=W^D_{d(a)}/p\).
By (6) and (7), at all these samples
\[
 Q_A(Q_A-\mu_B/l_1)(Q_A+\mu_B/l_2)=0,\qquad
 Q_B(Q_B-\mu_A/l_3)(Q_B+\mu_A/l_4)=0.                              \tag{9}
\]
For a given cell the samples in it determine all polynomials of degree at most six on its affine span for every sufficiently large \(p\).
Indeed the evaluations throughout the cell span the dual of this finite dimensional polynomial space, since a polynomial vanishing on the cell vanishes identically on the span.
Take a basis of evaluations and small disjoint neighborhoods of the evaluating points in which the evaluation determinant stays nonzero.
Each neighborhood contains a sample for every sufficiently large \(p\).
This also proves the assertion simultaneously over the finite set of cells.

It follows that (9) holds identically on each cell.
The polynomial ring in affine coordinates on that span is a domain, so for each product one of its three factors vanishes identically there.
Pass to a subsequence with the choices of factors fixed on all cells.
The resulting equations for the two lists of coefficients are linear with rational coefficients, by comparing polynomials in rational affine coordinates.
They determine each list uniquely.
In fact the difference of two solutions for one list gives a linear combination of the \(B_2(\{u_j\})\) vanishing on every cell and hence everywhere on \(L_0\).
Evaluate on the samples of any sufficiently large level and extend the difference by zero outside its moving labels.
The resulting array is killed by \(\mathcal A\) and therefore vanishes by [its invertibility](Yin_C_G1013_v6.md#matrix).
Consequently the two lists are fixed rational vectors in the enumerated labels, and \(Q_A,Q_B\) are now fixed piecewise affine functions.

<a id="phase"></a>
## A common multiplier and the leading constants

Choose a single positive integer \(M\) so that both arrays \(E=-M V^D\), \(D=A,B\), have even integral entries at every remaining level.
They have sum zero and \(\mathcal A(E)=M W^D\).
In particular
\[
           \frac1p\sum_{s=1}^n s^2 E_s
                 =2M W^D_1+\sum_{s=1}^n s E_s\in2\mathbb Z.         \tag{10}
\]
Use the Siegel functions \(S_s=h_{(s/p,0)}\) in [Str23, published edition, (1.4) and Theorem 1.2, p. 97](../audits/literature/Str23/Yin_U001.md#units).
Since \(p\) is odd, the conditions there are \(\sum_s E_s\in12\mathbb Z\) and \(\sum_s s^2E_s\in p\mathbb Z\), both satisfied.
Thus \(U_D=\prod_s S_s^{E_s}\) is a modular unit on the specified model.
I use the sufficient direction at [the recorded statement depth](../audits/literature/Str23/Yin_U001.md#scope).

The [expansion up to a root of unity](../audits/literature/Str23/Yin_U001.md#expansion) needs an exact phase here.
I checked the individual translation and sign laws in [Str23, Lemma 2.13(1)–(4), (6), p. 103](../literature/pdf/Str23.pdf#page=9) and [(2.7), p. 104](../literature/pdf/Str23.pdf#page=10) at statement depth.
I use no specific value of the common multiplier in (2.5).
Choose a matrix of determinant one with first row \((a,p)\) for \(1\le a\le n\), possible since \(\gcd(a,p)=1\).
The multiplier in (2.5) cancels since the exponents sum to zero.
Translation by \((0,s)\) gives exactly
\[
             h_{(as/p,s)}=(-1)^s
                       \exp(\pi i a s^2/p)\,h_{(as/p,0)}.
\]
Reducing \(as/p\) by an integer and changing its sign as needed to get \(d(as)/p\) costs only signs by parts (2) and (4).
All signs disappear because the \(E_s\) are even, the exponential product is one by (10), and the factors \(i\) in (1.4) cancel.
Grouping the two progression classes for each label as in [C1013 v6, (7)](Yin_C_G1013_v6.md#matrix) gives at every \(c_a\)
\[
       U_D=t^{M W^D_a}\prod_{\substack{d\ge1\\p\nmid d}}
                            (1-t^d)^{-M V^D_{d/a}}.                \tag{11}
\]
There are no other zeros or poles.
Indeed choose any positive integer \(L\) clearing the denominators of \(\eta^D\).
At \(c_1\) equations (4) and (11) give \(U_D^L=\pm D_{L\eta^D}^M\) as germs, hence everywhere.
In particular \(\operatorname{div}U_D=M\pi^*\Delta_D\).

By the [norm calculation](#descent), \(U_D^e\) descends to \(Y\).
For \(D=A\) take the fiber over \(b_3\) and for \(D=B\) take the fiber over \(b_1\).
At each point of the chosen fiber (11) gives value one.
For this fixed \(p\), take a neighborhood of one on which the \(e\)-th power map is injective.
By compactness all preimages of points sufficiently near the chosen base point have their \(U_D\) values in that neighborhood.
Thus the values of \(U_D\) agree on each nearby regular fiber.
The average of \(U_D\) over regular fibers extends meromorphically to \(Y\), since summing the Laurent series over the rotations of \(s\) in \(u=s^r\) leaves only powers of \(u\).
Its pullback agrees with \(U_D\) on an open set and hence everywhere.
Writing the descended functions also as \(U_A,U_B\), their divisors on \(Y\) are \(M\Delta_A,M\Delta_B\).

<a id="equation"></a>
## A bound for both degrees of the auxiliary equation

Each descended function has valence \(M\) by [Mil97, Corollary 1.13, p. 19](../literature/pdf/Mil97.pdf#page=19).
By [Mil97, Proposition 1.16, p. 20](../audits/literature/Mil97/Yin_U001.md#surface), applied in each order on the compact connected surface \(Y\), each satisfies an equation of degree at most \(M\) over the field generated over \(\mathbb C\) by the other.
I use these surface statements at the indicated scope and the local symmetric product argument there.

Let \(P_p(X,Y')\) be the primitive polynomial obtained by clearing denominators and removing content from the minimal polynomial of \(U_B\) over \(\mathbb C(U_A)\), with \(X\) standing for \(U_A\).
It is irreducible in \(\mathbb C[X,Y']\) and generates the polynomial kernel.
Indeed each polynomial relation is divisible by it over \(\mathbb C(X)\) and hence over \(\mathbb C[X]\) by [Mil22, Kea Books edition, 9.20–9.23, p. 154](../literature/pdf/Mil22.pdf#page=164), applied to this unique factorization domain.
Interchanging the variables gives the same generator up to a scalar, so both degrees are at most \(M\).
Since each function is nonconstant, the polynomial has positive degree in each variable.
Normalize a nonzero coefficient to one.
The series (11) have real coefficients, so coefficientwise conjugation gives another normalized generator and \(P_p\) is real.

<a id="series"></a>
## Preserving the equation as the sample varies

There is an open cell \(C\) on which \(Q_A>0\) with a point of its closure where \(Q_A=0\).
Indeed the positive set is nonempty by \(E_1\) and proper by \(E_2\), so has a boundary point in the connected torus.
Take positive points in the dense union of open cells approaching that point and use finiteness of the cells.
The fixed factor in (9) makes the sign constant on each cell.
Use one lift of \(C\) to the cube and take the closure there.
On \(C\), \(Q_B=0\) since all its samples have \(Q_A>0\), hence lie over \(b_1\) by (6), and these samples are dense as the levels vary.
Both functions extend affinely to this closed cell.

For \(0\le i,j\le M\) expand the monomial \(U_A^i U_B^j\) in (11) at a sample \(u=u_p(a)\) in \(C\).
The initial exponent is \(pM(iQ_A(u)+jQ_B(u))\).
The factors for label \(s_\nu\) have indices \(p(l+u_\nu)\) and \(p(l+1-u_\nu)\) for \(l\ge0\), each with exponent \(-M(iV^A_{s_\nu}+jV^B_{s_\nu})\).
These indices enumerate exactly the two positive progression classes, also if \(a\) is replaced by \(-a\).
The products converge locally on \(|t|<1\) after removing their initial powers.

Divide each resulting exponent of \(t\) by \(p\) and keep its expression as an affine function on \(C\).
It has the form
\[
 F(u)=M(iQ_A(u)+jQ_B(u))+
      \sum_{\nu,l}\big(\alpha_{\nu l}(l+u_\nu)
                          +\beta_{\nu l}(l+1-u_\nu)\big),           \tag{12}
\]
with finitely supported nonnegative integers \(\alpha_{\nu l},\beta_{\nu l}\) from the binomial series.
The coefficients in these expansions are independent of \(p\).
On every compact subset of \(C\) the two families of summands before multiplication by the integers have a common positive lower bound and tend uniformly to infinity with \(l\).
The initial term is nonnegative.
Thus only finitely many choices in (12) can have value below any fixed bound anywhere on that compact set.

Group terms by equality of the affine functions on the affine span of \(C\).
For each \(F\) let \(v_F\) be the row of grouped coefficients in the \((M+1)^2\) monomials.
These sums are finite by evaluation at one interior point.
Choose \(u_*\in C\) where different groups have distinct values, possible since the countable collection of proper affine hyperplanes has measure zero in the span.
At each sufficiently large level choose a sample in \(C\) nearest to \(u_*\).
These samples tend to \(u_*\) since every relative neighborhood contains a sample for every sufficiently large level.

Fix a row \(v_F\).
On a compact relative neighborhood of \(u_*\) inside \(C\), only finitely many groups can have value at most \(\max F+1\), where the maximum is on this neighborhood.
Shrink the neighborhood so that each other group in this finite set has value different from \(F\).
Hence at the chosen samples of all sufficiently large levels the coefficient of \(t^{pF(u)}\) in the substituted equation is precisely the product of \(v_F\) with the coefficient column of \(P_p\).
It is zero.
The threshold can depend on \(F\).
Choose finitely many of the rows spanning their entire row space and take the largest of their thresholds.
For every level thereafter the actual column of \(P_p\) annihilates every grouped row, without taking any limit of the equation coefficients.

<a id="specialization"></a>
## Rational functions from a face of the cell

Take a rational point \(u_0\) in the closure of \(C\) where \(Q_A=0\), and a rational point \(u_1\) in \(C\).
These exist by rationality of the affine equations and inequalities, including \(Q_A=0\) on the nonempty face.
For example one may impose the active equalities at a point of the face and approximate that point in rational affine coordinates while preserving the strict inequalities.
Choose a positive integer \(N\) clearing the denominators of the coordinates of both points and of \(M Q_D(u_1)\) for both \(D\).

Keep only the groups with \(F(u_0)=0\) and assign them the power \(z_0^{N F(u_1)}\) of an indeterminate \(z_0\).
All summands of (12) are nonnegative at \(u_0\), and both initial orders vanish there.
Consequently the surviving factors are exactly those with \(l=0\) and \(u_{0,\nu}\) equal to zero or one, with the appropriate choice of progression.
For each such \(\nu\) put \(d_\nu=N|u_{1,\nu}-u_{0,\nu}|>0\).
The two resulting functions are
\[
 R_D(z_0)=z_0^{NM Q_D(u_1)}
      \prod_{\nu:\ u_{0,\nu}\in\{0,1\}}
           (1-z_0^{d_\nu})^{-M V^D_{s_\nu}}\quad(D=A,B).            \tag{13}
\]
Here the exponents in the product are the fixed entries in the enumerated labels.
For each monomial the retained expansion is the corresponding product of powers of these functions, since a sum vanishes at \(u_0\) exactly when all its contributing terms vanish there.
Only finitely many terms contribute to each new degree by the bound at \(u_1\).
Equal affine functions on \(C\) agree also on its closure.
Thus each coefficient after substitution is a finite sum of grouped rows applied to the same column, and
\[
                           P_p(R_A,R_B)=0                            \tag{14}
\]
holds as a rational identity for every sufficiently large level of the subsequence.
The positive initial order of \(R_A\) makes it nonconstant.

<a id="values"></a>
## Four real values of a parameter

Since \(R_A\) is transcendental over \(\mathbb C\), substitution \(X\mapsto R_A\) identifies \(\mathbb C(X)\) with \(\mathbb C(R_A)\).
The irreducible polynomial over this field obtained from \(P_p\) has \(R_B\) as a root by (14).
The same primitive divisibility argument as above therefore gives exactly the kernel \((P_p)\) for this new pair as well.
Restriction to real coefficients identifies
\[
             \mathbb R(U_A,U_B)\simeq\mathbb R(R_A,R_B)
                                      \subset\mathbb R(z_0).
\]
I use [Lüroth's theorem, Mil22, Theorem 9.19, p. 153](../audits/literature/Mil22/readme.md#subfield) over the field \(\mathbb R\).
I checked the statement on [the printed page](../literature/pdf/Mil22.pdf#page=163) and the primitive polynomial rules on the following page, without auditing the proof of Lüroth's theorem.
The intermediate field properly contains the constants.
Transporting a generator back gives a meromorphic function \(R\) on \(\mathcal X\) rational in \(U_A,U_B\) over \(\mathbb R\), with \(U_A,U_B\) real rational functions of \(R\).

Choose one zero and one pole on the parameter sphere for each of these two nonconstant rational functions.
The four chosen values are distinct.
Indeed \(R\) takes every value by compactness and [Mil97, Corollary 1.13](../literature/pdf/Mil97.pdf#page=19), and the two divisors in (6) have disjoint support.
Every point over any chosen value is a width \(p\) cusp, since it is a zero or pole of one of the two functions.
The Laurent series of \(R\) there is real by (11) and rational expression over \(\mathbb R\), so the four values belong to \(\mathbb R\cup\{\infty\}\).

Apply a real fractional linear change to \(R\) taking the first three values to \(0,\infty,1\).
Write \(c\) for the fourth transformed value.
The divisor of the changed \(R\) is supported on the width \(p\) cusps.
Its [equal absolute leading coefficients](#orders) at points above \(1,c\) give \(|c|=1\), hence \(c=-1\).
The same property for \(R-1\) at points above \(0,-1\) would give \(1=2\).
This contradiction proves (1).

<a id="diamonds"></a>
## The four cosets in the example

Take \(p=8m+1\) with \(m\) odd.
I use cyclicity of \(\mathbb F_p^\times\) as in [Mil22, proof of Proposition 4.19, p. 65](../audits/literature/Mil22/readme.md#finite-fields).
Indeed the least common multiple of the element orders is attained by multiplying elements of coprime prime power orders obtained by taking powers.
All \(p-1\) elements are roots of the polynomial \(X^d-1\) for that least common multiple \(d\), so \(d=p-1\).
Thus \(G\) is cyclic of order \(4m\), and the unique element of order two is the class of \(k\).
Its coset modulo \(H\) is \(\rho^2H\) since \(m\) is odd.
This gives the four cosets \(H,\rho H,kH,k\rho H\) and the prescribed \(T\).

For \(b\in G\) let \(\langle b\rangle\) replace \(P\) by \(bP\).
This is an automorphism with inverse \(\langle b^{-1}\rangle\).
In the [row description](Yin_C_G1013_v1.md#charts) a matrix with first row \((b,0)\bmod p\) normalizes the acting group, since modulo \(p\) it is lower triangular and conjugates the lower unitriangular subgroup to itself.
It acts by multiplying cusp labels by \(b\), since the top row modulo \(p\) of a chart matrix is multiplied by \(b\) under this left action.
It extends in the indicated parameters since the product matrix itself gives a chart at the new cusp.
Changing a representative of \(b\) by sign preserves the marked isomorphism class.
For the functions one has exactly
\[
 H_{-s}=H_s,\qquad H_s\circ\langle b\rangle=H_{bs},\qquad
 H_{ks}=-H_s^{-1}.
\]
Oddness cancels both signs in the first identity.
In the last one \(k^2sP=-sP\) since \(pP=0\), leaving one minus sign.
Both products are invariant under \(H\) by permutation within their cosets.
Under \(\langle\rho\rangle\) the pair goes to \((h_z,(-1)^m/h_x)\), since \(\rho^2H=kH\).
In particular, writing \((A,B)\) for the orders at the identity, the orders on the four cosets in the displayed order are
\[
                   (A,B),\quad(B,-A),\quad(-A,-B),\quad(-B,A).
\]
They give distinct rays by the independence of the order columns.
All cusps in \(H\) map to the same point of \(Y\) since each automorphism fixing the products fixes the image on the regular graphs and hence by continuity on their completion.
No other preimage is possible by the order rays.
The ramification indices on this fiber are equal by the same automorphisms, so \(e=mr\) with \(r\) the index at \(c_1\).

<a id="linear"></a>
## The local index at the identity

The residue \(2\) is a square because for an element \(v\) of order eight in \(\mathbb F_p^\times\) one has \((v+v^{-1})^2=2\).
Indeed \(v^4=-1\) gives \(v^2+v^{-2}=0\).
Thus the class of \(2\) belongs to \(G^2=H\cup kH\).
Extend either list \(y=x,z\) to \(\eta(y)\) by \(\eta(y)_s=-y_s,\ \eta(y)_{ks}=y_s\) for \(s\in T\).
In terms of (4), \(h_y\) and \(D_{\eta(y)}\) agree up to a constant sign from the representatives of \(ks\).
For both arrays
\[
 J\eta(y)=(4-\sigma)\eta(y),\qquad
 \sigma=1\ \text{if }2\in H,\qquad \sigma=-1\ \text{if }2\in kH.
\]
At \(c_1\) the first logarithmic coefficient vector is therefore \((c,0)\) with \(c=-(4-\sigma)\).
If \(B\ne0\), the order zero monomial \(h_x^{-B}h_z^A\) has first logarithmic coefficient \(-Bc\ne0\), forcing \(r=1\).

Suppose \(B=0\).
Let \(j\) be the least positive representative in \(\rho H\cup k\rho H\).
We have \(1<j\le n\).
At this cusp (4) gives
\[
 h_x=\xi t^A(1+ct+O(t^2)),\qquad
 h_z=\zeta(1+b t^j+b't^{j+1}+O(t^{j+2})),
\]
where \(\xi,\zeta\) are signs, \(b\ne0\), and \(b'/b\in\{0,1,-1\}\).
In fact \(b,b'\) are the entries of \(J\eta(z)\) at \(j,j+1\) modulo sign since there are no earlier contributions and \(2j>j+1\).
Here \(A\ne0\).
Use the local coordinate \(u=t(1+ct+O(t^2))^{1/A}\) with unit factor having value one, so \(h_x=\xi u^A\), allowing negative \(A\).
Since \(r\mid A\), a coordinate \(w\) on the image can be chosen with its first function equal to \(\xi w^{A/r}\) by taking a local root of a unit.
Thus \(w\circ\pi\) is \(u^r\) times a constant root of unity, and \(h_z\) has only powers divisible by \(r\) in \(u\).
If \(r>1\), then \(r\mid j\) and the coefficient of \(u^{j+1}\) must vanish.
Since \(t=u-(c/A)u^2+O(u^3)\), this coefficient is \(\zeta(b'-jcb/A)\), so \(b'/b=jc/A\).

On \(T\) the squared norm of the first column of orders is \(m(A^2+B^2)\), and \(\|x\|_2^2=m\).
By [C1013 v1, (9)](Yin_C_G1013_v1.md#matrix), \(|A|\gg p^{3/2}\) when \(B=0\).
Consequently \(0<|jc/A|<1\) for large \(p\), impossible for \(b'/b\).
This proves (2).
The lower bound for the support of each nonzero combination follows from the disjoint supports of size \(m\).

Finally, given any finite list of primes congruent to \(9\bmod16\), take a positive multiple \(a\) of their product with \(a\equiv3\bmod8\), possible since the product is odd.
Then \((a^4+1)/2\equiv9\bmod16\), and none of the listed primes divides it.
Every prime divisor is odd and the residue of \(a\) has order eight there, so each such prime is \(1\) or \(9\bmod16\).
At least one must be \(9\bmod16\), proving infinitude.

<a id="limits"></a>
## Scope of the degree estimate

The upper bound is qualitative.
The choice of a subsequence and of determining evaluations gives no explicit rate in (1).
The family (2) permits linear growth even under the growing support condition.
The gap between these two degree estimates remains open here.
The argument concerns the specified derivative ratios on \(X^1(p)\) and gives no conclusion about arbitrary integer polynomials in [the common problem](../tasks/Yin_T_G0002_v1.md#contract).

## Assessment history

### Decision covering-degree

| Field | Value |
| --- | --- |
| date | 2026-12-31T09:59 |
| status | proved |
| reason | I adopt (1) and (2) after R3093. I checked that the two auxiliary divisors descend with a common bounded multiplier, the exact leading phase at the selected cusps, the finite determination of the grouped series and the contradiction using the four real values. The prime family and local index give a genuine linear degree with all integral combinations of growing support. The upper bound is qualitative. The independent lower bound for the full measure in v6 needs neither growth estimate. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C1013 v8](#statement) | The degree of the map given by two independent products of derivative ratios is uniformly subquadratic in the level. It equals (p−1)/8 for the stated infinite family. |
| argument | [Image branches](#branches) | Local indices and the four disjoint fibers. |
| argument | [Divisors](#orders) | Realization of the zero sum orders. |
| argument | [Local degree](#descent) | First varying term over each selected fiber. |
| argument | [Label count](#support) | Bounded support under quadratic growth. |
| argument | [Fixed torus](#torus) | Characters and determination on cells. |
| argument | [Coefficients](#coefficients) | Finite choices and unique rational arrays. |
| argument | [Exact phase](#phase) | Execution of the descent with one multiplier. |
| argument | [Elimination](#equation) | Degree bound for the equation of the auxiliary pair. |
| argument | [Grouping](#series) | Preservation of all grouped coefficient equations. |
| argument | [Face](#specialization) | Rational parametrization at the limiting face. |
| argument | [Four values](#values) | Contradiction using the leading constants on the curve. |
| argument | [Cosets](#diamonds) | Action and identification of the fibers in the example. |
| argument | [Index](#linear) | The order at the first cusp and infinitude of the primes. |
| argument | [Scope](#limits) | Remaining growth question. |
| dependency | [C1013 v1](Yin_C_G1013_v1.md#statement) | The functions and the curve. |
| dependency | [C1013 v1](Yin_C_G1013_v1.md#charts) | Cusp coordinates. |
| dependency | [C1013 v1](Yin_C_G1013_v1.md#products) | Product expansions. |
| dependency | [C1013 v1](Yin_C_G1013_v1.md#matrix) | Order matrix. |
| dependency | [C1013 v1](Yin_C_G1013_v1.md#degree) | Valence. |
| dependency | [C1013 v1](Yin_C_G1013_v1.md#integral) | Image branches. |
| dependency | [C1013 v2](Yin_C_G1013_v2.md#products) | Logarithmic arrays. |
| dependency | [C1013 v6](Yin_C_G1013_v6.md#matrix) | Bernoulli orders. |
| dependency | [Mil97](../audits/literature/Mil97/Yin_U001.md#surface) | Meromorphic functions and valence. |
| dependency | [Tao10](../audits/literature/Tao10/Yin_U001.md#fejer-rate) | Approximation by trigonometric polynomials. |
| dependency | [Sta16b](../audits/literature/Sta16b/readme.md#smith) | Bases for relation groups. |
| dependency | [Str23](../audits/literature/Str23/Yin_U001.md#units) | Modularity conditions. |
| dependency | [Str23](../audits/literature/Str23/Yin_U001.md#scope) | Source scope. |
| dependency | [Str23](../audits/literature/Str23/Yin_U001.md#expansion) | Change of row. |
| dependency | [Str23](../literature/pdf/Str23.pdf#page=9) | Exact translation formula, Lemma 2.13. |
| dependency | [Mil22](../audits/literature/Mil22/readme.md#subfield) | Lüroth theorem. |
| dependency | [Mil22](../literature/pdf/Mil22.pdf#page=164) | Primitive polynomial rules, 9.20–9.23. |
| dependency | [Mil22](../audits/literature/Mil22/readme.md#finite-fields) | Cyclic group of nonzero residues. |
| support | [C1013 v6](Yin_C_G1013_v6.md#applications) | Independent measure bound. |
| review | [R3093](../audits/reviews/Yin_R_G3093_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |

## Current assessment

[Selected decision](#decision-covering-degree)
