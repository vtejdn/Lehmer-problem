---
author: Yin
---

# Integer generators and short rational presentations of finite Euler lists

<a id="finding"></a>
## Independent whole-proof finding

**I recommend acceptance of [C0917 v28](../../claims/Yin_C_G0917_v28.md#statement) at its stated scope.**
At 2026-12-12T22:48 UTC I found no mathematical gap in (1)–(8), the sufficient condition, the sequence assertion or the dyadic application.
The conclusion gives bounded length for a presentation of each specified finite interval.
It supplies neither an all-orders identity for the Euler coefficients nor a determinant upper bound.
This finding makes no adoption or Task decision.

Yin is the human record author.
I reviewed as a separate Codex agent with no role in development or repair.
I received the fixed candidate and checking scope without proposer discussion, defense or a prior verdict on it.
I worked through the complete argument and the necessary dependency passages before consulting the earlier findings on those inputs.
The section headings refer to the 10,301-byte working text of Yin_C_G0917_v28.md, lines 1–173, SHA-256 `1D01B6F7D42BA451204396EEB60CF310A04E7A8F5E1D39FC1C4BC143E21AB581`.

### From the determinant to one measure through twice the endpoint (lines 10–40 and 70–92)

Successive division by the previously determined binomials leaves a constant-one integral series whose coefficient at order \(n\) is \(-e_n\).
This gives existence and uniqueness even with negative exponents, since every order uses finitely many factors.
Raising to \(b\) multiplies the exponents by \(b\), preserving support, and expanding the negative logarithm divided by \(b\) gives \(l_n=(Je)_n\) with the divisor weight \(1/h\).
No global logarithm through a zero of \(X\) or \(Y\) is needed.

For \(D=X-Y\ne0\) the first nonzero coefficient is an integer of modulus at least one.
Removing its initial monomial and using centered Jensen gives \(0\le Z_D\le m(D)\le C_0b\) in [v27](../../claims/Yin_C_G0917_v27.md#statement).
Put \(L_b=\log(2+\log(2+b))>1\).
The count for v27 (4) is exactly \(t_N\), so
\[
 (1+t_N)\log(2+M+\log(2+t_N))\ll_{M_0}(1+b/L_b)L_b\ll b.
\]
Thus \(h_s/b\ll_{M_0,C_0}1\) at \(s=1/N\), including \(N=1\) and an empty initial list.
For \(b=1\) only \(t_N=0\) meets (2).
In the underlying [summation](../../claims/Yin_C_G0917_v27.md#sum) each occupied denominator is used once regardless of exponent size, and its charge is at most \(\sum_{a\le1/n}\sqrt{an}\) over dyadic \(a\), uniformly bounded.
The height in the remaining logarithm is absorbed with \(1+t_N\) intervals, so there is no degree or gap dependence.

With the Fourier convention of [v26](../../claims/Yin_C_G0917_v26.md#reflection), put \(w_s=-2b^{-1}\log|R(e^{-s}e(x))|\).
Its norm is \(2(2h_s-m_s(X)-m_s(Y))/b\le4h_s/b\) since the two constant terms are one.
The coefficient of \(-2\log|1-\gamma e(x)|\) at \(n>0\) is \(\gamma^n/n\) for \(|\gamma|\le1\) and \(\bar\gamma^{-n}/n\) outside.
Reflection changes the constant by a log modulus, and unit moduli are allowed by the square-summable radial limit.
Common occurrences cancel with signs in the coefficients but count with multiplicity in \(M=\sum_{\gamma}\log^+|\gamma|\).

Write \(\gamma=e^u e(\theta)\).
Undoing the damping leaves the exterior term \(r_n(s)\) with summand \(\epsilon_\gamma(\gamma^n-e^{2sn}\bar\gamma^{-n})/(bn)\) when \(u>s\), and zero otherwise.
For \(u>0\) its contribution to \(r_n(0)-r_n(s)\) is
\[
  \frac{\epsilon_\gamma e(n\theta)}b
  \int_{-u}^{-u+2\min(s,u)} e^{vn}\,dv .
\]
This covers \(u=s\) and \(0<u<s\) with upper endpoint \(u\), and \(u>s\) with upper endpoint \(2s-u\).
In every case the endpoint is at most \(s\) and total interval length is at most \(2M\).
For \(v\le0\) use the Poisson probability, with a point mass for \(v=0\).
For \(0<v\le s\) the even cutoff multiplier equal to \(e^{v|n|}\) through \(2N\) has bounded kernel integral uniformly in \(vN\in[0,1]\).
Indeed the compact symbols have uniformly bounded derivative variation, so the sampled second differences sum absolutely to \(O(1/N)\), giving kernel bounds \(O(N)\) and \(O(1/(N\|x\|_{\mathbb T}^2))\).
The same multiplier at \(v=s\) undamps \(w_s\).
Translation by \(-\theta\) gives the displayed phase, and conjugate occurrences with identical signs give a real even measure.
Subtracting the integrated correction from the undamped measure gives \(\widehat\sigma(n)=l_n-r_n(0)\) through \(2N\) with variation \(O((h_s+M)/b)\).
This proves (6) with one measure and no count assumption at \(2N\).
Even if the first cutoff is read as real, taking \(\lceil N\rceil\) in v27 (4) adds at most one occupied order, and the longer interpolation covers all integer orders through \(2N\).
The translated list uses integer indices and truncation orders.

### Exceptional indices and the translated pair (lines 26–63 and 91–121)

In [C0147 v213](../../claims/Yin_C_G0147_v213.md#statement) take the full list \(a_m=e_m\) through \(2N\) and weights \(\epsilon_\gamma/b\), including repetitions.
Use its actual \(M\) to define \(\tau=e^{-2M}/256\) and the sets \(S_j,\mathcal E\).
Here \(L=\max(1,\|\sigma\|_{\rm TV})\) since the absolute weights are at most one.
The empty exterior list is allowed.
I checked the analytic pair and the numerical estimate as follows.

The primitive inequality in v213 (5) has constant one because the normalized area integral assigns each positive Taylor order \(m\) weight \(4m^2\int_0^1 r^{2m-1}\log(1/r)\,dr=1\).
Each factor \(D_\gamma=(1-\gamma z)/(1-z/\bar\gamma)\) has boundary modulus \(|\gamma|\).
Write \(D_{\rm ext}\) for the product over all exterior occurrences.
The coefficients of \(-\log D_\gamma\) near zero are \((\gamma^n-\bar\gamma^{-n})/n\), and the coefficients of the Cauchy transforms \(g_\pm\) are the Fourier coefficients of the two Jordan parts.
Thus differentiation removes the unspecified constant, and multiplication by \(D_{\rm ext}\) cancels every interior pole in the logarithmic derivatives.
The function \(T=e^{-M}D_{\rm ext} u_+^2u_-^2\) in v213 has supremum at most one and \(T(0)\ge e^{-M}/16\) since \(u_\pm(0)\ge1/2\).
Each measure term in the normalized primitive costs at most one by \(u_\pm^2 g_\pm'/L=-u_\pm'\).
For a subproduct \(D_A\), the bound \(\|T/D_A\|_\infty\le e^{-M_A}\), where \(M_A\) is its sum of log moduli, cancels the bound \(e^{M_A}\) on its quadratic norm.
The positive and negative groups therefore cost at most \(2/(bL)\) together, even with coincident bases.
This gives normalized primitive norm at most four.
The Jordan parts of an even measure are even by uniqueness, and both signed subproducts are closed under conjugation.
Consequently the pair has real Taylor coefficients.

Write \(w(j)=\sum_{l\le j}|e_{n_l}|\) for the running mass in v213, with \(w(0)=0\).
For an exceptional \(j\), the sine weights in v213 give a probability with Fourier support in \(S_{j-1}\) and \(\widehat\rho(n_l)\ge\cos(\pi/(R_{j-1}+1))\) for \(l<j\) by nonnegative convolution of the neighbor inequalities.
The current term in the rotation average is \(T(0)^2e_{n_j}/L\).
The earlier terms cost at most \(2w(j-1)\sqrt{\pi/(R_{j-1}+1)}/L\le\tau/(2L)\) by the squared harmonic difference bound \(4|1-e(n_l x)|\) and the prescribed radius.
Integrality gives \(|Z_j|\ge\tau|e_{n_j}|/(2L)\).
In each contributing pair of frequencies exactly one is in \(S_{j-1}\), placing the other in \(S_j\setminus S_{j-1}\).
These differences are disjoint, so Cauchy–Schwarz gives \(\sum |Z_j|^2\le4\cdot1^2\cdot4^2=64\) over the exceptions.
The resulting bound is \(256L^2/\tau^2=2^{24}e^{4M}L^2\).

The coefficient comparison \(\sqrt\tau |e_{n_j}|\le4L+2w(j-1)\) gives \(1+w(j)\le(1+6L/\sqrt\tau)^j\).
Each nonexceptional index has a representation with earlier integer coefficients bounded by \(2R_{j-1}\), so substitution multiplies the maximum length so far, initialized at one, by at most \(2jR_{j-1}\).
Since \(\log R_{j-1}=O_{M_0,C_0}(j)\), this proves (3) using only exceptions seen so far.
The first occupied index is exceptional and a nonexceptional one is divisible by the preceding gcd.
Hence the number of strict decreases is at most \(\#\mathcal E-1\) for a nonempty list, and zero for the empty list.
There is no bound here on the number of nonexceptional indices.

For the translated range, subtract from \(\sigma\) the densities \(e_m(-2\log|1-e(mx)|)\) for \(m<N\).
Each unweighted density has coefficients \(1/h\) at \(\pm hm\), zero elsewhere, with norm in \(L^1\) at most \((2\sum_{h\ge1}h^{-2})^{1/2}<2\).
By (4) the adjusted variation increases by at most \(2W_0\).
The exterior terms stay fixed.
The adjusted data through \(N+H\) represent \(J\) of the integer list zeroed below \(N\).
Since \(N+H<2N\), only first harmonics remain, giving \(z^NK_H\) to this precision.

Let \(L_*\) bound the adjusted \(L\) uniformly in terms of \(M_0,C_0,W_0\).
Multiplying the new primitive by its \(L\) gives \(\|V\|_{H^2}\le4L_*\).
Applying \(z\,d/dz\) preserves the congruence modulo \(z^{N+H+1}\) in v213 (6).
All coefficients below \(N\) vanish on both sides, so division by \(Nz^N\) leaves precision modulo \(z^{H+1}\).
The derivative of the translated polynomial contributes \(TK_H+TzK_H'/N\), giving the minus sign in (7).
Since \(1+j/N<2\), the first term has norm at most \(8L_*\).
Multiplication by \(T\) and projection both contract \(H^2\), so the second costs at most \((\sum j^2|e_{N+j}|^2)^{1/2}/N\le W_1\).
Thus \(A=\Pi_H(TK_H)\), \(B=\Pi_HT\) satisfy \(A\equiv BK_H\) to the required precision.
Dividing both by \(D_*=\max(1,8L_*+W_1)\) gives combined squared norm at most two and permits \(c=e^{-M_0}/(16D_*)\) in (8).

### What the entropy collision forces (lines 123–151)

I used [C0147 v199](../../claims/Yin_C_G0147_v199.md#entropy) only up to the estimate on the restored difference in its collision argument.
Here the input consists of two real coefficient lists extended by zeros, with total squared weight at most two.
The finite congruence supplies its own separation.

Take \(q=c/4\) and denote the digit bound by \(d\) to distinguish it from the Mahler parameter.
For a weighted sum \(Z\) of independent centered digits uniform on \([-d,d]\cap\mathbb Z\), with sum of squared weights \(v\), the second and fourth moments are at most \(d^2v\) and \(3d^4v^2\).
The rounded \(J\) of \(Z/q\) has \(|J|\le2|Z|/q\) and \(J^2\le16Z^4/q^4\).
Comparison with masses proportional to \(e^{-t j^2}\) at \(t=d^{-2}\) and \(t=\log(1+1/v)\) gives respectively
\[
 \mathcal H(J)\le\log d+8/q^2+\log(1+\sqrt\pi)\quad(v\le2),
 \qquad
 \mathcal H(J)\le(48d^4/q^4+2)v .
\]
The second bound uses \(\sum_j e^{-t j^2}\le1+2v\) and \(v\log(1+1/v)\le1\) for \(v>0\), with deterministic output at zero.
Writing the two constants as \(C_q,C_{q,d}\), choose \(d\) large and then \(\epsilon>0\) small so that
\(\tfrac32(\log d+C_q)+C_{q,d}\epsilon<2\log(2d+1)\).
The leading coefficients of \(\log d\) leave a strict margin.
Reality is essential to this count of one rounded coordinate per order.

For \(w_n=(A_n^2+B_n^2)^{1/2}\), use \(J_0>2/\epsilon\) bands starting at \(t_0=2\).
Given \(t_j\), set \(D_j=1+\lceil2/t_j^2\rceil\).
For a set \(\Lambda\) of at most \(D_j\) nonnegative shifts containing zero, polynomial growth \(|k\Lambda|\le(k+1)^{D_j}\) gives a nonempty \(S\) of size at most \(N(D_j)\) with \(|S+\Lambda|\le3|S|/2\) by choosing \(S=k\Lambda\) just before a growth factor at most \(3/2\).
Larger factors at every step would give exponential growth.
Only then choose \(0<t_{j+1}<t_j\) with \(4dN(D_j)t_{j+1}<c/2\).
All thresholds can be fixed from \(c\) alone.
Some band \([t_{j+1},t_j)\) has squared weight at most \(\epsilon\).
Use \(\Lambda=\{0\}\cup\{n:w_n\ge t_j\}\) and retain pairs of weight at least \(t_{j+1}\).

Let \(A_0,B_0\) denote the retained polynomials.
Use digit polynomials \(X',Y'\) on \(S\) with all \(2|S|\) digits independent and round every coefficient of \((A_0X'+B_0Y')/q\).
At each output order the shifted weights use distinct indices and have squared sum at most two.
Outside \(S+\Lambda\) their squared sums total at most \(|S|\epsilon\).
Subadditivity bounds the joint entropy of all rounded outputs strictly below \(2|S|\log(2d+1)\), even though different outputs share digits.
An injective output would preserve the entropy of the uniform input, so there is a collision.
The two inputs have differences \(U,W\), not both zero, of total length at most \(4d\max_{j<J_0}N(D_j)\).
Equal rounded values give error at most \(q\) before division, and each of the two discarded tails uses at most \(|S|\) digit differences of modulus at most \(2d\).
Each restored coefficient of \(AU+BW\) has modulus at most \(q+4d|S|t_{j+1}<3c/4\).
This holds at **every** order of the polynomial products, including orders above \(H\), regardless of the starting orders of \(U,W\).

Remove the largest common monomial, counting a zero component as having infinite order.
The all-order bound persists by translation.
For this divided pair the original congruence on \(A,B\) gives
\[
 AU+BW\equiv B(KU+W)\pmod {z^{H+1}}.
\]
At a first nonzero coefficient of \(KU+W\) through \(H\) the right side has modulus at least \(B(0)\ge c\) by integrality.
This contradicts (8).
Thus \(KU+W\equiv0\bmod z^{H+1}\).
In particular \(K(0)U(0)+W(0)=0\), and at least one constant survived division, forcing \(U(0)\ne0\).
For \(K(0)\ne0\) also \(W(0)\ne0\).
Truncating now gives \(Q=\Pi_H U,\ P=-\Pi_H W\) without increasing length, and \(Q(0)\ne0\) permits formal division over \(\mathbb Q\).
Every coefficient through \(H\), including each zero, is correct.
The congruence used in this last step has no force past \(H\).
It gives no unit requirement on \(Q(0)\) or integrality guarantee for later coefficients.

### Sufficient condition, growing intervals and powered units (lines 61–64 and 151–173)

The weighted norm in (4) is at most \(H w(t_{N+H})\) in the running-mass notation.
Since \(N+H<2N\), (3) bounds this by \(H\exp(Ct_{N+H})\) with \(C\) depending only on \(M_0,C_0\).
This proves the sufficient condition with \(W_1=1\), retaining the earlier mass assumption.
At \(H=0\) the derivative term vanishes and (5) controls the constant itself.
The same reasoning permits \(W_0=0\) or \(W_1=0\).

For the sequence, \(t_{N_i}=k\), so (2) holds eventually and the preceding mass is uniformly bounded in terms of \(M_0,C_0,k\).
Infinite support makes every required rank available.
Already the ratio at \(k+1\) forces \(N_i\to\infty\) by the unit spacing of distinct indices.
For fixed \(t\ge k\) the count at \(n_{i,t}\) is exactly \(t\).
Choose strictly increasing integer thresholds \(I_t\) so that for all \(i\ge I_t\) condition (2) holds and
\[
  0\le(n_{i,t}-N_i)/N_i\le\min(e^{-Ct},1/t).
\]
With \(C>0\), taking the largest eligible \(t\) gives \(t_i\to\infty\), \(H_i<N_i\), \(H_i/N_i\to0\) and \(H_i\ge t_i-k\).
One common length bound works with \(W_1=1\).
For the finite initial segment one can take \(t_i=k,\ P=e_{N_i},\ Q=1\).
Even there a bound depending only on \(M_0,C_0,k\) follows directly from v27 (4) with count \(k\) and \(b_i\ge1\), then (6) and the mass recursion above.
Neither the rate of the thresholds nor the polynomials need be common to different sequences or inputs.

For [v25 (14)](../../claims/Yin_C_G0917_v25.md#dyadic) the full conjugate list gives integral \(F_j\) of constant term one and \(m(F_j)=j\mu\) with multiplicity.
For \(a=2^r\) the coefficient map for squaring fixes integral vectors modulo two and gains one digit on congruences modulo \(2^s,\ s\ge1\), since each coordinate is its square plus twice an integral polynomial.
Iteration and reversal give \(F_a\equiv F_{2a}\pmod{2a}\).
For \(a>1\), extracting the constant-one root of \(F_a/F_{2a}=1+2azD(z)\) with integral formal \(D\) uses coefficients \((2a)^m\binom{1/a}{m}\) of 2-adic valuation \(m-v_2(m!)\ge1\) for \(m\ge1\).
At odd primes the recursion divides by a unit.
Thus \(G_a^a=F_a/F_{2a}\) with integral \(G_a\), also immediate for \(a=1\).
For cyclotomic products \(A,B\) of constant term one this gives exactly
\[
 \frac{A^aF_a(-z)F_{2a}(z)}{B^aF_a(z)F_{2a}(-z)}
 =\left(\frac AB\frac{G_a(-z)}{G_a(z)}\right)^a,\qquad M=6a\mu.
\]
For the rotated determinant the degree hypothesis of v25 rules out opposite \(2a\)-th powers by injectivity at \(4a\).
A base of largest modulus \(\rho^{2a}>\rho^a>1\) consequently survives both the smaller powers and all torsion corrections.
The unrotated version has root \((A/B)G_a\), total \(3a\mu\) and a surviving largest base even without degree preservation.
A finite Euler product raised to \(a\) could have only torsion zeros and poles in \(\mathbb C^\times\), proving infinite support in both cases.

Bounded normalized cost concerns the chosen differences.
If only the normalized infima are bounded, one can choose corrections within \(a\) of the infima without assuming attainment.
The count in (2) is taken after correction and is still required for (3).
No distribution of exterior moduli is prescribed.
The sequence conclusion additionally assumes \(a\to\infty\) and the stated concentration of occupied indices.
The [common Lehmer contract](../../tasks/Yin_T_G0002_v1.md#contract) remains outside this conclusion.

### Dependency evidence and source limits

After the direct checks I compared the relevant arguments and bindings in [R1547](Yin_R_G1547_v1.md#finding), [R1545](Yin_R_G1545_v1.md#finding), [R1544](Yin_R_G1544_v1.md#finding) and [R1546](Yin_R_G1546_v1.md#finding).
The proof texts preceding the assessments of C0917 v27, v26, v25 and C0147 v213 respectively reproduce their reviewed digests.
I use v27 (4) at its proved scope, v26 only for (2)–(4), v25 for the multiplier and powered inputs, and v213 for its finite theorem and analytic construction.
Neither the concentration theorem of v26 nor a small-measure hypothesis of v25 enters the finite estimates.

I also compared [R1522](Yin_R_G1522_v1.md#finding), [R1383](Yin_R_G1383_v1.md#finding) and [R1473](Yin_R_G1473_v1.md#finding) at the Euler, Fourier and entropy passages.
The current C0917 v22 matches the full input recorded in R1544.
The current pre-assessment text of C0147 v199 does not reproduce the digest in R1473.
I checked lines 47–119 of the current file (full SHA-256 `560FADFB4EB326DFCCCF87FC25F4312BFC6F3F95BCBB0CB4D25E9C06F3B6495A`) using the [digit](../../claims/Yin_C_G0147_v199.md#entropy), [support](../../claims/Yin_C_G0147_v199.md#supports) and [collision](../../claims/Yin_C_G0147_v199.md#collision) arguments directly.
I rely on no historical byte equivalence there and use no all-orders separation theorem from v199.

For source completeness I accept the recorded Den09 v1 §1 and Hay59 Part I §1.2 (1.2) conventions, including boundary zeros.
For v27 I used the Ahlfors §21 (B₁) and §26 disk inspections in [R1543](Yin_R_G1543_v1.md#finding) and R1547.
The meromorphic map extends past the disks, the spherical area counts multiplicity and each distinct preimage of \(0,1,\infty\) forces an original zero of \(X,D,Y\), respectively.
The estimate on \(4E_C\) needs only enlargement to \(6E_C\) inside \(8E_C\).
For the quadratic identity I used the Qian v1 (1.2) attribution in [C0925 v2](../../claims/Yin_C_G0925_v2.md#outer) checked in R1546.
The congruence and extraction agree with the recorded [Mazur–Petrenko Theorem 1.1(ii)](../../claims/Yin_C_G0345_v206.md#congruence) at prime two and exponent \(r+1\) and, for \(a>1\), [Pomerat–Straub v1 Theorem 1.1 and Proposition 1.2](../../claims/Yin_C_G0858_v4.md#root-test) with witness one.
Those last three calculations also have local proofs.
I found no unresolved source or applicability issue at this scope.
I used the existing source inspections without a new audit of external proofs.
This is a mathematical review of the specified text, with no proof-assistant verification, priority determination or completion review.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C0917 v28 statement](../../claims/Yin_C_G0917_v28.md#statement) | All hypotheses and conclusions (1)–(5), running gcd, uniform parameters, zeros, length and sufficient condition at the stated hash. |
| [Finding](#finding) | [Reflection](../../claims/Yin_C_G0917_v28.md#reflection) | Formal logarithm, radial cost, crossing correction, one measure in (6) and all of (3) through twice the endpoint. |
| [Finding](#finding) | [Translation](../../claims/Yin_C_G0917_v28.md#shift) | Removal of all earlier columns, real pair, truncation order, (7) and the two norm bounds. |
| [Finding](#finding) | [Finite entropy argument](../../claims/Yin_C_G0917_v28.md#entropy) | Arbitrary integer list, (8) at every order, common shift removal, separation through H, truncation, constants and sufficient condition. |
| [Finding](#finding) | [Increasing intervals](../../claims/Yin_C_G0917_v28.md#interval) | Every sequential quantifier, uniform length, dyadic example, surviving divisor and scope limits. |
| [Finding](#finding) | [Total measure](../literature/Den09/Yin_U001.md#mahler-measure) | Natural logarithm, probability measure and multiplicities. |
| [Finding](#finding) | [Centered Jensen](../literature/Hay59/Yin_U001.md#hay59-u001) | Radial means, boundary zeros and first coefficient after monomial removal. |
| [Finding](#finding) | [Euler expansion](../../claims/Yin_C_G0917_v22.md#euler) | Integral recursion, uniqueness and multiplication under powers. |
| [Finding](#finding) | [Radial estimate](../../claims/Yin_C_G0917_v27.md#statement) | (4) with the actual discrepancy, constant terms and occupied count through N only. |
| [Finding](#finding) | [Occupancy sum](../../claims/Yin_C_G0917_v27.md#sum) | One charge per order and uniform height absorption in (4). |
| [Finding](#finding) | [Integral range](../../claims/Yin_C_G0917_v27.md#range) | Exact threshold and dependence of the normalized bound. |
| [Finding](#finding) | [Moving radius](../../claims/Yin_C_G0917_v26.md#reflection) | (2)–(4), signs, conjugation, equality at the crossing and multiplier costs. |
| [Finding](#finding) | [Linear factors](../../claims/Yin_C_G0909_v7.md#coefficients) | Reflected positive Fourier coefficients only. |
| [Finding](#finding) | [Kernel](../../claims/Yin_C_G0917_v25.md#interpolation) | Uniform second-difference estimate for compact symbols only. |
| [Finding](#finding) | [Log maximum](../../claims/Yin_C_G0147_v199.md#height) | Identity (1) at the scaled pair only. |
| [Finding](#finding) | [Finite generators](../../claims/Yin_C_G0147_v213.md#statement) | Exact data in (1), sets in (2), constants and recursive conclusions (3)–(4). |
| [Finding](#finding) | [Analytic pair](../../claims/Yin_C_G0147_v213.md#pair) | (5)–(7) on both lists, coefficient reality, normalization and growth bounds. |
| [Finding](#finding) | [Rotation weights](../../claims/Yin_C_G0147_v213.md#weights) | Support, positivity and simultaneous concentration for the preceding indices. |
| [Finding](#finding) | [Exceptional cost](../../claims/Yin_C_G0147_v213.md#comparison) | Leading term, error, disjoint restrictions and numerical bound. |
| [Finding](#finding) | [Primitive](../../claims/Yin_C_G0925_v2.md#outer) | Quadratic part of (9) and subproduct bound only. |
| [Finding](#finding) | [Harmonic columns](../../claims/Yin_C_G0147_v130.md#coordinates) | Positive frequencies and square-integrable radial limit for the binomial logarithm. |
| [Finding](#finding) | [Digit bounds](../../claims/Yin_C_G0147_v199.md#entropy) | Both entropy bounds in (4) and strict choice in (5) for real data. |
| [Finding](#finding) | [Shifts](../../claims/Yin_C_G0147_v199.md#supports) | (6)–(7), threshold order, intermediate energy and support independent of locations. |
| [Finding](#finding) | [Collision](../../claims/Yin_C_G0147_v199.md#collision) | Through the restored all-coordinate estimate only, before v199 invokes its separation. |
| [Finding](#finding) | [Dyadic inputs](../../claims/Yin_C_G0917_v25.md#dyadic) | Rotated and unrotated pairs, total measures, actual corrections and scope of the upper-bound example. |
| [Finding](#finding) | [Integral power](../../claims/Yin_C_G0917_v22.md#power) | Root of the adjacent full-power ratio and the rotated maximal-modulus test. |
| [Finding](#finding) | [Full powers](../../claims/Yin_C_G0911_v1.md#digits) | (3) at the dyadic powers with multiplicity and reversal. |
| [Finding](#finding) | [Matrix congruence](../../claims/Yin_C_G0345_v206.md#congruence) | Integral companion matrix at adjacent powers of two. |
| [Finding](#finding) | [Root extraction](../../claims/Yin_C_G0858_v4.md#root-test) | Dyadic witness one and odd-prime recursion. |
