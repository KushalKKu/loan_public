/** @type {import('tailwindcss').Config} */
export default {
  content: [
    "./index.html",
    "./src/**/*.{js,ts,jsx,tsx}",
  ],
  theme: {
    extend: {
      colors: {
        // Westpac Banking Theme
        westpac: {
          red: '#DA1710',
          blue: '#0066B2',
          darkBlue: '#003D82',
          lightBlue: '#E8F1F8',
          gray: '#F3F4F6',
          darkGray: '#5A5F66',
        },
      },
      fontFamily: {
        sans: ['Segoe UI', 'Roboto', 'Helvetica', 'Arial', 'sans-serif'],
      },
    },
  },
  plugins: [],
}