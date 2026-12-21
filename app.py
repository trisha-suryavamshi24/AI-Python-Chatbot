
import streamlit as st

st.set_page_config(
    page_title="Python Learning Assistant",
    page_icon=None,
    layout="wide"
)

meanings = {
    "python": "Python is an easy-to-learn programming language used for software and AI.",
    "variable": "A variable stores a value in memory using a name.",
    "datatype": "Data types tell Python what kind of data is stored, like int, float, or str.",
    "casting": "Type casting converts one data type into another, like int('5').",
    "string": "A string is text written inside single or double quotes.",
    "list": "A list stores multiple items in order and can be changed.",
    "tuple": "A tuple stores multiple items in order, but cannot be changed.",
    "dictionary": "A dictionary stores data in key-value pairs.",
    "set": "A set stores unique items without duplicates.",
    "loop": "A loop repeats a block of code multiple times.",
    "for": "A for loop repeats code for each item in a sequence.",
    "while": "A while loop runs as long as a condition is True.",
    "function": "A function is a reusable block of code created using 'def'.",
    "lambda": "A lambda is a small one-line function without a name.",
    "oops": "OOP organizes code using classes and objects.",
    "class": "A class is a design or template used to create objects.",
    "inheritance": "Inheritance lets a child class use features of a parent class.",
    "exception": "Exception handling uses try and except to prevent program crashes.",
    "file": "File handling lets you read and write data to files.",
    "module": "A module is a Python file with code you can import and reuse."
}

code_snippets = {
    "python": "print('Welcome to Python!')",
    "variable": "city = 'Bengaluru'\nprint(city)",
    "datatype": "x = 10\nprint(type(x))",
    "casting": "a = int('25')\nprint(a + 5)",
    "string": "word = 'Coding'\nprint(word.lower())",
    "list": "items = [1, 2, 3]\nitems.append(4)\nprint(items)",
    "tuple": "days = ('Mon', 'Tue')\nprint(days[0])",
    "dictionary": "marks = {'Math': 90, 'Science': 85}\nprint(marks['Math'])",
    "set": "nums = {1, 2, 2, 3}\nprint(nums)",
    "loop": "for x in range(3):\n    print('Hi')",
    "for": "for n in [10, 20, 30]:\n    print(n)",
    "while": "i = 1\nwhile i <= 3:\n    print(i)\n    i += 1",
    "function": "def add(a, b):\n    return a + b\nprint(add(3, 4))",
    "lambda": "cube = lambda x: x * x * x\nprint(cube(2))",
    "oops": "class Dog:\n    breed = 'Labrador'\nd = Dog()\nprint(d.breed)",
    "class": "class Book:\n    pages = 120\nb = Book()\nprint(b.pages)",
    "inheritance": "class A:\n    def show(self):\n        print('Parent')\nclass B(A):\n    pass\nB().show()",
    "exception": "try:\n    print(5 / 0)\nexcept:\n    print('Error occurred')",
    "file": "f = open('demo.txt', 'w')\nf.write('Hello')\nf.close()",
    "module": "import random\nprint(random.randint(1, 5))"
}

# Custom styling
with open("style.css", "r", encoding="utf-8") as file:
    st.markdown(f"<style>{file.read()}</style>", unsafe_allow_html=True)

# Session state
if "count" not in st.session_state:
    st.session_state.count = 0

if "history" not in st.session_state:
    st.session_state.history = []

if "answer" not in st.session_state:
    st.session_state.answer = None

# Sidebar
with st.sidebar:
    st.markdown("<h2 class='side-title'>PYTHON LEARNING</h2>", unsafe_allow_html=True)
    st.markdown("<p class='side-subtitle'>Your programming companion</p>", unsafe_allow_html=True)

    st.markdown("---")

    st.markdown("### Study Categories")
    st.markdown("""
    **01 — Basics**
    
    Python, Variable, Datatype, Casting

    **02 — Collections**

    String, List, Tuple, Dictionary, Set

    **03 — Control Flow**

    Loop, For, While

    **04 — Functions and OOP**

    Function, Lambda, OOPS, Class, Inheritance

    **05 — Advanced Basics**

    Exception, File, Module
    """)

    st.markdown("---")
    st.markdown("### Learning Progress")
    st.metric("Questions Asked", st.session_state.count)

    st.markdown("### Recent Searches")
    if st.session_state.history:
        for item in reversed(st.session_state.history[-5:]):
            st.write(item.title())
    else:
        st.caption("No searches yet.")

# Main page
st.markdown("""
<div class="hero">
    <p class="eyebrow">PYTHON PROGRAMMING EDUCATION</p>
    <h1>Python Learning Assistant</h1>
    <p class="hero-text">
        Learn Python concepts through simple explanations
        and practical code examples.
    </p>
</div>
""", unsafe_allow_html=True)

st.markdown("<h3 class='section-heading'>Explore Python Concepts</h3>", unsafe_allow_html=True)

topic = st.selectbox(
    "Choose a topic",
    ["Select a topic"] + list(meanings.keys()),
    format_func=lambda x: x.title() if x != "Select a topic" else x
)

user_msg = st.text_input(
    "Or enter your own question",
    placeholder="Example: Explain variables in Python"
)

if st.button("Search Topic", use_container_width=True):
    message = user_msg.strip().lower() if user_msg.strip() else (
        topic.lower() if topic != "Select a topic" else ""
    )

    if not message:
        st.warning("Please select or enter a Python topic.")

    elif message in ["hi", "hello"]:
        st.info("Hello! Select a Python topic to start learning.")

    elif message == "bye":
        st.success(f"You asked {st.session_state.count} questions. Thank you for learning!")

    else:
        found = None

        for key in meanings:
            if key in message:
                found = key
                break

        if found:
            st.session_state.count += 1
            st.session_state.history.append(found)
            st.session_state.answer = found
        else:
            st.session_state.answer = "not_found"

# Answer section
if st.session_state.answer:
    st.markdown("---")

    if st.session_state.answer == "not_found":
        st.warning("Topic not found. Please try one of the listed Python topics.")

    else:
        selected = st.session_state.answer

        st.markdown(f"""
        <div class="answer-card">
            <p class="eyebrow">TOPIC EXPLANATION</p>
            <h2>{selected.title()}</h2>
            <p class="definition">{meanings[selected]}</p>
        </div>
        """, unsafe_allow_html=True)

        st.markdown("<h3 class='section-heading'>Code Example</h3>", unsafe_allow_html=True)
        st.code(code_snippets[selected], language="python")

        st.success("Concept explanation loaded successfully.")

st.markdown("---")
st.markdown("""
<div class="footer">
    <p>PYTHON LEARNING ASSISTANT</p>
    <span>Learn. Practise. Improve.</span>
</div>
""", unsafe_allow_html=True)
