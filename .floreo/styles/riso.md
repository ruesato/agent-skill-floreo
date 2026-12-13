---
name: riso
description: Risograph print: warm paper, two spot inks (pink and blue), halftone dots, grain and a misregistered headline
floreo-contract: 1
accent-policy: brand
---

```css
:root{
  --f-h:'Arial Black','Helvetica Neue',Arial,system-ui,sans-serif;
  --cb:light-dark(#f3eee3,#14181f);
  --cs:light-dark(#fbf8f0,#1b2029);
  --cs2:light-dark(#ebe5d7,#171c24);
  --cbr:light-dark(#cfc7b3,#3a4350);
  --ct:light-dark(#0e2a47,#f3eee3);
  --cm:light-dark(#2c4660,#d6d9de);
  --cq:light-dark(#47607a,#a9b2bf);
  --ca:#1f6fc6;
  --cab:light-dark(#dcebf8,#122a44);
  --cw-bg:light-dark(#fdeccd,#3d2a0b);
  --cg-bg:light-dark(#d9efe0,#0f3321);
  --cr-bg:light-dark(#fcdce8,#41142a);
  --cc:light-dark(#0e2a47,#0b0f15);
  --code-edge:light-dark(transparent,#3a4350);
  --r:2px;
  --w-h:900;
  --t-h1:clamp(2.4rem,1.6rem + 3.4vw,3.6rem);
  --t-h2:1.5rem;
  --riso-pink:light-dark(#ff4fa3,#e0488f);
  --riso-blue:light-dark(#1f6fc6,#3b86d6);
}
```

```css extra
h1,h2{text-transform:uppercase;letter-spacing:-.03em;line-height:.98}
h1{text-shadow:.045em .04em 0 var(--riso-pink)}
h2{border-bottom:3px solid var(--riso-blue);padding-bottom:.35rem}
.hd{position:relative;isolation:isolate;border-bottom:3px solid var(--riso-blue);padding-bottom:2.5rem}
.hd h1,.hd .sub,.hd .ey{max-width:58%}
.hd::before,.hd::after{content:"";position:absolute;border-radius:50%;z-index:-1;mix-blend-mode:multiply;pointer-events:none}
.hd::before{width:30%;aspect-ratio:1;right:12%;top:-4%;background:var(--riso-pink)}
.hd::after{width:27%;aspect-ratio:1;right:-1%;top:18%;background:var(--riso-blue);opacity:.9}
.ey{font-weight:700;letter-spacing:.14em}
.card,.note,.warn,.tip{border:2px solid var(--ct)}
.tw{border:2px solid var(--ct)}
.tbl th{border-bottom:2px solid var(--ct)}
.sc>h2::before{content:"";display:inline-block;width:.7em;height:.7em;margin-right:.45em;border-radius:50%;background:var(--riso-pink);vertical-align:-.02em}
.sc:nth-of-type(3n+2)>h2::before{border-radius:0;clip-path:polygon(50% 0,100% 100%,0 100%)}
.sc:nth-of-type(3n)>h2::before{border-radius:0}
body::before{content:"";position:fixed;inset:0;z-index:-1;pointer-events:none;mix-blend-mode:multiply;opacity:.3;background-image:url("data:image/svg+xml;utf8,%3Csvg xmlns='http://www.w3.org/2000/svg' width='220' height='220'>%3Cfilter id='n'>%3CfeTurbulence type='fractalNoise' baseFrequency='.9' numOctaves='2' stitchTiles='stitch'/>%3CfeColorMatrix values='0 0 0 0 .35  0 0 0 0 .3  0 0 0 0 .25  0 0 0 1.6 -.55'/>%3C/filter>%3Crect width='100%' height='100%' filter='url(%23n)'/>%3C/svg>")}
/* generated art: when a document carries header art, its two ink layers replace the shapes */
:root:has(meta[name="floreo:art"][content~="header"]) .hd::before{clip-path:none;border-radius:0;border:0;background:var(--riso-pink);aspect-ratio:1;-webkit-mask:var(--riso-a1) center/contain no-repeat;mask:var(--riso-a1) center/contain no-repeat}
:root:has(meta[name="floreo:art"][content~="header"]) .hd::after{clip-path:none;border-radius:0;border:0;background:var(--riso-blue);aspect-ratio:1;transform:translate(3px,2px);-webkit-mask:var(--riso-a2) center/contain no-repeat;mask:var(--riso-a2) center/contain no-repeat}
@media(min-width:641px){:root:has(meta[name="floreo:art"][content~="header"]) .hd::after{right:12%;top:-4%;width:30%}}
@media(max-width:640px){
  .hd h1,.hd .sub,.hd .ey{max-width:none}
  .hd{padding-top:5rem}
  .hd::before{width:84px;right:auto;left:0;top:0}
  .hd::after{width:76px;right:auto;left:52px;top:8px}
  :root:has(meta[name="floreo:art"][content~="header"]) .hd::after{left:0;top:0;width:84px}
}
@media print{body::before{display:none}.hd::before,.hd::after,.sc>h2::before{-webkit-print-color-adjust:exact;print-color-adjust:exact}}
```

```css type=report
.hd::before{border-radius:50%}.hd::after{border-radius:50%}
```

```css type=incident
.hd::before{border-radius:0;clip-path:polygon(50% 0,100% 100%,0 100%)}@media(min-width:641px){.hd::after{width:16%}}
```

```css type=plan
.hd::before{border-radius:100% 0 0 0}.hd::after{border-radius:0;aspect-ratio:1;clip-path:polygon(0 100%,0 70%,25% 70%,25% 45%,50% 45%,50% 20%,75% 20%,75% 0,100% 0,100% 100%)}
```

```css type=retro
.hd::before{background:none;box-sizing:border-box;border:.5rem solid var(--riso-pink)}.hd::after{background:none;box-sizing:border-box;border:.35rem solid var(--riso-blue)}
@media(min-width:641px){.hd::before{width:30%;border-width:.9rem}.hd::after{width:17%;right:6%;top:16%;border-width:.55rem}}
```

```css type=adr
.hd::before{border-radius:999px 999px 0 0;aspect-ratio:2/1}.hd::after{border-radius:0 0 999px 999px;aspect-ratio:2/1}
@media(min-width:641px){.hd::before{right:14%;top:2%}.hd::after{right:2%;top:18%}}
```

```css type=session-close
.hd::before{border-radius:0;clip-path:polygon(99% 60%,98% 65%,96% 70%,93% 75%,90% 79%,87% 83%,83% 87%,79% 90%,75% 93%,70% 96%,65% 98%,60% 99%,55% 100%,50% 100%,45% 100%,40% 99%,35% 98%,30% 96%,25% 93%,21% 90%,17% 87%,13% 83%,10% 79%,7% 75%,4% 70%,2% 65%,1% 60%,0% 55%,0% 50%,0% 45%,1% 40%,2% 35%,4% 30%,7% 25%,10% 21%,13% 17%,17% 13%,21% 10%,25% 7%,30% 4%,35% 2%,40% 1%,45% 0%,50% 0%,55% 0%,60% 1%,62% 2%,58% 3%,54% 4%,51% 5%,47% 7%,44% 9%,41% 12%,38% 15%,35% 18%,33% 21%,31% 25%,30% 28%,29% 32%,28% 36%,28% 40%,28% 44%,29% 48%,30% 52%,31% 55%,33% 59%,35% 62%,38% 65%,41% 68%,44% 71%,47% 73%,51% 75%,54% 76%,58% 77%,62% 78%,66% 78%,70% 78%,74% 77%,78% 76%,81% 75%,85% 73%,88% 71%,91% 68%,94% 65%,97% 62%,99% 59%)}@media(min-width:641px){.hd::after{width:12%;right:2%;top:2%}}
```

```css type=brief
.hd::before{border-radius:0}.hd::after{border-radius:50%}
```

```css type=api-reference
.hd::before{border-radius:0}.hd::after{border-radius:0}
@media(min-width:641px){.hd::after{right:6%;top:14%}}
```

```css type=onboarding
.hd::before{border-radius:999px 999px 0 0}.hd::after{border-radius:50%}
```

```css type=default
.hd::before{border-radius:50%}.hd::after{border-radius:50%}
```

```yaml floreo-art
art-contract: 1
medium: two-colour risograph print with flat bold shapes
layers: [--riso-pink, --riso-blue]
blend: multiply
background: transparent
text-in-image: never
fill: {mode: flat, min-feature-px: 6}
effects-by-css: [halftone, misregistration, grain]
registration: both layers share one frame and layer two overlaps layer one by 20 to 40 percent
slots:
  header: {var: [--riso-a1, --riso-a2], box: 400x400, ratio: 1/1, budget: 4096, per-type: true, regenerate: allowed}
  section-mark: {regenerate: fixed}
subjects:
  report: layer one a large disc and layer two a bar chart silhouette overlapping it
  incident: layer one a lightning bolt and layer two a cracked circle behind it
  plan: layer one stairs rising to the right and layer two a sun disc above the top step
  default: two overlapping simple geometric forms
mood: loud, graphic, confident
avoid: [outlines, gradients, halftone, texture, noise, text, numbers, faces, more than one shape per layer]
prompt: "Single flat solid black silhouette on pure white, {subject}, bold simple geometric poster shape, no texture. This is one ink layer of a two-colour print."
negative: "gradient, texture, halftone, outline, text, shading, colour"
raster: {width: 400, levels: 2, format: webp}
exemplars: none
alt: decorative
```
