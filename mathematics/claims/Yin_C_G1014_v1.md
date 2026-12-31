---
author: Yin
---

# Coefficient length after raising selected conjugates to prime exponents

A polynomial in several variables may vanish on the whole Cartesian power of the set of conjugates of an algebraic unit.
How many coordinates must we raise to prime exponents to obtain a nonzero value somewhere on the resulting product?
Each changed coordinate at the first nonzero restriction supplies a prime divisor, even when several coordinates use the same prime.
For each number of replacements we determine the least support size of a polynomial vanishing on all products with fewer replacements.
We also compare coefficient lengths with the least length of a one-variable multiple.
For separate degrees \(d\) and \(d+1\), the best length after accounting for the unchanged coordinates is attained by a product of one-variable multiples of the minimal polynomial.

<a id="origin"></a>
## The question for one record

This candidate proof is a project deduction for Sheng Yin under the [individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) of the [common Lehmer contract](../tasks/Yin_T_G0002_v1.md#contract).
I proposed the Cartesian products as the strategy delegate and began preparing this proof at 2026-12-31T08:26 UTC for the [comparison in S78](../strategies/Yin_S_G0078.md#first).
The [record reduction in C933 v35](Yin_C_G0933_v35.md#records), with the [review of the descent](../audits/reviews/Yin_R_G1890_v1.md#records-and-the-variable-rank), supplies the inputs below if the unrestricted gap fails.
In that case there are monic polynomials attaining the least positive total logarithmic measure through degree \(d\), strictly below the minimum through degree \(d-1\), with measures tending to zero.
All sufficiently late members satisfy the hypotheses below.

The [coordinate line equations in C345 v782](Yin_C_G0345_v782.md#dimension) and [integral splitting in C345 v787](Yin_C_G0345_v787.md#kernel) give the tensor product of the one-variable kernels when the coefficient array has zero weighted sum along every coordinate line.
Each line here has \(L+1\) entries, with weights \(1,\alpha,\ldots,\alpha^L\).
The [signed distance argument](Yin_C_G0345_v782.md#distance) treats differences of binary arrays in a common fibre.
The [product code comparison](../audits/literature/BV09/Yin_U001.md#bv09-u001) concerns linear codes over finite fields.
We use the splitting and adapt the slice argument to rational coefficients and all intermediate numbers of changed coordinates.

<a id="statement"></a>
## The first nonzero restriction and its cost

Let \(P\in\mathbb Z[X]\) be monic, irreducible and reciprocal of degree \(d\ge2\).
Suppose a root \(\alpha\) is a nontorsion unit and \([\mathbb Q(\alpha^n):\mathbb Q]=d\) for every \(n\ge1\).
Use natural logarithms and write
\[
 Z_n=\{\beta^n:P(\beta)=0\},\qquad
 \mu=m(P)=\sum_{\beta\in Z_1}\log^+|\beta|>0,\qquad
 \log^+x=\max(0,\log x)\quad(x>0).
\]
The [integral normalization in Den09 v1, pp. 1–2](../audits/literature/Den09/Yin_U001.md#mahler-measure) uses Haar probability measure.
The [one-variable root formula](../audits/literature/Den09/Yin_U001.md#root-formula-scope) follows from [Hay59, pp. 3–4, (1.2)](../audits/literature/Hay59/Yin_U001.md#hay59-u001), including zeros on the circle.
For general leading coefficient \(a\) the formula includes the term \(\log|a|\), equal to zero here by monicity.
The [absolute logarithmic height](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization) is \(h(\alpha)=\mu/d\).

Fix integers \(k\ge1\) and \(d\le L<2d\), and set \(w=L-d\) and \(u=L\mu/d\).
The length \(\|F\|_1\) is the sum of the absolute values of the coefficients, and \(\operatorname{supp}F\) is the set of occupied exponent vectors.
Put
\[
 s_L(P)=\min_{\substack{0\ne H\in\mathbb Q[X]\\ \deg H\le w}}
               |\operatorname{supp}(PH)|,\qquad
 \lambda_L(P)=\min_{\substack{0\ne H\in\mathbb Z[X]\\ \deg H\le w}}
               \|PH\|_1 .
\]
Both minima exist since the sets of values are nonempty subsets of the positive integers.

Let \(0\ne F\in\mathbb Z[X_1,\ldots,X_k]\) have degree at most \(L\) in each variable.
Choose rational primes \(p_1,\ldots,p_k\), allowing repetitions.
For \(S\subseteq [k]=\{1,\ldots,k\}\), put
\[
 \mathcal Z_S=\prod_{i=1}^k Z_{n_i},\qquad
 n_i=\begin{cases}p_i&i\in S,\\1&i\notin S.\end{cases}
\]
Each coordinate can use any root from its indicated set.
We have the unique expansion
\[
 F=\sum_{S\subseteq[k]} A_S\prod_{i\in S}P(X_i),\qquad
 \deg_{X_i}A_S\le
 \begin{cases}w&i\in S,\\d-1&i\notin S,\end{cases}
 \qquad A_S\in\mathbb Z[X_1,\ldots,X_k].                         \tag{1}
\]
Write \(t=\min\{|S|:A_S\ne0\}\).

**Prime divisibility.**
For every choice of primes, \(t\) is the least number of replacements for which \(F\) has a nonzero value.
For \(|S|=t\) the restriction to \(\mathcal Z_S\) is nonzero exactly when \(A_S\ne0\).
For each such \(S\), every value there is divisible by \(\prod_{i\in S}p_i\) in the ring of integers of the splitting field of \(P\), and
\[
 \boxed{\quad \log\|F\|_1+(k-t)u
            \ \ge\ \sum_{i\in S}(\log p_i-u p_i).\quad}             \tag{2}
\]

**Support.**
For each integer \(0\le r\le k\), the minimum support size among nonzero \(F\) vanishing on every \(\mathcal Z_S\) with \(|S|<r\) is \(s_L(P)^r\).
The same minimum holds over \(\mathbb Q\).
With \(s=s_L(P)\) we have
\[
 1\le \binom{s}{2}\left(16u+\frac{6\log(2d)}d\right).               \tag{3}
\]

**Length.**
If \(w=0\) or \(w=1\), then
\[
 \boxed{\qquad e^{(k-t)u}\|F\|_1\ \ge\ \lambda_L(P)^t .\qquad}      \tag{4}
\]
The same conclusion holds for \(w=2\) if at least one of the following conditions holds.

* Every coefficient of \(P\) belongs to \(\{0,1,-1\}\).
* For some \(\epsilon\in\{1,-1\}\), one has \(|P(\epsilon)|\ge\lambda_{d+2}(P)\).

For each fixed \(t\ge1\) in these cases, the minimum of the left side of (4) over all \(k\ge t\) and \(F\) with first nonzero restriction at \(t\) is the right side.
The [degree-six example](#example) shows why the real coefficient estimate used for the first condition needs a hypothesis.

<a id="division"></a>
## Division and interpolation

Let \(K\subset\mathbb C\) be the splitting field of \(P\) over \(\mathbb Q\), with ring of integers \(\mathcal O_K\) and degree \(D=[K:\mathbb Q]\).
We use the [finite splitting field facts in Mil22](../audits/literature/Mil22/readme.md#finite-splitting-field) at the inspected statement scope.
In characteristic zero the \(D\) embeddings of \(K\) into \(\mathbb C\) act as its automorphisms, with fixed field \(\mathbb Q\), and the orbit of each element consists of all its conjugates.
Consequently \(Z_n\) consists of the \(d\) distinct conjugates of \(\alpha^n\).
Their sum of positive logarithms of moduli is \(n\mu\).
An intersection of two such orbits would make them equal, so distinct positive exponents give disjoint orbits.

In one variable, division by the monic \(P\) gives the integral direct sum
\[
 \mathbb Z[X]_{\le L}=\mathbb Z[X]_{<d}\oplus P\mathbb Z[X]_{\le w}.
\]
The basis consists of \(1,\ldots,X^{d-1}\) and \(P,XP,\ldots,X^wP\).
Taking the products of these basis elements over the coordinates proves (1) by grouping according to the slots using a multiple of \(P\).
On \(\mathcal Z_S\) every summand indexed by \(T\not\subseteq S\) has a factor vanishing on an unchanged coordinate.
Thus the restriction vanishes for \(|S|<t\).
At \(|S|=t\) only the term indexed by \(S\) can remain.
Its factors \(P(X_i)\) for \(i\in S\) are everywhere nonzero there by disjointness.
Since \(w<d\), the separate degrees of \(A_S\) are all less than \(d\).
A polynomial of these degrees vanishing on a product of \(d\)-element sets is zero.
Indeed, fixing the other coordinates forces every coefficient in the first variable to vanish on the remaining product, and induction gives the assertion.
This proves the characterization of \(t\), also for rational \(F\).

<a id="primes"></a>
## All prime factors at a common nonzero value

The scalar divisibility argument occurs in [Mignotte, Proposition 5 and Lemma 1, printed p. 39-04](../audits/literature/Mig78/Yin_U001.md#proposition-5-length) and the [fixed-prime calculation of C217 v2](Yin_C_G0217_v2.md#argument).
Here we retain a separate factor for every changed coordinate.

Choose \(|S|=t\) with \(A_S\ne0\) and a point \(z=(\beta_i^{n_i})_{i=1}^k\in\mathcal Z_S\) with \(F(z)\ne0\), where each \(\beta_i\in Z_1\).
For \(i\in S\), reduction modulo \(p_i\mathcal O_K\) gives
\[
 P(\beta_i^{p_i})\equiv P(\beta_i)^{p_i}=0
                          \pmod{p_i\mathcal O_K}.
\]
This follows by expanding the power in characteristic \(p_i\) and using that the coefficients come from \(\mathbb Z\).
The surviving term in (1) is a product of these factors and the algebraic integer \(A_S(z)\).
It gives divisibility at every point of the grid, with the full number of occurrences of each prime.

For \(0\ne a\in\mathcal O_K\), the product \(\prod_\sigma \sigma(a)\) over the embeddings is a nonzero algebraic integer fixed by every automorphism of \(K\).
It is therefore a nonzero rational integer and has absolute value at least one.
Applying this to \(F(z)/\prod_{i\in S}p_i\) gives
\[
 \sum_{i\in S}\log p_i
 \le \frac1D\sum_\sigma\log|\sigma(F(z))|
 \le \log\|F\|_1+
       \frac LD\sum_{i=1}^k n_i\sum_\sigma\log^+|\sigma(\beta_i)|.
\]
The second inequality bounds each monomial by the product of \(\max(1,|\sigma(\beta_i)|)^{L n_i}\).
For each \(i\), the conjugates of \(\beta_i\) occur with equal multiplicity \(D/d\) by transitivity.
The last term is therefore \(u(k-t+\sum_{i\in S}p_i)\), proving (2).
The averaging uses one embedding of the entire tuple at a time.

<a id="support"></a>
## Minimum support for every number of replacements

Put \(V=\mathbb Q[X]_{\le L}\) and \(C=P\mathbb Q[X]_{\le w}\).
Identify the polynomials of separate degrees at most \(L\) with \(V^{\otimes k}\) through the monomial bases.
Let \(W_{k,r}\) be the sum of tensor subspaces with \(C\) in at least \(r\) slots and \(V\) in the remaining slots.
Use \(W_{k,0}=V^{\otimes k}\) and \(W_{k,r}=0\) for \(r>k\).
The splitting in (1) shows that \(W_{k,r}\) consists exactly of the polynomials whose \(A_S\) vanish for \(|S|<r\).
By [interpolation](#division) these are exactly the equations on the grids in the assertion.

We prove the support bound by induction on \(k\).
For \(r=0\) the bound is one, and for \(k=r=1\) it is the definition of \(s\).
For \(k\ge2\) and \(1\le r\le k\) use
\[
 W_{k,r}=C\otimes W_{k-1,r-1}+V\otimes W_{k-1,r}.
\]
Write \(F=\sum_{j=0}^L X_1^j F_j\).
Every slice \(F_j\) belongs to \(W_{k-1,r-1}\).
If all belong to \(W_{k-1,r}\), a nonzero one already contributes at least \(s^r\) terms by induction.
This case is impossible for \(r=k\).
Otherwise there is a rational linear functional on \(V^{\otimes(k-1)}\) vanishing on \(W_{k-1,r}\) and nonzero on some \(F_j\), by extending a basis.
Applying it to the last \(k-1\) slots leaves a nonzero polynomial in \(C\).
At least \(s\) slices are therefore nonzero, each with at least \(s^{r-1}\) terms.
Their supports in \(F\) have distinct first exponents.

Clear the denominators of a minimizing one-variable multiple of \(P\) and take its product in \(r\) distinct variables, using the constant one for an empty product.
It belongs to \(W_{k,r}\) and has exactly \(s^r\) terms, proving both sharpness assertions.

For (3), write the exponents of a minimizing one-variable multiple of \(P\) as \(a_1<\cdots<a_s\).
There are at least two since \(\alpha\ne0\).
The \(s\) elements \(\alpha^{a_j}\) are linearly dependent over \(\mathbb Q\).
Each pairwise quotient has degree \(d\) by the power hypothesis and invariance of the field under inversion.
Its height is \(|a_i-a_j|\mu/d\le u\), since the unit has zero finite contributions and the sum of the signed logarithms of its conjugate moduli is zero.
The [rank estimate of C904 v271, (1)](Yin_C_G0904_v271.md#statement), with [R2177](../audits/reviews/Yin_R_G2177_v1.md#finding), bounds the dimension loss over \(\mathbb Q\) by the right side of (3).
The loss is at least one, as required.

<a id="cost"></a>
## Specializing the unchanged coordinates

For a polynomial \(B\ne0\) over \(K\), let
\[
             \mathcal L_K(B)=
             \left(\prod_{\sigma:K\hookrightarrow\mathbb C}
                        \|B^\sigma\|_1\right)^{1/D},
\]
where \(\sigma\) acts on the coefficients.
Choose \(S,z\) as in the [divisibility argument](#primes).
Specialize only the coordinates outside \(S\) at their values \(\beta_i\), and denote the resulting polynomial by \(G\).
Its evaluation at the remaining entries of \(z\) is nonzero.
Every term in (1) other than the \(S\)-term vanishes under the specialization, so
\[
 G=\left(\prod_{i\in S}P(X_i)\right)H,\qquad
 0\ne H\in\mathcal O_K[X_i:i\in S],\qquad \deg_{X_i}H\le w .
\]
In each embedding, collecting equal monomials after substitution gives
\[
 \|G^\sigma\|_1\le\|F\|_1
             \prod_{i\notin S}\max(1,|\sigma(\beta_i)|)^L .
\]
Thus
\[
                    \mathcal L_K(G)\le e^{(k-t)u}\|F\|_1.           \tag{5}
\]
The unchanged coordinates may generate a proper subfield of \(K\).
Averaging over \(K\) keeps the full multiplicities in (5).

For (4) it suffices to prove
\[
 \mathcal L_K\left(\left(\prod_{i=1}^t P(X_i)\right)H\right)
                        \ge \lambda_L(P)^t                          \tag{6}
\]
for every nonzero \(H\) of the stated degrees over \(\mathcal O_K\), after relabelling the variables.
We induct on \(t\).
At \(t=0\) the product of the images of the nonzero algebraic integer \(H\) has absolute value at least one, proving (6).
For \(t\ge1\) set \(X=X_1\), write \(H=\sum_{j=0}^w H_j X^j\) and put
\[
                  B_j=H_j\prod_{i=2}^t P(X_i).
\]
Each nonzero \(B_j\) satisfies \(\mathcal L_K(B_j)\ge\lambda_L(P)^{t-1}\) by induction.
The same estimate holds with any nonzero cofactor over \(\mathcal O_K\) in the remaining variables of separate degrees at most \(w\).

<a id="linear"></a>
## A cofactor of degree at most one

Let \(Q\) be a nonzero real polynomial with \(X^{\deg Q}Q(1/X)=\pm Q(X)\), and put
\[
 C(Q)=\min_{\delta\in\{1,-1\}}\|Q(X)(1+\delta X)\|_1 .
\]
For complex \(a,b\) we have
\[
           \|Q(X)(a+bX)\|_1\ge \tfrac12 C(Q)(|a|+|b|).              \tag{7}
\]
First take real \(a,b\), remove a common sign and choose \(\delta\) so the linear factor becomes \(|a|+\delta|b|X\).
Reversing the product in degree \(\deg Q+1\) interchanges \(|a|\) and \(|b|\) up to an overall sign.
After aligning the signs the average is
\[
             \frac{|a|+|b|}{2}\, Q(X)(1+\delta X).
\]
Its length is at most that of the original product, giving (7).
For the complex extension apply the real estimate to the real parts of \(e^{i\theta}a,e^{i\theta}b\).
For any complex \(z\) the mean of \(|\operatorname{Re}(e^{i\theta}z)|\) over \(0\le\theta\le2\pi\) is \(2|z|/\pi\) by integrating the absolute cosine.
The same factor occurs on both sides because \(Q\) is real.

For \(Q\) with integer coefficients, the minimum length of \(Q\) times a nonzero integral cofactor of degree at most one is
\[
                        \min\{\|Q\|_1,C(Q)\}.                        \tag{8}
\]
A monomial cofactor costs at least \(\|Q\|_1\), and two nonzero integer coefficients cost at least \(C(Q)\) by (7).
One of the cofactors \(1,1+X,1-X\) attains the stated minimum.

For nonzero polynomials \(B_0,B_1\) over \(K\) in the other variables, apply (7) to the pair of coefficients at each monomial in those variables and sum.
In each embedding this gives
\[
 \|Q(X)(B_0^\sigma+XB_1^\sigma)\|_1
 \ge \tfrac12 C(Q)(\|B_0^\sigma\|_1+\|B_1^\sigma\|_1)
 \ge C(Q)\sqrt{\|B_0^\sigma\|_1\|B_1^\sigma\|_1}.
\]
For integral \(Q\) this yields
\[
 \mathcal L_K(Q(X)(B_0+XB_1))
              \ge C(Q)\sqrt{\mathcal L_K(B_0)\mathcal L_K(B_1)}.     \tag{9}
\]
With just one nonzero slice \(B_j\) the left side equals \(\|Q\|_1\mathcal L_K(B_j)\).
For \(Q=P\), these bounds prove the induction step in (6) at \(w=0,1\), since \(\lambda_d(P)=\|P\|_1\) and (8) gives \(\lambda_{d+1}(P)\).

<a id="quadratic"></a>
## Two sufficient conditions for a quadratic cofactor

Assume \(w=2\).
First suppose that the coefficients of the reciprocal polynomial \(P\) belong to \(\{0,1,-1\}\).
For all complex \(a,b,c\) we claim
\[
       \|P(X)(a+bX+cX^2)\|_1
             \ge \tfrac12\lambda_{d+2}(P)(|a|+|c|).                 \tag{10}
\]
It suffices to prove the real inequality, since averaging real projections as in (7) preserves both sides up to the same factor.

For real \(a,b,c\) put \(h=(|a|+|c|)/2\).
The case \(h=0\) is immediate.
If \(ac\ge0\), change the common sign if needed so that the endpoints are nonnegative.
Averaging the product with its reversal in degree \(d+2\) bounds its length below by
\[
                h\|P(X)(1+(b/h)X+X^2)\|_1 ,
\]
where \(b\) includes the common sign change.
Write \(P(X)=\sum_j q_j X^j\) with missing coefficients zero.
The function
\[
       f(y)=\sum_{j=0}^{d+2}|q_j+yq_{j-1}+q_{j-2}|
                  =\|P(X)(1+yX+X^2)\|_1
\]
is affine on each interval between consecutive integers, since every nonzero slope inside an absolute value is \(1\) or \(-1\) and the intercept is integral.
At every integer \(y\) the length is at least \(\lambda_{d+2}(P)\).
This proves the same lower bound for all real \(y\).
For \(ac<0\), half the difference of the product and its reversal is \((a-c)P(X)(1-X^2)/2\).
Here \(|a-c|/2=h\), and \(\|P(X)(1-X^2)\|_1\ge\lambda_{d+2}(P)\), proving (10).

When \(B_0,B_2\) are nonzero, sum (10) over coefficient triples in the other variables in each embedding.
As in (9), the resulting lower bound for the left side of (6) is
\[
         \lambda_{d+2}(P)\sqrt{\mathcal L_K(B_0)\mathcal L_K(B_2)} .
\]
If an endpoint vanishes, remove a monomial if necessary and use the degree-one argument with \(\lambda_{d+1}(P)\ge\lambda_{d+2}(P)\).
This proves (6) under the first condition.

Now allow arbitrary coefficients of \(P\) and suppose \(|P(\epsilon)|\ge\lambda_{d+2}(P)\) at a sign \(\epsilon\).
If \(H(\epsilon,X_2,\ldots,X_t)\ne0\), evaluation at \(X=\epsilon\) cannot increase coefficient length in any embedding.
It leaves \(P(\epsilon)\) times the product in the remaining variables with this nonzero cofactor over \(\mathcal O_K\).
Induction gives (6).
Otherwise monic division gives \(H=(X-\epsilon)(H'_0+XH'_1)\) over \(\mathcal O_K\), with the same separate bounds in the other variables.
The polynomial \(Q(X)=P(X)(X-\epsilon)\) has reversal \(-\epsilon Q(X)\).
Every integral multiple of \(Q\) with cofactor degree at most one is a multiple of \(P\) with cofactor degree at most two.
Thus the minimum in (8) is at least \(\lambda_{d+2}(P)\).
Use (9) or its single-slice case with the \(H'_j\) multiplied by the remaining \(P(X_i)\).
Induction on each nonzero slice completes (6) under the second condition.

Combining (5) and (6) proves (4).
For \(k=t\ge1\), take a product of \(t\) minimizing integral multiples in separate variables.
Only \(A_{[k]}\) is nonzero in (1), and the coefficient length is the product of the scalar lengths.
This proves the asserted optimum.

<a id="example"></a>
## A rational cofactor below the integer minimum

Consider
\[
 P(X)=X^6-10X^5-17X^4-21X^3-17X^2-10X+1
      =X^3 T(X+X^{-1}),\qquad T(Y)=Y^3-10Y^2-20Y-1 .
\]
The only possible rational roots of the monic cubic are \(1,-1\), and neither is a root.
The values at \(-2,-1,0,2,12\) are \(-9,8,-1,-73,47\), respectively.
Thus two roots lie in \((-2,2)\) and the third, say \(y\), lies in \((2,12)\).
The field \(\mathbb Q(y)\) has a real embedding sending \(y\) to an interior root.
It sends \(y^2-4\) to a negative number, so \(y^2-4\) cannot be a square in the field.
The root \(\alpha>1\) of \(X^2-yX+1\) has degree two over \(\mathbb Q(y)\), and \(y=\alpha+\alpha^{-1}\).
Thus \(\alpha\) has degree six over \(\mathbb Q\), proving irreducibility of \(P\).
The four roots above the interior roots have modulus one, and the remaining root is \(\alpha^{-1}\).
In particular \(\alpha\) is a unit of infinite order.
For every \(n\ge1\) the map \(\beta\mapsto\beta^n\) on the conjugates has equal fibre sizes by transitivity.
The unique root of largest modulus gives a singleton fibre, proving degree preservation.
In fact \(T(3)<0\), so \(y>3\) and \(\alpha>2\).
Thus \(m(P)=\log\alpha>\log 2\), above the ceiling supplied by the constant polynomial \(2\) for a strict record.

Here \(L=8\) and \(P(1)=-73\).
For \(Q(X)=P(X)(1-X)\), direct multiplication in ascending coefficient order gives
\[
 \begin{array}{c|r|c}
 \text{polynomial} & \text{coefficient list} & \text{length}\\ \hline
 Q & (1,-11,-7,-4,4,7,11,-1)&46\\
 Q(X)(1-X)&(1,-12,4,3,8,3,4,-12,1)&48\\
 Q(X)(1+X)&(1,-10,-18,-11,0,11,18,10,-1)&80 .
 \end{array}
\]
Every integral multiple \(PH\) with \(\deg H\le2\) and length less than \(73\) has \(H(1)=0\), since \(|P(1)H(1)|\le\|PH\|_1\).
It is therefore \(Q\) times an integral cofactor of degree at most one.
The reversal of \(Q\) is \(-Q\), so (8) bounds the length of every such nonzero multiple below by \(46\).
The first row attains this value, giving \(\lambda_8(P)=46\).
The coefficients of \(P(X)(5-8X+5X^2)\) are
\[
                    (5,-58,0,-19,-2,-19,0,-58,5).
\]
Thus \(P(X)(1-\tfrac85 X+X^2)\) has length \(166/5<46\), violating (10) with \(a=c=1\).
The rational cofactor has all three coefficients of modulus at least one.
The sign condition at \(1\) still proves (4) for this polynomial.

<a id="limits"></a>
## What a saving would have to achieve

For \(t\ge1\), put
\[
 B(u)=\sup_{p\ \mathrm{prime}}p e^{-up},\qquad
 A(F)=\left(e^{(k-t)u}\|F\|_1\right)^{1/t}.
\]
The same minimizing set \(S\) works in (2) for every choice of primes.
In particular, choosing the same prime throughout \(S\) gives \(A(F)\ge B(u)\).
No mixed choice gives a larger lower bound from (2), since the geometric mean of the individual \(p_i e^{-up_i}\) is at most \(B(u)\).
Taking a minimizing one-variable multiple with \(k=t=1\) gives \(\lambda_L(P)\ge B(u)\) at every allowed \(L\).

The exact support bound and integrality give \(A(F)\ge e^{(k-t)u/t}s_L(P)\).
On a hypothetical shrinking sequence of strict records, \(d\to\infty\) and \(u<2\mu\to0\).
By (3), \(s_L(P)\to\infty\) uniformly for \(d\le L<2d\).
Thus the lower bound from any bounded set of primes is eventually weaker than the support bound, even for growing \(k,t\).
For the prime bound to exceed the support bound one needs
\[
          e^{(k-t)u/t}s_L(P)<B(u)\le \frac{1}{\mathrm e u},
\]
where the last inequality maximizes \(x e^{-ux}\) over positive real \(x\).
The rank estimate (3) alone leaves this comparison undecided.

A direct contradiction by comparing lengths in (2) would require an independent argument forcing \(A(F)<B(u)\) on the hypothetical records.
In the ranges of (4) every such \(F\) satisfies \(A(F)\ge\lambda_L(P)\).
Outside them a strict saving \(A(F)<\lambda_L(P)\) alone leaves the size of the saving to be compared with \(\lambda_L(P)-B(u)\).
For example, the first two-variable test at \(L=d+2<2d\) asks for a nonzero integral \(F\) of separate degrees at most \(L\) with \(t=1\) and
\[
                          \|F\|_1< e^{-u}\lambda_L(P).
\]
Here \(F\) must vanish on \(Z_1\times Z_1\) and be nonzero somewhere after one replacement.
By (4) the input must have a coefficient of modulus greater than one and satisfy \(|P(1)|,|P(-1)|<\lambda_L(P)\).
The example only excludes a real inequality used in one proof.
The existence of a saving on the required integral inputs and the uniform gap in the common contract remain unresolved.

## Assessment history

### Decision first-restriction

| Field | Value |
| --- | --- |
| date | 2026-12-31T09:20 |
| status | proved |
| reason | I adopt (1) through (4), the stated sharpness and the degree-six test after R3084. I checked interpolation after partial specialization, the product of repeated prime factors, the support induction, the projection estimate for complex coefficients and the two different hypotheses at excess degree two. The example challenges an intermediate real inequality. An integral saving remains to be demonstrated outside the proved cases. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C1014 v1](#statement) | The first nonzero restriction gives simultaneous divisibility and a sharp minimum for support. Degree zero or one in the cofactors, and two specified quadratic cases, give the exact minimum length after the cost of the unchanged variables. |
| argument | [Division and interpolation](#division) | Exact rank of the first nonzero restriction. |
| argument | [Prime factors](#primes) | Divisibility and mean over field embeddings. |
| argument | [Support](#support) | Sharp minimum and the rank estimate for its base. |
| argument | [Remaining coordinates](#cost) | Geometric mean after specialization. |
| argument | [Linear cofactors](#linear) | Reciprocal symmetry and projection onto real lines. |
| argument | [Quadratic cofactors](#quadratic) | The two sufficient hypotheses. |
| argument | [Example](#example) | Real interpolation can undercut the integral cost. |
| argument | [Saving required](#limits) | Quantitative threshold for prime propagation. |
| dependency | [C933 v35](Yin_C_G0933_v35.md#records) | Strict records and powers. |
| dependency | [C345 v782](Yin_C_G0345_v782.md#dimension) | Coordinate line equations. |
| dependency | [C345 v787](Yin_C_G0345_v787.md#kernel) | The integral splitting. |
| dependency | [C345 v782](Yin_C_G0345_v782.md#distance) | Slicing argument. |
| dependency | [C904 v271](Yin_C_G0904_v271.md#statement) | Dimension loss for bounded-height quotients of full degree. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#mahler-measure) | Torus convention. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#root-formula-scope) | Root formula. |
| dependency | [Hay59](../audits/literature/Hay59/Yin_U001.md#hay59-u001) | Jensen at the origin. |
| dependency | [Smy08](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization) | Height normalization. |
| dependency | [Mil22](../audits/literature/Mil22/readme.md#finite-splitting-field) | Conjugates and the norm. |
| support | [R1890](../audits/reviews/Yin_R_G1890_v1.md#records-and-the-variable-rank) | Review of the record reduction. |
| support | [R2177](../audits/reviews/Yin_R_G2177_v1.md#finding) | Rank estimate. |
| support | [BV09](../audits/literature/BV09/Yin_U001.md#bv09-u001) | Product code comparison. |
| support | [Mig78](../audits/literature/Mig78/Yin_U001.md#proposition-5-length) | Scalar divisibility. |
| support | [C217 v2](Yin_C_G0217_v2.md#argument) | Single prime calculation. |
| review | [R3084](../audits/reviews/Yin_R_G3084_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |

## Current assessment

[Selected decision](#decision-first-restriction)
