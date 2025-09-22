import React, {useState} from 'react';
export default function CampaignForm({onSubmit}){
  const [brand,setBrand]=useState("https://example.com");
  const [competitor,setCompetitor]=useState("");
  const [locs,setLocs]=useState("New York, Los Angeles");
  const [shop,setShop]=useState(2000);
  const [search,setSearch]=useState(2000);
  const [pmax,setPmax]=useState(1000);
  function submit(e){
    e.preventDefault();
    const payload = {
      brand_url: brand,
      competitor_url: competitor,
      locations: locs.split(",").map(s=>s.trim()).filter(Boolean),
      shopping_budget: Number(shop),
      search_budget: Number(search),
      pmax_budget: Number(pmax),
      use_real_keyword_api: false
    };
    onSubmit(payload);
  }
  return (
    <form className="form" onSubmit={submit}>
      <label>Brand URL<input value={brand} onChange={e=>setBrand(e.target.value)} /></label>
      <label>Competitor URL<input value={competitor} onChange={e=>setCompetitor(e.target.value)} /></label>
      <label>Locations<input value={locs} onChange={e=>setLocs(e.target.value)} /></label>
      <label>Shopping Budget<input type="number" value={shop} onChange={e=>setShop(e.target.value)} /></label>
      <label>Search Budget<input type="number" value={search} onChange={e=>setSearch(e.target.value)} /></label>
      <label>PMax Budget<input type="number" value={pmax} onChange={e=>setPmax(e.target.value)} /></label>
      <button type="submit">Generate</button>
    </form>
  );
}
