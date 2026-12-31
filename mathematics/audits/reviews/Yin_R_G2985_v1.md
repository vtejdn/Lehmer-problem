---
author: Yin
---

# Moving initial coefficients and integer bases of differential relations

## Finding

I found no unresolved mathematical gap in (1)–(3) or in the basis assertion of [C1004 v10](../../claims/Yin_C_G1004_v10.md#statement).
I conducted this isolated independent review for Sheng Yin at 2026-12-30T23:34 UTC as a fresh Codex reviewer with no role in developing the proof.
I checked the entire working candidate with SHA-256 `0A2929D860D2F536CF76F418A4D485439B289BDDFDD16102EF98AA517B84F331`.
The assignment identified the prior adoptions of the inputs.
I formed my initial findings from the candidate and the cited mathematical arguments with assessment sections excluded, then checked the relevant decisions, source evidence and findings.
I used no development dialogue or author defense.
This review covers the intermediate claim only.

### Logarithmic estimate and moving order

Each $P_i=\theta^iP$ retains degree $N$ since its leading coefficient is $N^i$ times that of $P$.
In the logarithmic derivative, a root of multiplicity $k$ supplies $k$ copies of the same summand, including at zero.
For either nonempty group in C904 v337 the normalized average $H$ has $H(0)=1$ and real part at least $1/2$ in the disk.
The principal square root has real part of mean one on inner circles, so $|H|^{1/2}\le\sqrt2\Re\sqrt H$ and Fatou give the boundary bound $\sqrt2$.
Conjugating the circle variable preserves the mean.
The group weights are at most one, so subadditivity of the square root with the exterior constant gives at most $1+2\sqrt2<4$.
This argument uses no simplicity of the roots of $P_i$.
It gives $I(P_{i+1}/P_i)\le\log N+8$, hence (4) by telescoping almost everywhere and using $|B_i(z)|\le N^C$ on the circle.

For $D=c\prod_x(z-x)$ the integral and the point value in (5) both contain $\log|c|$.
The reflected Fourier series gives the integral of each factor's logarithm as $\log^+|x|+\log|1-\bar a w|$ with $a=x/\max(1,|x|)^2$.
For $|x|\ge1$ this equals $\log|w-x|$, including the boundary case by the square-summable Fourier limit against the bounded Poisson density.
Interior factors give precisely the positive corrections in (5), counted with multiplicity.
The product formula at zero gives $\sum_{|x|<1}\log(1/|x|)=m(P)-\log|P(0)|=m(P)$ for $P$.
Thus $\delta=e^{-1/4}-1/2>0$ separates its interior zeros from the half disk.
The correction for each such zero is at most $(1-|x|^2)/(2\delta^2)\le\log(1/|x|)/\delta^2$ by $\log(1+t)\le t$.

Writing $Z=z^{-q}Y$ gives $Z(0)\ne0$ and preserves the boundary modulus for every $q$.
In the upper bound for $\log|Z(w)/P(w)|$ the correction for $Z$ enters with a minus sign, and the one for $P$ costs at most $m(P)/\delta^2$.
The density is at most three, and zeros of $Z$ give the inequality directly.
Since $N\ge2$, (4) absorbs all constant terms into $A\log N$ with $A$ depending only on $r,h,C$.
Cauchy's estimate at radius $1/2$ gives $2^jN^A$ simultaneously for all $j$, and $|P(0)|=1$ gives $|[z^q]Y|=|[z^0](Z/P)|$.

### Fixed measure bound and centered derivatives

After normalizing $P(0)$ to one, reversal gives a monic integer polynomial whose roots $\beta$ have total exterior logarithmic mass $m(P)$.
Gauss's content lemma gives monic integral factors after factoring over the rationals, since their primitive product has leading coefficient of modulus one.
Multiplicity is constant on each irreducible factor, which is separable in characteristic zero.
Each nonempty layer therefore has a nonzero integral discriminant, equal to one for a singleton.

For $u=w_\beta\overline{w_\gamma}$ the difference $|1-\rho u|^2-\rho|1-u|^2$ equals $(1-\rho)(1-\rho|u|^2)\ge0$.
The second distance comparison in C1004 v5 follows by inversion on the exterior, with equality across the circle and a nonnegative product of radial deficits on the same side.
In a layer of size $n$, the ordered off-diagonal distances multiply to the absolute discriminant before normalization.
The logarithmic loss is at most $n(n-1)|\log\rho|/2+2(n-1)m(P)$ off the diagonal and $n\log N$ on it.
The logarithmic series converges absolutely at $\rho=1-1/N$, and Cauchy–Schwarz across at most $l$ layers yields the stated $l^2$ bound even with repeated roots.
Here $N^2|\log\rho|\le 2N$, $\rho^{-j}\le 2^J$ for $j\le J$, and restoring the exterior powers costs at most $2j m(P)e^{j m(P)}$ by summing the individual logarithmic depths.
This proves the required fixed-index bound at $m(P)\le1/4$ independently of the shrinking-measure and growing-length hypotheses of v5.

The eigenvalue of $\theta-q$ at $z^{q+k}$ is $k$, so the shifted numerator stays integral for every iteration.
Division by a series with constant term $\pm1$ preserves integrality.
The identity $\theta(z^{-q}Y)=z^{-q}(\theta-q)Y$ gives $\theta(PF_i)=PF_{i+1}$, hence $F_{i+1}=\theta F_i+TF_i$.
The sum of absolute coefficients through $J$ is submultiplicative and starts at most $(2^{J+1}-1)N^A$ for $F_0$.
Each step costs at most $J+O_{J,l}(\sqrt{N\log N})$, including $J=0$ since $T(0)=0$.
This gives (2) with the same $A$ for every fixed $J,i$ and every moving $q$.

### Constant relations

At a least occupied index, every nonzero multiplier is the first nonzero coefficient of its row output.
If current row entries are bounded by $N^D$, each transformed operator coefficient has norm at most $pN^{C+D}$ and retains the degree and order bounds.
Absorbing $p$ into the exponent for $N\ge2$ permits another application of (1).
Each updated entry is a difference of two products, so at most $p$ stages from the identity give a power bound depending only on $p,r,h,C$.

With $s$ other rows updated, the elimination multiplies the determinant by $b^s\ne0$, up to row permutations.
The final rows thus form a basis over $\mathbb C$ with integral entries.
In this basis a relation has zero coordinates along every retained row because their images start at strictly increasing indices.
The remaining rows span the entire kernel and are independent, including the cases of zero kernel and all outputs zero.
For the $(h+1)(r+1)$ monomial operators the norm bound holds with $C=0$, and a nonzero coefficient array defines a nonzero operator since evaluation on $z^k$ separates the shifts and the powers of $k$.
Thus a complex equation supplies a nonzero kernel and an integer basis member gives (3).
The conclusion presupposes existence of an equation for (3) and gives no uniform exponent as the order or coefficient degrees grow.

### Input evidence

I checked the relevant arguments directly and compared their selected findings at the indicated interfaces.
I accept the recorded Den09 v1 convention, Hay59 Part I, Section 1.2 and Hun74 Lemma III.6.11 at the scopes below.
The centered Hay59 formula and proof passage support the boundary convention despite the defective electronic theorem display.
The reflected factor calculation verifies the off-center identity here.
I used the local source inspections without reauditing the original publications.
I make no Task completion assessment.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1004 v10 statement](../../claims/Yin_C_G1004_v10.md#statement) | I checked the quantifiers, integrality, estimates (1)–(3) and the full constant relation space. |
| [Finding](#finding) | [Logarithmic bound](../../claims/Yin_C_G1004_v10.md#height) | I checked (4), the factor contributions and signs in (5), separation of the half disk and uniform extraction at moving order. |
| [Finding](#finding) | [Centered derivatives](../../claims/Yin_C_G1004_v10.md#centered) | I checked the fixed measure estimate, integral recurrence and independence of the exponent from the window and iteration count. |
| [Finding](#finding) | [Elimination](../../claims/Yin_C_G1004_v10.md#elimination) | I checked the pivot heights, invertibility, kernel basis and specialization to polynomial equations. |
| [Finding](#finding) | [C904 v337](../../claims/Yin_C_G0904_v337.md#derivative) | I verified the half moment argument for repeated and zero roots of the iterated derivatives. |
| [Finding](#finding) | [C904 v334](../../claims/Yin_C_G0904_v334.md#smoothing) | I checked the reflected factors, constant Fourier term and boundary limit under Poisson integration. |
| [Finding](#finding) | [C1004 v5 hypotheses](../../claims/Yin_C_G1004_v5.md#statement) | I distinguished the sequence hypotheses from the finite layer estimate used here. |
| [Finding](#finding) | [C1004 v5 moments](../../claims/Yin_C_G1004_v5.md#moments) | I checked the discriminant estimate and (6) at fixed indices under the stated absolute measure bound. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the total natural logarithm, leading coefficient, multiplicities and probability normalization. |
| [Finding](#finding) | [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the centered integral, interior sign and treatment of boundary zeros. |
| [Finding](#finding) | [Hun74](../literature/Hun74/readme.md#primitive-products) | I checked the content lemma used for monic integral layers in v5. |
| [Finding](#finding) | [R2945](Yin_R_G2945_v1.md#finding) | I compared the principal square root and boundary half moment check. |
| [Finding](#finding) | [R2941](Yin_R_G2941_v1.md#finding) | I compared the reflected logarithm and square summability check. |
| [Finding](#finding) | [R2972](Yin_R_G2972_v1.md#finding) | I compared the layer discriminants and exterior power error in (6). |
