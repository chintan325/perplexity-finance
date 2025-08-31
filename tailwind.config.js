/** @type {import('tailwindcss').Config} */
module.exports = {
  content: [
    "./src/app/**/*.{js,ts,jsx,tsx}",
    "./src/components/**/*.{js,ts,jsx,tsx}"
  ],
  theme: {
    extend: {
      colors: {
        'term-bg': '#0b0f14',
        'term-card': '#121820',
        'term-accent': '#0ea5e9' /* sky-500 */,
      },
      boxShadow: {
        'soft': '0 10px 25px -10px rgba(0,0,0,0.5)'
      }
    }
  },
  plugins: []
}
