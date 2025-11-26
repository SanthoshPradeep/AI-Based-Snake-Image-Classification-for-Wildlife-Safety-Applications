import React from 'react'

const Header = () => {
  return (
    <header className="bg-dark-surface border-b border-dark-border">
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-4">
        <div className="flex items-center justify-between">
          <div>
            <h1 className="text-3xl font-bold gradient-text">
              VENOM-3.o
            </h1>
            <p className="text-sm text-dark-textSecondary mt-1">
              AI-Powered Snake Classification System
            </p>
          </div>
          <div className="flex items-center space-x-2">
            <div className="w-3 h-3 bg-venom-danger rounded-full animate-pulse"></div>
            <span className="text-xs text-dark-textSecondary">LIVE</span>
          </div>
        </div>
      </div>
    </header>
  )
}

export default Header


