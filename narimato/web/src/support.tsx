import { ArticleShell, BodyText, GdsStack, SectionTitle } from '@sovereignsquad/gds/client';
import { mount, Publisher } from './site';

const questions = [
  ['Is the app out?', 'Not yet, and there is no date.'],
  ['What will it cost?', 'Nothing. It is free, with no ads and no purchases.'],
  ['Which iPhones will it run on?', 'iPhones with iOS 18 or later.'],
  [
    'Why will my photo look flat?',
    'The SVG is made of flat colour shapes. A plain background and even light give the cleanest result.',
  ],
];

mount(
  'support',
  <ArticleShell title="Support" lead="Answers about narimato.com for iPhone.">
    <GdsStack gap="md">
      {questions.map(([question, answer]) => (
        <GdsStack key={question} gap="xs">
          <SectionTitle>{question}</SectionTitle>
          <BodyText>{answer}</BodyText>
        </GdsStack>
      ))}
      <SectionTitle>Contact</SectionTitle>
      <Publisher />
    </GdsStack>
  </ArticleShell>,
);
