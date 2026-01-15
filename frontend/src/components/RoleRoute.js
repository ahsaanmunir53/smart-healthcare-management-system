import React from 'react'
import { Navigate } from 'react-router-dom'
import useCurrentUser from '../hooks/useCurrentUser'

export default function RoleRoute({ children, allowedRoles }){
  const { user, loading } = useCurrentUser()
  if(loading) return null
  if(!user) return <Navigate to='/login' replace />
  if(allowedRoles && !allowedRoles.includes(user.role)) return <Navigate to='/' replace />
  return children
}
