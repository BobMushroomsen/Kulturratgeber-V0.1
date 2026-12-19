/// <reference types="vitest/config" />
import { defineConfig } from 'vite';
import react from '@vitejs/plugin-react';
import { VitePWA } from 'vite-plugin-pwa';

// Relative Basis: Die App läuft unter jedem Pfad (z. B. GitHub Pages /<repo>/).
export default defineConfig({
  base: './',
  plugins: [
    react(),
    VitePWA({
      registerType: 'autoUpdate',
      includeAssets: ['icon.svg', 'apple-touch-icon.png', 'favicon-32.png'],
      manifest: {
        name: 'Kultur-Steckbriefe',
        short_name: 'Steckbriefe',
        description: 'Anbaudaten für Ackerkulturen in Deutschland – jeder Wert mit Quelle.',
        lang: 'de',
        theme_color: '#06110C',
        background_color: '#000000',
        display: 'standalone',
        start_url: './',
        icons: [
          { src: 'icon-192.png', sizes: '192x192', type: 'image/png', purpose: 'any' },
          { src: 'icon-512.png', sizes: '512x512', type: 'image/png', purpose: 'any' },
          { src: 'icon-maskable-512.png', sizes: '512x512', type: 'image/png', purpose: 'maskable' },
          { src: 'icon.svg', sizes: 'any', type: 'image/svg+xml', purpose: 'any' },
        ],
      },
      workbox: {
        globPatterns: ['**/*.{js,css,html,svg,png,json,woff2}'],
        // Wetterdaten (über 500 Dateien, täglich neu) nicht vorab speichern, sondern beim Abruf; offline gilt der letzte Stand.
        globIgnores: ['wetter/**'],
        runtimeCaching: [
          {
            urlPattern: ({ url }) => url.pathname.includes('/wetter/'),
            handler: 'NetworkFirst',
            options: { cacheName: 'wetter', networkTimeoutSeconds: 5, expiration: { maxEntries: 30 } },
          },
        ],
      },
    }),
  ],
  test: {
    include: ['tests/**/*.test.ts'],
    environment: 'node',
  },
});
