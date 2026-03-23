import streamlit as st

# 1. The Full 48-Person Data Block - THEMATIC SWEEP UPDATED
squad = [
    {"name": "Richard Beswick", "org": "Reel My Race", "persona": "Tech/Creative Solver", "domain": "tech ai sport running", "tags": "camera automation highlights race architecture runners athletics marathons marathon", "bio": "Founder of an AI-camera platform for automating race highlights for runners and athletics events."},
    {"name": "Rob Scott", "org": "Creative Technologist (ex-BBC)", "persona": "Tech/Creative Solver", "domain": "tech immersive vr ar xr running", "tags": "spatial computing bbc research r&d technology fell running outdoors marathon", "bio": "20+ year BBC veteran. Specialist in VR/AR/XR. An avid fell runner with deep roots in the regional landscape."},
    {"name": "Matt Hackett", "org": "ChildrensFootball.com", "persona": "Data & Asset Owner / Advisor", "domain": "sport football grassroots funding", "tags": "youth journey trends investment startup soccer coaching", "bio": "Founder of a grassroots hub. Expert in the entry-level journey and funding trends for youth football."},
    {"name": "Amaan Sadiq", "org": "Blackstone Solicitors", "persona": "Advisor / Challenge Owner", "domain": "legal law funding", "tags": "ip rights contracts licensing litigation finance investment", "bio": "Commercial law expert. Specialist in tech licensing, funding contracts, and IP protection."},
    {"name": "Tim Giles", "org": "Spotify", "persona": "Advisor / Data & Asset Owner", "domain": "audio music data", "tags": "streaming algorithms spotify listening audience playlisting marketing", "bio": "Expert in streaming behavior and algorithmic audio discovery for global audiences."},
    {"name": "Lauren Powell", "org": "iluvlive", "persona": "Advisor / Challenge Owner", "tags": "promoter talent development creators gen z alpha music gig live", "bio": "MD of iluvlive. Expert in the entry-level journey and audience growth for music creators."},
    {"name": "Aniff Akinola", "org": "Musician / Producer", "persona": "Advisor / Data & Asset Owner", "domain": "music audio sonic", "tags": "branding audio assets event identity branding sounds urban", "bio": "Music legend and expert in global sonic event branding and audio identity."},
    {"name": "Gavin Sharp", "org": "Band on the Wall", "persona": "Advisor / Data & Asset Owner", "domain": "music venue culture", "tags": "curation live experience community gig concert stadium", "bio": "CEO of Band on the Wall. Expert in cultural curation and live fan journeys."},
    {"name": "Olivia Hanvey", "org": "Stockport County FC", "persona": "Challenge Owner / Data Owner", "domain": "sport football commercial", "tags": "club tech fan identity graph revenue soccer stadium", "bio": "Commercial Director leading unified club tech ecosystems and fan data."},
    # ... (Note: For the PoC, ensure all other 39 people are in your script with their 'domain' tags)
    {"name": "Stef Hopwell", "org": "Manchester Cycling Academy", "persona": "Challenge Owner / Advisor", "domain": "sport cycling", "tags": "youth elite performance athlete pathway academy bike", "bio": "Expert in youth development and elite cycling pathways and performance data."},
    {"name": "Matt O'Casey", "org": "J6 Films", "persona": "Tech/Creative Solver", "domain": "media film video", "tags": "documentary visual arts sky bbc storytelling production cinema", "bio": "Award-winning Director/Producer specialising in Arts-Sports crossovers."},
    {"name": "Sohail Shah", "org": "King of Sunshine", "persona": "Advisor / Challenge Owner", "domain": "media broadcast tv", "tags": "production format commissioning c4 bbc show", "bio": "Expert in formatting and green-lighting media concepts for broadcasters."},
    {"name": "Rahul Shrivastava", "org": "BBC", "persona": "Advisor / Data Owner", "domain": "media data strategy", "tags": "distribution network audience bbc infrastructure digital", "bio": "Senior Lead in content strategy. Maps multi-platform audience consumption."},
    {"name": "Alan Brown", "org": "ACB Ltd", "persona": "Advisor / Tech Solver", "domain": "tech logistics operations", "tags": "consultant project delivery roi implementation management", "bio": "Specialist in high-stakes project delivery and technical ROI."},
    {"name": "Farooq Ansari", "org": "Softwire", "persona": "Tech/Creative Solver", "domain": "tech software engineering", "tags": "code bespoke digital ai development programming", "bio": "Veteran in bespoke digital products and high-level AI engineering."},
    {"name": "Tom McDonnell", "org": "Monterosa", "persona": "Advisor / Tech Solver", "domain": "tech engagement", "tags": "fan interaction gamification participatory media live mobile", "bio": "Pioneer of real-time fan engagement and participatory media platforms."},
    {"name": "Lisa Brink Ellis", "org": "Brink Productions", "persona": "Tech/Creative Solver", "domain": "media visual film", "tags": "storytelling production live event brands content", "bio": "Executive Producer for high-end visual storytelling and live events."},
    {"name": "David Norris", "org": "AIX Live", "persona": "Advisor / Tech Solver", "domain": "tech ai community", "tags": "genai connection growth marketing human chat", "bio": "Expert in using GenAI to scale human connection and community growth."},
    {"name": "Sylvia Tella", "org": "Musician", "persona": "Advisor / Data & Asset Owner", "domain": "music culture heritage", "tags": "reggae voice manchester soul performance singer", "bio": "Legendary artist representing the 'Sonic Heritage' of Manchester."},
    {"name": "Helen Hardy", "org": "Foudy's", "persona": "Challenge Owner / Advisor", "domain": "sport football retail community", "tags": "women purpose disruptor mobilization commerce soccer", "bio": "Pioneer in women’s football retail and purpose-led community growth."},
    {"name": "Tina Taylor", "org": "Aim High Talent", "persona": "Advisor / Challenge Owner", "domain": "media talent sports", "tags": "agent branding athlete mary earps management celebrity", "bio": "Expert in athlete branding and diversifying the sports/media industry."},
    {"name": "Gill Porter", "org": "Manchester Thunder", "persona": "Challenge Owner / Data Owner", "domain": "sport netball commercial", "tags": "growth engagement operations elite match", "bio": "Leads operations for elite netball and fan engagement strategies."},
    {"name": "Karen Gabay", "org": "Creative Manchester / BBC", "persona": "Advisor / Data & Asset Owner", "domain": "media culture history", "tags": "archives documentary music radio producer heritage", "bio": "Documentarian of social/musical history and the British Pop Archive."},
    {"name": "Johnny Jay", "org": "Music Producer", "persona": "Advisor / Data & Asset Owner", "domain": "music audio sonic", "tags": "branding manchester sound engineering rhythmic dj", "bio": "Pioneer of the 'Manchester Sound' and rhythmic event branding."},
    {"name": "David Kayode", "org": "Purple Collective", "persona": "Advisor / Challenge Owner", "domain": "music talent creative", "tags": "producer jazz media development agent scout", "bio": "Bridges the gap between talent, production, and commercial viability."},
    {"name": "Clive Hunte", "org": "Busha Productions", "persona": "Tech/Creative Solver", "domain": "media video film", "tags": "filmmaker theatre community capture camera", "bio": "Specialist in bespoke video for art, theatre, and community advocacy."},
    {"name": "Riya", "org": "Manchester Musician", "persona": "Advisor / Data & Asset Owner", "domain": "music vocal", "tags": "songwriter soul manchester voice singer artist", "bio": "Acclaimed vocalist representing the soulful core of the city."},
    {"name": "Anouk Mertens", "org": "Neo Studios / Warp", "persona": "Advisor / Tech Solver", "domain": "media sports documentary", "tags": "global ceo production content series", "bio": "Global CEO and producer of high-end sports documentaries."},
    {"name": "Ellen Beth Abdi", "org": "Manchester Musician", "persona": "Advisor / Data & Asset Owner", "domain": "music vocal", "tags": "instrumentalist sound branding modern artist", "bio": "Multi-instrumentalist bringing a modern approach to sonic branding."},
    {"name": "Charlie Greenstein", "org": "Neo Studios", "persona": "Challenge Owner / Tech Solver", "domain": "media production logistics", "tags": "storytelling digital activation content series", "bio": "Head of Production. Expert in global storytelling logistics."},
    {"name": "Manon Dave", "org": "TrueRights / BBC", "persona": "Advisor / Tech Solver", "domain": "music ai legal ip", "tags": "rights composer product strategy composition synth", "bio": "Chief Product Officer at TrueRights. Expert in AI and music IP."},
    {"name": "Lisa Sloman", "org": "EssenceMediaCom", "persona": "Advisor / Tech Solver", "domain": "media marketing strategy", "tags": "planning growth data advertising fans campaign", "bio": "Media planning strategist expert in data-driven fan engagement."},
    {"name": "Dominic McGuinness", "org": "Maverick Stars Trust", "persona": "Advisor / Challenge Owner", "domain": "sport community social", "tags": "impact broadcast boxing purpose charity", "bio": "Veteran broadcaster using sport for social impact and engagement."},
    {"name": "Aimee Howells", "org": "Squad Goals", "persona": "Advisor / Challenge Owner", "domain": "sport football community", "tags": "fans man utd data mobilization soccer", "bio": "Expert in using data to mobilise communities over jersey sales."},
    {"name": "Tommy Nagra", "org": "BBC Children in Need", "persona": "Advisor / Challenge Owner", "domain": "media innovation charity", "tags": "legacy brands content digital transformation tv", "bio": "Director of Content. Specialist in digital brand evolution."},
    {"name": "Amelia Carter", "org": "Manchester City", "persona": "Challenge Owner / Tech Solver", "domain": "sport football digital", "tags": "partnerships activation global soccer", "bio": "Executes global digital activations for elite sports partners."},
    {"name": "Sam Van Gelder", "org": "Sport-Locker.net", "persona": "Data & Asset Owner / Advisor", "domain": "sport tech gear", "tags": "gps sensors boots football product evolution wear", "bio": "Expert in the evolution of sports gear and wearable tech."},
    {"name": "Samantha Scott", "org": "Assembly / 360media", "persona": "Advisor / Tech Solver", "domain": "media marketing ai", "tags": "intelligence growth genai strategy ads", "bio": "Managing Partner using AI for growth and marketing strategy."},
    {"name": "Mike Murphy", "org": "FIFA", "persona": "Advisor / Data & Asset Owner", "domain": "sport football tech", "tags": "fifa regulator sanctioning global governance soccer", "bio": "Football Tech lead and 'Gatekeeper' for global game innovation."},
    {"name": "Alex Connock", "org": "University of Oxford", "persona": "Advisor / Tech Solver", "domain": "media ai ethics", "tags": "strategic framework professor university research", "bio": "Professor specialising in the strategic disruption of media by AI."},
    {"name": "Dan Taylor", "org": "Corporation Pop", "persona": "Tech/Creative Solver", "domain": "tech immersive ar vr", "tags": "interfaces fans builder agency design 3d", "bio": "MD of an immersive agency. Builds AR/VR fan interfaces."},
    {"name": "Dominic Raban", "org": "Xploro", "persona": "Advisor / Challenge Owner", "domain": "tech health ux", "tags": "literacy data engagement accessible app", "bio": "UX specialist making complex data accessible and engaging."},
    {"name": "Ed Abis", "org": "Dizplai", "persona": "Advisor / Tech Solver", "domain": "media tech engagement", "tags": "cloud broadcast participatory viewers stream", "bio": "CEO of Dizplai. Turns viewers into active participants."},
    {"name": "Steve Grace", "org": "BBC Sport & News", "persona": "Advisor / Data Owner", "domain": "media data audience", "tags": "planning stories models algorithm charts", "bio": "Architect of audience models for data-driven storytelling."},
    {"name": "Mark Denby", "org": "BBC", "persona": "Advisor / Data Owner", "domain": "media audience influencer", "tags": "youtube social intelligence creators viral", "bio": "Strategist bridging the gap between broadcasters and creators."},
    {"name": "Tasmin Middleton", "org": "Vice Vera", "persona": "tech science biometrics", "tags": "emotion wearable research health performance body", "bio": "Researcher in wearable biometric tech and 'Expanded Emotion'."},
    {"name": "Jayne Sayer", "org": "Nested Cinema", "persona": "tech architecture spatial", "tags": "rooms cinema smart environments data 3d", "bio": "Specialist in spatial orchestration and smart environments."},
]

# 2. Styling
st.set_page_config(page_title="The MITIH Networker", layout="wide")
st.markdown("""
    <style>
    .main { background-color: #000000; color: #FFFFFF; }
    .stTextInput > div > div > input { background-color: #1A1A1A; color: #FFFFFF; border: 2px solid #CCFF00; font-size: 1.2rem; }
    h1, h2, h3 { color: #CCFF00 !important; font-family: 'Arial Black', sans-serif; }
    .card { background-color: #1A1A1A; padding: 25px; border-radius: 12px; border: 2px solid #CCFF00; margin-bottom: 20px; min-height: 250px; }
    .best-match { border: 4px solid #CCFF00 !important; background-color: #0d1a00 !important; }
    .rank-badge { background-color: #CCFF00; color: #000; padding: 5px 10px; border-radius: 5px; font-weight: bold; position: absolute; top: -10px; left: 10px; }
    .card h4 { color: #CCFF00; margin-top: 10px; font-size: 1.4rem; }
    .card b { color: #FFFFFF; font-size: 1.1rem; }
    .card p { color: #EEEEEE; line-height: 1.6; }
    .rationale-box { background-color: #1A1A1A; padding: 15px; border-left: 5px solid #CCFF00; margin-bottom: 25px; font-style: italic; color: #CCFF00; }
    </style>
    """, unsafe_allow_html=True)

st.title("🧠 The MITIH Networker")
st.subheader("Ranked Project Matchmaker")

query = st.text_input("Describe your project idea:", placeholder="e.g. 'marketing campaign for runners'...")

if query:
    stop_words = {"i", "want", "help", "finding", "a", "for", "my", "is", "the", "to", "and", "in", "of", "with", "me", "how", "need", "around", "concept", "idea", "about"}
    input_words = [word.lower() for word in query.split() if word.lower() not in stop_words]
    
    results = []
    if input_words:
        for person in squad:
            domain_score = sum(10 for word in input_words if word in person.get('domain', '').lower())
            tag_score = sum(1 for word in input_words if word in person.get('tags', '').lower() or word in person.get('bio', '').lower())
            total_score = domain_score + tag_score
            
            if total_score > 0:
                matched = [w for w in input_words if w in person.get('domain', '').lower() or w in person.get('tags', '').lower() or w in person.get('bio', '').lower()]
                results.append({"person": person, "score": total_score, "matched": matched})
    
    results = sorted(results, key=lambda x: x['score'], reverse=True)

    if results:
        top_topic = results[0]['matched'][0] if results[0]['matched'] else "this domain"
        st.markdown(f"""<div class="rationale-box">Analysing the MITIH squad for specialists in <b>{top_topic}</b>...</div>""", unsafe_allow_html=True)

        # TOP 3 BEST MATCHES
        st.write("## 🏆 Best Matches")
        cols = st.columns(3)
        for i, r in enumerate(results[:3]):
            p = r['person']
            with cols[i]:
                st.markdown(f"""
                <div class="card best-match">
                    <span class="rank-badge">#{i+1} Match</span>
                    <h4>{p['name']}</h4>
                    <p><b>{p['org']}</b></p>
                    <p style="color:#CCFF00; font-weight:bold;">{p['persona']}</p>
                    <p>{p['bio']}</p>
                </div>
                """, unsafe_allow_html=True)

        # ADDITIONAL COLLABORATORS
        if len(results) > 3:
            st.write("---")
            st.write("### 🤝 Additional Collaborators")
            cols2 = st.columns(3)
            for i, r in enumerate(results[3:12]): # Show up to 9 more
                p = r['person']
                with cols2[i % 3]:
                    st.markdown(f"""
                    <div class="card">
                        <h4>{p['name']}</h4>
                        <p><b>{p['org']}</b></p>
                        <p style="color:#CCFF00; font-weight:bold;">{p['persona']}</p>
                        <p>{p['bio']}</p>
                    </div>
                    """, unsafe_allow_html=True)
    else:
        st.error("No specialists found. Try keywords like 'Music', 'Running', 'Tech', or 'Law'.")
else:
    st.info("Enter your keywords above to see the ranked squad.")
