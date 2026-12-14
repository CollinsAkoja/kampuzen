import { defineConfig } from 'vite'
import react from '@vitejs/plugin-react'
import { VitePWA } from 'vite-plugin-pwa'

export default defineConfig({
  plugins: [
    react(),
    VitePWA({
      registerType: 'autoUpdate',
      includeAssets: ['favicon.svg'],
      manifest: {
        name: 'KAMPUZEN',
        short_name: 'KAMPUZEN',
        description: 'A trusted digital campus for university communities.',
        theme_color: '#101827',
        background_color: '#f6f4ed',
        display: 'standalone',
        icons: []
      }
    })
  ]
})
