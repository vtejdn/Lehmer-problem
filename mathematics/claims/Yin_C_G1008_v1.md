---
author: Yin
---

# The minimum number of expanding eigenvalues in a product with an adjugate

<a id="origin"></a>
## Can a large multiplicity lower the total logarithmic measure?

On 31 December 2026 UTC I proposed this construction as a strategy delegate for Sheng Yin and developed the following argument under the [individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) of the [common Lehmer contract](../tasks/Yin_T_G0002_v1.md#contract).
The [affine group calculation in C938 v2](Yin_C_G0938_v2.md#affine) illustrates the occurrence of a repeated polynomial in a characteristic polynomial.
Here the adjugate forces a power of an integral polynomial in the determinant at every point of the circle.
The aim is to bound the number of expanding eigenvalues at each point while keeping their moduli bounded.
The exact limit below measures how much freedom this construction gives when the polynomial is already specified.

<a id="statement"></a>
## Determinants, pairings and the optimal count

Use probability arclength \(\nu\) on \(\mathbb T\), natural logarithms and \(\log^+x=\log\max(1,x)\) for \(x\ge0\).
For \(F(z)=c\prod_j(z-\alpha_j)\ne0\) use the [total logarithmic Mahler measure of Den09, arXiv v1, §1, pp. 1–2](../audits/literature/Den09/Yin_U001.md#mahler-measure)
\[
                 m(F)=\log|c|+\sum_j\log^+|\alpha_j|
                     =\int_{\mathbb T}\log|F|\,d\nu .
\]
The circle formula uses [Hay59, TIFR electronic edition, Part I, §1.2, (1.2)](../audits/literature/Hay59/Yin_U001.md#hay59-u001), including the integrable logarithms at circle zeros.
Use \(\log 0=-\infty\) and remove a monomial from a nonzero Laurent polynomial before applying the formula.
Count all roots and eigenvalues with algebraic multiplicity.

Let \(k\ge1\) be an integer and let \(B,Q\) be \((k+1)\)-by-\((k+1)\) matrices over \(\mathbb Z[z]\) such that
\[
 P=\det B,\qquad P(0)=1,\qquad P(1)<0,\qquad
 \det Q=\pm C,\qquad A=Q\operatorname{adj}B,                         \tag{1}
\]
where \(C\) is a product of monic cyclotomic polynomials, with arbitrary multiplicities and with \(C=1\) allowed.
Set \(d=\deg P\), \(\mu=m(P)\) and \(N=kd+\deg C\).
For each \(z\in\mathbb T\) let \(\Lambda(z)\) be the full list of roots in \(Y\) of
\[
                      \chi(z,Y)=\det(YI_{k+1}-A(z)).
\]
Define
\[
 \begin{split}
 b&=\sup_{z\in\mathbb T}\#\{\lambda\in\Lambda(z)\mid |\lambda|>1\},\\
 E&=\int_{\mathbb T}\sum_{\lambda\in\Lambda(z)}\log^+|\lambda|\,d\nu(z).
 \end{split}
\]
For \(L>0\) the bound on the moduli will mean
\[
             |\lambda|\le e^L\qquad(z\in\mathbb T,\ \lambda\in\Lambda(z)). \tag{2}
\]

**Determinant and degree bounds.**
For every choice in (1),
\[
 \det A=\pm P^k C,\qquad
 0< k\mu=m(\det A)\le E,\qquad
 \frac Ek\ge \frac{1}{100(72\pi+2)}\,\frac{kd}{N}.                    \tag{3}
\]
At every zero of \(P\) the rank of \(A\) is at most one.
Under (2) we also have \(E\le bL\).

**Pairing bound.**
Factor \(\chi\) into monic irreducibles in \(\mathbb Q(z)[Y]\).
These factors belong to \(\mathbb Z[z,Y]\).
Form \(H\) by keeping with their full multiplicities exactly those factors whose constant coefficients in \(Y\) are nonunits of \(\mathbb Z[z,z^{-1}]\).
Each removed factor has constant coefficient \(1\) or \(-1\) in \(Y\).
Write \(s=\deg_Y H\) and call the list \(\lambda_1(z),\ldots,\lambda_s(z)\) of all roots of \(H(z,Y)\) the active spectrum.
Use this selection only in the pairing bound.
In particular \(E\), \(b\) and (2) include every discarded factor.

We have \(k\le s\le k+1\).
Outside a finite set on \(\mathbb T\), all the active roots are nonzero and
\[
                1-\lambda_i(z)\overline{\lambda_j(z)}\ne0
                     \qquad(1\le i,j\le s).                          \tag{4}
\]
Allow any measurable enumeration of the active roots and measurable choice of permutations \(\pi_z\) of their labels.
Suppose there is one \(R\in\mathbb Q(z)\) such that almost everywhere
\[
 \begin{split}
 R(z)&=\prod_{i=1}^{s}
        \big(1-\lambda_i(z)\overline{\lambda_{\pi_z(i)}(z)}\big),\\
 I(z)&=\{i\mid\lambda_{\pi_z(i)}(z)=\lambda_i(z)\},\qquad
 \rho=\frac1s\int_{\mathbb T}|I(z)|\,d\nu(z).
 \end{split}                                                        \tag{5}
\]
Thus a match includes an exchange of two labels with the same eigenvalue.
Then \(R\) is a nonzero integral Laurent polynomial and
\[
        \boxed{\quad \rho>0\quad\Longrightarrow\quad
        E\ge\frac{\rho s}{2}\operatorname{arsinh}(2^{-1/\rho}).\quad}  \tag{6}
\]
The assertions (3)–(6) are uniform in the sizes, degrees and coefficients.
Along any sequence in (1) with \(E/k\to0\), we have
\[
       \mu\to0^+,\qquad \frac{\deg C}{kd}\to\infty,\qquad
       \rho\to0\ \text{along every subsequence admitting (5)}.         \tag{7}
\]
The same conclusions follow under (2) if \(bL/k\to0\), allowing \(L\) to vary.

**Exact limit at fixed \(P\).**
Fix \(P\in\mathbb Z[z]\) with \(P(0)=1\) and \(P(1)<0\), and fix \(L>\mu\).
Let \(b_k(P,L)\) be the infimum of \(b\) over all pairs \(B,Q\) satisfying (1)–(2) for this \(P\) and \(L\).
Define \(b_k^{\mathrm{irr}}(P,L)\) by also requiring
\[
      \chi(z,Y)=(Y-1)H(z,Y),\qquad
      \deg_Y H=k,\qquad H\ \text{irreducible over }\mathbb C(z).         \tag{8}
\]
Use \(+\infty\) for an empty class.
For every \(\mu/L<\beta<1\) there are integers \(a\ge1\) and \(k_0\), depending only on \(P,L,\beta\), such that for every integer \(k\ge k_0\)
\[
 \frac{k\mu}{L}\le b_k(P,L)\le b_k^{\mathrm{irr}}(P,L)
       \le a\lceil\beta k/a\rceil < k .
                                                                         \tag{9}
\]
In particular
\[
     \boxed{\quad
          \lim_{k\to\infty}\frac{b_k(P,L)}k
        = \lim_{k\to\infty}\frac{b_k^{\mathrm{irr}}(P,L)}k
        = \frac{m(P)}{L}.\quad}                                      \tag{10}
\]
The construction for (9) uses \(P\) as an input.
The thresholds in (9) carry no uniformity as \(P\), \(L\) or \(\beta\) vary.

<a id="det"></a>
## The multiplicity in the determinant

Over \(\mathbb Q(z)\) we have \(\operatorname{adj}B=P B^{-1}\), giving \(\det A=(\det Q)P^k\).
At a zero \(\alpha\) of \(P\), if \(B(\alpha)\) has rank at most \(k-1\) then all its minors of order \(k\) vanish.
If it has rank \(k\), the identity \(B(\alpha)\operatorname{adj}B(\alpha)=0\) puts the image of the adjugate in the one-dimensional kernel of \(B(\alpha)\).
Left multiplication by \(Q(\alpha)\) preserves the rank bound.

The signs in (1) give a root of \(P\) strictly between zero and one.
Since \(P(0)=1\), writing the root formula also at the constant coefficient gives
\[
 \sum_{P(\alpha)=0}\log^+(1/|\alpha|)=\mu>0,\qquad
 \sum_{P(\alpha)=0}\big|\log|\alpha|\big|
       =2\mu-\log|\operatorname{lc}P|\le 2\mu .                        \tag{11}
\]
Every cyclotomic factor of \(C\) has logarithmic measure zero.
The integral of \(f=\log|\det A|\) is therefore \(k\mu\).
Outside the finite zero set of the determinant, \(f\) is the sum of all the eigenvalue logarithms.
The roots of a monic polynomial vary continuously as a multiset with its coefficients, as follows by counting roots in disjoint small disks around its distinct roots.
For this and the two counts below we use [Sha23, Princeton notes of 14 May 2023, Corollary 7.44, pp. 83–84](../audits/literature/Sha23/Yin_U001.md#rouche-disk).
The inspected disk statement counts multiplicities and requires strict dominance on each boundary, which holds for a sufficiently small coefficient perturbation on the fixed circles.
In particular the sum of the positive logarithms is bounded on \(\mathbb T\).
Its integral is \(E\), so with the \(L^1(\nu)\) norm we have
\[
 \|f\|_1\le 2E-k\mu,\qquad
 \int_{\mathbb T}\sum_{\lambda\in\Lambda(z)}\big|\log|\lambda|\big|\,d\nu(z)
                      =2E-k\mu .                                    \tag{12}
\]
Indeed the total negative part of the individual logarithms integrates to \(E-k\mu\).
This gives \(k\mu\le E\), and (2) bounds the positive sum at each point by \(bL\).

<a id="degree"></a>
## How much degree the cyclotomic factor must supply

We use the [Poisson derivative argument of C904 v319, (4)–(5)](Yin_C_G0904_v319.md#multiplicity) at one scale for all the \(k\) copies of the roots of \(P\).
For \(|w|<1\) put \(K_w(\theta)=(1-|w|^2)/|e^{\mathrm i\theta}-w|^2\).
Let \(f_h=K_{\exp(-h)}*f\) for \(h>0\), with convolution against probability arclength.
For each root \(\gamma\) of \(\det A\) put \(w_\gamma=\gamma/\max(1,|\gamma|)^2\).
The [linear factor identity of C904 v317, (9)](Yin_C_G0904_v317.md#poisson) with \(1-a=e^{-h}\) replaces its boundary logarithm by
\[
     \log^+|\gamma|+\log|1-e^{-h}w_\gamma e^{-\mathrm i\theta}|.
\]
For an exterior root this uses equality of the moduli after conjugating the second factor.
The derivative of the last logarithm is \((K_{\exp(-h)w_\gamma}(\theta)-1)/2\).
Consequently
\[
 S_h=\sum_{\det A(\gamma)=0}K_{\exp(-h)w_\gamma}
         = N+2\partial_h f_h,\qquad
 \|\partial_h f_h\|_1\le\frac{\|f\|_1}{\sinh h}\le\frac{\|f\|_1}{h}.     \tag{13}
\]
For the norm estimate, differentiation of the geometric series for \(K_r\) at \(r=e^{-h}\) gives the pointwise bound \(2r/|1-r e^{\mathrm i\theta}|^2\) for the absolute derivative in \(h\).
This bound has integral \(2r/(1-r^2)\).

Take \(h=k/(100N)\le1/100\).
By (11) at least \((d-2\mu/h)_+\) roots of \(P\) satisfy \(\big|\log|\alpha|\big|\le h\), where \(x_+=\max(x,0)\).
Take the union of the arcs of angular radius \(h\) around their arguments.
On its own arc each root contributes a kernel of size at least \(1/(9h)\) per copy.
Indeed \(e^{-h}|w_\alpha|\) lies between \(e^{-2h}\) and \(e^{-h}\), so the numerator is at least \(1-e^{-2h}\ge h\) and the distance in the denominator is at most \(3h\).
Thus on the union \(S_h\ge k/(9h)>2N\) and \(S_h\le4|\partial_h f_h|\) by (13).
Each arc has mass \(h/\pi\).
Positivity lets us integrate every kernel on its own arc even when these arcs overlap, giving
\[
 \frac{k}{9\pi}(d-2\mu/h)_+
       \le 4\|\partial_h f_h\|_1\le 8E/h .
\]
It follows that \(kdh\le72\pi E+2k\mu\le(72\pi+2)E\).
This proves (3).

<a id="active"></a>
## Removing the factors that can give zero pair products

Write \(\mathcal R=\mathbb Z[z,z^{-1}]\).
We use the monic factor consequence of [Gauss's lemma, Hun74, Lemma III.6.11, pp. 162–163](../audits/literature/Hun74/readme.md#primitive-products).
For a monic polynomial over a unique factorization domain, clear denominators in two complementary monic factors over the fraction field and take primitive parts.
Their product is primitive by the content formula.
It equals the original monic polynomial up to a unit, so both leading coefficients are units and monic normalization stays in the domain.
We use this with \(\mathbb Z[z]\), its localization \(\mathcal R\) and \(\mathbb C[z]\).

In particular every monic irreducible factor of \(\chi\) over \(\mathbb Q(z)\) has coefficients in \(\mathbb Z[z]\).
Its constant coefficient in \(Y\) divides \(\chi(z,0)=\pm P^k C\), which has value \(\pm1\) at \(z=0\).
The only units of \(\mathcal R\) are \(\pm z^j\) for \(j\in\mathbb Z\), so a removed factor has constant coefficient \(\pm1\).
At any zero \(\alpha\) of \(P\), the rank bound gives nullity at least \(k\), and hence \(Y^k\mid\chi(\alpha,Y)\).
All these zeros at \(Y=0\) belong to \(H(\alpha,Y)\), proving \(s\ge k\).

Now \(H\) and
\[
                 H^\sharp(z,Y)=Y^s H(z^{-1},Y^{-1})
\]
are coprime over \(\mathbb Q(z)\).
A common monic irreducible factor would divide \(H^\sharp\) in \(\mathcal R[Y]\) by monic division.
Its constant coefficient would divide \(H^\sharp(z,0)=1\), contradicting the selection of \(H\).
Clearing denominators in a Bézout identity excludes common roots at every \(z\in\mathbb T\) outside a finite set.
There are also only finitely many zeros of \(H(z,0)\).
At all remaining points, \(z^{-1}=\bar z\) and \(H\) has real coefficients, so \(H^\sharp(z,Y)\) has roots \(1/\overline{\lambda_j(z)}\).
This gives (4) simultaneously for every pair of labels.
For a measurable enumeration one can take the distinct factors once, omit the finitely many zeros of the discriminant of their product in \(Y\), and use continuous local root lists on a countable cover of the remaining arcs.
Taking the first covering set at each point and restoring each multiplicity gives measurable lists.
The omitted points can be labeled separately.

<a id="pairing"></a>
## The rational function and its logarithmic mean

In a common splitting field over \(\mathbb Q(z)\) let \(x_i\) and \(y_i\) list the roots of \(H(z,Y)\) and \(H(z^{-1},Y)\), respectively.
Form the monic polynomial
\[
           \mathcal D(z,T)=\prod_{\pi\in S_s}
              \left(T-\prod_{i=1}^{s}(1-x_i y_{\pi(i)})\right).
\]
Its coefficients belong to \(\mathcal R\).
Indeed the expressions are integral polynomials symmetric separately in the two lists.
Apply the elimination in [Mil22, Kea Books edition, Theorem 5.36, pp. 99–101](../audits/literature/Mil22/readme.md#symmetric) first to the \(x_i\) and then to the \(y_i\).
In the first list the leading monomial in graded lexicographic order has exponents \(m_1\ge\cdots\ge m_s\) by symmetry.
It is the leading monomial of \(\prod_{i=1}^s e_i^{m_i-m_{i+1}}\), where \(e_i\) is the elementary symmetric polynomial of degree \(i\) in that list and \(m_{s+1}=0\).
Subtract this product times the leading coefficient, which is symmetric in the other list.
This reduces the leading monomial within a bounded degree and preserves both symmetries.
Repeating to termination and eliminating in the second list gives an integral polynomial in the two sets of elementary symmetric polynomials.
The two sets of elementary symmetric polynomials are signed coefficients of the two monic polynomials.
This also gives the displayed product after specialization, with repeated labels allowed.

By (4) the constant coefficient \(\mathcal D(z,0)\) is nonzero outside a finite set on the circle.
Equation (5) gives \(\mathcal D(z,R(z))=0\) almost everywhere and hence as a rational identity.
Thus \(R\ne0\) and the monic factor argument applied to \(T-R\) gives \(R\in\mathcal R\).
Its logarithmic mean is nonnegative by the circle formula, which allows zeros at exceptional points.
Keeping the entire list \(\Lambda(z)\) in (5) could introduce an identically zero factor, for example from the root \(1\) in (8).

The [product estimate in C926 v48](Yin_C_G0926_v48.md#integral-energy) uses nonzero deviations of squared singular values from one.
Here the factors in (5) involve eigenvalues, and the argument allows some of the pairs to have unequal entries.
Write \(u_i=\log|\lambda_i(z)|\) on the set where (4) holds and the roots are nonzero.
For \(i\in I(z)\) the absolute value of the factor is \(e^{2(u_i)_+}(1-e^{-2|u_i|})\).
For the remaining labels it is at most \(2e^{(u_i)_++(u_{\pi_z(i)})_+}\).
As the second list is permuted, this gives
\[
 \log|R(z)|\le 2\sum_i(u_i)_+ +(s-|I(z)|)\log2
                  +\sum_{i\in I(z)}\log(1-e^{-2|u_i|}).              \tag{14}
\]
The last sum is nonpositive and integrable by (14), the bounded positive parts and integrability of \(\log|R|\).
For \(\rho>0\) use the probability measure obtained by restricting \(d\nu\) times counting measure to these matched labels and dividing by \(\rho s\).
By (12) the mean of \(|u_i|\) there is at most \(2E/(\rho s)\).
The function \(x\mapsto\log(1-e^{-2x})\) is increasing and concave on \(x>0\).
Integration and Jensen's inequality give
\[
 0\le 2E+(1-\rho)s\log2+\rho s\log(1-e^{-4E/(\rho s)})
        =s\log2+\rho s\log\sinh\!\left(\frac{2E}{\rho s}\right).
\]
This proves (6).
Since \(s\ge k\), any fixed positive lower bound for \(\rho\) gives one for \(E/k\).
Combining this with (3) and \(N=kd+\deg C\) yields (7).

<a id="weights"></a>
## Cyclotomic products under a continuous upper bound

We need an upper bound that varies with the angle.
For the fixed \(P\) of (9), let \(v\) be any continuous real function on \(\mathbb T\) invariant under conjugation with \(\int v\,d\nu=\mu\).
For every \(\varepsilon>0\) and every sufficiently large integer \(n\), there is a monic cyclotomic product \(C_n\) satisfying
\[
           \log|P^n C_n|\le n(v+\varepsilon)
                           \qquad\text{on }\mathbb T .               \tag{15}
\]
The threshold may depend on \(P,v,\varepsilon\).

Here is the extension of the [finite separation argument of C901 v14, (3)](Yin_C_G0901_v14.md#dual).
Put \(g=\log|P|-v\), \(f_j=\log|\Phi_j|\) for the cyclotomic polynomial \(\Phi_j\), and \(\tau=\varepsilon/2\).
The function \(g\) is even, has mean zero and is bounded above.
Its truncations from below are continuous, including at the zeros of \(P\).
We claim that a finite set of positive real weights \(w_j\) gives
\[
                      g+\sum_j w_j f_j\le\tau
                              \qquad\text{on }\mathbb T .            \tag{16}
\]
The set may be empty.

Suppose (16) fails for every such choice.
For each integer \(m\ge1\) truncate \(g,f_1,\ldots,f_m\) from below at \(-m\).
The compact convex set of their integral vectors over probability measures must meet \([\tau,\infty)\times[0,\infty)^m\).
Indeed strict separation from this closed orthant would give a linear functional with supremum on the compact set strictly below its infimum on the orthant.
All its coefficients would be nonnegative by the unbounded coordinate directions.
Its first coefficient would be positive since the truncated \(f_j\) have nonnegative integrals against \(\nu\).
Dividing by that first coefficient, testing point masses and restoring the original logarithms would give (16) after dropping zero weights.

Choose a probability measure from each intersection and average it with its image under conjugation.
The integrals are unchanged.
Take a weakly convergent subsequence on the compact circle.
For each fixed index and truncation level \(-M\), the truncation at \(-M\) dominates the corresponding function in the vector once \(m\) exceeds both \(M\) and the index.
First pass to the weak limit for these continuous truncations and then let \(M\to\infty\), using monotone convergence after subtraction from an upper bound.
The limiting even probability integrates every \(f_j\) to a nonnegative value and \(g\) to at least \(\tau\).
By the [cyclotomic moment theorem of C901 v13](Yin_C_G0901_v13.md#statement) this probability is \(\nu\), contradicting \(\int g\,d\nu=0\).

With the weights fixed, use the [upward rounding of C901 v14](Yin_C_G0901_v14.md#integer) and take \(C_n=\prod_j\Phi_j^{\lceil n w_j\rceil}\).
The increase over the weighted sum multiplied by \(n\) is at most \(\sum_j\log\|\Phi_j\|_\infty\), where the norm is the circle supremum.
At a zero of a factor of positive weight the upper bound holds directly.
This fixed rounding expense is at most \(n\varepsilon/2\) for all sufficiently large \(n\), giving (15).

<a id="coefficients"></a>
## Choosing the two coefficients with the same bound on the circle

Fix \(\mu/L<\beta<1\) and choose \(\eta>0\) so small that \(\beta(L-3\eta)>\mu\).
Using (15) with \(v=\mu\) and \(\varepsilon=\eta\), choose a sufficiently large integer \(a\) and a monic cyclotomic product \(C_a\) with \(\log\|P^a C_a\|_\infty\le a(\mu+\eta)\).
This constant case also follows from [C901 v14, (1)](Yin_C_G0901_v14.md#statement) with degree budget \(a^2\), since the coefficient sum bounds the circle supremum.
Set
\[
         q=\lfloor e^{a(L-\mu-2\eta)}\rfloor,\qquad
         U=q C_a,\qquad G=P^a U .
\]
Choose \(a\) large enough for \(e^{a(L-\mu-2\eta)}\ge2\) and \(a\eta\ge\log2\).
Then \(q\ge e^{a(L-\mu-2\eta)}/2\) and
\[
       a(L-3\eta)\le m(G)=a\mu+\log q
                    \le\log\|G\|_\infty\le a(L-\eta).                 \tag{17}
\]
The scalar \(q\) will occur in an intermediate coefficient of a monic polynomial in \(Y\).

Put
\[
     \delta=\frac{\beta}{a}\int_{\mathbb T}\log^+|G|\,d\nu-\mu>0,
         \qquad v=\frac{\beta}{a}\log^+|G|-\delta .
\]
Positivity follows from (17).
This \(v\) is continuous and even, including at the zeros of \(G\), and has mean \(\mu\).
For every sufficiently large integer \(k\) let
\[
     \ell=a\lceil\beta k/a\rceil,\qquad W=G^{\ell/a},\qquad
                   \beta k\le\ell<\beta k+a<k .
\]
Apply (15) to this fixed \(v\) with \(n=k\) and \(\varepsilon=\delta/4\), obtaining a product \(C_k\).
We choose
\[
 C=C_k(1+z^M),\qquad D=\deg C,\qquad V=P^k C ,
\]
where the integer \(M\ge1\) is chosen so that \(D\equiv1\bmod k\) and \(D/k>\deg U/a\).
Both conditions hold for arbitrarily large \(M\) in the required residue class.
The extra factor is a monic cyclotomic product since it divides \(z^{2M}-1\), and its circle supremum is two.
Thus for all sufficiently large \(k\), uniformly on \(\mathbb T\),
\[
 \begin{split}
 \log^+|W|&=\frac{\ell}{a}\log^+|G|\le\ell(L-\eta),\\
 \log|V|&\le \frac{\beta k}{a}\log^+|G|-\frac{3\delta k}{4}+\log2
                  \le\log^+|W|-\frac{\delta k}{2}.
 \end{split}                                                         \tag{18}
\]
The cost of the degree adjustment is independent of \(M\).

<a id="disks"></a>
## Counting the roots at every angle

For each \(z\in\mathbb T\) consider the polynomial
\[
                H_k(z,Y)=Y^k+W(z)Y^{k-\ell}+V(z).                    \tag{19}
\]
On \(|Y|=e^L\), the sum of the moduli of the last two terms divided by \(e^{kL}\) is at most
\[
          e^{-\eta\ell}+e^{-\delta k/2+\ell(L-\eta)-kL}<1
\]
for all sufficiently large \(k\).
By the [disk form of Rouché's theorem](../audits/literature/Sha23/Yin_U001.md#rouche-disk) all \(k\) roots have modulus less than \(e^L\).

For the count inside the unit disk choose \(r\in\{1,e^{-1/k}\}\) maximizing \(\big|r^\ell-|W(z)|\big|\).
These two values of \(r^\ell\) differ by at least \(1-e^{-\beta}\).
For \(|W(z)|\le2\) the larger distance is at least half this difference.
For \(|W(z)|>2\) it is at least \(|W(z)|/2\).
Consequently on the chosen circle \(|Y|=r\),
\[
 |Y^{k-\ell}(Y^\ell+W(z))|
    \ge e^{-1}\frac{1-e^{-\beta}}{4}\max(1,|W(z)|)>|V(z)|             \tag{20}
\]
by (18) for every sufficiently large \(k\).
Rouché's theorem now gives at least \(k-\ell\) roots in \(|Y|<r\), counting the multiplicity at zero of the comparison polynomial.
The radius can depend on \(z\).
The strict inequalities hold uniformly even when \(|W(z)|=1\) or a coefficient vanishes.
Both applications compare polynomials holomorphic on the entire plane.
Thus at every \(z\) at most \(\ell\) roots of (19) have modulus greater than one.

<a id="realization"></a>
## Integral matrices and irreducibility over the rational function field

Use
\[
 J_0(z,Y)=Y^k+U(z)^{\ell/a}Y^{k-\ell}+C(z)
\]
and its column companion matrix \(J(z)\) over \(\mathbb Z[z]\).
Explicitly, \(J\) sends \(e_i\) to \(e_{i+1}\) for \(1\le i<k\) and \(e_k\) to \(-C e_1-U^{\ell/a}e_{k-\ell+1}\).
Expansion along the last column of \(YI_k-J\) gives \(J_0\), so \(\det J=(-1)^k C\).
Set
\[
   B=\operatorname{diag}(P,I_k),\qquad Q=\operatorname{diag}(1,J),
              \qquad A=\operatorname{diag}(1,PJ).
\]
Here \(\operatorname{adj}B=\operatorname{diag}(1,P I_k)\).
Since \(W=P^\ell U^{\ell/a}\), we have
\[
    \det(YI_k-PJ)=P^k J_0(z,Y/P)=H_k(z,Y).
\]
The identity holds in \(\mathbb Z[z,Y]\) after expansion and hence also at zeros of \(P\).
In particular \(\det A=(-1)^k P^k C\).
The scalar \(q\) in (17) affects the choice of \(C\) through \(v\) and contributes no separate factor to this determinant.

To prove irreducibility, fix \(k\) in the construction and take \(z=x\to+\infty\).
Substitute \(Y=x^{D/k}T\) into \(J_0\) and divide by \(x^D\).
The resulting monic polynomial in \(T\) converges coefficientwise to \(T^k+1\), since \(C\) is monic and the middle coefficient is
\[
                    O\!\left(x^{\ell(\deg U/a-D/k)}\right)=o(1).
\]
All roots in \(Y\) therefore have modulus \(x^{D/k}(1+o(1))\).
A monic factor of degree \(j\) in \(Y\) over \(\mathbb C(z)\) belongs to \(\mathbb C[z,Y]\) by the [monic factor argument](#active).
Its nonzero constant coefficient in \(Y\) would have modulus \(x^{Dj/k}(1+o(1))\), forcing its degree in \(z\) to equal \(Dj/k\).
Since \(\gcd(D,k)=1\), this excludes \(0<j<k\).
Scaling the variable by \(P\) preserves irreducibility over \(\mathbb C(z)\).
The constant coefficient \(V=P^k C\) of \(H_k\) is a nonunit of \(\mathcal R\), so \(H=H_k\) in the active spectrum and (8) holds.

The remaining eigenvalue is \(1\).
The [two disk counts](#disks) give \(b\le\ell\) and (2) for this same pair \(B,Q\).
After \(\beta,\eta,a,U,\delta\) are fixed, take \(k_0\) large enough for \(k>a/(1-\beta)\), (15) with \(n=k\), \(\log2\le\delta k/4\) and both strict disk comparisons whenever \(k\ge k_0\).
The choice of \(M\) works separately for each such \(k\).
This gives (9), including its lower bound from (3).
Divide by \(k\) and take the upper limit to obtain at most \(\beta\) for each infimum divided by \(k\).
Letting \(\beta\) decrease to \(\mu/L\) gives (10) with the lower bound from (9).

<a id="limits"></a>
## Scope of the construction and of the proposed determinant

The implication from \(bL/k\to0\) in (1)–(2) would supply positive total logarithmic measures tending to zero.
The upper bound in (9) begins with a specified \(P\) and a choice satisfying \(\beta L>m(P)\).
Thus (10) leaves open how to choose the integral matrices with the required small value of \(bL/k\) without supplying such a polynomial in advance.
The pairing estimate requires one rational function over \(\mathbb Q\) for the product in (5).
It gives no positive uniform lower bound for \(\rho\).

A separate proposal in the same investigation concerned
\[
          D_n(z)=\det\big(\epsilon_{ij}z^{a_i b_j}\big)_{i,j=1}^n,
          \qquad \epsilon_{ij}\in\{-1,1\},\quad
                 a_i,b_j\in\mathbb Z_{\ge0},\quad n\ge2 .
\]
Its implication is conditional.
For \(D_n\ne0\), suppose \(F_n^{r_n}\mid D_n\) in \(\mathbb Z[z]\), where \(r_n\) is a positive integer and \(F_n\) is a primitive irreducible polynomial of positive degree with a nonzero root of infinite multiplicative order.
Then
\[
             0<m(F_n)\le \frac{m(D_n)}{r_n}
                         \le\frac{n\log n}{2r_n}.
\]
Indeed measure zero would force leading coefficient of absolute value one and all roots in the closed disk.
The constant coefficient is nonzero by irreducibility, so [Kronecker's theorem as checked in MV226, version 1.0, §3](../audits/literature/MV226/Yin_U001.md#mv226-kronecker-algorithm) excludes that case.
The first upper bound uses additivity and the nonnegative measure of the integral quotient.
For the last bound, at each circle point all rows have norm \(\sqrt n\).
For independent rows, orthogonalization preserves the absolute determinant and gives a product of lengths at most \(n^{n/2}\).
This is [Hadamard's inequality, Nay18, arXiv:1704.05421v2, Theorem 1.1, pp. 1–2](../audits/literature/Nay18/readme.md#edition) with singleton blocks on the positive definite row Gram matrix, after taking square roots.
Dependent rows give determinant zero.
The circle formula gives the asserted estimate.
Existence of such data along \(n\to\infty\) with \(r_n/(n\log n)\to\infty\) would give \(m(F_n)\to0^+\).
Existence of that sequence and the proposed uniform bound \(r_n=O(n\log n)\) are both open in this investigation.

## Assessment history

### Decision adjugate-calibration

| Field | Value |
| --- | --- |
| date | 2026-12-31T03:23 |
| status | proved |
| reason | I adopt (1) through (10) after R3025. I checked the treatment of zero pair products, the requirement of one rational function over the rationals, and the denominator of the order at infinity for the irreducible family. The construction fixes its input first. The signed determinant test is conditional, with neither existence nor a uniform multiplicity obstruction established here. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C1008 v1](#statement) | At a fixed prescribed input and expansion cap, the limiting minimum expanding fraction in the adjugate construction equals the total measure divided by the cap in logarithms. |
| argument | [Determinant](#det) | Multiplicity and total expansion. |
| argument | [Cyclotomic degree](#degree) | Poisson estimate with repeated roots. |
| argument | [Retained spectrum](#active) | Nonvanishing of pair products away from finitely many angles. |
| argument | [Rational pairing](#pairing) | A lower estimate in terms of actual label matches. |
| argument | [Continuous upper bounds](#weights) | Cyclotomic rounding of a logarithmic weight. |
| argument | [Two coefficients](#coefficients) | Simultaneous bounds on the circle. |
| argument | [Root count](#disks) | Uniform Rouché comparisons. |
| argument | [Integral realization](#realization) | Irreducibility by the order at infinity. |
| argument | [Scope](#limits) | Fixed input and the conditional signed determinant. |
| dependency | [C938 v2](Yin_C_G0938_v2.md#affine) | Context for earlier multiplicity comparisons. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#mahler-measure) | Root formula with leading coefficient. |
| dependency | [Hay59](../audits/literature/Hay59/Yin_U001.md#hay59-u001) | Jensen circle formula. |
| dependency | [Sha23](../audits/literature/Sha23/Yin_U001.md#rouche-disk) | Rouché on the two disks. |
| dependency | [C904 v319](Yin_C_G0904_v319.md#multiplicity) | Multiplicity comparison. |
| dependency | [C904 v317](Yin_C_G0904_v317.md#poisson) | Poisson normalization. |
| dependency | [Hun74](../audits/literature/Hun74/readme.md#primitive-products) | Integral factors. |
| dependency | [Mil22](../audits/literature/Mil22/readme.md#symmetric) | Symmetric polynomials. |
| dependency | [C926 v48](Yin_C_G0926_v48.md#integral-energy) | Defect products. |
| dependency | [C901 v14](Yin_C_G0901_v14.md#dual) | Separation for logarithmic weights. |
| dependency | [C901 v13](Yin_C_G0901_v13.md#statement) | Circle test. |
| dependency | [C901 v14](Yin_C_G0901_v14.md#integer) | Integral rounding. |
| dependency | [C901 v14](Yin_C_G0901_v14.md#statement) | Uniform upper estimates for a fixed input. |
| dependency | [MV226](../audits/literature/MV226/Yin_U001.md#mv226-kronecker-algorithm) | Kronecker criterion. |
| dependency | [Nay18](../audits/literature/Nay18/readme.md#edition) | Singleton block comparison. |
| review | [R3025](../audits/reviews/Yin_R_G3025_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |

## Current assessment

[Selected decision](#decision-adjugate-calibration)
