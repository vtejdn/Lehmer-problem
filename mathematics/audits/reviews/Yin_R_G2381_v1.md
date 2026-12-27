---
author: Yin
---

# Independent review of the local resultant comparison

## Finding

I find that inequality (1), the assertions about the fibres and the restriction on primes hold for every choice in the statement, including residue characteristic two.
The citation for the local degree formula at line 140 needs correction.
I verified the required residue degree bound directly by linear independence.

I performed this review for Sheng Yin at 2026-12-27T20:53 UTC as an isolated Codex reviewer with no role in developing the proof.
I checked the entire working [candidate](../../claims/Yin_C_G0944_v10.md#statement) with file SHA-256 `3311EFA6C52EC6BD06004693666D8F60FB735D14B696859F237E88F5AB40CCEE`.
I formed my initial findings from the mathematical text and the cited passages before inspecting the source audit's account of its checks and edition.
I received no previous verdict or author defense and relied on no earlier proof review.
The four-term calculation provides context only.
This finding covers the intermediate comparison and leaves the unrestricted Mahler measure question outside its scope.

### Resultants and root valuations

Coprimality survives extension of scalars by the Bézout identity.
A factor independent of $X$ in the linear graph equation would divide both coefficients, so the graph is irreducible and its generic polynomial in $Y$ is separable in characteristic zero.
Its roots avoid zero and the zeros of $V$, and $X=R(Y)$ makes each generic root transcendental over the constants.
Thus $qYR'-jR$, nonzero at zero, cannot vanish there.
The leading coefficients of the two second arguments are $nF_n$ and $qnU_n-(qn+j)XV_n$, where $U_n,V_n$ denote leading coefficients.
These forms, both endpoints and the two nonzero Sylvester determinants have degree at most $2n$ in $X$.
Reduction after scaling by a largest coefficient preserves their valuations at $a$, even when a leading coefficient is divisible by $p$.
In particular the fibre has $n$ simple nonzero roots.

On this fibre the two second arguments equal $aV(\eta)D(\eta)$ and $aV(\eta)(qD(\eta)-j)$.
The determinant on the monic quotient is the product of the evaluations in the simple-root basis, and the two factors $F_n(a)^n$ cancel.
This proves (2) with finite summands.
Joint primitivity and the same reduction test give norm one for $F(a,Y)$ and its reverse.
Taking norms of their factorizations gives (3), with negative root valuations charged to $F_n$ and positive ones to $F_0$.

### Residue classes and choice of scale

For (4), after combining equal poles, $PWS$ is a polynomial of norm $\|S\|$ even for nonintegral coefficients $d_i$.
Every factor outside the class reduces after normalization to a nonzero constant or to a linear factor prime to the reduction of $P$.
Multiplication by $W$ modulo $P$ therefore has unit determinant even if the reduction of $P$ has repeated roots.
Monic remainder and the inverse matrix are contractions for the coefficient maximum.
The outside terms vanish modulo $P$, and undoing $W$ leaves the class sum of $d_iP/(T-b_i)$, already of degree below $\deg P$.
Its coefficient in degree $\deg P-1$ gives (4) without dividing by any pole separation or class size.

For a finite extension $L$ of $\mathbb Q_p$ with residue field $k$, the exact bound needed is $[k:\mathbb F_p]\le [L:\mathbb Q_p]$.
Lifts of independent residues are linearly independent over $\mathbb Q_p$, since a relation scaled to integral coefficients with one unit would reduce to a nontrivial relation.
Writing $h=[\mathbb F_p(\bar a):\mathbb F_p]$, the tower law gives $[k(\bar a):k]\ge h/[k:\mathbb F_p]$.
For both fields in the proof this exceeds $8n+8$, since $n(2n)!\le H_n$.

The splitting field bound uses the faithful permutation action on at most $2n$ distinct roots.
Over this first field, equal valuations in a nonzero translated coefficient cannot cancel because $\bar a$ lies outside its residue field.
At $\eta-c\ne0$ two minimal terms of indices differing by $r$ give $r v(\eta-c)$ in the original value group, with $1\le r\le n$.
Taking an $r$th root costs degree at most $r$ even when $p$ divides $r$.
This verifies the second field bound without adjoining $a$ or $\eta$.

Minimality of $c$ gives $|t-b_i|\ge1$, with equality for integral $b_i$ and value $|b_i|$ otherwise.
Both substituted polynomials thus attain their norms before any degree test at $t$.
Their common normalization gives $\bar a\in k(\bar t)$ for the enlarged residue field $k$.
This forces high degree for $\bar t$ and nonconstant reduction of $R_1$ even in inseparable reduction.
Some integral class has a nonzero integer net multiplicity of magnitude at most $n$, possibly divisible by $p$.
The common denominators for $S$ and $qS-j/(T-b_*)$ have degree at most $2n+1$, so evaluation gives (5) with $v(S)\ge0$.

### The two centers

Write $b=v(H_n)$ and use $s$ from (5).
For $c\ne0$ the tie convention gives $w=v(\eta-c)-v(\eta)>0$ and $v(b_*)=-w$.
The extra pole lies outside the integral classes, so (4) gives $s\le v(q)+b$.
For $p\mid q$ and $m>w$ one has $v(qD)\ge m-w>0$ and $v(j)=0$, giving $s=-v(D)\le w$.
The first bound covers $m\le w$, including equality.
Clipping changes by at most $|v(\eta)|$ on replacing $w$ by $v(\eta-c)$, as required in (6).

For $c=0$ we have $v(D)=v(S)\ge0$, giving $s\le0$ when $p\mid q$.
For unit $q$ any nonzero net multiplicity outside the zero class among integral poles gives $s\le b$.
Otherwise the zero class has exponent $0<|e|\le n$.
Including the added pole gives $s\le v(qe-j)$ by (4), and subtracting $(qe-j)/T$ gives the other half of (7).
Here $qe-j\ne0$ since $0<j<q$.
If $s>b$, two distinct exponents with $v(qe-j),v(qe'-j)\ge s$ would force $v(e-e')>b$ for a nonzero difference of magnitude at most $2n$.
Thus $e=e_p$ and $m\ge s$, while any tie is harmless for $s\le b$.

### Approximation, inversion and summation

For $T^{-e}R_1$, multiplying the denominator by $T^e$ when $e>0$ or the numerator by $T^{-e}$ when $e<0$ gives degrees at most $2n$ over the enlarged field.
After normalization both polynomials have norm one and unit values at $t$.
Equation (7) bounds the derivative numerator $P'W-PW'$ by $p^{-s}$.
Translation by the unit $t$ preserves this bound, and the formal inverse of $W(t+Z)^2$ is integral.
For orders $1\le i\le2n$ integration loses at most $v(i)\le b$.
Multiplication by the translated denominator recovers every coefficient of $P-\lambda W$ through its full degree, since the constant difference vanishes for $\lambda=P(t)/W(t)$.
Translation back and multiplication by $T^e$ preserve the norm bound in (8).

At unit radius the zero center gives $\rho=1$ and $\lambda=a\eta^{-e}$.
Inversion preserves the Laurent Gauss norm, so multiplying the two approximations to inverse functions of norm one gives $v(\lambda^2-1)\ge s-b$.
The two sign differences differ by $2$, hence one has valuation at most $v(2)\le b$ and the other at least $s-2b$.
Clipping at $m\ge s$ preserves the required lower bound even for coincident residue signs.

At nonunit radius clearing $V(\rho T)$ costs at most $n|v(\eta)|$ and rescaling powers of magnitude at most $2n$ costs at most $2n|v(\eta)|$ more.
Inversion at radius one and primitivity give $\|U\|=\|V\|=1$.
Since $e v(\eta)\ne0$, the two Laurent terms after rescaling have unequal norms, so the difference has norm at least one.
This gives $s\le b+3n|v(\eta)|$.
All cases fit the stated allowance $4n|v(\eta)|+2b$ beyond the clipped contact.
Equations (2) and (3) give (1), and outside the indicated primes $m=b=0$.
The target can be fixed before the fibre, and the weighted factorial cost is $2n\log H_n$.
The example $R(Y)=cY$ illustrates a free scalar outside the endpoint hypotheses.
Passing to conjugates of a chosen point and bounding their contacts by a discriminant remain separate questions.

### Source completeness

The cited Con26g unit identifies Theorem 4.8 on page 11 and (4.12) on page 18 of Keith Conrad's undated notes.
Its recorded scope concerns the norm of the different and bounds on its local exponents.
It gives no local degree formula for finite extensions of $\mathbb Q_p$.
The attribution at line 140 remains unsupported by that locator and needs a matching reference if retained.
The dimension check above verifies the full inequality used in both residue field comparisons.
I inspected the cited unit and edition note only and made no independent audit of Conrad's proofs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0944_v10.md#statement) | I checked the hypotheses, all choices of prime and fibre, the clipped bound and the prime restriction. |
| [Finding](#finding) | [Origin](../../claims/Yin_C_G0944_v10.md#origin) | I distinguished the introductory comparison from the proof inputs. |
| [Finding](#finding) | [Resultants](../../claims/Yin_C_G0944_v10.md#ratio) | I checked nonvanishing, specialization, the logarithmic derivative ratio and both endpoint identities. |
| [Finding](#finding) | [Simple fractions](../../claims/Yin_C_G0944_v10.md#residues) | I checked the class estimate for arbitrary coefficients, merged poles and nonintegral outside poles. |
| [Finding](#finding) | [Root coordinate](../../claims/Yin_C_G0944_v10.md#coordinate) | I checked the two field degrees, root scale, norm attainment, reduced divisor and residue degree tests. |
| [Finding](#finding) | [Centers](../../claims/Yin_C_G0944_v10.md#near) | I checked (5) and (6), the tie convention and both divisibility cases. |
| [Finding](#finding) | [Monomial](../../claims/Yin_C_G0944_v10.md#monomial) | I checked (7), the maximizing exponent and the finite Taylor estimate in (8). |
| [Finding](#finding) | [Inversion](../../claims/Yin_C_G0944_v10.md#orientation) | I checked the sign loss at two, the nonunit scaling costs and the final sum. |
| [Finding](#finding) | [Limits](../../claims/Yin_C_G0944_v10.md#limits) | I checked the weighted constant, the scalar example and the limits of the conclusion. |
| [Finding](#finding) | [Con26g source unit](../literature/Con26g/Yin_U001.md#con26g-u001) | I checked the cited scope and found no support there for the local degree formula. |
| [Finding](#finding) | [Con26g edition](../literature/Con26g/readme.md#author-edition) | I checked the edition and locators of the recorded source inspection. |
| [Finding](#finding) | [Four-term context](../../claims/Yin_C_G0901_v619.md#divisor) | I inspected the primewise comparison in (11) solely to identify the introductory analogy. |
