async function analyzeSentiment(){
 const text=document.getElementById('review').value;
 const response=await fetch('http://localhost:5000/predict',{
   method:'POST',
   headers:{'Content-Type':'application/json'},
   body:JSON.stringify({text})
 });
 const data=await response.json();
 document.getElementById('result').innerHTML=`Sentiment: ${data.label}<br>Confidence: ${(data.score*100).toFixed(2)}%`;
}
