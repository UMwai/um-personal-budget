## 2024-05-22 - Frontend Code Splitting
**Learning:** React Router based code splitting significantly reduced the initial bundle size (from ~680kB to ~257kB). By using `React.lazy` and `Suspense`, we deferred loading of heavy components (like Recharts in Dashboard) and other page routes until they are needed.
**Action:** Always verify bundle size with `npm run build` and look for opportunities to lazy load routes, especially when large libraries like Recharts are used in specific views.
