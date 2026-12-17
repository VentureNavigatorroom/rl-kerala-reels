# hacks: written by a free AI (groq / qwen/qwen3.8-27b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('hkd043', 'idea_stage', 'B', 'office', 'എൻക്വയറിക്ക് മറുപടി വൈകുന്നുണ്ടോ\n7 മടങ്ങ് അവസരം പോകും', [('A', 'wide', 'രാഹുലേ, വാട്സ്ആപ്പിൽ വന്ന എൻക്വയറിക്ക് ഒരു മണിക്കൂറിനുള്ളിൽ മറുപടി തരണം.'), ('V', 'V', 'നേഹ, അത് എന്തുകൊണ്ട്? ഒരു മണിക്കൂർ കഴിഞ്ഞാൽ എന്ത് സംഭവിക്കും?'), ('A', 'A', 'ഹാർവാർഡ് ബിസിനസ് റിവ്യൂഃ 1 മണിക്കൂറിനുള്ളിൽ മറുപടി തന്നാൽ 7 മടങ്ങ് കൂടുതൽ സാധ്യത.'), ('V', 'wide', 'പ്രതികരണം വേഗം വേണം, കാത്തിരിക്കാൻ പറ്റില്ല.')],
 'വേഗമുള്ള മറുപടി\nവിജയത്തിന്റെ കീ', topics.CTAS['hacks'][1], theme='new',
 cap_ml='ഹാർവാർഡ് ബിസിനസ് റിവ്യൂയുടെ 2011 പഠനം പ്രകാരം, ഒരു മണിക്കൂറിനുള്ളിൽ മറുപടി നൽകുന്ന സ്ഥാപനങ്ങൾക്ക് 7 മടങ്ങ് കൂടുതൽ സാധ്യത. ഒരു മണിക്കൂർ വൈകിയാൽ അത് 60 മടങ്ങ് കുറയുന്നു. നിങ്ങളുടെ എൻക്വയറികൾ എത്ര വേഗത്തിൽ മറുപടി ലഭിക്കുന്നു?',
 cap_en='A 2011 Harvard Business Review study found that responding within an hour makes you 7 times more likely to qualify a lead. Waiting even one hour longer drops the odds drastically. How fast do you reply to your enquiries?',
 cap_mg='Harvard Business Review-ny 2011 study-ku aat ekkum, ekum minute-ayil reply cheyyunna company-kum 7 mathungu kuduthi saadhya. Ekum minute vaikiyaal ath 60 mathungu kuraikunnu. Nee ekkum enquiry-kum eppovil reply cheyyunnu?')
