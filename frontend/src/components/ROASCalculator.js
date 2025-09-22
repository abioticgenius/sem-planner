import React, {useState} from 'react';
export default function ROASCalculator({analytics}){
  const [avgOrder,setAvgOrder]=useState(50);
  const [convRate,setConvRate]=useState(0.02);
  const [budget,setBudget]=useState(2000);
  const estConversions = Math.round(budget * (convRate*0.1));
  const revenue = estConversions * avgOrder;
  const roas = budget>0? (revenue/budget).toFixed(2): 0;
  return (
    <div className="box">
      <h3>ROAS Calculator</h3>
      <label>Avg Order Value<input value={avgOrder} onChange={e=>setAvgOrder(Number(e.target.value))} /></label>
      <label>Conversion Rate<input value={convRate} onChange={e=>setConvRate(Number(e.target.value))} /></label>
      <label>Budget<input value={budget} onChange={e=>setBudget(Number(e.target.value))} /></label>
      <p>Estimated Conversions: {estConversions}</p>
      <p>Estimated Revenue: ${revenue}</p>
      <p>ROAS: {roas}</p>
    </div>
  );
}
