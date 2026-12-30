import { defineConfig, type Plugin } from 'vite';
import react from '@vitejs/plugin-react';
import { getGdsThemeColors } from '@sovereignsquad/gds/server';
import { narimatoBrand } from './src/theme/narimato.ts';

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

// The colour of the browser's bars is the theme's page colour.
const themeColour: Plugin = {
  name: 'theme-colour',
  transformIndexHtml: () => [
    { tag: 'meta', attrs: { name: 'theme-color', content: getGdsThemeColors(narimatoBrand).dark.page } },
  ],
};

export default defineConfig({
  appType: 'mpa',
  plugins: [ownFonts, themeColour, react()],
  build: { rollupOptions: { input: ['index.html', 'privacy.html', 'support.html'] } },
});
