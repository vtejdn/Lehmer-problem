---
author: Yin
---

# A trace bound for signed paths with periodic block lengths and arbitrary signs

<a id="origin"></a>
## Can the cyclotomic factors account for the missing second moment?

On 29 December 2026 UTC I investigated [mixtures of alternating blocks](../strategies/Yin_S_G0065.md#mixtures) as a research delegate for Sheng Yin under [the individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) of [Lehmer's problem](../tasks/Yin_T_G0002_v1.md#contract).
The coordinating researcher pointed out the deficit in the trace of the square and asked how to control the contribution of the cyclotomic factors.
The [discriminant estimate for a squarefree product](Yin_C_G0147_v259.md#product) gives a quantitative answer in terms of the largest root multiplicity.
Reduction modulo two removes the signs, so a period in the lengths alone lets us bound that multiplicity.
When arbitrary blocks precede and follow the repetitions, we identify the exceptional arrangement of lengths that can defeat this method.

<a id="statement"></a>
## A lower bound in terms of multiplicity

Use the [paths of C989 v2](Yin_C_G0989_v2.md#statement) with \(r\ge1\) blocks of lengths \(m_i\ge2\) and \(d=\sum_i m_i\).
Within each block put \(h_j=\sigma(-1)^{j-1}\) in local coordinates, using an independent sign \(\sigma\) for each block.
The tridiagonal matrix \(J\) has diagonal entries \(h_j\) at the ends and \(2h_j\) in the interior, superdiagonal one, and subdiagonal minus one within each block and an independent sign \(b\) at each join.
Put
\[
  Q(t)=\det(tI-J),\qquad P(z)=z^d Q(z+z^{-1}),\qquad \mu=m(P)
\]
with [total logarithmic Mahler measure](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization) and natural logarithms.
Let \(K_0\) be the largest root multiplicity of \(Q\) over \(\mathbb C\) and \(K\) the largest root multiplicity of its reduction over \(\overline{\mathbb F}_2\).

For every \(K_0\le L\le d\), in particular for \(L=K\), we have
\[
  \begin{aligned}
  2r+2&\le 24\mu+2\mathrm e^2
       \sqrt{d\left(L\log(4\mathrm e d/L)+2\mu\right)},\\
  \mu&\ge \frac{r^2}{8\mathrm e^4 d}
                 -\frac L2\log(4\mathrm e d/L).
  \end{aligned}                                                       \tag{1}
\]
On a sequence with \(d\to\infty\), bounded \(d/r\) and \(\mu=o(d)\), some fixed cyclotomic factor of \(P\) must have multiplicity at least \(c d\) on a subsequence for some \(c>0\).

<a id="periodic"></a>
## Periods in the lengths

Call a list of lengths periodic with period size \(p\) if it is any finite consecutive part of a doubly infinite repetition of a nonempty list whose lengths sum to \(p\).
Thus the first and last blocks are complete, but neither end has to coincide with the designated start of a period.
There is no periodicity assumption on any signs.
Then
\[
                          K\le 68 p^2 .                             \tag{2}
\]
In particular, as \(d\to\infty\) with \(d/r\) bounded and \(p=o(\sqrt d)\), we have \(\liminf\mu/d>0\).
For each fixed bound on \(p\) there is a uniform positive gap above zero.
Without assuming bounded \(d/r\) we still have \(\mu\gg r^2/d\) whenever \(p^4\log d=o(d)\).

<a id="ends"></a>
### Arbitrary additional blocks at either end

More generally take \(n\ge0\) copies of one nonempty list with sum \(p\), preceded and followed by arbitrary lists of lengths with combined sum \(s\ge0\).
Both additional lists can be empty, and \(d=np+s>0\).
Put \(B=p+s\).
Then
\[
                            K\le17 B^2                              \tag{3}
\]
unless **all** the following conditions hold.

* We have \(s>0\), \(g=\gcd(p,s)\), \(p/g\) odd and \(2^{v_2(d)}>B\), where \(v_2(d)\) is the exponent of two in \(d\).
* There is a list of at least two lengths with sum \(g\) such that the given list is obtained by taking \(j=d/g\) copies and merging the last block of each copy with the first block of the next, adding their lengths.
* For that shorter list let \(F\) be its trace polynomial reduced modulo two.
  There is a monic polynomial \(H\in\mathbb F_2[t]\) of degree \(g\) such that the given reduction is \(F u_{j-1}(H)\), where \(u_{-1}=0,\ u_0=1,\ u_{i+1}(x)=x u_i(x)-u_{i-1}(x)\).

In particular, with bounded \(d/r\) and \(B=o(\sqrt d)\), these exceptions are necessary eventually for \(\mu=o(d)\) as \(d\to\infty\).
The [examples below](#examples) distinguish high multiplicity after reduction from actual cyclotomic multiplicity.

<a id="trace"></a>
## The second moment and the squarefree factors

The diagonal squares sum to \(4m-6\) in a block of length \(m\), and the internal edges contribute \(-2(m-1)\) to the trace of the square.
Each trace \(\lambda\) contributes \(\lambda^2-2\) to the sum of the squares of its two lifts.
Counting roots with multiplicity gives
\[
     \sum_{P(\alpha)=0}\alpha^2=\operatorname{tr}(J^2)-2d
                          =-4r+2\sum_{\rm joins}b\le-2r-2.           \tag{4}
\]
By [the spectral bound in v2](Yin_C_G0989_v2.md#maximum), \(|\lambda|<2\), so the lifts are distinct within each pair and have modulus less than \(1+\sqrt2\).
Consequently \(K_0\) is also the largest root multiplicity of \(P\).
By [Gauss's lemma](../audits/literature/Hun74/readme.md#primitive-products), the monic irreducible factors over \(\mathbb Q\) of each of these monic integral polynomials are integral.
The factor of \(Q\) giving \(K_0\) remains nonconstant after reduction, so \(K\ge K_0\).

Write \(P=\prod_{i=1}^{K_0}A_i\), taking \(A_i\) to be the product of the distinct monic irreducibles occurring at least \(i\) times.
Write \(N_i=\deg A_i,\ h_i=m(A_i)\) and \(w_\alpha=\alpha/\max(1,|\alpha|)^2\).
Each \(A_i\) has distinct roots and absolute discriminant at least one.
Using the second Fourier term of [C147 v259, (12)](Yin_C_G0147_v259.md#product) with smoothing parameter \(1/N_i\), equivalently [C147 v225, (21)](Yin_C_G0147_v225.md#discriminant) with radius \(\exp(-2/N_i)\), gives
\[
  \frac{\exp(-4/N_i)}2
       \left|\sum_{A_i(\alpha)=0}w_\alpha^2\right|^2
              \le N_i\big(\log(2N_i)+1+2h_i\big).
\]
Here \(1-\exp(-2/N_i)\ge1/(2N_i)\).
For \(|\alpha|>1\) the difference \(|\alpha^2-w_\alpha^2|\) is at most \(4|\alpha|^2\log|\alpha|\le24\log|\alpha|\).
Summing and applying Cauchy–Schwarz with \(\sum_i N_i=2d,\ \sum_i h_i=\mu\), we obtain
\[
   \left|\sum_{P(\alpha)=0}\alpha^2\right|
   \le 24\mu+2\mathrm e^2\sqrt{d\left(\sum_i\log(2\mathrm e N_i)+2\mu\right)}.
\]
By concavity the sum of logarithms is at most \(K_0\log(4\mathrm e d/K_0)\), and \(x\log(4\mathrm e d/x)\) increases on \(0<x\le d\).
This gives the first inequality of (1).
If \(24\mu<r\), the square root term with its coefficient exceeds \(r\), giving the second inequality.
Otherwise \(\mu\ge r/24\ge r^2/(8\mathrm e^4d)\), which suffices.

Under the sequence assumptions following (1), \(K_0/d\) is bounded away from zero since \(x\log(4\mathrm e/x)\to0\) at zero.
Choose an irreducible factor of \(P\) of multiplicity \(K_0\).
It has bounded degree, measure at most \(\mu/K_0=o(1)\), and roots of bounded modulus.
Its integral coefficients are bounded by the elementary symmetric sums, so a fixed factor recurs on a subsequence.
It has zero logarithmic measure and nonzero constant term and is cyclotomic by [Kronecker's theorem](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization).

<a id="transfer"></a>
## Reduction to one period over the binary field

Work now over \(\mathbb F_2\).
A block of length \(m\) gives the diagonal word \(1\,0^{m-2}\,1\), and every subdiagonal sign becomes one.
For a word \(\delta_1\cdots\delta_a\) set
\[
  L_\delta=\begin{pmatrix}t+\delta&1\\1&0\end{pmatrix},
  \qquad M(\delta_1\cdots\delta_a)=L_{\delta_a}\cdots L_{\delta_1}.
\]
The empty word gives the identity.
By the determinant recurrence for the path, the upper left entry is its monic characteristic polynomial.
For \(a\ge1\) the upper right and lower left entries are the monic polynomials after deleting the first or the last letter respectively.
The lower right entry is zero for one letter and otherwise is the polynomial after deleting both ends.
The determinant is one.
The matrix determines the word since division of the upper left entry by the lower left entry gives \(t+\delta_a\) as quotient, after which we can remove the last letter and repeat.

In the setting of (3) let \(M\) be the matrix of the period and \(M_i\) the full matrix with \(i\) copies of the period and the two given additional lists.
Let \(T=\operatorname{tr} M\) and \(a_i=(M_i)_{11}\), monic of degrees \(p\) and \(ip+s\) respectively.
Every entry sequence of \(M_i\) satisfies \(x_{i+2}=T x_{i+1}+x_i\) by the identity \(M^2=T M+I\).

Use the quadratic field \(\mathcal E=\mathbb F_2(t,\lambda)\) with \(\lambda+\lambda^{-1}=T\).
The equation has no rational root, since a rational root and its inverse would both be integral over \(\mathbb F_2[t]\), hence polynomials and therefore constants.
We take the Laurent expansion at infinity with \(\deg_\infty\lambda=p\), where \(\deg_\infty\) denotes the largest power of \(t\) present.
Indeed iterating \(x\mapsto T+1/x\) from \(T\) preserves the leading term and lowers the degree of consecutive differences by \(2p\), so gives this root coefficient by coefficient.
Write a bar for the involution sending \(\lambda\) to \(\lambda^{-1}\).

Set
\[
   A=a_1+\lambda^{-1}a_0,\qquad
   N=A\bar A=a_1^2+T a_0a_1+a_0^2,\qquad R=A/\bar A .
\]
Then \(\deg_\infty A=B\), \(N\ne0\) and \(\deg N<2B\) by leading term cancellation.
In particular \(h=\deg_\infty R=2B-\deg N>0\).
The recurrence gives
\[
  T a_i=A\lambda^i+\bar A\lambda^{-i},\qquad
  D_i=R\lambda^{2i},\qquad
  D_i+D_i^{-1}=\frac{T^2a_i^2}{N}.                                   \tag{5}
\]

<a id="power"></a>
## Bounding multiplicity before large powers of two occur

Let \(q\) be the largest power of two for which \(D_n=Z^q\) in \(\mathcal E\).
It exists since \(q\) must divide \(h+2np>0\) by the degree at infinity.
We shall prove
\[
                 q\le 2B\quad\Longrightarrow\quad K\le17B^2.         \tag{6}
\]

Use the formal derivative in \(t\), extended by \(\lambda'=\lambda T'/T\) as follows by differentiating its equation.
An element \(x+y\lambda\) with rational \(x,y\) has zero derivative precisely when \(x'=0\) and \((yT)'=0\).
A rational function with zero derivative is a square, since its coprime numerator and denominator must both have zero derivative.
As \(\lambda/T=((\lambda+1)/T)^2\), the element itself is then a square.
Thus \(Z'\ne0\) by maximality.
Also \(Z\bar Z=1\) since this holds after raising to \(q\).

The logarithmic derivative \(Y=Z'/Z\) is a nonzero rational function with numerator degree at most \(7B\) in lowest terms.
To see this write \(2n=bq+c,\ 0\le c<q\), set \(E=Z\lambda^{-b}\) and put \(U=E+E^{-1}\).
We have
\[
 U^q=R\lambda^c+R^{-1}\lambda^{-c}
          =\frac{A^2\lambda^c+\bar A^2\lambda^{-c}}{N}.
\]
The numerator is a polynomial by expansion in the sums \(\lambda^j+\lambda^{-j}\), which obey the same recurrence with coefficient \(T\).
Its degree is at most \(2B+cp\), and it is nonzero since \(h+cp>0\).
The function \(U\) is rational because \(E\bar E=1\).
In lowest terms its numerator and denominator have degree at most \(3B\), by taking degrees of the \(q\)-th powers.
In characteristic two \(U'/U=E'/E\), whence
\[
                          Y=bT'/T+U'/U.
\]
Combining the denominators \(T\) and the numerator and denominator of \(U\) proves the stated degree bound.

Fix a monic irreducible polynomial and use its order of divisibility \(\operatorname{ord}\) on rational functions.
Write \(m=\operatorname{ord} a_n\) and \(w=\operatorname{ord}(Z+Z^{-1})\).
Equation (5) gives \(qw\ge2m-2B\).
Suppose \(w>2p\).
Writing \(Z=x+y\lambda\), we have \(yT=Z+Z^{-1}\) and \(x^2+xyT+y^2=1\).
Thus \(\operatorname{ord} y\ge w-p\), and \(x\) must have order zero since negative or positive order would contradict this norm identity.
It follows that
\[
  (x+1)^2=xyT+y^2,\qquad
             \operatorname{ord}(x+1)\ge w/2 .
\]
Comparison of the rational components of \(Z'=YZ\) gives \(x'=Yx\).
Differentiation lowers the order by at most one, so \(w/2-1\le\operatorname{ord}Y\le7B\).
This upper bound on \(w\) also holds when \(w\le2p\).
Consequently \(m\le B+q(7B+1)\), at most \(17B^2\) if \(q\le2B\).
Irreducible polynomials over \(\mathbb F_2\) are separable since a zero derivative would give a square, proving (6).

<a id="dependence"></a>
## When the two algebraic functions are powers of the same element

Suppose now that \(q>2B\).
By (5), \(T^2a_n^2/N\) is a \(q\)-th power of a rational function.
Its denominator in lowest terms has degree at most \(2B\), so it is a polynomial.
In particular \(D_n\) and its inverse are integral over \(\mathbb F_2[t]\) by their common quadratic equation.
The same is true of \(\lambda,\lambda^{-1}\) and thus of \(R,R^{-1}\).
Indeed products of the powers below the degrees of the monic equations span a finitely generated module containing one and stable under multiplication by every element of the ring they generate.
Represent multiplication by such an element on the generators by a matrix.
The determinant of the element times the identity minus that matrix kills all generators by the adjugate formula, giving a monic equation.
Any rational integral element is a polynomial by clearing coprime denominators.

The element \(R^p\lambda^{-h}\) has degree zero at infinity and leading coefficient one.
Its sum with its inverse is rational by the involution and integral by the preceding argument.
The constant terms cancel at infinity, so this polynomial is zero.
It follows that
\[
                         R^p=\lambda^h .                            \tag{7}
\]
As \(q\mid 2np+h\), write \(h=2u\), put \(g=\gcd(p,u)\) and write \(\ell=p/g,\ k=u/g\).
Then \(\ell\) is odd, since otherwise \(k\) is odd and the power of two dividing \(2g(n\ell+k)\) is at most \(2g\le2B\).
Taking the \(g\)-th root of (7) gives \(R^\ell=\lambda^{2k}\).
Indeed the only Laurent series over \(\mathbb F_2\) of finite multiplicative order is one.
A nontrivial series of leading term one retains a nonzero first correction under odd powers, and squaring preserves nontriviality.

Choose integers \(v,w\) with \(2kv+\ell w=1\).
For \(y=R^v\lambda^w\) we get
\[
       y^\ell=\lambda,\qquad y^{2k}=R,\qquad
       H=y+y^{-1}\in\mathbb F_2[t],\qquad \deg H=g .
\]
The polynomial assertion follows from integrality and invariance under the involution.
For \(j_i=i\ell+k\) put \(U_i=u_{j_i-1}(H)\), \(V_i=u_{j_i-2}(H)\).
By the recurrence,
\[
 y^{j_i}+y^{-j_i}=H U_i,\qquad U_i^2+H U_iV_i+V_i^2=1 .
\]
The second identity follows also by stepping back to \(u_0,u_{-1}\).
Using (5) now gives
\[
               a_i=F U_i,\qquad F^2=NH^2/T^2,                     \tag{8}
\]
where the ratio \(F=a_i/U_i\) is independent of \(i\) by injectivity of squaring.
In fact \(U_0,U_1\) are coprime.
A common root would give a value of \(H\) at which \(u_{k-1}\) and \(u_{\ell+k-1}\) both vanish.
At value zero this would require both indices \(k,\ell+k\) to be even, impossible since \(\ell\) is odd.
At a nonzero value write it as \(\xi+\xi^{-1}\) over the algebraic closure.
The recurrence would give \(\xi^{2k}=\xi^{2(\ell+k)}=1\), hence \(\xi=1\) and the value zero after all.
Thus \(F\) is a polynomial.

<a id="differentiation"></a>
## Recovering the matrix from the powers

The sequences \(U_i,V_i\) satisfy the same recurrence as \(a_i\), since \(y^\ell=\lambda\).
They are linearly independent even on either parity of \(i\).
Indeed the ratios \(V_i/U_i\) are distinct, since \(u_{j-2},u_{j-1}\) are coprime by the recurrence and the degrees of the denominators after substitution of \(H\) strictly increase with \(j\).
There are therefore matrices \(W,X\) over \(\mathbb F_2(t)\) with
\[
           M_i=W U_i+X V_i,\qquad W_{11}=F,\quad X_{11}=0.         \tag{9}
\]
Comparing determinants with \(U_i^2+HU_i V_i+V_i^2=1\) gives
\[
          \det W=\det X=1,\qquad \operatorname{tr}(W X^{-1})=H .
\]
This follows by dividing the homogeneous quadratic identity by \(U_i^2\) and using the distinct ratios.

The diagonal word of every full path here has an even number of ones.
For the derivation \(\partial=t(t+1)d/dt\) and the matrix \(C=\left(\begin{smallmatrix}1&1\\1&0\end{smallmatrix}\right)\), direct multiplication gives
\[
 \partial L_\delta=C L_\delta+L_\delta C+(t+1+\delta)L_\delta .
\]
The product rule cancels the internal occurrences of \(C\).
Writing \(d_i=ip+s\) gives
\[
                   \partial M_i=C M_i+M_i C+d_i(t+1)M_i.            \tag{10}
\]
Choose the parity of \(i\) for which \(j_i\) is even.
On this subsequence \(V_i\) is a square and \(U_i\) is \(H\) times a square by the parity of the powers in \(u_a(x)\).
Thus \(\partial V_i=0,\ \partial U_i=(\partial H/H)U_i\), and \(d_i\) has fixed parity.
Comparing the coefficients of \(V_i\) in (9)–(10) yields
\[
                         \partial X=C X+X C+d_i(t+1)X .
\]
The upper left entry gives \(X_{12}=X_{21}\), so both are one by the determinant.
The upper right entry then gives
\[
       X=\begin{pmatrix}0&1\\1&b_*\end{pmatrix},\qquad
       b_*=1+d_i(t+1)\in\{1,t\}.                                    \tag{11}
\]

Now \(W\) has polynomial entries by (9) and the coprimality of \(U_0,U_1\).
Write \(f=\deg F=s-u+g\) by (8).
Both off-diagonal entries of \(W\) have degree less than \(f\), since in (9) they give entries of degree \(d_i-1\) and \(\deg V_i<\deg U_i=d_i-f\) for large \(i\).
As \(H=b_* F+W_{12}+W_{21}\), we have \(f=g-1\) for \(b_*=t\), and \(f=g\) for \(b_*=1\).
The matrix \(W X^{-1}\) has determinant one and trace \(H\), so its power recurrence gives
\[
                     M_i=(W X^{-1})^{j_i-1}W .                     \tag{12}
\]

<a id="words"></a>
## Which words give these powers?

We first show that \(W\) is itself the transfer matrix of a binary word of length \(f\).
Take large \(i\) and let \(W'\) be the matrix of the final \(f\) letters of the full word.
For the two coordinate vectors \(e_1,e_2\), (9) gives
\[
   (W')^{-1}M_i e_1=U_i (W')^{-1} W e_1+V_i(W')^{-1}e_2 .
\]
The left side is the first column of the remaining prefix matrix, with entries monic of degrees \(d_i-f=\deg U_i\) and \(d_i-f-1\).
On the right the last term has upper entry of degree less than \(\deg U_i\) and monic lower entry of degree \(\deg U_i-g+f\).
Here and below the degree of zero is taken to be \(-\infty\).
Comparing the polynomial quotients on division by \(U_i\) gives
\[
    (W')^{-1}W e_1=(1,\epsilon)^{\mathsf T},\qquad
                    \epsilon=\mathbf 1_{f=g}.
\]
Thus \(W\) and \(W'\left(\begin{smallmatrix}1&0\\\epsilon&1\end{smallmatrix}\right)\) have the same first column and determinant one.
The second columns can differ only by a polynomial multiple of that first column, necessarily zero since their upper entries have degree less than \(f\).
For \(f=g\ge1\) this right multiplication toggles the first letter, since
\[
       Y=\begin{pmatrix}1&0\\1&1\end{pmatrix}
              \quad\text{satisfies}\quad
              L_\delta Y=Y^{\mathsf T}L_\delta=L_{\delta+1}.
\]
For \(f=g-1\) we have \(W=W'\), which includes the empty word.

A binary word of complete blocks with some zero has odd initial and terminal runs of ones and even internal runs of ones.
Indeed a block with zeros supplies a single one on each side and a block without zeros supplies two ones.
Conversely these run lengths specify the list uniquely by pairing the remaining ones into blocks of length two after accounting for the two ones adjacent to each maximal zero run.
A word consisting only of ones corresponds to complete blocks precisely for even length.

If \(b_*=t\) then \(X^{-1}=L_0\).
Equation (12) repeats the word of \(W\), inserting a zero between copies.
The empty word would give a path of zeros.
For a nonempty word its initial run of ones must be odd, yet the same run in an interior copy must be even.
Here one can take arbitrarily large \(i\), and equality of matrices entails equality of words.
This rules out \(b_*=t\).

It follows that \(b_*=1,\ f=g,\ u=s>0\), so \(g=\gcd(p,s)\) and \(j_i=d_i/g\).
Also \(q\mid 2np+h=2d\), so \(2^{v_2(d)}>B\).
Now \(X^{-1}=Y Y^{\mathsf T}\), and (12) toggles the two letters facing one another at every join of copies.
If \(g=1\), every interior letter is toggled twice.
To have initial and terminal ones the original letter must be zero, giving a single block for all large \(i\), whereas the number of blocks tends to infinity.
For \(g\ge2\) the word of \(W\) starts and ends with one, since the outer letters are untouched.
If it has zeros, the initial and terminal runs of ones in the full path give the same runs in the word of \(W\), and each of its internal runs occurs unchanged.
If it consists only of ones, the initial run of the full path has length \(g-1\), so \(g\) is even.
In either case \(W\) comes from a list of complete blocks.
A single block in that list would again give a single block for the full path, since every facing pair of ones becomes two zeros.
With at least two blocks, that change merges the last block of one copy with the first block of the next into a block of the summed length.
This proves all the exceptions to (3) by (8), (12) and (6).

<a id="truncation"></a>
## Truncation at complete blocks and the size of the gap

For (2), rotate the period to start at the first given block.
Write the path as \(n\) copies followed by a prefix of total length \(s<p\).
Let \(D\) be the transfer matrix of the rest of the period, a nonempty list of length \(p-s\ge2\) in vertices.
Extending the matrix recurrence one step back gives \(M_{-1}=D^{-1}\), since the period matrix is \(D M_0\).
Thus \(a_1+T a_0=(D^{-1})_{11}\) has degree \(p-s-2\).
Consequently
\[
       \bar A=a_1+T a_0+\lambda^{-1}a_0,\qquad
       \deg_\infty\bar A=p-s-2,\qquad \deg N=2p-2 .
\]
The degree comparison uses \(s-p<p-s-2\).
But \(q>2B\) required \(h=2s\), hence \(\deg N=2p\).
We obtain \(K\le17(p+s)^2\le68p^2\).

If \(d/r\) is bounded and \(K=o(d)\), (1) gives a positive lower bound on \(\mu/d\) eventually.
This proves the stated sequence conclusions using (2) or (3).
For bounded \(p\) we have \(d/r\le p\), and only finitely many signed paths have bounded \(d\), giving the gap above zero.
More generally, with only \(p^4\log d=o(d)\), we have \(K\log(4\mathrm e d/K)=O(p^2\log d)=o(d/p^2)=o(r^2/d)\), as needed for (1).

<a id="examples"></a>
## Two sorts of repeated roots

For the three lengths \(4,2,4\), take initial signs \(1,\pm1,-1\) respectively and both join signs positive.
The two outer blocks are reflections of one another in diagonal entries.
Each has polynomial \(a=t^2(t^2-2)\), and deleting its end facing the middle gives \(c=t^3-t^2-2t+1\) by the [block minors](Yin_C_G0989_v2.md#endpoints).
Eliminating the two outer blocks subtracts \(c/a\) from both diagonal entries of the middle pencil, so that
\[
    Q=(ta-c)^2=(t-1)^4(t+1)^2(t^2+t-1)^2,\qquad
    P=\Phi_6^4\Phi_3^2\Phi_5^2 .
\]
The calculation away from the zeros of \(a\) gives a polynomial identity.
Thus the entire deficit of eight in (4) can be cyclotomic.

For a different source of multiplicity, take a block of length three, \(n\) blocks of length six and another block of length three.
Here \(s=p=6\).
The binary word of two blocks of length three is \(101101\).
Its matrix \(W\) has \(W_{11}=F=(t^3+t^2+1)^2\) by the recurrence, and \(W_{12}=W_{21}\) since the word is a palindrome and the letter matrices are symmetric.
Thus \(\operatorname{tr}(W Y Y^{\mathsf T})=F\).
Repeating the word \(n+1\) times and toggling the facing letters gives the required lengths.
The matrix power recurrence of (12) gives
\[
                       Q\bmod 2=F u_n(F).
\]
When \(n+1\) is a power of two, \(u_n(x)=x^n\) over \(\mathbb F_2\) by \(u_{2a+1}(x)=x u_a(x)^2\), which follows from the same recurrence.
Hence \(Q\bmod2=(t^3+t^2+1)^{2(n+1)}\), with multiplicity proportional to \(d\).
This is a limitation of the reduction modulo two.
The actual complex root multiplicities and the possibility of shrinking positive measure for unrestricted mixed lengths remain separate questions.

## Assessment history

### Decision periods

| Field | Value |
| --- | --- |
| date | 2026-12-29T22:56 |
| status | proved |
| reason | I accept the proof and R2778. The squarefree decomposition converts the missing second moment into a multiplicity requirement. The characteristic two calculation bounds this multiplicity for periodic lengths independently of all signs. With arbitrary ends the possible exceptions are necessary conditions only, and the example with large reduced multiplicity gives no lower bound for complex multiplicity. |

| Relation | Target | Scope |
| --- | --- | --- |
| argument | [Question](#origin) | Connection between the second moment and multiplicity, with the research narrative used only for context. |
| statement | [Trace bound](#statement) | Every positive finite block count, lengths at least two, independent signs, full range of \(L\) in (1), the fixed cyclotomic factor on a subsequence, periodic lengths in (2), arbitrary ends in (3), the necessary exceptions and both examples. |
| argument | [Periodic lengths](#periodic) | Consecutive complete blocks in any phase, (2), both regimes for growing periods and the positive gap for bounded period size. |
| argument | [Arbitrary ends](#ends) | Every nonnegative repeat count with positive total length, (3), all three necessary conditions and eventual necessity for the specified sequences. |
| argument | [Second moment](#trace) | Multiplicities, (4), squarefree layers, reflection, constants, concavity and the finite choice of a recurring factor. |
| argument | [Period matrix](#transfer) | Word uniqueness, two fixed ends, Laurent embedding, conjugation, degrees and (5). |
| argument | [Small powers](#power) | Maximal power, derivative kernel, rational degree and order estimates at every irreducible, and (6). |
| argument | [Common powers](#dependence) | Integrality, (7), parity, construction of H, coprimality including zero and (8). |
| argument | [Matrix recovery](#differentiation) | Independence on either parity, determinant comparison, product differentiation, polynomial entries, degrees and (9)–(12). |
| argument | [Word recovery](#words) | Suffix division, empty word, both join matrices, singleton and all-ones cases, merged lengths and exceptional factorization. |
| argument | [Truncation](#truncation) | Backward recurrence, degree contradiction, both constants in (2)–(3) and asymptotic implications of (1). |
| argument | [Examples](#examples) | Both choices of central sign, lifts, binary palindrome and multiplicity for a power of two copies. |
| dependency | [C989 v2 paths](Yin_C_G0989_v2.md#statement) | Same path convention and strict complex spectral bound. |
| dependency | [C989 v2 minors](Yin_C_G0989_v2.md#endpoints) | Endpoint restoration and inverse entries, including the two length-four eliminations. |
| dependency | [C989 v2 maximum](Yin_C_G0989_v2.md#maximum) | Strict contradiction for modulus at least two with arbitrary signs. |
| dependency | [C147 v259 product](Yin_C_G0147_v259.md#product) | Equation (12) for a squarefree product at smoothing parameter reciprocal to its degree. |
| dependency | [C147 v225 discriminant](Yin_C_G0147_v225.md#discriminant) | Pairwise proof of (21), damping, distinct roots across factors, integral discriminant and degree one. |
| dependency | [Smy08 U001](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization) | Preprint v2, p. 322, total logarithmic measure and Kronecker for a monic irreducible with nonzero constant term. |
| dependency | [Hun74 content](../audits/literature/Hun74/readme.md#primitive-products) | Lemma III.6.11, pp. 162–163, applied to primitive integer factors after clearing denominators. |
| review | [R2778](../audits/reviews/Yin_R_G2778_v1.md#finding) | Independent review of the discriminant estimate, the period and truncation arguments, recovery of complete blocks and both examples. |

## Current assessment

[Selected decision](#decision-periods)
