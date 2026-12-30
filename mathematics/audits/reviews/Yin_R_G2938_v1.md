---
author: Yin
---

# Independent review of weighted approximation over number fields

## Finding

I found no mathematical gap or missing hypothesis in (1)–(7) of [C904 v333](../../claims/Yin_C_G0904_v333.md#statement), their proofs or the comparisons at the end.
The review covers the entire working candidate of 30 December 2026 with SHA-256 `69E3B4AE8491D9F1A2ACE51A556A93C78E4574BE0C0A2475955ECAF0BF5CB9A4`.
I completed the mathematical assessment at 2026-12-30T18:28 UTC for Sheng Yin, the human record author.
I acted as an isolated agent in a fresh context and took no part in developing the proof.
I received the fixed input, the requested checks and the main agent's coordination and adoption metadata.
I formed my initial findings from the candidate and the cited mathematical sections with assessment histories withheld.
I then checked the relevant input decisions, review evidence and local source records.
This finding concerns the intermediate implications on hypothetical shrinking records and gives no Task verdict.

### Hypotheses and the mixed integral

The fixed degree coefficient bound at measure at most $\log 2$ gives finiteness and forces $d\to\infty$.
Strict decrease rules out an integer factor of smaller degree and positive measure, so $P$ is irreducible.
Below the thresholds in C933 v35, $P$ is reciprocal and its roots are distinct algebraic units.
Positive measure and irreducibility exclude torsion, so inverse pairing gives even degree and constant term one.
If $B=\mathbb Q(\alpha^k)$ were proper in $\mathbb Q(\alpha)$, the norm $\gamma=N_{\mathbb Q(\alpha)/B}\alpha$ would have degree below $d$.
Equal moduli in each fiber give $m(\gamma)=\mu/[B:\mathbb Q(\gamma)]$ for the measure of its minimal polynomial.
This contradicts strict decrease even for multiplicity one.
These are the hypotheses for the fixed penalty and determinant estimates.

For each zero $\lambda$ of $H$, the mass $\omega_\lambda$ contributes $\log M_\alpha+\log|1-\bar v_\alpha v_\lambda|$ to the mean of the log modulus of the factor at $\alpha$.
Interior evaluation damps the Fourier series absolutely, including for a boundary $\alpha$.
A boundary $\lambda$ gives direct evaluation away from the zeros of $P$ by the condition on $H$.
The absolute convolution integral against $p_R$ and $\sigma_H$ is bounded by $l(R+1)\|\kappa\|_1$.
Thus the pairing uses the pointwise majorant and subtracts exactly $lA_R$.
For two points in the closed disk the squared distance comparison has excess $(1-|\alpha|^2)(1-|\lambda|^2)$.
Reflecting both exterior points scales their distance by the reciprocal of the product of their moduli, and a mixed pair gives equality.
Summing gives (8) with $d\log|\operatorname{lc}(H)|$ included and equality for a constant.
The complex resultant can have modulus below one.

### Active evaluations and the maximum

All incidence sets use the same finite Galois field $K$ and the same full group $\Gamma$.
The indicator of $\sigma\in B_\alpha$ is the indicator of $\sigma^{-1}\alpha\in S$.
Left translation and transitivity give equal column counts, while each embedding contributes $n$ active roots, so $dr=Nn$.
Restriction from a larger splitting field repeats every embedding equally and preserves the conditional means for repeated parameters.
No invariance of $S$ or independence of the indicators is needed.

At the inactive roots the distinct monic factors divide $F$ jointly, and monic division keeps $Y$ integral.
At the active roots both factors are nonzero, so the two absolute norms give $C_F=X_S+\mathcal R(Y)\ge X_S\ge0$.
This includes the empty complement when $n=d$.
The hypothesis $n>0$ ensures $r>0$ and excludes numerators divisible by $P$.
Removing $X^h$ preserves the sets, the circle modulus and the averaged logarithm since the selected root product is a unit.

In the sum defining $H_j$, a term survives at $\alpha$ exactly when its set lies in $B_\alpha$.
Equal cardinalities and the use of distinct sets leave exactly one nonzero term even when several roots have identical incidence sets.
Reindexing the surviving evaluations by $\alpha=\sigma x$ gives $jdr(C_F-\mathbb E_\sigma\log b_\sigma)$ for the log absolute resultant.
The degree bound $jrs$ and $A_R\ge0$ therefore cost at most $(s/d)A_R$ after normalization.
The triangle inequality gives the pointwise maximum of the conditional means, with an additive $\log|\mathcal B|/(jr)$.
The finitely many log moduli are integrable against the bounded density, and only this scalar error needs to tend to zero at fixed data.
Subtracting $\int p_R\log|P|\,d\nu$ adds $A_R+\beta_R$, giving the sign in (1).
For $s=0$ every set is $\Gamma$ and (1) is exact.
With $b_\sigma=1$, each conditional mean is bounded above by the full mean of the positive parts divided by $\rho$, giving (2).

### Weight losses and the critical length

The two groups in the decomposition of $a$ each use a normalized analytic sum of real part at least $1/2$ and value one at zero when nonempty.
The principal square root has mean real part one on inner circles, so Fatou bounds each half moment by $\sqrt2$.
The exterior constant and subadditivity give $1+2\sqrt2\le4$ in (9).
The fourth root inequality and Jensen then give (10), including the density one bound $2\log5$.

For finite $L$ every $b_\sigma$ in the proof is finite, $V_\sigma\ge b_\sigma^{-2}$ and $\int V_\sigma\,d\nu=1$.
Cauchy–Schwarz bounds the squared weighted modulus by $(1+|a|^2)b_\sigma^2V_\sigma$.
Jensen on each support bounds the maximum of the means of $\log V_\sigma$ by $\log(\mathbb E_\sigma V_\sigma/\rho)$ pointwise.
Jensen against the probability $p_R\,d\nu$ then costs at most $\log((R+1)/\rho)$ before division by two.
This accounts for exactly $\tfrac12\log(d/n)$ and leaves an absolute error bounded by $2\log(1+4(R+1))+\tfrac12\log(R+1)$.
A common weight gives $T_R\le(R+1)t$.
For separate weights positivity of the losses gives $T_R\le(R+1)\mathbb E_\sigma t_\sigma/\rho$.
Infinite $L$ satisfies the lower bounds directly.

With $q=s/d$, the expression in (1) beyond $C_F$ at unit normalizations is
$$
2\mathcal E(h_R)+(R-q)\delta_R-(1+q)\mu
=2X_R-(R+q)\delta_R-(1+q)\mu .
$$
For $q\le C$ and $R=C+2$, the two nonnegative terms on the left dominate $(2/R)X_R$, giving the asserted lower bound for $I(f)$.
The moving penalty uses the estimates for $P$ in C933 v226 independently of the optimization over integer numerators there.
At $R=\varepsilon Z/\mu$, the bounds $\varepsilon\le R/R_0\ll\varepsilon\Lambda$ place both $R$ and $R/2$ in the interval of (11) there.
Concavity gives $R\delta_R\le2(X_R-X_{R/2})=O(\varepsilon^2 Z)$.
Throughout $0\le q\le2Z/\mu$ the multiplier $1+q/R$ is at most $1+2/\varepsilon$.
Also $(1+R)t\le C(\mu+\varepsilon Z)$ and $\log(2+R)=O(\Lambda)=o(\varepsilon Z)$ since $\mu^{-1}\ll G^3$ and $Z\ge G$.
This proves (4) even at zero loss or span below $d$, with the support cost explicit and the remaining constant depending only on $C$.
The stated necessary span follows on rearranging, and it holds directly above the specified range.

### Omitted roots and the field assertion

In the ordered discriminant sum each first root is selected with probability $n/d$.
Each pair from a selected root to an omitted root contributes once to the cross term, so the normalized internal sum in (12) is $d^{-1}\log\Delta(P)-X_S$.
The squared Vandermonde bound and $\mathbb E_\sigma m(D^\sigma)=n\mu/d$ give $X_S\ge x-E(P)-2(n-1)\mu/d$ for $x=\log(d/n)$, including $n=1$.
For $s\le d$ under the common weight assumptions, (4) forces $x/2-X_S\ge(1-o(1))Z$.
Its upper bounds $x/2$ and $E(P)-x/2+2\mu$ give the interval in (5) separately and the factor two in the bound for $E(P)$ by addition.

Division uses the original integral $F$.
Fixing the coefficients of $J$ cancels $PJ$ exactly, leaving $W=U^g-U$ of degree below $d$ whenever nonzero.
A nonzero $W$ must survive somewhere, and every root where both remainders vanish is inactive for $W$.
The previous estimates apply to its own support over the full group, even for a monomial.
For $W=0$ both bounds in (6) hold directly with $n_g=0$.

Right translation $\sigma\mapsto\sigma g$ permutes the embeddings and yields $I(W/P)\le2I(f)+\log2$, proving the first comparison by the fixed penalty bound.
The proof of (3) allows target zero with the entire term from (10) removed.
For the original target $a$ and one common $w$, the two terms in $f^{\sigma g}-f^\sigma$ share the same target and integration weight.
Writing $u_\sigma$ for the original weighted squared error, the new squared error plus one is at most $2(1+u_{\sigma g})(1+u_\sigma)$.
Thus $L_g\le2L+\tfrac12\log2$ uniformly, a comparison that would require additional control for separate weights.
For nonzero $W$, (4) gives $\tfrac12\log(d/n_g)\ge Z-2\mu-O_C(\varepsilon Z)-L_g$.
The same proof of (5) now applies simultaneously to all such $W$.
Under the deficit hypothesis in (7) this excludes every nonzero difference eventually, independently of the size of the group.
Since $K$ remains a finite splitting field over $\mathbb Q(J)$, the fixed field is exactly $\mathbb Q(J)$.
The containment allows arbitrary degrees of the integral correction $J$, including $J=0$, and permits $\mathbb Q(J)=K$.

### Comparisons and evidence

For a single moving pole the internal discriminant is one, $Y=1$ and $I(f)\le\log2$ by the linear factor mean.
With $R=2$ and $b_\sigma=1$, the integral of the full embedding average would be at most $3\log2$ while $\beta_2\gg G$ forces the proposed lower bound to diverge along the hypothetical sequence.
For the given pair $(F,P)$ the finite maxima are one and the height is $\mu+I(f)$.
The product bounding $|f^\sigma|$ is at least one, so ordinary arclength and Jensen yield $I(f)\le\mathbb E_\sigma t_\sigma+2\log5+L$.
There are at least $n/2$ inverse pairs of actual poles.
On the selection in C904 v310, bounded height and $n\to\infty$ violate both alternatives of (2) there.
For $n\ge d^\delta$ with fixed $\delta>0$ and $I(f)=o(\log\log d)$, the left sides grow at least proportionally to $\log d$ while both right sides are $(\log d)^{o(1)}$.
The estimates (1)–(7) in v333 apply on the full shrinking sequence.
The final proposed inequality would contradict the lower bound for $x/2-X_S$ applied to nonzero differences.
Its validity and the construction of an integral numerator with the required common weight and small error remain open here.

I checked the fixed input scope of [R1890](Yin_R_G1890_v1.md#finding) for records, [R2517](Yin_R_G2517_v1.md#finding) for the majorant and [R2806](Yin_R_G2806_v1.md#finding) for the determinant comparison.
I also checked the discriminant comparison against [R2811](Yin_R_G2811_v1.md#finding) and the selected pole estimate against [R2866](Yin_R_G2866_v1.md#finding).
I found the cited source evidence sufficient at the interfaces below.
I used the recorded editions and inspected statements, without a new audit of external proofs or the full proofs of earlier Claims.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C904 v333 statement](../../claims/Yin_C_G0904_v333.md#statement) | I checked all hypotheses, normalizations, variable data and quantifiers in (1)–(7). |
| [Finding](#finding) | [C904 v333 origin](../../claims/Yin_C_G0904_v333.md#origin) | I checked the change from prescribed values on the orbit to an integral numerator with nonempty support. |
| [Finding](#finding) | [C904 v333 mixed](../../claims/Yin_C_G0904_v333.md#mixed) | I checked (8) for complex coefficients, including the leading term, boundary atoms and constants. |
| [Finding](#finding) | [C904 v333 products](../../claims/Yin_C_G0904_v333.md#products) | I checked inactive roots, norms, incidence sets, the power sum and the maximum in (1)–(2). |
| [Finding](#finding) | [C904 v333 weights](../../claims/Yin_C_G0904_v333.md#weights) | I checked (9)–(10), the two Jensen estimates and both weight regimes in (3). |
| [Finding](#finding) | [C904 v333 scale](../../claims/Yin_C_G0904_v333.md#scale) | I checked the signs in (11), the two penalty choices, (4) and the span consequence. |
| [Finding](#finding) | [C904 v333 deficit](../../claims/Yin_C_G0904_v333.md#deficit) | I checked (12)–(13), the endpoints and both uses of the cross term in (5). |
| [Finding](#finding) | [C904 v333 field](../../claims/Yin_C_G0904_v333.md#field) | I checked (6)–(7) for every automorphism fixing the quotient, including zero differences. |
| [Finding](#finding) | [C904 v333 limits](../../claims/Yin_C_G0904_v333.md#limits) | I checked the moving pole, the height comparisons and the conditional final implication. |
| [Finding](#finding) | [C933 v35 records](../../claims/Yin_C_G0933_v35.md#records) | I checked the minimum in (9), the reciprocal unit hypotheses and the norm descent for powers. |
| [Finding](#finding) | [C933 v212 statement](../../claims/Yin_C_G0933_v212.md#statement) | I matched the energy, continuous majorant, density cap and signed parameter in (1)–(4). |
| [Finding](#finding) | [C933 v212 mixed](../../claims/Yin_C_G0933_v212.md#mixed) | I checked the pairing up to the log resultant and the scope of the integral input in (5). |
| [Finding](#finding) | [C933 v212 derivative](../../claims/Yin_C_G0933_v212.md#derivative) | I checked the derivative and secant inequalities for positive penalties. |
| [Finding](#finding) | [C933 v212 records](../../claims/Yin_C_G0933_v212.md#records) | I checked the hypotheses for (7) at fixed penalties greater than one. |
| [Finding](#finding) | [C933 v210 determinants](../../claims/Yin_C_G0933_v210.md#determinants) | I checked the linear factor expansion with reflected Poisson measures and leading coefficient. |
| [Finding](#finding) | [C345 v1020 energy](../../claims/Yin_C_G0345_v1020.md#energy) | I checked the distance inequality in all three configurations for the two root lists. |
| [Finding](#finding) | [C904 v313 places](../../claims/Yin_C_G0904_v313.md#places) | I checked equal extension counts and (7) for the given pair before cancellation. |
| [Finding](#finding) | [C904 v331 subset](../../claims/Yin_C_G0904_v331.md#subset) | I checked the subset norms, inclusion probability, mean measure and ordered discriminant sum. |
| [Finding](#finding) | [C904 v331 circle](../../claims/Yin_C_G0904_v331.md#circle) | I checked the normalized fractions with positive real part for the two groups of roots. |
| [Finding](#finding) | [C933 v198 density](../../claims/Yin_C_G0933_v198.md#density) | I checked the analytic square root argument and radial passage for the half moment. |
| [Finding](#finding) | [C933 v226 lower](../../claims/Yin_C_G0933_v226.md#lower) | I checked the earlier integral resultant requirement as context for the complex estimate. |
| [Finding](#finding) | [C933 v226 records](../../claims/Yin_C_G0933_v226.md#records) | I checked the Gram lengths, rounding and growth estimates in (3) used for the record polynomial. |
| [Finding](#finding) | [C933 v226 lengths](../../claims/Yin_C_G0933_v226.md#lengths) | I checked the uniform interval and relative error of (11) at both moving penalties. |
| [Finding](#finding) | [C933 v226 rate](../../claims/Yin_C_G0933_v226.md#rate) | I checked the choice of penalty and the applicability of the lower estimate argument down to zero span. |
| [Finding](#finding) | [C933 v230 records](../../claims/Yin_C_G0933_v230.md#records) | I checked the comparison with the first inequality of (4) for the discriminant of the full orbit. |
| [Finding](#finding) | [C904 v310 statement](../../claims/Yin_C_G0904_v310.md#statement) | I checked the selection in (1), the allowed poles and both height alternatives in (2). |
| [Finding](#finding) | [C904 v310 conclusion](../../claims/Yin_C_G0904_v310.md#conclusion) | I checked the single moving pole example and its pair height. |
| [Finding](#finding) | [C904 v332 reflection](../../claims/Yin_C_G0904_v332.md#reflection) | I checked the prescribed reflected evaluations as context for the change of hypotheses. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | I checked natural logarithms, probability measure and the leading coefficient in Den09, arXiv 0905.0604v1, Section 1. |
| [Finding](#finding) | [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked boundary integrability in Hay59, TIFR edition, Part I, Section 1.2, (1.2), after removing any power at zero. |
| [Finding](#finding) | [JT26 U001](../literature/JT26/Yin_U001.md#polynomial-conventions) | I checked the complex resultant with monic first entry in JT26, arXiv 2610.33631v1, Section 2. |
| [Finding](#finding) | [Mil22](../literature/Mil22/readme.md#finite-splitting-field) | I checked transitivity, embedding counts and the intermediate fixed field in Mil22, Kea Books, Propositions 2.7 and 3.2, Theorem 3.10 and Remark 3.14. |
| [Finding](#finding) | [Smy08 U003](../literature/Smy08/Yin_U003.md#smy08-discriminant-separation) | I checked the squared product and Vandermonde bound in Smy08, arXiv math/0701397v2, Section 9, (33). |
