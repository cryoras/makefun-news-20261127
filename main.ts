// The contest renderer consumes an already checked, immutable picture.
// Resolve the artwork from this module so another working directory is safe.
import { copyFileSync, mkdirSync } from 'node:fs';
import { join } from 'node:path';
import { fileURLToPath } from 'node:url';

const artwork = fileURLToPath(new URL('./entry.png', import.meta.url));
const destination = process.env.MAKEFUN_OUTPUT_DIR ?? '/output';
mkdirSync(destination, { recursive: true });
copyFileSync(artwork, join(destination, 'entry.png'));
