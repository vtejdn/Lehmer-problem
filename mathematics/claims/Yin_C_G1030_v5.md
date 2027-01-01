---
author: Yin
---

# All nontorsion factors with a bounded number of distinct tail exponents

<a id="origin"></a>
## A common polynomial with arbitrary collisions of exponents

On 1 January 2027 UTC I developed this argument for Sheng Yin in [the signed cyclic family](../strategies/Yin_S_G0096.md#allocation) under [the individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) of the [common problem](../tasks/Yin_T_G0002_v1.md#contract).
A research delegate proposed [one auxiliary polynomial for the constant tail](Yin_C_G1030_v4.md#norm), using [the other endpoint positions to prove nonvanishing](Yin_C_G1030_v4.md#nonvanishing).
Here I give the argument for any fixed bound on the number of different tail exponents.
I group the actual integer exponents modulo one endpoint exponent at every binary digit.
This allows arbitrary relations between all the delays.
A linear functional on a space of bounded dimension controls the exceptional orders in the nonvanishing proof.
The statement allows all lengths of the tail, even zero, and every irreducible factor of positive measure.
The proof below supplies the steps for this change in scope.

<a id="statement"></a>
## A uniform lower bound for individual factors

Fix an integer \(B_0\ge1\).
Let \(h\ge4,\ m\ge0\) be integers and let \(\mathcal B\subseteq [h,3h]\cap\mathbb Z\) have size at most \(B_0\).
Use the matrices
\[
  T(t)=\begin{pmatrix}1&t\\1&-t\end{pmatrix},\qquad
  P(X)=\operatorname{tr}\prod_{j=1}^{h+m}T(\epsilon_j X^{a_j})
\]
in increasing order from left to right with
\[
 \begin{array}{ll}
  a_j=4h+2j-1,\quad \epsilon_j=1 & (1\le j\le h),\\
  a_j\in\mathcal B,\quad\epsilon_j\in\{1,-1\} & (h<j\le h+m).
 \end{array}
\]
There are no restrictions on the order or repetitions in the second row.

Use natural logarithms and Haar probability measure \(\nu_{\mathbb T}\) on the circle as in [Den09, arXiv 0905.0604v1, Section 1, pp. 1–2](../audits/literature/Den09/Yin_U001.md#mahler-measure).
The total logarithmic Mahler measure with multiplicity is
\[
    m\left(c\prod_i(X-z_i)\right)
       =\log|c|+\sum_i\log\max(1,|z_i|)
       =\int_{\mathbb T}\log\left|c\prod_i(X-z_i)\right|d\nu_{\mathbb T}.
\]
The [root formula](../audits/literature/Den09/Yin_U001.md#root-formula-scope) uses [Hay59, TIFR electronic edition, Part I, Section 1.2, pp. 3–4, (1.2)](../audits/literature/Hay59/Yin_U001.md#hay59-u001), removing zeros at zero and including circle zeros.
Here \(m(F)\) denotes the measure of a polynomial, while \(m\) alone denotes the tail length.

There is a constant \(c(B_0)>0\) such that every monic noncyclotomic irreducible factor \(Q\) of \(P\) over \(\mathbb Q\) satisfies
\[
                          \boxed{\quad m(Q)\ge c(B_0).\quad}           \tag{1}
\]
The constant is uniform in \(h,m,\mathcal B\), the signs and the choice of factor.
No real root is required.

<a id="degree"></a>
## A hypothetical shrinking sequence

Suppose (1) fails and take a sequence of factors of degree \(d\) and total measure \(\mu=m(Q)\to0\).
All constants below can depend on \(B_0\) only.
In calculations with a vector of tail exponents write \(\mathcal B=\{b_1,\ldots,b_l\}\), \(\mathbf b=(b_1,\ldots,b_l)\), allowing \(l=0\).

We give the changes to [the word and annulus calculations of C1030 v2](Yin_C_G1030_v2.md#roots).
Put \(n_0=h+m,\ t_j=\epsilon_j X^{a_j}\).
With indices taken cyclically, the trace expands as
\[
            P=\sum_{u\in\{0,1\}^{n_0}}
                         (-1)^{\sum_j u_{j-1}u_j}\prod_j t_j^{u_j}.
\]
The all-zero and all-one words give constant coefficient one and leading coefficient \((-1)^{n_0}\prod_j\epsilon_j=\pm1\).
Complementing every bit changes the sign by this same factor, since the change in the adjacency sum is \(n_0-2\sum_j u_j\).
Hence inversion preserves the roots and they are algebraic units.
In particular \(Q\) has integer coefficients and its roots are nontorsion.
For \(0<|X|<6^{-1/h}\), all \(|t_j|<1/6\).
The projective action \(w\mapsto(1-t_jw)/(1+t_jw)\) maps \(|w|\le2\) strictly inside itself.
So does the square of the product.
The product is invertible and cannot have trace zero since its square would then be scalar.
Together with symmetry under inversion this gives \(|\log|\alpha||\le(\log6)/h\) for every root \(\alpha\) of \(Q\).

Use [C855 v2, part A](Yin_C_G0855_v2.md#statement) for the nonzero nontorsion algebraic unit of original degree \(d\), including possible power coincidences.
The [unit normalization](Yin_C_G0855_v2.md#raw-p-two-norm-descent) and the product formula give
\[
       \tfrac1{10}\le d\sum_{Q(\alpha)=0}\log^2|\alpha|
                          \le 2d\mu(\log6)/h .
\]
Thus \(\mu>0\) and
\[
                       d/h\longrightarrow\infty,\qquad
                         D=\lceil d/h\rceil\longrightarrow\infty.     \tag{2}
\]
In particular \(d\to\infty\).

<a id="tail"></a>
## The tail accounts for few roots

Use a dyadic valuation on \(\overline{\mathbb Q}\) normalized by \(\nu(2)=1\) and bars for reduction in its residue field.
For a root \(\alpha\) let \(\xi=\bar\alpha\), \(q\) its odd order, \(\zeta_\xi\) its unique odd order lift, and
\[
         x_\alpha=\nu(\alpha-\zeta_\xi),\qquad
         m_\xi=\#\{\alpha:Q(\alpha)=0,\ \bar\alpha=\xi\},\qquad
         \rho_\xi=\min_{\bar\alpha=\xi,\ Q(\alpha)=0}x_\alpha .
\]
The lifts exist uniquely since all roots of \(X^q-1\) have distinct reductions.
The distances are positive and finite by nontorsion.
The word expansion gives \(\bar P=\prod_j(1+X^{a_j})\).
Also for every root of \(Q\) there is some \(j\) with
\[
                            \nu(1-\alpha^{a_j})\ge1/2 .               \tag{3}
\]
Indeed expand each adjacency sign as \(1-2u_{j-1}u_j\).
Selecting \(r\) edges forces their incident bits to equal one and removes at most \(2r\) factors \(1+t_j\) from the product belonging to the empty selection, at cost \(r\) in the valuation.
If every valuation in (3) were smaller than \(1/2\), the same would hold for \(1+t_j\) since the two signs differ by twice a unit.
The term of the empty selection would then have strictly least valuation, impossible at a root.
This is the [edge argument of C1030 v2](Yin_C_G1030_v2.md#alphabet).

Call a class a tail class if \(q\mid b_i\) for some \(i\).
For a root in a tail class, some \(b_i\) satisfies \(\nu(1-\alpha^{b_i})\ge1/2\).
Indeed if (3) was obtained in the progression then \(q\mid a_j\) and oddness gives \(x_\alpha=\nu(1-\alpha^{a_j})\ge1/2\), whence the same bound at every multiple of \(q\).
For a nontail class (3) must come from the progression, so there \(x_\alpha\ge1/2\).

For any \(1\le n\le6h\) the positive integer \(R_n=|\prod_{Q(\alpha)=0}(1-\alpha^n)|\) satisfies
\[
              d^{-1}\log R_n\le4\log K/K+8K h\mu/d
\]
for integers \(K\ge2\) by [C147 v6, (1)](Yin_C_G0147_v6.md#harmonic), using all embeddings at the original degree as checked in [R1255](../audits/reviews/Yin_R_G1255_v1.md#finding).
Thus \(\log R_n=o(d)\) uniformly by first fixing \(K\) and then increasing it.
It follows from (3) that only \(o(d)\) roots are in tail classes, by summing \(2\nu(R_{b_i})\) over the bounded list.
The other roots count with multiplicity at most the degree \(5h^2\) of the reduced progression product, so \(d\le5h^2+o(d)\).
This proves \(h\to\infty\) and \(\log d=O(\log h)\), even for arbitrarily long tails.

Moreover
\[
                            \sum_{\xi\ {\rm tail}}\rho_\xi^{-1}
                                               \le2\sum_i b_i=O(h).   \tag{4}
\]
For each such class take a root attaining its minimum and assign the class to a \(b_i\) giving (3) at that root.
If \(b_i=2^e b_i'\) with \(b_i'\) odd, then \(q\mid b_i'\) and \(x_\alpha\ge2^{-e-1}\).
Otherwise the valuation of the difference from one is unchanged on taking the odd power of \(\alpha/\zeta_\xi\) and doubles at each of the next \(e\) squarings, staying below \(1/2\) at the end.
There are at most \(b_i'\) possible distinct residues assigned to this \(i\).
This gives (4).

<a id="weights"></a>
## Almost all roots match one end in a simple residue

Let \(H=\lceil\log^2(3h)\rceil\).
We will use
\[
      \sum_\alpha x_\alpha+
                 \sum_{\xi\ {\rm nontail}}m_\xi^2\ll d\log(3h).       \tag{5}
\]
Here is [the resultant argument of C1030 v3](Yin_C_G1030_v3.md#budget) in this setting.
The squarefree polynomial \(Q(X)Q(X^2)\) has degree \(3d\) and measure \(2\mu\).
A common root would be conjugate to its square and hence torsion by iteration.
The square of \(\operatorname{Res}(Q(X),Q(X^2))\) divides its discriminant, so the [Vandermonde estimate of Smy08, arXiv v2, Section 9, (33)](../audits/literature/Smy08/Yin_U003.md#smy08-discriminant-separation) bounds the resultant valuation by \(O(d\log(3d)+d\mu)\).
Use a finite Galois field containing all roots and their lifts.
By [The26b, Tag 09ED](../audits/literature/The26b/Yin_U001.md#the26b-u001) a decomposition group element \(\tau\) induces squaring on the residue field and preserves the valuation, even with ramification.
Then \(\tau\zeta_\xi=\zeta_\xi^2\), so the terms \(\alpha^2-\tau\alpha\) of the resultant product give at least \(\sum_\alpha x_\alpha\) in its valuation.
Separately, every pair of roots above \(\xi,\xi^2\) in nontail classes contributes at least \(1/2\) by (3), and there are \(m_\xi^2\) such ordered pairs since the multiplicities are preserved by squaring in the residue field.
This proves (5).

For a nontail class consider the positions in the progression with \(q\mid a_j\).
Assign them weights
\[
                  w_j=\min\{j-1,h-j,(q-1)/2\}.
\]
The sum of the \(m_\xi\) smallest weights is at most \(\sum_{\bar\alpha=\xi}x_\alpha\), with roots of \(Q\) in this sum.
Indeed [the truncation argument of C1030 v2](Yin_C_G1030_v2.md#truncation) uses just the one positive progression here.
For completeness, the blocks of radius \(w_j\) around matching positions are disjoint by spacing \(q\).
At \(\zeta_\xi\) each has product \(2^{w_j}T(1)\), by iterating \(T(a)T(1)T(b)=2T(ab)\) on symmetric pairs.
After \(X=\zeta_\xi+\pi Z\) with \(\nu(\pi)=t>0\), every entry of such a block has minimum coefficient valuation at least \(\min(t,w_j)\).
All other factors are integral.
The trace gives that lower bound summed over the blocks for the minimum coefficient valuation of the whole polynomial.
Minimum coefficient valuations add in products by reduction after division by least-valuation coefficients.
Thus its linear factorization gives a sum of \(\min(t,\nu(\alpha-\zeta_\xi))\) over all roots of \(P\) above the class.
The number of these roots equals the number of matching positions since all progression exponents are odd and the class is nontail.
Take \(t\) equal to the \(m_\xi\)-th smallest weight if positive and subtract at most \(t\) for each omitted root.
Each omitted weight contributed exactly \(t\).
This gives the assertion, which is immediate also if that last weight is zero.

By (5) at most \(o(d)\) roots have \(x_\alpha>H\).
There are at most \(O(h^{2/3})\) distinct residues of order at most \(h^{1/3}\).
By (5) and Cauchy–Schwarz they account for \(O(h^{1/3}\sqrt{d\log(3h)})=o(d)\) nontail roots.
For any remaining nontail class with some \(x_\alpha\le H\), the smallest weight is at most \(H\).
Indeed the argument just given at level \(t\) equal to the smallest weight forces every root above that class to have distance valuation at least that weight.
As \(q>h^{1/3}\), the class therefore matches one of the positions
\[
  n_{\sigma,k}=A h+c,\qquad
  (A,c)=(4,2k-1)\ \text{or}\ (6,1-2k),\qquad 1\le k\le H+1.          \tag{6}
\]
These are the two end lists of exponents with \(k\) counted from one.
At most one position can match within \(q/20\) of either end, counting from one.
At the same end use differences of the exponents and at opposite ends use
\[
                     3n_{+,k}-2n_{-,j}=6k+4j-5\in(0,q)
                                           \quad(1\le k,j\le q/20).
\]
The other matching positions thus have weights at least \(q/25\) eventually.
For \(m_\xi\ge2\) the assigned weights cost at least \(m_\xi q/50\).
By (5) the repeated classes among these account for only \(O(d\log(3h)/h^{1/3})=o(d)\) roots.
We may also discard \(k=1\) at both ends since each contributes at most \(6h\) simple residues.

Consequently there is a set \(\mathcal R\) of \(d-o(d)\) distinct simple nontail residues of order \(q>h^{1/3}\), each with an index \(2\le k\le H+1\) in (6) and weight \(k-1\).
In particular all roots of \(Q\) retain degree under every power of two.
If two distinct conjugates had equal powers at such an exponent, every conjugate would have a distinct partner differing from it by a root of unity of order a power of two, by transitivity.
Every residue would then be repeated since that root of unity reduces to one.

<a id="ranges"></a>
## The degree bound and a restriction on the distribution of weights

For powers of two \(r\le H\), let \(M_r\) count the members of \(\mathcal R\) with \(r\le k-1<2r\).
We record [the argument of C1030 v2, (10)](Yin_C_G1030_v2.md#scale) for just these classes.
The corresponding exponents \(n\) lie in two intervals of length at most \(4r\) by (6).
Each selected root for such \(n\) has \(\nu(1-\alpha^n)\ge r\), giving \(rM_r\le\sum_n\nu(R_n)\) with distinct \(n\) in the sum.
Take \(\mathcal A=\{0,\ldots,r-1\}\cup\bigcup_n\{n,\ldots,n+r-1\}\), of size \(j=O(r)\) with maximum at most \(7h\).
Each \(n\) appears at least \(r\) times among the positive differences in \(\mathcal A\).
For a root \(\alpha\) use the Vandermonde determinant with rows \((1,\alpha^a,\ldots,\alpha^{(j-1)a})\), \(a\in\mathcal A\).
Multiplying the absolute determinants over the roots gives \(\prod_{a<b,\ a,b\in\mathcal A}R_{b-a}\) since the unit powers cancel in absolute norm.
Every factor is a positive integer.
The row norm bound gives
\[
  r^2 M_r\log2\le (dj/2)\log j+(j-1)\mu\sum_{a\in\mathcal A}a ,
 \qquad M_r\ll d\log(2r)/r+h\mu.                                    \tag{7}
\]
For \(M_r=0\) the last estimate is automatic.

Choose a fixed large power of two \(r_0\) so the sum of the first terms of (7) for all powers \(r\ge r_0\), with their implied constant, is at most \(d/4\).
The smaller weights count at most \(12h(r_0+1)\) classes.
Since \(|\mathcal R|=d-o(d)\) and \(\mu\le1\) eventually, summing proves
\[
                           D\ll 1+\log\log(3h).                       \tag{8}
\]
In particular every fixed power of \(D\) is \(o(H)\) and the repeated class count above is \(o(h)\).
Also, any collection of \(O(\log D)\) dyadic ranges as in (7) contains only \(o(d)\) members of \(\mathcal R\).
The ranges starting below \(\sqrt D\) have together at most \(O(h\sqrt D)=o(d)\) entries by counting positions.
For the remaining ranges (7) gives in total
\(O(d\log(2D)/\sqrt D+h\mu\log D)=o(d)\), by summing the first term over all powers of two starting at or above \(\sqrt D\).

<a id="necessary"></a>
## Many distinct residues would have to be near the ends

Define
\[
             S=\sum_\xi \rho_\xi^{-1}.
\]
We have
\[
                         S\ge\frac{h\log2}{240\mu\log6} .             \tag{9}
\]
We justify using the [Hankel argument of C1030 v3](Yin_C_G1030_v3.md#hankel) with only the power degrees at four and eight.
For \(A_j(X)=\prod_{Q(\alpha)=0}(1-\alpha^j X)\), those powers give two simple orbits with distinct maximum moduli since \(\mu>0\).
Thus the [normalized germ](Yin_C_G1030_v3.md#radical) \(f=\sqrt{A_8/A_4}\) is nonrational.
It is integral by \(A_8\equiv A_4\bmod8\) and the constant terms one.
Indeed \(A_{2j}=B^2-XC^2\) if \(A_j(T)=B(T^2)+TC(T^2)\).
This operation fixes the polynomial modulo two and takes a congruence modulo \(2^l\) for \(l\ge1\) to one modulo \(2^{l+1}\) by differences of squares.
For \(A_8/A_4=1+4Z\), recursion in \(Y+Y^2=Z\) at zero gives \(f=1+2Y\).

The [local block argument](Yin_C_G1030_v3.md#blocks) depends only on this congruence, the distances to the odd order lifts and the multiplicities of \(\bar Q\).
The powered reductions have identical blocks indexed by \(\eta=\xi^4\) or \(\xi^8\), since squaring permutes the classes with multiplicity.
At each such \(\eta\) use the parameter \(X/(1-\zeta_\eta X)\).
With \(\delta_\eta=\min(\rho_{\eta^{1/4}},\rho_{\eta^{1/8}})\) the argument gives coefficient valuation at degree \(j\) at least \(j\delta_\eta/3\) for the corresponding normalized square root.
Thus at accuracy \(2^t\) the sum of denominator degrees, also bounding numerator degree, is at most \(3t\sum_\eta\delta_\eta^{-1}\le6tS\).
No simplicity of \(\bar Q\) is used.
The comparison of the invariant factors for the shifted determinants \(\Delta_n=\det([X^{i+j+1}]f)_{0\le i,j<n}\) in v3 (10) gives
\[
          \liminf_n n^{-2}\nu(\Delta_n)\ge 1/(12S).
\]
There are arbitrarily large nonzero indices by the recurrence argument there.
The [complex bound of v3](Yin_C_G1030_v3.md#complex) uses the [common disk calculation of C855 v2](Yin_C_G0855_v2.md#argument) on the actual fourth and eighth powers.
At [its recorded source scope](Yin_C_G0855_v2.md#sources-and-proof-interfaces) it gives
\[
        \limsup_n n^{-2}\log|\Delta_n|
                  \le20\sum_{Q(\alpha)=0}\log^2\max(1,|\alpha|)
                  \le20\mu(\log6)/h .
\]
Comparison along the nonzero integer determinants proves (9).
These uses of v3 are of its explicit arguments at the scope of [the adopted decision](Yin_C_G1030_v3.md#decision-constant-tail-and-reciprocal-valuations), including its direct verification of the older rank input.

Take \(\mathcal M\) to be all distinct nontail residues with \(q>h^{1/3}\), \(m_\xi=1\) and \(q\mid n_{\sigma,k}\) for some \(2\le k\le D+1\).
Write \(M=|\mathcal M|\).
The index in this range is unique by separation.
We claim
\[
                        S\le O(h)+2M,\qquad M/h\longrightarrow\infty. \tag{10}
\]
Indeed classes with \(\rho_\xi>D\) contribute at most \(d/D\le h\).
The tail classes satisfy (4).
All remaining terms are at most two, and small orders cost \(O(h^{2/3})\).
A nontail class of larger order with \(\rho_\xi\le D\) must have a matching position of weight at most \(D\) by the smallest weight argument.
The first positions at either end cost \(O(h)\), and repeated classes cost \(o(h)\) by (5) and (8) as above.
The remaining classes belong to \(\mathcal M\), proving the first assertion and then the second by (9).

<a id="separation"></a>
## A linear functional for exceptional orders

Let \(L=D^{20}\).
We claim that any nonzero integer polynomial with exponents in
\[
               \mathcal E_L=\{i+hj+\mathbf b\cdot v:
                              0\le i,j,v_1,\ldots,v_l\le L\}           \tag{11}
\]
is nonzero at every root of \(Q\), for all sufficiently late members of the sequence.
Indices in such exponent sets are always integers.
Divide its coefficients by their common power of two for this test alone, and denote the nonzero reduction by \(F\).
Vanishing at a root would imply divisibility by the monic \(Q\) before reduction, so \(F\) would vanish on all of \(\mathcal R\).

Use \(T_0=H^4\).
Consider \(n=Ah+c\) from (6) at \(2\le k\le H+1\).
Call it exceptional if \(n\mid r(e-e')\) for some two distinct occupied integer exponents of \(F\) and \(1\le r\le6T_0^l\).
In this case there is a vector \(z=(i,j,v)\in\mathbb Z^{l+2}\), \(\|z\|_\infty\le L\), with
\[
       z\cdot(1,h,\mathbf b)=\lambda(Ah+c)\ne0,\qquad
       |\lambda|=O(L),\qquad \operatorname{den}(\lambda)\le6T_0^l .    \tag{12}
\]
Here \(\operatorname{den}\) means the positive denominator in lowest terms.
Choose one such relation per exceptional \(n\).
There is a single rational linear functional \(\theta\) on these vectors taking each chosen \(z\) to \(A\lambda\).

To see this take a maximal independent sublist and prescribe \(\theta\) on it, extending arbitrarily over \(\mathbb Q\).
Any remaining vector has a relation to that sublist with nonzero coefficient at that vector and integer coefficients \(O(L^{l+2})\), by solving on a nonsingular minor and clearing its determinant.
On every chosen vector
\[
          \left|z\cdot(1/h,1,\mathbf b/h)-A\lambda\right|=O(LH/h).
\]
Thus the same linear combination of the \(A\lambda\)'s is \(O(L^{l+3}H/h)\) with denominator at most \((6T_0^l)^{l+3}\).
By (8) and the fact that every fixed power of \(H\) is \(o(h)\), this combination must be zero.
This also deals with different indices represented by the same vector.
The functional therefore has the stated values.
In particular
\[
                     c=A\frac{z\cdot(1,h,\mathbf b)-h\theta(z)}
                                  {\theta(z)} .                       \tag{13}
\]

For any real linear functional \(\psi\) on \(\mathbb R^a\), its nonzero absolute values on integer vectors of maximum norm at most \(L\) occupy at most \(a\) positive intervals of ratio at most
\(B=2(a+1)(aL)^a\).
Indeed start with the largest value and cover down to that value divided by \(B\), then repeat with the largest uncovered value.
The selected values have successive ratios greater than \(B\).
Their vectors are independent, since a minimal dependent set would have a nontrivial integer relation with coefficients bounded by \((aL)^a\) by minors.
The largest selected term in that relation would exceed the sum of all the others after applying \(\psi\).
Thus the procedure stops after at most \(a\) choices.

Apply this to both linear forms in (13) with \(a=l+2\).
Neither vanishes on the selected vectors.
It follows that \(|c|=2k-1\) belongs to a bounded number of intervals of ratio at most \(B^2\), allowing both choices of \(A\).
Since \(k\ge2\), the weights \(k-1\) of all exceptional \(n\) fit into \(O(\log L)=O(\log D)\) dyadic ranges.
By (7)–(8) they account for \(o(d)\) members of \(\mathcal R\).

<a id="ordinary"></a>
## Nonvanishing on the other orders

For a nonexceptional \(n\), pigeonhole the \(T_0^l+1\) nonnegative integer multiples starting at zero of \(A\mathbf b/n\) modulo one in cubes of side \(1/T_0\).
A difference gives \(1\le t\le T_0^l\) with
\[
           r=At,\qquad rb_i\equiv v_i'\pmod n,\quad |v_i'|\le n/T_0,
                 \qquad rh\equiv-tc\pmod n .
\]
When \(l=0\) take \(t=1\).
Write \(\Omega_n\) for the group of \(n\)-th roots of unity in the residue field, of size \(n\) since \(n\) is odd.
Choose just one representation in (11) for each occupied exponent.
On \(\Omega_n\), for each \(\gamma\in\Omega_n\) we can express \(F(\gamma Z^r)\) with exponents
\[
                           ri-tcj+v'\cdot v .
\]
The coefficients are multiplied by nonzero powers of \(\gamma\), and these exponents are distinct since any equality would imply \(n\mid r(e-e')\).
Their range has length \(O(L(T_0^l H+h/T_0))\), bounding the number of zeros by a monomial shift.
If \(g=\gcd(r,n)\), the image of the power map has index \(g\) and each fiber over its image has size \(g\).
Taking \(\gamma\) through one representative of every coset therefore gives the same bound for the number of zeros of \(F\) in \(\Omega_n\), by counting the \(g\) preimages in the corresponding parametrization.

Summing over \(O(H)\) orders gives \(O(L(T_0^l H^2+hH/T_0))=o(h)\) zeros, by (8).
Together with the exceptional contribution \(o(d)\), this is incompatible with vanishing at every member of \(\mathcal R\).
This proves nonvanishing for (11).

<a id="local"></a>
## The central argument to high precision

Set \(s=D^3\) and take one of the \(O(D)\) positions in (6) used in \(\mathcal M\).
Denote its index by \(j\) and its exponent by \(n=Ah+c\), where \(|c|\le2D+1\).
All roots \(\alpha\) of \(Q\) selected at this position have \(x_\alpha\ge k-1\ge1\).
Indeed the selected weight is \(k-1\) and the class is simple.
Thus \(V=\alpha^n\) satisfies \(V\equiv1\bmod2\), using \(\nu\) at the given place in a common finite extension.
We use two possible formulas at precision \(s\).
If \(x_\alpha\ge s\), the formula is just \(V\equiv1\bmod2^s\).

Otherwise put \(t_i=\epsilon_i\alpha^{a_i}\) and write
\[
       L_0=T(t_{j-s})\cdots T(t_{j-1}),\qquad
       R_0=T(t_{j+1})\cdots T(t_{j+s}),
\]
reading cyclically since \(2s+1<h\) eventually by (8).
The central argument is \(V\).
All \(2s\) neighbors have reduction different from one.
Indeed any other matching progression position is more than \(q/20\) from both ends, \(q>h^{1/3}\), and no tail position matches.
This also covers a short or empty tail when the neighborhood crosses to the other end.

By cyclic permutation write the vanishing trace as \(\operatorname{tr}(T(V)R_0 C_0 L_0)=0\).
Around every other matching position use a symmetric block of radius \(s\).
All such blocks lie in the progression inside \(C_0\), since \(q/20>4(s+D+1)\) eventually and the removed neighborhood meets the progression only within \(s+D+1\) places of an end.
They are disjoint by spacing \(q\).
The following division is made only when \(x_\alpha<s\).
With \(\Delta=\alpha/\zeta_\xi-1\) evaluate each such block at \(X=\zeta_\xi(1+Z)\).
At \(Z=0\) the matrix is \(2^sT(1)\).
After putting \(Z=\Delta\) and dividing by \(\Delta\), the block has integral entries and reduces to the linear coefficient in \(Z\), since \(0<\nu(\Delta)<s\).
This reduction has equal rows with nonzero row sum.
Indeed in characteristic two each matrix has equal rows and row sums multiply.
The unique matching position has constant row sum zero and linear row sum coefficient one by the odd exponent.
The other row sums have nonzero constant coefficient, giving the assertion by multiplication.

Let \(C_1\) denote the resulting complement.
We have removed only nonzero scalar factors, so with \(B=R_0 C_1 L_0\),
\[
                   \operatorname{tr}(T(V)B)=0,\qquad B_{11}
                              \ \text{is a unit}.
\]
The unit assertion holds because in reduction the product of equal-row matrices has row vector equal to the last row vector multiplied by all preceding row sums.
Those sums are nonzero and the last matrix has first entry one.

Take \(w\) the second component divided by the first of \(R_0(1,1)^{\mathsf T}\), and \(r\) the second divided by the first in the row \((1,0)L_0\).
Both first components are units by the row sum calculation.
The determinant of each neighbor product has valuation \(s\), since \(\det T(t)=-2t\).
Comparing the indicated column with each column of \(B\) by their two by two determinant gives the second row congruent to \(w\) times the first modulo \(2^s\).
Indeed both columns arise from \(R_0\) applied to integral columns.
On the other side the same determinant argument with rows uses \(L_0\).
Thus
\[
        B\equiv B_{11}\begin{pmatrix}1&r\\ w&wr\end{pmatrix}\pmod{2^s},
            \qquad 1+r+Vw(1-r)\equiv0\pmod{2^s}.
\]
Put \(u=(1-r)/(1+r)\).
Both \(u,w\) are obtained starting at one by applying the transformations
\[
                    z\longmapsto\frac{1-tz}{1+tz}
                                    =1-2+\frac{2}{1+tz}              \tag{14}
\]
with arguments in the respective neighborhoods, beginning at the farthest position and ending at the nearest.
For rows this follows since right multiplication changes the ordinary ratio \(r'\) to \(t(1-r')/(1+r')\).
After the change of ratio \((1-r')/(1+r')\) it gives (14), with initial ordinary ratio zero.
The column calculation is direct.
At every step \(1+\bar t\ne0\), so the output is one modulo two and all transformation denominators are units.
In particular \(1+r\) is a unit.
We have proved the second formula
\[
                            V\equiv-1/(u w)\pmod{2^s}.                \tag{15}
\]

<a id="digits"></a>
## Clearing denominators one coefficient at a time

All expressions in this section are made separately for each chosen position and each of the two formulas.
Use the actual neighboring monomials \(\epsilon_i X^{a_i}\) in one variable.
Replace (14) by \(z\mapsto 1-Y+Y/(1+tz)\) with formal parameter \(Y\), keeping the signs in the monomials.
For the second formula let \(W=(1-Y)/(u(Y)w(Y))\) use the resulting compositions, and for the first formula put \(W=1\).
Here \(W(0)=1\) as a series in \(Y\).
We never substitute the unknown \(V\) in the neighboring monomials.
The congruence will be used to replace large powers of \(X^n\) one digit at a time.

Let \(\Lambda(X)\) be the product of \(1+X^{a_i}\) over the progression neighbors in the two products \(L_0,R_0\), times \(\prod_{j=1}^l(1-X^{2b_j})\).
It takes unit values at all selected roots for this position.
All factors \(1+t\) for the neighboring arguments divide \(\Lambda\) in \(\mathbb Z[X]\).
A repeated tail argument needs only one such divisor.
For integers \(v\ge0,\ i\ge0\), put
\[
             P_{i,v}=\Lambda^{2i}[Y^i]W^v,\qquad P_{0,v}=1 .
\]
Then \(P_{i,v}\in\mathbb Z[X]\).
Every occupied exponent at \(i\ge1\) has a representation
\[
        a+h b+\mathbf b\cdot z,\qquad
           |a|\ll s^2 i,\qquad |b|\ll s i,\qquad
                                      \|z\|_\infty\ll i .             \tag{16}
\]
The bounds are independent of \(v\).

Here are the coefficient details.
Each progression neighbor is at most \(s+D+1\) positions from one end, so its exponent is \(4h+O(s)\) or \(6h+O(s)\), including when a short tail is crossed.
There are at most \(2s\) such neighbors.
Every term of \(\Lambda\), of \(\Lambda/(1+t)\) and of \(t\Lambda/(1+t)\) therefore has the bounds in (16) with \(i=1\).
Indeed the last two expressions use the subset products for the remaining factors and possibly the indicated monomial.
For the tail denominator factor use \(1-X^{2b_j}=(1-X^{b_j})(1+X^{b_j})\).
They are polynomials with nonnegative actual exponents.

Say a rational coefficient has bound \(j\) if multiplying by \(\Lambda^j\) gives an integer polynomial with the three bounds in (16) at \(i=j\), using fixed sufficiently large constants in those bounds.
These bounds add under multiplication and take their maximum under addition by padding with \(\Lambda\).
For a formal series with constant term one, require bound \(2i-1\) at each positive order \(i\).
This property is preserved by products and inversion by the geometric series, since a product of \(k\) positive-order terms with total order \(i\) has bound \(2i-k\).
For the step with argument \(t\) use
\[
              \frac1{1+tz}=\frac1{1+t}\sum_{k\ge0}
                                  \left(-\frac{t}{1+t}\right)^k(z-1)^k.
\]
At order \(i-1\), the \(k\) positive-order factors have total bound \(2(i-1)-k\), and the other factors use \(k+1\) additional powers of \(\Lambda\).
The external \(Y\) in the step gives the required bound \(2i-1\) at order \(i\), including \(i=1\).
This proves (16) by induction and padding by one further \(\Lambda\).

All inversions used have unit constant term after evaluation of the coefficients at a selected root for this position.
Reduction modulo \(2^s\) at \(Y=2\) uses only terms of order below \(s\), since all coefficients are locally integral.
Thus the applicable formula at such a root gives
\[
           \alpha^{nv}\equiv\sum_{i=0}^{s-1}
                   \frac{2^i P_{i,v}(\alpha)}{\Lambda(\alpha)^{2i}}
                                                 \pmod{2^s}
                                 \quad(v\ge0).                         \tag{17}
\]
Each root uses at least one of the two formulas, and we will impose conditions for both.

<a id="support"></a>
## Counting actual exponents modulo one endpoint exponent

Put \(I=s^4\) and take the set
\[
             \mathcal E=\{a+hb+\mathbf b\cdot z:
                        0\le a\le I,\quad 0\le b,z_1,\ldots,z_l\le s\},
                   \qquad J=|\mathcal E| .                            \tag{18}
\]
We take one independent coefficient per distinct integer exponent.
Consider a set of integers all congruent modulo \(n\) to numbers with representations
\[
            a+hb+\mathbf b\cdot z,\qquad
                  |a|\ll I,\quad |b|\ll s^2,\quad \|z\|_\infty\ll s . \tag{19}
\]
For fixed constants in these bounds the number of its distinct residues modulo \(n\) is \(O(J/s)\).
Indeed write \(b=At+r\) with \(0\le r<A\).
As \(n=Ah+c\), replacing \(hb\) by \(hr-ct\) changes no residue and adds \(O(Ds^2)=O(I)\) to the bound on \(|a|\).
Choose one resulting representative for each distinct residue and add \(0,n,\ldots,sn\) to each representative in turn.
All the resulting integers are distinct since the residues were distinct and \(n>0\).
Each has a representation with \(|a|\ll I,\ |b|\ll s,\ \|z\|_\infty\ll s\), since \(|c|s=O(Ds)\).
The integer box in these coefficients is covered by a bounded number of translates of the coefficient box of (18), by splitting each interval separately.
Taking images under the linear form preserves this covering, so the resulting integers number \(O(J)\).
Dividing by \(s+1\) proves the bound, irrespective of how many original representations gave the same exponent.

<a id="carry"></a>
## Successive divisibility conditions in the original coefficient space

Start with \(F_0\in\mathbb Z[X]\) supported on (18).
For each position \(n\) and each of its formulas consider the following procedure separately.
For \(i\ge0\) define the additive operator on polynomials by
\[
              \mathcal T_i(X^e)=X^{e\bmod n}\,P_{i,\lfloor e/n\rfloor}(X)
                                          \quad(e\ge0)
\]
with least nonnegative remainder.
In particular \(\mathcal T_0\) reduces exponents modulo \(n\).
The operators return polynomials with nonnegative actual exponents.
By (17), at every selected root for which this formula applies, any integral polynomial \(F\) satisfies
\[
        F(\alpha)\equiv\sum_{i=0}^{s-1}
                \frac{2^i (\mathcal T_i F)(\alpha)}{\Lambda(\alpha)^{2i}}
                                             \pmod{2^s}.              \tag{20}
\]

At step \(t=0,\ldots,s-1\) require all coefficients of \(R_t=\mathcal T_0 F_t\) to be even.
If \(t<s-1\), set
\[
        F_{t+1}=\Lambda^2(R_t/2)+\sum_{i=1}^{t+1} \mathcal T_i F_{t+1-i}.        \tag{21}
\]
These are integer polynomials and the maps from \(F_0\) are additive on the subgroup surviving all preceding restrictions.
Division by two is performed only on that subgroup.

To verify the output write \(\lambda=\Lambda(\alpha)\), a unit.
Multiply (20) for \(F_t\) by \(2^t/\lambda^{2t}\) and sum over \(0\le t<s\).
Terms of index \(t+i\ge s\) vanish modulo \(2^s\).
At total index \(j\ge1\), the sum on the right before its factor \(2^j/\lambda^{2j}\) is
\[
        R_j(\alpha)+\sum_{i=1}^{j}(\mathcal T_i F_{j-i})(\alpha)
                  =R_j(\alpha)+F_j(\alpha)-\lambda^2 R_{j-1}(\alpha)/2 .
\]
The terms \(F_j\) cancel with the left for \(j\ge1\).
The remaining terms telescope from \(R_0(\alpha)\), giving
\[
                 F_0(\alpha)\equiv
            2^{s-1}R_{s-1}(\alpha)/\lambda^{2s-2}\equiv0\pmod{2^s}.    \tag{22}
\]

For each \(0\le t<s\) the support of \(F_t\) modulo \(n\) has representations as in (19).
In detail the three bounds at time \(t\) may be taken to be
\[
                  I+C s^2 t,\qquad s+C s t,\qquad s+C t
\]
for a sufficiently large fixed \(C\).
At each application of \(\mathcal T_i\) the exponent reduction itself preserves residues and (16) adds at most \(Cs^2 i,Cs i,Ci\), respectively.
The first term of (21) has the cost of one step by the bound on \(\Lambda^2\).
This proves the assertion by induction.
The count following (19) bounds the number of possible positions of \(R_t\) by \(O(J/s)\), using the whole box of allowed representatives independently of \(F_0\).
Thus the parity conditions at each step have index at most \(2^{O(J/s)}\) in the preceding subgroup, by mapping to that many binary coordinates.
There are \(s\) steps in each system.
Intersect the resulting subgroups for both formulas at all \(O(D)\) positions.
The index of the intersection in \(\mathbb Z^J\) is at most \(2^{O(DJ)}\) by the map to the product of the quotient groups.

<a id="conclusion"></a>
## One norm and the gap

As in [the coefficient box argument of C904 v47](Yin_C_G0904_v47.md#auxiliary), two distinct vectors with entries in \(\{0,\ldots,\lceil 2^{C D}\rceil\}\) lie in the same coset for a sufficiently large fixed \(C\).
Their difference gives an integer polynomial \(F_0\ne0\) since the \(J\) positions in (18) are distinct.
The product bound \(J\le(I+1)(s+1)^{l+1}\) and \(I=o(h)\) give
\[
             \log\|F_0\|_1\ll D,\qquad
             \deg F_0\le I+(1+3l)hs\ll hs .
\]
Here the norm is the sum of absolute coefficients.
All positions belong to (11) since \(I=D^{12}\).
Hence \(F_0\) is nonzero at every root of \(Q\).
Keep the original coefficients for the local estimates.
There are \(M\) distinct roots in (10), and (22) applies at every one, since we included both choices of formula for each position.
The absolute norm of \(F_0\) evaluated at one root of \(Q\) is a positive integer.
Its dyadic valuation is at least \(sM\), since the remaining evaluations are integral.
At infinity use \(|F_0(\alpha)|\le\|F_0\|_1\max(1,|\alpha|)^{\deg F_0}\) at every root.
This yields
\[
          sM\log2\le\log\left|\prod_{Q(\alpha)=0}F_0(\alpha)\right|
                  \le d\log\|F_0\|_1+\mu\deg F_0 ,
                 \qquad M\ll dD/s+h\mu=o(h).
\]
Here \(s=D^3,\ d\le hD,\ D\to\infty\) and \(\mu\to0\).
This contradicts (10) and proves (1).

The argument uses the bounded number of distinct tail exponents in the residue estimates, the dimension of the linear forms and the covering of the enlarged coefficient box.
It gives no reduction from arbitrary shrinking records to factors of these signed products.

## Assessment history

### Decision all-factors-with-boundedly-many-delays

| Field | Value |
| --- | --- |
| date | 2027-01-01T16:54 |
| status | proved |
| reason | I accept (1) after R3380 and R3381. The tail contribution is controlled by one resultant for each distinct delay, before any bound on the length of the word. Simple reductions give exactly the power degrees needed for the fourth and eighth powers without requiring a real root. One rational linear functional controls the exceptional orders in the nonvanishing proof. Counting the actual integer positions modulo each designated exponent allows all collisions in the parameter box. Successive binary restrictions have the stated index in the original coefficient space, and one nonzero norm pays for every selected class. The constant can depend on the bound for the number of different tail exponents. The unrestricted problem remains open. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C1030 v5](#statement) | A positive uniform bound on the measure of every noncyclotomic irreducible factor with the specified initial progression and a tail of any length using at most a fixed number of distinct delays. |
| argument | [Annulus](#degree) | Lower degree requirement for a shrinking factor. |
| argument | [Tail orders](#tail) | Counting roots independently of word length. |
| argument | [Matched positions](#weights) | Multiplicity and power degrees. |
| argument | [Weight ranges](#ranges) | Distribution and degree bound. |
| argument | [Required count](#necessary) | Use of shifted determinants and valuation minima. |
| argument | [Exceptional orders](#separation) | Consistent linear functional on the differences. |
| argument | [Other orders](#ordinary) | Simultaneous approximation and nonvanishing. |
| argument | [Local formula](#local) | Normalization even when a short tail is crossed. |
| argument | [Binary precision](#digits) | Termwise control of denominator powers. |
| argument | [Actual positions](#support) | Residue count by translates of the original box. |
| argument | [Successive conditions](#carry) | Parity restrictions and telescoping identity. |
| argument | [Norm comparison](#conclusion) | One norm for the full selected list. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#mahler-measure) | Circle normalization. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#root-formula-scope) | Total measure with leading coefficient. |
| dependency | [Hay59](../audits/literature/Hay59/Yin_U001.md#hay59-u001) | Jensen formula including circle zeros. |
| dependency | [C1030 v2](Yin_C_G1030_v2.md#roots) | Radial and real estimates. |
| dependency | [C855 v2](Yin_C_G0855_v2.md#statement) | Degree and radial lower bound. |
| dependency | [C855 v2](Yin_C_G0855_v2.md#raw-p-two-norm-descent) | Scope of the square norm comparison. |
| dependency | [C1030 v2](Yin_C_G1030_v2.md#alphabet) | Bounded delay set. |
| dependency | [C147 v6](Yin_C_G0147_v6.md#harmonic) | Harmonic resultant inequality. |
| dependency | [C1030 v3](Yin_C_G1030_v3.md#budget) | Dyadic budget. |
| dependency | [../audits/literature/Smy08/Yin_U003.md](../audits/literature/Smy08/Yin_U003.md#smy08-discriminant-separation) | Discriminant and separation estimates. |
| dependency | [The26b](../audits/literature/The26b/Yin_U001.md#the26b-u001) | Lifting residue Frobenius. |
| dependency | [C1030 v2](Yin_C_G1030_v2.md#truncation) | Repeated reductions. |
| dependency | [C1030 v2](Yin_C_G1030_v2.md#scale) | Count in one range of weights. |
| dependency | [C855 v2](Yin_C_G0855_v2.md#argument) | Slit and shifted determinant estimates. |
| dependency | [C855 v2](Yin_C_G0855_v2.md#sources-and-proof-interfaces) | Capacity and analytic evidence. |
| dependency | [C904 v47](Yin_C_G0904_v47.md#auxiliary) | Coefficient box principle. |
| dependency | [C1030 v3](Yin_C_G1030_v3.md#hankel) | Rank and valuation comparison. |
| dependency | [C1030 v3](Yin_C_G1030_v3.md#radical) | Integral germ and power degree inputs. |
| dependency | [C1030 v3](Yin_C_G1030_v3.md#blocks) | Local denominator estimates. |
| dependency | [C1030 v3](Yin_C_G1030_v3.md#complex) | Slit estimate for the same determinants. |
| support | [C1030 v4](Yin_C_G1030_v4.md#norm) | Common norm for a constant delay. |
| support | [C1030 v4](Yin_C_G1030_v4.md#nonvanishing) | Earlier compression argument. |
| support | [R1255](../audits/reviews/Yin_R_G1255_v1.md#finding) | Full list of embeddings. |
| support | [C1030 v3](Yin_C_G1030_v3.md#decision-constant-tail-and-reciprocal-valuations) | Historical scope of the determinant argument. |
| review | [R3380](../audits/reviews/Yin_R_G3380_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |
| review | [R3381](../audits/reviews/Yin_R_G3381_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |

## Current assessment

[Selected decision](#decision-all-factors-with-boundedly-many-delays)
