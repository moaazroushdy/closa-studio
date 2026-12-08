# Renders - the LinkedIn motion set

Rendered 8 Dec 2026 from `motion/` by `render.py`. The bytes live in the Drive folder **Closa studio media**; this file holds the checksums, as the repo holds decisions rather than media.

Every clip: 1080x1080, H.264 High, yuv420p, no audio track, `+faststart`. Each is a clean loop, first frame to last.

| File | What it shows | Length | Size | sha256 | Drive |
|---|---|---|---|---|---|
| `motion-service-queue.mp4` | service-queue, English labels | 4 s | 175,447 B | `a87a93976c6234f0f08b3815914418936066834c41ce73ce416d8f0903035d67` | [open](https://drive.google.com/file/d/1vvWcvbLgrW8Zy_hTDqwQGB09jhphQH8h/view?usp=drivesdk&authuser=moaazconsultant%40gmail.com) |
| `motion-service-queue-ar.mp4` | service-queue, Arabic labels, mirrored to read right to left | 4 s | 174,232 B | `ba99fc906a91b7138e0368e3a9c5eea0375019d29c535b7a3c532c7a1d7d7f67` | [open](https://drive.google.com/file/d/1KMPWfINmfTar69kZJxXxqY7diaI2jPmi/view?usp=drivesdk&authuser=moaazconsultant%40gmail.com) |
| `motion-refactor.mp4` | refactor: four components tangled, then re-layered | 5 s | 303,422 B | `0b3195d50ae269d9f67a2ff3d6075486bd7c5d43baaf7900893c69a01bc18d27` | [open](https://drive.google.com/file/d/1XSDeVYCHF1yWX6S6eS__fO_2VYf5Lh3m/view?usp=drivesdk&authuser=moaazconsultant%40gmail.com) |
| `motion-stack.mp4` | stack: a write walks down four layers, an ack walks back up | 4 s | 208,186 B | `ff88f0f5196cfee5effd5d113f43d9a6f36a7a3ca0759faf0164ecaf7f63d8d2` | [open](https://drive.google.com/file/d/1abV38AIhaZRnd5yf0az-sf6QCTvrg4Yf/view?usp=drivesdk&authuser=moaazconsultant%40gmail.com) |
| `motion-outbox.mp4` | outbox: the row and the intent commit together, a poller publishes and marks it sent | 5 s | 221,206 B | `49d5bf0f9d7c2336bba114e8010c880e793f0c319e5d428811a228ac247692e7` | [open](https://drive.google.com/file/d/1xjqEBWw_R8J9V3pXdWO1ksPvkx0ODMu5/view?usp=drivesdk&authuser=moaazconsultant%40gmail.com) |

## Stills

One frame per variant, for anywhere video will not play. Same size, same colours.

| File | Still of | Size | sha256 | Drive |
|---|---|---|---|---|
| `motion-service-queue.png` | service-queue | 120,225 B | `60db92ae1f1e9537e3fb6e434c364d2d3ba5ddc56ba5f560a2f90c39d0a6be4a` | [open](https://drive.google.com/file/d/1DLYGncnh3nu0VZkuDh9-2xGAAzdM9gcz/view?usp=drivesdk&authuser=moaazconsultant%40gmail.com) |
| `motion-service-queue-ar.png` | service-queue | 106,819 B | `e964c825f0d59afd4326f7b1d6a3922677f5874e6983244e83c361f98569e33e` | [open](https://drive.google.com/file/d/1QrNwrx72dbaUQt--760pTMZeiKNUoY7z/view?usp=drivesdk&authuser=moaazconsultant%40gmail.com) |
| `motion-refactor.png` | refactor | 138,468 B | `f2df221daf4ed755578d48f13dd1f305d730e13078fa4a57691e920620899f05` | [open](https://drive.google.com/file/d/1rxGthb3d0mD7vgcf9Su_npxzgOup69np/view?usp=drivesdk&authuser=moaazconsultant%40gmail.com) |
| `motion-stack.png` | stack | 155,363 B | `75d9d67cb49bc4a889798e3031e428362f3544fa80efcd56bc6c533a0c9ac3fe` | [open](https://drive.google.com/file/d/1eNwu84qmxr4Pr1GdGGZ6IW9-vtTW_41A/view?usp=drivesdk&authuser=moaazconsultant%40gmail.com) |
| `motion-outbox.png` | outbox | 139,434 B | `74996453901cac25eca5a461c97dbace9204e8e168924af491c277948a62e4fc` | [open](https://drive.google.com/file/d/1A_f_Q8wCqj6kN1O9fypzRTprYLPBLcs7/view?usp=drivesdk&authuser=moaazconsultant%40gmail.com) |

## To re-render with different content

Edit the labels in `specs.json` and run `python3 motion/render.py <name>`. The hashes above go stale the moment anything changes, so re-upload and rewrite this table rather than leaving an old hash next to a new file.
