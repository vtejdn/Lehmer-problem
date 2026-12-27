---
author: Yin
---

# Independent review of complementary pairs with a prescribed reciprocal factor

## Finding

I found no mathematical gap in the statement or any argument of Yin_C_G0933_v175.
The relative norm condition decides existence with a free scalar.
The minimum integer scalar at a fixed residue and minimum width can exceed a scalar at a larger width by an exponentially growing factor.
This finding covers the intermediate claim only and makes no Task determination.

Sheng Yin is the human record author.
I completed the mathematical review at 2026-12-27T10:55 UTC as a Codex agent in a fresh isolated context with no role in developing the proof.
I checked the entire working file `mathematics/claims/Yin_C_G0933_v175.md`, 16,560 bytes with SHA-256 `7ACBB6F885153B36B9B97D3F6A4687A2B2FF5363106D6D37ED8647DE82F524C0`.
I received the fixed input, the original question, the review scope and the main agent's startup facts.
I formed my initial findings from the candidate and the mathematical portions of its cited inputs with assessment histories withheld.
I then compared the relevant decisions, earlier findings, source evidence and the stated context.
I used no development dialogue or author defense.

### Field criterion and lifting

Irreducibility and positive total measure exclude a root of unity, since all its conjugates would have modulus one.
Reciprocity makes the inverse a distinct conjugate in the same field.
The automorphism sending the generator to its inverse fixes $\tau$ and has order two, and the quadratic equation over $K_0$ gives degree exactly two.
Thus $1,\delta$ form a basis, with $\sigma(\delta)=-\delta$.
Writing $D=\delta^2$, the equation $x^2-Dy^2=-1$ gives $D=(x/y)^2+(1/y)^2$ for $y\ne0$.
For $y=0$ the two squares in the candidate sum to $((t+1)^2-(t-1)^2)/4=t$.
Conversely $D=u^2+v^2\ne0$ permits a choice with $v\ne0$, and $(u+\delta)/v$ has norm $(u^2-D)/v^2=-1$.

Evaluation induces the quotient by $(P)$ on rational Laurent polynomials because $\alpha\ne0$ and $P$ is minimal.
A vanishing entry in the evaluated identity forces the other to vanish in the field.
Hence condition 4 gives a defined ratio of norm $-1$.
At any circle conjugate the two factors in this norm would be complex conjugates, which excludes that root.
Reciprocity then gives a continuous real function $X^{-g}P$ of constant nonzero sign on the circle.
In reduction from $\mathcal R_2$ to $\mathcal R_1$ the kernel $(P)/(P^2)$ is stable under the involution and has square zero.
The error $b=1+uu^\star$ belongs to that kernel and is fixed by the involution.
The correction has norm multiplier $(1+b/2)^2=1+b$, so the corrected norm is $(-1+b)(1+b)=-1$ and the reduction is unchanged.

### Interpolation and the integral lattice

The map $(U,V)\mapsto U-hV$ from the space of polynomial pairs of degree at most $w$ into the quotient has kernel dimension at least $2(w+1)-ed=2$.
For a kernel vector, $X^w\mathcal N(x)$ lies in $(P^e)$ by the norm of $h$, and coprimality with $X$ gives ordinary divisibility.
Its degree is at most $2w=ed$.
A nonzero vector has positive sum of absolute squares somewhere on the circle, so the quotient is a nonzero constant and $\mathcal N(x)=cZ^e$ with $c>0$.
The coefficient at lag $w$ is $\varepsilon^e c$, which forces width $w$ and gives integrality of $c$ for integral vectors.
Evaluation at one is injective by $cZ(1)^e>0$, so the dimension is exactly two.

Reduction modulo $P$ ties the two entries by a nonzero multiplier.
Joint divisibility is impossible at level one by degree.
At level two it gives $U=aP$ and $V=bP$ with $a,b$ rational.
Cancellation in the divisibility by $P^2$ yields $a=h_0 b$.
If $b=0$ the column vanishes, and otherwise $h_0$ would have a rational square as its norm.
Thus each entry survives reduction.

Reversing to length $w+1$ preserves the degree bound, and $hU^\star=-V^\star$ in the quotient verifies the congruence for $Jx$.
Evaluation sends $J$ to multiplication by $\mathrm i$.
At level two $Z^2=PP^\star$, and the nonzero Gaussian rational $s=(U(1)+\mathrm iV(1))/Z(1)$ has squared modulus $c$.
Using the two rational coordinates of $1/s$ therefore gives scalar one at evaluation and hence everywhere.
This proves condition 3 from condition 1, and clearing by an integer $q$ gives condition 4 with scalar $q^2$.

The image of the integral kernel is nonzero by clearing denominators and is an ideal by additivity and stability under $\mathrm i$.
Rounding the quotient by an element of least nonzero modulus gives a remainder in the ideal with modulus at most $1/\sqrt 2$ times that minimum.
It must vanish.
Injectivity now gives unique integer coordinates for a chosen generator, including for the zero column.
Taking squared moduli at one gives precisely $(a^2+b^2)c_h$ and proves minimality at the stated width.

### Clearing at level two

A positive integer $q$ clears some normalized rational solution at the given residue exactly when $q^2/c_h$ is an integral sum of two squares.
This follows in both directions by scaling (2).
In particular $2v_p(q)\ge v_p(c_h)$ for every prime.
For the product $q_0$ in (3), $m=q_0^2/c_h$ is integral and equals $|q_0/s|^2$ using $s$ for $x_h$.
Write $m r^2=\gamma\bar\gamma$ with $\gamma$ a Gaussian integer and $r$ a positive integer.
If a rational prime remains prime in the Gaussian ring, conjugation fixes its valuation and the valuation on an ordinary integer is unchanged, so its exponent in $m$ is even.
Every prime with odd exponent therefore factors into two nonunits by Euclidean factorization.
Their positive integer norms multiply to $p^2$, forcing both norms to be $p$, including in the ramified case.
One factor for each odd exponent and an integer for the remaining square give norm $m$.
Thus $q_0$ works and divides every admissible clearing integer.
The minimization allows the rational solution to vary at fixed $h$.

### Longer columns and the example

In (4) the mixed inner product cancels as $X^w(-U_0^\star V_0^\star+V_0^\star U_0^\star)=0$.
Both diagonal entries equal $c_hZ^e$ and the determinant is $X^wc_hZ^e=\varepsilon^ec_hP^e$.
The two determinants in $\operatorname{adj}(M_h)x$ vanish modulo $P^e$ because all three columns reduce to multiples of $(h,1)^{\mathsf T}$ even in the ring with nilpotents.
Monic division over the integers reduces the degree bound from $2w+k$ to $k$.
Multiplication by $\varepsilon^e$ then gives $M_h y=c_h x$.
Comparing norms gives $\mathcal N(y)=C c_h$, and the nonzero determinant gives uniqueness.
Conversely coefficientwise divisibility by $c_h$ gives an integral column of degree at most $w+k$, and division by this scalar preserves the residue in the rational quotient.
Equation (4) gives the claimed norm, and reduction of $M_h y$ modulo $P$ tests nontriviality separately.

A common Laurent shift preserves the norm and the ratio.
For a nontrivial solution, $V$ survives reduction modulo $P$, so it is coprime to $P^e$ and invertible in $\mathcal R_e$.
Division of the norm identity by $VV^\star$ there gives the unique residue of norm $-1$.
Lag $w$ forces width at least $w$, and the constant coefficient in (5) counts the squares of all coefficients of $y$.

For the quadratic example the discriminant is five and $X^{-1}U=t-1$.
Adding $4(2-t)$ to $(t-1)^2$ gives $(3-t)^2$.
The opposite signs cancel the cross terms, giving scalar two, and the extreme coefficients give width $m+2$ for large $m$.
Since $U(\alpha)=2\alpha$ and $V(\alpha)=2(1-\alpha)$, both new entries survive and the nonzero difference $h_m(\alpha)-1$ is $O(\alpha^{-m})$.
For the short integral pair, $1+9+1=11$ gives squared coefficient sum $11c_{h_m}$.
At the two fixed roots the evaluations are therefore $O(\sqrt{c_{h_m}})$ with constants independent of $m$.
The factor $B(\alpha)\ne0$ makes $(A-B)(\alpha)$ nonzero and of size $O(\alpha^{-m}\sqrt{c_{h_m}})$.
Its product with $(A-B)(\alpha^{-1})$ is a nonzero integer, giving $1\ll\alpha^{-m}c_{h_m}$.
Each comparison fixes $h_m$ across the two widths, while $m$ varies the residue and leaves $\mu=\log\alpha$ fixed.

### Growth on shrinking sequences

For $e=1$ the numerator $F=U_0^2$ has span at most $2g$, and for $e=2$ the numerator $F=U_0$ has span at most $d$.
Both are integral and survive modulo the prime $(P)$.
The field criterion excludes circle roots and $Z=|P|$ there, giving $|F/P|\le c_h^{1/e}$.
In v172 the monic product $J(F)$ is the absolute determinant of multiplication by $F$ modulo $P$, hence at least one.
The reflected evaluations contribute $n\mu$ for span $n$, and the fiber determinant bound and the Poisson image give $A\ge E\ge-\log(1-\exp(-2\mu))$.
Thus (3) of v172 at infinity yields
$$
c_h^{1/e}\ge \exp(-(1+n/d)\mu)(1-\exp(-2\mu))^{-2}
\ge \exp(-2\mu)(1-\exp(-2\mu))^{-2}.
$$
Since $1-\exp(-2\mu)\le2\mu$, the lower bounds are uniform in the residue and have orders $\mu^{-2}$ and $\mu^{-4}$ respectively.
The denominator at level two is at least $\sqrt{c_h}\gg\mu^{-2}$.

For $L>d$, the inner sum in (1) of v167 is the coefficient at lag $j-i$ of $FF^\star$.
For $F=P$ these coefficients form $G_L$, so contracting the two autocorrelation matrices of the full identity with $G_L^{-1}/L$ gives $C(L-d)/L$.
Each cost is nonnegative as a sum of quadratic forms of the positive definite inverse.
On any shrinking sequence take a fixed $\eta>0$ and an integer $L>d$ at least $d(\log(3d))^3\mu^{-(2+\eta)}$.
The integral nontrivial column has both entries outside $(P)$, so the line theorem applies even with varying unbounded spans.
Consequently $\mu C\ge\mu\mathcal Q_L(U)\to\infty$.
The stronger estimates above use the short span.
The example supplies no shrinking sequence, and the existence equivalence supplies no uniform upper bound for the integral scalar.
The original question also includes polynomials with circle roots and unrestricted factorization.

### Evidence and limits

I matched the SHA-256 values recorded in R1984, R2297 and R2292 to the first 43,822, 11,554 and 31,952 bytes of C147 v224, C933 v172 and C933 v167 respectively.
I checked the selected proofs and review bindings at the cited interfaces.
I used the established line theorem at its stated scope and did not repeat the transitive proof audits.
I used the recorded source inspections, including Den09 Section 1 in arXiv:0905.0604v1 for the total measure and the conventions cited below for the two estimates.
In particular the root of $P$ has degree $d\ge2$ and is nonzero and nontorsion, so Corollary 2 of Vou96 gives $\mu=d h_{\rm abs}(\alpha)>2/(\log(3d))^3$ in the scale argument of v167.
I did not reopen the original literature or audit its proofs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Question and method](../../claims/Yin_C_G0933_v175.md#origin) | I checked how the norm test and the question about scalar size enter the argument. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0933_v175.md#statement) | I checked all four conditions, both levels, the width convention and the minimum over rational solutions. |
| [Finding](#finding) | [Field and lift](../../claims/Yin_C_G0933_v175.md#field) | I checked the involution, both relative norm tests, exclusion of circle roots and reduction and lifting. |
| [Finding](#finding) | [Interpolation](../../claims/Yin_C_G0933_v175.md#interpolation) | I checked divisibility, positivity, dimension, exact width, nonvanishing and rational normalization. |
| [Finding](#finding) | [Integral lattice](../../claims/Yin_C_G0933_v175.md#integers) | I checked uniqueness, the scalar values and attainment of the least clearing integer. |
| [Finding](#finding) | [Longer columns](../../claims/Yin_C_G0933_v175.md#longer) | I checked both maps in (5), their degrees, integrality, nontriviality and the passage from Laurent inputs. |
| [Finding](#finding) | [Example](../../claims/Yin_C_G0933_v175.md#example) | I checked the fixed polynomial, the varying residues and the uniform exponential lower bound in (6). |
| [Finding](#finding) | [Growth](../../claims/Yin_C_G0933_v175.md#cost) | I checked (7), the denominator bound, the unrestricted width estimate and their limitations. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the total natural logarithm and the root formula with multiplicities. |
| [Finding](#finding) | [Gaussian division](../../claims/Yin_C_G0147_v224.md#packing) | I checked coordinate rounding and the resulting prime factorization in the Gaussian integers. |
| [Finding](#finding) | [Circle quotient](../../claims/Yin_C_G0933_v172.md#statement) | I checked (3) at infinity with an integral numerator of span at most the degree. |
| [Finding](#finding) | [Boundary product](../../claims/Yin_C_G0933_v172.md#fibers) | I checked how the fiber derivatives and the determinant bound give the first entropy inequality. |
| [Finding](#finding) | [Image density](../../claims/Yin_C_G0933_v172.md#density) | I checked the lower bound from the Poisson image and convexity on the fibers. |
| [Finding](#finding) | [Root evaluations](../../claims/Yin_C_G0933_v172.md#evaluation) | I checked the sign and coefficient of the span term for the two evaluations. |
| [Finding](#finding) | [Integral numerator](../../claims/Yin_C_G0933_v172.md#integer) | I checked why the absolute resultant is at least one. |
| [Finding](#finding) | [Line theorem](../../claims/Yin_C_G0933_v167.md#statement) | I checked the hypotheses, the admissible length and the absence of a support bound in (2). |
| [Finding](#finding) | [Gram normalization](../../claims/Yin_C_G0933_v167.md#scales) | I checked the autocorrelation indices and the trace for the input polynomial. |
| [Finding](#finding) | [JT26 U001](../literature/JT26/Yin_U001.md#polynomial-conventions) | I compared the monic product convention used in v172. |
| [Finding](#finding) | [Smy08 U001](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I compared the total measure used in v167 with the degree times the absolute logarithmic height. |
| [Finding](#finding) | [Vou96 U001](../literature/Vou96/Yin_U001.md#height) | I checked the degree and nontorsion assumptions of Corollary 2 in the scale estimate of v167. |
| [Finding](#finding) | [Gaussian input decision](../../claims/Yin_C_G0147_v224.md#decision-full-grid-height-and-quotient-volume) | I checked the selection of the section on Gaussian division. |
| [Finding](#finding) | [Quotient input decision](../../claims/Yin_C_G0933_v172.md#decision-boundary-fibers) | I checked the selection of the quotient bound and its arithmetic use. |
| [Finding](#finding) | [Line input decision](../../claims/Yin_C_G0933_v167.md#decision-one-annihilator) | I checked the selection of the line estimate for integral Laurent polynomials. |
| [Finding](#finding) | [R1984](Yin_R_G1984_v1.md#finding) | I matched the reviewed text and the coverage of Gaussian division. |
| [Finding](#finding) | [R2297](Yin_R_G2297_v1.md#finding) | I matched the reviewed text and the coverage of the quotient bound at infinity. |
| [Finding](#finding) | [R2292](Yin_R_G2292_v1.md#finding) | I matched the reviewed text and the coverage of the line theorem at arbitrary span. |
| [Finding](#finding) | [Individual assignment](../../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) | I identified the cited continuation as the context of the work. |
| [Finding](#finding) | [Integral forcing](../../strategies/Yin_S_G0033.md#forcing) | I compared the motivating use of finite autocorrelations with the last identity. |
| [Finding](#finding) | [Joint contract](../../tasks/Yin_T_G0002_v1.md#contract) | I compared the restrictions on the polynomial with the unrestricted question. |
