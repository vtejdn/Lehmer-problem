---
author: Yin
---

# Odd regular degree and simultaneous congruences for cut polynomials

<a id="origin"></a>
## The question about minimum cuts

On 31 December 2026 UTC I developed this project deduction as a strategy delegate for Sheng Yin under [the continuation decision](../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) for [Lehmer's problem](../tasks/Yin_T_G0002_v1.md#contract).
The [common edge weight test](../strategies/Yin_S_G0079.md#test) asks whether many minimum terminal cuts can cancel the denominators at a largest cut while the first coefficients are integral.
The [first congruence](Yin_C_G1015_v1.md#congruence) and [the obstruction from vertices of odd degree](Yin_C_G1015_v2.md#odd) locate the related questions in this family.
The main researcher reported a separate argument for odd degrees with a more general exceptional parameter.
Here the choice \(q^{-r}\) allows a direct expansion involving all the vertices.
I give the cut identities and the divisibility arguments in full, including the construction for even \(r\).
As the proof developer I checked the divisibility after removing \(t^k\) from a branch entry and the contribution of the two complementary orientations at even \(b\).
All proof inputs are given here, without reliance on a sibling Claim, an external theorem or a numerical experiment.

<a id="statement"></a>
## The obstruction and the realizable congruences

Let \(G\) be a connected simple \(r\)-regular bipartite graph with parts \(L,R\), \(n\) vertices and \(m=nr/2\) edges, where \(r\ge3\).
Let \(u\in L\) and \(v\in R\) have minimum separating cut size \(r\).
Assign a positive integer weight to every vertex.
For a vertex subset \(S\), write \(c(S)\) for its edge boundary size, \(\epsilon(S)\) for the indicator that it contains exactly one terminal and \(w(S)\) for the sum of the weights in \(S\).
For an integer \(b\ge2\) put
\[
a=b-1,\qquad q=a/b,\qquad t=b/a,\qquad M=m-r,\qquad
\Delta(S)=w(S\cap R)-w(S\cap L).
\]
Consider
\[
\begin{aligned}
 F(z)&=\sum_S(-1)^{\epsilon(S)}q^{c(S)-r\epsilon(S)}z^{w(S)},\\
 \Psi(z)&=\sum_T(-1)^{\epsilon(T)}t^{c(T)-r\epsilon(T)}z^{\Delta(T)},\\
 f(x)&=\sum_S(-1)^{\epsilon(S)}x^{c(S)-r\epsilon(S)}.
\end{aligned}
\]
All Laurent polynomial congruences are coefficientwise in \(\mathcal R=\mathbb Z[1/a][z,z^{-1}]\).

### General conclusions

One has
\[
 F(z)=-q^M z^{w(L)}\Psi(z),\qquad
 F\in\mathbb Z[z]\ \Longleftrightarrow\ \Psi\equiv0\pmod{b^M},
 \qquad -2^{n-1}<F(1)<0.
\]
For odd \(r\), integrality of \(F(1)\) implies \((2b-1)^{n/2}\mid F(1)\), which excludes every \(b\ge3\).
For even \(r\), the zero of \(f\) at \(-1\) is simple, with
\[
 f'(-1)=-2^{n-1}\bigl(r-\mathbf1_{\{uv\in E(G)\}}\bigr).
\]

### The graphs for even degree

Fix even \(r\ge4\), \(b\ge3\), \(s\in\{1,2\}\) and \(k=r/s\).
For each integer \(\ell\ge1\) join \(u\) and \(v\) by \(s\) branches with disjoint interiors, each consisting of \(\ell\) blocks.
Each block is \(K_{r,r}\) with the edges \(R_iL_i\) removed for \(1\le i\le k\), using local labels \(R_i\in R,L_i\in L\) for \(1\le i\le r\).
Its first \(k\) vertices in \(R\) receive the incoming edges and its first \(k\) vertices in \(L\) supply the outgoing edges.
Join \(u\) to the incoming vertices of the first block, join successive blocks by the \(k\) edges \(L_iR_i\) between them, and join the last outgoing vertices to \(v\).

These graphs satisfy the hypotheses above, with
\[
 n=2+2rs\ell,\qquad m=r+sr^2\ell,\qquad M=sr^2\ell.
\]
The minimum separating sets containing \(u\) form a product of \(s\) chains of size \(\ell+1\) under inclusion.
This gives a single chain for \(s=1\) and crossing minimum cuts for \(s=2\).

### Simultaneous conditions and lengths

For one branch fix the memberships of \(u,v\) to be \(i,j\in\{0,1\}\).
Let \(C_{ij}(\ell)\) be the sum of \(t^c\) over all assignments of the internal vertices, counting just the cut edges of this branch, including its terminal edges.
Put
\[
 A_\ell=C_{11}(\ell),\qquad B_\ell=t^{-k}C_{10}(\ell).
\]
These scalars belong to \(\mathbb Z[1/a]\).

For all positive integers \(H,K\) there are arbitrarily large lengths \(\ell\) and positive integer weights on these graphs such that
\[
 \Psi\equiv0\pmod{b^H},\qquad
 [z^j]F\in\mathbb Z\quad(0\le j\le K),\qquad
 [z^{K+1}]F\notin\mathbb Z.                                      \tag{1}
\]
For every length, the first condition in (1) requires
\[
 2(A_\ell^s-B_\ell^s)\equiv0\pmod{b^H}.                              \tag{2}
\]
For all \(\ell\ge H+k\), the lengths satisfying (2) comprise one distinct residue class modulo \(b^H\) for each \(\rho\in\mathbb Z/b^H\mathbb Z\) with \(2(1-\rho^s)=0\).
The class for \(\rho\) is characterized by \(B_\ell\equiv\rho A_\ell\pmod{b^H}\).
For each such \(\rho\) the [construction](#lengths) gives a length \(L_\rho\ge H+k\) in its class and realizes (1) at every length
\[
 \ell=L_\rho+d b^H,\qquad d\in\mathbb Z_{\ge0}.
\]
Thus (2) suffices for (1) whenever \(\ell\ge\max_{2(1-\rho^s)=0}L_\rho\).
The two terminals in the construction have weight \(s(K+2)\), and the other weights belong to \(\{1,K+1,K+2,K+3\}\).

For odd \(b\) one may cancel \(2\) in (2).
For every even \(b\) in this construction, cancellation would discard realizable lengths already for \(s=1\).

For \(s=1\), if full integrality holds at two lengths \(\ell_2>\ell_1>r\) with the same \(r,b\), even with different weights, then \(b^{\ell_1-r}\mid\ell_2-\ell_1\).

<a id="cuts"></a>
## Complementing membership on one side

The change \(S=L\triangle T\) replaces \(c(T)\) by \(m-c(T)\), \(\epsilon(T)\) by \(1-\epsilon(T)\) and \(w(T)\) by \(w(L)+\Delta(T)\).
It gives the stated identity for \(F\).
All exponents of \(q\) lie between zero and \(M\), since the minimum cut hypothesis applies both before and after the change.
Thus \(b^M F\) has integer coefficients.
Multiplication by \(a^M\) and by a Laurent monomial preserves divisibility by \(b^M\) in \(\mathcal R\).
For integers, divisibility by \(b^M\) in \(\mathbb Z[1/a]\) agrees with ordinary divisibility since \(\gcd(a,b)=1\).
This gives the equivalence.
In particular, reducing \(\Psi\) modulo \(b\) retains the empty and full sets and the minimum separating sets.
Thus \(\Psi\equiv0\pmod b\) is equivalent, after multiplication by \(z^{w(L)}\), to
\[
 \sum_{\epsilon(T)=1,\ c(T)=r}z^{w(L\triangle T)}
 \equiv z^{w(L)}+z^{w(R)}\pmod b.
\]

Pair each nonseparating \(S\) with \(S\triangle\{u\}\).
The increase in the cut size is at most \(r\), so the negative term at one has magnitude at least the positive term.
For \(S=\{x\}\) with \(x\) a neighbor of \(u\) different from \(v\), the increase is \(r-2\), giving a strict inequality in this pair.
Every negative term has magnitude at most one by the minimum cut hypothesis.
The \(2^{n-1}\) pairs give the asserted strict bounds.

<a id="parity"></a>
## Expansion at the edge weight minus one

The two color classes have equal size by regularity, so \(n\) is even.
Since \(c(S)\equiv r|S|\pmod 2\), for odd \(r\) the coefficient of \(h^j\) in \(f(-1+h)\) is
\[
 (-1)^j\sum_S(-1)^{|S|}\binom{c(S)-r\epsilon(S)}{j}.
\]
For membership variables \(x_i\) each edge \(ij\) contributes \(x_i+x_j-2x_ix_j\) to the cut size.
The same expression for \(u,v\) gives \(\epsilon(S)\).
The binomial polynomial therefore has degree at most \(2j\) in the membership variables.
If \(2j<n\), every monomial omits a variable whose two values cancel in the alternating sum.
Hence \(f(x)=(1+x)^{n/2}g(x)\) with \(g\in\mathbb Z[x]\) of degree at most \(M-n/2\).
It follows that \((2b-1)^{n/2}\) divides \(b^M f(a/b)\).
Since \(\gcd(2b-1,b)=1\), an integer \(F(1)=f(a/b)\) is divisible by the same power.
For \(b\ge3\) this power exceeds \(2^{n-1}\), contradicting the strict bounds.

For even \(r\) all the exponents in \(f\) are even, and equal numbers of separating and nonseparating sets give \(f(-1)=0\).
The derivative is
\[
 -\sum_S(-1)^{\epsilon(S)}\bigl(c(S)-r\epsilon(S)\bigr).
\]
In the cut size sum, every edge other than \(uv\) omits at least one terminal, so toggling that terminal cancels its contribution.
The signed sum of \(\epsilon(S)\) equals \(-2^{n-1}\), giving the stated derivative.

<a id="branches"></a>
## Minimum cuts in the branches

Each of the \(k\) deleted edges in a block frees one endpoint on each side for the joining edges.
The degrees are therefore \(r\), including the terminal degrees \(sk\).
The construction is simple and bipartite, and each block is connected since two vertices on the same side share at least \(r-2\) neighbors.
Counting the vertices and degrees gives the formulas for \(n,m,M\).

In each block join the \(k\) incoming vertices to the \(k\) outgoing vertices by the matching \(R_iL_{i+1}\) with indices cyclically ordered from \(1\) to \(k\).
This uses available edges because \(k\ge2\).
The matching and the joining edges give \(k\) edge-disjoint paths through a branch.
A separating cut uses at least one edge per path, and any one of the \(\ell+1\) gaps between the terminals and blocks or between successive blocks costs \(k\) edges.

At equality each path changes membership exactly once, and every edge outside the paths preserves membership.
Orient the cut with \(u\) selected and \(v\) unselected, so membership is nonincreasing along the paths.
If \(k<r\), the unused internal edges connect the whole block, since a vertex of index greater than \(k\) on either side is joined to all vertices on the opposite side.
If \(k=r\), the unused internal edges form an \((r-2)\)-regular bipartite graph.
In every connected component the two parts have equal size by counting its edges.
Constancy on components gives equal selected cardinalities on the two sides of the block.
Monotonicity along the matching then gives equality on every matched pair, so connectivity of the original block makes its membership constant.
Thus precisely the prefixes of whole blocks occur.
The choices of the prefix lengths on different branches are independent, so the minimum size is \(sk=r\) and there are \((\ell+1)^s\) choices.
For two branches the choices \((1,0)\) and \((0,1)\) have nonempty differences on both sides, a common selected terminal and a common unselected terminal.

At \(z=1\) complementary assignments have equal weights in \(\Psi\).
Splitting according to the terminal memberships and using \(sk=r\) gives
\[
 \Psi(1)=2(A_\ell^s-B_\ell^s).
\]
This proves necessity of (2) for arbitrary vertex weights.
In particular, the scalar condition retains the factor from the two complementary orientations.

<a id="transfer"></a>
## The matrix for a sequence of blocks

We will use long sequences of balanced blocks to reduce the calculation to the two constant boundary assignments.
The minimum cuts then determine how inserting a sequence of blocks changes the first residue, and repeating that insertion allows us to change one higher residue at a time.

Call a finite ordered sequence of weighted blocks a word \(W\) and denote its length in blocks by \(|W|\).
It is balanced if the total signed weight of its vertices is zero.
Rows and columns of the transfer matrix \(T(W)\) are indexed by binary vectors of length \(k\).
The homogeneous vectors are denoted by \(0,1\), and we denote their index set by \(\mathcal I\).
For a single block the row \(\alpha\) specifies membership at the preceding outgoing vertices.
The column \(\beta\) specifies membership at the outgoing vertices of this block.
Sum over all assignments in the block with column \(\beta\), giving each assignment the factor
\[
 t^{c_{\rm in}+c_{\rm int}}z^{\Delta_{\rm block}},
\]
where the two counts refer to the incoming matching from \(\alpha\) and the internal edges.
The signed weight includes all selected vertices in this block.
The product of these matrices in order gives \(T(W)\), since each joining edge is counted at its receiving block.
The empty word gives the identity.

The edges from the last block to \(v\) contribute \(Q_{\beta j}=t^{\#\{i:\beta_i\ne j\}}\) for \(j=0,1\).
Define
\[
 C(W)=T(W)_{\mathcal I,*}Q,\qquad A(W)=C(W)_{11},\qquad B(W)=t^{-k}C(W)_{10}.
\]
Thus terminal weights are omitted from \(C(W)\).
At \(z=1\) these last two entries with the indicated normalization give \(A_{|W|},B_{|W|}\) for nonempty \(W\).

Let \(W\) be balanced and nonempty, and let \(\sigma_i\) be the total signed weight of its first \(i\) blocks.
Write
\[
 P_W(z)=\sum_{i=0}^{|W|-1}z^{\sigma_i},\qquad P_{\varnothing}=0.
\]
For \(T(W)_{10}\) the last outgoing vertices are fixed to zero.
Attaching an unselected final terminal costs zero and rules out the last gap as a minimum cut position.
The [prefix description](#branches) therefore gives
\[
 T(W)_{10}\in t^k\mathcal R,\qquad
 t^{-k}T(W)_{10}\equiv P_W(z)\pmod b.
\]
Complementation gives the reverse entry with \(z^{-1}\) in place of \(z\).
The two diagonal entries of \(T(W)_{\mathcal I,\mathcal I}\) are \(1\) modulo \(b^2\).
Indeed the constant assignment costs zero and has monomial one by balance.
For equal terminal states one can take both terminals unselected by complementation.
Every selected internal vertex has degree \(r\) in the branch with its terminal edges, so the cut size is even by summing degrees and subtracting twice the internal edge count of the selected set.
Connectivity makes any nonzero cost at least two.
This also gives the diagonal congruence for \(C(W)\), whose off-diagonal entries are divisible by \(t^k\).
In particular \(A_\ell\equiv1\pmod{b^2}\) and \(B_\ell\equiv\ell+1\pmod b\), since the last gap is available for \(C(W)_{10}\).

<a id="padding"></a>
## Reduction to the homogeneous states

Set \(D=K+2\) and let \(X\) be a block with weight \(D\) at every vertex.
Use the modulus \(b^{H+k}\) for all transfer matrices.
When an entry is divisible by \(t^k\), its quotient by \(t^k\) is well defined modulo \(b^H\), since \(t^k=b^k/a^k\) and \(a\) is a unit.
We always divide such an entry using a lift in \(\mathcal R\).
This convention also applies to the \(2\times2\) matrices below.

Write \(T=T(X)\), \(p=b^{H+k}\), \(\mathcal E=X^p\) and \(E=T^p\), with word powers denoting concatenation.
Modulo \(b\) the matrix \(T\) is the coordinate projection onto \(\mathcal I\).
Indeed cost zero forces constant membership by connectivity, and both constant assignments have weight one.
If \(V^2-V\) has entries divisible by \(b^j\) for \(j\ge1\), expand \((V+(V^2-V))^b-V^b\).
The summands commute, the linear term contains an extra factor \(b\), and higher powers contain \(b^{2j}\).
Thus \((V^b)^2-V^b\) vanishes modulo \(b^{j+1}\).
Iteration gives \(E^2=E\) modulo \(b^{H+k}\), with \(E\) still the coordinate projection modulo \(b\).

Set \(U=E_{\mathcal I,\mathcal I}\).
Since \(U\equiv I_2\pmod b\), its inverse exists by the finite geometric series in \(I_2-U\).
In the matrix ring modulo \(b^{H+k}\) one has
\[
 E=E_{*,\mathcal I}U^{-1}E_{\mathcal I,*}.                                           \tag{3}
\]
To see this, write \(E=\left(\begin{smallmatrix}U&V\\ V'&J_0\end{smallmatrix}\right)\) in the two groups of coordinates.
The matrix \(I_{\rm rest}-J_0\) is invertible since \(J_0\equiv0\pmod b\).
Idempotence gives
\[
 (I_{\rm rest}-J_0)V'=V'U,\qquad
 (I_{\rm rest}-J_0)J_0=V'V.
\]
These identities imply \(J_0=V'U^{-1}V\), proving (3).

For a word with \(T(W)=ET(W)E\), put \(Z(W)=T(W)_{\mathcal I,\mathcal I}U^{-1}\).
Equation (3) gives \(T(W)_{\mathcal I,*}=Z(W)E_{\mathcal I,*}\).
For two such words the equality \(E T(Y)=T(Y)\) gives \(T(WY)_{\mathcal I,*}=Z(W)T(Y)_{\mathcal I,*}\).
Consequently
\[
 Z(WY)=Z(W)Z(Y),\qquad C(W)=Z(W)C(\mathcal E),\qquad Z(\mathcal E)=I_2.
\]
These formulas apply to every word beginning and ending with \(\mathcal E\).

For every balanced \(Y\), including the empty word, put \(J=Z(\mathcal E Y\mathcal E)-I_2\).
The padding has signed weight zero and \(P_{\mathcal E}=p\equiv0\pmod b\).
Thus the off-diagonal entries of \(U\) are divisible by \(b^{k+1}\) and the diagonal entries are \(1\) modulo \(b^2\).
The same congruences hold for \(U^{-1}\) by its geometric series.
Since the three concatenated words are balanced, their prefix sums contribute additively to \(P_{\mathcal E Y\mathcal E}\).
It follows that
\[
 J_{ii}\in b^2\mathcal R,\qquad J_{ij}\in b^k\mathcal R\ (i\ne j),
 \qquad t^{-k}J_{10}\equiv P_Y(z)\pmod b.                          \tag{4}
\]
Here and below ideal membership for matrix entries is understood in the indicated quotient.

<a id="powers"></a>
## The effect of repeated insertions

For \(d\ge1\) every product in a diagonal entry of \(J^d\) belongs to \(b^{2d}\mathcal R\) since \(k\ge2\).
A product in an off-diagonal entry must use at least one off-diagonal factor, so it belongs to \(b^{k+2(d-1)}\mathcal R\).
For \(0\le j\le H\), \(2\le d\le b^j\) and every prime \(p_0\mid b\), the identity
\[
 d\binom{b^j}{d}=b^j\binom{b^j-1}{d-1}
\]
gives \(v_{p_0}\binom{b^j}{d}\ge jv_{p_0}(b)-v_{p_0}(d)\).
As \(v_{p_0}(d)\le d-1\), we have
\[
 b^{j+1}\mid b^{2(d-1)}\binom{b^j}{d}.
\]
This holds also for \(p_0=2\).
Writing \(V_j=(I_2+J)^{b^j}-I_2\), we obtain for \(0\le j<H\)
\[
 (V_j)_{ii}\equiv0\pmod{b^{j+1}},\qquad
 t^{-k}(V_j)_{10}\equiv b^jP_Y(z)\pmod{b^{j+1}},
 \qquad (V_j)_{01}\in b^{k+j}\mathcal R.                          \tag{5}
\]
At \(j=H\) the diagonal differences vanish modulo \(b^H\) and both off-diagonal entries vanish modulo \(b^{H+k}\).

Let \(W\) be balanced with \(T(W)=ET(W)E\), and append \(b^j\) copies of \(\mathcal E Y\mathcal E\) to obtain \(W'\).
The difference \(C(W')-C(W)\) is \(Z(W)V_j C(\mathcal E)\) modulo \(b^{H+k}\).
By the congruences for \(T(W)_{\mathcal I,\mathcal I}\), \(U^{-1}\) and \(C(\mathcal E)\), the two outer matrices have diagonal entries equal to one modulo \(b^2\) and off-diagonal entries divisible by \(b^k\).
In the \(10\) entry the term with \((V_j)_{10}\) has multiplier one modulo \(b\).
The terms with a diagonal entry of \(V_j\) have an additional factor \(b^k\), and the term with \((V_j)_{01}\) has two such factors.
In the \(11\) entry an off-diagonal entry of \(V_j\) also has at least one additional factor \(b^k\).
After division in the \(10\) entry this yields
\[
 A(W')\equiv A(W),\qquad
 B(W')\equiv B(W)+b^jP_Y(z)\pmod{b^{j+1}}\qquad(0\le j<H).           \tag{6}
\]
For \(j=H\) both \(A,B\) remain unchanged modulo \(b^H\).
When \(Y=X\), appending \(b^j\) copies of the single block \(X\) has exactly the same matrix effect.
Indeed \(T\) commutes with \(E\) and \(T(W)E=T(W)\), so \(T(W)(ETE)^{b^j}=T(W)T^{b^j}\).

<a id="classes"></a>
## The scalar conditions on the length

Since \(A_\ell\equiv1\pmod b\), the residue \(\rho=B_\ell/A_\ell\) is defined modulo \(b^H\).
Condition (2) is equivalent to \(2(1-\rho^s)=0\) in this ring.
Only \(A_\ell\) needs to be inverted.

For \(\ell\ge H+k\) the word \(X^\ell\) satisfies \(T^\ell=ET^\ell E\).
Indeed \(T(I-E)\) vanishes modulo \(b\), and \((T(I-E))^\ell=T^\ell(I-E)\) by commutation and idempotence.
For a fixed residue \(\rho\) use any integer representative and put \(g_\ell=B_\ell-\rho A_\ell\).
Applying (6) at \(z=1\) with \(Y=X\) gives
\[
 g_{\ell+b^j}\equiv g_\ell+b^j\pmod{b^{j+1}}\quad(0\le j<H),
 \qquad g_{\ell+b^H}\equiv g_\ell\pmod{b^H}.
\]
Initially \(g_\ell\equiv\ell+1-\rho\pmod b\).
For \(1\le j<H\), a zero modulo \(b^j\) has exactly one lift among \(\ell+d b^j\) for \(0\le d<b\) modulo \(b^{j+1}\), since the quotients by \(b^j\) increase by one modulo \(b\).
For each modulus \(b^j\) the shifts by \(b^j\) preserve the residue of \(g_\ell\) at that modulus throughout the range \(\ell\ge H+k\).
Thus the zero condition determines exactly one class modulo \(b^H\) there.
Two different \(\rho\) give disjoint classes because \(A_\ell\) is a unit.

<a id="lengths"></a>
## Weights and lengths realizing each class

Fix \(\rho\) with \(2(1-\rho^s)=0\) modulo \(b^H\).
We construct a balanced word \(W\) for which
\[
 \Gamma(W)=z^{-D}B(W)-\rho A(W)\equiv0\pmod{b^H}.                       \tag{7}
\]
The term \(B(W)\) in (7) permits every Laurent monomial to be corrected using (6), including when \(\rho\) is a nonunit.

Let \(C_1\) be a block with weight one at every vertex and \(C_2\) a block with weight \(K+1\) at every vertex.
Put
\[
 N=b^{(r+1)(K+1)},\qquad
 W_0=\mathcal E(C_1\mathcal E)^N C_2\mathcal E,\qquad
 \ell_0=|W_0|=(N+2)p+N+1.
\]
Every block here is balanced, and the padding separates all the blocks with weights below \(D\).

For each integer \(h\) form a word \(Y_h^-\) by taking \(|h|\) unit steps of signed weight toward \(h\) followed by \(|h|\) unit steps back to zero.
Each step uses a block \(X\) with one vertex raised to weight \(D+1\), at \(R_1\) for a positive step and at \(L_1\) for a negative step.
Form \(Y_h^+\) by inserting one unchanged \(X\) at the visit to \(h\) between the two runs.
For \(h=0\) these words are the empty word and \(X\), respectively.
Both words are balanced, and
\[
 |Y_h^-|=2|h|,\qquad |Y_h^+|=2|h|+1,\qquad
 P_{Y_h^+}(z)-P_{Y_h^-}(z)=z^h.
\]

For \(0\le j<H\), suppose \(\Gamma(W_j)\equiv0\pmod{b^j}\).
This holds without restriction at \(j=0\).
Let \(S_j\) be the finite support of \(b^{-j}\Gamma(W_j)\) modulo \(b\).
Since \(a\) is a unit modulo \(b\), the coefficients after reduction belong to \(\mathbb Z/b\mathbb Z\).
For \(x\in S_j\) let \(\alpha_{j,x}\in\{1,\ldots,b-1\}\) represent the negative of its coefficient at \(z^x\).
Process \(S_j\) in increasing order.
For each \(x\), put \(h=x+D\) and append first \(\alpha_{j,x}b^j\) copies of \(\mathcal E Y_h^+\mathcal E\) and then \((b-\alpha_{j,x})b^j\) copies of \(\mathcal E Y_h^-\mathcal E\).
The length counts every copy of the padding, including consecutive copies.
Each appended word is balanced and the resulting transfer matrix still satisfies the hypothesis of (6).
Repeated application of (6) changes \(\Gamma\) modulo \(b^{j+1}\) for this \(x\) by
\[
 b^j z^{-D}\bigl(\alpha_{j,x}P_{Y_h^+}+(b-\alpha_{j,x})P_{Y_h^-}\bigr)
 \equiv b^j\alpha_{j,x} z^x\pmod{b^{j+1}}.
\]
Thus the resulting word \(W_{j+1}\) has \(\Gamma(W_{j+1})\equiv0\pmod{b^{j+1}}\).
Its length is exactly
\[
 \ell_{j+1}=\ell_j+
 b^j\sum_{x\in S_j}\bigl(b(2p+2|x+D|)+\alpha_{j,x}\bigr).
\]
In particular \(L_\rho=\ell_H\ge H+k\).
The word \(W=W_H X^{d b^H}\) has length \(L_\rho+d b^H\) for every \(d\ge0\), and the case \(j=H\) following (6) preserves (7) under each extension by \(b^H\) blocks.
Evaluation at \(z=1\) puts the constructed lengths in the class for \(\rho\).
The [uniqueness of this class](#classes) proves that the construction reaches every length in it at least \(L_\rho\).

Use \(s\) identical copies of \(W\) and terminal weights \(sD\).
The total signed weight is zero.
The part of \(\Psi\) in which \(u\) is selected equals
\[
 A(W)^s-z^{-sD}B(W)^s.
\]
Indeed \(v\) selected gives cancelling terminal weights, and \(v\) unselected gives the factor \(z^{-sD}\) with \(t^{-r}=(t^{-k})^s\).
Complementation supplies the same expression at \(z^{-1}\) for the other orientation.
Write \(A(W)=A_*(z)\) to display the variable.
By (7) we have
\[
 \Psi(z)\equiv(1-\rho^s)\bigl(A_*(z)^s+A_*(z^{-1})^s\bigr)\pmod{b^H}.
\]
For odd \(b\) the first factor vanishes modulo \(b^H\).
For even \(b\) the parenthesis has every coefficient divisible by \(2\) in \(\mathcal R\), because \(A(W)\equiv1\pmod b\).
In both cases the expression vanishes modulo \(b^H\).
For \(s=1\) and even \(b\), taking \(\rho=1+b^H/2\) gives an allowed class with \(A_\ell-B_\ell\not\equiv0\pmod{b^H}\), since \(A_\ell\) is a unit.
This verifies that the factor \(2\) in (2) is needed.

<a id="coefficients"></a>
## The first nonintegral coefficient

All vertices apart from those of the \(sN\) copies of \(C_1\) and the \(s\) copies of \(C_2\) have weights at least \(D=K+2\).
Consequently a set of weight at most \(K+1\) omits both terminals and uses vertices only in these specified blocks.
No edge joins two of the specified blocks, so their contributions to the cut size add.

Let \(G_1(z)\) be the sum of \(q^{c(S)}z^{|S|}\) over the subsets of a single \(C_1\), counting its edges to adjacent blocks with the outside vertices unselected.
One has \(G_1(0)=1\) and \(b^{ri}[z^i]G_1\in\mathbb Z\), since a set of \(i\) vertices has at most \(ri\) boundary edges.
For \(1\le j\le K+1\) the coefficient at degree \(j\) of \(G_1^{sN}\) is
\[
 \sum_{i=1}^{j}\binom{sN}{i}[z^j]\bigl(G_1-1\bigr)^i.
\]
The coefficient multiplying each binomial has denominator dividing \(b^{rj}\).
For every prime \(p_0\mid b\),
\[
 v_{p_0}\binom{sN}{i}
 \ge (r+1)(K+1)v_{p_0}(b)-v_{p_0}(i)
 \ge r(K+1)v_{p_0}(b),
\]
using \(i\binom{sN}{i}=sN\binom{sN-1}{i-1}\) and \(v_{p_0}(i)\le i-1\le K\).
Hence these coefficients are integers.

The blocks \(C_2\) can contribute through degree \(K+1\) only by a singleton of weight \(K+1\) with every other vertex unselected.
They add \(2rsq^r\) at that degree.
Since \(b^r\ge3^r>4r\ge2rs\) for \(r\ge4\) and \(\gcd(a,b)=1\), the added rational number is nonintegral.
This proves all of (1).
The residue \(\rho=1\) is always available, giving arbitrarily large lengths for either choice of \(s\).

<a id="limits"></a>
## Full divisibility and the spacing of lengths

For \(s=1\) and \(\ell_2>\ell_1>r\) put \(h=\ell_1-r\).
Full integrality at either length forces \(2(A_\ell-B_\ell)\equiv0\pmod{b^{r^2\ell}}\).
Here \(r^2\ell\ge h+1\), so \(A_\ell\equiv B_\ell\pmod{b^h}\) even when \(b\) is even.
Indeed \(b^{h+1}/\gcd(2,b^{h+1})\) is a multiple of \(b^h\).
Both lengths are at least \(h+k\) because \(k=r\).
They therefore belong to the same class for \(\rho=1\) at precision \(h\), proving the spacing assertion.

The construction chooses \(H,K\) before the length and already uses \(p=b^{H+k}\) blocks in each copy of \(\mathcal E\).
Full divisibility for the resulting graph would require precision \(sr^2\ell\).
The failure at \(K+1\) shows directly that the prescribed tests can hold simultaneously without integrality.
The argument leaves open whether other weights or other graphs of even regular degree yield integral cut polynomials for unbounded \(b\) with \(r/b\) tending to zero.

## Assessment history

### Decision finite-precision

| Field | Value |
| --- | --- |
| date | 2026-12-31T10:01 |
| status | proved |
| reason | I adopt the general conclusions, (1), (2), the eventual length classes, the constructions and the spacing assertion after R3094. I checked the choice of through paths, the projection onto homogeneous states, the loss from dividing by the interface power, the dependence of the length on both precision parameters and the first nonintegral coefficient. The early proposal of a scalar test without the factor two was corrected before the candidate was fixed. Both orientations are needed in (2), especially at even denominators. This gives arbitrarily deep finite tests on genuine graphs while the required precision for each whole graph still grows with its length. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C1015 v3](#statement) | For odd regular degree the specified exceptional parameter is excluded at every b at least three. In even degree the two minimum cut constructions meet any prescribed finite precision and initial coefficient conditions with a later failure. The scalar congruence describes exactly the eventual lengths. |
| argument | [Change of subsets](#cuts) | Full precision and the sign at one. |
| argument | [Expansion at minus one](#parity) | Odd degree and the simple zero in even degree. |
| argument | [Minimum cuts](#branches) | One chain or two chains with crossing cuts. |
| argument | [Block matrix](#transfer) | Assignments and boundary indices. |
| argument | [Projection](#padding) | Idempotence and the reduced product law. |
| argument | [Repeated insertions](#powers) | Behavior at consecutive precisions including even b. |
| argument | [Scalar classes](#classes) | Two orientations and the class of each ratio. |
| argument | [Polynomial correction](#lengths) | Realization for all sufficiently large lengths in each class. |
| argument | [Initial coefficients](#coefficients) | Integrality through the specified degree and failure at the next. |
| argument | [Full precision](#limits) | Spacing forced by two integral lengths and remaining gap. |
| support | [C1015 v1](Yin_C_G1015_v1.md#congruence) | Full precision comparison. |
| support | [C1015 v2](Yin_C_G1015_v2.md#odd) | General odd degree obstruction. |
| review | [R3094](../audits/reviews/Yin_R_G3094_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |

## Current assessment

[Selected decision](#decision-finite-precision)
