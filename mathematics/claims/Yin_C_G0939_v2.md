---
author: Yin
---

# Rational representatives for periodic data lifted to algebraic integers

<a id="origin"></a>
## Recovering a rational summand from all the conjugates

I developed this argument on 30 December 2026 UTC for Sheng Yin under the [individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) of the [common Lehmer contract](../tasks/Yin_T_G0002_v1.md#contract).
For the [lifts of power traces](Yin_C_G0992_v10.md#statement) the coefficients divided by a prime are rational modulo algebraic integers.
The rational parts themselves need not have bounded Fourier norm if one takes the centered representatives.
I modify the [determinant in C939 v1](Yin_C_G0939_v1.md#detector) by giving the class of the identity its own row and column.
This makes the determinant independent of the rational part, even if its denominator varies with the position.
The identity coefficient can then be recovered separately.
A norm test at a fixed integer removes the extra scalar introduced by a relative trace.

<a id="statement"></a>
## An exact lift over the rationals

On \(G=\mathbb Z/m\mathbb Z,\ m\ge1\), use the [Fourier algebra norm](../audits/literature/San20/Yin_U001.md#finite-abelian-fourier-algebra-norm)
\[
 \widehat f(\chi)=\frac1m\sum_{t\in G}f(t)\overline{\chi(t)},\qquad
                   \|f\|_A=\sum_{\chi\in\widehat G}|\widehat f(\chi)|.
\]
Write \(\boldsymbol\mu_n\) for the group of \(n\)-th roots of unity and \(E=\bigcup_{n\ge1}\mathbb Q(\boldsymbol\mu_n)\).
An average over the embeddings of a number field counts all embeddings in \(\mathbb C\), including both members of a complex pair.
All integers in a number field mean algebraic integers unless indicated otherwise.

Fix \(M\ge1\) and an integer \(D\ge1\).
Take any number field \(K\subset\mathbb C\) of relative degree
\[
                            b=[KE:E]\le D .
\]
Let \(r:G\to\mathbb Q,\ f:G\to K\) satisfy
\[
       f(t)-r(t)\in\mathcal O_K\quad(t\in G),\qquad
       \big(\mathbb E_\sigma\|\sigma f\|_A^{2b}\big)^{1/(2b)}
                              \le M.                                 \tag{1}
\]
Here \((\sigma f)(t)=\sigma(f(t))\).
Then there exists \(q:G\to\mathbb Q\) such that
\[
      \boxed{\quad q(t)-r(t)\in\mathbb Z\quad(t\in G),\qquad
                  \|q\|_A\ll_{M,D}1.\quad}                           \tag{2}
\]
The bound does not involve the period, the absolute field degree or the denominators of \(r\).
The representative \(q\) is on the original period group.
For \(b=1\) only the mean square in (1) is required.
For families the existence of lifts with bounded \(M,D\) in (1) is thus equivalent to the existence of uniformly bounded rational lifts for the Fourier norm.
The converse uses \(K=\mathbb Q\).

For example let \(r(t)=t_j/p\) at the representative \(j\) in a period of [C992 v10](Yin_C_G0992_v10.md#statement), where \(t_j\) is the power trace.
For \(f(t)=E_j/p\) in that notation, \(\|\sigma f\|_A\) is the sum of absolute values of the embedded Fourier weights divided by \(p\), since a field embedding permutes the frequencies after extension.
A lift obeying (1) gives a rational integer lift \(p q(t)\equiv t_j\bmod p\) with the same period and bounded Fourier norm after dividing by \(p\).
It need not preserve prescribed ideals, the particular support or symmetry.
A bound for the average of \(\log(1+\|\sigma f\|_A)\) alone is outside (1).

<a id="mean"></a>
## From the mean square to all embeddings in a cyclotomic field

First suppose \(K\subset E\).
Pass to a finite cyclotomic field containing \(K\), which repeats each embedding of \(K\) equally often.
For any automorphism \(\tau\) of the larger field, \(f-\tau f\) takes cyclotomic integer values because \(\tau\) fixes \(r\).
Its mean square Fourier norm, after taking the square root, is at most \(2M\), by the triangle inequality and permutation of the embeddings.
Apply [C345 v981, (3)](Yin_C_G0345_v981.md#mean), the mean square version of [C939 v1](Yin_C_G0939_v1.md#statement), to this difference.
It has a presentation as a bounded signed sum of functions
\[
              \xi\eta^t\mathbf1_{\{t\equiv a\bmod h\}},
                 \qquad h\ge1,\quad \xi,\eta\text{ roots of unity}.   \tag{3}
\]
Each summand has norm one on a common period.
Enlarging the period preserves the norm of the original function by character orthogonality.
Thus \(\|f-\tau f\|_A\ll_M1\) uniformly in \(\tau\).
One embedding has norm at most \(M\), and every embedding extends to an automorphism of the finite cyclotomic field.
Applying the triangle inequality first for that automorphism and then for every \(\tau\) gives
\[
                        \max_\tau\|\tau f\|_A\ll_M1 .                \tag{4}
\]

We can first reduce \(r(t)\) modulo one to \([-1/2,1/2)\), since this has no effect on the problem or on \(f\).
By (4), \(f(t)-r(t)\) has bounded house, so [Loxton's length bound](../audits/literature/Lox72/Yin_U001.md#mean-square) writes it as a bounded sum of roots of unity.
We do not apply the periodic function theorem to \(f-r\), whose Fourier norm is unknown.

<a id="induction"></a>
## Induction allowing an unknown component in a fixed field

Use the following stronger statement.
Assume (4) with bound \(C\), \(f-r\) cyclotomic integral, and for every \(t\) an expression
\[
    f(t)=h(t)+\sum_{\lambda=1}^{k(t)} c_\lambda(t)\xi_\lambda(t),
        \qquad 0\le k(t)\le k,\qquad
        h(t)\in E_0=\mathbb Q(\boldsymbol\mu_{D_0}),                  \tag{5}
\]
where \(D_0\ge1\) is fixed, the \(c_\lambda(t)\) belong to a fixed finite set \(\mathcal C\) of nonzero integers in \(E_0\) and each \(\xi_\lambda(t)\) is a root of unity.
We will prove (2) with the bound depending on \(C,k,D_0,\mathcal C\).
There is no norm assumption on the function \(h\) in (5).
It satisfies \(h(t)-r(t)\in\mathcal O_{E_0}\) by integrality of all the other terms and intersection with \(E_0\).
The initial instance has \(D_0=1,\ h=r,\ \mathcal C=\{1\}\) and \(k\) bounded by Loxton's result.

For any fixed \(D_1\ge1\), let \(\pi_{D_1}:\mathbb Q(\zeta_{D_1})\to\mathbb Q\) denote the constant coordinate on the power basis of a primitive \(D_1\)-th root.
It fixes rational numbers and takes the ring of integers into \(\mathbb Z\), since this ring is [\(\mathbb Z[\zeta_{D_1}]\)](../audits/literature/Bel17/Yin_U001.md#bel17-u001).
As a complex linear combination of the field embeddings it has a fixed finite sum of absolute coefficients, by inversion of the matrix of the powers at distinct roots.
Its pointwise application to a function \(H\) with values in this field gives
\[
           \|\pi_{D_1}H\|_A\ll_{D_1}\max_\sigma\|\sigma H\|_A.        \tag{6}
\]
When \(k=0\) we apply \(\pi_{D_0}\) to \(f=h\).
For \(k\ge1\) choose a sufficiently large threshold \(P_0\) depending only on the current data and put
\[
           D_1=\operatorname{lcm}\left(D_0,\prod_{\substack{p\le P_0\\p\ {\rm prime}}}p\right).
\]
Choose \(N\) divisible by \(D_1\) and all the orders in (5), and write
\[
 \mathcal L=\boldsymbol\mu_N/\boldsymbol\mu_{D_1},\qquad
 \Omega=\{u\in(\mathbb Z/N\mathbb Z)^\times:u\equiv1\bmod D_1\},
          \qquad f_u=\sigma_u f,\qquad \sigma_u(\zeta_N)=\zeta_N^u .
\]
Use the [cyclotomic automorphisms](../audits/literature/Mil22/Yin_U001.md#cyclotomic-degree) as in C939 v1.
Enlargement does not change the norm bound on conjugates.

<a id="detector"></a>
## Reserving one class for the component in the fixed field

Call \(t\) full if its presentation has \(k\) terms after \(h\) and their classes in \(\mathcal L\) are distinct and nonidentity.
We detect the ordered lists of these \(k\) classes at the full positions.
The determinant below is invariant under addition of a common scalar to all the matrix entries before differencing.

Choose \(a_i,b_j\bmod N\) for \(0\le i,j\le k\) uniformly subject to
\[
  a_i\equiv0\bmod D_1,\qquad b_j\equiv1\bmod D_1,\qquad
                  a_i+b_j\in\Omega\quad(0\le i,j\le k).
\]
There are admissible choices, for instance all \(a_i=0,\ b_j=1\).
For \(1\le i,j\le k\) form
\[
     A_{ij}= f_{a_i+b_j}-f_{a_i+b_0}-f_{a_0+b_j}+f_{a_0+b_0}.
\]
The term \(h(t)\) cancels since every automorphism fixes \(E_0\).
For each summand in (5) its contribution is
\[
             c_\lambda(t)\big(\xi_\lambda(t)^{a_i}-\xi_\lambda(t)^{a_0}\big)
                      \big(\xi_\lambda(t)^{b_j}-\xi_\lambda(t)^{b_0}\big).
\]
A term from the identity class gives zero.
Two terms of the same class have identical first vector.
Hence \(\det A(t)=0\) outside the full positions.

On \(G\times\boldsymbol\mu_N^k\) form
\[
           Z(t,\eta)=\mathbb E\left[\det A(t)
                                \prod_{i=1}^k\eta_i^{-a_i-b_i}\right].
\]
Its Fourier norm is at most \(k!(4C)^k\) by the algebra inequality and (4) with bound \(C\).
Multiply by the indicator that the classes of \(\eta_1,\ldots,\eta_k\) are distinct and nonidentity and call the result \(Z_0\).
Each excluded equality is with an index or with the identity class, so this costs a factor at most \(2^{k(k+1)/2}\) in norm by the bound one for a subgroup indicator.
Its modulus depends only on the classes by the residue conditions on the random exponents.

At a full position introduce \(\xi_0=\eta_0=1\) and suppress \(t\).
Then
\[
          \det A=\left(\prod_{\lambda=1}^k c_\lambda\right)
           \det(\xi_\lambda^{a_i})_{0\le i,\lambda\le k}
           \det(\xi_\lambda^{b_j})_{0\le j,\lambda\le k} .           \tag{7}
\]
Indeed subtract row zero from every other row in the two determinants and expand in the column of ones.
The resulting determinants are precisely those of the two matrices of differences whose product with the diagonal of coefficients gives \(A\), using a transpose on the right.

This is the [determinant calculation of C939 v1](Yin_C_G0939_v1.md#detector) at size \(k+1\) with the added class fixed, and with no \(h(t)\) in the coefficient product.
In the permutation expansion the ratios \(\xi_{\pi(i)}/\eta_i,\xi_{\rho(i)}/\eta_i\) all lie in \(\boldsymbol\mu_{D_1}\) exactly for the unique two matching permutations when the tuple lists all the classes.
In this case both permutations fix zero, their signs cancel and the phase is constant of modulus one.
For any other term a prime power component of one ratio is nontrivial modulo the smaller group.
At a prime dividing \(D_1\) the corresponding conditional average then vanishes by character orthogonality on the prescribed coset.
At a prime \(p\nmid D_1\), the unconditional average at this component vanishes, and conditioning excludes probability at most \((k+1)^2/p\).
For \(P_0>2(k+1)^2\) this gives modulus at most \(2(k+1)^2/P_0\).
The laws and characters factor over the prime powers.

It follows that \(|Z_0|^2\) differs uniformly by \(O_{k,\mathcal C}(1/P_0)\) from zero except on the matching lists at full positions, where it differs by that amount from \(\prod_{\lambda=1}^k|c_\lambda|^2\).
The finite set of target values and the Fourier norm bound before rounding are independent of \(P_0,D_1,N\).
Apply the [finite value test in C939 v1](Yin_C_G0939_v1.md#rounding), choosing \(P_0\) sufficiently large in terms of just \(C,k,\mathcal C,D_0\).
The indicator \(I\) of the matching lists at full positions is a bounded signed sum of coset indicators on the product group.
It descends to \(G\times\mathcal L^k\).
The descended norm is unchanged by pullback, so [Sanders's integer theorem](../audits/literature/San20/Yin_U001.md#san20-u001) gives boundedly many signed coset indicators there as well.

<a id="recover"></a>
## Recovering the unknown function on the full positions

Each fiber of \(I\) contains either \(k!\) points or none.
Apply the [fiber argument of C939 v1](Yin_C_G0939_v1.md#fibres).
It gives an indicator \(E_1\) of the full positions with bounded Fourier norm on \(G\).
On \(G'=\mathbb Z/(mN)\mathbb Z\), the pullback of these positions is partitioned into boundedly many parts with indicators of bounded norm.
On a part with indicator \(B_0\), there is an ordering of the \(k\) distinct nonidentity classes by lifts \(\eta_i(t)\) to \(\boldsymbol\mu_N\).
Each lift on the part is given on a whole containing progression by a root of unity times a power of another root of unity in the progression index.
The construction there first removes large fibers by the support uncertainty estimate and extends each lift from the progression as a constant times a character of \(G'\).
Thus no factor depending on the index of the progression is incurred in its Fourier norm.

Set \(\eta_0=1,\ d_0=h\) on this part.
There are \(d_i(t)\in\mathcal C\boldsymbol\mu_{D_1}\) for \(1\le i\le k\) with
\[
                      f(t)=\sum_{i=0}^k d_i(t)\eta_i(t)
\]
there.
All coefficients lie in \(\mathbb Q(\boldsymbol\mu_{D_1})\).
Extend the \(d_i\) by zero outside the part.
For any unit class \(u\bmod D_1\) average over the set \(\Omega_u\) of units modulo \(N\) lifting this class.
Let
\[
 \begin{split}
      b_i(t)&=B_0(t)\mathbb E_{a\in\Omega_u}
                              f_a(t)\eta_i(t)^{-a},\\
      V_{ij}(t)&=B_0(t)\mathbb E_{a\in\Omega_u}
                 \big(\eta_j(t)/\eta_i(t)\big)^a\quad (j\ne i),
                      \qquad V_{ii}=0 .
 \end{split}
\]
Here \(f_a=\sigma_a f\) for any unit \(a\bmod N\).
Each \(\|b_i\|_A\le C\|B_0\|_A\).
With \(\sigma_u\) acting on the coefficients at level \(D_1\),
\[
                         b=(I_{k+1}+V)\sigma_u(d).
\]
Use [the powers of the off-diagonal entries](Yin_C_G0939_v1.md#averages) and [the matrix series](Yin_C_G0939_v1.md#coefficients) at size \(k+1\), with the [coset version in C345 v981](Yin_C_G0345_v981.md#matching).
Indeed all ratios between distinct classes, including ratios with the identity, remain nontrivial modulo \(\boldsymbol\mu_{D_1}\) throughout the part.
For \(s\ge3\) the bound on the \(s\)-th power of a fixed off-diagonal entry is \(2\|B_0\|_A(P_0-1)^{2-s}\).
As in that matrix series, the other factors are averages of characters on the common progression with norm at most one before multiplication by the part indicator, which is needed only once.
In a product of length \(s\) some ordered pair is used at least \(s/(k+1)^2\) times.
The series of powers of \(-V\) converges in entrywise Fourier norm with bounded sum after imposing also \(P_0>(2(k+1))^{2(k+1)^2}+2\).
This estimate is independent of \(u\) and of the values taken by \(h\).

It follows that \(\|\sigma_u(B_0 h)\|_A\) is bounded for every \(u\), using the zeroth coordinate.
Summing across the parts and returning to \(G\) bounds all the conjugate norms of \(E_1 h\).
The latter is an actual function on \(G\), since \(h\) was chosen in (5) on \(G\), and its class does not depend on a graph ordering.
Thus \(\pi_{D_0}(E_1 h)\) is a bounded rational lift of \(E_1 r\) by (6).
No fixed finite range for \(h\) is required.

On the other positions, group the summands of (5) by their classes in \(\mathcal L\).
Absorb the identity class into \(h\).
For each of the other classes factor out one root of unity.
The resulting coefficient is a sum of at most \(k\) members of \(\mathcal C\boldsymbol\mu_{D_1}\).
Drop zero terms.
There are at most \(k-1\) remaining classes.
The new coefficient set is finite and the new offset is in \(\mathbb Q(\boldsymbol\mu_{D_1})\).
On the full positions take all these new data to be zero.
This gives (5) with cap \(k-1\) for \((1-E_1)f\), and the bound on the conjugate norms grows by a factor at most \(1+\|E_1\|_A\).
Apply induction to it and \((1-E_1)r\), then add the two rational lifts.
This proves (2) for the cyclotomic case.

<a id="divisibility"></a>
## Recognizing divisibility at a fixed modulus

We need an additional consequence of [C345 v981, (3)](Yin_C_G0345_v981.md#mean).
Let \(A\) be a function on \(G\) taking values in cyclotomic integers, with
\[
                     \mathbb E_\sigma\|\sigma A\|_A^2\le C^2 .
\]
For a fixed positive integer \(a\), the indicator of \(A(t)\) being divisible by \(a\) in the cyclotomic integers has Fourier norm bounded in terms of \(C,a\) only.
In fact the estimate below is independent of \(a\).
Divisibility is the integrality of \(A(t)/a\), independent of enlarging the field.

Write \(A\) as at most \(s\) signed terms (3), with \(s\) bounded in terms of \(C\).
Take a common period divisible by \(m\), all the progression moduli and all the orders of the characters.
It suffices to bound the norm of the indicator on this larger period group.
Let \(D_2\) be the product of the primes at most \(s+1\) and enlarge the common cyclotomic field to \(\mathbb Q(\zeta_N)\) with \(D_2\mid N\).

For a sum \(z\) of at most \(s\) signed \(N\)-th roots of unity, group its terms by their classes modulo \(\boldsymbol\mu_{D_2}\).
Then \(z\) is divisible by \(a\) if and only if every group sum is divisible by \(a\).
To prove necessity use induction on \(N/D_2\).
At a step remove a prime \(p\mid N/D_2\).
If \(p^2\mid N\), the ring \(\mathbb Z[\zeta_N]\) is free over \(\mathbb Z[\zeta_{N/p}]\) on \(1,\zeta_N,\ldots,\zeta_N^{p-1}\), using compatible roots.
Indeed the power relation generates the ring over the smaller ring with these powers, and the degree ratio is \(p\) by [cyclotomic degrees](../audits/literature/Mil22/Yin_U001.md#cyclotomic-degree).
Thus each group modulo \(\boldsymbol\mu_{N/p}\) separately gives a coefficient divisible by \(a\) after its representative has been factored out.
If \(p^2\nmid N\), then \(p\nmid D_2\) and \(p>s\).
The \(p\)-component of the terms omits at least one of the \(p\) choices.
Any \(p-1\) of the powers of \(\zeta_p\) form a basis over \(\mathbb Z[\zeta_{N/p}]\), since their sum with the omitted power is zero, they generate the same module as all the powers, and the degree ratio is \(p-1\).
Thus the same divisibility holds for each occupied group.
In both cases apply induction to the coefficient in the smaller field.
The ratio of two terms in a group is unchanged by removing the common root of unity.
The case \(N=D_2\) and sufficiency are immediate.
The proof uses the [cyclotomic integer ring](../audits/literature/Bel17/Yin_U001.md#bel17-u001), including when \(a\) shares factors with \(N\).

Partition the enlarged period group by the active terms in (3) and by each equality of a ratio of two of their phases to a specified member of \(\boldsymbol\mu_{D_2}\).
Each test is a coset condition or empty, and there are boundedly many tests in terms of \(s\).
Their Boolean combinations have bounded Fourier norm by expanding products of indicators and complements.
On each part, after dividing every group by one of its members, all the signed sums to be tested are fixed.
The preceding divisibility criterion therefore proves the asserted bound.

<a id="relative"></a>
## Removing the degree of the relative trace

Choose a finite cyclotomic field \(F_0\) such that \(K'=K F_0\) has degree \(b\) over \(F_0\).
For instance, take a primitive element for \(K/\mathbb Q\) and include the coefficients of its minimal polynomial over \(E\) in \(F_0\).
The polynomial remains irreducible over \(F_0\) and the element generates \(K'\) there.
These extension and embedding operations use the [finite field extension conventions](../audits/literature/Mil22/readme.md#finite-splitting-field).
Compute traces and norms of function values in the extension \(K'/F_0\) pointwise.

Let \(f_0=\operatorname{Tr}_{K'/F_0}(f)\).
Then \(f_0-br\) is integral and
\[
         \big(\mathbb E_\tau\|\tau f_0\|_A^2\big)^{1/2}\le bM
\]
over embeddings of \(F_0\), by the triangle inequality and Cauchy–Schwarz on the \(b\) extensions of each embedding.
Apply the cyclotomic result to \(f_0,br\).
It gives \(q_0:G\to\mathbb Q\) of bounded Fourier norm such that \(c=br-q_0\) is integer valued.
The function
\[
                       X=b f-q_0=c+b(f-r)
\]
takes values in \(\mathcal O_{K'}\), and the \(2b\)-th mean of its Fourier norms to the power \(1/(2b)\) is bounded in terms of \(D,M\).

For each \(j\in\{0,\ldots,b-1\}\) consider the cyclotomic integer function
\[
                  A_j=\operatorname{N}_{K'/F_0}(X-j).
\]
Its mean square Fourier norm is bounded in terms of \(D,M\).
Indeed if \(\sigma\) runs through the \(b\) extensions of \(\tau\), the algebra inequality and the arithmetic-geometric mean inequality give
\[
        \|\tau A_j\|_A^2\le \prod_{\sigma\mid\tau}\|\sigma X-j\|_A^2
             \le\frac1b\sum_{\sigma\mid\tau}\|\sigma X-j\|_A^{2b}.
\]
Average this inequality over \(\tau\).
We claim the equivalence
\[
                c(t)\equiv j\bmod b
           \quad\Longleftrightarrow\quad b^b\mid A_j(t)
                         \quad\text{in }\mathcal O_{F_0}.              \tag{8}
\]
If \(b\mid c(t)-j\) then \(X(t)-j\) is divisible by \(b\), giving the implication by multiplication of its \(b\) images.
Otherwise choose \(p^a\parallel b\) with \(a'=v_p(c(t)-j)<a\).
At any prime over \(p\) in a common normal extension, normalize the valuation to give \(p\) value one, as in the [finite place convention](../audits/literature/BGH21/Yin_U001.md#normalization).
Each of the \(b\) factors in the norm has value \(a'\), since its difference from \(c(t)-j\) is divisible by \(b\).
The norm has value \(ba'<ba\), proving the converse.
This uses no restriction on ramification.

By the divisibility test the indicator for each class \(c(t)=j\bmod b\) has bounded Fourier norm.
Consequently the representative \(c_0\) in \(\{0,\ldots,b-1\}\) has bounded norm too.
Then
\[
                           q=(q_0+c_0)/b
\]
has bounded Fourier norm and \(q-r=(c_0-c)/b\) is integer valued.
This proves (2).

The proof at relative degree \(b\) uses the \(2b\)-th moment only for the norms \(A_j\).
It gives no such reduction in general from a logarithmic mean over fields of unrestricted relative degree.
The existence of a sufficiently small lift of the power traces on a shrinking sequence remains unresolved.

## Assessment history

### Decision rational-offsets

| Field | Value |
| --- | --- |
| date | 2026-12-30T11:55 |
| status | proved |
| reason | I adopt (1)–(8) and the application after R2872. I checked the cancellation of the unknown fixed component, the choice of constants before enlarging the conductor and the return to the original period after ordering the classes. The test with the relative norm detects the exact residue even at ramified primes. A logarithmic mean in place of the required moment has no justification in this proof. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C939 v2](#statement) | Descent to rational representatives on the original period at bounded Fourier moment and bounded relative degree, preserving each rational value modulo the integers. |
| argument | [Differences](#mean) | Uniform norm of the conjugate differences from the mean square. |
| argument | [Unknown component](#induction) | Cyclotomic integer lengths and the coordinate fixing rationals. |
| argument | [Class lists](#detector) | A determinant reserving the identity class and the norm required by the rounding theorem. |
| argument | [Coefficient recovery](#recover) | Separating the unknown term and lowering the number of terms in the complement. |
| argument | [Divisibility indicators](#divisibility) | Integer divisibility for a bounded signed sum, including primes dividing the conductor. |
| argument | [Relative trace and norm](#relative) | Removal of the relative degree factor in every residue class. |
| dependency | [C939 v1](Yin_C_G0939_v1.md#statement) | Periodic character representation, Fourier conventions and period extension. |
| dependency | [C345 v981](Yin_C_G0345_v981.md#mean) | Uniform length from the mean square of the Fourier norm. |
| dependency | [C345 v981](Yin_C_G0345_v981.md#matching) | Coefficient inversion on all unit residue classes. |
| dependency | [C939 v1](Yin_C_G0939_v1.md#detector) | Prime power calculation for the determinant. |
| dependency | [C939 v1](Yin_C_G0939_v1.md#rounding) | Recognition of a finite set using a fixed tolerance. |
| dependency | [C939 v1](Yin_C_G0939_v1.md#fibres) | Reduction of the fibers and lifting the progressions. |
| dependency | [C939 v1](Yin_C_G0939_v1.md#averages) | Off-diagonal powers. |
| dependency | [C939 v1](Yin_C_G0939_v1.md#coefficients) | Norm convergence of the inverse matrix series. |
| dependency | [San20](../audits/literature/San20/Yin_U001.md#finite-abelian-fourier-algebra-norm) | Fourier normalization. |
| dependency | [San20](../audits/literature/San20/Yin_U001.md#san20-u001) | Sanders's integer theorem. |
| dependency | [Lox72](../audits/literature/Lox72/Yin_U001.md#mean-square) | Loxton's uniform bound. |
| dependency | [Bel17](../audits/literature/Bel17/Yin_U001.md#bel17-u001) | Cyclotomic integer rings. |
| dependency | [Mil22](../audits/literature/Mil22/Yin_U001.md#cyclotomic-degree) | Degree and unit automorphisms. |
| dependency | [Mil22](../audits/literature/Mil22/readme.md#finite-splitting-field) | Finite field extension conventions. |
| dependency | [BGH21](../audits/literature/BGH21/Yin_U001.md#normalization) | Finite prime orders. |
| dependency | [C992 v10](Yin_C_G0992_v10.md#statement) | Power trace lifts at all embeddings. |
| review | [R2872](../audits/reviews/Yin_R_G2872_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |

## Current assessment

[Selected decision](#decision-rational-offsets)
