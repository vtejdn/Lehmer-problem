---
author: Yin
---

# Trace coordinates, cyclotomic padding and a full resultant in the Witt jet test

<a id="statement"></a>
## Which information reaches the decoder?

For a monic polynomial \(F\) of degree \(d\) with roots \(\alpha\) counted with multiplicity, write
\[
  F^\vee(z)=z^d F(1/z),\qquad T_n(F)=\sum_\alpha\alpha^n,\qquad
  F_{[a]}(z)=\prod_\alpha(z-\alpha^a).
\]
Use [total logarithmic Mahler measure](../audits/literature/Den09/Yin_U001.md#mahler-measure) \(m\), including the leading scalar for nonmonic inputs.
In particular \(m(F_{[a]})=a m(F)\) by the root formula for every positive integer \(a\).
We test the following parts of the [S15 proposal](../strategies/Yin_S_G0015.md#next-step) in the [S12 order of choices](../strategies/Yin_S_G0012.md#calibration-gates).

* With the input and the finite trace orders fixed first, the [native Frobenius coordinates](#chains) give invertible changes of Witt variables at every sufficiently large certificate prime.
  They preserve the energy filtration and transport the jet ideals exactly.
  The high power in one term forces no extra base factor by itself.
  For fixed dimension the [monomial and jet counts](#counts) have the same order in the certificate prime.
* There are [irreducible inputs](#late) of growing degree with first doubling discrepancy \(d/2-2\).
  There are also [pairs at the same degree](#padding), one a Salem minimum and the other a squarefree cyclotomic multiple of a Salem minimum, agreeing on any prescribed finite prefix and finite grid of roots of unity, with distinct powered roots throughout any prescribed finite power range.
* A [full doubling resultant](#resultant) detects the padding just described and has a pole on specified one-prime-denominator perturbations which the prefix misses.
  On the growing-degree examples its [two scalar probes](#cost) have an exact negative sum of local minima.
  Their [jet equations](#interpolation) fail at a repeated trace label with unequal ratios, and admit interpolation with an explicit degree cost at distinct labels.

This proof draft is a project deduction by Yin's research delegate on 2026-12-13 UTC for [G0001](../tasks/Yin_T_G0001_v1.md#contract).
The coordinating agent supplied the [linear observation test](Yin_C_G0910_v16.md#statement) and pointed out the need to charge every wire in a comparison of ranks.
We use the Witt laws and definitions from the companion proof draft [C928 v4, Witt operations](Yin_C_G0928_v4.md#witt) and [invariant derivatives](Yin_C_G0928_v4.md#derivatives), with the specific additional use of its candidate obstruction indicated [below](#interpolation).
No other version of C928 supplies a mathematical premise.
The examples and dimension calculations below are algebraic.

<a id="counts"></a>
## Degree, energy and the number of linear conditions

Use \(f\ge1\) vectors of length \(s\ge1\) over \(\mathbb F_p\), and set \(P=p^{s-1}\).
We distinguish the varying certificate prime \(p\) from a prime \(q\) used in a trace congruence.
In addition to weight \(p^j\), slot \(j\) has energy \(jp^j\), additive on monomials.
An upper bound holds for every monomial with nonzero coefficient.
These are the conventions of OpenAI, [Ope26l](../audits/literature/Ope26l/Yin_U001.md#ope26l-u001), *The abc conjecture*, 11 December 2026, §§2.1–2.3, pp. 9–12.

Let \(D>0\), \(E>0\) and \(L>0\) be fixed while \(p\) tends to infinity.
The dimension of the scalar polynomial space of weighted degree at most \(DP\) and energy at most \(EP\) is
\[
 M_p(D,E)=
 \sum_{\substack{k_1,\ldots,k_{s-1}\ge0\\
     \sum_{j>0}p^j k_j\le DP,\quad \sum_{j>0}jp^j k_j\le EP}}
 \binom{f+\lfloor DP\rfloor-\sum_{j>0}p^j k_j}{f}
 \prod_{j>0}\binom{k_j+f-1}{f-1}.                                     \tag{1}
\]
Indeed \(k_j\) is the sum of the \(f\) exponents in the slots of level \(j\), and the base exponents can use any remaining weight.
The number of scalar coefficients in a jet through weight \(LP\) is \(J_p(L)=M_p(L,\infty)\), omitting the energy inequality.
In the notation of [v4, (1)](Yin_C_G0928_v4.md#statement), for one row of a decoder with \(r\) entries there are \(r M_p(D,E)\) unknowns and at most
\[
                    \left(a+\sum_i\operatorname{cols}(D_i)\right)J_p(L)
\]
equations, including the target.
These equations need not be independent.
A nonzero homogeneous solution alone need not realize the target identity.

Both \(M_p(D,E)\) and \(J_p(L)\) are of order \(p^{fs(s-1)/2}\) with constants depending on the fixed parameters.
For the upper bounds each individual exponent at level \(j\) is at most \(\max(D,L)p^{s-1-j}\).
For the lower bounds take all exponents at that level independently between zero and \(\lfloor c p^{s-1-j}\rfloor\) with \(c=\min(D,E,L)/(fs^2)\).
These boxes satisfy both constraints, and multiplying the numbers of choices gives the stated exponent.
In particular no growing dimension ratio comes from increasing the certificate prime alone.
For \(s=f=2\), \(D=6\), \(E=3\) and \(L=2\),
\[
 \frac{M_p(6,3)}{J_p(2)}
 =\frac{\sum_{k=0}^3(k+1)\binom{(6-k)p+2}{2}}
        {\sum_{k=0}^2(k+1)\binom{(2-k)p+2}{2}}
 \longrightarrow \frac{85}{3},
\]
by the coefficients of \(p^2\).
This count gives no uniform control when \(f\) or \(s\) changes.

<a id="energy"></a>
## Substitution and the ideal of a jet

We give the energy calculation of Ope26l, Lemma 2.2, (2.3), p. 11, and its consequence for an invertible substitution.
A ring polynomial acts by Witt ring operations before passage to slots.
Substitution of ring polynomials of ordinary degree at most \(k\ge1\) multiplies the weighted degree bound by at most \(k\), by the homogeneity of addition and bihomogeneity of multiplication from [v4](Yin_C_G0928_v4.md#witt).
It preserves every energy upper bound.
For addition and negation this follows because the output in slot \(j\) uses only levels at most \(j\) and has weight \(p^j\).

Write \([a]=(a,0,\ldots,0)\), and let \(V\) insert a zero at the beginning and drop the last slot.
The expansion \(X=\sum_i V^i[X_i]\) follows by adding ghosts over the integers and reducing.
For two pure terms one has
\[
                  V^i[a]\,V^j[b]=V^{i+j}[a^{p^j}b^{p^i}]
\]
in characteristic \(p\), with zero on the right when \(i+j\ge s\).
Indeed the ghosts at levels \(h\ge i+j\) agree integrally and those at \(h<i+j\) agree modulo \(p^{h+1}\), which suffices by the slot comparison in v4.
When \(a,b\) are the respective input slots at levels \(i,j\), the pure product has energy \(p^j i p^i+p^i j p^j=(i+j)p^{i+j}\) in its one possible nonzero slot.
Distribution over sums and the addition bound prove the assertion for a product, then for every ring polynomial by composition.
Taking fixed Witt constants cannot increase energy.

For a tuple \(\Phi\) of ring polynomials, each summand in the ring expansion of \(\Phi(X+\Xi)-\Phi(X)\) contains an increment factor.
Bihomogeneity shows that its slot \(j\) has minimum increment weight at least \(p^j\), and homogeneity of addition preserves the minimum.
The difference here is taken in the Witt ring.
Consequently
\[
                 I_u(F\circ\Phi)\ \subseteq\ \Phi^* I_u(F)             \tag{2}
\]
for the [invariant derivative ideals](Yin_C_G0928_v4.md#derivatives), where the right side is the ideal generated by the substituted generators.
Indeed expand \(F\) about \(\Phi(X)\) in this Witt difference and extract coefficients of weight below \(u\).
If \(\Phi\) has a ring polynomial inverse, applying (2) also to the inverse gives equality.
The same reasoning preserves equality of jets through a specified weight in both directions.
In particular both changes of variables preserve the energy filtration even when their degree bounds differ.

<a id="chains"></a>
## Integral trace prefixes and their independent coordinates

Let \(F\) be monic integral and \(F^\vee=\sum_{j\ge0}a_j z^j\), with \(a_0=1\) and coefficients extended by zero.
Through any finite order \(K\), write
\[
 F^\vee(z)\equiv\prod_{j=1}^K(1-z^j)^{c_j}\pmod{z^{K+1}},\qquad
                  T_n=\sum_{j\mid n}j c_j\quad(1\le n\le K).          \tag{3}
\]
As in [C345 v138, (4)](Yin_C_G0345_v138.md#packets), division by the previously chosen factors leaves at order \(j\) the integer coefficient \(-c_j\), uniquely determining the next exponent.
The second identity follows by taking the negative logarithmic derivative multiplied by \(z\).
The same derivative before dividing by \(F^\vee\) gives the [Newton recurrence](../audits/literature/Mas12/readme.md#newton-identity-selected-attribution), Mas12, Problem 7(a), p. 2,
\[
                     T_n=-n a_n-\sum_{j=1}^{n-1}a_j T_{n-j}.          \tag{4}
\]
This derivation also gives the recurrence past the degree.
In reciprocal degree \(2g\) the first \(K\le g\) coefficients after the leading one can be assigned independently over \(\mathbb Z\) before imposing irreducibility or root conditions.
Complete them by symmetry, choosing any remaining free coefficients.
The changes between \(a_j\) and \(c_j\) on this prefix are integral triangular bijections by the recursion.
The map \(c\mapsto T\) in (3) is linear triangular of determinant \(K!\).
In particular its Witt substitution is invertible for \(p>K\), since each diagonal integer is a unit modulo \(p^s\).

For every prime \(q\) and \(q^e n\le K\), \(e\ge1\), subtracting two divisor sums in (3) gives
\[
                 T_{q^e n}-T_{q^{e-1}n}\in q^e\mathbb Z .             \tag{5}
\]
The remaining divisors have \(q\)-valuation \(e+v_q(n)\).
Conversely these congruences for all the indices in a prefix of integers imply integrality of all \(c_j\).
Induct on \(j\), subtracting the contributions of all proper divisors from \(T_j\).
For \(q^e\Vert j\), the terms indexed by divisors of \(j/q\) sum to \(T_{j/q}\), and every other term removed is divisible by \(q^e\).
Thus the remainder is divisible by every exact prime power of \(j\), hence by \(j\).
There is no restriction on the first integer.

On a fixed chain set \(U_i=T_{q^i n}\) and write
\[
             U_i=\sum_{h=0}^i q^h Z_h^{q^{i-h}},\qquad Z_0=U_0.      \tag{6}
\]
The \(Z_h\) are integers.
Indeed for integer \(x\) the congruence \(x^q\equiv x\bmod q\) follows by induction from the binomial theorem, and successive \(q\)-th powers gain a digit.
Hence the terms in (6) with \(h<i\) sum to \(U_{i-1}\bmod q^i\) by induction.
Use (5) to solve for \(Z_i\).
This is the ghost recursion with the arithmetic prime \(q\), as in the [dyadic comparison in C926 v24](Yin_C_G0926_v24.md#powers), which attributes the ghost formula and congruence argument to Hesselholt, Hes05, Lemma 1, pp. 1–2.
We use only the displayed integer calculation.

Now choose the certificate prime \(p\ne q\).
The diagonal coefficients \(q^i\) in (6) are Witt units, with inverses given by integers modulo \(p^s\).
Thus (6) is a triangular ring polynomial automorphism at the certificate prime.
The additive coordinates \(U_i=U_{i-1}+q^i Z'_i\) work as well.
For a simultaneous menu use (3) on the set of required indices closed under taking divisors, or on the whole prefix.
The determinant on a divisor-closed subset is the product of its indices.
If chains overlap, separate independent variables for each occurrence of a shared trace would count it repeatedly.

In particular, for \(X=T_n\) and \(Y=T_{qn}\) the change
\[
                         (X,Z)\longmapsto (X,X^q+qZ)                 \tag{7}
\]
preserves energy and satisfies equality in (2).
It fixes \(X_0\).
For every \(b\ge0\), divisibility by \(X_0^b\) after substitution is therefore equivalent to divisibility before substitution, for both a scalar polynomial and the containment of its derivative ideal in \((X_0^b)\).
A nonzero polynomial in \(Y\) alone cannot acquire even one factor \(X_0\), as setting the entire vector \(X=0\) leaves the invertible substitution \(Y=qZ\).
This differs from the prescribed multiplicative factor in [Ope26m](../audits/literature/Ope26m/Yin_U001.md#ope26m-u001), §6.3, Lemma 6.2, pp. 39–41, where the direction is \(G^eY\) before perturbation and a common factor occurs in the actual integer data.
The degree and energy rules allow the trace change without \(d\) separate variables for a fixed prefix.
The congruence alone yields no such multiplicative factor in \(X\).
Further equations on special orbits could constrain the free coordinates.

<a id="euler"></a>
## Erasing a prefix by cyclotomic factors

For an integral prefix with exponents \(c_j\) in (3), one can multiply by a genuine cyclotomic product so that all traces through \(K\) of the product vanish.
Prescribe exponents \(-c_j\) for the multiplier.
For distinct primes \(u,v>K\), the identities
\[
 \Phi_u(w)=\frac{1-w^u}{1-w},\qquad
 \Phi_{uv}(w)=\frac{(1-w)(1-w^{uv})}{(1-w^u)(1-w^v)}
\]
give \((1-z^j)^{-1}\) and \(1-z^j\), respectively, through order \(K\) at \(w=z^j\).
Take the required number of copies with the appropriate sign.
Each is a reciprocal monic integral polynomial with constant one and only roots of unity, so the measure is unchanged and (3) proves the assertion.
Fresh primes per copy give disjoint squarefree blocks as in [C345 v148](Yin_C_G0345_v148.md#labels).
The cost in degree has no bound here.
For signed quotients the same recursion gives cancellation by a numerator and denominator of binomials as in [C917 v22](Yin_C_G0917_v22.md#euler).
Such finite cancellation does not estimate the first discrepancy which survives it.

There is an original-degree comparison even on a hypothetical shrinking sequence.
For monic irreducible reciprocal integral minima of degree \(d\to\infty\) and \(0<\mu=m(F)\to0\), [C345 v138, (1)](Yin_C_G0345_v138.md#statement) gives a cyclotomic product of degree \(d\) agreeing through
\[
                \left\lfloor
                 \frac{\log(d(1-e^{-\mu}))-d^{-1/4}}{\mu}
                \right\rfloor .
\]
The input is separable and has bounded measure.
The [measure bound used there](Yin_C_G0345_v138.md#cost) gives \(\mu\gg(\log(2d))^{-3}\), so this includes every fixed multiple of \(1/\mu\) eventually.
It gives no positive-measure comparator or guarantee of squarefreeness at that degree.
The relevant cutoff is the largest original trace index sampled, since \(T_n(F_{[a]})=T_{an}(F)\).
In particular this comparison need not cover a rectangular array whose two sides are each of order \(1/\mu\).

<a id="late"></a>
## The first doubling discrepancy on an irreducible family

Use [C147 v118](Yin_C_G0147_v118.md#order) with \(h=3^t\), \(t\ge2\), and
\[
                  F_h(z)=(z^h-1)^2-3z^{h-2}(z^4+1),\qquad d=2h.
\]
We use its [window argument](Yin_C_G0147_v118.md#window) for irreducibility, preservation of every power degree and
\(\tfrac14\operatorname{arcosh}(5/2)\le m(F_h)\le\log 10\) for sufficiently large \(h\).
In particular this is a fixed positive measure test.
Write \(g=h-2\).
The first nonconstant coefficient occurs at \(g\) and equals \(-3\).
For the square-power list the reversed polynomial at \(z=w^2\) is
\[
           F_h(w)F_h(-w)=(1+w^{2h})^2-
                       (3w^{h-2}+2w^h+3w^{h+2})^2 .
\]
Its first nonconstant coefficient is \(-9\) at \(g\).
By (4), \(T_n=T_{2n}=0\) for \(1\le n<g\), whereas
\[
              T_g=3g,\qquad T_{2g}=9g,\qquad (T_g-T_{2g})/g=-6 .
\]
Equivalently the first nonzero term of \(\log((F_{h,[2]})^\vee/F_h)\) at zero is \(-6z^g\), where \(F_{h,[2]}=(F_h)_{[2]}\).
Thus any fixed finite trace menu has all entries zero eventually.
The same is true for a prefix of length \(\lceil C/m(F_h)\rceil\) with fixed \(C>0\).
The [conditional bound on the first index in C147 v115](Yin_C_G0147_v115.md#first) uses a prime window, bounds on the selected centered norms and the largest exterior share.
It supplies no unconditional short cutoff in this example.

<a id="padding"></a>
## A squarefree product at the degree of a genuine Salem minimum

Fix positive integers \(K,L,A\).
We require the first \(K\) positive traces, the values at all \(L\)-th roots of unity and distinctness of the powered roots for every exponent through \(A\).
Choose distinct odd primes \(u,v>\max(K,A)\) with \(\gcd(uv,L)=1\), \(v\equiv1\bmod L\) and \(120\mid u(u-1)(v-1)\).
Such choices exist by taking \(u>\max(K,L,A,2)\) and then \(v\equiv1\bmod M\) with \(M=\operatorname{lcm}(120,L)\).
Indeed take a large integer \(x\) divisible by \(M\), \(u\) and all primes up to the desired bound.
Any prime divisor \(v\) of \(\Phi_M(x)>1\) is prime to \(x\) since \(\Phi_M(0)=1\).
Thus \(v\nmid M\), and \(x\) has order \(M\) modulo \(v\), since \(z^M-1\) is separable there and its cyclotomic factors have disjoint roots.
This proves the required existence.

Put
\[
 C(z)=\Phi_{u^2v}(z)=\frac{(1-z^u)(1-z^{u^2v})}
                              {(1-z^{u^2})(1-z^{uv})},\qquad
                   \Delta=\deg C=u(u-1)(v-1).
\]
Then \(C\equiv1-z^u\bmod z^{u+1}\) and \(C(\xi)=1\) for \(\xi^L=1\).
For \(\xi\ne1\) the denominator is nonzero and the factors cancel using \(v\equiv1\bmod L\).
At one the limit gives one.
Both \(120\) and \(L\) divide \(\Delta\).
For \(a\le A\), powering permutes the roots of \(C\).

Take \(f_0(z)=z^3-z-1\), \(Q_N(z)=z^N f_0(z)+f_0^\vee(z)\), and let \(N\equiv1\bmod120\) tend to infinity.
By the [full Salem progression of C345 v129](Yin_C_G0345_v129.md#progression), \(Q_N\) and \(Q_{N+\Delta}\) are Salem minima for all sufficiently large \(N\), with exterior roots tending to the plastic number.
Compare
\[
                         Q_{N+\Delta},\qquad Q_N C .                  \tag{8}
\]
They have degree \(N+\Delta+3\), exactly one positive reciprocal pair off the circle and all remaining roots simple on the circle.
The second is reducible and squarefree, as a Salem minimum has no torsion root.
Distinct roots in a Salem minimum have distinct positive powers, since a Galois automorphism sending one of two colliding roots to the unique exterior root would send the other to a different root of the same modulus.
No such power is torsion.
Thus both lists have distinct powered entries through \(A\).
Their measures tend to the same positive limit, with no equality of the two measures asserted.

For \(N>u\), reciprocity and the displayed formulas give agreement through coefficient \(u-1\) and a difference of \(-1\) at \(u\) for the second polynomial minus the first.
Formula (4) gives trace agreement up to \(u-1\) and difference \(u\) at \(u\).
At \(L\)-th roots the values agree since \(L\mid\Delta\) and \(C=1\) there.
These conclusions extend to any prescribed finite powered trace and cyclotomic value tests by including their original indices and the orders of the required preimages before choosing \(u,v\).
Indeed \((F_{[a]})^\vee(\xi)=\prod_{\omega^a=\xi} F^\vee(\omega)\) by factoring \(1-\alpha^a\xi\) for each root.
For the reciprocal even-degree lists here the power polynomials are also reciprocal, since inversion preserves the lists and their root products are one.

For example \(u=11,v=13,L=12,K=A=10\) meet the stated divisibilities with \(\Delta=1320\).
The common first ten traces for \(N>11\) are
\[
                       0,2,3,2,5,5,7,10,12,17 .
\]
Indeed \(f_0^\vee=1-z^2-z^3\) gives the first three by (4), followed by \(T_j=T_{j-2}+T_{j-3}\) through \(j=11\) on the first input.
At \(11\) this gives \(22\), hence \(33\) on the second.
Compare [C147 v125](Yin_C_G0147_v125.md#tests) for padding that changes the even traces while preserving specified absolute resultants.
The construction of (8) uses no conclusion about unbounded trace differences there.

<a id="resultant"></a>
## Which denominator perturbations change a full resultant?

For a monic polynomial \(F\) define the complete product
\[
             D_n(F)=\operatorname{Res}_z(F(z),F(z^n))
                    =\prod_{F(\alpha)=0}F(\alpha^n),\qquad n\ge2.
\]
We use the [full resultant convention of C217 v2](Yin_C_G0217_v2.md#argument) with all multiplicities.
For an irreducible nontorsion integral unit minimum it is nonzero.
A collision \(\alpha^n=\beta\) between conjugates would give a Galois automorphism sending \(\alpha\) to \(\alpha^n\), whose finite order forces \(\alpha\) to be torsion.
On the second polynomial in (8), \(D_2=0\) because squaring permutes the roots of \(C\).
Thus one scalar separates the two inputs in (8).
This test of padding uses the choice of odd conductor.

Take now any monic reciprocal irreducible integral nontorsion \(F\) of degree \(d=2g\) with all positive powers preserving degree.
Consider
\[
 W=z^{g-l}A(z),\qquad 0\le l<g,
\]
where \(A\) is a monic reciprocal cyclotomic product of degree \(2l\) with constant one, allowing \(A=1\).
Write \(F_t=F+tW\).
This is a line of the kind used in the [rank test in C910 v16](Yin_C_G0910_v16.md#rank).
Through index \(g-l-1\) every trace is fixed by (4).
At a nonzero root of \(A\) of multiplicity \(j\), the values and the ordinary derivatives of orders below \(j\) are also fixed.
For any prime \(q\), fixed positive integer \(B_0\) prime to \(q\) and \(t=B_0q^{-J}\), the [line argument](Yin_C_G0910_v16.md#irreducibility) and [root comparison](Yin_C_G0910_v16.md#powers) apply for all sufficiently large \(J\) coprime to \(g-l\).
Indeed \(W\) is monic and integral, has degree \(g+l<d\), is coprime to \(F\), and satisfies \(z^d W(1/z)=W(z)\).
These cited arguments give irreducibility, preservation of the signature and of all power degrees, genuine least denominator \(q^J\) and \(m(F_t)\to m(F)\).
The threshold is for the fixed line and prime.
The primitive integral normalization has measure \(J\log q+m(F_t)\).

Here is the exact degree in the line parameter.
Set
\[
 H_n(z)=F(z^n)W(z)-F(z)W(z^n),\qquad
 b_n=\deg_t D_n(F_t).
\]
Then
\[
 \boxed{\quad b_n=nd+2l-\sum_{\substack{\beta\ne0\\ A(\beta)=0}}
                              \operatorname{ord}_{\beta} H_n,\quad}   \tag{9}
\]
summing over distinct roots.
Indeed \(H_n\) is monic of degree \(nd+g+l\), since the second term has smaller degree by \((n-1)(g-l)\).
Its order at zero is \(g-l\).
Evaluating at the roots of \(F_t\) gives
\[
             \operatorname{Res}(F_t,H_n)
                   =\operatorname{Res}(F_t,W)\,D_n(F_t)
                   =\operatorname{Res}(F,W)\,D_n(F_t).
\]
The constant resultant is nonzero.
Reverse the first resultant and take the product of \(F(\beta)+tW(\beta)\) over the roots of \(H_n\) with multiplicity.
Every root outside \(W=0\) contributes one degree, and all other factors are nonzero constants.
This proves (9).

If \(n\) is coprime to the orders of all nonzero roots of \(W\), then \(b_n=nd\).
Indeed \(W(z^n)/W(z)\) is a polynomial by divisibility at zero and the permutation of the cyclotomic roots with multiplicities.
Write
\[
            L_n=H_n/W=F(z^n)-F(z)W(z^n)/W(z).
\]
It is monic of degree \(nd\) and \(L_n(0)=1\).
For a nonzero root \(\beta\) of multiplicity \(j\), let \(w_\beta\ne0\) denote the coefficient of \(x^j\) in \(W(\beta(1+x))\).
The quotient at \(\beta\) is \(n^j w_{\beta^n}/w_\beta\).
If \(L_n(\beta)=0\), then
\[
                  F(\beta^n)/w_{\beta^n}=n^j F(\beta)/w_\beta .
\]
This identity also holds at every point of the power cycle, since the primitive roots of the same order are Galois conjugate over \(\mathbb Q\) and \(L_n\) is rational.
Iteration contradicts \(F(\beta)\ne0\).
Thus \(L_n\) is coprime to \(W\).
Equivalently \(D_n(F_t)=\operatorname{Res}(F_t,L_n)\) and its leading coefficient in \(t\) is \(\operatorname{Res}(L_n,W)\), with positive interchange sign since \(d\) is even.

Whenever \(b_n>0\), write \(c\ne0\) for the leading coefficient in \(t\).
For fixed \(F,W,n,q,B_0\) and all sufficiently large \(J\),
\[
                  v_q(D_n(F_{B_0 q^{-J}}))=v_q(c)-J b_n .            \tag{10}
\]
The leading term has strictly least valuation eventually.
The expression being evaluated is a polynomial in \(\mathbb Z[t]\) by the integral resultant determinant.
A negative valuation detects this perturbation at the original degree even when all prescribed traces are integral.

<a id="degree"></a>
### A bound allowing resonance with the power

Even when \(n\) shares primes with the protected orders, (9) yields a uniform conclusion for a small number of protected roots.
Suppose \(d\to\infty\), \(m(F)\le M\) for a fixed \(M\), and \(l\le(\log(2d))^c\) for a fixed \(c>0\).
Then \(b_n/(nd)\to1\) uniformly for integers \(n\ge2\).

To see this, let \(\ell(R)\) be the sum of absolute coefficients of a polynomial \(R\).
The [circle supremum bound of C345 v73](Yin_C_G0345_v73.md#determinant) with \(k=\lfloor\sqrt d\rfloor\) gives
\(\log\|F\|_{\mathbb T}\ll_M\sqrt d\log(2d)\) by monicity, separability and bounded measure.
Each coefficient is bounded by the supremum by integration on the circle, and \(\ell(W)\le2^{2l}\) by its roots.
It follows that
\[
              \log\ell(H_n)\le\log(2\ell(F)\ell(W))
                          \ll_M \sqrt d\log(2d)+l .
\]
For a nonzero integer polynomial \(R\) of degree \(D\) with a root \(\xi\) of modulus one and multiplicity \(j\ge1\), the function \(R(\xi e^{ix})\) has its first \(j\) Taylor coefficients zero at zero.
Its derivative of order \(j\) is bounded by \(D^j\ell(R)\).
Hence on \(|x|\le j/(\mathrm e^2D)\) its modulus is at most \(\ell(R)\mathrm e^{-j}\), by the integral Taylor remainder and \(j!\ge(j/\mathrm e)^j\).
Elsewhere it is at most \(\ell(R)\).
Integrating the logarithm with normalized arclength and using \(m(R)\ge0\) by [Den09, §1](../audits/literature/Den09/Yin_U001.md#mahler-measure) gives \(j^2\le\pi\mathrm e^2D\log\ell(R)\).
Apply this to \(H_n\), of degree at most \((n+1)d\), at each of the roots contributing a positive order in (9).
There are at most \(2l\) such roots.
The sum in (9) divided by \(nd\) is
\[
             \ll_M l\sqrt{\frac{\sqrt d\log(2d)+l}{nd}}=o(1).
\]
This proves the assertion, including \(l=0\) by the empty sum.
It controls the degree of the scalar as a polynomial of the perturbation parameter.
It gives no uniform threshold in (10) as the degree or prime varies.

<a id="example"></a>
### A doubling resultant with a computed leading coefficient

For the [genuine family above](#late), take \(W=z^{h-3}(1-z^3)^2\).
Here \(l=3\) and
\[
           L_2=F_h(z^2)-z^{h-3}(1+z^3)^2 F_h(z).
\]
At the cube roots \(\beta\) one has \(F_h(1)=-6\), \(F_h(\beta)=3\) for the other two, and \(L_2(\beta)=-3F_h(\beta)\), since \(3\mid h\).
The zero root of \(W\) contributes one and the three cube roots each occur twice.
Thus \(b_2=2d\) and
\[
         \operatorname{Res}(L_2,W)
            =\operatorname{Res}(W,L_2)
            =\big(18\cdot(-9)^2\big)^2=1458^2.
\]
For \(q>3\), \(q\nmid B_0\), this coefficient is a \(q\)-adic unit, so (10) holds with valuation \(-2dJ\) for every \(J\ge1\).
The observations through \(h-4\), and the values and first derivatives at cube roots, agree exactly with those of \(F_h\).
Use the tail coprime to \(h-3\) for the irreducibility and signature conclusions.
In particular arbitrarily large prime denominators can be tested on these lines.
This calculation does not assert detection of all rational perturbations or all monic polynomials with denominators.

<a id="cost"></a>
## Local savings for a two-row menu

**Definition.**
On the integral family put \(R_h=D_2(F_h)\).
For every such \(h\) we have
\[
                             2^d\le |R_h|\le 10^{3d}.                  \tag{11}
\]
Indeed \(R_h\ne0\) by the conjugacy argument, and \(2^d\mid R_h\) by [C217 v2, (1)–(2)](Yin_C_G0217_v2.md#argument) at the prime two, using the full degree-\(d\) list.
Explicitly, multiplication by \(z\) on the integral monomial basis modulo \(F_h\) has matrix \(A_0\), and \(F_h(A_0^2)\equiv F_h(A_0)^2=0\bmod2\).
Its determinant is \(R_h\) by evaluation on the distinct roots.
For the upper bound \(|F_h(\alpha^2)|\le 10\max(1,|\alpha|)^{2d}\) since \(\ell(F_h)=10\).
Multiplication and \(m(F_h)\le\log 10\) give (11).

Fix an integer \(T\ge1\), use one probe column and let \(e_1,e_2\) be the coordinate columns in \(\mathbb Q^2\).
With maximum entry norms put
\[
      S_{h,1}=e_1,\qquad S_{h,2}=R_h^T e_2,\qquad
                                 H_h=T\log |R_h|.
\]
Both probes have rank one on the genuine inputs.
The maximum archimedean log norm is \(H_h\) and
\[
               \sum_v\min_{j=1,2}\log\|S_{h,j}\|_v=-H_h,            \tag{12}
\]
since the minimum at infinity is zero and the finite valuations sum with this sign by integrality.
The savings in (12) use the entire integer \(R_h\), including primes beyond the known dyadic divisor.
The contribution at two alone has magnitude at least \(Td\log2\).
By (11) a subsequence of these inputs can meet the separation inequalities of [v4, (9)](Yin_C_G0928_v4.md#separation) with \(r=2,\ \zeta=1\), taking \(h_i\) there equal to the selected \(H_h\).
This is a calculation of the probe norms before any packet transport or tensor insertion.

On the padded inputs of (8) the corresponding second probe is zero.
On the [rational perturbations](#example) its log norm at \(q>3\) is \(2dJT\log q\), so integrality fails and the positive log norm can be arbitrarily large at fixed degree and fixed trace label.
The first probe still has norm one there.
A maximum over these alternatives detects a pole, while the minimum of the two log norms at \(q\) is zero.
No sign change of an entire placewise sum follows from the pole alone.

<a id="interpolation"></a>
## What a scalar decoder can recover

Use the menu in (12) with the equations
\[
     G(S_{h,1}-S_{h,2})\equiv0\quad\text{at each label},\qquad
                    G S_{h_*,1}\equiv1\quad\text{at the target}.      \tag{13}
\]
Consider first labels determined by a fixed finite list of positive traces with no further input distinguishing the labels.
For all sufficiently large \(h\) these traces agree by the [late discrepancy](#late), including any prescribed finite divided differences formed from them.
Take two such \(h\)'s with different \(|R_h|\), possible by (11), and either one as target.
At their common label the value of the first component of \(G\) must be one and the second must be both inverse powers \(R_h^{-T}\).
For all sufficiently large \(p\) this is impossible because the two nonzero integer powers are distinct and fixed before reduction.
The failure occurs already in weight zero.
This argument allows arbitrary postprocessing of the common observations, but a degree supplied separately could distinguish the two inputs.

For \(N\ge2\) distinct integer labels \(x_i\) on one Witt vector we can construct an equalizer at the cost of a degree depending on \(N\).
For example choose \(x_i=T_{h_i-2}(F_{h_i})=3(h_i-2)\) for distinct indices \(h_i\), using an order depending on the input.
Fix \(\rho>0\), put \(b=\lfloor\rho T\rfloor+1\), and take the certificate prime after fixing all labels, probes and \(T\).
For large \(p\) the reductions of the \(x_i\) are distinct and every \(R_{h_i}\) is a unit.
Put \(Q_i(X)=\prod_{j\ne i}(X-x_j)^b\) over \(\mathbb F_p\).
Multiply \(Q_i\) by its inverse series at \(x_i\) truncated before order \(b\) to obtain \(E_i\) of degree at most \(Nb-1\).
The inverse exists since \(Q_i(x_i)\ne0\).
Thus \(E_i\equiv1\bmod(X-x_i)^b\) and \(E_i\equiv0\bmod(X-x_j)^b\) for \(j\ne i\).
Use the row
\[
                  G=\left(1,\sum_i R_{h_i}^{-T}E_i(X_0)^P\right).      \tag{14}
\]
The base translates by ordinary addition.
Raising to \(P\) multiplies the minimum positive increment order by \(P\), so (13) holds through weight \(\rho TP\) at every target.
The energy is zero and the weighted degree is at most \((Nb-1)P\), in particular \((2T+1)P\) for \(N=2,\rho=1\).
Unequal powers force nonconstancy for large \(p\).
For one label the constant row \((1,R_h^{-T})\) already works and its rational denominator has logarithm \(H_h\).

There is also a necessary limitation on improvements to (14).
Under the [candidate result of C928 v4, (2)](Yin_C_G0928_v4.md#statement), when the ratios \(R_{h_i}^T\) are pairwise distinct and \(\rho T\ge4\), a degree bound \(CTP\) for arbitrarily large \(p\) at just one target implies
\[
                     N-1\le\mathcal B(1,s,\max(1,4C/\rho)).
\]
Indeed the other \(N-1\) distinct integer labels must be zeros of a single nonzero polynomial in one variable of at most this degree.
This consequence uses v4 only at the two-row interface.
The explicit equalizer, repeated-label failure and all preceding calculations are independent of its obstruction theorem.

<a id="limits"></a>
## Remaining costs and scope

The menu needs a method to pass from (12) and simultaneous jets to estimates for the actual tensors.
For comparison, in [Ope26l](../audits/literature/Ope26l/readme.md), §§11.3 and 12.1–12.2, pp. 52–57, (11.5)–(11.6) and (12.3)–(12.5), the upper estimate uses an enlarged stack \(U'\) and pays for \(m(H(U')-H(U))\).
In the notation of that source the test introduces wires of dimensions \(m\) and \(d_V^n\) between \(A,T\).
The ideal comparison keeps a packet wire of dimension \(b^n\), and copying the position to \(L\) incurs the detour through \(L\).
The two error terms at each tested position contain the single-factor error on the distinguished input and the mismatch error paired with the shorter insertion tensor.
The ideal comparison is not asserted there to be a tensor restriction of the test output.
The delegate inspected those passages for these costs only.
We have no bounds here for the corresponding transport ranks or a residual gain after these charges, and invoke no geometric functional theorem.

The examples of genuine integral inputs stay in fixed positive measure windows.
For the separate bounded type IV proposal, [C147 v200](Yin_C_G0147_v200.md#radii) already forces both input radii and the intermediate Pisot root to escape on any sequence of monic type IV representations with Salem outputs tending to one.
The [bounded limiting contact](Yin_C_G0914_v9.md#contact) and [smallest quadratic triple](Yin_C_G0914_v20.md#height) therefore supply no such sequence.
The argument leaves open escaping type IV parameters, additional relations on genuine orbits, and decoders with more variables or growing probe ranks.
Neither the finite comparisons nor the degree estimate for the resultant proves either alternative of the [unrestricted contract](../tasks/Yin_T_G0002_v1.md#contract).

## Assessment history

### Decision trace-and-resultant-comparisons

| Field | Value |
| --- | --- |
| date | 2026-12-13T06:44 |
| status | proved |
| reason | The trace substitutions transport both jet ideals and energy within the stated degree bounds. The examples distinguish the full doubling resultant from the same-degree trace observations. The repeated value must include the target, and the denominator exponent threshold can depend on the leading coefficient, as checked in R1675. No tensor gain or universal recovery follows. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Test of trace information](#statement) | All three calibrations and (1)–(14), including repeated targets, parameter order and the limited role of the height calculation. |
| argument | [Dimensions](#counts) | Monomial, energy and jet counts and the example. |
| argument | [Substitution](#energy) | Slot weights, degree, energy, translation, order and inverse. |
| argument | [Trace coordinates](#chains) | Native arithmetic primes, polynomial changes, realized overlaps and the two divisibility tests. |
| argument | [Cancellation](#euler) | Both signs, degree and packet range. |
| argument | [First discrepancy](#late) | Actual integral family at positive measure bounded away from zero. |
| argument | [Comparison](#padding) | Equal degree and traces, torsion support, root behaviour and resultant test. |
| argument | [Full resultant](#resultant) | Perturbed lines, leading term and denominator exponents. |
| argument | [Degree](#degree) | Resonances and uniformity in the power only. |
| argument | [Explicit example](#example) | Cube roots, leading coefficient, pole and irreducibility threshold. |
| argument | [Local savings](#cost) | Ranks and the place-dependent minimum before transport. |
| argument | [Interpolation](#interpolation) | Target value, separated labels, energy and required degree. |
| argument | [Limits](#limits) | Packet costs and restricted type IV comparison. |
| dependency | [Bounded rows](Yin_C_G0928_v4.md#statement) | (1)–(2) at one variable and two rows with all target differences. |
| dependency | [Slot laws](Yin_C_G0928_v4.md#witt) | Integer map and integral Witt operations. |
| dependency | [Translation](Yin_C_G0928_v4.md#derivatives) | Formal expansion and inclusive jets. |
| dependency | [Prefix completion](Yin_C_G0345_v138.md#statement) | (1), with the packet formula and the measure bound in the cost argument. |
| dependency | [Disjointness](Yin_C_G0345_v148.md#labels) | Fresh primes and conductor blocks. |
| dependency | [Doubling discrepancy](Yin_C_G0147_v118.md#order) | Second family and first index, with the irreducibility and measure calculation in its window argument. |
| dependency | [Progression](Yin_C_G0345_v129.md#progression) | Positive Salem family and convergence. |
| dependency | [Denominator line](Yin_C_G0910_v16.md#irreducibility) | Fixed-prime factorization on the specified tail. |
| dependency | [Root comparison](Yin_C_G0910_v16.md#powers) | Perturbation with the stated power degrees, signature and denominators. |
| dependency | [Supremum bound](Yin_C_G0345_v73.md#determinant) | Integer part of the square root of the degree. |
| dependency | [Companion calculation](Yin_C_G0217_v2.md#argument) | First section only, full multiplicities and prime two. |
| dependency | [Radii](Yin_C_G0147_v200.md#radii) | Escape for all three radii under the stated monic hypotheses only. |
| support | [Measure](../audits/literature/Den09/Yin_U001.md#mahler-measure) | Total logarithm including the leading scalar. |
| support | [Ghost coordinates](Yin_C_G0926_v24.md#powers) | Hesselholt attribution, formula and congruence method only. |
| support | [Definition of jets](../audits/literature/Ope26l/Yin_U001.md#ope26l-u001) | Degree and energy convention, and source comparison of the listed costs only. |
| support | [Divisibility](../audits/literature/Ope26m/Yin_U001.md#ope26m-u001) | Direction of Lemma 6.2 in the contrast with a product. |
| review | [R1675](../audits/reviews/Yin_R_G1675_v1.md#finding) | Independent complete mathematical check, direct source readings and precise limits for valuation, target labels and transport. |

## Current assessment

[Selected decision](#decision-trace-and-resultant-comparisons)
