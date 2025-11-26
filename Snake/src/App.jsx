import { useState } from 'react'
import SnakeClassifier from './components/SnakeClassifier'
import Header from './components/Header'
import Footer from './components/Footer'
import './App.css'

function App() {
  return (
    <div className="min-h-screen bg-dark-bg flex flex-col">
      <Header />
      <main className="flex-grow">
        <SnakeClassifier />
      </main>
      <Footer />
    </div>
  )
}

export default App
