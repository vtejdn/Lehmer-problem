---
author: Yin
---

# Independent review of the full trace contraction bound in C992 v30

## Finding

I found no mathematical gap in (1)–(11) or in the stated consequences for the height.
The conclusion is a necessary restriction on periodic representatives along shrinking strict records.
It supplies neither a construction attaining the common divisor loss nor a resolution of the unrestricted problem.

I conducted this review at 2026-12-30T21:04 UTC for Sheng Yin, the human record author, as a delegated agent in a fresh isolated context with no role in developing the proof.
I checked the entire working version of `mathematics/claims/Yin_C_G0992_v30.md` with SHA-256 `3D226F96DD0F0BED34D0FFE8E406D8800CB81FA595923A3B8B1304D8A2729567`.
The assignment identified the object, context, earlier input versions and checks requested.
I formed my initial findings from the candidate and the relevant mathematical bodies with assessment history withheld.
I then compared the fixed input decisions, the relevant portions of their reviews and the local source inspections with the uses below.
I used no development dialogue or author defense.

### Records, traces and normalization

Finiteness at bounded degree and bounded measure forces $d\to\infty$.
Strict decrease excludes zero roots and proper factorizations by removal and additivity, and the two extreme coefficients have absolute value one once $\mu<\log 2$.
For the monic minimizer Smyth's strict threshold $e^\mu<\theta_0$ gives reciprocity and constant coefficient one, since a root is an algebraic integer distinct from zero and one.
For $L=\mathbb Q(\alpha^n)$, extensions of each embedding of $L$ give the same modulus for $\alpha$.
Thus $\gamma=\mathrm N_{\mathbb Q(\alpha)/L}\alpha$ has total measure $\mu/[L:\mathbb Q(\gamma)]>0$, contradicting strict decrease if $[L:\mathbb Q]<d$.
This gives distinct powered roots for every positive $N$ used below.

Reciprocity gives $R/P=\sum_{j\ge0}t_jX^j$ by logarithmic differentiation and $t_{-j}=t_j$.
The series for $E/G-R/P$ has coefficients in $(a)$, so multiplication by $PG$ gives integral $Y$ over the original field even when the roots lie outside it.
At a root $\alpha$, $aY(\alpha)=G(\alpha)\alpha P'(\alpha)\ne0$ by separability and exclusion of torsion.
At each $T$-th root $\xi$ the denominator $P(\xi)$ is nonzero and $af(\xi)=E(\xi)$.
Periodicity of the representatives puts the integer differences $t_{j+T}-t_j$ in $A\mathbb Z$.
Consequently $PE^0\equiv GR\bmod A$ by the same series identity, giving (1) even for a zero trace class.

The quotient called $f$ in v25 is $f/G$ here.
The finite coefficient maxima of $(Y,P)$ are one, and integrating $\log|P|+\log^+|f^\sigma|$ gives the asserted joint height after averaging both members of each complex pair.
The logarithmic singularities on the circle are integrable.
Since $m(G)=0$ and $|G|\le2$, the means of $\log^+|G|$ and $\log^+|1/G|$ coincide and are at most $\log 2$.
Subadditivity in the two directions gives the claimed comparison.

### Simultaneous compression and (5)

The common box in C904 v309 applies to the actual nonzero pair $(Y,P)$ of height $H$.
In v27 (11) the determinant comparison uses only this height, the common shifts and the nonzero entries.
Its upper bound differs from the lower bound by $(s_0/2)\log(2C_0c_0)<0$ with one absolute choice of $c_0$, independently of the field and the modulus.
Translation of both entries preserves their quotient.
The ceiling in $B$ gives $n\log B\ll n(1+\log n+\log L+\log\log(2d)+\log^+(T/d))\ll B_0$.
Hence $B^n>d^{1/4}$ gives the first alternative.

Otherwise the cube difference gives a single $q$ before any prime is chosen.
Dividing by $c=\gcd(T,q)$ gives $(u,N)=1$ and errors less than $N/B$ for all generators.
Thus $c\le d^{1/4}$, $\log c\ll B_0$ and $N\ge d^{3/4}/\log^6(2d)\ge\sqrt d$ eventually in this range.
The exponent span is at most $2nLN/B=L_0$, so $L_0/N\le1/8$ and $cL_0\le d/(8\log^6(2d))$.
Integer spans and rank defects bounded by $L_0$ are bounded by its floor.

At a nonzero point the leading derivative term of $\partial^j$ has coefficient $X^j$.
Taking the minimum vanishing order on the whole coset kills all lower derivatives of $V$ there.
The product rule for $U=fV$ gives the two lists $a\partial^jU$ and $\partial^jV$ with their original support bounds.
The common shift after substitution preserves the identity, and distinctness in characteristic zero promotes it to the quotient by $Z^N-1$ with a nonzero denominator representative.
This uses only the characteristic-zero step of v27, with no division by $N$ in the local ring.

### The two comparisons in (6)

For an integer $x\ne0$, membership in $(a)$ requires $v_p(x)\ge\max_{\mathfrak p\mid p}v_{\mathfrak p}(a)$ at every rational prime, using $v_{\mathfrak p}(p)=1$.
These conditions are sufficient by ideal factorization and independent across rational primes.
Thus $h$ is the ceiling of the local maximum $b$, also for a composite contraction, and $h-1<b\le h$ persists upon extension.
With ramification index $e$, reduction at precision $z$ uses the ideal generated by $\pi^{ez}$ for a uniformizer $\pi$.
Each Smith entry of valuation $w$ contributes $(z-w)_+$ to normalized image length and $\min(z,w)$ to normalized cokernel length.
These formulas include zero entries and precision zero.

The row and column selections $i,-j\bmod T$ are integral maps even with repetitions.
Applied to $cM_0$ they give $c(t_{i+j})$ modulo $p^h$, hence at precision $m$.
The unscaled matrix is a Vandermonde matrix times its transpose and its determinant is $\operatorname{disc}P$.
Summing $(m-s-w)_+\ge m-s-w$ for its Smith valuations proves the lower bound by monotonicity of image length.
For the upper bound write $\Phi$ for the reverse matrix with entries $\omega^{-j}$ on each block.
The geometric sum gives $\Phi\Psi=cI$, so $cM_0=\Phi(\bigoplus_\omega M_\omega)\Psi$.
The two outer matrices are integral, which suffices for the upper bound even when $p$ divides both $c$ and $N$.

### Coefficients and both estimates in (8)

Substitution permutes the monomial basis up to units.
Dividing by a denominator coefficient of minimum valuation makes $B_\omega$ primitive over the local ring.
The product $EB_\omega$ is integral in the quotient and has a unique representative of degree below $N$, proving integrality of $C_\omega$ and (7).
Over the residue field, if $g$ is the gcd of a nonzero reduced short polynomial with $Z^N-1$, its kernel consists of multiples of $(Z^N-1)/g$ in the quotient.
The nullity is $\deg g\le L_0$ with full multiplicities, including inseparable reduction.

For any integral matrix, vectors mapped to precision $z$ have zero reduced coordinates at Smith positions of valuation below $z$ in the corresponding domain basis.
Thus $r$ such vectors independent modulo the maximal ideal force at least $r$ Smith valuations at least $z$.
Apply this to $M_\omega$ with columns of multiplication by $B_\omega$ and $z=\min(s_\omega,b)$.
When $s_\omega<b$, each of the controlled positions costs at most $(m-s_\omega)_+$.
When $s_\omega\ge b$ and $s>0$, $m=h-1<b$ makes their cost zero, including $h=1$.
For $s=0$ the original $X$-basis matrix uses only integers and $\omega$, and the $c$-th cyclotomic field is unramified at $p$ by separable reduction.
Its Smith form remains valid over the extension, so valuations at least $b$ are at least $h$ even for fractional $b$ and $p\mid N$.
This also covers $C_\omega=0$.
The exceptional positions cost at most $L_0h$ in total.

If $t_\omega>0$, then $s_\omega<b$ and $s_\omega<m$.
Dividing $E^0B_\omega$ and $C_\omega$ by the same scalar of valuation $s_\omega$ gives equal reductions because $b-s_\omega>0$.
The normalized numerator is primitive and short, so the normalized product supplies at least $N-L_0$ independent reduced columns.
By (1) multiplication by $P$ sends these columns to precision $h-s_\omega\ge t_\omega$.
The resulting lower bound $(N-L_0)t_\omega$ for the clipped cokernel length transfers through the identical quotient $\mathcal O[X]/(P,X^N-\omega)$ to the degree $d$ presentation.
In particular $N-L_0>d$ forces $t_\omega=0$, and when $N>d$ with $N-L_0\le d$ the same comparison still holds.

In the degree $d$ presentation the eigenvalues are $\alpha^N-\omega$ by evaluation over the splitting field.
The minimum coefficient valuation of $\det(M+rZI)$ for $v(r)=t_\omega$ is the sum of clipped eigenvalue valuations, since the normalized linear factors have nonzero product after reduction.
The two unimodular Smith basis changes preserve this minimum and change the added term to $rZ$ times an integral invertible matrix.
Every entry in row $i$ then has coefficient valuations at least $\min(t_\omega,w_i)$, so expansion bounds the minimum from below by the clipped Smith sum.
This verifies the direction of the second inequality in (8), including the trivial case $t_\omega=0$.

### Simultaneous centers and the sum over primes

Only a quotient of $p$-power order can give positive valuation between distinct centers, by separability for the part prime to $p$.
At exact order $p^i$ the primitive factors at one have equal valuations summing to one, so each valuation is $1/((p-1)p^{i-1})\le1$, including $p=2$.
This uses (7) of v28 independently of its reduced multiplicity hypotheses.
For a maximizing center $\omega_0$ the ultrametric inequality gives $v(z_\alpha-\omega)\le v(\omega-\omega_0)$ for every other center, including ties.
Their upper bounds sum to $s$ by differentiation of $X^c-1$.
Adding at most $\theta$ for $\omega_0$ proves (10).

Integrating the counts recovers the clipped sum in (8).
The centers meeting the first threshold cost at most $4d(\theta+s)\le8ds$ in $N\sum_\omega t_\omega$.
For each remaining positive $t_\omega$, above $\theta$ with $n_\omega\ge N/4$ the integral of $n_\omega$ is at least $(7/8-1/4-1/4)Nt_\omega=3Nt_\omega/8$.
There $n_\omega-1\ge N/8$ eventually, supplying at least $3N^2t_\omega/64$ in the ordered pair integral.
At each such depth the balls about different centers are disjoint, even with different clipping thresholds.
Each counted pair has difference valuation greater than that depth, so summing and integrating costs at most $v_p(\operatorname{disc}P_N)$.
This gives (9) with constants $8$ and $64/3$.

For $h>s$ the extra term in (6) costs $d(s+\theta)\le2ds$, so (11) holds with $C=22$.
For $h\le s$ the term $d\min(h,s)$ already covers $dh$.
Summing with weights $\log p$ therefore costs only $\log\gcd(A,c)$ times an absolute constant after division by $d$.
The same $N$ works everywhere, and the sum of the exceptional costs is at most $\log A/(8\log^6(2d))$ after division.
The empty sum for $A=1$ is harmless.

The Vandermonde row estimate gives $D\le\log d+2\mu$ and $\log|\operatorname{disc}P_N|/(Nd)\le(\log d)/N+2\mu$ since $m(P_N)=N\mu$.
Voutier's Corollary 2 applies to a nonzero nontorsion root of degree $d\ge2$ and gives $\mu=d\,h(\alpha)>2/\log^3(3d)$.
Hence $(\log d)/\sqrt d$ and $D/\log^6(2d)$ are $o(\mu)$.
Dividing by $1-1/(8\log^6(2d))$ adds $O(D/\log^6(2d))$ to $D$ and increases the other constants by a bounded factor.
For $T<d/\log^6(2d)$ the repeated selections at precision $h$ give $dh-v_p(\operatorname{disc}P)\le Th$.
Taking $c=1$ and absorbing $T/d$ by the same estimate finishes (2).

Now $\log\gcd(A,c)\le\log c$ and $B_0\ge1$ eventually give (3).
For $A\ge d^{1+\delta}$ the minimum in (3) is at least $\min(1,\delta/2)\log d$ eventually.
A bounded subsequence of $H$ would give $B_0=o(\log d)$ under the first period condition.
For (4), absorbing $(\log\log(2d))^2=o(\log d)$ after the product estimate leaves either $e^{8H}\gg_\delta\log d$ or $e^{4H}\gg_\delta(\log d)^\epsilon$.
Taking logarithms yields the stated minimum of $1/8$ and $\epsilon/4$ without any support interval hypothesis.

### Evidence and limits

I found the recorded source evidence sufficient at the indicated interfaces.
I used the total measure convention and the local records of the established external results at their stated scopes, including the statement-level lower bound of Voutier.
I did not re-audit the original source proofs or the entire earlier project chains.
This finding covers the fixed intermediate argument only.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C992 v30 statement](../../claims/Yin_C_G0992_v30.md#statement) | I checked all hypotheses, (1)–(4), the height conventions and the uniformity over fields, moduli, periods and lifts. |
| [Finding](#finding) | [Scope of the comparison](../../claims/Yin_C_G0992_v30.md#origin) | I checked the distinction between the two losses at primes dividing the chosen divisor. |
| [Finding](#finding) | [Compression](../../claims/Yin_C_G0992_v30.md#partition) | I checked (5), the common divisor choice, exponent span, derivative order and quotient identity. |
| [Finding](#finding) | [Image comparisons](../../claims/Yin_C_G0992_v30.md#length) | I checked both inequalities in (6) at the stated precision with repetitions and nonunit scalars. |
| [Finding](#finding) | [Local estimates](../../claims/Yin_C_G0992_v30.md#local) | I checked (7)–(8), primitive representatives, both Smith counts, the two presentations and clipping at the eigenvalues. |
| [Finding](#finding) | [Centers](../../claims/Yin_C_G0992_v30.md#overlap) | I checked (9)–(10), ties, shallow intersections and the disjoint ordered pair counts. |
| [Finding](#finding) | [Global estimate](../../claims/Yin_C_G0992_v30.md#sum) | I checked (11), the common divisor term, both period ranges, absorption and the height consequences. |
| [Finding](#finding) | [C933 v35 records](../../claims/Yin_C_G0933_v35.md#records) | I checked the strict minimum over all integer competitors, reciprocity and the degree of every power. |
| [Finding](#finding) | [C992 v25 notation](../../claims/Yin_C_G0992_v25.md#statement) | I matched the quotient with the period factor and the original field convention. |
| [Finding](#finding) | [C992 v25 traces](../../claims/Yin_C_G0992_v25.md#trace) | I checked the integral series, nonvanishing and positive logarithm comparison over the given field. |
| [Finding](#finding) | [C904 v309 height](../../claims/Yin_C_G0904_v309.md#statement) | I matched the embedding average and finite maxima of the integral pair. |
| [Finding](#finding) | [C904 v309 presentation](../../claims/Yin_C_G0904_v309.md#box) | I checked the one-variable relation and uniform bounds for the common shifts. |
| [Finding](#finding) | [C992 v27 hypotheses](../../claims/Yin_C_G0992_v27.md#statement) | I distinguished the prime and period restrictions on its residue conclusions from the two steps used here. |
| [Finding](#finding) | [C992 v27 common exponents](../../claims/Yin_C_G0992_v27.md#box) | I checked the field-independent bounds in (11) for both entries at once. |
| [Finding](#finding) | [C992 v27 product rule](../../claims/Yin_C_G0992_v27.md#values) | I checked cancellation through common zeros before any reduction or Fourier inversion. |
| [Finding](#finding) | [C904 v10 approximation](../../claims/Yin_C_G0904_v10.md#cosets) | I checked the cube difference, division by the gcd and permutation of powers. |
| [Finding](#finding) | [C992 v28 hypotheses](../../claims/Yin_C_G0992_v28.md#statement) | I checked which restrictions concern the period and sampling conclusions. |
| [Finding](#finding) | [C992 v28 contraction](../../claims/Yin_C_G0992_v28.md#precision) | I checked the ceiling calculation separately at each prime of a general contraction. |
| [Finding](#finding) | [C992 v28 torsion distances](../../claims/Yin_C_G0992_v28.md#exact) | I checked (7) for all prime powers independently of the trace estimates. |
| [Finding](#finding) | [C992 v10 reduction](../../claims/Yin_C_G0992_v10.md#period) | I checked the unramified field argument for the $c$-th roots when $p\nmid c$, allowing $p\mid N$. |
| [Finding](#finding) | [C904 v55 discriminants](../../claims/Yin_C_G0904_v55.md#index) | I checked the powered degree, total measure and (4) for each of the two monic polynomials. |
| [Finding](#finding) | [Den09](../literature/Den09/Yin_U001.md#mahler-measure) | I matched the recorded convention in arXiv v1, §1, pp. 1–2 for probability measure, natural logs and the leading coefficient. |
| [Finding](#finding) | [Vou96](../literature/Vou96/Yin_U001.md#height) | I checked the recorded statement of Corollary 2 in the author manuscript, pp. 1 and 3–4, for total measure in degree $d$. |
| [Finding](#finding) | [Hay59](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the recorded boundary-zero convention in the TIFR electronic edition, Part I, §1.2, (1.2), pp. 1–4. |
| [Finding](#finding) | [Smy71](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | I checked the strict threshold on printed p. 169 for the monic irreducible record. |
| [Finding](#finding) | [Bel17](../literature/Bel17/Yin_U001.md#bel17-u001) | I checked the integral basis statement in the author notes, pp. 6–7, used for separable cyclotomic reduction. |
| [Finding](#finding) | [BGH21](../literature/BGH21/Yin_U001.md#normalization) | I checked the conversion from ideal exponents in arXiv v5, §2, p. 4, to valuations giving the rational prime value one. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | I checked the scope of the record and norm descent review for C933 v35. |
| [Finding](#finding) | [R2950](Yin_R_G2950_v1.md#finding) | I checked coverage of the trace expansion and both heights in C992 v25. |
| [Finding](#finding) | [R2861](Yin_R_G2861_v1.md#finding) | I checked coverage of the common shifts and determinant estimates in C904 v309. |
| [Finding](#finding) | [R2957](Yin_R_G2957_v1.md#finding) | I checked coverage of C992 v27 (11) and the characteristic-zero part of the coset argument. |
| [Finding](#finding) | [R562 v1309](Yin_R_G0562_v1309.md#finding) | I checked the scope of the approximation and basis permutation in C904 v10. |
| [Finding](#finding) | [R2955](Yin_R_G2955_v1.md#finding) | I checked coverage of fractional contraction valuations and primitive torsion distances in C992 v28. |
| [Finding](#finding) | [R2871](Yin_R_G2871_v1.md#finding) | I checked the scope of the unramified cyclotomic calculation in C992 v10. |
| [Finding](#finding) | [R562 v1685](Yin_R_G0562_v1685.md#finding) | I checked coverage of the powered discriminant bound in C904 v55. |
