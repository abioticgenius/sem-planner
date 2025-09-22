import React, {useEffect,useState} from 'react';
import axios from 'axios';
import {BarChart, Bar, XAxis, YAxis, Tooltip, ResponsiveContainer} from 'recharts';
export default function CompetitorChart({website}){
  const [data,setData]=useState(null);
  const api = process.env.REACT_APP_API_URL || "http://localhost:8000";
  useEffect(()=>{
    axios.get(`${api}/api/competitor`, {params:{website}}).then(r=>setData(r.data));
  },[website]);
  if(!data) return <p>Loading competitor metrics...</p>;
  const chartData = [{name: data.website, CPC: data.estimated_cpc, Clicks: data.estimated_monthly_clicks}];
  return (
    <div style={{height:300}}>
      <ResponsiveContainer>
        <BarChart data={chartData}><XAxis dataKey="name"/><YAxis/><Tooltip/><Bar dataKey="CPC" fill="#8884d8" /><Bar dataKey="Clicks" fill="#82ca9d" /></BarChart>
      </ResponsiveContainer>
      <p>Top keywords: {data.top_keywords.join(', ')}</p>
    </div>
  );
}
