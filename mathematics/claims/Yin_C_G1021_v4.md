---
author: Yin
---

# A uniform gap at each vertex of an additive cycle with arbitrary Chebyshev powers

<a id="origin"></a>
## Changing the powers at individual vertices

I developed this argument on 1 January 2027 UTC for Sheng Yin in the [coupled equation test](../strategies/Yin_S_G0085.md#mechanism) under [the individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) of the [common problem](../tasks/Yin_T_G0002_v1.md#contract).
The [earlier factor test](Yin_C_G1021_v1.md#characters) for sums and products uses small heights at both adjacent vertices when all degrees grow.
For additive equations the recurrence determines the two directions from two neighboring values.
I use it to treat even the case where neither neighbor has small height in advance.
The argument uses determinants of evaluations and an expansion at infinity to allow both the period and every local exponent to vary.

<a id="statement"></a>
## The gap and a height bound at bounded exponents

Write \(T(z)=z+z^{-1}\), \(C_0=2,C_1=X\), \(C_{d+1}=X C_d-C_{d-1}\).
Then \(C_d(T(z))=T(z^d)\), and \(C_d\) is monic integral with no term of degree \(d-1\) for \(d\ge2\).
Use the [total logarithmic measure](../audits/literature/Den09/Yin_U001.md#mahler-measure) with natural logarithms, probability arclength and multiplicities, and the [one variable root formula](../audits/literature/Den09/Yin_U001.md#root-formula-scope).
For a nonzero algebraic unit \(z\) use the [absolute logarithmic height](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization)
\[
       h(z)=\frac{m(p_z)}{[\mathbb Q(z):\mathbb Q]}
            =\mathbb E_\sigma\log^+|\sigma z|,\qquad
       H(z)=\max_\sigma\big|\log|\sigma z|\big|,
\]
where \(p_z\) is the monic minimal polynomial, both embeddings in a complex pair count, and \(\log^+ t=\log\max(1,t)\).

Fix \(A\ge0\).
Take any length \(r_0\ge3\), any integers \(d_i\ge2\) and any integers \(|a_i|\le A\), using cyclic indices modulo \(r_0\).
Consider an arbitrary complex solution of
\[
           C_{d_i}(x_i)=x_{i-1}+x_{i+1}+a_i,\qquad x_i=T(z_i).
                                                                    \tag{1}
\]
Choose either lift at every coordinate.
All the lifts are algebraic units.
There exists \(c_A>0\), independent of every degree, the constants in the prescribed range and the length, such that at every nontorsion lift
\[
      \boxed{\quad h(z_i)\ge c_A H(z_i),\qquad
                      m(p_{z_i})\ge c_A\,(\log2)/4 .\quad}           \tag{2}
\]
Thus every noncyclotomic irreducible factor of each complete integral coordinate lift has this lower bound, including when a single such factor is selected after all eliminations and cancellations.
If in addition all \(d_i\le D\) for a fixed \(D\), then
\[
                       \boxed{h(z_i)\ge c_{A,D}>0}                  \tag{3}
\]
at every nontorsion lift.
This last conclusion bounds the absolute height itself, namely the total logarithmic measure divided by the degree.

<a id="base"></a>
## Selecting the central position

Use the [integral reduction of C1021 v1](Yin_C_G1021_v1.md#basis) with the right sides in (1).
The argument uses only the lower total degree of the replacement at each vertex.
Indeed replacing \(X_i^{d_i}\) by
\(X_i^{d_i}-C_{d_i}(X_i)+X_{i-1}+X_{i+1}+a_i\) lowers total degree.
Two different possible first replacements commute on the product of their two disjoint powers before further reduction.
Induction on total degree therefore makes the reduction independent of the choices, and each relation times any monomial reduces to zero.
The monomials with exponents below \(d_i\) form a free integral basis in the quotient.
As in that argument, multiplication by \(X_i\) has monic integral characteristic polynomial of degree \(\prod_j d_j\).
Every solution gives eigenvalues by evaluation on the dual, and simultaneous triangularization of the commuting multiplication matrices over \(\mathbb C\) makes every diagonal tuple a solution.
To see the latter, restrict successively to eigenspaces for a common eigenvector and proceed by induction on the quotient.
This proves the assertion about the complete coordinate polynomials after reciprocal lifting and shows that \(z_i\) is an algebraic unit by \(z_i^2-x_i z_i+1=0\).

Work in one finite Galois field at a time under the [embedding convention](../audits/literature/Mil22/readme.md#finite-splitting-field).
Write \(R=\max_i d_i H(z_i)\).
The triangle inequality in (1) at a conjugate attaining the maximum gives
\[
          e^R\le1+4e^{R/2}+A,\qquad R\le R_A=2\log(A+5).            \tag{4}
\]
For the last implication \(t^2-4t-1-A\ge0\) at \(t=A+5\) and it is strictly increasing thereafter.
Thus all traces and both lifts have uniformly bounded conjugates, and the same is true of \(C_j(x_i)\) for \(j\le d_i\).
The quantities \(h,H\) are unchanged by multiplication by torsion and are multiplied by \(|k|\) on taking the \(k\)-th power of a unit, by [the norm calculation](Yin_C_G1021_v1.md#height).
By [Kronecker's criterion](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization) both quantities are positive at nontorsion units.

For a contradiction to the ratio in (2), take cycles with the minimum of \(h/H\) over nontorsion vertices tending to zero.
Choose vertex zero attaining that minimum and, among ties, maximizing \(H\).
In particular
\[
              h(z_0)\longrightarrow0,\qquad
              h(z_0^{d_0})\longrightarrow0
\]
by (4).
We will also handle a contradiction to (3), taking a nontorsion central lift with \(h(z_0)\to0\) and all degrees bounded, with no ratio selection needed in that case.

Extend the lists periodically to the integers.
Use a diagonal subsequence on which each \(a_i\) is eventually fixed and each \(d_i\) is eventually fixed or tends to infinity at its position.
Two base cases suffice.

* When \(d_0=E\) is fixed, use the base unit \(w=z_0\) and put \(x=T(w)\).
* When \(d_0\to\infty\), use the two base units \(w=z_0^{d_0},u=z_0\) and put \(E=1,\ x=T(u)\).

Their tuple height tends to zero by [the unit tuple formula](../audits/literature/Bil97/Yin_U001.md#strict-small-points-and-orbit-measures), since it is at most the sum of the individual heights.
There is no fixed nonzero rational Laurent polynomial vanishing at infinitely many base points.
Indeed by [Bil97, Theorem 5.1](../audits/literature/Bil97/Yin_U001.md#torus-bogomolov-complement) on its fixed proper zero set, a further subsequence would lie in one proper torsion translate.
This forces a fixed nontrivial monomial to be torsion.
In one variable this is impossible at a nontorsion lift.
In two variables it would require \(k d_0+l=0\) for a fixed nonzero pair \((k,l)\), again impossible.
Here we use the elementary character description of a subtorus as in [C853](Yin_C_G0853_v1.md#1-character-blocks-on-a-torsion-translate).
A monomial relation follows by taking a nonzero integer dependence among the characters of the smaller dimensional torus.
The use of Bil97 is at the checked theorem scope including finiteness of the maximal translates.

<a id="stops"></a>
## Two directions and their limiting steps

Write \(S=T(w^E)-a_0\) and use the neighboring coordinate \(Y=x_1\).
Thus the other neighbor is \(x_{-1}=S-Y\).
On each side start from \(X_0=x\) and the corresponding first neighbor \(X_1\).
At each position \(j\ge1\) of this direction use its limiting degree and constant to form
\[
                   X_{j+1}=C_{d_j}(X_j)-a_j-X_{j-1} .               \tag{5}
\]
Here \(d_j,a_j\) denote the data at the signed position.
At the first position with degree tending to infinity stop using the original equations in this direction.
At this position and all later ones use \(X_{j+1}=C_2(X_j)\) and set the degree of the step to two.
There need not be such a position.
Use \(\mathcal K\) for the limit set of simultaneous conjugates of the base and \(Y\) with the base on its unit torus, as in [C1021 v3](Yin_C_G1021_v3.md#statement).
Every fixed polynomial step before stopping is valid on \(\mathcal K\) by passage to the limit.
At a stopping position the trace belongs to \([-2,2]\) throughout \(\mathcal K\), since \(H(z_j)\le R_A/d_j\to0\) there.
Thus the artificial steps are bounded.
All values of the steps in both directions are uniformly bounded on \(\mathcal K\), as are the values of \(C_k(X_j)\) for \(k\) at most the step degree, by (4).

If both directions stop at their first position, the two neighboring lifts have height tending to zero.
Use Bil97 again on the fixed equation
\[
              T(z_0^{d_0})=T(z_{-1})+T(z_1)+a_0
\]
with \(z_0^{d_0}\) as a separate variable.
On a contained torsion translate the output character is nonconstant at the nontorsion points under consideration.
In the Laurent identity its monomial must occur also on the right, by independence of distinct monomials.
Thus some neighboring lift equals a torsion multiple of \(z_0^{d_0}\) or its inverse at the actual point.
It has the same height ratio and a strictly larger maximum, contradicting selection.
This stopping case is unavailable in the bounded degree problem.
We may therefore suppose at most one direction stops at its first position.

<a id="digits"></a>
## Monic polynomials of every degree on both sides

Use \(X_{+,j},X_{-,j}\) to distinguish the directions.
Write \(D_{\pm,1}=1\) and \(D_{\pm,j+1}=d_{\pm,j}D_{\pm,j}\), using the degree two convention after a stop.
These numbers are the degrees in \(Y\) on the two sides.
All the step polynomials have integral Laurent coefficients in the base.
For each direction and \(l\ge1\) write
\(l=\sum_j h_j D_{\pm,j}\) in that direction with \(0\le h_j<d_{\pm,j}\), by successive division with remainder.
Use only the nonzero digits to form
\[
           P_{+,l}=\prod_j C_{h_j}(X_{+,j}),\qquad
           P_{-,l}=(-1)^l\prod_j C_{h_j}(X_{-,j}) .                 \tag{6}
\]
Here each product uses its own expansion.
Set \(P_{\pm,0}=1\).
Each polynomial in (6) is monic of degree \(l\) in \(Y\).
Since \(D_{\pm,j}\ge 2^{j-1}\), there are at most \(1+\log_2 l\) factors.
The earlier uniform bound on the values for the allowed digits gives
\[
               \|P_{\pm,l}\|_{\mathcal K}\le C(l+1)^C
\]
for a fixed \(C\).
This use of \(C_{h_j}\) in place of ordinary powers is important for unbounded degrees.
Every base exponent has absolute coordinates at most \(E l\), by the same recurrence and multiplication, with \(x\) of base width at most one in each direction from zero.
More precisely, assigning weight \(E\) to \(Y\), weight one to \(w\) and zero to \(u\) when present, no term has weight above \(El\).
The terms of weight \(El\) sum to \(Y^l\) and \((Y-w^E)^l\), respectively.
Indeed the initial top parts are \(Y,w^E-Y\), and subsequent leading terms are their powers, since \(x\) has weight strictly below \(2E\) and every new step degree is at least two.

For base points on the unit torus, all zeros in \(Y\) of all the \(P_{\pm,l}\) have modulus bounded by one constant \(B_A\).
To see this, if \(|Y|\) is large then both first neighbors have large modulus since \(|S|\le2+A\).
For a trace \(t=T(v)\) choose the lift of modulus at least one.
It has modulus at least \(|t|-1\), so
\(|C_d(t)|\ge (|t|-1)^2-1\) when \(|t|\ge2\) and \(d\ge2\).
Thus if \(|X_j|\) exceeds a sufficiently large threshold depending only on \(A\) and \(|X_{j-1}|\le|X_j|\), the next modulus is strictly larger.
This includes the artificial steps.
Every positive digit factor is then nonzero since the trace modulus is greater than two.

<a id="elimination"></a>
## A small polynomial from elimination of the top coefficients

Choose a fixed positive integer \(k>2C+2\) and an integer \(m\) that will be large.
Let \(n=km\) and put
\[
                 H_i=P_{+,im}P_{-,(k-i)m},\qquad 0\le i\le k .
\]
Each has degree \(n\), and their suprema on \(\mathcal K\) are \(O_k((n+1)^{2C})\).
Form a determinant with rows indexed by \(i\) having first \(k\) entries \([Y^{n-j}]H_i\), \(0\le j<k\), and last entry \(H_i\).
Call the determinant \(D\).
It has degree at most \(n-k\) in \(Y\) by repeated columns.
The coefficient of \(Y^{n-k}\) has top \(w\)-exponent \(E k(k+1)/2\) and the coefficient there is, up to sign,
\[
                 \det\left(\binom{(k-i)m}{j}\right)_{0\le i,j\le k}
                                 =\pm m^{k(k+1)/2}.                \tag{7}
\]
In fact the entries of column \(j\) in the coefficient determinant have \(w\)-exponent at most \(Ej\), and the top coefficients are \((-1)^j\binom{(k-i)m}{j}\) by (6), without dependence on \(u\).
The binomial polynomials have leading coefficients \(1/j!\), and subtracting lower columns reduces their determinant to the [power determinant](../audits/literature/Mat96/Yin_U001.md#mat96-normalized-confluent-interface) multiplied by \(\prod_{j=0}^k(1/j!)\).
The differences of the nodes give \(m^{k(k+1)/2}\prod_{j=0}^k j!\) in absolute value.

On the base torus, the \(j\)-th coefficient in each row is at most \(\binom nj B_A^j\) in modulus by the root bound.
Expansion of \(D\) therefore gives
\[
                      \|D\|_{\mathcal K}
                          \ll_{k,A,C} n^{k(k-1)/2+2C}.
\]
Divide by the signed coefficient in (7).
For large fixed \(m\) this gives a polynomial of positive \(Y\)-degree with norm strictly below one and last base coefficient one, comparing \(w\) first.
Use that polynomial in (1) of [C1021 v3](Yin_C_G1021_v3.md#statement), and the polynomials \(P_{+,l}\) in (2) there.
All conjugate bounds, the vanishing base heights and absence of fixed base relations were verified above.
Thus on a subsequence the neighboring value satisfies (3) of that criterion.
In particular it lies on a fixed equation monic over the integral Laurent ring and irreducible over the rational function field in the base.
All roots over the base torus lie in the prescribed limiting set.
The proof of the restriction needed from that fact follows.

<a id="branches"></a>
## A restriction over the whole torus

I give the analytic argument separately.
Let \(w\) be one base variable.
In the first case set \(x=T(w)\) and fix an integer \(E\ge2\).
In the second case use one further variable \(u\) and put \(x=T(u),\ E=1\).
In both cases put
\[
                               S=T(w^E)-a_0,
\]
with \(a_0\in\mathbb Z\).
Take a monic polynomial \(F(Y)\) of positive degree \(r\) with coefficients integral Laurent polynomials in the base variables, irreducible in \(Y\) over their rational function field over \(\mathbb Q\).
Start the two directions with the two neighbors
\[
               X_{+,1}=Y,\qquad X_{-,1}=S-Y,\qquad X_{\pm,0}=x .
\]
In each direction use a prescribed sequence of steps of the form
\[
                X_{j+1}=C_{d_j}(X_j)-a_j-X_{j-1},
                          \qquad d_j\ge2,\quad |a_j|\le A,            \tag{8}
\]
where the direction is suppressed.
The integers \(d_j\) can be unbounded.
A direction can have a terminal position \(j\ge1\).
At that position and thereafter replace all the steps by \(X_{j+1}=C_2(X_j)\).
For this convention put \(d_j=2\) at and after the terminal position.
Call the direction terminal at the first step if its terminal position is one.

Suppose at every base point on the unit torus and every root of \(F\), all the \(X_{\pm,j}\) have modulus at most a common constant \(B\ge2\).
At a terminal position the value is required to lie in \([-2,2]\).
If at most one direction is terminal at the first step, then **exactly one** is terminal there and its first neighbor equals \(T(w^E)\) identically on \(F=0\).

<a id="infinity"></a>
## Top powers in one variable

In the two variable case fix a generic \(u\) on the circle, excluding finitely many values at which a required nonzero coefficient polynomial vanishes identically in \(w\).
Write
\[
      F(Y)=Y^r+\sum_{i<r} b_i Y^i,\qquad
      q=\max\left(E,\max_{i<r,\ b_i\ne0}
                           \frac{\deg_w b_i}{r-i}\right).
\]
Here \(\deg_w\) is the highest Laurent exponent.
We exclude drops in these degrees and require the discriminant of \(F\) not to vanish identically in \(w\).
These exclusions are finite by irreducibility in characteristic zero.
The choice of \(q\) also works for the monic polynomial of \(S-Y\) obtained by substitution, since the base degree of \(S\) is \(E\).

Take a positive integer \(b\) making \(s=bq\) integral and use \(w=v^{-b}\).
The scaled roots \(v^sY\) are the roots of a monic polynomial with polynomial coefficients in \(v\), bounded near zero.
We use the same fact for \(S-Y\).
On substituting into the monic polynomial, the bound follows from \(b\deg_w b_i\le (r-i)s\).
At \(v=0\) the resulting roots are the limits with multiplicities, in the sense that small disjoint disks around them retain their root counts for small \(v\), by [the disk comparison](../audits/literature/Sha23/Yin_U001.md#rouche-disk).
Call a nonzero limiting value in either direction \(c\).
At least one exists by the definition of \(q\) when \(q>E\), and by the sum of the two first neighbors when \(q=E\).

In a fixed direction put \(s_1=s\), \(s_{j+1}=d_j s_j\) and
\[
                    Y_j=v^{s_j}X_j\quad(j\ge1).
\]
Take \(s_0=b\) in the first case and \(s_0=0\) in the second, so \(s_0\le s/2\).
All \(Y_j\) are polynomial expressions in \(v\) and the original scaled root \(v^sY\), since the recursion clears all negative exponents.
For each fixed \(j\) and each positive integer \(k\), the sum of \(Y_j^k\) over the roots is a polynomial in \(v\) by [symmetric polynomials](../audits/literature/Mil22/readme.md#symmetric).
On \(|v|=1\) its modulus is at most \(r B^k\).
This bound continues to the closed disk by the [maximum principle](../audits/literature/Sha23/readme.md#polynomials).
It follows that \(|Y_j|\le B\) on the disk for every root.
Indeed the power sum series starting at \(k=0\) represents the sum of the rational functions \((1-zY_j)^{-1}\) and converges for \(|z|<1/B\).
There is no cancellation at a reciprocal of a nonzero value, since identical summands have positive multiplicity.
In particular the bound is independent of \(j\).

We need a more precise estimate, also independent of the size of the degrees.
For \(0<t=|v|\) small enough,
\[
                              |Y_j|\le 1+C t^{3s_j/2}
                                     \qquad(j\ge1).                 \tag{9}
\]
To prove this choose \(\rho_j\) as the log of the larger modulus of the two lifts of \(X_j\).
Whenever \(\rho_j\ge s_j\log(1/t)\), one has
\[
               \rho_{j+1}\ge d_j\rho_j-C_1 t^{3s_j/2}.
\]
Indeed \(C_{d_j}(X_j)\) is a sum of two reciprocal terms of moduli \(e^{\pm d_j\rho_j}\).
The remaining contribution in (8) has modulus at most \((B+A)t^{-s_{j-1}}\), using \(|x|\le2 t^{-s_0}\) at the initial index.
The artificial steps have zero remaining contribution.
As \(e^{\rho_{j+1}}\ge|X_{j+1}|-1\), divide by \(e^{d_j\rho_j}\) and use \(d_j s_j-s_{j-1}\ge3s_j/2\).
The resulting relative error is less than \(1/2\) for uniformly small \(t\), giving the estimate.

The excess \(\rho_j-s_j\log(1/t)\) is always at most \(\log(B+1)\) since \(e^{\rho_j}\le|X_j|+1\).
If it exceeded \(2 C_1 t^{3s_j/2}\) it would increase by a factor at least \(3/2\) at every subsequent step.
This is impossible.
The resulting bound on \(\rho_j\) implies (9), since \(e^y+e^{-y}\) is increasing for \(y\ge0\).
At each fixed \(j\) the limit of \(Y_j\) on roots with first scaled limit \(c\) is \(c^{s_j/s}\) by monicity in (8).

<a id="unit"></a>
## Leading values and exclusion of splitting

All nonzero limiting first values \(c\) have modulus one.
For the one variable case the limiting monic polynomial is integral.
For the two variable case consider either limiting monic polynomial over \(\mathbb Z[u^{\pm1}]\) and remove its full power of the root variable at zero.
If there is a remaining positive degree, its nonzero constant coefficient in the root variable has modulus at most one on the \(u\)-circle by (9) and continuity.
By orthogonality the sum of squares of its integer coefficients is at most one, so it is a single signed monomial.
Its modulus is one and all remaining roots have modulus one since each has modulus at most one.
The same reasoning with an integer constant works in the first case.

Fix a nonzero limiting value in either direction and a small disk isolating it in the first scaled coordinate.
For any fixed \(j\), write \(c_j=c^{s_j/s}\).
The sum of \(Y_j\) over this group of roots is holomorphic near \(v=0\), including at zero.
Indeed \(Y_j\) is polynomial in the first scaled coordinate and \(v\).
Integrate this polynomial times the logarithmic derivative in the root variable of the scaled monic equation over the isolating circle and divide by \(2\pi i\).
Factoring the monic polynomial proves the sum formula, and the denominator stays nonzero on the contour.
Expanding the reciprocal of the denominator in a uniformly convergent geometric series for small \(|v|\) also gives the convergent power series in \(v\).
This is the [root counting argument in C1020 v4](Yin_C_G1020_v4.md#motion) with all roots in one disk retained.

The mean of this sum over \(|v|=t\) equals the group size times \(c_j\).
Consequently by (9), with probability arclength on that circle,
\[
            \int_{|v|=t}\sum_{\rm group}|Y_j-c_j|^2
                                         \ll t^{3s_j/2}.            \tag{10}
\]
In fact the mean of the sum of the cross terms equals twice the group size since \(|c_j|=1\).
For each fixed \(j\) and all small \(t\) one can choose a point on \(|v|=t\) where every deviation is \(O(t^{3s_j/4})\).
This choice can be made simultaneously for the finitely many groups and the two directions, by adding the nonnegative sums in (10), after dividing each by its own \(t^{3s_j/2}\).

Each nonzero group contains just one root.
To prove this, fix the direction and \(j\), and consider two roots of the same group at a common \(v\).
For small \(t\) the distance between the two values of \(Y_j\) is at least a positive constant depending on \(j\) times the distance between the two values of \(Y_1\).
Indeed the polynomial in the first scaled coordinate that produces \(Y_j\) at \(v=0\) is the power \(s_j/s\), with nonzero derivative at \(c\).
Its divided difference on two inputs tending to \(c\) tends to that derivative.
The discriminant of the scaled monic equation is a nonzero polynomial in \(v\), and its absolute value is at least \(c' t^L\) near zero for some integer \(L\ge0\).
The other root distances are bounded, so any two distinct first scaled roots are separated by at least \(c''t^{L/2}\).
Choose one fixed \(j\) with \(3s_j/4>L/2\).
The simultaneous small deviation at that \(j\) contradicts this lower bound if the group has two roots.
For sufficiently small nonzero \(v\) there are no repeated roots because the discriminant is nonzero there.
This proves the assertion.

<a id="comparison"></a>
## The coefficient contributed by the initial trace

Since the group is simple, the contour argument gives a convergent power series for each \(Y_j\) on this branch at \(v=0\).
The estimate (10) gives
\[
                       Y_j=c_j+O(t^{3s_j/4})
\]
everywhere near zero for fixed \(j\), since a first nonzero term of lower order would violate the squared mean estimate.
Write \(d=d_1\) in the chosen direction, with \(d=2\) if it is terminal at the first step.
At the next step
\[
      Y_3=Y_2^{d_2}+O(t^{3s_2/2}),
\]
since \(C_{d_2}\) has no term of degree \(d_2-1\), and \(s_1\le s_2/2\).
Here only fixed degrees occur.
Using \(3s_3/4\ge 3s_2/2\) and the nonzero derivative of the power at \(c^d\), we have \(Y_2=c^d+O(t^{3ds/2})\).

Let \(\delta=1\) at a genuine first step and \(\delta=0\) otherwise, taking \(a_1=0\) when the step is artificial.
Then
\[
   \boxed{\quad Y_1=c+c^{-1}v^{2s}
           +\frac{\delta(x+a_1)}{d c^{d-1}}v^{ds}
           +o(t^{ds}).\quad}                                        \tag{11}
\]
Indeed the polynomial \(P_v(U)=v^{ds}C_d(v^{-s}U)\) takes the exact value \(c^d+c^{-d}v^{2ds}\) at \(U=c+c^{-1}v^{2s}\).
Its value at \(Y_1\) is \(Y_2+\delta(x+a_1)v^{ds}\).
The divided difference tends to \(d c^{d-1}\), so the argument difference is \(O(t^{ds-s_0})\).
The divided difference thus differs from \(d c^{d-1}\) by \(O(t^{2s}+t^{ds-s_0})\).
Since \(s_0\le s/2\), division yields the stated error even in degree two.

If \(q>E\), take a nonzero leading value in either direction.
The paired value is its negative by the scaled sum
\[
             v^s S=v^{s-bE}-a_0v^s+v^{s+bE}.
\]
Applying (11) in both directions gives a sum \(O(t^{3s/2})\), contradicting the term of order \(s-bE\).
Hence \(q=E\).
From here take \(b=1,\ s=E\), since no fractional exponents are needed.
The results about the scaled roots apply with that choice.

For each root the paired leading values now sum to one.
Suppose both are nonzero.
They have modulus one, so they are \(c,c'=\exp(\pm i\pi/3)\) in some order.
The first two terms of (11) add to \(1+v^{2s}\).
At least one first step is genuine, and let \(d\) be the smallest of the genuine first degrees in the two directions.
The scaled sum must be \(1-a_0v^s+v^{2s}\).
Thus \(a_0=0\).
Look at the corrections in (11) at order \(ds-s_0\).
In the first case \(x=v^{-1}+v\), and the coefficient at that order is \(c^{1-d}/d\) for the corresponding direction using its own leading value.
In the second case \(x=u+u^{-1}\), and at order \(ds\) this is the coefficient of \(u\) in the correction.
Comparison as a Laurent polynomial in \(u\) is legitimate since the two possible leading values occur as roots of the limiting monic equation.
If one occurs for infinitely many \(u\), it is a root identically, and then the argument applies at every generic \(u\).
If it occurs only at finitely many values, exclude them.
The coefficient cannot vanish for a single contributing direction.
For two contributing directions the sum has numerator \(2\cos((1-d)\pi/3)\), which never vanishes for integral \(d\).
An artificial first step has exactly zero correction to the required order, even when \(d>2\).
For this last assertion take the same proof with any fixed later \(j\), since \(X_j=C_{2^{j-1}}(X_1)\) on that direction.
The estimate on \(Y_j-c_j\) then forces \(Y_1-(c+c^{-1}v^{2s})=O(t^{3s_j/4})\) by division with the nonzero derivative of the corresponding power at \(c\).
We have excluded paired nonzero leading values.

Thus every root has leading value one in one direction and zero in the other.
If some genuine direction has leading value one, its scaled monic equation has limiting polynomial \(U^{r-1}(U-1)\) because the nonzero group is simple.
In the second case we may again assume this for all generic \(u\), by the same polynomial identity argument.
Its coefficients before the limit lie in \(\mathbb Z[v]\) or \(\mathbb Z[u^{\pm1},v]\).
The series of the root at one must have coefficients in \(\mathbb Z\) or \(\mathbb Z[u^{\pm1}]\), respectively.
Indeed at every positive order the new coefficient occurs with multiplier the derivative at one of \(U^{r-1}(U-1)\), which is one, and all other contributions are polynomials with integer coefficients in earlier terms.
In the first case (11) forces coefficient \(1/d\) at \(ds-1\), after subtracting \(1+v^{2s}\).
In the second case it forces coefficient \(1/d\) at \(u v^{ds}\) after the same subtraction.
Both contradict integrality.

A first terminal position is therefore necessary and every root has its nonzero leading value on that direction alone.
By simplicity \(r=1\).
The neighbor in the terminal direction is an integral Laurent polynomial in the base, of highest \(w\) exponent \(E\) with coefficient one.
For any fixed remaining unit parameter, this polynomial is real on the \(w\)-circle with values in \([-2,2]\).
By Fourier coefficients its lowest term is \(w^{-E}\).
Its difference from \(w^E+w^{-E}\) has frequencies of absolute value below \(E\).
At the \(2E\) points \(w=\exp(\pi i j/E)\) this difference multiplied by \((-1)^j\) is nonpositive.
The sum vanishes by the geometric progressions for its frequencies.
It follows that the difference vanishes at all those points, hence identically by the degree bound after multiplying by \(w^{E-1}\).
The identity on the torus gives equality of the Laurent polynomials by orthogonality.
This proves the restriction following (8).
<a id="conclusion"></a>
## Returning to the selected vertex

Apply the restriction following (8) to the monic equation from (7) and the steps in (5).
The common bound and the terminal values on the entire torus follow from the limit set property proved in [C1021 v3](Yin_C_G1021_v3.md#monic) and the original bounds on that set.
It follows that one neighbor is terminal at its first step and its polynomial value equals \(T(w^E)\) identically on the equation.
Thus on the actual subsequence the corresponding lift is \(z_0^{d_0}\) or \(z_0^{-d_0}\).
This nontorsion lift has the same height ratio and strictly larger \(H\), contradicting our choice for (2).
For (3) all steps are genuine and the required terminal position is impossible.
These contradictions prove the uniform ratio and the stated bounded degree height gap.

Finally each nontorsion lift is a unit of degree \(e>1\).
Use [Dim19, Theorem 1 at the recorded statement scope](../audits/literature/Smy08/Yin_U001.md#smy08-house) to get \(e H(z_i)\ge(\log 2)/4\).
This proves the second inequality of (2) and the assertion for each factor of each coordinate lift.
The proof gives no effective values for the constants.
It uses additive coupling on both sides at every vertex.
It gives no reduction of arbitrary reciprocal polynomials to these equations and no assertion for unrestricted product or mixed couplings.

## Assessment history

### Decision additive-cycles

| Field | Value |
| --- | --- |
| date | 2027-01-01T03:24 |
| status | proved |
| reason | I accept (1) through (3) after R3145 and R3146. The normalized powers at the selected vertex give the required small base even when its degree tends to infinity. The monic equation covers every branch over the whole torus. The coefficient from each genuine first step survives comparison at infinity, including degree two and both choices at a tie. The only possible terminal neighbor would have the same height ratio and larger maximum. The uniformity over all periods and powers concerns additive coupling and bounded integral constants. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C1021 v4](#statement) | A positive height to maximum ratio and total measure gap at each nontorsion lift, with an absolute height gap when the degrees are bounded. |
| argument | [Choice of vertex](#base) | Monic reduction, bounded powers and the small base tuple. |
| argument | [Limits of the equations](#stops) | Termination at growing exponents and the case with both neighbors terminal. |
| argument | [Products in variable bases](#digits) | Monic integral tests for every degree with polynomial norm and support bounds. |
| argument | [Coefficient determinant](#elimination) | The strict norm loss and its normalization by the leading Laurent coefficient. |
| argument | [Complete fibers](#branches) | Restrictions for every branch of the selected integral equation. |
| argument | [Expansion at infinity](#infinity) | Scaling, a bounded disk and the contraction estimate along both directions. |
| argument | [Leading values](#unit) | Modulus one for every nonzero value and simplicity of its group. |
| argument | [First correction](#comparison) | Exclusion by the first coefficient contributed by the central trace and determination of the terminal value. |
| argument | [Transfer to the cycle](#conclusion) | The larger maximum or impossibility of a terminal position and the passage to total measure. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#mahler-measure) | The total logarithmic measure. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#root-formula-scope) | The one variable integral formula. |
| dependency | [Smy08](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization) | The height identity and Kronecker criterion for units. |
| dependency | [C1021 v1](Yin_C_G1021_v1.md#basis) | Monic reduction and evaluation at solutions. |
| dependency | [Mil22](../audits/literature/Mil22/readme.md#finite-splitting-field) | The action on embeddings in the common field. |
| dependency | [C1021 v1](Yin_C_G1021_v1.md#height) | Taking powers and multiplication by torsion. |
| dependency | [Bil97](../audits/literature/Bil97/Yin_U001.md#strict-small-points-and-orbit-measures) | The small tuple convention. |
| dependency | [Bil97](../audits/literature/Bil97/Yin_U001.md#torus-bogomolov-complement) | The fixed relation and torsion translate argument. |
| dependency | [C853 v1](Yin_C_G0853_v1.md#1-character-blocks-on-a-torsion-translate) | The elementary character expansion checked directly in both reviews. |
| dependency | [C1021 v3](Yin_C_G1021_v3.md#statement) | The hypotheses on tests and the fixed monic relation. |
| dependency | [Mat96](../audits/literature/Mat96/Yin_U001.md#mat96-normalized-confluent-interface) | The power determinant with distinct nodes. |
| dependency | [Sha23](../audits/literature/Sha23/Yin_U001.md#rouche-disk) | Continuity of root groups. |
| dependency | [Mil22](../audits/literature/Mil22/readme.md#symmetric) | Symmetric polynomials in the roots. |
| dependency | [Sha23](../audits/literature/Sha23/readme.md#polynomials) | Analytic polynomial estimates. |
| dependency | [C1020 v4](Yin_C_G1020_v4.md#motion) | Contour calculation on a separated group. |
| dependency | [C1021 v3](Yin_C_G1021_v3.md#monic) | Every root over every torus parameter. |
| dependency | [Smy08](../audits/literature/Smy08/Yin_U001.md#smy08-house) | The lower bound from Dim19 at the stated source scope. |
| support | [C1021 v1](Yin_C_G1021_v1.md#characters) | The earlier argument with growing degrees. |
| review | [R3145](../audits/reviews/Yin_R_G3145_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |
| review | [R3146](../audits/reviews/Yin_R_G3146_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |

## Current assessment

[Selected decision](#decision-additive-cycles)
