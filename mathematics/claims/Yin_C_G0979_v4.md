---
author: Yin
---

# Four rotations and logarithmic energy on the coordinate axes

On 29 December 2026 UTC I tested the [first possible loss in the rotation count](Yin_C_G0979_v2.md#rank) in draft D193 as a research delegate for Sheng Yin in [S57](../strategies/Yin_S_G0057.md#relative) under [the individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) of [the common Lehmer problem](../tasks/Yin_T_G0002_v1.md#contract).
The question is whether at rank three one can replace four by three in that count, allowing a change of its two constants.
I obtain an exact reduction to at most three coordinate axes, an exclusion of three axes under conditions on the first exponents and a rigidity result on two axes.
These arguments leave the full rank-three question open.

Use [total logarithmic Mahler measure](../audits/literature/Den09/Yin_U001.md#mahler-measure), natural logarithms, probability arclength \(\nu\) on \(\mathbb T\) and its products.
Write \(\mu_b\) for the group of \(b\)-th roots of unity and \(\operatorname{ord}_b(n)=b/\gcd(n,b)\) for additive order.
All assertions about sequences allow passage to subsequences, and the sequence index will usually be suppressed.

<a id="axes"></a>
## Reduction of a possible counterexample

Suppose no constants \(B,\epsilon\) give the bound \(|A^{Bt}|\le3\) for the inputs of [C979 v2](Yin_C_G0979_v2.md#statement) of rank at most three and measure below \(\epsilon\).
Here \(t\) is the order of the stabilizer of the nonempty multiset of nonzero nontorsion roots.
Take \(B=i!\) and \(\epsilon=1/i\) at index \(i\) and retain four rotations \(\zeta_j\) with distinct \(Bt\)-th powers.
For each pair the order of \((\zeta_j/\zeta_k)^t\) tends to infinity.
Remove the initial monomial from the integer polynomial \(F\) and normalize \(F(0)=1\) by a sign, using the root formula for \(m(F)<\log 2\).
This preserves all ranks, the measure and \(t\).
The four columns form a minimal dependence eventually by [C979 v2](Yin_C_G0979_v2.md#rank) for rank two.
Write its coefficient equations as
\[
           \sum_{j=1}^4 c_j\zeta_j^n=0,\qquad
                   n\in S=\operatorname{supp}F,\qquad c_j\ne0.       \tag{1}
\]

I claim that eventually every row in (1) splits into opposite pairs.
Take the \(c_j\) to be the signed minors of three fixed independent rows.
Each equation is now a sum of 24 signed roots of unity.
Put \(W=\prod_{p\le24}p\) over primes.
In each sum, grouping the terms by the \(W\)-th powers of the unsigned roots gives zero in each group.
Indeed for each prime dividing a common order apply the [cyclotomic grouping of C979 v2](Yin_C_G0979_v2.md#minor), retaining the sign in the coefficient field.
The argument applies to each vanishing subsum of length at most 24, so the successive groupings may be intersected.
They keep the entire primary component for \(p>24\) and remove at most one power of a smaller prime.

Join two of the four columns when terms from them occur in one group.
An isolated column is impossible by \(c_j\ne0\).
A disconnected graph therefore gives two cancelling pairs.
On rows where the graph is connected, choose a spanning tree and a pair of terms witnessing each of its edges.
Each edge \(j,k\) prescribes a fixed value of \((\zeta_j/\zeta_k)^{Wn}\).
The three values determine those for every pair of columns by multiplication along the tree.
There are boundedly many choices, independently of the orders.
If at most one partition into cancelling pairs occurs on the disconnected rows, fix a pair \(j,k\) in that partition, or any pair if there are no such rows.
The value of \((\zeta_j/\zeta_k)^n\) is fixed on the disconnected rows.
Consequently \(S\) occupies boundedly many classes modulo the order of \((\zeta_j/\zeta_k)^W\).
By [C979 v1](Yin_C_G0979_v1.md#statement) this order divides a bounded multiple of \(t\), a contradiction along any such subsequence.

Thus two different partitions occur.
Within each pair the two \(|c_j|\) agree, so all four agree.
Four complex numbers of the same positive modulus summing to zero always split into opposite pairs.
Indeed if the sum of the first two is nonzero, its half is the midpoint of a unique chord of the centered circle, allowing a double endpoint, so the other two are the negatives of its endpoints.
A zero first sum gives the conclusion directly.
This proves the claim without any exceptional rows.

Let \(B_3\) be the constant of C979 v2, and \(L\) the least common multiple of the six ratio orders.
For each prime \(p\) with \(v_p(L)>v_p(2B_3 t)\), the \(p\)-primary components of the four rotations after powering by \(B_3t\) split as two equal pairs by the [multiplicity assertion](Yin_C_G0979_v2.md#statement).
Index the three possible partitions by \(j=1,2,3\).
For each \(j\) take the product \(a_j\) of \(p^{v_p(L)-\mathbf1_{p=2}}\) over these primes of type \(j\).
The products are pairwise coprime.

For each \(j\), all rows admitting a cancelling partition different from \(j\) lie in one class \(r_j\bmod a_j\).
To verify this at a prime of type \(j\), relabel that partition as \(14|23\).
For either other partition, its edge ratios have full \(p\)-part \(p^{v_p(L)}\), since the entries within \(14\) and \(23\) differ by ratios of \(p\)-part at most \(p^{v_p(B_3t)}\).
Thus the rows of either one partition agree modulo \(p^{v_p(L)}\).
If \(n\) admits \(12|34\) and \(n'\) admits \(13|24\), both give the same value of
\[
             \left(\frac{\zeta_1\zeta_4}{\zeta_2\zeta_3}\right)^n
                      =\frac{c_2c_3}{c_1c_4}.
\]
The ratio inside parentheses is \((\zeta_1/\zeta_2)^2\) times two within-pair ratios.
Its \(p\)-part has order \(p^{v_p(L)-\mathbf1_{p=2}}\), since this strictly exceeds \(p^{v_p(B_3t)}\).
This proves the asserted common class.
In particular
\[
 \boxed{\quad n\in S\ \Longrightarrow
      n\equiv r_j \pmod {a_j}\ \text{for all but at most one }j.\quad}  \tag{2}
\]
Since \(0\in S\), at most one \(r_j\) is nonzero.

Pass to a subsequence so each \(a_j/\gcd(a_j,t)\) is bounded or tends to infinity.
At least two tend to infinity.
Otherwise take an edge of the sole unbounded type, or any edge if there is none.
Its ratio order divides \(2B_3t\) times a bounded integer, since at primes of the edge's own type its order already divides \(B_3t\) in that primary component, and the factor two removed from the products costs at most another two.
This contradicts the choice of rotations.
For each of the unbounded types the number of occupied residues modulo \(a_j\) tends to infinity by C979 v1.
Discard the bounded types in (2).
This gives either two or three axes with all the retained moduli tending to infinity.

In particular failure of the rank-three bound is equivalent to the existence of a sequence with \(m(F)\to0\), a nonempty multiset as above, and (2) for just two coprime moduli with \(a_j/\gcd(a_j,t)\to\infty\) for both.
For necessity simply retain two moduli in (2).
For sufficiency let \(x,y\) be primitive roots of orders \(a_1,a_2\), respectively.
The rotations by \(1,x,y,xy\) have rank at most three because
\[
               (1-x^{n-r_1})(1-y^{n-r_2})=0\qquad(n\in S).
\]
For any fixed \(B\) their \(Bt\)-th powers are eventually distinct since \(x^{Bt},y^{Bt}\) have coprime orders tending to infinity.

<a id="statement"></a>
## Restrictions from the first exponents

In the rest of the argument assume \(F\in\mathbb Z[z]\), \(F(0)=1\), \(m(F)=\mu\to0\) and (2) for two or three pairwise coprime moduli.
The deductions now allow zero measure and need no stabilizer hypothesis.
Call the axes centered if all \(r_j=0\).
For centered axes let \(p_j\) be the least exponent in \(S\) nonzero modulo \(a_j\), assumed to exist, and put \(M=\max_j p_j\).
Assume
\[
 \operatorname{ord}_{a_j}(p_j)\longrightarrow\infty,\qquad
 p_j\ge\delta M,\qquad |p_j-p_k|\ge\delta M\quad(j\ne k)              \tag{3}
\]
for a fixed \(\delta>0\).

* Three centered axes under (3) are impossible.
  In fact the smallest \(p_j\) needs neither a lower bound nor a condition on its order in its residue group.
  It suffices to impose (3) on the other two.
* For two centered axes put \(d=a_1a_2,\ p=p_1,\ q=p_2\).
  The coefficients \(\alpha=[z^p]F,\ \beta=[z^q]F\) are eventually signs.
  When \(d/M\to\infty\), for each fixed \(C>0\) eventually
  \[
       F(z)\equiv T(z):=\frac{1-\alpha\beta z^{p+q}}
                   {(1-\alpha z^p)(1-\beta z^q)}
                     \pmod {z^{\lfloor CM\rfloor+1}} .                 \tag{4}
  \]
  In this case let \(J\) be the first degree of disagreement with \(T\).
  It is finite since the rational function has infinitely many nonzero coefficients.
  On any subsequence with \(J/d\to0\) one must have \(J\mu\to\infty\).
  The [mixed coefficient bound](#mixed) below also holds without \(d/M\to\infty\).
* For three axes with \(r_1\ne0\), suppose \(\operatorname{ord}_{a_1}(r_1)\to\infty\).
  Use the same definitions of \(p_2,p_3\), labeling the axes so that \(p_3<p_2=M\).
  Assume (3) for \(j,k=2,3\).
  These conditions are impossible as well.
* For [two axes with one shifted class](#shift), the two possible initial configurations give a denominator built from a polynomial of degree at most two in (16) or the [product of two binomials](#twochanges), under the order and scale hypotheses there.

All these conclusions still hold with \(\mu M\) bounded in place of the separation of the \(p_j\), retaining the indicated lower bounds and order hypotheses.
In particular the restriction on the relative size of \(d\) in (4) concerns the first exponents, which can be much smaller than the degree.

We prove the two-axis estimates first, together with the case of three shifted axes where
\[
        w=\min\{n\in S:a_2a_3\mid n,\ a_1\nmid n\}\ge p_3,
                 \qquad\min\varnothing=\infty .
\]
The [remaining three-axis cases](#third) will use just the two-axis estimates after forgetting the first modulus.

<a id="radius"></a>
## Passing from two rotations to a bound on the logarithm

Put \(d=\prod_j a_j\) also for three axes, \(r_N=e^{-1/N}\) and
\[
  D_N(\omega)=\int\left|\log\left|
                 \frac{F(\omega r_N z)}{F(r_N z)}\right|\right|d\nu(z)
                   \qquad(\omega\in\mu_d).
\]
We will use
\[
    \sup_{\omega\in\mu_d} D_{LX}(\omega)\ll 1+L^{1/2}
                           \qquad(L\ge1)                             \tag{5}
\]
first with \(X=M\), and later with \(X=J\) assuming the agreement in (4), \(J/M\to\infty\) and \(J\mu\) bounded.
The constants can depend on the fixed bounds in the hypotheses.

For distinct coordinate groups choose shifts \(x\in\mu_{a_j},y\in\mu_{a_k}\).
When the classes are centered the four rotations with multipliers \(1,x,y,xy\) have vanishing alternating sum.
For the pair \(2,3\) this also holds when \(r_1\ne0\).
The first three independent coefficient rows occur at \(0,p_j,p_k\) in some order after the constant row, provided \(x^{p_j}\ne1,\ y^{p_k}\ne1\).
Indeed the three row shapes are
\[
             (1,1,1,1),\quad (1,x^{p_j},1,x^{p_j}),
                      \quad(1,1,y^{p_k},y^{p_k}).
\]
The exponents prior to a first change in either coordinate give the unchanged entry in that coordinate.
The absolute determinant on three columns is at least \(|1-x^{p_j}||1-y^{p_k}|\) using integrality.

If \(r_1\ne0\), for the pair \(1,2\) additionally multiply the second and fourth rotations by \(x^{-r_1}\).
Now the alternating sum again vanishes by (2).
Replace the first two shapes in the display by \((1,x^{-r_1},1,x^{-r_1})\) and \((1,1,1,1)\) at \(0,p_3\), respectively.
The last shape uses \(p_2\).
Indeed \(p_3\equiv r_1\bmod a_1\), and the row at \(p_2\) is the first with the second coordinate changed.
Since \(w\ge p_3\), all earlier rows before \(p_3\) have the initial shape.
The first two independent rows span all shapes \((a,b,a,b)\) before the row at \(p_2\).
The determinant lower bound becomes \(|1-x^{r_1}||1-y^{p_2}|\).

Use shifts with both factors of the relevant bound at least a fixed small positive constant.
For the shifted pair \(1,2\) impose the same lower bound on \(|1+x^{r_1}|\).
For each coordinate every shift is a quotient of two such good choices in it.
In fact the good set has proportion greater than one half by the divergent orders, and hence meets any of its translates.
It suffices to bound the circular mean \(H_N\) of the logarithm of the maximum modulus of the four entries for all such good pairs.
For these pairs each \(D_N\) of an individual shift is at most \(2H_N\) by [Jensen's formula](../audits/literature/Hay59/Yin_U001.md#hay59-u001) and the unit constants in modulus.
The triangle inequality gives \(D_N(\omega\omega')\le D_N(\omega)+D_N(\omega')\) and \(D_N(1/\omega)=D_N(\omega)\) by rotation invariance.
The pairs used above cover every coordinate.

Under separation, the [Wronskian argument in C974 v1](Yin_C_G0974_v1.md#determinant) gives \(H_{LM}\ll 1+\log L\) for \(L\ge1\).
Indeed insert alternating signs to get sum zero.
C974 v1 states the estimate for integer polynomials.
The determinant calculation and derivative estimates there apply to complex coefficients with the indicated first nonzero minor, individual measures and nonnegative radial means after monomial removal.
Here no monomial removal is needed, the minor has modulus bounded below and both positive pivot orders and their difference are comparable to \(M\).
These facts give the stated bound in the inequality preceding iteration there.
This proves (5) at \(M\) under (3).

Let \(X=M\) when \(\mu M\) is bounded or \(X=J\) in the later test.
Use the [propagation estimate (6) of C974 v2](Yin_C_G0974_v2.md#propagation) on these four rotations with signs.
Its proof works here because every single entry has initial modulus one, and each sum of two signed entries has order at most \(M\) with initial modulus bounded below.
With unit constants before inserting signs, the latter sums either have initial modulus two or are differences on an edge with the lower bound just imposed.
For the shifted pair \(1,2\) they have initial modulus \(|1\pm x^{-r_1}|\) or are edge differences of order \(p_2\) with initial modulus at least \(|1-y^{p_2}|\).
Thus the [angular estimates (7)–(8)](Yin_C_G0974_v2.md#windows) hold with an extra bounded constant in the Jensen lower bound.
The subsequent [harmonic argument](Yin_C_G0974_v2.md#combine) uses just these bounds, the sum relation and the height assumptions there.
If \(H_N\to\infty\) with \(N\ge X\), then \(N\to\infty\) by the same Wronskian estimate with integer pivot difference at least one.
Consequently along sequences with \(H_N\to\infty,\ H_{2N}\le C_0 H_N,\ N\ge X\), we have
\[
              \liminf H_{N/A}/H_N\ge c>0
                    \qquad\text{for every fixed }A\ge4,              \tag{6}
\]
with \(c\) independent of \(A\).
Maximizing \(H_N/(N/X)^{1/2}\) for \(N\ge X\) as in [C974 v2 after (13)](Yin_C_G0974_v2.md#bounded) gives
\(H_N\ll(1+H_X)(N/X)^{1/2}\).
Indeed any divergent maximum has bounded \(N/X\) by (6) at the maximum, and then (6) at a larger fixed \(A\) bounds the maximum by a constant times \(H_X\).

To show \(H_X\) bounded, compare each rotation \(F_\omega\) with \(F\) using
\[
       R_\omega=\frac{F_\omega T_*}{F(T_*)_\omega},
        \qquad T_*=
            \begin{cases}1& X=M,\\ T& X=J.\end{cases}
\]
Here subscripts denote rotation and \(T\) uses the already established signs when \(X=J\).
Then \(R_\omega=1+O(z^b)\) with \(b=\min_{n\in S,\ d\nmid n} n\ge\delta M\) for \(X=M\) and \(b=J\) for \(X=J\).
In the shifted case \(b=p_3\) by \(w\ge p_3\), and here \(F_\omega\) is the original rotation before any constant rescaling.
After clearing denominators both entries have constant one and measure \(\mu\), since the extra factors are binomials with coefficient moduli one.
The \(L^1\) norm of \(\log|R_\omega|\) on \(r_{2X}\) is \(O(1+H_{2X})\) for any of the four rotations, since the log modulus of each binomial has uniformly bounded \(L^1\) norm by Jensen and its modulus bound of two.
The [Blaschke argument for (3)–(4) in C974 v2](Yin_C_G0974_v2.md#inner) now gives
\[
         \int|\log R_\omega(r_{X/A}z)|\,d\nu(z)
                         \ll_\delta e^{-bA/X}(1+H_{2X})
\]
for fixed \(A\ge4\) large enough that \(2\mu X/A\le1/2\), once \(X/A\ge1\).
Specifically use outer radius \(r_{2X}\) and divide the Blaschke-corrected Euler derivative by \(b z^b\).
The derivative bound at \(r_X\) costs \(O(X/b)\) times \(1+H_{2X}\) since \(r_X^b\ge e^{-1}\).
The reciprocal Blaschke bound at \(r_{X/A}\) and integration with weight \(bt^{b-1}\) apply also with contact of order greater than \(b\).
This gives the displayed estimate with the branch vanishing at zero.
It follows by adding back the model and comparing each entry to \(F\) that
\(H_{X/A}\ll_\delta 1+e^{-\delta A}(1+H_{2X})\), decreasing \(\delta\) to at most one.
If \(H_X\to\infty\), the growth bound just proved gives \(H_{2X}\ll H_X\).
We obtain a contradiction to (6) by taking \(A\) sufficiently large.
This proves (5).

<a id="prefix"></a>
## A finite approximation with independent phases

Use \(X,T_*,b\) as above, also taking \(X=M,\ T_*=1,\ b=\min_{n\in S,\ d\nmid n} n\) in the separated cases.
Then \(\delta X\le b\le X\), including for the shifted first axis by the hypotheses on \(w\).
Write the [unique formal product](Yin_C_G0345_v904.md#method)
\[
                     F/T_*=\prod_{n\ge1}(1-z^n)^{u_n}.
\]
All \(u_n\) are integers and those with \(n<b\) and \(d\nmid n\) vanish.
For each fixed integer \(L\ge2\), eventually
\[
      \sum_{\substack{n\le LX\\d\nmid n}} |u_n|
            \le \exp\big(C_1\sqrt L\,\log^2(2L)\big).                 \tag{7}
\]
Here are the changes in the [prefix proof of C979 v1](Yin_C_G0979_v1.md#prefix).
With \(N=LX\) apply [C345 v904, (9)–(14)](Yin_C_G0345_v904.md#prefix) to the numerator and denominator of \(R_\omega\) at radius \(r_N\), interchanging them to get the multiplier \(1-\omega^n\).
The cleared model factors add bounded \(L^1\) cost and zero measure, so (5) gives \(O(1+\sqrt L)\) in (9).
The lower cutoff is \(b\), the upper-to-lower ratio at most \(L/\delta\).
The dyadic multiplier estimate through \(N\) thus costs \(O_\delta(\sqrt L\log(2L))\).
Let \(n_j\) list in increasing order the \(n\le LX\) with \(u_n\ne0,\ d\nmid n\).
The Parseval correction through the first \(h\) of these exponents costs \(O_\delta(\sqrt\mu\log(2L)\sum_{j\le h}|u_{n_j}|)\) as in (14) since \(d\nmid n\) implies \(d\nmid m\) for every \(m\mid n\).
Average over \(\mu_d\), invert through \(\lfloor N/b\rfloor\) and delete the multiples of \(d\) as in C979 v1.
This costs another factor \(O_\delta(\log(2L))\).
The [ordered inequality](../audits/literature/JKS24/Yin_U001.md#jks24-u001) and the absorption in that proof now give (7), increasing \(C_1\) if necessary.
Only a fixed finite number of ranges in (7) will be needed at any one time.

First consider \(X=M\).
Assign to each degree \(n\) an angular frequency vector \(e(n)\), one centered representative of \(h_j n\bmod a_j\) per coordinate, for multipliers \(h_j\) chosen below.
For \(n\le LX\) with \(d\nmid n,\ u_n\ne0\), arrange \(|e_j(n)|<a_j/K\) for a fixed \(K>10(L/\delta+2)\).
Impose the same smallness for the offset \(r_1\) in the first coordinate in the shifted case and the indicated first exponents in their coordinates.
We may require the latter frequencies, including the offset when nonzero, to be nonzero.
Indeed for each coordinate the list size \(s\) is bounded by (7) plus a constant.
Partition the unit cube in \(s\) dimensions into \(K^s\) equal boxes, taking \(K\) integral.
Two of the points formed from fractional parts of the list times \(h/a_j\) for \(0\le h\le K^s\) lie in one box.
Use the positive difference as \(h_j\), which preserves every required nonzero component of divergent order.
The same reasoning permits finitely many additional requirements of this kind.

With phase variables \(\mathbf u\) form
\[
         G(z,\mathbf u)=\prod_{\substack{n\le LX\\d\nmid n}}
                     (1-z^n\mathbf u^{e(n)})^{u_n},
           \qquad H=G_{\le LX},
\]
where truncation is in \(z\).
Through degree \(LX\) the lift is exact, since a term uses at most \(L/\delta\) factors counted with repetitions and the representatives add without wrapping.
In particular the coefficient at degree \(n\) in \(H\) is the univariate coefficient times \(\mathbf u^{e(n)}\).
The univariate coefficients agree to this precision with those of \(F\) times a unit in \(\mathbb Z[[z^d]]\), so the support still satisfies (2).
In the shifted case first multiply \(H\) by \(u_1^{-e_1(r_1)}\) to center the residues.
The new frequencies are again centered because the additional subtraction leaves each sum below half the modulus in absolute value.
Thus \(H\), with this monomial multiplier when required, is a sum of functions of single phase variables with coefficients in \(\mathbb Z[z]\).
Terms with zero phase can be assigned to any summand.

Fix \(0<\tau<1\) and put \(R=e^{-\tau/X}\).
At radius \(e^{-\tau/(2X)}\) the absolute coefficient sums of \(G\) and its inverse are bounded by a constant depending on \(\tau\) and the fixed hypotheses, independently of \(L\) on the tail for that \(L\).
In fact the product estimate of [C345 v904, (18)](Yin_C_G0345_v904.md#quadratic) bounds their logarithms by
\[
       \sum_{\substack{n\le LX\\d\nmid n}} |u_n|
                     \frac{e^{-\tau n/(2X)}}{1-e^{-\tau n/(2X)}}.
\]
Use \(n\ge\delta X\) for the nonzero terms and (7) through each integer multiple of \(X\) up to \(LX\).
The resulting majorant converges since \(\sqrt L\log^2(2L)=o(L)\).
On \(|z|\le R\) and the phase torus the truncation error is therefore \(O_\tau(e^{-\tau L/2})\).
Taking \(L\) sufficiently large after \(\tau\), \(H\) is nonvanishing throughout these disks and has constant term one in \(z\).
Hence its log modulus has zero \(z\)-mean for each phase and the positive \(z\)-frequencies of that log modulus are one half of the corresponding Taylor coefficients of \(\log H\), damped by \(R^n\).

<a id="energy"></a>
## The correlations of two curves

We record the energy estimate also for the later use, where \(H\) will be rational, regular for \(|z|\le R\) on the phase torus and only close to the above product.
Write the additive representation, after a possible phase monomial of modulus one, as
\[
           A(z,u)-B(z,\mathbf v), \qquad
                   \mathbf v=v\quad\text{or}\quad (v,w).
\]
Here \(A\) uses the first axis and \(B\) uses the other axes.
Suppose the first terms depending on the indicated phase variables in the two functions are
\[
                 c z^s u^e,\qquad c' z^{s'}v^f,\qquad
          cc'ef\ne0,\quad c,c'\in\mathbb Z,\quad 0\le s,s'\le X ,
\]
where the first term of \(B\) uses no \(w\).
Write \(\langle\cdot\rangle\) for the mean over \(z=R\xi,\ |\xi|=1\) and let
\[
           0\le \int\langle\log|H|\rangle\,d\nu(u)d\nu(\mathbf v)
                           \le\varepsilon .                          \tag{8}
\]
For the polynomial just constructed take \(\varepsilon=0\).

For each \(\xi\) take the two image probabilities of \(A(R\xi,u)\) and \(B(R\xi,\mathbf v)\) and use the kernel \(\log|x-y|\) on the complex plane.
The mean of the cross energy is the middle term of (8).
For the first self energy Jensen applied to \(A(z,u)-A(z,u')\) gives the pointwise lower bound
\[
   \left\langle\log|A(z,u)-A(z,u')|\right\rangle
          \ge \log|c|-s\tau/X+\log|u^e-(u')^e|                     \tag{9}
\]
for almost every \((u,u')\).
There is the corresponding lower bound with \(c',s',f,v,v'\) for the second self energy.
Both right sides are integrable, with the last logarithm of mean zero by the linear factor formula.
The kernels have bounded positive parts for each input by compactness, so (8)–(9) give absolute integrability, including for almost every fixed \(\xi\).

Apply the [signed energy inequality (21) in C345 v991](Yin_C_G0345_v991.md#energy) at each such \(\xi\) to the difference of the two image probabilities.
The sum of the mean self energies is at most \(2\varepsilon\).
It follows that
\[
        \log|cc'|\le 2\varepsilon+2\tau,\qquad
        \int\text{(excess in (9))}\le 2\varepsilon+2\tau,            \tag{10}
\]
and the same excess bound holds on the other side.
In particular both leading coefficients are signs when \(2\varepsilon+2\tau<\log 2\).

Let \(k\) and \(\ell\) be nonzero integer frequencies on the respective phase tori, with \(\ell\) a vector when there are two variables on the second side.
Define
\[
 b_e(k)=
 \begin{cases}
     |h|^{-1},& k=he,\quad h\in\mathbb Z\setminus\{0\},\\
     0,&\text{otherwise},
 \end{cases}
\]
and use \(b_f(\ell)\) in the same way with generator \((f,0)\) when \(w\) is present.
Weight the two image measures by pushing forward \(u^{-k}d\nu(u)\) and \(\mathbf v^\ell d\nu(\mathbf v)\), respectively.
The negative energy with conjugation in the second variable is positive semidefinite on complex measures of mass zero at this integrability level.
Indeed use the real inequality on the real and imaginary parts and symmetry of the kernel.
This remains true after averaging in \(\xi\), including for weights multiplied by arbitrary powers of \(\xi\).

The mean squared norm of the first weighted measure is at most \(b_e(k)/2+2\varepsilon+2\tau\).
To see this insert the right side of (9) in the negative energy.
The constant disappears and the last logarithm gives \(b_e(k)/2\) by the Fourier expansion of \(-\log|1-x|\) on the circle, obtained by radial limits in \(L^2\) from \(\Re\sum_{h\ge1}x^h/h\).
The error is bounded by the integrated excess in (10), since the weights have modulus one.
The other squared norm is bounded by \(b_f(\ell)/2+2\varepsilon+2\tau\), with zero main term for every nonzero \(w\)-frequency.
Cauchy–Schwarz, after multiplying the second measure by \(\xi^n\), now gives
\[
 \boxed{\quad
   2\left|\int \xi^{-n}u^{-k}\mathbf v^{-\ell}
       \log|H(R\xi,u,\mathbf v)|\,d\nu(\xi)d\nu(u)d\nu(\mathbf v)\right|
    \le\sqrt{(b_e(k)+4\varepsilon+4\tau)
             (b_f(\ell)+4\varepsilon+4\tau)} .\quad}                \tag{11}
\]

<a id="three"></a>
## Excluding a shifted axis with no early change

Suppose \(r_1\ne0,\ w\ge p_3\).
Use \(p_3\) for the \(v\)-variable and \(p_2\) for the last phase variable, temporarily denoted by \(w'\) to distinguish it from the exponent \(w\).
Write \(g=e_2(p_2)\ne0\).
The multiplier used to center the phases is \(u^e\) with \(e=-e_1(r_1)\ne0\), so the first term of \(A\) is \(u^e\) at order zero.
The first nonconstant phase in \(B\) is at \(p_3\), with nonzero frequency \(e_3(p_3)\) in \(v\) and zero frequency in \(w'\).
The invariant formal multiplier preserves the first coefficients with nonzero residues in the second and third coordinates since it only adds multiples of \(d\) to exponents.
Use the logarithm of the original \(H\) with constant term one, whose real part is unchanged by that multiplier.
At degree \(p_2\) its coefficient of phase \((-e,0,g)\) is the nonzero integer first coefficient on the last axis, since this is the first term involving \(w'\).
Thus (11) has a factor \(4\tau\) for the second variable and left side at least \(e^{-\tau}\).
Fix \(\tau\) sufficiently small, then \(L\) sufficiently large and finally take the input index large.
This is a contradiction.

<a id="mixed"></a>
## The mixed logarithm for two centered axes

Apply (10) with \(s=p,\ s'=q,\ X=M\) to obtain the signs in the statement.
More generally fix \(C>0\).
For all sufficiently late inputs consider any \(1\le n\le CM\) with \(a_1\nmid n\) and \(a_2\nmid n\).
Write \(\lambda_n=[z^n]\log F\).
Eventually either \(\lambda_n=0\) or there are nonzero integers \(h,j\) such that
\[
       n\equiv hp\bmod a_1,\qquad n\equiv jq\bmod a_2,\qquad
                  |\lambda_n|\le\frac{1}{\sqrt{|hj|}}.              \tag{12}
\]
The logarithm off multiples of \(d\) through degree \(CM\) uses harmonic multipliers at most \(C/\delta\) in the formal product, so its coefficients have denominators dividing a fixed integer \(D\), for instance \(\operatorname{lcm}(1,\ldots,\lceil C/\delta\rceil)\).
The multipliers of the lift need not be units.
To preserve the original residues replace \(z\) in \(G,H\) by \(z\eta_1\eta_2\), where \(\eta_j\) is independently uniform on \(\mu_{a_j}\).
The additive representation survives on the two product groups \(\mathbb T\times\mu_{a_j}\) since each exponent present in \(H\) is divisible by at least one of the moduli.
The first characters are now \(u^e\eta_1^p\) and \(v^f\eta_2^q\) with \(e=e_1(p),\ f=e_2(q)\) nonzero.
They still have circle Haar distribution, so (9)–(10) hold unchanged using product probabilities.
In (11) use any nontrivial character on each product group.
The Fourier expansion used there gives zero main term unless the test character is a nonzero integer power of the corresponding first character, in which case it gives the same reciprocal of the absolute power for the function \(b\).
This follows by integrating the circle and finite characters separately in the series in (9).

Choose \(\tau>0\) small in terms of \(C,D\), then \(L>C\) sufficiently large as above.
The coefficient of \(\log H\) at \(n\) is exactly \(\lambda_n\) times the lifted monomial, by the same no-wrapping calculation for the logarithmic product and since the discarded factors have logarithm supported on multiples of \(d\).
Apply (11) with characters \(u^{e_1(n)}\eta_1^n,\ v^{e_2(n)}\eta_2^n\), both nontrivial by the divisibility hypotheses.
For \(\lambda_n\ne0\) the left side is at least \(e^{-C\tau}/D\).
Hence both characters are powers \(h,j\) of the first characters, and \(|h|,|j|\le4D^2\) for sufficiently small \(\tau\).
The finite components give the two congruences in (12).
Moreover
\[
            |\lambda_n|\le e^{C\tau}
                       \sqrt{(1/|h|+4\tau)(1/|j|+4\tau)} .
\]
Discreteness of \(D^{-1}\mathbb Z\) and the finite list of \(h,j\) permit \(\tau\) to have been fixed so small that this implies (12)'s exact bound.
All these choices work simultaneously for the indicated \(n\).

<a id="third"></a>
## The third axis produces a coefficient of modulus at least two

For three centered axes relabel so that \(p_1<p_3<p_2=M\), assuming the indicated hypotheses only on \(p_2,p_3\).
Put \(w=p_1\).
For three shifted axes take the outstanding case \(w<p_3\).
In either case forget \(a_1\) and apply (12) to the two centered axes of moduli \(a_2,a_3\), at
\[
                                  n=w+p_2+p_3.
\]
Indeed \(n\le3M\) and its last two residues are those of \(p_2,p_3\), both nonzero.
In particular (12) gives \(|[z^n]\log F|\le1\).

In the formal expansion of \(\log F\), any contribution at \(n\) must use an exponent nonzero modulo \(a_2\) and another nonzero modulo \(a_3\).
These cost at least \(p_2,p_3\), respectively, and each occurs only once since \(w<p_3<p_2\).
Both are congruent to \(r_1\) modulo \(a_1\), including when \(r_1=0\).
Since \(n\equiv 2r_1+w\bmod a_1\) and \(a_1\nmid w\), one more exponent divisible by \(a_2a_3\) and nonzero modulo \(a_1\) must occur.
It costs at least \(w\).
Equality of the total degree forces exactly the three specified exponents, once each.
Consequently
\[
       [z^n]\log F=2\,([z^w]F)([z^{p_2}]F)([z^{p_3}]F),
\]
by the six orders of the three factors and the divisor three in the cubic term.
This contradicts the preceding bound.

<a id="positive"></a>
## Positive frequencies before the first common multiple

Suppose \(d/X\to\infty\), using first \(X=M\) and then the later comparison \(X=J\).
For \(n<d\) a representation
\[
                        n=k a_2+\ell a_1,\qquad k,\ell\ge0
\]
is unique if it exists, by reduction modulo \(a_1\) and \(a_2\).
Every exponent of \(F\) is in this semigroup by (2), and the same holds for \(T_*\) and its inverse.
The recursion giving \(u_n\) shows that its nonzero positions lie in the same semigroup, since it uses multiplication and inversion of units supported there.
For each fixed \(L\) eventually \(LX<d\).
Use the unique pair \((k,\ell)\) in place of \(e(n)\) through \(LX\).
All additions in this range are exact.
Put \(e=p/a_2,\ f=q/a_1\).
The positive lift of \(T\) is
\[
          \mathcal T=\frac{1-xy}{(1-x)(1-y)},
       \qquad x=\alpha z^p u^e,\qquad y=\beta z^q v^f.
\]

For \(X=M\) take the previously constructed \(G,H\) with these positive lifts.
For \(X=J\) multiply the new product in \(G\) by \(\mathcal T\), so
\[
      G=\mathcal T E,\qquad E=\prod_{n\le LX}
                       (1-z^nu^{k(n)}v^{\ell(n)})^{u_n},
\]
omitting factors with \(u_n=0\).
The bounds following (7) for the absolute coefficient sums at half damping now apply to \(E,1/E\), independently of \(L\).
The earlier factor \(\mathcal T\) can be large because \(p/J,q/J\to0\).
In this case use
\[
       H=G(z,u,0)+G(z,0,v)-1 .
\]
This is an exact sum of functions of single variables and agrees with \(G\) through \(LX\) since the lifted coefficients of \(F\) are on the axes.
It is holomorphic on the closed disk \(|z|\le R\) for each pair of phases.
Also
\[
  (1-x)(1-y)(G-H)
       =(1-xy)E-(1-y)E(z,u,0)-(1-x)E(z,0,v)+(1-x)(1-y)
\]
has bounded absolute coefficient sum at half damping and vanishes through \(LX\).
Thus on \(|z|=R\)
\[
                 |H/G-1|\le \frac{C_\tau e^{-\tau L/2}}{|1-xy|} .
\]
For \(0\le \rho<1\), the integrals of \(|1-\rho v|^{-1/2}\) in \(v\) are uniformly bounded, since \(|1-\rho e^{it}|\gg |t|\) for \(-\pi\le t\le\pi\).
The inequality \(\log(1+s)\ll\sqrt{s}\) for \(s\ge0\) now bounds the integrated positive part of \(\log|H/G|\) by \(O_\tau(e^{-\tau L/4})\).
The mean of \(\log|G|\) in \(z\) is zero at each phase, and that of \(\log|H|\) is nonnegative by Jensen since \(H(0,u,v)=1\).
Consequently
\[
   \int\left\langle\big|\log|H|-\log|G|\big|\right\rangle
                       d\nu(u)d\nu(v)\ll_\tau e^{-\tau L/4}.         \tag{13}
\]
This proves (8) with an error tending to zero as \(L\) increases at fixed \(\tau\).
It also permits replacing the left side in (11) by that for \(G\) with an error of the same order.
The Taylor logarithm of \(G\) exists on \(|z|\le R\) and its positive real-part frequencies recover its coefficients as before.

Write \(U(u)\) for the polynomial with coefficient \([z^{k a_2}]F\) at each degree \(k\) with \(0\le k a_2<d\), and zero at all other degrees.
Write \(V(v)\) similarly with \(a_1\).
Through degree \(LX\) the lifted series is \(U(z^{a_2}u)+V(z^{a_1}v)-1\).
Because \(f\) is the first nonconstant degree in \(V\), for \(k>0,\ n=k a_2+q\le LX\) its logarithm satisfies
\[
  [z^n u^k v^f]\log\big(U(z^{a_2}u)+V(z^{a_1}v)-1\big)
                          =\beta [u^k]\,U(u)^{-1}.                  \tag{14}
\]
This follows by dividing the argument by \(U(z^{a_2}u)\) and taking the first nonconstant \(v\)-coefficient.
The reciprocal coefficient in (14) is an integer.

For fixed \(C\ge2\) take all \(k>0,\ k\ne e\) with \(n\le CX\).
The main term \(b_e(k)\) in (11) is at most \(1/2\), and \(b_f(f)=1\).
Use \(H\) for \(X=M\), or (13) and \(G\) for \(X=J\).
If the coefficient in (14) is nonzero, the left side of (11) is at least \(e^{-C\tau}\) up to the error in (13) in the latter case.
Choose \(\tau\) so small that \(e^{-C\tau}>\sqrt{(1/2+4\tau)(1+4\tau)}\), and then choose \(L>C\) so large that all errors are smaller than the strict margin.
It follows that \([u^k]\,U^{-1}=0\) throughout the indicated range.
The coefficient at \(k=e\) is \(-\alpha\).
Interchanging the axes gives the corresponding conclusion for \(V^{-1}\).
Inverting the two series and increasing \(C\) by one to cover the shifts by \(q,p\) proves
\[
                 F\equiv\frac1{1-\alpha z^p}
                            +\frac1{1-\beta z^q}-1
                         \pmod{z^{\lfloor CX\rfloor+1}}
\]
for every fixed \(C>0\), eventually.

At \(X=M\) this is (4), so \(J/M\to\infty\) whenever \(d/M\to\infty\).
Indeed \(T\) has nonzero coefficients at all positive multiples of \(p\) that are not multiples of \(q\), an infinite set eventually since \(p\) is nonzero modulo \(a_1\) and \(a_1\mid q\).
At \(X=J\) the same conclusion contradicts the first discrepancy at \(J\).
Thus \(J/d\to0\) forces \(J\mu\to\infty\).

<a id="shift"></a>
## Two axes with a shifted class

Take \(a=a_1,\ b_0=a_2,\ d=ab_0\) and \(r=r_1\ne0,\ r_2=0\) in (2).
Define
\[
        p=\min\{n\in S:b_0\mid n,\ a\nmid n\},\qquad
        q=\min\{n\in S:b_0\nmid n\}.
\]
Suppose both exist, with the orders of \(p,r\bmod a\) and \(q\bmod b_0\) tending to infinity.
Put \(M=\max(p,q)\).
Assume \(\min(p,q)\ge\delta M\) and either \(|q-p|\ge\delta M\) or \(\mu M\) bounded.
If \(q<p\), suppose also that \(d/M\to\infty\) and no second exponent not divisible by \(b_0\) occurs before \(p\).
The alternative order of appearance is [treated separately below](#twochanges).
Then eventually \(\beta=[z^q]F\) is a sign and
\[
             p\equiv-k r\bmod a\qquad\text{for }k=1\text{ or }2.    \tag{15}
\]
If also \(d/M\to\infty\), put \(x=z^{p/k},\ y=\beta z^{q+p/k}\).
For each input sufficiently far along there is a polynomial
\[
     \Psi(X)=1+c X+e_2 X^2,\qquad c,e_2\in\mathbb Z,\qquad
              m(\Psi)=0,\qquad c=0\ \text{if }k=2
\]
such that for each fixed \(C>0\), eventually
\[
       F(z)\equiv
          \frac{(1+y/x)(1+e_2 xy)}{\Psi(x)\Psi(-y)}
                             \pmod {z^{\lfloor CM\rfloor+1}}.        \tag{16}
\]
For \(k=2\) all powers in this quotient are integral, even when \(p\) is odd.

When \(d/M\to\infty\), the order assumption on \(r\bmod a\) is automatic under the other size, separation or measure conditions for \(p,q\).
In fact suppose this nonzero class has bounded order \(l\) on a subsequence.
Pass from \(a\) to \(a'=a/l\).
The axes are centered for \(a',b_0\) since \(a'\mid r\), and \(a'b_0/M\to\infty\).
The first exponents on the two axes are still \(p,q\).
Indeed a positive multiple of \(b_0\) up to \(M\) cannot be divisible by \(a'\), and all terms outside the multiples of \(b_0\) have exponent divisible by \(a'\).
Both projected orders diverge since they are at least \(a'b_0/M\).
Thus (4) gives coefficient \(\beta^2=1\) at \(2q\), as \(b_0\nmid 2q\) eventually.
The original axes forbid that exponent since \(2q\equiv 2r\not\equiv r\bmod a\).
This proves the assertion.

### Comparing the first two changes

Use the [shifted rotation calculation](#radius) with the two coordinate groups.
After multiplying the entries involving the first shift \(\xi\) by \(\xi^{-r}\), the rows at \(0,p,q\) have shapes
\[
 (1,\xi^{-r},1,\xi^{-r}),\quad
 (1,\xi^{p-r},1,\xi^{p-r}),\quad (1,1,\eta^q,\eta^q)
\]
where \(\eta\) is the second shift.
When \(p<q\), the first two span every row before \(q\) and all rows before \(p\) have the initial shape.
When \(q<p\), the hypothesis on the second exponent and \(d>p\) leave only the constant and the row at \(q\) before \(p\).
Choose shifts with \(|1-\xi^p|,\ |1\pm\xi^r|,\ |1-\eta^q|\) bounded below by a sufficiently small fixed constant.
The union bound and the order assumptions still leave more than half of each group.
The first minor is bounded below by \(|1-\xi^p||1-\eta^q|\), and the sums of pairs of signed entries satisfy the same lower bounds at their initial coefficients as in the shifted calculation.
For the original unscaled rotations the contact order is at least \(\min(p,q)\).
Thus the proof of (5) at \(X=M\), including the bounded \(\mu M\) alternative, and then (7) apply.

In the [finite lift](#prefix) retain the nonzero frequencies of \(r\) on the first coordinate and \(q\) on the second.
Center by the phase of \(-r\) in the first variable.
The first characters now occur at orders \(0,q\).
Thus (10) gives the sign \(\beta\).
Keep the finite groups as in [the proof of (12)](#mixed), including the centering factor \(\eta_1^{-r}\) on the first finite group.
The calculation of (12) applies with first residues \(-r,q\), as log moduli are unchanged by centering.
In particular, when \(a\nmid p+q\) the coefficient at \(p+q\) of \(\log F\) is subject to that bound.
It is \(-\beta[z^p]F\).
Indeed one exponent not divisible by \(b_0\) is required.
For \(p<q\) two would cost at least \(2q>p+q\).
For \(q<p\) a term using two or more could only use copies of \(q\) for such exponents, since any other would exceed \(p\).
That would require \(p\equiv (j-1)q\bmod b_0\) for a bounded \(j\ge2\), impossible by \(b_0\mid p\) and the divergent order of \(q\).
That exponent is congruent to \(r\bmod a\), so another exponent divisible by \(b_0\) but not \(a\) is required.
These cost at least \(q,p\), respectively.
The absolute value of the coefficient is at least one, so the two powers in (12) must have absolute value one.
It follows that \(p+q\equiv\pm r\bmod a\), and \(a\nmid p\) excludes the plus sign.
This gives \(k=2\).
When \(a\mid p+q\) we already have \(k=1\), proving (15).

### Lifting the shifted degree

Suppose now \(d/M\to\infty\).
Put \(P=p/b_0,\ Q=(kq+p)/a\), positive integers by (15).
At a fixed range \(n\le LM\), give each exponent in \(F\) the frequency pair
\[
       (k n/b_0,0)\quad (b_0\mid n),\qquad
       (-P,(kn+p)/a)\quad(b_0\nmid n).                              \tag{17}
\]
The second coordinate is integral because \(n\equiv q\bmod a\) in the second case.
Both satisfy \(b_0 i+a j=kn\) for the assigned pair \((i,j)\).
In any sum of exponents of total degree at most \(LM\) there are at most \(L/\delta\) terms from the second case since each costs at least \(q\ge\delta M\).
Thus the sum of first coordinates lies in \([-LP/\delta,kLM/b_0]\), an interval of length \(o(a)\) for fixed \(L\).
The equation \(b_0 i+a j=kn\) now determines the pair uniquely within this interval, using coprimality.
The support of the formal product exponents is contained in the additive semigroup generated by \(S\) by the unit recursion.
We may therefore use these frequencies also for the product (7) and its truncation.
The damping, absence of zeros and logarithm comparison for \(G,H\) in the finite lift are unchanged.
The additive form of \(H\) is obtained by multiplying by \(u^P\).
Its first characters are \(u^P,v^Q\) at degrees \(0,q\).
In particular (11) applies with these generators.

Use formal variables \(U=z^{b_0/k}u,\ V=z^{a/k}v\), working with fractional powers of \(z\) if necessary.
By (17) the lifted series through \(LM\) has shape
\[
                 A(U^k)+U^{-P}B(V),
       \qquad A(0)=1,\qquad B(V)=\beta V^Q+\text{higher powers}.     \tag{18}
\]
Take \(A,B\) from the two parts of \(F\) using (17) at all degrees.
The coefficient of \(U^{-P+ki}V^Q\) in the logarithm for \(i\ge0\) is
\(\beta [s^i]A(s)^{-1}\), an integer.
Its \(z\)-degree is \(q+i b_0\).
For \(q+i b_0\le CM\), the argument following (14) forces zero unless \(-P+ki\) is \(0,P\) or \(-P\).
Indeed for a nonzero frequency other than \(\pm P\) the corresponding \(b_P\) is at most \(1/2\).
The zero frequency is left unrestricted.
Consequently through every fixed multiple of \(M\) in \(z\)-degree, eventually
\[
                          A(U^k)^{-1}=\Psi(U^P).
\]
Here \(c,e_2\) are the actual coefficients of \(U^P,U^{2P}\) in that inverse.
They are independent of the chosen range.
If \(k=2\) the coefficient \(c\) is zero since \(U^{2P}\) is the first nonconstant term of \(A(U^2)\), using \(d>p\).

For completeness these integer polynomials \(\Psi\) have measure zero eventually.
The first two coefficients after the constant are bounded by (7) and finite multiplication and inversion through degree \(2M\), since every nonconstant term costs at least \(\delta M\) in \(z\)-degree.
Take a subsequence on which \(\Psi\) is fixed.
For every \(\tau>0\) sufficiently small and every fixed \(j\ge0\), the bound on the absolute coefficient sum of \(H\) at radius \(e^{-\tau/M}\) gives
\[
             |[X^j]\Psi(X)^{-1}|\le C_\tau e^{\tau j}.
\]
Indeed use the pure \(U^{jP}\)-coefficient, of \(z\)-degree \(jp/k\le jM\), with a sufficiently large fixed truncation for that \(j,\tau\).
The bound is independent of \(j\).
The series for \(\Psi^{-1}\) therefore converges on the open unit disk and \(\Psi\) has no zeros there.
Its constant term gives \(m(\Psi)=0\) by Jensen.
The finite set of possible \(\Psi\) yields the eventual assertion.

### Determining the second part

Write \(X_0=U^P\) and let \(Y\in\mathbb Z[[V]]\) be the unique series of zero constant term with
\[
                    B=\frac{Y}{1-cY+e_2Y^2}.
\]
Successive substitution \(Y=B(1-cY+e_2Y^2)\) determines each term, starting at \(\beta V^Q\).
In (18) the coefficient of \(U^{-P}\) in the logarithm equals \(Y\) to the required precision.
Indeed after replacing \(A(U^k)\) by its determined expansion,
\[
   \frac1{\Psi(X_0)}+X_0^{-1}B
        =\frac{(1+Y/X_0)(1+e_2 X_0Y)}
                    {\Psi(X_0)\Psi(-Y)} .
\]
In the logarithm only the first numerator factor contributes at \(U^{-P}\), and it contributes \(Y\).
All four factors have a formal logarithm since the initial \(z\)-degree of \(Y/X_0\) is \(q>0\).
Equivalently one may expand first in \(V\), where each coefficient uses finitely many negative powers of \(U\).
For \(j>Q\) the mixed coefficient at \(U^{-P}V^j\) has \(z\)-degree \((aj-p)/k\).
This is an integer whenever \([V^j]Y\ne0\).
For \(k=2\), the only case to check, \(c=0\) and the recursion for \(Y\) uses only odd powers of \(B\), whose degrees satisfy \(aj\equiv p\bmod 2\).
At every such degree up to \(CM\) the main term \(b_Q(j)\) in (11) is at most \(1/2\).
Hence these integer coefficients vanish eventually in that range by the same strict inequality as for (14).
Only \(\beta V^Q\) remains through any fixed multiple of \(M\) in the degree of \(Y/X_0\).
Setting \(u=v=1\) proves (16).

<a id="twochanges"></a>
## Two changes on the shifted axis before the other axis changes

Keep the notation \(a,b_0,d,r,p,q\), now allowing \(p=\infty\).
Let \(q'\) be the next exponent not divisible by \(b_0\) after \(q\), and assume
\[
       q<q'=M<p,\qquad q\ge\delta M,\qquad d/M\to\infty .
\]
Suppose the orders of \(r\bmod a,\ q\bmod b_0\) tend to infinity and either \(q'-q\ge\delta M\) or \(\mu M\) is bounded.
Then with \(\beta=[z^q]F,\ \gamma=[z^{q'}]F\) one has eventually
\[
 \beta,\gamma\in\{1,-1\},\qquad q'\equiv-q\bmod b_0,\qquad p=q+q',
 \qquad
 F(z)\equiv (1+\beta z^q)(1+\gamma z^{q'})
                   \pmod{z^{\lfloor CM\rfloor+1}}                  \tag{19}
\]
for each fixed \(C>0\).

Indeed in the shifted calculation the first three shapes now have second entries \(\xi^{-r},1,1\) and third entries \(1,\eta^q,\eta^{q'}\), respectively.
Here \(\xi\in\mu_a,\eta\in\mu_{b_0}\).
In addition to requiring \(|1\pm\xi^r|,\ |1-\eta^q|\) bounded below, impose this on \(|1-\eta^{q'-q}|\).
This is possible on more than half of each group since \(a\mid q'-q\) gives \(\operatorname{ord}_{b_0}(q'-q)=d/\gcd(d,q'-q)\to\infty\).
Subtracting the second row from the third gives absolute minor at least \(|1-\xi^{-r}||1-\eta^{q'-q}|\).
All entries have initial modulus one and the initial coefficients of pair sums have the same lower bounds as in the other shifted case.
Thus (5), (7) and the shifted form of (12) with first residues \(-r,q\) hold.
Again (10) gives the sign \(\beta\).

At each degree \(n\le CM\) that is nonzero modulo \(b_0\) and smaller than \(p\), a nonzero coefficient of \(F\) must occur at \(n\equiv r\bmod a\).
It equals the logarithmic coefficient, since a product of two or more positive terms before \(p\) would give \(n\equiv j r\bmod a\) with \(2\le j\le C/\delta\), impossible by the order of \(r\).
Here no positive multiple of \(d\) can occur through \(CM\).
By (12) the coefficient is a sign and \(n\equiv\pm q\bmod b_0\).
The positive sign in the congruence gives \(n=q\), since the congruence modulo \(a\) is already fixed and \(d>CM\) eventually.
Applying this at \(q'\) gives the negative sign and the assertion about \(\gamma\).
In particular through any fixed multiple of \(M\), the only such exponents before \(p\) are \(q,q'\) whenever in range.

Put \(s=q+q'\), so \(b_0\mid s\) and \(s\equiv 2r\bmod a\).
Suppose \(p<s\).
At \(p+q\) any contribution to \(\log F\) using an exponent divisible by \(b_0\) must use exactly \(p,q\).
A single exponent outside the multiples of \(b_0\) cannot suffice since \(a\nmid p\).
A product using only exponents outside the multiples of \(b_0\), with at least two factors, can use only \(q,q'\), since any other such exponent exceeds \(p\).
The numbers of copies of \(q,q'\) must differ by one, with more copies of \(q\), by reduction modulo \(b_0\) and the divergent order of \(q\).
Thus the degree would be at least \(s+q\).
We obtain \([z^{p+q}]\log F=-\beta[z^p]F\).
The same reasoning as for (15) forces \(p\equiv-r\) or \(-2r\bmod a\).
Then \(2p+s\) or \(p+s\) is divisible by \(d\), impossible for these positive degrees of size \(O(M)\).

Thus \(p\ge s\).
All coefficients below \(s\) agree with \(T=(1+\beta z^q)(1+\gamma z^{q'})\).
Suppose the first discrepancy occurs at \(n\ge s,\ n\le CM\).
Write \(c_n=[z^n](F-T)\ne0\).
If \(b_0\nmid n\), we have \(n\equiv r\bmod a\).
There is no contribution of \(\log T\) at \(n\) since any such harmonic would need a bounded multiplier equal to one modulo the order of \(r\).
Thus \([z^n]\log F=c_n\), and (12) would again give \(n=q\) or \(n=q'\).

If \(b_0\mid n\), use \(n+q\).
Here \(a\nmid n\) since \(n<d\), so the coefficient of both \(F\) and \(T\) at \(n+q\) vanishes by the shifted support.
There is no term of \(\log T\) at \(n+q\), since a bounded positive harmonic of \(q\) or \(q'\) congruent to \(q\bmod b_0\) can only be \(q\).
Expanding \(\log(1+(F-T)/T)\), with \(n>q\) and the first positive order of \(T\) equal to \(q\), now gives \([z^{n+q}]\log F=-\beta c_n\).
As in (15) this forces \(n\equiv-r\) or \(-2r\bmod a\).
Again \(2n+s\) or \(n+s\) would be divisible by \(d\).
This contradiction proves the congruence in (19), and the nonzero term at \(s\) gives \(p=s\) since \(a\nmid s\).

<a id="later"></a>
## A later discrepancy on shifted axes

For either (16) or (19), if the first discrepancy \(J\) is finite and \(J/d\to0\), then \(J\mu\to\infty\).
Suppose instead that \(J\mu\) is bounded on a subsequence.
By the corresponding congruence \(J/M\to\infty\).
Write \(T\) for the corresponding rational model.
Both models have numerator and denominator products of boundedly many binomials of coefficient moduli one.
For (16) this uses \(m(\Psi)=0,\ \Psi(0)=1\) and integer coefficients, so all its roots have modulus one by the root formula.
For \(k=2\) take the quadratic factors as binomials in \(x^2,y^2\).
Consequently the proof of (5) applies at \(X=J\) with \(T_*=T\), using the unscaled rotations in the comparison.
Their model-corrected ratios have contact at least \(J\).
Then (7) holds with \(b=J\).

For (16) continue using (17) through \(LJ\).
Each first coordinate has absolute value at most a fixed constant times the corresponding degree divided by \(b_0\), since \(p/q\) is bounded.
For (19) put \(s=q+q'\), \(P=s/b_0,\ Q=(q'-q)/a\), and assign the pairs
\[
       (2n/b_0,0)\quad (b_0\mid n),\qquad
       (P,(2n-s)/a)\quad(b_0\nmid n).
\]
They satisfy \(b_0 i+a j=2n\) and the same bound on the first coordinate, since \(s/q\) is bounded.
The lifted model in this case is \((1+\beta z^qu^P v^{-Q})(1+\gamma z^{q'}u^P v^Q)\).
For (16) replace \(x,y\) by \(z^{p/k}u^P,\ \beta z^{q+p/k}v^Q\), respectively, with \(P,Q\) as in (17).
Every model factor also respects the corresponding degree equation and first-coordinate bound, including the binomials in the numerator.
Thus additions up to \(LJ\) give the unique lift within the resulting first-coordinate interval of length \(O(LJ/b_0)=o(a)\).
This applies to the supports generated by \(F\), the model factors and their formal inverses, and hence to (7) by the unit recursion.

Let \(\mathcal T\) be the lifted model and \(G=\mathcal T E\), where \(E\) is the lifted new product through \(LJ\) as in the [positive lift](#positive).
Put \(G^*=u^P G\) for (16) and \(G^*=u^{-P}G\) for (19).
Since the lift of \(F\) after the same phase shift is additive, \(G^*\) agrees through \(LJ\) with
\[
                 H^*=G^*(z,u,1)+G^*(z,1,v)-G^*(z,1,1).
\]
Undo the phase shift in \(H^*\) to define \(H\).
These are rational functions regular on the relevant closed disks.
Write \(\mathcal T=N/D_0\) as the bounded products of binomials described above.
Multiplying \(G^*-H^*\) by
\[
     D_0(u,v)D_0(u,1)D_0(1,v)D_0(1,1)
\]
with \(z\) suppressed gives a function vanishing through \(LJ\) with bounded absolute coefficient sum at half damping by (7).
On the circle of radius \(e^{-\tau/J}\) we obtain
\[
   |1-H/G|\le
       \frac{C_\tau e^{-\tau L/2}}
            {|N(u,v)D_0(u,1)D_0(1,v)D_0(1,1)|}.
\]
The product in the denominator has at most a fixed number \(B\ge1\) of binomials, all of positive \(z\)-degree in their nonconstant terms.
Using \(\log(1+t)\ll_B t^{1/(2B)}\), Hölder and the uniform inverse half-moment of each factor in the \(z\)-variable gives an integrated positive logarithm tending to zero with \(L\) at fixed \(\tau\).
Jensen gives the analogue of (13) as before.
Hence (11) applies to \(\log|G|\) up to an arbitrarily small error with first generators \(P,Q\) for (16) and \(-P,-Q\) for (19).

For (16), the coefficient arguments in (18) through the determination of \(Y\) apply through any fixed multiple of \(J\) in \(z\)-degree.
Indeed (18) holds through \(LJ\), the same strict \(1/2\) bounds exclude all the same nonzero integer coefficients and the polynomial \(\Psi\) is already fixed by the two low coefficients.
This contradicts the discrepancy at \(J\).

For (19), if \(b_0\nmid J\), the coefficient at degree \(J\) of the lifted logarithm of \(F\) at frequency \((P,(2J-s)/a)\) is the nonzero integer discrepancy.
Neither model factor can have this harmonic, since the first frequency would require harmonic one.
The second frequency is larger than \(Q\), so (11) excludes it by the same strict bound.
If \(b_0\mid J\), then \(a\nmid J\) since \(J<d\).
As in the argument at \(n+q\) for (19), the degree \(J+q\) is absent from both supports since \(a\nmid J\) and \(b_0\mid J\).
Expanding the logarithm of the quotient by the model gives the nonzero discrepancy times \(-\beta\) at degree \(J+q\) and frequency \((2J/b_0+P,-Q)\) after subtracting the model logarithm.
There is no model logarithm at this frequency since the second frequency forces harmonic one of the first factor.
The first frequency exceeds \(P\), again contradicting (11).
This proves the assertion.

<a id="limit"></a>
## Examples and remaining cases

The model in (4) can have both projections arbitrarily large on polynomials of measure zero.
For coprime \(a_1,a_2>1\) put \(p=a_2,\ q=a_1,\ d=pq\) and take
\[
       (1-z^d)\frac{1-z^{p+q}}{(1-z^p)(1-z^q)}
           =\sum_{j=0}^{q-1}z^{jp}+\sum_{j=0}^{p-1}z^{jq}-(1-z^d).
\]
The right side is a polynomial on the two axes and the left side gives measure zero.
All residues occur on each projection.
The first discrepancy from the model with positive signs is exactly at \(d\).
The four rotations by \(1,x,y,xy\) for primitive roots of orders \(a_1,a_2\) have rank three by the pivot rows and the alternating relation.

One can also see a complication when the lifted powers are allowed to have either sign.
With \(x=z^p,\ x'=z^{d-p},\ y=z^q,\ h=xx'\) for the same coprime \(p,q\), direct multiplication gives
\[
       \frac{(1-xy)(1-x'y)}{(1-x)(1-x')(1-y)(1-hy)}
           =\frac{1}{(1-x)(1-x')}+\frac{y}{(1-y)(1-hy)} .
\]
Both sides have a formal expansion on the two axes.
Multiplying by the square of \(1-z^D\) for a common multiple \(D\) of \(d,p,d-p,q,d+q\) clears both denominators on the right and preserves the axes.
The resulting polynomial has measure zero and the expression on the left has mixed factors in two different directions after lifting \(x'\) with frequency opposite to \(x\).
These examples show the limits of an argument requiring boundedly many occupied classes or a single mixed factor at every order.

The unresolved cases include widely separated first scales, small projection orders and later discrepancies when \(J\) is comparable to or larger than \(d\), or when \(J\mu\) is unbounded.
For close positive pivot orders the argument still needs a bound on \(\mu M\) unless a separate estimate supplies (5).
The calculations of (4), (16) and (19) identify initial coefficients and impose no upper bound on the degree of the input.
The energy argument uses the additive relation from the axes.
It gives no way to force such a relation on a general shrinking record.

## Assessment history

### Decision axes

| Field | Value |
| --- | --- |
| date | 2026-12-29T14:34 |
| status | proved |
| reason | I accept the equivalence and the restrictions on the axes under the stated scales and subsequences. The reduction does not settle the rank-three count. |

| Relation | Target | Scope |
| --- | --- | --- |
| argument | [Four rotations](#axes) | Factorial quantifiers, minimality, grouping, paired components, the index loss and both directions of the two-modulus equivalence. |
| statement | [Restrictions](#statement) | The reduction in the preceding section, all hypotheses, both scale alternatives, three-axis exclusions, signs, fixed ranges, shifted models and the clarified degree bound. |
| argument | [Radial bounds](#radius) | All pivot patterns, good shifts, complex determinants, (5)–(6), maximization and corrected contact at both scales. |
| argument | [Finite approximation](#prefix) | Uniform constant and range-dependent onset in (7), character choices, exact truncation, damping and nonvanishing. |
| argument | [Image measures](#energy) | Jensen excesses, absolute integrability, signed and complex weights, Fourier factors and (8)–(11). |
| argument | [Shifted third axis](#three) | Exclusion when the minimum is at least the third-axis pivot, including an empty set. |
| argument | [Mixed coefficients](#mixed) | Signs, finite components, integral denominators and simultaneous exact bounds in (12). |
| argument | [Earlier third term](#third) | Projection, degree budget and cubic coefficient for the centered and remaining shifted cases. |
| argument | [Positive frequencies](#positive) | Both scales, uniqueness, (13)–(14), reciprocal coefficients, (4), finiteness of the first discrepancy and its measure cost. |
| argument | [One change per axis](#shift) | Both pivot orders, automatic order of the offset, (15)–(18), degree and measure of the auxiliary polynomial and parity. |
| argument | [Two early changes](#twochanges) | Pivot differences, both signs, coincidence at the sum, absence of further terms in fixed ranges and (19). |
| argument | [Later shifted discrepancies](#later) | Both rational models, signed lifts, projection error, integrability and both residue cases for finite discrepancies. |
| argument | [Examples and limits](#limit) | Geometric expansions, ranks, measure, projections, opposite lifts and unresolved scale regimes. |
| dependency | [Rotation count](Yin_C_G0979_v2.md#statement) | Rank, stabilizer, small-measure thresholds and powered component multiplicities. |
| dependency | [Cyclotomic grouping](Yin_C_G0979_v2.md#minor) | Both prime cutoffs applied to vanishing sums of at most 24 terms. |
| dependency | [Rank induction](Yin_C_G0979_v2.md#rank) | Rank-two threshold, divisibility and comparison with the rank-three upper bound. |
| dependency | [Bounded index](Yin_C_G0979_v1.md#statement) | Uniformity at fixed class count for arbitrary moduli, normalization and equal root multiplicities. |
| dependency | [Composite inversion](Yin_C_G0979_v1.md#prefix) | Averaging, inversion before deletion, arbitrary tails and absorption. |
| dependency | [Height estimate](Yin_C_G0974_v1.md#test) | Radial means, monotonicity and dependence on the pivot minor. |
| dependency | [Wronskian](Yin_C_G0974_v1.md#determinant) | First coefficient, scaled derivatives, reflection cost, omitted column and iteration for complex rotations. |
| dependency | [Propagation](Yin_C_G0974_v2.md#propagation) | Doubling hypothesis and independence of the fraction from the fixed shrinkage. |
| dependency | [Angular estimates](Yin_C_G0974_v2.md#windows) | Reflection, initial constants, (7)–(10) and harmonic limits for the signed rotations. |
| dependency | [Combining intervals](Yin_C_G0974_v2.md#combine) | Superharmonic comparison, cancellation of the interval scale and absorption. |
| dependency | [Growth](Yin_C_G0974_v2.md#bounded) | Maximization following (13) with exponent one half and lower scale at least the last pivot. |
| dependency | [Inner circles](Yin_C_G0974_v2.md#inner) | Blaschke correction, scaled derivative and radial integration for contact of at least the chosen order. |
| dependency | [Formal product](Yin_C_G0345_v904.md#method) | Unique integral exponents for constant-one series and cancellation on multiples. |
| dependency | [Fourier cutoffs](Yin_C_G0345_v904.md#prefix) | Damped logarithms, (9)–(14), Parseval error, ordered inequality and absorption with the new height bound. |
| dependency | [Damping](Yin_C_G0345_v904.md#quadratic) | Product estimate (18) for both exponent signs and uniform tail control. |
| dependency | [Energy sign](Yin_C_G0345_v991.md#energy) | Gaussian proof of (21), compact supports, mass zero and absolute integrability. |
| support | [Rational relations](Yin_C_G0345_v204.md#orders) | Comparison with the local proof and attribution of the all-pairs bound only. |
| dependency | [Mahler convention](../audits/literature/Den09/Yin_U001.md#mahler-measure) | Section 1, total logarithm, linear factors and natural normalization. |
| dependency | [Jensen](../audits/literature/Hay59/Yin_U001.md#hay59-u001) | Part I, Section 1.2, (1.2), centered counts with multiplicity and boundary roots. |
| dependency | [Cyclotomic degree](../audits/literature/Mil22/Yin_U001.md#cyclotomic-degree) | Characteristic zero and relative degree from the coprime product. |
| support | [Mann attribution](../audits/literature/ND26/Yin_U005.md#nd26-u005-mann) | Evertse after (2.1), rational minimal blocks, repeated roots and both signs. |
| support | [Evertse editions](../audits/literature/Eve99/readme.md#published) | Published locator for the attribution and distinction from the manuscript. |
| dependency | [Poisson formula](../audits/literature/ABR01/readme.md#selected-poisson-attribution) | Interior closed disks and harmonic reproduction. |
| dependency | [Ordered inequality](../audits/literature/JKS24/Yin_U001.md#jks24-u001) | Theorem 1.1(i), sorted integer frequencies, one period and arbitrary complex tail. |
| review | [R2680](../audits/reviews/Yin_R_G2680_v1.md#finding) | Independent review of the entire reduction, proof, examples and the indicated source uses, including the clarification of the degree bound. |

## Current assessment

[Selected decision](#decision-axes)
