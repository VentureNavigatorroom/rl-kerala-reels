# hire toon series ep 8 (4 Dec, 08:17 refill), SHORT format. Arya's first year: a raise goes into a new letter, and the raise is
# not all allowance (50% rule, link pay). Facts only from topics.FACTS_HIRE. No fees, no amounts.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, S, C, T, topics = _h.duo, _h.toon, _h.S, _h.C, _h.T, _h.topics

toon('hxx08', 'first_employee', 'A', {'A': 'നിഖിൽ', 'B': 'അപ്പൂപ്പൻ', 'C': 'ആര്യ'}, 'ആര്യക്ക് ഒരു വർഷം.\nശമ്പള വർധന\nഎങ്ങനെ എഴുതും?', [
 ('A', 'അപ്പൂപ്പാ, ആര്യക്ക് ഒരു വർഷമായി. വർധന മുഴുവൻ അലവൻസായി കൊടുത്താലോ?'),
 ('B', 'അലവൻസ് ശമ്പളത്തിന്റെ പകുതി കടന്നാൽ കൂടിയ ഭാഗം വേതനത്തിൽ തന്നെ കൂട്ടും.'),
 ('C', 'അപ്പോൾ എനിക്ക് പുതിയ ലെറ്റർ കിട്ടുമോ?'),
 ('B', 'കിട്ടണം. ബേസിക്കും അലവൻസും പിരിച്ച്, പുതിയ തീയതിയോടെ.')],
 {'title': 'ഒരു വർഷം തികയുമ്പോൾ', 'rows': [('വർഷത്തെ ജോലി', 'ഇരുന്ന് സംസാരിക്കുക'), ('വർധന', 'പുതിയ ലെറ്ററിൽ'), ('അലവൻസ്', 'പകുതിയിൽ താഴെ')], 'total': ('പറഞ്ഞത്', 'എഴുതി കൊടുക്കുക')},
 ['വർധന വാക്കിലല്ല, ലെറ്ററിൽ.', 'അലവൻസ് കൂട്ടി ബേസിക് ഒളിപ്പിക്കരുത്.'], 'വർധന വാക്കിലല്ല,\nലെറ്ററിൽ', topics.CTA_HIRING,
 mentor='B', series='നിഖിലിന്റെ ആദ്യ സ്റ്റാഫ്', ep=8, next='ആദ്യ സ്റ്റാഫ് ടീം ലീഡ് ആകുമ്പോൾ', scene='office', theme='new',
 cap_ml='ആദ്യ സ്റ്റാഫിന് ഒരു വർഷം തികയുമ്പോൾ ആ വർഷത്തെ ജോലി ഇരുന്ന് സംസാരിക്കുക; ശമ്പള വർധന പുതിയ തീയതിയുള്ള ലെറ്ററിൽ എഴുതുക. ലേബർ കോഡ് (21 നവംബർ 2025 മുതൽ) പ്രകാരം അലവൻസുകൾ ശമ്പളത്തിന്റെ പകുതി കടന്നാൽ കൂടിയ ഭാഗം വേതനത്തിൽ കൂട്ടും. നിങ്ങളുടെ ആദ്യ സ്റ്റാഫിന് എത്ര വർഷമായി?',
 cap_en="When your first employee completes a year, sit down and talk through the year, and put any raise in a new, dated letter. Under the Labour Codes (from 21 Nov 2025), allowances above half of total pay are added back to wages, so don't give the whole raise as allowance. How long has your first employee been with you?",
 cap_mg='Aadya staff-inu oru varsham thikayumbol aa varshathe joli irunnu samsaarikkuka; shambala vardhana puthiya theeyathiyulla letter-il ezhuthuka. Labour Code (21 November 2025 muthal) prakaaram allowance-ukal shambalathinte pakuthi kadannaal koodiya bhaagam vethanathil koottum. Ningalude aadya staff-inu ethra varshamaayi?')
