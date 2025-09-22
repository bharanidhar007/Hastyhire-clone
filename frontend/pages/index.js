
import Link from 'next/link';
export default function Home(){return (
  <div style={{padding:40,fontFamily:'Arial'}}>
    <h1>HastyHire - Complete</h1>
    <p><Link href='/recruiter'>Recruiter Dashboard</Link> | <Link href='/interview'>Interview</Link> | <Link href='/pricing'>Pricing</Link> | <Link href='/integrations'>Integrations</Link></p>
  </div>
)}