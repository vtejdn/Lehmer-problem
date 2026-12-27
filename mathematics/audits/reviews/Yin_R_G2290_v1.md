---
author: Yin
---

# Independent review of the two projected intervals in C933 v165

## Finding

At 2026-12-27T09:43 UTC I found no mathematical gap in the full [C933 v165 argument](../../claims/Yin_C_G0933_v165.md#statement) for the stated intermediate results.
I checked the working file of 374 lines and 21,085 bytes at SHA-256 `B3E6D0612BAE82B25B2038A0CC692E9F595E3A5B88547257CD5E6A6D74E8A29F`.
The two lists work simultaneously for all targets in the indicated primary subgroup.
The corrected derivative gives exact order on each selected factor, including a factor attaining the exponent of that subgroup.
The short ranges give no upper estimate of the required size for the energy.
I make no Task decision.

Sheng Yin is the human record author.
I worked in a fresh Codex context with no role in developing either proof or the correction.
I received the fixed input, the original question, the requested checks and the main agent's startup facts.
My initial filter cut off assessment histories but missed the opening section headed “Question and construction” under the explicit origin anchor.
I saw its summary of the construction and its report that R2288 had identified an omitted coefficient and a corrected residue.
That summary gave neither the coefficient nor the residue formula.
This limits the requested blinding.
I derived the findings below from v165 and the applicable mathematical passages of its inputs before opening v164, R2288, decisions, other review findings or source assessments.
I then compared the correction and checked the evidence for the inputs.
I used no development dialogue or separate author defense.

### Projections and a single interval

An irreducible polynomial with a torsion root would divide a polynomial \(z^a-1\) and have zero measure here.
This also excludes the linear reciprocal cases and the negative reciprocal sign, which forces a root at one.
Thus \(P(0)=1\) and \(P(S)\) has nonzero determinant on the cycle, giving a finite torus kernel.
The coefficient at \(i\) of \(zX\) is \(x_{i-1}\), so multiplication by \(P\) acts by \(P(S^{-1})=S^{-d}P(S)\).

Write \(B_L\) for the matrix extending the initial \(d\) entries by the recurrence.
Its first \(d\) rows give the identity, so \(B_L^{\mathsf T}\) maps the integral lattice onto \(\mathbb Z^d\).
For \(B_L b/p^m\) to be the projection of an integral vector \(v\), the necessary and sufficient normal equation is \(B_L^{\mathsf T}v=G_L b/p^m\), where \(G_L=B_L^{\mathsf T}B_L\).
This gives the Gram test and rationality of the projection matrix.
The recurrence rows are the coefficient lists of the shifts of \(P\) fitting in the interval.
Subtracting the projection from \(v\) therefore leaves a multiple of \(P\), so monic division gives \(P\mid Z\) modulo \(p^m\) before folding.
At \(L=d\) the projection is integral.
For \(d\le l<L\), the coefficient of degree \(l\) in \(PZ\) is the recurrence on the window starting at \(l-d\) by reciprocity.
The remaining degrees give exactly (2).

An integer selecting the primary component on a common denominator acts also on the integral input.
Rotation preserves the kernel, and a zero multiplier modulo \(p^m\) gives the zero class.
Removing the common \(p^v\) from a nonzero \(W\) replaces the list by \(p^v\) times itself at denominator \(p^{m-v}\).
The resulting \(W\) cancels in ordinary polynomial identities because factoring the largest possible power of \(p\) from any nonzero second factor leaves a nonzero product modulo \(p\).
I checked the passage to such identities separately in each range for \(D=d+w\).

* For \(D\le s\le n-D\) the supports lie in \([0,D-1]\) and \([s,s+D-1]\), disjoint even at equality and below \(n\), so \(A=B=0\) and then \(Z=0\).
* For \(s<D\) the degree is at most \(s+D-1<n\), giving \(A=-z^sB\) and \(PZ=z^s T_{L-s}B\) when \(L>s\).
  When \(L=s\) the right side of (2) vanishes.
  Otherwise \(P(0)=1\) forces the first \(s\) coefficients of \(Z\) to vanish, and \(z\) is invertible modulo \(P\), so \(Z=z^s Y\) with \(P\mid Y\) and \(PY=T_{L-s}B\).
* For \(s>n-D\) rotation by \(n-s\) gives degree at most \(n-s+D-1<n\), hence \(B=-z^{n-s}A\) and \(PZ=-T_{L+n-s}A\).
  Padding preserves the ordinary remainder.

Both the shortened and padded lengths are positive multiples \(N=qn\) of \(n\) and exceed \(d\).
The cyclic equation and zero ordinary remainder give the v161 closed class by lifting the first \(d\) entries and projecting the integral remainder of that lift.
Its fold agrees with the previous fold up to rotation.
The hypotheses of v162 hold since \(P\) has distinct complex roots.
I checked that the uniform annihilator still works when \(p\mid q\).
For a nonzero closed class of order \(p^l\) with numerator \(X\) and \(PX=T_N B\), differentiating and multiplying by \(B\) gives \(P\mid NB^2\) modulo \(p^l\) because \(P\mid X\) and \(T_N B=PX\).
For any integral lift of \(B\), each \(\sqrt{N/p^l}\,B(\alpha)\) is an algebraic integer at a root \(\alpha\) of \(P\) since its square is integral by monic division.
Applying the Vandermonde adjugate and squaring gives \(p^l\mid N\Delta c^2\) for every coefficient \(c\) of \(B\), since the squared determinant is the discriminant.
Some \(c\) is a unit since otherwise \(X\) would vanish modulo \(p\).
Hence \(l\le v_p(q)\) here.
On the nilpotent summand for multiplication by \(T_n\) modulo \(P,p^l\), separability modulo \(p\) makes that operator zero modulo \(p\).
The \(j\)-th term of the geometric sum in v162 therefore gains at least \(v_p(q)-v_p(j)+j-1\ge l\) powers of \(p\).
The folded boundary belongs to that summand and vanishes there, so monic cancellation gives a zero primary fold.
This verifies the needed consequence of the uniform \(n\Delta^2\) bound with only \(p\nmid n\Delta\), including \(p=2\).

### Factors and the two lengths

Since \(p\nmid n\), the factors of \(T_n\) modulo \(p\) are separable and pairwise coprime.
In a product correction modulo \(p^{l+1}\) the degree below \(n\) error divided by \(p^l\) is prescribed modulo each residual factor independently.
Only its own correction survives there, multiplied by an invertible complementary product.
This gives unique monic lifts, preserving \(z-1\) because the exact splitting at one already exists.
A lifted Bezout relation has invertible right side \(1+pV\), giving the product decomposition.

Evaluation at one is exactly the sum coordinate.
In every remaining \(R_D\) the power basis is free and the residue ring is a field, so each element of valuation \(j<m\) is \(p^j\) times a unit.
The kernel in (3) follows, including the zero kernel at \(j=0\) and the whole ring at \(j=m\).
Its additive exponent is \(p^j\).
At \(m=2e\) all of the primary subgroup of \(H_n\) is visible, so the maximum of the \(j_D\) away from \(z-1\) is exactly \(e\).
At least one factor is selected, and each selected root has order \(n\) by primality.
Thus \(n\mid h\), while \(p\nmid h\) by finiteness of the splitting field.

Reciprocity gives \(P(z)=\prod_\lambda(1-\lambda z)\), proving (4) by logarithmic differentiation.
Inversion gives \(u_{-j}=u_j\), and Frobenius fixes each sum.
If \(u_1,\ldots,u_{d-1}\) vanished, multiplying (4) by \(P\) and comparing degrees \(0<j<d\) would kill the coefficient of \(z^j\) by both \(j\) and \(d-j\).
Their sum is a unit, so \(P=1+z^d\) modulo \(p\), impossible since a selected root would have order dividing \(2d\).
The sign choices for \(t_1\) sum to \(2d\ne0\), and \(0<2r<n\) rules out \(\xi^r=\pm1\) at the selected roots.

The Vandermonde columns diagonalize \(T\) since their last recurrence equation is \(P(\lambda)=0\).
Pairing columns with ordinary transpose sums \((\lambda\beta)^j\), contributing \(hJ\) per full block and \(U^{\mathsf T}U\) for the remaining rows.
The entries of \(UJU^{\mathsf T}\) are \(u_{j-k}\).
For \(s=1\) the eigenvalue is \(d\).
For \(s=r+1\) the corner block acts on \((1,\sigma)\) with eigenvalue \(t_1\), and the other sign gives a distinct eigenvalue since \(2u_r\ne0\).
All middle entries give only \(d\), with no middle entries for \(r=1\).
Block elimination identifies the two determinants in the proof, preserving the multiplicity of each nonzero eigenvalue.
Since \(U(JU^{\mathsf T}v)=t_i v\ne0\), the stated vector spans the kernel in the transformed coordinates at \(bh=-t_i\).
The determinant has a simple zero in \(b\) since \(h\) is a unit and multiplication by \(J\) and the basis changes have nonzero determinants.

### Lifting and the boundary polynomials

For the block induction \(T^{hp^l}=I+p^{l+1}M\) follows by raising to the \(p\)-th power at each stage.
In the sum over \(p\) consecutive blocks the quadratic terms disappear modulo \(p^{l+2}\), and the linear terms have the extra factor \(\sum_{i=0}^{p-1} i\) divisible by odd \(p\).
This gives \(G_{hp^l}\equiv p^lG_h\bmod p^{l+1}\).
For either offset, conjugation by \(T^{s_i}\) translates a full period modulo \(p\), preserving its sum.
For \(l\ge1\) the next digit \(b\mapsto b+c p^l\) changes the Gram matrix by \(c p^lG_h\) to precision \(l+1\).
All determinant terms of order two or higher vanish there.
The linear coefficient is a unit because adding \(xG_h\) replaces \(b\) by \(b+x\) in the transformed determinant modulo \(p\).
Thus the nonzero first digit lifts uniquely with \(1\le b_i<p^m\).

Rank \(d-1\) modulo \(p\) supplies a nonzero adjugate column there, killed by the Gram matrix modulo \(p^m\).
The desired kernel vector \(VJU^{\mathsf T}v\) has coordinates in the prime field by the power sums, so a scalar unit normalizes the column.
Its first coordinate is \(t_i\), a unit, giving exact denominator \(p^m\) by the Gram test.
Both lengths exceed \(d\) since \(h\ge n\).
Writing \(Z_i=P Q_i\) before folding and using \(L_i\equiv s_i\bmod n\) in (2) gives (6) at precision \(m\), with degrees at most \(s_i+d-1\).

### Coefficient and derivative checks

The recurrence gives \(c_{0,j}=u_j\) and \(c_{1,j}=u_j+\sigma u_{j-r}\) at every \(j\ge0\), since the weights on the Vandermonde columns are \(1\) and \(1+\sigma\lambda^{-r}\).
For the second list \(c_{1,0}=d+a\), the entries with \(0<j<r\) vanish, and \(c_{1,r}=u_r+\sigma d=\sigma t_1\).
For \(j\ge r\) the shifted term is precisely the coefficient of \(\sigma z^rR\).
For \(j<r\) the sole contribution missing from that shift is \(a=\sigma u_{-r}=\sigma u_r\) at zero, including when \(r=1\).
Thus the full series is \(C_i=w_iR+a_i\) with \(a_0=0\) and \(a_1=a\).

For \(k=k_i\), the coefficients of \((1-z^k)C_i\) are \(c_{i,j}\) for \(0\le j<k\) and \(c_{i,j}-c_{i,j-k}=0\) thereafter by \(h\mid k\).
The remaining coefficients at \(k,\ldots,k+s_i-1\) repeat the first \(s_i\) entries, giving \(t_i z^k w_i\).
This checks every coefficient of (7), in particular the compensating contribution \(-a\) at degree \(k_1\).
Since \(PR=dP-zP'\), multiplying by \(P\) first makes the entire term with \(1-z^k\) a polynomial multiple of \(T_n\).
Both \(F_i\) and \(t_i w_iP\) have degree below \(n\), proving (8) as an ordinary identity modulo \(p\).

At a selected \(\xi\), put \(u=z/\xi-1\) and \(b=\xi P''(\xi)/(2P'(\xi))\).
Then \(P(z)=\xi P'(\xi)u(1+bu+O(u^2))\), so \(zP'/P=u^{-1}+1+b+O(u)\).
Hence \(R=-u^{-1}+C_\xi+O(u)\) with \(C_\xi=d-1-b\).
Using \(\xi^k=1\), expand \(z^k=1+ku+\binom{k}{2}u^2+O(u^3)\).
For \(t=t_i\) the bracket in (7) has constant term \(t+k=0\) and linear coefficient
\[
 tk-kC_\xi+\binom{k}{2}
 =-t^2+tC_\xi+\frac{t^2+t}{2}
 =t\left(C_\xi+\frac{1-t}{2}\right).
\]
Thus the derivative of \(w_i\) contributes zero and the last term of (7) contributes \(-k a_i=t_i a_i\) to the coefficient of \(u\).
The same coefficient in the ordinary product \(P Q_i\) is \(\xi P'(\xi)Q_i(\xi)\).
Subtracting with the weights of (9) cancels \(C_\xi\) and gives
\[
 t_0t_1\left(w_1(\xi)\frac{t_0-t_1}{2}+a\right)
 =\frac{a t_0t_1}{2}(1-\sigma\xi^r).
\]
This is nonzero for every selected root because \(a,t_0,t_1,2\) are units and \(\xi^{2r}\ne1\).

The first 20,086 bytes of v164 match the digest in R2288.
Its (7) loses \(a(1-z^{k_1})\) and its (9) loses \(a t_0t_1\).
The v165 change in the mathematical argument is confined to the derivative section.
It restores both terms and justifies applying the result in (10).
I checked the other sections anew.

### Exact order and generation

Let \(j=j_D>0\) and \(f=\deg D\).
Reduction to \(A_{2j}\) preserves the valuation \(j\) of \(P\) in the \(D\) component since \(j<2j\le m\).
Equation (6) makes \(F_i=P^2Q_i=0\) in that component, so division by monic \(D\) has zero ordinary remainder at this precision.
In the cyclic quotient the two identities
\[
 PY_D=M_0 F_1-M_1 F_0=0,\qquad
 DY_D=F_0 Z_1-F_1 Z_0=0
\]
follow respectively from \(F_i=DM_i\) and \(F_i=PZ_i\).
The second confines the point to \(D\), including vanishing at one, because \(D\) is invertible in every other component.

Differentiating the ordinary polynomials modulo \(p\) gives \(D'(\xi)M_i(\xi)=t_i w_i(\xi)P'(\xi)\), since \(D(\xi)=P(\xi)=0\).
The derivatives are nonzero by separability of \(T_n\) and \(P\).
Consequently (9) gives
\[
 (M_0Q_1-M_1Q_0)(\xi)=\frac{a t_0t_1(1-\sigma\xi^r)}{2\xi D'(\xi)}\ne0 .
\]
Evaluation embeds the residual field at \(D\) into the splitting field.
The parenthesis is therefore a unit in the lifted ring, even if an individual \(Q_i\) vanishes at \(\xi\).
Multiplication by \(P\) gives \(Y_D=p^j\) times a unit there.
Freeness at precision \(2j\) gives \(p^jY_D=0\) and \(p^{j-1}Y_D\ne0\), so the point has exact order \(p^j\).
Choosing \(j=e\) uses only a factor attaining the maximum and the two lists.

The injection into precision \(m\) sends a numerator to \(p^{m-2j}\) times any lift.
Differences of lifts vanish after this scaling and projection to each factor commutes with reduction.
Thus the sole surviving component is \(p^{m-j}\) times a unit, which generates the ideal in (3) by multiplication with representatives of degree below \(f\).
After such multiplication the degree of the multiplier arising from \(F_i\) is at most \(\deg F_i-f+f-1\).
The negative multiplier from \(F_1\) acts on \(Z_0\) through degree \(d+r-1\), and the multiplier from \(F_0\) acts on \(Z_1\) through degree \(d-1\).
Addition over factors preserves both supports, and reduction modulo \(p^m\) gives the claimed integer representatives.
For \(n>6d\) even the larger width satisfies \(2(d+d+r-1)<n\), so one list cannot produce a nonzero primary target in (1).

At arbitrary common precision \(l\), every obtainable periodic numerator \(X\) satisfies \(X=P Y\) and \(PX=0\) cyclically.
Hence \(X^2=0\).
For any integral lift of degree below \(n\), its value at each \(n\)-th root divided by \(\sqrt{p^l}\) is integral over \(\mathbb Z\) because its square is integral.
Fourier summation against the inverse powers and squaring give \(p^l\mid n^2 c^2\) for every coefficient \(c\).
Thus \(p\nmid n\) bounds the order by \(p^{\lfloor l/2\rfloor}\), proving \(l\ge2e\) for order \(p^e\).
The extra resultant exclusion of v163 enters none of the projection, length lifting or precision arguments used here.

### Prime periods and energy

For shrinking strict records the bounded degree coefficient sets at multiplicative measure at most two are finite, so \(d\to\infty\).
Strict decrease excludes zero roots and proper factors, and below \(\log 2\) the endpoints have modulus one.
Smyth's strict threshold gives reciprocity eventually.
Voutier's Corollary 2 gives the total natural logarithm \(\mu=d\,h(\alpha)>2/\log^3(3d)\) for these nontorsion roots.
In particular \(n\mu\to\infty\) uniformly for \(d^3<n\le Qd^3\).
For \(N=d^3\) the parameter in v154 is
\[
 \eta_N=O\left((\log\log(3d))^2
       \left(\frac{\log^5(3d)}{d^2}+\frac{\log(3d)}{\sqrt d}\right)\right)=o(1).
\]
The lower count from C219 v9 gives \(\gg_Q d^3/\log(2d)\) primes for fixed sufficiently large \(Q\).

For the exclusions in v163 it suffices here to count prime divisors of \(2d\Delta\).
The bound \(\log\Delta\le d\log d+(2d-2)\mu\) and the factorial lower bound on a product of distinct primes give \(O(d)\) such divisors.
Each has at most \(d\) residual root orders, and \(0<|P(1)|\le 2^d e^\mu\) excludes only \(O(d)\) further prime periods.
The total excluded fraction tends to zero.
Passing to order \(p\) preserves the zero sum.
For \(p=n\) the exclusion at one makes \(P\) invertible modulo \((z-1)^n\).
For \(p\ne n\) a nonzero numerator vanishing at one must survive at another root by separability and the degree bound.
This forces a root of \(P\) of order \(n\), giving the asserted simultaneous restriction.

For the order estimate in v154 the v113 determinant product loses at most one prime per root by separation of the nonzero fractions for distinct prime denominators.
Near zero the radial and angular comparison retains the factor product \(e^{-\mu}|P(1)|\).
The resulting logarithmic error \(O_Q(d\log(2N))+\mu\) is \(o(n\mu)\).
The image of \(S-1\) in \(K_n\) is contained in \(H_n\) and has index \(|P(1)|\) in \(K_n\) by the constant kernel.
This verifies \(\log|H_n|\sim n\mu\) on the intersection of the retained sets.
A constant in the constructed primary subgroup is killed by both \(n\) and a power of \(p\ne n\), hence is zero.

By the product decomposition \(Y_D\) lies in the ideal generated by \(p^j\) in the whole cyclic ring at precision \(2j\).
The power basis permits coefficientwise division to precision \(j\), giving \(E=p^{-2j}\sum_i a_i^2\) after centering.
For \(f=1\), the equation \(zY_D=\eta Y_D\) gives consecutive coefficients in ratio \(\eta^{-1}\), so all \(n\) divided coefficients are units since at least one is.
The limitation on centered coefficients concerns control of the full list and its energy.
Each centered torus coordinate has absolute value at most \(1/2\).
For fixed \(\epsilon>0\) the cubic lower endpoint eventually exceeds \(d\log^{22+\epsilon}(3d)\).
Thus v151 implies \(\mu E\to\infty\) for any sequence of these nonzero points on shrinking records.
The last comparison requires nonconstancy, already verified here.

### Evidence and limits

I checked the selected decisions and relevant findings for v35, v151, v154, v161, v162 and v163.
The reviewed prefixes for v35, v151, v154, v161 and v163 match the recorded digests at 27,255, 22,856, 31,091, 16,388 and 16,501 bytes respectively.
The R2285 digest does not match a prefix of current v162.
Its decision records a clarification of the reciprocal sign, which is positive here.
I checked the current fold argument directly and used R2285 for comparison only.
I used the reviewed prime theorem of v151 at its stated scope and checked its application and final prime argument.
I did not repeat the full proof of its earlier estimates.
I checked the cited local source inspections at the passages bound below and accepted the stated inputs at those scopes without reauditing the original papers.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Aim and provenance](../../claims/Yin_C_G0933_v165.md#origin) | I checked the direct choice of a factor and the attribution of the correction. |
| [Finding](#finding) | [C933 v165 statement](../../claims/Yin_C_G0933_v165.md#statement) | I checked both quantifiers, the prime restrictions, exact denominators, lengths and translate ranges. |
| [Finding](#finding) | [One list](../../claims/Yin_C_G0933_v165.md#one) | I checked primary reduction, ordinary cancellation, all support endpoints and both modified lengths. |
| [Finding](#finding) | [Primary factors](../../claims/Yin_C_G0933_v165.md#factors) | I checked the lifts, sum coordinate, component kernels and maximum exponent. |
| [Finding](#finding) | [Two lengths](../../claims/Yin_C_G0933_v165.md#lengths) | I checked the power sums, sign choice, eigenvectors and simplicity in the length parameter. |
| [Finding](#finding) | [Full precision](../../claims/Yin_C_G0933_v165.md#lifting) | I checked the block induction, digits, normalized projections and boundary degrees. |
| [Finding](#finding) | [Equations (7) through (9)](../../claims/Yin_C_G0933_v165.md#derivative) | I checked the entire coefficient sequence, both boundary terms, the Laurent expansion and the residual difference. |
| [Finding](#finding) | [Equation (10)](../../claims/Yin_C_G0933_v165.md#construction) | I checked exact division, component support, the unit, exact order, generation and both multiplier degrees. |
| [Finding](#finding) | [Periods and centered coordinates](../../claims/Yin_C_G0933_v165.md#scope) | I checked density, the subgroup size, nonconstancy, coefficient division and the energy comparison. |
| [Finding](#finding) | [v163 assumptions](../../claims/Yin_C_G0933_v163.md#statement) | I separated the stronger resultant hypothesis from the steps used in v165. |
| [Finding](#finding) | [v163 projections](../../claims/Yin_C_G0933_v163.md#lists) | I verified the Gram test, integral input and divisibility before folding. |
| [Finding](#finding) | [v163 period matrix](../../claims/Yin_C_G0933_v163.md#gram) | I checked the ordinary transpose pairing and the full block with inverse roots. |
| [Finding](#finding) | [v163 blocks](../../claims/Yin_C_G0933_v163.md#lifting) | I verified the congruence for odd primes and its use at each offset. |
| [Finding](#finding) | [v163 precision](../../claims/Yin_C_G0933_v163.md#reach) | I checked the lower bound for arbitrary sums at a common precision and the earlier preimage comparison. |
| [Finding](#finding) | [v163 prime exclusions](../../claims/Yin_C_G0933_v163.md#periods) | I checked the order test simultaneously for all primary components and the zero sum subgroup estimate. |
| [Finding](#finding) | [v161 closed lists](../../claims/Yin_C_G0933_v161.md#statement) | I matched both modified intervals to the remainder characterization. |
| [Finding](#finding) | [v161 lift](../../claims/Yin_C_G0933_v161.md#remainder) | I checked projection of the integral remainder after recurrence extension. |
| [Finding](#finding) | [v161 integrality](../../claims/Yin_C_G0933_v161.md#order) | I checked the Fourier sum and integer divisibility from its square. |
| [Finding](#finding) | [v162 uniform bound](../../claims/Yin_C_G0933_v162.md#statement) | I checked the hypotheses for arbitrary positive multiples of the period. |
| [Finding](#finding) | [v162 boundary polynomial](../../claims/Yin_C_G0933_v162.md#square) | I checked the extra factor in differentiation and the Vandermonde bound on the order. |
| [Finding](#finding) | [v162 primary estimate](../../claims/Yin_C_G0933_v162.md#local) | I checked the valuation gain on the nilpotent summand for primes away from the discriminant. |
| [Finding](#finding) | [v35 records](../../claims/Yin_C_G0933_v35.md#records) | I checked attainment, degree growth, irreducibility and eventual reciprocity. |
| [Finding](#finding) | [v154 varying polynomials](../../claims/Yin_C_G0933_v154.md#range) | I checked the hypotheses and order estimate in (21) with the cubic lower endpoint. |
| [Finding](#finding) | [v154 constant frequency](../../claims/Yin_C_G0933_v154.md#fourier) | I checked the kernel of the difference and the order comparison with the cyclotomic module. |
| [Finding](#finding) | [v113 determinant](../../claims/Yin_C_G0933_v113.md#order) | I checked the angular exclusions, radial estimate at zero and resulting loss in (6) and (7). |
| [Finding](#finding) | [C219 v9 interval count](../../claims/Yin_C_G0219_v9.md#selection) | I checked the elementary prime count for sufficiently large fixed ratio. |
| [Finding](#finding) | [v151 energy theorem](../../claims/Yin_C_G0933_v151.md#statement) | I checked the squared distance, nonconstant minimum and period threshold in (1). |
| [Finding](#finding) | [v151 prime periods](../../claims/Yin_C_G0933_v151.md#prime) | I checked the final prime action and grid estimate at the reviewed theorem interface. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | I used the preprint v1 root formula and natural logarithm on pages 1–2. |
| [Finding](#finding) | [Den09 normalization](../literature/Den09/Yin_U001.md#height-normalization-finding) | I checked the degree factor distinguishing total measure from normalized height. |
| [Finding](#finding) | [Smy71 U001](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | I checked the strict threshold on printed page 169 for the eventual minimizers. |
| [Finding](#finding) | [Smy71 source scope](../literature/Smy71/Yin_U001.md#smy71-u001) | I checked the inspection of pages 169–175 and the inapplicability of the endpoint objection. |
| [Finding](#finding) | [Vou96 U001](../literature/Vou96/Yin_U001.md#height) | I checked Corollary 2 in the author manuscript with the degree of the nontorsion root. |
| [Finding](#finding) | [Smy08 U003](../literature/Smy08/Yin_U003.md#smy08-discriminant-separation) | I checked the polynomial discriminant and preprint v2 equation (33) for the exceptional count. |
| [Finding](#finding) | [Mat96 U001](../literature/Mat96/Yin_U001.md#mat96-normalized-confluent-interface) | I checked Lemma 4 on printed page 417 at multiplicity one in the evaluation matrix. |
| [Finding](#finding) | [Mil22 U001](../literature/Mil22/Yin_U001.md#cyclotomic-degree) | I checked the prime cyclotomic degree in Lemma 5.9 and Theorem 5.10 for the Fourier and energy inputs. |
| [Finding](#finding) | [v164 comparison](../../claims/Yin_C_G0933_v164.md#derivative) | I compared the former expressions (7) and (9) only after deriving the new ones. |
| [Finding](#finding) | [v164 decision](../../claims/Yin_C_G0933_v164.md#decision-missing-constant) | I checked the recorded scope of the earlier gap. |
| [Finding](#finding) | [R2288](Yin_R_G2288_v1.md#finding) | I compared the earlier discrepancy and residue with my computation for v165. |
| [Finding](#finding) | [R2284](Yin_R_G2284_v1.md#finding) | I compared the interval criterion and integral Fourier sum in v161. |
| [Finding](#finding) | [R2285](Yin_R_G2285_v1.md#finding) | I compared the reciprocal sign and uniform bound with the current v162 argument. |
| [Finding](#finding) | [R2287](Yin_R_G2287_v1.md#finding) | I compared the Gram induction, precision obstruction and period exclusions in v163. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | I checked the strict record conclusions used from v35. |
| [Finding](#finding) | [R2256](Yin_R_G2256_v1.md#finding) | I compared the exceptional fraction and group order at the selected scale in v154. |
| [Finding](#finding) | [R2250](Yin_R_G2250_v1.md#finding) | I checked coverage of the v151 prime theorem and the restriction to nonconstant points. |
| [Finding](#finding) | [R2251](Yin_R_G2251_v1.md#finding) | I checked the second review of the v151 prime estimate and its constant exception. |
