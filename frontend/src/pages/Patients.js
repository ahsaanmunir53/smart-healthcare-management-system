import React, {useEffect, useState} from 'react'
import API from '../services/api'

export default function Patients(){
  const [patients, setPatients] = useState([])
  const [form, setForm] = useState({user:'', age:30, gender:'other', blood_group:'O+', medical_history:''})
  const [msg, setMsg] = useState('')

  const fetchPatients = async ()=>{
    try{ const res = await API.get('/api/patients/'); setPatients(res.data) }catch(e){ setMsg('Failed to fetch patients') }
  }

  useEffect(()=>{ fetchPatients() }, [])

  const submit = async (e)=>{
    e.preventDefault()
    try{
      await API.post('/api/patients/', form)
      setMsg('Created')
      fetchPatients()
    }catch(e){ setMsg('Create failed') }
  }

  return (
    <div className='container py-6'>
      <h2 className='text-xl font-semibold mb-4'>Patients</h2>
      <div className='grid grid-cols-2 gap-6'>
        <div>
          <form onSubmit={submit} className='bg-white p-4 shadow rounded'>
            <div><input placeholder='user id' value={form.user} onChange={e=>setForm({...form, user:e.target.value})} /></div>
            <div><input placeholder='age' type='number' value={form.age} onChange={e=>setForm({...form, age:e.target.value})} /></div>
            <div><input placeholder='blood group' value={form.blood_group} onChange={e=>setForm({...form, blood_group:e.target.value})} /></div>
            <div><textarea placeholder='medical history' value={form.medical_history} onChange={e=>setForm({...form, medical_history:e.target.value})} /></div>
            <button type='submit' className='mt-2'>Create</button>
          </form>
          <p className='text-sm mt-2'>{msg}</p>
        </div>
        <div>
          <div className='bg-white p-4 shadow rounded'>
            <h3 className='font-semibold'>List</h3>
            <ul>
              {patients.map(p=> (
                <li key={p.id} className='border-b py-2'>{p.id} — user: {p.user} — age: {p.age} — {p.blood_group}</li>
              ))}
            </ul>
          </div>
        </div>
      </div>
    </div>
  )
}
