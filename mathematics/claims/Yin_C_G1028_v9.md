---
author: Yin
---

# Absolute heights of geometric factors and their repetitions under a monomial substitution

<a id="origin"></a>
## Which extra poles can appear when the exponents change?

On 1 January 2027 UTC I developed this proof as a delegate for Sheng Yin in [S94](../strategies/Yin_S_G0094.md#degree) under the [individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) of the [common Lehmer problem](../tasks/Yin_T_G0002_v1.md#contract).
The [minimum orders of rational rows](Yin_C_G0904_v309.md#minima) detect poles common to the embeddings.
A factor over the coefficient field can disappear by cancellation in the original substitution and reappear as a pole in a different substitution.
I adapt the [cyclic height comparison](Yin_C_G0147_v305.md#statement) and [projection of excess multiplicities](Yin_C_G0147_v306.md#statement) to measure such cancellations over the algebraic closure.
The key is to take the product of the distinct factors before substitution and count all the repetitions that substitution creates.
The [directional estimate of C955 v1](Yin_C_G0955_v1.md#statement) then restricts the possible factors even when the coefficient field varies.

<a id="heights"></a>
## Heights and factors over the algebraic closure

For a finite rank free abelian group \(L\) write \(\chi^b\) for the monomial of exponent \(b\in L\).
Use Laurent polynomials in \(\overline{\mathbb Q}[L]\), with factorization up to nonzero scalars and monomials.
For \(f\ne0\) let \(\operatorname{rad}f\) be the product of its distinct geometric irreducible factors, each taken once, with empty product one.
An integral homomorphism acts on exponents, combining coefficients at equal images.

Use natural logarithms, probability Haar measure and \(m(f)=\int\log|f|\) in any lattice basis as in [Den09, arXiv 0905.0604v1, §1, pp. 1–2](../audits/literature/Den09/Yin_U001.md#mahler-measure).
The [one-variable formula](../audits/literature/Den09/Yin_U001.md#root-formula-scope)
\[
                 m\left(c\prod_i(t-\beta_i)\right)
                   =\log|c|+\sum_i\log^+|\beta_i|
\]
follows from [Hay59, TIFR electronic edition, Part I, §1.2, pp. 3–4, (1.2)](../audits/literature/Hay59/Yin_U001.md#hay59-u001), removing zeros at zero and allowing boundary zeros.
Here \(\log^+ u=\log\max(1,u)\) for \(u\ge0\), and \(\log^- u=\log^+(1/u)\) for \(u>0\).

Take a number field \(K\) of definition and average over all \([K:\mathbb Q]\) complex embeddings, counting both members of a complex pair.
For \(\ell\) the sum of absolute coefficients put
\[
 \begin{aligned}
 \nu(f)&=-[K:\mathbb Q]^{-1}\sum_{\mathfrak p}
       \min_{b:\,f_b\ne0}\operatorname{ord}_{\mathfrak p}(f_b)
                            \log\mathrm N\mathfrak p,\\
 \mathcal H(f)&=\mathbb E_\sigma m(f^\sigma)+\nu(f),&
 \lambda(f)&=\mathbb E_\sigma\log\ell(f^\sigma)+\nu(f).
 \end{aligned}
\]
The finite term and the absolute polynomial height follow [C955 v1](Yin_C_G0955_v1.md#height) with integer ideal valuations and absolute ideal norms as in [BGH21, arXiv 2108.09857v5, §2, p. 4](../audits/literature/BGH21/Yin_U001.md#normalization).
We use only the place conventions there.
By [C904 v275, (16) and the local degree count](Yin_C_G0904_v275.md#layers), passing to an extension repeats each archimedean embedding with the extension degree and gives the same factor on the unnormalized finite sum.
Indeed each minimum valuation is multiplied by the relative ramification index and each log norm by the relative residue degree before summing over the primes above a given prime.
The product formula gives scalar invariance.
We may therefore take one field containing the coefficients of all geometric factors used in a finite argument, including factors of the images.
All sums over factors below run over individual geometric factors over that field, even when several belong to one Galois orbit.
Each factor is followed through every embedding of that field with its own multiplicity.

The finite term is additive on products by normalizing the two local coefficient maxima to one and multiplying the nonzero reductions.
Thus \(\mathcal H\) is additive and \(\lambda\) is subadditive on products.
We have \(0\le\mathcal H(f)\le\lambda(f)\).
For the lower bound, successive applications of the circle formula give a lower bound at infinity by the log modulus of the same lexicographically extreme coefficient at every embedding.
The positive parts are bounded on the torus, and induction using the leading coefficient gives integrability of the negative parts.
In one variable \(\mathcal H(f)\) is the sum of the absolute logarithmic heights of the nonzero roots with multiplicity, by factoring over a common field and applying the formula to each linear factor.
A root of unity contributes zero.

<a id="statement"></a>
## Uniform control in the quotient determined by short relations

Let \(n\ge1\), let \(w\) be an integral map from \(\mathbb Z^n\) to a free abelian group of finite rank, and let \(F_0\) have support of Euclidean diameter at most \(W\ge1\) in \(\mathbb Z^n\).
Suppose its image \(F_w\) is nonzero and \(\lambda(F_w)\le J\), where \(J\ge0\).
For \(0<\eta\le1/2\) set
\[
 L_0=\log(2nW(1+J)/\eta),\qquad
 B=C_0 n^6 W(1+J)L_0^4/\eta,\qquad R_*=2\sqrt n B.                  \tag{1}
\]
Take \(C_0\) sufficiently large and absolute, also large enough for [C147 v308, (1)](Yin_C_G0147_v308.md#statement).
Use its [projected minimum construction](Yin_C_G0147_v308.md#greedy) on
\[
           \mathcal B_w=\{b\in\ker w:\|b\|_2\le R_*\}.
\]
It gives a saturated \(\Lambda\subseteq\ker w\) of rank \(l\) and covolume \(D\le B^l\), taking \(D=1\) in rank zero.
Write \(\Gamma=\mathbb Z^n/\Lambda\), \(F\) for the projection of \(F_0\) to \(\Gamma\), and \(S=\operatorname{rad}F\).
Subscripts denote images by the induced maps on \(\Gamma\).

For every map \(w'\) with the same data \(\mathcal B_{w'}=\mathcal B_w\), including \(w\) itself, all divisors \(A\) of \(F\) have nonzero images and
\[
 \boxed{\quad
   |\mathcal H(A)-\mathcal H(A_{w'})|\le\eta,\qquad
   0\le\mathcal H\left(S_{w'}/\operatorname{rad}(F_{w'})\right)\le\eta .
       \quad}                                                         \tag{A}
\]
Here the radical in the denominator is taken after substitution, and the ratio is a Laurent polynomial up to a unit.
The same quotient works simultaneously for the integral lists of C147 v308 when \(W,J\) bound the respective support diameters and logarithmic image lengths there.
All constants are independent of the coefficient field, the target rank and the number of factors.

Here is the implication for poles when \(w\) has target \(\mathbb Z\).
Take \(F_0=U_0 V_0 W_0\), and denote the three projections to \(\Gamma\) by \(U,V,W_1\).
Let \(Q\mid W_1\), and put \(D_0=V/\gcd(U,V)\), with the gcd over \(\overline{\mathbb Q}\).
For example, \(Q\) can be a rational factor detected by the orders of rational rows.
Assume every nonzero nontorsion pole of \(U_w/V_w\) is a zero of \(Q_w\).
Set \(Z=\sqrt n W D\) and assume
\[
                   2\eta<\frac{\log 2}{192\log(2+Z)} .               \tag{2}
\]
Under this size condition every geometric irreducible factor \(A\) of \(D_0\) with \(A\nmid Q\) satisfies
\[
        \mathcal H(A)\le2\eta,\qquad
        A=\chi^\gamma-c\quad\text{up to a unit},                     \tag{3}
\]
where \(\gamma\) is primitive in \(\Gamma\) and \(c\in\overline{\mathbb Q}^{\times}\).
If the pole orders are at most the corresponding orders in \(Q_w\), (3) holds for every geometric irreducible factor of \(D_0/\gcd(D_0,Q)\).

For \(s=|\operatorname{supp} V|\) there are at most \(s-1\) directions \(\{\gamma,-\gamma\}\) in (3).
In each direction there are at most \(Z\) binomial factors of \(V\), counted with multiplicity.
For any \(w'\) as in (A) with target \(\mathbb Z\), each of these directions satisfies
\[
          1\le |w'(\gamma)|\le\operatorname{span} V_{w'},              \tag{4}
\]
where the span is the largest exponent minus the smallest.
The constants \(c\) in (3) may have infinite multiplicative order.

<a id="injections"></a>
## Injective changes of exponents

We use the argument of [C147 v307](Yin_C_G0147_v307.md#injective) over the algebraic closure.
By integer row and column operations an injective map is a composition of basis changes, adjoining unused variables and replacing a variable \(X\) by \(t^b\) for positive integers \(b\).
For the diagonal reduction, use Euclidean division to obtain a nonzero pivot dividing every entry in its row and column.
Clear the other entries in its row and column and continue on the smaller matrix.
Heights are unchanged since the coefficient lists are preserved and the induced map on compact tori sends Haar probability to Haar probability, as is seen on characters.

Widths in any direction add under multiplication since the two extreme forms multiply without vanishing.
This proves preservation of irreducibility on adjoining unused variables.
In a power substitution, shift each geometric irreducible of positive \(X\)-width to a polynomial in \(X\) with nonzero constant term.
It is primitive over the Laurent ring of the other variables, since nonunit content would give a proper factor.
We use multiplicativity of content as in [Hun74, Lemma III.6.11, pp. 162–163](../audits/literature/Hun74/readme.md#primitive-products), whose statement and proof are covered there.
Over the fraction field, distinct such irreducibles have disjoint simple nonzero roots in an algebraic closure.
Their preimages under \(t\mapsto t^b\) remain disjoint and simple in characteristic zero.
The coefficient contents remain units, so no factor in the other variables appears in these images.
Factors in the other variables remain unchanged.
Thus even for a nonsaturated image lattice, geometric squarefreeness and coprimality are preserved and the radical commutes with the injection up to a unit.

<a id="cyclic"></a>
## One substitution with free variables

Let \(f(X,Y,\boldsymbol z)\) be a nonzero Laurent polynomial with algebraic coefficients, where the tuple of free variables \(\boldsymbol z\) can be empty.
Use
\[
 f^*(t,\boldsymbol z)=f(t^g,t^a,\boldsymbol z),\qquad
 \gcd(g,a)=1,\qquad g>M=\operatorname{wd}_Y f,
\]
where \(\operatorname{wd}\) denotes width.
Write \(N=\operatorname{wd}_X f\), \(D_*=\operatorname{wd}_{(g,a,0)} f\), and \(B'=2+g+|a|+M+N\).
We prove, for every geometric divisor \(A\mid f\) including products with multiplicities,
\[
 \boxed{\quad
   |\mathcal H(A)-\mathcal H(A^*)|
           \ll \frac M g\big(\lambda(f)+\log B'\big).
       \quad}                                                         \tag{B}
\]
We also prove
\[
 \boxed{\quad
 g\,\mathcal H\left((\operatorname{rad} f)^*/\operatorname{rad}(f^*)\right)
           \le 2M\big(\lambda(f)+\log(1+D_*)\big).
       \quad}                                                         \tag{5}
\]
Equal weights \(gi+aj\) force two \(Y\)-exponents to agree if their difference has modulus below \(g\).
Then the \(X\)-exponents agree as well.
Hence every divisor keeps its coefficient list, since its \(Y\)-width is at most \(M\).
In particular its finite contribution is unchanged.
For \(M=0\) the assertions follow from the injection on the remaining variables after a monomial shift.
Assume \(M>0\) and shift \(f\) and each factor to have minimum exponents zero separately in \(X,Y\).

<a id="branches"></a>
## Averaging the logarithms over the embeddings

We follow [C147 v305, the fiber calculation](Yin_C_G0147_v305.md#averages) with a finite correction for the leading coefficient.
Take a geometric irreducible \(Q_1\) of multiplicity \(e\) in \(f\), of \(Y\)-degree \(q>0\) and leading coefficient \(A_1(X,\boldsymbol z)\).
Factors of zero \(Y\)-width preserve height by injection.
Write
\[
       h=\mathcal H(Q_1),\qquad h_*=\mathcal H(Q_1^*),\qquad
       h_0=\mathbb E_\sigma m(A_1^\sigma)+\nu(Q_1).
\]
Since \(\nu(A_1)\le\nu(Q_1)\), we have \(h_0\ge\mathcal H(A_1)\ge0\).

At each embedding suppress \(\sigma\) in the branch notation.
Primitivity, irreducibility over the fraction field in \(X,\boldsymbol z\) and separability give nonzero end coefficients and discriminant in \(Y\).
For almost all \(\boldsymbol z\) on the torus these remain nonzero as polynomials in \(X\), and \(Q_1^*(t,\boldsymbol z)\) is nonzero as a Laurent polynomial in \(t\).
Each exclusion uses the zero set of one nonzero coefficient polynomial.
Away from finitely many \(X=\exp(i\theta)\) the \(q\) roots \(y\) are nonzero and simple and vary analytically on open arcs.
Set
\[
            T=y^g X^{-a},\qquad W'=T-1,\qquad u=\log|W'|.
\]
We omit also the finitely many \(X\) under zeros of \(Q_1^*(t,\boldsymbol z)\), so \(W'\ne0\).

Let \(\langle\cdot\rangle\) integrate the sum over the \(q\) roots against probability Haar measure in \(X,\boldsymbol z\) and then average over all embeddings.
The circle formula in \(Y\) and the [grid identity of C147 v302](Yin_C_G0147_v302.md#fiber) give
\[
 \langle\log^+|y|\rangle=h-h_0,\qquad
 \langle u\rangle=g(h_*-h_0),\qquad
 \langle|u|\rangle\le2q\log2+2gh.                                    \tag{6}
\]
Indeed at \(t^g=X\) the \(t^a\) run over the roots of \(Y^g=X^a\).
The sum of the logarithms of \(|Q_1^*|\) on this grid equals \(g\log|A_1|+\sum_y u\).
Its integral is \(g\) times the integral of the logarithm on the \(t\)-circle.
The first two differences in (6) use the same finite term in both entries.
The positive part of \(u\) is at most \(\log2+g\log^+|y|\).
This bound and integrability of the signed sum give integrability of the negative parts.
Twice the positive sum minus the signed sum gives the last bound using \(h_0,h_*\ge0\).
Also
\[
 -q\log2\le g(h-h_*)=
 \left\langle\log\frac{\max(1,|T|)}{|W'|}\right\rangle
                \le q\log2+\langle\log^-|W'|\rangle .                \tag{7}
\]

We recall why the [variation estimate of C147 v305](Yin_C_G0147_v305.md#variation) is uniform here.
With a dot denoting differentiation in \(\theta\), it yields
\[
             \langle\log^+|\dot W'/W'|\rangle
                         \ll q(\log B'+h).                            \tag{8}
\]
For fixed admissible \(\boldsymbol z\) and embedding form
\[
 L(X,U)=\operatorname{Res}_Y
       (Q_1(X,Y,\boldsymbol z),X^{a_-}Y^g-X^{a_+}(1+U)),
 \qquad a_\pm=\max(\pm a,0).
\]
We use the [resultant convention in the inspection of JT26, arXiv 2610.33631v1, §2](../audits/literature/JT26/Yin_U001.md#polynomial-conventions).
The leading coefficient of the first polynomial is raised to the degree of the second and multiplied by the product of values of the second over the roots of the first.
This formula makes the normalization in that source explicit.
It also follows for a monic first polynomial by taking the determinant of multiplication modulo it at simple roots, and then by scaling and polynomial identity.
The degrees of \(L\) in \(X,U\) are at most \(d_1=gN+q|a|\) and exactly \(q\), respectively.
Its generic roots in \(U\) are the values of \(W'\), and its constant coefficient in \(U\) is nonzero.

On the levels \(|W'|=r>0\) and \(\arg W'=\phi\) modulo \(2\pi\), respectively, \(U=W'\) is also a root of
\[
       X^{d_1}U^q\overline L(X^{-1},r^2/U),\qquad
       X^{d_1}\overline L(X^{-1},e^{-2i\phi}U),
\]
where the bar conjugates coefficients.
Each resultant with \(L\) in \(U\) has \(X\)-degree at most \(2qd_1\).
For nonvanishing outside finitely many levels, fix \(X_0\ne0\) where \(L(X_0,U)\) and \(\overline L(X_0^{-1},U)\) have degree \(q\) and nonzero constant terms.
A common root would force \(r^2\) or \(e^{-2i\phi}\) into a finite set of products or quotients of roots.
Thus each nonexceptional level has at most \(2q^2d_1\) pairs \((X,y)\).
Using continuous arguments \(v\) on the arcs and the [monotone intervals of C147 v302](Yin_C_G0147_v302.md#logder), integrate these counts with weight \(1/(1+u^2)\) for real levels of \(u\) and over a period for \(v\).
Splitting at critical points and ignoring constant pieces gives the integral of \(|\dot u|/(1+u^2)+|\dot v|\) by change of variable.
Its bound \(O(q^2d_1)\) holds before averaging in \(\boldsymbol z,\sigma\).
Since
\[
  1+|\dot W'/W'|\le
  (1+|\dot u|/(1+u^2)+|\dot v|)(1+|u|)^2,
\]
concavity for the probability average \(\langle\cdot\rangle/q\) and (6) give (8).

<a id="resultant"></a>
## The finite terms of the differentiated resultant

Let \(\Delta=gX\partial_X+aY\partial_Y\), \(G=\Delta^e f\), \(r=\deg_Y G\), and \(\mathcal R=\operatorname{Res}_Y(Q_1,G)\), with the free variables still indeterminate.
The [product rule of C147 v302](Yin_C_G0147_v302.md#direction) gives
\[
              G\equiv e!(\Delta Q_1)^e(f/Q_1^e)\pmod{Q_1}.
\]
Divisibility of \(\Delta Q_1\) by \(Q_1\) would make it a scalar multiple over the fraction field of the free variables by total degree in \(X,Y\).
This would force a common weight, impossible for \(q>0\).
Thus \(G,\mathcal R\ne0\) and \(r\le M\).

We adapt the [resultant bound of C147 v305](Yin_C_G0147_v305.md#resultant) before integrating out any free variable.
The resultant is homogeneous of degrees \(r,q\) in the two coefficient lists.
At finite places the integer multipliers of \(\Delta^e\) do not increase the coefficient maximum.
It follows that
\[
                    \nu(\mathcal R)\le r\nu(Q_1)+q\nu(f).
\]
At each archimedean embedding use \(G_\sigma'=G^\sigma/\ell(f^\sigma)\) in the branch integrals.
The resultant identity before specialization and \(\mathcal H(\mathcal R)\ge0\) now give
\[
 \begin{aligned}
 \langle\log|G_\sigma'(X,y,\boldsymbol z)|\rangle
   &=\mathbb E_\sigma\big(m(\mathcal R^\sigma)-r m(A_1^\sigma)
                                      -q\log\ell(f^\sigma)\big)\\
   &\ge -r h_0-q\lambda(f).
 \end{aligned}
\]
The archimedean coefficient sum of \(G_\sigma'\) is at most \((B')^{2e}\).
The positive part therefore has integral at most \(2eq\log B'+M(h-h_0)\).
Subtracting the signed sum gives
\[
       \langle\log^-|G_\sigma'(X,y,\boldsymbol z)|\rangle
              \le q\lambda(f)+2eq\log B'+Mh .                         \tag{9}
\]
This also proves absolute integrability, since the signed sum equals a difference of integrable logarithms almost everywhere.

Put \(f_\sigma'=f^\sigma/\ell(f^\sigma)\).
Implicit differentiation on the branches gives \(\Delta Q_1/\partial_Y Q_1=ig\dot y+ay=iy\dot T/T\) at the given embedding.
The product rule, with the same factorial for the two derivatives of order \(e\), gives
\[
             G_\sigma'(X,y,\boldsymbol z)
                   =(iy\dot T/T)^e \partial_Y^e f_\sigma'(X,y,\boldsymbol z).
\]
For \(|W'|\le1/2\) we have \(|T|\ge1/2\) and \(\max(1,|y|)^M\le3/2\).
Use \(|y^e\partial_Y^e f_\sigma'|\le M^e\max(1,|y|)^M\) and \(\dot T=W'(\dot W'/W')\) to obtain
\[
       e\log^-|W'|\le e\log(4M)+\log^-|G_\sigma'|+e\log^+|\dot W'/W'|.
\]
For \(|W'|>1/2\) the first term suffices.
Equations (7)–(9) and \(eq\le M\) yield
\[
              eg(h-h_*)\le C\big(q\lambda(f)+eq\log B'+Mh\big)
\]
for an absolute \(C\).
Multiply this upper estimate by \(e_A/e\), where \(e_A\) is the multiplicity of \(Q_1\) in \(A\), and sum over all geometric irreducibles of positive \(Y\)-degree in \(f\).
We have \(\sum e_A q\le M\) and \(\sum(e_A/e)h\le\mathcal H(f)\le\lambda(f)\).
Summing the lower bound in (7) with weights \(e_A\) gives the other side of (B).

<a id="minor"></a>
## A minor that retains the full excess at every root

For (5) let \(E=K(\boldsymbol z)\), \(k_1=\overline E\) and \(\mathscr R=K[\boldsymbol z^{\pm1}]\), using \(K\) large enough for all the geometric factors of \(f,f^*\).
Use the differentiation and full division in [C147 v306](Yin_C_G0147_v306.md#geometric) with one derivative.
Write \(f=c\prod_i Q_i^{e_i}\) after the coordinate shifts, collecting the factors involving only \(\boldsymbol z\) in \(c\).
The \(Q_i\) are primitive over \(\mathscr R\) and distinct irreducibles in \(E[X,Y]\).
They stay squarefree and pairwise coprime in \(k_1[X,Y]\).
Indeed for components of positive \(Y\)-degree use separability and the identities for coprimality over \(E(X)\), which persist over \(k_1(X)\).
Interchanging \(X,Y\) covers all remaining nonconstant components.

Each \(Q_i^*\) has positive \(t\)-width and is primitive over \(\mathscr R\) after removing its initial \(t\)-power.
Both assertions follow from noncollision of the weights of the distinct pairs \((i',j')\) in \(X,Y\), so even the list of coefficients in \(\mathscr R\) is preserved.
Consequently the factors in \(\boldsymbol z\) alone occur once on both sides of the radical comparison and disappear from
\[
                 H=(\operatorname{rad}f)^*/\operatorname{rad}(f^*).
\]
Choose \(H\) primitive over \(\mathscr R\), polynomial in \(t\) with nonzero constant term.
At \(\beta\in k_1^\times\) put \(h_i(\beta)=\operatorname{ord}_\beta Q_i^*\).
The multiplicity in \(H\) is
\[
             u_\beta=\max\left(0,\sum_i h_i(\beta)-1\right).
\]
Indeed the distinct primitive factors of positive \(t\)-width in \(f^*\) are coprime and separable over \(E\).
If \(H\) is constant up to a unit, (5) follows immediately.

Let \(w_0\) be the least weight of \(f\) and set \(G_1=(\Delta-w_0)f\).
As above, \(Q_i\nmid\Delta Q_i\), now including factors in \(X\) alone by positive \(X\)-width.
Thus a gcd of \(f,G_1\) is
\[
                B_1=c\prod_i Q_i^{e_i-1},\qquad h_1=\deg_Y B_1.
\]
Write \(f_1=f/B_1,\ G_2=G_1/B_1\).
They are coprime over \(k_1[X,Y]\) by the same fraction field argument in both variables.
At a root with \(u_\beta>0\) the orders of \(f^*,G_1^*\) are at least \(\sum_i e_i h_i(\beta)-1\), since the specialized operator is \(t\,d/dt-w_0\).
Subtracting \(\sum_i(e_i-1)h_i(\beta)\) leaves at least \(u_\beta\) for both quotients.

Over \(k_1[X]\) take the matrix \(C\) of
\[
 (L_1,L_2)\longmapsto L_1 f_1+L_2G_2,\qquad
 \deg_Y L_i<M,\qquad \deg_Y(\text{output})<q_1=2M-h_1.
\]
It has full row rank over \(k_1(X)\), since the kernel consists of multiples of \((G_2,-f_1)\) of multiplier degree below \(h_1\) by coprimality and \(\deg_Y f_1=M-h_1\).
The original matrix with \(f,G_1\) and target degree below \(2M\) is multiplication by \(B_1\) after \(C\).
This multiplication is injective and each original minor of order \(q_1\) is a product of two minors of that order by the intermediate dimension.

Substitution induces a map from the cokernel of \(C\) to \(k_1[t]/(H)\), with \(X=t^g\) and \(Y=t^a\), since \(t\) is a unit there.
It is onto by the [interpolation argument of C147 v306](Yin_C_G0147_v306.md#minor).
In detail, modulo \(X-x\) for \(x=\beta^g\) in this quotient, only the distinct evaluations at roots over \(x\) remain, since \(t^g-x\) has simple roots.
Their \(\beta^a\) are distinct and common zeros of \(f_1(x,Y),G_2(x,Y)\).
At least one polynomial is nonzero, since the common factor \(X-x\) has been excluded by full division.
There are therefore at most \(M-h_1\) evaluations and powers of \(Y\) of degree below \(q_1\) span them.
A nonzero remaining quotient would have nonzero reduction at an eigenvalue of \(X\), since it is finite dimensional over \(k_1\) and \(X-x\) would then fail to be surjective.
Every such eigenvalue is among the \(\beta^g\) just treated.

Euclidean row and column operations over \(k_1[X]\) diagonalize \(C\) with \(q_1\) nonzero entries.
The characteristic polynomial of \(X\) on the cokernel is the monic associate of their product by the power bases of the cyclic summands.
It divides all maximal minors, first on the diagonal and then by multilinearity on undoing the operations.
The characteristic polynomial on the quotient divides it and equals
\[
                         \prod_\beta (X-\beta^g)^{u_\beta}
\]
over the finitely many positive \(u_\beta\), by triangularity on powers of \(t-\beta\) in each local summand.
This retains every copy at coincident powered roots and proves divisibility for the original minors as well.

<a id="norm"></a>
## Absolute height of the norm in the minor

As in [C147 v306, the norm calculation](Yin_C_G0147_v306.md#norm), set
\[
       N_g(H)(X,\boldsymbol z)=\prod_{\tau^g=X} H(\tau,\boldsymbol z).
\]
It is the determinant of multiplication by \(H\) modulo \(t^g-X\) in the power basis, as seen by evaluation at the generic distinct roots.
It lies in \(\mathscr R[X]\) and is associate over \(k_1[X]\) to the displayed characteristic polynomial by factorization of \(H\).
Modulo each prime element of \(\mathscr R\), the nonzero reduction of \(H\) still gives a nonzero determinant.
Indeed over the residue fraction field \(\kappa\), the algebra \(\kappa(X)[t]/(t^g-X)\) embeds in \(\kappa(t)\) by the distinct exponent classes modulo \(g\).
Multiplication by that reduction is injective.
Hence \(N_g(H)\) is primitive over \(\mathscr R\).
Division in \(E[X]\) and multiplicativity of content give divisibility in \(\mathscr R[X]\) of any nonzero original minor \(A_0\) of order \(q_1\).

After substituting \(X=t^g\) the norm equals \(\prod_{\zeta^g=1}H(\zeta t,\boldsymbol z)\).
Each rotation preserves the integral at every embedding and all finite coefficient maxima since \(\zeta\) is a unit.
Thus \(\mathcal H(N_g(H))=g\mathcal H(H)\).
At each embedding the sum of coefficient lengths down any column of the minor is at most \((1+D_*)\ell(f^\sigma)\), since the integer multipliers defining \(G_1\) are the weights shifted into \([0,D_*]\).
The determinant length is at most the product of those column sums by expansion.
At finite primes all multipliers are integers and the corresponding maximum is bounded by the \(q_1\)-th power of that of \(f\).
Consequently
\[
 g\mathcal H(H)\le\mathcal H(A_0)\le\lambda(A_0)
       \le q_1\big(\lambda(f)+\log(1+D_*)\big),
\]
which proves (5).

<a id="flag"></a>
## Passing from the common quotient to any of the prescribed maps

We give the parameter bounds for [the flag of C147 v308](Yin_C_G0147_v308.md#relative).
Let \(\pi\) be orthogonal projection away from the real span of \(\Lambda\) and put \(K_0=\ker w'\).
The construction from the short relations gives
\[
           \|\pi b\|_2>B\qquad (b\in K_0\setminus\Lambda).
\]
In fact the successive shortest projected vectors added to the basis have lengths at most \(B\).
Reverse rounding along the orthogonalized basis reduces the component in the current span to length at most \(\sqrt n B/2\), so every candidate of projected length at most \(B\) has a representative in the tested ball.
At each addition a shortest projected vector generates the projected lattice on its line, preserving saturation.
The lengths multiply to \(D\le B^l\).
In particular all collisions on the input support have already occurred on passage to \(\Gamma\), even if some coefficients then vanish.
Every subsequent image of the full product has the same coefficient list and \(\lambda\le J\).

Starting at \(K_0\), descend through saturated lattices \(I\) containing \(\Lambda\).
If \(\operatorname{rank} I=l+h\) with \(h>0\), the lattice \(\pi I\) in its span has covolume \(D_I/D\) by extending a basis of \(\Lambda\) in \(I\) and orthogonalizing, where \(D_I\) denotes the covolume of \(I\).
Put \(T=(D_I/D)^{1/h}\).
A shortest nonzero vector \(v\) of its dual in that span satisfies
\[
              T\ge B/\sqrt h,\qquad \|v\|_2\le\sqrt h/T.
\]
These are the first minimum bounds for the lattice and its dual from [Hen02, arXiv math/0204158v1, Theorem 1.3, p. 2](../audits/literature/Hen02/Yin_U001.md#minima), used at the inspected statement and Euclidean specialization scope, with the original proof outside that inspection.
Take \(I'=I\cap v^\perp\), of rank one less.
It contains \(\Lambda\) and is saturated, so this procedure ends at \(\Lambda\).

For the forward step from \(\mathbb Z^n/I'\) to \(\mathbb Z^n/I\) use the [integer vectors](Yin_C_G0147_v307.md#lattice) and [two injections](Yin_C_G0147_v307.md#step) with lattice \(I\).
Here \(v\) lies in the span of \(I\) and is integral on \(I\).
The Gram matrix gives an integer \(1\le g\le D_I^2\) with \(gv\) integral.
Extending the integral functional on the saturated lattice \(I\) gives an integral vector \(b\) agreeing with \(v\) on \(I\).
Reducing \(b-v\) in the basis of the real orthogonal complement supplied by complementary minors gives \(\|b\|_2\le\|v\|_2+n^{3/2}D_I\).
Indeed the basis vectors are integral with coordinates bounded by \(D_I\), and the coefficients after reduction are in \([0,1)\).
Use \(b,gv\) and these complement vectors as exponent functionals in \(X,Y,\boldsymbol z\).
The common kernel is \(I'\), since the complement coordinates first restrict to \(I\) by saturation.
After \(X=t^g,\ Y=t^{-1}\), the first functional is \(gb-gv\) and the complement coordinates are unchanged, giving kernel \(I\).

For \(\xi=T\sqrt h/B\ge1\) we have \(D_I=DT^h\le B^l(B\xi)^h\).
The widths of the lifted full product satisfy
\[
 \frac M g\le W\|v\|_2\le\frac{nW}{B\xi},\qquad
 N\le W\|b\|_2,\qquad D_*\le gN+M .
\]
Thus \(g>M\) and \(\log B'+\log(1+D_*)\ll n\log(2nWB)(1+\log\xi)\).
Since \((1+\log\xi)/\xi\le1\), adding the bound in (B) to the bound in (5) divided by \(g\) gives at most
\[
        C\frac{n^2 W(1+J)\log(2nWB)}B\le\frac{\eta}{3n}.
\]
Here \(C\) is absolute and (1) gives \(\log(2nWB)\ll(1+\log C_0)L_0\), so one absolute choice of \(C_0\) suffices.

<a id="sum"></a>
## Counting repetitions through all the projections

Each step acts between the indicated quotient rings through the two injections.
By [preservation under injections](#injections), (B) compares any transported divisor and (5) compares the image of the current radical with the radical of the next product.
The final map from \(\mathbb Z^n/K_0\) into the target is injective.
There are at most \(n\) cyclic steps.
Summation for \(A\) gives the first assertion of (A), even with bound \(\eta/3\).
For a current full product \(f_i\) let \(S_i=\operatorname{rad}f_i\).
At its next image every factor of \(f_{i+1}\) comes from an image of a factor of \(f_i\), so \(S_{i+1}\) divides the image of \(S_i\).
The change from \(\mathcal H(S_i)\) to \(\mathcal H(S_{i+1})\) is bounded in absolute value by the sum of (B) on \(S_i\mid f_i\) and (5) divided by \(g\).
The total is at most \(\eta/3\).
Applying the first bound also to the transported initial \(S\) gives
\[
  0\le \mathcal H(S_{w'})-\mathcal H(\operatorname{rad}(F_{w'}))
        \le 2\eta/3.
\]
This proves (A) without any coefficient estimate on an intermediate radical.

<a id="poles"></a>
## A geometric factor whose zeros disappear

Take a geometric irreducible \(A\mid D_0\) with \(A\nmid Q\) under the support hypothesis.
Under the pole order hypothesis take any geometric irreducible \(A\) with \(\operatorname{ord}_A D_0>\operatorname{ord}_A Q\).
Let \(\beta\) be any nonzero nontorsion root of \(A_w\) of multiplicity \(j\).
Suppose no other geometric factor of \(F\) has image vanishing at \(\beta\).
The pole order of \(U_w/V_w\) there is then
\[
           j(\operatorname{ord}_A V-\operatorname{ord}_A U)
                     =j\operatorname{ord}_A D_0>0 .
\]
The order of \(Q_w\) there is \(j\operatorname{ord}_A Q\) since \(Q\mid W_1\).
In the first case this is zero, contradicting coverage.
In the second case it is smaller than the pole order, also impossible.
Thus \(S_w\) vanishes to order at least \(j+1\) at \(\beta\).
Subtracting one for the radical leaves at least \(j\).
The one-variable height formula and (A) give
\[
 \mathcal H(A_w)\le\mathcal H(S_w/\operatorname{rad}(F_w))\le\eta,
                   \qquad \mathcal H(A)\le2\eta .                     \tag{10}
\]

<a id="directions"></a>
## The number of directions and the width in each

As in [C147 v308](Yin_C_G0147_v308.md#directions), integral functionals on \(\Gamma\) spanning its real dual can be represented by vectors of length at most \(\sqrt n D\).
For \(l=0\) use the coordinate vectors.
Otherwise take a nonzero \(l\)-column minor of a basis matrix of \(\Lambda\) and set one free coordinate at a time to its determinant, the other free coordinates to zero.
Solving for the pivot coordinates gives signed minors, each of modulus at most \(D\) by the sum of squares formula for the Gram determinant.
Every nonconstant factor of \(F\) has positive width in some such direction, bounded by \(Z\) by additivity of widths.

If the lattice of support differences of \(A\) has rank \(r\ge2\), restrict this functional to that lattice and denote its positive width by \(b\le Z\).
The factor is absolutely irreducible, so [C955 v1, (2)](Yin_C_G0955_v1.md#statement) gives \(\mathcal H(A)\ge\log p_0/(32p_0)\), with \(p_0\) the least prime satisfying \(p_0^{r-1}\log p_0\ge\log b\).
For \(a_0=\lceil 2\log(2+Z)\rceil\), a prime in \((a_0,2a_0]\) satisfies this condition and is at most \(6\log(2+Z)\).
Here we use [Erd32, journal edition, §§4–5, pp. 197–198](../audits/literature/Erd32/Yin_U001.md#erd32-u001) at the inspected prime interval and endpoint scope, with the central binomial estimates outside that inspection.
Consequently \(\mathcal H(A)\ge\log 2/(192\log(2+Z))\), contradicting (2) and (10).
In rank one take a primitive generator \(\gamma\) of the line in \(\Gamma\) and remove a monomial.
Factoring the resulting univariate polynomial in \(\chi^\gamma\) over the algebraic closure proves (3).

Extend a primitive \(\gamma\) to a basis of \(\Gamma\) by integer Euclidean operations.
If \(\chi^\gamma-c\mid V\), setting \(\chi^\gamma=c\) annihilates the sum in each coset of \(\mathbb Z\gamma\) separately.
The coset of a fixed support exponent therefore contains another exponent, since \(c\ne0\).
Each of the \(s-1\) possible differences determines at most one primitive direction up to sign.
For each direction choose one of the bounded functionals nonzero on \(\gamma\).
Each copy of a binomial has integral width at least one there and the total width of \(V\mid F\) is at most \(Z\).
Finally the two distinct support exponents differing by a nonzero multiple of \(\gamma\) remain distinct under \(w'\), since the input diameter of \(V_0\) is at most \(W\) by additivity of widths in real directions.
Their image difference is a nonzero multiple of \(w'(\gamma)\), proving (4).

<a id="size"></a>
## Parameters for a common box and limits of the comparison

For three supports each in a translate of \([-R,R]^n\), \(R\ge1\), one can take \(W=6\sqrt n R\).
For each nonzero image \(f\) use the [projective coefficient height of C904 v309](Yin_C_G0904_v309.md#statement), obtained by replacing \(\ell(f^\sigma)\) in \(\lambda(f)\) by the largest coefficient modulus at that embedding.
Then \(J\) can be the sum over the three images of this height plus \(\log|\operatorname{supp}f|\) for each, by subadditivity and comparison of the coefficient sum with the maximum.
Increase \(J\) if necessary for any simultaneous integral rows.
For \(d\to\infty\), put \(x=\log d\), \(\eta=x^{-10}\).
If \(n,\log(2R)\ll k\), \(k\ge1\), \(k^2=o(\log x)\) and \(\log(2+J)=O(k^2)\), then
\[
   \log B,\ \log R_*=O(\log x),\qquad
   \log(2+Z),\ n\log(2nR_*)=O(n\log x)=x^{o(1)} .
\]
In particular (2) holds eventually.
The comparison has no prime parameter.
It allows arbitrarily small positive heights of the translating constants.
The hypotheses on coverage of poles concern the original image, and the argument allows additional common factors after specialization.
It gives no preservation of prescribed residues or control of the orders of translating constants after reduction.

## Assessment history

### Decision absolute-heights-and-geometric-repetitions

| Field | Value |
| --- | --- |
| date | 2027-01-01T13:14 |
| status | proved |
| reason | I accept (A), (B) and the binomial conclusions after R3318 and R3319. The finite coefficient terms correct the signs in the leading coefficient and resultant estimates after averaging. The argument follows each individual factor and accounts for excess multiplicities on the whole radical, so an arbitrary coefficient field does not introduce a factor equal to its degree. At a disappearing pole the excess pays for the actual multiplicity of the geometric image. I retain the inspected scopes of the minimum estimate and the prime interval. The result needs an explicit pole coverage hypothesis and permits constants of infinite order. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C1028 v9](#statement) | Absolute height and repetition bounds in a common quotient of exponent groups, with a bound on the number, width and specialization of the remaining binomial directions. |
| argument | [Heights](#heights) | Definitions with finite terms and geometric factors. |
| argument | [Injective substitutions](#injections) | Squarefreeness and coprimality. |
| argument | [One step](#cyclic) | Comparison in a cyclic substitution. |
| argument | [Branch estimates](#branches) | Variation and fiber averages. |
| argument | [Arithmetic contribution](#resultant) | Finite coefficient maxima and archimedean normalization. |
| argument | [Repeated factors](#minor) | Minor with geometric multiplicities. |
| argument | [Norm bound](#norm) | Absolute height of the excess. |
| argument | [Projection sequence](#flag) | Common choice of the quotient. |
| argument | [Total loss](#sum) | Uniform bound after composition. |
| argument | [Disappearing poles](#poles) | Charge to repetitions of the geometric radical. |
| argument | [Remaining factors](#directions) | Rank one and bounds on the number of directions. |
| argument | [Parameters](#size) | Application range. |
| dependency | [C904 v309](Yin_C_G0904_v309.md#minima) | Rational row minima. |
| dependency | [C147 v305](Yin_C_G0147_v305.md#statement) | Cyclic comparison over the integers. |
| dependency | [C147 v306](Yin_C_G0147_v306.md#statement) | Multiplicity estimate over the integers. |
| dependency | [C955 v1](Yin_C_G0955_v1.md#statement) | Directional height lower bound. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#mahler-measure) | Circle normalization. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#root-formula-scope) | Total measure with leading coefficient. |
| dependency | [Hay59](../audits/literature/Hay59/Yin_U001.md#hay59-u001) | Jensen formula including circle zeros. |
| dependency | [C955 v1](Yin_C_G0955_v1.md#height) | Absolute polynomial height. |
| dependency | [BGH21](../audits/literature/BGH21/Yin_U001.md#normalization) | Local weights. |
| dependency | [C904 v275](Yin_C_G0904_v275.md#layers) | Extension convention. |
| dependency | [C147 v308](Yin_C_G0147_v308.md#statement) | Common quotient for rational rows. |
| dependency | [C147 v308](Yin_C_G0147_v308.md#greedy) | Construction by projected minima. |
| dependency | [C147 v307](Yin_C_G0147_v307.md#injective) | Injective maps. |
| dependency | [../audits/literature/Hun74/readme.md](../audits/literature/Hun74/readme.md#primitive-products) | Content in polynomial rings. |
| dependency | [C147 v305](Yin_C_G0147_v305.md#averages) | Cyclic averages. |
| dependency | [C147 v302](Yin_C_G0147_v302.md#fiber) | Fiber identities. |
| dependency | [C147 v305](Yin_C_G0147_v305.md#variation) | Variation of the branches. |
| dependency | [JT26](../audits/literature/JT26/Yin_U001.md#polynomial-conventions) | Resultant normalization. |
| dependency | [C147 v302](Yin_C_G0147_v302.md#logder) | Logarithmic derivative. |
| dependency | [C147 v302](Yin_C_G0147_v302.md#direction) | Directional bounds. |
| dependency | [C147 v305](Yin_C_G0147_v305.md#resultant) | Arithmetic calculation for integral inputs. |
| dependency | [C147 v306](Yin_C_G0147_v306.md#geometric) | Geometric roots. |
| dependency | [C147 v306](Yin_C_G0147_v306.md#minor) | Interpolation minor. |
| dependency | [C147 v306](Yin_C_G0147_v306.md#norm) | Projection norm. |
| dependency | [C147 v308](Yin_C_G0147_v308.md#relative) | Size of the loss through the projections. |
| dependency | [Hen02](../audits/literature/Hen02/Yin_U001.md#minima) | First minimum at the inspected scope. |
| dependency | [C147 v307](Yin_C_G0147_v307.md#lattice) | Lattice bases in the flag. |
| dependency | [C147 v307](Yin_C_G0147_v307.md#step) | Projecting one relation. |
| dependency | [C147 v308](Yin_C_G0147_v308.md#directions) | Integral dual vectors. |
| dependency | [Erd32](../audits/literature/Erd32/Yin_U001.md#erd32-u001) | Prime interval at the inspected scope. |
| dependency | [C904 v309](Yin_C_G0904_v309.md#statement) | Height convention. |
| review | [R3318](../audits/reviews/Yin_R_G3318_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |
| review | [R3319](../audits/reviews/Yin_R_G3319_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |

## Current assessment

[Selected decision](#decision-absolute-heights-and-geometric-repetitions)
