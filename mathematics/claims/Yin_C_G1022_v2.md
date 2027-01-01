---
author: Yin
---

# Two close initial coefficients in odd degree force a critical value cost

<a id="origin"></a>
## Allowing all the later indices to divide the degree

I developed this argument on 1 January 2027 UTC for Sheng Yin in [the critical value construction](../strategies/Yin_S_G0086.md#mechanism) under [the individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) of the [common problem](../tasks/Yin_T_G0002_v1.md#contract).
The [single mixed coefficient obstruction](Yin_C_G1022_v1.md#mixed) uses a restriction on the common divisor of the degree and the index \(2d+e\).
I allow the degree to be a multiple of all the relevant odd indices at once.
The test uses the area inequality first for many consecutive powers and then for a specific choice of ten powers.
The first comparison fixes the coefficients needed in the second.

<a id="statement"></a>
## A uniform estimate in terms of the relative separation

Let
\[
 F(X)=X^n+\sum_{j=2}^n A_j X^{n-j}
\]
be monic integral of odd degree \(n\), with at least two nonzero \(A_j\).
Let \(d<e\) be the first two indices of nonzero \(A_j\).
Set
\[
       m=(d+e)/2,\qquad a=(e-d)/2,\qquad t=a/m.
\]
Use the [complete critical value output](Yin_C_G1022_v1.md#statement) with positive primitive leading coefficient after elimination and reciprocal lifting.
Denote its total logarithmic Mahler measure by \(\mu(F)\).
Use [natural logarithms and probability arclength](../audits/literature/Den09/Yin_U001.md#mahler-measure) and the [one variable root formula](../audits/literature/Den09/Yin_U001.md#root-formula-scope).
In particular with \(b\) the positive content of \(F'\),
\[
 \mu(F)=n\log(n/b)+\sum_{F'(c)=0}\rho(F(c)),\qquad
                  \rho(y)=\log\max_{z+z^{-1}=y}|z| ,
\]
counting multiplicities.

There are absolute \(c_0,c_1,\epsilon>0\) such that
\[
 \boxed{\quad 0<t<\epsilon \quad\Longrightarrow\quad
                    \mu(F)\ge c_0\,\frac n m\,t^2,\qquad
                    \mu(F)\ge c_1 .\quad}                             \tag{1}
\]
No coprimality or divisibility hypothesis is imposed on the indices.
The bound concerns the entire output.
The assertion excludes zero measure as well in this range.

It suffices to rule out sequences with \(t\to0\) for which either \(\mu(F)\to0\) or \(\mu(F)m/n=o(t^2)\).
Indeed failure of either uniform estimate would give such a sequence by taking the proposed constants and the cutoff to zero.
Both cases imply \(\mu(F)m/n\to0\).
We argue throughout on such a sequence and pass to subsequences freely.
Here \(d\to\infty\), \(e/d\to1\), and by [the content formula and coefficient divisibility](Yin_C_G1022_v1.md#content), eventually \(b=n\) and \(jA_j/n\in\mathbb Z\).
Extend \(A_j\) by zero beyond the degree.

<a id="operator"></a>
## The coefficient matrix for simultaneous powers

Use the [inverse branch](Yin_C_G1022_v1.md#branch) with \(R=\exp(\mu(F)/n)\),
\[
      F(\psi(w))=w^n+w^{-n},\qquad \psi(w)=w+O(w^{-1})
                        \quad(|w|>R).
\]
Its inverse near infinity is denoted by \(\phi\).
Write
\[
       L=\frac1n\log(F(X)/X^n)=\sum_{j\ge1} L_j X^{-j},
 \qquad A(h,j)=[X^{-j}]\exp(hL).
\]
All \(jL_j\) are integers.
Indeed \(XF'/(nF)\) has integral series at infinity by monic division, and equals \(1-\sum j L_j X^{-j}\).
Also \(\phi(X)=X\exp(L)(1+O(X^{-2n}))\), since \(F(X)=\phi(X)^n+\phi(X)^{-n}\).

For positive \(h\) take the polynomial part \(T_h\) of \(\phi^h\).
It satisfies
\[
              T_h(\psi(w))=w^h+\sum_{k\ge1} c_{hk} w^{-k}.
\]
The following finite matrix and row bounds hold for any finite choices of the positive indices,
\[
  \left\|\left(\sqrt{k/h}\, c_{hk} R^{-h-k}\right)_{h,k}\right\|\le1,
       \qquad \sum_{k\ge1} (k/h)|c_{hk}|^2 R^{-2h-2k}\le1.              \tag{2}
\]
The norm is the Euclidean operator norm.
Apply [the weighted area inequality](Yin_C_G1022_v1.md#area) to \(\sum_h u_h T_h\), with finitely many complex \(u_h\).
In the notation of the [annular area comparison](../audits/literature/Hay59/readme.md#area), the sum of \(k|\sum_h u_h c_{hk}|^2 R^{-2k}\) is at most \(\sum_h h|u_h|^2 R^{2h}\).
One can first take a radius above \(R\) and keep finitely many negative powers before passing to the limit.
This proves (2), since the coefficient matrix and its transpose have the same norm.

For \(h+k<2n\) we have
\[
         k c_{hk}=-\sum_{r=1}^h r A(h,h-r) A(k,k+r).                    \tag{3}
\]
Indeed \(k c_{hk}\) is the negative of the coefficient at \(w^{-1}\) in \(w^k T_h'(\psi(w))\psi'(w)\).
Change variables to \(X=\psi(w)\), using [the Laurent coefficient change](Yin_C_G1022_v1.md#change), and expand \(T_h'\) in the coefficient at \(X^{-1}\) of \(\phi(X)^k T_h'(X)\).
All terms needed in \(\phi\) precede the correction of index \(2n\).
In particular for \(h\le d\),
\[
                         c_{hk}=-(h/k)A(k,h+k).                         \tag{4}
\]

<a id="first"></a>
## Four contributions and at most one intervening coefficient

Take \(h=\lfloor d/2\rfloor\) in (2).
For \(j=d,e\), the respective contributions with \(k=j-h\) are
\[
       \frac{h(j-h)}{j^2}\left(\frac{j A_j}{n}\right)^2 R^{-2j}.
\]
Indeed \(e<2d\) eventually so only the linear term in the exponential contributes at these indices.
Both factors outside the squares tend to \(1/4\).
The two nonzero integers in the squares must therefore have modulus one.
Consequently \(d,e\) divide \(n\) and are odd.
Define signs \(\alpha,\beta\in\{1,-1\}\) by
\[
                   L_d=-\alpha/d,\qquad L_e=-\beta/e.
\]
Writing \(g=\gcd(d,e)\) we have \(g\le e-d=o(d)\) and \(n\ge de/g\), so \(n/m\to\infty\).
All uses of (3) and (4) below with indices bounded by a fixed multiple of \(m\) are therefore valid on a tail.

For the next two terms set
\[
          l=d L_{2d},\qquad B=m L_{d+e}/(\alpha\beta).
\]
We have \(l\in\mathbb Z+1/2\) since \(d A_{2d}/n\) is integral by oddness of \(n\) and the quadratic correction is \(-n/(2d)\).
Also \(B\in\mathbb Z\).
Here \(m A_{d+e}/n\) is integral and \(mn/(de)\) is integral since \(g\mid m\) and \(de/g\mid n\).
At \(2d\) only the pair \(d,d\) contributes to the quadratic terms and at \(d+e\) only \(d,e\) in either order contributes.
Thus the two summands in (2) at these indices are
\[
 \frac{h(2d-h)}{d^2}\left(l+\frac{2d-h}{2d}\right)^2R^{-4d},\qquad
 \frac{h(2m-h)}{m^2}\left(B+\frac{m(2m-h)}{de}\right)^2R^{-4m}.
\]
Their prefactors tend to \(3/4\), so \(l,B\) stay bounded.
As in [the four term estimate](Yin_C_G1022_v1.md#nearby) this gives
\[
       \frac12+\frac34\big((l+3/4)^2+(B+3/2)^2\big)\le1+o(1).
\]
Hence \(l=-1/2\) and \(B\in\{-1,-2\}\) eventually.
The four contributions total \(47/64+o(1)\).
Any other index \(e<j<2d\) with \(L_j\ne0\) uses at least \(3/16-o(1)\), by the same calculation as for \(d,e\) and integrality of \(jL_j\).
Thus there is at most one such \(j\), with \(|jL_j|=1\) if present.

<a id="windows"></a>
## Consecutive powers fix the first mixed term

Here is the consequence of (2) we use repeatedly.
Take \(M\to\infty\), \(M=o(d)\) and restrict the row index \(h\) to \(M\) consecutive integers starting at \(\lfloor d/2\rfloor\).
Suppose we select one or several separated groups of sums \(j=h+k\), each group of diameter \(o(M)\), with centers differing by more than \(3M\).
Assume in the range of distance \(2M\) from each center the only possibly nonzero matrix entries are at the specified sums, of bounded count, and there the entries equal \(b_j+o(1)\) uniformly, with \(b_j\) bounded.
We will have \(j\ge d\) so the required \(k\) are positive.
Then for every \(|\xi|=1\), even varying with the sequence,
\[
              \sum_{\text{groups }I}
                   \left|\sum_{j\in I} b_j \xi^j\right|^2
                         \le1+o(1).                                    \tag{5}
\]
Indeed use the unit vector with entries \(M^{-1/2}\xi^h\) on the selected rows.
For each group take all \(k\) for which \(j-k\) is in this window for every \(j\) in the group.
There are \(M-o(M)\) such consecutive columns, disjoint between groups.
Their output components are \(M^{-1/2}\xi^{-k}(\sum b_j\xi^j+o(1))\).
All other columns can be discarded in the squared norm.
This proves (5).

Suppose an index \(f\) with \(e<f<2d\) and \(L_f\ne0\) occurs on a subsequence.
Pass to a further subsequence where \(f/d\) has a limit.
If \(f/d\to1\), take one group \(d,e,f\) with \(f-d=o(M)\).
By (4) and \(|fL_f|=1\) its entries up to \(o(1)\) are three signed halves.
Their trigonometric sum has maximum modulus at least \(\sqrt5/2\).
For \(f-e\ne e-d\) the three positive differences are distinct, so the sum with signs and coefficients of modulus one has mean square three and fourth moment fifteen by orthogonality.
Its squared maximum is therefore at least five.
If the differences coincide, absorb the first two signs and the initial power to reduce to \(1+z\pm z^2\) on the circle, using \(z=1\) or \(z=i\).
Both cases contradict (5).
If \(1<\lim f/d<2\), use one group \(d,e\) and another \(f\), taking \(e-d=o(M)\).
At \(d,e\) the entries are \(\alpha/2,\beta/2\) up to \(o(1)\), and at \(f\) the modulus has a positive limit by (4).
Choose \(\xi^{e-d}=\alpha\beta\).
The first group already gives one, another contradiction.
It follows that any such extra index must satisfy \(f/d\to2\) whenever present.

We now examine all sums \(j=2d+o(d)\).
Along the sequence, there are eventually no other nonzero \(L_j\) with \(j/d\) near one except those at \(d,e\).
More explicitly, even one such further index on a subsequence with \(j/d\to1\) would give the excluded first case.
Thus at \(j=2d+o(d)\) the only possible nonlinear contributions in the exponential come from \(d,d\), \(d,e\) or \(e,e\).
In particular \(e L_{2e}\in\mathbb Z+1/2\) as for \(2d\).
At the row \(\lfloor d/2\rfloor\) the term for \(2e\) tends to \((3/4)(eL_{2e}+3/4)^2\) up to \(o(1)\), after first using (2) to bound \(e L_{2e}\).
The remaining allowance \(17/64+o(1)\) forces \(eL_{2e}=-1/2\).
After this term the allowance is \(14/64+o(1)\).
Any further nonzero \(L_j\) at \(j=2d+o(d)\) would cost \((3/16+o(1))|jL_j|^2\).
Consequently at most one such additional index can occur, and then \(|jL_j|=1\).

For precision about the windows, pass to a subsequence on which the nearest and second nearest additional nonzero indices to \(2d\), excluding \(2d,2m,2e\), have limiting distances divided by \(d\) in \([0,+\infty]\), using infinity for absence.
The second limit is positive by the preceding calculation.
Include the nearest index if its limit is zero.
Thus \(M=o(d)\) can be taken so large that \(e-d=o(M)\) and any included distance is \(o(M)\), while the other distances exceed \(2M\).
Apply (5) with groups around \(d\) and \(2d\).
The first group again gives one when \(\xi^{e-d}=\alpha\beta\).
At the second group, divide the sum by \(-\sqrt{3/4}\,\xi^{2d}\).
By (4), the three terms at \(2d,2m,2e\) become, up to \(o(1)\),
\[
                \frac14,\qquad B+\frac32,\qquad\frac14 .
\]
Here the sign \(\alpha\beta\) in the middle coefficient has cancelled with \(\xi^{e-d}\).
An additional term would have modulus tending to \(1/2\).
The sum of the three displayed terms is either one or zero, so the entire second group can tend to zero only if there is no such term and \(B=-2\).
This reasoning rules out a further index with relative distance tending to zero on any subsequence, and in particular excludes any remaining \(f\) below \(2d\).

We have obtained the first coefficients through \(2e\) without restrictions on the prime divisors of the odd number \(n\),
\[
 \begin{aligned}
 L_d&=-\alpha/d,& L_e&=-\beta/e,\\
 L_{2d}&=-1/(2d),& L_{d+e}&=-4\alpha\beta/(d+e),&
 L_{2e}&=-1/(2e).
 \end{aligned}                                                         \tag{6}
\]
All others through this range are zero.

<a id="scale"></a>
## The degree already supplies the required precision

Since \(mL_{d+e}=-2\alpha\beta\), the actual coefficient is
\[
             A_{d+e}=\alpha\beta\left(-2n/m+n^2/(de)\right).
\]
Here \(n^2/(de)\) is integral and hence \(m\mid 2n\).
The three integers \(d/g,e/g,m/g\) are pairwise coprime, since \(d/g,e/g\) are odd and coprime and \(m/g\) is their half sum.
All three divide \(2n/g\).
Thus
\[
            \frac m n\le\frac{2g^2}{de}\ll t^2 ,
\]
using \(g\le e-d\).
In either case of the contradiction assumption this yields
\[
                \log R=\mu(F)/n=o(t^2/m).                              \tag{7}
\]

<a id="forcing"></a>
## Determining later coefficients from one row

Define a comparison series
\[
  L^*(X)=-\sum_{\substack{i,j\ge0\\i+j>0}}
      \binom{i+j}{i}^{\!2}\frac{\alpha^i\beta^j}{id+je}\,X^{-id-je}.
                                                                         \tag{8}
\]
We claim that \(L\) agrees with \(L^*\) through index \(6m+2a\) eventually.
By (6) the agreement holds through \(2e\).
At row \(h=d\), column \(k=e\), formula (4) gives
\[
       c_{de}=\alpha\beta(2d/m-1).
\]
Its term in the row bound (2) tends to one.
Thus \(c_{d,J-d}=o(1)\) uniformly for \(2e<J\le 6m+2a\), since the weights are bounded below in this range.

For the comparison series and \(k=J-d\), we have uniformly in the same range
\[
                      [X^{-J}]\exp(k L^*)=o(1).                         \tag{9}
\]
Only sums \(J=id+je\) can occur, with \(3\le r=i+j\le6\) for large \(d\).
Indeed \(7d>6m+2a\) on a tail.
The representation of such an index by a pair of nonnegative integers is unique since the intervals \([rd,re]\) are disjoint for \(r\le6\) and within each interval the sums are strictly ordered.
For fixed \(i,j\), the coefficient up to the factor \(\alpha^i\beta^j\) therefore tends to
\[
    [x^i y^j]\exp\!\left(-(r-1)
         \sum_{\substack{p,q\ge0\\p+q>0}}
             \binom{p+q}{p}^{\!2}\frac{x^p y^q}{p+q}\right).
\]
This follows term by term in a finite expansion from \(k/m\to r-1\).
The limit is zero, as the following formal calculation shows.

Let \(C=C(x,y)\) be the series with constant term one and \(C+xy/C=1-x-y\).
The equation determines it recursively by degree.
Taking the constant term in \(z\) of
\(\log(1-(1+z)(x+y/z))\) gives the negative sum inside the last exponential before multiplication by \(r-1\).
Indeed the coefficient of \(x^p y^q\) uses the binomial coefficient once in expanding \((x+y/z)^{p+q}\) and once from \((1+z)^{p+q}\).
On the other hand
\[
       1-(1+z)(x+y/z)=C(1-xz/C)(1-y/(zC)).
\]
The two logarithms of the binomials have zero constant term in \(z\), so the negative sum equals \(\log C\).
The desired coefficient is the coefficient of \(x^i y^j\) in \(C^{r-1}\).
Put \(W=X C(x/X,y/X)\), so \(X=W+x+y+xy/W\).
The entire homogeneous component of degree \(r\) is
\[
 [X^{-1}]W^{r-1}=[W^{-1}]W^{r-1}(1-xy/W^2)=0\qquad (r\ge3)
\]
by the same change of differential as in (3).
This proves (9).

If \(J\) is the first differing index through \(6m+2a\), then the difference at \(X^{-J}\) between \(\exp(kL)\) and \(\exp(kL^*)\) is exactly \(k(L_J-L^*_J)\).
By (4), the small entries of row \(d\) and (9), this difference is \(o(1)\).
But \(JL_J,JL^*_J\) are integers, and \(k/J\) stays bounded below.
This contradiction proves the claim without any hypothesis about the common divisor of \(n\) and later indices.

<a id="form"></a>
## The finite quadratic form

Take the following ten rows and the same columns.
For a row labeled by \((j,p)\) set \(H=j+pt\) and \(h=mH=jm+pa\), a positive integer.
The columns use the same rule with \(K\) and \(k\).
They are distinct on a tail.

| \(j\) | \(p\) | \(v\) | \(u\) |
| --- | --- | --- | --- |
| 0 | 2 | 8 | 0 |
| 0 | 4 | -1 | 0 |
| 1 | -1 | 2 | 27 |
| 1 | 1 | 2 | 0 |
| 2 | -4 | 0 | -4 |
| 2 | -2 | 2 | -2 |
| 2 | 0 | -5 | 0 |
| 2 | 2 | 2 | 0 |
| 3 | -1 | 1 | 13 |
| 3 | 1 | 1 | 0 |

All sums \(h+k\) here are at most \(6m+2a\).
We may compute their entries in (3) using (8) with \(\alpha=\beta=1\), without changing the norm of the matrix in (2).
To see this take complex square roots \(s_\alpha,s_\beta\) of the two signs and multiply the row and column of label \((j,p)\) by the unit scalar \(s_\alpha^{j-p}s_\beta^{j+p}\).
For row \((j,p)\) and column \((l,q)\) every term contributing in (3) uses indices with total \(h+k=Id+Je\).
The uniqueness of the constant and linear parts for small \(t>0\) gives \(I+J=j+l,\ J-I=p+q\).
Indeed the possible integer pairs in these comparisons lie in a fixed finite set and distinct linear functions of \(t\) are unequal for all sufficiently small \(t>0\).
Thus the product of the multipliers restores exactly the sign \(\alpha^I\beta^J\).
Left and right multiplication by unitary diagonal matrices preserve the norm.

Now compute with positive signs.
For arbitrary real \(y_H\), apply (2) on both sides of the matrix to the vector with entries \(\sqrt{H} R^h y_H\).
The upper bound by its squared norm gives, after (3),
\[
  0\le \sum_H H R^{2h} y_H^2
       +\sum_{H,K} y_H y_K
           \sum_{r=1}^{h}\frac r m A(h,h-r) A(k,k+r).                 \tag{10}
\]
Indeed the entry after multiplying by \(\sqrt{HK}\) and removing \(R^{-h-k}\) is \((k/m)c_{hk}\).
Here \(A\) is calculated with the comparison series and positive signs.

To evaluate the second sum it is convenient to use exponents divided by \(m\).
Define
\[
 \begin{aligned}
 \mathcal L&=-\sum_{\substack{i,k\ge0\\1\le i+k\le6}}
       \binom{i+k}{i}^{\!2}\,
          \frac{X^{-(i+k)-(k-i)t}}{i+k+(k-i)t},\\
 \mathcal P&=\sum_H y_H X^H\exp(H\mathcal L),\qquad
                   \mathcal P_r=[X^r]\mathcal P.
 \end{aligned}
\]
Exponents are represented by their constant and linear parts and compared in this order.
The second term of (10) is exactly \(\sum_{r>0} r\mathcal P_r\mathcal P_{-r}\) with \(r\) now in the divided scale.
In fact the two coefficients in (10) come from powers \(r/m\) and \(-r/m\) in the two series for \(H,K\).
All contributing losses of exponent have integer parts totaling \(j+l\le6\), since larger totals would already exceed the allowed sum before division.
Thus only finitely many exponent comparisons are needed and the order by pairs is valid eventually.
The factors of \(m\) in \(hL^*\) cancel with the denominators after division of exponents.

<a id="sign"></a>
## The sign at second order

Take \(y_H=v+ut\) from the table.
We give the coefficient calculation through order two.
Work modulo \(t^3\), replacing \(1/(b+ct)\) for \(b>0\) by \(b^{-1}-cb^{-2}t+c^2b^{-3}t^2\).
Denote the coefficient of \(\mathcal L\) for a loss \((b,c)\) by \(L(b,c)\), assigning zero for missing entries.
For each of the ten \(H\), start with \(E_H(0,0)=1\) and take all other coefficients with first index zero to be zero.
One can use
\[
 E_H(B,C)=\frac{H}{B}
       \sum_{b=1}^{B}\sum_{c=-b}^{b} bL(b,c) E_H(B-b,C-c)
                      \qquad(1\le B\le6).
\]
This is differentiation of the formal exponential in a variable recording the first index.
Take \(E_H(B,C)=0\) for \(B<0\), \(B>6\) or \(|C|>B\) in this calculation.
Thus \(P(b,c)=\sum_{H=j+pt} y_H E_H(j-b,p-c)\) gives the required coefficients of \(\mathcal P\).
In the row labeled \(b\) below sum \((b+ct)P(b,c)P(-b,-c)\) over \(-10\le c\le10\) with \(b+ct>0\).
The range suffices since \(|p|\le4\) and the loss uses at most six.

| Contribution | Constant | Linear | Quadratic |
| --- | --- | --- | --- |
| \(\sum_H H y_H^2\) | \(80\) | \(302\) | \(1158\) |
| \(b=0\) | \(0\) | \(0\) | \(1384/3\) |
| \(b=1\) | \(-56\) | \(-808\) | \(-2518\) |
| \(b=2\) | \(-6\) | \(1130\) | \(11050/3\) |
| \(b=3\) | \(-18\) | \(-624\) | \(-41776/15\) |
| Sum | \(0\) | \(0\) | \(-2/5\) |

[The exact rational check in J224](../computations/programs/Yin_J_G0224/readme.md#statement) gives these entries by expanding successive powers divided by factorials.
All coefficient functions in this calculation are analytic near zero, since the nonconstant divisions use denominators with positive constant term.
By (7) each \(R^{2h}=1+o(t^2)\).
The right side of (10) therefore equals \(-2t^2/5+o(t^2)\), strictly negative on a tail.
This contradiction proves both assertions of (1).

The use of odd degree in the two discrete sets for \(l\) and \(B\) matters in fixing the mixed coefficients.
The argument leaves open even degree in general and odd degree with separated initial indices.
It supplies neither a representation by critical values of all shrinking polynomials nor an estimate on a single selected factor of this output.

## Assessment history

### Decision two-close-indices

| Field | Value |
| --- | --- |
| date | 2027-01-01T03:57 |
| status | proved |
| reason | I accept (1) after R3154 and R3155. The consecutive rows exclude intervening terms and force the mixed coefficient with its sign. The row at the first index then determines every coefficient used by the final quadratic form. Both reviews reproduced the negative coefficient in J224. The new comparison with BS16, p. 2, (1.1) through (1.3), resolves the attribution of (2) as the strong Grunsky inequality at the indicated normalization. The proof derives it directly. Both bounds concern the entire output in odd degree. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C1022 v2](#statement) | The two positive bounds for sufficiently close first indices in odd degree with no common divisor restriction. |
| argument | [Simultaneous area inequality](#operator) | The matrix and the change of variable for its coefficients. |
| argument | [First indices](#first) | The arithmetic restrictions and four contributions to one row. |
| argument | [Consecutive rows](#windows) | The two coherent sums and exclusion of every additional nearby term. |
| argument | [Degree bound](#scale) | The resulting estimate on the admissible radius. |
| argument | [Forced coefficients](#forcing) | The comparison series through the entire range used by the ten powers. |
| argument | [Quadratic form](#form) | Removal of signs by unitary matrices and the finite Laurent products. |
| argument | [Second order term](#sign) | The exact ten powers and the contradiction. |
| dependency | [C1022 v1](Yin_C_G1022_v1.md#statement) | The complete critical value construction. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#mahler-measure) | The logarithmic integral. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#root-formula-scope) | The root formula. |
| dependency | [C1022 v1](Yin_C_G1022_v1.md#content) | Exact leading cost and divisibilities. |
| dependency | [C1022 v1](Yin_C_G1022_v1.md#branch) | The exterior inverse. |
| dependency | [C1022 v1](Yin_C_G1022_v1.md#area) | The area integral for all polynomial weights. |
| dependency | [C1022 v1](Yin_C_G1022_v1.md#change) | Differential substitution at infinity. |
| dependency | [C1022 v1](Yin_C_G1022_v1.md#nearby) | The four term calculation with the hypotheses checked here. |
| dependency | [J224](../computations/programs/Yin_J_G0224/readme.md#statement) | The exact rational check of the table. |
| support | [C1022 v1](Yin_C_G1022_v1.md#mixed) | The earlier restriction at a single later index. |
| support | [Hay59](../audits/literature/Hay59/readme.md#area) | Area comparison. |
| support | [BS16](../audits/literature/BS16/readme.md#grunsky) | The strong Grunsky inequality and the same scaling in the Faber polynomial basis. |
| review | [R3154](../audits/reviews/Yin_R_G3154_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |
| review | [R3155](../audits/reviews/Yin_R_G3155_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |

## Current assessment

[Selected decision](#decision-two-close-indices)
