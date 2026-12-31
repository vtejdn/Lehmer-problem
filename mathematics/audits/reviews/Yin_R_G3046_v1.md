---
author: Yin
---

# Independent review of the repeated factor restriction in C1010 v7

## Finding

At 2026-12-31T05:23 UTC I found the full restriction in [C1010 v7](../../claims/Yin_C_G1010_v7.md#statement), including (2), (3) and the stated family and denominator bounds, justified under (1) and the specified coefficient hypotheses.
This is an intermediate proof review for Sheng Yin.
The reviewed working file has SHA-256 `91ADCB04A7D9B98BBA62DC9D00E1F12867D368A74D37098DA5A548AC0436FC4C`.
The hash covers the entire file.
The finding covers the statement, all arguments and the limits of the application in that revision.

I worked as a delegated Codex reviewer in a fresh isolated context and took no part in developing the proof.
The assignment supplied the fixed target, research context, earlier adoption identifiers and questions to test.
I formed my initial findings from the candidate and the cited mathematical passages of C1010 v2 and C904 v334 with assessment histories withheld.
I then checked the relevant decisions of those two inputs and the local source evidence.
I relied on no earlier review verdict or proposer discussion.

### Uniform divisibility before specialization

Write $L=\log(2g)$.
Multiplication by the common positive integer denominator $D$ increases the integral of the positive logarithm by at most $\log D$ and preserves every divisibility assertion over $\mathbb C$.
A shift by a power of $z$ preserves the boundary modulus and all orders at the nonzero roots of the quadratics.
The degree bound applies to the chosen polynomial representative.
The zero polynomial permits $j=0$ and gives reduced denominator one.

Each signed elementary symmetric function is affine in each trace root, so ordinary total degree at most $b$ gives separate degree at most $b$.
Complex factorization makes the coefficient map surjective and substitution of $x^p$ for $z$ is injective for every positive integer $p$.
Thus the maximum in (4) exists for nonzero $B$.
If a monomial of the expansion in $m$ increments misses $j+1$ indices, setting those increments to zero preserves its coefficient.
Symmetry and (4) make this restriction zero, proving the support count.

For a group of size $m>j$, identifying the traces with $Y(t)$ gives a factor $(Y(t)-Y(x))^{m-j}$.
Over the rational function field in the group parameters, $t,t^{-1}$ are distinct simple preimages under $x\mapsto x^p$ of the respective distinct values $t^p,t^{-p}$.
Indeed the derivative $p x^{p-1}$ is nonzero at both preimages.
The two orders therefore transfer to $z$.
The quadratics for independent groups are coprime there and their product with the indicated powers is monic.
Division already has zero remainder over the Laurent coefficient ring by injectivity into its fraction field.
Specialization now preserves the whole product, including all added orders at colliding powered roots and double roots.
Every complex trace has a nonzero parameter since the defining quadratic has constant term one.

### Upper and lower logarithmic means in (5)

For circle parameters every conjugate choice of the root of unity gives real traces in $[-2,2]$.
For a nonzero specialized numerator the positive part of the boundary logarithm of the quotient has integral at most $H_0$.
The Poisson mean of the logarithm of a linear factor with inner root $\alpha$ replaces $\log|z-\alpha|$ by $\log|1-\bar\alpha z|$.
The squared modulus increases by $(1-|z|^2)(1-|\alpha|^2)$.
For outer roots reflection retains the constant $\log|\alpha|$ and gives equality, and for boundary roots the square summable Fourier coefficients give the integrable limiting logarithm.
This last equality applies to each denominator factor with its full multiplicity.
The Poisson density bound gives the claimed upper estimate on $|z|=\rho$, also valid directly when the specialized numerator is zero.

On that circle $|z/\rho-\rho\alpha|=|z-\alpha|$ for $|\alpha|=1$.
All new zeros have radius $\rho^2$, and the factor $(z/\rho)^\Delta$ makes the degree of the divisor at least that of $G$.
After inversion the quotient extends holomorphically across zero and is continuous on the closed disk.
The maximum modulus bound thus costs exactly the displayed factor $\rho^{-2K-\Delta}$ at $t^p$.
This evaluates a polynomial after removing known factors and requires no finite value of $B/E$ at its pole.

The $k_*$ matching factors yield $k_*\log(1-\rho^2)$.
The inverse partner gives the mean of $\log|1-\rho^2t^{-2p}|$, which is zero.
The factors from the other groups also have zero mean by integrating a nonconstant circle power in an independent variable.
The additional unscaled factors in $U$ have the same zero mean with integrable boundary zeros.

For each embedding of $\mathbb Q(\omega)$ the formal divisibilities persist and $U/N$ stays nonzero as a Laurent polynomial.
Express its coefficients as integer polynomials in $\omega$ and take the product over embeddings with all formal variables fixed.
The product is symmetric in the conjugates and has integral Laurent coefficients since the monic minimal polynomial is integral.
Indeed it divides $z^p-1$ over $\mathbb Q$, and clearing contents of both monic factors gives a primitive product whose leading coefficient must be a unit.
This uses no primality assumption on $p$.

For a nonzero Laurent polynomial, remove a monomial and integrate in one variable with leading coefficient $a$ in the others.
Off the null set where $a$ vanishes, Jensen gives a lower bound $\log|a|$ for that mean.
Induction makes $\log|a|$ integrable and the positive part of the original logarithm is bounded on the torus.
Integrating the negative part by Tonelli therefore gives a finite integral and justifies successive means.
For the integral product the induction ends with a nonzero integer, giving a nonnegative mean.
Dividing by the number of embeddings gives the lower bound $\log N$ for the average mean of $U$.
The upper bound is uniform over the same embeddings, proving (5).

### The fibre and the first nonzero coefficient

Assume $j\ge1$.
Successive interpolation on one grid of $b+1$ values works over the fraction field in the retained variables.
A surviving assignment remains nonzero upon making the grid values independent, and each substitution $Y(w_i)$ is injective in its own variable.
For the first use of (5) this gives $K\le(b+2)j$ and $N=1$.
The proposed radius gives $2K\log(1/\rho)\le 2(b+2)j/(8(b+2)-1)\le j/2$, while the matching term is at least $j\log(4(b+2))$.
Hence $j=O_A(L^3)$.

The $p$ Laurent polynomials $Y(\omega^a x)$ are distinct by their coefficients of $x$.
Replacing $x$ by $\omega^a x$ preserves $x^p$, so no branch can contain more than $j$ entries in a surviving assignment.
Thus $s\le pj=O_A(L^4)$ and $n_0\ge g/2$ for large $g$.
Maximality forces all $p$ roots in every free coordinate.
Their monic product is $T_p(y_i)-Y(x^p)$ by the recurrence.
Successive monic division gives (7) over $\mathbb Z[\omega][x^{\pm1}]$ with symmetric quotient of separate degree at most $b-p$.
In particular $p>b$ rules out $j\ge1$ for large $g$.

The extreme exponents of each removed factor are $\pm p$ with nonzero coefficients.
Subtracting $2pn_0$ from $p(2g+\Delta)+2bs$ gives the bound $2(p+b)s+p\Delta=O_A(L^5)$ for the span of $R$.
If $m$ copies of $Y(x)$ killed $R$, every term would miss at most $m-1$ increments.
In a surviving grid assignment a group of size $h\ge\lceil n_0/(b+1)\rceil$ with value $w$ would give a common factor of span $2(h-m+1)\ge n_0/(b+1)$.
This contradicts (8) since identifying variables independently of $x$ cannot increase span and $g/L$ dominates $L^5$.
The second grid choice therefore preserves the nonzero specialization in (9).

In the difference expansion at $x=t$ each difference contributes at least one order, since $t$ is invertible.
Fewer than $m$ differences in branch zero leave more than $j$ unchanged entries there and annihilate the term identically.
Precisely $m$ differences in that branch and none elsewhere can contribute at order $m$.
Symmetry gives $\binom{j+m}{j}$ identical terms.
For each one (7) annihilates every evaluation containing $Y(x)$ in a differing slot.
Evaluation at $Y(t)$ gives $Y(t^p)-Y(x^p)=-x^{-p}Q_*(x^p)$ in each slot.
Dividing by $Q_*(x^p)^m$ before putting $x=t$ cancels the entire local factor, so no derivative denominator enters (9).
The remaining factors are nonzero by the grid choice and independence.
The simultaneous substitutions $t\mapsto t^{-1}$ and $\omega\mapsto\omega^{-1}$ fix the original traces and transfer the order to the other root.
Coprimality with the independent groups gives the remaining simultaneous divisors.
Formula (9) now supplies the required integer multiple over the Laurent ring for every conjugate.

### Constants, coefficient hypotheses and applications

With $k_*=s$ one has $K\le(p+b+1)j$.
Since $m\gg_A g/L$ and $j=O_A(L^3)$, the product formula for the binomial coefficient gives $\log N\ge j\log(m/j)\ge jL/2$ for sufficiently large $g$.
Taking $\log(1/\rho)=1/(8(2A+1))$ absorbs at most $jL/4$ from $2K\log(1/\rho)$.
The remaining cost is $O_A(H_0+\Delta)$, proving the asserted bound on $j$, with bounded $g$ covered by $j\le g$.

If each coefficient function takes integer values on the full lattice $\mathbb Z^g$, all its iterated forward differences at zero are integers.
In the product binomial basis only orders $|\beta|\le b$ occur by triangularity in ordinary total degree.
The multinomial coefficient gives $\prod_i\beta_i!\mid |\beta|!\mid b!$, so one common $D=b!$ works for every coefficient regardless of their number.
Its logarithm is at most $b\log b=O_A(L(1+\log L))$, within the allowed enlarged constant.
Values only at the tested vector would supply no such difference argument.

The lift is injective at fixed trace degree by the highest Laurent exponent.
Thus $P_c=P_0^v$ multiplies each trace multiplicity $a$ by $v$.
After cancellation the denominator divides the product with exponents $\min(va,j)\le a\min(v,j)$, even when these contributions combine at one root.
All divisors here are monic, so the nonnegative root contributions give (3) with the full factor $p$ and no division by degree.
At common $p$ the largest allowed integer $j$ gives a single multiple of every reduced denominator, independently of family size.
For integral polynomial coefficients the cost divided by $L$ is $O_A(m(P_0))$ uniformly in the allowed powers.
For integer-valued coefficients the extra $1+\log\log(3g)$ leaves a rate condition for this inference.
The argument assumes the bound throughout $K_g$ and gives no existence assertion about shrinking measures or verdict on the Task.

### Source scope

I found the source evidence adequate for these uses.
I checked the local records and their hypotheses at the passages bound below, without a new audit of the original source proofs.
The decisions [optimal rate](../../claims/Yin_C_G1010_v2.md#decision-optimal-rate) and [split majorants](../../claims/Yin_C_G0904_v334.md#decision-split-majorants) include the cited passages.
The needed calculations are the binomial expansion and the reflected linear factor identity.
Neither the separation theorem nor the full decomposition theorem is needed.

I used Sha23 for complex factorization and the holomorphic maximum principle after inversion.
I used the real logarithmic modulus and boundary treatment verified in Hay59, including the recorded correction to the electronic display.
Den09 supplies the normalized Haar integral and its audit derives the root formula from Hay59.
Mil22 applies over the integral Laurent coefficient ring and Hun74 applies over the integers.
Smy08 supplies total natural logarithmic measure including the leading coefficient.
Powering keeps every root with its multiplicity, so the separate objection concerning a minimal polynomial in Smy08 has no bearing on (3).

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Origin](../../claims/Yin_C_G1010_v7.md#origin) | I checked which perturbation question the restriction addresses. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G1010_v7.md#statement) | I checked all parameters, the uniform quantifier over complex traces, denominator choices and applications (2) and (3). |
| [Finding](#finding) | [Loss of copies](../../claims/Yin_C_G1010_v7.md#loss) | I checked scaling, separate degree, maximality in (4), transfer of orders and simultaneous monic division. |
| [Finding](#finding) | [Boundary estimate](../../claims/Yin_C_G1010_v7.md#circle) | I checked both bounds in (5), including poles, conjugates and the integrability of Laurent logarithms. |
| [Finding](#finding) | [First estimate](../../claims/Yin_C_G1010_v7.md#initial) | I checked the interpolation grid, radius choice and uniform bound (6). |
| [Finding](#finding) | [Powered preimages](../../claims/Yin_C_G1010_v7.md#fibre) | I checked all branches, maximality, integral division in (7) and the span in (8). |
| [Finding](#finding) | [Repeated arguments](../../claims/Yin_C_G1010_v7.md#many) | I checked the support count and the two uses of interpolation that ensure nonvanishing. |
| [Finding](#finding) | [Leading coefficient](../../claims/Yin_C_G1010_v7.md#coefficient) | I checked the sign, multiplicity, integrality and nonvanishing in (9) and the order at the inverse root. |
| [Finding](#finding) | [Final bound](../../claims/Yin_C_G1010_v7.md#bound) | I checked absorption uniformly in the parameters, bounded degrees, (3) and the common denominator. |
| [Finding](#finding) | [Limits](../../claims/Yin_C_G1010_v7.md#limits) | I checked the scope of the real uniform bound, the degree hypotheses and the rate qualification. |
| [Finding](#finding) | [C1010 v2 conventions](../../claims/Yin_C_G1010_v2.md#statement) | I checked the trace lift, the real set, ordinary degree and the list of powered roots with repetitions. |
| [Finding](#finding) | [C1010 v2 differences](../../claims/Yin_C_G1010_v2.md#binomial) | I checked the binomial basis and factorial clearing in (9) for each coefficient on the full lattice. |
| [Finding](#finding) | [C904 v334 reflection](../../claims/Yin_C_G0904_v334.md#smoothing) | I checked the linear factor Fourier representation, its constant term and its boundary limit. |
| [Finding](#finding) | [Sha23](../literature/Sha23/readme.md#polynomials) | I checked Theorem 6.33 and Corollary 6.34 on page 54 and Corollary 7.52 on page 88 of the May 2023 notes. |
| [Finding](#finding) | [Hay59](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked Part I, Section 1.2, pages 1–4 of the TIFR electronic edition for the Poisson formula, boundary zeros and (1.2). |
| [Finding](#finding) | [Mil22](../literature/Mil22/readme.md#symmetric) | I checked Theorem 5.36 on page 100 of the 2022 book for symmetry over a commutative ring with identity. |
| [Finding](#finding) | [Hun74](../literature/Hun74/readme.md#primitive-products) | I checked Lemma III.6.11 on pages 162–163 for content multiplicativity in the monic factorization of the polynomial of roots of unity. |
| [Finding](#finding) | [Den09 root formula](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the deduction from centered Jensen after removing monomials, including boundary roots. |
| [Finding](#finding) | [Den09 torus measure](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the probability integral and the singularity convention from Section 1 of the 2009 preprint v1. |
| [Finding](#finding) | [Smy08](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I checked the total logarithmic root formula in Sections 1–4 of the 2008 preprint v2 for the monic divisors in (3). |
