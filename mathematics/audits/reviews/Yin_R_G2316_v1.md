---
author: Yin
---

# Independent review of integral pullbacks and prediction at twice the degree

## Finding

At 2026-12-27T13:24 UTC I found no mathematical gap in the full statement and argument of [C345 v992](../../claims/Yin_C_G0345_v992.md#statement), including (1) through (18), for the entire specified family.
The SHA-256 of the complete working file reviewed was `BCA820CC22707E735585EC2F0C0FB02A94380DCF821AAB9705A177188E69027F`.
The hash identifies this revision only.
My finding covers the mathematics preceding the assessment history.

I conducted this isolated review as a fresh agent for Sheng Yin with no role in the proposal or proof development.
I first read the fixed proof and the cited mathematical passages with assessment histories withheld and formed my findings before consulting prior decisions, review findings or source inspections.
I then checked the relevant input decisions, review coverage and local evidence for the cited editions.
I received no proposer discussion or defense.
I accept the classical inputs at the scopes recorded below from the local inspection evidence.
I did not independently review the original source proofs or rely on earlier findings for any new step in v992.
This is an intermediate proof review and supplies no Task verdict.

### The integer family and every positive power

The roots of the factors of $U$ have orders that are powers of two, while each nonzero root of $V$ has order divisible by three or five.
The initial factor $z$ in $V$ gives a simple zero and leaves $V/z$ reciprocal of degree $D-2$.
Thus $z^D U(1/z)=U(z)$ and $z^D V(1/z)=V(z)$, so every factor $U-yV$ has leading and constant coefficients one.
Before the substitution $x=z^N$, the term indexed by $k$ has $z$-degree at most $ra-k<N$ and vanishes at $z=0$ for $k>0$.
This proves (2) at both endpoints and all intervening indices.

Both Eisenstein applications are monic.
Modulo two the full product is $(1+z)^d$, since $N$ and the exponents in the individual binomial factors of $A$ are powers of two.
At $z=1$, every term involving $U$ vanishes modulo four and the remaining term is $S(0)(3^t5^M)^r\equiv2$.
Thus $P(z+1)$ is Eisenstein at two for every allowed source, proving irreducibility of $P$.
The source itself is Eisenstein at two and has distinct nonzero roots in characteristic zero.
In the real example the recurrence gives the required parity and reduction, and the cosine identity follows from the same recurrence and initial values.
The $r$ disjoint monotonicity intervals give $r$ distinct roots of modulus at most $2\sqrt2$, hence $m(S)\le r\log(2\sqrt2)$.

All conjugates reduce to one at a common prime over two.
The geometric sum for any nontrivial odd part of a torsion quotient would reduce to one and vanish.
An opposite pair would make $P$ even by irreducibility and even degree.
The first odd $k$ with $b_k\ne0$ contributes exactly $b_k$ at that index because $U$ is even with constant term one and $V$ is odd with initial term $z$.
Such a $k$ exists because $r$ is odd and $b_r\ne0$.
For every $m\ge1$ the symmetric sums $s_m,e_m$ are rational integers even when powers repeat.
Since $d\equiv2\bmod4$, their reductions are $d\equiv0$ and $\binom d2\equiv1$ modulo two, giving $s_{2m}=s_m^2-2e_m\equiv2\bmod4$.
A quotient of order $2^{e+1}$ with $e\ge1$ would produce an opposite pair at exponent $2^e$.
Transitivity on the original roots makes all fibers over the distinct powered values equinumerous and carries the pair to an opposite for each value.
This would give $s_{2^e}=0$, contradicting (7).
Every positive power therefore has $d$ distinct conjugates and degree $d$.
A torsion root fails this test at its order, so Kronecker's theorem excludes zero measure.

### Uniform bounds for height and measure

The two logarithms defining $u$ have mean zero and differ near one, so $h_0>0$.
Both $\log|A|$ and $\log|B|$ have mean zero, so each absolute integral equals twice the integral of the positive part.
Their combined cost is at most $2(t+1)\log2+2t\log3\le t\log144<6t$.
Haar invariance under the power map introduces no dependence on $N$.
For the direct height bound the determinant at $z,-z$ gives $Z_*(z)Z_*(-z)\ge|UV|$, and elimination gives the second bound $|V|^2/(4B_*^2)$.
Integrating the combined bound and using $\log B_*\le H'$ gives $4H'\ge h(U,V)-2\log2$.

In (9) the two rational sums for roots of modulus below one and at least one have nonnegative real part in the open disk.
For either sum $A_*$, the function $1+A_*/n$ has no interior zeros or poles and its boundary modulus dominates $\max(1,|A_*|/n)$.
Jensen applied separately to numerator and denominator bounds the mean logarithm by $\log2$, including boundary poles.
The factor $3/2$ in the reconstruction of $J_F/n$ therefore gives $\log6$.
For the difference of two logarithmic derivatives the extra factor two gives $\log(2\cdot6^2)=\log72$ after normalization.
Since $a=(4^{t+1}+2)/3\le6^t$ and $W_0/z$ has constant term one, both $m(W_0)$ and the mean of $\log^+|1/J_0|$ are bounded by $\log(72a)<7t$.

I checked the centered coefficient inequality for the actual pair $X,Y$.
Both have constant term one and degree $2D-2$ because the top Wronskian coefficients are $-1$.
The derivative of the large factors contributes $MNx(C'/C-4/(1+x))$, so $J_0(0)=1$ gives the first discrepancy $-3MN$ at index $N$.
In the reflected factorization of C917 v5 the inner derivative sum has weights $1-2j/N$ of modulus at most one.
Cauchy–Schwarz and Parseval bound this term by $\exp(m(X)+m(Y))$.
The analytic product of the two inner factors has the same boundary modulus bound after Fejér averaging.
The Fejér mean has degree below $N$, so its product with $z^{-N}$ has zero integral and permits subtraction of $\log D$.
The remaining integral has the factor two from positive Fourier coefficients of a real part, valid at circle zeros by square summability.
This also allows shared zeros of $X,Y$.

For $E>0$, the positive part of $Z$ costs at most $5+7t\le12t$ and its mean is $-E-m(W_0)$, giving $\|Z\|_1\le E+31t$.
Since $D/(3MN)=4/3+a/(3MN)<13/9$, taking logarithms yields $E\le13t+2E/63$ and hence $E\le819t/61<14t$.
When $E\le0$, (8) follows immediately.
This removes the potential loss as $L$ grows independently of $t$.

For $F_y=U-yV$ the two derivative differences have numerators $-yVJ$ and $-UJ$ over $F_y$.
The upper bound for the mean of $\log K_y$ is $\log D+\log432$, so (8) leaves a loss at most $14t+7\le21t$ for every nonzero complex $y$.
The bound $g_y\le\log2$ gives the absolute integral at most $23t$.
For any mixed row, taking $y=-c/b$ and restoring $\log|b|$ gives the lower bound $h(U,V)-21t$ since both nonzero integers have modulus at least one.
With no mixed row the two distinct coordinate directions must both occur.
The identity matrix gives the upper bound without assuming that any minimizer exists.

The convex nondecreasing dependence of $H$ on $\lambda$ and $\sum_y\lambda_y=\log|S(0)|\ge0$ give the lower estimate in (12).
The upper estimate uses only $\sum_y(\lambda_y)_+=m(S)$ and the Lipschitz bound.
Adding the generator error gives the losses $27rt$, $7rt+m(S)$ and $29rt+m(S)$ in (4), with no size restriction on the coefficients of $S$.

### Prediction, the derivative jump and the explicit cutoff

Projecting the first of the $j+1$ independent shifts onto the span of the remaining $j$ gives squared residual $E_j(P)$, attained over complex coefficients.
The latter shifts preserve the Gram matrix at the preceding length, also for the empty list.
Thus the average at $2d$ ends at $j=d-1$ and dominates the next excess $q$ by nesting.
Jensen gives $q\ge2m(T)\ge0$ for the minimizer at $j=d$.
For the centered logarithm $f$, the mean of $e^{2f}$ is $e^{q-2m(T)}$, so Jensen applied to $\log(1+e^{2f})$ gives (15).

At frequency $k>0$ the coefficient of $\log|z-\beta|$ is $-\bar b_\beta^k/(2k)$, with $\bar b_\beta=\bar\beta$ inside the disk and $\bar b_\beta=1/\beta$ outside.
The boundary case uses an atom and the radial $L^2$ limit of the logarithm.
Pushing the resulting probabilities forward selects frequency $Nj$, so division by $2NrM$ gives exactly $-j\widehat{\log|T|}(Nj)/(rM)$.
The total mass is at most $2+a/(2NM)<3$, including mass zero for constant $T$.
At these frequencies the mean of $\log|PT|$ drops out, and subtracting the coefficient of $f$ from that of $\log|P|-rM u\circ\pi_N$ gives the sign and factor in (17).

The two factorizations $3s+5$ and $(2s+3)(s+1)$ give three distinct interior crossing values and six angles.
At $s=-5/3$ the common positive value is $1/9$ and the two logarithmic derivatives with respect to $s$ are $6$ and $-21$ in order of increasing $\theta$.
Multiplication by $-\sqrt{11}/3$ gives slopes $-2\sqrt{11}$ and $7\sqrt{11}$, hence the upward jump $9\sqrt{11}$.
In the second derivative this jump has positive mass, giving the negative coefficient $-9\sqrt{11}/\pi$ of $\log R$ in (14).
The other angles have bounded geometric sums and the regular second derivative has Fourier coefficients $O(1/j)$ by piecewise smoothness.
The weighted remainder is summable.

The two branches on opposite sides of $-5/3$ give a global minimum there.
On the active arcs the derivative bounds are $12$, $9\sqrt{11}$ and $16$, so the symmetric second difference $g$ lies between zero and $60\phi$.
Within $1/100$ the bound $\sqrt{11}/3-1/50>1$ gives $s'<-1$.
The left and right slope magnitudes are at least $300/53>5$ and $1050/77>13$ with opposite signs, giving $g\ge18\phi$ there.

Evenness and zero mean of $W_R$ give $2\pi B_R=\int_0^\pi W_R g$.
After multiplication by $1-\cos\phi$ the constant and last cosine coefficients are both $-1+1/R$ and the intermediate cosine coefficients are $2/R$.
This checks the sine and cotangent expression, including its endpoint at $\pi$.
The interval through $3/R$ costs at most $90$.
Beyond it the sine term costs at most $(60\pi^2/R)\int_{3/R}^\pi\phi^{-2}\,d\phi\le20\pi^2$.
The nonpositive term on $[3/R,1/100]$ gives the factor $-36$ against $(1+\cos(R\phi))/\phi$.
Integration by parts bounds the absolute oscillatory integral by $1/3+1/X+(1/3-1/X)=2/3$ for $X=R/100\ge3$.
At $R\ge300e^{10}$ this gives $2\pi B_R\le20\pi^2-246<-8\pi$, already using $\pi^2<10$ and $\pi<4$.
I obtain $R_0=6\,607\,940$.

The finite nonnegative Fejér test uses $e^{ij\theta_0}\widehat{\sigma_T}(j)$ and $2\sum_{j=1}^{R-1}j(1-j/R)=(R^2-1)/3$.
Thus $0\le3-4+(R_0^2-1)\varepsilon/3$ gives exactly $c_*=3/(R_0^2-1)$ and (5) after absorbing $\log2\le rt$.
Only the finite kernel identity is needed from Tao10.
The defective Lipschitz rate identified in its source inspection is unused.

### Uniformity and scope

The competitor $T=1$ and the bounds $2^{t+1}16^M$ and $3^t5^M$ on the two generators give $\gamma_{2d}(P)=O(rM+m(S))$.
With $m(S)=o(rM)$ the relative errors $30/t+m(S)/(rM)$ eventually fall below $c_*/2$ on each sequence.
The constants are absolute.
The starting index can depend on that convergence.
The same hypothesis in (4) gives the other two limits in (6).
Since $a/(MN)<1/(rM)$ and $P$ is the primitive minimal polynomial, the absolute logarithmic height of each root is $m(P)/d\sim h_0/(8L)\to0$.
For unrestricted allowed sources the lower bound in (4) alone forces total measure to diverge as $t\to\infty$.

In C345 v953, Theorem 1 fixes $\lambda>0$ and $H\ge0$ before choosing a small positive measure threshold for the union of the two tests.
The basic coprimality, normalization and distinct source root hypotheses hold here.
Eventually $1/D<\lambda$ and every changed height exceeds $H$ because $Mh_0-27t\to\infty$.
This comparison concerns the displayed generators and the stated tests only.
It gives no converse to that theorem or claim about other representations of the product.
Irreducibility prevents extracting a proper nonconstant rational factor.
The prediction result leaves the shrinking strict record question and the unrestricted gap unresolved.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C345 v992 context](../../claims/Yin_C_G0345_v992.md#origin) | I checked the two comparisons at their mathematical scope. |
| [Finding](#finding) | [Family and estimates](../../claims/Yin_C_G0345_v992.md#statement) | I checked the quantifiers, normalizations, example and conclusions (1) through (6). |
| [Finding](#finding) | [Complete product](../../claims/Yin_C_G0345_v992.md#product) | I checked both Eisenstein tests, degrees, poles, reciprocal identities, coefficient blocks and the real source. |
| [Finding](#finding) | [Powers](../../claims/Yin_C_G0345_v992.md#powers) | I checked all torsion orders, parity, multiplicities in (7), degree preservation and positivity. |
| [Finding](#finding) | [Joint height](../../claims/Yin_C_G0345_v992.md#height) | I checked the positive mean, the absolute integral estimate and the parity and determinant bounds. |
| [Finding](#finding) | [Wronskian](../../claims/Yin_C_G0345_v992.md#wronskian) | I checked (8) through (10), the centered estimate and the uniform bound on the deficit. |
| [Finding](#finding) | [Factor estimates](../../claims/Yin_C_G0345_v992.md#measure) | I checked cancellation for every nonzero complex parameter, the infimum over integral changes and summation in (11) and (12). |
| [Finding](#finding) | [Derivative jump](../../claims/Yin_C_G0345_v992.md#corner) | I checked all crossing angles, the jump in (13) and the sign and remainder in (14). |
| [Finding](#finding) | [Prediction minima](../../claims/Yin_C_G0345_v992.md#prediction) | I checked the projection indices, the centered norm and the positive measure with errors in (15) through (17). |
| [Finding](#finding) | [Fejér test](../../claims/Yin_C_G0345_v992.md#fejer) | I checked the degree allowance, kernel normalization, error sum and upper estimate giving (5) and (6). |
| [Finding](#finding) | [Kernel order](../../claims/Yin_C_G0345_v992.md#cutoff) | I checked (18), the cosine coefficients, both integral ranges and the numerical threshold. |
| [Finding](#finding) | [Limits](../../claims/Yin_C_G0345_v992.md#limits) | I checked both excluded tests, the source condition, the height asymptotic and the total measure distinction. |
| [Finding](#finding) | [C147 v247](../../claims/Yin_C_G0147_v247.md#powers) | I checked the reduction of a torsion quotient at two only. |
| [Finding](#finding) | [C345 v901 circle estimate](../../claims/Yin_C_G0345_v901.md#boundary) | I checked the two root classes and the constant extracted from (10). |
| [Finding](#finding) | [C345 v901 center](../../claims/Yin_C_G0345_v901.md#centering) | I checked removal of an arbitrary real constant from the coefficient integral. |
| [Finding](#finding) | [C345 v901 cancellation](../../claims/Yin_C_G0345_v901.md#identity) | I checked the two rational identities with the ratio of the scaled second generator to the first. |
| [Finding](#finding) | [C345 v903](../../claims/Yin_C_G0345_v903.md#wronskian) | I checked the first discrepancy bound with both logarithmic means and a free center. |
| [Finding](#finding) | [C917 v5](../../claims/Yin_C_G0917_v5.md#coefficient) | I checked the reflected factors, the two coefficient sums and the Fejér mean at circle zeros. |
| [Finding](#finding) | [C917 v130](../../claims/Yin_C_G0917_v130.md#linear) | I checked (5) for complex linear factors, including reflection and the radial limit. |
| [Finding](#finding) | [C345 v953](../../claims/Yin_C_G0345_v953.md#statement) | I compared the joint height definition and precisely the hypotheses and conclusion of Theorem 1. |
| [Finding](#finding) | [C933 v181 definitions](../../claims/Yin_C_G0933_v181.md#statement) | I checked the finite determinant, minimum and excess conventions. |
| [Finding](#finding) | [C933 v181 projections](../../claims/Yin_C_G0933_v181.md#shifts) | I checked (9) for complex multipliers and the empty determinant. |
| [Finding](#finding) | [C933 v181 length](../../claims/Yin_C_G0933_v181.md#linear) | I compared the notation at twice the degree only. |
| [Finding](#finding) | [C933 v181 strict records](../../claims/Yin_C_G0933_v181.md#limits) | I checked the restriction to shrinking sequences in the remaining question. |
| [Finding](#finding) | [Common contract](../../tasks/Yin_T_G0002_v1.md#contract) | I compared total measure and unrestricted degree with the scope of the family. |
| [Finding](#finding) | [Den09](../literature/Den09/Yin_U001.md#mahler-measure) | I checked Haar probability and the natural logarithm in v1, §1, pages 1–2. |
| [Finding](#finding) | [Hay59](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the centered formula (1.2) in the TIFR electronic edition, Part I, §1.2, pages 1–4, including boundary zeros. |
| [Finding](#finding) | [Con26d](../literature/Con26d/Yin_U001.md#con26d-u001) | I checked the cited unit for the monic Eisenstein criterion. |
| [Finding](#finding) | [Con26d Theorem 4.1](../literature/Con26d/Yin_U001.md#source-and-inspection) | I checked the monic statement on pages 3–4 against both applications at two. |
| [Finding](#finding) | [MV226](../literature/MV226/Yin_U001.md#mv226-kronecker-algorithm) | I checked the hypotheses for Kronecker’s theorem in version 1.0, §3, at 25cfec7. |
| [Finding](#finding) | [ABR01](../literature/ABR01/readme.md#selected-poisson-attribution) | I checked the disk kernel and probability normalization on pages 12–15, formulas (1.15) and (1.16). |
| [Finding](#finding) | [Tao10](../literature/Tao10/Yin_U001.md#fejer-rate) | I checked only the finite Fejér kernel used in the proof of Proposition 9 and its stated limitation. |
| [Finding](#finding) | [Smy08](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I checked the primitive minimal polynomial convention and division by its degree in v2, pages 322–327. |
| [Finding](#finding) | [R1162](Yin_R_G1162_v1.md#finding) | I compared the earlier coverage of the reflected coefficient calculation of C917 v5. |
| [Finding](#finding) | [R1490](Yin_R_G1490_v1.md#finding) | I compared the earlier coverage of the two derivative identities, centering and the circle bound in C345 v901. |
| [Finding](#finding) | [R1494](Yin_R_G1494_v1.md#finding) | I compared the earlier coverage of the centered coefficient estimate in C345 v903. |
| [Finding](#finding) | [R1728](Yin_R_G1728_v1.md#finding) | I compared the earlier coverage of the linear factor convention in C917 v130. |
| [Finding](#finding) | [R2067](Yin_R_G2067_v1.md#finding) | I compared the earlier coverage of the torsion quotient reduction in C147 v247. |
| [Finding](#finding) | [R2112](Yin_R_G2112_v1.md#finding) | I compared the earlier coverage of the joint quantifiers of C345 v953, Theorem 1. |
| [Finding](#finding) | [R2306](Yin_R_G2306_v1.md#finding) | I compared the earlier coverage of the projection ratio and scope of C933 v181. |
