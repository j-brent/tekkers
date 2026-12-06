# Principle: Lie Factor

## Definition
The Lie Factor measures the distortion between the size of an effect shown in a graphic versus the size of the effect in the data. Tufte defines it as:

> Lie Factor = (Size of effect shown in graphic) / (Size of effect in data)

Where "size of effect" is typically a ratio or percentage change.

A Lie Factor of 1.0 is perfectly accurate. Values substantially above or below 1.0 indicate distortion.

- **Lie Factor > 1.0**: The graphic exaggerates the effect (most common)
- **Lie Factor < 1.0**: The graphic understates the effect
- **Lie Factor > 2.0 or < 0.5**: Serious distortion

## Rule
**The representation of numbers, as physically measured on the surface of the graphic itself, should be directly proportional to the numerical quantities represented.** Graphic misrepresentation violates the contract between the data and the viewer.

## How It Occurs

### Truncated Axes
Starting the y-axis at a non-zero value to make small differences appear large. A 2% change shown on a chart where the y-axis runs from 98% to 100% exaggerates the visual effect.

### Area/Volume Scaling
When a 1D quantity (like a dollar amount) is encoded using a 2D or 3D object (like a circle or cube), and the object is scaled by linear dimension rather than area/volume. A value twice as large shown as a circle with twice the radius actually appears four times as large (area scales as r²).

### Perspective Distortion
3D perspective causes elements at the back of a chart to appear smaller than elements at the front, even when they represent identical values.

### Dual-Axis Manipulation
Two y-axes with independently chosen scales can make any two variables appear correlated or uncorrelated depending on how the scales are set.

## Positive Examples
- Bar charts where bars start at zero
- Bubble charts where area (not radius) encodes data value
- Single y-axis with scale starting at zero for ratio data
- Log scale clearly labeled when appropriate

## Violations
- Time Magazine fuel economy graphic (1978): Lie Factor ≈ 14.8
- Bar charts truncated to make small differences look dramatic
- 3D pie charts where front slices appear larger than identical back slices
- "Infographics" using human figures or objects scaled by height

## Quotes (VDQI)
> "The representation of numbers, as physically measured on the surface of the graphic itself, should be directly proportional to the numerical quantities represented."

> "The number of information-carrying (variable) dimensions depicted should not exceed the number of dimensions in the data."

> "Graphics must not quote data out of context."

## Calculation Example
If the data shows a 10% increase, but the graphic depicts a bar that is 3× taller:
- Size of effect in data: 10% = 0.10
- Size of effect shown: (bar is 3× taller) visual representation = 200% = 2.0
- Lie Factor = 2.0 / 0.10 = 20.0

## Source
*The Visual Display of Quantitative Information* (VDQI), Chapter 2: Graphical Integrity
