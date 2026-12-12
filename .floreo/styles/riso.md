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
body::before{content:"";position:fixed;inset:0;z-index:-1;pointer-events:none;mix-blend-mode:multiply;opacity:.3;background-image:url("data:image/svg+xml;utf8,%3Csvg xmlns='http://www.w3.org/2000/svg' width='220' height='220'>%3Cfilter id='n'>%3CfeTurbulence type='fractalNoise' baseFrequency='.9' numOctaves='2' stitchTiles='stitch'/>%3CfeColorMatrix values='0 0 0 0 .35  0 0 0 0 .3  0 0 0 0 .25  0 0 0 1.6 -.55'/>%3C/filter>%3Crect width='100%' height='100%' filter='url(%23n)'/>%3C/svg>")}
@media(max-width:640px){
  .hd h1,.hd .sub,.hd .ey{max-width:none}
  .hd{padding-top:5rem}
  .hd::before{width:84px;right:auto;left:0;top:0}
  .hd::after{width:76px;right:auto;left:52px;top:8px}
}
@media print{body::before{display:none}}
```
