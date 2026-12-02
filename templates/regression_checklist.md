# Pre-Release Regression Checklist

- [ ] **Authentication & Session:** Login, invalid credentials, expired reset tokens (HTTP 400 vs 500), logout cache-control headers.
- [ ] **Catalog & Search:** Exact keyword match, special character URL encoding (`&`, accents), multi-facet filtering, sale-price sorting.
- [ ] **Cart & Promotions:** Add/remove/quantity sync, live inventory cap enforcement, single-coupon idempotency lock.
- [ ] **Checkout & Payment:** Required field validation, international postal formats, dynamic shipping rates, sandbox payment success/decline, guest PDF receipts.
- [ ] **Mobile Responsive (375px / 390px / 1024px):** Zero horizontal overflow (`scrollWidth <= innerWidth`), proper `type="tel"` / `type="email"` keyboards, sticky CTA visibility.
- [ ] **Accessibility & Core Web Vitals:** Keyboard Tab focus rings, WCAG AA contrast `>= 4.5:1`, LCP `<= 2.5s`, CLS `< 0.1`.
