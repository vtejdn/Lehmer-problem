---
author: Yin
---

# The cost of real binomial approximations to the boundary logarithm of a small unit

<a id="real"></a>
## Real coefficients at arbitrary integer frequencies

Let \(P\) be the reciprocal minimal polynomial of a nontorsion unit whose positive powers all preserve its degree.
Write \(\varepsilon=m(P)>0\) and \(f=\log|P(e^{it})|-\varepsilon\), on the circle with probability measure \(\nu\).
Allow an arbitrary signed cyclotomic correction to \(f\) at the outset.
Write \(L_n(t)=\log|1-e^{int}|\) for \(n\ge1\).
For sufficiently small \(\varepsilon\), let \(T=\exp(cL\log\log L/\log L)\), \(L=\log(1/\varepsilon)\), using the constant and tail mass \(\delta>0\) in the [signed correction theorem](Yin_C_G0909_v4.md#tail).
Choose any finite list of positive integers \(n_j\) and real numbers \(\lambda_j\), and write
\[
 g=f+\sum_{j=1}^s\lambda_j L_{n_j},\qquad
 V=\sum_{j=1}^s \{\lambda_j\}(1-\{\lambda_j\}),\qquad
 S=\#\{j:\lambda_j\notin\mathbb Z\}.
\]
Then
\[
 2\|g\|_1+\frac{\pi^2 V}{3T}\ \ge\ \delta,\qquad
 \|g\|_2^2+\frac{\pi^2 V}{12}\ \ge\ 4T^2.                         \tag{1}
\]
For the second inequality decrease \(c\), if necessary, so that the quadratic lower bound in the [same proof](Yin_C_G0909_v4.md#truncation) is at least \(2T\).
If \(\|g\|_1\le\delta/4\), one also has the stronger counting bound
\[
                  S\ \gg\ T^2/(\log(2+T))^3.                         \tag{2}
\]
The frequencies, integer parts, fractional parts and number of originally adjoined cyclotomic factors may all vary with the seed.
In particular the [density of normalized cyclotomic corrections](Yin_C_G0912_v5.md#closure) allows approximation at each fixed seed, while (1) and (2) quantify the complexity required along a hypothetical sequence of measures tending to zero.

Choose independently an integer \(A_j\) equal to either \(\lfloor\lambda_j\rfloor\) or \(\lceil\lambda_j\rceil\), with mean \(\lambda_j\).
Write \(Z=\sum_j(A_j-\lambda_j)L_{n_j}\).
Every outcome \(g+Z\) is the centered log of \(P\) after a signed integral cyclotomic correction, since \(X^{n_j}-1\) has only cyclotomic factors.
Thus \(\int_{|g+Z|>T}|g+Z|\ge\delta\) and \(\|g+Z\|_2\ge 2T\) for every outcome.
The Fourier series of \(L_1\) and invariance of the circle measure under dilation give \(\|L_{n_j}\|_2^2=\pi^2/12\).
Independence and centering therefore give \(\mathbb E\|Z\|_2^2=(\pi^2/12)V\) and \(\mathbb E\|g+Z\|_2^2=\|g\|_2^2+(\pi^2/12)V\).
Pointwise, \(|g+Z|1_{\{|g+Z|>T\}}\le2|g|+2|Z|1_{\{|Z|>T/2\}}\).
Integration and expectation bound the last tail term by \(4\mathbb E\|Z\|_2^2/T\), giving (1).

<a id="count"></a>
## A tail bound for the rounding error

Here and below absolute constants can change between estimates.
For real \(w\), the logarithm of \(\mathbb E e^{w(A_j-\lambda_j)}\) has value and derivative zero at zero.
Its second derivative is the variance of a random variable supported on two points at distance at most one, under the exponentially tilted probabilities, and so is at most \(1/4\).
Integration twice bounds the logarithm by \(w^2/8\).
For almost every \(t\) write \(D(t)^2=\sum_{j:\lambda_j\notin\mathbb Z}|L_{n_j}(t)|^2\).
Independence and Markov's inequality, optimized over the exponential parameter in both directions, give
\[
          \mathbb P(|Z(t)|>u)\le 2\exp(-2u^2/D(t)^2)
\]
when \(u>0\) and \(D(t)>0\), and the probability is zero if \(D(t)=0\).
For even integers \(q\ge2\), integration in \(u\) gives \((\mathbb E|Z(t)|^q)^{1/q}\le C\sqrt q\,D(t)\), using \((q/2)!\le(q/2)^{q/2}\).
For \(u\ge1\), the inequality \(\nu\{|L_1|>u\}\le C e^{-u}\) follows from \(2|\sin(t/2)|\) and the linear lower bound for sine on \([0,\pi/2]\).
Consequently \(\|L_n\|_q=\|L_1\|_q\le Cq\).
The triangle inequality in \(L^{q/2}\) on the sum defining \(D^2\) gives
\[
             (\mathbb E\|Z\|_q^q)^{1/q}\le C q^{3/2}\sqrt S .          \tag{3}
\]
Choose the least even \(q\ge4\log(2+T)\).
If the right side of (3) is at most \(T/4\), the expectation of \(2\int |Z|1_{\{|Z|>T/2\}}\) is at most \(T 2^{-q}\), which is less than \(\delta/2\) for sufficiently large \(T\).
Together with \(\|g\|_1\le\delta/4\), this contradicts the tail requirement for \(g+Z\).
Solving \(Cq^{3/2}\sqrt S>T/4\) proves (2).
This also covers coincident frequencies because the coefficients were rounded independently.

<a id="denominator"></a>
## A lower bound for a common denominator

Suppose the \(\lambda_j\) are rational with common positive denominator \(b\) and \(\|g\|_2\le B\) for fixed \(B>0\).
For all sufficiently small \(\varepsilon>0\) depending on \(B\) there is an absolute \(c'>0\) such that
\[
               b\ge \exp(c' L\log\log L/\log L).                       \tag{4}
\]
If \(b\ge\varepsilon^{-1/2}\) this is immediate.
Otherwise \(b g\) is the centered logarithm of \(P^b\) times a signed cyclotomic quotient, of noncyclotomic measure \(b\varepsilon\le\sqrt{\varepsilon}\).
Apply the [unscaled power estimate](Yin_C_G0909_v4.md#truncation) with \(\log(1/(b\varepsilon))\) between \(L/2\) and \(L\).
This gives \(bB\ge\|bg\|_2\ge\exp(c''L\log\log L/\log L)\) for an absolute \(c''>0\), and yields (4) after decreasing the exponent.
Likewise a rational approximation satisfying \(\|g\|_1\le B\varepsilon\) requires \(b\gg_B 1/\varepsilon\).
Indeed for \(b\varepsilon\ge\mu_0\) this follows from the measure itself, and otherwise \(\delta\le\|b g\|_1\le b B\varepsilon\).
Here \(\mu_0\) is the threshold in the signed correction theorem.
No bound on the needed number of frequencies or common denominator in the opposite direction at these scales is known from these estimates.

## Assessment history

### Decision cost-of-real-binomial-corrections

| Field | Value |
| --- | --- |
| date | 2026-12-10T12:38 |
| status | proved |
| reason | Independent integral rounding and the signed logarithmic tail force quantitative lower bounds on the fractional weights, their count and a common denominator. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Lower bounds on the total fractional variance](#real) | Lower bounds on the total fractional variance. |
| argument | [Number of nonintegral weights at fixed error](#count) | Number of nonintegral weights at fixed error. |
| argument | [Cost of clearing real approximations with rational weights](#denominator) | Cost of clearing real approximations with rational weights. |
| dependency | [Absolute first moment after signed correction](Yin_C_G0909_v4.md#tail) | Absolute first moment after signed correction. |
| dependency | [Quadratic lower bound for unscaled powers](Yin_C_G0909_v4.md#truncation) | Quadratic lower bound for unscaled powers. |
| dependency | [Density for normalized cyclotomic corrections](Yin_C_G0912_v5.md#closure) | Density for normalized cyclotomic corrections. |
| review | [Independent review](../audits/reviews/Yin_R_G1174_v1.md#finding) | Verification of the fixed statement and the indicated arguments. |

## Current assessment

[Selected decision](#decision-cost-of-real-binomial-corrections)
