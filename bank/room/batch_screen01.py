# room: realistic screen reels, 2 Jan 2027, written from the owner's mentor call. Problem first; "we have a solution";
# the solution is NOT explained (they call or WhatsApp, we ask about their business); the words "data room" are never said.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
screen, topics, S, C, T = _h.screen, _h.topics, _h.S, _h.C, _h.T
END = "വിളിക്കൂ, അല്ലെങ്കിൽ\nവാട്സാപ്പ് ചെയ്യൂ"
SOL = {"t": "title", "text": "ഇതിന് ഞങ്ങളുടെ\nകയ്യിൽ പരിഹാരമുണ്ട്"}

screen('rms001', 'investor_ready', 'A', 'നിങ്ങളുടെ രേഖകൾ\nഇപ്പോൾ ആരുടെ കയ്യിലാണ്?', [
  ({"t": "docs", "title": "വാട്സാപ്പിൽ അയച്ചത്", "items": ["PAN card.pdf", "GST certificate.pdf", "Bank statement.pdf", "Pitch deck.pdf"], "who": ["CA", "ഇൻവെസ്റ്റർ", "ലോൺ ഏജന്റ്", "പഴയ പാർട്ണർ"]},
   "ഇൻവെസ്റ്റ്മെന്റിന് വേണ്ടി പലരോടും സംസാരിക്കുമ്പോൾ എല്ലാവരും രേഖകൾ ചോദിക്കും."),
  ({"t": "chat", "name": "CA Office", "msgs": [[0, "ITR ഫയൽ ചെയ്യാൻ ബാങ്ക് സ്റ്റേറ്റ്മെന്റ് വേണം"], [1, "ഇന്നലെ അയച്ചല്ലോ?"], [0, "കിട്ടിയില്ല, ഒന്നുകൂടി അയക്കൂ"]]},
   "ITR ഫയൽ ചെയ്യാൻ പോലും ഒരേ രേഖ പലതവണ വാട്സാപ്പിൽ അയക്കേണ്ടി വരുന്നു."),
  ({"t": "docs", "title": "ആര് തുറന്നു?", "items": ["Pitch deck.pdf", "Business plan.pdf"], "who": ["അറിയില്ല", "അറിയില്ല"], "q": "ആരൊക്കെ കണ്ടു? ആർക്കറിയാം?"},
   "ഇതെല്ലാം ആരുടെ കയ്യിൽ, എവിടെ എത്തി എന്ന് നിങ്ങൾക്ക് അറിയാമോ?"),
  ({"t": "chat", "name": "Unknown", "msgs": [[0, "ഞങ്ങളും ഇതേ ബിസിനസ് തുടങ്ങുന്നു"], [1, "ഇതേ ഐഡിയ?"]]},
   "നാളെ ഇതേ ഐഡിയ വേറെ ഒരാൾ തുടങ്ങിയാൽ ആരെ കുറ്റം പറയും?"),
  (SOL, "ഇതിന് ഞങ്ങളുടെ കയ്യിൽ ഒരു പരിഹാരമുണ്ട്.")],
 END, topics.CTAS['room'][0], theme='crm',
 cap_ml='നിങ്ങളുടെ ബിസിനസ് രേഖകൾ വാട്സാപ്പിൽ ആരുടെയൊക്കെ കയ്യിൽ എത്തി എന്ന് അറിയാമോ? ഇതിന് ഞങ്ങളുടെ കയ്യിൽ പരിഹാരമുണ്ട്. വിളിക്കൂ അല്ലെങ്കിൽ വാട്സാപ്പ് ചെയ്യൂ.',
 cap_en='Do you know whose hands your business documents reached on WhatsApp? We have a solution for this. Call or WhatsApp us.',
 cap_mg='Ningalude business documents WhatsApp-il aarude kayyil ethi ennu ariyamo? Ithinu njangalude kayyil parihaaram undu. Vilikkoo, allenkil WhatsApp cheyyoo.')

screen('rms002', 'loan_ready', 'A', 'ബാങ്ക് ചോദിച്ച രേഖ\nകണ്ടുപിടിക്കാൻ രണ്ട് ദിവസം', [
  ({"t": "chat", "name": "Bank Manager", "msgs": [[0, "ലോണിന് കഴിഞ്ഞ 2 വർഷത്തെ രേഖകൾ വേണം"], [1, "ശരി സാർ, നാളെ തരാം"]]},
   "ബാങ്ക് മാനേജർ ലോണിന് കഴിഞ്ഞ രണ്ട് വർഷത്തെ രേഖകൾ ചോദിച്ചു."),
  ({"t": "docs", "title": "ഫോണിൽ തിരയുന്നു…", "items": ["IMG_2031.jpg", "scan (3).pdf", "final_final.pdf"], "who": ["ഇതാണോ?", "ഇതാണോ?", "ഇതാണോ?"], "q": "ഏതാണ് ശരിയായ ഫയൽ?"},
   "ഫോണിലും ഇമെയിലിലും പഴയ ചാറ്റുകളിലും രണ്ട് ദിവസം തിരയുന്നു."),
  ({"t": "notify", "title": "ഈ ആഴ്ച", "items": [["Bank", "രേഖകൾ ബാക്കി", "3 എണ്ണം"], ["CA", "മറുപടി ഇല്ല", "2 ദിവസം"], ["Loan file", "വൈകി", "Pending"]]},
   "ഒരു രേഖ കിട്ടാതെ ലോൺ ഫയൽ മുഴുവൻ വൈകുന്നു."),
  ({"t": "chat", "name": "Bank Manager", "msgs": [[0, "രേഖകൾ മുഴുവൻ കിട്ടിയാലേ മുന്നോട്ട് പോകാൻ പറ്റൂ"]]},
   "ഇത് നിങ്ങൾക്കും സംഭവിച്ചിട്ടുണ്ടോ?"),
  (SOL, "ഇതിന് ഞങ്ങളുടെ കയ്യിൽ ഒരു പരിഹാരമുണ്ട്.")],
 END, topics.CTAS['room'][0], theme='crm',
 cap_ml='ബാങ്ക് ചോദിച്ച രേഖ കണ്ടുപിടിക്കാൻ ദിവസങ്ങൾ എടുക്കാറുണ്ടോ? ഇതിന് ഞങ്ങളുടെ കയ്യിൽ പരിഹാരമുണ്ട്. വിളിക്കൂ അല്ലെങ്കിൽ വാട്സാപ്പ് ചെയ്യൂ.',
 cap_en='Does it take you days to find the document the bank asked for? We have a solution. Call or WhatsApp us.',
 cap_mg='Bank chodicha document kandupidikkan divasangal edukkaarundo? Ithinu njangalude kayyil parihaaram undu. Vilikkoo, allenkil WhatsApp cheyyoo.')

screen('rms003', 'deadline_misser', 'A', 'ലൈസൻസ് പുതുക്കേണ്ട ദിവസം\nകഴിഞ്ഞുപോയോ?', [
  ({"t": "sheet", "title": "Licences FINAL (2)", "cols": ["രേഖ", "തീരുന്ന തീയതി", "പുതുക്കിയോ?"], "rows": [["Trade licence", "31 Mar", ""], ["FSSAI", "12 Jan", ""], ["Shops Act", "—", "?"], ["Insurance", "5 Feb", "Yes"]], "mark": 1, "empty": [[0, 2], [1, 2]]},
   "ലൈസൻസുകളും രേഖകളും തീരുന്ന തീയതി ഒരു ഷീറ്റിൽ എഴുതി വെച്ചു."),
  ({"t": "notify", "title": "ഇന്ന്", "items": [["FSSAI", "തീയതി കഴിഞ്ഞു", "ഇന്നലെ"], ["Trade licence", "ഓർമ്മിപ്പിച്ചില്ല", "—"]]},
   "പക്ഷേ ആ ഷീറ്റ് ആരും തുറന്നില്ല. തീയതി കഴിഞ്ഞത് അറിഞ്ഞതുമില്ല."),
  ({"t": "chat", "name": "Staff", "msgs": [[1, "FSSAI പുതുക്കിയോ?"], [0, "അത് ആരാ നോക്കുന്നത്?"]]},
   "ആരാണ് നോക്കേണ്ടത് എന്ന് പോലും ആർക്കും അറിയില്ല."),
  ({"t": "docs", "title": "ഫൈനും പിഴയും", "items": ["Late fee notice.pdf"], "who": ["നിങ്ങൾ"], "q": "ഒഴിവാക്കാമായിരുന്നില്ലേ?"},
   "ഒരു ഓർമ്മപ്പെടുത്തൽ ഇല്ലാത്തതുകൊണ്ട് ഫൈനും ടെൻഷനും."),
  (SOL, "ഇതിന് ഞങ്ങളുടെ കയ്യിൽ ഒരു പരിഹാരമുണ്ട്.")],
 END, topics.CTAS['room'][0], theme='crm',
 cap_ml='ലൈസൻസ് പുതുക്കേണ്ട തീയതി കഴിഞ്ഞിട്ടാണോ അറിയുന്നത്? ഇതിന് ഞങ്ങളുടെ കയ്യിൽ പരിഹാരമുണ്ട്. വിളിക്കൂ അല്ലെങ്കിൽ വാട്സാപ്പ് ചെയ്യൂ.',
 cap_en='Do you find out only after a licence renewal date has passed? We have a solution. Call or WhatsApp us.',
 cap_mg='Licence puthukkenda theeyathi kazhinjittano ariyunnathu? Ithinu njangalude kayyil parihaaram undu. Vilikkoo, allenkil WhatsApp cheyyoo.')

screen('rms004', 'paper_chaos', 'A', 'പാർട്ണർ ചോദിച്ചു:\nആ എഗ്രിമെന്റ് എവിടെ?', [
  ({"t": "chat", "name": "Partner", "msgs": [[0, "നമ്മുടെ പാർട്ണർഷിപ്പ് എഗ്രിമെന്റ് ഒന്ന് അയക്കൂ"], [1, "ഒപ്പിട്ട കോപ്പി നിന്റെ കയ്യിലല്ലേ?"], [0, "ഇല്ലല്ലോ, നിന്റെ കയ്യിലാണ്"]]},
   "പാർട്ണർ ഒപ്പിട്ട എഗ്രിമെന്റ് ചോദിച്ചു. അത് ആരുടെ കയ്യിലാണെന്ന് ആർക്കും അറിയില്ല."),
  ({"t": "docs", "title": "കോപ്പികൾ", "items": ["Agreement draft.docx", "Agreement v2.pdf", "Agreement signed?.jpg"], "who": ["പഴയത്", "ഒപ്പില്ല", "പകുതി ഫോട്ടോ"]},
   "മൂന്ന് കോപ്പികൾ ഉണ്ട്. ഒന്നിലും രണ്ടുപേരുടെയും ഒപ്പില്ല."),
  ({"t": "chat", "name": "Partner", "msgs": [[0, "അപ്പോൾ ഷെയർ എത്രയാണെന്ന് എങ്ങനെ തെളിയിക്കും?"]]},
   "തർക്കം വരുമ്പോഴാണ് ആ ഒരു പേപ്പറിന്റെ വില മനസ്സിലാകുന്നത്."),
  ({"t": "notify", "title": "ബാക്കി", "items": [["Agreement", "ഒപ്പിട്ട കോപ്പി ഇല്ല", "!"], ["Bank", "ഒപ്പിട്ട കോപ്പി വേണം", "Pending"]]},
   "ഇത് നിങ്ങളുടെ ബിസിനസിലും നടന്നിട്ടുണ്ടോ?"),
  (SOL, "ഇതിന് ഞങ്ങളുടെ കയ്യിൽ ഒരു പരിഹാരമുണ്ട്.")],
 END, topics.CTAS['room'][0], theme='crm',
 cap_ml='ഒപ്പിട്ട എഗ്രിമെന്റ് ആരുടെ കയ്യിലാണെന്ന് അറിയാതെ പോയിട്ടുണ്ടോ? ഇതിന് ഞങ്ങളുടെ കയ്യിൽ പരിഹാരമുണ്ട്. വിളിക്കൂ അല്ലെങ്കിൽ വാട്സാപ്പ് ചെയ്യൂ.',
 cap_en='Ever lost track of who has the signed agreement? We have a solution. Call or WhatsApp us.',
 cap_mg='Oppitta agreement aarude kayyil aanennu ariyaathe poyittundo? Ithinu njangalude kayyil parihaaram undu. Vilikkoo, allenkil WhatsApp cheyyoo.')
