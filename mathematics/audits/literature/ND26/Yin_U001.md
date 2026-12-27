---
author: Yin
---

# An asymmetric height estimate from two Witt steps

<a id="nd26-u001"></a>
## Scope and normalization

On 27 December 2026 UTC I checked the proof of Theorem 2.1, [Hexagon 2612.05226v1](readme.md#edition), §2, printed and PDF pp. 5–10.
I read the extracted text and inspected those six rendered pages.
The theorem controls the excess over the first powers of primes at \(x-1\).
Its appeal to Witt vanishing is a separate, nonstandard input.
The [specialization of the primary formal source](../Ser26/Yin_U001.md#ser26-u001) records what is used and how it was checked.

For a number field \(F\) of degree \(d\) put \(\mathcal L=1+\log d\), \(\delta_F=\log|\operatorname{disc}F|/d\).
Write \(\langle\cdot\rangle\) for the sum over places with weights \([F_v:\mathbb Q_v]/d\), where absolute values extend those on the base.
For \(x\in F\setminus\{0,1\}\) put
\[
  h=h(x)=\langle\log^+|x|_v\rangle,\qquad
  \rho=\frac1d\sum_{\operatorname{ord}_{\mathfrak p}x\ne0}\log N\mathfrak p,
  \qquad
  E=h(x-1)-\frac1d\sum_{\operatorname{ord}_{\mathfrak p}(x-1)>0}\log N\mathfrak p .
\]
The two sums on prime ideals are over finite places.
The second sum counts only zeros and counts each prime once.
Theorem 2.1 on p. 6 gives, with absolute implied constant and integer \(R\ge4\),
\[
 E\ll \frac hR+R^3\rho+
              R^{C_*}\big(\mathcal L^{C_*}+\delta_F\big).
\]
The proof on p. 10 takes \(C_*=32^{18}\).
In particular the power of \(R\) on the last term also multiplies the root discriminant logarithm.
Section 3 needs the dependence on both \(R\) and \(F\).

<a id="charts"></a>
## Local expressions in Lemma 2.2

For the local calculation on pp. 6–7 set
\[
  B=R^2,\quad D=B-1,\quad K=2B,\quad
  L_v=-\log|x|_v,\qquad J_v=\log^+|x-1|_v^{-1}.
\]
Let \(\sigma_v=(\log p)/e_v\) at a finite place over \(p\) of ramification \(e_v\), zero elsewhere.
The local degree is \(e_v f_v\) at that prime.
Thus the weighted contribution of one step \(\sigma_v\) is \((\log N\mathfrak p)/d\).
By the product formula,
\[
  \langle L_v\rangle=0,\quad\langle|L_v|\rangle=2h,\quad
  \langle(J_v-\sigma_v)_+\rangle=E,\quad
  \langle\sigma_v\mathbf1_{L_v\ne0}\rangle=\rho .
\]
For \(x=c+U^k w\), let \(s=-\log|U|_v\) and \(\lambda=U^\nu\).
The four rows for \((c,k,U,\nu)\), in order \(0,+,-,1\), are
\[
     (0,0,1,0),\quad (0,K,u,-DK+B),\quad
     (0,-K,u,B(K+1)),\quad (1,2,u,-R).
\]
One needs \(s\ge0\) and \(-\log|x-c|_v\ge ks\).
At finite places of positive \(L_v\) round \(L_v/K\) down in steps of \(\sigma_v\), and at negative \(L_v\) round \(-L_v/K\) up.
For \(L_v=0\) round \(J_v/2\) down.
Use the corresponding row \(+,-,1\) if \(s>0\), and row 0 otherwise.
This realizes the two inequalities, including when a positive \(L_v\) rounds to zero.
At an infinite place take row 1 if \(J_v>2\), with \(J_v/2-1<s\le J_v/2\).
Then \(|L_v|\le1\) by the triangle inequality.
For \(J_v\le2\) use row \(+\) with \(L_v/K-1<s\le L_v/K\) when \(L_v>K\), row \(-\) with \(-L_v/K<s\le -L_v/K+1\) when \(L_v<0\), and row 0 in the rest.

For either middle row with \(s=|L_v|/K\) the value of \(\nu s\) is
\(-DL_v+(-L_v)_++(B/K)|L_v|\).
Rounding at a finite place with \(L_v\ne0\) increases it by at most \(B(K+1)\sigma_v\), also for a change to row 0.
At these places \(J_v=0\).
At a finite place with \(L_v=0\), one has \(2s\ge (J_v-\sigma_v)_+\) by integrality of \(J_v/\sigma_v\).
At infinity the rounding cost of the middle rows is at most \(B(K+1)\), and a term \(R\) covers the deduction \((R/2)J_v\) for \(J_v\le2\).
Row 1 loses at most \(R\) from its rounding and \(O(B)\) from the bounded \(L_v\).
On the remaining range \(0\le L_v\le K,\ J_v\le2\) the cost is at most \(DK+R\).
These estimates fit the error \(10BK(\sigma_v\mathbf1_{L_v\ne0}+\mathbf1_{v\mid\infty})\) in the upper bound for
\[
              \nu s+DL_v-(-L_v)_+-(B/K)|L_v|+(R/2)(J_v-\sigma_v)_+ .
\]
Average, use \(K=2B\) and change sign for \(\log|\lambda|_v\).
This gives (2.2), with lower bound \(RE/2-2h-10BK(1+\rho)\).

<a id="approximation"></a>
## One auxiliary number at all places

On p. 7 the ideal \(I\) prescribes the positive finite orders of \(u\).
At a prime with the chosen \(s>0\) use the exponent \(s/\sigma_v+1\) in \(I\) and a residue of exact order \(s/\sigma_v\).
The Chinese remainder theorem supplies a single translate of \(I\) in \(\mathcal O_F\) with all these orders.
At the other finite places the choice was row 0, with \(U=1\).
At infinity let \(t_v\) be the left endpoint of the allowed interval for \(s\) and zero for row 0.
Extend \(t_v\) by zero at finite places.
Then
\[
  A_0=\frac{\log NI}d\le6h+2,\qquad
  T_0=\langle t_v\rangle\le3h+1,\qquad M=\delta_F+A_0+T_0 .
\]
Indeed \(s\le |L_v|+J_v\) at the finite places and \(s+\sigma_v\le2s\) for the positive prescribed orders.
Also \(t_v\le|L_v|+J_v\) and \(\langle J_v\rangle=h(x-1)\le h+\log 2\).

Use the real Euclidean structure \(\operatorname{Tr}(z\bar w)\) at infinity and multiplication \(S\) by \(e^{t_v}\) componentwise.
The trace dual of \(I\) is \(\mathfrak D_F^{-1}I^{-1}\), since \(zI\) pairs integrally with \(\mathcal O_F\) exactly when \(zI\subseteq\mathfrak D_F^{-1}\).
Here we use the [different and its norm](../Con26g/Yin_U001.md#con26g-u001).
Complex conjugation on the components and \(S^{-1}\) give the Euclidean dual of \(SI\).
Before scaling, an element other than zero of the fractional ideal has norm of absolute value at least \(\exp(-d(\delta_F+A_0))\) by containment of its principal ideal.
The scaling multiplies the product of moduli with the complex multiplicities by \(\exp(-dT_0)\).
The arithmetic and geometric mean inequality on the squared moduli therefore gives a dual Euclidean first minimum at least \(\sqrt d\,e^{-M}\).

For the covering step the preprint cites [6], Theorem 2.2, for a sharper constant.
I did not verify that original locator.
The following substitution in the same argument suffices for exactly the stated height conclusion.
I used [Ban95, the cube bound](../Ban95/Yin_U001.md#cube-covering) and the [checked comparison sign](../Ban95/Yin_U001.md#comparison-sign).
In orthonormal coordinates the dual first minimum for the sum norm is at least the Euclidean one.
The Euclidean covering radius is at most \(\sqrt d\) times the one for the maximum norm, hence is bounded by
\[
                    R_0=4d\,e^M\sqrt{\log(8d)/\pi}.
\]
This changes only the lower threshold for the denominator in the argument on p. 7.

Take a prime \(p_0\) prime to \(NI\) with \(p_0\ll1+\log NI\).
For example the [prime count at modulus one](../Ked07/Yin_U001.md#siegel-walfisz) gives \(\gg x/\log x\) primes in \((x/2,x]\) for large \(x\).
Their product exceeds \(NI\) for \(x\) a sufficiently large absolute multiple of \(1+\log NI\).
Choose the least power \(b\) of \(p_0\) at least \(8R_0\).
The scaled translate contains a point \(Sz\) at Euclidean distance at most \(b/8\) from the vector with component \(2b/3\) at each place.
This also bounds each component difference.
Thus for \(u=z/b\) we have
\[
            e^{-1}< 2/3-1/8\le e^{t_v}|u|_v\le 2/3+1/8<1
\]
at infinity.
This realizes the required intervals, and the prescribed positive orders are unchanged.
Since \(z\) is integral and all infinite moduli of \(u\) are less than one,
\[
                 h(u)\le\log b\le\log(8R_0)+\log p_0
                                      \ll h+\mathcal L+\delta_F .
\]
Here \(\log(1+\log NI)=\log(1+d A_0)\le\log d+A_0\).
This verifies the required estimate with an absolute constant.

<a id="witt"></a>
## From the Witt input to Lemma 2.3

The field on p. 7 is \(k=\overline{\mathbb F}_\ell\), with the overline visible in the rendering.
It is infinite.
Use \(Y=R^{32},\ A=32^{18}\) and \(H\ge R^A(\mathcal L^A+\delta_F)\) with \(H/Y^2\le h(x)\le H,\ h(u)\le H\).
I matched the [two-step input on pp. 8–9](../Ser26/Yin_U001.md#chain) at precisely this range.
Its Witt operations are determined by the two ghost coordinates \(X\) and \(X^\ell+\ell Z\) over the universal integer polynomial ring.
Equating these before reduction gives the following carry in the second coordinate of a sum,
\[
                C(X,T)=-\sum_{j=1}^{\ell-1}
                           \frac{\binom{\ell}{j}}\ell X^j T^{\ell-j}.
\]
These coefficients are integral.
The product of \((X,Z)\) and \((T,V)\) has second coordinate \(X^\ell V+T^\ell Z\) after reduction.
This verifies the operations used in the paper directly.

Use one family of four charts with two functions \(U,(x-c)U^{-k_0}\) and multiplier \(U^\nu\), writing \(k_0\) for the chart exponent.
Use a second family of two empty coordinate lists with multipliers \(1,x\).
The width is \(7+4(2+2)+2(0+2)=27\).
Every defining polynomial in \(x,u,u^{-1}\) has degree at most \(B(K+1)\le Y\) and coefficient length at most two.
The second family can realize mean \(h(x)\), since it chooses the larger multiplier in modulus at each place.
If the first also realizes mean at least \(H/Y^2\), the theorem gives arbitrarily large primes with one Witt point and valuation sets fixed in advance of the polynomial tests.

Suppose (2.4)–(2.5) on p. 9 hold.
At the Witt point \(\boldsymbol x=(\xi_0,\xi_1)\) the chart expression \((c,0)+_W\boldsymbol U^{k_0}\cdot_W\boldsymbol w\) equals \(\boldsymbol x\).
In particular \(c\) is zero or one and its Witt vector is exactly \((c,0)\).
For each \(G_i\), (2.5) verifies (2.3) on the first valuation set by the nonarchimedean triangle inequality with weights \(1,\ell\).
On the second set, at a pair with parameter \(t\), the resulting values of all \(G_i\) are bounded by \(e^{-t Y^2\ell}\).
The values of all \(A_i\) are bounded by \(e^{t(Y^2\ell-1)}\) since their weights have the strict upper bound \(Y^2\ell\).
Thus the nonzero univariate polynomial in (2.4) has value of modulus at most \(e^{-t}\).
If \(|\xi_0|>1\) then \(t>0\), whereas the highest term dominates all others and has modulus at least one.
Consequently \(|\xi_0|\le1\) throughout the second set.
The second family now passes (2.3) there with test one, forcing \(\pi(1)=0\), impossible for a unital map to \(k\).
This proves the strict upper bound on the first mean in Lemma 2.3.

<a id="auxiliary"></a>
## Differentiation and elimination on pp. 9–10

Take a prime \(\ell>(K+1)B\).
For \(D\ell\le i+\ell j\le B\ell\), each \(0\le j\le D\) permits \(\ell+1\) nonnegative \(i\), with one further term \(Z^B\).
The \(B(\ell+1)+1\) dimensions exceed the \((R+1)(R+2)\ell/2\) possible conditions for vanishing below weight \((R+1)\ell\) after translation by \((1,0)\), since \(R\ge4\).
Thus the nonzero \(P\) of §2.3 exists.
The derivative of the carry in \(X\) is \(X^{\ell-1}-(X+c)^{\ell-1}\), by the binomial identity before reduction.
The chain rule now shows that
\(\partial=\partial_X-X^{\ell-1}\partial_Z\) commutes with the pullback of Witt translation by \((c,0)\).
It lowers weight by one on each surviving term.
For \(P_a=\partial^aP,\ 0\le a\le B\), the lower weight bounds are \(D\ell-a\) at zero and \((R+1)\ell-a\) after translation by one.

For Lemma 2.4 the second coordinate of \(\boldsymbol U^{k_0}\cdot_W\boldsymbol w\) is
\[
           U_0^{k_0\ell}w_1+
                      k_0 U_0^{(k_0-1)\ell}U_1 w_0^\ell .
\]
This follows also for negative \(k_0\) since the inverse of \(\boldsymbol U\) is \((U_0^{-1},-U_0^{-2\ell}U_1)\).
For a monomial of weight \(t\ell=i+\ell j\) after translation, choose the second summand \(b\) times in the \(j\)-th power of this coordinate.
After insertion of \(U_0^{\ell\nu}\), the exponent of \(U_0\) is \(\ell(\nu+k_0t-b)\) with \(0\le b\le j\le t\).
It is therefore at least \(\ell(\nu+(k_0-1)t)\).
The lower bounds for the expression in parentheses are respectively
\[
       1-(K-1)a/\ell,\qquad (K+1)(B-t),\qquad 1-a/\ell
\]
in rows \(+,-,1\).
Each is nonnegative by the lower weight bounds, \(t\le B\) and the restriction on \(\ell\).
The total weight of each surviving term is \(\ell(\nu+(k_0+1)t)\le 4B(K+2)\ell\).
In row 0 the original weight bound suffices.
Thus the prescribed factor clears the negative powers and gives (2.5).

For Lemma 2.5, \(\partial^\ell\) is a derivation by the iterated product rule in characteristic \(\ell\).
It kills \(X\) and sends \(Z\) to \(-(\ell-1)!=1\), by pairing inverse residues modulo \(\ell\).
Thus it equals \(\partial_Z\).
If an irreducible \(J\) of positive \(Z\)-degree divides every \(P_a\), write \(P=J^e M\) with \(J\nmid M\).
Then \(1\le e\le B<\ell\).
In \(\partial^eP\bmod J\), only the \(e!\) terms differentiating each copy of \(J\) exactly once remain.
It follows that \(J\mid\partial J\).
The principal ideal would be stable under \(\partial^\ell=\partial_Z\), contradicting \(0<\deg_Z J<\ell\).
Gauss's lemma therefore gives gcd one in \(k(X)[Z]\).
When \(P\) depends on \(Z\), each of its finitely many distinct irreducible factors there excludes a proper linear subspace of the coefficient choices for a linear combination \(Q\) of the \(P_a\).
Infinitude of \(k\) permits avoiding all of them.
The nonzero resultant of \(P,Q\) in \(Z\) can be written as their combination by the adjugate of the Sylvester matrix.
Its size is at most \(2B\) and each entry has \(X\)-degree at most \(B\ell\).
The coefficients in the combination have \(Z\)-degree less than \(B\), so weight at most \((2B-1)B\ell+(B-1)\ell<2B^2\ell\).
For a nonzero constant in \(Z\) one may instead take its \(\deg_Z P\)-th power when that constant is \(Q\), or simply \(P\) if \(P\) itself is constant in \(Z\).
This gives (2.4) since \(2B^2<Y^2\).

<a id="conclusion"></a>
## Range and conclusion

For bounded \(R\) the upper bound \(E\le h+\log 2\) suffices after changing the absolute constant.
The same is true if \(h<R^A(\mathcal L^A+\delta_F)\).
In the remaining case take \(H=Rh\) and \(R\) sufficiently large in absolute terms.
Lemma 2.2 ensures \(h(u)\le H\), while \(h(x)\ge H/Y^2\).
Also \(4B(K+2)<Y^2\), as needed above.
The strict upper bound of Lemma 2.3 combined with (2.2) yields
\[
            RE/2-2h-10BK(1+\rho)<H/Y^2\le h .
\]
With \(BK=2R^4\), division by \(R/2\) gives the asserted estimate since the constant term \(40 R^3\) is absorbed by \(R^A\mathcal L^A\).

I found no missing implication in §2 with the two-step input at the [recorded evidence depth](../Ser26/Yin_U001.md#verification) and the covering substitution above.
I accept (2.1) at that scope.
I did not inspect the original proof of [6], reproduce the formalization of Witt vanishing or verify the subsequent ramification and specialization arguments as part of this unit.
