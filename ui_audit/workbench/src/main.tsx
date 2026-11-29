import React from 'react';
import { createRoot } from 'react-dom/client';
import '../../kit/rr-tokens.css';
import './styles/tokens.css';
import './styles/app.css';
import './styles/layers.css';
import { App } from './App.tsx';
import './testHooks.ts';

createRoot(document.getElementById('root')!).render(
  <React.StrictMode>
    <App />
  </React.StrictMode>,
);
