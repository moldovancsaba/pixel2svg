import {
  Anchor,
  BodyText,
  Button,
  GdsGrid,
  GdsInline,
  GdsStack,
  MediaWithFallback,
  MetadataText,
  PageHeader,
  SectionPanel,
  SectionTitle,
} from '@sovereignsquad/gds/client';
import examples from './examples.json';
import { CONVERTER_URL, mount } from './site';

const LICENCE_URL = 'https://creativecommons.org/publicdomain/zero/1.0/';

const uses = [
  {
    title: 'A stand-in for a prop',
    text: 'Photograph an object against a plain background and work with the vectors until the real artwork exists.',
  },
  {
    title: 'Shapes from real things',
    text: 'Turn a product or a pet into flat shapes for a sticker, a layout or a mock-up.',
  },
  {
    title: 'Straight into your work',
    text: 'Send the SVG to Files or a design app from the share sheet, or use it in a Shortcuts automation.',
  },
];

type Name = keyof typeof examples;

const galleries: { id: string; title: string; text: string; items: [Name, string, string][] }[] = [
  {
    id: 'paintings',
    title: 'Paintings and drawings',
    text: 'For a picture on paper: photograph it, and keep it as artwork that stays sharp at any size.',
    items: [
      ['family', 'Family', 'a painted family of three holding hands under a sun and a rain cloud'],
      ['rocket', 'Rocket', 'a painted rocket flying between stars, planets and a crescent moon'],
      ['monster', 'Monster', 'a painted furry orange monster with three eyes and two horns'],
    ],
  },
  {
    id: 'objects',
    title: 'Objects for layouts and mock-ups',
    text: 'For design work: photograph an object against a plain background and get it cut out, in flat shapes.',
    items: [
      ['orange', 'Orange', 'an orange with a leaf'],
      ['padlock', 'Padlock and keys', 'a brass padlock and two keys'],
      ['mug', 'Mug', 'a white mug'],
    ],
  },
];

mount(
  'home',
  <GdsStack gap="xl">
    <GdsGrid columns={{ base: 1, md: 2 }} gap="xl">
      <GdsStack gap="md">
        <PageHeader
          eyebrow="Coming to iPhone"
          title="Photos into vectors"
          description="narimato.com is an iPhone app we are building: take a photo and get an SVG you can scale and edit."
        />
        <BodyText>Free. No ads. No account. Your photos stay on your iPhone.</BodyText>
        <BodyText>
          Expect a draft, not a finished drawing: shapes come out in flat colours, without gradients.
        </BodyText>
        <GdsInline gap="lg">
          <Button component="a" href="#paintings">
            See real results
          </Button>
          <Button component="a" href={CONVERTER_URL}>
            Try the web converter
          </Button>
        </GdsInline>
      </GdsStack>
      <GdsStack gap="xs">
        <MediaWithFallback
          src="/art/narimato.svg"
          ratio={1}
          alt="Narimato, a smiling character with blue hair in a rainy city at night. The right half of the picture turns into vector outlines with anchor points."
        />
        <MetadataText>Narimato, traced by our own converter.</MetadataText>
      </GdsStack>
    </GdsGrid>

    <GdsGrid columns={{ base: 1, md: 3 }} gap="xl">
      {uses.map(({ title, text }) => (
        <SectionPanel key={title} title={title} titleOrder={2}>
          <BodyText>{text}</BodyText>
        </SectionPanel>
      ))}
    </GdsGrid>

    {/* The jump from the button above must land below the fixed header. */}
    {galleries.map(({ id, title, text, items }) => (
      <GdsStack key={id} gap="md">
        <SectionTitle id={id}>{title}</SectionTitle>
        <BodyText>{text}</BodyText>
        <GdsGrid columns={{ base: 1, md: 3 }} gap="xl">
          {items.map(([name, label, description]) => (
            <SectionPanel key={name} title={label} titleOrder={3}>
              <GdsStack gap="xs">
                <MetadataText>Photo</MetadataText>
                <MediaWithFallback src={`/examples/${name}.jpg`} ratio={examples[name].photoRatio} alt={`Photo of ${description}.`} />
                <MetadataText>SVG</MetadataText>
                <MediaWithFallback src={`/examples/${name}.svg`} ratio={examples[name].ratio} alt={`The SVG made from that photo: ${description}.`} />
                <MetadataText>
                  {`${examples[name].shapes.toLocaleString('en')} shapes, ${examples[name].kilobytes.toLocaleString('en')} KB`}
                </MetadataText>
                <GdsInline gap="md">
                  <Button component="a" href={`/examples/${name}.svg`} download={`narimato-${name}.svg`} aria-label={`Download SVG: ${label}`}>
                    Download SVG
                  </Button>
                </GdsInline>
              </GdsStack>
            </SectionPanel>
          ))}
        </GdsGrid>
      </GdsStack>
    ))}

    <SectionPanel title="Use these pictures as you like" titleOrder={2}>
      <GdsStack gap="xs">
        <BodyText>
          The six photos above and their SVG files are released under{' '}
          <Anchor href={LICENCE_URL} underline="always">
            CC0 1.0
          </Anchor>
          : use them for anything, also commercially, without asking or naming us. The Narimato character is not part of this.
        </BodyText>
        <BodyText>
          They are real results from our converter. Before converting, the sheet or the object was cut out of the photo with
          Apple&apos;s image tools, as the app will do.
        </BodyText>
      </GdsStack>
    </SectionPanel>

    <SectionPanel title="Have flat artwork? Convert it today" titleOrder={2}>
      <GdsStack gap="md">
        <BodyText>
          Our web converter, pixel2svg, turns logos, stickers, paintings and photos of objects into SVG in your browser.
          Your picture is sent to a server to be converted and is not kept.
        </BodyText>
        <GdsInline gap="md">
          <Button component="a" href={CONVERTER_URL}>
            Open the web converter
          </Button>
        </GdsInline>
      </GdsStack>
    </SectionPanel>
  </GdsStack>,
);
