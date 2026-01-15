import React, {useState} from 'react'
import axios from 'axios'

export default function Register(){
  const [username,setUsername]=useState('')
  const [email,setEmail]=useState('')
  const [password,setPassword]=useState('')
  const [role,setRole]=useState('patient')
  const [msg,setMsg]=useState('')

  const submit = async (e) => {
    e.preventDefault()
    try{
      await axios.post('http://127.0.0.1:8000/api/auth/register/', {username, email, password, role})
      setMsg('Registered successfully. Login now.')
    }catch(err){
      setMsg(JSON.stringify(err.response?.data || err.message))
    }
  }

  return (
    <div style={{padding:20}}>
      <h2>Register</h2>
      <form onSubmit={submit}>
        <div><input placeholder='username' value={username} onChange={e=>setUsername(e.target.value)} /></div>
        <div><input placeholder='email' value={email} onChange={e=>setEmail(e.target.value)} /></div>
        <div><input type='password' placeholder='password' value={password} onChange={e=>setPassword(e.target.value)} /></div>
        <div>
          <label>Role</label>
          <select value={role} onChange={e=>setRole(e.target.value)}>
            <option value='patient'>Patient</option>
            <option value='doctor'>Doctor</option>
          </select>
        </div>
        <button type='submit'>Register</button>
      </form>
      <p>{msg}</p>
    </div>
  )
}
