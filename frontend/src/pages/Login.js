import React, {useState} from 'react'
import axios from 'axios'

export default function Login(){
  const [username,setUsername]=useState('')
  const [password,setPassword]=useState('')
  const [msg,setMsg]=useState('')

  const submit = async (e) => {
    e.preventDefault()
    try{
      const res = await axios.post('http://127.0.0.1:8000/api/auth/login/', {username, password})
      localStorage.setItem('access', res.data.access)
      localStorage.setItem('refresh', res.data.refresh)
      setMsg('Logged in')
    }catch(err){
      setMsg(err.response?.data?.detail || 'Login failed')
    }
  }

  return (
    <div style={{padding:20}}>
      <h2>Login</h2>
      <form onSubmit={submit}>
        <div><input placeholder='username' value={username} onChange={e=>setUsername(e.target.value)} /></div>
        <div><input type='password' placeholder='password' value={password} onChange={e=>setPassword(e.target.value)} /></div>
        <button type='submit'>Login</button>
      </form>
      <p>{msg}</p>
    </div>
  )
}
