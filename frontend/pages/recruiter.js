
import {useEffect, useState} from 'react';
export default function Recruiter(){ const [jobs,setJobs]=useState([]);
  useEffect(()=>{ fetch('/api/jobs').then(r=>r.json()).then(d=>setJobs(d)).catch(()=>{}); },[]);
  return <div style={{padding:30}}><h2>Recruiter Dashboard</h2><ul>{jobs.map(j=> <li key={j.id}><strong>{j.title}</strong> - {j.description}</li>)}</ul></div>
}