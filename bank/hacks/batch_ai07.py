# hacks: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

desk('hkk005', 'proprietor', 'A', 'ബിസിനസ് അക്കൗണ്ട്\nവേറെ വേണോ?', [('W', 'wide', 'സത്യം പറ, ബിസിനസ് പണം വ്യക്തിഗത അക്കൗണ്ടിൽ വെച്ചാൽ ഞാൻ കുടുങ്ങുമോ?'), ('K', 'react:mouth', 'ഇല്ല. പക്ഷേ കാര്യങ്ങൾ കൃത്യമാക്കാൻ ആകാശ് ബിസിനസ് അക്കൗണ്ട് എടുത്തു.'), ('W', 'close', 'അത് എന്തിനാണ്?'), ('K', 'panel:docs', 'ബാങ്കുകളും സ്ഥാപനങ്ങളും ഇത് ശുപാർശ ചെയ്യുന്നുണ്ട്.'), ('K', 'panel:bank', 'ഇത് ടാക്സ് സമയത്തും ലോൺ എടുക്കുമ്പോഴും കണക്കുകൾ ക്ലീൻ ആക്കാൻ സഹായിക്കും.'), ('W', 'wide', 'രണ്ടും ഒന്നിച്ചുവെച്ചാൽ എന്താണ് കുഴപ്പം?'), ('K', 'panel:shield', 'കമ്പനി പണവും വ്യക്തിഗത പണവും വേറെ വേറെ തന്നെ സൂക്ഷിക്കണം.'), ('K', 'panel:tick', 'അത് നിയമപരമായും അക്കൗണ്ടിംഗ് പരിശോധനയ്ക്കും നല്ലതാണ്.'), ('W', 'gag:papers', 'അപ്പോൾ ഞാൻ ഉടൻ തന്നെ മറ്റൊരു അക്കൗണ്ട് തുടങ്ങട്ടേ!'), ('K', 'react:laugh', 'അതെ, അത് തന്നെയാണ് ഏറ്റവും നല്ല വഴി.')],
 'പണം മാറ്റി വെക്കുക\nബിസിനസ് സുരക്ഷിതം', topics.CTAS['hacks'][0], example='ആകാശ്', theme='new', opener='bank',
 cap_ml='ബിസിനസ് അക്കൗണ്ടും വ്യക്തിപരവും വേർതിരിച്ചു സൂക്ഷിക്കുന്നത് കണക്കുകൾ ക്ലീൻ ആക്കും ടാക്സിലും ലോണിലും സഹായിക്കും. നിങ്ങളുടെ ബിസിനസ്സ് പണം പ്രത്യേക അക്കൗണ്ടിൽ ആണോ?',
 cap_en='Separating business and personal bank accounts keeps records clean and helps during tax filing and loan applications. Are you keeping your business funds in a separate bank account?',
 cap_mg='Business accounts help keep records clean for taxes and loans.')

