---
author: Yin
---

# Ordered quadratic sums and simultaneous integer correlations of a quotient

<a id="origin"></a>
## An additional equality for two sign words

On 30 December 2026 UTC I proposed the ordered sum as a strategy delegate for Sheng Yin under the [individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) of the [common Lehmer contract](../tasks/Yin_T_G0002_v1.md#contract).
I developed the proof in a subsequent bounded assignment.
The question from [S1](../strategies/Yin_S_G0001.md#entropy-gap-route) is whether small positive measure forces many exact returns with an additional arithmetic restriction that makes them too rare.

For two words with the same value at a root, we ask for equality of their ordered quadratic sums, which weight each positive lag by the corresponding power of that root.
The difference of the ordered sums divided by four lies in the original order and changes sign under the reciprocal involution.
This gives a lower bound for the probability of equality.
The corresponding integer equations pair the quotient of the word difference with signs on its zero positions.
We estimate the probability of the simultaneous congruences and locate a range of powers of two in which a large departure from uniform lifting is compulsory.

The [ordinary lag test in S23](../strategies/Yin_S_G0023.md#next-step) concerns the highest coefficients of a colored correlation of the difference word.
[C933 v93, (9)](Yin_C_G0933_v93.md#cofactor) transfers conditions on a terminal interval to the quotient of that correlation after clearing negative powers.
Here we divide the difference word itself by the minimal polynomial.
The signs on its zero positions come from the common letters of the two words.
The [second example](#witness) permits a nonzero highest ordinary lag for one label.
This comparison uses only the [definition of the colored correlation](Yin_C_G0933_v93.md#statement) and requires none of the hypotheses of its probability estimates.

<a id="statement"></a>
## Conditional probabilities at the original degree

Let \(P(X)=\sum_{k=0}^d p_kX^k\) be monic, irreducible and reciprocal in \(\mathbb Z[X]\), with \(d=2g\ge2\) and \(p_0=1\).
Write \(\Omega\) for its roots and take \(\alpha\in\Omega\).
Put \(O=\mathbb Z[\alpha]\) and let \(\iota\) be the automorphism of \(\mathbb Q(\alpha)\) sending \(\alpha\) to \(\alpha^{-1}\).
Reciprocity supplies this automorphism and the unit condition gives \(\iota O=O\).
Use natural logarithms and the [total logarithmic Mahler measure, Den09, arXiv v1, §1, pp. 1–2](../audits/literature/Den09/Yin_U001.md#mahler-measure),
\[
 m(F)=\log|a|+\sum_j\log\max(1,|\gamma_j|)
 \quad\text{for }F=a\prod_j(X-\gamma_j)\ne0,\qquad \mu=m(P).
\]
The product includes multiplicities.

Fix \(n\ge d\).
Let \(x,y\) be independent uniform sign words on \(0,\ldots,n-1\).
Identify a word with the polynomial having these coefficients in ascending order.
Set
\[
 E(x)=x(\alpha),\qquad R(x)=\sum_{0\le j<i<n}x_jx_i\alpha^{i-j},
 \qquad \mathcal E=\{E(x)=E(y)\}.
\]
Write \(W=(x-y)/2,\ U=(x+y)/2\) and \(J=\{j:W_j=0\}\).
On \(\mathcal E\) write \(W=PQ\) with \(Q\in\mathbb Z[X]\), and use \(q_i=[X^i]Q\) with zero extension outside \(0\le i<n-d\).
This includes the zero quotient.
Define
\[
 c_h=\sum_{j\in J}U_jq_{j-h}\quad(0\le h\le d),\qquad
 V_{hj}=
 \begin{cases}
 q_{j-h}+q_{j-d+h}&1\le h<g,\\
 q_{j-g}&h=g
 \end{cases}
 \quad(j\in J).
\]
Use \(U_J=(U_j)_{j\in J}\) as a column.
For integers \(m\ge1\) set
\[
 \rho_m=\Pr(VU_J\equiv0\bmod 2m\mid\mathcal E),\qquad
 \rho_\infty=\Pr(VU_J=0\mid\mathcal E).
\]

**Exact equations and lower bound.**
We have
\[
 \Pr(\mathcal E)\ge (4n)^{-d}e^{-(n-1)\mu}.                         \tag{1}
\]
On this event,
\[
 R(x)=R(y)\ \Longleftrightarrow\ VU_J=0
 \ \Longleftrightarrow\
 c_h+c_{d-h}=0\ (1\le h<g),\quad c_g=0.                              \tag{2}
\]
For \(i\ne j\) put \(a_{ij}=\Pr(i,j\in J\mid\mathcal E)\).
Use one factor for every embedding in
\[
 r_\beta=\min(|\beta|,|\beta|^{-1}),\qquad
 T_\beta=\sum_{0\le i,j<n,\ i\ne j} a_{ij}r_\beta^{2|i-j|},
 \qquad L=\left(\prod_{\beta\in\Omega}T_\beta\right)^{1/(2d)}.
\]
Then
\[
 \boxed{\quad \rho_m\ge\rho_\infty\ge
          \frac{1}{2(1+\sqrt2 L)^g},\qquad L\le\sqrt{n(n-1)}.\quad}    \tag{3}
\]
In particular the weaker lower bound \(1/(2(1+8n)^g)\) holds as well.

**Uniform congruence estimate.**
Suppose \(d\to\infty\), \(\mu\to0^+\) and \(n=d^2\).
Then \(\rho_1\ge1/2\) and there are absolute constants \(c,C>0\) such that eventually, simultaneously for all integers \(1\le m\le 2^{-8}\sqrt{n/g}\),
\[
 \boxed{\quad |m^g\rho_m-\rho_1|\le C\exp(-c n/m^2).\quad}            \tag{4}
\]
This includes every sequence with \(m^2g\log(2m)=o(n)\).
In the same regime \(L\le(1/2+o(1))n\), and more precisely
\[
 L\asymp n\left(\prod_{\beta\in\Omega}
                    (1+n\bigl|\log|\beta|\bigr|)\right)^{-1/(2d)}.              \tag{5}
\]
The constants are absolute.
There is no bound on the number of roots off the circle.

**Accumulation over powers of two.**
In this regime choose powers of two \(m_0\le 2^{-8}\sqrt{n/g}\) and \(m_*\ge8(1+\sqrt2 L)\), with \(1\le m_0<m_*\).
Then
\[
 \boxed{\quad
 \sum_{m=m_0,\,2m_0,\ldots,m_*/2}
       \log\frac{2^g\rho_{2m}}{\rho_m}
 \ \ge\ g\log\frac{m_*}{1+\sqrt2 L}-\log 2-o(1).
 \quad}                                                               \tag{6}
\]
The [last section](#limits) describes the missing upper bound on shrinking strict records.

<a id="endpoints"></a>
## The endpoint and the ordered sum

Changing bits \(b_j\) to signs \(2b_j-1\) applies an injective affine transformation to the endpoint.
The [support estimate of C281, (1)](Yin_C_G0281_v1.md#norm-grid-support-bound) for a nonzero algebraic integer of degree \(d\) bounds the number of endpoints by \((4n)^d e^{(n-1)\mu}\).
The sum of their squared probabilities gives (1) by Cauchy–Schwarz.
Minimality of \(P\) gives divisibility of \(W\) over \(\mathbb Q\) on \(\mathcal E\), and monic division gives the asserted integral quotient.

The ordered sum occurs in the upper right entry of the product
\[
 \prod_{j=0}^{n-1}
 \begin{pmatrix}
  1&x_j\alpha^{-j}&0\\
  0&1&x_j\alpha^j\\
  0&0&1
 \end{pmatrix},
\]
where the factors run in increasing order of \(j\) from left to right.
Indeed each contribution to this entry uses the first superdiagonal entry at \(j\) and the second at \(i>j\).
For words \(u,w\) put \(B(u,w)=\sum_{j<i}u_jw_i\alpha^{i-j}\) and \(B=B(U,W)\).
Since \(U_jW_j=0\) and \(W(\alpha)=0\), we have
\[
 B(W,U)+\iota B=W(\alpha^{-1})U(\alpha)=0
\]
on \(\mathcal E\), using \(\iota(W(\alpha))=0\).
Expanding at \(x=U+W,\ y=U-W\) gives
\[
 R(x)-R(y)=2(B-\iota B).                                               \tag{7}
\]

<a id="basis"></a>
## Coefficients in the reciprocal order

Set \(b_h=\sum_{k=h+1}^d p_k\alpha^{k-h}\) for \(0\le h\le d\), so \(b_d=0\) and \(b_0=-1\).
The list consisting of \(b_0\) followed by \(b_{d-j}\) for \(1\le j<d\) is an integral basis of the order \(O\).
Indeed the last \(d-1\) entries are monic polynomials in \(\alpha\) of consecutive degrees \(1,\ldots,d-1\) with zero constant terms.
At fixed \(j\), a term \(q_sX^sP\) of \(W\) contributes zero to \(\sum_{i>j} W_i\alpha^{i-j}\) when \(s>j\), by \(P(\alpha)=0\).
For \(s+d\le j\) the sum includes none of its terms.
In the remaining case its contribution is \(q_s b_{j-s}\).
Thus
\[
 B=\sum_{h=0}^{d-1} c_h b_h,\qquad
 \iota b_h=-\sum_{k=0}^h p_k\alpha^{h-k}=-p_h-b_{d-h}.
\]
The first equality for \(\iota b_h\) uses \(P(\alpha^{-1})=0\), and the second uses \(p_k=p_{d-k}\).
Consequently
\[
 B-\iota B=\sum_{h=1}^{d-1}p_h c_h+
                  \sum_{h=1}^{d-1}(c_h+c_{d-h})b_h.                    \tag{8}
\]
The coefficient of \(b_g\) is \(2c_g\).
All nonconstant coefficients vanish precisely under (2), and then pairing \(h\) with \(d-h\) also kills the scalar term.
This proves (2).

<a id="parity"></a>
## The factor of four and the first congruence

Modulo two, \(U_j\equiv1-W_j\).
For every \(0\le h\le d\), the interval for \(j\) contains the support of \(q_{j-h}\).
Hence
\[
 c_h\equiv Q(1)-[X^h]\big(P(X)Q(X)Q(X^{-1})\big)\pmod2.
\]
The coefficient in the second term is unchanged by replacing \(h\) by \(d-h\).
At \(h=g\), opposite nonzero lags of \(Q(X)Q(X^{-1})\) contribute in equal pairs, and its constant coefficient is \(\sum_i q_i^2\equiv Q(1)\pmod2\).
It follows that
\[
 c_h+c_{d-h}\equiv0\pmod2,\qquad c_g\equiv(1-p_g)Q(1)\pmod2.           \tag{9}
\]
In (8) the scalar term is even since \(p_g(1-p_g)\) is even.
By (7) the element
\[
                 Z=(R(x)-R(y))/4=(B-\iota B)/2
\]
belongs to \(O\) and satisfies \(\iota Z=-Z\).

If \(p_g\) is odd, (9) gives \(\rho_1=1\).
In general let \(A_x\) be the polynomial quotient in monic division of the bit word \((x+\mathbf1)/2\) by \(P\), where \(\mathbf1\) denotes the word of ones.
On \(\mathcal E\) the two bit words have identical remainders and \(Q=A_x-A_y\).
Given a common endpoint the words are independent with the same law on that fiber.
The probability that the parities of \(A_x(1),A_y(1)\) agree is at least \(1/2\), by summing the squares of the two parity probabilities.
This proves \(\rho_1\ge1/2\).

<a id="moment"></a>
## A second moment using the actual holes

Before conditioning, the \(W_i\) are independent with probabilities \(1/4,1/2,1/4\) on \(-1,0,1\).
Given \(W\), the entries of \(U_J\) are independent uniform signs and the other entries of \(U\) vanish.
Since \(\mathcal E\) is determined by \(W\), the same description of \(U\) holds after conditioning.

For \(A\subseteq\{0,\ldots,n-1\}\) write \(p(A)\) for the probability of a zero endpoint using just the digits of \(W\) outside \(A\).
In particular \(p(\varnothing)=\Pr(\mathcal E)\) and
\[
 a_{ij}=\frac{p(\{i,j\})}{4p(\varnothing)}\quad(i\ne j).
\]
We retain the single deletion terms in the [exponential moment calculation of C419, §1](Yin_C_G0419_v1.md#original-endpoint-conditioned-exponential-moments).
For any digit list with the above law put \(S=\sum_i W_i\lambda_i\) in \(\mathbb Z^d\) and take a real linear form \(Y=\sum_i u_iW_i\).
Here \(\lambda_i\) is the power basis column of \(\alpha^i\), and we will also use lists with one digit removed.
In the next calculation \(p\) refers to the current list.
Integration of integer characters on \([0,1]^d\) gives
\[
 \mathbb E[e^{tY}\mathbf1_{\{S=0\}}]=
 \int_{[0,1]^d}\prod_i
       \cos^2(\pi\theta\cdot\lambda_i-\mathrm i t u_i/2)\,d\theta .
\]
This follows by expanding the digit expectations and integrating each nonconstant character to zero.
At \(t=0\) each factor belongs to \([0,1]\), so deleting factors can only increase the integral.
In particular \(a_{ij}\ge1/4\).

For real \(s,v\) we have \(|\cos^2(s-\mathrm i v)|=\cos^2 s+\sinh^2 v\).
Taking absolute values inside the integral and expanding the finite product gives the upper bound
\[
 p(\varnothing)+\frac{t^2}{4}\sum_i u_i^2p(\{i\})+O(t^4)
\]
for each fixed list and form.
The linear term on the left vanishes by simultaneous sign reversal.
Its quadratic coefficient is \(\mathbb E[Y^2\mathbf1_{\{S=0\}}]/2\).
Comparison and then addition of the real and imaginary estimates give, for complex coefficients,
\[
 \mathbb E[|Y|^2\mathbf1_{\{S=0\}}]\le\tfrac12\sum_i |u_i|^2p(\{i\}).
\]
Apply this to the list omitting \(j\), so the probability in the sum becomes \(p(\{i,j\})\) in the original notation.
Multiply by \(\Pr(W_j=0)=1/2\) and divide by the original return probability.
This yields
\[
 \mathbb E\left[\mathbf1_{\{j\in J\}}
      \left|\sum_{i\ne j}u_iW_i\right|^2\ \middle|\ \mathcal E\right]
       \le \sum_{i\ne j}a_{ij}|u_i|^2.                                 \tag{10}
\]

Write \(Z(\beta)\) for the image of \(Z\) under \(\alpha\mapsto\beta\).
For \(j\in J\), the equality \(W(\beta^{-1})=0\) gives
\[
 \sum_{i>j} W_i\beta^{j-i}=-\sum_{i<j} W_i\beta^{j-i}.
\]
It follows from (7) that for \(|\beta|\le1\),
\[
 2Z(\beta)=\sum_{j\in J}U_j\sum_{i\ne j}W_i\beta^{|i-j|}.
\]
At an exterior root use \(Z(\beta)=-Z(\beta^{-1})\).
Averaging first over the signs on \(J\) removes all terms with distinct indices \(j\) in the squared modulus.
Applying (10) to the remaining terms proves
\[
 \mathbb E[|Z(\beta)|^2\mid\mathcal E]\le T_\beta/4,\qquad
 \mathbb E[\|Z\|_{\rm rms}^2\mid\mathcal E]
       \le \frac{1}{4d}\sum_\beta T_\beta\le\frac{n(n-1)}4,             \tag{11}
\]
where \(\|z\|_{\rm rms}^2=d^{-1}\sum_\beta |z(\beta)|^2\) counts both embeddings of every complex pair.

<a id="packing"></a>
## Counting differences in the space on which inversion acts by minus one

All \(T_\beta\) are positive by \(a_{ij}\ge1/4\) and \(n\ge2\).
Use the norm
\[
 \|z\|_T^2=\frac1d\sum_{\beta\in\Omega}|z(\beta)|^2/T_\beta
\]
on \(\mathbb Q(\alpha)\otimes_{\mathbb Q}\mathbb R\) in its embedding coordinates.
By (11) its conditional mean square at \(Z\) is at most \(1/4\).
Thus the ball of radius \(1/\sqrt2\) contains conditional mass at least \(1/2\).

The real subspace on which \(\iota\) acts by minus one has dimension \(g\).
Indeed the field generated by \(\alpha+\alpha^{-1}\) is fixed by \(\iota\) and has index two since \(\alpha\) satisfies the corresponding quadratic and \(\alpha\ne\alpha^{-1}\).
Over this field the basis \(1,\alpha-\alpha^{-1}\) exhibits the two eigenspaces, and real extension preserves their dimensions.
For a nonzero difference \(z\) of possible values of \(Z\), its field norm is a nonzero integer.
The arithmetic and geometric mean inequality gives
\[
 \|z\|_T^2\ge
 \left(\prod_\beta \frac{|z(\beta)|^2}{T_\beta}\right)^{1/d}\ge L^{-2}.
\]
In this \(g\)-dimensional space, disjoint open balls of radius \(1/(2L)\) centered at the possible values in the first ball lie in the ball of radius \(1/\sqrt2+1/(2L)\).
Volume comparison bounds their number by \((1+\sqrt2 L)^g\).

For each fixed common endpoint, \(Z\) is the difference of two independent copies of \(R(x)/4\) with the same conditional law.
The probability of a given difference is the inner product of that mass function with its translate.
Cauchy–Schwarz bounds it by the probability of zero difference.
Averaging over the common endpoint preserves this inequality for each difference.
The mass and cardinality bounds now give (3).

<a id="radii"></a>
## Dependence on the moduli of all roots

Let \(H=|J|\).
By (1), \(\Pr(\mathcal E)\ge e^{-o(n)}\) when \(n=d^2\) and \(\mu\to0\).
Unconditionally \(H\) is a sum of independent fair bits.
Its centered exponential moment at \(t\) is \(\cosh(t/2)^n\le e^{nt^2/8}\), by integrating \(\tanh u\le u\) for \(u\ge0\).
Markov's inequality at \(t=\pm4\epsilon\) bounds the probability of \(|H/n-1/2|\ge\epsilon\) by \(2e^{-2\epsilon^2n}\).
Dividing by \(\Pr(\mathcal E)\) gives convergence in conditional probability to \(1/2\) for every fixed \(\epsilon>0\).
Since \(0\le H/n\le1\),
\[
 T_\beta\le\sum_{i\ne j}a_{ij}
          =\mathbb E[H(H-1)\mid\mathcal E]=(1/4+o(1))n^2.
\]
This proves the stated upper bound for \(L\).

Put \(\ell_\beta=\bigl|\log|\beta|\bigr|\).
The inequalities \(1/4\le a_{ij}\le1\) give
\[
 T_\beta\asymp\sum_{k=1}^{n-1}(n-k)e^{-2k\ell_\beta}
               \asymp\frac{n^2}{1+n\ell_\beta}.                        \tag{12}
\]
For the upper bound use \(n^2\) and, when \(\ell_\beta>0\), the geometric sum \(n/(e^{2\ell_\beta}-1)\le n/(2\ell_\beta)\).
For the lower bound note that \(\ell_\beta\le\mu\) by reciprocity.
Eventually \(\ell_\beta\le1/4\).
Retain \(1\le k\le\lfloor n/(2(1+n\ell_\beta))\rfloor\), where \(n-k\ge n/2\), the exponential is at least \(e^{-1}\) and the number of terms is at least \(n/(4(1+n\ell_\beta))\) for \(n\ge4\).
Multiplication proves (5).
Since \(\sum_\beta\ell_\beta=2\mu\), the arithmetic and geometric mean inequality also yields
\[
 L\gg n/\sqrt{1+2n\mu/d}.                                             \tag{13}
\]
With just one exterior root, the \(d-2\) circle roots give \(T_\beta=(1/4+o(1))n^2\).
The other two factors lie between a constant times \(n\) and \(n^2\) by (12), so \(L=(1/2+o(1))n\) in this case.

<a id="holes"></a>
## Detecting each frequency at the holes

For this calculation take \(n=d^2\).
Before imposing \(\mathcal E\), extend the definition of \(q_i\) to every word by the formal power series \(W/P\) at zero, with \(q_i=0\) for \(i<0\).
The coefficients are integral because \(p_0=1\).
On \(\mathcal E\) they agree with the polynomial coefficients already used.
Form columns \(v'_j\) by the displayed formula for \(V\) at every \(j\), including those outside \(J\).
For a nonzero \(t\in(\mathbb Z/m\mathbb Z)^g\), \(m\ge2\), put
\[
 F_t(X)=\sum_{h=1}^{g-1}t_h(X^h+X^{d-h})+t_g X^g,\qquad
 A_j=t\cdot v'_j=[X^j]\bigl(F_t W/P\bigr)\pmod m .
\]
The first nonzero coefficient of \(F_t/P\) is at some \(b\in[1,g]\) and equals \(t_b\), by the constant term of \(P\).
Let \(\mathcal F_i\) be generated by \(W_0,\ldots,W_i\), with \(\mathcal F_{-1}\) trivial.
For \(b\le j<n\), the variable \(A_j\) is \(t_bW_{j-b}\) plus an \(\mathcal F_{j-b-1}\)-measurable term.
Every atom of \(t_bW_{j-b}\) has mass at most \(1/2\), even if \(t_b\) has additive order two.
Consequently \(Y_j=\mathbf1_{\{A_j\ne0\}}\) is \(\mathcal F_{j-b}\)-measurable and
\[
 \mathbb E[2^{-Y_j}\mid\mathcal F_{j-b-1}]\le3/4.
\]
Write \(N=n-b\), \(S=\sum_{j=b}^{n-1}Y_j\) and \(D=\sum_{j=b}^{n-1}Y_j\mathbf1_{\{W_j=0\}}\).
Successive conditioning in increasing digit order gives \(\mathbb E 2^{-S}\le(3/4)^N\).
Thus \(\Pr(S<N/4)\le 2^{N/4}(3/4)^N\).

For the second restriction, \(b\ge1\) makes \(Y_j\) measurable already at \(\mathcal F_{j-1}\).
The fresh digit \(W_j\) has probability \(1/2\) of being zero.
It follows that
\[
 \mathbb E\left[(4/3)^{Y_j}2^{-Y_j\mathbf1_{\{W_j=0\}}}
                   \ \middle|\ \mathcal F_{j-1}\right]=1,\qquad
 \mathbb E[(4/3)^S2^{-D}]=1.
\]
On \(S\ge N/4,\ D<N/16\) the last integrand is at least \((4/3)^{N/4}2^{-N/16}\).
Both failure probabilities are exponentially small in \(N\ge n/2\).
This use of the two filtrations allows dependence between the positions selected by \(Y_j\) and later readings.

Let \(\delta=1/32\).
A union bound over all \(2\le m\le64n\) and all their nonzero frequencies costs at most \((64n)^{g+1}\).
Since \(g\log(64n)=o(n)\), dividing the failure bound by (1) shows that outside conditional probability \(O(e^{-c n})\),
\[
 \#\{j\in J:t\cdot v'_j\ne0\bmod m\}\ge\delta n
        \quad(2\le m\le64n,\ t\ne0\bmod m).                           \tag{14}
\]
Here and below the positive absolute constants \(c,C\) may change.
In particular \(V\) has full row rank modulo two on this event.

<a id="frequencies"></a>
## Counting frequencies with small residues

Fix a word satisfying (14) and a modulus \(2\le m\le64n\).
Put \(v_j=v'_j\) on \(J\) and \(v_j=0\) elsewhere for the rest of the modular calculation.
Let \([a]_m\) denote the representative in \((-m/2,m/2]\) and set
\[
 B_m(t)=\frac1n\sum_{j=0}^{n-1}[t\cdot v_j]_m^2.
\]
Every nonzero frequency has \(B_m(t)\ge\delta\).
We will use
\[
 \#\{t:B_m(t)\le u\}\le 2(4e^4\sqrt{1+u})^{128g}\qquad(u\ge0).          \tag{15}
\]

Sample \(k=128g\) independent uniform indices with replacement from \(0,\ldots,n-1\).
For each prime \(p\mid m\), until the sampled columns span \(\mathbb F_p^g\), choose a nonzero linear functional over \(\mathbb F_p\) annihilating the current span.
By (14) at \(p\), the conditional probability of raising the rank at the next draw is at least \(\delta\).
Count a success at every rank increase and at every draw after full rank.
For the number \(S_p\) of successes, successive conditioning gives \(\mathbb E 2^{-S_p}\le(1-\delta/2)^k\).
Failure of full rank implies \(S_p<g\), so its probability is at most \(2^g e^{-2g}\).
There are at most \(\log_2(64n)\) primes to consider, where \(\log_2\) denotes the base two logarithm.
For all sufficiently large \(d\), simultaneous full rank thus has probability at least \(3/4\), uniformly in \(m\).

On simultaneous full rank the list of sampled readings modulo \(m\) determines \(t\).
Indeed a nonzero kernel would contain an element of prime order \(p\mid m\), obtained by multiplying an element by its order divided by \(p\).
Such an element has the form \((m/p)t'\) with \(t'\ne0\bmod p\) and would annihilate every sampled column modulo \(p\) after canceling \(m/p\).
For any fixed \(t\) with \(B_m(t)\le u\), the sum of squares of its sampled representatives has mean at most \(ku\).
It is at most \(4ku\) with probability at least \(3/4\), including the immediate case \(u=0\).
Thus each such \(t\) satisfies this bound on an injective sample with probability at least \(1/2\).
For each injective sample, the number satisfying the bound is at most the number of \(z\in\mathbb Z^k\) with \(\sum z_i^2\le4ku\).
Weighting these vectors by \(\exp(-\sum z_i^2/(1+u))\) bounds this number by
\[
 e^{4k}\left(\sum_{a\in\mathbb Z} e^{-a^2/(1+u)}\right)^k
 \le (4e^4\sqrt{1+u})^k .
\]
For the last inequality compare the sum on the positive integers with the integral on the positive half-line and use \(\int_0^\infty e^{-s^2}\,ds\le 1+e^{-1}\).
Averaging the count over samples proves (15).

<a id="uniform"></a>
## Simultaneous congruences for the signs

Conditional on \(W\), write \(U_j=1-2\xi_j\) for \(j\in J\) with independent fair bits \(\xi_j\).
If \(V\mathbf1\) has an odd entry, the target congruence is impossible for every \(m\).
Otherwise it is equivalent to \(V\xi\equiv V\mathbf1/2\bmod m\).
For this even case put \(s=V\mathbf1/2\) and \(e_m(a)=\exp(2\pi\mathrm i a/m)\).
Summing the finite geometric series for each coordinate of the indicator and averaging over the independent bits gives
\[
 m^g\Pr(VU_J\equiv0\bmod 2m\mid W)
  =\sum_{t\in(\mathbb Z/m\mathbb Z)^g} e_m(-t\cdot s)
       \prod_{j=0}^{n-1}\frac{1+e_m(t\cdot v_j)}2 .
\]
Factors at \(j\notin J\) are one by the zero extension of the columns.
The zero frequency contributes one, and taking absolute values of the other products yields
\[
 \left|m^g\Pr(VU_J\equiv0\bmod 2m\mid W)-1\right|
 \le\sum_{t\ne0\bmod m}\prod_{j=0}^{n-1}
            |\cos(\pi[t\cdot v_j]_m/m)|
 \le\sum_{t\ne0\bmod m}e^{-2nB_m(t)/m^2}.                              \tag{16}
\]
Here \(|1+e_m(a)|/2=|\cos(\pi[a]_m/m)|\).
For \(|x|\le1/2\) we have \(\cos(\pi x)=1-2\sin^2(\pi x/2)\le e^{-2x^2}\) by concavity of sine on \([0,\pi/2]\).

On (14) the direct estimate of the last sum by \(m^g e^{-2\delta n/m^2}\) suffices for \(m^2 g\log(2m)=o(n)\).
For the larger range in (4), group \(B_m(t)\) into \([2^l\delta,2^{l+1}\delta)\), \(l\ge0\).
By (15) the logarithm of the number in any nonempty group is at most \(1024g\,2^l\), using \(1+2^{l+1}\delta\le2^{l+1}\) and \(l+1\le2^l\).
Since \(n/m^2\ge 2^{16}g\), the contribution of the group is at most \(\exp(-\delta 2^l n/m^2)\).
Summing using \(2^l\ge l+1\) gives \(O(e^{-\delta n/m^2})\).

On the exceptional words in (14) the error from the parity indicator is at most \(m^g\) after scaling the probability by \(m^g\).
Their conditional contribution is \(O(e^{-c n})\) uniformly since \(m\le64n\) and \(g\log(64n)=o(n)\).
Averaging over returns and using (9) gives (4), with \(m=1\) immediate.

<a id="witness"></a>
## Four solutions modulo four and none modulo eight

Take the [degree ten polynomial of C904 v248](Yin_C_G0904_v248.md#statement) and the quotient
\[
 P=X^{10}+X^9-X^7-X^6-X^5-X^4-X^3+X+1,\qquad
 Q=1-X^2+X^3-X^4+X^5.
\]
We use only the displayed coefficients and can work directly in \(\mathbb Z[X]/(P)\) for this example.
With \(n=16\), multiplication gives the ascending coefficients
\[
 W=(1,1,-1,-1,-1,0,0,0,0,1,0,-1,-1,0,0,1).
\]
In column order \(5,6,7,8,10,13,14\), the equations (2) have matrix
\[
 V=
 \begin{pmatrix}
 -1& 1& 0& 0& 0&-1&1\\
  1&-1& 1& 1&-1& 1&0\\
 -1& 1& 0& 1& 1& 0&0\\
  0& 0& 1&-2&-1& 0&0\\
  1& 0&-1& 1& 1& 0&0
 \end{pmatrix}.
\]
Modulo two the columns indexed by \(14,13,6,5,7\) successively introduce coordinates \(1,2,3,5,4\).
The row sums are \(0,2,2,-2,2\).
Thus the congruence modulo four reduces to five independent equations modulo two for the seven bits \(\xi\).
Exactly \(2^{7-5}=4\) of the \(128\) sign choices work.

The sum of the absolute entries in each row is less than eight, so a solution modulo eight would solve the exact equations.
Row four forces \(U_7=U_8=-U_{10}\).
Row five then gives \(U_5=U_8\) and row three gives \(U_6=U_5\).
Row two would require \(3U_8+U_{13}=0\), which is impossible for signs.
This gives zero solutions modulo eight and zero exact solutions for this one return.

For the distinction from the highest lags, the same \(P\) with \(n=11,\ Q=1\) has holes \(2,8\).
The choice \(U_2=-U_8\) gives (2) although the coefficient of \(X^{10}\) in \(W(X)W(X^{-1})\) is one.

<a id="lifts"></a>
## The compulsory excess over successive powers of two

All probabilities in (6) are positive by (3).
The congruence events are nested and \(\rho_{2m}/\rho_m\) is the conditional probability of solving the next congruence given the preceding one on the same return and signs.
Telescoping gives
\[
 \sum_{m=m_0,\,2m_0,\ldots,m_*/2}
       \log\frac{2^g\rho_{2m}}{\rho_m}
   =g\log(m_*/m_0)+\log\rho_{m_*}-\log\rho_{m_0}.
\]
By (4), \(m_0^g\rho_{m_0}\le1+o(1)\) uniformly, and (3) bounds \(\rho_{m_*}\) from below.
This proves (6).
For example take \(m_0\) to be the largest power of two at most \(d^{1/3}\) and \(32n\le m_*<64n\).
These choices satisfy the hypotheses for all sufficiently large \(d\).
One can also take the first power of two at least \(8(1+\sqrt2 L)\), which exceeds the allowed initial scales by (13).
In either case there are \(O(\log n)\) summands with total at least \(g\log8-\log2-o(1)\).
At some step \(2^g\rho_{2m}/\rho_m\ge\exp(cg/\log n)\) for an absolute \(c>0\).

<a id="limits"></a>
## What an upper bound would need to control

By the [strict record reduction of C933 v35, (9)](Yin_C_G0933_v35.md#records), failure of the unrestricted gap supplies a sequence of monic records of degree \(d\) with \(0<\mu\to0\).
Each attains the least positive total measure through its own degree and lies strictly below the minimum through degree \(d-1\).
Eventually these records meet all the hypotheses above, and every positive power of their generating unit retains degree \(d\).
In particular no restriction on the signature entered (1)–(6).
The contribution of \(W=0\) to \(\rho_\infty\) is \(2^{-n}/\Pr(\mathcal E)=\exp(-n\log2+o(n))\), negligible compared with (3).

Integrality matters in both the endpoint count and the separation of differences.
For the [rational examples of C984 v5](Yin_C_G0984_v5.md#statement) the primitive minimal polynomial has leading coefficient \(p^{\lceil d^9\rceil}>1\).
A nonzero ternary difference with leading coefficient \(\pm1\) cannot vanish at such a root, since after changing sign it would be a monic integer polynomial making the root integral.
There \(\Pr(\mathcal E)=2^{-n}\), which would invalidate the passage to the conditional estimate (14).

For the powers of two \(m_0\asymp d^{1/3}\), \(32n\le m_*<64n\) above, a sufficient upper bound on a subsequence of every shrinking strict record sequence would be
\[
 \sum_{m=m_0,\,2m_0,\ldots,m_*/2}
       \log\frac{2^g\rho_{2m}}{\rho_m}\le g\log2.
\]
This would contradict (6).
The first unsupported implication is from strict minimality and shrinking measure to control of the conditional probabilities beyond (4) strong enough to give this upper bound.
The proof of (16) uses independent signs given the difference word.
Conditioning further on a preceding congruence can destroy that independence.
Also the suppression supplied by (14) for an individual frequency in (16) has exponent of order \(n/m^2\), which tends to zero at \(m\asymp n\).
The finite example separates rank from exact solvability for one word and supplies no estimate of the aggregate probability at those scales.

## Assessment history

### Decision ordered-correlations

| Field | Value |
| --- | --- |
| date | 2026-12-30T12:13 |
| status | proved |
| reason | I adopt (1)–(6) and the examples after R2876. I checked the central coefficient, the conditional moment using a deleted digit, the switch of direction at exterior roots and the passage to composite moduli. The dyadic sum is a necessary lower bound. After conditioning on a preceding congruence the unused signs need not be independent, so the upper estimate that would contradict this lower bound remains open. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C1001 v1](#statement) | An ordered quadratic equality on endpoint returns, its exact integral equations and uniformity for a first range of congruences, with a necessary excess over uniform lifting. |
| argument | [Returns](#endpoints) | Counting endpoints and expanding the ordered sum. |
| argument | [Integral coordinates](#basis) | Equations for the quotient of the word difference. |
| argument | [First congruence](#parity) | Divisibility and the central parity. |
| argument | [Second moment](#moment) | Conditioning on a deleted digit at each hole. |
| argument | [Counting differences](#packing) | The subspace on which inversion acts by minus one. |
| argument | [Root moduli](#radii) | Dependence on the archimedean distances. |
| argument | [Residues](#holes) | Frequency detection at common letters. |
| argument | [Counting small frequencies](#frequencies) | An injective sample over a composite modulus. |
| argument | [Uniformity](#uniform) | Joint congruences conditional on a return. |
| argument | [Finite examples](#witness) | Lifting and a separation from ordinary lags. |
| argument | [Dyadic sum](#lifts) | Accumulated excess over powers of two. |
| argument | [Scope](#limits) | The remaining upper bound at growing moduli. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#mahler-measure) | Total logarithmic measure. |
| dependency | [C281 v1](Yin_C_G0281_v1.md#norm-grid-support-bound) | Counting the possible endpoints of the bit words. |
| dependency | [C419 v1](Yin_C_G0419_v1.md#original-endpoint-conditioned-exponential-moments) | Exponential moment method with the deletion terms retained. |
| dependency | [C904 v248](Yin_C_G0904_v248.md#statement) | Degree ten input for the finite computation. |
| dependency | [C933 v35](Yin_C_G0933_v35.md#records) | Reduction to strict records. |
| dependency | [C984 v5](Yin_C_G0984_v5.md#statement) | Nonmonic rational examples. |
| support | [C933 v93](Yin_C_G0933_v93.md#cofactor) | Ordinary colored lags. |
| support | [C933 v93](Yin_C_G0933_v93.md#statement) | Comparison of the two conditions. |
| review | [R2876](../audits/reviews/Yin_R_G2876_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |

## Current assessment

[Selected decision](#decision-ordered-correlations)
