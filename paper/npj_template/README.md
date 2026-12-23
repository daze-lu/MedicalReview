# Springer Nature LaTeX template (for npj Digital Medicine)

- **Source**: Springer Nature LaTeX author support page, https://www.springernature.com/gp/authors/campaigns/latex-author-support
  — "Download the journal article template package (December 2024 version)".
- **Download URL**: https://cms-resources.apps.public.k8s.springernature.io/springer-cms/rest/v1/content/18782940/data/v12
- **Downloaded**: 2026-12-15; zip SHA-256 `812e76dcaa9c28dc1bff1fb6065d51729b67d4ea140552a05088317414a3ecae` (901,814 bytes). Unpacked as `sn-article-template/`, files unchanged.
- Springer Nature states the template "can be used to prepare your journal article submission to any Springer Nature journal inclusive of Springer, Nature Portfolio, and BMC". npj Digital Medicine has no journal-specific LaTeX template of its own.

## Use for npj Digital Medicine

- Class option for Nature Portfolio journals (line 31 of `sn-article.tex`):
  `\documentclass[pdflatex,sn-nature]{sn-jnl}` — copy `bst/sn-nature.bst` next to the `.tex` file.
- npj journals are submitted through eJP, which needs the `pdflatex` option. npj journals generally accept a compiled PDF at first submission and ask for LaTeX source only at acceptance; check the journal's current guide to authors (article type, word limits, display items, reference limit) before formatting — those pages require a nature.com session and were not read when this template was fetched.
- Tested 2026-12-15 (TeX Live 2026, latexmk + pdflatex) with the `sn-nature` option: compiles to 13 pages with no errors. The sample figure `fig.eps` needs Ghostscript (not installed here) to convert; our own figures are PDF, so this does not matter.
- User manual: `sn-article-template/user-manual.pdf`.
