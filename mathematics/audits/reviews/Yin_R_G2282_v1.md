---
author: Yin
---

# Independent review of the five-term approximation and powering tests

## Finding

At 2026-12-27T08:32 UTC I found the three cost assertions and the powering comparisons of C345 v988 supported by the argument, with one local normalization omission in (5).
The displayed right side in (5) assumes \(d_0=1\).
The general equation obtained from (4) has right side \(d_0\mathbf 1_{\{i=m\}}\).
This affects the literal transcription before normalization.
Equation (4) already supplies the homogeneous system at \(d_0=0\), and every subsequent use of the displayed forcing is at \(d_0=1\).
I found no remaining gap in the stated conclusions.

I performed this initial independent review as a delegated agent for Sheng Yin in a separate context with no role in proof development.
I checked the whole working file `Yin_C_G0345_v988.md` at SHA-256 `266ED0E8E980E0653BA6E6FD6E633CCEFF255AAA22C3AF827EDC67D142F1CFC7`.
I formed my initial findings from the candidate and the mathematical passages of its local inputs before consulting the selected dependency decisions, source evidence and prior dependency findings.
I used no development dialogue, author defenses or draft inputs.
This review covers the intermediate claim and the interfaces below.
It makes no Task decision.

### Which comparisons survive powering

The dimension count leaves a nonzero solution to \(2m+1\) homogeneous equations in \(2m+2\) coefficients.
Either entry being zero would force both to vanish, since \(P(0)=1\) and each degree is at most \(m\).
Dividing by their common initial monomial of degree \(b\) leaves divisibility by \(z^{2m+1-b}\) and degrees at most \(m-b\).
The degree bound in C345 v984 is on the scale \(\sqrt{d/\log(2d)}\) for full degree \(d\), so it gives no estimate at a general half degree.
Scaling both entries by \(1/D(0)\) changes each logarithmic measure and their joint height by \(-\log|D(0)|\), and scales the reversal scalar by \(D(0)^{-2}\).

The full list has product one, including repetitions, and symmetric functions give integral coefficients.
Modulo \(p\) the universal coefficient map has coordinates \(x_i^p\), since the signs agree also in characteristic two.
For a change divisible by \(p^s\), \(s\ge1\), the difference of the pure powers is divisible by \(p^{s+1}\) by expansion, and the remaining polynomials have a factor \(p\).
Starting at \(t/p^{v_p(t)}\) gives one digit by reduction over the prime field and \(v_p(t)\) more by iteration.
Modulo \(z^{2m+1}\) the cross difference equals \((F_{pt}-F_t)D_tD_{pt}\).
The cross difference has degree at most \(2m\), so all its coefficients satisfy (3), even with vanishing denominator constants.
Any prime dividing the entire denominator divides the numerator by truncation.
Thus both primitive denominators have Gauss norm one, and their product has norm one by multiplication of nonzero reductions.
This proves the quotient estimate.

Collecting degrees \(m+i\) gives precisely the sign and the column for \(d_0\) in (4).
When the determinant is a unit, inversion preserves the congruence of the two systems with \(d_0=1\), and truncation does the same for the numerators.
For primitive pairs a nonunit \(d_0\) would make every denominator coefficient vanish modulo \(p\).
This explains the additional matrix hypothesis needed for that argument.

For the quartic the reduction has four simple roots of order five, impossible in fields of three or nine elements.
This rules out a linear or quadratic factor.
The trace values \((-1\pm\sqrt{29})/2\) have distinct absolute values greater than two, giving distinct root moduli even after powering.
Cubing changes the trace to \(5x-7\), with new trace sum \(-19\) and product \(-91\), hence middle coefficient \(-89\).
The two rows have cross product \((b^2-a^2,a(1-b),a^2-b)\).
I obtain \((24,6,6)=6(4,1,1)\) and \((7560,1710,450)=90(84,19,5)\).
Truncation gives \((4,5,-18)\) and \((84,1615,-7110)\), with nonzero scalars in both cases.
The reductions of the two fractions are \((1-z)/(1-z)^2\) and \(z/(z(1-z))\).
The denominator vectors differ projectively already at the constant coordinate, and the removed contents have respective valuations one and two at three.
In this example the determinant in (4) vanishes modulo three.

### The roots and the two boundary conditions

The translate is monic, reduces to \(z^{2m}\) modulo two and has constant \(-14\), so monic Eisenstein applies.
The exponents in (2) pair under reversal and both endpoints are one.
For an expanding root the real and imaginary equations have left sides \(2\cosh(mu)\cos(m\phi)\) and \(2\sinh(mu)\sin(m\phi)\).
Dividing by \(2\cosh(mu)\) and \(2\sinh(mu)\), respectively, and adding the squares gives the displayed identity in \(x\).
Its quadratic coefficient is
\[
 36\left(\frac{\cosh^2(hu)}{\cosh^2(mu)}
          -\frac{\sinh^2(hu)}{\sinh^2(mu)}\right)>0
\]
by strict increase of \(\tanh\), and its linear coefficient is positive.
The maximum is attained only at \(x=1\).
The difference \(2\cosh(mu)-4-12\cosh(hu)\) increases strictly for \(u>0\) since \(m>6h\), starts negative and tends to infinity.
The positive real root at equality has maximal modulus, and equality forces both \(h\phi\) and \(m\phi\) to be multiples of \(2\pi\).
Coprimality makes that root unique at its modulus.
An automorphism taking either member of a collision of positive powers to that root gives a second root of the same modulus.
This excludes every collision and gives degree \(2m\) by transitivity.
The unit endpoints and expanding conjugate give nontorsion units and positive measure.
The five distinct terms give the fixed support gap, and the squared coefficient sum \(2+72+16=90\) gives the upper bound by concavity.

The rational noninteger \(2/3\) excludes a rational angle in units of \(\pi\), since a sum of roots of unity is integral.
Thus the sine and cosine factors at positive integer multiples never vanish.
The recurrence gives \(t_j\equiv2^{j-1}\pmod3\) for \(j\ge1\), so a divisor common to consecutive terms descends to a divisor of \(t_1=1\).
For \(1\le i\le m\) the coefficient of \(PD\) at \(m+i\) is
\[
 d_0\mathbf1_{\{i=m\}}-6d_{i-h}-4d_i-6d_{i+h}.
\]
In particular the boundary contribution at \(i=h\) already occurs in \(d_{i-h}\).
Doubling a normalized solution doubles the forcing at \(i=m\), which exhibits the omission in (5).
The coefficient matrix on \(d_1,\ldots,d_m\) is unchanged.
The size \(j\) determinant starts at \(1,4\) for sizes zero and one and obeys the recursion with coefficients \(4,-36\), giving \(2^jt_{j+1}\).
There are \(r\) classes of size \(L+1\) and \(h-r\) of size \(L\), giving (6).
Invertibility in (4) rules out \(d_0=0\) and gives uniqueness after normalization.

After normalization the first list in (7) starts at one and extends to zero at \(L+1\).
The second extends to zero at \(-1\) and ends with \(6d_{m-h}+4d_m=(4s_n-6s_{n-1})/(6s_{n+1})=1\).
The sine recurrence gives every interior equation, and the other blocks have zero data.
Substitution of \(t_j=3^{j-1}s_j\) gives the powers of \(-3\) and the factor \(2v\) in (7).
In particular \(d_m=u/(2v)\) and \(d_h=-3t_{n-1}/u\), so truncation gives (8) using \(v=2u-9t_{n-1}\).
At \(2m+j\) for \(0<j<h\), the two terms \(d_j,-6d_{m+j-h}\) occur only at \(r,h-r\), respectively.
Odd \(h\) separates them, giving the asserted exact order.

Reversal to degree \(3m\) with the stated padding gives \(PD^*=z^{2m}A^*+B^*\).
Eliminating \(P\) gives the displayed difference with factor \(z^{2m}\), whose left side has degree at most \(2m\).
The bracket is therefore its constant value \(a_md_0\).
On multiplying by \(P\) the terms in \(z^{2m+1}A^*B\) cancel, giving \(AA^*-zBB^*=cP\).
A common zero of the normalized pair is nonzero and annihilates \(B\), impossible once \(c\ne0\).

### The simultaneous sequence and growth at full contact

The recurrence matrix has determinant nine and hence acts bijectively on each of the finite state spaces used for \(E\).
Consequently \(n\equiv1\bmod E\) makes \(n\) odd and fixes \((u,v)\) at \((1,2)\) modulo each listed modulus.
Irrationality gives arbitrarily small nonzero signed steps by positive multiples of \(E\theta\).
Successive such steps cover a revolution with gaps at most the step size, from any starting term.
This allows (9) in every tail, including the required increasing choices with \(n>k^2\).
The least admissible power of two lies in \([n^3,2n^3)\) and the open interval for \(h\) has length at least \(n^2/(n-1)>2\).
Its odd choice gives \(L<m/h<n\), \(0<r<h=o(m)\) and \(\log m=o(n)\).
At three the recurrence gives units, and at the remaining odd primes up to \(k\) the prescribed residues give units.
For each such \(p\), reduction of \(F_{p^j}\) to \(P\) modulo \(p\) gives \(\det T(F_{p^j})\equiv\det T(P)\ne0\bmod p\) by (6).
Taking \(t=p^j\) in (3) and comparing (4) gives the claimed normalized precision \(p^{j+1}\) for every \(j\ge0\).

The reduced denominators at \(Lh\) and \(r\) are \(|u|\) and \(2|v|\) since both are prime to three and the numerators are \((-3)^L\).
They are coprime by oddness of \(u\) and consecutive coprimality.
They clear their respective blocks and hence their product clears both polynomials by integral truncation.
Minimality gives joint primitivity since \(d_0=1\).
Multiplying (8) by \((2uv)^2\) gives \(2uv(u^2-4v^2)\).
The last factor is odd, proving nonvanishing and hence coprimality by reversal.
The residue \(v\equiv2\bmod4\) gives exactly two factors of two in \(2uv\).
The last factor is \(-15u^2\bmod9\) and \(-15\) modulo \(25\) and every prime from seven through \(k\).
This gives valuations one at three and five and zero at all those larger primes, yielding the parts \(4\) and \(60\).

By (9) the absolute value of \(\sin((n+1)\theta)\) tends to \(\sin\theta\), including either sign of \(\cos(n\theta)\).
Thus \(|u|\) is comparable to \(3^{n-1}/k\), \(|v|\) to \(3^n\), and \(|u^2-4v^2|\sim4|v|^2\).
Since \(\log k=o(n)\), (10) gives the two logarithmic equivalents.
Equation (8) gives \(|c|=|a_m|\sim2|v/u|\), so the leading coefficient forces \(\mu(A)\to\infty\).

The roots of \(Q\) lie on the circle, giving \(\mu(Q)=0\).
The coefficient at \(h+i\) in \(QD\) for \(1\le i\le m\) is the normalized left side of (5) divided by six.
Together with the two ends of (7) this confines the support to
\[
  0,\ r,\ h,\ m+h,\ (L+2)h,\ m+2h .
\]
There are at least two terms since the constant and leading coefficients are nonzero.
The coefficient at \(h\) is \(2/3-s_{n-1}/s_n=s_{n+1}/s_n\).
The complex sparse bound gives its modulus at most \(16\exp\mu(D)\), forcing \(\mu(D)\to\infty\) even after normalization.
The joint height dominates both measures.

### Removing the terminal equations

In (11) the value \(e_1=-1/3\) changes the middle contribution in the truncation from \(-4\) to \(-2\).
Below \(m+Lh\) and above \(m\) the coefficients vanish off the indices \(m+jh\), where the cosine recurrence also gives zero.
At \(m+Lh\) the missing neighbor leaves \(6e_{L+1}\ne0\).
This gives exact order \(2m-r\) with loss \(r+1=o(m)\).
Multiplication by \(Q\) leaves the four listed coefficients of \(Q\widetilde D\), each of modulus at most one.
Since \(\ell(Q)=8/3\), the numerator length after multiplication is at most \(4+8(8/3)<26\).
The common logarithmic contribution of \(Q\) integrates to zero, proving the height estimate even with its circle zeros.

The recurrence for \(w_j\) keeps every term odd, and modulo three gives \(2^{j-1}\) for \(j\ge1\).
Consequently \(e_L\) requires \(3^L\), which clears the whole pair.
A common zero would have \(z^h=-3\), where the denominator is a sum of the odd number \(n\) of odd integers.
This proves coprimality.
Constant terms one give nonnegative normalized measures by the centered circle formula.
Scaling back therefore gives total integral cost \(2L\log3+O(1)\).

### The integral obstruction after cancellation

Agreement with \(q>m\) makes the initial orders equal.
When \(b>h\), the index \(m-h+b\) exceeds both degree bounds and all terms of \(P\) above \(m-h\) use coefficients below \(b\).
The surviving coefficient \(-6[z^b]D\) forces \(m-h+b\ge q\).
Conversely \(z^b(P-1)\) has exactly this order, so equality at the threshold is allowed whenever \(b\le m\).
The monomials then have zero measure.
Below the threshold one must have \(b\le h\), and the range includes every admissible \(b\le\delta m/2\).

If divergence failed, the infima would be bounded on some subsequence.
Choosing costs within one unit of those infima would give actual pairs with bounded sum.
Removing \(z^b\) preserves the measures and leaves \(q'=q-b\ge(1+\delta/2)m\) eventually since \(h=o(m)\).
The remaining integral gcd has nonzero constant and hence order zero.
Division including content preserves contact, keeps the degree bounds and subtracts a nonnegative measure from each cost.
The resulting pair is jointly primitive, and Gauss's lemma gives coprimality over \(\mathbb Q\).
Then \(X=PD,Y=A\) are coprime since \(\deg Y<\deg P\) and \(P\) is irreducible.
Primitivity of \(P\) preserves the content of \(D\) in \(X\) by reduction modulo each prime.

For \(a=X(0)=Y(0)\), integrality and the circle formula give \(0\le\log|a|\le\mu(Y)=O(1)\).
Both normalized measures are nonnegative and their sum is bounded using the upper bound on \(\mu(P)\).
In C345 v961 (1) the inputs \(X/a,Y/a\) have constant one and no common complex zero, the approximant \(1/1\) has height zero and \(q'\ge(3m)/3\).
Writing \(d_X,d_Y\) for the actual degrees gives
\[
 |\operatorname{Res}(X/a,Y/a)|
 =|\operatorname{Res}(X,Y)|\,|a|^{-d_X-d_Y}
 \ge |a|^{-4m}.
\]
This includes constant \(Y=a\), when the normalized resultant has modulus one.
The negative logarithmic loss divided by \(3m\) is at most \((4/3)\log|a|\).
Thus the complex comparison gives bounded joint height after adding back \(\log|a|\).
Its absorption constants are uniform at the fixed fraction \(1/3\).

C147 v199 (2) applies to these integral entries with arbitrary nonzero constants.
Separation at the first nonzero integer coefficient is uniform under the height bound, and the finite shift and entropy estimates give a collision with error below that separation.
The resulting exact presentation has lengths bounded independently of both degrees.
I checked the descent in C934 v12 from this point as used in C345 v983.
Lifting the supports gives finitely many starting pairs, and after division by their lifted gcd a common hypersurface would give a rational common factor by taking normalized conjugates.
In one variable a primitive common image factor of positive measure has a nonzero nontorsion root.
At this root BMZ07, Theorem 4.1, on the finitely many components of codimension at least two gives a bounded nonzero character with value one.
Infinite order then gives an exact nonzero relation on the exponents.
Passing the original lifted pair to the quotient by its primitive relation preserves both images and lowers the rank with finitely many choices.
Thus terminal lengths are bounded uniformly.

The residual entries in the ratio \(X/Y\) are \(WX,WY\) for a single integral Laurent multiplier by unique factorization, since joint primitivity also excludes common prime integers.
After removing content and a signed monomial from \(W\), all remaining factors have measure zero, giving the monic cyclotomic product as in C345 v984.
The resulting lengths are bounded by one fixed \(B_0\).
Coprimality excludes at most one \(\gamma\) for each root of unity, and \(\deg X>\deg Y\) rules out an identically zero combination.
Thus \(C/C(0)\) accounts for every torsion zero with its full multiplicity in \(C(X+\gamma Y)\).
The two integral lengths bound the number of terms by \(2B_0\).
C147 v126 works with complex coefficients by the torsion evaluation minors and counts multiplicities through successive Euler derivatives.
This gives a fixed \(J\) even if some terms cancel.
For either sign the inverse of each signed binomial has length at most \(3m+1\) modulo \(z^{3m+1}\) by the geometric series or the binomial itself.
Since \(|C(0)|=1\) and \(\deg X\le3m\), this proves (12) with no bound needed on \(\deg C\).

Finally \(2sh\le\epsilon m/2\le m/2<m-h\) and \(2sh<\delta m/2\) for \(\epsilon=\min(1,\delta/2)\).
The degrees \(m+jh\) in (13) exceed \(m\), lie below \(2m\) and precede \(q'\).
The middle coefficients divided by \(-2\) give exactly (13).
At depth zero the entries with indices \(0,\ldots,2s+1\) are integers.
At depth \(t+1\), every index from \(t+1\) through \(2s-t\) has both neighbors divisible by \(3^t\).
Equation (13) therefore gives divisibility by \(3^{t+1}\) throughout that interval since two is a unit at three.
Induction gives \(3^s\mid x_s\) and \(3^s\mid x_{s+1}\).
Two consecutive zeros there would propagate back to \(x_0=a\ne0\).
Both indices in \(D\) are at most \(2sh<m-h\), where \(X\) agrees with \(D\).
Hence \(s\log3\le\log B_0+J\log(3m+1)\), impossible since \(s=\epsilon n/4+O(1)\) and \(\log m=o(n)\).
This proves uniform divergence throughout the asserted range, including the convention for empty infima.

### Source evidence and scope

I found the source evidence adequate for these uses.
I used Den09 v1, §1, for total logarithmic measure and Hay59, TIFR electronic edition, Part I §1.2, centered (1.2), with logarithmically integrable boundary zeros.
The height qualification in Den09 and the electronic display issue in Hay59 do not affect these formulas.
Con26d, Theorem 4.1 on pages 3–4, covers the monic translate.
DS17, arXiv:1606.04376v2, Theorem 2 on page 2 gives the integer gap for five terms, and Theorem 1 on page 1 gives the complex coefficient bound.
Both applications avoid the monomial exception.
I used the local source inspections and the cited input findings at their recorded scopes, including the factorization, bounded character and measure-zero inputs to the descent.
I did not re-audit the external proofs or undertake formal verification.

For any fixed \(0<\delta<1\), \(r=o(m)\) eventually gives \(2m-r\ge(1+\delta)m\).
Thus the shortened rational bound and the integral divergence hold at the same contact.
The constant pair has order \(m-h\), outside (1).
The examples have a uniform positive lower bound for \(\mu(P)\).
The strict record condition in C933 v35 includes minimality among all degrees up to the given degree.
Degree preservation alone supplies no such minimality.
C345 v956 gives a sufficient criterion from bounded normalized joint height at a fixed positive fraction of the full degree.
The example supplies no such bound on shrinking records and yields no conclusion on the unrestricted gap.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C345 v988 statement](../../claims/Yin_C_G0345_v988.md#statement) | I checked all three cost assertions and both comparisons of pairs under powering with their original quantifiers. |
| [Finding](#finding) | [C345 v988 origin](../../claims/Yin_C_G0345_v988.md#origin) | I checked how the automatic approximation and the lower degree criterion frame the question. |
| [Finding](#finding) | [C345 v988 powers](../../claims/Yin_C_G0345_v988.md#powers) | I checked the full list map, the Gauss norm and the matrix criterion for normalized coefficients. |
| [Finding](#finding) | [C345 v988 quartic](../../claims/Yin_C_G0345_v988.md#quartic) | I recomputed the two primitive solutions, their common reduced quotient and their distinct projective classes. |
| [Finding](#finding) | [C345 v988 roots](../../claims/Yin_C_G0345_v988.md#roots) | I checked the translate, the unique maximal modulus, all positive powers and both measure bounds. |
| [Finding](#finding) | [C345 v988 chains](../../claims/Yin_C_G0345_v988.md#chains) | I checked the normalization in (5), the determinant, both boundary problems, the exact order and the reversal identities. |
| [Finding](#finding) | [C345 v988 choice](../../claims/Yin_C_G0345_v988.md#choice) | I checked simultaneous selection, invertibility at odd primes, least common denominators and the valuations in (10). |
| [Finding](#finding) | [C345 v988 size](../../claims/Yin_C_G0345_v988.md#size) | I checked all four divergences for the normalized pair and both primitive asymptotics. |
| [Finding](#finding) | [C345 v988 short](../../claims/Yin_C_G0345_v988.md#short) | I checked the first lost coefficient, the length estimates, the least clearing integer and coprimality. |
| [Finding](#finding) | [C345 v988 initial](../../claims/Yin_C_G0345_v988.md#initial) | I checked the threshold for monomials and the effect of removing the entire common divisor. |
| [Finding](#finding) | [C345 v988 bound](../../claims/Yin_C_G0345_v988.md#bound) | I checked the comparison with a constant approximant, the resultant loss, the multiplier and the truncation in (12). |
| [Finding](#finding) | [C345 v988 three](../../claims/Yin_C_G0345_v988.md#three) | I checked the index range in (13), both central entries and the uniform contradiction. |
| [Finding](#finding) | [C345 v988 limits](../../claims/Yin_C_G0345_v988.md#limits) | I checked the two shorter contact orders and the restriction of the example to measures bounded away from zero. |
| [Finding](#finding) | [L493 v1 question](../../ledger/Yin_L_G0493_v1.md#question) | I checked the linear count and the contact lost on division by a power of the variable. |
| [Finding](#finding) | [L493 v2 question](../../ledger/Yin_L_G0493_v2.md#question) | I checked the padded degrees and the scalar before cancellation at full contact. |
| [Finding](#finding) | [C345 v984 statement](../../claims/Yin_C_G0345_v984.md#statement) | I checked the smaller degree range used for comparison. |
| [Finding](#finding) | [C345 v984 short](../../claims/Yin_C_G0345_v984.md#short) | I checked the removal of content and monomial factors for nonmonic reduced entries. |
| [Finding](#finding) | [Den09 U001 mahler-measure](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the total logarithmic convention, the leading coefficient and multiplicities. |
| [Finding](#finding) | [C345 v961 statement](../../claims/Yin_C_G0345_v961.md#statement) | I checked the joint height and the complex comparison (1) with degree bound three times the half degree. |
| [Finding](#finding) | [C345 v961 energy](../../claims/Yin_C_G0345_v961.md#energy) | I checked the use of the actual degrees and the sign of the resultant contribution. |
| [Finding](#finding) | [C345 v961 radius](../../claims/Yin_C_G0345_v961.md#radius) | I checked the dependence of the radius estimates on the fixed agreement fraction. |
| [Finding](#finding) | [C345 v961 transfer](../../claims/Yin_C_G0345_v961.md#transfer) | I checked the integrated boundary error for a quotient with this resultant loss. |
| [Finding](#finding) | [C345 v961 comparison](../../claims/Yin_C_G0345_v961.md#comparison) | I checked that the constant approximant is allowed in the radial comparison. |
| [Finding](#finding) | [C345 v961 absorption](../../claims/Yin_C_G0345_v961.md#absorption) | I checked the order of the choices giving a uniform height bound. |
| [Finding](#finding) | [C911 v1 digits](../../claims/Yin_C_G0911_v1.md#digits) | I checked the iteration for arbitrary positive exponents in (3). |
| [Finding](#finding) | [C904 v244 digits](../../claims/Yin_C_G0904_v244.md#digits) | I checked the universal coefficient contraction including the prime two. |
| [Finding](#finding) | [Con26d U001 con26d-u001](../literature/Con26d/Yin_U001.md#con26d-u001) | I checked the monic hypotheses of Theorem 4.1 on the translate at two. |
| [Finding](#finding) | [DS17 U001 ds17-u001](../literature/DS17/Yin_U001.md#ds17-u001) | I checked Theorem 2 at five terms after proving positivity. |
| [Finding](#finding) | [DS17 U002 sparse-height-bound](../literature/DS17/Yin_U002.md#sparse-height-bound) | I checked the complex coefficient bound of Theorem 1 at support size at most six. |
| [Finding](#finding) | [Hay59 U001 hay59-u001](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the centered circle formula for nonzero constant terms and boundary zeros. |
| [Finding](#finding) | [C934 v1 identity](../../claims/Yin_C_G0934_v1.md#identity) | I checked the use of integral factorization and localization including integer primes. |
| [Finding](#finding) | [C345 v983 length](../../claims/Yin_C_G0345_v983.md#length) | I checked the hypotheses for the common multiplier argument after reduction. |
| [Finding](#finding) | [C147 v199 height](../../claims/Yin_C_G0147_v199.md#height) | I checked (2) for arbitrary nonzero integral entries of bounded joint height. |
| [Finding](#finding) | [C147 v199 separation](../../claims/Yin_C_G0147_v199.md#separation) | I checked separation at the first nonzero integer coefficient. |
| [Finding](#finding) | [C147 v199 entropy](../../claims/Yin_C_G0147_v199.md#entropy) | I checked how the entropy bounds depend on the separation. |
| [Finding](#finding) | [C147 v199 supports](../../claims/Yin_C_G0147_v199.md#supports) | I checked the degree independence of the finite shift bound. |
| [Finding](#finding) | [C147 v199 collision](../../claims/Yin_C_G0147_v199.md#collision) | I checked exactness and the lengths of both entries of the presentation. |
| [Finding](#finding) | [C934 v12 proof](../../claims/Yin_C_G0934_v12.md#proof) | I checked the point of entry with a short integral presentation. |
| [Finding](#finding) | [C934 v12 projection](../../claims/Yin_C_G0934_v12.md#projection) | I checked the identity projection and the primitive factor condition in one variable. |
| [Finding](#finding) | [C934 v12 relation](../../claims/Yin_C_G0934_v12.md#relation) | I checked the passage from a common nontorsion zero to a bounded integral relation. |
| [Finding](#finding) | [C934 v12 termination](../../claims/Yin_C_G0934_v12.md#termination) | I checked the rank decrease, uniform length, shared Laurent multiplier and content removal. |
| [Finding](#finding) | [C147 v126 torsion](../../claims/Yin_C_G0147_v126.md#torsion) | I checked the complex coefficient case and all layers of the torsion divisor. |
| [Finding](#finding) | [C933 v35 records](../../claims/Yin_C_G0933_v35.md#records) | I checked the strict minimum condition and its relation to degree preservation. |
| [Finding](#finding) | [C345 v956 statement](../../claims/Yin_C_G0345_v956.md#statement) | I checked the sufficient bounded height criterion at a fixed fraction of the full degree. |
| [Finding](#finding) | [R1126 v1 finding](Yin_R_G1126_v1.md#finding) | I checked the recorded scope of the iteration on full lists. |
| [Finding](#finding) | [R562 v1967 finding](Yin_R_G0562_v1967.md#finding) | I checked the recorded scope of the coefficient contraction with repeated roots. |
| [Finding](#finding) | [R2167 v1 finding](Yin_R_G2167_v1.md#finding) | I checked the prior evidence for the resultant estimate with a constant entry. |
| [Finding](#finding) | [R2168 v1 finding](Yin_R_G2168_v1.md#finding) | I checked the prior evidence for the sign of the loss and uniform absorption. |
| [Finding](#finding) | [R1932 v1 finding](Yin_R_G1932_v1.md#finding) | I checked the cited factorization evidence for integral Laurent polynomials. |
| [Finding](#finding) | [R1473 v1 finding](Yin_R_G1473_v1.md#finding) | I checked the recorded separation, collision and degree independence of the length bound. |
| [Finding](#finding) | [R1948 v1 finding](Yin_R_G1948_v1.md#finding) | I checked the source coverage and the scope of the descent through the common integral multiplier. |
| [Finding](#finding) | [R2277 v1 finding](Yin_R_G2277_v1.md#finding) | I checked the reviewed use of the descent starting from a short presentation in one variable. |
| [Finding](#finding) | [R2278 v1 finding](Yin_R_G2278_v1.md#finding) | I checked the reviewed treatment of nonunit constants and recovery by truncation. |
| [Finding](#finding) | [R1379 v1 finding](Yin_R_G1379_v1.md#finding) | I checked the evidence for multiplicities and signed binomials with complex coefficients. |
| [Finding](#finding) | [R1890 v1 finding](Yin_R_G1890_v1.md#finding) | I checked the evidence for the norm argument on strict records. |
| [Finding](#finding) | [R2163 v1 finding](Yin_R_G2163_v1.md#finding) | I checked the scope of the arithmetic consequence of the initial coefficient comparison. |
| [Finding](#finding) | [R2164 v1 finding](Yin_R_G2164_v1.md#finding) | I checked the independent evidence on dependence of the gap on the fraction and height bound. |
