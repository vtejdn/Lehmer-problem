---
author: Yin
---

# Detecting changes in nontorsion multiplicities by early Taylor coefficients

I developed this argument in draft D197 on 29 December 2026 UTC as a research delegate for Sheng Yin in [S57](../strategies/Yin_S_G0057.md#relative) under [the individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) of [Lehmer's problem](../tasks/Yin_T_G0002_v1.md#contract).
The question arose in looking for the first two independent changes among four rotations.
A rotation can stabilize some factors and move others, even when the polynomial has small positive measure.
I obtain a quantitative test for the signed multiplicities that actually change, including a bound for the first independent rows at any fixed rank.

<a id="statement"></a>
## A test at one primitive rotation

Let \(Z=F/G\) with \(F,G\in\mathbb Z[z]\) of constant term one and put \(D=\deg F+\deg G\).
Use natural logarithms, probability arclength \(\nu\) and [total logarithmic Mahler measure](../audits/literature/Den09/Yin_U001.md#mahler-measure) \(m\).
Consider each linear factor \(1-\gamma z\) with signed multiplicity given by its multiplicity in \(F\) minus that in \(G\).
Assume this function on nonzero nontorsion bases \(\gamma\) is nonzero.
Let \(\mu_t\) be its stabilizer under multiplication by roots of unity, writing \(\mu_j\) for the group of all \(j\)-th roots of unity.
The group is finite since the image of a single base of nonzero multiplicity determines a rotation, as in [C979 v2](Yin_C_G0979_v2.md#statement).

Take \(k\ge2,\ k\nmid t\), and denote the primitive \(k\)-th roots by \(E_k\).
For \(\zeta\in E_k\) let
\[
  \frac{Z(z)}{Z(\zeta z)}=\frac{U_\zeta(z)}{V_\zeta(z)}
\]
be the reduced polynomial pair of constant terms one.
Put
\[
  D_k=\deg U_\zeta+\deg V_\zeta,\qquad
  M_k=\mathbb E_{\zeta\in E_k}\big(m(U_\zeta)+m(V_\zeta)\big),\qquad
  \Psi(x)=\frac{x^{1/10}}{(\log x)^3}\quad(x\text{ large}).
\]
Here and below expectations on finite sets use uniform probability.
The degree is the same at each primitive rotation by [cyclotomic conjugacy](../audits/literature/Mil22/Yin_U001.md#cyclotomic-degree) and uniqueness of reduction.
We have \(D_k\le2D\) and \(0<M_k\le2(m(F)+m(G))\), as shown below.

Uniformly as \(M_k\to0^+\), the first index
\[
       J_k=\min\{j\ge1:k\nmid j,\ [z^j]Z\ne0\}
\]
satisfies
\[
             \boxed{\quad J_k\ll D_k/\Psi(\log(1/M_k)).\quad}        \tag{1}
\]
In particular for \(G=1,\ m(F)\to0^+\), the gcd of the positive support indices through any fixed positive fraction of the degree divides \(t\), eventually.
Indeed \(J_{t+1}\) ensures a nonempty prefix, and taking its gcd as \(k\) if this gcd fails to divide \(t\) contradicts (1).

More generally fix positive integers \(r,S\), and let \(N\ge1\) be an integer.
Suppose for just one \(\zeta\in E_k\) there is a complex polynomial \(H(z,w)\) with at most \(S\) terms, of \(w\)-degree at most \(r\), with \(H(0,w)\not\equiv0\), such that
\[
                 H(z,Z(z)/Z(\zeta z))=O(z^N).
\]
Then \(N\ll_{r,S}D_k/\Psi(\log(1/M_k))\).
There is no bound on its degree in \(z\).
The case \(H=w-1\) gives (1).
We also obtain
\[
   \boxed{\quad D_k+
        \sum_{\substack{1\le j<N\\ k\nmid j}}j|a_j|
                  \gg N\Psi(\log(1/M_k)),\qquad
                      Z=\prod_{j\ge1}(1-z^j)^{a_j}.\quad}           \tag{2}
\]
The exponents are integral by the [formal recursion](Yin_C_G0917_v22.md#euler).

The [test of C345 v962](Yin_C_G0345_v962.md#statement) and [degree cost of C917 v238](Yin_C_G0917_v238.md#cost) already treat an irreducible input preserving its degree under every power of a root, with cyclotomic corrections above and below.
The [extension of C933 v210](Yin_C_G0933_v210.md#substitution) allows some degree loss but still requires preservation at the order used for its deletion estimate.
Here we allow arbitrary signed multiplicities, use their change at the specified rotation and test a sparse equation at one primitive root.
The argument uses the first crossing of [C917 v116](Yin_C_G0917_v116.md#weighted) directly on a prime power divisor of \(k\).
One must recover the Euler columns even where deletion at a prime power retains some multiples of its prime.

<a id="primitive"></a>
## From primitive rotations to a prime power

For \(\xi\in\mu_k\) let
\[
       d(\xi)=\|\log|Z|-\log|Z(\xi\,\cdot)|\|_1 .
\]
For any nonnegative subadditive function \(b\) on this group, meaning \(b(\xi\eta)\le b(\xi)+b(\eta)\), we have
\[
            \mathbb E_{\mu_k} b\le3\mathbb E_{E_k} b.               \tag{3}
\]
Indeed in \(\mathbb Z/k\mathbb Z\) each class is a sum of two units when \(k\) is odd.
When \(k\) is even one can use two for an even class and three for an odd class.
For two summands at an odd prime dividing \(k\), choose the first to avoid zero and the target modulo that prime.
At two take the first odd for an even target.
Combine the choices by the Chinese remainder theorem and use an initial summand one when three are needed.
After sampling the target uniformly and choosing such a decomposition, multiply all summands and the target by the same independent uniform unit.
The target stays uniform and each summand conditional on the original decomposition is uniform on the units.
Applying subadditivity proves (3).

Write \(v(\gamma)\) for the signed multiplicity on all bases, including torsion, and use the union of the \(\mu_k\)-orbits meeting the lists.
Replace \(v\) on each orbit by \(v_0=v-c\) for the lower median \(c\) of its \(k\) values.
This preserves all rotation ratios for \(\mu_k\) and all their boundary differences.
The positive and negative parts of \(v_0\) give polynomials \(F_0,G_0\) of constant term one with integer coefficients.
In fact the bases are algebraic integers by reversing the original polynomials and adjoining roots of unity.
Every automorphism of the splitting field containing those roots of unity permutes the orbits and preserves the multiplicities and medians, so the coefficients are rational algebraic integers.
Write \(Z_0=F_0/G_0,\ \mu=m(F_0)+m(G_0)\).

The measure of the reduced pair at any \(\xi\in\mu_k\) is
\[
       b(\xi)=\sum_\gamma \log^+|\gamma|\,
                               |v(\gamma)-v(\gamma/\xi)|
\]
by the root formula.
This is subadditive by permutation of the bases, and \(b(\xi)\le2(m(F)+m(G))\).
The median minimizes the sum of absolute deviations on each orbit by pairing the sorted extremes.
Comparing with a uniformly sampled value on that orbit and using (3) gives
\[
                      \mu\le\mathbb E_{\mu_k}b\le3M_k .
\]
Also \(b(\xi)\le2\mu\) by using \(v_0\) in the same expression.
In particular \(\mu>0\), since a nonconstant multiplicity on some nontorsion orbit remains nonzero after subtraction and [Kronecker's theorem](../audits/literature/Smy08/Yin_U001.md#smy08-u001) gives a conjugate of modulus greater than one.
These inequalities justify the bounds on the measure in the statement.
The degree bound follows by clearing the original denominators.

Choose a prime power \(q=p^a\mid k\) with \(q\nmid t\), possible since \(k\nmid t\).
For \(f=\log|Z_0|\) put \(A_j f(z)=\mathbb E_{\xi\in\mu_j} f(\xi z)\).
Then
\[
   \|(I-A_q)f\|_1
       \le 2\|(I-A_k)f\|_1
       \le 2\mathbb E_{\mu_k}d
       \le 6\mathbb E_{E_k}d                                      \tag{4}
\]
since \(A_q A_k=A_k\) and \(d\) is subadditive.

<a id="projection"></a>
## Recovering the integral columns after deletion

Use positive indices and the operators
\[
     (Jc)_n=\sum_{l\mid n}c_{n/l}/l,\qquad
     (R_q c)_n=\mathbf1_{q\nmid n}c_n,\qquad
     K_p=I-D_p/p,\quad (D_p c)_n=\mathbf1_{p\mid n}c_{n/p},
\]
with a zero last entry when the quotient index is nonintegral.
Write \(c\) for the integral Euler list of \(Z_0\), \(e=R_q c\), and set
\[
 \begin{split}
   x_n&=-2\widehat f(n),\qquad \widehat f(n)=\int z^{-n}f(z)\,d\nu(z),\\
   r_n&=\frac1n\sum_{|\gamma|>1}v_0(\gamma)
                       \big(\gamma^n-\bar\gamma^{-n}\big),\\
   X&=R_q x,\qquad \rho=R_q r,\qquad Y=X+\rho .
 \end{split}
\]
The [single-factor reflection formula](Yin_C_G0917_v96.md#boundary) gives \(x+r=Jc\) by taking coefficients of the negative formal logarithm.
Every divisor of a retained index is retained, so
\[
             Y=R_q Je,\qquad K_p Je=R_q K_p Y .                     \tag{5}
\]
For the second identity the retained entries agree by the same divisibility observation.
On a deleted index \(n\), the left side equals \(\sum_{l\mid n,\ p\nmid l}e_{n/l}/l=0\) since \(p^a\mid n/l\).
This is the use of a prime power.

The sequence \(\rho\) is unbounded on the infinite list for every input.
Indeed on some nontorsion \(\mu_q\)-orbit the function \(v_0\) is nonconstant.
By the same Kronecker argument some automorphism takes one of these bases outside the unit circle, hence takes the whole orbit there.
The series \(\sum_{n\ge1}n\rho_n z^n\) is rational.
Its exterior bases have weights \(v_0(\gamma)-\mathbb E_{\xi\in\mu_q}v_0(\gamma/\xi)\) by averaging the differences of rotations, and at least one such weight is nonzero.
The corresponding pole at \(1/\gamma\) cannot be canceled by a reflected base.
Thus the series has a pole inside the disk, proving the assertion.
Since \(X\) is bounded for each input, \(Y\) is unbounded too.

Use the [local norm of C917 v105](Yin_C_G0917_v105.md#measure)
\[
 W_H(y)=\max_{1\le m\le H}\inf\{\|\sigma\|_{\rm TV}:
         \widehat\sigma(n)=(n/m)y_n,\ 1\le n\le m\},\qquad
              W_\infty(y)=\sup_H W_H(y)
\]
for integer \(m,H\) and finite complex measures.
We show
\[
                      W_\infty(X)\gg\Psi(\log(1/\mu)).              \tag{6}
\]
Here are the changes and estimates for the [first crossing argument of C917 v116](Yin_C_G0917_v116.md#weighted).
Put \(\delta=2\mu,\ B=\delta^{-1/2},\ C=1+W_\infty(X)\).
Assume \(C\le B\), as a larger value implies (6) at once.
Take \(H\) least with \(\sum_{H/2<i\le H}|e_i|>B\).
Such \(H\) exists since otherwise grouping the divisors in \(Je\) by \(2^j\le l<2^{j+1}\) gives \(|Y_n|\le2B\).
The integers in \((T/2,T]\) also belong to \((\lfloor T\rfloor/2,\lfloor T\rfloor]\).

For \(\omega\in\mu_q\) put \(h_\omega(n)=1-\omega^n\).
The list \(h_\omega\rho=h_\omega r\) uses two rotated copies of the exterior list with opposite signs.
Counting multiplicities separately gives weights of modulus one and total depth \(\delta\), irrespective of \(q\).
For \(1\le m\le H\) form
\[
       B_{\omega,m}(z)=\sum_{n\le m}(n/m)h_\omega(n)Y_n z^n .
\]
By the [multiplier estimate (6) of C917 v116](Yin_C_G0917_v116.md#rotations) on these two copies and the [analytic extension of C917 v105](Yin_C_G0917_v105.md#bands) for \(X\), there are functions \(L,P\) holomorphic near the closed disk with
\[
 \begin{gathered}
     L(0)=1,\qquad \|L\|_\infty\le e^\delta,\qquad
     \|L-1\|_2\ll\sqrt\delta,\\
     P\equiv L B_{\omega,m}\pmod{z^{m+1}},\qquad
     \|P\|_1\ll C .
 \end{gathered}                                                     \tag{7}
\]
Indeed the multiplier clears the deep exterior poles, giving the part from \(\rho\) at cost \(O(\delta)\).
Multiply the difference of the two rotations of the analytic extension by this same multiplier to supply the part from \(X\).
The multiplier estimate works on complex lists without conjugation symmetry.

The contribution from \(i<m\) to \(B_{\omega,m}\) has \(L^2\) norm \(O(B)\).
In fact on coefficients \(T/2<n\le T\), the column \(i\le T\) of \(J\) has norm \(O(\sqrt{i/T})\) by summing \(l^{-2}\) for \(l>T/(2i)\).
The earlier indices have total absolute mass at most \(B\) on every such interval after restriction to \(i<m\), using endpoint \(m-1\) if necessary.
Sum geometrically over successive halvings of \(T\) for \(i\), then over \(T=m,m/2,\ldots\) with weight \(T/m\).
The projection and multiplier \(h_\omega\) cost at most a factor two.
At \(m=H\) the extra contribution at degree \(H\) is \(h_\omega(H)e_H\).
By (7) and Cauchy–Schwarz its modulus is \(O(C+B)\), since the coefficient of degree \(H\) from the earlier part times \(L\) is \(O(B)\).
Since removing a lower endpoint cannot increase the mass, the first crossing requires \(e_H\ne0\) and thus \(q\nmid H\).
Averaging and using \(\mathbb E_{\omega\in\mu_q}h_\omega(H)=1\) gives \(|e_H|\ll B\).
Consequently \(\|B_{\omega,m}\|_2\ll B\) for all \(m\le H\).

The density \(P+(1-L)B_{\omega,m}\) has norm in \(L^1\) bounded by \(O(C+\sqrt\delta B)=O(C)\).
Its coefficients through \(m\) are those of \(B_{\omega,m}\).
Averaging gives \(W_H(Y)\ll C\).
The operator \(R_q\) has norm at most two on \(W_H\) by averaging rotation differences of the measures.
Also \(D_p\) contracts \(W_H\) by lifting a measure at \(\lfloor m/p\rfloor\) uniformly over the \(p\)-th roots and scaling by \(p\lfloor m/p\rfloor/m\), using zero for \(m<p\).
Thus \(K_p^{-1}\) has norm at most two by the geometric series.
By (5), \(W_H(Je)\ll C\).
Now [C917 v109, (1)](Yin_C_G0917_v109.md#statement) for the integral list through \(H\) gives (6), since its maximum absolute mass on a halving interval lies between \(B\) and \(O(B)\).

As in [C345 v962](Yin_C_G0345_v962.md#average), a density with Fourier coefficients \(X_n\) at positive indices is \(-2(I-A_q)f\).
Convolving with the difference of the unit point mass at one and the probability density \(m^{-1}|1+z+\cdots+z^{m-1}|^2\) supplies the derivative weights \(n/m\) through \(m\) at cost at most two.
Combining (4) and (6), using \(M_k/2\le\mu\le3M_k\), proves
\[
  \boxed{\quad \mathbb E_{\zeta\in E_k}
       \|\log|U_\zeta/V_\zeta|\|_1
             \gg\Psi(\log(1/M_k)).\quad}                             \tag{8}
\]

<a id="sparse"></a>
## A sparse equation with arbitrary complex coefficients

Suppose first that at every \(\zeta\in E_k\) we have
\[
  H_\zeta(z,U_\zeta A_\zeta/(V_\zeta C_\zeta))=O(z^N)
\]
for polynomials \(H_\zeta\) satisfying the conditions on \(H\) and complex polynomials \(A_\zeta,C_\zeta\) of constant term one.
Let \(h_\zeta=\int\log\max(|A_\zeta|,|C_\zeta|)\,d\nu\).
We claim
\[
           (1+\mathbb E_{E_k}h_\zeta)(1+D_k/N)
                             \gg_{r,S}\Psi(\log(1/M_k)).            \tag{9}
\]
Apply [C917 v238, (1)](Yin_C_G0917_v238.md#statement) with the two original entries \(U_\zeta,V_\zeta\) and weights \(1,-1\).
Their total measure and sum of depths of distinct interior roots are at most \(2\mu\).
With \(T_\zeta=\|\log|U_\zeta/V_\zeta|\|_1,\ R_\zeta=\operatorname{Res}(U_\zeta,V_\zeta)\), it gives
\[
   T_\zeta\ll_{r,S}
        (1+h_\zeta)(1+D_k/N)+\frac{\log^-|R_\zeta|}{N+D_k}.
\]
As in [the rotation argument of C917 v238](Yin_C_G0917_v238.md#rotations), the sum of the negative log parts over the primitive roots is bounded by the sum of the positive parts.
Indeed the resultants are nonzero algebraic integers by the linear factor normalization and the determinant formula.
Their product is a nonzero rational integer by conjugacy.
Where the positive part occurs the last upper bound on \(T_\zeta\) has zero resultant cost, and [C917 v87, (3)](Yin_C_G0917_v87.md#energy) gives
\[
       \log^+|R_\zeta|\le \tfrac12D_k(2\mu+T_\zeta+\log 2)
\]
there.
Averaging with the common denominator \(N+D_k\) proves the opposite bound to (8) needed for (9).

If \(A_\zeta=C_\zeta=1\), one equation at a single primitive root suffices.
Indeed on its at most \(S\) monomials the Taylor equations through degree \(N-1\) form a homogeneous linear system over \(\mathbb Q(\zeta)\).
Some coefficient at \(z\)-degree zero is nonzero and can be set equal to one.
The resulting consistent system has a solution in the same field by elimination.
Conjugation supplies the required equation at every primitive root, with the specified coefficient still one.
Since \(\Psi\) tends to infinity, (9) gives the asserted upper bound for \(N\).
The case \(H=w-1\) applies with \(N=J_k\), finite because the multiplicities change and the coefficient at the first changed exponent is multiplied by a scalar different from one.

For (2) remove the binomial factors of the displayed indices from \(Z\), writing \(W\) for the weighted sum there.
The new germ has only multiples of \(k\) below \(N\).
Its reduced rotation ratio has the same measure cost \(M_k\), since the extra factors have torsion roots only.
Its reduced total degree is at most \(D_k+2W\).
Apply (1) to this germ with the same \(k\), obtaining (2).

<a id="indices"></a>
## The number of early Euler indices

For some absolute \(C>1\), if \(s\) is the number of indices counted in (2) with \(a_j\ne0\), then
\[
                         C^s D_k\gg N\Psi(\log(1/M_k)).              \tag{10}
\]
In particular at every fixed positive fraction of \(D_k\) the count tends to infinity.
To prove this, remove the preceding factors as above just before such an index \(j\), with total earlier weighted cost \(W'\).
Choose a primitive root with \(|1-\zeta^j|\ge1\), possible since the product of those moduli is at least one by the norm of the nonzero algebraic integer.
The resulting rotation quotient is \(U/V\) with constant terms one, total degree \(d'\le D_k+2W'\), total measure at most \(2\mu\) and first change from one at \(j\) with coefficient \(-(1-\zeta^j)a_j\).
Hence
\[
                              j|a_j|\ll D_k+2W' .
\]
Indeed with \(\theta=z\,d/dz\) the first nonzero coefficient of \(V\theta U-U\theta V\) has modulus at least \(j|a_j|\).
[Jensen's formula](../audits/literature/Hay59/Yin_U001.md#hay59-u001) bounds the logarithm of this modulus by the measure.
After factoring out \(UV\) on the circle, the remaining log integral is at most \(\log d'+O(1)\) by the [logarithmic derivative bound of C917 v94, (7)](Yin_C_G0917_v94.md#green) with both signs and \(N=d'\).
This is also the complex polynomial case of [C917 v96, (7)](Yin_C_G0917_v96.md#ranks).
Thus \(D_k+2W'\) can increase by only a fixed factor at each new index, proving (10) by (2).

<a id="pivots"></a>
## The first independent rows in a relation of rotations

Take \(G=1,\ D=\deg F\) and let \(m(F)\to0^+\).
Suppose \(F(\zeta_j z)\), \(0\le j\le r\), form a minimal linear dependence over \(\mathbb C\), with all \(\zeta_j\) roots of unity and \(r\) fixed.
Suppose at least one ratio has order \(k\nmid t\).
Then \(r\ge2\) by the constant terms and the change in nontorsion multiplicities.
Read the rows of the coefficient matrix in increasing order and retain the indices where the rank increases, writing them as \(0=n_1<n_2<\cdots<n_r\).
For \(s=\binom r2\) put \(A=\prod_{i<j}(n_j-n_i)\).
There is \(c_r>0\) such that eventually
\[
             \boxed{\quad A\le D^s
                   \exp\big(-c_r\Psi(\log(1/m(F)))\big).\quad}      \tag{11}
\]
At rank three the product is \(n_2 n_3(n_3-n_2)\).
In particular if \(n_2,n_3-n_2\ge\epsilon n_3\) for fixed \(\epsilon>0\), the larger positive index is bounded by \(O_\epsilon(D\exp(-c_3\Psi(\log(1/m(F)))/3))\).

Use [the Euler Wronskian calculation of C974 v1](Yin_C_G0974_v1.md#determinant) at the boundary, with the [derivative bound of C345 v902](Yin_C_G0345_v902.md#derivatives).
Average over automorphisms \(\sigma\) of the cyclotomic field generated by the rotations.
Put \(f_j=F(\sigma(\zeta_j)z)\) and let \(c_j\) be the signed minor of the retained rows after removing column \(j\) and dividing each retained row by its coefficient in \(F\), before applying \(\sigma\).
Minimal dependence makes all \(c_j\ne0\).
They are algebraic integers with all conjugates of modulus at most \(r!\).
Write \(W_j\) for the signed determinant on the columns other than \(j\), with rows \(\theta^i f_l\) for \(0\le i<r\).
The vector \((W_j)_j\) is proportional to \((\sigma(c_j))_j\) as a vector over \(\mathbb C(z)\).
Indeed the latter gives a relation on all derivative rows and the former has initial terms
\[
          W_j=\sigma(c_j) A\left(\prod_i[z^{n_i}]F\right)
                    z^{\sum_i n_i}+\text{higher powers}.
\]
For the latter formula each increasing \(r\)-tuple of row indices contributes its coefficient minor times its Vandermonde determinant.
A nonzero minor requires the \(i\)-th selected index at least \(n_i\), giving the unique initial term.

Write \(W=W_j/\sigma(c_j)\), independent of \(j\), so \(\int\log|W|\ge\log A\) by Jensen.
At almost every circle point omit a largest \(|f_j|\).
For
\[
      L_l=\max_{0\le i<r}\frac{|\theta^i f_l|}{D^i|f_l|}
\]
the determinant bound gives
\[
    |W|\max_j|f_j|
       \le r!D^s\left(\prod_l L_l |f_l|\right)
                               \max_j|\sigma(c_j)|^{-1}.
\]
Each \(\int\log L_l\ll_r1\) by C345 v902, (6) on the full circle.
Also \(\mathbb E_\sigma\log^-|\sigma(c_j)|\le\log(r!)\) by the nonzero norm and the upper bound on conjugates.
Consequently
\[
          \mathbb E_\sigma\int \log\max_j |f_j|
                \le \log(D^s/A)+(r+1)m(F)+O_r(1) .
\]
On the other hand this mean is at least \(m(F)+\frac12\mathbb E_{E_k}d\) using just the pair of ratio order \(k\).
Indeed the two entries have equal logarithmic means and the ratio of their rotations samples all primitive roots equally by cyclotomic conjugacy.
Now (8) and \(M_k\le2m(F)\) prove (11), absorbing the bounded terms.

The argument detects a change in signed multiplicity.
If \(k\mid t\), cyclotomic factors alone can cause differences arbitrarily late relative to the degree.
For instance \(1-z^j\) at \(k\nmid j\) changes first at its degree, and multiplying it by any integral polynomial in \(z^k\) of constant term one preserves that first change.
The bounds on initial indices and spacings give no contradiction when the degree is sufficiently large, and leave the general rank-three question open.

## Assessment history

### Decision early

| Field | Value |
| --- | --- |
| date | 2026-12-29T14:34 |
| status | proved |
| reason | I accept the bounds for signed multiplicities and all fixed ranks. The complex coefficient estimate uses Jensen and the current derivative bound directly. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C979 v5 statement](#statement) | All hypotheses, uniformity, (1)–(2), prefix gcd, sparse test, consequences through (11) and comparisons. |
| argument | [Primitive rotations](#primitive) | (3)–(4), medians, integrality, positivity, degrees and two-sided measure costs. |
| argument | [Projected columns](#projection) | (5)–(8), surviving pole, first crossing, multipliers, norm recovery and uniform rate. |
| argument | [Sparse equations](#sparse) | (9), heights, resultant signs, one-root descent, Taylor order and deletion proving (1)–(2). |
| argument | [Euler indices](#indices) | Coefficient estimate, growth factor, (10) and divergence at fixed fractions. |
| argument | [Pivot rows](#pivots) | Minimality, leading term, minors, averaging, (11), spacings and the invariant case. |
| support | [C979 v2](Yin_C_G0979_v2.md#statement) | Finite stabilizer by evaluation, extended here to signed multiplicities. |
| dependency | [C917 v22](Yin_C_G0917_v22.md#euler) | Integral formal recursion and signs for unit series. |
| dependency | [C345 v962 test](Yin_C_G0345_v962.md#statement) | Comparison with full power-degree preservation and cyclotomic padding. |
| dependency | [C345 v962 convolution](Yin_C_G0345_v962.md#average) | Rotation projection and derivative weights through the endpoint. |
| dependency | [C933 v210](Yin_C_G0933_v210.md#substitution) | Comparison with the degree condition at the deletion order. |
| dependency | [C917 v116 multiplier](Yin_C_G0917_v116.md#rotations) | (6) for the two complex rotated copies, total depth and no symmetry condition. |
| dependency | [C917 v116 crossing](Yin_C_G0917_v116.md#weighted) | Earlier columns, last coefficient and removal of the clearing product. |
| dependency | [C917 v96 reflection](Yin_C_G0917_v96.md#boundary) | Single-factor identity including the unit circle. |
| dependency | [C917 v105 norm](Yin_C_G0917_v105.md#measure) | Separate complex measures at each cutoff. |
| dependency | [C917 v105 extension](Yin_C_G0917_v105.md#bands) | (3) with zero constant and free higher coefficients. |
| dependency | [C917 v109](Yin_C_G0917_v109.md#statement) | (1) for finite signed integer lists with absolute threshold. |
| dependency | [C917 v238 estimate](Yin_C_G0917_v238.md#statement) | (1) for normalized complex coprime entries, arbitrary corrections, fixed sparsity and degree in the germ. |
| dependency | [C917 v238 compensation](Yin_C_G0917_v238.md#rotations) | Actual degrees and both signs of the resultant logarithm on one primitive orbit. |
| dependency | [C917 v238 cost](Yin_C_G0917_v238.md#cost) | Comparison with the earlier irreducible case and strict cutoff. |
| dependency | [C917 v87 entries](Yin_C_G0917_v87.md#weighted-entries) | Unit weights, means and actual-degree resultants. |
| dependency | [C917 v87 energy](Yin_C_G0917_v87.md#energy) | (3) for complex entries with disjoint zero sets. |
| dependency | [C917 v87 normalization](Yin_C_G0917_v87.md#smooth) | Contractive normalized row and factorization (7). |
| dependency | [C917 v87 limit](Yin_C_G0917_v87.md#commutator) | Summability, trace limit and sign of the pairing. |
| dependency | [C917 v87 evaluations](Yin_C_G0917_v87.md#arithmetic) | (9)–(11), scalar terms, damping and passage to the boundary. |
| dependency | [C917 v94 weights](Yin_C_G0917_v94.md#real-weights) | Signed complex-base logarithmic derivative and normalization. |
| dependency | [C917 v94 derivative](Yin_C_G0917_v94.md#green) | (7) at the degree sum, independently of contact. |
| support | [C917 v96 hypotheses](Yin_C_G0917_v96.md#contact) | Integral entries in the earlier finite comparison. |
| support | [C917 v96 coefficients](Yin_C_G0917_v96.md#ranks) | Comparison with (7) and successive binomial removal. |
| dependency | [C974 v1](Yin_C_G0974_v1.md#determinant) | Euler determinant expansion and omission of a maximizing column, extended to fixed rank. |
| dependency | [C345 v902](Yin_C_G0345_v902.md#derivatives) | (6) on the full circle at order below the rank. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#mahler-measure) | §1, probability normalization and one-variable root formula. |
| dependency | [Mil22](../audits/literature/Mil22/Yin_U001.md#cyclotomic-degree) | Chapter 5, pp. 83–84, primitive conjugates over the rationals. |
| support | [Smy08](../audits/literature/Smy08/Yin_U001.md#smy08-u001) | Recorded edition and Kronecker input only. |
| dependency | [Smy08 precision](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization) | Page 322 characterization applied to irreducible monic minima. |
| dependency | [Hay59](../audits/literature/Hay59/Yin_U001.md#hay59-u001) | Centered Jensen after removing leading powers at zero. |
| review | [R2681](../audits/reviews/Yin_R_G2681_v1.md#finding) | Independent review of (1)–(11) with applications, including a direct check of the current energy and derivative estimates. |

## Current assessment

[Selected decision](#decision-early)
