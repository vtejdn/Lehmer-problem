---
author: Yin
---

# Simultaneous integral interpolation at a common precision with nearly minimal length

<a id="origin"></a>
## Can the full set of coefficients attain the finite contribution?

I developed this construction for Sheng Yin on 1 January 2027 UTC under the [individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) of the [common problem](../tasks/Yin_T_G0002_v1.md#contract).
A strategy delegate in [S100](../strategies/Yin_S_G0100.md#mechanism) proposed testing the full degree in each variable on a Galois orbit of pairs of roots.
The question is whether one can remove the logarithm of the number of coefficients from the direct upper bound when the precision is free.
I compare two precisions, retaining a quotient for which all surplus finite valuations cancel.
A separate congruence at the primes of the evaluation determinant puts that quotient back in the same integral coefficient module.
The construction is simultaneous over all subsets of the prescribed primes.

<a id="statement"></a>
## Exact finite values and a uniform approximation to a constant

Use natural logarithms and the [circle normalization of Den09, arXiv v1, Section 1, pp. 1–2](../audits/literature/Den09/Yin_U001.md#mahler-measure).
For a polynomial \(P(X)=a\prod_i(X-x_i)\) its total logarithmic Mahler measure is \(\log|a|+\sum_i\log\max(1,|x_i|)\) by the [one variable root formula](../audits/literature/Den09/Yin_U001.md#root-formula-scope) derived from [Hay59, Part I, (1.2), pp. 3–4](../audits/literature/Hay59/Yin_U001.md#hay59-u001), with multiplicities and circle zeros included.

Let \(P\in\mathbb Z[X]\) be monic irreducible of degree \(d\) with \(\mu=m(P)\).
Let \(\mathcal O\) be any orbit of ordered pairs \((i,j)\) of indices of its roots under the Galois group of the splitting field \(L\) over \(\mathbb Q\).
Each first index occurs with the same number \(m\) of second indices, and each second index occurs \(m\) times, by transitivity.
Set \(n=dm\).
Write \(\mathcal B\) for the space of polynomials
\[
             F(X,Y)=\sum_{0\le i<d,\ 0\le j<m} a_{ij} X^i Y^j ,
      \qquad  \|F\|_1=\sum_{i,j}|a_{ij}|.
\]
We specify the coefficients when using this space.
Write \(F_\lambda=F(x_i,x_j)\) for \(\lambda=(i,j)\in\mathcal O\).

For each rational prime \(q\) choose an embedding of \(L\) into \(\overline{\mathbb Q}_q\), and use the valuation \(v_q(q)=1\) there, \(v_q(0)=+\infty\).
Let \(\mathcal P\) be a nonempty finite set of \(r\) primes of squarefree reduction of \(P\).
For \(p\in\mathcal P\) let
\[
          J_p=\{(i,j)\in\mathcal O:\bar x_j=\bar x_i^p\},
            \qquad l_p=|J_p| .
\]
This is the graph of residue Frobenius restricted to the orbit.
For \(s>0\) an integer and \(T\subseteq\mathcal P\) set
\[
             W_s(T)=\frac{s}{n}\sum_{p\in T}l_p\log p,\qquad
             C_s(T)=e^{W_s(T)} .
\]

Fix \(0<\epsilon<1\).
There exists an integer \(B\ge1\) satisfying
\[
       \log B\ll r\big(n^2\log(2n)(\log(2n)+d\mu)
                         +n\log(2r/\epsilon)\big)                    \tag{1}
\]
with absolute implied constant, such that in **every** set of \(B+1\) distinct nonnegative multiples of \(n\) we can choose two with positive difference \(s\) having the following property.
For every \(T\subseteq\mathcal P\) there is a nonzero \(F_T\in\mathcal B\) with integer coefficients satisfying
\[
 \boxed{\quad
   \begin{aligned}
    v_q((F_T)_\lambda)&=
       \begin{cases}
           s & q\in T,\ \lambda\in J_q,\\
           0 & \text{otherwise},
       \end{cases}
        &&(q\text{ any rational prime},\ \lambda\in\mathcal O),\\
   \|C_s(T)^{-1}F_T-1\|_1&\le\epsilon .
   \end{aligned}\quad}                                               \tag{2}
\]
The case distinction uses \(J_q\) only when \(q\in T\).
In particular \(C_s(T)\) is a positive integer.
The polynomials can be chosen so that on the orbit their values for disjoint unions multiply.
One may take \(s\le nB\), or require \(s\) to be an arbitrarily large multiple of a prescribed positive integer by starting with suitable multiples in the chosen set.
No upper bound \(nB\) is asserted in the latter case.

For an arbitrary positive precision \(s\), let \(H_s(T)\) be the minimum \(\log\|F\|_1\) for nonzero integral \(F\in\mathcal B\) with \(v_p(F_\lambda)\ge s\) at the selected \(p\in T,\lambda\in J_p\).
Then
\[
 \begin{aligned}
 H_s(T)&\ge W_s(T)-(d+m-2)\mu/d
                          &&\text{for every }s,\\
 H_s(T)&\le W_s(T)+\log(1+\epsilon)
                          &&\text{for the common choices in (2)} .
 \end{aligned}                                                       \tag{3}
\]
Along [shrinking strict records](Yin_C_G0933_v35.md#records) there are therefore common precisions with
\[
                \max_{T\subseteq\mathcal P}|H_s(T)-W_s(T)|=o(1)
\]
for every sequence of orbits and finite prime sets as above.
The degree and the number of primes may grow freely.
The estimate at selected precisions does not give a comparable upper bound at precision one.

<a id="matrix"></a>
## Integral evaluation and rational coordinates

Let \(V\) have rows indexed by \(\lambda=(i,j)\in\mathcal O\) and columns by the monomials of \(\mathcal B\), with entries their evaluations at \((x_i,x_j)\).
This matrix is invertible.
Indeed for each fixed \(i\) a polynomial vanishing there at the \(m\) distinct second arguments has all its \(Y\)-coefficients zero at \(x_i\) by its degree in \(Y\).
The \(d\) first arguments then force all coefficients to vanish.
The argument also works after reduction at each \(p\in\mathcal P\), since all roots are then distinct.
In particular
\[
                  D=|\det(V)^2|
\]
is a positive rational integer divisible by none of those primes.
The square is an algebraic integer fixed by the Galois group permuting the rows.
Here and below we use the [splitting field and fixed field properties in Mil22, Chapter 3, pp. 44–45](../audits/literature/Mil22/readme.md#finite-splitting-field).
For an integral polynomial \(F\) the product of the \(F_\lambda\) is a rational integer by the same reasoning.
For \(0\ne F\in\mathcal B\) with rational coefficients every \(F_\lambda\) is nonzero, since one zero would force them all to vanish.

Any tuple \(z=(z_\lambda)\) over \(L\) satisfying \(\sigma z_\lambda=z_{\sigma\lambda}\) for the Galois group has rational coordinates \(V^{-1}z\), by uniqueness of the solution of the linear system.
This applies to entrywise products and quotients of such tuples with nonzero denominators.
At \(q\nmid D\) the inverse matrix has integral entries at the chosen place.
For \(q\mid D\) its entries have valuation at least \(-v_q(D)/2\) by cofactors.
Consequently \(V^{-1}z\) is integral over \(\mathbb Z\) if the entries of this equivariant tuple have nonnegative valuations at every prime and
\[
                  v_q(z_\lambda-1)\ge v_q(D)
                              \qquad(q\mid D,\ \lambda\in\mathcal O). \tag{4}
\]
Indeed the constant tuple one has the integral coordinates of the constant monomial.
The rational coordinates of \(z\) are then integral at every rational prime.

<a id="single"></a>
## One representative at each prime and each starting precision

Fix \(p\in\mathcal P\).
In \(\mathbb Z^n\) the coefficients with \(v_p(F_\lambda)\ge t\) on \(J_p\) form a subgroup of index \(p^{t l_p}\) at every nonnegative integer \(t\).
We prove the count directly.
Let \(M\) be the matrix
\[
        M=V^{-1}\operatorname{diag}(x_j-x_i^p)_{\lambda=(i,j)}V .
\]
It is rational by equivariance of each column of the linear system and integral at \(p\) by the unit determinant there.
Each residue of \(x_i\) is fixed by the \(d!\)th power of Frobenius because it lies in the permuted set of the \(d\) distinct roots modulo \(p\).
Thus each nonzero residue of \(x_j-x_i^p\) has \((p^{d!}-1)\)st power one.
It follows that
\[
       I-M^{(p^{d!}-1)p^a}\ \longrightarrow\
       A_p=V^{-1}\operatorname{diag}(\mathbf 1_{J_p})V
                                    \quad(a\to\infty)
\]
in the chosen \(p\)-adic field.
Indeed positive orders tend to infinity under the indicated powers, and if \(v_p(z-1)>0\), binomial expansion gives
\[
               v_p(z^p-1)\ge
                     \min\{1+v_p(z-1),p\,v_p(z-1)\}.
\]
Iteration makes this bound tend to infinity, including at \(p=2\).
Consequently \(A_p\) is an idempotent over \(\mathbb Z_p\) of rank \(l_p\) over \(\mathbb Q_p\), by completeness of \(\mathbb Q_p\) and its displayed diagonalization after extension.

The image and kernel of \(A_p\) give a direct sum over \(\mathbb Z_p\).
For clarity, reduce these images of \(A_p\) and \(I-A_p\) modulo \(p\), choose bases of their complementary images there and lift the basis elements by applying the same projectors to lifts.
The combined columns have determinant a unit, so form a basis.
In this basis the idempotent is diagonal with \(l_p\) entries one and the rest zero.
For an integer coefficient vector \(a\), the congruence on \(J_p\) is exactly \(A_p a\in p^t\mathbb Z_p^n\), since \(V,V^{-1}\) both have integral entries at the chosen place.
The coefficient vectors over \(\mathbb Z\) cover all residues in this basis modulo \(p^t\), proving the index.

From now on take \(t\) a nonnegative multiple of \(n\), and define \(C_{p,t}=p^{t l_p/n}\).
The integer box with coordinates from zero to \(C_{p,t}\) has more vectors than the index.
A difference in one coset gives a nonzero \(F_{p,t}\in\mathcal B\) with the required congruences, integer coefficients and \(\|F_{p,t}\|_1\le n C_{p,t}\).
Put
\[
      z_{p,t,\lambda}=(F_{p,t})_\lambda,\qquad
      A=2n e^{2d\mu},\qquad M_0=\lceil A^n\rceil .
\]
Every root has complex modulus at most \(e^\mu\), hence \(|z_{p,t,\lambda}|\le A C_{p,t}\).
Define the positive integer
\[
             h_{p,t}=\frac{|\prod_\lambda z_{p,t,\lambda}|}
                              {p^{t l_p}}\le M_0                     \tag{5}
\]
by the valuation constraint and the archimedean bound.
Since the product of \(|z_{p,t,\lambda}|/C_{p,t}\) is at least one, each of these moduli is at least \(A^{1-n}\ge 1/M_0\).

<a id="finite"></a>
## Matching the surplus valuations and the coefficients at the bad primes

At each \(q\) and every \(\lambda\), let
\[
 e_{p,t,q,\lambda}=
        v_q(z_{p,t,\lambda})-t\,\mathbf 1_{\{q=p,\ \lambda\in J_p\}}
        \ \ge\ 0 .
\]
The sum over \(\lambda\) is \(v_q(h_{p,t})\) by (5).
Each surplus has denominator at most \(n\).
In fact \(z_{p,t,\lambda}\) is a nonzero root of a monic integer polynomial of degree \(n\), obtained by taking all the conjugate values on the orbit as roots.
At a root at least two nonzero terms tie for the minimum valuation.
Their exponent difference has absolute value between one and \(n\), and their coefficient valuations are integers.
Subtracting the indicated integer preserves the denominator bound.

For fixed \(p\), record the following data at \(t\).

1. Record \(h=h_{p,t}\) and all the surplus valuations.
   For fixed \(h\) there are at most \((1+n^2)^{n\log_2 M_0}\) possibilities for these valuations.
   At \(q\mid h\) each entry has at most \(1+n^2 v_q(h)\le(1+n^2)^{v_q(h)}\) choices by summing over denominators from one to \(n\), and at all other primes it is zero.
   Now use \(\sum_q v_q(h)\le\log_2 M_0\).
2. Record the coefficients of \(F_{p,t}\) modulo \(D h\), giving at most \((D M_0)^n\) further possibilities.

When \(t>t'\) give the same data, the tuple
\[
                       u_{p,\lambda}=z_{p,t,\lambda}/z_{p,t',\lambda}
\]
has valuations exactly \((t-t')\mathbf 1_{\{q=p,\ \lambda\in J_p\}}\) at every \(q,\lambda\).
At \(q\mid D\) the chosen \(p\) is different from \(q\).
The numerator of \(u_{p,\lambda}-1\) before dividing by \(z_{p,t',\lambda}\) has valuation at least \(v_q(Dh)\), by the coefficient congruences and integrality of the roots.
The denominator has valuation at most \(v_q(h)\).
This gives (4) simultaneously at all the bad primes.
It also gives (4) for any product of tuples so obtained, because \(1\) modulo \(D\) is preserved under products.

<a id="infinite"></a>
## Matching at every embedding at once

Use the complex matrix \(V\) and put
\[
        H=1+\sum_{i,j}|(V^{-1})_{ij}|,\qquad
        \eta=\frac{\epsilon}{4 r H M_0}.
\]
In the complex disk of radius \(A\) record a square of side \(\eta/2\) containing each \(z_{p,t,\lambda}/C_{p,t}\), using a fixed rectangular grid with ties resolved consistently.
This third record uses at most \((2+4A/\eta)^{2n}\) choices at each prime.
If two precisions have the same records, each ratio above satisfies
\[
          \left|u_{p,\lambda}/C_{p,t-t'}-1\right|
                   \le M_0\eta=\frac{\epsilon}{4rH}.
\]
Here the matching square bounds the difference by \(\eta\) and (5) gave the lower bound on the denominator after normalization.

The total number of records over all \(r\) primes is at most
\[
 B=\left\lceil
     \left(M_0(1+n^2)^{n\log_2 M_0}(D M_0)^n
                    (2+4A/\eta)^{2n}\right)^r
   \right\rceil .
\]
This gives (1).
Indeed the row lengths of \(V\) and its square submatrices are at most \(\sqrt n e^{2d\mu}\le A\).
Their determinants are bounded by the product of the row lengths by successive orthogonal projection.
Thus \(D\le A^{2n}\), \(H\le1+n^2 A^{n-1}\) by cofactors and \(D\ge1\), and \(\log M_0\le n\log A+\log2\).
Substitution gives the stated bound.

Take two precisions \(t>t'\) with identical records in the given set, and put \(s=t-t'\).
For every \(T\) use the tuple \(z_\lambda=\prod_{p\in T}u_{p,\lambda}\).
It is equivariant, has the valuations in (2) and satisfies (4).
The matrix argument therefore gives an integral polynomial \(F_T\) in the required space with exactly these values.
For the empty set it is one.
In the complex embedding
\[
                \max_\lambda |z_\lambda/C_s(T)-1|
                     \le e^{\epsilon/(4H)}-1
                     \le\epsilon/(2H) .
\]
The last inequality follows by bounding the exponential series by the geometric series at arguments at most \(1/4\).
Applying \(V^{-1}\) gives (2).
For the first bound on \(s\) use \(0,n,\ldots,nB\).
Taking arbitrarily large common spacings divisible by both \(n\) and a prescribed integer gives the second assertion.

<a id="comparison"></a>
## The norm and the remaining signed estimate

For a nonzero admissible integral \(F\) the product of its orbit values is a nonzero integer divisible by \(\prod_{p\in T}p^{s l_p}\).
On the other hand
\[
 |F_\lambda|\le\|F\|_1
           \max(1,|x_i|)^{d-1}\max(1,|x_j|)^{m-1}
            \quad\text{for }\lambda=(i,j).
\]
Each index occurs \(m\) times in each position.
Taking logarithms of the product and dividing by \(n\) proves the lower bound in (3).
The minimum exists by integrality of \(\|F\|_1\) and availability of a constant divisible by every prescribed prime power.
At the common choices of \(s\), (2) gives the upper bound in (3).
Now take any \(\epsilon\to0\) along the records and use \(m\le d\) to prove the assertion with \(o(1)\).

In this construction all the normalized values on the unit torus are within \(\epsilon\) of one by the coefficient estimate.
In particular, at every point of that torus,
\[
           \log(1-\epsilon)\le
              \log|F_T|-W_s(T)
                  \le\log(1+\epsilon).
\]
The uniform approximation removes the length loss at variable precision, while also preventing a fixed saving in the logarithm on the torus for these specific representatives as \(\epsilon\to0\).
The finite interpolation therefore supplies no contradiction for a shrinking record and no solution of the unrestricted measure problem.

## Assessment history

### Decision integral-interpolation-at-variable-precision

| Field | Value |
| --- | --- |
| date | 2027-01-01T17:55 |
| status | proved |
| reason | I accept (1) through (3) and their consequences after R3395 and R3397. The local projector acts on the entire evaluation basis. The surplus valuations of two matching representatives cancel separately at every embedding, including at the bad primes. Congruence of their coefficient vectors there also puts the ratios and their products back in the original integer module. Matching all the retained data at once gives a common precision for every subset. The approximation removes the additive length loss but leaves no fixed saving on the torus. The precision may be large and cannot be prescribed by this argument. For the attribution raised in R3397 I checked the row norm formulation on page 1 of Nay18 and its reference 10 on page 20. The proof here uses the local row projection argument. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C1036 v4](#statement) | Exact local interpolation for every subset at one of the specified precision differences and a simultaneous upper bound in absolute length. |
| argument | [Evaluation](#matrix) | Integral coordinates at good and bad primes. |
| argument | [Projector](#single) | Single prime index and coefficient box. |
| argument | [Finite data](#finite) | Surplus valuations and fixed modulus. |
| argument | [Complex data](#infinite) | Number of choices and simultaneous approximation. |
| argument | [Norm](#comparison) | Lower bound and torus limitation. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#mahler-measure) | Circle normalization. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#root-formula-scope) | Total measure with leading coefficient. |
| dependency | [Hay59](../audits/literature/Hay59/Yin_U001.md#hay59-u001) | Jensen formula including circle zeros. |
| dependency | [C933 v35](Yin_C_G0933_v35.md#records) | Strict record and degree hypotheses. |
| dependency | [../audits/literature/Mil22/readme.md](../audits/literature/Mil22/readme.md#finite-splitting-field) | Transitive action. |
| support | [Nay18](../audits/literature/Nay18/readme.md#edition) | Source edition for the classical determinant comparison. |
| support | [Nay18 p. 1](../literature/pdf/Nay18--1704.05421v2.pdf#page=1) | Section 1 explicitly identifies the row norm inequality as Hadamard’s determinant inequality. |
| support | [Nay18 p. 20](../literature/pdf/Nay18--1704.05421v2.pdf#page=20) | Reference 10 identifies the 1893 paper. Historical attribution through this source only. |
| review | [R3395](../audits/reviews/Yin_R_G3395_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |
| review | [R3397](../audits/reviews/Yin_R_G3397_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |

## Current assessment

[Selected decision](#decision-integral-interpolation-at-variable-precision)
