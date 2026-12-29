---
author: Yin
---

# An upper bound for reciprocal sums and exclusions for rational binomial products

On 29 December 2026 UTC I tested [this construction](../strategies/Yin_S_G0058.md#stable) in draft D198 as a strategy delegate for Sheng Yin under [the continuation decision](../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) for [the full Lehmer problem](../tasks/Yin_T_G0002_v1.md#contract).
The question is whether increasing the number of rational parameters can pay for integrality while a single real parameter controls all exterior roots.

<a id="construction"></a>
## A bound for the whole polynomial

Let \(A\in\mathbb R[z]\) have degree \(D\), constant term one and no zero in the closed unit disk.
Put \(A^*(z)=z^D A(1/z)\), choose positive integers \(k,l\), and let \(\lambda=\cosh \tau\) with \(\tau>0\).
Form the monic reciprocal polynomial
\[
 F(z)=(1-\lambda z^k)A(z)+(z^k-\lambda)z^l A^*(z).             \tag{1}
\]
It has degree \(D+k+l\), constant term one and \(F(1)=2(1-\lambda)A(1)<0\), since \(A(0)=1\) and \(A\) has no real zero on the interval.
In particular it has a real root above one.
For [total logarithmic Mahler measure](../audits/literature/Den09/Yin_U001.md#mahler-measure) the bound is
\[
                         0<m(F)\le \tau .                          \tag{2}
\]
Indeed, put \(u=z^k,\ v=z^l A^*/A\).
Both functions are holomorphic on a neighborhood of the closed disk, vanish at zero and have modulus one on the circle.
Use
\[
 \frac FA=\frac{\lambda+1}{2}(1-u)(1-v)
             -\frac{\lambda-1}{2}(1+u)(1+v).
\]
Cauchy–Schwarz on the circle gives
\[
 |F/A|\le\sqrt{(2\lambda-2\Re u)(2\lambda-2\Re v)}
       =e^\tau |1-e^{-\tau}u|\,|1-e^{-\tau}v|.
\]
By the maximum modulus principle the last two factors have no zero in the closed disk.
Their logarithms of absolute value and that of \(A\) have zero mean by [Jensen's formula](../audits/literature/Hay59/Yin_U001.md#hay59-u001).
This proves (2) with no degree or root count factor.
The bound is sharp over the reals at \(A=1,\ k=l\).
Thus it would suffice to make (1) integral along any sequence with \(\lambda\downarrow1\).
The analytic bound alone gives no such integrality.

<a id="arithmetic"></a>
## One simultaneous polynomial congruence

For a construction without a prescribed target take
\[
 A=\prod_{i=1}^h(1+r_i z^{d_i}),\quad r_i=c_i/b_i,\quad
 0<|c_i|<b_i,\quad \gcd(c_i,b_i)=1,\quad d_i\ge1,
\]
where all parameters are integers except the ratios.
The hypothesis on zeros holds for every choice.
Let \(C=BA,\ B=\prod_i b_i,\ C^*=z^D C(1/z)\), and write \(\lambda=t/s>1\) in lowest terms with \(s>0\).
Then (1) has integer coefficients exactly when
\[
          (s-tz^k)C+(sz^k-t)z^l C^*\equiv0\pmod{sB}.               \tag{3}
\]
This permits repeated exponents and all collisions between subset sums.
For each prime \(p\mid sB\) set
\[
 D_- =\sum_{p\mid b_i}d_i,\qquad D_+=\sum_{p\mid c_i}d_i .
\]
These are the orders at zero of the reductions of \(C,C^*\) modulo \(p\), since each reduced factor is nonzero.
Equality of the two orders on the left of (3) requires
\[
 D_- -D_+=
 \begin{cases}
 l-k & p\mid s,\\
 l+k & p\mid t,\\
 l   & p\nmid st.
 \end{cases}                                                       \tag{4}
\]
The full modulus in (3) still has to be checked.

<a id="common"></a>
## A common denominator prime rules out small cost at equal delays

Suppose \(h\ge1,\ l=k\), (3) holds and a prime \(p\) divides every \(b_i\).
Then \(D_-=D,\ D_+=0\).
Equation (4) excludes \(p\mid s\) and leaves only \(D=k\) or \(D=2k\).
At \(D=k\), putting \(a_j=[z^j]A\), we get
\[
                [z^k]F=-1-(\lambda-1)(1+a_D).
\]
Here \(-1<a_D<1\), so integrality gives \(\lambda>3/2\).
At \(D=2k\) we have \(p\mid t\), and
\[
            [z^{2k}]F=2(a_D-\lambda a_k).
\]
Since \(Ba_D=\prod_i c_i\) is a unit at \(p\) while \(Ba_k\) is integral, integrality forces \(v_p(B)\le v_p(2)\).
Thus \(p=2,\ h=1\) and the same argument applies to every prime divisor of the single denominator, giving \(b_1=2\).
Now \([z^k]F=-\lambda(1+r_1)\) with \(r_1=\pm1/2\), whence \(\lambda\ge4/3\).
Equality occurs for \(r_1=1/2,\ d_1=2k,\ \lambda=4/3\), giving
\(F=1-2y+y^2-2y^3+y^4\) with \(y=z^k\).
This is a lower bound on the coupling parameter within this family.

<a id="folding"></a>
## An obstruction with arbitrarily many different denominators

Suppose \(l=k\), all \(r_i>0\), and the following two conditions hold.

* For each \(i\) there is a prime dividing \(b_i\) that divides none of the \(c_j\).
* For a fixed \(\delta>0\), all \(r_i\le b_i^{-\delta}\).

These hypotheses include every list of positive unit fractions, allowing unbounded denominators, repetitions and arbitrary positive exponents.
I claim there is no sequence satisfying (3) and \(\lambda\to1^+\) under these two conditions.
In fact no bound on \(h\) or \(D/k\) will be needed.

### Controlling the exponents with one prime per factor

Fix \(i\) and a prime \(p\) as in the first condition.
Equation (4) gives \(p\nmid s\) and \(\sum_{p\mid b_j} d_j\le2k\).
I claim that
\[
                               d_i\mid 2k .                          \tag{5}
\]
For a rational polynomial \(P\) with coefficients \(P_j\), set
\[
    w(P)=\min_{P_j\ne0}(v_p(P_j)+jx),\qquad x=v_p(b_i)/d_i>0 .
\]
Write \(I(P)\in\mathbb F_p[Z]\) for the polynomial on the minimizing indices, with coefficients the reductions of \(P_j p^{-v_p(P_j)}\).
These polynomials multiply under products and the minima add.
Indeed, terms of minimum weight in the product of the two lists can only come from pairs of minimizing indices, and their convolution over the residue field is nonzero.
For summands of the same weight the coefficients at that weight add over the residue field.
When the resulting polynomial vanishes the weight increases.

Write \(L=(1-\lambda z^k)A\) and \(R=(z^k-\lambda)z^k A^*\).
The polynomial \(I(L)\) contains a factor \(1+uZ^{d_i}\) with \(u\ne0\) by the choice of \(x\).
Each factor \(r_j+z^{d_j}\) of \(A^*\) has only its constant term of minimum weight, since \(v_p(r_j)\le0\).
Thus \(I(R)\) is supported on \(\{k,2k\}\).
Integrality gives \(w(F)=0\) and \(I(F)=1\).
If \(w(L)<0\), then \(w(R)=w(L)\) and \(I(L)=-I(R)\).
If \(w(L)=0\), then \(w(R)=0\) and \(I(L)=1-I(R)\), since \(I(L)\) cannot be constant.
The constant term of \(L\) excludes \(w(L)>0\).
In either case \(I(L)\) is supported on \(\{0,k,2k\}\).
Reduction modulo \(1+uZ^{d_i}\) cannot vanish unless two occupied indices coincide modulo \(d_i\).
This proves (5).

### The integral prefix forces a common scale

Let \(d=\min_i d_i\) and \(m=2k/d\).
We can assume \(h\ge1\), since \(A=1\) gives \([z^k]F=-2\lambda\).
Each denominator value occurs at most \(m\) times by applying the sum bound above to a prime of that denominator dividing none of the numerators.
If \(m\) tends to infinity, take \(u<m/2\) coprime to \(m\) with \(u=m/2+O(1)\).
For odd \(m\) use \((m-1)/2\).
For even \(m\) subtract one from \(m/2\) if the latter is even and two if it is odd.

All coefficients of \(A\) below degree \(k\) are integral by (1).
Use the [integral Euler expansion](Yin_C_G0904_v176.md#integrality) of this prefix, writing \(A=\prod_{j<k}(1-z^j)^{e_j}\bmod z^k\).
The \(e_j\) are integers by cancelling coefficients in order.
At \(n=du<k\), any \(d_i\mid n\) divides \(\gcd(n,2k)=d\) by (5), so equals \(d\).
At any divisor \(a\) of \(n\) not divisible by \(d\), the coefficient of \(z^a\) in \(zA'/A\) is therefore zero.
The Euler expression \(-\sum_{j\mid a}j e_j\) for that coefficient gives \(e_a=0\) by induction over those divisors.
Consequently the coefficient at \(n\) is divisible by \(d\).
Computing it from the original factors and dividing by \((-1)^{u-1}d\) gives
\[
     0<\sum_{d_i=d} r_i^u\in\mathbb Z,\qquad
     \sum_{d_i=d} r_i^u\le m\sum_{b\ge2}b^{-\delta u}\longrightarrow0 .
\]
The convergence follows by isolating the first term and integrating from two.
This contradiction bounds \(m\) in terms of \(\delta\).

### The reversed term is too small at a fixed even multiple

Each \(d_i\) is now \(2k/j\) for some integer \(1\le j\le m\).
Divide all exponents, including \(k\), by their common gcd, retaining the notation.
This preserves integrality since the old polynomial is a power substitution in the new one.
The resulting \(k,d_i\) are bounded in terms of \(m\), since each ratio \(d_i/k\) has denominator dividing \(\operatorname{lcm}(1,\ldots,m)\).
Pass to a subsequence with fixed \(k\).
By (1),
\[
       1\le |F(1)|=2(\lambda-1)\prod_i(1+r_i),
\]
so that \(\sum_i r_i\to\infty\) and \(h\to\infty\).

Choose a sufficiently large fixed multiple \(N\) of \(4k\).
The coefficient of \(z^N\) in \(zL'/L\) is
\[
       -k\lambda^{N/k}-S_N,\qquad S_N=\sum_i d_i r_i^{N/d_i}.
\]
All the powers \(N/d_i\) are even by (5).
The denominator multiplicity bound gives
\[
            h^{-N}\le S_N\le 2km\sum_{b\ge2} b^{-\delta N/(2k)}
                              <1/4
\]
eventually, using \(\max_i r_i\ge1/h\) for the lower bound.
Every coefficient of \(R\) through degree \(N\) is \(O_N((1+h)^N 2^{-\delta(h-N)})\), since at most \(N\) factors of \(A^*\) can contribute a nonconstant term.
The coefficients of \(L\) through the same degree grow at most polynomially in \(h\).
At fixed \(N\) the coefficient of the logarithmic derivative multiplied by \(z\) is a polynomial in these first coefficients for any series of constant term one, by formal division.
Hence replacing \(L\) by \(F\) costs \(o(h^{-N})\).
Since \(\lambda>1\) tends to one, this puts \([z^N]zF'/F\) strictly between \(-k-1\) and \(-k\), contradicting integrality.
This proves the exclusion.

<a id="next"></a>
## Remaining construction

For a first test outside the exclusion, take \(r_i=i/(i+1)\) for \(1\le i\le h\) and \(l=k\).
For \(h\ge2\) every prime at most \(h\) occurs on both sides of the list of fractions.
The product of all weights is \(1/(h+1)\), so the exponential estimate on the reversed term is lost as well.
The choice has a strong preliminary restriction.
Indeed
\[
   A(1)=2^{-(h+1)}\binom{2h+2}{h+1},\quad
   s\mid C(0)+C^*(0)=h!(h+2).
\]
The first identity follows by separating the even and odd factors of \((2h+2)!\).
The divisibility follows by reducing (3) modulo \(s\) and using \(\gcd(s,t)=1\).
Since \(F(1)=-2(t-s)A(1)/s\) is integral,
\[
            v_2(t-s)\ge h-v_2\binom{2h+2}{h+1}.
\]
The subtracted term is at most \(\lfloor\log_2(2h+2)\rfloor\), by counting multiples of each power of two in the factorials.
Thus \(s\) must grow at least exponentially in \(h\) if \(\lambda\to1^+\).
Along such a sequence \(s\) must eventually share a prime with \(B=(h+1)!\), since coprimality would give \(s\mid h+2\).
Every prime divisor \(p\) of \(s\) must divide \(h(h+1)(h+2)\).
Indeed, \(C+C^*\equiv0\pmod{s}\) requires the ratio of the first nonzero coefficients of the two reductions modulo \(p\) to be \(-1\).
If \(p\nmid h+1\), the ratio for \(C\) over \(C^*\) equals
\[
   (-1)^{\lfloor (h+1)/p\rfloor}
   \frac{\prod_{2\le j\le h+1,\ p\nmid j}j}
        {\prod_{1\le j\le h,\ p\nmid j}j}
     =(-1)^{\lfloor (h+1)/p\rfloor}(h+1)\pmod p.
\]
Here factors with constant term zero modulo \(p\) contribute \(-1\) on the numerator side and \(1\) on the denominator side.
Thus \(p\mid h(h+2)\) in this case.
It remains here to test whether \(C+C^*\equiv0\pmod{s}\) can persist at the high prime powers now required to obtain exponential growth.
For \(l=k\) and \(p\mid B\) prime to \(st(t^2-s^2)\), reduce (3) modulo \(p^{v_p(B)}\) with \(z^k=t/s\).
The second summand vanishes and the coefficient of \(C\) becomes the unit \((s^2-t^2)/s\).
Consequently
\[
       \sum_{a\ge0}(t/s)^a [z^{j+ak}]C\equiv0\pmod{p^{v_p(B)}}
                          \qquad(0\le j<k).                         \tag{6}
\]
This tests the other primes while keeping the same list of exponents.
Failure in a special class would leave the general construction and the full question open.

<a id="comparison"></a>
## Comparison and source scope

The [weighted path test](../strategies/Yin_S_G0021.md#construction) imposes an integral moment prefix before testing two terminal parameters.
Here the zeros and cost are controlled before any congruence is imposed.
The [permutation construction](Yin_C_G0946_v2.md#statement) rearranges a fixed integral list.
The rational weights can vary separately and the two summands in (1) need not be integral.
For instance \(BA\) has logarithmic measure \(\log B\), so the small heights required by [the three-line gap](Yin_C_G0345_v1036.md#statement) are not automatic.
None of these distinctions establishes a supply of integer outputs.

On 29 December 2026 UTC I compared the mechanism with public sources on Lee–Yang polynomials and products of interlacing quotients.
[Ruelle, Remark 4(a), p. 6 of the preprint](../audits/literature/Rue10/readme.md#reversal) discusses a single stable polynomial and its reflected partner at the circle boundary.
[McKee and Smyth, Theorem 3.2, p. 8 of the preprint](../audits/literature/MS12b/Yin_U002.md#ms12b-u002) treat products formed from two CC-interlacing quotients with monic denominators.
These passages gave comparisons only.
The estimates here use neither source as a theorem, and the limited comparison makes no claim of novelty.

## Assessment history

### Decision products

| Field | Value |
| --- | --- |
| date | 2026-12-29T14:56 |
| status | proved |
| reason | I accept the degree-independent upper bound and the exclusions under their stated arithmetic hypotheses. The consecutive list has only the preliminary restrictions proved here. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Reciprocal sum](#construction) | Real zero-free input, positive delays, full measure bound, sharpness conditional sufficiency and all arithmetic restrictions through (6). |
| argument | [Congruence](#arithmetic) | Rational factors of either sign, full modulus and all three order tests. |
| argument | [Common prime](#common) | Equal delays, both degree cases and attained coupling bound. |
| argument | [Positive weights](#folding) | Prime per denominator, fixed positive decay exponent, all divisibility, truncation and uniformity arguments. |
| argument | [Successive fractions](#next) | Telescoping products, eventual growth, prime support and the residue tests (6). |
| argument | [Comparisons](#comparison) | Construction differences and the stated scope of both external comparisons. |
| dependency | [Measure](../audits/literature/Den09/Yin_U001.md#mahler-measure) | Total logarithmic convention, singularities and one-variable root formula. |
| dependency | [Jensen](../audits/literature/Hay59/Yin_U001.md#hay59-u001) | Disk means at a nonzero center value and boundary integrability. |
| dependency | [Euler expansion](Yin_C_G0904_v176.md#integrality) | Successive factor cancellation adapted to an integral prefix of constant one. |
| support | [Permutation](Yin_C_G0946_v2.md#statement) | Permutation of a fixed integer list only. |
| support | [Three lines](Yin_C_G0345_v1036.md#statement) | Primitive representative and small-measure hypotheses only. |
| support | [Reflection](../audits/literature/Rue10/readme.md#reversal) | Remark 4(a) and its open-disk hypothesis only. |
| support | [Interlacing](../audits/literature/MS12b/Yin_U002.md#ms12b-u002) | Theorem 3.2 and the monicity assumptions only. |
| review | [R2682](../audits/reviews/Yin_R_G2682_v1.md#finding) | Independent review of the entire construction and its uses of sources after the wording clarifications. |

## Current assessment

[Selected decision](#decision-products)
