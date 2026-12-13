---
author: Yin
---

# Radial control by the number of occupied Euler indices

<a id="finding"></a>
## Independent whole-proof finding

At 2026-12-12T22:16 UTC I found both forms of (1) in [G0917 v24](../../claims/Yin_C_G0917_v24.md#statement) valid with absolute constants and recommend acceptance at the stated scope.
I found no mathematical gap or unresolved source premise.
This finding makes no adoption or Task decision.

Yin is the record author.
I am a separate Codex reviewer with no role in developing or repairing the argument.
I received the fixed candidate and checking scope without proposer discussion, defense or earlier verdict on it.
I checked the entire proof and the required mathematical inputs and formed my findings before consulting prior project reviews of those inputs.
All line references to v24 identify the 14,112-byte working file with SHA-256 `7B0ACA397C8FDEB26368A450AA372221AB422F17600FA7B2EB7C8591DFE26C42`.

### The two statements and the center (lines 10–48 and 71–99)

Both constant terms are one, also in the complex variant.
Thus \(R\) is nonconstant since \(X\ne Y\).
For integral inputs \(Y\) is a unit in \(\mathbb Z[[z]]\), and removing each successive binomial factor preserves integrality even for negative powers.
The coefficient of degree \(n\) after removing all earlier factors is \(-d_n\), proving uniqueness at every finite order.
The complex argument needs only the given integral exponents through \(N\).

I checked the [probability integral](../literature/Den09/Yin_U001.md#mahler-measure) against Den09 v1, §1, p. 1, and [centered Jensen](../literature/Hay59/Yin_U001.md#hay59-u001) against Hay59, Part I, §1.2, pp. 1–4, (1.2).
For \(P=z^a(c+\cdots)\), \(c\ne0\), the mean is \(\log|c|-as\) plus the sum of \((v-s)_+\) over nonzero roots of depth \(v>0\), with multiplicity.
Circle roots give integrable logarithms and zero weight.
This gives \(0\le m_s(X),m_s(Y)\), total zero cost \(M\), and exactly \(Z_D\) for the nonzero roots of \(D\) at depth parameter zero, including \(Z_D=0\) for a monomial.
The logarithmic maximum is integrable by comparison with either entry and a constant upper bound.
It is subharmonic, so \(h_s\) decreases weakly with \(s\) and is nonnegative.

For integral inputs the initial coefficient \(c\) of \(D\) has \(|c|\ge1\), so \(Z_D\le m(D)\).
This also holds for the complex inputs when \(t_N>0\), since then \(c=-d_{n_1}\).
For the warning at line 48 take \(N=1,\ X=1+bz^2,\ Y=1\) with rationals \(1>b\downarrow e^{-1}\).
Here \(t_N=M=Z_D=0\) and \(1+m(D)=1+\log b\to0\).
Yet \(h_1\ge\tfrac13\log(1+e^{-3}/2)>0\) by restricting to the arcs where \(\Re(z^2)\ge1/2\).

In the chart \(Y\ne0\), applying \(\Delta/(2\pi)\) to \(\log|Y|+\tfrac12\log(1+|R|^2)\) gives the stated area density.
The reciprocal chart gives the same density at poles.
Factoring common powers adds precisely the minimum orders, with total weighted cost at most \(M\).
Integrating the remaining smooth Laplacian on concentric disks gives (3) with central value \(\tfrac12\log2\), no central atom and norm ratio between one and \(\sqrt2\).
The exponential identifies one period with the punctured disk and its Jacobian accounts for the change in the spherical derivative.

Under \(z\mapsto z^l\) the means at \(s/l\) recover those at \(s\), the initial coefficient of \(D\) is unchanged and the occupied indices through \(lN\) are exactly the dilates, preserving \(t,W\).
The final auxiliary index becomes \(lN+1\), for which agreement through \(lN\) suffices.
Uniform convergence to the constant pair on the indicated inner disk allows both central requirements even for \(N=1\).
On \(v\ge1/2\) the weight is at most \(2(v-1/4)\), giving cost at most two independently of \(l\).

### The three values and the integrated counts (lines 50–69 and 101–135)

I checked Ahlfors, *Zur Theorie der Überlagerungsflächen*, Acta Math. 65 (1935), [no. 21, (B₁), p. 181](https://archive.ymsc.tsinghua.edu.cn/pacm_download/117/5546-11511_2006_Article_BF02420945.pdf#page=25) and [no. 26, disk formulas and (b₁), pp. 188–189](https://archive.ymsc.tsinghua.edu.cn/pacm_download/117/5546-11511_2006_Article_BF02420945.pdf#page=33).
His sphere of diameter one gives exactly the normalized \(S\) here and half the candidate's spherical length \(L\).
The nonconstant meromorphic map extends past the closed disks, has isolated finite fibers there, is open and orientation preserving with branching, and has finite spherical boundary length.
For \(0,1,\infty\), area and length count multiplicity while the point count uses distinct interior preimages.

With \(d\) the radius of \(E\), \(n=n_f^*(2E)\) and \(d\le r<2d\), the source gives \(S(r)\le n+kL(r)\) for an absolute \(k\) in the candidate's metric.
Cauchy–Schwarz gives \(L(r)^2\le8\pi^2 r S'(r)\), also across poles.
If \(S(d)>n\), integration gives
\[
 \frac1{S(d)-n}-\frac1{S(2d)-n}
 \ge \frac{\log 2}{8\pi^2 k^2}.
\]
Thus (2) holds with \(8\pi^2 k^2/\log 2\) even though v20 states (7) for enlargement strictly less than two.
The limiting radius requires no count on its boundary.
The case \(S(d)\le n\) is immediate and a constant map needs no count.

For \(a=\rho\eta\le0.04\) the upper integral in (4) is at most \(4a^2v/(1-a^2)\) by the stated range of \(u\) and angular width \(2au\).
For \(s\le v\le1/2\) the allowed disk of centers of radius \(\eta v/2\) gives at least \(\pi\eta^2 v/(4(1+\eta/2))\).
Even \(4E_c\) stays at positive depth and has radius below \(\pi\).
Tonelli and the lower bound now give (5).
After cancellation a preimage of \(0,\infty,1\) still forces a zero of \(X,Y,D\), respectively.
The upper bound applied to the union of selected centers therefore charges \(O(M+Z_D)\) just once, with the origin excluded.
Moving circle boundaries are null sets of centers for each fixed point.
The initial depth range costs at most \(2\pi\log(8B)\) and each occupied band at most \(4\pi\log B\), including overlaps and truncation at depth one.

### Variable gaps and the model area (lines 137–211)

On each of at most \(T\) remaining intervals the indices with \(un_k<B^{-1}\) form a fixed prefix.
The next \(J\) satisfies \(uJ>B\), also for \(j=t\) since \(u>4B/N\).
An interval can be empty, and the removed bands can cover everything.
Writing \(R_j=A_j/C_j\) with the positive and negative powers separated gives \(P_j=XC_j,\ Q_j=YA_j\).
Both have constant one and all added zeros lie on the unit circle.
Formal agreement through \(J-1\) and the binomial bound two prove (6), even if \(P_t=Q_t\).

Scale the boundary circle to radius one.
For an interior root \(\alpha\) the reflected factor \(1-\bar\alpha z\) dominates \(z-\alpha\) in modulus since the difference of squared moduli is \((1-|\alpha|^2)(1-|z|^2)\).
Exterior factors have harmonic logarithms and circle factors have the \(L^2\) logarithmic limit by square summability of \(1/k\).
Positivity of the Poisson kernel therefore gives the common zero-free denominator, including shared boundary zeros, without any real coefficient requirement.
Dividing \(p-q\) by the \(J\)-th power of the unit disk coordinate gives (7) by the maximum principle on increasing radii.
The mean loss is \(h_s(P_j,Q_j)-m_u(Q_j)\le h+W\log2\).

The centers with a \(Q_j\) zero in \(4E_c\) cost \(O(M)\) in total by (4) for the same \(Y\) in every gap.
For the other exception the angular fraction is at most \(16(h+W\log2)/(Ju)\) by Markov's inequality at threshold \(Ju/16\).
Integration against \(2\pi\,du/u\) over \(u>B/J\) gives at most \(32\pi(h+W\log2)/B\) per interval.
This is where using the local \(J\) removes the gap length.
Elsewhere \(4E_c\) lies in \(v>s\), and the nonnegative harmonic loss on it is bounded on \(2E_c\) by three times its central value.
After division by \(q\) the remaining decay exponent in units of \(Ju\) is at least \(1-2\eta-1/(4B)-3/16>1/2\).
Thus \(E=(p-q)/q\) satisfies the claimed decay and \(|E|<1/2\) since \(Ju>B\ge256\).
For \(a=|1+E|\) and \(b=|R_j|\) we have
\[
 \frac{a(1+b^2)}{1+a^2b^2}\le2,\qquad
 \frac{b}{1+a^2b^2}\le1.
\]
Together with \(|E'|\le2e^{-Ju/2}/(\eta u)\) in the cylinder coordinate these give (8) with upper bound \(8S_{R_j}(E_c)+8e^{-Ju}\).
Integrating the exponential alone costs at most \(2\pi e^{-B}/B\) per interval.

The constant model contributes zero area.
For \(j\ge1\), \(v<(1+\eta)u<2/(Bn_j)=\delta_j\) on the relevant disks.
Subtracting the Jensen weights gives \(\min(v,\delta_j)\), proving the direction of (9).
Common boundary factors of \(A_j,C_j\) have continuous radial means by Jensen and zero boundary weight, and the remaining log norm is continuous there.
For \(k\ge1\) at frequencies \(\pm kn\) the logarithmic difference has coefficient \(-(1-e^{-kn\delta})/(2k)\).
The two frequencies together give the factor \(1/2\) in Parseval.
For \(x=n\delta\le1\) the ranges \(k\le1/x\) and \(k>1/x\) cost \(O(x)\) each, and for \(x>1\) the whole sum is bounded.
The two partial derivatives in line 208 are nonnegative and sum to one.
Since \(\|f\|_1\le\|f\|_2\) for probability measure, the mean change is bounded by an absolute multiple of \(\sum_{k\le j}|d_{n_k}|\sqrt{n_k\delta_j}\le W_j\sqrt{2/B}\).
This works for both signs and unreduced products.
Applying (4) to the restricted disks bounds the integrated model area by the same order.

### The scaled coefficient and both absorptions (lines 213–242)

Summing over the disjoint portions of the center set gives (10), with the \(O(T)\) exponential cost included in \(O(T\log(2B))\).
The constants so far work for every \(C_0\ge4\).
We have \(T/B,TW/B\le C_0^{-4}\) and \(TW/\sqrt B\le 1/(4C_0^2T)\).
Fixing \(C_0\) large enough therefore absorbs the first linear loss in \(h\).

For each actual occupied index take \(r=n_j,\ F=Q_{j-1}(e^{-s}z),\ G=P_{j-1}(e^{-s}z)\).
The first nonzero coefficient of \(G-F\) is \(-e^{-sr}d_r\) because the residual quotient has that discrepancy and \(F(0)=1\).
Here \(r\le N\) gives \(e^{-sr}\ge e^{-1}\), with equality allowed.
The scaled binomials have zero measure, so \(\mu=m(F)+m(G)=m_s(X)+m_s(Y)\in[0,M]\).

I checked the first bound of [v5, (1)](../../claims/Yin_C_G0917_v5.md#coefficient) directly.
The reflected factors \(B_F,B_G\) are analytic past the closed disk with value one at zero and constant boundary moduli \(e^{m(F)},e^{m(G)}\).
In v5, (2), dividing the degree \(r\) coefficient by \(r\) gives the discrepancy on the left.
The first two terms together cost at most \(e^\mu\) by the weights \(1-2j/r\), Cauchy–Schwarz and Parseval.
For \(U=B_FB_G\) the weights \(1-j/r\) for \(0\le j<r\) come from convolution with \(\left|\sum_{i=0}^{r-1}z^i\right|^2/r\) of mean one.
Thus \(\|K_r\|_\infty\le e^\mu\).
For \(k>0\) the coefficient of degree \(k\) in the analytic log difference is twice the corresponding Fourier coefficient of \(L=\log|G|-\log|F|\), including circle roots by the same \(L^2\) limit.
We have \(\|L\|_1=2H-\mu\) for \(H=h_0(F,G)\).
The remaining term \(2\int z^{-r}K_r(z)L(z)\,d\nu(z)\) costs at most \(2e^\mu(2H-\mu)\), giving exactly \(e^\mu(1+4H-2\mu)\) overall.
Zero bases contribute only factors one, so this argument includes unequal degrees, either polynomial constant, shared roots and \(r=1\).

By (6) we have \(H\le h+W_{j-1}\log2\).
Dropping \(-2\mu\) now gives line 231 and the recursion in line 233 since \(\log2<1\).
Consequently
\[
 \log(2+W)\le \log(2+h)+t(1+M+\log5).
\]
Expanding \(\log(2B)\) and using \(\log T\le T\) gives line 237.
After the first absorption the coefficient of \(T\log(2+h)\) is absolute.
Using \(\log(2+h)\le\log2+\sqrt h\) and \(CT\sqrt h\le h/2+C^2T^2/2\) proves (1) with \(Z_D\), hence the integer assertion as well.
For \(t=0\) the recursion is empty, \(W=0\) and only the constant model is needed.
All bounds transfer back to the original \(N\).

### Scope and source completeness (lines 10–15 and 244–246)

I accept the identified external statements at the checked statement, normalization and applicability depth.
I found no missing substantive attribution at this scope and did not audit the original covering theorem's proof or perform proof-assistant verification.
After the direct checks I compared the corresponding arguments and bindings in [R1514](Yin_R_G1514_v1.md#finding), [R1522](Yin_R_G1522_v1.md#finding), [R1162](Yin_R_G1162_v1.md#finding), [R1473](Yin_R_G1473_v1.md#finding) and [R1383](Yin_R_G1383_v1.md#finding).
The finding rests on the actual interfaces below, without transferring any verdict to v24.

The term \(\log(1/(Js))\) in [v20, (12)](../../claims/Yin_C_G0917_v20.md#radial) and the [v22 determinant criterion](../../claims/Yin_C_G0917_v22.md#criterion) provide context only.
The three cross-product pairs in [v20, (5)](../../claims/Yin_C_G0917_v20.md#determinant) have differences equal up to sign, with [zero entries handled separately](../../claims/Yin_C_G0917_v20.md#orders).
The present estimate charges the actual difference for one pair and its own \(M,t_N\).
It neither replaces the row costs in that comparison nor supplies the upper bound in v22, (7).
No such result or positive gap enters the proof.
This gives no completion finding on the [common Lehmer contract](../../tasks/Yin_T_G0002_v1.md#contract) adopted by [G0001](../../tasks/Yin_T_G0001_v1.md#task-coordination).

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0917_v24.md#statement) | Both variants of (1), normalization, formal integrality through the endpoint, uniformity and the rational qualification. |
| [Finding](#finding) | [Area and center](../../claims/Yin_C_G0917_v24.md#area) | (2)–(3), Ahlfors input, exact doubling, common atoms, zero weights, substitution and central estimate. |
| [Finding](#finding) | [Selected disks](../../claims/Yin_C_G0917_v24.md#disks) | (4)–(5), cylinder geometry, cancellation, integrated counts and union of depth ranges. |
| [Finding](#finding) | [Gaps](../../claims/Yin_C_G0917_v24.md#gaps) | (6)–(8), all prefixes, terminal order, harmonic majorant, exceptional sets, derivative and integrated error. |
| [Finding](#finding) | [Models](../../claims/Yin_C_G0917_v24.md#models) | (9), boundary passage, signed binomial factors, Fourier constants and residual area. |
| [Finding](#finding) | [Conclusion](../../claims/Yin_C_G0917_v24.md#conclusion) | (10), both absorptions, all scaled discrepancies and degenerate cases, uniform return and limits of the comparison. |
| [Finding](#finding) | [Mahler convention](../literature/Den09/Yin_U001.md#mahler-measure) | Natural logarithm and Haar probability for one variable. |
| [Finding](#finding) | [Jensen](../literature/Hay59/Yin_U001.md#hay59-u001) | Centered formula after monomial removal, including boundary roots. |
| [Finding](#finding) | [Radial means](../../claims/Yin_C_G0917_v20.md#determinant) | Definitions and Jensen signs in (4), with (5) checked only for the comparison of scopes. |
| [Finding](#finding) | [Three values](../../claims/Yin_C_G0917_v20.md#ahlfors) | (6)–(7), metric, disk hypotheses, simple count and boundary length integration. |
| [Finding](#finding) | [Jensen weights](../../claims/Yin_C_G0917_v20.md#center) | (13), common zeros, power change and deep contribution for the single pair. |
| [Finding](#finding) | [Disk geometry](../../claims/Yin_C_G0917_v20.md#averaging) | Center inclusion argument with the different weight of v24, (4). |
| [Finding](#finding) | [Deep disks](../../claims/Yin_C_G0917_v20.md#deep) | Method of (17) with full vanishing order and the local choice of denominator. |
| [Finding](#finding) | [Common denominator](../../claims/Yin_C_G0147_v199.md#separation) | Poisson majorization only, checked on scaled complex pairs with boundary zeros. |
| [Finding](#finding) | [Binomial logarithm](../../claims/Yin_C_G0147_v130.md#coordinates) | Fourier coefficients and radial limit in the probability square norm only. |
| [Finding](#finding) | [Euler expansion](../../claims/Yin_C_G0917_v22.md#euler) | Successive factor removal and uniqueness through finite order. |
| [Finding](#finding) | [First coefficient](../../claims/Yin_C_G0917_v5.md#coefficient) | Proof of the first inequality of (1) on the scaled pairs, including circle roots. |
| [Finding](#finding) | [Different degrees](../../claims/Yin_C_G0917_v22.md#comparison) | Zero bases and preservation of the first coefficient calculation only. |
