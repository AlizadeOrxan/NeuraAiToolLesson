import google.genai as genai

client = genai.Client(api_key="Oz keyinizi yazin")

chat_history = []

def ai_sual_ver(prompt,model_name="gemini-flash-latest"):

    response = client.models.generate_content(
        model=model_name,
        contents=prompt
    )

    cavab = response.text

    chat_history.append({"Gonderilen sorgu : " : prompt, "AI-in cavabi : " : cavab})

    return cavab

def motivasiya_tool(topic):
    prompt = f"""
    Sən peşəkar motivasiya edici həyat kouçusan. Sənə göndərilən {topic} 
    əsasında mənə 3 cümlədən ibarət motivasiya edici mətn yaz"""

    result = ai_sual_ver(prompt)

    return result


def teacher_tool(subject):
    prompt = f"""
Sen peshekar muellimsen . Sene gonderilen {subject} esasinda 3 cumle yaz"""
    netice = ai_sual_ver(prompt)
    return netice


print("Chat bota xosh gelmisiniz : ")
print("Xahish edirem sechiminizi edin ")


while True:
    print("""
    1 - AI-a sual ver :
    2 - Motivasiya edici sorgu : 
    3 - Muellime sual : 
    0 - Chixish""")
    sechim = input("Sechim : ")

    if sechim == "0":
        break

    if sechim == "1":
        ai_sual = input("AI-a hansi sual ver")
        ai_neticesi = ai_sual_ver(ai_sual)
        print(ai_neticesi)
    elif sechim == "2":
        motivasiya = input("Motivasiya almaq metnini yazin ")
        motivasiya_neticesi = motivasiya_tool(motivasiya)
        print(motivasiya_neticesi)
    elif sechim == "3":
        teacher_request = input("Fenn uzre sorgunuzu yazin : ")
        teacher_neticesi = teacher_tool(teacher_request)
        print(teacher_neticesi)
    else:
        print("Bele bir AI tool istifadesi yoxdur")


print("\n")
print("-" * 50)
print(chat_history)
print("-" * 50)










