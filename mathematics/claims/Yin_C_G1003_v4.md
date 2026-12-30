---
author: Yin
---

# Divisibility near the last exceptional root in a finite free sum

<a id="origin"></a>
## The remaining scale when one input concentrates

I developed this argument on 30 December 2026 UTC for Sheng Yin under [the individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) of the [common contract](../tasks/Yin_T_G0002_v1.md#contract).
The [finite free addition test](../strategies/Yin_S_G0070.md#tests) and [C1003 v2](Yin_C_G1003_v2.md#statement) lead to an input with \(n-r\) equal roots for \(r=o(n)\).
A strategy delegate suggested reducing the differential formula at primes larger than \(r\).
I retain their full powers and use the coefficients in several successive blocks for primes comparable to and smaller than \(r\).
A second argument forces the needed hypothesis on the number of distinct exceptional roots by testing just one of them against the other list.

<a id="statement"></a>
## Exclusion of a growing exceptional count in a polynomial range

For a monic polynomial \(U\in\mathbb Z[X]\) of degree \(n\), put
\[
           r(U)=n-\max_{z\in\mathbb Z}\operatorname{ord}_z U ,
\]
where the order is zero at a nonroot.
Let \(p,q\) be monic real-rooted integer polynomials of degree \(n\) and use the [symmetric additive convolution](../audits/literature/MSS15/Yin_U001.md#finite-free-definitions) with coefficients as in [C1003 v2 (1)](Yin_C_G1003_v2.md#statement).
Put \(F=p\boxplus_n q\).
Use natural logarithms and count every root with its multiplicity.

There is **no** sequence satisfying all of
\[
 \boxed{\quad
   F\in\mathbb Z[X],\qquad \max_{F(x)=0}|x|\le2+o(1),\qquad
   r=\min(r(p),r(q))\to\infty,\qquad
   r=o(n),\qquad n=O(r^4).\quad}                                      \tag{1}
\]
No condition on the means or on the initial root intervals is needed.

Here is the arithmetic statement used in the proof.
Assume \(r\to\infty,\ r=o(n),\ n=O(r^4)\) and that the input roots are uniformly bounded in absolute value.
Suppose
\[
   p=X^{n-r}w,\quad w(0)\ne0,\qquad
   p=\sum_{i=0}^r a_i X^{n-i},\quad q=\sum_{j=0}^n b_j X^{n-j},
                 \qquad F\in\mathbb Z[X].
\]
Write \(s\) for the number of distinct roots of \(w\).
For \(j=r,r+1\) whenever \(b_j\ne0\) we have
\[
 \begin{split}
        \log|b_j|&\ge\log\binom nr-O(r),\\
        \log|b_j|&\ge\log\binom nr-o(r)
                                    \qquad\text{if }s=o(r).           \tag{2}
 \end{split}
\]
The constants may depend on the uniform root bound and the constant in \(n=O(r^4)\).
The proof of (2) uses the positions of the coefficients in the original polynomials.
In particular it allows any fixed integer translation of just the second list as long as the uniform bound is retained, since this translates \(F\) by that integer.

<a id="large"></a>
## Full powers of primes above ten times the exceptional count

Write \((n)_j=n!/(n-j)!\) for the falling factorial and \(D=d/dX\).
From the coefficient formula,
\[
 F=\sum_{i=0}^r \frac{a_i}{(n)_i} D^i q,\qquad
 [X^{n-k}]F=\sum_{i+j=k}a_i b_j\,\frac{(n)_k}{(n)_i(n)_j}
                                       \quad(0\le k\le n).           \tag{3}
\]
Fix a prime \(l>10r\) dividing \(\binom nr\).
Since \(l>r\), there is a unique \(t\in[0,r-1]\) with \(l\mid n-t\).
Set \(e=v_l(n-t)=v_l\binom nr\), so \(1\le e\le4\) eventually by \(n=O(r^4)\).

Assume \(l\nmid w(0)\).
The coefficients \(l^e a_i/(n)_i\) are integral at \(l\).
For \(i\le t\) they vanish modulo \(l^e\), and for \(i>t\) they are units exactly when \(l\nmid a_i\).
Take the first unit index \(h>t\), which exists because \(a_r=w(0)\).
Modulo \(l^e\), integrality of \(F\) therefore gives
\[
               D^{t+1}\big(D^{h-t-1}U(D)+lV(D)\big)q=0
\]
with \(U(0)\) a unit.
On polynomials of degree at most \(n\), \(D^{n+1}=0\), so \(U(D)\) is invertible by a finite geometric sum and its inverse commutes with \(D,V(D)\).
On the vector \(D^{t+1}q\) the operator \(D^{h-t-1}\) agrees with \(-lU(D)^{-1}V(D)\).
These operators commute, so their \(e\)-th powers also agree there.
Consequently
\[
                       D^{t+1+e(h-t-1)}q=0\pmod{l^e}.                \tag{4}
\]
The exponent is at most \(4r\).
For \(j=r,r+1\) the least residue of \(n-j\) is \(l+t-j>4r\).
The differentiated coefficient thus has a unit falling factorial, proving \(l^e\mid b_j\).

The sum of \(e\log l\) over the excluded primes \(l>10r\) dividing \(w(0)\) is at most \(4\log|w(0)|=O(r)\).
It is \(O(s)\) as well.
Indeed the monic product of the distinct irreducible factors of \(w\) is integral by [the primitive product rule](../audits/literature/Hun74/readme.md#primitive-products) and has degree \(s\).
Its nonzero constant coefficient has exactly the same prime divisors as \(w(0)\) and modulus at most \(C^s\) for a fixed \(C>1\) by the root bound.
At any prime the power in the binomial is at most \(\log n/\log l\), since at each level \(l^a\le n\) the factorial floor difference is zero or one, by counting the multiples in each factorial.
For \(l\le10r\) together their log contribution is \(O(r)\), using \(\pi(x)\ll x/\log x\) for \(x\ge3\).
For this last estimate the primes in \((m,2m]\) divide \(\binom{2m}m\le4^m\).
Summing at dyadic endpoints gives \(\sum_{l\le x}\log l\ll x\) over primes, and separating primes below and above \(\sqrt x\) gives the count.
This proves the first inequality of (2).

<a id="powers"></a>
## Exceptional higher powers at the intermediate primes

Fix \(0<\epsilon<1\).
We can discard the primes \(l\in[\epsilon r,10r]\) for which a multiple of \(l^m\) lies in \([n-25r,n]\) for some \(m\ge2\), at a total loss of \(o(r)\) in the logarithm of \(\binom nr\).
Here and below the small error may depend on fixed \(\epsilon\).

I give the counting argument because a bound only on the largest prime divisor would not control the lost logarithm.
Eventually \(n>25r\) and only \(2\le m\le4\) can arise.
For each such \(m\), even the number of integers \(x\in[\epsilon r,10r]\) with this property is \(O_\epsilon(r^{1-1/128})\), allowing dependence on the constant in \(n=O(r^4)\).
In fact put
\[
           M=n/r^m,\qquad f(x)=n/x^m.
\]
We need \(M\ge\epsilon^m\), and \(M=O(r^2)\).
Each qualifying \(x\) admits an integer value differing from \(f(x)\) by \(O_\epsilon(1/r)\).
Use the following choices and split the interval into pieces of length at most \(L\), taking \(O(r/L)\) pieces.

| Range | Order \(k\) | Length \(L\) |
| --- | --- | --- |
| \(M\le r^{1-1/32}\) | \(1\) | \(r^{1/64}\) |
| \(r^{1-1/32}<M\le r^{2-1/8}\) | \(2\) | \(r^{1/28}\) |
| \(r^{2-1/8}<M\) | \(3\) | \(r^{1/9}\) |

Suppose \(k+1\) qualifying integers in a piece are pairwise at least \(L^{1/2}\) apart.
The leading coefficient of the degree at most \(k\) interpolant of \(f\) through them has modulus comparable to \(M/r^k\).
Indeed the interpolation error has \(k+1\) distinct zeros, so \(k\) applications of Rolle's theorem identify the coefficient with \(f^{(k)}(\xi)/k!\) at an intermediate point.
Changing the values to the indicated integers alters it by \(O_\epsilon(1/(rL^{k/2}))\).
Here we used the [Lagrange formula](../audits/literature/Nat26/readme.md#lagrange-interpolation-attribution-20261012), whose leading coefficient is the sum of the values divided by the respective products of the \(k\) differences from the other nodes.
The error is \(o(M/r^k)\) in each row.
In the first row the main scale is at least \(\epsilon^m/r\), and in the next two rows it exceeds \(r^{-1-1/32}\) and \(r^{-1-1/8}\), respectively.

On the other hand \(M/r^k=o(L^{-k(k+1)/2})\), since the respective upper bounds are \(r^{-1/32},r^{-1/8},O(r^{-1})\).
The interpolant of the integer values would have a nonzero leading coefficient with modulus strictly smaller than \(L^{-k(k+1)/2}\).
Its denominator divides the product of all pairwise differences of the nodes, at most \(L^{k(k+1)/2}\), a contradiction.
A maximal set with the required spacing has size at most \(k\), so there are \(O(kL^{1/2})\) qualifying integers per piece.
Summing gives the asserted count.
The log cost per prime is at most \(\log n=O(\log r)\), proving the claim.

<a id="carry"></a>
## A product of two coefficient lists modulo a prime

Now assume \(s=o(r)\).
Retain primes of \([\epsilon r,10r]\) dividing \(\binom nr\) after the exclusions just proved.
Also discard those dividing \(w(0)\), at cost \(O_\epsilon(s)=o(r)\) by the squarefree product argument and bounded valuations in this range.
Write
\[
         t=n\bmod l,\quad z=r\bmod l,\qquad 0\le t,z<l .
\]
For \(0\le i\le25r\),
\[
             d_i=v_l((n)_i)=\lfloor i/l\rfloor+
                                \mathbf1_{i\bmod l>t}.                \tag{5}
\]
Indeed there are no higher powers among the factors.
Also no multiple of \(l^2\) occurs in \(r!\) for large \(r\).
Thus \(v_l\binom nr=\mathbf1_{z>t}\), and we have \(z>t\).
Let \(u_i=(n)_i/l^{d_i}\), a unit at \(l\), and use its reduction in the following formulas.

For \(i+j\le25r\), the valuation of the ratio in (3) is \(d_{i+j}-d_i-d_j\).
It is negative exactly when both residues \(i\bmod l,j\bmod l\) exceed \(t\) and their sum is at most \(l+t\), and then it equals \(-1\).
This follows from (5), since with residues \(x,y\) the difference is
\(\lceil(x+y-t)/l\rceil-\mathbf1_{x>t}-\mathbf1_{y>t}\).
Write \(W=l-t-1\).
The negative terms have indices
\[
     i=al+t+1+v,\qquad j=bl+t+1+v',\qquad 0\le v,v'<W,\qquad v+v'<W .
\]
For block indices \(a,b\ge0\), use the polynomials over \(\mathbb F_l\)
\[
 \begin{split}
        A_a(Z)&=\sum_{v=0}^{W-1}
             (a_{al+t+1+v}/u_{al+t+1+v})Z^v,\\
        B_b(Z)&=\sum_{v=0}^{W-1}
             (b_{bl+t+1+v}/u_{bl+t+1+v})Z^v .
 \end{split}
\]
Only indices \(a,b\le m_*=\lfloor(r+1)/l\rfloor\) are used and \(a_i=0\) for \(i>r\).
The subscripted \(a_i,b_j\) are the original signed coefficients.
For every \(0\le m\le m_*\), integrality implies
\[
                    \sum_{a+b=m} A_a(Z) B_b(Z)=0\bmod Z^W .          \tag{6}
\]
Indeed for \(0\le v_0<W\) take the identity (3) with \(k=ml+2(t+1)+v_0\).
Here \(k\le r+1+l+t<25r<n\) eventually.
Multiply by \(l/u_k\) and reduce modulo \(l\).
Only the negative terms contribute, and \(v+v'<W<l\) forces \(a+b=m\), \(v+v'=v_0\).
This proves (6).

<a id="first"></a>
## Preventing a long initial gap in the first block

Discard in addition those \(l\) with
\[
                        l-z\le C_\epsilon(s+1),
                \qquad C_\epsilon=\lceil 4+2/\epsilon\rceil .
\]
They divide at least one of the integers \(r+1,\ldots,r+D_0\) with \(D_0=C_\epsilon(s+1)=o(r)\).
Since \(l\ge\epsilon r>D_0\) eventually, their product divides \(\binom{r+D_0}{D_0}\).
This costs at most \(D_0\log(e(r+D_0)/D_0)=o(r)\) in logarithms, by the factorial bound.
At every remaining prime \(t+1\le z\) and \(t+s<l\).

We claim
\[
                             \operatorname{ord}_0 A_0 <s .            \tag{7}
\]
This adapts the [gap argument at one large prime](Yin_C_G1003_v2.md#prime) to the case when \(r\) may exceed the prime.
The number of distinct roots of \(\bar w\) in the algebraic closure of \(\mathbb F_l\) is at most \(s\) by reduction of the integral roots in a splitting field.
The root zero is absent by the exclusion at \(w(0)\).
Thus \(U\bar w'=V\bar w\), where \(U\) is the product of the distinct monic linear factors of \(\bar w\) and \(\deg V\le\deg U-1\), by logarithmic differentiation.

If (7) fails, \(a_i=0\bmod l\) for \(t+1\le i\le t+s\).
These indices are all in the first residue block.
If they include \(r\) this already contradicts \(l\nmid w(0)\).
Otherwise \(t+s<r\), and \(\bar w\) is the sum of its leading part \(H_1=X^{r-t}C(X)\) of degree \(r\) and a part of degree at most \(r-t-s-1\).
Inserting these two parts into the differential equation, the terms from \(H_1\) are divisible by \(X^{r-t-1}\), while the terms from the lower part have degree at most \(r-t-2\).
Consequently \(U H_1'=V H_1\).
The logarithmic derivatives of \(H_1\) and \(\bar w\) agree.
At zero this implies \(l\mid\operatorname{ord}_0 H_1\).
But the interval \([r-t,r]\) contains no multiple of \(l\), since \(z>t\).
This contradiction proves (7).

Put \(v=\operatorname{ord}_0 A_0\), with the order of zero polynomials understood to be infinite for other entries.
By induction in (6),
\[
                \operatorname{ord}_0 B_m\ge W-(m+1)v
                            \quad (0\le m\le m_*).                    \tag{8}
\]
For \(m=0\) divide the order bound on \(A_0 B_0\) by removing \(v\).
At step \(m\ge1\) all terms with \(a>0\) have order at least \(W-mv\) by the earlier inequalities, so \(A_0B_m\) has at least that order as well.

For \(j=r\) or \(r+1\), the residue is \(z\) or \(z+1\), respectively.
Both exceed \(t\) and are below \(l\).
In block \(m=\lfloor j/l\rfloor\) the position of \(b_j/u_j\) is \(W-(l-(j\bmod l))\).
Since \(l-z>C_\epsilon(s+1)\), we have \(l-(j\bmod l)>(m+1)v\).
Thus (8) gives \(l\mid b_j\).
This accounts for the full power in the binomial at each retained intermediate prime, since the valuation equals one.

The primes below \(\epsilon r\) can together cost at most \(\pi(\epsilon r)\log n\), whose ratio to \(r\) has limit superior at most an absolute constant times \(\epsilon\), by the prime count above and \(n=O(r^4)\).
For fixed \(\epsilon\) all the other missing logarithms are \(o(r)\) when \(s=o(r)\).
Letting \(\epsilon\) decrease to zero proves the second assertion of (2).

<a id="mean"></a>
## The coefficient upper bound at a nearest integer

Suppose now that (1) holds.
Exchange the inputs if necessary so that \(r=r(p)\), and translate them by opposite integers to put the root of multiplicity \(n-r\) at zero in \(p\).
The mean of the roots of \(F\) is bounded.
By [C1003 v2 (4)](Yin_C_G1003_v2.md#bounds) the input lists have bounded ranges, so the first list, now containing zero, is uniformly bounded.
The second mean is therefore bounded, and the same holds for the second list.
Write \(\mu_q\) for that mean.
Translate the second list alone by the negative of a nearest integer to \(\mu_q\).
The resulting \(q_0\) has bounded real roots of mean of modulus \(b=\operatorname{dist}(\mu_q,\mathbb Z)\le1/2\), and \(p\boxplus_n q_0\) is integral by translation.
The bound at the two endpoints in (1) will be used with the original opposite translations only.

The nonzero roots of \(q_0\) number at least \(r\) with multiplicity, since \(r(q)\ge r\).
At least one of its coefficients \(B_j=[X^{n-j}]q_0\), \(j=r,r+1\), is nonzero.
Indeed consecutive zeros would give a multiple root at zero in \(q_0^{(n-r-1)}\).
For a real-rooted polynomial each multiple root of its derivative comes from a root of multiplicity one higher in the polynomial.
The derivative has the inherited roots at the repeated roots and a root between successive distinct roots by Rolle's theorem, which exhausts the degree.
Iteration would give a root of multiplicity at least \(n-r+1\) in \(q_0\), impossible.

Let \(j\) be such a nonzero index.
Using the product \(\prod_i(1-y_i Z)\) on the roots \(y_i\) of \(q_0\) and the circle of radius \(u>0\),
\[
                 \log |B_j|\le -j\log u+nbu+Cnu^2 .                   \tag{9}
\]
In fact \(\log|1-y_i Z|\le-\Re(y_i Z)+|y_i Z|^2/2\) by \(\log x\le x-1\) applied to the squared modulus, and the coefficient bound follows by integration.
Set \(b_0=\max(b,\sqrt{j/n})\) and \(u=j/(nb_0)\).
Then (9) gives
\[
                 \log|B_j|\le j\log(n/j)+j\log b_0+O(j).
\]
Since \(j=r+O(1)\), \(r=o(n)\), \(n=O(r^4)\), we have
\(\log\binom nr=j\log(n/j)+j+o(r)\) by summing logarithms and using integral comparison for the factorial.
The first bound of (2) forces \(b\) to be bounded away from zero.
With \(b_0=b\) now, \(nu^2=O(j^2/n)=o(r)\), so (9) gives
\[
            \log|B_j|\le\log\binom nr-(\log2)r+o(r).                  \tag{10}
\]
Consequently the second bound of (2) gives a contradiction as soon as \(s=o(r)\).

<a id="edge"></a>
## The other list forces a strict reduction in the input interval

Return to \(p,q\) after the opposite translations, before shifting \(q\) alone.
Pass to a subsequence on which the bounded root distributions of \(q\) converge weakly to a law \(\nu\) with mean \(m\).
The first input has mean tending to zero since it has \(r=o(n)\) bounded nonzero roots.
Thus \(\nu\) is supported on \([-2,2]\) by [C1003 v2 (4)](Yin_C_G1003_v2.md#bounds).
By the first [integral limit argument of C1003 v2](Yin_C_G1003_v2.md#integer), a point mass limit would be at an integer.
This contradicts the separation of \(\mu_q\) from the integers just proved.
Hence \(-2<m<2\) and the variance \(V\) of \(\nu\) is positive.

By (4) of C1003 v2 the largest root \(x_n\) of \(p\) has limit superior at most \(2-m\).
Suppose \(x_n\to2-m\) along a further subsequence.
Replace all the other roots of \(p\) by their mean \(c_n\), which tends to zero.
Successive pair averaging among those coordinates cannot increase the largest output root by [the same averaging argument](Yin_C_G1003_v2.md#bounds).
The modified output is
\[
        q(X-c_n)-\frac{x_n-c_n}{n}\,q'(X-c_n)
\]
by translation and (3) for one nonzero entry.
For each fixed \(t>2\), this output is positive at \(t\) eventually, and so is \(q(t-c_n)\), since the top root of \(q\) is at most \(2+o(1)\).
Dividing and passing to the weak limit gives
\[
                   (2-m)\int\frac{d\nu(y)}{t-y}\le1 .
\]
This passage uses a common positive distance from \(t\) for the translated roots eventually.
But
\[
   \int\frac{d\nu(y)}{t-y}
      =\frac1{t-m}+\int \frac{(y-m)^2}{(t-m)^2(t-y)}\,d\nu(y)
      \ge\frac1{t-m}+\frac{V}{(t-m)^2(t+2)} .
\]
Letting \(t\downarrow2\) is a contradiction.
Thus the upper inequality is strict in the limit superior.
Also the smallest root is at least \(-2-m-o(1)\) by the original comparison.
All roots of \(p\) on this subsequence therefore lie eventually in a fixed interval \([u-2c,u+2c]\) with \(0<c<1\).

The product of the distinct factors of \(w\) is monic integral and separable.
The absolute value of the Vandermonde determinant on its \(s\) roots is at least one.
For an upper estimate use the monic polynomials \(1\) and \(c^j H_j((X-u)/c)\) for \(1\le j<s\), where \(H_j(Z+Z^{-1})=Z^j+Z^{-j}\).
These are monic by the recurrence \(H_{j+1}=XH_j-H_{j-1}\), \(H_0=2,\ H_1=X\), and the column change from powers has diagonal one.
The respective suprema are at most \(1\) and \(2c^j\).
The column norm bound on the determinant gives
\[
                         1\le (2\sqrt{s})^s c^{s(s-1)/2}.
\]
Thus \(s\) is bounded on this subsequence.
In particular \(s=o(r)\), contradicting (10) as required.

The argument rules out the simultaneous hypotheses in (1).
It does not by itself give the relation \(n=O(r^4)\) from integrality or address bounded \(r\).
It makes no assertion about factors extracted from the output or about other constructions of integer polynomials.

## Assessment history

### Decision growing-exceptional-count

| Field | Value |
| --- | --- |
| date | 2026-12-30T21:44 |
| status | proved |
| reason | I adopt (1)–(10) after R2966. I checked the prime power differential congruence, all three divided difference scales, the indices of the triangular convolution and the loss of the discarded primes. The nearest integer translation for the coefficient test is separate from the opposite translations used for the extreme roots. The contradiction uses n bounded by a constant times the fourth power of the growing exceptional count. It does not address the bounded count in isolation. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C1003 v4](#statement) | A two-scale divisibility bound for the coefficients near the exceptional count, ruling out integral convolutions near the trace interval in the indicated growing range. |
| argument | [Large primes](#large) | Full valuation using commuting differential operators. |
| argument | [Intermediate prime powers](#powers) | Bounding the number of short intervals containing a multiple. |
| argument | [Residue blocks](#carry) | Integral product relation modulo a power of the block variable. |
| argument | [Leading position](#first) | Preventing long gaps and retaining the logarithmic size. |
| argument | [Archimedean coefficient estimate](#mean) | The coefficient at a translation of the second input. |
| argument | [Extreme root](#edge) | Strict improvement of the interval and a bound on the number of distinct roots. |
| dependency | [C1003 v2](Yin_C_G1003_v2.md#statement) | Finite formula and exceptional input comparison. |
| dependency | [MSS15](../audits/literature/MSS15/Yin_U001.md#finite-free-definitions) | Normalization of the finite sum. |
| dependency | [Hun74](../audits/literature/Hun74/readme.md#primitive-products) | Integral product of distinct factors. |
| dependency | [Nat26](../audits/literature/Nat26/readme.md#lagrange-interpolation-attribution-20261012) | Finite polynomial interpolation. |
| dependency | [C1003 v2](Yin_C_G1003_v2.md#prime) | Earlier reduced logarithmic derivative test. |
| dependency | [C1003 v2](Yin_C_G1003_v2.md#bounds) | Pair averaging and translation sensitivity. |
| dependency | [C1003 v2](Yin_C_G1003_v2.md#integer) | Point masses of integral limits. |
| review | [R2966](../audits/reviews/Yin_R_G2966_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |

## Current assessment

[Selected decision](#decision-growing-exceptional-count)
