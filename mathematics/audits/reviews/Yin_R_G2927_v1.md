---
author: Yin
---

# Independent review of the radial tangent bound in C933 v249

## Finding

I found no gap in (1) or its weighted consequence (2) over the full stated domain.
The constants can be chosen independently of all the variables, including \(W\) and \(L\), with \(L=\infty\) included.

I conducted this initial review at 2026-12-30T17:18 UTC as an isolated agent for Sheng Yin with no role in developing the proof.
I checked the entire working version of [C933 v249](../../claims/Yin_C_G0933_v249.md#statement) with SHA-256 `6806DD9382F4338BDFD0E4BCC7EA83B80AB9B03B8699F990E31D63786735C0EB`.
The delegation supplied project context and the status of earlier versions.
I formed my findings from the candidate and the two cited mathematical passages below before checking for assessment material.
I used no prior review conclusions, development dialogue or author defenses.

### The limiting excess

Write \(u=yz\) and \(T=(y+z)/2\).
At \(x=1\) and \(L=\infty\), both negative slopes have magnitude \(1/3+4q/3\).
Subtracting the affine expression in (1) therefore gives
\[
 u^{-1/3}-T^{-2/3}+J(T)
 +\lambda\bigl(u^{-4/3}W-2H+r(1+8(T-1)/3)\bigr).
\]
For \(T\le1\), the square of \(u^{-2/3}\sqrt W-u^{2/3}\sqrt r\) and \(H\le\sqrt{rW}\) bound the parenthesis below by \(-r B(T)\), where \(B(T)=T^{8/3}-1-8(T-1)/3\) and \(u\le T^2\).
Both \(B\) and \(J\) have value and derivative zero at one.
Since \(B''/J''=4T^{10/3}\le4\), integration twice gives \(B\le4J\).
The loss is at most \(4qJ\le4J/5\).

For \(T\ge1\), set \(D=(8T-5)/3\).
The inequalities \(T\le D\le T^{8/3}\) give \(0\le C(T)=1-\sqrt D\,T^{-4/3}\le1\).
The sum \(u^{-4/3}W+rD\) is at least \(2H u^{-2/3}\sqrt D\), hence at least \(2H(1-C(T))\).
The loss is at most \(\lambda C(T)\) because \(2H\le1\).
Differentiation gives
\[
 \frac{C'(T)}2=\frac{10}{9}(T-1)T^{-7/3}/\sqrt D
 \le (T-1)J''(T)\le J'(T).
\]
Here \(\sqrt D\ge T^{1/3}\) and \(J''=(10/9)T^{-8/3}\) decreases.
Integration from one gives \(C(T)\le2J(T)\), so the loss is again at most \(4J/5\).
This verifies (4) on both sides of one, including \(T=1\).
Its lower bound vanishes only when \(J(T)=0\) and \(u=T^2\), which force \(y=z=1\).

### The tangent and local remainder

For \(F=F_L>0\), the difference between \(P-2\lambda H\) and \(G=F-qu/F\) equals
\[
 \lambda\left((\sqrt{FW/u}-\sqrt{ru/F})^2+2(\sqrt{rW}-H)\right)\ge0.
\]
At the center \(F=1\), \(G=1-q\) and \(dG=(1+q)dF-q(dy+dz)\).
With \(s=L^{-1}\), the gradient of \(F\) there is \((4/3+4s,-1/3-s,-1/3-4s)\), giving exactly \((\alpha,-\beta,-\gamma)\) for \(G\).
At \(s=0\) and \(x=1\), write \(G=f(u)=u^{-1/3}-qu^{4/3}\).
The diagonal entries of the Hessian in \(y,z\) at the center are \(f''(1)=(4-4q)/9\) and the mixed entry is \(f''(1)+f'(1)=(1-16q)/9\).
The eigenvalues \((5-20q)/9\) and \((3+12q)/9\) are at least \(1/9\) throughout \(0\le q\le1/5\).

Continuity on this closed parameter interval gives a common box and a range \(0\le s\le s_0\) with \(F>0\) and the Hessian in \(y,z\) bounded below by \(I/18\).
Let \(M\) bound the absolute \(xx\) derivative and the norm of the mixed \(x\) derivatives of \(G\) there.
For \(h=x-1\) and \(v=(y-1,z-1)\), the full second derivative in direction \((h,v)\) along the segment is at least
\[
 \|v\|^2/18-2M|h|\|v\|-Mh^2
 \ge \|v\|^2/36-(M+36M^2)h^2.
\]
Taylor integration contributes a factor \(1/2\), and \(\Psi(t)=t^2/(1+t)\) is comparable to \(t^2\) on this box.

### Uniformity away from the center

For \(0\le s\le1/100\), the coefficient bounds are \(\alpha\le1.648\), \(1/3\le\beta\le0.612\) and \(1/3\le\gamma\le0.648\).
For \(c\le1/12\), using \(\Psi(|v-1|)\le1+v\) for \(v\ge0\) gives the upper bound \(4+2x-(y+z)/4\) before the \(C\) term.
The left side is always at least \(-2x/5\), even where the positive part is zero.
For \(0\le x\le1/2\) or \(x\ge2\), one has \(\Psi(|x-1|)\ge(1+x)/9\), so \(C\ge36\) suffices there.
This covers \(x=y=0\) with \(P=H=W=0\) for all \(z\ge0\), including \(z=0\).

For \(1/2\le x\le2\) and \(y+z\ge100\), the upper bound is at most \(-17\).
For \(y+z\le100\) in the same \(x\) interval, \(\log(yz^4/x^4)\le\log(16\cdot100^5)<50\).
Thus \(F_L\ge2^{-7/3}u^{-1/3}\), which gives \(P-2\lambda H>8\) for \(0<u\le2^{-18}\).
The remaining points lie in the compact set \(1/2\le x\le2\), \(y,z>0\), \(y+z\le100\), \(u\ge2^{-18}\), on which \(F_L/u\) has an absolute positive lower bound.

Exclude a small open neighborhood of \((1,1)\) in \(y,z\) whose product with a closed interval about \(x=1\) lies in the local box.
On the remaining compact projection the minimum \(m_0\) of (4) is positive whenever the projection is nonempty.
Along any sequence there with \(x\to1\) and \(s\to0\), a subsequence realizing a finite lower limit of the excess must have bounded \(\lambda W\), since the coefficient \(F_L/u\) is bounded below and the other terms are bounded.
If \(\lambda W\to\infty\), the excess tends to infinity.
On a subsequence with bounded \(\lambda W\), the change in \(P\) on replacing \(F_L(x,y,z)\) by \(F_\infty(1,y,z)\) is \(O((1+\lambda W)(|x-1|+s))=o(1)\).
The affine expression changes by \(O(|x-1|+s)\).
The estimate for \(T\le1\) stays valid with the original \(H,W,r\).
For \(T\ge1\), using \(2H\le x\) costs at most an additional \(\lambda|x-1|C(T)=o(1)\).
Thus every such lower limit is at least \(m_0\), including sequences with \(\lambda\to0\) and unbounded \(W\).

Failure of a common lower bound \(m_0/2\) for sufficiently small \(|x-1|\) and \(s\) would give a sequence contradicting this lower limit.
The two nonnegative \(\Psi\) terms have bounded sum on the compact region, so decreasing \(c\) suffices there near \(x=1\).
Away from this interval \(\Psi(|x-1|)\) has a positive lower bound and increasing \(C\) suffices.
These choices preserve the earlier bounds and include \(s=0\).

### Endpoints and averaging

The estimates include both endpoints of \([0,2/5]\) for \(\lambda\) and of \([0,1/2]\) for \(r\), including simultaneous upper endpoints.
Either \(r=0\) or \(W=0\) forces \(H=0\), and the square and product bounds allow equality in \(H^2\le rW\) and \(2H\le x\).
At \(x=y=z=1\) the excess is \(\lambda(W-2H+r)\), which vanishes for \(W=H=r\).
At \(x=1\) the two weighted linear deviations cancel and the \(x\) penalty vanishes.
Adding \(2\lambda\sum_i\theta_iH_i=2q\) to \(1-q\) and retaining the nonnegative remainder proves (2), also when \(r=0\).

### Sources and limits

Setting \(\lambda=0\) recovers the three-variable comparison in C933 v246, and C147 v277 identifies the motivating radial statistic.
The proof of (1) and (2) is self-contained and invokes no external theorem or literature audit as a premise.
I found no missing substantive source for these calculations.
This finding covers only the real-variable estimate and its finite average.
It leaves the application hypotheses, Claim adoption and any Task decision outside the review.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C933 v249 statement](../../claims/Yin_C_G0933_v249.md#statement) | I checked the full domain, the absolute constants in (1), the zero extension and the normalization of (2). |
| [Finding](#finding) | [C933 v249 limiting inequality](../../claims/Yin_C_G0933_v249.md#limit) | I checked (3), both bounds yielding (4) and strict positivity away from the common mean. |
| [Finding](#finding) | [C933 v249 local curvature](../../claims/Yin_C_G0933_v249.md#local) | I checked the square, all three slopes, the Hessian and the uniform Taylor remainder. |
| [Finding](#finding) | [C933 v249 uniform estimate](../../claims/Yin_C_G0933_v249.md#uniform) | I checked the tails, truncation, compact limit with arbitrary \(W\), simultaneous constants and averaging. |
| [Finding](#finding) | [C933 v249 motivation](../../claims/Yin_C_G0933_v249.md#origin) | I distinguished the two mathematical comparisons from the assumptions of the numerical estimate. |
| [Finding](#finding) | [C933 v246 tangent](../../claims/Yin_C_G0933_v246.md#tangent) | I compared the function, slopes and zero convention at \(\lambda=0\) for context only. |
| [Finding](#finding) | [C147 v277 radial statistic](../../claims/Yin_C_G0147_v277.md#statement) | I identified the normalized sum defining \(D\) for context only. |
