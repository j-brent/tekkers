# Principle: Sparklines

## Definition
A sparkline is a small, word-sized graphic with typographic resolution, designed to be embedded in text or tables alongside numbers. Tufte introduced sparklines in *Beautiful Evidence* (2006).

> "A sparkline is a small intense, simple, word-sized graphic with typographic resolution. Sparklines mean that graphics are no longer cartoonish special occasions with captions and boxes, but rather a sparkline graphic belongs in a sentence, accompanying the words and numbers it describes."

## Rule
**Use sparklines to show the shape of data trends inline with text and tables, without reserving a separate chart area.** When a trend is more informative than a single number, a sparkline provides context without breaking reading flow.

## Characteristics of a Proper Sparkline
- **Word-sized**: approximately the height of a capital letter (8–12pt in text)
- **High resolution**: thin lines, no heavy markers by default
- **No axes, labels, or borders**: context comes from surrounding text
- **Optionally**: mark the endpoint (current value), min, and max
- **Embedded in tables**: one per row to show each entity's trend

## Design Rules
1. Size to text height — a sparkline that is larger than a word is no longer a sparkline
2. No axes — the surrounding text provides the reference
3. Use consistent vertical scale within a table column (so sparklines are comparable)
4. Mark extremes sparingly: a red dot for min, a gray dot for max, a bold endpoint
5. Sufficient data density — sparklines are meaningless for 2–3 data points

## Positive Examples
- Medical records: patient vital signs trend inline with current readings
- Financial tables: stock price trend for each company next to the current price
- Sports standings: team's last 10 games inline with win-loss record
- Dashboards: tiny trend for each KPI next to the current value

## Violations
- A "sparkline" that is larger than surrounding text (it's now a chart, not a sparkline)
- Adding axis labels to a sparkline (destroys the inline nature)
- Using bars instead of lines for continuous data in sparkline context
- Inconsistent vertical scales within a comparison table

## Quotes (Beautiful Evidence)
> "For daily use, sparklines should be embedded directly in text..."

> "The data-line sparkline is the most powerful: it shows shape, trend, and data density in a tiny space."

> "Sparklines are data-intense, design-simple, word-sized graphics."

## Source
*Beautiful Evidence*, Chapter 2: Sparklines — Data-Intense, Design-Simple, Word-Sized Graphics
