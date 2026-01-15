import { useEffect, useState } from 'react'
import API from '../services/api'

export default function useCurrentUser(){
  const [user, setUser] = useState(null)
  const [loading, setLoading] = useState(true)

  useEffect(()=>{
    let mounted = true
    API.get('/api/auth/me/').then(r=>{ if(mounted) setUser(r.data) }).catch(()=>{}).finally(()=>{ if(mounted) setLoading(false) })
    return ()=>{ mounted = false }
  }, [])

  return {user, loading}
}
