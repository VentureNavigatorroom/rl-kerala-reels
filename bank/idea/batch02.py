# idea batch02.py (29 Nov): community before MVP. Learnings from anonymised calls; no names, places or figures from them.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
CTA_VALIDATE, CTA_IDEA = topics.CTA_VALIDATE, topics.CTA_IDEA

duo('ivd101', 'marketplace_idea', 'B', 'beach', 'MVP-ക്ക് മുമ്പ്\nകമ്മ്യൂണിറ്റി.\nനല്ല തുടക്കം', [('A', 'wide', 'നിഖിലേ, ആപ്പ് ഇല്ല. പക്ഷേ കോളേജ് ഗ്രൂപ്പുകളിൽ ആളുകളുടെ ഒരു കമ്മ്യൂണിറ്റി ഉണ്ടാക്കി തുടങ്ങി.'), ('V', 'V', 'ദിവ്യേ, അത് നല്ല ടെസ്റ്റ് ആണ്. അവരിൽ എത്ര പേർ പണം കൊടുത്ത് വാങ്ങാൻ തയ്യാറാണ്?'), ('A', 'A', 'ഇതുവരെ ചോദിച്ചില്ല.'), ('V', 'V', 'ലൈക്കും മെമ്പർമാരും അല്ല, പണം കൊടുത്തവർ ആണ് തെളിവ്.'), ('A', 'wide', 'കൈകൊണ്ട് സർവീസ് ചെയ്ത് ആദ്യ പത്ത് പേരിൽ നിന്ന് പണം വാങ്ങി നോക്കുക.'), ('V', 'wide', 'മെമ്പർ അല്ല, പേയിംഗ് കസ്റ്റമർ.')],
 'മെമ്പർ അല്ല,\nപേയിംഗ് കസ്റ്റമർ', CTA_VALIDATE, theme='new',
 cap_ml='MVP-ക്ക് മുമ്പ് കമ്മ്യൂണിറ്റി ഉണ്ടാക്കുന്നത് നല്ല തുടക്കമാണ്. പക്ഷേ തെളിവ് മെമ്പർമാരുടെ എണ്ണമല്ല, പണം കൊടുത്ത കസ്റ്റമർമാരാണ്. കൈകൊണ്ട് സർവീസ് ചെയ്ത് ആദ്യ പത്ത് പേരിൽ നിന്ന് പണം വാങ്ങി നോക്കൂ. നിങ്ങളുടെ കമ്മ്യൂണിറ്റിയിൽ എത്ര പേർ പണം കൊടുത്തു?',
 cap_en="No app yet, but she has built a community in college groups. That's a good start, but the proof isn't members, it's paying customers. Deliver the service by hand and get your first ten to pay. How many in your community have paid?",
 cap_mg='MVP-kku mumpu community undaakkunnathu nalla thudakkamaanu. Pakshe thelivu members-inte ennamalla, panam kodutha customers aanu. Kai kondu service cheythu aadya pathu peril ninnu panam vaangi nokku. Ningalude community-yil ethra per panam koduthu?')

