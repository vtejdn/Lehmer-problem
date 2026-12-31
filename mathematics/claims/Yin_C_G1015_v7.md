---
author: Yin
---

# Factors of the scalar cut sum and the precision required for integrality

<a id="origin"></a>
## The question at one

On 31 December 2026 UTC I developed this project deduction as a proof developer for Sheng Yin under [the continuation of the individual Task](../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) for [the common Lehmer problem](../tasks/Yin_T_G0002_v1.md#contract).
In [the common edge weight test](../strategies/Yin_S_G0079.md#test), evaluation at one removes every vertex weight.
The [cut identity and strict sign in C1015 v3](Yin_C_G1015_v3.md#cuts) give the denominator to test and an upper bound on the absolute value of the sum.
The [finite precision construction there](Yin_C_G1015_v3.md#statement) allows a prescribed precision to be achieved by increasing the graph size.
Its [calculation of the residue classes of lengths](Yin_C_G1015_v3.md#classes) motivated the use of series connections with a common ratio below.
Here I bound the contribution needed from the factors of the scalar polynomial at the precision of the whole graph.
I also construct graphs on which two conditional cut sums have a large common factor, even after imposing congruences of any prescribed finite precision.

<a id="statement"></a>
## Restrictions on the factors and examples in every even degree

Let \(G=(V,E)\) be a finite connected simple \(r\)-regular bipartite graph with parts \(L,R\), even \(r\ge4\), \(n=|V|\) and \(m=|E|=nr/2\).
Let \(u\in L\) and \(v\in R\) have minimum separating cut size \(r\).
Write \(c(S)=|\partial S|\) and let \(\epsilon(S)\) be one if \(S\) contains exactly one terminal and zero otherwise.
For an integer \(b\ge2\) put
\[
 a=b-1,\qquad q=a/b,\qquad t=b/a,\qquad
 \lambda=q^{-r},\qquad M=m-r,\qquad D=M/2 .
\]
With any positive integer vertex weights, the [cut polynomial of C1015 v1](Yin_C_G1015_v1.md#statement) at this exceptional parameter has value
\[
 F(1)=f(q),\qquad
 f(x)=\sum_{S\subseteq V}(-1)^{\epsilon(S)}x^{c(S)-r\epsilon(S)}.
\]
Let \(s\) count the sets of cut size \(r\) containing \(u\) and omitting \(v\).
Define
\[
 U(y)=\sum_{S\subseteq V\setminus\{u,v\}}y^{c(S)/2},
 \qquad U^*(y)=y^D U(1/y),\qquad P(y)=2(U(y)-U^*(y)).
\]
Then \(s\ge2\), and \(U,U^*,P\) have degree \(D\) and leading coefficients \(s,1,2(s-1)\), respectively.
We have
\[
 f(x)=P(x^2),\qquad N=b^M F(1)=-a^M f(t)\in\mathbb Z\setminus\{0\},
 \qquad F(1)\in\mathbb Z\ \Longleftrightarrow\ b^M\mid N.                \tag{1}
\]

### Contributions from the factors

Factor \(P=c_0\prod_i P_i\) with \(c_0\) a positive integer and the \(P_i\) primitive irreducible integer polynomials of positive degree and positive leading coefficient, listed with multiplicity.
For a nonzero integer \(w\) define
\[
 [w]_b=\prod_{p\mid b}p^{v_p(w)},\qquad
 \nu_b(w)=\max\{j\in\mathbb Z_{\ge0}:b^j\mid w\},
\]
where the product runs over primes and \(v_p(p)=1\).
Put
\[
 d_i=\deg P_i,\qquad J_i=b^{2d_i}P_i(q^2),\qquad
 D_\eta=\sum_{i:\ [J_i]_b<b^{2(1-\eta)d_i}}d_i\qquad(0<\eta<1).
\]
Each \(J_i\) is a nonzero integer.
For natural logarithms,
\[
 \nu_b(N)\log b\ \le\ \log[N]_b
 \ \le\ M\log b+D\log(1+q^2)+n\log2-2\eta D_\eta\log b.             \tag{2}
\]
In particular, scalar integrality requires
\[
                    2\eta D_\eta\log b\le D\log(1+q^2)+n\log2.       \tag{3}
\]
Along any sequence with \(F(1)\) integral and \(b/r\to\infty\), for each fixed \(0<\eta<1\) one has \(D_\eta=o(D)\).
This includes the total degree of the factors with leading coefficient coprime to \(b\), and implies
\[
                           \deg\gcd(U,U^*)=o(D).                    \tag{4}
\]
For each such \(\eta\), eventually some \(P_i\) satisfies
\[
 d_i\ge\frac{D}{2\log_2(2(s-1))},\qquad
 [J_i]_b\ge b^{2(1-\eta)d_i}.                                      \tag{5}
\]
Here \(s\le\binom mr\), so the lower bound on the degree is at least a positive absolute constant times \(n/\log n\).

### A factor forced by a subgraph

Consider a subgraph with two distinct designated vertices called ports.
Call the other vertices of the subgraph internal.
Every edge incident to an internal vertex belongs to the subgraph, and neither global terminal is internal.
With the first port omitted, sum \(x^{\text{cut size}}\) over internal memberships with the second port omitted or selected, counting only subgraph edges.
Write the two polynomials as \(X(x),Y(x)\), respectively.
Suppose a monic \(h\in\mathbb Z[x]\) of degree \(e\) divides both entries, with \(h(0)=1\) and \(h(q)\ge1\).
Then
\[
                       \nu_b(N)<M-e+(n-1)\log_b2.                  \tag{6}
\]
In particular \(e\ge(n-1)\log_b2\) excludes scalar integrality.

### Realizations with variable graphs

For every even \(r\ge4\), every integer \(b\ge4\) and every integer \(H\ge1\), there are arbitrarily large graphs satisfying all the graph hypotheses with
\[
             n-2\ge b^r,\qquad b^H\mid N,\qquad b^M\nmid N.          \tag{7}
\]
For fixed \(r,b,H\) the common factors in (6) can be chosen with
\[
 \lim_{n\to\infty}\frac en=
 \begin{cases}
 r/7 & 4\mid r,\\
 k/(k+1) & r=2k,\quad k\ \text{odd}.
 \end{cases}                                                       \tag{8}
\]
These limits are along the constructed sequences.
The networks used successively to correct the residue can have pairwise distinct vertex counts.
The construction allows repeated copies inside the subgraph producing \(h\).
It imposes a congruence on the scalar sum alone.

<a id="cuts"></a>
## The two orientations of a cut

Regularity gives \(c(S)=r|S|-2|E(S)|\), where \(E(S)\) consists of the edges inside \(S\).
All cut sizes are even.
Toggling \(R\) changes \(c(S)\) to \(m-c(S)\) and \(\epsilon(S)\) to \(1-\epsilon(S)\).
The minimum separating cut condition before and after toggling gives \(0\le c(S)-r\epsilon(S)\le M\).
In particular \(f(x)=-x^M f(1/x)\).

For sets omitting both terminals, the empty set gives the unique zero cut by connectivity.
The sets with cut size \(M\) correspond by toggling \(R\) to sets of cut size \(r\) containing \(v\) and omitting \(u\).
Complementation counts these by \(s\).
The sets \(\{u\}\) and \(V\setminus\{v\}\) are distinct examples in the orientation defining \(s\).
Thus \(U(0)=1\) and \(U\) has degree \(D\) with leading coefficient \(s\).
For the pair \(U,U^*\), the reciprocal \(U^*\) is monic with constant coefficient \(s\).
With \(u\) omitted, the separating sum after removal of \(x^r\) is \(U^*(x^2)\).
Complementing all memberships supplies the second orientation of each term.
This gives \(P\) with the stated leading coefficient and \(P(0)=2(1-s)\).

The [strict scalar bounds of C1015 v3](Yin_C_G1015_v3.md#cuts) apply since the graph and terminals satisfy its hypotheses, \(r\ge4\) and \(q=(b-1)/b\).
They give \(-2^{n-1}<f(q)<0\).
Clearing the denominator in \(f(q)\) and using the reciprocal identity now gives (1), including the minus sign.

<a id="product"></a>
## The product at the primes dividing the denominator

We use [Hun74, Lemma III.6.11, pp. 162–163](../audits/literature/Hun74/readme.md#primitive-products) over \(\mathbb Z\) for the primitive factorization.
In particular the product of the primitive integer representatives of the rational irreducible factors is primitive, so its rational multiplier in \(P\) is the positive integer content.
We have
\[
 \sum_i d_i=D,\qquad c_0\prod_i\operatorname{lc}(P_i)=2(s-1),
 \qquad N=c_0\prod_i J_i,
\]
where \(\operatorname{lc}\) denotes the leading coefficient.
The last equality and (1) show that none of the integer evaluations \(J_i\) vanish.

Write \(\mathcal M\) for multiplicative Mahler measure so that \(M\) continues to denote \(m-r\).
We use the [Haar probability integral of Den09 v1, Section 1, pp. 1–2](../audits/literature/Den09/Yin_U001.md#mahler-measure) and the [one-variable formula derived in Den09-U001](../audits/literature/Den09/Yin_U001.md#root-formula-scope) from [Hay59, Part I, Section 1.2, pp. 3–4, (1.2)](../audits/literature/Hay59/Yin_U001.md#hay59-u001).
For \(Q(y)=l\prod_j(y-\alpha_j)\) equal to \(P\) or any \(P_i\) we have \(Q(0)\ne0\).
The centered formula adds \(\sum_{|\alpha_j|<1}\log(1/|\alpha_j|)\) to \(\log|Q(0)|\), allowing zeros on the circle and counting multiplicities.
Hence
\[
 \log\mathcal M(Q)=\int_0^{2\pi}\log|Q(e^{i\theta})|\,\frac{d\theta}{2\pi},
 \qquad \mathcal M(Q)=|l|\prod_j\max(1,|\alpha_j|).
\]
Since every subset contributes one signed monomial to \(P\), the sum of its absolute coefficients is at most \(2^n\).
The integral and the root product give
\[
 c_0\prod_i\mathcal M(P_i)=\mathcal M(P)\le2^n,\qquad
 |J_i|\le(a^2+b^2)^{d_i}\mathcal M(P_i).
\]
Indeed each root in the second estimate contributes \(|a^2-b^2\alpha_j|\le(a^2+b^2)\max(1,|\alpha_j|)\).

The quantity \([w]_b\) is multiplicative and \(b^{\nu_b(w)}\mid[w]_b\).
For the indices counted by \(D_\eta\) use the defining bound on \([J_i]_b\).
For the other indices use \([J_i]_b\le|J_i|\).
As \(\mathcal M(P_i)\ge1\), we obtain
\[
 [N]_b\le 2^n b^{2(1-\eta)D_\eta}(a^2+b^2)^{D-D_\eta}
 \le 2^n b^{M-2\eta D_\eta}(1+q^2)^D .
\]
This proves (2) and (3).
When \(b\) has several distinct prime divisors, the product condition aggregates contributions from those primes.
The exact condition in (1) requires \(v_p(N)\ge Mv_p(b)\) separately at each prime dividing \(b\).

<a id="degree"></a>
## Leading coefficients and the degree of a contributing factor

Since \(D=r(n-2)/4\) and \(n\ge2r\) by simplicity and regularity, \(n/D\) is bounded uniformly.
Thus (3) gives \(D_\eta/D\to0\) for each fixed \(\eta\) in the stated limit.
For any prime \(p\mid b\),
\[
                 J_i\equiv a^{2d_i}\operatorname{lc}(P_i)\pmod p.
\]
It follows that \([J_i]_b=1\) precisely when \(\gcd(\operatorname{lc}(P_i),b)=1\).
Every such factor contributes to \(D_\eta\).
The monic greatest common divisor of \(U,U^*\) over \(\mathbb Q\) has integer coefficients since it divides the monic integer polynomial \(U^*\).
Indeed the primitive product argument above gives a factorization of \(U^*\) in which every primitive factor of positive leading coefficient is monic.
Every factor of this common divisor occurs in \(P\) with at least its multiplicity in the divisor, proving (4).

Every factor omitted from the sum defining \(D_\eta\) has leading coefficient at least two by the congruence.
The number of these factors with multiplicity is at most \(\log_2(2(s-1))\).
Eventually they account for at least \(D/2\) degrees, giving (5).
Two sets with the same cut edges have symmetric difference with empty cut, so specifying the membership of \(u\) distinguishes the two complementary possibilities.
This proves \(s\le\binom mr\).
Using \(\log_2(2(s-1))\le1+r\log_2 m\), \(m\le n^2\) and \(D=r(n-2)/4\) gives the asserted order.

<a id="local"></a>
## A common factor of the two conditional sums

Complementing all memberships in a network interchanges both port values and preserves every cut.
Thus its matrix of conditional sums in the order \(0,1\) of port memberships is
\[
                         \begin{pmatrix}X&Y\\Y&X\end{pmatrix}.
\]
Fix all memberships outside its interior, including the two ports.
The terminal sign and the factor \(x^{-r\epsilon(S)}\) are fixed.
The sum over the interior contributes either \(X\) or \(Y\) times the exterior edge monomial.
It follows that \(h\mid x^r f(x)\), and \(h(0)=1\) gives \(h\mid f(x)\) over \(\mathbb Q\).
Monic division gives an integer quotient of degree \(M-e\).
In particular \(e\le M\).

The integer \(B_h=b^e h(q)\) satisfies \(B_h\equiv a^e\bmod b\) by monicity, and \(B_h\ge b^e>0\).
Evaluating the quotient shows \(B_h\mid N\).
Coprimality with \(b\) and the [strict scalar bounds](#cuts) give
\[
 b^{\nu_b(N)+e}\le b^{\nu_b(N)}B_h\le |N|<b^M 2^{n-1}.
\]
This proves (6).

<a id="ports"></a>
## Networks with ports of degree one

In the constructions let \(k=r/2\).
All networks in a connection are initially disjoint.
A series connection identifies the second port of one network with the first port of the next, summing over the common membership.
Its conditional matrix is the product of the matrices.
Its minimum separating cut is the smaller of the two minima, since different outer memberships force a change across at least one network and the other network can have constant membership.
For parallel connections identify corresponding ports, keeping the interiors disjoint.
The entries multiply separately and the minimum separating cut sizes add.

The matrices above have eigenvectors \((1,1)\) and \((1,-1)\) with eigenvalues \(X+Y,X-Y\).
If a monic integer polynomial divides both eigenvalues of a product, it divides both entries of the resulting matrix by taking half their sum and half their difference over \(\mathbb Q\) and then performing monic division over \(\mathbb Z\).
A common factor of the entries persists under either type of connection.

Use a connected simple bipartite network \(W\) with opposite ports of degree one, no edge between the ports and internal degrees \(r\).
Denote its edge count by \(m_0\) and its conditional entries by \(X,Y\).
Then \(X(0)=1\), \(Y(0)=0\), \(\deg X<m_0\) and \(Y\) is monic of degree \(m_0\).
Indeed the only assignment with no cut edges and first port omitted is the empty set.
Cutting every edge requires the bipartition with the first port omitted, uniquely by connectivity, and this selects the other port.
In particular \(X(q)\ge1\) and \(Y(q)>0\).
The number of internal vertices is \(2(m_0-1)/r\) by the degree sum.

For any integer \(l\ge r\), take the bipartite graph on \(L_i,R_i\) with indices modulo \(l\) and edges \(L_iR_{i+j}\) for \(0\le j<r\).
Delete \(L_0R_0\).
The edges with \(j=1,2\) give a spanning cycle, since following a shift of two and reversing a shift of one advances the left index by one.
Thus the remaining graph is connected without bridges.
Attach one new port to each of \(R_0,L_0\).
This gives \(W\) of arbitrarily large size with opposite ports.
More generally, use \(p\ge1\) such deleted graphs in order, connecting the exposed \(L_0\) of each graph to the exposed \(R_0\) of its successor.
Attach the ports at the first \(R_0\) and the last \(L_0\).
All internal degrees are \(r\), and precisely the \(p+1\) connecting and port edges are bridges.
Each bridge separates the ports, so there are \(p+1\) minimum cuts with a specified orientation, each of size one.
The lengths \(l\) may vary independently.

All copies used for different connections have fresh interiors.
Opposite ports can be assigned either order of the two colors by interchanging the color classes of a copy.
A series of networks with opposite ports therefore has opposite outer ports for an odd number of terms and equally colored outer ports for an even number.
In parallel connections of networks with opposite ports we match their colors.
The absence of a direct port edge in each network of degree one ensures simplicity even when multiple copies join the same two vertices.

<a id="rows"></a>
## Two small matrices for degrees divisible by four

Suppose \(r=4d\), so \(k=2d\).
First use the following matrices of edge multiplicities from the left vertices to the right vertices, with both lists indexed from zero and with ports \(L_0,R_0\).
\[
 A=\begin{pmatrix}
 1&0&0&1\\0&1&1&2\\0&1&2&1\\1&2&1&0
 \end{pmatrix},
 \qquad
 B=\begin{pmatrix}
 1&0&0&1\\0&0&2&2\\0&2&2&0\\1&2&0&1
 \end{pmatrix}.
\]
Each gives a connected bipartite multigraph with fourteen edges, port degrees two and all remaining degrees four.
For \(A\) one can reach \(L_1,L_2\) through \(R_3\) and \(L_3\) through \(R_0\) from \(L_0\).
For \(B\) one reaches \(L_1,L_3\) through \(R_3\) and \(L_2\) through \(L_1,R_2\).
In both cases every right vertex has a neighbor.
In addition to the direct edge there is a path \(L_0R_3L_1R_1L_3R_0\) for \(A\) and \(L_0R_3L_3R_0\) for \(B\).
Thus the minimum separating cut size is two in each case.

For an edge variable \(z\), let \(E_+(A)\) denote the sum of the two conditional entries of \(A\), and \(E_-(B)\) the first entry minus the second for \(B\).
Fix the left memberships \((0,i,j,l')\) and let \(u_h\) count the edges from selected left vertices into column \(h\).
For \(A,B\) respectively these four counts are
\[
 (l',\,i+j+2l',\,i+2j+l',\,2i+j),\qquad
 (l',\,2j+2l',\,2i+2j,\,2i+l').
\]
Column zero gives \(z^{l'}\pm z^{2-l'}\).
Each other column gives \(z^{u_h}+z^{4-u_h}\) by summing over its two memberships.
Put \(y=z^2\), \(w=1+y\), \(g=1+y^2\), \(v_1=zw\), \(v_2=2y\).
The latter column factors for counts \(0,1,2,3,4\) are \(g,v_1,v_2,v_1,g\), in order.
The eight contributions are
\[
\begin{array}{c|cc}
 (i,j,l') & E_+(A) & E_-(B)\\ \hline
 (0,0,0)& w g^3 &(1-y)g^3\\
 (0,0,1)& 2z v_2 v_1 g &0\\
 (0,1,0)& w v_1^2v_2 &(1-y)v_2^2g\\
 (0,1,1)& 2z v_1^3 &0\\
 (1,0,0)& w v_1^2v_2 &(1-y)g v_2^2\\
 (1,0,1)& 2z v_1v_2^2 &0\\
 (1,1,0)& w v_2v_1^2 &(1-y)v_2^2g\\
 (1,1,1)& 2z g^2v_1 &0 .
\end{array}
\]
Since \(g+2y=w^2\), summing gives
\[
\begin{aligned}
 E_+(A)
 &=w\bigl(g^3+4y^2g+8y^2w^2+8y^3+2yg^2\bigr)
   =w^3(g^2+12y^2),\\
 E_-(B)
 &=(1-y)g(g^2+12y^2),\\
 g^2+12y^2&=1+14z^4+z^8 .
\end{aligned}
\]

<a id="four"></a>
## A common factor from the two different eigenvalues

Replace each individual edge in each multigraph by \(d\) parallel copies of \(W\) with the endpoints as ports.
The networks are now simple with opposite ports of degree \(k\) and internal degrees \(r\).
Each of the two edge-disjoint paths displayed or specified above gives \(d\) edge-disjoint paths by using a path through each copy.
The singleton port cut gives the matching upper bound \(k\).

For fixed original vertex memberships, each original edge gives \(X^d\) for equal endpoints and \(Y^d\) for different endpoints.
Consequently the two eigenvalues calculated above become \(X^{14d} E_+(A)\) and \(X^{14d} E_-(B)\) with \(z=(Y/X)^d\).
Here \(X\ne0\) as a polynomial.
Clearing the denominators gives respectively
\[
 (X^{2d}+Y^{2d})^3 h,\qquad
 (X^{2d}-Y^{2d})(X^{4d}+Y^{4d})h,\qquad
 h=X^{8d}+14X^{4d}Y^{4d}+Y^{8d}.
\]
Join the two networks in series.
The common vertex has degree \(2k=r\).
The first eigenvalue of the product contains the factor from \(A\) and the second contains the factor from \(B\).
Since \(Y\) is monic of degree \(m_0>\deg X\), \(h\) is monic of degree \(e=8dm_0\).
Also \(h(0)=1\) and \(h(q)\ge X(q)^{8d}\ge1\).
Thus both entries are divisible by \(h\).

The two outer ports now have the same color.
Append in series a fixed network consisting of \(k\) parallel networks of degree one from the [construction above](#ports).
This makes the outer ports opposite, of degrees \(k\), with minimum separating cut size \(k\).
The vertex created by the last identification has degree \(r\).
Call the resulting network \(T\).

<a id="twice"></a>
## A common factor when half the degree is odd

Let \(r=2k\) with \(k\ge3\) odd.
Take a series of three networks consisting respectively of \(2,r-2,2\) parallel copies of \(W\).
Both joining vertices have degree \(r\).
The first network contributes \(h=X^2+Y^2\) to the sum eigenvalue of the product.
The middle network contributes \(X^{r-2}-Y^{r-2}\) to the difference eigenvalue.
Since \(4\mid r-2\), this last polynomial is divisible by \(X^4-Y^4=(X^2-Y^2)h\).
Thus both entries contain \(h\), which is monic of degree \(e=2m_0\), with \(h(0)=1\) and \(h(q)\ge X(q)^2\ge1\).

The three networks in series have opposite outer ports of degree two and minimum separating cut size two.
Join \(k-2\) further fixed networks of degree one in parallel between these outer ports.
This preserves the factor and gives a simple network \(T\) with opposite ports of degrees \(k\), minimum separating cut size \(k\) and internal degrees \(r\).

<a id="residue"></a>
## The scalar condition on two branches

In either construction, keep \(T\) as part of the first of two branches from \(u\) to \(v\).
Each branch will be a series of networks with port degrees and minimum separating cut size \(k\), all internal degrees \(r\), and opposite ports.
The number of networks in each series will be odd, counting \(T\) as one.
Use disjoint interiors and identify only corresponding end ports between branches.
The graph is simple since none of the networks has an edge between its ports.
The color classes can be chosen consistently with \(u\in L,v\in R\).
Each series identification and both global terminals have degree \(2k=r\).
The graph is connected, and the two minima add to \(r\).

Fix \(H\ge1\).
Work modulo \(b^H\) in \(\mathbb Z[1/a]\), whose quotient is \(\mathbb Z/b^H\mathbb Z\) because \(a\) is coprime to \(b\).
For a network with port degrees and minimum separating cut size \(k\), write its entries at \(t\) as \(C,t^k E\), removing the power \(t^k\) from every separating term before reduction.
The minimum cut ensures \(E\in\mathbb Z[1/a]\).
Connectivity gives \(C\equiv1\bmod b\), so \(C\) is invertible modulo \(b^H\).
The residue of \(E\) modulo \(b\) counts minimum separating cuts with the first port omitted and the second selected.
Put \(R_0=E/C\) in the quotient ring.

Series composition multiplies the conditional matrices, so the ratios combine by
\[
        z_1\oplus z_2=\frac{z_1+z_2}{1+t^{2k}z_1z_2}.                \tag{9}
\]
The denominator is one modulo \(b\).
The formula is associative and commutative with identity zero and inverse \(-z_1\) for \(z_1\).
Indeed the threefold numerator after clearing the inner denominator is \(z_1+z_2+z_3+t^{2k}z_1z_2z_3\) and the denominator is \(1+t^{2k}(z_1z_2+z_1z_3+z_2z_3)\).

For completed branches with entries \(C_i,t^k E_i\) and ratios \(R_i=E_i/C_i\), the nonseparating sum with \(u\) omitted is \(C_1C_2\).
The separating sum with \(u\) omitted before removal of \(t^r\) is \(t^{2k}E_1E_2\).
By (1) and the complementary orientations we obtain
\[
 f(t)=2(C_1C_2-E_1E_2),\qquad
 N\equiv-2a^M C_1C_2(1-R_1R_2)\pmod{b^H}.                           \tag{10}
\]
In the equality we take the entries before reduction.
Thus the exact test at this precision is \(2(1-R_1R_2)=0\) in the quotient.
We will achieve the sufficient condition \(R_1R_2=1\), keeping the factor two in the test also for even \(b\).

<a id="lift"></a>
## Correcting the residue with distinct networks

For any unit \(z\) modulo \(b^H\), write \([l]_\oplus z\) for the \(l\)-fold sum using (9), starting at zero.
We have
\[
              [b^j]_\oplus z\equiv b^jz\pmod{b^{j+1}}
                        \qquad(0\le j<H).                           \tag{11}
\]
Indeed for \(l\ge1\) the numerator and denominator for \([l]_\oplus z\) are
\[
 \sum_{\substack{1\le i\le l\\ i\ {\rm odd}}}
      \binom li t^{k(i-1)}z^i,\qquad
 \sum_{\substack{0\le i\le l\\ i\ {\rm even}}}
      \binom li t^{ki}z^i .
\]
This follows by taking the \(l\)-th power of the matrix with diagonal entries one and off-diagonal entries \(t^kz\), expanding and removing \(t^k\) from the off-diagonal polynomial before reduction.
The denominator is one modulo \(b\).
For \(l=b^j\), \(i\ge3\) odd and \(p\mid b\), the identity \(i\binom li=l\binom{l-1}{i-1}\) gives
\[
 v_p\left(\binom li t^{k(i-1)}\right)
 \ge jv_p(b)-v_p(i)+k(i-1)v_p(b)\ge(j+1)v_p(b),
\]
since \(v_p(i)\le i-1\) and \(k\ge2\).
The linear term is \(b^jz\), proving (11) also at \(p=2\).

It follows that \(l\mapsto[l]_\oplus z\) for \(0\le l<b^H\) takes every residue exactly once.
In fact, to lift a value modulo \(b^j\), replacing \(l\) by \(l+d b^j\), \(0\le d<b\), adds \(d b^j z\) modulo \(b^{j+1}\) by (9) and (11).
Each new denominator in (9) for such an addition is one modulo \(b^{j+1}\).
Beginning at \(j=0\) gives the assertion by induction since \(z\) is a unit.
The same matrix expansion at \(l=b^H\) gives \([b^H]_\oplus z=0\) modulo \(b^H\).

For each correcting network use \(k\) parallel networks of degree one, each made from \(b\) deleted graphs as in the [construction of the ports](#ports).
Each network of degree one has \(b+1\) possible minimum cuts for the given orientation.
Their parallel combination has \((b+1)^k\) choices by independence of the interiors and the equality condition in the sum of the cut sizes.
Its ratio is one modulo \(b\).
By varying the sizes of the deleted graphs we obtain infinitely many correcting networks with distinct vertex counts.
Since there are only \(b^H\) residues, infinitely many have a common ratio \(z\) modulo \(b^H\).
Fix a list of \(2b^H\) of these networks of distinct sizes, and choose a further one for the entire second branch, with unit ratio \(R_2\).
Also fix an optional network consisting of \(k\) parallel networks of degree one with just one deleted graph in each.
It has \(2^k\) minimum cuts in the given orientation.
The list can be chosen to avoid the size of the optional network.

For any \(T\) constructed above, start the first branch with \(T\).
The target for its final ratio is the ordinary multiplicative inverse \(R_2^{-1}\).
If the current ratio is \(z_0\), the required sum of the corrections is \((-z_0)\oplus R_2^{-1}\).
The first \(l\) members of the list realize this sum for some \(0\le l<b^H\).
For odd \(b\) increase \(l\) by \(b^H\) if necessary to make \(l\) even, preserving the ratio.
The first branch then has \(1+l\) networks.

For even \(b\), if \(l\) is already even keep this choice.
If \(l\) is odd, append the optional network immediately after \(T\) and solve again for the number \(l'\) of list members using the new current ratio.
Modulo two, (9) is addition and \(z\) is odd.
The optional network has ratio zero modulo two, so \(l'\equiv l\bmod2\).
The branch now has \(2+l'\) networks, again odd.
All the choices fit the fixed list and give (10) with \(R_1R_2=1\).
This proves \(b^H\mid N\) with the required terminal colors.

<a id="size"></a>
## Comparison with the precision of the whole graph

Fix \(r,b,H\) as in (7) and fix all auxiliary networks and the correction list before enlarging \(W\).
Only the copies of \(W\) in the specified part of \(T\) grow.
For each size of \(W\) choose the corrections as above.
The number of vertices outside those copies' interiors is bounded independently of \(m_0\), since the choice uses a bounded list of fixed graphs.
The subgraph \(T\) meets the exterior only at its ports and contains neither global terminal in its interior, so (6) applies to its common factor for every choice.

For \(r=4d\) there are \(28d\) copies of \(W\) in the replacements.
For \(r=2k\) with \(k\) odd there are \(2+(r-2)+2=2(k+1)\) copies in the three networks in series.
Using the internal vertex count of \(W\), we have respectively
\[
 \begin{aligned}
 n&=28d\,\frac{2(m_0-1)}r+O_{r,b,H}(1),& e&=8dm_0,\\
 n&=2(k+1)\,\frac{2(m_0-1)}r+O_{r,b,H}(1),& e&=2m_0 .
 \end{aligned}
\]
Here the bounded terms refer to the fixed choices just made.
Taking \(m_0\to\infty\) gives (8).
Both limits exceed \(1/2\), and \(\log_b2\le1/2\) for \(b\ge4\).
For all sufficiently large \(W\), therefore, \(e\ge(n-1)\log_b2\), \(M>H\) and \(n-2\ge b^r\).
Equation (6) excludes \(b^M\mid N\), completing (7).
The size condition meets the [necessary bound in C1015 v1](Yin_C_G1015_v1.md#weights) for integrality of the whole polynomial.

<a id="limits"></a>
## Scope of the obstruction

The correction list has pairwise nonisomorphic members by their different sizes, and the length needed can depend on \(W\).
The proof uses one residue repeatedly in (9) and identical copies of \(W\) in the factor calculations.
No assertion of aperiodicity of the entire graph, of distinctness of all its subgraphs or of a prescribed lower bound on the number of corrections is made.
The list and its members may grow with the prescribed \(H\).
The proof gives divisibility by \(b^H\) without specifying the largest exponent attained in (7).

The estimates leave open whether the factors of every admissible graph must violate (3) as \(b/r\to\infty\).
In particular, a large irreducible factor with leading coefficient divisible by a prime of \(b\) can escape the common divisor test.
Scalar integrality alone would leave the [simultaneous coefficient conditions](Yin_C_G1015_v1.md#congruence) unresolved.
The exclusions above concern the specified cut construction for [the individual Lehmer Task](../tasks/Yin_T_G0001_v1.md#contract).

## Assessment history

### Decision scalar-factors

| Field | Value |
| --- | --- |
| date | 2026-12-31T11:59 |
| status | proved |
| reason | I adopt (1) through (11) and the limiting consequences after R3104. I checked both orientations, the total degree loss at denominators with several prime factors, both matrix calculations producing a common monic factor, the lift with the required parity and the size comparison after fixing a correction list. The individual valuations in (1) remain necessary even when the aggregate estimate holds. The examples distinguish any prescribed scalar precision from the precision of the resulting graph and allow repeated interior copies. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C1015 v7](#statement) | An integral value at one would require almost all the degree in irreducible factors whose evaluations have a large part supported at primes of the denominator. A sufficiently large common monic factor of two conditional sums prevents integrality. The two constructions realize this obstruction even after correcting the scalar congruence to any prescribed finite precision. |
| argument | [Orientations](#cuts) | Exact numerator at one and its sign. |
| argument | [Prime factors](#product) | Total degree losing a fixed proportion of the required precision. |
| argument | [Leading coefficients](#degree) | Size of a necessary irreducible factor. |
| argument | [Conditional sums](#local) | Exclusion by a common monic factor. |
| argument | [Series and parallel connections](#ports) | Degree one ports and control of the minimum cuts. |
| argument | [Two finite matrices](#rows) | An eigenvalue calculation by eight assignments. |
| argument | [First construction](#four) | Half the degree even. |
| argument | [Second construction](#twice) | Half the degree odd. |
| argument | [Scalar congruence](#residue) | Composition law and the factor two. |
| argument | [Correction](#lift) | Networks of different sizes and the required parity. |
| argument | [Final comparison](#size) | Positive proportions of the vertex count. |
| argument | [Scope](#limits) | Scalar precision and repeated copies. |
| dependency | [C1015 v1](Yin_C_G1015_v1.md#statement) | Parameters and the weighted polynomial. |
| dependency | [C1015 v1](Yin_C_G1015_v1.md#weights) | Vertex count required by the coefficients. |
| dependency | [C1015 v1](Yin_C_G1015_v1.md#congruence) | Simultaneous conditions. |
| dependency | [C1015 v3](Yin_C_G1015_v3.md#cuts) | Toggling and strict bounds at one. |
| dependency | [C1015 v3](Yin_C_G1015_v3.md#statement) | Full precision in the graph size. |
| dependency | [Hun74](../audits/literature/Hun74/readme.md#primitive-products) | Primitive irreducible factors. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#mahler-measure) | Torus average. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#root-formula-scope) | Leading coefficient in the root formula. |
| dependency | [Hay59](../audits/literature/Hay59/Yin_U001.md#hay59-u001) | Jensen comparison at the center. |
| support | [C1015 v3](Yin_C_G1015_v3.md#classes) | Earlier comparison for a repeated length. |
| review | [R3104](../audits/reviews/Yin_R_G3104_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |

## Current assessment

[Selected decision](#decision-scalar-factors)
