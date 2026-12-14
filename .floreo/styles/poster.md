---
name: poster
description: Poster one-pager: black, white and signal yellow, a hard yellow header block, uppercase heavy type, thick rules and a three-column stat rail
floreo-contract: 1
accent-policy: fixed
---

```css
:root{
  --f-h:system-ui,-apple-system,'Segoe UI','Helvetica Neue',Arial,sans-serif;
  --cb:light-dark(#ffffff,#0c0c0c);
  --cs:light-dark(#f3f3f0,#181818);
  --cs2:light-dark(#e6e6e2,#121212);
  --cbr:light-dark(#8a8a86,#5a5a58);
  --ct:light-dark(#0c0c0c,#f5f5f2);
  --cm:light-dark(#2a2a28,#dcdcd8);
  --cq:light-dark(#555552,#aaaaa6);
  --ca:#6b6b6b;
  --con:#ffffff;
  --cab:light-dark(#fff3a3,#2e2a00);
  --cw-bg:light-dark(#ffe9a8,#3a2e0a);
  --cg-bg:light-dark(#dfeedd,#1c2c1b);
  --cr-bg:light-dark(#f6d9d3,#3c2420);
  --cc:light-dark(#0c0c0c,#000000);
  --code-edge:light-dark(transparent,#5a5a58);
  --r:0px;
  --w-pg:900px;
  --w-h:900;
  --t-h1:clamp(2.4rem,1.6rem + 4vw,4.25rem);
  --t-h2:1.25rem;
  --body-lh:1.6;
}
```

```css extra
/* One yellow block carries the title. Ink on it is fixed black in both themes. */
.hd{background:#ffe500;color:#0c0c0c;border:4px solid #0c0c0c;padding:1.25rem 1.25rem 1.5rem;margin-bottom:2.5rem}
.hd h1,.hd .sub,.hd .ey{color:#0c0c0c}
.hd h1{text-transform:uppercase;letter-spacing:-.025em;line-height:.92;margin:.25rem 0 .75rem}
.hd .ey{background:#0c0c0c;color:#ffe500;padding:.2rem .6rem;margin-bottom:.9rem;display:inline-block}
.hd .sub{font-weight:600;max-width:34ch}
/* Section heads are yellow labels, black text, in light and dark. */
.sc>h2{display:inline-block;background:#ffe500;color:#0c0c0c;border:0;padding:.2rem .7rem;text-transform:uppercase;letter-spacing:.02em;margin-bottom:1.25rem}
/* Three-column rail for the numbers that matter. */
.sc .stats{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:2px;background:var(--ct);border-top:4px solid var(--ct);border-bottom:4px solid var(--ct);margin:1.5rem 0}
.sc .stat{padding:.75rem 1rem;background:var(--cb)}
.sc .sn{font-size:clamp(2.25rem,1.5rem + 3vw,3.5rem);font-weight:900;line-height:1}
@media(max-width:480px){.sc .stats{grid-template-columns:minmax(0,1fr)}}
.note,.warn,.tip{border:3px solid var(--ct)}
.tbl{border-top:4px solid var(--ct);border-bottom:2px solid var(--ct)}
.card{border:3px solid var(--ct)}
.fn{border-top:4px solid var(--ct)}
```
