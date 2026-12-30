# Security

## Threat model

The page is a static manifest viewer. Inputs are URLs and status fields supplied
by repository maintainers in `projects.json`. It does not authenticate users,
execute code, process uploaded files or store secrets.

## Content-Security-Policy

GitHub Pages applies the restrictive CSP declared in `index.html`:
`default-src 'self'; script-src 'self'; style-src 'self'; img-src 'self';
object-src 'none'; base-uri 'self'; form-action 'self'`.

This meta policy blocks external scripts/styles/images, inline scripts/styles
and embedded objects. It does not restrict framing because `frame-ancestors`
cannot be set in a meta CSP. It also cannot set HSTS or add server-side
security headers. Those protections require GitHub organization settings or
another hosting platform.

## Manifest trust

The CI validator rejects non-HTTPS URLs and verified controls without evidence.
Evidence objects require `type`, `sha`, `url`, and `checkedAt`.

## Reporting

Report public-site issues to the repository issue tracker. Do not include
secrets or personal information in evidence URLs.
