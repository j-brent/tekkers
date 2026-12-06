# Principle: Data-Ink Ratio

## Definition
The data-ink ratio is the proportion of a graphic's ink devoted to the non-redundant display of data-information. Tufte defines it formally as:

> Data-ink ratio = Data-ink / Total ink used to print the graphic

A high data-ink ratio means that most of the ink in a visualization encodes actual data. A low ratio means much ink is wasted on decoration, redundancy, or non-data elements.

## Rule
**Maximize the data-ink ratio within reason.** Every drop of ink that does not represent data is a candidate for erasure. Erase non-data ink. Erase redundant data-ink. Revise and edit.

## What "Within Reason" Means
Tufte's principle is not "no decoration ever." It means decoration must earn its place. A thin border may aid readability; thick 3D beveling does not. Labels may be necessary; legend boxes floating in space are redundant if labels are direct.

## Positive Examples
- Sparklines: tiny word-sized graphics, nearly all ink is data
- Range-frame (replacing full axis lines with lines only spanning data range)
- Dot-dash plot: replacing boxplot borders with individual marks
- Direct labeling of lines instead of separate legend boxes
- Removing gridlines entirely when the reader can read values from axis ticks

## Violations
- Heavy tick marks and axis borders that contribute no data information
- Fills and gradients on bars when the bar height is the only data
- Drop shadows, bevels, 3D effects on 2D data
- Redundant axis labels (labeling both sides of a chart identically)
- Legends that replicate information already encoded as direct labels
- Background grid that dominates the visual field

## Quotes (VDQI)
> "The most important thing about data graphics is their data. The ratio of data to ink should be high."

> "Above all else show the data."

> "Erase non-data ink. Erase redundant data-ink."

> "Every bit of ink on a graphic requires a reason. And nearly always that reason should be that the ink presents new information."

## Source
*The Visual Display of Quantitative Information* (VDQI), Chapter 4: Data-Ink and Graphical Redesign
