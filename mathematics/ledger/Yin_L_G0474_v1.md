---
author: Yin
---

# Can shifted Frobenius powers supply enough returns modulo \(P^k\)?

The coordinating researcher asked whether lifting relators of \(P\) to \(P^k\) can save a positive fraction of the extra logarithmic measure.
As agent-S for Sheng Yin I developed this unreviewed exploration on 26 December 2026 under the [individual decision](../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) and the [current allocation](../strategies/Yin_S_G0001.md#adaptive-allocation).
This exploratory argument has no independent review.
The test concerns the total Fourier weight of the lifted words, allowing the shift to depend on the word.

<a id="statement"></a>
## The restriction and its cost

Let \(P\in\mathbb Z[X]\) be monic of degree \(d\), with [total logarithmic measure](../tasks/Yin_T_G0002_v1.md#contract) \(\mu=m(P)>0\).
Take any sequence of such inputs, integers \(k\ge2\) and prime powers \(q=p^a\mid k\), \(a\ge1\), with \(t=k\mu\to0\).
All logarithms are natural.
For each integer \(h\ge1\) set
\[
 F_h(Y)=\prod_{P(\alpha)=0}(Y-\alpha^h),\qquad Q=F_q^{k/q}.
\]
Count every root occurrence, even after collisions.

Use the [original frequency and pressure](../claims/Yin_C_G0933_v109.md#pressure).
Write \(I_j(t)\) for the coefficient of \(e^{\mathrm i j\theta}\) in \(e^{t\cos\theta}\).
For monic integral \(A\) put
\[
 Z_n(A,t)=\sum_{A\mid W}\prod_{i=0}^{n-1} I_{w_i}(t),\qquad
 W=\sum_{i=0}^{n-1}w_iX^i,\quad w_i\in\mathbb Z,\qquad
 p_A(t)=\sup_{n\ge1}n^{-1}\log Z_n(A,t).
\]
Here \(Z_0=1\).
By the [Poisson expansion and concatenation](../claims/Yin_C_G0933_v90.md#elementary), the supremum is the limit at fixed \(A,t\), and \(0\le t-p_A(t)\le\min(t,m(A))\).
Our \(Z_n\) includes the factor \(e^{nt}\) removed in that reference.

Let \(S_n\) be the part of \(Z_n(P^k,t)\) with
\[
 W\equiv X^r U(X^q)\pmod p
 \quad\text{for some }0\le r<q,\quad U\in\mathbb Z[Y].
\]
Count each word once.
This includes every \(X^s R^k\) with integer \(s\ge0\) and \(P\mid R\) in \(\mathbb Z[X]\), since \(R(X)^k\equiv R(X^q)^{k/q}\pmod p\).
Arbitrary corrections in \(p\mathbb Z[X]\) are allowed provided \(P^k\mid W\) still holds over the integers.

The obstruction is
\[
 \boxed{\displaystyle \sup_{n\ge1}\frac{\log S_n}{nt}\longrightarrow0.} \tag{1}
\]
It holds without a pressure hypothesis when \(q\to\infty\).
For bounded \(q\) it holds under the sole additional premise \(p_Q(t)=o(t)\), at \(m(Q)=t\).
For mixed sequences require this premise only along subsequences with bounded \(q\).
The conditional assertion \(p_A(m(A))=o(m(A))\) for arbitrary monic integral \(A\) with \(m(A)\to0^+\) would suffice here by taking \(A=Q\) alone.

<a id="large"></a>
## Growing prime powers

Assume \(q\to\infty\).
Put \(z=nt\) and let \(n_r\) count the positions \(0\le i<n\) congruent to \(r\bmod q\).
At each position take independent positive and negative Poisson counts of mean \(t/2\), independently across positions.
Their difference has law \(e^{-t}I_j(t)\) at \(j\).
Thus \(S_n\) is \(e^z\) times the probability of the indicated event.
The empty draw contributes exactly one, while the zero coefficient word has weight \(I_0(t)^n\) including cancellations.

Every accepted nonempty draw contains two occurrences in the same residue class, possibly at the same position.
Otherwise all occupied positions have coefficients \(\pm1\) in distinct classes, so the congruence permits only one occurrence.
A monomial cannot vanish modulo \(P^k\) since \(P\) has a nonzero root.
The total count in class \(r\) has the Poisson law of mean \(tn_r\), so its expected number of unordered pairs is \((tn_r)^2/2\).
Summing gives
\[
 0\le S_n-1\le \tfrac12 e^z t^2\sum_r n_r^2
             \le \tfrac12 e^z z(z/q+t).
\]
This is \(o(z)\) for bounded \(z\), including \(z\to0\).

Put \(u=I_0(t)\) and \(b=\sum_{p\mid j}I_j(t)\).
Uniformly in \(p\), \(1\le u\le b\le1+O(t^2)\), since any single occurrence gives coefficient \(\pm1\).
Ignoring divisibility by \(P^k\) and counting the words with all coefficients divisible by \(p\) once gives
\[
 S_n\le b^n+\sum_r b^{n-n_r}(e^{tn_r}-b^{n_r})
     \le e^{O(tz)}(1+z e^{z/q+t}).
\]
For \(z\to\infty\) the logarithm divided by \(z\) is at most \(O(t)+1/q+(t+\log(1+z))/z\).
The two cases prove (1) by subsequences.
In particular when \(k\to\infty\) one can take its largest prime power divisor, which tends to infinity since bounded prime powers allow only finitely many \(k\).

<a id="comparison"></a>
## Integral comparison at bounded \(q\)

The following finite comparison holds for every \(q\) in the statement.
For \(\zeta^h=1\) put \(P_\zeta(X)=\zeta^{-d}P(\zeta X)\).
The [complete twist identity](../claims/Yin_C_G0933_v105.md#matrix) gives
\[
 \prod_{\zeta^h=1}P_\zeta(X)=F_h(X^h),\qquad
 F_h\in\mathbb Z[Y],\qquad m(F_h)=h\mu.
\]
Indeed the coefficients of \(F_h\) are symmetric integral polynomials in the original roots and the measure follows by counting their powers.
More generally a Galois invariant multiset of \(b_0\) twists gives a monic integral product of measure \(b_0\mu\), since its coefficients are fixed algebraic integers and rotation preserves root moduli.
We use all \(q\) twists, each \(k/q\) times, giving \(Q(X^q)\) of measure \(m(Q)=t\).

If \(P^k\mid X^r V(X^q)\), rotating shows that every \(P_\zeta^k\) for \(\zeta^q=1\) divides the same polynomial over \(\mathbb C\).
At each root the maximum of their multiplicities dominates the average, which is the multiplicity in \(Q(X^q)\).
Thus \(Q(X^q)\mid X^r V(X^q)\), so \(Q\mid V\) in \(\mathbb Z[Y]\) by monic division, since a nonzero remainder after substitution and multiplication by \(X^r\) has degree less than \(q\deg Q\).

Fix \(r\) and all coefficients outside its class, each divisible by \(p\).
By taking differences, the admissible polynomials \(\sum_{j=0}^{n_r-1}w_{r+qj}Y^j\) lie in at most one coset modulo \(Q\).
The weight of that coset is at most \(Z_{n_r}(Q,t)\).
Indeed on the dual torus of \(\mathbb Z[Y]/(Q)\) this weight is a Fourier coefficient of the positive function \(\exp(t\sum_{j<n_r}\cos(2\pi\langle Y^j,x\rangle))\), hence bounded by its integral.
Counting the zero word only once gives
\[
 \begin{aligned}
 S_n&\le u^n+\sum_r\big(b^{n-n_r}Z_{n_r}(Q,t)-u^n\big)\\
    &\le (b/u)^{(q-1)n}\prod_r Z_{n_r}(Q,t).
 \end{aligned}
\]
For the second inequality divide by \(u^n\) and use \(1+\sum_r(x_r-1)\le\prod_r x_r\) with \(x_r=b^{n-n_r}Z_{n_r}(Q,t)/u^n\ge1\) by the zero word.
Consequently at every length
\[
 0\le\frac{\log S_n}{nt}\le \frac{p_Q(t)}t+O((q-1)t). \tag{2}
\]
For bounded \(q\) the premise gives (1) and hence \(S_n-1=o(z)\) for bounded \(z\).
The exponent \(k/q<k\) matches the full intensity.
Replacing it by an integer \(1\le \ell\le k/q\) gives \(A=F_q^\ell\) of measure \(s=\ell q\mu\).
Since \(v-p_A(v)\) is nondecreasing by the nonnegative cosine cost in [v90](../claims/Yin_C_G0933_v90.md#elementary),
\[
 1-s/t\le p_A(t)/t\le 1-s/t+p_A(s)/t .
\]
Even assuming \(p_A(s)=o(s)\), this comparison gives a vanishing bound exactly when \(\ell q/k\to1\).

<a id="scope"></a>
## Complete twists and the remaining loss

In fact \(Q(X^q)\mid W\) exactly when \(Q\) divides each of the \(q\) polynomials obtained by grouping exponents modulo \(q\), by uniqueness of the decomposition over \(\mathbb Z[X^q]\).
Thus the product of the \(Z_{n_r}\) in the proof of (2) is \(Z_n(Q(X^q),t)\), with the original intensity on every position.
The same decomposition with \(k\) classes and divisor \(F_k\) applies to all \(k\ge2\).
Taking each \(k\)-th root of unity once and letting \(n\to\infty\) at fixed \(P,k\) gives \(p_{F_k(X^k)}(t)=p_{F_k}(t)\).

The [reviewed transition](../claims/Yin_C_G0933_v90.md#statement) ([R2039](../audits/reviews/Yin_R_G2039_v1.md#finding)) supplies the premise whenever the exterior occurrence count of \(Q\) stays bounded.
For a Salem minimum it is \(k/q\), and \(F_k\) has just one exterior occurrence even for growing \(k\).
Hence on hypothetical shrinking Salem sequences the complete product has pressure \(o(t)\) and (1) holds for the largest prime power divisor of \(k\), for every choice of \(k\) with \(k\mu\to0\).

At this same intensity \(p_P(t)\ge t-\mu=(k-1)\mu\).
Thus (1) gives a loss of logarithmic weight per position satisfying
\[
 \liminf_{n\to\infty}\frac1n\log\frac{Z_n(P,t)}{S_n}
 \ \ge\ (k-1)\mu-o(k\mu).
\]
To force \(p_{P^k}(t)\ge c t\) for a fixed \(c>0\) one would need exponential weight from relators with several surviving exponent classes modulo \(q\) after reduction modulo \(p\).
The test leaves those relators and the unrestricted gap open.
