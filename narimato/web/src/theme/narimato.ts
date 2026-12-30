import { createBrandTheme, gdsSpace } from '@sovereignsquad/gds/server';

// Narimato's artwork as a brand theme: night colours sampled from the logo, square corners, flat
// steps of colour instead of shadows. One dark look, so both schemes hold the same values.
const magenta = '#92236d';
const blue = '#2b5384';
const cyan = '#8dd8e7';
const ink = '#0f1526';
const panel = '#162036';
const edge = '#2a3356';
const text = '#e9ecf5';
const soft = '#c3c9dc';
const white = '#ffffff';

const oneLook = (variables: Record<`--gds-${string}`, string>) =>
  Object.fromEntries(Object.entries(variables).flatMap(([name, value]) => [[name, value], [`${name}-dark`, value]]));

const step = (width: string, colour: string) => `${width} ${width} 0 ${colour}`;
const none = { kind: 'none' } as const;
const panelShadow = { kind: 'shadow', value: `${step('6px', magenta)}, ${step('12px', blue)}` } as const;
const buttonShadow = { kind: 'shadow', value: step('5px', cyan) } as const;

// Art traced by our own converter (web/design.py). The design system has no theme setting for
// pictures behind the page, the header or a button, so they are the overrides below.
const page = 'var(--gds-bg-page)';
const layer = (name: string, edge: string) => `url(/design/${name}.svg) ${edge} center / max(100%, 900px) auto no-repeat`;

export const narimatoBrand = createBrandTheme({
  roles: {
    // Step 7 fills buttons. Links and outlines take step 4 on a dark page.
    primary: ['#ffeaf3', '#fcd3e4', '#f7a8c8', '#f17aaa', cyan, '#e93c80', '#c0306c', magenta, '#7a1f66', '#5b2a7a'],
    accent: cyan,
    page: ink,
    surface: ink,
    text,
    textSecondary: soft,
  },
  primaryShade: 7,
  cssVariables: oneLook({
    '--gds-bg-inverse': panel,
    '--gds-text-on-inverse': text,
    '--gds-border-card': edge,
    '--gds-focus-ring': white,
    '--gds-vibe-focus': white,
  }),
  axes: {
    shape: {
      scale: { none: '0', xs: '0', sm: '0', md: '0', lg: '0', xl: '0', pill: '0' },
    },
    elevation: {
      steps: { 0: none, 1: buttonShadow, 2: panelShadow, 3: panelShadow, 4: panelShadow },
      roles: { card: 2, panel: 2 },
    },
    surface: { controlStrokeWidth: '0px' },
  },
  designRuleProfile: {
    colorProportion: { rule: 'none', classification: { dominant: [], secondary: [], accent: [] } },
    colorHarmony: 'custom',
    typeScale: { ratio: 1.25 },
    contrastTarget: 'AA',
  },
  strict: true,
  overrides: {
    colors: {
      dark: [text, '#d5daea', soft, '#6d7699', edge, '#1f2844', panel, ink, '#0b101f', '#070a14'],
    },
    components: {
      Paper: { defaultProps: { shadow: 'var(--gds-elevation-panel)' } },
      Button: {
        styles: {
          root: {
            background: 'url(/design/button.svg) center / 100% 100% no-repeat var(--gds-brand-primary)',
            boxShadow: 'var(--gds-elevation-1)',
          },
        },
      },
      AppShell: {
        styles: {
          header: { background: `url(/design/stripe.svg) bottom / 100% 6px no-repeat ${page}` },
          main: {
            background: `${layer('city', 'bottom')}, ${layer('sky', 'top')}, ${page}`,
            paddingBottom: `calc(${gdsSpace('3xl')} * 3)`, // the footer stays above the roofs
          },
        },
      },
      // A jump to a section lands below the fixed header, not under it.
      Title: { styles: { root: { scrollMarginTop: `calc(var(--app-shell-header-offset) + ${gdsSpace('md')})` } } },
    },
  },
});
