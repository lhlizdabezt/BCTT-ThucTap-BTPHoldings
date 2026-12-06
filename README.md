# BTP Holdings Engineering Internship Report

<p align="center">
  <a href="https://github.com/lhlizdabezt/BCTT-ThucTap-BTPHoldings/releases/latest"><img src="https://img.shields.io/github/v/release/lhlizdabezt/BCTT-ThucTap-BTPHoldings?style=for-the-badge&logo=github&label=Release" alt="Latest BTP Holdings internship report release" /></a>
  <a href="https://github.com/lhlizdabezt/BCTT-ThucTap-BTPHoldings/tags"><img src="https://img.shields.io/github/v/tag/lhlizdabezt/BCTT-ThucTap-BTPHoldings?style=for-the-badge&logo=git&label=Tag" alt="Latest repository tag" /></a>
  <img src="https://img.shields.io/badge/Internship-400%20hours-0f766e?style=for-the-badge" alt="400-hour internship" />
  <img src="https://img.shields.io/badge/Status-Completed-2563eb?style=for-the-badge" alt="Completed internship" />
</p>

<p align="center">
  <img src="assets/reviewer-card.svg" alt="BTP Holdings internship evidence card" width="100%" />
</p>

<p align="center">
  <img src="assets/btp-report-motion.gif" alt="Animated BTP Holdings internship evidence summary" width="100%" />
</p>

This repository preserves the faculty report and public evidence from a completed engineering internship at the Southern Branch of BTP Holdings. The work centered on quality-control observation, warranty-service procedures, appliance subsystems, post-repair checks, and limited device-to-application IoT testing.

## Internship record

| Field | Verified record |
|---|---|
| Student | Luong Hai Long, `22207056` |
| Program | Electronics and Telecommunications Engineering, University of Science, VNUHCM |
| Period | January 12 to April 10, 2026 |
| Duration | 400 hours |
| Technical setting | Quality control, warranty service, consumer-electronics inspection, and introductory IoT checks |
| Primary deliverable | Faculty-format internship report in Typst |
| Public language | US English README and SVG labels; the faculty submission remains in its required Vietnamese language |

## Evidence map

| Evidence | Location | What it establishes |
|---|---|---|
| Report entry point | [`main.typ`](main.typ) | Ordered assembly of the faculty report |
| Formatting and metadata | [`config.typ`](config.typ) | Page, typography, identity, and document configuration |
| Report chapters | [`src/`](src) | Internship context, weekly record, QC, warranty service, IoT exposure, outcomes, and recommendations |
| Curated photographs | [`assets/`](assets) | Appliance, PCB, workbench, office, and service-context observations |
| Source archive | [`media-archive/`](media-archive) | Original image collection retained for traceability |
| Version history | [`RELEASE_NOTES.md`](RELEASE_NOTES.md) | Public-facing changes and verification notes |

## Technical scope

- Visual and functional checks before deeper inspection.
- Identification of power, control, sensing, thermal, pump, valve, and wiring subsystems.
- Observation of induction-appliance and dishwasher assemblies.
- Warranty intake, fault recording, repeated checks, and post-repair verification.
- Limited app-to-device connectivity checks; no claim of production firmware ownership or product certification.

## Visual evidence

<table>
  <tr>
    <td width="50%"><img src="assets/control_display_module.jpg" alt="Induction-appliance power board with a heat sink, capacitors, and wires" width="100%" /><br /><sub>Heat sink, film capacitors, and wiring on the induction-appliance power board.</sub></td>
    <td width="50%"><img src="assets/connector_module.jpg" alt="PCB solder-side inspection" width="100%" /><br /><sub>Solder-side board inspection and component-layout evidence.</sub></td>
  </tr>
  <tr>
    <td width="50%"><img src="assets/power_board_close.jpg" alt="AC input-filter board with a toroidal choke and protective-earth lead" width="100%" /><br /><sub>AC input-filter board with a toroidal choke and protective-earth lead.</sub></td>
    <td width="50%"><img src="assets/dishwasher_pump_area.jpg" alt="Induction coil and power-stage inspection" width="100%" /><br /><sub>Induction coil and adjacent power-stage inspection.</sub></td>
  </tr>
  <tr>
    <td width="50%"><img src="assets/workshop_overview.jpg" alt="Dishwasher pumps hoses sensors and wiring" width="100%" /><br /><sub>Dishwasher pumps, hoses, sensors, and wiring.</sub></td>
    <td width="50%"><img src="assets/board_wiring_close.jpg" alt="Solenoid valve and hose connection" width="100%" /><br /><sub>Solenoid valve and hose connection under inspection.</sub></td>
  </tr>
</table>

## Build the report

Install Typst 0.15 or later, then run from the repository root:

```powershell
typst compile --font-path fonts --root . main.typ BTP-Holdings-Internship-Report.pdf
```

Run from the repository root so the report can resolve the bundled Times fonts and figures. The build produces a 61-page PDF. Check the cover and chapter headings before comparing the original internship observations with the published report.

## Release Downloads

| Artifact | Purpose |
|---|---|
| [Compiled internship report](https://github.com/lhlizdabezt/BCTT-ThucTap-BTPHoldings/releases/latest/download/BTP-Holdings-Internship-Report.pdf) | Faculty-format 61-page report |
| [Source snapshot](https://github.com/lhlizdabezt/BCTT-ThucTap-BTPHoldings/releases/latest/download/BCTT-ThucTap-BTPHoldings-source-v1.1.2.zip) | Full tracked report source, curated assets, fonts, and media archive |
| [Motion summary](https://github.com/lhlizdabezt/BCTT-ThucTap-BTPHoldings/releases/latest/download/btp-report-motion.gif) | Concise public evidence overview |
| [Reviewer card](https://github.com/lhlizdabezt/BCTT-ThucTap-BTPHoldings/releases/latest/download/reviewer-card.svg) | Stable English review card |
| [Portfolio SVG](https://github.com/lhlizdabezt/BCTT-ThucTap-BTPHoldings/releases/latest/download/portfolio-motion.svg) | Stable profile embed |

## Review order

1. Read `src/04_chuong_1.typ` and `src/05_chuong_2.typ` for the organization, objectives, and weekly record.
2. Review `src/06_chuong_3.typ` and `src/07_chuong_4.typ` for QC and warranty-service evidence.
3. Read `src/08_chuong_5.typ` for the explicitly limited IoT scope.
4. Compare report references with the curated and archived photographs.
5. Use the latest release or tag when a stable review point is required.

## Scope and privacy

This is a student internship record, not a BTP Holdings service manual or a claim of production ownership. Public statements are limited to the report and checked-in evidence. Business data not needed to explain the technical work is intentionally excluded.

## FAQ

| Question | Answer |
|---|---|
| Is the internship complete? | Yes. The documented period ended on April 10, 2026. |
| Is the report source in English? | The GitHub guide is in US English. The faculty submission remains in Vietnamese to preserve the required academic deliverable. |
| What should an engineering reviewer inspect first? | The QC and warranty chapters, then the six curated images above and the matching source archive. |

<details>
<summary>Contact and professional links</summary>

| Channel | Link |
|---|---|
| GitHub | [lhlizdabezt](https://github.com/lhlizdabezt) |
| LinkedIn | [linkedin.com/in/lhlizdabezt](https://www.linkedin.com/in/lhlizdabezt) |
| Facebook | [facebook.com/wageseadrake](https://www.facebook.com/wageseadrake) |
| Instagram | [instagram.com/lhlizdabezt](https://www.instagram.com/lhlizdabezt) |
| YouTube | [youtube.com/@lhlizdabezt](https://www.youtube.com/@lhlizdabezt) |
| TikTok | [tiktok.com/@wageseadrake](https://www.tiktok.com/@wageseadrake) |
| Email | [22207056@student.hcmus.edu.vn](mailto:22207056@student.hcmus.edu.vn), [luonghailong.work@gmail.com](mailto:luonghailong.work@gmail.com) |
| Phone | [+84 988 114 708](tel:+84988114708) |

</details>
