for(let i=0;i<decks.length;i++)for(let j=i+1;j<decks.length;j++){
  const target=Math.ceil(1.96**2*0.25/(setting/100)**2);
  const perSeat=Math.ceil(target/2);
  rows.push([decks[i].name,decks[j].name,setting+"%",perSeat,perSeat,2*perSeat]);
}
