'use client'
import { useState } from 'react'

export default function Home() {
  const [greeting, setGreeting] = useState('')
  const [name, setName] = useState('')

  const fetchHello = async () => {
    try {
      const response = await fetch('http://localhost:8000/hello')
      const data = await response.json()
      setGreeting(data.message)
    } catch (error) {
      setGreeting('エラー：サーバーに接続できませんでした')
    }
  }

  const fetchPersonalGreeting = async () => {
    if (!name.trim()) return alert('名前を入力してください！')
    
    try {
      const response = await fetch(`http://localhost:8000/greeting/${name}`)
      const data = await response.json()
      setGreeting(data.greeting)
    } catch (error) {
      setGreeting('エラー：サーバーに接続できませんでした')
    }
  }

  return (
    <main>
      <h1>挨拶アプリ</h1>
      <button onClick={fetchHello}>みんなに挨拶</button>
      <div>
        <input
          value={name}
          onChange={(e) => setName(e.target.value)}
          placeholder="名前を入力"
        />
        <button onClick={fetchPersonalGreeting}>私に挨拶</button>
      </div>
      {greeting && <p>{greeting}</p>}
    </main>
  )
}