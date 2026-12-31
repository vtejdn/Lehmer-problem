---
author: Yin
---

# Independent review of the multiplicity bound for polynomial perturbations

## Finding

I found no mathematical gap in the full proof of (2), (3) and their stated uniform consequences in [C1010 v7](../../claims/Yin_C_G1010_v7.md#statement).
For each admissible test the same integer \(j\) works for every complex coefficient vector, including collisions and ramified points.
The restriction uses the bound over all of \(K_g\) and the stated degree and denominator bounds.
This finding gives no verdict on the Task or on the existence of inputs with shrinking positive measure.

I performed this review at 2026-12-31T05:24 UTC as a separate Codex agent for Sheng Yin in a fresh context, with no role in developing the proof.
The reviewed working file was `mathematics/claims/Yin_C_G1010_v7.md` with whole-file SHA-256 `91ADCB04A7D9B98BBA62DC9D00E1F12867D368A74D37098DA5A548AC0436FC4C`.
The assignment supplied project status and specific questions to test, with no earlier finding on this proof.
I formed my initial findings from the candidate and the cited mathematical sections of C1010 v2 and C904 v334 with assessment history excluded.
I then checked the relevant fixed input decisions and the cited local source evidence.
I relied on no earlier review verdict, development discussion or author defense.
I accepted the source statements at the interfaces below using the recorded inspections, without independently auditing the original publications.

### Uniform divisibility

The trace lift factors into reciprocal pairs, and the recurrence gives the two powered roots with full multiplicities even when they coincide.
A common shift by a power of \(z\) preserving polynomial form leaves the boundary modulus and every required divisibility unchanged since every quadratic has constant term one.
Clearing the integer denominator costs at most \(\log D\) in the positive logarithm.
The zero polynomial permits \(j=0\).
For a nonzero polynomial, complex factorization makes the map from the trace roots to the coefficients surjective, and each elementary symmetric coefficient is affine in each root separately.
Thus even nonlinear coefficient dependence gives a nonzero symmetric polynomial of separate degree at most \(b\).

At \(z=x^p\), fixing any \(j+1\) arguments at \(Y(x)\) annihilates the polynomial with the others free.
In the increment expansion a monomial missing those arguments would survive that restriction with its own coefficient.
Consequently identifying \(m>j\) arguments at \(Y(t)\) gives the factor \((Y(t)-Y(x))^{m-j}\).
Its base equals \(-(x-t)(x-t^{-1})/x\), and the derivatives of \(x^p\) at both generic points are nonzero.
The corresponding two orders in \(z\) therefore hold for each independent group.
The quadratics for independent parameters are coprime over their rational function field.
Monic division gives zero remainder already over the Laurent ring, so specialization preserves the product with all exponents added at collisions, including double roots and traces \(\pm2\).

### The circle estimate

For each conjugate of \(\omega\), unit parameters give real traces in \([-2,2]\), so the same \(H_0\) applies.
For an interior numerator root, the squared modulus of the reflected factor exceeds that of the original factor by \((1-|z|^2)(1-|\alpha|^2)\).
For exterior roots the logarithm is harmonic through the closed disk.
For boundary roots the integrable logarithm has the indicated Poisson extension by the square-summable Fourier coefficients in C904 v334.
This gives equality for every denominator factor, even at repeated boundary roots.
I used the proof and boundary treatment recorded for Hay59, including the warning about the electronic theorem display.
The Poisson density against probability arclength is bounded by \((1+\rho)/(1-\rho)\), so replacing the boundary logarithm by its positive part gives the stated upper bound.
An identically zero specialized numerator satisfies the modulus estimate directly.

On \(|z|=\rho\) each replacement factor \(z/\rho-\rho\alpha\) has modulus \(|z-\alpha|\) and its zero lies at radius \(\rho^2\).
The removed quadratics have total degree \(2(g-K)\), leaving degree at most \(2K+\Delta\).
After division by the replacement factors and \((z/\rho)^\Delta\), inversion thus gives a holomorphic function through the center, continuous on the closed disk.
The maximum principle gives exactly the scaling \(\rho^{-2K-\Delta}\) at \(t^p\).
The \(k_*\) matching factors contribute \((1-\rho^2)^{k_*}\).
The inverse root contributes a factor of modulus \(|1-\rho^2 t^{-2p}|\), whose logarithm has mean zero.
The other factors involve nonconstant circle characters \(w_i^{\pm p}t^{-p}\) with uniform distribution.
Their logarithmic means vanish both at radius \(\rho^2\) and at radius one for the factors restoring \(U\).

The product of the conjugates of \(U/N\) is nonzero since each coefficient embedding is injective.
The monic minimal polynomial of \(\omega\) has integer coefficients by the primitive product rule applied to the factorization of \(z^p-1\).
Writing each coefficient of \(U/N\) as an integral polynomial in \(\omega\) makes the product symmetric in the conjugates, hence integral by Mil22.
After monomial shifts, one-variable Jensen bounds each slice mean below by the log modulus of its leading coefficient.
Induction gives integrability of that logarithm and excludes exceptional zero leading coefficients almost everywhere.
The bounded positive part then controls the integrated negative part by this lower bound, and the final nonzero integer coefficient gives a nonnegative mean.
Dividing by the number of conjugates and restoring \(N\) yields the lower bound \(\log N\), with no loss depending on the field degree.
These two bounds give (5).

### Saturation and preservation of the quotient

For \(j>0\), interpolation on a common grid of size \(b+1\) preserves a nonzero evaluation in (4), since each variable has degree at most \(b\).
Making the grid symbols independent and then replacing them by \(Y(w_i)\) preserves nonvanishing.
This gives \(K\le(b+2)j\) with \(N=1\).
At the initial radius, \(\log(1/\rho)\le 1/(8(b+2)-1)\), so the \(2K\) term costs at most \(j/2\) against a gain of at least \(j\log(4(b+2))\).
Thus \(j=O_A(\log^3(2g))\).

The \(p\) Laurent polynomials \(Y(\omega^a x)\) are distinct by their coefficients of \(x\) and exhaust the roots of the monic fibre polynomial.
Replacing \(x\) by \(\omega^a x\) preserves \(x^p\), so any branch with more than \(j\) entries would already annihilate the evaluation.
This forces \(s_0=j\) and \(s\le pj\), including \(p=1\).
At termination symmetry makes the evaluation vanish upon insertion of any branch in any remaining coordinate.
Monic division in each free variable gives (7) over \(\mathbb Z[\omega][x,x^{-1}]\) with symmetric nonzero quotient of separate degree at most \(b-p\) when free variables remain.
In particular \(n_0\ge g/2\) and \(p\le b\) for sufficiently large \(g\) in this case.

The extreme exponents of the removed product are \(\pm pn_0\).
Subtracting its span from \(p(2g+\Delta)+2bs\) gives (8) since extreme coefficients multiply in a domain.
If fixing \(m\) entries of \(R\) at \(Y(x)\) killed it, each increment monomial would miss at most \(m-1\) variables.
In a nonzero grid image some group has size \(r\ge\lceil n_0/(b+1)\rceil\), so \((w-Y(x))^{r-m+1}\) divides that image.
Its span \(2(r-m+1)\ge n_0/(b+1)\) exceeds the bound in (8) uniformly for large \(g\), contradicting the fact that identification with independent grid symbols cannot increase span.
The second interpolation therefore leaves the required value of \(R\) nonzero.

### Both orders and the leading coefficient

Among the \(j+m\) branch-zero entries, fewer than \(m\) differences leave at least \(j+1\) unchanged evaluations and give zero identically.
Each difference supplies a factor \(x-t\) by monomial expansion, so an extra difference in any branch gives order at least \(m+1\).
At order \(m\) the unchanged list in the fibre is exactly \(\mathbf u(x)\) in every choice, with the other groups \(\mathbf v\) fixed.
By (7) every occurrence of evaluation at \(Y(x)\) in the \(m\) differences gives zero.
The surviving evaluations at \(Y(t)\) all have positive sign in the difference expansion and contribute the same factor \((-x^{-p}Q_*(x^p))^m\).
Symmetry thus gives exactly \(\binom{j+m}{j}\) copies.

The function \(Q_*(x^p)\) has a simple zero at \(x=t\) over the parameter field.
Division by its \(m\)-th power kills every higher-order contribution upon evaluation there.
The surviving quotient in (9) is nonzero by the second interpolation and independence of the \(w_i\), and division by the binomial leaves integral Laurent coefficients in \(\mathbb Z[\omega]\).
The automorphism inverting both \(t\) and \(\omega\) fixes each original argument \(Y(\omega^a t)\), the other variables and the integral polynomial.
It transports the nonzero quotient to a nonzero quotient at \(t^{-p}\).
Thus both generic orders are exactly \(m\), with no cancellation at either point.
The independent other groups allow simultaneous monic division before circle specialization.
Only the generic nonvanishing is needed for the logarithmic mean.

### Uniform constants and reduced denominators

Write \(L=\log(2g)\).
Now \(k_*=s\), \(K\le(p+b+1)j\), and \(m\gg_A g/L\) gives \(m/j\gg_A g/L^4\).
For sufficiently large \(g\), the product formula for the binomial gives \(N\ge(m/j)^j\ge \exp(jL/2)\).
Taking \(\rho=\exp(-1/(8(2A+1)))\) bounds the \(2K\) term by \(jL/4\) and keeps the Poisson factor bounded in terms of \(A\).
Equation (5) gives \(j\ll_A 1+\log D/L\), with \(j\le g\) covering the bounded range.
For integer-valued coefficients, the mixed differences at zero are integers and the product of factorials of multi-index orders divides \(b!\).
Thus \(D=b!\) works for every coefficient at once, and \(\log(b!)\le b\log b\) gives the stated \(O_A(1+\log\log(3g))\) bound.

The monic trace lift is injective at fixed degree, so raising \(P_0\) to \(v\) multiplies its trace multiplicities by \(v\).
Removing the common divisor guaranteed by (2) leaves at most \(\min(va,j)\le a\min(v,j)\) quadratic copies per trace of original multiplicity \(a\).
These bounds add at coincident roots, so the reduced denominator divides \((P_0^{[p]})^{\min(v,j)}\).
All polynomials in this comparison are monic, and the root formula counts each powered root with multiplicity and multiplies the total measure by \(p\).
This proves (3).
At fixed \(p\) the largest allowed loss gives one such multiple for every denominator, regardless of family size.
For integral coefficients the resulting cost is \(O_A(L)m(P_0)=o(L)\) when \(m(P_0)\to0\).
The integer-valued estimate alone carries the additional logarithmic factor and gives no such conclusion without rate information.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1010 v7 context](../../claims/Yin_C_G1010_v7.md#origin) | The perturbation question identifies the scope of the restriction. |
| [Finding](#finding) | [C1010 v7 statement](../../claims/Yin_C_G1010_v7.md#statement) | I checked the hypotheses, uniform loss, divisibility, denominator costs and family quantifiers. |
| [Finding](#finding) | [C1010 v7 loss](../../claims/Yin_C_G1010_v7.md#loss) | I checked the maximal surviving evaluation and specialization of the full product in (2). |
| [Finding](#finding) | [C1010 v7 circle](../../claims/Yin_C_G1010_v7.md#circle) | I checked Poisson domination, exterior continuation, logarithmic means and the integral norm in (5). |
| [Finding](#finding) | [C1010 v7 initial estimate](../../claims/Yin_C_G1010_v7.md#initial) | I checked the interpolation, residual degree and radius in (6). |
| [Finding](#finding) | [C1010 v7 fibre](../../claims/Yin_C_G1010_v7.md#fibre) | I checked saturation across all branches, the coefficient ring in (7) and the span in (8). |
| [Finding](#finding) | [C1010 v7 repeated arguments](../../claims/Yin_C_G1010_v7.md#many) | I checked both grid specializations and the span contradiction for the chosen integer \(m\). |
| [Finding](#finding) | [C1010 v7 coefficient](../../claims/Yin_C_G1010_v7.md#coefficient) | I checked the full binomial multiplier in (9), nonvanishing at both inverse roots and simultaneous division. |
| [Finding](#finding) | [C1010 v7 final bound](../../claims/Yin_C_G1010_v7.md#bound) | I checked uniform absorption, small degrees, (3) and the common denominator for fixed \(p\). |
| [Finding](#finding) | [C1010 v7 limits](../../claims/Yin_C_G1010_v7.md#limits) | I checked the scope of the hypotheses and the rate qualification for integer-valued coefficients. |
| [Finding](#finding) | [C1010 v2 trace convention](../../claims/Yin_C_G1010_v2.md#statement) | I used the monic lift, the real set \(K_g\) and powering with all multiplicities retained. |
| [Finding](#finding) | [C1010 v2 binomial basis](../../claims/Yin_C_G1010_v2.md#binomial) | I checked the finite differences through (9) for the common factorial denominator. |
| [Finding](#finding) | [C904 v334 reflection](../../claims/Yin_C_G0904_v334.md#smoothing) | I checked the single-factor Fourier representation and its boundary limit for Poisson extension. |
| [Finding](#finding) | [Sha23](../literature/Sha23/readme.md#polynomials) | Theorem 6.33 and Corollary 6.34 give complex factorization, and Corollary 7.52 applies after inversion. |
| [Finding](#finding) | [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) | Part I, Section 1.2 supplies the real Poisson formula and integrable boundary terms through its proof and (1.2). |
| [Finding](#finding) | [Mil22](../literature/Mil22/readme.md#symmetric) | Theorem 5.36 applies over the integral Laurent coefficient ring to the product over conjugates. |
| [Finding](#finding) | [Hun74](../literature/Hun74/readme.md#primitive-products) | Lemma III.6.11 gives primitivity after clearing denominators in the monic factorization of \(z^p-1\). |
| [Finding](#finding) | [Den09 U001 root formula](../literature/Den09/Yin_U001.md#root-formula-scope) | I used the audit's deduction from centered Jensen for each nonzero polynomial slice after monomial removal. |
| [Finding](#finding) | [Den09 U001 normalization](../literature/Den09/Yin_U001.md#mahler-measure) | Section 1 of the preprint fixes natural logarithms and normalized Haar measure on the torus. |
| [Finding](#finding) | [Smy08 U001](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Sections 1–4 give the total root formula including the leading coefficient for the monic comparison in (3). |
