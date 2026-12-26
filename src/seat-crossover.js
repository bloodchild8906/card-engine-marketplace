for(let i=0;i<decks.length;i++)for(let j=i+1;j<decks.length;j++){
  const a=decks[i].name,b=decks[j].name;
  // Each tester pilots both decks from each seat once.
  for(const [first,firstDeck,second,secondDeck] of [
    ["A",a,"B",b],["B",b,"A",a],["A",b,"B",a],["B",a,"A",b]
  ])rows.push([i+1+" vs "+(j+1),rows.length+1,first,firstDeck,second,secondDeck,"",""]);
}
