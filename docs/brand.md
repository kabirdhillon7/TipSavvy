# TipSavvy brand

These rules keep the app, the site, the App Store page and any future widget looking like one thing. Read this before you change a color, a font or how a screen looks.

## The idea

**A receipt that does the math, so everyone pays their fair share.**

_(Proposed. Other options: "Split the bill in seconds, fairly, and keep it on your phone." / "The tip and the split, worked out before the server comes back.")_

The icon is a receipt with a torn edge and a big green percent sign. The App Store screenshots run a receipt tape across all the shots. The app is the receipt you'd want to have: clear figures, nothing extra, and the green says where to tap. Every visual choice should support one of two things: it's a receipt, and the math is clear.

The App Store subtitle, "Tip & Split Bills Fast", says what the app does. The idea above says why it looks the way it does.

Keep privacy claims to what the privacy policy (in the app under Settings, and hosted for App Store Connect) says: no account, nothing asked about you, saved calculations stay on your device, no third-party analytics or crash reporting. Don't write "works offline", "no data ever leaves your phone" or anything the policy doesn't say.

## Color

There's one brand color, green. Everything else is paper and neutrals.

| Role | Color | Where | How much |
| --- | --- | --- | --- |
| Surface | `Palette.surface` (#F1F4F1, dark #111412) | Screen backgrounds, behind Lists and Forms | About 60% |
| Card | `Palette.card` (#FFFFFF, dark #1B1F1C) | Cards on the surface (the receipt paper) | |
| Ink | `.primary` | Every money figure, titles, body text | About 30%, with the neutrals below |
| Secondary text | `Palette.secondaryText` (#5F6863, dark #A0A8A2; darker or lighter with Increase Contrast) | Captions, section headers, labels. System `.secondary` is 3.4:1 on white, too light. | |
| Accent | The selected `AppTheme`, green by default (#007F3D, dark #21985C). The `AccentColor` asset is the same green. | **Things you can tap**: buttons, the slider, the selected tip row, the tab bar, the focused bill field, "Add Tax" | About 10% |
| Neutral action | `Palette.neutralAction` (#5E6862) | A tappable action that isn't the main one, like Rename in a swipe | |
| Error | `Palette.errorText` (#C62828, dark #FF6961), system red for Delete | Validation messages and delete only. Never decoration. | |
| Shadow | `Palette.shadow` (#041F0E, the icon's own shadow color) at low opacity | Every shadow | |
| Launch | `LaunchBackground` (#3B874A, dark #16301F) | The launch screen behind the icon | |

Rules:
- **The accent marks what can be tapped.** Totals, per-person amounts, the receipt total and the spending chart are in ink, not green. Size and weight make them stand out. A green number looks like a button.
- **Themes swap the accent, nothing else.** Green, blue, pink, orange and purple each pass 4.5:1 on white, on the surface and on dark cards. A new theme has to pass the same checks (see the comment on `AppTheme.accentColors`).
- **Greys lean green.** Neutrals take a little of the brand green. Avoid pure grey, and never pure black, in dark mode too.
- **One shadow color.** Use `Palette.shadow`, never `.black`.
- **Never color alone.** The selected tip row has a checkmark and the selected trait. Errors carry an icon. Toasts have an icon and words.
- Text needs 4.5:1 contrast, icons and controls 3:1. See [AccessibilityChecklist.md](AccessibilityChecklist.md).

## Type

- **SF** (system) in the app, with Dynamic Type. Money is `.monospacedDigit()` so figures don't jump as they change.
- **SF Pro Rounded** for App Store headlines and the site, matching the friendly round percent sign. On the site, self-host it or use the system's `ui-rounded`. Don't load fonts from Google Fonts or any other third party.

## The visual world

This is what makes TipSavvy look like TipSavvy and not any calculator.

- **Receipt paper**: white or pale green-white paper, with a torn zigzag edge at the bottom. Faint green rules stand in for printed lines.
- **The percent sign**: thick, rounded strokes in brand green. It's the logo and it's on the paper, not floating.
- **Calm**: one figure leads each screen (the total, or what each person pays). Everything else is quieter.
- Liquid Glass only on things that float (the pinned totals bar, toasts, controls). Cards are opaque paper.

Don't:
- Use green on a label, chip or number that does nothing.
- Draw coins, cash, piggy banks, gold or a "fintech" green-to-teal gradient.
- Add extra hues for variety (the swipe actions used to be teal and blue).
- Tilt or sketch the screenshots. Keep them straight and sharp.

## Where it shows up

- **App:** the calculator, Saved Tips, the saved detail receipt, Settings.
- **Widgets:** none yet. If one is added: card background, ink figures, accent only on the button.
- **Site:** proposed at `tipsavvy.kabirapps.workers.dev`, on the surface color with receipt paper cards and the icon. It replaces the Google Site.
- **App Store screenshots:** `AppStoreScreenshots/`. A pale green ground (#EAF4EC), dark green headlines and a receipt tape running across the shots.

## Checking a change

- **Greyscale:** turn the screenshot black and white. The Save button and the selected tip should still stand out, and the totals should still lead.
- **Default looks:** generated designs drift toward a few looks: cream, terracotta, a serif name and line-drawn icons; a purple-to-blue gradient; one letter in a circle; black and gold. Green money apps add a fifth: a green gradient with coins. If a screen could be any of those, the receipt isn't on it.
- **Blind test:** show one screenshot, and nothing else, to someone (or a fresh chat) who doesn't know the app. Ask what it is, who it's for, and what looks generic. If the answer isn't close to "a tip calculator that splits the bill," the brand isn't on the screen yet.
