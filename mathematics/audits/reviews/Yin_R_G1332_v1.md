---
author: Yin
---

# Review of the two-point Schur bound and the cubic branch for squared Pisot seeds

On 11 December 2026 at 00:21 UTC an agent outside the development of this argument independently reviewed the fixed text prepared for G0147 v79 on behalf of Yin.
The agent examined the statement, its two proof sections and the cited delay-one normalization.
No proof-development discussion or earlier review of the two-point bound or the rigidity argument was consulted before the inspection.

<a id="finding"></a>
## The two signs and the limiting cubic

The envelope gives (1), the exclusion of \(j\ge3\) when \(t\le1/16\), and the stated localization on \(j=2\).
For each fixed norm the near-one limit on this second branch forces an exact polynomial identity, which excludes such a sequence.
For bounded norms and growing base degree the remaining possible branch is \(j=1\).

### Normalizations and the envelope

The product of the moduli of the interior conjugates gives \(0<n/y<1\).
The factor \(1-yz\) cancels the only interior pole of \(S\), and \(f\) has unit boundary modulus.
Differentiating at zero gives \(a=(yB-n(y^2-1))/(y^2-n^2)\).
The power map has a singleton fiber above \(y^2\), so its full square polynomial is the minimum \(H\).
For \(d=\deg P\), \(H(z^2)=(-1)^dP(z)P(-z)\), \(H^*(z^2)=P^*(z)P^*(-z)\), and \(\operatorname{sgn}H(0)=(-1)^d\).
These identities give the product \(S(z)S(-z)\) for the normalized quotient of the square.
The reciprocal bracket equation at \(u=1/\tau\) yields \(S_{y^2}(u)=-1/u\), hence \(f(r)f(-r)=Y>0\) and \(1-Y=(1-u^2)/(u(y^2-u))\). [Delay-one quotient convention](../../claims/Yin_C_G0914_v13.md#trigger)

For real \(\psi(0)=a\), the two Schwarz–Pick bounds needed here are \(\psi(r)\le(a+r)/(1+ar)\) and \(\psi(-r)\ge(a-r)/(1-ar)\).
The opposite monotonicities of the reconstruction of \(f\) give upper bounds at both points, attained by the same \(\psi_2(z)=(a+z)/(1+az)\).
Their product bounds the positive-positive case because the two upper bounds are then positive.
In the negative-negative case the same reasoning applies to \(-f\) with center \(-c\) and parameter \(-a\).
Writing \(D_c=(1+cu)^2-a^2(1+c)^2u\), direct multiplication gives \(1-p_c=(1-c^2)(1-u^2)/D_c\).
Each denominator is positive by the disk reconstruction.
Since \(D_c-D_{-c}=4cu(1-a^2)\ge0\), the negative-negative case also gives \(Y\le p_c\).
At \(a=\pm1\) the first Schur quotient is constant and the rational bounds agree with this limiting case.

Clearing the positive denominators gives \(a^2(1+c)^2\le 2+t+2c-(y^2-n^2)\), using \(u+u^{-1}=2+t\).
Dropping the square gives \((1+c)(w-2)\le t\).
To check the integer remainder, write \(A=y+n-nw\) and \(g_n(y)=yw-y-n\).
Then \(A+g_n(y)=(y-n)w\) and \(A-g_n(y)=(y+n)(2-w)\).
These factors give precisely the square identity used to obtain (1).
At \(j\ge3\), \(A\ge-nt\), so the two terms involving \(j-2\) sum to at least \(y^2(1-2t)\).
For \(0\le t\le1/16\) this is at least \(7y^2/8\), whereas \(tw^2\le(1/16)(2+1/16)^2<7/8\).
At \(j=2\), \(w\le2+t\) and the derivative bound \(g_n'(Y)\ge n^2-1\) for \(Y\ge n\) gives an absolute \(O(\sqrt t/n^2)\) localization for \(n\ge2\).

### Fixed norm and exact rigidity

At a putative near-one sequence with \(j=2\), bounded \(w\) and fixed \(n\) bound \(y\).
All accumulation points satisfy \(g_n(x)=0\), and strict increase on \(x>n\) together with \(g_n(n)<0\) identifies the same \(x>n\), including for \(n=1\).
The values \(n=x(x^2-1)/(x^2+1)\), \(c=n/x\), \(a=1/x\) follow by substitution.
The first inequality of (2) is an equality in the limit.
The inequality obtained by dropping \(a^2(1+c)^2\) is strict there.
The two denominators tend to positive values, so equality in the first inequality gives \(p_{c_i}(u_i)-Y_i=o(1-u_i)\).
In the negative-center bound the denominator differs in the limit by \(4c(1-a^2)>0\), giving a strictly positive limit for \((p_{c_i}(u_i)-p_{-c_i}(u_i))/(1-u_i)\).
Negative factors are therefore impossible eventually.
The positive factors tend to one, and their individual upper bounds dominate them, so the product excess bounds each individual excess by \(o(1-r_i)\).

For real \(b\) in a compact subinterval of \((-1,1)\) the substitution \(v\mapsto(b+r_i v)/(1+br_i v)\) has derivative \(r_i(1-b^2)/(1+br_i v)^2\) bounded below uniformly for \(-1\le v\le1\).
Applying this twice gives \(1-v_i(r_i)=o(1-r_i)\).
Harnack's lower estimate \(1-\operatorname{Re}v_i(r_i)\ge(1-r_i)(1-\operatorname{Re}v_i(0))/(1+r_i)\) forces \(v_i(0)\to1\).
The boundary Hardy estimate follows by integrating \(|1-v_i|^2\le2(1-\operatorname{Re}v_i)\).
On the circle the two disk substitutions have denominators bounded away from zero uniformly, which transfers the convergence to \(f_i\to f_{2,*}\) in \(H^2\).

For the limiting identity factor \(H_0(z)=(z-x)(z^2+(x-n)z+c)\).
Since \(x-n=a(1+c)\), the monic quadratic here is the numerator of \(f_{2,*}\), and its reverse is the denominator.
This proves the stated identity with its minus sign.
Substitution into the \(H^2\) limit gives norm tending to zero for \((1-y_i z)(H_0^*S_i+H_0)\), which is analytic after pole cancellation.
The series of \(H_0^*S_i+H_0\) at the origin has integral coefficients because \(P_i^*(0)=1\).
Its first nonzero Taylor coefficient, if present, survives multiplication by \(1-y_i z\), regardless of its index.
The \(H^2\) norm would then be at least one, so \(H_0^*S_i=-H_0\) eventually.
Coprimality of \(P_i,P_i^*\) forces \(\deg P_i\le3\).
The bounded conjugates and monicity now give only finitely many possible integral polynomials and finitely many matched bracket roots strictly above one.
The cubic itself has full square \(K(X)=X(X-1)^2-n^2(X+1)^2\), obtained by multiplying \(-H_0(z)H_0(-z)\) at \(X=z^2\).
Its reverse is \(K^*(X)=(X-1)^2-n^2X(X+1)^2\).
As \(K(0)=-n^2\), the \(n^2\) terms cancel in the matched bracket and \(XK-K^*=(X-1)^3(X+1)\), which has no root strictly above one.

The lower derivative bound gives \(j\ge(n-1)(1-1/y)(y-n)\), strictly positive for \(n>1\).
At \(n=1,j=0\), the parameter \(a=-1\) makes the first Schur quotient constant, so the reduced denominator of \(S\) has degree at most two.
Taking subsequences among the finitely many values of a bounded positive integer norm therefore leaves only \(j=1\) for a shrinking sequence with growing degree.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Two-point envelope](../../claims/Yin_C_G0147_v79.md#envelope) | Matched square quotient, both signs of the Schur product, integer remainder (1), threshold \(1/16\), and localization of the cubic root. |
| [Finding](#finding) | [Fixed-norm rigidity](../../claims/Yin_C_G0147_v79.md#rigidity) | Limiting first equality, sign and stability at two points, Hardy convergence, integral Taylor rigidity, finite degrees, the exact cubic-square bracket and branch \(j=1\). |
| [Finding](#finding) | [Delay-one Pisot quotient](../../claims/Yin_C_G0914_v13.md#trigger) | Sign, reciprocal bracket and disk normalization at the squared input. |
