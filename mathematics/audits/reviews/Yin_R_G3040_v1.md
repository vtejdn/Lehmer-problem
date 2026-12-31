---
author: Yin
---

# Independent review of the Hankel intervals and ternary cost in C1008 v6

## Finding

At 2026-12-31T05:04 UTC I found no mathematical gap in the full [statement of C1008 v6](../../claims/Yin_C_G1008_v6.md#statement), its proof or its stated conditional consequences.
I reviewed the working file with SHA-256 `0C556BA551EF53A219BD8E15DBBCE5727CC70AF93C00FD5D04ECDE9CB2550457`.
I worked as an isolated Codex reviewer for Sheng Yin in a fresh context and took no part in developing the proof.
The delegation supplied the scope, earlier adoption identifiers and specific questions to test.
I first examined the candidate and the cited mathematical arguments with assessment histories excluded.
I formed my findings before consulting the fixed input decisions and the earlier project review findings.
I used the cited source units for their mathematical statements and recorded evidence.

This is an intermediate proof review under the [individual continuation](../../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples).
The [determinant test](../../strategies/Yin_S_G0073.md#mechanism) asks for growing multiplicity relative to the signed determinant bound.
The [common contract](../../tasks/Yin_T_G0002_v1.md#contract) concerns total logarithmic measure over all nonzero integer polynomials.
The review leaves the Task decision and the existence of shrinking positive measures open.

### Interpolation and the two ends of the interval

The triangular change for a common shift has determinant one, so multiplication by $z^h$ multiplies $H_j$ by $z^{hj}$ and leaves its order at every nonzero point unchanged.
The inverse changes on the two sides of (4) preserve its width even for repeated exponents.
The coefficient vectors of the first $j$ Euler derivatives starting at order zero are independent by Vandermonde inversion for $j\le L$.
The Wronskian calculation shows that each $H_j$ is a nonzero Laurent polynomial.
At size $L$ the square Vandermonde product gives a monomial with nonzero coefficient.
Thus the interior zero of the rational Laurent polynomial $H_r$ is algebraic.
In the local coordinate $z=\alpha\exp(t)$, the right side of C1008 v4 (18) has leading term $-k_j d_j^2 t^{2k_j-2}$ for leading term $d_jt^{k_j}$ of positive order in $H_j$.
This includes $k_j=1$ and gives second difference $-2$ between the two zero orders, proving (1).

Invertibility at $a$ determines all lower coefficients of the monic $q$ over $\mathbb Q(\alpha)$.
The vector $(w_eq(e))_e$ is nonzero, so its first nonzero moment has index $a\le m\le L-1$.
The kernel supplied by $q$ covers $a<j\le m$.
At size $m+1$ the cross terms use indices at most $a-1+m-a=m-1$.
In the block indexed by the multiples of $q$, the first nonzero antidiagonal is at $i+l=m-a$ and every entry there is $\ell(qt^m)$.
This proves $b=m+1$.
The leading power $t^{-b}$ in (9) fixes $\deg p=L-b$, and multiplication by $D$ gives the node equations including the zeros.

Dividing out a common root away from the nodes preserves every equation.
The same is true at a node if both orders are at least two, since both quotients still vanish there.
Writing $p_1,q_1$ for the quotients, interpolation gives leading power $t^{-b-1}$ in $p_1/D$.
Thus $q_1$ has degree $a-1$ and annihilates all test powers below $a$.
This contradicts invertibility at $a$ even over $\mathbb C$.
The node equations give precisely the same zero nodes for $p$ and $q$, each with multiplicity one in the greatest common divisor.

Embeddings preserve all $g$ omitted rational nodes and the degrees of both reduced polynomials.
The other $L-g$ nodes give the exponential comparison with product degrees $n=a+L-b-2g\ge0$.
One can choose a real or imaginary component with nonzero polynomial multiplying the exponential and take that component on both sides.
For real $c=\log(\gamma/\eta)\ne0$, differentiation $n+1$ times multiplies its leading coefficient by $c^{n+1}$ and removes the ordinary polynomial.
Rolle's theorem thus gives $L-g\le2n+1$, equivalent to (3), including $n=0$.
Reciprocity and complex conjugation supply $\gamma,1/\bar\gamma$ with quotient $|\gamma|^2>1$ when a conjugate lies off the circle.

In (10) the residues are $B_e\alpha^{-e}$, so the first nonzero Euler derivative at $\alpha^{-1}$ gives $\deg Q=L-1-\nu$.
For $b=L$ the constant $p$ is nonzero and $Q=q/p$ by interpolation.
Conversely the leading coefficients in the interpolants of $1,t,\ldots,t^{L-1}$ give the moments of $Q$ through index $L-1$ as zeros followed by one.
This forces the intervening determinants to vanish.
The same block calculation at $L$ after monic rescaling gives an invertible last block, and invertibility of the full matrix forces $H_a(\alpha)\ne0$.
This direction uses the stated range $1\le a<r<L$.

### Simultaneous factorization and cost

The row degrees defining $K_s(x)$ and those of $W(x)$ add to at most $L-2$.
Interpolation gives orthogonality, and the two Vandermonde ranks are $s$ and $r$.
Every basis obtained by invertible row operations has nonzero columns.
Clearing row denominators suffices for an integral basis over $\mathbb Q$.

At each supported exponent, primitivity of one integer column direction forces every scalar column multiplier to be integral by reducing its denominator.
The maximum entry modulus of the resulting outer product is exactly the product of the two maximum norms, bounded by the number of terms at that exponent.
Any cancelled exponent outside $E$ can only increase the original width.
For $r\ge2$ every $X_I$ is invertible by (11), and each node outside $I$ has all its Lagrange coordinates rational and nonzero.
Comparing the coordinates of $X_e$ in $X_I$ with those of $v_r(e)$ in $V_I$ gives every ratio $\lambda_e/\lambda_i$ for $i\in I$.
One such $e$ relates all scalars on $I$, which also covers $L=r+1$.
With $\lambda_*=\lambda_{i_0}$ the change $(T,S)\mapsto(\lambda_*T,S/\lambda_*)$ replaces the two scalars by $\lambda_e/\lambda_*$ and $\lambda_*\rho_e$.
The first scalar is rational by the coordinate comparison, and the second is rational since their product stays $c_e$.
It follows that $x_e y_e=1/(c_eD'(e)^2)$ exactly.
For $r=1$, $TS=A_e/c_e$ is rational and taking the first change of basis to be one gives the same conclusion.
No further common scalar is required.

Conversely rational changes of basis on the two spaces give exactly the coefficients of $T M_r(f)S$.
Expanding each integer vector by its signed levels and taking every pair realizes the norm product at that node.
Both minima exist by positivity, integrality and the available choice $(1,B_e)$ with cleared row denominators.
This proves (5) and $N_{\min}\ge L$.

For minimizing bases the sum of column norms on either side is at most the joint cost.
Orthogonalization and the arithmetic mean bound each absolute minor by $r^{r/2}(N/r)^r$, and dividing by the common content gives (6).
In (12) each internal pair of $I$ contributes two absolute differences and one minus sign in the derivative product.
A cross pair contributes one absolute difference and a minus sign exactly when $i<j$ for $i\in I$, $j\in J$.
Cancellation leaves the stated signed formula with a single common denominator for all complements.
For integral weights the numerators are integers, so primitive normalization can only decrease their absolute sizes.

After shifting, the right change of basis combines the derivative polynomials with constant coefficients and the left change preserves the Wronskian form allowed in v4.
The coefficient bound is $N$ and the support still has size $L$.
For $L<2r$ the four groups estimate with $\lfloor s/2\rfloor$ gives $s^2\ll r\log(2N)$ since $r\le N$, also when $s=1$.
The bounds $b-r\le s$ and $r-a\le As$ give the claimed estimate for $k$.

### Equality and the determinant bound

The quadratic has no rational root and its larger root satisfies $\alpha>4u+1$.
Coefficient comparison after $z\mapsto-z$ gives the stated signs and the binomial lower bounds at all nodes.
The factorial derivative formula gives the squared binomial in the ratio to the leading term.
The remaining absolute ratios sum to at most $(1+\alpha^{-1})^{2u}-1<\exp(1/2)-1<1$, proving $f(\alpha)\ne0$.
With $\nu=u$ and $s=\lfloor\sqrt u\rfloor$, we have $s\le u$, so $r=2u+1-s\ge u+1$ and $L<2r$.
The endpoint test gives $a=u$, $b=L$, $g=0$ and $2(b-a)=L+1$ even for $u=1$.
Consequently $k=s(u+1-s)$ has order $u^{3/2}$ and $k/r\gg s$.

On the unit circle each row has length at most $\sqrt r N_{\min}$.
Removing a Laurent monomial preserves the order and measure, and separability followed by monic division gives an integral quotient by $P_u^k$.
Its measure is nonnegative, so $k\log\alpha\le r\log(\sqrt r N_{\min})$ gives $\log N_{\min}\gg s\log L$.
Thus equality and the growing order relative to $L\log(2L)$ coexist with the stated large minimum width.

### Conditional construction and the parity restriction

For fixed $P$ the left side of (13) tends to zero as $C$ increases.
Multiplication by $P^u$ is injective with $M=Cu$ input and $n=M+du$ output coordinates.
In each bidiagonal step a contributing assignment of distinct rows to increasing columns is strictly increasing, so each size $M$ minor has at most one nonzero term.
The multiplication formula uses ordinary minors over $\mathbb C$.
The norm of the matrix acting on their list is at most the square root of the product of its two dimensions times $\max(1,|\beta|)^M$.
Each dimension is at most $\binom nM$.
For the final real matrix the Gram determinant gives the square of the covolume.
The $du$ steps therefore contribute at most $Mu\mu+du\log\binom n{du}$ to $\log V_A$.
Using $\log\binom n{du}\le du\log(\exp(1)(C+d)/d)$ and dividing by $M$ gives (14).
The cube in the span has volume $2^M V_A$, strictly above the covolume.
Integration of the translate count gives distinct points with a lattice difference of length at most the cube diameter $2\sqrt M V_A^{1/M}$.
This controls every ambient coefficient of a nonzero integral multiple of degree below $n$.
For fixed $P$, $\log(2\sqrt M)\le\mu u$ eventually, as required in (15).

On the actual support every $F_e$ is nonzero and the first $l$ Euler evaluations at $\alpha^{-1}$ are invertible.
Reciprocity and divisibility give $u\le\nu_0\le l-1$ and $l\le n$.
For $J>n$ the two copies are disjoint, and $2|\alpha|^{-J}<1$ eventually holds for every allowed $J$.
Thus both choices of $\lambda$ preserve $\nu_0$ and all $2l$ coefficients on the union are nonzero.
The two derivative products give $R(J)$ and $\alpha^JR(-J)/\lambda$ with the signs of the shifts in (16).
At the extreme positive difference only the maximum node contributes a pole, with nonzero coefficient of order two.
The cleared numerator is therefore nonzero of degree at most $2l(l-1)\le2l^2$.
All the trial odd shifts and their negatives avoid the poles.
The first odd shift is at most $n+2$, so the $2l^2+1$ choices end by $n+4l^2+2$ and some choice has $R(J)\ne0$.
Then $\lambda f(\alpha)$ has nonzero slope in $\lambda$, which suffices even if $R(-J)=0$.

These choices give $\max E=O_P(u^2)$ and $2u+2\le L=2l\le2(C+d)u$.
The ceiling gives $1\le s=O_P(\log(2u))$ and eventually $s\le u/2$.
Hence $L<2r$, $a=L-1-\nu\ge l$, and $r-a=\nu+1-s\ge u/2$.
The endpoint formula yields $k\ge su/2\ge L\log(2L)/(2\sqrt\mu)$.

For $(x_e,y_e)=(1,B_e)$ the complementary numerators give the height bound with at most $\binom s2$ differences and $s$ coefficients per minor.
Disjointness gives $\log\|B\|_\infty\le3\mu u+\log2\le4\mu u$ eventually.
Substituting the ceiling into $4\mu u s$ gives at most $4\sqrt\mu\,L\log(2L)+4\mu u$.
The rounding error and the $O_P((\log(2u))^3)$ contribution from the differences are both negligible relative to $L\log(2L)$ for fixed $P$.
Odd $J$ gives exactly $l$ nodes of each parity regardless of the parity pattern in $F$.
If every row vanished at $-1$, the parity vector would be in the annihilator of $K_s(1)$ and would interpolate by a polynomial of degree below $s$.
The $l\ge s$ even nodes force that polynomial to equal one everywhere, contradicting the odd values.
Every row polynomial is divisible over the integers by $(z-1)^s$ because the first $s$ Euler derivatives vanish at one.
A nonzero value at $-1$ thus has magnitude at least $2^s$, and every column norm on the other side is at least one.
This proves the lower bound for the specified inner minimum.

For a hypothetical sequence $P_i$ one may take $u_i\ge i$ large enough to meet all thresholds and make the normalized error at most $1/i$.
Then (7) gives the divergent ratio, (8) gives the two small heights, and $s/\log(2L)\ge2/\sqrt\mu$ gives superpolynomial cost at the specified weights.
The parity proof gives no lower bound of this size after minimization over the weights.
The construction requires the prescribed input and leaves the existence of short simultaneous bases unresolved.

### Source evidence and scope of the implication

I checked the cited editions and applications using the local source records and the fixed arguments.
I did not re-audit the original publications.
Den09 arXiv v1, §1, pp. 1–2 supplies the probability normalization.
After removing a monomial the center value is nonzero, so Hay59, TIFR edition, Part I, §1.2, (1.2) gives the root sum with the leading coefficient and integrable boundary zeros.
I used this deduction in the Den09 unit with natural logarithms and no degree division.
I checked the local expansions for Kni14 v3 (1) and the strict volume argument attributed to Fuk19, Spring 2019, §1.3, Theorems 1.3.1–1.3.2.
The complex intermediate steps use no adjoint, and the lattice argument uses the fundamental domain in the actual span.
Both calculations are complete in the candidate.

I compared the selected decisions and the relevant portions of [R3035](Yin_R_G3035_v1.md#finding), [R3025](Yin_R_G3025_v1.md#finding) and [R2041](Yin_R_G2041_v1.md#finding) with the fixed arguments.
The v4 Vandermonde and bordering calculations agree with the recorded Kra99 v3 (2.1)–(2.2) and Kra23 v5 Proposition 2 (3.3) specializations.
Nay18 Theorem 1.1 applies to singleton blocks of an independent family’s Gram matrix, with determinant zero in the dependent case.
I found the source evidence adequate at these interfaces.

For general interior intervals the signed construction first gives the block determinant $(-1)^r\det A$ for $A=T M_r(f_h)S$ with the shifted changes of basis.
Filling zeros doubles the size and multiplies the determinant by a nonzero integer.
Thus $n=2(N+r)\le4N$ and the order remains $k$.
Separability and the primitive product rule over $\mathbb Z$ put the $k$th power of the primitive minimal polynomial $F$ in the determinant with integral quotient.
The closed disk criterion excludes measure zero since the root is nonzero and nontorsion.
The circle row estimate gives $0<k\,m(F)\le n\log n/2$ for every such positive order, independently of the order of $f$.
The implication for a divergent ratio follows, and the existence of that ratio for actual widths remains open.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Scope](../../claims/Yin_C_G1008_v6.md#origin) | I checked the motivation and the distinction between the determinant test and the full contract. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G1008_v6.md#statement) | I checked all hypotheses, (1)–(8), the equality example and the order of the two limits. |
| [Finding](#finding) | [Moment equations](../../claims/Yin_C_G1008_v6.md#interval) | I checked Laurent shifts, consecutive indices, interpolation and the exact common divisor. |
| [Finding](#finding) | [Conjugates](../../claims/Yin_C_G1008_v6.md#conjugates) | I checked cancellation away from the common nodes, the real zero count and the reciprocal case. |
| [Finding](#finding) | [Last interval](../../claims/Yin_C_G1008_v6.md#endpoint) | I checked both directions of the endpoint test and recovery of the left nonzero determinant. |
| [Finding](#finding) | [Rational weights](../../claims/Yin_C_G1008_v6.md#weights) | I checked integral rank-one factors and the simultaneous rational rescaling, including dimension one. |
| [Finding](#finding) | [Minimum width](../../claims/Yin_C_G1008_v6.md#cost) | I checked both minima, the ternary expansion, primitive minors, signs and the short interval estimate. |
| [Finding](#finding) | [Quadratic family](../../claims/Yin_C_G1008_v6.md#quadratic) | I checked the nonzero first determinant, equality, multiplicity growth and minimum width bound. |
| [Finding](#finding) | [Covolume](../../claims/Yin_C_G1008_v6.md#volume) | I checked the multiplication matrices, the binomial loss and the nonzero short lattice vector. |
| [Finding](#finding) | [Two translates](../../claims/Yin_C_G1008_v6.md#copies) | I checked the pole, the finite odd shift range, the two scalar choices and all parameters in (7). |
| [Finding](#finding) | [Heights and parity](../../claims/Yin_C_G1008_v6.md#parity) | I checked the normalized error, the parity obstruction for fixed weights and the diagonal sequence. |
| [Finding](#finding) | [Remaining question](../../claims/Yin_C_G1008_v6.md#limits) | I checked the open outer minimum and the conditional implication for signed determinants. |
| [Finding](#finding) | [C1008 v4 Wronskian hypotheses](../../claims/Yin_C_G1008_v4.md#statement) | I matched (4)–(5) to the shifted integral matrix with coefficient bound equal to its width. |
| [Finding](#finding) | [C1008 v4 Signed realization](../../claims/Yin_C_G1008_v4.md#signs) | I checked both block operations, the preserved order and the size after doubling. |
| [Finding](#finding) | [C1008 v4 Vandermonde matrices](../../claims/Yin_C_G1008_v4.md#orders) | I checked derivative independence and the local order calculation at a nonzero point. |
| [Finding](#finding) | [C1008 v4 Minor estimates](../../claims/Yin_C_G1008_v4.md#minors) | I checked the individual column norm bound and the four groups estimate with the floor in (3). |
| [Finding](#finding) | [C1008 v4 Complementary minors](../../claims/Yin_C_G1008_v4.md#dual) | I checked interpolation through degree $L-2$ and the common factor in (15). |
| [Finding](#finding) | [C1008 v4 Nonvanishing and Rolle](../../claims/Yin_C_G1008_v4.md#trigger) | I checked the nonzero determinants, the last monomial and the exponential zero count. |
| [Finding](#finding) | [C1008 v4 Factor measure](../../claims/Yin_C_G1008_v4.md#measure) | I checked the divisibility and scope of (17) for a positive determinant order. |
| [Finding](#finding) | [C1008 v4 Hankel orders](../../claims/Yin_C_G1008_v4.md#interval) | I checked (18) and the difference equation giving (9) with its endpoints. |
| [Finding](#finding) | [C1008 v4 Interior test](../../claims/Yin_C_G1008_v4.md#limits) | I checked the remaining size regime and the precise order to width comparison. |
| [Finding](#finding) | [C1008 v1 circle bound](../../claims/Yin_C_G1008_v1.md#limits) | I checked the determinant row norm bound and positivity for a nontorsion factor. |
| [Finding](#finding) | [C147 v227 lattice argument](../../claims/Yin_C_G0147_v227.md#lattice) | I checked the strict translate count used for the difference of two points. |
| [Finding](#finding) | [Den09 normalization](../literature/Den09/Yin_U001.md#mahler-measure) | I checked arXiv v1, §1, pp. 1–2 for the normalized logarithmic integral. |
| [Finding](#finding) | [Den09 root sum](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the local one-variable deduction with multiplicities and leading coefficient. |
| [Finding](#finding) | [Hay59 centered formula](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the use of (1.2) on the unit disk with boundary zeros allowed. |
| [Finding](#finding) | [Kni14 multiplication](../literature/Kni14/readme.md#edition) | I checked the transpose convention of arXiv v3, p. 1, (1) against the local expansion. |
| [Finding](#finding) | [Fuk19 strict volume](../literature/Fuk19/readme.md#edition) | I checked the attribution on pp. 10–11 and the strict difference argument in the induced volume. |
| [Finding](#finding) | [Nay18 determinant comparison](../literature/Nay18/readme.md#edition) | I checked the singleton Gram matrix application of Theorem 1.1 in the norm estimates. |
| [Finding](#finding) | [Hun74 primitive products](../literature/Hun74/readme.md#primitive-products) | I checked Lemma III.6.11 over the integers for the general signed determinant quotient. |
| [Finding](#finding) | [MV226 closed disk criterion](../literature/MV226/Yin_U001.md#mv226-kronecker-algorithm) | I checked the argument in version 1.0, §3 for a monic polynomial with nonzero constant term. |
