---
author: Yin
---

# A bound for the order of contact with a constant at a nontorsion point

<a id="origin"></a>
## Removing the dependence on the coefficients

In draft D120 I investigated the [repeated zero construction](../strategies/Yin_S_G0049.md#poles) for Sheng Yin on 29 December 2026 UTC as a research delegate under [the individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) of [Lehmer's problem](../tasks/Yin_T_G0002_v1.md#contract).
The [projection argument for integer weights](Yin_C_G0963_v5.md#projection) controls the order in terms of the number and size of the weights.
Here determinants remove all the weights before projection.
To control their common factors, I differentiate a relation among the columns along a curve and eliminate the varying coefficients by a matrix of polynomials in a shift.
This handles arbitrarily many parallel vectors without studying individual roots of a face polynomial.

<a id="statement"></a>
## Uniform bound

Take distinct positive integers \(n_1<\cdots<n_s\), signs \(\epsilon_i\in\{1,-1\}\) and nonzero complex coefficients \(c_i\).
Write
\[
        T_i(t)=\frac{t^{n_i}-\epsilon_i}{t^{n_i}+\epsilon_i},
        \qquad J(t)=\sum_{i=1}^s c_i T_i(t),\qquad D=t\frac{d}{dt}.
\]
At every \(\alpha\in\mathbb C^\times\) of infinite multiplicative order,
\[
     k=\operatorname{ord}_{t=\alpha}\big(J(t)-J(\alpha)\big)
            \le C s^6\log(2s)                                                     \tag{1}
\]
for an absolute constant \(C\).
In particular (1) holds for the multiplicity of a nontorsion zero with arbitrary complex weights.
If \(k>s(s-1)+1\), then also
\[
               \log(2N)\ll s\log(2s),\qquad N=n_s/\gcd(n_1,\ldots,n_s).
\]
Here the frequencies are taken only from the actual support.
The first bound allows zero coefficients as long as one coefficient is nonzero, by first dropping zero coefficients.
Equivalently, (1) asserts that the matrix of \(D^j T_i(\alpha)\) with rows \(1\le j\le\lfloor C s^6\log(2s)\rfloor\) has column rank \(s\).
Indeed, all denominators are nonzero there and \(t=\alpha e^z\) is a local coordinate change with nonzero derivative.
The function \(J\) is nonconstant since the smallest frequency with a nonzero coefficient contributes a nonzero term at that degree in the expansion at zero.
The estimate leaves open the [low cost question](Yin_C_G0963_v1.md#criterion) for unbounded support.

<a id="first"></a>
## An integral determinant independent of the weights

We may divide all frequencies by their greatest common divisor, replacing \(\alpha\) by its corresponding power, since this preserves the order of contact.
Assume henceforth that the common divisor is one and put \(N=n_s\).
For a polynomial \(f\) in any number of variables let \(\ell(f)\) denote the sum of absolute coefficients.
For \(j\ge1\) write
\[
      (Z\partial_Z)^j\frac{Z-\epsilon}{Z+\epsilon}
                     =\frac{A_{j,\epsilon}(Z)}{(Z+\epsilon)^{j+1}} .
\]
Then \(A_{1,\epsilon}=2\epsilon Z\) and
\[
 A_{j+1,\epsilon}=Z\big((Z+\epsilon)A'_{j,\epsilon}-(j+1)A_{j,\epsilon}\big).
\]
Inductively these polynomials are integral of degree at most \(j\) for index \(j\), with \(\ell(A_{j+1,\epsilon})\le(3j+1)\ell(A_{j,\epsilon})\).

Clear column \(i\) of the determinant of \(D^j T_i(t)\), \(1\le j,i\le s\), by \((t^{n_i}+\epsilon_i)^{s+1}\) and denote the resulting integral polynomial by \(W(t)\).
It is nonzero since before clearing, the coefficient of \(t^{\sum n_i}\) is
\[
                 \prod_i(2/\epsilon_i)\det(n_i^j)_{1\le j,i\le s}\ne0
\]
by the initial terms at zero and the Vandermonde determinant.
The recursion and determinant expansion give
\[
          \deg W\le (s+1)sN,\qquad
          \log\ell(W)\ll s^2\log(2sN).                                             \tag{2}
\]
If \(k>s\), replace a column with \(c_i\ne0\) in the uncleared determinant by the column of derivatives of \(J\).
This multiplies the determinant by \(c_i\), and every entry of the new column vanishes to order at least \(k-s\).
Thus \(\alpha\) is algebraic and its primitive integer minimal polynomial \(P\) of positive leading coefficient divides \(W\) to order at least \(k-s\) by separability.
Write \(m\) for [total logarithmic Mahler measure](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization).
By [Gauss's lemma](../audits/literature/Hun74/readme.md#primitive-products), additivity, nonnegativity on nonzero integer polynomials and the circle formula,
\[
         (k-s)m(P)\le\log\ell(W),\qquad
         \frac1{m(P)}\ll\left(\frac{x}{\log(2+x)}\right)^3,
                      \qquad x=\log(2sN).                                           \tag{3}
\]
The second bound uses [Voutier's theorem and Corollary 2](../audits/literature/Vou96/Yin_U001.md#height) with \(\deg P\le(s+1)sN\), using the theorem for large degrees and the corollary for the bounded range of degrees at least two.
In degree one \(m(P)\ge\log 2\).

<a id="curve"></a>
## Column relations on a curve

Take integer vectors \(w_i=(u_i,v_i)\) of rank two and coprime integers \(g,a\), with \(g>0\), such that
\[
     gu_i+av_i=n_i,\qquad
     M_i=X^{u_i}Y^{v_i},\qquad
     \mathcal T_i=\frac{M_i-\epsilon_i}{M_i+\epsilon_i},
     \qquad \Delta=gX\partial_X+aY\partial_Y .
\]
The lift \(\mathcal T_i\) specializes to \(T_i(t)\) at \(X=t^g,Y=t^a\), and \(\Delta\) specializes to \(D\).
Take an irreducible nonunit \(Q\) of \(\mathbb C[X^{\pm1},Y^{\pm1}]\) such that
\[
              Q(\beta^g,\beta^a)=0,\qquad Q(t^g,t^a)\not\equiv0
\]
for some \(\beta\in\mathbb C^\times\) of infinite order.
None of the denominators vanishes at this point, so they are units in the localization at \((Q)\).
Use bars for reduction to the field \(E=\operatorname{Frac}(\mathbb C[X^{\pm1},Y^{\pm1}]/(Q))\).

For \(L\ge s(s-1)+1\), every relation over \(E\) among the columns of
\[
                       \big(\overline{\Delta^j\mathcal T_i}\big)_
                                     {1\le j\le L,\ 1\le i\le s}                     \tag{4}
\]
is supported on the indices for which \(\overline M_i\) is constant.
We prove this assertion before treating a specialization at which a relation uses every column.

### A tangent derivation and the parallel groups

We have \(Q\nmid\Delta Q\).
Indeed, after a Laurent monomial shift we may take \(Q\) to be an ordinary polynomial divisible by neither variable.
The shift preserves the divisibility test by the product rule.
If \(Q\mid\Delta Q\), polynomial divisibility and total degrees give \(\Delta Q=bQ\) for a scalar \(b\).
All its terms then have the same weight under \((g,a)\), contradicting the two specialization conditions.
Set
\[
      \Psi=Y\partial_Y,\qquad
      A=-\overline{\frac{\Psi Q}{\Delta Q}},\qquad
      \delta=\Psi-\frac{\Psi Q}{\Delta Q}\Delta .
\]
The last expression preserves the localization and kills \(Q\), so induces a derivation on \(E\), denoted by the same letter.
It is nonzero since \(\delta\overline X/\overline X=gA\) and \(\delta\overline Y/\overline Y=1+aA\) cannot both vanish.
As in the [function field argument](Yin_C_G0345_v1000.md#derivations), its constants are exactly \(\mathbb C\).
Indeed \(E\) has transcendence degree one, since a coordinate in which \(Q\) has positive width is algebraic over the field of the other coordinate, which is transcendental by additivity of widths in products.
If a transcendental element were constant under \(\delta\), separability over the field it generates would force \(\delta\) to vanish on all of \(E\).

Set \(\rho_i=v_i/n_i\).
These scalars agree precisely within parallel groups, since \(g>0\) and \(n_i=gu_i+av_i>0\).
For each group \(\gamma\) let \(z_\gamma=X^u Y^v\) be its primitive monomial, oriented so \(\eta_\gamma=gu+av>0\).
Then \(M_i=z_\gamma^{e_i}\) for distinct positive integers \(e_i\) within this group.
Write \(\rho_\gamma\) for its common scalar.
For any rational function \(F\) of that monomial regular at the generic point of \(Q\), with its derivatives also regular there,
\[
  \delta\big(\overline{\Delta^j F}\big)
              =(A+\rho_\gamma)\overline{\Delta^{j+1} F}.                         \tag{5}
\]
Indeed \(\Delta\) acts on such functions by \(\eta_\gamma z_\gamma\partial_{z_\gamma}\), and \(\Psi\) by \(v z_\gamma\partial_{z_\gamma}\).
The derivatives in (5) are taken before reduction.

### Elimination by polynomials in the shift

Suppose there is a nonzero relation in (4).
In each group choose a basis over \(\mathbb C\) of the span of the coefficients of that group in \(E\), ignoring groups whose coefficients all vanish.
Expand each coefficient in that basis and collect the corresponding constant linear combinations of the \(\mathcal T_i\).
Relabel the resulting relation as
\[
          \sum_{i=1}^b h_i f_{i,j}=0\quad(1\le j\le L),\qquad
          f_{i,j}=\overline{\Delta^j F_i},\qquad b\le s .                         \tag{6}
\]
Here \(F_i\) is a nontrivial constant linear combination within a single group, with scalar \(\rho_i\) now indexed by the new column.
Within each group the \(h_i\) are independent over \(\mathbb C\).
No \(F_i\) is constant, by expanding at \(z_\gamma=0\) and using the least exponent with nonzero coefficient.
It is regular at zero and infinity, so has a pole at some nonzero finite value of \(z_\gamma\).

Let \(S\) shift the sequence index \(j\) to \(j+1\), leaving elements of \(E\) used as coefficients unchanged.
Applying \(\delta-AS\) to (6) and its successors, using (5), gives for \(0\le l<b\)
\[
  \sum_{i=1}^b B_{li}(S)f_{i,j}=0\quad(1\le j\le L-l),\qquad
  B_{li}(Z)=\sum_{q=0}^l\binom lq(\delta^q h_i)\rho_i^{l-q} Z^{l-q}.                \tag{7}
\]
In fact, on a term \(h f_{i,j+d}\) this operation gives \((\delta h) f_{i,j+d}+\rho_i h f_{i,j+d+1}\).
This proves (7) by induction even though \(A\) itself need not be constant.

Write \(B(Z)=(B_{li}(Z))_{0\le l<b,\,1\le i\le b}\) and \(T=b(b-1)/2\).
We claim \(R(Z)=\det B(Z)\) is nonzero of degree
\[
                      d=T-\sum_\gamma b_\gamma(b_\gamma-1)/2,                    \tag{8}
\]
where \(b_\gamma\) is the number of new columns of group \(\gamma\).
Expand by columns in (7).
For a chosen \(q_i\) in each column, the corresponding determinant term is the product of \(\prod_i\delta^{q_i}h_i\), the Laurent monomial \(Z^{T-\sum_i q_i}\) and the determinant with columns
\[
     \left(\binom l{q_i}\rho_i^{l-q_i}\right)_{0\le l<b}
\]
interpreted as zero in the entries \(l<q_i\) and one at \(l=q_i\).
Within a group, repeated \(q_i\) give identical columns and hence zero.
For the highest possible degree the chosen orders must therefore be \(0,\ldots,b_\gamma-1\) in each group.
Summing the permutations within each group gives, up to sign, the product of the determinant of these constant columns in fixed order and
\[
                    \prod_\gamma\det(\delta^q h_i)_{0\le q<b_\gamma,\,i\in\gamma}.
\]
The first determinant is nonzero because a polynomial of degree less than \(b\) vanishing to order \(b_\gamma\) at each distinct \(\rho_\gamma\) must vanish identically.
The remaining determinants are nonzero by the [Wronskian rank argument](Yin_C_G0345_v1000.md#minors).
For completeness, if the derivative rows up to order \(b_\gamma-1\) failed to have full rank, their span would stop growing at some step.
The preceding span would then be stable under \(\delta\) by the product rule.
Normalizing a basis to the identity on pivot columns shows that the derivative of each basis row belongs to this span and is zero on the pivots, hence is zero everywhere.
This gives a basis over the constants and a nonzero constant vector annihilated by all rows, contrary to independence of the \(h_i\) in the group.
This proves (8).

### A recurrence contradicted at a pole

Multiply (7) by the adjugate of \(B(S)\).
This multiplication is over the commutative polynomial ring \(E[S]\), as the shift acts only on \(j\).
The cofactor omitting row \(l\) has degree at most \(T-l\), so the available rows in (7) give
\[
                      R(S) f_{i,j}=0\qquad(1\le j\le L-T)                           \tag{9}
\]
for every new column.
We have \(L-T\ge T+1\ge d+1\).

Suppose a group occurring in (6) has \(\overline z_\gamma\) nonconstant.
Then substitution of \(\overline z_\gamma\) into \(\mathbb C(z_\gamma)\) is injective, since every element of \(E\) algebraic over \(\mathbb C\) lies in \(\mathbb C\).
Choose a column from this group and a pole \(z_0\in\mathbb C^\times\) of \(F_i\), necessarily simple.
The determinant of
\[
                 \big(\Delta^{j+l} F_i\big)_{1\le j\le d+1,\,0\le l\le d}
\]
is nonzero in \(\mathbb C(z_\gamma)\).
Indeed if \(a_0\ne0\) is the residue, the entry has leading Laurent term
\[
         a_0(-\eta_\gamma z_0)^{j+l}(j+l)!
                            (z_\gamma-z_0)^{-j-l-1}.
\]
Every determinant term has the same candidate pole order, and the leading determinant is nonzero by factoring out the row and column factors.
What remains is \(\det((j+l)!)\), which after division by \(j!\) in row \(j\) is a Vandermonde determinant on \(1,\ldots,d+1\) in monic polynomial degrees \(0,\ldots,d\).
Injectivity gives a nonzero determinant also in \(E\).
But (9) makes the nonzero coefficient vector of \(R\) a right kernel vector for this very matrix in \(E\).
The contradiction proves that only constant groups can occur in a relation in (4).

<a id="constant"></a>
## The exceptional group and a rank drop

At most one group has \(\overline z_\gamma\) constant, since two independent monomials with constant values would force both coordinates algebraic over \(\mathbb C\).
If such a group exists, its value is
\[
                        \overline z_\gamma=\beta^{\eta_\gamma},
\]
by evaluation at \((\beta^g,\beta^a)\).
This point has infinite multiplicative order since \(\eta_\gamma>0\).
There are at most \(s-1\) original indices in the group by rank two.
On those indices (4) is the one variable derivative matrix at \(\beta^{\eta_\gamma}\) with exponents \(e_i\), multiplied in row \(j\) by \(\eta_\gamma^j\).

Set
\[
             L=s(s-1)+1,\qquad
             r=\operatorname{rank}\big(D^j T_i(\alpha)\big)_
                           {1\le j\le L,\ 1\le i\le s}.                            \tag{10}
\]
Assume \(s\ge2\) and \(k>L\).
Then \(1\le r<s\), since the first row is nonzero and the matrix kills \((c_i)_i\).
Deleting any one column still leaves rank \(r\), because the coefficient of that column in the relation is nonzero.
These rank statements hold also at every conjugate \(\beta\) of \(\alpha\), since the minors are rational functions over \(\mathbb Q\) regular at all these points.

Consequently (4) has rank at least \(r+1\) for any such \(\beta\) and any \(Q\) as above.
Indeed, after deleting any column in (4), some minor of order \(r\) is nonzero at \((\beta^g,\beta^a)\), so is nonzero in \(E\).
If the whole matrix had rank at most \(r\), each column would therefore lie in the span of the other columns over \(E\).
Choose a column whose monomial is nonconstant in \(E\), which exists by rank two.
The resulting relation with nonzero coefficient at that column contradicts the conclusion about (4).
This rank drop at the specified point handles the constant group without needing a bound for its own order of contact.

### An order bound for the first determinant

For comparison, whenever (4) has full rank, the order of \(Q\) in the determinant of the first \(s\) rows before reduction is at most \(s(L-s)\).
In particular this holds with \(L=s(s-1)+1\) if no group is constant.
Indeed substitute \(X=\overline X e^{gt}\), \(Y=\overline Y e^{at}\) formally in \(E[[t]]\).
The image of \(Q\) has order one because \(\overline{\Delta Q}\ne0\), and every Laurent polynomial prime to \(Q\) has nonzero constant term.
Thus this substitution measures the order along \(Q\), also for fractions with denominators prime to \(Q\).
Under substitution \(\Delta\) becomes \(d/dt\).
Discard the constant terms of the functions and take invertible column combinations over \(E\) giving distinct leading orders \(1\le e_1'<\cdots<e_s'\le L\), possible by (4).
The derivative determinant then has order \(\sum_i e_i'-s(s+1)/2\le s(L-s)\).
Its leading coefficient is nonzero because the matrix of falling factorials of orders \(1,\ldots,s\), after division in each column by \(e_i'\), is a Vandermonde matrix in monic polynomial degrees \(0,\ldots,s-1\).

<a id="projection"></a>
## Projecting the common zeros of the minors

Continue with \(s\ge2\), \(L,r\) as in (10) and \(k>L\).
Use the [simultaneous approximation in C963 v5](Yin_C_G0963_v5.md#approximation) to choose the lift with
\[
     B_0=\lfloor(N-1)^{1/(s-1)}\rfloor,\qquad
     1\le V=\sum_i |v_i|\le sg/B_0,\qquad 1<g\le N,\qquad 1\le a<g .                \tag{11}
\]
Indeed two of the \(N\) points of fractional parts of \(j(n_i/N)_{i<s}\), \(0\le j<N\), lie in one of the \(B_0^{s-1}<N\) equal half-open cubes.
This gives \(0<q<N\) and integers \(t_i\) with \(|qn_i-Nt_i|<N/B_0\) for \(i<s\).
Set \(d_0=\gcd(q,N)\), \(g=N/d_0\), \(v_s=0\) and \(v_i=(qn_i-Nt_i)/d_0\) for \(i<s\).
Take \(a\) inverse to \(q/d_0\) modulo \(g\) and \(u_i=(n_i-av_i)/g\).
These are integers, and some \(v_i\ne0\) since otherwise \(g\) divides all the \(n_i\).
Together with \(w_s=(d_0,0)\) this gives rank two.

Let \(I\) index all choices of \(r+1\) rows among \(1,\ldots,L\) and \(r+1\) columns among \(1,\ldots,s\).
In each corresponding minor before reduction clear every selected column \(i\) by \((M_i+\epsilon_i)^{L+1}\).
Multiply all resulting determinants by the same Laurent monomial
\[
      X^{(L+1)\sum_i\max(0,-u_i)}Y^{(L+1)\sum_i\max(0,-v_i)}
\]
to obtain integral polynomials \(f_I(X,Y)\).
Indeed each cleared column is a polynomial in \(M_i\) of degree at most \(L+1\), by the recursion for \(A_{j,\epsilon}\).
Writing \(M\) for the maximum \(Y\)-degree among the nonzero \(f_I\), we have
\[
         M\le (L+1)V,\qquad
         \log\left(\sum_I\ell(f_I)\right)\ll sL\log(2sLN).                         \tag{12}
\]
For the second bound each entry in row \(j\) is
\[
          n_i^j A_{j,\epsilon_i}(M_i)(M_i+\epsilon_i)^{L-j}
\]
before the monomial shift, and the total number of determinant terms is at most \(\binom{s}{r+1}\binom L{r+1}(r+1)!\le 2^s L^s\).
Taking the first \(r+1\) rows with any \(r+1\) columns gives a polynomial with nonzero specialization by the same Vandermonde calculation as in (2).
Every \(f_I(t^g,t^a)\) vanishes at \(\alpha\) by (10).
Thus it vanishes at every root \(\beta\) of \(P\) by rationality, even though the \(c_i\) are complex.

No common irreducible factor of the \(f_I\) over \(\mathbb C\) vanishes at any specified point \((\beta^g,\beta^a)\).
Indeed such a factor \(Q\) would have nonzero specialization as a divisor of a polynomial with that property, would divide no denominator there and would force the rank in (4) to be at most \(r\), contradicting the rank drop just proved.
Here every conjugate \(\beta\) is nonzero of infinite order.
In particular \(M>0\), since if all polynomials depended only on \(X\) then \(X-\beta^g\) would be a common factor.

### A minor of maximal rank

Choose \(F\) among the \(f_I\) with \(Y\)-degree \(M\).
For an indeterminate \(U\) put \(G=\sum_I U^{a_I} f_I\) with all \(a_I\) distinct nonnegative integers and work over \(K=\mathbb C(U)\).
Take the greatest common divisor \(H\) of \(F,G\) over \(K(X)[Y]\) in \(\mathbb C[X,Y]\), primitive over \(\mathbb C[X]\), and set \(h=\deg_Y H\).
This choice is possible by [Gauss's lemma](../audits/literature/Hun74/readme.md#primitive-products).
Indeed primitive irreducible factors of positive \(Y\)-degree of \(F\) over \(\mathbb C[X]\) remain irreducible after adjoining the independent indeterminate and passing to \(K(X)\), by degree zero in \(U\) and Gauss's lemma.
Such a factor divides \(G\) over \(K(X)[Y]\) only if it divides each \(f_I\), by taking the remainder over \(\mathbb C(X)\) in each coefficient of \(U\).
It follows also for repeated factors that \(H\) divides both polynomials in \(K[X,Y]\), and \(H(\beta^g,\beta^a)\ne0\) at every specified point.

Use the matrix over \(K[X]\) of
\[
             (A,B)\longmapsto AF+BG,\qquad
             \deg_Y A,\deg_Y B<M,\qquad \deg_Y(AF+BG)<2M .
\]
Its rank over \(K(X)\) is \(q_0=2M-h\).
The kernel consists of multiples of \((G/H,-F/H)\) by polynomials of \(Y\)-degree less than \(h\), since \(\deg_Y F=M\) and \(\deg_Y G\le M\).
This is the rank calculation of the [singular projection argument](Yin_C_G0963_v5.md#minor).
Here only one copy per conjugate is needed, and the rank after setting \(X\) to each powered conjugate suffices.

For each distinct \(x_0=\beta^g\) let \(r_{x_0}\) be the number of roots of \(P\) giving this value.
Their \(Y\)-coordinates \(\beta^a\) are distinct since \(\gcd(a,g)=1\).
At least one \(f_I(x_0,Y)\) is nonzero, or \(X-x_0\) would be a common factor through a specified point.
Thus \(r_{x_0}\le M\le q_0\).
At \(X=x_0\) the image of the matrix lies in \(H(x_0,Y)K[Y]_{<q_0}\), since before specializing one can divide \(F,G\) by \(H\) with the resulting \(Y\)-degrees at most \(M-h\).
All elements of the image vanish at the \(r_{x_0}\) distinct values of \(\beta^a\).
These are \(r_{x_0}\) independent conditions on this space by interpolation and the nonvanishing of \(H\) there.
The rank at \(x_0\) is consequently at most \(q_0-r_{x_0}\).
Each minor of order \(q_0\) is divisible by \((X-x_0)^{r_{x_0}}\), since constant invertible row operations over \(K\) on the selected square block make at least \(r_{x_0}\) rows zero at \(x_0\).

Choose a nonzero minor of that order.
It is a polynomial in \(U,X\) with integer coefficients, divisible over \(K[X]\) by
\[
                               \prod_{P(\beta)=0}(X-\beta^g).
\]
This product is monic rational, so division shows that it divides every coefficient in \(U\) over \(\mathbb Q[X]\).
Any nonzero such coefficient has length at most \(q_0!(\sum_I\ell(f_I))^{q_0}\).
The primitive integer normalization of the product has measure \(g\,m(P)\) by the [height identity](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization).
In detail it is the primitive minimal polynomial of \(\alpha^g\) raised to the ratio of the two field degrees, since every embedding of \(\mathbb Q(\alpha^g)\) extends in exactly that many ways to \(\mathbb Q(\alpha)\).
Absolute logarithmic height scales by \(g\), including the contributions from finite places.
By Gauss's lemma this primitive power divides the chosen coefficient integrally.
Using (11), (12) and \(q_0\le 2M\), we obtain
\[
     g\,m(P)\le q_0\log\left(q_0\sum_I\ell(f_I)\right)
                \ll \frac{s^2 L^2 g}{B_0}\log(2sLN).                             \tag{13}
\]

<a id="bounds"></a>
## Bounding the largest frequency and the order of contact

For \(k>L\), combining (3) and (13) gives
\[
                  B_0\ll s^2L^2(x+\log L)x^3,\qquad
                  x\ll s\log(2s).                                                 \tag{14}
\]
Indeed \(N\le 1+(B_0+1)^{s-1}\) and \(L\le s^2\), so taking logarithms of the first inequality gives \(x/s\ll\log(2s)+\log(1+x/s)\).
Absorbing the last logarithm when \(x/s\) is large proves the second bound.
Use (2) and (3) for the determinant of the first \(s\) rows to get
\[
          k\le s+O\left(\frac{s^2 x^4}{\log^3(2+x)}\right)
            \ll s^6\log(2s).
\]
For the last estimate use the increasing function \(u^4/\log^3(2+u)\) for \(u>0\) and (14).
The case \(s=1\) holds since \(D T_1(\alpha)\ne0\).
For \(s\ge2\) with \(k\le L\), the bound \(L\le s^2\) already suffices.
This proves (1) in all cases.

As a consequence the determinant of the first \(s\) derivative rows on the lift has order \(O(s^7\log(2s))\) along every \(Q\) in the [curve argument](#curve), including when a group is constant.
Indeed, take the row count in (4) to be the larger of \(s(s-1)+1\) and \(\lfloor C s^6\log(2s)\rfloor\).
Every relation over \(E\) must be supported on the constant group, whose columns have full rank by (1) at the [nontorsion value of its primitive monomial](#constant).
The same rank holds after extending scalars from \(\mathbb C\) to \(E\), so the order bound for the first determinant applies.

## Assessment history

### Decision arbitrary-complex-weights

| Field | Value |
| --- | --- |
| date | 2026-12-29T01:32 |
| status | proved |
| reason | I accept the bounds after independent verification of the shift elimination and the specialization of all the required minors. Deleting any one column preserves the attained rank at the point, which excludes an obstruction from one constant group. |

| Relation | Target | Scope |
| --- | --- | --- |
| support | [Question](#origin) | Contact at nontorsion points with no size bound on the weights. |
| statement | [Uniform bound](#statement) | Both bounds, the full rank assertion and the order along a lifted component through a specified point. |
| argument | [First determinant](#first) | Integrality, nonvanishing, order, degree, length and the cost of the powered minimal polynomial. |
| argument | [Curve](#curve) | Tangent derivation, reduction within groups, elimination by the shift and the pole determinant. |
| argument | [Constant group](#constant) | Full support, deletion of a column, rank drop at each conjugate and order in a formal transverse parameter. |
| argument | [Projection](#projection) | All minors of order one above the attained rank, common factors, fiber dimensions and the integral length estimate. |
| argument | [Bounds](#bounds) | The largest reduced frequency, the order at a point and the resulting order along the lifted component. |
| dependency | [Height](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization) | Circle formula, total measure of primitive factors and powers including the finite places. |
| dependency | [Gauss](../audits/literature/Hun74/readme.md#primitive-products) | Irreducible factors and primitive products. |
| dependency | [Voutier](../audits/literature/Vou96/Yin_U001.md#height) | Theorem for large degrees and Corollary 2 in the remaining range from degree two. |
| support | [Integer weights](Yin_C_G0963_v5.md#projection) | Comparison with the earlier projection. |
| support | [Constant field](Yin_C_G0345_v1000.md#derivations) | Width, transcendence degree and separability. |
| support | [Wronskians](Yin_C_G0345_v1000.md#minors) | Stable spans normalized on pivot columns. |
| support | [Approximation](Yin_C_G0963_v5.md#approximation) | Rank two lift from the reduced frequencies. |
| support | [Singular minor](Yin_C_G0963_v5.md#minor) | Comparison of ranks and retention of powered root repetitions. |
| support | [Criterion](Yin_C_G0963_v1.md#criterion) | Low cost at increasing support remains the open construction. |
| review | [R2545](../audits/reviews/Yin_R_G2545_v1.md#finding) | Isolated independent review of the derivative matrices, all order and frequency bounds, and the direct inputs. |

## Current assessment

[Selected decision](#decision-arbitrary-complex-weights)
