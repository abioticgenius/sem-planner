import React, { useState } from "react";
import CampaignForm from "./pages/CampaignForm";
import Dashboard from "./pages/Dashboard";
import axios from "axios";
export default function App(){
  const [data, setData] = useState(null);
  const [loading, setLoading] = useState(false);
  const api = process.env.REACT_APP_API_URL || "http://localhost:8000";
  async function handleSubmit(form){
    setLoading(true);
    try{
      const res = await axios.post(`${api}/api/generate`, form);
      setData(res.data);
    }catch(e){
      alert("Error: "+e.message);
    }finally{setLoading(false)}
  }
  return (
    <div className="container">
      <h1>SEM Planner Complete</h1>
      <CampaignForm onSubmit={handleSubmit}/>
      {loading && <p>Generating...</p>}
      {data && <Dashboard data={data} />}
    </div>
  );
}
