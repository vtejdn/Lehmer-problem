---
author: Yin
---

# Growing rows of powers and the product of the moduli supporting relations

<a id="origin"></a>
## Saving the columns needed for shifts

I developed this argument on 27 December 2026 UTC for Sheng Yin under the [individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns), the [common contract](../tasks/Yin_T_G0002_v1.md#contract) and [S19](../strategies/Yin_S_G0019.md#pullbacks).
A [bound for rational returns](Yin_C_G0345_v1009.md#statement) charges the factors remaining after one specified power is removed.
A [finite inequality on a graph](Yin_C_G0904_v279.md#statement) bounds the same cost from above when the graph has small degree.
The resulting independence applies to growing rows, which can be lengthened to accommodate many shifts of a local test polynomial.
These shifts give almost half the columns in one determinant.
This avoids a rank estimate for sums of three or more of the original rows.

<a id="statement"></a>
## Independence and simultaneous tests on two rows

Use natural logarithms, [total logarithmic Mahler measure](../audits/literature/Den09/Yin_U001.md#mahler-measure) \(m\) including the leading coefficient, and [absolute logarithmic Weil height](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization) \(h\).
For a nonzero algebraic number \(\alpha\) of infinite multiplicative order let \(P_i\) be the primitive integer minimal polynomial of \(\alpha^i\) with positive leading coefficient.
Put \(d_i=\deg P_i,\ d=d_1,\ \mu=m(P_1)=d h(\alpha)\).
Use the least length
\[
  \lambda_*=\min\left\{\sum |c_i|:\ \sum c_i \xi_i\alpha^{n_i}=0,\quad
      c_i\in\mathbb Z\setminus\{0\},\ n_i\in\mathbb Z\text{ distinct},
              \ \xi_i\text{ roots of unity}\right\}
\]
over finite nonempty lists, allowing a different phase on each position.
Write
\[
 \begin{gathered}
   L_*=\log\log\lambda_*,\qquad 1\le b<a,\qquad a,b\in\mathbb Z,\\
   X=a h(\alpha),\qquad \Omega=X+\frac{\log(2d_a)}{d_a},\qquad
   S_n=\{ia,ia+b:0\le i\le n\}\quad(n\in\mathbb Z_{\ge0}).
 \end{gathered}
\]
There are absolute \(c,\kappa>0\) such that whenever \(\mu<\kappa\) the following hold uniformly in the powers.
We have \(L_*>0\) and \(P_1\) is monic.
Every rational function \(R\in\mathbb Q(Z)\) defined at \(\alpha^a\) whose value there is a conjugate of \(\alpha^b\) satisfies
\[
                         \boxed{\quad \deg R\,\Omega\ge 2c L_* .\quad}   \tag{1}
\]
In particular for positive integers \(n\) with \(n\Omega\le cL_*\) the \(2(n+1)\) powers \((\alpha^j)_{j\in S_n}\) are linearly independent over \(\mathbb Q\).

For integers \(1\le l\le n\) in this range use the shorter test support \(S_l\).
Put
\[
      K=2(n+1),\qquad \tau=1-\frac{n-l+1}{K}
                              =\frac12+\frac{l}{2(n+1)} .
\]
At each prime \(p\) allow independently any polynomial \(A_p\) supported in \(S_l\), over the valuation ring of \(\overline{\mathbb Q}_p\) with at least one unit coefficient.
Take the conjugates \(\alpha_i\) of \(\alpha\) in that field under any one embedding of the splitting field.
Use \(v_p(p)=1,\ v_p(0)=+\infty\), and define
\[
 f_p(t)=\frac1d\#\{i:v_p(A_p(\alpha_i))\ge t\}\quad(t>0),\qquad
 \Delta_p=\frac1d
   \max_{\substack{0\ne A\in\mathbb F_p[Z]\\\operatorname{supp} A\subseteq S_l}}
                         \deg\gcd(\overline P_1,A).
\]
The following two bounds hold, counting multiplicity in the gcd.
\[
 \boxed{
 \begin{aligned}
     \sum_p(\log p)\int_0^\infty(f_p(t)-\tau)_+\,dt
           &\le \tfrac12\log K+(na+b)h(\alpha),\\
     \sum_p(\log p)(\Delta_p-\tau)_+
           &\le \tfrac12\log K+(na+b)h(\alpha).
 \end{aligned}}                                                        \tag{2}
\]
Here \(x_+=\max(0,x)\).

Suppose now that \(\mu\to0\), \(l\to\infty\), \(l\Omega=o(L_*)\) and \(lX=o(\log l)\).
In particular these conditions on the lengths hold whenever \(l\to\infty\) and \(l=O(1/\Omega)\) on such a sequence.
For every fixed \(1/2<\delta\le1\) one has
\[
      \boxed{\quad \prod_{\Delta_p\ge\delta}p
                          \le l^{\,1/(2\delta-1)+o(1)} .\quad}          \tag{3}
\]
More generally, for a positive integer \(Q\), suppose that for each prime power \(p^j\) exactly dividing \(Q\) there is an integer polynomial \(A\) supported in \(S_l\), with at least one coefficient prime to \(p\), satisfying
\[
                 A\in (P_1,p^j)\quad\text{in }\mathbb Z[Z].
\]
The polynomial may depend on the prime.
Then
\[
                         \boxed{\quad Q\le l^{\,1+o(1)} .\quad}        \tag{4}
\]
For [shrinking strict records](Yin_C_G0933_v35.md#records) one may take all lengths tending to infinity with
\[
                         l=O\left(\frac d{\log(2d)+a\mu}\right).
\]
The general estimates use the actual degree \(d_a\) and allow a drop in degree on taking powers.

<a id="degree"></a>
## Relating the height of the graph to the original length

Work on any sequence with \(\mu\to0\).
The leading coefficient of \(P_1\) is at most \(\exp\mu\) and thus equals one eventually.
By [C345 v1009, (1)](Yin_C_G0345_v1009.md#statement) and [the binary sum estimate there](Yin_C_G0345_v1009.md#length), uniformly in \(a,b\),
\[
        L_*\to\infty,\qquad d_a,d_b\to\infty,\qquad
                   L_*\le\log\log d_a+o(1).
\]
The bound at \(d_a\) uses that \(d_a\) is at least the minimum of the degrees of the powers over the abelian closure, irrespective of the particular return.

Any \(R\) as in (1) is nonconstant since \(d_b>1\).
Write \(R=U/V\) with coprime \(U,V\in\mathbb Z[Z]\) over \(\mathbb Q\) of joint coefficient gcd one, and set \(u=\deg R\).
Write
\[
  \mathcal H=\int_{|z|=1}\log\max(|U(z)|,|V(z)|)\,d\nu(z),\qquad
           T=\operatorname{pp}\big(V^{d_b}P_b(U/V)\big),
\]
with probability arclength \(\nu\) and primitive part removing the positive content.
We have \(P_a\mid T\) by evaluation.
The two bounds of C345 v1009, (1) applied to \(q=a,j=b\) give
\[
                         L_*\ll \frac{m(T/P_a)}{d_b}
                                 \le \mathcal H+\log 2 .
\]
In this use the normalized measure of the selected factor in that result is \(d_a X/d_b\), which is nonnegative and may be dropped.
Thus \(\mathcal H\gg L_*\) on the tail.

If \(u>d_a/8\), then \(u\Omega\ge\log(2d_a)/8\), which suffices.
Otherwise put \(t=\lfloor d_a/(4u)\rfloor\), so \(t\ge d_a/(8u)\) and \(2tu\le d_a/2\).
Use [C904 v279, (4)](Yin_C_G0904_v279.md#statement) with the pair \(U,V\), ground field \(\mathbb Q\), input \(\alpha^a\) of degree \(d_a\) and the exponent \(t\).
Joint primitivity makes the finite part of the pair height zero.
As in [the minimum cost comparison](Yin_C_G0345_v1010.md#minimum), this gives
\[
 \left(1-\frac{2tu}{d_a}\right)\mathcal H
   \le b h(\alpha)
     +\frac{\log(2(d_a-tu))+2(d_a-tu-1)X}{2t}
   \ll u\Omega .
\]
Here the output is any conjugate and has height \(b h(\alpha)<X\).
The left multiplier is at least \(1/2\).
Thus \(u\Omega\gg L_*\) with an absolute constant, proving (1) uniformly by taking \(\kappa\) sufficiently small.

For \(n\Omega\le c L_*\), the bound on \(L_*\) ensures \(n<d_a\) uniformly after decreasing \(\kappa\).
A dependence on \(S_n\) would give \(A(\alpha^a)=\alpha^b B(\alpha^a)\) with rational polynomials of degrees at most \(n\), at least one nonzero.
Neither evaluation can be zero by the degree bound and \(\alpha\ne0\).
Thus \(A/B\) is a return contradicting (1).

<a id="shifts"></a>
## One power of the test and many translates

By the [embedding matrix argument](Yin_C_G0948_v2.md#determinant), choose a nonzero minor \(D_0\) using all \(K\) of the columns on \(S_n\) and \(K\) of the rows of conjugates.
With \(\sigma\) uniform on the Galois group of the splitting field, its norm and the row bound give
\[
          \sum_p(\log p)\mathbb E_\sigma v_p(\sigma D_0)
          \le K\left(\tfrac12\log K+(na+b)h(\alpha)\right).
\]
In fact the minor is integral and every selected row visits all conjugates uniformly.
Its row norm at \(\alpha_i\) is at most \(\sqrt K\max(1,|\alpha_i|)^{na+b}\).

For a fixed \(p\) let \(j_0\) be the highest exponent of \(A_p\) with unit coefficient.
In each \(\sigma D_0\) perform the [triangular substitution](Yin_C_G0948_v2.md#local) only once on each of the following columns.
For \(i=0,\ldots,n-l\) replace the monomial of exponent \(ia+j_0\) by
\[
                                  Z^{ia} A_p(Z) .
\]
The support stays inside \(S_n\), and the pivot exponents are distinct.
Reduction gives a triangular matrix with unit diagonal entries in the sense that all diagonal entries are invertible.
Consequently the valuation of the determinant is unchanged, also for tests with coefficients outside the splitting field.

Let \(u_\sigma(t)\) be the fraction of the permuted rows with valuation of the test at least \(t>0\).
Every permutation term pairs at least \(K(u_\sigma(t)-\tau)_+\) of these rows with changed columns, since only \(K-(n-l+1)=K\tau\) columns remain unchanged.
The integrality of each \(\alpha_i\) permits integration of this count up to any finite cutoff to bound that term's valuation from below.
The determinant has at least the same lower bound.
Averaging and applying convexity gives the first assertion of (2) since \(\mathbb E_\sigma u_\sigma(t)=f_p(t)\).
Take increasing finite sets of primes and increasing cutoffs.
For the second assertion use the [capped multiplicity estimate](../audits/literature/Che26c/Yin_U001.md#multiplicity) with integral lifts of maximizing tests, giving \(\int_0^1 f_p(t)\,dt\ge\Delta_p\).
Apply convexity on that interval.

<a id="product"></a>
## A product of primes or prime powers

Fix any real \(t>1\) and put \(n=\lceil t l\rceil\).
The hypotheses for (3) give \(n\Omega\le cL_*\) eventually,
\(\tau\to 1/2+1/(2t)\), and
\[
              \tfrac12\log K+(na+b)h(\alpha)
                             \le(1/2+o(1))\log l .
\]
For \(t>1/(2\delta-1)\) the second bound of (2) shows there are only finitely many primes with \(\Delta_p\ge\delta\) at each sufficiently late index.
It also gives
\[
      \limsup\frac{\sum_{\Delta_p\ge\delta}\log p}{\log l}
                 \le\frac{1}{2\delta-1-1/t}.
\]
Letting \(t\) increase proves (3).
For (4), each specified \(A\) has valuation at least \(j\) at every root above its prime because the roots are integral and \(P_1\) vanishes there.
Thus the first bound of (2) charges at least \((1-\tau)\log Q\).
Use the same limit with \(\delta=1\).
This does not require the tests at different primes to have a common lift.
Finally if \(l=O(1/\Omega)\), then \(lX=O(1)\) and \(l\Omega=O(1)=o(L_*)\).
In the strict record case \(d_a=d\) by [the power degree calculation](Yin_C_G0345_v1010.md#images), giving the stated length.

<a id="limits"></a>
## Detection at the original degree

The tests use the reduction of \(P_1\), even when the degree in (1) is smaller.
The estimate leaves open detection on at most half the roots, the occurrence of even one useful modulus on an arbitrary record and the unrestricted gap question.
The proof retains the input limits of [the return cost estimate](Yin_C_G0345_v1009.md#limits).

## Assessment history

### Decision two-growing-rows

| Field | Value |
| --- | --- |
| date | 2026-12-27T23:15 |
| status | proved |
| reason | I accept (1) through (4) and the independence conclusion after R2418. The graph height is measured over the original coefficient field and the chosen input has its actual power degree. The minimum power degree controls the logarithm of the shortest length even after a drop in degree. I checked the choice of shifts, the fraction of unchanged columns and the use of valuation depth at every root in the prime power test. The final limiting exponent is obtained by taking a fixed enlargement first. The arithmetic Jacobian and Witt verification limits remain. The estimates do not establish that the modular tests exist at the required size. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C948 v5](#statement) | Quantitative growth of return degrees, independence on two growing arithmetic rows, and bounds on the joint product of primes and of prime powers admitting tests on the shorter rows. |
| argument | [Graph](#degree) | Lower cost from a return and upper cost from independent powers in the actual field. |
| argument | [Translated columns](#shifts) | A single minor on two longer rows pays for all the primes. |
| argument | [Moduli](#product) | Partial detection and full detection with prime powers. |
| argument | [Scope](#limits) | Threshold and limitations at the original degree. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#mahler-measure) | Total measure and leading coefficient. |
| dependency | [Smy08](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization) | Degree and absolute height. |
| dependency | [C345 v1009](Yin_C_G0345_v1009.md#statement) | Lower and upper costs of a single rational return. |
| dependency | [C345 v1009](Yin_C_G0345_v1009.md#length) | Uniform bound on the shortest length in terms of any power degree. |
| dependency | [C904 v279](Yin_C_G0904_v279.md#statement) | Finite lower bound on the height of the output. |
| dependency | [C345 v1010](Yin_C_G0345_v1010.md#minimum) | Graph estimate at a prescribed degree. |
| dependency | [C948 v2](Yin_C_G0948_v2.md#determinant) | Choice and norm of an integral minor. |
| dependency | [C948 v2](Yin_C_G0948_v2.md#local) | Change of columns after reduction. |
| dependency | [Che26c](../audits/literature/Che26c/Yin_U001.md#multiplicity) | Multiplicity of the common factor at the original degree. |
| dependency | [C933 v35](Yin_C_G0933_v35.md#records) | Degree preservation for strict records. |
| dependency | [C345 v1010](Yin_C_G0345_v1010.md#images) | The degree at each input. |
| support | [C345 v1009](Yin_C_G0345_v1009.md#limits) | External evidence limits for the return cost bound. |
| review | [R2418](../audits/reviews/Yin_R_G2418_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |

## Current assessment

[Selected decision](#decision-two-growing-rows)
