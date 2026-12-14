import { defineConfig } from 'vite';
import tailwindcss from '@tailwindcss/vite';
import { readFileSync } from 'node:fs';
import { dirname, resolve } from 'node:path';
import { fileURLToPath } from 'node:url';

const appRoot = dirname(fileURLToPath(import.meta.url));

const gameAssets = {
  name: 'last-breath-game-assets',
  generateBundle() {
    for (const fileName of ['assets/GLTFLoader.r128.js', 'assets/astronaut-in-spacesuit-rigged.glb']) {
      this.emitFile({ type: 'asset', fileName, source: readFileSync(resolve(appRoot, fileName)) });
    }
  },
};

export default defineConfig({
  plugins: [tailwindcss(), gameAssets],
  server: { host: '127.0.0.1', port: 4173, strictPort: true },
  build: { target: 'es2020' },
});
