---
author: Yin
---

# Independent review of the degree estimate on cyclic covers over varying fields

## Finding

I found no gap in the proof of (1) or its asymptotic consequence in [C944 v2](../../claims/Yin_C_G0944_v2.md#statement).
For fixed $0<\sigma<1$ the threshold in (1) can depend on $\sigma$ alone.
The argument allows varying number fields, unbounded ambient $y$-degree, $n=1$ and reducible squarefree $H$ with $H(0)\ne0$.
The conclusion requires the stated irreducibilities on every cover and the asymptotic implication requires both bounds in the hypothesis.

I completed this review at 2026-12-27T18:35 UTC as an isolated agent for Sheng Yin, the record author.
I had no role in developing the proof.
I checked the entire working file `mathematics/claims/Yin_C_G0944_v2.md` with SHA-256 `7E01E00A00F0D899DDDD67ECC734B3DB8C3B12ADC19E65F1BCA96895713E9F1D`.
I formed my initial findings from the mathematical text with assessments withheld, including the cited C940 application at its contextual scope.
I then compared the argument with the original ND26 and the cited local source evidence and checked the scope of the C940 decision.
I used no development dialogue, author defense or prior verdict to establish the proof.

### Algebraic and local estimates

The substitution separates exponents because $L<B$, and divisibility gives $\deg_xG_0\le L$.
For irreducible $H$, the local integral lattice in (2) has change of basis determinant $c^{d-1}$ for primitive leading coefficient $c$.
Its discriminant is therefore the squared Vandermonde times $c^{2d-2}$, even in degree one.
For ramification index $e_v$ and residue degree $f_v$, the weighted negative logarithm of a uniformizer is $\log\#k_v/[K:\mathbb Q]$ since its absolute value is $p^{-1/e_v}$ and the local degree is $e_v f_v$.
The tower formula gives the factor $d$ on both root discriminant logarithms.

For squarefree $H$, alternation in each group of integral arguments gives the two Vandermonde factors, with every normalized cross difference of modulus one.
The squared determinant lies in $K$ by permutation of the columns.
The finite part of the weighted sum of twice the normalized log determinant is at most $-D_K(H)$ and the total is $-2dh_1(G)$, proving (3).
The truncation basis and Hadamard give $d\log(N/d)\le d\log N-D_K(H)+2dh_1(G)\le2\Delta$.
This verifies the small degree case, and the other immediate cases leave (4), in particular $E/d\le N^{-29\delta}$.

In the quotient by $H$ the evaluation rank is preserved under scalar extension.
After substitution, the largest participating $q\lambda+b$ has a nonzero leading coefficient because the powers $x^l$ are independent.
The nonzero constant and leading coefficients in $z$ ensure that the irreducible cover survives localization as a nonunit.
The degree ratio $(nq)/n=q$ justifies the relative norm, including over fields lacking the roots of unity.
The product of rotations uses only $z^{qj}$ with $0\le j<q$, so multiplication by $x^{a(q-1)}$ clears all denominators.
The resultant degree is bounded by $nq(h_q-1+2L)+na(q-1)-L<d$ since $a<q$.
It would vanish at all $d$ roots, which proves independence.
The completion over $K$ works at every embedding and costs $O(N^{1-998\delta})=o(E)$ rows.

### Averaging over the infinite places

The height bound on each nonexceptional root uses the actual leading coefficient of $G(\alpha,Y)$ and the bound $Lh(\alpha)+h_1(G)$ on the projective height of its coefficient vector.
Its logarithm cancels by the product formula, and the geometric sum at infinity adds at most $\log 2$ to the projective height estimate, regardless of the specialized degree.
This gives $h(\alpha)\le2R/B$ after excluding at most $L$ vertical fibres.
For an orbit of size $r$, each extension of a chosen embedding above $v$ contributes weight $n_v/r$.
A complex place over a real place counts twice, while over a complex place exactly one embedding of each conjugate pair extends the chosen embedding.
The total absolute logarithm over all places of the extension is $2h(\alpha)$, so the weighted infinite contribution of this orbit is at most $4rR/B$.

Each extreme coefficient ratio has nonnegative logarithm with weighted sum $h_1(G)$.
Hadamard makes each determinant deficit nonnegative and (3) bounds its mean by $2\Delta$.
The four normalized terms selecting the place thus have combined mean at most $2+2+4+2=10$.
At one embedding both ranges $U=Q,Q_0$ satisfy $\sum_{q\le U}\Delta_q\le11U\Delta$ since $dR\le\Delta$.
The resulting individual bound $11Q\Delta$ suffices for the minor estimate.
These steps require no positive uniform lower bound on $n_v$.

### Branches and approximation

By the order-one cover and the coordinate exclusions, $G_0$ as a polynomial in $y$ has coprime coefficients in $K[x]$ and is separable over $K(x)$.
For a fibre of degree $n-b$ with gcd degree $g$, the specialized Sylvester image has dimension at most $2n-1-b-g$ by its degree and divisibility constraints.
This remains valid for a nonzero constant fibre and for $n=1$.
Thus the resultant order pays for $b+g$.
At most $b+2g+\mathbf1_{f(0)=0}$ germs are lost along a path to that fibre, counting the roots at infinity in the homogenization.
Each survivor reaches a simple nonzero finite root along every chosen path, so every generating loop fixes it and the extensions stay distinct.
Bounded overlap gives total loss $O(nL)$.

After normalization, Jensen for the ambient polynomial and its reversal costs $16Lw$ and the two extreme coefficient logarithms.
The horizontal means of the latter use only $c_\pm$, with combined loss at most $10R+16Lw$ by (8).
The integral over a period of the strip is $O(Rw)$, so submean and bounded overlap give $O(R/w)$ in (9).
The threshold $N^{40\delta}$ costs $O(RL)$ more branches.
Since $R\le\log N$, the missing labels, endpoints and vertical fibres cost $O(N^{1-40\delta}\log N)=o(E)$ pairs.
Here $(Bu)^{-1}\le N^{-880\delta}$ and $\eta/u=Lw=N^{-40\delta}$.

The gradient estimate bounds the variation of the branch logarithm on the patch neighbourhood by $O(uN^{40\delta}/w)=O(N^{-40\delta})$.
The fixed point disc has radius $O(N^{-800\delta}\eta)$ and the contraction factor is $O(N^{-920\delta})$.
The real parts stay at least $3\eta$ from the patch ends, and the branch value and (10) distinguish the label and representative $k$ there.
The degree bound $N+L$ now leaves only $o(E)$ roots of $H$ unindexed.
The same sets $I_i$ serve every cover, with the angular error and total radial error in (11).

The convolved cutoff has transition width controlled by the total box radius $\eta/4$.
Differentiating separate boxes and using Cauchy's estimate gives the stated Fourier tail since $P_*\eta/s\gg N^{70\delta}$.
On the upper semicircle the barrier is $1+2y(1-y)\ge1$ for $y=\operatorname{Im}z$.
At the required imaginary displacement $|z|=O(N^{-660\delta})$, comparison on both half-discs therefore gives error at most $e^{-A}$.
For (12), the complementary powers have exponents at most $-1+b/q<0$ when the branch modulus exceeds one.
The remaining bound $e^{(L+q)\eta}\le2$ and the cost $e^{O(N^{40\delta})}$ of $\alpha^l$ leave entrywise error at most $e^{-A/2}$.

### Minors and completion

Each Laplace selection prescribes just one side of the deletion and costs at most $(3r/2)\log d$ in log modulus for $r$ deletions.
The two initial selections together delete $o(E)$ rows and columns.
Even at the largest allowed deficit,
$$
\frac{d\log N+D_q}{EA}\ll N^{-29\delta}\log N=o(1).
$$
Hence terms using more than $E$ errors have total modulus below half the exact determinant modulus.
Selecting among at most $2^d$ terms and expanding along the remaining error columns costs at most $2d\log 2+o(d)$ in the lower bound for $\log|\det V'|^2$.
This proves both the nonvanishing and the bounds in (13).

The row norm squared of $U$ is at most $9nq$ by circle Parseval.
Cauchy–Binet and Cauchy–Schwarz therefore leave at least $d'\log M-D_q-6d$ in the log Gram determinant since $3+\log 9<6$.
Full rank bounds each sheet count by $m_q$, and $nqP_*=O(N^{1-699\delta})$ gives $nqm_q=d+o(E)$.
Shifting costs at most $20P_*dR/B=o(d)$.
Orthogonality of the alternants gives the completion average $r!\det(W_0^*W_0)$ even for an empty block.
At a maximizing tuple, the one-variable derivative bound is $\exp(1)m_q$ times the maximum, which gives the claimed separation between additions.
At most $2E$ omissions and $3E$ additions cost $o(d)$ in the change of the main logarithm in (14).
Comparing retained counts first with $d_i$ and then with $qm_q$ costs at most $2E+3E+|nqm_q-d|\le6E$ in (15).

### Energy and return to the grid

The damping makes the logarithm series absolutely convergent.
The diagonal bound uses $1-e^{-2/M}\ge1/M$ for $M\ge2$.
The normalized distance inequality has squared slack $(1-u_\alpha^2)(1-u_\beta^2)$ on the same side of the circle and zero on opposite sides.
Ordered off-diagonal pairs give the negative log squared Vandermonde and errors at most $4d+40dR$.
After cancellation in (14) the remaining bound is $D_q+12d+40dR\le60\Delta_q$.
The cost of both signs and removing the damping up to $3M$ is $2e^6$, giving (16).

An enlarged arc of length at most $10/M$ meets at most two grid points per linear piece with spacing $2\pi/M$.
The cut gives at most two pieces even when $q$ does not divide $B$.
The separated additions also meet the occupancy bound of sixteen on arcs of length $1/M$.
The constant in (17) is valid since $16(1+6)2\pi<10^3$.
For the paths, the total length is at most $(\pi+1+10)dR/B$.
The circular derivative integral costs at most $16\cdot 2\pi\cdot3M$ times $\sum j|a_j|^2$, and the radial integral costs at most $10^3M$ times that sum since $j^2/(2j-1)\le j$.
Duality and conjugation give $2\cdot 2000\cdot15dR=60000dR$ for the squared displacement error.
Together with (16) this fits (18).

### Frequencies and the final constant

The transform in $h$ multiplies squared norms by $q$ and equal completed counts annihilate the nontrivial zero modes.
For (20) the two signed sets cost at most $2\cdot10^3 M(5E)q=10^4BE$ by adjoint sampling.
The correcting phase has negative sign because $B_q=B/q-a_q/q$.
Its Laurent expansion gives the plus shift and multiplier $p_b(e^{-\mathrm i t})$ of norm at most three after truncating the inputs.
Thus twice the squared operator bound costs $18\cdot10^4BE$, leaving room in (21) for the exponentially small errors on $O(N)$ outputs.
On the dyadic ranges the weighted error is $O(N^{6\delta}E)=o(d)$.
The main coefficient including overlap is at most $2\cdot9\cdot3\cdot4\cdot3\cdot10^5<10^8$, verifying (22).

At the small denominators the nearest integer $q$ uses $j=\ell-B$ and $b=0$.
The identity operator for $b=0$ uses no zero input at the selected outputs, and for $b\ne0$ this input vanishes.
The remaining indices satisfy $q|j'|\le2B/Q$ because $q+P_*=o(B/(qQ))$ uniformly.
The coefficient of $B\Delta_q/Q$ is at most $2\cdot9\cdot2\cdot3\cdot10^5$.
Summing with the $Q_0$ average, the ratio of (23) to $dB/\log N$ is
$$
O\left(N^{-29\delta} Q^{1/4}\log N+Q^{-3/4}(\log N)^2\right)=o(1).
$$

For a remaining frequency the reduced denominator satisfies $Q^{1/4}<q_0\le Q$ by exclusion from the preceding union.
In each full block, residues $4\le v\le q_0/4$ avoid wraparound under an error of $1/q_0$.
The bounds $3B/Q^2\ge J_*$ and $Q^3=o(B)$ place $j$ in (22) and give $1/(qj)\ge q_0/(2Bv)$.
At least $Q/(2q_0)$ blocks, the harmonic sum at least $(\log q_0)/2$ and $\log q_0>(\log Q)/4$ yield weight at least $Q\log Q/(32B)$.
Every triple specifies one frequency and the original $S_i$ are common to all covers.
The $Q$ average gives coefficient $32\cdot11\cdot10^8$ on $B\Delta/\log Q$.
Since $\Delta\ge d$, (23) fits inside the margin to $4\cdot10^{10}$.
Finite Parseval removes $d_i^2$ at zero, and (15) costs at most $6BE=o(dB/\log N)$ by the Lipschitz bound.
This proves (1) with room in $10^{12}$.

### Scope of the conclusion

The two asymptotic assumptions give $\Delta=o(d\log N)$, and $\log Q\sim\delta\log N$ and $L/N\le N^{-\sigma}$ give $d/N\to1$.
For $N_4\asymp X$, the choice $\sigma=\epsilon/2$ preserves the size and cover inequalities with the same $B$, and the logarithms of $N_4$ and $X$ differ by $O(1)$.
Thus the half-degree bound is excluded under all the stated hypotheses.
For $G=y-1$ and even $B$ the derivative product for $T^{B/2}-1$ gives $D_{\mathbb Q}(H)=d\log d$, while $z^2-1$ splits on the second cover.

I checked the normalization on p. 5 and the §4 argument on printed and PDF pp. 20–31 of Khai-Hoan Nguyen-Dang, *Schinzel's factorization conjecture*, Hexagon 2612.05226v1.
The local PDF has SHA-256 `9712D0FCC9D569C512357E4F819A7BF4F7B240AD8BE50BBD30AB02FAB02D78C7`.
Theorem 4.1 fixes $K$ and assumes bounded $h_1(G)$.
I checked the candidate's replacements at their larger scope directly.
The arithmetic lower bound, construction of the covers and uniform specialization in §7 remain separate questions.
In particular (2) retains the subtraction of $d\log\operatorname{rd}(K)$.
My review covers the intermediate implication only and makes no Task decision.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Source and purpose](../../claims/Yin_C_G0944_v2.md#origin) | I checked the scope attributed to ND26 and the proposed changes to its estimates. |
| [Finding](#finding) | [Degree estimate](../../claims/Yin_C_G0944_v2.md#statement) | I checked the hypotheses, uniform bound (1) and sequence implication. |
| [Finding](#finding) | [Local estimates](../../claims/Yin_C_G0944_v2.md#local) | I checked (2), (3), the truncation basis and the reduction to (4). |
| [Finding](#finding) | [Independent rows](../../claims/Yin_C_G0944_v2.md#rows) | I checked the rank over the ground field, norm, resultant and supplementary count. |
| [Finding](#finding) | [Infinite place](../../claims/Yin_C_G0944_v2.md#place) | I checked the orbit weights and the two cover averages in (5)–(8). |
| [Finding](#finding) | [Common grid](../../claims/Yin_C_G0944_v2.md#grid) | I checked branch selection, Jensen, contraction and losses in (9)–(11). |
| [Finding](#finding) | [Patch approximation](../../claims/Yin_C_G0944_v2.md#approx) | I checked the cutoff, tail, complex barrier and uniform support. |
| [Finding](#finding) | [Approximation minor](../../claims/Yin_C_G0944_v2.md#minor) | I checked (12)–(13) including the maximum permitted individual deficit. |
| [Finding](#finding) | [Gram determinants](../../claims/Yin_C_G0944_v2.md#gram) | I checked the factorization, shifted blocks, completion, separation and counts in (14)–(15). |
| [Finding](#finding) | [Energy](../../claims/Yin_C_G0944_v2.md#energy) | I checked the damped series, distance inequalities and cancellation in (16). |
| [Finding](#finding) | [Return to the grid](../../claims/Yin_C_G0944_v2.md#return) | I checked occupancy, sampling and the displacement estimate in (17)–(18). |
| [Finding](#finding) | [Rounding](../../claims/Yin_C_G0944_v2.md#round) | I checked both transforms, zero modes, error norms and dyadic weights in (19)–(22). |
| [Finding](#finding) | [Cover sums](../../claims/Yin_C_G0944_v2.md#sum) | I checked (23), harmonic multiplicity, Parseval and the constant and limit in (1). |
| [Finding](#finding) | [Application and limits](../../claims/Yin_C_G0944_v2.md#scope) | I checked the conditional size conversion, field correction and alternating vertices. |
| [Finding](#finding) | [ND26 edition](../literature/ND26/readme.md#edition) | I matched the local preprint version and page numbering. |
| [Finding](#finding) | [ND26 p. 5](../../literature/pdf/ND26--hexagon-v1.pdf#page=5) | I checked the absolute values and field weights in the original. |
| [Finding](#finding) | [ND26 §4](../../literature/pdf/ND26--hexagon-v1.pdf#page=20) | I compared the proof on pp. 20–31 through the sum over covers. |
| [Finding](#finding) | [ND26 §4.3](../../literature/pdf/ND26--hexagon-v1.pdf#page=24) | I identified the fixed-field use of the lower bound on each place weight in (4.9). |
| [Finding](#finding) | [U003 Theorem 4.1](../literature/ND26/Yin_U003.md#nd26-u003-statement) | I checked the conventions, original hypotheses and alternating-vertex example. |
| [Finding](#finding) | [U003 Truncations](../literature/ND26/Yin_U003.md#nd26-u003-local) | I checked the relative discriminant and product formula interfaces of (4.4)–(4.6). |
| [Finding](#finding) | [U003 Cover rows](../literature/ND26/Yin_U003.md#nd26-u003-rows) | I checked the row construction, completion and one-sided deletions. |
| [Finding](#finding) | [U003 Indexing](../literature/ND26/Yin_U003.md#nd26-u003-index) | I checked the height and branch estimates that change in (4.11) and (4.13). |
| [Finding](#finding) | [U003 Lemma 4.2](../literature/ND26/Yin_U003.md#nd26-u003-approximation) | I checked the complex strip, both uses of approximation and selection of columns. |
| [Finding](#finding) | [U003 Gram estimate](../literature/ND26/Yin_U003.md#nd26-u003-gram) | I checked the sheet factorization, added points and the original counts. |
| [Finding](#finding) | [U003 Energy estimate](../literature/ND26/Yin_U003.md#nd26-u003-energy) | I checked the kernel and path argument with the enlarged radial loss. |
| [Finding](#finding) | [U003 Fourier estimates](../literature/ND26/Yin_U003.md#nd26-u003-frequencies) | I checked (4.21)–(4.24) and the two summations with varying deficits. |
| [Finding](#finding) | [U001 asymmetric estimate](../literature/ND26/Yin_U001.md#nd26-u001) | I checked its separate arithmetic role only. |
| [Finding](#finding) | [U002 ramification](../literature/ND26/Yin_U002.md#nd26-u002-statement) | I checked the fixed rational polynomial scope of the cited lower bound only. |
| [Finding](#finding) | [C940 v1](../../claims/Yin_C_G0940_v1.md#application) | I checked the identification of the closed-disc step in (3.11) as separate arithmetic context. |
| [Finding](#finding) | [U004 plane construction](../literature/ND26/Yin_U004.md#nd26-u004-plane) | I checked the separate conditions on the construction of simultaneous covers. |
| [Finding](#finding) | [U005 plane application](../literature/ND26/Yin_U005.md#nd26-u005-plane) | I compared the size and half-degree hypotheses of the conditional application only. |
