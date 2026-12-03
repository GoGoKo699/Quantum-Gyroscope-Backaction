# Streaming the two probe spins

Let the reference be a spin-$`j`$ coherent state, with $`j\in\{1/2,1,3/2,\ldots\}`$. The two inputs are up–down or down–up along the reference axis, with equal priors. At each arrival the apparatus acts on the reference and the current spin, uses only spin-zero auxiliary systems, and discards the current spin. Each instrument conserves total angular momentum. The baseline permits arbitrary classical memory and outcome-dependent control at the second arrival. The same reference must be returned on every outcome.

Write $`\delta=2P_{\rm correct}-1`$ for the bias of the binary guess and $`D`$ for the reference's average infidelity, including both input orders and all outcomes. In this model, for $`0\le\delta\le 1/2`$,

$$
\frac{\delta^2}{324j}\ \le\ D_{\rm stream}(j,\delta)\ \le\ \frac{\delta^2}{2j}.
$$

The constants are uniform in $`j`$. The [joint optimum](joint-frontier.md) instead has leading term $`\delta^4/(8j)`$ as $`\delta\to0`$.

## One arrival

Use the axis of the input reference as the quantization axis. Write $`|r_0\rangle=|j,j\rangle`$, $`|r_1\rangle=|j,j-1\rangle`$ and set

$$
c^2=\frac{1}{2j+1},\qquad d^2=\frac{2j}{2j+1}.
$$

The coupled representation of the reference and one spin has multiplicity one in the two sectors $`J=j+1/2`$ and $`J=j-1/2`$. At magnetic number $`j-1/2`$, the basis vectors of those sectors are

$$
|+\rangle=c|r_0,\downarrow\rangle+d|r_1,\uparrow\rangle,\qquad
|-\rangle=d|r_0,\downarrow\rangle-c|r_1,\uparrow\rangle.
$$

The state $`|r_0,\uparrow\rangle`$ is entirely in the plus sector. By angular-momentum conservation an instrument with a spin-zero pointer acts by scalar Kraus amplitudes on each sector. For record value $`y`$, let $`k_y^+`$ and $`k_y^-`$ be vectors of these amplitudes over any unresolved Kraus indices. Completeness means $`\sum_y\Vert k_y^\pm\Vert ^2=1`$. A classical random seed can be included in $`y`$. The sums also apply to continuous records by using integrals with respect to a common outcome measure.

For an up spin arriving at the top reference the first-record distribution is $`p_y=\Vert k_y^+\Vert ^2`$. For a down spin it is $`c^2p_y+d^2r_y`$ with $`r_y=\Vert k_y^-\Vert ^2`$. Once that down spin is discarded, the reference on each branch is a mixture of $`|r_0\rangle`$ and $`|r_1\rangle`$. Its unnormalized flip probability is

$$
\ell_y=c^2d^2\Vert k_y^+-k_y^-\Vert ^2.
$$

The same expression governs restoration from $`|r_1\rangle`$ by an up spin using the given instrument. The flip and restoration probabilities are equal because the two off-diagonal amplitudes between $`|r_0,\downarrow\rangle`$ and $`|r_1,\uparrow\rangle`$ are both $`cd(k_y^+-k_y^-)`$. Restoration averaged over the second record is thus at most $`4c^2d^2`$.

The variation distance between the first-record distributions for up and down satisfies

$$
\mathrm{TV}(p,c^2p+d^2r)
=\frac{d^2}{2}\sum_y |p_y-r_y|
\le d^2\left(\sum_y\Vert k_y^+-k_y^-\Vert ^2\right)^{1/2}.
$$

The inequality follows by bounding each difference of squared norms by the difference norm times the sum of the norms and applying Cauchy–Schwarz with the completeness constraints.

## Converse with classical memory

Let $`L_1=\sum_y\ell_y`$ be the total probability of a reference flip when the first spin is down. Let $`L_2`$ be the second-arrival flip probability when the first spin is up. In that order the reference stays in $`|r_0\rangle`$ after the first measurement, so $`L_2`$ is the average down-spin flip probability for the second instrument chosen from the first record. In the down–up order, the second spin can repair part of the first disturbance. Including this possibility gives

$$
2D\ge (1-4c^2d^2)L_1+L_2.
$$

For the record contrast, first replace the flipped component in the down–up order by $`|r_0\rangle`$ before the second interaction. This changes the joint record by at most $`L_1`$ in variation distance. Apply the one-arrival record bound to the first outcome, then to the second conditional distributions with the first-up law as the weight. Jensen's inequality bounds the latter by $`(d/c)\sqrt{L_2}`$. Every final decision on the full record therefore satisfies

$$
\delta\le (d/c)(\sqrt{L_1}+\sqrt{L_2})+L_1.
$$

For $`j\ge1`$, the factor $`1-4c^2d^2=((2j-1)/(2j+1))^2`$ is at least $`1/9`$. Hence $`L_1+L_2\le 18D`$. With $`d/c=\sqrt{2j}`$ and $`L_1\le\sqrt{L_1}`$, the record inequality yields $`\delta\le9\sqrt{2jD}`$.

### The spin-half reference

For $`j=1/2`$, a second interaction can restore a flipped reference with probability one. The tradeoff then follows by tracking the first outcome at which restoration is attempted. Here $`c^2=d^2=1/2`$. For each first outcome $`y`$, let $`g_y`$ be the second instrument's flip probability on a top reference and a down spin. The same $`g_y`$ is the restoration probability on a flipped reference and an up spin. The average disturbance is exactly

$$
2D=\sum_y[p_yg_y+\ell_y(1-g_y)]\ge\sum_y\min(p_y,\ell_y).
$$

Partition outcomes into $`A=\{y:\ell_y\le p_y\}`$ and $`B=\{y:\ell_y>p_y\}`$. Since $`\ell_y\le(\sqrt{p_y}+\sqrt{r_y})^2/4`$, every outcome in $`B`$ has $`r_y\ge\ell_y>p_y`$. By normalization,

$$
\sum_{y\in B}(\ell_y-p_y)
\le\sum_{y\in A}|p_y-r_y|
\le4\sqrt{\sum_{y\in A}\ell_y}
\le4\sqrt{2D}.
$$

The first-record variation distance is $`\frac14\sum_y|p_y-r_y|\le2\sqrt{2D}`$, because the variation from $`B`$ is balanced by signed differences in $`A`$. Also $`L_1\le2D+4\sqrt{2D}`$ and $`L_2\le2D`$. Using the first-record distance directly in the joint-record comparison gives $`\delta\le7\sqrt{2D}+2D\le9\sqrt{2D}`$. This yields the stated uniform lower bound, including $`j=1/2`$.

## Attaining the quadratic order

Measure only the first spin with a weak two-outcome sector measurement and let the second pass without an interaction. For outcomes $`s\in\{+1,-1\}`$, use the real plus- and minus-sector amplitudes

$$
k_s^+=\sqrt{\frac{1+sx}{2}},\qquad
k_s^-=\sqrt{\frac{1-sx}{2}},\qquad x=\delta/d^2.
$$

Guess up-first on $`s=+1`$ and down-first on $`s=-1`$. The attained bias is $`d^2x`$. Only the down-first input contributes to the average disturbance, giving

$$
D=c^2d^2(1-\sqrt{1-x^2})\le\frac{c^2}{d^2}\delta^2=\frac{\delta^2}{2j}.
$$

This implementation is valid for all $`0\le\delta\le d^2`$ and uses one binary scalar pointer. In particular it covers the common interval $`0\le\delta\le1/2`$.

## Retaining coherent spin-zero memory

Suppose the first signal spin still leaves after its interaction, but the apparatus can keep a spin-zero quantum memory. For $`j\ge1`$ the disturbance still has quadratic order. At $`j=1/2`$ one memory qubit suffices for quartic order.

To see the converse for $`j\ge1`$, purify all scalar processing and defer the pointer measurement. Unobserved scalar registers may also be retained for the converse. In each angular-momentum sector the first operation sends its scalar input to a unit vector, denoted $`v_+`$ or $`v_-`$. The up-first state has reference and pointer $`|r_0\rangle v_+`$. The down-first state, after tracing the signal spin, has unnormalized branches $`|r_0\rangle a`$ and $`|r_1\rangle b`$ with

$$
a=c^2v_++d^2v_-,\qquad b=cd(v_+-v_-),\qquad L_1=\Vert b\Vert ^2.
$$

The second invariant dilation restricts to pointer isometries $`W_+`$ and $`W_-`$ in the two sectors. The restoration amplitude on pointer input $`b`$ is $`cd(W_+-W_-)b`$, so the same disturbance lower bound holds with $`L_2=c^2d^2\Vert (W_+-W_-)v_+\Vert ^2`$.

To bound the contrast, compare the two final scalar states with the one obtained from an up spin at the second step on input $`|r_0\rangle v_+`$. For down-first, trace-distance contraction through the second step bounds the change by $`(d/c)\sqrt{L_1}+L_1/2`$. Indeed, $`\Vert a-v_+\Vert =(d/c)\sqrt{L_1}`$, $`\Vert a\Vert \le1`$, and the discarded branch has weight $`L_1`$. For up-first, the final scalar state for a down spin is a mixture with weights $`c^2,d^2`$ of the pure pointer states $`W_+v_+`$ and $`W_-v_+`$. Its distance to the comparison state is at most $`d^2\Vert (W_+-W_-)v_+\Vert =(d/c)\sqrt{L_2}`$. Thus the same quadratic lower bound for $`j\ge1`$ also holds for coherent scalar memory. One-spin readout still gives the upper bound.

For the spin-half exception, a single spin-zero qubit suffices. Choose $`v_+=|0\rangle`$, $`v_-=\cos\theta|0\rangle+\sin\theta|1\rangle`$ and choose $`W_+=I`$, $`W_-=Z`$. Up-first leaves the scalar pointer in $`|0\rangle`$ and returns the reference exactly. Down-first leaves the final pointer with diagonal entries $`(1+\cos^2\theta)/2`$ and $`\sin^2\theta/2`$ and off-diagonal entry $`\sin\theta(1+\cos\theta)/4`$. Its flipped-reference component has probability $`(1-\cos\theta)^2/4`$. The optimal binary measurement of the pointer attains

$$
\delta=\frac{|\sin\theta|}{4}\sqrt{4\sin^2\theta+(1+\cos\theta)^2},
\qquad
D=\frac{(1-\cos\theta)^2}{8}
=\frac{\delta^4}{2}+O(\delta^6).
$$

The $`j=1/2`$ joint lower bound applies because the scalar streaming circuit is also feasible with simultaneous access to the spins. Together the two results give optimal quartic order for the spin-half reference with coherent scalar memory. Auxiliary systems that can absorb angular momentum fall outside these streaming bounds.
