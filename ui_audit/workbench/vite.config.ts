import { defineConfig } from 'vite';
import react from '@vitejs/plugin-react';
import { fileURLToPath } from 'node:url';

// 工作台需要复用 ../kit/rr-tokens.css（上一级目录），放开 fs.allow
const uiAudit = fileURLToPath(new URL('..', import.meta.url));

export default defineConfig({
  plugins: [react()],
  server: { port: 5173, strictPort: true, fs: { allow: [uiAudit] } },
  build: { chunkSizeWarningLimit: 1200 },
});
