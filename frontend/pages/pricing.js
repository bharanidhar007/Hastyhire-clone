
import {useState} from 'react';
export default function Pricing(){
  const [email, setEmail] = useState('admin@example.com');
  async function subscribe(){
    const res = await fetch('/api/billing/create-checkout-session', {method:'POST', headers:{'Content-Type':'application/json'}, body: JSON.stringify({user_email: email, plan: 'pro'})});
    const data = await res.json();
    if(data.checkout_url) window.location.href = data.checkout_url;
    else alert('error: ' + JSON.stringify(data));
  }
  return <div style={{padding:30}}>
    <h2>Pricing</h2>
    <p>Pro - $49/month</p>
    <input value={email} onChange={e=>setEmail(e.target.value)} placeholder="your email"/>
    <button onClick={subscribe}>Subscribe</button>
  </div>
}