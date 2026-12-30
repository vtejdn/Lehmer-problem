---
author: Yin
---

# Algebraic unit-circle completions and agreement at zero in C993 v2

## Finding

At 2026-12-30T08:43 UTC I found **no mathematical gap** in the full argument of [C993 v2](../../claims/Yin_C_G0993_v2.md#statement), including (1) through (9) and the consequences for rational denominators and signed weights.
The SHA-256 of the entire working file I reviewed was `2D46627214745AF17F39AD196D78D843E3AC37F6F20CF650E9E1784C5C6DFE64`.
Sheng Yin is the human record author.
I worked as a delegated Codex reviewer in a fresh isolated context and took no part in developing the proof.
I received the fixed candidate, the scope of the individual continuation, the original question and the checks requested for this review.
I formed my initial findings from the candidate and the cited mathematical sections with assessment material withheld.
I then checked the relevant decisions, earlier review passages and local source evidence.
I used no development dialogue or author defense.

This finding covers an intermediate implication for the stated shrinking sequences.
The unrestricted question retains the leading coefficient in the total natural logarithmic measure and allows arbitrary nonzero integer polynomials.
The estimates give necessary costs of agreement and leave the existence of such sequences and of common laws on unrestricted real spectra open.

### Hypotheses and division

Positive measure and irreducibility exclude both fixed points of inversion, so reciprocity gives even degree.
In the strict record application of C933 v35, a drop to a proper power field would give a norm of lower degree.
For each embedding $\tau$ of that field, all extensions have the same modulus on the root, so their contributions sum to $\log^+|\tau\gamma|$ for the norm $\gamma$.
Counting repetitions of the norm's conjugates gives a positive total measure at most the record value, contradicting strict decrease.
The eventual unit and reciprocity conclusions in that input supply the other hypotheses.
The determinant and subtraction in C933 v186 (1) agree exactly with those here, so $G\gg\mu^{-1/3}$ and $G\ll\log(2d)$ force $G,d\to\infty$ and $G=o(d)$.

Since $P(0)=Q(0)=1$, the common divisor $U$ can be normalized over the field of definition.
The degree bound and $Q\ne P$ give $1\le r\le d$.
The identity $P-Q=U(X-Y)$ gives $1\le j(Q)\le r$ even if $Y$ is constant.
A Bézout identity for $X,Y$ persists under every embedding and field extension, so $U^\sigma$ removes exactly the common divisor even if $Q^\sigma$ has repeated roots.
Jensen at zero gives nonnegative measures for all three constant-normalized factors, including integrable boundary logarithms at circle roots.
Additivity gives $m(X^\sigma)\le\mu$ and $m(Y^\sigma)\le m(Q^\sigma)$.

The roots of $P$ and their inverses are integral, so the factors $U,X$ have integral coefficients, unit leading coefficients and finite Gauss norm one.
Reduction after scaling by a maximal coefficient proves multiplicativity, hence $\|Y\|_{\mathfrak p}=\|Q\|_{\mathfrak p}$.
The resultant is nonzero and each determinant term uses $r$ coefficients of $Y$ and $\deg Y$ of $X$.
For $Y=1$ the resultant is one.
Writing $R=\operatorname{Res}(X,Y)$, the integer ideal orders give
\[
 \mathbb E_\sigma\log|\sigma R|
 =\frac{\log|\mathrm N_{K/\mathbb Q} R|}{D}
 =-\frac1D\sum_{\mathfrak p}\log|R|_{\mathfrak p}
 \ge -r\mathfrak m_f(Q).
\]
Here the finite upper bound before negation is $r\log\|Q\|_{\mathfrak p}$ at each prime.
Both complex embeddings of a conjugate pair count.
Under field extension the orders and log norms scale by the relative ramification indices and residue degrees respectively.
Their products sum over the primes above each prime to the extension degree, which is also the number of extensions of each embedding.
Thus the two normalized costs are unchanged.

### Averaging and the Taylor error

In a finite Galois field containing $K$ and the roots, the restrictions of uniform automorphisms to $K$ are uniform by equal fiber sizes.
Each of the $r$ roots in the constant-normalized factor $X$ has the full orbit of size $d$ by irreducibility.
Linearity applied to their integrable logarithms gives $\mathbb E_\sigma L_{X^\sigma}=(r/d)L_P$ without any independence assumption on the roots.
This argument applies separately to every field.

For real finite-energy trials, both the error and the quadratic energy are convex under simultaneous interpolation of inputs and trials.
Taking arbitrarily close trials for a finite average proves convexity of the infimum.
Scaling the trial by $u>0$ bijects the trial spaces, scales the error by $u$ and the energy by $u^2$, so $\mathcal I_{ub}(uf)=u\mathcal I_b(f)$.
Each trial at $2d$ costs at least half its cost at $d$.
C933 v192 (2) permits empty families, unit auxiliaries and both budget parameters equal to one, giving
\[
 \mathbb E_\sigma\mathcal I_{2r}(L_{X^\sigma})
 \ge \mathcal I_{2r}((r/d)L_P)
 =(r/d)\mathcal I_{2d}(L_P)\gg (r/d)G .
\]

In C933 v192 (7) and (9) take $n=2r\ge\deg X+\deg Y$, unit auxiliaries and $1\le N\le r$.
The first inequality of (7) bounds each infimum on the left by $4S_\sigma$.
The reduced quotient equals $P/Q^\sigma$, and the distinct interior depths are bounded by the two measures with multiplicities.
With $v_j=[z^j]\log(P/Q^\sigma)$ the input energy is $\sum_{1\le j<N}j|v_j|^2$, since the ordinary sum is $-jv_j$.
Thus the error in (9) is $\mathcal E_{N,\sigma}/(2r)$ and the signed term on the left is $+\log|\sigma R|/r$.
Averaging first gives
\[
 \frac rd G\ll \mathbb E_\sigma S_\sigma
 \ll \mu+\mathfrak m_\infty(Q)+\mathfrak m_f(Q)
 +\frac{\mathcal E_N}{2r}+\frac{2r}{N}(1+\mu+\mathfrak m_\infty(Q)).
\]
Multiplication by $N/r\le1$ gives (2), including the factor $N/r^2$ on the energy up to an absolute constant.
At $N=j(Q)$ every lower coefficient of the logarithm vanishes at every embedding, including the empty sum for $N=1$.
This proves (3) uniformly in the field.
For rational $Q$ as stated the local maxima record precisely the prime powers in the least denominator, and Jensen gives zero circle measure.
Hence $j(Q)\ge\eta d$ forces $\log a\gg_\eta G$ eventually.

### Common weights

Only entries of nonzero weight need the real reciprocal unit-circle hypotheses.
Their constant term one makes them monic, and even degree gives the stated squared-root identity with leading coefficient one.
A positive embedding cannot give $P$ because $P$ has an exterior root.
The first differing index is preserved by every embedding since $P$ is rational.

At zero error the weights give a probability law.
In the expansion for $V=C-P$ the two linear errors vanish through $2l\le k$ and the squared-root error also vanishes through $2l$ in $z$.
If all coefficients below $j$ vanish on the positive support, the coefficient of degree $2j$ in $\mathbb E[V(z)V(-z)]$ is $(-1)^j\mathbb E(([z^j]V)^2)$.
Reality and positivity force each such coefficient of $V$ to vanish on the entire positive support.
Starting with $V(0)=0$ yields $j(Q_i)\ge l+1\ge\kappa d/2$ for every $W_i>0$.
Equation (3) and divergence of $G$ give (4) even for arbitrarily small positive weights.

Fix $c>0$ and $0<\kappa<1/2$.
For $b=e^{-cd}$ the absolute weights sum to at most $1+2b$.
I checked the calculation of C993 v1 (14) with the two tails starting at $k+1$ and $2(l+1)\ge k+1$, also for odd $k$.
The binomial bounds cost at most $e^{2\mu}$ for $P$ and its squared-root polynomial and one for the weighted entries.
The chosen $a$ gives $2^d a^{k+1}(1+a)^d\le b$ uniformly for $k\ge\kappa d$.
On the imaginary axis conjugation reverses the sign of the argument for the real entries.
Total signed mass one gives the cross term $-2\operatorname{Re}(\overline{P(z)}R_1(z))$ after extracting $R_2(z^2)$.
Both the prescribed errors with this cross term and the increase from removing negative weights are $O_{c,\kappa}(b(1+a)^{2d})$.
Since $2\log(1+a)<c/2$, integration against the probability measure $\omega$ gives (8).

For each $W_i>0$ the difference $\Delta$ at $j=j(Q_i)$ is nonzero.
Writing $\log x=\log^+x-\log^-x$ in the product formula gives
\[
 \mathbb E_\sigma\log^-|\sigma\Delta|
 =\mathbb E_\sigma\log^+|\sigma\Delta|
   +D_i^{-1}\sum_{\mathfrak p}\log|\Delta|_{\mathfrak p}.
\]
Integrality of $P$ and the constant term of $Q_i$ bound the last term above by $\mathfrak m_f(Q_i)$.
At every embedding the constant-normalized root product bounds the degree $j$ coefficient by $\binom dj$ times the exponential of the sum of interior depths.
This proves (9) by the triangle inequality, including complex embeddings of zero weight.
The normalized positive weights on index $i$ are at most $B_i/D_i$, so nonnegativity bounds their mean of $\log^-$ by $B_i$ times (9).

Write $B=B_i$, $m_i=\mathfrak m(Q_i)$ and suppose $B\log(2B)(1+m_i)\le\eta G$.
Then (3) gives $j/d\le y=C_1\eta/(B\log(2B))\le1/2$ for sufficiently small $\eta$.
Monotonicity of $u\log(e/u)$ gives
\[
 \frac Bd\log\binom dj\le By\log(e/y)
 =C_1\eta\frac{\log(e/(C_1\eta))+\log B+\log\log(2B)}{\log(2B)}
 \ll\eta\log(2/\eta)
\]
uniformly for $B\ge1$.
Also $B(1+m_i)\le\eta G/\log 2=o(d)$.
With $a$ fixed first, a single $\eta>0$ depending only on $c,\kappa$ therefore makes the weighted mean at most $cd/64$ and $\log(d+1)+j\log(2/a)+\log\binom dj\le cd/32$ on a common tail.
At least $W_i/2$ then lies on embeddings with $|\sigma\Delta|\ge e^{-cd/32}$.

I checked C993 v1 (12) directly for complex polynomials.
The sine recurrence gives the orthonormal basis $U_n$ under $\omega$ by the substitution $t=\cos\theta$.
Expanding the generating function gives coefficient magnitude $2^j\binom{n-h}{j}$ when $n=j+2h$ for an integer $h\ge0$ and zero otherwise.
Each coordinate of the test polynomial in this orthonormal basis is bounded by its norm, giving the factor $(d+1)2^j\binom dj$.
Here the coefficient magnitude after substitution is $a^j|\sigma\Delta|$, so the norm on those embeddings is at least $e^{-cd/16}$ without any integrality assumption on $\Delta$.
Squaring and summing gives a lower bound of $\tfrac12 e^{-cd/8}$ times the mass in (5).
Comparison with (8) bounds that mass by $O_{c,\kappa}(e^{-3cd/8})$, hence by $e^{-cd/4}$ eventually.
All bounds are simultaneous over the finite families, field degrees, weights and permitted $k$.
Replacing $B_i$ by $D_i$ shrinks the summation set by monotonicity.
A uniform bound on $B_i$ gives the stated height conclusion with the constant also depending on that bound.

### Scope of the evidence

I checked the six fixed claim decisions and the applicable passages of one selected review for each after forming my findings.
The recorded review hashes match the respective mathematical bodies before assessment material, allowing for line endings and terminal newlines.
I used the established estimates only at the interfaces below and checked the two analytic arguments of C993 v1 directly.
For Jensen I used the centered corollary (1.2) and the account of the boundary case in Hay59, which address the defective electronic theorem display.
The local source records support the integer valuation, resultant and finite Galois conventions used above.
I did not re-audit the original source proofs or the entire earlier chains.
This review makes no Task completion assessment.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C993 v2 statement](../../claims/Yin_C_G0993_v2.md#statement) | I checked the hypotheses, height, uniformity, first difference and rational denominator consequence in (1) through (3). |
| [Finding](#finding) | [C993 v2 common weights](../../claims/Yin_C_G0993_v2.md#averages) | I checked the entrywise hypotheses, both coefficient ranges and the quantifiers of (4) and (5). |
| [Finding](#finding) | [Common division](../../claims/Yin_C_G0993_v2.md#resultant) | I checked the normalized gcd, finite norms, constant case and sign in (6). |
| [Finding](#finding) | [Reduced numerator](../../claims/Yin_C_G0993_v2.md#transfer) | I checked (7), convexity, exact scaling and the substitution and averaging giving (2) and (3). |
| [Finding](#finding) | [Exact law](../../claims/Yin_C_G0993_v2.md#exact) | I checked the variance induction and its application at each positive embedding. |
| [Finding](#finding) | [Exponential errors](../../claims/Yin_C_G0993_v2.md#weights) | I checked (8), (9), concentration, the simultaneous choice of constants and the exponent in (5). |
| [Finding](#finding) | [Scope of the extension](../../claims/Yin_C_G0993_v2.md#origin) | I identified the earlier common average and the reduced comparison used here. |
| [Finding](#finding) | [C993 v1 context](../../claims/Yin_C_G0993_v1.md#statement) | I compared the two unscaled common errors and the role of the common weights at the first power. |
| [Finding](#finding) | [C993 v1 (12)](../../claims/Yin_C_G0993_v1.md#coefficient) | I checked the orthonormal expansion for complex polynomials and the coefficient bound before the integer specialization. |
| [Finding](#finding) | [C993 v1 (14)](../../claims/Yin_C_G0993_v1.md#errors) | I checked the tails, signed identity and removal of negative weights for the present spectra. |
| [Finding](#finding) | [C933 v192 (2)](../../claims/Yin_C_G0933_v192.md#statement) | I checked the empty families, unit auxiliaries and normalization of the infimum. |
| [Finding](#finding) | [C933 v192 (7)](../../claims/Yin_C_G0933_v192.md#pair) | I checked applicability to complex coprime pairs of unequal degrees with the common parameter and signed resultant. |
| [Finding](#finding) | [C933 v192 (9)](../../claims/Yin_C_G0933_v192.md#taylor) | I checked the distinct interior depths, Taylor energy, cutoff and coefficient of the logarithmic resultant. |
| [Finding](#finding) | [C933 v35 (9)](../../claims/Yin_C_G0933_v35.md#records) | I checked the eventual hypotheses on strict records and the degree argument for every positive power. |
| [Finding](#finding) | [C933 v186 (1)](../../claims/Yin_C_G0933_v186.md#statement) | I checked both bounds for the same shifted Gram determinant and their limiting consequences. |
| [Finding](#finding) | [C904 v285 (1)](../../claims/Yin_C_G0904_v285.md#statement) | I checked the one-variable absolute height and the multiplicativity of finite coefficient maxima. |
| [Finding](#finding) | [C904 v279 (1)](../../claims/Yin_C_G0904_v279.md#statement) | I checked the product formula with both complex embeddings and the local degree factors. |
| [Finding](#finding) | [Hay59, Part I §1.2](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked Jensen at zero for polynomials with unit constant term, including boundary zeros. |
| [Finding](#finding) | [BGH21 v5, §2](../literature/BGH21/Yin_U001.md#normalization) | I checked integer exponents of fractional ideals and the use of absolute ideal norms. |
| [Finding](#finding) | [JT26 v1, §2](../literature/JT26/Yin_U001.md#polynomial-conventions) | I checked the leading coefficient power and multiplicities in the resultant convention. |
| [Finding](#finding) | [Mil22, Chapters 2 and 3](../literature/Mil22/readme.md#finite-splitting-field) | I checked the finite Galois extension and the uniform conjugate orbits in characteristic zero. |
| [Finding](#finding) | [R2831](Yin_R_G2831_v1.md#finding) | I compared the recorded checks of (12) and (14) with the two analytic inputs only. |
| [Finding](#finding) | [R2323](Yin_R_G2323_v1.md#finding) | I checked the coverage of the boundary, reduced pair and Taylor estimates. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | I checked the scope of the record reduction and norm descent. |
| [Finding](#finding) | [R2309](Yin_R_G2309_v1.md#finding) | I checked the coverage of the determinant bounds in (1). |
| [Finding](#finding) | [R2222](Yin_R_G2222_v1.md#finding) | I checked the coverage of absolute height and finite multiplication under extension. |
| [Finding](#finding) | [R2213](Yin_R_G2213_v1.md#finding) | I checked the coverage of finite orders, embedding counts and the product formula. |
| [Finding](#finding) | [Individual continuation](../../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) | I checked the cited decision and its stated objective as context only. |
| [Finding](#finding) | [Common question](../../tasks/Yin_T_G0002_v1.md#contract) | I compared the measure and unrestricted quantifiers solely to delimit this intermediate result. |
