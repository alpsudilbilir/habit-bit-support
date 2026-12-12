# Guide articles for HabitBit. Edit here, then run: python3 _build.py
# Each body is plain HTML (h2, p, ul, ol, blockquote). Keep claims sourced in "sources".

ARTICLES = [
{
"slug": "how-to-start-a-small-habit",
"no": 1, "cat": "Guide", "color": "#10B981", "img": "start-small",
"date": "2026-12-12",
"title": "How to start a small habit you can actually repeat",
"description": "A practical way to start a new habit: make it tiny, tie it to something you already do, track it with one tap, and protect the streak on bad days.",
"answer": "Start with a version of the habit so small it feels almost silly: one push-up, one page, one minute. Attach it to something you already do every day, mark it the moment it is done, and keep that tiny version on bad days instead of skipping.",
"body": """
<p>Most new habits do not fail because the goal was wrong. They fail because the first version asked for too much on a normal Tuesday. A 45-minute workout plan works on the day you write it. It rarely survives a late meeting, a bad night of sleep or a sick kid.</p>
<p>The fix is not more motivation. Motivation fades. The fix is a habit that is small enough to happen anyway.</p>

<h2>1. Shrink the habit until it fits a bad day</h2>
<p>Pick the habit you want, then cut it down until you could still do it on your worst day this month. Not your average day. Your worst one.</p>
<ul>
<li><strong>Read more</strong> becomes <em>read one page</em>.</li>
<li><strong>Work out</strong> becomes <em>put on training clothes and do one set</em>.</li>
<li><strong>Meditate</strong> becomes <em>sit for one minute</em>.</li>
<li><strong>Write</strong> becomes <em>write one sentence</em>.</li>
</ul>
<p>It feels too small. That is the point. You are not training the push-up yet; you are training the act of showing up. Doing more is always allowed. Doing less than the minimum is not.</p>

<h2>2. Give it a fixed place in your day</h2>
<p>A habit needs a cue: something that already happens and reminds you to act. The most reliable cues are things you do every day without thinking, like making coffee, brushing your teeth or sitting down at your desk.</p>
<p>Write the plan as one sentence: <em>After I pour my morning coffee, I will read one page.</em> Psychologists call this an implementation intention. In a well known review of 94 studies, people who made "when X happens, I will do Y" plans reached their goals noticeably more often than people who only set the goal.</p>

<h2>3. Make the start obvious and the friction low</h2>
<p>Put the book on the coffee machine. Leave the yoga mat open. Keep the journal on the pillow. Every step you remove between the cue and the habit makes the habit more likely on a tired day.</p>

<h2>4. Mark it the moment it is done</h2>
<p>Tracking turns an invisible effort into something you can see. Research on goal progress shows that monitoring helps, and it helps most when progress is actually recorded rather than kept in your head.</p>
<p>Keep the tracking itself tiny. One tap, one square. If logging a habit takes longer than doing it, you will stop logging. A visual grid works well here because a filled square is a small reward on its own, and a row of them is hard to ignore.</p>

<h2>5. Plan for the bad day before it arrives</h2>
<p>Decide now what the minimum looks like when everything goes wrong. On those days, do only that. One page still counts. One minute still counts. The goal is to keep the identity of someone who does this thing, not to hit a number.</p>
<p>If you do miss a day, the research is reassuring: a single miss does not reset the process. What matters is the next day. A simple rule many people use is <em>never miss twice</em>.</p>

<h2>6. Grow it only after it feels automatic</h2>
<p>Once the tiny version happens without negotiation for a few weeks, raise the floor a little: two pages, five minutes, two sets. If the habit starts slipping, step back down. The habit is the foundation; the size is adjustable.</p>

<h2>A simple starting checklist</h2>
<ol>
<li>Choose one habit. Just one.</li>
<li>Shrink it to a version you could do on your worst day.</li>
<li>Write: "After I ___, I will ___."</li>
<li>Remove one step of friction tonight.</li>
<li>Track it with one tap as soon as it is done.</li>
<li>Decide what the minimum looks like on a bad day.</li>
</ol>
<p>Start tomorrow with one square. Then do it again.</p>
""",
"sources": [
("Gollwitzer, P. M., & Sheeran, P. (2006). Implementation intentions and goal achievement: A meta-analysis of effects and processes. Advances in Experimental Social Psychology, 38, 69–119.", "https://doi.org/10.1016/S0065-2601(06)38002-1"),
("Harkin, B., et al. (2016). Does monitoring goal progress promote goal attainment? A meta-analysis of the experimental evidence. Psychological Bulletin, 142(2), 198–229.", "https://doi.org/10.1037/bul0000025"),
("Lally, P., van Jaarsveld, C. H. M., Potts, H. W. W., & Wardle, J. (2010). How are habits formed: Modelling habit formation in the real world. European Journal of Social Psychology, 40(6), 998–1009.", "https://doi.org/10.1002/ejsp.674"),
],
},
{
"slug": "how-long-does-it-take-to-form-a-habit",
"no": 2, "cat": "Habit science", "color": "#5AC8FA", "img": "how-long",
"date": "2026-12-12",
"title": "How long does it take to form a habit?",
"description": "Not 21 days. A real-world study found it took a median of 66 days for a daily behaviour to become automatic, with a range from 18 to 254 days. Here is what that means for you.",
"answer": "In the best known real-world study, it took a median of 66 days for a new daily behaviour to become automatic, and individual results ranged from 18 to 254 days. Simple habits form faster than complex ones, so plan for about two months, not 21 days.",
"body": """
<p>You have probably heard that it takes 21 days to build a habit. It is a neat number, and it is not what the research says.</p>

<h2>Where the 21-day idea came from</h2>
<p>The figure is usually traced to the 1960s book <em>Psycho-Cybernetics</em> by plastic surgeon Maxwell Maltz, who observed that patients took <em>a minimum of about 21 days</em> to get used to a change in their appearance. Over the decades "a minimum of about 21 days" was simplified into "21 days", and an observation about getting used to a change became a rule about forming habits.</p>

<h2>What the research found</h2>
<p>In 2009, researchers at University College London followed about 96 volunteers who each picked one new daily behaviour, such as drinking a glass of water with lunch, eating a piece of fruit or going for a short run. Every day for 12 weeks, participants reported whether they did it and how automatic it felt.</p>
<p>The results:</p>
<ul>
<li>The median time to reach peak automaticity was <strong>66 days</strong>.</li>
<li>The range was huge: from <strong>18 days to 254 days</strong>.</li>
<li>Simpler behaviours, like drinking water, became automatic faster than more demanding ones, like exercise.</li>
<li>Automaticity rose fastest in the early days and then levelled off, like a curve flattening out.</li>
</ul>

<h2>What "formed" really means</h2>
<p>A habit is formed when the cue triggers the behaviour with little thought. You do not decide to brush your teeth; the moment after breakfast does it for you. That is why the study measured automaticity, not just whether people did the task.</p>
<p>It also means there is no finish line. A habit does not switch on at day 66. It gets gradually easier, and the effort you need to start goes down week by week.</p>

<h2>Why some habits take longer</h2>
<ul>
<li><strong>Complexity:</strong> more steps mean more chances to stall.</li>
<li><strong>Weak cues:</strong> "sometime in the evening" is harder to automate than "right after I close my laptop".</li>
<li><strong>Inconsistent context:</strong> doing it in a different place or time each day slows things down.</li>
<li><strong>Low reward:</strong> if nothing about the habit feels good soon, it is harder to keep repeating.</li>
</ul>

<h2>How to use this</h2>
<p><strong>Plan for two months, not three weeks.</strong> If you expect it to feel easy by day 21 and it does not, you might think you are failing. You are not; you are on schedule.</p>
<p><strong>Keep the context stable.</strong> Same cue, same place, same rough time.</p>
<p><strong>Make progress visible.</strong> Sixty-six days is a long time to keep going on faith. Seeing the days fill in, week by week and month by month, gives you something concrete to protect.</p>
<p><strong>Do not panic about one miss.</strong> The same study found that missing a single day did not materially change the outcome. Consistency over weeks matters more than perfection.</p>

<h2>The short version</h2>
<p>Expect a simple habit to take around two months to feel automatic, and a harder one to take longer. Make it small, give it a fixed cue, and watch the squares add up.</p>
""",
"sources": [
("Lally, P., van Jaarsveld, C. H. M., Potts, H. W. W., & Wardle, J. (2010). How are habits formed: Modelling habit formation in the real world. European Journal of Social Psychology, 40(6), 998–1009.", "https://doi.org/10.1002/ejsp.674"),
("Maltz, M. (1960). Psycho-Cybernetics. Prentice-Hall.", ""),
],
},
{
"slug": "what-happens-when-you-miss-a-day",
"no": 3, "cat": "Habit science", "color": "#FFCC00", "img": "miss-a-day",
"date": "2026-12-12",
"title": "What happens when you miss a day of a habit?",
"description": "Missing one day does not ruin a habit. Research shows a single miss has little effect; what matters is getting back the next day. Here is how to recover without starting over.",
"answer": "Very little. In a study of habit formation, missing a single day did not materially affect how automatic the habit became. The real risk is the story you tell yourself afterwards, so get back to it the next day and never miss twice.",
"body": """
<p>You were on a streak. Then a long day, a trip or a cold got in the way, and the box stayed empty. It feels like you have lost everything. You have not.</p>

<h2>What the research says</h2>
<p>In the University College London study that tracked how habits form in daily life, researchers looked at what happened when participants skipped a day. A single missed opportunity <strong>did not materially affect</strong> the habit formation process. Automaticity kept building once people returned to the behaviour.</p>
<p>In other words, the habit lives in the repeated link between a cue and an action. One gap does not erase dozens of repetitions.</p>

<h2>The real danger: the "what the hell" effect</h2>
<p>The damage from a miss usually comes after it. Psychologists describe a pattern sometimes called the <em>what-the-hell effect</em>: once a rule is broken, people treat the day, or the week, as already ruined and abandon the goal entirely. One missed workout becomes a missed month.</p>
<p>Streak counters can make this worse. If your only measure is "days in a row", a single miss drops the number to zero, and zero feels like starting over even though most of the progress is still there.</p>

<h2>Never miss twice</h2>
<p>The simplest recovery rule is: <strong>you can miss once, but never twice in a row</strong>. One miss is an accident. Two is the start of a new pattern. Make the day after a miss the most important day of the habit.</p>

<h2>How to get back on track</h2>
<ol>
<li><strong>Do the minimum version today.</strong> One page, one minute, one set. The goal is to reconnect the cue and the action, not to make up for yesterday.</li>
<li><strong>Do not double up.</strong> Trying to do two days' worth turns the comeback into a punishment and makes the next miss more likely.</li>
<li><strong>Look at the whole picture.</strong> A month view with 26 filled squares and 4 empty ones tells a truer story than a streak counter at zero.</li>
<li><strong>Find the cause, not the blame.</strong> Was the cue missing (travel, a schedule change)? Was the habit too big for that day? Adjust the plan, not your opinion of yourself.</li>
<li><strong>Plan for known disruptions.</strong> If you travel every month, decide in advance what the travel version of the habit is.</li>
</ol>

<h2>Why a grid beats a streak</h2>
<p>A streak counts only the current run. A grid shows every day you showed up. When you miss a day on a grid, you see one empty square among many full ones, which is exactly what it is: a small gap in a strong pattern.</p>
<p>That is why HabitBit shows your habits as monthly and yearly grids. The question it answers is not "did I break the chain?" but "how often do I actually show up?"</p>

<h2>The short version</h2>
<p>One missed day barely matters. The next day matters a lot. Do the smallest version of the habit, skip the guilt, and let the squares keep filling in.</p>
""",
"sources": [
("Lally, P., van Jaarsveld, C. H. M., Potts, H. W. W., & Wardle, J. (2010). How are habits formed: Modelling habit formation in the real world. European Journal of Social Psychology, 40(6), 998–1009.", "https://doi.org/10.1002/ejsp.674"),
("Polivy, J., & Herman, C. P. (1985). Dieting and binging: A causal analysis. American Psychologist, 40(2), 193–201.", "https://doi.org/10.1037/0003-066X.40.2.193"),
],
},
{
"slug": "why-visual-habit-trackers-work",
"no": 4, "cat": "Habit science", "color": "#A78BFA", "img": "visual-tracker",
"date": "2026-12-12",
"title": "Why visual habit trackers work better than checklists",
"description": "Seeing your progress changes your behaviour. Here is the research on progress monitoring, and why a grid of filled squares keeps you going longer than a to-do list.",
"answer": "Because recording progress where you can see it helps people reach goals. A large review of experiments found that monitoring progress improved goal attainment, especially when progress was physically recorded. A visual grid makes that record instant to read: you see patterns, not just today's checkbox.",
"body": """
<p>A to-do list resets every day. You tick the box, and tomorrow it is empty again. All the effort you put in yesterday disappears from view. A visual tracker does the opposite: every day you show up leaves a mark that stays.</p>

<h2>Monitoring progress works</h2>
<p>In 2016, a team of researchers combined the results of more than 100 experiments on goal progress monitoring. Their conclusion was clear: people who monitored their progress were more likely to reach their goals. The effect was stronger when progress was <strong>physically recorded</strong> or made visible, rather than only noted in someone's head.</p>
<p>Recording turns "I think I have been doing well" into evidence. Evidence is harder to argue with on a day you would rather skip.</p>

<h2>Why a grid in particular</h2>
<p><strong>You read it in a second.</strong> A month of squares is a picture. Dense colour means a strong month; gaps jump out immediately. There is nothing to add up.</p>
<p><strong>It shows patterns, not just days.</strong> Maybe Mondays are always full and Fridays are always empty. A grid shows that at a glance, and a pattern you can see is a pattern you can fix.</p>
<p><strong>It rewards you right away.</strong> Habits need a payoff, and the long-term ones (fitness, calm, knowledge) arrive slowly. Filling a square is a small, immediate reward that bridges the gap.</p>
<p><strong>It is forgiving.</strong> A single empty square among full ones looks like what it is: one off day. A streak counter at zero tells a much harsher and less accurate story.</p>
<p><strong>It builds identity.</strong> A year view full of colour is proof that you are someone who reads, trains or meditates. That self-image is one of the strongest drivers of keeping a habit.</p>

<h2>What makes a good visual tracker</h2>
<ul>
<li><strong>One tap to log.</strong> If tracking feels like work, you will stop tracking.</li>
<li><strong>Multiple zoom levels.</strong> Today for action, the week for rhythm, the month for patterns, the year for the big picture.</li>
<li><strong>Glanceable outside the app.</strong> Widgets on the Home Screen and Lock Screen keep the grid in view without opening anything.</li>
<li><strong>Colour per habit.</strong> So you can see each habit's story separately.</li>
<li><strong>Private by default.</strong> A record of your life should stay yours.</li>
</ul>

<h2>The paper version still works</h2>
<p>You do not need an app for this. A printed calendar on the fridge and a marker work, and many people started there. An app adds reminders, statistics and the year view, and it travels with you. Whichever you choose, the rule is the same: make every day you show up leave a visible mark.</p>

<h2>The short version</h2>
<p>Seeing progress helps you keep making it. A grid turns days into a picture you can read in a second, which is why each tap in HabitBit becomes a square, and the squares become a year.</p>
""",
"sources": [
("Harkin, B., et al. (2016). Does monitoring goal progress promote goal attainment? A meta-analysis of the experimental evidence. Psychological Bulletin, 142(2), 198–229.", "https://doi.org/10.1037/bul0000025"),
],
},
{
"slug": "habit-stacking",
"no": 5, "cat": "Guide", "color": "#2DD4BF", "img": "habit-stacking",
"date": "2026-12-12",
"title": "Habit stacking: how to build new habits on top of old ones",
"description": "Habit stacking links a new habit to one you already do every day. Here is how it works, why it works, and 12 ready-to-use stacks for mornings, work and evenings.",
"answer": "Habit stacking means doing a new habit right after an existing one, using the formula \"After I [current habit], I will [new habit].\" The old habit becomes the cue for the new one, which removes the need to remember or decide.",
"body": """
<p>The hardest part of a new habit is remembering to do it. Habit stacking solves that by borrowing a cue from something you already do every day.</p>

<h2>The formula</h2>
<p><strong>After I [current habit], I will [new habit].</strong></p>
<p>For example: <em>After I pour my morning coffee, I will write down one thing I am grateful for.</em> The coffee happens anyway. Now it carries the new habit with it.</p>
<p>The idea was popularised by James Clear in <em>Atomic Habits</em>, and it builds on BJ Fogg's work on "anchor moments" in <em>Tiny Habits</em>. Underneath both is a well-studied technique: implementation intentions, specific "when X, then Y" plans that a large review of 94 studies found make people noticeably more likely to follow through.</p>

<h2>Why it works</h2>
<ul>
<li><strong>The cue is already reliable.</strong> You never forget to brush your teeth, so a habit attached to it is hard to forget too.</li>
<li><strong>No decision is needed.</strong> You do not choose when to do the new habit each day; the anchor decides.</li>
<li><strong>The context stays the same.</strong> Same place, same time, same sequence, which is exactly what helps behaviours become automatic.</li>
</ul>

<h2>How to build a good stack</h2>
<ol>
<li><strong>List your anchors.</strong> Write down things you do every single day: wake up, make coffee, shower, commute, open your laptop, eat lunch, close your laptop, brush your teeth, get into bed.</li>
<li><strong>Match by place and time.</strong> Pick an anchor that happens where the new habit can happen. Stretching fits after getting out of bed, not after getting into the car.</li>
<li><strong>Be specific.</strong> "After breakfast" is vague. "After I put my plate in the dishwasher" is a precise moment.</li>
<li><strong>Keep the new habit tiny.</strong> The stack should take seconds to a few minutes at first.</li>
<li><strong>Add one at a time.</strong> Once a stack is automatic, you can chain another habit to the end of it.</li>
</ol>

<h2>12 stacks you can use today</h2>
<p><strong>Morning</strong></p>
<ul>
<li>After I turn off my alarm, I will drink a glass of water.</li>
<li>After I pour my coffee, I will read one page.</li>
<li>After I brush my teeth, I will do ten squats.</li>
<li>After I sit down for breakfast, I will write tomorrow's top task.</li>
</ul>
<p><strong>Work</strong></p>
<ul>
<li>After I open my laptop, I will start one 25-minute focus session before email.</li>
<li>After I finish a meeting, I will stand up and stretch for one minute.</li>
<li>After I eat lunch, I will take a ten-minute walk.</li>
<li>After I close my laptop, I will write down what I finished today.</li>
</ul>
<p><strong>Evening</strong></p>
<ul>
<li>After I start the dishwasher, I will tidy one surface.</li>
<li>After I put on pyjamas, I will put my phone on the charger outside the bedroom.</li>
<li>After I get into bed, I will read for five minutes.</li>
<li>After I turn off the light, I will take three slow breaths.</li>
</ul>

<h2>Track the stack</h2>
<p>Log the new habit right after you do it, so the anchor, the habit and the check-in become one short routine. With a grid, you will see within a couple of weeks whether the anchor you chose is reliable or whether it needs moving.</p>
""",
"sources": [
("Clear, J. (2018). Atomic Habits. Avery.", ""),
("Fogg, B. J. (2019). Tiny Habits: The Small Changes That Change Everything. Houghton Mifflin Harcourt.", ""),
("Gollwitzer, P. M., & Sheeran, P. (2006). Implementation intentions and goal achievement: A meta-analysis of effects and processes. Advances in Experimental Social Psychology, 38, 69–119.", "https://doi.org/10.1016/S0065-2601(06)38002-1"),
],
},
{
"slug": "pomodoro-technique-for-habits",
"no": 6, "cat": "Focus", "color": "#FFCC00", "img": "focus-sessions",
"date": "2026-12-12",
"title": "The Pomodoro technique: how to use focus sessions to build habits",
"description": "The Pomodoro technique splits work into 25-minute focus sessions with short breaks. Here is how it works, how to adapt it, and how to turn focus time into a daily habit.",
"answer": "The Pomodoro technique alternates 25 minutes of focused work with a 5-minute break, and after four rounds you take a longer break of 15 to 30 minutes. To make it a habit, schedule one session at the same time every day and log it as soon as the timer ends.",
"body": """
<p>Some habits are not a single action but a block of time: studying, writing, practising an instrument, deep work. For those, the hardest part is starting, and the second hardest is staying focused once you have. The Pomodoro technique helps with both.</p>

<h2>What it is</h2>
<p>The technique was created by Francesco Cirillo in the late 1980s, while he was a university student. He used a kitchen timer shaped like a tomato, <em>pomodoro</em> in Italian, which gave the method its name.</p>
<ol>
<li>Choose one task.</li>
<li>Set a timer for <strong>25 minutes</strong> and work only on that task.</li>
<li>When the timer rings, take a <strong>5-minute break</strong>.</li>
<li>After four sessions, take a longer break of <strong>15 to 30 minutes</strong>.</li>
</ol>

<h2>Why it helps</h2>
<ul>
<li><strong>Starting is easier.</strong> "Work on the thesis" is daunting. "Do 25 minutes" is not.</li>
<li><strong>The timer makes the commitment.</strong> Until it rings, there is only one job. Notifications and new ideas wait for the break.</li>
<li><strong>Breaks are built in.</strong> Short pauses help you keep going for longer without burning out.</li>
<li><strong>Effort becomes countable.</strong> "Four sessions today" is a clear, honest measure of work, regardless of how the output feels.</li>
</ul>

<h2>Turning focus into a daily habit</h2>
<p><strong>Make the session the habit.</strong> Instead of "write the book", the habit is "one focus session on the book". Done is done when the timer rings.</p>
<p><strong>Give it an anchor.</strong> <em>After I open my laptop, I will start one focus session before checking email.</em> Same time, same place, every day.</p>
<p><strong>Prepare the next session at the end of the current one.</strong> Write down the exact next step so tomorrow's session starts without thinking.</p>
<p><strong>Log it when the timer ends.</strong> A focus timer that marks the habit for you removes one more step. Over a month, you will see how many days you actually did deep work.</p>

<h2>Adjust the numbers to fit you</h2>
<p>Twenty-five minutes is a starting point, not a rule. If you struggle to start, try 10 or 15 minutes. If 25 minutes always cuts you off mid-flow, try 45 or 50 with a 10-minute break. Keep the structure (focus, break, repeat) and tune the lengths.</p>

<h2>Common mistakes</h2>
<ul>
<li><strong>Skipping breaks.</strong> It feels productive, but fatigue builds and the next sessions get worse.</li>
<li><strong>Multitasking inside a session.</strong> One session, one task.</li>
<li><strong>Treating interruptions as failure.</strong> If a session breaks, note it and start a new one. It is a tool, not a test.</li>
</ul>

<h2>The short version</h2>
<p>Pick one task, run a 25-minute timer, rest for five, and repeat. Do one session at the same time each day and log it. HabitBit has a built-in focus timer that does exactly this and fills in the habit's square when the session ends.</p>
""",
"sources": [
("Cirillo, F. (2018). The Pomodoro Technique: The Life-Changing Time-Management System. Virgin Books.", ""),
],
},
]
