import { createGdsConfig } from '@sovereignsquad/gds-eslint-config';
import tseslint from 'typescript-eslint';

export default [
  { files: ['src/**/*.tsx'], languageOptions: { parser: tseslint.parser, parserOptions: { ecmaFeatures: { jsx: true } } } },
  ...createGdsConfig(),
];
