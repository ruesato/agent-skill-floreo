---
name: oversized-type
description: Oversized type: a signal-orange header field with a huge, tightly set title cropped at its edges, a small cream body column and near-black ink
floreo-contract: 1
accent-policy: fixed
---

```css
:root{
  --f-h:system-ui,-apple-system,'Segoe UI','Helvetica Neue',Arial,sans-serif;
  --cb:light-dark(#f6efe4,#1c0a05);
  --cs:light-dark(#fffaf0,#28120a);
  --cs2:light-dark(#ede4d4,#230f08);
  --cbr:light-dark(#b9a68c,#5a3426);
  --ct:light-dark(#1c0a05,#f6efe4);
  --cm:light-dark(#3d2a22,#dccdbd);
  --cq:light-dark(#5f4a42,#b29d90);
  --ca:#e2430f;
  --con:#1c0a05;
  --cab:light-dark(#fbddd0,#3a1a0e);
  --cw-bg:light-dark(#f3dfb4,#3a2f18);
  --cg-bg:light-dark(#dde6d3,#1f2d1c);
  --cr-bg:light-dark(#f3d3c8,#4a2018);
  --cc:light-dark(#1c0a05,#0f0502);
  --code-edge:light-dark(transparent,#5a3426);
  --r:0px;
  --w-pg:680px;
  --w-h:900;
  --t-h1:clamp(3rem,1.2rem + 9vw,7.5rem);
  --t-h2:1.375rem;
  --body-lh:1.7;
}
```

```css extra
/* The header is an orange field. The title is huge and set tight, and the field crops it. */
.hd{position:relative;overflow:hidden;background:#ff4b1f;color:#1c0a05;border:0;padding:1.5rem 1.25rem 0;margin-bottom:3rem}
.hd h1,.hd .sub,.hd .ey{color:#1c0a05;position:relative;z-index:1}
.hd h1{font-weight:900;letter-spacing:-.05em;line-height:.82;margin:.5rem -.04em -.14em;overflow-wrap:anywhere}
.hd .ey{margin-bottom:.5rem}
.hd .sub{max-width:36ch;font-weight:600;margin-top:1.25rem;padding-bottom:1.5rem}
/* A circle larger than the field, cropped by its edge. */
.hd::after{content:"";position:absolute;width:70%;aspect-ratio:1;right:-22%;top:-30%;border:2px solid #1c0a05;border-radius:50%;pointer-events:none;z-index:0}
.sc>h2{font-weight:900;letter-spacing:-.02em;border-bottom:3px solid var(--ct)}
.note,.warn,.tip{border:2px solid var(--ct)}
.sc .sn{font-weight:900;letter-spacing:-.04em}
.fn{border-top:3px solid var(--ct)}
```
