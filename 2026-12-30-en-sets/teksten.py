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
ad('Video1-1','Creator: 7 years of blaming my ex','V','1851562026187801','Zeven jaar de ex de schuld geven, en dan lezen dat hij meer van haar hield dan zij dacht.','''For 7 years I told everyone the same story: he never cared as much as I did.
Then an AI read our whole chat, and one number shut me up…

7 years of blaming my ex.
To my friends. My sister. My mum.
Same version every time: I did everything, he just sat there.

So I opened our old WhatsApp, exported the chat and uploaded it to Ollie. To finally prove it.

Ollie is an AI. He reads every message in a chat, from the first "hi" to the last "ok", and writes you a report about what was really going on.

The first page made me laugh.
Me: "lineup is out. we're going."
Leo: "dont book anything yet."
Me again, months later: "we're going."
Leo again: "dont book anything yet."
He called it one of the funniest running jokes he'd ever read. I'd forgotten all about it.

Then I scrolled down.

"Who's still more in love?"

Leo, 64%. Me, 36%.

I put my hand over my mouth and I left it there.

He'd found the messages I never told anyone about. "miss u today again." "ur my favourite person to do nothing with." I'd left those out of the story. For seven years.

And then he explained what really broke us. Leo never said what he actually wanted. So I filled the silence with plans and questions and checking up on him. And the more I filled it, the quieter he got.

Not a villain. Not a victim. Two people making the same mistake from opposite ends.

The last page is called "Back together, or let go?"
I'm not telling you which one it said.

You've got a story like that too. One you've told so often you've stopped checking it.

The ex who "never cared".
The friend who "just disappeared".
The one you swear you're over.

Your friends only ever heard your version. Ollie reads both.

The start of your report is free. Go and find out what you've been leaving out.

P.S. Don't read it on the bus.''','7 years of blaming him. Then I read this','He read our whole chat. I wasn\'t ready. ⭐ 4.7 stars',us=[('My mum','My mom'),('on the bus','at work')],nota='Bekeken en kloppend gemaakt: Leo 64% en zij 36%, "dont book anything yet", "ur my favourite person to do nothing with" en de pagina "Back together, or let go?" staan allemaal in de video. CapCut-logo is eraf.')
ad('Video1-2','Creator: thinking it would be on my side','V','1475478904691061','Chat geüpload om gelijk te krijgen, en zelf op haar plek gezet.','''I had my chats with my ex analysed so I could finally say "told you so".

I'd already picked who I was going to send it to.

Every friend I have knows my side. He was distant. He was vague. He was always "in his head". I was the one who tried.

So I exported our whole WhatsApp chat and uploaded it to Ollie, an AI that reads every single message and says what he honestly thinks. I made a cup of tea. I got comfortable. I was sure it would be totally on my side.

It was not totally on my side. 💀

He wasn't mean about it. He was just thorough.

He agreed that Leo was vague. "im just in my head rn." I asked, "in your head about what?" He never answered. I felt great about that page.

Then Ollie got to me.

Who's chasing who? Me. By a mile.
Who's still more in love? Not me. Him.
Messages typed, sent and then deleted? Him 9. Me 11.

Eleven. I'd have sworn it was two.

And our chances of getting back together: 12 out of 100.

But the bit that really got me was why it ended. He never told me what he wanted, and I never stopped asking. Plans, questions, checking in. I thought that was love. On the page it looked a lot like pressure.

I sat there with my hand over my mouth for a good five minutes.

The thing about being right is that it's comfortable. It means there's nothing for you to look at.

Ollie doesn't take sides. He'll tell you where they messed up. Then he'll turn the page.

Chats people upload when they're sure they'll win:
• the ex who was "impossible"
• the friend who "changed"
• the sister who "always starts it"
• the group chat where everyone agrees with you

The start of your report is free. I'd sit down first.

P.S. I didn't send it to anyone.''','I was sure it would be on my side','He read both sides. Then he got to me. ⭐ 4.7 stars',us=[('analysed','analyzed'),('a cup of tea','a coffee')],nota='Bekeken en kloppend gemaakt: 12 op 100, verwijderde berichten 11 en 9, "im just in my head rn" en wie wie achternaloopt staan in de video. Andere punten dan bij Video1-1, zodat de twee ads niet hetzelfde vertellen. CapCut-logo is eraf.')
ad('Ollie-Hey','Animatie: twintig minuten voor "hey"','V','2696257490890872','Vroeger praatten jullie over alles, nu kost één "hey" je twintig minuten.','''You know what hurts?

Not the big fight. Not even the goodbye.

It's that you two used to talk about everything. What you had for lunch. What you were scared of. Which of your friends was going to get divorced first.

And now it's late, you're lying in bed, and you've been typing for twenty minutes.

"I miss you."

Delete.

"I m"

Delete.

"hey"

Send.

Twenty minutes. Three letters. And everything you actually wanted to say is still sitting in your chest.

I get it. You want to know if your ex still loves you. And there's nobody you can ask. Your friends are tired of the subject. Your ex is the last person you'd ask. And you've read that last conversation so often you could recite it.

So ask someone who's never read it.

Ollie is an AI. A small, round, very patient one. You upload your chat, and he reads all of it. Not only the ending. The beginning too, when you were still sending each other forty messages before breakfast.

Then he writes you a report about what he sees.

Sometimes what he sees is this:

"You love each other SO much. And you're SO bad at saying it."

He can't tell you what they're thinking. Nobody can, and be careful with anyone who says they do.

But he can show you what's changed. When the long messages got short. Who stopped asking questions first. The week "good night ❤️" turned into "night".

Maybe you'll read it and finally let it go. Maybe you'll read it and know exactly what to send instead of "hey".

It works for the ex you still think about. The one you never really finished with. The friend you drifted away from without a single argument.

There are a lot of people floating around out there, all waiting for the other one to say something first.

The start of your report is free.

Before you spend another twenty minutes on three letters, upload the chat.

P.S. Whatever you do, don't send the "hey" yet.''','Twenty minutes to type "hey"','He can\'t read their mind. He can show you what changed. ⭐ 4.7 stars',nota='Volgt de video van begin tot eind: alles bespreken, "I miss you" typen en weer wissen, "hey" sturen, en Ollies zin "You love each other SO much". Het slot over ronddrijvende mensen verwijst naar de zee vol zwembanden.')
ad('Ollie-What-Day','Animatie: 14 keer "I miss you", 0 plannen','V','1699043411681733','Hij zegt het 14 keer, zij vraagt steeds "what day?", en daar komt nooit antwoord op.','''Fourteen times he texted me "I miss you".

Fourteen. I know, because I smiled at every single one of them. Lying on my bed, feet in the air, like I was fifteen.

And every time I thought: this is it. Now he's going to ask me out.

My friends said he sounded sweet. My friends also said that about the last one.

So I uploaded our chat to Ollie.

Ollie is an AI. You give him a whole chat, he reads every message in it, and he tells you what he honestly thinks. I thought he'd say something about the hearts.

He put all of them on a calendar.

A heart on Monday. A heart on Wednesday. Two in one weekend. It looked lovely. It looked like somebody who really, really missed me.

Then he counted the plans.

Zero.

Not "a few that fell through". Not "he's been busy". Zero.

And then he showed me my side.

"What day?"

"What day?"

"Okay, but WHAT DAY?"

I'd asked him three times. I hadn't even noticed. I remembered every "I miss you", and I'd completely forgotten that he never once answered the question.

Oh.

He didn't miss me. He missed the question.

I laughed. Then I didn't. Then I laughed again, because honestly, how do you argue with a calendar?

That's what's so strange about reading your own chat. You remember how it felt. Ollie looks at what it says.

Try it with the one who's always "so busy right now".

The one who'll "definitely" see you soon.

The ex who misses you mostly after eleven at night.

The friend who's been saying "we HAVE to catch up" since last summer.

Maybe there's a plan in there that you missed. Maybe there are fourteen hearts and an empty diary.

The start of your report is free.

So upload the chat. See what Ollie thinks.

P.S. If somebody misses you, they'll know what day it is.''','14 "I miss you" texts. Zero plans','He put them all on a calendar. ⭐ 4.7 stars',us=[('an empty diary','an empty calendar')],nota='Volgt de video: de 14 hartjes op de kalender, de stempel ZERO, haar drie keer "What day?" en de slotzin "He missed the question".')
ad('01-Red-Card','Voetbal: rode kaart','V','2440970442977382','Ze uploadt de chat om te bewijzen dat ze gelijk heeft, en krijgt zelf de rode kaart.','''I uploaded our chat to prove I was right.

And for about eight seconds, I was. 🟥

Let me take you through the match.

Twelve arguments, one chat, him against me. I gave the whole thing to Ollie. He's an AI that reads every message, both sides, first to last, and says what he honestly thinks.

First half.

Who made the peace offers? Me 9, him 3.
I did a little nod.

Who was rage baiting? Me 1, him 17.
Seventeen! I looked around for someone to high-five.

Who started the arguments? Me 2, him 10.
At this point I was basically doing a lap of honour. I was already working out what I'd send him, and in what order.

Then Ollie went to the video review.

"Jumping to conclusions?"

Wait…

8:01, him: "brb".
8:04, me: "Who is she?"

Three minutes. The man had been gone for three minutes. He was probably looking for a charger.

Red card. Me. No appeal.

Okay, so we're NOT sending him that last one.

And that's the thing about Ollie. He doesn't take sides. Not his, and annoyingly, not mine either. He just shows you what your conversations actually say, with the messages next to it so you can't argue.

I was right about almost everything. It's the "almost" I keep thinking about.

Chats people upload when they're sure they've already won:

The boyfriend who "starts everything".
The sister who "can't take a joke".
The flatmate and the bins.
The mum who's "just asking".
The group chat with one person in it who's the problem. (Everyone thinks it's someone else.)

You might win. You might win 17 to 1.

But somewhere in that chat there's a "brb" with your name on it.

The start of your report is free. Still think you're right?

P.S. It was a charger.''','I was right. Until the video review','Ollie doesn\'t take sides. Not even yours. ⭐ 4.7 stars',us=[('the match','the game'),('a lap of honour','a victory lap'),('The flatmate and the bins','The roommate and the dishes'),('The mum who','The mom who')],nota='Eigen ad; Brandon heeft hem niet. Als voorbeeld nam ik zijn ad "wie is hier toxic", want die heeft dezelfde wending. Alle standen (9-3, 17-1, 10-2) en "brb" om 8:01 staan in de video.')
ad('02-No-Goal','Voetbal: afgekeurd doelpunt','V','1699043411681733','"I miss you" van de ex. Ze juicht al, tot de videoscheids meekijkt.','''My ex just texted me "I miss you".

And I want to be honest about what happened next. I was on my knees, arms in the air, sliding across the grass. In my head there was a whole stadium singing.

GOAL! We're SO back!

I'd picked the outfit. I'd forgiven him for at least two things he never said sorry for. I was thinking about what to call the dog.

Hold on.

It's going to video review. ⚽

Because somewhere between the goal and the celebration I did one sensible thing. I uploaded our chat to Ollie.

Ollie is an AI. He doesn't just look at the last text. He reads the whole chat, from the very first message, and tells you what he honestly thinks. No excitement. No butterflies. He just watches the replay.

And this is what was on the replay.

"I miss you." He'd said it before.
And before that.
And before that.

Six times.

Six texts. Six chances to say "Friday, eight o'clock, I'll pick you up".

Actual dates?

ZERO.

No goal.

I stood there for a second. Then I asked the only question that mattered. "So what do I text him back?"

A calendar.

…Actually, that's fair.

Because here's what one text does to you. It makes you forget the other five. You read those three words and suddenly it's a new season and anything can happen. Ollie hasn't forgotten the other five. He's got them lined up next to each other.

So before you celebrate, get it checked:

The ex who "just wanted to see how you are".
The one who comes back every time you've got over him.
The "I've changed" text.
The one who misses you, but never on a day of the week.

Maybe it's a goal. It does happen, and then you can take your shirt off and run at the crowd.

But don't just read the last text. See what Ollie thinks of all of them.

The start of your report is free.

P.S. I sent him the calendar. I'll let you know.''','He misses you. How many dates?','Don\'t just read the last text. ⭐ 4.7 stars',nota='Eigen ad; Brandon heeft hem niet. Als voorbeeld nam ik zijn ad over de ex die steeds "I miss you" stuurt. Volgt de video: het doelpunt, de videocontrole, 6 berichten en 0 dates, en het antwoord "A calendar".')
for a in A:
    t=a['uk']
    for x,y in a['us']:
        assert x in t,(a['code'],x); t=t.replace(x,y)
    a['ustekst']=t; a['link']=V+a['bron'] if a['bron'] else None
    assert 'randon' not in a['uk']+a['kop']+a['besch']
if __name__=='__main__': print(len(A),[ (a['code'],len(a['uk'])) for a in A])
