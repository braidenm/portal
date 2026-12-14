import React from 'react';
import { ThemeProvider } from '@mui/material/styles';
import CssBaseline from '@mui/material/CssBaseline';
import { Box } from '@mui/material';
import { Routes, Route } from 'react-router';
import theme from './theme/theme';
import Header from './components/layout/Header';
import Footer from './components/layout/Footer';
import ScrollToTop from './components/common/ScrollToTop';
import Hero from './components/sections/Hero';
import WorkHistory from './components/sections/WorkHistory';
import Projects from './components/sections/Projects';
import EngineeringPhilosophy from './components/sections/EngineeringPhilosophy';
import Skills from './components/sections/Skills';
import AboutMe from './components/sections/AboutMe';
import Contact from './components/sections/Contact';
import UnderConstruction from './components/common/UnderConstruction';
import './App.css';

const MainLayout = () => (
  <Box sx={{ display: 'flex', flexDirection: 'column', minHeight: '100vh' }}>
    <Box component="a" href="#main-content" tabIndex={0} sx={{
      position: 'fixed', top: 8, left: 16, zIndex: 1400, p: '12px 16px',
      bgcolor: '#FFFFFF', color: '#0B1F33', fontWeight: 700, transform: 'translateY(-160%)',
      '&:focus': { transform: 'none', outline: '3px solid #2f6faf' },
    }}>Skip to content</Box>
    <Header />
    <Box component="main" id="main-content" tabIndex={-1} sx={{ flexGrow: 1 }}>
      <Hero />
      <WorkHistory />
      <Projects />
      <EngineeringPhilosophy />
      <Skills />
      <AboutMe />
      <Contact />
    </Box>
    <Footer />
    <ScrollToTop />
  </Box>
);

function App() {
  return (
    <ThemeProvider theme={theme}>
      <CssBaseline />
      <Routes>
        <Route path="/" element={<MainLayout />} />
        <Route path="/under-construction" element={<UnderConstruction />} />
        <Route path="*" element={<MainLayout />} />
      </Routes>
    </ThemeProvider>
  );
}

export default App;
