---
author: Yin
---

# Full integrality of cut polynomials requires large blocks in a repeated branch

<a id="origin"></a>
## Comparing the required precision with the length

I considered [the simultaneous congruences for the exceptional edge](../strategies/Yin_S_G0079.md#test) on 31 December 2026 UTC for [Sheng Yin's continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) of the [common problem](../tasks/Yin_T_G0002_v1.md#contract).
The [finite precision construction](Yin_C_G1015_v3.md#statement) meets every prescribed number of layers on graphs of a length depending on that number.
At a prime of the denominator, the two boundary states have one leading eigenvalue each after separation by the complement involution.
Their ratio can be tested using just the minimum cuts.
I use the [two logarithms estimate of Yu](../audits/literature/Yu99/Yin_U001.md#fixed-input-logarithmic-bound) to compare the scalar congruence with the full precision required on the same graph.
The degree and height costs below include changes in the graph and in the prime.

<a id="statement"></a>
## The size of one copy of the blocks

Take integers \(r\ge4,\ s\ge1,\ k\ge1\) with \(sk=r\).
A block is a finite connected simple bipartite graph with parts called left and right.
It has \(k\) distinct incoming vertices on the right and \(k\) distinct outgoing vertices on the left, each list ordered.
These vertices have degree \(r-1\) inside the block and the remaining vertices have degree \(r\).
For a subset \(E\) of a block write \(i(E),j(E)\) for the numbers of its incoming and outgoing vertices, and \(c_{\rm int}(E)\) for the size of its boundary inside the block.
Assume, for every nonempty proper subset,
\[
                     c_{\rm int}(E)>|i(E)-j(E)| .                    \tag{1}
\]

Form a branch from a left terminal \(u\) to a right terminal \(v\) using \(\ell\ge1\) copies of one block \(B\).
One further block \(U\) may precede the copies and one further block \(V\) may follow them.
Each of these, when present, satisfies the same hypotheses and can differ from \(B\).
Match the outgoing list of each block to the incoming list of the next by the given order, join \(u\) to the entire first incoming list and join the last outgoing list to \(v\).
Use \(s\) identical branches with disjoint interiors and common terminals to form \(G\).
Write
\[
           h=n_B+n_U+n_V,\qquad
           n=2+s(\ell n_B+n_U+n_V),\qquad m=nr/2 ,
\]
where \(n_B,n_U,n_V\) are the vertex counts, with zero used for absent blocks.
No restriction is placed on the positive integer vertex weights, even across copies of the same block.

For integers \(0<a<b,\ \gcd(a,b)=1\), put \(q=a/b,\ t=b/a\).
Write \(c(S)\) for the number of edges of \(G\) crossing a vertex subset \(S\), \(w(S)\) for the sum of its weights and \(\epsilon(S)\) for the indicator that it separates \(u,v\).
Use
\[
             F(z)=\sum_{S\subseteq V(G)}
                       (-1)^{\epsilon(S)} q^{c(S)-r\epsilon(S)}
                                       z^{w(S)} .
\]
This is the [cut polynomial](Yin_C_G1015_v1.md#statement) with exceptional parameter \(\lambda=q^{-r}\).
There is an absolute \(C>1\) such that
\[
 \begin{split}
      F(1)\in\mathbb Z\quad&\Longrightarrow\quad
            \ell\le C^r b^2 h^2(\log(2b))^2\log(2\ell),             \tag{2}\\
      F\in\mathbb Z[z]\quad&\Longrightarrow\quad
            h\ge C^{-r}\frac{ b^{(r-2)/3}}{\log(2b)} .              \tag{3}
 \end{split}
\]
Different absolute constants in the proof may be absorbed by enlarging \(C\).
In particular for \(b\to\infty\), any fixed polynomial bound on \(h\) in \(r\) excludes integrality eventually, uniformly in the length and all vertex weights.
This applies to both [families in C1015 v3](Yin_C_G1015_v3.md#branches), including the case of crossing minimum cuts.

<a id="cuts"></a>
## The boundary assignments

The resulting graph is connected, simple, bipartite and \(r\)-regular.
Fix the terminal bits in one branch, using bit one for membership in a subset.
An interface of two masks has at least the absolute difference of their numbers of ones as crossing count.
This includes the terminal interfaces with \(k\) identical bits.
Inside each block, (1) gives at least the absolute change from incoming to outgoing count, strictly more unless the entire block has constant membership.
Consequently opposite terminal bits require at least \(k\) crossings per branch.
For equality, each block is constant and there is exactly one change of bit at an interface.
All such choices attain equality.
For equal terminal bits the only configuration without any crossing is the constant one.
In particular the minimum separating cut of \(G\) is \(r\).

For each length \(j\ge1\), keeping the blocks and all other data except the length fixed, let \(A_j\) be the sum of \(t^{c}\) for the first branch with terminal bits \(1,1\), where \(c\) counts its own crossings.
Let \(B_j\) be the corresponding sum for bits \(1,0\) divided by \(t^k\).
These quantities do not use vertex weights.
Put \(u_0=\mathbf 1_{U\ {\rm present}}+\mathbf 1_{V\ {\rm present}}\).
For each prime \(p\mid b\), let \(e=v_p(b)\) with \(v_p(p)=1\).
In rationals with denominators prime to \(p\), we have
\[
                    A_j\equiv1,\qquad B_j\equiv j+u_0+1
                                      \pmod{p^e}.                  \tag{4}
\]
This follows from the minimum counts since \(v_p(t)=e\).

Complement membership on the left color class as in [C1015 v3](Yin_C_G1015_v3.md#cuts).
It changes \((c,\epsilon)\) to \((m-c,1-\epsilon)\) on the whole graph.
Complementing all vertices exchanges the two assignments of either terminal type.
Multiplying independent branch sums gives the exact identity
\[
            F(1)=-2q^{m-r}(A_\ell^s-B_\ell^s).
\]
In particular integrality of this value implies
\[
          v_p(A_\ell^s-B_\ell^s)\ge (m-r)e-v_p(2),\qquad
          m-r=\frac{sr}{2}(\ell n_B+n_U+n_V)\ge sr\ell .            \tag{5}
\]
We use the factor two also at \(p=2\).
By (4) and (5), \(A_\ell,B_\ell\) are both \(p\)-units.

<a id="transfer"></a>
## Two restrictions of the transfer matrix

Index rows and columns by the \(2^k\) binary masks of length \(k\).
For a block \(D\) let \(M_D(x,y)\) sum
\[
                     t^{c_{\rm int}(E)+d(x,I(E))}
\]
over subsets \(E\) with outgoing mask \(y\).
Here \(I(E)\) is its incoming mask, and \(d(x,I(E))\) is the number of different bits.
The incoming matching is thus included, and the final matching is accounted for by a column \(y_i\) with entries \(y_i(x)=t^{d(x,\mathbf i)}\) for the homogeneous mask \(\mathbf i\), \(i=0,1\).
Use the identity matrix for an absent block.
With \(e_1\) the coordinate vector at \(\mathbf1\),
\[
         a_\pm(j):=A_j\pm t^k B_j
            = e_1^{\mathsf T} M_U M_B^j M_V (y_1\pm y_0).           \tag{6}
\]
The transfer matrices commute with the permutation of masks interchanging zero and one in every slot.
Modulo \(p^e\), each present block matrix is the diagonal projection onto the two homogeneous masks, by connectedness and the definition of the entries.

Restrict (6) to the spaces on which complementation acts by \(+1\) or \(-1\), respectively.
In either case take the coordinates at one representative from each complementary pair, starting with \(\mathbf1\).
The missing coordinates are filled by the same or the opposite values.
This basis uses only integer entries and requires no division by two.
The restricted matrix \(M_\pm\) of \(M_B\) has size \(l=2^{k-1}\), and reduces modulo \(p^e\) to the projection \(P_1\) on the first coordinate.
The restricted row and column of (6), written \(x_\pm^{\mathsf T}\) and \(y_\pm\) after the end blocks, reduce to the first coordinate row and column, respectively.
In particular (6) holds in the form \(x_\pm^{\mathsf T} M_\pm^j y_\pm\) also for \(k=1\).

<a id="local"></a>
## Separation of the two eigenvalues

Fix any one prime \(p\mid b\).
All valuations below are chosen compatibly in a number field splitting both characteristic polynomials and \(Z^s-1\), enlarged to contain a primitive third root of unity and \(i=\sqrt{-1}\).
We use a prime over \(p\), [the integer ideal valuations and their normalization](../audits/literature/BGH21/Yin_U001.md#normalization), and write \(v\) for the corresponding valuation with \(v(p)=1\).
We use [the degree and extension rules](Yin_C_G0933_v4.md#weights), so this same normalization restricts to each subfield.
In particular \(v\) on rationals is \(v_p\), and the valuations of products and sums satisfy the ordinary valuation rules.
We use the [finite splitting field statements](../audits/literature/Mil22/readme.md#finite-splitting-field) at their recorded scope.

Each characteristic polynomial \(\chi_\pm(Z)=\det(Z I-M_\pm)\) is monic with coefficients integral at \(p\).
Every root has nonnegative valuation since otherwise its highest power would be the unique term of least valuation.
The reduction is \(Z^{l-1}(Z-1)\), so factoring and reducing gives one simple root \(\xi_\pm\) reducing to \(1\), all others reducing to zero.
Also \(v(\xi_\pm-1)\ge e\), by evaluating at \(1\) and using the matrix congruence modulo \(p^e\).
For each sign put
\[
       E_\pm=\frac{\operatorname{adj}(\xi_\pm I-M_\pm)}
                         {\chi_\pm'(\xi_\pm)},\qquad
       c_\pm=x_\pm^{\mathsf T} E_\pm y_\pm .
\]
The denominators are units at the chosen prime.
The adjugate commutes with the matrix and has image in the eigenspace by the adjugate identity.
Its trace equals \(\chi_\pm'(\xi_\pm)\) by differentiating the determinant in the diagonal entries.
Since the eigenspace has dimension one, \(E_\pm\) has rank one and trace one, hence is a projection.
These assertions also hold for size one, with adjugate one.
Reducing the formula modulo valuation \(e\) gives \(E_\pm\equiv P_1\) and \(c_\pm\equiv1\).
Then \(M_\pm-\xi_\pm E_\pm\) annihilates the projection on either side and all its entries have valuation at least \(e\).
Consequently
\[
             v\big(a_\pm(j)-c_\pm\xi_\pm^j\big)\ge ej
                               \qquad(j\ge1).                       \tag{7}
\]

Set \(\eta=\xi_+/\xi_-\).
There is an exact test for its distance from one.
By (4) and (6),
\[
 \begin{split}
 a_+(j+1)a_-(j)-a_-(j+1)a_+(j)
    &=2t^k(B_{j+1}A_j-B_j A_{j+1}),\\
 v(B_{j+1}A_j-B_j A_{j+1})&=0 .
 \end{split}
\]
Choose any \(j\) with \(ej>ek+v_p(2)\), regardless of the graph length being tested.
By (7) the left side differs from
\(c_+c_-(\xi_+\xi_-)^j(\xi_+-\xi_-)\) by an element of valuation at least \(ej\).
The factors outside the difference are units.
Thus
\[
                         v(\eta-1)=ek+v_p(2).                       \tag{8}
\]
In particular \(\eta\) is nontorsion.
Indeed for \(v(y)>1/(p-1)\), the binomial formula gives \(v((1+y)^p-1)=v(y)+1\) since the linear term strictly dominates every higher term.
Raising to an exponent prime to \(p\) preserves the distance valuation by the geometric sum.
Equation (8) meets the strict threshold also for \(p=2\), so no positive power equals one.

<a id="field"></a>
## The residue field for the two logarithms

Assume \(F(1)\in\mathbb Z\).
Put \(x=B_\ell/A_\ell\), a rational \(p\)-unit.
From (5) and the product over all \(s\)-th roots of unity, some such root \(\rho\) satisfies
\[
                  v(x-\rho)\ge\frac{(m-r)e-v_p(2)}s
                              \ge r\ell e-1 .                      \tag{9}
\]
For \(x^s=1\) take \(\rho=x\) and interpret the left side as infinity.
The last bound is greater than \(v_p(s)\) since \(r\ge4,\ s\le r\) and \(v_p(s)\le\log_2 r< r-1\).
It is also at least \(e\ell\).

All elements of \(\mathbb Q(\xi_+,\xi_-,\rho)\) can be approximated by rationals to arbitrary precision at this valuation.
For the roots \(\xi_\pm\) start at \(1\) with the corresponding polynomial \(\chi_\pm\).
For \(\rho\) start at \(x\) with \(Z^s-1\).
In each case, for polynomial \(H\), desired root \(\gamma\) and rational starting number \(z\), one has
\[
                  v(z-\gamma)>v(H'(\gamma))=:w\ge0 .
\]
All coefficients, the starting point and the root have nonnegative valuation.
If the root is not already reached, \(v(H'(z))=w\) by subtraction and
\[
         v\left(z-\frac{H(z)}{H'(z)}-\gamma\right)
                                \ge 2v(z-\gamma)-w .
\]
Indeed expansion at \(z\) shows that the terms past the linear one have valuation at least \(2v(z-\gamma)\).
Each new approximation is rational and the excess over \(w\) at least doubles.
The approximation property is preserved by sums and products and by reciprocals of nonzero elements, using that approximants sufficiently close to a nonzero number have its valuation.
Thus the residue field of this subfield at the chosen prime is \(\mathbb F_p\).
For an integral element use a rational approximation differing by positive valuation, whose reduction is in \(\mathbb F_p\).

Let \(K\) be that subfield with a primitive third root of unity adjoined for \(p=2\), or with \(i\) adjoined for \(p>2\).
For \(D_K=[K:\mathbb Q]\) and the residue degree \(f\) at this prime we have
\[
                        D_K\le 2s l^2,\qquad f\le2 .                \tag{10}
\]
Indeed the three generators before the extra root have degrees at most \(l,l,s\) and the last extension has degree at most two.
The residue degree bound follows from the same degree formula used above.
This choice satisfies the field hypothesis in [Yu99, (1.2)](../literature/pdf/Yu99.pdf#page=1).
In particular the factor \(p^f\) in the valuation bound is at most \(b^2\), uniformly even when many masks are needed.

<a id="form"></a>
## The multiplicative expression

We have
\[
              2t^k(B_\ell-\rho A_\ell)=
                   (1-\rho t^k)a_+(\ell)-(1+\rho t^k)a_-(\ell).
\]
Since \(1\pm\rho t^k\) are units at this prime, (7) and (9) imply
\[
       v(\eta^\ell\omega-1)\ge e\ell,\qquad
           \omega=\frac{(1-\rho t^k)c_+}{(1+\rho t^k)c_-} .          \tag{11}
\]
Both \(\eta,\omega\) lie in \(K^\times\) and are units at the specified prime.
One must allow the possibility of equality to zero inside the valuation.

<a id="heights"></a>
## Cost of changing the matrices

Use the [absolute logarithmic Weil height](../audits/literature/Yu99/Yin_U001.md#prime-ideal-valuation-and-height-conventions) \(h_0\).
By the [place formulas](Yin_C_G0933_v4.md#weights), it is subadditive under multiplication, invariant under inversion and satisfies \(h_0(\gamma^m)=|m|h_0(\gamma)\) for \(\gamma\ne0\).
In particular \(h_0(\rho)=0\).
We set \(h_0(0)=0\).
The triangle inequality at infinity and the maximum inequality at finite places give
\[
 h_0(\gamma_1+\cdots+\gamma_j)
          \le\log j+\sum_{i=1}^j h_0(\gamma_i) .
\]
For a nonzero polynomial \(A(Z)\) with integer coefficients, the same bounds with common powers of \(Z\) give
\[
              h_0(A(\gamma))\le\log\|A\|_1+
                                      (\deg A)h_0(\gamma),
\]
where \(\|\cdot\|_1\) sums absolute coefficients.

We show with an absolute constant \(C_1>1\) that
\[
                      h_0(\eta)+h_0(\omega)
                              \le C_1^r h\log(2b) .                \tag{12}
\]
To see this put \(H=rh\).
In any block transfer each term has exponent at most the number of internal edges plus \(k\), equal to \(r n_D/2\) by the degree count for a block with \(n_D\) vertices.
The exit vector uses exponents at most \(k\).
The restricted entries involve at most two sums or differences of the original entries.
Thus a common denominator \(D_*=a^{2H}\) clears all entries of \(M_\pm,x_\pm,y_\pm\), including the product of the last block and the exit column.
After multiplication by \(D_*\), the absolute values of the integers are at most \(\exp(C_2 H\log(2b))\).
Indeed each assignment contributes a product \(b^j a^{2H-j}\) of size at most \(b^{2H}\), with at most \(2^{h+k+3}\) terms per entry, allowing the last mask sum and the signs.

The number \(D_*\xi_\pm\) is an eigenvalue of an integer matrix of size \(l\), hence integral.
Every conjugate is an eigenvalue and has modulus at most \(l\) times the maximum absolute entry by considering the largest coordinate of an eigenvector.
The height definition and division by \(D_*\) give \(h_0(\xi_\pm)\ll H\log(2b)\).
To bound \(c_\pm\), multiply the numerator
\[
          x_\pm^{\mathsf T}\operatorname{adj}(Z I-M_\pm)y_\pm
\]
and denominator \(\chi_\pm'(Z)\) by the same \(D_*^{l+1}\).
Both are then integer polynomials in \(Z\) of degrees at most \(l\), of log length \(O(l(H\log(2b)+\log(2l)))\).
This follows by expanding the determinants, with at most \(l!\) products of \(l\) entries for each size \(l\) determinant, at most \(l^2\) choices for the accompanying row and column entries, and a factor at most \(l\) for differentiation.
This estimates the polynomials before substituting \(\xi_\pm\), so there is no summation of separate height bounds over \(l!\) terms.
Taking the quotient at \(\xi_\pm\) gives \(h_0(c_\pm)\ll l H\log(2b)\) since \(\log(2l)\le r\log 2\).
The preceding height inequalities and \(h_0(t)=\log b\) prove (12).

<a id="precision"></a>
## Comparison with the required precision

If \(\eta^\ell\omega=1\), then \(\ell h_0(\eta)=h_0(\omega)\).
Since \(\eta\) is nontorsion by (8), [Vou96, Corollary 2](../audits/literature/Vou96/Yin_U001.md#height) gives
\[
          h_0(\eta)\gg\frac1{D_K\log^3(2D_K)} .
\]
For degree one the lower bound follows directly from \(h_0(\eta)\ge\log 2\).
For higher degrees use the actual degree at most \(D_K\) in the [same height convention](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization).
By (10) and (12) we obtain \(\ell\le C_3^r h\log(2b)\).

If \(\eta^\ell\omega\ne1\), apply the [displayed introductory consequence of Theorem 1 of Yu99](../audits/literature/Yu99/Yin_U001.md#fixed-input-logarithmic-bound), published edition p. 337, with two inputs \(\eta,\omega\), exponents \(\ell,1\), and bound \(B_*=\max(3,\ell)\).
I checked the displayed consequence on [the original page](../literature/pdf/Yu99.pdf#page=1) and use the theorem at the recorded statement scope.
The prescribed field and unit conditions were checked in (10) and (11).
The estimate does not require independence of the inputs.
Dividing the integer ideal valuation by the ramification index cancels its first power in this bound for two inputs.
Thus
\[
    v(\eta^\ell\omega-1)
     \ll D_K^6\frac{p^f}{(f\log p)^2}\log(2D_K)
       \max(h_0(\eta),\log p)\max(h_0(\omega),\log p)\log B_* .
\]
By (10), (12) and \(p\le b\), this is at most
\(C_4^r b^2 h^2(\log(2b))^2\log(2\ell)\).
Comparison with (11), using \(e\ge1\), proves (2) in this case.
The estimate in the equality case also implies (2).

Now suppose the entire polynomial is integral.
The [first nonterminal weight bound of C1015 v1, (4)](Yin_C_G1015_v1.md#statement) applies since all graph requirements, including the minimum separating cut size, hold here.
It gives \(b^r\le n-2\le s\ell h\).
Put \(B'=b^r/(s h)\).
If \(B'\ge2\), monotonicity of \(x/\log(2x)\) for \(x\ge2\) and (2) give
\[
              B'\le C^r b^2 h^2(\log(2b))^2\log(2B').
\]
Use \(\log(2B')\le (r+1)\log(2b)\) and \(s\le r\) to obtain (3) after enlarging \(C\).
When \(B'<2\) the bound \(h>b^r/(2s)\) suffices.
Since \(r-2\ge r/2\), for large \(b\) the bound in (3) is at least \(b^{r/12}/\log(2b)\), which eventually exceeds any fixed polynomial in \(r\), uniformly for \(r\ge4\).
For example the ratio \(b^{r/12}/r^A\) is increasing on \(r\ge4\) for sufficiently large \(b\) at any fixed \(A>0\).

<a id="application"></a>
## The blocks with nested and crossing minimum cuts

For \(K_{r,r}\) with a matching of size \(k\) removed, use the endpoints of the missing edges as the two lists of ports, in their natural order.
Condition (1) holds for every \(1\le k\le r,\ r\ge4\).
To check it, choose the smaller of \(E\) and its complement, of size \(m_0\) with \(1\le m_0\le r\).
The two sides of (1) are unchanged by complementation.
Write \(x,y\) for the chosen cardinalities on the two sides.
In the complete graph the cut has size \(r m_0-2xy\).
At most \(m_0\) crossing edges are removed, so the remaining cut has size at least
\[
               (r-1)m_0-m_0^2/2\ \ge\ m_0\ \ge\ |i(E)-j(E)|.
\]
Equality throughout would require \(r=m_0=4,\ x=y=2\) and four crossing removed edges.
Then \(k=4\), both port counts are two and their difference is zero, a contradiction.
This proves the condition, also showing that the block is connected.

With no end blocks, \(h=2r\).
Thus (3) excludes the [finite precision construction](Yin_C_G1015_v3.md#lengths) from giving an integral polynomial along any sequence with \(b\to\infty\), even after arbitrary changes to every vertex weight.
The obstruction also applies with end blocks satisfying (1) when the sum of their sizes and \(n_B\) stays below (3).
In this use the scalar comparison alone restricts the length, and the coefficient bound supplies its competing lower bound.
The proof gives no such exclusion for all graphs with different successive blocks of unrestricted sizes, or for arbitrary exceptional parameters.
In particular it does not prove a uniform positive Mahler measure bound in the common contract.

## Assessment history

### Decision repeated-branches

| Field | Value |
| --- | --- |
| date | 2026-12-31T10:16 |
| status | proved |
| reason | I adopt (2), (3) and their application after R3099 and R3100. I checked the count of minimum cuts at successive lengths, both restrictions of the complement action at two, the exact valuation of the eigenvalue ratio minus one and the rational approximation giving residue degree at most two after adjoining the required root of unity. The two alternatives in (11) use the actual height and field costs. The scalar estimate alone bounds the length. Combining it with the lower bound on the number of vertices excludes both finite precision families for unbounded denominators, even when every vertex weight can change. This gives no exclusion for arbitrary nonrepeated graphs. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C1015 v5](#statement) | For identical branches with the specified repeated block and optional end blocks, integrality at one bounds the repetition count. Full coefficient integrality forces the stated minimum size of one copy of the blocks, which excludes the earlier nested and crossing families as the denominator grows. |
| argument | [Boundary assignments](#cuts) | Minimum separating cuts and the two terminal assignments. |
| argument | [Transfer matrix](#transfer) | Complementary states including at the prime two. |
| argument | [Leading eigenvalues](#local) | Exact error and nontorsion of the ratio. |
| argument | [Residue field](#field) | Rational approximation and control of the residue degree. |
| argument | [Two logarithms](#form) | Multiplicative expression at the selected prime. |
| argument | [Heights](#heights) | Uniform dependence on the state count and block size. |
| argument | [Precision](#precision) | Separate zero case, Yu estimate and vertex count. |
| argument | [Consequence for the constructed graphs](#application) | All port counts, arbitrary vertex weights and the remaining limitations. |
| dependency | [C1015 v1](Yin_C_G1015_v1.md#statement) | Exceptional parameter and the lower bound on the number of vertices. |
| dependency | [C1015 v3](Yin_C_G1015_v3.md#statement) | Earlier graphs and scalar comparison. |
| dependency | [C1015 v3](Yin_C_G1015_v3.md#branches) | The two branch families. |
| dependency | [C1015 v3](Yin_C_G1015_v3.md#cuts) | Complementing the first color class. |
| dependency | [C1015 v3](Yin_C_G1015_v3.md#lengths) | Full versus fixed precision. |
| dependency | [BGH21](../audits/literature/BGH21/Yin_U001.md#normalization) | Valuation at a prime ideal. |
| dependency | [C933 v4](Yin_C_G0933_v4.md#weights) | Finite extensions and heights. |
| dependency | [Mil22](../audits/literature/Mil22/readme.md#finite-splitting-field) | Splitting field calculation. |
| dependency | [Yu99](../audits/literature/Yu99/Yin_U001.md#prime-ideal-valuation-and-height-conventions) | Height and residue degree. |
| dependency | [Yu99](../audits/literature/Yu99/Yin_U001.md#fixed-input-logarithmic-bound) | Displayed bound on page 337 with two inputs. |
| dependency | [Vou96](../audits/literature/Vou96/Yin_U001.md#height) | Height lower bound for the nonzero power relation. |
| dependency | [Smy08](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization) | Absolute height normalization. |
| review | [R3099](../audits/reviews/Yin_R_G3099_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |
| review | [R3100](../audits/reviews/Yin_R_G3100_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |

## Current assessment

[Selected decision](#decision-repeated-branches)
