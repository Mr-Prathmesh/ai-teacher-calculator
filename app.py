import streamlit as st
from sympy import symbols, Eq, solve, simplify, sympify

# ---------------- STREAMLIT UI ----------------
st.title("AI Teacher Calculator 🤖📘 (Offline Mode)")

mode = st.selectbox("Select Mode", ["Beginner", "Intermediate"])

x = symbols("x")

st.write(
    "Simple explanation for learning"
    if mode == "Beginner"
    else "Detailed explanation with math logic"
)

problem = st.text_input(
    "Enter calculation / expression / equation",
    placeholder="Examples: 1+1 | 2*x+20=40 | x^2-4"
)

# ---------------- SOLVER LOGIC ----------------
if st.button("Solve"):
    try:
        st.subheader("Step-by-Step Solution")

        # ---------- EQUATION ----------
        if "=" in problem:
            left, right = problem.split("=")
            equation = Eq(sympify(left, evaluate=False), sympify(right, evaluate=False))

            st.write(f"**Step 1:** Given equation → {equation}")

            st.write(
                "**Step 2:** Bring all terms to one side to form a standard equation."
                if mode == "Intermediate"
                else "**Step 2:** Keep x terms together."
            )

            solution = solve(equation, x)

            st.write(
                "**Step 3:** Solve for x using algebra rules."
                if mode == "Intermediate"
                else "**Step 3:** Find the value of x."
            )

            st.success(f"Final Answer: x = {solution}")

        # ---------- EXPRESSION ----------
        else:
            expr = sympify(problem, evaluate=False)

            st.write(f"**Step 1:** Given expression → {expr}")

            st.write(
                "**Step 2:** Follow BODMAS / PEMDAS rules to simplify."
                if mode == "Beginner"
                else "**Step 2:** Apply operator precedence and combine like terms."
            )

            simplified = simplify(expr)

            st.success(f"Final Answer: {simplified}")

        # ---------- TEACHER NOTE ----------
        st.subheader("Teacher Note 📘")
        if mode == "Beginner":
            st.info(
                "Always solve expressions step by step. "
                "Do brackets first, then powers, multiplication/division, and finally addition/subtraction."
            )
        else:
            st.info(
                "This solution follows symbolic algebra rules using SymPy, "
                "ensuring mathematically correct simplification."
            )

    except Exception:
        st.error("❌ Invalid math input. Please enter a valid expression or equation.")
