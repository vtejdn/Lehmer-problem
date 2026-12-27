---
author: Yin
---

# Individual factors and total Mahler measure in the affine group of a prime field

<a id="statement"></a>
## The affine blocks and their positive factors

We consider the small positive measure alternative in [Yin's Lehmer problem](../tasks/Yin_T_G0001_v1.md#contract) and the [joint contract](../tasks/Yin_T_G0002_v1.md#contract).
For a nonzero polynomial \(U=a\prod_i(T-\alpha_i)\) write
\[
 m(U)=\log |a|+\sum_i\log\max(1,|\alpha_i|).
\]
We use natural logarithms, count roots with multiplicity and use the [circle integral and measure-one characterization](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization).
Call a polynomial positive here if its logarithmic measure is positive.
For monic \(U\in\mathbb Z[T]\) let \(r_+(U)\) count its positive monic irreducible factors with multiplicity, as in the [positive factor criterion](../ledger/Yin_L_G0450_v1.md#positive-factor-counterexample-bridge).

Let \(p\) be an odd prime and \(N=p-1\).
For arbitrary integers \(c_0,\ldots,c_{N-1}\) put
\[
 Q(T)=T^N-1-p\sum_{j=0}^{N-1}c_jT^{N-1-j}.                         \tag{1}
\]
These are exactly the monic integral polynomials of degree \(N\) congruent to \(T^N-1\) modulo \(p\).
An [explicit element](#affine) of the integral group ring of \(\operatorname{AGL}_1(\mathbb F_p)\) has characteristic polynomial
\[
                         F_A(T)=(T^N-1)Q(T)^N                         \tag{2}
\]
in the left regular representation, with \(Q\) coming from an irreducible complex representation of dimension \(N\).

Every monic minimal polynomial of a nontorsion algebraic unit [divides such a block](#universality) for infinitely many \(p\).
The infimum of \(m(f)\) over the positive irreducible factors of all the blocks equals the unrestricted positive infimum.
For each particular block, every such factor \(f\) of degree \(d\) satisfies
\[
                         m(f)\ge \frac dN\log(p/2).                    \tag{3}
\]
In the [dense reciprocal family](#dense) with \(h=6^k\), \(k\ge25\), and \(B=\lfloor\sqrt{k}\rfloor!\), every positive factor has \(d\ge h/12\) and
\[
                         m(f)\ge \frac1{12}\log(pB/2).                \tag{4}
\]
The number of distinct roots of each of these factors modulo any fixed prime tends to infinity uniformly in the choice of the factor.

For the [whole block](#block), either \(Q=T^N-1\) or
\[
                         m(Q)\ge (1/4-o(1))\log p                      \tag{5}
\]
as \(p\) tends to infinity, uniformly in the coefficients.
For positive blocks with \(\max_j |c_j|\le p^L\) for some fixed \(L\ge0\), the [average measure of the positive factors](#counts) tends to zero exactly when \(r_+(Q)/\log p\) tends to infinity.
The repetitions in (2) leave this average unchanged.

<a id="origin"></a>
## Origin of the question

On 2026-12-27 the strategy delegate working for Sheng Yin proposed the affine action and the dense family to test whether a repeated spectrum could give many positive factors at small total cost.
The main agent proposed using complete splitting to realize every minimal polynomial of a nontorsion algebraic unit and requested the comparison with the cost of the whole block.
The same delegate developed the arguments below for this handoff.
The [Heisenberg example](Yin_C_G0938_v1.md#example) also gives growing multiplicity, but its [scalar congruence](Yin_C_G0938_v1.md#statement) forces a single residue at \(p\).
The [bounded residue support theorem](Yin_C_G0901_v259.md#statement) explains the interest in escaping this restriction.
These comparisons motivate the construction and supply no premise for its estimates.

<a id="affine"></a>
## An integral element with a prescribed characteristic polynomial

Choose a generator \(g\) of \(\mathbb F_p^\times\) by [cyclicity of the multiplicative group of a prime field](../audits/literature/Con26c/Yin_U001.md#con26c-u001).
In the affine group \(G\) let \(X\) act by \(t\mapsto t+1\) and \(Y\) by \(t\mapsto gt\).
They generate \(G\) and satisfy \(YXY^{-1}=X^g\), where exponents of \(X\) are read modulo \(p\).
Set
\[
 S=\sum_{i=0}^{N-1}Y^i,\qquad
 A=Y+\sum_{j=0}^{N-1}c_j(X-1)S X^{-g^j}\in\mathbb Z[G].
\]
In the complex permutation representation with basis \(e_t\), \(t\in\mathbb F_p\), let \(V\) be the subspace of vectors of coordinate sum zero.
It has basis \(v_j=e_{g^j}-e_0\) with indices modulo \(N\).
For \(w\in V\) with coordinate \(w_0\) at zero,
\[
 Sw=w_0\left(p e_0-\sum_{t\in\mathbb F_p}e_t\right),
\]
since the coordinate at zero is \(Nw_0\) and the coordinate at every \(t\ne0\) is \(\sum_{a\ne0}w_a=-w_0\).
The coordinate at zero of \(X^{-g^j}v_i\) is \(\delta_{ij}\).
Consequently
\[
 Yv_i=v_{i+1},\qquad (X-1)S X^{-g^j}v_i=p\delta_{ij}v_0.
\]
Write \(U\) for the cyclic shift on this basis and \(c\) for the functional with \(c(v_i)=c_i\).
Then \(A|_V=U+p v_0 c\).
In \(\mathbb C(T)\) we have
\[
 \det(TI-U)=T^N-1,\qquad
 (TI-U)^{-1}v_0=\frac{\sum_{j=0}^{N-1}T^{N-1-j}v_j}{T^N-1}.
\]
The first formula follows by expanding over the diagonal and the full cycle, and multiplication by \(TI-U\) proves the second.
Factoring \(TI-U\) out of \(TI-A|_V\) gives (1), since \(\det(I-wc)=1-c(w)\) by multilinearity in the columns.

Take a primitive \(p\)-th root of unity \(\zeta\).
The Fourier vectors \(\sum_t\zeta^{-ut}e_t\) for \(u\ne0\) form a basis of \(V\) by geometric summation.
Here \(X\) acts by \(\zeta^u\) and \(Y\) sends the index \(u\) to \(u/g\).
The eigenvalues of \(X\) are distinct, so each eigenprojection is a polynomial in \(X\) by interpolation.
Every nonzero invariant subspace contains one eigenline and then all of them by transitivity of \(Y\).
This proves irreducibility.

In the regular representation write \(e_{b,a}\) for the basis element of the map \(t\mapsto at+b\), with \(a\ne0\).
The vectors \(w_{u,a}=\sum_b\zeta^{-ub}e_{b,a}\) form a basis, and left multiplication gives
\[
 Xw_{u,a}=\zeta^u w_{u,a},\qquad Yw_{u,a}=w_{u/g,ga}.
\]
Each fixed nonzero value of \(ua\) gives one copy of \(V\) by matching the index \(u\).
There are \(N\) such values.
On the remaining subspace \(u=0\), the translation acts trivially and \(A\) acts by a single cycle of length \(N\).
This proves (2) in dimension \(N^2+N=|G|\).

<a id="universality"></a>
## Which individual factors can occur?

For fixed \(p\), a monic \(f\in\mathbb Z[T]\) of degree \(d\ge1\) divides some \(Q\) in (1) if and only if \(\bar f\mid T^N-1\) in \(\mathbb F_p[T]\).
Indeed reduction gives necessity.
Conversely the divisibility forces \(d\le N\), and we can lift the monic quotient to a monic \(R\in\mathbb Z[T]\) of degree \(N-d\), taking \(R=1\) if \(d=N\).
Then \(Q=fR\) satisfies (1).
The polynomial \(T^N-1\) has precisely the \(N\) nonzero elements of \(\mathbb F_p\) as simple roots.
Thus the condition is exactly that \(f\) have distinct roots all lying in the multiplicative group modulo \(p\).
Choosing the lower coefficients of \(R\) in \([-(p-1)/2,(p-1)/2]\) even gives
\[
 |c_j|\le \frac{1+((p-1)/2)\|f\|_1}{p}\le\|f\|_1,
\]
where \(\|f\|_1\) is the sum of the absolute values of its coefficients.

Now let \(f\) be the monic minimal polynomial of a nontorsion algebraic unit.
Its roots \(\alpha_1,\ldots,\alpha_d\) are distinct algebraic integers and \(f(0)=\pm1\).
We give an elementary proof that the required splitting occurs for infinitely many primes.
The established results are the [primitive element theorem, Milne, Theorem 5.1 and Remark 5.2](../audits/literature/Mil22/readme.md#simple-extension), and [Schur's prime divisor theorem and the complete splitting assertion, Wallisser, §4, Propositions 1 and 2](../audits/literature/Wal05/readme.md#splitting).
These references identify the results for attribution.
The argument below proves the instances needed here.

Let \(K=\mathbb Q(\alpha_1,\ldots,\alpha_d)\).
It has \([K:\mathbb Q]\) embeddings into \(\mathbb C\), since adjoining one root at a time gives as many extensions of each preceding embedding as the degree of the next minimal polynomial.
Indeed its transported minimal polynomial has distinct complex roots in characteristic zero and each choice of a root defines an extension by evaluation.
For distinct embeddings \(\sigma,\tau\), the polynomial
\[
                 \sum_{i=1}^d(\sigma\alpha_i-\tau\alpha_i)Z^{i-1}
\]
is nonzero since the roots generate \(K\).
Choose an integer \(b\) avoiding the finitely many zeros for all pairs.
The algebraic integer \(\theta=\sum_i b^{i-1}\alpha_i\) has distinct images under all these embeddings.
Its monic minimal polynomial \(F\in\mathbb Z[Z]\) therefore has degree at least \([K:\mathbb Q]\), and the reverse inequality follows from \(\theta\in K\).
Hence \(K=\mathbb Q(\theta)\).
Write \(\alpha_i=u_i(\theta)/D_0\) with \(u_i\in\mathbb Z[Z]\) and a common positive integer \(D_0\).
The congruence
\[
                 D_0^d f(T)\equiv\prod_i(D_0 T-u_i(Z))\pmod{F(Z)}
\]
holds coefficient by coefficient over \(\mathbb Z\), since the difference vanishes at \(\theta\) and division by the monic \(F\) preserves integer coefficients.

Infinitely many primes divide nonzero values of \(F\) at integers.
Otherwise let \(L_0\) be the product of the finitely many such primes, allowing the empty product, and choose \(a\in\mathbb Z\) with \(c=F(a)\ne0\).
Expansion shows that
\[
                 F(a+cL_0 t)/c=1+L_0 t\,W(t),\qquad W\in\mathbb Z[t].
\]
The left side is nonconstant and has absolute value greater than one at some integer \(t\).
A prime divisor of that integer value divides \(F(a+cL_0 t)\) and is coprime to \(L_0\), a contradiction.

Discard the primes at most \(d+1\) and those dividing \(D_0\operatorname{disc} F\operatorname{disc} f\).
For each remaining prime divisor of \(F(a')\ne0\), evaluation at \(Z=a'\) modulo \(p\) exhibits all roots of \(\bar f\) in \(\mathbb F_p\).
They are distinct by the discriminant of \(f\) and nonzero by its constant term.
This gives infinitely many realizations with \(N>d\), without an upper bound on the first suitable prime.

Every positive irreducible factor obtained this way is itself an integer polynomial.
Conversely, an integer polynomial of measure strictly between zero and \(\log 2\) must have leading coefficient of absolute value one.
After removing powers of \(T\) its constant coefficient has absolute value one as well, since the absolute value of the constant coefficient is at most \(\exp m\) for the remaining polynomial.
It has at least one irreducible factor of positive measure, and each such factor is, up to sign, the minimal polynomial of a nontorsion algebraic unit of no greater total measure.
Since \(0<m(T^2-T-1)=\log((1+\sqrt5)/2)<\log 2\), this interval suffices for comparing the infima.
This proves equality of the infima, even with \(\max_j |c_j|\le p^L\) for any prescribed fixed \(L>0\), by taking \(p\) sufficiently large for each \(f\).
The lifting argument gives no corresponding bound on the measure of the other factors relative to \(m(f)\).

<a id="cyclotomic"></a>
## Cyclotomic divisors and the cost of one factor

We use the [cyclotomic factorization and irreducibility](../audits/literature/Bel17/Yin_U001.md#bel17-u001).
For a prime \(\ell\), write \(e=u\ell^a\) with \(\ell\nmid u\).
The [reduction formula](Yin_C_G0904_v19.md#progression) is
\[
                 \overline{\Phi_e}=\overline{\Phi_u}^{\,\varphi(\ell^a)}
                 \quad\text{in }\mathbb F_\ell[T].
\]
For \(a\ge1\) it follows by reducing \(\Phi_u(T^{\ell^a})=\Phi_u(T^{\ell^{a-1}})\Phi_{u\ell^a}(T)\) and applying Frobenius.
The identity before reduction follows by sorting the orders of the roots of the two compositions, and \(a=0\) gives the formula directly.
The roots of \(\overline{\Phi_u}\) have exact order \(u\) because \(T^u-1\) is separable and factors over the divisors of \(u\).

The reduction of \(Q\) modulo \(p\) is squarefree with no zero root.
Thus \(Q\) itself is squarefree and has no zero root.
If \(\Phi_e\mid Q\) then \(p\nmid e\), since otherwise \(\varphi(p^a)\ge2\) would give repeated roots.
The exact order now gives \(e\mid N\).
In particular all cyclotomic factors together divide \(T^N-1\) over \(\mathbb Z\).

For a positive irreducible factor \(f\) of \(Q\), let \(\alpha\) be a root.
The [modular determinant argument](Yin_C_G0904_v2.md#modular) here takes a particularly simple form.
In \(\mathbb Z[\alpha]\) we have \(\alpha^N-1\in p\mathbb Z[\alpha]\) by (1), and \(\alpha^N\ne1\).
The norm from \(\mathbb Q(\alpha)\) of the nonzero algebraic integer \((\alpha^N-1)/p\) is a nonzero integer.
Hence
\[
 p^d\le\prod_{f(z)=0}|z^N-1|
      \le 2^d\exp(Nm(f)),
\]
which proves (3).
In particular a sequence of positive factors with measure tending to zero requires \(p\to\infty\) and \(d=o(N/\log p)\).

<a id="dense"></a>
## A dense reciprocal perturbation with two prime constraints

For an integer \(k\ge25\) put \(h=6^k\), \(D=\varphi(h)=h/3\) and \(B=\lfloor\sqrt{k}\rfloor!\).
Taking orders of the roots gives
\[
 \Phi_h(T)=\Phi_6(T^{6^{k-1}})=T^{2\cdot6^{k-1}}-T^{6^{k-1}}+1.
\]
Indeed raising a root of unity to \(6^{k-1}\) gives order six exactly when the original order is \(6^k\).
Choose any prime \(p\mid\Phi_h(6)\), which is possible since this value is greater than one.
It is coprime to six by the displayed formula.
Therefore \(6\) has order \(h\) modulo \(p\) by the [exact order calculation](#cyclotomic), so \(h\mid N\) and \(p\ge h+1\).

Choose arbitrary signs \(b_j=b_{D-j}\in\{-1,1\}\) for \(1\le j<D\) and set
\[
 H(T)=\sum_{j=1}^{D-1}b_jT^j,\qquad
 P(T)=\Phi_h(T)+pB H(T),\qquad
 Q(T)=\frac{T^N-1}{\Phi_h(T)}P(T).
\]
The polynomial \(P\) is monic reciprocal of degree \(D\) with constant coefficient one and all intermediate coefficients nonzero.
The last expression is integral, monic of degree \(N\) and congruent to \(T^N-1\) modulo \(p\), so (1) realizes it.
If \(\Phi_e\mid P\), then \(p\nmid e\) by squarefreeness modulo \(p\) and the reduction formula.
All roots of \(\bar P=\bar\Phi_h\) have order \(h\), forcing \(e=h\).
Equal degrees and monicity would give \(P=\Phi_h\), contrary to \(H\ne0\).
Thus the positive irreducible factors of \(Q\) are exactly the irreducible factors of \(P\), all of them minimal polynomials of nontorsion algebraic units.

Fix a rational prime \(\ell\).
Eventually \(\ell\mid B\), so the reduction of \(P\) modulo \(\ell\) equals that of \(\Phi_h\).
Every residual root has order \(u=h/\ell^{v_\ell(h)}\), where \(v_\ell\) denotes the exponent of \(\ell\).
This gives \(u=3^k\) at two, \(u=2^k\) at three and \(u=6^k\) at every other fixed prime.
Each monic irreducible factor \(f\mid P\) retains its positive degree after reduction and contains the full Frobenius orbit of any one of its residual roots.
The orbit length is the least \(s\ge1\) with \(u\mid\ell^s-1\), since a root \(\xi\) returns exactly when \(\xi^{\ell^s-1}=1\).
Thus there are at least \(\log(u+1)/\log\ell\) distinct residual roots of \(f\), uniformly over all factors.
This assertion is for each fixed prime and gives no uniform minimum over moving primes.

At five we have \(5\mid B\) for every \(k\ge25\).
The exact orbit length is
\[
 \operatorname{ord}_{6^k}(5)
 =\operatorname{lcm}\big(2^{k-2},2\cdot3^{k-1}\big)
 =2^{k-2}3^{k-1}=D/4=h/12.
\]
Indeed \(v_2(5^{2^a}-1)=a+2\) for \(a\ge0\), starting from \(5-1=4\) and gaining one at each squaring because \(5^{2^a}+1\equiv2\bmod4\).
An odd further power preserves the valuation by geometric summation.
Modulo three the exponent must be even, and \(v_3(5^{2\cdot3^a}-1)=a+1\) starts from \(5^2-1=24\).
Each cubing gains one since \(x^2+x+1\equiv3\bmod9\) for \(x\equiv1\bmod3\), and further powers prime to three preserve the valuation.
Thus the orders of five modulo \(2^k\) and \(3^k\) are \(2^{k-2}\) and \(2\cdot3^{k-1}\), respectively.
A power of five is congruent to one modulo \(6^k\) exactly when it is congruent to one modulo both prime powers, proving the least common multiple formula.
Since \(\bar\Phi_h\) is separable at five, \(d=\deg f\) is a positive multiple of \(D/4\).
In particular \(r_+(Q)\le4\).

For a root \(\alpha\) of \(f\), put \(J_h(T)=(T^h-1)/\Phi_h(T)\in\mathbb Z[T]\).
Then
\[
        0\ne\alpha^h-1=-pB H(\alpha)J_h(\alpha)\in pB\mathbb Z[\alpha].
\]
Taking norms as in (3) gives
\[
 (pB)^d\le 2^d\exp(hm(f)),\qquad
 m(f)\ge\frac d h\log(pB/2)\ge\frac1{12}\log(pB/2).
\]
The prime five forces large degree relative to \(h\), while the prime \(p\) gives the large divisor at exponent \(h\).
This proves (4) for all the sign choices.

<a id="block"></a>
## The total cost after removing all cyclotomic factors

Let \(Q\) be any block in (1), and write \(Q=E U\) with \(E\) the product of all monic cyclotomic factors.
By the [cyclotomic divisor calculation](#cyclotomic), \(C=(T^N-1)/E\) is a monic product of distinct cyclotomic polynomials.
Cancelling \(\bar E\) in \(\mathbb F_p[T]\) gives \(\bar U=\bar C\), and \(s=\deg U=\deg C\).
If \(s=0\) then \(Q=T^N-1\).
Otherwise \(m(Q)=m(U)>0\) and \(U,C\) are coprime.
Since \(C-U\) has coefficients divisible by \(p\), the nonzero integer \(\operatorname{Res}(U,C)\) is divisible by \(p^s\).
Indeed multiplication by \(C\) in the power basis of \(\mathbb Z[T]/(U)\) has every entry divisible by \(p\), and its determinant is the product of \(C\) over the roots of \(U\) by evaluation at the distinct complex roots.

To retain the contribution of the cyclotomic roots, write \(C=\prod_{e\in I}\Phi_e\) with \(I\) a subset of the divisors of \(N\).
Let \(\tau(N)\) be the number of positive divisors and set
\[
 A_N=\sum_{\substack{\ell\mid N\\ \ell\ {\rm prime}}}\frac{\log\ell}{\ell-1}.
\]
The [cyclotomic polynomial discriminant](../audits/literature/Bel17/Yin_U002.md#bel17-u002) gives \(\log|\operatorname{disc}\Phi_e|=\varphi(e)(\log e-A_e)\), including \(e=1\) with discriminant one and \(A_1=0\).
The discriminant of a monic product is the product of the discriminants times the squares of all pairwise resultants, by separating the root differences.
The cross resultants here are nonzero integers.
Using \(A_e\le A_N\), \(e\ge\varphi(e)\) and convexity of \(x\log x\) for the \(|I|\) numbers \(\varphi(e)\) of sum \(s\), we obtain
\[
 \log|\operatorname{disc} C|
 \ge \sum_{e\in I}\varphi(e)\log\varphi(e)-sA_N
 \ge s\big(\log s-\log\tau(N)-A_N\big).                                \tag{6}
\]

Apply the [Vandermonde discriminant bound](../audits/literature/Smy08/Yin_U003.md#smy08-discriminant-separation) to \(UC\) of degree \(2s\).
A row at a root \(z\) has Euclidean norm at most \(\sqrt{2s}\max(1,|z|)^{2s-1}\), and the absolute determinant is the square root of the absolute discriminant.
Since \(|\operatorname{disc}U|\ge1\) by squarefreeness, Hadamard's inequality and the same product identity yield
\[
 s\log p+\tfrac12\log|\operatorname{disc} C|
 \le \tfrac12\log|\operatorname{disc}(UC)|
 \le s\log(2s)+(2s-1)m(Q).
\]
Combining with (6) gives
\[
 (2s-1)m(Q)\ge s\left(\log p-\log 2-\tfrac12\log s
                        -\tfrac12\log\tau(N)-\tfrac12 A_N\right).          \tag{7}
\]
For every fixed \(\epsilon>0\), all sufficiently large primes \(\ell\) satisfy \(a+1\le2^a\le\ell^{\epsilon a}\) for all integers \(a\ge0\).
Each of the finitely many smaller primes contributes a bounded factor \(\sup_{a\ge0}(a+1)\ell^{-\epsilon a}\), so \(\tau(N)\le C_\epsilon N^\epsilon\).
Also \(A_N\le C'_\epsilon+\epsilon\log N\) by separating the finitely many primes with \(1/(\ell-1)>\epsilon\) and using \(\sum_{\ell\mid N,\ \ell\ {\rm prime}}\log\ell\le\log N\).
Thus \(\log\tau(N)+A_N=o(\log p)\).
Since \(1\le s\le N<p\), the parenthesis in (7) is at least \((1/2-o(1))\log p\), eventually positive.
Now \(s/(2s-1)\ge1/2\) proves (5).

<a id="counts"></a>
## What a factor count would have to achieve

For \(r_+(Q)>0\), multiplicativity and (2) give
\[
 m(F_A)=N m(Q),\qquad r_+(F_A)=N r_+(Q),\qquad
 0<\min_{\substack{f\mid Q\ {\rm irreducible}\\m(f)>0}}m(f)
 \le\frac{m(Q)}{r_+(Q)}=\frac{m(F_A)}{r_+(F_A)}.
\]
In particular a bounded total measure with unbounded positive factor count is impossible for either \(Q\) or \(F_A\).
Indeed the count is bounded for bounded \(p\) by the degree, and (5) forces the positive total measure to diverge as \(p\to\infty\).

If the average tends to zero, (3) first forces \(p\to\infty\), and then (5) forces \(r_+(Q)/\log p\to\infty\).
Conversely, under \(\max_j |c_j|\le p^L\) with fixed \(L\ge0\), the circle integral gives
\[
                  m(Q)\le\log\|Q\|_1\le\log(2+Np^{L+1}).
\]
In this class the same growth of the count forces the average to tend to zero and would give the small positive measures required by the original question.
The count concerns distinct factors inside one squarefree block.
The dense family has at most four, and realizing a prescribed factor by complete splitting supplies no such growing count.
The comparison leaves open whether the required counts occur or an individual factor can have arbitrarily small positive measure.

## Assessment history

### Decision affine-blocks

| Field | Value |
| --- | --- |
| date | 2026-12-27T04:57 |
| status | proved |
| reason | I accept the proof after R2258. The prescribed block occurs with the stated regular multiplicity. Complete splitting recovers every unit minimum as an individual factor, with no control of the number of small factors in the same block. The discriminant comparison charges the whole positive part. I checked and added attributions in the splitting argument after review without changing the proof. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C938 v2](#statement) | The affine construction, individual factors, dense family and restrictions on the average. |
| argument | [Representations](#affine) | The integral element, its action and regular multiplicity. |
| argument | [Individual factors](#universality) | The reduction criterion and full splitting for a given unit. |
| argument | [Reduction](#cyclotomic) | Orders in finite characteristic. |
| argument | [Dense example](#dense) | The simultaneous use of the two residual conditions. |
| argument | [Total measure](#block) | The contribution after removing cyclotomic factors. |
| argument | [Factor growth](#counts) | The count needed under a polynomial coefficient bound. |
| dependency | [Smy08](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization) | Circle integral and characterization of zero measure. |
| dependency | [Con26c](../audits/literature/Con26c/Yin_U001.md#con26c-u001) | Cyclicity of the multiplicative group. |
| dependency | [Bel17](../audits/literature/Bel17/Yin_U001.md#bel17-u001) | Cyclotomic polynomials. |
| dependency | [C904 v19](Yin_C_G0904_v19.md#progression) | Order after reduction. |
| dependency | [C904 v2](Yin_C_G0904_v2.md#modular) | Modular determinant comparison. |
| dependency | [Bel17 U002](../audits/literature/Bel17/Yin_U002.md#bel17-u002) | Cyclotomic discriminant. |
| dependency | [Smy08 U003](../audits/literature/Smy08/Yin_U003.md#smy08-discriminant-separation) | Vandermonde discriminant estimate. |
| support | [Mil22](../audits/literature/Mil22/readme.md#simple-extension) | Attribution of the primitive element theorem. |
| support | [Wal05](../audits/literature/Wal05/readme.md#splitting) | Attribution of the prime divisor and splitting statements. |
| review | [R2258](../audits/reviews/Yin_R_G2258_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |

## Current assessment

[Selected decision](#decision-affine-blocks)
