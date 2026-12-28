---
author: Yin
---

# A positive integer Laurent polynomial need not dominate a small integer square

<a id="statement"></a>
## The uniform supply question

On 28 December 2026 UTC I investigated the [supply question](../strategies/Yin_S_G0042.md#supply) in working draft D91 as a delegate for Sheng Yin under the [individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) of the [common Lehmer contract](../tasks/Yin_T_G0002_v1.md#contract).
The [pole bound](Yin_C_G0147_v288.md#poles) explains the interest in even one integral Laurent polynomial \(A\) satisfying \(|A|^2\le BP\) on the circle when \(P=z^{-g}P_0>0\) and \(P_0\nmid A\).
Here I test whether positivity and the arithmetic type of \(P_0\) suffice without a smallness assumption on its total logarithmic Mahler measure.

**Claim.**
There is an absolute \(c>0\) and a sequence of monic irreducible reciprocal \(P_0\in\mathbb Z[z]\) of degrees \(2g\) with constant term one, \(P=z^{-g}P_0>0\) on the circle and \(m(P_0)\to\infty\), such that
\[
        \max_{|z|=1}\frac{|A(z)|^2}{P(z)}>M(P_0)^c
       \qquad(0\ne A\in\mathbb Z[z,z^{-1}]).                         \tag{1}
\]
Here \(M=\exp m\) denotes total Mahler measure.
There is no bound on the span of \(A\), and (1) even includes multiples of \(P_0\).
In particular a uniform supply argument must use further information on the inputs.
This construction makes no assertion about supply when \(m(P_0)\to0\).

I first work on a torus with independent variables.
At certain zeros of its symbol, the derivative of a dominated polynomial must vanish by a lower bound for integer vectors in a quadratic form.
The key step is to turn this local information into a support bound, since the first derivative could vanish at all those points for unrelated reasons.
I then pass to one variable using tests against nonnegative trigonometric polynomials.

<a id="sparse"></a>
## Sparse Laurent polynomials on triples of phases

Let \(N\) tend to infinity through multiples of three.
Take any finite number of groups of \(N\) circle variables \(u_{ij}\), with \(i\) indexing a group and \(1\le j\le N\).
Write \(\omega=\exp(2\pi i/3)\).
In each group partition the indices into triples in any order.
On each ordered triple substitute
\[
                             t,\quad\omega t,\quad\omega^2t,         \tag{2}
\]
with an independent circle variable \(t\) for each triple, including across groups.

For all sufficiently large \(N\) a nonzero complex Laurent polynomial \(Q\) in the \(u_{ij}\) has the following properties, with \(s=\#\operatorname{supp}Q\).

* If \(s\le N^{1/2}\), then \(Q\) cannot vanish under every substitution (2).
* If \(s\le N^{6/5}\), then \(Q\) and all the derivatives \(u_{ij}\partial Q/\partial u_{ij}\) cannot vanish simultaneously under every substitution (2).

The thresholds are uniform in the number of groups.
Any further variables left free may be treated as parameters by fixing their values so that the polynomial is nonzero.

<a id="collision"></a>
### Random partitions and collisions

Take independent uniform random partitions of the groups into triples.
Two exponents give the same character in the \(t\)'s exactly when their difference has sum zero on every triple.
For a nonzero difference vector \(\delta\), this event has probability \(2/(N-1)\) if
\(\delta=h(e_p-e_q)\) with \(h\ne0\) and \(p,q\) in one group, using single indices for the coordinates.
In every other case its probability is \(O(N^{-2})\), with an absolute constant.

Indeed, in any group with a single nonzero entry the event is impossible.
In a group with two nonzero entries they must be opposite and belong to the same triple, giving the stated probability in the one-group case and a bound \(O(N^{-2})\) when two groups have this requirement.
It suffices by independence to prove the \(O(N^{-2})\) estimate in one group with \(l\ge3\) nonzero entries.
When \(l=3\) the three entries must form a single triple, of probability \(1/\binom{N-1}{2}\).
For \(4\le l\le6\), reveal the triple containing one nonzero entry and then one containing a remaining nonzero entry.
Each must meet another nonzero entry, with conditional probability \(O(1/N)\) at each step.

For \(7\le l\le C\log N\) one can reveal three such triples successively.
Their joint probability of meeting the condition is at most \(O((\log N/N)^3)\) for fixed \(C\).
For larger \(l\) select a sign occurring at least \(l/2\) times among the nonzero entries.
At each of the first \(\lfloor l/12\rfloor\) steps there remains an index of this sign in the unexposed set.
Reveal its triple.
At most \(N/2\) entries have the opposite sign, while at least \(3N/4\) indices remain before the step.
For sufficiently large \(N\) both partners avoid the opposite sign with conditional probability at least \(1/16\), precluding zero sum.
Thus the event has probability at most \((15/16)^{\lfloor l/12\rfloor}\), which is \(O(N^{-2})\) for a sufficiently large absolute \(C\).
This proves the collision estimates.
Fixing a support point and taking a union bound over the others proves the first assertion.

<a id="directions"></a>
### Counting lines with three support points

For the second assertion let \(S\) be the support.
Consider the graph on the coordinates whose edges \(\{p,q\}\) are the directions \(e_p-e_q\) of lines containing at least three points of \(S\).
There are at most \(s\) edges.
Indeed, on such a line \(x+t(e_p-e_q)\) the matrix
\[
               (x+t(e_p-e_q))(x+t(e_p-e_q))^\top
\]
has quadratic coefficient \((e_p-e_q)(e_p-e_q)^\top\).
By interpolation at three distinct parameters this coefficient lies in the span of \(yy^\top\) for \(y\in S\).
The coefficient matrices are independent by their off-diagonal entries.

The edges split into at most \(\lceil\sqrt{2s}\rceil\) forests.
Every nonempty subgraph has a vertex of degree at most \(\sqrt{2s}\), since minimum degree \(d\) requires at least \(d(d+1)/2\) edges.
Remove such vertices successively, directing each remaining incident edge away from the removed vertex and giving those edges distinct colors at that step.
Each color is a forest since the earliest removed vertex of a cycle would have two outgoing edges of that color.
The directions in a forest are independent, as one sees by removing leaves.

For any independent set of directions, the number of incidences of points of \(S\) with directions in which they have another point on the same line is at most \(s\log_2 s\).
Complete those directions to a basis and take the coordinates \(Y_j\) of a uniform random point of \(S\) in it.
The entropy in bits of \(Y_j\) conditioned on all other coordinates is the expected binary logarithm of the number of points on that coordinate line.
It therefore bounds the probability of such an incidence.
By concavity each such conditional entropy is at most the entropy conditioned only on the preceding coordinates.
The [entropy chain rule](../audits/literature/MT10/readme.md#edition) sums these latter entropies to the joint entropy \(\log_2 s\).
Consequently one can fix \(x\in S\) having only \(O(\sqrt s\log(2s))\) directions of the form \(e_p-e_q\) on which the line through \(x\) contains at least three support points.

<a id="triangle"></a>
### The coefficient of one projected character

With probability \(1-O(s/N^2+\sqrt s\log(2s)/N)\), every other support point colliding with \(x\) has difference \(h(e_p-e_q)\) from \(x\) and is the only other point of its line in \(S\).
This follows from the collision estimates and the choice of \(x\).
Consider the simple graph with at most \(s\) edges given by all such two-point lines through \(x\) with \(p,q\) in one group, before taking the random partition.
It has \(O(s^{3/2})\) triangles.
For example, orient by successive removal as above and count each triangle at its earliest vertex, using the bound on outdegree and the sum of all outdegrees.
For all three edges of a triangle to collide, its three vertices must form a triple, of probability \(1/\binom{N-1}{2}\).
The probability of any such triangle is \(O(s^{3/2}/N^2)\).
All the error bounds tend to zero uniformly for \(s\le N^{6/5}\).

Fix a partition avoiding both failures.
The colliding edges form a forest since each is inside a triple and there is no triangle.
In the projected character of \(x\), denote the contributions of the original monomials by \(c_y\) for the colliding points \(y\), including \(x\).
Each \(c_y\ne0\), since (2) only multiplies an original coefficient by a root of unity.
If the polynomial and its indicated derivatives vanished, then
\[
                \sum_y c_y=0,\qquad
                \sum_{y\ne x} c_y(y-x)=0
\]
by subtracting \(x\) times the first equation from the vector of derivative equations.
The differences are nonzero multiples of distinct forest directions and hence independent.
This forces all \(c_y=0\), proving the second assertion.

<a id="form"></a>
## An integral quadratic form for the derivatives

Take the [Newman–Taussky circulant](Yin_C_G0345_v918.md#matrix) \(C\) of first row
\((2,1,0,-1,-1,-1,0,1)\), indexed from zero.
Both \(C\) and \(C^{-1}\) are integral positive definite with diagonal two.
For an integer \(r\ge2\) take \(H=C^{\otimes r}\) of size \(d=8^r\).
Then
\[
       x^*H^{-1}x\ge 2^r
              \qquad(0\ne x\in\mathbb Z[\omega]^d).                 \tag{3}
\]
Over the integers the base minimum is two since the form of \(C^{-1}\) is positive and even.
For the induction tensor one copy of this lattice with the previous tensor power, rescaling each factor to minimum length one.
Every tensor has matrix rank at most eight in this splitting.
The [tensor estimate](Yin_C_G0904_v296.md#lattice) gives squared norm at least one for every nonzero tensor, since \(j(3/4)^{j-1}\ge1\) for \(1\le j\le8\).
Restoring scale proves the integer estimate.
For \(x=a+\omega b\) the left side is half the sum of the three integer quadratic values on \(a,b,a-b\), of which at least two are nonzero.
This proves (3).

Use the coordinate vectors \(p,q\) at the words \(0^r,1^r\), respectively.
Let \(\alpha=(0,1,\ldots,1)\) and \(\beta=(1,0,\ldots,0)\), and let \(h=e_\alpha+e_\beta\).
The diagonal of \(H\) is \(2^r\) and the pairing of complementary binary words equals one.
Every pairing of a mixed binary word with a constant binary word is even.
Hence
\[
 p^\top Hq=1,\qquad h^\top Hh\equiv2\pmod4,\qquad
 h^\top Hp\equiv h^\top Hq\equiv0\pmod2.                           \tag{4}
\]
Take \(R\) with column \(h\) at \(\alpha\) and columns \(2e_j\) elsewhere.
Thus \(2R^{-1}\) is integral by first replacing \(e_\alpha\) by \(h\) in the standard basis and then scaling the other vectors by two.

<a id="symbol"></a>
## A nonnegative symbol on the torus

Put
\[
             k=100r,\qquad N=2^k-1,\qquad B=2^r/72.
\]
Then \(N\) is odd and divisible by three.
Use \(d\) groups of \(N\) independent circle variables as in (2), and further independent circle variables \(w_1,\ldots,w_k,y\).
Define
\[
\begin{aligned}
     S_i&=\sum_{j=1}^N u_{ij}, & U&=\prod_{\ell=1}^k(1+w_\ell),\\
     F&=RS+U(p+yq),            & G&=F^*H F.
\end{aligned}                                                        \tag{5}
\]
Conjugation on circle variables acts by inversion, so \(G\) is a nonnegative integral Laurent polynomial invariant under simultaneous inversion.
Its constant coefficient satisfies
\[
         [1]G=N\operatorname{Tr}(R^\top HR)
                      +2^k(p^\top Hp+q^\top Hq)\ll N16^r.           \tag{6}
\]
Indeed the terms of \(F\) have distinct characters, the special column has squared norm \(2^{r+1}+2\), and every other column has squared norm \(4\cdot2^r\).

For all sufficiently large \(r\) there is **no** nonzero integer Laurent polynomial \(A\) in these variables with
\[
                               |A|^2\le B G                          \tag{7}
\]
on the full torus.
Suppose such an \(A\) exists.
By integration, the sum of squares of its coefficients, and hence its support size, is at most
\[
                              B[1]G\ll N32^r<N^{6/5}                \tag{8}
\]
for large \(r\).

<a id="derivative"></a>
### The first derivative on each zero set

Fix \(\ell\), set \(w_\ell=-1\) and make any substitution (2) in all groups.
Then \(U=0\) and \(S=0\), so \(F=0\) and \(A=0\).
At each such point, differentiating along arbitrary real tangent directions \(\xi\) in the full torus gives
\[
                 |dA(\xi)|^2\le B\,dF(\xi)^* H\,dF(\xi).             \tag{9}
\]
This follows by dividing (7) along the corresponding path by the squared real parameter and taking the limit.
The differential \(dF\) maps onto \(\mathbb C^d\) over the reals.
In each group, varying two phases in one triple gives two independent real directions in its \(S_i\) coordinate, and \(R\) is invertible.
Equation (9) makes \(dA\) vanish on the kernel of \(dF\).
Thus there are unique complex column vectors \(v,\widetilde v\) with
\[
                  dA(\xi)=v^\top z+\widetilde v^\top\bar z,\qquad z=dF(\xi).
\]
Indeed any real linear functional with complex values is the sum of its complex linear and conjugate linear parts, obtained by combining its values on \(z\) and \(iz\).
Each part separately is bounded by \(\sqrt{B z^* H z}\) by (9) and the triangle inequality.
By duality in this positive definite form,
\[
                 v^*H^{-1}v,\ \widetilde v^*H^{-1}\widetilde v\le B. \tag{10}
\]

On the translated subtorus of the substitution, these vectors are finite Laurent sums in the free phases with coefficients in \(\tfrac16\mathbb Z[\omega]\).
To see this, in each group \(i\) use one ordered triple of phase \(t\).
Let \(D_a\) denote the value of \(u_{ij}\partial A/\partial u_{ij}\) at its entry \(u_{ij}=\omega^a t\), for \(0\le a\le2\).
The angular differential in this entry divided by the imaginary unit gives
\[
                   D_a=(R^\top v)_i\,\omega^a t
                             -(R^\top\widetilde v)_i\,\omega^{-a}t^{-1}.
\]
Thus \(\sum_a\omega^{-a}D_a=3t(R^\top v)_i\) and
\(\sum_a\omega^a D_a=-3t^{-1}(R^\top\widetilde v)_i\).
All \(D_a\) have coefficients in \(\mathbb Z[\omega]\), and \(2R^{-1}\) is integral.
This proves the coefficient assertion.

Integrate (10) over all free phases with normalized product arclength.
Fourier orthogonality expresses each integral as the sum of the quadratic values of its coefficient vectors.
By (3) a single nonzero coefficient would contribute at least \(2^r/36>B\).
Therefore \(v=\widetilde v=0\) identically on this translated subtorus.
In particular all first angular derivatives of \(A\) vanish there, including the derivative in the \(w_\ell\) direction.

<a id="twice"></a>
### Two forced factors

On setting \(w_\ell=-1\), the remaining polynomial has at most the support size in (8).
It and all its derivatives in the grouped variables vanish under every substitution (2).
The [second sparse assertion](#sparse) forces this polynomial to vanish identically.
The same holds for every \(\ell\), so \(A=U A_1\) with \(A_1\) integral Laurent, by division by the distinct monic linear factors after clearing monomials.

Group the terms of \(A_1\) by their exponent vectors in all the \(u_{ij}\).
Each nonzero group contributes at least \(2^k\) terms to \(A\).
Indeed its coefficient in \(A\), as a polynomial of \(y,w_1,\ldots,w_k\), is divisible by every \(1+w_\ell\).
Every occupied line parallel to one of these \(k\) coordinates contains at least two terms by evaluation at \(-1\).
The [coordinate projection argument](Yin_C_G0147_v171.md#product) gives the product bound, since projecting away one coordinate preserves the fiber lower bounds in the others.
It follows from (8) that \(A_1\) uses at most \(N^{6/5}/2^k<N^{1/2}\) different exponent vectors in the grouped variables.

The vanishing of the first derivative in the \(w_\ell\) direction on the same substitutions gives
\[
                 \left(\prod_{j\ne\ell}(1+w_j)\right)
                    A_1\big|_{w_\ell=-1}=0
\]
under every substitution (2).
The product can be canceled as a nonzero Laurent polynomial.
The [first sparse assertion](#sparse) now forces \(A_1|_{w_\ell=-1}\) to vanish identically.
Thus \(U^2\) divides \(A\).
Every occupied line of the support of \(A\) parallel to a \(w_\ell\) coordinate must now have at least three terms, since a nonzero monomial or binomial cannot have a double root at \(-1\).
The same projection argument gives at least \(3^k>N^{6/5}\) terms.
This contradicts (8) and proves the assertion about (7).

<a id="transfer"></a>
## Passing a domination inequality back to independent variables

Fix \(r\) large enough for the preceding conclusion.
List the variables with all \(u_{ij}\) first, then the \(w_\ell\), then \(y\).
Let \(D=dN+k+1\), \(a(n)=(1,n,\ldots,n^{D-1})\) and \(P(z)=G(z^{a(n)})\).
For all sufficiently large integers \(n\), no nonzero integral Laurent polynomial \(A_n\) satisfies \(|A_n|^2\le BP\) on the circle.

Otherwise take such a sequence with \(n\to\infty\).
Every fixed nonzero integer vector \(v\) has \(v\cdot a(n)\ne0\) eventually, since this is a nonzero polynomial in \(n\).
Thus the mean of \(P\) eventually equals the constant coefficient in (6).
The coefficient energy of each \(A_n\) is bounded as in (8) with \(r\) fixed.
By integrality we can pass to a subsequence and write
\[
               A_n(z)=\sum_{j=1}^s c_j z^{b_j(n)}
\]
with fixed nonzero integers \(c_j\) and pairwise distinct exponents for each \(n\).
By a diagonal subsequence over the pairs \(j,l\) and \(v\in\mathbb Z^D\), every equality
\[
                    b_j(n)-b_l(n)=v\cdot a(n)
\]
either holds eventually or fails eventually.
For each pair there is at most one \(v\) giving eventual equality.
The pairs admitting such a \(v\) form an equivalence relation, by addition and negation.
In each class \(E\) choose a base index \(l\) and write \(v_j\) for the corresponding vector for \(j,l\).
Then \(Q_E(X)=\sum_{j\in E}c_j X^{v_j}\) is nonzero and integral because the \(v_j\) are distinct within the class.

Test \(BP-|A_n|^2\ge0\) by multiplying by \(\Phi(z^{a(n)})\) and integrating over the circle, for any fixed nonnegative trigonometric polynomial \(\Phi\) in \(D\) variables.
Every term from a pair in different classes integrates to zero eventually by the finite support of \(\Phi\).
For the other terms the [character integral argument](Yin_C_G0147_v7.md#resultants) gives the corresponding torus integral eventually, including the terms of \(G\Phi\).
It follows that
\[
             \int_{\mathbb T^D}\Phi(X)
                   \left(BG(X)-\sum_E |Q_E(X)|^2\right)\,dX\ge0
\]
for product Haar probability \(dX\).
The continuous expression in parentheses must be nonnegative everywhere.
Indeed, to test \(X_0\) use normalized powers of
\(\prod_j(1+\operatorname{Re}(X_j\overline{X_{0,j}}))\).
Its strict maximum at \(X_0\) makes the normalized mass outside any neighborhood tend to zero by comparison with a smaller neighborhood.
Thus each \(Q_E\) satisfies (7), a contradiction.
The use of tests allows the exponents \(b_j(n)\) to grow arbitrarily quickly.

<a id="irreducibility"></a>
## Monicity, irreducibility and strict positivity

Take \(n\) a sufficiently large power of two.
Write \(a_\ell\) for the exponent assigned to \(w_\ell\), \(b\) for the exponent assigned to \(y\), and \(g=b+\sum_\ell a_\ell\).
In the specialized vector \(F\) all exponents lie in \([0,g]\).
The coefficient vectors at \(0,g\) are exactly \(p,q\), respectively.
By (4), \(P_0=z^gP\) is monic reciprocal of degree \(2g\) with constant term one.
Modulo two all terms of \(F^*H F\) disappear except the two cross terms between \(pU\) and \(q yU\).
Indeed only the column \(h\) of \(R\) survives modulo two, and (4) makes all its pairings with \(h,p,q\) even.
The diagonal pairings of \(p,q\) are even as well.
Consequently
\[
                P_0(z)\equiv (1+z^{2b})\prod_\ell(1+z^{a_\ell})^2
                           \equiv (z+1)^{2g}\pmod2 .
\]
At \(z=1\) the vector \(F\) has the form \(Nh+2v\) with \(v\) integral, so \(P_0(1)\equiv2\bmod4\) by (4) and oddness of \(N\).
The [monic Eisenstein criterion](../audits/literature/Con26d/Yin_U001.md#con26d-u001) applied to \(P_0(z+1)\) proves irreducibility.
The nonnegative real analytic function \(P(e^{i\theta})\) could vanish only at a zero of order at least two, forcing a multiple root of \(P_0\).
Irreducibility in characteristic zero excludes this, so \(P>0\) everywhere on the circle.

<a id="measure"></a>
## Size of the Mahler measure

The [circle formula](../audits/literature/Den09/Yin_U001.md#mahler-measure), Jensen's inequality for the logarithm and (6) give
\[
                    m(P_0)\le\log [1]G\le104r\log 2+O(1).           \tag{11}
\]
Since \(B=2^r/72\), the exclusion of \(|A|^2\le BP\) already gives (1) with \(c=1/240\) for all sufficiently large \(r\).

To check the lower growth rate, choose a coordinate \(i\) outside the four words defining \(p,q,h\).
Then \(F_i=2S_i\), and \((H^{-1})_{ii}=2^r\) by the diagonal of \(C^{-1}\).
The quadratic form inequality gives \(G\ge 4|S_i|^2/2^r\).
For fixed \(r\), the specialized \(S_i\) has logarithmic measure converging to the torus integral of \(\log|S_i|\) by [Boyd–Lawton specialization](../audits/literature/IL13/readme.md#specialization), also [Deninger, Theorem 14](../audits/literature/Den09/Yin_U002.md#specializations-and-remaining-source-reports).
The vector of the corresponding \(N\) positive powers of \(n\) has shortest nonzero integral relation tending to infinity by the same polynomial argument as above.
This use of the theorem with zeros concerns only the lower growth rate.

Integrating first in the last variable of \(S_i\) gives the mean of \(\log^+|W|\), with \(W\) the sum of the other \(J=N-1\) independent circle variables.
Orthogonality gives \(\mathbb E|W|^2=J\) and \(\mathbb E|W|^4=2J^2-J\), since the indices in the two ordered pairs must agree as multisets.
By Cauchy–Schwarz on the event \(|W|^2\ge J/2\), its probability is at least \(1/8\) because it contributes at least \(J/2\) to the second moment.
Thus the mean of \(\log^+|W|\) is at least \(\log(J/2)/16\).
Choosing \(n\) sufficiently large for each \(r\) gives
\[
                     m(P_0)\ge \tfrac18\log(J/2)-r\log2-O(1)
                              \gg r .
\]
In particular (1) concerns inputs of growing total measure and does not settle the small-measure case.

<a id="multiplier"></a>
## Variable integral multipliers

The same family also excludes \(|A|^2\le T P\) for nonzero integral Laurent rows \(A\) and nonzero integral Laurent multipliers \(T\) with uniformly bounded
\(h(T)=\int_{\mathbb T}\log^+|T|\,d\omega_0\), using probability arclength \(d\omega_0\).
Indeed the [short quotient bound](Yin_C_G0147_v203.md#estimate) applied to \(T,1\) after clearing Laurent powers gives \(T=U_0/V_0\) with both integer polynomial lengths at most \(\exp\exp(C(1+h(T)))\).
Multiplication by \(|V_0|^2\) gives a nonzero integral row \(AV_0\) dominated in squared modulus by the product of those lengths times \(P\).
Thus (1) forces \(h(T)\gg\log m(P_0)\) along this family.

## Assessment history

### Decision unbounded-domination

| Field | Value |
| --- | --- |
| date | 2026-12-28T11:28 |
| status | proved |
| reason | I accept the review of the sparse restrictions, the derivative argument and the transfer to one variable. The obstruction holds for arbitrary integral rows along a family of growing logarithmic measure. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Supply](#statement) | Irreducible positive outputs defeating every integral Laurent row without a span bound. Values and first derivatives under all triple partitions. Necessary growth of the multiplier cost. |
| support | [Sparse restrictions](#sparse) | Values and first derivatives under all triple partitions. |
| argument | [Collisions](#collision) | Uniform bound independent of the number of groups. |
| argument | [Lines](#directions) | Interpolation, forests and entropy count. |
| argument | [Character](#triangle) | Avoiding triangles and recovering the projected coefficient. |
| argument | [Integral form](#form) | Tensor minimum, congruences and inverse matrix. |
| argument | [Symbol](#symbol) | Torus construction and support budget. |
| argument | [Derivatives](#derivative) | Tangent estimate and integrality on translated subtori. |
| argument | [Divisibility](#twice) | Two factors forced in every auxiliary variable. |
| argument | [Transfer](#transfer) | Compactness of coefficient lists and testing against polynomials. |
| argument | [Arithmetic](#irreducibility) | Leading coefficient, shifted Eisenstein and strict positivity. |
| argument | [Growth](#measure) | Two-sided bounds on the logarithmic measure. |
| argument | [Multipliers](#multiplier) | Necessary growth of the multiplier cost, with proof. |
| support | [C147 v288](Yin_C_G0147_v288.md#poles) | Motivation for the single-row test. |
| dependency | [MT10](../audits/literature/MT10/readme.md#edition) | Entropy chain rule. |
| dependency | [C345 v918](Yin_C_G0345_v918.md#matrix) | Circulant and its inverse. |
| dependency | [C904 v296](Yin_C_G0904_v296.md#lattice) | Minimum for tensors of rank at most eight. |
| dependency | [C147 v171](Yin_C_G0147_v171.md#product) | Coordinate projection bound. |
| dependency | [C147 v7](Yin_C_G0147_v7.md#resultants) | Character integral after specialization. |
| dependency | [Con26d](../audits/literature/Con26d/Yin_U001.md#con26d-u001) | Monic Eisenstein criterion. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#mahler-measure) | Circle formula. |
| dependency | [IL13](../audits/literature/IL13/readme.md#specialization) | Boyd–Lawton specialization for a fixed sum of characters. |
| support | [Den09](../audits/literature/Den09/Yin_U002.md#specializations-and-remaining-source-reports) | Theorem 14 as a second statement. |
| dependency | [C147 v203](Yin_C_G0147_v203.md#estimate) | Short quotient bound for a variable multiplier. |
| review | [R2493](../audits/reviews/Yin_R_G2493_v1.md#finding) | Isolated independent review of the construction and both multiplier conclusions. |

## Current assessment

[Selected decision](#decision-unbounded-domination)
