import React, { act } from 'react';
import { vi } from 'vitest';
import { createRoot } from 'react-dom/client';
import { MemoryRouter } from 'react-router';
import { ThemeProvider } from '@mui/material/styles';
import theme from './theme/theme';
import Navigation from './components/layout/Navigation';
import { focusSection } from './utils/sectionNavigation';

global.IS_REACT_ACT_ENVIRONMENT = true;
let root;
let container;
const originalScroll = Element.prototype.scrollIntoView;

beforeEach(() => {
  window.history.replaceState({}, '', '/');
  Element.prototype.scrollIntoView = vi.fn();
  container = document.createElement('div');
  document.body.appendChild(container);
  root = createRoot(container);
});

afterEach(() => {
  act(() => root.unmount());
  container.remove();
  Element.prototype.scrollIntoView = originalScroll;
  window.history.replaceState({}, '', '/');
});

const renderNavigation = () => act(() => root.render(
  <ThemeProvider theme={theme}><MemoryRouter>
    <Navigation />
    <section id="projects"><h2>Projects you can explore</h2></section>
    <section id="about"><h2>Background and experience</h2></section>
  </MemoryRouter></ThemeProvider>
));

test('sections use explicit labels and keyboard navigation reaches the selected heading', () => {
  renderNavigation();
  const projects = container.querySelector('nav a[href="#projects"]');
  expect(projects.textContent).toBe('Projects');
  expect(container.querySelector('nav a[href="#about"]').textContent).toBe('Background');
  act(() => projects.dispatchEvent(new MouseEvent('click', { bubbles: true, button: 0 })));
  expect(document.activeElement).not.toBe(container.querySelector('#projects h2'));
  act(() => {
    window.history.replaceState({}, '', '/#projects');
    window.dispatchEvent(new HashChangeEvent('hashchange'));
  });
  expect(document.activeElement).toBe(container.querySelector('#projects h2'));
  expect(document.activeElement.tabIndex).toBe(-1);
  expect(Element.prototype.scrollIntoView).toHaveBeenCalledWith({ block: 'start' });
});

test('native hash arrival restores the corresponding section focus', () => {
  renderNavigation();
  act(() => {
    window.history.replaceState({}, '', '/#about');
    window.dispatchEvent(new HashChangeEvent('hashchange'));
  });
  expect(document.activeElement).toBe(container.querySelector('#about h2'));
});

test('an unknown section cannot redirect or displace keyboard focus', () => {
  renderNavigation();
  const current = container.querySelector('#projects h2');
  current.tabIndex = -1;
  current.focus();
  focusSection('https://example.invalid');
  expect(document.activeElement).toBe(current);
});
