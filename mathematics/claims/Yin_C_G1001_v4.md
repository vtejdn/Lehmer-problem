---
author: Yin
---

# Detecting blocks by ordered quadratic sums and finding common characters at several lengths

<a id="origin"></a>
## Which information survives a change of order or length?

On 30 December 2026 UTC I proposed these tests as a strategy delegate for Sheng Yin and developed the proofs in a subsequent assignment under the [individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) of the [common Lehmer contract](../tasks/Yin_T_G0002_v1.md#contract).
The question in [S1](../strategies/Yin_S_G0001.md#ordered) is how to use the later coefficients in the division of a difference word by the minimal polynomial.
The [ordered statistic of C1001 v1](Yin_C_G1001_v1.md#statement) and the [localized characters of C1001 v2](Yin_C_G1001_v2.md#new) supply the inputs.
The [first differing coordinate in C1001 v3](Yin_C_G1001_v3.md#phase) gives an upper estimate and the [prediction bound](Yin_C_G1001_v3.md#test) remains open.
The checks of these earlier arguments are recorded in [R2876](../audits/reviews/Yin_R_G2876_v1.md#finding), [R2877](../audits/reviews/Yin_R_G2877_v1.md#finding) and [R2882](../audits/reviews/Yin_R_G2882_v1.md#finding), with the [v3 decision](Yin_C_G1001_v3.md#decision-conditional-predictions) retaining the scope of the upper estimate.

I compare two product orders with both word values fixed.
The resulting phases detect exact divisibility of a short block by the minimal polynomial.
I also ask how many of the same characters can satisfy both bounds of C1001 v2 as the length varies.
A conditional variance calculation identifies a quantitative question about the phases at the actual common letters.

<a id="statement"></a>
## Consecutive probes and common lengths

Take any sequence of monic irreducible reciprocal polynomials \(P(X)=\sum_{k=0}^d p_kX^k\) in \(\mathbb Z[X]\) with \(p_0=1\), \(d=2g\to\infty\) and \(0<\mu=m(P)\to0\).
Use natural logarithms and the [total logarithmic Mahler measure of Den09, arXiv v1, §1, pp. 1–2](../audits/literature/Den09/Yin_U001.md#mahler-measure),
\[
 m\left(a\prod_j(X-\gamma_j)\right)
 =\log|a|+\sum_j\log\max(1,|\gamma_j|),
 \qquad a\ne0,
\]
with multiplicities.
Fix a root \(\alpha\) of \(P\) and put
\[
 N=d^2,\quad \Delta=|\operatorname{disc}P|^{1/d},\quad
 \eta=\log(d/\Delta),\quad
 D=\big(|\operatorname{disc}P|\,|P(1)P(-1)|\big)^{1/(2d)},\quad
 \lambda=\sqrt{2/\pi}.
\]
Write \(t=\alpha+\alpha^{-1}\), \(\delta=\alpha-\alpha^{-1}\), \(P(X)=X^g S(X+X^{-1})\) and \(O=\mathbb Z[\alpha]\).
Use one \(\beta_i\) from each reciprocal pair and let \(t_i,\delta_i\) denote the corresponding values.

Use the [real space and lattices of C1001 v2](Yin_C_G1001_v2.md#coordinates).
The vectors of the space \(\mathcal V\) have coordinates \(\delta_i f_i\) with the \(f_i\) real at real traces and conjugate at conjugate traces.
Take the inner product \(\langle w,z\rangle=\Re\sum_i\overline{w_i}z_i\) and the lattices
\[
 \Lambda=\delta\mathbb Z[t],\qquad
 e_h=\sum_{k=1}^h p_{d-h+k}(\alpha^k-\alpha^{-k})\quad(1\le h\le g),
 \qquad \Lambda'=\Lambda+\mathbb Z e_g/2.
\]
The \(e_h\) form a basis of \(\Lambda\).
For \(w\) in its real dual lattice \(\Lambda^*\) put
\[
 a_h=\langle w,e_h\rangle,\qquad
 u_\ell=\langle w,\alpha^\ell-\alpha^{-\ell}\rangle\quad(\ell\in\mathbb Z).
\]
At a positive integer modulus \(m\) the character on \(\Lambda'/m\Lambda\) is \(\chi_{w,m}(z)=\exp(2\pi\mathrm i\langle w,z\rangle/m)\).
Its index is the class of \(a\) in
\[
 \mathcal A_m=(\mathbb Z/m\mathbb Z)^{g-1}\times(\mathbb Z/2m\mathbb Z).
\]
At even \(m\) it is new if some coordinate is odd.

For each length \(r\ge d\) take two independent uniform sign words \(x,y\) on \(0,\ldots,r-1\).
Identify the words with their polynomials in ascending powers and write
\[
 E(x)=x(\alpha),\quad R(x)=\sum_{j<i}x_jx_i\alpha^{i-j},
 \quad\mathcal E_r=\{E(x)=E(y)\},\quad Z_r=(R(x)-R(y))/4 .
\]
Write \(p(r)=\Pr(\mathcal E_r)\) and use \(\Pr_r,\mathbb E_r\) for the law conditional on \(\mathcal E_r\).
Under this law put \(W=(x-y)/2,\ U=(x+y)/2,\ J=\{j:W_j=0\}\).
Since \(W(\alpha)=0\), irreducibility and monic division give \(W/P\in\mathbb Z[X]\).
Let \(q_i\) be the coefficients of \(W/P\), extended by zero, and set
\[
 (v_j)_h=
 \begin{cases}
 q_{j-h}+q_{j-d+h}&1\le h<g,\\
 q_{j-g}&h=g
 \end{cases}
 \quad(j\in J).
\]
Then \(Z_r=\tfrac12\sum_{j\in J}U_j\sum_h(v_j)_he_h\in\Lambda'\) by [C1001 v2, (4)](Yin_C_G1001_v2.md#coordinates).
Write \(\|s\|_{\mathbb R/\mathbb Z}=\min_{k\in\mathbb Z}|s-k|\) and define
\[
 \phi_{m,r}(a)=\mathbb E_r\chi_{w,m}(Z_r)
   =\mathbb E_r\prod_{j\in J}\cos(\pi a\cdot v_j/m),\qquad
 B_{m,r}(a)=\frac{m^2}{r}\sum_{j\in J}
            \|a\cdot v_j/m\|_{\mathbb R/\mathbb Z}^2 .
\]
For \(b_\beta=\min(|\beta|,|\beta|^{-1})\) put
\[
 T_{r,\beta}=\sum_{i\ne j}\Pr_r(i,j\in J)b_\beta^{2|i-j|},
 \qquad K_r=\operatorname{diag}(T_{r,\beta_i}),\qquad
 L_r=(\det K_r)^{1/(2g)} .
\]
The sum uses ordered pairs of positions and the determinant is on \(\mathcal V\).
All weights are positive since identical words have positive conditional probability.

**Block divisibility.**
Fix \(0<c<1/2\).
Eventually for every positive integer \(m\) and every lift satisfying
\[
 0\ne w\in\Lambda^*,\qquad
       \|K_N^{1/2}w\|\le\lambda m\sqrt g,                         \tag{1}
\]
the following holds for all \(B(X)=\sum_{i=0}^s B_iX^i\) with \(B_i\in\mathbb Z\), \(|B_i|\le2\) and \(s\le cd\eta/\mu\).
For every \(j_0\in\mathbb Z\),
\[
 \boxed{\quad
   \sum_{i=0}^s B_i u_{j-i}\equiv0\pmod m
        \quad(j_0\le j<j_0+d)
       \quad\Longleftrightarrow\quad P\mid B .
 \quad}                                                            \tag{2}
\]
For a block of \(W\) the left side describes equality of the squared characters in the [product comparisons](#order) at \(d\) consecutive common letters outside the block.

**One set of indices at several lengths.**
Eventually there exist a power of two \(m\ge2\), a set \(\mathcal I\) of at least \(g/100\) integers in \([N-\lfloor g/20\rfloor,N]\) containing \(N\), and at least \(2^g\) distinct new indices in \(\mathcal A_m\) with lifts satisfying (1).
For every one of these indices and every \(r\in\mathcal I\),
\[
 \boxed{\quad
 \frac{L_r}{2\Delta}\le m<\frac{16L_r}{D},\qquad
 \phi_{m,r}(a)\ge e^{-g},\qquad
 \mathbb E_r B_{m,r}(a)\le\frac{2gm^2}{\pi r}.
 \quad}                                                            \tag{3}
\]
Each length uses its own return law.

**Variance of the readings after resampling.**
Put \(H=\lfloor d\eta/(4\mu)\rfloor\).
Choose uniformly among the blocks \(I=[kd,(k+1)d)\) of the partition of \([0,N)\) with \(kd\ge H\), independently of \(W\) under \(\Pr_N\).
Use integer positions throughout and put \(A_I=[kd-H,kd)\).
Given \(I\) and the digits of \(W\) on \([0,kd-H)\cup I\), draw \(W'\) independently of \(W\) from the conditional law of \(W\) given those data under \(\Pr_N\).
The sampling leaves the suffix after \(I\) subject to the return condition.
For every index satisfying the last bound of (3) at \(N\),
\[
 \boxed{\quad
 \mathbb E\sum_{j\in I\cap J}
 \left\|\frac1m\sum_{i\in A_I}(W_i-W'_i)u_{j-i}\right\|_{\mathbb R/\mathbb Z}^2
       \le \frac2\pi+o(1).
 \quad}                                                            \tag{4}
\]
Here the expectation includes all the choices just specified and the error is uniform in \(m,a\).
The proposed lower bound for this same expectation on strict records is [an open test](#limits).

<a id="lags"></a>
## The coefficients seen at a common letter

The sequence \(u_\ell\) is integral since \(\alpha^\ell-\alpha^{-\ell}\in\Lambda\) for every integer \(\ell\).
It satisfies \(u_0=0\) and \(u_{-\ell}=-u_\ell\).
For the integer representative \(a\) specified by \(w\) put
\[
 F_a(X)=\sum_{h=1}^{g-1}a_h(X^h+X^{d-h})+a_gX^g.
\]
We have the formal identity at zero
\[
       \sum_{\ell\ge1}u_\ell X^\ell=F_a(X)/P(X).                    \tag{5}
\]
Indeed the coefficient of degree \(h\) after multiplication by \(P\) is \(\sum_{k=1}^h p_{h-k}u_k\) for \(1\le h<d\).
For \(h\le g\) this equals \(a_h\) by reciprocity and the definition of \(e_h\).
For \(g<h<d\) it equals \(a_{d-h}\), since
\[
 0=\sum_{k=h-d}^h p_{h-k}u_k
   =\sum_{k=1}^h p_{h-k}u_k-\sum_{k=1}^{d-h}p_{h+k}u_k .
\]
The full sum vanishes by evaluating \(P\) at \(\alpha\) and \(\alpha^{-1}\), and the last sum pairs \(w\) with \(e_{d-h}\).
At degrees \(h\ge d\) the coefficient already contains the full sum since \(u_0=0\).
This proves (5) as \(p_0=1\).
Multiplication by \(W\) now gives the [quotient reading of C1001 v1](Yin_C_G1001_v1.md#holes) in the form
\[
 a\cdot v_j=[X^j]\big(F_a W/P\big)=\sum_{i<j}W_i u_{j-i}\quad(j\in J).      \tag{6}
\]
Changing the lift of the same index changes \(w\) by an element of \(m(\Lambda')^*\subseteq m\Lambda^*\), so all \(u_\ell\bmod m\) are unchanged.

<a id="order"></a>
## Changing only the product order

For any order \(\prec\) of the positions, multiply the [matrices of C1001 v1](Yin_C_G1001_v1.md#endpoints)
\[
 \begin{pmatrix}
  1&x_i\alpha^{-i}&0\\
  0&1&x_i\alpha^i\\
  0&0&1
 \end{pmatrix}
\]
from left to right in that order, and do the same for \(y\).
Every sign retains its original index and both of its exponents.
The two first superdiagonal entries of the product for \(x\) are \(x(\alpha^{-1})\) and \(x(\alpha)\) in every order.
The corresponding entries for \(y\) are \(y(\alpha^{-1})\) and \(y(\alpha)\).
Thus both endpoint values and their images under the field involution are fixed.
The upper right entry is \(R_\prec(x)=\sum_{i\prec j}x_i x_j\alpha^{j-i}\).
Put \(Z_\prec=(R_\prec(x)-R_\prec(y))/4\) for a pair on \(\mathcal E_r\).

Reversing one adjacent pair of factors changes \(2Z_\prec\) by
\[
 \frac{x_i x_j-y_i y_j}{2}(\alpha^{i-j}-\alpha^{j-i})
\]
when \(i\) originally precedes \(j\) in the product.
The displayed coefficient belongs to \(\{-1,0,1\}\).
In the natural order \(2Z_r\in\Lambda\), so \(2Z_\prec\in\Lambda\) for every order by successive adjacent exchanges.
For any chosen lift the phase on \(Z_\prec\) is \(\exp(2\pi\mathrm i\langle w,Z_\prec\rangle/m)\).
We compare its square
\[
 \Psi_\prec=\exp(2\pi\mathrm i\langle w,2Z_\prec\rangle/m),
\]
which is independent of the lift by the preceding lattice containment.
This convention agrees with \(\chi_{w,m}(Z_r)^2\) in the natural order and requires no assertion that \(Z_\prec\in\Lambda'\).

Take a block of positions \(b,\ldots,b+s\) and one position \(j\in J\) outside it, with \(x_j=y_j=\epsilon_j\).
Delete the factor at \(j\) temporarily, keep all remaining factors in increasing order and insert the factor immediately after the block in one product and immediately before it in the other.
Use these same two orders for both words.
Only the relative order of that factor and the factors in the block changes between the two products.
Since \((x_i x_j-y_i y_j)/2=\epsilon_j W_i\), the difference and the phase ratio are
\[
 \begin{aligned}
 2Z_{\rm before}-2Z_{\rm after}
    &=-\epsilon_j\sum_{i=b}^{b+s}W_i(\alpha^{j-i}-\alpha^{i-j}),\\
 \frac{\Psi_{\rm before}}{\Psi_{\rm after}}
    &=\exp\left(-\frac{2\pi\mathrm i\epsilon_j}{m}
                    \sum_{i=b}^{b+s}W_i u_{j-i}\right).
 \end{aligned}                                                       \tag{7}
\]
The exponent for the unsquared phase ratio with a fixed lift is half the displayed exponent.
For \(d\) consecutive such positions \(j\), perform each comparison separately.
Equation (2) applies with \(B_i=W_{b+i}\) and the probe indices translated by \(-b\).

If necessary append \(d\) prescribed common signs at positions \(r,\ldots,r+d-1\) before choosing the orders.
This adds the same \(\sum_{j=r}^{r+d-1}\epsilon_j\alpha^j\) to each original endpoint and preserves the return.
Both extended endpoints are fixed throughout the comparisons.
The extension is a deterministic device for (7).
All probabilities in (3) and (4) concern the original laws at their stated lengths.

<a id="trace"></a>
## Consecutive traces in the order generated by the root

Put \(F=\mathbb Q(\alpha)\) and \(F_0=\mathbb Q(t)\).
The [trace field in C1001 v2](Yin_C_G1001_v2.md#coordinates) has degree \([F_0:\mathbb Q]=g\) with \([F:F_0]=2\).
By [C1001 v2, (5)–(7)](Yin_C_G1001_v2.md#discriminant) there is a polynomial \(f\in\mathbb Z[X]\) of degree below \(g\) with
\[
 w_i=\overline{\frac{f(t_i)}{\delta_iS'(t_i)}},\qquad
 \prod_{i=1}^g|\delta_i S'(t_i)|=|\operatorname{disc}P|^{1/2}
                                =\Delta^g .
\]
Here \(f(t)\ne0\) by (1).
Differentiation gives \(P'(\alpha)=\alpha^{g-1}\delta S'(t)\).
Summing over the two extensions of each trace embedding gives
\[
 u_\ell=\operatorname{Tr}_{F/\mathbb Q}
               \left(\frac{\alpha^{\ell+g-1}f(t)}{P'(\alpha)}\right).
                                                                    \tag{8}
\]
Indeed the inverse root changes the sign of \(\delta_i\) and replaces \(\beta_i^\ell\) by \(\beta_i^{-\ell}\).
The sum is real and is exactly the real inner product defining \(u_\ell\).

For clarity, the interpolation calculation in [C304 v1, (2)–(3)](Yin_C_G0304_v1.md#canonical-trace-defect) works here even when some roots have modulus one.
For any integral polynomial \(G\), the trace of \(G(\alpha)/P'(\alpha)\) is the coefficient of \(X^{d-1}\) in \(G\bmod P\).
This follows by interpolating the remainder as the sum of \(G(\beta)P(X)/((X-\beta)P'(\beta))\) over all roots.
Thus the matrix of the pairing \((u,v)\mapsto\operatorname{Tr}_{F/\mathbb Q}(uv/P'(\alpha))\) on the power basis of \(O\) is integral, with zeros for exponent sums less than \(d-1\) and ones for sum \(d-1\).
Reversing the columns makes it triangular with diagonal one.
It follows that for \(z\in O\) the traces of \(zv/P'(\alpha)\) on an integral basis \(v\) of \(O\) all lie in \(m\mathbb Z\) exactly when \(z\in mO\).

In (8) the tests on the left of (2) give this pairing with \(z=f(t)B(\alpha^{-1})\) and \(v=\alpha^{j+g-1}\).
We have \(\alpha^{-1}\in O\) since \(p_0=1\).
The \(d\) consecutive powers in this list are a basis, since multiplication by any integral power of \(\alpha\) is an automorphism of the additive group of \(O\).
Hence these congruences are equivalent to
\[
                       f(t)B(\alpha^{-1})\in mO.                    \tag{9}
\]
In particular \(P\mid B\) suffices for every probe.

<a id="norm"></a>
## The norm of a block of bounded coefficients

Apply the arithmetic and geometric mean inequality to the \(g\) terms \(T_{N,\beta_i}|w_i|^2\) in (1).
The product formula for the denominators of the \(w_i\) gives
\[
 |N_{F_0/\mathbb Q}f(t)|^{1/g}
   =\Delta\left(\prod_i|w_i|\right)^{1/g}
   \le \lambda m\Delta/L_N .
\]
If \(P\nmid B\), irreducibility and reciprocity give \(B(\alpha^{-1})\ne0\).
The norm of a nonzero element of \(mO\) has absolute value at least \(m^d\).
In (9) the norm of \(f(t)\) from \(F\) is the square of its norm from \(F_0\), and inversion permutes the conjugates of \(\alpha\).
Consequently
\[
             |N_{F/\mathbb Q} B(\alpha)|^{1/d}
                         \ge L_N/(\lambda\Delta).                   \tag{10}
\]

Let \(V\) have rows \((1,\beta,\ldots,\beta^{d+s-1})\) for the \(d\) roots of \(P\).
Let \(Y\) have as columns the coefficient vectors of \(X^kB\) for \(0\le k<d\), padded to length \(d+s\).
Then \(VY\) is the square Vandermonde matrix multiplied on the left by the diagonal of \(B(\beta)\).
Its determinant has modulus \(\Delta^{d/2}|N_{F/\mathbb Q} B(\alpha)|\).
By expansion over the \(d\)-column subsets and Cauchy–Schwarz, the squared modulus is at most \(\det(VV^*)\det(Y^*Y)\), since these Gram determinants are the sums of squared absolute minors.
Bound each Gram determinant by the product of its diagonal entries.
Every column of \(Y\) has norm \(\|B\|_2=(\sum_i|B_i|^2)^{1/2}\) and each row of \(V\) has norm at most \(\sqrt{d+s}\max(1,|\beta|)^{d+s-1}\).
We obtain
\[
 |N_{F/\mathbb Q} B(\alpha)|^{1/d}
 \le \sqrt{\frac{d+s}{\Delta}}\,e^{(d+s-1)\mu/d}\|B\|_2 .            \tag{11}
\]

By [C1001 v1, (13)](Yin_C_G1001_v1.md#radii), \(L_N\gg d^2/\sqrt{1+2d\mu}\).
Using \(\|B\|_2\le2\sqrt{s+1}\) and \(\Delta=d e^{-\eta}\), the ratio of the right side of (11) to that of (10) is at most
\[
 C(1+s/d)\sqrt{\mu+1/d}\exp\big((1+s/d)\mu-\eta/2\big)               \tag{12}
\]
for an absolute \(C\).
The [discriminant estimate of C933 v233, (1)](Yin_C_G0933_v233.md#statement), checked in [R2817](../audits/reviews/Yin_R_G2817_v1.md#finding), applies to these irreducible units and gives
\[
          \log d\ge\eta\gg\mu^{-1/3}\log(1/\mu).
                                                                    \tag{13}
\]
The upper bound follows from the nonzero integral discriminant.
For \(s\le cd\eta/\mu\) the exponential in (12) is at most \(e^{\mu-(1/2-c)\eta}\).
Since \(\log(1+c\eta/\mu)=o(\eta)\), (12) tends uniformly to zero.
This contradicts (10) and proves (2), including the zero block by the sufficient direction.

<a id="weights"></a>
## Comparing the conditional weights

Put \(h=\lfloor g/20\rfloor\) and consider \(N-h\le r\le N\).
We first prove uniformly in these lengths and the roots that
\[
 T_{r,\beta}=(1+o(1))T_{N,\beta},\qquad L_r=(1+o(1))L_N.             \tag{14}
\]
For \(b=b_\beta\) set
\[
 S_r(b)=\sum_{i\ne j}b^{2|i-j|}
       =2\sum_{k=1}^{r-1}(r-k)b^{2k},\qquad
 X_r=\frac{1}{S_r(b)}\sum_{i\ne j}b^{2|i-j|}
                \mathbf1_{\{i\in J\}}\mathbf1_{\{j\in J\}}.
\]
Before conditioning, the indicators are independent fair bits and \(\mathbb E X_r=1/4\).
The sequences \(r-k\) and \(b^{2k}\) are both nonincreasing, so the mean of their products is at least the product of their means by summing the products of pairwise differences.
Thus \(S_r(b)\ge r\sum_{k=1}^{r-1}b^{2k}\).
Changing one bit changes \(X_r\) by at most \(4/r\), counting both orders.
Similarly deleting the last \(N-r\) positions removes at most \(4(N-r)S_N(b)/N\) from \(S_N(b)\).

Reveal the bits successively and take the conditional expectations of \(X_r\).
Given the preceding bits each successive difference takes two opposite values with equal probabilities and modulus at most \(2/r\).
Its conditional exponential moment at \(v\in\mathbb R\) is at most \(\exp(2v^2/r^2)\), since \(\cosh z\le e^{z^2/2}\) by the power series.
Iteration and the exponential Markov bound with \(v=\pm r\varepsilon/4\) give
\[
 \Pr(|X_r-1/4|\ge\varepsilon)\le2e^{-r\varepsilon^2/8}
 \quad(\varepsilon>0).
\]
The [endpoint bound of C1001 v1, (1)](Yin_C_G1001_v1.md#endpoints) gives \(p(r)\ge(4r)^{-d}e^{-(r-1)\mu}=\exp(-o(r))\) uniformly here.
Dividing by \(p(r)\) gives convergence to zero of the conditional tail for every fixed \(\varepsilon>0\), uniformly in \(r,b\).
Since \(0\le X_r\le1\), we have \(T_{r,\beta}=(1/4+o(1))S_r(b)\).
The deletion bound proves the first assertion of (14).
Taking geometric means proves the second since the scalar weights agree on conjugate trace coordinates.

<a id="tails"></a>
## The bias at a shorter length

Fix \(w,m\) and use the real linear functional \(l(z)=\Re\sum_i\overline{w_i}z_i\) on \(\mathbb C^g\), evaluating elements of \(F\) at the selected embeddings.
This formula extends the pairing on the elements of \(\mathcal V\) coming from \(F\) and allows us to evaluate the phase on a single word.
For \(e\in O\) define the finitely supported function
\[
 f_r(e)=\mathbb E\left[\mathbf1_{\{E(x)=e\}}
                 \exp\big(2\pi\mathrm i\,l(R(x))/(4m)\big)\right]
\]
using one unconditioned word.
Independence of two words gives
\[
                p(r)\phi_{m,r}(a)=\sum_{e\in O}|f_r(e)|^2.         \tag{15}
\]
Appending a sign \(\epsilon\) changes an endpoint \(e\) to \(e+\epsilon\alpha^r\) and adds \(\epsilon\alpha^r\iota(e)\) to the ordered sum, where \(\iota(\alpha)=\alpha^{-1}\).
Thus for fixed \(\epsilon\) the update of \(f_r\) multiplies the entry at \(e\) by the phase of this increment and translates it to \(e+\epsilon\alpha^r\).
This preserves its \(\ell^2(O)\) norm.
The average of the two updates equals \(f_{r+1}\) and has norm at most \(\|f_r\|_2\).
Consequently the left side of (15) is nonincreasing in \(r\).
Two independent sign words returning at length \(r\) still return if their tails of length \(N-r\) agree, so \(p(N)\ge2^{-(N-r)}p(r)\).
Together these bounds give
\[
               \phi_{m,r}(a)\ge 2^{-(N-r)}\phi_{m,N}(a).            \tag{16}
\]
In particular a bias at least \(e^{-3g/4}\) at \(N\) gives at least \(e^{-g}\) on the whole interval since \(h\log 2\le g/4\).

<a id="choice"></a>
## A common bound for the second moments

Let \(C_r=\mathbb E_r(Z_r\otimes Z_r)\) be the real second moment operator on \(\mathcal V\).
By [C1001 v1, (11)](Yin_C_G1001_v1.md#moment),
\[
 \operatorname{tr}(K_r^{-1} C_r)
    =\sum_{i=1}^g\mathbb E_r |Z_r(\beta_i)|^2/T_{r,\beta_i}\le g/4 .
\]
This bound holds at each finite length here.
For \(h\ge1\) set
\[
 \overline C=\frac1h\sum_{r=N-h}^{N-1}C_r,\qquad
 A=K_N+4C_N+5\overline C,\qquad L_A=(\det A)^{1/(2g)}.
\]
By (14), \(\operatorname{tr}(K_N^{-1}\overline C)\le(1+o(1))g/4\).
The arithmetic and geometric mean inequality on the eigenvalues of \(K_N^{-1/2}AK_N^{-1/2}\) gives
\[
 \frac{L_A}{L_N}\le
 \left(\frac{\operatorname{tr}(K_N^{-1}A)}{g}\right)^{1/2}
 \le\sqrt{13/4+o(1)} .                                                \tag{17}
\]

For each \(r\), given \(W\) under \(\Pr_r\), the common letters on \(J\) are independent uniform signs.
The formula for \(Z_r\) therefore gives, for any lift,
\[
 r\mathbb E_r B_{m,r}(a)
   \le\mathbb E_r\sum_{j\in J}(a\cdot v_j)^2
   =4\langle w,C_rw\rangle .                                        \tag{18}
\]
Suppose \(\|A^{1/2}w\|\le\lambda m\sqrt g\).
Then \(4\langle w,C_Nw\rangle\le\lambda^2 m^2g\).
The mean of \(4\langle w,C_rw\rangle\) over the \(h\) shorter lengths is at most \(4\lambda^2m^2g/5\).
Hence at least \(h/5\) of these lengths have \(4\langle w,C_rw\rangle\le\lambda^2m^2g\).
Call the set of all those shorter lengths \(\mathcal I_w^-\), with the modulus understood.
By (18) the last bound of (3) holds on \(\mathcal I_w^-\cup\{N\}\).

<a id="mass"></a>
## How many indices meet the common bound?

Let \(M\) be the first power of two at least \(7.9L_N/D\).
It tends to infinity by [C1001 v2, (9) and the bounds on the discriminants](Yin_C_G1001_v2.md#discriminant).
In particular \(D\le\sqrt{2\Delta}\,e^{\mu/d}\), \(\Delta\ge1\) and \(L_N/\Delta\to\infty\).
Use the [Gaussian comparison of C1001 v2, (10)–(12)](Yin_C_G1001_v2.md#localization) at \(N\) with the operator \(A\ge K_N\) just defined.
Here we give the estimates with the changed bias threshold.
For \(w\in\Lambda^*\) write
\[
 H_M(w)=\exp\left(-\pi\|A^{1/2}w\|^2/(\lambda M)^2\right),\quad
 \Theta=\sum_w H_M(w),\quad \Phi(w)=\phi_{M,N}(a).
\]
The translated Gaussian identity in v2 (11), with the [lattice sum of C345 v917, (3)](Yin_C_G0345_v917.md#gaussian), gives
\[
 \sum_w H_M(w)\Phi(w)
   =\left(\frac{\lambda MD}{L_A}\right)^g
      \mathbb E_N\sum_{v\in\Lambda}
            \exp(-\pi\lambda^2\|A^{-1/2}(Mv+Z_N)\|^2).
\]
At zero translation the left side becomes \(\Theta\), which is at least \((\lambda MD/L_A)^g\) by retaining \(v=0\).
At any translation \(Z_N\), pairing \(v,-v\) bounds the inner sum below by its untranslated value times \(\exp(-\pi\lambda^2\|A^{-1/2}Z_N\|^2)\), since the paired cross terms give a hyperbolic cosine at least one.
Convexity, \(A^{-1}\le K_N^{-1}\) and \(\operatorname{tr}(K_N^{-1}C_N)\le g/4\) thus give
\[
                       \sum_w H_M(w)\Phi(w)\ge e^{-g/2}\Theta .
\]
We have \(0\le\Phi(w)\le1\) by (15) and the unit modulus of the character.
For \(\|A^{1/2}w\|>\lambda M\sqrt g\), bound \(H_M(w)\) by \(e^{-\pi g/2} H_M(w)^{1/2}\).
The sum of \(H_M^{1/2}\) is at most \(2^{g/2}\Theta\) by the zero translation identity with \(\sqrt2\lambda\) in place of \(\lambda\), since the primal summands decrease.
The indices with \(\Phi(w)<e^{-3g/4}\) cost at most \(e^{-3g/4}\Theta\).
As \(\pi-\log2>1\), both losses are \(o(e^{-g/2}\Theta)\).

Each summand is at most one.
The number of lifts satisfying both \(\|A^{1/2}w\|\le\lambda M\sqrt g\) and \(\Phi(w)\ge e^{-3g/4}\) is therefore at least
\[
 (1-o(1))\left(\sqrt{\frac{2}{\pi e}}\frac{MD}{L_A}\right)^g .
                                                                    \tag{19}
\]
By (17) the limiting lower bound for the base is \(7.9\sqrt{2/(\pi e)}\,/\,\sqrt{13/4}>2.11\), using \(\pi<22/7\) and \(e<2.72\).
These lifts have distinct indices at \(M\).
Indeed the difference of two lifts of one index belongs to \(M(\Lambda')^*\subseteq M\Lambda^*\).
By [C1001 v2, (8)](Yin_C_G1001_v2.md#discriminant) its \(K_N^{1/2}\)-norm if nonzero is at least \(M\sqrt g\,L_N/\Delta\), exceeding \(2\lambda M\sqrt g\) eventually.

<a id="descent"></a>
## Choosing the same lengths and the same power of two

Discard the zero lift.
Starting at \(M\), halve the lift and modulus together whenever \(w\in2\Lambda^*\) and the modulus is even.
Every step preserves the ratio \(w/m\), the bias at every length and the inequalities defining \(\mathcal I_w^-\).
It preserves \(\|A^{1/2}w\|\le\lambda m\sqrt g\), so (1) holds throughout.
By the same separation estimate applied to the nonzero lift at any step,
\[
                    m\ge L_N/(\lambda\Delta)\longrightarrow\infty .
\]
Hence the halving must stop at an even modulus with some odd coordinate.
By (14), \(\lambda<1\) and \(m\le M<15.8 L_N/D\), the modulus bounds of (3) hold throughout the length interval for all sufficiently large \(d\).
The bias bound follows from (16).
For a common stopping modulus, multiplication by \(M/m\) recovers the original index at \(M\), including the coordinate of modulus \(2M\), so the resulting indices remain distinct.

Since \(D\ge1\) and \(L_N\le N\), the number of possible stopping moduli is \(O(\log d)\).
There are at most \(2^h\) possible sets \(\mathcal I_w^-\).
We have \(2^{1+1/20}<2.08\) since \((1.04)^{20}>2\) by the first three binomial terms.
Thus (19), even after discarding zero and dividing by \(O(\log d)2^h\), gives at least \(2^g\) indices for a single modulus and subset eventually.
Take \(\mathcal I=\mathcal I_w^-\cup\{N\}\) for that subset.
Its size is at least \(1+h/5\ge g/100\), proving (3).

<a id="variance"></a>
## Conditional variance at the common letters of a block

By (13), \(1/\mu=O((\log d)^3)\) eventually and \(H=O(d(\log d)^4)=o(N)\).
The number of eligible blocks is \(q=d-\lceil H/d\rceil=d-o(d)\).
Fix one such \(I\) and condition as in the statement.
The two samples have the same digits on \(I\), so the common positions \(I\cap J\) agree.
At each such \(j\) define
\[
 Y_j(W)=\frac{1}{m}\sum_{i<j}W_i u_{j-i},
 \qquad X_j(W)=Y_j(W)-\lfloor Y_j(W)+1/2\rfloor .
\]
Use the identical rule for \(W'\).
By (6) the square of \(X_j(W)\) is \(\|a\cdot v_j/m\|_{\mathbb R/\mathbb Z}^2\).
The digits before \(A_I\) and the digits of \(I\) preceding \(j\) cancel, so
\[
 Y_j(W)-Y_j(W')=\frac1m\sum_{i\in A_I}(W_i-W'_i)u_{j-i}.
\]
This difference agrees modulo one with \(X_j(W)-X_j(W')\).
Its squared distance to the nearest integer is bounded by the ordinary square of the latter difference.
Conditional independence and identical conditional laws give twice the conditional variance of \(X_j(W)\) for the conditional mean of that ordinary square.
This is at most twice the conditional second moment.
The indicator of \(j\in I\cap J\) is fixed under the conditioning.
After summing, removing the conditioning and averaging over the disjoint eligible blocks, the left side of (4) is at most
\[
 \frac{2}{q}\mathbb E_N\sum_{j\in J}\|a\cdot v_j/m\|_{\mathbb R/\mathbb Z}^2
   =\frac{2N}{qm^2}\mathbb E_N B_{m,N}(a)
   \le\frac{4g}{\pi q}=\frac2\pi+o(1).
\]
This proves (4).

<a id="limits"></a>
## The missing lower bound on strict records

A [strict record in C933 v35, (9)](Yin_C_G0933_v35.md#records) attains the minimum positive total logarithmic measure through degree \(d\), strictly below the minimum through degree \(d-1\).
Failure of the unrestricted gap supplies a sequence of strict records with measures tending to zero that eventually satisfies our hypotheses.
The deductions above use no comparison with lower-degree competitors.
For example, the [squared roots in C1001 v3](Yin_C_G1001_v3.md#limits) give a sequence meeting the same hypotheses with measures \(2\mu\) and a better competitor of the same degree.

A sufficient test would be the following lower bound on a subsequence of every shrinking strict record sequence.
For each sufficiently late record on that subsequence and every power of two in the range of (3) at \(N\), consider all new indices admitting a lift as in (1) and satisfying \(\phi_{m,N}(a)\ge e^{-g}\).
Require the expectation on the left of (4) to be at least \(0.7\) except for fewer than \(2^g\) of these indices at each modulus.
Since \(2/\pi<0.7\), (3) and (4) contradict this requirement at their common modulus.
Deriving the proposed lower bound from strict minimality remains open.

For the indices with a lift satisfying (1), the block difference in (4) has coefficients of modulus at most two and length \(H\), so (2) applies with \(c=1/4\) after translating its starting index to zero.
For these indices, if all \(d\) readings in \(I\) vanish modulo \(m\), that block difference is divisible by \(P\).
The variance bound alone also applies to the zero index, which cannot detect divisibility.
The missing step is a quantitative estimate at the random subset \(I\cap J\), including the probability of exact divisibility and the contribution of nonzero residues close to zero modulo \(m\).
The equivalence (2) supplies neither estimate.
The common set in (3) concerns the conditional means at each length and gives no event of words shared by all indices or all lengths.

## Assessment history

### Decision consecutive-probes

| Field | Value |
| --- | --- |
| date | 2026-12-30T13:25 |
| status | proved |
| reason | I adopt (1)–(19) and the scope of the proposed test after R2887 and its addendum. The crossings change the order of the product while the given exponents are held fixed. I made the nonzero condition in (1) explicit in the last application of (2) to avoid confusing it with the variance bound for the zero index. The earlier order pairing works here by the interpolation calculation in the proof. Consecutive exact zero readings are distinguished from small readings on a random subset. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C1001 v4](#statement) | An exact divisibility test from consecutive readings, common biased characters at several lengths and an upper bound after conditional resampling. |
| argument | [Reading a common letter](#lags) | All coefficients of the lag recurrence. |
| argument | [Order of multiplication](#order) | Character change under a crossing at fixed endpoint. |
| argument | [Trace basis](#trace) | Consecutive tests in the monogenic order. |
| argument | [Arithmetic separation](#norm) | Norm estimate for the translated block. |
| argument | [Several lengths](#weights) | Conditional weights and bounded changes. |
| argument | [Shorter words](#tails) | Contraction of the endpoint norm. |
| argument | [Joint second moments](#choice) | An operator for the different lengths. |
| argument | [Localization](#mass) | Common bounds at the final scale. |
| argument | [One set of lengths](#descent) | Division by powers of two. |
| argument | [Conditional variance](#variance) | Resampling the preceding digits. |
| argument | [Scope](#limits) | The unexplained lower estimate on a strict record. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#mahler-measure) | Total logarithmic measure. |
| dependency | [C1001 v1](Yin_C_G1001_v1.md#statement) | Word and probability notation. |
| dependency | [C1001 v2](Yin_C_G1001_v2.md#new) | The set of newly appearing characters. |
| dependency | [C1001 v2](Yin_C_G1001_v2.md#coordinates) | Character index and integral coordinates. |
| dependency | [C1001 v1](Yin_C_G1001_v1.md#holes) | Quotient impulse coefficients. |
| dependency | [C1001 v1](Yin_C_G1001_v1.md#endpoints) | Endpoint count and ordered product. |
| dependency | [C1001 v2](Yin_C_G1001_v2.md#discriminant) | Dual coordinates and discriminant normalization. |
| dependency | [C304 v1](Yin_C_G0304_v1.md#canonical-trace-defect) | Trace pairing, verified directly at the present scope. |
| dependency | [C1001 v1](Yin_C_G1001_v1.md#radii) | Root weights at the reference length. |
| dependency | [C933 v233](Yin_C_G0933_v233.md#statement) | Discriminant deficit. |
| dependency | [C1001 v1](Yin_C_G1001_v1.md#moment) | Conditional moment. |
| dependency | [C1001 v2](Yin_C_G1001_v2.md#localization) | Gaussian localization. |
| dependency | [C345 v917](Yin_C_G0345_v917.md#gaussian) | Gaussian summation. |
| dependency | [C933 v35](Yin_C_G0933_v35.md#records) | Arithmetic of strict records. |
| dependency | [C1001 v3](Yin_C_G1001_v3.md#limits) | Squared conjugates as a comparison. |
| support | [C1001 v3](Yin_C_G1001_v3.md#phase) | First digit comparison. |
| support | [C1001 v3](Yin_C_G1001_v3.md#test) | Earlier upper test. |
| support | [R2876](../audits/reviews/Yin_R_G2876_v1.md#finding) | Ordered sums. |
| support | [R2877](../audits/reviews/Yin_R_G2877_v1.md#finding) | Dual lattice and localization. |
| support | [R2882](../audits/reviews/Yin_R_G2882_v1.md#finding) | Upper estimate. |
| support | [R2817](../audits/reviews/Yin_R_G2817_v1.md#finding) | Discriminant estimate. |
| review | [R2887](../audits/reviews/Yin_R_G2887_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |

## Current assessment

[Selected decision](#decision-consecutive-probes)
