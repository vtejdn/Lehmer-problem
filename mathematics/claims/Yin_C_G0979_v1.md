---
author: Yin
---

# A bounded number of occupied residue classes at arbitrary moduli

<a id="statement"></a>
## Passing to a subgroup of bounded index

I developed this argument for Sheng Yin in draft D189 on 29 December 2026 UTC in [the rotation test](../strategies/Yin_S_G0057.md#cyclotomic) under [the individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) of [Lehmer's problem](../tasks/Yin_T_G0002_v1.md#contract).
It extends [the factorization at large primes](Yin_C_G0345_v904.md#statement) by allowing the rotation group to shrink by a bounded index.
The proof uses the estimates and arguments of that version, with the modifications below.

Use [total logarithmic Mahler measure](../audits/literature/Den09/Yin_U001.md#mahler-measure) with probability arclength and natural logarithms.
Write \(\ell\) for the sum of absolute coefficients and \(\mu_d\) for the group of \(d\)-th roots of unity.
Fix \(k\ge1\).
There are positive integers \(H_k,B_k,C_k\) and a real \(0<\delta_k<\log 2\) such that the following holds for every integer \(q\ge1\).
Suppose \(F\in\mathbb Z[z]\), \(F(0)=1\), \(m(F)<\delta_k\) and \(|\operatorname{supp}F\bmod q|\le k\).
Then for some \(d\mid q\) with \(q/d\le H_k\),
\[
 F(z)=G(z^d)T(z),\qquad G,T\in\mathbb Z[z],\qquad G(0)=T(0)=1,
\]
\[
 T(z)=\prod_{d\nmid n}(1-z^n)^{a_n},\qquad
               \sum_{d\nmid n}|a_n|\le B_k,\qquad \ell(T)\le C_k.       \tag{1}
\]
The product uses positive indices and integer exponents of either sign.
In particular all nonzero nontorsion roots occur in full \(\mu_d\)-orbits with equal multiplicity.
For an arbitrary nonzero integer polynomial of measure below \(\delta_k<\log 2\), remove the initial monomial and choose the sign to normalize the constant coefficient by the root formula.
This keeps the number of occupied classes and the nonzero roots with multiplicity.

The index loss in (1) matters even at zero measure.
For \(q=2b\) with \(b\ge1\), the polynomial \(1+z^b=(1-z^{2b})/(1-z^b)\) has two classes.
Since its degree is below \(q\), taking \(d=q\) would force \(G=1\).
The unique signed expansion would then require the forbidden index \(2b\) in \(T\).
One can take \(d=b\).

<a id="reduction"></a>
## Orders of bounded combinations

Take any sequence with \(q_i\to\infty\), \(m(F_i)\to0\) and at most \(k\) classes as in the statement.
We will prove (1) on a subsequence, for fixed \(B_k,C_k\) depending only on \(k\), with \(q_i/d_i\) bounded on that subsequence.
After a subsequence label the occupied residues \(r_{i,1}=0,\ldots,r_{i,s}\) with \(s\) fixed.
By diagonal extraction, for every \(v\in\mathbb Z^s\) the additive order of \(\sum_j v_j r_{i,j}\) modulo \(q_i\) is eventually constant or tends to infinity.
The vectors of bounded order form a subgroup of \(\mathbb Z^s\), since the order of a sum divides the product of the orders.
It is finitely generated, as follows by induction on the dimension using a generator of its image on the first coordinate and generators of the kernel.
Take \(h\) to be the least common multiple of the eventual orders of a finite generating set, with \(h=1\) for an empty set.
Then \(h\mid q_i\) eventually.
Put \(d_i=q_i/h\).
The kernel of reduction modulo \(d_i\) has order \(h\) and contains every element killed by \(h\).
Thus for each fixed \(v\) the reduced combination eventually vanishes or its order tends to infinity, since reduction loses at most a factor \(h\) in the order.

Identify residues that become equal modulo \(d_i\), and use representatives in \([0,d_i)\).
The equality pattern eventually stabilizes by the preceding property.
Dropping the sequence index, write \(S\) for the resulting set modulo \(d\) and \(l=|S|\).
For every fixed integer \(M\), the minimum order of a nonzero combination of elements of \(S\) with sum of absolute multipliers at most \(M\) tends to infinity, with empty minimum \(+\infty\).
This follows by taking the minimum over finitely many vectors.
In particular it holds for all pairwise differences.

Write \(F=\sum_{r\in S}z^r U_r(z^d)\) and divide out \(G(z^d)\) for the gcd \(G\) of the \(U_r\), normalized at zero.
This preserves the occupied residues, leaves an integral polynomial \(P\) of constant term one and gives \(m(P)\le m(F)\), exactly as in [the prime reduction](Yin_C_G0345_v904.md#method).
The row vector after division has no common complex zero, using the row of residue zero at the origin.
If \(l=1\) then \(P=1\).
Take \(l\ge2\) below and write \(\mu=m(P)\).

<a id="estimates"></a>
## The grid and the first unaccounted Euler factor

For \(\sum_{r\in S}|b_r|^2=1\) and \(0<\epsilon<1\) we still have [the grid estimate (4)](Yin_C_G0345_v904.md#rotations) in the form
\[
 \frac1d\#\{\zeta\in\mu_d:|\textstyle\sum_r b_r\zeta^r|\le\epsilon\}
         \le c_l\epsilon^{1/(l-1)}+o(1),                                  \tag{2}
\]
uniformly in the coefficients and \(\epsilon\) along this subsequence.
Choose integers \(B\to\infty\) so slowly that \(B^{l-1}\) is less than every order of a difference of two distinct residues.
Divide the unit cube in \(l-1\) dimensions into \(B^{l-1}\) boxes.
Use the fractional parts of \(jr/d\) for \(r\ne0\) and \(0\le j\le B^{l-1}\).
Two points in one box give \(1\le a\le B^{l-1}\) with representatives \(e_r\equiv ar\bmod d\) satisfying \(|e_r|\le d/B\).
These representatives are distinct by the order condition.
The dilation need not be invertible.
For each coset of the image of the \(a\)-th power map choose \(\eta\) in that coset and sample \(\eta w^a\) with \(w\) uniform on \(\mu_d\).
This samples the coset uniformly and gives the sum \(\sum_r b_r\eta^r w^{e_r}\).
Its circle supremum is at least one by orthogonality.
The [measurable-set Turán–Nazarov inequality](../audits/literature/BS13/Yin_U001.md#bs13-u001) bounds the circle sublevel fraction by \(c_l\epsilon^{1/(l-1)}\) for these pure frequencies.
The squared modulus minus \(\epsilon^2\) has at most \(4d/B\) zeros unless constant, by the frequency width, and the constant case has empty sublevel set.
The grid error is \(O(B^{-1}+d^{-1})\) by counting the resulting arcs and isolated points.
Averaging the cosets gives (2).

Use the unique [formal expansion](Yin_C_G0345_v904.md#method) \(P=\prod_{n\ge1}(1-z^n)^{a_n}\) and call \(n\) active when \(a_n\ne0\) and \(d\nmid n\).
Let \(J\) be the next active index after a completed stage.
The product \(T_0\) of all earlier active factors is assumed polynomial, with both \(\ell(T_0)\) and the sum of earlier absolute active exponents bounded by \(A\ge1\).
Initially \(T_0=1\).
Since the inactive factors are in \(\mathbb Z[[z^d]]\), for \(\zeta\in\mu_d\) we have
\[
            P(\zeta z)T_0(z)-P(z)T_0(\zeta z)=O(z^J).
\]
All zeros of \(T_0\) lie on the circle by its binomial numerator.

The [local estimate (A')](Yin_C_G0345_v904.md#area) holds for the full rotation envelope along this sequence.
Indeed the orbit argument there uses the group only for orthogonality of the \(l\) distinct characters, the mean zero count over the group and the uniform sublevel estimate (4).
In its contradiction proof the failing rotations occupy over a quarter of the grid.
At the threshold \(\sqrt l\, e^{-\sqrt M}\) for the rescaled mass \(M\to\infty\), (2) makes the exceptional proportion tend to zero even within this subset.
This gives the same single scalar logarithm agreeing with the upper envelope up to a vanishing normalized error in local \(L^1\), contradicting the normalized mass as there.
The constants can depend just on \(l\), since a sequence of failures with both the minimum order of a pairwise difference and the failed constant tending to infinity gives the same contradiction.
Consequently [the radial estimate (B)](Yin_C_G0345_v904.md#height) gives
\[
 \int_{\mathbb T}\log\max_{\zeta\in\mu_d}
       |P(\zeta e^{-1/(LJ)}z)|\,d\nu(z)\le C(l,A)(1+\log L),\qquad L\ge1,
\]
where \(\nu\) is probability arclength.
Its covering and absorption argument uses (A'), the displayed order of vanishing, the bound on \(T_0\), and [Jensen's formula](../audits/literature/Hay59/Yin_U001.md#hay59-u001) for the zero counts of the rotations, all of measure \(\mu\le1/4\) eventually.

<a id="prefix"></a>
## Removing multiples after inversion

For each fixed integer \(L\ge2\) put \(N=LJ\).
In [the prefix argument (9)–(14)](Yin_C_G0345_v904.md#prefix), take \(\lambda_n=[z^n]\log(P/T_0)\).
For \(d\nmid n\) every divisor \(m\mid n\) also satisfies \(d\nmid m\), so
\[
        \lambda_n=-\sum_{um=n,\ m\ge J}a_m/u.
\]
The coefficient difference in the rotated logarithms has the multiplier \(1-\zeta^n\), which kills the inactive indices and their harmonics.
Thus the reflected factors, analytic cutoff and Parseval error estimate there apply through the first \(j\) active indices \(n_1<\cdots<n_j\) in \([J,N]\).
The only averaging needed to correct the prefix uses \(\mathbb E_{\zeta\in\mu_d}(1-\zeta^n)=\mathbf1_{d\nmid n}\).
Writing \(S_j=\sum_{i\le j}|a_{n_i}|\), this gives the polynomial \(W\) of zero constant term with
\[
 [z^n]W=\mathbf1_{d\nmid n}\lambda_n\quad(1\le n\le n_j),\qquad
 \|W\|_1\le C(l,A)\log^2(2L)+C(1+\log L)\sqrt\mu\,S_j .
\]
Here and below the \(L^1\) norm uses probability arclength.

With the Möbius function \(\mu_{\rm M}\), form
\[
 V_0=-\sum_{b=1}^{L}\frac{\mu_{\rm M}(b)}b W(z^b),\qquad
 V=V_0-\frac1d\sum_{\zeta\in\mu_d}V_0(\zeta z).
\]
For \(d\nmid n\) and \(n\le n_j\) the coefficient in \(V_0\) is \(a_n\) if \(n\ge J\), zero otherwise.
Indeed every term from \(m\ge J\) with \(m\mid n\) has all divisors of \(n/m\le L\) included, giving the multiplier \((m/n)\sum_{b\mid n/m}\mu_{\rm M}(b)\).
The second operation erases all multiples of \(d\), including those created by substitution when \(b\) shares a divisor with \(d\).
It changes no other coefficient and costs at most a factor two in norm.
The first \(j\) nonzero coefficients of \(V\) are therefore exactly the required integers.
Since \(\|V\|_1\le2(1+\log L)\|W\|_1\), [the ordered inequality](../audits/literature/JKS24/Yin_U001.md#jks24-u001) gives
\[
 \sum_{i=1}^{j}\frac{|a_{n_i}|}{i+1}
    \le C(l,A)\log^3(2L)+C\log^2(2L)\sqrt\mu\, S_j .
\]
The absorption in [the proof of (C)](Yin_C_G0345_v904.md#prefix) now gives, eventually for each fixed \(L\),
\[
             \sum_{J\le n\le LJ,\ d\nmid n}|a_n|
                     \le \exp\big(C(l,A)\log^3(2L)\big).                 \tag{3}
\]
In fact one first takes a rank \(j_0\) whose harmonic sum exceeds twice the first term on the right of the preceding weighted inequality, and then takes \(\mu\) small enough to absorb the last term at every rank through \(j_0\).
The integer lower bound excludes reaching \(j_0\), and using the actual last rank bounds the sum, enlarging \(C(l,A)\).

<a id="lift"></a>
## Why all active indices being lifted have large order

We use the stages in [the grouping proof](Yin_C_G0345_v904.md#termination).
At each stage after the first the last earlier active index is \(o(J)\).
Thus \(\deg T_0<J\) eventually, since its binomial numerator has degree at most \(A\) times the last earlier index.
Suppose all earlier active residues have orders tending uniformly to infinity.
For the first stage this is vacuous.
We show the same for the active indices through \(N=LJ\) with \(L\) fixed.

Erase all inactive Euler factors formally and put
\[
        R=P\prod_{d\mid n}(1-z^n)^{-a_n}\in\mathbb Z[[z]].
\]
Its support lies over \(S\) since the multiplier uses only powers of \(z^d\).
It agrees with \(T_0\) below \(J\), hence every exponent in \(T_0\) lies over \(S\).
For a new active \(n\le N\), the coefficient \([z^n]R\) is \(-a_n\) plus the coefficient supplied by \(T_0\) and earlier new factors.
If \(n\bmod d\notin S\) the latter coefficient must therefore be nonzero.
At least one contributing term represents \(n\) as an exponent of \(T_0\) plus a sum of at most \(L\) earlier new indices counted with repetitions, because each costs at least \(J\).
This also applies to negative exponents in the Euler product by geometric series.
Consequently, by induction in increasing order every new active residue is a sum of boundedly many members of \(S\).
For example, starting at \(1\), the recurrence \(b\mapsto1+Lb\) for the bound need be applied at most the right side of (3) times.
The resulting bound depends on \(l,A,L\) alone.
Each active residue is nonzero, so [the reduction of orders](#reduction) applies simultaneously to all these indices.

For [the lift (16)–(17)](Yin_C_G0345_v904.md#lift) take \(\mathcal I\) to consist of all active indices through \(N\) and all exponents of \(T_0\).
Its size is bounded by the hypotheses on \(A\), integrality of \(T_0\) and (3).
Choose a fixed integer \(B>10(L+A+1)\).
The same box argument as for (2) gives \(1\le a\le B^{|\mathcal I|}\) with \(|e_n|\le d/B\) for \(n\in\mathcal I\), where \(e_n\) is the centered representative of \(an\bmod d\) with a fixed tie convention.
All active \(e_n\) are nonzero eventually by the preceding order bound.
The argument clearing the old denominator and lifting the new product through degree \(N\) uses only congruence and the bound on sums of at most \(A+1\) or \(L+1\) representatives.
These sums have absolute value below \(d/2\), so each is the centered representative of the resulting degree after dilation.
Thus the earlier identity lifts exactly and the new prefix has terms \(z^j y^{e_j}[z^j]R\) through \(N\).
It uses at most \(l\) powers of \(y\) since \(e_j\) depends only on \(j\bmod d\).
This step allows collisions in the dilation.

<a id="end"></a>
## A bound independent of the number of stages

Apply [the quadratic estimate (18)–(21)](Yin_C_G0345_v904.md#quadratic) to this lift.
For each fixed integer \(D\ge2\), the damping at \(t=1/D\) uses (3) through the finitely many ranges up to the chosen \(L>D\).
The series majorant in (18) converges with the changed constant in (3).
All signed binomials have nonzero \(y\)-exponent, giving zero logarithmic mean in \(y\) after damping, and the lifted prefix still has at most \(l\) powers of \(y\).
These are the hypotheses for the sublevel and fourth moment argument giving (20) with a bound depending only on \(l\).
Orthogonality and Möbius inversion there operate on the actual pairs \((n,e_n)\), with distinct first coordinates for distinct active indices.
They require no injectivity of dilation on all residues.
We obtain, eventually for every fixed \(D\),
\[
                   \sum_{1\le n\le DJ,\ d\nmid n}|a_n|\le B_l,          \tag{4}
\]
with \(B_l\) depending only on \(l\), including every preceding stage.

When a group ends by \(DJ\) and the next active index divided by \(J\) tends to infinity, choose fixed \(L>lB_lD+D\).
The lift through \(LJ\) then involves just the preceding and current groups.
By (4) its binomial numerator and denominator have combined \(z\)-degree at most \(B_lDJ\) and each has length at most \(2^{B_l}\).
The highest \(y\)-coefficient of the denominator is a signed monomial since each active \(e_n\ne0\).
Thus [the division argument (22)–(25)](Yin_C_G0345_v904.md#gap) gives a polynomial product of all completed groups with length bounded by \(C_l\) depending only on \(l\).
This supplies the next \(T_0\) and permits \(A=\max(1,B_l,C_l)\).
The order condition for the earlier indices persists by the preceding proof at this fixed \(L\).

For clarity, if the full active sum exceeds \(B_l\) infinitely often, list the first \(B_l+1\) active indices with absolute multiplicities on that subsequence.
Pass to limits of adjacent ratios in \([1,\infty]\) and separate groups at infinite limits.
Each group is contained in \([J,DJ]\) for a fixed \(D\), and every group before the last includes full multiplicities and is followed by the required gap.
This justifies precisely the stage assumptions above.
Iterating the division step up to the last group, (4) there counts at least \(B_l+1\), a contradiction.
On a further subsequence of fixed total multiplicity at most \(B_l\), apply the same steps to the entire list, using division also on the last group since there are no later indices.
This gives a polynomial \(T\) for the entire active product of length at most \(C_l\), with all active orders tending uniformly to infinity.
The empty product satisfies the same conclusion.

By its Taylor expansion \(P/T\) is invariant under \(\mu_d\).
A finite pole would be nonzero and would give a full orbit of poles, hence zeros of the binomial numerator of \(T\).
On such an orbit \(1-z^n\) vanishes on at most the fraction \(\gcd(n,d)/d\), the reciprocal of the order of \(n\bmod d\).
There are at most \(B_l\) numerator factors and these fractions tend uniformly to zero.
This rules out a finite pole.
Thus \(P/T\) is a polynomial in \(z^d\) with integer coefficients by the formal expansion.
Its base polynomial divides every row of \(P\), so equals one by the gcd and normalization.
Restoring \(G(z^d)\) proves (1) on the chosen subsequence.

Take maxima for \(B_k,C_k\) over \(l\le k\), including the trivial one-row case.
If no uniform \(H_k,\delta_k\) existed, choose a failure for \(H_k=i\) and \(\delta_k=1/i\).
Necessarily \(q_i>i\), since \(d=1\), \(G=F\), \(T=1\) would otherwise work.
The subsequence argument gives a fixed index \(h=q_i/d_i\) on a subsequence and hence a contradiction for \(i\ge h\).
The bounds are qualitative and do not give a gap for unrestricted numbers of classes.

## Assessment history

### Decision moduli

| Field | Value |
| --- | --- |
| date | 2026-12-29T13:02 |
| status | proved |
| reason | I accept the factorization at fixed class count. R2668 checks how bounded index reduction removes the bounded orders and how the prefix projection and the pole count work for composite moduli. Neither the modulus nor its prime factors need be bounded. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Arbitrary moduli](#statement) | All quantifiers, (1), normalization, root orbits and the necessity of index loss. |
| argument | [Order reduction](#reduction) | Subsequence, bounded orders, subgroup, coalescence, gcd and one row. |
| argument | [Grid and radius](#estimates) | Coset sampling, uniform (2), first discrepancy, local mass and radial mean. |
| argument | [Coefficient recovery](#prefix) | Correction, inversion, projection, ordered ranks, absorption and (3). |
| argument | [Active orders](#lift) | Support recursion, simultaneous divergence and both lifted identities. |
| argument | [Conclusion](#end) | Uniform (4), division, finite grouping, pole exclusion, row quotient and thresholds. |
| support | [Prime comparison](Yin_C_G0345_v904.md#statement) | Large-prime factorization, row gcd and normalization compared with (1). |
| dependency | [Primitive rows](Yin_C_G0345_v904.md#method) | Row reduction, unique formal expansion and stage hypotheses. |
| dependency | [Grid estimate](Yin_C_G0345_v904.md#rotations) | Compression and continuous sublevel estimate in (4), replacing prime permutation. |
| dependency | [Riesz mass](Yin_C_G0345_v904.md#area) | Orbit case (5) and (A'), disk selection, Green kernels and harmonic limit. |
| dependency | [Radial mean](Yin_C_G0345_v904.md#height) | Center, depth estimates, feedback and change of radius in (6)–(8) and (B). |
| dependency | [Damped prefix](Yin_C_G0345_v904.md#prefix) | (9)–(14), ordered inversion with modified deletion and absorption in (C). |
| dependency | [Signed lift](Yin_C_G0345_v904.md#lift) | (16)–(17), cleared denominators and sparse prefix under the new dilation. |
| dependency | [Logarithmic mean square](Yin_C_G0345_v904.md#quadratic) | (18)–(21), uniform tails, moments and divisor count on actual pairs. |
| dependency | [Division](Yin_C_G0345_v904.md#gap) | Degree, precision, integral division and length bound in (22)–(25). |
| dependency | [Grouping](Yin_C_G0345_v904.md#termination) | Multiplicities, both grouping arguments and invariant quotient with changed orbit count. |
| dependency | [Total measure](../audits/literature/Den09/Yin_U001.md#mahler-measure) | Probability convention, integrability and one-variable root formula. |
| dependency | [Measurable sets](../audits/literature/BS13/Yin_U001.md#bs13-u001) | Theorem 2.1 for the compressed grid and the damped Laurent prefix. |
| dependency | [Centered formula](../audits/literature/Hay59/Yin_U001.md#hay59-u001) | Radial means, signs, multiplicity and boundary zeros. |
| dependency | [Ordered inequality](../audits/literature/JKS24/Yin_U001.md#jks24-u001) | Theorem 1.1(i), single period, rank weights and arbitrary tail. |
| review | [R2668](../audits/reviews/Yin_R_G2668_v1.md#finding) | Independent review of the factorization, the changes to the earlier proof and the loss of index. |

## Current assessment

[Selected decision](#decision-moduli)
