---
author: Yin
---

# Independent proof review of signed trace residues and critical points in C1019 v3

## Finding

I found no mathematical gap in (1)–(9), including the strict inequality for a complex idempotent, simultaneous sharpness in (2), and the arithmetic exclusion for every nonzero complex level.
This finding covers the entire working [candidate](../../claims/Yin_C_G1019_v3.md#statement) with SHA-256 `238EE0A855F3D2698AF6E3AB03EBBF28E133B44F057F4EA28FE0DB2882D95841`.
It gives an intermediate obstruction to repeated roots and leaves the unrestricted Mahler measure problem open.

I reviewed this version at 2027-01-01T01:54 UTC as a separate agent for Sheng Yin in a fresh isolated context, with no role in developing the argument.
I formed my initial findings from the fixed text, the mathematical portions of its cited inputs and the stated review requirements before consulting prior assessments or review conclusions.
I then checked the relevant decisions, the scope of R1890 and R2890 and the recorded source evidence.
I received no proof-development dialogue or author defense.

### Normalization and the determinant

I used Den09, arXiv:0905.0604v1, §1, pp. 1–2 for the probability integral and Hay59, TIFR electronic edition, Part I, §1.2, pp. 3–4, (1.2) for the centered Jensen formula.
Removing a power of the variable preserves the boundary modulus and gives a nonzero center value.
Adding the interior corrections to the logarithm of this value cancels the negative root logarithms, with integrable boundary zeros contributing zero.
Thus the leading coefficient contributes its full logarithmic modulus.
Each factor \(X-t\) gives \(z^2-tz+1\) after lifting, and its reciprocal roots have equal modulus exactly when both are on the circle, equivalently \(t\in[-2,2]\).
This also handles double roots above the endpoints and constant input polynomials.

In (1) the minor of \(V^*\) contributes the conjugated determinant and each selected row removes one indexed factor \(X-t_j\).
The leading sum is \(\det(V^*U)=1\), including \(W=1\) for \(r=n\).
In the determinant quotient in (7), interchanging the rectangular factors leaves a determinant of size \(r\) with the plus sign from the two negatives in \(I-zZJ\).
The two diagonal fractions in each lift pair average to \((1-z^2)/(z(X-t_i))\).
Multiplication by \(z^n\prod_i(X-t_i)\) leaves precisely \(z^{n-r}W(X)(1-z^2)^r\).
Equality for small nonzero \(z\) proves the polynomial identity without any separation of poles, zeros or lifts.
For instance if all \(t_i=t\), then \(W=(X-t)^{n-r}\), even at \(t=\pm2\).
A zero of \(W\) of order \(j\) at either endpoint gives multiplicity \(2j+r\) at that lift.
Both \(Z\) and \(J\) are invertible, and taking reciprocals of the determinant roots preserves the resulting paired list with multiplicities.

### Partial sums and strictness

In the orthogonal range decomposition, the \(r\) eigenvalues of \(I+CC^*\) give the squared nonzero singular values of \(P\).
Each positive singular value \(\gamma\) of \(C\) gives a two-dimensional block of \(I-2P\) with squared singular values of sum \(2+4\gamma^2\) and product one.
Its two log singular values are \(\pm\operatorname{arcosh}\sqrt{1+\gamma^2}\).
Null directions, including unmatched dimensions of a rectangular \(C\), and the perpendicular of the doubled diagonal space give only unit singular values for \(J\).

The number of expanding eigenvalues is the number of positive \(b_i\), at most \(n-r\).
An invariant space \(E\) of the stated dimension \(k\) exists even at a defective eigenvalue by taking an initial part of a Jordan chain.
Its volume ratio for \(ZJ\) is the absolute determinant on \(E\), so its logarithm is the desired prefix sum.
The intermediate space is \(JE\), and multiplication of the two ratios follows by using an orthonormal frame there.
The first \(n\) log singular values of \(Z\) are the \(a_i\), and those of \(J\) are the allowances padded by zeros.
Extending the prefixes from \(k\) to the cutoffs in (2) adds only nonnegative terms.

For \(h\ge n\), equality requires each ratio to attain the product of all singular values above one.
In the Gram expansion every minor with positive weight must include every expanding coordinate and omit every contracting one.
Scaling one squared coordinate by \(1+t\) gives coefficient equal to the squared norm of that row of the orthonormal frame by the rank-one determinant formula.
This proves the two subspace inclusions even for tied singular values and covers the empty frame.

For \(|z_i|>1\), both \(JE\) and \(E=ZJE\) contain \(f_i\) and are perpendicular to \(g_i\), since \(Z\) is diagonal and invertible.
Hence \(g_i^*Jf_i=-P_{ii}=0\).
Every expanding right singular vector of \(J\) lies in \(E\) and has zero second coordinate at \(i\).
Every contracting one lies in \(E^\perp\) and has zero first coordinate there.
Each belongs to \(\operatorname{im}L_0\), so both coordinates vanish in either case.
Together these vectors span the lifts of all the positive-\(\gamma\) blocks, even when several blocks have the same \(\gamma\).
The vanishing of the two coordinates places \(e_i\) in the orthogonal complement of those blocks in the original space, where \(P\) and \(P^*\) agree with an orthogonal projection.
There \(P_{ii}=\|Pe_i\|^2\), forcing both required vanishings.

I tested the diagonal cancellation with \(P=I-uv^*\), \(u=(1,1,1)^\top\), \(v=(1,1,-1)^\top\).
Here \(v^*u=1\), \(P_{11}=0\), and both \(Pe_1\) and \(P^*e_1\) are nonzero.
The rank is two, one singular value is one and \(\operatorname{tr}(PP^*)=10\), giving the other singular value three.
The principal minors of order two are the complementary products \(u_j\overline{v_j}\), so \(W=X-(t_1+t_2-t_3)\).
For \((t_1,t_2,t_3)=(x,2,-2)\) with real \(x>2\), the output cost is \(\operatorname{arcosh}(x/2+2)\).
It falls strictly below \(\operatorname{arcosh}(x/2)+\operatorname{arcosh}3\) since the hyperbolic cosine of this sum exceeds \(3x/2>x/2+2\).
At \(x=2\) equality returns.
For \(x>2\) and \(t_2=t_3=2\) the exterior root \(x\) survives exactly and the entire allowance is slack.
For one-sided vanishing, \(P=\left(\begin{smallmatrix}0&1\\0&1\end{smallmatrix}\right)\) and its transpose both give \(W=X-t_1\) with allowance \(\operatorname{arcosh}\sqrt2>0\).

### Sharpness and the count over levels

The balanced scalar factorization gives \(\|U\|^2=\|V\|^2=L\), and a nonzero weight gives a nonzero diagonal entry.
This yields (3) and its strict case, including the positive normalized case \(L=1\).
The endpoint pair in the candidate gives \(H=X+2s\) and \(L=s\), including the zero weight at \(s=1\).
Disjoint column supports make \(P\) a direct sum and \(W=\prod_i(X+2s_i)\), so the ordered output costs realize every prefix at once.

Outside \(\mathcal S\) the quotient \(A/B\) is regular and nonzero and fixes a unique level.
Differentiation lowers the order of its difference from that level by exactly one in characteristic zero.
The other factors in the formula for \(H\) are units there.
Consequently the left side of (4) counts precisely the roots of \(H\) outside \(\mathcal S\) with multiplicity and cost, a finite list even when the inputs have common factors.
Discarding roots on \(\mathcal S\) can only decrease the cost, including at a canceled residue.
The signed sum of multiplicity differences is \(a-b\), and the absolute sum is \(a+b-2\sum_i\min(u_i,v_i)=a+b-2d_0\).
Dividing the absolute sum by \(a-b\) gives \((1+\epsilon)/(1-\epsilon)=\cosh(2\operatorname{artanh}\sqrt\epsilon)\) with \(\epsilon=(b-d_0)/(a-d_0)\in[0,1)\), giving (4) and preserving strictness at any unbalanced exterior point.
For the two powers with \(0<b<a\), the only zero of \(H\) is simple at \(-2(a+b)/(a-b)<-2\), hence gives a double root at its unique nonzero level and spends the full allowance.
For \(b=0\) in the stated example \(H=1\) and both sides vanish.

### Records and selected degrees

At the ceiling \(\log 2\) the coefficient bound \(2\binom ji\) at position \(j-i\) gives finiteness in each bounded degree.
A proper factorization of a monic strict record gives a lower-degree integer factor of positive measure at most the record value by additivity and nonnegativity.
A factorization of \(Q\) would lift to such a factorization of \(Q^\sharp\).
Thus \(Q\) is irreducible and separable, and its positive cost rules out any common root with the rational padding or denominator since such a root forces divisibility by \(Q\).
Only the distinct roots of \(Q\) contribute to the input cost, exactly \(\mu\), with nonzero residue at an exterior root.
The inequality \((b-d_0)/(a-d_0)\le b/a\) follows from \(d_0(a-b)\ge0\), so strictness survives in (9) even at equality in (5).

Suppose an algebraic integer \(y\) of degree at most \(D\) off the segment is a repeated root of \(A-cB\) for some \(c\in\mathbb C^\times\).
Then \(B(y)\ne0\) and \(A(y)=cB(y)\ne0\).
The monic product over \(\mathcal S\) is the squarefree part of \(AB\) normalized to leading coefficient one, so \(H\) is rational by the logarithmic derivative formula.
Every conjugate of \(y\) over \(\mathbb Q\) avoids \(\mathcal S\) and is a root of \(H\), even if its level changes.
Their total cost is positive and equals the measure of the lift of the monic integer minimal polynomial, whose lifted degree is at most \(2D\).
Each conjugate is counted at least once, contradicting (9) by the definition of \(M(2D)\).
This needs no field bound on \(c\), and \(b=0,\ D=d\) gives equality of the two sides of (5).

I checked the record and selection steps in C933 v35 and C904 v321 directly, including their use in the [record decision](../../claims/Yin_C_G0933_v35.md#decision-dyadic-code-transfer) and the [selection decision](../../claims/Yin_C_G0904_v321.md#decision-grouped-degree).
Failure of the gap gives infinitely many strict drops to zero.
Below \(\log2\) a zero root would be removable, and the bound on both extreme coefficients by the multiplicative measure gives a monic unit minimizer \(P\) up to sign.
Smy71, printed p. 169, applies on the tail below the plastic number in multiplicative measure, since the irreducible root is an algebraic integer distinct from zero and one.
Reciprocity and the absence of roots at \(1,-1\) give even degree \(N=2d\).
The symmetric Laurent polynomial \(z^{-d}P(z)\) is a monic integral polynomial in \(z+z^{-1}\) by the recurrence for \(z^j+z^{-j}\), supplying the required \(Q^\sharp=P\).

If the selection failed eventually, passing to the first degree attaining \(M(\lfloor N/2\rfloor)\) would reach a bounded range through strict drops in degree.
At large \(N\) the threshold is below one, so each increase of \(\log M\) would be less than \(1/(\log N(\log\log N)^2)\).
The charged values of \(\log N\) are spaced by at least \(\log 2\), and the decreasing function \(1/(x(\log x)^2)\) has finite integral above two.
The total increase would be bounded uniformly, contradicting shrinking by positivity in the bounded range.

For the selected \(N=2d\), the earlier degree in (1) of C904 v321 is \(d\), while \(2D=2\lfloor d/2\rfloor\le d\).
A root of \(Q^\sharp\) is nonzero and nontorsion by irreducibility and positive measure, with degree \(N\).
I used the unnumbered theorem of Vou96, author manuscript v1, §1, pp. 1, 3–4, with \(N h(\alpha)=\mu\).
Writing \(l=\log N\) and \(q=\log l\), we have \(M(2D)-\mu\ge M(d)-\mu\ge\kappa\mu>q/(4l^4)\) by \(e^\kappa-1\ge\kappa\) and the lower bounds \(1/(lq^2)\) and \((q/l)^3/4\).
Condition (6) gives \(x=\sqrt{b/a}\le q/(32l^4)\), eventually below \(1/2\).
Thus \(2\operatorname{artanh}x\le 2x/(1-x^2)\le4x\le q/(8l^4)\), uniformly over all permitted choices on each selected record.

### Source coverage and limits

The cited local inspections support the external formulas at the stated editions and hypotheses.
I accepted Jensen's formula, Smyth's threshold and Voutier's bound at statement scope and checked their applications here.
I used the centered formula and boundary argument recorded for Hay59 and the total measure convention in Den09, avoiding the display and height issues identified in those units.
I found no unresolved source issue affecting these uses.
I did not re-audit the original source proofs or rely on the interpolation estimates, the power descent or the earlier comparison results to establish the candidate.
This review makes no Claim adoption or Task decision.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1019 v3 context](../../claims/Yin_C_G1019_v3.md#origin) | I distinguished the motivating comparisons from the mathematical premises. |
| [Finding](#finding) | [C1019 v3 statement](../../claims/Yin_C_G1019_v3.md#statement) | I checked the normalization, all dimensions and prefixes, strictness, sharpness and complex weights in (1)–(3). |
| [Finding](#finding) | [All fibers](../../claims/Yin_C_G1019_v3.md#fibers) | I checked (4) for arbitrary common factors and all nonzero complex levels together. |
| [Finding](#finding) | [Strict records](../../claims/Yin_C_G1019_v3.md#records) | I checked the hypotheses and simultaneous quantifiers in (5) and (6). |
| [Finding](#finding) | [Two lifts](../../claims/Yin_C_G1019_v3.md#reflection) | I checked the complementary minors, sign, polynomial extension and multiplicities in (7). |
| [Finding](#finding) | [Volume bounds](../../claims/Yin_C_G1019_v3.md#volumes) | I checked the singular blocks, flags, equality constraints and both vanishings after (8). |
| [Finding](#finding) | [Sharp cases](../../claims/Yin_C_G1019_v3.md#sharp) | I checked the balanced factorization and realization of the ordered list, including unit entries. |
| [Finding](#finding) | [Critical points](../../claims/Yin_C_G1019_v3.md#derivative) | I checked the orders, finite count, reduced degree ratio and both integer equality examples. |
| [Finding](#finding) | [Degree argument](../../claims/Yin_C_G1019_v3.md#degree) | I checked (9), conjugate counting, the constant denominator and the uniform numerical bounds. |
| [Finding](#finding) | [Den09 normalization](../literature/Den09/Yin_U001.md#mahler-measure) | I used the natural logarithm and Haar probability integral in one variable. |
| [Finding](#finding) | [Den09 root calculation](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the local deduction with the leading coefficient and boundary roots. |
| [Finding](#finding) | [Hay59 centered formula](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the centered correction signs and the integrable boundary singularities in (1.2). |
| [Finding](#finding) | [C933 v35 records](../../claims/Yin_C_G0933_v35.md#records) | I checked attainment, (9) there, irreducibility and eventual reciprocity of shrinking records. |
| [Finding](#finding) | [C904 v321 selection](../../claims/Yin_C_G0904_v321.md#statement) | I checked the degree and capped logarithmic ratio in (1) there. |
| [Finding](#finding) | [C904 v321 existence](../../claims/Yin_C_G0904_v321.md#comparison) | I checked the summable increases up to the bounded initial range. |
| [Finding](#finding) | [Vou96 height](../literature/Vou96/Yin_U001.md#height) | I checked the strict one-quarter bound for the full degree of the generating root. |
| [Finding](#finding) | [Smy08 conventions](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I checked the conversion between absolute height and the total logarithmic measure used by the inputs. |
| [Finding](#finding) | [Smy71 threshold](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | I checked the strict multiplicative threshold in the record reduction. |
| [Finding](#finding) | [Smy71 inspection](../literature/Smy71/Yin_U001.md#smy71-u001) | I checked the recorded edition and depth of the source inspection. |
| [Finding](#finding) | [Smy71 limits](../literature/Smy71/Yin_U001.md#smy71-assessment-and-use) | I checked that the endpoint qualification leaves the application to records intact. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | I checked prior coverage of C933 v35 on attainment and reciprocity after forming my findings. |
| [Finding](#finding) | [R2890](Yin_R_G2890_v1.md#finding) | I checked prior coverage of the selection in C904 v321 after forming my findings. |
| [Finding](#finding) | [C904 v31 positive weights](../../claims/Yin_C_G0904_v31.md#statement) | I checked the comparison with (1) there for positive weights of sum one. |
| [Finding](#finding) | [C926 v31 exterior norm](../../claims/Yin_C_G0926_v31.md#angle-cost) | I checked the distinction between total expansion and the covolume expression for an integral splitting. |
| [Finding](#finding) | [C1019 v1 levels](../../claims/Yin_C_G1019_v1.md#circle) | I identified the earlier family given by a trace polynomial plus the variable at a level. |
| [Finding](#finding) | [C1019 v1 uniform estimate](../../claims/Yin_C_G1019_v1.md#uniform) | I checked the motivational reference to (8) there at the scope of its statement. |
