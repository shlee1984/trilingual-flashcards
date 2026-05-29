import streamlit as st
import random

# 페이지 레이아웃 및 제목 설정 (중앙 집중형 구조)
st.set_page_config(page_title="Trilingual Flashcards 200", page_icon="🎴", layout="centered")

# [2차 최종 패치 완료] 사자 이미지 고유 ID 및 파라미터 안정화 검증 완료
if "original_db" not in st.session_state:
    st.session_state.original_db = [
        # === 1. 동물 (Animals) ===
        ["Animals", "사자", "[SAH-jah]", "Lion", "[LY-uhn]", "León", "[leh-OHN]", "https://images.unsplash.com/photo-1546182990-dffeafbe841d?w=400&auto=format&fit=crop&q=60"],
        ["Animals", "곰", "[gohm]", "Bear", "[bair]", "Oso", "[OH-soh]", "https://images.unsplash.com/photo-1530595467537-0b5996c41f2d?w=400&auto=format&fit=crop&q=60"],
        ["Animals", "강아지", "[gahng-ah-jee]", "Dog", "[dawg]", "Perro", "[PEH-roh]", "https://images.unsplash.com/photo-1543466835-00a7907e9de1?w=400&auto=format&fit=crop&q=60"],
        ["Animals", "고양이", "[goh-yahng-ee]", "Cat", "[kat]", "Gato", "[GAH-toh]", "https://images.unsplash.com/photo-1514888286974-6c03e2ca1dba?w=400&auto=format&fit=crop&q=60"],
        ["Animals", "토끼", "[toh-kee]", "Rabbit", "[RAB-it]", "Conejo", "[coh-NEH-hoh]", "https://images.unsplash.com/photo-1585110396000-c9ffd4e4b308?w=400&auto=format&fit=crop&q=60"],
        ["Animals", "코끼리", "[koh-kee-ree]", "Elephant", "[EL-uh-fuhnt]", "Elefante", "[eh-leh-FAHN-teh]", "https://images.unsplash.com/photo-1557050543-4d5f4e07ef46?w=400&auto=format&fit=crop&q=60"],
        ["Animals", "원숭이", "[wuhn-soong-ee]", "Monkey", "[MUHNG-kee]", "Mono", "[MOH-noh]", "https://images.unsplash.com/photo-1540573133985-87b6da6d54a9?w=400&auto=format&fit=crop&q=60"],
        ["Animals", "새", "[sae]", "Bird", "[burd]", "Pájaro", "[PAH-hah-roh]", "https://images.unsplash.com/photo-1452570053594-1b985d6ea890?w=400&auto=format&fit=crop&q=60"],
        ["Animals", "호랑이", "[hoh-rahng-ee]", "Tiger", "[TY-guer]", "Tigre", "[TEE-greh]", "https://images.unsplash.com/photo-1602491453631-e2a5ad90a131?w=400&auto=format&fit=crop&q=60"],
        ["Animals", "말", "[mahl]", "Horse", "[hawrs]", "Caballo", "[cah-BAH-yoh]", "https://images.unsplash.com/photo-1553284965-83fd3e82fa52?w=400&auto=format&fit=crop&q=60"],
        ["Animals", "돼지", "[dwae-jee]", "Pig", "[pig]", "Cerdo", "[SEHR-doh]", "https://images.unsplash.com/photo-1604848698030-c434ba08ece1?w=400&auto=format&fit=crop&q=60"],
        ["Animals", "소", "[soh]", "Cow", "[kau]", "Vaca", "[BAH-cah]", "https://images.unsplash.com/photo-1570042225831-d98fa7577f1e?w=400&auto=format&fit=crop&q=60"],
        ["Animals", "양", "[yahng]", "Sheep", "[gkeep]", "Oveja", "[oh-BEH-hah]", "https://images.unsplash.com/photo-1484557985045-edf25e08da73?w=400&auto=format&fit=crop&q=60"],
        ["Animals", "오리", "[oh-ree]", "Duck", "[duhk]", "Pato", "[PAH-toh]", "https://images.unsplash.com/photo-1513836279014-a89f7a76ae86?w=400&auto=format&fit=crop&q=60"],
        ["Animals", "닭", "[dahlk]", "Chicken", "[CHIK-in]", "Pollo", "[POH-yoh]", "https://images.unsplash.com/photo-1548550023-2bdb3c5beed7?w=400&auto=format&fit=crop&q=60"],
        ["Animals", "기린", "[ghee-reen]", "Giraffe", "[juh-RAF]", "Girafa", "[hee-RAH-fah]", "https://images.unsplash.com/photo-1547407139-3c911a660559?w=400&auto=format&fit=crop&q=60"],
        ["Animals", "얼룩말", "[uhl-look-mahl]", "Zebra", "[ZEE-bruh]", "Cebra", "[SEH-brah]", "https://images.unsplash.com/photo-1501705388883-4ed8a543392c?w=400&auto=format&fit=crop&q=60"],
        ["Animals", "사슴", "[sah-seum]", "Deer", "[deer]", "Ciervo", "[SYEHR-boh]", "https://images.unsplash.com/photo-1484406566174-9da000fda645?w=400&auto=format&fit=crop&q=60"],
        ["Animals", "펭귄", "[peng-gwin]", "Penguin", "[PENG-gwin]", "Pingüino", "[peen-GWEE-noh]", "https://images.unsplash.com/photo-1517783999520-f068d7431a60?w=400&auto=format&fit=crop&q=60"],
        ["Animals", "여우", "[yuh-oo]", "Fox", "[foks]", "Zorro", "[SOH-roh]", "https://images.unsplash.com/photo-1474511320721-9a536870868f?w=400&auto=format&fit=crop&q=60"],

        # === 2. 과일 & 채소 (Fruits & Veggies) ===
        ["Fruits & Veggies", "사과", "[sah-gwah]", "Apple", "[AP-uhl]", "Manzana", "[mahn-ZAH-nah]", "https://images.unsplash.com/photo-1560806887-1e4cd0b6cbd6?w=400&auto=format&fit=crop&q=60"],
        ["Fruits & Veggies", "바나나", "[bah-nah-nah]", "Banana", "[buh-NAN-uh]", "Plátano", "[PLAH-tah-noh]", "https://images.unsplash.com/photo-1571771894821-ce9b6c11b08e?w=400&auto=format&fit=crop&q=60"],
        ["Fruits & Veggies", "포도", "[poh-doh]", "Grapes", "[greyps]", "Uva", "[OO-bah]", "https://images.unsplash.com/photo-1537640538966-79f369143f8f?w=400&auto=format&fit=crop&q=60"],
        ["Fruits & Veggies", "딸기", "[ttahl-ghee]", "Strawberry", "[STRAW-ber-ee]", "Fresa", "[FREH-sah]", "https://images.unsplash.com/photo-1464965911861-746a04b4bca6?w=400&auto=format&fit=crop&q=60"],
        ["Fruits & Veggies", "오렌지", "[oh-ren-jee]", "Orange", "[AWR-inj]", "Naranja", "[nah-RAHN-hah]", "https://images.unsplash.com/photo-1547514701-42782101795e?w=400&auto=format&fit=crop&q=60"],
        ["Fruits & Veggies", "수박", "[soo-bahk]", "Watermelon", "[WAH-ter-mel-uhn]", "Sandía", "[sahn-DEE-ah]", "https://images.unsplash.com/photo-1587049352846-4a222e784d38?w=400&auto=format&fit=crop&q=60"],
        ["Fruits & Veggies", "복숭아", "[bok-soong-ah]", "Peach", "[peech]", "Durazno", "[doo-RAHS-noh]", "https://images.unsplash.com/photo-1595124253363-c59402f61396?w=400&auto=format&fit=crop&q=60"],
        ["Fruits & Veggies", "파인애플", "[pah-een-ae-peul]", "Pineapple", "[PYN-ap-uhl]", "Piña", "[PEE-nyah]", "https://images.unsplash.com/photo-1550258114-189fa29b32e8?w=400&auto=format&fit=crop&q=60"],
        ["Fruits & Veggies", "멜론", "[mel-lohn]", "Melon", "[MEL-uhn]", "Melón", "[meh-LOHN]", "https://images.unsplash.com/photo-1571771894491-1963388cd150?w=400&auto=format&fit=crop&q=60"],
        ["Fruits & Veggies", "레몬", "[leh-mohn]", "Lemon", "[LEM-uhn]", "Limón", "[lee-MOHN]", "https://images.unsplash.com/photo-1534531173927-aeb928d54385?w=400&auto=format&fit=crop&q=60"],
        ["Fruits & Veggies", "당근", "[dahng-geun]", "Carrot", "[KAR-uht]", "Zanahoria", "[sah-nah-OH-ryah]", "https://images.unsplash.com/photo-1598170845058-32b996a67876?w=400&auto=format&fit=crop&q=60"],
        ["Fruits & Veggies", "감자", "[gahm-jah]", "Potato", "[puh-TEY-toh]", "Papa", "[PAH-pah]", "https://images.unsplash.com/photo-1518977676601-b53f82aba655?w=400&auto=format&fit=crop&q=60"],
        ["Fruits & Veggies", "양파", "[yahng-pah]", "Onion", "[UHN-yuhn]", "Cebolla", "[seh-BOH-yah]", "https://images.unsplash.com/photo-1508747703725-719777637510?w=400&auto=format&fit=crop&q=60"],
        ["Fruits & Veggies", "토마토", "[toh-mah-toh]", "Tomato", "[tuh-MEY-toh]", "Tomate", "[toh-MAH-teh]", "https://images.unsplash.com/photo-1592924357228-91a4daadcfea?w=400&auto=format&fit=crop&q=60"],
        ["Fruits & Veggies", "오이", "[oh-ee]", "Cucumber", "[KYOO-kuhm-ber]", "Pepino", "[peh-PEE-noh]", "https://images.unsplash.com/photo-1449300079323-02e209d9d3a6?w=400&auto=format&fit=crop&q=60"],
        ["Fruits & Veggies", "옥수수", "[ohk-soo-soo]", "Corn", "[kawrn]", "Maíz", "[mah-EES]", "https://images.unsplash.com/photo-1551754655-cd27e38d2076?w=400&auto=format&fit=crop&q=60"],
        ["Fruits & Veggies", "브로콜리", "[beu-roh-cohl-lee]", "Broccoli", "[BROK-uh-lee]", "Brócoli", "[BROH-coh-lee]", "https://images.unsplash.com/photo-1584270354949-c26b0d5b4a0c?w=400&auto=format&fit=crop&q=60"],
        ["Fruits & Veggies", "마늘", "[mah-neul]", "Garlic", "[GAHR-lik]", "Ajo", "[AH-hoh]", "https://images.unsplash.com/photo-1540148426945-6cf22a6b2383?w=400&auto=format&fit=crop&q=60"],
        ["Fruits & Veggies", "호박", "[hoh-bahk]", "Pumpkin", "[PUHMP-kin]", "Calabaza", "[cah-lah-BAH-sah]", "https://images.unsplash.com/photo-1506806732259-39c2d0268443?w=400&auto=format&fit=crop&q=60"],
        ["Fruits & Veggies", "버섯", "[buh-suht]", "Mushroom", "[MUHSH-room]", "Hongo", "[OHN-goh]", "https://images.unsplash.com/photo-1535254973040-607b474cb50d?w=400&auto=format&fit=crop&q=60"],

        # === 3. 식사 & 음료 (Meals & Drinks) ===
        ["Meals & Drinks", "우유", "[oo-yoo]", "Milk", "[milk]", "Leche", "[LEH-cheh]", "https://images.unsplash.com/photo-1563636619-e9143da7973b?w=400&auto=format&fit=crop&q=60"],
        ["Meals & Drinks", "물", "[mool]", "Water", "[WAH-ter]", "Agua", "[AH-gwah]", "https://images.unsplash.com/photo-1548824226-7247d61897fa?w=400&auto=format&fit=crop&q=60"],
        ["Meals & Drinks", "빵", "[pahng]", "Bread", "[bred]", "Pan", "[pahn]", "https://images.unsplash.com/photo-1509440159596-0249088772ff?w=400&auto=format&fit=crop&q=60"],
        ["Meals & Drinks", "달걀", "[dahl-gyahl]", "Egg", "[eg]", "Huevo", "[WEH-boh]", "https://images.unsplash.com/photo-1506976785307-8732e854ad03?w=400&auto=format&fit=crop&q=60"],
        ["Meals & Drinks", "치즈", "[chee-jeu]", "Cheese", "[cheez]", "Queso", "[KEH-soh]", "https://images.unsplash.com/photo-1486297678162-ad2a19b888de?w=400&auto=format&fit=crop&q=60"],
        ["Meals & Drinks", "밥", "[bahp]", "Rice", "[rys]", "Arroz", "[ah-ROHS]", "https://images.unsplash.com/photo-1536304997881-a372c179924b?w=400&auto=format&fit=crop&q=60"],
        ["Meals & Drinks", "고기", "[goh-ghee]", "Meat", "[meet]", "Carne", "[CAHR-neh]", "https://images.unsplash.com/photo-1603048588665-791ca8aea617?w=400&auto=format&fit=crop&q=60"],
        ["Meals & Drinks", "생선", "[saeng-suhn]", "Fish", "[fish]", "Pescado", "[pehs-CAH-doh]", "https://images.unsplash.com/photo-1519708227418-c8fd9a32b7a2?w=400&auto=format&fit=crop&q=60"],
        ["Meals & Drinks", "국수", "[gook-soo]", "Noodles", "[NOO-duhlz]", "Fideos", "[fee-DEH-ohs]", "https://images.unsplash.com/photo-1569718212165-3a8278d5f624?w=400&auto=format&fit=crop&q=60"],
        ["Meals & Drinks", "스프", "[seu-peu]", "Soup", "[soop]", "Sopa", "[SOH-pah]", "https://images.unsplash.com/photo-1547592165-e1d17fed6005?w=400&auto=format&fit=crop&q=60"],
        ["Meals & Drinks", "주스", "[joo-seu]", "Juice", "[joos]", "Jugo", "[HOO-goh]", "https://images.unsplash.com/photo-1600271886742-f049cd451bba?w=400&auto=format&fit=crop&q=60"],
        ["Meals & Drinks", "버터", "[buh-tuh]", "Butter", "[BUHT-er]", "Mantequilla", "[mahn-teh-KEE-yah]", "https://images.unsplash.com/photo-1589985270826-4b7bb135bc9d?w=400&auto=format&fit=crop&q=60"],
        ["Meals & Drinks", "요거트", "[yoh-guh-teu]", "Yogurt", "[YOH-gert]", "Yogur", "[yoh-GOOR]", "https://images.unsplash.com/photo-1488477181946-6428a0291777?w=400&auto=format&fit=crop&q=60"],
        ["Meals & Drinks", "소금", "[soh-geum]", "Salt", "[sawlt]", "Sal", "[sahl]", "https://images.unsplash.com/photo-1518110168444-572753120cb9?w=400&auto=format&fit=crop&q=60"],
        ["Meals & Drinks", "설탕", "[suhl-tahng]", "Sugar", "[SHUG-er]", "Azúcar", "[ah-SOO-cahr]", "https://images.unsplash.com/photo-1581447101795-78e412e245a4?w=400&auto=format&fit=crop&q=60"],
        ["Meals & Drinks", "꿀", "[kkool]", "Honey", "[HUHN-ee]", "Miel", "[myehl]", "https://images.unsplash.com/photo-1587049352851-8d4e89134292?w=400&auto=format&fit=crop&q=60"],
        ["Meals & Drinks", "과자", "[gwah-jah]", "Cookies", "[KUK-eez]", "Galletas", "[gah-YEH-tahs]", "https://images.unsplash.com/photo-1558961309-dbdf71799f1a?w=400&auto=format&fit=crop&q=60"],
        ["Meals & Drinks", "케이크", "[key-ee-keu]", "Cake", "[keyk]", "Pastel", "[pahs-TEL]", "https://images.unsplash.com/photo-1578985545062-69928b1d9587?w=400&auto=format&fit=crop&q=60"],
        ["Meals & Drinks", "아이스크림", "[ah-ee-seu-keu-reem]", "Ice Cream", "[AYS-kreem]", "Helado", "[eh-LAH-doh]", "https://images.unsplash.com/photo-1501443762994-82bd5dace89a?w=400&auto=format&fit=crop&q=60"],
        ["Meals & Drinks", "초콜릿", "[choh-cohl-leet]", "Chocolate", "[CHAWK-leet]", "Chocolate", "[choh-coh-LAH-teh]", "https://images.unsplash.com/photo-1511381939415-e44015466834?w=400&auto=format&fit=crop&q=60"],

        # === 4. 신체 (Body) ===
        ["Body", "눈", "[noon]", "Eye", "[ay]", "Ojo", "[OH-hoh]", "https://images.unsplash.com/photo-1544642899-f0d6e5f6ed6f?w=400&auto=format&fit=crop&q=60"],
        ["Body", "코", "[koh]", "Nose", "[nohz]", "Nariz", "[nah-REES]", "https://images.unsplash.com/photo-1567117015570-5b72e505bfdf?w=400&auto=format&fit=crop&q=60"],
        ["Body", "입", "[eep]", "Mouth", "[mauth]", "Boca", "[BOH-cah]", "https://images.unsplash.com/photo-1595433707802-6b2626ef1c91?w=400&auto=format&fit=crop&q=60"],
        ["Body", "귀", "[gwee]", "Ear", "[eer]", "Oreja", "[oh-REH-hah]", "https://images.unsplash.com/photo-1590246814883-57c511e76503?w=400&auto=format&fit=crop&q=60"],
        ["Body", "손", "[sohn]", "Hand", "[hand]", "Mano", "[MAH-noh]", "https://images.unsplash.com/photo-1537151608828-ea2b117b6281?w=400&auto=format&fit=crop&q=60"],
        ["Body", "발", "[bahl]", "Foot", "[fut]", "Pie", "[pyeh]", "https://images.unsplash.com/photo-1519415510236-8a5d25126215?w=400&auto=format&fit=crop&q=60"],
        ["Body", "머리", "[muh-ree]", "Head", "[hed]", "Cabeza", "[cah-BEH-sah]", "https://images.unsplash.com/photo-1522075469751-3a6694fb2f61?w=400&auto=format&fit=crop&q=60"],
        ["Body", "얼굴", "[uhl-gool]", "Face", "[feys]", "Cara", "[CAH-rah]", "https://images.unsplash.com/photo-1534528741775-53994a69daeb?w=400&auto=format&fit=crop&q=60"],
        ["Body", "목", "[mok]", "Neck", "[nek]", "Cuello", "[KWEH-yoh]", "https://images.unsplash.com/photo-1542382156909-9ae37b3f56fd?w=400&auto=format&fit=crop&q=60"],
        ["Body", "어깨", "[uh-kkae]", "Shoulder", "[SHOHL-der]", "Hombro", "[OHM-broh]", "https://images.unsplash.com/photo-1512412046876-f386342eddb3?w=400&auto=format&fit=crop&q=60"],
        ["Body", "팔", "[pahl]", "Arm", "[ahrm]", "Brazo", "[BRAH-soh]", "https://images.unsplash.com/photo-1583454110551-21f2fa2afe61?w=400&auto=format&fit=crop&q=60"],
        ["Body", "다리", "[dah-ree]", "Leg", "[leg]", "Pierna", "[PYEHR-nah]", "https://images.unsplash.com/photo-1528659101416-8321bc699b00?w=400&auto=format&fit=crop&q=60"],
        ["Body", "무릎", "[moo-reuph]", "Knee", "[nee]", "Rodilla", "[roh-DEE-yah]", "https://images.unsplash.com/photo-1552156426-38cb4699564c?w=400&auto=format&fit=crop&q=60"],
        ["Body", "손가락", "[sohn-gah-rahk]", "Finger", "[FING-guer]", "Dedo", "[DEH-doh]", "https://images.unsplash.com/photo-1618677603286-0ec5629f74a0?w=400&auto=format&fit=crop&q=60"],
        ["Body", "발가락", "[bahl-gah-rahk]", "Toe", "[toh]", "Dedo del pie", "[DEH-doh del pyeh]", "https://images.unsplash.com/photo-1562619425-c307bb8324bf?w=400&auto=format&fit=crop&q=60"],
        ["Body", "치아", "[chee-ah]", "Tooth", "[tooth]", "Diente", "[DYEHN-teh]", "https://images.unsplash.com/photo-1588776814546-1ffcf47267a5?w=400&auto=format&fit=crop&q=60"],
        ["Body", "혀", "[hyuh]", "Tongue", "[tuhng]", "Lengua", "[LEN-gwah]", "https://images.unsplash.com/photo-1533038590840-1cde6e66b262?w=400&auto=format&fit=crop&q=60"],
        ["Body", "심장", "[sheem-jahng]", "Heart", "[hahrt]", "Corazón", "[coh-rah-SOHN]", "https://images.unsplash.com/photo-1516370873344-fb7c61054fa9?w=400&auto=format&fit=crop&q=60"],
        ["Body", "뼈", "[ppyuh]", "Bone", "[bohn]", "Hueso", "[WEH-soh]", "https://images.unsplash.com/photo-1507608869274-d3177c8bb4c7?w=400&auto=format&fit=crop&q=60"],
        ["Body", "피부", "[pee-boo]", "Skin", "[skeen]", "Piel", "[pyehl]", "https://images.unsplash.com/photo-1556228720-195a672e8a03?w=400&auto=format&fit=crop&q=60"],

        # === 5. 자연 & 날씨 (Nature & Weather) ===
        ["Nature & Weather", "해", "[hae]", "Sun", "[suhn]", "Sol", "[sohl]", "https://images.unsplash.com/photo-1504386106331-3e4e7174224b?w=400&auto=format&fit=crop&q=60"],
        ["Nature & Weather", "달", "[dahl]", "Moon", "[moon]", "Luna", "[LOO-nah]", "https://images.unsplash.com/photo-1532693322450-2cb5c511067d?w=400&auto=format&fit=crop&q=60"],
        ["Nature & Weather", "별", "[byuhl]", "Star", "[stahr]", "Estrella", "[ehs-TREH-yah]", "https://images.unsplash.com/photo-1506318137071-a8e063b4bec0?w=400&auto=format&fit=crop&q=60"],
        ["Nature & Weather", "구름", "[goo-reum]", "Cloud", "[klaud]", "Nube", "[NOO-beh]", "https://images.unsplash.com/photo-1534088568595-a066f410bcda?w=400&auto=format&fit=crop&q=60"],
        ["Nature & Weather", "비", "[bee]", "Rain", "[reyn]", "Lluvia", "[YOO-byah]", "https://images.unsplash.com/photo-1534274988757-a28bf1a57c17?w=400&auto=format&fit=crop&q=60"],
        ["Nature & Weather", "눈", "[noon]", "Snow", "[snoh]", "Nieve", "[NYEH-beh]", "https://images.unsplash.com/photo-1518242008880-ca5e7f4abd8c?w=400&auto=format&fit=crop&q=60"],
        ["Nature & Weather", "나무", "[nah-moo]", "Tree", "[tree]", "Árbol", "[AHR-bohl]", "https://images.unsplash.com/photo-1502082553048-f009c37129b9?w=400&auto=format&fit=crop&q=60"],
        ["Nature & Weather", "꽃", "[chot]", "Flower", "[FLOU-er]", "Flor", "[flohr]", "https://images.unsplash.com/photo-1526047932273-341f2a7631f9?w=400&auto=format&fit=crop&q=60"],
        ["Nature & Weather", "하늘", "[hah-neul]", "Sky", "[skay]", "Cielo", "[SYEH-loh]", "https://images.unsplash.com/photo-1513002749550-c59d786b8e6c?w=400&auto=format&fit=crop&q=60"],
        ["Nature & Weather", "바람", "[bah-rahm]", "Wind", "[wind]", "Viento", "[BYEN-toh]", "https://images.unsplash.com/photo-1508600846147-227c442a35a6?w=400&auto=format&fit=crop&q=60"],
        ["Nature & Weather", "무지개", "[moo-jee-gae]", "Rainbow", "[REYN-boh]", "Arcoíris", "[ahr-coh-EE-rees]", "https://images.unsplash.com/photo-1517148818476-7d87d0a77e4f?w=400&auto=format&fit=crop&q=60"],
        ["Nature & Weather", "바다", "[bah-dah]", "Sea", "[see]", "Mar", "[mahr]", "https://images.unsplash.com/photo-1507525428034-b723cf961d3e?w=400&auto=format&fit=crop&q=60"],
        ["Nature & Weather", "산", "[sahn]", "Mountain", "[MOUN-tihn]", "Montaña", "[mohn-TAH-nyah]", "https://images.unsplash.com/photo-1464822759023-fed622ff2c3b?w=400&auto=format&fit=crop&q=60"],
        ["Nature & Weather", "강", "[gahng]", "River", "[RIV-er]", "Río", "[REE-oh]", "https://images.unsplash.com/photo-1455587734955-081b220748d2?w=400&auto=format&fit=crop&q=60"],
        ["Nature & Weather", "돌", "[dohl]", "Stone", "[stohn]", "Piedra", "[PYEH-drah]", "https://images.unsplash.com/photo-1525857597365-5f6dbff2e36e?w=400&auto=format&fit=crop&q=60"],
        ["Nature & Weather", "흙", "[heulk]", "Soil", "[soyl]", "Tierra", "[TYEH-rah]", "https://images.unsplash.com/photo-1464241353293-0f17fa13c591?w=400&auto=format&fit=crop&q=60"],
        ["Nature & Weather", "숲", "[soop]", "Forest", "[FAWR-ist]", "Bosque", "[BOHS-keh]", "https://images.unsplash.com/photo-1441974231531-c6227db76b6e?w=400&auto=format&fit=crop&q=60"],
        ["Nature & Weather", "풀", "[pool]", "Grass", "[gras]", "Hierba", "[YEHR-bah]", "https://images.unsplash.com/photo-1533460004989-cef01064af7e?w=400&auto=format&fit=crop&q=60"],
        ["Nature & Weather", "잎사귀", "[eep-sah-gwee]", "Leaf", "[leef]", "Hoja", "[OH-hah]", "https://images.unsplash.com/photo-1501004318641-b39e6451bec6?w=400&auto=format&fit=crop&q=60"],
        ["Nature & Weather", "번개", "[buhn-gae]", "Lightning", "[LYT-ning]", "Rayo", "[RAH-yoh]", "https://images.unsplash.com/photo-1472141521881-95d0e87e2e39?w=400&auto=format&fit=crop&q=60"],

        # === 6. 의류 & 소지품 (Clothing & Items) ===
        ["Clothing & Items", "옷", "[oht]", "Clothes", "[klohz]", "Ropa", "[ROH-pah]", "https://images.unsplash.com/photo-1489987707025-afc232f7ea0f?w=400&auto=format&fit=crop&q=60"],
        ["Clothing & Items", "신발", "[sheen-bahl]", "Shoes", "[shooz]", "Zapatos", "[sah-PAH-tohs]", "https://images.unsplash.com/photo-1542291026-7eec264c27ff?w=400&auto=format&fit=crop&q=60"],
        ["Clothing & Items", "모자", "[moh-jah]", "Hat", "[hat]", "Sombrero", "[sohm-BREH-roh]", "https://images.unsplash.com/photo-1533055640609-24b498dfd74c?w=400&auto=format&fit=crop&q=60"],
        ["Clothing & Items", "양말", "[yahng-mahl]", "Socks", "[soks]", "Calcetines", "[cahl-seh-TEE-nehs]", "https://images.unsplash.com/photo-1582966772680-860e372bb558?w=400&auto=format&fit=crop&q=60"],
        ["Clothing & Items", "바지", "[bah-jee]", "Pants", "[pants]", "Pantalones", "[pahn-tah-LOH-nehs]", "https://images.unsplash.com/photo-1542272604-787c3835535d?w=400&auto=format&fit=crop&q=60"],
        ["Clothing & Items", "티셔츠", "[tee-shuh-cheu]", "T-shirt", "[TEE-shurt]", "Camiseta", "[cah-mee-SEH-tah]", "https://images.unsplash.com/photo-1521572267360-ee0c2909d518?w=400&auto=format&fit=crop&q=60"],
        ["Clothing & Items", "치마", "[chee-mah]", "Skirt", "[skurt]", "Falda", "[FAHL-dah]", "https://images.unsplash.com/photo-1583496661160-fb5886a0aaaa?w=400&auto=format&fit=crop&q=60"],
        ["Clothing & Items", "안경", "[ahn-gyung]", "Glasses", "[GLAS-iz]", "Gafas", "[GAH-fahs]", "https://images.unsplash.com/photo-1511499767150-a48a237f0083?w=400&auto=format&fit=crop&q=60"],
        ["Clothing & Items", "가방", "[gah-bahng]", "Bag", "[bag]", "Bolsa", "[BOHL-sah]", "https://images.unsplash.com/photo-1522335789203-aabd1fc54bc9?w=400&auto=format&fit=crop&q=60"],
        ["Clothing & Items", "우산", "[oo-sahn]", "Umbrella", "[uhm-BREL-uh]", "Paraguas", "[pah-RAH-gwahs]", "https://images.unsplash.com/photo-1527489377706-5bf97e608852?w=400&auto=format&fit=crop&q=60"],
        ["Clothing & Items", "시계", "[shee-gye]", "Watch", "[woch]", "Reloj", "[reh-LOHH]", "https://images.unsplash.com/photo-1522312346375-d1a52e2b99b3?w=400&auto=format&fit=crop&q=60"],
        ["Clothing & Items", "지갑", "[jee-gahp]", "Wallet", "[WAHL-it]", "Cartera", "[cahr-TEH-rah]", "https://images.unsplash.com/photo-1627123424574-724758594e93?w=400&auto=format&fit=crop&q=60"],
        ["Clothing & Items", "장갑", "[jahng-gahp]", "Gloves", "[gluhvz]", "Guantes", "[GWAHN-tehs]", "https://images.unsplash.com/photo-1542544584-fa5f37750ee8?w=400&auto=format&fit=crop&q=60"],
        ["Clothing & Items", "외투", "[wae-too]", "Coat", "[koht]", "Abrigo", "[ah-BREE-goh]", "https://images.unsplash.com/photo-1539571696357-5a69c17a67c6?w=400&auto=format&fit=crop&q=60"],
        ["Clothing & Items", "목도리", "[mok-doh-ree]", "Scarf", "[skahrf]", "Bufanda", "[boo-FAHN-dah]", "https://images.unsplash.com/photo-1520903074183-f3154e448218?w=400&auto=format&fit=crop&q=60"],
        ["Clothing & Items", "벨트", "[bel-teu]", "Belt", "[belt]", "Cinturón", "[seen-too-ROHN]", "https://images.unsplash.com/photo-1614162692292-7ac56d7f7f1e?w=400&auto=format&fit=crop&q=60"],
        ["Clothing & Items", "반지", "[bahn-jee]", "Ring", "[ring]", "Anillo", "[ah-NEE-yoh]", "https://images.unsplash.com/photo-1605100804763-247f67b3557e?w=400&auto=format&fit=crop&q=60"],
        ["Clothing & Items", "목걸이", "[mok-guhl-ee]", "Necklace", "[NEK-lis]", "Collar", "[coh-YAHR]", "https://images.unsplash.com/photo-1599643478518-a784e5dc4c8f?w=400&auto=format&fit=crop&q=60"],
        ["Clothing & Items", "열쇠", "[yuhl-sweh]", "Key", "[kee]", "Llave", "[YAH-beh]", "https://images.unsplash.com/photo-1582139329536-e7284fece509?w=400&auto=format&fit=crop&q=60"],
        ["Clothing & Items", "수건", "[soo-guhn]", "Towel", "[TAU-uhl]", "Toalla", "[toh-AH-yah]", "https://images.unsplash.com/photo-1563453392-4035008ee435?w=400&auto=format&fit=crop&q=60"],

        # === 7. 가구 & 주방 (Furniture & Kitchen) ===
        ["Furniture & Kitchen", "집", "[jeep]", "House", "[haus]", "Casa", "[CAH-sah]", "https://images.unsplash.com/photo-1570129477492-45c003edd2be?w=400&auto=format&fit=crop&q=60"],
        ["Furniture & Kitchen", "침대", "[cheem-dae]", "Bed", "[bed]", "Cama", "[CAH-mah]", "https://images.unsplash.com/photo-1505693416388-ac5ce068fe85?w=400&auto=format&fit=crop&q=60"],
        ["Furniture & Kitchen", "의자", "[ui-jah]", "Chair", "[chair]", "Silla", "[SEE-yah]", "https://images.unsplash.com/photo-1567538096630-e0c55bd6374c?w=400&auto=format&fit=crop&q=60"],
        ["Furniture & Kitchen", "문", "[moon]", "Door", "[dawr]", "Puerta", "[PWER-tah]", "https://images.unsplash.com/photo-1486406146926-c627a92ad1ab?w=400&auto=format&fit=crop&q=60"],
        ["Furniture & Kitchen", "창문", "[chahng-moon]", "Window", "[WIN-doh]", "Ventana", "[ben-TAH-nah]", "https://images.unsplash.com/photo-1509641498745-13c26df1ae87?w=400&auto=format&fit=crop&q=60"],
        ["Furniture & Kitchen", "거울", "[guh-ool]", "Mirror", "[MIR-er]", "Espejo", "[ehs-PEH-hoh]", "https://images.unsplash.com/photo-1618220179428-22790b461013?w=400&auto=format&fit=crop&q=60"],
        ["Furniture & Kitchen", "탁자", "[tahk-jah]", "Table", "[TEY-buhl]", "Mesa", "[MEH-sah]", "https://images.unsplash.com/photo-1577140917170-285929fb55b7?w=400&auto=format&fit=crop&q=60"],
        ["Furniture & Kitchen", "소파", "[soh-pah]", "Sofa", "[SOH-fuh]", "Sofá", "[soh-FAH]", "https://images.unsplash.com/photo-1555041469-a586c61ea9bc?w=400&auto=format&fit=crop&q=60"],
        ["Furniture & Kitchen", "시계", "[shee-gye]", "Clock", "[klok]", "Reloj", "[reh-LOHH]", "https://images.unsplash.com/photo-1563861826100-9cb868fdbe1c?w=400&auto=format&fit=crop&q=60"],
        ["Furniture & Kitchen", "컵", "[kuhp]", "Cup", "[kuhp]", "Taza", "[TAH-sah]", "https://images.unsplash.com/photo-1517256064527-09c53b2d0c6f?w=400&auto=format&fit=crop&q=60"],
        ["Furniture & Kitchen", "접시", "[juhp-shee]", "Plate", "[pleyt]", "Plato", "[PLAH-toh]", "https://images.unsplash.com/photo-1576092768241-dec231879fc3?w=400&auto=format&fit=crop&q=60"],
        ["Furniture & Kitchen", "스푼", "[seu-poon]", "Spoon", "[spoon]", "Cuchara", "[coo-CHAH-rah]", "https://images.unsplash.com/photo-1594911774802-8822a707cbb3?w=400&auto=format&fit=crop&q=60"],
        ["Furniture & Kitchen", "포크", "[poh-keu]", "Fork", "[fawrk]", "Tenedor", "[teh-neh-DOHR]", "https://images.unsplash.com/photo-1551326844-33a828e8211b?w=400&auto=format&fit=crop&q=60"],
        ["Furniture & Kitchen", "칼", "[kahl]", "Knife", "[nayf]", "Cuchillo", "[coo-CHEE-yoh]", "https://images.unsplash.com/photo-1594911574163-dc42e0326db7?w=400&auto=format&fit=crop&q=60"],
        ["Furniture & Kitchen", "냉장고", "[naeng-jahng-goh]", "Refrigerator", "[ri-FRIJ-uh-rey-ter]", "Refrigerador", "[reh-free-heh-rah-DOHR]", "https://images.unsplash.com/photo-1571175432244-5f025856b462?w=400&auto=format&fit=crop&q=60"],
        ["Furniture & Kitchen", "베개", "[beh-gae]", "Pillow", "[PIL-oh]", "Almohada", "[ahl-moh-AH-dah]", "https://images.unsplash.com/photo-1584100936595-c0654b55a2e2?w=400&auto=format&fit=crop&q=60"],
        ["Furniture & Kitchen", "이불", "[ee-bool]", "Blanket", "[BLANG-kit]", "Manta", "[MAHN-tah]", "https://images.unsplash.com/photo-1583847268964-b28dc8f51f92?w=400&auto=format&fit=crop&q=60"],
        ["Furniture & Kitchen", "쓰레기통", "[sseu-reh-ghee-tong]", "Trash can", "[trash kan]", "Basurero", "[bah-soo-REH-roh]", "https://images.unsplash.com/photo-1526367790999-0150786686a2?w=400&auto=format&fit=crop&q=60"],
        ["Furniture & Kitchen", "화분", "[wah-boon]", "Plant pot", "[plant pot]", "Maceta", "[mah-SEH-tah]", "https://images.unsplash.com/photo-1485955900006-10f4d324d411?w=400&auto=format&fit=crop&q=60"],
        ["Furniture & Kitchen", "전등", "[juhn-deung]", "Lamp", "[lamp]", "Lámpara", "[LAHM-pah-rah]", "https://images.unsplash.com/photo-1507473885765-e6ed057f782c?w=400&auto=format&fit=crop&q=60"],

        # === 8. 탈것 & 교통 (Vehicles & Traffic) ===
        ["Vehicles & Traffic", "자동차", "[jah-dong-chah]", "Car", "[kahr]", "Carro", "[KAH-roh]", "https://images.unsplash.com/photo-1533473359331-0135ef1b58bf?w=400&auto=format&fit=crop&q=60"],
        ["Vehicles & Traffic", "자전거", "[jah-juhn-guh]", "Bicycle", "[BY-si-kuhl]", "Bicicleta", "[bee-see-KLEH-tah]", "https://images.unsplash.com/photo-1485965120184-e220f721d03e?w=400&auto=format&fit=crop&q=60"],
        ["Vehicles & Traffic", "버스", "[buh-seu]", "Bus", "[buhs]", "Autobús", "[au-toh-BOOS]", "https://images.unsplash.com/photo-1544620347-c4fd4a3d5957?w=400&auto=format&fit=crop&q=60"],
        ["Vehicles & Traffic", "기차", "[ghee-chah]", "Train", "[treyn]", "Tren", "[tren]", "https://images.unsplash.com/photo-1474487548417-781cb71495f3?w=400&auto=format&fit=crop&q=60"],
        ["Vehicles & Traffic", "비행기", "[bee-haeng-ghee]", "Airplane", "[AIR-pleyn]", "Avión", "[ah-BYOHN]", "https://images.unsplash.com/photo-1436491865332-7a61a109cc05?w=400&auto=format&fit=crop&q=60"],
        ["Vehicles & Traffic", "배", "[bae]", "Ship", "[ship]", "Barco", "[BAHR-coh]", "https://images.unsplash.com/photo-1494412519320-aa613dfb7738?w=400&auto=format&fit=crop&q=60"],
        ["Vehicles & Traffic", "트럭", "[teu-ruhk]", "Truck", "[truhk]", "Camión", "[cah-MYOHN]", "https://images.unsplash.com/photo-1516576880316-1704d3e1d882?w=400&auto=format&fit=crop&q=60"],
        ["Vehicles & Traffic", "오토바이", "[oh-toh-bah-ee]", "Motorcycle", "[MOH-ter-sy-kuhl]", "Motocicleta", "[moh-toh-see-KLEH-tah]", "https://images.unsplash.com/photo-1558981806-ec527fa84c39?w=400&auto=format&fit=crop&q=60"],
        ["Vehicles & Traffic", "택시", "[taek-shee]", "Taxi", "[TAK-see]", "Taxi", "[TAHK-see]", "https://images.unsplash.com/photo-1492664738988-d9cf27d1a447?w=400&auto=format&fit=crop&q=60"],
        ["Vehicles & Traffic", "지하철", "[jee-hah-chuhl]", "Subway", "[SUHB-wey]", "Metro", "[MEH-troh]", "https://images.unsplash.com/photo-1519626146235-e51852467d31?w=400&auto=format&fit=crop&q=60"],
        ["Vehicles & Traffic", "헬리콥터", "[hel-lee-cohp-tuh]", "Helicopter", "[HEL-uh-kop-ter]", "Helicóptero", "[eh-lee-COHP-teh-roh]", "https://images.unsplash.com/photo-1559139225-421502fb7cdd?w=400&auto=format&fit=crop&q=60"],
        ["Vehicles & Traffic", "소방차", "[soh-bahng-chah]", "Fire truck", "[fayr truhk]", "Camión de bomberos", "[cah-MYOHN de bohm-BEH-rohs]", "https://images.unsplash.com/photo-1533745848184-3db07256e163?w=400&auto=format&fit=crop&q=60"],
        ["Vehicles & Traffic", "경찰차", "[gyung-chahl-chah]", "Police car", "[puh-LEES kahr]", "Patrulla", "[pah-TROO-yah]", "https://images.unsplash.com/photo-1566908829749-db37f6dff430?w=400&auto=format&fit=crop&q=60"],
        ["Vehicles & Traffic", "구급차", "[goo-geup-chah]", "Ambulance", "[AM-byu-luhns]", "Ambulancia", "[ahm-boo-LAHN-syah]", "https://images.unsplash.com/photo-1587350846868-232f6b8b0e88?w=400&auto=format&fit=crop&q=60"],
        ["Vehicles & Traffic", "로켓", "[roh-ket]", "Rocket", "[ROK-it]", "Cohete", "[coh-EH-teh]", "https://images.unsplash.com/photo-1541185933-ef5d8ed016c2?w=400&auto=format&fit=crop&q=60"],
        ["Vehicles & Traffic", "바퀴", "[bah-kwee]", "Wheel", "[weel]", "Rueda", "[RWEH-dah]", "https://images.unsplash.com/photo-1486006920555-c77dce18193b?w=400&auto=format&fit=crop&q=60"],
        ["Vehicles & Traffic", "정류장", "[juhng-ryoo-jahng]", "Bus stop", "[buhs stop]", "Parada de autobús", "[pah-RAH-dah de au-toh-BOOS]", "https://images.unsplash.com/photo-1517649763962-0c623066013b?w=400&auto=format&fit=crop&q=60"],
        ["Vehicles & Traffic", "신호등", "[sheen-hoh-deung]", "Traffic light", "[TRAF-ik lyt]", "Semáforo", "[seh-MAH-foh-roh]", "https://images.unsplash.com/photo-1510935565319-58b1df71569d?w=400&auto=format&fit=crop&q=60"],
        ["Vehicles & Traffic", "길", "[gheel]", "Road", "[rohd]", "Camino", "[cah-MEE-noh]", "https://images.unsplash.com/photo-1470240731273-7821a6eeb6bd?w=400&auto=format&fit=crop&q=60"],
        ["Vehicles & Traffic", "주차장", "[joo-chah-jahng]", "Parking lot", "[PAHR-king lot]", "Estacionamiento", "[ehs-tah-syoh-nah-MYEN-toh]", "https://images.unsplash.com/photo-1506521788723-a3b126dca438?w=400&auto=format&fit=crop&q=60"],

        # === 9. 학용품 & 장난감 (School & Toys) ===
        ["School & Toys", "책", "[chaek]", "Book", "[buk]", "Libro", "[LEE-broh]", "https://images.unsplash.com/photo-1544716278-ca5e3f4abd8c?w=400&auto=format&fit=crop&q=60"],
        ["School & Toys", "공", "[gong]", "Ball", "[bawl]", "Pelota", "[peh-LOH-tah]", "https://images.unsplash.com/photo-1516731415730-0c607149933a?w=400&auto=format&fit=crop&q=60"],
        ["School & Toys", "인형", "[een-hyung]", "Doll", "[dohl]", "Muñeca", "[moon-YEH-cah]", "https://images.unsplash.com/photo-1559251606-c623743a6d76?w=400&auto=format&fit=crop&q=60"],
        ["School & Toys", "연필", "[yuhn-peel]", "Pencil", "[PEN-suhl]", "Lápiz", "[LAH-pees]", "https://images.unsplash.com/photo-1519750783826-e2420f4c687c?w=400&auto=format&fit=crop&q=60"],
        ["School & Toys", "종이", "[joh-ee]", "Paper", "[PEY-per]", "Papel", "[pah-PEL]", "https://images.unsplash.com/photo-1586075010923-2dd4570fb338?w=400&auto=format&fit=crop&q=60"],
        ["School & Toys", "가위", "[gah-wee]", "Scissors", "[SIZ-erz]", "Tijeras", "[tee-HEH-rahs]", "https://images.unsplash.com/photo-1503792501406-2c40da09e1e2?w=400&auto=format&fit=crop&q=60"],
        ["School & Toys", "지우개", "[jee-oo-gae]", "Eraser", "[i-REY-ser]", "Goma", "[GOH-mah]", "https://images.unsplash.com/photo-1586281380117-5a60ae20101a?w=400&auto=format&fit=crop&q=60"],
        ["School & Toys", "크레파스", "[keu-reh-pah-seu]", "Crayons", "[REY-ohnz]", "Crayones", "[crah-YOH-nehs]", "https://images.unsplash.com/photo-1513364776144-60967b0f800f?w=400&auto=format&fit=crop&q=60"],
        ["School & Toys", "필통", "[peel-tong]", "Pencil case", "[PEN-suhl keys]", "Estuche", "[ehs-TOO-cheh]", "https://images.unsplash.com/photo-1546410531-bb4caa6b424d?w=400&auto=format&fit=crop&q=60"],
        ["School & Toys", "공책", "[gong-chaek]", "Notebook", "[NOHT-buk]", "Cuaderno", "[kwah-DEHR-noh]", "https://images.unsplash.com/photo-1531346878377-a5be20888e57?w=400&auto=format&fit=crop&q=60"],
        ["School & Toys", "자", "[jah]", "Ruler", "[ROO-ler]", "Regla", "[REH-glah]", "https://images.unsplash.com/photo-1601987077677-5346c0c57d3f?w=400&auto=format&fit=crop&q=60"],
        ["School & Toys", "풀", "[pool]", "Glue", "[gloo]", "Pegamento", "[peh-gah-MEN-toh]", "https://images.unsplash.com/photo-1532634922-8fe0b757fb13?w=400&auto=format&fit=crop&q=60"],
        ["School & Toys", "가방", "[gah-bahng]", "Backpack", "[BAK-pak]", "Mochila", "[moh-CHEE-lah]", "https://images.unsplash.com/photo-1553062407-98eeb64c6a62?w=400&auto=format&fit=crop&q=60"],
        ["School & Toys", "블록", "[beul-lohk]", "Blocks", "[bloks]", "Bloques", "[BLOH-kehs]", "https://images.unsplash.com/photo-1587654780291-39c9404d746b?w=400&auto=format&fit=crop&q=60"],
        ["School & Toys", "기차장난감", "[ghee-chah-jang-nan-gam]", "Toy train", "[toy treyn]", "Tren de juguete", "[tren de hoo-GEH-teh]", "https://images.unsplash.com/photo-1531325670947-2c01f8622d67?w=400&auto=format&fit=crop&q=60"],
        ["School & Toys", "로봇", "[roh-boht]", "Robot", "[ROH-bot]", "Robot", "[roh-BOHHT]", "https://images.unsplash.com/photo-1485827404703-89b55fcc595e?w=400&auto=format&fit=crop&q=60"],
        ["School & Toys", "퍼즐", "[puh-jeul]", "Puzzle", "[PUHZ-uhl]", "Rompecabezas", "[rohm-peh-cah-BEH-sahs]", "https://images.unsplash.com/photo-1581447101795-78e412e245a4?w=400&auto=format&fit=crop&q=60"],
        ["School & Toys", "풍선", "[poong-suhn]", "Balloon", "[buh-LOON]", "Globo", "[GLOH-boh]", "https://images.unsplash.com/photo-1530103862676-de8c9debad1d?w=400&auto=format&fit=crop&q=60"],
        ["School & Toys", "스케치북", "[seu-key-chee-buk]", "Sketchbook", "[SKECH-buk]", "Bloc de dibujo", "[bloc de dee-BOO-hoh]", "https://images.unsplash.com/photo-1513364776144-60967b0f800f?w=400&auto=format&fit=crop&q=60"],
        ["School & Toys", "실로폰", "[sheel-loh-pohn]", "Xylophone", "[ZY-luh-fohn]", "Xilófono", "[see-LOH-foh-noh]", "https://images.unsplash.com/photo-1590080875515-8a3a8dc5735e?w=400&auto=format&fit=crop&q=60"],

        # === 10. 장소 & 건물 (Places & Buildings) ===
        ["Places & Buildings", "학교", "[hahk-gyoh]", "School", "[skool]", "Escuela", "[ehs-KWEH-lah]", "https://images.unsplash.com/photo-1541339907198-e08756dedf3f?w=400&auto=format&fit=crop&q=60"],
        ["Places & Buildings", "공원", "[gong-wuhn]", "Park", "[pahrk]", "Parque", "[PAHR-keh]", "https://images.unsplash.com/photo-1519331379826-f10be5486c6f?w=400&auto=format&fit=crop&q=60"],
        ["Places & Buildings", "방", "[bahng]", "Room", "[room]", "Habitación", "[ah-bee-tah-SYOHN]", "https://images.unsplash.com/photo-1616594039964-ae9021a400a0?w=400&auto=format&fit=crop&q=60"],
        ["Places & Buildings", "병원", "[byung-wuhn]", "Hospital", "[HOS-pi-tuhl]", "Hospital", "[ohs-pee-TAHL]", "https://images.unsplash.com/photo-1586773860418-d37222d8fce3?w=400&auto=format&fit=crop&q=60"],
        ["Places & Buildings", "마트", "[mah-teu]", "Market", "[MAHR-kit]", "Mercado", "[mehr-CAH-doh]", "https://images.unsplash.com/photo-1542838132-92c53300491e?w=400&auto=format&fit=crop&q=60"],
        ["Places & Buildings", "도서관", "[doh-suh-gwan]", "Library", "[LY-brer-ee]", "Biblioteca", "[bee-bleeo-TEH-cah]", "https://images.unsplash.com/photo-1507842217343-583bb7270b66?w=400&auto=format&fit=crop&q=60"],
        ["Places & Buildings", "동물원", "[dong-mool-wuhn]", "Zoo", "[zoo]", "Zoológico", "[soh-OH-loh-hee-coh]", "https://images.unsplash.com/photo-1602491453631-e2a5ad90a131?w=400&auto=format&fit=crop&q=60"],
        ["Places & Buildings", "놀이터", "[noh-ree-tuh]", "Playground", "[PLEY-graund]", "Parque infantil", "[PAHR-keh een-fahn-TEEL]", "https://images.unsplash.com/photo-1596464716127-f2a82984de30?w=400&auto=format&fit=crop&q=60"],
        ["Places & Buildings", "은행", "[eun-haeng]", "Bank", "[bangk]", "Banco", "[BAHN-coh]", "https://images.unsplash.com/photo-1501167786227-4cba60f6d58f?w=400&auto=format&fit=crop&q=60"],
        ["Places & Buildings", "우체국", "[oo-cheh-gook]", "Post office", "[pohst OF-is]", "Oficina de correos", "[oh-fee-SEE-nah de coh-REH-ohs]", "https://images.unsplash.com/photo-1607511058694-fb88694fb2f6?w=400&auto=format&fit=crop&q=60"],
        ["Places & Buildings", "소방서", "[soh-bahng-suh]", "Fire station", "[fayr STEY-shuhn]", "Estación de bomberos", "[ehs-tah-SYOHN de bohm-BEH-rohs]", "https://images.unsplash.com/photo-1533745848184-3db07256e163?w=400&auto=format&fit=crop&q=60"],
        ["Places & Buildings", "경찰서", "[gyung-chahl-suh]", "Police station", "[puh-LEES STEY-shuhn]", "Estación de policía", "[ehs-tah-SYOHN de poh-lee-SEE-ah]", "https://images.unsplash.com/photo-1566908829749-db37f6dff430?w=400&auto=format&fit=crop&q=60"],
        ["Places & Buildings", "공항", "[gong-hahng]", "Airport", "[AIR-pawrt]", "Aeropuerto", "[ah-eh-roh-PWER-toh]", "https://images.unsplash.com/photo-1436491865332-7a61a109cc05?w=400&auto=format&fit=crop&q=60"],
        ["Places & Buildings", "기차역", "[ghee-chah-yuhk]", "Train station", "[treyn STEY-shuhn]", "Estación de tren", "[ehs-tah-SYOHN de tren]", "https://images.unsplash.com/photo-1474487548417-781cb71495f3?w=400&auto=format&fit=crop&q=60"],
        ["Places & Buildings", "바다/해변", "[bah-dah / hae-byuhn]", "Beach", "[beech]", "Playa", "[PLAH-yah]", "https://images.unsplash.com/photo-1507525428034-b723cf961d3e?w=400&auto=format&fit=crop&q=60"],
        ["Places & Buildings", "빵집", "[pahng-jeep]", "Bakery", "[BEY-ker-ee]", "Panadería", "[pah-nah-deh-REE-ah]", "https://images.unsplash.com/photo-1509440159596-0249088772ff?w=400&auto=format&fit=crop&q=60"],
        ["Places & Buildings", "식당", "[sheek-dahng]", "Restaurant", "[RES-ter-ahnt]", "Restaurante", "[rehs-tau-RAHN-teh]", "https://images.unsplash.com/photo-1517248135467-4c7edcad34c4?w=400&auto=format&fit=crop&q=60"],
        ["Places & Buildings", "영화관", "[yuhng-wah-gwan]", "Cinema", "[SIN-uh-muh]", "Cine", "[SEE-neh]", "https://images.unsplash.com/photo-1489599849927-2ee91cede3ba?w=400&auto=format&fit=crop&q=60"],
        ["Places & Buildings", "수영장", "[soo-yuhng-jahng]", "Swimming pool", "[SWIM-ing pool]", "Piscina", "[pee-SEE-nah]", "https://images.unsplash.com/photo-1576013551627-0cc20b96c2a7?w=400&auto=format&fit=crop&q=60"],
        ["Places & Buildings", "다리", "[dah-ree]", "Bridge", "[brij]", "Puente", "[PWEN-teh]", "https://images.unsplash.com/photo-1513694203232-719a280e022f?w=400&auto=format&fit=crop&q=60"],
    ]

# 실행 중인 플래시카드 셔플 전용 풀(Pool) 생성
if "active_db" not in st.session_state:
    st.session_state.active_db = list(st.session_state.original_db)
if "is_shuffled" not in st.session_state:
    st.session_state.is_shuffled = False

# 필수 인덱스 세션 초기화
if "current_index" not in st.session_state:
    st.session_state.current_index = 0
if "selected_pronunciation" not in st.session_state:
    st.session_state.selected_pronunciation = None


# --- 상단 타이틀 및 셔플 컨트롤 토글 바 ---
st.title("🎴 Trilingual Flashcards 200")

# 토글 스위치 배치 (상단 우측 배치로 UX 향상)
toggle_col1, toggle_col2 = st.columns([2, 1])
with toggle_col2:
    shuffle_toggle = st.toggle("🔀 Shuffle Cards", value=st.session_state.is_shuffled)

# 토글 조건부 상태 변경 처리 로직
if shuffle_toggle != st.session_state.is_shuffled:
    st.session_state.is_shuffled = shuffle_toggle
    st.session_state.current_index = 0  # 섞거나 되돌릴 때 카드 세트를 1번째 장으로 리셋
    st.session_state.selected_pronunciation = None
    
    if shuffle_toggle:
        # 완전히 새로 무작위 배열 복사본 생성 후 셔플
        temp_list = list(st.session_state.original_db)
        random.shuffle(temp_list)
        st.session_state.active_db = temp_list
    else:
        # 셔플 해제 시 순서가 고정된 원본 데이터 세트로 즉각 복구
        st.session_state.active_db = list(st.session_state.original_db)
    
    st.rerun()


# 현재 상태 데이터 로드 파트
db = st.session_state.active_db
total_words = len(db)
current_idx = st.session_state.current_index

# 인덱스 참조 파싱
category, ko, ko_eng, en, en_eng, es, es_eng, img_url = db[current_idx]

# 상단 상태 메시지 박스
mode_label = "🔀 Shuffled Mode" if st.session_state.is_shuffled else "📁 Ordered Mode"
st.write(f"**Progress: {current_idx + 1} / {total_words}** | Category: **{category}** | Mode: `{mode_label}`")
st.write("---")

# 정중앙 이미지 고정 배치
img_col1, img_col2, img_col3 = st.columns([1, 2, 1])
with img_col2:
    st.image(img_url, width=350, caption=f"Learning: {ko} / {en} / {es}")

st.write(" ")
st.write("<p style='text-align: center; font-weight: bold;'>👇 Click any language button to see the phonetic guide!</p>", unsafe_allow_html=True)

# 3개 국어 단어 버튼 레이아웃
btn_col1, btn_col2, btn_col3 = st.columns(3)

with btn_col1:
    if st.button(f"🇰🇷 {ko}", use_container_width=True):
        st.session_state.selected_pronunciation = {"lang": "Korean", "pron": f"{ko} {ko_eng}"}
with btn_col2:
    if st.button(f"🇺🇸 {en}", use_container_width=True):
        st.session_state.selected_pronunciation = {"lang": "English", "pron": f"{en} {en_eng}"}
with btn_col3:
    if st.button(f"🇪🇸 {es}", use_container_width=True):
        st.session_state.selected_pronunciation = {"lang": "Spanish", "pron": f"{es} {es_eng}"}

# 버튼 인터랙션 피드백 안내판
if st.session_state.selected_pronunciation:
    sp = st.session_state.selected_pronunciation
    st.write(" ")
    st.info(f"### 📢 {sp['lang']} Pronunciation Guide")
    st.markdown(f"<h2 style='text-align: center; color: #FF4B4B; margin-bottom: 20px;'>{sp['pron']}</h2>", unsafe_allow_html=True)

st.write("---")

# 최하단 이전/다음 네비게이션 컨트롤 바
nav_col1, nav_col2 = st.columns(2)

with nav_col1:
    if st.button("⬅️ Previous Word", use_container_width=True, disabled=(current_idx == 0)):
        st.session_state.current_index -= 1
        st.session_state.selected_pronunciation = None
        st.rerun()

with nav_col2:
    if st.button("➡️ Next Word", use_container_width=True, disabled=(current_idx == total_words - 1)):
        st.session_state.current_index += 1
        st.session_state.selected_pronunciation = None
        st.rerun()