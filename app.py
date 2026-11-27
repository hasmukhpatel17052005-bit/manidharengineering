import pandas as pd
import streamlit as st

st.set_page_config(page_title="મણિધર એન્જિનિયરિંગ", layout="wide")
st.title("🏭 મણિધર એન્જિનિયરિંગ - બિઝનેસ મેનેજમેન્ટ")

# ડેટા સાચવવા માટે
if "inventory" not in st.session_state:
  st.session_state.inventory = []
if "salary" not in st.session_state:
  st.session_state.salary = []
if "parties" not in st.session_state:
  st.session_state.parties = []

# 3 અલગ-અલગ વિભાગ (Tabs)
tab1, tab2, tab3 = st.tabs(
    ["📦 ઇન્વેન્ટરી (સ્ટોક)", "💰 પગાર હિસાબ", "📒 વેપારીઓના ખાતા"]
)

# 1. ઇન્વેન્ટરી વિભાગ
with tab1:
  st.subheader("નવો માલ / ઇન્વેન્ટરી ઉમેરો")
  col1, col2, col3 = st.columns(3)
  with col1:
    item_name = st.text_input("વસ્તુ / મટીરીયલનું નામ")
  with col2:
    qty = st.number_input("જથ્થો (નંગ / કિલો)", min_value=0, step=1)
  with col3:
    price = st.number_input("એકમ ભાવ (₹)", min_value=0.0, step=10.0)

  if st.button("ઇન્વેન્ટરી ઉમેરો"):
    if item_name:
      st.session_state.inventory.append({
          "વસ્તુનું નામ": item_name,
          "જથ્થો": qty,
          "ભાવ (₹)": price,
          "કુલ કિંમત (₹)": qty * price,
      })
      st.success(f"'{item_name}' સ્ટોકમાં ઉમેરાઈ ગયું!")
    else:
      st.warning("કૃપા કરીને વસ્તુનું નામ લખો.")

  if st.session_state.inventory:
    st.write("### હાલનો સ્ટોક:")
    st.dataframe(
        pd.DataFrame(st.session_state.inventory), use_container_width=True
    )

# 2. પગાર વિભાગ
with tab2:
  st.subheader("કર્મચારીનો પગાર લખો")
  c1, c2, c3, c4 = st.columns(4)
  with c1:
    emp_name = st.text_input("કર્મચારીનું નામ")
  with c2:
    month = st.selectbox(
        "મહિનો",
        [
            "જાન્યુઆરી",
            "ફેબ્રુઆરી",
            "માર્ચ",
            "એપ્રિલ",
            "મે",
            "જૂન",
            "જુલાઈ",
            "ઓગસ્ટ",
            "સપ્ટેમ્બર",
            "ઓક્ટોબર",
            "નવેમ્બર",
            "ડિસેમ્બર",
        ],
    )
  with c3:
    sal_amt = st.number_input("પગારની રકમ (₹)", min_value=0, step=500)
  with c4:
    sal_status = st.selectbox("સ્થિતિ", ["ચૂકવેલ (Paid)", "બાકી (Pending)"])

  if st.button("પગાર સેવ કરો"):
    if emp_name:
      st.session_state.salary.append({
          "કર્મચારીનું નામ": emp_name,
          "મહિનો": month,
          "રકમ (₹)": sal_amt,
          "સ્થિતિ": sal_status,
      })
      st.success(f"{emp_name} નો પગાર નોંધાઈ ગયો!")
    else:
      st.warning("કર્મચારીનું નામ લખો.")

  if st.session_state.salary:
    st.write("### પગારની યાદી:")
    st.dataframe(pd.DataFrame(st.session_state.salary), use_container_width=True)

# 3. વેપારીઓના ખાતા
with tab3:
  st.subheader("વેપારીનું ખાતું / વ્યવહાર ઉમેરો")
  p1, p2, p3, p4 = st.columns(4)
  with p1:
    party_name = st.text_input("વેપારી / પેઢીનું નામ")
  with p2:
    tx_type = st.selectbox(
        "વ્યવહારનો પ્રકાર", ["જમા (લેવાના / આપ્યા)", "ઉધાર (આપવાના / લીધા)"]
    )
  with p3:
    tx_amt = st.number_input("રકમ (₹)", min_value=0, step=100)
  with p4:
    note = st.text_input("વિગત / બિલ નંબર")

  if st.button("ખાતામાં ઉમેરો"):
    if party_name:
      st.session_state.parties.append({
          "વેપારીનું નામ": party_name,
          "પ્રકાર": tx_type,
          "રકમ (₹)": tx_amt,
          "વિગત": note,
      })
      st.success(f"{party_name} ના ખાતામાં એન્ટ્રી થઈ ગઈ!")
    else:
      st.warning("વેપારીનું નામ લખો.")

  if st.session_state.parties:
    st.write("### વેપારીઓની ખાતાવહી:")
    st.dataframe(pd.DataFrame(st.session_state.parties), use_container_width=True)
    
