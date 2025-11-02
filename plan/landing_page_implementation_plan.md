# Landing Page Implementation Plan

## Overview
Implement a Netflix-inspired landing page for the Todo SaaS application using Next.js, Tailwind CSS, and TypeScript, following the style guide specifications.

## Tech Stack
- **Framework**: Next.js (App Router recommended)
- **Styling**: Tailwind CSS
- **Language**: TypeScript
- **Font**: Netflix Sans fallback stack (Helvetica Neue, Segoe UI, Roboto, Ubuntu, sans-serif)

## File Structure

```
frontend/
├── app/
│   ├── page.tsx                    # Landing page (main entry)
│   ├── layout.tsx                  # Root layout with metadata
│   └── globals.css                 # Global styles & Tailwind imports
├── components/
│   ├── landing/
│   │   ├── Header.tsx              # Logo + Navbar
│   │   ├── Hero.tsx                # Hero section with CTA
│   │   ├── Features.tsx            # Features section
│   │   ├── Integrations.tsx        # Available integrations section
│   │   ├── HowItWorks.tsx          # How it works / Getting started
│   │   ├── Pricing.tsx             # Pricing tiers section
│   │   ├── Testimonials.tsx        # Testimonials section with cards
│   │   ├── FAQ.tsx                 # Frequently asked questions
│   │   └── Footer.tsx              # Footer component
│   └── ui/
│       ├── Button.tsx              # Reusable CTA button
│       ├── Card.tsx                # Reusable card component
│       ├── EmailInput.tsx          # Email input field
│       ├── IntegrationCard.tsx     # Integration logo/icon card
│       └── FeatureCard.tsx         # Feature highlight card
├── lib/
│   └── utils.ts                    # Utility functions (cn, etc.)
└── tailwind.config.ts              # Tailwind configuration
```

## Step-by-Step Implementation

### Phase 1: Setup & Configuration

#### 1.1 Tailwind Configuration
- **File**: `tailwind.config.ts`
- **Tasks**:
  - Configure custom colors from style guide:
    - Primary red: `#e50914`
    - Dark backgrounds: `#000000`, `#1a1a1a`
    - White: `#fff`
  - Configure responsive breakpoints:
    - `sm`: `600px`
    - `md`: `960px`
    - `lg`: `1280px`
  - Configure font family: Netflix Sans fallback stack
  - Set max-width container: `120rem` (1920px)

#### 1.2 Global Styles
- **File**: `app/globals.css`
- **Tasks**:
  - Import Tailwind directives
  - Set dark background color as default
  - Configure font family globally
  - Set base text color to white
  - Add smooth transitions globally

### Phase 2: UI Components (Reusable)

#### 2.1 Button Component
- **File**: `components/ui/Button.tsx`
- **Props**:
  - `variant`: "primary" | "secondary" | "outline"
  - `size`: "sm" | "md" | "lg"
  - `children`: React.ReactNode
  - `icon?`: boolean (for chevron)
  - `onClick?`: () => void
- **Styles** (Primary variant):
  - Background: `#e50914`
  - Text: white
  - Font weight: bold
  - Border radius: `4px`
  - Padding: `0.75rem 1.5rem`
  - Hover: darker red `#b20710`
  - Transition: `background-color 0.2s ease`
- **Implementation**: Use Tailwind classes following style guide

#### 2.2 Card Component
- **File**: `components/ui/Card.tsx`
- **Props**:
  - `children`: React.ReactNode
  - `rank?: number` (for numbered cards)
  - `image?: string` (optional thumbnail)
  - `onClick?: () => void`
- **Styles**:
  - Display: `inline-flex`
  - Flex direction: `column`
  - Flex wrap: `wrap`
  - Margin: `-16px 0px 0px`
  - Position: `relative`
  - Min width: `200px` (responsive)
  - Hover: `scale(1.05)`
  - Transition: `transform 0.2s ease`
- **Rank Number** (if provided):
  - Position: absolute, bottom-left
  - Font size: `4rem`
  - Color: `rgba(255, 255, 255, 0.8)`
  - Font weight: bold

#### 2.3 Email Input Component
- **File**: `components/ui/EmailInput.tsx`
- **Props**:
  - `value`: string
  - `onChange`: (e: React.ChangeEvent<HTMLInputElement>) => void
  - `placeholder?: string`
  - `className?: string`
- **Styles**:
  - Background: `rgba(0, 0, 0, 0.5)`
  - Border: `1px solid #ccc`
  - Text color: white
  - Placeholder: light grey `#ccc`
  - Border radius: `4px`
  - Padding: `0.75rem 1rem`
  - Width: responsive (full on mobile, `300px` on desktop)

#### 2.4 Integration Card Component
- **File**: `components/ui/IntegrationCard.tsx`
- **Props**:
  - `name`: string (e.g., "Gmail", "Slack", "WhatsApp")
  - `icon`: string (SVG path or image URL)
  - `status`: "available" | "coming-soon" | "beta"
  - `onClick?: () => void`
- **Styles**:
  - Background: Dark with slight transparency
  - Border: Subtle border or hover border
  - Padding: `1rem`
  - Border radius: `8px`
  - Hover: Scale up slightly, border glow
  - Icon size: `48px` x `48px` (or larger)
- **Status Badge**:
  - "Available": Green badge
  - "Coming Soon": Grey badge
  - "Beta": Yellow/orange badge

#### 2.5 Feature Card Component
- **File**: `components/ui/FeatureCard.tsx`
- **Props**:
  - `title`: string
  - `description`: string
  - `icon`: React.ReactNode (SVG icon)
  - `highlighted?: boolean` (for featured items)
- **Styles**:
  - Background: Dark card background
  - Border radius: `8px`
  - Padding: `1.5rem`
  - Icon: Large, colored (can use Netflix red accent)
  - Hover: Lift effect with shadow
  - Highlighted variant: Border in Netflix red

### Phase 3: Landing Page Components

#### 3.1 Header Component
- **File**: `components/landing/Header.tsx`
- **Structure**:
  ```
  <header>
    <Logo />
    <nav>
      <SignInButton />
      <ToAppButton /> // "To App" button mentioned in plan
    </nav>
  </header>
  ```
- **Styles**:
  - Container: max-width `120rem`, centered, responsive padding
  - Height: `7.5rem` (h-30)
  - Background: transparent or dark with slight opacity
  - Logo: Red color `#e50914`, left-aligned
  - Navigation: Right-aligned, flex layout
  - "To App" button: Use Button component with primary variant
  - Sign In button: Similar to CTA but potentially smaller
- **Responsive**:
  - Mobile: Stack logo and nav vertically or hamburger menu
  - Desktop: Horizontal layout

#### 3.2 Hero Component
- **File**: `components/landing/Hero.tsx`
- **Structure**:
  ```
  <section className="hero">
    <h1>Main Heading</h1>
    <p>Sub-text</p>
    <p>Call to action prompt</p>
    <form>
      <EmailInput />
      <Button>Get Started ></Button>
    </form>
    {/* Optional: Background collage/image */}
  </section>
  ```
- **Content**:
  - Heading: "Unlimited todos, centralized, effortless" (or similar SaaS-focused)
  - Sub-text: Pricing or value proposition (e.g., "Starts at $X. Cancel anytime.")
  - Prompt: "Ready to get organized? Enter your email to get started."
- **Styles**:
  - Text color: white
  - Heading: Large, bold, centered
  - Sub-text: Medium, regular weight
  - Form: Flex layout (column on mobile, row on desktop)
  - Background: Dark with optional overlay/image collage
  - Padding: Generous top and bottom
  - Responsive padding for container
- **Layout**:
  - Mobile: Stack form elements vertically
  - Desktop: Email input and button side-by-side

#### 3.3 Features Component
- **File**: `components/landing/Features.tsx`
- **Structure**:
  ```
  <section className="features">
    <h2>Powerful Features</h2>
    <div className="features-grid">
      <FeatureCard
        icon={<Icon />}
        title="AI-Powered Processing"
        description="Automatically extract todos from messages and emails using AI"
      />
      <FeatureCard
        icon={<Icon />}
        title="Multi-Channel Sync"
        description="Connect all your communication channels in one place"
      />
      <FeatureCard
        icon={<Icon />}
        title="Smart Organization"
        description="Automatically categorize and prioritize your todos"
      />
      {/* More feature cards */}
    </div>
  </section>
  ```
- **Styles**:
  - Section heading: Large, bold, white, centered or left-aligned
  - Grid layout: Responsive (1 column mobile, 2-3 columns desktop)
  - Gap between cards: `1.5rem`
  - Padding: Responsive (follow breakpoints)
  - Background: Dark with optional subtle gradient
- **Content**:
  - 3-6 key features highlighting the SaaS value proposition
  - Each card has icon, title, and description
  - Optional: Highlight one featured card with red border

#### 3.4 Integrations Component
- **File**: `components/landing/Integrations.tsx`
- **Structure**:
  ```
  <section className="integrations">
    <h2>Available Integrations</h2>
    <p>Connect your favorite tools and channels</p>
    <div className="integrations-grid">
      <IntegrationCard
        name="Gmail"
        icon="/icons/gmail.svg"
        status="available"
      />
      <IntegrationCard
        name="WhatsApp"
        icon="/icons/whatsapp.svg"
        status="available"
      />
      <IntegrationCard
        name="Slack"
        icon="/icons/slack.svg"
        status="available"
      />
      <IntegrationCard
        name="Microsoft Teams"
        icon="/icons/teams.svg"
        status="available"
      />
      <IntegrationCard
        name="Discord"
        icon="/icons/discord.svg"
        status="beta"
      />
      <IntegrationCard
        name="Telegram"
        icon="/icons/telegram.svg"
        status="coming-soon"
      />
      {/* More integrations */}
    </div>
  </section>
  ```
- **Styles**:
  - Section heading: Large, bold, white
  - Subheading: Medium, regular weight, centered
  - Grid layout: Responsive grid (2 columns mobile, 3-4 columns desktop)
  - Gap: `1rem`
  - Padding: Responsive (follow breakpoints)
  - Background: Dark section with subtle pattern or gradient
- **Content**:
  - Show all available integrations (Gmail, WhatsApp, Slack, Teams, etc.)
  - Each integration shows logo/icon and status badge
  - Hover effects: Scale and border glow
  - Click to show integration details or connect
- **Integration List** (from plan.md):
  - ✅ Gmail
  - ✅ WhatsApp
  - ✅ Slack
  - ✅ Microsoft Teams
  - (Add more as needed)

#### 3.5 How It Works Component
- **File**: `components/landing/HowItWorks.tsx`
- **Structure**:
  ```
  <section className="how-it-works">
    <h2>How It Works</h2>
    <div className="steps-container">
      <div className="step">
        <div className="step-number">1</div>
        <h3>Connect Your Channels</h3>
        <p>Link your Gmail, WhatsApp, Slack, and other accounts</p>
      </div>
      <div className="step">
        <div className="step-number">2</div>
        <h3>AI Processes Messages</h3>
        <p>Our AI automatically extracts todos from your messages and emails</p>
      </div>
      <div className="step">
        <div className="step-number">3</div>
        <h3>Centralized Dashboard</h3>
        <p>View and manage all your todos in one unified dashboard</p>
      </div>
    </div>
    <Button>Get Started ></Button>
  </section>
  ```
- **Styles**:
  - Section heading: Large, bold, white, centered
  - Steps: Horizontal layout (stacked on mobile)
  - Step numbers: Large, Netflix red, circular badge
  - Step content: Title and description
  - Connector lines: Optional arrows or lines between steps (desktop)
  - CTA button: Centered below steps
  - Padding: Responsive (follow breakpoints)
- **Layout**:
  - Mobile: Vertical stack of steps
  - Desktop: Horizontal layout with 3 steps side-by-side

#### 3.6 Pricing Component
- **File**: `components/landing/Pricing.tsx`
- **Structure**:
  ```
  <section className="pricing">
    <h2>Simple, Transparent Pricing</h2>
    <div className="pricing-cards">
      <div className="pricing-card">
        <h3>Free</h3>
        <div className="price">$0<span>/month</span></div>
        <ul>
          <li>Up to 5 integrations</li>
          <li>100 todos/month</li>
          <li>Basic AI processing</li>
        </ul>
        <Button variant="outline">Get Started</Button>
      </div>
      <div className="pricing-card featured">
        <div className="badge">Most Popular</div>
        <h3>Pro</h3>
        <div className="price">$9<span>/month</span></div>
        <ul>
          <li>Unlimited integrations</li>
          <li>Unlimited todos</li>
          <li>Advanced AI processing</li>
          <li>Priority support</li>
        </ul>
        <Button>Get Started ></Button>
      </div>
      <div className="pricing-card">
        <h3>Enterprise</h3>
        <div className="price">Custom</div>
        <ul>
          <li>Everything in Pro</li>
          <li>Team collaboration</li>
          <li>Custom integrations</li>
          <li>Dedicated support</li>
        </ul>
        <Button variant="outline">Contact Sales</Button>
      </div>
    </div>
  </section>
  ```
- **Styles**:
  - Section heading: Large, bold, white, centered
  - Cards: Grid layout (1 column mobile, 3 columns desktop)
  - Featured card: Netflix red border, highlighted
  - Price: Large, bold, white text
  - Feature list: Bullet points or checkmarks
  - Badge: "Most Popular" badge on featured card
  - Padding: Responsive (follow breakpoints)
  - Background: Dark section
- **Content**:
  - 3 pricing tiers: Free, Pro, Enterprise
  - Clear feature comparison
  - CTA buttons per tier

#### 3.7 Testimonials Component
- **File**: `components/landing/Testimonials.tsx`
- **Structure**:
  ```
  <section className="testimonials">
    <h2>What Our Users Say</h2>
    <div className="cards-container">
      <Card rank={1} image="..." />
      <Card rank={2} image="..." />
      <Card rank={3} image="..." />
      {/* More cards */}
    </div>
  </section>
  ```
- **Styles**:
  - Section heading: Large, bold, white, left-aligned
  - Container: Horizontal scroll (overflow-x-auto)
  - Cards: Use Card component with rank numbers
  - Gap between cards: `1rem`
  - Padding: Responsive (follow breakpoints)
- **Content**:
  - User testimonials with avatars/images
  - Or feature showcases with thumbnails
  - Numbered ranking (1, 2, 3, etc.) in bottom-left

#### 3.8 FAQ Component
- **File**: `components/landing/FAQ.tsx`
- **Structure**:
  ```
  <section className="faq">
    <h2>Frequently Asked Questions</h2>
    <div className="faq-list">
      <details className="faq-item">
        <summary>How does the AI extract todos from messages?</summary>
        <p>The AI analyzes your messages and emails to identify action items, deadlines, and tasks...</p>
      </details>
      <details className="faq-item">
        <summary>Is my data secure?</summary>
        <p>Yes, we use end-to-end encryption and follow industry best practices...</p>
      </details>
      {/* More FAQ items */}
    </div>
  </section>
  ```
- **Styles**:
  - Section heading: Large, bold, white, centered
  - FAQ items: Accordion-style (details/summary)
  - Summary: Bold, white, clickable, with arrow icon
  - Content: Regular weight, grey text
  - Border: Subtle border between items
  - Hover: Highlight on summary hover
  - Padding: Responsive (follow breakpoints)
  - Max width: Constrain FAQ list width for readability
- **Content**:
  - Common questions about the service
  - Security, pricing, integrations, features
  - 5-8 FAQ items recommended

#### 3.9 Footer Component
- **File**: `components/landing/Footer.tsx`
- **Structure**:
  ```
  <footer>
    <div className="footer-content">
      <Logo />
      <nav>
        <Links />
      </nav>
      <SocialMedia />
    </div>
    <div className="footer-bottom">
      <Copyright />
    </div>
  </footer>
  ```
- **Styles**:
  - Background: Dark
  - Text: White/grey
  - Links: White with hover effect
  - Padding: Responsive
  - Layout: Grid or flex based on content

### Phase 4: Main Landing Page

#### 4.1 Landing Page
- **File**: `app/page.tsx`
- **Structure**:
  ```tsx
  export default function LandingPage() {
    return (
      <main className="min-h-screen bg-black text-white">
        <Header />
        <Hero />
        <Testimonials />
        <Footer />
      </main>
    );
  }
  ```
- **Styles**:
  - Main container: `min-h-screen`, dark background
  - Text color: white
  - Responsive padding containers

#### 4.2 Root Layout
- **File**: `app/layout.tsx`
- **Tasks**:
  - Set HTML lang attribute
  - Configure metadata (title, description)
  - Import global styles
  - Apply font family
  - Set body background to dark

## Tailwind Class Mapping

### Colors (from style guide)
```typescript
// tailwind.config.ts
colors: {
  'netflix-red': '#e50914',
  'netflix-red-dark': '#b20710',
  'dark-bg': '#000000',
  'dark-bg-alt': '#1a1a1a',
}
```

### Responsive Padding
- Mobile: `px-6` (1.5rem)
- Tablet (sm): `sm:px-8` (2rem)
- Desktop (md): `md:px-20` (5rem)
- Large (lg): `lg:px-36` (9.25rem)

### Container
```tsx
className="w-full max-w-[1920px] mx-auto px-6 sm:px-8 md:px-20 lg:px-36"
```

### Button (Primary CTA)
```tsx
className="bg-netflix-red text-white font-bold py-3 px-6 rounded transition-colors hover:bg-netflix-red-dark"
```

### Card
```tsx
className="inline-flex flex-col flex-wrap -mt-4 relative min-w-[200px] cursor-pointer transition-transform hover:scale-105"
```

## Implementation Order

1. **Setup** (30 min)
   - Configure Tailwind with custom colors and breakpoints
   - Set up global styles
   - Create utility functions

2. **UI Components** (1-2 hours)
   - Button component
   - Card component
   - Email Input component

3. **Header** (1 hour)
   - Logo component
   - Navigation
   - Responsive layout

4. **Hero Section** (1-2 hours)
   - Layout and typography
   - Email form
   - Responsive design

5. **Testimonials** (1-2 hours)
   - Card container with horizontal scroll
   - Individual testimonial cards
   - Ranking numbers

6. **Footer** (1 hour)
   - Layout and links
   - Responsive design

7. **Integration & Polish** (1 hour)
   - Assemble landing page
   - Test responsiveness
   - Add animations/transitions
   - Accessibility checks

## Key Styling Requirements from Style Guide

### CTA Button
- ✅ Background: `#e50914`
- ✅ Text: White, bold
- ✅ Hover: `#b20710`
- ✅ Border radius: `4px`
- ✅ Chevron icon after text

### Cards
- ✅ Display: `inline-flex`
- ✅ Flex direction: `column`
- ✅ Flex wrap: `wrap`
- ✅ Margin: `-16px 0px 0px`
- ✅ Hover scale: `1.05`
- ✅ Ranking numbers: Large, semi-transparent white

### Typography
- ✅ Font stack: Netflix Sans fallback
- ✅ Headings: Bold
- ✅ Body: Regular weight

### Layout
- ✅ Max width: `120rem`
- ✅ Responsive padding per breakpoints
- ✅ Dark background throughout
- ✅ White text for contrast

## Testing Checklist

- [ ] Responsive design on mobile (600px)
- [ ] Responsive design on tablet (960px)
- [ ] Responsive design on desktop (1280px+)
- [ ] All buttons have hover states
- [ ] Cards have hover effects
- [ ] Email input validation
- [ ] Horizontal scroll works on testimonials
- [ ] Colors match style guide
- [ ] Typography matches style guide
- [ ] All components are accessible (keyboard navigation, ARIA labels)
- [ ] Form submission handling

## Notes

- Use Next.js Image component for optimized images
- Consider using Framer Motion for smooth animations
- Ensure all text is readable (WCAG contrast ratios)
- Test form submission flow (connect to backend later)
- Consider adding loading states for async operations

