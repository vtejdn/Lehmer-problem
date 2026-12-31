---
author: Yin
---

# Small products of residues and the first coefficient off a prescribed line

<a id="origin"></a>
## A test at one cusp

On 31 December 2026 UTC I sought a replacement for the [bounded support restriction](Yin_C_G1013_v3.md#statement) in the [modular unit test](../strategies/Yin_S_G0077.md#mechanism) for [Sheng Yin's continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) of the [common problem](../tasks/Yin_T_G0002_v1.md#contract).
One can select a first coordinate that kills a largest class of parallel coefficients.
The issue is whether some cusp then has a large enough order compared with the radius needed to see the first coefficient transverse to the order vector.
I give a uniform estimate for the logarithmic terms on that radius.
The finite field result in the proof is independent of the analytic application.

<a id="statement"></a>
## A counting estimate and a bound for logarithmic sums

Let \(p\) be an odd prime, and set
\(d(z)=\min\{|l|:l\in\mathbb Z,\ l\equiv z\bmod p\}\)
for \(z\in\mathbb F_p\).
For arbitrary nonempty \(A,B\subset\mathbb F_p^\times\), put \(V=|A||B|\).
There are absolute \(c>0,\ C>0\) such that, for \(0<\delta\le1\),
\[
         \boxed{\quad
         \#\{(a,b)\in A\times B:d(ab)\le\delta p\}
                    \le C\delta^c\max(p,V).\quad}                    \tag{1}
\]
In particular at \(V\asymp p\) there is a power saving in the relative length of the interval, without a size restriction on either individual set.

Now write \(G=\mathbb F_p^\times/\{\pm1\}\) with representatives \(1,\ldots,n\), \(n=(p-1)/2\).
Use quotients of labels in \(G\).
Take vectors \(v_s\in\mathbb R^2\) indexed by \(s\in G\), allowing zeros, with their span equal to the plane.
Let
\[
            m=\min_{L}\#\{s:v_s\notin L\},
\]
over lines through the origin.
Thus \(1\le m\le n\).
At each \(a\) in any subset \(\mathcal A\subset G\), choose any such line \(L_a\) and put
\[
            j_a=\min\{1\le j\le n:v_{j/a}\notin L_a\}.
\]
This index exists because \(j/a\) visits all labels.
Let \(x=(x_s)_{s\in G}\) be any complex array supported on at most \(m\) labels.
With natural logarithms put
\[
        Z_a(x)=\sum_{\substack{d\ge1\\p\nmid d}}
             |x_{d/a}|\log\frac1{1-\exp(-d/j_a)} .
\]
Here and below the positive integer variable \(d\) is distinct from the function \(d(z)\).
Then uniformly in every choice,
\[
              \boxed{\qquad
                  \sum_{a\in\mathcal A}j_a^2 Z_a(x)^2
                              \le C' p^3\sum_{s\in G}|x_s|^2
                         \qquad}                                   \tag{2}
\]
with absolute \(C'\).
The [application to orders](#selection) supplies a label for two independent products of modular units even when all nonzero directions involve many labels.

<a id="sums"></a>
## Arithmetic of dilations of a finite set

For finite sets use \(X+Y,X-Y\) for the sets of sums and differences, \(rX\) for scalar dilation by a field element and \(X^{(+h)}\) for the sum of \(h\) copies.
We need the explicit cost of repeatedly combining scalars.
The use of coverings to propagate scalars is related to [BKT04, arXiv v3, pp. 6–7, Lemma 3.2 and Proposition 3.3](../literature/pdf/BKT04.pdf#page=7).
I checked those passages directly.
Their proof considers translates of \(X-X\) containing a dilation and allows constants to change with the polynomial used.
Here the integer to be built can grow and we need the dependence on the number of operations.
We do not invoke the sum-product theorem.

For nonempty \(X\subseteq\mathbb F_p\), write \(N=|X|\),
\(D(t)=|X-tX|/N\), \(K=D(1)\).
We shall use the inequalities
\[
 \begin{split}
 &D(0)=1,\qquad D(t^{-1})=D(t)\quad(t\ne0),\qquad
                      D(tu)\le D(t)D(u),\\
 &D(t\pm u)\le K^5 D(t)D(u).                                       \tag{3}
 \end{split}
\]
For the product use [Ruzsa's triangle inequality](../audits/literature/Tao08/readme.md#triangle)
\[
                     |A-C|\,|B|\le |A-B|\,|B-C|
\]
with \(A=X,B=tX,C=tuX\) for \(t\ne0\).
Indeed, choose one representation \(a-c\) for each element of the difference set and pair it with every \(b\in B\).
The resulting pair \((a-b,b-c)\) determines the chosen difference and then \(b\).
The zero scalar case and the reciprocal formula are immediate by cardinality and scaling.

To see the remaining estimate, choose a nonempty \(Y\subseteq X\) minimizing \(K_0=|Y-X|/|Y|\le K\).
Then \(|B+Y-X|\le K_0|B+Y|\) for any finite \(B\), the additive form of [Petridis, Proposition 2.1](../audits/literature/Pet12/readme.md#edition) with multiplier \(-X\).
I also checked the argument on [pp. 5–6](../literature/pdf/Pet12--arxiv-v3.pdf#page=5).
Indeed, as translates \(b+Y\) are added in order, let \(Y_b\subseteq Y\) be the positions already covered before that translate.
The new part of \(b+Y-X\) has size at most \(|Y-X|-|Y_b-X|\le K_0(|Y|-|Y_b|)\), using zero for the empty set.
Summing proves the estimate.
Iteration gives \(|Y-X^{(+h)}|\le K^h|Y|\), and the triangle inequality with middle set \(Y\) gives
\[
                      |X^{(+3)}-X^{(+2)}|\le K^5 N .
\]
By the [covering lemma](../audits/literature/Tao08/readme.md#covering), \(tX\) lies in at most \(D(t)\) translates of \(X-X\).
Indeed take a maximal collection of pairwise disjoint translates of \(-X\) by elements of \(tX\), all contained in \(tX-X\).
Every other translate meets one of these.
Cover \(uX\) in the same way, and use
\(X-(t\pm u)X\subseteq X-tX\mp uX\).
This gives (3) since \(X-X\) is symmetric.

<a id="digits"></a>
## A long initial interval of scalars

We record a consequence in sequence form.
Consider \(Q\ge2,\ N\le\sqrt p\) and \(1<T<p\), with
\[
                    \frac{\log T}{\log Q}\longrightarrow\infty,
          \qquad    \frac{\log N}{\log Q}\longrightarrow\infty .    \tag{4}
\]
Throughout the counting proof \(Q^{O(1)}\) denotes a bound by a fixed absolute power of \(Q\), with different absolute exponents allowed in different inequalities.
No such sequence can have \(K\le Q^{O(1)}\) and a set of integers
\[
    E\subseteq[1,T],\qquad |E|\ge T Q^{-O(1)},\qquad
    D(t/t_0)\le Q^{O(1)}\quad(t\in E)
                                                                    \tag{5}
\]
for a single nonzero \(t_0\in\mathbb F_p\).
The quotients in (5) are taken in the field.

In fact let \(b=\lfloor |E|^2/(3T)\rfloor\), which is at least two eventually and has \(\log b/\log Q\to\infty\).
For each integer \(1\le h\le b\) the integer sums \(e_1+h e_2\), \(e_i\in E\), have at most \((h+1)T<|E|^2\) possible values.
A collision expresses \(h\) as a quotient of two differences of members of \(E\) with nonzero denominator in the field since \(T<p\).
Divide both differences by \(t_0\).
Applying (3) a bounded number of times yields \(D(h)\le Q^{O(1)}\) uniformly on the full interval through \(b\).

For every positive integer \(h\le N^4+1\), read its base \(b\) digits from most significant to least significant, starting with zero.
The step \(s\mapsto bs+r\) with \(0\le r<b\) increases the current bound on \(D(s)\) by a factor at most \(K^5 D(b)D(r)\), including when a partial value vanishes in the field.
There are \(O(1+\log N/\log b)\) digits.
Consequently
\[
              \log D(h)\ll (1+\log N/\log b)\log Q=o(\log N).       \tag{6}
\]
If \(N^4+1<p\), some such \(h\) avoids all ratios of differences of elements of \(X\) with nonzero denominator, since there are at most \(N^4\) ratios.
Then \(|X-hX|=N^2\).
Otherwise average the number of solutions of
\(x-hy=x'-hy'\) with \(x,y,x',y'\in X\) over the whole field.
The mean is at most \(N^2+N^4/p\le2N^2\) by separating \(y=y'\) and \(y\ne y'\).
Some \(h\) represented in \([1,p]\) has \(|X-hX|\ge N^2/2\) by Cauchy–Schwarz on the representation counts.
Both alternatives contradict (6).

<a id="spectrum"></a>
## Many small products put many multiples in one spectrum

Let \(\epsilon>0\) be the actual fraction of pairs counted on the left of (1).
Set
\[
                        Q=100\max(1,p/V)/\epsilon .
\]
To prove (1) it is enough to bound \(\log(1/\delta)/\log Q\) absolutely.
Indeed such a bound \(C_1>0\) gives \(\epsilon\le100\max(1,p/V)\delta^{1/C_1}\).
Suppose instead that the ratio tends to infinity along a sequence.
We can assume \(|A|\le\sqrt p\).
Interchange the sets if necessary and, when both are larger, retain \(\lfloor\sqrt p\rfloor\) members on the first side with at least the original average fraction of neighbors.
The product of the new sizes is at least \(p/2\) in this latter case.
Recompute \(\epsilon,V,Q\) for the new sets.
This increases \(Q\) by at most a factor two, so the divergence persists.

For fixed \(a\ne0\) there are at most \(2\delta p\) possible nonzero residues \(b\).
The same holds with the variables interchanged.
Thus \(\delta p\ge1\) and both set sizes are at least
\[
                   \epsilon V/(2\delta p)\ge 1/(Q\delta).
\]
Put \(T=\lfloor1/(16\delta)\rfloor\).
It tends to infinity, is less than \(p\), and \(\log T/\log Q\to\infty\).

With \(\zeta=\exp(2\pi i/p)\), set
\[
      S(u)=\sum_{b\in B}\zeta^{ub},\qquad
      K_T(z)=\frac{1}{T^2}\left|\sum_{j=0}^{T-1}\zeta^{jz}\right|^2 .
\]
The kernel is nonnegative, has constant term \(1/T\), and is at least \(1/2\) if \(d(z)\le2\delta p\), since the arguments of the summands then lie within \(\pi/4\) of zero using the centered representative.
If \(d(ub)\le2\delta p\) for at least \(\tau |B|\) members of \(B\), where \(1/T\le\tau/4\), expansion gives
\[
   \frac{\tau |B|}{2}\le\sum_{b\in B}K_T(ub)
     \le\frac{|B|}{T}+\frac2T\sum_{t=1}^{T-1}|S(tu)|,\qquad
       \sum_{t=1}^{T-1}|S(tu)|^2\ge\frac{\tau^2 T |B|^2}{64}.         \tag{7}
\]
The last step is Cauchy–Schwarz.
Since \(\sum_u|S(u)|^2=p|B|\) by character orthogonality and \(t\) is nonzero modulo \(p\), the number of such \(u\) is at most \(64p/(\tau^2|B|)\).
Also at least \(\tau T/16\) of the integers \(t\) have \(|S(tu)|\ge\tau|B|/16\), by the first moment in (7) and the upper bound \(|B|\).
We will take \(\tau\ge Q^{-O(1)}\), so the restriction on \(1/T\) holds eventually.

<a id="neighbors"></a>
## Extracting one set and many of its dilations

Join \(a\in A\) to \(b\in B\) when \(d(ab)\le\delta p\).
Keep the set \(A_0\) of \(a\) of degree at least \(\epsilon |B|/2\).
It has size at least \(\epsilon|A|/2\) by the total number of edges.
The following direct common-neighbor argument gives the small difference set needed for (3).

Call an ordered pair in \(A_0^2\) poor if it has fewer than \(\tau |B|\) common neighbors, with \(\tau=\epsilon^2/10^5\).
For a uniform \(b\in B\), let \(Y\) be its neighbors in \(A_0\) and let \(P_Y\) count poor pairs in \(Y^2\).
We have
\[
             \mathbb E |Y|^2\ge \epsilon^2 |A_0|^2/4,\qquad
             \mathbb E P_Y\le\tau |A_0|^2.
\]
Thus some \(Y\) has \(|Y|^2-100 P_Y\ge \epsilon^2 |A_0|^2/8\).
Remove vertices with more than \(|Y|/5\) poor partners in \(Y\).
The remaining \(X\) has size \(N\ge(19/20)|Y|\), and each pair of members of \(X\) has at least \(3|Y|/5\) choices of an intermediate vertex in \(Y\) forming two nonpoor pairs.

For any nonpoor pair its difference \(u\) has \(d(ub)\le2\delta p\) on at least \(\tau |B|\) values of \(b\), by the triangle inequality for \(d\).
The set of possible differences is contained in a set \(D_0\) of size at most \(64p/(\tau^2|B|)\le Q^{O(1)}N\) by (7).
Each difference in \(X-X\) has at least \(3|Y|/5\) representations as a sum of two elements of \(D_0\), by fixing one pair realizing it and varying the intermediate vertex.
The representations are distinct by the first summand.
Consequently \(|X-X|\le Q^{O(1)}N\), and \(N\ge Q^{-O(1)}|A|\) gives the second divergence in (4).

Every \(x\in X\) still has at least \(\epsilon |B|/2\) neighbors in the original \(B\).
Use the last conclusion after (7) with \(\tau=\epsilon/2\).
For
\[
             \Lambda=\{u:|S(u)|\ge\epsilon|B|/32\}
\]
it yields
\[
   \sum_{1\le t\le T}|t X\cap\Lambda|\gg\epsilon T N,\qquad
                   |\Lambda|\ll p/(\epsilon^2|B|)\le Q^{O(1)}N.
\]
The size estimate follows again from the sum of squares.
By Cauchy–Schwarz on the numbers of sets \(t X\) containing each member of \(\Lambda\),
\[
                \sum_{1\le t_0,t\le T}|t_0X\cap tX|
                                \ge T^2 N Q^{-O(1)}.
\]
Since each summand is at most \(N\), there is a fixed \(t_0\) and a set \(E\) of at least \(T Q^{-O(1)}\) integers \(t\) with intersection size at least \(N Q^{-O(1)}\).
Use this intersection as middle set in the triangle inequality.
Each of the two differences with it is contained in a dilation of \(X-X\), so
\[
                   |t_0 X-tX|\le Q^{O(1)} N .
\]
After scaling by \(1/t_0\) this is exactly (5).
We have now obtained (4) and (5) with \(K\le Q^{O(1)}\), a contradiction.
This proves (1).

<a id="waiting"></a>
## The first coefficient in a different direction

Partition the labels with \(v_s\ne0\) into two groups \(B_1,B_2\) so that no direction occurs in both groups and each group contains at least \(m/3\) labels.
To do so, take a largest class of a single direction if it has size at least \(m/3\), leaving exactly \(m\) others.
If every class is smaller than \(m/3\), accumulate whole classes until reaching \(m/3\).
This gives size less than \(2m/3\) and leaves at least \(m/3\).

For dyadic \(H\) with \(1\le H\le p\) let
\[
                 \mathcal A_H=\{a\in\mathcal A:H/2< j_a\le H\}.
\]
These sets cover all indices when \(H\) runs through powers of two up to \(p\), since \(2n<p\).
For \(a\in\mathcal A_H\), all nonzero \(v_s\) with \(d(as)\le H/2\) lie on a single line.
Consequently one of the two groups has no point there.

We show for a group \(B=B_i\) that the number of nonzero residues \(a\) with \(d(as)>H/2\) for every \(s\in B\) is \(O(p^3/(|B|H^2))\).
Use the representatives of \(B\) in the field.
Let \(b=\lfloor H/2\rfloor+1\) and let \(\Phi\) be the additive difference count of the interval \(0,\ldots,b-1\), divided by \(b\).
Its expansion as a sum of characters has nonnegative coefficients \(\gamma_t=b^{-1}p^{-1}|\sum_{r=0}^{b-1}\zeta^{tr}|^2\), with \(\gamma_0=b/p\) and total sum one by evaluating at zero.
It vanishes where \(d>H/2\).
As \(a\) ranges over the field, the Euclidean norm of
\[
             \sum_{s\in B}\Phi(as)-b|B|/p
                 =\sum_{t\ne0}\gamma_t\sum_{s\in B}\zeta^{tas}
\]
is at most \(\sqrt{p|B|}\), by the triangle inequality and character orthogonality for each \(t\).
At an avoiding residue the left side equals \(-b|B|/p\).
This gives the assertion and hence
\[
                        |\mathcal A_H|\ll p^3/(m H^2).               \tag{8}
\]

<a id="logs"></a>
## Summability at small products

Define for \(r\in[1,n]\)
\[
      L_H(r)=\sum_{\substack{d\ge1\\d\equiv\pm r\bmod p}}
                         -\log(1-\exp(-d/H)).
\]
For \(r>H\) this is \(O(\exp(-r/H))\).
For \(r\le H\) it is \(O(1+\log(H/r))\).
Indeed the first terms of the two progressions start at \(r,p-r\), each at least \(r\).
For \(u\le1,\ u>0\), \(1-e^{-u}\ge u/2\), and for \(u\ge1\) the logarithm series gives \(-\log(1-e^{-u})\ll e^{-u}\).
The later terms of each progression have an additional step of \(p/H\ge1\) in the argument, giving a bounded geometric tail.

Put \(S=\operatorname{supp}x\), ignoring the trivial case \(S=\varnothing\).
For \(a\in\mathcal A_H\),
\[
            Z_a(x)\le\sum_{s\in S}|x_s| L_H(d(as)).
\]
Apply (1) with \(A=\mathcal A_H,\ B=S\), using the positive representatives.
By (8), \(\max(p,|A||B|)\ll p^3/H^2\).
Consequently
\[
           \sum_{a\in\mathcal A_H,\ s\in S} L_H(d(as))^2
                            \ll\frac{p^3}{H^2}(H/p)^c .             \tag{9}
\]
Indeed for \(2^{-l-1}H<d(as)\le2^{-l}H,\ l\ge0\), the logarithmic square costs \(O((1+l)^2)\) and the count gains \(2^{-lc}\).
For \(2^lH<d(as)\le2^{l+1}H,\ l\ge0\), the square costs \(O(\exp(-2^{l+1}))\) and the count loses at most \(2^{(l+1)c}\).
If the upper cutoff exceeds \(p\), use the trivial count instead, which is within the same bound.
Both series converge.
Empty sets of labels cause no contribution.

By Cauchy–Schwarz in \(s\) and \(j_a\le H\), (9) gives
\[
          \sum_{a\in\mathcal A_H}j_a^2 Z_a(x)^2
                  \ll p^3(H/p)^c\sum_{s\in G}|x_s|^2 .
\]
Summing the geometric series over the allowed \(H\) proves (2).
It is the power in (1) which makes this final summation uniform.

<a id="selection"></a>
## A label with controlled logarithms for the modular products

Here is the arithmetic selection in the notation of [C1013 v3](Yin_C_G1013_v3.md#cylinders).
Let \(p\equiv1\bmod4,\ k^2=-1\bmod p\) and take the representatives \(T\subset G\) for multiplication by \(k\).
For \(x\in\mathbb R^T\) put \(S_a(x)=\sum_{s\in T} x_s(d(ksa)-d(sa))\).
Use the [array maps](Yin_C_G1013_v3.md#arrays)
\[
          (Ex)_s=-x_s,\qquad(Ex)_{ks}=x_s\quad(s\in T),\qquad
                   (Jq)_s=4q_s-q_{s/2}\quad(s\in G).
\]
In each display the scalar \(k\) and the map \(J\) refer only to this application.

For linearly independent \(u,v\in\mathbb Z^T\), there is a unimodular integral change of the pair to \(x,z\), and an \(a\in G\) with \(S_a(x)>0\), for which the following holds.
Write \(j_a\) for the first \(j\in[1,n]\) such that
\[
            S_a(x)(JE z)_{j/a}-S_a(z)(JE x)_{j/a}\ne0 .
\]
Then with an absolute constant,
\[
                            j_a Z_a(JE x)\ll S_a(x).                \tag{10}
\]
In particular the first nonzero scalar in this test is an integer multiple of \(\gcd(S_a(x),S_a(z))\).

To prove this, use \(v_s=((JE u)_s,(JE v)_s)\) in (2).
These vectors span the plane since \(E\) is injective and \(J\) is invertible by the norm estimate
\(3\|q\|_2\le\|Jq\|_2\le5\|q\|_2\).
Choose a primitive integer row annihilating the largest nonzero direction class and extend it to a unimodular matrix by the Euclidean algorithm.
The first combination \(x\) then has \(|\operatorname{supp}JE x|=m\).
Apply (2) to this array using \(\mathcal A=\{a:S_a(x)\ne0\}\).
Use as \(L_a\) the line of \((S_a(u),S_a(v))\) before the row change.
The index \(j_a\) is unchanged by the invertible transformation, and the transformed determinant condition is exactly the one in (10).
By (2) and the [order matrix bound of C1013 v1, (9)](Yin_C_G1013_v1.md#matrix),
\[
       \sum_{a\in\mathcal A}j_a^2 Z_a(JE x)^2
           \ll p^3\|x\|_2^2
           \ll \sum_{a\in\mathcal A}|S_a(x)|^2 .
\]
Here \(\|Ex\|_2^2=2\|x\|_2^2\), and on \(G\) the squared sum of the orders is twice that on \(T\).
The right side is positive.
Some \(a\) has the required bound with \(|S_a(x)|\) on the right, and changing the sign of the first row if necessary gives (10).
The divisibility follows directly from the integral arrays.

<a id="scope"></a>
## Remaining analytic question

On the circle of radius \(\exp(-1/j_a)\), the absolute sum of the logarithmic series after removing the initial monomial in the first product is at most \(Z_a(JE x)\), by [the two residue classes in the expansion](Yin_C_G1013_v2.md#products).
The estimates here select this radius and certify a nonzero transverse coefficient.
A measure bound still needs an analytic comparison on that disk with the actual repetition of its image points accounted for.

## Assessment history

### Decision first-transverse-label

| Field | Value |
| --- | --- |
| date | 2026-12-31T09:11 |
| status | proved |
| reason | I adopt (1), (2) and (10) after R3080 and R3081. I checked the digit cost when the two sets have unequal sizes, the common spectrum for the dilations, the partition into direction classes and the geometric summation over the waiting time. The selection supplies an order and an integral coefficient. The use of the resulting radius in a measure bound requires a separate analytic argument. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C1013 v4](#statement) | Small products of two arbitrary sets of nonzero residues admit a power saving at the critical product of their sizes. The estimate gives a square sum bound at the first label off a moving line and selects a cusp for the derivative ratios. |
| argument | [Costs of dilations](#sums) | Iteration with an explicit loss at each operation. |
| argument | [Small scalars](#digits) | Deriving a large full difference set from a long interval. |
| argument | [Fourier coefficients](#spectrum) | Many multiples in the same spectrum. |
| argument | [Common neighbors](#neighbors) | One subset with controlled differences under many dilations. |
| argument | [Direction classes](#waiting) | Distribution of the first label off the prescribed line. |
| argument | [Logarithmic sums](#logs) | Use of (1) at each scale and summation for (2). |
| argument | [Choice of a cusp](#selection) | Integral change of rows and order comparison for (10). |
| argument | [Analytic scope](#scope) | Control on the specified circle. |
| dependency | [C1013 v3](Yin_C_G1013_v3.md#cylinders) | Parameters for the two products. |
| dependency | [C1013 v3](Yin_C_G1013_v3.md#arrays) | The array maps. |
| dependency | [C1013 v1](Yin_C_G1013_v1.md#matrix) | Lower bound for the order matrix. |
| dependency | [C1013 v2](Yin_C_G1013_v2.md#products) | Two progressions in the logarithm. |
| support | [Tao08](../audits/literature/Tao08/readme.md#triangle) | Difference inequality proved here. |
| support | [Tao08](../audits/literature/Tao08/readme.md#covering) | Covering argument. |
| support | [Pet12](../audits/literature/Pet12/readme.md#edition) | Choice of a minimal-growth subset. |
| support | [BKT04](../literature/pdf/BKT04.pdf#page=7) | Comparison of dilations, pp. 6–7. |
| review | [R3080](../audits/reviews/Yin_R_G3080_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |
| review | [R3081](../audits/reviews/Yin_R_G3081_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |

## Current assessment

[Selected decision](#decision-first-transverse-label)
