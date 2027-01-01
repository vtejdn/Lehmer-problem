---
author: Yin
---

# Exact Frobenius values with a large saving in the torus integral

<a id="origin"></a>
## Enlarging the coefficient rectangle at a common precision

I developed this construction for Sheng Yin on 1 January 2027 UTC under the [individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) of the [common problem](../tasks/Yin_T_G0002_v1.md#contract) in [S100](../strategies/Yin_S_G0100.md#mechanism).
The [single variable projection in C570](Yin_C_G0570_v1.md#monomial-projection-uniform-margin) gives a rational representative of a monomial at all the roots, with a uniform saving in squared coefficient norm.
Here each required set of primes prescribes different finite orders at different Galois conjugates.
I preserve all the orbit values of the [simultaneous construction](Yin_C_G1036_v4.md#statement) for every subset at one common precision.
A larger rectangle permits a rational change of the polynomial without changing those values.
The integral approximation used below applies equally to powers of that rational polynomial, which makes the logarithmic saving grow.

<a id="statement"></a>
## Simultaneous savings on each nonempty selection of constraints

Use natural logarithms, the [normalization of C1036 v4](Yin_C_G1036_v4.md#statement) and Haar probability measure \(d\nu\) on the product of two unit circles.
For a nonzero Laurent polynomial \(G\) write
\[
           m(G)=\int\log|G|\,d\nu,\qquad
           \|G\|_j=\left(\sum_{a,b}|[X^aY^b]G|^j\right)^{1/j}
                         \quad(j=1,2).
\]
Thus \(\int |G|^2\,d\nu=\|G\|_2^2\) by integrating monomials.
For clarity, the logarithm is integrable.
Clear Laurent powers and regard \(G\) as a polynomial in \(Y\) with nonzero leading coefficient \(g(X)\).
The positive part is bounded by \(\log\max(1,\|G\|_1)\).
For almost all \(X\) the one variable root formula gives an integral over \(Y\) at least \(\log|g(X)|\), which is integrable over \(X\).
This bounds the integral of the negative part by the corresponding difference.
We also use \(m(P)\) for the total measure of a polynomial in one variable, with leading coefficient and multiplicities included.

Let \(P\) be the monic minimal polynomial of an algebraic unit of degree \(d\) and put \(\mu=m(P)\).
Take a Galois orbit \(\mathcal O\) of pairs of its roots, of size \(n=dm\), with \(m\) second coordinates above each first one.
Fix a nonempty finite set \(\mathcal P\) of primes of squarefree reduction and at each rational prime \(q\) choose a place of the splitting field with valuation \(v_q(q)=1\).
For \(p\in\mathcal P\) put \(J_p=\{(x,y)\in\mathcal O:\bar y=\bar x^p\}\) in the residue field and define
\[
             W_s(T)=\frac{s}{n}\sum_{p\in T}|J_p|\log p,\qquad
             C_s(T)=\exp W_s(T),\qquad T\subseteq\mathcal P .
\]

Let \(A\) be any real Laurent polynomial with \(A(x,y)=1\) on \(\mathcal O\).
Let \(\mathcal S\) be a finite exponent set containing its support and
\(\{0,\ldots,d-1\}\times\{0,\ldots,m-1\}\).
For every \(\epsilon>0\) there are arbitrarily large common precisions \(s\) divisible by \(n\), and nonzero integer Laurent polynomials \(F_T\) supported in \(\mathcal S\), such that
\[
 \begin{aligned}
 v_q(F_T(x,y))&=
   \begin{cases}
     s & q\in T,\ (x,y)\in J_q,\\
     0 & \text{otherwise}
   \end{cases}
       &&\big(q\text{ any prime},\ (x,y)\in\mathcal O\big),\\
 \|F_T/C_s(T)-A\|_1&\le\epsilon
       &&\big(T\text{ with } W_s(T)>0\big).
 \end{aligned}                                                       \tag{1}
\]
All values for disjoint unions multiply on the orbit, and \(F_T=1\) is allowed for \(W_s(T)=0\).
The \(F_T\) can be required to have the very same values as representatives in the original rectangle whose normalized coefficients are within \(\epsilon\) of the constant one in the sum of absolute coefficients.

More explicitly, let \(U\ge d,\ V\ge m\) be integers with \(K=UV>n\), and fix an integer \(k\ge1\) and \(0<\epsilon<1\).
One can achieve (1) with a suitable \(A\), spans of \(F_T\) at most \(k(U-1)+d-1,\ k(V-1)+m-1\) respectively, and for all \(T\) of positive weight,
\[
 \boxed{\quad
     \begin{aligned}
       \|F_T\|_1/C_s(T)&\le n^{k/2}+\epsilon,\\
       m(F_T)-W_s(T)&\le
             \tfrac k2\log(n/K)+\epsilon .
     \end{aligned}\quad}                                             \tag{2}
\]
For \(k=1\) one may also require \(\|F_T\|_2/C_s(T)\le\sqrt{n/K}+\epsilon\).
The shapes and precisions may be chosen after observing \(P,\mathcal O,\mathcal P,U,V,k,\epsilon\).

In particular, on [shrinking strict records](Yin_C_G0933_v35.md#records) take \(U=2d,\ V=2m\) and any \(k\to\infty\) with \(k\mu\to0\).
For all the positive weights simultaneously the spans \(D_1,D_2\) and logarithmic integrals can satisfy
\[
 \boxed{\qquad
    (D_1+D_2)\mu/d=o(1),\qquad
               W_s(T)-m(F_T)\ge k\log 2-o(1).
       \qquad}                                                       \tag{3}
\]
The lower bound concerns a difference with the finite weight, which itself can be arbitrarily large.
A separate [unrestricted span test](#long) gives arbitrarily large differences even at fixed \(P\) with normalized coefficient sum at most \(1+\epsilon\) for selections of positive weight.

<a id="approximation"></a>
## Rounding in the kernel of evaluation

Write \(V_0\) for the square evaluation matrix of the original rectangle.
The [invertibility proof in C1036 v4](Yin_C_G1036_v4.md#matrix) uses the \(d\) first roots and the \(m\) second roots above each.
Let \(V_{\mathcal S}\) be the matrix evaluating all the monomials of \(\mathcal S\) at the pairs in \(\mathcal O\).
The matrix \(M=V_0^t V_{\mathcal S}\), using ordinary transpose, has integer entries.
Indeed every entry is a sum of monomials in the unit roots, hence an algebraic integer, and the Galois action permutes the terms.
It has rank \(n\), since the columns from the original rectangle give the invertible submatrix \(V_0^t V_0\).
Its kernel is the kernel of \(V_{\mathcal S}\), since \(V_0^t\) is invertible.
In particular the real evaluation kernel has a real basis \(B_1,\ldots,B_h\) of integral Laurent polynomials by rational elimination and clearing denominators.

Write \(A-1=\sum_j t_j B_j\) with real \(t_j\).
Choose representatives \(G_T\) as in [C1036 v4, (2)](Yin_C_G1036_v4.md#statement) with tolerance smaller than \(\min(1,\epsilon/2)\).
Take \(G_T=1\) for \(W_s(T)=0\), as given by the empty product after ignoring primes with \(J_p=\varnothing\).
Indeed the construction permits ignoring these primes by first applying it on the remaining set and using the representative of the intersection.
If all constraints are empty, use one for every subset and any positive multiple of \(n\).
For \(W_s(T)>0\) add
\[
                        F_T=G_T+\sum_{j=1}^h u_{T,j} B_j
\]
where \(u_{T,j}\) is a nearest integer to \(C_s(T)t_j\).
For all other subsets keep \(F_T=G_T\).
The values at every pair are unchanged, so the exact finite orders and multiplicative identities are preserved.
Moreover
\[
            \|F_T/C_s(T)-A\|_1
             \le\epsilon/2+\frac{\sum_j\|B_j\|_1}{2C_s(T)}
                          \quad(W_s(T)>0).
\]
Here \(C_s(T)\ge2^{s/n}\).
At fixed data the common precision is available arbitrarily large, so (1) follows.

<a id="projection"></a>
## One rational polynomial with small quadratic mean

Use the rectangle of exponents \(0\le i<U,\ 0\le j<V\) for \(\mathcal S\) in the preceding matrix calculation.
Project the real coefficient space orthogonally to the complement of the evaluation kernel.
Using the row space of \(M\), the projection is
\[
                  \Pi=M^t(MM^t)^{-1}M .
\]
This is rational and symmetric, is idempotent and has trace \(n\).
It fixes the row space and annihilates the kernel.
This is the [monomial projection argument](Yin_C_G0570_v1.md#monomial-projection-uniform-margin) applied to the orbit and to a rectangular set of exponents.
For its coordinate vectors \(e_{ij}\), the sum of \(\|\Pi e_{ij}\|_2^2\) is \(n\) by idempotence and symmetry.
Choose a pair \(i,j\) giving squared norm at most \(n/K\).
The polynomial \(Q\) with coefficient vector \(\Pi e_{ij}\) agrees with \(X^iY^j\) on the orbit since their difference lies in the kernel.
Define
\[
                     H=X^{-i}Y^{-j}Q .
\]
The two coordinates are nonzero, so \(H=1\) on the orbit.
Its squared coefficient norm is at most \(n/K\) and its coefficient sum is at most \(\sqrt K\sqrt{n/K}=\sqrt n\) by Cauchy–Schwarz.

<a id="powers"></a>
## Amplifying the saving before choosing the precision

Take \(A=H^k\) in (1), with the union of the support of \(A\) and the original rectangle.
The exponent ranges of \(A\) are contained in
\[
                 [-ki,k(U-1-i)]\times[-kj,k(V-1-j)] .
\]
Both intervals contain zero, so including the rectangle gives the stated bounds on the spans.
The coefficient sum of \(A\) is at most \(n^{k/2}\).
Use (1) with a tolerance \(0<\delta\le\epsilon\) to be chosen.
Then on the torus the absolute difference between \(F_T/C_s(T)\) and \(H^k\) is at most \(\delta\) for \(W_s(T)>0\).
Taking the \(k\)th root of the modulus gives
\[
          |F_T/C_s(T)|^{1/k}\le |H|+\delta^{1/k},
\]
since raising the right side to \(k\) gives at least \(|H|^k+\delta\).
The quadratic mean of the left side is at most \(\sqrt{n/K}+\delta^{1/k}\), by the triangle inequality for the \(L^2\) norm.
Concavity of the logarithm therefore gives
\[
              m(F_T)-W_s(T)
                  \le k\log(\sqrt{n/K}+\delta^{1/k}).
\]
Choose \(\delta\) sufficiently small that
\(\delta^{1/k}\le\sqrt{n/K}(e^{\epsilon/k}-1)\).
This proves (2), including the quadratic bound for \(k=1\).
For \(K=4n\), letting \(\epsilon\to0\) and using \(m\le d\) in the span bounds gives (3).

<a id="long"></a>
## Arbitrary spans at a fixed polynomial

For every fixed \(P\) as in the statement and every \(0<\delta<1\), there is a real Laurent polynomial \(A_0(X)\) in the first variable alone with
\[
           A_0(x)=1\quad(P(x)=0),\qquad
           \|A_0\|_1\le 1+\delta,\qquad \|A_0\|_2\le\delta.            \tag{4}
\]
If there are no roots of modulus one, even \(\|A_0\|_1\le\delta\) is possible.
If there is such a root, its value forces \(\|A_0\|_1\ge1\).

Write \(L_x(X)=\prod_{P(y)=0,\ y\ne x}(X-y)/(x-y)\).
When roots of modulus one are present choose \(h\) with \(1/\sqrt h<\delta/2\), and set
\[
                       B(X)=h^{-1}\sum_{a=1}^h X^{a l}.
\]
There are positive integers \(l\) with all \(x^l\) at the roots of modulus one arbitrarily close to one.
Indeed partition the finite product of the circles into finitely many sets of arbitrarily small diameter and take a positive difference of two indices whose power tuples fall in the same part.
Choose \(l\) so that
\(\sum_{|x|=1}|1-B(x)|\|L_x\|_1<\delta/4\).
The distinct exponents give \(\|B\|_2=1/\sqrt h\) and \(\|B\|_1=1\).
In the absence of such roots take \(B=0\).

Now use the Laurent polynomial
\[
                 A_0(X)=B(X)+\sum_{P(x)=0}
                       (1-B(x)) L_x(X)(X/x)^{a_x}.
\]
Take \(a_x=0\) on the circle, a large positive integer for \(|x|>1\) and a negative integer of large modulus for \(|x|<1\).
Use the same exponent for complex conjugates, which makes the coefficients real.
Choosing the exponents after \(B\) makes the sum of absolute coefficients of the corrections off the circle less than \(\delta/4\), since their respective factors are \(|x|^{-a_x}\).
All the corrections except the one at \(x\) vanish there.
This proves (4).

Using (1) with \(A=A_0\) and tolerance \(\delta\) gives \(\|F_T\|_1/C_s(T)\le1+2\delta\) and \(\|F_T\|_2/C_s(T)\le 2\delta\) for the positive weights.
Hence \(m(F_T)-W_s(T)\le\log(2\delta)\) by concavity.
Here the exponents used in (4) can be arbitrarily large relative to the original degree, even before choosing \(s\).
This explains the need to control the exponent spans when comparing the normalized sum of absolute coefficients with the signed saving.

<a id="limits"></a>
## What the smaller spans still cost

The gain in (3) comes from an actual integer polynomial, with the finite conditions imposed at every indicated pair and all other prime orders zero.
The choice in (2) permits a rapidly growing normalized sum of absolute coefficients.
No conclusion in (1) through (4) gives an absolute bound on the unnormalized polynomial height, or an upper bound on the [joint integral for a prescribed simple pole](Yin_C_G1028_v20.md#statement).
In particular, an arbitrarily large difference from \(W_s(T)\) is compatible with a large positive value of the logarithmic measure itself.
The construction leaves the unrestricted problem open.

## Assessment history

### Decision signed-savings-at-the-same-local-values

| Field | Value |
| --- | --- |
| date | 2027-01-01T18:11 |
| status | proved |
| reason | I accept (1) through (4) and the separate restrictions after R3402 and R3403. The transpose of the rectangular evaluation basis supplies an integer matrix with the same kernel on all real coefficients. Rounding in that kernel preserves the entire tuple of orbit values. The quadratic projection can therefore be raised to a power before choosing the common precision, so the loss in the spans and the gain in the torus integral apply to one polynomial for each positive weight. The last construction uses unrestricted exponents. The gain is measured from the finite value and leaves the absolute integral and coefficient costs uncontrolled. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C1036 v6](#statement) | Simultaneous approximation in one evaluation kernel, growing signed savings with small span cost and a different bound at unrestricted spans. |
| argument | [Integer kernel](#approximation) | Identical values at every pair. |
| argument | [Projection](#projection) | Quadratic mean in a larger rectangle. |
| argument | [Amplification](#powers) | Fixed powers before the common precision. |
| argument | [Arbitrary powers](#long) | Small coefficient sum without the span limit. |
| argument | [Scope](#limits) | Relative saving and remaining costs. |
| dependency | [C570 v1](Yin_C_G0570_v1.md#monomial-projection-uniform-margin) | One variable projection argument. |
| dependency | [C1036 v4](Yin_C_G1036_v4.md#statement) | Common precision and valuation constraints. |
| dependency | [C1036 v4](Yin_C_G1036_v4.md#matrix) | Invertibility of the rectangular evaluation basis. |
| dependency | [C933 v35](Yin_C_G0933_v35.md#records) | Degree and unit hypotheses. |
| dependency | [C1028 v20](Yin_C_G1028_v20.md#statement) | Joint integral for comparison only. |
| review | [R3402](../audits/reviews/Yin_R_G3402_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |
| review | [R3403](../audits/reviews/Yin_R_G3403_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |

## Current assessment

[Selected decision](#decision-signed-savings-at-the-same-local-values)
