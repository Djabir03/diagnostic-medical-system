import React from 'react'
import { Routes, Route } from 'react-router-dom'
import Navbar from './components/Layout/Navbar'
import Footer from './components/Layout/Footer'
import Home from './pages/Home'
import Diagnostic from './pages/Diagnostic'
import Demo from './pages/Demo'
import About from './pages/About'
import NotFound from './pages/NotFound'
import { ModelProvider } from './contexts/ModelContext'

function App() {
  return (
    <ModelProvider>
      <div className="App">
        <Navbar />
        <main className="main-content">
          <Routes>
            <Route path="/" element={<Home />} />
            <Route path="/diagnostic" element={<Diagnostic />} />
            <Route path="/demo" element={<Demo />} />
            <Route path="/about" element={<About />} />
            <Route path="*" element={<NotFound />} />
          </Routes>
        </main>
        <Footer />
      </div>
    </ModelProvider>
  )
}

export default App