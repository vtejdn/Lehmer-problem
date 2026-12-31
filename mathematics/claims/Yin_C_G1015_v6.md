---
author: Yin
---

# Vertex deletions and integrality of cut polynomials

<a id="origin"></a>
## The question about connected components

On 31 December 2026 UTC I developed this candidate argument for Sheng Yin under the [individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) of the [common Lehmer problem](../tasks/Yin_T_G0002_v1.md#contract).
The [common edge weight test in S79](../strategies/Yin_S_G0079.md#test) requires integrality in every degree as \(r/b\) tends to zero.
The [question in C1015 v4](Yin_C_G1015_v4.md#limits) asks whether the integer \(B_r(J)\) defined from the independence polynomial is at most a constant times \(r\) for every connected component \(J\) of maximum degree at most \(r\).

We construct connected graphs of maximum degree six for which the proposed bound fails exponentially in the number of vertices.
We then measure how much a selection of heavier vertices can lower a polynomial valuation by examining the vertices it can remove from the graph of least weight.
This gives an obstruction to integrality for every completion of the constructed components in the specified weight range.
We also realize the components on regular graphs satisfying simultaneous congruences to any prescribed finite precision.

The arithmetic inputs are the [cut construction in C1015 v1](Yin_C_G1015_v1.md#statement), the [branch calculation in C1015 v3](Yin_C_G1015_v3.md#transfer) and the [component estimates in C1015 v4](Yin_C_G1015_v4.md#statement).
The earlier reviews [R3094](../audits/reviews/Yin_R_G3094_v1.md#finding) and [R3095](../audits/reviews/Yin_R_G3095_v1.md#finding) cover the inputs from v3 and v4 respectively.
We give the argument for the modified branch below.

<a id="statement"></a>
## Divisibility, deletion and realizability

For a finite simple graph \(J\), let \(e(S)\) count the edges with both ends in \(S\subseteq V(J)\).
For a rational parameter \(t\), with \(t^0=1\) also at zero, put
\[
 I_J(X)=\sum_{e(S)=0}X^{|S|},\qquad i_k(J)=[X^k]I_J,\qquad
 \alpha(J)=\deg I_J,\qquad Z_J(X)=\sum_{S\subseteq V(J)}t^{e(S)}X^{|S|}.
\]
Vertex sets in graph subscripts denote their induced graphs, and \(J-T\) denotes deletion of the vertices of \(T\).
For a prime \(p\) take \(v_p(p)=1\) and \(v_p(0)=+\infty\).
For a nonempty connected simple bipartite graph \(J\) of maximum degree at most \(r\), with integer \(r\ge3\), use the integer from [C1015 v4](Yin_C_G1015_v4.md#limits),
\[
 B_r(J)=\prod_p p^{\left\lfloor
  (\alpha(J)+2/r)\min_{1\le k\le\alpha(J)}\frac{v_p(i_k(J))}{k}
  \right\rfloor}.
\]
Only primes dividing the number of vertices can contribute.

### A cyclic arrangement of blocks

Let \(n=2^m\) with integer \(m\ge3\).
A block has right vertices \(o,x,y\) and left vertices \(\ell_1,\ldots,\ell_5\) with respective neighborhoods
\[
 \{o\},\quad\{o\},\quad\{o,x\},\quad\{o,x\},\quad\{x,y\}.
\]
Use \(n\) disjoint copies indexed cyclically and join \(o\) in each block to \(\ell_1,\ell_3\) in the next block.
Call the graph \(J_n\) and put \(\beta_n=1/8+1/(4n)\).
Then \(J_n\) is connected, simple and bipartite with maximum degree six, and
\[
\begin{aligned}
 \alpha(J_n)&=5n,& i_{5n}(J_n)&=2^n,& i_1(J_n)&=8n,\\
 \min_{1\le k\le5n}\frac{v_2(i_k(J_n))}{k}&=\beta_n,&
 v_2(i_{4n}(J_n))&=n/2+1,& B_r(J_n)&=2^{5n/8+1}\quad(r\ge6).
\end{aligned}                                                    \tag{1}
\]
The minimum occurs only at \(4n\).
The same minimum and the same valuation at \(4n\) hold for the coefficients of \(Z_{J_n}\) through its full degree whenever \(t\) is rational with \(v_2(t)\ge2\).

### A necessary condition for integrality

Let \(G=(V,E)\) be finite, connected, simple, bipartite and \(r\)-regular with \(r\ge3\).
Take terminals \(u\in L,v\in R\) in the two color classes with minimum separating cut size \(r\).
Assign positive integer weights \(d_i\) to the vertices and write \(w(S)=\sum_{i\in S}d_i\).
Let \(h\) be the least nonterminal weight and \(H\) the set of nonterminals of weight \(h\).
Assume \(d_i\ge2h\) for every \(i\notin H\), including the terminals.

For an integer \(b\ge2\) take
\[
 a=b-1,\qquad q=a/b,\qquad \tau=b/a,\qquad t=\tau^2,\qquad \rho=\tau^r.
\]
Write \(\sigma(S)\) for the indicator of exactly one terminal in \(S\) and \(c(S)=r|S|-2e(S)\) for its cut size.
The polynomial with exceptional parameter \(\rho\) is
\[
 F(z)=\sum_{S\subseteq V}(-1)^{\sigma(S)}q^{c(S)-r\sigma(S)}z^{w(S)}.
\]
For \(p\mid b\) let \(\nu=v_p(b)\) and for real \(\beta\) and rational polynomials \(f\) set
\[
 W_\beta(f)=\min_k\{v_p([X^k]f)-\beta k\},\qquad
 \eta=\min_{1\le k\le |H|}\frac{v_p([X^k]Z_H)}k .
\]
If \(F\in\mathbb Z[z]\) and \(\eta<r\nu/2\), there exist nonempty \(U\subseteq V\setminus H\) and nonempty \(T\subseteq H\) consisting of neighbors of \(U\) such that
\[
 -W_\eta(Z_{H-T})\ \ge\ (r\nu-2\eta)|U|
 \ \ge\ (r\nu-2\eta)\left\lceil |T|/r\right\rceil .                \tag{2}
\]
In particular, for every \(r\ge6\) and every \(G\) as above with \(G[H]\cong J_n\),
\[
                    b\ge3\quad\Longrightarrow\quad F\notin\mathbb Z[z].
                                                                    \tag{3}
\]

### Simultaneous conditions at prescribed precision

Use \(\Delta(S)=w(S\cap R)-w(S\cap L)\) and the Laurent polynomial of [C1015 v3](Yin_C_G1015_v3.md#cuts),
\[
 \Psi(z)=\sum_{S\subseteq V}(-1)^{\sigma(S)}
                     \tau^{c(S)-r\sigma(S)}z^{\Delta(S)} .
\]
Take congruences coefficientwise over \(\mathbb Z[1/a]\).
For every even \(r\ge6\), integer \(s\ge2\), \(b=2^s\) and positive integers \(K,P\), choose any \(m\ge3\) with \(m+1\ge srK\).
There are graphs and weights as above with \(h=1\), \(\min_{i\notin H}d_i=2\), \(G[H]\cong J_n\) for \(n=2^m\) and
\[
 \begin{aligned}
 I_H(X)&\equiv Z_H(X)\equiv F(\rho X)\equiv1\pmod{b^{rK}},\\
 \Psi(z)&\equiv0\pmod{b^P},\\
 {[z^j]F}&\in\mathbb Z\quad(0\le j\le K),\qquad F\notin\mathbb Z[z].
 \end{aligned}                                                     \tag{4}
\]
They satisfy the individual bounds (4) and (6) of [C1015 v4](Yin_C_G1015_v4.md#statement) for the choice of \(H\) alone.
With the same parameters one can also realize (4) with \(H\) inducing \(n\) disjoint squares, each violating (6) of C1015 v4.

<a id="block"></a>
## Counting selections in one block

Every block is connected and its two edges to the next block respect the bipartition.
The endpoints of each added edge are distinct and in different blocks.
Vertex \(o\) has degree six, and every other vertex has degree at most three.

Let \(P_0\) be the independence polynomial of one block before the edges to the next block are added.
Let \(Q_0\) be the polynomial after deleting \(C=\{\ell_1,\ell_3\}\), and \(R_0\) the contribution to \(P_0\) from sets containing \(o\).
For \(Y=1+X\), sorting the choices of right vertices by size gives
\[
 \begin{aligned}
 P_0&=Y^5+X(Y+Y^2+Y^4)+X^2(2+Y^2)+X^3\\
    &=1+8X+20X^2+20X^3+10X^4+2X^5.
 \end{aligned}
\]
Indeed the three singletons leave one, two and four free left vertices, and the pairs \(\{o,x\},\{o,y\},\{x,y\}\) leave zero, zero and two.
Deleting \(C\) leaves the path \(\ell_2,o,\ell_4,x,\ell_5,y\).
An independent pair on this path is any pair except its five edges, and an independent triple has four choices by subtracting \(0,1,2\) from its increasing positions in \(\{1,\ldots,6\}\).
The three disjoint consecutive pairs bound the size by three.
Selecting \(o\) in the original block leaves the path \(x,\ell_5,y\).
Thus
\[
 Q_0=1+6X+10X^2+4X^3,\qquad R_0=X+3X^2+X^3 .
\]

For \(i,j\in\{0,1\}\) let
\[
 (M_t)_{ij}=\sum_{\substack{S\text{ in one block}\\
                         \mathbf1_{\{o\in S\}}=j}}
       t^{e(S)+i|S\cap C|}X^{|S|}.
\]
Here \(e(S)\) counts internal edges in the block and \(i\) specifies whether the preceding \(o\) is selected.
Every edge between blocks is counted at its receiving block.
Summing cyclically over these binary states gives \(Z_{J_n}=\operatorname{tr}(M_t^n)\).
At \(t=0\) keep just the terms with exponent zero, giving \(I_{J_n}=\operatorname{tr}(M_0^n)\).
Since selecting \(o\) already excludes \(C\) from an independent set,
\[
 M_0=\begin{pmatrix}P_0-R_0&R_0\\ Q_0-R_0&R_0\end{pmatrix},
 \qquad \operatorname{tr}M_0=P_0,\qquad \det M_0=R_0(P_0-Q_0).
                                                                    \tag{5}
\]
The determinant has degree eight, all coefficients even and leading coefficient two.

<a id="slope"></a>
## The coefficient attaining the minimum

For any of the polynomial valuations used here the value of zero is \(+\infty\).
A sum has value at least the minimum of the summand values, with equality if only one summand attains it.
Values add on products by the [largest minimizing index argument of C1015 v4](Yin_C_G1015_v4.md#valuation).
Indeed in each nonzero factor choose the largest index attaining its minimum.
At the sum of those indices any different pair of minimizing indices would increase one of the chosen indices.
The unique pair therefore gives the product value there.
The argument applies to either sign of the weight on the degree.

Take \(p=2\), \(\beta=\beta_n\le5/32\) and \(v_2(t)\ge2\), including \(t=0\).
For a matrix use the least \(W_\beta\) of its entries, so a product has value at least the sum of the matrix values.
By (5),
\[
 W_\beta(P_0-1)=1-5\beta>0,\quad W_\beta(M_0)=-3\beta,\quad
 W_\beta(\det M_0)=1-8\beta=-2/n.
\]
The last minimum is attained only at degree eight.
Each entry of \(M_t-M_0\) has value at least \(2-8\beta\) since the block has eight vertices.
In the determinant difference every product contains at least one such error and its other factor has value at least \(-3\beta\).
Thus the difference has value at least \(2-11\beta>0\).
Writing \(D_t=\det M_t\) and \(L_j=\operatorname{tr}(M_t^j)\) gives
\[
 W_\beta(M_t)\ge-3\beta,\qquad W_\beta(L_1-1)>0,\qquad
 W_\beta(D_t)=-2/n
\]
with the same unique minimizing degree for \(D_t\).

For a two by two matrix \(B\), direct multiplication gives \(B^2=(\operatorname{tr}B)B-(\det B)I_2\).
Taking the trace for \(B=M_t^j\) gives
\[
                   L_{2j}=L_j^2-2D_t^j .                          \tag{6}
\]
When \(W_\beta(L_j-1)>0\), the same holds for \(L_j^2-1\) by factorization.
For \(j=1,2,4,\ldots,n/2\) the other term has value \(1-2j/n\).
It follows by doubling that \(W_\beta(L_{n/2}-1)>0\).
In the last doubling the value of \(2D_t^{n/2}\) is zero, attained only at degree \(4n\) since every factor must attain its minimum.
Hence \(W_\beta(L_n-1)=0\) uniquely at \(4n\), giving the asserted slope and valuation there for both polynomials.

At \(t=0\), \(L_1\) has degree five with leading coefficient two.
If \(L_j\) has degree \(5j\) with leading coefficient \(2^j\), the two terms in (6) have degrees \(10j\) and \(8j\), respectively.
This gives \(i_{5n}=2^n\) and \(\alpha(J_n)=5n\).
The \(8n\) vertices give \(i_1=8n\) and \(v_2(i_1)=m+3\).
Every odd prime has valuation zero at the top coefficient.
For \(r\ge6\),
\[
 (5n+2/r)\beta_n=\frac{5n}{8}+\frac54+\frac1{4r}+\frac1{2rn}.
\]
Since \(8\mid n\), taking the floor proves (1).
In particular \(B_r(J_n)/r\) is unbounded both for \(r=6\) and for \(r=n\) as \(n\) grows.

<a id="deletion"></a>
## How the heavier vertices affect the valuation

Fix \(p\mid b\) and retain \(\nu,\eta\) from the statement.
The coefficients of \(Z_H\) have nonnegative valuation and its constant coefficient is one, so \(\eta\ge0\) and \(W_\eta(Z_H)=0\).
For \(\eta<\beta<r\nu/2\) define
\[
 V_\beta(f)=\min_j\{v_p([z^j]f)+(r\nu-\beta)j/h\},\qquad Y=q^r z^h .
\]
Since \(v_p(q^r)=-r\nu\), the term of degree \(k\) in \(f\) acquires the weight \(-r\nu k+(r\nu-\beta)k=-\beta k\).
Thus \(V_\beta(f(Y))=W_\beta(f)\).

For an outside selection \(U\subseteq V\setminus H\), let \(d_U(x)\) count the neighbors of \(x\in H\) in \(U\) and put \(A_U=\{x\in H\mid d_U(x)>0\}\).
Splitting the internal edges of a selection between those in \(U\), those in \(H\) and the edges joining them gives the specialization of [C1015 v4, (8)](Yin_C_G1015_v4.md#valuation)
\[
 \begin{aligned}
 F(z)&=\sum_{U\subseteq V\setminus H} M_U(z) Z^U(Y),\\
 M_U(z)&=(-1)^{\sigma(U)}q^{r(|U|-\sigma(U))-2e(U)}z^{w(U)},\\
 Z^U(X)&=\sum_{S\subseteq H}t^{e(S)}X^{|S|}
                              \prod_{x\in S\cap A_U}t^{d_U(x)} .
 \end{aligned}                                                     \tag{7}
\]
Both terminals lie outside \(H\), so the entire separation factor belongs to \(M_U\).
The product in \(Z^U\) equals
\[
 \prod_{x\in A_U}
 \left(t^{d_U(x)}+(1-t^{d_U(x)})\mathbf1_{\{x\notin S\}}\right).
\]
Indeed an unselected vertex contributes one and a selected vertex contributes \(t^{d_U(x)}\).
Expanding and summing over \(S\) gives the identity
\[
 Z^U(X)=\sum_{T\subseteq A_U}
 \left(\prod_{x\in T}(1-t^{d_U(x)})\right)
 \left(\prod_{x\in A_U\setminus T}t^{d_U(x)}\right) Z_{H-T}(X).
                                                                    \tag{8}
\]
All multipliers have nonnegative \(p\)-adic valuation.

The empty outside selection in (7) has value \(W_\beta(Z_H)<0\) by the choice of \(\beta\).
Integrality gives \(V_\beta(F)\ge0\), so some nonempty \(U\) must give value at most \(W_\beta(Z_H)\).
Since \(w(U)\ge2h|U|\),
\[
 V_\beta(M_U)=(r\nu-\beta)w(U)/h-r\nu|U|+r\nu\sigma(U)+2\nu e(U)
              \ge(r\nu-2\beta)|U|.
\]
Using (8), some \(T\subseteq A_U\) therefore satisfies
\[
 W_\beta(Z_{H-T})\le W_\beta(Z_H)-(r\nu-2\beta)|U|.
\]
In particular \(T\ne\varnothing\).
Along a sequence of \(\beta\) decreasing to \(\eta\) there is a subsequence with the same \(U,T\) since the graph is finite.
Each polynomial value is a minimum of finitely many affine functions of \(\beta\) on the support of a nonzero polynomial.
Continuity and \(|T|\le r|U|\) give (2).

<a id="exclusion"></a>
## The cost of deleting vertices in the cyclic graph

If \(G[H]\cong J_n\), this is the only component for the choice of \(H\) alone in [C1015 v4, (6)](Yin_C_G1015_v4.md#size).
The weight condition includes both terminals, so integrality would give \(v_p(i_k(J_n))\ge k v_p(b)/(5n+2/r)\) for \(1\le k\le5n\) and every \(p\mid b\).
Taking the minimum after division by \(k\) and then the floor in the definition gives \(b\mid B_r(J_n)\).
By (1) any such \(b\ge3\) is \(2^s\) with \(s\ge2\).
Take \(p=2\), \(\nu=s\), \(t=\tau^2\), \(\beta=\eta=\beta_n\) by the [coefficient calculation](#slope), and \(\delta=1/n\).
We have \(\eta<rs/2\).

For every integer \(j\ge0\),
\[
                W_\beta(M_t^j)\ge -j\delta-(3\beta-\delta).        \tag{9}
\]
The identity matrix and the bound for \(M_t\) give the first two cases since \(3\beta\ge\delta\).
In \(M_t^{j+2}=L_1M_t^{j+1}-D_tM_t^j\), the scalar factors have values zero and \(-2\delta\).
The two preceding bounds therefore imply (9) at \(j+2\).

For nonempty \(T\subseteq H\), let \(d\) count the blocks meeting \(T\).
In each of these blocks restrict the sum defining its matrix to selections disjoint from \(T\).
If \(o\) is deleted its column for state one vanishes, enforcing state zero at the next block's input.
Deleted vertices of \(C\) never occur in \(S\cap C\).
Thus the trace of the cyclic product of the restricted and unchanged matrices is exactly \(Z_{H-T}\).

Each restricted matrix has value at least \(-5\beta\).
In fact deleting at most one vertex for each internal edge of a selection of size \(j\) leaves an independent set in the original block, so \(e(S)\ge j-5\).
For \(j\le5\) use \(e(S)\ge0\), and for \(j>5\) use \(2s e(S)-\beta j\ge-5\beta\).
Edges from the preceding block only raise the value of a summand.

Take the \(d\) successive runs of unchanged blocks following the restricted blocks, allowing length zero.
Their lengths sum to \(n-d\).
Applying (9) to each run and the matrix product bound to the trace gives
\[
 \begin{aligned}
 W_\beta(Z_{H-T})
 &\ge -5\beta d-(n-d)\delta-d(3\beta-\delta)\\
 &=-1-d(8\beta-2\delta)=-1-d\ge-1-|T|.
 \end{aligned}                                                     \tag{10}
\]
Since \(rs-2\beta>r+1\), for \(l=\lceil |T|/r\rceil\ge1\) we have
\[
                 (rs-2\beta)l>(r+1)l\ge |T|+1 .
\]
This contradicts (2) and proves (3).

<a id="weights"></a>
## Selections of small weight

Fix the parameters of (4).
We first prescribe an induced graph on a set \(W\) with weights one and two.
Every other vertex, including each terminal, will have weight at least the integer
\[
                        D=w(W)+K+2 .
\]
This choice will also serve as the common weight in the ordinary blocks used for the [correction of the Laurent polynomial](#correction).

For the first construction give every vertex of \(J_n\) weight one.
In each block add a vertex of weight two adjacent within \(W\) just to \(\ell_2\) of that block.
Thus \(w(W)=10n\).
For \(S\subseteq W\) the scaled summand in \(F(\rho X)\) is
\[
                  t^{e(S)}\rho^{w(S)-|S|}X^{w(S)} .
\]
Here the cut size is computed in the final regular graph, so all edges from \(S\) to vertices outside \(W\) are included by \(r|S|-2e(S)\).
For a selection \(S_0\) in the original block, summing over the extra vertex multiplies the summand in \(M_t\) by
\[
                      1+\rho X^2 t^{\mathbf1_{\{\ell_2\in S_0\}}}.
\]
Indeed selecting that vertex adds two to the weight, one to the cardinality and the indicated edge to the internal edge count.
Let \(\widetilde M\) denote the resulting matrix.
The sum over \(W\) is \(\operatorname{tr}(\widetilde M^n)\).

For each \(B\in\{M_0,M_t,\widetilde M\}\), (5) and the divisibility of \(t,\rho\) by two give \(\operatorname{tr}B\equiv1\bmod2\) and \(\det B\equiv0\bmod2\).
For \(j=2^i\), if \(\operatorname{tr}(B^j)\equiv1\bmod 2^{i+1}\), its square is one modulo \(2^{i+2}\).
Also \(2(\det B)^j\) vanishes modulo \(2^{i+2}\) since \(1+2^i\ge i+2\).
Equation (6) therefore gives
\[
                  \operatorname{tr}(B^n)\equiv1\pmod{2^{m+1}}.
\]
This proves the required precision for \(I_H,Z_H\) and the sum over \(W\).
Here \(A=5n\) and \(g=2\) in [C1015 v4](Yin_C_G1015_v4.md#statement), so \(\theta=1/(5n+2/r)\).
Since \(s\le m+1\le 5n/8+1\) for \(m\ge3\), (1) gives \(\beta_n\ge s\theta\).
The calculation for \(M_t\) applies through degree \(8n\), so the coefficient bounds hold for both \(I_H\) and \(Z_H\).

For the second construction take \(2n\) disjoint squares with no edges between squares inside \(W\).
Give all vertices of the first \(n\) squares weight one and all vertices of the other \(n\) squares weight two.
Here \(w(W)=12n\).
For one square the two opposite pairs give \(I_{C_4}=1+4X+2X^2\), and \(Z_{C_4}\equiv I_{C_4}\bmod2\).
The sum over \(W\) is
\[
                Z_{C_4}(X)^n Z_{C_4}(\rho X^2)^n.
\]
Every factor before raising to the power \(n\) is one modulo two.
The same squaring argument gives the three congruences modulo \(2^{m+1}\) for the sum over \(W\) and \(I_H,Z_H\).
In this case \(A=2\) and \(v_2(i_2(C_4))=1<2s/(2+2/r)\).
Thus the individual restriction in [C1015 v4, (6)](Yin_C_G1015_v4.md#size) fails on every square.

In either construction \(2^{m+1}\) is divisible by \(b^{rK}\).
For any selection \(S\) meeting the outside of \(W\), the scaled summand has sign \((-1)^{\sigma(S)}\) and exponent
\[
                 r(w(S)-|S|+\sigma(S))+2e(S)\ge r(D-1)
\]
of \(\tau\).
It vanishes modulo \(b^{rK}\) since all vertex weights are positive.
As in [C1015 v4](Yin_C_G1015_v4.md#scaling), undoing the scaling gives \(v_2([z^j]F)\ge rs(K-j)\) for \(1\le j\le K\).
The cut hypothesis makes \(F\in\mathbb Z[1/b][z]\), and \(b=2^s\), so these coefficients are integers.
The constant coefficient is one.
Only \(W\) has weight \(w(W)\) since \(D>w(W)\).
Connectivity and the absence of both terminals in \(W\) give
\[
                       [z^{w(W)}]F=q^{c(W)}\in(0,1).
\]
In each construction \(w(W)>K\) by \(m+1\ge srK\) and \(n=2^m\).

<a id="switch"></a>
## Inserting the prescribed graph into one branch

We construct a connected regular graph with the required terminal cut and the prescribed weighted induced subgraph.
First take a new path with one vertex for each component of \(G[W]\), using a single vertex for one component.
Connect each path vertex to one vertex of its corresponding component, choosing an added vertex of weight two in the first construction.
The coloring of each component can be chosen to respect the joining edge.
The resulting graph is connected, simple and bipartite, with maximum degree at most \(r\).

Apply the [doubling construction of C1015 v4](Yin_C_G1015_v4.md#completion) with target degree \(r\).
While any vertex has degree less than \(r\), take a copy with colors reversed and join every deficient vertex to its counterpart.
Each step preserves connectivity, simplicity and bipartiteness, leaves the original induced graph on \(W\) unchanged and increases the minimum degree by one.
This gives a connected \(r\)-regular graph \(G_0\).
At least one doubling occurs because the new path has deficient vertices.
The copy supplies an edge with both ends outside \(W\) and a vertex of each color outside \(W\).
Give all vertices of \(G_0\setminus W\) weight \(D\), then increase one weight outside \(W\) on the side of smaller total weight by the difference if necessary.
Thus the two sides of \(G_0\) have equal total weight.

Use the [single branch in C1015 v3](Yin_C_G1015_v3.md#branches) with \(r\) edges at each end of a block.
An ordinary block consists of \(K_{r,r}\) on \(L_i,R_i\) for \(1\le i\le r\) with the matching \(L_iR_i\) removed.
The vertices \(R_i\) receive the incoming edges and \(L_i\) supply the outgoing edges.
Reserve the matching \(R_iL_{i+1}\) with indices modulo \(r\) for \(r\) disjoint paths through the block.

In one ordinary block remove \(R_1L_3\), which is present and outside the reserved matching.
Remove an edge \(x_Ly_R\) of \(G_0\) with both ends outside \(W\), where the subscripts denote colors.
Insert \(R_1x_L\) and \(L_3y_R\).
The ordinary block after removal is connected since two left vertices still have at least \(r-3\) common neighbors and every right vertex has a neighbor.
The graph \(G_0\) remains connected after removal because a component separated by one edge would have odd degree sum in the original graph, impossible for even \(r\).
The two inserted edges run between disjoint graphs and preserve the bipartition and each degree.
They give a connected simple block with the same incoming and outgoing vertices and the same reserved matching.
Give each of its \(2r\) original ordinary vertices weight \(D\).
The modified block is balanced, meaning that its two color classes have equal total weight.

Join successive blocks by the edges \(L_iR_i\) from the earlier block to the later one.
Join \(u\) to the initial \(R_i\) and the final \(L_i\) to \(v\), and give each terminal weight \(D\).
Use the modified block once and ordinary blocks of weights at least \(D\) elsewhere.
This produces a connected simple \(r\)-regular bipartite graph.
The joining edges and the reserved matchings give \(r\) edge-disjoint paths from \(u\) to \(v\).
The singleton terminal cut proves equality of the minimum with \(r\).
The only vertices of weight less than \(D\) are those of \(W\), with exactly their prescribed internal edges.

<a id="transfer"></a>
## Transfer matrices with the modified block

We use [C1015 v3, (3) through (6)](Yin_C_G1015_v3.md#padding) with one branch, \(k=r\), precision \(P\) and edge variable \(\tau\).
The variable called \(t\) in that argument is \(\tau\) here.
In that calculation take the auxiliary integer called \(K\) there to be \(D-2\), so the ordinary weight is \(D\).
We check how the presence of the modified block affects the argument.

A word \(Y\) is a sequence of blocks, and its signed weight is the sum of right weights minus the sum of left weights.
Call it balanced if this difference is zero.
In the [transfer matrix of C1015 v3](Yin_C_G1015_v3.md#transfer) write \(\mathcal T(Y)\) for the ordered product of the block matrices.
For one block the row records the \(r\) preceding outgoing membership bits and the column records the \(r\) current outgoing bits.
For a fixed row and column sum over all block selections \(S\) with the specified column and use the factor
\[
                        \tau^{c_{\rm in}+c_{\rm int}}z^{\Delta(S)} .
\]
Here \(c_{\rm in}\) counts crossing incoming edges and \(c_{\rm int}\) counts crossing edges within the whole block after any switch.
Every joining edge is counted at its receiving block.
The two constant bit vectors are indexed by \(\mathcal I=\{0,1\}\).
For a bit vector \(\gamma\) let \(Q_{\gamma j}=\tau^{|\{i\mid \gamma_i\ne j\}|}\) for \(j=0,1\).
The final terminal edges are accounted for in
\[
 C(Y)=\mathcal T(Y)_{\mathcal I,*} Q,\qquad
 A(Y)=C(Y)_{11},\qquad B(Y)=\tau^{-r}C(Y)_{10}.
\]
These sums omit the two terminal weights.

For every nonempty balanced word built above, both \(C(Y)\) and \(\mathcal T(Y)_{\mathcal I,\mathcal I}\) have diagonal entries one modulo \(b^2\) and off-diagonal entries divisible by \(b^r\).
For the latter matrix one can attach the final terminal with the prescribed homogeneous outgoing state at zero additional cost.
Opposite terminal states require at least \(r\) crossing edges by the reserved paths.
For equal states the constant selection has monomial one by balance.
Every other selection has positive cut size by connectivity, and this size is even by summing degrees on the selected side of the cut.
This proves the two congruences without needing to enumerate minimum cuts through the modified block.

Work with matrices modulo \(b^{P+r}\) over \(\mathbb Z[1/a][z,z^{-1}]\).
Division of a multiple of \(\tau^r\) by \(\tau^r\) using any lift determines its residue modulo \(b^P\).
Let \(X_0\) be an ordinary block with every weight \(D\), put \(N=b^{P+r}\), and use the word \(\mathcal E=X_0^N\).
Write \(E_0=\mathcal T(\mathcal E)\) and \(U_0=(E_0)_{\mathcal I,\mathcal I}\).
The ordinary matrix \(\mathcal T(X_0)\) reduces modulo \(b\) to the coordinate projection onto \(\mathcal I\) since precisely the two constant assignments have cost zero and both have signed weight zero.
This is the only weight requirement in the [projection calculation of C1015 v3](Yin_C_G1015_v3.md#padding).
It gives \(E_0^2=E_0\), invertibility of \(U_0\), and
\[
                 E_0=(E_0)_{*,\mathcal I}U_0^{-1}(E_0)_{\mathcal I,*}.
\]
For every word beginning and ending with \(\mathcal E\) we have \(\mathcal T(Y)=E_0\mathcal T(Y)E_0\).
Thus for
\[
                  Z(Y)=\mathcal T(Y)_{\mathcal I,\mathcal I}U_0^{-1}
\]
the displayed factorization gives \(\mathcal T(Y)_{\mathcal I,*}=Z(Y)(E_0)_{\mathcal I,*}\).
Multiplication by \(Q\) gives \(C(Y)=Z(Y)C(\mathcal E)\).
For a second such word \(Y'\), use \(E_0\mathcal T(Y')=\mathcal T(Y')\) to obtain \(\mathcal T(YY')_{\mathcal I,*}=Z(Y)\mathcal T(Y')_{\mathcal I,*}\).
Restricting to the constant columns and multiplying by \(U_0^{-1}\) gives \(Z(YY')=Z(Y)Z(Y')\).
For balanced \(Y\) the diagonal and off-diagonal estimates just proved also hold for \(Z(Y)\), since they hold for \(U_0\) and its inverse by the geometric series in \(I_2-U_0\).

<a id="correction"></a>
## Achieving the prescribed Laurent congruence

For a balanced word \(Y_0\) of ordinary blocks alone, let \(P_{Y_0}(z)\) sum \(z^\xi\) over all proper prefixes, with \(\xi\) the signed weight of the prefix.
Include the empty prefix for a nonempty word and put \(P_{\varnothing}=0\).
Only these ordinary words need the [prefix description of minimum cuts in C1015 v3](Yin_C_G1015_v3.md#branches).
In particular \(P_{\mathcal E}=N\equiv0\bmod b\).
These facts and the projection calculation give the hypotheses of [C1015 v3, (4) and (5)](Yin_C_G1015_v3.md#powers) for the inserted words.
More explicitly, for \(0\le j<P\) put
\[
             V_j=Z(\mathcal E Y_0\mathcal E)^{b^j}-I_2 .
\]
Its diagonal entries vanish modulo \(b^{j+1}\), its \(01\) entry vanishes modulo \(b^{r+j}\), and
\[
                   \tau^{-r}(V_j)_{10}\equiv b^jP_{Y_0}(z)
                                      \pmod{b^{j+1}} .
\]
Here \(k=r\ge6\) and both the padding and \(Y_0\) consist entirely of ordinary blocks.

If \(Y\) is balanced with the prescribed padding, append \(b^j\) copies of \(\mathcal E Y_0\mathcal E\) to get \(Y'\).
Then \(C(Y')-C(Y)=Z(Y)V_j C(\mathcal E)\).
In its \(11\) entry every off-diagonal entry of \(V_j\) is multiplied by at least one further factor divisible by \(b^r\).
In its \(10\) entry the multiplier of \((V_j)_{10}\) is one modulo \(b\), each diagonal term brings an additional \(b^r\) and the \(01\) term brings two such factors.
After division in the \(10\) entry this yields
\[
 \begin{aligned}
 A(Y')&\equiv A(Y)\pmod{b^{j+1}},\\
 B(Y')&\equiv B(Y)+b^jP_{Y_0}(z)\pmod{b^{j+1}} .
 \end{aligned}                                                     \tag{11}
\]
Thus the insertion formula holds when \(Y\) contains the modified block.

Start with \(Y=\mathcal E\,Y_*\,\mathcal E\), where \(Y_*\) is the single modified block, and set \(\Gamma(Y)=z^{-D}B(Y)-A(Y)\).
We apply the [correction by ordinary words of C1015 v3](Yin_C_G1015_v3.md#lengths) with target ratio one.
For an integer \(d\) make \(Y_d^-\) out of \(|d|\) unit steps of signed weight from zero to \(d\), followed by \(|d|\) steps back.
A positive step raises just \(R_1\) in \(X_0\) to weight \(D+1\), and a negative step raises just \(L_1\).
Insert a single \(X_0\) at \(d\) to get \(Y_d^+\).
For \(d=0\) the words are empty and \(X_0\), respectively.
Both words are balanced and \(P_{Y_d^+}-P_{Y_d^-}=z^d\), since the extra block contributes one further prefix of signed weight \(d\).

At stage \(j=0,\ldots,P-1\) suppose \(\Gamma(Y)\equiv0\bmod b^j\), automatic at zero.
Let \(S_j\) be the finite support of \(b^{-j}\Gamma(Y)\bmod b\).
For each \(x\in S_j\) choose \(a_{j,x}\in\{1,\ldots,b-1\}\) representing the negative of its coefficient.
This is possible since \(a\) is invertible modulo \(b\).
For \(d=x+D\) append \(a_{j,x} b^j\) copies of \(\mathcal E Y_d^+\mathcal E\) and \((b-a_{j,x})b^j\) copies of \(\mathcal E Y_d^-\mathcal E\).
By (11) the change in \(\Gamma\) for this \(x\) is
\[
 b^j z^{-D}\big(a_{j,x}P_{Y_d^+}+(b-a_{j,x})P_{Y_d^-}\big)
                 \equiv b^j a_{j,x} z^x\pmod{b^{j+1}} .
\]
Applying all corrections for the original \(S_j\) gives the next precision.
The resulting finite word has length in blocks
\[
       2N+1+\sum_{j=0}^{P-1} b^j
           \sum_{x\in S_j}\big(b(2N+2|x+D|)+a_{j,x}\big).
\]
Here the modified block counts once and every copy of the padding counts \(N\) times.
The total number of vertices is two plus \(2r\) times this length plus \(|V(G_0)|\).
Only the ordinary blocks of weights \(D,D+1\) have been appended.

The final word \(Y\) satisfies \(z^{-D}B(Y)\equiv A(Y)\bmod b^P\).
In \(\Psi\) the selections containing \(u\) contribute \(A(Y)-z^{-D}B(Y)\), since selecting both terminals cancels their signed weights and selecting \(u\) alone contributes \(z^{-D}\tau^{-r}\) to the unnormalized sum.
The total signed weight of the graph is zero.
Complementation thus gives the same expression at \(z^{-1}\) for the selections omitting \(u\).
This proves \(\Psi\equiv0\bmod b^P\) and completes (4).

<a id="limits"></a>
## Scope of the obstruction

For a single component the congruence for \(Z_H\) in (4) already bounds each of its coefficients at the prescribed precision.
For the squares the product satisfies the aggregate congruences in (4), and the top independent count on each square violates the necessary component bound.
The connected graphs \(J_n\) satisfy the individual divisibilities as well as (4) for the stated choice of \(m\).
The effect of deleting vertices in (10) prevents the cancellation that full integrality would require.

The [full test of C1015 v3](Yin_C_G1015_v3.md#cuts) requires \(\Psi\equiv0\bmod b^{|E|-r}\) for the graph actually constructed.
Its size depends on the prescribed precision, and the coefficient at \(w(W)\) exhibits the failure of full integrality.
The graphs meet the hypotheses for the [strict sign at one in C1015 v1](Yin_C_G1015_v1.md#sign).
The exclusion (3) leaves \(b=2\) untreated.
The possible size of the deletion losses for general components and the existence of integral examples with \(r/b\to0\) in S79 remain open here.

## Assessment history

### Decision vertex-deletions

| Field | Value |
| --- | --- |
| date | 2026-12-31T11:59 |
| status | proved |
| reason | I adopt (1) through (4) after R3103. I checked the unique last doubling index, the valuation of a product between the restricted matrices, the loss from each deletion and the preservation of the correction calculation after the switch. The connected example refutes the proposed linear bound for the integer in v4. The stronger deletion estimate prevents its use in an integral completion in the stated weight range. Both simultaneous congruences can hold to arbitrarily prescribed finite precision on a larger graph. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C1015 v6](#statement) | For a connected cyclic graph of maximum degree six the integer from the independence polynomial grows exponentially. A necessary deletion inequality for integral cut polynomials excludes this family for denominators at least three under the specified weight condition. Arbitrary fixed initial and Laurent congruences can still hold together. |
| argument | [One block](#block) | The three counts and the cyclic transfer matrix. |
| argument | [Minimum valuation](#slope) | Unique minimizing coefficient from the last doubling. |
| argument | [General deletion inequality](#deletion) | Valuation needed for cancellation by an outside choice. |
| argument | [Application to the cyclic graph](#exclusion) | Cost per deleted block and the remaining runs. |
| argument | [Small weights](#weights) | Two prescriptions with arbitrarily many integral initial coefficients. |
| argument | [Regular graph](#switch) | Insertion in one balanced block with disjoint paths. |
| argument | [Projection](#transfer) | Retention of the two constant states. |
| argument | [Precision](#correction) | Restoring the Laurent congruence with ordinary blocks. |
| argument | [Scope](#limits) | Failure of full integrality and the excluded weight range. |
| dependency | [C1015 v1](Yin_C_G1015_v1.md#statement) | Cut polynomial and terminal hypotheses. |
| dependency | [C1015 v1](Yin_C_G1015_v1.md#sign) | Sign at one. |
| dependency | [C1015 v3](Yin_C_G1015_v3.md#cuts) | Full congruence. |
| dependency | [C1015 v3](Yin_C_G1015_v3.md#branches) | Ordinary branch. |
| dependency | [C1015 v3](Yin_C_G1015_v3.md#transfer) | Conditional sums and transfer matrices. |
| dependency | [C1015 v3](Yin_C_G1015_v3.md#padding) | Projection at the prescribed precision. |
| dependency | [C1015 v3](Yin_C_G1015_v3.md#powers) | Corrections by powers. |
| dependency | [C1015 v3](Yin_C_G1015_v3.md#lengths) | Adding prefixes. |
| dependency | [C1015 v4](Yin_C_G1015_v4.md#statement) | Bounds on each component. |
| dependency | [C1015 v4](Yin_C_G1015_v4.md#valuation) | Multiplicativity and outside choices. |
| dependency | [C1015 v4](Yin_C_G1015_v4.md#size) | Separate components with a weight gap. |
| dependency | [C1015 v4](Yin_C_G1015_v4.md#scaling) | Returning to the original variable. |
| dependency | [C1015 v4](Yin_C_G1015_v4.md#completion) | Doubling with reversed colors. |
| dependency | [C1015 v4](Yin_C_G1015_v4.md#limits) | The numerical question tested. |
| support | [R3094](../audits/reviews/Yin_R_G3094_v1.md#finding) | Review of v3. |
| support | [R3095](../audits/reviews/Yin_R_G3095_v1.md#finding) | Review of v4. |
| review | [R3103](../audits/reviews/Yin_R_G3103_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |

## Current assessment

[Selected decision](#decision-vertex-deletions)
