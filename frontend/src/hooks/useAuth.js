import { useState, useEffect } from 'react'
import jwtDecode from 'jwt-decode'

export default function useAuth(){
  const [user, setUser] = useState(null)

  useEffect(()=>{
    const token = localStorage.getItem('access')
    if(token){
      try{
        const decoded = jwtDecode(token)
        // token payload doesn't include role by default; backend's token could include custom claims
        // fallback: store role in localStorage via login or fetch /api/auth/user/ endpoint
        setUser({username: decoded.username || null, exp: decoded.exp})
      }catch(e){
        setUser(null)
      }
    }
  }, [])

  return { user }
}
