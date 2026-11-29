# Idea validation toon 02 (30 Nov): series "വിഷ്ണുവിന്റെ ഗിഫ്റ്റ് ബോക്സ്", eps 5-6. Facts only from topics.FACTS_IDEA.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, chat, lst, car, tip, quiz, contact, toon, S, C, T, topics = _h.duo, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.toon, _h.S, _h.C, _h.T, _h.topics
CTA_VALIDATE, CTA_IDEA = topics.CTA_VALIDATE, topics.CTA_IDEA
SER = "വിഷ്ണുവിന്റെ ഗിഫ്റ്റ് ബോക്സ്"

toon('ivx05', 'career_switch', "B", {'A': 'വിഷ്ണു', 'B': 'അപ്പൂപ്പൻ', 'C': 'മീര'}, 'വരുമാനം കുറവ്.\nഇൻവെസ്റ്റർ ചോദിച്ചു:\n"വാല്യുവേഷൻ?"', [('A', 'അപ്പൂപ്പാ, ഒരു ഇൻവെസ്റ്റർ വാല്യുവേഷൻ ചോദിച്ചു. വരുമാനം കാര്യമായില്ല. ഞാൻ എന്ത് പറയും?'), ('B', 'മോനേ, വരുമാനമില്ലാത്ത ഘട്ടത്തിൽ വാല്യുവേഷൻ പ്രൊജക്ഷൻ, മാർക്കറ്റ്, ബിസിനസ് മോഡൽ ഇവയിലാണ് നിൽക്കുന്നത്.'), ('C', 'അത് ആരാ കണക്കാക്കുക?'), ('B', 'ചർച്ചയ്ക്ക് ഒരു CA-യുടെ വാല്യുവേഷൻ മതിയാകാം. ഷെയർ ഇറക്കുമ്പോൾ ചിലപ്പോൾ രജിസ്റ്റേർഡ് വാല്യുവർ വേണം.'), ('A', 'അപ്പോൾ ഒരിക്കൽ കണക്കാക്കിയാൽ മതിയോ?'), ('B', 'ഇല്ല. ഒരു ആവശ്യത്തിനും ഒരു തീയതിക്കും ഉള്ളതാണ്. ബിസിനസ് മാറുമ്പോൾ പുതുക്കണം.')],
 {'title': 'വരുമാനമില്ലാത്ത വാല്യുവേഷൻ', 'rows': [('അടിസ്ഥാനം', 'പ്രൊജക്ഷൻ, മാർക്കറ്റ്, മോഡൽ'), ('ചർച്ചയ്ക്ക്', 'CA വാല്യുവേഷൻ'), ('ഷെയർ ഇറക്കാൻ', 'ചിലപ്പോൾ രജിസ്റ്റേർഡ് വാല്യുവർ')], 'total': ('സാധുത', 'ഒരു തീയതിക്ക്')},
 ['അക്കം പറയും മുമ്പ് അതിന്റെ അടിസ്ഥാനം തയ്യാറാക്കുക.', 'പഴയ വാല്യുവേഷൻ പുതിയ ചർച്ചയ്ക്ക് എടുക്കരുത്.'],
 'അക്കമല്ല,\nഅടിസ്ഥാനം', CTA_IDEA, mentor="B", series=SER, ep=5, next='ഓണം കഴിഞ്ഞാൽ ആര് വാങ്ങും?', scene='office', theme='faq',
 cap_ml='വരുമാനമില്ലാത്ത ഘട്ടത്തിലെ വാല്യുവേഷൻ പ്രൊജക്ഷൻ, മാർക്കറ്റ്, ബിസിനസ് മോഡൽ എന്നിവയിലാണ്. ചർച്ചയ്ക്ക് CA (ചാർട്ടേഡ് അക്കൗണ്ടന്റ്) വാല്യുവേഷൻ സഹായിക്കും; ഷെയർ ഇറക്കുമ്പോൾ ചിലപ്പോൾ രജിസ്റ്റേർഡ് വാല്യുവർ വേണം. നിങ്ങൾ ഏത് ഘട്ടത്തിലാണ്?',
 cap_en='An investor asks Vishnu for a valuation while revenue is still small. At this stage a valuation rests on projections, market and business model; a chartered accountant’s valuation can support early talks, while a formal share issue may need a registered valuer, and every valuation is for one purpose and date. Where are you?',
 cap_mg='Varumaanamillaattha ghattatthile valuation projection, market, business model ennivayilaanu. Charchaykku CA valuation sahaayikkum; share irakkumbol chilappol registered valuer venam. Ningal ethu ghattatthilaanu?')

toon('ivx06', 'occasion_products', "B", {'A': 'വിഷ്ണു', 'B': 'അപ്പൂപ്പൻ', 'C': 'മീര'}, 'ഓണത്തിന് 40 ബോക്സ്.\nഓണം കഴിഞ്ഞ്:\n2 ബോക്സ്', [('A', 'അപ്പൂപ്പാ, ഓണത്തിന് നാൽപ്പത് ബോക്സ് പോയി. ഈ മാസം രണ്ടെണ്ണം മാത്രം.'), ('C', 'ഫെസ്റ്റിവൽ കഴിഞ്ഞാൽ ആരും വാങ്ങില്ലേ?'), ('B', 'മോനേ, ഗിഫ്റ്റ് സീസൺ നോക്കി വരും. ഓണത്തിന് വാങ്ങിയവരിൽ എത്ര പേർ വീണ്ടും വന്നു?'), ('A', 'അത് എണ്ണിയിട്ടില്ല.'), ('B', 'അതാണ് ആദ്യം. പിറന്നാൾ, കല്യാണം, ഓഫീസ് ഗിഫ്റ്റ് പോലെ വർഷം മുഴുവനുള്ള അവസരം ഉണ്ടോ എന്നും നോക്ക്.')],
 {'title': 'സീസൺ ബിസിനസ് ടെസ്റ്റ്', 'rows': [('സീസൺ ഓർഡർ', 'എണ്ണം'), ('വീണ്ടും വാങ്ങിയവർ', 'ആദ്യം എണ്ണുക'), ('വർഷം മുഴുവൻ', 'പുതിയ അവസരം')], 'total': ('തീരുമാനം', 'ആവർത്തനം നോക്കി')},
 ['ഒരു സീസണിലെ തിരക്ക് മാത്രം നോക്കി വലുതാക്കരുത്.', 'വീണ്ടും വാങ്ങുന്നവരെ നേരത്തേ എണ്ണുക.'],
 'സീസണല്ല,\nആവർത്തനം', CTA_VALIDATE, mentor="B", series=SER, ep=6, next='ആദ്യ ജോലിക്കാരനെ എടുക്കണോ?', scene='shop', theme='new',
 cap_ml='ഗിഫ്റ്റ് പോലുള്ള സീസൺ ഉൽപ്പന്നങ്ങളിൽ ഫെസ്റ്റിവൽ ഓർഡർ മാത്രം നോക്കി തീരുമാനിക്കരുത്. വീണ്ടും വാങ്ങുന്നവരെയും വർഷം മുഴുവനുള്ള അവസരങ്ങളെയും നേരത്തേ നോക്കുക. നിങ്ങളുടെ ബിസിനസ് സീസണലാണോ?',
 cap_en='Forty boxes at Onam, two the month after. With occasion products like gifts, don’t decide on festival orders alone: count repeat buyers early and look for year-round occasions such as birthdays, weddings and office gifting. Is your business seasonal?',
 cap_mg='Gift polulla season ulppannangalil festival order maathram nokki theerumaanikkaruthu. Veendum vaangunnavareyum varsham muzhuvanulla avasarangaleyum nerathe nokkuka. Ningalude business seasonal aano?')
