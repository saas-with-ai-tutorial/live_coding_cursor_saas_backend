# Style Guide

## Colors

### Primary Colors
- **White**: `#fff` - Primary text color, UI elements
- **Netflix Red**: `#e50914` - Primary brand color for logos, CTA buttons, and accents
- **Dark Background**: `#000000` or `#1a1a1a` - Main background color

### Secondary Colors
- **Light Grey**: Used for input field borders and placeholders
- **Semi-transparent White**: Used for overlays (e.g., card numbers)

## Typography

### Font Family
```css
font-family: Netflix Sans, Helvetica Neue, Segoe UI, Roboto, Ubuntu, sans-serif;
```

### Font Weights
- **Bold**: Used for headings, button text, and emphasis
- **Regular**: Used for body text, descriptions, and prompts

### Font Sizes
- **Large**: Main headings and prominent text
- **Medium**: Subheadings and section titles
- **Small**: Body text, descriptions, and form labels

## Responsive Breakpoints

```css
/* Mobile First (Default) */
padding: 0 1.5rem;

/* Tablet (min-width: 600px) */
padding: 0 2rem;

/* Desktop (min-width: 960px) */
padding: 0 5rem;

/* Large Desktop (min-width: 1280px) */
padding: 0 9.25rem;
```

## CTA Button

### Styles
- **Background Color**: `#e50914` (Netflix Red)
- **Text Color**: `#fff` (White)
- **Typography**: Bold, sans-serif
- **Shape**: Rectangular with slightly rounded corners
- **Hover State**: Slightly darker shade of red (consider `#b20710`)

### Example HTML/CSS
```html
<button class="cta-button">
  Get Started >
</button>
```

```css
.cta-button {
  background-color: #e50914;
  color: #fff;
  font-weight: bold;
  font-family: Netflix Sans, Helvetica Neue, Segoe UI, Roboto, Ubuntu, sans-serif;
  padding: 0.75rem 1.5rem;
  border: none;
  border-radius: 4px;
  cursor: pointer;
  font-size: 1rem;
  transition: background-color 0.2s ease;
}

.cta-button:hover {
  background-color: #b20710;
}
```

### Button with Icon
- Include a right-pointing chevron (`>`) after the text
- Icon color: White (`#fff`)

## Cards

### Display Properties
```css
display: inline-flex;
flex-direction: column;
flex-wrap: wrap;
margin: -16px 0px 0px;
```

### Card Styles
- **Background**: Can be transparent or have a dark background
- **Content**: Movie/show posters or product thumbnails
- **Ranking Numbers**: Large, semi-transparent white numbers overlaid on bottom-left corner
- **Layout**: Horizontal carousel/scrolling layout
- **Border**: Optional subtle border or shadow for depth

### Example HTML/CSS
```html
<div class="card-container">
  <div class="card">
    <img src="thumbnail.jpg" alt="Content" />
    <span class="card-number">1</span>
  </div>
</div>
```

```css
.card-container {
  display: flex;
  overflow-x: auto;
  gap: 1rem;
  padding: 1rem 0;
}

.card {
  display: inline-flex;
  flex-direction: column;
  flex-wrap: wrap;
  margin: -16px 0px 0px;
  position: relative;
  min-width: 200px;
  cursor: pointer;
  transition: transform 0.2s ease;
}

.card:hover {
  transform: scale(1.05);
}

.card img {
  width: 100%;
  border-radius: 4px;
}

.card-number {
  position: absolute;
  bottom: 8px;
  left: 8px;
  font-size: 4rem;
  font-weight: bold;
  color: rgba(255, 255, 255, 0.8);
  line-height: 1;
}
```

## Layout & Spacing

### Container
- **Max Width**: `120rem` (1920px)
- **Width**: `100%`
- **Margin**: `0 auto` (centered)
- **Responsive Padding**: See breakpoints above

### Section Spacing
- Use consistent vertical spacing between sections
- Hero section should have generous padding top and bottom

## Input Fields

### Email Input
- **Background**: Dark background
- **Border**: Light grey border
- **Text Color**: White
- **Placeholder**: Light grey text
- **Border Radius**: Slightly rounded corners (4px)
- **Padding**: Comfortable internal padding for text

```css
.email-input {
  background-color: rgba(0, 0, 0, 0.5);
  border: 1px solid #ccc;
  color: #fff;
  padding: 0.75rem 1rem;
  border-radius: 4px;
  font-size: 1rem;
  width: 300px;
}

.email-input::placeholder {
  color: #ccc;
}
```

## Header/Navigation

### Logo
- **Position**: Top left
- **Color**: Netflix Red (`#e50914`)
- **Size**: Proportional to header height

### Sign In Button
- **Background**: Netflix Red (`#e50914`)
- **Text Color**: White
- **Style**: Similar to CTA button but potentially smaller

### Language Selector
- **Background**: Netflix Red (`#e50914`)
- **Text Color**: White
- **Icon**: Globe icon included

## General Design Principles

1. **Dark Theme**: Primary background should be dark (black/grey)
2. **High Contrast**: White text on dark backgrounds for readability
3. **Bold Typography**: Use bold weights for headings and important text
4. **Responsive Design**: Mobile-first approach with progressive enhancement
5. **Smooth Transitions**: Use transitions for hover states and interactions
6. **Content-First**: Design should showcase content prominently
7. **Clear Hierarchy**: Use size, weight, and color to establish visual hierarchy

