# tm: written by a free AI (groq / openai/gpt-oss-120b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics

duo('tmd053', 'food_brand', 'A', 'library', 'ഒബ്ജക്ഷൻ വന്നാൽ 30 ദിവസത്തിൽ മറുപടി?', [('A', 'wide', 'അനൂപേ, എന്റെ ട്രേഡ്മാർക്ക് ഒബ്ജക്ഷൻ ലഭിച്ചു, എന്തുചെയ്യണം?'), ('V', 'V', 'ഗ്രീഷ്മേ, ഇപ്പോൾ സമയം എത്ര ബാക്കി?'), ('A', 'A', '30 ദിവസത്തിനുള്ളിൽ മറുപടി നൽകണം, ഇല്ലെങ്കിൽ ഫയൽ റദ്ദാക്കാം.'), ('V', 'wide', 'സമയപരിധി പാലിക്കണം, സുരക്ഷിതം.')],
 'ഒബ്ജക്ഷൻ വന്നാൽ\n30 ദിവസത്തിൽ മറുപടി', topics.CTAS['tm'][1], theme='faq',
 cap_ml='ഒബ്ജക്ഷൻ ലഭിച്ചാൽ 30 ദിവസത്തിനുള്ളിൽ മറുപടി നൽകണം. മറുപടി വൈകിയാൽ ഫയൽ റദ്ദാക്കേണ്ടി വരാം. നിങ്ങൾ മറുപടി തയ്യാറാണോ?',
 cap_en='If you receive an objection, you must reply within 30 days. Delayed replies may lead to filing cancellation. Are you ready to respond?',
 cap_mg='Objection vannal 30 divasam reply cheyyuka. Late reply cheythal file cancel cheyyanam. Reply ready aano?')

duo('tmd054', 'app_founder', 'B', 'metro', '45 ക്ലാസുകൾ, എല്ലാം ഫയൽ ചെയ്യണോ?', [('A', 'wide', 'കിരണേ, എന്റെ ബിസിനസ് പല ഉൽപ്പന്നങ്ങളും വിൽക്കുന്നു, എല്ലാം ക്ലാസ്സിൽ ഫയൽ ചെയ്യണോ?'), ('V', 'V', 'അഞ്ജലീ, എന്ത് ക്ലാസ് വേണ്ട?'), ('A', 'A', 'വ്യാപാരം ചെയ്യുന്ന ക്ലാസ്സുകളിൽ മാത്രം ഫയൽ ചെയ്യുക, 45 വരെ തിരഞ്ഞെടുക്കാം.'), ('V', 'wide', 'ആവശ്യമായ ക്ലാസ്സുകൾ മാത്രം, സമയം ലാഭം.')],
 'ക്ലാസ്സ് തിരഞ്ഞെടുക്കൂ\nഫലപ്രദം', topics.CTAS['tm'][1], theme='crm',
 cap_ml='45 ക്ലാസ്സുകളിൽ നിന്ന് നിങ്ങളുടെ ബിസിനസ് പ്രവർത്തനങ്ങൾക്കു വേണ്ട ക്ലാസ് മാത്രം തിരഞ്ഞെടുക്കുക. എല്ലാ ക്ലാസ്സും ഫയൽ ചെയ്യേണ്ടതില്ല. ശരിയായ ക്ലാസ് തിരഞ്ഞെടുക്കാൻ ആഗ്രഹമുണ്ടോ?',
 cap_en='Choose only the classes relevant to your business from the 45 available. No need to file all classes. Want to pick the right class?',
 cap_mg='45 classil ninn businessinu vendi class select cheyyuka. Ellam file cheyyenda avashyam illa. Correct class select cheyyan ready ano?')

