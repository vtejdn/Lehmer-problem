---
author: Yin
---

# Independent review of the absolute logarithmic means and aligned theta truncations

<a id="finding"></a>
## Growth for the full products and the limits of the factor conclusion

At 2026-12-15T05:49 UTC I found the full [G0345 v926 argument](../../claims/Yin_C_G0345_v926.md#statement) supported at its stated scope.
I verified the working file's SHA-256 before inspection as `8EF79A0D9BA6468FA494D5778AD681574E9B3C4882E5B4133ED78BC84F0411E7`, before any assessment append.
I was a separate reviewing agent for Yin, outside proof development and repair.
I received the fixed input, task scope and review instructions without collaborator dialogue, author defenses or prior verdicts on the candidate.
I worked through the statement, proof and necessary mathematical passages first.
Only after forming my own findings did I consult the dependency assessments and earlier reviews identified below and compare their coverage with the inputs used here.
I also checked the cited source comparisons.
There was no local `mathematics/erratum.md` at review time.

The total logarithmic measure in (17) diverges uniformly as the number of blocks tends to infinity, for either sign of the sum separately.
This excludes a shrinking sequence of those whole polynomials and of their full nontorsion parts in that limit.
The proof gives no lower bound of this order for an individual factor when the remaining nontorsion factors can carry the growth.
The argument uses the entire finite polynomial, including the two extra binomials.
The short Fourier sum estimates an integral with controlled error, while (16) determines every coefficient of the integer polynomial.
This review makes no assessment or completion decision and gives no proof-assistant verification.

### The two Fourier cutoffs and the denominator sum

In G0147 v130 the radial logarithm has real part with coefficients \(-r^d/(2d)\) at both frequencies \(\pm d\) for \(0<r<1\).
Square summability gives the boundary limit in \(L^2\), identified off the integers by the radial limit.
Thus the squared tail is exactly \(\tfrac12\sum_{d>M}d^{-2}\).
Every positive integer dilation followed by translation preserves the circle probability measure, including the half-period shift for a plus factor.
The full-circle replacement costs \(O(Bn/\sqrt M)\).
The displayed minimum in the geometric estimate integrates to \(1+\log n_i\), so \(M=n^2\) costs \(O_B(1)\) in replacement and \(O_B((\log n)^2)\) in the finite sum as \(n\to\infty\).
Each further factor or inverse costs at most \(\|f\|_1\) without any restriction on \(W\).

The first gap in the ordered lengths gives \(n/n_*\le A^{t-1}\le A^{B-1}\), also when no gap occurs.
Distinct residues give \(L/\gcd(L,r_i-r_*)>1\) for every other row.
Avoiding one prime from each such quotient rules out divisibility of \(h(r_i-r_*)\) by \(L\).
The harmonic sum over admissible integers loses at most a factor \(2^{B-1}\) by removal of the selected prime parts.
The sum lost in replacing \(1/h\) by \(\varphi(h)/h^2\) is at most \(Z(H)\sum_q q^{-2}\le 3Z(H)/4\) over primes \(q\), by summing first over admissible multiples.
This proves (5) uniformly even for varying excluded primes and includes the single row with \(L=1\).

### The arcs and the projected integral

With the smaller cutoff for the arcs (6), both \(H^2\sup I\) and \(MH\sup I\) tend to zero.
The first ensures disjointness by rational spacing on the circle, including the fraction \(0/1\).
Pullback gives \(d\delta/L\) on each lift, so the count of lifts cancels exactly.
For \(j=0\) the global error bound avoids any inverse power of \(r_i/L\).
For \(j\ge1\) the slope is at least \(j\), and covering the image interval by periods costs at most \((|I|+1/j)\|f-f_M\|_1\).
After summation the error from these terms is
\[
 O_B\big(n^{-1/4+3\rho/2}+n^{-1/4+\rho/2}\log(2n)\big)=o_B(1).
\]
Here \(\rho\le1/8\), independently of the period and lengths.

For \(h\nmid d\) and \(d\le M\), the second smallness condition keeps \(d(p/h+\delta)\) at distance at least \(1/(2h)\) from every integer.
For multiples \(d=\ell h\), the numerator phase changes the principal term \(i/(2\pi d\delta)\) by \(O(1)\) since \(r_i/L\le1\).
The identity \(-\Re(iw)=\Im w\) gives the sign in (8) with weight \(1/(2\pi h^2\delta\ell^2)\).
Discarding the nonmultiples and making this expansion for the multiples adds an integrated error of \(O_B(H^3|I|\log(2M))=O_B(n^{-1+7\rho/4}\log(2n))\).
No estimate here replaces the oscillating endpoint by a limit.

The test multiplier has modulus one.
In the \(w\) term of \((w-\bar w)/(2i)\) the selected endpoint contributes \(-c_*J/(4\pi i h^2)\), since \(M\ge H\).
All other first harmonics of this sign vanish by the character sum over the lifts, including ties in length.
The conjugate terms and constants have shifted frequencies of modulus at least \(hn_*\).
For the other positive endpoints the modulus is at least \(hn_*\) when \(i\le t,\ \ell\ge2\), and at least \(hn_*/2\) when \(i>t,\ \ell\le A/2\).
Integration by parts in (10) costs at most \(2n/(2\pi|\lambda|)\) from the endpoints and variation together.
Summability and \(n/n_*\ll_B1\) thus give \(O_B(h^{-3})\) for the separated terms.
Even allowing exact coincidences, the remaining positive terms cost at most \(J/(4\pi h^2)\) times \(2B/A=1/50\).
Since \(|c_*|\ge1\) and \(J=\rho\log n\to\infty\) for fixed \(\eta>0\), the lower bound \(J/(8\pi h^2)\) holds simultaneously for every selected fraction.
The disjoint integrals add, and \(J\log H\asymp_\eta(\log n)^2\) dominates the single integrated error in (8).

For (12) the positive part costs at most \(u\log 2\).
The negative tail is bounded by the measure of \(\{\|t\|<e^{-y}/4\}\), namely \(e^{-y}/2\), and also by \(u\) on the set.
Integrating the minimum and using monotonicity in \(u\) gives a total error on \(E\) of order at most \(n^{-\eta+3\rho/2}\log(2n)\), which tends to zero since \(3\rho/2\le3\eta/4\).
This permits repetitions, cancellations and arbitrary positive exponents, including \(W=0\).
Taking \(\eta=1/2\) when \(S=1\) leaves only \(B\) in (1).

### The loss for an aligned sum

Since \(m(X)=m(Y)=0\), integrating the maximum of the two log moduli gives \(\tfrac12\|F_{RS}\|_1\).
The hypotheses of G0345 v901 (2) hold with \(\ell=b\), including \(1\le r\le D\) from \(Y-X\) and \(X(0)=1\).
I checked the boundary proof separately from the radial estimate.
In v901 notation the derivative identities give \(\max(|L|,|L-G|)=|G|\max(1,|R|)/|F|\) almost everywhere.
The rational log means are continuous up to radius one by applying the root formula to numerator and denominator, even at circle zeros and poles.
For the centered estimate, the first nonzero term of \(G(tz)/b-1\) is \((rc t^r/b)z^r\) with \(|c|\ge1\).
The inner factors of \(G(tz)/b\) have constant boundary modulus, so removing them preserves the positive Fourier coefficients of the log modulus.
These coefficients double upon passage to the analytic logarithm of the remaining factor.
The weights \(1-j/r\) arise from the Euler derivative divided by \(r\), and the Fejér mean has norm at most \(e^{m_t(G)}/b\).
Subtracting a constant has zero contribution at the tested frequency because the weighted polynomial has degree below \(r\).

For (10) of v901 the outside roots contribute \(-U_o\) and the interior ones \(\overline{U_i}\) to \(2J_T-\deg T\) on the circle.
The nonnegative real parts bound the positive log means of \(|U|/D\) by \(\log(1+U(0)/D)\le\log 2\).
For \(X,Y\) only the outside terms occur, so this also controls \(G\) at smaller radii.
Writing \(d=\log D-m_t(G)\), Jensen gives \(d\le\lambda\) when \(N=b\).
For \(N=r\) and \(d>0\), the centered estimate with \(t^r\ge e^{-1}\) gives \(e^d\ll e^\lambda(1+d)\).
First bounding \(d\le2\lambda+O(1)\) and reinserting gives \(d\le\lambda+\log(2+\lambda)+O(1)\).
Taking \(t\uparrow1\) for each fixed input off the finitely many exceptional radii retains absolute constants.
The boundary maximum of the two logarithmic derivatives has log mean at most \(\log D+O(1)\) by the same root estimates.
The identity and triangle inequality now give exactly (14).

The loss is negligible in (15) with the stated sequence-dependent onset.
Conversely \(\log(2+\lambda)\le\log 2+\lambda\) for \(\lambda\ge0\), so bounded measure forces \(\lambda\gg_{B,\eta}(\log n)^2\).
Both rows have even multiplicity at \(z=1\), hence so does their monic gcd.
Dividing by it preserves constant terms, degree difference, quotient, \(N\) and measure, giving the same necessity with the reduced degree.

### The theta rows and the factorization

In G0345 v913 (3), substitution gives step \(8b+4k=L\) and odd powers of \(\epsilon\).
The numerator residues are \(k,3k+8b\) and the denominator residues are \(k+4b,3k+4b\).
The numerator occupies the two ends of the ordered list in v926, whose successive gaps are \(4b,2k,4b\).
The largest residue is below \(L\) by \(k\).
The first omitted exponent is \(Ln+k\), while the extra quotient is one modulo \(z^{Ln}\).
Thus the congruence and first coefficient \(-\epsilon\) at \(r=k\) hold even for arbitrary \(k/b\).
Only the explicit product is needed for this step.
For the introductory omission, the even and odd indices in v913 (4) yield \(A_0\) and \(-\zeta v B_0\), and \(|v^2T|<|v|<1\) excludes a zero in the product for \(v\ne0\).
The substituted series gives the difference as one at \(v=0\) and as \(1-\zeta v\) at \(T=0\).

Each pair of residues sums to \(L\), giving \(Ln^2\) before the extra factors.
The \(2n\) leading signs multiply to one in each row, and inversion preserves the root lists.
After alignment the degrees differ by \(2b\), so reversal in degree \(D\) fixes the delayed term and the full monic constant-one polynomial.
With \(N=\max(b,k)\), one has \(D/N\le12n(n+1)+2\).
Thus the loss is \(O(\log(2n))\) uniformly and \(B=4,\ W=2,\ \eta=1/2\) give (17) for all sufficiently large \(n\), independently of both signs.

The simple roots of \(z^j-1\) and division of \(z^{2j}-1\) by \(z^j-1\) give both multiplicity formulas.
At unequal row multiplicities exactly one reduced term vanishes at a primitive root.
At equality the additional multiplicity must be read from the reduced difference, including when both original multiplicities vanish.
The prime-power factors of \(\varphi(d)^2/d\) are at least one except for \(2^1\), which contributes \(1/2\), so \(d\le2(\deg P_{\rm red})^2\) suffices.
All removed factors have zero log measure.
With one copy of \(Q\) removed, additivity gives \(m(U)=m(P)-m(Q)\) even for a repeated \(Q\).
Thus in (15) boundedness of either term in \(m(Q)+m(U)\) forces the other to grow at least on the stated scale, with a matching upper bound in (17).
This leaves the fixed-window question for an individual factor with an uncontrolled complement and both unrestricted Lehmer alternatives open.

### Evidence and source limits

I checked the selected independent findings R1383, R1162, R1490 and R1529 against the precise passages below.
G0345 v901 adapts the inner-factor calculation of G0917 v5 locally.
It requires no application of an equal-degree polynomial theorem to unequal degrees.
The stationary prefix analysis and interpolation certificates in v913 play no role here.
I accept the one-variable probability normalization and root formula from Den09 U001, the centered Jensen formula from Hay59 U001 and the cyclotomic facts from Bel17 U001 at their recorded scopes.
The height qualification in Den09 and the electronic display issue in Hay59 do not affect these uses.

I checked [Bor24, p. 2016, (1.5)](https://www.numdam.org/item/10.5802/aif.3640.pdf#page=5) and [p. 2027, (3.1)–(3.2)](https://www.numdam.org/item/10.5802/aif.3640.pdf#page=16).
The log-sine coefficients agree with those of G0147 v130.
Formula (3.1) treats the single progression at irrational argument and (3.2) averages lengths at a fixed argument.
[Bel13, p. 532, Theorem 2](https://jordanbell.info/gs/sineproduct/1-s2.0-S0022247X13003193-main.pdf#page=3) estimates the product norms for \(1\le p\le\infty\) before taking logarithms.
I checked the product convention in [Nat26, (17.2.4)–(17.2.6)](https://dlmf.nist.gov/17.2#E4) and the [triple product (17.8.1)](https://dlmf.nist.gov/17.8#E1) against v913 for \(0<|q|<1\) and nonzero argument, with zero specializations taken by the series.
These comparisons supply no missing estimate for (1) or (2).
I found no unresolved source reliance at these uses.
I did not re-audit the external proofs, reproduce the historical search or assess priority.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Whole candidate](../../claims/Yin_C_G0345_v926.md) | All 406 lines at the verified hash, including the opening comparison and the scope of the negative result. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0345_v926.md#statement) | All quantifiers in (1)–(2), distinct residues, unequal lengths, varying periods, signed multiplicities and arbitrary extra factors. |
| [Finding](#finding) | [Fourier truncation](../../claims/Yin_C_G0345_v926.md#fourier) | Probability normalization, (3), full-circle error, geometric integral and both upper bounds. |
| [Finding](#finding) | [Endpoint](../../claims/Yin_C_G0345_v926.md#endpoint) | First gap, (4), admissibility, uniform totient sum (5) and empty exclusion set. |
| [Finding](#finding) | [Arcs](../../claims/Yin_C_G0345_v926.md#arcs) | Spacing, lift measure, both slope cases, cutoff and errors, phases and sign in (6)–(8). |
| [Finding](#finding) | [Projection](../../claims/Yin_C_G0345_v926.md#projection) | Main coefficient, ties, conjugates, separated frequencies, coincident high harmonics and summation in (9)–(11). |
| [Finding](#finding) | [Additional factors](../../claims/Yin_C_G0345_v926.md#tails) | Distribution bound (12), uniform integral on the arcs and the full range of the lower estimate in (2). |
| [Finding](#finding) | [Aligned sums](../../claims/Yin_C_G0345_v926.md#aligned) | All of (13)–(15), absolute loss, onset, bounded-measure necessity and common factor removal. |
| [Finding](#finding) | [Theta truncations](../../claims/Yin_C_G0345_v926.md#theta) | Product substitution, congruence, first term, integer rows, reciprocity, degrees and uniformity for (16)–(17). |
| [Finding](#finding) | [Torsion](../../claims/Yin_C_G0345_v926.md#torsion) | Exact multiplicities, remaining finite divisions, total measure, one-copy cofactor bounds and limits. |
| [Finding](#finding) | [Source comparisons](../../claims/Yin_C_G0345_v926.md#sources) | Bor24 (1.5), (3.1)–(3.2), Bel13 Theorem 2 and Nat26 (17.2.4)–(17.2.6), (17.8.1) at the cited passages only. |
| [Finding](#finding) | [Circle logarithm](../../claims/Yin_C_G0147_v130.md#coordinates) | Radial limit and coefficients immediately before (2). |
| [Finding](#finding) | [Aligned estimate](../../claims/Yin_C_G0345_v901.md#statement) | Hypotheses, mean maximum and (2) with either sign, repetitions and reduced degree. |
| [Finding](#finding) | [Derivative identity](../../claims/Yin_C_G0345_v901.md#identity) | Equation (3) at radius one and integrability of the rational logarithms. |
| [Finding](#finding) | [Centering](../../claims/Yin_C_G0345_v901.md#centering) | First integer coefficient, inner factors, weights and (4)–(6) with center \(\log D\). |
| [Finding](#finding) | [Boundary proof](../../claims/Yin_C_G0345_v901.md#boundary) | Both root classes, (10), interior control for cyclotomic rows and passage to the circle for (2). |
| [Finding](#finding) | [Earlier coefficient argument](../../claims/Yin_C_G0917_v5.md#coefficient) | Inner factors and Fejér weights as adapted in v901 only. |
| [Finding](#finding) | [Infinite model](../../claims/Yin_C_G0345_v913.md#theta) | The four factors in (3) and the contextual omission in (4), including the zero specializations. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | Section 1 of the preprint, total logarithmic measure, multiplicities and circle singularities. |
| [Finding](#finding) | [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) | Part I, §1.2, centered (1.2) for the rational numerator and denominator separately. |
| [Finding](#finding) | [Bel17 U001](../literature/Bel17/Yin_U001.md#bel17-u001) | Primitive roots, degrees, factorization, integrality and irreducibility on pp. 3, 6–7. |
| [Finding](#finding) | [R1383](Yin_R_G1383_v1.md#finding) | Earlier independent check of the coefficient normalization in G0147 v130. |
| [Finding](#finding) | [R1162](Yin_R_G1162_v1.md#finding) | Earlier independent check of the inner factors and coefficient weights in G0917 v5. |
| [Finding](#finding) | [R1490](Yin_R_G1490_v1.md#finding) | Earlier independent check of the aligned boundary estimate and its supporting identities in G0345 v901. |
| [Finding](#finding) | [R1529](Yin_R_G1529_v1.md#finding) | Earlier independent check of the theta product, omission and Nat26 version 1.2.8 at the indicated formulas. |
| [Finding](#finding) | [Observation space](../../claims/Yin_C_G0910_v16.md#observations) | Scope comparison with rank-deficient linear data only. |
| [Finding](#finding) | [Individual contract](../../tasks/Yin_T_G0001_v1.md#contract) | Total measure and unrestricted objective for comparison only. |
| [Finding](#finding) | [Joint contract](../../tasks/Yin_T_G0002_v1.md#contract) | Original quantifiers and completion limits for comparison only. |
