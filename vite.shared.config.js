import { defineConfig } from 'vite';
import react from '@vitejs/plugin-react';

// 여러 명이 함께 쓰는 냉동탑차 온도기록(Cloudflare). 결과통보서 앱은 들어가지 않는다.
export default defineConfig({
  plugins: [react()],
  define: { 'import.meta.env.VITE_SHARED': JSON.stringify('1') },
  build: { outDir: 'dist-shared', rollupOptions: { input: ['tacho/index.html'] } },
});
