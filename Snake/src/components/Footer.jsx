import React from 'react'

const Footer = () => {
  return (
    <footer className="bg-dark-surface border-t border-dark-border mt-auto">
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-6">
        <div className="text-center space-y-2">
          <p className="text-dark-textSecondary text-sm">
            VENOM-3.o - AI-Powered Snake Classification System
          </p>
          <p className="text-dark-textSecondary text-xs">
            ⚠️ <strong>Safety Warning:</strong> This app is for educational purposes. 
            If bitten by any snake, seek immediate medical attention. 
            Do not attempt to handle wild snakes.
          </p>
          <p className="text-dark-textSecondary text-xs mt-4">
            © 2024 VENOM-3.o | Always consult wildlife experts for snake identification
          </p>
        </div>
      </div>
    </footer>
  )
}

export default Footer


