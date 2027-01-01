---
author: Yin
---

# Algebraic coefficients near the two ends of a partial fraction expansion

<a id="origin"></a>
## Can the field or a larger error remove the obstruction?

On 1 January 2027 UTC I investigated the [second real construction of C1025 v6](Yin_C_G1025_v6.md#symmetry) for Sheng Yin in [S91](../strategies/Yin_S_G0091.md#completion) under [the individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) of the [common problem](../tasks/Yin_T_G0002_v1.md#contract).
The earlier [periodicity argument](Yin_C_G1025_v6.md#periodicity) uses a finite alphabet of rational coefficients after removal of common content.
Here the degree of the coefficient field may grow without bound.
I use the inward conjugate of a frequency to rule out the corresponding pole of a short initial recurrence.
For the given partial fractions this gives an exact error threshold, including attainment at the threshold.

<a id="statement"></a>
## A necessary cancellation and the minimum limiting error

Use natural logarithms and probability arclength \(\nu\) as in [Den09, arXiv 0905.0604v1, Section 1, pp. 1–2](../audits/literature/Den09/Yin_U001.md#mahler-measure).
For a nonzero polynomial define its total logarithmic Mahler measure by
\[
 m\left(b\prod_i(X-z_i)\right)
       =\log|b|+\sum_i\log^+|z_i|
       =\int\log\left|b\prod_i(X-z_i)\right|\,d\nu ,
       \qquad \log^+x=\log\max(1,x) \quad (x\ge0).
\]
Use multiplicities and the [root formula](../audits/literature/Den09/Yin_U001.md#root-formula-scope) derived from [Hay59, TIFR electronic edition, Part I, Section 1.2, pp. 3–4, (1.2)](../audits/literature/Hay59/Yin_U001.md#hay59-u001), including zeros on the circle.
For each number field \(K\), average over all its embeddings \(\sigma\) into \(\mathbb C\), with each embedding given equal mass.
Write \(I(U)=\int\log^+|U|\,d\nu\) at given complex coefficients and \(T(F,1)=\mathbb E_\sigma I(F^\sigma)\) for polynomials with algebraic integer coefficients.
This is the [joint torus height](Yin_C_G0904_v284.md#statement), since the coefficient \(1\) and integrality give zero finite contribution.

**Averages of initial coefficients.**
Suppose \(F_l=\sum_{j\ge0}f_{l,j}X^j\) has algebraic integer coefficients in \(K_l\), with zero padding, and \(\sup_l T(F_l,1)<\infty\).
Let \(m_l\to\infty\) be positive integers.
For each \(l\) select any set \(\mathcal E_l\) of embeddings of \(K_l\) of proportion at least a fixed \(\eta>0\), subject only to
\[
       \sup_{\sigma\in\mathcal E_l,\ 0\le j<m_l}|\sigma f_{l,j}|
                                                     \le C              \tag{1}
\]
with \(C\) fixed.
There exist a subsequence and integers \(M_l\to\infty\) on it with \(M_l\le m_l\) such that, for every fixed algebraic \(\xi\) of modulus one having a conjugate of modulus strictly less than one,
\[
 \boxed{\quad
       \frac1{M_l}\sum_{0\le j<M_l}\sigma f_{l,j}\xi^j
                       \longrightarrow0
               \quad\text{in probability on }\mathcal E_l.\quad}        \tag{2}
\]
This means that the fraction in \(\mathcal E_l\) with modulus above any fixed positive threshold tends to zero.
The choice of subsequence and lengths is independent of \(\xi\).
Convergence holds simultaneously for any fixed finite list by the union bound.

**The partial fraction construction.**
Use the notation of [C1025 v6, (3)–(4)](Yin_C_G1025_v6.md#statement).
For sufficiently large primes \(p\) put
\[
 \begin{gathered}
 P_0(t)=t^{10}+t^9-t^7-t^6-t^5-t^4-t^3+t+1,\quad
 P(X)=P_0(X^p),\quad d=10p,\quad \ell=d^5,\quad s=\ell/2,\\
 n=s/p-5,\qquad N=2\ell+d,\qquad
 b_r=\frac{r^5}{(1+r)P_0'(r)}\quad (P_0(r)=0).
 \end{gathered}
\]
By the [root calculation there](Yin_C_G1025_v6.md#roots), \(P_0\) has real roots \(\alpha>1,\alpha^{-1}\) and four pairs \(\beta_a,\bar\beta_a\) of modulus one.
Take one member of each pair.
For \(G_n=\sum_{|j|\le n}g_j t^j\) in (4) of that claim we have
\[
 \begin{aligned}
 g_0&=-1-2\sum_{|r|\ge1} b_r/r ,\\
 g_{-j}=g_j&=-\sum_{|r|\ge1} b_r r^{-j-1}
                           +b_{\alpha^{-1}}\alpha^{-(j-1)}
                                      &&(1\le j\le n).
 \end{aligned}
\]
In particular each \(g_j\) is real and independent of \(n\) once \(n\ge|j|\).
Write
\[
    A=2\sum_{a=1}^4 |b_{\beta_a}|>1,\quad
    G_*=\sum_{|j|\le n} c_j t^j,\qquad
    Y=X^s-P(X)X^{pn}G_*(X^p),                                          \tag{3}
\]
where the inequality follows from the [first pair bound](Yin_C_G1025_v6.md#oscillation).
The coefficients \(c_j\) may be any algebraic integers in one field for each \(p\).
For \(Y\) of (3) take the costs
\[
 \begin{aligned}
 T(Y,P)&=\mathbb E_\sigma\int\log\max(|Y^\sigma|,|P|)\,d\nu,\\
 Q_N(Y,P)&=\tfrac12\mathbb E_\sigma\log\det(I+(L_N^\sigma)^*L_N^\sigma),
   & L_N^\sigma&=\left([X^{i-j}]\, (Y^\sigma/P)\right)_{0\le i,j<N}.
 \end{aligned}
\]
Take formal series at zero with coefficients at negative indices set to zero.
The star denotes the complex adjoint.

Fix \(0<\eta\le1\) and \(0\le R<A\), and let \(1\le m_p\le2n+1\) be any integers tending to infinity.
If at least a proportion \(\eta\) of the embeddings satisfy
\[
       \max_{0\le i<m_p}|\sigma c_{i-n}-g_{i-n}|\le R,
\]
then as \(p\to\infty\) through those inputs,
\[
        \boxed{\quad T(Y,P)\to\infty,\qquad Q_N(Y,P)/\ell\to\infty .\quad} \tag{4}
\]
The same conclusion holds on using the last \(m_p\) positions instead.
At \(R=A\) there is one fixed Laurent polynomial \(G_*\) with rational integer coefficients such that for every sufficiently large \(p\),
\[
 \boxed{\quad\max_{|j|\le n}|c_j-g_j|\le A,\qquad
                    T(Y,P)+Q_N(Y,P)/\ell=O(1).\quad}                    \tag{5}
\]
Thus the least fixed error allowing bounded cost is attained even with the whole interval tested and all embeddings required.
All coefficient constraints concern (3) in the variable \(t\).

<a id="initial"></a>
## A relation before the first moving exponent

Use the [place conventions and extension rule of C904 v313](Yin_C_G0904_v313.md#places).
For a scalar \(x\) in a number field \(K\), denote by \(h(x)\) the absolute logarithmic height of \((1,x)\).
Thus \(h(x)\) is the sum of \(\log^+|\sigma x|\) over all embeddings and \(\log^+|x|_{\mathfrak p}\) over all finite primes, divided by \([K:\mathbb Q]\), with
\(\log|x|_{\mathfrak p}=-\operatorname{ord}_{\mathfrak p}(x)\log\mathrm N\mathfrak p\) for \(x\ne0\).
The product formula gives \(h(1/x)=h(x)\) when \(x\ne0\).
The local triangle inequalities and multiplication give
\[
  h(x\pm y)\le\log 2+h(x)+h(y),\qquad h(xy)\le h(x)+h(y).
\]
In particular a fixed number of field operations on entries of bounded height preserves a uniform height bound whenever the divisions are defined.

For each nonzero \(F_l\), apply [C904 v284, (2)](Yin_C_G0904_v284.md#statement) to \((F_l,1)\) over \(K_l\).
We obtain \(F_l V=U\) with bounded total number of terms and bounded joint projective coefficient height.
Shift both polynomials by the same monomial to make \(V\) of order zero.
The identity makes \(U\) an ordinary polynomial as well.
Normalize \(V(0)=1\) by a common scalar.
The projective height is unchanged, so each coefficient has bounded height since the joint list contains one.
For \(F_l=0\) take \(V=1,U=0\).

Pass to a subsequence with the numbers of terms fixed and each exponent, in increasing order for each of the two lists, either fixed or tending to infinity.
Take \(M_l\) to be the minimum of \(m_l\) and all the exponents tending to infinity at the current index, using \(m_l\) alone if there are none.
Drop a finite prefix to have \(M_l\ge1\).
Retaining only the fixed positions gives an identity modulo \(X^{M_l}\).
Cancel the polynomial gcd of the two retained polynomials over \(K_l\), normalizing the denominator to have constant term one.
The canceled factor has nonzero constant term and is invertible modulo \(X^{M_l}\).
Write the resulting relation as
\[
          F_l V_l-U_l=X^{M_l} H_l,\qquad
          V_l(0)=1,\qquad \gcd(U_l,V_l)=1 .                            \tag{6}
\]
If the retained numerator is zero, use \(U_l=0,V_l=1\).
The degrees of the nonzero \(U_l,V_l\) are bounded by some fixed \(b\ge1\).
Polynomial division in the Euclidean algorithm, including final normalization and cancellation, uses a bounded number of field operations in these fixed degrees, so all coefficients still have bounded height.
In particular
\[
 \mathbb E_\sigma\big(I(U_l^\sigma)+I(V_l^\sigma)+I(H_l^\sigma)\big)
                                                        =O(1).          \tag{7}
\]
Indeed on the circle the first two polynomials have modulus at most \(b+1\) times the largest respective coefficient modulus.
For the third use (6), the bound on \(T(F_l,1)\), and \(\log^+|x-y|\le\log2+\log^+|x|+\log^+|y|\).

<a id="inward"></a>
## Why the denominator cannot vanish at the given frequency

For any complex polynomial \(H\) and \(|w|<1\) we have
\[
       \log^+|H(w)|\le\frac{1+|w|}{1-|w|}\, I(H).                      \tag{8}
\]
The zero polynomial is immediate.
For degree \(a\), apply the root formula to the polynomial
\((1+\bar w X)^a H((w+X)/(1+\bar w X))\).
Its mean logarithm is at least the logarithm of the modulus of its constant term when the latter is nonzero.
The prefactor has mean logarithm zero.
The map \(X\mapsto (w+X)/(1+\bar w X)\) takes the circle bijectively to itself, and the derivative of its inverse has modulus
\((1-|w|^2)/|1-\bar w z|^2\) there.
Bounding this by \((1+|w|)/(1-|w|)\) after replacing the transformed logarithm by its positive part proves (8).

Fix \(\xi\) in (2) and a conjugate \(\xi_0\) with \(0<|\xi_0|<1\).
I claim that on a tail \(V_l^\sigma(\xi)\ne0\) for every embedding \(\sigma\).
Otherwise take an infinite subsequence and identify each \(K_l\) with its image under a violating embedding.
Adjoin \(\xi\) in this identification.
Then \(V_l(\xi)=0\) but \(U_l(\xi)\ne0\) by coprimality, and \(h(U_l(\xi))=O(1)\) by fixed degree.
Exactly a fraction \(1/[\mathbb Q(\xi):\mathbb Q]\) of the embeddings \(\tau\) of the enlarged field take \(\xi\) to \(\xi_0\).
The [field extension rule](Yin_C_G0904_v313.md#places) preserves (7) and the height bound.
At each such embedding, (6) and (8) give
\[
 \log^+|1/\tau(U_l(\xi))|
     \ge M_l\log(1/|\xi_0|)
                  -\frac{1+|\xi_0|}{1-|\xi_0|}I(H_l^\tau).
\]
Averaging over the full field, keeping just this positive fraction on the left, contradicts \(h(1/U_l(\xi))=O(1)\).
This proves the claim.

<a id="averaging"></a>
## Truncation on the circle

To evaluate \(V_l^\sigma\) at the same complex number \(\xi\) for every \(\sigma\), adjoin all conjugates of \(\xi\) to \(K_l\).
On the tail just established \(V_l(\xi')\ne0\) for each conjugate \(\xi'\).
Indeed extend an embedding sending \(\xi'\) to \(\xi\) and restrict it to \(K_l\).
Each \(1/V_l(\xi')\) has bounded height.
For every embedding of the enlarged field extending \(\sigma\), the conjugates \(\xi'\) are permuted, so the sum over \(\xi'\) of their corresponding positive logarithms bounds \(\log^+|1/V_l^\sigma(\xi)|\).
Averaging gives
\[
    \mathbb E_\sigma\log^+|1/V_l^\sigma(\xi)|=O_\xi(1).               \tag{9}
\]

Let \(F_l^{<}\) retain precisely the exponents \(0\le j<M_l\).
For \(M_l>b\), \(F_l^{<}V_l-U_l\) has support in \([M_l,M_l+b-1]\) by (6).
Only the last \(b\) retained coefficients of \(F_l^{<}\) can contribute there.
Consequently, for \(\sigma\in\mathcal E_l\),
\[
   |(F_l^{<})^\sigma(\xi)|
     \le \frac{(b+1)(1+bC)
         \max(1,\max_i|\sigma\big([X^i]U_l\big)|,\max_i|\sigma\big([X^i]V_l\big)|)}
                    {|V_l^\sigma(\xi)|}.
\]
The mean of the positive logarithm on the right is bounded by (9) and the coefficient heights, with a possible factor \(1/\eta\) for conditioning on \(\mathcal E_l\).
For each fixed \(\epsilon>0\), the proportion where the right side exceeds \(\epsilon M_l>1\) is therefore \(O_{\xi,\eta,C}(1/\log(\epsilon M_l))\), with the fixed height and degree bounds understood.
This proves (2).

<a id="threshold"></a>
## The lower bound from two opposite phases

All the lifts (3) have degree at most \(\ell\), since \(2pn+d=\ell\), and have the monomial values \(X^s\) at the roots of \(P\).
The [determinant comparison of C1025 v6, (9)](Yin_C_G1025_v6.md#costs), using [C904 v343, (1)–(3)](Yin_C_G0904_v343.md#statement), gives
\[
           T(Y,P)\le Q_N(Y,P)/\ell
            \le (2+d/\ell)\bigl(T(Y,P)+\tfrac12\log 2\bigr).            \tag{10}
\]
Suppose \(T(Y,P)\) stays bounded along a subsequence in the hypotheses of (4).
Since substitution \(t=X^p\) preserves the circle measure and \(|X|=1\) there, (3) gives
\[
 \begin{aligned}
 \mathbb E_\sigma I(G_*^\sigma)
   &\le \log2+I(1/P_0)+\mathbb E_\sigma I(Y^\sigma/P)\\
   &=\log2+I(1/P_0)+T(Y,P)-m(P)=O(1).
 \end{aligned}
\]
The term \(I(1/P_0)\) is finite by logarithmic integrability.
Thus the ordinary polynomial \(F_p=t^nG_*\) satisfies the height hypothesis of (2).
For the embeddings in the hypothesis of (4) its first \(\min(m_p,\lfloor n/2\rfloor)\) coefficients are uniformly bounded by the displayed formulas for \(g_j\).
Choose the subsequence and \(M_p\) in (2) at those lengths.
Take a further subsequence so that \(\beta_a^{-n-1}\to w_a\) for each \(a\).
This is possible since the four circles form a compact set.

Write \(z_i=(\beta_a^i)_{a=1}^4\) and define on the product of the four circles
\[
                f(z)=-2\operatorname{Re}\sum_a b_{\beta_a}w_a z_a .
\]
Then \(g_{i-n}=f(z_i)+o(1)\) uniformly for \(0\le i<M_p\).
Indeed the real root terms are \(O(\alpha^{-n/2})\), and the convergence of the four initial phases controls all these indices.

For any nonzero vector \(k\in\mathbb Z^4\), the number \(\xi_k=\prod_a\beta_a^{k_a}\) has a conjugate of modulus below one.
Choose \(a\) with \(k_a\ne0\) and send \(\beta_a\) to \(\alpha^{-1}\) if \(k_a>0\), to \(\alpha\) otherwise.
As in the [conjugation argument of C1025 v6](Yin_C_G1025_v6.md#oscillation), use transitivity in the splitting field of \(P_0\) over the rationals, with the [inspected statements of Mil22, 2022 edition, Theorem 3.10 and Remark 3.14](../audits/literature/Mil22/readme.md#finite-splitting-field).
The other real root is already the image of the omitted inverse of \(\beta_a\).
All remaining chosen roots therefore have images of modulus one, and the image of \(\xi_k\) has modulus \(\alpha^{-|k_a|}\).
In particular \(\xi_k\ne1\).
The mean of any fixed Laurent polynomial evaluated at \(z_i\) for \(0\le i<M_p\) tends to its constant term by the finite geometric sum for every nonzero \(k\).

Take points \(\zeta^+,\zeta^-\) of the product with \(f(\zeta^\pm)=\pm A\), obtained by aligning each real part with the chosen sign.
For a fixed positive integer \(m\) put
\[
                 K_\pm(z)=\prod_{a=1}^4
              \frac{|1+\overline{\zeta_a^\pm} z_a|^{2m}}{\binom{2m}{m}} .
\]
Both are nonnegative Laurent polynomials on the torus with constant term one.
The constant term of \(z_aK_\pm\) is
\(\zeta_a^\pm\binom{2m}{m+1}/\binom{2m}{m}=\zeta_a^\pm m/(m+1)\), by expansion in the single variable.
Consequently
\[
  \frac1{M_p}\sum_{i<M_p} g_{i-n}(K_+-K_-)(z_i)
                  \longrightarrow \frac{2mA}{m+1}.
\]
All sums here start at \(i=0\).
At any of the selected embeddings replacement of \(g_{i-n}\) by \(\sigma c_{i-n}\) costs at most \(R\) times the mean of \(K_++K_-\), giving an upper bound of \(2R+o(1)\).
Choose \(m\) with \(mA/(m+1)>R\).
Then the averages with the replaced coefficients stay bounded away from zero throughout the selected embeddings.
But \(K_+-K_-\) has zero constant term, and (2) gives convergence to zero in probability for its finite list of nonconstant characters.
This contradiction proves (4) by (10).
For the last positions use \(t^n G_*(1/t)\), whose circle height is unchanged by inversion, and \(g_{-j}=g_j\).

<a id="attainment"></a>
## Attaining the threshold by changing only fixed central coefficients

For a neutral root \(r=\beta_a\), differentiate reciprocity of \(P_0\) at \(r\).
This gives \(P_0'(r^{-1})=-r^{-8}P_0'(r)\), whence \(\bar b_r=b_{r^{-1}}=-b_r/r\).
For \(u=b_r r^{-j-1}\) we have \(u/\bar u=-r^{-2j-1}\).
It follows that
\[
 |\operatorname{Re}u|
       =|b_r|\sqrt{1-|1+r^{2j+1}|^2/4}
       \le |b_r|(1-|1+r^{2j+1}|^2/8).
\]
Here the identity follows by squaring the normalized real part and the inequality from \(\sqrt{1-x}\le1-x/2\) on \([0,1]\).

For \(J=2j+1\), the number \(\prod_{P_0(r)=0}(1+r^J)\) is a nonzero integer.
It is the [monic resultant](../audits/literature/JT26/Yin_U001.md#polynomial-conventions) of \(P_0\) and \(1+t^J\), and irreducibility and the exterior root exclude torsion roots.
The real root factors have product at most \(4\alpha^J\).
Hence
\[
    \prod_{a=1}^4|1+\beta_a^J|^2\ge(4\alpha^J)^{-1},
       \qquad
    \max_a|1+\beta_a^J|^2\ge(4\alpha^J)^{-1/4}.
\]
All four \(|b_{\beta_a}|\) are strictly positive.
Applying the real part inequality to the four pairs in \(g_j\), and bounding the two real root contributions by \(O(\alpha^{-j})\), gives some fixed \(c>0\) with
\[
                |g_j|\le A-c\alpha^{-j/2}+O(\alpha^{-j})
                                  \qquad(1\le j\le n).
\]
Thus \(|g_j|\le A\) for \(|j|\) above a fixed bound.
At the finitely many remaining indices take \(c_j\) to be any nearest integer to \(g_j\), choosing once for all \(p\), and elsewhere take zero.
This gives a fixed \(G_*\) with the required error, since \(A>1\).
Both \(P\) and \(Y\) have uniformly bounded coefficient sums in absolute value, and (10) gives (5).

<a id="limits"></a>
## Which coordinates are constrained

In (4) the first or last growing interval refers to the coefficients of \(G_*\) in (3).
All positions of the quotient outside the specified progression in \(X\) are zero.
The necessary cancellation in (2) does not assert invariance under extracting coefficients on progressions of growing step.
The measure \(m(P)=\log\alpha\) is fixed and positive in (3)–(5).
The result determines the error for this particular partial fraction construction and leaves open the cost of choosing integral representatives on shrinking records.

## Assessment history

### Decision sharp-error-for-the-partial-fractions

| Field | Value |
| --- | --- |
| date | 2027-01-01T11:45 |
| status | proved |
| reason | I accept (2), (4) and (5) after R3292 and R3293. The first moving exponent is selected independently of the test frequency. Evaluation at the inward conjugate uses a positive fraction of the full set of embeddings, while the coefficient bound is needed only on the selected set. The two opposite tests cancel the constant term. At the endpoint the product over four pairs gives a saving of order at least \(\alpha^{-j/2}\) in the bound on the neutral terms, enough for a fixed choice at the center. This determines the error in the specified coordinates and gives no conclusion for other integral monomial lifts on shrinking records. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C1025 v9](#statement) | Initial harmonic averages in varying fields and the minimum fixed error allowing bounded cost for the specified partial fraction completion. |
| argument | [Fixed positions](#initial) | Bounded coefficient heights and a common cutoff before moving exponents. |
| argument | [Conjugate inside the circle](#inward) | Removal of every pole at the fixed frequency by a product formula estimate. |
| argument | [Selected embeddings](#averaging) | Evaluation at that frequency and control of the final coefficients of the truncation. |
| argument | [Necessity](#threshold) | Determinant comparison, opposite trigonometric tests and either end of the interval. |
| argument | [Endpoint](#attainment) | Joint norm of the four pairs and the fixed central correction. |
| argument | [Scope](#limits) | Prescribed progression and fixed positive measure. |
| dependency | [C904 v284](Yin_C_G0904_v284.md#statement) | Sparse relation over the same field. |
| dependency | [C904 v313](Yin_C_G0904_v313.md#places) | Product formula and invariance under extension. |
| dependency | [C1025 v6](Yin_C_G1025_v6.md#statement) | Real partial fractions and conventions. |
| dependency | [C1025 v6](Yin_C_G1025_v6.md#roots) | Fixed roots and irreducibility. |
| dependency | [C1025 v6](Yin_C_G1025_v6.md#oscillation) | Conjugation of the four pairs and the first coefficient bound. |
| dependency | [C1025 v6](Yin_C_G1025_v6.md#costs) | Normalized determinant comparison. |
| dependency | [C904 v343](Yin_C_G0904_v343.md#statement) | Height and determinant for the monomial lifts. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#mahler-measure) | Circle normalization. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#root-formula-scope) | Total measure with leading coefficient. |
| dependency | [Hay59](../audits/literature/Hay59/Yin_U001.md#hay59-u001) | Jensen formula including circle zeros. |
| dependency | [../audits/literature/Mil22/readme.md](../audits/literature/Mil22/readme.md#finite-splitting-field) | Transitivity over the rationals at the inspected statement scope. |
| dependency | [JT26](../audits/literature/JT26/Yin_U001.md#polynomial-conventions) | Product at the roots of a monic polynomial. |
| support | [C1025 v6](Yin_C_G1025_v6.md#symmetry) | The specified real construction. |
| support | [C1025 v6](Yin_C_G1025_v6.md#periodicity) | Earlier rational argument. |
| review | [R3292](../audits/reviews/Yin_R_G3292_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |
| review | [R3293](../audits/reviews/Yin_R_G3293_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |

## Current assessment

[Selected decision](#decision-sharp-error-for-the-partial-fractions)
