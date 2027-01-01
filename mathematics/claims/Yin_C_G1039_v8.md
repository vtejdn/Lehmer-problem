---
author: Yin
---

# Two arithmetic tests on a sequence of weighted powers

<a id="origin"></a>
## Which powers have to be integral?

I developed this comparison on 1 January 2027 UTC for Sheng Yin in [S104](../strategies/Yin_S_G0104.md#moments) under the [individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) of the [common problem](../tasks/Yin_T_G0002_v1.md#contract).
The [rank-one phase argument](Yin_C_G0904_v288.md#unrestricted) uses a finite coefficient bound on the entire determinant.
The [first coefficient comparison in C904 v282](Yin_C_G0904_v282.md#slice) uses two scalars at its finite places.
I identify exactly those scalars in the moment sequence.
Keeping a common upper bound at all embeddings improves the constant in this setting.
The weights may be complex, with an explicit cost, and only the two observations need be matched across embeddings.

<a id="statement"></a>
## The first nonzero term and the first departure

Use natural logarithms and write \(\log^+t=\max(0,\log t)\) for \(t>0\).
Take distinct nonzero complex numbers \(x_1,\ldots,x_s\), nonzero complex weights \(p_i\) of sum one, and put
\[
           a_j=\sum_i p_i x_i^j\qquad (j\ge0),\qquad
           V=\sum_i|p_i|,\qquad M=\sum_i\log^+|x_i| .
\]
Let \(N\ge1\) be the first positive index with \(a_N=a\ne0\).
There is such an index and \(N\le s\).
Form the reference sequence
\[
                  g_j=\begin{cases}
                    a^{j/N}&N\mid j,\\
                    0&N\nmid j .
                  \end{cases}
\]
If a departure occurs, put \(l=\min\{j:a_j\ne g_j\}\), \(c=a_l-g_l\).
Then
\[
                        N<l\le N+s-1 .                              \tag{1}
\]
There is no departure precisely when \(s=N\), the nodes are the full set of \(N\)-th roots of \(a\), and every weight is \(1/N\).

For the cost of the weights use
\[
 \mathcal A(V)=\frac1{2\pi}\int_0^{2\pi}
            \operatorname{arsinh}\!\left(\sqrt{V^2-1}\,|\sin(\theta/2)|\right)d\theta,
 \qquad
 L=M+\mathcal A(V).
\]
Thus \(\mathcal A(1)=0\), and
\(\mathcal A(V)\le\operatorname{arsinh}(2\sqrt{V^2-1}/\pi)\le\operatorname{arcosh} V\).
Positive weights cost zero.
For any departure, with \(t=|a|\), we have
\[
        \boxed{\quad t\le e^L,\qquad
              |c|\le(1+t)(e^L-t e^{-L})
                    \le e^{2L}-t^2 e^{-2L}.\quad}                   \tag{2}
\]

**Arithmetic observations.**
Let \(a,c\ne0\) be in a number field \(K\).
At every embedding \(\sigma\) assume there is a list as above giving the observations \(\sigma a,\sigma c\), with the same \(N,l\).
The nodes, weights and their number can otherwise vary arbitrarily.
Write \(L_\sigma\) for the corresponding cost, \(\bar L=\mathbb E_\sigma L_\sigma\), counting all embeddings uniformly.
Use the finite denominator height
\[
 h_f(y)=[K:\mathbb Q]^{-1}\sum_{\mathfrak p}
                 \max(0,-\operatorname{ord}_{\mathfrak p}y)\log\mathrm N\mathfrak p .
\]
Then
\[
       e^{-h_f(c)}
                \le e^{2\bar L}-e^{-2\bar L-2h_f(a)}.                \tag{3}
\]
In particular if \(a\) and \(a_l=c+g_l\) are algebraic integers then
\(\bar L\ge \tfrac12\log((1+\sqrt5)/2)\).

If \(a\) is integral and every \(L_\sigma\le H\) for \(0<H\le\frac12\log3\), then
\[
                   \boxed{\quad e^{-h_f(a_l)}\le4\sinh H .\quad}     \tag{4}
\]
Thus for integral \(a,a_l\),
\[
                     \max_\sigma L_\sigma\ge
                   \log\!\left(\frac{1+\sqrt{17}}4\right).          \tag{5}
\]
There is no assumption on the integrality of moments above \(l\).
In (4) the finite cost at the departure grows at least as \(\log(1/H)-O(1)\) as \(H\to0\).

**An integer polynomial.**
Let \(P\) be a nonzero monic integer polynomial with [total logarithmic Mahler measure](Yin_C_G1036_v9.md#statement) \(m(P)\).
At each embedding allow any distinct nonzero roots of \(P\), with arbitrary additional distinct roots of unity and any positive weights of sum one.
In this assertion all nodes in the list are distinct.
If the two integral observations are realized as above then
\[
                         m(P)\ge \log\!\left(\frac{1+\sqrt{17}}4\right) . \tag{6}
\]
The bound (4) at the departure is strict if \(0<m(P)\le\frac12\log3\) and (4) is applied with \(H=m(P)\) to an integral \(a\).
In particular no such realization with two integral observations exists even at equality in (6).
A single list suffices for rational integer observations.
A list of algebraic nodes from \(P\) and roots of unity with totally positive algebraic weights supplies all the required lists by conjugation if its two observations are integral and there is a departure.
One may use a common number field containing the data.

<a id="series"></a>
## Locating the two observations

Introduce
\[
 D(z)=\prod_i(1-x_i z),\qquad
 Q(z)=\sum_i p_i\prod_{j\ne i}(1-x_j z),\qquad
 B(z)=\sum_{j\ge0}a_j z^j=Q(z)/D(z).
\]
The expansion holds as a germ at zero by geometric series.
Here \(Q(0)=D(0)=1\), \(\deg Q\le s-1\), and \(Q(1/x_i)\ne0\) for every \(i\) by distinctness and the nonzero weights.
In particular \(Q-D\) has degree \(s\) and its order of vanishing at zero is \(N\), proving existence and the first bound.
Put
\[
                         R(z)=z^{-N}(Q-D).
\]
Then \(R(0)=a\) and
\[
             B(z)-\frac1{1-a z^N}
                          =\frac{z^N(R-aQ)}{D(1-a z^N)} .            \tag{7}
\]
If \(R-aQ\ne0\), the first nonzero coefficient of that polynomial occurs at \(l-N\) and equals \(c\).
Its degree is at most \(s-1\), proving (1).
If \(R=aQ\), coprimality gives \(Q=1\) and \(D=1-a z^N\).
This gives exactly the indicated nodes, and the geometric sum on all \(N\)-th roots gives the reference sequence with equal weights.
The weights are unique by the invertible Vandermonde system on indices \(0,\ldots,N-1\).
This proves both directions of the exceptional case.

<a id="phase"></a>
## A phase on a projection which need not be orthogonal

Write \(X=\operatorname{diag}(x_i)\), \(u_i=\sqrt{|p_i|}\), \(v_i=\overline{p_i}/u_i\).
Then \(v^*u=1\), \(E=uv^*\) is idempotent and \(\|u\|^2=\|v\|^2=V\).
For \(Y\) on the unit circle,
\[
           \det(I-zX(I-E+YE))=Q(z)-Y z^N R(z).                      \tag{8}
\]
Indeed factor \(I-zX\) out of the determinant away from its zeros.
The remaining rank-one term gives
\[
         1-(Y-1)v^*(I-zX)^{-1} z X u=1-(Y-1)(B-1)
\]
by expanding the determinant with at most one column from the rank-one change.
Multiplication by \(D\) gives (8) as a polynomial identity, including at the omitted points.

For \(V=1\) equality in the triangle inequality and \(\sum p_i=1\) imply that all weights are positive.
Then \(E\) is an orthogonal projection and \(I-E+YE\) is unitary.
For \(V>1\) choose a first orthonormal vector along \(u\) and a second along the perpendicular component of \(v\).
On this plane \(I-E+YE\) has matrix
\[
             \begin{pmatrix}Y&(Y-1)\sqrt{V^2-1}\\ 0&1\end{pmatrix},
\]
since the component of \(v\) along the first vector is \(1/\sqrt V\).
On the orthogonal complement the map is the identity.
The two singular values on the plane have product one and sum of squares \(2+|Y-1|^2(V^2-1)\) by the determinant and trace of its positive square.
With \(Y=e^{i\theta}\), the logarithm of the larger one is
\(\operatorname{arsinh}(\sqrt{V^2-1}|\sin(\theta/2)|)\).
Averaging and using concavity of \(\operatorname{arsinh}\) on nonnegative arguments gives the stated bounds for \(\mathcal A(V)\).

Use the [exterior power estimate in C934 v9](Yin_C_G0934_v9.md#plane) as in [C904 v288](Yin_C_G0904_v288.md#phase).
If the product operator in (8) has \(j\) eigenvalues of modulus greater than one, with multiplicities, their product is an eigenvalue on the \(j\)-th exterior power by triangularization.
Its absolute value is at most the product of the norms of the two exterior powers, using the empty product one when \(j=0\).
In orthonormal singular bases each such norm is the product of the \(j\) largest singular values of the corresponding operator.
Thus by the one-variable root formula the logarithmic measure in \(z\) in (8) is at most
\[
                  M+\operatorname{arsinh}(\sqrt{V^2-1}|\sin(\theta/2)|).
\]
Integrate over the phase \(Y\).
In the other order of integration the linear expression in \(Y\) has logarithmic measure \(\log\max(|Q(z)|,|R(z)|)\) on \(|z|=1\).
The two polynomials have no common zero since \(Q,D\) are coprime.
The interchange follows from [the sublevel estimate (5) for logarithmic integrability](Yin_C_G0904_v276.md#sublevel) or by applying nonnegative integration to the logarithm subtracted from a fixed upper bound, since the iterated integral in the first order is finite.
For the latter use [Tonelli's theorem in Tao11](../audits/literature/Tao11/Yin_U001.md#fubini).
Consequently with probability arclength \(\nu\),
\[
             J=\int\log\max(|Q|,|R|)\,d\nu\le L .                    \tag{9}
\]

<a id="coefficients"></a>
## The coefficient at the first difference

The [circle calculation of C904 v282, (5)–(7)](Yin_C_G0904_v282.md#slice) applies with first polynomial \(Q\), second polynomial \(R\), and first difference \(R-aQ\) at index \(l-N\).
We use only its complex analytic calculation at one embedding.
In the notation there the initial normalized moduli are \(e^{-J}, t e^{-J}\) and the difference of products of coefficients has modulus \(e^{-2J}|c|\).
Both initial moduli are at most one by the one-variable formula at the constant terms.

For clarity, divide both polynomials by the same nonvanishing analytic function with modulus normalization given by the exponential of the analytic Poisson integral of their boundary log maximum.
This function has value \(e^J\) at zero and the two quotients are bounded by one on the disk by the [factor-by-factor comparison there](Yin_C_G0904_v282.md#slice).
The normalized difference has no terms below index \(l-N\), which gives the coefficient identity above.
The [disk coefficient estimate](../audits/literature/ABS17/readme.md#edition), as proved in that comparison, bounds each positive-index coefficient by one minus the squared modulus of its constant term.
It follows by averaging over the roots of unity of the index and applying the disk Schwarz bound at zero in the resulting power variable.
The earlier [selection of C904 v282](Yin_C_G0904_v282.md#decision-minimum-over-number-fields) records the separate verification of the logarithmic series in its input despite the historical digest difference.

With \(A=e^{-J}, B=t e^{-J}\), this gives
\[
        e^{-2J}|c|\le A(1-B^2)+B(1-A^2)
                        =(A+B)(1-AB)\le 1-(AB)^2 ,
\]
where the last inequality uses \((1-A)(1-B)\ge0\).
Multiply by \(e^{2J}\) and use (9) and the increasing dependence of the two resulting bounds on \(J\).
This gives (2).

<a id="mean"></a>
## Mean cost and a common ceiling

By the [product formula](Yin_C_G1036_v7.md#places), for \(y\in K^\times\),
\(\mathbb E_\sigma\log|\sigma y|\ge-h_f(y)\).
Put \(u_\sigma=\log|\sigma a|\).
At every embedding (2) gives
\[
      \log|\sigma c|\le2L_\sigma+
                            \log(1-\exp(2u_\sigma-4L_\sigma)).
\]
The logarithm has positive argument since \(c\ne0\).
The function \(x\mapsto\log(1-e^x)\) is concave and decreasing for \(x<0\).
Average and use \(\mathbb E u_\sigma\ge-h_f(a)\) to obtain (3).
If \(a\) is integral then \(g_l\) is integral.
Adding an integral number preserves the negative part of the order at each finite prime, so \(h_f(c)=h_f(a_l)\).
At integral \(a,a_l\) we get \(1\le e^{2\bar L}-e^{-2\bar L}\), as asserted.

For (4) keep the first bound of (2) with a single \(H\).
Set \(D_0=e^{2H}\in(1,3]\) and define
\[
      f(u)=\log(1+e^u)+\log(e^H-e^{u-H}),\qquad u\le H .
\]
Then \(\log|\sigma c|\le f(u_\sigma)\).
We claim \(f(u)\le f(0)+f'(0)u\) throughout this range.
Writing \(t=e^u\) gives
\[
        f'(u)=\frac{t}{1+t}-\frac{t}{D_0-t},
       \qquad f''(u)=\frac{t}{(1+t)^2}-\frac{D_0t}{(D_0-t)^2}.
\]
For \(t\le(D_0-1)/2\) the first derivative is nonnegative.
For \(t\ge(D_0-1)/2\) the second derivative is strictly negative since \(D_0-t\le1+t\) and \(D_0>1\).
As \((D_0-1)/2\le1\), this gives \(f'(u)\ge f'(0)\) below zero and \(f'(u)\le f'(0)\) above zero, proving the claim.
Also \(f'(0)\le0\).
For integral \(a\) use the nonnegative mean of the \(u_\sigma\).
Thus
\[
                 -h_f(a_l)\le\mathbb E\log|\sigma c|
                         \le f(0)=\log(4\sinh H).
\]
This proves (4).
For \(a_l\) also integral, inversion of \(\sinh\) at \(1/4\) gives (5) when the maximum cost is at most \(\tfrac12\log3\).
A zero maximum is already impossible by (3), and a larger maximum gives (5) directly.

<a id="strict"></a>
## Strictness for an integer polynomial

The positive weights give \(\mathcal A(V)=0\), and all added roots of unity have log radius zero.
Thus \(L_\sigma\le m(P)\) for every embedding by the [root formula](Yin_C_G1036_v9.md#statement).
This proves (6).

To see strictness when \(H=m(P)\in(0,\tfrac12\log3]\), \(P\) has at least one root of modulus greater than one.
After removing any monomial at zero its nonzero constant coefficient is a rational integer of modulus at most \(e^H\le\sqrt3<2\), so has modulus one.
At any embedding with \(M=H\), the list must include at least one expanding root.
If \(J<H\) at any embedding, the first inequality of (2) at the common ceiling is strict there, so the averaged bound (4) is strict.
We can thus suppose \(J=M=H\) at every embedding.

First consider an embedding where the list has a node of modulus less than one.
At \(Y\ne1\), equality in the exterior power estimate at \(M>0\) would require the span of the expanding eigenvectors, including generalized eigenvectors, to give the full product of singular values greater than one.
Here is the subspace argument allowing singular values equal to one.
Write \(U=I-E+YE\), a unitary matrix, and \(A=XU\).
Let \(W\) be the invariant subspace for the eigenvalues of \(A\) of modulus greater than one, of dimension \(j\).
In an orthonormal basis of \(W\) the volume ratio of \(A\) on \(W\) is \(|\det(A|_W)|\).
The squared ratio equals the weighted mean of the products of \(j\) squared diagonal moduli of \(X\), with weights the squared moduli of the coordinate minors of an orthonormal frame for \(UW\).
This follows from [Cauchy–Binet](../audits/literature/Kni14/readme.md#edition), with the sum of weights one by orthonormality.
If the ratio is \(e^M\), every nonzero minor must use all expanding coordinates and none of modulus less than one.
This says \(UW\) contains all expanding coordinate vectors and is contained in the span of the expanding and neutral coordinates.
Indeed a missing required vector would make projection off its coordinate injective, producing a nonzero minor without it.
Any nonzero row can also be extended to a row basis.
Since \(X\) is invertible, \(W=XUW\) has the same inclusions.

These two inclusions are incompatible with the phase change.
For an expanding coordinate \(i\), \(e_i\in W\) and \(Ue_i=e_i+(Y-1)u\overline{u_i}\) has every other coordinate nonzero, including the forbidden one.
Here \(v=u\) and all its entries are nonzero.

It follows that at this embedding the bound \(M\) in (9) is strict, by integration over all \(Y\ne1\).

It remains to consider the case where every node at every embedding has modulus at least one.
For any one of the lists and almost every \(|z|=1\),
\[
         \Re B(z)=\sum_i p_i\Re\frac1{1-x_i z}<\frac12 ,
\]
because \(\Re(1/(1-y))-1/2=(1-|y|^2)/(2|1-y|^2)\) and at least one modulus is greater than one.
Consequently \(|Q|<|Q-D|=|R|\) there.
For the disk function obtained from \(Q\) in the coefficient proof, the squared coefficient norm is strictly below one.
Indeed the function has modulus at most one, and its radial modulus tends to \(|Q|/\max(|Q|,|R|)\) on the circle.
The boundary log maximum is continuous since \(Q,R\) have no common zero.
Its Poisson means tend uniformly to itself, by unit mass and the uniform decay of the kernel off every neighborhood of its center.
Integrating the squared radial modulus and letting the radius tend to one gives the assertion by orthogonality and bounded convergence.
Use the [bounded convergence statement in Tao11](../audits/literature/Tao11/Yin_U001.md#bounded-convergence).

The disk coefficient bound on this function at index \(l-N\) must then be strict.
The modulus of its constant coefficient is \(e^{-H}<1\).
Equality would make the rotation average in the power variable a disk automorphism with squared coefficient sum one by [C904 v282, (6)](Yin_C_G0904_v282.md#slice).
That sum uses a subset of the original coefficients.
This proves strictness in (2) at the first inequality involving \(c\), and hence in (4), finishing the proof.

<a id="limits"></a>
## Application and remaining condition

If the distinct nonzero roots of \(P\) have pairwise nontorsion quotients and at least one of them is nontorsion, using one nontorsion node and any other distinct node from the permitted set already guarantees a departure.
Indeed the full set in the exceptional case has only torsion quotients.
For any integral prefix through an index \(K\ge N\) on such a list with positive weights at every embedding and \(m(P)\) below the threshold in (6), the whole prefix is forced to agree with \(g_j\).
Otherwise it includes the prohibited first departure.
In particular there is no assumption of positivity or realness on the nodes themselves.

For example, under the simultaneous realization hypothesis in (6), if \(a_1=1\) and the power sums first differ from one at \(l\), then \(a_l\) cannot be an algebraic integer below the threshold.
This uses a realization of the indicated moments at every embedding of the observation field, which is automatic for a single list when \(a_l\) is rational.
In the complex weight version, (5) instead charges the variation \(\mathcal A(V)\) in addition to the expansion.
Even one prescribed first discrepancy can be expensive in this sense.
The comparison proves no supply of weights realizing the two arithmetic observations for a general polynomial.

## Assessment history

### Decision first-term-and-first-departure

| Field | Value |
| --- | --- |
| date | 2027-01-01T21:50 |
| status | proved |
| reason | I accept (1) through (6), the strictness assertion and the applications with the simultaneous realization hypothesis after R3470 and R3471. The determinant with a nonorthogonal projection charges exactly the indicated angular average in the singular value estimate. Subtracting the forced series locates the first differing coefficient. The tangent at log modulus zero gives the stronger bound under a common ceiling. A mixed spectrum prevents equality in the volume step, and the remaining case prevents equality in the disk estimate. The two reviews cover the body of SHA-256 `2499BC2D7EE3DF344C7119F5B097059FE9FE378ACFD35225DD11CD2CD8EDB0F6`. Before adoption I pointed to the specific sublevel estimate in C904 v276 and explicitly carried the all-embedding hypothesis into the final example. R3470 gives a failure of a single-embedding reading. The corrected body has SHA-256 `4D7C7394FBE0E6408729AACFC987522A84FA91F5C6B75CA6B3783FE91FADEDF5`. The argument does not provide integral observations for arbitrary inputs. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C1039 v8](#statement) | The finite height at the first discrepancy from the geometric series, the two arithmetic thresholds, complex weight cost and strict common bound on an integer polynomial. |
| argument | [First discrepancy](#series) | Exact indices and exceptional sequence. |
| argument | [Projection](#phase) | Determinant and angular average. |
| argument | [Disk comparison](#coefficients) | Two bounded analytic functions. |
| argument | [Height](#mean) | Average and common ceilings. |
| argument | [Equality](#strict) | Invariant subspace and disk obstructions. |
| argument | [Scope](#limits) | Integral prefixes under simultaneous realization. |
| dependency | [C1036 v9](Yin_C_G1036_v9.md#statement) | One-variable convention. |
| dependency | [C934 v9](Yin_C_G0934_v9.md#plane) | Exterior powers and singular values. |
| dependency | [C904 v288](Yin_C_G0904_v288.md#phase) | Phase determinant and derivative. |
| dependency | [C904 v276](Yin_C_G0904_v276.md#sublevel) | Integrability by the sublevel estimate. |
| dependency | [Tao11](../audits/literature/Tao11/Yin_U001.md#fubini) | Two orders of integration. |
| dependency | [C904 v282](Yin_C_G0904_v282.md#slice) | Disk normalization and comparison at the first differing coefficient. |
| dependency | [C1036 v7](Yin_C_G1036_v7.md#places) | Finite norms and embeddings. |
| dependency | [Kni14](../audits/literature/Kni14/readme.md#edition) | Expansion over minors. |
| dependency | [Tao11](../audits/literature/Tao11/Yin_U001.md#bounded-convergence) | Bounded radial limits. |
| support | [C904 v288](Yin_C_G0904_v288.md#unrestricted) | Full coefficient comparison. |
| support | [C904 v282](Yin_C_G0904_v282.md#decision-minimum-over-number-fields) | Recorded review scope for the disk calculation. |
| support | [ABS17](../audits/literature/ABS17/readme.md#edition) | Attribution of the disk coefficient estimate. |
| review | [R3470](../audits/reviews/Yin_R_G3470_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |
| review | [R3471](../audits/reviews/Yin_R_G3471_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |

## Current assessment

[Selected decision](#decision-first-term-and-first-departure)
