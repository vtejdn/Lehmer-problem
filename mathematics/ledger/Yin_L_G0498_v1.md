---
author: Yin
---

# Comparing the bidegree of a dense auxiliary polynomial with the slope estimates

<a id="question"></a>
## Which constant is being compared?

I made this comparison for Sheng Yin on 28 December 2026 UTC for [S4](../strategies/Yin_S_G0004.md#arithmetic-resultant-route) in the [individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) of the [common question](../tasks/Yin_T_G0002_v1.md#contract).
This is an exploratory assessment of the sufficient estimates in one proof.
The new [upper estimate](../claims/Yin_C_G0944_v27.md#statement) has a [self-review](../audits/reviews/Yin_R_G2424_v1.md#finding).
The comparison and the auxiliary observations below have no independent review.

[C901 v628](../claims/Yin_C_G0901_v628.md#statement) supplies some \(\kappa_{b,1}>0\) for each fixed partial degree \(b\).
Its [scope](../claims/Yin_C_G0901_v628.md#scope) specifies that the constant is nonexplicit.
Any decrease of a valid constant preserves the conclusion, so the rate of decay requires a specified choice.

Write \(k_b\) for the infimum of positive total logarithmic measures over the roots in its (1) with coefficient field \(\mathbb Q\).
Then \(k_b>0\), the sequence is nonincreasing, and
\[
             \lim_{b\to\infty} k_b
                  =\inf_{f\in\mathbb Z[Z],\ m(f)>0}m(f).             \tag{1}
\]
Indeed every degree \(d\) polynomial has a presentation \(F(Z,Z^{b+1})\) with \(b=\lfloor\sqrt d\rfloor\) by using the two base-\((b+1)\) digits of each exponent.
The reverse inclusion holds for minimal polynomials.
Taking irreducible factors suffices for the infimum since all integral factor measures are nonnegative and a nonunit content costs at least \(\log 2\), realized already by \(Z-2\).
Consequently proving that the optimal threshold tends to zero would itself settle the negative alternative of the Task.

<a id="rectangle"></a>
## The size of an unconditional rectangle

Let \(\alpha\) be a hypothetical [strict record](../claims/Yin_C_G0933_v35.md#records) on a shrinking sequence with degree \(d\), total measure \(\mu>0\) and height \(\mu/d\).
Use the tail with \(d\) even and [all power degrees preserved](../claims/Yin_C_G0345_v1010.md#images).
For \(x=\alpha^j,y=\alpha^q\), \(0<j<q\), let \(N=(a+1)(r+1)\) and let \(t\) be the rational rank of the rectangle of powers of partial degrees \(a,r\).
When \(N>d\), the [integral rectangle estimate](../claims/Yin_C_G0345_v1010.md#rectangle) gives a nonzero relation of coefficient length \(\ell\) satisfying
\[
 \log\ell\le\tfrac12\log(N(N-t))+
       \frac{t}{N-t}\left((aj+rq)\mu/d+\tfrac12\log N\right).
\]
Distinct specialized exponents make it a nonzero polynomial in one variable.
For \(a=r=b=\lceil\sqrt{2d}\rceil,\ j=1,\ q=b+1\), this gives \(\log\ell=O(\log d+\mu)\).
For \(q=d^{1+o(1)}\) the same square bound includes a term of order \(bq\mu/d\) when one substitutes \(t=d\).
Neither calculation supplies a lower bound for the actual coefficient height of the chosen factor.

Relying only on \(t\le d\) costs \(b\ge\lfloor\sqrt d\rfloor\) in a square.
For \(a,r\ge1\), \(N>d\) forces
\[
                              2ar\ge d .                             \tag{2}
\]
Indeed \(N\le 2ar+1\) if both are at least two.
For \(r=1\) the condition \(2(a+1)>d\) gives \(2a\ge d\) by parity, and \(a=1\) is symmetric.

In the [kernel argument](../claims/Yin_C_G0944_v23.md#kernel) a second independent relation of these partial degrees is ruled out by a Sylvester polynomial of degree at most \(2ar\) in one coordinate.
The uniform comparison with the minimum degree \(D\) over the abelian closure needs \(2ar<D\), whereas \(D\le d\).
By (2) these two sufficient ranges are disjoint, even if one uses the larger degree \(d\) instead.
This compares the original box with the proof at that same box.
One can select a minimally dependent subset to obtain a kernel line directly, and a rational factor may have much smaller partial degrees.
These observations prevent using (2) as a lower bound for the bidegree of every relation or as an impossibility result for different constructions.

<a id="upper"></a>
## How far does the upper bound extend?

[C944 v27](../claims/Yin_C_G0944_v27.md#cost) counts only one pair per rotation orbit and uses the field norm to avoid an exceptional degree test.
For the resulting equation write \(b\) for its actual partial degree bound, \(L=1+\log q+\log\|F\|_\infty\), \(m_0\) for the field index of the coordinate pair and \(t_0\) for the degree of the character value.
Put \(W=1+\log(2b^2t_0)\), \(C_*=32^{18}\) and \(\epsilon=1/(C_*+1)\).
The error allowed by its (2), divided by \(L\), is bounded by an absolute multiple of
\[
                \frac{m_0t_0 b^{10}}{d}
                      \left(Wq^{1-\epsilon}+W^{C_*}\right).          \tag{3}
\]
For \(q=d^{1+o(1)}\) and \(m_0t_0=d^{o(1)}\), this tends to zero at \(b=O(d^\lambda)\) for every fixed \(\lambda<\epsilon/10\).
At \(b\ge\lfloor\sqrt d\rfloor\) the displayed sufficient bound already grows at least as fast as a positive constant times \(d^4\) from its second term alone.
For the original digit presentation the input exponent is only \(b+1\).
Even changing the input exponent to fit the later slope scale does not cure that comparison.
In addition the bound on the logarithm of the prescribed modulus is \(O(b^{12}L)\), while the [lower estimate of C944 v22](../claims/Yin_C_G0944_v22.md#statement) uses \(\log(JB)=O(L)\) with bounded bidegree.
The error bound in (3) and the permitted modulus size are both upper estimates.
Their growth supplies no obstruction to the actual errors being smaller on structured equations.

<a id="disk"></a>
## Two losses that need not be paid in their original form

For the [complex estimate of C944 v22](../claims/Yin_C_G0944_v22.md#complex), let \(F\) have full affine rank, be primitive irreducible of partial degrees at most \(b\), and use its notation \(G,A,r,P=j^r G(X,q/j)\) for the slope equation, leading coefficient, slope degree and specialization.
Here \(A\) is the polynomial in one variable, distinct from the notation for the derivative in C944 v27.
The following calculation suggests absolute constants in
\[
  \log\|P\|_\infty\ge
          r\log q+\log\|A\|_\infty-O(b^2)
      \qquad\text{if }q/j\ge C b^2 .                                \tag{4}
\]

Indeed the constant and leading coefficients of \(F\) in \(Y\), its resultant with \(YF_Y\), and \(A\) have total degree \(O(b^2)\) in \(X\) by the [degree estimates](../claims/Yin_C_G0944_v22.md#images).
They are nonzero.
From \(|X|<1/2\) discard disks of radius \(c/b\) about their roots, with \(c\) an absolute constant small enough to leave at least half the area.
One remaining center \(z_0\) satisfies \(\log|A(z_0)|\ge\log\|A\|_\infty-O(b^2)\).
For a root \(a\), the integral of \(\log((1+|a|)/|X-a|)\) over \(|X|<1/2\) is bounded absolutely and the integrand is nonnegative.
For \(|a|>2\) use the triangle inequality, and for \(|a|\le2\) integrate the logarithmic singularity on a disk of radius three.
Sum with multiplicity and use the coefficient bound by the leading coefficient times the product of \(1+|a|\).

On the disk of radius \(\rho=c/b\) about \(z_0\), take a holomorphic logarithm \(f\) of each nonzero simple branch of \(Y\).
For a fixed nonzero value of \(Y\) there are at most \(b\) preimages, since a constant branch would contradict full rank and irreducibility.
Here is a direct bound for \(f'\).
Choose a point \(z_1\) maximizing
\[
          (\rho/2-|z-z_0|)\,|f'(z)|
\]
on the closed disk of radius \(\rho/2\) and put \(R=\rho/2-|z_1-z_0|\).
The case of zero maximum is immediate.
On the disk of radius \(R/2\) about \(z_1\), \(|f'|\le2|f'(z_1)|\).
The Cauchy estimate gives \(|f''|\le8|f'(z_1)|/R\) on the disk of radius \(R/4\).
The image of the disk of radius \(R/32\) contains the disk of radius \(R|f'(z_1)|/64\) about \(f(z_1)\).
Indeed after subtraction of the linear term the remainder has derivative at most \(|f'(z_1)|/4\) there.
For a target in the indicated image disk, solving the linear equation with the remainder moved to the right contracts the closed disk of radius \(R/32\) into itself.
Iteration converges by the geometric bound on successive differences.
A radius exceeding \(2\pi b\) in the image would give \(b+1\) values differing by multiples of \(2\pi i\), all yielding the same \(Y\).
Thus \(\rho|f'(z_0)|\ll b\).
All slopes \(z_0 f'(z_0)\) are \(O(b^2)\), so (4) follows from [the product identity](../claims/Yin_C_G0944_v22.md#images) at \(z_0\), using \(|P(z_0)|\le2\|P\|_\infty\) and \(r\le b\).
The bound concerns only the complex coefficient comparison, before rational content and specialization.

For the [component norm estimate](../claims/Yin_C_G0944_v19.md#norm), using the bounded-degree threshold there literally would require \(\mu<\mu_b\le(\log 2)/b\), by the number \(2^{1/b}\) and Eisenstein at two.
For \(b\ge\lfloor\sqrt d\rfloor\) this contradicts [Voutier's lower bound](../audits/literature/Vou96/Yin_U001.md#height) eventually.
There is a way around this particular loss on untwisted strict records.
Take \(x,y\) powers of \(\alpha\) with \(F_Y(x,y)\ne0\) and \(n=\deg_YF<d\).
There is exactly one geometric factor through the point by the derivative condition.
Its normalized coefficients belong to \(K=\mathbb Q(\alpha)\) since automorphisms fixing \(K\) fix the point and the normalized factor.
In the [component normalization](../claims/Yin_C_G0944_v19.md#component) the coefficient field \(E_0\) has degree at most \(n\), and \(\lambda^{-s}\in E_0\) for the positive \(Y\)-degree \(s\) of the factor.
Use [the record norm](../claims/Yin_C_G0345_v588.md#norm) on \(y^s\lambda^{-s}\) in \(K\).
It gives \(s h(\lambda)\le s h(y/\lambda)\), with no need for the auxiliary bounded-degree threshold or for \(\lambda\) itself to lie in \(K\).
This does not quantify the separate [coefficient recovery argument](../claims/Yin_C_G0944_v19.md#sequence) by stabilization.

<a id="decision"></a>
## Consequence for allocation

The direct route from an unrestricted rectangle to the available two-direction estimates fails already at (2) and (3).
The two possible savings above do not resolve that mismatch.
There is no established decay law for the optimal gap, and the proof still lacks effective recovery of the equation from the slope and uniform estimates for the lower bound at the larger prescribed modulus.
The comparison gives a reason to defer this use of the method.
An actual supply of parents with controlled coefficients and transformed degrees in the small range of (3), or a different argument valid at the dimension scale including the lower estimate, would change that decision.
