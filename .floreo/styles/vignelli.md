---
name: vignelli
description: Vignelli: a black title band with bold white sans, a classical serif for reading, heavy ink bars over each section, one signal red used as a fill, and a strict, spacious grid
floreo-contract: 1
accent-policy: fixed
---

```css
:root{
  --f-h:'Helvetica Neue',Helvetica,Arial,system-ui,sans-serif;
  --f-b:'Century Schoolbook','New Century Schoolbook','TeX Gyre Schola','Bodoni 72',Didot,Georgia,'Times New Roman',serif;
  --cb:light-dark(#ffffff,#0e0e0e);
  --cs:light-dark(#f3f3f1,#1a1a19);
  --cs2:light-dark(#e8e8e5,#151514);
  --cbr:light-dark(#b8b8b3,#4a4a47);
  --ct:light-dark(#0a0a0a,#f4f4f2);
  --cm:light-dark(#2b2b2a,#d4d4d1);
  --cq:light-dark(#5a5a57,#a3a39f);
  --ca:#da1a10;
  --con:#ffffff;
  --cab:light-dark(#eeeeec,#1f1f1e);
  --cw-bg:light-dark(#fbe4e1,#3a1411);
  --cg-bg:light-dark(#e9ece6,#1b211b);
  --cr-bg:light-dark(#fbe4e1,#3a1411);
  --cc:light-dark(#0a0a0a,#000000);
  --code-edge:light-dark(transparent,#3a3a38);
  --r:0px;
  --w-pg:880px;
  --w-h:700;
  --t-h1:clamp(2.25rem,1.4rem + 3.6vw,4rem);
  --t-h2:clamp(1.5rem,1.3rem + .8vw,1.875rem);
  --body-lh:1.65;
}
```

```css extra
/* The band: the title reversed out of black in bold sans. Ink on it is fixed white.
   In dark mode the band lifts a step off the page and gets a hairline, so it never merges. */
:root{--bar:light-dark(#0a0a0a,#cfcfcb)}
.pg{padding-top:0}
.hd{background:light-dark(#000000,#1d1d1c);color:#ffffff;border:0;outline:1px solid light-dark(#000000,#3d3d3a);padding:2.75rem 2rem 2.25rem;margin-bottom:4rem;-webkit-print-color-adjust:exact;print-color-adjust:exact}
.hd h1{font-family:var(--f-h);color:#ffffff;font-weight:700;letter-spacing:-.025em;line-height:1;margin:1.5rem 0 1.25rem;max-width:18ch}
.hd .ey{display:inline-block;font-family:var(--f-h);font-weight:700;font-size:.75rem;letter-spacing:.08em;background:var(--ca);color:var(--con);padding:.3rem .6rem;margin:0}
.hd .sub{color:#e2e2df;font-size:1.125rem;max-width:44ch}
/* Sections open with a heavy ink bar; the heading hangs from it, numbered on the grid. */
main{counter-reset:vg}
.sc{margin-bottom:4.5rem}
.sc>h2{counter-increment:vg;font-family:var(--f-h);font-weight:700;letter-spacing:-.015em;line-height:1.15;border-bottom:0;border-top:8px solid var(--bar);padding:.75rem 0 0;margin-bottom:1.5rem}
.sc>h2::before{content:counter(vg,decimal-leading-zero);display:block;font-size:.8125rem;letter-spacing:.06em;color:var(--cq);margin-bottom:.6rem}
h3{font-family:var(--f-h);font-weight:700;font-size:1.125rem}
main p,main li{font-size:1.0625rem}
/* Structure in sans: labels, data, captions. */
.ey,.tbl,.kv dt,.fn,figcaption,.sl,.sn{font-family:var(--f-h)}
.tw{border:0;border-radius:0;border-top:2px solid var(--ct)}
.tbl{background:transparent}
.tbl thead{background:transparent}
.tbl th{font-family:var(--f-h);font-size:.8125rem;font-weight:700;letter-spacing:.02em;text-transform:none;color:var(--ct);border-bottom:2px solid var(--ct);padding-left:0}
.tbl td{border-bottom:1px solid var(--cbr);padding-left:0}
.tbl td:first-child{font-weight:700;color:var(--ct)}
.kv{border-top:2px solid var(--ct);padding-top:.75rem}
.kv dt{font-weight:700;color:var(--ct);text-transform:none;letter-spacing:0;font-size:.8125rem}
.sc .kv dd{color:var(--cm)}
/* Callouts: a bar over the text instead of a box. Red only for warnings. */
.note,.warn,.tip{border-radius:0;border-top:4px solid var(--ct);padding:1rem 1.25rem}
.warn{border-top-color:var(--ca)}
.tip{border-top-color:var(--cq)}
/* Stats: a ruled row of figures; the key one is a solid red block. */
.sc .stats{display:grid;grid-template-columns:repeat(auto-fit,minmax(9rem,1fr));gap:0;border-top:8px solid var(--bar);margin:2rem 0}
.sc .stats>.stat{display:block;padding:1rem 1rem 1.25rem}
.sc .stats .sn{display:block;font-size:clamp(2rem,1.6rem + 1.6vw,2.75rem);line-height:1;color:var(--ct)}
.sc .stats .sl{display:block;margin-top:.5rem}
.sc .stats>.stat.key{background:var(--ca);-webkit-print-color-adjust:exact;print-color-adjust:exact}
.sc .stats>.stat.key .sn,.sc .stats>.stat.key .sl{color:#ffffff}
.sc .sn{font-weight:700;letter-spacing:-.02em}
.sc .sl{text-transform:none;letter-spacing:0;font-size:.8125rem;font-weight:700;color:var(--cm)}
.sc .stat b{font-family:var(--f-h);font-weight:700}
.sc .stat span{font-family:var(--f-h)}
.card{border:0;border-top:4px solid var(--ct);background:var(--cs)}
.code{border-radius:0}
.fn{border-top:8px solid var(--bar);padding-top:1rem}
@media(max-width:640px){.hd{padding:2rem 1.25rem 1.75rem;margin-bottom:3rem}.sc{margin-bottom:3.5rem}}
```
