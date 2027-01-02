# co (company registration): realistic screen reels in the mentor's pattern, 2 Jan 2027. The problem (a hurried, wrong business type),
# the mistake behind it (facts: batch01 list), "faced this?", "we help"; call or WhatsApp. The full answer is not given in the video.
import importlib.util, os
_b1 = importlib.util.spec_from_file_location("b1", os.path.join(os.path.dirname(__file__), "batch01.py")); _m = importlib.util.module_from_spec(_b1); _b1.loader.exec_module(_m)
CTA_START = _m.CTA_START
S = []
def screen(id, segment, bucket, hook, lines, end, cta, **kw):
    S.append(dict(id=id, kind="screen", segment=segment, bucket=bucket, hook=hook, lines=lines, end=end, cta=cta, **kw))
END = "വിളിക്കൂ, അല്ലെങ്കിൽ\nവാട്സാപ്പ് ചെയ്യൂ"
SOL = {"t": "title", "text": "ഇതിന് ഞങ്ങൾ\nസഹായിക്കാം"}

screen('cos001', 'solo', 'A', 'സ്വയം തൊഴിലിന്\nപ്രൈവറ്റ് ലിമിറ്റഡ് വേണോ?', [
  ({"t": "chat", "name": "Friend", "msgs": [[0, "ബിസിനസ് തുടങ്ങുകയാണോ?"], [1, "അതെ, ഒരു പ്രൈവറ്റ് ലിമിറ്റഡ് എടുക്കണം"], [0, "എന്തിന്?"], [1, "എല്ലാവരും അങ്ങനെയാണല്ലോ"]]},
   "സ്വന്തമായി ബിസിനസ് തുടങ്ങാൻ തീരുമാനിച്ചാൽ ആദ്യം ഓടുന്നത് കമ്പനി രജിസ്റ്റർ ചെയ്യാനാണ്."),
  ({"t": "notify", "title": "ഓരോ വർഷവും", "items": [["ROC ഫയലിംഗ്", "കമ്പനിക്ക് നിർബന്ധം", "എല്ലാ വർഷവും"], ["ഓഡിറ്റ്", "കണക്ക് നോക്കണം", "എല്ലാ വർഷവും"], ["ബിസിനസ്", "ഇപ്പോഴും ഒരാൾ മാത്രം", "1"]]},
   "പക്ഷേ ഒരാൾ മാത്രം ചെയ്യുന്ന സ്വയം തൊഴിലിന് പലപ്പോഴും ഒരു പ്രൊപ്രൈറ്റർഷിപ്പ് മതിയാകും."),
  ({"t": "sheet", "title": "Company compliance", "cols": ["ജോലി", "ആര്?", "ചെയ്തോ?"], "rows": [["Annual return", "?", ""], ["Accounts", "CA", ""], ["Board meeting", "?", ""]], "mark": 0, "empty": [[0, 2], [1, 2], [2, 2]]},
   "ആവശ്യമില്ലാതെ കമ്പനി എടുത്താൽ എല്ലാ വർഷവും ഫയലിംഗും ചിലവും പിന്നാലെ വരും."),
  ({"t": "chat", "name": "You", "msgs": [[1, "ഇത് ആദ്യമേ അറിഞ്ഞിരുന്നെങ്കിൽ…"]]},
   "ഇത് നിങ്ങളും അനുഭവിച്ചിട്ടുണ്ടോ?"),
  (SOL, "ശരിയായ ബിസിനസ് രീതി തിരഞ്ഞെടുക്കാൻ ഞങ്ങൾ സഹായിക്കാം.")],
 END, CTA_START, theme='crm',
 cap_ml='ഒരാൾ മാത്രം ചെയ്യുന്ന ബിസിനസിന് ആവശ്യമില്ലാതെ പ്രൈവറ്റ് ലിമിറ്റഡ് എടുത്തോ? ശരിയായ രീതി തിരഞ്ഞെടുക്കാൻ ഞങ്ങൾ സഹായിക്കാം. വിളിക്കൂ അല്ലെങ്കിൽ വാട്സാപ്പ് ചെയ്യൂ.',
 cap_en='Registered a private limited company for a one-person business you did not need it for? We can help you choose the right type. Call or WhatsApp us.',
 cap_mg='Oraal maathram cheyyunna business-nu aavashyamillaathe private limited eduttho? Shariyaaya reethi therenjedukkaan njangal sahaayikkaam. Vilikkoo, allenkil WhatsApp cheyyoo.')

screen('cos002', 'cofounders', 'A', 'കൂട്ടുകാരുമായി ബിസിനസ്.\nനാളെ ഒരാൾ ഇല്ലെങ്കിലോ?', [
  ({"t": "chat", "name": "Partners group", "msgs": [[0, "നമുക്ക് മൂന്നുപേരും കൂടി തുടങ്ങാം!"], [1, "ഏത് രീതിയിൽ രജിസ്റ്റർ ചെയ്യും?"], [0, "അത് പിന്നെ നോക്കാം"]]},
   "കൂട്ടുകാരെ കൂട്ടി ഒരു ബിസിനസ് തുടങ്ങി. എങ്ങനെ രജിസ്റ്റർ ചെയ്യണം എന്ന് ആരും ആലോചിച്ചില്ല."),
  ({"t": "chat", "name": "Partners group", "msgs": [[0, "എനിക്ക് ഇനി സമയമില്ല, ഞാൻ ഒഴിയുകയാണ്"], [1, "അപ്പോൾ നിന്റെ ഷെയർ?"], [0, "അത് ഞാൻ തന്നെ വെക്കും"]]},
   "ഒരു വർഷം കഴിഞ്ഞ് ഒരാൾ ഒഴിയുന്നു. പക്ഷേ അയാളുടെ ഷെയർ വിട്ടുകൊടുക്കുന്നില്ല."),
  ({"t": "docs", "title": "എഴുതി വെച്ചത്", "items": ["Partnership deed.pdf", "Share agreement.pdf"], "who": ["ഉണ്ടാക്കിയില്ല", "ഉണ്ടാക്കിയില്ല"], "q": "ഇനി എന്ത് ചെയ്യും?"},
   "പാർട്ണർഷിപ്പോ LLP-യോ കമ്പനിയോ, ഓരോന്നിലും ഒഴിയുമ്പോഴുള്ള നിയമം വ്യത്യസ്തമാണ്."),
  ({"t": "chat", "name": "You", "msgs": [[1, "ഇതൊന്നും ആദ്യം ആരും പറഞ്ഞില്ലല്ലോ"]]},
   "ഇങ്ങനെ ഒരു അവസ്ഥ നിങ്ങൾ നേരിട്ടിട്ടുണ്ടോ?"),
  (SOL, "തുടങ്ങുന്നതിന് മുൻപ് ശരിയായ രീതി തിരഞ്ഞെടുക്കാൻ ഞങ്ങൾ സഹായിക്കാം.")],
 END, CTA_START, theme='crm',
 cap_ml='കൂട്ടുകാരുമായി തുടങ്ങിയ ബിസിനസിൽ നിന്ന് ഒരാൾ ഒഴിഞ്ഞാൽ എന്ത് സംഭവിക്കും? തുടങ്ങുന്നതിന് മുൻപ് ശരിയായ രീതി തിരഞ്ഞെടുക്കാൻ ഞങ്ങൾ സഹായിക്കാം. വിളിക്കൂ അല്ലെങ്കിൽ വാട്സാപ്പ് ചെയ്യൂ.',
 cap_en='What happens when one friend leaves the business you started together? We can help you choose the right structure before you start. Call or WhatsApp us.',
 cap_mg='Koottukaarumaayi thudangiya business-il ninnu oraal ozhinjaal enthu sambhavikkum? Thudangunnathinu munpu shariyaaya reethi therenjedukkaan njangal sahaayikkaam. Vilikkoo, allenkil WhatsApp cheyyoo.')
