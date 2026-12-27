---
author: Yin
---

# The trace of a phase quotient at two prime orders

<a id="question"></a>
## Can the denominator come from another period?

On 27 December 2026 UTC a strategy delegate for Sheng Yin proposed a trace at a different order and tested whether it could give both bounds needed for a contradiction in [S29](../strategies/Yin_S_G0029.md#mechanism).
I retain the calculation for the [individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) and [common contract](../tasks/Yin_T_G0002_v1.md#contract) after checking the algebra and the two normalizations.
This is an exploratory obstruction without independent review.
The [prime cycle estimate](../claims/Yin_C_G0933_v159.md#cyclotomic) applies to any denominator ideal, so membership in a particular inverse ideal is unnecessary.
The obstruction here is exact integrality before descent.

<a id="budget"></a>
## Both quantitative requirements

Let \(P\) be a [shrinking strict record](../claims/Yin_C_G0933_v35.md#records) of degree \(d\) and positive total logarithmic measure \(\mu\).
Use distinct odd primes \(n,q\), primitive roots \(z,\omega\) of those orders, \(w=z\omega\), \(F=\mathbb Q(z)\), \(E=F(\omega)\).
For any \(r\ge1\) and monic factor \(D\) of \(P(X^r)\) over \(E\), consider
\[
             u=D(w)/\overline{D(w)},\qquad y=\operatorname{Tr}_{E/F}u.
\]
There are no torsion roots in \(P(X^r)\).
By [cyclotomic degree](../audits/literature/Mil22/Yin_U001.md#cyclotomic-degree), \([E:F]=q-1\).
Every embedding of \(E\) commutes with complex conjugation, so each conjugate of \(u\) has modulus one.
Consequently
\[
                     \operatorname{Tr}_{F/\mathbb Q}(y\bar y)/n\le(q-1)^2 .
\]
Both \(D\) and its complementary monic factor have integral coefficients in \(E\), by their roots.
Writing \(O_F=\mathbb Z[z]\) by the [cyclotomic power basis](../audits/literature/Bel17/Yin_U001.md#bel17-u001), the relative norm of \(\overline{D(w)}\) clears the trace denominator ideal \(\mathfrak d_y=\{a\in O_F:ay\in O_F\}\).
In fact multiplying each summand by that norm cancels its own denominator and leaves a product of algebraic integers.
Thus
\[
 \log[O_F:\mathfrak d_y]
 \le\log|N_{E/\mathbb Q}D(w)|
 \le\log|N_{E/\mathbb Q}P(w^r)|
 \le\varphi(nq)\mu+2rd\log(nq).
\]
For the last inequality, multiply the absolute values of \(\Phi_{nq}\) over the roots of \(P(X^r)\).
The identity
\[
  \Phi_{nq}(X)=\frac{(1-X^{nq})(1-X)}{(1-X^n)(1-X^q)}
\]
bounds each coefficient by \(nq\) in absolute value, by counting nonnegative solutions of \(ni+qj=t\) for \(0\le t<nq\) and taking adjacent differences.
There are at most \(nq\) coefficients.
The sum of positive logarithms over the lifted roots is still \(\mu\), since each original occurrence gives \(r\) roots with modulus raised to \(1/r\).

Take \(q\le\mu^{-1/3}\), even allowing \(q=3\) eventually, and \(B=\mu^{-2/3}\).
After \(r\) is chosen, \(n\) can be taken so large that \(rd\log(nq)=o(n\mu)\) and \(B(\log B)^3=o(\log n)\).
Then the squared trace norm is at most \(B\) and \(B\log[O_F:\mathfrak d_y]/n\) stays bounded.
Nonintegrality is the missing condition.

<a id="collapse"></a>
## Why the trace is integral

Take \(D\) irreducible over \(E\) first, with root \(\beta\).
Its rational minimum is monic integral, divides \(P(X^r)\) and has positive measure at most \(\mu\).
Indeed \(\beta\) is a nontorsion algebraic unit and measure is additive with nonnegative contributions for integral factors.
By [Smyth's nonreciprocal bound](../audits/literature/Smy71/Yin_U001.md#smy71-statement-and-conventions), this rational minimum is eventually reciprocal.
Inversion therefore acts on \(K=\mathbb Q(\beta)\).
Put \(H=K\cap E\).
The abelian Galois group of \(E\) implies that \(H\) is totally real or CM.
Indeed either conjugation fixes \(H\) pointwise or it has a totally real fixed field of index two and no embedding of \(H\) is real.
By [C345 v612, compatibility below the fixed threshold](../claims/Yin_C_G0345_v612.md#compatibility), inversion restricts to ordinary conjugation on \(H\).

The extension \(KE/K\) is Galois by base change.
Its group restricts injectively to a subgroup on \(E\) with fixed field \(E\cap K=H\), so \([KE:K]=[E:H]\).
Thus \([KE:E]=[K:H]\), and \(D\) is the minimal polynomial over \(H\) as well.
Write \(e=\deg D\), \(a=D(0)\).
Applying inversion to \(D(\beta)=0\) gives \(\bar D(\beta^{-1})=0\).
The monic reciprocal of \(D\) and \(\bar D\) have the same root and degree and are irreducible over \(H\).
Therefore
\[
        \bar D(X)=a^{-1}X^eD(X^{-1}),\qquad
        \frac{D(w)}{\overline{D(w)}}=a w^e.
\]
Multiplication gives the same formula for every monic factor \(D\).
In particular \(u\) is integral, so \(y\in O_F\).

All conjugates of the integral \(u\) have modulus one, so \(u\) is torsion by the [measure-one characterization](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization).
Its order divides \(2nq\), since otherwise adjoining it to \(E\) would give a cyclotomic field with strictly larger degree by the totient formula.
Writing \(u=\pm z^i\omega^j\), the normalized trace is
\[
       \frac{y}{q-1}=
       \begin{cases}
           \pm z^i, & q\mid j,\\
           \mp z^i/(q-1), & q\nmid j.
       \end{cases}
\]
In the second case the denominator ideal is \((q-1)O_F\), of logarithmic index \((n-1)\log(q-1)\).
This violates the required index bound.
The calculation leaves open fractions whose small archimedean norm comes from a mechanism other than this quotient by conjugation.
