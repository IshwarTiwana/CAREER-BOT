import streamlit as st
import requests

# =========================================================
# FETCH CAREER INFORMATION FROM WIKIPEDIA
# =========================================================
def get_career_info(career):
    try:
        search_url = "https://en.wikipedia.org/w/api.php"
        search_params = {
            "action": "query",
            "list": "search",
            "srsearch": career,
            "format": "json",
            "srlimit": 1
        }

        search_response = requests.get(search_url, params=search_params, timeout=10)
        search_data = search_response.json()

        if not search_data.get("query", {}).get("search"):
            return "No information found online."

        page_title = search_data["query"]["search"][0]["title"]

        summary_url = f"https://en.wikipedia.org/api/rest_v1/page/summary/{page_title.replace(' ', '_')}"
        summary_response = requests.get(summary_url, timeout=10)

        if summary_response.status_code != 200:
            return "Unable to fetch details from Wikipedia."

        return summary_response.json().get("extract", "No summary available.")

    except requests.exceptions.RequestException:
        return "Internet connection issue."


# =========================================================
# CAREER SUGGESTION LOGIC
# =========================================================
def suggest_careers(education, interests, skills):
    text = (education + " " + interests + " " + skills).lower()
    careers = []

    if any(word in text for word in ["english", "arts", "teaching"]):
        careers.extend([
            "School teacher",
            "College lecturer",
            "Professor",
            "Content writer",
            "Editor",
            "Journalist"
        ])

    if any(word in text for word in ["law", "llb", "legal"]):
        careers.extend([
            "Lawyer",
            "Legal advisor",
            "Corporate lawyer",
            "Judge"
        ])

    if any(word in text for word in ["computer", "programming", "software"]):
        careers.extend([
            "Software developer",
            "Data analyst"
        ])

    if any(word in text for word in ["business", "management"]):
        careers.extend([
            "Business analyst",
            "HR manager"
        ])

    if not careers:
        careers = ["Career options"]

    return list(dict.fromkeys(careers))


# =========================================================
# STREAMLIT UI
# =========================================================
st.set_page_config(page_title="Career Counselling Chatbot", layout="centered")

st.title("🎓 Career Counselling Chatbot")
st.write("Get career guidance using real online information (Wikipedia).")

name = st.text_input("Your Name")
education = st.text_input("Highest Education Level")
interests = st.text_input("Your Interests")
skills = st.text_input("Your Skills")

if st.button("Get Career Advice"):
    if not education or not interests:
        st.warning("Please fill in all fields.")
    else:
        careers = suggest_careers(education, interests, skills)

        st.subheader("✅ Suggested Career Options")
        for career in careers:
            st.markdown(f"### 🔹 {career}")
            with st.spinner("Fetching information..."):
                info = get_career_info(career)
            st.write(info)

st.markdown("---")
st.write("Ask about any career below:")

query = st.text_input("Career name")

if query:
    st.markdown(f"### 🔍 {query}")
    st.write(get_career_info(query))
