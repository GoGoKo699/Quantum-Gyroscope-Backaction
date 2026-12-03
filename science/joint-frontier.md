# Joint readout and the exact disturbance frontier

The [model](model.md) supplies a spin-$`j`$ reference and two antiparallel spin-half probes. The probes have equal prior probabilities for their two orders. The apparatus conserves total angular momentum, uses spin-zero pointers, discards both probes after readout, and returns the original reference register. Let $`\delta=2P_{\rm correct}-1`$ and denote the average return infidelity by $`D`$.

Define $`a=\sqrt{j/(j+1)}`$, $`b=1/\sqrt{j+1}`$, and $`\phi=\arcsin(\delta/a)`$. For every $`j\in\{1/2,1,3/2,\ldots\}`$, the achievable bias range is $`0\le\delta\le a`$ and the optimum is

```math
D_{\rm joint}(j,\delta)=\frac{b^2}{2}\min_{0\le\beta\le\phi}
\left[\sin^2(\phi-\beta)+a^2(1-\cos\beta)^2\right].
```

At zero bias the probes can be discarded without an interaction. At the maximum bias $`a`$, the optimum is $`j/[2(j+1)(2j+1)]`$. At weak bias, uniformly over the allowed spins,

```math
D_{\rm joint}(j,\delta)=\frac{\delta^4}{8j}+O\!\left(\frac{\delta^6}{j}\right).
```

## The three states in the input magnetic subspace

By rotational invariance, use the reference axis as the calculation's $`z`$ axis. Let $`|0,0\rangle`$ be the probe singlet, and let $`|1,m\rangle`$ be its triplet states. The singlet convention is $`|0,0\rangle=(|\uparrow\downarrow\rangle-|\downarrow\uparrow\rangle)/\sqrt{2}`$. The input lives in the total magnetic subspace $`M=j`$. Write

```math
|s\rangle=|j,j\rangle|0,0\rangle,\qquad
|A\rangle=|j,j\rangle|1,0\rangle,\qquad
|B\rangle=|j,j-1\rangle|1,1\rangle.
```

The triplet-coupled states of total spin $`j`$ and $`j+1`$, respectively, are

```math
|t\rangle=a|A\rangle-b|B\rangle,\qquad
|h\rangle=b|A\rangle+a|B\rangle.
```

The total raising operator annihilates $`|t\rangle`$. Its action on $`|A\rangle`$ and $`|B\rangle`$ produces the same highest-weight vector with coefficients $`\sqrt{2}`$ and $`\sqrt{2j}`$. The orthogonal combination $`|h\rangle`$ is obtained by lowering that vector. This fixes both coefficients and their relative sign. The two input states are $`(|s\rangle+a|t\rangle+b|h\rangle)/\sqrt{2}`$ and $`(-|s\rangle+a|t\rangle+b|h\rangle)/\sqrt{2}`$. Only the component along $`|B\rangle`$ contributes to reference infidelity after the probes are discarded.

## Converse for all joint instruments in the model

Refine each observed outcome into Kraus indices $`r`$, attaching the same binary guess $`y_r\in\{+1,-1\}`$ to every index of a given outcome. With a spin-zero pointer, each Kraus map commutes with total rotations. Let $`K_r`$ be its matrix on the total-spin-$`j`$ multiplicity ordered as $`(s,t)`$, and $`\lambda_r`$ its scalar on total spin $`j+1`$. In the fixed $`M=j`$ subspace there are no other sectors. Trace preservation gives

```math
\sum_r K_r^\dagger K_r=I_2,\qquad \sum_r|\lambda_r|^2=1.
```

Set $`u^2=\sum_r|(K_r)_{ts}|^2`$ and $`v^2=\sum_r|(K_r)_{tt}|^2`$. Interference between the two columns of $`K_r`$ supplies the entire success bias.

```math
\frac{\delta}{a}=\mathrm{Re}\sum_r y_r
\left[\overline{(K_r)_{ss}}(K_r)_{st}+\overline{(K_r)_{ts}}(K_r)_{tt}\right]
\le \sqrt{(1-u^2)(1-v^2)}+uv.
```

The two terms are bounded by Cauchy–Schwarz on the two output rows. Their sum is at most one, so $`\delta\le a`$. This argument permits complex instruments, any number of outcomes, and arbitrary assignment of guesses to those outcomes.

For each Kraus index the two inputs give loss amplitudes $`b[\mp(K_r)_{ts}+a(\lambda_r-(K_r)_{tt})]/\sqrt{2}`$ on $`|B\rangle`$. In the average squared modulus the terms odd in the sign cancel. The reverse triangle inequality and the unit norm of the vector $`(\lambda_r)_r`$ give

```math
D=\frac{b^2}{2}\left[u^2+a^2\sum_r|\lambda_r-(K_r)_{tt}|^2\right]
\ge\frac{b^2}{2}\left[u^2+a^2(1-v)^2\right].
```

Write $`u=\sin\alpha`$ and $`v=\cos\beta`$ for angles in $`[0,\pi/2]`$. The bias condition becomes $`\sin(\alpha+\beta)\ge\sin\phi`$. For fixed $`\beta\le\phi`$ the smallest feasible $`\alpha`$ is $`\phi-\beta`$. For $`\beta>\phi`$ the smallest is zero, and its loss term is at least the one at $`\beta=\phi`$. Thus every instrument obeys the displayed frontier lower bound.

## An attaining two-outcome instrument

Choose a minimizing $`\beta`$ and put $`\alpha=\phi-\beta`$. Use binary Kraus matrices on total spin $`j`$ given by

```math
K_+=\frac1{\sqrt{2}}
\begin{pmatrix}\cos\alpha&\sin\beta\\\sin\alpha&\cos\beta\end{pmatrix},
\qquad K_-=Z_0K_+Z_0,\qquad Z_0=\mathrm{diag}(-1,1).
```

Use scalar amplitudes $`\lambda_+=\lambda_-=1/\sqrt{2}`$ on the total-spin-$`j+1`$ sector, and the same scalars on total spin $`j-1`$ when present. The latter sector has no input support and the extension makes the maps trace preserving over the full register. In the total-spin-$`j`$ sector, the diagonal elements of $`K_+^\dagger K_++K_-^\dagger K_-`$ are one and the off-diagonal elements cancel. Assign guess $`+1`$ to $`K_+`$ and $`-1`$ to $`K_-`$. The bias is $`a\sin(\alpha+\beta)=\delta`$, and the reverse triangle bound is saturated because $`((K_r)_{tt})_r=\cos\beta (\lambda_r)_r`$. This attains the frontier with one binary spin-zero pointer.

## Endpoint and small-bias expansion

At $`\phi=\pi/2`$, setting $`v=\cos\beta`$ reduces the objective to $`v^2+a^2(1-v)^2`$, minimized at $`v=a^2/(1+a^2)`$. For small positive $`\phi`$, the objective derivative with respect to $`\beta`$ is negative at zero and positive at $`\phi`$, so a minimizer is interior. Its stationarity condition is

```math
\sin(2\alpha)=2a^2(1-\cos\beta)\sin\beta.
```

Since $`\alpha,\beta\le\phi`$, this gives $`\alpha=O(\phi^3)`$, $`\beta=\phi+O(\phi^3)`$, and the minimum is $`(a^2/4)\phi^4+O(\phi^6)`$. Substituting $`\phi=\arcsin(\delta/a)`$ yields the stated coefficient. The remainder is uniform because $`a^2\ge1/3`$ for every allowed $`j`$ and $`b^2=1/(j+1)`$.

The [implementation account](implementation.md) gives an angular-momentum-conserving dilation and describes the physical resource assumptions. The [finite checks](../verification/) reconstruct the relevant spin sectors and compare the direct instrument infidelities with the scalar formula.
