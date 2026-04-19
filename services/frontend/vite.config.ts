import { defineConfig } from 'vite'
import react from '@vitejs/plugin-react'

// https://vite.dev/config/
export default defineConfig({
  plugins: [react()],
  server: {
    host: true, // Permite conexiones externas (necesario para Docker)
    port: 3000,
    strictPort: true,
    watch: {
      usePolling: true, // Optimización necesaria para que detecte cambios en WSL2
    },
    // Esto asegura que el navegador sepa a dónde conectar para los updates en tiempo real
    hmr: {
      clientPort: 8000, // Puerto externo de tu Nginx
    },
  },
})