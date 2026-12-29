---
author: Yin
---

# Independent review of simultaneous dyadic congruences for the trace factor

<a id="finding"></a>
## One set works for every even extension degree at least four

At 2026-12-29T03:13 UTC I found the full [statement and proof of C964 v7](../../claims/Yin_C_G0964_v7.md#statement) valid at SHA-256 `6099660B5A994967B72511974A3942748E4958D8F8211FC30FEE6C68BF80EB76`.
I was a separate reviewing agent for Yin with no role in developing the argument.
I formed and reported my first findings from the unassessed text and the mathematics in v1, v2 and v3 before consulting their decisions, reviews or source inspections.
I received no proof development discussion, author defense or prior verdict.

For each integer \(r\) with \(n=\lfloor r/22\rfloor\ge32\), the construction gives one set of \(8n\,2^{12n}\) distinct positive exponents at most \(2^{19n}\), all of valuation \(H=2n\).
The choices use only \(r\) and its derived parameters, so both congruences hold with that same set for every even \(k\ge4\).
The range \(1\le b<r+H\) includes all the original levels, and \(H+1\) eventually exceeds every fixed precision at one.

### The lift, conditional bounds and tests

The ratio \(2^{19n}/q\) is at most \(2^{-3n}\), and \(4s\le4\cdot2^{38n}<2^{66n}-2\le q^{k-1}-2\).
Writing \(A(U)=U^sB(1/U)\) gives the monic reciprocal parent of v1 with simple reduction \(X^D+1\).
Its trace set, inverse pairs and full residue period are unchanged.
Coprimality determines the two degree-bounded corrections uniquely at each precision, and normalized reversal gives the same lift with \(Q(0)=1\) since \(Q(1)\) is a unit.
Under rationality, monic division supplies the rational complement, so both factors are integral.
The norm argument still uses full divisibility modulo two by way of \(\overline F=X^D+1\).
It forces each torsion root to have \(D\)-th power \(1\) or \(-1\), and the \(q\)-th power map is injective for each sign.
Each polynomial \(\pm A(U)+U^sB(U)\) has degree \(2s\), leaving at least \(d-4s>0\) nontorsion roots of a descended \(Q\), where \(d=q^{k-1}-2\).
The norm estimate for their irreducible factors gives \(m(Q)\ge(d-4s)\log(2)/(2D)\).
The disjoint zero sets keep the multiplication determinant nonzero, and the factorwise bound gives \((D-2qs)m(Q)\le d\,\#J\log 3\).
Since \(D-2qs>D/2\) and \(qd<D\), this proves the strict upper estimate as well.

At each tested level, \(2^{b+1}\) divides \(qj\) and \(q^k\).
The product of \(F(\zeta)\) over \(\zeta^{2^b}=-1\) is two by evaluation at \(-1\), with no sign from reversing the resultant.
Under descent the corresponding product for \(Q\) is a positive integer by conjugate pairing and is odd by \(Q_0(1)\ne0\), hence equals one.
Likewise the odd \(Q(1)\) would divide \(F(1)=2(-1)^{\#J}\).

### Precision and the digit formula

With \(q'=q2^H\), passing from \(u_t^{q'}\) to \(t^{q'}\) in the reciprocal quotient gains an extra digit from its even nonconstant coefficients.
The other error has precision \(rk+1\ge r+H+2\).
The factors \(1+t^{2^b}\) are units with product one by squaring.
For \(x_t=(u_t/t)^{2^b}\) the valuation of \(x_t-1\) is at least \(b+1\).
The logarithmic error after subtracting the linear multiple of \(\log x_t\) has valuation at least \(2b+1\).
Inversion replaces \(x_t\) by its inverse and the multiplier by its complement, so the two errors agree in every distinct inverse pair.
After division by \(2^b(q-1)\) this leaves precision \(b+2\), including \(b=1\).

For positive \(e\), the coefficient of degree \(e2^{p-1}<q^2-1\) in \(-XH'(X)/H(X)\) for the auxiliary lift \(H(X)\) of v3 is \(M\mathbf1_{M\mid e}-(q+1)\).
It gives the power sum of exponent \(e\) modulo \(2^p\), since \(M=q-1\) is odd and repeated squaring supplies \(p\) digits and permutes the trace set.
Subtracting the sum on \(\mu_M\setminus\{1\}\) leaves \(-q\), also for negative \(e\) by inversion and at zero since \(p\le r(k-1)\).
This difference cancels against the sum of coefficients of each Laurent polynomial vanishing at one, even for \(p>r\).
With \(v=v_2(2c_\ell)\) and \(p=b+2-v>0\), we have \(p\le r+H\) and \(\ell\le2^v\).
Thus the exponent bound after scaling is \(2qB_0<q^2-1\).

The lower bound \(\ell-1-\log_2\ell\) for \(v_2(c_\ell)\) exceeds \(22n+21\) at \(2L\) and \(24n+21\) at \(3L\) already for \(n=32\), with both margins increasing thereafter.
Every retained \(\ell\) in the logarithm satisfies \(\ell j<3LB_0<M\).
With \(P=q'/2^b\) even, the support from \(1-P\ell j/2^H\) through \(P\ell j/2^H\) contains symmetric multiples of \(M\) with alternating signs starting at \(-1\) at zero.
The shift in the floor is \(\ell j/(2^bM)<2^{-b}\).
After the sign of the logarithm and subtraction of the zero sum of the weights \(2c_\ell\), this gives \(-4S_b\) in (3).
The normalized product is one modulo four, so (4) indeed gives precision \(2b+2\) for \(R_b-1\).

### Constructing and moving the pairs

The first \(4n-1\) odd choices force the last congruence class to be odd, with spacing \(2^{A-K}\).
In units of \(2^A/L\), the two types of centers have opposite parities.
Equality of two \(y\)-centers would force the earlier \(x\)-center to lie at least \(2^{A+1}\) below the later one, exceeding the earlier offset.
Since \(4L^2<2^n\) holds at \(n=32\) and its margin increases, \(2L\Delta<2^A/L\).
The neighborhoods are positive and disjoint, and the nonintegral centers \(x_a\) give exactly \(\Delta/2^{H+1}=2^K\) choices on each side.
Reflection preserves valuation \(H<A\), and the bijection prevents collisions after any subset of moves.
The largest offset including \(\Delta\) is less than \(2^{18n+1}\), which is smaller than \(2^{m+1}/(2L-1)-x_m=2^m/(L(2L-1))\).
This also excludes all digits above \(m\) for \(\ell<2L\), and \(\ell<3L\) gives no digit at \(b\ge r\).
The two tail estimates therefore cover the entire upper range.

For \(b\ge A\), the product \(\ell j\) cannot cross a multiple of \(2^b\) unless the corresponding center multiplied by \(\ell\) is such a multiple, by the separation \(2^A/L>\ell\Delta\) for \(\ell<2L\).
The two scaled numerators are coprime to \(L\), leaving only \(\ell=L\).
The second multiplied center has valuation exactly \(A\).
For \(b>A\) only the first entry can change a digit, giving respectively \(+1,-1,0\) at \(b=a\), below \(a\), and above \(a\).
Within each initial group the retained digits agree componentwise for all \(2^K\) pairs, so \(2^K\) divides \(S_b\).
Every change in \(S_b\) preserves this divisibility since \(c_L=2^K/L\) and the tail vanishes modulo \(2^r\).
The chosen residue needs fewer than \(2^{a-K}\le2^{7n}\) moves and cancels \(S_a\) modulo \(2^a\) while preserving the higher levels.

For \(b<A\) the two opposite residues give the three stated digit sums according as \(H+v_2(\ell)\) is below, equal to or above \(b\).
They are independent of the pair, which suffices up to \(K\).
For \(\ell<2L\) this valuation is at most \(H+\log_2(2L)<K\), so the coefficient sum cancels modulo \(2^r\) throughout \(K<b<A\).
The weighted sum below \(A\) is a sum of contributions \(2^A\) times the weights with valuation of \(\ell j\) below \(A\).
All excluded weights are divisible by \(2^r\), so this part vanishes modulo \(2^{2A}\).
The full sum converges independently of order by the bound \(b+v_2(c_\ell)\) and equals \(-2^{A+K}\sum_a P_a\), also zero at that precision.
The solved upper levels and the tail leave \(2^A S_A\) divisible by \(2^{2A}\), as required.

### The value at one and limits

At weight \(m'\) in v2 the support bound \(m'B_0q\) follows by adding the subset exponents, irrespective of gaps in \(J\).
The inequality \(2^HB_0q=2^{21n}q<q^2-1\) permits the moment comparison at \(h=H+1\le r\), and the surviving weights satisfy \(m'B_0<q-1\).
Thus the constant term formula applies separately at this precision for every \(r\).

For (8), whenever \(N\ge0\), \(N+\#I\) is divisible by \(2^H\).
In the binomial addition formula the terms with positive lower index \(e\) lose at most \(v_2(e)\le w\) digits since \(e\binom{N+\#I}{e}=(N+\#I)\binom{N+\#I-1}{e-1}\).
Parity is preserved, the empty choice contributes nothing and each proper nonempty choice with \(N\ge0\) reduces to zero.
The full choice contributes \((-1)^s\binom{-1}{s-1}=-1\), also when \(s=1\).
The minimum of \(s-v_2(s)-w\) for \(1\le s\le5\) is one, and \(s(s-1)\le2^{s-1}\) proves the same lower bound thereafter.
Hence the logarithmic weights restore precision \(H+1\), including when (8) supplies only integrality.
The series converges coefficientwise with a uniform lower bound \(s-v_2(s)\) tending to infinity.
The constant term is consequently congruent to \(-\log V(1)=0\).
For the sign, the first-order difference vanishes at one, and after the moment comparison modulo two only exponent zero survives on \(\mu_M\).
Its coefficient is \(-1\) for every even \(j\), so the even size of \(J\) gives \(Q(1)\equiv1\bmod4\) and fixes the positive sign.

I matched the preassessment texts of v1, v2 and v3 to the hashes in their respective independent reviews and checked the cited arguments at the interfaces used here.
I used the recorded source inspections for the root formula and monic factor property without reopening the originals.
The lifting and norm calculations are supplied locally.
I did not inspect drafts or development history, reproduce the unrelated finite computations in v2, or review the exclusion argument for consecutive sets beyond the inputs identified below.
The congruences establish neither exact resultant equalities nor rational descent, and this finding does not decide Lehmer's problem.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Question](../../claims/Yin_C_G0964_v7.md#origin) | Simultaneous tests, fixed and increasing precision, and the change from consecutive exponents. |
| [Finding](#finding) | [Claim](../../claims/Yin_C_G0964_v7.md#statement) | All stated \(r\), a single \(J\) for every even \(k\ge4\), (1), the conditional bounds and necessity of exact equalities. |
| [Finding](#finding) | [Linear congruence](../../claims/Yin_C_G0964_v7.md#digits) | Equations (2)–(4), extra levels, discrepancy cancellation, tail bounds, averaging and logarithmic precision. |
| [Finding](#finding) | [Pairs](../../claims/Yin_C_G0964_v7.md#pairs) | Parity, separation, counts, both moving entries, the largest exponent and upper digits. |
| [Finding](#finding) | [Moves](../../claims/Yin_C_G0964_v7.md#moves) | Unique retained multiplier, all signs in (7), available moves and preservation of higher levels. |
| [Finding](#finding) | [Lower levels](../../claims/Yin_C_G0964_v7.md#lower) | All residue cases below \(A\), convergence, (5) and the missing level \(A\). |
| [Finding](#finding) | [Value at one](../../claims/Yin_C_G0964_v7.md#one) | Moment range for subsets, (8) for all products, logarithmic losses and the sign modulo four. |
| [Finding](#finding) | [Trace construction](../../claims/Yin_C_G0964_v1.md#statement) | Parameters, selection, comparison with consecutive exponents and the conditional estimates. |
| [Finding](#finding) | [Residue polynomial](../../claims/Yin_C_G0964_v1.md#lift) | Trace symmetries, formula (4), squarefree reduction and the unique reciprocal lift. |
| [Finding](#finding) | [Period](../../claims/Yin_C_G0964_v1.md#period) | Dependence of the full period only on the unchanged residue set. |
| [Finding](#finding) | [Integral factors](../../claims/Yin_C_G0964_v1.md#integers) | Monic rational division, integrality and oddness at one. |
| [Finding](#finding) | [Lower estimate](../../claims/Yin_C_G0964_v1.md#torsion) | Full reduction, norm estimate, both signs and the adapted degree count. |
| [Finding](#finding) | [Upper estimate](../../claims/Yin_C_G0964_v1.md#upper) | Disjoint zeros, multiplication determinant and bound with the actual factor count. |
| [Finding](#finding) | [Endpoint criterion](../../claims/Yin_C_G0964_v2.md#statement) | Hypotheses and conclusion of (1)–(2) for comparison at one. |
| [Finding](#finding) | [Individual lifts](../../claims/Yin_C_G0964_v2.md#roots) | Complete ring, simple roots, product formula and scalar logarithm criterion. |
| [Finding](#finding) | [Constant term](../../claims/Yin_C_G0964_v2.md#moments) | Signed moments, weight truncation, support for subsets and character average. |
| [Finding](#finding) | [Necessary resultants](../../claims/Yin_C_G0964_v3.md#statement) | Positive odd divisor argument extended to the extra levels. |
| [Finding](#finding) | [Power sums](../../claims/Yin_C_G0964_v3.md#moments) | Lifted reversed polynomial and the discrepancy for all signed exponents when \(p\) can exceed \(r\). |
| [Finding](#finding) | [First-order formula](../../claims/Yin_C_G0964_v3.md#linear) | Inversion pairs, (3)–(5), signs and extension to every retained weight. |
| [Finding](#finding) | [Common question](../../tasks/Yin_T_G0002_v1.md#contract) | Total measure and distinction from the full gap problem. |
| [Finding](#finding) | [Coprime lifts](../../claims/Yin_C_G0345_v216.md#lifts) | Correction at two and normalized reversal. |
| [Finding](#finding) | [Period norm](../../claims/Yin_C_G0345_v874.md#norm) | Squaring and taking a norm given full divisibility of the reduction. |
| [Finding](#finding) | [Smy08](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Recorded root product and total logarithmic measure, pp. 322–323. |
| [Finding](#finding) | [Conrad on monic factors](../literature/Con26d/Yin_U001.md#con26d-u001) | Recorded Theorem 2.1, pp. 2–3, for both monic rational factors. |
| [Finding](#finding) | [Conrad on simple roots](../literature/Con26e/Yin_U001.md#con26e-u001) | Comparison of the local correction with the unit-derivative case of Theorem 9.1, p. 18. |
| [Finding](#finding) | [Review of v1](Yin_R_G2560_v1.md#finding) | Input identity and coverage of the trace selection and conditional bounds. |
| [Finding](#finding) | [Review of v2](Yin_R_G2561_v1.md#finding) | Input identity and coverage of the root product and constant term reduction. |
| [Finding](#finding) | [Review of v3](Yin_R_G2562_v1.md#finding) | Input identity and coverage of the resultant necessity, moments and paired errors. |
