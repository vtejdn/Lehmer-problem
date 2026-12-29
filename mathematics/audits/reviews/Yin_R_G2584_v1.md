---
author: Yin
---

# Independent review of the two generators for early exponents

<a id="finding"></a>
## Finding on the whole argument

At 2026-12-29T05:02 UTC I found the full [statement and argument of C965 v11](../../claims/Yin_C_G0965_v11.md#statement) valid at the stated radii, including both endpoints of the single series conclusions.
The text before assessment had SHA-256 `C6E20B9080136487A5152CC531C6407289AA7CF6E66109972CC77EA1E9961B93`.
I worked as an isolated review agent for Sheng Yin and took no part in developing the proof.
I formed and reported my initial finding from that text and its mathematical inputs before consulting prior assessments, reviews or the background of the question.
I then checked the applicable decisions, bindings and source evidence.
The strategy and Task links give context only.

### From the pencil to finite matrices

The number of punctures stays fixed at three or more throughout, whereas \(q\) in v11 denotes the reduced denominator of \(d/s\).
The normalization \(A(0)=1\) gives \(B\) the same order and leading coefficient as \(h\).
The leading coefficient estimate of v5 and the finite tests of v9 thus apply with both bounded and growing \(b\), including a puncture at infinity.
In v9 the strict condition \(R<\varphi\) enters after the proof of the tests.
The introductory comparison in v11 uses the scale of \(W\), on which the lower triangular matrix of order two with all three entries equal to one has norm \(\varphi\).
The matrix displayed in v9 carries an additional factor \(1/R\).

Conjugating the normalized cover by a permitted rotation preserves its value and derivative at zero.
Uniqueness follows by lifting between covers and applying Schwarz, so the inverse germ has only powers \(1\bmod r\).
This gives (3) without assuming any equivariance of \(h\).
At level \(L\) each nonlinear term uses coefficients through \((L-1)b\).
Integrality bounds the number of products contributing to the nonlinear part by \(E_L\), and the convolution length bound gives \(A_L\).
For a fixed number of successive occupied offsets \(j\), the strict prefix at \(b+j\) has bounded length once the preceding coefficients have been bounded.
In the single column test each occupied offset outside the nonlinear support contributes at least one to the squared norm.
Among the first \(E_L+\lfloor R^2\rfloor+1\) occupied offsets, at least \(\lfloor R^2\rfloor+1\) would lie outside the nonlinear support, exceeding \(R^2\) by a fixed amount.
The same tests bound each selected \(W_j\) eventually by \(R+1\), giving the asserted \(B_L\) also when the number of offsets varies among the finitely many remaining counts.
For (4) a common translation makes the indices nonnegative and adding \(b\) to the outputs converts each difference \(j\) into \(b+j\).
Every required strict prefix is now bounded, and negative \(j\) gives zero.
Bounded integer lists and finitely many ways to collect the products in (3) give a finite set of coefficient values on every fixed range.

### Two generators and a fixed fraction

After stabilizing \(v\), either \(d/b\) tends to infinity on a further subsequence or it stays bounded on one.
In the latter case the first nonmultiple cannot arise from the nonlinear terms.
Since \(R_*^2=(9+\sqrt{65})/4<5\), the column at \(0,d\) forces two signs.
A first exception \(l\) to (1) would likewise give a third sign.
The lower support excludes \(l-d,l-2d\), including possible negative differences by convention.
If \(W_{2d-l}=0\), diagonal signs remove all three off-diagonal signs and the proposed vector gives \(65/15>R_*^2\).
Otherwise \(a=2d-l\) is a positive multiple of \(s\) below \(d\).
With \(c=d-a\), neither \(c\) nor \(2c\) belongs to the semigroup, since \(c<d\) is a nonmultiple and \(a+2c=l\).
This ensures six distinct indices and excludes the positive cross differences other than \(a,d,l\) in (5).
In particular \(2c-a\) in the semigroup would force \(2c\) into it.
After the sign changes the squared ratio for \(T\) is
\[
 |x+1/5|^2+438/175>5/2 .
\]
Maximizing on a pair of singular vectors gives the same block norm as the upper bound obtained by replacing \(T\) by its norm.
Since \(R_*-1/R_*=\sqrt{5/2}\), this excludes the second case with a uniform margin too.

If \(q\) and \(d/b\) stay bounded, so does \(p\), so a fixed fraction can be selected.
Reducing \(d/b=pr/q\) gives coprime \(D,e\), with \(g=b/e=\gcd(b,d)\).
At every fixed degree in units of \(g\), (1) and the prefix bounds allow diagonal stabilization with the claimed support.
The tests for \(\psi(F)\) use multiples of \(g\) with the output indices shifted by \(-b\) in (4).
The same reasoning uses \(g=b\) when \(d/b\to\infty\), with the argument sign chosen to make the derivative positive.
The scalar Toeplitz construction in v9 needs only zero constant term and contraction of all finite sections.
It gives an analytic disk lift and hence a meromorphic map with the required integral germ even at higher order or with derivative two.
Schwarz applied successively to the lift at its zero of order \(e\) gives (6).
A single extraction works for all fixed prefix sizes, with the onset allowed to depend on the size.

### Growing denominators

Distinct fixed pairs eventually give distinct indices since any collision forces \(q\) to divide the difference of the second coordinates.
If \(d/b\) tends to a positive limit, (1) gives bounded nonnegative representations on each bounded range.
If \(d/b\to0\), a fixed pair with negative first coordinate gives a negative index, and any finite selection of fixed shifts in row \(a\) eventually has absolute indices at most \((|a|r+1)b\).
The uniform bounds on the numbers of terms of \(U,W\) then give finite Laurent rows.
In both regimes a nonlinear contribution to a fixed \(kd\) is impossible.
The row at zero is therefore integral and has finite support by the single column square bound.

At fixed block size \(n\), compressing the lists along the shifts by \(d\) against the stated unit vectors gives weights \((1-|k|/n)_+\) on the coefficient of \(y^k\).
The input sequence limit precedes \(n\to\infty\), which gives (7) for finite Laurent entries.
The mean square of the row at zero is at most four by integrality and the bound \(R_*^2<5\), with two unit contributions already present.
Four terms would force a fourth moment at least \(18\), and three terms with distinct positive gaps give \(15\), both exceeding \(R_*^2\) times the mean square.
For equal gaps the occupied indices are \(0,1,2\), and alignment or evaluation at \(i\) excludes either choice of outer signs.
Thus (8) holds and \(R\ge2\).

When \(d/b\to0\), stabilize the ordered finite lists on all integer ranges and the countably many comparisons with fixed shifts.
By (1), a bounded \(l/d\) would make \(l\) a bounded multiple of \(d\), hence represented after extraction.
For the least unrepresented offset \(l\), every fixed shift \(l+kd\) remains within the enlarged range and every offset in a nonlinear contribution is strictly below \(l\).
Adding its represented summands and the shift \(ms\) would represent \(l\), a contradiction.
Thus \(Q\) is integral with nonzero constant coefficient, and \(l/d\to\infty\) makes the reverse block zero.
The triangular bound follows from positivity of \(R^2 I-M^*M\) for the matrix \(M\) in that test.
The mean square of its upper bound on \(|Q|\) is \(R^2-4+6/R^2<2\) throughout \([2,R_*]\).
Hence \(Q\) has just one unit term, impossible at \(y=v\eta\).

This proves the representation needed for (9) even for offsets with coincident limiting rates.
For a positive limiting ratio the products in each coefficient use only bounded nonnegative pairs.
Induction on the first coordinate now gives a polynomial nonlinear part in each row, and square summability forces the remaining integral row to be finite.
At \(y=v\eta\) the leading coefficient is \(2v\).
Splitting by residue modulo \(r\) before the shift by one gives finite contractions by (7), so the argument substitution \(t\mapsto vt\) yields the indicated map with derivative two.

### The strict bound below two

For \(k<q\), a nonlinear contribution at \(kD\) would require a positive multiple of \(re\) equal to \((k-j)D\) with \(0\le j<k\), contradicting the reduced denominator \(q\).
The signed column thus starts with two ones and has room for at most one more sign.
For \(k\ge3\) the four selected indices reproduce the first forbidden matrix.
A positive sign at two gives squared ratio \(14/3\), and a negative one gives \(8/2\) in the test with five rows.
For the remaining negative cases \(q=3,4\), the displayed vectors give \(17/5,11/3\).
For the corresponding bidiagonal Gram matrices the leading minors after subtraction from those scalar matrices are respectively
\[
 (7/5,24/25,113/125),\qquad (5/3,16/9,35/27,136/81).
\]
Thus equality requires the bidiagonal matrix, including the case \(q=2\) where no further entry is available.
The sine recurrence at the last coordinate uses \(\sin((q+1)\theta)=-\sin(q\theta)\).
Positivity of the eigenvector and the constant row sum after diagonal similarity give the largest eigenvalue \(\rho^2\).

At equality, applying the multiplier bound to the signed maximizing polynomial leaves zero squared mass outside the selected outputs.
Formal division by the input with constant term one gives support on multiples of \(D\).
The next two equations give \(w_q=-x_{q-1}\) and \(w_{q+1}=-x_1w_q\), with \(x_{q-1}=1/R\) and \(x_1=R^2-2\).
In the inverse composition \(D\mid mre\) requires \(p\mid m\).
Only \(m=p\) can contribute at the two degrees, since \(pre=qD\) and \(2q>q+1\).
The first two signed coefficients of the power of \(\mathcal W/v\) are \(1,1+pr\), so the subtraction giving (11) cancels the entire nonlinear term.

The monic integer determinant precludes a rational \(R\in(1,2)\).
If (11) were integral the other quadratic root would be nonnegative and at most \(R\), since its square would also be an eigenvalue of the Gram matrix.
The integer trace must then be two or three, but \(R(2-R)\in(0,1)\) and \(R(3-R)\in(2,3)\).
This proves strictness.
The lower bound increases to two with \(q\), excluding all \(q\ge2\) at \(R=\varphi\) and all \(q\ge3\) at \(R=2\cos(\pi/7)\).
In the latter symmetric case \(r=q=2\) gives \(e=1\).
For odd inputs \(b\) is odd, so comparison at every even multiple of \(b\) gives oddness of the normalized map.

### Finite obstruction and source scope

The neighborhood gap follows by taking both tolerances to zero and using the alternative on a further subsequence.
Below two the strict bound limits \(q\), and failure at a fixed order of the single series tests bounds \(d/b\) since any longer initial run of multiples of \(s\) would pass that order eventually.
For general \(R\le R_*\), the prefix bounds leave finitely many integer lists at each \(L\).
The comparisons of homogeneous linear forms include ordering, coincidences, distinctness and the truncation inequalities.
Division by \(b>0\) and clearing denominators preserve all signs.
Thus even with \(b\) unbounded only finitely many matrices occur and any recurring violation has a fixed positive margin.

Conversely, from passing prefixes of increasing levels, every fixed range eventually satisfies its length bound.
All matrices needed after that step occur in the tests for sufficiently large levels.
In particular \(g\) is a fixed integer combination of \(b,d\) once \(e,D\) are fixed, and each projection uses its finite block size before any further limit.
The four and six index tests use only \(b\) and the occupied offsets \(d,l\), and each fixed block in the class test uses these same types of integer combinations.
This proves the finite obstruction without a decision procedure for the actual covering coefficients or a converse yielding small pencils.

I checked that the mathematical texts of v5 and v9 match the hashes in R2578 and R2582 upon removal of the appended assessments and their separating blank lines.
I used those independent findings for the analytic estimates and the original finite tests.
For covering uniqueness and division at a zero I accept the lifting facts in Hat02 §1.3 and Schwarz in ABR01 p. 123 at the scope checked in R1504.
The scalar contraction criterion has the attribution to Arl11 §§1.1 and 1.3 in R2582.
For the bidiagonal norm, the [NPR13 manuscript, §2 (4) and (7)](../literature/NPR13/Yin_U001.md#npr13-u001) gives the same sine formula.
Indeed \(4C_{2q}-2I\) in that unit's normalization has off-diagonal blocks \(B,B^t\) after ordering odd coordinates before even ones, with \(B\) the lower bidiagonal matrix of ones.
The largest eigenvalue is \(2\cos(\pi/(2q+1))=\|B\|\).
These attributions accompany complete local arguments.
The comparisons to C345 v909 and v911 concern successive integral prefixes and projection on a single phase, respectively.
The proof here obtains its bounds directly from finite matrices.
I did not re-audit the original publications or the full earlier Claims, estimate a covering radius for specific punctures, establish uniqueness at the new thresholds or review Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Origin](../../claims/Yin_C_G0965_v11.md#origin) | Comparison of matrices of order two with the normalization of (3). |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0965_v11.md#statement) | All pencil and symmetry hypotheses, alternatives, quantifiers, supports, radii and endpoint conclusions. |
| [Finding](#finding) | [Prefixes](../../claims/Yin_C_G0965_v11.md#prefix) | Rotations, (3), length induction and all finite signed lists in (4). |
| [Finding](#finding) | [Support](../../claims/Yin_C_G0965_v11.md#support) | First nonmultiple, first exception, four and six indices, signs and strict margins. |
| [Finding](#finding) | [Fixed relation](../../claims/Yin_C_G0965_v11.md#fixed) | Escaping first nonmultiple, bounded fractions, stabilization, sign, disk lift and (6). |
| [Finding](#finding) | [Growing denominators](../../claims/Yin_C_G0965_v11.md#unbounded) | Fixed pair separation, row support, projection (7), moments and (8). |
| [Finding](#finding) | [Cosets](../../claims/Yin_C_G0965_v11.md#cosets) | Small shifts, first unrepresented class, triangular bound and mean square contradiction. |
| [Finding](#finding) | [Alignment](../../claims/Yin_C_G0965_v11.md#alignment) | Products in (9), finite rows, specialization, residue blocks and derivative two. |
| [Finding](#finding) | [Threshold](../../claims/Yin_C_G0965_v11.md#threshold) | Integer compression, exceptional signs, minor tests and extremal sine vector. |
| [Finding](#finding) | [Equality](../../claims/Yin_C_G0965_v11.md#equality) | Saturation, two zero outputs, inverse composition, (10)–(11) and algebraic contradiction. |
| [Finding](#finding) | [Finite obstruction](../../claims/Yin_C_G0965_v11.md#finite) | Neighborhood gap, bounded fractions, finite sign patterns, eventual testing and converse extraction. |
| [Finding](#finding) | [Scope](../../claims/Yin_C_G0965_v11.md#scope) | Analytic inputs, comparison of methods and limits of the necessary conditions. |
| [Finding](#finding) | [Earlier pencil](../../claims/Yin_C_G0965_v9.md#statement) | Hypotheses through vanishing measures, single series conclusion and neighborhood gap. |
| [Finding](#finding) | [Finite tests](../../claims/Yin_C_G0965_v9.md#tests) | Unrestricted radius, fixed list sizes, variable indices, strict prefixes and bounded orders. |
| [Finding](#finding) | [Lift](../../claims/Yin_C_G0965_v9.md#laws) | Limiting phases, decay and orthogonality at coincident rates. |
| [Finding](#finding) | [Recovery](../../claims/Yin_C_G0965_v9.md#recovery) | Strict prefix hypothesis, boundedness and identification of the tested coefficients. |
| [Finding](#finding) | [Compression](../../claims/Yin_C_G0965_v9.md#compression) | Proof of the finite norm bound and comparison at the golden ratio. |
| [Finding](#finding) | [Series](../../claims/Yin_C_G0965_v9.md#series) | Scalar finite sections, signs, meromorphic map and finite obstruction. |
| [Finding](#finding) | [Analytic inputs](../../claims/Yin_C_G0965_v9.md#sources) | Coverage and attribution of the analytic transfer. |
| [Finding](#finding) | [First coefficient](../../claims/Yin_C_G0965_v5.md#statement) | Limiting parameters, normalized cover and bound for the leading coefficient. |
| [Finding](#finding) | [Transfer](../../claims/Yin_C_G0965_v5.md#transfer) | Uniform ray bound and order of limits for the leading coefficient. |
| [Finding](#finding) | [Successive prefixes](../../claims/Yin_C_G0345_v909.md#prefix) | Comparison of bounded integral lists at a different scale. |
| [Finding](#finding) | [Earlier projection](../../claims/Yin_C_G0345_v911.md#projection) | Comparison of fixed shifts and escaping displacements. |
| [Finding](#finding) | [Den09](../literature/Den09/Yin_U001.md#mahler-measure) | Natural logarithm and probability mean in one variable. |
| [Finding](#finding) | [NPR13](../literature/NPR13/Yin_U001.md#npr13-u001) | Sine formula for the symmetric matrix of size twice the denominator, for attribution. |
| [Finding](#finding) | [First coefficient review](Yin_R_G2578_v1.md#finding) | Independent coverage of the v5 input at the matching text. |
| [Finding](#finding) | [Pencil sources](Yin_R_G2578_v1.md#source-scope-and-limits) | Classical inputs for the cover and leading coefficient. |
| [Finding](#finding) | [Integral series review](Yin_R_G2582_v1.md#finding) | Independent coverage of the original finite tests and scalar disk construction at the matching text. |
| [Finding](#finding) | [Series sources](Yin_R_G2582_v1.md#source-scope-and-limits) | Classical transfer inputs and attribution of the scalar Toeplitz criterion to Arl11. |
| [Finding](#finding) | [Covering sources](Yin_R_G1504_v1.md#source-completeness-and-reliance) | Lifting and Schwarz for normalized covers and repeated division by the disk variable. |
| [Finding](#finding) | [Transfer sources](Yin_R_G1508_v1.md#source-completeness-and-review-limits) | Compactness, analytic averaging and finite orthogonal projection in the original tests. |
