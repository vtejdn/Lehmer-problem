---
author: Yin
---

# A uniform gap from one sequence of positive spectral moments on a torus

A Hermitian matrix of Laurent polynomials supplies positive spectral weights in each coordinate.
The same is true in a general positive definite metric when the inner products defining the moments use that metric.
We prove a gap in the integrated expansion from one vector of bounded **mean** squared length with integral Laurent moments.
The metric need not be diagonal, and the vector can have arbitrarily small projection on the expanding eigenspaces.

The proof has two parts.
For integer Laurent polynomials of bounded pair height, a sufficiently small mean excess in a comparison of moduli forces the comparison everywhere.
This lets us continue a bound through many steps after the first time the expanding part of the mean has reached a fixed level.
On such an interval the possible moving averages of the integer moments cannot travel between two separated values.

<a id="statement"></a>
## Positive contributions and the mean of an upper rate

Use \(\mathbb T^r\) with probability Haar measure \(dx\), \(r\ge0\), and \(\mathcal R=\mathbb Z[X_1^{\pm1},\ldots,X_r^{\pm1}]\).
The point torus is allowed.
Write \(m\) for the integral of the natural logarithm of the modulus of a nonzero Laurent polynomial in all its variables.
We use the [normalization of Den09](../audits/literature/Den09/Yin_U001.md#mahler-measure).

**Theorem.**
Fix \(B\ge1\).
Let \(W\in\mathcal R\) be nonnegative on the torus, with \(\int W\,dx\le B\).
Let \(g(x)\ge0\) be measurable and integrable.
Suppose the following measurable families are given almost everywhere.

* \(\tau_x\) is a positive measure on \((0,g(x)]\) of mass at most \(W(x)\).
* \(\rho_x\) is a complex measure on \(\mathbb T\) of total variation at most \(W(x)\).

Here measurability means measurability of the measures of Borel sets, with the first measures viewed on \((0,\infty)\).
For every integer \(n\ge0\), suppose there is a \(q_n\in\mathcal R\) satisfying
\[
 q_n(x)=F_n(x)+\int_{\mathbb T}z^n\,d\rho_x(z),\qquad
 F_n(x)=\int_{(0,g(x)]}(e^{nu}+e^{-nu})\,d\tau_x(u).                  \tag{1}
\]
If \(\int\tau_x((0,\infty))\,dx>0\), then
\[
                         \boxed{\int g(x)\,dx\ \ge\ c(B)>0.}           \tag{2}
\]
The bound does not depend on \(r\), the degrees, the number of rates or any lower bound for a positive weight.
It is qualitative.

<a id="matrix"></a>
### One vector in a positive definite metric

Use star for inversion of all Laurent variables and transposition on matrices, with real coefficients.
Consider a square matrix \(A\) of size \(d\) over \(\mathbb Q(X_1,\ldots,X_r)\).
Suppose \(H=H^*\) over the same field is positive definite almost everywhere and \(A^*H=HA\).
Let \(v\) be a column over this field.
Assume
\[
    v^*H A^j v\in\mathcal R\quad(j\ge0),\qquad
                        \int v^*H v\,dx\le B_0,\qquad B_0\ge1 .       \tag{3}
\]
For \(x\) where these data are defined and \(H(x)>0\), let
\[
  a(t)=
    \begin{cases}
     0,&|t|\le2,\\
     \operatorname{arcosh}(|t|/2),& |t|>2
    \end{cases}
 \quad(t\in\mathbb R),\qquad
 G(x)=\max_{\lambda\in\operatorname{spec}A(x)} a(\lambda).
\]
Assume the orthogonal projection in the \(H(x)\) metric of \(v(x)\) onto the sum of the eigenspaces with \(|\lambda|>2\) is nonzero on a set of positive measure.
Then \(\int G(x)\,dx\ge c(2B_0)/2\).
Consequently, if \(0\ne D\in\mathcal R\) and
\[
       P(z,X)=D(X)\det\big((1+z^2)I_d-zA(X)\big)\in\mathcal R[z],
\]
then
\[
                   m(P)\ge m(D)+c(2B_0)/2.                          \tag{4}
\]
All variables here are independent.
If a finite list of vectors satisfying (3) spans almost everywhere, either (4) holds or \(m(P)=m(D)\).
This includes \(D=1\) and \(A,H\) over \(\mathcal R\) with each diagonal entry of \(H\) of mean at most \(B_0\), by taking the coordinate vectors.
Neither the number of spanning vectors nor a bound for the inverse metric enters the constant.

<a id="comparison"></a>
## A gap for domination of one modulus by another

**Definition.**
For \(U,V\in\mathcal R\setminus\{0\}\) put
\[
 h(U,V)=\int\log\max(|U|,|V|)\,dx,\qquad
 E(U,V)=h(U,V)-m(V)=\int\log^+|U/V|\,dx.
\]
Use \(\log^+0=0\) and ignore the null set of denominator zeros.
These are the [pair height of C147 v199](Yin_C_G0147_v199.md#height) in several variables and its excess over the second term.
Logarithmic integrability, the null set assertion and nonnegativity of \(m(V)\) follow as in the [scalar proof of v1](Yin_C_G0934_v1.md#scalar).

**Lemma.**
For every \(H_0\ge0\) there is an \(\eta(H_0)>0\) such that, in all dimensions,
\[
  h(U,V)\le H_0,\qquad E(U,V)<\eta(H_0)
       \quad\Longrightarrow\quad |U(x)|\le|V(x)|\quad(x\in\mathbb T^r). \tag{5}
\]
The converse from pointwise domination to \(E=0\) is immediate.
There is no assumption on content.

<a id="one-variable"></a>
### Comparison on one circle

Otherwise, at fixed height bound there would be a sequence \(U_j,V_j\) with \(E(U_j,V_j)\to0\) and a strict violation somewhere for each pair.
In one variable clear Laurent exponents by a common monomial.
By [C147 v199, (2)](Yin_C_G0147_v199.md#height), the ratios have presentations \(A_j/B_j\) with both polynomials integral and both sums of absolute coefficients bounded by a fixed \(L\ge1\).
Where both denominators are nonzero the ratios agree, so
\[
   \int_{\mathbb T}(|A_j|-|B_j|)_+\,dx\le L E(U_j,V_j).               \tag{6}
\]
Indeed \(1-t^{-1}\le\log t\) for \(t\ge1\).
The left integrand is positive somewhere by the strict violation on an open set for \(U_j,V_j\).

Pass to a subsequence and list the nonzero terms of \(A_j,B_j\) in order, first those of \(A_j\).
Their numbers and integer coefficients can be held fixed.
Write \(s\) for the total number, \(a_j\in\mathbb Z^s\) for their exponents, and \(\Phi_j(t)=(t^{a_{j,1}},\ldots,t^{a_{j,s}})\).
Thus the integrand in (6) is \(f(\Phi_j(t))\), where \(f\) is the positive part of the difference of the moduli of two fixed linear forms on the coordinate vectors of \(\mathbb T^s\).

Pass to a further subsequence so that for each \(b\in\mathbb Z^s\) the truth of \(b\cdot a_j=0\) is eventually constant, by a diagonal selection over this countable set.
Let \(\Lambda\) be the subgroup where it is eventually true.
It has a finite generating set.
Indeed projection onto the first coordinate has cyclic image, and one lift of a generator together with generators for the kernel suffices, inductively on \(s\).
For all sufficiently large \(j\) every image \(\Phi_j(\mathbb T)\) therefore obeys \(x^b=1\) for all \(b\in\Lambda\).

Fix a point \(y\) on one of these images with \(f(y)>0\).
On an open neighborhood \(O\) of \(y\) we have \(f\ge f(y)/2\).
For an integer \(M\ge1\) consider
\[
        K_M(x)=\prod_{\ell=1}^s
          \left|\frac{1+\bar y_\ell x_\ell}{2}\right|^{2M}.
\]
It lies in \([0,1]\) and is at most \(\theta^M\) outside \(O\) for some \(\theta<1\) by compactness, with the estimate vacuous if \(O\) is the whole torus.
In the variables \(\bar y_\ell x_\ell\) the Fourier coefficients are nonnegative.
The constant is \((4^{-M}\binom{2M}{M})^s\ge(2M+1)^{-s}\) by the maximal binomial coefficient bound.
For fixed \(M\) and sufficiently large \(j\), the frequencies in this finite sum surviving integration against \(\Phi_j(t)\) are exactly those in \(\Lambda\), by circle orthogonality.
Their phases \(\bar y^b\) are one.
Thus \(\int K_M(\Phi_j(t))\,dt\ge(2M+1)^{-s}\).
Choose \(M\) with \(\theta^M<(2M+1)^{-s}/2\).
The preimage of \(O\) then has measure at least \((2M+1)^{-s}/2\) for every sufficiently large \(j\), contradicting (6).

<a id="specialization"></a>
### Any number of variables

The one-variable threshold at \(H_0+1\) works at \(H_0\) for every \(r\).
For the point torus use constant polynomials.
Otherwise let \(a(k)=(1,k,\ldots,k^{r-1})\) and put \(U_k(t)=U(t^{a(k)})\), \(V_k(t)=V(t^{a(k)})\), with powers taken coordinatewise.
They are nonzero for large \(k\) because the finitely many distinct exponents remain distinct.
The [Lawton statement in Den09, Theorem 14](../audits/literature/Den09/Yin_U002.md#specializations-and-remaining-source-reports) gives \(m(V_k)\to m(V)\) for \(r>1\), and for \(r=1\) the equality is exact.
Indeed no fixed nonzero bounded integer relation survives, by the nonzero polynomial in \(k\) it would give.
Multiplication by monomials permits ordinary polynomial inputs throughout.

To see the same convergence for heights, use \(h(U,V)=m(U+YV)\) with an independent variable \(Y\), by the [linear factor case of Jensen's formula](../audits/literature/Den09/Yin_U001.md#mahler-measure).
For each fixed sufficiently large \(k\), \(m(U_k+t^l V_k)\to h(U_k,V_k)\) as \(l\to\infty\), by the same argument with the fixed two-variable polynomial and specialization \((1,l)\).
Choose \(l=l(k)>k^{r+1}\) making the error less than \(1/k\).
Then the vectors \((a(k),l(k))\) also admit no nonzero relation of bounded size for large \(k\).
Lawton's theorem for the fixed \(U+YV\) proves \(h(U_k,V_k)\to h(U,V)\).
Consequently \(E(U_k,V_k)\to E(U,V)\).
If the latter is strictly below the indicated threshold, the one-variable comparison gives \(E(U_k,V_k)=0\) for all sufficiently large \(k\).
Hence \(E(U,V)=0\), and continuity gives the comparison everywhere, since a strict violation would hold on an open set of positive measure.
This proves (5).

<a id="crossing"></a>
## Continuing a bound after the first crossing

Write \(F(t)=\int\int(e^{tu}+e^{-tu})\,d\tau_x(u)\,dx\) for \(t\ge0\).
It is nondecreasing and convex.
At integers \(F(n)=\int F_n\,dx\) is finite by (1), so the function is finite at intermediate real arguments as well.
It starts at \(F(0)\le2B\) and tends to infinity, since for some \(\epsilon>0\) the averaged measure has positive mass on \(u\ge\epsilon\).

Suppose contrary to (2) that we have a sequence of inputs with \(\mu=\int g\,dx\to0\).
Every \(\mu\) is positive by visibility of positive rates.
Suppress the sequence index and put
\[
  R=8B,\qquad C=R+4B+1,\qquad
  N=\min\{n\ge0:F(n)>R\},\qquad D_0=\lfloor\mu^{-1/2}\rfloor .
\]
Thus \(N\ge1\).
We claim that eventually
\[
                           F(N+D_0)\le C .                             \tag{7}
\]
Indeed use \(V=q_{N-1}+2W+1\in\mathcal R\).
The inequalities in (1) give
\[
     F_{N-1}+W+1\ \le\ |V|\ \le\ F_{N-1}+3W+1
\]
almost everywhere, so in particular \(V\ne0\) and \(m(V)\le\log(R+3B+1)\) by concavity.
Put \(U=q_{N+D_0}\).
This is nonzero since \(F(N+D_0)>R>B\).
Positivity of the expanding weights gives
\[
    |U|\le F_{N+D_0}+W
       \le e^{(D_0+1)g}(F_{N-1}+W)\le e^{(D_0+1)g}|V| .
\]
Consequently \(E(U,V)\le(D_0+1)\mu\to0\), and \(h(U,V)=m(V)+E(U,V)\) stays bounded.
Applying (5) gives \(|U|\le |V|\).
Since \(F_{N+D_0}\le |U|+W\), integration proves (7).
This argument bounds a mean at an index chosen from the **same** input even if the largest rates occur on sets of arbitrarily small measure.

<a id="interval"></a>
## An integer sequence on the extended interval

Set \(J=N+D_0\) and \(a_n=\int q_n\,dx\), an integer since this is the constant coefficient.
On \(0\le n\le J\) we have
\[
                |a_n-F(n)|\le B,\qquad |a_n|\le C+B.                 \tag{8}
\]
There is a single complex measure on \(\mathbb T\) of variation at most \(2C+B\) with these \(a_n\) as its moments throughout that interval.
To see this, average the \(\rho_x\), and for each rate \(u>0\) use the Poisson probability \(\omega_u\) with moments
\[
         \int z^k\,d\omega_u(z)=e^{-|k|u}\qquad(k\in\mathbb Z).
\]
Its density \((1-e^{-2u})/|1-e^{-u}z|^2\) has these coefficients by the two geometric series.
Add the measures
\[
                   (1+e^{Ju}z^{-J})\,d\omega_u(z)
\]
integrated against the average of the \(\tau_x\).
Their moments at \(n\) between zero and \(J\) give \(e^{-nu}+e^{nu}\) and their integrated variation is at most \(F(0)/2+F(J)\le 2C\).
All averages here define measures by countable additivity under integrable variation bounds, and the same bounds justify the integrations of the moments.

We use only the signed assertion of the [finite integer moment theorem C147 v183](Yin_C_G0147_v183.md#form), with the fixed budget \(\lceil 2C+B\rceil\).
It gives \(K\ge2\) such that at every center \(y\) with \([y-KL,y+KL]\subseteq[0,J]\), the integers \(a_n\) on \([y-L,y+L]\) are a sum of at most \(K\) integer multiples of singleton and residue class indicators with multipliers of magnitude at most \(K\).
Here \(L\ge1\) and \(y\) are integers.
Indeed we multiply the representing measure by \(z^y\) and use zero approximation error.
The longer agreement and the positive extension in that theorem are unnecessary.

<a id="averages"></a>
### A compact countable set of possible limiting averages

For all these centers write
\[
    b_y=\frac{1}{2L+1}\sum_{n=y-L}^{y+L}a_n,\qquad
    \mathcal D_K=
      \left\{\sum_{i=1}^{K}c_i t_i:
             c_i\in\mathbb Z,\ |c_i|\le K,\quad
             t_i\in\{0\}\cup\{1/p:p\in\mathbb Z,\ p\ge1\}\right\}.
\]
The set \(\mathcal D_K\) is compact and countable as a continuous image of a finite product of compact countable sets.
A singleton has average at most \(1/(2L+1)\) on the window, and a class of period \(p\) has average differing from \(1/p\) by at most the same quantity.
Thus
\[
 \operatorname{dist}(b_y,\mathcal D_K)\le\frac{K^2}{2L+1},
 \qquad |b_{y+1}-b_y|\le\frac{2(C+B)}{2L+1},                         \tag{9}
\]
where the second estimate uses (8) when both centers are allowed.

Take \(L=\lfloor\sqrt{D_0}\rfloor\), so \(L\to\infty\) and eventually \(2KL\le D_0\).
Use every integer center from \(KL\) to \(N+KL\).
For \(n\le(K+1)L\) the chord estimate for the convex \(F\) gives
\[
        F(n)\le F(0)+C(K+1)L/J\le2B+o(1).
\]
Thus \(b_{KL}\le3B+o(1)\).
All indices in the last window are at least \(N\), so \(b_{N+KL}\ge R-B=7B\).
Choose a real number in \((4B,6B)\) outside \(\mathcal D_K\).
Its distance from that compact set is strictly positive.
At the first center where \(b_y\) reaches or exceeds this number, the two bounds (9) force its distance from the set to tend to zero.
This contradiction proves (2).

<a id="spectral"></a>
## Passing from the matrix to the positive contributions

On the full measure set of definition and positivity, the finite [Hermitian spectral theorem](../audits/literature/Bin22/Yin_U001.md#bin22-u001) applies after similarity by \(H^{1/2}\).
Equivalently one can use any invertible \(S\) with \(H=S^*S\), since \(SAS^{-1}\) is Hermitian.
Write \(E_\lambda\) for the \(H\)-orthogonal projection onto a distinct eigenspace and put \(w_\lambda=v^*H E_\lambda v\).
Then \(w_\lambda\ge0\) and \(\sum_\lambda w_\lambda=v^*Hv\).
The eigenvalues and weights are measurable.
For instance on the open set in question the ordered roots are continuous by [root continuity with multiplicities in v3](Yin_C_G0934_v3.md#proof), and on each Borel stratum of fixed equality pattern the projection equals
\(\prod_{\xi\ne\lambda}(A-\xi I)/(\lambda-\xi)\) over the other distinct eigenvalues, by evaluation on every eigenspace.
Null exceptional sets can be omitted throughout.
The rate \(G\) is integrable even without a prescribed \(D\), since the eigenvalues are bounded in modulus by the sum of absolute matrix entries and each nonzero rational entry has integrable log modulus.
In detail, \(\log^+\) of that sum is bounded by \(2\log d\) plus the sum of the entrywise positive logarithms, and \(a(t)\le\log^+|t|\).

Use the [trace polynomials of v1](Yin_C_G0934_v1.md#scalar),
\(C_0=2,\ C_1(t)=t,\ C_{l+1}(t)=tC_l(t)-C_{l-1}(t)\), with \(C_l(z+z^{-1})=z^l+z^{-l}\).
By (3),
\[
 q_n=v^*H C_{2n}(A)v=\sum_\lambda w_\lambda C_{2n}(\lambda)\in\mathcal R .
\]
For \(|\lambda|\le2\) the two roots of \(z^2-\lambda z+1\) have modulus one.
Place mass \(w_\lambda\) at each of their squares in \(\rho_x\), counting a repeated point twice.
For \(|\lambda|>2\) place mass \(w_\lambda\) at \(u=2a(\lambda)\) in \(\tau_x\), since the squares of the two real roots are \(e^{\pm u}\).
These choices give (1) with \(g=2G\), \(W=2v^*Hv\in\mathcal R\), and \(B=2B_0\).
The latter \(W\) is nonnegative everywhere by continuity and its almost everywhere sign.
The hypothesis on the projection gives positive averaged mass, proving the bound on \(\int G\).

For (4), integration first in \(z\) gives
\[
     m(P)=m(D)+\int\sum_{\lambda}
            \dim(\operatorname{im}E_\lambda)\,a(\lambda)\,dx
           \ \ge\ m(D)+\int G\,dx .
\]
The integrability and quadratic root formula are those of [v1](Yin_C_G0934_v1.md#scalar).
If the sum is positive on a set of positive measure and the vectors span almost everywhere, at least one of the finitely many vectors has the required nonzero projection there on a subset of positive measure.
Otherwise the sum vanishes almost everywhere.
This proves all the assertions for matrices.

<a id="scope"></a>
## Inputs and remaining transfer

This is a project deduction by the coordinating researcher for Sheng Yin on 2026-12-15T17:52 UTC for [G0001](../tasks/Yin_T_G0001_v1.md#decision-resume-adjacent-and-trace), its [joint contract](../tasks/Yin_T_G0002_v1.md#contract) and the [matrix question in S1](../strategies/Yin_S_G0001.md#adaptive-allocation).
The [positive integral moments of C917 v221](Yin_C_G0917_v221.md#spectral) and the [averaged moments in v3](Yin_C_G0934_v3.md#moments) suggest the choice of a vector.
In (2) the integrality of all Laurent coefficients gives a lower bound for the mean rate.
The [interval argument in C917 v224](Yin_C_G0917_v224.md#sliding) suggests comparing translated local descriptions.
Here only the moving averages need to agree up to vanishing errors with members of a fixed compact countable set.

For (5) we use the short presentation statement of [C147 v199](Yin_C_G0147_v199.md#decision-bounded-pair-height) at the scope of [R1473](../audits/reviews/Yin_R_G1473_v1.md#finding).
The signed interval result is used at the [selected scope of C147 v183](Yin_C_G0147_v183.md#decision-computable-moment-descriptions), reviewed in [R1445](../audits/reviews/Yin_R_G1445_v1.md#finding).
For comparison, Issa and Lalín consider the specialization of a maximum of logarithms in [the published article, p. 759](https://dms.umontreal.ca/~mlalin/Boyd-Lawton-gen-fv.pdf#page=1).
The abstract and Theorem 1.1 on that page identify the extension and the ordinary specialization theorem.
Our two-polynomial application reduces directly to the ordinary statement through one additional variable.
No proof audit of their general result or of Lawton's original paper is used here.

The metric alone does not impose (3).
Multiplying a rational metric by a small positive scalar reduces all the lengths and can destroy integrality of the moments.
For the multiplication matrix of a squarefree totally real monic integer polynomial the [trace form construction in C227](Yin_C_G0227_v1.md#neutral-rational-symmetric-realization) supplies a positive metric, but a rank-independent bound in (3) does not follow.
The hypotheses here concern the full integral Laurent coefficients at every order.
Using only some constant Fourier coefficients would not justify (5) at the crossing or verify the full polynomial under the [rank test in C910 v16](Yin_C_G0910_v16.md#statement).
A transfer from arbitrary shrinking polynomials to a bounded vector seeing expansion in the independent variables remains open.

## Assessment history

### Decision integrated-positive-expansion

| Field | Value |
| --- | --- |
| date | 2026-12-15T18:06 |
| status | proved |
| reason | The pair height at the first crossing is bounded independently of the size of the visible mass. Pointwise domination extends the interval on which the average is controlled, and local descriptions prevent the integer averages from crossing the resulting gap. The numerical size of the bound is undetermined. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The full positive moment theorem, [one vector in a positive definite metric](#matrix) and [the uniform comparison lemma](#comparison), with all hypotheses in (1)–(5). |
| argument | [Matrix](#matrix) | The rational metric, all moments in (3), visibility, the rate bound, (4), spanning families and coordinate vectors. |
| argument | [Comparison](#comparison) | Pair height, integrability, both implications concerning zero excess and precisely the uniform threshold in (5). |
| argument | [One-variable proof of (5)](#comparison) | The [proof on one circle](#one-variable), including the use of (6), the eventual relations and the lower bound for the neighborhood mass. |
| argument | [Specialization](#specialization) | Nonzero specializations, both Lawton limits, the independent variable, the diagonal choice, strict threshold and every dimension. |
| argument | [First crossing](#crossing) | Finiteness, divergence, index choice, both inequalities for the denominator, uniform height, small excess and (7). |
| argument | [Integer interval](#interval) | Constant coefficients, (8), countable additivity, the Poisson moments, total variation and the exact translated signed window. |
| argument | [Moving averages](#averages) | Compact countable set, both estimates in (9), all centers, floors, endpoint bounds and contradiction at the first omitted value crossed. |
| argument | [Spectral argument](#spectral) | Similarity, measurable projections and measures, integrability, doubled rates, weights, determinant multiplicities and spanning alternative. |
| argument | [Inputs and transfer](#scope) | Provenance, prior review limits, the published IL13 comparison on p. 759, trace metric, arithmetic observation and remaining transfer. |
| dependency | [C147 v199 pair estimate](Yin_C_G0147_v199.md#height) | The identity and (2) for arbitrary nonzero integral pairs with bounded height, including unreduced presentations. |
| dependency | [Analytic denominator](Yin_C_G0147_v199.md#separation) | Poisson majorization, real coefficients, energy two and first surviving integer coefficient. |
| dependency | [Rounding](Yin_C_G0147_v199.md#entropy) | The variance and fourth moment bounds, zero variance and the parameter order in (4)–(5). |
| dependency | [Shifts](Yin_C_G0147_v199.md#supports) | Uniform size in (6), cutoff recursion (7) and the band of small energy. |
| dependency | [Exact relation](Yin_C_G0147_v199.md#collision) | Strict entropy deficit, restored tails, both nonzero differences and the length bound independent of exponent locations. |
| dependency | [Pair selection](Yin_C_G0147_v199.md#decision-bounded-pair-height) | Selection of the proof of (2) and R1473 only. |
| dependency | [C147 v183 signed statement](Yin_C_G0147_v183.md#form) | One uniform integer bound at each integer variation budget, strict tolerance and the number, coefficients and agreement of terms. |
| dependency | [Finite formulation](Yin_C_G0147_v183.md#search) | Atomic lists for the four positive parts, first-order schemes, existence of a uniform signed numeral and ordinary interpretation. |
| dependency | [Integer data](Yin_C_G0147_v183.md#integer) | Gram limits, external group, internal cosets, induction on windows, size and simultaneous agreement in the signed case. |
| dependency | [Signed selection](Yin_C_G0147_v183.md#decision-computable-moment-descriptions) | The signed finite assertion and its selected review, excluding the positive extension and rational applications. |
| dependency | [C934 v1 scalar proof](Yin_C_G0934_v1.md#scalar) | Null sets, logarithmic integrability, nonnegative integral-polynomial measure, trace recurrence and reciprocal quadratic formula only. |
| dependency | [C934 v3 root continuity](Yin_C_G0934_v3.md#proof) | Disjoint disks, strict boundary comparison and preservation of the multiset with multiplicities for fixed degree. |
| dependency | [Mahler measure](../audits/literature/Den09/Yin_U001.md#mahler-measure) | Haar probability, natural logarithms, monomial invariance and one-variable root formula, including boundary zeros. |
| dependency | [Boundary zeros](../audits/literature/Hay59/Yin_U001.md#hay59-u001) | Part I, §1.2, (1.2) with zeros at the center removed by monomials. |
| dependency | [Root product](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization) | Leading factor, multiplicities and unnormalized total logarithm. |
| dependency | [Lawton statement](../audits/literature/Den09/Yin_U002.md#specializations-and-remaining-source-reports) | Theorem 14 for fixed Laurent polynomials including zeros and the supremum norm of integral relations. |
| dependency | [Real spectral statement](../audits/literature/Bin22/Yin_U001.md#bin22-u001) | The recorded symmetric case and the source locator for the complex case. |
| dependency | [Hermitian spectral theorem](../literature/pdf/Bin22.pdf#page=1) | Direct check of the lecture dated 27 October 2022, §1, p. 1, unitary diagonalization and real eigenvalues. |
| dependency | [Disk counts](../audits/literature/Sha23/Yin_U001.md#rouche-disk) | Corollary 7.44, pp. 83–84, strict boundary comparison counting all multiplicities. |
| dependency | [Trace convention](Yin_C_G0043_v2.md#chebyshev-damping-reuse-and-source-scope) | Nat26, DLMF 18.5.1, the first-kind normalization only. |
| dependency | [Monotone convergence](../literature/pdf/Tao11--author-preliminary.pdf#page=123) | Author preliminary version, Theorem 1.4.44, p. 107, approximation of the positive moment integrands. |
| dependency | [Dominated convergence](../literature/pdf/Tao11--author-preliminary.pdf#page=127) | Theorem 1.4.49, p. 111, complex measures averaged under integrable bounds. |
| dependency | [Tonelli](../literature/pdf/Tao11--author-preliminary.pdf#page=216) | Theorem 1.7.15, pp. 200–201, nonnegative parts on finite Borel product spaces. |
| dependency | [Fubini](../literature/pdf/Tao11--author-preliminary.pdf#page=220) | Theorem 1.7.21, pp. 204–205, absolutely integrable logarithms on completed probability spaces. |
| support | [R1473](../audits/reviews/Yin_R_G1473_v1.md#finding) | Independent check through the short presentation, compared at the mathematical passages without assuming identical historical bytes. |
| support | [R1445](../audits/reviews/Yin_R_G1445_v1.md#finding) | Independent coverage of the signed part of v183 and the group interface with v174. |
| support | [Earlier averaged moments](Yin_C_G0934_v3.md#moments) | Borel strata, projection weights and averaging as a precedent only. |
| support | [C917 v221](Yin_C_G0917_v221.md#spectral) | Spectral weights and even trace powers as precedent only. |
| support | [C917 v224 interval comparison](Yin_C_G0917_v224.md#sliding) | Translation and local residue descriptions as motivation only. |
| support | [C227 trace metric](Yin_C_G0227_v1.md#neutral-rational-symmetric-realization) | Trace form of multiplication in the power basis and its positivity for squarefree totally real polynomials. |
| support | [C910 v16 rank test](Yin_C_G0910_v16.md#statement) | Hypotheses and scope of the denominator example for deficient observations of reciprocal inputs. |
| support | [Bibliography and IL13](../literature/references.bib) | Source keys and IL13 publication identity for the linked p. 759 abstract and Theorem 1.1 in the comparison above. |
| review | [R1938](../audits/reviews/Yin_R_G1938_v1.md#finding) | Independent whole-proof review of (1)–(9) including a direct check of the pair estimate in the current C147 v199. The heading over the proof on one circle was renamed after review to disambiguate its anchor, with the argument unchanged. |

## Current assessment

[Selected decision](#decision-integrated-positive-expansion)
