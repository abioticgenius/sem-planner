import React from 'react';
export default function ExportButtons({onDownload}){
  return (
    <div style={{marginBottom:12}}>
      <button onClick={onDownload}>Download ZIP of Exports</button>
    </div>
  );
}
