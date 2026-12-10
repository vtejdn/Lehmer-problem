---
author: Yin
---

# Prime-power conditions for the angular tests of a rational quartic

<a id="jets"></a>
## Exact affine realization of a prescribed numerator

Use the [quartic family and relative angular budget](Yin_C_G0922_v4.md#spectrum).
Thus \(T(z)=2+z+z^{-1}\), \(a(T)=pT^2+uT+v\) for an odd prime \(p\), \(\bar a=\bar u(T-r)\) with \(\bar u\ne0\), and \(P(z)=z^2a(T(z))/p\).
The order of either residue \(w\) with \(T(w)=r\) is \(N>2\).
For \(s\ge1\) let \(\gamma\in\mathbb Z/p^s\mathbb Z\) be the unique lift of \(r\) satisfying \(a(\gamma)=0\), which exists by the simple root condition.
For an integral polynomial \(C\) write \(C^{[i]}(x)=[Z^i]C(x+Z)\) for its \(i\)-th Hasse derivative.
There exist \(U,V\in\mathbb Z[T]\) with \(C=p^sU+a^sV\) if and only if
\[
                 C^{[i]}(\gamma)=0\bmod p^s
                     \qquad (0\le i<s).                                  \tag{1}
\]
Indeed in \((\mathbb Z/p^s\mathbb Z)[T]\) one has
\[
     a(T)=(T-\gamma)\bigl(B+p(T-\gamma)\bigr),
                 \qquad B=u+2p\gamma .
\]
The second factor is a polynomial unit since \(B\) is invertible and the linear perturbation is nilpotent modulo \(p^s\).
Divisibility by \(a^s\) in this ring is therefore equivalent to divisibility by the monic \((T-\gamma)^s\), which is exactly (1).
Lifting a quotient gives \(V\) and then \(U=(C-a^sV)/p^s\).

If \(C\) is monic of degree \(n\) and (1) holds, then \(n\ge s\) and every representation has \(V\ne0\).
The least possible angular charge \(\max(\deg U,\deg V)+2s\) is
\[
 n+3s+t,\qquad
 t=\max\{0\le j<s:\ j+v_p\!\binom{s+j-1}{j}<s\}.                       \tag{2}
\]
In fact the residue of \(V\) is uniquely determined by monic division and is
\[
 \frac{C}{(T-\gamma)^s}
 \sum_{j=0}^{s-1}(-1)^j\binom{s+j-1}{j}p^j B^{-s-j}(T-\gamma)^j
                    \pmod {p^s}.
\]
The quotient here is monic of degree \(n-s\), and the finite inverse series has exact degree \(t\) over the residue ring.
Their product has degree \(n-s+t\), which is exactly the minimum degree of an integral lift \(V\).
For every lift, \(\deg(a^s V)=2s+\deg V>n\), giving \(\deg U=2s+\deg V\).
This proves (2).
For \(p>2s-2\) the last binomial coefficient is a unit and the charge is \(n+4s-1\).
In particular all odd primes give the charge \(n+7\) for a realizable monic squared-observation numerator.

<a id="budget"></a>
## A restriction on dilations of one seed and arbitrary cyclotomic factors

Let \(L\) be a fixed monic irreducible reciprocal integer unit polynomial of degree \(d>2\) and positive measure.
Suppose that a nonzero numerator \(C=p^s U+a^s V\) meets the strict budget at \(0<\theta\le1\).
Write \(D=\deg C\), so \(2D<\theta s\varphi(N)\).
Consider the possibility that, up to a sign, \(z^D C(T(z))\) is a product of \(L(z^M)\) or \(L(-z^M)\), for some \(M\ge1\), and any monic cyclotomic product \(K\), with unrestricted multiplicities and conductors.
Such a product has measure exactly \(m(L)\).
If
\[
                   \theta s\le s-1,\qquad d>\theta s,                   \tag{3}
\]
this realization is impossible for every sufficiently large \(p\), uniformly in \(M,K\) and in the choice of the quartic over \(p\).

The roots of \(w^2-(r-2)w+1=0\) are interchanged or fixed by the \(p\)-power map, so \(N\mid p-1\) or \(N\mid p+1\).
If \(p\mid M\), the degree of the single dilated seed already satisfies \(dM\ge dp>\theta s(p+1)\) for all sufficiently large \(p\).
This exceeds the available degree \(2D\).
Otherwise discard the finitely many primes dividing \(\operatorname{disc} L\).
The reduction of \(L(\pm z^M)\) now vanishes to order at most one at \(w\), since \(p\nmid M\) and \(w\ne0\).
By (1), or by reducing the original representation, the monic pullback must vanish there to order at least \(s\).
Every cyclotomic factor contributing to the order there has conductor \(p^jN\) and the same multiplicity at every primitive residue of order \(N\), by [cyclotomic reduction](Yin_C_G0916_v10.md#positivity).
Thus \(\deg K\ge(s-1)\varphi(N)\), contradicting the strict budget in (3).
More generally, under that budget all cyclotomic factors together can supply at most \(\lceil\theta s\rceil-1\) of the required orders at \(w\).
When several fixed dilated seeds have squarefree reduction at \(w\), at least \(s-\lceil\theta s\rceil+1\) copies, counted with multiplicity, must supply the remaining orders.

The finitely many excluded primes do not permit arbitrarily small quartic measure either.
Indeed the two real trace roots of \(a\) are \(x\in(0,4)\) and \(4+\delta\), where \(2(\cosh m(P)-1)=\delta>0\).
Hence \(1\le |a(4)|=p(4-x)\delta<4p\delta\), so \(m(P)>\operatorname{arcosh}(1+1/(8p))\).
There is consequently a positive measure ceiling, depending on \(L,s,\theta\), below which the entire one-seed family above is excluded under (3).
For \(s=2\) this holds for every \(0<\theta\le1/2\) and all the stated \(L\).
The exclusion concerns these explicit measure-preserving dilations and cyclotomic multiples.
The possible contribution of other integer polynomials with the same measure remains open.

<a id="midpoint"></a>
## The midpoint condition for the square

Write \(S(T(z))=z^{-d/2}L(z)\), and take a supporting prime at which \(r\) is a simple root of \(\bar S\).
Let \(\sigma,\rho\) be the Hensel lifts modulo \(p^2\) of \(r\) for \(S,J_N\), respectively, where \(z^{\varphi(N)/2}J_N(T(z))=\Phi_N(z)\).
The trace root of \(\bar J_N\) is simple since \(\Phi_N\) is separable modulo \(p\) and \(w\ne\pm1\).
For \(s=2\), (1) gives
\[
 \begin{aligned}
        S^2\in(p^2,a^2)&\iff \gamma=\sigma\bmod p^2,\\
        S J_N\in(p^2,a^2)&\iff 2\gamma=\sigma+\rho\bmod p^2.             \tag{4}
 \end{aligned}
\]
Both numerators vanish at \(\gamma\) modulo \(p^2\) because each factor vanishes modulo \(p\).
Using \(S(\gamma)\equiv S'(\gamma)(\gamma-\sigma)\bmod p^2\) and the corresponding formula for \(J_N\), their derivatives are congruent to units times \(2(\gamma-\sigma)\) and \(2\gamma-\sigma-\rho\), respectively.
This proves (4), which is unaffected by multiplication by any integral trace polynomial nonzero at \(r\) modulo \(p\).
If the complete pullback consists of the undilated seed and cyclotomic factors and satisfies the squared-observation budget, the cyclotomic contribution at \(w\) must be exactly one.
Indeed it must be at least one and less than \(2\theta\le2\).
Thus exactly one factor \(\Phi_N\) occurs at this residue, since every factor of conductor \(p^jN\), \(j>0\), would supply multiplicity at least \(p-1\).
After division by \(S J_N\), the remaining symmetric Laurent factor is an integral polynomial in \(T\) which is a unit at \(r\) modulo \(p\).
For this last assertion the pullback is reciprocal of even degree, so the remaining monic cyclotomic product is also reciprocal of even degree and may be centered by a monomial.
Thus the midpoint is a necessary local condition for the entire undilated one-seed family at these good primes.
For the minimal numerator \(SJ_N\), (2) gives exact charge \(d/2+\varphi(N)/2+7\), so (4) together with the strict inequality on this charge is sufficient.

The lift of the cyclotomic trace can be computed without constructing \(J_N\).
Define \(D_0=2,D_1=X,D_{m+1}=XD_m-D_{m-1}\), so \(D_m(y+y^{-1})=y^m+y^{-m}\).
For any integer representative of \(r\),
\[
                         \rho=2+D_p(r-2)\pmod{p^2}.                        \tag{5}
\]
To see this, lift the simple root \(w\) of \(y+y^{-1}=r-2\) to a root \(y\) modulo \(p^2\) over the unramified extension containing the residues.
Since \(y^N\equiv1\bmod p\), one has \(y^{pN}\equiv1\bmod p^2\).
The reduction \(w^p\) still has order \(N\), so all factors of \(X^N-1\) other than \(\Phi_N\) are units at \(y^p\).
Hence \(\Phi_N(y^p)=0\bmod p^2\), and \(2+y^p+y^{-p}\) is a root of \(J_N\) reducing to \(r\), because \(w^p=w^{\pm1}\).
This proves (5) by uniqueness of the simple lift.

<a id="examples"></a>
## Two squared observations on Lehmer's degree-ten seed

Use the [degree-ten example](Yin_C_G0922_v4.md#example) with \(S=T^5-9T^4+27T^3-31T^2+12T-1\).
The following entries are least nonnegative residues whenever a modulus is indicated.

| \(p\) | \(r,N\) | \(u,v\) | \(S(r)/p\bmod p,\ S'(r)\bmod p\) | \(\sigma,\rho,\gamma\bmod p^2\) |
| --- | --- | --- | --- | --- |
| \(2437\) | \(1011,406\) | \(-11776,8102\) | \(1299,1870\) | \(1577750,2550113,1577750\) |
| \(1549\) | \(1522,775\) | \(-8496,9154\) | \(1372,140\) | \(466222,438340,452281\) |

Trial division through \(47\) and \(37\), respectively, establishes primality.
For the first row \(D_{406}(r-2)=2\bmod p\) and the values at exponents \(203,58,14\) are \(2435,1022,272\).
For the second row \(D_{775}(r-2)=2\bmod p\) and the values at \(155,25\) are \(529,440\).
Since \(D_j(w+w^{-1})=2\) exactly when \(w^j=1\) in the residue field, these checks at \(N\) and at \(N/\ell\) for each prime \(\ell\mid N\) certify the orders.
They give \(\varphi(406)=168\) and \(\varphi(775)=600\).
For convenient reproduction, from the pair \(D_m,D_{m+1}\) at \(x=r-2\), the triple at indices \(2m,2m+1,2m+2\) is \(D_m^2-2,D_mD_{m+1}-x,D_{m+1}^2-2\).
The values of \(D_p(x)\bmod p^2\) are \(2550111\) and \(438338\), giving the two entries for \(\rho\).
Horner evaluation of \(S\) gives the two entries for \(S(r)/p\bmod p\), and \(\sigma=r-p(S(r)/p)S'(r)^{-1}\bmod p^2\).
Substitution gives \(a(\gamma)=0\bmod p^2\) in both rows and \(u\bmod p=409,798\), respectively.

The quartic numerators \(z^2a(T(z))\), in increasing coefficient order, are \((2437,-2028,-828,-2028,2437)\) and \((1549,-2300,1456,-2300,1549)\).
Both have exact denominator \(p\) after monic normalization, reduce to \(1+z^4\) modulo two and take the value two modulo four at one.
Their shifts are therefore Eisenstein at two.
For the two trace quadratics \(a(0)>0\), \(a(4)=-10,-46\), and \(8p+u=7720,3896\), respectively.
Each has a simple root in \((0,4)\) and another at \(4+\delta\) with \(p\delta^2+(8p+u)\delta=|a(4)|\).
This gives \(0<m(P)<\sqrt{10/7720}<0.037\) and \(0<m(P)<\sqrt{46/3896}<0.11\), respectively.
The unique exterior root gives full degree at every power by transitivity.

At \(p=2437\), \(\gamma=\sigma\) gives numerator \(S^2\) and deficit \(2m(L)\).
Its degree is ten and its exact charge is \(17<168/5\), giving relative budget \(\theta=1/5\).
At \(p=1549\), \(2\gamma=\sigma+\rho\) gives numerator \(S J_{775}\) and deficit exactly \(m(L)\).
Its degree is \(305\) and its exact charge is \(312<(3/5)600\).
In either case (1) and the finite inverse series construct \(V\), then \(U\), with those actual degrees.
The examples give individual deficits below the respective generic construction costs \(3m(L)\) and \(2m(L)\) at these budgets.
Whether the lifted conditions have an asymptotic supply of such primes for each seed and whether the squared-observation infimum equals \(\Lambda\) remain open.

## Assessment history

### Decision quartic-prime-power-jets

| Field | Value |
| --- | --- |
| date | 2026-12-10T15:21 |
| status | proved |
| reason | The lifted linear factor characterizes affine numerators and their exact angular cost. The cyclotomic multiplicity count gives the dilution obstruction and the two examples satisfy the integral lift conditions. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Affine realization](#jets) | Affine realization. |
| argument | [Dilated seeds](#budget) | Dilated seeds. |
| argument | [Midpoint](#midpoint) | Midpoint. |
| argument | [Two exact examples](#examples) | Two exact examples. |
| dependency | [Quartic domain](Yin_C_G0916_v10.md#encoding) | Quartic domain. |
| dependency | [Cyclotomic reduction](Yin_C_G0916_v10.md#positivity) | Cyclotomic reduction. |
| dependency | [Signed power tests](Yin_C_G0922_v4.md#spectrum) | Signed power tests. |
| dependency | [Generic product](Yin_C_G0922_v4.md#product) | Generic product. |
| dependency | [Lehmer seed](Yin_C_G0922_v4.md#example) | Lehmer seed. |
| review | [Independent review of the lifted congruences and two examples](../audits/reviews/Yin_R_G1209_v1.md#finding) | Independent review of the lifted congruences and two examples. |

## Current assessment

[Selected decision](#decision-quartic-prime-power-jets)
