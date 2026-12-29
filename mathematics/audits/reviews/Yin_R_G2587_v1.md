---
author: Yin
---

# Independent review of the quadratic gap and finite changes of a small irreducible trace

<a id="finding"></a>
## Finding on the whole claim

At 2026-12-29T05:14 UTC I found the full [C965 v14 statement](../../claims/Yin_C_G0965_v14.md#statement) and its proof valid.
The same absolute gap works for all the indicated integer parameters and complex polynomial pairs above the threshold.
The enumeration concerns each fixed irreducible input in the stated measure range, including measure zero.

I worked as an isolated Codex reviewer for Sheng Yin with no role in developing the argument.
I first read the candidate with SHA-256 `A5BC661AEAE46FFD2828B0DFEF89C5133999A3153DB9B1534265C59F574B9668` and the necessary earlier mathematical passages.
I reported my initial judgment before consulting earlier assessments, reviews or the two parallel inputs v12 and v13.
I noted that descent from complex to rational coefficients follows by finite-dimensional elimination.
The author made this routine step explicit, as also done in v13 for a rational germ.
I reread the resulting text with SHA-256 `CDC5CBEEAA08DD4C8AD6F2CF64D465C6F1C7B32E04AB30687619D0861CE6D532` before assessment and verified that deleting just the three added sentences recovers the first digest.
This finding covers the latter text, including that clarification and both parallel inputs at their uses.

### Uniformity in the parameters

Changing the sign of \(h\) interchanges the quadratic forms.
For \(h>0\) the roots of \(x^2-hx+c\) are \(\alpha\) and \(\operatorname{sgn}(c)\beta\), with \(0<\beta<\alpha\).
Thus the two products use all four distinct fibers exactly once.
Their constant terms are one, so each fiber has nonnegative logarithmic measure even with zeros on the circle.
By additivity the maximum of the two product measures dominates each of the four fiber measures.
Failure of a single absolute lower bound would therefore give the proposed sequence, allowing both parameters and both degrees to vary.

The coefficients of \(D(B/A)=N\) with \(D(0)=1\) give rational augmented rows in a fixed finite-dimensional space for each input.
A finite basis has the given complex solution and therefore a rational solution by elimination, which satisfies every row.
After reduction to a primitive integral denominator \(U_0\), the numerator \(V=U_0(B/A)\) is integral.
A polynomial Bézout identity gives \(k/U_0\in\mathbb Z[[z]]\) for a nonzero integer \(k\).
Reduction modulo each prime divisor of \(k\) permits cancellation one factor at a time because \(U_0\) stays nonzero and the series ring over the residue field is a domain.
This gives \(U_0(0)=\pm1\), hence the required normalization.
Coprimality persists over \(\mathbb C\), so cross multiplication yields the common polynomial factor \(C\).
Its constant term is one and its measure is nonnegative.
The reduced numerator still has positive order and its sign can be chosen to give a positive integral initial coefficient.

For \(-\alpha,\alpha,\beta\) the diameter is \(2\alpha\) and the minimum distance is \(\min(h,\sqrt{h^2-4c})\ge1\).
In C345 v991 the leading determinant contributes \(\log(Db)\) for diameter \(D\) and order \(b\), cancelling the term of that size before the height iteration.
The final coefficient bound uses only \(v\ge1\) and those three fibers.
Thus (9) gives \(2\alpha\ll e^{2\mu}(1+3\mu)\) without a lower bound on the number of roots of an auxiliary polynomial.
Now \(h<2\alpha\) and \(|c|=\alpha\beta<\alpha^2\) leave a finite set on a tail, so one pair recurs on an infinite subsequence.

The four punctures are now fixed reciprocals, with the same based cover and positive derivative \(R\) in v9, v12 and v13.
By v12, \(R<8/5<\varphi=(1+\sqrt5)/2\).
With \(q=4\), v9 gives eventual leading coefficient \(v=\pm1\) and one map on a further subsequence with agreement through \(kb\) eventually for each fixed \(k\).
The map forces \((h,c)=(4,3),(2,-3)\) or \((2,-1)\) by v12.
The first two yield \((\alpha,\beta)=(3,1)\) and the last yields \((1+\sqrt2,\sqrt2-1)\).
The odd theta quotient in v13 realizes the required map in each case and uniqueness in v12 identifies it with the extracted map.
The first discrepancy \(N\) is finite by the nonrationality argument of v13 and satisfies \(N>kb\) eventually for every fixed \(k\) on this same subsequence.
This is exactly the excluded limit \(N/b\to\infty\) in v13, with no relative rate condition on \(\mu\).
In particular no uniform estimate for varying theta quotients is needed.
For \(\alpha\le2\), the example has integral series \(z/(1+z^2)\) and fibers \(1-yz+z^2\) with both roots on the circle, including the double roots at \(y=\pm2\).

### The dependent changes

The lower bound in v8 on the larger of the two measures allowed large outputs for a small input and gave no bound on their count.
Its factorization applies after ordering the parts so that the first is a rational multiple of the second with multiplier of modulus less than one, possibly zero.
The monic divisor \(K\) divides both traces, and the reduced traces have equal positive degree since the larger part remains nonzero of lower degree.
Irreducibility of the original input forces \(K=1\) in either ordering.
A common nonconstant factor of \(A_1,B_1\) would also contradict irreducibility.
The integral coefficients, primitivity and opposite parities in (4) follow from the coprime squares of v8.

In the positive definite case the two or three squares in v2 use nonzero integral polynomials of nonnegative mean logarithm after lifting.
The arithmetic-geometric mean gives respectively \(\log2\) and \(\log(3/2)\), including the two-square case \(h=0\).
A square discriminant, including zero, gives two integral factors of degree \(n>0\) because its square root has the parity of \(h\).
The negative coefficient of \(B_1^2\) in (4) occurs only with nonzero mixed coefficient, so the remaining cases have \(h>0\).

The lifts have integral coefficients, \(A(0)=1\) and \(\operatorname{ord}_0 B=n-\deg B_1>0\).
Their parities give \(A(-z)=A(z)\) and \(B(-z)=-B(z)\), so both product measures equal \(m(P)\).
The gap forces \(\alpha\le2\).
For \(c>0\), \(h\ge3\) and the nonsquare discriminant exceeds one, contradicting \(\alpha\le2\).
For \(c<0\), \(h<\alpha\le2\) forces \(h=1\), and \(1+4|c|\le9\) leaves only \(c=-1\) after excluding the square.
This determines the second form as the input and forces \(h_0=0\) in the first.
The difference \((A_1^2+B_1^2)^2-(A_1^2-B_1^2)^2=4(A_1B_1)^2\) gives the unique weight since \(A_1B_1\ne0\).
It also verifies the converse, and the monic square root fixes the output independently of the representation.
The two-square bound applies to the output.
The example \(t^2+t-1\) has discriminant five and lift \((z^5-1)/(z-1)\) of measure zero.

### Enumeration and records

A zero input part \(O\) forces dependence for every change, whereas the classified input has \(O=A_1B_1\ne0\).
Otherwise \(\gcd(E,O)=1\) follows from irreducibility and the degree of \(O\).
For \(\lambda\ge1\) interpolation at \(g+1\) integer nodes bounds \(O'\).
For every \(O'\ne\pm O\), the coefficient of a negative power in the Laurent expansion of v1 gives a nonzero polynomial that vanishes at every admissible rational weight.
For \(0<\lambda<1\) the same nodes bound \(E'\).
With \(C=E^2-E'^2\ne0\), independence of \(C,O^2\) gives the finite divisor search of v2 using \(C(O^2)'-O^2 C'\), where the derivatives are in \(t\).
For \(C=\kappa O^2\) with \(\kappa<0\), the multiplier of \(O\) has modulus below one and denominator dividing the content of \(O\).
The positive case produces the explicit families of v2 with nonzero dependent output part, already excluded.
These finite tests need no value of \(\epsilon\) and no measure bound on the output.

By the strict minimum in C933 v35 a reducible record would have a lower-degree integral factor of positive measure no larger than its own.
Below Smyth's threshold the record is reciprocal, and neither \(1\) nor \(-1\) can be a root of this irreducible polynomial of positive measure.
The integral trace representation follows by pairing inverse powers of \(z\) and using the recurrence for \(z^j+z^{-j}\).
Every factorization into monic positive-degree trace factors lifts to one of the record, so \(T\) is irreducible.
The finitely many record degrees below four may be excluded by taking the measure sufficiently small.

### Sources and limits

I matched the mathematical texts before assessment, with one final newline, of C965 v1, v2, v8, v9, v12, v13, C345 v991 and C933 v35 to the reviewed digests in the findings below.
I checked the cited arguments and their use here, drawing on the selected independent reviews for the earlier proofs.
The J221 program and documentation match the hashes in R2586, whose reproduction and interval checks I used without rerunning the program.
I checked the current normalization paragraph of C147 v201 directly.
It now credits Berstel and Reutenauer, Chapter 7, Corollary 1.2, printed page 122, as identified in R1477.
I used that earlier finding for attribution only.

I accept the recorded Den09 convention of total natural logarithmic measure, Hay59 Part I §1.2 (1.2) with boundary zeros and Smy71 page 169 for the monic irreducible record below the strict multiplicative threshold.
I found no unresolved source issue for these uses.
I did not re-audit original external proofs, unrelated parts of the earlier claims or the discovery history.
The finding gives no numerical gap, uniform count of independent changes, example on a positive strict record or completion of Lehmer's problem.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Question](../../claims/Yin_C_G0965_v14.md#origin) | Input alone versus the earlier maximum over input and output. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0965_v14.md#statement) | All quantifiers, both sides of the threshold, the changes as pairs, the converse and the record scope. |
| [Finding](#finding) | [Uniform gap](../../claims/Yin_C_G0965_v14.md#gap) | All four fibers, rational descent in the clarified text, removal of common factors, bounded parameters, both exceptional surfaces and sharpness. |
| [Finding](#finding) | [Dependent parts](../../claims/Yin_C_G0965_v14.md#dependent) | Both orderings, zero parts, discriminant cases, lifts, uniqueness, converse, output measure and example. |
| [Finding](#finding) | [Finiteness](../../claims/Yin_C_G0965_v14.md#finite) | Coprimality, effective enumeration, exclusion of every infinite family and scope for strict records. |
| [Finding](#finding) | [Measure](../literature/Den09/Yin_U001.md#mahler-measure) | Total logarithmic circle mean, additivity and the one-variable root formula. |
| [Finding](#finding) | [Jensen](../literature/Hay59/Yin_U001.md#hay59-u001) | Constant term one, nonnegative mean and boundary roots with multiplicities. |
| [Finding](#finding) | [Denominator](../../claims/Yin_C_G0147_v201.md#poles) | Local proof of Fatou's lemma for an already rational integral series. |
| [Finding](#finding) | [Generators](../../claims/Yin_C_G0345_v991.md#statement) | Coprimality, constants, order, leading coefficient and measure conventions. |
| [Finding](#finding) | [Coefficient estimate](../../claims/Yin_C_G0345_v991.md#coefficients) | Bound (6) at the first differing coefficient with \(w=0\). |
| [Finding](#finding) | [Annulus](../../claims/Yin_C_G0345_v991.md#annulus) | Uniformity of (8) for the interpolated third fiber. |
| [Finding](#finding) | [Three values](../../claims/Yin_C_G0345_v991.md#triple) | Absolute (9), separation at least one and independence of the generator degrees. |
| [Finding](#finding) | [Pencil assumptions](../../claims/Yin_C_G0965_v5.md#statement) | Four fixed finite distinct values, covering normalization and order. |
| [Finding](#finding) | [Integral series](../../claims/Yin_C_G0965_v9.md#statement) | Existence of a normalized integral map, sign and agreement for every fixed multiple of \(b\). |
| [Finding](#finding) | [Initial coefficients](../../claims/Yin_C_G0965_v9.md#compression) | Unit sign and eventual support at multiples of the leading order. |
| [Finding](#finding) | [Diagonal extraction](../../claims/Yin_C_G0965_v9.md#series) | A single further subsequence and a single map for every fixed order. |
| [Finding](#finding) | [Reflection](../../claims/Yin_C_G0965_v9.md#uniqueness) | Oddness below the golden ratio on a symmetric surface. |
| [Finding](#finding) | [Parameter test](../../claims/Yin_C_G0965_v12.md#statement) | Strict covering bound, three pairs, two puncture sets and uniqueness per set. |
| [Finding](#finding) | [Theta quotients](../../claims/Yin_C_G0965_v13.md#statement) | Existence, fixed parameters and exclusion of (2) with no relative rate assumption. |
| [Finding](#finding) | [Nonrationality](../../claims/Yin_C_G0965_v13.md#rational) | Rational descent comparison and finiteness of the first disagreement after substitution. |
| [Finding](#finding) | [First disagreement](../../claims/Yin_C_G0965_v13.md#corner) | Divergence of the order ratio and strict contradiction from the fixed model. |
| [Finding](#finding) | [Previous gap](../../claims/Yin_C_G0965_v8.md#statement) | Comparison with the earlier bound on the larger of the two measures. |
| [Finding](#finding) | [Factorization](../../claims/Yin_C_G0965_v8.md#reduction) | Interchange, gcd, integrality, parity and the two forms including one zero part. |
| [Finding](#finding) | [Classification](../../claims/Yin_C_G0965_v2.md#statement) | Finiteness outside (4) and the nonzero proportional output part within (4). |
| [Finding](#finding) | [Interpolation](../../claims/Yin_C_G0965_v2.md#height) | Integer node count and recovery of bounded polynomial coefficients. |
| [Finding](#finding) | [Finite search](../../claims/Yin_C_G0965_v2.md#pencil) | Separate weight ranges, finite divisor search and proportional lattice. |
| [Finding](#finding) | [Families](../../claims/Yin_C_G0965_v2.md#forms) | Positive proportional case, primitivity and exhaustive parameterization. |
| [Finding](#finding) | [Definite form](../../claims/Yin_C_G0965_v2.md#records) | Two and three squares, including the zero mixed coefficient and the output estimate. |
| [Finding](#finding) | [Weight recovery](../../claims/Yin_C_G0965_v1.md#weights) | Rationality and finite Laurent test at fixed nontrivial output part. |
| [Finding](#finding) | [Trace convention](../../claims/Yin_C_G0965_v1.md#exchange) | Sufficiently small strict records and the two parity parts. |
| [Finding](#finding) | [Strict minimum](../../claims/Yin_C_G0933_v35.md#records) | Definition (9), irreducibility, reciprocity and even degree at small measure. |
| [Finding](#finding) | [Trace lift](../../claims/Yin_C_G0933_v8.md#statement) | Integral trace recurrence at exponent one. |
| [Finding](#finding) | [Smyth](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Reciprocity under the strict multiplicative threshold with zero and one excluded. |
| [Finding](#finding) | [R1477](Yin_R_G1477_v1.md#finding) | BR10 source identification for the reduced fraction only. |
| [Finding](#finding) | [R2318](Yin_R_G2318_v1.md#finding) | Independent coverage of the coefficient, annulus and three-value bounds. |
| [Finding](#finding) | [R2582](Yin_R_G2582_v1.md#finding) | Independent coverage of the integral series extraction and sign conventions. |
| [Finding](#finding) | [R2586](Yin_R_G2586_v1.md#finding) | Independent covering estimates, finite reproduction of J221 and subsequent uniqueness. |
| [Finding](#finding) | [R2585](Yin_R_G2585_v1.md#finding) | Independent coverage of both theta maps and the comparison at first disagreement. |
| [Finding](#finding) | [R2581](Yin_R_G2581_v1.md#finding) | Previous gap and proportional factorization. |
| [Finding](#finding) | [R2575](Yin_R_G2575_v1.md#finding) | Enumeration, families and lower bounds for sums of squares. |
| [Finding](#finding) | [R2574](Yin_R_G2574_v1.md#finding) | Record assumptions and weight recovery. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | Independent coverage of the strict minimum and reciprocity arguments. |
