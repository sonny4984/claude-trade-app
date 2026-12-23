import { defineConfig } from 'vite';
import react from '@vitejs/plugin-react';

export default defineConfig({
  plugins: [react()],
  build: {
    outDir: 'dist',
    rollupOptions: {
      // index.html: 결과통보서 도우미, tacho/index.html: 냉동탑차 온도기록
      input: ['index.html', 'tacho/index.html'],
    },
  },
});
