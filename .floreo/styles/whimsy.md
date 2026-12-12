---
name: whimsy
description: Pen and ink whimsy: black ink on cream paper, an italic serif title, hand-drawn squiggles and one pencil-yellow highlight
floreo-contract: 1
accent-policy: brand
---

```css
:root{
  --f-h:Georgia,'Palatino Linotype','Book Antiqua',serif;
  --f-b:Georgia,'Palatino Linotype','Book Antiqua',serif;
  --cb:light-dark(#fbf8f0,#1a1814);
  --cs:light-dark(#fffdf7,#22201a);
  --cs2:light-dark(#f3eee0,#1e1c17);
  --cbr:light-dark(#cfc6b0,#4a453a);
  --ct:light-dark(#1b1b1b,#f2ecdc);
  --cm:light-dark(#38352f,#d9d2bf);
  --cq:light-dark(#5a554d,#aaa391);
  --ca:#4a74b4;
  --cab:light-dark(#e6ecf5,#18243a);
  --cw-bg:light-dark(#fff1c4,#3a3009);
  --cg-bg:light-dark(#e3f1dc,#14301a);
  --cr-bg:light-dark(#fbe1de,#3d1714);
  --cc:light-dark(#1b1b1b,#0e0d0b);
  --code-edge:light-dark(transparent,#4a453a);
  --r:3px;
  --w-h:700;
  --body-lh:1.75;
  --t-h1:clamp(2.2rem,1.6rem + 2.6vw,3.2rem);
  --wh-hi:light-dark(#ffe27a,#5f4b00);
}
```

```css extra
h1{font-style:italic;letter-spacing:-.01em}
h2{font-style:italic;border-bottom:none;position:relative;padding-bottom:1rem}
h2::after{content:"";position:absolute;left:0;bottom:0;width:min(100%,16rem);height:10px;background:var(--ct);-webkit-mask:url("data:image/svg+xml;utf8,%3Csvg xmlns='http://www.w3.org/2000/svg' width='40' height='10' viewBox='0 0 40 10'>%3Cpath d='M0 5 Q5 0.5 10 5 T20 5.5 T30 4.5 T40 5' fill='none' stroke='black' stroke-width='1.6' stroke-linecap='round'/>%3C/svg>") left center/40px 10px repeat-x;mask:url("data:image/svg+xml;utf8,%3Csvg xmlns='http://www.w3.org/2000/svg' width='40' height='10' viewBox='0 0 40 10'>%3Cpath d='M0 5 Q5 0.5 10 5 T20 5.5 T30 4.5 T40 5' fill='none' stroke='black' stroke-width='1.6' stroke-linecap='round'/>%3C/svg>") left center/40px 10px repeat-x}
.hd{position:relative;border-bottom:1px solid var(--ct);padding-right:7rem}
.hd::after{content:"";position:absolute;right:0;top:.2rem;width:84px;height:84px;background:var(--ct);-webkit-mask:url("data:image/svg+xml;utf8,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 84 84'>%3Cg fill='none' stroke='black' stroke-width='2' stroke-linecap='round'>%3Cpath d='M42 27c8-1 15 6 14 14s-7 15-15 14-14-7-14-15 7-13 15-13z'/>%3Cpath d='M42 8v10M42 66v10M8 42h10M66 42h10M18 18l7 7M59 59l7 7M66 18l-7 7M25 59l-7 7'/>%3Cpath d='M35 40q2-3 4 0M46 40q2-3 4 0M36 48q6 5 12 0'/>%3C/g>%3C/svg>") center/contain no-repeat;mask:url("data:image/svg+xml;utf8,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 84 84'>%3Cg fill='none' stroke='black' stroke-width='2' stroke-linecap='round'>%3Cpath d='M42 27c8-1 15 6 14 14s-7 15-15 14-14-7-14-15 7-13 15-13z'/>%3Cpath d='M42 8v10M42 66v10M8 42h10M66 42h10M18 18l7 7M59 59l7 7M66 18l-7 7M25 59l-7 7'/>%3Cpath d='M35 40q2-3 4 0M46 40q2-3 4 0M36 48q6 5 12 0'/>%3C/g>%3C/svg>") center/contain no-repeat}
.ey{font-style:italic;text-transform:none;letter-spacing:.04em;font-size:.9rem}
.sub{font-style:italic}
strong{text-decoration:underline;text-decoration-color:var(--wh-hi);text-decoration-thickness:.5em;text-underline-offset:-.3em;text-decoration-skip-ink:none}
ul li::marker{content:"– ";color:var(--ct)}
.note,.warn,.tip,.card,.tw{border:1.5px solid var(--ct)}
.tbl th{font-family:var(--f-b);font-style:italic;text-transform:none;letter-spacing:0;font-size:.9rem}
@media(max-width:640px){.hd{padding-right:0;padding-top:6rem}.hd::after{left:0;right:auto;top:0}}
```
