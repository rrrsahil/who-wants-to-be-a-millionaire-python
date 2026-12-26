# Who Wants to Be a Millionaire? – Streamlit Web Edition

import html
import math
import altair as alt
import pandas as pd
import streamlit as st

import who_wants_to_be_a_millionaire as game_logic

st.set_page_config(
    page_title="Who Wants to Be a Millionaire?",
    page_icon="🏆",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# Clean inline SVG icons (stroke-based, minimal, crisp)
SVG_TROPHY = (
    '<svg width="28" height="28" viewBox="0 0 24 24" fill="none" stroke="#D97706" '
    'stroke-width="2" stroke-linecap="round" stroke-linejoin="round">'
    '<path d="M6 9H4.5a2.5 2.5 0 0 1 0-5H6"/><path d="M18 9h1.5a2.5 2.5 0 0 0 0-5H18"/>'
    '<path d="M4 22h16"/><path d="M10 14.66V17c0 .55-.47.98-.97 1.21C7.85 18.75 7 20.24 7 22"/>'
    '<path d="M14 14.66V17c0 .55.47.98.97 1.21C16.15 18.75 17 20.24 17 22"/>'
    '<path d="M18 2H6v7a6 6 0 0 0 12 0V2Z"/></svg>'
)
SVG_BOOK = (
    '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="#3730A3" '
    'stroke-width="2" stroke-linecap="round" stroke-linejoin="round">'
    '<path d="M4 19.5v-15A2.5 2.5 0 0 1 6.5 2H20v20H6.5a2.5 2.5 0 0 1 0-5H20"/></svg>'
)
SVG_LIFELINE = (
    '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="#3730A3" '
    'stroke-width="2" stroke-linecap="round" stroke-linejoin="round">'
    '<circle cx="12" cy="12" r="10"/><circle cx="12" cy="12" r="4"/>'
    '<line x1="4.93" y1="4.93" x2="9.17" y2="9.17"/><line x1="14.83" y1="14.83" x2="19.07" y2="19.07"/>'
    '<line x1="14.83" y1="9.17" x2="19.07" y2="4.93"/><line x1="4.93" y1="19.07" x2="9.17" y2="14.83"/></svg>'
)
SVG_CLOCK = (
    '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" '
    'stroke-width="2" stroke-linecap="round" stroke-linejoin="round">'
    '<circle cx="12" cy="12" r="10"/><polyline points="12 6 12 12 16 14"/></svg>'
)
SVG_SHIELD = (
    '<svg width="12" height="12" viewBox="0 0 24 24" fill="none" stroke="currentColor" '
    'stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round">'
    '<path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/></svg>'
)

CUSTOM_CSS = """
<style>
    header[data-testid="stHeader"],
    [data-testid="stToolbar"],
    .stDeployButton,
    #MainMenu {
        display: none !important;
        visibility: hidden !important;
    }
    .stApp {
        background-color: #F6F8FC;
        color: #0F172A;
    }
    .block-container {
        padding-top: 1.75rem;
        padding-bottom: 2.5rem;
        max-width: 1120px;
    }
    .wwm-card {
        background-color: #FFFFFF;
        border: 1px solid #E2E8F0;
        border-radius: 14px;
        padding: 1.35rem 1.5rem;
        margin-bottom: 1rem;
        box-shadow: 0 2px 10px rgba(15, 23, 42, 0.04);
    }
    .wwm-emblem {
        width: 68px;
        height: 68px;
        margin: 0 auto 1rem auto;
        border-radius: 18px;
        background-color: #EEF2FF;
        border: 1.5px solid #C7D2FE;
        display: flex;
        align-items: center;
        justify-content: center;
        box-shadow: 0 6px 16px rgba(55, 48, 163, 0.08);
    }
    .wwm-title {
        font-size: 2.15rem;
        font-weight: 800;
        color: #0F172A;
        letter-spacing: -0.02em;
        margin-bottom: 0.25rem;
    }
    .wwm-subtitle {
        font-size: 1.05rem;
        font-weight: 600;
        color: #4F46E5;
        margin-bottom: 1.4rem;
    }
    .wwm-card-header {
        display: flex;
        align-items: center;
        gap: 0.5rem;
        color: #0F172A;
        font-size: 0.92rem;
        font-weight: 700;
        letter-spacing: 0.04em;
        text-transform: uppercase;
        margin-bottom: 0.85rem;
    }
    .wwm-muted {
        color: #64748B;
        font-size: 0.9rem;
    }
    .wwm-top-meta {
        display: flex;
        justify-content: space-between;
        align-items: center;
        background-color: #FFFFFF;
        border: 1px solid #E2E8F0;
        border-radius: 12px;
        padding: 0.75rem 1.1rem;
        margin-bottom: 0.9rem;
        box-shadow: 0 1px 4px rgba(15, 23, 42, 0.03);
    }
    .wwm-q-pill {
        font-size: 0.88rem;
        font-weight: 700;
        color: #3730A3;
        background-color: #EEF2FF;
        padding: 0.28rem 0.7rem;
        border-radius: 999px;
    }
    .wwm-prize-pill {
        font-size: 0.92rem;
        font-weight: 700;
        color: #B45309;
        background-color: #FEF3C7;
        border: 1px solid #FDE68A;
        padding: 0.28rem 0.75rem;
        border-radius: 999px;
    }
    .wwm-question-card {
        background-color: #FFFFFF;
        border: 1px solid #E2E8F0;
        border-top: 3px solid #3730A3;
        border-radius: 14px;
        padding: 2rem 1.75rem;
        margin-bottom: 1rem;
        text-align: center;
        box-shadow: 0 4px 14px rgba(15, 23, 42, 0.04);
    }
    .wwm-question-text {
        font-size: 1.32rem;
        font-weight: 700;
        color: #0F172A;
        line-height: 1.48;
        margin: 0;
    }
    .wwm-ladder-card {
        background-color: #FFFFFF;
        border: 1px solid #E2E8F0;
        border-radius: 14px;
        padding: 1.1rem 1rem 0.85rem 1rem;
        box-shadow: 0 2px 10px rgba(15, 23, 42, 0.04);
    }
    .wwm-ladder-title {
        display: flex;
        align-items: center;
        justify-content: center;
        gap: 0.45rem;
        color: #0F172A;
        font-size: 0.85rem;
        font-weight: 700;
        letter-spacing: 0.06em;
        text-transform: uppercase;
        margin-bottom: 0.8rem;
    }
    .wwm-ladder-row {
        display: flex;
        justify-content: space-between;
        align-items: center;
        padding: 0.44rem 0.78rem;
        margin-bottom: 0.28rem;
        border-radius: 8px;
        font-size: 0.88rem;
        background-color: #F8FAFC;
        color: #475569;
        border: 1px solid #E2E8F0;
    }
    .wwm-ladder-current {
        background-color: #3730A3;
        border-color: #3730A3;
        color: #FFFFFF;
        font-weight: 700;
        box-shadow: 0 2px 8px rgba(55, 48, 163, 0.22);
    }
    .wwm-ladder-completed {
        background-color: #F0FDF4;
        border-color: #BBF7D0;
        color: #15803D;
        font-weight: 600;
    }
    .wwm-ladder-safe {
        border-left: 3px solid #D97706;
    }
    .wwm-safe-tag {
        display: inline-flex;
        align-items: center;
        gap: 0.2rem;
        font-size: 0.66rem;
        font-weight: 700;
        padding: 0.08rem 0.38rem;
        border-radius: 999px;
        background-color: #FEF3C7;
        color: #B45309;
        margin-left: 0.4rem;
    }
    .wwm-ladder-current .wwm-safe-tag {
        background-color: rgba(255, 255, 255, 0.2);
        color: #FFFFFF;
    }
    .wwm-option-static {
        padding: 0.8rem 1rem;
        border-radius: 10px;
        margin-bottom: 0.5rem;
        font-weight: 600;
        border: 1px solid #E2E8F0;
        background-color: #FFFFFF;
        color: #475569;
    }
    .wwm-option-correct {
        background-color: #F0FDF4;
        border: 1.5px solid #22C55E;
        color: #14532D;
    }
    .wwm-option-wrong {
        background-color: #FEF2F2;
        border: 1.5px solid #EF4444;
        color: #7F1D1D;
    }
    .wwm-option-disabled {
        opacity: 0.45;
    }
    .wwm-timer-bar-bg {
        width: 100%;
        height: 8px;
        background-color: #E2E8F0;
        border-radius: 999px;
        overflow: hidden;
    }
    .wwm-stat-box {
        background-color: #FFFFFF;
        border: 1px solid #E2E8F0;
        border-radius: 12px;
        padding: 1rem 0.75rem;
        text-align: center;
        box-shadow: 0 2px 8px rgba(15, 23, 42, 0.03);
    }
    .wwm-stat-label {
        font-size: 0.8rem;
        font-weight: 600;
        color: #64748B;
        margin-bottom: 0.35rem;
    }
    .wwm-stat-value {
        font-size: 1.55rem;
        font-weight: 800;
        color: #0F172A;
    }
    .stButton > button {
        background-color: #FFFFFF;
        color: #0F172A;
        border: 1px solid #CBD5E1;
        border-radius: 10px;
        font-weight: 600;
        padding: 0.72rem 1rem;
        box-shadow: 0 1px 2px rgba(15, 23, 42, 0.04);
        transition: border-color 0.15s ease, background-color 0.15s ease, box-shadow 0.15s ease;
    }
    .stButton > button:hover {
        background-color: #EEF2FF;
        border-color: #4F46E5;
        color: #1E1B4B;
    }
    .stButton > button[kind="primary"] {
        background-color: #3730A3;
        border-color: #3730A3;
        color: #FFFFFF;
    }
    .stButton > button[kind="primary"]:hover {
        background-color: #312E81;
        border-color: #312E81;
        color: #FFFFFF;
    }
    .stButton > button:disabled {
        background-color: #F1F5F9;
        color: #94A3B8;
        border-color: #E2E8F0;
        box-shadow: none;
    }
</style>
"""


def init_session_state():
    """Initialize Streamlit session state keys if not already present."""
    if "game" not in st.session_state:
        st.session_state.game = None
    if "balloons_shown" not in st.session_state:
        st.session_state.balloons_shown = False


def start_new_game():
    """Reset game state for a fresh playthrough."""
    st.session_state.game = game_logic.initialize_game()
    st.session_state.balloons_shown = False


def render_welcome_screen():
    """Render the minimal light-mode welcome screen."""
    st.markdown(
        f"""
        <div style="text-align: center; padding-top: 0.75rem; padding-bottom: 0.5rem;">
            <div class="wwm-emblem">{SVG_TROPHY}</div>
            <div class="wwm-title">Who Wants to Be a Millionaire?</div>
            <div class="wwm-subtitle">Test Your Knowledge. Win Big!</div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    _, col_center, _ = st.columns([1.25, 1, 1.25])
    with col_center:
        if st.button("Start Game", icon=":material/play_arrow:", width="stretch", type="primary"):
            start_new_game()
            st.rerun()

    st.write("")
    col1, col2 = st.columns(2, gap="large")

    with col1:
        st.markdown(
            f"""
            <div class="wwm-card">
                <div class="wwm-card-header">{SVG_BOOK}<span>How to Play</span></div>
                <ul style="color: #475569; padding-left: 1.2rem; line-height: 1.85; margin-bottom: 0;">
                    <li>Answer <strong>{len(game_logic.questions)}</strong> randomized multiple-choice questions.</li>
                    <li>Each correct answer moves you up the prize ladder.</li>
                    <li>You have <strong>{game_logic.TIME_LIMIT} seconds</strong> to answer each question.</li>
                    <li>Safe levels at <strong>Q5 ({game_logic.format_inr(game_logic.safe_levels[5])})</strong> and <strong>Q10 ({game_logic.format_inr(game_logic.safe_levels[10])})</strong> lock in guaranteed winnings.</li>
                    <li>Reach the top to win <strong>{game_logic.format_inr(game_logic.prizes[-1])}</strong>.</li>
                </ul>
            </div>
            """,
            unsafe_allow_html=True,
        )

    with col2:
        st.markdown(
            f"""
            <div class="wwm-card">
                <div class="wwm-card-header">{SVG_LIFELINE}<span>Lifelines</span></div>
                <ul style="color: #475569; padding-left: 1.2rem; line-height: 1.85; margin-bottom: 0;">
                    <li><strong>50:50:</strong> Eliminates two incorrect options (once per game).</li>
                    <li><strong>Ask the Audience:</strong> Shows simulated audience poll percentages totaling 100% (once per game).</li>
                    <li><strong>Walk Away:</strong> Exit voluntarily at any time and collect your guaranteed winnings.</li>
                </ul>
            </div>
            """,
            unsafe_allow_html=True,
        )


@st.fragment(run_every=1)
def render_live_timer():
    """Non-blocking 1-second countdown fragment for the active question."""
    game = st.session_state.game
    if not game or game.get("game_over") or game.get("awaiting_continue"):
        return

    remaining = game_logic.get_remaining_time(game)
    if remaining <= 0:
        game_logic.process_timeout(game)
        st.rerun()
        return

    seconds_display = int(math.ceil(remaining))
    pct = min(100.0, max(0.0, (remaining / game_logic.TIME_LIMIT) * 100.0))
    bar_color = "#3730A3" if seconds_display > 10 else "#DC2626"
    text_color = "#0F172A" if seconds_display > 10 else "#DC2626"

    st.markdown(
        f"""
        <div class="wwm-card" style="padding: 0.9rem 1.15rem; margin-top: 0.75rem;">
            <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 0.45rem;">
                <span style="display: inline-flex; align-items: center; gap: 0.4rem; color: #64748B; font-size: 0.88rem; font-weight: 600;">
                    {SVG_CLOCK}<span>Time Left</span>
                </span>
                <span style="color: {text_color}; font-weight: 700; font-size: 0.95rem;">{seconds_display} sec</span>
            </div>
            <div class="wwm-timer-bar-bg">
                <div style="width: {pct:.1f}%; height: 100%; background-color: {bar_color}; border-radius: 999px;"></div>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_prize_ladder(current_index, game_over, correct_answers):
    """Render the 11-level prize ladder from top prize down to ₹1,000."""
    rows_html = [
        f'<div class="wwm-ladder-card"><div class="wwm-ladder-title">{SVG_TROPHY}<span>Prize Ladder</span></div>'
    ]
    total = len(game_logic.prizes)
    for level_idx in range(total - 1, -1, -1):
        level_num = level_idx + 1
        amount_str = game_logic.format_inr(game_logic.prizes[level_idx])
        is_safe = level_num in game_logic.safe_levels
        is_completed = level_num <= correct_answers
        is_current = (not game_over) and (level_idx == current_index)

        classes = ["wwm-ladder-row"]
        if is_current:
            classes.append("wwm-ladder-current")
        elif is_completed:
            classes.append("wwm-ladder-completed")
        if is_safe:
            classes.append("wwm-ladder-safe")

        safe_badge = (
            f'<span class="wwm-safe-tag">{SVG_SHIELD} SAFE</span>' if is_safe else ""
        )
        rows_html.append(
            f'<div class="{" ".join(classes)}">'
            f"<span>Q{level_num}{safe_badge}</span>"
            f"<span>{amount_str}</span>"
            f"</div>"
        )

    rows_html.append("</div>")
    st.markdown("".join(rows_html), unsafe_allow_html=True)


def render_audience_poll(options, percentages):
    """Render the Ask the Audience horizontal bar chart totaling 100%."""
    max_pct = max(percentages)
    highest_indices = [i for i, p in enumerate(percentages) if p == max_pct]

    rows = []
    for i, opt in enumerate(options):
        rows.append(
            {
                "Option": f"{opt['label']}. {opt['text']}",
                "Percentage": percentages[i],
                "Highlight": "Highest" if i in highest_indices else "Other",
            }
        )
    df = pd.DataFrame(rows)

    chart = (
        alt.Chart(df)
        .mark_bar(cornerRadiusEnd=6)
        .encode(
            x=alt.X("Percentage:Q", scale=alt.Scale(domain=[0, 100]), title="Audience Vote (%)"),
            y=alt.Y("Option:N", sort=None, title=None),
            color=alt.Color(
                "Highlight:N",
                scale=alt.Scale(domain=["Highest", "Other"], range=["#3730A3", "#94A3B8"]),
                legend=None,
            ),
            tooltip=["Option", "Percentage"],
        )
        .properties(height=175)
        .configure(background="#FFFFFF")
        .configure_axis(
            labelColor="#0F172A",
            titleColor="#64748B",
            gridColor="#E2E8F0",
            domainColor="#CBD5E1",
        )
    )

    st.markdown(
        '<div class="wwm-card"><div class="wwm-card-header">Ask the Audience</div>',
        unsafe_allow_html=True,
    )
    st.altair_chart(chart, width="stretch")
    top_labels = ", ".join(options[i]["label"] for i in highest_indices)
    st.caption(
        f"Highest audience vote: Option {top_labels} ({max_pct}%). Total: {sum(percentages)}%. "
        "Note: Audience suggestions are not guaranteed to be correct."
    )
    st.markdown("</div>", unsafe_allow_html=True)


def render_active_game():
    """Render the main quiz game screen."""
    game = st.session_state.game
    status = game_logic.get_game_status(game)
    question = game_logic.get_current_question(game)
    options = game_logic.get_available_options(game)

    if question is None:
        st.error("Unable to load the current question. Please start a new game.")
        if st.button("Restart Game", icon=":material/replay:"):
            start_new_game()
            st.rerun()
        return

    left_col, right_col = st.columns([2.25, 1], gap="large")

    with left_col:
        # Top meta bar
        st.markdown(
            f"""
            <div class="wwm-top-meta">
                <span class="wwm-q-pill">Question {status['current_question_number']} of {status['total_questions']}</span>
                <span class="wwm-prize-pill">Current Prize: {game_logic.format_inr(status['current_prize'])}</span>
            </div>
            """,
            unsafe_allow_html=True,
        )

        # Question card
        safe_q_text = html.escape(question[0])
        st.markdown(
            f'<div class="wwm-question-card"><p class="wwm-question-text">{safe_q_text}</p></div>',
            unsafe_allow_html=True,
        )

        # Lifelines & Walk Away row
        l_col1, l_col2, l_col3 = st.columns(3, gap="medium")
        with l_col1:
            label_5050 = "50:50 (Used)" if status["used_5050"] else "50:50"
            if st.button(
                label_5050,
                key="btn_5050",
                icon=":material/contrast:",
                disabled=status["used_5050"] or status["awaiting_continue"],
                width="stretch",
            ):
                game_logic.activate_fifty_fifty(game)
                st.rerun()

        with l_col2:
            label_poll = "Audience (Used)" if status["used_poll"] else "Ask the Audience"
            if st.button(
                label_poll,
                key="btn_poll",
                icon=":material/bar_chart:",
                disabled=status["used_poll"] or status["awaiting_continue"],
                width="stretch",
            ):
                game_logic.activate_audience_poll(game)
                st.rerun()

        with l_col3:
            if st.button(
                "Walk Away",
                key="btn_walk_away",
                icon=":material/logout:",
                disabled=status["awaiting_continue"],
                width="stretch",
            ):
                game_logic.process_walk_away(game)
                st.rerun()

        st.write("")

        # 2x2 Answer Grid
        if not status["awaiting_continue"]:
            for row_start in (0, 2):
                c1, c2 = st.columns(2, gap="medium")
                for col, opt in zip((c1, c2), options[row_start : row_start + 2]):
                    with col:
                        label = f"{opt['label']}  ------" if opt["removed"] else f"{opt['label']}   {opt['text']}"
                        if st.button(
                            label,
                            key=f"opt_{game['current_index']}_{opt['number']}",
                            disabled=opt["removed"],
                            width="stretch",
                        ):
                            game_logic.submit_answer(game, opt["number"])
                            st.rerun()
        else:
            feedback = game.get("feedback") or {}
            selected = feedback.get("selected")
            correct_opt = feedback.get("correct_option")
            for row_start in (0, 2):
                c1, c2 = st.columns(2, gap="medium")
                for col, opt in zip((c1, c2), options[row_start : row_start + 2]):
                    with col:
                        cls = ["wwm-option-static"]
                        suffix = ""
                        if opt["number"] == correct_opt:
                            cls.append("wwm-option-correct")
                            suffix = "  (Correct)"
                        elif opt["number"] == selected:
                            cls.append("wwm-option-wrong")
                            suffix = "  (Your Choice)"
                        elif opt["removed"]:
                            cls.append("wwm-option-disabled")
                        text = "------" if opt["removed"] else html.escape(opt["text"])
                        st.markdown(
                            f'<div class="{" ".join(cls)}"><span style="color: #3730A3; margin-right: 0.6rem;">{opt["label"]}</span>{text}{suffix}</div>',
                            unsafe_allow_html=True,
                        )

        # Timer below answer options
        if not status["awaiting_continue"]:
            render_live_timer()
        else:
            st.markdown(
                '<div class="wwm-muted" style="margin-top: 0.6rem;">Timer paused — review your result below.</div>',
                unsafe_allow_html=True,
            )

        # Audience Poll Chart
        if game.get("poll_results") is not None:
            st.write("")
            render_audience_poll(options, game["poll_results"])

        # Answer Feedback & Continue Button
        if status["awaiting_continue"] and game.get("feedback"):
            fb = game["feedback"]
            st.write("")
            st.success(f"Correct! Great job! You've won {game_logic.format_inr(fb['amount_won'])}.")
            if fb.get("safe_level"):
                st.info(
                    f"Congratulations! You reached a Safe Level. Guaranteed Prize: {game_logic.format_inr(fb['safe_level'])}"
                )
            if st.button("Continue", icon=":material/arrow_forward:", type="primary", width="stretch"):
                game_logic.advance_question(game)
                st.rerun()

    with right_col:
        render_prize_ladder(
            current_index=game["current_index"],
            game_over=game["game_over"],
            correct_answers=game["correct_answers"],
        )


def render_end_screen():
    """Render the Millionaire victory screen or Game Over / Scoreboard screen."""
    game = st.session_state.game
    board = game_logic.calculate_scoreboard(game)
    outcome = board["outcome"]
    feedback = game.get("feedback") or {}

    if outcome == "won":
        if not st.session_state.balloons_shown:
            st.balloons()
            st.session_state.balloons_shown = True

        st.markdown(
            f"""
            <div class="wwm-card" style="text-align: center; border: 1.5px solid #D97706; padding: 2rem;">
                <div class="wwm-emblem" style="background-color: #FEF3C7; border-color: #FDE68A;">{SVG_TROPHY}</div>
                <div class="wwm-title" style="color: #0F172A;">Incredible! You Are a Millionaire!</div>
                <p style="font-size: 1.05rem; color: #475569; margin-top: 0.4rem;">
                    You answered all {board['total_questions']} questions correctly!
                </p>
                <div style="font-size: 2.5rem; font-weight: 800; color: #B45309; margin: 0.75rem 0;">
                    {game_logic.format_inr(board['total_winnings'])}
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )
    else:
        question = game_logic.get_current_question(game)
        correct_num = feedback.get("correct_option")
        correct_text = ""
        if question and correct_num in (1, 2, 3, 4):
            label = game_logic.OPTION_LABELS[correct_num - 1]
            correct_text = f"{label}. {question[correct_num]}"

        if outcome == "wrong_answer":
            st.error(f"Wrong! The correct answer was: {correct_text}")
        elif outcome == "timeout":
            st.error(f"Time's Up! The correct answer was: {correct_text}")
        elif outcome == "walk_away":
            st.warning("You decided to Walk Away!")

        st.markdown(
            f"""
            <div style="text-align: center; margin: 0.75rem 0 1rem 0;">
                <div class="wwm-emblem">{SVG_TROPHY}</div>
                <div class="wwm-title">Game Over!</div>
                <div class="wwm-muted">Here's how you did:</div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    c1, c2, c3, c4 = st.columns(4, gap="medium")
    stats = [
        ("Total Questions", str(board["total_questions"]), "#0F172A"),
        ("Correct Answers", str(board["correct_answers"]), "#15803D"),
        ("Wrong Answers", str(board["wrong_answers"]), "#B91C1C"),
        ("Skipped Questions", str(board["skipped_questions"]), "#B45309"),
    ]
    for col, (lbl, val, val_color) in zip((c1, c2, c3, c4), stats):
        with col:
            st.markdown(
                f'<div class="wwm-stat-box"><div class="wwm-stat-label">{lbl}</div>'
                f'<div class="wwm-stat-value" style="color: {val_color};">{val}</div></div>',
                unsafe_allow_html=True,
            )

    st.write("")
    st.markdown(
        f"""
        <div class="wwm-card" style="text-align: center;">
            <div class="wwm-muted">Total Winnings (Safe Level: {game_logic.format_inr(board['safe_level_achieved'])})</div>
            <div style="font-size: 2.25rem; font-weight: 800; color: #3730A3; margin-top: 0.25rem;">
                {game_logic.format_inr(board['total_winnings'])}
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    _, btn_col, _ = st.columns([1.25, 1, 1.25])
    with btn_col:
        if st.button("Play Again", icon=":material/replay:", type="primary", width="stretch"):
            start_new_game()
            st.rerun()


def main():
    st.markdown(CUSTOM_CSS, unsafe_allow_html=True)
    init_session_state()

    game = st.session_state.game
    if game is None or not game.get("game_started"):
        render_welcome_screen()
    elif game.get("game_over"):
        render_end_screen()
    else:
        render_active_game()


if __name__ == "__main__":
    try:
        main()
    except Exception:
        st.error("An unexpected error occurred. Please click below to restart the game.")
        if st.button("Reset Game", icon=":material/replay:"):
            start_new_game()
            st.rerun()
