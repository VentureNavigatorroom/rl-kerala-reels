# hacks: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('hkd023', 'idea_stage', 'A', 'home', 'സ്റ്റാർട്ടപ്പുകൾ പരാജയപ്പെടാൻ കാരണം', [('A', 'wide', 'അരുണേ, ആളുകൾക്ക് ആവശ്യമില്ലാത്ത ഉൽപ്പന്നം ഉണ്ടാക്കുന്നു.'), ('V', 'V', 'സ്നേഹേ, ഇത് എങ്ങനെ മുൻകൂട്ടി അറിയാം?'), ('A', 'A', 'ഉൽപ്പന്നം നിർമ്മിക്കുന്നതിന് മുൻപ് കസ്റ്റമറോട് സംസാരിക്കൂ.'), ('V', 'wide', 'വിപണി ഇല്ലാത്ത ഉൽപ്പന്നങ്ങൾ ഉണ്ടാക്കരുത്.')],
 'വിപണി തേടുക\nഉൽപ്പന്നം ഉണ്ടാക്കുക', topics.CTAS['hacks'][1], theme='faq',
 cap_ml='സ്റ്റാർട്ടപ്പുകൾ പരാജയപ്പെടാൻ പ്രധാന കാരണം വിപണിയിൽ ആരും ആവശ്യപ്പെടാത്ത ഉൽപ്പന്നങ്ങൾ ഉണ്ടാക്കുന്നതാണ് എന്ന് പഠനങ്ങൾ പറയുന്നു. കൊച്ചിയിലെ ഒരു ഹോം ബേക്കർ പുതിയ ഉൽപ്പന്നം ഇറക്കുന്നതിന് മുൻപ് കസ്റ്റമറോട് സംസാരിക്കുന്നത് പോലെ ചെയ്യൂ.',
 cap_en='Startups fail mostly because there is no market need for their product. Talk to real customers first like a home baker in Kochi testing a new recipe.',
 cap_mg='Startups parajayappadan pradhana karanam marketil aarum avashyappedatha ulppannangal undakkunnathu anennu padanangal parayunnu. Kochiyile oru home baker puthiya ulppannan irakkunnathinu munpu customarodu samsarikkunathu pole cheyyu.')

duo('hkd024', 'returnee', 'B', 'rooftop', 'ചെറുകിട സ്ഥാപനങ്ങളുടെ പണം തീരുന്നു', [('A', 'wide', 'ശ്യാമേ, കൈയിൽ പണം ഇല്ലാത്തതാണ് അടുത്ത പ്രധാന പ്രശ്നം.'), ('V', 'V', 'ആര്യേ, എത്ര ദിവസത്തെ ക്യാഷ് ബഫർ ഉണ്ടാകും?'), ('A', 'A', 'പഠനങ്ങൾ പറയുന്നത് ചുരുക്കം ദിവസങ്ങൾ മാത്രമാണ്.'), ('V', 'wide', 'ഓരോ ആഴ്ചയും പണത്തിന്റെ കണക്ക് സൂക്ഷിക്കൂ.')],
 'കണക്കുകൾ സൂക്ഷിക്കുക\nപ്രതിസന്ധി അകറ്റുക', topics.CTAS['hacks'][0], theme='new',
 cap_ml='പല ചെറിയ സ്ഥാപനങ്ങളും വളരെ കുറഞ്ഞ ദിവസത്തെ ക്യാഷ് ബഫർ മാത്രമാണ് കയ്യിൽ കരുതുന്നത് എന്ന് പഠനങ്ങൾ വ്യക്തമാക്കുന്നു. നിങ്ങളുടെ സ്ഥാപനത്തിലെ പണത്തിന്റെ കണക്ക് കൃത്യമായി നോക്കാറുണ്ടോ?',
 cap_en='Many small businesses hold only a short cash buffer, studies show. Do you review your cash flow every week?',
 cap_mg='Pala cheriya stapanangalum valare kuranja divasathe cash buffer mathramanu kayyil karuthunathu ennu padanangal vyakthamakkunnu. Ningalude stapanathile panathinte kanakku krithyamayi nokkarundo?')

duo('hkt028', 'proprietor', 'B', 'office', 'ബിസിനസ് അക്കൗണ്ട് الگ ആയി സൂക്ഷിക്കണം', [('A', 'wide', 'രാഹുലേ, വ്യക്തിഗത അക്കൗണ്ടിൽ ബിസിനസ് പണം ഇടുന്നു.'), ('V', 'V', 'നേഹ, ഇത് പിന്നീട് വലിയ പ്രശ്നമാകില്ലേ?'), ('A', 'A', 'ബാങ്കുകളും നിയമങ്ങളും നിർദ്ദേശിക്കുന്നത് വേറെ അക്കൗണ്ടാണ്.'), ('V', 'wide', 'വ്യക്തമായ കണക്കിനായി ബിസിനസ് അക്കൗണ്ട് ഉപയോഗിക്കൂ.')],
 'ഈ അക്കൗണ്ട് കാര്യം\nഒരു സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ', topics.CTAS['hacks'][0], theme='tip',
 cap_ml='വ്യക്തിഗത അക്കൗണ്ടിൽ നിന്നും ബിസിനസ് പണം മാറ്റി നിർത്തുന്നത് ടാക്സ് സമയത്തും ലോൺ എടുക്കുമ്പോഴും കണക്കുകൾ വ്യക്തമാക്കാൻ സഹായിക്കും. പുതിയതായി കട തുടങ്ങുന്ന ആ സുഹൃത്തിന് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='Keeping business money in a separate account makes tax filing and loans much easier. Send this tip to a friend starting a shop.',
 cap_mg='Vyaktigatha accountil ninnum business panam matti nirthunathu tax samayathum loan edukkumbolum kanakkukal vyakthamakkan sahayikkum. Puthiyayi kada thudangunna aa suhruthinu ithu ayachu kodukoo.')

desk('hkk004', 'proprietor', 'A', 'ആളുകളോട് ചോദിക്കാതെ\nസ്റ്റോക്ക് വാങ്ങിയാൽ?', [('W', 'wide', 'ഞാൻ ഈ സാധനങ്ങൾ വാങ്ങി വെച്ചാൽ ആരും വാങ്ങാൻ വന്നില്ലെങ്കിൽ പൂട്ടേണ്ടി വരുമോ?'), ('K', 'react:shock', 'ഇല്ല. പക്ഷേ അഖിൽ, വിപണി ആവശ്യപ്പെടാത്ത സാധനങ്ങൾ സ്റ്റോക്ക് ചെയ്യരുത്.'), ('W', 'close', 'ആളുകൾക്ക് വേണമോ വേണ്ടയോ എന്ന് എങ്ങനെ അറിയും?'), ('K', 'panel:idea', 'ഒരു പഠനം പറയുന്നത് സ്റ്റാർട്ടപ്പുകൾ പരാജയപ്പെടാൻ കാരണം വിപണി ആവശ്യം ഇല്ലാത്തതാണ്.'), ('K', 'panel:search', 'ആദ്യം യഥാർത്ഥ കസ്റ്റ머ുകളോട് സംസാരിച്ച് അവരുടെ ആവശ്യം എന്താണെന്ന് മനസ്സിലാക്കണം.'), ('W', 'wide', 'അപ്പോൾ ഉണ്ടാക്കുന്നതിന് മുൻപ് അവരോടു ചോദിക്കണം എന്നാണോ?'), ('K', 'panel:tick', 'തീർച്ചയായും, കസ്റ്റമർ ആവശ്യപ്പെടുന്ന ഉൽപ്പന്നങ്ങൾ മാത്രം നിർമ്മിക്കുക.'), ('K', 'react:smile', 'അങ്ങനെ ചെയ്താൽ ബിസിനസ് സുരക്ഷിതമായി മുന്നോട്ട് കൊണ്ടുപോകാം.'), ('W', 'close', 'ഞാൻ ഇനിമുതൽ ആളുകളുടെ അഭിപ്രായം അറിഞ്ഞിട്ടേ സ്റ്റോക്ക് ചെയ്യൂ.')],
 'ആവശ്യം അറിഞ്ഞു മാത്രം\nസ്റ്റോക്ക് ചെയ്യുക.', topics.CTAS['hacks'][0], example='അഖിൽ', theme='faq', opener='shop',
 cap_ml='വിപണിയിൽ ആവശ്യമില്ലാത്ത ഉൽപ്പന്നങ്ങൾ ഉണ്ടാക്കുന്നത് ബിസിനസ് പരാജയപ്പെടാൻ കാരണമാകാം. സി ബി ഇൻസൈറ്റ്സ് പഠനത്തിൽ ഇതാണ് ഏറ്റവും വലിയ കാരണം. നിങ്ങൾ കസ്റ്റമറോട് ചോദിക്കാറുണ്ടോ?',
 cap_en='Building products without market need is a major reason for startup failure according to a study. Do you talk to real customers first?',
 cap_mg='നിങ്ങൾ പുതിയ ഉൽപ്പന്നം ഇറക്കുമ്പോൾ കസ്റ്റമറോട് ചോദിക്കാറുണ്ടോ?')

