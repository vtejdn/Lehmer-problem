---
author: Yin
---

# Two nearby expanding coordinates can require many sign changes

<a id="question"></a>
## Can a single correction work uniformly on an angular sector?

On 30 December 2026 UTC I checked the following test proposed by a strategy delegate for Sheng Yin under [the renewed authority](../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) for [Lehmer's problem](../tasks/Yin_T_G0002_v1.md#contract).
The question in [S69](../strategies/Yin_S_G0069.md#next-step) concerns a possible extension of the [real-root sign correction in C990 v11](../claims/Yin_C_G0990_v11.md#control).
For that correction a single reversal at the right moment brings the error back close to zero.
I tested whether a bounded number of reversals still suffices for two nearby complex coordinates, assuming the same initial accuracy and the availability of both signs.

<a id="difference"></a>
## The change in the difference of two errors

Let \(\alpha_j=e^{\lambda_j+i\theta_j}\), \(\lambda_j>0\), for \(j=1,2\).
A prescribed infinite sign sequence \(\sigma_t\) gives the tail \(-\sum_{b\ge1}\sigma_{t+b}\alpha_j^{-b}\) at position \(t\).
Subtract this tail from the accumulated value obtained by repeatedly multiplying by \(\alpha_j\) and adding the actual sign.
Write \(y_j(t)\) for the error.
When a correction block begins, restart the time index at zero.
If \(B\subseteq\{1,\ldots,L\}\) is the set of reversals, iteration of the error recurrence gives
\[
  \alpha_j^{-L} y_j(L)
       =y_j(0)-2\sum_{t\in B}\sigma_t\alpha_j^{-t}.
\]
Put \(\lambda_*=\min(\lambda_1,\lambda_2)\) and let \(\delta\) be the distance between the two logarithms of \(\alpha_j\), choosing their arguments to minimize the distance.
Along the segment between the logarithms the derivative of \(w\mapsto e^{-tw}\) has modulus at most \(te^{-t\lambda_*}\).
Subtracting therefore gives
\[
 |y_1(0)-y_2(0)|\le e^{-\lambda_*L}(|y_1(L)|+|y_2(L)|)
            +2|B|\delta\min\{L,1/(e\lambda_*)\}.
\]
In particular a differential error bounded away from zero needs at least a constant times \(\lambda_*/\delta\) reversals to make both errors tend to zero when \(\delta>0\).

<a id="word"></a>
## Producing this situation with the same signs

Take \(N\to\infty\) through multiples of four, \(\lambda=(\log2)/N\) and
\[
   \epsilon_\pm=N^{-3}\pm (4N^2)^{-1},\qquad
   \alpha_\pm=\exp\big(\lambda+i(\pi/2+\epsilon_\pm)\big),\qquad
   q_\pm=\alpha_\pm^{-1}.
\]
Starting from the beginning of the word, use the periodic signs \(++--\) up to position \(N\) and their negatives thereafter.
Follow them without a reversal at first.
The accumulated value starts at zero.
For either sign choice of the subscript, the series from the unmodified period sums to
\((q+q^2-q^3-q^4)/(1-q^4)=q(1+q)/(1+q^2)\).
Changing the tail gives initial errors
\[
  y_\pm(0)=\frac{q_\pm(1+q_\pm)}{1+q_\pm^2}(1-2q_\pm^N)
                    \ \longrightarrow\ \pm\frac{1-i}{8\log2}.
\]
Indeed \(1+q_\pm^2\sim2(\log2)/N\), \(q_\pm(1+q_\pm)\to-1-i\) and \(1-2q_\pm^N=1-e^{-iN\epsilon_\pm}=\pm i/(4N)+O(N^{-2})\).

At the [scalar prefix length](../claims/Yin_C_G0990_v11.md#finite) \(p=N\) both magnitudes tend to \(1/(2\sqrt2\log2)<1\).
Each four consecutive suffix signs include both signs.
Follow the signs until the first time that either magnitude is at least two.
The errors are multiplied by \(\alpha_\pm\) at each step.
The stopping time is \(O(N)\), both magnitudes are \(2+o(1)\), and their ratio as complex numbers tends to \(-1\), since the extra relative rotation is \(O(N)|\epsilon_+-\epsilon_-|=o(1)\).
Reset time to zero at this instant.
Now the difference has modulus \(4+o(1)\) and \(\delta=1/(2N^2)\).
The displayed inequality requires \(\Omega(N)\) reversals to reduce both errors to \(o(1)\), even for an arbitrarily long correction block.
A block of \(O(\log N)\) positions cannot achieve this.

<a id="limits"></a>
## Limits of this test

The example uses a particular prefix and prescribed signs.
A different initialization or preventive correction could avoid the differential error.
It gives no frequency estimate among typical words, and no realization as conjugates of integer polynomials of shrinking positive measure is known here.
Thus grouping coordinates by angle and waiting for the first large error do not by themselves justify the proposed uniform correction.
A further test would need joint control before that time or an arithmetic exclusion of such trajectories.
This exploratory calculation has no independent proof review.
