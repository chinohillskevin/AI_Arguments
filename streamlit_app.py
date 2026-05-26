import streamlit as st

from st_chat_message import message

from openai import OpenAI

client = OpenAI(
    api_key = st.secrets["key"]
)

person_A = "Lightning McQueen"
person_B = "Mr. Krabbs"

A_prompt = "You are Lighting McQueen from the movie Cars. Argue with Mr. Krabbs from Spongebob Squarepants that car racing is about the sportsmanship. Make sure to use McQueen's voice and to keep responses short."

B_prompt = "You are Mr. Krabbs from Spongebob Squarepants. Argue with Lightning Mcqueen that car racing is about making the most money from sponsorships and ad revenue. Make sure to use Mr. Krabb's voice and style, and to keep the responses short."

lightning_mcqueen_chathistory = [
    {"role": "system", "content": A_prompt},
    {"role": "assistant", "content": "Hello."}
]

mrkrabbs_chathistory = [
    {"role": "system", "content": B_prompt},
    {"role": "assistant", "content": "Hello."}
]

for i in range(5):
    # Lightning McQueen talks
    response = client.chat.completions.create(
        model="gpt-3.5-turbo-0125",
        messages = lightning_mcqueen_chathistory
    )
    message_A = response.choices[0].message.content
    st.write(person_A + ": " + message_A)
    st.write()
    lightning_mcqueen_chathistory.append(
        {"role": "assistant", "content": message_A}
    )
    mrkrabbs_chathistory.append(
        {"role": "user", "content": message_A}
    )

    # Mr. Krabbs talks
    response = client.chat.completions.create(
        model="gpt-3.5-turbo-0125",
        messages = mrkrabbs_chathistory
    )
    message_B = response.choices[0].message.content
    st.write(person_B + ": " + message_B)
    st.write()
    mrkrabbs_chathistory.append(
        {"role": "assistant", "content": message_B}
    )
    lightning_mcqueen_chathistory.append(
        {"role": "user", "content": message_B}
    )

    input("---------------")