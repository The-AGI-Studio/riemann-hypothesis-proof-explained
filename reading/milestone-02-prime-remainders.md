# The prime remainder at two cutoffs

[Reading guide](README.md) · [25 steps](route.md) · [Evidence and limits](evidence.md)

Fix the original parameters $`P`$, hence the positive modulus $`q_0`$ and the odd
prime $`d`$ coprime to $`q_0`$. Fix a construction exponent $`0<\delta<1/100`$.
For a sufficiently large integer $`x`$, choose one admissible datum $`D`$ from the
field-and-level construction and keep its places, ranks, and levels throughout.
Write

```math
y=\log x,\quad u=\log x_1,\quad L=\log b,\quad a=xb,\quad
A=\#\Phi_a,\quad B=\#\Phi_b,\quad \phi=\varphi(q_0).
```

Here $`\Phi_a`$ is the class $`1`$ of places modulo $`q_0`$ and $`\Phi_b`$ is
the chosen sparse subset of the class $`-1`$. The construction gives $`A>0`$,
$`f=\phi A`$, $`A\le BL`$, and $`0<x<x_1\le a`$. In particular $`B>0`$.
Write $`\kappa=b=a/x`$ on $`\Phi_b`$ and $`\kappa=a/x_1`$ elsewhere.
The finite identities below hold for arbitrary admissible data. The
construction's explicit dependence on $`\delta`$ is used to obtain the
eventual rate. [Field, places and levels](milestone-02-field-places-levels.md)
· [Liu, Theorem 8.14](https://hexagonmath.org/pdf/2611.01236v1#page=33)

## Where the three remainders come from

Let $`\Lambda(n)=\log p`$ for $`n=p^j,\ j\ge1`$, and zero otherwise. Put
$`\lambda_q(n)=\Lambda(n)(1-\chi_K(n))\,\mathbf 1_{n\equiv 1\bmod q}`$,
where $`\chi_K(n)=(n/d)`$. For $`z>0`$ use the same normalization at
both cutoffs:

```math
R_q(z)=\sum_{1\le n\le z}\lambda_q(n)(1/n-1/z)
       -\frac{\log z}{\varphi(q)}-c_q,\qquad c_q=\Re G_q(1).
```

Here $`G_q`$ is Liu's mean of logarithmic derivatives, with the pole removed
as in Definition 4.1. Define $`S_q(z)=\sum_{1\le n\le a}\lambda_q(n)(a/n-a/z)_+`$.
When $`0<z\le a`$, the summands for $`n>z`$ vanish and the summand at an
integer $`n=z`$ is zero. Factoring out $`a>0`$ gives

```math
S_q(z)=a\big(R_q(z)+\log z/\varphi(q)+c_q\big).
```

[Liu, Definition 4.1](https://hexagonmath.org/pdf/2611.01236v1#page=15)

The finite size at argument $`t`$ and place $`\tau`$ is

```math
s_{\rm fin}(t,\tau)=\sum_{1\le n\le a}\lambda_1(n)
                     (t/n-\kappa(-n\tau))_+.
```

For a fixed $`n`$, start every place in $`\Phi_a`$ at weight $`a/x_1`$.
If $`-n\tau`$ lands in $`\Phi_b`$, its class is $`-1`$, which forces
$`n\equiv1\bmod q_0`$ when $`\tau`$ has class $`1`$. In the class-one
case, multiplication by the place element for $`-n`$ gives a bijection
on the place group and exactly $`B`$ places of $`\Phi_a`$ land in the
chosen subset $`\Phi_b`$. At each such place replace the $`a/x_1`$ term
by the $`a/x`$ term. Thus

```math
\sum_{\tau\in\Phi_a}s_{\rm fin}(a,\tau)=A S_1(x_1)
                       +B\big(S_{q_0}(x)-S_{q_0}(x_1)\big).
```

The two $`c_{q_0}`$ terms cancel. The terms left after removing the
remainders are $`a\{A(u+c_1)+B(y-u)/\phi\}`$.

The expected size per place in this sum is
$`s_{\rm main}=a\{\log a-f^{-1}\sum_{\tau\in\Phi}\log\kappa(\tau)+c_1\}`$.
The mean in this formula runs over all $`f`$ places. Its numerator is
$`f(\log a-u)-B(y-u)`$, so multiplying $`s_{\rm main}`$ by $`A`$
produces exactly $`a\{A(u+c_1)+B(y-u)/\phi\}`$. Subtracting yields

```math
\mathrm{rem}=a\{B[R_{q_0}(x)-R_{q_0}(x_1)]+A R_1(x_1)\}.
\tag{1}
```

This is a signed remainder. The two signs from the replacement of the
weight and the subtraction of the expected size matter independently.
[Liu, Lemma 9.1 and Proposition 9.2](https://hexagonmath.org/pdf/2611.01236v1#page=34)

## The pointwise cap and the main amount

For every place and $`0\le t\le a`$, $`\kappa\ge a/x_1`$ makes every
term with $`n\ge x_1`$ zero, including equality. The remaining kernel is
at most $`t/n`$. Since $`0\le\lambda_1(n)\le 2\Lambda(n)`$,

```math
0\le s_{\rm fin}(t,\tau)
\le 2t\sum_{n\le\lfloor x_1\rfloor}\frac{\Lambda(n)}n
\le 4tu\le tL.
\tag{2}
```

For the middle inequality put $`H=\lfloor x_1\rfloor\ge1`$.
For $`1\le n\le H`$, $`H/n\le2\lfloor H/n\rfloor`$, and
$`\sum_{n\le H}\Lambda(n)\lfloor H/n\rfloor=\log H!`$. Indeed,
each $`\log j`$ for $`1\le j\le H`$ is the sum of $`\Lambda(n)`$
over divisors $`n\mid j`$. Divide $`\log H!\le H\log H`$ by $`H`$
and use $`\log H\le u`$. The last comparison of (2) uses
$`4u\le 10^6u\le L`$. Grouping (2)'s supported sum by rational prime
sends $`2s_p(t,\tau)\log p`$ into the local gain. At $`p\ge x_1`$ each
positive power of $`p`$ has zero kernel, including $`p=x_1`$.
[Finite size and gain](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Size/Estimates.lean#L58-L127)

Let $`s_\infty(j)=\log(j!)+j\log(M/\Omega)`$ for nonnegative integers
$`j\le a`$. The datum supplies $`b^{20}\le M\le b^{22}`$ and
$`0<\Omega\le1`$, $`1/\Omega\le x^{13}\le b`$, so
$`20L\le\log(M/\Omega)\le23L`$. Since $`a=xb\le b^2`$,
$`0\le\log(j!)\le 2jL`$, also at $`j=0`$. Thus $`s_\infty(j)`$
lies in $`[20jL,25jL]`$. Subtract (2) at $`j=\kappa(\tau)`$.
The difference lies in $`[jL,25jL]`$, using a weaker lower bound
than $`19jL`$. Its sum $`H_{\rm dir}`$ over all places is in
$`[bA,25fbL]`$: the $`B`$ selected places alone contribute at least
$`bBL\ge bA`$, and all weights are at most $`b`$.

For $`k=r+1-m`$, $`r\ge x^5`$ and $`\sqrt x\le m\le 2\sqrt x`$
give $`k\ge x^5/2`$ at the admissible lower scale $`x\ge e^{10^{14}}`$.
Also $`\phi\le C_0\le y/10^{14}\le\sqrt x/2`$, since
$`10^{12}C_0\le\log L\le y/100`$ and $`e^{y/2}\ge y/2`$.
Consequently $`mk\ge x^5\phi`$. The main amount $`H_{\rm main}=mkH_{\rm dir}`$
obeys

```math
H_{\rm main}\ge mk\,bA\ge x^5\phi bA=x^4fa.
\tag{3}
```

[Period size](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Data/Sizes.lean#L209-L227)
· [Direction and main amount](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/PrimeSums.lean#L231-L295)

## How the lift comparison gives a one-sided bound

The upper size estimate groups the gain by rational prime. Its common
expression contains $`H_{\rm main}-m\,\mathrm{rem}`$.
The lower estimate for integral forms contains $`H_{\rm main}`$
with the same normalization. In the comparison, if $`h`$ is the
number of independent short forms chosen and $`D_{\rm tar}`$ is the target
dimension, $`h\le D_{\rm tar}`$ is multiplied by the nonnegative
$`H_{\rm main}+faL^4`$. This is where (3) is used. The extraction of
the arithmetic remainder then uses the resulting comparison
$`m\,\mathrm{rem}\le faL^5`$ on this same datum as an input.
[Short forms](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/ShortAndEnough.lean#L247-L257)
· [Liu, Theorem 9.4](https://hexagonmath.org/pdf/2611.01236v1#page=36)

Solve (1) by dividing by $`aB>0`$. The term $`R_{q_0}(x_1)`$ has
coefficient $`+1`$, while $`R_1(x_1)`$ has coefficient $`-A/B`$.
The main-inequality contribution after division is at most
$`\phi(A/B)L^5/m`$, which is at most $`\phi L^6/m`$. Replacing the two
signed contributions at $`x_1`$ by upper bounds gives

```math
R_{q_0}(x)\le \phi L^6/m+|R_{q_0}(x_1)|+L\,|R_1(x_1)|.
\tag{4}
```

For example, with $`a=7,\ A=4,\ B=2`$ and formal remainder values
$`(R_{q_0}(x),R_{q_0}(x_1),R_1(x_1))=(3,-2,-1)`$,
(1) gives $`\mathrm{rem}=42`$. Signed extraction gives $`3-2+2=3`$.
The numbers illustrate (1) and its inverse. The proof uses the single
symbolic admissible datum fixed above. [Liu, Proposition 9.5](https://hexagonmath.org/pdf/2611.01236v1#page=37)

## Applying the analytic estimate at the larger cutoff

Choose an integer $`J\ge24/\delta`$ after fixing $`\delta`$. Liu's
Theorem 6.6 gives $`|R_q(z)|\le(\log z)^{-J}`$ for all sufficiently
large real $`z`$ with $`q,d,J`$ fixed and $`q`$ coprime to the odd prime
$`d`$. Apply it with $`q=q_0`$ and with $`q=1`$, at the same $`z=x_1`$
from $`D`$. One threshold is the larger of the two thresholds. The
bound $`u\ge x^{\delta/6}-1`$ gives $`u\ge x^{\delta/12}`$ when
$`x^{\delta/12}\ge2`$, since $`v^2-1\ge v`$ for $`v\ge2`$.
Both analytic errors are thus at most $`u^{-J}\le x^{-2}`$ eventually.
For a finite check, take $`\delta=1/120,\ J=2880,\ \log x=10^6`$.
The larger-cutoff certificate gives log bound $`-2\cdot10^6`$.
At $`z=x`$, the certificate has log $`-2880\log 10^6>-2880\cdot14`$,
which exceeds $`-2\cdot10^6`$. This compares the certificates.
[Liu, Theorem 6.6](https://hexagonmath.org/pdf/2611.01236v1#page=23)

The construction also gives $`L\le x^\delta+1\le2x^\delta`$ and
$`m\ge\sqrt x`$. Insert these bounds in (4):

```math
R_{q_0}(x)\le64\phi x^{-1/2+6\delta}+x^{-2}+2x^{\delta-2}
            \le(64\phi+3)x^{-1/2+6\delta}.
\tag{5}
```

The coefficient $`64`$ comes from $`2^6`$. The exponents of the two
analytic errors are at most $`-1/2+6\delta`$. The construction supplies
such a datum at every sufficiently large integer $`x`$. This gives an
eventual upper bound at integers with $`\phi`$ fixed.

For a real cutoff $`Y\ge2`$, the difference
$`R_{q_0}(Y)-R_{q_0}(\lfloor Y\rfloor)`$ is at most $`26/Y`$.
This follows by integrating the centered prime sum in Liu's Lemma 6.1,
where the integrand in absolute value is at most $`13/t`$, and
using $`Y-\lfloor Y\rfloor<1`$ and $`\lfloor Y\rfloor\ge Y/2`$.
Writing $`\beta=-1/2+6\delta\in[-1,0]`$, we have
$`\lfloor Y\rfloor^\beta\le 2Y^\beta`$ and $`Y^{-1}\le Y^\beta`$.
The constant in the real estimate is therefore $`128\phi+32`$.
Given a desired exponent loss $`\varepsilon>0`$, choose
$`\delta=\min(1/200,\varepsilon/7)`$. Eventually $`Y^\delta\ge128\phi+32`$,
so $`R_{q_0}(Y)\le Y^{-1/2+7\delta}\le Y^{-1/2+\varepsilon}`$.
This upper bound is the arithmetic input to the one-sided zero criterion.
The construction, the lift comparison and the fixed-modulus analytic
estimate enter as the named premises above.
[Liu, Corollary 6.2](https://hexagonmath.org/pdf/2611.01236v1#page=22)
· [Liu, Theorem 9.6](https://hexagonmath.org/pdf/2611.01236v1#page=37)
· [One-sided zero criterion](one-sided-zero-criterion.md)
