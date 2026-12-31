---
author: Yin
---

# Universal divisibility and nonvanishing on multiplicatively independent algebraic tuples

<a id="origin"></a>
## Which tests can recognize the input without a measure threshold?

On 31 December 2026 UTC I proposed this comparison as a strategy delegate for Sheng Yin and developed the argument as his delegated proof writer under the [individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) of the [common Lehmer contract](../tasks/Yin_T_G0002_v1.md#contract).
The [separation rate in C1010 v2](Yin_C_G1010_v2.md#statement) depends on the measure at a specified point.
The [simultaneous test in C1010 v6](Yin_C_G1010_v6.md#statement) uses a positive threshold.
I address the [nonvanishing question in S74](../strategies/Yin_S_G0074.md#defer) under its [multiplicative independence condition](../strategies/Yin_S_G0074.md#independence).

The [paused comparison in S60](../strategies/Yin_S_G0060.md#denominator) supplies an archimedean example satisfying all the real cyclotomic norm inequalities for monomials on one orbit.
Here I allow a rational denominator justified by the divisibility of the entire expression on integral orbits.
At each prime I average over a single family of local inputs shared by all factors of the expression.
The resulting upper bounds on divisibility can be compared simultaneously with the archimedean example, including when its degree differs from the degree being tested.

<a id="statement"></a>
## A uniform obstruction in arbitrary Laurent degree

Let \(b\ge1\) and let \(W_b\) act on \(b\) nonzero coordinates by all permutations and independent inversions.
Use coordinates numbered from \(0\) to \(b-1\).
Write \(z^a=\prod_i z_i^{a_i}\) for \(a\in\mathbb Z^b\).
A tuple is multiplicatively independent if \(z^a=1\) implies \(a=0\).
Equivalently, every nonzero \(a\) gives a nontorsion value.

Consider any nonzero rational Laurent polynomial
\[
 H(Z)=\sum_{a\in\mathbb Z^b} h_a Z^a,\qquad
 L=L(H)=\max_{h_a\ne0}\|a\|_\infty>0,\qquad
 \|H\|_{\mathbb T^b}=\max_{|z_i|=1}|H(z)|.
\]
The support is finite and \(h_a\in\mathbb Q\).
Impose the following two conditions.

1. For every monic irreducible reciprocal \(P\in\mathbb Z[X]\) of degree \(2b\) with constant coefficient one, nontorsion roots and Galois action \(W_b\) on the roots grouped in inverse pairs, \(H(z)\) is an algebraic integer for every ordering of the pairs and every choice of one representative \(z_i\) from each pair.
2. For every multiplicatively independent \(z\in(\overline{\mathbb Q}^{\,\times})^b\), one has \(H(z)\ne0\).
   The coordinates can lie in any finite extension of \(\mathbb Q\), with no restriction on their individual denominators or on their conjugacy.

All logarithms are natural unless a base is displayed.
For every \(\epsilon>0\) there is \(b_0(\epsilon)\) such that for every \(b\ge b_0(\epsilon)\) and every \(H\) satisfying these conditions,
\[
                     \|H\|_{\mathbb T^b}\ge \exp(-\epsilon L).       \tag{1}
\]
In particular
\[
             \lim_{b\to\infty}\ \sup_H
                \frac{-\log\|H\|_{\mathbb T^b}}{L(H)}=0 .
\]
The lower bound zero for the supremum follows from \(H(Z)=Z_0\).
The estimate allows arbitrary \(L\), coefficient denominators, numbers of terms and dependence of \(H\) on \(b\).

In the [trace notation of C1010 v2](Yin_C_G1010_v2.md#statement), put
\[
 F_c(Y)=Y^b+\sum_{j=1}^b c_jY^{b-j}=\prod_i(Y-z_i-z_i^{-1}),
 \qquad P_c(X)=X^b F_c(X+X^{-1}).
\]
Let \(K_b\) consist of the real \(c\) with all roots of \(F_c\) in \([-2,2]\).
For a nonconstant rational polynomial \(D(c)\) taking integer values on \(\mathbb Z^b\), assume its pullback \(H(z)=D(c(z))\) satisfies condition 2.
Then (1) holds with \(\|D\|_{K_b}\) and the ordinary total degree of \(D\).
Indeed the [inverse pair calculation in C1010 v2](Yin_C_G1010_v2.md#roots) gives this norm and degree exactly, and the trace coefficients of a monic integral reciprocal input are integral by the triangular expansion in \(X^b(X+X^{-1})^{b-j}\).

<a id="factors"></a>
## Zeros of rational Laurent factors

We first show that condition 2 implies
\[
 H(Z)=c_* Z^\nu\prod_{j=1}^N \Phi_{m_j}(Z^{a_j}),\qquad
 c_*\in\mathbb Q^\times,\quad \nu\in\mathbb Z^b,\quad
 m_j\ge1,\quad \gcd_i |a_{j,i}|=1 .                                \tag{2}
\]
Here \(\Phi_m\) is the monic cyclotomic polynomial of order \(m\), factors may repeat and \(N=0\) is allowed.
I use the cited external inputs at their recorded statement and proof inspection scopes, without a new audit of the source proofs.
Use [Mil22, Kea Books edition, Lemma 5.9 and Theorem 5.10, pp. 83–84](../audits/literature/Mil22/Yin_U001.md#cyclotomic-degree) for irreducibility over \(\mathbb Q\) and degree \(\varphi(m)\).
We use the integral factorization of \(X^n-1\) into the \(\Phi_m\) for \(m\mid n\).
It follows by grouping the roots by order and inducting on \(n\) by monic division.

Factor in the rational Laurent polynomial ring.
For the factorization and passage to a fraction field below we use the content identity in [Hun74, retained printing, Lemma III.6.11, pp. 162–163](../audits/literature/Hun74/readme.md#primitive-products).
Over a unique factorization domain, clearing denominators and removing contents gives primitive factors, and their product is primitive.
Thus factorizations over the fraction field of a primitive polynomial in one more variable descend up to units.
Iteration from \(\mathbb Q\) gives unique factorization in the polynomial ring, and inverting the variables removes just their prime factors and allows Laurent monomial units.

Let \(f\) be an irreducible nonunit factor.
We can change the exponent lattice by any integral matrix of determinant \(\pm1\), since the corresponding monomial substitution and its inverse preserve algebraic tuples and multiplicative independence.
A primitive integral row can be completed to such a matrix by reducing it to a coordinate row with the integer Euclidean algorithm.
The same applies to a primitive column.

If the differences of the exponents span a line, they are integer multiples of one primitive vector.
After a change of variables and multiplication by a Laurent unit we have a univariate irreducible polynomial with nonzero constant coefficient.
If it has a nontorsion root \(\beta\), take the remaining coordinates to be distinct rational primes avoiding the numerator and denominator of the nonzero rational norm of \(\beta\) from \(\mathbb Q(\beta)\).
Taking the product over the embeddings in any multiplicative relation shows that the exponent of each of these primes is zero.
Then the exponent of \(\beta\) is zero.
This contradicts condition 2.
Hence the factor has the required cyclotomic form up to a unit.

Suppose the differences span a space of dimension at least two.
There is a primitive integral linear form taking its minimum on at least two exponents and taking a larger value on another.
Indeed choose an integral form \(u\) separating the finite support and a second integral form \(v\) independent of \(u\) on the difference space.
For large positive integers \(M\), the minima for \(u\) and \(-Mu+v\) are different and unique.
On the segment between the two forms some minimum is tied, at a rational parameter by equality of two distinct affine functions.
The restriction to the difference space never vanishes there.
Clear denominators and divide by the common divisor.

Use this form for the last exponent after the change of variables.
By multiplying by a Laurent unit, write
\[
 f(t,X)=\sum_{i=0}^h f_i(t)X^i,\qquad
 t=(t_1,\ldots,t_{b-1}),\quad h\ge1,\quad f_h\ne0,
\]
where \(f_0\) has at least two terms.
Choose a nonunit irreducible Laurent factor \(g\) of \(f_0\).
Some \(f_j\), \(j>0\), is coprime to \(g\), since otherwise \(g\) divides \(f\) and the quotient still has positive width in \(X\).

<a id="specialization"></a>
## An independent algebraic zero by specialization

Permute the \(t\) variables so the exponents of \(t_1\) in \(g\) are not all equal.
Remove monomial powers of \(t_1\) from \(g\) and \(f_j\) to get polynomials in \(t_1\) with nonzero constant terms.
The first has positive degree and is primitive over the Laurent ring of the remaining variables by irreducibility.
The two polynomials are coprime over \(\mathbb Q(t_2,\ldots,t_{b-1})\) by the content argument above.
The univariate Euclidean algorithm gives a polynomial combination equal to one over that field.

Specialize \(t_2,\ldots,t_{b-1}\) at distinct positive primes keeping all denominators in this identity nonzero, both end coefficients of the first polynomial nonzero, and \(f_0\) nonzero as a Laurent polynomial in \(t_1\).
This requires avoiding the zeros of a finite product of nonzero polynomials.
It is possible by induction using infinitely many choices of a prime in each variable and the finite univariate root bound, including factors to exclude equality of primes.
For \(b=2\) no specialization is needed here.

After clearing a fixed rational scalar, the specialized first polynomial is \(G\in\mathbb Z[T]\) with \(G(0)\ne0\) and positive degree.
Infinitely many primes divide its nonzero values on the integers, by the [prime supply argument in C345 v262](Yin_C_G0345_v262.md#labels).
Indeed for a product \(M_0\) of any finite list of primes the integer \(G(G(0)M_0 k)/G(0)\) is one modulo \(M_0\) and unbounded in modulus.

Choose such a prime \(q\) outside the primes selected as arguments, those dividing \(G(0)\), and those dividing any denominators or nonzero scalar multipliers needed for the specialized identity and the factorization \(f_0=g(f_0/g)\).
Take a nonzero residue root of \(G\) modulo \(q\).
The identity implies that the specialization of \(f_j\) at that residue is nonzero modulo \(q\).
Powers of \(t_1\) removed above are units there.
Choose a positive integer \(t_1\) in this residue class divisible by a new prime different from \(q\) and from the other coordinates, avoiding the finitely many zeros of \(f_0\).
The two congruences give an infinite progression since the moduli are coprime.
The new prime forces the exponent of \(t_1\) in any relation to vanish, so the \(t_i\) are independent rational \(q\)-units.
For \(R=\mathbb Z_{(q)}\), the rationals with denominator prime to \(q\), we have
\[
           0\ne f_0(t)\in qR,\qquad f_j(t)\in R^\times .
\]

The specialized polynomial in \(X\) has degree at least \(j\) and nonzero constant coefficient.
Take all its roots, with multiplicity, in a finite splitting field over \(\mathbb Q\) as in [Mil22, Proposition 2.7, p. 31](../audits/literature/Mil22/readme.md#finite-splitting-field).
If adjoining each root \(\beta\) to the tuple \(t\) separately gives dependence, some positive power of each \(\beta\) belongs to the group generated by the \(t_i\).
Here the exponent on \(\beta\) in a nontrivial relation must be nonzero.
Thus each inverse root has a positive power in \(R^\times\).
The \(R\)-algebra generated by all inverse roots is a finite \(R\)-module, spanned by products with each exponent below its corresponding power.
Every element of this algebra is integral over \(R\).
Indeed write its multiplication on a finite generating list including \(1\) using an \(R\)-matrix and apply the adjugate to the resulting equations to get a monic polynomial annihilating the element.
A rational number integral over \(R\) lies in \(R\), since for negative \(q\)-valuation the leading power in a monic equation would have uniquely least valuation.
Yet \(f_j(t)/f_0(t)\) is a signed elementary symmetric function of the inverse roots and has negative \(q\)-valuation.
This contradiction gives an independent tuple after adjoining one root.
Applying the inverse monomial change gives an independent algebraic zero of \(H\), contrary to condition 2.
This proves (2).

<a id="density"></a>
## Passing from the full signed group to local coefficients

Put
\[
             \mathcal H(Z)=\prod_{w\in W_b} H(wZ)=D_*(c(Z)).
\]
Here the product is a polynomial over \(\mathbb Q\) in the trace coefficients.
Indeed invariance under inversion in each variable allows grouping its opposite powers into \(Z_i^k+Z_i^{-k}\), a polynomial in \(Z_i+Z_i^{-1}\) by the recurrence starting with \(2,Y\) and continuing by \(C_{k+1}=YC_k-C_{k-1}\).
Permutation invariance then gives the assertion by [Mil22, Theorem 5.36, pp. 99–101](../audits/literature/Mil22/readme.md#symmetric).
On the input class of condition 1 this product is a rational algebraic integer and hence an integer.
Closure of algebraic integers under products follows from the same finite module argument over \(\mathbb Z\), using monic equations to reduce powers.

For \(b\ge4\), these trace coefficient vectors are dense in \(\mathbb Z_p^b\) at every prime \(p\).
We give the application of the [four reductions](Yin_C_G0984_v5.md#approximation) and [group argument of C984 v5](Yin_C_G0984_v5.md#group) to an arbitrary residue class modulo \(p^k\), \(k\ge1\).
Choose four distinct auxiliary primes \(q>4b\) different from \(p\).
At the first three prescribe squarefree monic trace polynomials modulo the respective primes avoiding \(2,-2\), with irreducible degrees
\[
                   (b),\qquad (b-1,1),\qquad (2,1,\ldots,1).
\]
For degree \(e\ge2\) take the orbit of a generator of \(\mathbb F_{q^e}^\times\), which has degree \(e\) since \(q^e-1>q^i-1\) for \(0<i<e\).
We use the finite fields, cyclicity and Frobenius action in [Mil22, Propositions 4.19–4.20 and their proofs, pp. 65–66](../audits/literature/Mil22/readme.md#finite-fields).
There are enough remaining distinct linear roots.
At the fourth prime prescribe \(b\) distinct linear roots avoiding \(2,-2\), exactly one with \(Y^2-4\) nonsquare at that root.
The values \(x+x^{-1}\) for \(x\in\mathbb F_q^\times\) other than \(\pm1\) give \((q-3)/2\) choices with nonzero square discriminant, leaving \((q-1)/2\) with nonsquare discriminant.

Combine these coefficient prescriptions with the given class modulo \(p^k\) by successive solution of congruences with coprime moduli.
In the resulting progression take \(|c_1|>2b\).
The reciprocal lift has distinct roots modulo every auxiliary prime, since the trace roots are distinct and avoid the two branch values.
In the finite Galois splitting field of the lift over \(\mathbb Q\), residue Frobenius at each such prime lifts to an element of the decomposition group by [The26b U001, Stacks Project, Tags 09EC and 09ED, retained October 2026 snapshots](../audits/literature/The26b/Yin_U001.md#the26b-u001).
Here the base is the localization of \(\mathbb Z\) at the auxiliary prime, the roots are integral and reduction separates them.
The finite splitting field and conjugate orbit facts used here are those of [Mil22, pp. 31, 37, 42 and 44–46](../audits/literature/Mil22/readme.md#finite-splitting-field).
The distinct reductions identify the Frobenius cycles on the trace labels with the specified degrees.

The first cycle gives transitivity, and the second makes one stabilizer transitive on the other labels.
Thus the action on pairs is doubly transitive and the third cycle gives all transpositions by conjugation.
The fourth Frobenius acts by a single inversion, whose conjugates give every individual inversion.
This proves the full signed action, hence transitivity on the \(2b\) roots and irreducibility.
The choice of \(c_1\) precludes all roots having modulus one, so by conjugacy all are nontorsion.
Independent inversion of one coordinate in a multiplicative relation then gives a power of that coordinate equal to one if its exponent is nonzero.
Thus these tuples also satisfy the independence in condition 2.

This proves density without imposing a measure bound on the integral inputs.
By continuity of the polynomial \(D_*\) over \(\mathbb Q_p\) and closedness of \(\mathbb Z_p\) we get
\[
                     D_*(\mathbb Z_p^b)\subseteq\mathbb Z_p .        \tag{3}
\]
We have used integrality only for the full product of the values of \(H\).

<a id="local"></a>
## A common distribution at each prime

For each prime \(p\) work in the unramified extension of \(\mathbb Q_p\) of degree \(b\), with integer ring \(\mathcal O\), residue field \(k_p=\mathbb F_{p^b}\) and valuation \(v_p(p)=1\).
Use [Bui15 U001, journal edition, §1, p. 246](../audits/literature/Bui15/Yin_U001.md#bui15-u001) for the arithmetic Frobenius \(\phi\) and its restriction by Teichmüller digits to this finite extension, as in [C904 v277](Yin_C_G0904_v277.md#local).
The digit representatives are zero and the roots of unity of order dividing \(p^b-1\), also for \(p=2\).
Frobenius raises each digit to its \(p\)-th power, has order \(b\) and fixes precisely \(\mathbb Z_p\) in \(\mathcal O\), by the fixed digits in \(\mathbb F_p\).

Let \(\zeta\) be the digit lifting a generator of \(k_p^\times\).
Choose \(U\in\mathcal O\) by independent uniformly distributed digits and put
\[
                 y=\zeta(1+pU),\qquad x_i=\phi^i y
                              \quad(0\le i<b).
\]
All \(x_i\) are units and their trace coefficients are fixed by \(\phi\), so (3) applies.
Use a uniform \(w\in W_b\) independent of \(U\).
For a primitive vector \(a\in\mathbb Z^b\) and \(m\ge1\), set
\[
 Y=(wx)^a=\prod_i x_i^{a'_i},\qquad
 A=\|a\|_\infty,\quad Q=mA,\quad r=\#\{i\mid a_i\ne0\},\qquad
 V_b(a,m)=\sum_p(\log p)\,\mathbb E_p v_p(\Phi_m(Y)).                \tag{4}
\]
Here \(a'\) is the corresponding uniform signed permutation of \(a\), including the multiplicities of equal entries.
Expectation includes both choices \(U,w\).
At a given prime these choices are common to every factor of (2).
No independence between factors will be needed.

Write \(m=p^t n\) with \(p\nmid n\).
Positivity of \(v_p(\Phi_m(Y))\) requires \(Y^m\equiv1\bmod p\), equivalently \(Y^n\equiv1\bmod p\).
Since the residue of \(\zeta\) generates the multiplicative group, this last event is
\[
 E_p=\left\{p^b-1\ \bigm|\ \sum_{i=0}^{b-1} c_i' p^i\right\},
                   \qquad c_i'=m a'_i .                             \tag{5}
\]
It is determined by \(w\).
We claim the bound conditional on \(w\)
\[
 \mathbb E_U v_p(\Phi_m(Y))
         \le {\bf1}_{E_p}\left(t+1+\frac{2}{p-1}\right).             \tag{6}
\]

<a id="digits"></a>
## Conditional valuations including the prime two

Suppose \(E_p\) holds.
Fix \(h\ge1\) and condition on \(U\bmod p^{h-1}\).
This fixes \(Y^n\bmod p^h\).
Changing the next digit from zero to the lift of \(u\in k_p\) multiplies \(Y^n\) modulo \(p^{h+1}\) by
\[
           1+p^h B(u),\qquad B(T)=n\sum_{i=0}^{b-1} a'_i T^{p^i}
                                                \ \in k_p[T].       \tag{7}
\]
The formula uses any lift of \(B(u)\) in the multiplier.
Indeed each \(1+p\phi^i U\) has residue one, its increment is \(p^h\) times a lift of \(u^{p^i}\), and products of two increments vanish modulo \(p^{h+1}\).
The same linear expansion holds for negative powers by inversion.
Primitivity ensures that some \(a'_i\) is nonzero modulo \(p\).
The powers in (7) are distinct, so each fibre of \(B\) has at most \(p^{b-1}\) elements.

If the current residue is the prescribed target \(1\) modulo \(p^h\), a lift to that target modulo \(p^{h+1}\) requires one prescribed value of \(B(u)\).
The conditional probability is at most \(1/p\), since the new digit is uniform even after fixing all preceding ones.
For \(p=2\) the same reasoning applies separately to the target \(-1\), also attained modulo two.
For each of these targets \(\delta\) the probability of \(v_p(Y^n-\delta)\ge h\) is at most \(p^{1-h}\) conditional on \(w\).
Summing over \(h\ge1\) bounds the conditional expectation by \(1+1/(p-1)\) and shows exact equality with the target has probability zero.

We have \(v_p(\Phi_m(Y))\le v_p(Y^m-1)\) by the integral factorization and the unit property.
This proves (6) for \(t=0\).
For odd \(p\), raising a unit congruent to one modulo \(p\) to the \(p\)-th power increases the valuation of its difference from one by one.
Indeed for \(v_p(z)\ge1\) finite, \(pz\) has strictly smaller valuation than all higher terms of \((1+z)^p-1\).
For \(p=2\) and \(t\ge1\), write \(u_0=Y^n\).
Since \(u_0\equiv1\bmod 2\), we have \(u_0^2\equiv1\bmod 4\) in \(\mathcal O\).
Thus almost surely
\[
 v_2(Y^m-1)=v_2(u_0-1)+v_2(u_0+1)+t-1 .
\]
Each of the first two terms has conditional expectation at most two, giving \(t+3\) as required.
Outside \(E_p\) all the valuations of \(\Phi_m(Y)\) are zero.
This finishes (6).

<a id="carries"></a>
## Cyclic carries and large orders

On \(E_p\) every cyclic rotation of the sum in (5) is divisible by \(p^b-1\), since \(p\) is invertible modulo \(p^b-1\) and \(p^b\equiv1\) there.
With indices taken modulo \(b\), put
\[
 k_i=\frac{\sum_{j=0}^{b-1} c'_{i+j}p^j}{p^b-1}\in\mathbb Z .
\]
Then
\[
            p k_{i+1}=k_i+c'_i,\qquad |k_i|\le Q/(p-1).            \tag{8}
\]
The bound follows by the geometric sum.
If \(p>Q+1\), all the \(k_i\) vanish and (8) contradicts \(a\ne0\).
Thus the sum in (4) has only finitely many possible primes.

For \(p>\sqrt Q+2\), choose \(i\) with \(|c'_i|=Q\).
Then \(|k_i|<\sqrt Q\) and \(p\mid k_i+c'_i\).
Regardless of the permutation and signs, \(p\) must divide some positive integer \(Q+j\) with \(|j|<\sqrt Q\).
Their product has logarithm \(O(\sqrt Q\log(2Q))\).
The primes at most \(\sqrt Q+2\) have a sum of logarithms within the same bound, by counting integers.
Also \(\sum_p v_p(m)\log p=\log m\).
Consequently (6) gives
\[
                      V_b(a,m)\ll\sqrt Q\log(2Q).                   \tag{9}
\]
The bound allows the choice of a different witnessing permutation at every prime.

<a id="support"></a>
## The number of occupied positions when \(Q\le b^8\)

Take \(b\) sufficiently large and \(J=\lceil10\log_2 b\rceil\), so that \(b>2J+2\) and \(p^J>2Q\) for every \(p\) in this range of \(Q\).
Call a position occupied if its coefficient is nonzero.
Any array of integers of absolute value at most \(2Q\) satisfying the divisibility in (5) has no occupied position with all \(J\) preceding and all \(J\) following positions vacant.
Indeed the corresponding integers in (8) have absolute value at most \(2Q/(p-1)\).
A run of \(J\) zeros divides the initial integer by \(p^J\), so the integer at the end of the run is zero.
An isolated nonzero entry would therefore give \(k_i=0\) and \(k_{i+J+1}=c'_i/p^{J+1}\) strictly between \(-1\) and \(1\) and nonzero, which is impossible.

For \(r=1\) this gives \(V_b=0\).
For \(r=2\), rotate the two positions to \(0,k\) with \(1\le k\le J\), in the unique order with this short forward distance.
Then \(Q(1+p^k)<p^b-1\), so (5) forces
\[
                         a'_0+p^k a'_k=0 .
\]
Primitivity gives \((|a'_0|,|a'_k|)=(p^k,1)\).
The larger entry \(A>1\) determines the only possible prime and exponent \(k\).
For this pattern the probability of (5) is exactly \(1/(2(b-1))\).
Given the position of the larger entry, the smaller one must lie \(k\) positions ahead and its sign must be opposite.
These conditions also suffice by rotation.
Since \(t\log p\le\log m\), \(\log p\le\log A\) and \(\log p\le p-1\), (6) gives
\[
                    V_b(a,m)\le\frac{\log Q+2}{2(b-1)}
                            \qquad (r=2,\ Q\le b^8).                \tag{10}
\]

Suppose \(r\ge3\) and put \(h=\lceil3\log_2 b\rceil\).
If \(r<(2J+1)h\), a support without an isolated position has at least two distinct unordered pairs at cyclic distance at most \(J\).
For a specified pair of nonzero labels the probability of such proximity is at most \(2J/(b-1)\).
Having exposed the two positions, a second pair sharing one label has conditional probability at most \(2J/(b-2)\).
For disjoint pairs, expose one more position and use \(2J/(b-3)\).
Treat the original labels as distinct even for equal exponents.
A union bound gives probability \(O(r^4J^2/b^2)\).

If \(r\ge(2J+1)h\), select \(h\) occupied positions at pairwise cyclic distance greater than \(J\) by discarding at most \(2J+1\) positions per selection.
Make this choice before revealing the signs.
Condition on the permutation and the signs elsewhere.
Two different assignments of the chosen signs satisfying (5) would give by subtraction a nonzero array bounded by \(2Q\) satisfying the same divisibility with every occupied position isolated.
Thus at most one assignment works, with probability at most \(2^{-h}\le b^{-3}\).

Together these give \(\mathbb P(E_p)\ll(\log b)^{10}/b^2\) for every prime.
Summing (6) through \(Q+1\), using \(\sum_{p\le Q+1}\log p\le (Q+1)\log(Q+1)\) and the contribution \(\log m\) before multiplication by the probability bound, gives
\[
            V_b(a,m)\ll Q(\log b)^{11}/b^2
                         \qquad(r\ge3,\ Q\le b^8).                  \tag{11}
\]

<a id="scales"></a>
## Comparison with the size of the cyclotomic factor

For \(m\ge1\) we have
\[
             \varphi(m)\ge \frac{m}{1+\log_2 m}.
\]
Indeed counting the residues coprime to \(m\) by inclusion and exclusion gives \(\varphi(m)/m=\prod_{p\mid m}(1-1/p)\).
The \(j\)-th distinct prime in increasing order is at least \(j+1\), and their number is at most \(\log_2 m\).
This also gives the formula at \(m=1\) by the empty product.
Thus (9) divided by \(A\varphi(m)/b\) is \(O(b\log^2(2Q)/\sqrt Q)\), tending uniformly to zero for \(Q>b^8\) since the function of \(Q\) is eventually decreasing.
For \(Q\le b^8\) the same ratio in (11) is \(O((\log b)^{12}/b)\).
We obtain
\[
             V_b(a,m)=o\big(A\varphi(m)/b\big)
                \qquad\text{if }Q>b^8\text{ or }r\ge3,              \tag{12}
\]
uniformly as \(b\to\infty\).

<a id="sampling"></a>
## A common archimedean distribution for every large \(b\)

Fix \(0<s<1\).
Choose \(B\ge1\) depending only on \(s\) such that for every \(Q\ge1\)
\[
       B+\log(2Q)+\frac{sQ}{4(1+\log_2 Q)}
                               \ge 4(\log Q+2).                     \tag{13}
\]
This is possible since the term with numerator \(sQ\) dominates \(\log Q\) at infinity.

Use the [degrees in C984 v3](Yin_C_G0984_v3.md#statement) and the [rational orbit of C984 v5, (1)–(2)](Yin_C_G0984_v5.md#statement) for these \(s,B\) and one fixed denominator prime.
For each sufficiently large \(b\), choose an available size \(b'\) with \(b\le b'\le3b\).
Indeed the sizes are \(n l(n)+1\), where \(l(n)\) is the largest power of two at most \(\kappa\log n\) for a fixed sufficiently small \(\kappa>0\).
Take the first size at least \(b\).
The ratio to its predecessor is at most \(2n/(n-1)\) for large \(n\), since \(l(n)\le2l(n-1)\).
The chosen \(n\) tends to infinity with \(b\).

Write \(d'=2b'\) and denote the calibration representatives by \(\xi_0=e^\sigma,\xi_1,\ldots,\xi_{b'-1}\), with \(|\sigma-s|<1/d'\) and all other moduli one.
Every nontrivial monomial is nontorsion.
Sample \(b\) distinct indices in order uniformly without replacement and independently invert each selected representative with probability one half.
Write \(X\) for this tuple.
Every sample satisfies
\[
                    \sum_i \bigl|\log|X_i|\bigr|\le \sigma .                   \tag{14}
\]
For every factor in (2) put
\[
             A_\infty(a,m)=\mathbb E_\infty\log|\Phi_m(X^a)|.
\]
Padding \(a\) by \(b'-b\) zeros gives exactly the same law for the monomial under a uniform signed permutation on all \(b'\) coordinates.
By the [full signed action and log norm calculation in C984 v5](Yin_C_G0984_v5.md#norms), this expectation is the logarithm of the absolute norm of the cyclotomic value from the field generated by the monomial to \(\mathbb Q\), divided by the degree of that field.
Each embedding of that field occurs equally often.
Hence (1) of that Claim gives for every \(a,m\) here
\[
             A_\infty(a,m)\ge
               \frac{\sigma\varphi(m)}{8d'}\sum_i |a_i|
                        \ge \frac{s A\varphi(m)}{96 b}              \tag{15}
\]
for large \(b\), using \(\sigma\ge s/2\) and \(b'\le3b\).

For \(r=2\) let \(u,v\) be the two positive absolute exponents.
Use the distinct inverse pairs in (2) of C984 v5.
There are \(4b'(b'-1)\) ordered signed choices.
For each one the homogeneous value at \(x^u,y^v\) is \(y^{v\varphi(m)}\Phi_m(x^u/y^v)\).
The log modulus of the first factor averages to zero by inversion, and the ratio has the required signed law.
The sum in that Claim is divided by \(d'\), so its lower bound yields
\[
           A_\infty(a,m)\ge
           \frac{B+\log(2Q)+s A\varphi(m)/4}{2(b'-1)} .             \tag{16}
\]
This uses only distinct pairs even when \(u=v\) and \(m=1\).
As \(A\varphi(m)\ge Q/(1+\log_2 Q)\) and \(b'-1\le4(b-1)\) for \(b\ge2\), (13) and (16) dominate (10).
For \(r=1,\ Q\le b^8\) we have \(V_b=0\).
In all other cases (12) and (15) suffice.
Thus for all sufficiently large \(b\) depending on \(s\), simultaneously for all primitive \(a\) and all \(m\ge1\),
\[
                         A_\infty(a,m)\ge V_b(a,m).                 \tag{17}
\]

<a id="product"></a>
## Paying for the entire rational denominator

For the local tuple \(x\) of (4), almost surely none of the finitely many factors at any of the finitely many labelings vanishes, by (6) and the uniform distribution on \(W_b\).
Since all coordinates are units, (2) and (3) give
\[
 0\le \frac{\mathbb E_U v_p(\mathcal H(x))}{|W_b|}
    =v_p(c_*)+\sum_{j=1}^N\mathbb E_p v_p(\Phi_{m_j}((wx)^{a_j})).
\]
This sums valuations of the actual product before averaging.
Multiplying by \(\log p\) and summing over primes gives
\[
                  0\le \log|c_*|+\sum_j V_b(a_j,m_j).
\]
Each sum is finite by (8) and rationality of \(c_*\).
On the archimedean samples the log modulus of \(X^\nu\) has mean zero by inversion, so (17) gives
\[
         \mathbb E_\infty\log|H(X)|
                     =\log|c_*|+\sum_j A_\infty(a_j,m_j)\ge0 .
\]
For each variable, multiply by its \(L\)-th power inside the unit disk, or invert the variable first for an exterior point.
The resulting polynomial on the disk has the same boundary modulus.
The [disk maximum argument of C1010 v2, (8)](Yin_C_G1010_v2.md#roots) applied successively therefore gives
\[
           \log|H(X)|\le \log\|H\|_{\mathbb T^b}
                        +L\sum_i\bigl|\log|X_i|\bigr|
                   \le \log\|H\|_{\mathbb T^b}+L\sigma .
\]
Taking \(0<s<\min(1,\epsilon/2)\) and then \(b\) sufficiently large gives (1).

<a id="limits"></a>
## Scope for strict records

Use the [Haar probability normalization of Den09, arXiv v1, §1, pp. 1–2](../audits/literature/Den09/Yin_U001.md#mahler-measure) and the [one-variable formula derived from Hay59, TIFR electronic edition, Part I, §1.2, pp. 3–4, (1.2)](../audits/literature/Den09/Yin_U001.md#root-formula-scope).
For a monic reciprocal unit polynomial \(P\), summing \(\bigl|\log |z_i|\bigr|\) over all inverse pairs gives its total logarithmic measure \(m(P)\).
For \(P\) in condition 1, all signed labelings are independent, so \(\mathcal H(z)\) is a nonzero integer by conditions 1 and 2.
Applying the disk bound to every labeling gives \(1\le|\mathcal H(z)|^{1/|W_b|}\le \exp(Lm(P))\|H\|_{\mathbb T^b}\).
Thus (1) rules out a uniform positive lower bound obtained from this comparison alone.
For the full rational calibration the primitive integral polynomial also pays the logarithm of its leading coefficient as in [C984 v5](Yin_C_G0984_v5.md#statement).
The local laws used for divisibility can vary with the prime and need not arise from this orbit.

On [shrinking strict records](Yin_C_G0933_v35.md#records) every power retains the degree.
This excludes torsion quotients of distinct roots.
Neither the full signed group nor multiplicative independence of representatives is assumed for all such records.
Condition 2 includes algebraic tuples outside the units, as needed in the specialization argument.
The obstruction leaves open nonvanishing based on the unit condition or on extra arithmetic information about the particular record.

## Assessment history

### Decision independent-coordinates

| Field | Value |
| --- | --- |
| date | 2026-12-31T07:42 |
| status | proved |
| reason | I adopt (1) and the uniform limiting and trace consequences after R3070. I checked the order of the two universal quantifiers, the specializations that leave the unit locus, the joint valuation law for all factors simultaneously and the passage to every large dimension by distinct sampling. For the source question in R3070, I also checked the Schur reference on manuscript pp. 2 and 9 of Luca and Pollack. The prime argument used here is fully local. Nonvanishing solely on units is a different condition and independence of the representatives is not inferred for every record. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C1010 v8](#statement) | For rational Laurent tests integral on every labeling of full signed reciprocal orbits, nonvanishing at all multiplicatively independent algebraic tuples forces the supremal separation rate to tend to zero in growing dimension. The same holds for the stated trace polynomial tests. |
| argument | [Factors](#factors) | Reduction to cyclotomic polynomials in primitive monomials. |
| argument | [Independent zero](#specialization) | The specialization including one finite valuation. |
| argument | [Integral values](#density) | From all signed labelings to local trace coefficients. |
| argument | [Joint model](#local) | A single unramified law for all factors at a prime. |
| argument | [Higher digits](#digits) | Conditional valuations and the prime two. |
| argument | [Carry equations](#carries) | Cyclic equations and large orders. |
| argument | [Small orders](#support) | Occupied labels and the paired exception. |
| argument | [Uniform comparison](#scales) | Finite costs against the size of the cyclotomic factor. |
| argument | [Distinct labels](#sampling) | One real distribution in each sufficiently large dimension. |
| argument | [Full denominator](#product) | Integrality of the symmetrization and the supremum. |
| argument | [Scope](#limits) | The stronger nonvanishing assumption and the remaining unit question. |
| dependency | [C1010 v2](Yin_C_G1010_v2.md#roots) | Trace degree and Laurent bound. |
| dependency | [Mil22](../audits/literature/Mil22/Yin_U001.md#cyclotomic-degree) | Cyclotomic factors. |
| dependency | [Hun74](../audits/literature/Hun74/readme.md#primitive-products) | Primitive products. |
| dependency | [C345 v262](Yin_C_G0345_v262.md#labels) | Prime avoidance. |
| dependency | [Mil22](../audits/literature/Mil22/readme.md#finite-splitting-field) | Conjugacy and extension. |
| dependency | [Mil22](../audits/literature/Mil22/readme.md#symmetric) | Symmetric polynomials. |
| dependency | [C984 v5](Yin_C_G0984_v5.md#approximation) | Approximation at one prescribed prime. |
| dependency | [C984 v5](Yin_C_G0984_v5.md#group) | Auxiliary congruences. |
| dependency | [Mil22](../audits/literature/Mil22/readme.md#finite-fields) | Finite residue fields. |
| dependency | [The26b](../audits/literature/The26b/Yin_U001.md#the26b-u001) | Local valuations. |
| dependency | [Bui15](../audits/literature/Bui15/Yin_U001.md#bui15-u001) | Unramified Frobenius. |
| dependency | [C904 v277](Yin_C_G0904_v277.md#local) | Local comparison. |
| dependency | [C984 v3](Yin_C_G0984_v3.md#statement) | Sequence of sizes. |
| dependency | [C984 v5](Yin_C_G0984_v5.md#statement) | One rational calibration. |
| dependency | [C984 v5](Yin_C_G0984_v5.md#norms) | Monomial comparisons. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#mahler-measure) | Torus integral. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#root-formula-scope) | One-variable convention. |
| support | [LP12](../audits/literature/LP12/readme.md#prime-values) | Attribution of the elementary prime result. |
| support | [C933 v35](Yin_C_G0933_v35.md#records) | Strict record hypotheses. |
| review | [R3070](../audits/reviews/Yin_R_G3070_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |

## Current assessment

[Selected decision](#decision-independent-coordinates)
