---
author: Yin
---

# Review of multiplier degrees and denominators on Salem families approaching an integer

On 11 December 2026 at 00:08 UTC a reviewing agent examined the complete fixed text prepared for G0147 v75 on behalf of Yin.
The reviewer took no part in developing this argument and received no development discussion or previous finding about it.
The review used the fixed text, the fixed Pisot completion theorem and the previously independently reviewed residue criterion of v73.

<a id="finding"></a>
## The degree bounds and the bounded multipliers

The full cyclotomic factor, the lower estimates (1)–(2), the three simultaneous bounds (3) and the integral obstruction (4) hold with the stated order of quantifiers.
The constants in (1)–(2) may depend on the fixed seed parameters.
In (3) the bound is uniform in \(s\) after the limit superior over \(n\) at each \(s\).

### Identifying all the torsion roots

On \(|X|=r\) close to one from above, \(r^s(b-r)>b-1\) follows from the positive derivative \(s(b-1)-1\) at one.
Rouché's theorem applied to \((X-1)f\) leaves one exterior root of \(f\), identified by the sign change between \(1\) and \(b\).
Equality in \(|X-b|\ge b-1\) on the unit circle forces \(X=1\), where \(f(1)\ne0\).
An additional monic factor would have all its roots in the open disk and nonzero integer constant coefficient, which is impossible.
This proves the nonreciprocal Pisot hypotheses even for \(b>2\), when the seed has constant coefficient \(1-b\).
At every fixed \(1<r<b\) the circle inequality eventually holds as \(s\) increases, giving \(\theta_s\to b\).
The positive-sign completion yields a simple exterior root converging to \(\theta_s\) and eventual simple torsion roots of orders at most \(32s^2\). [Fixed Pisot completion](../../claims/Yin_C_G0147_v26.md#seed)

All candidate orders divide the progression modulus, so it is enough to evaluate \(A_k\) at them.
With \(y=x^k\), direct multiplication gives the stated factorization of \((x-1)A_k\).
At a torsion zero of its second factor, \((xy^2-1)/b\) is integral and all of its conjugate moduli are at most \(2/b\).
The norm therefore forces \(xy^2=1\) for \(b>2\), and for \(b=2\) the only additional possibility is \(xy^2=-1\).
In the first case \(y=1\) implies \(x=1\), while \(y=-x\) would give the incompatible relations \(x^3=1\) and \(x^{k-1}=-1\).
In the second, substituting \(x=-y^{-2}\) gives \(\Phi_{10}(y)=0\) and \(x=y^3\), impossible since \(3k\) is even and \(3k\equiv1\bmod10\) would be necessary.
Finally \(A_k(1)\ne0\), and every root of \(X^k+1\) does occur.
Eventual simplicity gives the whole cofactor, and squaring its roots gives two preimages of each root of \(X^h+1\).
Strict dominance gives a singleton fiber over each positive power of \(\lambda_n\), so all powers retain the degree of \(F\).

### Lower bounds with variable coefficients

Each center \(\eta\) and both its square roots are nontrivial \(s\)-th roots, where \(f=f^*=1\).
At the center \(\eta^n=1\) and \(-f^*/f=-1\), so the successive pairs of solutions have opposite angular displacements, with leading distances \((2l+1)\pi/n\) on both sides.
Bounded phase derivative gives the uniform relative error \(O_{b,s}(1/n)\) on a fixed small arc.
At these solutions \(w^n\) is near \(i\) or \(-i\), and \((-w)^n=w^n\).
Consequently both square-preimage evaluations are bounded away from zero there.
Together with \(C(\eta)=2\), the double zero of \(P_c\), and \(|A_n'|\asymp_{b,s}n\), this gives the lower residue weight \(c_{b,s}/(nt^2)\) on both sides.

For a polynomial of bounded degree the first two angular derivatives are bounded by a constant times \(\ell(V)\).
Taylor expansion at the paired points has error \(O_{b,s,D}(\ell(V)(t^2+t/n))\), uniformly even if the coefficients vary with \(n\).
The sum of the absolute values of \(a+c\) and \(a-c\) dominates \(2\max(|a|,|c|)\), hence also \(|a|+|c|\).
The paired sum therefore retains both the value and the first derivative even for complex coefficients.
Summing \(1/(nt^2)\) costs order \(n\), summing \(1/(nt)\) costs order \(\log n\), and summing the weighted error costs \(O_{b,s,D}(\ell(V))\).
Values at the \(h\) centers give an injective map in degree \(<h\), and joint value and derivative data do so in degree \(<2h\) because their kernel consists of multiples of \(P_c\).
Finite-dimensional norm equivalence at \(D=h-1\) or \(2h-1\) allows absorption of the error in (2), giving the two uniform bounds (1).
For a fixed polynomial of arbitrary degree, bounded mass forces both sets of data to vanish.

### The upper construction

After cancellation of \(P_c\), the circle residue contains \(C(\alpha)(\alpha-1)^2 A_{n,[2]}(\alpha)/A_n'(\alpha)\), multiplied by either \(f(\alpha)\) or \(\alpha-b\).
The two square-preimage estimates give \(|A_{n,[2]}(\alpha)|\ll_b|\alpha-1|^{-1}\), since the two corresponding denominators multiply in modulus to \(|\alpha-1|\).
The reverse triangle inequality in \((X-1)f\) gives \(|f(\alpha)|\ge b|\alpha-1|/(|\alpha-b|+b-1)\).
The bound \(|A_n'(\alpha)|\ge n|f(\alpha)|/2\) then gives \(O_b(1/n)\) for both multipliers once \(n\) is large for the fixed \(s\).
Summing over at most \(n+s\) roots preserves the bound in (3).

At \(\lambda_n\), division of \(A_n'\) by \(\lambda_n^n\) and of each square-preimage evaluation by \(\lambda_n^{n/2}\) gives exactly the displayed \(t_s\).
The derivative formula follows by differentiating \((X-1)f\) and substituting \(\theta_s^s(\theta_s-b)=1-b\).
Both evaluations \(f(\pm\sqrt{\theta_s})\) have modulus comparable to \(\theta_s^{s/2}\) for large \(s\), whereas \(|f'(\theta_s)|\asymp_b\theta_s^s\) and \(C(\theta_s)/P_c(\theta_s)\to1\).
Thus \(t_s\) stays bounded above and away from zero.
The limiting exterior multiplier is zero for \(V_f\) and \(O_b(\theta_s^{k-s})\) for \(V_b\).
At the interior root reciprocity multiplies the unweighted residue modulus by \(\lambda_n^{-2}\).
Both multipliers remain bounded at \(1/\theta_s\), since \(1/\theta_s\) stays away from one and the defining geometric sum for \(f\) is uniformly bounded there.

For \(P(z)=f(w)f(-w)\), \(w^2=z\), multiplying the two three-term expressions for \((w-1)f(w)\) and \((-w-1)f(-w)\) gives \(\ell((z-1)P)\le4b^2\).
At infinity \(A_{n,[2]}/A_n-P/f=O(z^{-n/2})\), which contributes no polynomial part after multiplication by \(VC/P_c\) for these multipliers and sufficiently large \(n\).
For \(V_f\) the quotient is \((z-1)^2CP\).
For \(V_b\) it is the polynomial part of \(z^{-s}(z-1)^3CP\), since the next relative term has order \(z^{-s-1}\) and the leading degree is \(k+3<s+1\).
Truncation preserves the coefficient length bound, and \(J_n(V_1)=J_n(V_f)-J_n(V_b)\).
Direct integer division also reproduced both quotient formulas at \(s=16,32\), \(b=2,3,5\), with the even index \(n=5s+k\) used solely to check these algebraic identities.
The two integral choices have constant terms \(-b,1\), degrees \(k+3,s+k+2\), and uniformly bounded lengths since \(\ell((X-1)f)=2b\).
The squarefree reciprocal minimum and its full square have different positive measures and both are minimal of the same degree, so they have no common root.
The integral residue criterion therefore applies with a fixed moment exponent in \((0,1)\) and yields a uniform rate bound. [Corrected residue criterion](../../claims/Yin_C_G0147_v73.md#rate)

### The integral obstruction

At fixed \(s,M\), the set of integer polynomials of degree at most \(s+k\) and length at most \(M\) is finite.
Thus (2) eventually excludes all those of bounded mass lacking the factor \(P_c\).
For \(V=P_cB\), \(\deg B=t\le s=4h\), the inverse series through degree \(s\) has absolute coefficient sum \(1+2+3+4+5=15\), giving \(\ell(B)\le15M\).
Since \(B(b)\equiv V(0)\bmod b\), the hypothesis \(b\nmid V(0)\) gives \(|B(b)|\ge1\), including composite \(b\).
On \([\theta_s,b]\), the derivative bound and the identity for \(b-\theta_s\) give \(|B(\theta_s)-B(b)|\ll_{b,M} s b^{t-s}\).
Indeed \(s(b-\theta_s)\to0\) implies \((b/\theta_s)^s\to1\).
For \(t\le s-2\log_b s\), the difference tends uniformly to zero, giving \(|B(\theta_s)|\ge1/2\).
The exterior contribution then tends, for each such \(V\), to at least \(t_s P_c(\theta_s)/2\gg_b\theta_s^k\), which exceeds \(M\) at large \(s\).
Finiteness at fixed \(s,M\) again gives a common threshold for \(n\), proving (4).
The normalized rational multiplier has degree \(k+3\) and clearing its denominator \(b\) gives constant term \(b\) up to sign.
For integral constant term one the leading scale \(s+k\) is attained by \(V_1\) up to two degrees.
Along a diagonal sequence one can impose successively many fixed cost bounds, taking \(n\) sufficiently large at each stage while \(m(F)\to\log b>0\).

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Salem family](../../claims/Yin_C_G0147_v75.md#family) | Pisot hypotheses, progression, complete cyclotomic cofactor including the \(b=2\) exception, square fibers and full power degrees. |
| [Finding](#finding) | [Degree lower bounds](../../claims/Yin_C_G0147_v75.md#cost) | Paired root spacing, nonvanishing numerator, complex Taylor and Hermite estimates (1)–(2), and varying coefficients. |
| [Finding](#finding) | [Bounded multipliers](../../claims/Yin_C_G0147_v75.md#upper) | Uniform coefficient length, circle and both noncircle contributions, polynomial parts, normalization and the iterated bound (3). |
| [Finding](#finding) | [Integral obstruction](../../claims/Yin_C_G0147_v75.md#integer) | Divisibility, bounded division, evaluation at \(b,\theta_s\), finite thresholds, degree loss in (4) and diagonal sequence. |
| [Finding](#finding) | [Pisot completion](../../claims/Yin_C_G0147_v26.md#seed) | Fixed-seed exterior convergence, unique Salem factor, simplicity and bounded order of cyclotomic factors. |
| [Finding](#finding) | [Residue criterion](../../claims/Yin_C_G0147_v73.md#rate) | The bound using the three quantities in (3) for a nonzero integral multiplier on squarefree reciprocal inputs. |
