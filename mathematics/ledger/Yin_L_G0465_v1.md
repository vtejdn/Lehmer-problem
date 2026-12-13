---
author: Yin
---

# Limits of the dyadic triangle comparison after trace compression

On 2026-12-13 UTC the coordinating agent for Yin assessed the [standalone triangular comparison in S13](../strategies/Yin_S_G0013.md#target-and-mechanism) for the [individual Lehmer task](../tasks/Yin_T_G0001_v1.md#decision-resume-adjacent-and-trace).
A research delegate developed the two arguments and the [J205 calculation](../computations/programs/Yin_J_G0205/readme.md#scope).
Separate reviewers checked the [calibration](../audits/reviews/Yin_R_G1676_v1.md#finding) and [wire estimates](../audits/reviews/Yin_R_G1677_v1.md#finding).
The coordinating agent replayed the retained exact calculation and selected the [calibration](../claims/Yin_C_G0928_v7.md#decision-salem-trace-calibration) and [representation bound](../claims/Yin_C_G0928_v8.md#decision-triangle-wire-cost) at their respective scopes.
This account records the allocation consequence of those results.

<a id="comparison"></a>
## The required saving

Use a unit equilateral triangle, let \(s=\alpha+\beta<1\) be the sum of the [two error parameters](../claims/Yin_C_G0928_v8.md#data), and take a proposed lower bound \(B\) for the difference between the value on the target and that on the dyadic term.
A strict contradiction to the inequality under test, [Ope26j of 9 December 2026, (1.1), p. 3](../literature/pdf/Ope26j.pdf#page=3), would require
\[
           (1-s)B>s\log_2 D_Y+\tfrac32\log_2 3 .
\]
On a format of size \(d^3\) this requires \(B>\tfrac32\log_2 3\) and
\[
           s<\frac{B-\tfrac32\log_2 3}{B+3\log_2 d}.
\]
Thus bounded saving demands at least a reciprocal logarithmic decay, while a saving proportional to \(\log d\) can leave a fixed allowance.
The [source unit](../audits/literature/Ope26j/Yin_U001.md#ope26j-u001) gives the conditional status of the external theorem.
The calculations below do not assume that theorem.

<a id="controls"></a>
## What compression removes and what it leaves

The [dyadic trace construction](../claims/Yin_C_G0928_v7.md#packet) uses \(K=2^l\) labels with ternary digits zero or one and \(l=\max(2,\lfloor\log_2(1/\mu)\rfloor)\), where \(\mu\) is the original total logarithmic measure.
This gives \(D_Y=K^3\).
For a shrinking family this removes the explicit \(3\log_2 d\) and still requires \(K\to\infty\).

At the [degree-ten and degree-28 controls](../claims/Yin_C_G0928_v7.md#controls) the selected Hankel matrices have odd determinant.
At 24 fractional bits per leg and congruence precisions \(1,8,160,512\), the [eight relative norms](../computations/programs/Yin_J_G0205/readme.md#results) all exceed eleven, violating even the condition \(s<1\).
Changing to the exact rational inverse can introduce an odd denominator.
The [degree-40 test and a progression](../claims/Yin_C_G0928_v7.md#singular) fail the chosen third-leg recovery by a six-step recurrence.
These conclusions are specific to those choices.
The [single-prime replicas](../claims/Yin_C_G0928_v7.md#denominator) preserve the packet and the rounding on the nonsingular controls.
[Odd conductor padding](../claims/Yin_C_G0928_v7.md#padding) can preserve the entire difference sequence, whereas paired factors can make the error arbitrarily large at fixed measure.

<a id="powers"></a>
## Why several summands or a higher power do not suffice

Allow any dyadic decomposition of the literal \(K\)-state diagonal in its prescribed bases.
Suppose the proposed upper bound for the dyadic term is obtained by expressing its grouped \(N\)-th tensor power as a sum of restricted products of two-point wires.
With [all wire dimensions included in \(B_N\)](../claims/Yin_C_G0928_v8.md#wires), the required comparison becomes
\[
             \frac{B_N}{K}<3^{-1/(1-s)}K^{-2s/(1-s)} .
\]
For \(s\ge1/3\), \(B_N\ge1\) already excludes it.
For \(s<1/3\) the [finite rational slice bound](../claims/Yin_C_G0928_v8.md#uniform) and [complex power bound](../claims/Yin_C_G0928_v8.md#powers) give \(B_N/K>1/192\).
The comparison for \(K\to\infty\) would therefore require \(s\to0\).
The [several-interval estimate](../claims/Yin_C_G0928_v8.md#vanishing) then gives
\[
          \liminf B_N/K\ge\tfrac23(1-e^{-1})>\tfrac13 ,
\]
whereas the comparison requires \(B_N/K<1/3\).
The contradiction here is between proposed numerical costs.
It holds for changing \(N\), arbitrarily many terms and different least expensive cuts across terms.

<a id="allocation"></a>
## Allocation and reopening condition

Pause [S13](../strategies/Yin_S_G0013.md#next-step) at this test.
Revising the sample indices or increasing precision cannot fix the asymptotic cost for the same target and type of upper bound.
Reopen on a specific different target with extra shared factors, a different upper estimate for the planar functional, or a separately justified finite comparison that forces an obstruction along shrinking inputs.
Any proposed replacement still needs to account for every wire and pass the [three arithmetic checks](../strategies/Yin_S_G0012.md#calibration-gates).
The [place-dependent construction](../strategies/Yin_S_G0014.md#next-step) and [Witt interpolation](../strategies/Yin_S_G0015.md#next-step) remain separate questions.
The bound neither decides the general external theorem nor resolves Lehmer's problem.
