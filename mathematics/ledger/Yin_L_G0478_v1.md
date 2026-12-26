---
author: Yin
---

# Real intersections on an ellipse and the cost of clearing denominators

<a id="question"></a>
## Can a variable level give a small integral pair?

The [horizontal level test](../claims/Yin_C_G0345_v954.md#extrema) counts the small extrema of each sign on a Salem trace polynomial.
By the [square-root estimate](../claims/Yin_C_G0345_v955.md#statement), on a shrinking Salem sequence of degree \(2g\) both counts divided by \(\sqrt g\) tend to infinity at each fixed positive threshold, uniformly for full powers of bounded total logarithmic measure.
What happens if the level follows the oscillation of the polynomial itself?
Taking the real part on a thin ellipse gives only real intersections in the Salem case and a bounded logarithmic height of the pair for every reciprocal input of bounded measure.
The difficulty is arithmetic.
On strict records, whenever an integer clears the coefficients, even the least choice for that input and ellipse costs at least \(2g\log g-O(g)\) in logarithmic height.

This is an unreviewed exploration by agent-S for Sheng Yin on 26 December 2026 UTC under the [individual decision](../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) and the [joint Lehmer contract](../tasks/Yin_T_G0002_v1.md#contract).
It tests the [search for one integral comparison](../strategies/Yin_S_G0001.md#adaptive-allocation).
The [large powers in C345 v126](../claims/Yin_C_G0345_v126.md#shifted-powers) increase the measure of a fixed Salem input, while the [endpoint quotients in C345 v115](../claims/Yin_C_G0345_v115.md#real-count) have almost all roots nonreal for most orders up to the Taylor sign cutoff on a shrinking Salem sequence.
Here we keep the original input and change the comparison polynomial.

<a id="ellipse"></a>
## The variable level and its real intersections

Take a monic reciprocal \(P\in\mathbb Z[X]\) of degree \(2g\ge2\) and constant coefficient one.
Use the [trace convention](../claims/Yin_C_G0345_v954.md#statement)
\[
 P(X)=X^g Q(X+X^{-1}),\qquad Q(t)=a_0+\sum_{k=1}^g a_k D_k(t),
 \qquad D_k(X+X^{-1})=X^k+X^{-k}.
\]
Here \(D_0=2,\ D_1=t,\ D_{k+1}=tD_k-D_{k-1}\), so \(D_k\) is monic integral for \(k\ge1\), the \(a_k\) are integers and \(a_g=1\).
Write the roots of \(P\), with multiplicity, as \(\beta_j=\exp(\lambda_j+i\phi_j)\) with real logarithmic radii \(\lambda_j\) and arguments \(\phi_j\).
Choose \(1/g\le h\le2/g\) avoiding the finitely many \(|\lambda_j|\) and put \(r=e^h,\ x=r+r^{-1}\).
For \(0\le\theta\le\pi\) set
\[
 z_h(\theta)=r e^{i\theta}+r^{-1}e^{-i\theta}
            =2\cosh h\cos\theta+2i\sinh h\sin\theta .
\]
The real polynomial \(R_h\) and its lift \(A_h\) satisfy
\[
 \begin{split}
 R_h(2\cos\theta)&=2\Re Q(z_h(\theta)),\\
 R_h(t)&=2a_0+\sum_{k=1}^g a_k D_k(x)D_k(t),\\
 A_h(X)&=X^g R_h(X+X^{-1})
       =r^{-g}P(rX)+r^g P(X/r).
 \end{split}                                                     \tag{1}
\]
Indeed the two terms in the last sum give the multipliers \(r^k\) and \(r^{-k}\) on the coefficient of \(X^{g+k}\).
Both \(R_h\) and \(A_h\) have leading coefficient \(D_g(x)=2\cosh(gh)\).
The intersections of \(Q\) with the polynomial level \(Q-R_h\) are the zeros of \(R_h\).
This level depends on the input through its coefficients and has degree \(g\).
The estimates for a constant level do not apply to it.

For a Salem minimum, \(Q\) has \(g-1\) roots in \((-2,2)\) and one root \(2\cosh\mu>2\), where \(\mu\) is the logarithm of the Salem number.
The upper half of the ellipse runs from \(x\) to \(-x\).
For a real root \(y\) of \(Q\), the argument of \(z_h(\theta)-y\) lies in \((0,\pi)\) in the interior.
Its continuous change between the endpoints is \(\pi\) for \(-x<y<x\) and zero for \(y\) outside that interval.
Our choice of \(h\) excludes equality at the endpoints.
Thus a continuous argument of \(Q(z_h(\theta))\) starts at an integer multiple of \(\pi\) and increases in total by \(N\pi\), with \(N=g-1\) if \(h<\mu\) and \(N=g\) if \(h>\mu\).
It takes at least \(N\) distinct intermediate values in \(\pi/2+\pi\mathbb Z\).
Since \(\theta\mapsto2\cos\theta\) is strictly decreasing on \((0,\pi)\), these values give distinct roots of \(R_h\) in \((-2,2)\).
Nonreal roots occur in conjugate pairs and \(\deg R_h=g\), so all its roots are real.
When \(N=g-1\) this count allows one real root outside \([-2,2]\).

<a id="height"></a>
## A common bound for the full pair

Let \(\omega\) be probability Haar measure on the unit circle.
Use natural logarithms and the [circle formula](../audits/literature/Hay59/Yin_U001.md#hay59-u001).
For any nonzero polynomial \(F\) and any nonzero comparison polynomial \(A\), write
\[
 m(F)=\int\log|F|\,d\omega
     =\log|\operatorname{lc} F|+\sum_{F(\beta)=0}\log^+|\beta|,
 \qquad
 \mathcal H(F,A)=\int\log\max(|F|,|A|)\,d\omega .
\]
Here \(\log^+u=\max(0,\log u)\) for \(u>0\), with value zero at zero.
For our reciprocal \(P\), the product of the root moduli is one, so
\(\mu=m(P)=\sum_j\max(0,\lambda_j)=\tfrac12\sum_j|\lambda_j|\).
No restriction on the signature is needed below.

For \(X=e^{i\theta}\) and \(s=0,h,-h\), factoring each difference of two complex numbers gives
\[
 \begin{split}
 |e^{-gs}P(e^sX)|
 &=\prod_{j=1}^{2g}
    \big[2(\cosh(s-\lambda_j)-\cos(\theta-\phi_j))\big]^{1/2}\\
 &\le B_h(\theta)
   :=\prod_{j=1}^{2g}
    \big[2(\cosh(|\lambda_j|+h)-\cos(\theta-\phi_j))\big]^{1/2}.
 \end{split}
\]
Here we used \(|s-\lambda_j|\le |\lambda_j|+h\), and the exponential factors cancel because
\(\exp(-gs+\tfrac12\sum_j(s+\lambda_j))=1\).
For \(u=|\lambda_j|+h>0\) the corresponding factor of \(B_h\) equals
\(e^{u/2}|1-e^{-u}e^{i(\theta-\phi_j)}|\), whose logarithmic mean is \(u/2\) by the circle formula.
Consequently
\[
 \int\log B_h\,d\omega=\mu+gh,\qquad
 |P|\le B_h,\qquad |A_h|\le 2B_h,\qquad
 \mathcal H(P,A_h)\le\mu+2+\log 2 .                                \tag{2}
\]
All \(2g\) roots contribute to this estimate, with no division by the degree.

<a id="transfer"></a>
## What an integral comparison would imply

If the unrestricted gap fails, the [strict record reduction](../claims/Yin_C_G0933_v35.md#records) supplies a sequence of strict records with \(0<\mu\to0\).
Eventually each record \(P\) is a monic irreducible reciprocal polynomial of degree \(d=2g\) whose roots are nontorsion algebraic units.
Suppose along a subsequence of every such sequence we could take \(A\in\mathbb Z[X]\) of degree at most \(d\), with \(P\nmid A\) and \(\mathcal H(P,A)\le H_0\) for some fixed \(H_0\) along the subsequence.
By [C147 v199, (2)](../claims/Yin_C_G0147_v199.md#height) the quotient \(A/P\) would have an integer presentation \(U/V\) with both coefficient lengths at most \(L(H_0)\).
The [direct check of the current pair estimate in R2161](../audits/reviews/Yin_R_G2161_v1.md#comparison-and-evidence-limits) covers the exact relation used here.
Since \(P\) is irreducible and \(P\nmid A\), every conjugate of a root of \(P\) is a pole and the maximum reduced degree is \(d\).
Each nonzero integer coefficient contributes at least one to the coefficient length, so the presentation has at most \(2L(H_0)\) terms in total, even if its common multiplier depends on \(P\) and has arbitrarily large degree.
Thus [C147 v158, (1)](../claims/Yin_C_G0147_v158.md#bounds) gives \(\mu\gg (2L(H_0))^{-3}\), a contradiction.

For positive measure, \(P\) has some nonzero coefficient at a centered frequency \(0\le k<g\), since \(X^{2g}+1\) has measure zero.
The multiplier \(2\cosh(kh)\) there is strictly smaller than \(2\cosh(gh)\).
Hence \(A_h\) is not proportional to \(P\).
The missing hypothesis in applying the pair estimate to (2) is integrality.

<a id="denominator"></a>
## Exact clearing on strict records

Let \(K=\{1\le k\le g:a_k\ne0\}\).
It contains \(g\), and \(\gcd K=1\) on a strict record.
Indeed a common divisor \(b>1\) would divide every exponent \(g\pm k\) in \(P\) and the middle exponent \(g\).
Then \(P(X)=F(X^b)\) for an integer polynomial \(F\) of smaller degree, with \(m(F)=m(P)>0\) by invariance of \(\omega\) under \(X\mapsto X^b\).
This contradicts strict minimality against smaller degrees.

Suppose \(q A_h\) has integer coefficients for some positive integer \(q\), allowed to depend on \(P\) and \(h\).
Equivalently \(qR_h\) is integral by the centered expansion in (1).
The occupied coefficients \(q a_k D_k(x)\) show that \(r^k+r^{-k}\) is rational for every \(k\in K\).
In particular \(r\) is algebraic since \(r^{2g}-D_g(x)r^g+1=0\).
For every embedding \(\sigma\) of \(\mathbb Q(r)\) in \(\mathbb C\), the quadratic equation for \(\sigma(r)^k\) gives
\[
                  \sigma(r)^k\in\{r^k,r^{-k}\}\qquad(k\in K).
\]
Since \(r>1\), the modulus of \(\sigma(r)\) forces the same sign of the exponent for all \(k\).
An integer linear combination of the occupied \(k\)'s equals one, hence \(\sigma(r)=r\) or \(r^{-1}\).
Every embedding fixes \(x=r+r^{-1}\), proving \(x\in\mathbb Q\).

Write \(x=u/v\) in lowest terms with \(v>0\).
The integer \(v^g D_g(u/v)\) is congruent to \(u^g\) modulo \(v\) by monicity.
Thus the leading coefficient \(D_g(x)\) has exact denominator \(v^g\), and \(v^g\mid q\).
Conversely, if \(x=u/v\), every \(D_k(x)\) has denominator dividing \(v^k\), so \(v^g\) clears the whole polynomial.
For \(1/g\le h\le 2/g\),
\[
        1/v\le x-2=2(\cosh h-1)\ll g^{-2}.
\]
In particular \(v\gg g^2\).
The large denominator gives an actual lower bound for the height after clearing.
Indeed the leading coefficient and (2) give
\[
 \log q+\log(2\cosh(gh))
 \le m(q A_h)\le \mathcal H(P,q A_h)
 \le \log q+\mu+2+\log 2 .                                         \tag{3}
\]
Clearing both members of the pair instead gives \(\mathcal H(qP,qA_h)=\log q+\mathcal H(P,A_h)\).
Even the least clearing integer therefore costs at least \(2g\log g-O(g)\) in the pair height.

<a id="multipliers"></a>
## Scope of the obstruction

A nonzero input-dependent multiplier \(M\in\mathbb Z[X]\) with \(M A_h\in\mathbb Z[X]\) faces the same lower bound.
Polynomial division over \(\mathbb Q\) gives \(A_h\in\mathbb Q[X]\), so some integer clears it and the preceding rationality argument applies.
Integrality of the leading coefficient of \(M A_h\) forces \(v^g\mid\operatorname{lc} M\).
Thus \(\mathcal H(P,M A_h)\ge m(M A_h)\ge\log|\operatorname{lc} M|+\log(2\cosh(gh))\), regardless of the degree of \(M\).

An arbitrary nonzero real scalar \(c=c(P,h)\) presents a different question.
For \(cA_h\in\mathbb Z[X]\) its leading coefficient \(cD_g(x)\) is a nonzero integer.
Dividing the other occupied coefficients by this leading coefficient and by \(a_k\) gives rational ratios \(D_k(x)/D_g(x)\) for \(k\in K\).
The height test would require \(|c|\) bounded, since
\[
  \log(|c|D_g(x))\le\mathcal H(P,cA_h)
       \le\mu+2+\log^+(2|c|),\qquad 2\cosh 1\le D_g(x)\le 2\cosh 2.
\]
The step asserting rationality of each \(D_k(x)\) separately used an integer clearing factor.
Even for a rational scalar \(c=p/b\) in lowest terms with \(b>0\), the divisibility \(v^g\mid p\) obtained from \(pA_h\in\mathbb Z[X]\) controls the numerator, whereas the leading coefficient of \(cA_h\) has modulus \(|p|D_g(x)/b\).
The bound (3) for integer clearing therefore gives no general exclusion of arbitrary real rescaling.

The missing step is an integral comparison of degree at most \(2g\), outside \((P)\), with bounded height on the same inputs.
For such a comparison \(A\), (2) would give the [required height bound](#transfer) if \(\int\log^+(|A|/B_h)\,d\omega=O(1)\), since \(|P|\le B_h\).
The ellipse calculation supplies no such integral selection and gives no conclusion on the unrestricted gap.
