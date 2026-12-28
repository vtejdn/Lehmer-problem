---
author: Yin
---

# The size of a Krylov subspace supporting an integral change of a Salem polynomial

<a id="statement"></a>
## A lower bound independent of the metric and all denominators

On 28 December 2026 UTC a research delegate for Sheng Yin tested in working draft D55 [the determinant in C957 v1](Yin_C_G0957_v1.md#test) under [S39](../strategies/Yin_S_G0039.md#allocation) and [Yin's continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns).
The [nonintegral compression in C957](Yin_C_G0957_v1.md#example) shows that the skew term can cancel denominators.
The following obstruction concerns the resulting polynomial itself.

Let \(P(z)=z^mS(z+z^{-1})\) be the minimal polynomial of a Salem number \(\lambda=e^\mu\), with exceptional trace \(t_*=\lambda+\lambda^{-1}\) and all other traces in \((-2,2)\).
Let \(H\) be any self-adjoint operator on a real Euclidean space with characteristic polynomial \(S\).
Suppose \(T\ne I\) is orthogonal and for some cyclic vector \(v\) and integer \(1\le l\le m\),
\[
             \operatorname{im}(I-T)\subseteq
             \operatorname{span}(v,Hv,\ldots,H^{l-1}v).
\]
There is an absolute \(c>0\) such that
\[
  \det\big(z^2I-z(I+T)H/2+T\big)\in\mathbb Z[z]
     \quad\Longrightarrow\quad
             \mu+l\sqrt{\frac{\log(2m)}m}\ \ge c .                    \tag{1}
\]
This covers arbitrary real choices of the isometry, including both a minus-one eigenspace and a skew-adjoint term of unrestricted rank within the indicated subspace.
No sign condition at one or record hypothesis is needed.
In particular, on a shrinking Salem sequence even an entirely cyclotomic output is impossible at \(l=o(\sqrt{m/\log m})\).

The argument uses the norm of the output trace polynomial on the input orbit.
A rank-one cut separates the two altered determinants from the unchanged part.
Their cross difference has bounded Mahler measure even when the head has an exterior eigenvalue.
Deleting at most two nodes per zero of a leading principal minor removes the dependence on the initial spectral weights.
For the remaining nodes the norm gives an upper bound on discriminant loss while a prime gives a lower bound.

<a id="cut"></a>
## Evaluation on the original orbit

It suffices to take \(\lambda\le2\) and \(l\le m/4\).
Normalize \(v\) and use the [Jacobi basis and cut of C904 v154](Yin_C_G0904_v154.md#cut) for its spectral probabilities \(p_i>0\) at all the roots \(t_i\) of \(S\).
Indeed the orthonormalization and the cut identity there use only the positive spectral measure.
Write \(b_j>0\) for the off-diagonal entries between positions \(j,j+1\), \(P_j\) for the monic leading principal polynomial of order \(j\), and \(Q_j\) for the tail polynomial after the first \(j\) positions.
In particular \(P_0=1\), and
\[
    S=P_lQ_l-b_l^2 P_{l-1}Q_{l+1},\qquad h=\prod_{j<l}b_j^2
       =\sum_i p_i P_{l-1}(t_i)^2 .
\]
Here and below off-diagonal indices start at one.
The three-term recurrence gives \(P_j(H)v=b_1\cdots b_j e_{j+1}\) for \(0\le j<m\).
The entry in row one and column \(j+1\) of \((xI-H)^{-1}\) is \(b_1\cdots b_jQ_{j+1}(x)/S(x)\) by cofactor expansion.
Taking residues using the same recurrence gives
\[
 \frac{Q_l(t_i)}{S'(t_i)}=\frac{p_i P_{l-1}(t_i)}h,\qquad
 \frac{b_l^2 Q_{l+1}(t_i)}{S'(t_i)}=\frac{p_i P_l(t_i)}h .
\]

Let \(J\) be the leading block of size \(l\) and \(e\) its final coordinate vector.
Orthogonality makes \(T\) the identity on the tail.
Remove its minus-one eigenspace of dimension \(r\) inside the head and write \(J_1\) for the compression of \(J\) to the remaining head of dimension \(k=l-r\), \(u\) for the projection of \(e\) there and \(T_1\) for the restricted isometry.
For \(x=z+z^{-1}\), \(y=z-z^{-1}\), put
\[
 C=(I-T_1)(I+T_1)^{-1},\quad \Delta=\det(I+C),\quad
 M=xI-J_1+yC,\quad F=\frac{\det M}{\Delta},\quad
 G=\frac{u^{\mathsf T}\operatorname{adj}(M)u}{\Delta}.
\]
For \(k=0\) use \(F=1,G=0\).
Both are polynomials in \(x\) by transposition and \(y^2=x^2-4\), of degrees \(k\) and at most \(k-1\), respectively.
The leading coefficient of \(F\) is one since \(y/x\to1\) as \(z\to\infty\).
The [compression identity](Yin_C_G0957_v1.md#test) and expansion at the single cut give the output
\[
 (z^2-1)^r z^{m-r} K(x),\qquad K=FQ_l-b_l^2GQ_{l+1}.
\]
Indeed the coupling after compression is \(b_lu\) times the first tail coordinate functional.
The algebra of the identity works over the reals.
The monic \(K\) has integer coefficients under the hypothesis of (1), by monic division and successive removal of the highest powers of \(x\) in the reciprocal lift.
It is coprime to \(S\) by irreducibility when \(r>0\).
When \(r=0\), \(K(2)=S(2)/\Delta\ne S(2)\) because \(T\ne I\) and \(S(2)\ne0\), giving the same conclusion.
Consequently
\[
  1\le\prod_i |K(t_i)|,\qquad
  \frac{K(t_i)}{S'(t_i)}=\frac{p_i}{h} B(t_i),\qquad
  B=F P_{l-1}-G P_l .                                                 \tag{2}
\]
In particular \(B\ne0\) and \(\deg B\le 2l-1\).

<a id="cross"></a>
## Mahler measure of the cross difference

Write \(\mathcal L B=z^{\deg B}B(z+z^{-1})\) and use multiplicative Mahler measure.
We claim that
\[
                            M_{\rm Mahler}(\mathcal L B)\le7e^{2\mu}.    \tag{3}
\]
To see this, consider first the altered head and write
\[
 U=\operatorname{diag}(T_1,I)
       \frac12\begin{pmatrix}J_1&J_1^2-4I\\ I&J_1\end{pmatrix},
 \qquad D=(I+T_1)/2,\qquad
 L=z^2I-z(I+T_1)J_1/2+T_1.
\]
Let \(R\) be the upper left block of \((zI-U)^{-1}\).
Block elimination gives \(R=(zI-J_1/2)L^{-1}\), \(\det(zI-U)=z^k F(x)\) and \(M^{-1}=zL^{-1}D\).
Thus
\[
  2z RD=(2zI-J_1)M^{-1}=I+y(I-C)M^{-1}.
\]
Using \(D^{\mathsf T}=(I-C)^{-1}\) and \(u^{\mathsf T}D^{\mathsf T}u=\|Du\|^2\) gives
\[
                  y G/F=(Du)^{\mathsf T}(2zR-I)Du .
\]
For the unaltered head use \(J,I,e\) instead of \(J_1,T_1,u\), obtaining the analogous expression for \(y P_{l-1}/P_l\).

Let \(A\) be the direct sum of the unaltered and altered operators in that order.
In their first coordinate spaces put \(a=(e,Du)\), \(b=(e,-Du)\), with zero components in the second coordinate spaces.
Then \(d_0=b^{\mathsf T}a=1-\|Du\|^2\in[0,1]\), and subtracting the two identities gives
\[
 q_1(z)=yz^{l+k}B(x)
   =\det(zI-A)\, b^{\mathsf T}\big(2z(zI-A)^{-1}-I\big)a.
\]
An empty altered summand contributes zero to the resolvent expression.
For \(|w|=1/2\), the rank-one determinant formula now yields
\[
 \det(zI-A)+wq_1(z)
   =(1+wd_0)\det\left(zI-A\left(I-\frac{2w}{1+wd_0}ab^{\mathsf T}\right)\right).
\]

For each multiplication matrix before applying the isometry, use the original Euclidean metric on the first coordinate space.
Scale the second coordinate at a head eigenvalue \(t\) by \(\sqrt{|t^2-4|}\).
The corresponding two-dimensional matrix becomes normal with singular values the moduli of the two reciprocal roots above \(t\).
At \(t=2\) take a positive scale tending to zero, so the scaled matrix tends to the identity.
Each of \(J,J_1\) has all eigenvalues above \(-2\) and at most one above two, bounded by \(t_*\), by compression of \(H\).
The orthogonal factor on the first space preserves these singular values.
Thus the product of the singular values above one for \(A\) is at most \(e^{2\mu}\) in the limit.
For the rank-one change of the identity the same product is at most \(1+2|w|\|a\|\|b\|/|1+wd_0|\) by the triangle inequality.
Indeed two strictly expanding right singular directions would span a plane meeting the fixed hyperplane nontrivially.
These products are submultiplicative and dominate the Mahler measure of a characteristic polynomial by [exterior powers](Yin_C_G0926_v1.md#statement), using the products of eigenvalues in a triangular basis.
The scales in the second spaces do not affect \(a,b\).
Since \(\|a\|,\|b\|\le\sqrt2\), the displayed polynomial has measure at most \((3/2+2)e^{2\mu}\).

Averaging its logarithmic modulus on the \(w\)-circle gives \(\log\max(|\det(zI-A)|,|q_1(z)|/2)\).
The two circle integrations may be interchanged since the logarithm is bounded above and its \(z\)-mean is bounded below by the logarithm of the leading coefficient modulus, at least \(-\log 2\).
This gives measure at most \(7e^{2\mu}\) for \(q_1\).
The extra factors compared with \(\mathcal L B\) are a power of \(z\) and \(z^2-1\), proving (3).

<a id="energy"></a>
## A bound using just the remaining roots

Delete \(t_*\) and \(2(l-1)\) arbitrary compact traces for now.
Write \(I_0\) for the remaining set of \(n=m-2l+1\) traces, \(S_0\) for its monic polynomial and \(\Pi=\mathcal L S_0\) of degree \(N=2n\).
Put
\[
  D_0=\frac{N}{|\operatorname{disc}\Pi|^{1/N}},\qquad
  W=\sqrt{m\log(2m)(1+\log D_0)}+l\log(2m).
\]
Here \(D_0\ge1\) by the Vandermonde row bound.
The following estimates use the [logarithmic energy calculation of C904 v217](Yin_C_G0904_v217.md#potential) with the actual discriminant of the remaining list.
For \(s=e^{-1/N}\) and \(\zeta,\xi\) running over the roots of \(\Pi\),
\[
 \sum_{j\ge1}\frac{s^j}{j}\left|\sum_\zeta\zeta^j\right|^2
  =-\sum_{\zeta,\xi}\log|1-s\zeta\bar\xi|
  \le N\log\frac1{1-s}-\log|\operatorname{disc}\Pi|
                      -\tfrac12 N(N-1)\log s
  =O(N(1+\log D_0)).
\]
The bound uses \(|1-s\zeta\bar\xi|\ge\sqrt s|\zeta-\xi|\) off the diagonal.
Cauchy–Schwarz in the logarithmic series yields \(|\log|\Pi(z)||=O(W)\) for \(|z|\le s\), since \(\sum_{j\ge1}s^j/j=O(\log(2m))\).
On \(|z|=1\) any product of distances to roots of \(\Pi\) omitting at most \(2l+2\) roots is bounded by \(\exp(O(W))\).
Indeed compare at \(sz\) using \(|z-\zeta|\le s^{-1/2}|sz-\zeta|\), then divide out the omitted factors, each of modulus at least \(1-s\).
In particular \(\|\Pi\|_\infty\le\exp(O(W))\) on the circle.
At an arbitrary complex point \(z\), the same upper bounds acquire at most the factor \(\max(1,|z|)^N\) by the maximum principle applied inside the disk and to the reversed polynomial.

For \(a_0\in[-2,2]\) and \(\epsilon=4/m\), we also have
\[
     \big|\log |S_0(a_0+i\eta)|\big|=O(W)
          \qquad(\eta=\epsilon,2\epsilon).                              \tag{4}
\]
Write \(a_0+i\eta=z+z^{-1}\), \(z=e^{-v_0+i\phi}\), \(v_0>0\).
Then \(\eta=2\sinh v_0|\sin\phi|\) and \(|\sin\phi|\ge\tanh v_0\) since \(|a_0|\le2\).
Thus \(1/N\le\operatorname{arsinh}(2/m)\le v_0=O(1/\sqrt m)\).
Now \(S_0(a_0+i\eta)=z^{-n}\Pi(z)\), proving (4).

<a id="prime"></a>
## The finite-prime inequality after deletion

For each fixed prime \(p\),
\[
             \log D_0\ \ge\ \log(p/2)-O_p(\mu+lW/m).                   \tag{5}
\]
Use the [finite-prime Vandermonde argument of C219 v1](Yin_C_G0219_v1.md#finite-prime-discriminant-gap) first on all the roots \(\alpha\) of \(P\).
Powering preserves the degree since a collision would transport by transitivity to one involving the unique largest modulus.
The powered and original lists are disjoint by the same argument applied to the largest powered root.
For the full list we therefore have
\[
  \prod_{\alpha,\beta}|\alpha^p-\beta|\ge p^{2m},\qquad
  \prod_{\{\alpha,\beta\}}\left|\frac{\alpha^p-\beta^p}{\alpha-\beta}\right|\ge1,
\]
where the second product uses distinct unordered pairs.
The first bound uses the Frobenius congruence and the second uses a nonzero symmetric integral polynomial in the roots.

Restrict both products to the roots of \(\Pi\).
Each lower bound still holds with a factor \(\exp(-O_p(lW+m\mu))\).
Indeed, for each removed root \(\alpha\), its interactions with retained roots in the first product have moduli
\[
             |\Pi(\alpha^p)|,\qquad
             \prod_{\omega^p=1}|\Pi(\omega\alpha^{1/p})|.
\]
In the second product their modulus is \(\prod_{\omega^p=1,\ \omega\ne1}|\Pi(\omega\alpha)|\).
Each is at most \(\exp(O_p(W+m\log^+|\alpha|))\) by the circle estimate.
Among all removed roots only \(\lambda\) contributes positive logarithmic modulus.
Interactions entirely among the removed roots cost \(\exp(O_p(l^2))\), since each difference and divided difference is bounded in modulus in terms of \(p\).
This proves the stated loss without any lower bound on root separation.

Apply the Vandermonde row bound to the retained list and its \(p\)-th powers together, all of modulus one.
The absolute determinant is \(|\operatorname{disc}\Pi|\) times the two restricted products, so
\[
            |\operatorname{disc}\Pi|\,p^{2m}
                  \exp(-O_p(lW+m\mu)) \le (2N)^N .
\]
This gives (5) since \(m\le N\le 2m\).

<a id="norm"></a>
## Choosing the deleted nodes and estimating the norm

List the \(l-1\) real zeros of \(P_{l-1}\), which lie in \((-2,t_*]\).
For each zero \(a\), take \(a_0=\min(a,2)\) and remove two nearest still available compact nodes to \(a_0\), breaking ties arbitrarily.
Each removed node \(b_0\) in this pair satisfies
\[
  |t-b_0|\le2|t-a_0|,\quad
  \frac{|t-b_0|}{|t-a|}\le
  \frac{|t-b_0-2i\epsilon|}{|t-a_0-i\epsilon|}
       \qquad(t\in I_0).
\]
No retained \(t\) is a zero of \(P_{l-1}\).
The second inequality follows by squaring and using \(|t-a|\ge|t-a_0|\).
Taking products in \(t\) and using (4) costs \(\exp(O(W))\) for each removed node.
The additional factor from \(t_*\) is \(|S_0(t_*)|=\lambda^{-n}|\Pi(\lambda)|\le\exp(O(W+m\mu))\).
Therefore
\[
 \prod_{t\in I_0}\frac{|S'(t)|}{|P_{l-1}(t)|^2}
       \le |\operatorname{disc} S_0|\exp(O(lW+m\mu)).                 \tag{6}
\]
The [trace discriminant identity](Yin_C_G0904_v138.md#discriminant) gives
\[
 |\operatorname{disc} S_0|^2\,|S_0(2)S_0(-2)|=|\operatorname{disc}\Pi|.
\]
Since \(|S(2)S(-2)|\ge1\) and the removed factors \(|t_i^2-4|\) are bounded,
\[
                 |\operatorname{disc} S_0|
                    \le (2n/D_0)^n\exp(O(l)).
\]

On the retained set (3) and the circle bound give
\[
 \prod_{t\in I_0}|B(t)|^2
   =|\operatorname{Res}(\Pi,\mathcal L B)|
   \le \|\Pi\|_\infty^{2\deg B}M_{\rm Mahler}(\mathcal L B)^{2n}
   \le 7^{2n}\exp(O(lW+m\mu)).
\]
Indeed the resultant may be evaluated at the roots of \(\mathcal L B\), including its leading coefficient to power \(2n\).
The arithmetic-geometric mean gives
\[
                \prod_{i:\,t_i\in I_0}
                \frac{p_i P_{l-1}(t_i)^2}{h}\le n^{-n}.
\]
Using these inequalities in (2) and (6) yields
\[
                 \prod_{t\in I_0}|K(t)|
                    \le (14/D_0)^n \exp(O(lW+m\mu)).                  \tag{7}
\]

The product of \(|K|\) on the deleted nodes is at most \(\exp(O(lW+m\mu))\).
To check this, \(|F|,|G|\le\exp(O(l))\) throughout \([-2,t_*]\).
Indeed left multiplication by \(D=(I+C)^{-1}\) turns \(M\) into \(D(xI-J_1)+y(I-D)\) of bounded norm and absorbs the normalization by \(\Delta\).
For \(G\) use the coefficient of \(\rho\) after adding \(\rho uu^{\mathsf T}\) to \(M\) and the same bound at \(|\rho|=1\).
Also \(b_l\le\|H\|\le5/2\).
By [Cauchy–Binet for a compression](Yin_C_G0904_v122.md#signatures), \(Q_j\), \(j=l,l+1\), is a convex combination of monic products omitting \(j\) original traces.
Each product on \([-2,2]\) is bounded by \(\exp(O(W))\), since its factors from \(I_0\) omit at most \(2l+2\) lifted roots and there are only \(O(l)\) other factors of bounded modulus.
At \(t_*\) the same estimate costs an additional \(\exp(O(m\mu))\) by evaluating the lifted product at \(\lambda\).
The formula for \(K\) now proves the deletion bound.

Combining this with (7) and the nonzero integer norm in (2) gives
\[
                    \log D_0\le \log 14+O(\mu+lW/m).                  \tag{8}
\]
If (1) failed, a sequence would have \(\mu\to0\) and \(a_m=l\sqrt{\log(2m)/m}\to0\).
Then \(lW/m=a_m\sqrt{1+\log D_0}+a_m^2\), so (8) first bounds \(\log D_0\) and then gives \(D_0\le14+o(1)\).
Equation (5) at \(p=31\) contradicts this, proving (1).

<a id="scope"></a>
## What an integral construction would still need

The bound applies to the whole space moved by \(T\), namely the sum of its minus-one eigenspace and the range of its skew operator.
It includes rotations between arbitrary low-degree polynomials of one cyclic vector, with arbitrary spectral weights.
For example a reflection has a single moved direction and that direction is cyclic when rational in the irreducible trace model.
A general pair of rational directions need not admit a short common Krylov representation.
For example, identify \(H\) with multiplication by \(\tau\) in \(\mathbb Q[\tau]=\mathbb Q[X]/(S)\) and take \(1,\tau^q\) with \(q=\lfloor m/2\rfloor\).
If both lay in a common Krylov space with \(l\le q\), there would be real polynomials \(f,g\) of degrees below \(l\) with \(f(H)v=1\) and \(g(H)v=\tau^q\).
Then \(X^q f-g\) would annihilate the cyclic vector, impossible for a nonzero polynomial of degree less than \(m\).
Thus (1) alone need not control a pair of arbitrary directions.
There is an independent restriction at bounded rank on a shrinking sequence.
For the present integral output, coprimality from (2) also gives coprimality with \(P\) after taking the reciprocal lift and appending the factors \(z^2-1\).
The [bounded rank comparison](Yin_C_G0957_v2.md#rank) makes the quotient of the reversed characteristic polynomials a finite signed product of binomials at sufficiently small measure and fixed rank.
This is impossible for a coprime output and the nontorsion input \(P\).
Here one uses the positive normal metric from [the matrix representation](Yin_C_G0957_v1.md#strict) and the orthogonal action on the first summand, with no rationality requirement.
The Krylov estimate also excludes changes of unbounded rank within the stated range.
A construction for shrinking inputs must escape (1) for every cyclic vector while still realizing all coefficients and the [negative endpoint test](Yin_C_G0957_v1.md#test).
No smaller polynomial is prescribed or produced here.

## Assessment history

### Decision krylov-change

| Field | Value |
| --- | --- |
| date | 2026-12-28T07:01 |
| status | proved |
| reason | I accept (1) including outputs of measure zero after checking the deletion cost and the independent review. The construction in the last paragraph seeks smaller positive logarithmic measure. Its endpoint condition is necessary only for positivity. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Bound](#statement) | All orthogonal changes supported on one indicated cyclic span for a Salem input. |
| argument | [Cut](#cut) | Determinant expansion and common tail. |
| argument | [Cross product](#cross) | Estimate for the two changed determinants. |
| argument | [Energy](#energy) | Archimedean estimate on a sublist of the roots. |
| argument | [Prime](#prime) | Cost of deleting a small number of original nodes. |
| argument | [Norm](#norm) | Choice of the sublist, nonvanishing and the resulting lower bound. |
| argument | [Scope](#scope) | Comparison with bounded rank and the necessary test for positive measure. |
| dependency | [C957 v1](Yin_C_G0957_v1.md#test) | Determinant, reciprocal lift and positivity. |
| dependency | [C957 v1](Yin_C_G0957_v1.md#example) | Cancellation by a skew term. |
| dependency | [C957 v1](Yin_C_G0957_v1.md#strict) | Positive metric for the full input. |
| dependency | [C957 v2](Yin_C_G0957_v2.md#rank) | Fixed rank comparison without a common lattice. |
| dependency | [C904 v154](Yin_C_G0904_v154.md#cut) | Jacobi basis and the single cut. |
| dependency | [C926 v1](Yin_C_G0926_v1.md#statement) | Singular products and exterior norms. |
| dependency | [C904 v217](Yin_C_G0904_v217.md#potential) | Radial energy and omitted factors. |
| dependency | [C219 v1](Yin_C_G0219_v1.md#finite-prime-discriminant-gap) | Finite determinant before deletions. |
| dependency | [C904 v138](Yin_C_G0904_v138.md#discriminant) | Trace discriminant formula. |
| dependency | [C904 v122](Yin_C_G0904_v122.md#signatures) | Convex weights for a compression. |
| review | [R2446](../audits/reviews/Yin_R_G2446_v1.md#finding) | Isolated independent review of the full bound and the scope of the final comparison. |

## Current assessment

[Selected decision](#decision-krylov-change)
