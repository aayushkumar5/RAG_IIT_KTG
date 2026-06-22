/** @type {import('tailwindcss').Config} */
export default {
  content: [
    "./index.html",
    "./src/**/*.{js,ts,jsx,tsx}",
  ],
  theme: {
    extend: {
      colors: {
        background: "#0b0e14",
        surface: "#11141d",
        surfaceHighlight: "#1a1f2b",
        primary: "#00d2ff",
        secondary: "#94a3b8",
        accent: "#22d3ee",
        "accent-glow": "rgba(34, 211, 238, 0.15)",
        success: "#10b981",
        error: "#ef4444",
      },
      fontFamily: {
        sans: ['Inter', 'sans-serif'],
      }
    },
  },
  plugins: [],
};
