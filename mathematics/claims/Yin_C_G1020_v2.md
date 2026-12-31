---
author: Yin
---

# A gap for the odd skew pencil with bounded interior and arbitrary border

<a id="origin"></a>
## The other set of entries

On 31 December 2026 UTC I investigated the [odd skew pencil](../strategies/Yin_S_G0084.md#mechanism) for Sheng Yin under [the continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) of the [common problem](../tasks/Yin_T_G0002_v1.md#contract).
The [border bound](Yin_C_G1020_v1.md#statement) permits an unbounded border even when all interior entries off the diagonal are signs.
A strategy delegate proposed [testing a Rayleigh quotient on those data](Yin_C_G1020_v1.md#rayleigh).
Here a reflection turns one almost integral row into an exact signed coordinate row.
The smaller index after reflection controls the number of paths to be considered.
A scalar potential with a bounded number of values gives cancellation on each path even when its length is unbounded.

<a id="statement"></a>
## Uniformity over the border

Use [C1020 v1, (2)–(5)](Yin_C_G1020_v1.md#statement).
Thus \(C\) is an integral skew-symmetric \(n\)-by-\(n\) matrix with odd off-diagonal entries and \(v\) is a column of \(n\) odd integers, \(n\ge1\).
Set
\[
 A=\begin{pmatrix}0&v^\top\\-v&C\end{pmatrix},
 \qquad D_0=\operatorname{diag}(-1,I_n),\qquad
 P(z)=2^{-n}\det((z+1)D_0+(z-1)A).
\]
Write \(h=2^{-n}\det(D_0+A)>0\), \(F=P/\operatorname{cont}(P)\) with positive content, \(B=I_n+C\) and \(H=\max_{i,j}|B_{ij}|\).
Let \(t\in(0,1)\) be the parameter of the unique exterior root \(\lambda=(1+t)/(1-t)>1\).
Then with absolute constants
\[
 \boxed{\quad t\gg H^{-4}\quad (h=1,2),\qquad
                   m(F)\gg H^{-4}\quad (h>0).\quad}                  \tag{1}
\]
Here \(m\) denotes total logarithmic Mahler measure.
In particular, when \(C\) has all off-diagonal entries in \(\{-1,1\}\) and \(h=1,2\), the quantity
\[
                    \|v\|^2-\|Cv\|^2/\|v\|^2
\]
is bounded above by an absolute constant.
The norm without a subscript is Euclidean.
There is no bound on the entries of \(v\), the index or the dimension in these conclusions.

<a id="levels"></a>
## A sum with a potential taking finitely many values

Let \(0<\rho<1\), let \(y_i,\phi_i\) be real for \(1\le i\le L\), and assume
\[
           y_i-\rho y_{i+1}=\phi_{i+1}-\phi_i\qquad (1\le i<L).
\]
If at most \(K\) distinct values occur among the \(\phi_i\), then
\[
                 \left|\sum_i y_i\right|^2
                      \ll \frac{K}{1-\rho}\sum_i y_i^2 .              \tag{2}
\]
For a cycle with the closing equation as well the sum vanishes by addition.
For a path put \(Y_i=y_i+\phi_i\), so \(Y_{i+1}-Y_i=(1-\rho)y_{i+1}\).
Let \(d(x)\) be the distance from \(x\) to the set of values of \(\phi_i\).
Along the segment from \(Y_i\) to \(Y_{i+1}\) one has \(d(x)\le 2|y_{i+1}|\), by comparison to \(\phi_{i+1}\).
The union of the segments contains the interval with endpoints \(Y_1,Y_L\).
On any interval of length \(a\), the points where \(d(x)<a/(4K)\) have total length at most \(a/2\).
Consequently
\[
        \frac{|Y_L-Y_1|^2}{8K}
                  \le 2(1-\rho)\sum_{i=2}^L y_i^2 .
\]
This controls the sum starting at index two.
Adding \(y_1\) proves (2), including \(L=1\).
The estimate is independent of the magnitudes and spacing of the levels.

<a id="index"></a>
## Making one row integral by reflection

For a rational orthogonal matrix \(U\) of size \(n\), write \(q\) for the index of the subgroup of integral columns mapped into integral columns and \(m\) for the number of nonintegral rows.
We use two facts about square minors.
They belong to \(q^{-1}\mathbb Z\), also for \(I-UJ^\top\) when \(J\) is a signed permutation.
Indeed, for the chosen map append coordinate rows to the selected rows, using the complement of the column set.
This completed matrix sends the integrality sublattice of the map into \(\mathbb Z^n\).
The absolute determinant of a basis matrix of that sublattice is \(q\), also after a signed permutation of input coordinates or subtraction of the identity.
Expansion in the appended rows gives the assertion.

Conversely, if every square minor of a rational matrix \(W\) has denominator dividing a positive integer \(D\), its index divides \(D\).
In fact the image of \(W\) on integral columns modulo \(\mathbb Z^n\) has order equal to the index by the kernel formula.
The lattice \(\mathbb Z^n+W\mathbb Z^n\) therefore has covolume equal to the reciprocal of the index.
For the lattice calculation one can clear a common denominator of \(W\), then use the [index formula for a sublattice](Yin_C_G1020_v1.md#rows) of \(\mathbb Z^n\) and rescale.
A basis consists of integral combinations of columns of \((I\ W)\).
Expansion of its determinant by multilinearity expresses the covolume up to sign as an integral combination of minors of \(W\), including the empty minor one.
This gives the divisibility.

Suppose \(m\) exceeds a sufficiently large absolute multiple of \(\sqrt q\).
Then for some row \(i\), column \(j\) and \(\varepsilon=\pm1\),
\[
             \delta=1-\varepsilon U_{ij}>0,\qquad
             \delta\ll1/m,\qquad D=q\delta\in\mathbb Z_{>0}.        \tag{3}
\]
To see this, use [C960 v1, (1)](Yin_C_G0960_v1.md#statement) for \(J\) with \(\operatorname{rank}(U-J)\ll\log q\).
For \(V=I-UJ^\top\) the row square norms are \(2V_{ii}\) and their sum is \(O(\log q)\), since the operator norm is at most two.
The number with \(V_{ii}>q^{-1/3}\) is \(O(q^{1/3}\log q)=O(\sqrt q)\).
Among the remaining rows any seven have every minor of order seven of absolute value at most
\((2q^{-1/3})^{7/2}<1/q\) for sufficiently large \(q\), by bounding the volume by the product of the row lengths.
All these minors vanish, so the submatrix of remaining rows has rank at most six and sum of squared entries at most \(24\).
There are at least \(m/2\) nonintegral rows among them if the initial multiple is chosen large.
They all have \(V_{ii}>0\), since a zero diagonal entry forces a zero row.
Taking a smallest such entry gives (3).
Bounded \(q\) is excluded by increasing the initial multiple, using the [row count](Yin_C_G1020_v1.md#rows) \(m\ll q\).

Choose the \(i,j,\varepsilon\) of (3) and set
\[
       a=\frac{e_i-\varepsilon Ue_j}{\delta},\qquad
       J_a=I-\delta aa^\top,\qquad U'=J_a U .
\]
We have \(a_i=1,\ \|a\|^2=2/\delta\).
The reflection \(J_a\) sends \(\varepsilon Ue_j\) to \(e_i\), so the new column \(j\) and row \(i\) are integral.
The index of \(U'\) divides \(D\).
Indeed permute rows and columns and sign column \(j\) so the pivot is first and equals \(1-\delta\).
In these coordinates the matrix and its reflected version have the forms
\[
           \begin{pmatrix}1-\delta&r^\top\\s&Z\end{pmatrix},
      \qquad
           \begin{pmatrix}1&0\\0&Z+s r^\top/\delta\end{pmatrix},
\]
as follows by multiplying by the reflection in the difference of the first column and \(e_1\).
Each minor of the bottom block in the latter display multiplied by \(-\delta\) is the corresponding minor bordered by the first row and column of the former matrix with first entry changed to \(-\delta\).
By expansion in that entry this bordered determinant belongs to \(q^{-1}\mathbb Z\).
The converse minor assertion proves the index claim.

<a id="error"></a>
## The two orthogonal matrices and the error vector

Return to the pencil.
By [the content calculation](Yin_C_G1020_v1.md#content), \(h>2\) gives \(m(F)\ge\log2\).
Assume \(h\in\{1,2\}\) for the rest of the proof.
Use
\[
 U=2B^{-1}-I,\quad q=q(U)=2^{1-n}\det B,\quad m=r(U),\quad M=m+5,
 \qquad \rho=\frac{1-t}{1+t}.
\]
In this calculation \(q(U)\) is the index of the subgroup of integral columns taken to integral columns, \(r(U)\) counts the nonintegral rows and the letter \(m\) without an argument denotes this count.
The [index calculation in v1](Yin_C_G1020_v1.md#index) gives rational orthogonality of \(U\).
From [v1, (10)–(12)](Yin_C_G1020_v1.md#chains) take
\[
 \begin{split}
 w&=B^{-1}v,\qquad x=t(I+tC)^{-1}v,\qquad e=x-w,\\
 \|w\|^2&=v^\top w=1+2h/q\le5,\qquad \|x\|^2=t v^\top x=1,\\
 \|e\|&\le 2/\sqrt q,\qquad x+\rho Ux=(1-\rho)w .
 \end{split}                                                        \tag{4}
\]
The support of \(w\) has size at most \(M\), since \(2w=(I+U)v\) gives integral values at signed coordinate rows by oddness of the border.
In the chain sum in v1 the number of exceptional rows is at most \(M\).
The sum of absolute values along each chain outside these rows is at most its Euclidean norm times \(t^{-1/2}\), by the geometric ratio \(\rho\).
There are at most \(M\) chains, and on the remaining cycles \(e=0\).
Thus, keeping the count before using [the bound on the number of rows](Yin_C_G1020_v1.md#rows), we have
\[
       \|e\|_1\ll\sqrt{M/(qt)},\qquad M\ll q,\qquad
       \|v\|_\infty=\|Bw\|_\infty\le H\sqrt{5M}.                     \tag{5}
\]

If \(m\le K_0 H\sqrt q\), with a sufficiently large absolute constant \(K_0\) to be fixed, then
\[
               |v^\top e|\ll HM/\sqrt{qt}\ll H^2/\sqrt t .
\]
This suffices since \(1/t=v^\top w+v^\top e\le5+|v^\top e|\).
Suppose henceforth \(m>K_0 H\sqrt q\).
Take the reflection in (3) and write \(\mathcal E\) for the nonintegral rows of \(U'\).
By [v1, (1)](Yin_C_G1020_v1.md#statement) and the index bound just proved,
\[
               |\mathcal E|\ll D=q\delta\ll q/m.                   \tag{6}
\]
In particular \(D\ge1\) and \(H^2\delta|\mathcal E|\ll H^2 q/m^2\ll K_0^{-2}\).

<a id="direction"></a>
## Splitting off one direction in the border

Define \(k=\delta B a\), where \(a\) is the reflection vector.
Since \(UB=B^\top\), multiplication by \(J_a\) gives
\[
             U'B=B^\top-a k^\top,\qquad
             (I+U')B=2I-a k^\top,\qquad U'k=-k .                    \tag{7}
\]
For the last identity use \(k^\top a=\delta\|a\|^2=2\).
In particular \(k\ne0\).
For \(s\notin\mathcal E\) let row \(s\) of \(U'\) be \(\varepsilon_s e_{j(s)}^\top\), \(\varepsilon_s=\pm1\), where \(j(s)\) are distinct.
For every column \(l\) we have
\[
             a_s k_l=B_{ls}-\varepsilon_s B_{j(s),l}.
                                                                    \tag{8}
\]
At the chosen row \(i\) of (3) we have \(i\notin\mathcal E\) and \(a_i=1\).
It follows that \(k\) is integral with \(\|k\|_\infty\le2H\).
Fix any \(l\) with \(k_l\ne0\).
For every \(s\notin\mathcal E\), put \(n_s=a_s k_l\in\mathbb Z\), so \(|n_s|\le2H\).

The columns not used by the signed coordinate rows of \(U'\) form a set of size \(|\mathcal E|\).
The rows in \(\mathcal E\) are supported there by orthogonality.
Applying the first identity in (7) to column \(l\) on these rows gives
\[
                    \|a_{\mathcal E}\|\le2H\sqrt{|\mathcal E|},
\]
since \(|k_l|\ge1\) and the corresponding submatrix of \(U'\) has operator norm at most one.
By (6) choose \(K_0\) absolutely large enough that \(\|a_{\mathcal E}\|^2\le1/\delta\), in addition to the size needed for (3).
As \(\|a\|^2=2/\delta\), the complementary rows have sum of squares at least \(1/\delta\).

For every \(s\notin\mathcal E\) we have
\[
        w_s\in\mathbb Z+\gamma a_s,\qquad
        \gamma=-\tfrac12\delta\,a^\top U'v ,
\]
using \(U=J_a U'\) and the integrality of \((v_s+\varepsilon_s v_{j(s)})/2\).
Among those rows with \(a_s\ne0\), take \(s_0\) minimizing \(|w_s/a_s|\), and put \(\theta=w_{s_0}/a_{s_0}\).
Comparing squared norms yields \(|\theta|\le\sqrt{5\delta}\).
Let \(w_0=w-\theta a\).
Then \(\|w_0\|\le\sqrt5+\sqrt{10}\), and for all \(s\notin\mathcal E\)
\[
                 (w_0)_s\in |n_{s_0}|^{-1}\mathbb Z.
\]
Indeed subtract \(a_s/a_{s_0}=n_s/n_{s_0}\) times the relation at \(s_0\) from that at \(s\).
Therefore \(|(w_0)_s|\le2H|(w_0)_s|^2\) on these rows.
On the other rows use Cauchy–Schwarz and (6).
This proves
\[
         v=\frac{\theta}{\delta}k+v_0,\qquad v_0=B w_0,\qquad
         \|v_0\|_\infty\ll H(H+\sqrt D).                             \tag{9}
\]
By (5) and (6),
\[
             |v_0^\top e|\ll H(H+\sqrt D)\sqrt{\frac{M}{q t}}
                             \ll H^2/\sqrt t .                      \tag{10}
\]

<a id="path"></a>
## Controlling the remaining scalar product

We show
\[
                     |k^\top e|\ll H^2\sqrt{D/(qt)} .                \tag{11}
\]
Set \(\nu=\delta a^\top U'x\).
Using \(U=J_a U'\) in (4) gives
\[
                 e+\rho U'e=\rho\big(\nu a-w-U'w\big).
\]
On signed coordinate rows put an arrow \(s\to j=j(s)\).
By (7), \(k_s=-\varepsilon_s k_j\).
Delete the vertices in \(\mathcal E\) and the vertex \(l\) used in (8), keeping only arrows with both ends remaining.
Every indegree and outdegree is at most one.
Before the deletion the arrows from all the signed rows have distinct targets, so there are at most \(|\mathcal E|\) vertices of indegree zero.
Deleting the additional vertex \(l\) and the vertices of \(\mathcal E\) creates at most \(|\mathcal E|+1\) further such vertices.
Consequently the remaining graph has \(O(D)\) paths, including isolated vertices, and possibly cycles.

For a retained arrow the indices \(s,l\) are different.
Using \(B_{ls}=-B_{sl}\) in (8) yields
\[
                 k_s a_s=\frac{k_j B_{jl}-k_s B_{sl}}{k_l}.
\]
It follows that
\[
 \begin{split}
 y_s&=k_s (e)_s,\qquad
 \phi_s=\rho k_s\left(w_s+\frac{\nu B_{sl}}{k_l}\right),\\
 y_s-\rho y_j&=\rho\big(\nu k_s a_s-k_s w_s+k_j w_j\big)
                   =\phi_j-\phi_s .
 \end{split}                                                        \tag{12}
\]
Here \((e)_s\) is the scalar entry of the error vector at \(s\).

Along a path \(|k_s|\) is constant.
There are at most \(4H+1\) values of \(n_s\), and for each, \(w_s\) is in a fixed translate of \(\mathbb Z\) and has modulus at most \(\sqrt5\).
Also \(B_{sl}\) is integral of modulus at most \(H\).
Thus the number of possible \(\phi_s\) on this path is \(O(H^2)\).
This count does not depend on \(\nu,\gamma\) or the path length.
By (2), a path contributes at most \(O(H/\sqrt{1-\rho})\) times the Euclidean norm of \(y\) on that path to the absolute value of the sum.
Each cycle contributes zero.
The number of deleted indices is \(O(D)\).
Summing over the paths and the deleted indices by Cauchy–Schwarz gives
\[
    |k^\top e|\ll H\sqrt{\frac{D}{1-\rho}}\,\|y\|
               \ll H^2\sqrt{\frac{D}{qt}},
\]
where \(y_s=k_s (e)_s\) also on the deleted indices, \(\|e\|\le2/\sqrt q\), and \(1-\rho=2t/(1+t)\ge t\).
This proves (11).

Now (9)–(11) with \(D=q\delta\) give
\[
        \frac1t=v^\top w+v^\top e
          \le5+\frac{|\theta|}{\delta}|k^\top e|+|v_0^\top e|
          \ll 1+\frac{H^2}{\sqrt t}.
\]
Multiplying by \(\sqrt t\) gives the first assertion of (1).
By [the complete root count](Yin_C_G1020_v1.md#roots), \(m(F)\ge\log((1+t)/(1-t))\ge 2t\).
This finishes the proof of (1).

<a id="limits"></a>
## Consequences for the construction

The [Rayleigh quotient inequality](Yin_C_G1020_v1.md#rayleigh) bounds the displayed difference in the statement by \(t^{-2}\ll H^8\) when \(h=1,2\).
This excludes the suggested simultaneous conditions for tournaments.
Together with [the border estimate](Yin_C_G1020_v1.md#statement), (1) shows that in any shrinking family of the primitive outputs at positive \(h\) both the maximum interior entry and the maximum border entry must diverge.
The proof gives no absolute gap when both grow.

## Assessment history

### Decision interior-bound

| Field | Value |
| --- | --- |
| date | 2026-12-31T12:58 |
| status | proved |
| reason | I adopt (1) through (12) and the Rayleigh consequence after R3117 and R3118. I checked the index by expansion of the bordered minors, the uniform threshold for finding a small pivot, the projection onto the exceptional rows of the reflection, the rational denominator after removing one direction from the border and the path identity (12). The number of levels on a path uses the constancy of the absolute value of the marked coordinate there. Together these give the absolute exponent four with no bound on the border. This excludes the proposed simultaneous test for tournaments. It leaves the case where both entry maxima grow. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C1020 v2](#statement) | In the odd skew pencil with maximum absolute entry H in the positive interior block including its diagonal, the primitive logarithmic measure is bounded below by an absolute multiple of H to the power minus four. The border is unrestricted and the leading coefficient must be positive. |
| argument | [Finite values](#levels) | Path sum controlled without a bound on the length or spacing. |
| argument | [Reflection](#index) | Small diagonal discrepancy and index of the reflected matrix. |
| argument | [Initial estimates](#error) | Support and norm of the error before the reflection. |
| argument | [Border decomposition](#direction) | Separating the direction of the reflection using integrality. |
| argument | [Path estimate](#path) | Exact scalar identity and count of the possible values. |
| argument | [Rayleigh test](#limits) | Obstruction with signs and the remaining unbounded entries. |
| dependency | [C1020 v1](Yin_C_G1020_v1.md#statement) | Pencil and spectral parameter. |
| dependency | [C1020 v1](Yin_C_G1020_v1.md#rows) | Index, minors and row bound. |
| dependency | [C1020 v1](Yin_C_G1020_v1.md#content) | Primitive leading coefficient. |
| dependency | [C1020 v1](Yin_C_G1020_v1.md#index) | Positive block and rational orthogonality. |
| dependency | [C1020 v1](Yin_C_G1020_v1.md#chains) | Error vector and geometric chains. |
| dependency | [C1020 v1](Yin_C_G1020_v1.md#roots) | Whole root count. |
| dependency | [C1020 v1](Yin_C_G1020_v1.md#rayleigh) | Rayleigh inequality. |
| dependency | [C960 v1](Yin_C_G0960_v1.md#statement) | Rank comparison with a signed permutation. |
| review | [R3117](../audits/reviews/Yin_R_G3117_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |
| review | [R3118](../audits/reviews/Yin_R_G3118_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |

## Current assessment

[Selected decision](#decision-interior-bound)
