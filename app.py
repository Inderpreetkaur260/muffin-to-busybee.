import streamlit as st
from pathlib import Path
from email.message import EmailMessage
import smtplib

st.set_page_config(page_title="For My Busy Bee 🐝", page_icon="💌", layout="centered")
HIS, YOUR = "Busy Bee", "Muffin"

NOTES = [
("I still choose your personality", "When I first liked you back in school, it was your personality that drew me in. And even after all this time, it's still so many little things about who you are that make me smile."),
("Your particular talent", "You tease me until I pretend to be annoyed, and then say something romantic that makes me smile anyway."),
("Distance doesn't erase us", "Being in a long-distance relationship isn't always easy. I miss the ordinary things: being around you, sharing little moments and not having to count the days until we meet."),
("Our kind of dramatic", "We both know we're dramatic. We both get jealous. We have our moods and silly moments. But there's so much affection tucked into all those little things."),
("Almost five years", "I may not be able to pick just one favourite moment. I cherish the moments we've had together, even the small ones that might look ordinary to everyone else.")
]
QUESTIONS = [
("Who is more dramatic?", ["🐝", "🧁" ]),
("Who gets jealous first?", ["🐝", "🧁"]),
("What's one memory of us you would happily relive?", None),
("What is one thing I do that makes you smile?", None),
("What can I do to make you consider me again?", None),
("Who usually says sorry first?", ["🐝", "🧁"]),
("Can you reconsider your decision.", None)
]
LETTER = """Busy Bee,

I know you're angry and disappointed, and I am genuinely sorry that what happened made you feel like I wasn't on your side. I never wanted you to feel in that way.

I want you to know that you can trust me. Even when we see a situation differently, even when we disagree, that doesn't mean I stop caring about you or stop standing beside you. I want to understand how you felt, and I want you to understand what was going on in my heart too. Both of our feelings matter.

I am not asking you to forget how you felt or to get over it immediately. I just hope you know that I cherish what we have, and I never take these almost five years of us for granted.

I miss our teasing, your random romantic talks, our silly drama, and all the little things that make us us. Distance is already hard enough; I don't want a misunderstanding to make us feel further apart. 

Can you forgive me for not being more understanding? But can you please not say that you don't trust me? I want to be the person you can trust, and I want to be the person who makes you feel safe and loved. I want to be the person who makes you feel like you can always come to me with your feelings. Can you not say that let's see that in future.

I need you with me. I know that i'm not the way you want me to be. I'm not perfect but i'm trying. I'm genuinely sorry for the hurt I caused you.

Thank you for being my Busy Bee. I am still your Muffin, and I still want to make more memories with you — the ordinary, silly, beautiful kind.

 I love you. ❤️"""

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Mono:wght@400;500&family=Playfair+Display:ital,wght@0,400;0,500;1,400;1,500&family=Caveat:wght@400;500;600&display=swap');
.stApp{background:linear-gradient(180deg,#f4eee3,#eee3d4);color:#514239}
.block-container{max-width:780px;padding-top:2rem;padding-bottom:4rem}
h1,h2,h3{font-family:'Playfair Display',serif!important;color:#704b3e!important}
.hero{background:#e8dac8;border:1px solid #cdb69e;padding:26px 18px;border-radius:5px;text-align:center;box-shadow:0 8px 22px #6b4c3518}
.hero-title{font-family:'Playfair Display',serif;font-size:40px;color:#754b40;font-style:italic}
.stamp{font-family:'DM Mono',monospace;color:#9a6e5b;font-size:11px;letter-spacing:1px}
.paper{background:#fbf7ef;border:1px solid #e0d2c0;border-radius:4px;padding:20px 22px;box-shadow:3px 5px 0 #74523c14}
.hand{font-family:'Caveat',cursive;font-size:25px;color:#8a5b50}
.film{background:#332d29;color:#f6ebd9;padding:9px;text-align:center;font-family:'DM Mono',monospace;font-size:10px;letter-spacing:2px}
div[data-testid="stImage"] img{border:7px solid #fffaf2;box-shadow:0 3px 12px #4b34251c}
.stButton>button{border-radius:3px;border:1px solid #a77a65;background:#805b4c;color:#fff8ed}
hr{border-color:#d8c8b6}
</style>""", unsafe_allow_html=True)

st.markdown(f"""<div class="hero"><div class="stamp">A LITTLE MEMORY </div>
<div class="hero-title">For my {HIS} 🐝</div><div class="hand">from your {YOUR} 🧁</div>
<p>Almost five years of little moments, big feelings, and us.</p></div>""", unsafe_allow_html=True)
st.write("")
st.markdown("### Dear Busy Bee,")
st.markdown('<div class="paper">I made this little memory for you. There is no perfect way to put five years into this, but I wanted to gather a few feelings, memories and words in one place that belongs to us.</div>', unsafe_allow_html=True)

st.markdown("---")
st.markdown("## 01 · The first frame")
st.markdown('<span class="stamp">WHERE IT ALL BEGAN · SCHOOL DAYS</span>', unsafe_allow_html=True)
st.markdown('<div class="paper"><div class="hand">Somewhere between school days and growing up...</div>I started liking you for your personality. I didn’t know then how many memories we’d make, how much teasing I’d have to put up with, or how important you’d become to me. I just know that I’m glad our paths crossed. And I just know that I LOVE YOU for who and how you are.</div>', unsafe_allow_html=True)

st.markdown("---")
st.markdown("## 02 · Frames of us")
st.markdown('<span class="stamp">LITTLE MOMENTS · BIG MEMORIES</span>', unsafe_allow_html=True)
folder = Path(__file__).parent / "photos"
pics = sorted(p for p in folder.iterdir() if p.suffix.lower() in {".jpg",".jpeg",".png",".webp"}) if folder.exists() else []
captions = ["A moment I wish I could keep forever.", "One of my favourite versions of us.", "Proof that my favourite memories have you in them.", "You're my safe place in a chaotic world.", "I love how we can be silly together.", "A moment that makes me smile every time I think of it.", "One of my favourite little memories with you.", "I love how we can be ourselves around each other.", "A moment that reminds me why I love you.", "One of my favourite little adventures with you."]
if pics:
    for i in range(0,len(pics),2):
        cols=st.columns(2)
        for j,col in enumerate(cols):
            if i+j<len(pics):
                with col:
                    st.image(str(pics[i+j]),use_container_width=True)
                    st.markdown(f'<div class="hand" style="text-align:center">{captions[(i+j)%len(captions)]}</div>',unsafe_allow_html=True)
else:
    st.info("Your film roll is waiting. Add your favourite JPG, PNG or WEBP pictures to the photos folder, then redeploy.")
    st.markdown('<div class="paper"><div class="hand">Reserved for our favourite memories ♡</div>01 — a favourite day<br>02 — a silly moment<br>03 — a picture that makes you smile<br>04 — just us</div>',unsafe_allow_html=True)

st.markdown("---")
st.markdown("## 03 · Things I adore about you")
st.markdown('<span class="stamp">NOT A COMPLETE LIST · JUST A FEW PAGES</span>',unsafe_allow_html=True)
for heading,body in NOTES:
    with st.container(border=True):
        st.markdown(f"### {heading}")
        st.write(body)

st.markdown("---")
st.markdown("## 04 · The Busy Bee & Muffin quiz")
st.markdown('<span class="stamp">NO MARKS · NO WRONG ANSWERS · MAYBE A LITTLE DRAMA</span>',unsafe_allow_html=True)
st.write("Answer whichever ones you want. Some are just me being nosy.")
for i,(q,opts) in enumerate(QUESTIONS):
    with st.container(border=True):
        st.markdown(f"**{i+1:02d}. {q}**")
        if opts: st.radio("Choose your answer",opts,key=f"q{i}",label_visibility="visible")
        else: st.text_input("Your answer",key=f"q{i}",placeholder="Tell me what you think...")

if st.button("Send Answers 💌"):

    responses = []

    for i, (q, opts) in enumerate(QUESTIONS):
        ans = st.session_state.get(f"q{i}", "No answer")
        responses.append(
            f"Q{i+1}: {q}\nAnswer: {ans}\n"
        )

    email_body = "\n".join(responses)

    msg = EmailMessage()
    msg.set_content(email_body)
    msg["Subject"] = "New Quiz Answers! 💗"
    msg["From"] = st.secrets["gmail"]["email"]
    msg["To"] = st.secrets["gmail"]["email"]

    try:
        with smtplib.SMTP_SSL(
            "smtp.gmail.com", 465
        ) as smtp:

            smtp.login(
                st.secrets["gmail"]["email"],
                st.secrets["gmail"]["app_password"]
            )

            smtp.send_message(msg)

        st.success("Your answers have been sent! ❤️")

    except Exception as e:
        st.error(f"Email error: {e}")


st.markdown("---")
st.markdown("## 05 · A letter I mean with all my heart")
st.markdown('<span class="stamp">OPEN WHEN YOU’RE READY</span>',unsafe_allow_html=True)
if "open" not in st.session_state: st.session_state.open=False
if st.button("Open your letter ✉️",use_container_width=True): st.session_state.open=not st.session_state.open
if st.session_state.open:
    st.markdown('<div class="paper">',unsafe_allow_html=True)
    st.markdown(LETTER)
    st.markdown('</div>',unsafe_allow_html=True)

st.markdown("---")
st.markdown(f"""<div class="hero"><div class="stamp">THE LAST FRAME · NOT THE LAST MEMORY</div>
<div class="hero-title" style="font-size:32px">Can you forgive me?</div>
<div class="hero-title" style="font-size:30px">Can we keep choosing us?</div>
<div class="hand">Not perfectly. Just honestly, kindly, and together. ♡</div>
<div class="stamp">LOVE, YOUR MUFFIN 🧁</div></div>""",unsafe_allow_html=True)

