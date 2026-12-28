---
author: Yin
---

# Detecting changes of integral column decompositions

<a id="origin"></a>
## Which actions on the lattice are available?

On 28 December 2026 UTC I tested the construction as a research delegate for Sheng Yin in working draft D61 under [the joint contract](../tasks/Yin_T_G0002_v1.md#contract).
Under [the participation decision](../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns), the [two-list test](../strategies/Yin_S_G0040.md#tests) asks whether a second list of integral columns can yield \(0<m(\chi_{ST})\to0\).
Use the notation of [C958 v1](Yin_C_G0958_v1.md#test), with \(H=EE^\top\), \(Z=[E\ v]\), \(K=ZZ^\top=YY^\top\) and \(h=v^\top H^{-1}v\).
Here \(E\) has full row rank \(d\) and both involutions act on the same lattice \(\mathbb Z^d\).
The first question is whether changing four columns by half a Hadamard matrix can produce a new action on that lattice when \(h\to0\).
An exterior eigenvalue remains essential even if the two lists differ.

<a id="minima"></a>
## Recovering the columns from minima modulo two

Call an integral list \(Y\) of rank \(d\) unimodular if every nonzero minor of order \(d\) is \(1\) or \(-1\).
For any integral list \(D\) in \(\mathbb Z^d\) write \(n(D)\) for the number of columns nonzero modulo two, counted with multiplicity.
Suppose \(K=YY^\top\) with \(Y\) unimodular and also
\[
                 K=EE^\top+vv^\top,\qquad v\ne0,\qquad n(Y)\le n(E)+1 .
\]
Then \(Y\) and \([E\ v]\) have the same nonzero columns up to signs and permutation.
In particular \(v\) must be primitive.
In this assertion the remaining list \(E\) may even have rank less than \(d\).

For comparison, Su and Wagner reconstruct a regular matroid up to deletion of loops from the isometry class of its integer cut lattice in [arXiv:0908.4071v2, §5.1, Corollary 17, p. 14](../literature/pdf/SW10--arxiv-v2.pdf#page=14).
Their [§4.3, Lemma 16 and proof of Theorem 1, pp. 11–14](../literature/pdf/SW10--arxiv-v2.pdf#page=11) compare representations with maximal minors in \(\{0,\pm1\}\) and recover the supports after choosing bases.
The comparison here allows an arbitrary integral representation on one side and concerns the actual columns in fixed coordinates.
The [edition note](../audits/literature/SW10/readme.md#edition) identifies the passages compared here.
The following argument is self-contained.

For \(a\in\mathbb F_2^d\) let \(w_D(a)\) count the columns \(z\) of \(D\) with \(z^\top a=1\) in \(\mathbb F_2\).
Then
\[
  \min_{x\in\mathbb Z^d,\ x\bmod2=a}x^\top Kx=w_Y(a).
\]
The right side is a lower bound since an odd square is at least one.
For an integral lift \(b\) of \(a\), consider the inequalities
\[
  \lfloor Y^\top b/2\rfloor\le Y^\top t\le\lceil Y^\top b/2\rceil .
\]
They define a nonempty bounded polytope since \(b/2\) is feasible and \(Y^\top\) is injective.
At a vertex, \(d\) independent tight rows have determinant \(\pm1\), so this vertex \(t\) is integral.
Then \(x=b-2t\) has all pairings with \(Y\) in \(\{0,\pm1\}\), as needed.
In particular every vector of the dual basis to any column basis of \(Y\) is a minimizer in its class, by Cramer's rule.

Put \(f=w_Y-w_E\).
For each minimizing \(x\) in class \(a\),
\[
        f(a)\ge (v^\top x)^2,\qquad
        \mathbb E_a f(a)=\tfrac12\big(n(Y)-n(E)\big)\le\tfrac12
\]
with uniform averaging.
Since such minimizers include a basis and \(v\ne0\), the mean is positive, hence exactly \(1/2\).
For \(u\ne0\) in \(\mathbb F_2^d\) let \(b_u\) be the multiplicity in \(Y\) of the residue \(u\) minus its multiplicity in \(E\).
Expanding each odd pairing indicator as \((1-(-1)^{u^\top a})/2\) gives
\[
                     b_u=-2\mathbb E_a\left[f(a)(-1)^{u^\top a}\right].
\]
Thus \(|b_u|\le1\), and every \(u\) with \(b_u=1\) pairs oddly with every \(a\) at which \(f(a)>0\).
If there were two such \(u\), select corresponding columns of \(Y\).
They are independent modulo two and extend to a column basis over the rationals.
Each dual basis vector annihilates at least one selected column and therefore lies in a class with \(f=0\).
This would force \(v=0\).
Since \(\sum_{u\ne0}b_u=1\), there is exactly one positive \(b_u\) and all others vanish.

Let \(y\) be a column in the unique increased class \(u\).
Then \(f(a)\) is precisely the indicator of \(u^\top a=1\).
In a column basis of \(Y\) containing \(y\), applying \(f(a)\ge(v^\top x)^2\) to each dual basis vector gives \(v=\pm y\).
Now \(w_{[E\ v]}=w_Y\), so every minimizing \(x\) pairs to \(0,\pm1\) with every column of \([E\ v]\).
Any such column zero modulo two vanishes, by testing a dual basis.
For a nonzero residue, choose any matching column of \(Y\), include it in a basis and test that dual basis again.
Only the dual coordinate of the matching column can be nonzero, and that coordinate is \(\pm1\).
This proves the assertion, including repetitions.

<a id="consequences"></a>
## When the two actions already permute one list

Any integral isometry of \(YY^\top\) for unimodular \(Y\) acts by a signed permutation on its columns under transpose.
Indeed, take the transpose image as the second representation and separate any one nonzero column as \(v\) in the preceding proof.
The proof uses no rank condition on the remaining columns.
When the isometry squares to the identity one can pair occurrences on each exchanged pair of lines and fix the labels on each preserved line, choosing signs to realize the action.
Thus if \(Z=[E\ v]\) itself is unimodular, every integral isometry of \(K\) already acts on \(Z\), whatever representation one used to construct it.
This covers connected graphs with one vertex coordinate removed and an additional ordinary edge by the [minor calculation in C958 v1](Yin_C_G0958_v1.md#collisions).
Suppose instead that \(E,Y\) are separately unimodular, \(E\) has no zero column and \(v\ne0\).
The original switch preserves the number of labels, so \(n(Y)\le n(E)+1\).
Consequently \(Y\) agrees with \(Z\) up to signs and permutation, and the two actions again permute a common list.
This last conclusion also holds for arbitrary integral \(E\) with no zero residue modulo two if the first action permutes \(E\) up to signs and \(Y\) is unimodular.
The case \(v=0\) has a common positive form, so the product has no exterior spectrum.
These are reductions to the [common list in C958 v1](Yin_C_G0958_v1.md#columns), reviewed in [R2452](../audits/reviews/Yin_R_G2452_v1.md#finding).
They impose no irreducibility or power-degree hypothesis and give no uniform gap for that common list.

<a id="tree"></a>
## Disjoint four-column changes with no possible common list

The distinction survives at arbitrarily small cost for integral lists without the unimodularity condition.
For an integer \(k\ge2\) take \(m=2^k-1\) and \(n=2m-1\), and set
\[
        S=\begin{pmatrix}1&0\\0&-1\end{pmatrix},\qquad
        T=\begin{pmatrix}1&1\\0&-1\end{pmatrix},\qquad
        v=\binom1m .
\]
There are lists \(E,Y\), each generating \(\mathbb Z^2\) and having no zero column, related by disjoint [four-column changes](Yin_C_G0958_v1.md#test) on \(Z=[E\ v]\), with
\[
      S^\top E=E P,\qquad T^\top Y=Y Q,\qquad
      H=EE^\top=\operatorname{diag}(n,s),\qquad
      s=m^2(k^2+O(1)).
\]
Here \(P,Q\) are signed permutation involutions.
One may label the columns so that the distinguished occurrence is last, with the four positions in each block ordered as specified below.
Thus \(h=1/n+m^2/s\to0\).
For all sufficiently large \(k\), no common list realizes these same data.
Nevertheless \(ST\) is a nonidentity unipotent matrix and \(m(\chi_{ST})=0\).

### The obstruction to a common list

Write \(B=T^\top S^\top\), so \(B(x,y)^\top=(x,x+y)^\top\).
Suppose any such common list exists, with the same \(H,v,S,T\).
Extend the first signed permutation by fixing the extra occurrence of \(v\), then apply the second.
The first image of the extra occurrence has column \(\pm T^\top v\).
Every subsequent step from a nonextra occurrence acts by \(B\) up to sign.
If there are \(L\) nonextra occurrences on this cycle, then
\[
               B^L T^\top v=\pm v .
\]
The first coordinate forces the positive sign, and the second gives \(1-m+L=m\).
Consequently \(L=n\), and the contribution of the nonextra occurrences to \(H_{22}\) is
\[
                    \sum_{j=1-m}^{m-1} j^2=\frac{n(n^2-1)}{12}.
\]
This exceeds \(s\) for all sufficiently large \(k\).
The argument also excludes common lists of real columns, and the inequality persists after any simultaneous scaling of \(H,v\) by \(b^2,b\) with \(b\ne0\).
It uses the cycle directly since the positive-measure hypothesis of [C958 v1, common lists](Yin_C_G0958_v1.md#columns) fails here.

### The local change

Write \(c(p)=(1,p)^\top\) and \(e=(0,1)^\top\).
At each of \(m\) vertices use one block with integer parameters satisfying \(p+q=u+w\) and \(r+t=u-w\).
The matrix in [C958 v1](Yin_C_G0958_v1.md#test) transforms
\[
  [c(p),c(q),re,te]\quad\text{to}\quad
  \left[c(u),\frac{p-q+r-t}{2}e,c(w),\frac{p-q-r+t}{2}e\right].
\]
The two halves are integers by the two sum conditions.
Choose \(t\in\{1,2,3,4\}\) avoiding \(r=0\) and \(r-t=\pm(p-q)\), where \(r=u-w-t\).
At most three values are excluded, so no column vanishes.
The two involutions negate \(e\) under transpose and satisfy
\[
                S^\top c(p)=c(-p),\qquad T^\top c(u)=c(1-u).
\]
It remains to assign \(p,q,u,w\) so that one distinguished input is \(c(m)\), the other inputs pair by negation of the parameter or have parameter zero, and the outputs pair by reflection of the parameter about \(1/2\).

### Assigning the integers on a tree

Use the full binary tree on \(k\) levels, with the root at level zero.
Color both root edges blue and at every other internal vertex give its two child edges different colors, red and blue.
Every vertex has at most two edges of each color.
At each vertex reserve the two input positions \(p,q\) for red edges and the two output positions \(u,w\) for blue edges.
The blue graph is a union of paths, allowing isolated vertices.
Orient each path and complete it to a directed cycle by joining its end to its beginning, using a loop on an isolated vertex.
Parallel edges and loops only indicate how to pair positions.
This assigns one incoming and one outgoing blue position at each vertex.
Initialize the incoming position to one and the outgoing position to zero.
Initialize the red positions to zero, except for one unused root position assigned \(m\).

For each tree edge let \(a\) be the number of vertices in its child subtree.
On a red edge subtract \(a\) at its parent and add \(a\) at its child.
On a blue tree edge add \(a\) at its parent and subtract \(a\) at its child, irrespective of its path orientation.
Leave the edges added in completing the paths unchanged.
Thus paired input parameters sum to zero and paired output parameters sum to one.
At each vertex the difference \(p+q-u-w\) is the size of its subtree minus one minus the sizes of its child subtrees.
At the root the initial \(m\) supplies the size of the whole tree.
This proves the required equality at every vertex.

Take the original blocks and adjoin two unswitched columns \(e,mke\).
Remove the distinguished \(c(m)\) from this input list to obtain \(E\), and keep all output columns in \(Y\).
Both lists contain \(e\) and a column with first coordinate one, so both generate the same lattice.
The pairings give the two required signed involutions, and \(H\) is diagonal with \(H_{11}=2m-1\).
At depth \(j\ge1\) there are \(2^j\) child subtrees of size less than \(2^{k-j}\).
Thus the sum of the squares of all edge values \(a\) is less than \(2^{2k}\).
The sum over vertices of \(p^2+q^2+u^2+w^2\) is \(O(m^2)\), since each edge contributes to two positions and the only other values are the initial ones and the single \(m\).
The choice \(r=u-w-t\), \(1\le t\le4\), gives the same bound on the sum of \(r^2+t^2\).
The unswitched \(mke\) therefore gives \(s=m^2k^2+O(m^2)\), as claimed.

<a id="limit"></a>
### Why changing the second involution alone cannot give an exterior eigenvalue

Here both fixed spaces equal the first coordinate axis, so the [sign test at one](Yin_C_G0958_v1.md#sign) vanishes.
For these \(H,v,S\), even an arbitrary integral involution preserving \(K\) cannot work.

In any dimension \(d\ge2\), suppose \(S\) has an integral basis in which \(S=\operatorname{diag}(1,-I_{d-1})\).
Then \(H=\operatorname{diag}(n,H_0)\) by invariance.
Write \(v=(b,z)^\top\) in block notation and put
\[
        \alpha=b^2/n,\qquad \beta=z^\top H_0^{-1}z,\qquad h=\alpha+\beta .
\]
If \(T\) is any integral involution preserving \(K\), then \(a=T_{11}\) is integral and
\[
       a^2\le K_{11}(K^{-1})_{11}
            =\frac{(1+\alpha)(1+\beta)}{1+\alpha+\beta}.
\]
This follows by pairing \(Te_1\) with \(K^{-1}e_1\) in the \(K\) metric and using \(K^{-1}=H^{-1}-H^{-1}vv^\top H^{-1}/(1+h)\).
The span of \(e_1,Te_1\) is invariant under both involutions, and the product acts as \(-T\) on the quotient.
If the span is a line then the product has only eigenvalues \(1,-1\).
Otherwise \(STe_1=2ae_1-Te_1\) and \(ST(Te_1)=e_1\), giving the polynomial \(X^2-2aX+1\) on this span.
An exterior eigenvalue thus requires \(|a|\ge2\), forcing both \(\alpha>3\) and \(\beta>3\) since the displayed bound is at most \(1+\min(\alpha,\beta)\) and is strictly smaller when both terms are positive.
In the tree construction \(\alpha=1/n\), ruling this out for every \(k\).

The tree permits a different decomposition at small cost because a single long orbit can be replaced by local sums of integers.
It leaves open how to realize an exterior eigenvalue while keeping that cost small.

## Assessment history

### Decision different-lists

| Field | Value |
| --- | --- |
| date | 2026-12-28T08:08 |
| status | proved |
| reason | I accept the recovery criterion and the counterexample to recovery without the hypotheses. The switched family has zero measure, and the final argument excludes a repair by changing only the second involution. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Column comparison](#minima) | Recovering columns up to signs and labels from a unimodular side with the stated count modulo two. |
| argument | [Minima](#minima) | Integral rounding and the Fourier calculation, including zero residues and rank loss after deletion. |
| argument | [Common list](#consequences) | Consequences for isometries of a unimodular presentation and for two lists with matching label counts. |
| statement | [Switched lists](#tree) | Integral lists at arbitrarily small cost without any common presentation and with zero logarithmic measure. |
| argument | [Construction](#tree) | Necessary cycle length, local four-column switch and the binary tree assignment. |
| argument | [One fixed direction](#limit) | Bound on the first coordinate in a split integral basis, with arbitrary second involution. |
| dependency | [C958 v1](Yin_C_G0958_v1.md#test) | Two lists, integrality and the orthogonal switch. |
| support | [SW10](../audits/literature/SW10/readme.md#edition) | Comparison only with the cut lattice theorem and its representation argument. |
| dependency | [C958 v1](Yin_C_G0958_v1.md#collisions) | Incidence minors for the example of a connected graph. |
| dependency | [C958 v1](Yin_C_G0958_v1.md#columns) | Common list terminology and its positive measure restriction. |
| dependency | [C958 v1](Yin_C_G0958_v1.md#sign) | Test at one for the fixed spaces. |
| review | [R2455](../audits/reviews/Yin_R_G2455_v1.md#finding) | Isolated independent review of the recovery proof, switch construction, cycle obstruction, split basis bound and scope of the comparison. |

## Current assessment

[Selected decision](#decision-different-lists)
