---
author: Yin
---

# Independent review of the dyadic obstruction to trace factor descent

<a id="finding"></a>
## Some dyadic resultant differs from one

At 2026-12-29T02:55 UTC I found the full [statement and argument of C964 v3](../../claims/Yin_C_G0964_v3.md#statement) valid.
For each \(q=2^r\) with \(r\ge6\), even \(k\ge4\) and integer \(1\le b<q/2\), there exists \(1\le a<r\) with \(R_a\ne1\), so the selected \(Q\) cannot be rational.
I reviewed the text before assessment with SHA-256 `BB63A8B25D6A4CA0318FB0C30EE78531373A7445EE03D83D22A125F6B09C5761`.
I was a separate agent for Yin with no role in developing the argument.
I formed and reported my initial findings from v3, the mathematical text of v1 and the individual root construction in v2 before consulting any assessments, reviews or source inspections.
I received no development discussion, author defenses or prior verdict.

### The factor and the necessary resultants

The endpoint \(b=q/2-1\) gives \(4s\le q^2/2-q<q^3-2\le d\), and \(A(U)=U^sB(1/U)\) identifies the two formulas for \(F\).
The trace polynomial in v1 has \(q^{k-1}\) distinct roots in \(\mathbb F_{q^k}\), including both omitted points because \(k\) is even.
Translation by one on the remaining elements induces inversion on the selected set, and squaring preserves that set.
Its elements are nonzero and different from one, so inversion is fixed point free.
The reduction \(X^D+1\) is squarefree, and invertibility of the complementary factor modulo \(Q_0\) determines the two degree-bounded corrections uniquely at every precision.
Normalized reversal preserves the reductions and evaluation at one forces the lifted \(Q\) to have constant one.

Under rationality, monic division gives a rational complement and both factors are integral by the monic form of Gauss's lemma.
For \(n=2^a\), the divisibility \(2n\mid q\) and the evenness of \(n\) make the product of \(F(\zeta)\) over \(\zeta^n=-1\) equal to the value of \(1+X^n\) at \(-1\), namely two.
Swapping the resultant arguments contributes no sign.
The product for \(Q\) is a positive integer since the roots come in nonreal conjugate pairs and the full product is nonzero.
Modulo two, \(1+X^n=(1+X)^n\) and \(Q_0(1)\ne0\), so this integer is odd and must equal one at every level.

### Power sums and precision

The quotient by a monic polynomial in v2 gives a complete ring finite free over \(\mathbb Z_2\) with residue field \(\mathbb F_{q^k}\).
The derivative is a unit at every simple residue root, determining each successive digit, and distinct residue roots have unit differences.
This justifies the root products for \(Q\), the roots of unity and the reciprocal polynomial of the auxiliary lift \(H\).
In the reversed trace identity only indices zero and one contribute below degree \(q^2-1\), since \(q^{k-1}>q^2-1\).
Their sum agrees modulo two with \((1-X^M)/(1-X)^{q+1}\) to this order.
The prescribed coefficients therefore leave the degree \(d\) and the simple reduction intact.
At \(j=e2^{p-1}>0\) the negative logarithmic derivative multiplied by \(X\) uses only coefficients through \(j\) and gives \(M\mathbf1_{M\mid j}-(q+1)\).
Successive squaring gives the congruence of the lifted powers modulo \(2^p\), and the squaring permutation removes the extra power of two in \(j\).
Since \(M\) is odd and \(2^p\mid q\), this is the required sum over \(\mu_M\setminus\{1\}\).
Inversion handles negative exponents and the difference \(q^{k-1}-q\) handles zero.

The equation for \(-u_t\) and the even nonconstant coefficients of \(B\) give (3), with the error from \(u_t^{q^k}\) divisible by \(2^{rk+1}\).
The factors \(1+t^n\) are units whose product telescopes to one under squaring.
The logarithm identities converge on \(1+2\mathcal O\) by total degree, and \(v_2(x_t-1)\ge a+1\).
After cancellation of the linear term, every term of the error has valuation at least \(2a+1\), including at \(a=1\).
Inversion divides the argument of the first logarithm by \(x_t\) and replaces the coefficient of \(\log x_t\) by \(1-c(t^n)\) while changing the sign of that logarithm.
Thus each pair gives twice the same error, leaving precision \(a+2\) after division by \(nM\).
The replacement of \(\log(u_t/t)\) using (3) has precision \(r+2\), and \(t\mapsto t^n\) permutes \(T\), proving (4).

I checked the four lists of weights using \(\ell-v_2(\ell)\).
For each retained weight, \(1\le p=h-v_2(w_\ell)\le6\le r\) and \(\ell\le2^{v_2(w_\ell)}\).
The largest absolute exponent is at most \(P\ell b\), so its product with \(2^{p-1}\) is at most \(2qb\le q^2-2q\), strictly within (2).
The Laurent polynomial vanishes at one, and averaging keeps only multiples of \(M\).
For \(M\nmid m\), the interval \([1-Pm,Pm]\) contains a symmetric set of such multiples since \(P\) is prime to \(M\).
The signs \(-(-1)^i\) at \(iM\) sum to \(-\sigma_a(m)\) since \(P\) is even and \(M\) odd.
For \(M\mid m\) the function vanishes on the whole group.
The outer minus sign and \(\sum_\ell w_\ell=-\log(-1)=0\) give (5) with the stated subtraction.

### The contradiction at all product lengths

Counting whole blocks and the last partial block proves (6).
For \(\ell=1,2,4\) the shift in the floor is less than \(\ell/(2n)\le\gcd(\ell,n)/n\), including \(\ell=4,n=2\).
At precision three the adjacent sums have the same parity.
Even \(b\) would therefore have all digits from position one through \(r-1\) equal to the zero top digit, contradicting positivity.
Odd \(b\) forces \(4\mid b+1\) at \(a=1\).
At precision four only \(3j=M\) can give an extra contribution from \(\ell=3\).
The equation at \(a=3\) excludes that event, and the equation at \(a=2\) then forces \(S_1=(b+1)/2\) to be divisible by four.

For \(a\ge4\), the divisibilities of \(S_a,S_{a-1},S_{a-2}\) remove the three powers of two at precision five.
At \(a=r-1\), the only possible crossing at \(3j=M\) is excluded, and above \(M\) both floors equal two because \(3j\le3n-3\).
In (9), each complete block contributes one odd threshold since \(2^a\) is four or two modulo six according to the parity of \(a\).
The last partial block contributes exactly the indicator in (9).
The top level gives \(3b<q\), hence \(3b<M\) after excluding equality, so (8) applies throughout.
For \(b\ge16\) both \(i=\lfloor\log_2 b\rfloor\) and \(i+1\) lie in the available range.
The upper level forces odd \(i\) and \(b<4\cdot2^i/3\), whereas the lower level forces \(b\ge4\cdot2^i/3\).
Of the remaining lengths congruent to seven modulo eight, \(15\) fails at \(a=4\).
For \(b=7\), even at \(r=6\) the level \(a=5\) exists and \(56<M\).
At precision seven the negative signs for \(\ell=5,6,8\) occur once, twice and four times respectively, each contributing \(64\bmod128\).
This gives \(W_5\equiv64\bmod128\), contradicting simultaneous equality of all resultants to one.
The proof uses only the implication from equality to vanishing of the logarithm.

### Inputs and limits

I checked the relevant v1 interfaces directly and then compared them with its selected review.
The [Stacks Project, Section 59.32, item (f)](../../literature/pdf/The26b/03QD--20261117.html) identifies the coprime lifting statement used in C345 v216, and the local proofs supply uniqueness and the simple lifts over \(\mathcal O\).
I reused the recorded inspection of Conrad's Theorem 2.1 for monic rational factors without reopening the original proof.
I found the source evidence adequate at these scopes.
The power sum comparison is proved afresh in v3, independently of the size condition for the single test at one in v2.
I did not audit the v2 recurrence or finite computations, the other v1 estimates, or the development history.
The choice \(k=q^2,\ b=\lfloor q/r\rfloor\) is admissible throughout this range, and positive \(b=o(q)\) is eventually admissible for every allowed even \(k\).
The obstruction concerns this parent and selection only and gives no completion finding for Lehmer's problem.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Scope](../../claims/Yin_C_G0964_v3.md#origin) | Family excluded by the dyadic tests and limits for other parents and selections. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0964_v3.md#statement) | All stated parameters, (1), the rationality implication, the explicit sequence and eventual range. |
| [Finding](#finding) | [Power sums](../../claims/Yin_C_G0964_v3.md#moments) | Reversal, choice of lift, differentiation and (2) for every signed exponent and allowed precision. |
| [Finding](#finding) | [Logarithms](../../claims/Yin_C_G0964_v3.md#linear) | Root approximation, inverse pairs, (3)–(5), all retained weights and both cases of the average. |
| [Finding](#finding) | [Digits](../../claims/Yin_C_G0964_v3.md#digits) | Floor stability, (6), parity, the possible multiple of \(M\) and (7). |
| [Finding](#finding) | [Final levels](../../claims/Yin_C_G0964_v3.md#high) | (8)–(9), the top level, adjacent levels and both short lengths including \(r=6\). |
| [Finding](#finding) | [Trace selection](../../claims/Yin_C_G0964_v1.md#statement) | Parameters, parent, residue selection, local factor and explicit sequence. |
| [Finding](#finding) | [Trace identity](../../claims/Yin_C_G0964_v1.md#lift) | Kernel, symmetries, (4), squarefree reduction and reciprocal monic lifting. |
| [Finding](#finding) | [Integral factors](../../claims/Yin_C_G0964_v1.md#integers) | Rational descent implies integrality of both factors and oddness at one. |
| [Finding](#finding) | [Individual lifts](../../claims/Yin_C_G0964_v2.md#roots) | Complete ring, simple roots, unit differences, root approximation and logarithm identities. |
| [Finding](#finding) | [Single test](../../claims/Yin_C_G0964_v2.md#statement) | Comparison only with the hypotheses of (1) for the test at one. |
| [Finding](#finding) | [Earlier moment comparison](../../claims/Yin_C_G0964_v2.md#moments) | Range and sets in (4) compared with the separate proof of (2) in v3. |
| [Finding](#finding) | [Coprime lifts](../../claims/Yin_C_G0345_v216.md#lifts) | Degree-bounded corrections, Hensel attribution and normalized reversal only. |
| [Finding](#finding) | [Conrad](../literature/Con26d/Yin_U001.md#con26d-u001) | Recorded Theorem 2.1, pp. 2–3, for a monic integer polynomial with monic rational factors. |
| [Finding](#finding) | [Earlier review](Yin_R_G2560_v1.md#finding) | Coverage of the v1 selection, lifting and rational integrality interfaces. |
| [Finding](#finding) | [Common question](../../tasks/Yin_T_G0002_v1.md#contract) | Scope of the unrestricted question compared with exclusion of this one construction. |
