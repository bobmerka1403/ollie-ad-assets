import re
V='https://www.facebook.com/ads/library/?id='
STER='⭐ 4.7 stars. The honest answer you\'ve been looking for'
LIKE='''Think of someone you like.

If an AI read your Instagram chat with them, would it say they like you too?

Take a screen recording of the chat and upload it to Ollie. He's an AI that reads both sides and writes you a report about what he thinks is really going on.

You get his honest opinion, plus the messages that gave it away.

Pick the chat you never quite worked out:

The friend you secretly fancy.
The ex who still pops up every Sunday.
The one you text every night but have never been on a date with.

And before you read it, take a guess.

Who will Ollie say is doing most of the flirting?

What if it's you?'''
A=[]
def ad(code,naam,soort,bron,idee,tekst,kop,besch=STER,us=(),nota='',stil=None,ai=False): A.append(dict(code=code,naam=naam,soort=soort,bron=bron,idee=idee,uk=tekst.strip(),kop=kop,besch=besch,us=us,nota=nota,stil=stil,ai=ai))

ad('S01','AI-chat sinds september','S','30203099455962775','Raad zelf in welke maand het flirten begon, en kijk of de AI het met je eens is.','''Guess the month the flirting started.

Then see if Ollie agrees with you.

Ollie is an AI that reads Instagram chats. Upload a screen recording of yours and he writes a report on what he thinks is going on between the two of you, and why.

You might think of that one compliment late at night.

Ollie might point at the week he started sending you photos of curtains, asking which ones would suit his new flat.

Try it with the person you're seeing, an old friend, or the one you never figured out.

How far would you have to scroll to find the very first move?''','When did it become flirting?','Guess the month before you read the report. ⭐ 4.7 stars',us=[('new flat','new apartment')])
ad('S02','Tekstkaart: beste vriend van je vriend','S','1192246483185708','Denk aan iemand die je leuk vindt: zou een AI zeggen dat het wederzijds is?',LIKE,'Do they like you back?','Which message would give you away? ⭐ 4.7 stars',us=[('secretly fancy','secretly like')])
ad('S03','Tekstkaart: friendzone','S','2241371720090337','Brandon gebruikt hier precies dezelfde tekst als bij S02. Wij dus ook.',LIKE,'Do they like you back?','Which message would give you away? ⭐ 4.7 stars',us=[('secretly fancy','secretly like')])
ad('S07','Carrousel: story voor één persoon (4 kaarten)','S','1543588097350479','Vriendinnen zagen één screenshot, de AI las alle 417 berichten.','''My friends got one screenshot.

Ollie got all 417 messages.

Ollie is an AI. I uploaded a screen recording of my Instagram chat with the guy I like. He read both sides and wrote a report about what he thinks is going on between us.

My friends were still arguing about whether "who you out with tonight?" sounded jealous.

Ollie noticed it was the third time he'd asked.

And that I'd given him the same easy way out every single time.

Swipe to see what happened when I answered differently.

Then try it with your crush, your ex, or the friend who always asks who you're out with.

What would Ollie say about the question they keep asking?''','I posted it for one guy','Then he replied. ⭐ 4.7 stars',ai=True,nota='Koppen per kaart, zelfde idee als Brandon: 1 "I posted it for one guy" · 2 "Three messages later" · 3 "The AI read all 417 DMs" · 4 "So I finally asked"')
ad('S46','Carrousel: paragnost (6 kaarten)','S','1838388887463298','Zij betaalde zes keer een paragnost en gaf daarna de hele chat aan de AI.','''Six readings. That's what she paid a psychic for, to find out how he feels about her.
Then she gave Ollie their whole chat. He's an AI that reads every message.

She fired her psychic 🔮

Psychics guess.
Horoscopes guess.
Friends say "he's just busy".
Not one of them has read the chat.

Ollie has.
You give him the whole thing, right back to the very first "hey", and he reads all of it.
Then he writes a full report about the two of you.
What's really going on. Where it changed. What you can't see because you're standing too close.

She read it three times.
Things she'd been puzzling over for a year were suddenly there in writing.

People bring Ollie:
💬 the one who's "not ready"
💬 the guy who only texts after midnight
💬 the ex who keeps coming back
💬 the group chat where everyone says "he's just busy"

Psychics guess.
Ollie reads.''','She Fired Her Psychic','Your whole chat. One full report. ⭐ 4.7 stars',ai=True,nota='Weggelaten: Brandon zegt dat je daarna vragen kunt blijven stellen. Dat kan bij Ollie niet.')
ad('V06','Hij liket elke story','V','1514535400652675','Hij kijkt als eerste naar elke story, maar vraagt haar nooit mee uit.','''He's always the first to watch my stories. We have never once been on a date.

I post my lunch, Jake's there. I post a beach, I get two heart eyes.

I say, "Saturday?"

"Let me check."

Two days later I ask if he checked. "Check what."

My friends couldn't hear about it any more. So I told someone who'd never heard my side of it.

He's called Ollie and he's an AI. He reads a whole chat, first message to last, and says what he honestly thinks of everyone in it.

I gave him all 312 messages. I wanted to know why this man likes everything about me except the part where we actually meet.

"He doesn't want a date," Ollie wrote. "He wants a free show."

Then he told me to ask Jake one last time, without a joke at the end to make it easier for him.

"Do you actually want to go out with me?"

A second later my phone lit up.

Jake liked your story.

I laughed so loudly I woke my flatmate. And that was me, finally done.

Three people had been saying it for months. But they love me. Ollie doesn't know me at all, and that's why I believed him.

Now I keep thinking about who's next.

My mum, who's "not upset".

My ex, who still texts on my birthday.

The group chat, because one of us is the problem and we all think it's somebody else.

It's a bit like a scratch card. It could be the sweetest thing anyone's ever said about you. It could be the thing everybody else already knew.

The start of your report is free, so all you're risking is being right.

Who are you giving him first?

P.S. If he says something nice, enjoy it. He's not saying it to be polite.''','312 messages. Zero dates.','One honest answer. The start is free. ⭐ 4.7 stars',us=[('any more','anymore'),('my flatmate','my roommate'),('My mum','My mom'),('scratch card','scratch-off ticket')])
T7='''I'm 44. I have a job, a flat and a pension, and last month I needed an AI to tell me whether a man was flirting with me.

I'd posted a video of a traffic jam. Brake lights, nothing else. You can hear me laugh for about a second.

Mark wrote, "i watch your stories with sound".

I wrote, "good night haha".

Then I lay awake for an hour, reading it over and over like a teenager. Is he just being nice? Or am I imagining things?

So I asked Ollie.

Ollie is an AI. You give him a whole chat, he reads every message in it, and he writes you a report about what's really going on between the two of you.

I gave him all 398.

"He's flirting. You're being 'polite'."

He showed me that every time Mark said something sweet, I sent back a "haha". As if I was holding the door open so he could leave.

So I typed, "are you flirting with me?" No haha this time.

Three dots appeared. I have never stared at a phone that hard.

The funny thing is, you think you know what he'll say. I was certain he'd tell me to calm down.

Give him your crush, and he might say it's real. Or that it never was.

Give him your husband, and he might find the week you two stopped joking.

Give him your sister. Your mum. Your best friend. Give him the family group and find out who's really in charge.

Why not just ask a friend? Because you'll tell her your half. Ollie reads both.

He doesn't take sides. Not even yours. That's the slightly scary part, and also why you can't stop reading.

The start of your report is free.

So pick one chat. Say out loud what you think he'll find.

Then go and see how wrong you are.

P.S. You'll open it to read about them. Wait until you get to the part about you.'''
U7=[('a flat and a pension','an apartment and a 401(k)'),('Your mum.','Your mom.')]
ad('V07','44: flirt hij met mij?','V','1496744288495586','Vrouw van 44 laat een AI beslissen of een man met haar flirt.',T7,'He watches my stories with sound','He read all 398 messages. ⭐ 4.7 stars',us=U7)
ad('V07 kopie','44: flirt hij met mij? (zonder het opnemen)','V','1496744288495586','Zelfde ad en dus dezelfde tekst als V07.',T7,'He watches my stories with sound','He read all 398 messages. ⭐ 4.7 stars',us=U7,nota='Zelfde tekst als V07. Alleen de video verschilt, dus je ziet eerlijk welke versie wint.')
ad('V10','Eén koffie, 11 maanden stil','V','1150832734390766','Ze dacht dat hij verdween na één koffie. De fout zat in haar antwoord.','''One coffee. Then eleven months of nothing.

At least, that's how I'd always told it.

Peter bought a bookcase from me. And then he just kept writing, for two years. How's your dad today? You cut your hair. I saw a yellow raincoat and thought of you.

It took him all that time to ask me for a coffee. I went home smiling.

And then it went quiet.

I must have typed "did i say something wrong?" ten times. I deleted it ten times.

In the end I asked Ollie. He's an AI who reads old chats the way a good friend would, if that friend had all night and no reason to be polite.

I gave him all 624 messages. He found it in one of the very last.

"Next time you pick the place."

"He asked you out," Ollie wrote. "You sent a heart."

I had to go and stand outside for a minute.

So I wrote, "ok. i've picked the place."

"341 days 🙂"

He'd been counting.

Nearly a year, over one message I'd read the wrong way.

You've got a chat like that too. It went quiet, and you've been telling yourself a story about why.

A brother. An old friend. A daughter who only sends a thumbs up. The one who got away.

Maybe your story's right. Maybe it's been wrong for years.

You can't check it yourself, because you were in it. You'll read it the way you always do.

Ollie reads it for the first time. Every message, from the first hello. Then he writes you a full report. Who was trying. Who stopped. The day it changed.

You might smile. You might cry a little. You might find out it was never your fault.

The start of your report is free. Give him the one that went quiet.

P.S. I nearly didn't bother. I thought, it's been too long. He'd been counting the days.''','Eleven months of silence, over one heart','Give him the chat that went quiet. ⭐ 4.7 stars',us=[('bookcase','bookshelf')],nota='In de video zelf staat "bookcase". In de Amerikaanse tekst wordt dat bookshelf.')
ad('V11','Allebei een relatie','V','1715993893533093','Hij heeft een vriendin, zij een vriend, en ze appen elke nacht.','''He has a girlfriend. I have a boyfriend. And every night, once they're both asleep, we ask each other how our day was.

That's it. That's all it is.

We always say what good friends we are. Best friends in the world. Totally normal. So normal.

Then I got the job I'd wanted for years. My boyfriend was in the next room. I was still in the hall with my coat on, and the first person I told was Matt.

I couldn't ask my friends about it, because then it would be real.

So I asked Ollie. He isn't a person, which helped. He's an AI that reads all your messages with someone and tells you what the two of you aren't saying.

I asked him if I was losing my mind. And if I was the only one who felt this.

He read 1,460 messages.

"You're both pretending," he wrote.

He'd gone looking for the nights we didn't talk. He found two. My boyfriend's birthday, and his girlfriend's.

I put my phone face down and stared at the ceiling for a while.

I'd been wondering for months. Ollie knew after one read.

So here's a little game. Think of the first person you'd tell. Good news, bad news, the daft thing the dog did.

Got them?

Now ask yourself what that is, exactly. A friend? More? Less than you'd like?

You've got an answer. Ollie will have one too. They might not match.

He's not going by your star sign. He's reading what you both really wrote. He could tell you it's all in your head. He could tell you it's been in both your heads since spring.

It works with a crush, an ex, a husband, a best friend, your mum, or a whole group of people who swear they're "fine".

The start of your report is free. Go and find out what he thinks you two are.

P.S. The scariest chat to give him isn't the one you worry about. It's the one you're sure about.''','We only missed two nights','You have an answer. He\'ll have one too. ⭐ 4.7 stars',us=[('in the hall with','in the hallway with'),('the daft thing','the silly thing'),('your mum','your mom')])
ad('V21','Generaal: ben ik toxic?','V','2440970442977382','Hij is zeker van zijn gelijk, tot de AI de foto terugvindt.','''In my defence, it was a really good raccoon.

I'll explain the raccoon.

My girlfriend wanted to talk about Sunday. I sent her a picture of a raccoon.
That night she wrote me the longest text of her life. I said I'd fallen asleep.

That's my whole side of the story, and I felt good about it. So I gave the chat to Ollie to find out who the toxic one was.

Ollie is an AI who reads a whole chat, first message to last, and says what he honestly thinks. I gave him 187,412 messages and made some popcorn.

He found the soup she left at my door. I wrote "k thx".
He found 47 goodnights in a row, all hers.
He found the raccoon.

"You were not asleep. You sent the raccoon to four other people."

I've put the popcorn down.

Chats people upload when they're sure they're right:
The girlfriend who's "too sensitive".
The sister who "started it".
The flatmate and the dishes.
The dad who "never listens".

The start of the report is free. I'd sit down first.

Every chat has a Jake in it. Do you know who yours is?''','Finally Know Where You Stand','⭐ 4.7 stars. The honest answer you\'ve been waiting for',us=[('my defence','my defense'),('The flatmate','The roommate')],nota='Draait al in Engeland (26-12) en Amerika (25-12), met precies deze tekst. Hij staat erbij omdat je alles wilt.')
ad('Video1-1','Creator: 7 years of blaming my ex','V','1851562026187801','Zelfde haak als Brandon: jaren de ex de schuld geven, en dan lees je dit.','''For 7 years I told all my friends the same story: he ruined it.
Then an AI read our whole chat, and the line it picked out was one of mine…

7 years of blaming my ex.
To my friends. My sister. My mum.
Always the same version: I did everything, he never tried.

So I uploaded our chat. To prove it.

Ollie read every single message, from the first "hi" to the last "ok".

Then he wrote me a report.
The first part made me laugh.
The next part didn't.

He found where it turned. He quoted my own words back to me.
And for the first time I read them from his side.

I went over that bit three times.

But he didn't leave me sitting there. The end was kind: what was real, what broke it, and whether to go back or let go.

How it works:
Ollie is an AI on a website.
You export the chat and upload it.
He reads all of it, first message to last.
He shows you the messages that prove it.

WhatsApp on iPhone: open the chat → tap the name at the top → Export Chat → Without Media.
Android: open the chat → ⋮ → More → Export chat → Without media.

The preview is free. You only pay if you want the full report.

Go and find out who it really was.''','7 years of blaming him. Then I read this','An AI reads your whole chat. ⭐ 4.7 stars',us=[('My mum','My mom')],nota='Haak van David, tekstidee van Brandons ad met dezelfde haak. CapCut-logo aan het eind is eraf.')
ad('Video1-2','Creator: thinking it would be on my side','V','1475478904691061','Chat geüpload om gelijk te krijgen, en zelf de schuldige blijken.','''Every friend I have knows my version.
He was cold. He was selfish. He wasted my time.
So I gave our old WhatsApp chat to an AI, to have it in writing. I was sure it would be on my side.

It was not on my side.

The AI is called Ollie. He reads every message in a chat, start to finish, and says what he honestly thinks. Ollie wasn't mean about it, just thorough.

He found every time my ex asked to talk, and every time I changed the subject.
He found who said sorry, and who got left on read.
He found when it really ended. That wasn't the day we broke up.

I had to put my hand over my mouth.

The thing about blaming someone is that it's comfortable.
It means none of it was ever yours to fix.

But the last page wasn't a punishment. Take what's true. Say it once. Then put it down.

Chats people are brave enough to read again:
• the old WhatsApp with the ex you still blame
• the messages with the friend you "fell out with"
• the chat with your dad from the year you stopped talking

Sometimes closure isn't hearing sorry.
Sometimes it's saying it.

The start of your report is free.''','I thought it would be on my side','Ready for the other half of the story? ⭐ 4.7 stars',us=[],nota='Haak van David. Brandon heeft geen ad met precies deze zin; dit is zijn ad met hetzelfde verhaal. CapCut-logo is eraf.')
ad('Ollie-Hey','Animatie: twintig minuten voor "hey"','V','2696257490890872','Vroeger praatten jullie over alles, nu durf je amper "hey" te sturen.','''Rule one of texting your ex: "hey" is never just "hey".

You used to talk about everything.
Now it takes you twenty minutes to type three letters. And then you delete them.

Before you send it, do this first.

Step 1. Export the chat with your ex.
Step 2. Upload it to Ollie, the AI that reads a whole chat and tells you what he honestly thinks.
Step 3. Read it alone. With a drink.

He can't tell you what your ex is thinking.
He can show you what changed between you. And when.

Works for:
• the ex you haven't spoken to since summer
• the chat that stopped halfway through a fight
• the one you both left on "seen"

The start of your report is free.

Some exes don't need a "hey". You need to read it first.''','Before You Text Your Ex "Hey"','See what changed first. ⭐ 4.7 stars',nota='Eigen video van David, zonder tekst van hem. Dit is de Brandon-ad met hetzelfde idee.')
ad('Ollie-What-Day','Animatie: 14 keer "I miss you", 0 plannen','V','1699043411681733','Hij zegt het 14 keer, maar er komt nooit een plan.','''14 "I miss you" texts. One very simple question back. 📅

Fourteen times he told her he missed her.
Zero times he made a plan.

"What day?"
"What day?"
"Okay, but WHAT DAY?"

So she uploaded their chat to Ollie. To finally stop wondering.

Ollie is an AI that reads every message between two people. Then he writes what he really thinks.

He found all the "I miss you"s.
And he found what happened every time she asked a real question.

Does he miss you? Or does he miss being answered?

How it works:
1. Export your chat.
2. Upload it at whatolliethinks.com.
3. Ollie reads every message. Even years of them.
4. Read the start of your report for free.

Exes. Almosts. Situationships.
If it's in the chat, Ollie can read it.''','What did Ollie notice?','14 texts, 0 plans. ⭐ 4.7 stars',nota='Eerste zin en kop zijn van David. Brandon heeft een ad met bijna hetzelfde verhaal (ook 14 keer "I miss you"), daar komt de opbouw vandaan.')
ad('01-Red-Card','Voetbal: rode kaart','V',None,'Ze wilde bewijzen dat ze gelijk had. Ollie bekeek de herhaling.','''She uploaded the chat to prove she was right. Then Ollie checked the replay. 🟥

More reasonable? Her.
Starting stuff? Him.
Jumping to conclusions? …Ah.

Ollie is an AI that reads your whole chat, both sides, and tells you what he honestly thinks. He doesn't take sides. Not even yours.

Still think you're right? The start of your report is free.''','Who got the red card?','See both sides of the conversation. ⭐ 4.7 stars',nota='Helemaal van onszelf, geen Brandon-origineel. Eerste zin en kop zijn die van de maker; ik heb er uitleg over Ollie aan toegevoegd.')
ad('02-No-Goal','Voetbal: afgekeurd doelpunt','V',None,'"I miss you" van de ex. Zij juicht al, tot de videoscheids meekijkt.','''"I miss you." She's already celebrating. Then the commentator calls for a replay. ⚽

He's said it six times.
Actual dates? Zero.

Don't just read the last text. Ollie is an AI that reads the whole chat, first message to last, and tells you what he honestly thinks.

What would he say about yours? The start of your report is free.''','Six texts. How many dates?','See what Ollie thinks of the full chat. ⭐ 4.7 stars',nota='Helemaal van onszelf, geen Brandon-origineel. Eerste zin en kop zijn die van de maker; ik heb er uitleg over Ollie aan toegevoegd.')
for a in A:
    t=a['uk']
    for x,y in a['us']:
        assert x in t,(a['code'],x); t=t.replace(x,y)
    a['ustekst']=t; a['link']=V+a['bron'] if a['bron'] else None
    assert 'randon' not in a['uk']+a['kop']+a['besch']
if __name__=='__main__': print(len(A),[ (a['code'],len(a['uk'])) for a in A])
