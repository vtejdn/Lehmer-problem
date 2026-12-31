---
author: Yin
---

# Divisibility at the minimum nonterminal weight in a cut polynomial

How much of integrality can one detect from the vertices of least weight away from the terminals?
The terms of largest possible cut exponent give simultaneous congruences in every degree.
Repeated components can satisfy such congruences to arbitrarily high fixed precision.
Weighting the coefficients by their degrees before taking a valuation gives separate bounds on the components, even when vertices of greater weight join them.

<a id="origin"></a>
## The arithmetic question for weighted cuts

This candidate proof is a project deduction for Sheng Yin under the [individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) of the [common Lehmer contract](../tasks/Yin_T_G0002_v1.md#contract).
I began preparing this version at 2026-12-31T09:43 UTC for the [common edge number in S79](../strategies/Yin_S_G0079.md#test).
The starting observation in the delegated question concerned independent sets when the terminal weights sum to more than twice the minimum nonterminal weight.
Here we keep the contributions of internal edges, include equality at that threshold and test the resulting congruences against the divisibility of individual coefficients.
We use the [cut construction](../strategies/Yin_S_G0079.md#mechanism) defined in [C1015 v1, (1) and (3)](Yin_C_G1015_v1.md#statement) with \(\lambda=q^{-r}\), \(a=b-1\) and \(r\ge3\).
The [first nonterminal coefficient in C1015 v1](Yin_C_G1015_v1.md#weights) gives a size restriction.
The [full divisibility test there](Yin_C_G1015_v1.md#congruence) groups all cuts of the same weight.
We derive the restrictions and examples below directly from the cut sum.

<a id="statement"></a>
## Restrictions on the coefficients and examples at fixed precision

Let \(G=(V,E)\) be a finite connected simple bipartite \(r\)-regular graph with \(r\ge3\).
Take terminals \(u,v\) in opposite parts and suppose the least size of an edge cut separating them is \(r\).
Assign positive integer weights \(d_i\) to the vertices.
For \(S\subseteq V\), write \(w(S)=\sum_{i\in S}d_i\), let \(e(S)\) count its internal edges and let \(c(S)=r|S|-2e(S)\) count its boundary edges.
For disjoint sets \(S,T\), let \(e(S,T)\) count the edges between them.
Write \(\sigma(S)=1\) if \(S\) contains exactly one terminal and \(\sigma(S)=0\) otherwise.
For an integer \(b\ge2\), put
\[
 a=b-1,\qquad q=a/b,\qquad t=q^{-2},\qquad \rho=q^{-r},
 \qquad F(z)=\sum_{S\subseteq V}(-1)^{\sigma(S)}
                 q^{c(S)-r\sigma(S)}z^{w(S)}.
\]
The cut hypothesis gives \(F\in\mathbb Z[1/b][z]\).
Take polynomial congruences coefficientwise over \(R=\mathbb Z[1/a]\).
For primes \(p\mid b\) use \(v_p(p)=1\) and \(v_p(0)=+\infty\).

Let \(h=\min_{i\notin\{u,v\}}d_i\), \(H=\{i\notin\{u,v\}:d_i=h\}\), \(D=d_u+d_v\) and \(\delta=\mathbf1_{\{uv\in E\}}\).
Write \(N\) for the union of the neighborhoods of \(u\) and \(v\).
For \(W\subseteq V\) put
\[
 Z_W(X)=\sum_{S\subseteq W}t^{e(S)}X^{|S|},\qquad
 I_W(X)=\sum_{\substack{S\subseteq W\\e(S)=0}}X^{|S|},
 \qquad \alpha(W)=\deg I_W .
\]
We use the same notation for an abstract graph with the indicated internal edges.
In particular \(Z_W\equiv I_W\bmod b^2\).

### The sum over all minimum weight vertices

If \(F\in\mathbb Z[z]\), then \(D\ge2h\) and
\[
 Z_H(X)+\mathbf1_{\{D=2h\}}t^\delta X^2
       \sum_{S\subseteq H}t^{e(S)+e(S,\{u,v\})}X^{|S|}
       \equiv 1\pmod{b^r}.                                      \tag{1}
\]
In particular
\[
 I_H(X)+\mathbf1_{\{D=2h,\ \delta=0\}}X^2 I_{H\setminus N}(X)
       \equiv1\pmod{b^2}.                                       \tag{2}
\]
Even for \(D>2h\), the stronger requirement \(b^{rk}\mid[X^k]Z_H\) for every \(k\ge1\) is impossible on these graphs.

### Bounds for individual components

Suppose \(D\ge2h\).
Take \(L=H\cup\{u,v\}\) and partition \(L\) into the connected components of \(G[L]\), joining the two parts containing the terminals into one part if they differ.
Call the parts \(J\) and denote the part containing both terminals by \(J_*\).
All independence numbers refer to the original induced graphs, including when a part is disconnected.
If \(d_u,d_v\ge2h\), one may alternatively take \(L=H\) and its connected components alone.
In that choice there is no \(J_*\).
For each choice compute anew
\[
 A=\max_J\alpha(J),\qquad
 g=\min_{i\notin L}d_i/h,\qquad
 \theta=\min\left\{2,\frac{r(g-1)}{g+rA}\right\}.
\]
When \(L=V\) take \(\theta=2\) and omit \(g\).
For \(J\ne J_*\) put \(B_J=I_J\), with this convention applying to every part if both terminals are outside.
For the part containing the terminals put
\[
 B_{J_*}=I_{J_*\cap H}
    +\mathbf1_{\{D=2h,\ \delta=0\}}X^2 I_{(J_*\cap H)\setminus N}.
\]

If \(F\in\mathbb Z[z]\), then for every prime \(p\mid b\), every part and every \(k\ge1\),
\[
 v_p([X^k]B_J)\ \ge\ v_p(b)\min\{2,\theta k\}.                 \tag{3}
\]
For every part consisting only of nonterminals we also have
\[
 v_p([X^k]Z_J)\ \ge\ v_p(b)\theta k.                            \tag{4}
\]
When all vertices outside \(L\) have weights at least \(2h\), including the case \(L=V\), these bounds imply
\[
 b\le (2A)^{A+2/r}.                                             \tag{5}
\]
In particular, when \(L=H\) is allowed and every vertex outside \(H\) has weight at least \(2h\), every component \(J\) satisfies
\[
 v_p([X^k]I_J)\ \ge\frac{rk}{rA+2}v_p(b)
       \qquad (1\le k\le\alpha(J)).                             \tag{6}
\]

### Realizations with a prescribed number of integral coefficients

For each \(p\in\{2,3\}\) and positive integers \(s,P\), set \(b=p^s\).
There are graphs satisfying the graph and weight hypotheses with \(r=3\), \(h=1\), \(D>2h\) and \(Z_H\equiv I_H\equiv1\bmod b^P\).
For \(b=2^s\) with integer \(s\ge2\), there are also examples with \(r=4\), \(h=d_u=d_v=1\) and either value of \(\delta\) satisfying (1) and (2).
For \(\delta=0\) these examples have \(I_H\equiv1+X^2\bmod2\).
In both constructions, given any integer \(K\ge1\), we can arrange
\[
 F(\rho X)\equiv1\pmod{b^{rK}},\qquad
 [z^j]F\in\mathbb Z\quad(0\le j\le K),\qquad
 F\notin\mathbb Z[z].                                         \tag{7}
\]
The graph and its weights can depend on the requested precision and on \(K\).
In the second construction we prove a realization result for every integer \(m\ge1\).
Every polynomial over \(R\) with constant coefficient one and reduction one modulo two agrees modulo \(2^m\) with a product of the polynomials \(Z\) of [ladders and circular ladders](#runs).

<a id="threshold"></a>
## Proof of the threshold and the joint congruences

At weight \(D<2h\) the pair \(\{u,v\}\) contributes \(q^{2r-2\delta}\).
Every other selection there has at most one nonterminal and at most one terminal, so its effective exponent \(c(S)-r\sigma(S)\) is at most \(r\).
Since \(2r-2\delta>r\), multiplication of the coefficient by \(b^{2r-2\delta}\) gives \(a^{2r-2\delta}\bmod b\), which excludes integrality.

Suppose \(D\ge2h\).
For \(k\ge1\) consider \(\rho^k[z^{kh}]F\).
A selection with no terminals uses at most \(k\) vertices and equality requires that all lie in \(H\).
With one terminal it uses at most \(k-1\) nonterminals because the terminal has positive weight.
With both terminals it uses at most \(k-2\) nonterminals, with equality possible only if \(D=2h\) and the nonterminals lie in \(H\).
In each case \(|S|-\sigma(S)\le k\), and the normalized summand is
\[
 (-1)^{\sigma(S)}\rho^{k-|S|+\sigma(S)}t^{e(S)}.
\]
Only equality in the bound on \(|S|-\sigma(S)\) can contribute modulo \(b^r\).
For the pair together with \(T\subseteq H\) the internal edge count is \(e(T)+e(T,\{u,v\})+\delta\).
Each incident edge contributes its own factor of \(t\).
In particular a vertex \(x\in T\) contributes \(t^{\mathbf1_{\{ux\in E\}}+\mathbf1_{\{vx\in E\}}}\) for its edges to the pair.
Here the two indicators cannot both equal one because the terminals are in opposite parts.
The constant coefficient is one, and integrality makes the normalized coefficients for \(k\ge1\) zero modulo \(b^r\).
This gives (1), and reduction modulo \(b^2\) gives (2).

The calculation also applies to the partial sum over selections inside \(J_*\), with the original cut exponents and without assuming that partial sum integral.
Its normalized coefficients at \(kh\) agree with those of \(B_{J_*}\) modulo \(b^2\).
All counting inequalities used only the order of the weights and the integrality of the number of selected vertices.

Finally \([X^{|H|}]Z_H=t^{e(H)}\).
The set \(H\) is nonempty and proper, so connectivity gives \(2e(H)<r|H|\).
This proves the assertion about the impossible degree-dependent divisibility for \(Z_H\) alone.

<a id="valuation"></a>
## Proof of the bounds on the parts

Fix \(p\mid b\), write \(\nu=v_p(b)\) and take any real \(0<\gamma<\theta\).
For a polynomial over the rationals use
\[
 V_\gamma\left(\sum_j f_j z^j\right)
  =\min_j\left(v_p(f_j)+(r-\gamma)\nu j/h\right).
\]
Set \(V_\gamma(0)=+\infty\).
The valuation of a sum is at least the minimum, with equality for a unique least value.
For a product of two nonzero polynomials choose in each the largest index attaining its minimum.
At the sum of those indices the chosen pair is the only pair attaining the sum of the minima, since any other minimizing pair there would increase one of the chosen indices.
All other degrees have valuation with the degree weight added at least this large.
This proves additivity on products.

For \(U\subseteq V\setminus L\) define
\[
 M_U=(-1)^{\sigma(U)}q^{r(|U|-\sigma(U))-2e(U)}z^{w(U)},\qquad
 P_{J,U}(z)=\sum_{S\subseteq J}(-1)^{\sigma(S)}
 q^{r(|S|-\sigma(S))-2e(S)-2e(S,U)}z^{w(S)}.
\]
There are no edges between distinct parts of \(L\).
The two terminals belong together either to one part or to the outside, so the separating indicator of the whole selection is the sum of its indicators in this decomposition.
Splitting all internal edges according to their endpoints gives the identity
\[
 F(z)=\sum_{U\subseteq V\setminus L} M_U\prod_J P_{J,U}(z).     \tag{8}
\]

For each \(S\subseteq J\), let \(j=|S|\).
Its summand in \(P_{J,U}\) has weighted valuation divided by \(\nu\) equal to
\[
 -\gamma j+2e(S)+2e(S,U)+r\sigma(S)
                  +(r-\gamma)(w(S)/h-j).
\]
The last two terms have nonnegative sum.
For no terminals the weight is \(jh\), and for both it is at least \(jh\) by \(D\ge2h\).
For one terminal \(w(S)/h>j-1\), so the sum exceeds \(r-(r-\gamma)=\gamma\).
No integrality of \(d_i/h\) is needed.
Removing at most one vertex for each internal edge leaves an independent subset, hence \(e(S)\ge j-\alpha(J)\).
Using \(e(S)\ge0\) for \(j\le\alpha(J)\) and \(2>\gamma\) for \(j>\alpha(J)\) gives
\[
 -\nu\gamma A\le -\nu\gamma\alpha(J)
       \le V_\gamma(P_{J,U})\le0 .
\]
The upper bound follows from the constant coefficient one.

A part with no edge to \(U\) has exactly the same polynomial as for \(U=\varnothing\).
Each changed part can lower the valuation by at most \(\nu\gamma A\) relative to \(P_{J,\varnothing}\), and there are at most \(r|U|\) such parts.
For \(U\ne\varnothing\) the outside is nonempty and
\[
 V_\gamma(M_U)/\nu
  =(r-\gamma)w(U)/h-r|U|+r\sigma(U)+2e(U)
  \ge |U|\big((r-\gamma)g-r\big).
\]
By additivity the difference between the valuation of this term of (8) and that of the empty outside selection is at least
\[
 \nu |U|\big(r(g-1)-\gamma(g+rA)\big)>0 .
\]
Thus only the empty outside selection attains the least valuation in (8).
If \(L=V\), this is already the only selection in the outer sum.

Integrality implies \(V_\gamma(F)\ge0\) since \(r-\gamma>0\).
It follows that \(\sum_J V_\gamma(P_{J,\varnothing})\ge0\).
Each summand is nonpositive, so all vanish.
At degree \(kh\) we obtain
\[
 v_p\big(\rho^k[z^{kh}]P_{J,\varnothing}\big)\ge\nu\gamma k .
\]
This inference uses the valuation on all integer degrees, including degrees between successive multiples of \(h\).
Let \(\gamma\) increase to \(\theta\).
For a component containing no terminals \(P_{J,\varnothing}(z)=Z_J(q^r z^h)\), which gives (4).
The normalized coefficients in every part reduce to \(B_J\) modulo \(b^2\) by the [threshold calculation](#threshold).
This gives (3).

<a id="size"></a>
## Consequences when the remaining weights are at least twice the minimum

For \(g\ge2\) the fraction defining \(\theta\) is at least \(r/(2+rA)\), by cross multiplication.
The same bound holds when \(L=V\).
Choose a part meeting \(H\).
Its linear coefficient in \(B_J\) is \(|J\cap H|>0\).
Each color class in \(J\) is independent, so \(|J|\le2A\).
Multiplying the prime power lower bounds from (3) gives
\[
 b^{r/(2+rA)}\le |J\cap H|\le2A,
\]
which is (5).
For \(L=H\) the inequality \(rk/(rA+2)<1\) for \(k\le A\) gives (6) from (3).

For example, suppose a component of largest independence number in (6) is a path on \(2n\) vertices with \(n=2^j-1\), \(j\ge1\).
Taking alternate vertices gives an independent set of size \(n\), and the partition into adjacent pairs gives the reverse bound, so \(A=n\).
Put \(k=2^{j-1}\).
Subtracting \(0,1,\ldots,k-1\) from the increasing positions of an independent \(k\)-set identifies such sets with arbitrary \(k\)-subsets of \(\{1,\ldots,2n-k+1\}\).
Their number is \(\binom{3k-1}{k}\), with \(2\)-adic valuation one.
Indeed \(2k+i\) and \(i\) have the same valuation for \(1\le i<k\), and the remaining quotient is \(2k/k\).
Since \(rk/(rn+2)>1/2\) for \(r\ge3\), (6) excludes \(4\mid b\) in this case.

<a id="scaling"></a>
## How the prescribed precision yields integral coefficients

In the examples set \(h=1\).
For any selection the coefficient of its monomial after \(z=\rho X\) is
\[
 (-1)^{\sigma(S)}(b/a)^{r(w(S)-|S|+\sigma(S))+2e(S)}.
\]
In particular \(F(\rho X)\in R[X]\).
For a selection containing a vertex of weight \(M>K+1\), the exponent of \(b/a\) is at least \(r(M-1)\), so the term vanishes modulo \(b^{rK}\).
If the scaled congruence in (7) holds, then for \(1\le j\le K\) and \(p\mid b\) we have
\[
 v_p([z^j]F)\ge r(K-j)v_p(b).
\]
The constant coefficient is one and denominators of \(F\) have prime factors only from \(b\), giving the asserted integrality through degree \(K\).

We will give all vertices in a nonempty proper set \(W\) weight one and all remaining vertices a common integer weight \(M>|W|+K+1\).
The set \(W\) will contain both terminals or neither.
Only \(W\) has weight \(|W|\), so that
\[
 [z^{|W|}]F=q^{c(W)}\in(0,1)
\]
by connectivity.
This exhibits the failed integrality condition in each realization.

<a id="copies"></a>
## Cubic graphs with repeated components

If \(b=p^s\) and a polynomial over \(R\) is one modulo \(p^j\) for \(j\ge1\), its \(p\)-th power is one modulo \(p^{j+1}\) by binomial expansion.
Both \(I\) and \(Z\) multiply over disjoint components.

For \(p=2\) take the four-cycle \(C_4\).
The two opposite pairs and four adjacent pairs give
\[
 Z_{C_4}=1+4X+(2+4t)X^2+4t^2X^3+t^4X^4 .
\]
For \(p=3\) take the graph \(T\) consisting of a square \(z_0z_1z_2z_3z_0\) and two more edges \(z_0y_1,y_1y_2\) on new vertices.
When \(y_1\) is absent the independent sets contribute \((1+X)(1+4X+2X^2)\).
When \(y_1\) is present they contribute \(X(1+3X+X^2)\) from the remaining three-vertex path.
Adding gives \(I_T=1+6X+9X^2+3X^3\).
For each graph \(I\) and \(Z\) are both one modulo the indicated prime since \(t\equiv0\bmod p\).

Choose an integer \(P'\ge\max(P,3K)\) and take a multiple \(m>K\) of \(p^{sP'-1}\).
Let \(W=H\) consist of \(m\) disjoint copies of the corresponding graph.
Raising to the indicated power gives \(Z_H\equiv I_H\equiv1\bmod b^{P'}\).
With the [weights just described](#scaling), the contribution from subsets of \(W\) to \(F(\rho X)\) is exactly \(Z_H\).
We realize these induced subgraphs as follows.

For \(C_4\), take two cycles of length \(4m\), with a rung joining corresponding vertices in each column.
Use columns \(4i,4i+1\) for \(H\), with column indices modulo \(4m\).
Each such pair induces a square separated from the next pair by two omitted columns.
The graph is simple, connected and cubic, and coloring by the parity of the sum of the row and column indices makes it bipartite.
Use the ends of the rung in column \(2\) as terminals.
The rung and the three-edge paths through columns \(1\) and \(3\) are three edge-disjoint paths between them.

For \(T\), take copies \(T_i,T'_i\) with \(i\) modulo \(m\), giving the primed copies the reversed bipartite coloring.
Use the unprimed copies for \(H\).
For every vertex of degree one or two in \(T_i\) add an edge to its counterpart in \(T'_i\).
Also join \(y_2\) of \(T_i\) to \(y_2\) of \(T'_{i+1}\).
The new edges join opposite colors and are distinct since \(m\ge2\).
Each vertex originally of degree two gains one neighbor, each leaf gains two and each copy of \(z_0\) retains degree three.
The matched copies and the cyclic connections make the graph connected and keep the unprimed induced graph unchanged.
Use \(z_1,z_2\) in \(T'_0\) as terminals.
Their edge, the rest of their square and the path through the corresponding two vertices of \(T_0\) are edge-disjoint.

In both graphs the three paths require a separating cut of size at least three, and a singleton terminal gives equality.
The terminals have weight \(M\), so \(D>2h\).
The [scaling argument](#scaling) proves (7).
For (6) the largest independence numbers here are two and three respectively, with corresponding top coefficients two and three.
Thus (6) also excludes integrality for unbounded \(b\) on these induced graphs whenever every remaining vertex has weight at least \(2h\), independently of the connections to those vertices.

<a id="runs"></a>
## Independent sets on ladders modulo eight

For the remainder of the construction take \(b=2^s\), \(s\ge2\).
A ladder \(L_n\) consists of two paths on \(n\ge1\) vertices each, with rungs joining corresponding vertices.
Write \(O_n\) for the circular ladder with two cycles of even length \(n\ge4\) and corresponding rungs.
These are connected simple bipartite graphs of maximum degree at most three, using row plus column parity for the coloring.
Write \(U_n=Z_{L_n}\) and \(V_n=Z_{O_n}\).
Here \(t\equiv0\bmod8\), so each polynomial agrees modulo eight with its independence polynomial.

An independent set chooses at most one vertex per column.
Each maximal run of occupied columns has two choices of alternating rows, independently between runs.
The fully occupied circle has two choices because its length is even.
In particular every nonempty choice of occupied columns has an even number of realizations, so \(U_n,V_n\equiv1\bmod2\).
Only one or two runs contribute to the nonconstant terms modulo eight, counting the fully occupied circle as one run.
For a path of columns this gives
\[
 U_n\equiv1+2A_n+4B_n'\pmod8,\qquad
 A_n=\sum_{j=1}^n(n-j+1)X^j,\qquad
 B_n'=\sum_{j=1}^n(j-1)\binom{n-j+1}{2}X^j .
\]
There are \(n-j+1\) positions for a single run.
For two runs there are \(j-1\) ordered splits of \(j\), and reserving one intervening empty column leaves \(n-j-1\) columns to distribute among three gaps.
The binomial coefficient is zero when there is no intervening space.

For a circle of columns we have
\[
 \begin{aligned}
 V_n&\equiv1+2A_n^\circ+4B_n^\circ\pmod8,\\
 A_n^\circ&=n\sum_{j=1}^{n-1} X^j+X^n,\\
 B_n^\circ&=\frac n2\sum_{j=2}^{n-2}(j-1)(n-j-1)X^j .
 \end{aligned}
\]
A proper single run has \(n\) possible starts.
For two runs choose a starting column, split \(j\) into two positive run lengths and split \(n-j\) into two positive gap lengths.
Each configuration of columns occurs twice, once from each run.

<a id="masks"></a>
## The odd and even coefficients in the circular ladder comparison

Write a bar for reduction modulo two and use \(D_j=X+\cdots+X^j\) in \(\mathbb F_2[X]\).
For \(n=4k\), \(k\ge1\), the difference \(A_n^\circ-A_n-A_{n-2}\) has coefficient \(2j-n\) at \(1\le j<n\) and zero at \(j=n\).
Consequently
\[
 \overline{(A_n^\circ-A_n-A_{n-2})/2}
      =\sum_{\substack{1\le j<n\\j\ {\rm odd}}}X^j,\qquad
 \overline{B_n^\circ}=0,\qquad
 \overline{B_n'+B_{n-2}'}
      =\sum_{\substack{1\le j<n\\j\ {\rm even}}}X^j .
\]
Indeed \(n/2\) is even and the difference \(\binom{n-j+1}{2}-\binom{n-j-1}{2}=2(n-j)-1\) is odd for \(1\le j<n\), where the \(j=n-1\) term from the shorter ladder is zero.
The factor \(j-1\) leaves exactly the even indices, and at \(j=n\) both two-run counts vanish.

The product \(U_nU_{n-2}\) has the extra term \(4A_nA_{n-2}\) modulo eight.
Since \(\overline A_n=D_{2k}^2\) and \(\overline A_{n-2}=D_{2k-1}^2\), the preceding formulas give
\[
 V_{4k}(U_{4k}U_{4k-2})^{-1}
   \equiv 1+4R_k\pmod8,\qquad
 R_k=D_{4k-1}+(D_{2k}D_{2k-1})^2 .
\]
Here and below a polynomial over \(\mathbb F_2\) multiplied by four modulo eight can use any lift to \(R\).
The inverse exists since its denominator is one modulo two, and multiplying the difference by this inverse leaves its multiple of four unchanged modulo eight.

Put \(Y=D_{2k}D_{2k-1}\).
In characteristic two,
\[
 D_{4k-1}+Y=D_{2k-1}+D_{2k-1}^2+X^{2k}.
\]
Indeed multiplication by \((1+X)^2\) and the equality \((1+X)D_j=X+X^{j+1}\) give \(X+X^{4k}+X^{2k+1}+X^{2k+2}\) on both sides.
It follows that
\[
 R_k=X^k+f_k+f_k^2,\qquad f_k=Y+D_{2k-1}+X^k.                  \tag{9}
\]

<a id="lift"></a>
## Realizing a polynomial to any fixed power of two

For each integer \(m\ge1\) and \(T\in R[X]\) with \(T(0)=1\) and \(T\equiv1\bmod2\), a finite product of \(U_n\) and \(V_{4k}\) agrees with \(T\) modulo \(2^m\).
We prove this with nonnegative integer multiplicities.
Indeed any one of these factors \(U\) satisfies \(U^{2^m}\equiv1\bmod 2^{m+1}\) by repeated squaring.
Thus inverses needed at fixed precision can be replaced by positive powers.

The polynomials \(\overline A_n\) have zero constant coefficient, degree \(n\) and leading coefficient one.
Successive elimination of the highest term expresses every \(f\in X\mathbb F_2[X]\) as a finite sum of them.
Products of \(U_n\) therefore realize \(1+2f\bmod4\).
Also
\[
 U_n^2\equiv1+4(\overline A_n+\overline A_n^2)\pmod8 .
\]
Products of these squares realize \(1+4(f+f^2)\bmod8\), since squaring is additive over \(\mathbb F_2\).
Take \(f=f_k\) from (9) and multiply by the [circular ladder ratio](#masks).
The result realizes \(1+4X^k\bmod8\) for every \(k\ge1\).

For \(j\ge2\), squaring a realization of \(1+2^jX^k\bmod 2^{j+1}\) gives \(1+2^{j+1}X^k\bmod 2^{j+2}\), since \(2j\ge j+2\).
Products now realize \(1+2^jf\bmod 2^{j+1}\) for all \(j\ge1\) and all \(f\in X\mathbb F_2[X]\).
Starting with \(P=1\) modulo two, suppose the current product \(P\) agrees with \(T\) modulo \(2^j\).
Use \(f=\overline{(T-P)/2^j}\).
Multiplication of \(P\) by this correction \(1+2^jf\) modulo \(2^{j+1}\) gives \(T\) modulo \(2^{j+1}\) because \(P\equiv1\bmod2\).
All realizing products have constant coefficient one.
Iteration proves the assertion in the polynomial ring, including every coefficient beyond the degree of \(T\).
One can always include a ladder by appending \(U_1^{2^m}\).

<a id="terminals"></a>
## The two terminal factors at equality

Take \(r=4\), \(h=d_u=d_v=1\) and write \(W\) for the set to receive weight one.
It contains the terminals and all vertices of disjoint ladders obtained below.
When \(uv\) is an edge, give the terminals no other neighbors in \(W\).
When \(uv\) is absent, include two more vertices \(x,y\) in \(W\) with precisely the edges \(ux,vy\) incident to them inside \(W\).
The terminals then have no other neighbors in \(W\).
In both cases the ladders have no edges to the rest of \(W\).

In the scaled polynomial \(F(\rho X)\), selections inside \(W\) carry the factor \((-1)^{\sigma(S)}\rho^{\sigma(S)}t^{e(S)}X^{|S|}\).
The contribution from the terminals and their specified weight one neighbors, before multiplication by the ladder factors, is
\[
 Q(X)=
 \begin{cases}
  1-2\rho X+tX^2, &\delta=1,\\
  (1+X)^2-2\rho X(1+tX)(1+X)+X^2(1+tX)^2, &\delta=0 .
 \end{cases}
\]
For adjacent terminals the pair has one internal edge.
For nonadjacent terminals and a single selected terminal, one of \(x,y\) adds an internal edge when selected and the other adds none.
With both terminals selected, each of \(x,y\) adds one edge independently, giving the square in the last term.
In particular \(Q(0)=1\) and \(Q\equiv1\bmod2\), using \((1+X)^2+X^2=1\) in characteristic two.

Set \(m=4sK\).
The polynomial \(\sum_{j=0}^{m-1}(1-Q)^j\) is an inverse of \(Q\) modulo \(2^m\), with constant coefficient one and reduction one modulo two.
Apply the [finite precision construction](#lift) to this polynomial and take the corresponding disjoint ladders.
Append enough groups of \(2^m\) one-rung ladders to ensure \(|W|>K\) and at least one ladder, preserving the congruence.
Their product with \(Q\) is one modulo \(2^m=b^{4K}\).
The contribution from all subsets of \(W\) therefore has the required scaled congruence.
In particular, reduction modulo \(b^4\) and the [coefficient calculation](#threshold) give (1) and (2) for these examples.
When \(\delta=0\) the vertices \(x,y\) are isolated in \(H\).
Each ladder has independence polynomial one modulo two, so \(I_H\equiv(1+X)^2=1+X^2\bmod2\).

<a id="completion"></a>
## Completion to a connected graph of degree four

Use three internally disjoint paths \(u a_i b_i v\), \(1\le i\le3\), with new internal vertices outside \(W\).
As a fourth path use the edge \(uv\) in the adjacent case and \(u x c d y v\) with fresh \(c,d\) outside \(W\) in the other case.
All paths have odd length and can be colored with the same opposite colors at \(u,v\).
For the list of ladders take a new path outside \(W\) with one vertex per ladder, allowing a path on one vertex.
Join its first vertex to \(a_1\) and each of its vertices to a chosen vertex of its corresponding ladder.
Orient the coloring of the new path and then each ladder so the joining edges respect the bipartition.
The resulting graph is simple and connected, and has maximum degree four since a ladder vertex originally has degree at most three and receives at most one new edge.
The terminals already have degree four.

While any vertex has degree less than four, take a disjoint copy of the entire current graph with the colors reversed.
Join each vertex of degree less than four in the current graph to its counterpart.
The matching increases each deficient degree by one and leaves each saturated degree unchanged in both copies.
It preserves simplicity, bipartiteness and connectivity, and the minimum degree increases at each step until the graph is regular.
The original \(W\) retains precisely its prescribed induced graph.
Only the original \(u,v\) are terminals and all vertices added in copies lie outside \(W\).
The four original paths are edge-disjoint, and the singleton terminal cut has size four, so the least separating cut has size four.

Give the vertices outside \(W\) the [common larger weight](#scaling).
The scaled congruence survives, and the same calculation proves the integral prefix and the nonintegral coefficient at \(|W|\) in (7).
This completes both realizations at \(D=2h\).

<a id="limits"></a>
## What remains open for connected components

The examples in (7) allow the precision to grow by changing the graph.
The congruence modulo \(b^{rK}\) in (7) leaves the required divisibility of \([X^j]F(\rho X)\) by \(b^{rj}\) unresolved beyond \(j=K\).
The coefficients at \(|W|\) show the failure directly in these examples.
For comparison, all our graphs satisfy the hypotheses for the [strict sign at one in C1015 v1](Yin_C_G1015_v1.md#sign) because the graph is simple and regular and \(\lambda=q^{-r}\).
The [odd degree bound in C1015 v2](Yin_C_G1015_v2.md#odd) requires both this sign and integrality to exclude \(\lambda\to1^+\) when all nonterminal degrees are odd.
The cubic examples fail integrality and the graphs of degree four also lack the odd degree hypothesis.

The separate component bounds weaken as the largest independence number grows or as the ratio \(g\) decreases to one.

For a finite nonempty connected simple bipartite graph \(J\) of maximum degree at most \(r\), put \(a_J=\alpha(J)\) and \(i_k(J)=[X^k]I_J\).
Consider the integer
\[
 B_r(J)=\prod_{p\ {\rm prime}}
 p^{\left\lfloor (a_J+2/r)
       \min_{1\le k\le a_J}\frac{v_p(i_k(J))}{k}\right\rfloor}.
\]
The coefficients in the minimum are positive by taking subsets of a maximum independent set, and only primes dividing \(i_1(J)\) can occur.
If \(F\in\mathbb Z[z]\) and every vertex outside \(H\) has weight at least \(2h\), use \(L=H\) and choose a component with \(a_J=A\).
Then (6) implies \(b\mid B_r(J)\).

Is there an absolute \(C\) such that \(B_r(J)\le Cr\) for all such \(J\) and all integers \(r\ge3\)?
Such a bound would exclude \(r/b\to0\) for integral examples in this last weight regime.
Even a family with unbounded \(B_r(J)/r\) would still require an ambient graph, compatible weights and simultaneous integrality in every degree to yield the proposed construction.
The minimum weight argument alone leaves unresolved the existence of integral examples with \(r/b\to0\) in the full range of vertex weights in [S79](../strategies/Yin_S_G0079.md#test).

## Assessment history

### Decision minimum-weight

| Field | Value |
| --- | --- |
| date | 2026-12-31T10:01 |
| status | proved |
| reason | I adopt (1) through (7), the component estimates and the realization by products of ladder polynomials after R3095. I checked the extra terminal term at equality, the loss on changing a part from outside, the valuation bound at every prime and the distinction between the whole scaled congruence and integrality of all original coefficients. The graph completions exhibit failures of the latter. The proposed bound for individual connected graphs remains open. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C1015 v4](#statement) | Integrality restricts the total minimum weight contribution and also each relevant component. Congruences at every prescribed finite precision and initial integrality can coexist with a nonintegral coefficient on connected regular graphs. |
| argument | [Threshold](#threshold) | Exact alternatives for the sum of the terminal weights. |
| argument | [Component bounds](#valuation) | Multiplicative valuation and loss to the outside vertices. |
| argument | [Separated weights](#size) | Consequences for the size and independence number. |
| argument | [Initial coefficients](#scaling) | Effect of the change of variable on divisibility. |
| argument | [Repeated components](#copies) | The cubic realizations for two primes. |
| argument | [Ladder counts](#runs) | Counting runs up to the required precision. |
| argument | [Parity](#masks) | Comparison of circular and linear ladders. |
| argument | [Lifting](#lift) | Successive corrections of every prescribed polynomial. |
| argument | [Terminal contribution](#terminals) | Adjacency and nonadjacency at equality. |
| argument | [Completion](#completion) | Topology and the obstruction at a later coefficient. |
| argument | [Scope](#limits) | The proposed uniform bound for connected components. |
| dependency | [C1015 v1](Yin_C_G1015_v1.md#statement) | Graph parameters and polynomial. |
| dependency | [C1015 v1](Yin_C_G1015_v1.md#weights) | First nonterminal weight. |
| dependency | [C1015 v1](Yin_C_G1015_v1.md#congruence) | Full coefficient condition. |
| dependency | [C1015 v1](Yin_C_G1015_v1.md#sign) | The selected exceptional parameter. |
| support | [C1015 v2](Yin_C_G1015_v2.md#odd) | Parity comparison. |
| review | [R3095](../audits/reviews/Yin_R_G3095_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |

## Current assessment

[Selected decision](#decision-minimum-weight)
