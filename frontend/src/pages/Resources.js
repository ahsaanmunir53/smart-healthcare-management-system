import React, {useEffect, useState} from 'react'
import API from '../services/api'

export default function Resources(){
  const [resources, setResources] = useState([])
  const [form, setForm] = useState({resource_type:'bed', total:10, available:10})

  const fetch = async()=>{ try{ const res = await API.get('/api/resources/resources/'); setResources(res.data) }catch(e){ console.error(e) } }
  useEffect(()=>{ fetch() }, [])

  const submit = async e =>{ e.preventDefault(); try{ await API.post('/api/resources/resources/', form); fetch() }catch(e){ console.error(e) } }

  return (
    <div className='container py-6'>
      <h2 className='text-xl font-semibold mb-4'>Resources</h2>
      <div className='grid grid-cols-2 gap-6'>
        <div>
          <form onSubmit={submit} className='bg-white p-4 shadow rounded'>
            <div>
              <label>Type</label>
              <select value={form.resource_type} onChange={e=>setForm({...form, resource_type:e.target.value})}>
                <option value='bed'>Bed</option>
                <option value='icu'>ICU</option>
                <option value='ventilator'>Ventilator</option>
              </select>
            </div>
            <div><input type='number' value={form.total} onChange={e=>setForm({...form, total:e.target.value})} /></div>
            <div><input type='number' value={form.available} onChange={e=>setForm({...form, available:e.target.value})} /></div>
            <button type='submit' className='mt-2'>Create</button>
          </form>
        </div>
        <div>
          <div className='bg-white p-4 shadow rounded'>
            <ul>
              {resources.map(r=> <li key={r.id} className='py-2 border-b'>{r.resource_type}: {r.available}/{r.total}</li>)}
            </ul>
          </div>
        </div>
      </div>
    </div>
  )
}
