import React, {useState} from 'react'
import axios from 'axios'

export default function AIPredict(){
  const [form,setForm]=useState({age:45,fever:1,cough:1,short_breath:0,lab_marker:0.2})
  const [result,setResult]=useState(null)
  const [err,setErr]=useState('')

  const submit = async (e)=>{
    e.preventDefault()
    try{
      const res = await axios.post('http://127.0.0.1:8000/api/ai/predict/', form)
      setResult(res.data)
      setErr('')
    }catch(e){
      setErr(e.response?.data?.error || 'Error')
    }
  }

  return (
    <div style={{padding:20}}>
      <h2>AI Prediction</h2>
      <form onSubmit={submit}>
        <div><input type='number' value={form.age} onChange={e=>setForm({...form, age: e.target.value})} /></div>
        <div>Fever <input type='checkbox' checked={form.fever} onChange={e=>setForm({...form, fever: e.target.checked?1:0})} /></div>
        <div>Cough <input type='checkbox' checked={form.cough} onChange={e=>setForm({...form, cough: e.target.checked?1:0})} /></div>
        <div>Short Breath <input type='checkbox' checked={form.short_breath} onChange={e=>setForm({...form, short_breath: e.target.checked?1:0})} /></div>
        <div><input type='number' step='0.1' value={form.lab_marker} onChange={e=>setForm({...form, lab_marker: e.target.value})} /></div>
        <button type='submit'>Predict</button>
      </form>
      {result && <div><pre>{JSON.stringify(result, null, 2)}</pre></div>}
      {err && <div style={{color:'red'}}>{err}</div>}
    </div>
  )
}
