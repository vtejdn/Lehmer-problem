---
author: Yin
---

# Equal positive sums when the two sides use separate exponents

<a id="origin"></a>
## How much of the exclusion can be imposed?

On 30 December 2026 UTC I continued [the comparison in S67](../strategies/Yin_S_G0067.md#comparison) for Sheng Yin under [the individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) of [Lehmer's problem](../tasks/Yin_T_G0002_v1.md#contract).
The delegate who proved the [signed count](Yin_C_G0990_v1.md#statement) suggested using the last coordinate of a column to balance signs and obtain a positive count for two sets.
For any fixed number of sets I use the resulting count at each common value to impose disjointness between two sides.
There is even room to forbid a sparse list of pairs of exponents.
I also bound the number of exponents still used more than once within either side.

<a id="statement"></a>
## Two sides of arbitrary fixed sizes

Take [shrinking strict records](Yin_C_G0933_v35.md#records) and the [lengths of v1](Yin_C_G0990_v1.md#statement).
Thus \(\alpha\) has monic irreducible reciprocal minimal polynomial \(P\) of degree \(d\to\infty\), with total logarithmic Mahler measure \(\mu=m(P)\to0^+\).
Write \(I=\{0,\ldots,n-1\}\) with \(n\ge d\), \(a=n\mu\to\infty\) and \(d\log(2n)=o(a)\).
All logarithms are natural.
Fix \(r\ge2\) and take positive integer \(L\) with \(L/a\to\lambda>0\), without a parity condition.
Take \(rL\) independent uniform labels \(J_{i,l}\) on \(I\) and set
\[
 Y_i=\sum_{l=1}^L\alpha^{J_{i,l}},\qquad E=\{Y_1=\cdots=Y_r\},\qquad
 s=\frac{r\lambda}{r-1},\quad \theta=\min(1,s),\quad C=(r-1)F(s),
\]
where \(F(x)=x(1-\log x)\) for \(0<x\le1\) and \(F(x)=1\) for \(x\ge1\).
Let \(W\) require all labels to be below \(m=\lfloor\theta n\rfloor\).

Let \(H\subseteq I^2\) be any symmetric relation containing the diagonal with \(\mu|H|/n\to0\).
Let \(B\subseteq I\) have size \(o(n)\).
Split the \(r\) groups into two fixed nonempty sides.
Let \(D\) require the following conditions.

- No label lies in \(B\).
- Any two distinct slots of one group have labels unrelated by \(H\).
- Any two slots from opposite sides have labels unrelated by \(H\).

Then
\[
           \log\Pr(E\cap D\cap W)=-Ca+o(a),\qquad
           \log\Pr(E)=-Ca+o(a).                                      \tag{1}
\]
The smallest possible exponential rate of the number of common values attaining (1) is \(\theta\).
More precisely for fixed \(0<\eta<\theta\), some \(c=c(r,\lambda,\eta)>0\) gives
\[
       \Pr(E,\ Y_1\in T)\le e^{-(C+c)a}
         \quad\text{for all } |T|\le e^{(\theta-\eta)a}              \tag{2}
\]
eventually.
There are sets of size \(\exp(\theta a+o(a))\) carrying the whole event \(E\cap D\cap W\).

For any symmetric \(H'\supseteq\{(j,j):j\in I\}\) put \(w=\mu |H'|/n\), and assume \(w\to0\).
Let \(V(H')\) be the smallest number of slots whose deletion leaves no pair of distinct slots with labels related by \(H'\), including pairs on the same side.
For every fixed \(\varepsilon>0\),
\[
       \Pr\left(E,\ V(H')>\frac{\varepsilon a}{\log(1/w)}\right)
                    \le e^{-(C+c')a}                                  \tag{3}
\]
eventually for some \(c'=c'(r,\lambda,\varepsilon)>0\).
In particular (1) can be attained with \(o(a/\log(1/\mu))\) repetitions beyond the first occurrences of labels and \(V(H)=o(a/\log(n/(\mu|H|)))\).
These conclusions restrict the original configurations.
Deleting the slots need not preserve equality.

The same \(H\) and \(B\) can be used in the [signed theorem of v1](Yin_C_G0990_v1.md#statement), even with unequal even lengths there.
In that theorem one may require avoidance of \(B\) and forbid \(H\) between **all** distinct slots without changing the exponential rates.

<a id="upper"></a>
## Positive sums and small sets of targets

Write \(v_j\) for the coordinates of \(\alpha^j\) in the integer power basis, \(e(x)=\exp(2\pi\mathrm i x)\) and
\[
  \phi(x)=n^{-1}\sum_{j\in I} e(v_j^{\mathsf T}x)
             \qquad(x\in\mathbb T^d).
\]
Use Haar probability on \(\mathbb T^d=(\mathbb R/\mathbb Z)^d\).
For every real \(u\), expansion into characters gives
\[
  \int\exp\big(a\operatorname{Re}(e(u)\phi(x))\big)\,dx
   \le \int\exp\big(a\operatorname{Re}\phi(x)\big)\,dx=\exp(o(a)).
\]
Indeed, in the absolutely convergent exponential series take absolute values of the terms of frequency zero and use [the critical pressure estimate](Yin_C_G0933_v136.md#statement).
On a uniform grid of \(\lceil a\rceil\) values of \(u\) modulo one, the largest rotated real part differs from \(|\phi(x)|\) by \(O(a^{-2})\).
Thus \(\int\exp(a|\phi|)=\exp(o(a))\), by summing the bounds.
As in [the moment argument in v1](Yin_C_G0990_v1.md#upper), for \(b/a\to u>0\),
\[
        \int|\phi|^b\le\exp(-aF(u)+o(a)) .                             \tag{4}
\]
This follows by maximizing \(y^b e^{-ay}\) over \(0\le y\le1\).

The probability of \(r\) equal positive sums of independent uniform labels, with lengths \(L_i=L+o(a)\) and arbitrary fixed offsets in the order \(\mathbb Z[\alpha]\), is at most \(\exp(-Ca+o(a))\).
Indeed the Fourier integral has a phase from the offsets and factors \(\phi(x_i)^{L_i}\), where \(\sum_i x_i=0\) and omitting any one variable gives independent Haar variables.
Taking absolute values and applying Hölder with weight \(1/r\) to each product omitting one variable bounds the integral by
\[
           \prod_i \left(\int |\phi|^{rL_i/(r-1)}\right)^{(r-1)/r}.
\]
Equation (4) gives the bound, uniformly in the offsets and in lengths differing from \(L\) by at most any chosen \(o(a)\).

The [ordered mass argument in v1](Yin_C_G0990_v1.md#targets) now proves (2).
There the only bound needed for the single-sum characteristic function \(\phi^L\) in (7) of v1 is (4), which uses the modulus and permits every such \(L\).
The positive sums using only the prefix below \(m\) have at most \((8L)^d\exp(m\mu)\) possible values by [the same embedding count](Yin_C_G0933_v88.md#cells).
Here \(L=O(n)\), so the logarithm is at most \(\theta a+o(a)\).
Together with (1) and (2) this will give the attainment assertion.

<a id="deletion"></a>
## The slots needed to cover all remaining conflicts

On the slots draw an edge for each pair with labels related by \(H'\).
The endpoints of any maximal matching cover every edge.
Thus the event in (3) requires a matching of size at least \(b=\lceil \varepsilon a/(2\log(1/w))\rceil\).
We have \(b=o(a)\) and \(\log(1/w)=o(a)\), since \(w\ge\mu=a/n\) and \(\log n=o(a)\).
There are at most \((rL)^{2b}/b!\) possible matchings of this size.
Each specified matching has probability \((|H'|/n^2)^b\), since the labels on the \(2b\) slots are independent.
Condition on their values.
The remaining independent labels must solve the equations with fixed offsets just estimated, with at most \(2b\) slots removed.
Consequently the left side in (3) is at most
\[
             \exp(-Ca+o(a))
              \left(\frac{e(rL)^2 |H'|}{b n^2}\right)^b .
\]
Here \(e\) without argument denotes the base of natural logarithms and we used \(b!\ge(b/e)^b\).
The parenthesis is \(O_{r,\lambda,\varepsilon}(w\log(1/w))\).
Its \(b\)-th power is at most \(\exp(-\varepsilon a/2+o(a))\), proving (3).
Use both \(H'=H\) and \(H'\) equal to the diagonal, for which \(V(H')\) counts the repetitions.
For every fixed \(\varepsilon>0\), the two bad events together are exponentially smaller than (1).
Taking \(\varepsilon\) to zero sufficiently slowly gives both little-oh bounds simultaneously.

<a id="graphs"></a>
## Excluding a sparse relation in a product of real functions

Here is the estimate needed for the lower bound.
For a symmetric relation \(H_0\) on \(I\) with at most \(\Delta\) neighbors per label, take \(K\) independent uniform labels \(J_b\) in \(I\), one per slot \(b\) of a set \(A\).
Suppose \(K\Delta/n\to0\).
Take real functions \(|g_b|\le1\) on \(I\) with respective means \(u_b\).
For \(U\subseteq A\) write
\[
 R(U)=\mathbb E\left[\prod_{b\in U}g_b(J_b)
       \prod_{\{b,c\}\subseteq U,\ b\ne c}
          (1-\mathbf1_{H_0}(J_b,J_c))\right],
\]
where the second product uses each unordered pair once.
With \(R(\varnothing)=1\), for each fixed \(0<\delta<1\) we have
\[
 \begin{aligned}
 |R(A)|&\le \exp(O_\delta(K^2\Delta/n))\prod_{b\in A}\max(\delta,|u_b|),\\
 R(A)&\ge \exp(-O_\delta(K^2\Delta/n))\prod_{b\in A}u_b
                                      &&\text{if every }u_b\ge\delta .
 \end{aligned}                                                         \tag{5}
\]
To extend [the exclusion estimate for repeated labels](Yin_C_G0990_v1.md#injections), expand the second product over graphs and group by the connected component of a specified slot \(h\in U\).
Independence gives
\[
  R(U)=\sum_{h\in T\subseteq U} c(T)R(U\setminus T),\qquad c(\{h\})=u_h.
\]
On \(T\), the coefficient \(c(T)\) is the expectation of the product of the functions times the alternating sum over connected spanning subgraphs of the graph of related pairs, with sign \((-1)^{\#\text{edges}}\).

For each fixed graph this alternating sum has modulus at most the number of its spanning trees.
To see this, order its edges.
In each connected spanning subgraph toggle the first edge of the full graph whose endpoints are connected in the subgraph by strictly earlier edges, if such an edge exists.
The condition does not depend on the presence of the toggled edge, earlier conditions are unchanged and connectivity is preserved.
The paired terms cancel.
Each unpaired subgraph is a tree, because the last edge of any cycle would permit a toggle.

For \(|T|=j+1\ge2\), there are at most \((j+1)^j\) possible trees by recording the parent of each vertex other than \(h\) with root \(h\).
Along any such tree, expose parents before their children.
The probability that all edges occur is at most \((\Delta/n)^j\), so
\[
     \sum_{\substack{h\in T\subseteq U\\ |T|=j+1}}|c(T)|
      \le\frac{K^j}{j!}(j+1)^j(\Delta/n)^j
      \le (2eK\Delta/n)^j.
\]
Set \(\rho=\delta^{-1}\sum_{j\ge1}(4eK\Delta/(n\delta))^j=O_\delta(K\Delta/n)\).
Induction using the recurrence gives the first inequality of (5) with factor \((1+\rho)^K\).
Indeed after normalization by \(\prod_{b\in U}\max(\delta,|u_b|)\), the absolute singleton coefficient is at most one, the other absolute coefficients sum to at most \(\rho\), and the smaller normalized products cost at most \((1+\rho)^{|U|-1}\).

When all means are at least \(\delta\), induction gives
\[
 R(U)\ge (1-\rho)u_h R(U\setminus\{h\})
          \ge(\delta/2) R(U\setminus\{h\})>0
\]
for each nonempty \(U\) and \(h\in U\), once \(\rho\le1/2\).
Indeed for \(|T|=j+1>1\), removing its \(j\) other slots one after the next bounds \(R(U\setminus T)/R(U\setminus\{h\})\) by \((2/\delta)^j\) by induction.
The terms other than the singleton therefore cost at most \(\rho\) times the singleton term.
Multiplication proves the second inequality of (5).

<a id="signed"></a>
## Application to signed sums

Put \(v=\mu |H|/n\), enlarge \(B\) by all labels with more than \(\sqrt v/\mu\) neighbors, and call the result \(B_0\).
The number added is at most \(n\sqrt v=o(n)\).
Retain in \(H_0\) just pairs of \(H\) outside \(B_0\) in both coordinates, so (5) applies at \(K=O(a)\) with error in the exponent \(o(a)\).
All functions used below vanish on \(B_0\).

For [the signed lower bound of v1](Yin_C_G0990_v1.md#lower), keep every prefix there and multiply every cosine with its prefix indicator by \(\mathbf1_{I\setminus B_0}\).
This changes each mean by at most \(|B_0|/n=o(1)\).
Equation (5) gives the same control of the integral as in that proof.
On the product of ellipsoids each mean still tends to the corresponding positive prefix fraction, so the lower bound changes by a factor \(\exp(o(a))\) at most.
Off the ellipsoids the integrand is nonnegative when all means have modulus at least \(\delta\), by flipping the sign of each function with negative mean and using even lengths.
Where some modulus is smaller, the first inequality of (5) gives the same negligible upper bound with \(\delta\) chosen there.
The upper bounds and the count of possible targets require no change.
If conditioning on the stronger exclusion in place of distinctness in v1, its probability is \(\exp(o(a))\), by (5) with every function equal to \(\mathbf1_{I\setminus B_0}\) on the full interval.
This proves the signed assertion.

<a id="pair"></a>
## Two positive sums on the prefix

Draw an ordered word of length \(L\) with independent labels uniform on \(\{0,\ldots,m-1\}\).
Call it good when it avoids \(B\) and no two of its slots are related by \(H\).
For \(z\in\mathbb Z[\alpha]\) let \(p_z\) be the probability of a good word of sum \(z\).
Let \(g_z\) be the probability for two independent such draws that both are good of sum \(z\) and have no related pair between the two words.
Then
\[
          \sum_z g_z\ge\exp(-\theta a-o(a)).                          \tag{6}
\]
To see this take \(2L\) slots on \(I\) with independent fair signs and require the signed sum of the augmented columns \((v_j,1)\) to vanish.
Require every label to be below \(m\), to avoid \(B_0\) and to have no related pair with any other slot.
By orthogonality the probability is the integral of \(R(A)\) over \(x\in\mathbb T^d\), \(y\in\mathbb T\) with all \(2L\) functions
\[
             \mathbf1_{\{j<m,\ j\notin B_0\}}
                     \cos(2\pi(v_j^{\mathsf T}x+y)).
\]
For \(x\) in the [prefix ellipsoid of C987 v1](Yin_C_G0987_v1.md#records), take a representative with \(\sum_{j<m}(v_j^{\mathsf T}x)^2\le1/16\) and use \(|y|\le1/(4\sqrt m)\).
Here \(m\ge d\) eventually and the product set has measure at least \(\exp(-\theta a-o(a))\), since \(d\log(2n)=o(a)\).
The norm of the vector of the \(m\) shifted forms is at most \(1/2\), so the common mean tends uniformly to \(\theta\).
For \(0<\delta<\theta\) with \(2\lambda\log(\theta/\delta)>\theta\), (5) gives a lower bound
\[
           (m/n)^{2L}\exp(-\theta a-o(a))
\]
for the integral on this set.
The rest where the modulus of the mean is at least \(\delta\) contributes nonnegatively since \(2L\) is even.
The absolute contribution where it is smaller is at most \(\delta^{2L}\exp(o(a))\), exponentially negligible by the choice of \(\delta\).

The last coordinate forces exactly \(L\) signs of each kind.
For any such sign pattern, conditioning on the prefix costs \((m/n)^{2L}\) in probability and grouping the slots by sign gives a pair counted in (6).
Thus the full integral is at most \((m/n)^{2L}\sum_z g_z\), as \(B\subseteq B_0\).
This proves (6).

In the other direction
\[
          \sum_z g_z\le\sum_z p_z^2\le\exp(-\theta a+o(a)).            \tag{7}
\]
Indeed the second sum is bounded by the unrestricted probability for two equal sums on the prefix.
Apply (4) at length \(m\) in place of \(n\), with \(b=2L\) and \(2L/(m\mu)\to 2\lambda/\theta\ge1\).
The prefix satisfies the same hypotheses as the whole interval.

<a id="sides"></a>
## Passing from two words to two sides

Let the side sizes be \(u,v\) with \(u+v=r\).
For a target with \(p_z>0\), use the conditional distribution of one good word of sum \(z\).
The probability that two independent draws are compatible, meaning they have no related pair between them, is \(d_z=g_z/p_z^2\).
For \(r\) independent draws the probability of compatibility across the two sides is at least \(d_z^{uv}\).
Indeed condition on the first \(u\) draws and let \(b\) be the conditional probability that a fresh draw is compatible with all of them.
The desired probability is \(\mathbb E b^v\ge(\mathbb E b)^v\).
Conditioning first on the fresh draw instead shows \(\mathbb E b\ge d_z^u\) by convexity.

By (6) and (7), with \(A_2=\sum_z p_z^2\),
\[
 \sum_{p_z>0} p_z^2 d_z^{uv}
       \ge A_2\left(\frac{\sum_z g_z}{A_2}\right)^{uv}
       \ge\exp(-\theta a-o(a)).
\]
There are at most \(\exp(\theta a+o(a))\) possible targets on this prefix.
Since \(d_z\le1\), the sum of the probabilities for two sides, with the common value unspecified, is bounded below by
\[
  \sum_{p_z>0} p_z^r d_z^{uv}
   \ \ge\ \sum_{p_z>0} (p_z^2 d_z^{uv})^{r/2}
   \ \ge\ \exp(-(r-1)\theta a-o(a))
\]
by convexity.
Returning to the original uniform draws multiplies this bound by \((m/n)^{rL}\).
The identity \(C=(r-1)\theta-r\lambda\log\theta\) proves (1).

For \(r=2\) this gives full disjointness with positive signs.
When \(r\ge3\), the compatibility estimate used only the individual edge probability in each target class.
Even an edge probability \(1/2\) is compatible with no triangles in an abstract graph, as shown by two equal classes joined across the split and no edges within either class.
Additional information on the target classes would be needed to make this last argument enforce all pairs.

## Assessment history

### Decision sides

| Field | Value |
| --- | --- |
| date | 2026-12-30T00:51 |
| status | proved |
| reason | I accept (1)–(3) and the signed extension after independent review. The extra coordinate enforces equal positive lengths for the pair, and the graph estimate applies to both uses of real functions. I checked the tree estimate against [Sokal, Proposition 4.1](../audits/literature/Sok01/readme.md#trees) at weight \(-1\) and the compatibility inequality against [Conlon, Fox and Sudakov, Theorem 1.2](../audits/literature/CFS10/readme.md#complete) for \(K_{u,v}\). Conditional on a target the good words have the uniform law and form a simple graph under compatibility. These citations identify established results proved directly in this argument. |

| Relation | Target | Scope |
| --- | --- | --- |
| argument | [Origin](#origin) | The stated question and its connection to the signed count. |
| statement | [Statement](#statement) | All fixed side sizes, length ratios, sequences of relations and forbidden sets, (1)–(3) and the signed extension. |
| argument | [Upper estimates](#upper) | Phase rotation, grid, (4), offsets, uniform length windows, ordered masses and support size. |
| argument | [Deletion](#deletion) | Cover by matching endpoints, conditioning, exponential saving and simultaneous little-oh restrictions. |
| argument | [Graph expansion](#graphs) | Both estimates in (5), the component recurrence, cancellation and induction for real functions. |
| argument | [Signed sums](#signed) | Trimming, arbitrary even lengths at the stated scales, exceptional set and conditional probability. |
| argument | [Positive pair](#pair) | The shifted ellipsoid, balanced signs, prefix normalization and both bounds (6) and (7). |
| argument | [Two sides](#sides) | All convexity steps, target weights, restoration of the prefix cost and triangle obstruction. |
| dependency | [Signed statement](Yin_C_G0990_v1.md#statement) | Length hypotheses, prefixes, cost, conditioning and conclusions for equal lengths. |
| dependency | [Signed upper bound](Yin_C_G0990_v1.md#upper) | Moment optimization and the Haar law under coordinate omission. |
| support | [Injections](Yin_C_G0990_v1.md#injections) | Diagonal comparison and normalization in (5). |
| dependency | [Signed lower bound](Yin_C_G0990_v1.md#lower) | Free variables, shortest prefix, signs, threshold and cost identity. |
| dependency | [Common targets](Yin_C_G0990_v1.md#targets) | Equation (7), decreasing masses, derivative and set size at the optimum. |
| dependency | [Records](Yin_C_G0933_v35.md#records) | Strict minima, irreducibility, unit condition and eventual reciprocity. |
| dependency | [Critical pressure](Yin_C_G0933_v136.md#statement) | Monic inputs, total measure, critical intensity and every finite length. |
| dependency | [Embedding count](Yin_C_G0933_v88.md#cells) | Separation and cell counts with the radii of prefix sums. |
| dependency | [Prefix ellipsoid](Yin_C_G0987_v1.md#records) | Column convention, projection and volume at lengths at least the degree. |
| review | [R2800](../audits/reviews/Yin_R_G2800_v1.md#finding) | Independent review of the positive and signed bounds, the two elementary graph arguments, the hypothesis checks and the distinction between excluding and deleting slots. |

## Current assessment

[Selected decision](#decision-sides)
