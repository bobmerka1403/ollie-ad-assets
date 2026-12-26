/* 12-toetsen kana-toetsenbord (Japan) voor lijn.js; maten gemeten op het origineel */
const TOETSEN_JP=(()=>{const t=[],X=[4.4,68.9,145,220,296],W=[59,70.5,70.2,70.5,59.5],Y=[406,454.4,502.8,551],H=42.3;
 const k=(id,c,i,j,o={})=>t.push(Object.assign({id:'q_'+id,c,x:X[i],y:Y[j],w:W[i],h:H,fs:18.6,geenpop:1},o)),g=1;
 k('pijl','',0,0,{g,svg:'<path d="M-7 0h14M2-5l5 5-5 5" fill="none" stroke="#0c0c0c" stroke-width="1.500" stroke-linecap="round" stroke-linejoin="round"/>'});
 k('terug','',0,1,{g,svg:'<path d="M-3.800-3.600h4.600a5 5 0 1 1-5 5.400M-.6-7.400l-3.900 3.800 3.900 3.800" fill="none" stroke="#0c0c0c" stroke-width="1.500" stroke-linecap="round" stroke-linejoin="round"/>'});
 k('abc','ABC',0,2,{g,fs:14});k('smile','',0,3,{g,svg:'smile'});
 [['a','あ',1,0],['ka','か',2,0],['sa','さ',3,0],['ta','た',1,1],['na','な',2,1],['ha','は',3,1],['ma','ま',1,2],['ya','や',2,2],['ra','ら',3,2],['wa','わ',2,3]].forEach(r=>k(...r));
 k('klein','^_^',1,3,{fs:14.5});k('punt','､｡?!',3,3,{fs:14.5});
 k('wis','',4,0,{g,svg:'<path d="M-4-7h12a2.200 2.200 0 0 1 2.200 2.200v9.600a2.200 2.200 0 0 1-2.200 2.200h-12l-6.200-7z" fill="none" stroke="#0c0c0c" stroke-width="1.500" stroke-linejoin="round"/><path d="M-1-3.200l6.400 6.400M5.400-3.200l-6.400 6.400" stroke="#0c0c0c" stroke-width="1.500" stroke-linecap="round"/>'});
 k('spatie','空白',4,1,{g,fs:12.4});k('enter','改行',4,2,{g,fs:12.4,h:90.5});
 return{t,wissel:{q_spatie:['次候補','空白'],q_enter:['確定','改行'],q_klein:['小゛゜','^_^']}}})();
