# pg: written by a free AI (openrouter / google/gemma-4-31b-it:free) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics

duo('pgd048', 'proprietor_pg', 'B', 'gym', 'ഓൺലൈൻ പേയ്\u200cമെന്റ് കിട്ടാൻ KYC വേണോ?', [('A', 'wide', 'ജസ്റ്റിനേ, പേയ്\u200cമെന്റ് ഗേറ്റ്\u200cവേ അക്കൗണ്ട് തുടങ്ങി പക്ഷെ ലൈവ് ആകുന്നില്ല.'), ('V', 'V', 'റിയാ, KYC ചെയ്തോ?'), ('A', 'A', 'RBI നിയമം അനുസരിച്ച് എല്ലാ ഗേറ്റ്\u200cവേകളും ബിസിനസ് KYC നിർബന്ധമാക്കിയിട്ടുണ്ട്.'), ('V', 'wide', 'KYC കഴിഞ്ഞാലേ പൈസ കിട്ടൂ.')],
 'KYC നിർബന്ധമാണ്\nപേയ്\u200cമെന്റ് തുടങ്ങാം', topics.CTAS['pg'][1], theme='faq',
 cap_ml='ഓൺലൈൻ ബിസിനസ്സിൽ പണം സ്വീകരിക്കാൻ KYC നിർബന്ധമാണ്. RBI നിയമങ്ങൾ പാലിക്കാതെ ഗേറ്റ്\u200cവേകൾ ലൈവ് ആകില്ല. കൂടുതൽ അറിയണോ?',
 cap_en='KYC is mandatory for all payment gateways in India as per RBI rules. No gateway goes live without it. Want to know more?',
 cap_mg='Online business-il panam swikarikan KYC nirbandhamanu. RBI niyamangal palikkathe gateway-kal live akilla. Kooduthal ariyano?')

duo('pgd050', 'app_founder_pg', 'B', 'rooftop', 'പത്തു ശതമാനം ഓഹരിയുള്ളവർ ശ്രദ്ധിക്കൂ', [('A', 'wide', 'ശ്യാമേ, ഗേറ്റ്\u200cവേയിൽ നിന്ന് ഉടമസ്ഥരുടെ ലിസ്റ്റ് ചോദിക്കുന്നു.'), ('V', 'V', 'ആര്യേ, അതെന്താ ഇപ്പോൾ ചോദിക്കുന്നത്?'), ('A', 'A', 'പത്തു ശതമാനത്തിന് മുകളിൽ ഓഹരിയുള്ളവർക്ക് UBO ഡിക്ലറേഷൻ നൽകണം.'), ('V', 'wide', 'UBO ലിസ്റ്റ് കൃത്യമാക്കൂ.')],
 'UBO ഡിക്ലറേഷൻ നൽകൂ\nതടസ്സമില്ലാതെ തുടങ്ങൂ', topics.CTAS['pg'][1], theme='crm',
 cap_ml='കമ്പനി ഓഹരിയുടെ 10 ശതമാനത്തിന് മുകളിൽ കൈവശമുള്ളവർ UBO ഡിക്ലറേഷൻ നൽകേണ്ടതുണ്ട്. ഗേറ്റ്\u200cവേ KYC-ക്ക് ഇത് അത്യാവശ്യമാണ്. സംശയമുണ്ടോ?',
 cap_en='Holders with more than 10% shares must provide a UBO declaration for gateway KYC. Any doubts about this?',
 cap_mg='Company ohariyude 10 shathamanathinu mukalil kaivashamullavar UBO declaration nalkendathundu. Gateway KYC-kku ithu athyavashyamanu. Samshayamundo?')

duo('pgd053', 'proprietor_pg', 'A', 'home', 'ഗേറ്റ്\u200cവേ അക്കൗണ്ട് റിജക്റ്റ് ആയോ?', [('A', 'wide', 'അരുണേ, എന്റെ പേയ്\u200cമെന്റ് ഗേറ്റ്\u200cവേ അപേക്ഷ റിജക്റ്റ് ആയി.'), ('V', 'V', 'സ്നേഹേ, ബാങ്ക് അക്കൗണ്ട് നോക്കിയോ?'), ('A', 'A', 'സെറ്റിൽമെന്റ് അക്കൗണ്ട് നിർബന്ധമായും ബിസിനസ് പേരിൽ തന്നെ ആയിരിക്കണം.'), ('V', 'wide', 'ബിസിനസ് ബാങ്ക് തന്നെ വേണം.')],
 'ബാങ്ക് അക്കൗണ്ട്\nബിസിനസ് പേരിൽ ആകണം', topics.CTAS['pg'][1], theme='crm',
 cap_ml='പേയ്\u200cമെന്റ് ഗേറ്റ്\u200cവേയിൽ നിന്ന് പണം ലഭിക്കുന്ന സെറ്റിൽമെന്റ് അക്കൗണ്ട് ബിസിനസ് പേരിൽ തന്നെയായിരിക്കണം. ഇത് മറന്നാൽ അപേക്ഷ റിജക്റ്റ് ആകും. ഈ കാര്യം ബിസിനസ് തുടങ്ങുന്ന കൂട്ടുകാരന് അയച്ചുകൊടുക്കൂ.',
 cap_en='The settlement account for your payment gateway must be in the business name. Otherwise, the application will be rejected. Send this to a friend starting a business.',
 cap_mg='Payment gateway-il ninnu panam labhikunna settlement account business peril thannayayirikkanam. Ithu marannal apeksha reject akum. Ee karyam business thudangunna koottukaranu ayachukodukkoo.')
