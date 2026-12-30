import '@fontsource/inter/400.css';
import '@fontsource/inter/500.css';
import '@fontsource/inter/600.css';
import '@fontsource/inter/700.css';
import '@fontsource/inter/800.css';
import '@sovereignsquad/gds-theme/styles.css';
import type { ReactNode } from 'react';
import { createRoot } from 'react-dom/client';
import {
  Anchor,
  BodyText,
  GdsInline,
  GdsLogoLockup,
  GdsProvider,
  GdsStack,
  PublicShell,
  PublicSiteFooter,
} from '@sovereignsquad/gds/client';
import { narimatoBrand } from './theme/narimato';

export const CONVERTER_URL = 'https://pixel2svg-app.vercel.app';
const CONTACT_EMAIL = 'moldovancsaba@gmail.com';
const PUBLISHER = 'Moldovan Csaba';

/** Who runs the site and the app: the one place for these details. */
export function Publisher() {
  return (
    <GdsStack gap="xs">
      <BodyText>{PUBLISHER} publishes this website and the app.</BodyText>
      <BodyText>
        Email:{' '}
        <Anchor href={`mailto:${CONTACT_EMAIL}`} underline="always">
          {CONTACT_EMAIL}
        </Anchor>
      </BodyText>
    </GdsStack>
  );
}

const pages = [
  { id: 'privacy', label: 'Privacy', href: '/privacy' },
  { id: 'support', label: 'Support', href: '/support' },
];

function Site({ page, children }: { page: string; children: ReactNode }) {
  return (
    <PublicShell
      headerBordered={false}
      brand={
        <Anchor href="/" underline="never">
          <GdsLogoLockup src="/art/icon-96.png" alt="" wordmark="narimato.com" />
        </Anchor>
      }
      navItems={pages}
      // On phones the footer carries these links: the design system's drop-down fails its own
      // accessibility scan and its sheet covers the page.
      activeNavId={page}
      footer={
        <PublicSiteFooter meta={`narimato.com is run by ${PUBLISHER}`}>
          <GdsInline gap="md">
            {pages.map(({ id, label, href }) => (
              <Anchor key={id} href={href}>
                {label}
              </Anchor>
            ))}
            <Anchor href={CONVERTER_URL}>Web converter</Anchor>
          </GdsInline>
        </PublicSiteFooter>
      }
    >
      {children}
    </PublicShell>
  );
}

export function mount(page: string, content: ReactNode) {
  createRoot(document.getElementById('root')!).render(
    <GdsProvider theme={narimatoBrand.mantineTheme} forceColorScheme="dark">
      <Site page={page}>{content}</Site>
    </GdsProvider>,
  );
}
