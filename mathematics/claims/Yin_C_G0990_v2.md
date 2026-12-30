---
author: Yin
---

# Disjoint sets with equal sums of powers with positive coefficients on an arbitrary mask

<a id="origin"></a>
## Which equal sums can be excluded by choosing the exponents?

On 30 December 2026 UTC I investigated [the positive sums in S67](../strategies/Yin_S_G0067.md#disjoint) for Sheng Yin under [the individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) of [Lehmer's problem](../tasks/Yin_T_G0002_v1.md#contract).
The strategy delegate suggested looking for a line in a coloring of words.
Removing a common intersection in a [sunflower](../audits/literature/Ope26ad/readme.md#overview) also suggests looking at disjoint sets.
I use a directed change of letters between just two words.
This gives a finite bound with explicit dependence on the number of sets and also counts the configurations, without using a theorem on lines or sunflowers.

<a id="statement"></a>
## Density and size of the sets

Let \(P\) be the monic minimal polynomial of an algebraic unit of degree \(d\) and logarithmic Mahler measure \(\mu\), with natural logarithms.
Fix integers \(k\ge1\) and \(r\ge2\).
A configuration on \(S\subseteq\{0,\ldots,n-1\}\) is an ordered list of \(r\) pairwise disjoint nonempty subsets \(A_1,\ldots,A_r\) of \(S\) of the same size such that
\[
          \sum_{j\in A_i} X^j \pmod{P^k}
\]
is independent of \(i\) in \(\mathbb Z[X]/(P^k)\).
Write \(s=|S|\) and \(N_\ell(S)\) for the number of configurations with \(|A_i|=\ell\).
Put
\[
 b_r=\log\frac r{r-1},\qquad
 B=k(n-1)\mu+dk\log(8n)+\tfrac12 dk(k-1)\log n+\log(n+1)
             \qquad(n\ge2).
\]
For \(0\le p\le1\) one has
\[
 1+\sum_{\ell\ge1} N_\ell(S)(p/r)^{r\ell}
    \ \ge\ e^{-(r-1)B}\left(1+\frac{p}{r-1}\right)^s.                 \tag{1}
\]
Also, for any integer \(1\le t\le s\), there is a configuration with \(\ell\le t\) if
\[
         \log\binom st-t\log(r-1)>(r-1)B.                           \tag{2}
\]
In particular, for fixed \(r\), along any sequence with \(k\mu>0\), \(nk\mu\to\infty\),
\(dk^2\log(2n)=o(nk\mu)\) and \(s/(nk\mu)\to\infty\), one can take
\[
         \ell\le (r-1+o(1))\frac{nk\mu}{\log(s/(nk\mu))}.             \tag{3}
\]

Let \(D_{r,k}(P)\) be the limit, as \(n\to\infty\), of the largest \(s/n\) for which a mask \(S\) has no configuration.
The limit exists and
\[
 c\min(1,k\mu)\le D_{r,k}(P)\le \min\left(1,\frac{(r-1)k\mu}{b_r}\right)        \tag{4}
\]
with \(c>0\) absolute.
If \(P\) has a positive real root \(\beta>1\), put \(q=\lceil k/2\rceil\).
Then
\[
             D_{r,k}(P)\ \ge\ \frac{1}{\lceil b_r/(q\log\beta)\rceil}.       \tag{5}
\]
In particular when \(\beta\) is the only root outside the unit disk, \(\log\beta=\mu\).
In that case \(q\mu\ge b_r\) precludes even a single configuration on the full set of nonnegative integers.

For any one fixed \(r,k\), the assertion of a uniform positive lower bound for \(D_{r,k}(P)\) over the units with \(\mu>0\) is equivalent to the unrestricted positive gap.
The same is true if only the [strict records of measure below \(\log 2\)](Yin_C_G0933_v35.md#records) are tested.

<a id="cycle"></a>
## A directed test in an abelian group

Give each \(j\in S\) a weight \(v_j=(1,x_j)\) in \(\mathbb Z\oplus G\) for any abelian group \(G\).
Take \(K\) to be the number of different sums of subcollections of the weights, including the empty sum.
Use the same notation \(N_\ell(S)\) for equality of these sums on disjoint sets of size \(\ell\).
To each word \(w:S\to\mathbb Z/r\mathbb Z\) attach the sums of \(v_j\) over the individual letter classes.
These tuples partition the words into at most \(K^{r-1}\) parts since the sum of all the classes is fixed.

Let \(T_{i,j}=1\) if \(j=i+1\bmod r\), and zero otherwise.
The real matrix \(M=(I-T)^{\otimes s}\) has diagonal one and rank \((r-1)^s\), since the kernel in one coordinate consists of the constants.
For a nonzero entry \(M_{w,w'}\), each letter stays put or advances one place.
Let \(A_i\) be the positions advancing from \(i\) to \(i+1\), labeling the letters by \(1,\ldots,r\) cyclically.
The two words belong to the same part exactly when the outgoing and incoming weights balance at each letter, or equivalently when the sums on the \(A_i\) are all equal.
By the first coordinate these sets have the same size \(\ell\).
Each configuration determines the two words on its union, and there are \(r^{s-r\ell}\) choices on the complement.

For each part \(U\), the restriction \(M_U\) to its rows and columns therefore has
\[
 |U|^2=(\operatorname{tr}M_U)^2
 \le (r-1)^s\sum_{w,w'\in U}|M_{w,w'}|^2.
\]
Indeed, insert the orthogonal projection onto its column space on the left of \(M_U\) in the trace and apply Cauchy–Schwarz to the entries.
Summing and using \(\sum_U |U|^2\ge r^{2s}/K^{r-1}\) gives
\[
 1+\sum_{\ell\ge1} N_\ell(S)r^{-r\ell}\ge K^{1-r}\left(\frac r{r-1}\right)^s.
\]
Retain each position independently with probability \(p\).
The number of possible subset sums does not increase, and a configuration survives with probability \(p^{r\ell}\).
Taking expectations gives (1) with \(B=\log K\).

Now take just the words using letter \(1\) exactly \(t\) times.
A nonzero entry between distinct words of the same part requires \(1\le\ell\le t\).
In the absence of such a configuration the restriction to any one part of these words is the identity.
Thus
\(\binom st(r-1)^{s-t}\le K^{r-1}(r-1)^s\),
proving (2) with \(B=\log K\).

<a id="powers"></a>
## Application to powers of the root

Use \(x_j=X^j\bmod P^k\).
By the [fixed size count](Yin_C_G0345_v560.md#count) with [degree bound \(n-1\)](Yin_C_G0345_v560.md#statement), at any positive cardinality at most \(n\) the number of sums is at most \(e^B/(n+1)\).
The empty sum adds one, so \(\log K\le B\).
To see (3), put \(a=nk\mu\) and \(L=\log(s/a)\).
Then \(L\to\infty\), \(L=o(a)\) and \(B\sim a\).
For any fixed \(\varepsilon>0\), use \(t=\lceil(r-1+\varepsilon)a/L\rceil\).
We have
\[
  \log\binom st-t\log(r-1)
   \ge t\log\frac{s}{(r-1)t}\sim (r-1+\varepsilon)a ,
\]
where the inequality follows by multiplying the \(t\) ratios \((s-i)/(t-i)\) for \(0\le i<t\).
This gives (3) since \(\varepsilon\) is arbitrary.

The largest size \(s_n\) without a configuration is subadditive.
Indeed, one can restrict to adjacent intervals and translate each back to the origin, since multiplication by a power of \(X\) preserves the equalities.
Writing \(n\) as a multiple of any fixed \(h\) plus a remainder below \(h\) gives \(\limsup s_n/n\le s_h/h\), proving existence of the limit.
Using \(p=1\) in (1) gives \(s_n b_r\le(r-1)B\), hence the upper bound in (4).
The [density of masks with all subset sums distinct](Yin_C_G0345_v570.md#statement) gives the lower bound in (4).
If the gap holds then \(\mu\) is bounded away from zero on the specified units.
Conversely, failure of the gap gives the indicated sequence of strict records with \(\mu\to0\), so (4) proves both equivalences.

<a id="real"></a>
## A positive weight for every multiplicity

Suppose \(P(\beta)=0\) with \(\beta>1\).
Take the mask of nonnegative multiples of \(h=\lceil b_r/(q\log\beta)\rceil\), and put \(b=\beta^{-h/2}\in(0,1)\).
There is a real polynomial \(Q\) of degree less than \(q\) with \(Q(0)=1\) and
\[
        \sum_{u=0}^\infty b^{2u}Q(u)^2
            =\frac{1}{1-b^{2q}}\le r.                              \tag{6}
\]
Use the \(q\)-dimensional subspace of real square summable sequences \((b^u Q(u))_{u\ge0}\) as \(Q\) varies.
As in the [contraction argument for distinct subset sums](Yin_C_G0345_v570.md#matrix), deleting the first coordinate and shifting down gives an operator \(D\) on this space with \(I-D^*D=e e^*\), where \(e\) represents evaluation at zero.
It acts by \(Q(u)\mapsto b Q(u+1)\), so
\(1-\|e\|^2=\det(D^*D)=b^{2q}\).
Taking the sequence \(e/\|e\|^2\) gives (6).

If there is a configuration, let \(J\) be the largest exponent in its union.
Assign weight
\[
                 \beta^{j-J}Q((J-j)/h)^2
\]
to each exponent \(j\) in the union.
The weight sums on the \(r\) sets are equal.
Indeed the polynomial factor in \(j\) has degree at most \(2q-2<k\), and applying \((X\,d/dX)^i\) to each difference of power sums for \(0\le i<k\) gives zero at \(\beta\).
All weights are nonnegative, and the set containing \(J\) has weight at least one.
But the union has total weight strictly less than the infinite sum in (6), since the indices \((J-j)/h\) are distinct nonnegative integers and a nonzero polynomial has only finitely many roots.
This contradiction proves (5) and the full mask assertion.

## Assessment history

### Decision cycle

| Field | Value |
| --- | --- |
| date | 2026-12-30T00:35 |
| status | proved |
| reason | I accept the bounds and the equivalences after independent review. The directed transitions balance the cardinalities as well as the sums. The trace estimate counts the ordered configurations, and the positive weight from the real root excludes configurations even at the boundary in (6). |

| Relation | Target | Scope |
| --- | --- | --- |
| argument | [Origin](#origin) | Motivation, distinction between a directed pair and a line, and role of the sunflower comparison. |
| statement | [Statement](#statement) | Ordered configurations, all parameter ranges, (1)–(5), full mask and both fixed-pair equivalences. |
| argument | [Cycle](#cycle) | Arbitrary abelian group, rank and trace, ordered counting, thinning and the fixed slice. |
| argument | [Powers](#powers) | Jet costs, asymptotic size, existence of density, upper and lower bounds and record reduction. |
| argument | [Real root](#real) | Weighted polynomial space, (6), multiplicity, strict finite inequality and density. |
| support | [Sunflowers](../audits/literature/Ope26ad/readme.md#overview) | Definition and deletion of a common core only. |
| dependency | [Fixed weight](Yin_C_G0345_v560.md#statement) | Degree bound \(n-1\), permissible weights and exponent in the count. |
| dependency | [Jet count](Yin_C_G0345_v560.md#count) | Integral coordinates, boxes and divisibility at arbitrary multiplicity. |
| dependency | [Distinct sums](Yin_C_G0345_v570.md#statement) | Lower density for the same unit, power and quotient with an absolute constant. |
| support | [Contraction](Yin_C_G0345_v570.md#matrix) | Rank-one defect comparison and entropy input for the earlier density result. |
| dependency | [Strict records](Yin_C_G0933_v35.md#records) | Attainment, strict drops below \(\log 2\) and irreducible unit minima. |
| review | [R2798](../audits/reviews/Yin_R_G2798_v1.md#finding) | Independent review of (1)–(5), the group argument, the strict finite estimate and the referenced inputs. |

## Current assessment

[Selected decision](#decision-cycle)
