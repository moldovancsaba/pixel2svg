import { Anchor, ArticleShell, BodyText, GdsStack, SectionTitle } from '@sovereignsquad/gds/client';
import { CONVERTER_URL, mount, Publisher } from './site';

mount(
  'privacy',
  <ArticleShell title="Privacy" lead="What happens to your pictures and data." meta="Last updated 13 December 2026">
    <GdsStack gap="md">
      <SectionTitle>This website</SectionTitle>
      <BodyText>
        This website sets no cookies and has no analytics, ads or forms. Our hosting provider, Vercel, in the United States,
        receives your IP address and browser details to deliver the pages, and may keep them in server logs.
      </BodyText>

      <SectionTitle>The iPhone app (not released yet)</SectionTitle>
      <BodyText>This is how we are building it.</BodyText>
      <BodyText>
        Photos are converted on your iPhone. The app has no account, analytics, ads or tracking, and makes no network
        requests of its own.
      </BodyText>
      <BodyText>
        The camera is used only to take a photo you want to convert. If you use iCloud Drive, Apple syncs your saved SVG
        files under your Apple Account, and downloads any iCloud photo you pick.
      </BodyText>
      <BodyText>
        If you allow it in your iPhone settings, Apple gives developers crash reports and usage figures.
      </BodyText>

      <SectionTitle>The web converter</SectionTitle>
      <BodyText>
        <Anchor href={CONVERTER_URL} underline="always">
          pixel2svg
        </Anchor> runs on a server. It does not keep your pictures or the results.
        A large upload is held in a temporary file only while it is converted.
      </BodyText>

      <SectionTitle>Who runs this</SectionTitle>
      <Publisher />

      <SectionTitle>Your rights</SectionTitle>
      <BodyText>
        Write to us to ask what data we hold about you, or to have it deleted. You can also complain to Hungary&apos;s data
        protection authority, NAIH (naih.hu).
      </BodyText>
    </GdsStack>
  </ArticleShell>,
);
