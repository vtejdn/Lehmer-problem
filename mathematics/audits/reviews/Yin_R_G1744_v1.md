---
author: Yin
---

# Independent whole-proof review of the signed Hankel forms and mixed inverse

## Finding

At 2026-12-13T11:42 UTC I completed the mathematical review for Yin as a separate Codex reviewer with no role in developing the proof.
I examined the entire [C917 v146 candidate](../../claims/Yin_C_G0917_v146.md#data), SHA-256 `6DC4F9B81D34855B6417C696E629E1EA645F935844214051C8EA87022A301D11`, through the last sentence of the example.
I received the fixed input and scope without proposer discussion or defenses.
I checked the arguments, required premises and arithmetic before comparing the relevant prior project findings.

**The whole proof supports adoption at its stated scope.**
I found no mathematical gap, unresolved premise or circular dependence.
The Cauchy inversion step lacks attribution, for which I give a checked reference below.
This finding makes no assessment decision and covers neither later revisions nor completion of [G0001](../../tasks/Yin_T_G0001_v1.md#contract).

### Integral forms and signs

Coprimality excludes odd degree by the common root \(-1\).
Both root sets are nonzero and closed under inversion, and simplicity excludes fixed points since reciprocal roots at \(1\) or \(-1\) in even degree would have vanishing derivative.
Monicity gives free integral power bases even for reducible polynomials.
In [v77](../../claims/Yin_C_G0917_v77.md#statement) multiplication modulo \(z^n\) gives entry \([z^{i-l}]U\) for \(i\ge l\) and zero otherwise.
Thus \(A,A^{-1}\) use \(a,b\) respectively and have unit diagonal.
The expansions \(R-1=qC/P\) and \(R^{-1}-1=-qC/Q\) in integral series give every required divisibility, including for nonmaximal \(q\) and \(q=1\).
This proves integrality of the three matrices.

The polynomial part of \(R\) is one and its simple pole coefficients are \(w_x\).
For \(n\ge1\) the coefficients at zero and infinity agree by reciprocity, giving
\[
 a_n=-\sum_x w_x x^{-n-1}=\sum_x w_x x^{n-1}.
\]
Indeed inversion at \(x\) has derivative \(-x^{-2}\), so \(w_{1/x}=-w_x/x^2\).
Interchanging the polynomials gives both signs for \(b_n\) with \(v_y\).
Taking \(n=i+l+1\) yields the first two sums of (1), with ordinary transpose even on the unit circle.
The zero expansion agrees with [v131 (5)](../../claims/Yin_C_G0917_v131.md#residues) for the corresponding complete polynomials.
No deletion estimate or unchanged weight after deletion is used.

The interpolation polynomial at \(x\) is \(P(z)/((z-x)P'(x))\).
Its top coefficient proves the remainder formula and hence trace integrality for \(C/P'\) paired with any element of \(O_P\).
The same reasoning applies to \(-C/Q'\) on \(O_Q\).
This verifies the extension of the [C904 v165 pairing](../../claims/Yin_C_G0904_v165.md#ideal) to products, since the split trace sums all coordinates.
Reversing columns makes the numerator-one pairing unit lower triangular.
Multiplication on one argument by \(C\) therefore gives
\[
 \det H_+=(-1)^{d(d-1)/2}\prod_x C(x)
         =(-1)^{d(d-1)/2}\operatorname{Res}(P,Q)/q^d .
\]
Each factor is nonzero.
The modulus is the positive integer \(e^\tau\), with exactly \(d\log q\) subtracted in \(\tau\).

### Mixed trace, blocks and minors

For (4), cancellation of \(1-xz\) in \(P(z)\) leaves numerator degree \(d-1\).
At \(1/y\) the coefficient of \((1-yz)^{-1}\) is
\(-y v_{1/y}/(1-x/y)=v_y/(y-x)\).
Disjointness makes every denominator nonzero, and strict properness leaves no polynomial part.
Taking the first \(d\) coefficients multiplies \(V_X^t\) on the left by \(A^{-1}\).
This gives \(K=V_Y^t D V_X\) with \(D_{yx}=v_yw_x/(q(y-x))\), so rows refer to \(Q\) and columns to \(P\).
Multiplication of this weight by \(Q'(y)P'(x)\) gives \(C(x)(P(y)-P(x))/(y-x)\) because \(P(x)=0\).
The divided difference is integral as a polynomial.
For products of fields the embeddings here are those of the individual factors, equivalently the complex evaluations of the algebras.
Independent evaluation in each variable uses all \(d^2\) pairs, also for coincident fields.

The lower-left entry at block indices \(i,l\) is \(a_{d+i-l}=q(H_+J)_{il}\), and the inverse block uses \(b_{d+i-l}\).
Block inversion gives \(qH_-J=-qA^{-1}H_+JA^{-1}\).
Reversal sends each lower Toeplitz diagonal to the corresponding upper one, giving \(JA^{-1}J=A^{-t}\).
Consequently \(H_-=-A^{-1}H_+A^{-t}\) and \(AH_-=-H_+A^{-t}=-K^t\).
This proves the remaining determinant equalities in (2), even with signs since \(d\) is even.
The two-sided integral unimodular equivalences give the same Smith invariants.
Expanding a minor of each product and then using the inverse equivalence gives both divisibilities of the gcd at every order.

### Inverse coefficient polynomials

The congruence \(CV=1\bmod P\) is solvable uniquely in degrees below \(d\) over \(\mathbb Q\) since \(qC=Q-P\).
The numerator of the first polynomial in (3) vanishes on \(z=w\), and division lowers each separate degree to at most \(d-1\).
With the [C147 v96 sign](../../claims/Yin_C_G0147_v96.md#projection) its values on \(X^2\) vanish off the diagonal and equal \(P'(x)V(x)=q/w_x\) on the diagonal.
These are the entries of \(V_X H_+^{-1}V_X^t\).
For \(H_-^{-1}\) replace \(P,V\) by \(Q,V_-\) with \((-C)V_-\equiv1\bmod Q\) and \(\deg V_-<d\), giving diagonal \(Q'(y)V_-(y)=q/v_y\).
For example, \(P=z^2+1,\ Q=z^2+3z+1,\ q=1\) give \(H_+=\operatorname{diag}(3,-3)\), so inverse entries can have denominators.

For \(E_{xy}=q/(x-y)\) and \(f=P/Q\), direct multiplication gives
\[
 (ED)_{xx'}=w_{x'}\sum_y\frac{v_y}{(x-y)(y-x')}
 =w_{x'}\begin{cases}
 (f(x)-f(x'))/(x-x'),&x\ne x',\\
 f'(x),&x=x'.
 \end{cases}
\]
Both values of \(f\) are zero and \(f'(x)=-\sum_y v_y/(x-y)^2=P'(x)/Q(x)=1/w_x\).
Thus \(ED=I\), so \(D^{-1}=E\) since both matrices are square.
Inverting the mixed factorization gives \(V_XK^{-1}V_Y^t=E\), reversing the roles of the bases.
The coefficient polynomial therefore has values \(q/(x-y)\), with \(z-w\) in (3).
Separate monic reduction and the two invertible evaluation matrices identify the quotient with the array space after scalar extension to \(\mathbb C\).
This proves existence and uniqueness in the stated degrees, with rational coefficients from \(K^{-1}\).
The assertion represents \(q\) times the inverse of the difference in the rational tensor algebra and implies no integral inverse in general.

### Powers and the exact example

For every positive exponent the degree hypothesis makes the powered conjugates distinct.
Inversion pairs them without fixed points since a conjugate powering to \(\pm1\) would force torsion.
Each pair contributes a monic reciprocal quadratic, so \(F_l\) is the monic minimum, including its constant term one.
The maxima for \(j>k\) are different powers of a number greater than one.
Irreducibility then rules out even one common root.

For [C911 v1 (3)](../../claims/Yin_C_G0911_v1.md#digits) take \(a=k=p^{u-1}\), hence \(v_p(a)=u-1\).
I checked the [underlying contraction](../../claims/Yin_C_G0904_v244.md#digits) on the full monic coefficient vector \(c\).
Subtracting \(c_i^p\) from the corresponding signed elementary symmetric function of the powered formal roots gives zero modulo \(p\), including the signs for \(p=2\).
Dividing the difference by \(p\) leaves an integral symmetric polynomial in the roots, hence an integral polynomial \(G_i(c)\) in the coefficients.
The coefficient maps are therefore \(c_i^p+pG_i(c)\).
They fix integral inputs modulo \(p\).
For a change by \(p^s e\), \(s\ge1\), the linear term in the binomial expansion contains \(p^{s+1}\) and higher terms contain \(p^{2s}\).
The change in \(pG_i\) is divisible by \(p^{s+1}\) as well.
This gives one digit initially and \(u-1\) further digits, exactly the required modulus \(q=p^u\) even at \(u=1\) and with repeated residue roots.
For negation, even degree preserves monicity and reciprocity, the coefficients agree modulo two, and opposite roots would contradict distinctness at \(2h\).
This holds for every positive \(h\).

I matched \(L\) to [C226 v1](../../claims/Yin_C_G0226_v1.md#lehmer-joint-prime-control) and checked its admissibility independently.
Writing \(L(z)=z^5 g(z+z^{-1})\) gives \(g(t)=t^5+t^4-5t^3-5t^2+4t+3\).
Modulo two it has no linear factor and remainder \(t\) modulo \(t^2+t+1\), hence is irreducible.
At \(-2,-3/2,-1,0,1,2,3\) the values are \(-1,3/32,-1,3,-1,-1,159\).
There are four roots in \((-2,2)\) and one in \((2,3)\).
For a root \(t\), \(t^2-4\) is negative at a real embedding and cannot be a square in \(\mathbb Q(t)\).
The quadratic lift therefore has degree ten over \(\mathbb Q\) and exactly one conjugate outside the unit circle.
Its fiber under each positive power is a singleton, so the common embedding fiber size is one as in [C219 v1](../../claims/Yin_C_G0219_v1.md#expanding-prime-count).

I recomputed the two displayed coefficient lists exactly in two ways.
The logarithmic derivative gives \(t_i=\sum_r\beta_r^i\), hence \(n f_n=-\sum_{i=1}^n t_{hi} f_{n-i}\) and \(90\) suffices.
Independently, if \(F(z)=U(s)+zV(s)+z^2W(s)\), \(s=z^3\), multiplying over the three rotations by cube roots of unity gives \(U^3+sV^3+s^2W^3-3sUVW\) as the next polynomial in \(s\).
Two successive applications to \(L\) agreed coefficient by coefficient with the recurrence and the candidate.

Exact series division through \(2d-1=19\) gave \(a_{19}=-32166\) and
\[
\begin{aligned}
 (a_{10+i}/9)_{i=0}^9&=(-45,-77,-124,-196,-312,-504,-822,-1344,-2194,-3574),\\
 (b_{9-i})_{i=0}^9&=(186273,43200,10026,2322,540,126,27,9,0,1).
\end{aligned}
\]
The last entry of the first vector gives \((H_+)_{9,9}=-3574\) and the dot product gives \(K_{9,9}=-13676869\).
After swapping the first two rows of \(H_+\), the successive leading determinants are \((-1,1,-3,2,-2,-7,4,8,4,1)\).
Exact rational elimination on each original matrix gave determinant \(-1\), hence \(\tau=0\).
The phrase “at determinant one” in the introduction to the example means absolute determinant one, as displayed on line 173.
I also checked both Bézout numerators by multiplying the inverse coefficient polynomials by \(z-w\).
With \(M_P,M_Q\) the power-basis multiplication matrices of the generators and \(e_0\) the first coordinate vector, the computed inverse gave \(M_PK^{-1}-K^{-1}M_Q^t=9e_0e_0^t\).
This is the coefficient check of the mixed remainder \(9\).
These finite checks yield no asymptotic bound.

### Sources and prior evidence

I inspected the cited Chemnitz 2008-09 edition of Heinig and Rost, *Bezoutians*, directly.
On [p. 39, §7.1](../../literature/pdf/HR08.pdf#page=39) the Laurent coefficient \(h_{i+l-1}\) in one-based indices becomes \(h_{i+l+1}\), omitting the constant.
The reduced proper function \(C/P\) gives the required coefficients and [p. 42, (7.7) and Proposition 7.8](../../literature/pdf/HR08.pdf#page=42) gives the same factorization at \(k=d\).
The [definition on p. 11](../../literature/pdf/HR08.pdf#page=11) and [Theorem 7.19 on p. 46](../../literature/pdf/HR08.pdf#page=46) agree with (3).
In (7.14) use \(u=P,\ v=V,\ p=C\) and the source's polynomial \(q=(1-VC)/P\).
Both multipliers have degree below \(d\), and \(P,V\) are coprime by the congruence.

**Attribution follow-up for lines 135–143.**
The candidate proves the classical Cauchy matrix inverse without identifying it.
I checked [V. Prokofev and A. Zabrodin, *Elliptic Cauchy matrices*, arXiv:2305.02837v1, §1, pp. 1–2, (1.1) and (1.3)](https://arxiv.org/pdf/2305.02837v1#page=2).
For the two simple disjoint lists the source matrix is \(E/q\).
In its inverse entry \(i,j\) the two products with their respective factors \(x_i-y_i,\ x_j-y_j\) give \(-v_{y_i}\) and \(w_{x_j}\).
Division by \(x_j-y_i\) gives \(qD_{y_i x_j}\).
This identifies the array inversion only.
The transfer to the integral forms and mixed coefficient polynomial is checked above.
The responsible author should add this attribution and bibliography entry.
Both literature comparisons concern attribution, with no reliance on an unexamined external proof or claim of priority.

After the independent checks I compared [R1126](Yin_R_G1126_v1.md#finding) and [R562 v1967](Yin_R_G0562_v1967.md#finding) on coefficient precision and [R513](Yin_R_G0513_v1.md#current-joint-minor-finding) on the polynomial input.
The latter is a self-review and supplies no independent check of the ninth-power calculation.
I also compared the equal-fiber argument in [R509](Yin_R_G0509_v1.md#current-finite-prime-finding) and the identification of \(L\) in [R523](Yin_R_G0523_v1.md#current-excess-two-salem-finding).
The relevant conventions agree with [R1607](Yin_R_G1607_v1.md#finding), [R1729](Yin_R_G1729_v1.md#finding), [R562 v1849](Yin_R_G0562_v1849.md#finding) and [R1349](Yin_R_G1349_v1.md#finding).
No unrelated volume, period, prediction or Salem classification theorem is needed.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C917 v146 hypotheses](../../claims/Yin_C_G0917_v146.md#data) | Coprime monic reciprocal pair, degree, simplicity, coefficient modulus, orders and bases. |
| [Finding](#finding) | [Definitions](../../claims/Yin_C_G0917_v146.md#forms) | Both series, all matrices, mixed orientation, residues and logarithmic normalization. |
| [Finding](#finding) | [Whole statement](../../claims/Yin_C_G0917_v146.md#statement) | All of (1)–(3), integrality, nonsingularity, Smith and minor assertions, all three inverses and denominators. |
| [Finding](#finding) | [Signed trace proof](../../claims/Yin_C_G0917_v146.md#trace) | Both expansions, reciprocal signs, trace duality for products, resultant, determinant and lower bound. |
| [Finding](#finding) | [Mixed proof](../../claims/Yin_C_G0917_v146.md#mixed) | Every pole in (4), tensor weight, both Taylor blocks, reversal, signs, transpose and all determinantal divisors. |
| [Finding](#finding) | [Inverse proof](../../claims/Yin_C_G0917_v146.md#inverse) | Bézout inversion in both orders, Cauchy inversion, factor order, scaling, rationality and unique reduced representative. |
| [Finding](#finding) | [Power applications](../../claims/Yin_C_G0917_v146.md#powers) | Degree, minimal polynomials, disjointness and full moduli for every indicated prime power and negation. |
| [Finding](#finding) | [Ninth power](../../claims/Yin_C_G0917_v146.md#example) | Input admissibility, both polynomial lists, recurrences, cutoffs, three determinants, two entries and finite scope. |
| [Finding](#finding) | [C917 v77](../../claims/Yin_C_G0917_v77.md#statement) | Truncated multiplication definition and basis order only. |
| [Finding](#finding) | [C917 v131](../../claims/Yin_C_G0917_v131.md#residues) | Comparison with both zero-expansion signs in (5) and the distinction between full and surviving weights. |
| [Finding](#finding) | [C904 v165](../../claims/Yin_C_G0904_v165.md#ideal) | Remainder coefficient pairing and unimodularity, with the extension checked in v146. |
| [Finding](#finding) | [C147 v96](../../claims/Yin_C_G0147_v96.md#projection) | Bézout sign and order of coefficients only. |
| [Finding](#finding) | [C911 v1](../../claims/Yin_C_G0911_v1.md#digits) | Coefficient congruence (3) at the preceding prime power. |
| [Finding](#finding) | [C904 v244](../../claims/Yin_C_G0904_v244.md#digits) | Universal coefficient contraction and iteration with arbitrary residue multiplicities. |
| [Finding](#finding) | [C226 v1](../../claims/Yin_C_G0226_v1.md#lehmer-joint-prime-control) | Degree-ten polynomial and power admissibility only. |
| [Finding](#finding) | [C219 v1](../../claims/Yin_C_G0219_v1.md#expanding-prime-count) | Equal embedding fibers with one expanding conjugate. |
| [Finding](#finding) | [HR08 §2.1](../../literature/pdf/HR08.pdf#page=11) | Generating polynomial and orientation. |
| [Finding](#finding) | [HR08 §7.1](../../literature/pdf/HR08.pdf#page=39) | Laurent convention (7.1)–(7.4) and index shift. |
| [Finding](#finding) | [HR08 §7.2](../../literature/pdf/HR08.pdf#page=42) | Simple residues and Proposition 7.8 at the full degree. |
| [Finding](#finding) | [HR08 §7.6](../../literature/pdf/HR08.pdf#page=46) | Theorem 7.19 and (7.14) at the stated polynomial substitution. |
