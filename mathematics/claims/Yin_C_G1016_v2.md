---
author: Yin
---

# A lower bound for complete norms from the first terms of a derivative resultant

<a id="origin"></a>
## Using a parameter circle at a smaller radius

On 31 December 2026 UTC I tested [the degree loss in the complete norm](../strategies/Yin_S_G0080.md#test) for [Sheng Yin's continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) of the [common problem](../tasks/Yin_T_G0002_v1.md#contract).
The question is whether increasing the output widths can make the complete primitive norm small.
I use the [annular calculation for a quotient](Yin_C_G0904_v290.md#annulus) on a family nonlinear in the parameter.
A derivative in the output variable can be changed by a scalar multiple of the polynomial without changing its values at the moving roots.
I choose a different scalar at each moving root and estimate the resulting polynomial by varying the parameter on its circle.
The first coefficient of one resultant pays for the derivative scale.
A second resultant detects the variation contributed by the initial polynomial in the parameter.

<a id="statement"></a>
## A test allowing arbitrary later exponents

Let \(P\in\mathbb Z[T]\) be monic irreducible reciprocal with constant term one, degree \(d\ge2\), roots \(\alpha_1,\ldots,\alpha_d\) and total logarithmic Mahler measure \(\mu=m(P)\le1\).
We allow \(\mu=0\).
Use natural logarithms and probability Haar measure on every circle of integration.
Take a primitive integer polynomial of positive parameter degree \(r<d\),
\[
                F(T,X,Y)=\sum_{j\ge0} f_j(T,Y) X^j,\qquad
                \deg_T F=r .
\]
Here \(Y\) is any finite tuple of further variables, possibly absent.
We allow Laurent exponents in \(Y\) and nonnegative exponents in \(T,X\).
Require \(f_0\) to have at least two distinct \(T\)-exponents.
In particular \(f_0\ne0\).
Form
\[
            D=\prod_{i=1}^d F(\alpha_i,X,Y),\qquad
            D_0=D/\operatorname{cont}(D)
\]
with positive integer content, the greatest common divisor of all coefficients in absolute value.
The product is nonzero and integral since \(r<d\) and the coefficient expressions are integral in the roots and invariant under all field automorphisms.
We use the [finite splitting field facts](../audits/literature/Mil22/readme.md#finite-splitting-field) and that a rational algebraic integer is integral.

Write \(\partial=X\partial_X\) and take the resultant with formal degrees \(r,r\).
Assume
\[
 W(X,Y)=\operatorname{Res}_T(F,\partial F)
                =X^M W_0(Y)+O(X^{M+1}),\qquad W_0\ne0 .
\]
Define
\[
       J=M/r,\qquad L_*=\max(0,\log J-m(W_0)/r),\qquad
       \ell=\log(2d).
\]
Here \(M\ge r\) by homogeneity in the second polynomial, so \(J\ge1\).
Then with absolute \(c,C>0\),
\[
    \boxed{\qquad
      \frac{m(D_0)}d\ \ge\
           \frac{c}{r}-
           C r\sqrt{\frac{\ell(r+\ell+L_*)}{d}} .
      \qquad}                                                       \tag{1}
\]
In particular \(m(D_0)\gg d/r\) along sequences with
\(r^4\ell(r+\ell+L_*)=o(d)\).
No irreducibility condition is imposed on \(F\) or on its specializations.

One sufficient condition for \(L_*=0\) is that for some \(k\ge1\) every \(f_j\) with \(j<k\) is proportional to \(f_0\) over \(\mathbb Q(Y)\), and
\[
                       \operatorname{Res}_T(f_0,f_k)\ne0             \tag{2}
\]
with formal degrees \(r,r\).
In this case no output width enters the estimate.
In particular on [shrinking strict records](Yin_C_G0933_v35.md#records) this excludes a small complete primitive norm for all \(r=O(1/\mu)\) under the proportionality for every \(j<k\), the nonvanishing (2) and the condition on \(f_0\).
Indeed \(\mu=d h(\alpha_i)\gg (\log(2d))^{-3}\) by [Vou96, Corollary 2](../audits/literature/Vou96/Yin_U001.md#height) in the [absolute height convention](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization).

<a id="two"></a>
## The two integer resultants

Use the [integral and integrability convention](../audits/literature/Den09/Yin_U001.md#mahler-measure), the [root formula](../audits/literature/Den09/Yin_U001.md#root-formula-scope) from [Hay59, pp. 3–4, (1.2)](../audits/literature/Hay59/Yin_U001.md#hay59-u001), and [Tao11, Theorem 1.7.15](../audits/literature/Tao11/Yin_U001.md#fubini) for both orders of integration of nonnegative functions, separating the two parts of an integrable function.
These conventions apply also after rescaling a variable by a fixed positive radius.
A nonzero Laurent polynomial has null zero set on a product of circles by induction using its coefficients.
Evaluation of a logarithm on this null set does not affect the integral.
The measure of a nonzero integral Laurent polynomial is nonnegative by successively taking a leading coefficient in the one-variable formula.

For polynomials \(A,B\) in \(T\) use the determinant of their \(r\) shifts each, in degrees \(0,\ldots,2r-1\).
Take the sign of this resultant to agree with the [leading coefficient formula](Yin_C_G0954_v1.md#comparison)
\[
              \operatorname{Res}_T(A,B)=a^r\prod_{\beta} B(\beta)
\]
when \(A\) has degree \(r\), leading coefficient \(a\) and roots \(\beta\) with multiplicity.
Adding a scalar multiple of the first polynomial to the second does not change the determinant.
To check the assertion after (2), put \(f_j=b_j f_0\) for \(0\le j<k\) and \(B_0(X)=\sum_{j<k}b_j X^j\), with \(b_0=1\).
Subtract \((\partial B_0/B_0) F\) from \(\partial F\) over the formal series field.
The result starts with \(k f_k X^k\).
This gives \(M=r k\) and \(W_0=k^r\operatorname{Res}_T(f_0,f_k)\).
Since the latter resultant is a nonzero Laurent polynomial over the integers, \(m(W_0)\ge r\log k\).

Now take two copies sharing the same \(Y\), with \(X\) and \(X'\) independent, and set
\[
                S=\operatorname{Res}_T(F(T,X,Y),F(T,X',Y)).
\]
Under \(X'=(1+w)X\) the coefficient of \(w^r\) in \(S\) is \(W\), by the same subtraction and homogeneity.
Thus \(S\ne0\), and its lowest total degree \(N\) in \(X,X'\) satisfies \(N\le M\).
In that homogeneous part choose the lowest \(X\)-power, and in its coefficient choose a lexicographic extreme term in \(Y\), with nonzero integer coefficient \(\Delta\).
For \(s\ge0\), use
\[
 H(s)=m(F(T,e^{-s}X,Y)),\qquad
 S_s=S(e^{-s}X,e^{-s}X',Y).
\]
This \(H\) is nonincreasing by Jensen in \(X\), with \(H(s)\ge m(f_0)\ge0\).
Using an additional common rotation of \(X,X'\) and Jensen at its constant term after removing the initial monomial gives
\[
                 \log|\Delta|-sN\le m(S_s)\le 2rH(s).              \tag{3}
\]
Indeed the lower bound follows by continuing with the lowest \(X\)-power and then the extreme \(Y\)-terms.
For the upper bound apply [the independent pair calculation](Yin_C_G0345_v331.md#energy) at each fixed \(Y\).
We spell out the stronger form needed below.

<a id="variation"></a>
## Detecting the initial polynomial by a Fourier coefficient

Let \(V_s(T,Y)\) be the mean in \(X\) of \(\log|F(T,e^{-s}X,Y)|\).
For \(k\ge1\) use the Fourier coefficient in \(T\) given by integration against \(T^k\).
Then
\[
           4k\,\mathbb E_Y|\widehat V_s(k,Y)|^2
                             \le 2rH(s)-m(S_s).                      \tag{4}
\]
To see this take a typical fixed \(Y\) and a typical \(X\).
Let \(A(T)=F(T,e^{-s}X,Y)\) have roots \(\beta\).
For \(\beta\in\mathbb C\) set \(b(\beta)=\max(1,|\beta|)\), \(w(\beta)=\beta/b(\beta)^2\).
The one-variable Fourier formula for the [centered logarithm](Yin_C_G0345_v331.md#logarithms) gives
\[
       \widehat V_s(k,Y)=-\frac1{2k}
                           \mathbb E_X\sum_\beta w(\beta)^k .
\]
This follows from the power series for each factor after reflecting the exterior roots.
The circle case follows by taking the radius to one from below in the logarithm series.
For the passage in the integral, \(|1-t e^{i\theta}|\ge\sqrt t\,|1-e^{i\theta}|\) for \(0<t<1\), and the dominating logarithmic singularity is integrable.

For the other polynomial \(A'\) defined with \(X'\), use roots \(\gamma\).
The reflected pair inequality
\[
               |1-w(\beta)\overline{w(\gamma)}|
                   \ge \frac{|\beta-\gamma|}{b(\beta)b(\gamma)}
\]
is an equality when the moduli are on opposite sides of one.
For two points inside the circle use
\(|1-u\overline v|^2-|u-v|^2=(1-|u|^2)(1-|v|^2)\), and for two outside use the same identity after reflection.
For \(0<t<1,\ |v|\le1\) one has \(|1-tv|^2\ge t|1-v|^2\).
Consequently the sum over \(\beta,\gamma\) of
\(-\log|1-tw(\beta)\overline{w(\gamma)}|\) is at most
\[
       r m_T(A)+ r m_T(A') -\log|S_s|-\frac{r^2}{2}\log t .
\]
The two leading coefficients enter through the resultant formula, including both factors \(b(\cdot)\).
By the absolutely convergent logarithm series, after averaging in \(X,X'\) the left side becomes
\[
      \sum_{j\ge1}\frac{t^j}{j}
              \left|\mathbb E_X\sum_\beta w(\beta)^j\right|^2 .
\]
Keeping one term, integrating in \(Y\) and letting \(t\) tend to one proves (4) and the upper bound in (3).
All estimates are off null sets, with bounded reflected moments and integrable logarithms in the upper bound.

We claim that at
\[
                s_0=\frac1{1000 r^2 J},\qquad
                  H(s_0)\ge\frac1{1000 r}.                          \tag{5}
\]
Let \(f_0=\sum_j a_j(Y)T^j\), with highest power \(b\) and next highest \(b-k\).
For each \(Y\) off the exceptional sets put
\[
          L(T,Y)=\log|f_0(T,Y)|,\qquad
          U(Y)=m_T(f_0)-\log|a_b(Y)|\ge0 .
\]
Then \(\mathbb E_Y U\le m(f_0)\le H(s)\).
The \(k\)-th power sum of the \(T\)-roots of \(f_0\) equals \(-k a_{b-k}/a_b\), by the first nonconstant term of the logarithm of the reversed polynomial divided by \(a_b\).
As \(U\) sums the positive logarithms of the root moduli, replacing these roots by their reflections changes this power sum by at most \(2kU e^{kU}\).
Indeed a root with positive log modulus \(v\) costs \(e^{kv}-e^{-kv}\le 2kv e^{kv}\).
The Fourier formula therefore gives
\[
       |a_{b-k}/a_b|\le e^{kU}\bigl(2|\widehat L(k,Y)|+2U\bigr).
\]
The mean logarithm of the left side is at least \(-H(s)\) since \(m(a_{b-k})\ge0\) and \(m(a_b)\le m(f_0)\).
Taking logs, averaging and using concavity yields
\[
             \mathbb E_Y|\widehat L(k,Y)|
                    \ge \tfrac12\exp(-(k+1)H(s))-H(s).
\]
By Jensen in \(X\), \(V_s\ge L\), with mean difference \(H(s)-m(f_0)\le H(s)\).
Thus \(\mathbb E_Y|\widehat V_s(k,Y)|\ge \tfrac12\exp(-(k+1)H(s))-2H(s)\).
If \(H(s_0)<1/(1000r)\) this exceeds \(1/4\).
But (3) and (4) give \(4k\mathbb E_Y|\widehat V_{s_0}(k,Y)|^2\le2rH(s_0)+s_0 N\le3/1000\), a contradiction by Cauchy–Schwarz.
This proves (5).

<a id="content"></a>
## A finite bound using the first homogeneous part

Let \(c_D=\operatorname{cont}(D)\) and \(\Delta_P=|\operatorname{disc}P|\).
Then
\[
              \log c_D\ll r\bigl(\log|\Delta|
                       +\sqrt{\log|\Delta|\log\Delta_P}\bigr).       \tag{6}
\]
In a splitting field use the [integer order convention](Yin_C_G0933_v4.md#statement), the [change of field formulas](Yin_C_G0933_v4.md#weights), the [normalization of BGH21, §2, p. 4](../audits/literature/BGH21/Yin_U001.md#normalization) and [Gauss norms](Yin_C_G0904_v290.md#finite).
For each rational prime \(p\) fix one extending valuation \(v\) normalized by \(v(p)=1\).
Let \(t_i\ge0\) be the minimum valuation of the coefficients of \(F(\alpha_i,X,Y)\).
We have
\[
             v_p(c_D)=\sum_i t_i,\qquad t_i\le v_p(\Delta).
\]
For the first equality, rescale each factor by a coefficient of minimal valuation.
The reductions are nonzero and their product is nonzero over the residue field, proving additivity of these minima.
For the second, the adjugate of the resultant matrix expresses \(S\) as a polynomial combination of the two copies with integral Laurent coefficients.
Indeed take the row combination giving the determinant in the column of the constant monomial in \(T\) and zero in the other columns.
Evaluate at \(T=\alpha_i\), which is integral.
Every coefficient of \(S\), including \(\Delta\), has valuation at least \(t_i\).

For \(y>0\) set \(B_y=\{i:t_i\ge y\}\), with cardinality \(b_y\).
For any \(r+1\) indices in this set the Vandermonde determinant on their roots has valuation at least \(y\).
In fact some coefficient of \(F\) as an output polynomial is an integer polynomial \(g(T)\) of degree at most \(r\) with one coefficient a \(p\)-unit by primitivity.
The Vandermonde matrix sends its coefficient column to values of valuation at least \(y\).
Apply the integral adjugate to obtain the assertion.
If \(b_y\ge r+1\), averaging the sum of pair valuations over these subsets gives
\[
            y\binom{b_y}{2}\le\binom{r+1}{2}
                         \sum_{i<j}v(\alpha_i-\alpha_j)
                   = \tfrac12\binom{r+1}{2}v_p(\Delta_P).
\]
Thus in all cases \(b_y\ll r(1+\sqrt{v_p(\Delta_P)/y})\).
Integrating up to \(v_p(\Delta)\), multiplying by \(\log p\), summing and using Cauchy–Schwarz gives (6).
In particular, for \(0<s\le1/J\), putting \(H_*=H(s/4)\) and using (3) gives
\[
       \log|\Delta|\le 2rH_*+r,\qquad
       \log c_D\ll r^2(1+H_*)+
                      r^{3/2}\sqrt{d\ell(1+H_*)}.                   \tag{7}
\]
We used \(\log\Delta_P\le d\log d+2(d-1)\mu\) by [the Vandermonde row estimate](Yin_C_G0904_v290.md#energy).

<a id="annulus"></a>
## Comparing derivatives at the record and on the parameter circle

Take \(0<s\le1/J\) and use \(\mathbb E_s\) for the mean over \(Y\) on its torus, the uniform angle of \(z\), and the uniform radius in \([e^{-s},e^{-s/2}]\).
We use \(z\) for a value of \(X\).
Set
\[
           A(T)=F(T,z,Y),\qquad h=m_T(A),\qquad
           D_t=\frac{\partial F(t,z,Y)}{F(t,z,Y)} .
\]
The ratio is taken off null sets.
For \(t=\alpha_i\), the constant in \(X\) is nonzero for almost every \(Y\) by \(r<d\).
The same holds almost everywhere for \(t\) on the circle, where the integral below uses Haar probability \(d\nu(t)\).
Define
\[
        K_1=\sum_{i=1}^d\int_{|t|=1}|D_t-D_{\alpha_i}|\,d\nu(t).
\]
We have
\[
                       \mathbb E_s K_1\ll d(r+H_*)/s.               \tag{8}
\]

Here is the application of the [annular logarithmic derivative estimate](Yin_C_G0904_v290.md#annulus), which follows the [differentiated Poisson–Jensen argument](Yin_C_G0345_v901.md#annulus).
For fixed \(Y,t,i\) write \(Q_1(X)=F(t,X,Y)\) and \(Q_2(X)=F(\alpha_i,X,Y)\).
We may assume both constant terms are nonzero.
Let \(h_\rho(Y)\) be the mean in the \(X\)-angle of \(m_T(F(T,\rho X,Y))\).
For \(a=t,\alpha_i\),
\[
     \log|F(a,X,Y)|\le m_T(F(T,X,Y))+r\log 2+r
\]
at nonexceptional \(X\), since \(|\alpha_i|\le e^\mu\) and the root formula bounds each factor by \(2\max(1,|a|)\) times its larger root modulus or one.
Take \(\rho\) between \(e^{-s/3}\) and \(e^{-s/4}\) avoiding all zero radii of the two polynomials and put
\[
       B_j=h_{e^{-s/4}}(Y)+2r-\log|Q_j(0)|,\qquad j=1,2 .
\]
By monotonicity \(h_\rho(Y)\le h_{e^{-s/4}}(Y)\).
Jensen and the common pointwise upper bound show that \(B_j\ge0\), that the integral of the absolute logarithm of \(|Q_1/Q_2|\) on radius \(\rho\) is at most \(B_1+B_2\), and that the sum of \(\log(\rho/|a|)\) over their zeros \(|a|<\rho\) with multiplicity is at most \(B_1+B_2\).
For the absolute logarithm subtract each logarithm from the same pointwise upper bound with \(2r\) in place of \(r\log 2+r\), and add the two nonnegative differences.

These are precisely the two inputs in the cited annular calculation after rescaling by \(\rho\).
There is no zero or pole at the origin.
The differentiated analytic Poisson integral costs at most \(12(B_1+B_2)/s\) in the mean absolute Euler derivative of the logarithm.
The individual Blaschke terms for a zero or pole \(a\) cost at most \(1400\log(\rho/|a|)/s\) on these radii and angles.
Thus the mean of \(|D_t-D_{\alpha_i}|\) there is \(O((1+B_1+B_2)/s)\).
The bound is independent of the chosen intermediate radius.
The joint mean of \(\log|Q_1(0)|\) is \(m(f_0)\ge0\).
For \(Q_2\) take the mean also over \(i\), giving the measure divided by \(d\) of the nonzero integer product \(\prod_i f_0(\alpha_i,Y)\), again nonnegative.
All boundary means are integrable by the preceding logarithm conventions.
Averaging and summing proves (8).

<a id="contact"></a>
## A separate subtraction for each moving root

At almost every \(z,Y\) the polynomial \(A\) has degree \(r\), leading coefficient \(a_r\), and \(W(z,Y)\ne0\).
Write
\[
         w_\beta=\begin{cases}
           \beta & |\beta|\le1,\\
           1/\beta & |\beta|>1 ,
         \end{cases}
 \qquad  M_\beta=\max_i\log^+\frac1{|w_\beta-\alpha_i|}
\]
for each root \(\beta\) with multiplicity.
Here the exterior point is inverted without conjugation, using reciprocity of \(P\).
The distance is nonzero off the zero set of \(D\).

For every \(i\) put \(Q_i(T)=\partial F(T,z,Y)-D_{\alpha_i}A(T)\).
It vanishes at \(\alpha_i\) and at \(\beta\) has value \(\partial F(\beta,z,Y)\).
Every coefficient of \(Q_i\) has modulus at most
\[
       \int |A(t)|\,|D_t-D_{\alpha_i}|\,d\nu(t)
                        \le 2^r e^h K_1 .                           \tag{9}
\]
Indeed the coefficients are obtained by Fourier integration and \(|A(t)|\le 2^r e^h\) on the circle.
Take an index \(i\) attaining the least distance in \(M_\beta\).
For an interior root use \(Q_i\) itself.
For an exterior root take the index of \(\alpha_i^{-1}\) and reverse that \(Q\) in degree \(r\).
This polynomial vanishes at \(\alpha_i\) and its value at \(w_\beta\) has modulus \(|\partial F(\beta,z,Y)|/b(\beta)^r\).
In both cases the derivative in \(T\) on the disk of radius \(e\) is bounded by \(e^{C r}e^h K_1\) by (9) and the sum of the \(r\) differentiated terms.
Estimating the difference along the segment, or the value itself for distance at least one, gives
\[
         \frac{|\partial F(\beta,z,Y)|}{b(\beta)^r}
                    \le e^{Cr+h} K_1 e^{-M_\beta}.
\]
The choice of subtraction may depend on \(\beta\), since it never changes the value of the second polynomial in the resultant at that root.
Multiplying over all \(\beta\), using \(\log|a_r|+\sum_\beta\log b(\beta)=h\), gives
\[
         \sum_\beta M_\beta
              \le C r^2+2rh+r\log(J+K_1)-\log|W(z,Y)|.
\]
Now \(\mathbb E_s h\le H_*\) and
\(\mathbb E_s\log|W|\ge m(W_0)-Ms\) by Jensen.
The logarithmic means are finite on the annulus, for example by using a uniform upper bound and integrating the lower bound on each circular mean from the first nonzero coefficient.
By (8), concavity and \(Js\le1\),
\[
 \begin{split}
 \mathbb E_s\sum_\beta M_\beta
 &\le C r^2+2rH_*+r L_*+r+
           r\log\left(1+\frac{C d(r+H_*)}{Js}\right)\\
 &\ll r\bigl(r+\ell+L_*+\log(1/(Js))+H_*\bigr).
 \end{split}                                                        \tag{10}
\]
All dependence on the output exponents in this bound is through \(J,L_*\) and the choice of radius.

<a id="comparison"></a>
## Comparing the integral of the norm at two radii

For each root put \(e_\beta=-\log|P(w_\beta)|\).
By the root formula for \(A\) and reciprocity of \(P\),
\[
                  d h-\log|D(z,Y)|=\sum_\beta e_\beta.
\]
Use [C904 v290, (4)](Yin_C_G0904_v290.md#energy) at \(w_\beta\).
Its hypotheses on the polynomial are monicity, integral irreducibility, constant one, reciprocity, degree \(d\ge2\) and bounded measure, as assumed here.
With \(B_0=d(\log(4d)+2\mu+1)\), that bound reads
\[
 |e_\beta|\le\mu+3/4+
   \sqrt{(B_0-\log\Delta_P+|e_\beta|)
                   (\log(4d)+1/(2d)+M_\beta)} .
\]
In particular
\[
 |e_\beta|\ll \ell+M_\beta+\sqrt{d\ell(\ell+M_\beta)}
\]
by separating the term with \(|e_\beta|\) under the square root and absorbing half the left hand side.
Put
\[
       B_s=r+\ell+L_*+\log(1/(Js)),\qquad V_s^*=B_s+H_* .
\]
Taking the mean over the roots and the annulus and using (10) gives
\[
        \mathbb E_s|d h-\log|D(z,Y)||\ll
                   r V_s^*+r\sqrt{d\ell V_s^*}.                    \tag{11}
\]

On this annulus \(\mathbb E_s h\ge H(s)\) and \(\mathbb E_s\log|D|\le m(D)\) by monotonicity on each polynomial.
From (7) and (11) we obtain
\[
 H(s)\le \frac{m(D_0)}d+
 C\left(\frac{r^2(1+H_*)+rV_s^*}{d}
     +r^{3/2}\sqrt{\frac{\ell(1+H_*)}{d}}
     +r\sqrt{\frac{\ell V_s^*}{d}}\right).                           \tag{12}
\]
Suppose \(d\ge C_1 r^2\) with \(C_1\) sufficiently large and absolute.
Defining \(E_s=r\sqrt{\ell B_s/d}\), we have
\[
                  H(s)\le \frac{m(D_0)}d+
                         \tfrac12 H(s/4)+ C(E_s+E_s^2).             \tag{13}
\]
Indeed the linear terms in \(H_*\) in (12) can be bounded by \(H_*/4\).
The terms proportional to \(\sqrt{H_*}\) cost at most \(H_*/4+O(r^3\ell/d)\) by the square inequality.
Since \(B_s\ge r\), the latter error is \(O(E_s^2)\).
The remaining terms are \(O(E_s+E_s^2)\).

Iterate (13) at \(s=s_0/4^j\), \(j\ge0\), as in [the linear case](Yin_C_G0904_v290.md#iteration).
The remaining term tends to zero since it is at most \(2^{-j}H(0)\) for each fixed polynomial after \(j\) steps.
Since \(B_{s_0/4^j}=B_{s_0}+j\log 4\), the weighted sums with weights \(2^{-j}\) converge and
\[
              H(s_0)\le 2m(D_0)/d+C(E_{s_0}+E_{s_0}^2).
\]
Here \(B_{s_0}=r+\ell+L_*+\log(1000r^2)\ll r+\ell+L_*\).
For \(E_{s_0}\le1\) use (5) to get (1).
If \(E_{s_0}>1\) or \(d<C_1 r^2\), the error in (1) with a sufficiently large absolute constant already dominates \(c/r\), and \(m(D_0)\ge0\).
This completes the proof.

<a id="limits"></a>
## A test of the initial conditions

For any \(r\ge1,\ k\ge1\) and any \(n>k\) consider
\[
                       F=1+T^r+ X^k+X^n Y .
\]
Here (2) holds with \(f_k=1\) and \(f_0=1+T^r\) using the formal degrees.
The output width in \(X\) can be arbitrarily large, and replacing \(Y\) by a positive power gives the same test.
If instead \(F=1+T X^k\), the first row is a monomial in \(T\).
For this example the product over the conjugates is \(P(-X^k)\) by reciprocity, with measure \(\mu\), although the resultant condition (2) holds with \(r=1\).
Thus the use of a nonconstant Fourier coefficient from \(f_0\) in (5) has a genuine restriction.

The argument leaves open a general lower bound for genuinely mixed outputs in which the initial polynomial is a single power of \(T\) times a coefficient, or the order of the first term of \(W\) is large compared to the size of that coefficient in \(W\).
It does not realize a small norm or a parameter disk on an arbitrary shrinking record.

## Assessment history

### Decision initial-resultant

| Field | Value |
| --- | --- |
| date | 2026-12-31T10:09 |
| status | proved |
| reason | I adopt (1), the sufficient initial conditions including the proportionality before (2), the application to records and the examples after R3097 and R3098. I checked the two formal resultants, the Fourier coefficient of the initial polynomial, the finite depth bound by interpolation, the separate subtraction for each moving root and the summation over radii. I corrected the valuation locator and made the proportionality explicit at the record application before this decision. Both reviewers checked the two digests and confirmed their findings. A single power of the parameter in the first coefficient is outside the lower bound. The general estimate keeps the loss from the first resultant coefficient. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C1016 v2](#statement) | A complete product after content removal has an explicit lower bound controlled by the initial derivative resultant and a nonmonomial initial polynomial in the parameter. For the stated first nonproportional row and nonzero formal resultant no output width enters the estimate. |
| argument | [Resultants](#two) | Comparison of the initial degrees and coefficient bounds. |
| argument | [First polynomial](#variation) | Independent copies and a nonconstant Fourier coefficient. |
| argument | [Finite correction](#content) | Interpolation at each depth and content bound. |
| argument | [Derivatives](#annulus) | Integration over the parameter and over radii. |
| argument | [Moving roots](#contact) | Choice of a separate multiple at each root. |
| argument | [Integral](#comparison) | Error bound and iteration to the first radius. |
| argument | [Scope](#limits) | Examples with arbitrary later terms and a monomial obstruction. |
| dependency | [Mil22](../audits/literature/Mil22/readme.md#finite-splitting-field) | Conjugates and rational integers. |
| dependency | [C933 v35](Yin_C_G0933_v35.md#records) | Strict records. |
| dependency | [Vou96](../audits/literature/Vou96/Yin_U001.md#height) | Measure versus degree. |
| dependency | [Smy08](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization) | Height normalization. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#mahler-measure) | Integral convention. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#root-formula-scope) | One-variable convention. |
| dependency | [Hay59](../audits/literature/Hay59/Yin_U001.md#hay59-u001) | Jensen formula. |
| dependency | [Tao11](../audits/literature/Tao11/Yin_U001.md#fubini) | Product integration. |
| dependency | [C954 v1](Yin_C_G0954_v1.md#comparison) | Formal degree convention. |
| dependency | [C345 v331](Yin_C_G0345_v331.md#energy) | Independent root pairs. |
| dependency | [C345 v331](Yin_C_G0345_v331.md#logarithms) | Fourier coefficients of the logarithm. |
| dependency | [C933 v4](Yin_C_G0933_v4.md#statement) | Integer ideal orders. |
| dependency | [C933 v4](Yin_C_G0933_v4.md#weights) | Extension of valuations. |
| dependency | [BGH21](../audits/literature/BGH21/Yin_U001.md#normalization) | Normalized valuation and residue degree. |
| dependency | [C904 v290](Yin_C_G0904_v290.md#finite) | Gauss norm. |
| dependency | [C904 v290](Yin_C_G0904_v290.md#energy) | Point estimate against the orbit and discriminant bound. |
| dependency | [C345 v901](Yin_C_G0345_v901.md#annulus) | Differentiated Poisson integral. |
| dependency | [C904 v290](Yin_C_G0904_v290.md#annulus) | Averaged derivative of a ratio on the annulus. |
| dependency | [C904 v290](Yin_C_G0904_v290.md#iteration) | Geometric iteration. |
| support | [R3097](../audits/reviews/Yin_R_G3097_v1.md#confirmed-inputs) | Verification after both clarifications. |
| support | [R3098](../audits/reviews/Yin_R_G3098_v1.md#confirmed-inputs) | Confirmation of the exact scope at the record application. |
| review | [R3097](../audits/reviews/Yin_R_G3097_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |
| review | [R3098](../audits/reviews/Yin_R_G3098_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |

## Current assessment

[Selected decision](#decision-initial-resultant)
