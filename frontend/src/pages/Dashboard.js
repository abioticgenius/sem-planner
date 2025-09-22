import React from 'react';
import axios from 'axios';
import CompetitorChart from '../components/CompetitorChart';
import ROASCalculator from '../components/ROASCalculator';
export default function Dashboard({data}){
  const api = process.env.REACT_APP_API_URL || "http://localhost:8000";
  const master = data.master_keyword_list || [];
  const groups = data.ad_groups || [];
  const shopping = data.shopping_bids || [];
  const analytics = data.analytics || {};
  async function generateAdCopy(keywords){
    try{
      const res = await axios.post(`${api}/api/adcopy`, { keywords });
      alert(JSON.stringify(res.data));
    }catch(e){
      alert('Ad copy error');
    }
  }
  async function downloadExports(){
    const res = await axios.post(`${api}/api/export`, data, { responseType: 'blob' });
    const url = window.URL.createObjectURL(new Blob([res.data]));
    const link = document.createElement('a');
    link.href = url;
    link.setAttribute('download', 'sem_exports.zip');
    document.body.appendChild(link);
    link.click();
  }
  return (
    <div>
      <h2>Results</h2>
      <div style={{marginBottom:12}}>
        <button onClick={downloadExports}>Download ZIP of Exports</button>
      </div>
      <div className="box">
        <h3>Analytics</h3>
        <p>Total Search Volume: {analytics.total_search_volume}</p>
        <p>Estimated Clicks: {analytics.estimated_clicks}</p>
        <p>Estimated Conversions: {analytics.estimated_conversions}</p>
        <p>Est Revenue: ${analytics.estimated_revenue}</p>
        <p>ROAS: {analytics.roas}</p>
      </div>
      <div className="box">
        <h3>Ad Groups</h3>
        {groups.map((g,idx)=>(<div key={idx}><h4>{g.name}</h4><p>CPC: {g.suggested_cpc_low} - {g.suggested_cpc_high}</p><button onClick={()=>generateAdCopy(g.keywords)}>Generate Ad Copy</button><ul>{g.keywords.map((kw,i)=>(<li key={i}>{kw}</li>))}</ul></div>))}
      </div>
      <div className="box">
        <h3>Shopping Bids</h3>
        <table><thead><tr><th>Product</th><th>CPC Low</th><th>CPC High</th></tr></thead>
        <tbody>{shopping.map((s,i)=>(<tr key={i}><td>{s.product}</td><td>{s.suggested_cpc_low}</td><td>{s.suggested_cpc_high}</td></tr>))}</tbody></table>
      </div>
      <div className="box">
        <h3>Competitor Benchmark</h3>
        <CompetitorChart website="competitor.example.com" />
      </div>
      <ROASCalculator analytics={analytics} />
    </div>
  );
}
