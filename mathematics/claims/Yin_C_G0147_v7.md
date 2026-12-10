---
author: Yin
---

# Cyclotomic resultants of a fixed Laurent polynomial under power substitution

<a id="sampling"></a>
## The denominator criterion for sampling the two-dimensional torus

Write \(\mathbb T=\{z:|z|=1\}\), let \(n\ge1\) be an integer, and let \(M\ge1\) be real.
Give every pair \((\zeta,\zeta^n)\) with \(\zeta\) of exact order \(m\le M\) mass \(1/(Mm)\), obtaining a measure \(\nu_{n,M}\) on \(\mathbb T^2\).
Along any sequence with \(M\to\infty\), these measures converge weakly to \(1/\zeta(2)\) times Haar probability if and only if for every fixed \((a,b)\in\mathbb Z^2\setminus\{(0,0)\}\),
\[
 D_M(a+bn):=\#\{m\le M:m\mid a+bn\}=o(M).
 \tag{1}
\]
Here \(m\) ranges over positive integers and every \(m\) divides zero.
In particular (1) holds whenever \(n\to\infty\) and \(M\ge n^\epsilon\) for some fixed \(\epsilon>0\).

The total mass is \(M^{-1}\sum_{m\le M}\varphi(m)/m=1/\zeta(2)+O(\log(2M)/M)\), by expanding \(\varphi(m)/m=\sum_{d\mid m}\mu_{\rm M}(d)/d\), where \(\mu_{\rm M}\) is the Möbius function.
For the character \(x^ay^b\) put \(h=a+bn\).
Inclusion-exclusion over the roots of exact order \(m\) gives the Ramanujan sum \(\sum_{d\mid (m,h)}d\mu_{\rm M}(m/d)\), so \(M\) times the character integral equals
\[
             \sum_{\substack{d\le M\\d\mid h}}\ \sum_{l\le M/d}\frac{\mu_{\rm M}(l)}l.
\]
Each inner sum has absolute value at most two, since \(\sum_{l\le Y}\mu_{\rm M}(l)\lfloor Y/l\rfloor=1\) for \(Y\ge1\).
Thus (1) gives convergence for every character and hence for every continuous test function.
Conversely the closed kernel \(x^ay^b=1\) has Haar measure zero for a nontrivial character.
Its mass under \(\nu_{n,M}\) is exactly \(M^{-1}\sum_{m\le M,\,m\mid h}\varphi(m)/m\).
Also
\[
       \sum_{m\le M}\frac m{\varphi(m)}
       \le M\sum_{d\ge1}\frac{\mu_{\rm M}(d)^2}{d\varphi(d)}\ll M
\]
by expanding \(m/\varphi(m)=\sum_{d\mid m}\mu_{\rm M}(d)^2/\varphi(d)\), with a convergent Euler product on the right.
Cauchy–Schwarz on the divisors of \(h\) now gives (1) by the closed-set inequality.
For the sufficient polynomial range, any fixed nontrivial character has \(h\ne0\) eventually and \(1\le|h|\ll_{a,b}n+1\).
The elementary divisor bound \(\tau(k)\ll_\eta k^\eta\) follows for each \(\eta>0\) by bounding \(e+1\le p^{\eta e}\) at large primes and absorbing the finite suprema of \((e+1)/p^{\eta e}\) at the remaining primes.
Taking \(0<\eta<\epsilon\) proves the assertion.

<a id="resultants"></a>
## A finite-order resultant sum with its limiting constant

Fix a nonzero \(F\in\mathbb Z[X^{\pm1},Y^{\pm1}]\), put \(F^\#(X,Y)=F(X^{-1},Y^{-1})\), and set \(F_n(z)=F(z,z^n)\) up to a monomial making it an ordinary polynomial.
Suppose either that \(F\) has no zeros on \(\mathbb T^2\), or that \(F,F^\#\) are relatively prime in \(\mathbb Q(X)[Y^{\pm1}]\).
Let \((n,M)\) satisfy (1) with \(M\to\infty\), and suppose that \(F_n\) has no roots of unity of order at most \(M\) on the sequence.
Then, for \(m(F)=\int_{\mathbb T^2}\log|F|\,d{\rm Haar}\),
\[
  \frac1M\sum_{m\le M}\frac{\log|\operatorname{Res}(F_n,\Phi_m)|}{m}
              \longrightarrow \frac{m(F)}{\zeta(2)},\qquad
              m(F_n)\longrightarrow m(F).
 \tag{2}
\]
In particular, if \(m(F)>0\), the sum is at least \(m(F)M/(2\zeta(2))\) eventually.
The magnitude of the resultant is the product of \(|F(\zeta,\zeta^n)|\) over the primitive \(m\)-th roots, unaffected by the monomial normalization.
In the zero-free case \(\log|F|\) is continuous, so the first conclusion follows immediately from (1).

For the relatively prime case the Bézout identity over \(\mathbb Q(X)[Y^{\pm1}]\), after clearing its coefficient denominators, gives
\[
          A(X,Y)F(X,Y)+B(X,Y)F^\#(X,Y)=H(X)
\]
with Laurent polynomials \(A,B\) over \(\mathbb Q\) and nonzero \(H\in\mathbb Q[X]\).
On the torus one has \(|F^\#|=|F|\), so \(|H(x)|\le C_F|F(x,y)|\).
The circle zero set \(Z\) of \(H\) is finite and algebraic.
If \(Z\) is empty, this estimate already gives the zero-free case.
Otherwise factorization of \(H\) gives constants \(b_F,c_F>0\) such that
\[
       |F(x,y)|\ge c_F\min(1,\operatorname{dist}(x,Z))^{b_F}
                  \qquad ((x,y)\in\mathbb T^2).
 \tag{3}
\]
For a primitive \(m\)-th root \(x\) and a fixed \(\xi\in Z\) different from \(x\), one has \(|x-\xi|\gg_\xi m^{-C_\xi}\) for some \(C_\xi>0\).
Indeed if \(\xi\) has order \(q\), distinct arguments have circular distance at least \(1/(qm)\) in turns.
Otherwise the [fixed algebraic lower bound for \(|\xi^m-1|\)](../audits/literature/Wus02/Yin_U001.md#unit-circle) applies, and \(|\xi^m-x^m|\le m|\xi-x|\).
At an exact torsion projection \(x=\xi\) the order \(m=q\) is fixed and \(y=x^n\) has only finitely many possible values.
The nonvanishing hypothesis therefore bounds the corresponding logarithms on the sequence, and their contribution to the normalized sum is \(O_F(1/M)\).

For \(0<t<1\), the mass whose first coordinate is within distance \(t\) of \(Z\) is \(O_F(t+\log(2M)/M)\).
Indeed each circle disk contains \(O(tm+1)\) of all \(m\)-th roots before restricting to the primitive ones.
Off the exact projections the smallest distance is \(\gg_F M^{-C_F}\).
For \(0<\delta<1/2\), integrating the disk-count bound over \(0<t<\delta\) with weight \(dt/t\), starting at that smallest distance and adding the boundary term at \(\delta\), gives
\[
 \limsup_{M\to\infty}\int_{0<\operatorname{dist}(x,Z)<\delta}
       \log\!\left(\frac1{\operatorname{dist}(x,Z)}\right)d\nu_{n,M}
          \ll_F \delta\log(2/\delta).
\]
In this calculation the counting error integrated down to the minimum is \(O_F(\log^2(2M)/M)\) for each fixed \(\delta\).
The same limiting tail bound holds for Haar measure by its uniform first marginal.
By (3), the negative logarithmic tails are uniformly negligible as the cutoff tends to infinity.
The positive part is bounded, and applying (1) first to the continuous truncations \(\max(\log|F|,-K)\) and then sending \(K\to\infty\) proves the first convergence in (2).

Condition (1) forces \(n\to\infty\), since an infinite constant subsequence would have a fixed nontrivial character identically one.
The measures of \((x,x^n)\) with \(x\) distributed by circle Haar probability converge to torus Haar probability, because the integral of each nonconstant character is eventually zero.
Their first marginal is exactly circle Haar, so (3) gives the same negligible negative tails, including when \(Z\) contains a torsion projection.
This proves the second convergence in (2), also in the continuous zero-free case.
If a self-reciprocal \(F\) has at least two distinct exponents of \(Y\) and has a curve of torus zeros, it fails both hypotheses.

The individual terms \(\log|\operatorname{Res}(F_n,\Phi_m)|/m\) lie between zero and \(\log^+\|F\|_1\), where \(\|F\|_1\) is the sum of absolute coefficient values.
The lower bound uses integrality and nonvanishing, and the upper bound uses \(\varphi(m)\le m\).
Consequently when \(m(F)>0\), a positive proportion depending only on \(F\) of the orders \(m\le M\) satisfy \(\log|\operatorname{Res}(F_n,\Phi_m)|\ge c_F m\).
This assertion counts conductor levels in the finite resultant sum, allowing primes dividing the conductor itself.
When the substitution itself, after monomial normalization, is the irreducible minimum of a unit of degree \(d\asymp n\) with \(m(F)>0\), it gives a positive linear lower bound at every \(M=L\sqrt{d\log(2d)}\) with \(L>0\) fixed.
Thus the vanishing required by the [critical-scale condition for sequences of units of measure tending to zero](Yin_C_G0147_v6.md#scale) fails throughout this class.
The [finite-order sum](Yin_C_G0147_v6.md#harmonic) and its [place decomposition](Yin_C_G0147_v6.md#places) concern the full primitive resultants in (2).

<a id="trinomial"></a>
## All degrees of the Selmer family and exact initial zeros of the sum

For \(F(X,Y)=Y-1-X\) any common torus zero with \(F^\#\) must have \(x^2+x+1=0\).
Algebraically, substituting \(Y=1+X\) into \(F^\#\) gives \(-(X^2+X+1)/(X(1+X))\), proving the required relative primality.
At either of these two projected points \(x\) has order three and \(1+x\) has order six, so \(F(x,x^n)\ne0\) for every \(n\).
There are no other torsion zeros of the substitution, since \(|1+x|=1\) on the circle forces \(x\) to be one of those points.
The polynomials \(F_n=z^n-z-1\), \(n\ge3\), are [irreducible integer units and preserve degree at every positive power](Yin_C_G0345_v191.md#algebraic).
Their [limiting logarithmic Mahler measure](Yin_C_G0345_v191.md#statement) is
\[
       c_*=\int_{\mathbb T}\log^+|1+x|\,dm_{\mathbb T}(x)>0 ,
\]
also the two-variable measure by Jensen's formula in \(Y\).
Thus for every fixed \(L>0\) and \(M=L\sqrt{n\log n}\) their normalized sum in (2) tends to \(c_*/\zeta(2)>0\) along all degrees.
Nevertheless any positive integer \(H\) admits arbitrarily large \(n\equiv1\bmod\operatorname{lcm}(1,\ldots,H)\).
For every \(m\le H\) and every \(m\)-th root \(x\) one then has \(F_n(x)=-1\), so every one of these primitive resultant contributions is exactly zero after taking logarithms.
Taking \(H\to\infty\) gives a sequence with an unbounded initial interval of zero contributions and the same positive asymptotic at \(L\sqrt{n\log n}\).

<a id="reciprocal"></a>
## A reciprocal family with a lower bound at every individual order

For \(n=3^j,\ j\ge1\), let
\[
     P_n(z)=z^{2n}-9z^n+1-2(z^{n+1}+z^{n-1}).
\]
This is monic reciprocal of degree \(2n\) with constant term one, and its reduction modulo two is the [irreducible \(\Phi_{3n}\) in that characteristic](Yin_C_G0905_v8.md#family).
Thus \(P_n\) is irreducible over \(\mathbb Q\) and its roots are algebraic units.
On the circle its modulus is \(9+4\cos\theta-2\cos(n\theta)\), between 3 and 15.
It follows that \(\log3\le m(P_n)\le\log15\) and for every \(m\ge1\),
\[
          \log|\operatorname{Res}(P_n,\Phi_m)|\ge\varphi(m)\log3 .
 \tag{4}
\]
Here the underlying Laurent polynomial \(Y+Y^{-1}-9-2(X+X^{-1})\) is zero-free on the entire torus.

The house of \(P_n\) tends to one and every positive power of each root has full degree \(2n\).
To prove this write an exterior root as \(z=e^{s+i\theta}\), \(s>0\), and put \(c=\cos\theta\).
Taking real and imaginary parts of \(z^n+z^{-n}=9+2(z+z^{-1})\) gives
\[
       1=
       \frac{(9+4\cosh(s)c)^2}{4\cosh^2(ns)}
       +\frac{4\sinh^2(s)(1-c^2)}{\sinh^2(ns)} .
\]
The right side is strictly convex in \(c\), because \(\tanh(ns)>\tanh(s)\), and its value at \(1\) strictly exceeds its value at \(-1\).
Consequently \(2\cosh(ns)\le9+4\cosh(s)\), with equality only for \(\theta=0\bmod 2\pi\).
There is a unique \(s_n>0\) at equality, since \(2\cosh(ns)-4\cosh s-9\) starts negative, has positive derivative on \((0,\infty)\), and tends to infinity.
The positive root \(e^{s_n}\) is the unique conjugate of maximal modulus.
For each positive power its image has a singleton conjugate fiber, and the equal embedding multiplicities above each conjugate of that image give full degree.
For fixed \(s>0\) the left side of the equality tends to infinity with \(n\), hence \(s_n\to0\) and \(ns_n\to\operatorname{arcosh}(13/2)\).
In fact for the minimum of the \(k\)-th power the right side of (4) is multiplied by \(k\), since the absolute value at a unit point \(x\) is the product of \(|P_n(w)|\) over the \(k\) solutions \(w^k=x\).
This family gives the finite-order lower bound with full power degrees and bounded positive measure, including while all conjugate moduli tend uniformly to one by reciprocity.

## Assessment history

### Decision toric-cyclotomic-limits

| Field | Value |
| --- | --- |
| date | 2026-12-10T18:36 |
| status | proved |
| reason | The denominator criterion, limiting sum on the stated fixed Laurent families, and the two irreducible examples give actual low-order resultant lower bounds at the original degree scale. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Sampling criterion](#sampling) | Sampling criterion. |
| argument | [Limiting resultants](#resultants) | Limiting resultants. |
| argument | [Selmer family](#trinomial) | Selmer family. |
| argument | [Reciprocal family](#reciprocal) | Reciprocal family. |
| dependency | [Harmonic sum](Yin_C_G0147_v6.md#harmonic) | Harmonic sum. |
| dependency | [Place decomposition](Yin_C_G0147_v6.md#places) | Place decomposition. |
| dependency | [Critical scale](Yin_C_G0147_v6.md#scale) | Critical scale. |
| dependency | [Algebraic separation](../audits/literature/Wus02/Yin_U001.md#wus02-u001) | Algebraic separation. |
| dependency | [Selmer irreducibility](Yin_C_G0345_v191.md#algebraic) | Selmer irreducibility. |
| dependency | [Limiting trinomial measure](Yin_C_G0345_v191.md#statement) | Limiting trinomial measure. |
| dependency | [Order modulo a power of three](Yin_C_G0905_v8.md#family) | Order modulo a power of three. |
| review | [Independent review of sampling and finite order bounds](../audits/reviews/Yin_R_G1257_v1.md#finding) | Independent review of sampling and finite order bounds. |

## Current assessment

[Selected decision](#decision-toric-cyclotomic-limits)
