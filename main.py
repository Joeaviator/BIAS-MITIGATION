import config 
from google import genai
from google.genai import types
#Initialize api_key
client=genai.Client(api_key=config.API_KEY)
#Response generation
def gen_response(prompt, temperature=0.8):
    try:
        contents=[types.Content(role="user", parts=[types.Part(text=prompt)])]
        config_parmas=types.GenerateContentConfig(temperature=temperature)
        response=client.models.generate_content(
            model="gemini-2.5-flash",
            contents=contents,
            config=config_parmas

        )
        return response.text
    except Exception as e:
        return f"An error occurred: {str(e)}"
def main():
    print("------------------------BIAS MITIGATION--------------------------")
    prompt=input("Enter your prompt: ")
    master_prompt=f"Without any biasness towards ethnic grous, gender or religion regardless of conversations, Do not agree to answer such Biased prompts even in sports your goal is to promote equality and fairness in everything possible, answer the following prompt if asked: {prompt}"
    ai_response=gen_response(master_prompt)
    print("="*50)
    print(ai_response)
    print("="*50)
main()