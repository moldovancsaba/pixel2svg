import { createPublicBrandTheme } from '@sovereignsquad/gds/client';

// Narimato's artwork as a theme: night colours sampled from the logo, square corners, and art
// traced by our own converter (web/design.py) wherever a gradient would be. One dark look.
const ink = '#0f1526';
const panel = '#162036';
const edge = '#2a3356';
const text = '#e9ecf5';
const soft = '#c3c9dc';
const cyan = '#8dd8e7';
const magenta = '#92236d';
const blue = '#2b5384';
const white = '#ffffff';

const square = '0';
const corners = ['xs', 'sm', 'md', 'lg', 'xl', 'pill', 'card', 'panel', 'surface', 'button', 'input', 'chip', 'badge', 'pin', 'modal', 'sheet', 'image', 'avatar', 'thumbnail'];
const roles = {
  'bg-page': ink,
  'bg-canvas': ink,
  'bg-surface': panel,
  'bg-card': panel,
  'border-card': edge,
  'text-body': text,
  'text-primary': text,
  'text-meta': soft,
  'text-secondary': soft,
};
const variables = Object.fromEntries([
  ...Object.entries(roles).flatMap(([role, value]) => [
    [`--gds-${role}`, value],
    [`--gds-${role}-dark`, value],
  ]),
  ...corners.map((corner) => [`--gds-radius-${corner}`, square]),
  // The design system draws its focus ring in the light scheme's text colour: invisible on navy.
  ['--gds-vibe-focus', white],
  ['--gds-focus-ring', white],
]);

// One picture for every page that fits a phone as well as a desktop.
const layer = (name: string, edgeOfPage: string) => `url(/design/${name}.svg) ${edgeOfPage} center / max(100%, 900px) auto no-repeat`;

export const narimatoTheme = createPublicBrandTheme({
  overrides: {
    primaryColor: 'neon',
    primaryShade: 7,
    defaultRadius: 0,
    radius: { xs: square, sm: square, md: square, lg: square, xl: square },
    colors: {
      neon: ['#ffeaf3', '#fcd3e4', '#f7a8c8', '#f17aaa', '#ec5693', '#e93c80', '#d53576', '#c0306c', magenta, '#5b2a7a'],
      dark: [text, '#d5daea', soft, '#6d7699', edge, '#1f2844', panel, ink, '#0b101f', '#070a14'],
    },
    components: {
      AppShell: {
        styles: {
          header: { background: `url(/design/stripe.svg) bottom / 100% 6px no-repeat ${ink}`, borderBottom: square },
          main: {
            background: `${layer('city', 'bottom')}, ${layer('sky', 'top')}, ${ink}`,
            paddingBottom: 'calc(var(--mantine-spacing-xl) * 6)', // the footer stays above the roofs
          },
        },
      },
      // A rectangle filled with the traced bands, on a hard cyan step.
      Button: {
        styles: {
          root: {
            background: `url(/design/button.svg) center / 100% 100% no-repeat ${magenta}`,
            border: square,
            color: white,
            boxShadow: `5px 5px 0 ${cyan}`,
          },
        },
      },
      // Panels cast two flat steps of colour instead of a soft shadow.
      Paper: {
        styles: {
          root: { background: panel, borderColor: edge, boxShadow: `6px 6px 0 ${magenta}, 12px 12px 0 ${blue}` },
        },
      },
      Anchor: { styles: { root: { color: cyan } } },
      // A jump to a section lands below the fixed header, not under it.
      Title: { styles: { root: { scrollMarginTop: 'calc(var(--app-shell-header-offset) + var(--mantine-spacing-md))' } } },
    },
    other: { gdsCssVariables: variables },
  },
});
