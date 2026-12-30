---
author: Yin
---

# Multiplicities at products of reduced roots and inertia in a bordered tensor square

<a id="origin"></a>
## The support question after common division

I developed this argument on 30 December 2026 UTC as a strategy delegate and then as a proof developer for Sheng Yin under the [individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) of the [common Lehmer contract](../tasks/Yin_T_G0002_v1.md#contract).
The question comes from the [three directions in a pencil](../strategies/Yin_S_G0068.md#surviving-factors).
[C994 v2](Yin_C_G0994_v2.md#statement) cancels mixed pair products in a determinant, and [C994 v3](Yin_C_G0994_v3.md#statement) forces classes of surviving roots when a residue has large multiplicative order.
The coordinating researcher proposed keeping the diagonal relations and multiplying by \(1-XY\) to include the inverse pairs before reducing at two.
I ask what the resulting multiplicities can force when the residue orders are small.
A valuation at the odd-order lift can distinguish roots which the reduced polynomial alone leaves indistinguishable.

<a id="statement"></a>
## The local conditions and a test for radicals of products

Use the [total logarithmic Mahler measure](../audits/literature/Den09/Yin_U001.md#mahler-measure) of Den09, arXiv v1, §1, pp. 1–2, with natural logarithms and multiplicities,
\[
 m\left(b\prod_i(Z-z_i)\right)=\log|b|+\sum_i\log\max(1,|z_i|),\qquad b\ne0.
\]
Write \(\mathcal O_K\) for the ring of integers of a number field \(K\).
Take the [matrix inputs of C994 v2](Yin_C_G0994_v2.md#statement).
Thus \(P\in\mathbb Z[Z]\) is monic, irreducible and reciprocal of even degree \(d\), with \(P(0)=1\) and \(\mu=m(P)>0\).
Write
\[
 P(Z)=\prod_{a\in R}(1-aZ)=1+pZ^q+\cdots+Z^d
\]
where \(R\) is the set of roots, \(q\) is the first positive occupied exponent and \(p\ne0\).
Assume \(2q<d\), that every positive power of each root has degree \(d\), and that \(ab\ne1\) determines the unordered pair \(\{a,b\}\) in \(R\), allowing repetitions.
Choose a root of unity \(s\), put \(K=\mathbb Q(s)\) and \(c=p+s\), and assume \(a^q\ne-c\) for all \(a\in R\).
These conditions apply eventually on any [shrinking sequence of strict records](Yin_C_G0994_v2.md#records).

Use the series and common denominator
\[
\begin{aligned}
 \sum_{j\ge0}f_jZ^j&=(1+cZ^q)/P(Z),&
 S&=\sum_{j\ge0}f_j^2Z^j,& T&=\sum_{j\ge0}f_j f_{j+q}Z^j,\\
 F_2&=\prod_{a\in R}(1-a^2Z),&
 Q&=\prod_{\substack{\{a,b\}\subset R,\ a\ne b\\ ab\ne1}}(1-abZ),&
 H&=(1-Z)F_2Q .
\end{aligned}
\]
The product defining \(Q\) takes each unordered pair once.
Let \(J=\gcd_{K[Z]}(HS,HT)\) with \(J(0)=1\), and put \(V=HS/J,\ U=HT/J=sW\).
These are the reduced entries of C994 v2, with \(V(0)=W(0)=1\) and \(U(0)=s\).

**Integral relations.**
In the quotient of \(\mathcal O_K[X^{\pm1},Y^{\pm1}]\) by \((P(X),P(Y))\) one has
\[
 (1-XY)\bigl(2U((XY)^{-1})-(X^q+Y^q)V((XY)^{-1})\bigr)=0.       \tag{1}
\]
In the quotient of \(\mathcal O_K[X^{\pm1}]\) by \(P(X)\) one also has
\[
                         U(X^{-2})=X^q V(X^{-2}).                  \tag{2}
\]

**Multiplicity at each product.**
Fix a prime over two in a finite Galois extension of \(\mathbb Q\) containing the coefficients and roots under consideration.
Write bars for reduction into \(\mathbf k=\overline{\mathbb F}_2\).
Let \(m_\alpha\) denote the multiplicity of \(\alpha\) in \(\bar P\), and write \(r_\rho=\operatorname{ord}_{Z=\rho}\bar V\) for \(\rho\in\mathbf k^\times\).
For a pair of roots \(\alpha,\beta\) of \(\bar P\), allowing equality, put
\[
 \rho=(\alpha\beta)^{-1},\quad
 \delta=[\alpha\beta=1],\quad \epsilon=[\alpha^q=\beta^q],\quad
 h=2^{v_2(q)},\quad u=x+y+xy.
\]
Square brackets around a condition denote its indicator.
The reduction of (1) is equivalent to the following conditions for all the pairs,
\[
 \boxed{\quad u^{r_\rho+\delta}(x+y)^{h\epsilon}=0
      \quad\text{in }\mathbf k[x,y]/(x^{m_\alpha},y^{m_\beta}).\quad}     \tag{3}
\]
For \(\epsilon=0\) this condition is
\[
 r_\rho\ge 1-\delta+
 \max\{i+j:0\le i<m_\alpha,\ 0\le j<m_\beta,\quad
                    i,j\text{ have no common nonzero binary digit}\}. \tag{4}
\]
For each \(\rho\) take the maximum of the least nonnegative exponents \(r_\rho\) allowed by (3) over all pairs giving that \(\rho\), with empty maximum zero.
This gives the exact lower requirement from (1) modulo two.
The separate relation (2) also survives reduction.

**Available multiplicities.**
For every \(\rho\in\mathbf k^\times\) put
\[
 b_\rho=\tfrac12\left(
  \sum_{\alpha\beta=\rho^{-1}}m_\alpha m_\beta
  -\sum_{\alpha^2=\rho^{-1}}m_\alpha-d[\rho=1]\right),
\]
where the first sum uses ordered pairs of roots of \(\bar P\).
Then
\[
 \begin{aligned}
 \bar J\bar V&=(1-Z)\bar Q(1+\bar c^{\,2}Z^q),\\
 r_\rho+\operatorname{ord}_{Z=\rho}\bar J
   &=[\rho=1]+b_\rho+h[1+\bar c^{\,2}\rho^q=0].
 \end{aligned}                                                       \tag{5}
\]
In particular \(\sum_\rho r_\rho=\deg\bar V\le\deg V\le d^2/2\).

**Inertia and classes modulo roots of unity.**
For this part assume in addition that inertia at the chosen prime fixes the coefficients of \(V\).
This holds for all the phases left by the [leading coefficient test of C994 v2](Yin_C_G0994_v2.md#phases).
Two nonzero algebraic numbers are equivalent if their quotient is a root of unity.
Use the [set of radicals in C994 v3](Yin_C_G0994_v3.md#statement)
\[
 \mathcal D=\{z\ne0:z^j=\xi\prod_{a\in R}a^{i_a}
       \text{ for some }j\ge1,\ i_a\in\mathbb Z,\ \xi\in\mu_\infty\},
\]
where \(j\) is an integer and \(\mu_\infty\) denotes the roots of unity.
Write \(I\) for inertia and \(I_P\) for its permutation image on \(R\).
For a positive integer \(l\) let \(l_{\rm odd}=l/2^{v_2(l)}\).

Take a root \(\rho\) of \(\bar V\) of multiplicity \(r>0\), and include the roots of unity of order \(\operatorname{ord}(\rho)\) in the chosen Galois field.
Let \(\eta\) be the unique root of unity of odd order reducing to \(\rho\).
Use the valuation \(v(2)=1\) and suppose
\[
                         k=v(V(\eta))<\infty .
\]
Then \(k\) is a positive integer.
The roots of \(V\) reducing to \(\rho\), counted with multiplicity, consist of at most \(k\) inertia orbits counted with repetitions.
For each orbit of size \(l\), the number of classes it represents is divisible by \(l_{\rm odd}\).
If the orbit lies in \(\mathcal D\), then \(l_{\rm odd}\mid |I_P|\).
In particular, if all these roots lie in \(\mathcal D\), then \(r\) is a sum of at most \(k\) positive integers whose odd parts divide \(|I_P|\).
If all are roots of unity, \(r\) is a sum of at most \(k\) powers of two, so its binary expansion has at most \(k\) ones.

For \(k=1\) all \(r\) roots are simple and form one orbit.
They represent at least \(r_{\rm odd}\) classes, all nontorsion when \(r_{\rm odd}>1\), and
\[
 \boxed{\quad r_{\rm odd}\nmid |I_P|
    \ \Longrightarrow\ \text{at least }r_{\rm odd}
             \text{ classes outside }\mathcal D.\quad}               \tag{6}
\]
An odd prime dividing \(r\) and exceeding \(\max_\alpha m_\alpha\) suffices for (6).
The test concerns a single residue and has no lower threshold for its multiplicative order.

The [sextic below](#sextic) has a triple root at each of two residues in \(\bar P\).
It gives ten roots of \(V\) outside \(\mathcal D\), although a [product of cyclotomic polynomials](#substitute) reproduces the entire reduction of \(V\), its first four coefficients and its coprimality with \(W\).

<a id="poles"></a>
## Passing from the poles to integral quotients

The roots of \(P\) are units, are closed under inversion and contain no roots of unity.
Indeed a torsion root would force every conjugate to be torsion and give \(\mu=0\).
The products \(F_2,Q,H\) are integral over \(\mathbb Z\) coefficientwise and invariant under rational conjugation, so they belong to \(\mathbb Z[Z]\).
By the product assumption, \(H\) has one factor for each distinct product, including one for the inverse pairs.
There are \(d(d-2)/2\) mixed products other than one, giving \(\deg H=1+d^2/2\).

Use the [partial fractions of C994 v2](Yin_C_G0994_v2.md#matrix),
\[
 w_a=\frac{1+ca^{-q}}{\prod_{b\in R,\ b\ne a}(1-b/a)},\qquad
 S=\sum_{a,b\in R}\frac{w_aw_b}{1-abZ},\qquad
 T=\sum_{a,b\in R}\frac{a^q w_aw_b}{1-abZ}.
\]
Each \(w_a\ne0\) by hypothesis.
Thus \(HS,HT\) are polynomials of degree at most \(d^2/2\), with coefficients in \(\mathcal O_K\) by their series at zero.
Their constant coefficients are \(1,s\), since \(f_0=1,\ f_q=c-p=s\).
The determinant in C994 v2 is \(D=(1-Z)^d F_2Q^2\), and removing its common factor \(D/H\) from \(DS,DT\) leaves \(HS,HT\).
The normalized gcd of \(DS,DT\) is therefore \((D/H)J\), yielding the stated \(V,U\).
Every constant-one factor over \(K\) of \(HS\) or \(HT/s\) has algebraic integer coefficients because the inverse roots satisfy the monic reversed polynomial and the factor is a product of the corresponding constant-one linear factors.
This proves integrality of \(J,V,W,U\) and gives the degree bound on \(V\).

For \(\lambda=ab\ne1\) set \(H_\lambda=H/(1-\lambda Z)\).
The value \(H_\lambda(\lambda^{-1})\) is nonzero.
The [two types of poles](Yin_C_G0994_v2.md#poles) give
\[
 (HS,HT)(\lambda^{-1})=H_\lambda(\lambda^{-1})
 \begin{cases}
  w_aw_b(2,a^q+b^q),&a\ne b,\\
  w_a^2(1,a^q),&a=b .
 \end{cases}
\]
The first component is nonzero in characteristic zero, so \(J(\lambda^{-1})\ne0\).
Cancelling this common scalar in the linear relations between the components gives
\[
 2U((ab)^{-1})=(a^q+b^q)V((ab)^{-1}),\qquad
 U(a^{-2})=a^q V(a^{-2})
\]
with the first equality for every \(ab\ne1\) and the second for every \(a\in R\).
Multiplication by \(1-XY\) handles all pairs with \(ab=1\).

Since \(P(0)=1\), the class of \(X\) has inverse \(-(P(X)-1)/X\) modulo \(P(X)\), and likewise for \(Y\).
Successive monic divisions give a representative of degree below \(d\) in each variable over \(\mathcal O_K\).
For (1) this representative vanishes on \(R\times R\).
Fixing \(Y=b\) first gives the zero polynomial in \(X\) by the \(d\) distinct roots.
Each coefficient of \(X^j\), as a polynomial of degree below \(d\) in \(Y\), thus vanishes on \(R\) and is zero.
The one-variable argument proves (2).
Both identities now reduce coefficientwise even where the values of the gcd or either entry vanish after reduction.

<a id="local"></a>
## The order contributed by a pair

Factoring \(\bar P\) over \(\mathbf k\) splits the two-variable quotient into the product of the rings in (3).
In one variable the map to the product of the quotients by the distinct linear factors raised to their multiplicities is injective, since divisibility by each of these coprime powers implies divisibility by their product.
Both sides have dimension \(d\) over \(\mathbf k\), so the map is an isomorphism.
Applying it to each variable in turn gives the asserted decomposition.
On the \((\alpha,\beta)\) component put \(X=\alpha(1+x)\) and \(Y=\beta(1+y)\).
These changes are invertible since \(\alpha\beta\ne0\).
An element of this component is a unit exactly when its constant term is nonzero, by nilpotence of \((x,y)\).

We have \(XY=\alpha\beta(1+u)\) and \((XY)^{-1}-\rho=-\rho u/(1+u)\).
It follows that \(\bar V((XY)^{-1})\) is a unit times \(u^{r_\rho}\), and \(1-XY\) is a unit times \(u^\delta\).
When \(\alpha^q\ne\beta^q\), \(X^q+Y^q\) is a unit.
In the equality case write \(q=hq_0\) with \(q_0\) odd.
Then
\[
 X^q+Y^q=\alpha^q\big((1+x)^{q_0}+(1+y)^{q_0}\big)^h.
\]
The expression in parentheses factors as \(x+y\) times a polynomial of constant term \(q_0=1\) in \(\mathbf k\), by the difference of powers formula.
Since the term \(2U\) vanishes, these unit factorizations give (3) in both directions.

For \(\epsilon=0\) the substitution fixing \(x\) and sending \(y\) to \((1+x)y\) is an automorphism carrying \(x+y\) to \(u\).
If \(N=\sum_{j\in E}2^j\) is the binary expansion, then
\[
                 (x+y)^N=\prod_{j\in E}(x^{2^j}+y^{2^j}).
\]
The surviving monomials arise by assigning each digit to one variable, with no repetitions and with each exponent below the corresponding truncation.
The largest \(N\) giving a nonzero power is therefore the maximum in (4).
All smaller powers are nonzero since vanishing persists when the exponent increases.
For \(\epsilon=1\) one can use (3) directly, retaining both \(u\) and \(x+y\).
For each pair the admissible exponents form an upper interval, so intersecting the requirements at a given residue takes their maximum.

<a id="budget"></a>
## The numerator before the last common division

Coefficientwise squaring on \(\mathbf k[[Z]]\) means applying the field automorphism \(a\mapsto a^2\) to coefficients with \(Z\) fixed.
It preserves products and the reciprocal of a series of constant term one.
Applying it to \(\sum_j\bar f_j Z^j\) yields
\[
                       \bar S=\frac{1+\bar c^{\,2}Z^q}{\bar P(Z)} .
\]
The coefficients of \(\bar P\) lie in \(\mathbb F_2\), so the same operation on \(\prod_{a\in R}(1-\bar a Z)\) gives \(\bar F_2=\bar P\).
Multiplying by \(\bar H\) proves the first equality in (5).

The ordered list of pairs giving \(\alpha\beta=\rho^{-1}\) after reduction has length \(\sum m_\alpha m_\beta\), with the sum restricted as in \(b_\rho\).
The characteristic-zero diagonal accounts for \(\sum_{\alpha^2=\rho^{-1}}m_\alpha\) of these entries.
The characteristic-zero inverse pairs account for \(d[\rho=1]\) further entries and are disjoint from the diagonal since \(a^2\ne1\).
Every remaining unordered pair occurs twice.
Thus \(b_\rho=\operatorname{ord}_\rho\bar Q\).
When \(1+\bar c^{\,2}\rho^q=0\), the factor \(1+\bar c^{\,2}Z^q\) has order \(h\) there by the oddness of \(q_0\) and \(\rho\ne0\).
This gives the second equality in (5), also when \(\bar c=0\).
The total count follows from \(\bar V(0)=1\) and the degree bound above.

<a id="inertia"></a>
## Valuations of the products over inertia orbits

Work in a finite Galois extension \(L/\mathbb Q\) containing \(K\), the roots of \(P,V\) and all the roots of unity of order \(n=\operatorname{ord}(\rho)\).
For splitting fields and rational orbits I use [Mil22, Kea Books edition, pp. 31, 37, 42 and 44–46](../audits/literature/Mil22/readme.md#finite-splitting-field), at the recorded statement level, without a new inspection of their proofs.
The integer \(n\) is odd since every nonzero element of \(\mathbf k\) belongs to a finite multiplicative group of odd order.
The factorization of \(Z^n-1\) reduces to \(n\) distinct factors by separability, so exactly one of its roots reduces to \(\rho\).
Reduction preserves the order of every root of unity of odd order by the same argument.
This proves the asserted uniqueness of \(\eta\) and shows that inertia fixes every odd order root of unity in \(L\).
In particular it fixes \(K\) when the order of \(s\) is odd or twice an odd number, since the sign is rational.
The cases \(c=0\) with \(s=-p=\pm1\), \(|p|=1\) with \(s/p\) a primitive third root, and \(|p|=2\) with \(s=-\operatorname{sgn}p\) all satisfy this condition.
The coefficient hypothesis in the inertia argument allows any \(V\) fixed by \(I\) with integral coefficients and constant term one.

Here are the local facts needed for the valuation.
I use the [The26b source passages recorded in C179](Yin_C_G0179_v1.md#local-degree-source-interface) from the Stacks Project, *More on Algebra*, version `ed88ff78`, pp. 333–336, Tags 0BRL, 09E8, 09EA–09EE, together with the [The26b-U001 inspection of Tags 09EC, 09ED and 09E8](../audits/literature/The26b/Yin_U001.md#the26b-u001).
Write \(e,f\) for the ramification index and residue degree in a given extension at the chosen prime.
The inputs are multiplicativity of ramification indices, the decomposition group order \(ef\), the inertia definition and surjectivity on the residue Galois group.
The inspection of Tag 09EE for the order calculation covers the opening of its proof.
For a finite Galois extension of number fields the residue fields are finite, so the residue Galois group has order \(f\) by [Mil22, pp. 65–66](../audits/literature/Mil22/readme.md#finite-fields).
Thus the inertia kernel has order \(e\), as in [C933 v48](Yin_C_G0933_v48.md#ramification).
Apply this first to \(L/\mathbb Q\) and then to \(L/L^I\) at the same prime.
In the second extension every automorphism belongs to \(I\), preserves this prime and acts trivially on the residue field.
Both relative ramification indices therefore equal \(|I|\).
By multiplicativity the chosen prime of \(L^I\) over two has index one.
Consequently \(v\) takes integer values on \((L^I)^\times\).
This uses the recorded standard local facts at their stated inspection depth.

Write \(V(Z)=\prod_z(1-Z/z)\) with repetitions.
Every \(z^{-1}\) is integral by reversal.
A factor contributes a root at \(\rho\) upon reduction precisely when \(z\) is a local unit reducing to \(\rho\).
All other factors evaluate to units at \(\eta\), including those with \(z^{-1}\) reducing to zero.
Thus the indicated roots above \(\rho\) have total multiplicity \(r\).
Since \(I\) fixes \(V\) and acts trivially on residues, the distinct such roots split into \(I\)-orbits \(O_i\) of sizes \(l_i\) with respective common multiplicities \(a_i\).
For \(V(\eta)\ne0\) put
\[
 b_i=v\left(\prod_{z\in O_i}(1-\eta/z)\right),\qquad
                   r=\sum_i a_i l_i,\qquad k=\sum_i a_i b_i .        \tag{7}
\]
Every displayed product is fixed by \(I\) and all its factors have positive valuation.
Hence each \(b_i\) is a positive integer.
This proves the bound \(\sum_i a_i\le k\), including the simplicity and transitivity assertion for \(k=1\).
If \(V(\eta)=0\), this finite bound is unavailable.

<a id="classes"></a>
## How many roots can represent the same class?

Fix one orbit \(O_i\) and a class within it.
All classes meeting the orbit occur there with the same size, by transitivity and invariance of the equivalence relation.
If \(z,z'\) in the orbit are equivalent, their ratio is a root of unity reducing to one.
Its odd order part must be trivial, so its order is a power of two.
Choose a representative \(z_0\) of the class in the orbit and take \(2^a\) to be the largest order of the ratios \(z/z_0\) in this class.
The case \(a=0\) gives a singleton.
Otherwise take a ratio \(\xi\) of order \(2^a\).
Each member has the form \(z_0\xi^j\), with a unique exponent modulo \(2^a\).
The subgroup of \(I\) preserving the class acts transitively on its members in \(O_i\).
It acts on the exponent set by restrictions of maps
\[
                j\longmapsto b+uj\pmod{2^a},\qquad u\text{ odd},
\]
because the images of \(z_0,\xi\) are \(z_0\xi^b,\xi^u\).
These maps give a homomorphism to a group of order \(2^a 2^{a-1}\), by the composition rule.
The orbit size of the exponent zero is therefore a power of two.
It follows that the number of classes in \(O_i\) is \(l_i\) divided by a power of two.

If \(z\in O_i\) lies in \(\mathcal D\), the entire orbit lies there.
For \(\sigma\) in the kernel of \(I\to I_P\), applying \(\sigma\) to the defining power relation shows that \((\sigma z/z)^j\) is a root of unity.
Indeed the monomial in the original roots is fixed and its torsion multiplier belongs to \(L\) by that relation.
Thus \(\sigma z/z\) is a root of unity.
The transitive action on the classes in this orbit factors through \(I_P\), so their number divides \(|I_P|\).
This proves the divisibility assertion for \((l_i)_{\rm odd}\).
A torsion orbit has only one class and therefore has size a power of two.
Equation (7) now gives both sum restrictions for finite \(k\).
Carrying equal binary digits can only decrease the number of summands in a sum of powers of two.
For \(k=1\) the unique orbit gives (6).
Finally \(I_P\) embeds in the product of the permutation groups on the \(m_\alpha\) roots reducing to each \(\alpha\), since inertia fixes their residues.
This proves the stated sufficient condition on an odd prime dividing \(r\).
Classes from different inertia orbits can coincide, so (7) alone gives no additive count of distinct classes across orbits.

<a id="sextic"></a>
## A sextic with repeated reduction

Take
\[
 P=1-Z-Z^3-Z^5+Z^6,\qquad q=1,\quad p=-1,\quad s=1,\quad c=0 .
\]
For \(t=Z+Z^{-1}\) one has \(Z^{-3}P=g_0(t)=t^3-t^2-3t+1\).
The only possible rational roots of \(g_0\) are \(\pm1\), and neither is a root.
The values at \(-2,-1,0,1,2,3\) are \(-5,2,1,-2,-1,10\), respectively.
Hence there are two trace roots in \((-2,2)\) and one above two.
For the last root \(t_0\), the discriminant \(t_0^2-4\) has negative image under either other real embedding of \(\mathbb Q(t_0)\), so adjoining a root of \(Z^2-t_0Z+1\) gives degree six over \(\mathbb Q\).
Thus \(P\) is irreducible and has one positive real reciprocal pair off the unit circle and two conjugate pairs on it.
In particular \(\mu>0\).

Choose one representative from each inverse pair.
In any product of integer powers of the representatives equal to a root of unity, send a chosen representative to the real root above one by rational conjugation.
The other two go to the unit circle, so taking absolute values makes the chosen exponent zero.
Doing this for each representative proves independence modulo torsion.
Each root consequently has six distinct images under every positive power, and any nonzero sum of two signed basis vectors determines the two summands with repetitions.
This verifies the power and product conditions, and \(a^q\ne-c\) follows from \(a\ne0\).

<a id="arithmetic"></a>
## Clearing the nineteen poles

The following lists give coefficients in increasing order of the exponent.
The identity \(F_2(Z^2)=P(Z)P(-Z)\) gives \(F_2\).
For two distinct trace roots \(v,w\) of \(g_0\), the four products of the associated two inverse pairs give the polynomial
\[
             1-vw(Z+Z^3)+(v^2+w^2-2)Z^2+Z^4 .
\]
Indeed the two inverse-pair traces of those products have sum \(vw\) and product \(v^2+w^2-4\), by multiplication.
If \(t\) is the third trace root then \(vw=t^2-t-3\) and \(v^2+w^2=7-t^2\) by the coefficients of \(g_0\).
To multiply the three quartics, let \(B\) be multiplication by \(t\) modulo \(g_0\) in the basis \(1,t,t^2\).
Its three eigenvalues are the trace roots, giving the certificate
\[
 B=\begin{pmatrix}0&0&-1\\1&0&3\\0&1&1\end{pmatrix},\qquad
 Q=\det\big((1+Z^4)I_3-(B^2-B-3I_3)(Z+Z^3)+(5I_3-B^2)Z^2\big).
\]
Expanding and multiplying \(H=(1-Z)F_2Q\) gives
\[
\begin{aligned}
 F_2&:\ (1,-1,-2,-1,-2,-1,1),\\
 Q&:\ (1,3,7,12,19,21,22,21,19,12,7,3,1),\\
 H&:\ (1,1,0,-4,-10,-24,-29,-25,-20,-10,10,20,25,29,24,10,4,0,-1,-1).
\end{aligned}
\]
Set \(f_0=1,\ f_j=0\) for \(j<0\) in this forward recurrence only.
For \(j\ge1\) use \(f_j=f_{j-1}+f_{j-3}+f_{j-5}-f_{j-6}\) from \(P\sum_{j\ge0}f_jZ^j=1\).
The list through \(j=19\) is
\[
 (1,1,1,2,3,5,7,10,16,24,36,54,81,123,185,278,419,631,951,1432).
\]
With \(H_i=[Z^i]H\), the sums \(\sum_{i=0}^j H_i(f_{j-i}^2,f_{j-i}f_{j-i+1})\) for \(0\le j\le18\) give
\[
\begin{aligned}
 HS&:\ (1,2,2,1,-1,-4,-5,-5,-4,-1,1,2,2,1,0,0,0,0,0),\\
 HT&:\ (1,2,3,4,7,8,8,8,7,4,3,2,1,0,0,0,0,0,0).
\end{aligned}
\]
The bound \(\deg H-1=18\) makes these complete identities.

Write \(\Phi_j\) for the [cyclotomic polynomial of order \(j\)](../audits/literature/Bel17/Yin_U001.md#bel17-u001), using Bel17, pp. 3 and 6–7, for its roots and the divisor factorization.
Multiplying out, or using \(Z^{i+1}+Z^{-i-1}=t(Z^i+Z^{-i})-(Z^{i-1}+Z^{1-i})\), gives
\[
\begin{aligned}
 HS&=\Phi_2\Phi_4 R_0,\qquad
 R_0=1+Z-Z^3-Z^4-2Z^5-Z^6-Z^7+Z^9+Z^{10}=Z^5g(t),\\
 g(t)&=t^5+t^4-5t^3-5t^2+4t+2,\\
 HT&=Z^6w(t),\qquad
 w(t)=t^6+2t^5-3t^4-6t^3+4t^2+6t-2 .
\end{aligned}                                                         \tag{8}
\]

<a id="quintic"></a>
## Irreducibility and coprimality certificates

Modulo seven and \(g\), reduce powers by \(t^5=-t^4+5t^3+5t^2-4t-2\).
The coefficient lists for \(t^7,t^{14},t^{28}\) are respectively
\[
              (2,6,4,0,1),\qquad (1,4,2,5,6),\qquad (4,3,2,4,5).
\]
The last two follow by squaring in succession.
Raising the first to the seventh power gives
\[
                t^{49}=2+6t^7+4t^{14}+t^{28}=1+6t+6t^2+3t^3 .
\]
For \(A_3=t^3+2t^2+4t+5,\ A_2=t^2+2t+2\), the Euclidean algorithm in \(\mathbb F_7[t]\) gives
\[
 \begin{aligned}
 t^{49}-t&\equiv3A_3\pmod g,& g&\equiv A_2\pmod{A_3},\\
 A_3&\equiv2(t+6)\pmod{A_2},& A_2&\equiv5\pmod{t+6}.
 \end{aligned}
\]
Every irreducible factor of degree one or two would divide \(t^{49}-t\), since a root generates a field of size seven or forty-nine and every nonzero element has order dividing forty-eight.
A reducible quintic has a factor of degree at most two, so \(g\) is irreducible modulo seven.
It is monic integral, hence irreducible over \(\mathbb Q\) by [Con26d, Theorem 2.1, pp. 2–3](../audits/literature/Con26d/Yin_U001.md#con26d-u001) on monic rational factors.

The traces at the roots of \(\Phi_2,\Phi_4\) are \(-2,0\), and \(w(-2)=2,\ w(0)=-2\).
Also
\[
                  w-(t+1)g=t^4+4t^3+5t^2-4 .
\]
Irreducibility gives \(\gcd(g,w)=1\), so (8) gives \(J=1,\ V=HS,\ W=HT\).

<a id="radicals"></a>
## The ten roots outside the radical span

Since \(g(2)=-2\), the intermediate value theorem and irreducibility give a conjugate above two for each root of \(g\).
The trace of a root of unity has all its conjugates in \([-2,2]\).
Thus every root \(z\) of \(R_0\) is nontorsion.
There are ten distinct roots since the five trace roots are distinct and \(g(2)=g(-2)=-2\).
The field \(\mathbb Q(z)\) contains the quintic field generated by \(z+z^{-1}\), and \(z\) satisfies a quadratic over it.
Hence \([\mathbb Q(z):\mathbb Q]\) is five or ten.

Suppose \(z\in\mathcal D\).
In a common finite Galois extension of \(\mathbb Q\), mapping a conjugate to its class modulo torsion shows that the orbit size of the class divides \([\mathbb Q(z):\mathbb Q]\), by equal fiber sizes.
The power relation and independence proved [above](#sextic) give its class a unique nonzero rational coordinate vector on the three representatives.
Indeed clearing any two denominators gives an integer relation modulo torsion for their difference, and equal vectors give equivalent numbers since a power of their ratio is torsion.
Conjugation acts on these vectors through signed permutations, a group of order \(2^3\cdot 3!=48\).
The orbit size therefore divides both \(48\) and five or ten, giving at most two.

Complex conjugation fixes the real pair pointwise and inverts the other two pairs.
Conjugating this action by elements transitive on the three pair labels yields all three double sign changes.
A vector with at least two nonzero coordinates has four distinct images under these changes and the identity.
A vector with one nonzero coordinate has images on all three labels by transitivity.
Both possibilities contradict the orbit bound, proving \(z\notin\mathcal D\).

<a id="substitute"></a>
## Which multiplicities can torsion supply?

For the sextic, direct reduction gives
\[
             \bar P=\bar\Phi_3^3,\qquad
             \bar V=(1+Z)^7\bar\Phi_3^3 .
\]
Let \(\omega\) be either primitive third root in \(\mathbf k\).
The inverse pairs of residues give \(\rho=1\) and have \(\delta=1,\epsilon=0\).
The equal pairs give \(\rho=\omega\) for \(\alpha=\beta=\omega\), with \(\delta=0,\epsilon=1\) and \(h=1\).
In \(\mathbf k[x,y]/(x^3,y^3)\) we have
\[
 u^3=x^2y+xy^2\ne0,\quad u^4=0,\quad
 u^2(x+y)=x^2y+xy^2,\quad u^3(x+y)=0 .
\]
Thus (3) forces exactly the lower requirement three at each of the three residues.
In (5) one has \(b_1=(18-6)/2=6\) and \(b_\omega=(9-3)/2=3\).
The factors \(\Phi_2\Phi_4=(1+Z)(1+Z^2)\) in \(V\) supply all three compulsory copies at one.
For the odd-order lift \(\zeta\) of \(\omega\), division by \(Z^2+Z+1\) gives \(V(\zeta)=2(1+\zeta)\), of valuation one since \(1+\omega\ne0\).
The three roots above \(\omega\) therefore represent three nontorsion classes.
The same substitution gives \(P(\zeta)=2\).
Applying (7) to the polynomial \(P\) itself gives a single inertia orbit of length three above \(\omega\), since \(P\) is integral with constant term one and fixed by inertia.
Consequently \(3\mid |I_P|\), so (6) does not exclude \(\mathcal D\) at either primitive third root.
At one, \(V(1)=-8\) gives \(k=3\) and \(r=7=1+2+4\).
The exclusion of \(\mathcal D\) for all ten roots of \(R_0\) uses the [rational orbit argument](#radicals).

Consider the replacement
\[
 \widetilde V=\Phi_2\Phi_4\Phi_8\Phi_3\Phi_{12},\qquad
            \widetilde V-V=2Z^4(1+Z)^3(1+Z^2).                       \tag{9}
\]
The identity follows from (8) using \(\Phi_8=1+Z^4,\ \Phi_3=1+Z+Z^2,\ \Phi_{12}=1-Z^2+Z^4\).
The degree remains thirteen and the coefficients through degree three agree.
The reductions of \(\Phi_2,\Phi_4,\Phi_8\) contribute \(1+2+4=7\) copies at one, and those of \(\Phi_3,\Phi_{12}\) contribute \(1+2=3\) copies at each primitive third root.
For the extra factors \(\Phi_8,\Phi_3,\Phi_{12}\) the traces satisfy \(t^2=2,\ t=-1,\ t^2=3\), respectively.
We have \(w(-1)=-2\) and
\[
             w\equiv 2+2t\pmod{t^2-2},\qquad
             w\equiv 10+6t\pmod{t^2-3}.
\]
The products of the two values in each quadratic case are \(-4\) and \(-8\), respectively.
Together with the checks at \(-2,0\) these give \(\gcd(\widetilde V,W)=1\).
Keeping \(U=W\) and \(J=1\), (9) preserves the reductions of (1), (2) and (5), even though \(\widetilde V(\zeta)=0\).
It changes every characteristic-zero diagonal equality in (2), since \(a^{-2}\) is nonzero and nontorsion and hence the right side of (9) is nonzero there.
Thus the reduced identities and these initial coefficients and coprimality allow a wholly torsion substitute.

<a id="collapse"></a>
## Collisions for a cyclotomic input

For an odd prime \(\ell\ge5\) and \(q\) a power of two, take the auxiliary input
\[
 P=\Phi_{2\ell}(Z^q)=\frac{1+Z^{\ell q}}{1+Z^q},\qquad p=-1,\quad s=1.
\]
It has \(\bar P=\bar\Phi_\ell^q\) and measure zero.
The series \(1/P=(1+Z^q)\sum_{j\ge0}(-1)^j Z^{j\ell q}\) gives
\[
                  S=\frac{1+Z^q}{1-Z^{\ell q}},\qquad
                  T=\frac{1}{1-Z^{\ell q}}.
\]
The nonzero coefficients of \(1/P\) occur at \(j\ell q\) and \(j\ell q+q\), with equal signs for each \(j\).
The gap to the next pair is \((\ell-1)q>q\), giving the stated numerator of \(T\).
The common determinant denominator clears both series by the [matrix identities](Yin_C_G0994_v2.md#matrix), which use the recurrence and \(2q<d\) at this step.
Common division therefore gives \(V=1+Z^q,\ W=1\).
For \(a\in R\), (2) would imply \(a^q+a^{-q}=1\), forcing order six for \(a^q\), whose order is \(2\ell\).
Indeed the product \(a^2\) also comes from \(a\theta,a/\theta\) for a suitable nontrivial \(\ell\)-th root \(\theta\).
Choose \(\theta\) avoiding the at most two values for which \(a^q\theta^{\pm q}=-1\), since raising to \(q\) permutes the \(\ell\)-th roots.
Both new powers are then primitive of order \(2\ell\).
This illustrates the use of the product hypothesis before reduction.

<a id="limits"></a>
## What a shrinking sequence would still have to supply

The sextic has fixed positive measure.
For shrinking records the first unsupported implication is the existence of a residue with a multiplicity and a valuation that exclude support in \(\mathcal D\).
The sextic shows that even the actual matrix relations under the general hypotheses above can leave every forced residue outside the simultaneous conditions of (6).
A direct test is to compute the common division in \(HS,HT\) and check \(V(\eta)\) modulo four at the odd-order lifts of the forced residues for the phases above.
In the inertia-fixed field the valuation is one exactly when the value is divisible by two and nonzero modulo four locally.
The [large-order test of C994 v3](Yin_C_G0994_v3.md#limits) remains available on its own inputs.
Even exclusion of \(\mathcal D\) leaves open the [simultaneous upper estimate](Yin_C_G0994_v2.md#limits) for \(V,W\) and \((V^2-s^2 Z^q W^2)/F_2\) at the same embeddings.

## Assessment history

### Decision inertia-test

| Field | Value |
| --- | --- |
| date | 2026-12-30T15:25 |
| status | proved |
| reason | I adopt the quotient, multiplicity and inertia criteria and the finite examples after R2907. I checked the separate conditions on diagonal and inverse pairs, the largest required multiplicity when several pairs reduce to one point, and the valuation budget for the inertia orbits. The sextic and its cyclotomic replacement agree in the reduction test and differ on the actual orbit. The example has fixed positive measure and the proposed exclusion on all shrinking records remains open. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C994 v4](#statement) | An integral identity for two variables, its behavior under repeated reduction at two, and a test of possible root classes by inertia and the valuation of the actual polynomial. |
| argument | [Integral quotient](#poles) | Including the diagonal and cancelling the inverse positions. |
| argument | [Local multiplicity](#local) | Truncated polynomial algebra at each pair. |
| argument | [Reduced numerator](#budget) | An upper constraint before common division. |
| argument | [Valuation](#inertia) | Integral contributions of inertia orbits. |
| argument | [Classes up to torsion](#classes) | Restriction to powers of two in one class. |
| argument | [Example](#sextic) | Real trace roots and separation of products. |
| argument | [Finite identities](#arithmetic) | Computation from the recurrence and the cleared poles. |
| argument | [Polynomial certificates](#quintic) | Irreducibility and coprimality. |
| argument | [Radical classes](#radicals) | Exclusion by the orbit size and inversions. |
| argument | [Another polynomial](#substitute) | Torsion factors with the same reduction. |
| argument | [Cyclotomic case](#collapse) | Effect of coincidences over the original field. |
| argument | [Scope](#limits) | Valuation check still needed on shrinking inputs. |
| dependency | [C994 v2](Yin_C_G0994_v2.md#statement) | Tensor construction and phases. |
| dependency | [C994 v3](Yin_C_G0994_v3.md#statement) | Classes and the large order test. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#mahler-measure) | Total logarithmic measure. |
| dependency | [C994 v2](Yin_C_G0994_v2.md#records) | Root hypotheses for the matrix. |
| dependency | [C994 v2](Yin_C_G0994_v2.md#phases) | Classification of the possible phases. |
| dependency | [C994 v2](Yin_C_G0994_v2.md#matrix) | Integral companion calculation. |
| dependency | [C994 v2](Yin_C_G0994_v2.md#poles) | Values at product and square poles. |
| dependency | [Mil22](../audits/literature/Mil22/readme.md#finite-splitting-field) | Finite automorphisms. |
| dependency | [C179 v1](Yin_C_G0179_v1.md#local-degree-source-interface) | Local degree passages. |
| dependency | [The26b](../audits/literature/The26b/Yin_U001.md#the26b-u001) | Inertia and local ramification. |
| dependency | [Mil22](../audits/literature/Mil22/readme.md#finite-fields) | Residue fields and automorphisms. |
| dependency | [C933 v48](Yin_C_G0933_v48.md#ramification) | Order of inertia. |
| dependency | [Bel17](../audits/literature/Bel17/Yin_U001.md#bel17-u001) | Cyclotomic polynomials and their orders. |
| dependency | [Con26d](../audits/literature/Con26d/Yin_U001.md#con26d-u001) | Monic rational factors of an integer polynomial. |
| support | [C994 v3](Yin_C_G0994_v3.md#limits) | Restrictions on the use of large order. |
| support | [C994 v2](Yin_C_G0994_v2.md#limits) | The three remaining measures. |
| review | [R2907](../audits/reviews/Yin_R_G2907_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |

## Current assessment

[Selected decision](#decision-inertia-test)
