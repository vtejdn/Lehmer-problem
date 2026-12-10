---
author: Yin
---

# Finite power sums of squarefree cyclotomic products with prescribed power resultants

## Inputs

The [Euler product for normalized net traces](../ledger/Yin_L_G0034_v1.md#finite-nettrace-repair) gives the integrality condition on power sums.
The [cyclotomic resultant formula](../ledger/Yin_L_G0462_v54.md#cyclotomic-clearing) evaluates the factors of each complete resultant.
The [mixed-power convention](Yin_C_G0231_v1.md#mixed-power-resultant-identities) retains all original root indices after powering.
The [angular Fourier expansion](Yin_C_G0001_v1.md#two-frequency-linear-coupling-control) and the [integral over chord distances](Yin_C_G0905_v1.md#certificate) specify the two energy quantities used below.

<a id="finite-prefix"></a>
## Which finite power sums occur

Fix an integer \(H\ge1\) and a finite nonempty set of primes \(\mathcal P\).
Write \(S=\prod_{p\in\mathcal P}p\).
An integer \(n>1\) will be called \(\mathcal P\)-smooth when every prime divisor of \(n\) belongs to \(\mathcal P\).
Given \(u_1,\ldots,u_H\in\mathbb Z\), put
\[
 U=\max_{1\le k\le H}|u_k|,\qquad
 b_j=\frac1j\sum_{h\mid j}\mu(j/h)u_h\quad(1\le j\le H).
\]
Here \(\mu\) is the Möbius function.
For a monic polynomial \(P\) with roots \(\alpha_1,\ldots,\alpha_d\), write \(s_k(P)=\sum_i\alpha_i^k\) and \(D_n(P)=\prod_iP(\alpha_i^n)\).
Thus \(|D_n(P)|=|\operatorname{Res}(P^{[n]},P)|\), where \(P^{[n]}(X)=\prod_i(X-\alpha_i^n)\).

For \(U>0\), the conditions \(b_j\in\mathbb Z\) for \(1\le j\le H\) are necessary and sufficient for the existence of a squarefree product \(P\) of cyclotomic polynomials, with all root orders greater than two, such that \(s_k(P)=u_k\) for \(1\le k\le H\).
One can require, simultaneously for every \(\mathcal P\)-smooth \(n>1\),
\[
 |D_n(P)|=\Phi_n(1)^d=
 \begin{cases}
 p^d,&n=p^a,\ p\in\mathcal P,\ a\ge1,\\
 1,&n\text{ has at least two distinct prime divisors},
 \end{cases}
 \qquad
 \min_{i,j}|\alpha_i^n-\alpha_j|\ge\frac{c_{H,\mathcal P}}d.        \tag{1}
\]
There are positive constants \(a_H,A_{H,\mathcal P},c_{H,\mathcal P}\) such that every squarefree cyclotomic realization has degree \(d\ge a_H U^2\), and the construction giving (1) has degree \(d\le A_{H,\mathcal P}U^2\).
In particular the minimum degree with (1) has order \(U^2\) for fixed \(H,\mathcal P\).
The zero vector is realized by the empty product of degree zero, with \(D_n=1\).
A positive-degree realization of the zero vector is given below as well.

To verify necessity, let \(F(T)=T^dP(1/T)=\prod_i(1-\alpha_iT)\).
For every monic integer \(P\), the formal series \(F\) has a unique expansion \(\prod_{j\ge1}(1-T^j)^{v_j}\) with \(v_j\in\mathbb Z\).
After the first \(j-1\) factors have been removed, write the quotient as \(1+cT^j+O(T^{j+1})\) and take \(v_j=-c\).
Taking \(-TF'(T)/F(T)\) gives \(s_k(P)=\sum_{j\mid k}jv_j\), so inversion gives \(v_j=b_j\) throughout the prescribed range.

<a id="signed-blocks"></a>
## Cyclotomic blocks for the prescribed power sums

On \(1\le k\le H\) set \(E_j(k)=j\mathbf1_{j\mid k}\), with \(E_j=0\) for \(j>H\).
Divisor inversion gives \(u=\sum_{j=1}^H b_jE_j\).
For positive integers \(m\) write \(c_m(t)=\sum_{\operatorname{ord}\zeta=m}\zeta^t\).
Inclusion and exclusion among the roots of \(X^m-1\) gives
\[
 c_m(t)=\sum_{e\mid(m,t)}e\mu(m/e).
\]
Primitive roots of coprime orders multiply bijectively onto the primitive roots of the product order, so \(c_{ab}(t)=c_a(t)c_b(t)\) when \((a,b)=1\).

Take a squarefree \(m>1\) coprime to \(2SH!\) and put \(B_{j,m}(X)=\Phi_{Sm}(X^j)\).
For \(1\le k\le H\), summing on each fiber of \(X^j=\zeta\) gives zero when \(j\nmid k\) and gives \(j c_{Sm}(k/j)\) otherwise.
For \(j\mid k\) we have \((m,k/j)=1\) and \(c_m(k/j)=\mu(m)\).
Thus the vector of the first \(H\) power sums of one block is
\[
 \mu(m)V_j,\qquad V_j=\sum_{e\mid S}\mu(S/e)E_{je}.
\]
The coefficient of \(E_j\) in \(V_j\) is \(\mu(S)=\pm1\), and each other nonzero term has an index strictly larger than \(j\).
The change of coordinates from \(V_1,\ldots,V_H\) to \(E_1,\ldots,E_H\) is therefore triangular with integral inverse.
For integral \(b_j\) there are unique \(t_j\in\mathbb Z\) with \(u=\sum_j t_jV_j\).
This includes \(H=1\), for which \(t_1=\mu(S)u_1\).
Let \(B=\sum_j|t_j|\).
Both changes of coordinates are fixed finite linear maps for \(H,\mathcal P\), so \(B\ll_{H,\mathcal P}U\), and \(B\ge1\) when \(U>0\).
For each \(j\), take \(|t_j|\) distinct blocks with \(\mu(m)=\operatorname{sgn}(t_j)\), omitting the terms with \(t_j=0\).

<a id="incomparable-orders"></a>
## Choosing orders with prescribed Möbius signs

For any specified list of \(B\ge1\) signs there exist \(B\) such \(m_i\), each \(O_{H,\mathcal P}(B)\), with no \(m_i\) dividing any different \(m_l\).
Fix a prime \(q\) exceeding \(2,H\) and all primes in \(\mathcal P\), and put \(W=2SH!q\).
For \(L\le k<2L\) consider \(v=1+Wk\), so \((v,W)=1\).
For each prime \(r\nmid W\), the integers \(k\) for which \(r^2\mid v\) occupy one residue class modulo \(r^2\).
Only \(r\le\sqrt{2WL+1}\) enter.
The number of nonsquarefree candidates is at most
\[
 L\sum_{h=2}^{\infty}h^{-2}+\sqrt{2WL+1}
 \ \le\ \tfrac34 L+\sqrt{2WL+1}.
\]
The last sum bound follows by separating \(h=2\) and integrating \(x^{-2}\) from \(2\) to infinity.
Taking \(L=256(W+1)(B+1)\) leaves at least \(L/8\ge B\) squarefree candidates.
Choose \(B\) different \(v_i\) from this interval.
The choices \(m_i=v_i\) and \(m_i=qv_i\) are both squarefree, coprime to \(2SH!\), and have opposite Möbius signs.
Choose the prescribed sign at each index.
If \(m_i\mid m_l\), then \(v_i\mid v_l\) since \((v_i,q)=1\).
The largest candidate is less than twice the smallest, so this forces \(v_i=v_l\) and \(i=l\).
The bound \(m_i\le q(1+2WL)\) proves the stated size bound.

Let \(P\) be the product of the selected blocks \(B_{j_i,m_i}\).
Each block is monic, reciprocal and squarefree, since \(\Phi_{Sm_i}\) has simple nonzero roots and the fibers of \(X^{j_i}\) there are simple.
For every root \(\alpha\) of that block, the part of \(\operatorname{ord}(\alpha)\) supported on primes outside \(2SH!\) is precisely \(m_i\).
Indeed \(\alpha^{j_i}\) has order \(Sm_i\), and powering by \(j_i\le H\) preserves all prime exponents outside \(2SH!\).
Thus each root has order greater than two and different blocks have disjoint roots.
We have \(s_k(P)=u_k\) for \(1\le k\le H\) and
\[
 d=\sum_i j_i\varphi(Sm_i)\le BHS\max_i m_i\ll_{H,\mathcal P}U^2.
                                                                    \tag{2}
\]

<a id="smooth-resultants"></a>
## Complete power resultants

Fix any \(\mathcal P\)-smooth \(n>1\) and put \(g=\operatorname{rad}(n)\), the product of its distinct prime divisors.
Within one block \(B_{j,m}\), write \(M=Sm\).
Each primitive \(M\)-th root has \(j\) preimages under the map \(\alpha\mapsto\alpha^j\).
The powers \(\zeta^n\) of the primitive \(M\)-th roots cover all primitive \(M/g\)-th roots with common multiplicity \(\varphi(M)/\varphi(M/g)\).
Indeed \(M\) is squarefree, \((M,n)=g\), reduction of units modulo \(M\) onto the units modulo \(M/g\) is surjective, and \(n/g\) is a unit modulo \(M/g\).
Consequently
\[
 |D_n(B_{j,m})|
 =\left|\operatorname{Res}(\Phi_{M/g},\Phi_M)\right|^{
              j\varphi(M)/\varphi(M/g)}
 =\Phi_n(1)^{j\varphi(M)}.                                        \tag{3}
\]
In the last equality the two distinct cyclotomic indices have ratio \(g\), which is either a prime \(p\) or has at least two distinct prime divisors.

For different blocks \(i,l\), the orders of a powered root \(\alpha^n\) from \(i\) and a root from \(l\) retain their respective parts \(m_i,m_l\) outside \(2SH!\).
Their orders are incomparable under divisibility.
The full powered root multiset of each cyclotomic factor consists of all primitive roots of its new order with equal multiplicity.
The cross resultant is therefore a product of cyclotomic resultants at incomparable indices, all of absolute value one.
Multiplying (3) and all ordered cross resultants proves the value of \(|D_n(P)|\) in (1), with all multiplicities.
This comparison uses the original polynomial on one side and its full \(n\)-th powers on the other.

<a id="degree-separation"></a>
## The lower degree bound and separation at inverse degree

There is an absolute \(C\) for which \(\#\{a\ge1:\varphi(a)\le x\}\le Cx\) for \(x\ge1\).
To see this, set \(h_p=(1-1/p)^{-2}-1\) for primes \(p\).
Expanding the product over the primes dividing \(a\) and bounding the number of multiples of each squarefree divisor gives
\[
 \sum_{a\le y}\left(\frac{a}{\varphi(a)}\right)^2
 \le y\prod_p(1+h_p/p)\ll y .
\]
The product converges since \(h_p/p=O(p^{-2})\).
In \(2^ix<a\le2^{i+1}x\), a value \(\varphi(a)\le x\) forces \(a/\varphi(a)>2^i\).
The displayed bound counts \(O(2^{-i}x)\) such values.
Summing over \(i\ge0\) and including \(a\le x\) proves the estimate.

For any squarefree cyclotomic product with \(t\) factors, arrange the \(t\) distinct indices by nondecreasing totient.
The totient in position \(i\) is at least \(i/C\), so the degree is at least \(t(t+1)/(2C)\).
Each factor contributes at most \(\sigma(k)=\sum_{h\mid k}h\) in absolute value to \(s_k\), by the formula for \(c_m(k)\).
Thus \(U\le t\max_{k\le H}\sigma(k)\), proving \(d\ge a_H U^2\).

Every root of the constructed product has order at most \(j_iSm_i\ll_{H,\mathcal P}U\), and powering can only decrease this order.
For a \(\mathcal P\)-smooth \(n>1\), (3) and the cross resultants give \(\alpha_i^n\ne\alpha_j\) for every pair.
Two distinct roots of unity of orders \(a,b\) have distance at least \(2\sin(\pi/\operatorname{lcm}(a,b))\ge4/\operatorname{lcm}(a,b)\).
Their least common multiple is at most \(ab\ll_{H,\mathcal P}U^2\), hence the distance is \(\gg_{H,\mathcal P}1/U^2\).
The lower bound on \(d\) proves the remaining assertion of (1).
Choose \(0<c_{H,\mathcal P}\le1\) throughout.
For a positive-degree realization with \(U=0\), take the single block \(\Phi_{Sv}(X^{H+1})\) for a fixed prime \(v>\max(2,H+1,\max\mathcal P)\).
All its power sums through \(H\) vanish by fiber summation, (3) still applies, and all root orders divide \((H+1)Sv\).
Reducing \(c_{H,\mathcal P}\) if necessary includes this one fixed polynomial in the separation bound.

<a id="two-frequencies"></a>
## Two prescribed frequencies and the distance cutoff

Take any \(N\ge1\), set \(H=2N\), and include \(2\) in \(\mathcal P\).
For each positive multiple \(A\) of \(\operatorname{lcm}(1,\ldots,2N)\), choose \(u_1=A,\ u_2=-A,\ u_k=0\) for \(3\le k\le2N\).
The integer \(A\) is divisible by every denominator in the formula for \(b_j\), so the construction applies.
Its degree satisfies \(d\asymp_{N,\mathcal P}A^2\).
The normalized angular moments are \(s_k(P)/d\), since every root lies on the unit circle and the full spectrum is closed under conjugation.
The actual signed sum through frequency \(N\), for \(0<r\le1\), is exactly
\[
 -\sum_{k=1}^{N}\frac{r^k}{k}s_k(P)s_{2k}(P)=rA^2 .
\]
For example \(N=1,\ \mathcal P=\{2\},\ A=2\) is realized by \(\Phi_6\Phi_{10}\), of degree six.
For each fixed input the full Abel limit is \(d\log2\), since the finite sum of \(\log|1-r\alpha_i^2/\alpha_j|\) converges at \(r=1\) to \(\log|D_2(P)|\).
Thus the tail after \(N\) has signed Abel limit \(d\log2-A^2\).

For unit-circle roots, the distance \(\delta\) in the cutoff identity equals the chord distance.
For each \(p\in\mathcal P\) and \(0<s\le c_{H,\mathcal P}/d\), (1) gives \(\sum_{i,j}\log^+(s/|\alpha_i^p-\alpha_j|)=0\).
Applying the layer integral to this finite, collision-free root list gives exactly \(J_p(P;s)+B_d(s)=\log p\), since \(P\) has logarithmic Mahler measure zero.
At \(s=1/d\) the nonnegative correction instead gives \(J_p(P;1/d)+B_d(1/d)\ge\log p\).
The construction therefore realizes these fixed finite power sums along with all the displayed complete resultant and cutoff conditions on the same squarefree cyclotomic spectrum.
Its factors are torsion orbits, its constants depend on the prescribed finite band, and a growing band or a single irreducible nontorsion orbit requires additional information.

## Assessment history

### Decision trace-realizations

| Field | Value |
| --- | --- |
| date | 2026-12-10T08:17 |
| status | proved |
| reason | The construction realizes the finite integral trace sequence while retaining the exact resultant floors and quadratic degree scale. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [finite prefix](#finite-prefix) | Exact hypotheses and conclusion. |
| argument | [signed blocks](#signed-blocks) | Derivation at this section. |
| argument | [incomparable orders](#incomparable-orders) | Derivation at this section. |
| argument | [smooth resultants](#smooth-resultants) | Derivation at this section. |
| argument | [degree separation](#degree-separation) | Derivation at this section. |
| argument | [two frequencies](#two-frequencies) | Derivation at this section. |
| dependency | [Powered-root multiplicities and the arithmetic floors](Yin_C_G0231_v1.md#mixed-power-resultant-identities) | Powered-root multiplicities and the arithmetic floors. |
| review | [Independent examination](../audits/reviews/Yin_R_G1124_v1.md#finding) | The fixed statements and arguments at the stated scope. |

## Current assessment

[Selected decision](#decision-trace-realizations)
