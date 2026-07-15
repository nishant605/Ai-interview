import streamlit as st
import requests

BASE_URL = "http://localhost:8000"

st.set_page_config(page_title="AI Interview App", layout="wide")

if "session_id" not in st.session_state:
    st.session_state.session_id = None

if "questions" not in st.session_state:
    st.session_state.questions = []

def get_session_id():
    if st.session_state.session_id is None:
        try:
            r = requests.get(f"{BASE_URL}/session-id") 
            r.raise_for_status()
            st.session_state.session_id = r.json()['session_id']
        except Exception as e:
            st.error(f"Error fetching session ID: {e}") 
    return st.session_state.session_id

st.sidebar.title("AI Interview App")
sid = get_session_id()
st.sidebar.write(f"Session ID: {sid}")
st.sidebar.code(sid or "No session ID available")

page = st.sidebar.radio("Navigation",["1. Upload Resume & Interview",
        "2. Skill Gap Analyzer",
        "3. Resume Optimizer",
        "4. Question Generator",
        "5. Answer Evaluator",],)

if page.startswith("1."):
    st.header("Upload Resume & Interview")

    st.subheader("Upload your resume (PDF)")
    uploaded_file = st.file_uploader("Choose a file", type=["pdf"])
    if uploaded_file is not None and st.button("Upload Resume"):
        files = {"file": (uploaded_file.name, uploaded_file.getvalue(), "application/pdf")}
        params = {"session_id": sid}
        resp = requests.post(f"{BASE_URL}/chatbot/upload", params=params, files=files)
        if resp.ok:
            st.success(resp.json().get("message", "Uploaded"))
        else:
            st.error(resp.text)

    st.divider()
    st.subheader("Start Interview")

    if "history" not in st.session_state:
        st.session_state.history = []
    
    if st.button("Start Interview"):
        resp = requests.post(f"{BASE_URL}/chatbot/start", params={"session_id": sid})
        if resp.ok:
            question = resp.json().get("question", resp.json().get("error"))
            st.session_state.history.append(("AI", question))
        else:
            st.error(resp.text)

    for speaker,msg in st.session_state.history:
        st.chat_message("assistant" if speaker=="AI" else "user").write(msg)
    
    user_answer = st.chat_input("Your answer:")
    if user_answer:
        st.session_state.history.append(("You", user_answer))
        resp = requests.post(
            f"{BASE_URL}/chatbot/answer",
            params={"session_id": sid, "user_input": user_answer},)
        if resp.ok:
            question = resp.json().get("question", resp.json().get("error"))
            st.session_state.history.append(("AI", question))
        else:
            st.error(resp.text)
        st.rerun()

elif page.startswith("2."):
    st.header("Skill Gap Analyzer")
    role = st.text_input("Enter the role you are interested in:")

    if st.button("Analyze") and role:
        payload = {"session_id": sid, "role": role}
        resp = requests.post(f"{BASE_URL}/analyzer/analyze", json=payload)
        if resp.ok:
            data = resp.json()
            if "error" in data:
                st.warning(data["error"])
            else:
                st.metric("Match Score", f"{data['score']}%")
                col1, col2 = st.columns(2)
                col1.write("**Common Skills**")
                col1.write(data["common_skills"])
                col2.write("**Missing Skills**")
                col2.write(data["missing_skills"])
                st.subheader("Recommendations")
                st.write(data["recommendations"])
        else:
            st.error(resp.text)

elif page.startswith("3."):
    st.header("Resume Optimizer")
    job_description = st.text_area("Paste the job description here:")

    if st.button("Optimize Resume") and job_description:
        payload = {"session_id": sid, "job_description": job_description}
        resp = requests.post(f"{BASE_URL}/optimizer/optimize", json=payload)
        if resp.ok:
            data = resp.json()
            if "error" in data:
                st.warning(data["error"])
            else:
                st.metric("Score", f"{data['score']}%")
                st.write("**Missing Skills:**", data["missing_skills"])
                st.subheader("Recommendations")
                st.write(data["recommendations"])
                st.subheader("Optimized Resume")
                st.write(data["optimized_resume"])
        else:
            st.error(resp.text)

elif page.startswith("4."):
    st.header("Question Generator")

    col1, col2 = st.columns(2)
    role = col1.text_input("Role", value="Data Scientist")
    topic = col2.text_input("Topic", value="Python")
 
    col3, col4, col5 = st.columns(3)
    n = col3.number_input("Number of questions", min_value=1, max_value=20, value=5)
    difficulty = col4.selectbox("Difficulty", ["easy", "medium", "hard"], index=1)
    question_type = col5.selectbox("Type", ["mcq", "text"])

    if st.button("Generate Questions"):
        params = {
            "role": role,
            "topic": topic,
            "n": n,
            "difficulty": difficulty,
            "question_type": question_type
        }
        resp = requests.post(f"{BASE_URL}/generation/generate_question", params=params)
        if resp.ok:
            st.session_state.questions = resp.json()
            st.session_state.question_type = question_type
            st.session_state.eval_results = {}
            st.success(f"Generated {len(st.session_state.questions)} questions.")
        else:
            st.error(resp.text)
    for i,q in enumerate(st.session_state.questions,1):
            title = f"Q{i}: {q.get('question', '')}"
            if q.get("id") is None:
                title += "  ⚠️ not saved to DB — can't be evaluated"
            with st.expander(title):
                st.json(q)
    if st.session_state.questions:
        st.info("Go to **5. Answer Evaluator** to answer these questions.")

elif page.startswith("5."):
    st.header("Answer Evaluator")
 
    if "eval_results" not in st.session_state:
        st.session_state.eval_results = {}  # question_id -> {"score":..,"verdict":..,"explanation":..}
 
    if not st.session_state.questions:
        st.info("No questions yet. Go to **4. Question Generator** first.")
    else:
        user_id = st.number_input("User ID", min_value=1, step=1, value=1)
        q_type = st.session_state.get("question_type", "mcq")
 
        for i, q in enumerate(st.session_state.questions, 1):
            q_id = q.get("id")
            with st.container(border=True):
                st.markdown(f"**Q{i}: {q.get('question', '')}**")
 
                if q_id is None:
                    st.warning("This question wasn't saved to the database, so it can't be evaluated.")
                    continue
 
                already_done = q_id in st.session_state.eval_results
 
                if q_type == "mcq":
                    options = q.get("options", {})
                    labels = [f"{k}: {v}" for k, v in options.items()]
                    choice = st.radio(
                        "Choose an answer",
                        list(options.keys()),
                        format_func=lambda k: f"{k}: {options[k]}",
                        key=f"choice_{q_id}",
                        disabled=already_done,
                    )
                    answer_value = choice
                else:
                    answer_value = st.text_area(
                        "Your answer", key=f"answer_{q_id}", disabled=already_done
                    )
 
                if not already_done and st.button("Submit Answer", key=f"submit_{q_id}"):
                    params = {
                        "question_id": int(q_id),
                        "q_type": q_type,
                        "user_id": int(user_id),
                        "answer": answer_value,
                    }
                    resp = requests.post(f"{BASE_URL}/evaluation/evaluate", params=params)
                    if resp.ok:
                        data = resp.json()
                        if "error" in data:
                            st.warning(data["error"])
                        else:
                            st.session_state.eval_results[q_id] = data
                            st.rerun()
                    else:
                        st.error(resp.text)
 
                if already_done:
                    result = st.session_state.eval_results[q_id]
                    verdict = result.get("verdict")
                    icon = {"correct": "✅", "partial": "🟡", "wrong": "❌"}.get(verdict, "")
                    st.write(f"**Verdict:** {icon} {verdict}  |  **Score:** {result.get('score')}")
                    explanation = result.get("explanation") or q.get("explanation")
                    if explanation:
                        st.caption(f"Explanation: {explanation}")
 
        # -----------------------------------------------------------
        # Final evaluation summary once every answerable question is done
        # -----------------------------------------------------------
        answerable = [q for q in st.session_state.questions if q.get("id") is not None]
        answered = [q for q in answerable if q["id"] in st.session_state.eval_results]
 
        if answerable and len(answered) == len(answerable):
            st.divider()
            st.subheader("📊 Final Evaluation")
 
            scores = [st.session_state.eval_results[q["id"]]["score"] for q in answerable]
            verdicts = [st.session_state.eval_results[q["id"]]["verdict"] for q in answerable]
 
            correct_count = verdicts.count("correct")
            total = len(answerable)
            avg_score = sum(scores) / total if total else 0
 
            col1, col2, col3 = st.columns(3)
            col1.metric("Questions Answered", total)
            col2.metric("Correct", correct_count)
            col3.metric("Average Score", f"{avg_score:.2f}")
 
            with st.expander("See full breakdown"):
                for i, q in enumerate(answerable, 1):
                    r = st.session_state.eval_results[q["id"]]
                    st.write(f"Q{i}: **{r['verdict']}** (score {r['score']}) — {q.get('question', '')}")
 
            if st.button("Reset Evaluation"):
                st.session_state.eval_results = {}
                st.rerun()