---
author: Yin
---

# Mahler measure and integrality of cut polynomials with one exceptional edge

<a id="origin"></a>
## Origin of the construction

On 31 December 2026 UTC I proposed [the cut construction](../strategies/Yin_S_G0079.md#mechanism) as a strategy delegate for Sheng Yin under [the continuation decision](../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) for [Lehmer's problem](../tasks/Yin_T_G0002_v1.md#contract).
The weighted graph determines both polynomials in a pencil before any roots are chosen.
The measure bound combines the disk contraction in [Rue10, Remark A4](../literature/pdf/Rue10--arxiv-v1.pdf#page=14) with the [interval inequality of C980 v9](Yin_C_G0980_v9.md#interval).
The comparison of the largest cuts with the first coefficients is a project deduction for [the common edge weight test](../strategies/Yin_S_G0079.md#test).

<a id="statement"></a>
## The measure bound and the restrictions on integer coefficients

Let \(G=(V,E)\) be a finite connected undirected graph with distinct terminals \(u,v\).
Omit loops, which never cross a cut, and count parallel edges separately.
Give each vertex \(i\) a weight \(d_i\in\mathbb Z_{>0}\) and each edge \(f\) a weight \(q_f\in\mathbb Q\cap(0,1)\).
For \(S\subseteq V\), let \(\partial S\) consist of the edges with exactly one endpoint in \(S\), and put
\[
 c(S)=|\partial S|,\qquad w(S)=\sum_{i\in S}d_i,\qquad
 Q(S)=\prod_{f\in\partial S}q_f,\qquad N=w(V).
\]
Write \(\mathcal B\) for the subsets containing exactly one of \(u,v\) and \(\mathcal A\) for all other subsets.
Define
\[
 A(z)=\sum_{S\in\mathcal A}Q(S)z^{w(S)},\qquad
 B(z)=\sum_{S\in\mathcal B}Q(S)z^{w(S)},\qquad F=A-\lambda B.       \tag{1}
\]
The polynomial \(A+sB\) uses one additional edge from \(u\) to \(v\) of weight \(s\), even if \(uv\in E\).
Every original edge keeps its weight.
All graph degrees, cuts, edge counts and adjacency tests below refer to \(G\) before this addition.

For every real \(s\), \(A+sB\) is real, monic and reciprocal of degree \(N\) with constant term one.
All its zeros have modulus one when \(-1\le s\le1\).
For real \(\lambda>1\), the exceptional edge in \(F\) has weight \(-\lambda\) and
\[
  0\le m(F)\le \operatorname{arcosh}\lambda,\qquad
  \lambda>A(1)/B(1)\ \Longrightarrow\ m(F)>0.                     \tag{2}
\]
Here \(m\) is the total natural logarithmic Mahler measure, with the leading coefficient included and all roots counted with multiplicity.
Thus integral outputs satisfying the strict sign condition along a sequence with \(\lambda\to1^+\) would give arbitrarily small positive measures.

For the arithmetic assertions assume that \(G\) is simple, connected, bipartite and \(r\)-regular with \(r\ge2\).
Write \(V=L\sqcup R\) for its color classes, with \(u\in L\) and \(v\in R\), and assume
\[
 c(S)\ge r\quad(S\in\mathcal B),\qquad
 q_f=q=a/b\quad(f\in E),\qquad 0<a<b,\quad \gcd(a,b)=1,           \tag{3}
\]
where \(a,b\) are integers.
Put \(n=|V|\) and \(e=|E|=nr/2\).
For any real \(\lambda\), integrality of \(F\) forces \(\lambda\in\mathbb Q\) and
\[
 v_p(\lambda)\ge r v_p(b)\quad(p\mid b),\qquad
 n-1\ge b^r,\qquad n-2\ge b^r\quad\text{if }r\ge3.               \tag{4}
\]
Here \(v_p(p)=1\) and \(v_p(0)=+\infty\).
These restrictions hold for arbitrary positive integer vertex weights.
For equal vertex weights \(F\) is nonintegral for every real \(\lambda\).

For \(\lambda=q^{-r}\) one has \(F(1)<0\) for all positive integer vertex weights.
In this case \(F\in\mathbb Z[z]\) is equivalent to the simultaneous congruences
\[
 \sum_{\substack{S\in\mathcal A\\ w(S)=j}}
       a^{c(S)} b^{e-r-c(S)}
 -
 \sum_{\substack{S\in\mathcal B\\ w(S)=j}}
       a^{c(S)-r} b^{e-c(S)}
 \equiv 0\pmod{b^{e-r}}\qquad(0\le j\le N).                       \tag{5}
\]
A necessary first congruence in \((\mathbb Z/b\mathbb Z)[z]\) is
\[
 \sum_{\substack{T\in\mathcal B\\ c(T)=r}}
       z^{w(L\triangle T)}
 \equiv z^{w(L)}+z^{w(R)}\pmod b,                                \tag{6}
\]
where \(\triangle\) denotes symmetric difference.
In particular, if every separating cut of size \(r\) isolates a terminal, (6) requires \(b\mid2\).
With \(a=b-1\) and \(r/b\to0\), (2) gives \(m(F)\to0^+\) over the rationals.
For \(K_{r,r}\) with a common edge weight as in (3) and opposite terminals, \(F\) is nonintegral for every choice of positive integer vertex weights and every real \(\lambda\).

<a id="circle"></a>
## Contraction at the vertices

The real pair interaction here is the case \(b_U=1\), \(a_U\in[-1,1]\) of [Rue10, arXiv v1, Example 7(a), pp. 7–8](../literature/pdf/Rue10--arxiv-v1.pdf#page=8).
I checked that example and the Asano contraction in [Lemma A1, pp. 12–13](../literature/pdf/Rue10--arxiv-v1.pdf#page=12) and [Remark A4, p. 14](../literature/pdf/Rue10--arxiv-v1.pdf#page=14) of the same preprint.
The remark attributes the unit disk case to Asano and gives the diagonal quadratic argument used below.
We give the disk argument in full, including the specialization to vertex weights.

For each edge of weight \(t\), including the added edge with \(t=s\), introduce two separate incidence variables \(x,y\) and take the factor
\[
  1+t(x+y)+xy=(1+tx)+(t+x)y.
\]
For \(-1\le t\le1\) and \(|x|<1\), the constant term \(1+tx\) is nonzero and
\[
 |1+tx|^2-|t+x|^2=(1-t^2)(1-|x|^2)\ge0.
\]
Thus the factor is nonzero for \(|y|<1\), including at \(t=\pm1\).
The product over all edges is multiaffine and nonzero when each incidence variable lies in the open unit disk.

Contract two variables at the same vertex by replacing
\[
  \alpha+\beta x+\gamma y+\delta xy
     \quad\text{by}\quad \alpha+\delta Z
\]
with a fresh variable \(Z\).
Fix all the other variables in the open disk.
Before the contraction \(\alpha\ne0\) by setting \(x=y=0\).
If \(\delta\ne0\), both roots of \(\alpha+(\beta+\gamma)X+\delta X^2\) have modulus at least one by setting \(x=y=X\).
Their product is \(\alpha/\delta\), so \(|\alpha|\ge|\delta|\).
This proves nonvanishing for \(|Z|<1\), also immediate when \(\delta=0\).
The polynomial remains multiaffine, so we can repeat the contraction until each vertex has a single variable.

For each vertex, the surviving monomials select either all or none of its original incidence variables.
A set \(S\) of selected vertices therefore contributes the edge weight precisely on the edges crossing its cut, since the terms choosing both or neither endpoint have coefficient one.
Replacing the variable of vertex \(i\) by \(z^{d_i}\) gives \(A+sB\), nonzero for \(|z|<1\) since all \(d_i>0\).
Complementation preserves the cut and terminal separation and takes \(w(S)\) to \(N-w(S)\).
This gives reciprocity for every real \(s\), and the empty and full sets alone supply the constant and leading coefficients, both one.
Reciprocity excludes zeros outside the disk for \(|s|\le1\), proving the circle assertion.

<a id="measure"></a>
## The interval and the sign at one

We use the [Haar probability normalization of Den09 v1, Section 1, pp. 1–2](../audits/literature/Den09/Yin_U001.md#mahler-measure).
For \(P(z)=c\prod_i(z-\alpha_i)\) with \(P(0)\ne0\), the [one-variable calculation in Den09-U001](../audits/literature/Den09/Yin_U001.md#root-formula-scope) follows from [Hay59, Part I, Section 1.2, pp. 3–4, (1.2)](../audits/literature/Hay59/Yin_U001.md#hay59-u001).
The centered Jensen formula adds \(\sum_{|\alpha_i|<1}\log(1/|\alpha_i|)\) to \(\log|P(0)|\), counting multiplicities and allowing boundary zeros.
This gives
\[
 m(P)=\int_0^{2\pi}\log|P(e^{i\theta})|\,\frac{d\theta}{2\pi}
     =\log|c|+\sum_i\log\max\{1,|\alpha_i|\}.
\]
In particular \(m(F)\ge0\).
The contribution from \(\{u\}\) gives \(B(1)>0\).
If \(\lambda>A(1)/B(1)\), it follows that \(F(1)<0\).
Monicity then gives a real root greater than one and hence \(m(F)>0\).

For the upper estimate assume \(\mu=m(F)>0\), since the case \(\mu=0\) already satisfies (2).
The direction \(B\) is real and nonzero, \(B(0)=0\), \(\deg B<N\) and \(N\ge2\).
Every polynomial
\[
 F+tB=A+(t-\lambda)B,\qquad \lambda-1\le t\le\lambda+1,
\]
has all roots on the circle by the preceding argument.
The endpoints are positive.
The [upper bound in C980 v9, (2)](Yin_C_G0980_v9.md#slit) for the real monic reciprocal polynomial \(F\) gives
\[
 \frac{\lambda+1}{\lambda-1}\le\coth^2(\mu/2)
     =\frac{\cosh\mu+1}{\cosh\mu-1}.
\]
Multiplying by the positive denominators gives \(\cosh\mu\le\lambda\), proving (2).

<a id="largest"></a>
## A coefficient containing a largest cut

Assume (3) and the graph hypotheses preceding it.
Regularity gives \(r|L|=e=r|R|\), and simplicity gives \(|L|,|R|\ge r\).
In particular \(n\ge4\) and \(e\ge2r\).
Since all edges cross from \(L\) to \(R\), toggling membership on \(L\) reverses the crossing status of every edge.
It also interchanges \(\mathcal A\) and \(\mathcal B\) because \(L\) contains exactly one terminal.
Thus
\[
 c(L\triangle S)=e-c(S),\qquad c(S)\le e-r\quad(S\in\mathcal A).    \tag{7}
\]
The only sets with cut size \(e\) are \(L,R\), since the only sets with empty cut in a connected graph are \(\varnothing,V\).

Write \(P_j=[z^j]P\) for any polynomial \(P\).
If \(F\) is integral then \(\lambda=(A(1)-F(1))/B(1)\) is rational.
Put \(j=w(L)\) and take \(h=2\) if \(w(L)=w(R)\), \(h=1\) otherwise.
The quantities
\[
 U=b^e A_j/h,\qquad W=b^e B_j/h
\]
are integers.
Indeed, when \(h=2\), complementation pairs the subsets of weight \(j=N/2\) without fixed points, with the same cut and the same separation condition in each pair.
In either case (7) gives \(b^r\mid U\).
Exactly one contribution \(a^e\) to \(W\) comes from cut size \(e\) after accounting for \(h\).
Every other contribution contains a factor of \(b\), so \(W\) is a unit at every \(p\mid b\).

For such a prime,
\[
 U-\lambda W=b^e F_j/h,\qquad
 v_p(b^eF_j/h)\ge e v_p(b)-v_p(h)\ge r v_p(b),
\]
since \(F_j\) is integral, \(e\ge2r\) and \(v_p(h)\le1\).
The same lower bound for \(v_p(U)\) now gives the first assertion in (4), including at \(p=2\).
In particular \(\lambda q^r\) is integral at each prime dividing \(b\).

<a id="weights"></a>
## The first contribution from a nonterminal vertex

Continue to assume \(F\) integral and let \(\epsilon=1\) if \(uv\in E\) and \(\epsilon=0\) otherwise.
The cut of \(\{u,v\}\) has size \(2r-2\epsilon\) by simplicity.
Set
\[
 j_0=\min\left\{d_u+d_v,\ \min_{i\in V\setminus\{u,v\}}d_i\right\}.
\]
Let \(H\) and \(J\) count the nonterminal vertices and the terminals of weight \(j_0\), respectively.
Let \(I\) be one if \(j_0=d_u+d_v\) and zero otherwise.
A subset of weight \(j_0\) containing a nonterminal vertex is a singleton, by positivity of all other weights.
Thus
\[
 F_{j_0}=Hq^r-J\lambda q^r+I q^{2r-2\epsilon},\qquad H+I\ge1.      \tag{8}
\]
For \(p\mid b\) the middle term is integral at \(p\).
If \(I=1\) and \(r>2\epsilon\), the last term has valuation \(-(2r-2\epsilon)v_p(b)\), strictly smaller than the valuations of the other terms.
It would give \(F_{j_0}\) negative valuation.
Hence either \(I=0\) or \(r=2,\epsilon=1\).
In both cases \((H+I)q^r\) is integral at all primes dividing \(b\), so \(b^r\mid H+I\).
Since \(H\le n-2\), this proves the size bounds in (4).

<a id="pairs"></a>
## The first two coefficients for equal vertex weights

When all \(d_i\) equal \(d\), the polynomial in (1) is obtained from the unit vertex weights by the substitution \(z\mapsto z^d\), which preserves and reflects integrality.
Take \(d_i=1\) and suppose \(F\) integral.
The singletons give
\[
 F_1=(n-2)q^r-2\lambda q^r.
\]
At every prime dividing \(b\) both \(F_1\) and \(2\lambda q^r\) are integral by (4).
It follows that \(b^r\mid n-2\), so \((n-2)q^r\) is an integer and
\[
 k=2\lambda q^r\in\mathbb Z.                                      \tag{9}
\]

Among all pairs of vertices, \(2(n-2)\) separate the terminals.
Among the \(nr/2\) adjacent pairs, exactly \(2(r-\epsilon)\) separate them, by choosing one terminal and one of its nonterminal neighbors.
Each adjacent pair has cut size \(2r-2\), and each other pair has cut size \(2r\).
Starting with the latter size for all pairs and correcting the adjacent ones gives
\[
 \begin{aligned}
 F_2={}&q^{2r}\left[\binom n2-2(1+\lambda)(n-2)\right]\\
      &+(q^{2r-2}-q^{2r})\left[nr/2-2(1+\lambda)(r-\epsilon)\right].
 \end{aligned}                                                    \tag{10}
\]
After multiplication by \(2b^{2r}\), the terms containing \(\lambda\) in (10) sum to
\[
 -2k b^r a^{r-2}\big[a^2(n-2)+(b^2-a^2)(r-\epsilon)\big].
\]
This is divisible by \(b^r\) by (9) and \(r\ge2\).
Consequently integrality of \(F_2\) gives
\[
 0\equiv a^{2r-2}
 \left\{a^2[n(n-1)-4(n-2)]
     +(b^2-a^2)[nr-4(r-\epsilon)]\right\}\pmod{b^r}.
\]
Using \(n\equiv2\pmod{b^r}\) and cancelling \(a^{2r-2}\), we obtain
\[
 b^r\mid D,\qquad
 D=2\big[(r+1-2\epsilon)a^2-(r-2\epsilon)b^2\big].                 \tag{11}
\]

<a id="residues"></a>
## Excluding all residues left by the two coefficients

Put \(t=r-2\epsilon\), so \(0\le t\le r\).
If \(t=0\), then \(D=2a^2>0\).
For \(t>0\), equality \(D=0\) would give \(a^2/b^2=t/(t+1)\) with both fractions in lowest terms, hence \(a^2=t\) and \(b^2=t+1\).
This is impossible since \((b-a)(b+a)>1\).
Also \(-rb^2<a^2-t(b^2-a^2)<b^2\), so \(0<|D|<2rb^2\).
Equation (11) and its reduction modulo \(b^2\) therefore require
\[
 b^{r-2}<2r,\qquad b^2\mid 2(r+1-2\epsilon).                       \tag{12}
\]
For \(r=6\) one has \(2^{r-2}=16>12\), and doubling the left side at each increment of \(r\) preserves the strict inequality \(2^{r-2}>2r\).
Since \(b\ge2\), this excludes \(r\ge6\).

For \(r=2\) the possible integers on the right of the divisibility in (12) are \(6,2\), and for \(r=4\) they are \(10,6\).
All three integers \(2,6,10\) are squarefree, so neither degree is possible.
For \(r=3\) the two integers are \(8,4\), and for \(r=5\) they are \(12,8\).
Their only square divisor larger than one is \(4\), forcing \(b=2\) and \(a=1\).
Now \(D=2(1-3t)\).
For \(r=5\), the values \(t=5,3\) give \(D=-28,-16\), neither divisible by \(32\).
For \(r=3\), the values \(t=3,1\) give \(D=-16,-4\), respectively, and only the former is divisible by \(8\).

In the remaining case \(r=3,\epsilon=0,q=1/2\), we have \(n\equiv2\pmod8\) and \(k=\lambda/4\in\mathbb Z\).
Thus \(\lambda\) is an integer and (4) makes it a multiple of \(8\).
Equation (10) reduces to
\[
 128F_2=n^2+4n-28-4\lambda(n+7).
\]
Writing \(n=2+8l\) gives \(n^2+4n-28=-16+64l+64l^2\).
The term \(4\lambda(n+7)\) is divisible by \(32\), so \(128F_2\equiv16\pmod{32}\), contradicting integrality.
This exhausts the equal weight case.

<a id="sign"></a>
## Choosing the exceptional edge from the common weight

Return to arbitrary positive integer vertex weights under (3) and set \(\lambda=q^{-r}\).
Toggling \(v\) is a bijection from \(\mathcal B\) to \(\mathcal A\).
If \(S\in\mathcal B\) and \(l\) edges incident with \(v\) cross its cut, then
\[
 c(S\triangle\{v\})=c(S)+r-2l,\qquad
 q^{c(S\triangle\{v\})}\le q^{-r}q^{c(S)}.
\]
Equality requires \(l=r\).
Since \(G\) is simple and \(r\ge2\), vertex \(v\) has a neighbor \(x\ne u\).
For \(S=\{v,x\}\) the edge \(vx\) does not cross the cut, giving strict inequality.
Summing gives \(A(1)<q^{-r}B(1)\), independent of the vertex weights.

With \(q=(b-1)/b\) and \(r/b\to0\), we have \(b\to\infty\) and
\[
 0<\log\lambda=r\log\left(1+\frac1{b-1}\right)\le\frac r{b-1}\to0.
\]
Thus \(0<m(F)\le\operatorname{arcosh}(q^{-r})\to0\) by (2).

<a id="congruence"></a>
## Simultaneous divisibility and the first reduction

For \(\lambda=q^{-r}\) and any \(q=a/b\) in (3), a set \(S\in\mathcal A\) contributes \(q^{c(S)}\) to \(F_{w(S)}\), while \(S\in\mathcal B\) contributes \(-q^{c(S)-r}\).
Both exponents of \(q\) belong to \([0,e-r]\) by (3) and (7).
Multiplication of each coefficient by \(b^{e-r}\) therefore gives exactly the integer on the left of (5).
This proves necessity and sufficiency of all the congruences in (5).

Reducing these integers modulo \(b\) leaves only the terms with exponent \(e-r\) of \(q\).
In \(\mathcal A\) these are exactly \(S=L\triangle T\) with \(T\in\mathcal B\) and \(c(T)=r\), by (7).
In \(\mathcal B\) they are \(L,R\).
Cancelling the common unit \(a^{e-r}\) gives (6) coefficient by coefficient.
If every separating cut of size \(r\) isolates a terminal, the sets \(T\) on the left are precisely \(\{u\},\{v\}\) and their complements.
All four are distinct since \(n\ge4\).
Evaluation at \(z=1\) gives \(4\equiv2\pmod b\), as claimed.

<a id="example"></a>
## Complete bipartite graphs

In \(K_{r,r}\) take one terminal in each class.
To bound the size of any nonempty proper cut we may replace its defining subset by its complement so its cardinality \(h\) is at most \(r\).
If it has \(i\) vertices in one class and \(h-i\) in the other, the cut size is
\[
 rh-2i(h-i)\ge rh-h^2/2.
\]
For \(h=1\) the exact size is \(r\), and for \(2\le h\le r\) the lower bound is at least \(rh/2\ge r\).
This verifies (3) for the common weight.
Here \(n-1=2r-1<2^r\le b^r\), since \(2^2=4>3\) and each subsequent doubling adds more than two.
Thus (4) excludes every choice of positive integer vertex weights.

For example, let \(b=r^3\), \(a=b-1\) and \(\lambda=q^{-r}\) as \(r\to\infty\).
The sign and the bound in (2) give strictly positive measures tending to zero.
The least positive integer \(D_0\) clearing the coefficients satisfies \(D_0\ge2\).
The leading coefficient of \(D_0F\) is \(D_0\), so \(m(D_0F)=\log D_0+m(F)>\log2\).

<a id="limits"></a>
## Scope of the obstruction

The arithmetic exclusions use (3) together with the stated graph hypotheses.
The size bounds still allow arbitrarily large graphs with unequal vertex weights.
For the choice \(\lambda=q^{-r}\), the first congruence tests only the terms of largest exponent in \(q\).
It remains open here whether a sequence with \(a=b-1\), \(r/b\to0\) and unequal vertex weights can satisfy (5) at every degree.
The argument gives no uniform gap for general cut polynomials or for the [full integer polynomial problem](../tasks/Yin_T_G0001_v1.md#contract).

## Assessment history

### Decision exceptional-edge

| Field | Value |
| --- | --- |
| date | 2026-12-31T09:47 |
| status | proved |
| reason | I adopt (2) through (6) and the examples at their stated graph hypotheses after R3090. I checked the diagonal contraction with all other variables in the open disk, the interval endpoints, the possible factor two at a balanced maximum cut, the two smallest coefficients and the final finite residue cases. At the selected exceptional weight the sign is strict by a terminal flip. Realizing the simultaneous congruences for growing unequal weights remains open. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C1015 v1](#statement) | A single exceptional edge bounds the whole measure by the inverse hyperbolic cosine of its parameter. Regular bipartite graphs satisfy the stated size and valuation restrictions, with exclusions for equal weights and complete bipartite graphs. The specified parameter gives exact simultaneous congruences and a strict sign. |
| argument | [Contraction](#circle) | All circle roots for the interval of edge weights. |
| argument | [Measure](#measure) | Sign and the interval bound with multiplicities. |
| argument | [Maximum cut](#largest) | Terminal connectivity and the prime valuations. |
| argument | [Nonterminal weights](#weights) | Size threshold for arbitrary vertex weights. |
| argument | [Sets of size two](#pairs) | Consequences of integrality for equal weights. |
| argument | [Remaining cases](#residues) | Elimination of the small parameters. |
| argument | [Exceptional edge](#sign) | Strict inequality by changing one vertex. |
| argument | [Divisibility](#congruence) | Exact congruences and the first layer. |
| argument | [Complete bipartite graphs](#example) | Realization before integrality and the clearing cost. |
| argument | [Scope](#limits) | Unexcluded graph and weight choices. |
| dependency | [C980 v9](Yin_C_G0980_v9.md#interval) | Endpoint ratio for the full polynomial. |
| dependency | [C980 v9](Yin_C_G0980_v9.md#slit) | Argument for the upper bound. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#mahler-measure) | Integral convention. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#root-formula-scope) | Extreme terms and the one-variable formula. |
| dependency | [Hay59](../audits/literature/Hay59/Yin_U001.md#hay59-u001) | Jensen at the origin. |
| support | [Rue10](../literature/pdf/Rue10--arxiv-v1.pdf#page=8) | Example 7(a), pair interaction. |
| support | [Rue10](../literature/pdf/Rue10--arxiv-v1.pdf#page=12) | Lemma A1, contraction. |
| support | [Rue10](../literature/pdf/Rue10--arxiv-v1.pdf#page=14) | Remark A4, proof for the disk. |
| review | [R3090](../audits/reviews/Yin_R_G3090_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |

## Current assessment

[Selected decision](#decision-exceptional-edge)
