
import {useEffect, useState} from 'react';
export default function Playback(){
  const [path, setPath] = useState(null);
  useEffect(()=>{
    const params = new URLSearchParams(window.location.search);
    const id = params.get('interview_id') || '1';
    fetch('/api/interviews/'+id+'/playback').then(r=>r.json()).then(d=>setPath(d.path)).catch(()=>{});
  },[]);
  return <div style={{padding:30}}>
    <h2>Playback</h2>
    {path ? <video src={path} controls style={{width:640}}/> : <p>No recording available</p>}
  </div>
}