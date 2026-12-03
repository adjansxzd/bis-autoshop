// Production build (npm run build): the site and the API are served from the same address
// (Django serves the built Angular files), so relative URLs are enough.
export const environment = {
  apiUrl: '/api',
  adminUrl: '/admin/', // admin panel (managers and admins only)
};
