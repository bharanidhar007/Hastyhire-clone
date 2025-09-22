
import {useRef, useState} from 'react';
export default function Interview(){
  const [status, setStatus] = useState('idle');
  const [mediaURL, setMediaURL] = useState(null);
  const recorderRef = useRef(null);
  async function startRecord(){
    setStatus('recording');
    const stream = await navigator.mediaDevices.getUserMedia({audio:true, video:true});
    const rec = new MediaRecorder(stream);
    const chunks = [];
    rec.ondataavailable = e => chunks.push(e.data);
    rec.onstop = async ()=>{
      const blob = new Blob(chunks, {type:'video/webm'});
      const fd = new FormData();
      fd.append('file', blob, 'response.webm');
      setStatus('uploading');
      const res = await fetch('/api/interviews/1/upload', {method:'POST', body: fd});
      const data = await res.json();
      setMediaURL(data.path);
      setStatus('uploaded');
    };
    rec.start();
    recorderRef.current = rec;
    const videoEl = document.querySelector('video#local');
    if(videoEl) videoEl.srcObject = stream;
  }
  function stopRecord(){ if(recorderRef.current){ recorderRef.current.stop(); setStatus('stopped'); } }
  return <div style={{padding:30}}>
    <h2>Interview (Record & Upload)</h2>
    <p>Status: {status}</p>
    <button onClick={startRecord}>Start</button> <button onClick={stopRecord}>Stop</button>
    <div><video id="local" autoPlay muted style={{width:480}}/></div>
    {mediaURL && <div><h3>Uploaded</h3><video src={mediaURL} controls style={{width:640}}/></div>}
  </div>
}