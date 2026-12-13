---
author: Yin
---

# Long rational agreement and the cost of the normalized model in C917 v65

<a id="finding"></a>
## Independent whole-proof finding

At 2026-12-13T01:19 UTC I found the [v65 argument](../../claims/Yin_C_G0917_v65.md#statement) mathematically sound at its full stated scope.
The hypothesis of (2) suffices for the original row height.
Under (3) the prescribed model is integral and both bounds in (4) hold.
**I recommend adoption of v65 once the responsible decision resolves [v64 (2)–(3)](../../claims/Yin_C_G0917_v64.md#separate) at the integral scope.**
I verified both inequalities below and found no mathematical gap.
At 2026-12-13T01:20 UTC, after forming this finding, I compared the newly available [R1593](Yin_R_G1593_v1.md#finding).
Its independent finding binds the identical v64 input and covers both inequalities, including the integrality qualification at line 76.
The inspected v64 has no selected assessment, so only the decision on that input remains pending.
This finding makes no adoption decision and gives no completion verdict for [G0001](../../tasks/Yin_T_G0001_v1.md#task-coordination) or the [unrestricted problem](../../tasks/Yin_T_G0002_v1.md#contract).

Yin is the human record author.
I am a separate Codex reviewer with no role in developing or repairing the proof.
I received the fixed candidate and checking scope without proposer discussion, defense or a prior verdict.
I checked the mathematical inputs and formed my findings before comparing the earlier project reviews cited below.
This is a mathematical review without proof-assistant verification.

| Working input | Bytes | Lines | SHA-256 |
| --- | ---: | ---: | --- |
| [C917 v65](../../claims/Yin_C_G0917_v65.md#statement) | 13704 | 1–247 | `3326FD221B199AA4758BF7A8459FF127DE8C66B7555EE84A204AC825C887946B` |
| [C917 v64](../../claims/Yin_C_G0917_v64.md#separate) | 15839 | 1–276 | `D69C2C574AAE1FC63BA70B155FB6730D18B5B980FFDD08DD9EE9A767AD006E0A` |

The second digest identifies the file containing the definitions in lines 15–23 and the comparison in lines 60–104.
Only these parts enter v65.
Neither the derivative model nor the continuation and summation in v64 are required.

### The two height inputs for arbitrary integral triples

I checked [v64 (2)–(3)](../../claims/Yin_C_G0917_v64.md#separate) from the [v20 comparison](../../claims/Yin_C_G0917_v20.md#determinant) and the argument for [v25 (19)](../../claims/Yin_C_G0917_v25.md#targets).
Write \(J=\operatorname{ord}_0 D\) for the actual order of the nonzero determinant of the triples \(a,b\), and \(K_0\) for their six costs.
The minors in order \(12,13,23\) are \(D,D,-D\).
The proof of the variable-radius upper bound uses no representation by common multipliers, Euler data or lower bound from v25.
It does use integrality of the nonzero initial coefficients of the entries as well as that of \(D\).

Here are the checks on the uniformity of [v20 (12)](../../claims/Yin_C_G0917_v20.md#radial) needed for \(0<s\le1/J\).

* In [v20 (6)–(9)](../../claims/Yin_C_G0917_v20.md#ahlfors) the normalized spherical measure is \(\pi^{-1}|f'|^2/(1+|f|^2)^2\) times planar area.
  Factoring a common zero adds its smaller order to the Riesz measure of the log Euclidean norm.
  For either fixed triple of values the three-value inequality counts distinct interior preimages with coefficient one.
  Indeed the nonconstant quotients after cancellation are meromorphic past the closed disks, open with finite fibers there and finite spherical boundary length.
  Cauchy–Schwarz on the boundary gives \(L(r)^2\le8\pi^2 r S'(r)\), so integration of \(S'/(S-n)^2\) where \(S>n\) gives the additive \(O(1/\log(1+\eta))\) in (7).
  Constant quotients have zero area.
* With all entries nonzero as functions, the row quotients at \(0,\infty,-1\) and common atoms bound each row mass on \(4E\) by \(O(1+n_0(64E))\).
  The [disk potential](../../claims/Yin_C_G0345_v904.md#area) has kernel at most \(\log(8r/|z-w|)\) in the inner quarter of a disk \(E\) of radius \(r\), with integral \(O(r^2)\) for each source.
  Thus both harmonic normalization losses are bounded at one point there by \(O(1+n_0(64E))\).
  In each row two moduli reach half its maximum, so a cross-product with distinct indices has a lower bound exponential in the negative of that cost.
  Jensen on the disk of radius \(2r\) about the point has weight at least \(\log(8/5)\) on \(E\) and boundary log norm at most \(\log(2\sqrt2)\).
  This bounds one [cross-product area](../../claims/Yin_C_G0917_v20.md#local) without a determinant count.
  The other two maps at \(0,\infty,1\) contribute at most two such counts, as cancellation preserves the required original zeros.
* In [v20 (13)–(16)](../../claims/Yin_C_G0917_v20.md#center) the central values and common zeros cost \(O(1+K_0)\) by Jensen.
  Substitution by a power \(h\) with depth \(s/h\) preserves \(Js\) and the weighted counts, since each nonzero root has \(h\) distinct lifts at depth divided by \(h\).
  For each tuple one can make every inner mean at depth \(1/4\) within one of its central value, bounding the contribution from depths at least \(1/2\) by two per pair.
  For centers of depth \(t\), a point of depth \(v\) in the enlarged disk satisfies \(v/(1+\rho\eta)<t<v/(1-\rho\eta)\).
  The [weight bounds](../../claims/Yin_C_G0917_v20.md#averaging) therefore compare \((v-s)_+\) from below and \((v-s/2)_+\) from above with factors tending to one for \(\rho=1,1+\eta\) respectively.
  The fixed enlargement \(64\) charges only row zeros, with absolute cost \(O(K_0)\).
* The constant term of the local bound through \(t=16/J\) costs \(O_\eta(1+\log(1/(Js)))\).
  On [deeper disks](../../claims/Yin_C_G0917_v20.md#deep) denominator zeros charge row zeros.
  Each mean loss after harmonic division is at most \(h_s(X_l,Y_l)-\log|X_l(0)|\), where \(X_l(0)\) before harmonic division is a nonzero integer.
  Their sum is at most \(W(s)\), the sum of the pair means.
  The fraction exceeding the loss threshold \(Jt/16\) in any pair is at most \(\min(1,16W(s)/(Jt))\), whose integral against \(dt/t\) is \(O(1+\log(2+W(s)))\) on this range.
  On the remaining disks the half-radius Poisson ratio three and vanishing order at least \(J/2\) leave decay exponent \(9/32-\eta>1/4\) in \(Jt\).
  The derivative bound costs the reciprocal disk radius, canceled after squaring and integrating over the disk.
  The resulting \(O(e^{-Jt/2})\) area per disk is integrable against \(dt/t\) with bounded cost.
  None of these additive constants multiplies the determinant term.

The two nonzero constant vectors are proportional.
Dividing by a column nonzero in both at zero gives equal orders truncated at \(J\).
If any coordinate has order at least \(J/2\), both corresponding orders reach this threshold, even if one is infinite.
In each row, pair this entry with the chosen column.
The remaining entry is nonzero at zero and supplies the third value \(-1\) for pair \(12\) or \(1\) for \(13,23\).
Thus (12) applies with \(\kappa=0\) and the logarithm of the mean can be absorbed.
An identically zero coordinate leaves just the other member's radial measure, at most its cost.
The whole row maximum loses at most a factor two, so all cross-product means have the claimed upper bound.

Otherwise at most one common order \(r_l\) is positive.
Removing \(z^{r_l+r_m}\) from each cross pair gives equal nonzero integer constants, difference order \(J-r_l-r_m>J/2\), unchanged quotients and total cost \(2K_0\).
Each mean is nonnegative.
By [v20 (18)](../../claims/Yin_C_G0917_v20.md#orders), averaging the three Jensen bounds gives \(Z_D^*(s/2)\le W(s/2)/3+\log2+1/2\), since \(Js\le1\) and \(|[z^J]D|\ge1\).
With \(\eta=1/1024\), \(w=(1+\eta)\eta\), the two weight comparisons give coefficient at most
\[
 \frac{2(1+\eta)^5(1+w)^2}{3(1-\eta)^2(1-w)^3}<\frac34
\]
on \(W(s/2)\).
Absorbing \(W(s)/8\) leaves a contraction below \(6/7\).
Iteration from any allowed \(s\) has remainder at most \((6/7)^nW(0)\to0\) for each fixed tuple, while the geometric sum with added \(n\log2\) is uniform.
Restoring each monomial subtracts \((r_l+r_m)s\).

With \(H_a,H_b,K_{lm}\) as in v64, two moduli of the second row reach \(H_b/2\), so some \(K_{lm}\ge H_aH_b/2\).
The other two are at least \(|D|/2\).
The product lower bound with divisor eight is correct, and every log maximum is integrable since at least one member is nonzero as a polynomial.
At \(s=1/\max(H,J)\), \(m_s(D)\ge-Js\ge-1\), also giving a uniform lower bound for each cross mean.
Thus the sum of the two row heights is bounded above by the sum of the three cross means plus \(2+\log8\).
The heights are nonnegative by the nonzero integer constants and decrease weakly with \(s\).
Passing to \(1/H\ge s\) gives v64 (2) with exactly \(\log^+(H/J)\) for every real \(H\ge1\).
Comparison to the constant row costs at most another copy of the original costs by Jensen.
If its determinant vanishes identically, the member with larger constant modulus dominates everywhere by proportionality.
Its radial measure is at most its boundary cost.
This verifies v64 (3) including the possible zero sum.

### Agreement and normalization, lines 10–81

I used natural logarithms and probability arclength, with total measure including the leading coefficient.
For \(F=z^l(F_l+\cdots)\ne0\),
\[
 m_s(F)=\log|F_l|-ls+
   \sum_{0<|\alpha|<e^{-s}}\log(e^{-s}/|\alpha|),
\]
with multiplicity and zero weight for circle roots.
Thus \(K\ge1\), and \(\mathcal M(0)=0\) only omits a cost.
For the application to v65 write \(D=AQ-BP\ne0\), so \(J=\operatorname{ord}_0 D\ge j\).
For \(d=0\) the model is the constant vector, including a possible zero member or sum.
Each nonzero constant costs at most its corresponding original measure.
In v64 (2) take \(H=j\le J\), so the spacing term vanishes and \(K_0\le2(K-1)\).

For \(d\ge1\) assume (3) and \(j>4d\), justified by the constants below.
Normalization by a nonzero constant component fixes a unique scalar.
Using \(H=A/P\) when \(P(0)\ne0\) gives \(B-HQ=-(AQ-BP)/P\).
Using \(H=B/Q\) otherwise gives \(A-HP=(AQ-BP)/Q\).
In both cases the denominator is a unit at zero and \(H(0)=1\).
This gives (5) without dividing by the possibly vanishing \(B\).
Every nonzero model entry, including the sum, has order at most \(d<j\) and its partner has the same order and initial coefficient.
A zero member or zero sum of a coprime model forces \(d=0\).
An identically zero actual sum here would force the model sum to vanish and then the determinant to vanish.

Use v64 (3) with \(H=4d\), where its cost is \(K-1\).
Since \(\log(4d)\le2\log(2+d)\), fix an absolute \(L\ge1\) such that \(0\le H_0\le LE\).
The [common denominator](../../claims/Yin_C_G0147_v199.md#separation) requires only its analytic construction on the scaled disk.
The boundary log maximum is integrable even at shared zeros.
Its analytic Poisson integral has harmonic real part and can be taken real at zero, giving the zero-free exponential with the asserted center and harmonic means.
On the unit disk an interior root \(\alpha\) can be reflected because
\[
 |1-\bar\alpha\zeta|^2-|\zeta-\alpha|^2
       =(1-|\alpha|^2)(1-|\zeta|^2).
\]
Exterior factors have harmonic logarithms, and circle factors have the required boundary logarithm by the \(L^2\) radial limit of the series with coefficient moduli \(1/n\).
Positivity of the kernel gives both modulus bounds by one, hence the bound two for the sum.
No arithmetic property of the dilated entries is needed.

### Initial minors and the adjugate, lines 83–131

For shifts \(l_k\), the row and column scaling multiplies the determinant by \(r_0^{m(m-1)/2-\sum_k l_k}\).
The scaled column is the truncation of \(z^{l_k}F(r_0z)\).
Multiplication by \(O(r_0z)\) on the truncated space has determinant \(e^{mH_0}\).
Orthogonality on circles of radius \(\rho<1\) bounds the sum of squared moduli of the first \(m\) remaining coefficients weighted by \(\rho^{2i}\) by one.
Letting \(\rho\uparrow1\) suffices for these finite lists.
Orthogonal projection off preceding columns preserves the determinant and decreases lengths, with determinant zero in the dependent case.
Undoing the scaling drops only \(r_0^{\sum_k l_k}\le1\).
Since \(m\le3d\) and \(m(m-1)/(8d)\le(2d+1)/4\), (6) holds with \(C_3=3L+1\).

A relation for \(T_d\) descends through the unit \(H\) modulo \(z^{2d}\) to a polynomial of degree at most \(2d-1\), hence to an exact syzygy of \(P,Q\).
Every such syzygy is a multiple of \((Q,-P)\) by coprimality over \(\mathbb C\), and the degree restriction excludes a nonzero multiple.
Thus the integral \(\Delta\) has \(|\Delta|\ge1\).
In the enlarged matrix \(j\ge2d+1\) puts \((Q,-P)\) in the kernel.
Deleting the unshifted \(B\) leaves only \(A(0)\) in the first row and then \(T_d\) after shifting down.
Deleting the unshifted \(A\) similarly gives the minor \(\pm B(0)\Delta\).
One of these two minors proves full row rank, and comparison at its constant component fixes the signed vector of minors as \(\pm\Delta(Q,-P)\).
This works with one zero constant and with nonprimitive constants.
It establishes rationality before any use of valuations.

The last column of the adjugate solves \(T_d x=\Delta e_{2d}\) in one-based coordinates.
Its cofactors delete the last row, leaving exactly the initial \(2d-1\) rows covered by (6), also for \(d=1\).
Multiplication by \(H^{-1}\) modulo \(z^{2d}\) fixes \(\Delta z^{2d-1}\), and the degree bound gives the exact second identity of (7).
At most \(4d+2\) coefficients, each bounded by \(e^{C_3dE}\) after any division by \(\Delta\), give (8) with \(C_4=C_3+2\).

### Finite prime reduction, lines 133–168

Dividing by \(z^{2d-1}\) leaves the integral \(H^\#\) with constant \(\Delta\) and agreement with \(\Delta H\) below \(m_*=j-2d+1\).
Multiplication by \(P,Q\) and (5) give both congruences (9).
For a denominator prime \(p\) of \(P\), put \(e=v_p(\Delta)\) and \(a=-\min_l v_p([z^l]P)\) with \(v_p(0)=+\infty\).
Then \(1\le a\le e\) since \(\Delta P\) is integral.
The first nonzero coefficient of \(P_p=p^aP\) modulo \(p\) occurs at some \(b\le d\).
Put \(N_k=m_*-kd\) for \(0\le k\le e+1\).
For \(k\le e\), suppose the coefficients of \(H^\#\) below \(N_k\) are divisible by \(p^k\).
Divide just this truncation by \(p^k\) in \(\mathbb Z_{(p)}[z]\).
Its product with \(P_p\) below \(N_k\) is divisible by \(p^{e+a-k}\) by (9), since omitted coefficients cannot enter.
As \(e+a-k\ge1\), reduction modulo \(p\) forces the divided truncation to vanish below \(N_k-b\ge N_{k+1}\).
This starts at \(k=0\) and works even for \(b=d\) and \(p=2\).
By (8),
\[
 N_{e+1}\ge j-3d+1-C_3d^2E/\log2>0
 \qquad\text{if}\qquad c_2\ge4+C_3/\log2 .
\]
This would make \(p^{e+1}\mid\Delta\).
The same reasoning with \(Q,B\) excludes every denominator of \(Q\).
There is no rescaling after (1).

### One circle for all entries, lines 170–215

In \(\zeta=z/r_0\) each removed product is finite.
Its modulus tends uniformly to one on circles approaching the boundary, so after analytic cancellation the maximum principle on increasing subdisks gives \(|q|\le1\) for the zero-free quotient.
This limit is for each fixed polynomial and the resulting bound is uniform.
A zero on the boundary is left alone.
For \(\gamma=\alpha/r_0\) one has \(u_\gamma=\log(r_0/|\alpha|)>0\).
Thus the sum over nonzero interior roots is at most \(m(F)-\log|F_l|\le m(F)\).
The product of the disk factors' moduli at the center is \(e^{-\sum u_\gamma}\), giving the sign
\[
 0\le-\log|q(0)|=H_0+\log2+lt_0-\log|F_l|-\sum u_\gamma
             \le (L+1)E .
\]
The Poisson bound on a circle of radius \(R>e^{-v}\) inside the unit disk costs \((R+e^{-v})/(R-e^{-v})\) times this central value.
Letting \(R\uparrow1\) gives \(1+2/(e^v-1)\le3d\).
The monomial costs at most \(lv\le2\).

The squared factor modulus equals
\[
 1-\frac{(1-|\gamma|^2)(1-|\zeta|^2)}{|1-\bar\gamma\zeta|^2}.
\]
It is smallest at equal angles.
Factoring \(e^{-\min(u,v)}\) out of \(|e^{-u}-e^{-v}|\) gives the displayed loss, equivalently the log of the ratio of hyperbolic sines.
The decrease of \((1-e^{-x})/x\) bounds it by
\(\min(u,v)+\log(1+2\min(u,v)/|u-v|)\).
The average with respect to \(d\,dv\) on \([1/d,2/d]\) is at most \(12du\).

* For \(du<1/2\) it is at most \(u+4du\le5du\).
* For \(du>4\) it is at most \(2/d+8/(du)\le4<du\).
* For \(x=du\in[1/2,4]\), \(y=dv\in[1,2]\), the integrand is at most \(2+\log5+\log^+(1/|x-y|)\).
  The singular term has integral at most \(2\int_0^1-\log t\,dt=2\), so the average is less than \(6\le12x\).

Summing the worst angular losses before choosing \(v\) costs at most \(12d(K-1)\) on average.
One finite value at most this bound works simultaneously for the three polynomials and all angles, avoiding every singular radius.
Together with the harmonic and monomial losses this gives (10) with \(C_5=3L+17\), independent of the actual degrees, multiplicities and distances between roots.

### Transfer, thresholds and limits, lines 30–56 and 217–247

The normalized numerator \((\alpha A+\beta B)/O\) has order \(2d-1\) and supremum at most \(e^{C_4dE}\).
Dividing by the monomial on circles increasing to \(r_0\) costs \(e^{(2d-1)/(4d)}<e^{1/2}\).
Thus \(C_6=C_4+1\) suffices for \(\widetilde H/O\).
Each model entry has supremum at most \(e^{C_4dE}\) there by (8), including the sum.
Hence \(C_7=C_6+C_4+2\) suffices for every normalized difference.
Its order at least \(m_*\) by (9) yields the factor \((e^{-t}/r_0)^{m_*}=e^{-m_*v}\), also for an identically zero difference.

One simultaneous choice is
\[
 c_2=\max\{4+C_3/\log2,\ C_5+C_7+3\},
 \qquad c_1=2c_2 .
\]
These choices depend only on the absolute height constant.
For \(d\ge1\), (3) gives \(j>4d\) and \(m_*v\ge c_2dE-2\ge(C_5+C_7)dE+\log2\).
Thus the error is at most half the lower bound in (10), giving \(|\widetilde H F_0|\le(3/2)|F|\) on this circle.
The polynomial \(\widetilde H\) has constant one, hence \(m_t(\widetilde H)\ge0\).
Additivity and Jensen give \(m_t(F_0)\le m(F)+\log2\).
Each linear factor contributes at most \(t\) to \(m(F_0)-m_t(F_0)\), including a root at zero, and \(dt\le9/4\).
The total model cost is at most \(K-1+3(\log2+9/4)\).
The two triples are now integral and nonzero at zero, with \(K_0\le2(K-1)+3(\log2+9/4)\).
Using v64 (2) at \(H=j\le J\) gives (4) with no spacing loss.

For \(K>\log(2+j)\), v64 (3) at \(H=j\) already gives the original height in (2).
Otherwise the premise of (2) gives \(d\le j\), hence \(E\le2\log(2+j)\) and (3) follows.
The large-\(K\) case can itself satisfy (3).
For instance take \(B=Q=1,\ P=j+3+z,\ A=P+z^j\) for large \(j\).
Then \(d=1\), the discrepancy has order \(j\), and \(K=1+\log(j+3)+\log(j+4)\) by absence of roots in the closed unit disk for \(A,C\).
This exceeds \(\log(2+j)\) and is \(o(j)\).

Exact coincidence removes the nonzero determinant required in v64 (2).
The last warning about a quotient of two rows concerns the same degree and order control.
For \(j>d+1\), put \(R=1+z^{d+1}\) and take rows \((R+z^j,1),(R,1)\).
Their quotient agrees with one to order \(j\), yet for either numerator \(F\) the coefficient of \(z^{d+1}\) in \(FQ-P\) is one whenever \(\deg P,\deg Q\le d\) and \(Q(0)=1\).
Thus the extra individual agreement cannot be inferred even at arbitrarily large \(j\).

### Source completeness and inspection limits

I found no unresolved source premise at these uses.
I used [Den09, §1](../literature/Den09/Yin_U001.md#mahler-measure) only for the total measure convention.
I inspected [Hay59, Part I, §1.2, pp. 1–4](../../literature/pdf/Hay59--tifr17.pdf#page=8) and [ABR01, pp. 12–15](../../literature/pdf/ABR01.pdf#page=20) in the retained editions.
I accept the centered corollary (1.2) after monomial removal, including boundary zeros, independently of the defective general display in Hay59.
ABR01 (1.15)–(1.16), Theorem 1.17, Proposition 1.20 and Theorem 1.21 give the positive mass-one kernel and reproduction on the smaller closed disks where the harmonic function is continuous.
For the determinant calculation in line 95, the classical attribution is Hadamard's inequality, [Elkies, Math 155, February 5 and 8, theorem following (1.26)](https://people.math.harvard.edu/~elkies/M155.15/notes.html), as checked in [R1567](Yin_R_G1567_v1.md#finding).
Its real row version applies by transposition since the even boundary datum gives real Taylor coefficients of \(O\).
The projection argument also works over \(\mathbb C\).

I checked [BR10, Chapter 7, Corollary 1.2, p. 122, lines 2502–2504](../../literature/pdf/BR10.pdf#page=134) in the 2010 manuscript.
It assumes integrality of every Taylor coefficient of a reduced rational function over \(\mathbb Q\) with denominator constant one.
The [prime argument in C147 v201](../../claims/Yin_C_G0147_v201.md#poles) uses the domain of series over the residue field.
These are attribution and comparison only.
The finite truncation argument in v65 supplies its own proof.
The citation noted as missing in [R1477](Yin_R_G1477_v1.md#finding) is present in the inspected v201 passage.
I checked the current v199 and v201 passages directly and compared [R1473](Yin_R_G1473_v1.md#finding) and R1477 only at those steps.

The first 32,870 bytes of v20 and 35,016 bytes of v25 match the candidate hashes in [R1514](Yin_R_G1514_v1.md#finding) and [R1544](Yin_R_G1544_v1.md#finding) respectively.
I compared their checks of the local area, the integrated estimate and both order cases.
For Ahlfors (1935), §21 (B₁), p. 181, and §26, pp. 188–189, I relied on the recorded source inspections in R1514 and [R1543](Yin_R_G1543_v1.md#finding) at the disk scope above.
The area ratio is unchanged by the spherical length convention, which affects only the error constant.
For Cherry and Eremenko, math/0607743v2, §3, Theorems 3.1–3.2, pp. 4–5, I used the normalization \(2dd^c=\Delta/(2\pi)\) in measure notation as checked in [R1503](Yin_R_G1503_v1.md#finding) and R1514.
I accept those inputs at statement and application depth without a fresh inspection of those originals or a recursive audit of the source proofs.
There is no dependence back on the rational agreement estimate.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [v65 statement](../../claims/Yin_C_G0917_v65.md#statement) | Lines 10–56, all hypotheses and conclusions (1)–(4), separate thresholds, degree zero, large cost and reduction of (2). |
| [Finding](#finding) | [v65 normalization](../../claims/Yin_C_G0917_v65.md#normalization) | Lines 61–81, (5), both choices of unit, orders, sum, initial height and scaled analytic denominator. |
| [Finding](#finding) | [v65 minors](../../claims/Yin_C_G0917_v65.md#minors) | Lines 86–131, (6)–(8), scaling, ranks, signed minors, rationality, last adjugate column and coefficient bounds. |
| [Finding](#finding) | [v65 integrality](../../claims/Yin_C_G0917_v65.md#integrality) | Lines 136–168, (9), both congruences, finite truncation at every prime and strict surviving length. |
| [Finding](#finding) | [v65 circle](../../claims/Yin_C_G0917_v65.md#circle) | Lines 173–215, (10), finite factors, center, harmonic and angular estimates and simultaneous radius. |
| [Finding](#finding) | [v65 transfer](../../claims/Yin_C_G0917_v65.md#transfer) | Lines 220–247, error, absolute constants, three radial transfers, heights, exact coincidence and quotient limitation. |
| [Finding](#finding) | [v64 conventions](../../claims/Yin_C_G0917_v64.md#statement) | Lines 15–23 only, probability means and zero cost. |
| [Finding](#finding) | [v64 comparison](../../claims/Yin_C_G0917_v64.md#separate) | Proof of (2) for arbitrary integral triples and (3) for one row at all allowed scales, including zero coordinates. |
| [Finding](#finding) | [v25 variable radius](../../claims/Yin_C_G0917_v25.md#targets) | Upper argument for (19) only, its use for all cross pairs, both order cases and uniform iteration. |
| [Finding](#finding) | [v20 comparison](../../claims/Yin_C_G0917_v20.md#determinant) | (4)–(5) over the rationals, every cross pair and first coefficient. |
| [Finding](#finding) | [v20 area](../../claims/Yin_C_G0917_v20.md#ahlfors) | (6)–(7), metric, disk hypotheses, common atoms and distinct counts. |
| [Finding](#finding) | [v20 local estimate](../../claims/Yin_C_G0917_v20.md#local) | (8)–(9), loss on two rows and coefficient two. |
| [Finding](#finding) | [v20 radial estimate](../../claims/Yin_C_G0917_v20.md#radial) | (10)–(12) for the two constructions over the rationals. |
| [Finding](#finding) | [v20 center](../../claims/Yin_C_G0917_v20.md#center) | (13)–(14), origin, power substitution and weighted counts. |
| [Finding](#finding) | [v20 averaging](../../claims/Yin_C_G0917_v20.md#averaging) | (15)–(16), factors in the contraction and row zero costs. |
| [Finding](#finding) | [v20 deep disks](../../claims/Yin_C_G0917_v20.md#deep) | (17), denominator losses, exceptional sets and integrated decay. |
| [Finding](#finding) | [v20 orders](../../claims/Yin_C_G0917_v20.md#orders) | High and infinite orders, common orders, (18) and contraction for variable starting depth. |
| [Finding](#finding) | [Disk potential](../../claims/Yin_C_G0345_v904.md#area) | Green kernel and its area integral in the v20 local estimate only. |
| [Finding](#finding) | [Common denominator](../../claims/Yin_C_G0147_v199.md#separation) | Analytic majorization and coefficient norms on the scaled disk, including common boundary zeros. |
| [Finding](#finding) | [Infinite series](../../claims/Yin_C_G0147_v201.md#poles) | Prime reduction and attribution only, without invoking the meromorphic series theorem. |
| [Finding](#finding) | [Mahler convention](../literature/Den09/Yin_U001.md#mahler-measure) | Natural logarithm and probability Haar measure. |
| [Finding](#finding) | [Centered Jensen](../literature/Hay59/Yin_U001.md#hay59-u001) | Part I, §1.2, (1.2), initial monomials, boundary zeros, multiplicity and signs. |
| [Finding](#finding) | [Poisson formula](../literature/ABR01/readme.md#selected-poisson-attribution) | Disk kernel, reproduction and positive harmonic estimate on smaller circles. |
| [Finding](#finding) | [BR10](../../literature/pdf/BR10.pdf#page=134) | Chapter 7, Corollary 1.2, infinite-series attribution only. |
