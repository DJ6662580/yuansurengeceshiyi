import streamlit as st
from elements import ELEMENTS, QUESTIONS, calculate_result

st.set_page_config(
    page_title="元素人格测试仪",
    page_icon="✨",
    layout="centered",
    initial_sidebar_state="collapsed"
)

if "page" not in st.session_state:
    st.session_state.page = "welcome"
if "answers" not in st.session_state:
    st.session_state.answers = {}
if "scores" not in st.session_state:
    st.session_state.scores = {"fire": 0, "water": 0, "wind": 0, "earth": 0}
if "current_q" not in st.session_state:
    st.session_state.current_q = 0
if "result" not in st.session_state:
    st.session_state.result = None


def go_to_question(q_index):
    st.session_state.current_q = q_index
    st.session_state.page = "question"


def answer_question(q_index, option_index, scores):
    for element, score in scores.items():
        st.session_state.scores[element] += score
    st.session_state.answers[q_index] = option_index

    if q_index + 1 < len(QUESTIONS):
        st.session_state.current_q = q_index + 1
    else:
        max_element, sorted_elements = calculate_result(st.session_state.scores)
        st.session_state.result = {
            "primary": max_element,
            "ranking": sorted_elements,
            "scores": dict(st.session_state.scores)
        }
        st.session_state.page = "result"


def restart_test():
    st.session_state.page = "welcome"
    st.session_state.answers = {}
    st.session_state.scores = {"fire": 0, "water": 0, "wind": 0, "earth": 0}
    st.session_state.current_q = 0
    st.session_state.result = None


def render_progress_bar():
    total = len(QUESTIONS)
    answered = len(st.session_state.answers)
    progress = answered / total
    st.progress(progress)
    st.caption(f"进度：{answered} / {total}")


def render_welcome():
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        st.markdown(
            """
            <div style='text-align: center; padding: 2rem 0;'>
                <h1 style='font-size: 3.5rem; margin-bottom: 0.5rem;'>✨ 元素人格测试仪 ✨</h1>
                <p style='font-size: 1.2rem; color: #666;'>发现你内在的元素力量</p>
            </div>
            """,
            unsafe_allow_html=True
        )

    st.markdown("---")

    cols = st.columns(4)
    elements_preview = [
        ("🔥", "火", "热情 · 勇气 · 领导力", "#FF4500"),
        ("💧", "水", "温柔 · 包容 · 直觉", "#1E90FF"),
        ("🌪️", "风", "自由 · 创造 · 智慧", "#32CD32"),
        ("🌍", "土", "稳重 · 可靠 · 耐心", "#8B4513"),
    ]
    for i, (emoji, name, traits, color) in enumerate(elements_preview):
        with cols[i]:
            st.markdown(
                f"""
                <div style='text-align: center; padding: 1rem; 
                            border-radius: 10px; background-color: {color}15;
                            border: 1px solid {color}30;'>
                    <div style='font-size: 2.5rem;'>{emoji}</div>
                    <h3 style='color: {color}; margin: 0.3rem 0;'>{name}</h3>
                    <p style='font-size: 0.8rem; color: #666;'>{traits}</p>
                </div>
                """,
                unsafe_allow_html=True
            )

    st.markdown("<br>", unsafe_allow_html=True)
    st.markdown(
        """
        <div style='text-align: center; padding: 1rem; 
                    background-color: #f0f2f6; border-radius: 10px;'>
            <p style='font-size: 1.1rem;'>
                通过 <strong>8 道精心设计的问题</strong>，探索你内心深处的元素属性！
            </p>
            <p style='font-size: 0.9rem; color: #666;'>
                每种元素代表着不同的性格特质 —— 快来发现属于你的元素吧！
            </p>
        </div>
        """,
        unsafe_allow_html=True
    )

    st.markdown("<br>", unsafe_allow_html=True)
    if st.button("🧪 开始测试", use_container_width=True, type="primary"):
        go_to_question(0)


def render_question():
    q_index = st.session_state.current_q
    question_data = QUESTIONS[q_index]

    render_progress_bar()

    st.markdown(f"### 第 {q_index + 1} 题")
    st.markdown(f"<p style='font-size: 1.3rem; font-weight: 500;'>{question_data['question']}</p>",
                unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    for i, option in enumerate(question_data["options"]):
        if st.button(
            option["text"],
            key=f"q{q_index}_opt{i}",
            use_container_width=True,
            type="secondary"
        ):
            answer_question(q_index, i, option["score"])

    st.markdown("<br>", unsafe_allow_html=True)
    st.markdown(
        f"<p style='text-align: center; color: #999; font-size: 0.85rem;'>"
        f"第 {q_index + 1} 题，共 {len(QUESTIONS)} 题</p>",
        unsafe_allow_html=True
    )


def render_result():
    result = st.session_state.result
    primary = result["primary"]
    element = ELEMENTS[primary]
    ranking = result["ranking"]

    st.balloons()

    st.markdown(
        f"""
        <div style='text-align: center; padding: 1.5rem 0;'>
            <h1 style='font-size: 4rem; margin: 0;'>{element['emoji']}</h1>
            <h1 style='color: {element['color']}; font-size: 2.5rem; margin: 0.5rem 0;'>
                你的元素人格：{element['name']}
            </h1>
            <p style='font-size: 1.2rem; color: #666;'>
                {element['english_name']}
            </p>
        </div>
        """,
        unsafe_allow_html=True
    )

    st.markdown(
        f"""
        <div style='text-align: center; padding: 1.5rem; 
                    background: linear-gradient(135deg, {element['color']}20, {element['color']}05);
                    border-radius: 15px; border: 2px solid {element['color']}40;'>
            <p style='font-size: 1.4rem; font-weight: bold; color: {element['color']};'>
                {element['description']}
            </p>
        </div>
        """,
        unsafe_allow_html=True
    )

    st.markdown("<br>", unsafe_allow_html=True)

    tab1, tab2, tab3, tab4 = st.tabs(["📖 性格特质", "💪 优势与不足", "💼 适合职业", "🌟 代表人物"])

    with tab1:
        st.markdown(f"<h3 style='color: {element['color']};'>你的性格特质</h3>",
                    unsafe_allow_html=True)
        st.markdown(element["detail"])

        st.markdown("<br><h4>核心特质</h4>", unsafe_allow_html=True)
        cols = st.columns(len(element["traits"]))
        for i, trait in enumerate(element["traits"]):
            with cols[i]:
                st.markdown(
                    f"<div style='text-align: center; padding: 0.5rem; "
                    f"background-color: {element['color']}15; "
                    f"border-radius: 8px; border: 1px solid {element['color']}30;'>"
                    f"<span style='font-weight: bold; color: {element['color']};'>{trait}</span>"
                    f"</div>",
                    unsafe_allow_html=True
                )

    with tab2:
        st.markdown(f"<h3 style='color: {element['color']};'>💪 优势</h3>",
                    unsafe_allow_html=True)
        for trait in element["traits"]:
            st.markdown(f"✅ **{trait}**")

        st.markdown(f"<br><h3 style='color: #e74c3c;'>⚠️ 需要注意</h3>",
                    unsafe_allow_html=True)
        st.markdown(f"🔸 {element['weakness']}")

    with tab3:
        st.markdown(f"<h3 style='color: {element['color']};'>💼 适合你的职业方向</h3>",
                    unsafe_allow_html=True)
        st.markdown(element["career"])

    with tab4:
        st.markdown(f"<h3 style='color: {element['color']};'>🌟 与你同类型的知名人物</h3>",
                    unsafe_allow_html=True)
        st.markdown(element["famous"])

    st.markdown("---")
    st.markdown(f"<h3 style='text-align: center;'>📊 你的元素分布</h3>",
                unsafe_allow_html=True)

    element_order = ["fire", "water", "wind", "earth"]
    element_labels = ["🔥 火", "💧 水", "🌪️ 风", "🌍 土"]
    element_colors = ["#FF4500", "#1E90FF", "#32CD32", "#8B4513"]
    scores_values = [st.session_state.scores[e] for e in element_order]
    max_score = max(scores_values) if max(scores_values) > 0 else 1

    chart_data = {
        "元素": element_labels,
        "得分": scores_values,
        "颜色": element_colors
    }

    import pandas as pd
    df = pd.DataFrame(chart_data)

    import altair as alt
    bars = alt.Chart(df).mark_bar(
        cornerRadiusTopLeft=8,
        cornerRadiusTopRight=8,
    ).encode(
        x=alt.X("元素:N", sort=None, axis=alt.Axis(labelFontSize=14)),
        y=alt.Y("得分:Q", scale=alt.Scale(domain=[0, max_score + 2])),
        color=alt.Color("颜色:N", scale=None, legend=None),
        tooltip=["元素", "得分"]
    ).properties(height=300)

    text = bars.mark_text(
        dy=-10,
        fontSize=16,
        fontWeight="bold"
    ).encode(
        text=alt.Text("得分:Q")
    )

    st.altair_chart(bars + text, use_container_width=True)

    st.markdown("<br>", unsafe_allow_html=True)
    st.markdown(
        f"""
        <div style='text-align: center; padding: 0.8rem; 
                    background-color: #f0f2f6; border-radius: 10px;'>
            <p style='font-size: 0.9rem; color: #666;'>
                你的主要元素是 <strong style='color: {element['color']};'>{element['name']}元素</strong>
                {f"，次要元素是 <strong>{ELEMENTS[ranking[1][0]]['name']}元素</strong>" if len(ranking) > 1 else ""}
            </p>
        </div>
        """,
        unsafe_allow_html=True
    )

    st.markdown("<br>", unsafe_allow_html=True)
    col1, col2 = st.columns(2)
    with col1:
        if st.button("🔄 重新测试", use_container_width=True):
            restart_test()
    with col2:
        result_str = (
            f"我的人格元素是【{element['emoji']} {element['name']}元素】！"
            f"{element['description']} 快来测测你的元素人格吧！"
        )
        st.markdown(
            f"""
            <div style='text-align: center;'>
                <button onclick="navigator.clipboard.writeText('{result_str}')"
                        style='background-color: #4CAF50; color: white; 
                               padding: 0.5rem 1rem; border: none; 
                               border-radius: 8px; cursor: pointer; font-size: 1rem;
                               width: 100%;'>
                    📋 分享结果
                </button>
            </div>
            """,
            unsafe_allow_html=True
        )


def main():
    st.markdown(
        """
        <style>
        .stApp {
            max-width: 800px;
            margin: 0 auto;
        }
        .stButton button {
            border-radius: 8px;
            padding: 0.75rem 1.5rem;
            font-size: 1.05rem;
            transition: all 0.2s ease;
        }
        .stButton button:hover {
            transform: translateY(-2px);
            box-shadow: 0 4px 12px rgba(0,0,0,0.15);
        }
        .stProgress > div > div > div > div {
            background: linear-gradient(90deg, #FF4500, #1E90FF, #32CD32, #8B4513);
        }
        div[data-testid="stTabs"] button {
            font-size: 1rem;
        }
        </style>
        """,
        unsafe_allow_html=True
    )

    if st.session_state.page == "welcome":
        render_welcome()
    elif st.session_state.page == "question":
        render_question()
    elif st.session_state.page == "result":
        render_result()


if __name__ == "__main__":
    main()