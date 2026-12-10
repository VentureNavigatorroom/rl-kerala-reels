# gst: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('gd156', 'trader', 'A', 'office', 'വാടകക്കടയ്ക്ക് ഉടമയുടെ എൻ.ഒ.സി വേണോ?', [('A', 'wide', 'രാഹുലേ, കടയുടെ വാടക കരാർ റെഡിയാണ്, ജി.എസ്.ടി കൊടുക്കണം.'), ('V', 'V', 'നേഹ, ഉടമയുടെ സമ്മതപത്രം ചോദിക്കുന്നുണ്ടോ ഇപ്പോൾ?'), ('A', 'A', 'രജിസ്റ്റർ ചെയ്ത വാടക കരാർ മാത്രം മതിയാകും.'), ('V', 'wide', 'പുതിയ നിയമപ്രകാരം പ്രത്യേക എൻ.ഒ.സി ആവശ്യമില്ല.')],
 'കട വാടകയ്ക്ക് എടുക്കുമ്പോൾ\nഈ നിയമം അറിയാം', topics.CTAS['gst'][1], theme='crm',
 cap_ml='വാടക കടയ്ക്ക് ജി.എസ്.ടി എടുക്കാൻ ഉടമയുടെ എൻ.ഒ.സി വേണമെന്നത് പഴയ കഥയാണ്. രജിസ്റ്റർ ചെയ്ത വാടക കരാർ മാത്രം മതി. ലിമിറ്റ് അറിയാൻ ലിമിറ്റ് എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Owner NOC is no longer needed for a rented place of business with a registered rent agreement. Comment LIMIT to know the turnover limits.',
 cap_mg='Vadaka kadayukku GST edukkan udamayude NOC venamennathu pazhaya kathayanu. Register cheytha vadaka karar mathram mathi. Limit ariyan limit ennu comment cheydu.')

desk('gk003', 'trader', 'A', 'വാടകക്കരാർ ഉണ്ടെങ്കിൽ\nഓണറുടെ NOC വേണമെന്നുണ്ടോ?', [('W', 'wide', 'സത്യം പറ, വാടകക്കടയ്ക്ക് ജി.എസ്.ടി. കിട്ടാൻ ഓണറുടെ NOC നിർബന്ധമാണോ?'), ('K', 'react:shock', 'ഇല്ല. രജിസ്റ്റർ ചെയ്ത വാടകക്കരാർ മാത്രം മതി, ഓണറുടെ NOC വേണമെന്നില്ല.'), ('W', 'close', 'പക്ഷേ ഓഫീസർ മറ്റ് രേഖകൾ ചോദിച്ചാൽ എന്ത് ചെയ്യും?'), ('K', 'panel:docs', 'ഷമീർ രജിസ്റ്റർ ചെയ്ത അഗ്രിമെന്റ് മാത്രം കൊടുത്താണ് ജി.എസ്.ടി. എടുത്തത്.'), ('K', 'panel:approved', 'നിയമപ്രകാരമുള്ള രേഖകൾക്ക് പുറത്തുള്ളതൊന്നും ഓഫീസർമാർ ചോദിക്കാൻ പാടില്ല.'), ('W', 'think:notice', 'ഒരുവേള എന്തെങ്കിലും സംശയം വന്നാൽ അവർ നോട്ടീസ് അയക്കുമോ?'), ('K', 'panel:docs', 'എന്തെങ്കിലും സംശയമുണ്ടെങ്കിൽ FORM GST REG-03 വഴി മാത്രമേ നോട്ടീസ് തരൂ.'), ('K', 'panel:calendar', 'അതിന് 7 പ്രവൃത്തിദിവസത്തിനകം FORM GST REG-04 വഴി മറുപടി നൽകണം.'), ('W', 'gag:papers', 'ആശ്വാസമായി, അനാവശ്യ പേപ്പറും വാങ്ങി ഓടേണ്ടി വരില്ലല്ലോ!'), ('K', 'wide', 'കൃത്യമായ രേഖകൾ പോർട്ടലിൽ നൽകിയാൽ ഒരു തടസ്സവുമില്ലാതെ മുന്നോട്ട് പോകാം.')],
 'വാടകക്കരാറുണ്ടെങ്കിൽ\nNOC നിർബന്ധമില്ല', topics.CTAS['gst'][0], example='ഷമീർ', theme='faq', opener='docs',
 cap_ml='വാടകക്കെട്ടിടത്തിൽ ബിസിനസ് നടത്തുന്നവർക്ക് ജി.എസ്.ടി. രജിസ്ട്രേഷൻ എടുക്കാൻ രജിസ്റ്റർ ചെയ്ത വാടകക്കരാർ മാത്രം മതിയാകും. കെട്ടിട ഉടമയുടെ NOC പ്രത്യേകം നൽകേണ്ടതില്ലെന്ന് സി.ബി.ഐ.സി. വ്യക്തമാക്കിയിട്ടുണ്ട്. അപേക്ഷയിൽ എന്തെങ്കിലും സംശയങ്ങളുണ്ടെങ്കിൽ ഓഫീസർ ഫോം ജി.എസ്.ടി. ആർ.ഇ.ജി.-03 വഴി മാത്രമേ ചോദ്യങ്ങൾ ചോദിക്കാൻ പാടുള്ളൂ. നിങ്ങളുടെ സംശയങ്ങൾ കമന്റ് ചെയ്യൂ.',
 cap_en='A registered rent agreement is sufficient address proof for GST registration. Business owners do not need to provide a separate owner NOC. Officers cannot request documents outside the prescribed list and can only raise queries via FORM GST REG-03. Comment your doubts below.',
 cap_mg='Vadakakkettidathil business nadathunnavarkku GST registration edukkaan registered rent agreement mathram mathiyaakum. Owner NOC prathyekam nalkendathilla. Clarifications nalkaanaayi FORM GST REG-03 vazhi maathramae officers notice nalkoo. Ningalude doubt enthaanu?')

