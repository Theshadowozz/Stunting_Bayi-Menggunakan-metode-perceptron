/** @type {import('tailwindcss').Config} */
export default {
  content: ['./index.html', './src/**/*.{js,jsx}'],
  theme: {
    extend: {
      colors: {
        ink: '#16332f',
        cream: '#f5f7f1',
        teal: { 50: '#edf8f4', 100: '#d5eee5', 500: '#16866f', 600: '#0f6f5d', 700: '#105b4e', 900: '#123d36' },
        risk: { 50: '#fff5eb', 500: '#e77927', 700: '#ad4914' },
      },
      fontFamily: {
        display: ['Georgia', 'Cambria', 'serif'],
        body: ['Aptos', 'Segoe UI', 'sans-serif'],
      },
      boxShadow: { card: '0 18px 60px rgba(20, 67, 57, 0.09)' },
    },
  },
  plugins: [],
}
