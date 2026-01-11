import streamlit as st

# アプリのタイトルと設定
st.set_page_config(page_title="センベロ・スタンプラリー", page_icon="🍺")
st.title("🍺 センベロ巡りスタンプラリー")

# セッション状態（データの保存）の初期化
if 'visited' not in st.session_state:
    st.session_state.visited = set()

# サンプル店舗データ
shops = {
    "101": {"name": "立ち飲み 銭形", "menu": "もつ煮込み+ホッピー", "pos": "駅前ビル1F"},
    "102": {"name": "居酒屋 べろべろ", "menu": "焼き鳥5本+生ビール", "pos": "路地裏通り"},
    "103": {"name": "スナック あけみ", "menu": "カラオケ+ハイボール", "pos": "中央雑居ビル3F"},
}

# サイドバー：現在のステータス
st.sidebar.header("あなたのステータス")
st.sidebar.write(f"訪問済み: {len(st.session_state.visited)} 軒")
if len(st.session_state.visited) >= 3:
    st.sidebar.success("🎉 特典獲得！おつまみ1品無料")

# メイン画面：店舗一覧
st.subheader("イベント参加店舗一覧")

for shop_id, info in shops.items():
    with st.expander(f"{info['name']} ({info['pos']})"):
        st.write(f"**おすすめ:** {info['menu']}")
        
        # チェックインボタン
        if shop_id in st.session_state.visited:
            st.info("✅ 訪問済み")
        else:
            if st.button(f"{info['name']}にチェックイン", key=shop_id):
                st.session_state.visited.add(shop_id)
                st.success(f"{info['name']} をコンプリート！")
                st.balloons() # お祝いの風船を飛ばす
                st.rerun()

# スタンプカードの視覚化
st.divider()
st.subheader("デジタルスタンプカード")
cols = st.columns(3)
for i in range(3):
    with cols[i]:
        if len(st.session_state.visited) > i:
            st.markdown(f"<div style='text-align:center; font-size:40px;'>🍺</div>", unsafe_allow_html=True)
        else:
            st.markdown(f"<div style='text-align:center; font-size:40px; color:gray;'>⚪</div>", unsafe_allow_html=True)