---
author: Yin
---

# Independent review of the height bound from an incomplete grid of torsion zeros

## Finding

I found no mathematical gap in (3), (4) or the uniform gap for the whole rational difference in [C904 v323](../../claims/Yin_C_G0904_v323.md#statement).
The constants in the two estimates are absolute for all integers $k\ge2$ under the respective hypotheses.
The example requires the bounds stated after (4), including the bound on $k/\rho$.
This review makes no Task assessment and establishes no representation of arbitrary shrinking records.

I reviewed the entire working file `mathematics/claims/Yin_C_G0904_v323.md` at SHA-256 `5EDC2BC3E78E2C3531895592904CF662F75383F3017C9180CAD81D739E9E7BFF` for Sheng Yin at 2026-12-30T13:42 UTC.
I worked as an isolated agent with no part in developing the proof.
I received the fixed input, the scope of the assignment and the main agent's coordination information.
I formed my first findings from the candidate and the cited mathematical passages with assessment histories and prior review findings withheld.
I then compared the relevant decisions, source evidence and prior reviews at the interfaces below.

### Heights and local orders

The mean counts each complex embedding once, and each finite logarithm is the integer ideal order times the negative log norm.
The sum of finite contributions is divided by the field degree.
The relative ramification index times the residue degree gives each extension multiplier, with sum equal to the extension degree above each prime.
The same degree counts extensions of each complex embedding.
These weights preserve the heights after adjoining the grid.
The leading coefficient gives $\bar m(Y)+Y_f\ge0$ by the product formula, and inversion gives the other endpoint.
Reduction after dividing by a maximal coefficient proves multiplicativity of the finite norm in the Laurent ring.
Since $\|D\|_{\mathfrak p}\le1$, we have $F_f\le kP_f$ even when $P_f$ is negative, proving $M_F\ge0$.

For a common scalar $c$ put $u=\mathbb E_\sigma\log|\sigma c|$.
The increments in $T_\infty,P_f,\bar m(F)$ are $u,-u,ku$ respectively, so both $T$ and $M_F$ are invariant.
Scaling by $1/\gamma$ preserves all orders in (1) and makes $P_f\ge B_f\ge0$ and $\bar m(B)\ge0$.
In this scaling $T(1,B_0)=I(B)+B_f$.

At each retained point write $B=(X-\xi)^a U$ and $D=(X-\xi)^b V$ with $U(\xi)V(\xi)\ne0$.
Then $a+b=s$ and $U(\xi)V(\xi)=R(\xi)\Phi'(\xi)^s$.
Only the derivatives of the vanishing factors can contribute at order $s-1$, with coefficient $-(ka+b)\xi A(\xi)U(\xi)V(\xi)$.
This gives (6) after division, including the separate cases $a=0$ and $b=0$ and the case $s=1$.
Here $ka+b\ge s\ge1$, and $a\ge1$ permits $\rho=k$ at that point.
Nonempty $S$ ensures $W\ne0$.
All the conjugate factors of $\Phi$ have measure zero.
The width of $W_0$ equals the width of $W$ minus $(s-1)|S|$ and is at most $6v$ by the three supports in $W$.

### Derivative bounds and the finite terms

Equation (5) starts the derivative section of C979 v13.
In its supporting argument C917 v94 defines the weights under `#real-weights` and gives (7) under `#green`.
The positive real scale occurs in the proof of (7) under `#ranks` in C917 v96.
For numerator and denominator degrees at most $h\ge1$, remove $X^q$ with $|q|\le h$.
The remaining nonzero roots and poles have total absolute multiplicity $V\le2h$.
For $J(w)=(1+w)/(1-w)$ each unit contribution at $y$ is $(1-J(X/y))/2$ if $|y|\ge1$ and $(1+J(y/X))/2$ otherwise.
On the circle $J(y/X)=\overline{J(\bar y X)}$.
After scaling by $h$, the four groups by sign and radius and the absolute constant give analytic functions $Z_i$ of nonnegative real part with total center value at most $V/h$.
The squared maximum of one and the modulus of the scaled sum is bounded by $1+5\sum_i|Z_i|^2\le\prod_i|1+\sqrt5 Z_i|^2$.
Each factor inside the modulus has no open disk zero or pole.
Centered Jensen for quotients and concavity give the integral bound $5\log(1+2/\sqrt5)$, with at most $\log2$ added on restoring $q/h$.
This includes constants and circle singularities and requires no agreement of germs.

Put $M=(k+1)v$ and $L_Y=\partial Y/Y$.
Clearing Laurent powers by the integer part of each support bound gives degrees at most $2v$ for $A,B,D$ and $2M$ for $F$.
For these four scales $h_Y$, the expression in C904 v315 (7) inside the logarithm is at most $6M\prod_Y\max(1,|L_Y|/h_Y)$.
The same bound with the $F$ factor omitted controls $|kL_A-kL_B-L_D|$.
Division of the latter by $\rho n$ thus costs $Z+O(1)$ in the positive logarithm.
All such divisions take place after embedding by the same positive real scalar.

Direct expansion gives $FDB(L_F-L_D-kL_B)=A^{k-1}W$ and $FA(L_F-kL_A)=B^{k-1}W$.
Using the first on $|A|\ge|B|$ and the second elsewhere introduces the smaller modulus times at most $\max(1,|D|)$.
The mean integral of $\log\min(|A|,|B|)$ equals $\bar m(A)+\bar m(B)-T_\infty$.
All deleted points form a finite set per embedding, and the logarithmic singularities are integrable.
This proves the archimedean comparison for the scaled coefficients without assuming their integrality.
After adding $kP_f$ and using $\bar m(A)\le H-P_f$, the remaining terms involving $B,W$ and the scale are
$$
 \bar m(B)-P_f+\log M-\bar m(W)
 =\bar m(B)+B_f+\log(M/(\rho n))-L
 \le T(1,B_0)+Z-L .
$$
This verifies (7) with its stated signs.

Factoring out $B$ gives $I(A)\le I(B)+T_\infty-\bar m(B)$.
From $\Phi Q=X^n-\zeta$ the mean negative part of $\log|\Phi^\sigma|$ equals $I(\Phi)\le\log2+I(Q)$, since both factors have mean log zero at each embedding.
Thus the mean positive part of $g_\sigma$ is at most $H-P_f+2I(B)+I(D)+Z+O(s(1+I(Q)))$.
Twice this bound minus the signed mean $L-P_f-B_f$ leaves $2H-L+B_f-P_f$ plus the asserted costs, giving (8).

### Sampling a subset

In C904 v317 (9) set the radial parameter $1-a=r$.
The transformed linear numerator is $(rx-y)+(x-ry)w$ for a root $y$ and the denominator is $1+rw$.
The mean log is the log of the larger numerator coefficient modulus, including $y=rx$ when only the linear term remains.
After removing $\log^+|y|$, the boundary and Poisson values are $\log|1-u|$ and $\log|1-ru|$ for $u=\bar x y$ inside the closed disk and $u=x/y$ outside.
The difference $|1-ru|^2-r|1-u|^2=(1-r)(1-r|u|^2)$ is nonnegative.
Removing a Laurent monomial leaves exactly the width in linear factors, proving (9) also for width zero and at boundary zeros.

Every embedding sends the full grid to a rotated grid over $\sigma\zeta$ and preserves the partition into the images of $S,J$.
The absolutely convergent kernel series retains only frequencies divisible by the grid size $m$, giving error at most $2r^m/(1-r^m)$ in (10).
For $Q^\sigma$ use $r=e^{-1/n}$ and extend only the nonnegative integrand to the full grid.
The resulting bound in (11) is at most $(1+2/(e-1))I(Q)+1/2$ since the width is $|J|\le n$.
The values on $S$ are nonzero algebraic integers, with nonnegative mean log by the norm.

The exact identity $\xi\Phi'(\xi)=n\zeta/Q(\xi)$ gives
$$
 g_\sigma(\sigma\xi)=\log((ka+b)/\rho)
 +\log|\sigma(A(\xi)R(\xi))|-\log|\sigma Q(\xi)|.
$$
Only the first term uses the lower bound on $ka+b$ relative to the real $\rho$.
The algebraic product in the second term is nonzero and has finite modulus bounded by $\|A\|_{\mathfrak p}\|B\|_{\mathfrak p}$ because $\xi$ is a unit and $\|\Phi\|_{\mathfrak p}=1$.
The product formula therefore gives at least $-P_f-B_f$ on average for that term.
As $P_f+B_f\ge0$ after scaling, replacing $|S|/n$ by one in this negative cost gives (12).

For $r=e^{-\lambda/n}$ the retained kernel sum divided by $n$ differs from one by at most $2/(e^{10}-1)+1/100<1/50$ for every embedding.
Applying (9) to the normalized $W_0$ costs at most $3\lambda v/n$ and the kernel error costs at most $\mathbb E_\sigma\|g_\sigma\|_1/50$ for the signed logarithm.
Comparing (12) and (13) with (8) cancels both finite costs and gives $0\le49L/50+2H/50+O(J_*)$.
Hence $-L\le2H/49+O(J_*)$.
Since $k-1-2/49\ge(47/49)(k-1)$, (7) proves (3) uniformly down to $k=2$.
No value of $W_0$ at an omitted point is required.

### Omitted cosets and the example

Each coset in the union lies in $J\subseteq\mathcal G$.
A common point of any nonempty intersection translates that intersection to a subgroup of the $n$-th roots, so the intersection has the form $\eta\mu_m$ with $\eta\in J$ and $m\mid n$.
Here $\mu_m$ denotes the group of $m$-th roots of unity and $\eta^n=\zeta$.
Its image is $(\sigma\eta)\mu_m$ even when the grid moves.
The kernel error for that term with divisor $n$ is at most $2(m/n)/(e^{\lambda m/n}-1)\le2/\lambda$.
Inclusion and exclusion with $\lambda=400\cdot2^l$ gives the bound $|J|/n+1/200\le1/100$.
The same signed indicators yield the multiplicities of $Q$ from the monic binomials $X^m-\eta^m$.
Each binomial and its inverse cost at most $\log2$ in the positive integral since the two log parts have equal means.
This proves (4), including overlaps and $J=\varnothing$ with $Q=1$ and $l=0$.

In the original integral scaling $P_f\le0$, so $0\le M_F\le m(F)$ by rationality.
For $m(F)\le1$ the term $Z$ is bounded since $M/(\rho n)\le(3/2)(k/\rho)(v/n)$.
With the other stated bounds fixed, $k/(k-1)\le2$ now bounds $kH$ uniformly.
The archimedean triangle inequality and the finite estimate $\max(\|B^k\|_{\mathfrak p},\|F\|_{\mathfrak p})\le\max(\|A\|_{\mathfrak p},\|B\|_{\mathfrak p})^k$ give $T(B^k,F)\le kH+I(D)+\log2\le H_1$ for a fixed $H_1\ge0$.

At the same simple nonzero nontorsion root $\alpha$ of the rational $F$, vanishing of any $B^\sigma$ forces vanishing of $A^\sigma$ and order at least $k$ for $F$ because $D^\sigma$ is regular there.
Thus $(B^\sigma)^k/F$ has pole order one at $\alpha$ for every embedding.
At every nonzero nontorsion point the maximum pole order over embeddings is bounded by its multiplicity in $F$.
C904 v309 (8) applies with numerator $B^k$ and denominator $F$ even if other pole orders vary.
The primitive $P_{\max}$ divides $F$ over the rationals after a monomial shift, and Gauss's lemma gives an integral quotient even for nonprimitive $F$.
Its nonnegative measure gives $m(F)\ge m(P_{\max})\gg(1+H_1)^3 e^{-36H_1}$.
Taking the smaller of this lower bound and one covers the remaining case.

### Source evidence and limits

The mathematical prefixes through the last prose newline of C979 v13 and C904 v309, v313, v315 and v317 match the SHA-256 values in R2842, R2861, R2875, R2879 and R2883 respectively.
I checked the selected proved decisions and the cited parts of those findings.
I used the reviewed one-variable pole bound at its stated scope, including the selection by minimum orders in the two row spaces.
I found adequate source evidence for the uses below and accepted the formulas at the recorded editions and passages.
The normalized height issue in Den09 does not affect total measure, and Hay59's centered formula supplies the real log modulus.
I did not re-audit the original publications or the full upstream chains of the fixed inputs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C904 v323 statement](../../claims/Yin_C_G0904_v323.md#statement) | I checked all hypotheses, the real normalization, (3), (4) and the example for unrestricted powers. |
| [Finding](#finding) | [C904 v323 context](../../claims/Yin_C_G0904_v323.md#origin) | I checked the distinction between the extreme coefficient comparison and sampling on a grid. |
| [Finding](#finding) | [C904 v323 Wronskian](../../claims/Yin_C_G0904_v323.md#comparison) | I checked the scalar changes, (5)–(8), multiplicities, width and signs of all finite terms. |
| [Finding](#finding) | [C904 v323 sampling](../../claims/Yin_C_G0904_v323.md#sample) | I checked (9)–(13), the embedding averages and the absorption in (3). |
| [Finding](#finding) | [C904 v323 cosets](../../claims/Yin_C_G0904_v323.md#cosets) | I checked the two applications of inclusion and exclusion and the constants in (4). |
| [Finding](#finding) | [C904 v323 application](../../claims/Yin_C_G0904_v323.md#gap) | I checked the height of the given pair, the common pole and the uniform lower bound for the full difference. |
| [Finding](#finding) | [C904 v320 comparison](../../claims/Yin_C_G0904_v320.md#limits) | I checked the loss when the two degrees are close as context only. |
| [Finding](#finding) | [C904 v322 comparison](../../claims/Yin_C_G0904_v322.md#grid) | I checked the use of a whole grid at equality of the exponents as context only. |
| [Finding](#finding) | [C904 v313 height](../../claims/Yin_C_G0904_v313.md#statement) | I matched the given pair in (1), including both members of each complex pair. |
| [Finding](#finding) | [C904 v313 local norms](../../claims/Yin_C_G0904_v313.md#places) | I checked extension, the product formula, coefficient norms and the finite cost before cancellation. |
| [Finding](#finding) | [C904 v275 local weights](../../claims/Yin_C_G0904_v275.md#layers) | I checked the local degree count and the norm identity (16). |
| [Finding](#finding) | [C904 v279 scalar formula](../../claims/Yin_C_G0904_v279.md#statement) | I checked the sign of the finite contribution for fractional coefficients. |
| [Finding](#finding) | [C904 v315 notation](../../claims/Yin_C_G0904_v315.md#statement) | I distinguished its archimedean height and extreme exponent parameter from the quantities here. |
| [Finding](#finding) | [C904 v315 derivative identities](../../claims/Yin_C_G0904_v315.md#comparison) | I checked (7)–(8) and the integration before the estimate using integral extreme coefficients. |
| [Finding](#finding) | [C979 v13 logarithmic derivatives](../../claims/Yin_C_G0979_v13.md#derivatives) | I checked (5) for arbitrary nonzero rational functions at the stated degree scales. |
| [Finding](#finding) | [C917 v94 definition](../../claims/Yin_C_G0917_v94.md#real-weights) | I checked the signed factors and the definition of the positive logarithm integral. |
| [Finding](#finding) | [C917 v94 estimate](../../claims/Yin_C_G0917_v94.md#green) | I checked the five groups and concavity in (7) at its actual location. |
| [Finding](#finding) | [C917 v96 scaling](../../claims/Yin_C_G0917_v96.md#ranks) | I checked the arbitrary positive scale in the proof of (7). |
| [Finding](#finding) | [C917 v79 kernels](../../claims/Yin_C_G0917_v79.md#actual) | I checked both radial formulas, conjugation on the circle and the center values. |
| [Finding](#finding) | [C904 v317 Poisson integral](../../claims/Yin_C_G0904_v317.md#poisson) | I checked (9) for a single factor, including zeros at the center and on the circle. |
| [Finding](#finding) | [C904 v315 pole argument](../../claims/Yin_C_G0904_v315.md#gap) | I checked the simultaneous simple pole and divisibility step after obtaining a new height bound. |
| [Finding](#finding) | [C904 v309 conventions](../../claims/Yin_C_G0904_v309.md#statement) | I checked the full height of the supplied Laurent pair with unrestricted field degree. |
| [Finding](#finding) | [C904 v309 pole bound](../../claims/Yin_C_G0904_v309.md#orders) | I checked the minimum pole hypothesis and the product with maximum multiplicities in (8). |
| [Finding](#finding) | [C904 v309 rational rows](../../claims/Yin_C_G0904_v309.md#descent) | I checked the conjugate spans and the integer row length in (6). |
| [Finding](#finding) | [C904 v309 common support](../../claims/Yin_C_G0904_v309.md#box) | I checked which height enters the support and coefficient bounds used for the orders. |
| [Finding](#finding) | [C904 v309 order comparison](../../claims/Yin_C_G0904_v309.md#minima) | I checked the two bounds in (9) allowing different embeddings to attain the two minima. |
| [Finding](#finding) | [C904 v309 selection](../../claims/Yin_C_G0904_v309.md#shortening) | I checked why a positive minimum yields a nonconstant selected product dividing the maximum product. |
| [Finding](#finding) | [R2842](Yin_R_G2842_v1.md#finding) | I confirmed the reviewed scope of (5) and the location of the supporting derivative calculation. |
| [Finding](#finding) | [R2861](Yin_R_G2861_v1.md#finding) | I used the reviewed support and order selection for (8), independent of the bounded length theorem. |
| [Finding](#finding) | [R2875](Yin_R_G2875_v1.md#finding) | I matched the reviewed extension and finite norm calculations to the height used here. |
| [Finding](#finding) | [R2879](Yin_R_G2879_v1.md#finding) | I matched the derivative comparison and common pole argument to their reviewed scopes. |
| [Finding](#finding) | [R2883](Yin_R_G2883_v1.md#finding) | I checked the reviewed disk substitution and the zero center case for the numerator. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | I used Section 1 of arXiv:0905.0604v1, pages 1–2, for probability measure, logarithmic integrability and the root formula including the leading coefficient. |
| [Finding](#finding) | [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) | I used Part I, Section 1.2, (1.2) of the TIFR electronic edition for centered Jensen with boundary zeros and subtraction for quotients. |
| [Finding](#finding) | [BGH21 U001](../literature/BGH21/Yin_U001.md#normalization) | I used Section 2 of arXiv:2108.09857v5, page 4, for ideal exponents and the absolute prime norm. |
| [Finding](#finding) | [Hun74 primitive products](../literature/Hun74/readme.md#primitive-products) | I used Lemma III.6.11, pages 162–163, for the primitive product over the integers after clearing Laurent shifts. |
