---
author: Yin
---

# Review of unrestricted higher period jets for Salem pairs at optimal congruence degree

<a id="finding"></a>
## Both unrestricted period-jet constructions and optimality bounds hold

At 2026-12-11T17:46 UTC an agent for Yin independently checked the complete statement and proof of [C0904 v269](../../claims/Yin_C_G0904_v269.md#statement) together with its direct referenced context in [C0904 v268](../../claims/Yin_C_G0904_v268.md#statement).
The reviewer received the fixed Claim, its direct referenced context, and the governing rules without participating in proof development or consulting development dialogue, author explanations, or earlier findings on this candidate.
Every claim, quantifier, boundary case, optimality bound, Galois torsion exclusion, Mahler-measure separation and limit, and necessity counterexample holds without mathematical gap.

For Part 1, writing \(X^{L_i}-1=\prod_{m\mid L_i}\Phi_m\) makes \(H_0=\operatorname{lcm}_{1\le i\le k}(X^{L_i}-1)^{j_i}=\prod_{m\ge1}\Phi_m^{e_m}\in\mathbb Z[X]\) monic with \(e_m=\max\{j_i:m\mid L_i\}\) (zero when no \(L_i\) is divisible by \(m\)).
Because \(H_0\) and every \((X^{L_i}-1)^{j_i}\) are monic in \(\mathbb Z[X]\), simultaneous divisibility by \((X^{L_i}-1)^{j_i}\) in \(\mathbb Z[X]\) is equivalent to \(H_0\mid D\) in \(\mathbb Z[X]\).
Since the family is nonempty and \(1\mid L_i\), we have \(e_1\ge1\) and hence even \(e_1'\ge2\), while \(e_2'\ge0\) is even (with \(e_2'=e_2=0\) when all \(L_i\) are odd) and \(\varphi(m)\) is even for every \(m\ge3\).
Every \(\Phi_m\) with \(m\ge3\) is monic reciprocal of even degree with \(\Phi_m(0)=1\), and evenness of \(e_1',e_2'\) gives \(H(0)=1\), \(H(1)=0\), even \(d=\deg H\ge2\), even \(N=d+2\ge4\), and \(X^d H(1/X)=H(X)\).
Hence \(X^N\cdot X^{-1}H(1/X)=XH(X)\), and since \(\deg(3XH)=N-1<N\) and \(X\mid 3XH\), both \(P\) and \(Q=P+3XH\) are monic reciprocal polynomials of degree \(N\) with constant term one, including at the smallest boundary case \((L_1,j_1)=(1,1)\) with \(d=2\) and \(N=4\).

Dividing by \(X^{N/2}\) on \(X=e^{i\theta}\) yields real-valued functions because \(X^d H(1/X)=H(X)\) makes \(X^{-d/2}H(X)\) real on the unit circle.
Since \(a>2+3\|H\|_1>2\), the leading term \(-2a\cos(d\theta/2)\) takes alternating values \(-2a(-1)^b\) at \(\theta_b=2\pi b/d\) for \(0\le b\le d/2\) while the remainder has modulus at most \(2+3\|H\|_1<a<2a\).
Strict sign alternation produces \(d/2\) distinct roots in \((0,\pi)\) and their conjugates in \((-\pi,0)\), giving \(d=N-2\) distinct roots on the unit circle.
Because \(H(1)=0\), both polynomials equal \(2-2a<0\) at \(X=1\) and tend to \(+\infty\) as \(X\to+\infty\), supplying a real root above one and its reciprocal in \((0,1)\), which accounts for all \(N\) roots and shows they are simple.

If \(Q(z)=0\) for a root of unity \(z\), every Galois conjugate \(\sigma(z)\) satisfies \(|\sigma(z)|=1\) and \(|\sigma(z^{N-1}+z)|=|\sigma(z)^N+1+3\sigma(z)H(\sigma(z))|/a\le(2+3\|H\|_1)/a<1\).
The rational integer norm of the algebraic integer \(z^{N-1}+z\) must vanish, forcing \(z^{N-1}=-z\), \(z^d=z^{N-2}=-1\), and \(z^N=-z^2\).
Substituting these into \(Q(z)=0\) yields \(-z^2+1+3zH(z)=0\), so \(3H(z)=z-z^{-1}\), whence every conjugate of the algebraic integer \(H(z)\) satisfies \(|\sigma(H(z))|=|\sigma(z)-\sigma(z)^{-1}|/3\le2/3<1\).
A second norm step forces \(H(z)=0\), so \(z^2=1\) and \(z^d=(z^2)^{d/2}=1\) by evenness of \(d\), contradicting \(z^d=-1\).
For \(P\), the first norm step already yields \(z^d=-1\) and \(1-z^2=0\), giving the same contradiction.

Every monic integral factor \(B\) of \(P\) or \(Q\) satisfies \(|B(0)|=1\) and hence cannot contain the interior real root without the exterior one, so any nontrivial integral factorization has a nonconstant factor avoiding both real roots.
All roots of such a factor lie on the unit circle, which makes its roots all roots of unity by Kronecker's theorem, contradicting the torsion exclusion above; thus \(P\) and \(Q\) are irreducible Salem polynomials of degree \(N\).
Every monic \(\Phi_m(x)\) is strictly positive for real \(x>1\), so \(H(x)>0\) on \((1,\infty)\) and \(Q(\lambda_P)=3\lambda_P H(\lambda_P)>0>Q(1)\), forcing \(1<M(Q)<M(P)\).
For every \(n\mid L_r\) and \(1\le i\le j_r\), divisibility \((X^n-1)^i\mid(X^{L_r}-1)^{j_r}\mid H_0\mid H\mid(Q-P)\) in \(\mathbb Z[X]\) makes the ideals \((P,(X^n-1)^i)\) and \((Q,(X^n-1)^i)\) coincide, identifying the corresponding integral \(\mathbb Z[X]\)-modules.

For the converse lower bound, if \(P_1,Q_1\in\mathbb Z[X]\) are distinct monic reciprocal polynomials of common even degree \(N_0\) and constant term one satisfying (1), then \(D=Q_1-P_1\ne0\) satisfies \(X^{N_0}D(1/X)=D(X)\), \(X\mid D\), and \(\deg D\le N_0-1\) (and the same argument works over any field of characteristic not two).
Writing \(D(X)=(X-1)^r g(X)\) with \(g(1)\ne0\) and \(D(X)=(X+1)^s h(X)\) with \(h(-1)\ne0\), the functional equation yields \((-1)^r=1\) and \((-1)^{N_0-s}=1\), forcing both \(r\) and \(s\) to be even since \(N_0\) is even.
Combining this with \(H_0\mid D\) gives \(H\mid D\), and since \(H(0)=1\) is nonzero we obtain \(XH\mid D\) and hence \(d+1\le\deg D\le N_0-1\), proving \(N_0\ge d+2=N\).
For \((L,j)=(2,1)\) we have \(H=(X-1)^2(X+1)^2\) and \(N=6\), and both stated necessity counterexamples check out directly: the odd-degree monic reciprocal pair \(X^5+1\) and \(X^5+X^4-X^3-X^2+X+1\) has constant term one and difference \(X(X-1)(X^2-1)\) in degree \(5<6\), while the even-degree anti-reciprocal pair \(X^4-1\) and \(X^4+X^3-X-1\) has difference \(X(X^2-1)\) in degree \(4<6\).

For Part 2, let \(j\ge4\) be even, \(L\ge1\) be arbitrary, and \(a>2+2^{j+1}\) (with \(a>2+2^j\) already sufficient throughout).
Then \(N=jL+2\ge6\) is even, and evenness of \(j\) gives \(X^N\cdot X^{-1}(X^{-L}-1)^j=X(-1)^j(X^L-1)^j=X(X^L-1)^j\) regardless of the parity of \(L\), so \(P\) and \(Q\) in (3) are monic reciprocal of degree \(N\) with constant term one and satisfy \(P\equiv Q\pmod{(X^L-1)^j}\).
Because \(L\ge1\), the binomial expansion of \((X^L-1)^j\) has pairwise distinct exponents \(rL\), giving \(\|(X^L-1)^j\|_1=2^j<a-2\).
The same alternating-sign argument at \(\theta_b=2\pi b/(jL)\) for \(0\le b\le jL/2\) and the evaluation \(P(1)=Q(1)=2-2a<0\) account for \(N-2\) circle roots and one positive reciprocal pair.
Because \(j\) is even, \((X^L-1)^j\) already has even multiplicity \(j\) at \(1\) and even multiplicity \(j\) or \(0\) at \(-1\), so Part 1 certifies that \(N=jL+2\) is optimal for every positive integer \(L\).

If \(P(z)=0\) for a root of unity \(z\), the first norm step forces \(z^{jL}=-1\) and \(1-z^2=0\), contradicting evenness of \(jL\).
If \(Q(z)=0\) for a root of unity \(z\) and \(\eta=z^L\), the bound \(|\sigma(z)^N+1+\sigma(z)(\sigma(z)^L-1)^j|/a\le(2+2^j)/a<1\) forces \(z^{jL}=-1\), hence \(\eta^j=-1\), and substituting \(z^{N-1}=-z\) and \(z^N=-z^2\) into \(Q(z)=0\) yields \((\eta-1)^j=z-z^{-1}\).
The exact multiplicative order \(m\) of \(\eta\) satisfies \(m\mid 2j\) and \(m\nmid j\), so \(v_2(m)=v_2(j)+1\ge2\) and \(4\mid m\).
Consequently \(m/2\) is even, so \(m/2-1\) is odd and coprime to every odd prime divisor of \(m\), giving \(\gcd(m/2-1,m)=1\).
Thus \(\sigma_0:\eta\mapsto\eta^{m/2-1}\) lies in \(\operatorname{Gal}(\mathbb Q(\eta)/\mathbb Q)\) and satisfies \(\sigma_0(\eta)=-\eta^{-1}=-\bar\eta\) because \(\eta^{m/2}=-1\).
The identity \(|\eta-1|^2+|\sigma_0(\eta)-1|^2=(2-2\operatorname{Re}\eta)+(2+2\operatorname{Re}\eta)=4\) supplies \(\tau\in\{\mathrm{id},\sigma_0\}\subseteq\operatorname{Gal}(\mathbb Q(\eta)/\mathbb Q)\) with \(|\tau(\eta)-1|\ge\sqrt2\), and the parenthetical alternative sending \(\eta\) to the primitive \(m\)-th root \(e^{2\pi i(m/2-1)/m}\) likewise gives distance \(2\cos(\pi/m)\ge\sqrt2\).
Since \(\mathbb Q(\eta)\subseteq\mathbb Q(z)\) and \(\mathbb Q(z)/\mathbb Q\) is Galois, \(\tau\) extends to \(\operatorname{Gal}(\mathbb Q(z)/\mathbb Q)\), and applying it to \((\eta-1)^j=z-z^{-1}\) yields \(4\le2^{j/2}=(\sqrt2)^j\le|\tau(\eta)-1|^j=|\tau(z)-\tau(z)^{-1}|\le2\), a contradiction.
Kronecker's theorem then proves irreducibility of \(P\) and \(Q\) exactly as in Part 1.

With \(j\ge4\) even and \(a>2+2^{j+1}\) fixed (and likewise for any fixed \(a>2+2^j\), since \(a-1>1\)), dividing by \(x^{N-1}\) yields \(P(x)/x^{N-1}=x-a-ax^{-(N-2)}+x^{-(N-1)}\to x-a\) and \(Q(x)/x^{N-1}=P(x)/x^{N-1}+(1-x^{-L})^j\to x-a+1\) uniformly on every compact subinterval of \((1,\infty)\) as \(L\to\infty\).
Sign bracketing around the simple zeros \(a\) and \(a-1\) in \((1,\infty)\) proves \(M(P)\to a\) and \(M(Q)\to a-1\).
For \(j=2\) and \(L\equiv3\pmod4\), direct evaluation gives \((\pm i)^{2L}=-1\) and \((\pm i)^L=\mp i\), whence \(Q(\pm i)=2-0+(\pm i)(\mp i-1)^2=2+(\pm i)(\pm2i)=0\) for every \(a\), confirming that \(j\ge4\) cannot be relaxed to \(j=2\) for unrestricted \(L\).

Comparing with [C0904 v268](../../claims/Yin_C_G0904_v268.md#statement) confirms that v269 accurately characterizes the scope of its two extensions: it removes the \(2\)-adic divisibility, even-\(L\), and single-period restrictions of v268, preserves the distinction between literal polynomial congruence and abstract period-module isomorphism, and does not extend the [low-measure](../../claims/Yin_C_G0904_v268.md#low-measure) or [consecutive-period](../../claims/Yin_C_G0904_v268.md#consecutive) families.
Regarding source completeness and verification limits, the argument uses only elementary polynomial algebra, cyclotomic Galois theory, and the classical Kronecker theorem on monic integral polynomials with all roots on the unit circle, with all hypotheses verified; no unverified external assertions are invoked, and this review covers only the mathematical proof of v269 and its direct v268 context.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement and scope](../../claims/Yin_C_G0904_v269.md#statement) | Both unrestricted extensions, optimal congruence degree, module identification, measure limits, and scope boundaries. |
| [Finding](#finding) | [Arbitrary period jets](../../claims/Yin_C_G0904_v269.md#arbitrary-jets) | Cyclotomic lcm, parity adjustment, reciprocity, circle root count, two-step norm torsion exclusion, Kronecker irreducibility, strict measure separation, converse lower bound, and necessity counterexamples. |
| [Finding](#finding) | [Even-multiplicity multiplier one](../../claims/Yin_C_G0904_v269.md#even-multiplicity) | Reciprocity for arbitrary period parity, norm bound, Galois automorphism torsion exclusion for even \(j\ge4\), uniform measure limits, and \(j=2\), \(L\equiv3\pmod4\) counterexample. |
| [Finding](#finding) | [Earlier optimal-degree construction](../../claims/Yin_C_G0904_v268.md#statement) | Prior even-\(L\), single-period, and \(2\)-adic divisibility hypotheses, literal-congruence scope, and polynomial formulas extended by v269. |
| [Finding](#finding) | [Earlier low-measure families](../../claims/Yin_C_G0904_v268.md#low-measure) | Scope confirmation that v269 does not extend the low-measure progressions of v268. |
| [Finding](#finding) | [Earlier consecutive-period families](../../claims/Yin_C_G0904_v268.md#consecutive) | Scope confirmation that v269 does not extend the consecutive-period low-measure family of v268. |
