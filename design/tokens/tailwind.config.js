// Prevento – Tailwind-tema v1.0. Lägg till i er tailwind.config.js.
module.exports = {
  theme: {
    extend: {
      colors: {
        ink: { 900: '#0F1A17', 800: '#18261F', 600: '#4E5C55', 400: '#9FB1A8' },
        paper: { 50: '#EFF2EC' },
        surface: '#FFFFFF',
        line: '#D6DDD4',
        lime: { 400: '#C8F25A', 700: '#3F6B0F' },
        coral: { 500: '#FF6A3D', 700: '#B93A12' },
        risk: {
          'low-bg': '#E6F5C9', 'low-text': '#2E4F0B',
          'moderate-bg': '#FFF1C2', 'moderate-text': '#6B4E00',
          'elevated-bg': '#FFD9C7', 'elevated-text': '#8A2E0B',
          'high-bg': '#FF6A3D', 'high-text': '#0F1A17',
          'unknown-bg': '#E4E8E2', 'unknown-text': '#4E5C55', 'unknown-border': '#9FB1A8',
        },
      },
      fontFamily: {
        display: ['Space Grotesk', 'Arial', 'sans-serif'],
        sans: ['Inter', 'Arial', 'sans-serif'],
      },
      fontSize: {
        display: ['48px', { lineHeight: '52px', letterSpacing: '-0.03em', fontWeight: '700' }],
        h1: ['32px', { lineHeight: '38px', letterSpacing: '-0.01em', fontWeight: '700' }],
        h2: ['24px', { lineHeight: '30px', letterSpacing: '-0.01em', fontWeight: '600' }],
        h3: ['20px', { lineHeight: '26px', fontWeight: '600' }],
        body: ['16px', { lineHeight: '24px' }],
        small: ['14px', { lineHeight: '20px' }],
        caption: ['12px', { lineHeight: '16px' }],
      },
      borderRadius: { sm: '8px', md: '12px', lg: '20px', xl: '32px', pill: '999px' },
      boxShadow: { overlay: '0 8px 32px rgba(15, 26, 23, 0.12)' },
      transitionTimingFunction: { prevento: 'cubic-bezier(0.2, 0.7, 0.2, 1)' },
      transitionDuration: { fast: '150ms', base: '250ms' },
      minHeight: { touch: '44px', control: '48px' },
    },
  },
};
