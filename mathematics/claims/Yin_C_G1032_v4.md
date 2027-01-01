---
author: Yin
---

# Integral inverse branches of a rational map with prescribed branch values

<a id="origin"></a>
## Counting sheets above zero

At 2027-01-01T16:20 UTC I began developing this proof draft for Sheng Yin from the inverse branch construction I proposed for [S97](../strategies/Yin_S_G0097.md#mechanism) under the [individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) of the [common Lehmer problem](../tasks/Yin_T_G0002_v1.md#contract).
The [radical argument](Yin_C_G1032_v1.md#statement) and its [test at two successive prime powers](Yin_C_G1032_v2.md#statement) constrain characters in abelian extensions.
Here we let the degree of a rational map grow and use the fact that a circuit about a simple branch value moves just two inverse branches.
We combine the [meridian construction for the cubic](Yin_C_G1033_v2.md#paths) with the [determinant comparison over a number field](Yin_C_G1032_v1.md#capacity).
The arithmetic question is how many points of a single fibre admit an integral inverse after normalization.

<a id="statement"></a>
## A finite test at each point and a bound for their number

Let \(K\) be a number field with ring of integers \(\mathcal O_K\).
Let \(R\) be a rational map of degree \(n\ge2\) between projective lines over \(K\), with target coordinate \(X\).
Suppose the fibre over zero consists of \(n\) distinct \(K\)-points.
For a point \(i\) of this fibre choose another point \(j\) in the fibre.
Use the source coordinate \(T\) taking \(i\) to zero and \(j\) to infinity, scaled so that the derivative of the map at \(T=0\) is one.
In this coordinate write
\[
 R_i(T)=\frac{T A_i(T)}{B_i(T)},\qquad
 A_i(0)=B_i(0)=1,\qquad
 \gcd(A_i,B_i)=1,\qquad
 \deg A_i=n-2,\quad \deg B_i=n .
\]
Write \(T_i(X)\in XK[[X]]\) for the inverse at \(i\), with \(T_i'(0)=1\).
For \(D=\mathcal O_K\) or \(D=\mathcal O_{K,\mathfrak p}\) at any finite prime \(\mathfrak p\), set \(\mathcal F_D=\operatorname{Frac}(D[[X]])\subset K((X))\).
Then
\[
 \boxed{\quad T_i\in\mathcal F_D
 \ \Longleftrightarrow\ T_i\in D[[X]]
 \ \Longleftrightarrow\ A_i,B_i\in D[T].\quad}                       \tag{1}
\]
The test is independent of \(j\) and persists in both directions under finite extension of the number field, locally at any prime above the given one.
Membership in \(\mathcal F_D\) is invariant under every fractional linear change of source coordinate over \(K\), allowing Laurent expansions.
Call \(i\) integral if (1) holds for \(D=\mathcal O_K\).
For a common nonzero integer denominator of the two polynomials, only the primes dividing that denominator require a local test.

Suppose now that each branch value of \(R\) has exactly one point of local degree two above it and all other points there have local degree one.
Then (1) is also equivalent to
\[
                 K(T_i(X))\cap\mathcal F_D\ne K(X).                  \tag{2}
\]
In particular, (1) holds if some \(F\in K(T)\) satisfies \(F(T_i(X))\in D[[X]]\setminus K(X)\).

Use natural logarithms and the [integral normalization of Den09, arXiv:0905.0604v1, Section 1, pp. 1–2](../audits/literature/Den09/Yin_U001.md#mahler-measure).
With \(d\lambda=d\theta/(2\pi)\) on the unit circle, the [one-variable formula](../audits/literature/Den09/Yin_U001.md#root-formula-scope) for a nonzero polynomial is
\[
 m\left(c\prod_k(X-z_k)\right)
 =\int\log\left|c\prod_k(X-z_k)\right|\,d\lambda
 =\log|c|+\sum_k\log\max(1,|z_k|).
\]
The root sum follows from [Hay59, TIFR electronic edition, Part I, Section 1.2, pp. 3–4, (1.2)](../audits/literature/Hay59/Yin_U001.md#hay59-u001) after removing any monomial at zero.
It counts multiplicities and allows zeros on the circle.

Let \(P\in\mathbb Z[X]\) be monic, irreducible and reciprocal of degree \(d\), with \(P(0)=1\), roots \(\Omega\) and \(\mu=m(P)>0\).
Suppose every positive power of a root has degree \(d\).
Set
\[
 P_a(X)=\prod_{x\in\Omega}(1-x^aX),\qquad D_0=P_2P_4,\qquad
 u_x=\log|x|,\quad E=\sum_{x\in\Omega}u_x^2,\quad
 E_+=\sum_{x\in\Omega}(u_x)_+^2,\qquad w_+=\max(w,0).
\]
Take \(H\in\mathcal O_K[X]\) of degree \(N\ge1\) with \(H(0)=0\).
Assume \(D_0(H(X))\) is squarefree and its zeros are precisely all branch values of \(R\), with the simple branching above and no branching at infinity.
Then \(n=Nd+1\).

Mark any set \(I\) of \(s\) distinct integral points in the fibre over zero.
For an embedding \(\sigma:K\hookrightarrow\mathbb C\), let \(\Lambda_\sigma\) consist of the reciprocals of the zeros of \(D_0(H^\sigma(X))\).
For \(p\in\Lambda_\sigma\) use the [based meridian](#paths) around \(1/p\) acting on the points of the fibre of \(R^\sigma\) over zero.
For each \(i\in I\) select on each ray in the \(z=1/X\) plane the outermost \(p\) whose meridian moves \(\sigma i\), omitting the ray if there is none.
Write \(S_{i,\sigma}\) for the selected points and put
\[
 K_{i,\sigma}(t)=\{|z|\le e^{-t}\}\cup\bigcup_{p\in S_{i,\sigma}}[0,p],
 \qquad g(w)=2\log\cosh(w_+/2).
\]
For \(t\ge0\), \(T_i^\sigma(1/z)\) has a single-valued holomorphic continuation throughout the exterior of \(K_{i,\sigma}(t)\), including infinity.
With equal weight on all embeddings, counting both members of each complex pair, we have
\[
 0\le \mathbb E_\sigma\log\operatorname{cap}K_{i,\sigma}(t)
 \le -t+\mathbb E_\sigma\sum_{p\in S_{i,\sigma}} g(t+\log|p|).       \tag{3}
\]
In particular, for \(t>0\),
\[
 s\le \mathcal B_H(t):=\frac2t\,\mathbb E_\sigma
                       \sum_{p\in\Lambda_\sigma} g(t+\log|p|),
 \qquad
 \mathcal B_H(t)\ge\mathcal B_{X^N}(t)\ge\mathcal B_X(Nt).            \tag{4}
\]
The right sides use just the indicated lists of points and can be compared without maps realizing the other lists.

For \(H=X^N\) we obtain
\[
 \boxed{\quad s^2\le40dE\le80d\mu^2,\qquad
              (s-6\mu)_+^2\le40dE_+ .\quad}                         \tag{5}
\]
These estimates allow all positive integers \(N\), including even \(N\).
For the [degree-ten example](#example) one has \(s\le4\) for all these \(N\) and \(s\le3\) for \(N=1\).

<a id="coordinates"></a>
## Choice of coordinate on the source

A coordinate with the two specified values exists over \(K\) and is unique up to scaling.
The zero at \(i\) is simple, so multiplying the coordinate by the current derivative gives derivative one.
The simple zero at \(j\) makes the numerator degree exactly one less than the denominator degree in a reduced fraction.
This gives the asserted degrees and the normalization at zero.
Solving coefficient by coefficient gives \(T_i\), and at every complex embedding the local analytic inverse has this Taylor expansion.

Since \(K(X)\subseteq\mathcal F_D\), any invertible fractional linear change over \(K\) preserves membership of the inverse in \(\mathcal F_D\) in both directions.
A denominator cannot vanish identically on a nonconstant inverse, even when it vanishes at zero.
Thus the fraction field condition makes sense independently of the source coordinate.
Coefficient integrality itself requires care with the normalization, since even \(T_i(X)/2\) has linear coefficient \(1/2\).

<a id="local"></a>
## From a formal denominator to integral coefficients

Fix a finite prime and use \(D=\mathcal O_{K,\mathfrak p}\) with residue field \(k\).
Write \(A=A_i\), \(B=B_i\), \(Y=T_i(X)\) and let \(b_n\ne0\) be the leading coefficient of \(B\).
Use the integer prime ideal exponent \(v\) as in [BGH21, arXiv:2108.09857v5, Section 2, p. 4](../audits/literature/BGH21/Yin_U001.md#normalization), with \(v(0)=+\infty\).

Suppose \(Y\in\mathcal F_D\).
Choose \(c\in K^\times\) clearing the coefficients of \(A,B\) into \(D\).
The polynomial \(c(XB(T)-TA(T))\) annihilates \(Y\) and has leading coefficient \(L=cb_n X\) in \(T\).
Writing its lower coefficients as \(a_h\in D[X]\), we get
\[
           (LY)^n+\sum_{h=0}^{n-1}a_h L^{n-1-h}(LY)^h=0 .
\]
Thus all nonnegative powers of \(V=LY\) are in the \(D[[X]]\)-span of the first \(n\) powers starting with one.
Clearing their denominators gives a common nonzero \(C\in D[[X]]\) with \(CV^m\in D[[X]]\) for every \(m\ge0\).

Apply the [common denominator argument of C1032 v1](Yin_C_G1032_v1.md#characters).
The first nonzero coefficient \(c_*\) of \(C\) satisfies \(c_*V(0)^m\in D\) for all \(m\), so \(V(0)\in D\).
Expanding \(C(V-V(0))^m\) and removing \(X^m\) shows that the same \(C\) works for \((V-V(0))/X\).
Induction gives \(V\in D[[X]]\), hence \(cb_nY\in D[[X]]\).
The valuations of the coefficients of \(Y\) are bounded below.

Take a coefficient \(b\ne0\) attaining their minimum, which exists by discreteness.
Then \(h=Y/b\in XD[[X]]\) reduces to a nonzero series \(\bar h\) of order \(q\ge1\).
Write \(R_i(bZ)=U(Z)/W(Z)\) by scaling numerator and denominator together so that all coefficients lie in \(D\) and at least one is a unit.
We have
\[
                          \bar U(\bar h)=X\bar W(\bar h).
\]
A nonzero \(J\in k[Z]\) gives \(\operatorname{ord}_X J(\bar h)=q\operatorname{ord}_0 J\) by its lowest nonzero term.
It follows that both reduced polynomials are nonzero and \(q(\operatorname{ord}_0\bar U-\operatorname{ord}_0\bar W)=1\).
Thus \(q=1\), so the linear coefficient \(1/b\) of \(h\) is a unit.
This proves \(Y\in D[[X]]\) without any restriction on ramification of the prime.

<a id="coefficients"></a>
## Recovering the two polynomials

If \(Y\in D[[X]]\), its compositional inverse \(R_i(T)\) is integral by recursion with linear coefficient one.
Consequently \(A/B\in D[[T]]\).
Choose \(C_1,C_2\in K[T]\) with \(C_1 A+C_2 B=1\).
Then \(1/B=C_1(A/B)+C_2\) has coefficient valuations bounded below.

For two nonzero series with this lower bound property, the minimum coefficient valuations add under multiplication.
Indeed divide each by a coefficient of minimum valuation and multiply the two nonzero reductions in \(k[[T]]\).
Both \(B\) and \(1/B\) have constant term one, so their two minima are nonpositive and sum to zero.
Thus \(B\in D[T]\) and \(A=B(A/B)\in D[T]\).
Conversely, integral \(A,B\) give \(Y\in D[[X]]\) by solving \(YA(Y)=XB(Y)\) recursively, since \(A(0)=1\).
This proves (1) locally.

A global formal fraction belongs to each local fraction field.
An element of \(K\) is in \(\mathcal O_K\) exactly when its principal fractional ideal has nonnegative exponents at all finite primes.
Thus the local coefficient tests give (1) globally, with the reverse implication from \(D[[X]]\subset\mathcal F_D\).
A valuation above a given prime restricts to a positive multiple of the valuation at that prime.
This preserves the local coefficient test in both directions, and global integrality of coefficients in \(K\) is intrinsic since it means integrality over \(\mathbb Z\).
Together with the [fraction field invariance](#coordinates) this proves independence of the second point even if it is changed after extending the field.

<a id="fields"></a>
## Simple branching and functions of a single inverse

We use the [Riemann–Hurwitz calculation for the projective line in C944 v11, (3)](Yin_C_G0944_v11.md#orders) for a rational map \(f=U/V\) of degree \(m\ge1\) in characteristic zero.
In this calculation only coprimality and the maximum degree \(m\) are needed.
Indeed \(U'V-UV'\) is nonzero and has degree at most \(2m-2\).
In the coordinate \(w=1/T\), the pair \(w^m U(1/w),w^m V(1/w)\) has derivative determinant \(-w^{2m-2}(U'V-UV')(1/w)\).
At a point of local degree \(e\) the determinant has order \(e-1\), by differentiating \(f\) at a finite value or \(1/f\) at a pole and using the nonvanishing denominator in the chosen chart.
Counting also the order at infinity gives \(\sum(e-1)=2m-2\) over geometric points.

The inverse \(Y=T_i(X)\) is transcendental over \(K\) since \(R_i(Y)=X\).
The [degree and two-generator argument of C977 v1](Yin_C_G0977_v1.md#parameter) gives \([K(Y):K(X)]=n\).
For \(Z\in K(Y)\setminus K(X)\) it also gives \(K(X,Z)=K(J(Y))\) for a rational function \(J\) over \(K\).
Here are the details over the given number field.
For a reduced nonconstant fraction \(U/V\), the polynomial \(U(T)-X V(T)\) is irreducible in \(K[T,X]\) by linearity in \(X\) and coprimality.
It stays irreducible in \(K(X)[T]\) by clearing denominators and taking primitive parts, giving the degree formula.
For the two nonconstant generators \(R_i(Y),Z\) take the gcd in \(K[T,Y]\) of their two cross products \(U(T)V(Y)-V(T)U(Y)\), each with its own reduced presentation.
No factor in one variable alone is possible since at any root of such a factor the two coefficients would vanish together by linear independence of \(U,V\).
Interchanging the variables preserves the gcd up to a scalar.
Over \(K(Y)\) its roots in \(T\) are exactly the images of \(Y\) under embeddings over \(K(X,Z)\), since a simultaneous solution is transcendental over \(K\) and fixes the generators by substitution.
The roots are simple by separability for \(R_i\).
Hence both degrees of the gcd equal \(\ell=[K(Y):K(X,Z)]\), and making it monic in \(T\) gives the minimal polynomial of \(Y\) over \(K(X,Z)\).
Some coefficient \(J(Y)\) is nonconstant and has degree at most \(\ell\) by the degree in \(Y\).
Since \(K(J(Y))\subseteq K(X,Z)\), the degree formula gives
\[
 \ell\le [K(Y):K(J(Y))]=\deg J\le\ell .
\]
Thus \(K(X,Z)=K(J(Y))\).

If \(\ell>1\), then \(R_i=f\circ J\) with both degrees greater than one, since \(Z\notin K(X)\).
The count above gives a ramification point \(a\) of \(f\).
Every point of \(J^{-1}(a)\) is ramified for \(R_i\) with the same image, since local degrees multiply by substitution of local parameters.
Simple branching would force a single point there with local degree one for \(J\).
This contradicts the total multiplicity \(\ell\) of the fibre, obtained by factoring the corresponding homogeneous form of degree \(\ell\).
Thus \(K(X,Z)=K(Y)\).
Under (2) choose \(Z\) in the intersection outside \(K(X)\).
Then \(Y\in K(X,Z)\subseteq\mathcal F_D\), giving (1).
Conversely, under (1) the intersection contains \(Y\notin K(X)\) since \(n>1\).

<a id="count"></a>
## The prescribed branch values

As in [C1033 v2](Yin_C_G1033_v2.md#germs), each powered list for \(a=2,4\) has \(d\) distinct members by the degree hypothesis.
An intersection would identify two full conjugacy classes with different maximum moduli, since \(\max_{x\in\Omega}|x|>1\).
The \(P_a\) have integer coefficients by symmetry in the roots of the monic integer polynomial.
Thus \(D_0\) has degree \(2d\) with simple zeros.
By assumption \(D_0(H(X))\) has \(2Nd\) distinct zeros, all finite and nonzero.
Each contributes one to the [ramification count](#fields) for \(R\), and these contributions exhaust it.
Hence \(2n-2=2Nd\).
The same branch description holds after every embedding, since the local orders are preserved on extending the embedding to the algebraic points in the fibres.
In particular \(\Lambda_\sigma\) has \(2Nd\) points.

<a id="paths"></a>
## Continuing the marked inverses on a common system of rays

Fix \(\sigma\) and label the \(n\) projective inverse germs at zero by the images of the \(n\) points of the original fibre.
Use the same paths for all labels, before choosing affine coordinates to evaluate these germs.
Away from the branch values the \(n\) distinct local inverses give holomorphic labels in the projective line on a small disk.
They exhaust the fibre by its degree.
Matching on overlaps continues them uniquely along paths, with invariance under fixed-endpoint homotopy by subdividing the homotopy into rectangles inside such disks.
At a branch value \(\xi\), the map near the unique ramified point has the form \(X-\xi=w^2 u(w)\) with \(u(0)\ne0\) in a local coordinate \(w\).
Absorbing a local holomorphic square root of the unit into \(w\) shows that a small circuit exchanges two labels and fixes every other one.

For each ray in the \(X\)-plane through branch values choose one side and a narrow sector disjoint from the other sectors away from zero.
As in [C1033 v2, based meridians](Yin_C_G1033_v2.md#paths), approach \(\xi=1/p\) from zero along a slightly displaced radius on that side and then along the circle of radius \(|\xi|\) towards \(\xi\).
Stop on a small circle about \(\xi\), make one positive circuit and retrace the approach.
Take the circle inside the sector, missing the displaced radius and enclosing no other branch value.
Shrinking these choices on the same side preserves the permutation by deformation.
The resulting permutation \(\tau_p\) of the initial labels is a transposition by transport of the local circuit.
For points inside \(|X|<e^t\) take the small circles inside this disk.

Begin by cutting this open disk on each ray from its first branch value inside the disk out to the boundary.
The remaining domain contracts radially to zero, so each marked projective inverse is single valued there.
At the first point of such a cut, the inverse on the approach side extends across the point exactly when \(\tau_p\) fixes its initial label.
Indeed the transported inverse then passes through an unramified preimage and agrees with the resulting local inverse on the connected small disk slit outwards from the point.
Thus its two sides glue across the point and along the open interval up to the next branch value or the boundary, by continuation in overlapping neighborhoods of compact subintervals.
One can repeat the test there with the same based meridians because all approach paths lie on the originally uncut side and the earlier points have been crossed.
Stop on that ray at the first meridian moving the label.
The construction on other rays preserves these continuations by agreement on their common domain.

Inverting \(X=1/z\) gives precisely the exterior of \(K_{i,\sigma}(t)\), since the first moving point in increasing \(|X|\) corresponds to the outermost moving point in \(|z|\).
Points on or inside the closed \(z\)-disk require no extra slit.
The sole pole of the chosen source coordinate is \(\sigma j\), which maps to \(X=0\).
At that value the continued section takes the value \(\sigma i\ne\sigma j\).
Consequently the section in this coordinate is holomorphic throughout the stated domain, including at \(z=\infty\).
Other labels may have a pole in this coordinate at the base value, which is why the permutations were defined on projective inverses.

Distinct marked points give distinct labels at each embedding, even if some of their separately normalized series agree.
The inclusion \(p\in S_{i,\sigma}\) requires \(\tau_p(\sigma i)\ne\sigma i\).
Hence
\[
                  \#\{i\in I:p\in S_{i,\sigma}\}\le2 .              \tag{6}
\]
This bound concerns one map with all its marked points transported by the same embedding.

<a id="determinants"></a>
## A separate norm for each marked point

Fix \(i\in I\) and write \(T_i(X)=\sum_{k\ge0}f_k X^k\).
By (1) the shifted determinants
\[
                  \Delta_h=\det(f_{r+q+1})_{0\le r,q<h}
\]
are algebraic integers in \(K\).
Infinitely many are nonzero since \(T_i\notin K(X)\).
Here we use [BNZ22, arXiv:2205.02145v3, Section 2.2, pp. 4–6, Corollary 2.3](../audits/reviews/Yin_R_G1074_v1.md#hankel-all-place-whole) over \(K\) for the nonzero series \(T_i/X\), whose determinant with indices \(0,h-1\) in that convention is \(\Delta_h\).
The [moment proof in C1033 v2](Yin_C_G1033_v2.md#capacity) also works over \(K\), since it uses nonsingular linear systems and the recurrence criterion over the coefficient field.

Fix \(t\ge0\).
Take a positively oriented analytic Jordan curve \(\Gamma\) in the exterior of \(K_{i,\sigma}(t)\) with this compact set in the bounded component of its complement.
The continuation just proved gives
\[
       \sigma f_{k+1}=\frac1{2\pi\mathrm i}\int_\Gamma T_i^\sigma(1/z)z^k\,dz
\]
by deformation to a large circle.
Use [C855 v2, (SC6)–(SC7)](Yin_C_G0855_v2.md#argument) on these moments.
Expanding the two Vandermonde determinants and permuting the integration variables gives
\[
 |\sigma\Delta_h|\le
 \frac1{h!}\left(\frac{\operatorname{length}(\Gamma)
              \sup_{\Gamma}|T_i^\sigma(1/z)|}{2\pi}\right)^h
 \max_{z_1,\ldots,z_h\in\Gamma}\prod_{r<q}|z_r-z_q|^2 .
\]
The identity before taking absolute values is the integrated determinant formula of [For19, arXiv:1806.10411v1, p. 2, (1.7)](../audits/literature/For19/readme.md#edition).
By the [capacity conventions in Dim19, arXiv:1912.12545v1, Section 3, pp. 12–13](Yin_C_G0855_v2.md#sources-and-proof-interfaces), the maximum raised to \(1/(h(h-1))\) tends to \(\operatorname{cap}\Gamma\).
The logarithm of the prefactor divided by \(h^2\) tends to zero.
The exterior of \(K_{i,\sigma}(t)\) is simply connected by the radial contraction in the \(X\)-plane.
Taking \(\Gamma\) to be the image of the circle of radius \(r>1\) under the normalized exterior map gives \(\operatorname{cap}\Gamma=r\operatorname{cap}K_{i,\sigma}(t)\) by the leading coefficient formula.
Letting \(r\downarrow1\) after taking the limit superior in \(h\) gives
\[
 \limsup_{\substack{h\to\infty\\ \Delta_h\ne0}}h^{-2}\log|\sigma\Delta_h|
 \le\log\operatorname{cap}K_{i,\sigma}(t).
\]

As in [C1032 v1](Yin_C_G1032_v1.md#capacity), use the same nonzero indices at all embeddings for this fixed \(i\).
The norm is then a nonzero integer, so summing the finitely many bounds gives
\[
 0\le\limsup_{\substack{h\to\infty\\ \Delta_h\ne0}}
       \frac{\log|\mathrm N_{K/\mathbb Q}\Delta_h|}{[K:\mathbb Q]h^2}
 \le\mathbb E_\sigma\log\operatorname{cap}K_{i,\sigma}(t).
\]
The number of embeddings is fixed in this limit.
Different marked points may use different subsequences.
For the upper bound in (3) apply [C855 v2, (SC1)–(SC2)](Yin_C_G0855_v2.md#argument) at each embedding to the common disk of radius \(e^{-t}\).
The increase of log capacity for a single endpoint \(p\) is \(g(t+\log|p|)\), and the sum of these increases bounds the increase for the union.
This proves (3) with all neutral and contracting endpoints outside the disk included.

<a id="sum"></a>
## Adding the inequalities on one map

Sum (3) over \(i\) and use (6) at each embedding.
Since \(g\ge0\), this gives
\[
           0\le -st+2\mathbb E_\sigma
                        \sum_{p\in\Lambda_\sigma}g(t+\log|p|),       \tag{7}
\]
proving the first inequality of (4).
For \(H=X^N\) the reciprocal points are all the solutions \(p^N=x^a\) for \(a=2,4\) and \(x\in\Omega\).
They are distinct and each such pair gives \(N\) points of log radius \(a u_x/N\).
The full list is the same at every embedding.
Integrating \(\tanh v\le v\) for \(v\ge0\) gives \(g(w)\le w_+^2/4\).
Using \(w_+^2\le w^2\) in (7) and \(\sum_x u_x=0\) yields
\[
 0\le -st+\frac N2\sum_{a=2,4}\sum_{x\in\Omega}
                      (t+a u_x/N)^2
    =-st+Nd\,t^2+\frac{10E}{N}.
\]
Take \(t=s/(2Nd)\).
Inversion pairs the roots, so \(E=2E_+\le2\mu^2\).
Alternatively \((t+a u_x/N)_+\le t+a(u_x)_+/N\) gives
\[
                    0\le -(s-6\mu)t+Nd\,t^2+\frac{10E_+}{N}.
\]
Taking \(t=(s-6\mu)_+/(2Nd)\) completes (5).

<a id="substitution"></a>
## Comparing the sums over all reciprocal points

Write \(h_N\) for the leading coefficient of \(H\).
For each embedding and each \(x^a\), the \(N\) reciprocals over \(x^{-a}\) have product of absolute values \(|\sigma h_N|\,|x|^a\), by the constant and leading coefficients of \(H^\sigma(X)-x^{-a}\).
The function \(g\) is nondecreasing and convex, since its derivative is zero on the negative half-line and \(\tanh(w/2)\) for \(w\ge0\).
For each fixed pair \(x,a\), average over the \(N\) points and all embeddings.
Their mean log radius is
\[
             \frac{a u_x}{N}
             +\frac{\log|\mathrm N_{K/\mathbb Q}h_N|}{N[K:\mathbb Q]}
             \ge \frac{a u_x}{N},
\]
since \(h_N\) is a nonzero algebraic integer.
Every list uses the full root set of the rational polynomial \(P\), so the same \(x\) may be used in this grouping at each embedding.
Convexity now gives \(\mathcal B_H(t)\ge\mathcal B_{X^N}(t)\).

For \(v>0\),
\[
 \frac{g(v)}{v^2}=\int_0^1\frac{1-y}{2\cosh^2(vy/2)}\,dy
\]
by integrating the second derivative with \(g(0)=g'(0)=0\).
This ratio is decreasing, so \(N^2g(v/N)\ge g(v)\), also true for \(v\le0\).
Apply it to \(v=Nt+a u_x\) in \(\mathcal B_{X^N}(t)\) to obtain the last inequality of (4).
Thus optimizing the bound using all endpoints over \(t>0\) gives no improvement by such polynomial substitutions.
The comparison leaves open how a substitution changes the individual sets in (3).

<a id="example"></a>
## The degree-ten Lehmer polynomial

Take
\[
                P(X)=X^{10}+X^9-X^7-X^6-X^5-X^4-X^3+X+1 .
\]
The [input calculation of C858 v20](Yin_C_G0858_v20.md#input) gives irreducibility, full degree of the powers, a single real exterior root \(\alpha>1\), its inverse and eight circle roots.
Use the factorization there with \(w=X+X^{-1}-2=(X-1)^2/X\).
It gives
\[
           X^{-5}P(X)=-1+36w+69w^2+43w^3+11w^4+w^5 .
\]
All terminating decimals below are exact rationals.
At \(X=1.1\) we have \(w=1/110\) and the displayed value is negative.
At \(a=1.1763\) we have \(w>0.02642\) and
\[
           36(0.02642)+69(0.02642)^2+43(0.02642)^3>1 .
\]
Hence \(1.1<\alpha<a<1+1/6+1/72<e^{1/6}\).
For \(H=X^N\), (5) gives \(s^2\le800(\log\alpha)^2<800/36<25\).

Now take \(N=1\), \(r=1.19\), \(t=\log r\), and \(q(y)=(1+y)^2/(4y)\) for \(y\ge1\).
We have \(g(\log y)=\log q(y)\) there and \(q\) is nondecreasing.
As \(r<\alpha^2\), the two contracting endpoints contribute zero to (7).
The other endpoints give
\[
             s\log r\le2\log\big(q(r)^{16}q(r\alpha^2)q(r\alpha^4)\big).
\]
For an exact check, \(ra^2<1.6466\) and \(ra^4<1.6466^2/r<2.2784\).
Direct multiplication gives
\[
 \begin{aligned}
 q(r)&<1.00759,& 1.00759^2&<1.01524,& 1.01524^2&<1.03072,\\
 1.03072^2&<1.0624,& 1.0624^2&<1.1287,\\
 q(1.6466)&<1.0635,& q(2.2784)&<1.1794 .
 \end{aligned}
\]
Thus the product inside the logarithm is less than
\[
           1.1287\cdot1.0635\cdot1.1794=1.41571926753<1.4161=r^2 .
\]
It follows that \(s<4\).

<a id="limits"></a>
## Source scope and the missing construction

For the field argument the [Kea Books edition of Mil22, Theorem 9.19 and Lemma 9.24, pp. 153–155](../audits/literature/Mil22/readme.md#subfield) supplies attribution for Lüroth's theorem and the degree formula.
The proof above uses the two-generator calculation directly over \(K\).
The valuation convention, integral normalization and root formula enter at the cited inspection scopes.
I use the capacity identities and the shifted determinant criterion at the scope of the [Dim19 and BNZ22 source checks in R1086](../audits/reviews/Yin_R_G1086_v1.md#original-source-checks-and-limits) and the [number field comparison in C1032 v1](Yin_C_G1032_v1.md#limits).
The For19 citation identifies the determinant expansion.
I rely on the indicated local source inspections without a new audit of the general source proofs.

By [C933 v35, (9)](Yin_C_G0933_v35.md#records), failure of the uniform gap would supply shrinking strict degree records eventually satisfying the hypotheses on \(P\), with the reciprocity and norm descent inputs used there.
For such records (5) forces \(s/\sqrt d\to0\) for any choices with \(H=X^N\).
A construction guaranteeing \(s\ge c\sqrt d\) for an absolute \(c>0\) on every sufficiently late member of any such sequence would force \(\mu\ge c/\sqrt{80}\).
The missing step is to realize the prescribed branching together with the polynomial conditions (1) at that many points of one fibre.
The degree-ten calculation concerns a fixed positive measure and makes no assumption about catalogue exhaustion.
The bounds give neither such a construction nor a uniform positive lower bound for all positive total logarithmic measures.

## Assessment history

### Decision normalized-points-and-simultaneous-slits

| Field | Value |
| --- | --- |
| date | 2027-01-01T16:51 |
| status | proved |
| reason | I accept (1) through (7), the substitution comparison and the example after R3376 and R3379. At a single zero the normalized inverse is integral precisely under the stated finite coefficient test. Under simple branching any nonrational element in the indicated intersection suffices by the field argument. The continuation and determinant comparisons use the same marked points over every embedding. The bound on their number sums each simple branch charge at most twice. The degree-ten calculation uses only that polynomial and independent rational comparisons. The statements give no construction supplying the required points on shrinking records. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C1032 v4](#statement) | A normalized finite integrality test at one inverse point and bounds on the number of such points on a simply branched cover, with the powered polynomial example. |
| argument | [Source coordinate](#coordinates) | Normalized point and independence. |
| argument | [Formal integrality](#local) | Places with possible denominator loss. |
| argument | [Coefficient test](#coefficients) | Recovering numerator and denominator. |
| argument | [Simple branching](#fields) | No proper intermediate field for one inverse. |
| argument | [Branch data](#count) | Required degree. |
| argument | [Continuation](#paths) | Individual radial choices. |
| argument | [Determinants](#determinants) | Comparison on each sheet over all embeddings. |
| argument | [Simultaneous charge](#sum) | At most two sheets per endpoint. |
| argument | [Polynomial changes](#substitution) | Convexity and the leading coefficient. |
| argument | [Degree ten](#example) | Exact rational estimates. |
| argument | [Scope](#limits) | External sources and construction question. |
| dependency | [C855 v2](Yin_C_G0855_v2.md#argument) | Slit and shifted determinant estimates. |
| dependency | [C855 v2](Yin_C_G0855_v2.md#sources-and-proof-interfaces) | Capacity and analytic evidence. |
| dependency | [C933 v35](Yin_C_G0933_v35.md#records) | Strict record and degree hypotheses. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#mahler-measure) | Circle normalization. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#root-formula-scope) | Total measure with leading coefficient. |
| dependency | [Hay59](../audits/literature/Hay59/Yin_U001.md#hay59-u001) | Jensen formula including circle zeros. |
| dependency | [BGH21](../audits/literature/BGH21/Yin_U001.md#normalization) | Finite place weights. |
| dependency | [C1032 v1](Yin_C_G1032_v1.md#characters) | Power series denominator argument. |
| dependency | [C1033 v2](Yin_C_G1033_v2.md#paths) | Based paths and slit construction. |
| dependency | [C1033 v2](Yin_C_G1033_v2.md#germs) | Integral square root recursion. |
| dependency | [C1033 v2](Yin_C_G1033_v2.md#capacity) | Determinant estimate. |
| dependency | [C1032 v1](Yin_C_G1032_v1.md#limits) | Source qualifications on the field computation. |
| dependency | [C1032 v1](Yin_C_G1032_v1.md#capacity) | Determinants over number fields. |
| dependency | [C944 v11](Yin_C_G0944_v11.md#orders) | Local degrees of rational maps. |
| dependency | [C977 v1](Yin_C_G0977_v1.md#parameter) | Rational parameter calculation. |
| dependency | [C858 v20](Yin_C_G0858_v20.md#input) | Degree-ten Salem polynomial. |
| dependency | [../audits/literature/Mil22/readme.md](../audits/literature/Mil22/readme.md#subfield) | Intermediate fields of a rational function field. |
| support | [C1032 v1](Yin_C_G1032_v1.md#statement) | Earlier radical formulation. |
| support | [C1032 v2](Yin_C_G1032_v2.md#statement) | Character test. |
| support | [R1074](../audits/reviews/Yin_R_G1074_v1.md#hankel-all-place-whole) | Hankel determinant convention. |
| support | [../audits/literature/For19/readme.md](../audits/literature/For19/readme.md#edition) | Determinant attribution. |
| support | [R1086](../audits/reviews/Yin_R_G1086_v1.md#original-source-checks-and-limits) | Capacity sources. |
| review | [R3376](../audits/reviews/Yin_R_G3376_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |
| review | [R3379](../audits/reviews/Yin_R_G3379_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |

## Current assessment

[Selected decision](#decision-normalized-points-and-simultaneous-slits)
