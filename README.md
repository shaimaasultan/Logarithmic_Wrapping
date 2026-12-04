# Logarithmic Wrapping

**Reciprocal Maps from Complex Powers and Logarithmic Wrapping**

**Author:** shaimaa said soltan

**Written and reviewed by GPT**

This expository paper studies how complex powers encode a positive magnitude as a logarithmic angle, wrap that angle to one turn, and convert the selected angle back into a positive real number. It derives exact formulas for the wrap intervals, multiplicative periodicity, even/odd exponential inputs, and recovery of the original reciprocal.

[Read the paper (PDF)](reciprocal_wrapping_shaimaa_said_soltan.pdf) · [LaTeX source](reciprocal_wrapping_shaimaa_said_soltan.tex)

## The construction

For a positive real input $`S`$, define

```math
F(S)=\left[\cos\left(\ln\frac1S\right)+i\sin\left(\ln\frac1S\right)\right]^{-i}.
```

All complex powers use

```math
z^w=\exp(w\mathrm{Log}z),\qquad
\mathrm{Log}z=\ln|z|+i\mathrm{Arg}z,
\qquad \mathrm{Arg}z\in(-\pi,\pi].
```

In particular, $`\mathrm{Arg}(-1)=\pi`$. This convention fixes the values at the wrap thresholds.

## Exact formula

Let

```math
N(S)=\left\lfloor\frac{\ln S+\pi}{2\pi}\right\rfloor.
```

Then

```math
\boxed{F(S)=\exp\left(2\pi N(S)-\ln S\right)
=\frac{e^{2\pi N(S)}}{S}},\qquad e^{-\pi}\lt F(S)\le e^\pi.
```

For every integer $`n`$,

```math
e^{(2n-1)\pi}\le S\lt e^{(2n+1)\pi}
\quad\Longrightarrow\quad F(S)=\frac{e^{2\pi n}}{S}.
```

Thus $`F(S)=1/S`$ exactly on $`e^{-\pi}\le S\lt e^\pi`$. Further wraps occur at every odd logarithmic threshold. For $`S\ge1`$:

```math
F(S)=\begin{cases}
1/S,&1\le S\lt e^\pi,\\[2pt]
e^{2\pi}/S,&e^\pi\le S\lt e^{3\pi},\\[2pt]
e^{4\pi}/S,&e^{3\pi}\le S\lt e^{5\pi},\\[2pt]
\vdots&
\end{cases}
```

## Periodicity and even/odd inputs

For every integer $`m`$,

```math
F(Se^{2\pi m})=F(S).
```

The function is periodic in $`\ln S`$, with period $`2\pi`$. For integer $`n`$,

```math
F(e^{n\pi})=\begin{cases}1,&n\text{ even},\\e^\pi,&n\text{ odd}.\end{cases}
```

For odd exponential inputs with a coefficient $`k\ge1`$,

```math
F\left(ke^{(2m+1)\pi}\right)=\begin{cases}
e^\pi/k,&1\le k\lt e^{2\pi},\\[2pt]
e^{3\pi}/k,&e^{2\pi}\le k\lt e^{4\pi},\\[2pt]
e^{5\pi}/k,&e^{4\pi}\le k\lt e^{6\pi},\\[2pt]
\vdots&
\end{cases}
```

## Equivalent equations using $`(-1)^i`$

With the same argument convention, define the positive real constant

```math
q=(-1)^i=e^{-\pi}\approx0.0432139182638.
```

The exact formula becomes

```math
\boxed{F(S)=\frac{q^{-2N(S)}}{S}},\qquad
N(S)=\left\lfloor\frac{1-\ln S/\ln q}{2}\right\rfloor.
```

The corresponding intervals and periodicity are

```math
q^{1-2n}\le S\lt q^{-1-2n}
\quad\Longrightarrow\quad F(S)=\frac{q^{-2n}}{S},
\qquad F(Sq^{2m})=F(S).
```

The even/odd pattern is

```math
F(q^{-n})=\begin{cases}1,&n\text{ even},\\q^{-1},&n\text{ odd}.\end{cases}
```

Here $`q`$ is evaluated first as the selected positive real value; its real powers use the ordinary real logarithm. The paper provides the full coefficient formulas in this notation.

## Modular-angle roots and the square-root-of-two form

For a positive integer $`n`$, all $`n`$ roots of $`-1`$ are

```math
z_k=\cos\left(\frac{\pi+2\pi k}{n}\right)
 +i\sin\left(\frac{\pi+2\pi k}{n}\right),
\qquad k=0,\ldots,n-1,\qquad z_k^n=-1.
```

Writing $`\eta_n=\exp(i\pi/n)`$ and $`\omega_n=\exp(2\pi i/n)`$, we have $`z_k=\eta_n\omega_n^k`$. Multiplying by $`\omega_n`$ moves to the next root; after $`n`$ steps the cycle returns to its starting point modulo $`2\pi`$. For cube roots of $`-1`$, the angles cycle through $`60^\circ,180^\circ,300^\circ,60^\circ`$.

Define the fixed unit-circle point

```math
a=\frac{1+i}{\sqrt2}=\cos\frac\pi4+i\sin\frac\pi4,
\qquad \mathrm{Log}a=\frac{i\pi}{4}.
```

It gives both the exponential constants and the modular roots:

```math
\boxed{e=a^{-4i/\pi},\qquad q=(-1)^i=a^{4i}},
\qquad e^r=a^{-4ri/\pi}\quad(r\in\mathbb{R}).
```

```math
\eta_n=a^{4/n},\qquad\omega_n=a^{8/n},
\qquad z_k=a^{4(2k+1)/n}.
```

The wrapping and reciprocal-recovery equations become

```math
\boxed{F(S)=\frac{a^{-8iN(S)}}{S},\qquad
\frac1S=F(S)a^{8iN(S)}}.
```

For example,

```math
F(24)=\frac{a^{-8i}}{24},\qquad
F(24a^{-44i})=\frac{a^{-4i}}{24}.
```

Each power of $`a`$ is evaluated directly using its declared principal logarithm. The identity for $`e`$ has exponent $`-4i/\pi`$; the exponent $`4i/(3\pi)`$ instead gives $`e^{-1/3}`$. Combining nested principal powers without tracking the logarithm branch is not a valid general simplification.

## The second square-root-of-two base

The same equations can use

```math
b=\frac{-1+i}{\sqrt2}
 =\cos\frac{3\pi}{4}+i\sin\frac{3\pi}{4},
\qquad \mathrm{Log}b=\frac{3\pi i}{4}.
```

Direct evaluation gives

```math
e=b^{-4i/(3\pi)},\qquad q=(-1)^i=b^{4i/3},
\qquad b^{4i/(3\pi)}=e^{-1}.
```

In particular, all these forms represent the same roots:

```math
z_k=\cos\left(\frac{\pi+2\pi k}{n}\right)
 +i\sin\left(\frac{\pi+2\pi k}{n}\right)
 =a^{4(2k+1)/n}=b^{4(2k+1)/(3n)},
\qquad k=0,\ldots,n-1.
```

The exponent of $`b`$ scales its angle $`3\pi/4`$ to $`(\pi+2\pi k)/n`$. Its wrapping formulas are

```math
F(S)=\frac{b^{-8iN(S)/3}}{S},\qquad
\frac1S=F(S)b^{8iN(S)/3}.
```

## Taking additional roots with exponent 1/r

For a positive integer $`r`$, **all** $`r`$th roots of $`z_k`$ are

```math
w_{k,j}=\cos\left(\frac{\pi+2\pi k+2\pi nj}{nr}\right)
 +i\sin\left(\frac{\pi+2\pi k+2\pi nj}{nr}\right),
\qquad j=0,\ldots,r-1.
```

```math
w_{k,j}=a^{4(2k+1+2nj)/(nr)}
       =b^{4(2k+1+2nj)/(3nr)},
\qquad w_{k,j}^{r}=z_k,\qquad w_{k,j}^{nr}=-1.
```

As $`k=0,\ldots,n-1`$ and $`j=0,\ldots,r-1`$ vary, these are exactly the $`nr`$ distinct roots of $`-1`$.

For the **principal** value $`z_k^{1/r}`$, wrap the angle into $`(-\pi,\pi]`$ first, then divide by $`r`$. If $`\theta_k=(\pi+2\pi k)/n`$ and $`W`$ denotes this angle wrapping, then

```math
z_k^{1/r}=\exp\left(\frac{iW(\theta_k)}{r}\right).
```

Equivalently, define

```math
h_k=\begin{cases}
0,&2k+1\le n,\\[2pt]
1,&2k+1\gt n.
\end{cases}
```

Then

```math
z_k^{1/r}=a^{4(2k+1-2nh_k)/(nr)}
         =b^{4(2k+1-2nh_k)/(3nr)}.
```

For example, when $`n=3,k=2,r=2`$, the displayed angle $`5\pi/3`$ wraps to $`-\pi/3`$. The principal square root has angle $`-\pi/6`$ and equals $`b^{-2/9}`$; dividing the unwrapped angle by two instead gives the other square root, with angle $`5\pi/6`$.

## Odd numerators and primes

Taking both square roots of each of the three cube roots of $`-1`$ produces the six roots

```math
w_\ell=\exp\left(\frac{i(2\ell+1)\pi}{6}\right),
\qquad\ell=0,\ldots,5,\qquad w_\ell^6=-1.
```

For every integer $`t`$ and positive integer $`M`$,

```math
\left[\exp\left(\frac{it\pi}{M}\right)\right]^M
=e^{it\pi}=(-1)^t.
```

Therefore, for **every odd prime** $`p`$,

```math
\left[\cos\left(\frac{p\pi}{6}\right)
 +i\sin\left(\frac{p\pi}{6}\right)\right]^6=-1.
```

This holds for every odd integer, including composites such as 9 and 15. The prime $`2`$ is the exception: the corresponding sixth power equals $`1`$. The value depends only on the numerator modulo $`12`$, so larger odd numerators repeat the same six roots; primality is not required.

### Explicit modular forms of the six-root cycle

Extending $`w_\ell`$ to every integer $`\ell`$ gives

```math
\begin{aligned}
w_{\ell+6}=w_\ell
&=\exp\left(\frac{i\pi}{6}\bigl((2\ell+1)\bmod12\bigr)\right)\\[2pt]
&=\exp\left(\frac{i\pi}{6}\bigl(2(\ell\bmod6)+1\bigr)\right).
\end{aligned}
```

Here modulo means the nonnegative remainder, including for negative indices. The two forms agree because

```math
(2\ell+1)\bmod12=2(\ell\bmod6)+1.
```

The **numerator wraps modulo 12**, while the **index wraps modulo 6**. For $`\ell=6`$,

```math
w_6=e^{13\pi i/6}=e^{\pi i/6}=w_0
=\frac{\sqrt3}{2}+\frac{i}{2}.
```

### Prime indices: the two cases modulo 6

Every prime index $`\ell\gt3`$ is congruent to **1 or 5 modulo 6**. Composites can also have these residues; the condition alone does not establish primality. The primes 2 and 3 are separate cases. Primality of the index $`\ell`$ differs from primality of the numerator $`2\ell+1`$: for example, $`\ell=7`$ gives numerator 15.

For any index in these two residue classes,

```math
w_\ell=\begin{cases}
\cos(\pi/2)+i\sin(\pi/2)=i,&\ell\equiv1\pmod6,\\[4pt]
\cos(11\pi/6)+i\sin(11\pi/6)=\sqrt3/2-i/2,&\ell\equiv5\pmod6.
\end{cases}
```

Define a common base

```math
a_- =\frac{1-i}{\sqrt2},\qquad \mathrm{Log}a_-=-\frac{i\pi}{4},
\qquad e=a_-^{4i/\pi}.
```

Then the two values are

```math
w_\ell=\begin{cases}
a_-^{-2}=i,&\ell\equiv1\pmod6,\\[3pt]
a_-^{2/3}=\sqrt3/2-i/2,&\ell\equiv5\pmod6.
\end{cases}
```

Each recovers $`e`$ using its principal logarithm:

```math
\begin{aligned}
[\cos(\pi/2)+i\sin(\pi/2)]^{-2i/\pi}
 &=e,&&\ell\equiv1\pmod6,\\[4pt]
[\cos(11\pi/6)+i\sin(11\pi/6)]^{6i/\pi}
 &=e,&&\ell\equiv5\pmod6.
\end{aligned}
```

In the second case, the principal logarithm uses $`-\pi/6`$, the wrapped form of $`11\pi/6`$. Both formulas hold for composites in the same residue classes as well as for primes greater than 3.

## The intermediate -1-i and the third base

The raw value $`d=-1-i`$ has magnitude $`\sqrt2`$. Its unit-circle form is

```math
c=\frac{-1-i}{\sqrt2}
 =\cos\left(-\frac{3\pi}{4}\right)+i\sin\left(-\frac{3\pi}{4}\right),
\qquad \mathrm{Log}c=-\frac{3\pi i}{4}.
```

The angle $`5\pi/4`$ describes the same point, but its principal angle is $`-3\pi/4`$. The three bases satisfy

```math
b=a^3,\qquad c=\overline b=b^{-1}=-a=a^5=a^{-3},
\qquad \mathrm{Log}b=3\mathrm{Log}a,\qquad
\mathrm{Log}c=-3\mathrm{Log}a.
```

This extends the relation between the paper's equations (34) and (39):

```math
e^{2\pi N(S)}=a^{-8iN(S)}=b^{-8iN(S)/3}=c^{8iN(S)/3}.
```

```math
F(S)=\frac{a^{-8iN(S)}}{S}
    =\frac{b^{-8iN(S)/3}}{S}
    =\frac{c^{8iN(S)/3}}{S},
\qquad \frac1S=F(S)c^{-8iN(S)/3}.
```

The opposite sign of the principal angle reverses the corresponding exponents:

```math
e=c^{4i/(3\pi)},\qquad q=(-1)^i=c^{-4i/3},
\qquad z_k=c^{-4(2k+1)/(3n)}.
```

```math
w_{k,j}=c^{-4(2k+1+2nj)/(3nr)},\qquad
z_k^{1/r}=c^{-4(2k+1-2nh_k)/(3nr)}.
```

All index ranges and the principal-root correction $`h_k`$ are as above. Although $`c=a^5`$, its principal logarithm is $`-3\mathrm{Log}a`$, so arbitrary principal powers obey $`c^v=a^{-3v}`$, rather than $`a^{5v}`$.

To use the unnormalized value directly, retain its full logarithm:

```math
L=\mathrm{Log}(-1-i)=\frac{\ln2}{2}-\frac{3\pi i}{4},\qquad
e^t=(-1-i)^{t/L}\quad(t\in\mathbb{R}),
\qquad F(S)=\frac{(-1-i)^{2\pi N(S)/L}}{S}.
```

The real part $`\ln2/2`$ matters: the simple imaginary exponents for $`c`$ apply to the normalized base.

### Both residue cases from the same pi/6 point

For this comparison, denote the normalized base $`(1-i)/\sqrt2`$ by $`d_-=a_-`$, keeping $`d=-1-i`$ for the raw intermediate. Then

```math
d_- =\frac{1-i}{\sqrt2},\qquad
c=\frac{-1-i}{\sqrt2}=d_-^3,\qquad\theta=\frac{\pi}{6}.
```

Both cases come from the common point

```math
u=\cos\theta+i\sin\theta=d_-^{-2/3}=c^{-2/9}.
```

```math
w_\ell=\begin{cases}
\cos(3\theta)+i\sin(3\theta)=d_-^{-2}=c^{-2/3}=i,
 &\ell\equiv1\pmod6,\\[4pt]
\cos\theta-i\sin\theta=d_-^{2/3}=c^{2/9}=\sqrt3/2-i/2,
 &\ell\equiv5\pmod6.
\end{cases}
```

Equivalently,

```math
w_\ell=\begin{cases}
u^3,&\ell\equiv1\pmod6,\\[2pt]
u^{-1},&\ell\equiv5\pmod6.
\end{cases}
```

The first case also follows from the principal-root formula with $`n=3,r=2,k=1,h_k=0`$:

```math
c^{-4(2k+1-2nh_k)/(3nr)}=c^{-2/3}
=\cos(3\pi/6)+i\sin(3\pi/6)=i.
```

The common point and both bases recover the same constant:

```math
e=d_-^{4i/\pi}=c^{4i/(3\pi)}=u^{-6i/\pi},\qquad
(u^3)^{-2i/\pi}=e,\qquad (u^{-1})^{6i/\pi}=e.
```

Among the two classes containing primes greater than 3, **class 1 modulo 6 uses three times the reference angle**, and **class 5 modulo 6 uses its negative**.

All six classes use the same reference point $`u=\cos(\pi/6)+i\sin(\pi/6)`$:

| $`\ell\bmod6`$ | Angle modulo $`2\pi`$ | Principal angle | Using $`u`$ |
| ---: | --- | --- | --- |
| 0 | $`\pi/6`$ | $`\pi/6`$ | $`u`$ |
| 1 | $`3\pi/6=\pi/2`$ | $`\pi/2`$ | $`u^3`$ |
| 2 | $`5\pi/6`$ | $`5\pi/6`$ | $`u^5`$ |
| 3 | $`7\pi/6`$ | $`-5\pi/6`$ | $`u^{-5}`$ |
| 4 | $`9\pi/6=3\pi/2`$ | $`-\pi/2`$ | $`u^{-3}`$ |
| 5 | $`11\pi/6`$ | $`-\pi/6`$ | $`u^{-1}`$ |

If $`s=\ell\bmod6`$, then $`w_\ell=u^{2s+1}`$. The signed exponents $`m_s=1,3,5,-5,-3,-1`$ for residues $`s=0,1,2,3,4,5`$ give the equivalent base formulas

```math
w_\ell=\cos(m_s\pi/6)+i\sin(m_s\pi/6)
=u^{m_s}=d_-^{-2m_s/3}=c^{-2m_s/9}.
```

The reference angle is $`\pi/6`$, while **each step between consecutive classes adds $`\pi/3`$**: $`w_{\ell+1}=u^2w_\ell`$. The cycle closes after six steps.

All displayed complex powers use the selected principal logarithms.

### Cubing the cycle detects parity

For every integer index $`\ell`$,

```math
w_\ell^3=\exp\left(\frac{i(2\ell+1)\pi}{2}\right)
=i(-1)^\ell
=\begin{cases}-i,&\ell\text{ odd},\\[2pt]
i,&\ell\text{ even}.
\end{cases}
```

Thus every odd prime index selects a cube root of $`-i`$. The same is true for every odd composite index, including 9 and 25: this property distinguishes parity, not primality. The even prime index 2 gives $`w_2^3=i`$. The three cube roots of $`-i`$ are $`w_1,w_3,w_5`$; primes greater than 3 select only the first and last residue classes, while the prime index 3 selects $`w_3`$.

The two previously selected values are

```math
A=c^{-2/3}=w_1=i,\qquad B=d_-^{2/3}=w_5=e^{-i\pi/6},
\qquad A^3=B^3=-i.
```

They are two cube roots of the same number, but **are not reciprocals**:

```math
AB=e^{i\pi/3}\ne1,\qquad A=B^{-3},\qquad
B^{-1}=u=d_-^{-2/3}=c^{-2/9}.
```

More generally, $`w_\ell^{-1}=w_{5-\ell}`$, with indices reduced modulo 6. Inversion exchanges the odd and even residue indices.

## Combining the six-class cycle with input scaling

For an initial angle $`\theta`$ and a positive scale $`k`$, scale the positive input **inside the logarithm**:

```math
S_\theta(k)=ke^{-\theta},\qquad
Z_\theta(k)=\exp(i(\theta-\ln k)),\qquad |Z_\theta(k)|=1.
```

The principal $`(-i)`$-power gives a positive output:

```math
G(k;\theta)=Z_\theta(k)^{-i}
=F(ke^{-\theta})
=\frac{e^{\theta+2\pi N(k;\theta)}}{k},\qquad
N(k;\theta)=\left\lfloor\frac{\ln k-\theta+\pi}{2\pi}\right\rfloor.
```

For the six classes, substitute

```math
\theta_\ell=\frac\pi6\bigl(2(\ell\bmod6)+1\bigr),\qquad
G_\ell(k):=G(k;\theta_\ell),\qquad
N_\ell(k):=N(k;\theta_\ell).
```

Then $`Z_{\theta_\ell}(k)=w_\ell k^{-i}`$ and

```math
G_\ell(k)=\frac{e^{\theta_\ell+2\pi N_\ell(k)}}{k},\qquad
N_\ell(k)=\left\lfloor\frac{\ln k-\theta_\ell+\pi}{2\pi}\right\rfloor.
```

At scale 1, the complex point is $`w_\ell`$; after the $`(-i)`$-power, the positive output is $`w_\ell^{-i}`$. Scaling this input differs from multiplying the complex point's magnitude by $`k`$.

The complete wrap rule is

```math
e^{\theta+(2m-1)\pi}\le k\lt e^{\theta+(2m+1)\pi}
\quad\Longrightarrow\quad
G(k;\theta)=\frac{e^{\theta+2\pi m}}{k}.
```

Thus the thresholds depend on **both scale and initial angle**. Multiplying $`k`$ by $`e^{2\pi j}`$, or adding $`2\pi j`$ to $`\theta`$, leaves the output unchanged for integer $`j`$. Also, $`G_{\ell+6}(k)=G_\ell(k)`$.

### The scale 24

For the unshifted angle $`\theta=0`$, the earlier example is

```math
G(24;0)=F(24)=\frac{e^{2\pi}}{24}\approx22.31215231.
```

This zero-angle comparison is distinct from class index $`\ell=0`$, whose angle is $`\pi/6`$. For all six canonical representatives, $`N_\ell(24)=0`$ and $`G_\ell(24)=e^{\theta_\ell}/24`$:

| $`\ell\bmod6`$ | Initial angle | Approximate $`G_\ell(24)`$ |
| ---: | --- | ---: |
| 0 | $`\pi/6`$ | 0.0703371581 |
| 1 | $`\pi/2`$ | 0.2004365575 |
| 2 | $`5\pi/6`$ | 0.5711748195 |
| 3 | $`7\pi/6`$ | 1.6276505568 |
| 4 | $`3\pi/2`$ | 4.6382407704 |
| 5 | $`11\pi/6`$ | 13.2173809387 |

Using $`-\pi/6`$ instead of $`11\pi/6`$ in class 5 changes the wrap count from 0 to 1 at scale 24, producing the same output. **24 is an example scale; it is not a universal wrap threshold.**

## Finite sums at the wrap thresholds

The author's source image uses the base $`\beta=-1/2-\sqrt1/2=-1`$. Its calculator examples have a fixed coefficient $`T=7`$ and constant term $`-1`$. With a separate summation index $`j`$,

```math
f(T,n)=(-1)^n\beta^n-1+T\sum_{j=2}^{n-1}(-1)^j\beta^j
=T(n-2),\qquad n\ge2.
```

The factors cancel because $`(-1)^j\beta^j=1`$. This gives $`0,7,14,21,28`$ for $`T=7`$ and $`n=2,3,4,5,6`$. The photo's general notation reuses a parameter as a summation index; the fixed coefficient and varying coefficient give different sums. Choosing the source's alternative constant $`+1`$ would increase the results by 2.

For a general complex base $`z`$, put $`r=-z`$. The fixed-coefficient formula is

```math
H(T,n;z)=r^n-1+T\sum_{j=2}^{n-1}r^j
=\begin{cases}
r^n-1+T\dfrac{r^2-r^n}{1-r},&r\ne1,\\[6pt]
T(n-2),&r=1.
\end{cases}
```

If the coefficient varies as $`j`$ instead, then

```math
H_{\mathrm{var}}(n;z)=r^n-1+\sum_{j=2}^{n-1}jr^j
=\begin{cases}
r^n-1-r+\dfrac{r-nr^n+(n-1)r^{n+1}}{(1-r)^2},&r\ne1,\\[8pt]
\dfrac{n(n-1)}2-1,&r=1.
\end{cases}
```

At $`z=-1`$, the varying-index values for $`n=2,3,4,5,6`$ are $`0,2,5,9,14`$. The fixed-coefficient sum grows linearly in $`n`$; the varying-index sum grows quadratically.

Substituting the scaled phase point $`z=Z_\theta(k)`$ makes the cancellation condition exactly the logarithmic wrap condition:

```math
z=-1\quad\Longleftrightarrow\quad
\theta-\ln k\equiv\pi\pmod{2\pi}
\quad\Longleftrightarrow\quad
k=e^{\theta+(2m+1)\pi},\qquad m\in\mathbb{Z}.
```

At each threshold the two sums equal $`T(n-2)`$ and $`n(n-1)/2-1`$, respectively. The polynomial sums remain continuous; the jump is in the principal-logarithm transformation. The sum coefficient $`T`$ and input scale $`k`$ are separate parameters.

The public paper contains a typeset mathematical transcription of the source image. The local source-image edition also retains the original photograph, whose account panel is excluded from the public repository.

### Successive multiples at successive thresholds

For the unshifted phase $`Z(S)=\exp(-i\ln S)`$, enumerate the thresholds by $`S_m=e^{(2m+1)\pi}`$, with $`m=0,1,2,\ldots`$. Each has $`Z(S_m)=-1`$, $`r=1`$, and $`F(S_m)=e^\pi`$. Explicitly choosing the sum index $`n=m+2`$ gives

```math
H\!\left(T,m+2;Z\!\left(e^{(2m+1)\pi}\right)\right)=mT.
```

| Threshold index m | Input S_m | Sum index n | Sum for T = 7 |
|---:|:---:|---:|---:|
| 0 | $`e^\pi`$ | 2 | 0 |
| 1 | $`e^{3\pi}`$ | 3 | 7 |
| 2 | $`e^{5\pi}`$ | 4 | 14 |
| 3 | $`e^{7\pi}`$ | 5 | 21 |
| 4 | $`e^{9\pi}`$ | 6 | 28 |

Each successive indexed sum increases by $`T`$. Since $`N(S_m)=m+1`$, it also equals $`T(N(S_m)-1)`$. This counts thresholds through the explicit choice $`n=m+2`$: the repeated wrapped value alone cannot recover the threshold index. Holding $`n`$ fixed gives the same $`T(n-2)`$ at every threshold.

### Constant gaps independent of n

Because $`f(T,n)=T(n-2)`$ is linear in n, for integers $`n\ge2`$ and $`h\ge0`$,

```math
f(T,n+h)-f(T,n)=hT.
```

In particular,

```math
f(T,n)-f(T,n+2)=-2T,\qquad
f(T,n+2)-f(T,n)=2T.
```

The gap is independent of the starting index n. For nonzero T, dividing the forward gap by T gives 2. These identities also hold for $`H(T,n;Z(S_m))`$ at every wrap threshold, where $`Z(S_m)=-1`$.

For T = 1, the outputs are $`f(1,n)=n-2`$ and $`f(1,n+2)=n`$. They form a twin-prime pair exactly when both endpoints are prime: n = 13 gives (11, 13), while n = 15 gives (13, 15). The gap supplies the spacing; both endpoints still require composite exclusion. For positive integer $`T\ge2`$ and $`n\ge4`$, both outputs are composite and the output gap is 2T.

### Power period 2 and integer gap 2

These are different meanings of 2. A power period returns a point to the same value; an additive gap separates two integer values. For the roots of Equation (41), let $`A=2k+1+2nj`$. The exact power period is

```math
P=\frac{2nr}{\gcd(A,2nr)}.
```

For odd n and r, selecting $`k=(n-1)/2`$ and $`j=(r-1)/2`$ gives $`A=nr`$, $`w=-1`$, and P = 2. If both n and r exceed 1, nr is composite because it has that nontrivial factorization. Period 2 alone does not establish this: n = 1 and an odd prime r give the same point. Likewise, dividing an angle by a composite number alone does not imply period 2: $`e^{i\pi/221}`$ has period 442.

```math
(-1)^{a+2}=(-1)^a,\qquad
f(1,a+4)-f(1,a+2)=2,\qquad a\ge0.
```

A step of two repeats the root power but increases the unit-coefficient sum by two. The power index and sum index remain distinct parameters. For general nonzero T, the normalized sum gap is 2 and the actual output gap is 2T. Twin primes require an additive gap of 2 and primality of both endpoints.

### Relative locations of twin-prime candidates

Except for (3, 5), every twin-prime pair must lie around a multiple of 6:

```math
p_-=6q-1=f(1,6q+1),\qquad
p_+=6q+1=f(1,6q+3),\qquad q\ge1.
```

For $`V(t)=e^{i\pi t/6}`$, their angle locations are

```math
V(p_-)=(-1)^q e^{-i\pi/6},\qquad
V(p_+)=(-1)^q e^{i\pi/6}.
```

They lie at angles $`q\pi\pm\pi/6`$: symmetric around the midpoint angle $`q\pi`$, separated by $`\pi/3`$. Incrementing q rotates both points by pi; incrementing it by 2 returns them to their previous locations. This explains the alternating factor without establishing primality.

| q | Candidate pair | Result |
|---:|:---:|---|
| 1 | (5, 7) | Twin primes |
| 2 | (11, 13) | Twin primes |
| 3 | (17, 19) | Twin primes |
| 4 | (23, 25) | Excluded: 25 is composite |

The formulas establish relative candidate locations; both endpoints still require composite exclusion.

## Modular-angle candidates and composite exclusion

For odd positive $`T`$, put $`\ell=(T-1)/2`$. Then

```math
w_{(T-1)/2}=\exp\!\left[\frac{i\pi}{6}\bigl(2(\ell\bmod6)+1\bigr)\right]
=e^{i\pi T/6}.
```

For primes $`T>3`$, the possible residues $`T\bmod12=1,5,7,11`$ correspond to $`\ell\bmod6=0,2,3,5`$. This differs from assuming that the index $`\ell`$ itself is prime. Your exact sum substitution is

```math
f\!\left(T,\frac{T-1}{2}-2\right)=\frac{T(T-9)}2,
\qquad T\ge9\text{ odd}.
```

For $`T=11`$ it gives $`f(11,3)=11`$; $`f(11,5)=33`$. Selecting threshold index $`m=1`$ gives $`n=3`$ and $`f(T,3)=T`$ for every coefficient, including composites. Neither the sum nor the angle class alone excludes composites: 11 and 35 share the angle $`e^{-i\pi/6}`$. The classes $`6q\pm1`$ also include composites such as 25, 35, and 49.

### Exclude composites with a divisor witness

Use a possible divisor $`d`$ as the sum coefficient. For integer $`T\ge2`$,

```math
T\text{ is composite}
\iff \exists\,d,n\in\mathbb Z:
\quad 2\le d\le\lfloor\sqrt T\rfloor,\quad n\ge4,
\quad T=H(d,n;-1)=d(n-2).
```

Equivalently, check $`T\bmod d=0`$ and set $`n=T/d+2`$. For example, $`35=H(5,9;-1)`$ and $`49=H(7,9;-1)`$. The number 11 has no divisor from 2 through its integer square root, so it is prime. After checking 2 and 3, restrict trial divisors to $`6q\pm1`$.

This is **trial division expressed through the threshold sum**. The wrapping operation supplies the phase $`z=-1`$; divisibility supplies the composite exclusion. Integers below 2 are neither prime nor composite.

### Python implementation

[composite_exclusion.py](composite_exclusion.py) uses exact integer arithmetic, returns a divisor and the corresponding sum index for composites, and reports the angle residues for odd positive inputs.

```sh
python composite_exclusion.py 11 25 35 49
python -m unittest -v test_composite_exclusion.py
```

The result for 35 includes divisor 5, cofactor 7, sum index 9, and H = 35. [The independent tests](test_composite_exclusion.py) compare inputs 0 through 10,000 with a sieve and verify all composite factor witnesses, repeated-angle examples, and integer boundary cases. Trial division takes up to a number of trial steps proportional to the square root of T; this implementation is intended for mathematical demonstration.

## Powers representing a prescribed target

For a given target $`p>1`$, including a known prime, use $`u=\cos(\pi/6)+i\sin(\pi/6)`$ with principal logarithm $`i\pi/6`$:

```math
p=u^{-i a_p},\qquad a_p=\frac{6\ln p}{\pi}.
```

Equivalently, $`F(e^{-\pi/6})=e^{\pi/6}`$ and $`p=F(e^{-\pi/6})^{6\ln p/\pi}`$.

For the general successive roots of Equation (41), let

```math
\theta_{k,j}=\frac{\pi(2k+1+2nj)}{nr},\qquad
w_{k,j}=\cos\theta_{k,j}+i\sin\theta_{k,j},
\quad 0\le k<n,\quad0\le j<r.
```

With positive integers n and r, these angles lie strictly between 0 and $`2\pi`$. Use the principal angle to choose the exponent:

```math
\alpha_{k,j}=\begin{cases}
\theta_{k,j},&0<\theta_{k,j}\le\pi,\\
\theta_{k,j}-2\pi,&\pi<\theta_{k,j}<2\pi,
\end{cases}
\qquad
p=w_{k,j}^{-i\ln p/\alpha_{k,j}}.
```

No angle in this family has principal angle zero. At $`S=e^{-\theta_{k,j}}`$, $`F(S)=e^{\alpha_{k,j}}`$ and $`p=F(S)^{\ln p/\alpha_{k,j}}`$. For the first root, k = j = 0, this simplifies to

```math
p=\left(\cos\frac{\pi}{nr}+i\sin\frac{\pi}{nr}\right)^{-i nr\ln p/\pi}.
```

Taking nr = 6 recovers the reference-angle formula. For an angle $`11\pi/6`$, the principal angle is $`-\pi/6`$, so the exponent is instead $`6i\ln p/\pi`$. Direct multiplication of each exponent by its selected logarithm gives $`\ln p`$, proving the identities. They represent known targets using ln p and apply to composites as well; the divisor test remains necessary to identify primes.

## Examples

| Input $`S`$ | Exact output $`F(S)`$ | Approximate output |
| --- | --- | ---: |
| $`1/5`$ | $`5`$ | 5 |
| $`1/11`$ | $`11`$ | 11 |
| $`24`$ | $`e^{2\pi}/24=q^{-2}/24`$ | 22.31215231 |
| $`24e^{2\pi}`$ | $`e^{2\pi}/24=q^{-2}/24`$ | 22.31215231 |
| $`e^{4\pi}`$ | $`1`$ | 1 |
| $`e^{11\pi}`$ | $`e^\pi=q^{-1}`$ | 23.14069263 |
| $`24e^{11\pi}`$ | $`e^\pi/24=q^{-1}/24`$ | 0.9641955264 |

## Recovering the full reciprocal

The unit-circle point loses the integer number of turns. Keeping $`N(S)`$ restores the original reciprocal:

```math
\boxed{\frac1S=F(S)e^{-2\pi N(S)}=F(S)q^{2N(S)}}.
```

For $`y=1/x\gt 0`$, the principal value $`F(y)`$ equals $`x`$ exactly when $`e^{-\pi}\lt x\le e^\pi`$. Retaining the unwrapped angle recovers $`x`$ for every positive $`x`$.

## Files and reproducibility

| File | Contents |
| --- | --- |
| [Paper PDF](reciprocal_wrapping_shaimaa_said_soltan.pdf) | Formatted manuscript with proofs, examples, and references |
| [LaTeX source](reciprocal_wrapping_shaimaa_said_soltan.tex) | Editable manuscript |
| [Verification script](verify_formulas.py) | Reproducible checks using the Python standard library |
| [Composite exclusion](composite_exclusion.py) | Integer divisor test with exact threshold-sum witnesses (Python 3.10+) |
| [Composite-exclusion tests](test_composite_exclusion.py) | Independent sieve comparison and factor-witness checks |
| [Verification results](verification_results.json) | Recorded results of 91,913 passing checks |

Run the checks with Python 3:

```sh
python verify_formulas.py
```

Build the paper with a LaTeX distribution providing the packages listed in the source:

```sh
pdflatex -interaction=nonstopmode -halt-on-error reciprocal_wrapping_shaimaa_said_soltan.tex
pdflatex -interaction=nonstopmode -halt-on-error reciprocal_wrapping_shaimaa_said_soltan.tex
```

The verification checks compare the formulas with direct complex evaluation, multiplicative periodicity, coefficient identities, reciprocal recovery, and exact threshold indices. They also check all three normalized bases, the raw intermediate $`-1-i`$, modular-angle root cycles for degrees 1 through 40, and successive roots and principal-root selection for $`1\le n\le12`$ and $`1\le r\le8`$. Additional checks cover integer-numerator parity, repetition modulo 12, and all primes below 1,000, including the exception 2. Floating-point evaluation close to a threshold can select the wrong side of the jump; the exact endpoints follow from the stated argument convention and the proofs.

## Companion paper: harmonic products and composite exclusion

[Finite Harmonic Products, Composite Exclusion, and Powers-of-Two Prime-Count Encodings](companion_paper/harmonic_products_composite_exclusion.pdf) develops the harmonic-product connection in a separate, self-contained paper. It includes proofs, explicit endpoints, distinct-composite counting through the sum, binary prime-count and twin-center ratios, complex-power connections, the cutoff-26 example, and a code appendix. **Author: shaimaa said soltan; written and reviewed by GPT (OpenAI), with an explicit contribution statement.**

[Source, implementation, and verification](companion_paper/README.md) accompany the paper. All 11,605 recorded checks passed. The detailed products and counting equations from source Sections 2.1.6–2.1.7 are derived with explicit endpoints. The termwise P,C parameters and the extraction of sin(45 degrees) are also developed, with a corrected reindexing and an author-supplied supporting image. A separate section compares the multiplication chain with the Euler product, including composite cancellation and parity formulas. These identities encode prime classification after composite exclusion and do not independently resolve that classification or the infinitude of twin primes.

## Mathematical background and credits

The results are elementary consequences of standard complex logarithms and powers, presented as a unified account of this construction. References include the NIST Digital Library of Mathematical Functions: [definitions](https://dlmf.nist.gov/4.2), [special values](https://dlmf.nist.gov/4.4), and [identities](https://dlmf.nist.gov/4.8).

**Author:** shaimaa said soltan. **Written and reviewed by GPT (OpenAI)** at the author's request, from the author's questions and numerical examples. GPT drafted the exposition, checked the derivations and branch conventions, and prepared and ran the numerical verification. This review is AI-assisted mathematical checking, not external peer review.
