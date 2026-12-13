# narimato.com website

The home, privacy and support pages of the iPhone app. A static site built with the
[General Design System](https://github.com/sovereignsquad/general-design-system). Its look
([docs/brand.md](../docs/brand.md#look)) is set only in `src/theme/narimato.ts`.

```bash
npm install
npm run dev
```

The pictures are made with our converter, [pixel2svg](https://github.com/moldovancsaba/pixel2svg),
at the root of this repository, with its Python environment (`$PY` below):

```bash
$PY design.py --engine ../..                              # public/design/, committed
$PY art.py <folder with the character artwork> ../..      # public/art/
$PY examples.py <folder with the example photos> --engine ../..   # public/examples/
```

`examples.py` needs macOS and Xcode: it cuts out the sheet or the object with Apple Vision
(`vision.swift`), as the app will.

Checks, then build:

```bash
npm run lint
npm run gds
npm run build
```

The owner's pictures (`public/art/`, `public/examples/`) are not committed. Deploy from a
machine that has them:

```bash
vercel deploy --prod
```

Hosting and addresses: [docs/website.md](../docs/website.md).
