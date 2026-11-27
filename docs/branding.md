# Patchtato branding

## README banner

The [current Patchtato banner](../assets/patchtato-banner-v2.png) uses a goofy potato
mascot, crooked patched glasses, oversized blue sneakers and a checked clipboard.
Its speech bubble says “Show me the tests.” The primary tagline and coding-agent
names remain readable, alongside “Stupid name. Serious engineering.”
It was redesigned with the built-in image-generation tool from the
[saved version 2 prompt](../assets/patchtato-banner-v2-prompt.txt), using the earlier
banner as its reference. It contains no rankings, certifications or third-party logos.
The [earlier technical banner](../assets/patchtato-banner.png) and its
[prompt](../assets/patchtato-banner-prompt.txt) remain available.
Both PNGs are separate from the original hand-authored SVG mascot described below.

The public candidate is **Patchtato**, an open-source skill by Rancang in `25ftt1014/patchtato-skill`, with identifier `patchtato` and canonical directory `skills/patchtato/`. The project was prototyped under **Slopmop**; the original artwork and earlier wording below retain that provenance. The public README leads with Patchtato. Keep engineering documentation direct, factual, and professional.

## Approved language

| Role | Exact wording |
| --- | --- |
| Primary tagline | Write less. Verify more. |
| Marketing line | Your agent writes slop. Patchtato has standards. |
| Secondary line | Stupid name. Serious engineering. |
| Attribution | Patchtato, an open-source project by Rancang. |

The primary tagline is the default companion to the name. Use one supporting line at a time. Keep this wording, punctuation, and capitalization intact. Taglines express the project's intent; technical claims still require evidence.

## Mascot source

![Slopmop mop mascot](../assets/slopmop.svg)

The editable source is [assets/slopmop.svg](../assets/slopmop.svg). This original artwork was hand-authored as SVG for this project. Its geometry depicts a narrow handle, a mint head band, a rounded string fringe, and a small face. No existing image, downloaded asset, stock icon, remote reference, font, or bitmap was used to construct it. The unrelated root file `download.svg` was not consulted and is not the source of this mascot.

The SVG uses a transparent background and a `0 0 128 128` view box. It contains only static vector shapes and accessible title and description elements. Preserve those elements when embedding the SVG inline; when using an image element, supply a concise alt description such as “Slopmop mop mascot.” Use empty alt text when the adjacent wordmark already communicates the same information and the image is decorative.

## Palette and contrast

| Color | Value | Use |
| --- | --- | --- |
| Ink | `#19353b` | Outlines, handle, face; dark text on light surfaces |
| Mint | `#39c6a2` | Decorative grip and head band |
| Ivory | `#fff7e9` | Fringe and optional light display surface |

On light pages, place the transparent artwork on white or ivory. The ink supplies the visible silhouette and facial detail, with contrast ratios of 13.01:1 on white and 12.23:1 on ivory. Mint is an accent; do not use it for body text or as the only boundary between meaningful controls. Keep text and interface controls separate from the illustration and check their own contrast requirements.

On dark pages, place the unchanged mascot on a white or ivory tile with clear padding. The ink outline needs that light surface to stay visible. Do not place this source directly on a dark field or invert the whole SVG: either would change the intended outline or palette. A future dark-specific variant should retain a clearly contrasting silhouette and be reviewed at its intended display size.

## Sizing and placement

Use the mascot at 64 CSS pixels or larger when the face should remain legible; 128 pixels is the reference size. At smaller sizes, treat it as a decorative mark and verify the result visually. Keep its square aspect ratio and at least one handle-width of clear space around it. Do not stretch, crop the fringe, add effects, animate it, or replace the face with status information. Pair it with ordinary readable text rather than putting a wordmark inside the SVG.

## Provenance and attribution

The source artwork is distributed under the owner-approved [MIT License](../LICENSE), copyright 2026 Rancang and contributors. Retain the license notice when redistributing covered material. Credit the project as “Patchtato, an open-source project by Rancang.” Do not imply endorsement of a derivative or a third-party service.

This guide records the chosen identity and the provenance of this original asset. It does not assert trademark availability, registration, exclusivity, or legal clearance for the name or taglines. Publication and any needed name review remain separate decisions.
