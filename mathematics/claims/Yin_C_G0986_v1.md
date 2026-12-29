---
author: Yin
---

# How many short integer sequences can satisfy the full recurrence?

On 29 December 2026 UTC I investigated [this count](../strategies/Yin_S_G0062.md#count) in draft D217 for Sheng Yin as a strategy delegate under [the individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) of [Lehmer's problem](../tasks/Yin_T_G0002_v1.md#contract).
The proposed test counts integer solutions of the original recurrence over many times its degree.
The polynomial discriminant sets the allowed mean square.
Failure of the gap would supply exponentially many short solutions on shrinking records.
On one family of Salem polynomials the full count is subexponential even though several weaker tests allow large populations.
The general upper estimate remains open.

<a id="count"></a>
## A count that would suffice

Let \(P(z)=\sum_{j=0}^d p_j z^j\) be monic, irreducible and reciprocal in \(\mathbb Z[z]\), of degree \(d\ge2\) with \(p_0=1\).
Write
\[
 \mu=m(P)>0,\qquad \delta=|\operatorname{disc}P|^{1/d},\qquad
 E(u)=\sum_{i=0}^{N-1}u_i^2
\]
using the total logarithmic Mahler measure, natural logarithms and the discriminant of the polynomial.
For \(N\ge d\) and \(R>0\) let \(A_P(N,R)\) count the vectors \(u\in\mathbb Z^N\) with
\[
 \sum_{j=0}^d p_j u_{i+j}=0\quad(0\le i<N-d),\qquad
 E(u)\le R^2 dN/\delta .                                                   \tag{1}
\]
Every such vector extends uniquely in both directions as an integral solution since the two end coefficients are one.
One has
\[
                         A_P(N,R)\ge R^d e^{-(N-1)\mu}.                   \tag{2}
\]

In fact, let \(v_i\) be the column of \(z^i\bmod P\) in the ascending power basis and put \(V=[v_0\ \cdots\ v_{N-1}]\).
The first \(d\) columns are the identity and the columns obey the recurrence, so the full lattice of integer solutions is \(V^\top\mathbb Z^d\).
Its covolume in its span satisfies
\[
 \operatorname{vol}(V^\top\mathbb Z^d)
 =\sqrt{\det(VV^\top)}
 \le (N/\delta)^{d/2} e^{(N-1)\mu} .
\]
This is the [finite Gram estimate](Yin_C_G0209_v1.md#gram-lower-certificate), including all roots in the evaluation matrix.
By expansion of the Gram determinant, the squared covolume is the sum of the squares of all maximal minors of \(V\).
Take a cube of side \(R\sqrt{N/\delta}\) in orthonormal coordinates in the span.
By [the fundamental cell argument](Yin_C_G0917_v156.md#fiber) of [Blichfeldt and Minkowski](../audits/literature/Fuk19/readme.md#edition), averaging its translate count over one fundamental cell gives its volume divided by the covolume.
Subtract a single point from all the lattice points of a translate attaining at least this mean.
The distinct differences have squared norms at most \(R^2dN/\delta\), proving (2).

If the gap fails, [the strict record reduction](Yin_C_G0933_v35.md#records) supplies such \(P\) of degrees tending to infinity with \(\mu\to0\), preserving degree under every positive power.
Here a strict record attains the least positive logarithmic measure through degree \(d\) and improves strictly on the minimum through degree \(d-1\).
For \(N=d\min(\lfloor1/\mu\rfloor,\lfloor\sqrt d\rfloor)\) we have \(N/d\to\infty\) and \(A_P(N,8)\ge(8/e)^d\).
A sufficient upper bound for the unrestricted gap would be
\[
 \log A_P(N,8)=o(d)\qquad
 \text{on strict records as }d\to\infty,\quad N/d\to\infty,\quad N\le d^{3/2}.  \tag{3}
\]
It would also suffice to bound the count by \(2^d\) on some subsequence at the indicated choice of \(N\) for every sequence of shrinking records.
The volume calculation gives no such upper bound.

<a id="matches"></a>
## Exact equalities on the original powers

For any two solutions \(u,w\) in (1), at any feasible offset \(a\), the number of different pairs \((u_i,w_{i+a})\) is
\[
                         O(1+R\sqrt{dN/\delta}).
\]
Indeed the total squared length of one representative of each distinct pair is at most \(2R^2dN/\delta\).
Among \(K\) distinct points of \(\mathbb Z^2\), at least half have squared length at least \(K/100\) for large \(K\), by counting in the enclosing square.
For \(R\) fixed and \(N/d\to\infty\) the displayed bound is \(o(N)\) since \(\delta\ge1\).
In particular, take \(u=w\ne0\) and \(a=1\).
Pair off equal consecutive two-entry words, leaving \(o(N)\) starting indices unmatched.

For a root \(\alpha\) of \(P\) define the nonzero rational linear functional \(L\) on \(\mathbb Q(\alpha)\) by its values \(u_i\) on the first \(d\) powers.
The recurrence gives \(u_i=L(\alpha^i)\) throughout.
Each matched pair of starts \(i,j\) has \(\alpha^i-\alpha^j\) in the intersection of the kernels of \(L\) and \(x\mapsto L(\alpha x)\).
These two functionals are independent, since otherwise \(L\) would vanish on the image of multiplication by \(\alpha-c\) for some \(c\in\mathbb Q\), which is the entire field.
The matching may depend on the solution.
The [permuted blocks](Yin_C_G0933_v191.md#matching) compare two full blocks modulo one at prescribed starts.
Here the equalities hold in \(\mathbb Z\) and come from the size of the entries, without a prescribed matching between blocks.
The count in (3) concerns all the solutions together.

<a id="denominator"></a>
## The rational orbit fails already at twice the degree

The [single rational orbit](Yin_C_G0984_v5.md#statement) satisfies the real lower bounds on cyclotomic norms of all monomials.
Its monic irreducible rational polynomial has least denominator \(p^J\) with \(J=\lceil d^9\rceil\).
Even without dividing the energy budget by a discriminant, for any fixed \(C>0\) and large \(d\) it has no nonzero integral solution of length \(N\ge2d\) and energy at most \(C dN\).

Indeed some complete block of length \(2d\) has energy at most \(4Cd^2\), by dividing into \(\lfloor N/(2d)\rfloor\) disjoint blocks and discarding the remainder.
It is nonzero because any \(d\) consecutive zeros determine the zero solution over \(\mathbb Q\).
Use the \(d\) rows of length \(d+1\) starting at the first \(d\) positions in this block.
Their first \(d\) columns form a nonsingular matrix.
As above, the block consists of values of a nonzero rational functional \(L\) on powers of a root \(\alpha\).
A nonzero relation among the rows would give a nonzero \(b\in\mathbb Q[z]\) of degree below \(d\) with \(L(b(\alpha)x)=0\) on a basis, impossible since \(b(\alpha)\ne0\).
The signed maximal minors therefore form a nonzero integral normal vector, an integer multiple of the primitive coefficient vector whose last entry is \(p^J\).
The minor deleting this last column has absolute value at least \(p^J\) and at most \((2\sqrt C\,d)^d\) by the row norms, a contradiction.
This tests that particular denominator scale.
For the [rational trace representation](Yin_C_G0985_v5.md#test), it is the integrality of the output polynomial that supplies the lattice in (2) after passing to a record.
Large denominators of the individual parameters do not imply a large denominator of the output.

<a id="salem"></a>
## A family on which the full count is subexponential

Take \(n\to\infty\) with \(n\equiv9\bmod120\) and let
\[
 f=z^3-z-1,\qquad h=1-z^2-z^3,\qquad P=z^n f+h,\qquad d=n+3.
\]
The [Salem factorization](Yin_C_G0248_v1.md#excess-three-family) and [cyclotomic table](Yin_C_G0248_v1.md#family-cyclotomic-factors) give irreducibility on this progression.
Indeed \(n\) is odd, \(n\equiv1\bmod8\) and \(n\equiv9\bmod30\), excluding all five cyclotomic cases.
Its exterior root \(\tau\) tends to the real root \(\theta>1\) of \(f\), and every positive power retains degree \(d\).
In particular \(\mu\to\log\theta>0\).

Here \(\delta\asymp d\).
For the upper bound use the finite Gram estimate at \(N=d\), giving \(\delta\le d e^{2\mu}\).
On the circle the term \(nz^{n-1}f(z)\) in \(P'(z)\) has modulus at least \(cn\) for fixed \(c>0\), since \(f\) has no circle root.
The other two terms are bounded there.
At \(\tau^{-1}\) the derivative tends to \(h'(\theta^{-1})\ne0\), and reciprocity gives \(P'(\tau)=-\tau^{d-2}P'(\tau^{-1})\).
Taking the absolute product of the derivatives at all roots and then the \(d\)-th root proves the lower bound.

For every fixed \(A>0\) the number of integral solutions of this recurrence with \(E(u)\le AN\) is \(\exp(o(n))\) whenever \(N/n\to\infty\).
This includes (1) for every fixed \(R\) on this family.

<a id="shortening"></a>
### Choosing a common interval and fixing the boundary entries

Set \(\ell=\min(\lfloor N/n\rfloor,\lfloor\sqrt n\rfloor)\), so \(\ell\to\infty\), and take \(b=\lfloor N/(n\ell)\rfloor\) disjoint consecutive intervals of length \(n\ell\).
Their union has length greater than \(N/2\) by the choice of \(b\).
For each solution at least half the intervals have energy at most \(4An\ell\).
By averaging, a single interval has this bound for at least half the solutions.
Restriction to it is injective since its length eventually exceeds \(d\).
This costs a factor of at most two regardless of the growth of \(N\).

Divide the chosen interval into \(\ell\) blocks of length \(n\), numbered from zero.
For each retained solution select one block \(i<\lfloor\ell/2\rfloor\) of energy at most \(12An\), which exists by averaging.
Group the solutions according to \(i\) and the first and last three entries of each of the \(\ell\) blocks.
There are at most
\[
             \ell\big(1+2\sqrt{4An\ell}\big)^{6\ell}=\exp(o(n))
\]
groups, since \(\ell\le\sqrt n\).

<a id="division"></a>
### Divisibility within each group

Subtract one fixed solution in a group from all solutions in it.
Let \(B_j(z)\) be the polynomial of the differences on block \(j\), with ascending exponents from zero through \(n-1\).
For \(0\le j<\ell-1\) one has the polynomial identity
\[
                            h B_{j+1}=-f B_j .                             \tag{4}
\]
Indeed, at degrees \(3,\ldots,n-1\) the coefficients of \(h B_{j+1}+f B_j\) are the recurrence equations ending at those positions in block \(j+1\), by reciprocity of \(P\).
The first three and last three coefficients vanish by the fixed entries, including the coefficients at degrees \(n,n+1,n+2\).
Consequently \(B_i\) determines the differences on the entire interval, hence determines the original solution within its group.
Putting \(k=\ell-1-i\ge\lfloor\ell/2\rfloor\) gives
\[
             h^k B_{\ell-1}=(-f)^k B_i,\qquad B_i\in h^k\mathbb Z[z],
             \qquad \|B_i\|_2^2\le48An ,
\]
where the norm is the coefficient norm.
Indeed \(f+h=-z(z+1)\) and \(f(0)f(-1)\ne0\), so \(f,h\) are coprime over \(\mathbb Q\), and \(h\) has leading coefficient \(-1\).

<a id="pivots"></a>
### Counting the possible multiples

The shifts \(z^j h^k\), \(0\le j<n-3k\), form an integral basis of the multiples of degree below \(n\).
Each successive orthogonal length in this order is at least \(\theta^k\).
Indeed the length is the minimum of \(\|h^k Q\|_2\) over real monic \(Q\) of degree \(j\).
In the product replace each exterior factor \(z-\beta\) of \(h^k\) by \(1-\bar\beta z\).
This preserves the coefficient norm by circle integration and gives a leading coefficient of modulus \(M(h)^k=\theta^k\), as in [the Gram estimate by reflection](Yin_C_G0933_v66.md#gram).

Sum the weights \(\exp(-s\|B_i\|_2^2)\) over the whole lattice of these multiples with \(s=\theta^{-k}\).
In the orthogonal coordinates each squared term has the form \(a_j^2(m_j+c_j)^2\) with \(a_j\ge\theta^k\), integer \(m_j\) and \(c_j\) depending only on the later integers.
Summing first over the earliest index and allowing any shift costs at most
\[
                 1+2\sum_{r\ge1}\exp\big(-\theta^k(r-1/2)^2\big)
                 =1+o(1)
\]
per coordinate, by taking a nearest integer and then the two sides.
The error tends to zero uniformly in the chosen group by the lower bound on \(k\).
There are at most \(n\) coordinates.
Removing the weight within the allowed squared norm costs at most \(\exp(48An\theta^{-k})=\exp(o(n))\).
This proves the claimed count after multiplying by the number of groups and the interval selection factor.

<a id="failure"></a>
## Why many short solutions and the discriminant are both needed

On the very same progression take integer \(T\to\infty\) with \(T=o(\log n)\), \(N=nT\) and \(m=T+2\).
Put \(L=\lfloor n9^{-m}\rfloor=n^{1-o(1)}\).
For each polynomial \(B\) of degree below \(L\) with coefficients in \(\{0,1\}\), use the coefficients at zero of
\[
 U(z)=\frac{h^m B}{P}
 \equiv \sum_{j=0}^{m-1}(-z^n f)^j h^{m-1-j}B\pmod {z^{nm}} .             \tag{5}
\]
The numerator has degree below \(d\) for large \(n\).
Since \(P(0)=1\) and \(P\) is reciprocal, this is an integer recurrence of the kind in (1).
The formula follows by a finite geometric expansion since \(h(0)=1\).
The \(2^L\) choices are distinct already through the first \(L\) terms since \(h^m/P\) has constant term one.

Each displayed summand fits in its own block of length \(n\) since \(3(m-1)+L\le n\).
The absolute values of the coefficients sum to three for both \(f\) and \(h\), so the squared norm of each block is at most \(9^{m-1}\|B\|_2^2\) by the triangle inequality for shifted copies.
The entire length \(nm\) thus costs at most \(m9^{m-1}L\le nm/9\).
This is below the budget in (1) for \(R=8\) and length \(N\), since \(\delta\le d(4/3)^2\) eventually.
It covers all windows of length \(N\) starting at \(0,\ldots,d-1\) in (5) since \(nm-N=2n\ge d-1\).
For \(B=1\) the \(d\) such windows are linearly independent by the same functional argument as in [the denominator test](#denominator).
Thus full rank and even \(\exp(n^{1-o(1)})\) different short solutions are compatible with positive limiting measure and the subexponential upper estimate.
The exponent \(L\) still satisfies \(L=o(n)\).

Finally, drop the divisor \(\delta\) from the right side of (1).
In (5) take instead \(L=\lfloor n/2\rfloor\) and coefficients from \(0,\ldots,15\).
The same length and degree checks apply, and the total squared norm is at most \(225m9^{m-1}L=o(dN)\) because \(9^m=n^{o(1)}\).
Now there are \(16^L>(8/e)^d\) solutions for large \(n\), still with \(o(N)\) distinct consecutive pairs by the integer point estimate.
Thus discarding the normalization even spoils the exponential distinction on this family.
None of these examples is asserted to be a shrinking record.

<a id="gap"></a>
## The missing implication

The [finite determinant strategy](../strategies/Yin_S_G0034.md#volumes) seeks upper bounds on Gram determinants.
Here the elementary determinant upper bound supplies the required population and the proposed contradiction is an arithmetic upper bound on that population.
For the Salem family the decisive step is (4), obtained by specifying only six entries per block.
For a general polynomial the two groups of coefficients need not be short, so the same specification can cost exponentially many choices even before testing divisibility.
A useful next test would be to partition the solutions into \(\exp(o(d))\) classes and encode each class injectively in a translate of a lattice of rank \(O(d)\).
If the encoded points have squared norm \(O(d)\) and the minimum successive orthogonal length of an ordered lattice basis tends uniformly to infinity, [the Gaussian count](#pivots) proves (3).
There is no construction of such classes for unrestricted records here.
The pair equalities alone do not supply them.

## Assessment history

### Decision count

| Field | Value |
| --- | --- |
| date | 2026-12-29T17:58 |
| status | proved |
| reason | I accept the population bound, the arithmetic comparisons and the two tests on the Salem family. The general upper bound in (3) remains a sufficient condition with no proof for arbitrary records. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Count](#count) | All windows, the lattice lower bound and both sufficient criteria on shrinking records, the matching and denominator tests, the family upper bound and both examples. |
| argument | [Matches](#matches) | Arbitrary feasible offsets, the fixed radius limit and the two independent functionals. |
| argument | [Denominator](#denominator) | Every length at least twice the degree, the primitive normal and the rational trace comparison. |
| argument | [Salem family](#salem) | Progression, conjugates, discriminant and full count for each fixed energy constant. |
| argument | [Shortening](#shortening) | Common interval, injectivity, early block and uniform grouping cost. |
| argument | [Division](#division) | All coefficient ranges in (4), uniqueness, divisibility and squared norm. |
| argument | [Orthogonal lengths](#pivots) | Integral basis, reflection, shifted Gaussian sum and uniform cost. |
| argument | [Examples](#failure) | Both alphabets in (5), energies, ranks, growth rates and pair counts. |
| argument | [Remaining implication](#gap) | Conditional translated lattice criterion and limits of the method. |
| dependency | [Gram bound](Yin_C_G0209_v1.md#gram-lower-certificate) | All conjugates, discriminant and finite estimate (2). |
| support | [Translation](Yin_C_G0917_v156.md#fiber) | Fundamental cell averaging and the distinct differences. |
| support | [Fukshansky](../audits/literature/Fuk19/readme.md#edition) | Attribution for the proofs of Theorems 1.3.1 and 1.3.2. |
| dependency | [Records](Yin_C_G0933_v35.md#records) | Strict minima, reciprocity and norm descent under every positive power. |
| support | [Smyth](../audits/literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Strict multiplicative threshold for a nonzero algebraic integer other than one. |
| support | [Permutations](Yin_C_G0933_v191.md#matching) | Comparison with multiplicities in two full blocks modulo one. |
| dependency | [Rational orbit](Yin_C_G0984_v5.md#statement) | Irreducible reciprocal input and the domain of the simultaneous inequalities. |
| dependency | [Denominator construction](Yin_C_G0984_v5.md#approximation) | Exact prime power retained by trace substitution. |
| dependency | [Signed group](Yin_C_G0984_v5.md#group) | Transitivity and irreducibility for the rational orbit. |
| support | [Norm comparison](Yin_C_G0984_v5.md#norms) | Signed averaging and the large ranges of the cited bounds. |
| support | [Small supports](Yin_C_G0984_v5.md#transfer) | Remaining support sizes in the norm comparison. |
| support | [Rational trace](Yin_C_G0985_v5.md#statement) | Matrix product and endpoint parameter conditions. |
| support | [Integral output](Yin_C_G0985_v5.md#test) | Comparison with the rational test and its denominator qualifications. |
| dependency | [Salem factor](Yin_C_G0248_v1.md#excess-three-family) | Factorization, root interval, limit and degrees of powers. |
| dependency | [Cyclotomic factors](Yin_C_G0248_v1.md#family-cyclotomic-factors) | All five residue exclusions on the progression. |
| support | [Kronecker](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization) | Measure one for the residual monic factors with unit constant term. |
| dependency | [Reflection](Yin_C_G0933_v66.md#gram) | Monic minimization and reflection with multiplicities, applied up to sign. |
| review | [R2719](../audits/reviews/Yin_R_G2719_v1.md#finding) | Independent review of the count, interval selection, exact block identities, translated lattice bound, examples and direct inputs. |

## Current assessment

[Selected decision](#decision-count)
