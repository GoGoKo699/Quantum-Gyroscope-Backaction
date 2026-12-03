# Worked example with a spin-half gyroscope

One spin-half gyroscope defines an unknown direction. Two further spin-half signals are supplied together, one aligned and one opposed. Their order is equally likely. Every round returns a binary guess and the same physical gyroscope. Choose coordinates in which the gyroscope starts up.

## Find the two ways to have total spin one half

Let $`s`$ be the state with probe singlet and up gyroscope. Let $`t`$ be the state with probe triplet coupled to total spin $`J=1/2`$ and magnetic number $`M=1/2`$. Choose its sign so that its overlap with up gyroscope and zero-magnetization triplet is positive. Let $`h`$ be the state with $`J=3/2`$ and $`M=1/2`$. In this basis, the two ordered inputs are

```math
|\psi_\pm\rangle
= \frac{\pm |s\rangle + a |t\rangle+b|h\rangle}{\sqrt 2},
\qquad a=\frac1{\sqrt3},\qquad b=\sqrt{\frac23}.
```

The common $`h`$ component gives equal probabilities for the two labels. In the $`J=1/2`$ multiplicity, the cross term between $`s`$ and $`t`$ carries the bias.

## Read the largest possible bias

Use a spin-zero two-state pointer with output operators

```math
K_+
= \frac1{4\sqrt2}
\begin{pmatrix}\sqrt{15}&\sqrt{15}\\1&1\end{pmatrix},
\qquad
K_-
= \frac1{4\sqrt2}
\begin{pmatrix}\sqrt{15}&-\sqrt{15}\\-1&1\end{pmatrix}.
```

These matrices act on $`(s,t)`$ and both operators multiply $`h`$ by $`1/\sqrt2`$. The two effects on $`(s,t)`$ sum to the identity. Their difference exchanges $`s`$ and $`t`$, so for the plus input the mean signed outcome is $`a`$, and for the minus input it is $`-a`$. Thus $`P_{\mathrm{correct}}=(1+1/\sqrt3)/2`$. The $`h`$ contribution is included in that probability.

## Calculate the returned gyroscope

The down-gyroscope component of $`t`$ has amplitude $`-b`$ and that of $`h`$ has amplitude $`a`$, both accompanied by two up probes. Write $`\alpha+\beta=\pi/2`$. In this instrument $`\sin\alpha=1/4`$ and $`\cos\beta=1/4`$. The flipped amplitude from the initial $`s`$ component contributes the first term below. The second is the residual from interference between the initial $`t`$ and $`h`$ components. The input sign cancels in the average over both labels.

```math
D
= \frac{b^2}{2}\big[\sin^2\!\alpha+a^2(1-\cos\beta)^2\big]
= \frac13\left[\frac1{16}+\frac13\frac9{16}\right]=\frac1{12}.
```

This realizes the endpoint $`\delta=1/\sqrt3`$ and averages over both guesses. It illustrates why the relative phase between the $`t`$ and $`h`$ paths matters to the returned reference, although the $`h`$ path has no information about the sign by itself. See the [joint frontier](../science/joint-frontier.md) for how to choose the two angles at other biases and why no allowed joint instrument can improve on the optimum.

## Lower the bias without discarding runs

For a direct comparison at a smaller bias, take $`\delta=1/4`$. Joint access permits $`\beta=\arcsin(\sqrt3/4)`$ and $`\alpha=0`$. This feasible choice gives $`D=(1-\sqrt{13}/4)^2/9\approx0.00108`$. Its remaining flip amplitude is proportional to $`1-\cos\beta`$, which is second order in the bias.

A simple streaming receiver probes only the first spin with effects $`(I\pm\lambda(\Pi_+-\Pi_-))/2`$ on the total-spin sectors and uses the square-root update. It discards the first spin, keeps its classical guess, and discards the second spin without coupling to it. At $`j=1/2`$, sector distinguishability gives $`\delta=\lambda/2`$. For $`\lambda=1/2`$, its disturbance is $`D=(1-\sqrt{3}/2)/4\approx0.0335`$. This calculation compares two explicit receivers. The asymptotic lower bound for all adaptive classical streaming receivers follows from the [streaming proof](../science/streaming.md).
