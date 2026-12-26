/* Zhuyin-toetsenbord (Taiwan) voor lijn.js */
const TOETSEN_TW=(()=>{const t=[],rij=(s,x0,p,w,y)=>[...s].forEach((c,i)=>t.push({c,x:x0+i*p,y,w,h:35}));
 rij('ㄅㄉˇˋㄓˊ˙ㄚㄞㄢㄦ',2.8,32.55,28.8,376);rij('ㄆㄊㄍㄐㄔㄗㄧㄛㄟㄣ',19,32.5,29,421);rij('ㄇㄋㄎㄑㄕㄘㄨㄜㄠㄤ',19,32.5,29,466);rij('ㄈㄌㄏㄒㄖㄙㄩㄝㄡㄥ',2.8,31.5,28,511);
 t.push({id:'wis',g:1,x:318,y:511,w:39.5,h:35,geenpop:1,svg:'<path d="M-4-7.200h12a2.200 2.200 0 0 1 2.200 2.200v10a2.200 2.200 0 0 1-2.200 2.200h-12l-6.200-7.200z" fill="none" stroke="#0c0c0c" stroke-width="1.500" stroke-linejoin="round"/><path d="M-.8-3.200l6.400 6.400M5.600-3.200l-6.400 6.400" stroke="#0c0c0c" stroke-width="1.500" stroke-linecap="round"/>'},
  {c:'123',g:1,x:2.8,y:556,w:41.2,h:35,fs:14,id:'num',geenpop:1},{g:1,x:47.5,y:556,w:39.5,h:35,svg:'smile'},{c:'空格',id:'spatie',geenpop:1,x:90.5,y:556,w:180.5,h:35,fs:13.8},{c:'換行',id:'enter',geenpop:1,g:1,x:275,y:556,w:82.5,h:35,fs:13.8});
 return{t,wissel:{enter:['確認','換行']}}})();
