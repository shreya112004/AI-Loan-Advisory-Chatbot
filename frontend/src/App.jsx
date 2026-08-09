import { useState } from 'react'
import axios from 'axios'
import './App.css'

function App() {
  const [question, setQuestion] = useState('')
  const [messages, setMessages] = useState([
    {
      type: 'bot',
      text:
        'Welcome to the AI Loan Advisory Platform. Ask questions about home loans, personal loans, car loans, EMI calculations, eligibility, or required documents.'
    }
  ])

  const askQuestion = async () => {
    if (!question.trim()) return

    const userQuestion = question

    setMessages(prev => [
      ...prev,
      { type: 'user', text: userQuestion }
    ])

    setQuestion('')

    try {
      const response = await axios.post(
        'http://127.0.0.1:5000/ask',
        { question: userQuestion }
      )

      setMessages(prev => [
        ...prev,
        {
          type: 'bot',
          text: response.data.answer
        }
      ])
    } catch (error) {
      setMessages(prev => [
        ...prev,
        {
          type: 'bot',
          text:
            'Unable to connect to the loan advisory service. Please ensure the backend server is running.'
        }
      ])
    }
  }

  return (
    <div className="app-container">
      <div className="chat-card">
        <div className="header">
          <h1>AI Loan Advisory Platform</h1>
          <p>
            Enterprise-style RAG chatbot for loan eligibility, EMI guidance,
            policy lookup, and financial document assistance.
          </p>
        </div>

        <div className="messages">
          {messages.map((msg, index) => (
            <div key={index} className={`message ${msg.type}`}>
              {msg.text}
            </div>
          ))}
        </div>

        <div className="input-area">
          <input
            type="text"
            value={question}
            onChange={(e) => setQuestion(e.target.value)}
            placeholder="Ask about loan eligibility, EMI, required documents, or policy rules..."
            onKeyDown={(e) => e.key === 'Enter' && askQuestion()}
          />

          <button onClick={askQuestion}>Ask</button>
        </div>
      </div>
    </div>
  )
}

export default App