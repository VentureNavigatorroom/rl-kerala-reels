# fundfit: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ffd030', 'partnership_raise', 'A', 'rooftop', 'ഈടില്ലാത്ത ബാങ്ക് ലോൺ\nപരിധി എത്രയാണ്?', [('A', 'wide', 'ശ്യാമേ, ബാങ്കിൽ നിന്ന് ഈടില്ലാത്ത CGTMSE ലോൺ ലഭിക്കാനുള്ള പരിധി എത്രയാണെന്ന് അറിയാമോ?'), ('V', 'V', 'ആര്യേ, ഗ്യാരന്റി പരിധി പത്ത് കോടി വരെ ഉയർത്തിയിട്ടുണ്ട്.'), ('A', 'A', 'മൂന്നാം കക്ഷി ജാമ്യമോ ഈടോ ഇല്ലാതെ ബാങ്ക് വഴി അപേക്ഷിക്കാം.'), ('V', 'wide', 'ലോൺ അനുവദിക്കുന്നത് ബാങ്കിന്റെ തീരുമാനമാണ്.')],
 'ഈടില്ലാത്ത ലോൺ\nവിവരങ്ങൾ അറിയൂ', topics.CTAS['fundfit'][0], theme='new',
 cap_ml='ചെറുകിട സംരംഭങ്ങൾക്ക് ഈടില്ലാതെ ലോൺ നൽകുന്ന CGTMSE പദ്ധതിയുടെ ഗ്യാരന്റി പരിധി പത്ത് കോടി വരെയാക്കി ഉയർത്തിയിട്ടുണ്ട്. ബാങ്കിന്റെ മാനദണ്ഡങ്ങൾ അനുസരിച്ചാണ് ലോൺ അനുവദിക്കുന്നത്.',
 cap_en='Under the CGTMSE scheme, the credit guarantee ceiling for eligible small enterprises has been raised up to 10 crore. Approval depends on bank assessment.',
 cap_mg='Cherukida samrambhangalkku eedillaathe loan nalkunna CGTMSE padhathiyude guarantee paridhi pathu crore vareyaakki uyarthiyittund. Bank niyamangal anusarichaanu loan anuvadikkunnath.')

duo('ffd032', 'direct_import', 'A', 'metro', 'നേരിട്ട് ഇറക്കുമതി ചെയ്യാൻ\nഏത് രേഖ വേണം?', [('A', 'wide', 'കിരണേ, വിദേശത്ത് നിന്ന് സാധനങ്ങൾ നേരിട്ട് ഇറക്കുമതി ചെയ്യാൻ ആദ്യം ഏത് രേഖ വേണം?'), ('V', 'V', 'അഞ്ജലീ, ഇറക്കുമതിക്ക് IEC അഥവാ ഇമ്പോർട്ട് എക്സ്പോർട്ട് കോഡ് നിർബന്ധമാണ്.'), ('A', 'A', 'കസ്റ്റംസ് ഡ്യൂട്ടിയും ഉൽപ്പന്ന നിയമങ്ങളും മുൻകൂട്ടി അറിയണം.'), ('V', 'wide', 'ശരിയായ രേഖകളില്ലാതെ സാധനങ്ങൾ തുറമുഖത്ത് കുടുങ്ങരുത്.')],
 'ഇറക്കുമതിക്ക് മുമ്പ്\nIEC എടുക്കൂ', topics.CTAS['fundfit'][1], theme='new',
 cap_ml='വിദേശത്ത് നിന്ന് നേരിട്ട് സാധനങ്ങൾ ഇറക്കുമതി ചെയ്യാൻ IEC അഥവാ Import Export Code അത്യാവശ്യമാണ്. കസ്റ്റംസ് നിയമങ്ങളും തീരുവകളും മുൻകൂട്ടി മനസ്സിലാക്കുന്നത് ബിസിനസ് തടസ്സമില്ലാതെ നടക്കാൻ സഹായിക്കും.',
 cap_en='Direct import of stock requires an Import Export Code (IEC). Check product rules and customs duties beforehand.',
 cap_mg='Videshathu ninnu nerittu saathangalkku irakkumathi cheyyaan IEC athyaavashyamaanu. Customs niyamangalum thheeruvakalum munkootti manassilaakkukayaanu nallath.')

