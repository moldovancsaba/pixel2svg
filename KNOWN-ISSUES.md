# Known limits and fixed bugs

This is the one place for both. Open problems and planned work are tracked as
[issues](https://github.com/moldovancsaba/pixel2svg/issues).

## Limits

### Input

- PNG, JPEG and WebP only. HEIC, GIF, AVIF and SVG are refused. Of an animated image, only
  the first frame is converted.
- At most about 16.7 million pixels in total, the area of 4096 × 4096. So 8000 × 2000 is
  accepted.
- Uploads of up to 4 MB on Vercel and 20 MB elsewhere. Vercel itself refuses requests over
  4.5 MB and answers in plain text, not JSON.

### Result

- Gradients, soft shadows and textures become bands of flat colour.
- A picture with very many colours can still lose a small area to a neighbouring colour.
  Raise **Max colours** above the default of 24.
- A small, blurred spot, such as a glow, has no solid area to take a colour from. It can
  come out in a neighbouring colour, whatever **Max colours** is set to.
- Lines 1 pixel wide with soft edges can be partly lost.
- **Remove plain background** removes only the plain area that touches the image edges.
  Shadows, and areas enclosed by the artwork, stay.
- Photos give very large files.

### Speed and memory

- On the live site at the default 24 colours, a 3.4 megapixel picture took 23 seconds and
  a 4096 × 4096 one took 2 minutes. More colours take longer. Give a client at least 180
  seconds.
- The most memory measured was 2.1 GB, for 4096 × 4096 pixels of random noise on a Mac.

### Service

- The live site allows 10 conversions a minute from one IP address, then answers `429` for
  the rest of that minute. People behind one shared address share the 10. This does not stop
  someone who uses many addresses.
- The limit is a rule in the host's firewall, not part of the code, so a copy hosted
  elsewhere has no limit until you set one up.
- No API key is asked for unless `API_KEYS` is set.
- `/api/v1/health` answers `GET` only. A `HEAD` request gets `405`.

## Fixed bugs

Fixed on 2026-12-12 and 13. A test name means a test now guards the fix.

| What went wrong | Why | Fix | Test |
|---|---|---|---|
| Soft edges came out ragged and translucent areas solid | The tracer handles partial transparency poorly | Reduce the image to flat layers and trace plain masks | `test_keeps_translucency` |
| A noisy gradient collapsed into one colour | No single colour was popular enough to be picked | Keep adding colours while much of the image is poorly matched | `test_gradient_noise_keeps_several_colours` |
| A small red tongue turned orange | Only widespread colours were picked | A small but solid area now counts as a colour | `test_keeps_the_colour_of_a_small_detail` |
| Specks and notches along outlines | Blended edge pixels were taken for a third colour | `_remove_fringes` gives them to a neighbouring colour | `test_blurred_edges_do_not_pick_up_a_third_colour` |
| Thin lines disappeared while fixing the specks | Smoothing at original size, and a speck filter that was too large | Smooth only enlarged images and drop only tiny patches | `test_keeps_hairlines_in_large_images` |
| Fragments around blurry edges | The faint tail of a soft edge looked like a flat area | Faint pixels no longer count as a real area | `test_the_faint_tail_of_a_soft_edge_is_not_a_colour` |
| A 16-bit grey PNG came out all white | Reducing it to 8 bits clipped every value | Keep the high byte | `test_reads_16_bit_grey` |
| A crafted PNG with a huge text block caused a server error | The error it raised was not caught | It is refused like any unreadable file | `test_refuses_a_text_block_too_large_to_unpack` |
| A JPEG from a phone was refused | Only PNG was accepted | Accept JPEG and WebP | `test_reads_jpeg_the_way_up_it_was_taken` |
| A small green figure came out blue | Widespread areas, several in near-identical shades, took all 16 colours | The default is now 24 | `test_default_keeps_a_small_area_among_many_colours` |
| An open web page showed "Not Found" | `/convert` was removed while open pages still called it | The address answers again | `test_old_address_still_works_but_is_not_advertised` |
