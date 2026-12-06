# CSS Learnings

## [2026-01-31] Lesson: Use rem and em instead of px for layout and typography
**ID**: f0a1b2c3
**Category**: language
**Context**: When writing CSS for any web application, especially responsive designs
**Learning**: Use `rem` for spacing, typography, and border-radius. Use `em` for component-internal sizing that should scale with its container. Reserve `px` only for borders, box-shadows, and outlines. Define all values as CSS custom properties in `:root` — no magic numbers in component styles. This ensures the layout respects user font-size preferences and scales consistently across devices.
**Evidence**: Generated web frontend used hardcoded `px` values for all spacing, font sizes, and card dimensions. Layout broke at different zoom levels and didn't respect user font-size preferences. Required full conversion of all design tokens to rem/em.
**Confidence**: high
**Validations**: 1
**Projects**: dev-team

## [2026-01-31] Lesson: Use dvh not vh for viewport-fitting layouts
**ID**: a1b2c3d4
**Category**: language
**Context**: When building single-screen layouts that must fill exactly the viewport (games, dashboards, full-screen tools)
**Learning**: Use `height: 100dvh` (dynamic viewport height), not `100vh`. On mobile browsers, `100vh` includes the area behind the URL bar, causing content to overflow the visible area. `dvh` accounts for the browser chrome and gives the actual visible height. Combine with `overflow: hidden` on the container and `flex: 1` with `min-height: 0` on flex children — never use fixed `min-height` in pixels on layout sections, as it prevents flexbox from shrinking content to fit.
**Evidence**: Generated layout used `min-height: 100vh` causing overflow on mobile viewports. Fixed by rewriting to `100dvh` + flex-based sizing.
**Confidence**: high
**Validations**: 1
**Projects**: dev-team

## [2026-01-31] Lesson: Budget vertical space on smallest target viewport before writing CSS
**ID**: b2c3d4e5
**Category**: language
**Context**: When designing mobile-first layouts, especially viewport-fitting ones
**Learning**: Before writing CSS, calculate the vertical space budget for the smallest target viewport (typically 360x640 for Android). Sum up all fixed-height elements (header, footer, action bars, padding, gaps) and verify the total fits within ~600px usable height (after browser chrome). Keep action buttons in a horizontal row at all breakpoints unless there are 5+ buttons — vertical stacking wastes scarce mobile viewport height.
**Evidence**: Generated layout stacked buttons vertically and used generous padding/gaps that totaled ~673px minimum, overflowing the 360x640 viewport. Required tightening gaps, switching buttons to horizontal, and removing fixed min-heights.
**Confidence**: high
**Validations**: 1
**Projects**: dev-team

## [2026-01-31] Lesson: CSS fill overrides SVG presentation attributes — use specific selectors to restore them
**ID**: e4f5g6h7
**Category**: language
**Context**: When styling SVG elements that use both CSS classes and SVG fill attributes (e.g., pattern fills)
**Learning**: CSS `fill` properties always override SVG `fill` presentation attributes, regardless of specificity. If a class like `.card-bg { fill: white }` is applied to an SVG `<rect fill="url(#pattern)">`, the CSS wins and the pattern is lost. Fix by adding a more specific CSS rule rather than removing the shared class. This is a fundamental SVG/CSS interaction: CSS properties > SVG presentation attributes > inherited values.
**Evidence**: An SVG rect with `fill="url(#pattern)"` had its pattern overridden by a shared CSS class. Fixed with a more specific selector rule.
**Confidence**: high
**Validations**: 1
**Projects**: dev-team

## [2026-01-31] Lesson: Use SVG with viewBox for scalable visual elements, not styled divs
**ID**: c3d4e5f6
**Category**: language
**Context**: When rendering scalable visual elements (cards, icons, badges) in a web UI
**Learning**: Use inline `<svg>` elements with a `viewBox` instead of styled `<div>` elements for complex visual elements. Benefits: (1) resolution-independent rendering at any size, (2) internal proportions scale automatically via viewBox, (3) no em/font-size tricks for internal text sizing — use SVG attributes for font-size (unitless viewBox coordinates). Style with `fill` instead of `color`, `filter: drop-shadow()` instead of `box-shadow`, and SVG `<rect rx>` instead of CSS `border-radius`. Set element width/height via CSS on the `<svg>` element using em units. For rotated text, rotate around the center of the viewBox to prevent clipping.
**Evidence**: Rewrote a card renderer from div-based to SVG-based. Font sizes moved from CSS (px) to SVG attributes (unitless) to comply with no-px coding standard.
**Confidence**: high
**Validations**: 2
**Projects**: dev-team

## [2026-01-31] Lesson: Set SVG text font-size as attributes, not CSS, to avoid px in stylesheets
**ID**: g6h7i8j9
**Category**: language
**Context**: When styling text inside SVG elements that use a viewBox, in a project with a no-px CSS convention
**Learning**: Inside an SVG with a viewBox, CSS `font-size: 28px` maps to viewBox user units (not screen pixels) and scales correctly. However, it still puts `px` in the stylesheet, violating no-px conventions. Instead, set `font-size` as an SVG attribute on the `<text>` element (e.g., `el.setAttribute('font-size', '56')`). SVG attributes are unitless and use viewBox coordinates natively. Reserve CSS for properties that genuinely need to be in the stylesheet (font-weight, font-family, fill).
**Evidence**: Text elements inside SVG had `font-size: Npx` in CSS. Moved all to SVG attributes, eliminating px from the stylesheet.
**Confidence**: high
**Validations**: 1
**Projects**: dev-team

## [2026-01-31] Lesson: Use negative margin fan overlap for variable-count horizontal items
**ID**: d4e5f6g7
**Category**: language
**Context**: When displaying a variable number of items in a horizontal layout that must fit any viewport without scrolling
**Learning**: Never use `overflow-x: auto` for item containers that must stay within viewport bounds — horizontal scrollbars break viewport-fitting layouts. Instead, use negative margins on `.item:not(:first-child)` (e.g., `margin-left: -3em`) so items fan/overlap. The overlap amount should leave enough of each item visible to be identifiable. The last item is always fully visible. This scales naturally with count and available width.
**Evidence**: A horizontal layout used `overflow-x: auto` with `flex-shrink: 0`, causing a horizontal scrollbar with 5+ items. Replaced with negative margin overlap.
**Confidence**: high
**Validations**: 1
**Projects**: dev-team
