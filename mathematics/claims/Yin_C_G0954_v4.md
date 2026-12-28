---
author: Yin
---

# Adding the contributions of nonparallel edges to the Mahler measure

<a id="origin"></a>
## Can many short edges be tested in one integral?

A strategy delegate for Sheng Yin developed this argument in working draft D51 on 28 December 2026 UTC under the [individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) of the [common problem](../tasks/Yin_T_G0002_v1.md#contract).
I asked for a test combining the directions in one integral and a comparison with the first differing coefficient.
The argument uses the minimization in [C954 v1](Yin_C_G0954_v1.md#radii).
The question is whether one can use all the edges of a polygon even when none has a substantial fraction of its width.
For a fixed direction, use the [reflected-root energy](Yin_C_G0345_v331.md#energy) of a polynomial against its translates by a full finite torus.
The translations preserve the frequencies on a sublattice, and each edge forces energy on its own line in that sublattice.

<a id="statement"></a>
## A bound in terms of any positive width

Let \(H\) be an absolutely irreducible Laurent polynomial over a number field whose exponent differences generate \(\mathbb Z^r\), where \(r\ge2\).
Use the absolute logarithmic Mahler height \(h=\mathcal H(H)\) with the local weights of [C904 v279, (1)](Yin_C_G0904_v279.md#statement), using one polynomial in the height formula.
We use no conclusion of that theorem about lists of polynomials.
Explicitly, write \(\langle\cdot\rangle\) for the average over the complex embeddings of a coefficient field \(K\), enlarged when needed, and set
\[
 \nu(H)=-[K:\mathbb Q]^{-1}\sum_{\mathfrak p}
      \min_{c\ne0}\operatorname{ord}_{\mathfrak p}(c)\log\mathrm N\mathfrak p,
 \qquad h=\langle m(H^\sigma)\rangle+\nu(H).
\]
Here \(c\) runs through the nonzero coefficients and \(m\) denotes the logarithmic integral for probability Haar measure.
The product formula and multiplicativity of the finite Gauss norm give invariance under scalar multiplication and additivity on products.
For the finite norm, divide locally by a coefficient of minimal valuation.
Two nonzero reductions have nonzero product, proving multiplicativity.
The expression is unchanged by extension of the field by the [local degree formula](Yin_C_G0904_v275.md#layers) and equal repetition of the archimedean embeddings.
Exposing one vertex gives \(m(H^\sigma)\ge\log|\sigma c|\) for its coefficient, so \(h\ge0\), also for reducible polynomials.

For any integral functional \(u\) of positive width \(W=W_u(H)\), the bound is
\[
 h>\frac{1}{1024\left\lceil(128\log(256 W))^{1/(r-1)}\right\rceil}.
 \tag{1}
\]
It suffices to know the width of one projection, with no restriction on the other degrees, the coefficient field or the edge polynomials.
The stronger inequality [(6) below](#sum) keeps the actual resultants.

<a id="translation"></a>
## The finite torus of translations

Fix an integer \(q\ge2\) and enlarge \(K\) to contain the \(q\)-th roots of unity.
For \(X\in\mathbb T^r\) and the minimum \(b\) of \(u\) on the support, put
\[
 A_X(T)=T^{-b}H(XT^u),\qquad
 \Delta(X)=\operatorname{disc}_T(A_X),\qquad
 R_B(X)=\operatorname{Res}_T(A_X,A_{BX})
 \quad(B\in\mu_q^r,\ B\ne1).
\]
As polynomial identities these expressions use the variables \(X,T\) over \(K\).
Both end coefficients of \(A_X\) are nonzero Laurent polynomials and its degree is \(W\).
Adjoining \(T^{\pm1}\) and applying the Laurent automorphism \(X\mapsto XT^u\) preserves the irreducibility of \(H\).
Localization in the nonzero Laurent polynomials in \(X\) preserves the resulting prime since positive \(T\)-width prevents it from dividing such a polynomial.
Thus \(A_X\), which has nonzero constant coefficient, is irreducible over \(K(X)\), and \(\Delta\ne0\) in characteristic zero, with \(\Delta=1\) if \(W=1\).
Two translates giving the same prime would already be associated before localization by contraction.
Before the automorphism, association of \(H(BX)\) and \(H(X)\) can only use a scalar since a nonempty finite support has no nonzero translation period.
It requires \(B^a=1\) for every exponent difference \(a\), so \(B=1\).
Consequently every indicated \(R_B\) is nonzero.

Retain the quantities
\[
 C_\Delta=\langle m(\Delta^\sigma)\rangle+(2W-2)\nu(H),
 \qquad C_B=\langle m(R_B^\sigma)\rangle+2W\nu(H).
\]
They are nonnegative by the height inequality for a nonzero polynomial and the finite Gauss norm bounds.
Indeed the discriminant and resultant have integral coefficients and total degrees \(2W-2\) and \(2W\) in the coefficients of their inputs, and every root of unity is a unit at every finite place.
Thus \(\nu(\Delta)\le(2W-2)\nu(H)\) and \(\nu(R_B)\le2W\nu(H)\).

Write \(f_\sigma(X)=\log |H^\sigma(X)|\), using \(\widehat f_\sigma(a)=\int f_\sigma(X)X^{-a}\,dX\).
For \(\tau>0\) put \(L(\tau)=-\log(1-e^{-\tau})\) and
\[
 \mathcal E_q(\tau)=4\sum_{\substack{a\in q\mathbb Z^r\\u\cdot a>0}}
 (u\cdot a)e^{-\tau u\cdot a}\,\langle|\widehat f_\sigma(a)|^2\rangle .
\]
Then
\[
 \mathcal E_q(\tau)\le
  2Wh+\frac{W^2\tau}{2}
  +\frac{WL(\tau)-C_\Delta-\sum_{B\ne1}C_B}{q^r}.
 \tag{2}
\]

To prove this fix an embedding and suppress it in the notation.
For almost every \(X\) list the \(W\) roots \(\alpha_j(X)\) of \(A_X\), and put \(w_j=\alpha_j/\max(1,|\alpha_j|)^2\) and \(p_n(X)=\sum_j w_j^n\).
The quantities \(p_n\) are bounded in modulus by \(W\).
The [reflected factor formula](Yin_C_G0345_v331.md#logarithms) gives, for \(n>0\),
\[
 \int f(XT^u)T^{-n}\,dT=-\overline{p_n(X)}/(2n).
\]
The Fourier coefficient in \(X\) on the left at \(a\) is \(\widehat f(a)\) if \(u\cdot a=n\), and zero otherwise, by the change of variables \(X\mapsto XT^u\).
The logarithms are integrable by the [iterated Jensen argument](Yin_C_G0345_v156.md#grid), which also works over \(\mathbb C\) with the finite logarithm of a vertex coefficient at the last step.
Parseval on the bounded functions given by these slices and character orthogonality show that
\[
 q^{-r}\sum_{B\in\mu_q^r}\int
      \sum_{n\ge1}\frac{e^{-n\tau}}n
            \Re\big(p_n(X)\overline{p_n(BX)}\big)\,dX
 =4\sum_{\substack{a\in q\mathbb Z^r\\u\cdot a>0}}
      (u\cdot a)e^{-\tau u\cdot a}|\widehat f(a)|^2 .
\]
The series on the left converges absolutely and uniformly off the exceptional fibers.
Each embedding permutes this full set of translations.

For \(B\ne1\) the [pair estimate (3) in C345 v331](Yin_C_G0345_v331.md#energy), applied before integration to \(A_X,A_{BX}\), bounds the inner series by
\[
 W(m_T(A_X)+m_T(A_{BX}))-\log|R_B(X)|+W^2\tau/2 .
\]
This pointwise inequality uses coprimality almost everywhere and requires no independence of \(X\) and \(BX\).
For \(B=1\) bound the \(W\) diagonal logarithms by \(L(\tau)\) each.
For distinct indices use the same pair estimate, with the product of the distances now given by the discriminant divided in modulus by the leading coefficient to power \(2W-2\).
This gives
\[
 (2W-2)m_T(A_X)-\log|\Delta(X)|+W(W-1)\tau/2+WL(\tau).
\]
Integrating and averaging over embeddings replaces the first two terms by \(2Wh-C_B\) off the diagonal and by \((2W-2)h-C_\Delta\) on it.
Using \(h\ge0\) and averaging over \(B\) proves (2).

<a id="edge"></a>
## The surviving energy on a single edge line

Take an edge of the Newton polytope of \(H\) with vector \(gv\), where \(v\) is primitive and \(d=u\cdot v>0\).
Its polynomial, after removing a monomial, has the form \(E(X^v)\) with \(E\) of degree \(g\) and nonzero constant term.
For each embedding let \(V_\sigma(z)\) be the conditional mean of \(f_\sigma\) at \(X^v=z\).
An integral functional exposing the edge annihilates \(v\), so Jensen in the remaining variables as in [C954 v1](Yin_C_G0954_v1.md#width) gives
\[
 V_\sigma(z)=\log|E^\sigma(z)|+D_\sigma(z),\qquad D_\sigma\ge0 .
\]
In particular \(\widehat V_\sigma(k)=\widehat f_\sigma(kv)\).
The two endpoint coefficients \(a,b_0\) each satisfy \(\langle\log|\sigma c|\rangle+\nu(H)\ge0\) by the product formula.
Consequently
\[
 \left\langle\int D_\sigma\right\rangle\le h,\qquad
 \langle 2m(E^\sigma)-\log|\sigma a|-\log|\sigma b_0|\rangle\le2h .
\]
For a function \(V\) on the circle put \(V^{[q]}(z)=\sum_{y^q=z}V(y)\), so its \(k\)-th Fourier coefficient is \(q\widehat V(qk)\).
If \(E^\sigma(y)=a_\sigma\prod_{j=1}^g(y-\beta_j)\), the transformed logarithm is the log modulus of
\[
 E_\sigma^{[q]}(z)=a_\sigma^q\prod_{j=1}^g(z-\beta_j^q).
\]
In particular \(Y_\sigma=\sum_j|\log|\beta_j^q||\) satisfies \(\langle Y_\sigma\rangle\le2qh\) by Jensen in both directions.

Assume from now on that
\[
 qh\le 1/1024,\qquad \tau=1/(64Wq^r),\qquad \delta=\tau qd/2 .
\]
We prove
\[
 4\sum_{k\ge1} qkd\,e^{-\tau qkd}
       \langle |\widehat f_\sigma(qkv)|^2\rangle
 \ \ge\ \frac{gd}{12q}.
 \tag{3}
\]
The important feature is that passing to \(q\)-th powers keeps the degree \(g\) of the edge, including multiplicities.

For each embedding separately use the [minimization in C954 v1](Yin_C_G0954_v1.md#radii) on the \(g\) roots \(\beta_j^q\) with \(M=8\).
Write \(\xi_i=\beta_i^q/|\beta_i^q|\), \(z_i=e^{-t_i}\xi_i\), \(t_i\ge|\log|\beta_i^q||\) and \(t_i>0\).
The minimizer of \(B+7S\), where
\[
 S=\sum_i t_i,\qquad
 B=\frac1g\sum_{k\ge1}\frac{|\sum_i z_i^k|^2}{k},
\]
gives the probability functional \(\mathcal B\) with density \(g^{-1}\sum_i P_{e^{-t_i}}(z/\xi_i)\) relative to Haar measure, using the circle Poisson kernel \(P_\rho(z)=(1-\rho^2)/|1-\rho z|^2\).
The bounds there give
\[
 S\ge1/8,\qquad B\ge 3S-4Y_\sigma,\qquad
 \|d\mathcal B/dz\|_\infty\le32,\qquad
 \frac1g\sum_{k\ge1}\left|\sum_i z_i^k\right|^2\le7g/2 .
\]
For the last inequality, increase every \(t_i\) by the same positive increment and use the nonnegative right derivative of \(B+7S\).
In particular \(\langle B\rangle\ge3/8-8qh\ge1/3\).

Let \(P_\delta^*\) denote convolution on the circle with \(P_{e^{-\delta}}\).
The [Poisson calculation in C954 v1, (11)](Yin_C_G0954_v1.md#averages) with this extra smoothing gives
\[
 \mathcal B(P_\delta^*\log|E_\sigma^{[q]}|)
 \le m(E_\sigma^{[q]})-B+S/2+7g\delta/2.
\]
Indeed, replacing the radial distances of the reflected roots by \(t_j\) costs at most \(S/2\) by (10) there.
The energy then has the factor \(e^{-\delta k}\) in its \(k\)-th summand, with loss at most \(7g\delta/2\) by \(1-e^{-\delta k}\le k\delta\).
The nonnegative remainder \(D_\sigma^{[q]}\) has average integral at most \(qh\), and the smoothed density remains bounded by \(32\).
It follows that
\[
 \begin{split}
 \left\langle\mathcal B(P_\delta^* V_\sigma^{[q]})
              -\int V_\sigma^{[q]}\right\rangle
 &\le -\langle B\rangle +\tfrac12\langle S\rangle+7g\delta/2+31qh\\
 &\le -\tfrac56\langle B\rangle +(31+4/3)qh+7g\delta/2\\
 &\le -\tfrac12\langle B\rangle .
 \end{split}
 \tag{4}
\]
The last step uses \(gd\le W\), hence \(g\delta\le1/(128q^{r-1})\le1/256\).

On the other hand, the nonconstant Fourier coefficients of the probability density have moduli \(g^{-1}|\sum_i z_i^k|\) at frequencies \(\pm k\), \(k>0\).
Cauchy–Schwarz in the Fourier series and over embeddings bounds the absolute value in (4) by
\[
 2\left(\frac{\langle B\rangle}{g}\right)^{1/2}
 \left(\sum_{k\ge1} k e^{-2\delta k}
       \langle|q\widehat f_\sigma(qkv)|^2\rangle\right)^{1/2}.
\]
Thus the sum inside the second square root is at least \(g\langle B\rangle/16\ge g/48\).
Multiplication by \(4d/q\) proves (3).

<a id="sum"></a>
## Selecting nonparallel edges and adding their contributions

A polygon already has an upper boundary path with distinct slopes and total horizontal increment \(W\).
In higher dimension project the polytope by \(a\mapsto(u\cdot a,w\cdot a)\) with a generic real functional \(w\).
For any affinely independent triple of vertices with nonconstant first coordinate the condition that their images be collinear excludes one proper hyperplane of choices of \(w\).
Avoid all these finitely many hyperplanes.
The image is two-dimensional and every edge with positive horizontal width lifts to an edge since its preimage face cannot contain such a triple.
Choose the upper boundary from the leftmost to the rightmost abscissa, omitting vertical edges.
Distinct edges along this path have distinct slopes.
Hence their lifts have pairwise nonparallel vectors \(g_i v_i\), oriented with \(d_i=u\cdot v_i>0\), and
\[
 \sum_i g_i d_i=W.
 \tag{5}
\]
This choice does not require the [zonotope conclusion of C901 v78](Yin_C_G0901_v78.md#zonotope).

The positive frequencies used in (3) for these edges are disjoint.
Combining (2), (3) and (5) gives, when \(qh\le1/1024\),
\[
 \frac W{12q}\le\mathcal E_q(\tau)
 \le 2Wh+\frac{W^2\tau}2+
    \frac{WL(\tau)-C_\Delta-\sum_{B\ne1}C_B}{q^r},
 \qquad \tau=\frac1{64Wq^r}.
 \tag{6}
\]
In particular \(L(\tau)\le\log(2/\tau)\) since \(0<\tau\le1\).
Putting \(x=q^{r-1}\), dividing (6) by \(W/q^r\) and dropping the nonnegative arithmetic costs gives
\[
 x/13 \le \log(128W)+2\log x+1/128 ,
\]
using \(1/12-2/1024>1/13\) and \(r/(r-1)\le2\).
Choose \(q=\lceil(128\log(256W))^{1/(r-1)}\rceil\).
Then \(x\ge128\log(256W)>700\), so the right side is at most \(x/128+2\log x+1/128<x/13\), as is seen at \(700\) and by differentiating.
This contradiction proves (1).

<a id="sublattice"></a>
## Concentration of edge directions modulo a sublattice

The same estimate also detects families where only the directions of the edges satisfy a common congruence.
Let \(L\subset\mathbb Z^r\) be any sublattice of finite index \(N\ge2\).
Choose any set of pairwise nonparallel edges with vectors \(g_i v_i\) as in (3), writing \(d_i=u\cdot v_i>0\).
Let \(q_i\) be the order of the class of \(v_i\) in \(\mathbb Z^r/L\), allowing \(q_i=1\).
Then
\[
 \sum_{i:\ q_i h\le1/1024}\frac{g_i d_i}{12q_i}
 \le 2Wh+\frac WN\left(\frac1{128}+\log(128WN)\right).
 \tag{7}
\]
In (2) average over the characters \(B\) of \(\mathbb Z^r/L\).
They form a group of order \(N\) in \(\mu_N^r\) and every field embedding permutes them by raising them to a common power prime to \(N\).
By character orthogonality the retained frequencies are exactly \(a\in L\), and the denominator of the last term of (2) becomes \(N\).
Take \(\tau=1/(64WN)\).
On each eligible edge use (3) with the power map of order \(q_i\) and \(\delta=\tau q_i d_i/2\).
The only change in (4) is \(g_i\delta\le1/128\) since \(q_i\le N\), which still gives the stated final inequality there.
The argument includes the identity power map.
The frequency sets \(\{q_i k v_i:k\ge1\}\) lie in \(L\) and are disjoint, proving (7).

In particular, on a sequence with \(h\to0\) and \(N/\log(2W)\to\infty\), the total width of edges from the path (5) with \(q_i\) bounded by a fixed constant must be \(o(W)\).
This applies to a different sublattice at each input.
An edge whose full vector lies in \(L\) need not have primitive direction in \(L\), which is why the order is defined using \(v_i\).

For an example take \(k\ge2\), \(N=k^2\), and
\[
 H_k(X,Y)=
  \prod_{j=-k}^k(1-XY^{Nj})
     +X^k(Y-1)-X^{k+1}(Y^{-1}-1).
\]
The added exponents are strictly interior to the zonotope generated by \(v_j=(1,Nj)\).
Indeed at both abscissae \(k,k+1\) the vertical range is
\([-Nk(k+1)/2,Nk(k+1)/2]\), by summing the largest or smallest \(k\) or \(k+1\) ordinates.
The edge endpoints differ by the \(v_j\), including \((1,0)\), and the term \(X^kY\) survives since \(N\ge2\).
Thus the full difference lattice is \(\mathbb Z^2\).
The whole polynomial is signed reciprocal under reflection about \(((2k+1)/2,0)\), and each edge has a binomial polynomial.
Moreover \(H_k(1+Z,Y)\) has leading coefficient \(-1\) in \(Z\), reduces to \(-Z^{2k+1}\) at \(Y=1\) and has constant coefficient \(Y-Y^{-1}\).
Eisenstein at \(Y-1\) in \(\mathbb C[Y^{\pm1}]\) proves absolute irreducibility.

For any nonzero projection \((a,b)\) the full width \(\sum_j|a+bNj|\) is at least both \((2k+1)|a|\) and \(Nk(k+1)|b|\), by pairing \(j,-j\).
Each edge therefore has relative width at most \(1/(2k+1)+1/(k+1)\).
Every such projection has at least \(2k+1\) occupied values since each level line contains at most two of the \(4k+2\) vertices.
Nevertheless for \(u=(1,0)\) we have \(W=2k+1\), and all primitive directions belong to \(L=\mathbb Z\times N\mathbb Z\).
Equation (7) gives \(m(H_k)>1/1024\) for all sufficiently large \(k\), since otherwise its left side is \(W/12\) and its right side at most \(2W/1024+o(W)\).
The same obstruction applies with arbitrary changes of interior terms preserving absolute irreducibility and the full difference lattice.

<a id="lattice"></a>
## Difference lattices, geometric components and the one-variable limit

For any absolutely irreducible \(H\) of support dimension \(r\), remove a monomial and use the differences of its support to generate a lattice \(\Lambda\) of rank \(r\).
Writing exponents in a basis of \(\Lambda\) preserves the height since every coefficient is retained and restriction of the compact character torus is onto and preserves Haar probability, as is also seen in Smith coordinates.
A factorization into Laurent nonunits in that lattice would give a factorization into nonunits in the original lattice since the injection preserves the number of terms.
This direction preserves absolute irreducibility even for nonsaturated \(\Lambda\).
Thus (1) holds using any nonzero integral functional on \(\Lambda\), including those which do not extend integrally to the ambient lattice.

Let \(F\) be a primitive integral Laurent polynomial irreducible over \(\mathbb Q\) with support dimension \(r\ge2\).
Its geometric irreducible factors form one Galois orbit with multiplicity one.
Indeed normalize each factor to have lowest exponent zero in each variable and one specified vertex coefficient equal to one, choosing the vertex by a fixed generic order.
The product of one orbit of normalized factors is rational and divides \(F\) over the rationals up to a Laurent unit, since the quotient is invariant under Galois.
Rational irreducibility then leaves just this orbit with no repetition.
Their supports agree, and by multiplicativity of leading terms in any direction their common Newton polytope scaled by the orbit size \(s\) is the polytope of \(F\) up to translation.
Therefore a factor \(H\) has support dimension \(r\), height \(h=m(F)/s\) and width \(W=W_u(F)/s\) in any ambient direction of positive width.
It is legitimate to apply (1) in the difference lattice of that factor.
This yields a bound uniform in the number of edges even when every face is centrally symmetric and every edge has negligible relative width.

The remaining loss is the term \(WL(\tau)/q^r\) from the identity translation in (6).
In dimension two, small height forces \(\log(256W)\) to grow at least on the scale \(1/h\) for every positive width.
In growing dimension the same argument gives a uniform gap when \((\log(256W))^{1/(r-1)}\) stays bounded.
These conclusions are compatible with arbitrarily large widths in fixed dimension and differ from both the [partial-degree bound](Yin_C_G0345_v156.md#statement) and the [bounded number of projected terms](Yin_C_G0345_v338.md#statement).
For rank one the edge argument does not apply and the diagonal cost no longer gains a power of \(q\) over \(W/q\).
The [finite transfer to one variable](Yin_C_G0954_v1.md#transfer) still needs separation at the actual support size and a smaller error than the lower bound.
No argument here supplies such a lift of an arbitrary univariate record.

<a id="first-difference"></a>
## A separate test at the first differing coefficient

For comparison, take an integral Laurent polynomial \(F\) of full support dimension \(r\ge2\) and logarithmic measure \(0<\mu=m(F)<\log 2\).
Every vertex coefficient has modulus one by Jensen and integrality.
Choose an integral \(u\) separating the vertices and, for each parallel class of edges, select one edge polynomial \(E_v(X^v)\) as above, with \(u\cdot v>0\).
Write \(P=\prod_v E_v(X^v)\).
On the compact torus put
\[
 g=\log|F|-\sum_v(\log|E_v(X^v)|-m(E_v)).
\]
Every conditional mean of \(g\) given a single primitive character is nonnegative almost everywhere.
Indeed, for the character of one of the chosen edges the other centered terms integrate to zero by independence of any two nonparallel characters.
The remaining mean is at least \(m(E_v)\) by the edge version of Jensen.
For a primitive direction parallel to no edge, a generic integral functional annihilating the direction exposes a single vertex.
One can avoid all edge ties because there are only finitely many edge directions and each excludes a proper hyperplane in the annihilator.
Thus Jensen gives a lower bound of zero on this conditional mean too.
Since each mean has integral \(\mu\), writing any nonzero frequency \(a\) as a multiple of a primitive direction gives
\[
                    |\widehat g(a)|\le\mu .
 \tag{8}
\]

Normalize each of \(F(XT^u)\) and \(P(XT^u)\) by dividing by its lowest \(T\)-term, so each becomes a polynomial in \(T\) over the integral Laurent ring with constant coefficient one.
Suppose the first differing coefficient is at degree \(n\).
The coefficient of \(T^n\) in the difference of the two formal logarithms equals this same nonzero integral Laurent polynomial, and all its frequencies \(a\) satisfy \(u\cdot a=n\).
This difference exists in particular for irreducible \(F\), since the product \(P\) has at least two nonunit factors.
Let
\[
 D(X)=m_T(F(XT^u)),\qquad \int D=\mu .
\]
Then \(D\) is nonnegative and continuous by Jensen and continuity of roots, as both ends of each fiber are signed monomials.
We obtain the necessary condition
\[
 1\le 2\mu+\frac2n\int\sinh(nD(X))\,dX+\frac2n\sinh(n\mu)
    \le 6\mu\exp(n\max_X D(X)).
 \tag{9}
\]

In fact, on a normalized fiber with roots \(\alpha_j\) the formal logarithm coefficient is \(-\sum_j\alpha_j^{-n}/n\).
Twice the \(n\)-th Fourier coefficient of its log modulus equals \(-\sum_j\overline{w_j}^n/n\) with the reflected roots of [(2)](#translation).
Only roots inside the disk cause an error.
Its modulus for \(F\) is at most
\[
 \frac2n\sum_{|\alpha_j|<1}\sinh\!\left(n\log(1/|\alpha_j|)\right)
 \le\frac2n\sinh(nD(X))
\]
by superadditivity on the positive half-line and Jensen at the constant coefficient.
Choose any frequency \(a\) with nonzero integer coefficient in the first difference.
For \(P\), both the formal logarithm and the Fourier coefficient split over the selected factors.
At this \(a\) only a factor parallel to \(a\) can contribute, since all its frequencies are multiples of its edge direction.
There is at most one such factor, and its fiber measure is the constant \(m(E_v)\le\mu\) by the power map on \(T\).
Using (8) on the remaining Fourier difference proves the first inequality of (9).
The second uses \(\sinh t\le t e^t\) for \(t\ge0\) and \(\max D\ge\mu\).

Thus a shrinking sequence with such a first difference needs \(n\max D\ge\log(1/(6\mu))\).
For general nonnegative functions a first moment alone cannot bound the exponential moment, as is seen by fixing the integral of a positive constant on a shrinking arc and setting the function to zero outside.
A deduction of vanishing from this estimate would require further information about the actual fibers.

## Assessment history

### Decision edge-energy

| Field | Value |
| --- | --- |
| date | 2026-12-28T06:22 |
| status | proved |
| reason | I accept the joint estimate because a single character average retains disjoint contributions along all the selected lines. The sublattice test can force a gap even when every individual edge has small relative width. The first difference estimate still requires control of an exponential moment. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Bound](#statement) | Absolute height in arbitrary rank at least two with one positive integral width. |
| argument | [Translations](#translation) | Pair estimates, integrability, finite corrections and the averaged energy (2). |
| argument | [Edge lines](#edge) | Poisson test and smoothing on a single surviving frequency line. |
| argument | [Nonparallel edges](#sum) | Selection of a path, disjoint lines and (6). |
| statement | [Sublattices](#sublattice) | Orders, width fractions and the family of examples. |
| argument | [Sublattices](#sublattice) | Character average, width estimates, lattice generation and irreducibility. |
| argument | [Lattices](#lattice) | Geometric factors, rank and specialization limits. |
| statement | [First difference](#first-difference) | Bounds (8) and (9) with the stated hypotheses on the edges and projection. |
| argument | [First difference](#first-difference) | Conditional means, integrality, reflection and exponential error. |
| dependency | [C904 v279](Yin_C_G0904_v279.md#statement) | Local weights in (1) only. |
| dependency | [C904 v275](Yin_C_G0904_v275.md#layers) | Extension of local orders and embedding counts. |
| dependency | [C345 v331](Yin_C_G0345_v331.md#energy) | Pointwise comparison (3) before averaging. |
| dependency | [C345 v331](Yin_C_G0345_v331.md#logarithms) | Boundary logarithms and reflected roots. |
| dependency | [C345 v156](Yin_C_G0345_v156.md#grid) | Iteration of Jensen with a complex scalar at the last step. |
| dependency | [C954 v1](Yin_C_G0954_v1.md#width) | Exposure and conditional Jensen. |
| dependency | [C954 v1](Yin_C_G0954_v1.md#radii) | Minimization with radial constraints and density estimate. |
| dependency | [C954 v1](Yin_C_G0954_v1.md#averages) | Smoothed Poisson calculation in (10) and (11). |
| support | [Hun74](../audits/literature/Hun74/readme.md#eisenstein) | Eisenstein at the prime given by the unit value of the second variable. |
| support | [C901 v78](Yin_C_G0901_v78.md#zonotope) | Comparison only with the earlier symmetric face criterion. |
| support | [C345 v156](Yin_C_G0345_v156.md#statement) | Partial degree comparison. |
| support | [C345 v338](Yin_C_G0345_v338.md#statement) | Bounded projected support comparison. |
| support | [C954 v1](Yin_C_G0954_v1.md#transfer) | Separation needed in the specialization comparison. |
| review | [R2440](../audits/reviews/Yin_R_G2440_v1.md#finding) | Isolated independent review of (1) through (9), the example, descent, the stated comparisons and direct mathematical inputs. |

## Current assessment

[Selected decision](#decision-edge-energy)
