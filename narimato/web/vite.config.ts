import { defineConfig, type Plugin } from 'vite';
import react from '@vitejs/plugin-react';

// The design system's stylesheet fetches Inter from Google, which would send every visitor's
// address there. The site ships the same font itself (see src/site.tsx) and drops that line.
const ownFonts: Plugin = {
  name: 'own-fonts',
  enforce: 'pre',
  transform(code, id) {
    if (!id.includes('gds-theme') || !id.endsWith('.css')) return null;
    return code.replace(/@import url\('https:\/\/fonts\.googleapis\.com[^)]*\);/g, '');
  },
};

export default defineConfig({
  appType: 'mpa',
  plugins: [ownFonts, react()],
  build: { rollupOptions: { input: ['index.html', 'privacy.html', 'support.html'] } },
});
